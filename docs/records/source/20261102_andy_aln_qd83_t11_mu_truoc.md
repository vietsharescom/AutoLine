# Andy 2026-11-02 — QĐ 83: T11 pilot = vẽ mù trước (thiết kế A, thay QĐ 57) · trần 3 USD

Nguồn: chat phiên AutoLine 2026-11-02 (phiên 11, hàng đợi #555). Hộp hỏi Claude đưa sau khi vòng 1 vẽ mù xong trên CVAT task 49; Andy chọn nguyên văn:

1. "T11 vòng 1 đã vẽ mù xong (task 49, khoá). Chốt thiết kế A thay QĐ 57 …?" → **"Chốt A (Recommended)"**
2. "Trần USD cho đề xuất GPT M1 trên 25 ảnh pilot (ước 1–2 USD)?" → **"3 USD (Recommended)"**
3. "Vùng 'không phải lỗi' … dùng làm mẫu âm cho model học …?" → **"Ghi đề xuất, quyết sau (Recommended)"**

Lý do Andy nêu trước đó (#527, nguyên văn): "GPT đề xuất ↓ Andy nhìn đề xuất ↓ Andy sửa — không tạo ra nhãn độc lập. Kết quả cuối cùng luôn bị ảnh hưởng bởi GPT ít nhiều. Do đó T11 không thể chứng minh: GPT chính xác bao nhiêu. REF-015 đúng bao nhiêu. Andy tự phân biệt Bent/Spaced tốt thế nào."
Ý mẫu âm (#553, nguyên văn): "box bất định như cấm đen không lỗi khá nhiều. không nên đưa vào. nhưng có thể cho model học".

Cách hiểu của Claude (không phải lời Andy): FID-007 §3.7 đổi — **vòng 1 Andy vẽ mù** (CVAT local, không đề xuất máy; đã xong 25 / 25, khoá bản 2 sha 1354d48b9079…) → sau ≥ 1 ngày Claude chạy GPT M1 trên 25 ảnh (trần 3 USD, dừng khi chạm) → Andy xem đề xuất, so với vòng 1 + vẽ lại ~10 ảnh đã xáo (vòng lặp QĐ 37). QĐ 57 ("kiểm / sửa đề xuất máy, không vẽ tay") hết hiệu lực cho T11. Mẫu âm `khong_phai_loi`: CHƯA đổi D1b; ghi đề xuất cho bước train.
