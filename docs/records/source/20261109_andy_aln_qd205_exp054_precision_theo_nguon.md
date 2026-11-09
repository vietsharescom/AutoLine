# Andy 2026-11-09 — QĐ 205: EXP-054 tăng precision theo nguồn box (phạm vi B), offline — "đồng ý làm ngay"

Nguồn: chat phiên AutoLine 30 (giờ Andy UTC−5, 09/11), hàng đợi phiên 30 #17. Andy gửi `GPT.md` 331 dòng (sha256 `a255b225…`) → Claude đề xuất phạm vi B → Andy gửi `GPT.md` 93 dòng (sha256 `8f13e0ceb0367ee88f68707847b92ad3ff76b128c8ab23c870da2fbe7e8f26f8`): GPT đồng ý B, sửa cách dùng `_09` (chỉ đánh giá theo điểm), soạn nội dung QĐ 205 (7 mục) → Claude đồng ý, "Andy trả lời đồng ý thì tôi ghi QĐ 205 … và viết README EXP-054 bản DRAFT để Andy duyệt" → Andy: **"đồng ý làm ngay"**.

Nội dung QĐ 205 (nguyên văn ý GPT §5, Andy đồng ý):
1. Phạm vi B: chọn RF per-box threshold trên OOF pilot + phân tích box theo nguồn GPT / RF; không lặp truy vết top-7 / U2 (đã có EXP-046A, EXP-053).
2. Audit GT: chỉ lập danh sách; không sửa nhãn, không tạo GT mới, không giao Andy.
3. Q4: chỉ chạy một lần sau khi khoá ngưỡng từ OOF pilot; ghi rõ Q4 đã dùng ở EXP-053 → xác nhận định hướng.
4. `_09`: đánh giá theo blind points với quy tắc point-based khoá trước; không báo P / R / F1 IoU.
5. Tiêu chí: giảm thao tác / ảnh (chính) · R tâm và R@0,3 giảm ≤ 0,02 · P@0,3 phải tăng · báo đủ P / R @0,3 / 0,5, F1, TP / FP / FN, thao tác, biến động theo video. Xếp loại ĐẠT / CHƯA ĐỦ BẰNG CHỨNG / KHÔNG ĐẠT.
6. Offline CPU, 0 USD, không train, không GPU, không thay checkpoint / production / GT.
7. Cổng: README DRAFT → Andy duyệt — **Andy "làm ngay" = cho chạy luôn** (README chép đúng 7 mục trên; ghi trung thực trong README).
