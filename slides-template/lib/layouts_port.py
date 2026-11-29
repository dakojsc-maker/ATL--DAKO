"""
Port-training layouts — M08 "Hồ sơ Doanh nghiệp" family, logistics variant (first used for the DAKO port-safety
training catalogue, decks/dako-cang).

Look: deep navy stage with faint port photos, DAKO blue + boat gold, Be Vietnam Pro (ExtraBold titles, large body
text for projection), gold-framed real photos, gold pill labels and a website-style navigation bar (as in the
logistics reference video).

Interactive navigation (works in Slide Show):
  * every slide carries the nav bar (Về DAKO · Loại cảng · Chứng nhận · Liên hệ) — clickable;
  * the port catalogue slide (`catalog`) has one clickable photo card per port type → its section opener;
  * every port slide carries the port tabs (1–5, clickable) and a gold "◀ DANH MỤC LOẠI CẢNG" back button.
Links are queued with link(ctx, shapes, anchor) and resolved by the builder once all slides exist; a slide registers
an anchor with "id" in its content (e.g. "id": "port1").

Morph: the catalogue card photo of port k, the full-bleed photo of its opener and the thumbnail on its course tables
share the name !!port<k>, so the card zooms into the opener and shrinks back when returning.
Each layout: fn(prs, ctx, c) -> slide.
"""
import re

import pptkit as K
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Pt

SW, SH, ML = K.SW, K.SH, 0.6
C = dict(bg='04112A', navy='0A2347', panel='0D264A', panel2='112E58', line='2A4D80', blue='1F6FD8', blue2='5AA9FF',
         gold='F2B21B', gold2='FFD15C', white='FFFFFF', text='DCE6F5', muted='9FB3D1', red='F0564A', ink='061A3A')
FONTS = {
    'black': ('Be Vietnam Pro Black', 'keynote/BeVietnamPro-Black.ttf'),
    'xbold': ('Be Vietnam Pro ExtraBold', 'keynote/BeVietnamPro-ExtraBold.ttf'),
    'semi': ('Be Vietnam Pro SemiBold', 'keynote/BeVietnamPro-SemiBold.ttf'),
    'medium': ('Be Vietnam Pro Medium', 'keynote/BeVietnamPro-Medium.ttf'),
    'body': ('Be Vietnam Pro', 'keynote/BeVietnamPro-Regular.ttf'),
    'light': ('Be Vietnam Pro Light', 'keynote/BeVietnamPro-Light.ttf'),
    'exa': ('Lexend Exa', 'doanhnghiep/LexendExa-Bold.ttf'),
}
NAV = (('Về DAKO', 'about'), ('Loại cảng', 'catalog'), ('Chứng nhận', 'certs'), ('Liên hệ', 'contact'))
PORT_SHORT = ('Cảng biển', 'Thủy nội địa', 'Cảng cạn ICD', 'Chuyên dùng', 'Cảng cá')


def F(role):
    return FONTS[role][0]


def register():
    K.THEMES['port'] = dict(
        name='Port', key='port', bg_light=C['bg'], bg_dark=C['bg'], ink=C['white'], text=C['text'],
        muted=C['muted'], soft=C['panel'], card=C['panel'], card2=C['panel2'], accent=C['gold'], accent_ink=C['ink'],
        violet=C['blue2'], hot=C['red'], up=C['gold'], line=C['line'], chart=[C['gold'], C['blue2'], C['blue'], C['red']],
        blob_light=[(C['blue'], 20)], blob_dark=[(C['blue'], 20)], tint=C['bg'], grid_dark='1E3F6E', row_alt=C['panel2'])
    K.set_theme('port')
    for face, fname in FONTS.values():
        K.FONT_FILES[face] = fname
    K.BOLD_FACES.add('Lexend Exa')


# ------------------------------------------------------------------ basics
def _new(prs, ctx, c, bg='bg_main', tr=1.2):
    ctx['n'] += 1
    s = K.blank_slide(prs, True)
    if ctx['n'] > 1:
        K.morph(s, tr)
    K.picture(s, ctx['art'][c.get('bg', bg)], 0, 0, SW, SH, nm='!!bg')
    if c.get('id'):
        ctx['anchors'][c['id']] = s
    return s


def pic(ctx, key):
    for k in ('art', 'img'):
        if key in ctx[k]:
            return ctx[k][key]
    import content_io as CIO
    return CIO.photo_path(key)


def link(ctx, shapes, anchor):
    for sh in shapes if isinstance(shapes, (list, tuple)) else [shapes]:
        if sh is not None:
            ctx['links'].append((sh, anchor))


def runs(t, font='body', hi=None, hi_font=None):
    """'**word**' → gold run in a heavier face."""
    paras = []
    for para in t.split('\n'):
        rr = []
        for i, part in enumerate(re.split(r'\*\*', para)):
            if part:
                rr.append((part, {'color': hi or C['gold'], 'font': F(hi_font or font)}) if i % 2 else (part, {}))
        paras.append(rr or [''])
    return paras


def text(s, x, y, w, h, t, size, font='body', color=None, align='l', anchor='t', line_sp=1.12, nm=None,
         spacing=None, hi=None, hi_font=None, wrap=True, space_after=0):
    return K.text(s, x, y, w, h, runs(t, font, hi, hi_font), size=size, font=F(font), color=color or C['white'],
                  align=align, anchor=anchor, line_sp=line_sp, nm=nm, spacing=spacing, wrap=wrap,
                  space_after=space_after)


def fit(t, role, size, w, lo=12):
    lines = t.replace('**', '').split('\n')
    while size > lo and max(K.text_w(x, F(role), size) for x in lines) > w:
        size -= 1
    return size


def nlines(t, role, size, w):
    return sum(max(1, K.n_lines(p.replace('**', ''), F(role), size, w)) for p in t.split('\n'))


def pill(s, x, y, label, size=12, fill=None, color=None, line=None, h=0.4, font='semi', nm=None, pad=0.22, w=None):
    w = w or K.text_w(label, F(font), size) + 2 * pad + 0.04
    p = K.rect(s, x, y, w, h, fill=fill, radius=h / 2, line=line, lw=1.0, nm=nm)
    if fill is None:
        K.set_fill(p, None)
    K.shape_text(p, label, size=size, color=color or C['ink'], font=F(font), margin=(0.05, 0))
    return p, w


def photo(s, ctx, key, x, y, w, h, nm=None, focus=(0.5, 0.5), radius=0.12, frame=True, shadow=True):
    p = K.picture(s, pic(ctx, key), x, y, w, h, radius=radius, focus=tuple(focus), nm=nm)
    if frame:
        K.set_line(p, C['gold'], 1.75)
    if shadow:
        K.shadow(p, blur=0.35, dist=0.1, alpha=45, color='000000', angle=90)
        K._ensure_ln_before_effects(p)
    return p


def shade(s, x, y, w, h, stops, angle=0, nm=None, radius=None):
    """Gradient scrim; stops = [(pos 0-1, colour, opacity 0-100)], angle 0 = left→right, 90 = top→bottom."""
    r = K.rect(s, x, y, w, h, fill=C['bg'], radius=radius, nm=nm)
    K.grad_fill(r, [(p * 100, col, a) for p, col, a in stops], angle=angle)
    return r


def panel(s, x, y, w, h, alpha=72, fill=None, line=True, radius=0.16, nm=None):
    p = K.rect(s, x, y, w, h, fill=fill or C['panel'], radius=radius, alpha=alpha,
               line=C['line'] if line else None, lw=1.0, nm=nm)
    return p


def icon_ring(s, ic, cx, cy, d=0.62, color=None, fill=None):
    o = K.oval(s, cx - d / 2, cy - d / 2, d, fill=fill or C['navy'], line=color or C['gold'], lw=1.5)
    i = K.icon(s, ic, cx - d * 0.27, cy - d * 0.27, d * 0.54, color or C['gold'], stroke=2.0)
    return [o, i]


# ------------------------------------------------------------------ chrome: brand, nav bar, port tabs, back button
def brand(s, ctx):
    lg = K.picture(s, ctx['art']['logo_white'], ML, 0.24, 0.56, 0.56, fit='contain', nm='!!logo')
    t1 = K.text(s, ML + 0.68, 0.27, 2.6, 0.3, 'DAKO MARINE', size=12, font=F('exa'), bold=True, color=C['white'],
                spacing=2, nm='!!brand1', wrap=False)
    t2 = K.text(s, ML + 0.68, 0.53, 2.6, 0.24, 'ĐÀO TẠO AN TOÀN CẢNG', size=8.5, font=F('semi'), color=C['gold'],
                spacing=1.5, nm='!!brand2', wrap=False)
    return [lg, t1, t2]


def nav(s, ctx, active=None):
    out = []
    x = SW - ML
    items = []
    for label, anchor in reversed(NAV):
        w = K.text_w(label.upper(), F('semi'), 10.5) + 0.12 * len(label) / 6 + 0.3
        x -= w
        items.append((label, anchor, x, w))
    for i, (label, anchor, x0, w) in enumerate(reversed(items)):
        on = anchor == active
        t = K.text(s, x0, 0.3, w, 0.4, label.upper(), size=10.5, font=F('semi'),
                   color=C['gold'] if on else C['text'], align='c', anchor='m', spacing=1.2, nm=f'!!nav{i}',
                   wrap=False)
        link(ctx, t, anchor)
        out.append(t)
        if on:
            out.append(K.rect(s, x0 + 0.15, 0.72, w - 0.3, 0.035, fill=C['gold'], nm='!!nav_bar'))
    return out


def port_tabs(s, ctx, k):
    out = []
    w, g = 1.52, 0.08
    x0 = SW - ML - 5 * w - 4 * g
    for i, nm_ in enumerate(PORT_SHORT):
        on = i + 1 == k
        p = K.rect(s, x0 + i * (w + g), 0.3, w, 0.42, fill=C['gold'] if on else C['navy'], radius=0.21,
                   line=C['gold'] if on else C['line'], lw=1.0, nm=f'!!tab{i + 1}', alpha=None if on else 70)
        K.shape_text(p, [[(f'{i + 1}  ', {'font': F('xbold'), 'color': C['ink'] if on else C['gold']}),
                          (nm_, {'color': C['ink'] if on else C['text']})]], size=10.5, font=F('semi'),
                     margin=(0.04, 0))
        link(ctx, p, f'port{i + 1}')
        out.append(p)
    return out


def back(s, ctx, label='DANH MỤC LOẠI CẢNG'):
    p, w = pill(s, ML, SH - 0.66, '‹  ' + label, size=11.5, fill=C['gold'], color=C['ink'], h=0.42, font='xbold',
                nm='!!back')
    link(ctx, p, 'catalog')
    return p


def pageno(s, ctx):
    return K.text(s, SW - ML - 0.8, SH - 0.5, 0.8, 0.3, f'{ctx["n"]:02d}', size=10, font=F('semi'),
                  color=C['muted'], align='r')


def heading(s, kicker, title, x=ML, y=1.05, w=9.0, size=32, lead=None, lead_w=None, lead_size=17, align='l',
            max_lines=2):
    out = []
    if kicker:
        out.append(text(s, x, y, w, 0.32, kicker.upper(), 12, 'semi', C['gold'], align=align, spacing=2.2,
                        nm='!!kicker', wrap=False))
        y += 0.42
    t = title
    while size > 22 and nlines(t, 'xbold', size, w) > max_lines:
        size -= 1
    n = nlines(t, 'xbold', size, w)
    th = n * size / 72 * 1.13 + 0.08
    out.append(text(s, x, y, w, th, t, size, 'xbold', align=align, line_sp=1.0, nm='!!title'))
    y += th + 0.08
    if lead:
        lw = lead_w or w
        ln = nlines(lead, 'body', lead_size, lw)
        lh = ln * lead_size / 72 * 1.3 + 0.06
        out.append(text(s, x, y, lw, lh, lead, lead_size, 'body', C['text'], align=align, line_sp=1.15, nm='!!lead',
                        hi_font='semi'))
        y += lh + 0.08
    return out, y


def chrome(s, ctx, c, active=None, port=None):
    out = brand(s, ctx)
    if port:
        out += port_tabs(s, ctx, port)
        out.append(back(s, ctx))
    else:
        out += nav(s, ctx, active)
    out.append(pageno(s, ctx))
    return out


def _notes(s, c):
    if c.get('notes'):
        K.notes(s, c['notes'])


# ================================================================== 1. cover
def cover(prs, ctx, c):
    s = _new(prs, ctx, c, bg='bg_plain')
    hero = K.picture(s, pic(ctx, c['photo']), 0, 0, SW, SH, focus=tuple(c.get('focus', (0.5, 0.5))), nm='!!hero')
    sh = shade(s, 0, 0, SW, SH, [(0, C['bg'], 96), (0.4, C['bg'], 86), (0.6, C['bg'], 40), (1, C['bg'], 8)],
               angle=0, nm='!!shade')
    # diagonal gold edge (logistics reference: photo split by a slanted band)
    band = K.freeform(s, [(9.55, 0), (9.82, 0), (8.62, SH), (8.35, SH)], fill=C['gold'], alpha=18, nm='!!diag')
    edge = K.line(s, 9.82, 0, 8.62, SH, C['gold'], 2.0, nm='!!diag_line')
    lg = K.picture(s, ctx['art']['logo_white'], ML, 0.55, 1.05, 1.05, fit='contain', nm='!!logo')
    co = text(s, ML + 1.25, 0.7, 6.0, 0.36, 'CÔNG TY CỔ PHẦN KỸ THUẬT HÀNG HẢI DAKO', 14, 'semi', C['white'],
              spacing=1.0, nm='!!brand1', wrap=False)
    co2 = text(s, ML + 1.25, 1.08, 6.0, 0.3, 'DAKO MARINE TECHNOLOGY JSC', 11, 'semi', C['gold'], spacing=3,
               nm='!!brand2', wrap=False)
    kk = text(s, ML, 2.2, 6.6, 0.34, c.get('kicker', '').upper(), 13, 'semi', C['gold'], spacing=2.5, nm='!!kicker')
    size = fit(c['title'], 'xbold', 44, 6.7, 30)
    n = c['title'].count('\n') + 1
    tt = text(s, ML, 2.62, 7.0, n * size / 72 * 1.12 + 0.1, c['title'], size, 'xbold', line_sp=1.0, nm='!!title')
    y = 2.62 + n * size / 72 * 1.12 + 0.25
    sub = text(s, ML, y, 6.2, 0.9, c.get('sub', ''), 18, 'body', C['text'], line_sp=1.18, nm='!!lead',
               hi_font='semi')
    chips, x = [], ML
    for lab in c.get('chips', []):
        p, w = pill(s, x, SH - 1.45, lab, size=12, fill=C['bg'], color=C['white'], line=C['gold'], h=0.44)
        chips.append(p)
        x += w + 0.14
    foot = text(s, ML, SH - 0.78, 9.0, 0.36, c.get('footer', ''), 13, 'medium', C['text'], nm='!!footer',
                hi_font='semi')
    K.anim(s, hero, 'fade', 0.0, 1.2)
    K.anims(s, [band, edge], 'wipe_d', 0.3, 0.0, 0.8)
    K.anims(s, [lg, co, co2], 'fade', 0.5, 0.12, 0.6)
    K.anim(s, kk, 'fade', 0.8, 0.5)
    K.anim(s, tt, 'rise', 1.0, 0.8)
    K.anim(s, sub, 'fade', 1.5, 0.6)
    K.anims(s, chips, 'zoom', 1.8, 0.12, 0.4)
    K.anim(s, foot, 'fade', 2.3, 0.5)
    _notes(s, c)
    return s


# ================================================================== 2. about DAKO
def about(prs, ctx, c):
    s = _new(prs, ctx, c)
    ch = chrome(s, ctx, c, active='about')
    hd, y = heading(s, c.get('kicker', ''), c['title'], w=7.0, size=32, lead=c.get('lead'), lead_size=16.5)
    rows = []
    y = max(y + 0.05, 3.05)
    for ic, t1, t2 in c.get('items', []):
        rr = icon_ring(s, ic, ML + 0.32, y + 0.32, 0.6)
        a = text(s, ML + 0.8, y, 6.3, 0.36, t1, 17, 'semi')
        b = text(s, ML + 0.8, y + 0.36, 6.3, 0.34, t2, 14, 'body', C['muted'])
        rows.append(rr + [a, b])
        y += 0.84
    ph = c.get('photos', [])
    tiles = []
    if ph:
        tiles.append(photo(s, ctx, ph[0], 7.95, 1.05, 4.78, 2.75, nm='!!ph_a'))
        if len(ph) > 1:
            tiles.append(photo(s, ctx, ph[1], 7.95, 3.98, 2.3, 1.75, nm='!!ph_b'))
        if len(ph) > 2:
            tiles.append(photo(s, ctx, ph[2], 10.43, 3.98, 2.3, 1.75, nm='!!ph_c'))
    stats = []
    sx, sw = 7.95, 4.78 / max(1, len(c.get('stats', [])))
    for i, (v, lab) in enumerate(c.get('stats', [])):
        x = sx + i * sw
        a = text(s, x, 5.92, sw, 0.62, v, 30, 'black', C['gold'], align='c')
        b = text(s, x, 6.5, sw, 0.5, lab, 11.5, 'medium', C['text'], align='c', line_sp=1.0)
        stats.append([a, b])
    K.anims(s, hd, 'fade', 0.1, 0.12, 0.5)
    K.anims(s, rows, 'fly_l', 0.5, 0.12, 0.45)
    K.anims(s, tiles, 'zoom', 0.3, 0.15, 0.55)
    K.anims(s, stats, 'rise', 1.0, 0.12, 0.45)
    _notes(s, c)
    return s


# ================================================================== 3. legal documents of the company
def legal(prs, ctx, c):
    s = _new(prs, ctx, c)
    ch = chrome(s, ctx, c, active='about')
    hd, y = heading(s, c.get('kicker', ''), c['title'], w=6.4, size=30, lead=c.get('lead'), lead_size=16)
    docs = []
    pos = [(6.95, 1.05, 2.9, 4.35, -4), (8.95, 1.45, 2.65, 3.97, 3), (10.55, 1.2, 2.25, 3.37, 6)]
    for (x, yy, w, h, rot), key in zip(pos, c.get('docs', [])):
        p = K.picture(s, pic(ctx, key), x, yy, w, h, nm=f'!!doc_{key}')
        K.set_line(p, C['gold'], 2.0)
        K.shadow(p, blur=0.4, dist=0.12, alpha=55, color='000000', angle=90)
        K._ensure_ln_before_effects(p)
        p.rotation = rot
        docs.append(p)
    cap = text(s, 6.95, 5.75, 5.8, 0.6, c.get('caption', ''), 12.5, 'body', C['muted'], align='c', line_sp=1.1)
    rows = []
    y = max(y + 0.05, 2.55)
    for lab, val in c.get('facts', []):
        a = text(s, ML, y, 2.1, 0.4, lab, 13, 'medium', C['muted'])
        nl = nlines(val, 'semi', 14.5, 4.05)
        b = text(s, ML + 2.15, y - 0.02, 4.1, nl * 0.28 + 0.1, val, 14.5, 'semi', C['white'], line_sp=1.03)
        hh = max(0.4, nl * 0.28 + 0.06)
        ln = K.line(s, ML, y + hh, ML + 6.25, y + hh, C['line'], 0.75)
        rows.append([a, b, ln])
        y += hh + 0.1
    K.anims(s, hd, 'fade', 0.1, 0.12, 0.5)
    K.anims(s, docs, 'fly_r', 0.3, 0.2, 0.6)
    K.anims(s, rows, 'fade', 0.6, 0.08, 0.4)
    K.anim(s, cap, 'fade', 1.2, 0.5)
    _notes(s, c)
    return s


# ================================================================== 4. three values of the catalogue
def values(prs, ctx, c):
    s = _new(prs, ctx, c)
    ch = chrome(s, ctx, c, active=c.get('active'))
    hd, y = heading(s, c.get('kicker', ''), c['title'], w=11.5, size=30, lead=c.get('lead'), lead_size=16.5,
                    max_lines=1)
    items = c['items']
    n = len(items)
    g = 0.28
    w = (SW - 2 * ML - g * (n - 1)) / n
    top = max(y + 0.1, 2.35)
    cards = []
    for i, it in enumerate(items):
        x = ML + i * (w + g)
        pn = panel(s, x, top, w, SH - 0.85 - top, alpha=70)
        ph = photo(s, ctx, it['photo'], x + 0.16, top + 0.16, w - 0.32, 1.55, nm=f'!!val{i}',
                   focus=it.get('focus', (0.5, 0.5)))
        num = text(s, x + 0.25, top + 1.85, 1.0, 0.6, f'0{i + 1}', 30, 'black', C['gold'])
        t1 = text(s, x + 1.05, top + 1.85, w - 1.25, 0.66, it['title'], 17, 'xbold', anchor='m', line_sp=1.0)
        body = text(s, x + 0.25, top + 2.62, w - 0.45, SH - 0.95 - top - 2.62, it['text'], 14.5, 'body', C['text'],
                    line_sp=1.18, hi_font='semi')
        cards.append([pn, ph, num, t1, body])
    K.anims(s, hd, 'fade', 0.1, 0.12, 0.5)
    K.anims(s, cards, 'rise', 0.4, 0.18, 0.55)
    _notes(s, c)
    return s


# ================================================================== 5. risk mosaic (create the need)
def risks(prs, ctx, c):
    s = _new(prs, ctx, c)
    ch = chrome(s, ctx, c, active=c.get('active'))
    hd, y = heading(s, c.get('kicker', ''), c['title'], w=11.5, size=30, lead=c.get('lead'), lead_size=16,
                    max_lines=1)
    items = c['items']
    cols = 3
    g = 0.2
    top = max(y + 0.05, 2.2)
    bot = SH - 1.45
    rows_n = (len(items) + cols - 1) // cols
    w = (SW - 2 * ML - g * (cols - 1)) / cols
    h = (bot - top - g * (rows_n - 1)) / rows_n
    tiles = []
    for i, it in enumerate(items):
        x, yy = ML + (i % cols) * (w + g), top + (i // cols) * (h + g)
        p = photo(s, ctx, it['photo'], x, yy, w, h, focus=it.get('focus', (0.5, 0.5)), shadow=False)
        sh_ = shade(s, x, yy + h * 0.38, w, h * 0.62, [(0, C['bg'], 0), (1, C['bg'], 92)], angle=90, radius=0.12)
        rr = icon_ring(s, it['icon'], x + 0.42, yy + h - 0.42, 0.5)
        t = text(s, x + 0.8, yy + h - 0.72, w - 0.95, 0.6, it['title'], 15.5, 'xbold', anchor='m', line_sp=1.0)
        tiles.append([p, sh_] + rr + [t])
    bar = panel(s, ML, SH - 1.22, SW - 2 * ML - 1.0, 0.62, alpha=85, fill=C['navy'])
    K.set_line(bar, C['gold'], 1.25)
    bi = K.icon(s, 'scale', ML + 0.2, SH - 1.09, 0.36, C['gold'])
    bt = text(s, ML + 0.7, SH - 1.22, SW - 2 * ML - 1.9, 0.62, c.get('law', ''), 14.5, 'body', C['white'],
              anchor='m', hi_font='semi')
    K.anims(s, hd, 'fade', 0.1, 0.12, 0.5)
    K.anims(s, tiles, 'zoom', 0.35, 0.12, 0.45)
    K.anims(s, [bar, bi, bt], 'fade', 1.2, 0.05, 0.5)
    _notes(s, c)
    return s


# ================================================================== 6. legal framework tiles
def framework(prs, ctx, c):
    s = _new(prs, ctx, c)
    ch = chrome(s, ctx, c, active=c.get('active'))
    hd, y = heading(s, c.get('kicker', ''), c['title'], w=11.5, size=30, lead=c.get('lead'), lead_size=16,
                    max_lines=1)
    items = c['items']
    cols = 3
    g = 0.22
    top = max(y + 0.05, 2.15)
    bot = SH - 1.35
    rn = (len(items) + cols - 1) // cols
    w = (SW - 2 * ML - g * (cols - 1)) / cols
    h = (bot - top - g * (rn - 1)) / rn
    tiles = []
    for i, it in enumerate(items):
        x, yy = ML + (i % cols) * (w + g), top + (i // cols) * (h + g)
        pn = panel(s, x, yy, w, h, alpha=72)
        rr = icon_ring(s, it['icon'], x + 0.48, yy + 0.5, 0.62)
        t = text(s, x + 0.95, yy + 0.2, w - 1.1, 0.62, it['title'], 17, 'xbold', anchor='m', line_sp=1.0)
        b = text(s, x + 0.3, yy + 0.98, w - 0.5, h - 1.05, it['text'], 13.5, 'body', C['text'], line_sp=1.15,
                 hi_font='semi')
        tiles.append([pn] + rr + [t, b])
    leg = []
    x = ML
    for sym, lab in c.get('legend', []):
        a = K.text(s, x, SH - 1.12, 0.4, 0.42, sym, size=18, font='Segoe UI Symbol', color=C['gold'], anchor='m')
        w_ = K.text_w(lab, F('body'), 13.5) + 0.2
        b = text(s, x + 0.38, SH - 1.12, w_, 0.42, lab, 13.5, 'body', C['text'], anchor='m', wrap=False)
        leg.append([a, b])
        x += 0.38 + w_ + 0.35
    K.anims(s, hd, 'fade', 0.1, 0.12, 0.5)
    K.anims(s, tiles, 'rise', 0.4, 0.1, 0.45)
    K.anims(s, leg, 'fade', 1.1, 0.1, 0.4)
    _notes(s, c)
    return s


# ================================================================== 7. port catalogue (clickable hub)
def catalog(prs, ctx, c):
    s = _new(prs, ctx, c)
    ch = chrome(s, ctx, c, active='catalog')
    hd, y = heading(s, c.get('kicker', ''), c['title'], x=ML, w=SW - 2 * ML, size=32, lead=c.get('lead'),
                    lead_size=16.5, align='c', max_lines=1)
    ports = c['ports']
    n = len(ports)
    g = 0.2
    w = (SW - 2 * ML - g * (n - 1)) / n
    top = max(y + 0.1, 2.3)
    bot = SH - 0.92
    ph_h = 2.05
    cards = []
    for i, p in enumerate(ports):
        k = i + 1
        x = ML + i * (w + g)
        pn = panel(s, x, top, w, bot - top, alpha=78)
        im = photo(s, ctx, p['photo'], x + 0.1, top + 0.1, w - 0.2, ph_h, nm=f'!!port{k}',
                   focus=p.get('focus', (0.5, 0.5)), shadow=False)
        sh_ = shade(s, x + 0.1, top + 0.1 + ph_h * 0.45, w - 0.2, ph_h * 0.55, [(0, C['bg'], 0), (1, C['bg'], 85)],
                    angle=90, radius=0.12)
        num = text(s, x + 0.25, top + ph_h - 0.62, 1.2, 0.7, f'0{k}', 34, 'black', C['gold'], anchor='b')
        nt = p['name'].upper()
        nl = nlines(nt, 'xbold', 15.5, w - 0.4)
        ny = top + ph_h + 0.24
        nm_ = text(s, x + 0.2, ny, w - 0.4, nl * 0.27 + 0.05, nt, 15.5, 'xbold', line_sp=0.98, nm=f'!!pname{k}')
        ds = text(s, x + 0.2, ny + nl * 0.27 + 0.1, w - 0.4, 0.8, p['desc'], 12.5, 'body', C['text'], line_sp=1.1)
        go = text(s, x + 0.2, bot - 0.44, w - 0.4, 0.36, 'Xem khóa học  ›', 13, 'semi', C['gold'])
        grp = [pn, im, sh_, num, nm_, ds, go]
        link(ctx, grp, f'port{k}')
        cards.append(grp)
    hint = text(s, ML, SH - 0.64, SW - 2 * ML, 0.36, c.get('hint', ''), 12.5, 'medium', C['muted'], align='c')
    K.anims(s, hd, 'fade', 0.1, 0.12, 0.5)
    K.anims(s, cards, 'rise', 0.35, 0.15, 0.5)
    K.anim(s, hint, 'fade', 1.4, 0.5)
    _notes(s, c)
    return s


# ================================================================== 8. port opener (full-bleed photo)
def port(prs, ctx, c):
    k = c['k']
    s = _new(prs, ctx, c, bg='bg_plain')
    hero = K.picture(s, pic(ctx, c['photo']), 0, 0, SW, SH, focus=tuple(c.get('focus', (0.5, 0.5))), nm=f'!!port{k}')
    sh_ = shade(s, 0, 0, SW, SH, [(0, C['bg'], 94), (0.45, C['bg'], 80), (0.62, C['bg'], 35), (1, C['bg'], 18)],
                angle=0, nm='!!shade')
    sh2 = shade(s, 0, 0, SW, 1.1, [(0, C['bg'], 85), (1, C['bg'], 0)], angle=90, nm='!!shade_top')
    ch = chrome(s, ctx, c, port=k)
    num = text(s, ML, 1.05, 2.4, 1.3, f'0{k}', 80, 'black', C['gold'], line_sp=0.9, nm='!!bignum')
    kk = text(s, ML + 2.05, 1.32, 5.0, 0.32, c.get('kicker', '').upper(), 12, 'semi', C['gold'], spacing=2.2,
              nm='!!kicker')
    tt = text(s, ML + 2.05, 1.66, 5.6, 0.7, c['name'].upper(), fit(c['name'].upper(), 'xbold', 38, 5.6, 26), 'xbold',
              nm='!!title', wrap=False)
    dz = text(s, ML, 2.6, 6.6, 1.2, c.get('desc', ''), 16, 'body', C['text'], line_sp=1.18, hi_font='semi',
              nm='!!lead')
    chips_l = text(s, ML, 3.85, 6.0, 0.32, c.get('types_label', 'PHÂN LOẠI THEO HOẠT ĐỘNG'), 11.5, 'semi', C['gold'],
                   spacing=1.5)
    chips, x, yy = [], ML, 4.24
    for code, lab in c.get('types', []):
        p, w = pill(s, x, yy, f'{code}  {lab}', size=12, fill=C['navy'], color=C['white'], line=C['gold'], h=0.42)
        if x + w > ML + 6.7:
            x, yy = ML, yy + 0.52
            p.left, p.top = K.E(x), K.E(yy)
        chips.append(p)
        x += w + 0.12
    pos_y = yy + 0.72
    pl = text(s, ML, pos_y, 6.0, 0.32, 'VỊ TRÍ CẦN ĐÀO TẠO', 11.5, 'semi', C['gold'], spacing=1.5)
    pt = text(s, ML, pos_y + 0.36, 6.7, SH - 0.8 - pos_y - 0.4, c.get('positions', ''), 14.5, 'body', C['white'],
              line_sp=1.18)
    # hazard card (right)
    hz = c.get('hazards', [])
    hx, hw = 8.45, SW - ML - 8.45
    hh = 0.62 + 0.56 * len(hz)
    hy = max(1.2, (SH - hh) / 2 + 0.1)
    hp = panel(s, hx, hy, hw, hh, alpha=80, fill=C['bg'])
    K.set_line(hp, C['gold'], 1.25)
    ht = text(s, hx + 0.3, hy + 0.16, hw - 0.5, 0.36, 'RỦI RO ĐẶC THÙ', 12, 'semi', C['gold'], spacing=2)
    hr = []
    for i, (ic, t) in enumerate(hz):
        y2 = hy + 0.62 + i * 0.56
        hr.append([K.icon(s, ic, hx + 0.3, y2 + 0.06, 0.34, C['gold']),
                   text(s, hx + 0.78, y2, hw - 1.0, 0.46, t, 14, 'medium', C['white'], anchor='m')])
    K.anim(s, num, 'fade', 0.2, 0.6)
    K.anims(s, [kk, tt], 'fly_l', 0.3, 0.1, 0.5)
    K.anim(s, dz, 'fade', 0.6, 0.5)
    K.anims(s, [chips_l] + chips, 'zoom', 0.8, 0.07, 0.35)
    K.anims(s, [pl, pt], 'fade', 1.2, 0.1, 0.5)
    K.anims(s, [hp, ht], 'fade', 0.9, 0.0, 0.5)
    K.anims(s, hr, 'fly_r', 1.0, 0.1, 0.4)
    _notes(s, c)
    return s


# ================================================================== 9. course table (native, editable)
def _cell(cell, paras, fill, anchor='m', align='l'):
    if fill:
        cell.fill.solid()
        cell.fill.fore_color.rgb = K.rgb(fill)
    else:
        cell.fill.background()
    cell.margin_left = cell.margin_right = K.E(0.1)
    cell.margin_top = cell.margin_bottom = K.E(0.04)
    cell.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE}[anchor]
    tf = cell.text_frame
    tf.word_wrap = True
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER}[align]
        p.line_spacing = 1.0
        if i:
            p.space_before = Pt(2)
        for t, o in para:
            K._apply_run(p.add_run(), t, font=o.get('font', F('body')), size=o.get('size', 13),
                         color=o.get('color', C['white']), bold=o.get('bold', False))


def _borders(cell, color, bottom_only=True):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ('a:lnL', 'a:lnR', 'a:lnT', 'a:lnB'):
        ln = K.etree.SubElement(tcPr, K.qn(tag))
        if bottom_only and tag != 'a:lnB':
            ln.set('w', '0')
            K.etree.SubElement(ln, K.qn('a:noFill'))
        else:
            ln.set('w', str(int(0.75 * 12700)))
            sf = K.etree.SubElement(ln, K.qn('a:solidFill'))
            K.etree.SubElement(sf, K.qn('a:srgbClr')).set('val', color)
    for ftag in ('a:solidFill', 'a:noFill'):
        f = tcPr.find(K.qn(ftag))
        if f is not None and f.getparent() is tcPr:
            tcPr.remove(f)
            tcPr.append(f)


def _sym(t, size):
    """★ / ◆ markers in gold inside a cell string."""
    out = []
    for part in re.split(r'([★◆])', t):
        if part in ('★', '◆'):
            out.append((part, {'color': C['gold'], 'font': 'Segoe UI Symbol', 'size': size}))
        elif part:
            out.append((part, {'size': size}))
    return out


def _ct_heights(rows, col_w, name_size, sub_size, size, start=1):
    lh = 1.3                                            # line height factor of Be Vietnam Pro in Office/LibreOffice
    hs = [0.44]
    for r, row in enumerate(rows, start=start):
        name = f'{r:02d}  ' + row[0]
        h1 = 0.1 + K.n_lines(name, F('semi'), name_size, col_w[0] - 0.24) * name_size / 72 * lh
        if row[1]:
            h1 += K.n_lines(row[1], F('body'), sub_size, col_w[0] - 0.24) * sub_size / 72 * lh + 0.03
        hs_ = [K.n_lines(t.replace('★', 'W').replace('◆', 'W'), F('semi'), size, w - 0.24) * size / 72 * lh + 0.1
               for t, w in zip(row[2:], col_w[1:])]
        hs.append(max(0.46, h1, *hs_))
    return hs


def course_table(s, x, y, rows, col_w, header=('Khóa huấn luyện · Đối tượng', 'Thời lượng', 'Giấy tờ được cấp',
                                              'Căn cứ pháp lý'), name_size=14.5, sub_size=12, size=13, max_h=None,
                 kinds=('dur', 'cert', 'law'), start=1):
    """rows: [name, sub-line, col1, col2, col3]; kinds style columns 1–3: 'dur' (gold, centred), 'cert' (★ ◆ in gold),
    'law' (small, centred), 'who' (left-aligned text). Rows are numbered from start. Fonts shrink until the table
    fits max_h. Returns (graphicFrame, bottom y)."""
    k = 1.0
    while True:
        ns, ss, cs = name_size * k, sub_size * k, size * k
        heights = _ct_heights(rows, col_w, ns, ss, cs, start)
        if max_h is None or sum(heights) <= max_h or k < 0.76:
            break
        k -= 0.03
    nr, nc = len(rows) + 1, 4
    gf = s.shapes.add_table(nr, nc, K.E(x), K.E(y), K.E(sum(col_w)), K.E(sum(heights)))
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    tblPr.set('firstRow', '0')
    tblPr.set('bandRow', '0')
    sid = tblPr.find(K.qn('a:tableStyleId'))
    if sid is not None:
        sid.text = '{2D5ABB26-0587-4C30-8999-92F81FD0307C}'
    for i, cw in enumerate(col_w):
        tbl.columns[i].width = K.E(cw)
    for r, h in enumerate(heights):
        tbl.rows[r].height = K.E(h)
    for cidx, t in enumerate(header):
        cell = tbl.cell(0, cidx)
        _cell(cell, [[(t.upper(), {'font': F('xbold'), 'size': 11.5, 'color': C['ink']})]], C['gold'],
              align='l' if cidx == 0 or kinds[cidx - 1] == 'who' else 'c')
        _borders(cell, C['gold'])
    for i, row in enumerate(rows):
        r, num = i + 1, i + start
        fill = C['panel'] if r % 2 else C['panel2']
        name, aud = row[:2]
        paras = [[(f'{num:02d}  ', {'font': F('xbold'), 'size': ns, 'color': C['gold']}),
                  (name, {'font': F('semi'), 'size': ns})]]
        if aud:
            paras.append([(aud, {'size': ss, 'color': C['muted']})])
        _cell(tbl.cell(r, 0), paras, fill)
        for cidx, (kind, val) in enumerate(zip(kinds, row[2:]), start=1):
            if kind == 'dur':
                _cell(tbl.cell(r, cidx), [[(val, {'font': F('semi'), 'size': cs, 'color': C['gold2']})]], fill,
                      align='c')
            elif kind == 'cert':
                _cell(tbl.cell(r, cidx), [_sym(val, cs)], fill, align='c')
            elif kind == 'who':
                _cell(tbl.cell(r, cidx), [[(val, {'size': cs, 'color': C['text']})]], fill)
            else:
                _cell(tbl.cell(r, cidx), [[(val, {'size': cs - 0.5, 'color': C['text']})]], fill, align='c')
        for cidx in range(nc):
            _borders(tbl.cell(r, cidx), C['line'])
    gf.name = '!!table'
    return gf, y + sum(heights)


def courses(prs, ctx, c):
    k = c['k']
    s = _new(prs, ctx, c, bg='bg_plain')
    ch = chrome(s, ctx, c, port=k)
    thumb = photo(s, ctx, c['photo'], SW - ML - 2.6, 0.98, 2.6, 0.98, nm=f'!!port{k}',
                  focus=tuple(c.get('focus', (0.5, 0.5))), shadow=False, radius=0.1)
    hd, y = heading(s, c.get('kicker', ''), c['title'], y=0.95, w=9.6, size=27, max_lines=1)
    col_w = c.get('col_w', [5.0, 1.38, 3.05, 2.7])
    ty = max(y + 0.02, 2.05)
    gf, bot = course_table(s, ML, ty, c['rows'], col_w, name_size=c.get('name_size', 14.5),
                           sub_size=c.get('sub_size', 12), size=c.get('size', 13), max_h=SH - 0.82 - ty)
    leg = K.text(s, ML + 3.15, SH - 0.64, SW - 2 * ML - 4.0, 0.4, [_sym(c.get('legend', ''), 11.5)], size=11.5,
                 font=F('body'), color=C['muted'], anchor='m')
    K.anim(s, thumb, 'fade', 0.0, 0.4)
    K.anims(s, hd, 'fade', 0.1, 0.1, 0.45)
    K.anim(s, gf, 'fade', 0.4, 0.7)
    K.anim(s, leg, 'fade', 1.0, 0.4)
    _notes(s, c)
    return s


def equipment(prs, ctx, c):
    """Operator-certificate courses for port equipment: rows [course, customers, trainees, duration, certificate],
    numbered from "start" so a long list can run over several slides; photo thumbnail top-right."""
    s = _new(prs, ctx, c, bg='bg_plain')
    ch = chrome(s, ctx, c, active=c.get('active', 'certs'))
    thumb = photo(s, ctx, c['photo'], SW - ML - 2.6, 0.98, 2.6, 1.25, nm='!!equip_photo',
                  focus=tuple(c.get('focus', (0.5, 0.5))), shadow=False, radius=0.1)
    hd, y = heading(s, c.get('kicker', ''), c['title'], y=0.95, w=9.2, size=27, lead=c.get('lead'), lead_size=14,
                    lead_w=9.2, max_lines=1)
    col_w = c.get('col_w', [3.5, 3.25, 1.95, 3.43])
    ty = max(y + 0.04, 2.35)
    gf, bot = course_table(s, ML, ty, c['rows'], col_w,
                           header=('Thiết bị · khách hàng', 'Đối tượng học', 'Thời lượng', 'Chứng chỉ'),
                           name_size=c.get('name_size', 15), sub_size=c.get('sub_size', 12),
                           size=c.get('size', 13), max_h=SH - 0.82 - ty, kinds=('who', 'dur', 'cert'),
                           start=c.get('start', 1))
    leg = K.text(s, ML, SH - 0.64, SW - 2 * ML - 0.9, 0.4, [_sym(c.get('legend', ''), 11.5)], size=11.5,
                 font=F('body'), color=C['muted'], anchor='m')
    K.anim(s, thumb, 'fade', 0.0, 0.4)
    K.anims(s, hd, 'fade', 0.1, 0.1, 0.45)
    K.anim(s, gf, 'fade', 0.4, 0.7)
    K.anim(s, leg, 'fade', 1.0, 0.4)
    _notes(s, c)
    return s


# ================================================================== 10. training matrix (position × course)
def matrix(prs, ctx, c):
    s = _new(prs, ctx, c, bg='bg_plain')
    ch = chrome(s, ctx, c, active=c.get('active', 'catalog'))
    hd, y = heading(s, c.get('kicker', ''), c['title'], w=11.8, size=28, lead=c.get('lead'), lead_size=15,
                    max_lines=1)
    cols = c['cols']
    rows = c['rows']
    nr, nc = len(rows) + 1, len(cols) + 1
    top = max(y + 0.02, 2.2)
    first = 3.15
    cw = (SW - 2 * ML - first) / len(cols)
    rh = min(0.52, (SH - 1.0 - top - 0.95) / len(rows))
    gf = s.shapes.add_table(nr, nc, K.E(ML), K.E(top), K.E(SW - 2 * ML), K.E(0.95 + rh * len(rows)))
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    tblPr.set('firstRow', '0')
    tblPr.set('bandRow', '0')
    sid = tblPr.find(K.qn('a:tableStyleId'))
    if sid is not None:
        sid.text = '{2D5ABB26-0587-4C30-8999-92F81FD0307C}'
    tbl.columns[0].width = K.E(first)
    for i in range(1, nc):
        tbl.columns[i].width = K.E(cw)
    tbl.rows[0].height = K.E(0.95)
    for r in range(1, nr):
        tbl.rows[r].height = K.E(rh)
    _cell(tbl.cell(0, 0), [[('VỊ TRÍ  \\  KHÓA HỌC', {'font': F('xbold'), 'size': 11.5, 'color': C['ink']})]],
          C['gold'])
    _borders(tbl.cell(0, 0), C['gold'])
    for j, t in enumerate(cols, start=1):
        _cell(tbl.cell(0, j), [[(ln_, {'font': F('semi'), 'size': 11, 'color': C['ink']})] for ln_ in t.split('\n')],
              C['gold'], align='c')
        _borders(tbl.cell(0, j), C['gold'])
    for r, (pos, marks) in enumerate(rows, start=1):
        fill = C['panel'] if r % 2 else C['panel2']
        _cell(tbl.cell(r, 0), [[(pos, {'font': F('semi'), 'size': 13.5})]], fill)
        _borders(tbl.cell(r, 0), C['line'])
        for j in range(1, nc):
            m = marks[j - 1] if j - 1 < len(marks) else ''
            sym = {'x': '●', 'o': '○'}.get(m, '')
            _cell(tbl.cell(r, j), [[(sym, {'size': 16, 'font': 'Segoe UI Symbol',
                                           'color': C['gold'] if m == 'x' else C['blue2']})]], fill, align='c')
            _borders(tbl.cell(r, j), C['line'])
    gf.name = '!!table'
    leg = text(s, ML, SH - 0.62, SW - 2 * ML - 0.9, 0.36, c.get('legend', ''), 12, 'body', C['muted'], anchor='m',
               hi_font='semi')
    K.anims(s, hd, 'fade', 0.1, 0.1, 0.45)
    K.anim(s, gf, 'fade', 0.4, 0.7)
    K.anim(s, leg, 'fade', 1.0, 0.4)
    _notes(s, c)
    return s


# ================================================================== 11. certificates issued + validity
def certs(prs, ctx, c):
    """Table of documents issued + real samples on the right: "images" = [[key, label], ...] stacked (or "image")."""
    s = _new(prs, ctx, c, bg='bg_plain')
    ch = chrome(s, ctx, c, active='certs')
    lw = 8.2
    hd, y = heading(s, c.get('kicker', ''), c['title'], w=lw, size=27, lead=c.get('lead'), lead_size=15,
                    lead_w=lw, max_lines=1)
    rows = c['rows']
    top = max(y + 0.05, 2.1)
    col_w = [3.1, 2.75, 2.35]
    nr = len(rows) + 1
    hs = [0.42] + [max(0.5, max(K.n_lines(t, F('semi'), 13, w - 0.22) for t, w in zip(r, col_w)) * 13 / 72 * 1.28
                       + 0.1) for r in rows]
    gf = s.shapes.add_table(nr, 3, K.E(ML), K.E(top), K.E(sum(col_w)), K.E(sum(hs)))
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    tblPr.set('firstRow', '0')
    tblPr.set('bandRow', '0')
    sid = tblPr.find(K.qn('a:tableStyleId'))
    if sid is not None:
        sid.text = '{2D5ABB26-0587-4C30-8999-92F81FD0307C}'
    for i, cw in enumerate(col_w):
        tbl.columns[i].width = K.E(cw)
    for r, h in enumerate(hs):
        tbl.rows[r].height = K.E(h)
    for j, t in enumerate(('Giấy tờ', 'Cấp cho', 'Hiệu lực · định kỳ')):
        _cell(tbl.cell(0, j), [[(t.upper(), {'font': F('xbold'), 'size': 11.5, 'color': C['ink']})]], C['gold'])
        _borders(tbl.cell(0, j), C['gold'])
    for r, row in enumerate(rows, start=1):
        fill = C['panel'] if r % 2 else C['panel2']
        name = [(t, dict(o, font=o.get('font', F('semi')))) for t, o in _sym(row[0], 13)]   # ◆ in gold
        _cell(tbl.cell(r, 0), [name], fill)
        _cell(tbl.cell(r, 1), [[(row[1], {'size': 12.5, 'color': C['text']})]], fill)
        _cell(tbl.cell(r, 2), [[(row[2], {'font': F('semi'), 'size': 12.5, 'color': C['gold2']})]], fill)
        for j in range(3):
            _borders(tbl.cell(r, j), C['line'])
    gf.name = '!!table'
    bot = top + sum(hs)
    note = []
    if c.get('note') and bot + 0.75 < SH - 0.3:
        nb = panel(s, ML, bot + 0.18, lw, 0.6, alpha=88, fill=C['bg'])
        K.set_line(nb, C['gold'], 1.25)
        nb_i = K.icon(s, 'bell-ring', ML + 0.2, bot + 0.3, 0.36, C['gold'])
        nt = text(s, ML + 0.7, bot + 0.18, lw - 0.85, 0.6, c['note'], 13, 'body', C['white'], anchor='m',
                  hi_font='semi')
        note = [nb, nb_i, nt]
    # real samples, stacked in the right column
    from PIL import Image
    imgs = c.get('images') or [[c['image'], '']]
    x0, x1, y0, y1, g = lw + ML + 0.3, SW - ML, 1.36, SH - 0.6, 0.46      # label sits just above each image
    ratios = [Image.open(pic(ctx, k)).size for k, _ in imgs]
    ratios = [h / w for w, h in ratios]
    w = min(x1 - x0, (y1 - y0 - g * (len(imgs) - 1)) / sum(ratios))
    x = x0 + (x1 - x0 - w) / 2
    yy = y0
    samples = []
    for (key, label), r in zip(imgs, ratios):
        h = w * r
        p = K.picture(s, pic(ctx, key), x, yy, w, h, nm=f'!!sample_{key}')
        if not pic(ctx, key).lower().endswith('.png'):      # PNG samples (cards) carry their own frame
            K.set_line(p, C['gold'], 1.5)
        K.shadow(p, blur=0.4, dist=0.12, alpha=55, color='000000', angle=90)
        K._ensure_ln_before_effects(p)
        grp = [p]
        if label:
            pl, pw = pill(s, x, yy - 0.42, label, size=11, fill=C['gold'], color=C['ink'], h=0.36,
                          font='xbold')
            grp.append(pl)
        samples.append(grp)
        yy += h + g
    K.anims(s, hd, 'fade', 0.1, 0.1, 0.45)
    K.anim(s, gf, 'fade', 0.4, 0.7)
    K.anims(s, samples, 'fly_r', 0.5, 0.25, 0.6)
    K.anims(s, note, 'fade', 1.2, 0.05, 0.5)
    _notes(s, c)
    return s


# ================================================================== 12. process (5 steps)
def process(prs, ctx, c):
    s = _new(prs, ctx, c)
    ch = chrome(s, ctx, c, active=c.get('active'))
    hd, y = heading(s, c.get('kicker', ''), c['title'], w=11.5, size=30, lead=c.get('lead'), lead_size=16,
                    max_lines=1)
    steps = c['steps']
    n = len(steps)
    g = 0.14
    w = (SW - 2 * ML - g * (n - 1)) / n
    top = max(y + 0.1, 2.3)
    h = 3.05
    out = []
    for i, (ic, t1, t2) in enumerate(steps):
        x = ML + i * (w + g)
        ch_ = K.rect(s, x, top, w, h, fill=C['panel'], shp=MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON,
                     alpha=80, line=C['gold'], lw=1.0)
        ch_.adjustments[0] = 0.12
        x0 = x + (0.42 if i else 0.25)
        tw = w - (0.42 if i else 0.25) - 0.42
        num = text(s, x0, top + 0.18, 1.0, 0.6, f'0{i + 1}', 28, 'black', C['gold'])
        ii = K.icon(s, ic, x0 + tw - 0.46, top + 0.28, 0.46, C['gold'])
        nl = nlines(t1, 'xbold', 15, tw)
        a = text(s, x0, top + 0.86, tw, nl * 0.26 + 0.05, t1, 15, 'xbold', line_sp=0.98)
        b = text(s, x0, top + 0.86 + nl * 0.26 + 0.14, tw, h - 1.2 - nl * 0.26, t2, 12.5, 'body', C['text'],
                 line_sp=1.12)
        out.append([ch_, num, ii, a, b])
    dl = text(s, ML, top + h + 0.3, 6.0, 0.34, c.get('deliver_label', ''), 12, 'semi', C['gold'], spacing=1.8)
    chips, x, yy = [], ML, top + h + 0.72
    for lab in c.get('deliverables', []):
        p, w_ = pill(s, x, yy, lab, size=12.5, fill=C['navy'], color=C['white'], line=C['gold'], h=0.44)
        if x + w_ > SW - ML:
            x, yy = ML, yy + 0.54
            p.left, p.top = K.E(x), K.E(yy)
        chips.append(p)
        x += w_ + 0.12
    K.anims(s, hd, 'fade', 0.1, 0.12, 0.5)
    K.anims(s, out, 'fly_l', 0.4, 0.18, 0.45)
    K.anim(s, dl, 'fade', 1.4, 0.4)
    K.anims(s, chips, 'zoom', 1.5, 0.08, 0.35)
    _notes(s, c)
    return s


# ================================================================== 13. gallery of real training sessions
def gallery(prs, ctx, c):
    s = _new(prs, ctx, c)
    ch = chrome(s, ctx, c, active=c.get('active', 'about'))
    hd, y = heading(s, c.get('kicker', ''), c['title'], w=11.5, size=30, lead=c.get('lead'), lead_size=16,
                    max_lines=1)
    items = c['items']
    cols = 4
    g = 0.18
    top = max(y + 0.05, 2.1)
    rn = (len(items) + cols - 1) // cols
    w = (SW - 2 * ML - g * (cols - 1)) / cols
    h = (SH - 0.85 - top - g * (rn - 1)) / rn
    tiles = []
    for i, (key, cap) in enumerate(items):
        x, yy = ML + (i % cols) * (w + g), top + (i // cols) * (h + g)
        p = photo(s, ctx, key, x, yy, w, h, shadow=False)
        sh_ = shade(s, x, yy + h * 0.55, w, h * 0.45, [(0, C['bg'], 0), (1, C['bg'], 88)], angle=90, radius=0.12)
        t = text(s, x + 0.15, yy + h - 0.5, w - 0.3, 0.42, cap, 13, 'semi', C['white'], anchor='m')
        tiles.append([p, sh_, t])
    K.anims(s, hd, 'fade', 0.1, 0.12, 0.5)
    K.anims(s, tiles, 'zoom', 0.3, 0.09, 0.45)
    _notes(s, c)
    return s


# ================================================================== 14. offices + contacts
def contact(prs, ctx, c):
    s = _new(prs, ctx, c)
    ch = chrome(s, ctx, c, active='contact')
    m = ctx['map']
    from PIL import Image
    iw, ih = Image.open(m['path']).size
    bx, by, bw, bh = 0.3, 0.95, 5.6, SH - 1.15
    r = min(bw / iw, bh / ih)
    pw, ph = iw * r, ih * r
    px, py = bx + (bw - pw) / 2, by + (bh - ph) / 2
    mp = K.picture(s, m['path'], px, py, pw, ph, nm='!!map')
    pins = []
    for i, o in enumerate(c['offices']):
        fx, fy = m['frac'](*o['lonlat'])
        x, y = px + fx * pw, py + fy * ph
        gl = K.glow_img(s, x, y, 1.0, C['gold'], 70)
        dot = K.oval(s, x - 0.19, y - 0.19, 0.38, fill=C['gold'], line='FFFFFF', lw=1.5)
        K.shape_text(dot, str(i + 1), size=11, color=C['ink'], font=F('xbold'), margin=(0, 0))
        pins.append([gl, dot])
    isl = [text(s, px + m['frac'](lon, lat)[0] * pw, py + m['frac'](lon, lat)[1] * ph, 1.7, 0.3, nm_, 11, 'semi',
                C['gold'], wrap=False)
           for nm_, lon, lat in (('QĐ. Hoàng Sa', 111.1, 17.75), ('QĐ. Trường Sa', 112.5, 12.35))]
    x0 = 6.25
    hd, y = heading(s, c.get('kicker', ''), c['title'], x=x0, w=SW - ML - x0, size=30, max_lines=2)
    rows = []
    top = max(y + 0.05, 2.15)
    for i, o in enumerate(c['offices']):
        yy = top + i * 0.92
        nb = K.oval(s, x0, yy + 0.08, 0.42, fill=C['gold'])
        K.shape_text(nb, str(i + 1), size=12, color=C['ink'], font=F('xbold'), margin=(0, 0))
        a = text(s, x0 + 0.6, yy, SW - ML - x0 - 0.6, 0.38, o['name'], 16, 'xbold')
        b = text(s, x0 + 0.6, yy + 0.38, SW - ML - x0 - 0.6, 0.56, o['address'], 13.5, 'body', C['text'],
                 line_sp=1.08)
        rows.append([nb, a, b])
    cts = c.get('contacts', [])
    cy = top + len(c['offices']) * 0.92 + 0.12
    ch_h = 0.3 + 0.55 * len(cts)
    cp = panel(s, x0, cy, SW - ML - x0, ch_h, alpha=85, fill=C['navy'])
    K.set_line(cp, C['gold'], 1.25)
    cl = []
    yy = cy + 0.15
    for ic, t in cts:
        cl.append([K.icon(s, ic, x0 + 0.3, yy + 0.07, 0.36, C['gold']),
                   text(s, x0 + 0.85, yy, SW - ML - x0 - 1.0, 0.5, t, 18, 'xbold', anchor='m', wrap=False)])
        yy += 0.55
    K.anim(s, mp, 'fade', 0.1, 0.8)
    K.anims(s, isl, 'fade', 0.5, 0.1, 0.4)
    K.anims(s, pins, 'zoom', 0.7, 0.2, 0.4)
    K.anims(s, hd, 'fade', 0.2, 0.12, 0.5)
    K.anims(s, rows, 'fly_r', 0.8, 0.15, 0.45)
    K.anims(s, [cp] + cl, 'fade', 1.4, 0.1, 0.45)
    _notes(s, c)
    return s


# ================================================================== 15. closing
def closing(prs, ctx, c):
    s = _new(prs, ctx, c, bg='bg_plain')
    hero = K.picture(s, pic(ctx, c['photo']), 0, 0, SW, SH, focus=tuple(c.get('focus', (0.5, 0.5))), nm='!!hero')
    sh = shade(s, 0, 0, SW, SH, [(0, C['bg'], 60), (0.5, C['bg'], 74), (1, C['bg'], 94)], angle=90, nm='!!shade')
    ch = chrome(s, ctx, c, active=None)
    lg = K.picture(s, ctx['art']['logo_white'], SW / 2 - 0.75, 1.25, 1.5, 1.5, fit='contain', nm='!!logo_big')
    tt = text(s, ML, 3.0, SW - 2 * ML, 0.9, c['title'], 46, 'xbold', align='c', nm='!!title')
    sub = text(s, ML, 3.95, SW - 2 * ML, 0.5, c.get('sub', ''), 19, 'body', C['text'], align='c', nm='!!lead',
               hi_font='semi')
    chips, x = [], 0
    labs = c.get('contacts', [])
    ws = [K.text_w(l, F('semi'), 15) + 0.5 for l in labs]
    x = (SW - sum(ws) - 0.2 * (len(ws) - 1)) / 2
    for lab, w in zip(labs, ws):
        p, _ = pill(s, x, 4.85, lab, size=15, fill=C['gold'], color=C['ink'], h=0.52, w=w, font='xbold')
        chips.append(p)
        x += w + 0.2
    btn, bw = pill(s, SW / 2 - 1.7, 5.75, '‹  XEM LẠI DANH MỤC LOẠI CẢNG', size=12, fill=C['bg'], color=C['gold'],
                   line=C['gold'], h=0.46, font='xbold')
    btn.left = K.E(SW / 2 - bw / 2)
    link(ctx, btn, 'catalog')
    K.anim(s, hero, 'fade', 0.0, 1.0)
    K.anim(s, lg, 'zoom', 0.3, 0.6)
    K.anim(s, tt, 'rise', 0.6, 0.7)
    K.anim(s, sub, 'fade', 1.0, 0.5)
    K.anims(s, chips, 'zoom', 1.3, 0.12, 0.4)
    K.anim(s, btn, 'fade', 1.8, 0.4)
    _notes(s, c)
    return s


# ================================================================== hidden credits
def credits(prs, ctx, c):
    ctx['n'] += 1
    s = K.blank_slide(prs, True)
    K.picture(s, ctx['art']['bg_plain'], 0, 0, SW, SH, nm='!!bg')
    text(s, ML, 0.45, 10, 0.5, 'Nguồn hình ảnh', 24, 'xbold')
    text(s, ML, 1.05, SW - 2 * ML, 0.8, c.get('intro', ''), 12, 'body', C['text'], line_sp=1.15)
    lines = c.get('lines', [])
    half = (len(lines) + 1) // 2
    for k, chunk in enumerate((lines[:half], lines[half:])):
        text(s, ML + k * 6.15, 1.9, 6.0, SH - 2.2, '\n'.join(chunk), 9.5, 'body', C['text'], line_sp=1.12)
    s._element.set('show', '0')
    return s
