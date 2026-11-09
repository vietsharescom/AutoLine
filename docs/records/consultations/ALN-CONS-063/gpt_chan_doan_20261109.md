Tôi nghĩ nên dừng hướng “thêm dữ liệu rồi train lại toàn bộ”. EXP-051 đã cho thấy bỏ L01 không giải quyết được vấn đề; cả nhánh có L01 lẫn không L01 đều chưa vượt p23. Tiếp tục đổi tập train mà vẫn giữ nguyên gate 0,3 và cách đánh giá hiện tại sẽ khó xác định nguyên nhân.

Một điểm quan trọng: kết quả EXP-051 không chứng minh p23 có năng lực phát hiện tốt hơn ở mọi mặt. Trên Q4, p23ak có R@0,3 và R tâm thấp hơn một chút so với p23 ở pipeline B0, nhưng chi phí thao tác trung bình cao hơn. Vì tiêu chí chính là thao tác người/ảnh, quyết định giữ p23 hiện tại là hợp lý. README(9).md

1. Tôi thấy hướng cần kiểm tra trước tiên: gate 0,3 có còn phù hợp với model mới không?
Đây là giả thuyết đáng ưu tiên vì có một dấu hiệu xuyên suốt:
- EXP-049: thêm L01, thao tác tăng từ 4,19 lên 4,89.
- EXP-050: thêm vùng âm khó, giảm xuống 4,71 nhưng vẫn kém p23.
- EXP-051: bỏ L01, vẫn 4,82.
- Cả ba lượt đều dùng công thức train gần như giống nhau và vẫn giữ gate 0,3. README(9).md
Điều này chưa chứng minh gate là nguyên nhân. Nhưng nó khiến việc train thêm một lượt nữa với gate cũ trở nên không hợp lý.
Biện pháp A — Thử lại gate bằng dự đoán đã lưu, không train
Đây là bước tôi ưu tiên nhất vì có thể làm hoàn toàn offline.

Cách làm:
1. Lấy prediction đã lưu của p23, p33, p33ak, p23ak.
2. Chạy lại pipeline B0 với các gate khác nhau, chẳng hạn 0,10 / 0,15 / 0,20 / 0,25 / 0,30 / 0,35 / 0,40.
3. Giữ nguyên top 7, U2, mask và các bước merge; chỉ thay gate.
4. Đo lại thao tác/ảnh, P@0,3, R@0,3, R tâm và số box bị loại ở từng bước.
5. So sánh theo từng ảnh và từng seed, không chỉ so trung bình.
Nhưng cần kiểm tra một điều trước: gate có thực sự tác động đến kết quả không? Nếu top 7 đã loại phần lớn box trước khi gate tạo khác biệt, quét gate sẽ không giải quyết được vấn đề. Vì vậy cần ghi rõ số box còn lại sau gate và sau top 7.

Ưu tiên 1
 Không cần train, không cần GPU, không sửa model đang chạy.
2. Biện pháp B — Kiểm tra lại 12 box máy Andy xác nhận
EXP-051 vẫn có một điểm chưa tách được: 12 box vet_chua_ve được Andy xác nhận có nguồn gốc từ box máy, không phải toàn bộ do Andy vẽ từ đầu. Báo cáo cũng ghi nhận chúng có thể khác về kích thước so với box Andy vẽ. README(9).md


Tôi không đề nghị xóa 12 box này ngay. Nên kiểm tra chúng trước:
- Kích thước box theo chiều rộng sợi cáp.
- Tỷ lệ chiều dài/rộng của box.
- Mức độ ôm sát vết so với box Andy tự vẽ.
- Box có chứa nhiều vết hoặc chỉ một phần vết không.
- Quy ước vẽ có nhất quán với pilot không.
Sau đó chia thành ba nhóm: đúng quy ước, cần chỉnh hình học, chưa chắc chắn. Chỉ nhóm đầu tiên nên được đưa thẳng vào tập train.

Lý do: nếu 12 box có kiểu hình học khác với 76 box pilot, model có thể học hai cách biểu diễn cùng một loại lỗi. Đây là giả thuyết cần kiểm chứng bằng audit, chưa phải kết luận đã được chứng minh.
3. Biện pháp C — Tách ảnh hưởng của âm khó khỏi ảnh hưởng của 12 box
EXP-051 chưa tách riêng hai yếu tố này: model vừa học thêm 12 box xác nhận, vừa học 51 ô âm khó. Vì vậy kết quả 4,82 chưa cho biết yếu tố nào có lợi hoặc gây hại.

Có thể làm một thử nghiệm nhỏ hơn, có kiểm soát:
Nhánh	Dữ liệu	Câu hỏi
A	Pilot gốc	Mốc đối chứng
B	Pilot + 12 box Andy xác nhận	12 box bổ sung có làm thay đổi chất lượng không?
C	Pilot + âm khó	Âm khó có giúp giảm rác không?
D	Pilot + 12 box + âm khó	Có tương tác giữa hai nguồn không?

Dùng cùng cấu hình, cùng các seed và cùng pipeline đánh giá. So sánh theo từng seed và từng ảnh.

Lưu ý: đây là thiết kế đề xuất, chưa phải thí nghiệm đã được duyệt. Nếu chi phí train là vấn đề, chỉ chạy audit dữ liệu và kiểm tra gate trước; chưa cần chạy cả bốn nhánh.
4. Biện pháp D — Tách lỗi detector khỏi lỗi merge
Một box có thể được detector dự đoán đúng nhưng bị pipeline B0 loại hoặc gộp sai. Nếu chỉ nhìn thao tác cuối cùng, ta không biết model hay hậu xử lý gây ra vấn đề.

Nên đo riêng:
- Box đúng trước gate.
- Box bị gate loại.
- Box bị top 7 loại.
- Box bị U2 loại.
- Box bị mask loại.
- Box còn lại nhưng cần kéo, xóa hoặc thêm khi người duyệt.
Điều này đặc biệt đáng làm vì EXP-046 đã xây dựng cơ chế truy vết nguồn box và lý do loại. Không nên vội train thêm nếu chưa biết lỗi đang nằm ở detector hay ở pipeline hậu xử lý. Pasted markdown(1).md

5. Biện pháp E — Đánh giá trên video độc lập trước khi chọn model mới
Một hạn chế lớn của EXP-049 đến EXP-051 là Q4 cùng video với dữ liệu train. Báo cáo EXP-051 cũng ghi rõ Q4 chỉ có giá trị định hướng. README(9).md


Do đó, chênh lệch 4,82 và 4,19 chưa đủ để khẳng định model mới kém trên mọi video. Nhưng cũng không có cơ sở để thay p23.

Cần một tập video độc lập có box người xác nhận. _14 từng được đề xuất làm ứng viên, nhưng phải chọn ảnh, kiểm tra vùng chưa gán nhãn, hoàn tất box ground truth và khóa tập đánh giá trước khi dùng. Không được lấy kết quả trên tập này để chỉnh gate rồi lại tuyên bố đó là đánh giá độc lập.

6. Thứ tự tôi đề nghị thực hiện
Giai đoạn 1 — Không train
Nên làm trước

1. Replay prediction để kiểm tra gate 0,3.
2. Đo mức ảnh hưởng của top 7 và U2.
3. Audit hình học 12 box Andy xác nhận.
   
   Giai đoạn 2 — Thử nghiệm có kiểm soát
   Chờ kết quả GĐ 1
4. Nếu gate là vấn đề: kiểm tra pipeline với gate phù hợp cho model mới, không train lại.
5. Nếu 12 box có vấn đề: thử nhánh A/B/C/D để tách nguồn ảnh hưởng.
   
   Giai đoạn 3 — Xác nhận
   Chưa thực hiện
6. Khóa tập video độc lập có box người xác nhận.
7. So sánh p23 với ứng viên mới đúng một lần trên tập khóa.

7. Tôi muốn chốt một quyết định trước khi viết kế hoạch thử nghiệm mới
Theo tôi, không nên duyệt EXP-052 train ngay. Nên làm một bước chẩn đoán offline trước để tránh tốn thêm ba seed mà vẫn không biết nguyên nhân.
Bạn muốn ưu tiên hướng nào?

A — Kiểm tra gate 0,3 và replay pipeline trước (khuyến nghị)

B — Audit 12 box máy Andy xác nhận trước

C — Thiết kế thử nghiệm tách 12 box và âm khó

D — Làm cả A và B trước, sau đó mới quyết định có train hay không


Phạm vi cho phép

Chỉ phân tích và lập thiết kế, chưa chạy code

Cho phép chạy phân tích offline trên prediction đã lưu, không train/GPU

Chốt hướng tiếp theo
Dù chọn hướng nào, p23 vẫn là model vận hành hiện tại. Không thay production, không sửa nhãn gốc, không train thêm và không đổi cấu hình vận hành nếu chưa có quyết định riêng.