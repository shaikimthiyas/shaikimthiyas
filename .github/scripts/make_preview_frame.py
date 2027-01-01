#!/usr/bin/env python3
"""Frame a page-capture GIF on a background photo for the README preview.

The frame layout lives in preview-frame/config.json (shared with
capture_preview.mjs). The ffmpeg composite lives only in capture_preview.mjs;
this helper builds the frame images (mask.png, border.png, shadow.png) from
that layout and calls capture_preview.mjs --composite-only to make the GIF.

The frame images are tracked in git, so they can be stale after a layout
change. After writing them, this helper stores a hash of config.json in
preview-frame/layout.sha256. capture_preview.mjs checks that hash and refuses to
composite when the images do not match the layout. Use --frames-only to build
or refresh the images without making a GIF.

The photo is cover-cropped to 16:9 and keeps its original colours: no blur,
no darkening, no vignette. Only the crop changes the photo.

Examples:
  # 1. Make a clean page capture (no background)
  node .github/scripts/capture_preview.mjs \\
    --url "https://cambium-research.vercel.app" \\
    --out "dist/previews/cambium-plain.gif" --max-bytes 6000000

  # 2. Build the frame images and the composite for a new photo
  python3 .github/scripts/make_preview_frame.py \\
    --photo assets/previews/cambium-bg-forest-rays.jpg \\
    --capture dist/previews/cambium-plain.gif \\
    --out dist/previews/cambium-preview.gif \\
    --rebuild-frames

  # 3. Only build the frame images after a layout change
  python3 .github/scripts/make_preview_frame.py --frames-only

To change the Cambium background later: add the new photo under
assets/previews/, run the command above, then point the workflow step
"Capture Cambium preview GIF" at the new photo.

Needs: Python 3 with Pillow (pip install pillow), Node.js and ffmpeg/ffprobe
(Node.js and ffmpeg are not needed with --frames-only).
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:
    sys.exit("make_preview_frame: Pillow is missing. Run: pip install pillow")

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_FRAME_DIR = SCRIPT_DIR / "preview-frame"
CONFIG_FILE = DEFAULT_FRAME_DIR / "config.json"
CAPTURE_SCRIPT = SCRIPT_DIR / "capture_preview.mjs"
HASH_FILE = "layout.sha256"
FRAME_FILES = ["mask.png", "border.png", "shadow.png"]
DEFAULT_MAX_BYTES = 4_950_000  # GitHub's image proxy rejects files above 5 MB


def load_config(path=CONFIG_FILE):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def layout_hash(path):
    """Hash of the layout config, ignoring line-ending differences."""
    text = Path(path).read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def rounded_mask(w, h, r, ss=4):
    big = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(big).rounded_rectangle((0, 0, w * ss - 1, h * ss - 1), radius=r * ss, fill=255)
    return big.resize((w, h), Image.LANCZOS)


def write_frame_images(frame_dir, cfg):
    """Write mask.png, border.png and shadow.png for the current layout."""
    frame_dir = Path(frame_dir)
    frame_dir.mkdir(parents=True, exist_ok=True)

    canvas = cfg["canvas"]
    ov = cfg["overlay"]
    radius = cfg["radius"]
    border_width = cfg["borderWidth"]
    border_color = tuple(cfg["borderColor"])
    shadow_drop = cfg["shadowDrop"]
    shadow_blur = cfg["shadowBlur"]
    shadow_color = tuple(cfg["shadowColor"])

    rounded_mask(ov["w"], ov["h"], radius).save(frame_dir / "mask.png")

    ss = 4
    border = Image.new("RGBA", (ov["w"] * ss, ov["h"] * ss), (0, 0, 0, 0))
    ImageDraw.Draw(border).rounded_rectangle(
        (0, 0, ov["w"] * ss - 1, ov["h"] * ss - 1),
        radius=radius * ss,
        outline=border_color,
        width=border_width * ss,
    )
    border.resize((ov["w"], ov["h"]), Image.LANCZOS).save(frame_dir / "border.png")

    shadow = Image.new("RGBA", (canvas["w"], canvas["h"]), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        (ov["x"] - 4, ov["y"] + shadow_drop, ov["x"] + ov["w"] + 4, ov["y"] + ov["h"] + shadow_drop),
        radius=radius + 4,
        fill=shadow_color,
    )
    shadow.filter(ImageFilter.GaussianBlur(shadow_blur)).save(frame_dir / "shadow.png")


def main():
    p = argparse.ArgumentParser(description="Frame a page-capture GIF on a background photo.")
    p.add_argument("--photo", help="background photo (jpg/png); not needed with --frames-only")
    p.add_argument("--capture", help="clean page-capture GIF, made with capture_preview.mjs; not needed with --frames-only")
    p.add_argument("--out", default="dist/previews/cambium-preview.gif", help="output GIF")
    p.add_argument("--frames-dir", default=None, help="folder for config.json, mask.png, border.png, shadow.png")
    p.add_argument("--rebuild-frames", action="store_true", help="write the frame images again before compositing")
    p.add_argument("--frames-only", action="store_true", help="only write the frame images and stop")
    p.add_argument("--max-bytes", type=int, default=DEFAULT_MAX_BYTES)
    args = p.parse_args()

    frame_dir = Path(args.frames_dir) if args.frames_dir else DEFAULT_FRAME_DIR
    config_file = frame_dir / "config.json"
    if not config_file.is_file():
        config_file = CONFIG_FILE
    cfg = load_config(config_file)

    if args.frames_only or args.rebuild_frames or any(not (frame_dir / f).is_file() for f in FRAME_FILES):
        write_frame_images(frame_dir, cfg)
        (frame_dir / HASH_FILE).write_text(layout_hash(config_file) + "\n", encoding="utf-8")
        print(f"wrote frame images to {frame_dir}", flush=True)
        if args.frames_only:
            return

    if not args.photo:
        sys.exit("make_preview_frame: missing --photo")
    if not args.capture:
        sys.exit("make_preview_frame: missing --capture")

    photo = Path(args.photo)
    capture = Path(args.capture)
    out = Path(args.out)

    if not photo.is_file():
        sys.exit(f"make_preview_frame: photo not found: {photo}")
    if not capture.is_file():
        sys.exit(f"make_preview_frame: capture not found: {capture}")

    cmd = [
        "node", str(CAPTURE_SCRIPT),
        "--composite-only",
        "--background", str(photo),
        "--capture", str(capture),
        "--out", str(out),
        "--frames-dir", str(frame_dir),
        "--max-bytes", str(args.max_bytes),
    ]
    try:
        subprocess.run(cmd, check=True)
    except OSError as exc:
        sys.exit(f"make_preview_frame: could not run node ({exc}). Install Node.js and try again.")


if __name__ == "__main__":
    main()
