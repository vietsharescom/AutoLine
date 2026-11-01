Phần chưa làm

Đây mới là thứ quan trọng.

Bạn có ghi rõ:

Plain Text
ALN-124

chưa làm.

Bao gồm:

Chuẩn cỡ sợi
Plain Text
strand width normalization

Đây là phần F10 sau này phụ thuộc.

Nếu chưa có thì:

Plain Text
K21

mới chỉ là số đo tương đối.

Ánh xạ crop ↔ gốc

Đây là hạng mục rất quan trọng cho:

Plain Text
GPT
SAM
CVAT

Nếu chưa có:

Plain Text
bbox crop
 

chưa thể đưa về ảnh gốc một cách kiểm toán được.

3 cờ vàng tôi thấy
Cờ vàng số 1

Claude tự đặt ngưỡng

Bạn ghi:

Plain Text
khoảng cách sợi chìa
vùng quanh thước
tỉ lệ thân cáp

được tự chọn.

Đây chưa phải lỗi.

Nhưng hiện các ngưỡng này là:

Plain Text
engineering heuristic

chưa phải:

Plain Text
measurement-backed

nên T6 audit 60 ảnh là rất quan trọng.

Cờ vàng số 2

212/212 PASS

Nghe rất đẹp nhưng hơi bất thường.

Tôi sẽ hỏi:

Plain Text
PASS rate thật sự của cả Hydro
có thể là 100% không?

Nếu toàn bộ 4798 ảnh sau này vẫn:

Plain Text
4798 PASS

thì nên kiểm tra lại tiêu chí PASS.

Cờ vàng số 3

Hàng pixel đen ở mép trên

Hiện tại:

Plain Text
giữ nguyên

vì thuộc vùng không chắc.

Tôi đồng ý.

Không nên sửa âm thầm.

Nên để:

Plain Text
known artifact

và theo dõi trong audit.

Quyết định quan trọng nhất đang chờ Andy

Thực ra chỉ còn 1 quyết định kỹ thuật lớn:

Cho chạy toàn bộ 4.798 ảnh Hydro hay chưa?

Theo tôi:

Nên chạy.

Lý do:

Hiện mọi số liệu mới dựa trên:

Plain Text
212 ảnh
≈ 4.4%

dataset.

Trong khi:

Plain Text
T1
T2c
T2d
T6

đều cần thống kê toàn bộ Hydro.

Nếu không chạy 4.798 ảnh:

Plain Text
ALN-036

vẫn ở trạng thái:

Plain Text
implementation complete
validation incomplete

chứ chưa thể đóng.

Kết luận

Đánh giá của tôi:

Plain Text
ALN-036
Code v1.2: ~90-95% hoàn thành.
Hạ tầng test: tốt.
Leakage: chưa thấy dấu hiệu đáng lo.
Chưa hoàn thành phần:
chuẩn cỡ sợi
ánh xạ crop ↔ gốc
Chưa hoàn thành validation:
chạy toàn bộ 4.798 ảnh
audit 60 ảnh (T6)

Nói ngắn gọn:

Đây là một mốc kỹ thuật tốt. Nhưng về quản lý dự án, ALN-036 nên được ghi trạng thái "Code Complete, Validation Pending" thay vì "Done", cho tới khi chạy toàn bộ Hydro và hoàn tất audit T6.