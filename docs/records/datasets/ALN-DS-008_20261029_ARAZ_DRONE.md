# ALN-DS-008 — araz (drone, `broken_cable`, Roboflow YOLOv5): ứng viên thay DS-007 drone
ID: ALN-DS-008 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Đường dẫn: `data/raw/araz/` (ngoài git) — `train/ valid/ test/` gốc + `manifest_sha256.json`
Dự án: AutoLine (project_id: autoline) | Thẻ gốc LVL: không có (LVL-RPT-036 §10 khảo sát; QĐ 163 "không chép — miền xa / drone")

| Mục | Giá trị |
|---|---|
| Nguồn (ai cung cấp, URL / email, ngày nhận) | Roboflow `araz.v1i.yolov5pytorch`; bản trên máy `D:\Auto_Label\data\raw\araz.v1i.yolov5pytorch\` (chỉ đọc). Chép 2026-10-29 (Andy tin #15 "all"; ALN-RPT-002 PL-E.1 Y-14) |
| Licence (tệp licence, cho thương mại không) | theo trang Roboflow — **chưa đọc licence** (V3); QĐ 8 duyệt dùng; kiểm trước khi train |
| Công khai / riêng của khách (data_policy) | public |
| Số ảnh / số nhãn / số lớp / đơn vị độc lập | 3.963 tệp / 180.525.256 B (ảnh + nhãn YOLO) · nhãn `broken_cable` (LVL-RPT-036, V1) · ~1.676 ảnh gốc (LVL, chưa kiểm) |
| sha256 các tệp nhãn chính | trong `manifest_sha256.json` (sha256 tổng `194624c4db48…`) |
| Dùng cho (FID / EXP) | chưa — ứng viên thay DS-007 (OPN-05) cho SRS-DATA-006 "mọi loại dây"; train chỉ qua EXP sau |
| Vai trò theo dự án + `usage` trong manifest | ứng viên, **miền xa (drone)**; chỉ phần quy được về 7 lớp Hydro; `usage` = `reference` |
| Nguồn nhập (đường dẫn chỉ đọc + sha256 khớp?) | robocopy → sha256 từng tệp nguồn = đích 3.963 / 3.963, 0 thiếu / thừa (V0) |
| Ghi chú chất lượng | miền nhìn từ xa, khác camera chạy dọc cáp → cỡ sợi rất nhỏ (QĐ 14: ảnh không đo được sợi / phóng quá ×N xử lý riêng) |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép + manifest sha256 (Y-14) |
