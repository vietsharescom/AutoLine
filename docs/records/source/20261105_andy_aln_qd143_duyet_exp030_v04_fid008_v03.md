# Andy 2026-11-05 — QĐ 143: duyệt README ALN-EXP-030 v0.4 + FID-008 v0.3 (tách B crop không phóng / C crop có phóng)

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 23, giờ Andy UTC−5). Claude trình [README EXP-030 v0.4](../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) (đã sửa theo QĐ 142) với §9.3 năm câu, và hỏi "Andy duyệt README EXP-030 v0.4 + sửa FID-008 v0.3 không?".
Lời Andy (nguyên văn): **"duyệt uyệt README EXP-030 v0.4 và sửa FID-008 lên v0.3 để tách B (crop không phóng) với C (crop có phóng)."**

**Nội dung QĐ 143:**
1. README **ALN-EXP-030 v0.4 APPROVED** — thăm dò pilot OOF + Q4, không đọc gold E3; thử khô → b1 (A / B / C, chọn crop trên pilot) → b2 (4 nhánh, D vs B, số chính box thẳng theo QĐ 142) → kiểm lỗi 36 mask → chấm. §9.3 theo khuyến nghị: câu 1 IoU đa giác **để sau** · câu 3 lưới crop duyệt · câu 4 giữ · câu 5 duyệt.
2. **ALN-FID-008 v0.3 APPROVED** (§9.3 câu 2): chế độ `crop` (B) = crop vuông đặt vào khung `max(S, 1.008)` **không phóng** (S > 1.008 thì thu nhỏ như C); `crop_zoom` (C) = crop phóng lên 1.008. Theo ALN-RPT-022 §3.2. Test sửa trước, rồi code.
