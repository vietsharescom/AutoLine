# Andy 2026-11-08 — QĐ 173: ngưỡng lỗi theo mắt người, nhưng phải đo mức máy phát hiện ổn định; máy hỗ trợ hết, người chỉ xem / duyệt / xác nhận

Nguồn: chat phiên AutoLine 28 (giờ Andy UTC−5, 08/11), hàng đợi phiên 28 #45.

Bối cảnh: Andy hỏi ngưỡng (EXP-045: *"cần giới hạn mức mà model có thể dễ detect nhất rồi gán threshold. dưới ngưỡng này thì không cho là lỗi"*). GPT (CONS-058 §1d Q20 → [ALN-CONS-059](../consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) v0.6 §2.6) chọn A: ngưỡng định nghĩa lỗi theo người; khả năng máy là đánh giá riêng. Claude hỏi trong chat (việc quyết số 5): *"Q20 = A: ngưỡng theo mắt người."*

Lời Andy (nguyên văn): **"theo mắt người nhưng phải đo mức máy phát hiện ổn định” và máy hỗ trợ hết . human chỉ xem review verify."**

**Nội dung QĐ 173:**
1. **Ngưỡng định nghĩa lỗi = theo mắt người** (người gán / chuyên gia của dự án quyết vết nào là lỗi; chuẩn 3 mức: lỗi rõ · không phải lỗi · `bat_dinh`).
2. **Bắt buộc đo "mức máy phát hiện ổn định"**: recall của máy theo cỡ vết (dài theo sợi, tương phản so nền) trên các vết người đã xác nhận — báo kèm mọi ngưỡng.
3. **Máy hỗ trợ hết, người chỉ xem / duyệt / xác nhận** (review · verify) — máy điền sẵn toàn bộ (box, kể cả box dưới ngưỡng gắn cờ cảnh báo thay vì bỏ), người không phải tự tìm / vẽ từ đầu. Khớp QĐ 119 (tự động hoá cao nhất).

Không thuộc QĐ này (chưa quyết): cổng vẽ lại pilot = Class Card v0 · D13 = A · D1 = C · khung Class Card v0 (CONS-059 §4 việc 1–4) · số ngưỡng cụ thể.
