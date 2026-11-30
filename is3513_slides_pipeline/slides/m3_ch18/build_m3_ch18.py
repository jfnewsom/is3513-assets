"""build_m3_ch18.py - IS3513 Module 1, Chapter 2

Reads M3-CH18_slide_guide.md (approved content pass) and renders the 24-slide
deck. The guide is the single source of truth for slide text and scripts.
On-slide text has the spoken acronym spacing (S S H) collapsed to SSH; the
speaker notes keep the spaced form for ElevenLabs.
"""
import os, re, sys, shutil
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from build_lib import (DeckBuilder, format_concept_notes, format_title_notes, art)  # noqa: E402

HERE = Path(__file__).resolve().parent
GUIDE = HERE / 'M3-CH18_slide_guide.md'
OUT = os.environ.get('OUT', '/home/claude/M3-CH18.pptx')

# slide number -> art id (None = no image)
ART = {2: 'ch18-02-what-this-deck', 3: 'ch18-03-what-cloud-computing', 4: 'ch18-04-on-demand-self', 5: 'ch18-05-broad-network-access', 6: 'ch18-06-rapid-elasticity-measured', 7: 'ch18-07-infrastructure-as-service', 8: 'ch18-08-platform-as-service', 9: 'ch18-09-software-as-service', 10: 'ch18-10-anything-as-service', 11: 'ch18-11-level-control-each', 12: 'ch18-12-public-cloud', 13: 'ch18-13-private-cloud', 14: 'ch18-14-hybrid-community-clouds', 15: 'ch18-15-on-premises-vs', 16: 'ch18-16-cloud-service-providers', 17: 'ch18-17-shared-responsibility-idea', 18: 'ch18-18-security-as-service', 19: 'ch18-19-cloud-access-security'}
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
    deck = DeckBuilder(png_out='/home/claude/m3_ch18_pngs', work='/tmp/build_m3_ch18')
    for n in sorted(slides):
        s, f = slides[n], slides[n]['f']
        notes = format_concept_notes(s['script'], s['terms'] or None, s['think'] or None, s['src'])
        lay = s['layout']
        if lay == 'title':
            deck.add_title_slide(course_id=f['course_id'], course_name=f['course_name'],
                                 subtitle=f['subtitle'],
                                 notes=format_title_notes('M3-CH18', 'Cloud Computing', s['script']))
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
