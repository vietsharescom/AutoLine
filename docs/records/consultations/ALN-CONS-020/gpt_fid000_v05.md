CROSS-CHECK ALN-FID-000 v0.5 — trước khi code
Tôi đồng ý với tiền đề của Andy: FID-000 phải là thước đo gốc. Không có thước đo được định nghĩa đúng thì không thể biết mô hình tốt hay kém, cũng không thể so sánh các lần cải tiến một cách có ý nghĩa. FID-005 chỉ triển khai nền tảng đo; nó không được tự quyết định lại đại lượng, mẫu số hay luật nghiệm thu của FID-000.

Hướng thiết kế đúng
 Chưa nên code nguyên trạng


Kết luận của tôi: giữ FID-000 v0.5 làm hợp đồng đo đã được duyệt, nhưng cần xử lý một số điểm P0 trước khi đóng băng giao diện code. Đây không phải lý do để mở lại toàn bộ các quyết định Andy đã duyệt. Các điểm cần sửa chủ yếu là làm cho luật đã duyệt đủ chính xác để hai người triển khai độc lập sẽ cho cùng một kết quả, và để không vô tình đánh giá mô hình bằng một mẫu số sai.

Tôi chia nhận xét thành:
- P0 — phải làm rõ trước khi code, vì ảnh hưởng trực tiếp đến tính đúng của phép đo hoặc khả năng nghiệm thu.
- P1 — cần bổ sung trước khi công bố kết quả chính thức, nhưng không nhất thiết chặn việc dựng bộ khung.
- Đã đúng — nên giữ nguyên, không cần thiết kế lại.

1. P0 — Các vấn đề phải xử lý trước khi code
P0-1. K-fold Hydro đang có nguy cơ nhập nhằng giữa tập hiệu chỉnh và phần chấm
Đây là vấn đề nghiêm trọng nhất trong §3.1.

Tài liệu nói Hydro dùng 5-fold theo cụm. Mỗi fold có:
- Train: 4/5.
- Validation = tập hiệu chỉnh Hydro.
- Phần chấm: 1/5.
Nhưng cách trình bày hiện tại chưa xác định rõ validation được lấy từ 4/5 phần train hay chính là 1/5 phần chấm.

Hai cách này khác nhau hoàn toàn:
Cách hiểu	Hệ quả
Validation nằm trong 4/5 train	Đúng hướng nested calibration; 1/5 còn lại được giữ độc lập để chấm
Validation chính là 1/5 phần chấm	Dùng dữ liệu chấm để chọn checkpoint/ngưỡng; kết quả k-fold bị nhiễm selection bias

FID-005 v1.2 đã yêu cầu nested grouped calibration bên trong outer train. Vì vậy FID-000 phải khớp với quy tắc đó.

Đề nghị sửa sơ đồ và câu chữ theo cấu trúc sau:
Outer fold:
  4/5 clusters → outer-train
      ├─ inner-train
      └─ inner-validation
           → chọn cấu hình / checkpoint / confidence threshold

  1/5 clusters → outer-scoring
      → chỉ chấm, không dùng để chọn cấu hình

Gộp dự đoán outer-scoring của 5 folds:
  → mỗi group được chấm đúng 1 lần


Nếu một nhóm/cụm đã được dùng để chọn cấu hình thì không được đồng thời đóng vai trò phần chấm độc lập của outer fold.
- Mức độ: P0.
- Tác động: Có thể làm kết quả Hydro lạc quan giả tạo nếu hiểu sai.
- Phạm vi sửa: §3.1, sơ đồ, bảng vai trò tập dữ liệu, và canary liên quan.
P0-2. Workflow Coverage có thể bỏ qua chính những lỗi mà quy trình thu gọn đã loại ra
Định nghĩa hiện tại:
- Raw-frame Coverage: trên mọi khung có gold.
- Workflow Coverage: chỉ trên những khung thực sự được đưa cho người sửa sau EXP-001.
Định nghĩa này đo được hai đại lượng khác nhau, nhưng có một rủi ro:

Nếu bước thu gọn loại mất một khung có vết thật, khung đó không nằm trong mẫu số Workflow Coverage.

Ví dụ:
- Raw có 10 khung chứa gold.
- Hệ thống chỉ đưa 5 khung cho người sửa.
- Trong 5 khung được đưa, model hoặc workflow giữ được toàn bộ box.
- Workflow Coverage có thể đạt 100%, trong khi 5 khung bị loại chứa các vết thật chưa từng được đưa cho người sửa.
Khi đó Workflow Coverage cao không chứng minh workflow bảo toàn được các vết cần xử lý.

Tôi không đề nghị bỏ Workflow Coverage. Tôi đề nghị thêm một phép đo bảo toàn đầu vào qua bước thu gọn:
Đại lượng	Câu hỏi trả lời
Raw-frame Coverage	Model phát hiện được bao nhiêu box gold trên dữ liệu gốc?
Workflow Coverage	Trên các khung được đưa cho người sửa, chất lượng nháp ra sao?
Retention / Selection Coverage	Bước thu gọn giữ lại bao nhiêu box gold so với toàn bộ dữ liệu gốc?

Retention Coverage có thể định nghĩa:
\[
\text{Retention Coverage}
=
\frac{\text{Số box gold nằm trong các khung được giữ lại}}
{\text{Tổng box gold trên toàn bộ khung đủ điều kiện}}
\]

Cần quyết định đại lượng này có là chỉ số chính của tầng 1 hay là điều kiện kiểm soát riêng cho EXP-001. Nhưng không nên để Workflow Coverage một mình đại diện cho khả năng bảo toàn dữ liệu qua bước thu gọn.
- Mức độ: P0.
- Tác động: Có thể nghiệm thu một workflow đã bỏ sót vết trước khi người sửa nhìn thấy chúng.
- Phạm vi sửa: §3.3, §3.11 và phần liên kết với EXP-001.
P0-3. Precision chưa khóa cách xử lý prediction trên khung UNKNOWN
FID-000 đã làm đúng khi phân biệt:
- confirmed clean;
- customer good flag;
- unknown.
Và chỉ confirmed clean mới được dùng để đo báo nhầm trên khung sạch.

Nhưng còn một câu hỏi riêng về Precision:

Một prediction không khớp gold trên khung UNKNOWN được tính là FP trong Precision hay được tách riêng?

Đây là hai phép đo khác nhau:
- Precision cần xác định rõ prediction nào được đưa vào mẫu số TP + FP.
- Clean false alarm chỉ được tính trên confirmed-clean.
- UNKNOWN không thể tự động biến thành khung sạch.
- Nhưng cũng không nên tự động loại mọi prediction trên UNKNOWN khỏi Precision nếu khung đó thuộc tập chấm có annotation đầy đủ.
FID-005 v1.2 đã nói FP trên UNKNOWN cần tách riêng trong báo cáo. FID-000 cần khóa cách hiểu để hai tài liệu không tạo ra hai phép tính khác nhau.

Đề nghị ghi thành ba nhóm báo cáo riêng:
1. FP trên khung có gold nhưng prediction không ghép được.
2. FP trên confirmed-clean.
3. Prediction không ghép được trên UNKNOWN — báo riêng, không đưa vào clean false-alarm.
Đối với Precision chính, cần quy định rõ tập khung nào có annotation đủ để khẳng định prediction không có đối tượng tương ứng. Không được lấy customer good flag làm bằng chứng âm.
- Mức độ: P0.
- Tác động: Mẫu số Precision có thể thay đổi tùy cách xử lý UNKNOWN.
- Phạm vi sửa: §3.3, §3.11 và khớp FID-005.
P0-4. Bootstrap LineVue: hai video gold không thể được diễn giải như mẫu đại diện cho mọi video
FID-000 đã có một cảnh báo rất quan trọng:
Gold LineVue chỉ 2 video → KTC chỉ phản ánh bất định giữa các vết.

Tôi đồng ý giữ giới hạn này. Tuy nhiên, cách bootstrap cần được viết chặt hơn để tránh người đọc hiểu nhầm.

Hiện tại:
- Recall và Coverage: lấy mẫu theo vết, phân tầng theo video.
- Precision: lấy mẫu theo khung, phân tầng theo video.
- Clean false alarm: lấy mẫu theo khung sạch, phân tầng theo video.
Có một điểm khác biệt:

Lấy mẫu theo vết không đồng nghĩa với lấy mẫu theo đơn vị độc lập thống kê. Những vết cùng video có thể cùng chịu ảnh hưởng của ánh sáng, góc camera, tốc độ kéo cáp, độ nét và điều kiện thu thập.

Đối với hai video gold, tài liệu đã giới hạn kết luận vào tập video gold — tốt. Nhưng bootstrap theo vết chỉ mô tả bất định có điều kiện theo các video đó; không thể biến hai video thành một mẫu đại diện cho toàn bộ LineVue.

Riêng Precision theo từng khung có thể đánh giá thấp độ bất định nếu các khung liền kề có tương quan thời gian cao.

Đề nghị:
- Giữ nguyên tuyên bố giới hạn tổng quát hóa.
- Báo riêng số vết, số khung và số video.
- Với clean false alarm, xem xét đơn vị lấy mẫu theo đoạn video sạch thay vì từng khung độc lập.
- Không báo KTC như thể đã bootstrap được ở cấp video khi chỉ có hai video.
- Đồng bộ với FID-005 về quy tắc cluster/strata: nếu một cluster trải qua nhiều strata thì phải có luật xử lý rõ, không được để code tự chọn cách lấy mẫu.
- Mức độ: P0 đối với tính đúng của KTC; P1 đối với cách trình bày báo cáo.
- Tác động: KTC có thể hẹp giả tạo nếu coi các khung hoặc vết phụ thuộc là độc lập.
P0-5. “Đủ dữ liệu” chưa đủ cụ thể để domain_status() thực thi
§3.7 có một nguyên tắc đúng:
- Lớp dưới 30 nhóm: chưa đủ kết luận theo lớp.
- Thiếu số vết độc lập, số video hoặc số khung sạch đã xác nhận: INCONCLUSIVE.
- Không nới luật để ép kết luận.
Nhưng chưa có quy tắc đầy đủ cho câu “đủ số vết độc lập, số video, số khung sạch”.

Ví dụ:
- Recall có ít nhất 30 cặp (nhóm, lớp) nhưng chỉ xuất hiện trong một video.
- Clean false alarm có 500 khung sạch nhưng tất cả nằm trong một đoạn video liên tục.
- LineVue có hai video gold, nhưng một lớp chỉ xuất hiện trong một video.
- Một lớp đủ 30 nhóm nhưng KTC quá rộng.
domain_status() không thể tự suy ra một quy tắc thống kê chưa được đặc tả.

Đề nghị không tự đặt thêm ngưỡng tùy ý trong code. Bổ sung bảng điều kiện đủ dữ liệu theo từng chỉ số:
Chỉ số	Đơn vị đếm	Điều kiện tối thiểu cần khóa
Recall phát hiện	cặp (nhóm, lớp)	số cặp, số video, cấu trúc cluster
Raw-frame Coverage	(nhóm, lượt)	số nhóm, số lượt, cluster
Workflow Coverage	(nhóm, lượt)	số nhóm, số lượt, khung được giữ
Precision	prediction/box trên tập khung đủ điều kiện	số TP, FP, cluster/đoạn
Clean false alarm	confirmed-clean frame	số khung, số đoạn sạch, số video
Tiết kiệm thời gian	ảnh/vết đo giờ ghép cặp	số cặp đo giờ, số người, độ lệch quy trình

Nếu chưa đủ điều kiện thì trạng thái là INCONCLUSIVE, không được tự động chuyển sang YES/NO.
- Mức độ: P0.
- Tác động: Tránh mỗi module tự định nghĩa “đủ dữ liệu” theo cách riêng.
P0-6. Luật nghiệm thu hai tầng cần tách rõ điều kiện của từng tầng
Ý tưởng hai tầng là rất đúng:
- Tầng 1: model có đủ chất lượng kỹ thuật không?
- Tầng 2: đưa vào công việc thật có tiết kiệm thời gian không?
Không được cộng thành một điểm chung.

Nhưng §3.8 đang viết:
YES = cận dưới KTC 95% của mọi chỉ số chính ≥ ngưỡng và đủ dữ liệu.

Cần làm rõ hai trường hợp:

Trường hợp A — chỉ số chưa có ngưỡng.

Clean false alarm hiện chưa đặt ngưỡng, nhưng §3.3 nói đây là chỉ số báo kèm và có thể thành điều kiện cổng khi có CT-019. Code không thể hiểu “mọi chỉ số chính” là bao gồm cả chỉ số chưa có ngưỡng.

Trường hợp B — chỉ số tầng 2 chưa đo được.

Nếu chưa có mốc giờ vẽ tay S1-007 thì tầng 2 phải là INCONCLUSIVE, không được coi là không áp dụng rồi cho tầng 1 quyết định giao hàng.

Tôi đề nghị khóa cấu trúc:
Trạng thái	Quy tắc
Tier 1	Chỉ xét các chỉ số được khai báo là điều kiện cổng, có ngưỡng hiệu lực và đủ dữ liệu
Tier 2	Bắt buộc có phép đo thời gian ghép cặp; thiếu mốc giờ hoặc thiếu dữ liệu → INCONCLUSIVE
Tổng	YES chỉ khi Tier 1 YES và Tier 2 YES
Tổng	NO khi có một điều kiện bắt buộc NO
Tổng	INCONCLUSIVE trong các trường hợp còn lại

Ngưỡng 20% và non-inferiority recall ≥ −0,03 của tầng 2 phải được hiểu là hai điều kiện cùng phải đạt, không phải lựa chọn một trong hai. Cũng cần chỉ rõ −0,03 là hiệu recall của đại lượng nào, tính ở đơn vị nào, và trên cùng những lớp đủ điều kiện nào.
P0-7. So sánh ứng viên: điều kiện δ cần xác định chính xác đại lượng
§3.10 viết:
ĐẠT = cận dưới KTC 95% của hiệu > 0 và hiệu ≥ δ.

Tôi hiểu đây là:
- Δ = metric_new − metric_baseline;
- cận dưới KTC 95% của Δ phải lớn hơn 0;
- ước lượng điểm của Δ phải đạt ít nhất δ = 0,03 tạm.
Nếu đúng, cần ghi rõ “ước lượng điểm của hiệu” ở vế thứ hai. Nếu δ được yêu cầu cho cả cận dưới thì đó là một luật khác và khắt khe hơn.

Ngoài ra, so sánh phải khóa:
- cùng cluster draw indices;
- cùng tập dữ liệu, gold version và split;
- cùng confidence threshold;
- cùng cấu hình suy luận;
- cùng quy tắc matching.
FID-005 v1.2 đã có paired bootstrap cùng cluster draw indices. FID-000 nên viện dẫn rõ để không có hai cách triển khai compare().
P0-8. Định nghĩa đơn vị nhóm LineVue cần nối chính xác với mã vết xuyên khung
§3.2 ghi LineVue dùng “vết có mã xuyên khung”. Đây là hướng đúng, nhưng cần làm rõ:
- Một vết xuất hiện qua nhiều khung có cùng group_id hay source_group_id?
- Một vết xuất hiện ở nhiều lượt có cùng mã không?
- Nếu một mã vết xuất hiện ở hai video, điều đó có nghĩa là cùng một vết vật lý hay là lỗi định danh?
- Nếu không có mã xuyên khung, đơn vị nào được phép dùng để tính Recall phát hiện (nhóm, lớp)?
Đây là vấn đề liên quan trực tiếp đến mẫu số Recall. Nếu cùng một vết bị tách thành nhiều group hoặc nhiều vết bị gộp vào một group, Recall có thể thay đổi dù prediction không đổi.

Không nên để code tự suy luận nhóm từ filename hoặc folder. Cần join với manifest/annotation identity đã khóa và từ chối trường hợp không xác định.
- Mức độ: P0.
- Tác động: Sai đơn vị thống kê sẽ làm sai Recall và KTC.

2. P1 — Cần hoàn thiện để báo cáo và triển khai nhất quán
P1-1. Cần thống nhất FID-000 v0.5 với FID-005 v1.2 về KTC
FID-000 quy định 2.000 lần, seed cố định. FID-005 v1.2 đã chi tiết hơn:
- Percentile bootstrap 95%.
- 2.000 lần thử.
- numpy.default_rng.
- Lấy mẫu theo independence_cluster_id.
- Ghi nhận số lần mẫu không hợp lệ.
- Không lấy mẫu thay thế để đủ 2.000 lần hợp lệ.
- Trên 5% lần không hợp lệ → INCONCLUSIVE.
- So sánh hai model dùng chung cluster draw indices.
Nên để FID-000 định nghĩa nguyên tắc thống kê, còn FID-005 định nghĩa thuật toán thực thi cụ thể. Nhưng FID-000 cần dẫn chiếu phiên bản FID-005 và quy định rằng triển khai không được tự thay đổi đơn vị lấy mẫu.

Một chi tiết cần bảo đảm: nếu cùng image_content_id xuất hiện ở hai cluster khác nhau thì bootstrap không được mặc nhiên xem chúng là hai quan sát độc lập. Đây là điểm đã được nêu trong review FID-005 v1.2.
P1-2. Recall phát hiện (nhóm, lớp) không được diễn giải thành “đã phát hiện đầy đủ vết”
Định nghĩa hiện tại là:
Một cặp được phát hiện khi có ít nhất một khung có dự đoán đúng lớp, IoU ≥ 0,5.

Đây là định nghĩa có ý nghĩa, nhưng dễ bị diễn giải sai khi báo cáo với người không tham gia dự án.

Ví dụ một vết có 20 khung quan sát, chỉ một khung được phát hiện đúng. Recall phát hiện (nhóm, lớp) vẫn tính cặp đó là đã phát hiện.

FID-000 đã cảnh báo “không phải tỉ lệ phát hiện đầy đủ vết”. Tôi đề nghị giữ cảnh báo này ở ngay bảng báo cáo, không chỉ trong định nghĩa.

Nên trình bày cùng lúc:
- Recall phát hiện (nhóm, lớp).
- Raw-frame Coverage.
- Coverage gộp theo box.
Ba số này trả lời ba câu hỏi khác nhau. Không dùng một số thay cho hai số còn lại.
P1-3. Matching: cần dẫn chiếu đầy đủ thuật toán FID-005
Luật matching §3.4 đã khóa đúng thứ tự:
1. Ghép trong từng khung.
2. Theo lớp.
3. Một-một.
4. IoU ≥ 0,5.
5. Ưu tiên số cặp hợp lệ lớn nhất.
6. Sau đó tối đa tổng IoU.
FID-005 v1.2 đã đặc tả Hungarian matching bằng linear_sum_assignment, với trọng số ưu tiên cardinality trước IoU.

Cần bảo đảm:
- score.match() không cho phép người gọi tùy ý đổi IoU trong đường chấm chính thức.
- Không chạy NMS trước matching chính.
- Không top-K trước matching chính.
- Không gộp box gold.
- Tie-breaking và phiên bản SciPy phải được khóa đủ để tái lập.
NMS chỉ thuộc R@10 theo §3.6, không được lẫn vào phép đo chính.
P1-4. R@10 cần khóa phạm vi top-10 sau NMS
Tài liệu đã nói rõ 10 box tổng cộng mỗi ảnh, không phải 10 box mỗi lớp. Đây là điểm cần giữ.

Cần ghi thêm một câu trong phần triển khai:
NMS thực hiện theo lớp; sau NMS, xếp hạng toàn bộ box còn lại theo confidence và lấy tối đa 10 box cho mỗi ảnh.

Nếu không, một implementation có thể lấy top-10 theo từng lớp rồi vẫn tuyên bố đã thực hiện đúng “10 box tổng cộng”.
P1-5. Phạm vi lớp hỗ trợ phải được đóng băng trước khi chấm
§3.7 đã có quy tắc khai báo phạm vi lớp trước khi chấm. Cần gắn phạm vi này với:
- phiên bản taxonomy;
- class mapping;
- phiên bản gold;
- phiên bản cấu hình scoring.
Không được nhìn kết quả một lớp kém rồi loại lớp đó khỏi phạm vi hỗ trợ sau khi chấm.

Đặc biệt, “đủ bằng chứng cho X/7 lớp” không đồng nghĩa với “AutoLine hỗ trợ X/7 lớp” nếu các lớp còn lại vẫn nằm trong phạm vi cam kết nhưng chưa đủ dữ liệu. Phải phân biệt lớp không cam kết hỗ trợ với lớp đã cam kết nhưng INCONCLUSIVE.
P1-6. Báo cáo cần phân biệt ngưỡng tạm và kết quả nghiệm thu chính thức
FID-000 nói ngưỡng 0,50 / 0,50 / 0,30 và δ = 0,03 vẫn TẠM. Điều này phải được thể hiện trong JSON/report:
- threshold_status: PROVISIONAL hoặc trạng thái tương đương;
- phiên bản chính sách ngưỡng;
- ngưỡng áp dụng;
- confidence threshold;
- tập hiệu chỉnh đã dùng;
- trạng thái cổng có phải kết luận chính thức hay chỉ theo dõi.
Không được xuất YES như kết luận giao hàng chính thức khi các ngưỡng vẫn còn provisional. Có thể báo trạng thái so với ngưỡng tạm, nhưng phải gắn nhãn rõ.

3. Những điểm tôi đánh giá đúng — nên giữ nguyên, không mở lại
Nội dung	Đánh giá
Một bộ luật đo cho mọi miền	Đúng. Không tạo “thước Hydro” và “thước LineVue”
Tập chấm riêng theo miền	Đúng. Giao thức dữ liệu khác nhau nhưng định nghĩa chỉ số không đổi
Hydro là miền nguồn, không vào cổng	Đúng với chiến lược hiện tại
LineVue Gold là cổng khách	Đúng. Không dùng Gold để chọn model/ngưỡng
Không gộp dữ liệu thô giữa các miền để nghiệm thu	Rất quan trọng, phải giữ
Recall phát hiện theo (nhóm, lớp)	Đúng với mục tiêu nhận biết một loại vết trong một nhóm
Coverage theo (nhóm, lượt), đồng thời báo theo box	Đúng, vì tránh để nhóm có nhiều box chi phối hoàn toàn kết quả
Sai lớp = 1 FP + 1 FN	Đúng
Ưu tiên số cặp hợp lệ trước tổng IoU	Đúng
Không tự gộp 85 box gold cùng lớp/nhóm/khung	Đúng. Gold phải giữ đáp án do người vẽ
IoU 0,5 là số chính; IoU 0,75 và ghép tâm là chẩn đoán	Đúng theo quyết định đã duyệt
R@10 là số phụ, không làm cổng	Đúng
Lớp dưới 30 nhóm → chưa đủ kết luận theo lớp	Giữ theo QĐ 11
Gold LineVue chỉ hai video → giới hạn kết luận	Rất quan trọng
Hai tầng kỹ thuật và hiệu quả quy trình không cộng điểm	Đúng về bản chất sản phẩm
Hydro bỏ holdout theo QĐ 25	Giữ nguyên. Không tự đưa holdout trở lại
FID-000 không sửa chỉ vì một miền không đạt	Nguyên tắc đúng; thay đổi thước phải có lý do kỹ thuật, phiên bản mới và chấm lại dự đoán cũ khi cần

Đặc biệt, tôi đánh giá cao việc v0.5 đã bỏ holdout Hydro. Điều đó làm rõ hơn vai trò của Hydro: miền phát triển và kiểm tụt, không phải bộ test cuối thay thế Gold khách hàng.
4. Cross-check với FID-005 v1.2: ranh giới trách nhiệm
Đây là phần quan trọng vì FID-000 là thước đo, còn FID-005 là nền tảng triển khai.
Hạng mục	FID-000 phải quyết định	FID-005 phải thực thi
Đơn vị đo	Box, (nhóm, lớp), (nhóm, lượt), frame	Schema và phép tính đúng đơn vị
Matching	Class-aware, 1–1, IoU 0,5, cardinality trước IoU	Thuật toán matching xác định
Recall	Mẫu số cặp (nhóm, lớp)	recall_detect_pair()
Coverage	Raw-frame / Workflow, đơn vị (nhóm, lượt)	coverage()
Precision	TP/(TP+FP), quy tắc FP	score()
KTC	Đơn vị lấy mẫu theo từng chỉ số, 95%, 2.000 lần	bootstrap_ci()
Nghiệm thu	YES / NO / INCONCLUSIVE, hai tầng	domain_status(), release_gate()
So sánh	Paired difference và δ	compare()
Báo cáo	Nội dung bắt buộc §3.11	report_block()
Chống rò	Các điều kiện không được giao nhau	leak_guard() và FID-006

Có ba điểm cần lưu ý:
1. FID-005 không được thay đổi định nghĩa Coverage hoặc Recall để thuận tiện cho schema. Nếu schema hiện tại chưa biểu diễn được đúng đơn vị, phải sửa schema.
2. FID-005 không được tự đặt ngưỡng hoặc tự biến INCONCLUSIVE thành YES/NO. Những quyết định đó thuộc FID-000 và các quyết định của Andy.
3. FID-006 phải bảo vệ tính hợp lệ của tập chấm. Matching đúng không cứu được một kết quả nếu dữ liệu đã rò từ Gold hoặc outer-scoring fold.
Một điểm về quản lý phiên bản: FID-000 v0.5 đã ghi APPROVED, nhưng một số đoạn nội dung vẫn gọi hợp đồng là “v0.4”. Đây không phải lỗi định nghĩa chỉ số, nhưng nên sửa để khi code ghi fid000_version, không có sự nhập nhằng giữa phiên bản hợp đồng đã duyệt và phiên bản lịch sử.
5. Thứ tự xử lý đề xuất
P0 — chặn đóng băng code
Thứ tự	Việc cần làm	Tài liệu
1	Làm rõ nested calibration và outer-scoring Hydro	§3.1
2	Bổ sung phép đo retention qua bước thu gọn, hoặc xác định điều kiện kiểm soát tương đương	§3.3
3	Khóa cách xử lý UNKNOWN trong Precision	§3.3, §3.11
4	Khóa điều kiện đủ dữ liệu theo từng chỉ số	§3.7, §3.8
5	Khóa đơn vị nhóm/vết LineVue	§3.2, §3.9
6	Làm rõ quy tắc bootstrap cluster/strata và phụ thuộc trong video	§3.9
7	Làm rõ điều kiện Tier 2 và cách áp dụng δ	§3.8, §3.10

P1 — hoàn thiện trước kết quả chính thức
- Khớp thuật toán KTC với FID-005 v1.2.
- Khóa top-10 toàn ảnh sau NMS theo lớp.
- Khóa phạm vi lớp và taxonomy version.
- Phân biệt kết quả theo ngưỡng tạm với nghiệm thu chính thức.
- Hoàn thiện báo cáo và các canary cho những điểm mới.
Không cần viết lại toàn bộ C01–C18. Giữ các canary đã có; bổ sung canary cho những lỗ hổng vừa phát hiện. Ví dụ:
Canary đề xuất	Tình huống	Kết quả bắt buộc
C19	Outer-scoring fold bị dùng để chọn threshold	Từ chối
C20	Khung chứa gold bị loại trong bước thu gọn	Retention Coverage giảm; không được che bằng Workflow Coverage
C21	Prediction không khớp gold trên UNKNOWN	Không tự tính thành clean false alarm
C22	Một cluster trải qua nhiều strata	Từ chối hoặc áp dụng quy tắc cluster-strata đã khóa
C23	Hai video có mã vết trùng nhưng không có bằng chứng cùng một vết vật lý	Không tự gộp group
C24	Tier 1 YES nhưng Tier 2 thiếu mốc giờ vẽ tay	Tổng INCONCLUSIVE
C25	Chỉ số chính chưa có ngưỡng hiệu lực	Không tự nghiệm thu YES
C26	Ngưỡng tạm cho kết quả đạt	Báo PROVISIONAL, không tuyên bố nghiệm thu chính thức


6. Quyết định cuối cùng
Đánh giá ALN-FID-000 v0.5
APPROVE THE MEASUREMENT DESIGN
REVISE BEFORE CODE FREEZE
- Giữ nguyên hướng thiết kế một thước, hai tầng.
- Không mở lại các quyết định đã được Andy duyệt.
- Sửa các điểm P0 để hợp đồng có thể triển khai không nhập nhằng.
- Chưa dùng FID-000 để tuyên bố mô hình đạt hay không đạt khi ngưỡng còn tạm và tầng 2 chưa có số đo.

Tôi muốn nhấn mạnh một điểm: FID-000 là thước đo, không phải bản báo cáo thành tích của model. Nó phải có khả năng cho ra NO khi model kém, INCONCLUSIVE khi dữ liệu chưa đủ, và YES chỉ khi cả bằng chứng kỹ thuật lẫn hiệu quả công việc đều đáp ứng. Một thước đo tốt phải bảo vệ được cả ba kết quả đó.

Về trình tự dự án, tôi đề xuất:
1. Chỉnh FID-000 thành bản v0.6, chỉ sửa các điểm P0/P1 và giữ nguyên các quyết định đã duyệt.
2. Cross-check FID-000 v0.6 với FID-005 v1.2 và FID-006 trước khi chép code.
3. Sau khi Andy duyệt các sửa đổi, triển khai src/autoline/score/ theo đúng hợp đồng.
4. Chạy canary độc lập, đối chiếu kết quả tính tay, sau đó mới dùng số đo thật.
Chưa nên bắt đầu code score/ theo nguyên văn v0.5, bởi các điểm về outer-fold, Workflow Coverage, UNKNOWN và bootstrap có thể làm sai kết quả ngay cả khi code chạy hết test.