"""build_page.py - build a page-video deck (WELCOME, HELP, GENAI, GRADE, SCORE, SHOT,
CITE, WORD, EPG-1/2/3) from its slide guide.

Usage:  python3 build_page.py <GUIDE.md> <DECK_ID> [out.pptx]
Same pattern as build_lab.py, extended for the layouts the page guides use that
the stock builder takes only at a fixed count:

  stats    with 4 tiles   (stock: exactly 3)       -> clone a tile, re-lay the row
  stats    with 4 bullets (stock: up to 3)         -> add a paragraph
  policy   with 3 or 5 rules (stock: exactly 4)    -> drop or clone a row
  guide    with 5 callouts (stock: exactly 3)      -> re-lay five compact blocks
  module   with 5 modules (stock: 3 labs)          -> built as a five-row policy slide
  intro    with 5 bullets (stock: 4 facts + quote) -> fifth bullet becomes the pull-quote
  concept  with 5 bullets                          -> extra_bullet (no side image on that slide)

Guide text is the single source of truth. On-slide text collapses spoken acronym
spacing (S S H -> SSH); notes keep it. Sources stay in the guide, not on slides.
Art: a slide builds without an image until its art file exists.
"""
import copy, os, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_lib  # noqa: E402
from build_lib import DeckBuilder, format_concept_notes, art  # noqa: E402
from pptx import Presentation  # noqa: E402

# The v7 template stores the intro pull-quote as literal curly quotes (v6 used
# entities), so the library's raw placeholder no longer matches. Patch it here.
build_lib.PH['intro']['pullquote_raw'] = "\u201cA short pull-quote that captures this person's perspective.\u201d"
from pptx.util import Inches, Pt  # noqa: E402

CARD_OLD, CARD_NEW = '0A0E17', '061735'
ACR = re.compile(r'\b(?:[A-Z] )+[A-Z]\b')


def collapse(s):
    return ACR.sub(lambda m: m.group(0).replace(' ', ''), s)


# ---------------------------------------------------------------- art map
# slide number -> art id. Reused ids repeat on purpose (same concept, second time).
TWO_PACKET = 'ep1-04-two-part-packet'
ART = {
    'WELCOME': {4: 'welcome-nexus-skyline', 8: 'welcome-sampler', 10: 'lab11-02-machine-in-machine'},
    'HELP': {4: 'genai-tutor-not-ghostwriter', 5: 'help-discord', 6: 'help-signals',
             7: 'help-calendar', 8: 'help-envelope', 9: 'help-dropin', 10: 'help-slowdowns'},
    'GENAI': {2: 'genai-honest-question', 3: 'genai-job-desk', 4: 'genai-interview-panel',
              7: 'genai-tutor-not-ghostwriter', 8: 'genai-packet-reflection', 9: 'genai-both-at-once'},
    'GRADE': {6: 'grade-bonus-badge', 8: 'grade-no-late-safety'},
    'SCORE': {2: 'score-two-gauges', 3: 'score-two-gauges', 6: 'score-risk-matrix', 10: 'score-sources-shelf'},
    'SHOT': {2: 'shot-evidence', 4: 'shot-name-proof', 5: 'shot-inline-in-document'},
    'CITE': {2: 'cite-ten-sources', 3: 'cite-client-check', 4: 'cite-official-sources',
             5: 'cite-not-sources', 6: 'cite-textbook-step'},
    'WORD': {2: 'lab10-06-built-in-toolbox', 3: 'word-desktop-only', 4: 'lab10-04-navigation-panel',
             5: 'lab10-08-document-tag', 6: 'shot-inline-in-document', 7: 'word-captions',
             8: 'word-bibliography', 9: 'word-runbook-table', 10: 'lab10-07-refresh-loop'},
    'EPG-1': {2: TWO_PACKET, 5: 'epg-submit-early', 8: 'lab10-07-refresh-loop', 9: 'epg-duck-hunt'},
    'EPG-2': {2: 'epg-internal-folder', 3: 'epg-timesheet', 5: 'epg-runbook',
              8: 'shot-inline-in-document', 9: 'epg-reflection', 10: 'genai-packet-reflection'},
    'EPG-3': {2: 'epg-client-report', 4: 'epg-exec-summary', 5: 'epg-finding-card',
              7: 'score-risk-matrix', 8: 'epg-appendix-binder', 12: 'epg-submit-early'},
}


def find_art(art_id):
    try:
        p = art(art_id)
    except Exception:
        return None
    return p if p and Path(p).exists() else None


def add_stats(deck, kicker, title, subhead, stats, lead, bullets, notes=''):
    """Same as DeckBuilder.add_stats_slide, but replaces placeholders in document
    order. The stock method replaces every match at once, which fails because the
    template's first and third tile values are both '5'."""
    PH = build_lib.PH['stats']
    bullets = list(bullets) + [''] * (3 - len(bullets))
    fn = deck._duplicate('stats')
    xml = deck._read(fn)
    xml = build_lib._replace_text(xml, PH['kicker'], kicker)
    xml = build_lib._replace_text(xml, PH['title'], title)
    xml = build_lib._replace_text(xml, PH['subhead'], subhead)
    for (ol, ov), (nl, nv) in zip(PH['stats'], stats):
        xml = build_lib._replace_first(xml, ol, nl)
        xml = build_lib._replace_first(xml, ov, nv)
    xml = build_lib._replace_text(xml, PH['lead'], lead)
    for ph, b in zip(PH['bullets'], bullets):
        xml = build_lib._replace_text(xml, ph, b)
    deck._write(fn, xml)
    deck.slides.append({'xml_file': fn, 'notes': notes, 'png': None, 'is_png_slide': False})


# ---------------------------------------------------------------- guide parser
def parse(guide):
    slides = {}
    parts = re.split(r'\n## Slide (\d+): ', '\n' + Path(guide).read_text())
    for i in range(1, len(parts), 2):
        n, body = int(parts[i]), parts[i + 1]
        d = {'num': n, 'layout': re.search(r'\*\*Layout:\*\* (\S+)', body).group(1)}
        card = re.search(r'### Card content\n(.*?)(?=\n### |\n---)', body, re.S)
        d['f'] = {m.group(1): collapse(m.group(2))
                  for m in re.finditer(r'^- `(\w+)`: "(.*)"\s*$', card.group(1), re.M)}

        def section(name):
            m = re.search(r'### ' + name + r'[^\n]*\n(.*?)(?=\n### |\n\*\*Source|\n---|\Z)', body, re.S)
            return m.group(1).strip() if m else ''

        def dashes(sec):
            out = []
            for l in section(sec).splitlines():
                if l.startswith('- '):
                    out.append(collapse(l[2:].strip()))
                elif re.match(r'\d+\. ', l):
                    out.append(collapse(l.split('. ', 1)[1].strip()))
            return out

        def tuples(sec):
            return [tuple(x.strip().strip('`') for x in l.split('|')) for l in dashes(sec)]

        d['bullets'] = dashes('Bullets')
        d['left'] = dashes('Left bullets')
        d['right'] = dashes('Right bullets')
        d['stats'] = tuples('Stats')
        d['rules'] = tuples('Rules')
        d['callouts'] = tuples('Callouts')
        d['cards'] = tuples('Cards')
        d['channels'] = tuples('Channels')
        d['modules'] = tuples('Modules')
        d['script'] = section('Video Script')
        d['terms'] = [tuple(l[2:].split(': ', 1)) for l in section('Key Terms').splitlines()
                      if l.startswith('- ') and ': ' in l]
        d['think'] = [re.sub(r'^\d+\.\s*', '', l) for l in section('Think About This').splitlines()
                      if re.match(r'\d+\.', l)]
        slides[n] = d
    return slides


# ---------------------------------------------------------------- pptx helpers
IN = 914400


def _geom(sh):
    return sh.left / IN, sh.top / IN, sh.width / IN, sh.height / IN


def _place(sh, l=None, t=None, w=None, h=None):
    if l is not None: sh.left = int(l * IN)
    if t is not None: sh.top = int(t * IN)
    if w is not None: sh.width = int(w * IN)
    if h is not None: sh.height = int(h * IN)


def _set_text(sh, text, size=None):
    tf = sh.text_frame
    paras = tf.paragraphs
    for extra in paras[1:]:
        extra._p.getparent().remove(extra._p)
    p = paras[0]
    runs = p.runs
    if not runs:
        r = p.add_run()
    else:
        r = runs[0]
        for extra in runs[1:]:
            extra._r.getparent().remove(extra._r)
    r.text = text
    if size:
        r.font.size = Pt(size)


def _clone(slide, sh):
    el = copy.deepcopy(sh._element)
    slide.shapes._spTree.append(el)
    ids = [int(x.get('id')) for x in slide.shapes._spTree.iter() if x.tag.endswith('}cNvPr')]
    for c in el.iter():
        if c.tag.endswith('}cNvPr'):
            c.set('id', str(max(ids) + 1))
    return slide.shapes[-1]


def _remove(sh):
    sh._element.getparent().remove(sh._element)


def _within(shapes, top, span):
    return [s for s in shapes if top - 0.01 <= s.top / IN < top + span]


# ---------------------------------------------------------------- post-processors
def fix_stats4(slide, stats, bullets):
    shapes = list(slide.shapes)
    tiles = [s for s in shapes if abs(s.top / IN - 2.12) < 0.03 and s.width / IN > 3.0]
    tiles.sort(key=lambda s: s.left)
    labels = [s for s in shapes if abs(s.top / IN - 2.30) < 0.03 and s.has_text_frame and s.width / IN > 3.0]
    values = [s for s in shapes if abs(s.top / IN - 2.64) < 0.03 and s.has_text_frame and s.width / IN > 3.0]
    labels.sort(key=lambda s: s.left); values.sort(key=lambda s: s.left)
    assert len(tiles) == 3 and len(labels) == 3 and len(values) == 3, (len(tiles), len(labels), len(values))
    tiles.append(_clone(slide, tiles[2])); labels.append(_clone(slide, labels[2])); values.append(_clone(slide, values[2]))
    gap = 0.25
    tw = (11.83 - 3 * gap) / 4
    for k, (lab, val, tile) in enumerate(zip(stats, [v for v in stats], tiles)):
        pass
    for k in range(4):
        x = 0.75 + k * (tw + gap)
        _place(tiles[k], l=x, w=tw)
        _place(labels[k], l=x + 0.12, w=tw - 0.24)
        _place(values[k], l=x + 0.12, w=tw - 0.24)
        label, value = stats[k]
        _set_text(labels[k], label, 11)
        n = len(value)
        _set_text(values[k], value, 34 if n <= 6 else 28 if n <= 10 else 22)
    if len(bullets) == 4:
        body = [s for s in slide.shapes if s.has_text_frame and abs(s.top / IN - 4.87) < 0.05][0]
        paras = body.text_frame.paragraphs
        newp = copy.deepcopy(paras[2]._p)
        paras[2]._p.addnext(newp)
        paras = body.text_frame.paragraphs
        for p_, text in zip(paras, bullets):
            r = p_.runs
            r[-1].text = text
            r[-1].font.size = Pt(17)
        _place(body, t=4.55, h=2.20)
        lead = [s for s in slide.shapes if s.has_text_frame and abs(s.top / IN - 3.87) < 0.05]
        if lead:
            for r_ in lead[0].text_frame.paragraphs[0].runs:
                r_.font.size = Pt(20)


def fix_policy(slide, n, rules, numbers=None):
    shapes = list(slide.shapes)
    tops = [2.57 + 0.77 * k for k in range(4)]
    rows = [_within(shapes, t, 0.60) for t in tops]
    rows = [sorted(r, key=lambda s: (s.top, s.left)) for r in rows]
    assert all(len(r) == 5 for r in rows), [len(r) for r in rows]
    if n < 4:
        for r in rows[n:]:
            for s in r:
                _remove(s)
        rows = rows[:n]
    while len(rows) < n:
        k = len(rows)
        new = [_clone(slide, s) for s in rows[3]]
        for s in new:
            _place(s, t=s.top / IN + 0.77 * (k - 3))
        rows.append(new)
    big = n <= 3
    rh, pitch, top0 = (0.95, 1.10, 2.62) if big else (0.65, 0.77, 2.57)
    tsz, bsz = (20, 15) if big else (15, 12)
    for k, (r, (title, body)) in enumerate(zip(rows, rules)):
        top = top0 + pitch * k
        rects = sorted([s for s in r if not (s.has_text_frame and s.text_frame.text.strip())], key=lambda s: -s.width)
        tbs = [s for s in r if s.has_text_frame and s.text_frame.text.strip()]
        tbs.sort(key=lambda s: (round(s.top / IN, 2), s.left))
        num_tb, title_tb, body_tb = tbs[0], tbs[1], tbs[2]
        for rc in rects:
            _place(rc, t=top, h=rh)
        _place(num_tb, t=top, h=rh)
        _place(title_tb, t=top + (0.12 if big else 0.05), h=0.36 if big else 0.28)
        _place(body_tb, t=top + (0.52 if big else 0.34), h=0.38 if big else 0.28)
        _set_text(num_tb, str(numbers[k]) if numbers else str(k + 1), 28 if big else None)
        _set_text(title_tb, title, tsz)
        _set_text(body_tb, body, bsz)


def fix_guide5(slide, callouts):
    shapes = list(slide.shapes)
    tops = [2.12 + 1.40 * k for k in range(3)]
    blocks = [sorted(_within(shapes, t, 1.30), key=lambda s: (s.top, s.left)) for t in tops]
    assert all(len(b) == 5 for b in blocks), [len(b) for b in blocks]
    blocks.append([_clone(slide, s) for s in blocks[2]])
    blocks.append([_clone(slide, s) for s in blocks[2]])
    # unify: re-lay all five as compact blocks
    pitch, bh = 0.88, 0.80
    for k, (blk, (label, heading, body)) in enumerate(zip(blocks, callouts)):
        top = 2.12 + k * pitch
        rects = sorted([s for s in blk if not (s.has_text_frame and s.text_frame.text.strip())], key=lambda s: s.left)
        tbs = sorted([s for s in blk if s.has_text_frame and s.text_frame.text.strip()], key=lambda s: s.top)
        for r in rects:
            _place(r, t=top, h=bh)
        lab, head, bod = tbs[0], tbs[1], tbs[2]
        _place(lab, t=top + 0.05, h=0.22); _place(head, t=top + 0.25, h=0.32); _place(bod, t=top + 0.54, h=0.24)
        if label.isdigit():
            from pptx.dml.color import RGBColor
            from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
            acc = rects[0]
            tf = acc.text_frame
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER
            run = tf.paragraphs[0].runs[0] if tf.paragraphs[0].runs else tf.paragraphs[0].add_run()
            run.text = label
            run.font.size = Pt(28); run.font.bold = True
            run.font.color.rgb = RGBColor(0x0A, 0x1A, 0x33)
            _remove(lab)
        else:
            _set_text(lab, label, 10)
        _set_text(head, heading, 16)
        _set_text(bod, body, 12)


def fix_structure(slide):
    """Template card text is small for a video frame; enlarge it and give the heading room to wrap."""
    shapes = [s for s in slide.shapes if s.has_text_frame and s.text_frame.text.strip() and s.width / IN < 3.0]
    for s in shapes:
        top = s.top / IN
        runs = [r for p_ in s.text_frame.paragraphs for r in p_.runs]
        if abs(top - 3.04) < 0.03:
            for r in runs: r.font.size = Pt(13)
        elif abs(top - 3.30) < 0.03:
            for r in runs: r.font.size = Pt(19)
            _place(s, h=0.70)
        elif abs(top - 3.70) < 0.03:
            for r in runs: r.font.size = Pt(16)
            _place(s, t=4.08, h=1.20)


def clean_empty_bullets(slide):
    for sh in slide.shapes:
        if not sh.has_text_frame:
            continue
        paras = sh.text_frame.paragraphs
        if len(paras) < 2:
            continue
        for p_ in list(paras):
            if p_.text.strip() in ('\u25cf', '') and len(paras) > 1 and any(q.text.strip() not in ('\u25cf', '') for q in paras):
                if p_.text.strip() == '\u25cf':
                    p_._p.getparent().remove(p_._p)


def fit_title_sub(slide):
    # Title slide: subtitle band is 0.49 in high; shrink font so it stays on one line.
    for sh in slide.shapes:
        if sh.has_text_frame and abs(sh.top / IN - 1.27) < 0.02 and abs(sh.height / IN - 0.49) < 0.02 and sh.width / IN > 12:
            txt = sh.text_frame.text
            avail = sh.width / IN - 0.4
            for p_ in sh.text_frame.paragraphs:
                for r in p_.runs:
                    cur = r.font.size.pt if r.font.size else 24
                    r.font.size = Pt(min(cur, max(14, int(avail * 72 / (0.56 * max(len(txt), 1))))))


def fit_kicker(slide):
    """The kicker tile is fixed width with no-wrap text, so a long kicker spills out of it.
    Scale the font so the word fits (about 0.62 em per character in the bold slab face)."""
    for sh in slide.shapes:
        if (sh.has_text_frame and abs(sh.left / IN - 0.40) < 0.02 and abs(sh.top / IN - 0.40) < 0.02
                and sh.text_frame.text.strip()):
            word = sh.text_frame.text.strip()
            if len(word) > 8 and ' ' in word:
                ws = word.split(' ')
                best = min(range(1, len(ws)), key=lambda i: abs(len(' '.join(ws[:i])) - len(' '.join(ws[i:]))))
                lines = [' '.join(ws[:best]), ' '.join(ws[best:])]
            else:
                lines = [word]
            n = max(len(x) for x in lines)
            avail = sh.width / IN - 0.44
            size = min(32, int(avail * 72 / (0.62 * n)))
            if len(lines) == 2:
                size = min(size, 20)
            p0 = sh.text_frame.paragraphs[0]
            r0 = p0.runs[0]
            import copy
            for extra in p0.runs[1:]:
                extra._r.getparent().remove(extra._r)
            r0.text = lines[0]
            r0.font.size = Pt(size)
            if len(lines) == 2:
                p0.add_line_break()
                r1 = copy.deepcopy(r0._r)
                p0._p.append(r1)
                for tnode in r1.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}t'):
                    tnode.text = lines[1]
            return


def recolor_cards(pptx_path):
    import zipfile, shutil
    tmp = str(pptx_path) + '.tmp'
    with zipfile.ZipFile(pptx_path) as zi, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zo:
        for item in zi.infolist():
            data = zi.read(item.filename)
            if item.filename.startswith('ppt/slides/slide') and item.filename.endswith('.xml'):
                data = data.replace(CARD_OLD.encode(), CARD_NEW.encode())
            zo.writestr(item, data)
    shutil.move(tmp, pptx_path)


# ---------------------------------------------------------------- main
def main(guide, deck_id, out=None):
    out = out or os.environ.get('OUT', f'/home/claude/{deck_id}.pptx')
    slides = parse(guide)
    deck = DeckBuilder(png_out=f'/home/claude/{deck_id}_pngs', work=f'/tmp/build_{deck_id}')
    post = []  # (slide_index, kind, args)
    idx = -1
    for n in sorted(slides):
        s, f = slides[n], slides[n]['f']
        notes = format_concept_notes(s['script'], s['terms'] or None, s['think'] or None, None)
        lay = s['layout']
        idx += 1
        if lay == 'title':
            deck.add_title_slide(course_id=f['course_id'], course_name=f['course_name'],
                                 subtitle=f['subtitle'], notes=s['script'].strip())
        elif lay == 'concept':
            img = find_art(ART.get(deck_id, {}).get(n, '')) if n in ART.get(deck_id, {}) else None
            extra = None
            bullets = s['bullets']
            if len(bullets) == 5:
                bullets, extra, img = bullets[:4], bullets[4], None
            deck.add_concept_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                   section_kicker=f['section_kicker'], card_heading=f['card_heading'],
                                   lead=f['lead'], bullets=bullets, extra_bullet=extra, notes=notes,
                                   side_image=img, side_alt=f['title'])
        elif lay == 'two_column':
            deck.add_two_column_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                      left_kicker=f['left_kicker'], left_heading=f['left_heading'],
                                      left_bullets=s['left'], right_kicker=f['right_kicker'],
                                      right_heading=f['right_heading'], right_bullets=s['right'], notes=notes)
        elif lay == 'intro':
            facts, quote = s['bullets'][:4], (s['bullets'][4] if len(s['bullets']) > 4 else '')
            deck.add_intro_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                 role_kicker='YOUR INSTRUCTOR', name=f['name'], tagline=f['role'],
                                 facts=facts, pullquote=(f'\u201c{quote}\u201d' if quote else ''), notes=notes)
        elif lay == 'structure':
            deck.add_structure_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                     lead=f['lead'], cards=s['cards'], notes=notes)
            post.append((idx, 'structure', ()))
        elif lay == 'stats':
            st = s['stats']
            if len(st) == 4:
                add_stats(deck, kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                          stats=st[:3], lead=f['lead'], bullets=s['bullets'][:3], notes=notes)
                post.append((idx, 'stats4', (st, s['bullets'])))
            else:
                add_stats(deck, kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                          stats=st, lead=f['lead'], bullets=s['bullets'], notes=notes)
        elif lay == 'policy':
            rules = s['rules']
            padded = (rules + [('', '')] * 4)[:4]
            deck.add_policy_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                  rules_kicker=f['rules_kicker'], rules=padded, notes=notes)
            if len(rules) != 4:
                post.append((idx, 'policy', (len(rules), rules, None)))
        elif lay == 'module':
            mods = s['modules']
            rows = [(t, f'Client: {c}') for (_, t, c) in mods]
            deck.add_policy_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                  rules_kicker='MODULE, THEN ITS CLIENT', rules=(rows + [('', '')] * 4)[:4], notes=notes)
            post.append((idx, 'policy', (len(rows), rows, [m[0] for m in mods])))
        elif lay == 'guide':
            co = s['callouts']
            deck.add_guide_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                 callouts=co[:3] if len(co) >= 3 else co, notes=notes)
            if len(co) != 3:
                post.append((idx, 'guide5', (co,)))
        elif lay == 'support':
            deck.add_support_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                   philo_kicker=f['philo_kicker'], philo_heading=f['philo_heading'],
                                   philo_body=f['philo_body'], channels=s['channels'], notes=notes)
        else:
            raise ValueError(f'slide {n}: unknown layout {lay}')
    deck.save(out)
    recolor_cards(out)
    prs = Presentation(out)
    for sl in prs.slides:
        fit_kicker(sl)
        clean_empty_bullets(sl)
        fit_title_sub(sl)
        for sh in sl.shapes:
            if sh.has_text_frame and sh.text_frame.text.strip() == '3.0 \u00d7 3.0 IN':
                _set_text(sh, ' ')
    if post:
        for i, kind, args in post:
            sl = prs.slides[i]
            if kind == 'stats4':
                fix_stats4(sl, *args)
            elif kind == 'policy':
                n, rules, numbers = args
                fix_policy(sl, n, rules, numbers)
            elif kind == 'guide5':
                fix_guide5(sl, *args)
            elif kind == 'structure':
                fix_structure(sl)
    prs.save(out)
    print('saved', out, len(slides), 'slides,', len(post), 'adjusted')


if __name__ == '__main__':
    main(*sys.argv[1:4])
