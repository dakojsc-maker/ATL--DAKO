# Bản skill in-the-atld-dako cho TT 27/2026/TT-BNV (dùng từ 01/01/2027)

Bản này **chưa tải lên plugin/skill** và **chưa sửa Drive**. Anh tải lên trước hay sau 01/01/2027 đều được: khóa ký trước 01/01/2027 ra giống hệt bản hiện hành.

## Mốc áp dụng (theo ngày ký)
- **Ký trước 01/01/2027** (vd kết thúc 29/12/2026, ký 31/12/2026): làm như cũ, danh mục TT 06/2020.
- **Học trong năm 2026, ký từ 01/01/2027** (vd kết thúc 31/12/2026, ký 04/01/2027): nội dung thẻ nhóm 3 theo TT 27; Kế hoạch có nhóm 3 và QĐ nhóm 3 có căn cứ TT 27. Không xét định kỳ, không thêm dòng xám.
- **Ngày học đầu tiên từ 01/01/2027:** áp dụng đủ, kể cả lần đầu / định kỳ.

## Tải lên
Plugin → In the atld dako → Tải lên phiên bản mới → chọn `in-the-atld-dako.skill`. Không giải nén file này.

## Có gì mới (chi tiết ở SKILL.md, mục 3b)
- **Nội dung in lên thẻ nhóm 3** theo danh mục 31 công việc của TT 27/2026/TT-BNV.
  - Học viên ghi thiếu, ghi không rõ hoặc để trống thì em tự xác định bằng `scripts/dako_noi_dung_n3.py`.
  - Kết quả ghi vào sheet "Nội dung huấn luyện" của Excel cần xác nhận.
- **Huấn luyện lần đầu / định kỳ.** Định kỳ học ít nhất 50% thời gian lần đầu. Riêng nhóm 3 định kỳ học 12 giờ = 3 buổi.
  - Em tự xếp lịch học, làm DS điểm danh, Kế hoạch và QĐ/DS hoàn thành cho học viên định kỳ.
  - Danh sách không ghi lần đầu hay định kỳ thì làm lần đầu như cũ.
- **Căn cứ TT 27/2026/TT-BNV** được thêm vào Kế hoạch có nhóm 3 và QĐ hoàn thành nhóm 3, khi ký từ 01/01/2027.
- **Khi không có học viên định kỳ:** mọi công cụ cho kết quả giống hệt bản hiện hành (đã so từng byte).
  - Ngoại lệ: lớp có nhóm 3 ký từ 2027 có thêm dòng căn cứ TT 27.

## Sau khi tải lên
Phiên làm việc đầu tiên sẽ đồng bộ bản dự phòng trên Drive (mục 3b E). Việc này gồm:
- Cập nhật 7 script đã sửa.
- Thêm `dako_noi_dung_n3.py`.
- Thay `dako_qd_hoan_thanh.js` bằng bản trong `drive_moi/`.

## mau_xem_truoc/
Bộ hồ sơ mẫu của một khóa thử, dữ liệu giả. Khóa có nhóm 1 và nhóm 3 lần đầu, cùng nhóm 3, 4, 6 định kỳ, học từ 14 đến 22/01/2027. Gồm:
- Kế hoạch tổ chức lớp.
- DS điểm danh (sheet định kỳ).
- QĐ + DS hoàn thành nhóm 3 (có căn cứ TT 27, có dòng định kỳ).
