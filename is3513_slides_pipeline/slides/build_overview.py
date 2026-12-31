"""build_overview.py - build a module overview (kickoff briefing) video deck.

Usage:  python3 build_overview.py m1_overview/M1-Overview_slide_guide.md M1-Overview <video_dir>
Writes <video_dir>/IS3513_<date>_<DECK>_Deck.pptx, narration.json and slides/sNN.png.
Uses the build_page.py guide format; a concept slide may add `art`: "<repo path>".
"""
import datetime, json, os, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_page  # noqa: E402
import build_lib  # noqa: E402

# Machines without the pptx skill at its usual path: point PPTX_TOOLS at a copy.
if os.environ.get('PPTX_TOOLS'):
    build_lib.ADD_SLIDE = Path(os.environ['PPTX_TOOLS']) / 'add_slide.py'
    build_lib.CLEAN = Path(os.environ['PPTX_TOOLS']) / 'clean.py'

guide, deck_id, out_dir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
work = Path(tempfile.mkdtemp())
slides = build_page.parse(guide)

images = {}
for n, s in slides.items():
    if s['f'].get('art'):
        src = HERE.parents[1] / s['f']['art']
        png = work / (src.stem + '.png')
        Image.open(src).convert('RGBA').save(png)
        images[str(n)] = str(png)
build_page.ART[deck_id] = {int(n): n for n in images}
build_page.find_art = lambda key: images.get(str(key))
Builder = build_page.DeckBuilder
build_page.DeckBuilder = lambda **kw: Builder(png_out=str(work / 'png'), work=str(work / 'build'))

out_dir.mkdir(parents=True, exist_ok=True)
pptx = out_dir / f'IS3513_{datetime.date.today()}_{deck_id}_Deck.pptx'
build_page.main(guide, deck_id, str(work / pptx.name))
pptx.write_bytes((work / pptx.name).read_bytes())

narration = [{'slide': n, 'title': '', 'text': slides[n]['script']} for n in sorted(slides)]
(out_dir / 'narration.json').write_text(json.dumps(narration, indent=1))

subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', str(work), str(work / pptx.name)], check=True, capture_output=True)
(out_dir / 'slides').mkdir(exist_ok=True)
subprocess.run(['pdftoppm', '-png', '-scale-to-x', '1920', '-scale-to-y', '1080', str(work / pptx.with_suffix('.pdf').name), str(work / 'render')], check=True)
for p in sorted(work.glob('render-*.png')):
    n = int(p.stem.split('-')[1])
    (out_dir / 'slides' / f's{n:02}.png').write_bytes(p.read_bytes())
print('wrote', out_dir, len(narration), 'slides')
