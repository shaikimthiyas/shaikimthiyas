#!/usr/bin/env python3
"""Refresh the verified Spotify soundtrack snapshot and README section.

The collector uses the official Spotify Web API when SPOTIFY_CLIENT_ID and
SPOTIFY_CLIENT_SECRET are configured. Without those secrets, it reads the
public Spotify embed page and public profile page. A failed refresh leaves the
last successful snapshot, assets, and README section untouched.
"""

from __future__ import annotations

import base64
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "assets" / "data" / "soundtrack-data.json"
README_PATH = ROOT / "README.md"
ASSET_DIR = ROOT / "assets" / "soundtrack"
AVATAR_ASSET = "assets/soundtrack/profile-avatar.jpg"
COVER_ASSET = "assets/soundtrack/reverie-cover.jpg"
PAGES_URL = "https://shaikimthiyas.github.io/shaikimthiyas/#soundtrack"

PROFILE_ID = "31mq4c2cktlgclqy7rdhn5bkasjm"
PLAYLIST_ID = "6r6AAvxsvqJdn6MR3mUQ68"
PROFILE_URL = f"https://open.spotify.com/user/{PROFILE_ID}"
PLAYLIST_URL = f"https://open.spotify.com/playlist/{PLAYLIST_ID}"
EMBED_URL = f"https://open.spotify.com/embed/playlist/{PLAYLIST_ID}?utm_source=oembed"
TRACK_LIMIT = 5

START_MARKER = "<!-- SOUNDTRACK:START -->"
END_MARKER = "<!-- SOUNDTRACK:END -->"

USER_AGENT = "Mozilla/5.0"
API_HEADERS = {"User-Agent": USER_AGENT, "Accept": "application/json"}

DEFAULT_PROFILE = {
    "id": PROFILE_ID,
    "name": "Imthiyas✨",
    "url": PROFILE_URL,
    "avatar_url": "https://i.scdn.co/image/ab6775700000ee858a2663b5f41ed72375308a27",
    "avatar_asset": AVATAR_ASSET,
}


class RefreshError(RuntimeError):
    """Raised when Spotify data cannot be read."""


def sanitize_error(message: str, secrets: list[str]) -> str:
    text = str(message)
    for secret in secrets:
        if secret:
            text = text.replace(secret, "[redacted]")
    return text


def fetch_bytes(url: str, headers: dict | None = None, timeout: int = 25) -> bytes:
    request = urllib.request.Request(url, headers=headers or {"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def fetch_text(url: str, headers: dict | None = None, timeout: int = 25) -> str:
    return fetch_bytes(url, headers=headers, timeout=timeout).decode("utf-8", "replace")


def fetch_json(url: str, headers: dict | None = None, timeout: int = 25) -> dict:
    return json.loads(fetch_text(url, headers=headers, timeout=timeout))


def fetch_spotify_token(client_id: str, client_secret: str, timeout: int = 25) -> str:
    basic = base64.b64encode(f"{client_id}:{client_secret}".encode("utf-8")).decode("ascii")
    body = urllib.parse.urlencode({"grant_type": "client_credentials"}).encode("ascii")
    request = urllib.request.Request(
        "https://accounts.spotify.com/api/token",
        data=body,
        headers={
            "Authorization": f"Basic {basic}",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        payload = json.loads(response.read().decode("utf-8", "replace"))
    token = payload.get("access_token")
    if not isinstance(token, str) or not token:
        raise RefreshError("Spotify token response has no access token.")
    return token


def parse_api_playlist(data: dict) -> dict:
    if not isinstance(data, dict) or not isinstance(data.get("name"), str):
        raise RefreshError("Spotify API playlist response is not valid.")
    images = data.get("images") or []
    artwork_url = images[0].get("url") if images and isinstance(images[0], dict) else ""
    owner = data.get("owner") if isinstance(data.get("owner"), dict) else {}
    tracks = []
    items = (data.get("tracks") or {}).get("items") or []
    for entry in items:
        item = entry.get("track") if isinstance(entry, dict) else None
        if not isinstance(item, dict):
            continue
        title = item.get("name")
        artists = [a.get("name") for a in (item.get("artists") or []) if isinstance(a, dict) and a.get("name")]
        track_id = item.get("id")
        track_url = (item.get("external_urls") or {}).get("spotify")
        if not track_url and track_id:
            track_url = f"https://open.spotify.com/track/{track_id}"
        if not title or not artists or not track_url:
            continue
        tracks.append({
            "position": len(tracks) + 1,
            "title": str(title),
            "artist": ", ".join(str(a) for a in artists),
            "url": str(track_url),
        })
        if len(tracks) >= TRACK_LIMIT:
            break
    if not tracks:
        raise RefreshError("Spotify API playlist response has no playable tracks.")
    return {
        "title": data["name"],
        "owner": owner.get("display_name") or "Imthiyas✨",
        "url": (data.get("external_urls") or {}).get("spotify") or PLAYLIST_URL,
        "embed_url": EMBED_URL,
        "artwork_url": artwork_url or "",
        "tracks": tracks,
    }


def parse_embed_playlist(page_html: str) -> dict:
    match = re.search(
        r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>',
        page_html,
        re.S,
    )
    if not match:
        raise RefreshError("Spotify embed page has no playlist data.")
    data = json.loads(match.group(1))
    entity = (
        data.get("props", {})
        .get("pageProps", {})
        .get("state", {})
        .get("data", {})
        .get("entity", {})
    )
    if not isinstance(entity, dict) or entity.get("type") != "playlist":
        raise RefreshError("Spotify embed data is not a playlist.")
    sources = (entity.get("coverArt") or {}).get("sources") or []
    artwork_url = sources[0].get("url") if sources and isinstance(sources[0], dict) else ""
    tracks = []
    for item in entity.get("trackList") or []:
        if not isinstance(item, dict):
            continue
        title = item.get("title")
        artist = item.get("subtitle")
        uri = str(item.get("uri") or "")
        track_url = ""
        if uri.startswith("spotify:track:"):
            track_url = "https://open.spotify.com/track/" + uri.split(":")[-1]
        if not title or not artist or not track_url:
            continue
        tracks.append({
            "position": len(tracks) + 1,
            "title": str(title),
            "artist": str(artist),
            "url": track_url,
        })
        if len(tracks) >= TRACK_LIMIT:
            break
    if not tracks:
        raise RefreshError("Spotify embed data has no tracks.")
    return {
        "title": str(entity.get("name") or entity.get("title") or "RÊVERIE"),
        "owner": str(entity.get("subtitle") or "Imthiyas✨"),
        "url": PLAYLIST_URL,
        "embed_url": EMBED_URL,
        "artwork_url": artwork_url or "",
        "tracks": tracks,
    }


def parse_api_profile(data: dict) -> dict:
    if not isinstance(data, dict):
        raise RefreshError("Spotify API profile response is not valid.")
    images = data.get("images") or []
    avatar_url = images[0].get("url") if images and isinstance(images[0], dict) else ""
    return {
        "name": str(data.get("display_name") or data.get("name") or DEFAULT_PROFILE["name"]),
        "avatar_url": str(avatar_url or DEFAULT_PROFILE["avatar_url"]),
    }


def parse_profile_page(page_html: str) -> dict:
    title_match = re.search(r"<title[^>]*>(.*?)</title>", page_html, re.S | re.I)
    image_match = re.search(
        r'<meta\s+property="og:image"\s+content="([^"]+)"', page_html, re.I
    )
    if not title_match or not image_match:
        raise RefreshError("Spotify profile page has no public profile data.")
    name = html.unescape(re.sub(r"\s*on Spotify\s*$", "", title_match.group(1).strip()))
    avatar_url = html.unescape(image_match.group(1))
    if not name or not avatar_url.startswith("https://"):
        raise RefreshError("Spotify profile page data is incomplete.")
    return {"name": name, "avatar_url": avatar_url}


def download_asset(url: str, dest: Path, fetch_bytes_fn=fetch_bytes) -> bool:
    if not url.startswith("https://"):
        raise RefreshError("Refusing to download a non-HTTPS artwork URL.")
    data = fetch_bytes_fn(url, headers={"User-Agent": USER_AGENT})
    if not data or len(data) < 512:
        raise RefreshError("Spotify artwork download is empty.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.read_bytes() == data:
        return False
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(dest)
    return True


def load_snapshot(path: Path = DATA_PATH) -> dict | None:
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict):
        return None
    if not isinstance(data.get("playlist"), dict) or not isinstance(data.get("tracks"), list):
        return None
    return data


def build_snapshot(
    existing: dict | None,
    now: datetime,
    env: dict | None = None,
    fetchers: dict | None = None,
) -> tuple[dict, bool, list[str]]:
    env = env or os.environ
    fetchers = fetchers or {}
    fetch_text_fn = fetchers.get("fetch_text", fetch_text)
    fetch_json_fn = fetchers.get("fetch_json", fetch_json)
    token_fn = fetchers.get("token", fetch_spotify_token)
    download_fn = fetchers.get("download_asset", download_asset)

    errors: list[str] = []
    token = ""
    client_id = env.get("SPOTIFY_CLIENT_ID", "").strip()
    client_secret = env.get("SPOTIFY_CLIENT_SECRET", "").strip()
    secrets = [client_secret, client_id]
    if client_id and client_secret:
        try:
            token = token_fn(client_id, client_secret)
        except Exception as exc:  # noqa: BLE001 - report sanitized failure
            errors.append("Spotify API token: " + sanitize_error(exc, secrets))

    playlist = None
    source = ""
    if token:
        try:
            api_data = fetch_json_fn(
                f"https://api.spotify.com/v1/playlists/{PLAYLIST_ID}?market=US",
                headers={**API_HEADERS, "Authorization": f"Bearer {token}"},
            )
            playlist = parse_api_playlist(api_data)
            source = "Spotify Web API"
        except Exception as exc:  # noqa: BLE001 - fall back to public data
            errors.append("Spotify API playlist: " + sanitize_error(exc, secrets + [token]))

    if playlist is None:
        try:
            page_html = fetch_text_fn(
                f"https://open.spotify.com/embed/playlist/{PLAYLIST_ID}?utm_source=oembed",
                headers={"User-Agent": USER_AGENT},
            )
            playlist = parse_embed_playlist(page_html)
            source = "Spotify public embed"
        except Exception as exc:  # noqa: BLE001 - keep previous snapshot
            errors.append("Spotify embed playlist: " + sanitize_error(exc, secrets))

    if playlist is None:
        if existing and existing.get("tracks") and existing.get("playlist"):
            return existing, False, errors
        raise RefreshError("No Spotify playlist data is available: " + "; ".join(errors))

    profile = dict(DEFAULT_PROFILE)
    if existing and isinstance(existing.get("profile"), dict):
        profile.update(existing["profile"])
    profile_updated = False
    if token:
        try:
            api_profile = fetch_json_fn(
                f"https://api.spotify.com/v1/users/{PROFILE_ID}",
                headers={**API_HEADERS, "Authorization": f"Bearer {token}"},
            )
            parsed = parse_api_profile(api_profile)
            profile.update(parsed)
            profile_updated = True
        except Exception as exc:  # noqa: BLE001 - fall back to public page
            errors.append("Spotify API profile: " + sanitize_error(exc, secrets + [token]))
    if not profile_updated:
        try:
            page_html = fetch_text_fn(PROFILE_URL, headers={"User-Agent": USER_AGENT})
            parsed = parse_profile_page(page_html)
            profile.update(parsed)
        except Exception as exc:  # noqa: BLE001 - keep previous profile
            errors.append("Spotify profile page: " + sanitize_error(exc, secrets))

    snapshot = {
        "schema_version": 1,
        "playlist": {
            "id": PLAYLIST_ID,
            "title": playlist["title"],
            "owner": playlist["owner"],
            "url": playlist["url"],
            "embed_url": playlist.get("embed_url") or EMBED_URL,
            "artwork_url": playlist.get("artwork_url") or "",
            "artwork_asset": COVER_ASSET,
        },
        "profile": {
            "id": PROFILE_ID,
            "name": profile.get("name") or DEFAULT_PROFILE["name"],
            "url": PROFILE_URL,
            "avatar_url": profile.get("avatar_url") or DEFAULT_PROFILE["avatar_url"],
            "avatar_asset": AVATAR_ASSET,
        },
        "tracks": playlist["tracks"],
        "last_successful_refresh": now.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": source,
    }

    downloaded = []
    try:
        if download_fn(snapshot["playlist"]["artwork_url"], ROOT / COVER_ASSET):
            downloaded.append(COVER_ASSET)
    except Exception as exc:  # noqa: BLE001 - keep previous local artwork if present
        if not (ROOT / COVER_ASSET).exists():
            if existing and existing.get("tracks"):
                return existing, False, errors + ["Playlist artwork: " + sanitize_error(exc, secrets)]
            raise RefreshError("Playlist artwork download failed.") from exc
        errors.append("Playlist artwork: " + sanitize_error(exc, secrets))
    try:
        if download_fn(snapshot["profile"]["avatar_url"], ROOT / AVATAR_ASSET):
            downloaded.append(AVATAR_ASSET)
    except Exception as exc:  # noqa: BLE001 - keep previous local avatar if present
        if not (ROOT / AVATAR_ASSET).exists():
            if existing and existing.get("tracks"):
                return existing, False, errors + ["Profile avatar: " + sanitize_error(exc, secrets)]
            raise RefreshError("Profile avatar download failed.") from exc
        errors.append("Profile avatar: " + sanitize_error(exc, secrets))

    return snapshot, True, errors


def render_readme_section(snapshot: dict, newline: str = "\n") -> str:
    playlist = snapshot.get("playlist") or {}
    profile = snapshot.get("profile") or {}
    tracks = snapshot.get("tracks") or []

    def esc(value: object) -> str:
        return html.escape(str(value), quote=True)

    title = esc(playlist.get("title", "RÊVERIE"))
    owner = esc(playlist.get("owner", "Imthiyas✨"))
    name = esc(profile.get("name", "Imthiyas✨"))
    profile_url = esc(profile.get("url") or PROFILE_URL)
    playlist_url = esc(playlist.get("url") or PLAYLIST_URL)
    avatar_asset = esc(profile.get("avatar_asset") or AVATAR_ASSET)
    cover_asset = esc(playlist.get("artwork_asset") or COVER_ASSET)
    pages_url = esc(PAGES_URL)

    track_lines = []
    for index, track in enumerate(tracks, start=1):
        track_title = esc(track.get("title", ""))
        track_artist = esc(track.get("artist", ""))
        track_url = esc(track.get("url", ""))
        track_lines.append(
            f'{index:02d} · <a href="{track_url}">{track_title}</a> — {track_artist}'
        )
    if not track_lines:
        track_lines = ["Playlist tracks open on Spotify."]

    lines = [
        START_MARKER,
        "## 09 // SOUNDTRACK",
        "",
        "*A small window into what accompanies the work.*",
        "",
        '<table width="100%" border="0">',
        "<tr>",
        '<td width="42%" align="center" valign="top">',
        "<p><sub><strong>LISTENING PROFILE</strong></sub></p>",
        (
            f'<a href="{profile_url}"><img src="{avatar_asset}" '
            f'alt="Spotify profile image for {name}" width="104"></a>'
        ),
        f"<h3>{name}</h3>",
        "<p><sub>Spotify profile · Listening identity</sub></p>",
        "<p>Music that accompanies the work: quiet, atmospheric, and close to the grain of thought.</p>",
        (
            f'<p><a href="{profile_url}"><strong>OPEN PROFILE ↗</strong></a><br>'
            f'<a href="{pages_url}">Open the listening room ↗</a></p>'
        ),
        "</td>",
        '<td width="58%" align="left" valign="top">',
        (
            f'<p align="center"><a href="{playlist_url}"><img src="{cover_asset}" '
            f'alt="{title} playlist cover" width="104"></a></p>'
        ),
        f'<h3 align="center">{title}</h3>',
        f'<p align="center"><sub>{owner} · Selected playlist</sub></p>',
        "<p>" + "<br>".join(track_lines) + "</p>",
        (
            f'<p align="center"><a href="{playlist_url}">'
            "<strong>PLAY ON SPOTIFY ↗</strong></a></p>"
        ),
        "</td>",
        "</tr>",
        "</table>",
        "",
        (
            "<p><sub>Illustrative README layout, not a live Spotify player. "
            f'Open the <a href="{pages_url}">listening room</a> for playback.</sub></p>'
        ),
        END_MARKER,
    ]
    return newline.join(lines)


def update_readme(snapshot: dict, readme_path: Path = README_PATH) -> bool:
    if not readme_path.exists():
        return False
    with open(readme_path, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()
    newline = "\r\n" if "\r\n" in text else "\n"
    pattern = re.compile(re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER), re.S)
    if not pattern.search(text):
        # README no longer carries the soundtrack section; keep snapshot/exhibit updates only.
        return False
    section = render_readme_section(snapshot, newline=newline)
    updated = pattern.sub(lambda _match: section, text, count=1)
    if updated == text:
        return False
    with open(readme_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(updated)
    return True


def write_snapshot(snapshot: dict, path: Path = DATA_PATH) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n"
    if path.exists() and path.read_text(encoding="utf-8") == payload:
        return False
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(payload, encoding="utf-8", newline="\n")
    tmp.replace(path)
    return True


def main() -> int:
    existing = load_snapshot()
    now = datetime.now(timezone.utc).replace(microsecond=0)
    try:
        snapshot, refreshed, errors = build_snapshot(existing, now)
    except Exception as exc:  # noqa: BLE001 - keep previous successful snapshot
        print("Soundtrack refresh failed: " + sanitize_error(exc, []))
        return 0 if existing else 1

    for note in errors:
        print("Note: " + note)
    if not refreshed:
        print("Soundtrack refresh failed; kept the last successful snapshot.")
        return 0

    wrote_data = write_snapshot(snapshot)
    wrote_readme = update_readme(snapshot)
    print(
        f"Soundtrack snapshot refreshed via {snapshot.get('source', 'Spotify')}: "
        f"{snapshot['playlist']['title']} ({len(snapshot['tracks'])} tracks)."
    )
    print(
        "Updated files: "
        + ", ".join(
            name
            for name, changed in (
                (DATA_PATH.name, wrote_data),
                ("README.md", wrote_readme),
            )
            if changed
        )
        if (wrote_data or wrote_readme)
        else "no file changes."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
