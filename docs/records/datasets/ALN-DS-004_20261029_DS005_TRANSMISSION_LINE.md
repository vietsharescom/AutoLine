# ALN-DS-004 — DS-005 transmission-line (james-hif1g, Roboflow): dataset ngoài phụ
ID: ALN-DS-004 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Đường dẫn: `data/raw/ds005_transmission_line/` (ngoài git) — `train/ valid/ test/` gốc Roboflow + `manifest_sha256.json`
Dự án: AutoLine (project_id: autoline) | Thẻ gốc LVL: `LVL-DS-005@lvl-v1.5-final` (bản chép: [ALN-REF-004/the_ds_lvl/LVL-DS-005_20261028_TRANSMISSION_LINE_JAMES_HIF1G.md](../references/ALN-REF-004/the_ds_lvl/LVL-DS-005_20261028_TRANSMISSION_LINE_JAMES_HIF1G.md))

| Mục | Giá trị |
|---|---|
| Nguồn (ai cung cấp, URL / email, ngày nhận) | Roboflow `transmission-line.v3i.coco` (theo thẻ LVL-DS-005); bản trên máy `D:\Auto_Label\data\raw\transmission-line.v3i.coco\` (chỉ đọc). Chép 2026-10-29 theo Andy (tin #15 "all") |
| Licence (tệp licence, cho thương mại không) | CC BY 4.0 (thẻ LVL-DS-005, V1 lúc tải) — cho thương mại, phải ghi nguồn; QĐ 8 |
| Công khai / riêng của khách (data_policy) | public |
| Số ảnh / số nhãn / số lớp / đơn vị độc lập | 1.190 tệp / 34.685.369 B · COCO: train 1.038 ảnh / 2.421 box · valid 99 / 256 · test 48 / 121 · nhãn **`Defect`** (1 lớp, không theo chuẩn Hydro) (V0). Ảnh Roboflow có bản tăng mẫu → đơn vị độc lập = ảnh gốc (bỏ đuôi `.rf.<hash>`), chưa đếm |
| sha256 các tệp nhãn chính | 3 tệp `_annotations.coco.json` — trong `manifest_sha256.json` (sha256 tổng `3f78a13d9aa4…`) |
| Dùng cho (FID / EXP) | chưa có — kho gộp v3 (FID d) sau quy đổi |
| Vai trò theo dự án + `usage` trong manifest | phụ: **vẽ lại theo chuẩn** (ứng viên corrosion / discolouration → `other`) rồi mới xét train; **không làm bộ kiểm** (SRS-DATA-007). `usage` = `reference` |
| Nguồn nhập (đường dẫn chỉ đọc + sha256 khớp?) | robocopy → sha256 từng tệp nguồn = đích: 1.190 / 1.190, 0 thiếu, 0 thừa (V0) |
| Ghi chú chất lượng | bỏ cách chia train / valid / test của Roboflow; quy về ảnh gốc + lọc gần trùng trước khi đếm (SRS-DATA-007, QĐ 163 / 165) |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép vào `data/raw/ds005_transmission_line/` + manifest sha256 (Andy tin #15) |
