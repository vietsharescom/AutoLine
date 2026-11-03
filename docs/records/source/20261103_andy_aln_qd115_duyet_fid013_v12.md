# Andy 2026-11-03 — QĐ 115: duyệt ALN-FID-013 v1.2 (khoá gold E3 theo cụm, mọi pipeline)

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 19, hàng đợi #927). Lời Andy nguyên văn:

> "docs/features/ALN-FID-013_20261030_BO_CHAN_RO.md approve"

Tin trước đó (Claude, #926) đã nêu: duyệt v1.2 + câu 6–9 theo đề xuất; câu 10 đã quyết ở QĐ 114.

Cách hiểu của Claude (không phải lời Andy): ALN-FID-013 v1.2 → **APPROVED**; câu 6–9 §6 theo đề xuất in đậm: (6) chấp nhận E3 làm gold với giới hạn `CUNG_VIDEO_KHAC_KHUNG` bắt buộc · (7) không khoá E2 · (8) `gap_khung = 30` tính từ mép cụm khoá · (9) nối guard ngay, chỉ thêm lời gọi guard trước `.train(`, commit trước khi chạy `dv.py --buoc cham`. Làm ALN-163 theo §3.3b: test đỏ trước (T5b–T5l) → code → tiêu chí 8–17 §4 → báo cáo nghiệm thu ALN-RPT-018 + sổ cái.
