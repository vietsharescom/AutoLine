# Andy 2026-11-05 — QĐ 141: duyệt ALN-FID-008 v0.2 (box → mask → OBB)

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 23, giờ Andy UTC−5). Claude trình tóm tắt [ALN-FID-008](../../features/ALN-FID-008_20261104_MASK_OBB.md) v0.2 (mục tiêu · 3 chế độ đầu vào SAM 3 · prompt P1 / P2 · OBB robust 3 trạng thái · không làm · bước sau duyệt) và hỏi "Andy duyệt FID-008 v0.2 không?".
Lời Andy (nguyên văn): **"duyệt FID-008 v0.2"**.

**Nội dung QĐ 141:**
1. ALN-FID-008 **v0.2 APPROVED** (§6 câu 1) → Claude code `tests/test_mask_obb.py` (viết trước, đỏ) → `src/autoline/mask_obb.py` theo §3 / §4 T1–T6 · T9; phá thử theo §5.
2. §6 câu 2 theo khuyến nghị in đậm trong tài liệu được duyệt: bộ ngưỡng §3.3 / §3.4 là **V3 ghi trước, PROVISIONAL** — không chỉnh sau khi xem E3 / Q4; chỉ `S_min` / `k_le` / `g` chọn trên pilot.
3. T7 / T8 (SAM 3 thật) thuộc EXP-030 v0.4 — README v0.4 vẫn phải Andy duyệt riêng trước khi chạy (QĐ 109).
