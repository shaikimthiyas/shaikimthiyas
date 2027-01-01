#!/usr/bin/env python3
"""Frame a page-capture GIF on a background photo for the README preview.

Layout (fixed, matches capture_preview.mjs):
  photo canvas   1024 x 576  (16:9)
  page GIF        848 x 477  (16:9) at (88, 49)
  ratio photo : GIF = 1.21 : 1

The photo is cover-cropped to 16:9 and keeps its original colours: no blur,
no darkening, no vignette. Only the crop changes the photo.

Examples:
  # 1. Make a clean page capture (no background)
  node .github/scripts/capture_preview.mjs \
    --url "https://cambium-research.vercel.app" \
    --out "dist/previews/cambium-plain.gif" --max-bytes 6000000

  # 2. Build the frame images and the composite for a new photo
  python3 .github/scripts/make_preview_frame.py \
    --photo assets/previews/cambium-bg-forest-rays.jpg \
    --capture dist/previews/cambium-plain.gif \
    --out dist/previews/cambium-preview.gif \
    --rebuild-frames

To change the Cambium background later: add the new photo under
assets/previews/, run the command above, then point the workflow step
"Capture Cambium preview GIF" at the new photo.

Needs: Python 3 with Pillow (pip install pillow) and ffmpeg/ffprobe.
"""
import argparse
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:
    sys.exit("make_preview_frame: Pillow is missing. Run: pip install pillow")

CANVAS_W, CANVAS_H = 1024, 576
OV_W, OV_H = 848, 477
OV_X, OV_Y = 88, 49
RADIUS = 24
BORDER_WIDTH = 3
SHADOW_DROP = 12
SHADOW_BLUR = 22
FRAME_BORDER_RGBA = (244, 240, 230, 235)
SHADOW_RGBA = (0, 0, 0, 165)
DEFAULT_MAX_BYTES = 4_950_000  # GitHub's image proxy rejects files above 5 MB

# (fps, colors); dither stays off so flat photo colour stays clean.
LADDER = [(5, 128), (5, 112), (5, 96), (4, 128), (4, 96), (4, 80)]


def cover_crop(path, w, h):
    """Scale the photo to fill w x h and crop the extra, keeping original colours."""
    im = Image.open(path).convert("RGB")
    iw, ih = im.size
    scale = max(w / iw, h / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - w) // 2, (nh - h) // 2
    return im.crop((left, top, left + w, top + h))


def rounded_mask(w, h, r, ss=4):
    big = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(big).rounded_rectangle((0, 0, w * ss - 1, h * ss - 1), radius=r * ss, fill=255)
    return big.resize((w, h), Image.LANCZOS)


def write_frame_images(frame_dir):
    """Write mask.png, border.png and shadow.png for the current layout."""
    frame_dir = Path(frame_dir)
    frame_dir.mkdir(parents=True, exist_ok=True)

    rounded_mask(OV_W, OV_H, RADIUS).save(frame_dir / "mask.png")

    ss = 4
    border = Image.new("RGBA", (OV_W * ss, OV_H * ss), (0, 0, 0, 0))
    ImageDraw.Draw(border).rounded_rectangle(
        (0, 0, OV_W * ss - 1, OV_H * ss - 1),
        radius=RADIUS * ss,
        outline=FRAME_BORDER_RGBA,
        width=BORDER_WIDTH * ss,
    )
    border.resize((OV_W, OV_H), Image.LANCZOS).save(frame_dir / "border.png")

    shadow = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        (OV_X - 4, OV_Y + SHADOW_DROP, OV_X + OV_W + 4, OV_Y + OV_H + SHADOW_DROP),
        radius=RADIUS + 4,
        fill=SHADOW_RGBA,
    )
    shadow.filter(ImageFilter.GaussianBlur(SHADOW_BLUR)).save(frame_dir / "shadow.png")


def probe_duration(gif_path, fallback):
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(gif_path)],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        value = float(out)
        return value if value > 0 else fallback
    except (OSError, subprocess.CalledProcessError, ValueError):
        return fallback


def composite(photo, capture, out, frame_dir, fps, colors, duration):
    bg_png = Path(out).with_suffix(".bg.png")
    cover_crop(photo, CANVAS_W, CANVAS_H).save(bg_png)

    filt = ";".join([
        f"[0:v]fps={fps},scale={CANVAS_W}:{CANVAS_H}:flags=lanczos,format=rgba[bg]",
        "[2:v]format=rgba[sh]",
        "[bg][sh]overlay=0:0:format=auto[b1]",
        f"[1:v]fps={fps},scale={OV_W}:{OV_H}:flags=lanczos,format=rgba[ov]",
        "[4:v]format=gray[mk]",
        "[ov][mk]alphamerge[ovr]",
        f"[b1][ovr]overlay={OV_X}:{OV_Y}:format=auto[b2]",
        "[3:v]format=rgba[fr]",
        f"[b2][fr]overlay={OV_X}:{OV_Y}:format=auto,split[a][b]",
        f"[a]palettegen=max_colors={colors}:stats_mode=diff[p]",
        "[b][p]paletteuse=dither=none",
    ])
    still = ["-loop", "1", "-framerate", str(fps), "-t", f"{duration:.3f}"]
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        *still, "-i", str(bg_png),
        "-i", str(capture),
        *still, "-i", str(Path(frame_dir) / "shadow.png"),
        *still, "-i", str(Path(frame_dir) / "border.png"),
        *still, "-i", str(Path(frame_dir) / "mask.png"),
        "-filter_complex", filt,
        "-loop", "0", "-t", f"{duration:.3f}",
        str(out),
    ]
    subprocess.run(cmd, check=True)
    bg_png.unlink(missing_ok=True)
    return Path(out).stat().st_size


def main():
    p = argparse.ArgumentParser(description="Frame a page-capture GIF on a background photo.")
    p.add_argument("--photo", required=True, help="background photo (jpg/png)")
    p.add_argument("--capture", required=True, help="clean page-capture GIF, made with capture_preview.mjs")
    p.add_argument("--out", default="dist/previews/cambium-preview.gif", help="output GIF")
    p.add_argument("--frames-dir", default=None, help="folder for mask.png, border.png, shadow.png")
    p.add_argument("--rebuild-frames", action="store_true", help="write the frame images again before compositing")
    p.add_argument("--max-bytes", type=int, default=DEFAULT_MAX_BYTES)
    args = p.parse_args()

    photo = Path(args.photo)
    capture = Path(args.capture)
    out = Path(args.out)
    script_dir = Path(__file__).resolve().parent
    frame_dir = Path(args.frames_dir) if args.frames_dir else script_dir / "preview-frame"

    if not photo.is_file():
        sys.exit(f"make_preview_frame: photo not found: {photo}")
    if not capture.is_file():
        sys.exit(f"make_preview_frame: capture not found: {capture}")

    frames = ["mask.png", "border.png", "shadow.png"]
    if args.rebuild_frames or any(not (frame_dir / f).is_file() for f in frames):
        write_frame_images(frame_dir)
        print(f"wrote frame images to {frame_dir}", flush=True)

    out.parent.mkdir(parents=True, exist_ok=True)
    duration = probe_duration(capture, 12.0)

    for fps, colors in LADDER:
        size = composite(photo, capture, out, frame_dir, fps, colors, duration)
        mb = size / (1024 * 1024)
        if size <= args.max_bytes:
            print(f"saved {out} ({size} bytes, {mb:.2f} MB, {fps} fps, {colors} colors, photo {photo.name})")
            return
        print(f"  {fps}fps/{colors} colors: {size} bytes (over {args.max_bytes}); trying smaller", flush=True)

    out.unlink(missing_ok=True)
    sys.exit(f"make_preview_frame: could not make a GIF under {args.max_bytes} bytes")


if __name__ == "__main__":
    main()
