# ALN-REF-004 — Dataset + ground truth chuẩn Hydro (LVL-RPT-037, LVL-RPT-036, thẻ LVL-DS-001…007, bằng chứng kiểm kê)
ID: ALN-REF-004 | Version: v1.4 | Status: DONE | Date: 2026-10-29
Nguồn: LVL-RPT-037 v0.4 **DRAFT** · LVL-RPT-036 v0.9 **DRAFT** · thẻ LVL-DS-001…007 · `kiem_ke_dataset_20261028.json` + `bang_chung_xoa_data_raw/` (LVL-RPT-040) — chép nguyên byte | Độ tin cậy: số đo V0 tại LVL; đề xuất trong RPT-036 / 037 là DRAFT — AutoLine chốt lại khi dùng | Thẻ: dataset, ground truth, kho gộp, chuẩn hoá
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (3–5 dòng điều cần nhớ)
- **RPT-037 (DRAFT, cơ sở QĐ 168 / 169):** thuật ngữ chuẩn → ground truth → train / validation / test (**gold = validation + test, không train**) · bảng dataset · ground truth 7 lớp · **chấm lại LineVue 4 đợt A–D** (A = VALID 15 + GT3 24 = 39 ảnh) · **kho gộp có phiên bản v1–v4** · thu gọn khung trước khi chấm.
- **RPT-036 (DRAFT, cơ sở QĐ 162 / 165):** so sánh Hydro / LineVue, **chuẩn hoá S1–S5** (xoay dọc · cắt dải + lề · sợi = 48 px · nền · metadata), mọi đường kính dây.
- **Thẻ LVL-DS-001…007:** nguồn, licence, số ảnh, nơi còn (đã cập nhật sau dọn ổ 28/10) — **căn cứ viết thẻ ALN-DS mới ở A2, không dùng làm thẻ AutoLine**.
- **Bằng chứng:** sha256 zip + nhãn + tên / cỡ từng tệp lúc chép DS-003 / 004 / Hydro / DS-006 → kiểm lại khi tải lại Roboflow hoặc nhập (AIMS §13.2 D1).
- Hình (`figs/`) của RPT-036 / 037 **không chép** — liên kết ảnh trong README trỏ LVL.

## 2. Dùng cho
SRS-DATA-004, 005, 006, 007, 008, 010, 011 · A2 (thẻ ALN-DS + manifest `usage`) · N2.

## 3. Nội dung (tệp gốc trong ALN-REF-004/, chép nguyên byte 2026-10-29)
| Tệp (trong thư mục REF) | Nguồn LVL (`D:\LineVue_Label\…`) | sha256 | Bytes |
|---|---|---|---|
| `LVL-RPT-037_README.md` | `docs/records/reports/LVL-RPT-037_20261028_DATASET_GROUND_TRUTH_LINEVUE_NEW_CHUAN_HYDRO/README.md` | `832698d953fcac10200772e79981c8c18de50568111d0d8daa5850b83c4bb64b` | 25870 |
| `LVL-RPT-036_README.md` | `docs/records/reports/LVL-RPT-036_20261027_SO_SANH_DATASET_HYDRO_LINEVUE_KE_HOACH_HUAN_LUYEN/README.md` | `5b6dfb7b0d989471e11e9b35ac3d2fc550a2e6217a11b8c8086e32139169a30c` | 87090 |
| `the_ds_lvl/LVL-DS-001_20261011_HYDRO_CABLEINSPECT_AD.md` | `docs/records/datasets/LVL-DS-001_20261011_HYDRO_CABLEINSPECT_AD.md` | `a6b9431c7009b441558f55d4cdc0deb4f91e1577af82b5dde26652a0e485b0bf` | 6182 |
| `the_ds_lvl/LVL-DS-002_20261017_LINEVUE.md` | `docs/records/datasets/LVL-DS-002_20261017_LINEVUE.md` | `e850175f2e8d0605b78b56fc25ff55312f9525e117b309d625bec07b5d22dba0` | 20424 |
| `the_ds_lvl/LVL-DS-003_20261028_RF100_CABLE_DAMAGE.md` | `docs/records/datasets/LVL-DS-003_20261028_RF100_CABLE_DAMAGE.md` | `15e4f4974371ebe5a266cd133fb821db5926c1d2b741ab43241d11c524867401` | 3289 |
| `the_ds_lvl/LVL-DS-004_20261028_CABLE_DAMAGE_ALGO.md` | `docs/records/datasets/LVL-DS-004_20261028_CABLE_DAMAGE_ALGO.md` | `e77da27a6f9bb33fd14caec1030b4d57c167472c62c6db3771051376373ed5d0` | 2822 |
| `the_ds_lvl/LVL-DS-005_20261028_TRANSMISSION_LINE_JAMES_HIF1G.md` | `docs/records/datasets/LVL-DS-005_20261028_TRANSMISSION_LINE_JAMES_HIF1G.md` | `c23e1eb1d2ed4a0710aed9eafff56347e3004562e554dd550ee0a193dcb65253` | 2275 |
| `the_ds_lvl/LVL-DS-006_20261028_HIGH_VOLTAGE_TRANSMISSION_LINES.md` | `docs/records/datasets/LVL-DS-006_20261028_HIGH_VOLTAGE_TRANSMISSION_LINES.md` | `1113bd371e0cfeb10f3471f2cf6477f543c8167798dfabd09632aeceb03d4d1a` | 2963 |
| `the_ds_lvl/LVL-DS-007_20261028_MPCD_MULTICABLE_DRONE.md` | `docs/records/datasets/LVL-DS-007_20261028_MPCD_MULTICABLE_DRONE.md` | `1fd00b90e6924e73085942fcfed7070c90737f9f8cb6f86bba137ac79bd0a35e` | 2614 |
| `bang_chung/kiem_ke_dataset_20261028.json` | `docs/records/reports/LVL-RPT-040_20261028_PHUONG_AN_AUTOLINE_LAM_MOI/kiem_ke_dataset_20261028.json` | `1d1f11d9a59ae434207da6dee502ec7b8a6652562cc67865b5fc31878168bbcb` | 1996 |
| `bang_chung/bang_chung_xoa_data_raw/cable_damage_algo_sha256_luc_chep.json` | `docs/records/reports/LVL-RPT-040_20261028_PHUONG_AN_AUTOLINE_LAM_MOI/bang_chung_xoa_data_raw/cable_damage_algo_sha256_luc_chep.json` | `b189590b6f65cf8dd9ecfd5887fd681ce83ba4b04eb785827cf0ae5245bea974` | 187478 |
| `bang_chung/bang_chung_xoa_data_raw/cableinspect_ad_sha256_luc_chep.json` | `docs/records/reports/LVL-RPT-040_20261028_PHUONG_AN_AUTOLINE_LAM_MOI/bang_chung_xoa_data_raw/cableinspect_ad_sha256_luc_chep.json` | `97c65bb22bbca1c2df07631616b0a6e510a9483c1fbf68cc4ee34117e602285f` | 279024 |
| `bang_chung/bang_chung_xoa_data_raw/ds006_sha256.json` | `docs/records/reports/LVL-RPT-040_20261028_PHUONG_AN_AUTOLINE_LAM_MOI/bang_chung_xoa_data_raw/ds006_sha256.json` | `69bd0098a17afe50834a9df26c078592e4af8517fc061491658227a19ed7048c` | 168010 |
| `bang_chung/bang_chung_xoa_data_raw/hydro_lvl_vs_auto_label.json` | `docs/records/reports/LVL-RPT-040_20261028_PHUONG_AN_AUTOLINE_LAM_MOI/bang_chung_xoa_data_raw/hydro_lvl_vs_auto_label.json` | `ea30565ddf26464c4aefc42cf8918b7c5f68bd3fda1ce357387ac5f5fb79dec4` | 578 |
| `bang_chung/bang_chung_xoa_data_raw/rf100_cable_damage_sha256_luc_chep.json` | `docs/records/reports/LVL-RPT-040_20261028_PHUONG_AN_AUTOLINE_LAM_MOI/bang_chung_xoa_data_raw/rf100_cable_damage_sha256_luc_chep.json` | `3ed83283868f717f6ca3445ca327a4e048d3a8d60a3fe7f1e367eb2aa4e40a40` | 119255 |

## 4. Điểm đã thay khi dùng (đọc TRƯỚC khi dùng LVL-RPT-037 / RPT-036)
Tệp trong `ALN-REF-004/` là **bản chép nguyên byte** của LVL ngày 28/10 — **không sửa** (sha256 §3). Những chỗ dưới đây đã bị quyết định sau thay; dùng cột "Hiện hành". Bản GPT viết gọn RPT-037 (`D:\LineVue_Label\docs\records\Andy_Note\LVL-RPT-037_v0.4_DRAFT.docx`, 29/10 — chuyển từ gốc LVL theo Andy LVL #2258, sha256 `5EC49AFA…BB66`) cùng nội dung, cũng lỗi thời ở các điểm này (LVL #2255).
| # | RPT-037 v0.4 ghi | Hiện hành (AutoLine) |
|---|---|---|
| 1 | "linevue_new" | **AutoLine**, `project_id: autoline` (QĐ 170 sửa lần 3) |
| 2 | Tên lớp theo trang web Hydro (melted strands · crushing · twisted / bent · deposits · broken / spaced strands · long scratch) | **`class_id` = nhãn gốc chuyên gia trong `cable_*.json`**: `bent strand` · `broken strand` · `crushed` · `deposit` · `long scratch` · `spaced strand` · `welded strand`; tên web chỉ là bảng đối chiếu (QĐ 2, SRS-DATA-001) |
| 3 | `other` "rất ít, cấp ảnh" | `other` **không tính chỉ số chính**, báo riêng (QĐ 2) |
| 4 | §1 / §8: đề xuất "chờ Andy duyệt (dự kiến QĐ 169)" | QĐ 169 = chỉ thu gọn khung video; đã chốt thêm: QĐ 2 (lớp) · QĐ 4 (gộp train, SRS-DATA-013) · QĐ 5 (pipeline C có điều kiện) · QĐ 6 (giao model LineVue + bộ test độc lập) |
| 5 | §2.2 / §5: gold = validation + test; "James có tách thi thử / thi thật không" còn mở | Gold chia **validation / test / holdout bàn giao chạy một lần** (QĐ 6, SRS-CS-002, **SRS-CS-009**, ACC-05); `handover50` LVL là v1.5 — không dùng lại khi chưa chấm theo Hydro (SRS-NFR-006). Câu hỏi James vẫn gửi (PA-004 / K10) |
| 6 | §3 ghi chú (2): `data/raw/` đổi lạ — cần xác nhận đường dẫn DS-005 / 006 / 007 | Đã rõ (LVL-RPT-041 §4): Hydro / DS-005 / DS-006 chỉ còn ở `D:\Auto_Label\data\raw` (cấm xoá) · DS-003 / 004 phải **tải lại** Roboflow · DS-007 không tìm thấy, chưa dùng (SRS-DATA-013 c) |
| 7 | Wire Rope "chép về (tạm giữ)" | **Không có** trong `D:\LineVue_Label\data\raw` (V0 2026-10-29) → nhập ở A2 nếu Andy duyệt nguồn (QĐ 165) |
| 8 | Licence Hydro: "Kinectrics có giấy phép (QĐ 161)" | + **QĐ 3**: văn bản do Kinectrics lưu, bằng chứng = lời Andy (V1); model có Hydro giao Kinectrics, khách khác hỏi Andy; model chỉ trên LineVue giao được cả khách khác (QĐ 6) |
| 9 | Truy vết `SRS-ST2-001` / `SRS-ST2-005` | Mã SRS của **LVL**; AutoLine: SRS-S2-001 (train trên nhãn đã kiểm) · SRS-S2-004 (giữ nếu tốt hơn trên test) |
| 10 | §5 bộ kiểm VALID / GT3 / I-gold / handover50 + §6 chấm lại 4 đợt A–D từ nhãn v1.5 | **Bỏ (QĐ 10):** gold chính = Hydro chia lại; LineVue vẽ **mới** theo chuẩn Hydro (bộ kiểm + train), không dựa v1.5 |

Còn nguyên giá trị (dùng được): luật §2.3 (1–8) · §3.1 thư mục good / anomaly không phải đáp án · ~~§6 kế hoạch chấm lại 4 đợt A–D~~ (QĐ 10) · §6.3 4 kết quả cho box mold / deposit · ~~luật "quá nhẹ" A / B / C~~ → **không dùng** (QĐ 9: chỉ theo Hydro S1, OPN-06 đóng) · §7 kho gộp v1–v4 (cần FID) · §7.1 thu gọn khung (QĐ 169).

## 5. Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.4 | 2026-10-29 | §4 + điểm 10 (QĐ 10 gold Hydro, LineVue vẽ mới) |
| v1.3 | 2026-10-29 | §4 luật "quá nhẹ" → QĐ 9 (Andy LVL #2270) |
| v1.2 | 2026-10-29 | Đường dẫn bản GPT RPT-037 đổi sang `Andy_Note/` (Andy LVL #2261 "(b)") |
| v1.1 | 2026-10-29 | Phiên Claude LVL (QĐ 172 / 173, Andy LVL #2256 "vào autoline sửa luôn"): thêm §4 "Điểm đã thay khi dùng" (9 điểm) — giải quyết rà soát H3 / H6 |
| v1.0 | 2026-10-29 | Tạo — chép nguyên byte RPT-037 / 036 + thẻ DS + bằng chứng (ALN #5) |
