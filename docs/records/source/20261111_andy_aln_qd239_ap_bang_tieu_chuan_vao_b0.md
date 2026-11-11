# Andy 2026-11-11 — QĐ 239: áp bảng đặc tính kỹ thuật vào B0 ngay (chạy trước, README viết ngay sau)

Nguồn: chat phiên AutoLine 36 (giờ Andy UTC−5, 11/11), hàng đợi phiên 36 #10–11.

Andy: *"tại sao tôi nói áp dụng đặc tính kỹ thuật vào mà cứ lần quần hoài? vì sao không áp dụng"* → Claude nhận lỗi (CA-044), đề xuất bước `ap_tieu_chuan`: đọc bảng theo mã dòng, đúng hành động bảng ghi (gợi ý lớp / cờ / gom vùng cùng lớp — không xoá box), đo trên B0 pilot + L01 + E2, không E3, 0 USD.
Câu hỏi: *"Andy cho Claude làm ngay (code + chạy, README viết ngay sau như QĐ 237) không?"*

> "viết ngay làm cho tôi thấy ngay"

**Nội dung QĐ 239:** ngoại lệ QĐ 109 cho **ALN-EXP-081** (giống QĐ 237): chạy trước, README viết ngay sau. Phạm vi: đầu ra B0 có sẵn (pilot OOF, L01, E2 chỉ RF), không gọi GPT, không train, không E3, 0 USD, không đổi `stage1_nhap.yaml`.
