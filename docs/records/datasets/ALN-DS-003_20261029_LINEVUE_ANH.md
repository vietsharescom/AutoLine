# ALN-DS-003 — LineVue: ảnh khách đích (chỉ ảnh, không nhãn v1.5)
ID: ALN-DS-003 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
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

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép 2.241 ảnh vào `data/raw/linevue/` + manifest sha256 (Andy tin #14 / #15) |
