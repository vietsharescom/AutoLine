Đây là một FID rất quan trọng. Nếu FID-000 là:

Plain Text
Luật chấm điểm

thì FID-005 là:

Plain Text
Bộ máy thực thi luật chấm điểm

Tôi sẽ đánh giá theo góc độ kiến trúc ML/benchmarking, không phải code.

Đánh giá tổng thể
Plain Text
Mục tiêu: 10/10
Kiến trúc: 9/10
Canary: 10/10
Khả năng audit: 10/10
Rủi ro còn lại: 2 điểm

Tôi sẽ APPROVE, nhưng có hai chỗ tôi sẽ yêu cầu sửa trước khi khóa.

Điểm mạnh nhất
1. FID-005 đang bảo vệ FID-000

Đây là điều rất đúng.

Hiện AutoLine đã tốn rất nhiều công để định nghĩa:

Plain Text
Group Recall
Coverage
R@k
Bootstrap CI
Good Enough

Nếu mỗi EXP sau này tự viết:

Plain Text
score.py

riêng thì toàn bộ công sức đó mất ý nghĩa.

Việc ép:

Plain Text
EXP-004
EXP-020
EXP-100

đều đi qua cùng:

Plain Text
score
geometry
data
manifest

là cực kỳ quan trọng.

2. Quyết định viết mới score

Tôi đồng ý 100%.

Bảng so sánh cho thấy code LVL:

Plain Text
IoU mặc định 0.3
quét ngưỡng
 

không còn khớp AutoLine nữa.

Nếu cố chép nguyên:

Plain Text
Technical debt

sẽ xuất hiện ngay.

Vì vậy:

Plain Text
Giữ:
iou
matching
NMS
 
Viết mới:
FID-000 API

là quyết định đúng.

3. Bộ Canary xuất sắc

Đây có lẽ là phần mạnh nhất của tài liệu.

Ví dụ:

Plain Text
S1:
đổi IoU mặc định sang 0.3
↓
FAIL
Plain Text
D1:
tách A/B thành 2 group
↓
FAIL
Plain Text
MF4:
gold lọt train_candidate
↓
FAIL

Đây là kiểu kiểm tra mà rất ít dự án ML làm được.

4. run_exp không ghi đè

Tôi đánh giá cao phần này.

Thông thường leak không xuất hiện ở model.

Leak xuất hiện ở:

Plain Text
thí nghiệm bị chạy lại
file bị ghi đè
kết quả bị mất

T6 bảo vệ chính xác điều đó.

Hai điểm tôi sẽ sửa
1. bootstrap_ci

Hiện mô tả:

Plain Text
bootstrap_ci

nằm trong:

Plain Text
score

Tôi sẽ tách thành:

Plain Text
stats.py

hoặc:

Plain Text
uncertainty.py
Vì sao?

Về mặt khoa học:

Plain Text
Matching
Recall
Precision

là:

Plain Text
measurement

Còn:

Plain Text
Bootstrap
Wilson
CI

là:

Plain Text
statistical inference

Hai việc khác nhau.

Không phải bắt buộc.

Nhưng dài hạn sẽ sạch hơn.

2. compare()

Hiện:

Plain Text
compare
release_gate

được đưa vào FID-005.

Tôi thấy hơi sớm.

Lý do

Bạn vẫn đang thay đổi:

Plain Text
FID-000
thresholds
workflow coverage

Tôi sẽ để:

Plain Text
compare()

tồn tại.

Nhưng khóa:

Python
NotImplementedError

cho:

Plain Text
release_gate()
 

cho tới khi:

Plain Text
FID-000
 

đóng hoàn toàn.

Điểm mạnh hơn cả code
T5
Plain Text
Hydro:
4798 images
3864 boxes
193 groups

được kiểm tự động.

Điều này rất đáng giá.

Vì từ nay:

Plain Text
data loader

đọc sai:

Plain Text
A/B
anomaly_id
group

là phát hiện ngay.

Một rủi ro chưa thấy

Tôi sẽ thêm Canary mới:

MF8
Plain Text
same sha
different filename

↓

phải nhận diện là:

Plain Text
same image

Lý do:

R21 vừa chứng minh:

Plain Text
filename
 

không đáng tin.

Liên hệ với leak

FID-005 thực chất là bước đầu tiên biến:

Plain Text
R20
R23
R31

từ:

Plain Text
Biết tồn tại

thành:

Plain Text
Có code bảo vệ

Mặc dù phần ENFORCED đầy đủ sẽ nằm ở FID-006.

Điều tôi mong đợi sau FID-005

Sau khi FID-005 xong, tôi kỳ vọng:

Plain Text
EXP-004

không thể:

thay đổi IoU ngầm;
thay đổi matching ngầm;
đổi group/unit ngầm;
quên provenance;
ghi đè kết quả.

Nếu vẫn làm được những việc đó thì FID-005 chưa đạt.

Kết luận

Nếu FID-000 là:

Plain Text
Hiến pháp

thì FID-005 là:

Plain Text
Tòa án thực thi hiến pháp
 

Tôi sẽ APPROVE với hai khuyến nghị:

Tách phần bootstrap/CI khỏi lõi scoring nếu có thời gian.
Giữ compare(), nhưng trì hoãn release_gate() thành stub cho tới khi các ngưỡng FID-000 được khóa hoàn toàn.

Ngoài ra, đây là một FID rất mạnh và là nền tảng bắt buộc trước khi AutoLine chạy bất kỳ benchmark model nghiêm túc nào.