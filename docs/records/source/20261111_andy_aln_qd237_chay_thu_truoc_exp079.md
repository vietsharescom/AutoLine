# Andy 2026-11-11 — QĐ 237: chạy thử EXP-079 (áp bảng đặc tính lên B0) trước, viết kế hoạch thử nghiệm sau

Nguồn: chat phiên AutoLine 35 (giờ Andy UTC−5, 11/11), hàng đợi phiên 35 #74–75.

Andy: *"bảng đặc tính hiện nay có thể áp dụng ngay vào và cho chạy thử mẫu test xem pipeline có hiệu quả không. cho tôi phương án"* → Claude đề xuất EXP-079 (áp 6 dòng tiêu chuẩn đã có số lên đầu ra B0 pilot OOF + Q4, so B0 vs B0 + bộ kiểm).

> "ưu tiên cho chạy thử mà chưa cần kế hoạch thử nghiệm viết sau."

**Nội dung QĐ 237:** ngoại lệ QĐ 109 **chỉ cho EXP-079 lượt thử**: chạy trước, README (mục đích · dữ liệu · cách làm · tiêu chí) viết ngay sau, ghi rõ "tiêu chí đặt sau khi chạy" để đọc kết quả thận trọng. Phạm vi: đầu ra B0 có sẵn (pilot OOF + Q4), không gọi GPT, không train, không E3, 0 USD. Không đổi `stage1_nhap.yaml`.
