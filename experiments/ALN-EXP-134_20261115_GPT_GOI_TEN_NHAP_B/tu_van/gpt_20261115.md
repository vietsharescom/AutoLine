Phán quyết rà soát ALN-EXP-134 v0.1
Duyệt mục tiêu và thiết kế thí nghiệm
 Chưa duyệt GO chạy GPT API có trả phí


Tôi đã đọc README ALN-EXP-134 v0.1. Tôi đồng ý đây là thí nghiệm cần làm: kiểm tra GPT có gọi đúng lớp trên 7 box nháp B thực tế của Stage 1 hay không, và số đo đặc tính có giúp tăng độ chính xác so với chỉ ảnh + class card hay không. README(20261115-211922).md


Nhưng có một điểm chặn quan trọng: README hiện thiết kế adapter OpenAI T28c, dự kiến 106 request và ngân sách tối đa 5 USD. Điều này xung đột với ràng buộc QĐ201 về không dùng GPT API trả phí. QĐ89 về việc gửi ảnh trước đây không tự động thay thế hoặc hủy giới hạn QĐ201.

Vì vậy, tôi không thể phê duyệt chạy API trả phí theo README hiện tại.
1. Các phần tôi duyệt giữ nguyên
Hạng mục	Phán quyết
Dùng box nháp B thật, không dùng box Andy làm đầu vào	Duyệt
7 box hiện trên mỗi ảnh, giữ nguyên box rác	Duyệt
So sánh A0 và A1 trên cùng ảnh, cùng box	Duyệt
A0 = ảnh + box đánh số + class card	Duyệt
A1 = A0 + số đo và đặc tả từng box	Duyệt
GPT không vẽ lại box, không tự xóa box	Duyệt
NON_DEFECT và UNCERTAIN là đầu ra riêng	Duyệt
Báo cáo theo từng lớp và ma trận nhầm	Duyệt
Không train model	Duyệt

Đặc biệt, tôi đồng ý với việc thử A1 nhưng không được gọi các số đo MEASURED/DESCRIPTIVE_ONLY là đặc tính đã VALIDATED. GPT nhận được số đo không có nghĩa số đo đó đã đủ quyền kết luận lớp.
2. Bốn điểm cần sửa trước khi thực hiện
P0 — Chi phí và phương thức gọi GPT
README ghi:
- 53 ảnh × 2 nhánh = 106 request.
- Ước tính không quá 3 USD.
- Trần 5 USD.
- Adapter OpenAI T28c.
Đây là phương thức gọi API trả phí, nên chưa thể chạy theo QĐ201.

Tôi đề nghị ghi rõ:
- EXECUTION_STATUS = BLOCKED_QD201.
- Không gửi request thật.
- Có thể hoàn thiện adapter giả, prompt, schema, ghép box và toàn bộ pipeline offline.
- Chỉ mở lại phần API khi có quyết định mới của người có thẩm quyền cho phép ngoại lệ hoặc thay đổi QĐ201.
Không được hiểu việc duyệt thiết kế là duyệt ngân sách 5 USD.
P0 — Ghép box nháp B với box Andy
README dùng IoU ≥ 0,3 để xác định box nháp B trúng vết Andy.

Cần bắt buộc dùng ghép 1:1 tối đa số cặp hợp lệ, không để một box máy ghép với nhiều defect GT hoặc một defect GT ghép với nhiều box máy rồi tính trùng.

Báo riêng:
- MATCHED: box máy ghép được với một defect Andy.
- UNMATCHED_PROPOSAL: box máy không ghép được.
- UNMATCHED_GT: defect Andy không có box máy tương ứng.
UNMATCHED_PROPOSAL mới là nhóm đưa vào Q3 NON_DEFECT, còn UNMATCHED_GT là defect bị detector bỏ sót, không phải box rác.

Phải giữ lineage từ box nháp B tới GT Andy để truy vết từng trường hợp.
P1 — T11 và Q4 không có cùng chất lượng nhãn tham chiếu
T11 và Q4 không nên gộp thành một mẫu đồng nhất.
- T11: 23 ảnh, 76 defect, có nhãn lớp Andy.
- Q4: 30 ảnh, 55 defect, Andy vẽ mù nhưng có giới hạn về nhãn lớp theo taxonomy Hydro cũ.
- Q4 chỉ dùng Q3 nếu không có lớp tham chiếu đủ điều kiện cho Q1/Q2.
Báo cáo phải có hai phần riêng:
1. Q1/Q2 trên các box có nhãn lớp Andy đủ điều kiện.
2. Q3 trên box rác, tách theo nguồn ảnh và lịch sử nhãn.
Không dùng kết quả Q3 trên Q4 để bù thiếu positive của Q1/Q2.
P1 — Thiết kế A0/A1 phải giữ tính so sánh
Tôi đồng ý A0/A1 chạy trên cùng 53 ảnh. Nhưng cần khóa thêm:
- Model ID và phiên bản cụ thể.
- Prompt A0/A1 và class card.
- Ảnh đầu vào, box ID, thứ tự box.
- Feature Card của từng box và trạng thái hiệu lực.
- Cấu hình sinh, schema, thời điểm chạy.
- Raw request/response và lỗi schema.
A0/A1 là hai điều kiện của cùng một model, không phải hai người đánh giá độc lập. Kết quả McNemar là so sánh ghép cặp, không được diễn giải như hai nguồn xác nhận độc lập.

Nếu một số đo là DESCRIPTIVE_ONLY, phải ghi trạng thái đó ngay cạnh số đo trong Feature Card. Không để GPT hiểu nó là ngưỡng kỹ thuật đã được chứng minh.
3. Tôi giữ nguyên tiêu chí đánh giá, nhưng giới hạn cách diễn giải
Tiêu chí trong README	Đánh giá
n ≥ 15, accuracy ≥ 0,80, cận dưới Wilson ≥ 0,65 cho một lớp	Dùng làm ngưỡng sàng lọc pilot, không phải chứng nhận production
Tổng accuracy ≥ 0,70	Chỉ là tín hiệu cho phép đề xuất thí nghiệm công người tiếp theo
A1 − A0 ≥ 0,10 và McNemar p < 0,05	Có thể dùng làm tín hiệu A1 có ích; phải xem cả độ lớn hiệu ứng và KTC
NON_DEFECT trên box rác	Báo riêng tỷ lệ bắt đúng và tỷ lệ xóa nhầm defect
Thao tác ước tính	Không thay thế thời gian người thật đo ở T20

Một điều tôi muốn nhấn mạnh: GPT nói NON_DEFECT trên box rác là hữu ích, nhưng GPT nói nhầm NON_DEFECT trên box trúng defect là nguy hiểm hơn nhiều. Không được dùng tỷ lệ bắt box rác để che khuất tỷ lệ xóa nhầm defect.

Trong EXP-134, NON_DEFECT chỉ là gợi ý cho Andy ẩn box sau khi xác nhận, không phải lệnh xóa.
4. Phán quyết và điều kiện tiếp theo
ALN-EXP-134 v0.1
Mục tiêu nghiên cứu
Duyệt

Thiết kế A0/A1
Duyệt có điều kiện

Ghép box và đánh giá
Bổ sung 1:1

Adapter giả / pipeline offline
Có thể thực hiện

GPT API thật, 106 request
BLOCKED QĐ201

Chi ngân sách 5 USD
Chưa duyệt


Kết luận: Duyệt hướng EXP-134, chưa duyệt thực thi phần gọi GPT trả phí.

Nội dung quyết định đề xuất ghi vào sổ
ALN-EXP-134 v0.1: duyệt mục tiêu và thiết kế so sánh A0/A1 trên box nháp B. Yêu cầu bổ sung ghép box–GT 1:1, tách rõ T11/Q4 và khóa lineage, prompt, model, Feature Card. Cho phép chuẩn bị và kiểm thử pipeline offline bằng adapter giả. Chưa duyệt GPT API có trả phí hoặc ngân sách 5 USD do ràng buộc QĐ201. Muốn chạy request thật phải trình quyết định riêng. Không tự xóa box, không thay đổi GT và không dùng kết quả pilot để tuyên bố lớp đã đạt production.

Điểm quan trọng: EXP-134 không phải thí nghiệm xem GPT có thể thay Andy hay không. Nó đo GPT có thể giảm công gọi lớp của Andy trên những box nháp B thực tế hay không, và liệu số đo đặc tính có giúp ích thêm hay không. Đây là câu hỏi đúng của Stage 1.