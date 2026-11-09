# ALN-EXP-055 — Lọc box GPT "độc quyền" (không có RF đỡ) có điều kiện — offline
ID: ALN-EXP-055 | Version: v1.0 | Status: DONE (QĐ 206 — KHÔNG ĐẠT: G2c chỉ tác dụng trên pilot; G1 giảm thao tác cả 2 tập nhưng mất R tâm pilot) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 201 / 205 / 206 ([nguồn](../../docs/records/source/20261109_andy_aln_qd206_exp055_056.md)) · [EXP-054](../ALN-EXP-054_20261109_PRECISION_THEO_NGUON/README.md) §4.3 (GPT độc quyền 39 / 55 không trúng) · GPT.md 09/11 (273 dòng, ALN-CONS-063 phụ lục) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-055 -- python experiments/ALN-EXP-055_20261109_LOC_GPT_DOC_QUYEN/gq.py --buoc tat_ca` | Phần nặng: không
Dự án: AutoLine (project_id: autoline) | Train? **KHÔNG** · CPU · 0 USD · không gọi GPT | Chỉ số chính: **thao tác / ảnh**; thêm **box rác / ảnh** tách ảnh "good" / có lỗi; vết mất
Stage: 0
Backlog: **ALN-199** (cải tiến hậu xử lý)

## 1. Mục tiêu
EXP-054: box GPT không có RF đỡ — **71 % không trúng vết** (39 / 55), nhưng còn 16 lần trúng. Bỏ có điều kiện nhóm này có giảm thao tác / rác mà giữ recall không?

## 2. Kế hoạch (khoá trước)
- **Phân loại box GPT đầu vào** (trước pipeline): **có RF đỡ** = có box RF điểm ≥ 0,10 giao IoU ≥ 0,10; còn lại = **độc quyền**.
- **Nhánh:** G0 hiện hành · G1 bỏ mọi GPT độc quyền (trần lợi / hại) · G2a giữ nếu có **RF yếu** (0,01–0,10) giao IoU ≥ 0,10 · G2b giữ nếu **dài / rộng ≥ 3** · G2c giữ nếu tâm cách mép dải cáp **≥ 0,5 sợi** · G2d giữ nếu (G2a **hoặc** G2b). Không dùng điểm GPT (chưa hiệu chuẩn). Phần còn lại của pipeline giữ nguyên.
- **Chọn trên OOF pilot** (23 ảnh, 2 seed, thước cũ) bằng luật QĐ 205: R tâm, R@0,3 giảm ≤ 0,02 so G0 **và** P@0,3 tăng → thao tác thấp nhất. Xếp loại ĐẠT / CHƯA ĐỦ BẰNG CHỨNG / KHÔNG ĐẠT (KTC 95 % bootstrap video).
- **Q4 một lần** (đã bị xem ở EXP-053 / 054): G0 · G1 · nhánh chọn · **G4** = nhánh chọn + RF ≥ 0,10 (đo tương tác).
- **Báo:** P / R / F1 @0,3 · P / R @0,5 · R tâm · TP / FP / FN · thao tác · **box rác / ảnh tách "good" / có lỗi** · số GPT độc quyền / bị bỏ · **vết mất so G0** (IoU · tâm) — 2 thước.
- **Giới hạn:** Q4 không độc lập; thước thiếu vết; OOF pilot là model theo fold. Không đổi cấu hình vận hành.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test: `tests/test_loc_gpt_doc_quyen.py` (phân loại · tín hiệu · luật giữ theo nhánh).

## 4. Kết quả — run `ALN-EXP-055` (V0, `ket_qua.json`); CPU, 0 USD, 0 lượt GPT
### 4.1 Chọn trên OOF pilot (23 ảnh, 2 seed, thước cũ; thước + audit cùng chiều)
GPT độc quyền đầu vào: 32 box / seed.
| Nhánh | GPT bỏ | Thao tác / ảnh | P@0,3 | R@0,3 | R tâm | Rác / ảnh good · lỗi | Vết mất IoU · tâm | KTC Δ thao tác (seed 0 · 1) |
|---|---|---|---|---|---|---|---|---|
| G0 hiện hành | 0 | 4,63 | 0,328 | 0,546 | 0,737 | 3,95 · 3,81 | — | — |
| **G1 bỏ hết** | 32 | **3,94** | **0,372** | 0,500 | **0,658** ✗ | **2,80 · 3,08** | 3,5 · **6,0** | [−1,22; −0,26] · [−1,05; −0,40] |
| G2a RF yếu đỡ | 6 | 4,44 | 0,339 | 0,540 | 0,730 | 3,70 · 3,62 | 0,5 · 0,5 | [−0,38; −0,07] · [−0,38; 0,00] |
| G2b dài / rộng ≥ 3 | 6,5 | 4,54 | 0,329 | 0,526 | 0,717 | 3,95 · 3,54 | 1,5 · 1,5 | [−0,20; 0,00] · [−0,27; 0,00] |
| **G2c giữa dải cáp (chọn)** | 8 | **4,41** | **0,340** | 0,540 | 0,717 | 3,85 · 3,46 | 0,5 · 1,5 | **[−0,39; −0,08] · [−0,42; −0,04]** |
| G2d (a hoặc b) | 1,5 | 4,61 | 0,328 | 0,540 | 0,730 | 3,95 · 3,73 | 0,5 · 0,5 | [0,00; 0,00] · [−0,14; 0,00] |
Luật QĐ 205 chọn **G2c** (G1 vi phạm R tâm −0,079; G2c R tâm −0,020 — sát giới hạn); KTC < 0 cả 2 seed → **ĐẠT trên pilot**.
### 4.2 Q4 một lần (30 ảnh, 3 seed, thước cũ — đã bị xem ở EXP-053 / 054)
| Nhánh | GPT bỏ | Thao tác / ảnh | P@0,3 | R@0,3 | R tâm | Rác / ảnh good · lỗi | Vết mất IoU · tâm | KTC Δ thao tác (3 seed) |
|---|---|---|---|---|---|---|---|---|
| G0 | 0 | 4,19 | 0,159 | 0,388 | 0,770 | 3,11 · 4,89 | — | — |
| G1 bỏ hết | 21,3 | **3,86** | **0,171** | 0,382 | 0,758 | 2,74 · 4,56 | 0,3 · 1,0 | [−0,52; 0,04] · [−0,63; −0,09] · [−0,82; −0,19] |
| **G2c (chọn)** | **0** | 4,19 | 0,159 | 0,388 | 0,770 | 3,11 · 4,89 | 0 · 0 | [0; 0] × 3 — **không đổi gì** |
| G4 = G2c + RF ≥ 0,10 | 0 | 4,03 | 0,166 | 0,388 | 0,770 | 2,91 · 4,81 | 0 · 0 | [−0,19; 0] · [−0,60; 0] · [−0,29; 0] |
![nhánh](figs/exp055_nhanh.png)

## 5. Kết luận: **KHÔNG ĐẠT** — G2c đạt trên pilot nhưng **không tác dụng trên Q4**; G1 là đòn bẩy mạnh nhất nhưng mất recall ở pilot
**KHÔNG ĐẠT** — chưa đổi cấu hình vận hành.
- **G2c không tổng quát:** trên Q4 mọi box GPT độc quyền đều nằm giữa dải cáp → luật không bỏ box nào (thao tác y hệt G0). Luật chọn trên pilot là đặc thù tập pilot → **không đưa vào vận hành**.
- **G1 (bỏ mọi box GPT không có RF đỡ)** giảm thao tác rõ ở **cả hai tập** (pilot −0,70 · Q4 −0,33 / ảnh), precision tăng (pilot 0,33 → 0,37 · Q4 0,16 → 0,17), rác / ảnh giảm ở cả ảnh good lẫn ảnh lỗi — nhưng **mất vết theo tâm**: pilot R tâm −0,079 (≈ 6 vết / seed), Q4 −0,012 (≈ 1 vết). Theo luật khoá (R tâm ≤ −0,02) → không chọn.
- **Ý nghĩa:** box GPT độc quyền đúng là nguồn rác lớn, nhưng nó cũng là nơi duy nhất bắt được một số vết mà RF bỏ sót. Muốn bỏ nhóm này mà không mất vết thì **RF phải bắt được các vết đó** — liên quan trực tiếp tới EXP-056 (U2 đang loại 52 box RF trúng vết): nếu giữ được box RF đúng thì có thể bỏ GPT độc quyền an toàn hơn.

## 6. Đánh giá, bài học
- Luật chọn trên 23 ảnh pilot dễ "khớp riêng" tập pilot (G2c) → luôn kiểm trên tập thứ hai trước khi tin.
- Đề xuất cho EXP-056: thêm nhánh **kết hợp** "sửa U2 + G1" — đo xem giữ box RF đúng có bù được vết mất do bỏ GPT độc quyền không.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | Pilot chọn G2c (ĐẠT trên pilot) nhưng Q4 không đổi gì; G1 −0,70 / −0,33 thao tác (pilot / Q4) nhưng R tâm pilot −0,079 → KHÔNG ĐẠT; đề xuất nhánh kết hợp U2 + G1 cho EXP-056 |
| v0.1 APPROVED | 2026-11-09 | QĐ 206 — kế hoạch G0–G4 |
