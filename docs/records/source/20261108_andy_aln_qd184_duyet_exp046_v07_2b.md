# Andy 2026-11-08 — QĐ 184: duyệt ALN-EXP-046 v0.7 §2B (ma trận NMS × U2)

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #13.

Bối cảnh: theo QĐ 183, Claude viết [ALN-EXP-046](../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) v0.7 §2B DRAFT — ma trận B0 (hiện hành) · B1 NMS-only (IoU ≥ 0,5) · B2 U2-only (U2r-0.5) · B3 NMS + U2 "chứa ≠ trùng" (chính) · B4 U2-nguyên-tắc; đo 6 nhóm + theo dõi F060 và lỗi 046A; tiêu chí 3 trạng thái; test `test_nms_u2.py` (8); chạy sau ALN-199 + ALN-197. Claude hỏi: "Andy cần duyệt: §2B v0.7."

Lời Andy (nguyên văn): **"duyệt: §2B v0.7."**

**Nội dung QĐ 184:** ALN-EXP-046 **v0.7 APPROVED** (§2B đúng nội dung DRAFT; 046A / §2C không đổi). Thời điểm chạy 046B giữ theo QĐ 183: **sau ALN-199 và ALN-197**; trước đó không chạy, không GPU, không đổi pipeline production. Đổi ngưỡng / logic chứa sau QĐ này → biến thể mới + phiên bản README mới + Andy duyệt.
