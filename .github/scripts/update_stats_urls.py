#!/usr/bin/env python3
"""Add a date-based cache-busting parameter to external stats image URLs in README."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
FILES = [BASE_DIR / "README.md", BASE_DIR / "docs" / "content" / "02-readme-draft.md"]

MARKERS = [
    "github-readme-stats.vercel.app",
    "github-readme-streak-stats.herokuapp.com",
]


def bust_url(url: str, date: str) -> str:
    if "v=" in url:
        # Replace existing v= value
        import re
        url = re.sub(r"([?&]v=)[^&\"]*", r"\g<1>" + date, url)
    else:
        sep = "&" if "?" in url else "?"
        url = url + sep + "v=" + date
    return url


def process_line(line: str, date: str) -> str:
    for marker in MARKERS:
        if marker in line and 'src="' in line:
            # Find the URL between src=" and "
            prefix, sep, rest = line.partition('src="')
            if not sep:
                continue
            url, close, suffix = rest.partition('"')
            if not close:
                continue
            new_url = bust_url(url, date)
            line = prefix + 'src="' + new_url + '"' + suffix
    return line


def main() -> int:
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    for path in FILES:
        if not path.exists():
            continue
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        new_lines = [process_line(line, date) for line in lines]
        new_text = "".join(new_lines)
        old_text = "".join(lines)
        if new_text != old_text:
            path.write_text(new_text, encoding="utf-8", newline="\n")
            print(f"Updated {path}")
        else:
            print(f"No changes for {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
