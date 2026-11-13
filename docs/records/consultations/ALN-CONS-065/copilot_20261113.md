Nhận định trước

Sau khi đọc toàn bộ tài liệu, tôi nghĩ có một điểm mà nhóm AutoLine đang đánh giá hơi thấp:

Bảng đặc tính (REF-018) không phải là công cụ tăng Recall trước.

Nó là công cụ tăng Precision, chuẩn hóa Ontology, và giảm công người.

Hiện các số liệu của dự án đã cho thấy:

Plain Text
RF thô:
96–98% vết đã được chạm
 
Pipeline cuối:
Recall chỉ còn ~0.38–0.42

Tức là bài toán chính không còn là:

Plain Text
Máy không thấy defect

mà là:

Plain Text
Máy thấy rồi
↓
Không biết defect nào cần giữ
↓
Không biết defect nào là bụi/mốc
↓
Không biết gom thế nào
↓
Không biết gọi tên thế nào

Đây chính là bài toán Specification.

Đánh giá chiến lược tổng thể

Tôi chia AutoLine thành 2 bài toán độc lập:

Bài toán A: Detect

Câu hỏi:

Plain Text
Có defect hay không?

Các KPI:

Plain Text
Recall
R tâm
FN
Bài toán B: Define + Classify

Câu hỏi:

Plain Text
Defect đó là gì?

Các KPI:

Plain Text
Precision
Delete rate
Class precision
Human effort
 

Hiện AutoLine đang dành rất nhiều công cho B nhưng lại mong B giúp A.

Điều đó không xảy ra.

Q1. Vai trò thật của BANG_CHINH
Chọn
V1
V2
V4

Không chọn V3 ở giai đoạn hiện tại.

V1 (gọi lớp)

✅ Có giá trị.

Ví dụ:

Plain Text
RF-DETR
↓
box
 
DINO/RAG đặc tả
↓
scratch
deposit
crushed
V2 (lọc box rác)

✅ ROI cao nhất.

Theo audit:

Plain Text
bụi/mốc
≈ 43%

của rác thật.

Đây là nơi bảng đặc tính có khả năng giúp nhất.

V4 (chuẩn hóa definition)

✅ Cực kỳ quan trọng.

EXP-047 chính là đang làm việc này.

V3 (khách mới)

❌ Chưa nên hứa.

EXP-095:

Plain Text
0/8 lớp
không chuyển nguồn
 

đã bác bỏ giả thuyết này.

Q2. Scratch mảnh nhỏ
Chọn
Pixel lệch nền
Ridge / Frangi
Gabor theo hướng
Không chọn

SAM3

Mask2Former

cho scratch.

EXP-099 và EXP-100 đã bác bỏ.

Pipeline tôi khuyến nghị
Plain Text
Cable region
 
↓
 
Background normalization
 
↓
 
Frangi vessel filter
 
↓
 
Orientation filter
 
↓
 
Skeleton
 
↓
 
Merge fragments
Mục tiêu

Không phải:

Plain Text
Mask đẹp

Mà:

Plain Text
trục vết
góc
chiều dài
Q3. Precision thấp
Tôi không đồng ý với cách nhìn hiện nay

Bảng đang coi:

Plain Text
29% nền bị gán lỗi

là vấn đề của classifier.

Tôi nghĩ:

Plain Text
43% bụi/mốc

mới là vấn đề số 1.

Thứ tự xử lý
1

Hard negatives.

2

Verifier.

3

Bảng đặc tính.

Không nên

Đem bảng đặc tính ra trước detector.

Nó nên đứng:

Plain Text
RF
↓
Verifier
↓
Bảng đặc tính
Q4. Vùng dày đặc
Chọn
Box vùng
danh sách lớp

(P5)

Không ép:

Plain Text
1 lớp duy nhất.
Lý do

Detector hiện:

Plain Text
1 class

không có cách thực tế để tách từng loại trong cùng vùng.

KPI

Tôi đo:

Plain Text
Recall vùng
 
Recall vết
 
Human operations

riêng.

Q5. Ngưỡng "là lỗi"
Chọn
Logistic model

Không dùng:

Plain Text
Length > X
AND
Contrast > Y

làm luật cuối.

Feature tối thiểu
Plain Text
Length/strand
 
Area/strand²
 
Contrast
 
Edge Sharpness
 
Texture Variance
Cỡ mẫu
Black spots

20/20

là khởi động được.

Abrasion

20/20

cũng được.

Tiny scratch

Hiện:

Plain Text
0 positive

nên:

Plain Text
INCONCLUSIVE

là hoàn toàn đúng.

Q6. Chuyển nguồn
Kết luận mạnh

z-score không cứu được.

EXP-095 đã chứng minh.

Tôi chọn

Few-shot calibration.

Ví dụ:

Plain Text
1 image
3 images
5 images
KPI
Plain Text
Δ Precision
 
Δ Recall

sau hiệu chỉnh.

Dự đoán
Plain Text
k = 5

sẽ là điểm cân bằng tốt nhất.

Q7. Mục tiêu chỉ số
Tôi không thích
Plain Text
P >= 0.50
R >= 0.60

làm KPI chính.

Hiện AutoLine là:

Plain Text
Human-in-the-loop

không phải:

Plain Text
Fully automatic.
KPI mới
KPI 1
Plain Text
Active time / image
KPI 2
Plain Text
Delete actions / image
KPI 3
Plain Text
Missing defects
Mục tiêu thực tế
Plain Text
Delete:
 
1.44
↓
0.70

quan trọng hơn:

Plain Text
Precision:
 
0.27
↓
0.35
Q8. Scratch ↔ Crushed ↔ Broken
Thiếu hẳn nhóm 5

Tôi đồng ý.

Cần thêm
Plain Text
Edge concavity
 
Strand continuity
 
Strand separation
 
Boundary deformation

Box-level statistics sẽ không đủ.

Q9. Lớp ít mẫu
Không cố lượng hóa

Ví dụ:

Plain Text
Corrosion = 2

Tôi sẽ ghi:

Plain Text
Descriptive only

Không sinh:

Plain Text
Threshold.
Q10. Thước LineVue
Tối thiểu

Tôi muốn:

Plain Text
30 independent defects / class

để khóa L1.

Hiện

Abrasion

Bent

Welded

chưa đạt.

Q11. BANG_CHINH thiếu gì?

Tôi muốn thêm:

1
Plain Text
Reliability
2
Plain Text
Data source count
 
3
Plain Text
Mask/Box applicability
 
4
Plain Text
Transfer status

Ví dụ:

Plain Text
Hydro only
 
LineVue only
 
Shared
Q12. Điều tôi nghĩ nhóm đang sai nhất

Các tháng vừa rồi đang đầu tư rất mạnh vào:

Plain Text
Đặc tính lớp

trong khi:

Plain Text
KH-1 ... KH-6

chưa làm xong.

Theo RPT-044:

Plain Text
RF thô
96–98% coverage
 
Mất ở post-processing

Đây là tín hiệu rất mạnh.

Kế hoạch lớn tôi khuyến nghị
P0 (ngay)
KH-1 đến KH-6

Làm lại.

Đặc biệt:

Plain Text
Vùng dày đặc
 
GT completion
 
E3 benchmark
P1
EXP-047

Hoàn thiện.

ALN-199

Hard negatives.

Verifier

Defect / Not Defect.

P2
Bảng đặc tính

Đưa vào:

Plain Text
Class naming
RAG đặc tả
Q14. RAG ảnh hay RAG đặc tả?
Tôi chọn
RAG đặc tả

rõ ràng.

Lý do:

Nhóm Hydro đã cho thấy:

Plain Text
Best overall
=
No RAG

RAG ảnh:

Plain Text
Precision ↑
 
Recall ↓

Trong khi AutoLine hiện đang vướng:

Plain Text
Định nghĩa defect

không phải:

Plain Text
Không có ảnh tương tự.
Triển khai
Plain Text
RF Box
 
↓
 
Feature Extractor
 
↓
 
Spec Retrieval
 
↓
 
Rule Engine
 
↓
 
Class

Không phải:

Plain Text
RF Box
 
↓
 
GPT
 
↓
 
Guess.
3 việc nên làm ngay
1

Khởi động lại:

Plain Text
KH-1
KH-2
KH-4

(vùng dày đặc + GT completion)

Đây là ROI cao nhất.

2

EXP-047 hoàn chỉnh.

Định nghĩa:

Plain Text
black spot
abrasion
tiny scratch

bằng số.

3

ALN-199

Plain Text
Dirt / Mold hard negatives
 
+
Verifier
Kết luận cuối

Điều tôi không đồng ý nhất trong hướng hiện tại là:

AutoLine đang đầu tư quá nhiều vào việc tìm đặc tính từng lớp trước khi sửa các nguyên nhân đã được chứng minh là đang giết recall và precision trong pipeline.

Từ chính số liệu của các bạn:

Plain Text
RF thô chạm 96–98% vết
 
Precision thấp do dirt/mold
 
Recall mất ở luật giữ/bỏ

nên đòn bẩy lớn nhất hiện nay không phải:

Plain Text
thêm đặc tính lớp thứ 18

mà là:

Plain Text
GT completion
Hard negatives
Dense-region rules
Verifier

Sau khi ba việc đó ổn định, bảng đặc tính và RAG đặc tả sẽ phát huy giá trị mạnh hơn rất nhiều.