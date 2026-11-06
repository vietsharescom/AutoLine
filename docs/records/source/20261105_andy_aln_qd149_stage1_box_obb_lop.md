# Andy 2026-11-05 — QĐ 149: Stage 1 giao (A) box / OBB + lớp — không mask pixel mỗi vết (ALN-183)

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 23, giờ Andy UTC−5). Sau QĐ 148, Claude liệt kê việc chờ Andy, trong đó "ALN-183: gửi James câu hỏi Stage 1 cần box / OBB + lớp hay thêm mask" (câu A / B — [ALN-RPT-022](../reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/README.md) §4, QĐ 140 câu 4).
Lời Andy (nguyên văn): **"2.(A) box / OBB + lớp,"**

**Nội dung QĐ 149:**
1. Đầu ra Stage 1 cho mỗi vết = **(A) box / OBB + lớp**. **Không** làm mask pixel mỗi vết (phương án B bỏ) → U2 (mask giao khách, FID-014 §3.15) không làm.
2. Box = **box nháp thô A** (QĐ 148), người duyệt sửa box + lớp; OBB (box xoay) là tuỳ chọn hình học (`mask_obb.py`, FID-008 v0.4), số chính vẫn box thẳng (QĐ 142).
3. Người duyệt **không** phải duyệt mask (bỏ phần `mask_approved` của CONS-040 X8 cho vết; mask dải cáp vẫn dùng nội bộ để lọc box).
4. ALN-183 → Done.
Chưa rõ (Claude ghi, chờ Andy): đây là Andy quyết thay khách hay khách (James / Kinectrics) đã trả lời — nếu có thư khách, chép vào `docs/records/source/` bổ sung.