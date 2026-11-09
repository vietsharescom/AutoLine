# Andy 2026-11-08 — QĐ 189: duyệt EXP-047 v0.7 (§2.4b · §2.6b · §2.5b) + giữ 58 ô chấm mù

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #19.

Bối cảnh: Claude hỏi (sau QĐ 188): "1. Giữ 58 ô chấm mù như khuyến nghị? 2. Duyệt §2.4b (phép đo), §2.6b (cổng N5), §2.5b (M0–M4)? Duyệt xong tôi viết test và code." — [ALN-EXP-047](../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md) v0.7 §2b DRAFT.

Lời Andy (nguyên văn): **"duyệt"**

**Nội dung QĐ 189:** (1) **58 ô trang QĐ 185 giữ chấm mù** (lượt đánh giá máy) · (2) EXP-047 **v0.7 APPROVED** — §2.4b phép đo độc lập box · §2.6b cổng N5 (N5a ≥ 90 % · N5b ≥ 80 % · ≤ 10 % không đo được; trượt → dừng, sửa thuật toán) · §2.5b M0–M4 đơn biến trước · nguyên tắc QĐ 188 · test (20)–(27) đỏ trước → code `do_o_v07` (giữ `do_o` v0.6) → `do --phien v07` → `on_dinh --phien v07` → (N5 PASS) `don_bien`. Không train, không GPU, không đổi pipeline production.
