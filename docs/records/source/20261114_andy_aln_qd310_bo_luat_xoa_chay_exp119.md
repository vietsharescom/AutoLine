# QĐ 310 — Bỏ hết luật xoá trong nháp: chạy thử ngay EXP-119 + báo cáo (Andy Tin #1571 / #1574, 2026-11-14, phiên 48)

Bối cảnh: Claude kiểm `configs/stage1_nhap.yaml` (Tin #1571): còn gate cả ảnh 0,3 · top-7 · gộp vết dài (QĐ 250 chỉ chạy thử EXP-092, QĐ 268 chỉ đổi IoMin → IoU + tắt GPT). EXP-102: gate làm mất 13–28 % vết (pilot 7 / 23 · Q4 14 / 30 ảnh bỏ trắng); vết mất do gate là vết to (dài p50 5,4 sợi).

Nguyên văn Andy:
> *"ban đầu có nhiều restriction và cả luật u2 lọc box của gpt và rf. Vì lọc nhiều quả mất 65% boxes. Tôi yêu cầu bỏ hết restristion."* (Tin #1571)
> *"làm thử ngay báo cáo"* (Tin #1574)

Quyết định:
1. Chạy ngay **ALN-EXP-119** (ngoại lệ QĐ 109 như QĐ 250: chạy trước, báo cáo cùng lượt): H1 · bỏ gate · tắt gộp dài · cả hai · mọi box — pilot + Q4, dự đoán RF đã lưu, 0 USD.
2. Đổi `stage1_nhap.yaml` **chờ Andy chọn sau khi xem số** (EXP-119 §5).
