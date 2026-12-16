#!/usr/bin/env python3
"""Recolour the trophy card SVG into a silver-grey stone palette.

The trophy action accepts theme presets only. This script runs after generation
and maps every colour to a neutral silver / graphite value by luminance.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

PALETTE = [
    (0.00, "#141518"),
    (0.10, "#141518"),
    (0.22, "#1E2226"),
    (0.38, "#5E6670"),
    (0.58, "#9AA3AC"),
    (0.78, "#C3CAD1"),
    (1.00, "#EDF0F2"),
]
HEX = re.compile(r"#([0-9a-fA-F]{6})\b")


def luminance(rgb):
    r, g, b = [c / 255.0 for c in rgb]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def map_colour(hex_color: str) -> str:
    value = hex_color.lstrip("#")
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    rgb = tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))
    lum = luminance(rgb)
    for threshold, out in PALETTE:
        if lum <= threshold:
            return out
    return PALETTE[-1][1]


def recolor(svg: str) -> str:
    return HEX.sub(lambda m: map_colour(m.group(0)), svg)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: recolor_trophy.py <trophy.svg>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    svg = path.read_text(encoding="utf-8")
    path.write_text(recolor(svg), encoding="utf-8", newline="\n")
    print(f"Recoloured {path} to silver-grey stone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
