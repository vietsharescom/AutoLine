# ALN-EXP-059 — Gộp 2 sửa hậu xử lý an toàn (RF ≥ 0,10 + U2 "u2r") + đo thao tác theo loại ảnh và gộp nhầm — offline
ID: ALN-EXP-059 | Version: v1.0 | Status: DONE (QĐ 207 — S3 CHƯA ĐỦ BẰNG CHỨNG: −0,17 pilot / −0,20 Q4 thao tác, Q4 không mất vết) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 201 / 205 / 207 ([nguồn](../../docs/records/source/20261109_andy_aln_qd207_gop_an_toan_va_vet_gpt.md)) · [EXP-054](../ALN-EXP-054_20261109_PRECISION_THEO_NGUON/README.md) (RF ≥ 0,10) · [EXP-056](../ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/README.md) (Ur) · GPT.md 09/11 (40 dòng — thêm thao tác theo loại ảnh, gộp nhầm) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-059 -- python experiments/ALN-EXP-059_20261109_GOP_SUA_AN_TOAN/ga.py --buoc tat_ca` | Phần nặng: không
Dự án: AutoLine (project_id: autoline) | Train? **KHÔNG** · CPU · 0 USD · không gọi GPT | Chỉ số chính: **thao tác / ảnh** (+ tách good / lỗi); R tâm / R@0,3; gộp nhầm
Stage: 0
Backlog: **ALN-199** (cải tiến hậu xử lý)

## 1. Mục tiêu
Hai sửa an toàn (không mất vết ở EXP-054 / 056) mỗi cái lợi nhỏ. Gộp lại (**S3**) có đủ để đổi cấu hình không?

## 2. Kế hoạch (khoá trước)
- **Nhánh:** B0 hiện hành · S1 lọc RF ≥ 0,10 · S2 U2 "u2r" · **S3 = S1 + S2 (ứng viên, khoá trước — không chọn lại)**. Còn lại giữ nguyên.
- **Tập:** OOF pilot (2 seed) + Q4 (3 seed, đã bị xem ở EXP-053–056) — cùng bảng, 2 thước.
- **Báo:** P / R / F1 @0,3 · P / R @0,5 · R tâm · thao tác / ảnh **tách good / có lỗi** · rác / ảnh tách loại · vết mất so B0 · **gộp nhầm** (box có tâm-trong ≥ 2 vết, `bieu_dien.nhieu_1`) · KTC bootstrap video.
- **Xếp loại S3 (mỗi tập):** đạt luật QĐ 205 (thao tác giảm, R tâm / R@0,3 giảm ≤ 0,02, P@0,3 tăng) **và** KTC < 0 mọi seed → ĐẠT · đạt luật, KTC chạm 0 → CHƯA ĐỦ BẰNG CHỨNG · còn lại KHÔNG ĐẠT. Đổi cấu hình vận hành = **Andy quyết riêng**, chỉ khi ĐẠT ở cả 2 tập.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test: `tests/test_gop_sua_an_toan.py`.

## 4. Kết quả — run `123526z-d66b07` (V0, `ket_qua.json`); CPU, 0 USD, 0 lượt GPT
| Thước cũ | Thao tác / ảnh (good · lỗi) | P@0,3 | R@0,3 | R tâm | P / R @0,5 | Rác / ảnh (good · lỗi) | Vết mất IoU · tâm | Gộp nhầm (box / tập) |
|---|---|---|---|---|---|---|---|---|
| **Pilot B0** | 4,63 (4,30 · 4,88) | 0,328 | 0,546 | 0,737 | 0,222 / 0,368 | 3,95 · 3,81 | — | 6,5 |
| Pilot S1 RF ≥ 0,10 | 4,50 (4,00 · 4,88) | 0,333 | 0,533 | 0,724 | 0,226 / 0,362 | 3,60 · 3,77 | 1 · 1 | 6,0 |
| Pilot S2 Ur | 4,59 (4,25 · 4,85) | 0,332 | 0,553 | 0,743 | 0,218 / 0,362 | 3,90 · 3,81 | 0 · 0 | 6,5 |
| **Pilot S3** | **4,46** (3,95 · 4,85) | **0,337** | 0,540 | 0,730 | 0,222 / 0,355 | 3,55 · 3,77 | 1 · 1 | 6,0 |
| **Q4 B0** | 4,19 (3,37 · 5,42) | 0,159 | 0,388 | 0,770 | 0,060 / 0,146 | 3,11 · 4,89 | — | 8,3 |
| Q4 S1 | 4,03 (3,17 · 5,33) | 0,166 | 0,388 | 0,770 | 0,062 / 0,146 | 2,91 · 4,81 | 0 · 0 | 8,3 |
| Q4 S2 | 4,14 (3,37 · 5,31) | 0,163 | 0,394 | 0,770 | 0,065 / 0,158 | 3,11 · 4,78 | 0 · 0 | 7,7 |
| **Q4 S3** | **3,99** (3,17 · 5,22) | **0,169** | **0,394** | 0,770 | **0,068 / 0,158** | 2,91 · 4,69 | **0 · 0** | 7,7 |
KTC 95 % bootstrap video Δ thao tác S3 − B0: pilot [−0,52; 0,06] · [−0,41; 0,09] · Q4 [−0,48; **0,00**] · [−0,65; **0,00**] · [−0,29; **0,00**]. Thước + audit cùng chiều (pilot 4,37 → 4,24 · Q4 4,06 → 3,88).
![theo loại ảnh](figs/exp059_theo_loai.png)

## 5. Kết luận: **KHÔNG ĐẠT — CHƯA ĐỦ BẰNG CHỨNG** (S3 tốt cùng chiều ở cả 2 tập, nhưng KTC chạm 0)
**KHÔNG ĐẠT** — chưa đủ bằng chứng theo luật khoá.
- S3 (lọc RF ≥ 0,10 + U2 giữ RF) giảm thao tác **0,17 (pilot) · 0,20 (Q4)** / ảnh, precision tăng, **Q4 không mất vết nào**, R@0,5 Q4 tăng; pilot mất 1 vết / 2 seed (R tâm −0,007, trong giới hạn). Lợi tập trung ở **ảnh "good"** (bớt box rác: Q4 3,37 → 3,17; pilot 4,30 → 3,95).
- KTC Q4 có cận trên **đúng 0** cả 3 seed (không ảnh nào xấu đi theo video), pilot cận trên +0,06 / +0,09 → theo luật khoá: CHƯA ĐỦ. Đổi cấu hình vận hành là **quyết định riêng của Andy** (rủi ro thấp: không mất vết trên Q4).
- **Gộp nhầm** có thật ở mọi nhánh: 6–8 box / tập chứa tâm ≥ 2 vết — chỉ số mới, chưa có mốc so.

## 6. Đánh giá, bài học
- Đây là mức lợi tối đa của các sửa hậu xử lý an toàn (~0,2 thao tác / ảnh). Lợi lớn hơn cần tăng điểm RF cho vết đang bị chấm thấp (EXP-060).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | S3 cùng chiều tốt 2 tập, KTC chạm 0 → CHƯA ĐỦ; thêm thao tác theo loại ảnh + gộp nhầm |
| v0.1 APPROVED | 2026-11-09 | QĐ 207 |
