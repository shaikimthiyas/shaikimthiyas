#!/usr/bin/env python3
"""Keep the Bomberman contribution graph equal to the live GitHub calendar.

The arcade generator clears a 2x2 block around each player spawn. That removes
real contribution bricks at the bottom-right of the grid. This script reads the
public contribution calendar (the same counts and levels GitHub shows on the
profile), restores every active day that has no brick in the generated SVGs,
and reports whether the contribution grid changed since the published SVG.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

GRID_WIDTH = 53
CELL_SIZE = 20
STEP = 22
HEADER_HEIGHT = 15
USER_AGENT = "ProfileLiveRefresh/1.0"
RETRY_DELAYS = (2, 5)
CALENDAR_URL = "https://github.com/users/{user}/contributions?from={year}-01-01&to={year}-12-31"
GRID_BG_NEEDLE = 'fill="url(#bm-grid)"/>'

THEMES = {
    "dark": ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
    "light": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
}
NONZERO_COLORS = {color for palette in THEMES.values() for color in palette[1:]}

TD_RE = re.compile(r"<td\b[^>]*>", re.IGNORECASE)
DATE_ATTR_RE = re.compile(r'data-date="(\d{4}-\d{2}-\d{2})"')
LEVEL_ATTR_RE = re.compile(r'data-level="([0-4])"')
RECT_RE = re.compile(r"<rect\b([^>]*)/?>", re.IGNORECASE)
ATTR_RE = re.compile(r'([\w-]+)="([^"]*)"')


def _get(url: str, timeout: int = 30, attempts: int = len(RETRY_DELAYS) + 1) -> str:
    last_error = None
    for attempt in range(attempts):
        try:
            request = urllib.request.Request(
                url,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept": "text/html,application/xhtml+xml",
                    "Cache-Control": "no-cache",
                },
            )
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read().decode("utf-8", "replace")
        except Exception as exc:  # network, timeout, HTTP error
            last_error = exc
            if attempt < attempts - 1:
                time.sleep(RETRY_DELAYS[min(attempt, len(RETRY_DELAYS) - 1)])
    raise RuntimeError(f"Could not fetch {url}: {last_error}")


def parse_calendar_levels(html: str) -> dict[str, int]:
    """Return {YYYY-MM-DD: level} for every calendar cell in the HTML."""
    levels: dict[str, int] = {}
    for tag in TD_RE.findall(html or ""):
        date_match = DATE_ATTR_RE.search(tag)
        level_match = LEVEL_ATTR_RE.search(tag)
        if not date_match or not level_match:
            continue
        levels[date_match.group(1)] = int(level_match.group(1))
    return levels


def fetch_calendar_levels(
    user: str,
    start: date,
    end: date,
    fetch_text=None,
    min_days: int = 300,
) -> dict[str, int]:
    """Fetch the public contribution calendar for every year in the window."""
    fetch_text = fetch_text or _get
    levels: dict[str, int] = {}
    for year in range(start.year, end.year + 1):
        url = CALENDAR_URL.format(user=user, year=year)
        parsed = parse_calendar_levels(fetch_text(url))
        if len(parsed) < min_days:
            raise RuntimeError(
                f"Contribution calendar for {year} returned {len(parsed)} days, expected at least {min_days}: {url}"
            )
        levels.update(parsed)
    return levels


def grid_start(end: date) -> date:
    """Match the generator: 53 columns ending on the current UTC day."""
    js_weekday = (end.weekday() + 1) % 7  # GitHub weeks start on Sunday.
    return end - timedelta(days=(GRID_WIDTH - 1) * 7 + js_weekday)


def cell_position(day: date, start: date) -> tuple[int, int]:
    week, row = divmod((day - start).days, 7)
    return week * STEP, HEADER_HEIGHT + row * STEP


def active_cells(levels: dict[str, int], start: date, end: date) -> dict[tuple[int, int], int]:
    cells: dict[tuple[int, int], int] = {}
    day = start
    while day <= end:
        level = levels.get(day.isoformat(), 0)
        if level > 0:
            cells[cell_position(day, start)] = max(0, min(level, 4))
        day += timedelta(days=1)
    return cells


def iter_bricks(svg: str):
    for raw_attrs in RECT_RE.findall(svg or ""):
        attrs = dict(ATTR_RE.findall(raw_attrs))
        if attrs.get("width") != str(CELL_SIZE) or attrs.get("height") != str(CELL_SIZE):
            continue
        fill = attrs.get("fill", "").lower()
        if fill not in NONZERO_COLORS:
            continue
        x, y = attrs.get("x", ""), attrs.get("y", "")
        if not x.isdigit() or not y.isdigit():
            continue
        yield int(x), int(y), fill


def brick_coordinates(svg: str) -> set[tuple[int, int]]:
    return {(x, y) for x, y, _ in iter_bricks(svg)}


def grid_signature(svg: str) -> str:
    """Stable hash of the contribution grid, ignoring the random game animation."""
    bricks = sorted(iter_bricks(svg))
    payload = ";".join(f"{x},{y},{color}" for x, y, color in bricks)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def detect_theme(svg: str) -> str:
    return "dark" if 'fill="#0d1117"' in (svg or "") else "light"


def restore_cells(
    svg: str, active: dict[tuple[int, int], int], palette: list[str]
) -> tuple[str, int, int]:
    """Insert bricks for active days that the generator removed. Idempotent."""
    existing = brick_coordinates(svg)
    missing = [(position, level) for position, level in sorted(active.items()) if position not in existing]
    if not missing:
        return svg, 0, len(existing)
    insert_at = svg.find(GRID_BG_NEEDLE)
    if insert_at == -1:
        raise RuntimeError("Bomberman SVG does not contain the expected grid background.")
    insert_at += len(GRID_BG_NEEDLE)
    rects = "".join(
        f'<rect x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" rx="3" fill="{palette[level]}"/>'
        for (x, y), level in missing
    )
    return svg[:insert_at] + rects + svg[insert_at:], len(missing), len(existing) + len(missing)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Restore contribution cells removed by Bomberman spawn clearing.")
    parser.add_argument("--user", required=True, help="GitHub username")
    parser.add_argument("svgs", nargs="+", help="Generated Bomberman SVG files")
    parser.add_argument("--previous-url", default=None, help="URL of the published dark SVG")
    parser.add_argument("--previous-svg", default=None, help="Local copy of the published dark SVG")
    parser.add_argument("--output", default=None, help="File for step outputs (for example $GITHUB_OUTPUT)")
    parser.add_argument("--today", default=None, help="UTC date override, YYYY-MM-DD")
    args = parser.parse_args(argv)

    end = date.fromisoformat(args.today) if args.today else datetime.now(timezone.utc).date()
    start = grid_start(end)
    levels = fetch_calendar_levels(args.user, start, end)
    active = active_cells(levels, start, end)

    signatures: dict[str, str] = {}
    restored_total = 0
    for raw_path in args.svgs:
        path = Path(raw_path)
        svg = path.read_text(encoding="utf-8")
        theme = detect_theme(svg)
        new_svg, restored, total_bricks = restore_cells(svg, active, THEMES[theme])
        if new_svg != svg:
            path.write_text(new_svg, encoding="utf-8", newline="\n")
        signature = grid_signature(new_svg)
        signatures[theme] = signature
        restored_total += restored
        print(
            f"{path.name}: {total_bricks} bricks ({restored} restored), "
            f"{len(active)} active days in {start.isoformat()}..{end.isoformat()}, signature {signature[:12]}"
        )

    new_signature = signatures.get("dark") or next(iter(signatures.values()), "")
    previous_signature = None
    try:
        if args.previous_svg:
            previous_signature = grid_signature(Path(args.previous_svg).read_text(encoding="utf-8"))
        elif args.previous_url:
            previous_signature = grid_signature(_get(args.previous_url, timeout=20, attempts=1))
    except Exception as exc:
        print(f"Previous published grid unavailable ({exc}); publishing.")
    changed = previous_signature != new_signature
    print(f"Grid changed: {'true' if changed else 'false'}")

    if args.output:
        with open(args.output, "a", encoding="utf-8") as handle:
            handle.write(f"changed={'true' if changed else 'false'}\n")
            handle.write(f"grid_signature={new_signature}\n")
            handle.write(f"restored={restored_total}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
