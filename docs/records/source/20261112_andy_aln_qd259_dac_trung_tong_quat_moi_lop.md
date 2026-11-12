# QĐ 259 — Chủ trương: khảo sát lại TOÀN BỘ đặc trưng bề mặt mọi lớp → thông số kỹ thuật tổng quát cho dữ liệu mới ít ảnh
Ngày: 2026-11-12 | Nguồn: phiên Claude Code 40 — Tin #1121 / #1122

## Lời Andy nguyên văn
Tin #1121:
> *"mục đích nhận dạng học thêm đặc tính cáp. dùng xây dựng đặc trưng tồng quá"*

Tin #1122:
> *"còn nhớ đây là dự án autolable cho cáp, và hiện nay data gần =giống nhau chỉ có hydro và linvue. trong tương lại khi có khác khác new data vào thì autoline phải hiều đặc tính và nhận dạng labl ngay cho dù họ chỉ có vài image. đó la lý do phải khảo sát lại toàn độ đặc trưng quét bề mặt mô tả lỗi trích xuất đặc trưng ghi vào thông số kỹ thuật báo hàm cho tất cà. đang làm deposit, sau đó sẽ làm tiếp 7 clasee còn lại"*

## Nội dung
1. **Mục đích:** khách MỚI (dữ liệu khác Hydro / LineVue, có thể chỉ vài ảnh) → AutoLine phải hiểu đặc tính cáp + nhận dạng / gán nhãn ngay.
2. **Cách:** khảo sát lại toàn bộ đặc trưng — quét bề mặt, mô tả lỗi, trích xuất đặc trưng — ghi vào **thông số kỹ thuật bao hàm cho tất cả** (bảng tiêu chuẩn `configs/tieu_chuan_ky_thuat.yaml` v2), dạng **tương đối so nền cáp** để dùng được cho cáp khác đường kính / vật liệu.
3. **Thứ tự:** deposit trước (EXP-094 LineVue · EXP-095 Hydro) → **7 lớp còn lại** (scratch · abrasion · crushed · welded strand · spaced strand · bent strand · broken strand) cùng khuôn.
4. Phù hợp QĐ 107 (mục đích = tiết kiệm công người gán nhãn) + QĐ 119 (tự động cao nhất). Không đổi vận hành / B0; mỗi lớp vẫn README EXP được Andy duyệt (QĐ 109).
