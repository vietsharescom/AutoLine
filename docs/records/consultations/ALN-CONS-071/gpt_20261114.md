ALN-CONS-071 — TƯ VẤN PHẢN BIỆN v1.0
Chủ đề: Cold start zero-shot · Gold riêng từng khách hàng/miền dữ liệu · So hồ sơ đặc tính khi có dữ liệu hoặc loại cáp mới.
ĐỒNG Ý VỀ KIẾN TRÚC
DUYỆT CÓ ĐIỀU KIỆN

Kết luận chính: Tôi đồng ý hướng Andy muốn xây dựng: AutoLine không nên bắt khách hàng mới phải có sẵn một bộ ground truth lớn hoặc phải dùng nguyên ngưỡng Hydro/LineVue. Hệ thống phải có khả năng khởi động từ định nghĩa sơ bộ, dùng model và phép đo để đề xuất, con người xác nhận, rồi dần xây hồ sơ riêng.

Nhưng có ba điểm cần sửa trong đề xuất Claude:
1. Cold start không thể chỉ dựa vào vài chục mẫu được sửa rồi tự kết luận good enough. Phải có tập kiểm tra độc lập và điều kiện chuyển giai đoạn.
2. Gold riêng không đồng nghĩa mỗi khách hàng chỉ cần một tập gold 20–30 ảnh. Phạm vi gold phải gắn với miền vận hành: khách hàng, loại cáp, camera và điều kiện ảnh.
3. So hồ sơ đặc tính không được đồng nhất với nhận dạng lớp lỗi. Hồ sơ nền giúp nhận diện miền dữ liệu; hồ sơ đặc tính lỗi giúp đánh giá ứng viên. Hai việc này phải tách biệt.
Tôi dựa trên ALN-CONS-071 v0.1 và đối chiếu với ALN-RPT-046. ALN-REF-013 được phiếu nhắc đến nhưng không xuất hiện trong danh sách tệp tôi truy cập được, nên tôi chưa thể kiểm tra nội dung của tài liệu đó. Các kết luận dưới đây không giả định nội dung REF-013. ALN-CONS-071_20261114_CONSULTATION_REQUEST_COLD_START_HO_SO_DU_LIEU_MOI.md


I. Trả lời Q1–Q7
Q1. Cold start có đúng với slide 1 James không? Good enough đo thế nào?
Đồng ý có điều kiện
Mô tả của Claude đúng về trình tự tổng thể của slide 1 James:

Define class → Zero-shot draft → Human annotation → Gold evaluation → Good enough? → Stage 1

Nhưng cần sửa cách hiểu: gold không phải là tập vài chục ảnh người sửa để máy học. Gold là tập độc lập dùng để kiểm tra xem hệ thống có đủ tốt để chuyển giai đoạn hay không.

Tôi đề xuất tách thành ba tập:
Tập	Mục đích	Có được train?
Cold-start development	Người sửa mẫu, phát triển prompt, đặc tính và model	Có thể, sau khi xác nhận và kiểm tra provenance
Calibration/validation	Chọn ngưỡng, chọn cấu hình, đánh giá thử	Không dùng làm gold cuối
Customer gold	Kiểm tra độc lập, quyết định good enough	Không

Good enough cần đo 4 nhóm
Nhóm	Chỉ số	Ý nghĩa
Khả năng tìm lỗi	Recall, số defect bị bỏ sót	Không để máy chỉ bắt lỗi dễ
Chất lượng box	Precision, IoU, số box phải chỉnh/xóa	Đo chất lượng nháp
Chất lượng gọi lớp	Per-class P/R/F1, confusion, UNKNOWN	Không để lớp hiếm bị che bởi lớp nhiều
Công người	Giây/ảnh, thao tác/ảnh, tỷ lệ ảnh phải sửa	Đo mục tiêu thực sự của AutoLine

Không dùng F1 đơn lẻ để quyết định. Một model có thể có F1 tương đối tốt nhưng bỏ sót toàn bộ một nhóm lỗi nhỏ hoặc khiến người phải xóa nhiều box.
Điều kiện chuyển Stage 1 tôi đề xuất
Phải đạt đồng thời:
1. Class card và quy chuẩn annotation đã khóa phiên bản.
2. Không có lỗi nghiêm trọng trong cách hiểu lớp hoặc cách vẽ.
3. Recall trên gold đạt mức Andy phê duyệt theo mức rủi ro bỏ sót.
4. Precision và công người không khiến pipeline kém hơn vẽ tay.
5. Những trường hợp không chắc chắn được chuyển REVIEW/UNKNOWN.
6. Có kết quả theo lớp, loại cáp và video, không chỉ số trung bình toàn bộ.
Vấn đề của cỡ mẫu 20–30 ảnh: đây chỉ nên là pilot gate. Nếu chỉ có 20–30 ảnh thì chưa đủ chứng minh hiệu năng ổn định trên mọi lớp. Đặc biệt, 20–30 ảnh không đồng nghĩa có 20–30 defect độc lập. Phải báo cáo số defect dương thực tế và số video độc lập.

Ví dụ, nếu chỉ có 20 defect dương và không bỏ sót cái nào, vẫn chưa đủ để khẳng định recall thật gần 100%. Cỡ mẫu nhỏ làm khoảng bất định còn lớn.

Tôi đề xuất:
- 20–30 ảnh, tối thiểu 5 video nếu có: kiểm tra quy trình cold start.
- Sau đó mở rộng gold theo các lớp và tình huống khó.
- Chỉ chuyển Stage 1 có giới hạn khi đạt gate; chưa đạt thì tiếp tục cold start hoặc chạy Stage 1 ở chế độ REVIEW toàn bộ.
Đây là điểm cần giữ: Good enough là quyết định dựa trên rủi ro và công người, không phải một con số ảnh.

ALN-RPT-046 cũng đã đặt trọng tâm vào P/R theo lớp, bootstrap theo video và công người/ảnh thay vì chỉ dùng AUC. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx

Q2. Qwen3-VL 2B/4B có đủ làm zero-shot không?
Chưa đủ bằng chứng — cần benchmark
Không thể kết luận Qwen3-VL 2B hoặc 4B đủ tốt trước khi thử trên dữ liệu LineVue/khách mới.

Các bằng chứng hiện có trong phiếu:
- GPT zero-shot LineVue chỉ bắt được một phần vết lớn, rõ; có 8–9/24 ảnh không trả box.
- GPT top-1 macro-F1 gọi lớp trên Hydro là 0,579.
- Qwen local gọi lớp LineVue chưa thử.
- RTX 2060 6 GB, không dùng GPT API trả tiền theo QĐ 201. ALN-CONS-071_20261114_CONSULTATION_REQUEST_COLD_START_HO_SO_DU_LIEU_MOI.md
Tôi đề xuất không giao cho Qwen cả nhiệm vụ tìm box và gọi lớp ngay từ đầu.
Phân công hợp lý
Thành phần	Nhiệm vụ	Vai trò
RF-DETR 1 lớp	Tìm vùng defect proposal	Nguồn định vị chính nếu phù hợp miền
Pixel features	Đo hình học, texture, tương phản, nền	Thước kỹ thuật
Qwen3-VL 2B	Gọi lớp trên crop, mô tả dấu hiệu	Zero-shot baseline
Qwen3-VL 4B	Đối chứng chất lượng	Chỉ chạy nếu VRAM/tốc độ cho phép
DINOv2	Bộ gọi lớp đối chứng	So với Qwen
Human	Xác nhận	Quyết định cuối

Thứ tự benchmark
1. Qwen3-VL 2B quantized, zero-shot trên crop.
2. Qwen3-VL 2B few-shot, dùng ví dụ từ video phát triển khác.
3. Qwen3-VL 4B quantized nếu chạy được trong 6 GB VRAM.
4. DINOv2 logistic hiện có.
5. So sánh cả macro-F1, per-class recall, UNKNOWN, lỗi JSON, thời gian và VRAM.
Không được đưa ví dụ của video test vào prompt few-shot. Prompt phải đóng băng trước khi chạy tập kiểm tra.
Tôi không đồng ý với việc coi VLM là detector bắt buộc
Qwen có thể không tìm ra box nhưng vẫn có thể gọi lớp tốt trên crop do RF đề xuất. Ngược lại, RF có thể tìm đúng vùng nhưng Qwen gọi lớp sai.

Vì vậy phải đo riêng:
- Khả năng tìm vùng.
- Khả năng gọi lớp trên vùng đã biết.
- Khả năng xử lý ảnh toàn cảnh.
- Công người sau khi kết hợp.
Kết luận Q2: ưu tiên thử Qwen 2B trên crop. Chưa có căn cứ để chọn 2B hay 4B làm model chính. Không để Qwen thay detector và tuyệt đối không dùng output Qwen làm ground truth.

Q3. Gold riêng từng khách cần bao nhiêu? Hydro còn vai trò gì?
Đồng ý gold riêng
Tôi đồng ý không lấy GT Hydro áp thẳng cho LineVue. Nhưng cần nói chính xác hơn:

Gold nên riêng theo miền vận hành, không nhất thiết chỉ theo tên khách hàng.

Một khách hàng có thể có hai loại cáp, hai camera và hai điều kiện ánh sáng khác nhau. Nếu gom tất cả thành một gold duy nhất, kết quả tổng thể có thể che giấu một miền hoạt động kém.
Phạm vi gold
Phạm vi	Có cần đánh giá riêng?
Khách hàng mới, cùng loại cáp/camera/điều kiện	Có gold khởi tạo cho miền đó
Cùng khách, đổi loại cáp đáng kể	Cần kiểm tra và có thể phải tạo gold riêng
Cùng cáp, đổi camera/ánh sáng mạnh	Phải kiểm tra domain shift
Cùng miền, chỉ thêm video mới	Có thể dùng profile cũ nếu vượt qua kiểm tra tương thích

Cỡ mẫu
Tôi không muốn biến 20–30 ảnh thành tiêu chuẩn gold cố định.
Mức	Cỡ mẫu đề xuất	Dùng để
Pilot	20–30 ảnh, ≥5 video nếu có	Kiểm tra quy trình
Xác nhận ban đầu	Khoảng 100 vùng/ROI phân tầng	Đánh giá tốt hơn về lớp và tình huống
Mở rộng	Theo số lớp, độ hiếm và biến thiên video	Xác nhận khả năng vận hành
Challenge set	Bổ sung mẫu khó	Kiểm tra lỗi hiếm, không đại diện prevalence

Các con số này là mốc lập kế hoạch, không phải bằng chứng thống kê rằng đã đủ.

ALN-RPT-046 có đề xuất lấy mẫu theo cáp, video, lớp, positive và hard negative; đồng thời nêu rõ nếu thiếu mẫu một loại cáp thì profile phải giữ COLD_START và chuyển người xem, không tự áp ngưỡng. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx

Ai vẽ gold?
- Tốt nhất: hai người độc lập vẽ mù trên một phần tập.
- Nếu hiện tại chỉ có Andy: Andy vẽ hai lần cách nhau ít nhất 48 giờ, ghi là intra-rater agreement.
- Không được gọi việc Andy tự vẽ lại là inter-annotator agreement.
- Mọi người phải dùng cùng quy chuẩn V4.
Tôi không giả định AutoLine hiện đã có người thứ hai sẵn sàng. Nếu chưa có, phải ghi rõ giới hạn này trong báo cáo.
Hydro còn vai trò gì?
Hydro không bị bỏ đi. Vai trò của Hydro chuyển thành:
1. Dữ liệu pretraining/tham khảo cho detector.
2. Nguồn tham khảo đặc tính và ví dụ lỗi.
3. Bộ đánh giá độc lập của miền Hydro.
4. Nguồn hỗ trợ phát triển taxonomy và class card.
Nhưng Hydro không thay thế gold của LineVue/khách mới, cũng không cung cấp ngưỡng chung cho mọi loại cáp.

Q4. So hồ sơ đặc tính: đo gì, dùng phép so nào?
Đồng ý cơ chế, cần tách hai loại hồ sơ
Đây là phần quan trọng nhất của phiếu.

Tôi đề nghị AutoLine có hai hồ sơ độc lập:

A. Domain/Cable Profile — hồ sơ nền dữ liệu

Trả lời: dữ liệu mới có cùng miền ảnh/cùng điều kiện cáp với hồ sơ cũ không?

B. Defect Feature Profile — hồ sơ đặc tính lỗi

Trả lời: một vùng ứng viên có đặc tính gần với lớp lỗi nào, trong miền đó?

Không được dùng A để tự kết luận B.
Các nhóm đặc tính cần đo
Nhóm	Đặc tính	Mục đích
Cable geometry	Bề rộng sợi, hướng sợi, bề rộng dải cáp	Chuẩn hóa theo hình học cáp
Background color	L*, a*, b*, C*, phân bố sáng	Nhận biết khác biệt nền/ánh sáng
Background texture	Nhám, coh, năng lượng cạnh, hướng vân	Nhận biết cấu trúc vật liệu
Acquisition	Camera, độ phân giải, ánh sáng, preprocessing	Nhận biết khác biệt hệ thống chụp
Defect geometry	Góc vết, dài/rộng theo sợi, số mảnh, liên tục	Đo hình thái
Defect texture	Nhám, Gabor response, texture disruption	Phân biệt lớp/vùng lỗi
Local contrast	Tương phản có dấu, tương phản cục bộ	Phân biệt vết với nền
Negative profile	Mép sợi, khe, bóng, lóa, bụi, đổi màu	Giảm nhầm nền thành lỗi

Không phải tất cả đặc tính đều được phép dùng tự động. Mỗi đặc tính phải có trạng thái trong REF-018 V3.
Phép so hồ sơ
Tôi đề xuất triển khai theo thứ tự từ đơn giản đến phức tạp:
Phương pháp	Khi nào dùng	Nhận xét
Median + MAD/IQR	Hồ sơ ít mẫu, ít video	Nên làm đầu tiên
Robust standardized distance	So từng đặc tính đã chuẩn hóa	Dễ giải thích
Mahalanobis	Có đủ mẫu và covariance ổn định	Không nên dùng khi ít mẫu
KS/MMD	So phân bố hai miền	Dùng phát hiện domain shift
Clustering	Khám phá nhóm dữ liệu	Không tự đặt tên lớp từ cụm

Không chọn Mahalanobis ngay từ đầu. Nếu số mẫu ít hơn nhiều so với số chiều đặc tính, covariance có thể không ổn định. Kết quả khoảng cách khi đó tạo ra cảm giác chính xác giả.
Ngưỡng "trong dải" đặt thế nào?
Không có một ngưỡng khoảng cách dùng chung cho mọi khách hàng.

Tôi đề xuất:
1. Tính phân bố đặc tính trên nhiều video độc lập của profile tham chiếu.
2. Tạo khoảng tham chiếu bằng robust statistics.
3. Tính khoảng cách cho từng video của dữ liệu mới.
4. So phân bố video mới với phân bố tham chiếu.
5. Kiểm tra cả tỷ lệ ảnh/vùng nằm ngoài dải, không chỉ trung bình.
6. Chỉ cho phép MATCH khi nhiều nhóm đặc tính độc lập cùng phù hợp.
7. Nếu chỉ một vài nhóm phù hợp hoặc kết quả bất đồng, trả PROFILE_AMBIGUOUS.
Dữ liệu hiện tại chứng minh tại sao không được dùng một ngưỡng chung: EXP-095 ghi nhận 0/8 lớp giữ ngưỡng z chung Hydro ↔ LineVue; QĐ 298 còn ghi nhận một số đặc tính đổi chiều theo cáp. ALN-CONS-071_20261114_CONSULTATION_REQUEST_COLD_START_HO_SO_DU_LIEU_MOI.md


Một lưu ý quan trọng: cùng loại cáp không đồng nghĩa cùng nguồn ảnh. Cùng camera cũng không đồng nghĩa cùng đặc tính lỗi. Vì vậy profile phải lưu cả thông tin cáp và điều kiện thu nhận ảnh.

Q5. Lệch ngưỡng cần bao nhiêu mẫu? Có thể chỉ dịch mức không?
Đồng ý có điều kiện — không được mặc định chỉ dịch ngưỡng
EXP-095 cho thấy scratch/deposit có trường hợp cùng chiều nhưng khác mức giữa Hydro và LineVue. Điều đó cho phép thử hiệu chỉnh mức, không cho phép kết luận mọi đặc tính đều có thể dịch ngưỡng.

Tôi đề xuất ba trường hợp:
Quan sát	Cách xử lý
Cùng chiều, khác mức	Thử hiệu chỉnh mức/offset hoặc scale
Cùng chiều nhưng độ phân tán khác	Hiệu chỉnh calibration, không chỉ dịch một số
Đổi chiều hoặc không ổn định	Không dùng chung; đánh dấu DOMAIN_SPECIFIC/UNVALIDATED

Cỡ mẫu để hiệu chỉnh
RPT-046 đề xuất mốc kế hoạch ban đầu khoảng 30–50 mẫu dương và 50–100 mẫu nền khó cho mỗi loại cáp ở một số bước thu thập mẫu. Đây là mốc thử nghiệm, không phải chứng nhận đủ cho mọi lớp. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Tôi khuyên:
- Pilot: 30–50 vùng đã xác nhận cho mỗi nhóm lớp/cáp nếu có thể.
- Hard negative: thu riêng theo nhóm nền vật liệu, hiện tượng ảnh và vùng dễ nhầm.
- Kiểm tra trên video không dùng để chọn ngưỡng.
- Nếu chỉ có một vài video, giữ PROVISIONAL, không chuyển VALIDATED.
Đặc tính đổi chiều như coh và L_tb
Không được đảo dấu hoặc dịch ngưỡng chỉ để làm số liệu đẹp.

Cần làm:
1. Kiểm tra lại định nghĩa và vùng đo.
2. Kiểm tra mask/box có khác nhau không.
3. Kiểm tra điều kiện nền và camera.
4. Kiểm tra chiều đặc tính trên từng video/cáp.
5. Nếu đổi chiều có hệ thống, tách đặc tính theo domain hoặc không sử dụng cho quyết định chung.
6. Chỉ tạo công thức tương tác hoặc mô hình riêng sau khi có đủ dữ liệu xác nhận.
Một đặc tính đổi chiều không nhất thiết là đặc tính vô dụng. Nhưng nó không còn đủ điều kiện làm luật chung.

Q6. Nhận biết lớp mới/khác lớp thế nào?
Đồng ý cần OTHER/UNKNOWN
Tôi đề xuất tách hai loại novelty:
- DOMAIN_NOVELTY: dữ liệu nền/camera/cáp khác miền đã có.
- CLASS_NOVELTY: vùng có dấu hiệu lỗi nhưng không khớp lớp đã định nghĩa.
Đây là hai vấn đề khác nhau.
Quy trình phát hiện class novelty
1. RF hoặc pixel tạo ứng viên.
2. Bộ đo tính đặc tính.
3. Class caller đánh giá ứng viên với từng lớp hiện có.
4. Nếu không lớp nào đủ phù hợp, gắn UNKNOWN_CLASS.
5. Nếu có dấu hiệu dữ liệu ngoài miền, đồng thời gắn DOMAIN_NOVELTY.
6. Người kiểm tra và quyết định đây là lớp đã biết, biến thể, lỗi chưa đủ bằng chứng hay lớp mới.
7. Andy/chuyên gia cập nhật class card và taxonomy nếu xác nhận lớp mới.
8. Thu thập dữ liệu xác nhận trước khi đưa lớp mới vào train.
Không được tự động tạo class mới chỉ vì Qwen hoặc DINOv2 không chắc chắn. Ví dụ abrasion không có trong Hydro có thể là lớp mới đối với Hydro, nhưng hệ thống phải nhận diện nó dựa trên định nghĩa và bằng chứng vật lý, không chỉ dựa vào khoảng cách embedding.
Trạng thái đề xuất
Trạng thái	Ý nghĩa
KNOWN_CLASS	Khớp lớp đã định nghĩa
KNOWN_CLASS_LOW_CONFIDENCE	Có lớp phù hợp nhưng chưa đủ tin cậy
UNKNOWN_CLASS	Có ứng viên nhưng không khớp lớp hiện tại
DOMAIN_NOVELTY	Miền dữ liệu khác hồ sơ
UNCERTAIN_CANDIDATE	Chưa đủ bằng chứng kết luận có lỗi
NON_DEFECT	Người xác nhận không phải lỗi

Không nên nhập UNKNOWN_CLASS với NON_DEFECT. Một vùng không khớp lớp không có nghĩa là vùng đó không phải lỗi.

Q7. Rủi ro lớn nhất và cách kiểm soát?
Rủi ro P0: gán nhầm profile rồi áp sai quyết định cho cả batch
Rủi ro	Hậu quả	Kiểm soát
Nhầm profile	Sai ngưỡng cho toàn batch	Chấm profile trước, chạy batch pilot
Positive-only profile	Không phân biệt lỗi với nền	Negative bank
Nhãn thiếu	Model học theo GT thiếu	Audit vùng bị bỏ sót
Dùng gold để chỉnh ngưỡng	Đánh giá ảo	Tách calibration và gold
Ít video	Quá khớp theo video	Holdout theo video, bootstrap theo video
Đổi camera/ánh sáng	Profile cũ mất hiệu lực	Kiểm tra acquisition profile
VLM sai nhưng tự tin	Sai lớp có hệ thống	Human review và UNKNOWN
Model tự xác nhận	Vòng lặp tự củng cố lỗi	Nhãn người xác nhận độc lập
Đo sai vùng	Đặc tính không tái lập	Lưu vùng đo và preprocessing

Cơ chế an toàn quan trọng nhất: nếu không đủ bằng chứng, AutoLine phải chọn COLD_START hoặc PROFILE_AMBIGUOUS, không được tự chọn profile gần nhất rồi áp ngưỡng.


II. Quy trình cold start → Stage 1 cho khách hàng mới
Tôi đề xuất quy trình 7 bước. Nó giữ logic slide 1 James nhưng bổ sung các cổng kỹ thuật cần thiết để vận hành thực tế.
Cold start workflow
1. Tiếp nhận dữ liệu và xác định miền
   
   Đầu vào: ảnh/video, thông tin khách hàng, loại cáp, camera, độ phân giải, điều kiện chiếu sáng.
   
   Đầu ra: dataset_manifest, domain_profile_draft.
   
   Cổng: biết dữ liệu thuộc miền nào; nếu chưa biết thì ghi COLD_START.
2. Khai báo class card và prompt
   
   Đầu vào: taxonomy chuẩn, định nghĩa vật lý, dấu hiệu dương/âm, ví dụ và phản ví dụ.
   
   Đầu ra: class_card_version, prompt_version, taxonomy_version.
   
   Cổng: định nghĩa đủ rõ để người khác hiểu và gán nhãn nhất quán.
3. So hồ sơ nền và khởi tạo model
   
   Đầu vào: domain profile hiện có, dữ liệu mới, RF-DETR và VLM local nếu phù hợp.
   
   Đầu ra: trạng thái profile, RF proposals, VLM class suggestions, pixel measurements.
   
   Cổng: profile chỉ được tái sử dụng nếu đủ bằng chứng tương thích; nếu không thì không áp ngưỡng cũ.
4. Tạo development set và gold độc lập
   
   Chọn ảnh theo video, phân tầng theo cáp và tình huống; tạo development set để sửa nháp, gold để kiểm tra.
   
   Đầu ra: customer_dev_v1, customer_gold_v1.
   
   Cổng: gold được khóa hash, không dùng để train, chọn prompt hay chọn ngưỡng.
5. Human review cold start
   
   Người xác nhận defect/non-defect/uncertain, class, instance và box theo V4.
   
   Đầu ra: nhãn đã xác nhận, log thao tác, log thời gian và các trường hợp bất đồng.
   
   Cổng: mọi nhãn có provenance; không chắc thì giữ UNKNOWN.
6. Đánh giá good enough
   
   Chạy cấu hình đã đóng băng trên gold; đánh giá P/R theo lớp, bỏ sót, box phải sửa, UNKNOWN, công người.
   
   Đầu ra: cold_start_gate_report.
   
   Cổng: đạt các guardrail đã phê duyệt mới chuyển Stage 1.
7. Stage 1 có giám sát
   
   RF đề xuất vùng, pixel đo, class caller gợi ý; người xác nhận. Theo dõi lỗi và công người trên batch vận hành mới.
   
   Đầu ra: nhãn vận hành đã xác nhận và dữ liệu đủ điều kiện cho Stage 2.

Định nghĩa chính xác của "good enough"
Tôi đề xuất có ba kết quả gate thay vì chỉ PASS/FAIL:
Kết quả	Điều kiện	Hành động
PASS_LIMITED	Đạt gate trên miền và lớp đã kiểm tra	Chuyển Stage 1 có giới hạn trong phạm vi đã xác nhận
INCONCLUSIVE	Mẫu ít, thiếu video/lớp hoặc khoảng bất định lớn	Tiếp tục cold start; không tuyên bố đủ tốt
FAIL	Recall thấp, bỏ sót nghiêm trọng hoặc công người không đạt	Quay lại sửa prompt/profile/model

Tôi muốn tránh tình huống 20 ảnh pilot đạt kết quả tốt rồi AutoLine tự động nhận mọi loại cáp của khách hàng là đã sẵn sàng. PASS_LIMITED chỉ cho phép vận hành trong phạm vi dữ liệu đã được kiểm chứng.
Phân biệt cold start và Stage 1
Cold start không phải một model riêng. Đó là chế độ vận hành với độ tin cậy chưa được xác nhận.
- Cold start: mọi đề xuất máy là nháp; người kiểm tra chặt.
- Stage 1: máy đã được đánh giá đủ tốt trong miền xác định; vẫn có human confirmation.
- Stage 2: chỉ bắt đầu khi có đủ nhãn chuẩn đã xác nhận và có phê duyệt train riêng.
Với LineVue hiện tại, phiếu ghi Stage 1 đã bắt đầu và Stage 2 chưa được duyệt chạy. Vì vậy, đề xuất này chủ yếu tạo quy trình tái sử dụng cho khách hàng/loại cáp mới, không có nghĩa phải đưa LineVue quay lại cold start từ đầu. ALN-CONS-071_20261114_CONSULTATION_REQUEST_COLD_START_HO_SO_DU_LIEU_MOI.md


III. Thiết kế tối thiểu của chức năng "So hồ sơ đặc tính"
Tôi khuyên không xây ngay một hệ thống AI phức tạp để nhận dạng hồ sơ. Phiên bản đầu nên là một module đo, so sánh, giải thích và từ chối khi không đủ bằng chứng.
1. Đầu vào
Đầu vào	Nội dung bắt buộc
Dataset manifest	Khách hàng, nguồn ảnh, video, ngày thu nhận
Cable metadata	Loại cáp nếu biết, số sợi, kích thước nếu có
Acquisition metadata	Camera, độ phân giải, ánh sáng nếu có
Background samples	Các vùng nền cáp được lấy mẫu
Candidate samples	Vùng RF/pixel đề xuất
Measurement spec	Feature ID, công thức, đơn vị, vùng đo, version
Reference profiles	Hydro, LineVue A/B/C và profile đã xác nhận

Nếu thiếu metadata camera hoặc loại cáp, module vẫn được phép đo nhưng phải ghi rõ phần thiếu; không được tự đoán tên loại cáp từ một đặc tính đơn lẻ.
2. Phép đo
Tôi đề xuất chia thành hai lượt:

Lượt A — đo nền
- Bề rộng sợi và bề rộng dải cáp.
- Hướng sợi.
- L*, a*, b*, C*.
- Nhám nền và năng lượng cạnh.
- Độ đồng hướng texture.
- Phân bố sáng/tối.
- Tính ổn định giữa các video.
Lượt B — đo vùng ứng viên
- Góc vết so với trục sợi.
- Chiều dài/rộng theo đơn vị sợi.
- Số mảnh, độ liên tục.
- Local contrast có dấu.
- Texture disruption.
- Gabor response.
- Các đặc tính riêng theo class card.
Lượt A dùng để nhận dạng miền dữ liệu. Lượt B dùng để đánh giá ứng viên lỗi. Không được dùng kết quả Lượt A để tự gán lớp lỗi.
3. Đầu ra và quyết định
Profile decision state machine
Dữ liệu mới + measurements


Kiểm tra chất lượng phép đo và số mẫu

Đủ dữ liệu

Thiếu/không ổn định


So với profile

Khoảng cách + phân bố + metadata


COLD_START

Không áp dụng ngưỡng tự động




MATCH
Dùng profile cũ trong phạm vi đã xác nhận


AMBIGUOUS
Yêu cầu xác nhận người


NEAR_MATCH
Hiệu chỉnh có kiểm chứng


OUT_OF_DOMAIN
Tạo profile mới




Đề xuất đầu ra máy:
Trường	Ví dụ ý nghĩa
profile_match_status	MATCH / NEAR_MATCH / AMBIGUOUS / OUT_OF_DOMAIN / COLD_START
candidate_profile_id	Profile gần nhất
distance_by_feature_group	Khoảng cách theo nhóm đặc tính
distribution_shift_flags	Nhóm đặc tính lệch
measurement_validity	Đặc tính nào đo được/không đo được
evidence_count	Số mẫu, video, cáp
decision_reason	Lý do quyết định
profile_version	Phiên bản được sử dụng
human_confirmation	Trạng thái xác nhận

4. Quy tắc tự động an toàn
- MATCH: chỉ cho phép dùng lại profile và các phép đo đã được xác nhận chuyển giao.
- NEAR_MATCH: tạo nhánh hiệu chỉnh, không ghi đè profile cũ.
- AMBIGUOUS: không tự chọn profile.
- OUT_OF_DOMAIN: khởi tạo profile mới.
- COLD_START: chưa đủ dữ liệu để phân loại profile.
Mỗi profile phải có lịch sử phiên bản và khả năng quay lại. Không được sửa trực tiếp profile Hydro hoặc LineVue A/B/C khi gặp khách hàng mới.
5. Cấu trúc profile tối thiểu
Tôi đề xuất một profile có các phần:
profile_id: LINEVUE_CABLE_A
profile_version: 0.1
status: PROVISIONAL

domain:
  customer: LineVue
  cable_family: A
  camera: UNKNOWN
  illumination: UNKNOWN

geometry:
  strand_width_px:
    median: null
    iqr: null
    unit: px

background_features:
  - feature_id: nham
    measurement_version: null
    region_definition: null
    n: 0
    n_videos: 0
    median: null
    mad: null
    status: UNVALIDATED

defect_features:
  - class_id: LONG_SCRATCH
    feature_id: goc_truc
    status: UNVALIDATED

validation:
  development_video_ids: []
  heldout_video_ids: []
  human_confirmed: false
  decision_eligibility: NONE


Đây chỉ là schema minh họa để thể hiện cấu trúc. Các giá trị null phải được thay bằng số liệu đo thực tế; không điền số ước đoán.

IV. Bảng quyết định tổng hợp Q1–Q7
Câu hỏi	Quyết định	Điều kiện chính	Mức chắc chắn
Q1 Cold start / good enough	Đồng ý có điều kiện	Gold độc lập; gate nhiều chỉ số; 20–30 ảnh chỉ là pilot	Cao về nguyên tắc
Q2 Qwen 2B/4B	Chưa chọn model	Benchmark local trên crop; so DINOv2; đo VRAM, thời gian và chất lượng	Cao về thứ tự thử; thấp về model thắng
Q3 Gold riêng từng khách	Đồng ý	Gold theo miền vận hành; tách development/calibration/gold; không train gold	Cao
Q4 So hồ sơ	Đồng ý có điều kiện	Tách domain profile và defect feature profile; robust statistics trước; không dùng ngưỡng chung	Cao về kiến trúc; trung bình về phép so cụ thể
Q5 Hiệu chỉnh ngưỡng	Đồng ý nghiên cứu	Cùng chiều mới thử hiệu chỉnh mức; đổi chiều phải tách hoặc loại khỏi quyết định chung	Cao
Q6 Lớp mới	Đồng ý	UNKNOWN/OTHER là trạng thái chuyển người, không tự tạo class	Cao
Q7 Rủi ro profile	Đồng ý cơ chế kiểm soát	Không đủ bằng chứng thì COLD_START/AMBIGUOUS; không tự áp profile gần nhất	Cao


V. Những điểm cần sửa trong ALN-CONS-071 trước khi chuyển thành tài liệu kiến trúc
Tôi đề nghị chỉnh 6 điểm.
Vị trí	Nội dung hiện tại	Nội dung cần sửa
§4.1	Vài chục mẫu rồi good enough	Tách development, calibration và gold; quy định gate
§4.1	VLM zero-shot vẽ nháp	Tách VLM class suggestion và localization; không giả định VLM định vị tốt
§4.2	Gold 20–30 ảnh	Chỉ là pilot; quy định phạm vi gold theo domain
§4.3	Đo đặc tính nền + vết rồi so profile	Tách Domain Profile và Defect Feature Profile
§4.3	Trong dải dùng profile cũ	Chỉ tái sử dụng phần đã chứng minh chuyển giao; không tự động chuyển toàn bộ ngưỡng
§4.3	Khác classes thì khai báo lớp mới	Phải qua UNKNOWN → human review → định nghĩa lớp → xác nhận

Tôi còn muốn bổ sung một nguyên tắc:

Một profile có thể được dùng lại cho phép đo nền nhưng chưa chắc được dùng lại cho quyết định lớp lỗi.

Ví dụ, dữ liệu mới có bề rộng sợi và phân bố màu gần LineVue A. Điều đó chỉ là bằng chứng dữ liệu nền tương tự LineVue A. Nó chưa chứng minh ngưỡng scratch, abrasion hoặc deposit của LineVue A áp dụng được cho dữ liệu mới.

VI. Lộ trình triển khai sau khi tư vấn
Tôi không khuyên xây cả hệ thống profile ngay lập tức. Nên chia thành các bước có thể kiểm chứng.
Ưu tiên	Hạng mục	Kết quả cần có	Điều kiện tiếp tục
P0	V4 annotation specification	Quy chuẩn nhãn, box, instance, UNKNOWN, provenance	Thước người được thống nhất
P0	ALN-317	Đo mọi RF proposal, chưa loại box	Có feature measurements và trạng thái hợp lệ
P0	Customer gold design	Cách chọn, khóa và đánh giá gold	Không rò dữ liệu
P1	Domain Profile v0.1	Hồ sơ nền Hydro/LineVue A/B/C	Có nguồn, video, số mẫu, version
P1	Defect Feature Profile v0.1	Hồ sơ đặc tính lỗi và nền khó	Có positive/negative, không chỉ mẫu lỗi
P1	EXP-121	Qwen local so với DINOv2	Kết quả trên video chưa dùng
P1	Profile matching pilot	MATCH/AMBIGUOUS/OUT_OF_DOMAIN	Không gán nhầm profile trong pilot
P2	Cold-start gate	Báo cáo good enough	Đạt điều kiện chuyển Stage 1
P2	Standard-based labels	Nhãn được người xác nhận	Có provenance và audit
P2	Train detector mới	Model mới so với baseline	Có phê duyệt EXP riêng

Điểm quan trọng: V4, ALN-317 và thiết kế gold có thể chuẩn bị song song. Nhưng không được lấy kết quả đo ALN-317 làm bằng chứng tự động loại box hoặc làm GT.

E3 và inspection_14 vẫn phải giữ vai trò tập được bảo vệ theo quyết định hiện có; không dùng chúng làm nguồn phát triển prompt, ngưỡng hay profile. Các tập đã được bảo vệ khác cũng phải giữ đúng phạm vi sử dụng đã phê duyệt. 

VII. Quyết định cuối cùng
DUYỆT CÓ ĐIỀU KIỆN ALN-CONS-071
Duyệt hướng kiến trúc và thiết kế nghiên cứu. Chưa duyệt thực thi toàn bộ các EXP hoặc tự động áp profile.

Được đồng ý:
- Cold start từ class card + prompt + model nền + pixel measurements + human review.
- Gold độc lập theo miền dữ liệu, không mượn GT Hydro để đánh giá LineVue.
- Hydro tiếp tục là nguồn tham khảo/pretraining/evaluation riêng.
- Có cơ chế so hồ sơ nền và hồ sơ đặc tính lỗi.
- Có trạng thái MATCH, NEAR_MATCH, AMBIGUOUS, OUT_OF_DOMAIN, COLD_START.
- Có UNKNOWN/OTHER để tránh ép mọi vùng vào lớp đã biết.
- Profile và ngưỡng phải có phiên bản, provenance và kiểm chứng.
Chưa được đồng ý tự động:
- Chọn Qwen 2B hoặc 4B làm model chính.
- Chuyển Stage 1 chỉ vì có vài chục mẫu.
- Dùng 20–30 ảnh làm gold nghiệm thu cuối cùng.
- Áp toàn bộ ngưỡng của profile cũ cho dữ liệu mới.
- Tự động khai báo lớp mới từ kết quả novelty.
- Tự động loại box dựa trên profile.
- Train RF-DETR mới khi chưa có phê duyệt EXP riêng.

Quan điểm kiến trúc cần giữ
Tôi muốn nhấn mạnh một điểm mà tôi nghĩ là rất quan trọng với tầm nhìn AutoLine:

AutoLine phải có khả năng học một miền dữ liệu mới mà không cần giả định rằng miền đó giống Hydro hoặc LineVue.

Khi dữ liệu mới vào, hệ thống cần biết:
1. Đây là loại dữ liệu nào?
2. Nó giống hoặc khác những profile nào?
3. Phép đo nào vẫn dùng được?
4. Ngưỡng nào cần hiệu chỉnh?
5. Có hiện tượng lỗi nào chưa có trong taxonomy?
6. Phần nào máy có thể đề xuất?
7. Phần nào phải nhờ con người xác nhận?
Nếu làm được điều đó, AutoLine không còn chỉ là một pipeline gán nhãn cho LineVue. Nó trở thành một hệ thống thích nghi theo miền dữ liệu, có tiêu chuẩn đo lường, có khả năng phát hiện điều chưa biết và có cơ chế học từ xác nhận của con người.

Đó là hướng tôi khuyến nghị chọn làm kiến trúc dài hạn.

Bước tiếp theo hợp lý: chuyển ALN-CONS-071 thành ALN-CONS-071 REPORT v1.0, giữ nguyên các câu hỏi Q1–Q7, bổ sung bảng quyết định, workflow 7 bước và schema profile tối thiểu ở trên. Đây là báo cáo tư vấn, chưa phải lệnh chạy EXP hay thay đổi quyết định hiện hành.