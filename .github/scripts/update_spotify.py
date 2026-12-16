#!/usr/bin/env python3
"""Fetch Spotify top tracks and render an SVG plate for the README."""

from __future__ import annotations

import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

API_TOKEN_URL = "https://accounts.spotify.com/api/token"
API_TOP_TRACKS_URL = "https://api.spotify.com/v1/me/top/tracks"
USER_AGENT = "SpotifyTopTracksBot/1.0"
DEFAULT_TIMEOUT = 15


def utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _request(url, headers=None, data=None, timeout=DEFAULT_TIMEOUT):
    req = urllib.request.Request(url, headers=headers or {}, data=data)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read()


def get_access_token(client_id, client_secret, refresh_token):
    auth = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()
    headers = {
        "Authorization": f"Basic {auth}",
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": USER_AGENT,
    }
    body = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "refresh_token": refresh_token,
    }).encode()
    try:
        _, resp = _request(API_TOKEN_URL, headers=headers, data=body)
        data = json.loads(resp.decode("utf-8"))
        return data.get("access_token"), None
    except Exception as exc:
        return None, str(exc)


def fetch_top_tracks(access_token, limit=10):
    headers = {
        "Authorization": f"Bearer {access_token}",
        "User-Agent": USER_AGENT,
    }
    url = f"{API_TOP_TRACKS_URL}?limit={limit}&time_range=short_term"
    try:
        _, resp = _request(url, headers=headers)
        data = json.loads(resp.decode("utf-8"))
        return data.get("items", []), None
    except Exception as exc:
        return [], str(exc)


def render_svg(tracks, generated_at):
    esc = escape
    lines = []
    for i, t in enumerate(tracks[:10]):
        name = t.get("name", "Unknown")
        artists = ", ".join(a.get("name", "") for a in t.get("artists", []))
        lines.append(f"  <text x=\"14\" y=\"{30 + i * 22}\" class=\"track\">{i+1}. {esc(name)} — {esc(artists)}</text>")
    tracks_markup = "\n".join(lines) if lines else "  <text x=\"14\" y=\"40\" class=\"track\">No tracks available</text>"

    aria = f"Spotify top tracks, last updated {generated_at}."
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="{40 + len(tracks[:10]) * 22}" viewBox="0 0 600 {40 + len(tracks[:10]) * 22}" role="img" aria-label="{esc(aria)}">
  <title>Spotify Top Tracks</title>
  <defs>
    <style>
      .title {{ font-family: 'IBM Plex Mono', monospace; font-size: 12px; font-weight: 700; fill: #ECEFF1; }}
      .track {{ font-family: 'Inter', sans-serif; font-size: 11px; fill: #A9B2BA; }}
      .foot {{ font-family: 'IBM Plex Mono', monospace; font-size: 8px; fill: #737C85; }}
    </style>
  </defs>
  <rect width="600" height="{40 + len(tracks[:10]) * 22}" rx="5" fill="#141518"/>
  <rect x="0.5" y="0.5" width="599" height="{39 + len(tracks[:10]) * 22}" rx="4.5" fill="none" stroke="#30353B" stroke-width="1"/>
  <text x="14" y="20" class="title">SPOTIFY TOP TRACKS (LAST 4 WEEKS)</text>
{tracks_markup}
  <text x="14" y="{32 + len(tracks[:10]) * 22}" class="foot">LAST UPDATED {esc(generated_at)}</text>
</svg>
'''


def main() -> int:
    base_dir = Path(__file__).resolve().parents[2]
    svg_path = base_dir / "assets" / "spotify-top-tracks.svg"

    client_id = os.environ.get("SPOTIFY_CLIENT_ID")
    client_secret = os.environ.get("SPOTIFY_CLIENT_SECRET")
    refresh_token = os.environ.get("SPOTIFY_REFRESH_TOKEN")

    if not all([client_id, client_secret, refresh_token]):
        print("Missing Spotify credentials. Set SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET, SPOTIFY_REFRESH_TOKEN.")
        return 1

    token, err = get_access_token(client_id, client_secret, refresh_token)
    if err or not token:
        print(f"Failed to get access token: {err}")
        return 1

    tracks, err = fetch_top_tracks(token)
    if err:
        print(f"Failed to fetch top tracks: {err}")
        return 1

    generated_at = iso(utc_now())
    svg = render_svg(tracks, generated_at)
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(svg, encoding="utf-8", newline="\n")
    print(f"Wrote {svg_path} with {len(tracks)} tracks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
