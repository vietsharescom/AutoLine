# QĐ 329 — M04 bắt đầu bằng metadata + trình tự khung (hai video có cùng lượt quay không); DINOv2 + SIFT chỉ khi chia tập thật sự cần (Andy Tin #1724, 2026-11-15, phiên 51)

Bối cảnh: EXP-135 (DINOv2 + SIFT + Andy) đã chạy: Q3 INCONCLUSIVE, `_14` / `_09` 0 ứng viên; Claude đề xuất README v1.1 (SIFT mọi khung, vài giờ máy).

Nguyên văn Andy:
> *"chỉ là hai video có thuộc cùng lượt quay không, không cần bắt đầu bằng toàn bộ pipeline DINOv2 + SIFT phức tạp. Hãy kiểm tra metadata và trình tự frame trước. Chỉ mở rộng sang nhận dạng cùng đoạn cáp vật lý khi mục tiêu chia tập dữ liệu thực sự yêu cầu điều đó."* (Tin #1724)

Quyết định:
1. Câu hỏi M04 thu hẹp: **hai mã video có thuộc cùng một lượt quay không** — kiểm bằng **metadata** (tên tệp, ngày, EXIF, kích thước / mã hoá ảnh) + **trình tự / khoảng số khung**. Máy làm, 0 USD, không model.
2. Nhận dạng **cùng đoạn cáp vật lý** (DINOv2 + SIFT, EXP-135) **chỉ mở rộng khi mục tiêu chia tập thật sự cần**. README v1.1 EXP-135 **không viết / không chạy** cho tới khi đó. Kết quả EXP-135 lượt 2 giữ làm tham khảo.
3. Theo QĐ 326 / 328: cập nhật RPT-046 trước khi làm.
