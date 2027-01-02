"""Make the Morph transitions of the DAKO × Viện STP ATVSLĐ deck actually move things.

Every slide of the user's file already has a Morph transition, but no object was paired across slides, so
PowerPoint could only cross-fade. This script names the objects that should travel from one slide to the next
with the same "!!" name (PowerPoint's rule for forcing a Morph match):

- the header (kicker dot, kicker, title, STP INSTITUTE tag, page number) stays put and its text morphs;
- agenda card 01 grows into section 01, and the photo glides on into slide 4;
- the photos of each section opener shrink into the matching cards on the next slide (9→10, 27→28, same photos);
- card grids reflow (10→11→12, 17→18→19, 24→25→26), the certificate frames slide (7→8), the logos move
  (5→6), the browser screenshot frame swaps sides (20→24), the light-streak background travels (1→2→3, 16→17, 26→27);
- anything that sits at the same place on two consecutive slides (e.g. the six-group indicator on 13–15) is
  paired automatically, so it stays still or changes colour instead of blinking.

Only shape names change (and a Morph transition is added where one is missing). Nothing moves on any slide.

    python decks/dako-stp-atld/add_morph.py <in.pptx> <out.pptx>
"""
import sys

from lxml import etree
from pptx import Presentation

CONTENT = [2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 25, 28, 29]
SECTIONS = [3, 9, 16, 27]

SPEC = {}  # slide -> {shape name: morph name}


def put(slide, **names):
    SPEC.setdefault(slide, {}).update({shape: f'!!{morph}' for morph, shape in names.items()})


def put_map(slide, mapping):
    SPEC.setdefault(slide, {}).update({shape: f'!!{morph}' for shape, morph in mapping.items()})


for s in CONTENT:
    put_map(s, {'Shape 0': 'kdot', 'Text 1': 'kicker', 'Text 2': 'title', 'Shape 3': 'tag', 'Text 4': 'tagtxt',
                'Text 5': 'pgno'})
for s in SECTIONS:
    put_map(s, {'Image 0': 'streak', 'Text 0': 'secno', 'Text 1': 'kicker', 'Text 2': 'title', 'Text 3': 'secdesc',
                'Shape 4': 'tag', 'Text 5': 'tagtxt', 'Text 6': 'pgno'})
# cover → agenda → section 01 → slide 4
put_map(1, {'Shape 2': 'tag', 'Text 3': 'tagtxt', 'Text 1': 'kicker', 'Image 3': 'streak', 'Image 4': 'logoSTP',
            'Picture 27': 'logoDAKO'})
put_map(2, {'Image 0': 'streak', 'Text 2': 'agenda', 'Text 7': 'secno', 'Text 8': 'title', 'Text 9': 'secdesc',
            'Image 1': 'hero'})
put_map(3, {'Image 1': 'hero'})
put_map(4, {'Image 3': 'hero', 'Text 6': 'secdesc'})
# subtitles under the titles (section description flows into them)
for s in (5, 10, 11, 12, 24, 28):
    put_map(s, {'Text 6': 'secdesc'})
# logos and the dark banner 5 → 6
put_map(5, {'Image 0': 'logoSTP', 'Picture 64': 'logoDAKO', 'Shape 45': 'dark'})
put_map(6, {'Image 0': 'logoSTP', 'Picture 64': 'logoDAKO', 'Shape 34': 'dark', 'Image 8': 'streak'})
# certificates 7 → 8
put_map(7, {'Shape 11': 'frame1', 'Shape 15': 'frame2', 'Image 1': 'doc1', 'Image 2': 'doc2'})
put_map(8, {'Shape 16': 'frame1', 'Shape 17': 'frame2', 'Image 3': 'doc1', 'Image 4': 'doc2'})
# section II photos → service cards → inspection cards → 6 steps
put_map(9, {'Image 1': 'cph1', 'Image 2': 'cph2', 'Image 3': 'cph3', 'Image 4': 'cph4'})
put_map(10, {'Shape 7': 'card1', 'Shape 14': 'card2', 'Shape 19': 'card3', 'Shape 24': 'card4', 'Shape 29': 'card5',
             'Image 0': 'cph1', 'Image 1': 'cph2', 'Image 2': 'cph3', 'Image 3': 'cph4', 'Image 4': 'cph5'})
put_map(11, {'Shape 7': 'card1', 'Shape 12': 'card2', 'Shape 17': 'card3', 'Shape 22': 'card4',
             'Image 0': 'cph1', 'Image 2': 'cph2', 'Image 4': 'cph3', 'Image 6': 'cph4'})
put_map(12, {'Shape 8': 'card1', 'Shape 13': 'card2', 'Shape 18': 'card3', 'Shape 23': 'card4', 'Shape 28': 'card5',
             'Shape 33': 'card6'})
# section III → problems → solution grid → 3-party hub
put_map(17, {'Image 0': 'streak', 'Shape 6': 'dark', 'Shape 10': 'card1', 'Shape 14': 'card2', 'Shape 18': 'card3',
             'Shape 22': 'card4', 'Shape 26': 'card5'})
put_map(18, {'Shape 12': 'dark', 'Shape 23': 'card1', 'Shape 26': 'card2', 'Shape 29': 'card3', 'Shape 32': 'card4',
             'Shape 35': 'card5'})
put_map(19, {'Shape 14': 'dark', 'Shape 7': 'card1', 'Shape 21': 'card4', 'Image 1': 'logoSTP'})
# the browser screenshot frame, 20 → 24
for s, frame, shot in ((20, 'Shape 6', 'Image 0'), (21, 'Shape 23', 'Image 0'), (22, 'Shape 6', 'Image 0'),
                       (23, 'Shape 18', 'Image 5'), (24, 'Shape 7', 'Image 0')):
    put_map(s, {frame: 'screen', shot: 'shot'})
put_map(23, {'Image 0': 'streak'})
put_map(24, {'Shape 10': 'card1', 'Shape 14': 'card2', 'Shape 18': 'card3'})
put_map(25, {'Shape 6': 'card1', 'Shape 11': 'card2', 'Shape 16': 'card3'})
put_map(26, {'Shape 0': 'tag', 'Text 1': 'tagtxt', 'Text 2': 'pgno', 'Text 3': 'kicker', 'Text 4': 'title',
             'Image 1': 'streak', 'Shape 7': 'card1', 'Shape 9': 'card2', 'Shape 11': 'card3'})
# section IV photos → the same photos in the activity grid → the handshake photo
put_map(27, {'Image 1': 'ph1', 'Image 2': 'ph3', 'Image 3': 'ph5', 'Image 4': 'ph8'})
put_map(28, {'Image 0': 'ph1', 'Image 2': 'ph3', 'Image 4': 'ph5', 'Image 7': 'ph8'})
put_map(29, {'Image 0': 'ph1'})
put_map(30, {'Shape 0': 'tag', 'Text 1': 'tagtxt', 'Text 2': 'pgno', 'Text 4': 'title', 'Text 5': 'kicker',
             'Image 2': 'streak', 'Image 3': 'logoSTP', 'Picture 38': 'logoDAKO'})

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
MORPH = (
    '<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
    'xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main">'
    '<mc:Choice Requires="p159"><p:transition xmlns:p="%s" '
    'xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" spd="slow" p14:dur="2000">'
    '<p159:morph option="byObject"/></p:transition></mc:Choice>'
    '<mc:Fallback><p:transition xmlns:p="%s" spd="slow"><p:fade/></p:transition></mc:Fallback>'
    '</mc:AlternateContent>' % (P, P))


def geom(sh):
    return (sh.shape_type, round(sh.left / 9144), round(sh.top / 9144), round(sh.width / 9144), round(sh.height / 9144))


def ensure_morph(slide):
    sld = slide._element
    if b'p159:morph' in etree.tostring(sld):
        return False
    for old in sld.findall(f'{{{P}}}transition'):
        sld.remove(old)
    node = etree.fromstring(MORPH)
    timing = sld.find(f'{{{P}}}timing')
    (timing.addprevious if timing is not None else sld.append)(node)
    return True


def main(src, out):
    prs = Presentation(src)
    slides = list(prs.slides)
    orig = []   # names as the user's file has them (names used twice on a slide are left alone)
    for s in slides:
        names = [sh.name for sh in s.shapes]
        orig.append({sh.name: sh for sh in s.shapes if names.count(sh.name) == 1})
    # 1. the planned pairs
    for si, mapping in SPEC.items():
        shapes = orig[si - 1]
        for name, morph in mapping.items():
            assert name in shapes, f'slide {si}: no shape {name!r}'
            shapes[name].name = morph
    # 2. anything left at the same place with the same name on two consecutive slides
    auto = 0
    for i in range(len(slides) - 1):
        a, b = orig[i], orig[i + 1]
        used_b = {sh.name for sh in slides[i + 1].shapes if sh.name.startswith('!!')}
        for name, sb in b.items():
            sa = a.get(name)
            if sa is None or sb.name.startswith('!!') or geom(sa) != geom(sb):
                continue
            morph = sa.name if sa.name.startswith('!!') else f'!!{name}'
            if morph in used_b:
                continue
            sa.name = sb.name = morph
            used_b.add(morph)
            auto += 1
    added = sum(ensure_morph(s) for s in slides)
    # checks and report
    report = []
    for i, s in enumerate(slides, 1):
        names = [sh.name for sh in s.shapes if sh.name.startswith('!!')]
        assert len(names) == len(set(names)), f'slide {i}: duplicate morph names'
        if i > 1:
            prev = {sh.name for sh in slides[i - 2].shapes if sh.name.startswith('!!')}
            report.append((i, sorted(prev & set(names))))
    prs.save(out)
    print(f'saved {out}: {auto} same-place pairs, morph added to {added} slides')
    for i, pairs in report:
        print(f'  {i - 1:2d}->{i:2d} ({len(pairs):2d}) ' + ' '.join(p[2:] for p in pairs))


if __name__ == '__main__':
    main(*sys.argv[1:3])
