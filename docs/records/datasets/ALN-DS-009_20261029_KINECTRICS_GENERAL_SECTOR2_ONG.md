# ALN-DS-009 — kinectrics_general_sector2 (ăn mòn / nứt ống, có nhãn): CHỈ ĐÁNH GIÁ "lớp mới"
ID: ALN-DS-009 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Đường dẫn: `data/raw/kinectrics_general_sector2/` (ngoài git) — giữ cây gốc + `manifest_sha256.json`
Dự án: AutoLine (project_id: autoline) | Thẻ gốc LVL: không có (QĐ 163 "bộ ống / kim loại — không chép")

| Mục | Giá trị |
|---|---|
| Nguồn (ai cung cấp, URL / email, ngày nhận) | bản trên máy `D:\Auto_Label\data\raw\kinectrics_general_sector2\` (chỉ đọc): `Corrosion_detection-1` · `in-pipe-corrosion-and-cracks-3` · `Pipe-defects-5` · `Pipe-Inspection-1` · `ultimate_crack_check` · `hydro_reference_examples/` (7 ảnh mẫu Hydro, mỗi lớp 1 ảnh có box) + tài liệu yêu cầu dữ liệu Kinectrics. Chép 2026-10-29 (Andy tin #15 "all"; ALN-RPT-002 PL-E.1 Y-15) |
| Licence (tệp licence, cho thương mại không) | theo từng bộ con (Roboflow) — **chưa đọc** (V3); chỉ dùng đánh giá nội bộ |
| Công khai / riêng của khách (data_policy) | public (bộ con Roboflow) — kiểm khi dùng |
| Số ảnh / số nhãn / số lớp / đơn vị độc lập | 2.527 tệp / 211.938.717 B (LVL: ~2.499 ảnh có nhãn, chưa kiểm) |
| sha256 các tệp nhãn chính | trong `manifest_sha256.json` (sha256 tổng `317a8b6ad7ea…`) |
| Dùng cho (FID / EXP) | **EXP-009 lớp mới** (cold start trên lớp model chưa từng thấy, có sẵn đáp án, 0 giờ Andy) · 7 ảnh `hydro_reference_examples/` → tham khảo prompt / class card (FID-008) |
| Vai trò theo dự án + `usage` trong manifest | **`eval_only` — KHÔNG TRAIN** (không phải dây cáp; QĐ 18 chỉ 7 lớp Hydro) |
| Nguồn nhập (đường dẫn chỉ đọc + sha256 khớp?) | robocopy → sha256 từng tệp nguồn = đích 2.527 / 2.527, 0 thiếu / thừa (V0) |
| Ghi chú chất lượng | lớp ống (corrosion / crack) ngoài 7 lớp Hydro → chỉ thử khả năng cold start, không vào kho gộp |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép + manifest sha256 (Y-15) |
