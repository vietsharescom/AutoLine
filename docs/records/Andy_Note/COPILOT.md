ALN-EXP-033 theo mô tả:

"Chấm lại dự đoán đã lưu của EXP-027 (gold E3) bằng thước FID-000 v0.8 + leave-one-video-out (đóng CA-029)"

thực chất không phải là một EXP mới về model. Nó là một re-evaluation experiment.

Vì sao phải chấm lại?

Có 4 lý do rất mạnh.

1. Thước đo đã đổi

Đây là lý do quan trọng nhất.

Các kết quả EXP-027 được tạo ra khi:

Plain Text
FID-000
chưa ở v0.8

Trong AutoLine, từ đó tới nay đã thay đổi:

split unit
group recall
bootstrap
lớp < 30 groups → inconclusive
coverage
leak rules

Nếu giữ nguyên số cũ:

Plain Text
EXP-027 = 0.72
EXP-032 = 0.68

thì:

đang so hai kết quả đo bằng hai cây thước khác nhau.

Về mặt khoa học điều này không hợp lệ.

2. Leave-One-Video-Out (LOVO) mạnh hơn split cũ

Kết quả cũ thường bị ảnh hưởng bởi:

Plain Text
video overlap
frame overlap
same-event overlap

Hiện AutoLine đã chứng minh:

Plain Text
Random split
→ leak cực lớn
 
Shared-frame cluster
→ khác hoàn toàn

Do đó:

Plain Text
LOVO

đang trả lời câu hỏi mới:

Nếu gặp một video chưa từng thấy thì model còn đúng không?

Đây gần với thực tế vận hành hơn.

3. Đóng CA-029

Tôi đoán CA-029 là một corrective action kiểu:

Plain Text
"Kết quả EXP-027 được đo bằng giao thức cũ."

Nếu không chấm lại:

Plain Text
CA-029

không bao giờ đóng được.

4. Tái sử dụng prediction cũ rẻ hơn train lại

Điểm hay của EXP-033 là:

Plain Text
Không train lại.

Chỉ:

Plain Text
Prediction cũ
↓
Chấm bằng luật mới

Nên chi phí:

Plain Text
CPU

thay vì:

Plain Text
GPU
 
EXP-033 thực sự đang trả lời câu gì?

Không phải:

Plain Text
Model tốt hơn chưa?

mà là:

Plain Text
Nếu dùng thước AutoLine hiện nay
thì EXP-027 thật sự tốt đến đâu?

Đó là audit.

Điều EXP-033 có thể làm thay đổi

Ví dụ:

Kết quả cũ
Plain Text
Recall = 0.72
Chấm lại theo:
Plain Text
FID-000 v0.8
LOVO

có thể thành:

Plain Text
Recall = 0.58

Lúc đó kết luận thay đổi:

Plain Text
Model không mạnh như tưởng.

Ngược lại:

Plain Text
0.72
↓
0.70

thì:

Plain Text
EXP-027 rất vững.
Bổ sung tôi sẽ ghi vào README EXP-033

Tôi sẽ ghi rõ:

Plain Text
Purpose:
Re-evaluate historical predictions.
 
No retraining.
No new inference.
 
Only:
new metric
+
new split policy
+
new uncertainty calculation.
 

vì rất nhiều người đọc sẽ nhầm:

Plain Text
EXP-033 = train lại model

trong khi thực ra:

Plain Text
EXP-033 = audit kết quả cũ.
Kết luận

EXP-033 cần thực hiện vì AutoLine đã thay đổi hệ đo lường (FID-000 v0.8) và cách đánh giá độc lập (leave-one-video-out).

Không làm EXP-033 sẽ dẫn tới:

Plain Text
Kết quả cũ
↓
đo bằng thước cũ
 
Kết quả mới
↓
đo bằng thước mới

và mọi so sánh sau đó đều thiếu giá trị khoa học. Vì vậy tôi xem EXP-033 là một measurement reconciliation / benchmark audit, không phải một thí nghiệm model mới.