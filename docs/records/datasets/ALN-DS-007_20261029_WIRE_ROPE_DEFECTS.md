# ALN-DS-007 — Wire Rope Defects (Roboflow, cáp thép): dataset ngoài phụ, trọng số thấp
ID: ALN-DS-007 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Đường dẫn: `data/raw/wire_rope/` (ngoài git) — `train/ valid/ test/` gốc + `manifest_sha256.json`
Dự án: AutoLine (project_id: autoline) | Thẻ gốc LVL: chưa có (LVL dự kiến DS-008; LVL-RPT-036 §10.7)

| Mục | Giá trị |
|---|---|
| Nguồn (ai cung cấp, URL / email, ngày nhận) | Roboflow `Wire Rope Defects.v1i.coco`; bản trên máy `D:\Auto_Label\data\raw\Wire Rope Defects.v1i.coco\` (chỉ đọc). Chép 2026-10-29 (Andy tin #15 "all"; ALN-RPT-002 PL-E.1 Y-13 — trước đó ghi sai "không có trên máy", CA-002) |
| Licence (tệp licence, cho thương mại không) | MIT (LVL-RPT-036, V1 lúc khảo sát); QĐ 8 |
| Công khai / riêng của khách (data_policy) | public |
| Số ảnh / số nhãn / số lớp / đơn vị độc lập | 16.529 tệp / 1.066.515.401 B · COCO: train 12.978 ảnh / 20.038 box · valid 2.654 / 3.931 · test 892 / 1.355 · lớp `bird_caging` · `broken_wire` · `kink` · `mechanical_damage` · `unknown_defect` · `wear` (**không theo chuẩn Hydro**) · README Roboflow: "No image augmentation techniques were applied" (V0). LVL: 46 % gần trùng → lọc trước |
| sha256 các tệp nhãn chính | 3 `_annotations.coco.json` trong `manifest_sha256.json` (sha256 tổng `a77bb7fc828a…`) |
| Dùng cho (FID / EXP) | chưa — kho gộp (FID-004 / 011) **chỉ khi cần** (nguồn tuỳ chọn) |
| Vai trò theo dự án + `usage` trong manifest | phụ, **trọng số thấp**, **cáp thép** (cẩu) — chỉ phần quy được về 7 lớp Hydro sau vẽ lại / quy đổi (vd `broken_wire` → `broken strand`, Andy xem mẫu trước — SRS-DATA-007); không làm bộ kiểm. `usage` = `reference` |
| Nguồn nhập (đường dẫn chỉ đọc + sha256 khớp?) | robocopy → sha256 từng tệp nguồn = đích 16.529 / 16.529, 0 thiếu / thừa (V0) |
| Ghi chú chất lượng | nhiễu muối tiêu, 46 % gần trùng (LVL-RPT-036, V1) → lọc gần trùng + quy về ảnh gốc (QĐ 165) |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép + manifest sha256 (Y-13, CA-002) |
