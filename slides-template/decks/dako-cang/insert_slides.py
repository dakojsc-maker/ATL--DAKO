"""
Insert slides from content.json into an existing (hand-edited) copy of the deck, keeping every edit in that file.

    python decks/dako-cang/insert_slides.py <edited.pptx> <out.pptx> [--types equipment] [--after-kicker "GIẤY TỜ ĐƯỢC CẤP"]

The new slides are built with the same layouts (lib/layouts_port.py) inside the edited file, moved to just after the
slide whose kicker starts with --after-kicker, and wired to the existing slides through the nav bar / port tabs.
Page numbers of the following slides are shifted, and a hidden "Nguồn hình ảnh" slide is (re)built from the photos
the file actually contains.
"""
import argparse
import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'lib'))
sys.path.insert(0, ROOT)

from pptx import Presentation  # noqa: E402

import build_cang as BC  # noqa: E402
import content_io as CIO  # noqa: E402
import layouts_port as L  # noqa: E402
import pptkit as K  # noqa: E402

ANCHOR_KICKERS = {'about': 'VỀ DAKO', 'catalog': 'DANH MỤC LOẠI CẢNG', 'certs': 'GIẤY TỜ ĐƯỢC CẤP',
                  'contact': 'HỆ THỐNG VĂN PHÒNG', **{f'port{k}': f'LOẠI CẢNG 0{k}' for k in range(1, 6)}}
EMU = 914400


def kicker(slide):
    for sh in slide.shapes:
        if sh.name == '!!kicker' and sh.has_text_frame:
            return sh.text_frame.text.strip().upper()
    return ''


def page_box(slide):
    """The page-number text box (bottom-right, digits only)."""
    for sh in slide.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip().isdigit() and sh.left > 11.3 * EMU and sh.top > 6.7 * EMU:
            return sh
    return None


def credit_lines(prs):
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'assets', 'images', 'credits.csv'), encoding='utf-8')))
    by_md5 = {}
    for r in rows:
        p = os.path.join(ROOT, 'assets', 'images', 'src', r['image_id'] + '.jpg')
        if os.path.exists(p):
            by_md5[hashlib.md5(open(p, 'rb').read()).hexdigest()] = r
    used = []
    for s in prs.slides:
        for sh in s.shapes:
            if sh.shape_type == 13:
                r = by_md5.get(hashlib.md5(sh.image.blob).hexdigest())
                if r and r not in used:
                    used.append(r)
    return [f"• {r['title'][:52]} — {r['author']} (Flickr, CC BY 2.0)" for r in used]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--content', default=os.path.join(HERE, 'content.json'))
    ap.add_argument('--types', default='equipment', help='comma-separated layout names to insert')
    ap.add_argument('--after-kicker', default='GIẤY TỜ ĐƯỢC CẤP')
    a = ap.parse_args()

    meta, content = CIO.load(a.content, L)
    todo = [(fn, c) for fn, c in content if fn.__name__ in a.types.split(',')]
    L.register()
    art, img, m = BC.prepare(meta)
    prs = Presentation(a.src)
    slides = list(prs.slides)
    after = next(i for i, s in enumerate(slides, 1) if kicker(s).startswith(a.after_kicker.upper()))
    anchors = {}
    for i, s in enumerate(slides):
        k = kicker(s)
        for key, want in ANCHOR_KICKERS.items():
            if k.startswith(want) and key not in anchors:
                anchors[key] = s
    # drop an old hidden credits slide; it is rebuilt at the end
    lst = prs.slides._sldIdLst
    for sid, s in zip(list(lst), slides):
        if s._element.get('show') == '0':
            lst.remove(sid)
    ctx = dict(n=after, art=art, img=img, map=m, anchors=anchors, links=[])
    new = []
    for fn, c in todo:
        s = fn(prs, ctx, c)
        K.finalize(s)
        new.append(s)
    for shape, anchor in ctx['links']:
        if anchor in ctx['anchors']:
            shape.click_action.target_slide = ctx['anchors'][anchor]
        else:
            print('warning: no slide for', anchor)
    # move the new slides right after the anchor slide
    ids = list(lst)
    moved = ids[-len(new):]
    for el in moved:
        lst.remove(el)
    ref = list(lst)[after - 1]
    for el in reversed(moved):
        ref.addnext(el)
    for i, s in enumerate(prs.slides, 1):
        if i > after + len(new):
            box = page_box(s)
            if box is not None:
                runs = box.text_frame.paragraphs[0].runs
                runs[0].text = f'{i:02d}'
                for r in runs[1:]:
                    r.text = ''
    cr = L.credits(prs, ctx, dict(intro=meta.get('credit_intro', ''), lines=credit_lines(prs)))
    K.finalize(cr)
    prs.save(a.out)
    print(f'inserted {len(new)} slides after slide {after}; {len(prs.slides._sldIdLst)} slides -> {a.out}')


if __name__ == '__main__':
    main()
