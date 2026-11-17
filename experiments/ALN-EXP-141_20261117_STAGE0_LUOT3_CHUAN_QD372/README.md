# ALN-EXP-141 — Stage 0 lượt 3 (PILOT): chạy toàn chuỗi LineVue với Technical Specification đọc từ Sổ trên 20 ảnh mới — Andy review trên màn hình, đo 6 chỉ tiêu + công người
ID: ALN-EXP-141 | Version: v0.3 | Status: APPROVED (QĐ 378 — Andy Tin #2307 "duyệt EXP-141") | Date: 2026-11-17
Truy vết: SRS-KT-004 (đặc tính theo feature_id + trạng thái 7 bậc) · SRS-KT-006 (Decision Policy, mức tự động) · TASK v0.2 §8 **T52** (QĐ 375) · **QĐ 377** (duyệt tổng hợp tư vấn CONS-077 v0.3 §4b + D1–D6) · QĐ 372 (chuẩn khoá) · QĐ 374 / 376 (chỉ LineVue · 3 lớp + OTHER) · QĐ 311 (nháp B, không xoá box) · QĐ 315 (7 bước cold start) · Andy Tin #2255 / #2299 / #2301
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` (ALN-DS-003 LineVue qua registry + kiểm sha; nhãn ra = `CA-LV-x141`, chặn train) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 ngưỡng "là lỗi" · DT20 / DT06 đặc tính · DT21 / DT03 định nghĩa lớp · **DT00b bảng tổng** YAML ↔ code)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-141/` + `runs/STAGE1/lo_X141/` | Train: **KHÔNG** | Chi phí: **0 USD** (GPT tắt), GPU RTX 2060

**Kết quả cũ đã tra (CA-054):** ALN-RPT-049 §6–§8 (QĐ 372 lô 2: bắt 27 / 32 · nhầm 23 / 86, mức đoán bừa 73 %, chọn + chấm trên cùng lô → lạc quan) · EXP-113 lô 1 / 2 (83 % là vết thật · 27 % lỗi chuẩn khách · 47 / 34,9 s / ảnh · cờ "nghi nặng" 40 % vs 25 %) · EXP-119 (recall nháp R@0,3 0,53 / 0,52) · EXP-138 (gọi lớp: DINOv2 0,669 · + 17 chỉ tiêu 0,696 · chỉ 17 chỉ tiêu 0,699, bỏ-1-video) · EXP-134 (GPT KHÔNG ĐẠT) · EXP-140 v0.5 (917 ảnh đã đo) · ALN-RPT-053 + Sổ DT00b (10 ngưỡng viết cứng · 3 tham số ẩn) · tư vấn [CONS-077 tổng hợp v0.3](../../docs/records/consultations/ALN-CONS-077_20261117_CONSULTATION_REPORT_TONG_HOP_DANH_GIA_DAC_TINH_STAGE0.md) (Grok + GPT). Chưa có lần nào chạy đủ chuỗi đặc tả hiện hành trên ảnh mới → thử nghiệm này.

---

## 0. Câu hỏi (Andy Tin #2299)
Chạy toàn chuỗi (nháp B → tách vết → đo đặc tính → gọi lớp → cờ "là lỗi" → ABRASION vùng) **đọc ngưỡng từ Sổ** trên 20 ảnh LineVue chưa ai chấm box:
1. **6 chỉ tiêu đạt mức nào** (bảng §4)?
2. **Cờ của máy đúng thế nào** — cờ đỏ gom được bao nhiêu lỗi, trên bao nhiêu box?
3. **Công người** bao nhiêu giây / ảnh — thấy ngay trên màn hình review?
4. So **có / không đặc tính** trên cùng box (máy tự tính, Andy không chấm thêm).

**Đây là PILOT (PILOT_X141), không phải nghiệm thu.** Nghiệm thu good enough cần Gold v2 trên video mới (T45, QĐ 322) — chưa có → NOT EVALUABLE.

## 1. Gold nào đánh giá?
**Technical Specification KHÔNG dùng làm thước chấm** — nó là cái đang bị kiểm (máy tự chấm theo luật của chính nó thì luôn "đúng"). **Không dùng Gold.** Thước = **Andy chấm từng box** trên chính lô này (nhãn `CA-LV-x141`, chặn train, giống CA-LV-x113). `_14` (Gold v1) hoãn theo Andy (Tin #2162 / #2193) · `_09` (đo công) · E3 / Q4 · Hydro: không dùng.

### 1a. Technical Specification trong chuỗi — sheet nào, máy lấy từ đâu (kiểm code 17/11, Andy Tin #2302 / #2303)
| Phần đặc tả | Sheet Sổ | Ô | Hiện máy lấy từ đâu | Sau B0a / B0b |
|---|---|---|---|---|
| Hồ sơ cáp · px / sợi | DT01 · DT02 | 02b · 09 | ✅ `configs/stage1_nhap.yaml` (`stage1_lo.py` đọc) | giữ |
| 17 đặc tính + công thức | DT20 · DT06 · DT05 | 14 | ❌ code `do_vet_v4.do_full_v5`; Sổ ghi công thức **bản cũ** (`do_lop_day_du` 10 · `thong_ke` 9 · `dac_tinh_be_mat` 5 · trống 4) — **lệch L5** | Sổ ghi `do_full_v5@<commit>` · DT00b kiểm khớp |
| Bộ gọi lớp | DT05 (tên chỉ tiêu) | 17 | ❌ `goi_lop_khoi.py` (EXP-138) + `goi_lop_full.joblib` — chưa có trong Sổ | Sổ ghi 17 chỉ tiêu + sha model |
| Định nghĩa lớp LineVue | DT21 · DT03 | 25 | ✅ trang verify hiện định nghĩa | giữ |
| Quyền hành động (chỉ gắn cờ) | DT09 | 17 | ❌ chỉ ghi bằng chữ | `ap_chuan` đọc `decision_spec.yaml`, máy chặn |
| Ngưỡng "là lỗi" · chặn ABRASION · ABRASION vùng | **DT15** | 11 · 17 | ❌ viết cứng trong `vung_abrasion.py` (88 · 0,13 · 2,0 …) + 3 tham số ẩn — **lệch L1 / L1b** | `ap_chuan` đọc `chuan_v02_khoa.yaml` |
Đặc tả **không** là thước chấm (nó là cái đang bị kiểm). Bảng tổng đối chiếu YAML ↔ code: Sổ sheet **DT00b** · giải thích + mọi link: [ALN-RPT-053](../../docs/records/reports/ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md).

## 2. Dữ liệu (chọn trước khi ai xem — khoá sha)
**Nguồn (kiểm 17/11):** kho `data/raw/linevue` (ALN-DS-003, 2.241 ảnh) → EXP-140 lọc khung trùng → **[`runs/STAGE1/lo_X140F/danh_sach.json`](../../runs/STAGE1/lo_X140F/danh_sach.json)** = 917 ảnh · 15 video · good 590 / anomaly 327 · **trùng 0 ảnh** (sha) với lô 1 (X113V1, 20) · lô 2 (X113V2, 20) · mốc X140M (120). ⚠️ **X140F chưa có dòng trong `configs/data_sources.yaml`** → đăng ký ở B0c.

| Video (X140F) | good | anomaly | Vào mẫu X141? |
|---|---|---|---|
| inspection_04 · 05 · 15 · 19 · 29 · 40 (cáp A) | 72 · 90 · 73 · 70 · 80 · 44 | 25 · 12 · 2 · 75 · 40 · 23 | ✅ |
| inspection_20 · 22 (cáp A) | 0 · 0 | 93 · 39 | ✅ |
| old_old_video_1 (cáp C) · old_old_video_2 (cáp B) | 62 · 55 | 0 · 0 | ✅ |
| inspection_46 · 47 · 49 | 0 | 3 · 13 · 2 | ❌ quá ít ảnh |
| old_old_video_3 · 4 | 29 · 15 | 0 | ❌ trùng loại cáp cũ, toàn good |
**§2 ↔ [DATASET_TABLE.xlsx](../../data/DATASET_TABLE.xlsx) (kiểm 17/11, Andy Tin #2305):** kho 2.241 ảnh = sheet **`2_Dataset_x_Muc_dich`** dòng ALN-DS-003 · số ảnh **gốc** theo video, vai trò, `prior_exposure`, loại cáp = sheet **`7_LineVue_theo_video`** (bảng trên là số **sau lọc trùng** X140F — sheet 7 chưa có cột này) · lô loại trừ (CA-LV-x113 lô 1 / 2 · CA-LV-m140 · TR-LV-x118) = sheet **`9_LineVue_bo_nhan`** · **X140F và X141: chưa có ở sheet nào** → B0c đăng ký (X140F → sheet 2 / 7 cột "sau lọc trùng"; nhãn `CA-LV-x141` → sheet 9).
**Vì sao 917 + 20:** 917 = toàn cohort còn lại → máy chạy hết, **chỉ báo phân bố** (không có nhãn box → không tính độ chính xác). 20 = Andy chấm được ~1 giờ, **cùng cỡ lô 1 / lô 2** để so công (47,2 · 34,9 s / ảnh).

- **Máy chạy cả cohort `X140F`:** 917 ảnh đại diện LineVue (good 590 · anomaly 327; đã lọc khung trùng, loại `_14` · `_09` · E3 / Q4 + cụm) — **chỉ báo phân bố**, không tính P / R.
- **Người chấm `X141` = 20 ảnh, seed 20261141:** 2 ảnh / video × 10 video (`inspection_04 · 05 · 15 · 19 · 20 · 22 · 29 · 40` cáp A · `old_old_video_1` cáp C · `old_old_video_2` cáp B), ≈ 11 good · 9 anomaly; dHash ≤ 20 với ảnh đã dùng → đổi ảnh. Loại: lô 1 / 2 + cụm khung · 120 ảnh mốc · 185 ảnh học bộ gọi lớp · lô L01 / X140T / X140A / G14V1.
- **Ra:** `runs/STAGE1/lo_X141/danh_sach.json` + sha256 · đăng ký `data_sources.yaml` → `python scripts/data_table.py`.
- **Giới hạn ghi trước:** (a) RF-DETR `p23` đã train trên 23 ảnh pilot **phủ cả 10 video này** (khác khung) → `model_video_exposed`, recall có thể lạc quan · (b) 917 ảnh đã đo ở EXP-140 · (c) video cáp B / C chỉ có ảnh good → **lỗi trên cáp B / C: NOT EVALUABLE** · (d) 8 / 10 video cáp A.

## 3. Dòng ảnh qua từng công đoạn
Lưu đồ: [KIEN_TRUC_DICH_QD319_final.png](../../docs/records/Andy_Note/KIEN_TRUC_DICH_QD319_final.png) · sơ đồ thử nghiệm: [so_do_thu_nghiem.png](../../docs/records/consultations/ALN-CONS-077/so_do_thu_nghiem.png).
**Đường đi trên lưu đồ:** ô **02 → 02a → 02b → 03 / 05 → 09 → 10 → 13 → 14 → 17 (+ ô 11 cho vùng ABRASION) → 25 → 26**. **Không qua:** 08 (Class Card đã có) · 12 / 15 / 16 (GPT tắt) · 18–24 (mức tự động) · 27 trở đi (Gold, Stage 1 / 2).

| # | Công đoạn | Ô | Đặc tả (Sổ V3) | Code | Ra |
|---|---|---|---|---|---|
| **B0a** | **Sửa Sổ trước khi chạy (D6) — mọi phần đặc tả chuỗi dùng, không chỉ DT15** (Andy Tin #2303): (1) **`d_canh` = chỉ tiêu `canh` — 1 trong 17 chỉ tiêu** (DT05: `L_tb · L_p10 · L_p90 · ti_sang · ti_toi · coh · lech_huong · canh · nham · cham · a · b · C · C_p90 · rong_dai · dai_toi · vien`), dạng vết − vành 1 sợi; **không phải đặc tính thứ 18** → ghi vào `canh` của từng lớp (`LONG_SCRATCH.canh` · `ABRASION.canh` · thêm `DEPOSIT.canh`) **việc dùng mới** "là lỗi" (DT09 `gan_co`), không tạo feature_id trùng · (2) đưa 3 tham số ẩn vào `chuan_v02_khoa.yaml`, mỗi tham số có **tên · đơn vị · giá trị · phạm vi (cáp / lớp) · nguồn**: `soi_px` theo cáp A / B / C (69,3 / 56 / 43,6 px) · `coh_max` (1,0 — lọc vân tắt) · `co_mask_px` (15 px) · (3) `cong_thuc_version` của 17 chỉ tiêu = **`do_vet_v4.do_full_v5@6780ac4`** (commit thật; hết lệch **L5**) + đơn vị · vùng đo · điều kiện hợp lệ · (4) ghi **bộ gọi lớp** vào Sổ: 17 chỉ tiêu **theo đúng thứ tự đầu vào** + DINOv2-small 384 · xử lý giá trị thiếu · code `goi_lop_khoi.py@d12406b` · sha `goi_lop_full.joblib` = `01c73e0cfd92…` · (5) DT00b kiểm **giá trị + phiên bản công thức** (không chỉ tên tệp) → Sổ + DT00b tự sinh lại | — | DT15 · DT20 · DT06 · DT05 · DT00b | YAML · `ban_do_dac_ta.py` | Sổ mới |
| **B0b** | **Kiểm tương đương:** module mới `src/autoline/ap_chuan.py` **đọc mọi ngưỡng từ YAML** (không số viết cứng). **Chuẩn đối chiếu = bảng 4 ô lô 2 (118 box)**: mỗi box lấy `max d_canh` các vết trong box, so ≥ 88 → **(a) Andy giữ ∩ ≥ 88 = 27 · (b) giữ ∩ < 88 = 5 · (c) bỏ ∩ ≥ 88 = 23 · (d) bỏ ∩ < 88 = 63** (giữ / bỏ = nhãn Andy chuẩn khách). Đầu vào khoá: `runs/ALN-EXP-140/vet_X113V2.json` (sha `2a62ae918086`) · `runs/ALN-EXP-113/verify_v2/verify_ket_qua.json` (`e84fc7cd6e85`) · `runs/STAGE1/lo_X113V2/nhap.json` (`4bdc43f3af78`) · `danh_sach.json` (`d8497d303e31`); code cũ = `ve_ap_chuan.py` dòng 55–56 (cùng phép đếm). **Đạt = trùng TỪNG BOX** (cùng box ở cùng ô; 0 box lệch), không chỉ trùng tổng; lệch ≥ 1 box → DỪNG, báo Andy, không chạy X141. Sau đó bật bản đúng Sổ (px / sợi theo cáp) → **bảng chênh lưu riêng** `tuong_duong_soi_theo_cap.json`; không trộn hai cấu hình trong một kết quả | 17 | DT15 | `ap_chuan.py` + test | `tuong_duong.json` |
| B0c | Khoá lô: chọn 20 ảnh theo §2, kiểm sha · **đăng ký cả `X140F` (hiện chưa có dòng trong `data_sources.yaml`) và `X141` vào registry → DATASET_TABLE**, vai trò CALIBRATION (ô 05) | 02 · 02a · 03 · 05 | — | **mới** `chon_lo3.py` (dùng `leak_guard`, `stage1._dhash`) | `danh_sach.json` |
| B1 | Chuẩn hoá: Qwen box cáp → SAM 3 mask dải cáp (**không cắt / xoay cả ảnh**) | 02b | DT02 | [`stage1_lo.py nhap`](../../scripts/stage1_lo.py) | mask dải |
| B2 | Hồ sơ cáp A / B / C → px / sợi (69,3 · 56 · 43,6) | 09 | DT01 | `stage1_nhap.yaml` `loai_cap` | sợi px |
| B3 | RF-DETR 1 lớp `p23_hydro1_s0` → NMS IoU 0,5 → giữ box trong dải → hiện top 7, box còn lại lưu (không xoá) | 10 · 13 | (QĐ 311) | `stage1_lo.py nhap` | `nhap.json` |
| B4 | SAM 3 tách vết trong box (crop + zoom). **Lineage mỗi box / mask:** nguồn (`RF_DETR` / `PIXEL_REGION`) · box gốc → sau NMS → sau lọc dải cáp · `mask_source · validity · failure_reason` · đặc tính nào không đo được + lý do · box trùng sau gộp. **`NO_VALID_MASK` ≠ không lỗi**: box vẫn hiện cho Andy và vẫn tính trong chỉ tiêu (cờ = "chưa đo") | 14 | DT10 | [`do_vet_v4.do_full_v5`](../ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet_v4.py) | mask vết |
| B5 | Đo 17 đặc tính / vết (vết − vành 1 sợi) | 14 | DT20 · DT06 | `do_full_v5` | `vet_X141.json` |
| B6 | **Gọi lớp — 3 bản trên cùng box, máy tự tính (0 công Andy):** (i) DINOv2 chỉ ảnh · (ii) DINOv2 + 17 chỉ tiêu (bộ gọi lớp v0.5, **trước** chặn ABRASION) · (iii) (ii) + chặn ABRASION. Báo đúng tên từng bản; **không** viết "17 đặc tính làm tăng độ chính xác" nếu chênh đến từ (iii) | 17 | DT21 / DT03 · DT15 | `goi_lop_full.joblib` (sha 01c73e0c…) · `ap_chuan.py` | 2 lớp / box |
| B7 | **Cờ:** 🔴 đỏ = `d_canh` ≥ 88 (nghi LỖI) · ⚪ xám = dưới ngưỡng · **chỉ gắn cờ, không ẩn, không xoá** — `ap_chuan.py` **đọc quyền từ `decision_spec.yaml` (DT09)**: đặc tính < THRESHOLD_VALIDATED → chỉ `gan_co` (máy chặn, không dựa vào lời ghi) | 17 | DT15 · DT09 | `ap_chuan.py` | cờ / box |
| B8 | **ABRASION vùng** (🟠 cam, nguồn `PIXEL_REGION`): tham số đọc từ YAML | 11 · 17 | DT15 | `ap_chuan.py` | box vùng |
| B9 | GPT | 12 · 16 | DT03 · DT14 | **TẮT** | — |
| B10 | **Màn hình review (Andy):** box tô màu cờ + tên lớp máy (D1 hiện cờ · D5 hiện lớp) · bấm **Đúng / Sai / Đổi lớp** · **vẽ thêm** chỗ máy sót · **góc màn hình luôn hiện: giây / ảnh · tổng thao tác · % box đúng · % cờ đỏ đúng** · `active_seconds` | 25 | DT21 / DT03 (hiện định nghĩa) | [`trang_duyet_nhanh.py`](../../scripts/trang_duyet_nhanh.py) (thêm màu cờ + bảng số trực tiếp) · [FID-022](../../docs/features/ALN-FID-022_20261117_TRANG_VERIFY_NGUOI.md) | `verify_ket_qua.json` |
| B11 | Khoá nhãn + bảng kết quả §4 (có / không đặc tính cạnh nhau) + phân bố cohort 917 ảnh | 26 | — | `nhan_verify_de_xuat.py` · `xuat_bo_nhan_stage0.py` · **mới** `phan_tich.py` | `CA-LV-x141` · `ket_qua.json` |

## 4. Bảng kết quả + mức đạt (khoá trước khi chạy — QĐ 377 D3)
| Chỉ tiêu | Cách tính | Hiện có (mốc) | Mức đạt | Có / không đặc tính |
|---|---|---|---|---|
| **Công người** | giây hoạt động / ảnh (đo trên màn hình) | lô 2: 34,9 s | **≤ 28 s** (−20 %) | — (một lần chấm) |
| **Cờ bắt lỗi** | box Andy giữ có cờ 🔴 / tổng box Andy giữ | lô 2: 84 % (lạc quan) | **≥ 75 %** | không đặc tính = không có cờ |
| **Cờ gọn** | box 🔴 / tổng box | — | **≤ 50 %** | — |
| **Cờ đúng** | box Andy giữ / box 🔴 | lô 2: 40 % | báo số | so tỉ lệ giữ chung (mức đoán bừa) |
| **Tìm vết** | vết máy tìm (gồm 🟠) / (máy tìm + Andy vẽ thêm) · IoU 0,3 (kèm 0,5) | ~0,52 | **≥ 0,65** | có = RF + 🟠 · không = chỉ RF |
| **Tên lớp được chấp nhận** | box giữ Andy **không đổi** lớp máy / box giữ có lớp hợp lệ (trừ UNCERTAIN) · báo n theo lớp | ~70 % | **≥ 70 %** | 3 bản (i) · (ii) · (iii) |

**Định nghĩa khoá (GPT cross-check P0.4, Tin #2306):**
- **Mẫu số box** = box sau NMS + lọc dải cáp + **gộp trùng** RF ↔ PIXEL_REGION (IoU ≥ 0,5 → 1 đối tượng, lineage `BOTH`); box ngoài top-7 không hiện → không vào mẫu số (ghi số riêng).
- **Cờ bắt lỗi** = recall của cờ trên box Andy giữ · **Cờ đúng** = precision của cờ · **Cờ gọn** = tỉ lệ workload — ba số riêng, không gộp.
- **Tìm vết:** đơn vị = **vết (instance)**, không phải box. Vết thật = box Andy giữ + vết Andy vẽ thêm. Ghép **một-một tham lam theo IoU giảm dần, IoU ≥ 0,3** (0,5 báo phụ); một vết bị chia nhiều box → chỉ 1 box ghép, các box còn lại = trùng (không tính sai); một box chạm 2 vết → ghép 1, vết kia = sót.
- **Tên lớp:** vì D5 (QĐ 377) **hiện lớp máy khi chấm**, số này là **tỉ lệ Andy chấp nhận lớp máy** + **tỉ lệ đổi lớp**, **không** phải độ đúng độc lập; độ đúng độc lập đã có ở EXP-138 (bỏ-1-video 0,699).
- Mọi tỉ lệ kèm **n / N**, theo video và cáp; cáp B / C không có lỗi → **NOT EVALUABLE** (không ghi 100 %). Công = `active_seconds` của người, **không** cộng thời gian máy. Lưu mọi thao tác (giữ · bỏ · đổi lớp · sửa box · vẽ thêm · chưa chắc).

Kết luận từng dòng: **ĐẠT / KHÔNG ĐẠT / CHƯA RÕ** (KTC bootstrap theo video chồng mức → CHƯA RÕ). Mọi kết luận gắn **PILOT / EXPLORATORY** (20 ảnh, 1 người chấm, `model_video_exposed`, không Gold).
**Sau khi có kết quả:** dòng ĐẠT → **chỉ là đề xuất** nâng bậc `feature_id` × lớp × cáp A (vd `LONG_SCRATCH.canh` → THRESHOLD_VALIDATED để được `xep_hang`) — **không tự nâng**; Andy duyệt, ghi `machine_spec.yaml`.

**Điều kiện GO trước khi chạy X141 (máy kiểm, ghi vào `runs/ALN-EXP-141/go.json`):** ☐ B0a Sổ + DT00b + YAML + code đồng bộ, không còn placeholder · ☐ B0b trùng từng box 27 / 5 / 23 / 63 · ☐ B0c X140F + X141 đăng ký registry, sha, leak guard PASS · ☐ B10 ghi `active_seconds` + thao tác · ☐ §4 công thức + ghép + gộp + mẫu số như trên · ☐ model / code / YAML / SAM / NMS / tiền xử lý pin hash, GPT tắt, train tắt · ☐ Andy duyệt README (QĐ 109). Một điều kiện chưa đạt → dừng ở bước đó, không chạy nửa chuỗi.

## 5. Việc + thời gian
| Bước | Ai | Ước |
|---|---|---|
| B0a sửa Sổ · B0b `ap_chuan.py` + test + kiểm tương đương · B0c `chon_lo3.py` · màn hình B10 · `phan_tich.py` | Claude | ~1 phiên |
| Chạy B1 → B8 (20 ảnh + cohort 917) | máy | ~45 phút GPU |
| **Andy chấm 20 ảnh** | **Andy** | **~1 giờ** |
| Bảng §4 + hình + sổ cái + DATASET_TABLE + Sổ V3 + RPT-053 §6 | Claude | ~0,5 phiên |

## 6. Đầu ra + hồ sơ
`runs/ALN-EXP-141/` (tương đương · vết · lớp · cờ · vùng · verify · kết quả) · bộ nhãn `CA-LV-x141` → DATASET_TABLE · §8 README này (bảng §4 + hình màn hình + hình máy detect) · sổ cái · TASK T52 · RPT-053 §6 · CHANGELOG.

## 7. Rủi ro
| Rủi ro | Giảm |
|---|---|
| Andy neo theo cờ / lớp máy đang hiện (D1 / D5) | ghi giới hạn; đo tỉ lệ đổi lớp và tỉ lệ bỏ box 🔴 |
| `ap_chuan` không tái lập lô 2 | B0b dừng trước khi chạy ảnh mới, báo Andy |
| RF-DETR đã thấy cả 10 video | ghi `model_video_exposed`; số tổng quát cần video mới (T45) |
| 20 ảnh / 10 video — KTC rộng | báo CHƯA RÕ khi KTC chồng mức; mở rộng sau khi xem số (D4) |
| Lỗi cáp B / C không có trong mẫu | NOT EVALUABLE theo cáp B / C |

## 8. Kết quả
**B0a — XONG (2026-11-17, phiên 61):**
- Sổ thêm 3 dòng **`LONG_SCRATCH.d_canh` · `ABRASION.d_canh` · `DEPOSIT.d_canh`** (F004 `canh`, họ mới **`vet_tru_vanh`** = `do_vet_v4.py@6780ac4`, MEASURED, `chi_gan_co`, LV AUC box lô 2 0,847 · n 118) + Decision Spec `cham_muc`. Dòng `canh` cũ (họ z6 / tỉ số) giữ nguyên — khác công thức, không so ngưỡng giữa họ.
- `configs/chuan_v02_khoa.yaml`: **`tham_so_an`** (`soi_px_theo_cap` A / B / C 69,3 / 56 / 43,6 · `soi_px_code_cu` 69,3 · `coh_max` 1,0 · `co_mask_px` 15) + **`bo_goi_lop`** (model + sha · code@commit · đầu vào). **Sửa mô tả:** bộ gọi lớp dùng **16 chỉ tiêu** (DT05 trừ `vien`) + 3 hình học box + DINOv2 384 — không phải "17".
- DT00b: 20 dòng ngưỡng / tham số — **16 KHỚP** (3 tham số hết ẨN; công thức `d_canh` Sổ = code `6780ac4`) · còn 3 CŨ + 1 đọc V2 (không thuộc chuỗi EXP-141).
- Bộ sinh `ref018_tu_dien.py` thêm họ `vet_tru_vanh` + tiền tố `d_`; phát hiện bộ sinh **làm mất mục `chuan_anh`** (DT02) → đã khôi phục (cần sửa bộ sinh — ghi việc mở). Sổ cảnh báo 8 / 73 (như cũ). Test 1537 / 1537.
**B0b — ĐẠT (2026-11-17):** module mới [`src/autoline/ap_chuan.py`](../../src/autoline/ap_chuan.py) đọc mọi ngưỡng từ `chuan_v02_khoa.yaml` (sha `bd496e6bd064`; thêm số máy đọc cho chặn ABRASION + `k_mad`) và quyền từ `decision_spec.yaml` (`LONG_SCRATCH.d_canh` → chỉ `gan_co`). Kiểm bằng [`tuong_duong.py`](tuong_duong.py) trên lô 2 (118 box, đầu vào sha như B0b):
| Kiểm | Code cũ (viết cứng) | Module mới (đọc YAML) | Lệch |
|---|---|---|---|
| 4 ô cờ "là lỗi" | 27 / 5 / 23 / 63 | **27 / 5 / 23 / 63** | **0 box** |
| Lớp sau chặn ABRASION | — | — | **0 box** |
| Vùng ABRASION từng ảnh (px / sợi cũ 69,3) | 1 vùng / 20 ảnh | 1 vùng | **0 ảnh** |
Bản đúng Sổ (px / sợi theo cáp — lô 2: cáp A 12 · B 6 · C 2 ảnh): vùng ABRASION **1 → 1** (không đổi trên lô này) — lưu riêng `runs/ALN-EXP-141/tuong_duong_soi_theo_cap.json`. Test [`tests/test_ap_chuan.py`](../../tests/test_ap_chuan.py) (5): số QĐ 372 không nằm trong code · đổi YAML → kết quả đổi · quyền chỉ gắn cờ · tương đương đạt.
**B0c — XONG (2026-11-17), sửa mẫu theo Andy Tin #2310 "ok":** sau luật loại (ảnh đã dùng · cùng cụm khung · Gold · dHash ≤ 20) chỉ **4 video còn ảnh anomaly hợp lệ**: `_04` 9 · `_19` 7 · `_20` 18 · `_40` 5 (cả 5 cùng 1 cụm khung → lấy được 1); `_05` · `_15` · `_29` · `_22` · `_46` · `_47` · `_49` anomaly = 0 (cùng cụm / đã dùng). Mẫu khoá [`runs/STAGE1/lo_X141/danh_sach.json`](../../runs/STAGE1/lo_X141/danh_sach.json) (sha `eddb45f1bccc`, [`chon_lo3.py`](chon_lo3.py)):
| Video (cáp) | Ảnh |
|---|---|
| `_04` · `_19` · `_20` (A) | 2 anomaly mỗi video |
| `_40` (A) | 1 anomaly + 1 good |
| `_05` · `_15` · `_29` (A) | 2 good mỗi video |
| `old_old_video_1` (C) · `_2` (B) · **`_3` (B, thay `_22`)** | 2 good mỗi video |
**20 ảnh · 10 video · 7 anomaly / 13 good · cáp A 7 · B 2 · C 1 video** · loại 11 (cụm 10 · đã dùng 1) · dHash nhỏ nhất 22. Ảnh hưởng: ít ảnh lỗi (7) → "cờ bắt lỗi" / "tên lớp" ít mẫu (KTC rộng); nhiều ảnh good → đo kỹ **cờ nhầm trên vết khách chấp nhận**. Đăng ký registry → DATASET_TABLE sheet 9: **`CA-LV-c140f`** (cohort 917, sha `e27d1418e95f`) · **`CA-LV-x141`** (20 ảnh) — `data_table --check` 0 biến động.
**Checklist GO:** ☑ B0a · ☑ B0b · ☑ B0c · ☐ B10 màn hình (giây + thao tác) · ☑ §4 định nghĩa · ☐ pin hash lúc chạy (`go.json`) · ☑ Andy duyệt (QĐ 378). **Kế:** dựng màn hình B10 + chạy B1–B8 (GPU).

## Lịch sử
| Version | Ngày | Nội dung |
|---|---|---|
| v0.3 (sửa §2 mẫu) | 2026-11-17 | Andy Tin #2310 "ok": data không đủ mẫu §2 cũ (chỉ 4 video còn anomaly hợp lệ) → 7 anomaly / 13 good · `_22` → `old_old_video_3` · `_40` 1 + 1 · luật chống rò giữ nguyên (§8 B0c) |
| v0.3 DRAFT | 2026-11-17 | Andy Tin #2306 — theo **GPT cross-check README v0.2** (`ALN-CONS-077/gpt_crosscheck_exp141_v02_20261117.md`), Claude kiểm số: B0a `d_canh` = `canh` trong 17 chỉ tiêu (không phải thứ 18) · commit thật `do_full_v5@6780ac4` · `goi_lop_khoi.py@d12406b` · thứ tự đầu vào bộ gọi lớp · B0b định nghĩa 4 ô + sha đầu vào + **trùng từng box** · B4 lineage + `NO_VALID_MASK` vẫn tính · B6 **3 bản** (DINOv2 · +17 · +17 + chặn ABRASION) máy tự tính · §4 định nghĩa khoá (mẫu số, ghép một-một IoU 0,3, n / N) · "tên lớp đúng" đổi tên **"được chấp nhận"** (giữ D5 QĐ 377, không 2 lượt) · không tự nâng bậc · checklist GO 7 điều |
| v0.2 DRAFT (sửa 3) | 2026-11-17 | Andy Tin #2304 "cập nhật đầy đủ thông tin mới": **§1a** bảng đặc tả trong chuỗi (sheet · ô · máy lấy từ đâu · sau B0a) · **§2** nguồn X140F + số theo video + 0 trùng lô cũ + vì sao 917 / 20 + vì sao 10 video · **§3** đường đi ô 02 → 26 + ô không qua |
| v0.2 DRAFT (sửa 2) | 2026-11-17 | Andy Tin #2303 "vì sao chỉ lấy DT15": B0a mở rộng — công thức 17 chỉ tiêu trong Sổ đồng bộ với code chuỗi (lệch **L5**: Sổ ghi bản công thức cũ) · bộ gọi lớp (17 chỉ tiêu + sha) vào Sổ · B7 đọc quyền từ DT09 |
| v0.2 DRAFT (sửa) | 2026-11-17 | Andy Tin #2302 (kiểm số): B0c đăng ký `X140F` + `X141` vào registry (X140F chưa có dòng) · ô lưu đồ B0c = 02 · 02a · 03 · 05, B11 = 26 (bỏ 42 — ô Stage 1) · §1 ghi rõ đặc tả không làm thước |
| v0.2 DRAFT | 2026-11-17 | Phiên 61 — theo **QĐ 377** (Andy Tin #2301 duyệt CONS-077 tổng hợp v0.3 §4b + D1–D6): màn hình cờ màu + đồng hồ · bảng 6 chỉ tiêu + mức đạt · có / không đặc tính máy tự tính · B0a sửa Sổ (`d_canh`, 3 tham số ẩn) · B0b kiểm tương đương lô 2 · `model_video_exposed` · cáp B / C NOT EVALUABLE · PILOT, không nghiệm thu · chờ Andy duyệt README |
| v0.1 DRAFT | 2026-11-17 | Phiên 60, Andy Tin #2255 — T52 · chờ Andy duyệt README |
