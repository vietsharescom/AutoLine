Tư vấn kiến trúc FID-000: một thước đo cho nhiều miền dữ liệu
Kết luận điều hành
Tôi ủng hộ quan điểm của Andy về một thước đo duy nhất cho toàn hệ thống, nhưng cần định nghĩa chính xác:
Một thước đo = một Measurement Standard bất biến, gồm định nghĩa metric, quy tắc ghép, đơn vị thống kê, cách tính độ bất định và quy tắc ra quyết định. Không có nghĩa là chỉ được phép có một con số, hoặc phải gộp tất cả dữ liệu thành một tập duy nhất.

Với AutoLine, tôi khuyến nghị chọn D làm nguyên tắc nghiệm thu an toàn, kết hợp cách trình bày của C để có một con số tổng hợp dễ hiểu. Cụ thể:
- Một FID-000 áp dụng cho mọi dataset và khách hàng.
- Mỗi miền dữ liệu được chấm riêng, không gộp dữ liệu thô để tính cổng.
- Cổng giao hàng chỉ YES khi miền khách hàng đích đạt yêu cầu; nếu sản phẩm cam kết hỗ trợ nhiều miền thì mọi miền nằm trong phạm vi cam kết phải đạt.
- Có thể trình bày một con số tổng hợp, nhưng nó chỉ là chỉ số tóm tắt, không thay thế các điều kiện nghiệm thu theo miền.
- Khách hàng mới được thêm vào danh sách miền cần nghiệm thu; không phải sửa định nghĩa FID-000.
Có một điểm quan trọng: không nên biến 30–50 ảnh LineVue thành lý do để tin rằng đã có 30–50 mẫu độc lập. Đơn vị thống kê phải là defect group hoặc cluster phù hợp, không phải số ảnh. Nếu số nhóm độc lập quá ít, kết quả đúng phải là INCONCLUSIVE, không được nới luật để có YES.

Q1. “Một thước đo cho cả hệ thống” nên hiểu là một bộ luật hay một con số duy nhất?
Quan điểm — Một bộ luật đo duy nhất, không bắt buộc một con số duy nhất.

Trong thực hành đánh giá ML, cần phân biệt ít nhất bốn lớp:
1. Metric definition: định nghĩa precision, recall, IoU, matching, aggregation.
2. Evaluation protocol: dataset nào, split nào, đơn vị nào được đánh giá.
3. Acceptance rule: điều kiện nào để đạt hoặc không đạt.
4. Reporting: trình bày kết quả theo dataset, class, video, cable và miền.
Đây là những thành phần liên quan nhưng không đồng nhất. Một chuẩn đo lường thống nhất có thể được áp dụng trên nhiều tập đánh giá mà không yêu cầu gộp chúng thành một tập.

Với AutoLine, FID-000 nên là chuẩn đo lường và ra quyết định chung. FID-001 và FID-002 chỉ định cách tạo tập chấm hợp lệ cho từng dataset. Chúng không được tự định nghĩa lại metric hoặc ngưỡng của FID-000.

Lý do

Đầu ra giống nhau — box có class — không có nghĩa đầu vào có cùng phân bố. Model có thể phát hiện tốt trên nền xanh Hydro nhưng thất bại trên nền cỏ, đất và giá kim loại của LineVue. Một con số gộp có thể che mất sự khác biệt này.

Vì vậy, “một thước” phải là một hệ quy tắc có thể tái sử dụng, không phải một phép cộng dữ liệu.

Chỗ đề xuất hiện tại có thể sai

Bản nháp FID-000 đang nói “đơn vị = nhóm vết”, nhưng một số metric như precision theo box và matching Hungarian thực chất được tính trên prediction/ground-truth boxes ở từng frame. Cần phân biệt:
- Đơn vị matching: frame và box.
- Đơn vị tổng hợp: group hoặc group–class.
- Đơn vị phân tầng báo cáo: class, video, cable, dataset/domain.
- Đơn vị bootstrap: group/cluster hoặc cấu trúc phân cấp phù hợp.
Nếu không phân biệt các tầng này, câu “đơn vị = nhóm vết” sẽ quá đơn giản và có thể dẫn đến code tính metric sai.

Nguồn
- NIST AI Risk Management Framework — Measure: khung quản trị rủi ro AI nhấn mạnh việc đo lường, đánh giá và ghi nhận rủi ro trong bối cảnh triển khai; không quy định một con số tổng hợp duy nhất cho mọi miền.
- NIST AI RMF Playbook: hướng dẫn thực hành về đo lường và đánh giá theo bối cảnh sử dụng.
Độ tin cậy: Cao về nguyên tắc phân biệt metric, protocol, acceptance và reporting; các nguồn này là khung quản trị, không phải tiêu chuẩn chuyên biệt cho cable-defect detection.
Q2. Nên chọn A, B, C hay D cho cổng nghiệm thu?
Quan điểm — Chọn A cho giai đoạn hiện tại; sử dụng nguyên tắc D khi AutoLine tuyên bố hỗ trợ nhiều miền triển khai. Không chọn B hoặc C làm cổng chính.

Đây là một điểm cần phân biệt rất kỹ: Hydro là source/development domain, còn LineVue là target/customer domain. Không phải cứ có hai dataset thì cả hai tự động có vai trò ngang nhau trong cổng nghiệm thu sản phẩm.
Vì sao tôi chọn A ở giai đoạn hiện tại?
Mục tiêu giao hàng hiện tại là hệ thống hoạt động được trên dữ liệu khách hàng đầu tiên.
- Hydro giúp huấn luyện, phát triển, so sánh và theo dõi model.
- LineVue GOLD cung cấp bằng chứng model có hoạt động trên điều kiện thực tế của khách hàng hay không.
- Model có thể đạt kết quả tốt trên Hydro nhưng thất bại trên LineVue do domain shift.
- Kết quả Hydro tốt không thể bù cho kết quả LineVue không đạt.
Vì vậy, cổng Good enough? phải đặt trên LineVue GOLD.

Hydro holdout vẫn rất cần thiết, nhưng có vai trò khác: kiểm tra model không suy giảm bất thường trên source domain, hỗ trợ nghiên cứu và phát hiện regression. Nó không nên được cộng vào cổng nghiệm thu LineVue.
Khi nào D mới là lựa chọn đúng?
Giả sử AutoLine sau này tuyên bố:
Phiên bản AutoLine này hỗ trợ ba điều kiện triển khai: Hydro-like laboratory, LineVue outdoor và Customer-3 industrial environment.

Lúc đó, không thể chỉ nghiệm thu trên Customer-3 rồi tuyên bố toàn hệ thống đạt. Cần áp dụng nguyên tắc:
\[
\text{Release YES} \iff \text{mọi miền trong phạm vi cam kết đều đạt}
\]

Đây là D, nhưng chỉ áp dụng cho các miền triển khai nằm trong phạm vi hỗ trợ đã công bố, không phải mọi dataset từng được dùng trong nghiên cứu.
So sánh bốn phương án
Phương án	Tôi đánh giá	Lý do
A — Cổng trên target customer	Chọn hiện tại	Đo đúng môi trường giao hàng
B — Gộp dữ liệu thô	Không chọn	Dataset lớn có thể che dataset nhỏ
C — Macro-average theo domain	Chỉ để tham khảo	Trung bình vẫn có thể che một miền thất bại
D — Mọi miền triển khai phải đạt	Chọn khi mở rộng	Phù hợp với sản phẩm tuyên bố hỗ trợ nhiều miền

Một điểm có thể khiến Andy đang hiểu quá rộng: D không có nghĩa mọi dataset nghiên cứu đều phải đạt. D chỉ áp dụng cho các domain được tuyên bố là supported deployment domains. Hydro có thể vẫn là benchmark nghiên cứu mà không phải miền sản phẩm cam kết triển khai.

Nguồn
- NIST AI RMF — Measure Playbook: yêu cầu xem xét external validity, điều kiện sử dụng thực tế và đánh giá gần với deployment setting. 
  AIRC+1
- Rethinking the Evaluation Protocol of Domain Generalization — CVPR 2024: đề xuất đánh giá trên nhiều test domains và cảnh báo rủi ro lựa chọn model dựa vào test domain. 
  Open Access CVF
Độ tin cậy: Cao về lựa chọn target-domain acceptance và không dùng source-domain score để bù target-domain failure. Không có chuẩn ngành nào bắt buộc mọi dự án phải chọn đúng A hoặc D; đây là quyết định kiến trúc dựa trên phạm vi sản phẩm cam kết.

Q3. Nếu gộp B hoặc C, làm sao tránh miền lớn và dễ che miền nhỏ và khó?
Quan điểm — Không dùng B hoặc C làm cổng nghiệm thu. Có thể dùng macro-average và worst-domain để báo cáo, nhưng cổng nên dựa trên từng miền.
3.1. Vì sao B nguy hiểm?
Giả sử:
- Hydro có 190 defect groups.
- LineVue có 30 defect groups.
- Model đạt recall 0,90 trên Hydro.
- Model chỉ đạt recall 0,20 trên LineVue.
Nếu gộp theo số group, kết quả xấp xỉ:
\[
R_{\text{pooled}} =
\frac{190(0.90)+30(0.20)}{220}
\approx 0.805
\]

Model có thể trông rất tốt dù thất bại trên khách hàng.

Đây chính là vấn đề mà số liệu 125/137 boxes rơi ngoài cable trong thử nghiệm transfer trước đây cảnh báo. Tỷ lệ đó không phải metric nghiệm thu cuối cùng, nhưng là bằng chứng thực tế rằng source-domain performance không đại diện cho target-domain performance.
3.2. C có tốt hơn B không?
Có, nhưng chưa đủ để làm cổng.

Macro-average theo miền:
\[
R_{\text{macro-domain}} =
\frac{R_1+R_2+\cdots+R_D}{D}
\]

Mỗi domain có trọng số bằng nhau, không phụ thuộc số lượng mẫu.

Nhưng nếu có 5 domain:
Domain	Recall
D1	0,95
D2	0,92
D3	0,91
D4	0,90
D5	0,20

Macro-average vẫn khoảng 0,776. Một domain thất bại nghiêm trọng vẫn có thể bị che.
3.3. Cách làm tôi khuyến nghị: ba tầng báo cáo
Tầng	Cách tính	Mục đích
Per-domain	Tính riêng từng domain	Biết model hoạt động ở đâu
Macro-domain	Trung bình các domain	Theo dõi xu hướng chung
Worst-domain	Domain có kết quả thấp nhất	Phát hiện miền yếu nhất

Cổng D dùng tầng per-domain, hoặc worst-domain khi cần một con số tổng hợp. Macro-domain chỉ dùng để theo dõi xu hướng, không dùng để thay thế điều kiện đạt của từng domain.

Có thể biểu diễn cổng theo dạng:
\[
G = \min_{d \in D_{\text{supported}}} S_d
\]

Trong đó \(S_d\) là điểm hoặc mức đạt của domain \(d\). Tuy nhiên, với AutoLine có ba điều kiện recall, coverage và precision, tôi không khuyến nghị tự ý cộng ba metric thành một điểm duy nhất. Nên định nghĩa \(S_d\) là trạng thái đạt/không đạt/không đủ bằng chứng theo cả ba điều kiện.

Nguồn
- NIST AI RMF — Measure: khuyến nghị disaggregated evaluation, kiểm tra tính đại diện và hiệu lực ngoài bối cảnh đo lường. 
  AIRC
- Lost Domain Generalization Is a Natural Consequence of Lack of Training Domains — AAAI 2024: phân tích giới hạn của generalization khi có ít training domains. 
  AAAI Publications
Độ tin cậy: Cao về nguy cơ gộp dữ liệu che giấu domain failure; vừa về việc lựa chọn chính xác công thức worst-domain vì đó là lựa chọn thiết kế acceptance, không phải công thức bắt buộc chung cho mọi ngành.
Q4. Khi thêm khách hàng thứ hai, thứ ba, FID-000 nên tiến hóa thế nào?
Quan điểm — FID-000 không thay đổi định nghĩa metric chỉ vì có khách hàng mới. Thứ thay đổi là danh mục domain và các bộ evaluation được đăng ký.

Tôi đề nghị AutoLine quản lý theo mô hình Measurement Standard + Evaluation Domain Registry.
4.1. Phân biệt ba loại dataset/domain
Loại	Ví dụ	Vai trò
Source / Development	Hydro	Huấn luyện, phát triển, benchmark
Customer Acceptance	LineVue GOLD	Cổng nghiệm thu khách hàng
Supported Domain	Customer-2 GOLD, Customer-3 GOLD	Các miền AutoLine cam kết hỗ trợ

Một khách hàng mới không tự động trở thành supported domain ngay khi nhận được dữ liệu. Phải có bước xác nhận phạm vi hỗ trợ và xây dựng bộ kiểm đủ chất lượng.
4.2. Quy trình thêm domain mới
1. Register domain
   
   Ghi nhận camera, điều kiện quay, cable type, lighting, background, video source và đặc điểm dữ liệu.
2. Create independent GOLD
   
   Chọn video holdout, annotation theo chuẩn FID-000, không cho phép training hoặc tuning trên GOLD.
3. Check representativeness
   
   Đánh giá số lượng defect groups, class coverage, clean/negative examples, chất lượng annotation và điều kiện acquisition.
4. Add to supported-domain scope
   
   Chỉ khi có đủ bằng chứng và quyết định chính thức mới đưa domain vào phạm vi cam kết.
5. Run acceptance
   
   Chấm theo cùng FID-000, lưu kết quả riêng, không sửa ngưỡng để phù hợp với domain mới.

4.3. Làm sao giữ khả năng so sánh qua thời gian?
Đây là điều tôi xem là bắt buộc:
- Giữ nguyên phiên bản FID-000 khi chỉ thêm dataset mới.
- Giữ nguyên các GOLD đã khóa; không sửa annotation âm thầm.
- Nếu cần sửa lỗi annotation, tạo version mới và ghi rõ thay đổi.
- So sánh model mới và cũ trên cùng một GOLD version, cùng split, cùng inference configuration và cùng threshold.
- Không so trực tiếp số tổng hợp của danh sách domain khác nhau.
Ví dụ:
Model	Hydro holdout v1	LineVue GOLD v1	Customer-2 GOLD v1
Model v1	0,90	0,55	Chưa có
Model v2	0,88	0,76	Chưa có
Model v3	0,89	0,74	0,81

Model v3 có thêm Customer-2 không làm thay đổi kết quả lịch sử của Hydro và LineVue. Chỉ có phạm vi nghiệm thu tổng thể thay đổi.
4.4. Một điều cần cảnh giác
Nếu model v2 được fine-tune trên LineVue TRAIN, thì kết quả LineVue GOLD của v1 và v2 vẫn có thể so sánh được nếu cùng GOLD và protocol. Nhưng không được dùng chính GOLD để chọn model v2, chọn threshold hoặc quyết định hyperparameter.

Nếu GOLD đã bị sử dụng nhiều lần để ra quyết định phát triển, cần xem xét nguy cơ overfitting vào test set dù không có gradient training trực tiếp.

Nguồn
- NIST AI RMF — Measure: đo lường external validity, theo dõi data/model drift và đánh giá trước/sau triển khai. 
  AIRC+1
- CVPR 2024 — Rethinking the Evaluation Protocol of Domain Generalization: cảnh báo model selection dựa vào test domain có thể gây leakage. 
  Open Access CVF
Độ tin cậy: Cao về nguyên tắc giữ test set độc lập và quản lý version; vừa về quy trình domain registry cụ thể vì đây là đề xuất kiến trúc AutoLine.

Q5. Làm sao trình bày một con số cho chủ dự án và khách hàng mà không che miền yếu?
Quan điểm — Có thể có một con số headline, nhưng không được biến nó thành một phép trung bình che lỗi.

Tôi đề xuất giao diện báo cáo gồm ba phần:
1. Một trạng thái tổng thể.
2. Một chỉ số headline.
3. Bảng chi tiết per-domain và per-class.
5.1. Headline nên là “Release Gate”, không phải pooled accuracy
Ví dụ:
AutoLine Model v2.3 — Acceptance Summary
Release status
INCONCLUSIVE

1 / 2
Supported domains đã đạt đầy đủ điều kiện nghiệm thu

| Domain | Recall nhóm | Coverage | Precision | Kết luận |
|---|---:|---:|---:|---|
| LineVue | 0,72 | 0,69 | 0,48 | YES |
| Customer-2 | 0,51 | 0,43 | INCONCLUSIVE |

Số liệu minh họa, không phải kết quả AutoLine thực tế.

Ở đây, một con số headline là 1/2 supported domains passed, không phải điểm trung bình.
5.2. Nếu Andy thực sự muốn một số liên tục duy nhất
Có thể dùng Worst-domain Gate Margin:
\[
M = \min_{d \in D} \min_{j \in \{R,C,P\}}
\left(LCB_{95\%,d,j}-T_j\right)
\]

Trong đó:
- \(d\): domain.
- \(j\): recall nhóm, coverage recall, precision.
- \(LCB\): cận dưới KTC 95%.
- \(T_j\): ngưỡng tương ứng.
Cách diễn giải:
- \(M \geq 0\): tất cả miền và metric đều đạt theo cận dưới.
- Một metric có cận trên dưới ngưỡng: có bằng chứng không đạt.
- Các trường hợp còn lại: chưa đủ bằng chứng.
Điểm này không cho phép miền tốt bù miền kém. Nó cũng không yêu cầu gộp dữ liệu.

Tuy nhiên, tôi không đề nghị biến \(M\) thành metric chất lượng model. Nó chỉ là chỉ số trạng thái cổng nghiệm thu. Nếu có miền thiếu dữ liệu, phải báo INCONCLUSIVE; không được loại miền đó ra khỏi phép min rồi tuyên bố PASS.
5.3. Đề xuất cho dashboard AutoLine
Mục	Giá trị
Overall release gate	YES / NO / INCONCLUSIVE
Supported domains passed	2/3
Worst-domain gate margin	-0,07
Worst-performing domain	Customer-2
Critical class failures	1
Evaluation protocol	FID-000 v1.0
GOLD versions	LV-GOLD-v1, C2-GOLD-v1, C3-GOLD-v1

Như vậy Andy và khách có thể nhìn thấy một kết quả tổng thể, nhưng vẫn truy được miền nào đang kéo hệ thống xuống.

Nguồn
- COCO Detection Evaluation: một benchmark object detection sử dụng nhiều metric song song, gồm AP, AP ở các ngưỡng IoU, AP theo scale và AR. Điều này cho thấy một chuẩn đánh giá không nhất thiết chỉ có một metric. 
  cocodataset.org
- NIST AI RMF — Measure: khuyến nghị báo cáo các metric phù hợp bối cảnh và đánh giá external validity. 
  AIRC
Độ tin cậy: Cao về cách trình bày đa metric và trạng thái nghiệm thu; vừa về công thức Gate Margin vì đây là chỉ số tổng hợp tôi đề xuất, không phải metric tiêu chuẩn đã được COCO hoặc NIST quy định.
Q6. Kế hoạch thử nghiệm ở §1.5 còn thiếu hoặc sai gì? Tôi sẽ làm khác thế nào?
Quan điểm — Hướng thử nghiệm đúng, nhưng chưa đủ để lựa chọn A/B/C/D một cách khoa học. Tôi sẽ giữ bước 1, sửa bước 2 và bổ sung một bước xác nhận tính hợp lệ của bộ kiểm LineVue.

Có sáu vấn đề cần xử lý.
6.1. Vấn đề thứ nhất: 30–50 ảnh không đồng nghĩa 30–50 mẫu độc lập
Đây là điểm tôi muốn nhấn mạnh nhất.

LineVue có ảnh từ video. Nhiều ảnh có thể là các frame liên tiếp của cùng một defect. Nếu lấy 50 ảnh nhưng chỉ có 5 damage sites thì sample size thống kê gần với 5 groups hơn là 50 ảnh.

Cần ghi nhận riêng:
Đơn vị	Ý nghĩa
Image/frame	Ảnh đầu vào
Box	Một annotation trên một frame
Defect group	Một vị trí hư hỏng được theo dõi qua nhiều frame
Group–class pair	Một defect group mang một class
Video	Một đơn vị acquisition
Video cluster	Các video liên quan phải giữ cùng split nếu chia sẻ defect hoặc nội dung

Đặc biệt, nếu cùng một defect được quay ở nhiều video, chia video holdout chưa chắc đã tránh leakage. Cần tạo quan hệ group–video và kiểm tra connected components trước khi chốt split.

Khuyến nghị: không dùng tiêu chí “30–50 ảnh” để xác nhận GOLD đủ điều kiện nghiệm thu. Dùng số lượng group, số group theo class, số video, số clean groups/frames đã được xác nhận và mức độ đa dạng acquisition.
6.2. Vấn đề thứ hai: 3 metric hiện tại chưa mô tả hết chất lượng box detector
Tôi đồng ý với ba metric:
- Group Recall.
- Coverage Recall.
- Box Precision.
Nhưng cần định nghĩa lại rất chặt.

A. Group Recall

Nên tính theo group–class pair, không chỉ theo group.

Ví dụ: một defect group có broken strand và deposit. Model chỉ phát hiện broken strand thì không thể coi toàn group đã được phát hiện hoàn toàn.

Một cách định nghĩa:
\[
R_{\text{group}} =
\frac{\text{số group–class pairs được phát hiện}}
{\text{tổng group–class pairs}}
\]

Cần định nghĩa trước điều kiện một group–class pair được coi là detected: có ít nhất một prediction đúng class, trên frame được chỉ định, đạt IoU tối thiểu với ground truth.

B. Coverage Recall

Nên giữ đúng ý tưởng đo khả năng bao phủ vết lỗi qua nhiều frame/pass:
\[
R_{\text{coverage}} =
\frac{\text{số GT boxes được match}}
{\text{tổng GT boxes}}
\]

Nhưng không nên chỉ công bố một tỷ lệ pooled. Cần tính per-group và per-pass trước, sau đó macro-average để các group dài không lấn át group ngắn.

C. Box Precision
\[
P_{\text{box}} =
\frac{TP}{TP+FP}
\]

Metric này đo độ tin cậy của các box model đưa ra. Tuy nhiên, nó có thể bị ảnh hưởng bởi số lượng frame, độ dày annotation và cách lấy mẫu clean frames.

Tôi đề nghị bổ sung chỉ số vận hành:
- False positives trên mỗi frame clean đã xác nhận.
- Tỷ lệ frame clean có ít nhất một false positive.
- False positives theo video hoặc đơn vị chiều dài cable nếu có thông tin chiều dài thực.
Đây là những chỉ số rất có ý nghĩa với khách hàng: họ không chỉ quan tâm model tìm thấy lỗi mà còn quan tâm số box sai phải xóa.
6.3. Vấn đề thứ ba: Hungarian matching không tự động là lựa chọn đúng nhất
Bản nháp đang chọn Hungarian 1–1 theo IoU 0,5. Tôi không phản đối, nhưng cần xác định rõ:
- Matching có bắt buộc đúng class không?
- Nếu prediction sai class nhưng đúng vị trí, tính là FP + FN hay chỉ sai class?
- Một GT box có nhiều prediction thì chỉ một prediction được TP, các prediction còn lại là FP?
- Một prediction có thể khớp nhiều GT boxes không? (Không.)
- Matching được thực hiện độc lập trên từng frame và class hay trên cả group?
Với bài toán detector, quy trình COCO dùng matching theo confidence và IoU, đồng thời tính AP trên nhiều ngưỡng IoU chứ không chỉ một ngưỡng. 
cocodataset.org


Nếu AutoLine dùng Hungarian, nên định nghĩa đây là fixed-operating-point evaluation để chấm một cấu hình inference cụ thể, không được gọi kết quả đó là COCO AP.

Tôi đề xuất:
1. Matching theo từng frame.
2. Matching theo class; sai class được tính là một FP và một FN.
3. Một-to-one matching.
4. Chỉ chấp nhận cặp có IoU ≥ 0,5.
5. Thuật toán phải ưu tiên tối đa số cặp hợp lệ, sau đó mới tối ưu tổng IoU. Không chỉ tối đa tổng IoU một cách mù quáng.
6. Cố định confidence threshold trước khi chạy GOLD.
Ngoài ra, nên báo cáo IoU 0,5 là metric chính theo yêu cầu hiện tại và IoU 0,75 như một kiểm tra localization nghiêm ngặt. Không nhất thiết phải thay toàn bộ FID-000 bằng COCO AP, nhưng nên tránh chỉ có một ngưỡng IoU khiến model định vị box quá rộng vẫn có vẻ tốt.
6.4. Vấn đề thứ tư: Bootstrap theo group cần tính đến cấu trúc cable/video
Bootstrap theo group tốt hơn bootstrap theo frame, nhưng Hydro có bằng chứng phụ thuộc theo cable. LineVue cũng có nhiều frames trong cùng video.

Nếu bootstrap từng group độc lập hoàn toàn, confidence interval có thể quá hẹp khi các group cùng chịu ảnh hưởng của camera, lighting hoặc acquisition condition.

Tôi đề xuất:
- LineVue: bootstrap theo video hoặc video cluster nếu có đủ số video độc lập; giữ nguyên các groups trong video.
- Hydro: báo cáo group bootstrap như phân tích chính, kèm phân tích độ nhạy theo cable. Chỉ có ba cable nên không thể coi cluster bootstrap ở cấp cable là ước lượng ổn định.
- Nếu số video hoặc cable quá ít, phải ghi rõ giới hạn của confidence interval.
Không nên tuyên bố KTC 95% là bằng chứng chính xác tuyệt đối. KTC chỉ phản ánh bất định theo mô hình lấy mẫu và đơn vị bootstrap đã chọn.
6.5. Vấn đề thứ năm: Test canary cần kiểm tra nhiều hơn công thức
Tôi đồng ý với việc xây dựng canary tests, nhưng cần mở rộng.
Canary	Input dựng tay	Kết quả bắt buộc
C01	Một GT, một prediction đúng	1 TP
C02	Một GT, không có prediction	1 FN
C03	Một prediction không có GT	1 FP
C04	Hai GT, hai prediction khớp	2 TP
C05	Hai prediction cùng khớp một GT	1 TP, 1 FP
C06	Prediction đúng vị trí nhưng sai class	1 FP + 1 FN
C07	IoU đúng bằng 0,5	Theo quy tắc boundary đã khóa
C08	IoU dưới 0,5	Không match
C09	Một group nhiều frames, chỉ một frame phát hiện	Group detected, coverage không được tự động thành 100%
C10	Một group có hai classes	Tính riêng hai group–class pairs
C11	Group xuất hiện ở nhiều video	Split leakage phải được phát hiện
C12	Group cùng video nhưng nhiều pass	Không được tách group sang train/test
C13	Group có zero prediction	Không chia cho 0 hoặc bỏ khỏi mẫu số
C14	Domain có quá ít groups	Trạng thái INCONCLUSIVE
C15	Một domain đạt, một domain không đạt	Gate D không được YES
C16	Thêm domain mới	Metric và ngưỡng FID-000 không thay đổi

Cần thêm các test cho bootstrap, KTC và ba trạng thái:
- KTC hoàn toàn trên ngưỡng → YES.
- KTC hoàn toàn dưới ngưỡng → NO.
- KTC cắt qua ngưỡng → INCONCLUSIVE.
- Không đủ group count → INCONCLUSIVE.
- Một trong các metric bắt buộc INCONCLUSIVE → domain không được YES.
6.6. Vấn đề thứ sáu: So sánh A/B/C/D bằng ba model chưa đủ để chứng minh phương án nào tốt hơn
Ba model zero-shot, model cũ và model train Hydro là lựa chọn hợp lý để tạo các trường hợp hiệu suất khác nhau. Nhưng không bảo đảm chúng sẽ tạo ra đầy đủ tình huống cần thiết để kiểm tra khả năng che lỗi.

Tôi đề nghị thêm synthetic counterexamples:
- Model tốt trên Hydro, rất kém trên LineVue.
- Model trung bình trên cả hai.
- Model tốt trên LineVue nhưng kém trên Hydro.
- Model tốt trên tất cả.
- Model có recall cao nhưng precision thấp.
- Model có group recall tốt nhưng coverage kém.
- Model đạt metric tổng nhưng một class thất bại.
Những trường hợp này giúp kiểm tra logic cổng có hoạt động đúng không, mà không phải phụ thuộc vào việc model thật có tình cờ tạo ra kết quả như mong muốn.

7. Kế hoạch thử nghiệm sửa đổi tôi đề xuất
Tôi sẽ tổ chức thành ba giai đoạn.
Giai đoạn 1
FID-000 v1.0 — Measurement Standard & Canary

Không cần GPU, không cần model, không cần LineVue GOLD hoàn chỉnh.

Deliverables:
- Metric definitions và công thức chính thức.
- Matching specification.
- Group-level aggregation.
- Bootstrap và confidence interval specification.
- YES / NO / INCONCLUSIVE.
- Canary suite C01–C16.
- Versioned code và reproducible test report.
Mục tiêu: chứng minh thước đo được triển khai đúng, không chứng minh model đủ tốt.


Giai đoạn 2
FID-001 / FID-002 — Evaluation Dataset Readiness
- Hydro: khóa split manifest và xác minh group/cluster leakage.
- LineVue: chọn video holdout và kiểm tra các group xuất hiện xuyên video.
- Andy annotation theo cùng taxonomy và annotation guideline.
- Kiểm tra annotation consistency và adjudication.
- Đếm số independent groups theo class, video, acquisition context.
- Xác nhận có đủ clean samples đã được kiểm tra.
Mục tiêu: chứng minh tập chấm có chất lượng và đại diện đủ cho mục đích đánh giá.


Giai đoạn 3
Acceptance Policy Validation — A/B/C/D
- Dùng kết quả model thật khi có.
- Bổ sung synthetic counterexamples.
- Tính cả A/B/C/D trên cùng prediction artifacts.
- Đối chiếu trường hợp domain yếu bị gộp che khuất.
- Kiểm tra thêm domain mới mà không sửa FID-000.
- Chốt policy và tạo decision record.
Mục tiêu: xác nhận chính sách nghiệm thu hoạt động đúng trong các tình huống thực tế và tình huống biên.


Điểm sửa lớn so với kế hoạch ban đầu: Tôi sẽ không chờ có 3 model và 30–50 ảnh LineVue mới kiểm chứng logic A/B/C/D. Có thể kiểm chứng phần lớn acceptance logic ngay bằng canary/synthetic results. Dữ liệu thật sau đó dùng để xác nhận tính hữu ích của policy, không phải để phát hiện lỗi logic cơ bản.

8. Những chỗ tôi cho rằng bản đề xuất của Andy có thể đang sai
Đây là các điểm tôi muốn đưa vào biên bản tư vấn, không nên bỏ qua:
Nội dung hiện tại	Vấn đề	Điều chỉnh
“Một thước” đồng nghĩa một con số	Nhầm metric standard với aggregation	Một standard, nhiều metric và nhiều báo cáo
FID-000 đơn vị = group	Quá đơn giản cho box detector	Phân tầng frame/box/group/group–class/domain
Group Recall tính theo group	Có thể bỏ sót class trong group đa nhãn	Ưu tiên group–class recall
Coverage Recall pooled theo box	Group dài và video nhiều frame có thể lấn át	Macro-average theo group/pass
Box Precision là đủ để đo false positive	Chưa đo false positives trên cable sạch	Thêm clean-frame false-positive rate
Hungarian IoU 0,5 là chuẩn chung	Không tương đương COCO AP	Định nghĩa fixed-threshold metric riêng
Bootstrap theo group là đủ	Có thể còn phụ thuộc video/cable	Phân tích cấu trúc phân cấp và sensitivity
30–50 ảnh là đủ để đánh giá	Không phản ánh số defect groups độc lập	Xác định sample size theo groups/classes/videos
Video holdout tự động chống leakage	Cùng defect có thể xuất hiện ở nhiều video	Split theo group-video connected components
D phải áp dụng cho mọi dataset	Hydro có thể chỉ là source benchmark	D chỉ áp dụng cho supported deployment domains
Thêm khách hàng mới có thể gộp số	Làm thay đổi composition của benchmark	Giữ từng domain score và registry version


9. Quyết định kiến trúc cuối cùng tôi khuyến nghị
FID-000 — One Measurement Standard
Khuyến nghị thông qua
Một bộ luật đo lường duy nhất, áp dụng cho tất cả dataset và khách hàng.
Thành phần	Quyết định
Metric definitions	Một bộ chung
Matching	Một quy tắc chung
IoU	Một quy tắc chung
Group/class aggregation	Một quy tắc chung
Bootstrap/CI	Một framework chung, resampling phù hợp cấu trúc dataset
YES/NO/INCONCLUSIVE	Một logic chung
Dataset split	Protocol riêng theo dataset
Báo cáo	Luôn riêng từng dataset/domain
Release gate hiện tại	A — LineVue GOLD
Release gate tương lai	D — mọi supported deployment domains
Pooled metric	Chỉ tham khảo, không thay thế gate


Một quyết định bổ sung rất quan trọng
Tôi đề nghị FID-000 quy định:

Không thay đổi FID-000 chỉ vì một domain không đạt.

Nếu LineVue không đạt, AutoLine phải cải thiện model, dữ liệu hoặc phạm vi sử dụng. Không được hạ ngưỡng, đổi metric, đổi cách matching hoặc đổi cách bootstrap để làm kết quả thành YES.

Chỉ được sửa FID-000 khi có lý do kỹ thuật chính đáng, có version mới, có migration analysis và phải tính lại kết quả cũ trên cùng prediction artifacts nếu muốn so sánh.
Phân loại nguồn và độ tin cậy
Nhận định	Cơ sở	Độ tin cậy
Đánh giá phải phù hợp deployment context	NIST AI RMF	Cao
Nên báo cáo nhiều metric thay vì chỉ một số	COCO detection evaluation	Cao
Domain shift cần được đánh giá trên nhiều domain	CVPR 2024, AAAI 2024	Cao
A hiện tại, D khi mở rộng supported domains	Suy luận kiến trúc AutoLine	Cao
Worst-domain Gate Margin	Đề xuất riêng cho AutoLine	Vừa
Group–class recall và macro group-pass coverage	Đề xuất metric riêng cho bài toán này	Vừa–cao; cần canary và đối chiếu chuyên gia

Nguồn tham khảo chính:
- NIST AI RMF — Measure
- NIST AI RMF Core
- COCO Detection Evaluation
- CVPR 2024 — Rethinking the Evaluation Protocol of Domain Generalization
- AAAI 2024 — Lost Domain Generalization Is a Natural Consequence of Lack of Training Domains
Kết luận ngắn gọn: Andy đúng khi muốn AutoLine chỉ có một thước đo. Nhưng “một thước” phải là một bộ luật đo bất biến, không phải một con số pooled. Tôi chọn A cho LineVue hiện tại, D cho toàn bộ các miền triển khai được cam kết trong tương lai. Đây là cách giữ được ý tưởng “một thước cho toàn hệ thống” mà không hy sinh tính an toàn khi model chuyển từ Hydro sang môi trường khách hàng.