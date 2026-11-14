ALN-RPT-046 – Tư vấn chuyên sâu V4
EXP-A: Annotation Specification v0.1 → v0.2 và kiểm tra đồng thuận

Tôi đánh giá V4 là bước quan trọng nhất để biến AutoLine từ một hệ thống AI thử nghiệm thành hệ thống gán nhãn có tiêu chuẩn kỹ thuật.

Tôi đồng ý với hướng Claude thiết kế, nhưng có một số điểm cần làm chặt hơn. Đặc biệt, phải phân biệt ba câu hỏi:

Hai người có nhìn thấy cùng một lỗi không?
Hai người có thống nhất một lỗi hay nhiều lỗi không?
Hai người có vẽ box giống nhau không?

Ba câu này không thể dùng một chỉ số IoU để đánh giá chung.

1. V4 thực sự giải quyết vấn đề gì?

Hiện AutoLine có một vấn đề nền tảng:

Plain Text
Ảnh LineVue
↓
Andy nhìn thấy 5 vết
↓
Andy vẽ 5 box
 

Nhưng chưa có bằng chứng rằng một người khác nhìn cùng ảnh sẽ:

Thấy đúng 5 vết.
Gọi đúng 5 lỗi.
Vẽ đúng 5 box.
Tách/gộp các vết giống Andy.

Nếu không thống nhất điều này, model sẽ học cách Andy vẽ chứ chưa chắc học được cách nhận diện defect.

Đây là lý do V4 cần tồn tại.

Tôi đề xuất V4 có 4 mục tiêu
Mục tiêu	Câu hỏi cần trả lời
M1. Detection agreement	Có cùng nhận ra vùng lỗi không?
M2. Instance agreement	Có thống nhất số lượng lỗi không?
M3. Classification agreement	Có gọi cùng tên lỗi không?
M4. Geometry agreement	Có vẽ box/mask tương tự không?

Không được gộp cả bốn thành một điểm đồng thuận duy nhất.

Ví dụ, hai người cùng xác nhận một vùng có scratch nhưng một người vẽ 1 box, người kia vẽ 3 box. M1 đạt, M2 và M4 có thể không đạt.

Đó là thông tin quan trọng để sửa Annotation Specification.

2. V4.1 – Ba loại đối tượng phải được định nghĩa rõ

Tôi đồng ý với ba loại trong RPT-046.

A. defect_instance

Đây là một lỗi vật lý hoặc một đơn vị lỗi theo quy chuẩn.

Ví dụ:

Plain Text
Một scratch liên tục
= 1 defect_instance

Một scratch đứt thành ba đoạn nhưng được quy chuẩn xác định là cùng một vết:

Plain Text
1 defect_instance
├── fragment 1
├── fragment 2
└── fragment 3

Không được mặc định mỗi box là một defect.

B. tight_box

Box ôm sát vùng lỗi thực sự.

Dùng cho:

Định vị.
Đo đặc tính.
Train detector.
Đánh giá hình học.

Đây phải là box chuẩn chính của Annotation Specification.

C. review_roi

Vùng rộng hơn để người xem ngữ cảnh.

Ví dụ:

Plain Text
Một vùng có 15 scratch nhỏ

Thay vì bắt người vẽ 15 box, hệ thống có thể tạo một review ROI.

Nhưng cần lưu ý:

Review ROI không phải defect_instance và không được dùng thay tight_box khi tính IoU hoặc đo kích thước defect.

Tôi muốn bổ sung trường:

Plain Text
parent_region_id

để liên kết defect_instance với review_roi.

3. V4.2 – Quy chuẩn hình học phải cụ thể đến mức nào?

Đây là phần tôi muốn Claude làm kỹ hơn.

Một Annotation Specification tốt phải trả lời được câu hỏi: hai người khác nhau cầm cùng ảnh, họ có thể vẽ theo cùng một quy trình không?

Tôi đề xuất các quy định sau.

3.1. Hệ tọa độ

Phải khóa:

Plain Text
Image width
Image height
 
x_min
y_min
x_max
y_max

Quy định rõ:

Tọa độ bắt đầu từ 0 hay 1.
Biên phải/dưới inclusive hay exclusive.
Có cho phép tọa độ thực không.
Cách làm tròn.
Cách clipping khi box vượt ảnh.
Cách xử lý box có chiều rộng hoặc chiều cao bằng 0.

Không được để CVAT, Python và RF-DETR hiểu tọa độ khác nhau.

3.2. Quy định tight_box

Tôi đề xuất:

Box phải bao toàn bộ pixel được người xác nhận là defect, không bao thêm phần nền không cần thiết.

Không dùng một tỷ lệ lề chung cho tất cả lớp.

Ví dụ:

Scratch: box ôm vệt mảnh.
Deposit: box bao toàn bộ vùng deposit.
Crushed: box bao vùng biến dạng.
Welded: box bao phần kim loại/sợi bị hợp nhất.
3.3. Quy định vết đứt đoạn

Phải phân biệt:

Plain Text
Một defect nhiều fragment

với:

Plain Text
Nhiều defect độc lập

Tôi đề xuất lưu:

JSON
{
"defect_id": "D001",
"fragment_ids": ["F001", "F002", "F003"],
"class_id": "LONG_SCRATCH"
}

Không nên chỉ lưu ba box độc lập mà mất quan hệ giữa chúng.

3.4. Quy định vùng dày đặc

Cần có ví dụ minh họa riêng:

Nhiều scratch cùng loại.
Scratch và abrasion trộn.
Deposit nằm cạnh scratch.
Vết giao nhau.
Vết nhìn rõ riêng trong vùng dày đặc.

Không bắt người gán nhãn phải tách những vết mà bản thân ảnh không đủ thông tin để phân biệt.

4. V4.3 – Thiết kế kiểm tra đồng thuận

Đây là phần quan trọng nhất về mặt thống kê.

Tôi đồng ý với thiết kế của Claude:

30 ROI pilot.
Hai người gán độc lập.
Sửa Specification thành v0.2.
Khoảng 100 ROI xác nhận từ video khác.

Nhưng tôi muốn chia thành hai vòng rõ ràng.

Vòng 1: 30 ROI để phát hiện lỗi trong Specification

Tôi đề xuất phân tầng:

Nhóm	Số ROI đề xuất
Scratch thưa	5
Scratch đứt đoạn	5
Scratch dày đặc	5
Deposit / chấm đen	5
Abrasion / glare	5
Crushed / gouge / vùng hỗn hợp	5
Tổng	30

Đây là phân bổ đề xuất.

Nếu một nhóm không có đủ mẫu thì không ép quota, ghi rõ thiếu.

Cách thực hiện
Plain Text
Cùng 30 ROI
|
+------ Andy
|
+------ Annotator 2
 
Hai người làm độc lập
Không xem nhãn của nhau
Không xem box máy
Không trao đổi trong lúc gán
|
↓
So sánh kết quả
|
↓
Phân tích bất đồng
|
↓
Sửa Annotation Specification
|
↓
v0.2

Không được dùng 30 ROI này để tuyên bố v0.2 đã được kiểm định độc lập, vì chính các ROI này đã tham gia sửa quy chuẩn.

Vòng 2: 100 ROI xác nhận

Dùng video khác với 30 ROI pilot.

Không chỉnh quy chuẩn trong lúc gán.

Nếu có bất đồng, ghi nhận nhưng không sửa kết quả để làm đẹp thống kê.

Nếu phát hiện lỗi quy chuẩn nghiêm trọng, tạo v0.3 và một tập xác nhận mới.

Đây là nguyên tắc quan trọng để tránh overfitting vào 30 ROI ban đầu.

5. V4.4 – Các chỉ số phải đo

Tôi đề xuất không chỉ sử dụng IoU và Cohen's Kappa.

Phải chia thành bốn nhóm.

Nhóm A: Đồng thuận có lỗi hay không

Sử dụng:

Cohen's Kappa.
Positive agreement.
Negative agreement.
Confusion matrix.

Vì tỷ lệ lỗi và không lỗi có thể mất cân bằng, chỉ báo cáo Kappa có thể gây hiểu nhầm.

Ví dụ: hai người đồng ý 95% vùng là không lỗi nhưng bất đồng ở phần lớn defect hiếm. Accuracy cao không có nghĩa quy chuẩn tốt.

Nhóm B: Đồng thuận số lượng defect

Đo:

Plain Text
Number of defects per ROI

Ví dụ:

ROI	Andy	Annotator 2
A	3	3
B	5	2
C	1	1
D	8	6

Đây là chỉ số đặc biệt quan trọng cho scratch dày đặc.

Nhóm C: Đồng thuận lớp lỗi

Dùng:

Macro-F1 giữa hai người.
Cohen's Kappa.
Weighted Kappa cho severity.
Confusion matrix theo lớp.

Phải báo riêng:

Plain Text
Scratch ↔ Abrasion
Crushed ↔ Gouge
Deposit ↔ Mold

Đây là những cặp dễ bất đồng nhất hiện nay.

Nhóm D: Đồng thuận hình học

Đo:

IoU box giữa hai người.
Median IoU.
Phân vị P10/P90.
Số box không ghép được.
Sai lệch diện tích.
Sai lệch tâm.
Sai lệch chiều dài/rộng theo sợi.

Đặc biệt, phải ghép box theo quy tắc 1–1 trước khi tính IoU.

Không được lấy một box của Andy ghép với nhiều box của người thứ hai.

6. Các ngưỡng nghiệm thu của V4

Trong RPT-046, Claude đề xuất:

Chỉ số	Mốc pilot nội bộ
Đồng thuận số instance	≥ 85%
Kappa lớp	≥ 0,70
Weighted Kappa severity	≥ 0,60
Median IoU	≥ 0,70

Tôi đồng ý giữ các con số này làm mốc nội bộ để xem xét, không coi là tiêu chuẩn quốc tế.

Tôi muốn bổ sung:

Không chỉ báo trung bình chung.
Phải báo riêng theo loại defect.
Phải báo riêng vùng dày đặc.
Phải báo số trường hợp bất định.

Ví dụ:

Plain Text
Overall Kappa = 0.82

nhưng:

Plain Text
Scratch = 0.90
Deposit = 0.85
Abrasion = 0.48
Crushed = 0.55

thì Annotation Specification chưa thể coi là ổn định cho tất cả lớp.

7. Một rủi ro quan trọng: hai người cùng sai

Đây là điểm tôi muốn bổ sung vào RPT-046.

Hai người đồng ý không có nghĩa họ đúng theo bản chất vật lý.

Ví dụ:

Cả hai cùng gọi một chấm đen là deposit.
Nhưng thực tế đó là bụi.
Kappa vẫn cao.

Do đó V4 cần thêm expert adjudication cho một số trường hợp khó.

Tôi đề xuất:

Hai người gán độc lập.
Người chuyên môn thứ ba phân xử các bất đồng quan trọng.
Các trường hợp không có đủ bằng chứng được giữ UNCERTAIN.

Nếu không có chuyên gia thứ ba, phải ghi rõ đây là mức đồng thuận nội bộ, không phải ground truth chuyên gia.

8. Tôi sẽ sửa gì trong thiết kế V4 hiện tại?

Tôi đề xuất giữ nguyên 30 ROI và 100 ROI, nhưng thêm bốn đầu ra bắt buộc:

instance_agreement.csv: so số lượng và quan hệ fragment.
class_agreement.csv: so class và severity.
geometry_agreement.csv: so box/mask.
disagreement_catalog.csv: lưu từng trường hợp bất đồng và nguyên nhân.

Mỗi trường hợp bất đồng phải được phân loại:

Plain Text
D1: Không thống nhất có defect hay không
 
D2: Không thống nhất số defect
 
D3: Không thống nhất class
 
D4: Không thống nhất severity
 
D5: Không thống nhất box geometry
 
D6: Không thống nhất tách/gộp fragment
 
D7: Không đủ thông tin

Nhờ đó, khi sửa v0.2, Andy biết phải sửa định nghĩa nào thay vì chỉ tăng số lượng mẫu.

9. V4 có ảnh hưởng gì tới RF-DETR?

Rất lớn.

Nếu V4 không ổn định:

Plain Text
Annotation không nhất quán
↓
Training label nhiễu
↓
RF-DETR học không ổn định
↓
Precision / Recall khó cải thiện

Ngược lại, khi V4 đạt mức đồng thuận phù hợp:

Plain Text
Annotation Specification v0.2
↓
Ground Truth có kiểm soát
↓
RF-DETR training
↓
DINOv2-kNN
↓
Machine evaluation

Đây là lý do tôi không muốn train lại RF trước khi hoàn thành V4.

10. Quyết định cuối cùng tôi khuyến nghị
Hạng mục	Khuyến nghị
V4 v0.1	Giữ cấu trúc hiện tại
30 ROI pilot	APPROVE
Hai người gán độc lập	Bắt buộc nếu có thể
Sửa thành v0.2	Sau khi phân tích bất đồng
100 ROI xác nhận	APPROVE
Kappa	Đo riêng từng nhiệm vụ
IoU	Đo riêng hình học
Vùng dày đặc	Có nhóm riêng
UNCERTAIN	Bắt buộc hỗ trợ
Người thứ ba	Ưu tiên cho ca khó
Kết luận quan trọng nhất

V4 không nhằm chứng minh Andy vẽ đúng hay người thứ hai vẽ đúng. V4 nhằm chứng minh hai người có thể áp dụng cùng một Specification và tạo ra dữ liệu nhất quán hay không.

Nếu chưa đạt, phải sửa Specification, không được đổ lỗi cho model.

Và tôi muốn giữ một nguyên tắc cho toàn bộ AutoLine:

Model chỉ được train trên một quy chuẩn mà con người đã hiểu, áp dụng và kiểm tra được mức đồng thuận. Không được dùng model để thay thế việc giải quyết bất đồng trong chính định nghĩa defect.