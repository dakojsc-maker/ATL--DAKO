"""
Update the DAKO × Viện STP ATVSLĐ service deck for the rules in force from 01/01/2027.

    python decks/dako-stp-atld/update_2027.py <src.pptx> <the_new.jpg> <gcn_new.jpg> <out.pptx>

- Slide 10 (Huấn luyện & đào tạo), legal basis of each service:
    ATVSLĐ, An toàn điện  -> NĐ 44/2016/NĐ-CP + TT 27/2026/TT-BNV (danh mục công việc nghiêm ngặt, thay TT 06/2020,
                             hiệu lực 01/01/2027)
    Hóa chất               -> NĐ 25/2026/NĐ-CP + Luật Hóa chất 2025 (thay NĐ 113/2017)
    Giáo dục nghề nghiệp   -> TT 79/2026/TT-BGDĐT (thay TT 42/2015, TT 43/2015)
- Slide 14 (nhóm 3): names the new list, TT 27/2026/TT-BNV.
- Slide 8: the safety-card and certificate samples are replaced by new scans (personal data blurred), same frames.
Only text runs and image bytes change; every other part of the file is kept as the user made it.
"""
import sys

from pptx import Presentation

LEGAL = {  # slide 10 shape name -> new paragraphs
    'Text 11': ['NĐ 44/2016/NĐ-CP', 'TT 27/2026/TT-BNV'],
    'Text 23': ['NĐ 44/2016/NĐ-CP', 'TT 27/2026/TT-BNV'],
    'Text 28': ['NĐ 25/2026/NĐ-CP', 'Luật Hóa chất 2025'],
    'Text 33': ['TT 79/2026/TT-BGDĐT'],
}
OLD_N3 = 'do Bộ Nội vụ ban hành'
NEW_N3 = 'do Bộ Nội vụ ban hành (Thông tư 27/2026/TT-BNV)'


def set_paragraphs(tf, lines):
    """Rewrite a text frame line by line, reusing the first paragraph's run formatting."""
    import copy
    paras = tf.paragraphs
    proto = copy.deepcopy(paras[0]._p)
    for p in paras[1:]:
        p._p.getparent().remove(p._p)
    first = tf.paragraphs[0]
    runs = first.runs
    runs[0].text = lines[0]
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    for line in lines[1:]:
        p = copy.deepcopy(proto)
        tf._txBody.append(p)
        rs = p.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}r')
        rs[0].find('{http://schemas.openxmlformats.org/drawingml/2006/main}t').text = line
        for r in rs[1:]:
            p.remove(r)


def main(src, the_img, gcn_img, out):
    prs = Presentation(src)
    s10 = prs.slides[9]
    done = set()
    for sh in s10.shapes:
        if sh.name in LEGAL and sh.has_text_frame:
            set_paragraphs(sh.text_frame, LEGAL[sh.name])
            done.add(sh.name)
    assert done == set(LEGAL), f'slide 10: missing {set(LEGAL) - done}'
    s14 = prs.slides[13]
    hit = False
    for sh in s14.shapes:
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if OLD_N3 in r.text and NEW_N3 not in r.text:
                        r.text = r.text.replace(OLD_N3, NEW_N3)
                        hit = True
    assert hit, 'slide 14: group-3 sentence not found'
    s8 = prs.slides[7]
    pics = {sh.name: sh for sh in s8.shapes if sh.shape_type == 13}
    for name, path in (('Image 3', the_img), ('Image 4', gcn_img)):   # same aspect ratio as the old samples
        rid = pics[name]._element.blipFill.find('{http://schemas.openxmlformats.org/drawingml/2006/main}blip').get(
            '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
        s8.part.related_part(rid)._blob = open(path, 'rb').read()
    prs.save(out)
    print('saved', out)


if __name__ == '__main__':
    main(*sys.argv[1:5])
