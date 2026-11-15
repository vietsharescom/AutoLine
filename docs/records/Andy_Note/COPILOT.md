ALN-CONS-070 — Báo cáo tư vấn chiến lược: Kiến trúc Specification-guided Learning cho AutoLine

Quan điểm của tôi: Đồng ý với kiến trúc mới của Andy, nhưng cần điều chỉnh cách triển khai để tránh biến Specification thành một nguồn Ground Truth sai mới.

Sau khi xem toàn bộ tiến trình AutoLine, từ EXP-045, EXP-047, EXP-102, EXP-104, EXP-106, EXP-118 đến REF-018 V3, tôi cho rằng Andy đã xác định đúng một vấn đề nền tảng:

Model hiện tại đang học từ những nhãn con người tạo ra bằng quan sát, trong khi dự án muốn model học từ những đặc tính vật lý có thể đo lường và kiểm chứng.

Đây là hướng có tiềm năng tạo ra sự khác biệt lâu dài, đặc biệt khi AutoLine cần phục vụ nhiều khách hàng, nhiều loại cáp và điều kiện camera khác nhau.

Tuy nhiên, tôi muốn làm rõ ba nguyên tắc:

Specification phải được xác nhận bằng dữ liệu và chuyên gia, không phải chỉ do thuật toán tự suy ra.
Nhãn sinh từ Specification phải qua kiểm soát chất lượng trước khi train RF-DETR.
Model sau khi train phải được kiểm tra độc lập, không dùng chính Specification tạo nhãn làm thước duy nhất để chứng minh model đúng.
PHẦN I. Đánh giá 9 câu hỏi
Q1. Kiến trúc Andy có đúng hướng không?
Kết luận: ĐỒNG Ý. Đây là hướng nên phát triển thành kiến trúc chính thức của AutoLine.

Tôi đánh giá kiến trúc của Andy tốt hơn việc tiếp tục train RF-DETR trên Ground Truth cũ mà không thay đổi nguồn nhãn.

Vì sao?

Hiện trạng:

Plain Text
Ảnh
↓
Human vẽ box
↓
Ground Truth
↓
Train RF-DETR

Vấn đề là Ground Truth có thể thiếu defect nhỏ, box không ôm sát pixel và định nghĩa lớp chưa thống nhất.

EXP-045 đã phát hiện trong 85 box bị xóa:

35 box là rác thật.
19 box là defect thật nhưng chưa có trong thước.
14 box bất định.
9 box sai hình học.
8 box thực tế có vết đúng.

Điều này chứng minh không thể coi mọi box người vẽ là chân lý tuyệt đối.

Kiến trúc mới
Plain Text
Ảnh gốc
↓
Human + Expert + AI
↓
Pixel Feature Discovery
↓
Technical Specification
↓
Code Feature Engine
↓
RF-DETR Proposal
↓
Đo đặc tính
↓
Sinh nhãn ứng viên
↓
Human xác nhận L1
↓
Training Dataset chuẩn
↓
Train RF-DETR
↓
Independent Validation
 
Điểm tôi muốn bổ sung

Andy đang mô tả Specification như thông số dẫn đường. Tôi đồng ý, nhưng Specification phải có hai cấp:

Cấp 1: Physical Definition

Ví dụ:

Scratch là hiện tượng cào xước bề mặt.
Crushed là biến dạng do ép/dập.
Abrasion là mài mòn bề mặt.
Deposit là vật chất bám trên bề mặt.

Cấp 2: Measurable Specification

Ví dụ:

Length/strand.
Width/strand.
Coherence.
Local contrast.
Edge sharpness.
Texture variance.

Cấp 1 trả lời defect là gì.

Cấp 2 giúp máy đo và phân biệt defect đó.

Không được dùng một đại lượng pixel duy nhất để thay thế định nghĩa vật lý.

Mức tin cậy: Cao.

Q2. Xây định nghĩa âm thế nào khi 94–97 box/ảnh là rác?
Kết luận: Phải xây Hard Negative Dataset có phân loại nguyên nhân, không chỉ gom các box người xóa.

Đây là phần quan trọng nhất để cải thiện Precision.

Hiện RF tạo khoảng 97–109 box/ảnh, trong khi chỉ khoảng 3 box đúng theo số liệu đo hiện tại.

Tỷ lệ này cho thấy vấn đề không chỉ nằm ở detector mà còn ở khả năng phân biệt defect với nền.

Tôi đề xuất xây 3 nhóm âm
Nhóm	Nội dung	Ví dụ
N1	Nền vật liệu bình thường	Vân sợi, khe sợi, mép sợi
N2	Hiện tượng hình ảnh không phải lỗi	Bụi, bóng, glare, đổi màu
N3	Vùng dễ nhầm với defect	Scratch giả, mảng tối, vệt sáng, texture bất thường

Đặc biệt phải có:

Plain Text
Hard Negative
+
Positive
+
Uncertain

Không ép mọi vùng không có Ground Truth thành Negative.

Có nên dùng box RF bị xóa làm âm?

Có, nhưng chỉ sau khi kiểm tra.

EXP-045 đã chứng minh một phần box bị xóa thực ra là defect thật.

Vì vậy:

Plain Text
Box bị xóa
≠
Negative chắc chắn

Tôi đề xuất mỗi mẫu âm có:

Plain Text
negative_reason
review_status
source_video
cable_type
Cỡ mẫu đề xuất

Vòng đầu:

100–150 mẫu âm N1.
100–150 mẫu âm N2.
100–150 mẫu âm N3.
200–300 mẫu dương đối chứng.

Đây là quy mô thử nghiệm ban đầu, không phải yêu cầu thống kê cuối cùng.

Mức tin cậy: Cao.

Q3. Sau V2 nên làm V4 trước hay ALN-317 trước?
Kết luận: Làm song song, nhưng có thứ tự phụ thuộc rõ ràng.

Tôi không muốn chờ hoàn tất toàn bộ V4 mới bắt đầu code đặc tính.

Nhưng cũng không cho phép ALN-317 tự động loại box khi chưa có Specification được xác nhận.

Tôi đề xuất:

Plain Text
REF-018 V3
|
+---------------------+
| |
v v
V4 Annotation Spec ALN-317
| Feature Engine
| |
+----------+----------+
|
v
Pixel Measurement
|
v
Human Verification
|
v
Specification v1
|
v
Generate Labels
|
v
Train RF
Phân biệt quyền sử dụng
Trạng thái đặc tính	Được phép làm gì?
MEASURED	Phân tích
REPLICATED	So sánh
VALIDATED	Gợi ý
APPROVED	Dùng trong quy trình
FINAL	Dùng làm tiêu chuẩn chính thức

ALN-317 có thể đo và ghi dữ liệu ngay.

Nhưng chưa được tự động xóa box dựa trên những ngưỡng chưa được duyệt.

Mức tin cậy: Cao.

Q4. Train RF-DETR trên nhãn sinh theo Specification như thế nào?
Kết luận: Train một lớp defect trước, sau đó mới mở rộng multi-class.

Tôi không khuyến nghị ngay lập tức train RF-DETR 7 lớp.

Lý do:

Scratch, abrasion, crushed còn chồng lấn.
Deposit và dirt/mold chưa có ranh giới ổn định.
Một số lớp ít mẫu.
Vùng dày đặc có thể chứa nhiều loại defect.
Giai đoạn 1: Chuẩn hóa Ground Truth
Plain Text
RF proposal
↓
Feature measurement
↓
Specification
↓
Candidate label
↓
Human L1
↓
Verified label

Nhãn phải lưu:

Class.
Box.
Attributes.
Severity.
Source.
Confidence.
Specification version.
Giai đoạn 2: Train RF-DETR một lớp
Plain Text
Class = DEFECT

Mục tiêu:

Phát hiện defect.
Không bỏ sót defect nhỏ.
Học nền âm khó.
Giai đoạn 3: Train nhiều lớp

Chỉ mở khi Class Specification đủ ổn định.

Có nên đưa pixel features thành đầu vào RF-DETR?

Tôi đề xuất thử theo thứ tự:

Giữ RF-DETR hiện tại.
Train trên nhãn chuẩn mới.
Thử auxiliary attribute heads.
Cuối cùng mới thử thêm feature maps hoặc kênh ảnh phụ.

Không nên sửa backbone và input representation ngay khi chưa biết nhãn chuẩn mới có cải thiện hay không.

Tránh vòng tự xác nhận

Gold không bao giờ train.

Nhãn sinh theo Specification phải có người xác nhận.

Video kiểm cuối phải độc lập với video dùng để xây Specification.

Mức tin cậy: Cao về thứ tự; vừa về kiến trúc multi-task cụ thể.

Q5. Ngưỡng theo từng loại cáp và khách mới
Kết luận: Dùng Specification chung về cách đo, nhưng hiệu chỉnh ngưỡng theo cáp.

EXP-095 đã chứng minh:

Plain Text
0/8 lớp giữ được ngưỡng z dùng chung

Đây là bằng chứng rất rõ.

Tôi đề xuất:

Plain Text
Universal Feature Definition
|
v
Cable Identification
|
v
Cable-specific Profile
|
v
Threshold Calibration

Ví dụ:

Plain Text
Cable A
69 px / strand
 
Cable B
56 px / strand
 
Cable C
44 px / strand

Cùng một scratch có thể có kích thước pixel khác nhau.

Khách mới

Tôi đề xuất thử:

1 ảnh sạch để nhận dạng cáp.
3 ảnh có nhãn để hiệu chỉnh ban đầu.
5 ảnh để kiểm tra hiệu quả hiệu chỉnh.

Đây là kế hoạch thí nghiệm, chưa phải bảo đảm đủ mẫu cho mọi lớp.

Mức tin cậy: Cao.

Q6. Có nên giữ toàn bộ box RF?
Kết luận: Đồng ý với Andy, không giới hạn Top-K cứng ở tầng proposal.

EXP-102 và EXP-119 đã chứng minh:

Top-7 làm mất nhiều defect.
Bỏ toàn bộ giới hạn làm công người tăng quá lớn.
Cần một tầng xác minh và phân loại ứng viên.

Tôi đề xuất:

Plain Text
RF-DETR
↓
NMS box trùng
↓
Candidate pool
↓
Specification / Verifier
↓
KEEP / REVIEW / REJECT

Không tự động loại chỉ vì điểm RF thấp.

Mỗi box bị loại phải có:

Plain Text
drop_reason

và truy vết được.

Tuy nhiên, cần có cơ chế giới hạn tải công việc người duyệt bằng cách phân nhóm review, không phải xóa defect theo Top-K.

Mức tin cậy: Cao.

Q7. Zero-shot và Class Card có nên quay lại?
Kết luận: Có. Tôi đồng ý duyệt thử nghiệm EXP-121.

Đây là phần bị bỏ sót trong các vòng trước.

Hiện:

REF-017 Class Card đã duyệt.
DINOv2 Logistic đã đạt macro-F1 0,677.
Scratch F1 0,85.
Abrasion F1 0,49.
Qwen3-VL local chưa từng thử gọi lớp trên LineVue.

Đây là cơ hội để kiểm tra một hướng khác.

Tôi đề xuất so sánh bốn nhánh
Nhánh	Cách làm
D	DINOv2 Logistic
Q4z	Qwen3-VL 4B zero-shot
Q4f	Qwen3-VL 4B few-shot
Q2z	Qwen3-VL 2B zero-shot

Thêm một nhánh kết hợp:

Plain Text
DINO confidence thấp
↓
Qwen second opinion
↓
Review / class suggestion
Vai trò hợp lý của Qwen
Đọc Class Card.
Mô tả hình thái.
Gợi ý tên lỗi.
Nhận diện các trường hợp chưa rõ.
Đưa ra giải thích.

Không dùng Qwen làm detector chính.

Không dùng kết quả Qwen làm Ground Truth tự động.

Mức tin cậy: Cao về việc nên thử; vừa về khả năng chạy tốt trên RTX 2060 6 GB.

Q8. Thước đo nào đáng tin khi Ground Truth cũ không chuẩn?
Kết luận: Phải dùng ba thước độc lập.
Thước	Vai trò
Independent expert review	Xác nhận defect thực sự
Pixel Specification	Kiểm tra đặc tính vật lý
Human workflow	Đo công thực tế

Tôi không muốn dùng IoU box vẽ tay cũ làm thước cuối duy nhất.

Cần đo:

Recall theo defect.
Precision theo defect.
Class accuracy.
Mask/region quality khi có thước phù hợp.
Thời gian người/ảnh.
Tỷ lệ người phải sửa hoặc từ chối kết quả máy.

Đặc biệt cần một tập video mới không tham gia xây Specification hoặc train.

Mức tin cậy: Cao.

Q9. Có đang đi sai hướng không?
Kết luận: Hướng đúng, nhưng có ba nguy cơ.

Rủi ro 1: Specification học theo chính box cũ

Nếu đo trên box cũ rồi dùng box cũ để xác nhận ngưỡng, sẽ lặp lại sai lệch ban đầu.

Rủi ro 2: Model học luật nhưng không học defect thật

Nếu Specification sinh nhãn mà không có human verification, model có thể học sai một cách rất nhất quán.

Rủi ro 3: Gộp tất cả nguồn dữ liệu thành một ngưỡng chung

EXP-095 đã cảnh báo rõ điều này.

Tôi đề nghị giữ ba nguyên tắc:

Gold độc lập không train.
Specification có version và provenance.
Mọi ngưỡng tự động loại phải có bằng chứng riêng.

Mức tin cậy: Cao.

PHẦN II. Kế hoạch 7 việc tiếp theo sau V2

Đây là thứ tự tôi thực sự khuyến nghị cho AutoLine.

Ưu tiên	Việc	Đầu ra	Điều kiện hoàn thành
P0	V4 Annotation Specification	Quy chuẩn vẽ box v0.2	Hai người áp dụng được nhất quán
P0	ALN-317 Feature Engine	Code đo đặc tính	Đo được từng box, có nguồn và version
P0	Negative Dataset	Kho mẫu âm	Có nhãn nguyên nhân và review
P1	EXP-121 Qwen Zero/Few-shot	Kết quả gọi lớp	So với DINOv2 trên video holdout
P1	Specification Label Generation	Nhãn chuẩn ứng viên	Human L1 xác nhận
P1	RF-DETR retraining	Model mới	Tốt hơn p23 trên gold độc lập
P2	Continuous Learning	Chu trình cập nhật	Có quy trình kiểm định trước khi đưa model mới vào sử dụng
PHẦN III. Những gì không nên làm

Tôi khuyến nghị dừng hoặc hoãn:

Không train RF-DETR thêm trên nhãn box tay cũ.
Không ép một ngưỡng pixel chung cho Hydro và LineVue.
Không cho Qwen tự quyết Ground Truth.
Không dùng DINO-kNN làm nguồn duy nhất để loại box.
Không tự động reject các defect chưa đủ đặc tính.
Không tuyên bố model chính xác hơn chỉ vì nó khớp Specification mà chính model đã học.
PHẦN IV. Quyết định chiến lược của tôi

Tôi muốn Andy xem đây là ba tầng của một hệ thống duy nhất:

Plain Text
TẦNG 1 — TECHNICAL KNOWLEDGE
Human + Expert + Pixel analysis
↓
Defect Specification
↓
Annotation Specification
 
TẦNG 2 — MACHINE IMPLEMENTATION
RF-DETR
↓
Feature Engine
↓
Specification Rules
↓
Qwen / DINO / Verifier
↓
Generate standardized labels
↓
Human verification
 
TẦNG 3 — MACHINE LEARNING
Verified standardized labels
↓
Train RF-DETR
↓
Model learns deeper features
↓
Independent validation
↓
Continuous improvement
Kết luận cuối cùng

Tôi đồng ý với Andy về nguyên tắc kiến trúc.

Điều AutoLine đang xây dựng không phải chỉ là một detector tốt hơn, mà là một hệ thống có khả năng biến kiến thức kỹ thuật của con người thành tiêu chuẩn đo được, sau đó biến tiêu chuẩn đó thành dữ liệu huấn luyện để model ngày càng thông minh hơn.

Đây là hướng có tiềm năng nhất để AutoLine phục vụ nhiều loại cáp và khách hàng mới.

Nhưng thành công phải được chứng minh bằng ba kết quả độc lập:

Specification phân biệt được defect thật với nền.
Nhãn sinh theo Specification được con người xác nhận.
Model train trên nhãn chuẩn mới thực sự tốt hơn model p23 trên video chưa từng thấy.

Nếu ba điều này đạt, AutoLine mới thực sự hoàn thành vòng lặp mà Andy mong muốn: Human discovers → Specification defines → Machine learns → Independent validation → Machine improves.