1. Trước đây AutoLine đã thử GPT gọi tên như thế nào?

Có ba mốc quan trọng.

Mốc 1: RPT-030 – GPT gọi tên tự do

Dữ liệu:

702 box.
GPT tự mô tả tên lỗi.
Andy đánh dấu và đối chiếu.

Kết quả LineVue sau khi quy đổi tên:

Lớp	GPT gọi đúng
Scratch	89%
Abrasion	55%
Welded	0% gọi đúng welded
Deposit	6/26 nhận đúng nhóm

Đây là bằng chứng GPT có khả năng hiểu một số hiện tượng, nhưng tên gọi tự do không thống nhất với Canonical Taxonomy.

Ví dụ GPT có thể gọi:

Plain Text
scratch
surface scratch
gouge
scraping
abrasion

Trong khi hệ thống cần tên lớp chuẩn.

Hạn chế: chưa kiểm tra GPT với prompt đóng theo Canonical Classes v1.1 và chưa bổ sung đầy đủ đặc tính kỹ thuật vào đầu vào.

Mốc 2: EXP-134 v1.0 – GPT Zero-shot A0/A1

Thử nghiệm ban đầu:

Plain Text
A0 = Ảnh + Class Card
 
A1 = A0 + 6 đặc tính pixel

Chỉ chạy:

2 ảnh pilot.
4 request.
0,072 USD.

Mục tiêu ban đầu hợp lý, nhưng có ba hạn chế:

Chỉ có hai ảnh, chưa đủ đánh giá theo lớp.
Feature Card do Claude tự viết trong code, chưa lấy theo REF-018 V3.
Box nháp B trên pilot/Q4 không phải tập có đầy đủ nhãn lớp phù hợp cho mọi câu hỏi.

Vì vậy v1.0 chỉ là phép thử kỹ thuật, không phải bằng chứng về độ chính xác phân loại.

Mốc 3: EXP-118 – DINOv2 Logistic

Đây là baseline phân loại hiện tại:

Lớp	F1
Scratch	0,85
Deposit	0,70
Abrasion	0,49
Macro-F1	0,677

Kết quả cho thấy scratch khá tốt, deposit ở mức trung bình, abrasion còn yếu.

Nhưng EXP-118 sử dụng embedding DINOv2 và Logistic Regression, không phải GPT Zero-shot.

Do đó vẫn chưa trả lời câu hỏi:

GPT có thể sử dụng Specification của Andy để phân biệt defect tốt hơn khi trực tiếp quan sát ảnh không?

2. EXP-134 v1.1 khác gì v1.0?

Đây là điểm quan trọng nhất.

Nội dung	v1.0	v1.1
Dữ liệu	2 ảnh pilot thử máy	222 box, 62 ảnh
Nhãn	Box nháp B	Andy xác nhận lớp v5
Class Card	Cấu trúc cũ	Canonical Classes v1.1
Feature Card	6 số đo tự viết	REF-018 V3, Feature Card theo feature_id
Prompt	Prompt thử ban đầu	Prompt v2, lớp đóng
Câu hỏi	GPT có trả được tên không?	Specification có cải thiện việc gọi tên không?
Số tiền	0,072 USD đã dùng	Ước khoảng 3 USD, trần 5 USD

v1.1 có giá trị hơn vì lần đầu tiên GPT được kiểm tra với Class Card và Feature Card dựa trên Specification chính thức của Andy.

3. v1.1 đang kiểm tra ba giả thuyết gì?
Q1. GPT có gọi đúng tên lớp không?

Dữ liệu:

Lớp	Số box
Long scratch	170
Abrasion	27
Deposit	25
Tổng	222

Đây là ba lớp có thể kiểm tra.

Các lớp khác chưa đủ mẫu nên không được suy rộng kết quả.

Q2. Đặc tính kỹ thuật có giúp GPT tốt hơn không?

Đây là câu hỏi quan trọng nhất.

Hai nhánh:

A0:

Plain Text
Ảnh
+
Box
+
Class Card
↓
GPT
↓
Tên lớp

A1:

Plain Text
Ảnh
+
Box
+
Class Card
+
Feature Card
+
Pixel measurements
↓
GPT
↓
Tên lớp

Kết quả so sánh:

Plain Text
A1 - A0

Nếu A1 tốt hơn, đây là bằng chứng rằng các đặc tính kỹ thuật Andy xây dựng có thể giúp VLM hiểu defect tốt hơn.

Q3. GPT có nhận ra box không phải defect không?

Đây là câu hỏi rất quan trọng đối với Precision.

GPT có thể trả:

Plain Text
NON_DEFECT

cho:

Bụi.
Bóng.
Khe sợi.
Texture bình thường.
Vùng không phải lỗi.

Nhưng phải đo riêng:

Số defect thật bị GPT gọi nhầm NON_DEFECT.

Đây là rủi ro nguy hiểm hơn việc GPT gọi scratch thành abrasion.

4. Tôi thấy một rủi ro quan trọng trong v1.1 cần xử lý

Đây là điểm tôi muốn phản biện Claude.

Feature Card A1 được tạo từ EXP-095, trong đó các đặc tính đã được đo trên phần lớn chính những box đang được sử dụng trong EXP-134.

Bản README cũng đã ghi nhận vấn đề này.

Ví dụ:

Plain Text
EXP-095
↓
Tìm đặc tính scratch / deposit / abrasion
↓
Tạo Feature Card
↓
Đưa Feature Card vào GPT
↓
Chấm trên chính các box đó

Điều này có thể làm kết quả A1 tốt hơn một cách lạc quan.

Tôi đề xuất hai phương án

Phương án A: Giữ nguyên v1.1 nhưng giới hạn kết luận

Chạy A0/A1 như thiết kế hiện tại.

Kết quả chỉ được gọi là:

Plain Text
EXPLORATORY RESULT

Không tuyên bố Specification đã tổng quát hóa.

Phương án B: Kiểm định chéo theo video

Tạo Feature Card từ các video phát triển, sau đó đánh giá GPT trên video không tham gia xây Feature Card.

Đây là phương án khoa học hơn.

Tôi ưu tiên B nếu nguồn lực cho phép. Nếu chưa đủ dữ liệu, chạy A trước nhưng phải ghi rõ giới hạn.

5. Kết quả mong đợi phải là gì?

Tôi đề xuất không chỉ đặt mục tiêu Accuracy.

Chỉ số	Mục đích
Macro-F1	Độ chính xác tổng thể giữa các lớp
Precision từng lớp	GPT gọi lớp đó đúng bao nhiêu
Recall từng lớp	GPT bỏ sót bao nhiêu
Confusion matrix	Nhầm lớp nào với lớp nào
NON_DEFECT false alarm	Khả năng loại nhầm defect thật
Uncertain rate	GPT không đủ chắc bao nhiêu
A1 − A0	Giá trị bổ sung của Specification
USD/ảnh	Chi phí vận hành

Tôi đặc biệt quan tâm hai cặp:

Plain Text
Scratch ↔ Abrasion
Deposit ↔ Dirt/Mold

Đây là những ranh giới có tác động lớn đến chất lượng AutoLine.

6. EXP-134 v1.1 ảnh hưởng gì đến kiến trúc Andy?

Nếu A1 tốt hơn A0, chúng ta có bằng chứng cho kiến trúc:

Plain Text
Pixel Feature Engine
↓
Technical Specification
↓
Feature Card
↓
GPT Zero-shot
↓
Class suggestion

Đây là bằng chứng hỗ trợ FID-026.

Nếu A1 không tốt hơn A0, chưa thể kết luận Specification vô dụng.

Có thể:

Feature Card chưa đủ tốt.
Một số feature chưa VALIDATED.
GPT không hiểu cách diễn giải các số đo.
Ảnh crop chưa thể hiện đủ ngữ cảnh.
Ranh giới lớp chưa rõ.

Khi đó phải sửa Feature Card hoặc Specification trước khi đầu tư thêm vào VLM.

7. Quyết định tôi khuyến nghị
Hạng mục	Khuyến nghị
RPT-030	Giữ làm baseline GPT tự do
EXP-118	Giữ làm baseline DINO Logistic
EXP-134 v1.0	Chỉ giữ làm thử nghiệm kỹ thuật
EXP-134 v1.1	Nên thực hiện
A0/A1	Giữ nguyên thiết kế
Feature Card	Lấy từ REF-018 V3
Kiểm định chéo video	Bổ sung nếu đủ mẫu
Chi phí	Trần 5 USD, duyệt trước khi gọi
Kết luận cuối cùng

Tôi đánh giá EXP-134 v1.1 là một bước cần thiết, không phải lặp lại thử nghiệm cũ.

Nó kiểm tra một câu hỏi mà AutoLine chưa từng trả lời đúng nghĩa:

Khi GPT Zero-shot được cung cấp ảnh gốc, định nghĩa lớp chuẩn và các đặc tính kỹ thuật đo từ pixel, GPT có gọi tên defect chính xác hơn so với chỉ nhìn ảnh và Class Card hay không?

Nếu câu trả lời là có, Andy có bằng chứng để tích hợp Specification vào FID-026.

Nếu không, chúng ta biết phải cải thiện đặc tính, cách đo hoặc cách biểu diễn Specification trước khi tiếp tục.

Tôi khuyến nghị thực hiện EXP-134 v1.1, nhưng phải xem đây là thử nghiệm chứng minh giá trị của Technical Specification đối với VLM, chưa phải nghiệm thu khả năng gọi lớp trong production.