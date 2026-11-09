# Andy 2026-11-08 — QĐ 178: duyệt ALN-EXP-046 v0.6 (046A + 046B + 046C gom 1 README, duyệt 1 lần)

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #6.

Bối cảnh: README [ALN-EXP-046](../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) v0.5 có kế hoạch chạy cho 046A, còn 046B / 046C mới là thiết kế (hẹn "README v0.6 riêng khi mở"). Thiết kế 046B / C đã tư vấn 4 nguồn ở [ALN-CONS-058](../consultations/ALN-CONS-058_20261108_CONSULTATION_REQUEST_EXP046B_046C_U2R_GOP_XIEN.md) / [CONS-059](../consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) v1.0 (QĐ 174); 046A đã tư vấn GPT vòng 2 ([CONS-057](../consultations/ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) v1.1 §8).

Lời Andy (nguyên văn, theo thứ tự):
- **"ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md đề cập cả EXP-046A EXP-046B EXP-046C"**
- **"tại sao không gom hết cào cùng 1 lần tôi gửi tư vấn"**
- (Claude đề xuất viết v0.6 gồm cả 3 phần chạy được, duyệt 1 lần) → **"ok"**
- **"lần này gom lại là duyệt. vì s9ã tư vấn kỹ trước rồi"** (= "vì đã tư vấn kỹ trước rồi")

**Nội dung QĐ 178:** ALN-EXP-046 **v0.6 APPROVED** — 046A (§2) + 046B (§2B) + 046C (§2C) đúng nội dung v0.6; Andy duyệt bằng lời "gom lại là duyệt" vì thiết kế đã tư vấn kỹ (CONS-057 / 059), không gửi tư vấn lại. Thứ tự + cổng chạy theo §1 (046A ngay → 046B khi 046A tầng 2 + ALN-197 xong → 046C sau 046B). Đổi kế hoạch sau QĐ này → phiên bản mới + Andy duyệt lại (QĐ 109).

**Ghi thật (minh bạch):** các chi tiết Claude tự thêm khi viết v0.6, **không** có nguyên văn trong tư vấn — Andy duyệt cùng lượt, có thể yêu cầu sửa: danh sách test `test_u2r.py` (6) / `test_gop_xien.py` (8) · điều kiện "L_s bước U2 không tăng" + "box ghép đúng bị loại không tăng" trong cổng 046B · "gộp nhầm / bắc cầu không tăng" là cổng 046C (chọn tay) · 10 cặp kiểm mù trong bộ cặp D8 · X3 không chạy ở v0.6. Ngưỡng R ≥ −0,02 · 0,1 thao tác / ảnh · τ 0,5 · `overlap_t` 0,5 · `gap_s` 0,5 sợi = **chọn tay** (đã ghi trong tư vấn / QĐ 164 / 166).
