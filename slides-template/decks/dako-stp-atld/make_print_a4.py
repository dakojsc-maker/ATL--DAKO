"""Print edition of the DAKO × Viện STP ATVSLĐ deck: A4 landscape, no transitions or animations.

The 16:9 slides (13.333 × 7.5 in) become A4 landscape pages (297 × 210 mm):
- everything is scaled by the width ratio s = 297 mm / 13.333 in (≈ 0.877): positions, sizes, paragraph spacing,
  indents, text insets, line widths and shadows; font size and letter spacing by 0.995 s, so that tight lines
  still break exactly as in the 16:9 original;
- the extra page height (≈ 43 mm) is shared out instead of left as white bands:
  - full-height pictures (cover photo, textured backgrounds) stretch over the whole page height, with their crop
    widened so nothing is distorted;
  - objects hanging from the top edge (the STP INSTITUTE tab) stay on the top edge;
  - objects sitting on the bottom edge (background streaks, the page number) stay on the bottom edge;
  - all other content is centred vertically;
- slide backgrounds are solid fills, so they cover the page by themselves;
- a running footer "HỒ SƠ NĂNG LỰC ATVSLĐ · VIỆN STP × DAKO" is added beside the page number (not on the cover);
- Morph transitions and any animation timing are removed.

    python decks/dako-stp-atld/make_print_a4.py <in.pptx> <out.pptx>
"""
import copy
import sys

from lxml import etree
from pptx import Presentation
from pptx.oxml.ns import qn

W0, H0 = 12192000, 6858000          # 13.333 × 7.5 in
W, H = 10692000, 7560000            # 297 × 210 mm
S = W / W0                          # uniform scale
R = H / H0                          # vertical scale for full-height objects
DY = (H - H0 * S) / 2               # centring offset for ordinary content
F = S * 0.995                      # text scale: 0.5 % below S keeps every line break of the 16:9 original
EPS = 18288                         # 0.02 in
FOOTER = 'HỒ SƠ NĂNG LỰC ATVSLĐ  ·  VIỆN STP × DAKO'
MC = 'http://schemas.openxmlformats.org/markup-compatibility/2006'

SCALE_ATTRS = {  # element local name -> attributes measured in EMU or 1/100 pt
    'rPr': ('sz', 'spc'), 'defRPr': ('sz', 'spc'), 'endParaRPr': ('sz', 'spc'),  # scaled by F
    'bodyPr': ('lIns', 'tIns', 'rIns', 'bIns'), 'pPr': ('marL', 'indent'), 'lvl1pPr': ('marL', 'indent'),
    'ln': ('w',), 'outerShdw': ('dist', 'blurRad'), 'innerShdw': ('dist', 'blurRad'), 'glow': ('rad',),
    'softEdge': ('rad',), 'spcPts': ('val',), 'buSzPts': ('val',), 'tab': ('pos',),
}


def scale_attrs(root):
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        name = etree.QName(el).localname
        for a in SCALE_ATTRS.get(name, ()):
            v = el.get(a)
            if v is not None and v.lstrip('-').isdigit():
                k = F if name in ('rPr', 'defRPr', 'endParaRPr') else S
                el.set(a, str(int(round(int(v) * k))))


def place(sh):
    """Move/resize one top-level shape; return 'full' if it was stretched over the page height."""
    t, h = sh.top, sh.height
    b = t + h
    x, w = sh.left, sh.width
    kind = 'mid'
    if t <= EPS and b >= H0 - EPS:
        kind, nt, nh = 'full', t * R, h * R
    elif t <= EPS:
        kind, nt, nh = 'top', t * S, h * S
    elif b >= H0 - EPS or t >= 7.0 * 914400:
        kind, nt, nh = 'bottom', H - (H0 - t) * S, h * S
    else:
        nt, nh = t * S + DY, h * S
    sh.left, sh.top, sh.width, sh.height = int(round(x * S)), int(round(nt)), int(round(w * S)), int(round(nh))
    if kind == 'full' and sh.shape_type == 13:   # keep the picture undistorted: crop more of its width
        fx = 1 - sh.crop_left - sh.crop_right
        extra = fx - fx * S / R
        sh.crop_left += extra / 2
        sh.crop_right += extra / 2
    return kind


def strip_transitions(sld):
    for el in list(sld):
        tag = etree.QName(el)
        if tag.localname in ('transition', 'timing'):
            sld.remove(el)
        elif tag.namespace == MC and tag.localname == 'AlternateContent' and b'transition' in etree.tostring(el):
            sld.remove(el)


def add_footer(slide, pgno):
    el = copy.deepcopy(pgno._element)
    slide.shapes._spTree.insert_element_before(el, 'p:extLst')
    ft = slide.shapes[-1]
    ft.name = 'Footer (print)'
    ft.left, ft.width = int(round(0.6 * 914400 * S)), int(round(7.0 * 914400 * S))
    ft.top, ft.height = pgno.top, pgno.height
    p = ft.text_frame.paragraphs[0]
    p.runs[0].text = FOOTER
    for r in p.runs[1:]:
        r._r.getparent().remove(r._r)
    pPr = p._p.get_or_add_pPr()
    pPr.set('algn', 'l')
    for r in p.runs:
        r.font.bold = False


def pgno_of(slide):
    cands = [sh for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.strip().isdigit()]
    best = max(cands, key=lambda sh: sh.top, default=None)
    return best if best is not None and best.top > 7.5 * 914400 else None


def main(src, out):
    prs = Presentation(src)
    prs.slide_width, prs.slide_height = W, H
    kinds = {}
    for i, slide in enumerate(prs.slides, 1):
        sld = slide._element
        strip_transitions(sld)
        for sh in slide.shapes:
            k = place(sh)
            kinds.setdefault(k, []).append(f'{i}:{sh.name}')
        scale_attrs(sld.find(qn('p:cSld')))
        if i > 1:
            pg = pgno_of(slide)
            assert pg is not None, f'slide {i}: page number not found'
            add_footer(slide, pg)
    prs.core_properties.title = 'Hồ sơ năng lực ATLĐ Dako-Viện STP (bản in A4)'
    prs.save(out)
    print('saved', out)
    for k in ('full', 'top', 'bottom'):
        print(f'  {k:6s}', ' '.join(kinds.get(k, [])))


if __name__ == '__main__':
    main(*sys.argv[1:3])
