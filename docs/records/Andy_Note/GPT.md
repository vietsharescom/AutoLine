Kết luận: chọn phương án EXP-134 v1.1, nhưng chỉ chạy sau khi khóa lại một số điều kiện
Sau khi đọc README mới, tôi không chọn chạy tiếp thiết kế v1.0 trên 53 ảnh và 371 box nháp B. Tôi chọn hướng v1.1: tận dụng dữ liệu đã có, dùng 222 box đã có nhãn Andy v5 để kiểm tra câu hỏi thực sự còn bỏ ngỏ: GPT có gọi lớp tốt hơn khi dùng prompt lớp đóng và Feature Card hay không?

Đây là lựa chọn tốt hơn về hiệu quả chi phí, khả năng trả lời câu hỏi và tránh lặp lại thí nghiệm. Tuy nhiên, v1.1 hiện vẫn là DRAFT, cần sửa trước khi trình duyệt chạy.
1. So sánh các phương án
Phương án	Ưu điểm	Điểm yếu	Đánh giá
Chạy tiếp v1.0: GPT trên 53 ảnh, box nháp B	Đúng bối cảnh Stage 1, box máy thực tế	Chỉ LONG_SCRATCH đủ mẫu; tốn tiền; đã có dữ liệu cũ trả lời một phần; Feature Card v1.0 đo sai công thức chuẩn	Không chọn
Dùng dữ liệu cũ A0, không chạy GPT mới	0 USD; 702 box có GPT và Andy đánh dấu	Prompt cũ, tên tự do, nhãn cũ; không trả lời được tác dụng của prompt v2 và Feature Card	Dùng làm đường cơ sở
Chạy v1.1: A/B trên 222 box, nhãn v5	Cùng box, cùng nhãn, ghép cặp; ba lớp có mẫu; có thể kiểm tra tác dụng Feature Card	Tốn khoảng 3 USD; chỉ một người gán nhãn; Feature Card cần chống rò rỉ; tập toàn box lỗi nên không đánh giá đầy đủ nhận diện box rác	Chọn, có điều kiện
Không gọi GPT, chỉ dùng EXP-118/DINOv2	Không tốn API; đã có kết quả máy để so	Không trả lời câu hỏi GPT + Feature Card	Dùng làm baseline phụ

Căn cứ chính: README ghi 222 box, 62 ảnh, gồm LONG_SCRATCH 170, ABRASION 27, DEPOSIT 25; dữ liệu A0 cũ và nhãn v5 đã có sẵn. README(20261116-020423).md
 README(20261116-020423).md

2. Thiết kế tôi chọn
Dùng cùng 222 box, cùng ảnh, cùng nhãn Andy v5
A — GPT cơ sở

Ảnh + box đánh số + prompt v2 + class card


B — GPT có số đo

A + Feature Card đo theo REF-018 V3




Đối chiếu với nhãn Andy v5

Tính độ đúng theo lớp, macro-F1, ma trận nhầm lẫn, UNCERTAIN và lỗi gọi NON_DEFECT.


Quyết định

Nếu B tốt hơn A đủ mức đã định trước: mới đề xuất kiểm tra giá trị vận hành ở EXP-112. Nếu không: giữ A hoặc không dùng GPT cho tác vụ gọi lớp.


Lý do chọn A/B ghép cặp: khác biệt kết quả chủ yếu được quy về việc thêm Feature Card, thay vì bị lẫn với khác biệt ảnh, box, nhãn hay cấu hình model. A và B vẫn là hai điều kiện của cùng một model, không phải hai nguồn xác nhận độc lập. README đã ghi đúng điểm này. README(20261116-020423).md
 README(20261116-020423).md

3. Những điểm phải sửa trước khi chạy
Tôi xem đây là các điều kiện P0/P1, không phải phần tối ưu tùy chọn.
P0 — Chống rò rỉ Feature Card
README đã chọn chữ ký đặc tính bỏ-1-video: khi đánh giá box thuộc video X, chữ ký lớp phải được tính mà không sử dụng các box thuộc video X. Đây là hướng đúng.

Nhưng phải kiểm tra thực tế rằng:
- Việc chia fold thực sự theo video, không theo ảnh hay box.
- Mọi bước chọn đặc tính, chọn chiều phân biệt lớp và dựng chữ ký đều thực hiện bên trong fold huấn luyện.
- Không dùng nhãn của video đang được đánh giá để sửa Feature Card hoặc chọn công thức.
- Ghi rõ video nào bị loại khỏi từng chữ ký, số mẫu từng lớp còn lại và trạng thái hợp lệ của từng đặc tính.
Nếu chỉ bỏ video khi tính trung bình nhưng đã chọn đặc tính bằng toàn bộ nhãn, vẫn còn rò rỉ ở bước lựa chọn đặc tính.

README đã nhận diện nguy cơ này và chọn phương án bỏ-1-video; cần xác nhận code thực thi đúng chứ không chỉ có tên gọi trong tài liệu. README(20261116-020423).md

P0 — Không biến số đo chưa được xác nhận thành quy tắc
Feature Card phải ghi feature_id, trạng thái và quyền sử dụng của từng số đo. Không được để GPT hiểu rằng một số đo CANDIDATE hay MEASURED đã là ngưỡng có quyền bác bỏ box hoặc quyết định lớp.

Tôi đề nghị:
- Chỉ đưa số đo có công thức và vùng đo truy vết được về REF-018 V3.
- Ghi trạng thái bên cạnh từng số.
- Không đưa đặc tính chưa đủ thẩm quyền vào luật phủ quyết GPT.
- Nếu thiếu số đo hoặc công thức không chạy được trên box, đánh dấu invalid/không có dữ liệu, không tự thay bằng một công thức gần giống.
Đặc biệt, v1.0 đã dùng 6 số đo tự viết, không có feature_id, khác công thức và vùng đo trong sổ. Không được tái sử dụng kết quả A1 v1.0 như bằng chứng cho Feature Card chuẩn. README(20261116-020423).md

P1 — Giữ đúng phạm vi mà dữ liệu có thể trả lời
Tập 222 box đều là box lỗi. Vì vậy:
- Có thể đo tỷ lệ GPT gọi nhầm lỗi thật thành NON_DEFECT.
- Không thể kết luận GPT nhận diện tốt box rác hoặc đo precision trên toàn bộ vùng không lỗi.
- Không thể dùng tập này để chứng minh GPT thay thế được bước loại box rác.
- Không nên diễn giải kết quả của 3 lớp thành kết quả cho toàn bộ 8 lớp.
README đã nêu rõ giới hạn này; cần giữ nguyên trong báo cáo cuối. README(20261116-020423).md

P1 — Đặt đúng vai trò cho A0 cũ và EXP-118
Tôi sẽ dùng ba mốc so sánh:
1. A0 cũ – RPT-030: đường cơ sở lịch sử, không tốn tiền, nhưng khác prompt và cách gọi lớp.
2. EXP-118 – DINOv2: baseline máy không GPT, để biết GPT có tạo thêm giá trị so với hệ thống hiện có hay không.
3. A/B v1.1: so sánh chính để đo hiệu ứng Feature Card.
Không được coi A0 cũ là đối chứng hoàn toàn tương đương với A mới: prompt, cách đặt tên và phiên bản nhãn khác nhau. Đây là phép so sánh tham khảo, không phải thử nghiệm ghép cặp.
4. Tiêu chí ra quyết định
Tôi giữ ngưỡng trong README làm tiêu chí sàng lọc, nhưng diễn giải thận trọng:
Kết quả	Quyết định
B hơn A ít nhất 0,05 macro-F1 và KTC theo video không chồng	Có tín hiệu Feature Card hữu ích; đề xuất kiểm tra tiếp
B không hơn A	Không thêm Feature Card vào luồng GPT
GPT A và B đều yếu	Không dùng GPT làm bộ gọi lớp chính
Một lớp có n đủ và đạt ngưỡng đã định	Chỉ đề xuất thử PREFILL ở EXP-112 cho lớp đó
KTC rộng hoặc lớp thiếu mẫu	INCONCLUSIVE, không ép kết luận

Có một điều tôi muốn nhấn mạnh: đạt tiêu chí thống kê không đồng nghĩa đã chứng minh giảm công người. Độ đúng lớp chỉ là chất lượng dự đoán. Giá trị vận hành phải đo riêng bằng thời gian người thật, số lần sửa lớp, số box phải kiểm tra và tỷ lệ bỏ sót. Chính README cũng phân biệt thao tác ước tính với thời gian thật ở EXP-112. README(20261116-020423).md

5. Quyết định đề xuất
Chọn phương án v1.1
- Bỏ việc chạy tiếp v1.0 trên 53 ảnh/box nháp B.
- Giữ RPT-030 làm A0 lịch sử và EXP-118 làm baseline máy.
- Chọn A/B v1.1 trên 222 box, nhãn Andy v5.
- Bắt buộc xác nhận chống rò rỉ theo video và Feature Card đúng REF-018 V3 trước khi gọi GPT.
- Giữ kết quả ở mức EXPLORATORY; không tự động xóa box, không tự động xác nhận lớp, không đưa thẳng vào production.
- Không chạy phần Discovery, huấn luyện RF-DETR hay thay đổi pipeline Stage 1 trong cùng EXP này.
Về trạng thái phê duyệt: README ghi v1.0 đã được Andy duyệt ở QĐ 335, nhưng phần v1.1 vẫn ghi DRAFT, chờ QĐ 109. Do đó, phân tích này là đề xuất chọn phương án, không phải xác nhận v1.1 đã được duyệt chạy. README(20261116-020423).md


Bước tiếp theo hợp lý nhất: sửa README v1.1 thành bản trình duyệt, bổ sung checklist kiểm tra rò rỉ theo video và kiểm tra quyền sử dụng từng feature_id; chưa cần viết thêm pipeline hay tiêu tiền trước khi các điều kiện đó được xác nhận.