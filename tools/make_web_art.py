#!/usr/bin/env python3
"""make_web_art.py - make small WebP copies of the generated art for the web.

Full-size art (about 1.3 MB per PNG) is NOT committed to this repo. Pages use
the 800 px WebP copies this script writes to art/web/ (transparency kept,
about 40-150 KB each). Commit art/web/ only.

Usage (from the repo root):
    python3 tools/make_web_art.py --src /path/to/full-size-art
    python3 tools/make_web_art.py --src /path/to/art pg-start-here lab-1-1
    python3 tools/make_web_art.py            # uses $IS3513_ART_DIR, then ./art

With no ids, every <id>.png in the source folder is converted (a source
folder may hold subfolders such as batch1/ and batch2/; they are searched too).
Existing copies are skipped unless the source is newer; --force rebuilds all.

Each image is trimmed of empty transparent margin first, so it sits tightly in
its slot, then scaled to at most 800 px on its long side.
"""
import argparse
import os
import sys
from pathlib import Path

from PIL import Image

REPO = Path(__file__).resolve().parent.parent
OUT_DIR = REPO / 'art' / 'web'
MAX_PX = 800
QUALITY = 84


def find_sources(src_dir, ids):
    found = {}
    for p in sorted(Path(src_dir).rglob('*.png')):
        if p.name.endswith('.prev.png'):
            continue
        found.setdefault(p.stem, p)
    if ids:
        missing = [i for i in ids if i not in found]
        if missing:
            sys.exit(f'Not found in {src_dir}: {", ".join(missing)}')
        found = {i: found[i] for i in ids}
    return found


def convert(src, dest):
    im = Image.open(src).convert('RGBA')
    bbox = im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox()
    if bbox:
        im = im.crop(bbox)
    scale = MAX_PX / max(im.size)
    if scale < 1:
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    im.save(dest, 'WEBP', quality=QUALITY, method=6)
    return im.size


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('ids', nargs='*', help='art ids (file stems); default: all')
    ap.add_argument('--src', help='folder with the full-size PNGs')
    ap.add_argument('--force', action='store_true', help='rebuild even if the copy is up to date')
    a = ap.parse_args()

    src_dir = a.src or os.environ.get('IS3513_ART_DIR') or str(REPO / 'art')
    if not Path(src_dir).is_dir():
        sys.exit(f'Source folder not found: {src_dir}')
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    sources = find_sources(src_dir, a.ids)
    done = skipped = 0
    for art_id, src in sources.items():
        dest = OUT_DIR / f'{art_id}.webp'
        if dest.exists() and not a.force and dest.stat().st_mtime >= src.stat().st_mtime:
            skipped += 1
            continue
        w, h = convert(src, dest)
        print(f'  {art_id}.webp  {w}x{h}  {dest.stat().st_size // 1024} KB')
        done += 1
    print(f'{done} written, {skipped} up to date -> {OUT_DIR}')


if __name__ == '__main__':
    main()
