Kết quả Hydro này làm rõ thêm một vấn đề quan trọng: prompt v2.2 không chỉ bỏ sót long scratch ở LineVue, mà còn có nguy cơ loại nhầm spaced strand ở Hydro. Đây là tín hiệu cho thấy câu loại trừ trong prompt đang xung đột với taxonomy, chứ không đơn thuần là GPT yếu ở hai lớp này.

Tôi đánh giá E1 đã hoàn thành tốt vai trò chẩn đoán. Tuy nhiên, cần giữ ranh giới giữa kết quả đo được và giả thuyết nguyên nhân.
1. Đánh giá kết quả Hydro
Lớp	Kết quả	Nhận xét
Welded strand	28/33	Tương đối tốt trong tập chẩn đoán
Deposit	34/57	Có khả năng tìm vùng
Spaced strand	7/122	Rất yếu
Hydro clean frames	0,28 box/frame	Có false alarm, cần tính đến chi phí review

P = 0,42 và R = 0,30 cho thấy GPT v2.2 chưa phải bộ tìm vùng có recall cao trên Hydro. R ghép tâm 0,51 cao hơn R IoU 0,30 là dấu hiệu cần xem xét độ khít của box, nhưng không được diễn giải thành recall đạt 0,51 theo matching chính.

Đặc biệt, 7/122 spaced strand là kết quả đáng chú ý. Câu Do not report ... gaps between strands có thể khiến GPT bỏ qua chính dấu hiệu bất thường của lớp này. Tuy nhiên, cần kiểm tra ảnh và box cụ thể để xác nhận mức độ ảnh hưởng.
2. Phát hiện chung từ LineVue và Hydro
Hai xung đột prompt–taxonomy có dấu hiệu rõ
LineVue – Long scratch
v2.2

3/39

v2.3 khám phá
13/39

Câu loại trừ “small or thin scratches / thin dark lines” có thể loại nhầm vết xước dài, mảnh.


Hydro – Spaced strand
v2.2
7/122

Câu loại trừ “gaps between strands” có thể loại nhầm khe bất thường giữa các sợi.


Điểm chung: prompt đang dùng dấu hiệu hình ảnh có thể xuất hiện ở defect để loại bỏ false positive. Điều này có thể làm giảm recall của chính những lớp cần phát hiện.

Nhưng chưa được kết luận rằng chỉ cần sửa hai câu là giải quyết được hai lớp. Cần kiểm tra thêm:
- Các spaced strand bị bỏ sót có thực sự thể hiện khe bất thường rõ ràng không?
- GPT có nhìn thấy vùng đó nhưng không tạo box, hay không nhận diện được dấu hiệu?
- Với long scratch, v2.3 tăng recall nhưng tạo 83 box sai; cần xác định false positive chủ yếu đến từ loại hình ảnh nào.
3. Tôi đề nghị xử lý theo thứ tự
Bước 1 – Khóa kết quả E1 hiện tại.
- Hydro v2.2: 516/516 lượt, diagnostic.
- LineVue v2.2: kết quả E1 chính.
- LineVue v2.3: exploratory trên 25 ảnh đã xem.
- Tổng chi phí khoảng 4,63 USD, dưới trần 7 USD.
Không ghi đè hoặc gộp các kết quả này.

Bước 2 – Kiểm tra lỗi taxonomy/prompt.

Tạo hai nhóm ảnh đối chiếu:
- Long scratch: các trường hợp Andy đánh dấu đúng, gồm cả vết mảnh.
- Spaced strand: các trường hợp chuyên gia xác nhận khe giữa sợi là bất thường, đối chiếu với khe bình thường.
Người đánh giá nên xem ảnh và nhãn chuyên gia trước, không xem GPT proposal trước khi đánh giá.

Bước 3 – Thiết kế prompt v2.4, chưa chạy ngay.

Tôi đề nghị sửa nguyên tắc loại trừ:
- Không loại thin hoặc dark chỉ dựa trên hình thức.
- Không loại gaps between strands một cách tuyệt đối.
- Phân biệt khe bình thường với khoảng cách bất thường giữa các strand.
- Phân biệt vết xước ngắn, li ti với long scratch chạy dọc strand.
Điểm quan trọng: mô tả dấu hiệu defect không có nghĩa GPT phải trả tên lớp. GPT vẫn chỉ trả region proposal.

Bước 4 – Chạy trên batch LineVue mới chưa xem.

Không dùng 25 ảnh cũ để tuyên bố v2.4 cải thiện độc lập. Nếu chưa có batch mới, chỉ được ghi kết quả là khám phá.
4. Kết luận đối với lựa chọn E3
Tôi chưa đề nghị lấy v2.3 làm cấu hình E3 mặc định:
- Recall tăng từ 0,10 lên 0,26.
- Precision giảm từ 0,42 xuống 0,20.
- Box sai tăng từ 11 lên 83.
- Trung bình 3,3 box sai/ảnh là gánh nặng đáng kể.
Hydro v2.2 cũng chưa chứng minh GPT có recall đủ tốt cho các lớp quan trọng, đặc biệt spaced strand.

Khuyến nghị của tôi: chưa khóa cấu hình GPT cho E3; trước tiên khóa báo cáo E1 v0.2 và thực hiện phân tích nguyên nhân hai lớp bị prompt loại nhầm. Nếu vẫn muốn chạy E3 để đo thời gian thao tác, phải ghi rõ đó là thăm dò workflow, không phải xác nhận chất lượng detector.
5. Một điểm cần bổ sung vào ALN-RPT-013 v0.2
Tôi khuyên thêm một mục riêng:

“Prompt–taxonomy conflict observed in E1”

Nội dung cần ghi:
1. Hai câu loại trừ cụ thể trong v2.2.
2. Hai lớp bị ảnh hưởng: long scratch và spaced strand.
3. Số liệu quan sát tương ứng.
4. Giả thuyết nguyên nhân, chưa xác nhận.
5. Hành động kiểm chứng và giới hạn của v2.3.
Như vậy báo cáo sẽ giữ được giá trị quan trọng nhất của E1: không chỉ cho biết GPT đang tìm vùng yếu, mà còn chỉ ra một rủi ro thiết kế prompt có thể làm hệ thống bỏ sót defect do chính taxonomy yêu cầu phát hiện.