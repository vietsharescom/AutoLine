D:\AutoLine\docs\records\Andy_Note\GPT.mdTôi đã bổ sung kết quả ALN-EXP-064 v1.0 vào đánh giá ALN-RPT-035. Kết quả này làm thay đổi thứ tự ưu tiên của kế hoạch cải tiến: không nên tiếp tục ưu tiên phóng box hoặc chuẩn hóa kích thước box một cách tổng quát. Đòn bẩy lớn nhất được xác định hiện nay là nối lại các mảnh box mà RF-DETR đã phát hiện trên cùng một vết dài.

Đây là phát hiện quan trọng hơn một thử nghiệm giảm threshold thông thường, vì nó chỉ ra nguyên nhân cụ thể khiến máy đặt box đúng vùng nhưng vẫn bị tính sai IoU.
1. Phát hiện mới từ EXP-064
EXP-064 — DONE, đạt về chẩn đoán
62%
Các trường hợp Q4 đặt đúng vị trí nhưng trượt IoU 0.3 là do máy chia một vết dài thành nhiều box nhỏ.

- Trung bình 3.75 box máy cho một vết người vẽ trên Q4.
- Có vết bị chia thành 6–9 mảnh.
- Nguyên nhân box máy ngắn hơn một nửa chỉ chiếm 29%.
- Lỗi do người vẽ box quá to chỉ chiếm 1.5%.

Điều này điều chỉnh lại nhận định trước trong RPT-035:
- Không phải vấn đề chính là người vẽ GT quá rộng.
- Không phải giải pháp chính là phóng to tất cả box máy.
- Vấn đề nổi bật là model phát hiện các đoạn của một defect dài nhưng chưa kết hợp chúng thành một box tương ứng với cách con người vẽ.
EXP-064 còn cho thấy phóng box đồng loạt ×1.25 gần như không có tác dụng: Q4 chỉ giảm khoảng 0.07 thao tác/ảnh, khoảng tin cậy chứa 0. Vì vậy, không nên dành EXP tiếp theo để thử nhiều hệ số phóng box. ALN-EXP-064_BAO_CAO_v1.0.docx

2. Mức cải thiện có thể đạt được
Chỉ số	B0 hiện tại	T2 — gộp mảnh theo đáp án	Thay đổi
Pilot thao tác/ảnh	4.63	4.07	−12%
Pilot P@0.3	0.328	0.392	Tăng
Pilot recall tâm	0.737	0.704	Giảm
Q4 thao tác/ảnh	4.19	2.83	−32%
Q4 P@0.3	0.159	0.318	Gấp đôi
Q4 recall tâm	0.770	0.733	Giảm

Cảnh báo quan trọng: T2 sử dụng đáp án để biết những box nào thuộc cùng một defect. Đây là mức trần chẩn đoán, không phải kết quả của một thuật toán có thể triển khai ngay. Thuật toán gộp thực tế chắc chắn có thể đạt thấp hơn.

Nhưng kết quả đủ mạnh để xác định một hướng nghiên cứu mới: xây dựng thuật toán gộp mảnh dựa trên hình học và vị trí của box máy, không dựa vào GT.
ALN-EXP-064_BAO_CAO_v1.0.docx

3. Báo cáo kế hoạch cải tiến tổng thể sau khi bổ sung EXP-064
AUTOLINE — KẾ HOẠCH CẢI TIẾN LỚN TIẾP THEO
Cập nhật sau ALN-RPT-035 v1.3 và ALN-EXP-064 v1.0

Ngày: 09/11/2026
Trạng thái: Đề xuất kế hoạch — chờ Andy phê duyệt
Mục tiêu: Nâng chất lượng bản nháp defect, giảm thao tác và chứng minh hiệu quả trên video chưa từng sử dụng.

I. KẾT LUẬN ĐIỀU HÀNH
AutoLine đã đạt được cải thiện đáng kể từ U2 ban đầu đến B0:
- Pilot: thao tác giảm từ 6.93 xuống 4.63/ảnh.
- Q4: thao tác giảm từ 5.91 xuống 4.19/ảnh.
- Precision @IoU 0.3 tăng trên cả Pilot và Q4.
- S3 giảm thêm khoảng 4–5% thao tác so với B0 nhưng chưa đủ bằng chứng để thay thế baseline.
ALN-EXP-064 phát hiện một nguyên nhân quan trọng chưa được giải quyết: RF-DETR chia một defect dài thành nhiều box nhỏ. Trên Q4, 62% trường hợp đặt đúng chỗ nhưng trượt IoU 0.3 thuộc nhóm bị chia mảnh; trung bình 3.75 box máy cho một defect người vẽ.

Nếu gộp đúng các mảnh, mức trần chẩn đoán cho thấy:
- Q4 thao tác có thể giảm từ 4.19 xuống 2.83/ảnh.
- Q4 precision @0.3 có thể tăng từ 0.159 lên 0.318.
- Pilot thao tác có thể giảm từ 4.63 xuống 4.07/ảnh.
Đây là mức trần sử dụng đáp án, chưa phải hiệu quả thực tế có thể đạt.

Kết luận chiến lược:

Không tiếp tục mở rộng các rule lọc rác hoặc phóng box hàng loạt. Ưu tiên tiếp theo là phát triển thuật toán nối các mảnh box của cùng một defect dài, sau đó mới tiếp tục nhánh cải thiện scoring của detector và xác nhận trên video mới.
II. BASELINE VÀ NGUYÊN TẮC KHÔNG THAY ĐỔI
Giữ nguyên:
- Checkpoint: p23_hydro1_s0.
- Pipeline: B0 — stage1_nhap.yaml.
- S3 là ứng viên, chưa thay B0.
- Không sử dụng E3 để training.
- Q4 chỉ dùng chẩn đoán, không dùng để liên tục tối ưu threshold.
- Không gọi GPT API mới.
- Không thuê GPU, chi phí 0 USD.
- Chỉ chạy EXP khi README được Andy phê duyệt.
- Mọi EXP phải báo cả kết quả so với B0 và kết quả cộng dồn so với U2 ban đầu.
Không đổi checkpoint vận hành trong khi đang phát triển thuật toán gộp mảnh.
III. KẾ HOẠCH LỚN GỒM 5 CHƯƠNG TRÌNH
CHƯƠNG TRÌNH 1 — GỘP CÁC MẢNH BOX CÙNG MỘT DEFECT DÀI
Ưu tiên P0 — Việc đầu tiên cần thực hiện

Giả thuyết:

RF-DETR đã phát hiện nhiều đoạn của một vết dài nhưng mỗi đoạn được xuất thành một box riêng. Có thể nối những box thẳng hàng, gần nhau, cùng nằm trên hướng của một defect dài thành một box duy nhất.

Thiết kế:
1. Đọc danh sách box RF sau B0.
2. Xác định các box có khả năng thuộc cùng một vết dài.
3. Tính khoảng cách khe giữa các box theo bề rộng sợi cáp.
4. Đo độ thẳng hàng, độ lệch ngang, hướng và mức chồng lấn.
5. Thử các mức khe nối khác nhau, chọn trên Pilot.
6. Đánh giá Q4 một lần theo phương án đã khóa.
7. Kiểm tra các trường hợp hai defect gần nhau bị nối nhầm.
Không dùng đáp án GT trong thuật toán. GT chỉ dùng để đánh giá sau khi thuật toán tạo kết quả.

Chỉ số bắt buộc:
- Số box máy trước và sau gộp.
- Số box gộp đúng.
- Số defect riêng bị nối nhầm.
- Precision @0.3.
- Recall @0.3.
- Recall theo tâm.
- Số thao tác/ảnh.
- Số thao tác xóa, kéo sửa và vẽ thêm.
- Kết quả từng seed và theo video.
Mục tiêu phát triển đề xuất:
- Giảm rõ rệt số box thừa trên các vết dài.
- Q4 tiến gần mức 2.83 thao tác/ảnh của T2 nhưng không lấy đó làm cam kết.
- Không làm recall theo tâm suy giảm đáng kể so với B0.
- Không nối nhầm hai defect độc lập.
Điều kiện dừng: Nếu thuật toán giảm thao tác nhưng thường xuyên nối hai defect riêng hoặc làm mất defect, không đưa vào pipeline.
CHƯƠNG TRÌNH 2 — NÂNG KHẢ NĂNG SCORING CỦA RF-DETR
Ưu tiên P1 — Sau khi có kết quả chẩn đoán và gộp mảnh

Giả thuyết từ RPT-035:

RF-DETR có box trên một số defect thật nhưng score dưới 0.10; nhóm crushed chiếm tỷ lệ đáng kể. Nguyên nhân có thể liên quan nhãn cũ, định nghĩa crushed thay đổi và các defect chưa được vẽ.

Thiết kế:
- Dùng p23 làm model gốc.
- Sửa nhãn theo QĐ 138.
- Bổ sung các defect thiếu đã được Andy xác nhận.
- Không đưa E2, E3, Q4 hoặc các tập bị cấm vào training.
- Giữ công thức training như p23 để chỉ kiểm tra một giả thuyết.
- Đánh giá raw detector trước hậu xử lý và kết quả qua B0.
Chỉ số:
- Score của RF trên 18 defect EXP-060.
- Precision tại cùng recall.
- Recall tại cùng số thao tác.
- Recall theo lớp.
- Precision theo lớp.
- Số box rác được thêm.
- Kết quả riêng từng seed.
Không đánh giá model chỉ bằng việc score tăng. Model chỉ thực sự tốt hơn khi defect thật được xếp hạng cao hơn vùng không phải defect.
CHƯƠNG TRÌNH 3 — TỐI ƯU PIPELINE CÓ KIỂM SOÁT
Chỉ thực hiện sau khi đã có kết quả từ Chương trình 1 và 2.

Các hướng:
- Kiểm tra box threshold thay image gate.
- Sửa điều kiện gộp vết dài để không nối hai defect riêng biệt.
- Giữ top-7 và lọc dải cáp làm baseline đối chứng.
- Không bổ sung các filter DINOv2 hoặc filter hình học đã không chứng minh được hiệu quả.
Mỗi EXP chỉ thay đổi một thành phần.

Không lựa chọn threshold trên Q4. Mọi mức threshold phải được xác định theo phương pháp đã duyệt trên dữ liệu phát triển.
CHƯƠNG TRÌNH 4 — HARD NEGATIVES VÀ VÙNG DEFECT PHỨC TẠP
Thu thập các ví dụ đã được người xác nhận:
- Dirt / vết bẩn.
- Shadow / bóng.
- Hardware / bu-lông, kẹp và phụ kiện.
- Reflection / phản xạ ánh sáng.
- Background / nền.
- Defect thật nhỏ, mờ và khó nhận diện.
- Vùng nhiều defect gần nhau hoặc chồng lấn.
Không tự động coi chấm đen là defect hoặc dirt chỉ theo màu sắc.

Các mẫu không chắc chắn phải tách riêng, không dùng làm negative training cho đến khi được xác nhận.

Với vùng dày đặc, cần thống nhất rõ cách vẽ:
- Một box cho từng defect riêng.
- Một box cho một vùng hỗn hợp nếu quy ước được phê duyệt.
- Không gộp nhiều loại defect thành một box chỉ vì chúng nằm gần nhau.
CHƯƠNG TRÌNH 5 — XÁC NHẬN VIDEO MỚI VÀ ĐO HIỆU QUẢ THỰC TẾ
Đây là điều kiện để đưa cấu hình cải tiến vào vận hành.
- Kiểm kê video mới và xác minh số lượng ảnh.
- Chọn video chưa dùng trong training và phát triển.
- Khóa danh sách ảnh trước khi tạo GT.
- Người tạo GT không nhìn box máy.
- Không dùng tập xác nhận để train hoặc chọn threshold.
- Đo thời gian người vẽ từ đầu so với thời gian sửa bản nháp máy.
- Báo cáo kết quả theo từng video và từng lớp.
Mục tiêu cuối cùng là giảm thời gian làm việc của người kiểm tra, không phải chỉ giảm số box hoặc tăng precision trên một tập đã quen thuộc.
IV. KPI VÀ MỤC TIÊU
Các mục tiêu dưới đây là đề xuất phát triển, chưa phải kết quả đã đạt hoặc tiêu chí nghiệm thu được phê duyệt.
Chỉ số	B0 hiện tại	Mục tiêu phát triển
Pilot thao tác/ảnh	4.63	≤3.0
Q4 thao tác/ảnh	4.19	≤2.5
Pilot P@0.3	0.328	≥0.45
Q4 P@0.3	0.159	≥0.35
Pilot recall theo tâm	0.737	≥0.85
Q4 recall theo tâm	0.770	≥0.85
Tiết kiệm thời gian thực	Chưa đo	≥30% ở vòng pilot vận hànhMục tiêu bàn giao dài hạn:
- Precision @0.3 ≥0.60.
- Recall theo tâm ≥0.90.
- Class group accuracy ≥0.85.
- Thời gian xử lý giảm ít nhất 50% so với vẽ thủ công, nếu dữ liệu vận hành xác nhận khả thi.
Không được coi việc đạt KPI trên Pilot/Q4 là bằng chứng tổng quát hóa. Phải có kết quả trên video mới.
V. THỨ TỰ THỰC HIỆN CUỐI CÙNG
1. Viết README cho EXP gộp mảnh không dùng đáp án.
2. Andy duyệt giả thuyết, thuật toán, các mức khe nối và luật kết luận.
3. Chạy EXP trên Pilot, khóa phương án.
4. Chấm Q4 một lần theo phương án đã khóa.
5. Nếu không gây gộp nhầm nghiêm trọng, đánh giá có đưa thuật toán vào pipeline thử nghiệm hay không.
6. Tiếp tục nhánh cải thiện scoring với nhãn QĐ 138.
7. Chỉ sau đó mới thử thay image gate, sửa các rule còn lại.
8. Tạo tập xác nhận trên video mới.
9. Đo thời gian thật.
10. Andy quyết định checkpoint và pipeline đưa vào Stage 1.
VI. CÁC QUYẾT ĐỊNH CẦN ANDY PHÊ DUYỆT
Quyết định 1: Cho phép viết README EXP tiếp theo về gộp mảnh box không sử dụng đáp án.

Quyết định 2: Chấp thuận các chỉ số và luật kết luận trước khi chạy, đặc biệt là số defect bị gộp nhầm và recall theo tâm.

Quyết định 3: Giữ p23_hydro1_s0 + B0 làm baseline cho toàn bộ kế hoạch.

Quyết định 4: Không mở rộng nhánh phóng box đồng loạt vì EXP-064 không cho thấy lợi ích đáng kể.

Quyết định 5: Chỉ chuyển sang nhánh training cải thiện scoring sau khi kết quả gộp mảnh được phân tích và ghi nhận.
VII. KẾT LUẬN
AutoLine đã có một bước tiến quan trọng trong việc xác định nguyên nhân lỗi. EXP-064 cho thấy vấn đề box không đơn giản là kích thước nhỏ, mà chủ yếu là một defect dài bị chia thành nhiều box.

Vì vậy, hướng cải tiến lớn tiếp theo là:

NỐI ĐÚNG CÁC MẢNH → CẢI THIỆN SCORING → GIẢM BOX RÁC → XÁC NHẬN TRÊN VIDEO MỚI → ĐO THỜI GIAN THỰC.

Không tiếp tục train lại model theo cách cũ khi chưa có giả thuyết mới. Không thêm rule nếu chưa xác định được lỗi gốc. Không thay baseline khi chưa có bằng chứng độc lập.

Mục tiêu là xây dựng một hệ thống mà người kiểm tra chỉ cần xác nhận và sửa một số ít box, thay vì phải xóa nhiều mảnh, nối lại vết và vẽ lại defect.




4. Kết luận điều hành của tôi
Có ba điều tôi muốn nhấn mạnh sau khi đọc thêm EXP-064:
1. Đổi thứ tự ưu tiên: thử nghiệm gộp mảnh nên được làm trước nhánh phóng box hoặc chuẩn hóa box tổng quát. EXP-064 đã cho thấy đây là lỗi cụ thể và có tiềm năng lớn.
2. Không nhầm mức trần với kết quả thực tế: Q4 2.83 thao tác/ảnh và P@0.3 0.318 là mức T2 sử dụng đáp án, không phải mục tiêu có thể tự động đạt ngay.
3. Không bỏ nhánh detector scoring: gộp mảnh sửa cách biểu diễn defect dài, nhưng không giải quyết hết defect nhỏ/mờ, crushed bị chấm thấp hay box rác trên ảnh không có defect.