tôi đề xuất chốt AutoLine theo hướng AI-assisted annotation có kiểm soát, không phải hệ thống tự động gán nhãn hoàn toàn.

Đây không phải lựa chọn “dùng model nào có F1 cao nhất”. Với dữ liệu hiện có, bài toán thật sự là: tìm đủ defect trên ảnh LineVue, không bỏ sót các defect nhỏ, giảm thời gian người kiểm tra, và không biến nhãn do người không chuyên xác nhận thành ground truth giả.

Giải pháp cuối cùng nên có ba nguyên tắc:
1. Hydro dùng để xây nền tảng phát hiện và chuẩn hóa 7 class. Không giả định mô hình Hydro chuyển tốt sang LineVue.
2. LineVue dùng để kiểm chứng khả năng vận hành và thích nghi miền dữ liệu. Không dùng nhãn good/anomaly cũ làm ground truth.
3. AI đề xuất, con người kiểm tra và sửa; không tự động chấp nhận nhãn. Nếu bằng chứng không đủ để phân loại, hệ thống phải cho phép uncertain, không ép chọn một trong 7 class.
Tôi sẽ phân biệt rõ trong đề xuất dưới đây: dữ liệu dự án đã có, kết luận từ nghiên cứu bên ngoài, và giả thuyết cần thí nghiệm xác nhận.## 1. Giải pháp tôi khuyến nghị chốt
AutoLine: Human-in-the-loop, detector-first
Kiến trúc đề xuất cho LineVue, giữ chuẩn nhãn Hydro-Québec CableInspect-AD
Ảnh/video khách hàng

Giữ nguyên ảnh gốc, metadata, video ID và frame ID


Tiền xử lý có thể đảo ngược

Tìm vùng cáp → crop/zoom nhiều tỷ lệ → lưu ánh xạ tọa độ về ảnh gốc


Candidate generation – tìm vùng nghi lỗi

RF-DETR là detector chính; proposal phụ chỉ thêm khi thí nghiệm chứng minh tăng recall


Phân loại có kiểm soát

7 class chuẩn + thuộc tính quan sát + quy tắc từ chối phân loại


SAM / công cụ hình học

Box → mask → OBB; kiểm tra mask và OBB riêng biệt


Người kiểm tra trong CVAT

Chấp nhận / sửa / thêm vùng bị bỏ sót / đánh dấu uncertain


Nhãn đã duyệt + provenance

Chỉ dữ liệu đủ điều kiện mới được đưa vào tập huấn luyện


Điểm quan trọng: không để một mô hình vừa tự tìm defect, tự quyết định class, tự vẽ mask/OBB và tự xác nhận kết quả. Tách các công đoạn để biết lỗi phát sinh ở đâu.
Vai trò cụ thể của từng công nghệ
Thành phần	Quyết định đề xuất	Lý do từ dữ liệu dự án
RF-DETR Small	Detector nền tảng chính	Kết quả Hydro đã có: F1 khoảng 0.64–0.66; tốt hơn ở một số class, nhưng yếu rõ ở bent và long scratch
GPT vision	Bộ tạo proposal phụ và hỗ trợ mô tả thuộc tính	GPT LineVue full-image F1 0.26; cable strip + zoom ×2 F1 0.44, recall chỉ 0.31. Không đủ căn cứ làm detector chính
Qwen3-VL-4B	Chỉ dùng kiểm tra candidate nếu thí nghiệm đạt	Kết quả trước đây cho thấy không đủ khả năng làm detector; AUROC 0.78 trong kiểm tra candidate là tín hiệu đáng thử, không phải bằng chứng đã đủ dùng
SAM	Tạo/refine mask từ vùng đã tìm được	SAM giải quyết hình học, không tự chứng minh defect có tồn tại hoặc thuộc class nào
OBB	Tính từ mask đã được kiểm tra	Tránh để VLM tự ước lượng góc, tỷ lệ hoặc kích thước
CVAT	Giao diện duyệt cuối cùng	Giữ quyết định của con người, sửa được nhãn và lưu lịch sử

Tôi không đề xuất bỏ RF-DETR để chuyển toàn bộ sang GPT hoặc SAM 3. RF-DETR đã có kết quả thực nghiệm trên Hydro; các lựa chọn còn lại phải chứng minh hiệu quả trên chính LineVue. RF-DETR có hỗ trợ detection và segmentation trong các phiên bản hiện hành, nhưng khả năng trên benchmark tổng quát không thay thế kiểm chứng trên cáp điện LineVue. 
Roboflow+1


SAM 3 là hướng đáng làm một thử nghiệm đối chứng vì nghiên cứu ICLR 2026 cho thấy nó hỗ trợ phát hiện, segmentation và tracking theo text/exemplar prompt. Tuy nhiên, chính nhóm nghiên cứu cũng ghi nhận khó khăn với khái niệm fine-grained ngoài miền dữ liệu. Vì vậy, tôi chỉ xếp SAM 3 vào nhánh thử nghiệm, không thay thế pipeline đã chọn. 
ICLR Proceedings+1

2. Vì sao phải ưu tiên tìm đủ defect trước khi tối ưu class?
Số liệu AutoLine trước đây chỉ ra một vấn đề lớn:
- GPT trên LineVue khi crop cáp và zoom ×2 đạt precision khoảng 0.77, nhưng recall chỉ 0.31.
- Mô hình kết hợp tìm vùng và phân loại chỉ đạt khoảng 8% đúng cả vị trí lẫn class.
- Khoảng 77% defect bị mất ngay ở bước tìm vùng.
- Một số class RF-DETR trên Hydro rất yếu: bent gần 0, long scratch khoảng 0.18 F1.
Do đó, nếu Andy dành phần lớn công sức tối ưu prompt phân loại 7 class trước, hệ thống vẫn không giải quyết được lỗi nghiêm trọng nhất: defect không được tìm thấy thì không có gì để phân loại hay vẽ mask.

Thứ tự ưu tiên phải là:
1. Tăng recall tìm vùng defect.
2. Giảm false positive để không tạo quá nhiều việc cho người duyệt.
3. Phân loại 7 class có khả năng từ chối khi chưa đủ bằng chứng.
4. Sau cùng mới tối ưu mask và OBB.
Đây cũng là lý do tôi không dùng F1 đơn lẻ làm mục tiêu tối ưu. Cần đo riêng detection recall, precision, phân loại, hình học và thời gian người duyệt. Bộ đánh giá COCO cũng phân tách AP theo nhiều ngưỡng IoU và AR theo số lượng detection, đồng thời có đánh giá riêng cho object nhỏ. 
cocodataset.org+1

3. Quy trình thực hiện theo thứ tự
Giai đoạn A — Khóa chuẩn dữ liệu và class
Giữ nguyên đúng 7 class:
- broken strand
- welded strand
- bent strand
- long scratch
- crushed
- spaced strand
- deposit
Không thêm other. Hiện tượng ngoài phạm vi không được ép vào một trong bảy class.

Mỗi class cần có một class card cấu trúc thống nhất:
- Định nghĩa khái niệm.
- Dấu hiệu nhìn thấy được.
- Dấu hiệu phản bác hoặc loại trừ.
- Class dễ nhầm.
- Ví dụ đã xác minh từ tập train.
- Quy tắc uncertain.
- Phiên bản, nguồn và người duyệt nội dung.
Không lấy severity trong Hydro S1 để suy diễn thành định nghĩa class. Không tự tạo ranh giới Bent/Spaced hoặc Deposit/Welded nếu tài liệu và bằng chứng hiện tại chưa hỗ trợ.

Đề xuất kỹ thuật: VLM chỉ trả về các thuộc tính quan sát được dưới dạng true / false / unclear; bộ quy tắc có phiên bản mới chuyển các thuộc tính đó thành class khi đủ điều kiện. Không yêu cầu VLM tự bịa kích thước pixel, góc, diện tích mask hoặc tỷ lệ hình học.
Giai đoạn B — Xây detector và tìm defect trên LineVue
Thí nghiệm đầu tiên nên có cùng tập ảnh, cùng cách chia video/defect group, cùng điều kiện đánh giá:
Nhánh	Nội dung	Mục đích
B0	RF-DETR Hydro, không dùng nhãn LineVue	Đo khả năng chuyển miền ban đầu
B1	RF-DETR + crop cáp	Kiểm tra tác động loại bỏ nền
B2	RF-DETR + crop cáp + nhiều tỷ lệ zoom	Kiểm tra khả năng tìm defect nhỏ
B3	GPT proposal trên crop ×2	Đối chứng với kết quả GPT trước đây
B4	Hợp nhất proposal B2 và B3	Kiểm tra có tăng recall mà không làm tăng quá nhiều FP không

Tôi chọn crop ×2 làm mốc ban đầu vì đã có kết quả trước đó, không phải vì đã chứng minh ×2 là tỷ lệ tối ưu. Các tỷ lệ khác chỉ được chọn theo một kế hoạch thí nghiệm định trước.

Cần lưu tọa độ của mỗi crop để mọi box, mask và OBB được ánh xạ chính xác về ảnh gốc. Proposal trùng lặp cần được hợp nhất; không được bỏ mất defect nhỏ chỉ vì hai proposal chồng nhau.

Điều kiện quyết định: B4 chỉ được chọn nếu recall tăng có ý nghĩa thực tế và số phút xử lý/số proposal không làm tăng thời gian duyệt quá mức. Nếu GPT không cải thiện, loại GPT khỏi đường chạy mặc định.
Giai đoạn C — Phân loại
Thực hiện đối chứng trên cùng các crop có box đã xác minh:
- M1: closed-set, yêu cầu chọn một trong 7 class.
- M2: observable attributes + quy tắc phân loại + uncertain.
- Thử 0 anchor so với 3 anchor/class; anchor chỉ lấy từ defect group hợp lệ trong train.
- Chạy ba lần để đo tính ổn định, ghi lại chi phí API.
Chỉ chọn M2 nếu tăng chất lượng phân loại hoặc giảm lỗi nghiêm trọng mà không làm tỷ lệ uncertain quá lớn. Nếu M2 không thắng, không cố giữ nó chỉ vì kiến trúc nghe có vẻ khoa học.
Giai đoạn D — Mask và OBB
Chỉ bắt đầu sau khi detection đã qua điều kiện chất lượng tối thiểu.
- Dùng box được duyệt để khởi tạo mask.
- Người duyệt chỉnh mask khi SAM sai.
- Sinh OBB từ mask đã duyệt theo quy tắc hình học cố định.
- Lưu box, mask và OBB như ba đối tượng chất lượng riêng.
- Không suy ra chất lượng mask từ box IoU, cũng không dùng OBB chính xác để kết luận class đúng.
Giai đoạn E — Huấn luyện và cải thiện theo dữ liệu mới
Khi có nhãn LineVue đã được người duyệt:
1. Ghi nhận defect group, video, nguồn đề xuất, người sửa, thời gian sửa.
2. Chọn mẫu mới theo hai tín hiệu: độ không chắc chắn và độ đa dạng giữa video/nhóm defect.
3. Loại các ảnh gần trùng lặp để không tiêu tốn nhãn vào các frame gần như giống nhau.
4. Chỉ huấn luyện lại khi đạt ngưỡng số defect group độc lập và điều kiện đa dạng đã định trước.
5. So sánh checkpoint mới với checkpoint trước trên cùng bộ đánh giá đã khóa.
Active learning cho object detection có bằng chứng hỗ trợ kết hợp uncertainty và diversity thay vì chỉ lấy mẫu không chắc chắn. Một nghiên cứu 2026 về dữ liệu cáp điện cao áp cũng báo cáo tiềm năng giảm chi phí gán nhãn trong ngân sách cố định; nhưng kết quả đó không được coi là bảo đảm sẽ lặp lại trên LineVue. 
MDPI+2

4. Thiết kế kiểm chứng: đây là phần Andy không nên thỏa hiệp
Đây là phần quan trọng nhất để tránh một báo cáo có số đẹp nhưng không chứng minh được hệ thống có hiệu quả.
4.1. Phân chia dữ liệu và vai trò từng tập
Tập	Được dùng làm gì?	Không được dùng làm gì?
Hydro train folds	Huấn luyện, chọn anchor từ train fold, phát triển class card	Đưa gold vào train
Hydro grouped validation	So sánh các mô hình và phương pháp	Chia ngẫu nhiên frame gây rò rỉ cùng defect group
LineVue unlabeled pool	Chạy proposal, chọn mẫu active learning	Tự coi good/anomaly là nhãn chuẩn
LineVue _09	Kiểm tra vận hành một lần theo quy trình đã khóa	Huấn luyện hoặc chọn prompt sau khi xem kết quả
LineVue _14	Sealed operational check sau khi khóa model, prompt, threshold và pipeline	Dùng để tinh chỉnh
LineVue labels đã duyệt	Huấn luyện thích nghi miền theo điều kiện cho phép	Trộn lẫn với gold/holdout

Một điểm cần nói thẳng: Andy từng xem hai video _09 và _14, vì vậy phần đánh dấu trước khi xem đề xuất AI không hoàn toàn mù với người đánh dấu. Tuy nhiên, điều này không tự động có nghĩa là model đã bị rò rỉ dữ liệu, nếu model chưa từng được train trên các video đó. Nó có nghĩa là các đánh dấu của Andy không thể được gọi là nhãn tham chiếu độc lập hoàn toàn.
4.2. Không gọi N-1 hoặc N-3 là ground truth
Tôi đề xuất sửa cách diễn giải:
- N-1: pre-proposal reviewer marks — dấu đánh dấu vận hành trước khi xem proposal.
- N-2: kiểm tra proposal từ các nguồn.
- N-3: proposal coverage against premarks and reviewer-added objects — mức bao phủ so với dấu đánh dấu và các đối tượng người duyệt bổ sung.
N-3 không phải true recall. Một defect không được Andy đánh dấu vẫn có thể tồn tại; một dấu đánh dấu cũng có thể sai. Không có chuyên gia độc lập thì không thể chứng minh độ chính xác chuyên gia của nhãn LineVue.

Vì thế, báo cáo nên có ba nhóm kết quả tách biệt:
1. Model performance trên Hydro: đánh giá theo nhãn Hydro và grouped folds.
2. LineVue operational coverage: tỷ lệ proposal bao phủ các dấu đánh dấu và đối tượng được người duyệt bổ sung.
3. LineVue workflow performance: thời gian duyệt, số lần sửa, số vùng bỏ sót được phát hiện, số false alarm bị loại.
Không gộp ba nhóm này thành một con số “recall LineVue”.
4.3. Đo hiệu quả bằng các metric đúng với từng nhiệm vụ
Nhiệm vụ	Metric bắt buộc
Tìm defect	Recall, precision, AP50, AP50:95, số FP/ảnh
Tìm defect nhỏ	Recall theo kích thước và bề rộng defect
Phân loại	Macro-F1, confusion matrix, per-class support, coverage và selective accuracy
Mask	Mask IoU/Dice và tỷ lệ phải sửa mask
OBB	IoU/corner error và tỷ lệ phải sửa OBB
Vận hành	Phút/ảnh, phút/defect, số thao tác, số lỗi phát hiện muộn
Độ tin cậy	Khoảng tin cậy 95%, bootstrap theo defect group/video

Các khoảng tin cậy phải lấy mẫu theo defect group hoặc video, không bootstrap các frame độc lập một cách ngây thơ. Frame gần trùng nhau không phải các quan sát độc lập.

Đặc biệt, không dùng một ngưỡng “30 defect” để tuyên bố mọi class đã được xác nhận. Nếu class có ít defect group độc lập, phải báo cáo insufficient evidence.
5. Ba quyết định Andy cần chốt trước khi triển khai
Quyết định 1 — Quyền bổ sung defect bị bỏ sót
P0

QD57 nói reviewer chỉ kiểm tra và sửa proposal, không vẽ lại từ đầu. Nhưng nếu không có cách thêm một defect mà mọi proposal đều bỏ sót, không thể đánh giá đầy đủ độ bao phủ.

Tôi đề xuất: không bắt reviewer vẽ lại toàn bộ ảnh từ đầu, nhưng cho phép thêm vùng thiếu bằng thao tác tối thiểu (ví dụ point/box-assisted add). Nếu Andy không cho phép thêm vùng mới, hệ thống chỉ được tuyên bố hỗ trợ kiểm tra proposal, không được tuyên bố annotation đầy đủ.

Quyết định 2 — Benchmark tiết kiệm thời gian
P0

F25 dùng manual baseline vẽ từ đầu, nhưng QD57 không cho quy trình khách hàng vẽ từ đầu.

Tôi đề xuất: giữ QD57 cho sản phẩm; nếu muốn chứng minh tiết kiệm ≥20%, Andy phải cho phép một benchmark nghiên cứu riêng, trên một mẫu ảnh độc lập, so sánh cùng người duyệt và cùng loại ảnh giữa manual annotation và AI-assisted review. Nếu không cho phép benchmark này, chỉ báo cáo thời gian thực tế của workflow AI-assisted; không được tuyên bố đã chứng minh tiết kiệm ≥20% so với manual.

Quyết định 3 — Điều kiện xác nhận class
P0

Hiện không có chuyên gia cáp độc lập để xác nhận nhãn LineVue.

Tôi đề xuất: dùng 7 class làm chuẩn ontology; chỉ phân loại khi có quy tắc quan sát đủ rõ; còn lại uncertain. Không tuyên bố LineVue per-class recall hoặc expert-level accuracy khi chưa có nhãn tham chiếu độc lập.

Đây không phải những thủ tục phụ. Chúng quyết định những gì AutoLine có thể tuyên bố một cách trung thực.
6. Kế hoạch triển khai thực tế
Với RTX 2060 6GB, một người vận hành, không phải chuyên gia cáp và ngân sách API thấp, tôi sẽ không xây một hệ thống nhiều model chạy đồng thời trên mọi ảnh.
Thứ tự	Công việc	Kết quả cần có trước khi đi tiếp
1	Khóa class cards và quy tắc uncertain	Không còn mâu thuẫn định nghĩa 7 class
2	Code normalization/cable crop và coordinate mapping	Có thể tái tạo ảnh gốc từ mọi crop/box
3	Chạy B0–B4 trên cùng bộ LineVue đánh giá	Chọn được proposal strategy bằng số liệu
4	Chạy M1/M2 và anchor ablation	Chọn phương pháp phân loại có bằng chứng
5	Kiểm tra SAM mask và OBB	Biết thời gian sửa và chất lượng hình học
6	Xây CVAT review workflow	Mọi đề xuất, sửa đổi và người duyệt đều có provenance
7	Đánh giá workflow và khóa checkpoint	Báo cáo kết quả, giới hạn và quyết định triển khai
8	Active learning/retrain theo điều kiện	Chỉ bổ sung dữ liệu có giá trị thực sự

Không cần huấn luyện RF-DETR lại ngay. Trước hết phải đo Hydro → LineVue. Nếu detector nền tảng không tìm được các defect nhỏ trên LineVue, huấn luyện thêm trên những nhãn được duyệt mới có cơ sở.

Về domain shift, nghiên cứu object detection chỉ ra rằng mô hình từ miền nguồn có thể suy giảm khi đưa sang miền đích; các phương pháp adaptation có thể hữu ích nhưng pseudo-label sai cũng có thể làm mô hình học sai. Đây là lý do tôi không đề xuất tự động lấy mọi prediction trên LineVue đưa vào train. 
PubMed+2

7. Tiêu chí nghiệm thu cuối cùng
Tôi đề xuất giữ mục tiêu kinh doanh ban đầu nhưng sửa cách chứng minh:
- Detection: có kết quả riêng trên Hydro và LineVue operational assessment.
- Critical classes: chỉ đưa ra kết luận khi đủ defect group độc lập, đủ video và có nguồn tham chiếu phù hợp.
- Annotation efficiency: chỉ tuyên bố tiết kiệm ≥20% khi có benchmark manual hợp lệ.
- Quality: không đánh đổi recall của nhóm lỗi nghiêm trọng chỉ để giảm thời gian duyệt.
- Human control: không tự động accept; mọi nhãn đưa vào train phải có provenance và trạng thái duyệt.
- Uncertainty: thiếu bằng chứng thì từ chối phân loại, không ép chọn.
- Failure: nếu detector không đạt yêu cầu thì tiếp tục dùng workflow kiểm tra có kiểm soát hoặc kết luận chưa đủ điều kiện; không làm đẹp số liệu để đưa vào sản phẩm.

8. Kết luận cuối cùng của tôi
Khuyến nghị kiến trúc
Chọn RF-DETR làm detector nền tảng, dùng crop/zoom nhiều tỷ lệ để tăng khả năng tìm defect nhỏ, dùng GPT như proposal phụ và bộ mô tả thuộc tính có điều kiện, dùng SAM để tạo mask, sinh OBB từ mask đã kiểm tra, và dùng CVAT làm điểm quyết định cuối cùng của con người.

Không chọn GPT làm detector chính. Không chọn Qwen làm detector chính. Không để SAM quyết định class. Không tự động đưa pseudo-label vào train. Không tuyên bố expert ground truth trên LineVue.

Đây là giải pháp có cơ sở tốt nhất từ kết quả AutoLine hiện có vì nó tận dụng phần đã có bằng chứng, đồng thời cô lập những phần chưa được chứng minh để kiểm nghiệm thay vì giả định.

Nhưng tôi chưa khuyên Andy phát hành FID hoặc tuyên bố sản phẩm đạt mục tiêu 20% ngay lúc này. Các thí nghiệm B0–B4, M1/M2, mask/OBB và benchmark thời gian vẫn chưa hoàn thành. Đây là đề xuất kiến trúc và kế hoạch nghiên cứu cuối cùng, chưa phải kết quả nghiệm thu.
Nguồn nghiên cứu bên ngoài quan trọng
1. SAM 3 — ICLR 2026: promptable detection, segmentation, tracking; lưu ý hạn chế fine-grained out-of-domain.
2. Ten Years of Active Learning Techniques and Object Detection — Systematic Review: cơ sở cho lựa chọn mẫu chủ động.
3. Unsupervised Domain Adaptation of Object Detectors — TPAMI: cơ sở cho rủi ro chuyển miền và pseudo-label.
4. COCO Detection Evaluation: metric detection và object-size evaluation.
5. Adaptive Active Learning for Object Detection — 2026: nghiên cứu gần với bài toán cáp điện cao áp, nhưng cần kiểm nghiệm lại trên LineVue.
Bước tiếp theo tôi khuyên Andy làm: chuyển đề xuất này thành một bản quyết định kỹ thuật có mã hóa rõ từng thí nghiệm, tiêu chí pass/fail, ngân sách, artifact cần tạo và các sửa đổi bắt buộc đối với F01–F32 của CONS-028.