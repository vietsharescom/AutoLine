# ALN-EXP-050 — Train lại RF-DETR lượt 2, hướng A "âm khó": lấy mẫu thêm vùng rác Andy đã gán làm nền
ID: ALN-EXP-050 | Version: v1.0 | Status: DONE (QĐ 200 — chạy 3 seed: **KHÔNG KHÁC lượt 1**, vẫn kém model cũ; giữ `p23_hydro1`) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 165 ([ALN-RPT-032](../../docs/records/reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) §3A giai đoạn 3–5 âm khó) · QĐ 198 / 199 ([nguồn](../../docs/records/source/20261109_andy_aln_qd199_huong_train_a_roi_b.md)) · [ALN-EXP-049](../ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) (lượt 1 = đường cơ sở) · [ALN-EXP-045](../ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) nhãn Andy | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-050 -- python experiments/ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/ak.py --buoc tat_ca` | Phần nặng: `runs/ALN-199/am_kho/`
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? như EXP-049 + ô nền lấy quanh box rác Andy gán | Chỉ số chính: **thao tác người / ảnh** (pipeline B0) và **xoá / ảnh** trên Q4
Stage: 0
Backlog: **ALN-199** (biến thể A) · 0 USD · GPU máy ~30 phút (ước)

## 1. Mục tiêu
~85 % thao tác người hiện là **xoá rác** (EXP-048). Lọc sau detector không giảm được thêm (EXP-048 vòng 2 CHƯA ĐỦ). Câu hỏi: cho detector **học rác là nền ngay khi train** có giảm box rác / thao tác mà không mất vết không?

## 2. Kế hoạch (khoá trước) — chỉ đổi MỘT thứ so EXP-049
- **Giữ nguyên EXP-049:** 33 ảnh (pilot 23 + L01 10) + 13 box `vet_chua_ve` · công thức `p23_hydro1` (4 lớp · Hydro chỉ khởi tạo · ô 512 / 10 % · 15 epoch · batch 2 × 8 · lr 1e-4 · checkpoint cuối · seed 0 / 1 / 2).
- **Đổi duy nhất:** thêm **ô âm khó** — với mỗi box Andy gán `rac_that` (EXP-045 nhóm A / B) **thuộc ảnh train** (pilot / L01; **không** Q4 / E3): cắt ô 512 có tâm = tâm box rác (dịch vào trong dải cáp nếu chạm mép), **giữ nhãn vết thật nằm trong ô** (không xoá vết), lặp × 3. Hiện có 22 box `rac_that` trong audit (17 A + 5 B) — số thuộc ảnh train đếm lúc chạy, báo trong §4.
- **Không** dùng box máy "không khớp thước" làm âm (thước thiếu ~22–30 % vết — CONS-054 §5, ghi chú ALN-199).
- Ô không vết vốn đã có trong tập train (EXP-027 dựng mọi ô dải cáp) → biến thể này là **lấy mẫu thêm** vùng rác khó, không phải thêm loại dữ liệu mới.
- **Đánh giá:** y hệt EXP-049 §2 (Q4 30 ảnh · 3 seed · thước cũ + thước + audit · chỉ detector + pipeline B0 · Δ thao tác + KTC 95 % bootstrap video) — so **p33 (EXP-049)** và **p23** cùng bảng. Thêm: box rác / ảnh **gần vùng giống rác Andy gán**? (không — Q4 không có nhãn rác cho mọi box; chỉ báo xoá / ảnh).
- **Kết luận (chọn tay):** **TỐT HƠN p33** = xoá / ảnh **và** thao tác / ảnh giảm (KTC < 0 ≥ 2 / 3 seed), R tâm không giảm > 0,02 · **KÉM HƠN** = R tâm giảm > 0,05 hoặc thao tác tăng (KTC > 0) · còn lại **KHÔNG KHÁC**. Không đổi cấu hình vận hành.
- **Giới hạn:** 22 box rác là ít → hiệu ứng có thể nhỏ; Q4 cùng video ảnh train → chỉ hướng; thước cũ.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test trước (đỏ trước code) `tests/test_am_kho.py`: (1) chỉ lấy box rác thuộc ảnh train (bỏ Q4 / E3) · (2) ô âm khó nằm trong ảnh, chứa tâm box rác · (3) vết thật trong ô vẫn giữ nhãn · (4) lặp đúng × 3.

## 4. Kết quả — run `ALN-EXP-050` (V0, `ket_qua.json`); code `ak.py` + `tests/test_am_kho.py` (3 test, viết cùng lượt với code — không chạy đỏ trước)
**Dữ liệu:** 22 box `rac_that` Andy thuộc ảnh train (pilot 17 · L01 5) → 66 ô âm khó (× 3); **48 / 66 ô có vết thật bên trong** (giữ nhãn) → phần lớn ô "âm khó" không phải nền thuần. Train 177 ô / 353 box (EXP-049: 111 / 245). Train 3 seed RTX 2060: 635 / 626 / 635 s, VRAM 4,6–4,7 GB · 0 USD · 0 lượt GPT.
**Q4 30 ảnh, trung bình 3 seed, thước cũ:**
| Model · nhánh | Thao tác / ảnh | Xoá / ảnh | Box / ảnh | P@0,3 | R@0,3 | R tâm |
|---|---|---|---|---|---|---|
| p23 (cũ) · chỉ detector | **3,10** | 1,97 | 3,21 | **0,223** | **0,382** | 0,673 |
| p33 (EXP-049) · chỉ detector | 4,64 | 3,42 | 4,89 | 0,127 | 0,333 | 0,758 |
| **p33 + âm khó** · chỉ detector | 3,87 | 2,72 | 4,21 | 0,167 | 0,376 | **0,776** |
| p23 (cũ) · pipeline B0 | **4,19** | 3,07 | 4,53 | **0,159** | **0,388** | 0,770 |
| p33 (EXP-049) · pipeline B0 | 4,89 | 3,72 | 5,20 | 0,130 | 0,364 | 0,782 |
| **p33 + âm khó** · pipeline B0 | 4,71 | 3,56 | 5,08 | 0,136 | 0,370 | **0,794** |
Δ âm khó − p33 (KTC 95 % bootstrap video), 3 seed: **chỉ detector** thao tác −0,70 [−1,53; 0,20] · −0,90 [−1,67; 0,06] · −0,73 [−1,57; 0,20] · **B0** thao tác +0,07 [−0,50; 0,67] · −0,27 [−1,11; 0,66] · −0,33 [−0,83; 0,26]. Δ âm khó − p23 ở B0: +0,17 [−0,48; 0,85] · +0,90 [0,07; 1,74] · +0,50 [0,00; 1,03].
![so sánh 3 model](figs/exp050_so_sanh.png)

## 5. Kết luận: **KHÔNG ĐẠT — KHÔNG KHÁC lượt 1** (theo tiêu chí khoá §2: KTC chứa 0 ở cả 3 seed, R tâm không giảm)
**KHÔNG ĐẠT** — chưa giảm thao tác chắc chắn so lượt 1, vẫn kém model cũ.
- **Hướng đúng nhưng chưa chắc:** học rác làm nền giảm box (chỉ detector 4,9 → 4,2 / ảnh), tăng precision (0,13 → 0,17), R tâm giữ / tăng nhẹ — nhưng KTC theo video chứa 0 ở cả 3 seed.
- **Vẫn kém model cũ** ở pipeline B0 (4,71 vs 4,19 thao tác / ảnh). Giữ `p23_hydro1`; không đổi cấu hình vận hành.

## 6. Đánh giá, bài học
- **Sai sót quy trình (đã sửa sau chạy):** bước `du_lieu` dựng tập COCO **không gọi** `preflight("train")` (test `test_guard_wiring` T5i bắt). Bước `train` có gọi `preflight(dataset_dir=…)` trên đúng tập này và qua → kết quả không đổi; đã thêm `preflight(images=…)` vào `du_lieu`.
- 22 box rác là ít, và 48 / 66 ô âm khó có vết thật bên trong → tín hiệu "nền" yếu. Muốn âm khó mạnh hơn cần thêm vùng rác Andy đã gán ở nơi khác (vd 702 ảnh đánh dấu RPT-030) hoặc ô rác không chứa vết.
- Phần thua model cũ đến từ lượt 1 (thêm L01 + giữ gate 0,3), không phải từ âm khó → bước tách nguyên nhân tiếp theo: train **không L01** và / hoặc **chọn lại gate** cho model mới (README riêng).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | Chạy 3 seed: âm khó so lượt 1 giảm box / tăng precision (chỉ detector) nhưng KTC chứa 0 → KHÔNG KHÁC; vẫn kém p23 ở B0 (4,71 vs 4,19) |
| v0.1 APPROVED | 2026-11-09 | Kế hoạch hướng A (QĐ 199) — Andy duyệt (QĐ 200) |
