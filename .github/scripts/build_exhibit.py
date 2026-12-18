#!/usr/bin/env python3
"""Build the self-contained interactive exhibit page.

Reads the HTML template, the plain logo mark SVGs, and the telemetry JSON
snapshot. Writes one HTML file with icons as data URIs and the snapshot as an
embedded fallback. On GitHub Pages, the page also fetches
assets/data/engineering-data.json for fresh data.
"""

from __future__ import annotations

import argparse
import base64
import json
import sys
from pathlib import Path

PLACEHOLDER = "/*__EXHIBIT_BOOTSTRAP__*/"


def build_page(template_path: Path, matrix_dir: Path, data_path: Path) -> str:
    template = template_path.read_text(encoding="utf-8")
    if PLACEHOLDER not in template:
        raise ValueError(f"Missing placeholder {PLACEHOLDER} in {template_path}")

    icons = {}
    for svg_path in sorted(matrix_dir.glob("*.svg")):
        encoded = base64.b64encode(svg_path.read_bytes()).decode("ascii")
        icons[svg_path.stem] = "data:image/svg+xml;base64," + encoded
    if not icons:
        raise ValueError(f"No matrix SVG marks found in {matrix_dir}")

    snapshot = json.loads(data_path.read_text(encoding="utf-8"))
    if not isinstance(snapshot, dict) or not isinstance(snapshot.get("projects"), list):
        raise ValueError(f"Unexpected telemetry snapshot in {data_path}")

    bootstrap = {
        "icons": icons,
        "telemetry": snapshot,
    }
    payload = json.dumps(bootstrap, ensure_ascii=False, separators=(",", ":"))
    # Prevent a literal </script> or other HTML tags inside the inline script.
    payload = payload.replace("<", "\\u003c")
    html = template.replace(PLACEHOLDER, "window.__EXHIBIT_BOOTSTRAP__ = " + payload + ";")

    plate_path = data_path.parents[1] / "engineering-telemetry.svg"
    if plate_path.exists():
        plate = "data:image/svg+xml;base64," + base64.b64encode(plate_path.read_bytes()).decode("ascii")
        html = html.replace('src="assets/engineering-telemetry.svg"', f'src="{plate}"')

    object_path = data_path.parents[1] / "face-fragment-tight.png"
    if object_path.exists():
        obj = "data:image/png;base64," + base64.b64encode(object_path.read_bytes()).decode("ascii")
        html = html.replace('src="assets/face-fragment-tight.png"', f'src="{obj}"')

    avatar_path = data_path.parents[1] / "soundtrack" / "profile-avatar.jpg"
    if avatar_path.exists():
        avatar = "data:image/jpeg;base64," + base64.b64encode(avatar_path.read_bytes()).decode("ascii")
        html = html.replace('src="assets/soundtrack/profile-avatar.jpg"', f'src="{avatar}"')
    return html


def main() -> int:
    base_dir = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description="Build the interactive exhibit HTML.")
    parser.add_argument("--out", required=True, help="Output HTML file path.")
    parser.add_argument(
        "--template",
        default=str(base_dir / "site" / "exhibit.template.html"),
        help="Exhibit HTML template path.",
    )
    parser.add_argument(
        "--matrix-dir",
        default=str(base_dir / "assets" / "matrix"),
        help="Directory with plain logo mark SVGs.",
    )
    parser.add_argument(
        "--data",
        default=str(base_dir / "assets" / "data" / "engineering-data.json"),
        help="Telemetry JSON snapshot path.",
    )
    args = parser.parse_args()

    html = build_page(Path(args.template), Path(args.matrix_dir), Path(args.data))
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8", newline="\n")
    print(f"Built exhibit: {out_path} ({len(html)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
