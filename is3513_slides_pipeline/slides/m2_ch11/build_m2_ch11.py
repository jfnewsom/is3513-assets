"""build_m2_ch11.py - IS3513 Module 2, Chapter 11: Authentication and Access.

Reads M2-CH11_slide_guide.md (approved content pass) and renders the 21-slide
deck. The guide is the single source of truth for slide text and scripts.
On-slide text has the spoken acronym spacing (S S H) collapsed to SSH; the
speaker notes keep the spaced form for ElevenLabs.
"""
import os, re, sys, shutil
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from build_lib import (DeckBuilder, format_concept_notes, format_title_notes, art)  # noqa: E402

HERE = Path(__file__).resolve().parent
GUIDE = HERE / 'M2-CH11_slide_guide.md'
OUT = os.environ.get('OUT', '/home/claude/M2-CH11.pptx')

# slide number -> art id (None = no image)
ART = {2: 'ch11-02-roadmap', 3: 'ch11-03-account-types', 4: 'ch11-04-users-groups-roles',
       5: 'ch11-05-password-policy', 6: 'ch11-06-three-factors', 7: 'ch11-07-multifactor',
       8: 'ch11-08-biometrics', 9: 'lab-2-2', 10: 'ch11-10-permissions',
       11: 'ch11-11-single-sign-on', 12: 'ch11-12-transitive-trust', 13: 'ch11-13-access-control',
       14: 'ch11-14-access-control-list', 17: 'ch11-17-account-lifecycle',
       18: 'ch11-18-auditing', 19: 'ch11-19-defense-in-depth'}
# two-column slides carry no side image (15, 16 art is a split image; kept for later layout work)

ACR = re.compile(r'\b(?:[A-Z] )+[A-Z]\b')
def collapse(s):
    return ACR.sub(lambda m: m.group(0).replace(' ', ''), s)


def parse():
    text = GUIDE.read_text()
    slides = {}
    for blk in re.split(r'\n## Slide (\d+): ', text)[1:]:
        pass
    parts = re.split(r'\n## Slide (\d+): ', '\n' + text)
    for i in range(1, len(parts), 2):
        n, body = int(parts[i]), parts[i + 1]
        d = {'num': n}
        d['layout'] = re.search(r'\*\*Layout:\*\* (\S+)', body).group(1)
        fields = {}
        card = re.search(r'### Card content\n(.*?)(?=\n### |\n---)', body, re.S)
        for m in re.finditer(r'^- `(\w+)`: "(.*)"\s*$', card.group(1), re.M):
            fields[m.group(1)] = collapse(m.group(2))
        d['f'] = fields

        def section(name):
            m = re.search(r'### ' + name + r'[^\n]*\n(.*?)(?=\n### |\n\*\*Source|\n---|\Z)', body, re.S)
            return m.group(1).strip() if m else ''
        def bullets(txt):
            return [collapse(l[2:].strip()) for l in txt.splitlines() if l.startswith('- ')]
        d['bullets'] = bullets(section('Bullets'))
        d['left'] = bullets(section('Left bullets'))
        d['right'] = bullets(section('Right bullets'))
        d['cards'] = [tuple(collapse(x.strip().strip('`')) for x in l.split('. ', 1)[1].split('|'))
                      for l in section('Cards').splitlines() if re.match(r'\d+\. ', l)]
        d['channels'] = [tuple(collapse(x.strip().strip('`')) for x in l[2:].split('|'))
                         for l in section('Channels').splitlines() if l.startswith('- ')]
        d['script'] = section('Video Script')
        kt = []
        for l in section('Key Terms').splitlines():
            if l.startswith('- ') and ': ' in l:
                t, df = l[2:].split(': ', 1)
                kt.append((t, df))
        d['terms'] = kt
        d['think'] = [re.sub(r'^\d+\.\s*', '', l) for l in section('Think About This').splitlines() if re.match(r'\d+\.', l)]
        src = re.search(r'\*\*Source:\*\* (\S+)', body)
        d['src'] = src.group(1) if src else None
        slides[n] = d
    return slides


def main():
    # art: ChatGPT PNGs + rendered command image live in IS3513_ART_DIR
    slides = parse()
    deck = DeckBuilder(png_out='/home/claude/m2_ch11_pngs', work='/tmp/build_m2_ch11')
    for n in sorted(slides):
        s, f = slides[n], slides[n]['f']
        notes = format_concept_notes(s['script'], s['terms'] or None, s['think'] or None, s['src'])
        lay = s['layout']
        if lay == 'title':
            deck.add_title_slide(course_id=f['course_id'], course_name=f['course_name'],
                                 subtitle=f['subtitle'],
                                 notes=format_title_notes('M2-CH11', 'Authentication and Access', s['script']))
        elif lay == 'concept':
            img = art(ART[n]) if n in ART else None
            deck.add_concept_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                   section_kicker=f['section_kicker'], card_heading=f['card_heading'],
                                   lead=f['lead'], bullets=s['bullets'], notes=notes,
                                   side_image=img, side_alt=ART.get(n, '') or '')
        elif lay == 'two_column':
            deck.add_two_column_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                      left_kicker=f['left_kicker'], left_heading=f['left_heading'],
                                      left_bullets=s['left'], right_kicker=f['right_kicker'],
                                      right_heading=f['right_heading'], right_bullets=s['right'], notes=notes)
        elif lay == 'structure':
            deck.add_structure_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                     lead=f['lead'], cards=s['cards'], notes=notes)
        elif lay == 'support':
            deck.add_support_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                   philo_kicker=f['philo_kicker'], philo_heading=f['philo_heading'],
                                   philo_body=f['philo_body'], channels=s['channels'], notes=notes)
        else:
            raise ValueError(f'slide {n}: unknown layout {lay}')
    deck.save(OUT)
    print('saved', OUT, len(slides), 'slides')

if __name__ == '__main__':
    main()
