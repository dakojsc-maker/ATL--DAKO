# Kho Mẫu Slide DAKO

Thư viện mẫu PowerPoint dựng bằng mã (python-pptx): mỗi mẫu có mã riêng, ảnh xem trước và file nội dung mẫu, để làm
bộ slide mới chỉ cần đưa tài liệu vào.

- **Trang thư viện (xem trước, sao chép câu gọi):** https://claude.ai/artifact/JmoetKFXwLHYifaeGuBUih
- **Danh sách trong kho:** [`catalog/CATALOG.md`](catalog/CATALOG.md) — nguồn dữ liệu: `catalog/templates.json`
- **Cách gọi:** trong Claude Code của kho này gõ, ví dụ, `Dùng mẫu M03 · Di sản Hội An để làm bộ slide từ tài liệu tôi
  gửi kèm` và đính kèm tài liệu. Quy trình chi tiết cho Claude nằm ở `CLAUDE.md` (gốc kho).

| Mã | Mẫu | File | Dựng |
|---|---|---|---|
| M01 | Báo cáo Xanh Lime — rêu đậm + lime | `output/Mau-Bao-Cao-Lime.pptx` | `python build_deck.py --theme lime` |
| M02 | Báo cáo Aurora — navy + aqua | `output/Mau-Bao-Cao-Aurora.pptx` | `python build_deck.py --theme aurora` |
| M03 | Di sản Hội An — cổ điển, giấy cổ, vàng kim | `output/Mau-Bao-Cao-HoiAn.pptx` | `python build_hoian.py` |
| M04 | Chính luận Mác – Lênin — lụa đỏ, vàng kim, huân chương | `output/Mau-Chinh-Luan-MacLenin.pptx` | `python build_maclenin.py` |
| M05 | Lao động – Việc làm — ảnh công nhân, giấy kem – cam, bản đồ 6 vùng | `output/Mau-Lao-Dong-Viec-Lam.pptx` | `python build_laodong.py` |
| M06 | Sản phẩm Thiên nhiên — trắng – xanh, chữ nâu + viết tay, băng chuyền sản phẩm | `output/Mau-San-Pham-Thien-Nhien.pptx` | `python build_thiennhien.py` |
| M07 | Nông sản Đặc sản — giấy kem, chữ đỏ thẫm, sản phẩm giữa chữ lớn | `output/Mau-San-Pham-Nong-San.pptx` | `python build_nongsan.py` |
| M08 | Hồ sơ Doanh nghiệp — xanh hoàng gia, biểu tượng vòng sáng 3D, chữ rộng | `output/Mau-Ho-So-Doanh-Nghiep.pptx` | `python build_doanhnghiep.py` |
| M09 | Giới thiệu Dịch vụ — xanh lá, vạch xiên, ảnh hình bình hành | `output/Mau-Gioi-Thieu-Dich-Vu.pptx` | `python build_dichvu.py` |
| M10 | Du lịch Đà Nẵng — xanh đêm, chữ vàng, đèn trời, polaroid, khung ngắm máy quay | `output/Mau-Du-Lich-Da-Nang.pptx` | `python build_danang.py` |

Làm bộ slide từ file nội dung: `python <builder> --content decks/<ten>/content.json --out decks/<ten> --name <Ten-File>`
(mẫu nội dung trong `catalog/samples/`). Thêm mẫu mới xong thì chạy `python tools/update_catalog.py` và đăng lại trang thư viện.
Container mới: `bash tools/setup_env.sh`.

Mở bằng **PowerPoint 2019 / Microsoft 365** để có Morph. Bản cũ hơn sẽ tự động dùng Fade thay cho Morph.
Cài font trong `fonts/` (M01/M02: Montserrat), `fonts/heritage/` (M03: Noto Serif Display, Noto Serif, Playfair Display)
`fonts/maclenin/` (M04: Big Shoulders Display, Be Vietnam Pro), `fonts/laodong/` (M05: Anton, Lexend),
`fonts/thiennhien/` (M06: Oswald, Nunito Sans, Great Vibes), `fonts/nongsan/` (M07: Baloo 2, Mulish, Dancing Script),
`fonts/doanhnghiep/` (M08: Lexend Exa, Be Vietnam Pro), `fonts/dichvu/` (M09: Be Vietnam Pro) và `fonts/danang/`
(M10: Playfair Display, Be Vietnam Pro, Dancing Script, Great Vibes) trước khi mở (Windows: chuột phải → Install for all users).

---

## M01 / M02 — Báo cáo Xanh Lime / Aurora

## Danh sách slide

| # | Slide | Nội dung / bố cục |
|---|---|---|
| 1 | Bìa | Người tách nền bật khỏi khung ảnh, chip số liệu, thông tin GVHD / nhóm / thời gian |
| 2 | Mục lục | Tiêu đề chữ viền, 7 mục đánh số, panel ảnh với chữ dọc |
| 3, 8, 15, 20, 26, 28, 30 | Chuyển phần | Nền tối, số phần cỡ lớn; Morph làm số trượt và thu nhỏ vào breadcrumb của slide sau |
| 4 | Tổng quan đề tài | 3 lý do + khảm 3 ảnh |
| 5 | Mục tiêu nghiên cứu | Mục tiêu tổng quát + ảnh, thẻ tối liệt kê mục tiêu cụ thể, ghim |
| 6 | Đối tượng & phạm vi | 3 nhóm đối tượng có ảnh chân dung, 2 thẻ phạm vi |
| 7 | Phương pháp nghiên cứu | Ảnh + 3 thẻ icon |
| 9 | Mục tiêu chiến lược | Bảng phi tiêu tách nền + quầng sáng + thẻ chú thích |
| 10 | Quy trình 3 bước | Vòng tròn số lớn + mũi tên cong |
| 11 | Ma trận năng lực | Lưới 2×2 + 4 ghi chú |
| 12 | Kim tự tháp 5 cấp | Kim tự tháp vẽ bằng shape + chú thích |
| 13 | Hệ sinh thái | Hub trung tâm + 6 vệ tinh |
| 14 | Lộ trình 7 bước | Mũi tên chevron + timeline + thanh tóm tắt |
| 16 | Biểu đồ cột | KPI + biểu đồ cột nhóm (native, sửa được số liệu) |
| 17 | Biểu đồ thanh ngang | So sánh 2 năm + 3 thẻ KPI |
| 18 | Biểu đồ đường | Xu hướng 3 chuỗi + thẻ số nổi bật |
| 19 | Biểu đồ tròn | Doughnut + chú giải có tỷ lệ |
| 21 | 4 chỉ số nổi bật | Thẻ số liệu kèm ảnh |
| 22 | Khảm kết quả | Tiêu đề lớn + lưới thẻ số liệu và ảnh |
| 23 | Mức độ hài lòng | Nền tối, ảnh + 4 thẻ |
| 24 | Bảng số liệu | Bảng native + thanh tiến độ |
| 25 | Ảnh thực tế | Ảnh polaroid xoay nghiêng trên nền ảnh làm mờ |
| 27 | SWOT | 4 thẻ S-W-O-T với chữ nền lớn |
| 29 | Dashboard | Biểu đồ đường, vùng, cột + 2 KPI |
| 31 | Kết luận | 3 thẻ kết luận kèm số liệu then chốt |
| 32 | Kiến nghị | Ảnh toàn màn hình + trích dẫn + thẻ kính mờ |
| 33 | Cảm ơn | Hai người tách nền, liên hệ |
| 34 | Nguồn ảnh | Slide ẩn, ghi công tác giả ảnh |

## Hiệu ứng

- **Transitions:** Morph (1,0–1,4 giây) cho mọi slide. Các đối tượng tên bắt đầu bằng `!!` (quầng sáng, số phần,
  ảnh hero) được Morph ghép cặp giữa các slide nên sẽ trôi, phóng to hoặc thu nhỏ liên tục.
- **Animations:** hiệu ứng xuất hiện tự chạy sau transition, lệch thời gian theo thứ tự đọc: Wipe cho tiêu đề,
  Float In cho khối chữ, Zoom cho thẻ và ảnh, Fly In cho panel bên, Wheel cho biểu đồ tròn, Wipe Up cho biểu đồ cột.
  Mở **Animations → Animation Pane** để chỉnh.

## Thay nội dung

Có hai cách:

1. **Sửa trực tiếp trong PowerPoint.** Mọi thành phần đều là shape, text box, biểu đồ và bảng gốc của PowerPoint.
   Với biểu đồ: chuột phải → *Edit Data*.
2. **Dựng lại bằng script.** Sửa hàm `build_content()` trong `build_deck.py` rồi chạy:

```bash
pip install python-pptx pillow numpy cairosvg opencv-python-headless
python build_deck.py                 # tạo cả 2 bảng màu
python build_deck.py --theme lime    # chỉ tạo 1 bảng màu
```

## Hình ảnh

- Ảnh gốc: `assets/images/src/` lấy từ bộ dữ liệu Open Images (Google), giấy phép **CC BY 2.0** của các tác giả trên Flickr.
  Danh sách tác giả ở `assets/images/credits.csv` và slide ẩn cuối bộ.
- Ảnh tách nền: `assets/images/cut/*.png`, tách bằng mô hình ISNet (`lib/imgproc.py`: `cutout()` có guided-filter
  làm mịn viền tóc và khử viền màu nền).
- Ảnh làm mờ, ảnh phủ màu theo bảng màu và ảnh kính mờ được `build_deck.py` tạo tự động vào `assets/images/build/`.
- Icon: Lucide (ISC). Font: Montserrat (SIL OFL 1.1).

## Công cụ đi kèm

- `lib/imgproc.py` — `cutout(src, dst)` tách nền (tự tải mô hình ISNet từ npm lần đầu vào `models/`),
  `smart_crop()` và `blurred()` để cắt / làm mờ ảnh nền.
- `tools/oisearch.py` — tìm ảnh trong Open Images theo nhãn (ví dụ `"Meeting+Laptop"`) và xuất bảng xem trước để chọn ảnh.


---

## M03 — Di sản Hội An

Theo video mẫu Phố cổ Hội An: ảnh tràn nền phủ tối dần từ trái, tiêu đề chữ có chân mảnh in hoa, phụ đề chữ hẹp màu
vàng kim, slide giấy cổ có lưới kinh tuyến và hoa gió, thẻ kính mờ, dải cọ vàng sau tiêu đề biểu đồ, ảnh polaroid mép rách.
24 slide (1 slide ẩn ghi nguồn ảnh): bìa · mục lục số La Mã · bản đồ Đà Nẵng – Hội An (Natural Earth) · thẻ kính mốc 1999 ·
chuyển phần · biểu đồ cột vàng · Chùa Cầu · nhà cổ · Hội quán Phúc Kiến · gánh hàng rong (tách nền) · bảo tàng gốm sứ ·
chợ Hội An · trải nghiệm · ẩm thực · dòng thời gian · polaroid lịch sử · bảo tồn · những con số · bảng di tích · SWOT ·
kết luận · cảm ơn. Ảnh: chụp tại Hội An / Việt Nam, CC BY 2.0 (Open Images), danh sách tác giả trong
`assets/images/credits.csv`. Chất liệu (giấy cổ, dải cọ, huy hiệu, polaroid) sinh bằng `lib/heritage_assets.py`.


---

## M04 — Chính luận Mác – Lênin

Theo video mẫu Triết học Mác – Lênin: nền lụa đỏ son có bóng tượng đài mờ, chữ áp phích khổ hẹp màu vàng kim trong khung
vát góc viền vàng, nhãn "PHẦN n" nhỏ phía trên, thẻ đỏ thẫm trong suốt viền vàng, búa liềm và huân chương sao vàng nổi khối,
ruy băng vàng – đỏ và dải lụa đỏ viền vàng ở góc; tượng Lênin, Mác, Ăngghen… tách nền từ ảnh làm "người dẫn chuyện",
chân dung Cantơ in bằng mực đỏ thẫm như tranh khắc. 25 slide (1 slide ẩn ghi nguồn ảnh), nội dung mẫu "Vấn đề cơ bản của
triết học": bìa · câu hỏi mở đầu · trích dẫn Ăngghen · hai phạm vi · hai mặt · sơ đồ trường phái · chuyển phần (huân chương)
· ba hình thức duy vật · danh sách sao · ảnh lục giác · dải ảnh · duy tâm + huân chương · hai nhánh · ba cột nguồn gốc ·
nhất nguyên / nhị nguyên · hai lập trường · Cantơ – Hêghen · thực tiễn & kết luận · dòng thời gian · biểu đồ · bảng · cảm ơn.

- **Morph:** nền, khung tiêu đề, búa liềm (`!!emblem`), huân chương (`!!medal`), chân dung (`!!hero`), ruy băng, dải lụa
  giữ tên giữa các slide nên trượt / phóng to liên tục; huân chương xoay vào bằng hiệu ứng Grow & Turn.
- **Chất liệu vẽ bằng mã** (`lib/maclenin_assets.py`): lụa đỏ có nếp gấp, búa liềm và huân chương mạ vàng (đổ bóng, vát cạnh),
  sao nhiều mặt, ruy băng xoắn, dải lụa, dấu ngoặc kép vàng; `defringe()` làm sạch viền sáng quanh ảnh tách nền.
- **Ảnh:** Open Images (CC BY 2.0) — danh sách trong `assets/images/maclenin_photos.json`, tác giả trong
  `assets/images/credits.csv`; ảnh tách nền `assets/images/cut/ml_*.png` (có thêm tượng Bác Hồ `hcm_statue`, lăng Bác
  `mausoleum`, cờ Đảng `party_flag`, cờ Tổ quốc `vn_flag` cho các môn Tư tưởng Hồ Chí Minh, Lịch sử Đảng).

---

## M05 — Lao động – Việc làm

Theo video mẫu Địa lí 12 "Lao động và việc làm": bìa, mục lục, chuyển phần và cảm ơn dùng ảnh tràn nền tối dần từ trái
(mũ bảo hộ, tia hàn, công nhân) với chữ khổ hẹp rất lớn (Anton), dấu "&" màu cam; slide nội dung trên nền giấy kem – cam có
bóng người thợ mờ, tiêu đề nâu đậm + gạch cam, đường dẫn mục nhỏ góc phải, chữ Lexend với từ khóa tô cam.
18 slide (1 slide ẩn ghi nguồn ảnh): bìa · nội dung trình bày · chuyển phần I · biểu đồ cột lực lượng lao động · bảng chất
lượng lao động · bản đồ 6 vùng · chuyển phần II · bảng cơ cấu theo ngành · 2 biểu đồ tròn theo thành phần kinh tế · chuyển
phần III · bảng thất nghiệp (gộp ô) · so sánh thành thị – nông thôn · 4 chỉ số · giải pháp + nhóm người tách nền trên dải
lụa cam · quy trình 5 bước · kết luận · cảm ơn.

- **Biểu đồ, bảng:** cột cam chuyển màu, biểu đồ tròn vàng – cam – đỏ (nhãn lát nhỏ tự đưa ra ngoài), bảng tiêu đề cam,
  tất cả là đối tượng gốc của PowerPoint.
- **Bản đồ** (`lib/laodong_assets.py` → `vn_regions()`): ranh giới tỉnh Natural Earth gộp thành 6 vùng, tô màu theo giá trị,
  có quần đảo Hoàng Sa và Trường Sa; nhãn số liệu là hộp chữ sửa được trên slide.
- **Ảnh:** Open Images (CC BY 2.0) — `assets/images/laodong_photos.json`, tác giả trong `assets/images/credits.csv`;
  người tách nền `assets/images/cut/ld_*.png`. Số liệu trong file mẫu theo Niên giám thống kê; tỉ trọng lao động theo vùng
  là số minh họa.

---

## M06 / M07 — Giới thiệu sản phẩm (Thiên nhiên · Nông sản Đặc sản)

Hai mẫu dùng chung bộ dạng slide `lib/layouts_showcase.py`, khác bảng màu, font và nền:
**M06** theo video TH true MILK (nền trắng – xanh, ảnh đồng cỏ, tiêu đề Oswald nâu + chữ viết tay Great Vibes, chữ
thương hiệu nổi khối), **M07** theo video Highlands Coffee (giấy kem, tiêu đề Baloo 2 đỏ thẫm + Dancing Script, sản phẩm
nằm trong khoảng trống giữa chữ khổng lồ, dải cỏ, đồng ruộng phủ sương).

- **Thanh điều hướng kiểu website** trên mọi slide nội dung (logo, menu có gạch chân di chuyển, icon tìm kiếm / tài khoản
  / giỏ hàng) — giữ nguyên vị trí khi chuyển slide.
- **Băng chuyền sản phẩm** (`carousel`): mỗi sản phẩm một slide; sản phẩm chính ở giữa, các sản phẩm khác nhỏ, mờ xung
  quanh, tên + chữ viết tay góc trái, hình thu nhỏ góc phải. Mỗi sản phẩm giữ cùng tên đối tượng nên Morph trượt sản
  phẩm này ra, đưa sản phẩm kế tiếp vào giữa.
- **Bao bì minh họa** vẽ bằng mã (`lib/product_assets.py`): bao phân bón, can nhựa, túi zip (giấy kraft hoặc màu) có ô
  cửa sổ nhìn thấy sản phẩm; thay bằng ảnh tách nền của sản phẩm thật qua `"products"` trong file nội dung.
- Lá bay, hạt phân, lát trái cây sấy, hạt gạo làm họa tiết bay (có bản mờ); sương mù, giấy kem, dải cỏ sinh bằng mã.
- Nội dung mẫu: M06 — phân bón hữu cơ (Công ty CP Công nghệ Môi trường Nông nghiệp Á Châu); M07 — nông sản sấy (HTX
  Heragrain). Tên sản phẩm, thông số và số liệu là **minh họa**, cần thay bằng hồ sơ thật.
- `tools/static_font.py`: tạo file font tĩnh, đặt tên đúng chuẩn Office từ font biến thiên của Google Fonts.

## M08 / M09 — Hồ sơ Doanh nghiệp · Giới thiệu Dịch vụ

Hai mẫu dùng chung bộ dạng slide `lib/layouts_corporate.py` (builder chung `lib/corporate_build.py`), khác phong cách:
**M08** theo video Cotecons (nền xanh hoàng gia phát sáng, biểu tượng vòng tròn 3D có chữ cái đầu thương hiệu, tiêu đề
Lexend Exa rộng, nhãn phần dạng viên thuốc, số chương lớn viền sáng), **M09** theo video Manulife (xanh lá tươi, logo
3 vạch xiên, ảnh khung hình bình hành, tiêu đề hai tầng chữ đậm + dòng phụ màu).

- Dạng slide: bìa, thư ngỏ lãnh đạo (chân dung tách nền + chữ ký), mục lục, chuyển phần, tổng quan + 4 chỉ số, trục thời
  gian so le, sơ đồ tổ chức, 3 trụ cột, danh sách dịch vụ (nền sáng/tối), 3 thẻ dự án / gói dịch vụ, 4 con số lớn,
  ứng dụng số (điện thoại vẽ bằng hình, sửa được), biểu đồ gốc + KPI, bảng gốc, cảm ơn.
- `"brand"` trong file nội dung: `name`, `short`, `initial` (chữ trong biểu tượng vòng sáng), `colors` (ghi đè `dark`,
  `primary`, `light`, `accent`, `bg`… của `THEMES` để theo màu thương hiệu). Nền, biểu tượng, ảnh chuyển phần phủ màu sinh
  bằng `lib/corporate_assets.py`.
- Nội dung mẫu là doanh nghiệp **giả định** ("Kiến Tạo" — xây dựng, "An Tâm Life" — bảo hiểm); tên người, số liệu,
  chứng chỉ là minh họa.

## M10 — Du lịch Đà Nẵng

Theo video du lịch Đà Nẵng: nền giấy xanh đêm, tiêu đề Playfair Display vàng đồng, **đèn trời** bay qua mọi slide (cùng
tên đối tượng nên Morph cho đèn trôi giữa các slide), ảnh **polaroid dán băng keo** với chú thích viết tay, **máy ảnh cổ**
tách nền, **khung ngắm máy quay** (REC, pin, thang phơi sáng, khung lấy nét — dựng bằng hình, sửa được), **cuộn phim**
mục lục, **lịch 12 tháng** theo mùa, **bản đồ đêm** viền bờ biển vàng, đĩa món ăn tròn, **vé lịch trình** kiểu thẻ lên tàu.

- Bản đồ: `python tools/make_map.py --name <ten> --style navy --center lon,lat --span 1.4 --place key:lon,lat ...`, đặt
  `"map": "<ten>"` trong file nội dung và dùng các `key` trong `"pins"` của slide `map_info`.
- Máy ảnh tách nền: `assets/images/cut/dn_<khóa>.png` (`nikon`, `leica`, `polaroid`).
- Một số ảnh mẫu (biển, pháo hoa, cáp treo) chỉ để minh họa, không chụp tại Đà Nẵng — thay bằng ảnh thật khi làm bộ
  slide thực tế; giá vé, giá món ăn, lịch trình cũng là minh họa.

## Bộ slide sân khấu (keynote) — Viện STP

Bộ slide thuyết trình cho lãnh đạo Viện STP (`decks/vien-stp/Vien-STP-Keynote.pptx`), dựng bằng hệ dạng slide riêng
`lib/layouts_keynote.py` + `build_keynote.py`: **sân khấu tối** xanh rêu – lime theo logo STP, chữ một họ **Be Vietnam Pro**
(Black → Thin, `fonts/keynote/`), và **5 khối 3D** (lõi STP, nghiên cứu, đào tạo, truy xuất, IoT) có mặt trên mọi slide
— khi không dùng thì đậu ngoài khung, nên Morph cho các khối bay giữa các bố cục (cụm → hàng → cận cảnh → thẻ → cụm).

- Hình 3D dựng bằng Blender (Cycles, nền trong suốt, cùng một máy ảnh isometric nên ghép thành một cảnh):
  `python tools/render3d/textures.py <thư mục tex>` rồi
  `python tools/render3d/stp_scenes.py all assets/images/build/stp3d 96` → chép sang `assets/images/src/stp3d/`.
  Bộ công cụ `tools/render3d/kit.py` (bệ kính, vật liệu, camera, ánh sáng) dùng lại được cho thương hiệu khác.
- Dạng slide: `cover`, `statement`, `ecosystem`, `chapter`, `detail`, `steps`, `proof`, `device`, `numbers`, `chart`,
  `tiles`, `logos`, `map_offices` (bản đồ có Hoàng Sa, Trường Sa), `offer`, `closing`; chữ `**…**` tô lime.
- Nội dung: `decks/vien-stp/make_keynote.py` → `keynote.json`; dựng:
  `python build_keynote.py --content decks/vien-stp/keynote.json --out decks/vien-stp --name Vien-STP-Keynote`.
- Ảnh thật của Viện chỉ dùng làm minh chứng (lớp đào tạo, phòng thi); giao diện điện thoại truy xuất là dữ liệu demo.

## Bộ slide đào tạo an toàn cảng — DAKO

`decks/dako-cang/DAKO-Dao-tao-an-toan-cang.pptx` (33 slide + 1 slide ẩn ghi nguồn ảnh) dùng cùng lúc làm căn cứ tư vấn
cho Ban Giám đốc cảng, danh mục khóa học để chào bán, và cơ sở lập kế hoạch, báo giá, quản lý chứng nhận. Dựng bằng
`build_cang.py` + `lib/layouts_port.py` (họ M08, biến thể logistics theo video mẫu ngành cảng).

- Giao diện: nền navy (`lib/port_assets.py`), xanh và vàng theo logo DAKO, Be Vietnam Pro cỡ lớn cho trình chiếu, ảnh
  thật khung vàng, thanh điều hướng kiểu website.
- Điều hướng khi trình chiếu:
  - Thanh menu (Về DAKO · Loại cảng · Chứng nhận · Liên hệ) bấm được.
  - Trang danh mục có 5 thẻ loại cảng; bấm vào thẻ để mở trang loại cảng đó.
  - Mỗi trang loại cảng có thẻ 1–5 để chuyển nhanh và nút "‹ Danh mục loại cảng" để quay lại.
  - Ảnh của loại cảng được Morph phóng to từ thẻ ra trang mở đầu rồi thu thành ảnh nhỏ trên các bảng.
- Mỗi loại cảng có:
  - Trang mở đầu: đặc điểm, phân loại theo hoạt động, vị trí cần đào tạo, rủi ro đặc thù.
  - Ba bảng khóa học gốc: ATVSLĐ 6 nhóm · chuyên ngành · hàng nguy hiểm, PCCC, ứng phó. Mỗi dòng gồm tên khóa, đối
    tượng, thời lượng, giấy tờ được cấp và căn cứ pháp lý. Ký hiệu ★ là khóa DAKO tự cấp chứng nhận, ◆ là khóa phối
    hợp với cơ sở được cấp phép.
- Căn cứ pháp lý được rà ngày 11/2026:
  - ATVSLĐ: NĐ 44/2016 (sửa đổi 2018, 2023); TT 06/2020, TT 36/2019.
  - PCCC: Luật PCCC & CNCH 2024, NĐ 105/2025.
  - Sơ cứu: TT 19/2016/TT-BYT.
  - Hóa chất: Luật Hóa chất 2025, NĐ 25/2026.
  - An ninh cảng biển: TT 27/2011 (sửa đổi bởi TT 03/2024).
  - Thủy nội địa: TT 64/2024/TT-BGTVT.
  - Kiểm tra lại trước khi đưa vào hợp đồng.
- Nội dung: `decks/dako-cang/make_content.py` → `content.json`; dựng:
  `python build_cang.py --content decks/dako-cang/content.json --out decks/dako-cang --name DAKO-Dao-tao-an-toan-cang`.
- Đào tạo chứng chỉ vận hành: 2 slide `equipment` liệt kê 12 thiết bị, phương tiện chuyên dùng theo thứ tự ưu tiên (đối tượng học, thời lượng sơ cấp theo TT 79/2026/TT-BGDĐT, chứng chỉ). Bản trong `decks/dako-cang/` là file người dùng đã sửa tay; slide mới được chèn bằng `decks/dako-cang/insert_slides.py` để giữ nguyên các chỉnh sửa đó.
