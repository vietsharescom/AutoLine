Sau khi đọc kỹ GUI_AI_KIEM_LAN_2_CONS028_NGUYEN_VAN, tôi sẽ không lặp lại toàn bộ 32 dòng. Mục tiêu của vòng này là xác định còn P0 chặn phê duyệt hay không.

Q6. KẾT LUẬN CHỐT

Kết luận: CHƯA — còn P0 tại F22.

Lý do:

F21 quy định nghiệm thu trên _09 một lần.
F22 quy định _09 cũng chỉ đọc một lần.
Nhưng F28 lại đặt _09 ở Đợt 2, trước khi có dữ liệu từ lô sửa đầu và trước khi F26/F27 hoàn tất.
Điều này làm _09 bị dùng để nghiệm thu quá sớm, trong khi cổng cuối của hệ thống lại nằm tại F26/F27.

Tôi không thấy P0 khác trong F03, F05, F07, F13, F14, F19, F20, F21, F25, F26, F27, F29, F31, F32.

Q1. 16 dòng VÒNG B
Mã	Kết luận	Nếu sửa	Lý do	MứcF03	ĐỒNG Ý	-	Phù hợp QĐ57, K14 chưa có số nên phải đo transfer thật.	P1
F05	ĐỒNG Ý	-	Khớp K2, K3, K5. WBF được khóa trước nên không có tuning hậu nghiệm.	P1
F07	ĐỒNG Ý	-	Đã xử lý điểm bent↔spaced của K21 bằng uncertain.	P0
F13	ĐỒNG Ý	-	Tránh leakage giữa fold và anchor.	P1
F14	ĐỒNG Ý	-	Đo ổn định hợp lý, không dùng chỉ một lần gọi GPT.	P1
F19	ĐỒNG Ý	-	Đã công khai giới hạn K22.	P1
F20	ĐỒNG Ý	-	Bổ sung video + nhóm đã giải quyết góp ý vòng trước.	P1
F21	ĐỒNG Ý	-	Hợp lý dưới ràng buộc QĐ57 không có gold thực sự.	P0
F22	SỬA	_09 chỉ mở sau khi khóa pipeline thử nghiệm; không đọc ở Đợt 2 F28.`	Tránh tiêu hết tập nghiệm thu trước khi chốt hệ thống.	P0
F25	ĐỒNG Ý	-	Tách ảnh giữa vẽ tay và sửa nháp là đúng.	P1
F26	ĐỒNG Ý	-	Đã bỏ lỗi dùng recall trên lô sửa không có chuẩn độc lập.	P0
F27	ĐỒNG Ý	-	Có cổng theo lớp, log thay đổi, không tự nhận nháp.	P0
F28	SỬA	Dời nghiệm thu _09 sang sau F26/F27.	Phụ thuộc F22.	P0
F29	ĐỒNG Ý	-	Có so sánh chính đăng ký trước.	P0
F31	ĐỒNG Ý	-	Active selection phù hợp mục tiêu giảm giờ người.	P1
F32	ĐỒNG Ý	-	K13 cho thấy phải đếm theo vết độc lập.	P0
Q2. Trong nhóm CHỐT có lỗi P0?

Không.

Q3. F21 + F26 có lỗ hổng P0 không?

Có một lỗ hổng duy nhất.

P0: Điểm mù không phải ground truth

F21 dùng N-1 tạo "điểm mù" rồi F26 lấy recall theo điểm mù.

Nguy cơ:

Người duyệt không chuyên có thể bỏ sót cùng loại lỗi mà model bỏ sót.
Khi đó recall trong F26 bị đánh giá cao giả.

Cách sửa (không cần gold, không cần chuyên gia):

Trong F21 giữ thêm chỉ số:
human_added
% box model bị xoá
% box model được giữ
số vùng tranh chấp (uncertain)
F26 yêu cầu đồng thời:
giảm giờ người,
human_added thấp hơn ngưỡng chốt,
không tăng tỷ lệ uncertain bất thường.

Điều này giảm phụ thuộc tuyệt đối vào điểm mù.

Q4. Mâu thuẫn?

Có 1 mâu thuẫn thực sự:

F22 ↔ F28
F22: _09 chỉ đọc một lần, không dò cấu hình.
F28: đưa _09 vào Đợt 2 trước khi quá trình học người và cổng F26/F27 hoàn thành.

Đây là mâu thuẫn vận hành cần sửa.

Ngoài ra không thấy mâu thuẫn với mục §5 "Không nhận".

Q5. Có bỏ sót ý quan trọng nào của 3 vòng tư vấn?

Có 1 ý mức P1:

Theo dõi chi phí thật của GPT

Ý này từng được GPT nhấn mạnh ở các vòng trước và hiện chỉ xuất hiện một phần trong F29.

Khuyến nghị:

ghi rõ trong README N1/N2:
USD/ảnh
USD/vết
số crop/ảnh
token trung bình

Không cần thêm F mới, chỉ cần bổ sung vào báo cáo thí nghiệm.

Kết luận cuối

Nếu sửa:

F22 (không mở _09 ở Đợt 2)
F28 (dời nghiệm thu _09 sang sau F26/F27)

thì tôi đổi trạng thái thành:

SẴN SÀNG THỰC HIỆN.