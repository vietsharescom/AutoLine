Đánh giá tổng thể: FID-007 khá tốt (8.5–9/10), đủ chặt để khóa ontology trước khi ALN-031 bắt đầu, nhưng vẫn còn 3 điểm tôi sẽ sửa trước khi APPROVED.

Điểm mạnh
1. Chốt đúng vấn đề CA-067

Tôi hoàn toàn đồng ý với tư tưởng:

Plain Text
Class first
Annotation later

Thay vì:

Plain Text
Vẽ trước
Đổi ontology sau

CA-067 đã chứng minh chuyện này cực đắt.

Nên:

Plain Text
FID-007 APPROVED
↓
ALN-031

là đúng.

2. Một nguồn chân lý (single source of truth)

Rất thích phần:

Plain Text
configs/projects/autoline.project.yaml
 
classes:

là nguồn duy nhất.

Tức là:

Plain Text
CVAT
Evaluation
Training
Reports

đều đọc cùng một cấu hình.

Đây là hướng đúng.

3. Không tạo lớp AutoLine riêng

Giữ:

Plain Text
broken strand
welded strand
bent strand
long scratch
crushed
spaced strand
deposit

đúng Hydro.

Tôi đồng ý.

Việc tạo:

Plain Text
overheating
other
surface_dirt
...

ở giai đoạn này chỉ làm tăng ambiguity.

4. Tách lớp và mức

Tôi đánh giá đây là quyết định đúng nhất của tài liệu.

Plain Text
Train:
class only
 
Keep metadata:
severity

Vì Hydro đã cho thấy:

Plain Text
severity

rất không ổn định giữa các pass và frame.

Điểm cần chỉnh
1. V2 "ngoài 7 lớp = không vẽ"

Tôi sẽ sửa câu chữ.

Hiện tại:

Plain Text
Ảnh chỉ có mold
→ không lỗi

có thể bị hiểu sai.

Tôi sẽ đổi thành:

Plain Text
Không phải đối tượng mục tiêu của AutoLine.
Không được gán nhãn.
Không được dùng làm positive sample.

Không nên viết:

Plain Text
không lỗi

vì về mặt kỹ thuật:

Plain Text
mold
corrosion
discoloration

vẫn có thể là hiện tượng thật.

Chỉ là:

Plain Text
ngoài phạm vi ontology.
2. V5 "mức theo ảnh đó"

Đúng.

Nhưng nên ghi thêm:

Plain Text
Severity là thuộc tính frame-level.
Không suy diễn severity của toàn defect/group.

Bởi EXP-010 đã chứng minh:

Plain Text
A01
A02
A03

cùng anomaly group có thể nhìn rất khác nhau.

Nếu không ghi rõ thì sau này người dùng sẽ nhầm:

Plain Text
group severity

với:

Plain Text
frame severity.
 
3. Thiếu quy tắc multi-box overlap

Hiện có:

Plain Text
Một box = một lớp.

Tốt.

Nhưng tôi chưa thấy:

Trường hợp
Plain Text
broken strand

nằm ngay trong:

Plain Text
spaced strand

Hydro có nhiều anomaly group đa nhãn.

Tôi sẽ thêm một dòng:

Plain Text
Các box khác lớp được phép chồng lấn.
Không ép gộp thành một box.

Nếu không sau này annotator sẽ tự xử theo cảm tính.

Điều tôi đặc biệt thích
48 exemplar images

Mục 3.5.

Tôi nghĩ đây là ROI cao nhất trong toàn FID.

Với một annotator:

Plain Text
Andy

thì:

Plain Text
3 ví dụ/lớp/mức

có giá trị hơn rất nhiều so với:

Plain Text
định nghĩa bằng chữ.

Tôi sẽ làm cái này trước cả CVAT.

Rủi ro tôi còn thấy
Welded strand

Từ EXP-010:

Plain Text
17 groups

và:

Plain Text
15 multi-class groups

Nghĩa là welded gần như không bao giờ đứng riêng.

Đây là lớp dễ bị gán sai nhất.

Tôi sẽ đưa nó vào:

Plain Text
High Review Priority Class

trong guideline.

Tôi sẽ thêm 2 tiêu chí đạt
T6
Plain Text
48 exemplar crops generated
and reviewed
T7

Một bài kiểm tra nhỏ:

Plain Text
20 random Hydro boxes

Andy đọc guideline.

So với:

Plain Text
Hydro original labels

Đo:

Plain Text
Agreement %
 

Không cần cao.

Chỉ để phát hiện:

Plain Text
Hiểu sai định nghĩa lớp.

trước khi bắt đầu ALN-031.

Kết luận

Tôi sẽ:

Plain Text
APPROVE FID-007

sau khi thêm:

Làm rõ V2 (ngoài ontology ≠ không lỗi).
Ghi severity là frame-level.
Cho phép box khác lớp chồng lấn.
Bắt buộc tạo bộ 48 exemplar images.

Nếu sửa bốn điểm đó, tôi đánh giá:

Plain Text
FID-007 = 9.5/10

và đủ tốt để khóa ontology trước khi Andy bắt đầu vẽ dataset LineVue.