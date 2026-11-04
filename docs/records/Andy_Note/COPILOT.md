Đánh giá ALN-167 / EXP-029 (Gán lớp tự động)

Đây là thử nghiệm đúng lúc nhất trong toàn bộ roadmap hiện tại.

Lý do:

Khâu A (tìm vùng) đã đi khá xa:

GPT
RF-DETR COCO
Hydro1
Hydro7
U2

đều đã được đo.

Khâu B (gán lớp) hiện là điểm yếu nhất:

Plain Text
GPT M1 = 0.579
M2 = 0.252 (FAIL)
 
LineVue:
crushed = 0 / 33

Nói cách khác:

AutoLine hiện biết tìm vết tốt hơn trước nhiều, nhưng vẫn chưa biết gán lớp đáng tin cậy.

Điểm mạnh của EXP-029
1. Đo đúng bài toán

Claude đã tách:

Plain Text
Detect

ra khỏi:

Plain Text
Classify

Điều này rất đúng.

Hiện:

Plain Text
EXP-027

đã trả lời:

Plain Text
Good enough cho Detect?

Bây giờ mới tới:

Plain Text
Good enough cho Class?

2. Có nhiều nguồn để so

K1

Plain Text
GPT M1

K2

Plain Text
DINOv2-kNN

K3

Plain Text
RF-DETR class head

R7k

Plain Text
Hydro7 fine-tune

Đây là thiết kế hợp lý.

3. Đã bỏ M2

Tôi hoàn toàn đồng ý.

EXP-017 đã chứng minh:

Plain Text
M2 = 0.252

FAIL rõ ràng.

Không nên tiếp tục đầu tư.

Chỗ tôi phản biện
P0-1: Gold E3 không đủ để quyết theo lớp

Đây là vấn đề lớn nhất.

Gold E3:

Plain Text
crushed 26
long scratch 24
deposit 7
welded 3

Mà EXP-029 định dùng:

Plain Text
P lớp
R lớp
F1 lớp

để đưa ra:

Plain Text
L2

Tôi không đồng ý.

Ví dụ:

Plain Text
welded = 3 vết

thì:

Plain Text
1 vết sai

đổi kết quả rất mạnh.

Khuyến nghị

Giữ:

Plain Text
Gold E3

để:

Plain Text
đánh giá tổng thể

Nhưng:

Plain Text
L2 theo lớp

chỉ nên dùng:

Plain Text
Hydro + Gold E3
 

không dùng Gold E3 một mình.

Ưu tiên: P0

P0-2: DINOv2-kNN đáng giá hơn RF 4 lớp

Hiện roadmap đang có:

Plain Text
K3
RF head
 
K2
DINOv2-kNN

Tôi nghĩ thực tế nên ngược lại.

Lý do:

RF 4 lớp đang học từ 23 ảnh pilot.
DINOv2 đã từng đạt:
Plain Text
top-1 ≈ 0.70

trên Hydro.

Tôi sẽ xem K2 là ứng viên mạnh nhất sau GPT.

Ưu tiên: P1

P0-3: Ngưỡng L2 = 0.60 còn yếu

Hiện đề xuất:

Plain Text
P selective lower CI ≥ 0.60
coverage ≥ 0.50

Tôi thấy:

Plain Text
0.60

còn thấp nếu mục tiêu là:

Plain Text
máy tự điền sẵn lớp.

Tôi sẽ tạm thời:

Plain Text
0.70

cho lớp đông.

Chỗ tôi thích nhất
Đánh giá theo lớp

Rất đúng.

Hiện dữ liệu đã chỉ ra:

Plain Text
long scratch

và

Plain Text
crushed

khó hơn nhiều:

Plain Text
deposit

hay

Plain Text
welded

Nếu dùng:

Plain Text
macro duy nhất

sẽ che mất chuyện này.

Coverage

Cực kỳ nên giữ.

Ví dụ:

Plain Text
P = 0.90
Coverage = 0.10

vô dụng.

Điều tôi sẽ thêm
Baseline đơn giản

Thêm:

Plain Text
Most Frequent Class

và

Plain Text
Top-2 class prior

để biết:

Plain Text
0.60

thực sự tốt tới đâu.

Kỳ vọng thực tế

Tôi dự đoán:

GPT M1

vẫn thắng chung.

DINOv2-kNN

có thể bất ngờ tốt ở:

Plain Text
crushed
long scratch
RF 4 lớp

khả năng thấp nhất.

23 ảnh quá ít.

Kết luận

Nếu hỏi:

Có nên chạy ALN-167 / EXP-029 không?

✅ Có.

Đây là thử nghiệm quan trọng nhất còn lại sau EXP-027.

Nhưng tôi sẽ sửa trước khi chạy:

P0
Không dùng Gold E3 một mình để quyết L2 theo lớp.
welded/deposit phải ghi rõ "insufficient evidence".
P1
Nâng vai trò DINOv2-kNN.
Tăng chuẩn L2 từ 0.60 lên khoảng 0.70 cho lớp có đủ mẫu.
P2
Thêm baseline đơn giản (most frequent class).

Nếu phải dự đoán hiện nay:

Plain Text
GPT M1
≥ DINOv2-kNN
> Hydro7 head
> RF 4 lớp
 

nhưng chính EXP-029 mới là thứ trả lời câu hỏi còn thiếu lớn nhất của AutoLine:

"Box đã có rồi, ai gán lớp tốt nhất để người chỉ cần xác nhận?"