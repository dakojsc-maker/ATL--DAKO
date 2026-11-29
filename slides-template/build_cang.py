"""
Port-training catalogue decks (M08 "Hồ sơ Doanh nghiệp" — logistics / port variant, layouts in lib/layouts_port.py).

    python build_cang.py --content decks/dako-cang/content.json --out decks/dako-cang --name DAKO-Dao-tao-an-toan-cang

content.json: {"photos": {key: Open Images id | path}, "credit_intro": "...", "slides": [{"slide": "<layout>", ...}]}
Navigation links (nav bar, port cards, port tabs, back buttons) are resolved after all slides exist: a slide gets an
anchor with "id" (about, catalog, certs, contact, port1 … port5).
"""
import argparse
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'lib'))

import pptkit as K  # noqa: E402
import content_io as CIO  # noqa: E402
import layouts_port as L  # noqa: E402
import port_assets as A  # noqa: E402

OUT_ART = os.path.join(HERE, 'assets', 'images', 'build', 'port')
LOGO_WHITE = os.path.join(HERE, 'assets', 'images', 'src', 'dako', 'logo_dako_white.png')


def _mtime(p):
    return os.path.getmtime(p) if os.path.exists(p) else 0


def prepare(meta):
    os.makedirs(OUT_ART, exist_ok=True)
    art = {'logo_white': meta.get('logo_white', LOGO_WHITE)}
    bg_photo = CIO.photo_path(meta.get('bg_photo', '3bf2db12540358c6'))
    p = os.path.join(OUT_ART, f'bg_main_{os.path.basename(bg_photo)}')
    if not os.path.exists(p):
        A.navy_bg(p, photo=bg_photo, photo_alpha=0.17)
    art['bg_main'] = p
    p = os.path.join(OUT_ART, 'bg_plain.jpg')
    if not os.path.exists(p):
        A.navy_bg(p, at=(0.85, 0.15), streaks=True, seed=9)
    art['bg_plain'] = p
    p = os.path.join(OUT_ART, 'vn_navy.png')
    m = A.navy_map(p) if not os.path.exists(p) else None
    if m is None:
        lon0, lon1, lat0, lat1 = 101.9, 117.6, 7.6, 23.6
        m = dict(path=p, frac=lambda lon, lat: ((lon - lon0) / (lon1 - lon0), (lat1 - lat) / (lat1 - lat0)))
    img = {k: CIO.photo_path(v) for k, v in meta.get('photos', {}).items()}
    return art, img, m


def credit_lines(content, img):
    rows = {r['image_id']: r for r in csv.DictReader(open(os.path.join(HERE, 'assets', 'images', 'credits.csv'),
                                                          encoding='utf-8'))}
    used = []

    def walk(v):
        if isinstance(v, str):
            path = img.get(v, v)
            m = re.match(r'^([0-9a-f]{16})(\.jpg)?$', os.path.basename(path))
            if m and m.group(1) in rows and m.group(1) not in used:
                used.append(m.group(1))
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, (list, tuple)):
            for x in v:
                walk(x)
    for _, c in content:
        walk(c)
    walk(img.get('__bg__', '3bf2db12540358c6'))
    return [f"• {rows[i]['title'][:52]} — {rows[i]['author']} (Flickr, CC BY 2.0)" for i in used]


def build(content, meta, out_dir, name):
    L.register()
    art, img, m = prepare(meta)
    prs = K.new_presentation()
    ctx = dict(n=0, art=art, img=img, map=m, anchors={}, links=[])
    slides = []
    for fn, c in content:
        slides.append(fn(prs, ctx, c))
    img['__bg__'] = meta.get('bg_photo', '3bf2db12540358c6')
    slides.append(L.credits(prs, ctx, dict(intro=meta.get('credit_intro', ''), lines=credit_lines(content, img))))
    for s in slides:
        K.finalize(s)
    missing = set()
    for shape, anchor in ctx['links']:
        target = ctx['anchors'].get(anchor)
        if target is None:
            missing.add(anchor)
            continue
        shape.click_action.target_slide = target
    if missing:
        print('warning: no slide for anchors', sorted(missing))
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, name + ('' if name.endswith('.pptx') else '.pptx'))
    prs.save(out)
    print('saved', out, len(prs.slides._sldIdLst), 'slides,', len(ctx['links']), 'links')
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--content', required=True)
    ap.add_argument('--out', default=os.path.join(HERE, 'output'))
    ap.add_argument('--name', default='Dao-tao-an-toan-cang')
    a = ap.parse_args()
    meta, content = CIO.load(a.content, L)
    build(content, meta, a.out, a.name)


if __name__ == '__main__':
    main()
