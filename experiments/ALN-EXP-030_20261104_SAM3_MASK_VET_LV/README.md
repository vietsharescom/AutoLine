# ALN-EXP-030 — Box → mask → OBB trên vết LineVue (thăm dò): SAM 3 cả ảnh / crop / phóng so với gộp hình học không SAM
ID: ALN-EXP-030 | Version: v1.0 | Status: DONE | Date: 2026-11-05
Truy vết: SRS-S1-004 · SRS-CS-006 · **QĐ 148** (khép bước 7 — [nguồn](../../docs/records/source/20261105_andy_aln_qd148_khep_buoc7_dong_exp030.md)) · **QĐ 142** (số chính box thẳng) · **QĐ 140** ([ALN-RPT-022](../../docs/records/reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/README.md) §3 — thiết kế v0.4) · **QĐ 141** ([ALN-FID-008](../../docs/features/ALN-FID-008_20261104_MASK_OBB.md) v0.2 — `mask_obb.py`) · QĐ 119 · QĐ 134 (v0.3 — thay bởi QĐ 140) · ô 4 slide A James | Bước pipeline: 7 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-030 -- python experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/m3.py --buoc <thu|b1|b2|kiem_loi|cham>` | Phần nặng: `runs/ALN-EXP-030/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-180** (FID-008) / ALN-168 | Train gộp nguồn? **KHÔNG** (không train; SAM 3 dùng nguyên) | Chỉ số chính: **R @ IoU 0,5 nhánh D − nhánh B** (từng thước: pilot · Q4)
Stage: 0

<!-- v0.1–v0.3 (QĐ 134): chấm Đ / S / H mask trên box gold E3 + Q4. QĐ 140 (RPT-022) đổi hướng: U1 — mask chỉ là trung gian → OBB / box gọn; thăm dò trên pilot + Q4, KHÔNG đọc gold E3. v0.4 viết lại theo RPT-022 §3 + FID-008 v0.2 (đã code, 43 test). CHƯA chạy. -->

## 1. Mục tiêu
QĐ 140 (U1): mask SAM 3 là **trung gian** để ra **box / OBB gọn hơn** cho vết mảnh; người duyệt không phải xem mask. Câu hỏi:
- **Q1 (bước 1):** trên vết LineVue (~2,5 px bề rộng — RPT-022 S5), SAM 3 cả ảnh (ép về 1.008², mask thô 288 → 1 ô ≈ 6,7 px ngang) có **thấy** vết không; crop / phóng có giúp không — đo, không suy.
- **Q2 (bước 2):** so với box nháp thô, **SAM 3 → OBB** có tăng R @ IoU 0,5 hơn hẳn **gộp + co hình học không SAM** không (D vs B)?
- **Q2b (v0.5):** **loang cục bộ theo màu** (Andy: "vết nước / dầu loang", không SAM) có cho mask mảnh như vết và tăng R @ 0,5 hơn B không (E vs B)?
- **Q3:** nếu không → Stage 1 dùng nhánh B (không SAM), ghi "SAM không cần cho OBB".

## 2. Kết quả trước đây (đọc lại — Andy yêu cầu nêu trong kế hoạch)
Đều ở **dự án trước (LVL), trên Hydro**; AutoLine **chưa đo mask trên vết LineVue**.
| Mã | Thử | Kết quả | Ý nghĩa |
|---|---|---|---|
| LVL-EXP-037 (H5) | box **chuyên gia** → SAM 3 | mIoU **0,483** = **trần** | box hoàn hảo vẫn ~0,48 |
| LVL-EXP-037 (H5) | box **GPT** → SAM 3 | **0,425** | box nháp tốt → gần trần |
| LVL-EXP-003 / 006 | trần theo lớp | welded **0,70** … long scratch **0,32–0,40** · spaced **0,28** | vết mảnh / dài kém dù box hoàn hảo |
| LVL-EXP-025 (H7) | box vs điểm | box **0,420** > điểm 0,271 | dùng box |
| LVL-EXP-008 / 011 (H9) | điểm Qwen → SAM 3 | "tô cả sợi" | điểm đơn hỏng trên cáp |
| ALN-EXP-015 / 019 / 027 | SAM 3 **dải cáp** LineVue | iou dự đoán 0,96–0,99 · 30 / 30 đúng | SAM 3 tốt với **vật to** |
| ALN-RPT-022 S1–S11 (V0 / V1) | cấu hình SAM 3 + số đo nhãn | ép méo 1.008² · mask thô 288 · long scratch trung vị ~2,5 px (28 / 32 vết < 1 ô) · L01 sửa hình 16 / 69 vs gán lớp 58 · Q4: 19 vết "sửa được" bằng hình | lý do thăm dò crop / phóng + gộp |
| FID-008 test (SC-20261105-08, V0 tổng hợp) | `obb_robust` | percentile 2 / 98 cắt ~4 % dài; chấm > 2 % mask không lọc được | đo lại trên ảnh thật ở bước 1 |
**Chưa từng thử:** SAM 3 trên crop / phóng · OBB từ mask vết LineVue · gộp box cùng trục.

## 3. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
### 3.1 Dữ liệu (QĐ 140 — không đọc gold E3)
| Thước | Ảnh · vết | Nhãn (người vẽ) | Box nháp (giống Stage 1 `configs/stage1_nhap.yaml`) |
|---|---|---|---|
| **Pilot** (OOF) | 23 ảnh (bỏ P17 / P19 — QĐ 114) · **76 vết** (19 box xoay) · 15 lượt quay | `runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json` (bản ALN-176; hình box không đổi so với b3) | GPT v2.3 lượt 0 (`runs/ALN-EXP-019/goi_lv_v23.jsonl`) ∪ RF-DETR Hydro 1 **kiểm chéo 5 fold** seed 0 (`runs/ALN-EXP-022/preds/hydro1_f{1–3}_last.json` · `runs/ALN-EXP-026/preds/hydro1_s0_f{4,5}_last.json` — như EXP-032 `tp.rf_cv`) · gate 0,3 · IoMin 0,5 · top 7 · gộp U2 · lọc dải cáp k = 8 |
| **Q4** | 30 ảnh · **55 vết** | `runs/ALN-176/cvat/q4_exp032_khoa_20261105_qd138.json` | GPT v2.3 lượt 0 (`runs/ALN-EXP-032/q4/goi_q4_v23_3luot.jsonl`) ∪ RF-DETR `p23_hydro1_s0` (`runs/ALN-EXP-032/q4/preds/`) · cùng cấu hình |
Q4 đọc → ghi `runs/ALN-EXP-030/so_doc_q4.jsonl`. Gold E3: **không đọc** (bước xác nhận sau, nếu có triển vọng — README riêng).
Nhãn lớp không dùng (chấm không theo lớp); hình box dùng cả box xoay (`obb`).

### 3.2 Bước 1 — kiểm kỹ thuật độ phân giải (pilot, box người vẽ làm prompt)
- **Thử khô (`--buoc thu`, T7 FID-008):** 4 box pilot × 3 chế độ × P1 — ghi đủ metadata §3.5 FID-008, tensor 1.008², `mask_hw` = cỡ crop / ảnh. Lỗi → dừng, sửa code, không sang b1.
- **b1:** 76 box pilot (box người vẽ, hộp thẳng bao `obb` nếu xoay) × 3 cấu hình đầu vào × P1:
| Cấu hình | Cách |
|---|---|
| **A** `full` | cả ảnh → processor (ép méo 1.008²) — như hiện tại |
| **B** `crop` | crop vuông quanh box (FID-008 §3.1), **đặt vào khung 1.008 × 1.008 không phóng** (S ≤ 1.008; S > 1.008 → thu nhỏ như C) — xem §9.3 câu 2 |
| **C** `crop_zoom` | crop vuông → processor phóng lên 1.008 (hệ số 1.008 / S) |
- **Đo mỗi box:** trạng thái OBB (3 loại) · bề rộng mask theo trục (`rong_px`) so với S5 · số mảnh · % mask ngoài box · "tô cả sợi" (`rong_px` > 0,5 × bề ngang box **và** mask phủ > 60 % box) · IoU(OBB, box người vẽ) · thời gian.
- ~~Chọn tham số crop bằng trung vị IoU với box người vẽ~~ — **v0.5: bỏ** (suy biến: box fallback = prompt → IoU 1; b1 xác nhận luật này chọn C S128 = cấu hình hỏng nhất). **b1 chỉ mô tả**; chọn cấu hình cho D ở b2 (§3.3).
- **v0.5 — thêm E (loang cục bộ, FID-008 §3.6)** trên cùng 76 box: đo cùng các số (bề rộng, mảnh, trạng thái) — so với SAM (17–21 px) và vết (~2,5 px). Không GPU, chạy riêng `--buoc b1e`.
- **K3 (Andy ~5 phút):** hình 20 vết pilot (ngẫu nhiên, seed 20261105) × A / B / C chồng mask + OBB — Andy xem bề rộng vết thật, ghi nhận xét (không chấm số).

### 3.3 Bước 2 — 4 nhánh trên box nháp (pilot OOF + Q4)
| Nhánh | Cách | Câu hỏi |
|---|---|---|
| **A** | box nháp thô | đường cơ sở (baseline) |
| **B** | `gop_cung_truc(g)` → `co_be_ngang` (FID-008 §3.4) | hình học tự nó cải thiện bao nhiêu |
| **C** | gộp (như B) → SAM 3 **cả ảnh** (P1) → `obb_robust` | SAM góp thêm bao nhiêu |
| **D** | gộp (như B) → SAM 3 **crop / phóng, cấu hình chọn trên pilot** (P1) → `obb_robust` | crop / phóng góp thêm bao nhiêu |
| **E** (v0.5) | gộp (như B) → **loang cục bộ** (FID-008 §3.6) → `obb_robust` | loang theo màu có hơn hình học / SAM không |
- **Thứ tự chọn trên pilot (v0.5, ghi trước, khoá vào `runs/ALN-EXP-030/khoa_b2.json` sha TRƯỚC khi đọc Q4):** (1) `g ∈ {0,5 · 1 · 1,5}` — R @ 0,5 nhánh B cao nhất; hoà (< 0,005) → g nhỏ hơn · (2) với g đã khoá, cấu hình D ∈ 12 ô lưới (B / C × `S_min {128, 256, 512}` × `k_le {1,2 · 2,0}`) — **R @ 0,5 nhánh D trên pilot** cao nhất; hoà → ít `uncertain` hơn → S nhỏ hơn. A, C, E không chọn tham số. Số pilot của B / D vì vậy **lạc quan**; Q4 là số không thiên lệch.
- Box `obb_uncertain` / `fallback` → giữ box gộp (đếm riêng).
- **P2** (3 điểm dương dọc trục): chạy thêm trên nhánh D để đo **T8 nhất quán prompt** (IoU đa giác OBB(P1) ↔ OBB(P2), báo phân bố) — mô tả, không đổi cấu hình chính.

### 3.4 Chỉ số + cách đọc (ghi trước)
- **Chính (QĐ 142):** R @ IoU 0,5 + P @ 0,5 (`score.so_chinh_nhap`, FID-000 v0.8 N1) trên **box thẳng**: OBB nhánh C / D quy về hộp thẳng bao ngoài (AABB), so với AABB box người vẽ (`bbox`) — như mọi số cũ; **từng thước riêng** (pilot · Q4), KTC 95 % bootstrap **theo lượt quay** (`stats.bootstrap_ci`, đơn vị = lượt quay). Báo theo nhóm: độ dài (< 100 / 100–300 / > 300 px) · tỉ lệ cạnh · box xoay / thẳng.
- **Phụ:** R ghép tâm · số box / ảnh · tỉ lệ `fallback` / `uncertain` · thời gian / box · (tuỳ chọn, §9.3 câu 1) R @ 0,5 IoU đa giác OBB ↔ box xoay người vẽ.
- **Cấu hình chính ghi trước: D vs B.** **v0.5 thêm so sánh thứ 2 ghi trước: E vs B** (cùng luật đọc 3 vùng). C, A, E vs D chỉ mô tả. Không chọn nhánh đẹp nhất sau khi xem. Hai so sánh → báo cả hai, không gộp thành "nhánh thắng".
- **Đọc thăm dò — không phải cổng (QĐ 140):**
| D − B (R @ 0,5, tuyệt đối) | Đọc | Stage 1 |
|---|---|---|
| ≥ **+0,10** trên **cả** pilot và Q4, cận dưới KTC > 0, P không giảm | có triển vọng | đề xuất bước xác nhận (gold E3 lần 8 + lô Stage 1 đo giờ) — README riêng |
| +0,05 … +0,10 | chưa rõ | báo, Andy quyết |
| < +0,05 | SAM không đáng cho OBB | dùng **B** (không SAM) — FID-009 phần B |
- **Số phụ v0.6 (QĐ 145 — ghi trước b2, mô tả, không đổi số chính, không chọn tham số):**
  1. **Tỉ lệ ra OBB + chất lượng có điều kiện** (C / D / E): tỉ lệ `generated` / `uncertain` / `fallback`; với box `generated`: IoU tốt nhất với box người vẽ **trước** (box gộp) và **sau** (AABB OBB) — trung vị. Báo **cạnh** R @ 0,5 cả chuỗi (fallback = box gộp), không thay.
  2. **Cải thiện / làm xấu theo từng vết** (B / C / D / E so với box gộp): mỗi vết người vẽ, IoU tốt nhất trước ↔ sau → đếm **lên ngưỡng** (< 0,5 → ≥ 0,5) · **rớt ngưỡng** (≥ 0,5 → < 0,5) · Δ IoU > +0,05 · Δ IoU < −0,05.
  3. **Phân tầng E** theo mỗi box gộp: σₙ (< 15 · 15–40 · ≥ 40 mức xám) và tỉ số `d_max / σₙ` (< 3 = không gieo · 3–6 · ≥ 6), `d_max` = độ lệch lớn nhất trên 3 mặt cắt gieo (`loang` ghi thêm vào meta, không đổi hành vi): số box · `generated` · trung vị Δ IoU · lên / rớt ngưỡng. Nhóm theo hình vết (độ dài · tỉ lệ cạnh < 3 / 3–8 / ≥ 8 · xoay / thẳng) như số chính.
  4. **Khoá** `khoa_b2.json`: g · cấu hình D · sha `src/autoline/mask_obb.py` · `NGUONG` (gồm `lg_*`) · sha `configs/stage1_nhap.yaml` · sha nhãn pilot — trước khi đọc Q4; Q4 chạy kiểm lại các sha này, lệch → dừng.
  Thời gian / box mỗi nhánh đã có (§3.4 phụ).
- **Kiểm lỗi mask có mục tiêu (`--buoc kiem_loi`, Andy ~15 phút):** 36 mask nhánh D = 12 ngẫu nhiên · 12 OBB đổi nhiều nhất (1 − IoU box gộp ↔ OBB) · 12 theo kiểu vết (mảnh / mảng / nhiều mảnh, 4 mỗi kiểu); người thấy box gốc + OBB + mask; 7 nhãn: `correct_target` · `wrong_object` · `over_segment_strand` · `missed_scratch` · `fragmented` · `empty` · `uncertain` + nhẹ / nặng. Báo số trong mẫu — **không** suy tỉ lệ lỗi toàn hệ thống.
- **Lưu cho ALN-178:** mask `.npz` · prompt · crop / hệ số · skeleton px · dài / rộng · số mảnh · checkpoint SAM 3 (sha manifest) · thời gian.

### 3.5 Kiểm (E11)
| Ô | Điền |
|---|---|
| Đơn vị đếm (BH-M1) | vết người vẽ (pilot 76 · Q4 55); `bat_dinh` không dùng |
| Cách ghép (BH-M2) | 1–1 Hungarian, IoU ≥ 0,5 (`score.match`), không theo lớp |
| IoU + lý do (BH-M3) | IoU box thẳng (`score.iou`) trên AABB cả hai bên — QĐ 142 (chuẩn Hydro: 4,5 % box xoay; quy ước chung: detector ra box thẳng) |
| Nguồn gốc thước (BH-M4) | Andy vẽ mù (pilot T11 task 49 · Q4 task 52), crushed chỉnh ALN-176 (không đổi hình) |
| Luật (BH-M5) | bảng 3 vùng §3.4 — mô tả, không cổng |
| Gold đọc mấy lần (BH-M7 / M8) | gold E3 **0 lần**; Q4 ghi sổ |
| Giao nhau (BH-D3 / M9) | pilot: RF-DETR kiểm chéo (ảnh chấm không ở train của fold); Q4: RF-DETR train pilot 23 ảnh — Q4 khác cụm khung, **cùng lượt quay** với pilot (`CUNG_VIDEO_KHAC_KHUNG`) |
| Chọn trên thước (BH-P2) | `S_min` / `k_le` / `g` chọn **trên pilot** → số pilot của D / B **lạc quan**; Q4 là số không thiên lệch |
| Thử khô (BH-P3) | `--buoc thu` 4 box pilot |
| Số trích (BH-R8) | RPT-022 S1–S11 · SC-20261105-08 |

### 3.6 Chi phí
0 USD · GPU: b1 đã chạy (7 phút) · b2 v0.5: pilot × (A + 12 ô D) + Q4 × (A + D) lượt SAM 3 (~0,4 s / box) → ước **~15–20 phút** (v0.6, `--buoc kiem_nhap` — đếm, không mở nhãn Q4: box nháp pilot 147 → sau gộp 112–121 · Q4 161 → 133–144; SAM ≈ 15 lượt × ~120 box pilot + 3 lượt × ~136 box Q4 × ~0,4 s — V2) · E không GPU · Andy **~20 phút** (K3 5 phút + kiểm lỗi 15 phút).

## 4. Cách chạy
1. `--buoc thu` → `runs/ALN-EXP-030/thu/` (T7). **XONG**
2. `--buoc b1` → `runs/ALN-EXP-030/b1/` (mô tả, không khoá). **XONG** · `--buoc b1e` (v0.5) → E trên 76 box **XONG** · hình K3 (A / B / C / E) `make_fig_k3.py` **XONG**.
3. `--buoc b2` → pilot: chọn `g` → chọn cấu hình D → khoá `khoa_b2.json` → nhánh A / B / C / D / E pilot → **rồi** Q4 (đọc một lượt, ghi sổ) → `b2/ket_qua.json` + mask `.npz`.
4. `--buoc kiem_loi` → lưới 36 mask → Andy gõ nhãn lỗi. **BỎ (QĐ 148)**
5. `--buoc cham` → bảng D vs B + KTC + nhóm → README §5–7 + hình → báo cáo thử nghiệm + Word → sổ cái. **XONG** (chấm nằm trong b2; README v1.0 + Word + SC-20261105-15)
(`m3.py` v0.1 hiện chỉ có P1 cả ảnh cho box gold; v0.4 viết lại gọi `autoline.mask_obb` — code sau khi Andy duyệt README này.)

## 5. Kết quả
**Nhật ký:**
- 2026-11-04 thử `--buoc thu` (v0.1) → `run_exp` **TỪ CHỐI** (README DRAFT, AIMS §13.1 E2) — chưa chạy gì.
- 2026-11-05 (QĐ 143) `m3.py` v0.4 (`thu` · `b1`) · `mask_obb` FID-008 v0.3 (44 test). **`thu` (T7) ĐẠT** — run `run-20261105t134818z-467ae5`: 4 box P01 × A / B / C · tensor 1.008² · mask thô 288² · `mask_hw` = ảnh gốc · B hệ số 1 (không phóng), C 3,94 (S 256) · ~0,4 s / box · VRAM 1,1 GB. Nhận xét (V1, 4 box, 1 ảnh — không kết luận): bề rộng OBB 8–41 px (vết ~2,5 px theo S5) — mask phủ cả **dải sợi** trong box hơn là vệt xước; B / C mask dài hơn A.
  ![thử khô 4 box × A / B / C](figs/thu_4box_ABC.jpg)
  *Hàng A / B / C · cột box P01 b0–b3 · tím = mask SAM 3 · xanh = box người vẽ (prompt).*
- **Phát hiện luật chọn crop §3.2 suy biến** (trước khi chạy b1, Claude): b1 dùng **chính box người vẽ** làm prompt, nên box `fallback` / `uncertain` (giữ box gốc) có IoU = **1,0** với box người vẽ (thấy ở `thu`: B / C P01:b0 uncertain → IoU 1,0) → luật "trung vị IoU cao nhất" **thưởng cấu hình hỏng**. Chưa khoá gì; b1 chạy phần đo mô tả, luật chọn chờ Andy (§9.5).
- b1 lượt `run-20261105t134954z-815718` **FAILED** sau 8 ảnh: box người vẽ lố mép ảnh (y0 = −2,9) → `crop_vuong` dừng. Sửa `mask_obb.xu_ly`: kẹp box trong ảnh trước khi cắt (`box_goc` giữ nguyên) + test `test_box_vuot_mep_anh_duoc_kep` (đỏ → xanh, 47 test). Chạy lại lượt mới (cha = lượt lỗi).
- **b1 XONG** — run `run-20261105t135420z-7daf77` (cha `…815718`), 76 box pilot × 13 cấu hình, 417 s, VRAM 1,1 GB (V0, `runs/ALN-EXP-030/b1/ket_qua.json`):
  | Cấu hình | generated / uncertain | IoU tv (luật README) | IoU tv (fb = 0) | rộng OBB tv | tô cả sợi |
  |---|---|---|---|---|---|
  | A cả ảnh | 62 / 14 | 0,763 | 0,714 | 21,4 px | 24 |
  | B (6 cấu hình) | 52–58 / 18–24 | 0,732–0,794 | 0,623–0,708 | 19,0–20,0 px | 11–17 |
  | C S_min 128 / 256, k 1,2 | 35–37 / 39–41 | **1,000** | **0,000** | 16,8 px | 1–2 |
  | C còn lại | 46–53 / 23–30 | 0,772–0,831 | 0,548–0,623 | 17,8–18,5 px | 3–6 |
  ![b1](figs/b1_13_cau_hinh.png)
  *Trái: trạng thái OBB (uncertain gần hết do "> 3 mảnh"). Phải: bề rộng OBB trung vị — 17–21 px ở mọi cấu hình, vết ~2,5 px.*
  **Đọc (mô tả, chưa khoá):** (1) **xác nhận luật §3.2 suy biến** — luật README chọn C S128 / S256 k1,2 (IoU 1,000) đúng là cấu hình hỏng nhất (41 / 76 uncertain); (2) **không cấu hình nào làm mask mảnh như vết**: SAM 3 tô dải sợi chứa vết (17–21 px), crop / phóng chỉ hẹp đi ~3–4 px; (3) phóng mạnh (C, S nhỏ) → mask **vỡ mảnh**; (4) "tô cả sợi" giảm từ A 24 → B 11–17 → C 1–6. Theo luật đọc §3.2: C không ≫ B về IoU → nếu chọn theo (a) thì D dùng B.
- **QĐ 144 (v0.5 APPROVED)** → `mask_obb.loang` (FID-008 v0.4 §3.6, T10 viết trước, 54 test) · `m3.py --buoc b1e`. **b1e XONG** — run `run-20261105t181312z-82d2b5` (cha `…7daf77`), 76 box pilot, 3,8 s, không GPU (`runs/ALN-EXP-030/b1e/ket_qua.json`): **E** generated 41 · uncertain 2 · **fallback 33** (không có điểm gieo ≥ 3σₙ) · rộng OBB trung vị 12,0 px (generated: p10 4,2 · p25 6,7 · p75 26,8) · tô cả sợi 0.
  ![K3](figs/k3_20vet_ABCE.jpg)
  *K3: 20 vết pilot (seed 20261105) × A / B S256 k1,2 / C S256 k1,2 / E · tím = mask · vàng = OBB (chấm = uncertain) · xanh = box Andy vẽ. Andy xem, ghi nhận xét (không chấm số).*
  **Đọc (mô tả):** E bỏ sót cả vết tối rõ (P16:b3: vết 5 vs nền 76, lệch 71 < 3σₙ = 103; P08:b2, P11:b0, P12:b1) vì **σₙ = MAD trong box bị vân sợi / khe sợi làm phồng** (25–74 mức xám, V0 5 box) — giới hạn của luật §3.6 (giả định box = nền + nhiễu + vết mảnh), không phải lỗi code. Ước nhiễu bằng sai phân dọc trục thì ngược lại: 76 / 76 box vượt 3σ (gieo cả khe sợi) — chưa có cách nào được chứng minh. Ngưỡng **giữ nguyên** (ghi trước); đổi luật = FID v0.5 + Andy quyết.
- **b2 XONG** (QĐ 146) — run `run-20261105t185508z-78cea8` (cha `…82d2b5`), 17,3 phút, `runs/ALN-EXP-030/b2/ket_qua.json` · `khoa_b2.json` sha `1d6e3a70e800…` ghi **trước** khi mở nhãn Q4 (sổ `so_doc_q4.jsonl`). Nháp Stage 1: pilot 147 box / 23 ảnh · Q4 161 / 30.
  - **Chọn trên pilot:** g: R @ 0,5 B = 0,276 (g 0,5) = 0,276 (g 1) > 0,250 (g 1,5) → hoà → **g 0,5**. D (12 ô): B S256 k1,2 = B S256 k2,0 = 0,342 (cao nhất) → ít uncertain → **B S256 k2,0** (21 uncertain). C (phóng) 0,276–0,289; B S128 0,316 · S512 0,303.
  - **Số chính (R @ IoU 0,5 box thẳng, KTC 95 % theo lượt quay):**
  | Nhánh | Pilot R (KTC) | Pilot P | Q4 R (KTC) | Q4 P | − B pilot (KTC cặp) | − B Q4 (KTC cặp) |
  |---|---|---|---|---|---|---|
  | **A nháp thô** | **0,408** (0,306–0,494) | 0,211 | **0,164** (0,074–0,254) | 0,056 | — | — |
  | B gộp + co | 0,276 (0,178–0,368) | 0,174 | 0,109 (0,029–0,176) | 0,042 | — | — |
  | C SAM cả ảnh | 0,355 (0,240–0,466) | 0,223 | 0,109 (0,041–0,179) | 0,042 | +0,079 (−0,013 … 0,171) | +0,000 (−0,048 … 0,061) |
  | **D** SAM crop (khoá) | 0,342 (0,261–0,434) | 0,215 | 0,091 (0,024–0,163) | 0,035 | **+0,066** (0,024 … 0,129) | **−0,018** (−0,077 … 0,054) |
  | **E** loang | 0,289 (0,211–0,375) | 0,182 | 0,073 (0,000–0,136) | 0,028 | **+0,013** (−0,098 … 0,115) | **−0,036** (−0,088 … 0,000) |
  ![b2](figs/b2_R05_nhanh.png)
  *R @ 0,5 theo nhánh; "gộp g 0,5" (gạch chéo) = chẩn đoán sau chấm, không KTC.*
  - **Chẩn đoán sau chấm (mô tả, không chọn gì; Q4 đọc lại 1 lần, ghi sổ):** box gộp không co: pilot **0,382** · Q4 **0,127** → chuỗi A → gộp → co: pilot 0,408 → 0,382 → 0,276 · Q4 0,164 → 0,127 → 0,109. SAM (C / D) so với box gộp: pilot 0,355 / 0,342 < 0,382 · Q4 0,109 / 0,091 < 0,127.
  - **Số phụ v0.6:** (1) ra OBB: C 108 + 13 unc / 121 (pilot) · D 100 + 21 · E 60 gen + 56 fallback + 5 unc; IoU tv của box `generated` với box người vẽ trước / sau: 0,03–0,09 / 0,01–0,05 (đa số box nháp là FP, không nằm trên vết — chất lượng có điều kiện không phân biệt được nhánh). (2) Theo vết (so với box gộp, pilot · Q4): B lên 0 / rớt 8 · 0 / 1; C 1 / 3 · 0 / 1; D 2 / 5 · 0 / 2; E 1 / 8 · 0 / 3 — **làm xấu nhiều hơn làm tốt ở mọi nhánh**. (3) Tầng E: tỉ số < 3 → 0 generated (55 / 121 box pilot, 60 / 144 Q4); 3–6 và ≥ 6 → Δ IoU trung vị ≈ 0 (−0,02 … 0), rớt 7 + 1 (pilot) — không tầng nào E giúp. Theo σₙ: < 15 rớt 3, 15–40 rớt 5, ≥ 40 lên 1. (4) Thời gian / box: B 23 ms · E 35–37 ms · C / D 430–490 ms (GPU). T8 (P1 ↔ P2, IoU đa giác OBB): pilot tv 0,80 (p10 0,58) · Q4 tv 0,81 (p10 0,64).
  - Theo nhóm vết (pilot, A → D): dài < 100: 11 → 12 / 21 · 100–300: 15 → 10 / 38 · > 300: 5 → 4 / 17 · xoay 4 → 3 / 19.
- **Lệch kế hoạch (QĐ 148):** bước **kiểm lỗi mask** 36 mẫu nhánh D (`--buoc kiem_loi`, §3.4) **không chạy** — Andy bỏ vì D không hơn B và B không hơn A; làm lại nếu sau này khách cần mask.

**Kết quả theo luật ghi trước (§3.4) — KHÔNG ĐẠT** (V0, số máy): D − B Q4 −0,018 và E − B Q4 −0,036 đều **< +0,05** → "SAM / loang không đáng cho OBB". Ngoài luật: box nháp thô **A cao nhất** ở cả hai thước (pilot 0,408 · Q4 0,164).

### Giới hạn gold E3
v0.4 **không đọc gold E3** (QĐ 140). `CUNG_VIDEO_KHAC_KHUNG`: pilot và Q4 cùng các lượt quay (khác cụm khung) — không phải độc lập theo video. Một người (Andy) vẽ box, xem K3 và gõ nhãn lỗi. Không có mask người vẽ → không có số chất lượng mask, chỉ số hình học box / OBB.

## 6. Đánh giá, bài học
**Kết luận (QĐ 148 — chốt):**
1. **D − B** (so sánh chính): pilot +0,066 (KTC 0,024–0,129, pilot lạc quan) · Q4 −0,018 (KTC −0,077–0,054) → vùng **< +0,05** theo §3.4 → "SAM không đáng cho OBB".
2. **E − B** (so sánh thứ 2): pilot +0,013 · Q4 −0,036 → **< +0,05** → loang không đáng.
3. **Ngoài luật đọc (phát hiện, V0):** luật §3.4 giả định B ≥ A — **sai**: nháp thô **A cao nhất** ở cả hai thước (Q4 0,164 vs B 0,109). Mọi bước làm box gọn hơn (gộp · co · SAM · loang) đều **kéo R @ 0,5 xuống** so với box Andy vẽ; co bề ngang hại nhất (pilot −0,106). ~~Lý do khả dĩ (V3): box Andy rộng hơn vết~~ — **đính chính (EXP-036 v1.0):** nới box máy làm R giảm (× 1,5 → 0,395 · × 2 → 0,211) → bề ngang không phải nguyên nhân chính; lệch chủ yếu do máy **bắt thiếu chiều dài vết dài** (`ngan` 12 · `sot` 10 / 54 vết dài). R tâm A 0,76–0,78: máy tìm đúng chỗ, lệch ở hình box.
4. → **Stage 1 (FID-009 phần B) giữ box nháp thô A** — không gộp / co / SAM / loang cho box (QĐ 148). `mask_obb.py` (FID-008 v0.4) giữ làm công cụ hình học tuỳ chọn. Mask SAM (nếu khách cần mask) là việc khác (U2, FID-014 §3.15; câu hỏi James ALN-183).
5. **Phạm vi:** chỉ các cấu hình đã thử, pilot + Q4 cùng tập lượt quay (`CUNG_VIDEO_KHAC_KHUNG`); "gộp" là chẩn đoán sau chấm (Q4 đọc lại 1 lần, ghi sổ) — không phải kiểm định ghi trước. Không khẳng định mọi cách hậu xử lý đều vô ích.
6. **Hướng tiếp:** lệch box nằm ở **chiều dài vết dài** (EXP-036) → việc của detector / dữ liệu (đề xuất ALN-187, để sau), không phải của hậu xử lý.

**Bài học:**
- Luật đọc 3 vùng chỉ so với B, không có ô "B < A" → lần sau ghi trước cả so sánh với **đường cơ sở (baseline) A**.
- "Gọn hơn" ≠ "khớp người hơn": thước là box người vẽ theo quy ước của họ — tối ưu bề rộng tới vết thật đo một thứ khác.

## 9. Tờ trình duyệt — tổng hợp (đọc phần này là đủ để quyết)
### 9.1. Việc gì, vì sao
QĐ 140 chọn U1: mask SAM 3 chỉ dùng để làm **box / OBB gọn hơn** cho vết mảnh dài. Lo ngại chính (RPT-022): SAM 3 ép ảnh về 1.008², vết LineVue chỉ ~2,5 px → có thể **không thấy**. EXP-030 v0.4 đo điều đó (bước 1), rồi so **SAM 3 → OBB** với **gộp hình học không SAM** trên box nháp thật (bước 2). Nếu SAM không hơn rõ → Stage 1 bỏ SAM cho OBB, đỡ GPU và độ phức tạp.

### 9.2. Thay đổi so với v0.3 (QĐ 134)
| | v0.3 | v0.4 |
|---|---|---|
| Hướng | mask giao khách? (Đ / S / H) | mask trung gian → OBB (U1, QĐ 140) |
| Thước | gold E3 + Q4 (box gold làm prompt) | **pilot OOF + Q4, không đọc E3** |
| Bước 1 | thử khô 4 box | thử khô + **kiểm độ phân giải 76 box × A / B / C** + chọn crop |
| Bước 2 | lưới 230 ô Andy chấm | **4 nhánh A / B / C / D**, số máy R @ 0,5, D vs B |
| Andy | ~25–30 phút | ~20 phút |

### 9.3. Andy cần quyết
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | ~~IoU đa giác là điều kiện~~ → **QĐ 142:** số chính box thẳng (AABB), không cần code mới. IoU đa giác (OBB ↔ box xoay người vẽ) chỉ là số phụ — làm không? (cần thêm `iou_da_giac` vào `score.py` + FID-000 v0.10 N12a) | **Để sau** — không chặn v0.4 |
| 2 | **FID-008 §3.1 gộp B và C** (cả hai "processor phóng lên 1.008"), khác RPT-022 §3.2 (B giữ cỡ gốc). Sửa FID-008 → **v0.3**: `crop` = đặt crop vào khung 1.008 **không phóng** (S ≤ 1.008) | **Sửa theo RPT-022** (thiếu B thì không trả lời được "lợi ích do crop hay do phóng") |
| 3 | Lưới chọn crop `S_min {128, 256, 512}` × `k_le {1,2 · 2,0}` + luật chọn trung vị IoU trên pilot | **Duyệt** |
| 4 | Thăm dò không đọc E3; ngưỡng +0,10 / +0,05 chỉ là cách đọc (QĐ 140) | **Giữ** |
| 5 | Duyệt README v0.4 để code `m3.py` v0.4 + chạy | **Duyệt** |

### 9.5. Câu mới sau `thu` (2026-11-05) — luật chọn crop
Luật §3.2 suy biến (fallback = box gốc = prompt → IoU 1). Hai cách sửa:
| Cách | Nội dung | Ưu / nhược |
|---|---|---|
| **(a)** | giữ b1 làm thước chọn, nhưng `fallback` / `uncertain` tính IoU = 0 | sửa nhỏ; vẫn so OBB với chính box làm prompt (đo "SAM co box bao nhiêu", không đo đúng / sai) |
| **(b) — khuyến nghị** | b1 **chỉ mô tả** (độ phân giải, bề rộng, tô cả sợi); chọn `S_min` / `k_le` cho D bằng **R @ 0,5 nhánh D trên pilot OOF** (cùng cách chọn `g`), khoá trước khi đọc Q4 | chọn bằng đúng số chính; thêm ~10 phút GPU; số pilot của D lạc quan hơn (đã ghi §3.5), Q4 vẫn sạch |

### 9.6. v0.5 — Andy cần quyết (một lần)
Andy đã nói: (b) được khuyến nghị · *"phương án tô màu theo vết nước hay dầu loang thì sao"* → thêm nhánh E → *"ok"*.
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | Luật chọn crop: **(b)** b1 chỉ mô tả; D chọn trong 12 ô bằng R @ 0,5 nhánh D trên pilot, khoá trước Q4 (§3.3) | **Duyệt (b)** |
| 2 | **Nhánh E loang cục bộ** + so sánh ghi trước thứ 2 **E vs B** (§3.3 / §3.4) | **Duyệt** |
| 3 | **FID-008 v0.4** §3.6 (luật loang, ngưỡng V3 PROVISIONAL: k_gieo 3 · k_loang 1,5 · σ 1 px · phần giữa 80 %) + T10 | **Duyệt** |
| 4 | Duyệt README v0.5 để code `loang` (test trước) + `m3.py` b1e / b2 và chạy | **Duyệt** |

### 9.7. v0.6 — Andy duyệt (QĐ 145: "dong y a")
Thay đổi duy nhất so với v0.5: §3.4 thêm 4 mục **số phụ ghi trước** (theo đánh giá GPT `docs/records/Andy_Note/GPT.md` + phân tích Claude). Nhánh E giữ nguyên (QĐ 145). GPT đề xuất "vẽ OBB tham chiếu độc lập" — **không cần**: b2 chạy trên box nháp máy, thước = box Andy vẽ mù (đã độc lập), Q4 chưa đọc. **Câu duy nhất:** duyệt README v0.6 để chạy b2 → **Duyệt**.

### 9.8. Sau b2 — Andy đã quyết (QĐ 148: cả 3 câu theo khuyến nghị)
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | Bước **kiểm lỗi mask** 36 mẫu nhánh D (Andy ~15 phút, README §3.4) — còn cần không khi D không hơn B và B không hơn A? | **Bỏ** (ghi lệch kế hoạch trong báo cáo); làm lại nếu sau này cần mask cho khách |
| 2 | Stage 1 phần B: dùng **box nháp thô** (không gộp / co / SAM / loang) | **Đồng ý** → cập nhật FID-009 |
| 3 | Đóng EXP-030 bằng báo cáo thử nghiệm (README §5–7 + Word) + sổ cái | **Đồng ý** |

### 9.4. Sau khi duyệt
FID-008 v0.3 (câu 2) — test trước → `m3.py` v0.4 → `thu` → b1 (+ hình K3 cho Andy) → khoá → b2 → kiểm lỗi (Andy) → chấm → báo cáo + sổ cái → đề xuất Stage 1 (FID-009 phần B: SAM hay hình học).

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-05 | **QĐ 148** ([nguồn](../../docs/records/source/20261105_andy_aln_qd148_khep_buoc7_dong_exp030.md)) — §9.8 cả 3 câu: bỏ kiểm lỗi mask (lệch kế hoạch §5) · Stage 1 giữ box nháp thô A · đóng. §5 kết luận KHÔNG ĐẠT · §6 chốt · Word `ALN-EXP-030_BAO_CAO_THU_NGHIEM_v1.0.docx` |
| v0.6 APPROVED | 2026-11-05 | **QĐ 146** — Andy "duyệt" ([nguồn](../../docs/records/source/20261105_andy_aln_qd146_duyet_exp030_v06.md)) |
| v0.6 DRAFT | 2026-11-05 | **QĐ 145** ([nguồn](../../docs/records/source/20261105_andy_aln_qd145_giu_e_them_so_phu_b2.md)) — giữ E như ghi trước; §3.4 thêm 4 mục số phụ ghi trước (tỉ lệ ra OBB + chất lượng có điều kiện · cải thiện / làm xấu theo vết · phân tầng E σₙ / d_max · khoá sha) · §9.7. **Chờ Andy duyệt** |
| v0.5 APPROVED | 2026-11-05 | **QĐ 144** — Andy "…ALN-EXP-030…/README.md …ALN-FID-008…md duyêt" ([nguồn](../../docs/records/source/20261105_andy_aln_qd144_duyet_exp030_v05_fid008_v04.md)); §9.6 cả 4 câu theo khuyến nghị |
| v0.5 DRAFT | 2026-11-05 | Sau b1: bỏ luật chọn crop suy biến → (b) chọn D trên pilot bằng R @ 0,5 (§3.2 / §3.3) · **nhánh E loang cục bộ** (FID-008 v0.4 §3.6) + so sánh ghi trước E vs B · thứ tự khoá `khoa_b2.json` trước Q4 · chi phí cập nhật · §9.6. **Chờ Andy duyệt** (QĐ 109) |
| v0.4 APPROVED | 2026-11-05 | **QĐ 143** — Andy "duyệt … README EXP-030 v0.4 và sửa FID-008 lên v0.3 …" ([nguồn](../../docs/records/source/20261105_andy_aln_qd143_duyet_exp030_v04_fid008_v03.md)); §9.3 theo khuyến nghị (câu 1 để sau · câu 2 FID-008 v0.3 · câu 3–5 duyệt) |
| v0.4 DRAFT | 2026-11-05 | Viết lại theo **QĐ 140** (RPT-022 §3) + **QĐ 141** (FID-008 v0.2 đã code): thăm dò pilot OOF + Q4, không đọc E3 · bước 1 kiểm độ phân giải A / B / C + chọn crop trên pilot · bước 2 bốn nhánh, D vs B, KTC theo lượt quay · kiểm lỗi mask 36 mẫu · 2 câu mới (IoU đa giác · B ≠ C trong FID-008). Nhãn pilot / Q4 dùng bản ALN-176. Andy "ok v4" = cho viết. Cùng ngày: **QĐ 142** → số chính box thẳng (AABB), IoU đa giác thành số phụ tuỳ chọn. **Chờ Andy duyệt chính README này** (QĐ 109) |
| v0.3 DRAFT | 2026-11-05 | Theo **QĐ 134**: thêm Q4 (55 box) → 115 box × P1 / P2 = 230 ô · N6 · luật Đ PROVISIONAL — **thay bởi v0.4 (QĐ 140)** |
| v0.2 + tờ trình | 2026-11-04 | §9 tờ trình: 3 kiểu prompt · N6 / N12 · E3 + Q4 |
| v0.2 | 2026-11-04 | QĐ 119 / CONS-044 v1.1: 3 kiểu prompt · lưới xáo / ẩn kiểu · số đo máy |
| v0.1 | 2026-11-04 | DRAFT — bảng kết quả trước §2 + `m3.py` (P1); `run_exp` từ chối khi DRAFT |
