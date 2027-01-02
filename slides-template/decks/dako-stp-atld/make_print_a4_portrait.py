"""Portrait print edition of the DAKO × Viện STP ATVSLĐ deck: A4 upright, 25 mm binding margin on the left.

A 16:9 slide cannot simply be shrunk onto an upright A4 page (body text would fall to ~6 pt), so every slide
is re-flowed onto its own page:
- header: the kicker and the title are re-wrapped to the page width; the STP INSTITUTE tab hangs from the top
  edge at the right margin;
- body: objects are grouped into blocks (shapes that overlap, e.g. a card with its picture and text), the blocks
  are split into columns and rows (XY-cut), and on the narrow page
  - columns that no longer fit side by side are stacked,
  - rows of similar cards become a grid with fewer columns,
  - small items (pills) flow onto several lines,
  - a text box that is too wide is re-wrapped to the page width (its height measured with the same font metrics
    LibreOffice uses: Liberation Sans for Arial, Carlito for Calibri);
  the body then gets the largest scale (≤ 100 %) at which it fits the page;
- dark pages (sections, quote, thank-you) keep their background colour on the full sheet and are centred
  vertically; background pictures are re-cropped to the upright page; the cover is rebuilt with the photo on top;
- footer "HỒ SƠ NĂNG LỰC ATVSLĐ · VIỆN STP × DAKO" and the page number on every page but the cover;
- no transitions or animations.

    python decks/dako-stp-atld/make_print_a4_portrait.py <in.pptx> <out.pptx>
"""
import copy
import sys

from lxml import etree
from PIL import ImageFont
from pptx import Presentation
from pptx.oxml.ns import qn

IN, PT, MM = 914400, 12700, 36000
W0, H0 = 12192000, 6858000
PW, PH = 210 * MM, 297 * MM
ML, MR, MT, MB = 25 * MM, 12 * MM, 14 * MM, 14 * MM
X0, X1 = ML, PW - MR
AW = X1 - X0
FOOT_Y = PH - MB - int(0.22 * IN)          # footer line
BODY_BOTTOM = FOOT_Y - int(0.25 * IN)
KH = 0.95                                  # header scale
KD = 0.80                                  # columns that would need a smaller scale than this are stacked instead
FOOTER = 'HỒ SƠ NĂNG LỰC ATVSLĐ  ·  VIỆN STP × DAKO'
DARK = {1, 3, 9, 16, 26, 27, 30}
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
MC = 'http://schemas.openxmlformats.org/markup-compatibility/2006'

FONT_FILES = {
    ('Arial', 0, 0): 'liberation/LiberationSans-Regular.ttf', ('Arial', 1, 0): 'liberation/LiberationSans-Bold.ttf',
    ('Arial', 0, 1): 'liberation/LiberationSans-Italic.ttf', ('Arial', 1, 1): 'liberation/LiberationSans-BoldItalic.ttf',
    ('Calibri', 0, 0): 'crosextra/Carlito-Regular.ttf', ('Calibri', 1, 0): 'crosextra/Carlito-Bold.ttf',
    ('Calibri', 0, 1): 'crosextra/Carlito-Italic.ttf', ('Calibri', 1, 1): 'crosextra/Carlito-BoldItalic.ttf',
}
LINE = {'Arial': 1.15, 'Calibri': 1.22}
_fonts = {}


def font(face, b, i):
    key = (face if face in LINE else 'Calibri', int(b), int(i))
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype('/usr/share/fonts/truetype/' + FONT_FILES[key], 1000)
    return _fonts[key], key[0]


# ---------------------------------------------------------------- text measurement
def _rstyle(rpr):
    if rpr is None:
        return 'Calibri', 0, 0, 1800, 0, False
    lat = rpr.find(qn('a:latin'))
    return ((lat.get('typeface') if lat is not None else 'Calibri'), rpr.get('b') in ('1', 'true'),
            rpr.get('i') in ('1', 'true'), int(rpr.get('sz', 1800)), int(rpr.get('spc', 0)), rpr.get('cap') == 'all')


def _tokens(p):
    """(text, style) pieces of one paragraph, split after spaces; '\n' for a line break."""
    out = []
    for el in p:
        tag = etree.QName(el).localname
        if tag in ('r', 'fld'):
            st = _rstyle(el.find(qn('a:rPr')))
            t = el.findtext(qn('a:t')) or ''
            if st[5]:
                t = t.upper()
            word = ''
            for ch in t:
                word += ch
                if ch == ' ':
                    out.append((word, st)); word = ''
            if word:
                out.append((word, st))
        elif tag == 'br':
            out.append(('\n', None))
    return out


def _w(text, st, fs):
    f, _ = font(st[0], st[1], st[2])
    size = st[3] / 100 * fs
    return (f.getlength(text) / 1000 * size + len(text) * st[4] / 100 * fs) * PT


def measure(txBody, width, fs):
    """Height (EMU), widest line (EMU) and line count of a text body wrapped at `width`, fonts scaled by fs."""
    bp = txBody.find(qn('a:bodyPr'))
    li, ri = int(bp.get('lIns', 91440)) * fs, int(bp.get('rIns', 91440)) * fs
    ti, bi = int(bp.get('tIns', 45720)) * fs, int(bp.get('bIns', 45720)) * fs
    avail = width - li - ri
    total, widest, nl = ti + bi, 0, 0
    for p in txBody.findall(qn('a:p')):
        ppr = p.find(qn('a:pPr'))
        marl = int(ppr.get('marL', 0)) * fs if ppr is not None else 0
        ind = int(ppr.get('indent', 0)) * fs if ppr is not None else 0
        pct = 1.0
        if ppr is not None and ppr.find(qn('a:lnSpc')) is not None:
            c = ppr.find(qn('a:lnSpc'))[0]
            pct = int(c.get('val')) / 100000 if etree.QName(c).localname == 'spcPct' else None
        toks = _tokens(p)
        end = p.find(qn('a:endParaRPr'))
        base = _rstyle(end if end is not None else (p.find('.//' + qn('a:rPr'))))
        lines, cur, curw, cursz = [], [], 0, 0
        limit = avail - marl - ind
        for t, st in toks:
            if t == '\n':
                lines.append((curw, cursz or base)); cur, curw, cursz = [], 0, 0; limit = avail - marl; continue
            tw = _w(t, st, fs)
            tw_trim = _w(t.rstrip(), st, fs)
            if cur and curw + tw_trim > limit:
                lines.append((curw, cursz)); cur, curw, cursz = [], 0, 0; limit = avail - marl
            cur.append(t); curw += tw
            cursz = max(cursz, st[3]) if isinstance(cursz, int) else st[3]
            face = st[0]
        if cur or not lines:
            lines.append((curw, cursz or base[3]))
        for lw, sz in lines:
            sz = sz if isinstance(sz, int) else base[3]
            lh = sz / 100 * fs * LINE.get(base[0], 1.2) * PT
            total += lh * pct if pct else lh
            widest = max(widest, lw + marl + li + ri)
            nl += 1
        for tag, sign in (('a:spcBef', 1), ('a:spcAft', 1)):
            el = ppr.find(qn(tag)) if ppr is not None else None
            if el is not None and el.find(qn('a:spcPts')) is not None:
                total += int(el.find(qn('a:spcPts')).get('val')) / 100 * fs * PT
    return int(total * 1.04), int(widest), nl


# ---------------------------------------------------------------- shapes
def has_fill(sh):
    sp = sh._element.find(qn('p:spPr'))
    if sp is None:
        return True
    if any(sp.find(qn(t)) is not None for t in ('a:solidFill', 'a:gradFill', 'a:blipFill', 'a:pattFill')):
        return True
    ln = sp.find(qn('a:ln'))
    return ln is not None and ln.find(qn('a:noFill')) is None and len(ln)


def vbox(sh):
    """Visual box: for a pure text box, the extent of its text; otherwise the shape box."""
    x, y, w, h = sh.left, sh.top, sh.width, sh.height
    if sh.has_text_frame and not has_fill(sh) and sh.shape_type != 13:
        _, tw, _ = measure(sh._element.find(qn('p:txBody')), w, 1.0)
        tw = min(tw + 2 * PT, w)
        al = (sh.text_frame.paragraphs[0]._p.find(qn('a:pPr')).get('algn')
              if sh.text_frame.paragraphs[0]._p.find(qn('a:pPr')) is not None else None)
        if al == 'ctr':
            x = x + (w - tw) / 2
        elif al == 'r':
            x = x + w - tw
        w = tw
    return [x, y, x + w, y + h]


def scale_attrs(root, fs):
    table = {'rPr': ('sz', 'spc'), 'defRPr': ('sz', 'spc'), 'endParaRPr': ('sz', 'spc'),
             'bodyPr': ('lIns', 'tIns', 'rIns', 'bIns'), 'pPr': ('marL', 'indent'), 'ln': ('w',),
             'outerShdw': ('dist', 'blurRad'), 'spcPts': ('val',), 'buSzPts': ('val',)}
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        for a in table.get(etree.QName(el).localname, ()):
            v = el.get(a)
            if v is not None and v.lstrip('-').isdigit():
                el.set(a, str(int(round(int(v) * fs))))


# ---------------------------------------------------------------- blocks and XY-cut
class Block:
    def __init__(self, members):
        self.members = members
        bs = [vbox(m) for m in members]
        self.box = [min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)]

    @property
    def w(self): return self.box[2] - self.box[0]

    @property
    def h(self): return self.box[3] - self.box[1]

    def single_text(self):
        m = self.members
        return len(m) == 1 and m[0].has_text_frame and not has_fill(m[0]) and m[0].shape_type != 13


def blocks(shapes, tol=0.02 * IN):
    boxes = [vbox(s) for s in shapes]
    parent = list(range(len(shapes)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for i in range(len(shapes)):
        for j in range(i + 1, len(shapes)):
            a, b = boxes[i], boxes[j]
            if a[0] < b[2] - tol and b[0] < a[2] - tol and a[1] < b[3] - tol and b[1] < a[3] - tol:
                parent[find(i)] = find(j)
    groups = {}
    for i, s in enumerate(shapes):
        groups.setdefault(find(i), []).append(s)
    return [Block(g) for g in groups.values()]


def split(items, axis, gap=0.0):
    i0, i1 = (0, 2) if axis == 'x' else (1, 3)
    items = sorted(items, key=lambda b: b.box[i0])
    out, end = [], None
    for b in items:
        if out and b.box[i0] < end - gap:
            out[-1].append(b); end = max(end, b.box[i1])
        else:
            out.append([b]); end = b.box[i1]
    return out


def tree(items):
    if len(items) == 1:
        return ('leaf', items[0])
    gx = split(items, 'x', gap=0.02 * IN)
    gy = split(items, 'y', gap=0.02 * IN)
    if len(gx) > 1:
        top = min(b.box[1] for b in items)
        bot = max(b.box[3] for b in items)
        cover = min((max(b.box[3] for b in g) - min(b.box[1] for b in g)) / (bot - top) for g in gx)
        if cover >= 0.8 or len(gy) == 1:          # real columns (or no way to cut into rows)
            return ('cols', [tree(x) for x in gx])
    if len(gy) > 1:
        return ('rows', [tree(x) for x in gy])
    return ('leaf', Block([m for b in items for m in b.members]))


def leaf_cols(node):
    return node[0] == 'cols' and len(node[1]) >= 2 and all(c[0] == 'leaf' for c in node[1])


def similar(ws):
    return max(ws) / max(min(ws), 1) < 1.25


def grids(node):
    """Rows of similar cards (one or several consecutive rows) become one grid node."""
    kind = node[0]
    if kind == 'leaf':
        return node
    kids = [grids(c) for c in node[1]]
    if kind == 'cols':
        if all(c[0] == 'leaf' for c in kids) and similar([c[1].w for c in kids]):
            return ('grid', [c[1] for c in kids], len(kids))
        # neighbouring columns that are stacks of the same number of similar cards form one grid
        def stack(c):
            return c[0] == 'rows' and all(x[0] == 'leaf' for x in c[1])
        merged, i = [], 0
        while i < len(kids):
            j = i
            while (j + 1 < len(kids) and stack(kids[i]) and stack(kids[j + 1])
                   and len(kids[j + 1][1]) == len(kids[i][1])
                   and similar([x[1].w for c in kids[i:j + 2] for x in c[1]])):
                j += 1
            if j > i:
                run = kids[i:j + 1]
                cells = [run[c][1][r][1] for r in range(len(run[0][1])) for c in range(len(run))]
                merged.append(('grid', cells, len(run)))
            else:
                merged.append(kids[i])
            i = j + 1
        return ('cols', merged) if len(merged) > 1 else merged[0]
    out, run = [], []

    def flush():
        if run:
            if len(run) == 1:
                out.append(run[0])
            else:
                out.append(('grid', [b for g in run for b in g[1]], run[0][2]))
            run.clear()
    for c in kids:
        if c[0] == 'grid' and (not run or (c[2] == run[0][2] and similar([b.w for g in run + [c] for b in g[1]]))):
            run.append(c)
        else:
            flush()
            if c[0] == 'grid':
                run.append(c)
            else:
                out.append(c)
    flush()
    return ('rows', out) if len(out) > 1 else out[0]


def root_tree(items):
    g = split(items, 'y', gap=0.02 * IN)
    if len(g) > 1:
        band = g[0]
        if max(b.box[3] for b in band) - min(b.box[1] for b in band) < 0.7 * IN:
            rest = [b for grp in g[1:] for b in grp]
            return grids(('rows', [tree(band), tree(rest)]))
    return grids(tree(items))


def box_of(node):
    if node[0] == 'leaf':
        return node[1].box
    bs = [b.box for b in node[1]] if node[0] == 'grid' else [box_of(c) for c in node[1]]
    return [min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)]


# ---------------------------------------------------------------- layout
def lay(node, aw, k):
    """Return (width, height, placements); placement = (shape, x, y, w, h, fs, rewrap) relative to the node."""
    kind = node[0]
    if kind == 'leaf':
        b = node[1]
        bx, by = b.box[0], b.box[1]
        if b.single_text() and b.members[0].width >= 3.5 * IN and aw > b.w * k + 0.3 * IN:
            m = b.members[0]                      # a paragraph on its own line: use the whole width
            h, _, _ = measure(m._element.find(qn('p:txBody')), aw, k)
            return aw, h, [(m, 0, 0, aw, h, k, True)]
        if b.w * k <= aw + 1:
            pl = [clip((m, (m.left - bx) * k, (m.top - by) * k, m.width * k, m.height * k, k, False), aw)
                  for m in b.members]
            return b.w * k, b.h * k, pl
        if b.single_text():
            m = b.members[0]
            h, _, _ = measure(m._element.find(qn('p:txBody')), aw, k)
            return aw, max(h, m.height * k), [(m, 0, 0, aw, max(h, m.height * k), k, True)]
        kk = aw / b.w
        pl = [(m, (m.left - bx) * kk, (m.top - by) * kk, m.width * kk, m.height * kk, kk, False) for m in b.members]
        return aw, b.h * kk, pl
    if kind == 'grid':
        return lay_grid(node[1], node[2], aw, k)
    kids = node[1]
    boxes = [box_of(c) for c in kids]
    nb = box_of(node)
    if kind == 'rows':
        y, out, wmax, prev = 0, [], 0, None
        for c, cb in zip(kids, boxes):
            if prev is not None:
                y += max(0, cb[1] - prev) * k
            xo = (cb[0] - nb[0]) * k
            cw, ch, pl = lay(c, aw - xo if xo < aw * 0.6 else aw, k)
            if xo + cw > aw:
                xo = max(0, aw - cw)
            out += [(s, x + xo, yy + y, w, h, f, r) for s, x, yy, w, h, f, r in pl]
            y += ch; prev = cb[3]; wmax = max(wmax, xo + cw)
        return wmax, y, out
    # columns
    span = (nb[2] - nb[0]) * k
    if (nb[2] - nb[0]) * max(k, KD) <= aw + 1:
        out, hmax = [], 0
        for c, cb in zip(kids, boxes):
            cw, ch, pl = lay(c, (cb[2] - cb[0]) * k + 1, k)
            xo, yo = (cb[0] - nb[0]) * k, (cb[1] - nb[1]) * k
            out += [(s, x + xo, y + yo, w, h, f, r) for s, x, y, w, h, f, r in pl]
            hmax = max(hmax, yo + ch)
        return span, hmax, out
    widths = [(b[2] - b[0]) * k for b in boxes]
    gaps = [(boxes[i + 1][0] - boxes[i][2]) * k for i in range(len(boxes) - 1)]
    g = max(min(gaps) if gaps else 0, 0.12 * IN)
    if max(widths) * max(k, KD) / k <= aw / 2 + 1:
        similar = False
        out, y = [], 0
        if similar:
            cw = max(widths)
            ncol = max(1, int((aw + g) // (cw + g)))
            step = (aw - cw) / (ncol - 1) if ncol > 1 else 0
            for r0 in range(0, len(kids), ncol):
                rowh = 0
                for j, c in enumerate(kids[r0:r0 + ncol]):
                    _, ch, pl = lay(c, cw + 1, k)
                    out += [(s, x + j * step, yy + y, w, h, f, r) for s, x, yy, w, h, f, r in pl]
                    rowh = max(rowh, ch)
                y += rowh + g
            return aw, y - g, out
        x, rowh = 0, 0
        for c, cw in zip(kids, widths):
            if x > 0 and x + cw > aw:
                x, y, rowh = 0, y + rowh + g, 0
            _, ch, pl = lay(c, cw + 1, k)
            out += [(s, xx + x, yy + y, w, h, f, r) for s, xx, yy, w, h, f, r in pl]
            x += cw + g; rowh = max(rowh, ch)
        return aw, y + rowh, out
    # stack, keeping neighbours side by side while they still fit the width
    packs, cur, curw = [], [], 0
    for c, cb in zip(kids, boxes):
        wkd = (cb[2] - cb[0]) * max(k, KD)
        if cur and curw + g + wkd <= aw + 1:
            cur.append((c, cb)); curw += g + wkd
        else:
            if cur:
                packs.append(cur)
            cur, curw = [(c, cb)], wkd
    packs.append(cur)
    out, y = [], 0
    gap = 0.22 * IN * k
    for pack in packs:
        if len(pack) == 1:
            cw, ch, pl = lay(pack[0][0], aw, k)
            out += [(s, x, yy + y, w, h, f, r) for s, x, yy, w, h, f, r in pl]
            y += ch + gap
            continue
        x, rowh = 0, 0
        for c, cb in pack:
            cw, ch, pl = lay(c, (cb[2] - cb[0]) * k + 1, k)
            out += [(s, xx + x, yy + y, w, h, f, r) for s, xx, yy, w, h, f, r in pl]
            x += cw + g; rowh = max(rowh, ch)
        y += rowh + gap
    return aw, y - gap, out


def lay_grid(cells, n0, aw, k):
    nat = max(b.w for b in cells)
    gaps = []
    for a, b in zip(cells, cells[1:]):
        if abs(a.box[1] - b.box[1]) < 0.1 * IN and b.box[0] > a.box[2]:
            gaps.append(b.box[0] - a.box[2])
    g = max(min(gaps) * k if gaps else 0, 0.14 * IN)
    kd = max(k, KD)
    ncol = n0 if n0 * nat * kd + (n0 - 1) * g <= aw + 1 else max(1, int((aw + g) // (nat * kd + g)))
    ncol = min(ncol, len(cells))
    fill = (aw - (ncol - 1) * g) / ncol
    kc = max(k, min(fill / nat, 1.0, k * 1.15)) if ncol > 1 or nat * k < aw else min(k, aw / nat)
    kc = min(kc, fill / nat) if ncol > 1 else min(kc, aw / nat)
    cw = nat * kc
    gap = min((aw - ncol * cw) / (ncol - 1), max(g, 0.35 * IN)) if ncol > 1 else 0
    x0 = (aw - ncol * cw - (ncol - 1) * gap) / 2 if ncol > 1 else 0
    out, y = [], 0
    for r0 in range(0, len(cells), ncol):
        rowh = 0
        for j, b in enumerate(cells[r0:r0 + ncol]):
            _, ch, pl = lay(('leaf', b), cw + 1, kc)
            out += [(s, x + x0 + j * (cw + gap), yy + y, w, h, f, r) for s, x, yy, w, h, f, r in pl]
            rowh = max(rowh, ch)
        y += rowh + g
    return aw, y - g, out


def clip(place, aw):
    """Keep a text-only box inside the column without moving its text (box may be wider than its text)."""
    m, x, y, w, h, fs, rw = place
    if not (m.has_text_frame and not has_fill(m) and m.shape_type != 13) or (x >= 0 and x + w <= aw):
        return place
    vb = vbox(m)
    ext = (vb[2] - vb[0]) * fs
    ppr = m.text_frame.paragraphs[0]._p.find(qn('a:pPr'))
    al = ppr.get('algn') if ppr is not None else None
    if al == 'ctr':
        c = x + w / 2
        half = max(ext / 2 + PT, min(w / 2, c, aw - c))
        return (m, c - half, y, 2 * half, h, fs, rw)
    if al == 'r':
        right = x + w
        nx = max(x, 0, right - max(ext + 2 * PT, right))
        return (m, nx, y, right - nx, h, fs, rw)
    return (m, x, y, max(ext + 2 * PT, min(w, aw - x)), h, fs, rw)


def fit(node, aw, ah, kmax=1.0, kmin=0.55):
    k = kmax
    while True:
        w, h, pl = lay(node, aw, k)
        if h <= ah or k <= kmin:
            return k, w, h, pl
        k = round(k - 0.02, 3)


def apply(pl, ox, oy):
    for s, x, y, w, h, fs, rewrap in pl:
        s.left, s.top, s.width, s.height = int(ox + x), int(oy + y), int(w), int(h)
        scale_attrs(s._element, fs)
        if rewrap:
            bp = s._element.find('.//' + qn('a:bodyPr'))
            bp.set('wrap', 'square')


# ---------------------------------------------------------------- page pieces
def is_pgno(sh):
    return sh.has_text_frame and sh.text_frame.text.strip().isdigit() and sh.top > 7.0 * IN


def is_tag(sh):
    return sh.top < 0.05 * IN and sh.left > 10 * IN


def cover_picture(sh, x, y, w, h, anchor=0.5):
    """Place picture in the box, cropping (not stretching) to the new aspect."""
    a0 = sh.width / sh.height
    a1 = w / h
    fx, fy = 1 - sh.crop_left - sh.crop_right, 1 - sh.crop_top - sh.crop_bottom
    if a1 < a0:
        nfx = fx * a1 / a0
        extra = fx - nfx
        sh.crop_left += extra * anchor; sh.crop_right += extra * (1 - anchor)
    elif a1 > a0:
        nfy = fy * a0 / a1
        extra = fy - nfy
        sh.crop_top += extra * anchor; sh.crop_bottom += extra * (1 - anchor)
    sh.left, sh.top, sh.width, sh.height = int(x), int(y), int(w), int(h)


def place_deco(sh, kd=0.9):
    x0, y0, x1, y1 = sh.left, sh.top, sh.left + sh.width, sh.top + sh.height
    full_w = x0 <= 0.02 * IN and x1 >= W0 - 0.02 * IN
    full_h = y0 <= 0.02 * IN and y1 >= H0 - 0.02 * IN
    if full_w and full_h:
        cover_picture(sh, 0, 0, PW, PH); return
    w, h = sh.width * kd, sh.height * kd
    if full_w:
        nx, w = 0, PW
    elif x0 <= 0.02 * IN or x0 < 0:
        nx = x0 * kd
    else:
        nx = PW - (W0 - x0) * kd
    ny = PH - (H0 - y0) * kd if y1 >= H0 - 0.02 * IN else y0 * kd
    if full_w:
        cover_picture(sh, nx, ny, w, h)
    else:
        sh.left, sh.top, sh.width, sh.height = int(nx), int(ny), int(w), int(h)


def place_tag(shapes):
    tags = [s for s in shapes if is_tag(s)]
    if not tags:
        return
    bx = min(s.left for s in tags)
    right = max(s.left + s.width for s in tags)
    for s in tags:
        s.left = int(X1 - (right - s.left) * KH)
        s.top = int(s.top * KH)
        s.width, s.height = int(s.width * KH), int(s.height * KH)
        scale_attrs(s._element, KH)
    return tags


def footer(slide, pg):
    pg.left, pg.width = int(X1 - pg.width), int(pg.width)
    pg.top = FOOT_Y
    el = copy.deepcopy(pg._element)
    slide.shapes._spTree.insert_element_before(el, 'p:extLst')
    ft = slide.shapes[-1]
    ft.name = 'Footer (print)'
    ft.left, ft.width, ft.top, ft.height = X0, int(4.6 * IN), pg.top, pg.height
    p = ft.text_frame.paragraphs[0]
    p.runs[0].text = FOOTER
    for r in p.runs[1:]:
        r._r.getparent().remove(r._r)
    p._p.get_or_add_pPr().set('algn', 'l')
    p.runs[0].font.bold = False


def strip_transitions(sld):
    for el in list(sld):
        q = etree.QName(el)
        if q.localname in ('transition', 'timing') or (q.namespace == MC and b'transition' in etree.tostring(el)):
            sld.remove(el)


def is_deco(sh):
    if sh.shape_type != 13:
        return False
    x0, y0, x1, y1 = sh.left, sh.top, sh.left + sh.width, sh.top + sh.height
    edge = x0 <= 0.02 * IN or x1 >= W0 - 0.02 * IN or y0 <= 0.02 * IN or y1 >= H0 - 0.02 * IN
    return edge and sh.width * sh.height > 8 * IN * IN


# ---------------------------------------------------------------- pages
def content_page(i, slide):
    shapes = list(slide.shapes)
    pg = next(s for s in shapes if is_pgno(s))
    tags = place_tag(shapes) or []
    deco = [s for s in shapes if s not in tags and is_deco(s)]
    for d in deco:
        place_deco(d)
    rest = [s for s in shapes if s not in tags and s not in deco and s is not pg]
    by = {s.name: s for s in rest}
    y = MT + int(0.12 * IN)
    head = []
    kdot, kick, title = by.get('Shape 0'), by.get('Text 1'), by.get('Text 2')
    if kick is not None and kick.top < 0.6 * IN:
        kick.left, kick.top = X0 + int((kick.left - 0.6 * IN) * KH), y
        kick.width, kick.height = int(AW - (kick.left - X0)), int(kick.height * KH)
        scale_attrs(kick._element, KH)
        head.append(kick)
        if kdot is not None and kdot.height < 0.2 * IN:
            kdot.left, kdot.top = X0, y + int(0.07 * IN * KH)
            kdot.width, kdot.height = int(kdot.width * KH), int(kdot.height * KH)
            head.append(kdot)
        y += kick.height + int(0.04 * IN)
    if title is not None and title.top < 1.0 * IN:
        h, _, _ = measure(title._element.find(qn('p:txBody')), AW, KH)
        title.left, title.top, title.width, title.height = X0, y, AW, h
        scale_attrs(title._element, KH)
        title._element.find('.//' + qn('a:bodyPr')).set('wrap', 'square')
        head.append(title)
        y += h + int(0.06 * IN)
    sub = by.get('Text 6')
    if sub is not None and 1.2 * IN < sub.top < 1.6 * IN and sub.width > 10 * IN:
        h, _, _ = measure(sub._element.find(qn('p:txBody')), AW, KH)
        sub.left, sub.top, sub.width, sub.height = X0, y, AW, h
        scale_attrs(sub._element, KH)
        head.append(sub)
        y += h
    body = []
    for s_ in rest:
        if s_ in head:
            continue
        if min(s_.width, s_.height) < 0.02 * IN and max(s_.width, s_.height) > 4 * IN:
            s_._element.getparent().remove(s_._element)      # a connector line across a row of cards
            continue
        body.append(s_)
    top = y + int(0.28 * IN)
    root = root_tree(blocks(body))
    k, w, h, pl = fit(root, AW, BODY_BOTTOM - top)
    if i in DARK:
        top = max(top, top + (BODY_BOTTOM - top - h) / 2)
    apply(pl, X0, top)
    footer(slide, pg)
    return k


def cover_page(slide):
    by = {s.name: s for s in slide.shapes}
    photo, hgrad, vgrad, streak = by['Image 0'], by['Image 1'], by['Image 2'], by['Image 3']
    ph_h = int(PW / (photo.width / photo.height))
    cover_picture(photo, 0, 0, PW, ph_h, anchor=0.7)
    hgrad._element.getparent().remove(hgrad._element)
    vgrad.left, vgrad.width, vgrad.top, vgrad.height = 0, PW, ph_h - int(2.6 * IN), int(2.6 * IN) + 2
    top = copy.deepcopy(vgrad._element)
    vgrad._element.addnext(top)
    tshape = next(s for s in slide.shapes if s._element is top)
    tshape.name = 'Top shade (print)'
    tshape.top, tshape.height = 0, int(2.0 * IN)
    top.find('.//' + qn('a:xfrm')).set('flipV', '1')
    place_deco(streak)
    shapes = list(slide.shapes)
    place_tag(shapes)
    kc = 0.9                                      # logos + kicker keep their own arrangement
    for n in ('Image 4', 'Picture 27', 'Shape 0', 'Text 1'):
        sh = by[n]
        sh.left = int(X0 + (sh.left - 0.55 * IN) * kc)
        sh.top = int(MT + 0.25 * IN + (sh.top - 0.40 * IN) * kc)
        sh.width, sh.height = int(sh.width * kc), int(sh.height * kc)
        scale_attrs(sh._element, kc)
    by['Text 1'].width = int(X1 - by['Text 1'].left)
    text = [s for s in shapes if s.name in ('Text 4', 'Text 5', 'Text 6', 'Text 7', 'Text 8', 'Text 9') or
            s.name.startswith('Shape 1') or s.name in ('Image 6', 'Image 7', 'Image 8', 'Text 11', 'Text 13', 'Text 15')]
    text = [s for s in text if s.name not in ('Shape 0',)]
    root = tree(blocks(text))
    top = ph_h - int(0.9 * IN)
    k, w, h, pl = fit(root, AW, PH - MB - top)
    apply(pl, X0, top)


def main(src, out):
    prs = Presentation(src)
    prs.slide_width, prs.slide_height = PW, PH
    for i, slide in enumerate(prs.slides, 1):
        strip_transitions(slide._element)
        if i == 1:
            cover_page(slide)
            print(' 1 cover')
        else:
            k = content_page(i, slide)
            print(f'{i:2d} scale {k:.2f}')
    prs.core_properties.title = 'Hồ sơ năng lực ATLĐ Dako-Viện STP (bản in A4 đứng)'
    prs.save(out)
    print('saved', out)


if __name__ == '__main__':
    main(*sys.argv[1:3])
