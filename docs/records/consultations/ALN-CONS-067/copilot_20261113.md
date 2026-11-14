ALN-CONS-067 — Tư vấn quy chuẩn kỹ thuật vẽ box và phát hiện lỗi cáp điện
1. Kết luận quan trọng nhất

Andy đang đặt đúng vấn đề: AutoLine không thể tự động vẽ box nhất quán nếu chưa có quy chuẩn kỹ thuật xác định vết nào được xem là lỗi, kích thước nào được xem là một vết, và khi nào phải tách hoặc gộp box.

Tôi đề xuất xây dựng một hệ thống gồm ba thành phần:

Defect Specification: định nghĩa lỗi về bản chất vật lý và hình thái.
Annotation Specification: quy định chính xác cách con người và máy vẽ box.
Machine Specification: quy định cách model phát hiện, phân loại, đánh giá mức độ và từ chối khi không đủ bằng chứng.

Điểm quan trọng: ba loại specification này liên quan chặt chẽ nhưng không được nhập làm một.

Ví dụ:

Một vết scratch có thể được xác định là lỗi.
Nhưng chưa đủ dài để báo cáo theo ngưỡng khách hàng.
Box của vết scratch vẫn phải được vẽ theo quy chuẩn annotation.
Model có thể phát hiện vết nhưng không đủ chắc để gọi lớp.

Đây là bốn quyết định khác nhau.

2. Q1 — Quy chuẩn vẽ box có số
Kết luận: Chọn H-b + H-a, bổ sung H-c

Tôi không chọn riêng một phương án.

Quy chuẩn tốt nhất phải có:

Số đo kỹ thuật.
Ảnh mẫu.
Mục đích sử dụng của box.
2.1. Phải phân biệt ba loại box
Loại box	Mục đích	Cách vẽ
Detection box	Xác định vị trí lỗi	Bao đủ vùng lỗi
Measurement box	Đo đặc tính vật lý	Ôm vùng pixel thực sự có vết
Review box	Giúp người kiểm tra nhanh	Có thể bao cả vùng nhiều vết

Không được dùng một box duy nhất cho cả ba mục đích.

Đây là một trong những nguyên nhân khiến các EXP trước có kết quả mâu thuẫn.

Ví dụ:

RF-DETR cần detection target ổn định.
BANG_CHINH cần vùng đo không chứa quá nhiều nền.
CVAT cần box giúp người duyệt xử lý nhanh.
2.2. Quy chuẩn kích thước theo sợi

Tôi đề xuất lưu:

Wn=WdefectWstrandW_n=\frac{W_{defect}}{W_{strand}}Wn​=Wstrand​Wdefect​​ Ln=LdefectWstrandL_n=\frac{L_{defect}}{W_{strand}}Ln​=Wstrand​Ldefect​​

Trong đó:

WnW_nWn​: chiều rộng vết tính theo sợi.
LnL_nLn​: chiều dài vết tính theo sợi.

Đơn vị này tốt hơn pixel vì cáp A, B, C có kích thước sợi khác nhau.

2.3. Ngưỡng tối thiểu

Tôi không khuyến nghị lấy ngay một ngưỡng chung cho mọi lớp.

Cần có hai loại ngưỡng:

Ngưỡng nhìn thấy (visibility threshold): vết có đủ bằng chứng hình ảnh để người gán xác nhận không?

Ngưỡng báo cáo (reporting threshold): vết đã được xác nhận nhưng có đủ mức độ để đưa vào báo cáo khách hàng không?

Ví dụ:

Trạng thái	Xử lý
Không nhìn thấy rõ	Không vẽ
Nhìn thấy nhưng chưa đủ chắc	Bất định
Nhìn thấy rõ	Vẽ box
Vết rõ nhưng dưới ngưỡng báo cáo	Giữ nhãn, gắn mức nhẹ

Không nên đồng nhất:

Plain Text
Không phải lỗi

với:

Plain Text
Lỗi nhẹ dưới ngưỡng báo cáo.

Đây là khác biệt quan trọng đối với việc huấn luyện model.

2.4. Khe giữa hai vết

QĐ 164 quy định 0,5 sợi cho luật gộp máy.

Tôi đề xuất chưa tự động biến con số này thành luật vẽ của người.

Cần khảo sát hai nhóm:

Hai đoạn thuộc cùng một vết.
Hai vết độc lập.

Đo khe theo trục vết, không theo trục ảnh.

Đầu ra cần có hai phân bố:

Plain Text
Same defect gap distribution
 
Different defect gap distribution

Sau đó mới xác định ngưỡng tách/gộp.

Đề xuất: giữ 0,5 sợi làm mức khởi đầu để kiểm chứng, chưa tuyên bố đó là chuẩn vật lý phổ quát.

3. Q2 — Có nên dùng 0,5 sợi cho cả người và máy?
Kết luận: Không nên mặc định hai quy trình phải giống nhau

Người và máy có mục đích khác nhau.

Người vẽ

Cần:

Box dễ hiểu.
Ít box trùng.
Không bỏ sót vùng lỗi.
Nhất quán giữa các annotator.
Máy gộp

Cần:

Không nối nhầm hai vết.
Không làm mất defect nhỏ.
Không tạo box quá lớn.
Không làm tăng công người.

Tôi đề xuất:

Plain Text
Human annotation rule

và:

Plain Text
Machine merge rule

được lưu thành hai phần riêng trong Specification.

Chúng có thể dùng cùng một đơn vị sợi nhưng không bắt buộc dùng cùng thuật toán.

Đặc biệt, EXP-109 đã cho thấy QĐ 164 có thể bỏ box hơn là thực sự nối các mảnh scratch. Vì vậy không nên tiếp tục coi 0,5 sợi là lời giải hoàn chỉnh.

4. Q3 — RF-DETR có giới hạn gì ở vùng scratch dày đặc?
Kết luận: Không nên vội đổi model. Phải đo mật độ và giới hạn truy vấn trước.

RF-DETR thuộc nhóm DETR, dự đoán một số lượng object thông qua các query. Khi một tile chứa rất nhiều defect nhỏ và sát nhau, các yếu tố sau có thể làm giảm hiệu quả:

Số query hữu hạn.
Các vết có đặc trưng gần giống nhau.
Nhiều vết nằm gần cùng một vùng.
Độ phân giải không đủ để tách từng vết.
NMS và các bước hậu xử lý có thể loại các box gần nhau.

Tuy nhiên, không được kết luận rằng giới hạn query chính là nguyên nhân nếu chưa đo.

Tôi đề xuất thử theo thứ tự
Phương án	Mục tiêu	Ưu tiên
A. Tile nhỏ hơn	Tăng độ phân giải cục bộ	P0
B. Tăng overlap	Giảm mất vết tại biên tile	P0
C. Tăng độ phân giải đầu vào	Giữ tín hiệu scratch mảnh	P1
D. RF khoanh vùng + pixel tách vết	Xử lý vùng dày đặc	P1
E. Tăng số query	Kiểm tra giới hạn proposal	P2
Bộ dữ liệu thử nghiệm

Tôi đề xuất:

30–40 vùng dày đặc.
Ít nhất 5 video.
Có vùng thưa, vừa và dày.
Có scratch đơn, scratch song song và scratch trộn abrasion/deposit.

Đây là cỡ mẫu thăm dò, không phải cỡ mẫu nghiệm thu cuối.

Chỉ số phải đo
Region Recall.
Instance Recall.
Precision.
Số defect bị nhập nhầm.
Số defect bị chia vụn.
Thao tác người/vùng.

Quan trọng nhất: phải báo riêng Region Recall và Instance Recall.

Không được dùng một chỉ số để đại diện cho cả hai.

5. Q4 — Dùng lại 4.798 ảnh Hydro thế nào?
Kết luận: Dùng Hydro cho ba mục đích, nhưng không dùng box Hydro làm chuẩn hình học tuyệt đối cho LineVue.
Thành phần Hydro	Nên sử dụng
Hình ảnh	Học đặc trưng vật lý
Class labels	Học ontology
Expert boxes	Huấn luyện detector, với giới hạn đã biết
Expert masks	Học segmentation cho các lớp phù hợp
Severity	Học mức độ
Video/cable metadata	Kiểm tra domain shift
Có nên vẽ lại box Hydro không?

Không nên vẽ lại toàn bộ 4.798 ảnh ngay.

Tôi đề xuất:

Giữ box chuyên gia gốc.
Chọn mẫu đại diện theo lớp và cáp.
Andy hoặc chuyên gia vẽ lại một tập con theo protocol mới.
So sánh box chuyên gia với box theo protocol mới.
Định lượng mức khác biệt.

Mục tiêu không phải thay thế toàn bộ nhãn Hydro, mà xác định phần nào của nhãn Hydro đáng tin cho từng nhiệm vụ.

Ví dụ:

Lớp: có thể đáng tin.
Vị trí: có thể đáng tin.
Hình học box: cần kiểm tra.
Mask: dùng khi có mask chuyên gia.
6. Q5 — Phân biệt crushed, abrasion, gouge/nick

Đây là vấn đề ontology rất quan trọng.

Tôi đề xuất trước mắt không ép ba loại vào một ngưỡng duy nhất.

Loại	Bản chất vật lý	Đặc tính cần kiểm tra
Scratch	Cào xước bề mặt	Vệt dài, hẹp, có hướng
Abrasion	Mài mòn bề mặt	Mảng mòn, phá vân, thay đổi texture
Gouge/Nick	Khía, khoét, mất vật liệu cục bộ	Hốc, rãnh, cạnh sắc
Crushed	Ép, dập, biến dạng sợi	Lõm, bẹt, biến dạng hình học
Điểm quan trọng

Andy đã mô tả hợp lý:

Plain Text
Scratch
↓
Gouge / Nick
↓
Crushed

theo mức độ hư hại cơ học.

Nhưng đây không phải lúc nào cũng là một thang severity tuyến tính.

Một gouge ngắn có thể nguy hiểm hơn một scratch dài.

Vì vậy cần lưu hai trường riêng:

Plain Text
Defect type
Severity

Không dùng tên lớp thay cho mức độ nghiêm trọng.

Đặc tính cần bổ sung
Edge sharpness.
Local concavity.
Material loss evidence.
Strand deformation.
Surface texture disruption.
Length/width ratio.

Giới hạn quan trọng: ảnh RGB 2D không đo được độ sâu vật lý tuyệt đối. Chỉ có thể dùng shadow, shading, highlight và hình thái để suy luận độ lõm. Nếu cần độ sâu thật phải có stereo, photometric stereo, profilometry hoặc phương pháp đo 3D.

7. Q6 — Có nên dùng VLM chạy trên máy?
Kết luận: Có, nhưng chỉ làm bộ mô tả và gợi ý, không làm trọng tài cuối.

Với RTX 2060 6 GB, tôi đề xuất thử một VLM nhỏ chạy local.

Luồng:

Plain Text
RF box
↓
Crop + context
↓
VLM
↓
Mô tả hình thái
↓
Specification
↓
DINO / Rule Engine
↓
KEEP / REVIEW / UNKNOWN

Ví dụ VLM trả:

JSON
{
"appearance": "dark rounded spot",
"shape": "compact",
"orientation": "no dominant direction",
"possible_causes": [
"dirt",
"deposit",
"shadow"
]
}

Sau đó hệ thống tra chuẩn.

Không cho VLM tự quyết định class cuối nếu các dấu hiệu mâu thuẫn.

Thử nghiệm

Tôi đề xuất 100–150 crop:

Scratch.
Deposit.
Abrasion.
Black spots.
Dirt/mold.
Shadow.
Texture.
Unknown.

So sánh:

Pixel features.
VLM description.
Pixel + VLM.

Đo:

Accuracy mô tả thuộc tính.
Class precision.
Unknown rate.
Thời gian xử lý.
VRAM.
Thao tác người giảm được bao nhiêu.
Người chấm thứ hai

Tôi rất khuyến nghị có người từ Kinectrics tham gia.

Ít nhất 30–50 vùng khó, đặc biệt:

Crushed vs gouge.
Abrasion vs glare.
Deposit vs dirt.
Welded vs discoloration.

Không nhất thiết phải có người thứ hai chấm toàn bộ dữ liệu, nhưng cần có một tập đồng thuận độc lập.

8. Tôi đề xuất Specification cuối cùng có cấu trúc thế nào?

Tôi muốn Andy hình dung bảng đặc tính không chỉ là Excel chứa các ngưỡng.

Nó phải trở thành một Defect Specification Database.

Mỗi lớp có cấu trúc:

Trường	Nội dung
Class ID	Mã lớp chuẩn
Physical mechanism	Cơ chế hư hại
Positive definition	Điều kiện được xem là lỗi
Negative definition	Điều kiện không phải lỗi
Appearance	Hình thái hình ảnh
Geometry	Dài, rộng, diện tích, thuôn
Intensity	Sáng/tối tương đối
Texture	Nhám, cạnh, coherence
Strand relationship	Quan hệ với sợi
Severity	Nhẹ/rõ/nặng
Threshold	Ngưỡng theo cáp
Confidence	Độ tin cậy của ngưỡng
Reference images	Ảnh dương/âm
Review policy	KEEP/REVIEW/REJECT
Version	Phiên bản đặc tả

Điều đặc biệt quan trọng: mỗi ngưỡng phải có nguồn chứng cứ, số mẫu, video, cáp và phiên bản thước.

9. Thứ tự ưu tiên tôi khuyến nghị

Tôi không khuyến nghị khảo sát tất cả lớp cùng lúc.

Ưu tiên	Công việc	Mục đích
P0	Quy chuẩn vẽ box v0.1	Tạo ground truth nhất quán
P0	Scratch LineVue	Hoàn thiện lớp có nhiều dữ liệu và tác động lớn
P0	Deposit / Dirt / Mold	Giải quyết nguồn precision thấp
P1	Crushed / Abrasion / Gouge	Giải quyết ranh giới lớp
P1	Dense-region protocol	Giảm công xử lý vùng dày đặc
P2	Các lớp Hydro còn lại	Mở rộng ontology
P2	VLM local	Gợi ý thuộc tính và tên gọi
10. Ba quyết định tôi muốn Andy đặc biệt chú ý

Thứ nhất: Không lấy Hydro làm chuẩn hình học tuyệt đối. Hydro là nguồn chuyên gia rất có giá trị về ontology, nhưng box vẫn được vẽ theo mắt.

Thứ hai: Không biến tất cả đặc tính thành ngưỡng cứng. Có những lớp cần luật, có lớp cần model, có lớp cần con người quyết định.

Thứ ba: Không dùng một box cho mọi mục đích. Box đo đặc tính, box detector và box review có thể cần các quy ước khác nhau.

Kết luận chiến lược

Tôi chọn hướng B+, nhưng có một điều chỉnh quan trọng:

Xây một chuẩn vật lý chung cho lỗi cáp điện, nhưng xây profile hình ảnh và ngưỡng riêng theo từng loại cáp, nguồn ảnh và điều kiện kiểm tra.

Sau đó:

Plain Text
Human + Expert
↓
Defect Specification
↓
Annotation Standard
↓
Ground Truth
↓
Feature Extraction
↓
RF-DETR + Verifier
↓
Class / Severity / Mask
↓
Human Review
↓
Verified Data
↓
Retrain

Đây là con đường hợp lý nhất để AutoLine tiến từ một hệ thống phát hiện box thành hệ thống kiểm tra và gán nhãn lỗi cáp có tiêu chuẩn kỹ thuật, có khả năng mở rộng sang khách hàng mới.