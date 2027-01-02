"""
Update the DAKO × Viện STP ATVSLĐ service deck for the rules in force from 01/01/2027.

    python decks/dako-stp-atld/update_2027.py <src.pptx> <the_new.jpg> <gcn_new.jpg> <out.pptx>

- Slide 10 (Huấn luyện & đào tạo), legal basis of each service:
    ATVSLĐ, An toàn điện  -> NĐ 44/2016/NĐ-CP + TT 27/2026/TT-BNV (danh mục công việc nghiêm ngặt, thay TT 06/2020,
                             hiệu lực 01/01/2027)
    Hóa chất               -> NĐ 25/2026/NĐ-CP + Luật Hóa chất 2025 (thay NĐ 113/2017)
    Giáo dục nghề nghiệp   -> TT 79/2026/TT-BGDĐT (thay TT 42/2015, TT 43/2015)
- Slide 14 (nhóm 3): names the new list, TT 27/2026/TT-BNV.
- Slides 13–15: the six training groups are cited from their own article — Điều 17 NĐ 44/2016/NĐ-CP (as amended by
  khoản 5 Điều 1 NĐ 140/2018/NĐ-CP) — instead of the amending clause alone; group 6 also Điều 74 Luật ATVSLĐ.
- Speaker notes of slides 10, 13–15 say which texts changed and from when.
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
GROUPS = 'Theo Điều 17 Nghị định 44/2016/NĐ-CP (sửa đổi bởi NĐ 140/2018/NĐ-CP)'
CITES = {  # (slide, shape name) -> citation under each group title
    (13, 'Text 22'): GROUPS, (13, 'Text 30'): GROUPS, (14, 'Text 22'): GROUPS, (14, 'Text 30'): GROUPS,
    (15, 'Text 22'): GROUPS, (15, 'Text 30'): 'Theo Điều 17 Nghị định 44/2016/NĐ-CP; Điều 74 Luật ATVSLĐ',
}
NOTES = {  # slide -> sentence appended to the speaker notes
    10: ('Cập nhật từ 01/01/2027: danh mục công việc có yêu cầu nghiêm ngặt theo Thông tư 27/2026/TT-BNV (thay TT '
         '06/2020) áp dụng cho huấn luyện ATVSLĐ và an toàn điện; an toàn hóa chất theo Luật Hóa chất 2025 và NĐ '
         '25/2026/NĐ-CP (thay NĐ 113/2017); giáo dục nghề nghiệp theo TT 79/2026/TT-BGDĐT (thay TT 42, 43/2015).'),
    13: 'Căn cứ: Điều 17 Nghị định 44/2016/NĐ-CP, sửa đổi bởi khoản 5 Điều 1 Nghị định 140/2018/NĐ-CP.',
    14: ('Căn cứ: Điều 17 Nghị định 44/2016/NĐ-CP (sửa đổi bởi NĐ 140/2018/NĐ-CP). Nhóm 3 xác định theo Danh mục công '
         'việc có yêu cầu nghiêm ngặt tại Thông tư 27/2026/TT-BNV, hiệu lực từ 01/01/2027, thay Thông tư 06/2020.'),
    15: 'Căn cứ: Điều 17 Nghị định 44/2016/NĐ-CP (sửa đổi bởi NĐ 140/2018/NĐ-CP); an toàn, vệ sinh viên theo Điều 74 Luật ATVSLĐ.',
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
    for (si, name), cite in CITES.items():
        sh = next(x for x in prs.slides[si - 1].shapes if x.name == name)
        runs = sh.text_frame.paragraphs[0].runs
        assert runs[0].text.startswith('Theo'), (si, name, runs[0].text)
        runs[0].text = cite
        for r in runs[1:]:
            r.text = ''
    for si, add in NOTES.items():
        tf = prs.slides[si - 1].notes_slide.notes_text_frame
        if add not in tf.text:
            p = tf.paragraphs[-1]
            run = p.runs[-1] if p.runs else p.add_run()
            run.text = run.text.rstrip() + ' ' + add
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
