"""build_m4_ch16.py - IS3513 Module 1, Chapter 2

Reads M4-CH16_slide_guide.md (approved content pass) and renders the 24-slide
deck. The guide is the single source of truth for slide text and scripts.
On-slide text has the spoken acronym spacing (S S H) collapsed to SSH; the
speaker notes keep the spaced form for ElevenLabs.
"""
import os, re, sys, shutil
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from build_lib import (DeckBuilder, format_concept_notes, format_title_notes, art)  # noqa: E402

HERE = Path(__file__).resolve().parent
GUIDE = HERE / 'M4-CH16_slide_guide.md'
OUT = os.environ.get('OUT', '/home/claude/M4-CH16.pptx')

# slide number -> art id (None = no image)
ART = {2: 'ch16-02-what-this-deck', 3: 'ch16-03-seeing-network', 4: 'ch16-04-dns-port-discovery', 5: 'ch16-05-connections-routes', 6: 'ch16-06-reconnaissance-tools', 7: 'ch16-07-scanners-sandboxes', 8: 'ch16-08-files-text', 9: 'ch16-09-shells-scripts', 10: 'ch16-10-packet-capture-replay', 11: 'ch16-11-forensic-tools', 12: 'ch16-12-tool-suites', 13: 'ch16-13-attack-testing-suites', 14: 'ch16-14-penetration-testing', 15: 'ch16-15-reconnaissance', 17: 'ch16-17-pivoting', 18: 'ch16-18-exploitation-persistence-escalation', 19: 'ch16-19-vulnerability-testing-scanning', 22: 'ch16-22-cve-cvss', 23: 'ch16-23-black-white-gray', 24: 'ch16-24-configuration-review-logs', 25: 'ch16-25-cloud-premises-zero', 26: 'ch16-26-weak-configurations', 27: 'ch16-27-weak-encryption-protocols', 28: 'ch16-28-patch-management-legacy'}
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
    deck = DeckBuilder(png_out='/home/claude/m4_ch16_pngs', work='/tmp/build_m4_ch16')
    for n in sorted(slides):
        s, f = slides[n], slides[n]['f']
        notes = format_concept_notes(s['script'], s['terms'] or None, s['think'] or None, s['src'])
        lay = s['layout']
        if lay == 'title':
            deck.add_title_slide(course_id=f['course_id'], course_name=f['course_name'],
                                 subtitle=f['subtitle'],
                                 notes=format_title_notes('M4-CH16', 'Tools and Testing', s['script']))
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
