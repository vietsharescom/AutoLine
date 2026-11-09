# ALN-EXP-049 — Train lại RF-DETR lượt 1 (ALN-199): pilot 23 + L01 10 + 13 box Andy xác nhận, công thức `p23_hydro1` giữ nguyên
ID: ALN-EXP-049 | Version: v1.0 | Status: DONE (QĐ 198 — chạy `045816z-5e46cd`: **KÉM HƠN** model cũ, giữ `p23_hydro1`) | Date: 2026-11-08
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 194 / 196 / 198 ([nguồn](../../docs/records/source/20261108_andy_aln_qd198_train_luot1_khong_cvat.md)) · [ALN-RPT-033](../../docs/records/reports/ALN-RPT-033_20261108_KIEM_GO_NOGO_ALN199/README.md) · [ALN-EXP-027](../ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) (công thức) · [ALN-EXP-048](../ALN-EXP-048_20261108_LOC_RAC/README.md) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-049 -- python experiments/ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/t.py --buoc tat_ca` | Phần nặng: `runs/ALN-199/`
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? LineVue pilot (Andy vẽ) + L01 (Andy kiểm nháp) + 13 box máy Andy xác nhận — ghi nguồn từng box | Chỉ số chính: **thao tác người / ảnh** (pipeline B0) trên Q4 + R@0,3 · R tâm · P@0,3
Stage: 0
Backlog: **ALN-199** · 0 USD · GPU máy (~25–30 phút ước)

## 1. Mục tiêu
Thêm ảnh (23 → 33) + 13 vết Andy đã xác nhận có giúp detector bắt nhiều vết hơn / ít rác hơn, và giảm thao tác người của pipeline hiện hành (B0) không?

## 2. Kế hoạch (khoá trước)
- **Dữ liệu train:** pilot 23 ảnh (bỏ P17 / P19 — QĐ 114) · L01 10 ảnh (`stage1_L01_khoa_20261105_qd138.json`) · 13 box `vet_chua_ve` (pilot 12 · L01 1; nguồn `may_andy_xac_nhan`; không có lớp → lớp tạm `long scratch`, chấm không theo lớp). **Không** E2 · E3 · Q4 · `_09` · `_14` · task 56.
- **Công thức = `p23_hydro1` (EXP-027):** RFDETRSmall · khởi tạo `rfdetr_hydro_cal_production` (Hydro 1 lớp, sha `df4ef674…`) · đầu 4 lớp · ô 512 chồng 10 % trên dải cáp · lặp lớp hiếm × 2 · 15 epoch · batch 2 × 8 · lr 1e-4 · **checkpoint cuối** (valid = 6 ô train, không chọn) · seed 0 / 1 / 2 · guard `preflight("train")`.
- **Đánh giá (Q4 30 ảnh, 3 seed, thước cũ + thước + audit):** model cũ `p23_hydro1` vs mới `p33_hydro1`, cùng ảnh / seed / thước / cấu hình `stage1_nhap.yaml` (không đổi U2 / NMS / ngưỡng): (a) **chỉ detector** = pipeline B0 bỏ nhánh GPT; (b) **pipeline B0** đủ. Báo P / R / F1 @0,3 · P / R @0,5 · R tâm · box / ảnh · thao tác / xoá / vẽ thêm · Δ thao tác p33 − p23 + KTC 95 % bootstrap theo video · theo video.
- **Kết luận (chọn tay):** **TỐT HƠN (chỉ hướng)** = thao tác B0 giảm (KTC < 0 ≥ 2 / 3 seed) và R@0,3 / R tâm không giảm > 0,02 · **KÉM HƠN** = thao tác tăng (KTC > 0) hoặc R tâm giảm > 0,05 · còn lại **KHÔNG KHÁC**. Không đổi cấu hình vận hành — Andy quyết.
- **Giới hạn (ghi trước):** Q4 cùng 13 video với ảnh train → không độc lập theo video; chấm độc lập cuối = 10 điểm `_09` (QĐ 154, 1 lần, chỉ khi chọn model cuối). Thước cũ thiếu ~22–30 % vết.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test trước: `tests/test_train_p33.py` — gộp nhãn bỏ P17 / P19, thêm audit đúng ảnh + nguồn, không ảnh Q4 / E3.

## 4. Kết quả
**Phát hiện khi chạy (V1, ghi trước khi có số):** nhãn pilot nạp qua `S0.nap()` → `A.nap()` = **bản EXP-019 / E1 khoá b3** (cùng bản `p23_hydro1` đã train) — 76 box, toạ độ **trùng khớp** bản khoá `pilot_t11_khoa_20261105_qd138.json` nhưng **lớp khác ở 9 ảnh** (P02 · P05 · P10 · P11 · P12 · P14 · P22 · P23 · P24): bản cũ crushed 32 / long scratch 35, bản QĐ 138 crushed 12 / long scratch 55 (ALN-176 sửa crushed). Giữ bản cũ cho lượt này: (1) đúng nhãn model cũ đã học → so p23 ↔ p33 chỉ khác phần dữ liệu thêm; (2) pipeline + chấm không theo lớp. **Lượt train chính thức phải dùng bản QĐ 138.** L01 dùng bản khoá QĐ 138.
Dữ liệu dựng: 33 ảnh · 149 box (long scratch 101 · crushed 38 · deposit 9 · welded 1; nguồn: Andy vẽ 76 · Andy kiểm nháp 60 · máy Andy xác nhận 13) · 99 ô + 12 ô lặp lớp hiếm → train 111 ô / 245 box.
Test `tests/test_train_p33.py` viết cùng lượt với code (không chạy đỏ trước) — ghi nhận lệch quy trình test-trước.

**Run `045816z-5e46cd` (V0, `ket_qua.json`)** — train 3 seed RTX 2060: 407 / 395 / 401 s, VRAM đỉnh 4,6–4,7 GB · 0 USD, 0 lượt GPT (box GPT đọc tệp đã lưu).
**Q4 30 ảnh, trung bình 3 seed, thước cũ (thước + audit cùng chiều):**
| Model · nhánh | Thao tác / ảnh | Xoá / ảnh | Vẽ thêm / ảnh | Box / ảnh | P@0,3 | R@0,3 | F1@0,3 | P / R @0,5 | R tâm |
|---|---|---|---|---|---|---|---|---|---|
| p23 (cũ) · chỉ detector | **3,10** | 1,97 | 0,61 | 3,21 | **0,223** | **0,382** | **0,281** | 0,131 / 0,224 | 0,673 |
| p33 (mới) · chỉ detector | 4,64 | 3,42 | 0,47 | 4,89 | 0,127 | 0,333 | 0,184 | 0,068 / 0,176 | **0,758** |
| p23 (cũ) · pipeline B0 | **4,19** | 3,07 | 0,43 | 4,53 | **0,159** | **0,388** | **0,226** | 0,060 / 0,146 | 0,770 |
| p33 (mới) · pipeline B0 | 4,89 | 3,72 | 0,42 | 5,20 | 0,130 | 0,364 | 0,191 | 0,050 / 0,139 | **0,782** |
Δ thao tác p33 − p23 (KTC 95 % bootstrap video), 3 seed: **chỉ detector** +0,77 [0,07; 1,48] · +2,17 [1,42; 2,88] · +1,70 [1,03; 2,31] · **pipeline B0** +0,10 [−0,44; 0,56] · +1,17 [0,23; 2,00] · +0,83 [0,37; 1,24].
**Chẩn đoán (ngoài tiêu chí, V2 — tương quan, chưa kiểm nhân quả):** box thô ≥ 0,3 / ảnh p23 2,02 → p33 **4,38** (≥ 0,5: 0,13 → 0,56) · cạnh ngắn trung vị box ≥ 0,3: 28,9 → 24,1 px · nhãn L01 dày + ngắn hơn pilot (6,0 box / ảnh, dài trung vị 124 px vs pilot 3,3 / ảnh, 180 px). → Model mới tự tin hơn + chia vết thành đoạn ngắn hơn. **[Sửa 09/11 theo EXP-053]** cơ chế đúng: gate 0,3 tính **theo ảnh** — model mới cho nhiều **ảnh** qua gate hơn (≈ 0,53 → 0,78), mỗi ảnh qua gate nhận tới 7 box RF bất kể điểm (top-k 7); câu cũ "nhiều box qua gate" mô tả sai cơ chế.

## 5. Kết luận: **KHÔNG ĐẠT — KÉM HƠN** (theo tiêu chí khoá §2: thao tác pipeline B0 tăng, KTC > 0 ở 2 / 3 seed)
**KHÔNG ĐẠT** — model mới tốn thêm thao tác người so model cũ.
![so sánh p23 vs p33](figs/exp049_so_sanh.png)
- Thêm L01 + 13 vết làm detector **bắt nhiều vết theo tâm hơn** (R tâm chỉ detector 0,67 → 0,76) nhưng **ra nhiều box hơn hẳn** (3,2 → 4,9 / ảnh) → precision giảm (0,22 → 0,13), thao tác người tăng (B0 4,19 → 4,89). **Giữ model cũ `p23_hydro1`** — không đổi cấu hình vận hành.
- Nguyên nhân nghi (chưa kiểm): (1) **ngưỡng gate 0,3 chọn cho thang điểm model cũ** — model mới điểm cao hơn; (2) **kiểu nhãn L01** (đoạn ngắn, dày) khác pilot → model học chia vết. Hai giả thuyết này là biến thể riêng (cần README): chọn lại gate theo out-of-fold pilot · train không L01.
- Giới hạn: Q4 cùng video ảnh train → chỉ hướng; thước cũ; nhãn pilot bản cũ (lớp) như model cũ.

## 6. Đánh giá, bài học
- **Thêm ảnh chưa chắc giúp:** 10 ảnh L01 được vẽ kiểu khác pilot (đoạn ngắn, dày — Andy kiểm nháp máy) → model học kiểu đó, ra nhiều box ngắn → nhiều xoá. Nhãn train phải **cùng một quy ước vẽ** (REF-016 protocol v1) trước khi gộp.
- **Ngưỡng gate gắn với model:** gate 0,3 chọn cho thang điểm `p23`; đổi model mà giữ gate thì số box đổi theo → so sánh "chỉ đổi dữ liệu" vẫn lẫn hiệu ứng thang điểm. Lần sau: báo thêm so sánh ở **cùng số box / ảnh** (chẩn đoán) hoặc biến thể chọn lại gate trên out-of-fold pilot (README riêng).
- Train rẻ (~7 phút / seed, 0 USD, máy Andy) → thử biến thể nhanh, nhưng mỗi biến thể vẫn cần README + tiêu chí khoá trước.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | Run `045816z-5e46cd`: p33 KÉM HƠN p23 — B0 4,89 vs 4,19 thao tác / ảnh (KTC > 0 2 / 3 seed); R tâm tăng nhẹ, precision giảm; chẩn đoán: model mới tự tin hơn + box ngắn hơn |
| v0.1 APPROVED | 2026-11-08 | QĐ 198 — kế hoạch lượt 1 |
