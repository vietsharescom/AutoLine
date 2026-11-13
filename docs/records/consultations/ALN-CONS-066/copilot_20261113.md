ALN-CONS-066: Tư vấn chiến lược đặc tính kỹ thuật chung cho Hydro và LineVue
Kết luận điều hành

Andy đang đặt ra một câu hỏi kiến trúc rất quan trọng: Có nên xây một tiêu chuẩn kỹ thuật chung cho tất cả cáp điện, hay phải xây tiêu chuẩn riêng cho từng loại cáp?

Tôi không chọn A, C, D hoặc E nguyên trạng.

Tôi chọn B, nhưng nâng cấp thành kiến trúc 3 tầng:

Tầng vật lý chung (Universal Defect Ontology): định nghĩa bản chất của từng loại hư hại, dùng chung cho mọi cáp điện.
Tầng đặc tính theo cáp (Cable-specific Specification): ngưỡng, hình thái, độ sáng, texture, kích thước và hiệu chỉnh theo từng loại cáp, camera, điều kiện kiểm tra.
Tầng quyết định của máy (Machine Decision Engine): đo đặc tính trên ảnh, kết hợp detector, DINOv2, luật kỹ thuật và cơ chế từ chối khi không đủ bằng chứng.

Đây là kiến trúc tôi tin có khả năng phục vụ cả Hydro, LineVue và khách hàng cáp điện mới.

Không nên có 7 model riêng cho 7 lớp. Cũng không nên ép tất cả nguồn dữ liệu dùng một bộ ngưỡng pixel chung.

Một tiêu chuẩn chung về bản chất vật lý, nhưng ngưỡng đo được phép khác nhau theo cáp.

PHẦN I. Trả lời từng câu hỏi Q1–Q12
Q1. Chọn A, B, C, D hay E?
Kết luận: B+, kết hợp một phần D và E

Kiến trúc:

Plain Text
UNIVERSAL DEFECT ONTOLOGY
|
Định nghĩa bản chất 7+ loại lỗi
|
COMMON FEATURES
|
+----------------+----------------+
| |
HYDRO PROFILE LINEVUE PROFILE
| |
Ngưỡng Hydro Ngưỡng LineVue
Hình thái Hydro Hình thái LineVue
Texture Hydro Texture LineVue
| |
+----------------+----------------+
|
FEATURE ENGINE
|
DECISION ENGINE
|
RF-DETR + VERIFIER
|
DINOv2-kNN / Rules
|
KEEP / REVIEW / REJECT
Vì sao không chọn A?

A là tách hoàn toàn:

Plain Text
Hydro model
LineVue model
Customer C model
Customer D model

Ưu điểm là dễ tối ưu riêng từng nguồn.

Nhược điểm:

Khách mới phải xây lại nhiều thành phần.
Không tận dụng được kiến thức chung về hư hại vật liệu.
Tăng chi phí duy trì.
Các model dễ phát triển thành những hệ thống không thống nhất.

Tôi chỉ dùng model riêng nếu hình thái cáp hoặc hệ thống camera khác biệt quá lớn, khiến model chung không tổng quát hóa được.

Vì sao không chọn C?

EXP-095 đã cho thấy:

Plain Text
0/8 lớp giữ được ngưỡng chung giữa Hydro và LineVue.

Do đó không thể lấy ngưỡng pixel của Hydro áp trực tiếp cho LineVue.

Vì sao không chọn D hoặc E làm kiến trúc cuối?

D và E là chiến lược thứ tự triển khai, không phải kiến trúc dữ liệu lâu dài.

D: LineVue trước, Hydro sau.
E: Hydro trước, LineVue sau.

Tôi không chọn một trong hai làm nguyên tắc tuyệt đối.

Tôi chọn B+:

Dùng Hydro làm nguồn kiến thức chuyên gia.
Dùng LineVue làm nguồn phát triển và kiểm chứng theo khách hàng.
Không cho Hydro áp đặt ngưỡng LineVue.
Không cho LineVue làm thay đổi định nghĩa vật lý của Hydro nếu chưa có quyết định chuyên gia.

Độ tin cậy: Cao về kiến trúc; vừa về khả năng chuyển giao giữa hai nguồn.

Q2. Tiêu chí nào để quyết định đặc tính chung hay riêng?

Đây là phần phải làm rất cẩn thận.

Không được nhìn hai giá trị trung bình gần nhau rồi kết luận chúng dùng chung được.

Tôi đề xuất bốn điều kiện.

Điều kiện 1: Cùng chiều đặc tính

Ví dụ:

Đặc tính	Hydro	LineVue
Scratch dài hơn theo trục vết	Có	Có
Scratch có cấu trúc định hướng	Có	Có
Scratch làm biến dạng sợi	Thường không	Thường không

Nếu cùng chiều, đó là ứng viên đặc tính chung.

Điều kiện 2: Khả năng phân biệt vẫn giữ được khi đổi cáp

Đo:

AUC.
Balanced accuracy.
Precision.
Recall.
Confusion matrix.

Thực hiện:

Plain Text
Train / calibrate Hydro
↓
Test LineVue
 
Train / calibrate LineVue
↓
Test Hydro

Không trộn dữ liệu trước khi kiểm tra khả năng chuyển nguồn.

Điều kiện 3: Độ ổn định theo từng loại cáp

Ví dụ:

Plain Text
Cable A: 69 px / strand
Cable B: 56 px / strand
Cable C: 44 px / strand

Nếu một scratch dài 100 px:

Trên A: 1,45 sợi.
Trên B: 1,79 sợi.
Trên C: 2,27 sợi.

Đặc tính vật lý tương đối vẫn giống nhau, nhưng pixel tuyệt đối khác nhau.

Vì vậy phải chuẩn hóa theo bề rộng sợi.

Điều kiện 4: Quy tắc quyết định

Tôi đề xuất tiêu chí ban đầu:

Điều kiện	Quyết định
Cùng chiều, hiệu ứng ổn định, AUC chéo nguồn ≥ 0,75	Ứng viên chung
Cùng chiều nhưng AUC chéo nguồn thấp	Đặc tính chung, ngưỡng riêng
Ngược chiều giữa nguồn	Đặc tính riêng nguồn
Không đủ mẫu	Chưa kết luận

Các mức AUC trên là ngưỡng đề xuất, chưa phải kết quả đã đo.

Độ tin cậy: Cao về phương pháp.

Q3. Chuẩn hóa sáng, tối, màu giữa các loại cáp

Tôi không chọn một phương pháp duy nhất.

Tôi đề xuất kết hợp ba mức.

Mức 1: Chuẩn hóa theo bề rộng sợi

Đây là chuẩn cơ bản.

Plain Text
Length / strand width
Width / strand width
Area / strand width²
Gap / strand width

Không dùng pixel tuyệt đối làm chuẩn chung.

Mức 2: Chuẩn hóa theo nền cục bộ

Với mỗi vùng nghi ngờ:

Plain Text
Crop defect
+
6 vùng nền xung quanh

Đo:

Median nền.
MAD nền.
Local contrast.
L* tương đối.
Texture tương đối.

Ví dụ:

z=x−medianbackground1.4826×MADz=\frac{x-\text{median}_{background}}{1.4826\times MAD}z=1.4826×MADx−medianbackground​​

Hệ số 1,4826 giúp MAD tương ứng với độ lệch chuẩn trong trường hợp phân phối chuẩn.

Nhưng phải loại vùng nền bị bóng, phụ kiện hoặc defect khác.

Mức 3: Hiệu chỉnh theo cáp

Sau hai mức trên vẫn còn khác biệt, lưu:

Plain Text
Cable profile
Camera profile
Lighting profile

Không ép một ngưỡng chung.

Kiến trúc:
Plain Text
Image
↓
Cable recognition
↓
Strand width estimation
↓
Local background normalization
↓
Cable-specific calibration
↓
Feature extraction

Độ tin cậy: Cao.

Q4. Danh mục đặc tính kỹ thuật tối thiểu cho từng lớp

Đây là phần tôi muốn AutoLine đầu tư nhiều nhất.

Tôi đề xuất xây Specification v1 với các trường thống nhất:

Hình thái.
Kích thước tương đối.
Độ sáng / tối.
Texture.
Hướng.
Biến dạng hình học.
Quan hệ giữa các sợi.
Mức độ nghiêm trọng.
Thuộc tính loại trừ.

Dưới đây là bảng đề xuất.

4.1 Bảng đặc tính 7 lớp Hydro và LineVue
Lớp	Bản chất vật lý	Đặc tính chính cần đo	Đặc tính xác nhận	Tình trạng hiện tại
Long scratch	Cào/xước bề mặt	Dài, rộng, độ thuôn, hướng lệch sợi	Coherence, cạnh, nhám, số mảnh	Hydro khá đầy đủ; LineVue thiếu mask
Deposit	Vật chất bám trên bề mặt	Diện tích, texture, sáng/tối	Màu, cạnh, độ đồng nhất	Hydro có dữ liệu; LineVue cần khảo sát lại
Crushed	Sợi bị ép/dập	Biến dạng tiết diện, lõm, bẹt	Lệch viền sợi, độ rộng, vùng mất đối xứng	Thiếu đặc tính nhóm 5
Welded	Các sợi bị nóng chảy/dính	Vùng hợp nhất, hình thái kim loại	Độ liên tục, ranh giới nóng chảy	Cần thêm mẫu LineVue
Spaced strand	Khoảng cách giữa hai sợi tăng bất thường	Khe hở, độ rộng khe, chiều dài khe	Lộ lớp dưới, lệch vị trí sợi	Hydro có; cần luật theo cáp
Bent strand	Sợi cong/lệch khỏi đường bình thường	Góc lệch, độ cong, độ dịch chuyển	Tính liên tục của sợi	Cần định nghĩa phân biệt với spaced
Broken strand	Sợi bị đứt	Đứt liên tục, đầu sợi, khoảng hở	Sợi thò ra, số đầu đứt	Cần mẫu đủ lớn

Các đặc tính trên là đề xuất Specification, không phải tất cả đã có ngưỡng xác nhận.

4.2 Ba loại lỗi LineVue cần bổ sung
Abrasion

Andy đã nêu một điểm rất quan trọng:

Gouge/nick sâu hơn scratch nhưng nhẹ hơn crushed.

Tôi đồng ý phải đưa nhóm này vào chuẩn khảo sát.

Abrasion có thể gồm:

Mòn bề mặt.
Mảng sáng do mất lớp bề mặt.
Vùng ma sát.
Mòn không tạo đường xước sắc.

Đặc tính cần đo:

Plain Text
Area / strand²
Length / strand
Width / strand
L* p10 / p90
Edge sharpness
Texture variance
Coherence

Không được mặc định abrasion = long scratch.

Black spot / Mold

Cần phân biệt:

Bụi bám.
Mốc đen.
Deposit thật.
Chấm tối trong khe sợi.
Vết tối do bóng.

Đặc tính:

Plain Text
Area
Length
Circularity
Coherence
Local contrast
Edge sharpness
Position relative to strand

EXP-047 đã cho thấy độ tối đơn thuần không đủ.

Discoloration / Oxidation

Tôi đồng ý với hướng hiện tại:

Plain Text
Discoloration
=
Surface condition

không tự động là defect.

Nên có trạng thái riêng để ghi nhận tình trạng bề mặt, không ép thành lớp lỗi.

Q5. Đặt ngưỡng thế nào khi nhãn người cũng chưa hoàn hảo?

Tôi phản đối việc lấy toàn bộ box người vẽ làm chuẩn pixel tuyệt đối.

Phải tách hai việc:

Con người xác nhận bản chất vật lý và vị trí. Máy đo đặc tính định lượng.

Quy trình:

Plain Text
Ảnh
↓
Người xác nhận vùng nghi ngờ
↓
Người chọn:
Defect / Non-defect / Uncertain
↓
Máy đo đặc tính pixel
↓
Thống kê phân bố
↓
Đặt ngưỡng
↓
Kiểm tra trên video chưa dùng

Với mỗi lớp, cần:

Positive examples.
Negative examples.
Hard negatives.
Uncertain examples.

Không được bỏ uncertain.

Đặc biệt, nên đo độ nhất quán của Andy qua hai lần gán mù cách nhau ít nhất 48 giờ. Nếu cùng một người thay đổi nhãn nhiều, chưa thể khóa ngưỡng.

Độ tin cậy: Cao.

Q6. Gộp lớp giữa Hydro và LineVue thế nào?

Tôi đề xuất một ontology phân cấp.

Plain Text
Cable Surface Condition
│
├── Defect
│ ├── Material Removal
│ │ ├── Scratch
│ │ ├── Abrasion
│ │ └── Gouge / Nick
│ │
│ ├── Deformation
│ │ ├── Crushed
│ │ ├── Bent
│ │ └── Broken
│ │
│ ├── Strand Separation
│ │ └── Spaced Strand
│ │
│ ├── Fusion
│ │ └── Welded Strand
│ │
│ └── Surface Deposit
│ └── Deposit
│
└── Non-defect / Surface condition
├── Dirt
├── Mold-like spot
├── Shadow
├── Glare
└── Discoloration

Lưu ý: đây là ontology đề xuất, không phải quyết định thay đổi 7 lớp Hydro đã duyệt.

Các lớp LineVue như abrasion, gouge/nick nên có subtype hoặc trạng thái ứng viên trước khi quyết định mở rộng class chính.

Q7. Vùng scratch dày đặc, nhiều loại lỗi

Tôi không khuyến nghị ép toàn bộ thành một box.

Nên có hai cấp:

Cấp 1: Damage region

Khoanh vùng tổng thể.

Cấp 2: Defect instances

Các vết nhìn rõ bên trong vùng.

Ví dụ:

Plain Text
Region 01
├── Long scratch
├── Abrasion
└── Deposit

Nếu không thể tách đáng tin cậy:

Plain Text
region_mixed

và gắn cờ người duyệt.

Đối với Stage 2, không dùng một nhãn lớp duy nhất cho vùng có nhiều loại lỗi.

Q8. Thiết kế hệ thống tra cứu

Tôi đề xuất:

Plain Text
RF-DETR
↓
Candidate box
↓
Feature extraction
↓
Identify cable type
↓
Universal specification
↓
Cable-specific specification
↓
DINOv2-kNN
↓
Decision engine

Đầu ra chỉ có ba trạng thái:

Trạng thái	Ý nghĩa
KEEP	Có bằng chứng defect đủ mạnh
REVIEW	Có dấu hiệu nhưng chưa đủ chắc
REJECT	Có bằng chứng rõ là nền/không lỗi

Không dùng một ngưỡng duy nhất cho tất cả lớp.

Khi các đặc tính mâu thuẫn:

Plain Text
Rule conflict
→ REVIEW

Khi ảnh khác xa kho mẫu:

Plain Text
Out-of-distribution
→ REVIEW

Đây là nguyên tắc rất quan trọng cho khách mới.

Q9. Khách mới cần bao nhiêu mẫu?

Tôi không hứa rằng 1–3 ảnh đủ để tạo chuẩn mới.

Cần phân biệt:

Nhận dạng loại cáp.
Hiệu chỉnh nền sáng/tối.
Hiệu chỉnh ngưỡng defect.
Học classifier.

Đề xuất thử nghiệm:

Mục tiêu	Mẫu ban đầu
Nhận dạng cáp	3–5 ảnh sạch
Ước lượng nền	5–10 ảnh
Hiệu chỉnh đặc tính	5 positive + 5 negative mỗi lớp
Kiểm chứng	Video độc lập

Đây là mức thử nghiệm đề xuất, không phải ngưỡng bảo đảm.

Q11. Tích hợp đặc tính vào RF-DETR và train lại

Đây là câu hỏi quan trọng nhất của Andy.

Tôi không khuyên nhúng toàn bộ BANG_CHINH vào RF-DETR ngay.

Tôi đề xuất ba giai đoạn:

Giai đoạn 1: Giữ RF nguyên, đặc tính chạy sau detector
Plain Text
RF-DETR
↓
Box
↓
Feature extraction
↓
Specification + DINO
↓
Decision

Mục tiêu: chứng minh đặc tính có giá trị.

Giai đoạn 2: Chuẩn hóa nhãn train

Sau khi Specification FINAL:

Sửa nhãn lớp.
Sửa box theo protocol.
Bổ sung hard negatives.
Gắn thuộc tính và mức độ.
Giữ gold riêng, không train.
Giai đoạn 3: Multi-task learning

Khi có đủ dữ liệu mới thử:

Plain Text
RF-DETR backbone
├── Defect detection head
├── Class head
├── Severity head
└── Attribute head

Tôi ưu tiên (a) trước, (d) song song, (b) sau. Chưa khuyến nghị (c) đưa đặc tính thủ công thành kênh ảnh ngay.

Không train và chấm trên cùng vết. Phải chia theo video/vết để tránh vòng lặp tự xác nhận.

Q12. Chọn D hay E?

Tôi chọn D trước, E song song ở mức nghiên cứu, nhưng chưa gộp vào model LineVue.

Lý do:

LineVue là khách hàng thực tế cần giải quyết.
Hydro có ontology và dữ liệu chuyên gia tốt.
Hydro đã chứng minh giá trị khởi tạo RF-DETR, nhưng không chuyển trực tiếp.
EXP-095 chứng minh ngưỡng đặc tính không chuyển nguồn.

Vì vậy:

Plain Text
LineVue
→ xây chuẩn vận hành thực tế
 
Hydro
→ giữ làm nguồn kiến thức chuyên gia
 
Sau khi LineVue ổn định
→ thử thêm Hydro vào training

Không bỏ Hydro, nhưng không để Hydro quyết định ngưỡng LineVue.

Tiêu chí ổn định nên dựa trên nhiều video độc lập, độ ổn định P/R, tỷ lệ sửa nhãn và thời gian người.

Q10. Kế hoạch ưu tiên 2–3 tuần

Tôi đề xuất:

Ưu tiên	Việc	Kết quả cần đạt
P0	Hoàn thiện Specification chung và riêng LineVue	Có định nghĩa, trạng thái, nguồn và mức tin cậy
P0	Hoàn thành khảo sát scratch / deposit LineVue	Có dữ liệu đo từng vết
P0	ALN-282 review box RF	Có kho dương, âm, bất định
P1	Verifier DINOv2-kNN	Đo khả năng lọc rác
P1	Structure Tensor / Gabor	Đo khả năng tách scratch với texture
P1	Dense-region experiment	Đo công người theo vùng
P2	RF multi-task	Chỉ mở khi Specification và GT đủ ổn
Ba điểm tôi phản biện mạnh

1. Không nên tuyên bố có một ngưỡng chung cho mọi cáp.

EXP-095 đã bác bỏ điều này.

2. Không được lấy box làm vùng đo chính cho scratch.

EXP-098 cho thấy đặc tính trên box có thể mất tín hiệu so với vùng mask.

3. Không nên tích hợp ngay toàn bộ đặc tính vào RF-DETR.

Trước tiên phải chứng minh đặc tính cải thiện kết quả sau detector. Nếu không, việc thêm feature vào model chỉ tăng độ phức tạp.

Quyết định chiến lược cuối cùng

Tôi đề xuất Andy duyệt kiến trúc:

Plain Text
UNIVERSAL DEFECT ONTOLOGY
|
COMMON PHYSICAL SPECIFICATION
|
CABLE-SPECIFIC SPECIFICATION
|
↓
Image → Cable identification
↓
RF-DETR
↓
Box proposal
↓
Feature extraction
↓
Specification + DINOv2-kNN
↓
KEEP / REVIEW / REJECT
↓
Human review
↓
Verified training data
↓
RF-DETR improvement

Đây là kiến trúc phù hợp nhất với mục tiêu lâu dài của Andy: khách mới chỉ cần cung cấp một số ít ảnh mẫu, AutoLine có thể nhận dạng loại cáp, đo đặc tính, tra Specification và đưa ra nhãn đề xuất mà không phải xây lại toàn bộ hệ thống.

Điều quan trọng nhất: xây một chuẩn chung về bản chất vật lý, nhưng cho phép ngưỡng và đặc tính quan sát được khác nhau theo từng loại cáp.