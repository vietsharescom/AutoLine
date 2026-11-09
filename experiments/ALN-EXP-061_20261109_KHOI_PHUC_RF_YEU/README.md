# ALN-EXP-061 — Khôi phục recall khi bỏ box GPT độc quyền: RF yếu đồng thuận GPT · ngưỡng riêng crushed
ID: ALN-EXP-061 | Version: v1.0 | Status: DONE (QĐ 208 — KHÔNG ĐẠT: B2 pilot −0,33 thao tác, cứu 9 / 15 vết nhưng gộp nhầm tăng; Q4 không đổi; B3 / B4 không chạy — lớp RF không tách crushed) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 201 / 205 / 207 / 208 ([nguồn](../../docs/records/source/20261109_andy_aln_qd208_exp061.md)) · [EXP-055](../ALN-EXP-055_20261109_LOC_GPT_DOC_QUYEN/README.md) · [EXP-059](../ALN-EXP-059_20261109_GOP_SUA_AN_TOAN/README.md) · [EXP-060](../ALN-EXP-060_20261109_VET_CHI_GPT_BAT/README.md) · GPT.md 09/11 (207 dòng) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-061 -- python experiments/ALN-EXP-061_20261109_KHOI_PHUC_RF_YEU/kp.py --buoc du_doan` (GPU máy) rồi `--buoc nhanh` (CPU) | Phần nặng: `runs/ALN-EXP-061/preds/`
Dự án: AutoLine (project_id: autoline) | Train? **KHÔNG** · 0 USD · không gọi GPT · GPU máy Andy chỉ để suy luận lại (QĐ 201) | Chỉ số chính: **thao tác / ảnh so B1**; R tâm / R@0,3 / P@0,3; gộp nhầm; vết EXP-060 được khôi phục
Stage: 0
Backlog: **ALN-199** (cải tiến hậu xử lý / recall RF)

## 1. Mục tiêu
Bỏ box GPT độc quyền giảm thao tác mạnh nhưng mất vết (EXP-055); EXP-060: 15 / 18 vết đó RF có box ôm vết nhưng điểm thấp, 11 / 18 là crushed. Câu hỏi: **thay box GPT độc quyền bằng box RF yếu đồng thuận** và / hoặc **ngưỡng thấp hơn cho crushed** có giữ được lợi thao tác mà không mất vết không?

## 2. Kế hoạch (khoá trước) — 3 sửa của Claude so thiết kế GPT
1. **B2 bắt buộc bỏ GPT độc quyền** — không thì vết vẫn có GPT đại diện, B2 ≈ B1.
2. **Box RF yếu được cứu trước top-7:** đi vào đường GPT (thay chỗ box GPT bị bỏ; U2 ưu tiên như GPT), không bị cắt bởi lọc 0,10 / top-7.
3. **Lớp RF:** dự đoán đã lưu không có lớp → **chạy lại suy luận** (10 model fold OOF pilot + 3 seed `p23` Q4) trên GPU máy, ghi `class_id`; **kiểm tái lập** với dự đoán đã lưu (cùng box / điểm). Lệch → báo, mọi nhánh (cả B0) chạy trên dự đoán mới để so công bằng. Chỉ có lớp + điểm của lớp đó (RF-DETR không trả điểm từng lớp) — ghi giới hạn.
- **Nhánh:** B0 hiện hành · **B1 = S3** (RF ≥ 0,10 + U2 "u2r", baseline mới) · B1G1 (B1 + bỏ mọi GPT độc quyền, trần lợi / hại) · **B2** (B1G1 + box GPT độc quyền thay bằng box RF yếu 0,01–0,10 IoU ≥ 0,10 lớn nhất, nếu có) · **B3_t** (B1G1 + box RF lớp crushed điểm ≥ t vượt lọc 0,10; vẫn qua top-7) · **B4_t** (B2 + B3_t); t ∈ {0,01 · 0,03 · 0,05}.
- **Chọn trên OOF pilot** (so **B1**): thao tác thấp hơn B1 · R tâm và R@0,3 giảm ≤ 0,02 · P@0,3 không giảm · **gộp nhầm không tăng** → thao tác thấp nhất; KTC 95 % bootstrap video → ĐẠT / CHƯA ĐỦ BẰNG CHỨNG / KHÔNG ĐẠT. Giới hạn 0,02 là ngưỡng quản trị, không phải giới hạn thống kê.
- **Q4 một lần:** B0 · B1 · B1G1 · nhánh chọn (Q4 đã xem nhiều lần → chẩn đoán).
- **Báo:** P / R / F1 @0,3 · P / R @0,5 · R tâm (+ theo lớp) · thao tác (good · lỗi) · rác / ảnh · vết mất so B1 · **gộp nhầm** (box chứa tâm ≥ 2 vết: `hop_le` nếu các vết cách ≤ khe gộp dài QĐ 164, ngược lại `nham`) · **bảng 18 vết EXP-060** còn đại diện ở mỗi nhánh. 2 thước.
- Không train, không sửa nhãn, không đổi cấu hình vận hành (Andy quyết riêng).

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test: `tests/test_khoi_phuc_rf_yeu.py` (đổi GPT ↔ RF yếu · lọc RF theo lớp · gộp nhầm).

## 4. Kết quả — suy luận lại (GPU máy) + nhánh run `124834z-edf3ff` (CPU) (V0, `ket_qua.json` · `kiem_tai_lap.json`); 0 USD, 0 lượt GPT
### 4.1 Suy luận lại có lớp + kiểm tái lập (`runs/ALN-EXP-061/kiem_tai_lap.json`)
- **Khớp 100 %** với dự đoán đã lưu: pilot s0 2 547 / 2 547 box · s1 2 562 / 2 562 · Q4 s0 3 253 · s1 3 078 · s2 4 117 — cùng số box mọi ảnh, Δ điểm tối đa 0.
- **Lớp không dùng được:** model fold chỉ trả `class_id` 0 / 1 / 2 (5 giá trị 0–4 trên toàn bộ, model 4 lớp → ánh xạ không rõ). Vết **crushed** thật khớp box id 0 (5) · id 2 (5) · id 1 (1); long scratch id 0 (35) · id 2 (19) → **không có id nào ứng với crushed**. Theo §2 điểm 3 ("lệch → báo"): **B3 / B4 KHÔNG chạy**; chỉ B0 · B1 · B1G1 · B2.
### 4.2 OOF pilot (23 ảnh, 2 seed, thước cũ; thước + audit cùng chiều)
| Nhánh | Thao tác / ảnh (good · lỗi) | P@0,3 | R@0,3 | R tâm (crushed) | Rác / ảnh good · lỗi | Vết mất so B1 (IoU · tâm) | Gộp nhầm · hợp lệ | 15 vết EXP-060 còn |
|---|---|---|---|---|---|---|---|---|
| B0 | 4,63 (4,30 · 4,88) | 0,328 | 0,546 | 0,737 (0,70) | 3,95 · 3,81 | — | 1,5 · 2,5 | 15 |
| **B1 = S3** | 4,46 (3,95 · 4,85) | 0,337 | 0,540 | 0,730 (0,70) | 3,55 · 3,77 | — | 1,5 · 2,5 | 15 |
| B1G1 | **3,67** (2,75 · 4,38) | **0,394** | 0,493 | 0,651 (0,58) | 2,20 · 3,04 | 3,5 · 6,0 | 1,5 · 2,5 | **0** |
| **B2** | **4,13** (3,45 · 4,65) | 0,363 | 0,540 | 0,711 (0,67) | 3,00 · 3,54 | 1,0 · 2,0 | **2,0** · 2,5 | **9** |
KTC Δ thao tác so B1: B1G1 [−1,25; −0,32] · [−1,26; −0,50] · **B2 [−0,64; −0,10] · [−0,64; −0,04]**.
### 4.3 Q4 một lần (3 seed, thước cũ) — B2 chạy vì không nhánh nào qua luật (chẩn đoán)
| Nhánh | Thao tác / ảnh | P@0,3 | R@0,3 | R tâm | Vết mất so B1 | 3 vết EXP-060 còn | KTC Δ so B1 |
|---|---|---|---|---|---|---|---|
| B0 | 4,19 | 0,159 | 0,388 | 0,770 | — | 3 | — |
| B1 | 3,99 | 0,169 | 0,394 | 0,770 | — | 3 | — |
| B1G1 | 3,61 | 0,184 | 0,388 | 0,758 | 0,3 · 1,0 | 0 | [−0,60; −0,06] · [−0,64; −0,16] · [−0,82; −0,19] |
| B2 | 4,02 | 0,168 | 0,394 | 0,770 | 0 · 0 | **3** | [−0,08; 0,30] · [−0,05; 0,29] · [−0,30; 0,05] |
![B2](figs/exp061_b2.png)

## 5. Kết luận: **KHÔNG ĐẠT** (không nhánh nào qua luật khoá); B2 là hướng đúng nhưng chưa đủ
**KHÔNG ĐẠT** — không đổi cấu hình vận hành.
- **B2 (đổi box GPT độc quyền lấy box RF yếu cùng chỗ)** trên pilot: giảm thao tác **−0,33 / ảnh so B1** (KTC < 0 cả 2 seed), precision tăng 0,337 → 0,363, R@0,3 giữ, **cứu 9 / 15 vết** mà bỏ GPT độc quyền làm mất. Trượt luật vì **gộp nhầm tăng** (1,5 → 2,0 box / seed — thêm 1 box trên 2 seed) và R tâm −0,019 sát giới hạn.
- **Q4: B2 không đổi gì đáng kể** (3,99 → 4,02; giữ cả 3 vết) — Q4 ít box GPT độc quyền đổi được → lợi B2 không lặp lại trên tập thứ hai.
- **B3 / B4 (ngưỡng crushed) không làm được** với model hiện tại: `class_id` không tách crushed. Muốn có ngưỡng theo lớp phải có model phân lớp đáng tin (nhãn crushed nhất quán QĐ 138 + train lại).
- B1G1 xác nhận lại: bỏ hết GPT độc quyền giảm thao tác mạnh nhất (pilot −0,78, Q4 −0,38 so B1) nhưng mất vết.

## 6. Đánh giá, bài học
- Kiểm tái lập trước khi dùng dự đoán mới là đáng: khớp 100 % → mọi so sánh với các EXP trước vẫn hợp lệ.
- Lớp của RF-DETR hiện **không đáng tin** — các quyết định theo lớp (ngưỡng crushed, phân lớp tự động) phải chờ model train trên nhãn lớp nhất quán.
- Hậu xử lý đã gần hết dư địa: S3 (B1) là cấu hình an toàn tốt nhất có bằng chứng cùng chiều 2 tập (EXP-059); các bước xa hơn cần detector chấm điểm tốt hơn.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | Tái lập 100 %; lớp RF không dùng được → bỏ B3 / B4; B2 pilot tốt nhưng trượt luật gộp nhầm, Q4 không đổi |
| v0.1 APPROVED | 2026-11-09 | QĐ 208 |
