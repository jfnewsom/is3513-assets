"""shot_frame.py - frame real screenshots for the concept slide's side_image slot.

frame(files, out_png) writes one PNG: each screenshot gets a thin NEXUS-navy
border and rounded corners (no keyline), on a transparent canvas.
Two or more files are placed side by side (equal height) so the slide still
takes a single side_image. The originals are never touched.
"""
from pathlib import Path
from PIL import Image, ImageDraw

NAVY = (26, 31, 46, 255)      # 1A1F2E, as in the table slide
ORANGE = (255, 159, 28, 255)  # FF9F1C, NEXUS accent
TARGET_H = 1000               # px, common height before the deck shrinks it
GAP = 40
RADIUS = 28
PAD = 6                       # thin navy border (no keyline)
KEY = 0


def _one(path, height=TARGET_H):
    im = Image.open(path).convert('RGBA')
    w = round(im.width * height / im.height)
    im = im.resize((w, height), Image.LANCZOS)
    inner_r = RADIUS - PAD
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), inner_r, fill=255)
    out = Image.new('RGBA', (im.width + 2 * (PAD + KEY), im.height + 2 * (PAD + KEY)), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((0, 0, out.width - 1, out.height - 1), RADIUS, fill=NAVY)
    d.rounded_rectangle((PAD, PAD, out.width - 1 - PAD, out.height - 1 - PAD), inner_r + KEY, fill=NAVY)
    out.paste(im, (PAD + KEY, PAD + KEY), mask)
    return out


def frame(files, out_png):
    tiles = [_one(f) for f in files]
    W = sum(t.width for t in tiles) + GAP * (len(tiles) - 1)
    canvas = Image.new('RGBA', (W, tiles[0].height), (0, 0, 0, 0))
    x = 0
    for t in tiles:
        canvas.paste(t, (x, 0), t)
        x += t.width + GAP
    Path(out_png).parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_png)
    return str(out_png)
