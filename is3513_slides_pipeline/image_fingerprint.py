#!/usr/bin/env python3
"""Fingerprint every course-made image, then flag any of them that turn up in a submission.

  build : python3 image_fingerprint.py build            -> writes fingerprints.json
  check : python3 image_fingerprint.py check <path>...  -> a .docx/.pptx/.zip, an image, or a folder of them

Covers instructor screenshots, generated art and the lab-page images, so a lifted image is
caught even after resizing, recompression, or cropping to a different part of the picture.
A match means "this image came from the course materials", not proof of misconduct: a
student may legitimately re-use an image the course asks them to reproduce. Review each hit.
Pillow does the fast pass; OpenCV (optional, pip install opencv-python-headless) adds a second
pass that still finds an image after it has been cropped to a different region."""
import sys, os, io, json, zipfile, glob
from PIL import Image
try:
    import cv2, numpy as np
except ImportError:
    cv2 = None

HOME = os.path.expanduser('~')
SOURCES = [
    HOME + '/mnt/2027-1-Spring--IS3513/Screenshots',
    HOME + '/mnt/ChatGPT/IS3513',
    HOME + '/mnt/GitHub/is3513-assets/images',
    HOME + '/mnt/GitHub/is3513-assets/pages/labs/art',
]
HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, 'fingerprints.json')
ORB_DB = os.path.join(HERE, 'fingerprints_orb.npz')
EXT = ('.png', '.jpg', '.jpeg', '.webp', '.gif', '.bmp')
MAXDIST = 8          # of 64 bits
MIN_TILE_HITS = 2    # a crop must agree on this many tiles (a whole-image hit needs just one)

def dhash(im):
    g = im.convert('L').resize((9, 8), Image.LANCZOS)
    px = list(g.getdata()); bits = 0
    for r in range(8):
        for c in range(8):
            bits = (bits << 1) | (px[r*9+c] > px[r*9+c+1])
    return bits

def informative(h):          # skip near-flat tiles (blank terminal, solid backdrop)
    return 14 <= bin(h).count('1') <= 50

def prints(im):
    im = im.convert('RGB'); w, h = im.size
    out = [('full', dhash(im))]
    for fy in (0, .25, .5):
        for fx in (0, .25, .5):
            box = (int(w*fx), int(h*fy), int(w*(fx+.5)), int(h*(fy+.5)))
            out.append(('tile', dhash(im.crop(box))))
    return [(k, v) for k, v in out if informative(v)]

def dist(a, b): return bin(a ^ b).count('1')

def orb_desc(im, n=700):
    g = np.array(im.convert('L'))
    h, w = g.shape
    if max(h, w) > 1400:
        f = 1400 / max(h, w); g = cv2.resize(g, (int(w*f), int(h*f)))
    _, d = cv2.ORB_create(n).detectAndCompute(g, None)
    return d

def orb_match(d, ref):
    if d is None or ref is None or len(d) < 30 or len(ref) < 30: return 0
    m = cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(d, ref, k=2)
    return sum(1 for x in m if len(x) == 2 and x[0].distance < 0.7 * x[1].distance)

def build():
    db = {}; orb = {}
    for src in SOURCES:
        for root, _, files in os.walk(src):
            if '_raw' in root or '_to_delete' in root: continue
            for f in files:
                if f.lower().endswith(EXT):
                    p = os.path.join(root, f)
                    try:
                        im = Image.open(p)
                        if min(im.size) < 120: continue
                        key = os.path.relpath(p, HOME + '/mnt')
                        db[key] = [h for _, h in prints(im)]
                        if cv2 is not None:
                            d = orb_desc(im)
                            if d is not None: orb[key] = d
                    except Exception: pass
    json.dump(db, open(DB, 'w'))
    if cv2 is not None: np.savez_compressed(ORB_DB, **{k.replace('/', '|'): v for k, v in orb.items()})
    print(f'fingerprinted {len(db)} course images -> {DB}')

def images_in(path):
    if os.path.isdir(path):
        for p in sorted(glob.glob(path + '/**/*', recursive=True)):
            if os.path.isfile(p): yield from images_in(p)
    elif path.lower().endswith(('.docx', '.pptx', '.xlsx', '.zip')):
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if n.lower().endswith(EXT) and ('media/' in n or path.lower().endswith('.zip')):
                    yield f'{path}::{n}', z.read(n)
    elif path.lower().endswith(EXT):
        yield path, open(path, 'rb').read()

def check(paths):
    db = json.load(open(DB)); hits = 0; seen = 0
    orb = {}
    if cv2 is not None and os.path.exists(ORB_DB):
        z = np.load(ORB_DB); orb = {k.replace('|', '/'): z[k] for k in z.files}
    for path in paths:
        for label, data in images_in(path):
            try: im = Image.open(io.BytesIO(data))
            except Exception: continue
            if min(im.size) < 120: continue
            seen += 1; cand = prints(im); best = {}
            for ref, rh in db.items():
                n = sum(1 for _, c in cand if any(dist(c, r) <= MAXDIST for r in rh))
                full = any(k == 'full' and dist(c, r) <= MAXDIST for k, c in cand for r in rh[:1])
                if n >= MIN_TILE_HITS or full: best[ref] = n
            if best:
                hits += 1; ref = max(best, key=best.get)
                print(f'MATCH  {label}\n   looks like course image: {ref}  ({best[ref]} regions agree)')
            elif orb:
                d = orb_desc(im)
                sc = {r: orb_match(d, rd) for r, rd in orb.items()}
                ref = max(sc, key=sc.get)
                if sc[ref] >= 40:
                    hits += 1
                    print(f'MATCH  {label}\n   looks like course image (cropped or re-framed): {ref}  ({sc[ref]} feature matches)')
    print(f'\nchecked {seen} images, {hits} matched course material')

if __name__ == '__main__':
    if len(sys.argv) >= 2 and sys.argv[1] == 'build': build()
    elif len(sys.argv) >= 3 and sys.argv[1] == 'check': check(sys.argv[2:])
    else: print(__doc__)
