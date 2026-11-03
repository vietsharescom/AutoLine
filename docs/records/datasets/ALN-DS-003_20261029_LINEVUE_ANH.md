# ALN-DS-003 — LineVue: ảnh khách đích (chỉ ảnh, không nhãn v1.5)
ID: ALN-DS-003 | Version: v0.2 | Status: DRAFT | Date: 2026-11-03
Đường dẫn: `data/raw/linevue/` (ngoài git) — `anomaly/` + `good/` giữ tên gốc + `manifest_sha256.json`
Dự án: AutoLine (project_id: autoline) | Thẻ gốc LVL: `LVL-DS-002@lvl-v1.5-final` (bản chép: [ALN-REF-004/the_ds_lvl/LVL-DS-002_20261017_LINEVUE.md](../references/ALN-REF-004/the_ds_lvl/LVL-DS-002_20261017_LINEVUE.md))

| Mục | Giá trị |
|---|---|
| Nguồn (ai cung cấp, URL / email, ngày nhận) | khách LineVue (robot camera chạy dọc cáp); bản trên máy `D:\LineVue_Label\data\raw\LineVue data\` (LVL đóng băng, chỉ đọc). Chép vào AutoLine 2026-10-29 theo Andy (tin #14 / #15) |
| Licence (tệp licence, cho thương mại không) | riêng của khách; Andy cho toàn quyền dùng (QĐ 36 → 171 → 6): train / dev / test / AI ngoài / GitHub; model giao Kinectrics + khách khác |
| Công khai / riêng của khách (data_policy) | riêng của khách — **ảnh ngoài git** (SRS-NFR-002, AIMS D4) |
| Số ảnh / số nhãn / số lớp / đơn vị độc lập | **2.241 ảnh jpg**, 1.045.858.382 B — thư mục `anomaly` 1.250 · `good` 991 (V0). **Không có nhãn** (nhãn v1.5 không nhập — QĐ 10). Đơn vị độc lập: video / lượt + vết — xác định ở N1 / FID (b) |
| sha256 các tệp nhãn chính | không có nhãn. Manifest: `data/raw/linevue/manifest_sha256.json`, sha256 tổng `3aeea5bf7086…` |
| Dùng cho (FID / EXP) | chưa có — dự kiến N1 thu gọn khung · FID (b) bộ kiểm LineVue vẽ mới · Stage 1 |
| Vai trò theo dự án + `usage` trong manifest | vai trò: **dữ liệu khách đích** — bộ kiểm vẽ mới theo Hydro (validation / test / holdout) + train vẽ mới (SRS-DATA-004 / 012, QĐ 10). `usage` = `reference` (chưa có nhãn chuẩn); vẽ xong theo Hydro → xét `gold` / `train_candidate` theo tệp |
| Nguồn nhập (đường dẫn chỉ đọc + sha256 khớp?) | robocopy → so **sha256 từng tệp nguồn = đích: 2.241 / 2.241, 0 thiếu, 0 thừa** · so **manifest đóng băng LVL** (`manifest_dong_bang_lvl_20261028.json`): 2.241 / 2.241 khớp sha256 (V0) |
| Ghi chú chất lượng | **tên thư mục `good` / `anomaly` không phải đáp án** (SRS-DATA-014; LVL: 90 % ảnh `good` đã vẽ có vết) · 75 % cặp khung liền kề gần trùng (RPT-037 §7.1) → N1 · 3 cỡ dây D1 / D2 / D3 (QĐ 162) · sợi 72–78 px (≈ 2 × Hydro) |

## Bộ nhãn trên ảnh này (AutoLine, Andy vẽ theo chuẩn Hydro — v0.2, CA-028)
Ảnh trong `data/raw/linevue/` vẫn **không có nhãn**; nhãn nằm riêng ở `runs/`, đăng ký `configs/data_sources.yaml` → `bo_nhan` (sha khoá), bảng tự sinh ở [data/DATASET_TABLE.md](../../../data/DATASET_TABLE.md) mục "Bộ nhãn" + `DATASET_TABLE.xlsx` sheet `9_LineVue_bo_nhan`. Không có lớp mold (chuẩn Hydro 7 lớp; mold chỉ có trong nhãn v1.5 LVL — khoá, QĐ 92).
| Bộ | Vai trò | Ảnh / lượt quay | Box (V0 2026-11-03) |
|---|---|---|---|
| Pilot T11 (ALN-044) | train RF-DETR (EXP-021 … 026) — **loại P17 / P19** (cùng cụm gold, QĐ 114) | 25 / 15 | 82: crushed 33 · long scratch 39 · deposit 9 · welded 1 |
| E2 (ALN-135 / 031) | đo giờ vẽ tay (giờ tự báo 20 phút / 10 ảnh, V3 — không có `bam_gio`) | 10 / 10 | 27: crushed 21 · long scratch 5 · deposit 1 · 21 bat_dinh · 2 ảnh không lỗi — khoá `e2_khoa_20261103.json` sha `ba058dad…` |
| Gold E3 (ALN-135) | **gold — không bao giờ train**; cùng lượt quay với pilot (`CUNG_VIDEO_KHAC_KHUNG`) | 20 / 14 | 60: crushed 26 · long scratch 24 · deposit 7 · welded 3 |
Kiểm rò theo cụm khung (gom toàn kho, gap 30, gộp anomaly / good): 20 cụm gold / 97 ảnh kho; ảnh bộ khác trong cụm gold = P19 (E3-02, Δ 45) · P17 (E3-07, Δ 84) → loại khỏi train. `python scripts/data_table.py --check` báo biến động khi có ảnh mới cùng cụm gold chưa loại, sha nhãn đổi, hoặc tệp nhãn khoá chưa đăng ký.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép 2.241 ảnh vào `data/raw/linevue/` + manifest sha256 (Andy tin #14 / #15) |
| v0.2 | 2026-11-03 | Mục bộ nhãn (pilot T11 · E2 · gold E3) + kiểm rò theo cụm (CA-028, QĐ 114) |
