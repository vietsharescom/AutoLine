Tư vấn duyệt ALN-EXP-113 v1.1
Pixel GT Specification + Bước B2 – Kiểm tra ảnh hưởng của máy đến quyết định người gán nhãn

Tôi đã đọc phiếu cross-check GUI_AI_CROSSCHECK_EXP113_v11.md, đối chiếu với FID-000 v1.0, FID-002 v0.7 và kiến trúc Pixel-first của Andy.

Kết luận: Tôi đồng ý triển khai hướng v1.1, nhưng đề nghị sửa 4 điểm trước khi Andy duyệt chính thức.

Đây là bước rất quan trọng vì EXP-113 đang chuyển từ quy chuẩn vẽ box truyền thống sang quy chuẩn Ground Truth dựa trên pixel và Technical Specification.

I. Đánh giá Pixel GT Specification
1. Pixel GT Specification thực sự làm gì?

Tôi đồng ý bổ sung phần này vào quy chuẩn.

Nó phải trả lời:

Pixel nào thực sự thuộc defect, pixel nào thuộc nền, pixel nào chưa đủ bằng chứng?

Ví dụ LONG_SCRATCH:

Plain Text
Ảnh gốc
↓
Xác định vùng bất thường
↓
Đo pixel
↓
Đối chiếu Scratch Specification
↓
Xác định vùng pixel thuộc scratch
↓
Human xác nhận
↓
Pixel GT

Đây là nền tảng để sau này:

Tạo mask.
Sinh tight_box.
Đo đặc tính.
Tạo training labels.
Huấn luyện RF-DETR.

Tôi đồng ý với hướng pixel-first.

2. Bảng Pixel GT 8 lớp cần có những gì?

Tôi đề xuất mỗi lớp phải có các trường:

Trường	Ý nghĩa
class_id	Lớp chuẩn
positive_pixel_definition	Pixel nào được coi là thuộc defect
negative_pixel_definition	Pixel nào không thuộc defect
boundary_definition	Xác định ranh giới vùng
measurement_features	Đặc tính cần đo
measurement_unit	Đơn vị
source_profile	Hydro/LineVue
cable_profile	Cáp A/B/C hoặc loại khác
reference_examples	Ảnh mẫu
validation_status	Trạng thái xác nhận
uncertainty_policy	Xử lý vùng không rõ

Đặc biệt, phải phân biệt:

Plain Text
Pixel thuộc defect

với:

Plain Text
Pixel nằm trong bounding box

Hai khái niệm này hoàn toàn khác nhau.

II. Những điểm cần chỉnh trong bảng 8 lớp

Tôi muốn nhấn mạnh năm cặp hoặc nhóm dễ nhầm.

Lớp	Vấn đề cần giải quyết
LONG_SCRATCH	Scratch mảnh, xiên, đứt đoạn
ABRASION	Mảng mòn sáng, phá vân, dễ nhầm glare
CRUSHED	Biến dạng sợi, không chỉ là vùng tối
BENT	Độ cong đường trục sợi
SPACED	Khe giữa các sợi, phân biệt với bent

Ngoài ra:

DEPOSIT phải phân biệt bụi/mốc.
BROKEN phải xác định vùng đứt và đầu sợi.
WELDED phải xác định vùng hợp nhất vật liệu.
Một nguyên tắc quan trọng

Không được dùng một ngưỡng pixel duy nhất cho cả tám lớp.

Ví dụ:

Plain Text
Scratch:
Length + Width + Orientation + Coherence
 
Abrasion:
Area + Texture disruption + Brightness
 
Crushed:
Strand deformation + Boundary geometry
 
Spaced:
Gap width + Gap length + Strand position

Đặc tính phải phù hợp với cơ chế vật lý của từng defect.

Lưu ý về Hydro

Phần lớn đặc tính hiện có được đo từ Hydro.

Phải ghi rõ:

Plain Text
Hydro-derived
EXPLORATORY

Không được tự động coi là chuẩn LineVue.

III. Đánh giá B2: Andy vẽ lại cùng 30 ROI sau 48 giờ, có xem máy đề xuất

Đây là phần tôi đánh giá rất cao, nhưng cần hiểu đúng mục tiêu.

1. B2 đang đo điều gì?

Bước B:

Plain Text
Andy xem 30 ROI
Không xem đề xuất máy
↓
Tự xác định defect
Tự vẽ box
Tự gọi lớp

Sau ít nhất 48 giờ:

Bước B2:

Plain Text
Cùng 30 ROI
↓
Andy xem đề xuất máy
↓
Andy xác nhận / sửa / bổ sung

Mục đích:

Đo xem đề xuất máy có ảnh hưởng đến quyết định của Andy như thế nào và tiết kiệm bao nhiêu công.

Tôi đồng ý với mục tiêu này.

2. Nhưng B2 không phải phép đo đồng thuận độc lập

Đây là điểm cần ghi rõ.

Andy đã xem 30 ROI ở lượt B.

Sau 48 giờ, Andy có thể nhớ:

Vị trí vết.
Hình dạng vết.
Cách đã vẽ.
Lớp đã chọn.

Do đó:

Plain Text
B và B2

không phải hai người độc lập.

Đây là:

Intra-annotator repeatability + Machine assistance study.

Không được dùng B2 để tuyên bố hai người có đồng thuận.

3. Tôi đề xuất sửa cách đo B2

Mỗi ROI phải lưu ba trạng thái:

Trạng thái	Nội dung
B	Kết quả Andy vẽ mù
Machine	Kết quả máy đề xuất
B2	Kết quả Andy sau khi xem máy

Sau đó đo riêng bốn chỉ số:

A. Machine adoption rate

Andy có làm theo máy không?

Adoption=Quyeˆˊt định B2 theo maˊyCaˊc trường hợp maˊy vaˋ B khaˊc nhauAdoption=\frac{\text{Quyết định B2 theo máy}}{\text{Các trường hợp máy và B khác nhau}}Adoption=Caˊc trường hợp maˊy vaˋ B khaˊc nhauQuyeˆˊt định B2 theo maˊy​
B. Correction rate

Andy sửa những đề xuất máy sai bao nhiêu?

C. New defect rate

Máy có giúp Andy phát hiện thêm vết mà lượt B chưa vẽ không?

D. Time saving

Thời gian xử lý:

Plain Text
B: vẽ mù
B2: có máy đề xuất

Đây mới là chỉ số vận hành quan trọng.

IV. Ngưỡng neo 0,30 có hợp lý không?

Tôi đồng ý dùng 0,30 làm ngưỡng cảnh báo thăm dò, nhưng không coi là tiêu chuẩn thống kê đã được chứng minh.

Phải phân biệt:

Neo theo vị trí.
Neo theo lớp.
Neo theo hình học box.
Neo theo quyết định tách/gộp.

Ví dụ:

Plain Text
Andy B:
Scratch
 
Machine:
Scratch
 
Andy B2:
Scratch

Đây không phải bằng chứng máy gây neo vì Andy đã đồng ý từ trước.

Trường hợp có ý nghĩa:

Plain Text
Andy B:
Abrasion
 
Machine:
Scratch
 
Andy B2:
Scratch

Đây mới là trường hợp cần phân tích ảnh hưởng của máy.

Tôi đề nghị báo cáo tỷ lệ neo riêng theo lớp và theo từng loại quyết định, không dùng một tỷ lệ tổng.

V. Một vấn đề quan trọng về người xác nhận thứ hai

EXP-113 v1.0 sử dụng Andy và Claude để kiểm tra đồng thuận.

Tôi muốn nhấn mạnh:

Claude là AI, không phải người gán nhãn độc lập thứ hai.

Nếu muốn tuyên bố inter-annotator agreement giữa hai con người, cần người thứ hai thực sự, chẳng hạn Kinectrics.

Nếu chưa có, phải ghi rõ:

Andy–Andy: intra-rater.
Andy–Claude: human–AI agreement.
Andy–Kinectrics: inter-annotator agreement.

Không gộp các loại này.

VI. EXP-113 v1.1 có nên giữ chung README với quy chuẩn v1.0?
Tôi chọn: Giữ chung README, nhưng tách hai phần rõ ràng.
Phần	Nội dung
EXP-113 v1.0	Quy chuẩn vẽ box và kiểm tra đồng thuận
EXP-113 v1.1	Pixel GT Specification và B2

Lý do:

Hai phần cùng phục vụ một mục tiêu: chuẩn hóa Ground Truth.

Nhưng không được để B2 làm thay đổi kết quả PASS/FAIL của v1.0.

B2 là phép đo ảnh hưởng của máy, không phải tiêu chí nghiệm thu quy chuẩn vẽ box.

Phần Pixel GT sau này có thể được mở rộng thành EXP-139/T47 nếu cần một thử nghiệm độc lập về chất lượng mask.

VII. Đề xuất sửa trước khi duyệt
Ưu tiên	Nội dung	Quyết định
P0	Phân biệt pixel defect và pixel trong box	Bắt buộc
P0	Ghi nguồn Hydro/LineVue cho từng đặc tính	Bắt buộc
P0	B2 lưu B, Machine và B2 riêng biệt	Bắt buộc
P0	Không tính B2 vào PASS v1.0	Bắt buộc
P1	Tách adoption theo vị trí/lớp/hình học	Nên làm
P1	Báo Intra-rater riêng	Nên làm
P1	Bổ sung người thứ hai nếu Kinectrics tham gia	Nên làm
P2	Pixel GT mask quality cho từng lớp	Làm sau
VIII. Quy trình tôi đề xuất
Plain Text
EXP-113 v1.0
Quy chuẩn vẽ box
|
v
30 ROI
Andy + người thứ hai
Vẽ độc lập
|
v
Phân tích bất đồng
|
v
Annotation Specification v0.2
|
v
EXP-113 v1.1
Pixel GT Specification
|
v
B: Andy vẽ mù
|
v
Máy đề xuất pixel/box/class
|
v
B2: Andy xác nhận
|
v
Đo adoption + correction + new defects + time
|
v
Đánh giá khả năng sử dụng trong AutoLine

Gold chính thức phải được xây theo quy trình độc lập riêng ở T35, không dùng kết quả B2 thay thế.

Kết luận và khuyến nghị duyệt

Tôi đồng ý với hướng EXP-113 v1.1, nhưng đề nghị sửa các điểm P0 trước khi Andy duyệt.

Điều quan trọng nhất là:

V4 chuẩn hóa cách con người vẽ. Pixel GT Specification chuẩn hóa cách máy xác định vùng defect. B2 kiểm tra xem máy có thực sự hỗ trợ con người tốt hơn hay chỉ khiến con người làm theo dự đoán của máy.

Ba việc này phải được đo riêng.

Nếu làm đúng, AutoLine sẽ có ba nguồn bằng chứng:

Human annotation.
Pixel-based specification.
Machine-generated proposals.

Sau đó mới xây Ground Truth vận hành và Gold độc lập.

Đây là hướng tôi khuyến nghị để AutoLine tiến tới Ground Truth dựa trên bản chất vật lý của defect, thay vì tiếp tục phụ thuộc hoàn toàn vào box do con người vẽ bằng mắt.

README



Tôi đã đọc toàn bộ README mới nhất của ALN-EXP-113 v1.1 DRAFT, bao gồm §2.13 Pixel GT Specification, bước B2 và các điều chỉnh theo QĐ 351–354.

Nhận định tổng thể

Tôi đánh giá bản v1.1 đã tiến gần hơn đến kiến trúc Pixel-first của Andy. Đặc biệt, việc bổ sung Pixel GT Specification và máy đề xuất trước khi người xác nhận là bước chuyển quan trọng.

Tuy nhiên, tôi chưa khuyến nghị duyệt v1.1 ngay. Có 4 điểm cần làm rõ.

1. Phải tách hai quy trình Ground Truth

Đây là điểm quan trọng nhất.

Nhãn vận hành	Gold
Máy đề xuất trước	Người xem toàn ảnh trước
Pixel Engine đo	Người xác định vùng
GPT/DINO gợi ý lớp	Không xem dự đoán máy ở lượt đầu
Human xác nhận/sửa	Human xác nhận độc lập
Có thể dùng train	Chỉ dùng đánh giá

§2.13(b) và §2.13(e) cần thể hiện rõ hai quy trình này không được nhập làm một.

2. Pixel GT cần có quy định về ranh giới mask

Bảng §2.13(d) đã mô tả pixel thuộc từng lớp khá tốt.

Nhưng cần bổ sung:

Pixel biên mờ được xử lý thế nào?
Vùng chuyển tiếp giữa defect và nền có được tính không?
Một pixel thuộc hai defect chồng nhau được lưu thế nào?
Khi không tạo được mask hợp lệ thì chuyển sang box hay UNCERTAIN?

Đặc biệt, NO_VALID_MASK tuyệt đối không được chuyển thành NON_DEFECT.

3. B2 đo neo rất có giá trị, nhưng không phải kiểm tra đồng thuận độc lập

Thiết kế:

Plain Text
B: Andy vẽ mù
↓
Chờ ít nhất 48 giờ
↓
B2: Andy xem đề xuất máy

Tôi đồng ý.

Nhưng phải hiểu B2 đo:

Tỷ lệ quyết định thay đổi theo máy.
Tỷ lệ sửa đề xuất sai.
Vết người bổ sung.
Thời gian tiết kiệm.
Tỷ lệ UNCERTAIN.

Không dùng B2 để tuyên bố Annotation Specification đạt đồng thuận giữa hai người. README đã xử lý đúng khi không đưa B2 vào tiêu chí PASS.

4. Phải ghi rõ phạm vi nguồn đề xuất máy

B2 sử dụng:

RF-DETR p23.
Pixel region.
SAM 3.
DINOv2 + đặc tính từ EXP-137/138.

Tôi muốn mỗi nguồn có model hash, cấu hình và phạm vi dữ liệu rõ ràng.

Đặc biệt, DINOv2 Hydro và DINOv2 LineVue không được coi là cùng một profile.

Những điểm tôi đồng ý giữ nguyên
Nội dung	Đánh giá
Ba loại trạng thái CONFIRMED_DEFECT / UNCERTAIN_CANDIDATE / NON_DEFECT	✅ Đúng
Ba đối tượng tight_box / review_roi / defect_instance	✅ Đúng
Một instance có nhiều fragment	✅ Đúng
Không dùng khe 0,5 sợi làm luật vẽ	✅ Đúng
Vùng dày có DENSE_REGION riêng	✅ Đúng
Hai người không xem nhãn của nhau	✅ Đúng
Gold không dùng kết quả máy để tạo nhãn lượt đầu	✅ Rất quan trọng
B2 đo neo và thời gian	✅ Đúng
Đề xuất thứ tự thực hiện
Sửa và khóa §2.13 để phân biệt operational GT và Gold.
Bổ sung quy tắc pixel mask và ranh giới bất định.
Hoàn thiện công cụ HTML, bảo đảm chế độ mù không tải dữ liệu máy.
Chạy 30 ROI pilot.
Chạy B2 sau ít nhất 48 giờ.
Phân tích bất đồng và tạo Annotation Specification v0.2.
Xác nhận trên khoảng 100 ROI video khác.

Không train RF-DETR trong giai đoạn này.

Kết luận

Tôi đánh giá EXP-113 v1.1 là bước chuyển quan trọng từ:

Human box annotation

sang:

Pixel-based defect evidence → Technical Specification → Human verification → Ground Truth.

Tôi khuyến nghị giữ nguyên hướng v1.1, sửa bốn điểm trên rồi trình Andy duyệt.