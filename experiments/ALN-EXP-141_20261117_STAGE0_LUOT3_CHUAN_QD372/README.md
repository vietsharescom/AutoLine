# ALN-EXP-141 — Stage 0 lượt 3 (PILOT): chạy toàn chuỗi LineVue với Technical Specification đọc từ Sổ trên 20 ảnh mới — Andy review trên màn hình, đo 6 chỉ tiêu + công người
ID: ALN-EXP-141 | Version: v0.3 | Status: DONE (PILOT) — báo cáo [ALN-RPT-054](../../docs/records/reports/ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) (18/11) · APPROVED QĐ 378 (Andy Tin #2307) | Date: 2026-11-17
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

**Quy ước chấm (Andy Tin #2325, trước khi chấm):** (1) **Vẽ thêm** = vết Andy nhìn thấy mà **khách sẽ gọi lỗi** (chuẩn khách, không ước ngưỡng máy — ngưỡng máy là cái đang bị kiểm); mốc nhìn của chính Andy (EXP-140 §2c): vạch mảnh ≤ ~1/3 sợi dù nhiều = chấp nhận → không vẽ · vết dày ≥ ~1/3 sợi / mảng / tối sâu = lỗi → vẽ · **phân vân → vẽ, chọn lớp UNCERTAIN** (B11 đếm riêng, không tính vào "tìm vết"). (2) **Vật lạ trên cáp** (côn trùng / nhện, phụ kiện, ngoài cáp) = OTHER vùng âm, không box (Sổ DT21 OTHER, QĐ 286) → máy có box thì **✗ Sai**, máy không có thì **không vẽ**. (3) **Box máy trùm một phần vết** (vd 2/3 vết scratch) → **✎ Sửa box** kéo trùm cả vết (một vết liên tục = một box, EXP-113 §6C), **không** vẽ box thứ hai cho phần còn lại (sẽ bị đếm là vết sót). (4) **Box trùng nhau (Andy Tin #2332)** — nhiều box máy chồng lên **cùng một vết**: nếu là lỗi → ✓ một box (sửa box trùm vết nếu cần), các box kia bấm **⧉ Trùng** (`qd = trung`, B11 tính "trùng", không tính sai, không vào mẫu số cờ đúng); nếu không phải lỗi (vd mép cáp sáng) → ✗ cả các box. (5) **Tách / gộp (Andy Tin #2337 / #2338 "0.5 sợi")** — quy ước chấm X141: hai đoạn **thẳng hàng cùng vết, khe ≤ 0,5 sợi → 1 box** · **khe > 0,5 sợi** (hoặc lệch hướng / khác lớp) **→ vẽ tách**; khung ảnh to có **thước 0,5 sợi** theo cáp (A 69,3 · B 56 · C 43,6 px / sợi). Chỉ là quy ước chấm lô này — Sổ `annotation_spec.khoang_cach_gop` (không gộp theo khoảng cách) chưa đổi; đổi Sổ = QĐ riêng sau B11. (6) **Không phải bấm từng box (Andy Tin #2339)** — nút **"✓ Máy đúng cả ảnh"**: mọi box CHƯA chấm nhận kết luận máy (đỏ / cam → Đúng · trắng → Sai · chưa đo: trống); box Andy đã bấm giữ nguyên. Cách chấm: sửa box máy sai trước (✗ / ✓ / ⧉ / đổi lớp / sửa box / vẽ thêm) → bấm nút này cho phần còn lại. Ghi `nguon_qd` = `dong_y_may` / `andy_tung_box` → B11 báo riêng; ⚠️ phần "đồng ý máy" có thể nghiêng theo máy (rủi ro neo §7) — đo tỉ lệ. (7) **Ba kết luận, không gộp (Andy Tin #2343 "máy detect tốt là đúng, nhưng James chấp nhận")** — `giu` = ✓ **Lỗi** (vết thật, khách gọi lỗi) · `chap_nhan` = ◐ **Vết thật — khách chấp nhận** (máy tìm đúng vết) · `bo` = ✗ **Sai** (không có vết / máy nhầm: mép cáp, ánh sáng, vật lạ). "Máy đúng cả ảnh": trắng → `chap_nhan` (trước: `bo`). B11: **tìm vết** dùng `giu` (vết lỗi, như §4) và báo thêm **độ đúng phát hiện** = (`giu` + `chap_nhan`) / (`giu` + `chap_nhan` + `bo`); **cờ đúng** = `giu` / box 🔴 đã chấm. ✗ Andy bấm trước Tin #2343 có thể là "chấp nhận" → Andy sửa lại nếu nhớ; B11 báo số `bo` trước / sau mốc này.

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
**Checklist GO:** ☑ B0a · ☑ B0b · ☑ B0c · ☑ B10 màn hình (giây + thao tác) · ☑ §4 định nghĩa · ☑ pin hash lúc chạy (`go.json`) · ☑ Andy duyệt (QĐ 378).

**B10 — XONG (2026-11-17, phiên 62, Andy Tin #2315–#2317):** [`scripts/trang_duyet_b10.py`](../../scripts/trang_duyet_b10.py) (trang lô 1 / 2 giữ nguyên) · test [`tests/test_trang_duyet_b10.py`](../../tests/test_trang_duyet_b10.py) 4 / 4. Mỗi ô đề xuất: **ảnh gốc** (4 góc ngoài box, không che vết — xác nhận hiện tượng) · **ảnh mask** cùng khung (vết SAM 3 / pixel sáng vùng ABRASION — kiểm ranh giới) · **cờ** 🔴 / ⚪ / 🟠 / ◌ chưa đo · **lớp máy + xác suất** · **đặc tính** (cạnh so ngưỡng 88 · rộng p90 · diện tích · dài · ΔL* · tỉ lệ sáng / tối · đồng hướng · số vết; mở rộng đủ chỉ tiêu) · nút Đúng / Sai / Chưa chắc / đổi lớp (LONG_SCRATCH · ABRASION · DEPOSIT · OTHER · UNCERTAIN) / sửa box / **vẽ thêm** · góc phải: giây / ảnh · thao tác · vẽ thêm · % box đúng · % cờ đỏ đúng · cờ bắt lỗi · định nghĩa lớp LineVue (DT21 / DT03).
![ô gốc + mask](figs/o_goc_mask_X141-07.png)

**B1–B8 — CHẠY XONG (2026-11-17, lượt `run-20261117t233806z-cc40c4`, [`chay_x141.py`](chay_x141.py) `chay`):** GO 9 / 9 máy kiểm (`runs/ALN-EXP-141/go.json`; bản đồ đặc tả còn 4 lệch, đều ngoài chuỗi) · hash model / code / YAML **không đổi trong lượt** (`chay.json`) · GPT tắt · 0 USD.
| Kết quả máy (chưa chấm) | Số |
|---|---|
| Đề xuất hiện | **138** (RF-DETR 136 · vùng ABRASION `PIXEL_REGION` 2 · BOTH 0) |
| Có mask hợp lệ | 136 / 136 box RF (`NO_VALID_MASK` 0) |
| Cờ | 🔴 51 (37 %) · ⚪ 85 · 🟠 2 |
| Cờ theo thư mục khách | anomaly: 🔴 29 · ⚪ 20 · 🟠 1 (50 box) · good: 🔴 22 · ⚪ 65 · 🟠 1 (88 box) |
| Lớp (i) DINOv2 | SCR 97 · ABR 32 · DEP 7 |
| Lớp (ii) + chỉ tiêu | SCR 89 · ABR 34 · DEP 9 · UNC 4 |
| Lớp (iii) + chặn ABRASION (hiện cho Andy) | SCR 96 · ABR 23 · DEP 13 · UNC 4 |
**[QĐ 379, Andy Tin #2318] Đổi ngưỡng cờ hiện cho Andy → QĐ 368 (good / anomaly, theo lớp):** Andy thấy cờ ≥ 88 bắt nhiều scratch nhỏ ("ngưỡng khó"); James chấp nhận vết lớn hơn. Ngưỡng = p90 vết lớn nhất / ảnh good (EXP-140 v0.5, 917 ảnh): `d_canh` **SCRATCH 331,55 · ABRASION 150,98 · DEPOSIT 84,03** (UNCERTAIN 84,03) — YAML `buoc_2_la_loi_qd368` (QĐ 372 giữ nguyên). Dựng lại B6–B8 + trang (lượt `run-20261118t000409z-e043c5`, `goi_lai`; B1–B5 + hash không đổi; B0b vẫn ĐẠT).
| Cờ | ≥ 88 (QĐ 372) | **QĐ 368 (đang hiện)** |
|---|---|---|
| 🔴 tổng | 51 (37 %) | **12 (9 %)** |
| anomaly / good | 29 / 22 | 6 / 6 |
| theo lớp 🔴 | — | DEP 7 · SCR 3 · ABR 1 · UNC 1 |
**[Andy Tin #2321 / #2322 "giống lần test 1"] Trang B10 sửa cách bày:** mỗi ảnh chỉ bày box **cần xem** (🔴 / 🟠 / ◌ — tổng 14 / 20 ảnh, 11 ảnh có 0) · box ⚪ dưới ngưỡng (124) gom vào mục "dưới ngưỡng — bấm để xem" mặc định ĐÓNG (không xoá, vẫn chấm được — đúng quyền DT09 `gan_co`; log ghi lần mở `mo_duoi_nguong`) · ảnh toàn cảnh chỉ vẽ box cần xem. Box chưa chấm trong mục đóng = "Andy không xem" → B11 tính riêng (không coi là đúng / sai).
**Nhận xét Andy khi chấm (ghi để B11 tính + chỉnh ngưỡng sau — Andy Tin #2351, "claude cứ ghi nhận và có tính toán sẽ điều chỉnh ngưỡng sau này"):**
| # | Ảnh | Andy thấy | B11 tính gì |
|---|---|---|---|
| N1 | X141-01 | Vùng cam #0 (ABRASION pixel sáng) đúng là lỗi (✓) — **nhưng còn nhiều điểm sáng abrasion khác** trên cáp máy không khoanh | độ phủ vùng ABRASION (`mat_do_min` 0,13 · `dien_tich_vung_min_soi2` 2,0 · bỏ sáng chung +5 L*): vết abrasion Andy **vẽ thêm** ↔ vùng máy; thử hạ ngưỡng vùng trên các vết vẽ thêm → đề xuất số mới |
| N2 | X141-01 | Box #5 · #6 · #7 (dải dọc mép trái cáp, máy gọi ABRASION / SCRATCH) **không thuyết phục** | đếm box RF ôm mép cáp sáng (khoảng cách tới mép dải ≤ x sợi, dài ≫ rộng) bị ✗ → luật lọc box mép cáp (đề xuất, chưa đổi) |
| N3 | chung | Theo ngưỡng khó (≥ 88) máy gắn cờ **nhiều** box; ngưỡng good / anomaly ít hơn, hợp James hơn | so hai ngưỡng + ngưỡng tốt nhất từ nhãn ✓ / ◐ theo lớp (đã lưu cả 2 cờ / box) |
| N4 | X141-09 | 2 đỏ + nhiều trắng — hỏi khác gì (Tin #2352). Kiểm số: **#5 (dài 487 px, cạnh 319) ⊃ #3 (cạnh 278) ⊃ #1 (cạnh 350 🔴)** cùng một vạch dọc → **một vết bị chia 3 box chồng, cờ không nhất quán** (mảnh nhỏ đỏ, box dài trắng vì 319 < 332) · #4 DEPOSIT cạnh 81 sát ngưỡng 84, tối ΔL −29,6 | đếm "vết chia nhiều box chồng" + cờ lệch trong cùng vết → đề xuất: bỏ trùng theo IoMin (box nằm trong box) trước khi gắn cờ, cờ theo box gộp |
→ Để N1 tính được: điểm sáng abrasion máy bỏ sót → **vẽ thêm, lớp ABRASION** (phân vân → UNCERTAIN). Không đổi ngưỡng / luật nào trước B11; đổi = QĐ sau khi có số.

**⚠️ [CA-055, Andy Tin #2357 / #2359] Ghi chú lỗi nhãn:** ✓ trên 27 box trắng là Andy "sửa lại dự báo máy theo chuẩn khó ban đầu" — **không chủ đích** nghĩa "khách gọi lỗi"; Andy quyết **không hỏi lại**, lưu ý lần sau → báo cáo [ALN-RPT-054](../../docs/records/reports/ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) đưa **hai cách đọc** cho chỉ tiêu cờ (trang `hoi_lai.html` để sẵn, không dùng). **Tìm vết / phát hiện đúng (✓ + ◐) không đổi.**
**B11 — KẾT QUẢ (2026-11-18, Andy chấm xong Tin #2355 · [`phan_tich.py`](phan_tich.py) → `runs/ALN-EXP-141/ket_qua.json` · [`dac_tinh_tach.py`](dac_tinh_tach.py) → `dac_tinh_tach.json` · 0 USD) — PILOT_X141 / EXPLORATORY (20 ảnh, 1 người, `model_video_exposed`, không Gold):**
Nhãn Andy 138 box: ✓ lỗi **31** · ◐ chấp nhận **62** · ✗ sai **3** · ⧉ trùng **29** · không xem **13** · vẽ thêm **1** · sửa box 5 · đổi lớp 20 · "đồng ý máy" **0** (mọi box chấm tay). Registry `CA-LV-x141` ghi nhãn + sha.
| Chỉ tiêu | Mức đạt | Cờ QĐ 368 (hiện) | Cờ ≥ 88 (QĐ 372) | Kết luận |
|---|---|---|---|---|
| Công người | ≤ 28 s / ảnh | **121 s / ảnh** (trung vị 69 · bỏ ảnh đầu 91) | — | **KHÔNG ĐẠT** — trang được sửa ngay trong lúc chấm (Tin #2328–#2354), X141-01 693 s → số công không đại diện; lô 2 34,9 s chấm kiểu khác (chỉ ✓ / ✗) |
| Cờ bắt lỗi | ≥ 75 % | **4 / 31 = 13 %** [0–28 %] | **16 / 31 = 52 %** [35–63 %] | **KHÔNG ĐẠT** cả hai |
| Cờ gọn | ≤ 50 % | 14 / 138 = 10 % | 53 / 138 = 38 % | ĐẠT cả hai |
| Cờ đúng | báo số (đoán bừa 32 %) | 4 / 12 = 33 % | 16 / 41 = 39 % | ≈ mức đoán bừa |
| Tìm vết (IoU 0,3) | ≥ 0,65 | **31 / 32 = 0,97** (chỉ RF 30 / 32 = 0,94) · IoU 0,5: 0,94 | | **ĐẠT** (lạc quan: RF đã thấy cả 10 video) |
| Tên lớp được chấp nhận | ≥ 70 % | (iii) 21 / 29 = **72 %** · (ii) 20 / 28 = 71 % · (i) 21 / 30 = 70 % | | ĐẠT sát mức; D5 neo — không phải độ đúng độc lập |
Phát hiện đúng vết (✓ + ◐) / (✓ + ◐ + ✗) = **93 / 96 = 97 %** — máy tìm vết rất tốt; **cái chưa được là "vết nào là lỗi"**.
![ngưỡng từ nhãn Andy](figs/nguong_tu_nhan_andy.png)
**Ngưỡng `d_canh` rút từ nhãn Andy (lỗi ↔ chấp nhận + sai):** TẤT CẢ AUC **0,57** (Youden 74: bắt 19 / 30, nhầm 29 / 64) · SCRATCH AUC 0,65 (Youden 81: 13 / 19, nhầm 16 / 40) · ABRASION 0,53 · DEPOSIT: 2 lỗi Andy có cạnh **âm** (vết tối mềm) → `d_canh` không đo được lỗi deposit. → **Không có ngưỡng cạnh nào vừa bắt đủ lỗi vừa ít nhầm**: QĐ 368 quá lỏng (bắt 2 / 30), 88 bắt một nửa, nhầm 1 / 3.
**Đặc tính khác (khảo sát, lạc quan):** tốt nhất chỉ AUC ~0,70 — TẤT CẢ: `d_L_p90` 0,71 · độ sáng `sang` 0,70 · dài 0,68; SCRATCH: `d_ti_sang` 0,69; ABRASION: `d_L_p90` 0,78 (n 8 / 8). Lỗi Andy giữ **sáng hơn + dài hơn**, không phải "cạnh sắc hơn".
**Nhận xét N1–N4:** N1 vùng ABRASION máy 2 (Andy ✓ 1 · ◐ 1), Andy vẽ thêm abrasion 0 — 9 lỗi abrasion Andy giữ đều là box RF → vùng pixel chưa góp phần · N4 **29 box trùng** (21 % box) — bỏ trùng IoU 0,5 để lọt nhiều box nằm trong box → đề xuất IoMin · theo cáp: A 25 lỗi / 69 · B 5 / 19 · C 1 / 8 (cáp B / C chỉ có ảnh good — lỗi Andy thấy trên ảnh good khách).
**Kết luận PILOT:** (1) Tìm vết ĐẠT (0,97); (2) **cờ "là lỗi" bằng một ngưỡng `d_canh` KHÔNG ĐẠT ở cả hai ngưỡng** — cạnh không phải dấu hiệu Andy dùng; (3) chưa nâng bậc `feature_id` nào; (4) công chưa đo được sạch. **Đề xuất (chờ Andy, chưa QĐ):** luật "là lỗi" thử nhiều đặc tính (sáng + dài + `d_L_p90`, theo lớp) học trên nhãn X141 + lô 2, kiểm bỏ-1-video · bỏ trùng IoMin · đo lại công trên lô mới với trang đã ổn định (T45 video mới).

Hai cờ cùng lưu `may_X141.json` (`co_qd372_88` · `co_qd368`) → B11 báo cả hai trên cùng nhãn Andy. ⚠️ Với 12 cờ, "cờ bắt lỗi ≥ 75 %" khó đạt nếu Andy giữ nhiều vết — đó chính là điều thử nghiệm đo.
Ra: `runs/ALN-EXP-141/vet_X141.json` (sha `48769b25a000`) · `may_X141.json` (lineage từng box, 3 bản lớp) · `review/duyet.html`. **Kế:** Andy chấm `runs/ALN-EXP-141/review/duyet.html` (~1 giờ) → tải `verify_ket_qua.json` vào `runs/ALN-EXP-141/review/` → B11 bảng §4 · cohort 917 ảnh (dùng lại số đo EXP-140, áp `ap_chuan`).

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
