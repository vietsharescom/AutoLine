# ALN-FID-002 — Vai trò dữ liệu theo video + bộ mã tập (TR · VA · CA · EF · TG · RP · LG) + giữ chỗ Test Gold + tập đo công
ID: ALN-FID-002 | Version: v0.7 | Status: DRAFT — gói GT (QĐ 351 / 352), chờ Andy duyệt (QĐ 109) | Date: 2026-11-16
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-009, SRS-CS-010, SRS-DATA-004, SRS-DATA-005, SRS-DATA-012 · **QĐ 352** (bộ mã tập) · **QĐ 351** B3 / B5 / B6 / B7 / B15 (mức 1, hiệu lực) + B4 tổ hợp cờ (mức 2, hướng) · **QĐ 327 / 328 / 329 / 330** (V3.1 vai trò + tiếp xúc) · QĐ 322 (Gold = cổng chấm, chưa có → NOT EVALUABLE) · QĐ 153 (chia theo video) · QĐ 152 · QĐ 114 (cụm ±30 khung) · QĐ 92 (v1.5 khoá) · CA-033 · CA-034 | Bước pipeline: 5 · lưu đồ ô 03–07 · 26 · 28a · 37–38 · 45 · 53
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `configs/data_sources.yaml` · `configs/gold_registry.yaml` (thêm trường `ma_tap`, giữ id cũ) · `scripts/data_table.py` / `scripts/dataset_xlsx.py` (cột `ma_tap`) · `src/autoline/split/linevue.py` (không đổi phép chia) · `tests/test_split_linevue.py` · `tests/test_ma_tap.py` (mới)
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (sheet 2 / 7 / 9 thêm cột `ma_tap`) · đặc tả = [Sổ đặc tính REF-018 V3](../records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
Gói GT (Andy Tin #1920 / #1927 — viết cùng lượt, duyệt một lần): **FID-002 v0.7 (tệp này)** · [FID-000 v1.0](ALN-FID-000_20261029_THUOC_DO.md) · [README EXP-113 v1.1](../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · README T47 · lưu đồ v1.7

## 1. Mục tiêu
1. **Một bộ mã tập duy nhất** cho mọi dữ liệu (LineVue · Hydro · khách mới), ghi giống nhau ở lưu đồ · registry · DATASET_TABLE · báo cáo — hết tên rời rạc "E3 / Q4 / gold _09 / Gold v1".
2. **Mỗi ảnh đúng một vai**, gán **theo trọn video / cụm** trước khi ai mở ảnh, có lịch sử tiếp xúc; Test Gold được **giữ chỗ** ở ô 07, chỉ xây ở ô 28a khi cần chấm.
3. Đủ thông tin để FID-000 v1.0 chấm **theo nguồn × cáp × lớp** và biết một tập Gold đạt **loại độc lập nào**.

## 2. Phạm vi — làm / không làm
**Làm:** bộ mã + quy đổi tên cũ · gán vai LineVue / Hydro theo V3.1 (không chia lại) · quy tắc giữ chỗ Test Gold + tập đo công cho video mới · metadata bắt buộc mỗi ảnh · chặn rò theo mã · cột `ma_tap` trong registry / DATASET_TABLE.
**Không làm:** chia lại 17 video (V3.1 giữ, QĐ 327 / 330) · vẽ Gold (EXP-113 / ô 28a) · luật chấm (FID-000) · dùng nhãn v1.5 (QĐ 92) · chạy thử nghiệm nào.
**Bỏ so v0.6:** "thước nghiệm thu = E3 + Q4" và "`_14` = test mở một lần lúc bàn giao" — thay bằng §3.2 / §3.4 (QĐ 327 / 351 / 352). Nghiệm thu `_09` 10 ảnh chấm điểm (QĐ 156) đã chạy — giữ làm lịch sử, `_09` nay là EF.

## 3. Cách làm
### 3.1 Bộ mã tập (QĐ 352)
Mã = `<VAI TRÒ>-<NGUỒN>-<tên / phiên bản>`; NGUỒN `LV` · `HY` · mã khách mới.
| Vai | Nghĩa | Ô lưu đồ | Dùng mấy lần | Train | Chọn / chỉnh model |
|---|---|---|---|---|---|
| **TR** | Train — nhãn vận hành đã người verify | 25 → 26 → 47 | nhiều | **có** | có |
| **VA** | Validation — chọn model / dừng train / so phiên bản | 06 · Stage 2: 45 → 52 | nhiều | không | **có** |
| **CA** | Calibration — ngưỡng · prompt · hồ sơ cáp | 05 | nhiều | không | **có** (chỉ ngưỡng / hồ sơ) |
| **EF** | Tập đo công — giây / thao tác người | 04 → 31–32 → 34 | 1 / phiên bản | không | không |
| **TG** | **Test Gold** — nghiệm thu good enough; **chỉ tập này gọi là Gold** | 07 → **28a** → 29 · 30 · 33 → 35 · Stage 2: 53 · v2: 37–38 | **1 / phiên bản đóng băng** | **không bao giờ** | **không** (không tune / prompt / RAG) |
| **RP** | Reference Pixel GT — đo độ đúng bám pixel | 14r (lưu đồ v1.7) | nhiều | không | chỉ phát triển pixel engine |
| **LG** | Legacy — nhãn cũ tham khảo | K0 | — | theo luật riêng | không |

### 3.2 Vai LineVue theo video (V3.1 giữ nguyên — chỉ thêm mã)
| Mã | Video / bộ | Ảnh | Tên cũ | Ghi chú |
|---|---|---|---|---|
| **TR-LV** | 11 `new_inspection` (04 · 05 · 15 · 19 · 20 · 22 · 29 · 40 · 46 · 47 · 49) | 1.582 | DEV | ảnh E3 + ảnh cách ≤ 30 khung **không train** (QĐ 114) |
| **CA-LV-old** | `old_video_1–4` (cáp B / C) | 200 | DEV_REFERENCE · CALIBRATION_DEV | **chưa độc lập** (đã phát triển trên đó); old 2 + 3 (+ 4) một buổi (M04a) |
| **VA-LV-e3** | 20 ảnh / 60 box trong video TR | 20 | "Gold E3" · `gold_e3` · DEV_REGRESSION | **không phải Gold**; so model ↔ model |
| **VA-LV-q4** | 30 ảnh / 55 box trong video TR | 30 | Q4 · `q4_exp032` · thuoc_quyet_dinh | đã dùng chọn cấu hình → cờ lạc quan |
| **TR-LV-pilot** · **TR-LV-L01** · **TR-LV-x118** | bộ nhãn trong video TR | 25 · 10 · 185 | pilot T11 · L01 · `exp118_cong_lop` | |
| **EF-LV-e2** | 10 ảnh trong video TR | 10 | E2 (đo giờ vẽ tay) | đo công kiểu cũ, lịch sử |
| **TR-LV-c39** | `old_old_defect_folder` | 39 (36 dùng) | REFERENCE_ONLY · cách ly C39 | chỉ học (QĐ 152) |
| **EF-LV-p09** | `new_inspection_09` | 194 (193 dùng, bỏ f72) | "gold _09" (QĐ 153 cũ) · EFFORT_PILOT | **pilot**, không là số bàn giao |
| **TG-LV-v1** | `new_inspection_14` | 226 | "test _14" · "Gold v1" · GOLD_V1_LIMITED | **có hạn chế** — `prior_exposure` MEASURED → **chỉ thử quy trình Gold**, không phải nghiệm thu (QĐ 351 B6) |
| **TG-LV-v2** · **EF-LV-v2** · **CA-LV-v2** | **video mới** (T45) | — | — | gán vai **trước khi mở ảnh** (QĐ 327 mục 10) |
| **LG-LV-v15** | nhãn LineVue v1.5 | — | GT1 / GT2 / GT3 / VALID / train_fit | **KHOÁ, cấm dùng** (QĐ 92) |

### 3.3 Hydro
| Mã | Nội dung | Ghi chú |
|---|---|---|
| **TR-HY-f1…f5 / VA-HY-f1…f5** | 236 vết · 114 cụm khung · 5-fold khoá (FID-001, `split_hydro_lock.json`) | mỗi vết chấm đúng 1 lần ở fold của nó; không holdout (QĐ 25) |
| **VA-HY-e1** | 258 khung (EXP-017 / 019) | |
| **LG-HY** | 3.864 box · 976 mask chuyên gia | Legacy, giữ nguyên (QĐ 324 / 351 B6) |
| **RP-HY-v1** | mẫu mask Hydro đã người xác minh theo Spec (T47 / T48) | cờ `verified` / `legacy_reference` từng mask |
| ~~TG-HY~~ | **không có** — 3 cáp đã học (EXP-137) + RF train Hydro + bộ công khai không có cáp mới | Test Gold detector Hydro = NOT EVALUABLE (QĐ 351 B6) |

### 3.4 Giữ chỗ và xây Test Gold (ô 07 → 28a)
1. **Ô 03 / 07 — chọn trước khi mở ảnh:** video mới về → gán vai TG / EF / CA / TR **trước** khi ai xem nháp (QĐ 322 / 327). Ưu tiên TG là video **khác cáp / khác đoạn cáp** với TR (physical-segment-independent).
2. **Cỡ theo số vết / lớp, không theo %** (QĐ 351 B3): mục tiêu ≥ 30 vết / lớp ở lớp có trong nguồn (FID-000 §3.7, QĐ 11); không đủ → lớp đó INCONCLUSIVE, không gộp lớp cha để PASS. Không ép đủ 8 lớp (B7).
3. **Ô 28a — xây Gold** theo README EXP-113 v1.1 (Pixel GT Specification, gói GT): máy đề xuất trước từ **nguồn đóng băng khác bản đang chấm** · người verify toàn ảnh · lưu G1 / G2 / bản cuối · mỗi box `may_de_xuat` / `nguoi_them` (QĐ 351 B2 / B4 — **mức 2, hiệu lực khi README v1.1 được duyệt**).
4. **4 cờ độc lập** ghi vào manifest mỗi tập TG: `annotation_blind` · `model_unseen` · `development_unseen` · `physical_segment_independent` + `prior_proposal_exposure` (nguồn + hash). **Tổ hợp cho nghiệm thu cuối** (QĐ 351, mức hướng): `model_unseen` + `development_unseen` + `physical_segment_independent` + 4 điều kiện B4; `annotation_blind` không bắt buộc. Thiếu → kết quả chấm là **tham khảo / NOT EVALUABLE**, không gọi nghiệm thu.
5. **TG-LV-v1 (`_14`)**: `model_unseen` ✓ · `development_unseen` ✗ (MEASURED) · `physical_segment_independent` PROVISIONAL (M07 cáp A) → **không đạt tổ hợp** → chỉ thử quy trình; mọi báo cáo ghi "TG-LV-v1 — Gold v1 có hạn chế, tham khảo".

### 3.5 Tập đo công (EF)
EF-LV-p09 = pilot (đã có tiếp xúc). EF sạch = video mới, **người đo chưa thấy ảnh** (Kinectrics hoặc người khác — T37); đo giây / thao tác theo FID-000 N7; dùng 1 lần / phiên bản.

### 3.6 Metadata bắt buộc mỗi ảnh (QĐ 351 B15)
`ma_tap` · `nguon` · `cap` · `video` · `doan_cap` (physical segment; chưa đo → `UNKNOWN`) · `split_role` (V3.1) · `prior_exposure` · lineage (ảnh dẫn xuất → cha, QĐ 327 mục 8) · với TG: 4 cờ + `prior_proposal_exposure`. Metadata **không** là đầu vào model; dùng cho chia tập, ngưỡng theo nguồn, chấm, phát hiện học tắt. Kho chung: mọi dataset đã define lớp + verify vào một kho (B15).

### 3.7 Chặn rò (B5 — giữ V3.1, đổi sang mã)
- `configs/gold_registry.yaml`: thêm `ma_tap` cho từng video / bộ; `_14` → TG-LV-v1 · `_09` → **EF-LV-p09** (bỏ khỏi `gold_videos`, giữ chặn train dưới vai EF) · `gold_images` (E3) → ghi `ma_tap: VA-LV-e3`, **giữ chặn train**. Id cũ giữ nguyên để không vỡ code `leak_guard` / test.
- Chặn train theo vai: **TG · EF · VA · CA** không vào manifest học; **LG-LV-v15** cấm mọi mục đích.
- Sổ đọc TG: mỗi lần chấm ghi phiên bản hệ + phiên bản Gold (FID-000 v1.0 đóng băng).

## 4. Tiêu chí đạt (chốt trước)
1. Mọi ảnh LineVue + Hydro có **đúng một `ma_tap`**; bảng quy đổi QĐ 352 phủ đủ mọi id trong `data_sources.yaml` + `gold_registry.yaml` (test).
2. 0 ảnh TG / EF / VA / CA trong manifest học (test `leak_guard` theo mã).
3. DATASET_TABLE sheet 2 / 7 / 9 có cột `ma_tap`; `data_table.py --check` 0 biến động.
4. Manifest TG có 4 cờ + `prior_proposal_exposure`; TG-LV-v1 ghi "không đạt tổ hợp nghiệm thu".
5. Không đổi phép chia V3.1 (sha `split_linevue_v1.json` giữ).
→ Đạt 1–5 = FID-002 v0.7 DONE.

## 5. Test / phép đo (đỏ trước)
`tests/test_ma_tap.py` (mới): mỗi id registry ↦ đúng một mã hợp lệ `^(TR|VA|CA|EF|TG|RP|LG)-(LV|HY|[A-Z0-9]+)(-[a-z0-9]+)?$` · TG không có trong manifest học · `_09` không còn trong `gold_videos` · TG-LV-v1 có cờ "không đạt tổ hợp". `tests/test_split_linevue.py` giữ xanh (phép chia không đổi).

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
- **R1** LineVue chưa có tập TG / EF / CA sạch → nghiệm thu cuối NOT EVALUABLE tới khi có video mới (T45).
- **R2** `doan_cap` chưa đo hết (EXP-135 dừng) → ghi `UNKNOWN`, không tuyên bố physical-segment-independent cho TG-LV-v1.
- **R3** đổi tên dễ vỡ code cũ → **chỉ thêm trường `ma_tap`, không đổi id / vai cũ**.
**Câu hỏi:**
1. VA-LV-e3 / VA-LV-q4 giữ **chặn train** như hiện nay? **Khuyến nghị: có** (đang dùng so model ↔ model).
2. Video mới (T45): ưu tiên giao vai **TG trước, EF sau** nếu chỉ có 1 video? **Khuyến nghị: TG** (nghiệm thu cần TG; EF pilot đã có p09).

## 7. Bài học áp dụng
CA-033 (chia trước khi train / chấm) · CA-034 (không tự thêm vào lời Andy) · Tin #1920 (làm kèm việc liên quan — gói GT) · lỗi phiên 54: DATASET_TABLE còn "gold _09" sau QĐ 154 / 327 → ghi mã ở **một nguồn** (registry) rồi sinh bảng.

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.7 DRAFT | 2026-11-16 | Gói GT (Andy Tin #1927): bộ mã tập QĐ 352 · vai V3.1 theo mã · Hydro (không TG-HY) · giữ chỗ + xây TG theo QĐ 351 (4 cờ + tổ hợp nghiệm thu, mức hướng) · EF · metadata B15 · chặn rò theo mã; bỏ "thước nghiệm thu E3 + Q4" và "`_14` test mở một lần" của v0.6. Chờ Andy duyệt (QĐ 109) |
| v0.6 APPROVED | 2026-11-06 | **QĐ 155** Andy "duyệt". Tiến độ: test `test_split_linevue.py` 13 xanh · `split/linevue.py` · đo gần trùng giữa 17 video (0 % ≤ 30 bit / 256) · khoá `split_linevue_v1.json` sha `309b8c31…` · `chon_09_v1.json` sha `8ade79f9…` · `gold_registry` chặn vai trò gold + thuoc_quyet_dinh, nhãn E3 trỏ bản QĐ 138. Nội dung: chia theo video (train 15 · `_09` chấm điểm ~10 ảnh · `_14` test một lần) · thước nghiệm thu E3 + Q4 |
| v0.6 DRAFT | 2026-11-06 | **QĐ 154** (Andy "B"): bỏ vẽ gold `_09` 40–60 khung (CA-034) · thước nghiệm thu = E3 20 + Q4 30 · `_09` = Andy chấm điểm mù ~10 ảnh (QĐ 57) |
| v0.5 | 2026-11-06 | QĐ 153: chia theo video — train 15 video · gold `_09` vẽ mù 40–60 khung (bỏ ở v0.6) · test `_14` một lần |
| v0.4 | 2026-11-02 | QĐ 87: §6 ghi yêu cầu bộ vùng `not_defect`. DRAFT, lỗi thời từ QĐ 112 |
| v0.3 | 2026-11-01 | Theo CONS-028 v0.5: độ phủ thay recall; đánh giá vận hành, không gold |
| v0.2 | 2026-11-01 | Theo QĐ 57: nghiệm thu một lần chấm điểm mù ~10 ảnh `_09` + kiểm đề xuất; `_14` một lần |
| v0.1 | 2026-11-01 | Bản đầu theo QĐ 56 (vẽ mù gold G1–G6) |
