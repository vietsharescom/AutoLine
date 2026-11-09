# Andy 2026-11-08 — QĐ 187: cho phép viết EXP-047 v0.7 DRAFT (đổi phương pháp đo theo QĐ 186) — chưa triển khai

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #17. Andy gửi đường dẫn `D:\AutoLine\docs\records\Andy_Note\GPT.md` — tệp 32 dòng (Andy soạn cùng GPT), sha256 `6cee0ad525f011679070beab8ef24b53434757f999bbe1aae9e7c6be50177ec4`.

Nguyên văn (đủ):
> Andy quyết định: CÓ. Cho phép viết EXP-047 v0.7 DRAFT theo QĐ 186 (4).
>
> Lý do: QĐ 186 đã cho thấy phép đo hiện tại chưa đủ ổn định trên ảnh thật. Đặc biệt, chiều dài có tương quan với kích thước box khá rõ (ρ=0,60, p=0,0005); vì vậy chưa thể dùng kết quả 2,3 so với 0,7 sợi để lập ngưỡng. Cần sửa phép đo trước khi tiếp tục phân tích đặc trưng.
>
> Tuy nhiên, Andy yêu cầu bản v0.7 phải giữ các ranh giới sau:
> 1. Tách phép đo khỏi kích thước box.
> - Box chỉ xác định vị trí ban đầu, không quyết định vùng đo.
> - Cửa sổ đo cố định theo sợi, neo tại tâm đốm; kích thước cửa sổ phải được định nghĩa rõ và dùng nhất quán.
> - Cho phép vùng đốm vượt ra ngoài box nhưng không vượt dải cáp.
> - Nền tham chiếu phải lấy từ cửa sổ cố định, không lấy từ vành phụ thuộc box.
> - Ghi rõ cách xử lý khi tâm đốm không ổn định, nhiều đốm gần nhau, hoặc cửa sổ chạm biên dải cáp. Không tự chọn một đốm khác để thay thế mà không ghi nhận.
> 2. N5 là cổng bắt buộc, không phải phép kiểm tra hình thức.
> - Chạy lại co/giãn box trên dữ liệu thật sau khi đổi phép đo.
> - Giữ nguyên tâm đốm khi perturb box để kiểm tra đúng tính độc lập với kích thước box.
> - Báo số ô hợp lệ ở từng mức co/giãn, tỷ lệ ô đổi vượt ngưỡng, mức thay đổi trung vị và tương quan với kích thước box.
> - Tiêu chí PASS/FAIL phải được viết trước khi chạy. Nếu N5 không đạt, dừng phân tích đặc trưng; không dùng kết quả cũ để thay thế.
> 3. M0–M4: đơn biến trước.
> - Định nghĩa chính xác từng phép đo, giả thuyết và cách chọn ngưỡng trước khi xem kết quả.
> - Báo kết quả theo video, độ phủ và số mẫu thực sự được đo; không chỉ báo một con số gộp.
> - Giữ bat_dinh riêng, không tự chuyển thành negative.
> - Chưa chạy mô hình đa biến hoặc chọn ngưỡng cuối cùng trước khi đánh giá đơn biến.
> 4. Giữ nguyên phạm vi và dữ liệu.
> - Ba nhóm vẫn là black dots/mold, light abrasion và small scratch.
> - Small scratch vẫn chờ dữ liệu positive từ ALN-197; không cố tạo ngưỡng khi chưa có positive.
> - Q4 vẫn là validation-only; không đưa vào dev.
> - Không train, không GPU, không thay đổi pipeline hay cấu hình sản xuất.
> Một điểm quan trọng: v0.7 chỉ là bản thiết kế phép đo mới. Việc Andy cho phép viết DRAFT không đồng nghĩa với phê duyệt triển khai hoặc chạy phân tích. Sau khi có DRAFT, trình Andy duyệt riêng các định nghĩa cửa sổ, N5 và M0–M4 trước khi code.
>
> CA-037 cũng cần được giữ trong lịch sử báo cáo: từ nay số liệu tổng phải lấy trực tiếp từ tệp kết quả, không cộng tay.
>
> Chỉ thị: viết EXP-047 v0.7 DRAFT, ghi rõ đây là thay đổi phương pháp đo theo QĐ 186; chưa triển khai cho đến khi Andy duyệt.

**Nội dung QĐ 187:** Claude viết **EXP-047 v0.7 DRAFT** (§2.4b phép đo độc lập box · §2.6b cổng N5 viết trước · §2.5b M0–M4 đơn biến trước) trong 4 ranh giới trên; **không** code / chạy cho tới khi Andy duyệt riêng định nghĩa cửa sổ, N5, M0–M4. CA-037 giữ trong lịch sử.
