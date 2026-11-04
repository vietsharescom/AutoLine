# Andy 2026-11-04 — định hướng: AutoLine = tự động gán nhãn, khả năng tự động cao nhất; người chỉ kiểm tra / chỉnh

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 19, sau khi đọc ALN-CONS-044 v0.11 — phương án "người chọn lớp"). Lời Andy nguyên văn:

> "mục đích của autoline là giảm công reviewer. kể cả vẽ lại xoá hay là chọn lớp. vấn đề là khả năng thuật toán modle làm đến đâu tối ưu thế nào. chứ khg phải là có human lo. tóm lại là đề xuất khả năng tự động cao nhất chính xq1c nhất. người chỉ là hỗ trợ chỉnh và kiềm tra"

> "auto lable, tự động gán nhã là vậy. nếu autoline làm tự động cá detect và dán đúng lớp thì review ngồi chơi tiết kiệm công"

Cách hiểu của Claude (không phải lời Andy): đích thiết kế là **máy tự tìm vết + tự gán đúng lớp (+ mask)**; người duyệt chỉ **xác nhận / sửa / kiểm mẫu**. "Người chọn lớp" chỉ là mức khởi đầu cho lớp máy chưa đạt. Mọi tối ưu chọn theo **công người kiểm / ảnh**; mức tự động lên dần theo lớp khi số đo cho phép, có ảnh gold cài ẩn để không đánh đổi chính xác. Ghi vào ALN-CONS-044 v0.12 §0-F (trình duyệt) — chưa phải QĐ cho tới khi Andy duyệt.
