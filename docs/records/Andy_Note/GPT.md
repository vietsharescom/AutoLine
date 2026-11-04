Đánh giá chuyên sâu ALN-EXP-029 v0.3
Đồng ý mục tiêu nghiên cứu
 Chưa duyệt chạy nguyên trạng


Tôi đánh giá EXP-029 là một trong những thí nghiệm quan trọng nhất của AutoLine, vì nó trực tiếp trả lời câu hỏi: AI có thể điền sẵn đúng tên class để người annotator chỉ cần xác nhận hoặc sửa hay không?

Tuy nhiên, tôi thấy v0.3 có một vấn đề phương pháp luận lớn: thiết kế hiện tại có thể tìm được model có điểm cao, nhưng chưa chắc xác định đúng model tốt nhất cho từng class trên ảnh khách hàng mới.

Tôi đồng ý giữ bốn nhánh chính K1, K2, K3 và R7k. Nhưng cần sửa cách chia dữ liệu, cách tính confidence, điều kiện L2 và phép đánh giá toàn chuỗi trước khi chạy.

Có một nguyên tắc tôi muốn đặt lên đầu:
Không chọn một model thắng chung cho cả 7 class. Phải chọn kỹ thuật tốt nhất theo từng class, theo mức độ bằng chứng và theo khả năng từ chối khi không chắc.

EXP-029 đã đi đúng hướng khi thay tiêu chí macro-F1 đơn thuần bằng P/R theo class, coverage, selective accuracy, confusion matrix và ECE. README(3).md

1. Vấn đề lớn nhất: hai bộ dữ liệu hiện tại chưa đủ để chứng minh khả năng tổng quát trên LineVue
EXP-029 dùng hai thước:
Thước	Quy mô	Điểm mạnh	Hạn chế
Gold E3 LineVue	60 defect, 4 class	Đúng domain LineVue	Cùng 14 video với pilot; Andy là annotator; chỉ 4/7 class
Hydro expert	236 đơn vị, 7 class	Nhãn chuyên gia, đủ 7 class	Khác domain khách hàng

Đây là hai loại bằng chứng khác nhau, không nên gộp hoặc coi một thước bù hoàn toàn cho thước kia.
1.1. Gold E3 không độc lập theo video
Pilot và Gold E3 cùng xuất hiện trong 14 lượt quay. P17/P19 đã được loại khỏi tập học, nhưng loại hai cụm ảnh không đồng nghĩa loại được sự phụ thuộc theo video.

Điều này ảnh hưởng trực tiếp tới:
- K2: DINOv2-kNN lấy ví dụ từ pilot.
- K3: RF-DETR 4 lớp được train từ pilot.
- R7k: RF-DETR Hydro 7 tiếp tục train trên pilot.
Các model này có thể nhận diện những đặc điểm riêng của video, ánh sáng, góc quay hoặc cấu trúc cáp đã xuất hiện trong pilot. Khi chấm trên Gold E3 thuộc cùng video, kết quả có thể cao hơn khả năng thực tế trên video khách hàng chưa từng thấy.

Quyết định: Gold E3 chỉ được dùng làm thước nội bộ để so sánh kỹ thuật và phát hiện lỗi. Không dùng kết quả này để khẳng định model đã đạt L2 trên LineVue một cách độc lập.
1.2. Số lượng theo class quá lệch
Class	Gold E3	Nhận định
Crushed	26	Có thể phân tích ban đầu
Long scratch	24	Có thể phân tích ban đầu
Deposit	7	Chỉ xu hướng, KTC sẽ rộng
Welded	3	Không đủ chứng minh L2
Broken strand	0	Không đánh giá được trên E3
Bent strand	0	Không đánh giá được trên E3
Spaced strand	0	Không đánh giá được trên E3

Không được kết luận một kỹ thuật tốt cho welded chỉ vì đúng 3/3 trường hợp. Tương tự, không thể nói model không nhận diện được broken_strand trên LineVue khi thước E3 không có mẫu nào.

Tôi yêu cầu mọi bảng kết quả ghi rõ N của từng class và trạng thái bằng chứng, không chỉ ghi precision/F1.
2. Đánh giá từng kỹ thuật K1–K4 và R7k
K1 — GPT M1, zero-shot
Giữ làm baseline chính
Đây là nhánh phù hợp với Stage 0 vì không cần train trên dữ liệu khách hàng và có thể sử dụng taxonomy Hydro 7 để đề xuất class.

Ưu điểm:
- Có thể hiểu mô tả và dấu hiệu hình thái của defect.
- Có thể trả uncertain.
- Không cần tạo dataset huấn luyện riêng.
- Có kết quả trước đây trên Hydro và LineVue pilot để đối chiếu.
Nhưng có ba vấn đề:

A. Ba lượt GPT không phải ba model độc lập.

Cùng model, cùng prompt, cùng ảnh và cùng taxonomy có thể tạo ra ba kết quả tương quan cao. Majority vote 2/3 không tương đương xác suất đúng 66,7%.

Ví dụ:
- 3/3 cùng class: đồng thuận cao trong nội bộ model.
- 2/3 cùng class: đồng thuận vừa.
- 1/1/1: bất đồng, nên uncertain.
Tôi đồng ý dùng ba lượt để đo consistency, nhưng không gọi tỷ lệ phiếu là confidence đã hiệu chỉnh.

B. Cần khóa prompt và đầu vào.

Phải lưu:
- Model ID chính xác.
- Prompt và taxonomy hash.
- Crop image hash.
- Kích thước crop và context.
- Raw output từng lượt.
- Quy tắc xử lý câu trả lời ngoài schema.
C. Không dùng confidence 2/3 hoặc 3/3 làm căn cứ L2 nếu chưa calibration.

Nên báo hai đại lượng riêng:
- vote_agreement: mức đồng thuận ba lượt.
- calibrated_confidence: độ tin cậy đã hiệu chỉnh trên tập calibration riêng.
Với quy mô dữ liệu hiện tại, calibration theo từng class trên E3 không đáng tin cậy. ECE chỉ nên báo mô tả, không dùng để ra quyết định L2.
K2 — DINOv2-small + kNN, k=5
Giữ làm nhánh nghiên cứu
Tôi đánh giá K2 có tiềm năng thực tế vì đây là phương pháp tương đối nhẹ, chạy local, chi phí thấp và có thể tận dụng các ví dụ defect đã được xác nhận.

Tuy nhiên, đây là nhánh có nguy cơ leakage đáng kể nhất.

Vấn đề 1: 80 positive pilot chưa chắc là 80 mẫu độc lập.

Nếu nhiều crop thuộc cùng video hoặc cùng một defect xuất hiện ở các khung liên tiếp, kNN có thể tìm được ảnh gần giống gần như bản sao.

Do đó:
- Không chia train/test theo crop ngẫu nhiên.
- Phải chia theo video_id và defect_id.
- Crop từ cùng một defect không được xuất hiện ở cả train và test.
- Kiểm tra near-duplicate trước khi fit.
Vấn đề 2: confidence chưa được định nghĩa đủ rõ.

Tài liệu ghi:

confidence = vote ratio × distance proximity

Nhưng chưa có công thức cho distance proximity, cách chuẩn hóa cosine distance hoặc cách xử lý khi tất cả hàng xóm đều xa.

Tôi yêu cầu bổ sung:
- top1_similarity.
- top1_top2_margin.
- class_vote_ratio.
- Khoảng cách tới hàng xóm gần nhất.
- Số mẫu mỗi class trong reference bank.
Không dùng trực tiếp vote ratio làm xác suất đúng.

Vấn đề 3: class chưa có mẫu.

K2 không thể tự học đặc trưng của một class không có positive example trong reference bank. Nếu không có broken_strand trong pilot, kNN không thể đưa ra một quyết định đáng tin cậy cho class này.

Kết luận: K2 rất đáng giữ để làm similarity-based suggestion và đề xuất class tương tự. Nhưng không nên mặc định là classifier thay thế GPT.
K3 — RF-DETR đầu 4 lớp
Giữ, nhưng cần sửa cách đánh giá
Tôi thấy K3 có vấn đề về thiết kế phép đo.

K3 chạy RF-DETR trên crop quanh box gold, sau đó lấy class của box có điểm cao nhất với IoU ≥ 0,3.

Điều này có thể trộn lẫn hai câu hỏi:
1. Model nhận diện đúng class không?
2. Model có tạo được một detection box khớp với box gold không?
Nếu một crop chứa đúng defect nhưng RF-DETR tạo box lệch, kết quả uncertain có thể bị tính như classifier không biết class. Ngược lại, nếu crop có nhiều defect gần nhau, box điểm cao nhất có thể thuộc defect khác.

Tôi đề nghị tách hai phép đánh giá:
- Classification-only: đầu vào là crop box gold; đánh giá class, không yêu cầu model tạo lại box.
- Detection-assisted classification: RF-DETR phải tìm được box hợp lệ; đánh giá class của box match theo luật 1–1.
Không dùng kết quả của phép thứ hai để thay thế phép thứ nhất.

Ngoài ra, IoU 0,3 chỉ nên là tiêu chí phụ cho việc lấy detection trong crop; cần kiểm tra matching không lấy nhầm defect lân cận. Nếu có nhiều detection, phải có quy tắc chọn match 1–1 rõ ràng, không chỉ lấy score cao nhất.

Một điểm nữa: confidence score của RF-DETR không mặc nhiên là xác suất class đúng. Cần báo score thô và calibration riêng nếu muốn dùng score để quyết định điền sẵn class.
R7k — RF-DETR giữ đầu 7 lớp Hydro, train tiếp trên pilot
Giữ nghiên cứu, chưa dùng làm lựa chọn production
Đây là nhánh có ý nghĩa chiến lược nhất nếu mục tiêu là tận dụng kiến thức Hydro để chuyển sang LineVue.

Nhưng tôi lo ba vấn đề:

A. Chỉ 4 class có dữ liệu LineVue pilot.

Pilot có crushed, long scratch, deposit và một welded; không có broken, bent, spaced.

Nếu tiếp tục train cả đầu 7 class bằng dữ liệu chỉ có 4 class, các class không có positive có thể bị suy giảm do quá trình cập nhật trọng số và tín hiệu negative trong training.

Tôi yêu cầu kiểm tra:
- Mapping class ID 4 → Hydro 7.
- Class nào có positive thực tế.
- Loss được tính cho các class không có positive thế nào.
- Có cơ chế giữ nguyên hoặc bảo vệ output của 3 class chưa có dữ liệu khách hàng không.
Không được chỉ giữ nguyên tên 7 class rồi kết luận model vẫn hiểu đủ 7 class.

B. Nguy cơ catastrophic forgetting.

Train tiếp trên 23 ảnh có thể cải thiện bốn class phổ biến của LineVue nhưng làm giảm khả năng nhận diện các class Hydro khác.

Vì vậy, R7k phải được đánh giá trên Hydro 236 đơn vị theo fold không bị dùng để khởi tạo hoặc train checkpoint. Nếu không chứng minh được độc lập dữ liệu, cột Hydro phải để trống theo đúng tài liệu.

C. Một class welded có một mẫu pilot không đủ để fine-tune.

Không nên để một mẫu welded tác động mạnh đến decision boundary của model. Cần ghi riêng kết quả welded và không coi nó là bằng chứng chuyển miền.

Tôi đề nghị R7k là một nhánh transfer-learning research, không phải ứng viên mặc định cho Stage 1.
K4 — CLIP ViT-L/14-336
Để sau
Tôi đồng ý chưa chép CLIP ngay.

CLIP có thể hữu ích khi so sánh crop với mô tả class, nhưng:
- Mô tả class phải phân biệt được các defect gần giống.
- Similarity score không phải xác suất đúng.
- Cần thử nhiều mô tả có thể gây selection bias.
- Kích thước model và chi phí triển khai cao hơn DINOv2-small.
Chỉ nên mở K4 nếu K1–K3 không giải quyết được một hoặc nhiều class quan trọng, và khi đó cần có câu hỏi cụ thể mà CLIP có thể trả lời.
README(3).md
3. Vấn đề nghiêm trọng trong ngưỡng L2: Precision ≥ 0,60 và coverage ≥ 0,50 là chưa đủ
Đây là phần tôi muốn sửa mạnh nhất.

EXP-029 đề xuất L2 nếu:
- Cận dưới KTC của selective precision ≥ 0,60.
- Coverage ≥ 0,50.
- Cùng chiều trên Hydro nếu có class đó.
Tôi không đồng ý dùng nguyên luật này để bật điền sẵn class.
Vì sao?
Một classifier có thể chỉ dự đoán những trường hợp cực kỳ dễ, từ chối các trường hợp còn lại và đạt precision cao. Nhưng nó có thể bỏ sót phần lớn defect.

Ví dụ giả định:
Chỉ số	Model A	Model B
Selective precision	0,90	0,75
Coverage	0,50	0,90
Số defect được gán đúng	45%	67,5%

Model A có precision cao hơn nhưng chỉ xử lý được một nửa dữ liệu. Nếu mục tiêu là giảm công annotator, Model B có thể hữu ích hơn.

Đây là ví dụ minh họa, không phải kết quả EXP-029.
Tôi đề xuất thay tiêu chuẩn L2
Điều kiện	Ý nghĩa
Selective precision theo class	Chất lượng các class được model tự tin đề xuất
Coverage theo class	Tỷ lệ defect được model đề xuất class thay vì uncertain
Selective recall	Tỷ lệ defect thực sự của class được gán đúng trong toàn bộ số defect gold
Confusion với class nguy hiểm	Đặc biệt crushed ↔ long scratch
KTC	Độ bất định theo video/defect group
Consistency	Mức ổn định khi chạy lại

L2 không được quyết định chỉ bằng precision và coverage. Phải có recall theo class hoặc selective recall để tránh một classifier từ chối quá nhiều trường hợp.

Tôi đề xuất sửa cách ghi nhận thành:
- L2 candidate: có bằng chứng đủ tốt để thử điền sẵn trong workflow có người xác nhận.
- Research signal: có dấu hiệu tốt nhưng chưa đủ bằng chứng.
- Human only: model không được điền sẵn class, người chọn.
Không có auto-accept trong EXP-029.
Không áp dụng cứng ngưỡng 0,60 cho tất cả class
Với chỉ 3 welded và 7 deposit trên E3, KTC theo video rất rộng. Ngay cả khi dự đoán đúng toàn bộ các mẫu, vẫn không đủ để kết luận độ tin cậy tổng quát cao.

Tôi đề nghị:
- Crushed và long scratch: có thể xét L2 candidate trên E3 nhưng vẫn cần lô video mới xác nhận.
- Deposit: chỉ research signal.
- Welded: chưa đủ bằng chứng trên LineVue.
- Broken, bent, spaced: chưa đánh giá được trên E3; chỉ có thể báo kết quả Hydro.
Hydro có thể hỗ trợ bằng chứng về khả năng phân biệt class, nhưng không thay thế kiểm chứng trên LineVue.
4. Tôi đề nghị sửa phép đánh giá toàn chuỗi Q3
Q3 là phép đo rất quan trọng vì nó trả lời câu hỏi cuối cùng của khách hàng: trong toàn bộ ảnh, có bao nhiêu defect được tìm thấy và được gán đúng class?

Cần tách rõ ba phép:
Phép đo	Đầu vào	Câu hỏi
B — Classification-only	Gold box	Model gán class đúng không?
A — Detection-only	Ảnh đầy đủ	Model tìm đúng vùng không?
A+B — End-to-end	Ảnh đầy đủ	Model tìm đúng vùng và gán đúng class không?

Với end-to-end, phải dùng matching 1–1 IoU 0,5:
- Đúng vùng + đúng class: TP.
- Đúng vùng + sai class: classification error; không tính là đúng class.
- Box không match defect: FP.
- Defect không có box match: FN.
- Box bị uncertain: vẫn phải báo riêng, không được xóa khỏi mẫu số.
Cần báo hai dạng kết quả:
1. End-to-end class precision/recall.
2. End-to-end coverage và uncertain rate.
Đặc biệt, không dùng gold box để đánh giá detector rồi gọi kết quả đó là end-to-end.

Tôi cũng đề nghị chạy Q3 riêng cho U2 và Hydro 1. Hai detector có đặc tính khác nhau. Không gộp chúng trước khi biết nhánh nào đóng góp box sai hoặc làm mất defect.
5. Kiến trúc gán class tôi muốn AutoLine hướng tới
Tôi không muốn một model duy nhất quyết định cả 7 class. Nên thiết kế theo kiểu per-class specialist + decision layer.
Input: Box đã được xác nhận là vùng defect candidate

Crop ảnh gốc + context + metadata vị trí.


GPT M1

Semantic understanding, mô tả dấu hiệu và class đề xuất


DINOv2-kNN

Tìm ví dụ gần giống trong reference bank


RF-DETR 4 class

Phân loại các class có dữ liệu pilot


RF-DETR Hydro 7

Transfer baseline với taxonomy 7 class




Per-class decision layer

Chọn model phù hợp cho từng class; xét class chính, class thay thế, evidence và calibrated confidence.


Human review

Người duyệt xác nhận class, sửa class hoặc giữ uncertain.


Ví dụ cách quyết định theo class:
Class	Kỹ thuật ưu tiên để thử	Lý do
Crushed	GPT M1 + RF-DETR 4 class	Có nhiều mẫu pilot, nhưng GPT từng nhầm thành long scratch
Long scratch	GPT M1 + DINOv2	Cần phân biệt vết xước thật với đường tối/texture
Deposit	GPT M1	DINOv2 có thể hỗ trợ tìm ví dụ tương tự; số mẫu quá ít
Welded	GPT M1 + Hydro 7	Chưa đủ positive LineVue để train classifier riêng
Broken strand	GPT M1 + Hydro 7	Chỉ có thước Hydro
Bent strand	GPT M1 + Hydro 7	Chỉ có thước Hydro
Spaced strand	GPT M1 + Hydro 7	Cần kiểm tra nhầm lẫn với khe strand bình thường

Đây là thứ tự ưu tiên thử nghiệm, chưa phải kết quả chọn model. Không được gán cứng DINOv2 cho long scratch hay RF-DETR cho crushed nếu kết quả EXP-029 chưa chứng minh.
6. Các sửa đổi cụ thể tôi yêu cầu trong ALN-EXP-029 v0.4
Tôi đề nghị không viết code trước khi sửa các mục sau.
Vị trí	Thay đổi v0.4	Ưu tiên
§1	Ghi rõ EXP-029 là phân loại trên box gold và đánh giá end-to-end là phép riêng	P0
§2 Gold E3	Ghi rõ chỉ là internal diagnostic, không phải independent video validation	P0
§2 K2	Chia fold theo video và defect group; loại near-duplicate; không chỉ loại P17/P19	P0
§2 K3	Tách classification-only khỏi detection-assisted classification; định nghĩa matching 1–1	P0
§2 R7k	Kiểm tra mapping class ID, loss của 3 class không có positive, catastrophic forgetting	P0
§2 K1	Phân biệt vote agreement với calibrated confidence	P0
§2 K2	Định nghĩa đầy đủ confidence, distance, margin và quy tắc từ chối	P0
§2 chỉ số	Bổ sung selective recall và confusion theo cặp class	P0
§2 L2	Không dùng riêng P ≥ 0,60 và coverage ≥ 0,50; thêm recall và điều kiện bằng chứng	P0
§2 ECE	Chỉ báo mô tả nếu dữ liệu calibration không đủ; không dùng ECE nhỏ để chứng minh calibration tốt	P1
§2 Q3	Chạy riêng U2 và Hydro 1, báo end-to-end class P/R theo class	P0
§7	Chốt trước cách xử lý class không đủ mẫu và trường hợp không thể đánh giá	P0
§7	CLIP để sau, chỉ mở khi có câu hỏi nghiên cứu cụ thể	P1

7. Kế hoạch chạy tôi khuyến nghị
Tôi không khuyên chạy tất cả bốn kỹ thuật cùng lúc rồi chọn model có F1 cao nhất. Nên chia thành các bước để phát hiện lỗi dữ liệu và lỗi triển khai sớm.
1. EXP-029A — Khóa dữ liệu và mapping
   - Kiểm tra 60 Gold E3 và 236 Hydro.
   - Kiểm tra video/defect group overlap.
   - Kiểm tra mapping class ID.
   - Xác nhận crop, resize và hash.
   - Chạy thử 2 crop mỗi kỹ thuật.
2. EXP-029B — Classification-only
   
   Chạy K1, K2, K3 và R7k trên cùng box gold. Báo P/R/F1, confusion, coverage và selective recall theo class.
3. EXP-029C — Transfer và forgetting
   
   Đánh giá R7k trên Hydro bằng checkpoint/fold không bị dùng để train. So sánh với Hydro 7 gốc để biết LineVue fine-tune có làm suy giảm các class cũ hay không.
4. EXP-029D — End-to-end
   
   Chạy riêng U2 và Hydro 1. Dùng IoU 0,5, matching 1–1. Đánh giá tìm đúng vùng và gán đúng class trong cùng một phép đo.
5. EXP-029E — Chọn model theo class
   
   Chỉ chọn kỹ thuật cho từng class khi có đủ bằng chứng. Những class chưa đủ bằng chứng giữ human-only.
8. Quyết định về Stage 0 và Stage 1
Tôi đề xuất phân tầng như sau:
Mức	Quyền của AI	Quyền của con người
L0 — Human only	Không điền class	Người tự chọn
L1 — Research suggestion	Hiển thị class đề xuất và class thay thế	Người tự xác nhận
L2 — Human-assist candidate	Điền sẵn class và độ tin cậy	Người bắt buộc xác nhận/sửa
L3 — Auto-accept	Không bật trong EXP-029	Cần thí nghiệm và phê duyệt riêng

Không có class nào được lên L2 chỉ vì macro-F1 cao. Phải xét riêng từng class, độ phủ, recall, nhầm lẫn và khả năng tổng quát hóa.
9. Những quyết định cần Andy chốt trước khi duyệt
1. Vai trò Gold E3

Chỉ dùng internal diagnostic; lô video mới mới là số quyết định.

Dùng để sàng lọc L2 candidate, nhưng không công nhận độc lập.


2. Tiêu chuẩn L2

Bổ sung selective recall, coverage và bằng chứng theo video; không chỉ P ≥ 0,60.

Giữ ngưỡng P ≥ 0,60 và coverage ≥ 0,50 như v0.3.


3. CLIP

Để sau K1–K3 và R7k.

Đưa vào EXP-029 ngay.


4. R7k

Giữ làm transfer-learning research, chưa dùng production.

Cho phép cạnh tranh L2 nếu đạt đủ tiêu chuẩn theo class.

Gửi quyết định
Kết luận cuối của tôi: giữ K1, K2, K3 và R7k; chưa cần CLIP. Nhưng phải sửa P0 trước khi chạy. Trong bốn nhánh, GPT M1 là baseline zero-shot, DINOv2-kNN là nhánh similarity, RF-DETR 4 lớp là nhánh supervised theo dữ liệu LineVue, còn R7k là nhánh transfer-learning. Chúng không có cùng điều kiện học và không được so sánh như thể chúng đều là bốn classifier độc lập trên cùng một nguồn dữ liệu.

Đích đến không phải là tìm một model có điểm cao nhất. Đích đến là tạo được bảng quyết định model theo từng class, có bằng chứng, có quyền từ chối, và giảm thời gian người phải sửa nhãn mà không âm thầm làm mất defect.