Đây là thử nghiệm phù hợp để kiểm tra GPT Zero-shot có thực sự giúp ích cho việc gọi tên defect trong Stage 1 hay không.

Tôi xác định phạm vi duyệt như sau:

1. Mục tiêu EXP-134

Kiểm tra ba câu hỏi:

GPT có gọi đúng lớp trên 7 box nháp B không?
Thêm số đo đặc tính pixel và Specification có giúp GPT gọi đúng hơn không?
GPT có nhận ra box rác là NON_DEFECT không?

Đây là thử nghiệm GPT hỗ trợ phân loại, không phải train model và không phải thử nghiệm detector.

2. Tôi đồng ý giữ hai nhánh A0/A1
Nhánh	Đầu vào GPT
A0	Ảnh + box đánh số + Class Card
A1	A0 + Feature Card và số đo pixel

Cả hai dùng cùng 53 ảnh để so sánh công bằng.

Điểm quan trọng nhất là:

A1 phải chứng minh có giá trị tăng thêm so với A0.

Không chỉ chứng minh GPT có thể gọi tên lỗi.

3. Những kết quả cần đặc biệt quan tâm
Lớp	Kết quả hiện có	Mục tiêu
Scratch	DINO F1 0,85	GPT có đạt độ tin cậy tương đương?
Deposit	DINO F1 0,70	Có cải thiện không?
Abrasion	DINO F1 0,49	Có phân biệt tốt hơn scratch không?

Tôi đặc biệt quan tâm đến:

Plain Text
Scratch ↔ Abrasion
Deposit ↔ Dirt/Mold
Crushed ↔ Gouge/Nick
 

Đây là những ranh giới ảnh hưởng trực tiếp đến Specification.

4. Điều kiện trước khi chạy

Tôi giữ bốn yêu cầu:

Khóa prompt A0/A1 và hash trước khi chạy.
Ghi model ID và phiên bản GPT.
Chạy thử 2 ảnh để đo token và chi phí thực tế.
Chỉ chạy toàn bộ khi chi phí dự kiến nằm trong ngân sách Andy duyệt.

Trần chi phí: 5 USD. Chạm trần phải dừng.

5. Điều tôi chưa duyệt

EXP-134 chưa được phép:

Tự động đổi lớp trong CVAT.
Tự động xóa box.
Bật PREFILL cho tất cả lớp.
Thay đổi stage1_nhap.yaml.
Đưa kết quả GPT vào training data mà chưa có người xác nhận.

Kết quả chỉ dùng để quyết định lớp nào có thể được gợi ý hoặc PREFILL thử nghiệm ở T20.

6. Sau EXP-134, quyết định theo kết quả
Kết quả	Hành động
Scratch đạt	Đề xuất PREFILL scratch có kiểm soát
Deposit đạt	Thử PREFILL deposit
Abrasion không đạt	Tiếp tục nghiên cứu Specification
A1 tốt hơn A0	Ưu tiên tích hợp Feature Engine
A1 không hơn A0	Chưa đầu tư thêm đặc tính vào GPT
NON_DEFECT tốt	Thử hỗ trợ ẩn box, vẫn giữ candidate
Quyết định cuối

APPROVE EXP-134 v0.1.

Tôi muốn nhấn mạnh ý nghĩa chiến lược của thử nghiệm này:

AutoLine đang kiểm tra liệu kiến thức kỹ thuật đo từ pixel có thể giúp GPT hiểu và gọi tên defect chính xác hơn hay không.

Nếu A1 thắng A0, đó là bằng chứng quan trọng ủng hộ kiến trúc Andy:

Ảnh + Technical Specification + VLM → Classification có cơ sở kỹ thuật.

Nếu không thắng, chúng ta vẫn biết được giới hạn của GPT, thay vì tiếp tục đầu tư vào một giả thuyết chưa được kiểm chứng.