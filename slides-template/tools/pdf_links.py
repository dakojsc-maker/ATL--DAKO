"""
Copy a deck's slide-jump hyperlinks (click actions on shapes) into its PDF export.

LibreOffice drops "go to slide" actions when exporting to PDF; this adds a PDF link over every clickable shape so the
PDF navigates like the slide show. The PDF must contain every slide in order (export with ExportHiddenSlides=true).

    python tools/pdf_links.py deck.pptx deck.pdf [out.pdf]
"""
import sys

import pymupdf
from pptx import Presentation

EMU_PER_PT = 12700


def add_links(pptx_path, pdf_path, out_path=None):
    prs = Presentation(pptx_path)
    index = {s.slide_id: i for i, s in enumerate(prs.slides)}
    doc = pymupdf.open(pdf_path)
    if doc.page_count != len(prs.slides):
        raise SystemExit(f'{pdf_path}: {doc.page_count} pages but {len(prs.slides)} slides (export hidden slides)')
    sx = doc[0].rect.width / (prs.slide_width / EMU_PER_PT)
    sy = doc[0].rect.height / (prs.slide_height / EMU_PER_PT)
    n = 0
    for i, slide in enumerate(prs.slides):
        page = doc[i]
        for sh in slide.shapes:
            try:
                target = sh.click_action.target_slide
            except Exception:
                continue
            if target is None:
                continue
            x, y = sh.left / EMU_PER_PT * sx, sh.top / EMU_PER_PT * sy
            r = pymupdf.Rect(x, y, x + sh.width / EMU_PER_PT * sx, y + sh.height / EMU_PER_PT * sy)
            page.insert_link({'kind': pymupdf.LINK_GOTO, 'page': index[target.slide_id], 'from': r,
                              'to': pymupdf.Point(0, 0), 'zoom': 0})
            n += 1
    out_path = out_path or pdf_path
    if out_path == pdf_path:
        doc.saveIncr()
    else:
        doc.save(out_path, garbage=3, deflate=True)
    print(f'{n} links added -> {out_path}')
    return n


if __name__ == '__main__':
    add_links(*sys.argv[1:4])
