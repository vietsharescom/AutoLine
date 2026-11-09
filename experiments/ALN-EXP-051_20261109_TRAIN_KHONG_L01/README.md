# ALN-EXP-051 — Train lại RF-DETR lượt 3: KHÔNG L01 (pilot 23 + 12 vết Andy xác nhận + âm khó pilot) — tách nguyên nhân lượt 1 kém
ID: ALN-EXP-051 | Version: v1.0 | Status: DONE (QĐ 202 — run `103620z-2b7f76`: ngang p23 theo tiêu chí, trung bình kém hơn; L01 không phải nguyên nhân chính) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 199 / 201 / 202 ([nguồn](../../docs/records/source/20261109_andy_aln_qd202_train_khong_l01.md)) · [ALN-EXP-049](../ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) · [ALN-EXP-050](../ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/README.md) · [ALN-RPT-034](../../docs/records/reports/ALN-RPT-034_20261109_BAO_CAO_THU_NGHIEM_PHIEN30/README.md) §4 | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-051 -- python experiments/ALN-EXP-051_20261109_TRAIN_KHONG_L01/nl.py --buoc tat_ca` | Phần nặng: `runs/ALN-199/khong_l01/`
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? chỉ pilot (Andy vẽ) + 12 box máy Andy xác nhận + ô âm khó quanh 17 box rác Andy | Chỉ số chính: **thao tác người / ảnh** (pipeline B0) trên Q4
Stage: 0
Backlog: **ALN-199** · 0 USD · GPU máy Andy (QĐ 201)

## 1. Mục tiêu
EXP-049 (thêm L01) kém model cũ; EXP-050 (thêm âm khó) kéo về đúng hướng nhưng chưa đủ. Câu hỏi: **bỏ L01** (kiểu nhãn đoạn ngắn, dày) thì model có ngang / tốt hơn model cũ `p23` không? → biết L01 có phải nguyên nhân.

## 2. Kế hoạch (khoá trước) — so EXP-050 chỉ đổi MỘT thứ: bỏ L01
- **Dữ liệu:** pilot 23 ảnh (bỏ P17 / P19) + 12 box `vet_chua_ve` thuộc pilot (nguồn `may_andy_xac_nhan`) + ô âm khó quanh 17 box `rac_that` pilot (× 3, giữ nhãn vết trong ô). **Không** L01 (10 ảnh · 60 box · 1 vết audit · 5 box rác).
- **Công thức:** y hệt EXP-049 / 050 (4 lớp · khởi tạo Hydro 1 lớp · ô 512 / 10 % · lặp lớp hiếm × 2 · 15 epoch · batch 2 × 8 · lr 1e-4 · checkpoint cuối · seed 0 / 1 / 2 · nhãn pilot bản cũ như `p23`). Code: `ak.py` (EXP-050) với `bo_l01=True`.
- **Đánh giá:** y hệt EXP-050 — Q4 30 ảnh · 3 seed · thước cũ + thước + audit · chỉ detector + pipeline B0 · Δ thao tác / xoá với p23 · p33 · p33ak + KTC 95 % bootstrap video.
- **Kết luận (chọn tay):** **THẮNG p23** = thao tác B0 thấp hơn p23 (KTC < 0 ≥ 2 / 3 seed) và R tâm không giảm > 0,02 · **NGANG p23** = KTC chứa 0 ở ≥ 2 / 3 seed · **KÉM p23** = KTC > 0 ở ≥ 2 / 3 seed. So p33ak (EXP-050): nếu thao tác thấp hơn rõ (KTC < 0 ≥ 2 / 3) → L01 là nguyên nhân chính. Không đổi cấu hình vận hành.
- **Giới hạn:** Q4 cùng video ảnh train → chỉ hướng; thước cũ; khác p23 ở 2 điểm (12 vết + âm khó) nên "THẮNG p23" không tách được vết vs âm khó.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test: `tests/test_am_kho.py` (chọn rác chỉ thuộc ảnh train — với `bo_l01` tập train không còn L01) · `tests/test_guard_wiring.py` (dựng / train qua preflight).

## 4. Kết quả
- Run `101839z-06913a` **FAILED** ở cuối seed 0: train xong 15 epoch nhưng `rfdetr` đổi tên `checkpoint_best_total.pth` bị Windows chặn (`PermissionError: [WinError 5] Access is denied` — khoá tệp tạm thời, nghi phần mềm quét tệp mới). Không có số. Chạy lại lượt mới (cha `101839z-06913a`), seed 0 train lại từ đầu (không dùng checkpoint dở).
- Run `102725z-fb9999` (chạy lại) **FAILED** y hệt, cùng tệp seed 0. Kiểm sau lỗi: tệp không còn bị khoá, thuộc tính giống thư mục EXP-049 / 050 (chạy được) → khoá **tạm thời** lúc đổi tên tệp 122 MB vừa ghi. Sửa: `nl.py` bọc `os.replace` thử lại ≤ 30 lần × 2 s (không đổi train). Chạy lại lần 3 (cha `102725z-fb9999`).
- **Run `103620z-2b7f76` (lần 3) COMPLETED** (V0, `ket_qua.json`). Train RTX 2060: 501 / 491 / 492 s, VRAM 4,6–4,8 GB · 0 USD · 0 lượt GPT.
**Dữ liệu:** 23 ảnh · 88 box (Andy vẽ 76 · máy Andy xác nhận 12) · 17 box rác pilot → 51 ô âm khó (45 / 51 có vết bên trong) · train 129 ô / 259 box.
**Q4 30 ảnh, trung bình 3 seed, thước cũ:**
| Model · nhánh | Thao tác / ảnh | Xoá / ảnh | Box / ảnh | P@0,3 | R@0,3 | R tâm |
|---|---|---|---|---|---|---|
| p23 (cũ) · chỉ detector | **3,10** | 1,97 | 3,21 | **0,223** | 0,382 | 0,673 |
| p33 (+L01) · chỉ detector | 4,64 | 3,42 | 4,89 | 0,127 | 0,333 | 0,758 |
| p33ak (+L01 +âm khó, C) · chỉ detector | 3,87 | 2,72 | 4,21 | 0,167 | 0,376 | **0,776** |
| **p23ak (âm khó, không L01, B)** · chỉ detector | 3,94 | 2,86 | 4,29 | 0,181 | **0,406** | 0,721 |
| p23 (cũ) · pipeline B0 | **4,19** | 3,07 | 4,53 | **0,159** | **0,388** | 0,770 |
| p33 · pipeline B0 | 4,89 | 3,72 | 5,20 | 0,130 | 0,364 | 0,782 |
| p33ak (C) · pipeline B0 | 4,71 | 3,56 | 5,08 | 0,136 | 0,370 | **0,794** |
| **p23ak (B)** · pipeline B0 | 4,82 | 3,68 | 5,18 | 0,136 | 0,376 | 0,782 |
Δ thao tác B0 (KTC 95 % bootstrap video), 3 seed: **B − p23** +0,13 [−0,41; 0,71] · +0,43 [−0,64; 1,38] · +1,33 [0,76; 1,81] · **B − C** −0,03 [−0,42; 0,43] · −0,47 [−0,93; −0,09] · +0,83 [0,42; 1,22].
![so sánh 4 model](figs/exp051_so_sanh.png)

## 5. Kết luận: **KHÔNG ĐẠT — NGANG p23 theo tiêu chí** (KTC chứa 0 ở 2 / 3 seed) **nhưng trung bình kém hơn** (4,82 vs 4,19); **L01 không phải nguyên nhân chính**
**KHÔNG ĐẠT** — không thắng model cũ.
- **So p23:** theo tiêu chí khoá là NGANG (seed 0 / 1 KTC chứa 0), nhưng seed 2 kém rõ (+1,33, KTC > 0) và trung bình 3 seed tốn hơn 0,63 thao tác / ảnh → **không thay model**.
- **So C (EXP-050, có L01):** B − C lúc âm lúc dương theo seed (−0,47 / −0,03 / +0,83) → bỏ L01 **không** cải thiện ổn định → giả thuyết "kiểu nhãn L01 làm model kém" **không được ủng hộ**.
- **Dao động giữa seed lớn** (seed 2 khác hẳn seed 0 / 1) → 3 seed trên 30 ảnh Q4 chưa đủ để phân biệt các biến thể chênh < ~0,5 thao tác / ảnh.

## 6. Đánh giá, bài học
- Nguyên nhân model train lại kém `p23` nằm ở **chỗ chung** của B và C — nghi: (a) gate 0,3 lệch thang điểm model mới (box ≥ 0,3 tăng); (b) 12–13 vết `vet_chua_ve` (box máy, cỡ khác box Andy vẽ); (c) ngẫu nhiên giữa lượt train. Nhánh A (EXP-052, chờ Andy duyệt) tách (b) khỏi âm khó.
- Windows khoá tạm checkpoint vừa ghi (2 lượt lỗi) → bọc `os.replace` thử lại; lần 3 chạy trọn.
- Q4 cùng video ảnh train → chỉ hướng.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | Lần 3 chạy trọn: B0 4,82 vs p23 4,19 (KTC chứa 0 ở 2 / 3 seed) · B vs C không ổn định → L01 không phải nguyên nhân chính |
| v0.1 APPROVED | 2026-11-09 | QĐ 202 — kế hoạch lượt 3 không L01 |
