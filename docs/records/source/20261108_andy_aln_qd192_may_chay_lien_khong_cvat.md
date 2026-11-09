# Andy 2026-11-08 — QĐ 192: máy chạy liền 046B → lọc rác → train lại → đo, dùng thẳng 147 nhãn Andy; không giao thêm CVAT

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #24–#27.

Lời Andy (nguyên văn, theo thứ tự):
- "thực sự mệt cứ vễ làm hoài mà dự án không tới đâu."
- "nó đang kẹt ở đâu"
- "không lẻ không có các test cvat andy là không làm được"
- "hôm nay tôi đã làm 5h sửa trên từng vế , ghi chú từn vế lỗi gì. vậy mà lại gửi tôi list cvat làm lại. thực là chán claude"
- (Claude: task 59 không cần làm; không giao CVAT nữa tới khi Andy yêu cầu; máy dùng thẳng 147 nhãn EXP-045; chạy liền 046B → lọc rác → train lại → đo thao tác / ảnh; báo một bảng, không trình duyệt từng bước — "Andy nói 'làm' là tôi bắt đầu.") → **"làm"**

**Nội dung QĐ 192:** (1) **không giao việc CVAT / gán cho Andy** tới khi Andy yêu cầu; task 59 không bắt buộc (CA-039) · (2) máy dùng thẳng 147 nhãn Andy EXP-045 (`f1_andy_v1_20261108_sua1.csv`): `vet_chua_ve` → bổ sung thước (bản "thước + audit"); rác / N01 → dữ liệu lọc rác; lệch / trùng → kiểm NMS / U2 · (3) Claude **chạy liền không trình duyệt từng bước**: 046B ma trận NMS × U2 (đã duyệt QĐ 184) trên dự đoán đã lưu → lọc rác (ALN-209) → train lại RF-DETR (ALN-199) trên nhãn hiện có (pilot + L01 + Hydro, QĐ 89) → đo thao tác / ảnh trên Q4 (chẩn đoán); gold E3 để dành nghiệm thu cuối 1 lần (QĐ 154) · (4) báo Andy **một bảng** trước – sau · (5) vẫn hỏi Andy khi: tiêu tiền · xoá dữ liệu · đổi hướng. Số trên thước cũ = chỉ hướng, ghi rõ. Không đổi `stage1_nhap.yaml` khi chưa có kết quả + Andy xem bảng.
