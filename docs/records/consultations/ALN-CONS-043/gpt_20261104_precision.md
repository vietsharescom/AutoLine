Với kết quả AutoLine hiện tại, tôi không khuyên tiếp tục chỉ sửa prompt GPT để tăng precision. Giải pháp chính là thay đổi kiến trúc: giảm false positive ngay ở tầng tạo vùng, sau đó mới phân loại class trên những vùng có khả năng là defect.

Điểm quan trọng: precision thấp có thể đến từ hai nguyên nhân khác nhau:
1. Localization precision thấp: AI tạo quá nhiều box, box nằm ngoài dây cáp hoặc không khớp vùng defect.
2. Classification precision thấp: box có chứa vùng bất thường nhưng AI gán nhầm class, ví dụ crushed thành long_scratch.
Phải xử lý hai nguyên nhân riêng. Nếu không, tăng độ chính xác classifier cũng không cứu được một tập box đầu vào có quá nhiều false positive.
1. Chẩn đoán từ kết quả AutoLine
Các số liệu hiện có cho thấy:
Kết quả	Ý nghĩa
U2 center recall 0.722	Tìm được tương đối nhiều vùng gần defect
U2 R@IoU 0.3 = 0.517	Chất lượng định vị box còn hạn chế
U2 R@IoU 0.5 = 0.378	Box khớp chặt còn thấp
U2 P@IoU 0.3 = 0.237	Có nhiều box không được xác nhận
U2 7.1 box/image	Khối lượng review lớn
29.7 box trên 4 ảnh không có defect class	Dấu hiệu false-positive nghiêm trọng

Như vậy, chưa nên tập trung vào việc tăng recall. Với precision 0.237 tại IoU 0.3, ưu tiên trước mắt là giảm số box sai mà không làm mất các defect quan trọng. Đây là kết quả nội bộ trên Gold E3, không phải kết quả độc lập theo video; 20 ảnh đến từ 14 video nhưng các video này cũng xuất hiện trong pilot. Pasted markdown(7).md

2. Giải pháp tôi đề xuất: 5 thay đổi theo thứ tự ưu tiên
Giải pháp 1 — Thêm tầng kiểm tra “có phải defect không?” trước khi gán class
Hiện tại pipeline có nguy cơ buộc mọi vùng được đề xuất phải nhận một trong 7 class. Đây là nguyên nhân cần kiểm tra đầu tiên.

Tôi đề xuất pipeline mới:
Bước A — Candidate detection

GPT/VLM hoặc detector đề xuất vùng nghi ngờ.


Bước B — Defect verification

Bộ lọc kiểm tra vùng có dấu hiệu hư hỏng vật lý hay chỉ là texture, bóng, phản xạ, bụi bẩn, khe strand bình thường.

Đầu ra: defect_candidate / not_defect_candidate / uncertain.


Bước C — Class classification

Chỉ phân loại những vùng qua bước B: 7 defect classes, kèm class thay thế nếu có.


Bước D — Human review

Người duyệt xác nhận defect, class và geometry.


Điểm quan trọng: not_defect_candidate là kết quả lọc AI, không phải nhãn negative chính thức. Chỉ người duyệt mới xác nhận vùng không phải defect.

Tôi ưu tiên giải pháp này hơn việc tăng số class hoặc tăng độ phức tạp của model.
Giải pháp 2 — Tách hai model: detector và classifier
Không nên bắt một GPT/VLM vừa tìm vùng, vừa quyết định class trong cùng một bước.
Module	Nhiệm vụ	Giải pháp
Detector	Tìm vị trí defect	GPT/VLM và RF-DETR thử nghiệm riêng
Defect verifier	Phân biệt defect với vùng bình thường	Binary classifier
Classifier	Phân loại 7 class	Crop-based classifier
Geometry	Tạo mask	SAM3 sau khi box được duyệt

Cụ thể:
- Detector tạo các candidate box.
- Defect verifier loại các candidate rõ ràng không có hư hỏng vật lý.
- Classifier phân loại crop của candidate còn lại.
- Nếu classifier không đủ chắc chắn, trả uncertain.
- SAM3 chỉ xử lý geometry sau khi vùng đã được xác nhận phù hợp.
Tôi khuyên thử nghiệm binary defect-vs-non-defect classifier trước 7-class classifier. Nhưng phải tạo negative dataset có kiểm soát, không lấy mọi vùng không được AI phát hiện làm negative.
Giải pháp 3 — Sửa dữ liệu false positive trước khi huấn luyện thêm
Đây là phần có khả năng tạo cải thiện lớn nhất nếu precision thấp do model nhận nhầm những đặc điểm bình thường thành defect.

Tôi sẽ tạo một tập dữ liệu gồm các nhóm:
Negative / confusing pattern	Model cần học
Normal strand texture	Không nhận texture bình thường là defect
Reflection / shadow	Không nhận ánh sáng là hư hỏng
Dirt / deposit-like appearance	Phân biệt bụi bẩn với deposit thực sự
Normal strand gaps	Không nhận khe bình thường là spaced strand
Thin dark lines	Phân biệt vết xước với đường tối không có hư hỏng vật lý
Cable edge / background	Không tạo box ngoài vùng cáp

Cần có cả positive examples tương ứng. Ví dụ, nếu thêm ảnh negative có thin dark lines, phải giữ lại ảnh positive có long_scratch mảnh nhưng thực sự có dấu hiệu hư hỏng.

Không được giải quyết precision bằng cách loại bỏ toàn bộ vết xước mảnh. Prompt v2.2 đã có nguy cơ bỏ sót long scratch; v2.3 tăng recall nhưng false positive tăng mạnh. Vì vậy không nên đơn giản chọn một trong hai prompt này làm giải pháp cuối.
Giải pháp 4 — Dùng hard-negative mining và active learning
Đây là kỹ thuật tôi đặc biệt khuyên dùng khi dữ liệu customer còn hạn chế.

Quy trình:
1. Chạy model trên batch ảnh chưa dùng để tuning.
2. Thu thập các box bị người duyệt xóa hoặc sửa thành not_defect.
3. Phân loại nguyên nhân false positive.
4. Chọn các false positive đại diện, không lấy hàng loạt ảnh gần trùng nhau.
5. Bổ sung chúng vào tập huấn luyện của defect verifier.
6. Huấn luyện lại và kiểm tra trên video/batch chưa dùng.
Đồng thời, lấy các trường hợp classifier hay nhầm như:
- crushed ↔ long_scratch
- bent_strand ↔ spaced_strand
- deposit ↔ dirt/stain
để xây dựng bộ hard examples cho classifier.

Không nên gộp crushed và long_scratch thành một class chỉ để tăng điểm. Nếu chưa đủ bằng chứng, dùng uncertain.
Giải pháp 5 — Đưa precision vào điều kiện quyết định model
Không chọn model dựa trên recall hoặc F1 duy nhất.

Tôi đề xuất báo cáo riêng:
Nhóm chỉ số	Chỉ số
Localization	P/R tại IoU 0.5, R tại IoU 0.3
Classification	Per-class precision, recall, macro-F1
Defect verification	Precision, recall, false acceptance rate
Operational	False boxes/image, boxes/image
Human review	Tỷ lệ xóa box, sửa class, sửa geometry
Abstention	Uncertain rate, selective accuracy
Cost	Thời gian review, API cost/image

Đặc biệt, phải tách:
- box_precision: box có khớp đúng defect không?
- class_precision: trong các box được xác nhận đúng vùng, class có đúng không?
- end_to_end_precision: toàn bộ dự đoán box + class có đúng không?
Nếu chỉ báo một con số precision, chúng ta sẽ không biết cần sửa detector hay classifier.

3. Kế hoạch thử nghiệm tôi đề nghị
Ưu tiên triển khai
 Không cần bắt đầu bằng việc train một model lớn mới.
Giai đoạn	Việc thực hiện	Kết quả cần có
P0	Audit toàn bộ false positive U2	Bảng nguyên nhân FP
P1	Tạo negative set và positive đối chứng	Dataset defect verification
P2	Train/test binary verifier	So sánh trước và sau lọc
P3	Chạy GPT M1, RF-DETR, R7k, DINOv2 trên cùng crop	Confusion matrix 7 class
P4	Kết hợp verifier + classifier	End-to-end precision/recall
P5	Benchmark với annotator	Thời gian và tỷ lệ sửa nhãn

Một lưu ý quan trọng: không dùng lại Gold E3 để chỉnh prompt, threshold, train model rồi tiếp tục báo cáo E3 như kết quả kiểm chứng. Cần batch mới, tốt nhất lấy từ video chưa xuất hiện trong pilot hoặc E3.
4. Tôi sẽ đặt kiến trúc Stage 1 như sau
AutoLine Stage 1
Human-in-the-loop

1. Candidate detector
   
   Tạo box nghi ngờ defect.
2. Cable-region / negative filter
   
   Loại vùng ngoài cáp và các candidate rõ ràng không phải defect.
3. Binary defect verifier
   
   Đánh giá defect hay không, cho phép abstain.
4. 7-class classifier
   
   Đề xuất class chính, class thay thế và evidence.
5. Human approval
   
   Người duyệt box và class độc lập.
6. SAM3 geometry
   
   Chỉ tạo mask cho vùng đã được duyệt; mask approval tách biệt với box approval.

5. Quyết định kỹ thuật của tôi
Tôi sẽ không ưu tiên thay GPT bằng một model khác ngay. RF-DETR Hydro trước đây có kết quả 125/137 box nằm ngoài cáp, nên cũng không thể mặc định RF-DETR sẽ giải quyết precision. Cần đánh giá lại đúng cấu hình và đúng dữ liệu mới.

Tôi chọn thứ tự:
1. Tối ưu detector và cable-region filtering.
2. Xây binary defect verifier với hard negatives.
3. Tối ưu crop-based 7-class classifier.
4. Thêm confidence calibration và abstention theo từng class.
5. Sau đó mới đánh giá ensemble.
Không đặt ngưỡng precision mục tiêu tùy ý trước khi biết phân bố lỗi và chi phí bỏ sót của từng class. Ngưỡng phải được khóa trước khi chạy batch đánh giá mới.
Một câu hỏi quyết định hướng triển khai
Hiện tại precision thấp mà bạn muốn giải quyết chủ yếu nằm ở đâu?
1. Loại lỗi chính

A. AI tạo quá nhiều box sai, box ngoài dây cáp hoặc vùng bình thường.

B. Box đúng vùng nhưng gán sai class.

C. Cả hai vấn đề.

D. Chưa tách được hai loại lỗi.


2. Mục tiêu ưu tiên

Giảm box sai để giảm thời gian annotator review.

Tăng độ chính xác gán 7 defect classes.

Cải thiện cả hai để đưa vào Stage 1.

Gửi lựa chọn
Tôi hỏi vì nếu lỗi chính là A, cần ưu tiên detector/verifier; nếu là B, cần ưu tiên crop classifier và taxonomy. Làm sai thứ tự sẽ tốn dữ liệu, chi phí API và thời gian thử nghiệm mà precision vẫn không cải thiện.