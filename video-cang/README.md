# Video DAKO – Hồ sơ năng lực & khoá huấn luyện ATVSLĐ cho doanh nghiệp cảng

Thành phẩm (thư mục gốc repo): **`DAKO_Huan-luyen-ATVSLD-doanh-nghiep-cang_1080p.mp4`** – 1920×1080, 30fps,
animation SVG kết hợp ảnh thật trong hồ sơ năng lực, thuyết minh giọng nữ, nhạc nền và tiếng động hiện trường tự tổng hợp,
dưới 30 MB.

Nội dung theo hồ sơ *DAKO-Dao-tao-an-toan-cang.pptx* (32 trang): giới thiệu DAKO, pháp lý, 6 trụ cột pháp lý,
5 loại hình cảng và danh mục khoá học, 6 nhóm ATVSLĐ, ma trận đào tạo, giấy tờ được cấp, quy trình 5 bước,
thực hành hiện trường, hệ thống văn phòng.

| Cảnh | Nội dung | Giọng đọc |
|---|---|---|
| 1 · Mở đầu | Cảng container về đêm: cẩu bờ nhấc container, xe đầu kéo, sóng | trầm, gợi mở |
| 2 · Nguy cơ | “Chỉ một phút lơ là…” → 6 tai nạn: đứt cáp rơi tải, xe nâng – đầu kéo, ngã cao khi bảo trì cẩu, rơi xuống nước khi buộc dây tàu, cháy nổ hàng nguy hiểm, khí độc trong hầm hàng | dồn dập (tốc độ 1.1) |
| 3 · Luật | Ảnh thực tế 6 nguy cơ → Luật ATVSLĐ 2015 Điều 14: huấn luyện khi tuyển dụng, trước khi giao việc, định kỳ; thiếu huấn luyện là vi phạm | dứt khoát |
| 4 · DAKO | Logo DAKO trên nền cảng lúc hoàng hôn | đầm ấm (0.88) |
| 5 · Hồ sơ năng lực | 2016 · 3 văn phòng · 6/6 nhóm · 5 loại cảng; 4 năng lực; ảnh thực hành | đầm ấm, uy tín (0.92) |
| 6 · Pháp lý | Giấy phép, mã số DN, ngành nghề 7490/8559/8299; 6 trụ cột pháp lý | 0.92 |
| 7 · 5 loại cảng | Cảng biển, thuỷ nội địa, cảng cạn ICD, chuyên dùng, cảng cá – khoá học & thời lượng | 0.98 |
| 8 · 6 nhóm | Nhóm 1–6, thời lượng tối thiểu, giấy tờ được cấp | 0.9 |
| 9 · Ma trận | Ma trận vị trí × khoá học (ví dụ cảng container) → kế hoạch, báo giá, quản lý chứng nhận | 0.92 |
| 10 · Giấy tờ | GCN, Thẻ an toàn, sổ theo dõi (mẫu thật), nhắc tái huấn luyện trước 30 ngày | 0.92 |
| 11 · Quy trình | 5 bước + hồ sơ bàn giao | 0.92 |
| 12 · Hiện trường | 8 ảnh thực hành | 0.98 |
| 13 · Kết | Bản đồ 3 văn phòng, hotline, email; “An toàn hôm nay – phát triển bền vững ngày mai” | 0.88 |

## Kỹ thuật

- `art.js`: hình vẽ SVG (cảng container, cẩu bờ STS có xe con và khung cẩu chuyển động, tàu, cổng trục bãi, xe đầu kéo,
  xe nâng, công nhân có khớp tay chân, biển hàng nguy hiểm…), hạt trên canvas (tia lửa, nước bắn, khí độc, nổ, bụi).
- `main.js`: 13 cảnh trên một GSAP timeline dừng sẵn; render tất định qua `window.__seek(t)`; chuyển cảnh bằng dải
  xanh – vàng màu thương hiệu.
- `narration.json`: lời đọc (`say` viết theo cách đọc: DAKO → Đa Cô, NH₃ → a mô ni ắc), phụ đề (`sub`), tốc độ từng câu.
- `synth.py`: nhạc nền + tiếng động tự tổng hợp; phần nguy cơ có nhịp dồn và nhịp tim, vào nhạc chính đúng lúc logo DAKO xuất hiện.

## Dựng lại

```bash
cd video-cang
npm install gsap@3 lucide-static @fontsource/be-vietnam-pro @fontsource/jetbrains-mono playwright
pip install "sherpa-onnx<2" numpy scipy          # sherpa-onnx 2.x bỏ espeak-ng nên không đọc được giọng Piper
VOICE_DIR=…/vits-piper-vi_VN-vais1000-medium ./build.sh      # hoặc SKIP_TTS=1 ./build.sh
```

Chromium: `render.js` dùng `CHROME` (mặc định `/opt/pw-browsers/chromium`).
