ôi thấy đây là lỗ hổng lớn nhất của báo cáo hiện tại.

Các báo cáo đã trả lời khá rõ:

Plain Text
Detect dùng gì?
GPT
RF-DETR COCO
RF-DETR Hydro1
RF-DETR Hydro7
GPT + RF

và đã đo:

Plain Text
Recall
Precision
IoU
R tâm

Nhưng phần:

"Sau khi có box, gán class bằng kỹ thuật nào?"

vẫn chưa được chốt rõ ràng ở mức kiến trúc.

Hiện nay có 4 hướng gọi tên lớp đã xuất hiện
Hướng 1 — GPT M1

Đã đo:

Plain Text
GPT
↓
Box
↓
1 trong 7 lớp

Kết quả Hydro:

Plain Text
macro ≈ 0.579

Điểm mạnh:

Plain Text
không cần train

Điểm yếu:

Plain Text
crushed = 10/29
bent = 2/15

LineVue:

Plain Text
crushed = 0/33
Hướng 2 — GPT M2
Plain Text
GPT
↓
12 thuộc tính
↓
luật
↓
lớp

Kết quả:

Plain Text
0.252

FAIL.

Theo tôi hướng này đã đóng.

Hướng 3 — RF-DETR nhiều lớp

Hiện Hydro7 đã tồn tại.

Plain Text
RF-DETR
↓
Box + Class

Đây mới là hướng detector chuẩn.

Nhưng hiện chưa có thử nghiệm gọi tên trên Gold E3.

Hướng 4 — Embedding / kNN

Các báo cáo cũ từng có:

Plain Text
DINOv2 kNN

Top-1 khoảng:

Plain Text
0.70

trên Hydro.

Nhưng không được đưa vào roadmap gần đây nữa.

Theo tôi đang thiếu gì?

Báo cáo hiện tập trung:

Plain Text
Khâu A
=
Find Items

nhưng chưa chốt:

Plain Text
Khâu B
=
Assign Class
Nếu bám đúng đề bài James

Pipeline nên được viết rõ:

Stage 0
Plain Text
GPT detect
 
↓
 
SAM
 
↓
 
Người chọn lớp

Tức:

Plain Text
Class
=
Human
Stage 1
Plain Text
RF-DETR detect
 
↓
 
Người chọn lớp
Stage 2

Khi dữ liệu đủ:

Plain Text
RF-DETR
↓
box
 
RF-DETR-class
hoặc
GPT-M1
↓
class suggestion
 
↓
 
Human final
Tôi đề nghị bổ sung một thử nghiệm mới

Sau EXP-029.

Một bảng rất đơn giản:

Nguồn class	Hydro	Gold E3GPT M1	?	?
RF Hydro7	?	?
DINOv2 kNN	?	?

Mục tiêu:

Chọn engine gọi tên chính thức.

Hiện tại roadmap đang chọn:

Plain Text
Detect
=
Hydro1

nhưng:

Plain Text
Class
=
???
Điều tôi nghi ngờ lớn nhất

Hiện Hydro1 đang thắng Detect.

Nhưng:

Plain Text
Hydro1
=
1 lớp

nên hoàn toàn không giúp:

Plain Text
broken
crushed
deposit
...
 

Nếu AutoLine sau này dùng:

Plain Text
Hydro1 detect
+
GPT M1 class

thì phải đo lại toàn chuỗi.

Hiện báo cáo chưa nói rõ điều đó.

Kết luận

Nếu tôi review CONS-041/039 và toàn bộ roadmap:

✅ Đã xác định khá rõ nguồn phát hiện vùng (Detect).

❌ Chưa xác định rõ nguồn gán lớp (Classify).

Tôi sẽ yêu cầu bổ sung ngay vào roadmap:

Plain Text
Stage 0:
Detect = GPT
Class = Human
 
Stage 1:
Detect = Hydro1/Hydro7
Class = Human
 
Stage 2:
So sánh:
- GPT M1
- RF Hydro7 class head
- DINOv2 kNN

để trả lời câu hỏi còn thiếu:

"Box đã có rồi, ai là người gọi tên lớp tốt nhất?"

Hiện đó là phần chưa được chốt rõ trong toàn bộ kế hoạch.