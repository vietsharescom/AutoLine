# Andy 2026-11-03 — QĐ 118: duyệt ALN-EXP-027 (bước 2a — chấm Stage 0 trên gold E3) + 5 câu §7 theo đề xuất

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 19, hàng đợi #960). Lời Andy nguyên văn:

> "ả lời 5 câu ở §7 rồi duyệt README ok"

Tin trước (Claude, #959 trả lời): "Andy cần trả lời 5 câu ở §7 rồi duyệt README" — README `experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md` v0.2 DRAFT, 5 câu kèm khuyến nghị in đậm.

Cách hiểu của Claude (không phải lời Andy): README ALN-EXP-027 v0.2 → **v1.0 APPROVED**; §7 theo khuyến nghị: (1) cổng YES = R ghép tâm ≥ 0,70 **và** R @ 0,3 ≥ 0,40 (trung bình 3 seed nếu RF-DETR) **và** cận dưới KTC R ghép tâm ≥ 0,55; NO = R ghép tâm < 0,55 hoặc R @ 0,3 < 0,30; còn lại CHƯA RÕ · (2) chi GPT ~0,2 USD (trần 0,5 USD) · (3) thêm nhánh phụ **R1+E2** (23 ảnh pilot + 10 ảnh E2 = 33 ảnh, 3 seed) — nhánh chính vẫn 23 ảnh · (4) R7 dùng **đầu phân lớp mới** (`num_classes`) · (5) **xoá `checkpoint_N.ckpt`** giữa chừng EXP-021 / 022 / 025 / 026 (giữ `last.ckpt`, `checkpoint_best_*.pth`) để có chỗ trên ổ D. Phạm vi QĐ 117: chỉ mở cổng Stage 0.
