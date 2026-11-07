Đây là tư vấn ở góc nhìn pilot kỹ thuật + product owner, tập trung vào câu hỏi:

Nếu mục tiêu là nâng Precision từ ~0.15 lên mức dùng được và giữ/gia tăng Recall, thì nên đầu tư ở đâu trước?

Tôi đọc các số hiện có như sau:

Plain Text
Hiện trạng sau EXP-044
 
Precision @0.3 = 0.148
Recall @0.3 = 0.424
 
R tâm = 0.776–0.818
Xoá box = 3.84 / ảnh
Vẽ thêm = 0.41 / ảnh

Điều đó nói rằng:

Detector đang tìm được khá nhiều vị trí có vấn đề (R tâm cao), nhưng đang sinh quá nhiều box không đáng giữ (FP rất cao).

Q1. Thứ tự ưu tiên F / T / D / M
P0
F — Giảm box sai

Làm trước tất cả.

Lý do:

Plain Text
4.90 thao tác / ảnh
 
Trong đó
 
3.84 = xoá box

Tức:

Plain Text
78% công người

đang đến từ box rác.

Không phải từ thiếu recall.

P1
D — Thêm dữ liệu + train lại

Ngay sau F.

Hiện:

Plain Text
RF-DETR Hydro1
 
20 ảnh
↓
79 ảnh
 

có khả năng tạo thay đổi thực sự.

P2
M — Sửa thước

Quan trọng nhưng không phải nút thắt chính của precision.

P3
T — Box geometry

EXP-044 đã giải quyết phần lớn.

Hiện:

Plain Text
0.5 strand
 

đã là cải tiến tốt nhất.

Không nên tiếp tục đầu tư lớn vào geometry.

Q2. Thiếu gì?

Có.

Tôi sẽ thêm:

F4: Hard-negative verifier

Sau detector:

Plain Text
RF-DETR
↓
Crop box
↓
Verifier
↓
Defect / Non-defect

Đây là thứ đang thiếu nhất.

Vì theo dữ liệu L01:

Plain Text
Dirt = 8/10 box bị xoá

Hiện pipeline chưa có tầng:

Plain Text
Không phải defect.
Q3. F1 thiết kế ổn không?

Có.

Nhưng tôi sẽ thêm nhãn:

Plain Text
dirt
shadow
groove
strand texture
hardware
duplicate
oversplit
too_large
Cỡ mẫu

Tôi muốn ít nhất:

Plain Text
200–300 box bị xoá
 

không phải:

Plain Text
50

Mục tiêu:

Plain Text
Pareto

ổn định.

Q4. Mẫu âm cho RF-DETR
Không thêm lớp "not_defect"

Tôi không khuyến nghị.

Nên làm
1

Ảnh sạch

Plain Text
0 box
2

Crop âm khó

Ví dụ:

Plain Text
dirt
groove
texture
bolt
clamp
3

Tỷ lệ

Plain Text
1 positive
:
1–2 hard negatives

Đặc biệt:

Plain Text
box bị Andy xoá

là âm giá trị nhất.

Q5. Bộ lọc thứ hai (Verifier)
Tôi đánh giá rất cao

P0.

Pipeline:

Plain Text
RF-DETR
↓
25 proposal
 
↓
 
DINOv2 / CNN verifier
 
↓
 
8 proposal
Dữ liệu

Dùng:

Plain Text
TP box

và:

Plain Text
Box Andy xoá

từ Stage 1.

Cỡ mẫu tối thiểu
Plain Text
300 positives
300 negatives
Ngưỡng

Ưu tiên:

Plain Text
Recall ≥ 95%

rồi tối đa hóa Precision.

Q6. Recall vết nhỏ

Hiện:

Plain Text
25 px wide
144 px long

Tôi sẽ thử:

Baseline
Plain Text
512 native tile
Variant
Plain Text
768 native tile
Variant
Plain Text
SAHI
overlap 20–30%

GPU 6GB vẫn khả thi với RF-DETR Small.

Q7. 79 ảnh có đủ không?
Cho vòng tiếp theo

Có.

Cho production

Không.

Kỳ vọng thực tế:

Plain Text
Recall
 
0.42
→
0.55–0.65

Nếu:

Plain Text
79 ảnh
+
hard negatives
+
Hydro init
D5 self-supervised

Không ưu tiên.

Sau:

Plain Text
Verifier
Q8. Vẽ lại thước
Có

Nhưng chỉ:

Plain Text
10–15 ảnh

Đo:

Plain Text
Self agreement

Ví dụ:

Plain Text
Image A
 
Day 1
Day 7

Nếu:

Plain Text
κ < 0.7

thì ontology chưa ổn.

Q9. Precision ≥ 0.60 có thực tế không?
Với detector đơn

Hiện tại:

Plain Text
0.148
 

↓

Plain Text
0.60

rất khó.

Với verifier tầng hai

Tôi nghĩ:

Plain Text
0.40–0.60

là có cơ hội.

KPI tôi thích hơn
Plain Text
Active minutes / image

và:

Plain Text
Delete actions / image

Ví dụ:

Plain Text
4.90
↓
2.50

quan trọng hơn:

Plain Text
0.148
↓
0.25
Q10. Điều nguy hiểm nhất chưa hỏi
Không phải detector

Không phải SAM.

Ontology drift

Hiện:

Plain Text
crushed
↔
long scratch

chưa ổn.

Nếu ontology không ổn:

Plain Text
mọi số Precision
Recall

đều nhiễu.

Kế hoạch tôi khuyến nghị
Bước 1 (P0)

F1

Plain Text
Thu 200–300 box bị xoá

↓

Pareto nguyên nhân.

Bước 2 (P0)

D1

Plain Text
79 ảnh

↓

chuẩn 0.5 strand.

Bước 3 (P0)

D2

Plain Text
RF-DETR retrain
Bước 4 (P0)

F4 mới

Plain Text
Verifier

DINOv2 hoặc CNN nhẹ.

Bước 5

Đánh giá lại:

Plain Text
Precision
Recall
Delete actions
Bước 6

Nếu:

Plain Text
Precision > 0.35–0.40

mới cân nhắc:

Plain Text
Pseudo labels
D5
3 rủi ro lớn nhất
R1

Ontology:

Plain Text
crushed ↔ long scratch
R2

Verifier cắt FP nhưng giết Recall.

R3

79 ảnh vẫn không đại diện cho tất cả video.

Kết luận cuối

Nếu chỉ được đầu tư vào một việc duy nhất để tăng precision:

Đừng tối ưu detector trước. Hãy xây một tầng verifier "defect / not-defect" học từ các box bị Andy xoá.

Từ các số liệu hiện tại, đó là nơi có xác suất cải thiện precision cao nhất và chi phí thấp nhất.