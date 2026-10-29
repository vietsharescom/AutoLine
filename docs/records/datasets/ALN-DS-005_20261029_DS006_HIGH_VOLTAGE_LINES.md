# ALN-DS-005 — DS-006 high-voltage-transmission-lines (Roboflow): dataset ngoài phụ
ID: ALN-DS-005 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Đường dẫn: `data/raw/ds006_high_voltage_lines/` (ngoài git) — `train/ valid/ test/` gốc Roboflow + `manifest_sha256.json`
Dự án: AutoLine (project_id: autoline) | Thẻ gốc LVL: `LVL-DS-006@lvl-v1.5-final` (bản chép: [ALN-REF-004/the_ds_lvl/LVL-DS-006_20261028_HIGH_VOLTAGE_TRANSMISSION_LINES.md](../references/ALN-REF-004/the_ds_lvl/LVL-DS-006_20261028_HIGH_VOLTAGE_TRANSMISSION_LINES.md))

| Mục | Giá trị |
|---|---|
| Nguồn (ai cung cấp, URL / email, ngày nhận) | Roboflow `high-voltage-transmission-lines.v1i.coco` (theo thẻ LVL-DS-006); bản trên máy `D:\Auto_Label\data\raw\high-voltage-transmission-lines.v1i.coco\` (chỉ đọc). Chép 2026-10-29 theo Andy (tin #15 "all") |
| Licence (tệp licence, cho thương mại không) | CC BY 4.0 (thẻ LVL-DS-006, V1 lúc tải) — cho thương mại, phải ghi nguồn; QĐ 8 |
| Công khai / riêng của khách (data_policy) | public |
| Số ảnh / số nhãn / số lớp / đơn vị độc lập | 1.283 tệp / 69.744.903 B · COCO: train 893 ảnh / 622 box · valid 257 / 180 · test 128 / 88 · nhãn `Metal_Cable` · `Moderate_condition_Stains` · `Out_of_use_Cracks` (không theo chuẩn Hydro) (V0) |
| sha256 các tệp nhãn chính | 3 tệp `_annotations.coco.json` — trong `manifest_sha256.json` (sha256 tổng `92e7688b31c5…`) |
| Dùng cho (FID / EXP) | chưa có — kho gộp v3 (FID d) sau quy đổi |
| Vai trò theo dự án + `usage` trong manifest | phụ: nhãn gần cấp ảnh → **vẽ lại nếu thấy vết**; không làm bộ kiểm (SRS-DATA-007). `usage` = `reference` |
| Nguồn nhập (đường dẫn chỉ đọc + sha256 khớp?) | robocopy → sha256 từng tệp nguồn = đích: 1.283 / 1.283, 0 thiếu, 0 thừa (V0) |
| Ghi chú chất lượng | quy đổi nhãn ngoài → Andy xem mẫu trước (SRS-DATA-007, LVL CT-103); bỏ chia Roboflow, quy về ảnh gốc |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép vào `data/raw/ds006_high_voltage_lines/` + manifest sha256 (Andy tin #15) |
