# ALN-DS-002 — Hydro-Québec CableInspect-AD: chuẩn nhãn + gold chính + train chính
ID: ALN-DS-002 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Đường dẫn: `data/raw/cableinspect_ad/` (ngoài git) — giữ nguyên cây gốc `Cable_1/2/3/…` + 6 tệp nhãn + `license.txt` + `readme.txt` + `manifest_sha256.json`
Dự án: AutoLine (project_id: autoline) | Thẻ gốc LVL: `LVL-DS-001@lvl-v1.5-final` (bản chép: [ALN-REF-004/the_ds_lvl/LVL-DS-001_20261011_HYDRO_CABLEINSPECT_AD.md](../references/ALN-REF-004/the_ds_lvl/LVL-DS-001_20261011_HYDRO_CABLEINSPECT_AD.md))

| Mục | Giá trị |
|---|---|
| Nguồn (ai cung cấp, URL / email, ngày nhận) | Hydro-Québec, dataset CableInspect-AD (bài báo NeurIPS 2024 — ALN-REF-007); bản trên máy `D:\Auto_Label\data\raw\CableInspect-AD\` (bản duy nhất, chỉ đọc). Chép vào AutoLine 2026-10-29 theo Andy (tin #14 "đưa về nhớ kiểm tra đủ không để thiếu" · #15 "đồng ý làm riêng chủ động all") |
| Licence (tệp licence, cho thương mại không) | `license.txt` CC BY-NC-SA 4.0 + giấy phép riêng Kinectrics (QĐ 3, văn bản chưa đọc); được dùng train / đánh giá / giao khách (QĐ 161, 8) — **giữ nghĩa vụ ghi nguồn Hydro-Québec** (SRS-NFR-001) |
| Công khai / riêng của khách (data_policy) | public (bản công khai Hydro) |
| Số ảnh / số nhãn / số lớp / đơn vị độc lập | **4.798 khung PNG** (Cable_1 2.054 · Cable_2 1.567 · Cable_3 1.177 tệp kể cả mask) · 4.806 tệp / 12.979.803.676 B · **2.639 khung có box, 2.159 khung sạch** · 7 lớp · **193 vết** (cáp, `anomaly_id`) — box / vết: spaced strand 1.309 / 81 · deposit 610 / 39 · broken strand 580 / 31 · crushed 399 / 29 · long scratch 515 / 24 · welded strand 288 / 17 · bent strand 163 / 15 (V0 2026-10-29; tổng vết theo lớp 236 > 193 → một mã vết có thể mang nhiều lớp — xử lý trong FID (a)) |
| sha256 các tệp nhãn chính | `cable_1.json` `600cb93f…` · `cable_2.json` `f6426cae…` · `cable_3.json` `fb7479fb…` · `cable_1_seg.json` `4059da6a…` · `cable_2_seg.json` `4812025f…` · `cable_3_seg.json` `349b1b33…` (đầy đủ trong manifest). Manifest: `data/raw/cableinspect_ad/manifest_sha256.json`, sha256 tổng `d82d13b09106…` |
| Dùng cho (FID / EXP) | chưa có — dự kiến FID (a) chia gold Hydro · A4 bộ lớp · N1 thu gọn khung · kho gộp v1 (FID d) |
| Vai trò theo dự án + `usage` trong manifest | vai trò: **chuẩn nhãn (định nghĩa lớp + ảnh mẫu) + gold chính + train chính** (SRS-DATA-001, CS-002, QĐ 10). `usage` **tạm** = `define_class`, `reference` — **chưa** `gold` / `train_candidate` vì chưa chia; FID (a) gán theo từng tệp (gold không bao giờ train — SRS-CS-003) |
| Nguồn nhập (đường dẫn chỉ đọc + sha256 khớp?) | robocopy (chép, không di chuyển) → so **sha256 từng tệp nguồn = đích: 4.806 / 4.806, 0 thiếu, 0 thừa** · so bằng chứng LVL 11/10 (`ALN-REF-004/bang_chung/bang_chung_xoa_data_raw/cableinspect_ad_sha256_luc_chep.json`): 4.798 / 4.798 ảnh đúng cỡ, 6 / 6 tệp nhãn khớp sha256 (V0). Bằng chứng cũ chỉ có **cỡ** ảnh, chưa có sha256 ảnh → manifest này là bản sha256 đầy đủ đầu tiên |
| Ghi chú chất lượng | khung video lặp: 12–17 khung / vết (RPT-037 §7.1) → thu gọn khung (N1) trước khi chia / đếm · 3 video / mặt cáp, gộp 2 mặt A / B khi chia (CT-005) · **dải xanh** ở đáy ảnh (băng đánh dấu) → che / cắt khi gộp với LineVue (CT-007) · nhãn chuyên gia có nhiễu box / mức (ALN-REF-007 §3.2, ALN-REF-008 BH-L6) · nhãn Hydro chỉ đọc (SRS-DATA-002) |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép 4.806 tệp vào `data/raw/cableinspect_ad/` + manifest sha256 (Andy tin #14 / #15) |
