Đánh giá tổng thể FID-008 trước khi code

Đây là một FID P0 thực sự, không phải vì SAM3 quan trọng, mà vì:

FID-008 quyết định liệu AutoLine có nên dùng SAM3 để cải thiện hình học box hay không.

Nếu FID-008 sai:

Plain Text
EXP-030
↓
Kết luận sai về SAM3
↓
FID-009B sai
↓
Stage 1 tốn công người hơn

Tôi đánh giá:

Plain Text
Mục tiêu: 9.5/10
Kiến trúc: 9/10
Test-first: 10/10
Rủi ro kỹ thuật: 2 điểm lớn
Khả năng triển khai: Cao

Tôi sẽ APPROVE có điều kiện, không APPROVE nguyên trạng.

Điều đúng nhất trong FID-008
1. So B với D, không phải A với D

Đây là quyết định rất đúng.

Hiện FID-008 có:

Plain Text
A = box nháp
 
B = gộp + co hình học
 
C = SAM ảnh đầy đủ
 
D = SAM crop/phóng

và chốt:

Plain Text
D vs B

là cấu hình chính.

Tôi đồng ý hoàn toàn.

Lý do:

Nếu so:

Plain Text
A vs D

thì không biết lợi ích đến từ:

Plain Text
gộp hình học

hay:

Plain Text
SAM
 
2. OBB robust thay vì minAreaRect

Đây là nâng cấp đúng.

Long scratch LineVue:

Plain Text
mảnh
đứt đoạn
nhiều đoạn

MinAreaRect rất dễ bị:

Plain Text
1 điểm nhiễu

kéo lệch.

Percentile:

Plain Text
2 / 98

hợp lý hơn.

3. 3 trạng thái
Plain Text
obb_generated
obb_uncertain
fallback_original_box
 

Tôi rất thích.

Đây chính là:

Plain Text
Fail safe

Thiết kế đúng.

Không có:

Plain Text
Mask tốt
↓
OBB xấu
↓
vẫn dùng
 
Hai điểm lớn cần sửa
Vấn đề 1: 2% box area

Hiện:

Plain Text
mask < 2% box area
↓
fallback

Tôi nghĩ đây là điểm nguy hiểm nhất.

Lý do:

Theo RPT-022:

Plain Text
long scratch
median width ≈ 2.5 px

và:

Plain Text
box width ≈ 26 px

Một long scratch hoàn toàn hợp lệ có thể chỉ chiếm:

Plain Text
1–3%

box.

###Hệ quả

FID-008 có thể:

Plain Text
tự loại những vết mảnh nhất

ngay từ đầu.

Khuyến nghị

Đổi:

Plain Text
2% area

thành:

Plain Text
2 điều kiện
 
mask_area_pct
+
skeleton_length_pct

Chỉ fallback khi:

Plain Text
area nhỏ
AND
length nhỏ
Vấn đề 2: Điều kiện "trục lệch 15°"

Tôi không đồng ý dùng:

Plain Text
box trục gốc

làm chuẩn tuyệt đối.

Ví dụ:

Người vẽ:

Plain Text
box thẳng

theo QĐ 133.

Nhưng SAM phát hiện:

Plain Text
vết hơi xiên

thật.

Lúc đó:

Plain Text
Δθ > 15°
 

chưa chắc là lỗi.

Khuyến nghị

Thay vì:

Plain Text
angle only

dùng:

Plain Text
angle
+
eccentricity
+
overlap gain

rồi mới quyết định.

Điều tôi muốn bổ sung
T8

Hiện T1–T7 rất tốt.

Nhưng thiếu:

Consistency

Chạy:

Plain Text
P1
P2

trên cùng input.

Nếu:

Plain Text
OBB khác nhau hoàn toàn

thì:

Plain Text
mask unstable
Tôi muốn thêm
Plain Text
T8
 
OBB overlap giữa các prompt >= X

cho các trường hợp đơn giản.

Gộp cùng trục

Tôi thích ý tưởng:

Plain Text
≤ 1 strand width

được hiện thực bằng:

Plain Text
g × width

Nhưng:

Hiện:

Plain Text
g = 1
 

là giả định mạnh.

Tôi sẽ:

Plain Text
g = 0.5
g = 1.0
g = 1.5

ghi trong metadata.

Không khóa cứng vào code.

Co bề ngang

Đây là phần sáng tạo nhất của FID-008.

Tôi thích nó hơn SAM.

Thật sự.

Lý do:

Theo số liệu hiện có:

Plain Text
Long scratch
↓
rất mảnh

Nếu:

Plain Text
FWHM

làm việc được thì khả năng:

Plain Text
B (hình học)

đã thắng phần lớn giá trị của:

Plain Text
SAM

Tôi sẽ đặc biệt theo dõi:

Plain Text
B vs D

Nếu:

Plain Text
D - B < 0.05

thì gần như kết luận:

Plain Text
SAM không đáng tiền.
Quan hệ với EXP-030

Tôi nghĩ FID-008 đang làm đúng:

Biến EXP-030 từ "đánh giá SAM đẹp không" thành "đánh giá SAM có tạo giá trị vượt hình học hay không".

Đây là khác biệt rất lớn.

Quyết định cuối
Tôi duyệt

✅ Kiến trúc tổng thể.
 ✅ Bốn nhánh A/B/C/D.
 ✅ OBB robust.
 ✅ Test-first.
 ✅ 3 trạng thái output.

Tôi yêu cầu sửa trước khi khóa
S1

Điều kiện:

Plain Text
mask < 2%
 

không được dùng một mình.

S2

Điều kiện:

Plain Text
angle > 15°

không được dùng một mình.

S3

Thêm:

Plain Text
T8 consistency
 
Kết luận một câu

FID-008 hiện đã đủ tốt để bắt đầu code, nhưng trước khi khóa tôi sẽ sửa 2 tiêu chí fallback (area-only và angle-only), vì chính long scratch của LineVue là loại đối tượng có xác suất cao bị loại nhầm bởi hai luật này. Nếu sửa ba điểm trên, FID-008 sẽ là nền tảng rất vững cho EXP-030 và cho phép trả lời một câu hỏi cực kỳ quan trọng: SAM3 có thực sự mang lại giá trị vượt quá các phép xử lý hình học đơn giản hay không.