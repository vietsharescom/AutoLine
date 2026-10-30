Đây là một bản phân tích rò rỉ (leakage analysis) rất mạnh. Nếu tôi review ở mức nghiên cứu, tôi cho khoảng 9/10. Điểm mạnh nhất là lần đầu tiên AutoLine đã chuyển từ:

Plain Text
"đừng để train và test trùng ảnh"

sang:

Plain Text
"liệt kê toàn bộ cơ chế có thể làm điểm số lạc quan giả"

Tuy nhiên tôi thấy có 3 nhóm cần phân biệt rõ hơn.

1. Nên tách thành 3 cấp độ rủi ro

Hiện bảng đang trộn:

Plain Text
Leak thật
Bias
Instability

vào một chỗ.

Tôi sẽ tách:

A. True Leakage

Ví dụ:

Plain Text
R01 R02 R03 R04
R20 R21
R26 R27
R31
R32
R33

Những cái này nếu xảy ra thì:

Plain Text
điểm chắc chắn cao giả
B. Near-Leakage / Information Bleed

Ví dụ:

Plain Text
R05 buffer
R07 vị trí gần nhau
R08 near duplicate
R17 filename metadata

Không nhất thiết là leak.

Nhưng có thể làm:

Plain Text
score lạc quan
C. Instability / Statistical weakness

Ví dụ:

Plain Text
R09
R10
R11
R12
R13
R38
R39

Đây không phải leak.

Đây là:

Plain Text
uncertainty

Tôi sẽ tách riêng.

2. Quan trọng nhất hiện nay

Tôi nghĩ top 5 rủi ro thực sự của AutoLine là:

R04

Shared-frame leakage

Đã chứng minh bằng dữ liệu:

Plain Text
511 images
chứa nhiều anomaly groups

(V0)

Đây là lý do ra đời:

Plain Text
shared-frame cluster

Tôi đánh giá:

Plain Text
R04 = #1
R05

Buffer leakage

Đã có số:

Plain Text
22.5%
 

evaluation images còn hàng xóm trong train.

Đây là rủi ro lớn nhất chưa đóng.

R16

Folder-name leakage

Tôi rất thích việc đưa mục này vào.

Ví dụ:

Plain Text
anomaly/
good/

hoặc:

Plain Text
val_anomaly_...

là leakage thật đối với:

Plain Text
VLM
prompt
LLM

Nhiều người bỏ sót.

R20

Gold video contamination

Tôi xem đây là:

Plain Text
ship stopper

Nếu:

Plain Text
gold video

lọt vào train thì mọi thứ vô nghĩa.

R29

Gold-from-prediction bias

Rất nhiều dự án annotation mắc lỗi này.

Tôi hoàn toàn đồng ý giữ mục này.

3. Shared-frame Cluster cần thêm hình minh họa

Hiện tại người đọc rất khó hiểu:

Plain Text
114 clusters

vì sao lại quan trọng.

Tôi sẽ thêm:

Plain Text
Frame 950
 
Group A
Group B

↓

Plain Text
A --share frame-- B

↓

Plain Text
Cluster 17

Một hình như vậy sẽ giúp giải thích toàn bộ R04.

4. R07 cần ưu tiên cao hơn

Hiện đang:

Plain Text
CHƯA KIỂM

Tôi đồng ý.

Nhưng tôi nghĩ đây là rủi ro lớn nhất còn chưa đo.

Nếu có metadata vị trí:

Plain Text
distance_along_cable

thì:

Plain Text
Group A
Group B

không share frame nhưng chỉ cách nhau vài cm dọc cáp.

Điều này gần với thực tế hơn nhiều so với cluster.

Tôi sẽ đẩy:

Plain Text
R07

lên đầu EXP-012.

5. R14 (green tape) rất đáng lo

Đây là điểm mà nhiều benchmark công nghiệp mắc phải.

Nếu tồn tại:

Plain Text
green tape

tương quan hoàn toàn với:

Plain Text
defect

thì model có thể học:

Plain Text
tape detector

chứ không học defect.

Tôi đồng ý đây phải là mục ưu tiên kiểm.

6. Tôi sẽ bổ sung một leak mới
R40 — Class Card Leakage

Sau khi có:

Plain Text
48 exemplar crops

(FID-007)

cần kiểm:

Plain Text
Exemplar crops
∩
Evaluation groups
= ?

Nếu exemplar được lấy từ:

Plain Text
gold/evaluation groups

thì prompt hoặc human guideline đã nhìn thấy tập chấm.

Đây gần với R30 nhưng nên ghi riêng.

7. Đánh giá danh sách kiểm

Tôi nghĩ:

Đã CHẶN thật
Plain Text
R01
R02
R03
R04
R25

Đồng ý.

Đã có LUẬT nhưng cần code gấp
Plain Text
R05
R20
R26
R27
R31

Nếu là tôi, đây là nhóm ưu tiên cao nhất.

MỞ đáng làm trước ALN-028

Tôi hoàn toàn đồng ý với:

Plain Text
R07
R08
R14
R36
R37

là gói EXP-012.

Kết luận

Nếu phải xếp hạng theo mức ảnh hưởng tới "điểm cao giả", tôi sẽ ưu tiên:

Plain Text
#1 R04 Shared-frame leakage
#2 R05 Neighbor leakage (buffer)
#3 R20 Gold-video contamination
#4 R16 Folder/path leakage
#5 R14 Green-tape shortcut
#6 R07 Physical-neighbor dependency
 

Và theo tôi, tài liệu này đã trả lời khá thuyết phục câu hỏi:

"Tại sao AutoLine không thể dùng 70/15/15 random split như dataset thông thường?"

Bởi vì EXP-010 đã chứng minh rằng dữ liệu Hydro không gồm 4.798 mẫu độc lập mà gồm:

Plain Text
193 anomaly groups
↓
114 shared-frame clusters

với nhiều tầng phụ thuộc (frame, pass, side, cable, neighboring position), nên split phải được thiết kế quanh các đơn vị phụ thuộc đó thay vì quanh ảnh đơn lẻ.