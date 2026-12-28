#!/usr/bin/env python3
"""Collect verified engineering telemetry and render the README SVG plate.

Data comes only from the GitHub REST API and configured HTTP health endpoints.
No test counts, uptime, or latency values are hardcoded in this file.
"""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

SCHEMA_VERSION = 1
API_BASE = "https://api.github.com"
USER_AGENT = "ProfileTelemetryBot/1.0"
DEFAULT_TIMEOUT = 15
HEALTH_TIMEOUT = 60
HEALTH_RETRY_DELAYS = (3, 8)
RETRYABLE_HEALTH_STATUS = {403, 408, 425, 429, 500, 502, 503, 504}
SAVE_INTERVAL_HOURS = 6
TIMESTAMP_KEYS = {"generated_at", "fetched_at", "checked_at"}
README_REFRESH_START = "<!-- TELEMETRY:LAST-REFRESHED:START -->"
README_REFRESH_END = "<!-- TELEMETRY:LAST-REFRESHED:END -->"

PROJECTS = [
    {
        "id": "cambium",
        "name": "Cambium Research",
        "repository": "shaikimthiyas/cambium-research",
        "related_repositories": ["kalviumcommunity/S92_Imthiyas_Capstone_Cambium"],
        "health_checks": [
            {"name": "Web app", "url": "https://cambium-research.vercel.app"},
            {"name": "API health", "url": "https://cambium-api-ufj3.onrender.com/health"},
        ],
    },
    {
        "id": "horologium",
        "name": "Horologium",
        "repository": "shaikimthiyas/horologium",
        "related_repositories": [],
        "health_checks": [],
    },
]


def utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sanitize_error(message, token=None) -> str:
    text = str(message or "")
    if token:
        text = text.replace(str(token), "[redacted]")
    return text[:240]


def _request(url: str, token=None, timeout: int = DEFAULT_TIMEOUT):
    is_api = "api.github.com" in url
    headers = {
        "Accept": "application/vnd.github+json" if is_api else "application/json, text/plain, */*",
        "User-Agent": USER_AGENT,
    }
    if is_api and token:
        headers["Authorization"] = f"Bearer {token}"
    else:
        headers["Cache-Control"] = "no-cache"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.status, response.read()


def fetch_json(url: str, token=None, timeout: int = DEFAULT_TIMEOUT):
    """Return (data, error). Never raises for network or HTTP failures."""
    try:
        _, body = _request(url, token, timeout)
        return json.loads(body.decode("utf-8")), None
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", "replace")[:120]
        except Exception:
            pass
        short_url = url.split("?")[0]
        return None, sanitize_error(f"HTTP {exc.code} for {short_url}: {detail}", token)
    except Exception as exc:  # network, timeout, bad JSON
        return None, sanitize_error(f"{type(exc).__name__}: {exc}", token)


def fetch_status(url: str, timeout: int = DEFAULT_TIMEOUT):
    """Return (http_status, error). HTTP error codes are real status values."""
    try:
        status, _ = _request(url, None, timeout)
        return status, None
    except urllib.error.HTTPError as exc:
        return exc.code, None
    except Exception as exc:
        return None, sanitize_error(f"{type(exc).__name__}: {exc}")


def fetch_commit_count(
    full_name: str,
    since: datetime,
    token=None,
    json_get=fetch_json,
    max_pages: int = 6,
    per_page: int = 100,
):
    total = 0
    page = 1
    truncated = False
    while page <= max_pages:
        query = urllib.parse.urlencode(
            {"since": iso(since), "per_page": per_page, "page": page}
        )
        url = f"{API_BASE}/repos/{full_name}/commits?{query}"
        data, err = json_get(url, token)
        if err or not isinstance(data, list):
            return {
                "state": "unavailable",
                "count": None,
                "truncated": False,
                "error": sanitize_error(err or "Unexpected response", token),
            }
        total += len(data)
        if len(data) < per_page:
            break
        if page == max_pages:
            truncated = True
            break
        page += 1
    return {"state": "ok", "count": total, "truncated": truncated, "error": None}


def collect_health(
    checks,
    now: datetime,
    status_get=fetch_status,
    timeout: int = HEALTH_TIMEOUT,
    sleep=None,
):
    """Check each URL and retry transient failures such as cold starts or 429 challenges."""
    sleep = sleep or time.sleep
    results = []
    for check in checks or []:
        code = None
        err = None
        for attempt in range(len(HEALTH_RETRY_DELAYS) + 1):
            code, err = status_get(check["url"], timeout=timeout)
            ok = isinstance(code, int) and 200 <= code < 400
            if ok:
                break
            retryable = code is None or code in RETRYABLE_HEALTH_STATUS
            if not retryable or attempt == len(HEALTH_RETRY_DELAYS):
                break
            sleep(HEALTH_RETRY_DELAYS[attempt])
        ok = isinstance(code, int) and 200 <= code < 400
        results.append(
            {
                "name": check["name"],
                "url": check["url"],
                "state": "ok" if ok else "unavailable",
                "http_status": code,
                "checked_at": iso(now),
                "error": None if ok else sanitize_error(err),
            }
        )
    return results


def collect_project(
    project: dict,
    now: datetime,
    token=None,
    json_get=fetch_json,
    status_get=fetch_status,
):
    full_name = project["repository"]
    fetched_at = iso(now)
    repo_data, repo_err = json_get(f"{API_BASE}/repos/{full_name}", token)

    repository = {
        "state": "unavailable",
        "full_name": full_name,
        "url": f"https://github.com/{full_name}",
        "description": None,
        "pushed_at": None,
        "created_at": None,
        "default_branch": None,
        "primary_language": None,
        "stars": None,
        "forks": None,
        "open_issues_and_prs": None,
        "fetched_at": fetched_at,
        "error": None,
    }
    languages = {"state": "unavailable", "fetched_at": fetched_at, "bytes": None, "top": [], "error": None}
    commits = {
        "last_30d": {"state": "unavailable", "count": None, "truncated": False, "fetched_at": fetched_at, "error": None},
        "last_12m": {"state": "unavailable", "count": None, "truncated": False, "fetched_at": fetched_at, "error": None},
    }
    ci = {
        "state": "unavailable",
        "fetched_at": fetched_at,
        "name": None,
        "conclusion": None,
        "status": None,
        "event": None,
        "head_branch": None,
        "run_updated_at": None,
        "url": None,
        "error": None,
    }

    if repo_err or not isinstance(repo_data, dict):
        repository["error"] = sanitize_error(repo_err or "Unexpected response", token)
        languages["error"] = "Repository metadata unavailable"
        commits["last_30d"]["error"] = "Repository metadata unavailable"
        commits["last_12m"]["error"] = "Repository metadata unavailable"
        ci["error"] = "Repository metadata unavailable"
    else:
        repository.update(
            {
                "state": "ok",
                "description": repo_data.get("description"),
                "pushed_at": repo_data.get("pushed_at"),
                "created_at": repo_data.get("created_at"),
                "default_branch": repo_data.get("default_branch"),
                "primary_language": repo_data.get("language"),
                "stars": repo_data.get("stargazers_count"),
                "forks": repo_data.get("forks_count"),
                "open_issues_and_prs": repo_data.get("open_issues_count"),
            }
        )

        lang_data, lang_err = json_get(f"{API_BASE}/repos/{full_name}/languages", token)
        if lang_err or not isinstance(lang_data, dict):
            languages["error"] = sanitize_error(lang_err or "Unexpected response", token)
        else:
            clean = {str(k): int(v) for k, v in lang_data.items() if isinstance(v, (int, float))}
            total = sum(clean.values())
            top = []
            if total > 0:
                for name, value in sorted(clean.items(), key=lambda item: (-item[1], item[0]))[:5]:
                    top.append(
                        {
                            "language": name,
                            "bytes": value,
                            "share_percent": round(value * 100.0 / total, 1),
                        }
                    )
            languages.update(
                {
                    "state": "ok",
                    "bytes": clean,
                    "top": top,
                    "error": None,
                }
            )

        c30 = fetch_commit_count(full_name, now - timedelta(days=30), token, json_get)
        c12 = fetch_commit_count(full_name, now - timedelta(days=365), token, json_get)
        commits["last_30d"].update(c30)
        commits["last_30d"]["fetched_at"] = fetched_at
        commits["last_12m"].update(c12)
        commits["last_12m"]["fetched_at"] = fetched_at

        query = urllib.parse.urlencode({"status": "completed", "per_page": 1})
        runs_data, runs_err = json_get(
            f"{API_BASE}/repos/{full_name}/actions/runs?{query}", token
        )
        if runs_err or not isinstance(runs_data, dict):
            ci["error"] = sanitize_error(runs_err or "Unexpected response", token)
        else:
            runs = runs_data.get("workflow_runs") or []
            if not runs:
                ci["error"] = "No completed workflow runs returned"
            else:
                run = runs[0]
                ci.update(
                    {
                        "state": "ok",
                        "name": run.get("name"),
                        "conclusion": run.get("conclusion"),
                        "status": run.get("status"),
                        "event": run.get("event"),
                        "head_branch": run.get("head_branch"),
                        "run_updated_at": run.get("updated_at"),
                        "url": run.get("html_url"),
                        "error": None,
                    }
                )

    return {
        "id": project["id"],
        "name": project["name"],
        "repository": repository,
        "related_repositories": list(project.get("related_repositories") or []),
        "languages": languages,
        "commits": commits,
        "ci": ci,
        "health": collect_health(project.get("health_checks") or [], now, status_get),
    }


def build_snapshot(
    now=None,
    token=None,
    json_get=fetch_json,
    status_get=fetch_status,
    projects=None,
):
    now = now or utc_now()
    project_configs = PROJECTS if projects is None else projects
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": iso(now),
        "source": "GitHub REST API v3 and configured HTTP health endpoints",
        "projects": [
            collect_project(project, now, token, json_get, status_get)
            for project in project_configs
        ],
    }


def stable_state(snapshot):
    """Remove volatile timestamps so unchanged data does not create commits."""
    def strip(value):
        if isinstance(value, dict):
            return {k: strip(v) for k, v in value.items() if k not in TIMESTAMP_KEYS}
        if isinstance(value, list):
            return [strip(v) for v in value]
        return value

    return strip(snapshot)


def same_telemetry_state(old, new) -> bool:
    if not isinstance(old, dict) or not isinstance(new, dict):
        return False
    old_text = json.dumps(stable_state(old), sort_keys=True, separators=(",", ":"))
    new_text = json.dumps(stable_state(new), sort_keys=True, separators=(",", ":"))
    return old_text == new_text


def format_timestamp(value) -> str:
    if not value:
        return "UNKNOWN TIME"
    try:
        dt = datetime.strptime(str(value), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        return dt.strftime("%d %b %Y / %H:%M UTC").upper()
    except ValueError:
        return str(value).upper()


def _shorten(text: str, limit: int = 38) -> str:
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def summarize(snapshot: dict) -> dict:
    projects = snapshot.get("projects") or []
    names = [str(p.get("name") or p.get("id") or "?") for p in projects]

    counts = []
    commits_truncated = False
    commits_missing = 0
    for project in projects:
        commit_data = ((project.get("commits") or {}).get("last_30d")) or {}
        if commit_data.get("state") == "ok" and isinstance(commit_data.get("count"), int):
            counts.append(commit_data["count"])
            commits_truncated = commits_truncated or bool(commit_data.get("truncated"))
        else:
            commits_missing += 1
    if counts:
        commits_value = f"{sum(counts)}{'+' if commits_truncated else ''}"
        commits_sub = "LAST 30 DAYS"
        if commits_missing:
            commits_sub += f" / {commits_missing} UNAVAILABLE"
    else:
        commits_value = "UNAVAILABLE"
        commits_sub = "GITHUB COMMIT API"

    passed = 0
    failed = 0
    unknown = 0
    for project in projects:
        ci = project.get("ci") or {}
        conclusion = ci.get("conclusion") if ci.get("state") == "ok" else None
        if conclusion == "success":
            passed += 1
        elif conclusion in {
            "failure",
            "cancelled",
            "timed_out",
            "startup_failure",
            "action_required",
        }:
            failed += 1
        else:
            unknown += 1
    if passed + failed == 0:
        ci_value = "UNAVAILABLE"
        ci_sub = "NO COMPLETED CI RUNS"
    else:
        ci_value = f"{passed} PASS / {failed} FAIL"
        ci_sub = "LATEST COMPLETED RUNS"
        if unknown:
            ci_sub += f" / {unknown} UNKNOWN"

    checks = [h for p in projects for h in (p.get("health") or [])]
    health_status = "idle"
    if checks:
        ok = sum(1 for h in checks if h.get("state") == "ok")
        health_value = f"{ok} / {len(checks)} OK"
        health_sub = "CONFIGURED ENDPOINTS"
        health_status = "ok" if ok == len(checks) else "warn"
    else:
        health_value = "NOT CONFIGURED"
        health_sub = "NO HEALTH ENDPOINTS"

    if passed + failed == 0:
        ci_status = "idle"
    elif failed:
        ci_status = "warn"
    else:
        ci_status = "ok"

    return {
        "projects_value": str(len(projects)),
        "projects_sub": _shorten(" / ".join(names)) if names else "NO TRACKED PROJECTS",
        "projects_status": "ok" if projects else "idle",
        "commits_value": commits_value,
        "commits_sub": commits_sub,
        "commits_status": "ok" if commits_value != "UNAVAILABLE" else "idle",
        "ci_value": ci_value,
        "ci_sub": ci_sub,
        "ci_status": ci_status,
        "health_value": health_value,
        "health_sub": health_sub,
        "health_status": health_status,
        "updated": format_timestamp(snapshot.get("generated_at")),
    }


def _status_dot(status: str, x: int, y: int) -> str:
    cls = status if status in {"ok", "warn", "idle"} else "idle"
    return (
        f'<circle class="ring {cls}" cx="{x}" cy="{y}" r="4" fill="none" stroke="currentColor" stroke-width="1"/>'
        f'<circle class="core {cls}" cx="{x}" cy="{y}" r="3" fill="currentColor"/>'
    )


def render_svg(snapshot: dict) -> str:
    """Render one animated SVG plate in a silver-grey stone palette."""
    s = summarize(snapshot)
    date_part, _, time_part = s["updated"].partition(" / ")
    if not time_part:
        time_part = "UNKNOWN TIME"
    sync_sub = _shorten(time_part + " / SAVED SNAPSHOT", 36)
    aria = (
        "Engineering telemetry: "
        f"{s['projects_value']} tracked projects, "
        f"{s['commits_value']} commits in the last 30 days, "
        f"{s['ci_value']} latest CI, "
        f"{s['health_value']} live checks. "
        f"Last updated {s['updated']}."
    )
    esc = escape
    top = lambda i: 8 + i * 198  # noqa: E731
    dot = lambda key, x: _status_dot(s[key], x, 17)  # noqa: E731

    cells = [
        ("01 / TRACKED PROJECTS", s["projects_status"], s["projects_value"], s["projects_sub"]),
        ("02 / COMMITS / 30D", s["commits_status"], s["commits_value"], s["commits_sub"]),
        ("03 / CI LATEST COMPLETED", s["ci_status"], s["ci_value"], s["ci_sub"]),
        ("04 / LIVE CHECKS", s["health_status"], s["health_value"], s["health_sub"]),
        ("05 / LAST SYNC", "ok", date_part, sync_sub),
    ]
    boxes = []
    for i, (label, status, value, sub) in enumerate(cells):
        x = top(i)
        boxes.append(
            f'''  <g transform="translate({x}, 8)">
    <rect width="192" height="122" rx="5" fill="#181B1F" stroke="#2D3238" stroke-width="0.9"/>
    <rect x="0.5" y="0.5" width="191" height="2" rx="1" fill="url(#silver-top)" opacity="0.85"/>
    <text x="14" y="25" class="lbl">{esc(label)}</text>
    {_status_dot(status, 176, 21)}
    <text x="14" y="61" class="val">{esc(value)}</text>
    <text x="14" y="84" class="sub">{esc(sub)}</text>
    <line x1="14" y1="101" x2="178" y2="101" stroke="#252A2F" stroke-width="0.8"/>
    <rect x="14" y="108" width="52" height="2" rx="1" fill="#3B4249"/>
    <rect x="70" y="108" width="16" height="2" rx="1" fill="url(#silver-top)" opacity="0.9"/>
    <rect x="90" y="108" width="6" height="2" rx="1" fill="#3B4249"/>
  </g>'''
        )
    box_markup = "\n".join(boxes)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="160" viewBox="0 0 1000 160" role="img" aria-label="{esc(aria, {chr(34): '&quot;'})}">
  <title>Engineering Telemetry</title>
  <defs>
    <style>
      .lbl {{ font-family: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 7.8px; font-weight: 600; fill: #A9B2BA; letter-spacing: 1.05px; }}
      .val {{ font-family: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 18.5px; font-weight: 700; fill: #ECEFF1; }}
      .sub {{ font-family: 'Inter', -apple-system, 'Segoe UI', Roboto, sans-serif; font-size: 8.8px; fill: #87909A; letter-spacing: 0.25px; }}
      .foot {{ font-family: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 8.2px; fill: #737C85; letter-spacing: 0.6px; }}
      .core {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.8s ease-in-out infinite; }}
      .ring {{ transform-box: fill-box; transform-origin: center; animation: ripple 2.8s ease-out infinite; }}
      .ok {{ color: #B9C3CC; }}
      .warn {{ color: #C46A55; }}
      .idle {{ color: #6E767E; animation: none; }}
      .scan {{ animation: scan 8s linear infinite; }}
      .blink {{ animation: blink 2.2s steps(1, end) infinite; }}
      @keyframes scan {{ 0% {{ transform: translateX(-220px); }} 100% {{ transform: translateX(1040px); }} }}
      @keyframes pulse {{ 0%, 100% {{ opacity: .45; transform: scale(.8); }} 50% {{ opacity: 1; transform: scale(1.15); }} }}
      @keyframes ripple {{ 0% {{ opacity: .55; transform: scale(.6); }} 100% {{ opacity: 0; transform: scale(2.5); }} }}
      @keyframes blink {{ 0%, 55% {{ opacity: 1; }} 56%, 100% {{ opacity: .25; }} }}
      @media (prefers-reduced-motion: reduce) {{ .core, .ring, .scan, .blink {{ animation: none; }} }}
    </style>
    <clipPath id="plate-clip"><rect width="1000" height="160" rx="5"/></clipPath>
    <linearGradient id="scan-grad" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0" stop-color="#D7DDE2" stop-opacity="0"/>
      <stop offset=".5" stop-color="#D7DDE2" stop-opacity=".10"/>
      <stop offset="1" stop-color="#D7DDE2" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="silver-top" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0" stop-color="#69727B"/>
      <stop offset=".45" stop-color="#DCE1E6"/>
      <stop offset="1" stop-color="#7F8891"/>
    </linearGradient>
  </defs>

  <rect width="1000" height="160" rx="5" fill="#141518"/>
  <rect x="0.5" y="0.5" width="999" height="159" rx="4.5" fill="none" stroke="#30353B" stroke-width="1"/>
  <g clip-path="url(#plate-clip)"><rect class="scan" x="-220" y="0" width="220" height="160" fill="url(#scan-grad)"/></g>
{box_markup}
  <line x1="8" y1="140" x2="992" y2="140" stroke="#282D32" stroke-width="0.9" stroke-dasharray="2 8" stroke-linecap="round"/>
  <circle class="core ok" cx="13" cy="151" r="2.2" fill="currentColor"/>
  <text x="22" y="154" class="foot">SILVER STONE PLATE / SCHEMA V1 / LAST UPDATED {esc(s['updated'])} / SOURCE: assets/data/engineering-data.json</text>
  <text x="992" y="154" text-anchor="end" class="foot">GITHUB SCHEDULE / BEST EFFORT / 30 MIN TARGET</text>
</svg>
'''


def render_readme_refresh_line(snapshot: dict) -> str:
    updated = format_timestamp(snapshot.get("generated_at"))
    return (
        f"*Engineering telemetry last saved snapshot: {updated}. "
        "Only the built-in GitHub Actions schedules refresh the cards: telemetry and stats target every 30 minutes, "
        "the activity graph hourly, and the arcade every 3 hours. GitHub can delay or skip these runs. "
        "No outside trigger is set up. "
        "A new snapshot is saved when data changes or the last sync is over 6 hours old. "
        "Source: GitHub REST API data and configured HTTP health checks. "
        "Raw data: [engineering-data.json](assets/data/engineering-data.json).*"
    )


def update_readme_timestamp(readme_path: Path, snapshot: dict) -> bool:
    """Keep the README refresh line in sync with the telemetry snapshot."""
    path = Path(readme_path)
    if not path.exists():
        return False

    with path.open("r", encoding="utf-8", newline="") as handle:
        text = handle.read()

    start = text.find(README_REFRESH_START)
    end = text.find(README_REFRESH_END)
    if start == -1 or end == -1 or end < start:
        return False

    newline = "\r\n" if "\r\n" in text else "\n"
    replacement = (
        f"{README_REFRESH_START}{newline}"
        f"{render_readme_refresh_line(snapshot)}{newline}"
        f"{README_REFRESH_END}"
    )
    new_text = text[:start] + replacement + text[end + len(README_REFRESH_END):]
    if new_text == text:
        return False

    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(new_text)
    return True


def should_write(existing, snapshot: dict, now=None, interval_hours: int = SAVE_INTERVAL_HOURS) -> bool:
    """Save fresh timestamps only when data changed or the saved sync is old."""
    if not isinstance(existing, dict):
        return True
    if not same_telemetry_state(existing, snapshot):
        return True
    now = now or utc_now()
    try:
        saved = datetime.strptime(str(existing.get("generated_at")), "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=timezone.utc
        )
    except ValueError:
        return True
    return now - saved >= timedelta(hours=interval_hours)


def write_outputs(snapshot: dict, data_path: Path, svg_path: Path):
    """Write JSON + SVG with fresh sync timestamps. Returns (state_changed, data)."""
    existing = None
    if data_path.exists():
        try:
            existing = json.loads(data_path.read_text(encoding="utf-8"))
        except Exception:
            existing = None

    try:
        now = datetime.strptime(str(snapshot.get("generated_at")), "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=timezone.utc
        )
    except ValueError:
        now = utc_now()

    changed = existing is None or not same_telemetry_state(existing, snapshot)
    if not should_write(existing, snapshot, now):
        return False, existing

    data_path.parent.mkdir(parents=True, exist_ok=True)
    data_path.write_text(
        json.dumps(snapshot, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(render_svg(snapshot), encoding="utf-8", newline="\n")
    return changed, snapshot


def main() -> int:
    base_dir = Path(__file__).resolve().parents[2]
    data_path = base_dir / "assets" / "data" / "engineering-data.json"
    svg_path = base_dir / "assets" / "engineering-telemetry.svg"
    readme_path = base_dir / "README.md"
    token = os.environ.get("GITHUB_TOKEN") or None

    snapshot = build_snapshot(now=utc_now(), token=token)
    changed, current = write_outputs(snapshot, data_path, svg_path)
    readme_changed = update_readme_timestamp(readme_path, current)
    summary = summarize(current)
    print("Engineering telemetry updated." if changed else "No commit needed: data unchanged and last sync is under 6 hours old.")
    print("README refresh timestamp updated." if readme_changed else "README refresh timestamp unchanged.")
    print(f"Tracked projects: {summary['projects_value']}")
    print(f"Commits / 30d: {summary['commits_value']}")
    print(f"CI latest completed: {summary['ci_value']}")
    print(f"Live checks: {summary['health_value']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
