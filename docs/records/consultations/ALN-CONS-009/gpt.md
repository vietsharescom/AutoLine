Tôi hiểu tài liệu mới này là phiếu tư vấn về FID-001 — cách chia Hydro dataset, với trọng tâm là tránh leakage và giữ đủ dữ liệu cho các lớp hiếm.

Tôi muốn lưu ý một điểm quan trọng trước khi đi vào 10 câu hỏi: FID-001 không nên được quyết định chỉ bằng cách tìm split có số lượng lớp cân bằng nhất. Split phải đồng thời bảo vệ tính độc lập của đánh giá, giữ dữ liệu phát triển, và phản ánh đúng mục tiêu sử dụng của Hydro.

Dưới đây là đánh giá của tôi dựa trên các số liệu và mô phỏng được ghi trong tài liệu. Tôi sẽ phân biệt kết luận tương đối chắc chắn với các đề xuất cần kiểm chứng thêm.
Kết luận điều hành
Khuyến nghị hiện tại
 B — Không giữ Hydro holdout riêng; dùng grouped 5-fold trên toàn bộ 193 groups, với 114 shared-frame clusters là đơn vị chia.

Lý do chính:
1. Hydro đã được xác định là source domain, không phải acceptance gate.
2. Customer LineVue GOLD là tập nghiệm thu riêng, không phải Hydro holdout.
3. Holdout 20% chỉ có 39 groups và khiến 6/7 lớp có 3–7 groups; kết quả theo lớp không đủ sức kết luận.
4. Holdout lấy đi dữ liệu của các lớp vốn đã hiếm.
5. Có thể bảo vệ đánh giá phát triển bằng grouped cross-validation, paired comparisons và kiểm soát việc sử dụng kết quả.
6. Nếu vẫn muốn có một phép kiểm tra cuối cùng trên Hydro, có thể dùng một lần đánh giá bổ sung sau khi đã đóng băng model, nhưng không nên trả giá bằng 20% dữ liệu ngay từ đầu khi lợi ích chưa rõ.
Đây là khuyến nghị của tôi, không phải kết luận đã được chứng minh bằng thực nghiệm model. Nó cần được kiểm chứng qua kế hoạch mô phỏng và chính sách sử dụng kết quả.

Q1. Có nên giữ Hydro holdout không? Chọn A / B / C?
Position: B — không giữ holdout riêng; dùng 5-fold grouped CV trên toàn bộ 193 groups.
Lý do
Holdout 20% hiện tại có vấn đề rõ ràng:
Lớp	Tổng groups	Holdout	Còn lại
bent strand	15	3	12
welded strand	17	3	14
long scratch	24	6	18
crushed	29	6	23
broken strand	31	7	24
deposit	39	7	32
spaced strand	81	16	65

6/7 lớp trong holdout không đủ 10 groups theo quy tắc R2. Holdout không cung cấp kết luận đáng tin cậy theo lớp.

Ngoài ra, 193 groups không phải là một dataset lớn. Việc giữ lại 20% có thể làm giảm đáng kể khả năng học các lớp hiếm.

Vì Hydro không phải acceptance gate, lợi ích của một holdout riêng yếu hơn chi phí dữ liệu bị giữ lại.
Nhưng B có rủi ro gì?
Rủi ro chính của B là model selection bias: nếu liên tục thử nhiều model, thay đổi pipeline và chọn model dựa trên kết quả k-fold, bạn có thể dần overfit vào kết quả phát triển.

Để hạn chế:
- Ghi lại mọi lần chạy và lý do thay đổi.
- Phân biệt validation dùng để chọn cấu hình với out-of-fold evaluation dùng để đánh giá phát triển.
- Không dùng kết quả k-fold như một test set độc lập.
- Giữ LineVue GOLD làm acceptance gate độc lập.
- Có thể tạo một bản Hydro holdout sau này nếu có thêm dữ liệu hoặc có một lý do kiểm định cụ thể.
Điều tôi không đồng ý trong bản hiện tại: giữ holdout chỉ vì “owner đã quyết định giữ holdout” không phải là lý do thống kê đủ mạnh. Quyết định đó nên được xem xét lại khi chi phí của nó đã rõ.
Nếu Andy vẫn muốn holdout?
Tôi không khuyến nghị C (10%) như một giải pháp trung gian mặc định. Holdout nhỏ hơn có thể còn yếu hơn về khả năng đánh giá, trong khi vẫn mất dữ liệu.

Nếu nhất định phải giữ, hãy xem nó là một phép kiểm tra tổng thể rất hạn chế, không dùng để tuyên bố chất lượng theo từng lớp.

Confidence: High về việc holdout 20% không đủ để đánh giá theo lớp; Medium về khuyến nghị B, vì chưa có kết quả model để định lượng lợi ích thực tế của holdout.

Q2. Shared-frame cluster có đủ làm đơn vị chia không?
Position: Dùng shared-frame cluster làm đơn vị chia tối thiểu, nhưng không được gọi 114 clusters là 114 mẫu thống kê hoàn toàn độc lập.
Lý do
Tài liệu cho biết:
- 193 anomaly groups.
- 114 connected components.
- Hai groups cùng xuất hiện trong ít nhất một frame sẽ thuộc cùng cluster.
- 158 multi-video groups được giữ nguyên.
- Leak check không thấy cluster bị chia.
- Ba cable có điều kiện hình ảnh khác nhau đáng kể, đặc biệt cable 2.
Điều này xử lý tốt leakage trực tiếp giữa các defects cùng xuất hiện trong một ảnh.

Nhưng có những phụ thuộc cao hơn:
1. Nhiều groups trên cùng một cable.
2. Các groups ở gần nhau dọc theo cable.
3. Cùng recording session và điều kiện ánh sáng.
4. Cùng camera, tiêu cự, độ nét.
5. Cùng pass và hướng quan sát.
6. Các defect khác nhau nhưng có thể nằm trong cùng một vùng vật lý hoặc cùng một acquisition condition.
Khuyến nghị
Giữ shared-frame cluster làm đơn vị chia chính. Bổ sung phân tích độ nhạy theo cable và session.

Không nên ép cable-level split làm split chính vì chỉ có 3 cables và mỗi cable thiếu nhiều lớp. Tài liệu đã cho thấy leave-one-cable-out không đủ điều kiện R4.

Nhưng cần báo kết quả theo cable, đặc biệt cable 2.

Một câu rất quan trọng cần ghi trong FID-001:
Shared-frame clusters prevent direct co-occurrence leakage, but do not establish statistical independence across clusters.

Một kiểm tra bổ sung
Tạo bảng khoảng cách giữa các groups trên cùng cable nếu có metadata vị trí vật lý hoặc có thể ước lượng từ frame index/robot travel.

Nếu không có vị trí vật lý đáng tin cậy, không nên tự suy ra khoảng cách bằng frame index rồi tuyên bố hai defects độc lập.

Confidence: High về việc shared-frame cluster là đơn vị chia hợp lý hơn group đơn lẻ; Medium về mức độ phụ thuộc còn lại giữa clusters.

Q3. Buffer giữ hay bỏ? Đơn vị nào?
Position: Không khóa ±15 original frames như hiện tại. Tạm bỏ buffer khỏi split chính, nhưng phải chạy kiểm chứng sensitivity trước khi chốt.
Lý do
Tài liệu đã chỉ ra vấn đề rất rõ:
- 16 video có extracted frame step = 3.
- 2 video có step = 1.
- ±15 original frames tương ứng ±5 extracted images ở nhóm thứ nhất nhưng ±15 images ở nhóm thứ hai.
Vì vậy, cùng một giá trị buffer đang tạo ra hai mức loại dữ liệu khác nhau.

Đây là lỗi về đơn vị đo, không chỉ là vấn đề chọn con số.
Thứ tự ưu tiên đơn vị
Đơn vị	Đánh giá
Original frame index	Không phù hợp khi extraction step khác nhau
Extracted-image count	Dễ triển khai nhưng không phản ánh cùng một khoảng thời gian/di chuyển
Physical distance along cable	Tốt nhất nếu có metadata vị trí và tốc độ đáng tin cậy
Time/distance normalized	Có thể dùng nếu dữ liệu ghi nhận chính xác
Không buffer	Phương án baseline hợp lý để so sánh

Tôi đề xuất phép thử
Chạy hai cấu hình:
- S0: shared-frame clusters, không buffer.
- S1: shared-frame clusters + buffer theo một đơn vị chuẩn hóa có ý nghĩa.
Nếu chỉ có original frame index, hãy quy đổi sang extracted-frame rank trong từng video để đảm bảo cùng số ảnh bị loại. Tuy nhiên, cần ghi rằng đây là khoảng cách theo ảnh được trích xuất, không phải khoảng cách vật lý.

Không nên giữ buffer chỉ vì nó là “best practice”. Phải chứng minh rằng nó làm giảm leakage đáng kể và lợi ích lớn hơn số training examples bị mất.
Vấn đề trong tiêu chí Step 2 hiện tại
Tài liệu đề xuất giữ buffer nếu bỏ buffer làm score tăng hơn 95% CI của difference.

Tôi không đồng ý hoàn toàn với quy tắc này. Nếu khoảng tin cậy của hiệu số rất rộng, không thấy khác biệt không có nghĩa buffer không cần thiết. Ngược lại, nếu score tăng có ý nghĩa, cần biết mức tăng đó có thực sự do leakage hay do thay đổi phân phối dữ liệu.

Tốt hơn là đặt trước:
- Hiệu số metric giữa S0 và S1.
- KTC của paired difference.
- Số training groups/boxes bị loại.
- Kết quả theo lớp và cable.
- Mức độ ảnh hưởng đến độ ổn định của các fold.
Confidence: High về việc phải bỏ ±15 original frames như hiện tại; Medium về việc có thể bỏ hoàn toàn buffer.

Q4. Clean frames nên gán theo nearest group hay cách khác?
Position: Không nên dùng nearest group làm quy tắc duy nhất. Nên phân clean frames thành các contiguous video segments trước, rồi gán theo segment.
Lý do
Clean frame không phải là một anomaly group. Nó là một quan sát âm cần được giữ trong cùng phạm vi điều kiện thu thập với các ảnh đánh giá.

Gán theo nearest group có thể tạo ra tình huống:
- Một clean frame ở giữa hai nhóm defects.
- Nó gần group A hơn một chút nên được gán vào fold A.
- Nhưng nó lại nằm trong cùng đoạn video và có thể gần group B về mặt hình ảnh/acquisition.
Nearest-group assignment không nhất thiết phản ánh cấu trúc video thực tế.
Khuyến nghị
1. Chia từng video thành các contiguous temporal blocks.
2. Mọi anomaly group xuất hiện trong một block phải được xử lý theo cluster rule.
3. Clean frames trong block được gán cùng role với block.
4. Nếu block chứa các groups thuộc các role khác nhau, phải phát hiện và xử lý bằng leak guard; không tự chọn role theo nearest group.
5. Nếu một video có nhiều block, các block có thể thuộc các fold khác nhau chỉ khi không có nguy cơ temporal leakage.
Nếu muốn có một negative pool riêng, phải đảm bảo pool đó không làm evaluation quá dễ hoặc quá khác với phân phối ảnh thực tế.

Confidence: Medium. Chưa có sơ đồ vị trí clean frames theo video nên chưa thể xác định contiguous block là phương án tối ưu tuyệt đối.

Q5. Calibration set trong mỗi fold nên thiết kế thế nào?
Position: Không khuyến nghị train 3 / calibrate 1 / evaluate 1 làm mặc định nếu mục tiêu là sử dụng tối đa dữ liệu hiếm. Ưu tiên nested grouped validation hoặc inner grouped split.
Lý do
Thiết kế next-fold:
- Training: 3/5 folds.
- Calibration: 1/5.
- Evaluation: 1/5.
Có ưu điểm là rất dễ quản lý, nhưng training chỉ dùng 60% development data.

Với welded strand có 17 groups, bent strand có 15 groups, việc mất thêm 20% vào calibration có thể khiến model học rất ít ví dụ hiếm.
Phương án tôi nghiêng về
Trong outer 5-fold:
- Outer evaluation: 1 fold.
- Outer training: 4 folds.
- Inner grouped split bên trong outer training: dùng để chọn threshold/checkpoint.
- Final training cho outer fold: train lại trên toàn bộ 4 folds với cấu hình đã chọn.
Cách này sử dụng nhiều dữ liệu hơn cho model cuối cùng của fold.

Tuy nhiên, cần phân biệt rõ:
- Model selection.
- Confidence calibration.
- Threshold selection.
- Final evaluation.
Đây không phải bốn công việc giống nhau.

Nếu chỉ cần chọn confidence threshold, có thể dùng out-of-fold predictions từ training/development. Nhưng phải đảm bảo prediction dùng để chọn threshold không bị tạo ra bởi model đã train trên chính group đó.

Không được dùng outer evaluation fold để chọn threshold.
Một lưu ý
Pooled out-of-fold predictions có thể hữu ích, nhưng nếu các fold có model khác nhau hoặc confidence calibration khác nhau, pooling confidence scores cần được kiểm chứng. Không nên giả định các confidence scores giữa fold hoàn toàn tương đương.

Confidence: Medium–High. Cần biết chính xác pipeline huấn luyện và cách confidence được sử dụng trước khi chốt.

Q6. Stratification nên cân bằng theo groups, group-class pairs hay cable/pass?
Position: Cân bằng chính theo group-class pairs, có ràng buộc group integrity và kiểm tra cable distribution. Không cân bằng cứng theo pass.
Lý do
Với multi-label groups, cân bằng theo số group đơn thuần không phản ánh đủ sự xuất hiện của từng lớp.

Ví dụ welded strand:
- 17 groups.
- 15 groups đồng xuất hiện với lớp khác.
- Rất hiếm khi xuất hiện độc lập.
Nếu chỉ cân bằng tổng groups, welded strand có thể phân phối không tốt.

Tuy nhiên, không thể tách group-class pairs khỏi group vì một group có nhiều lớp phải ở cùng một fold.
Khuyến nghị
Dùng iterative multilabel stratification hoặc một heuristic tương đương có ràng buộc:
1. Đơn vị được phân bổ là cluster.
2. Objective chính: cân bằng group-class pair counts.
3. Objective phụ: cân bằng group counts.
4. Objective phụ nữa: hạn chế lệch cable distribution.
5. Kiểm tra pass distribution sau khi phân bổ.
6. Không chia một group hoặc cluster để đạt cân bằng.
Tôi không khuyến nghị cân bằng pass cứng. Pass là một yếu tố quan sát, không phải lớp mục tiêu. Một group có thể xuất hiện ở nhiều pass và việc cân bằng pass quá mạnh có thể làm méo cấu trúc dữ liệu.
Về best-of-5,000 random draws
Phương pháp này không sai. Nhưng phải kiểm tra:
- Objective có được xác định trước không?
- Có điều kiện ràng buộc bắt buộc không?
- Có quá nhiều tiêu chí khiến kết quả phụ thuộc vào trọng số tự chọn không?
- Có thể tái tạo đúng kết quả với seed/config không?
Nếu dùng best-of-N, cần ghi rõ số N, objective, trọng số và seed. Không được thử nhiều cấu hình rồi chỉ báo cấu hình có vẻ đẹp nhất mà không ghi lại quá trình.

Confidence: High về nguyên tắc group-class stratification; Medium về thuật toán cụ thể.

Q7. Một split cố định hay nhiều seed?
Position: Một split 5-fold cố định làm split chính; có thể chạy repeated grouped CV như phân tích độ nhạy, không thay thế split chính.
Lý do
Một split duy nhất giúp:
- Tất cả model so sánh trên cùng group assignments.
- Paired comparison dễ thực hiện.
- Kết quả có thể tái tạo.
- Báo cáo đơn giản và có provenance rõ.
Nhưng một seed duy nhất có thể tạo ra một cách phân phối đặc biệt, nhất là với lớp hiếm.

Tôi đề xuất:
- Khóa một seed chính.
- Dùng repeated grouped CV trên một số seed bổ sung để đánh giá độ nhạy của kết quả với cách chia.
- Không gộp tất cả repeated folds thành số mẫu độc lập.
- Không tuyên bố có 5 × số seed lần quan sát độc lập.
Paired comparisons
Hai model phải dùng cùng:
- Cluster assignments.
- Evaluation groups.
- Gold annotations.
- Inference configuration.
- Metric contract.
Khi so sánh qua nhiều seeds, phải paired theo seed và group. Bootstrap hoặc phân tích thống kê phải giữ cấu trúc phụ thuộc này.

Confidence: High về một split chính cố định; Medium về số lượng seed bổ sung.

Q8. Năm leak checks hiện tại đã đầy đủ chưa?
Position: Chưa đầy đủ. Năm kiểm tra hiện tại xử lý leakage ở mức phân chia trực tiếp, nhưng chưa kiểm tra hết leakage do provenance và preprocessing.

Năm kiểm tra hiện tại:
1. Không group ở hai role.
2. Không frame có box thuộc hai role.
3. Không cluster bị chia.
4. Không training frame nằm trong buffer.
5. Mỗi group được chấm đúng một lần.
Tôi đề xuất bổ sung:
Mã	Kiểm tra thêm	Mục tiêu
L06	Video provenance	Không có cùng nguồn video bị đổi tên/copy và lọt vào hai role
L07	Exact duplicate image	Hash trùng không xuất hiện ở hai role
L08	Near-duplicate cross-role	Phát hiện ảnh gần trùng bất thường giữa train/eval
L09	Annotation lineage	Không có annotation từ evaluation được dùng trong train hoặc preprocessing
L10	Preprocessing fit scope	Normalization, feature selection, data statistics chỉ fit trên training
L11	Augmentation lineage	Không có ảnh augmentation từ evaluation xuất hiện trong training
L12	Fold assignment integrity	Mỗi cluster thuộc đúng một fold, không thiếu hoặc lặp
L13	Clean-frame provenance	Clean frames thuộc đúng block/role và không tạo temporal leakage
L14	Model-selection access log	Evaluation fold không bị đọc để lựa chọn checkpoint hoặc threshold

Điểm L14 đặc biệt quan trọng. Leakage không chỉ đến từ dữ liệu. Nó còn đến từ cách con người sử dụng kết quả đánh giá.

Confidence: High.

Q9. Điều gì có thể làm score optimistic hoặc unstable?
Tôi thấy ít nhất 8 rủi ro:
1. Cluster không đủ độc lập: các clusters trên cùng cable/session có thể tương quan.
2. Cable 2 khác biệt mạnh: kết quả tổng thể có thể che giấu model yếu ở cable 2.
3. Lớp hiếm: 15–17 groups không đủ để kết luận chắc chắn.
4. Multi-label coupling: welded strand thường xuất hiện cùng lớp khác, nên số lượng group không thể hiểu như các ví dụ độc lập hoàn toàn.
5. Unequal frame sampling: hai video step 1 làm số ảnh và box bị lệch về pass 03.
6. Clean frames dễ hoặc không đại diện: nếu negative pool chỉ chứa những đoạn sạch dễ, FP rate sẽ lạc quan.
7. Threshold selection bias: thử nhiều threshold trên cùng validation có thể làm điểm validation lạc quan.
8. Repeated model selection: thử nhiều kiến trúc, checkpoint và preprocessing trên cùng k-fold sẽ dần overfit vào development evaluation.
Tôi muốn bổ sung thêm một rủi ro:

9. Annotation continuity không hoàn hảo: chỉ 6/494 group-video pairs có gaps, nhưng vẫn cần định nghĩa rõ một khung không có box là clean, hay là một khung mà defect không quan sát được. Hai trường hợp này không giống nhau.

Đây có thể là nguồn FN hoặc FP sai lệch nếu gold không mô tả đúng vùng quan sát.

Q10. Kế hoạch thử nghiệm hiện tại thiếu hoặc sai gì?
Tôi đánh giá Step 1 tốt nhưng Step 2 cần thiết kế lại.
Step 1 — label-only simulation
Tôi đồng ý chạy CPU, không model. Nhưng không nên chỉ đo:
- Groups/pairs per class.
- CI half-width.
- Boxes/clean frames lost.
- Seed spread.
- Leak checks.
Nên thêm:
- Cable distribution per fold.
- Pass distribution per fold.
- Multi-class co-occurrence distribution.
- Cluster size distribution.
- Clean frames per video block.
- Number of clusters and groups per fold.
- Số groups bị ảnh hưởng bởi buffer theo từng video.
- KTC dự kiến theo đúng đơn vị bootstrap.
Một điểm cần sửa: tiêu chí “seed-to-seed spread of per-class evaluation groups ≤ 2” không phải tiêu chí khoa học phổ quát. Nó có thể khiến thuật toán tối ưu theo số lượng mà bỏ qua cấu trúc. Hãy xem đây là tiêu chí kiểm soát độ biến động, không phải bằng chứng split tốt.
Step 2 — leakage-size check
Tôi không khuyến nghị chạy bốn cấu hình rồi chỉ nhìn score gap.

Random frame và random group ignoring clusters là các đối chứng có chủ ý không an toàn. Chúng có thể cho thấy leakage, nhưng không nên dùng kết quả của chúng để chọn model hay công bố benchmark.

Nếu chạy, phải:
- Đánh dấu rõ diagnostic_only.
- Không đưa các số này vào model comparison.
- Không sử dụng chúng làm bằng chứng model tốt hơn.
- Chỉ dùng để hiểu mức độ lạc quan do leakage.
Đặc biệt, so sánh clusters với clusters + buffer cần cùng fold assignments và cùng tập evaluation. Nếu buffer chỉ làm thay đổi training data, paired difference mới có ý nghĩa.
Kế hoạch thay thế tôi đề xuất
1. EXP-001A — Split design simulation
   
   Chạy B làm phương án chính, A và C làm đối chứng. Kiểm tra 20 seeds, group integrity, class distribution, cable/pass distribution và clean-frame assignment.
2. EXP-001B — Buffer sensitivity
   
   So sánh no buffer với buffer theo extracted-image rank hoặc physical distance nếu metadata cho phép. Không dùng ±15 original frames.
3. EXP-001C — Split robustness
   
   Một seed chính, một số seeds phụ. Đánh giá độ nhạy theo lớp/cable và độ ổn định của phân bổ.
4. FID-001 freeze
   
   Khóa split manifest, seed, config, group mapping, clean-frame mapping, buffer policy và leak-check results.
5. Model experiments
   
   Bắt đầu model training sau khi split được kiểm chứng.

8. Một điểm tôi muốn bạn sửa ngay trong tài liệu
Tài liệu ghi:
Classes with < 30 groups are never used as a gate.

Đây là quyết định của FID-000, nhưng FID-001 đang dùng điều kiện R2 là <10 groups ở evaluation side.

Hai con số 10 và 30 đang phục vụ hai mục đích khác nhau:
- 10: quy tắc đánh giá split của Hydro.
- 30: quy tắc đủ dữ liệu để một lớp có thể tham gia gate trong FID-000.
Không nên để người đọc hiểu rằng có 10 groups là đủ nghiệm thu lớp. Hãy ghi rõ đây là hai ngưỡng có chức năng khác nhau, và cả hai cần được đánh giá lại bằng precision của KTC, không phải coi là quy luật phổ quát.
Pasted markdown.md
9. Tóm tắt quyết định đề xuất
Câu hỏi	Khuyến nghị
Q1 Holdout	B, không giữ Hydro holdout riêng
Q2 Split unit	114 shared-frame clusters, kèm sensitivity theo cable/session
Q3 Buffer	Tạm bỏ; kiểm tra lại bằng đơn vị chuẩn hóa
Q4 Clean frames	Contiguous video blocks, không chỉ nearest group
Q5 Calibration	Inner grouped split hoặc nested grouped validation
Q6 Stratification	Group-class pairs, có group integrity; cable là tiêu chí phụ
Q7 Seeds	Một split chính + repeated seeds để sensitivity
Q8 Leak checks	Bổ sung provenance, duplicate, preprocessing, augmentation và model-selection access
Q9 Risks	Phụ thuộc cable/session, rare classes, sampling imbalance, threshold bias, clean negatives
Q10 Plan	Tách split simulation, buffer sensitivity và split robustness

10. Nguồn tham khảo và độ tin cậy
Các kết luận về số liệu 193 groups, 114 clusters, 18 videos, 3 cables, sampling step và các kết quả mô phỏng đều lấy từ tài liệu bạn gửi. Tôi không xem các số này là đã được xác minh độc lập.

Các nguyên tắc phương pháp có thể đối chiếu với:
- scikit-learn — GroupKFold: giữ groups không xuất hiện ở cả train và test.
- scikit-learn — StratifiedGroupKFold: cố gắng bảo toàn tỷ lệ lớp trong khi giữ group integrity.
- scikit-learn — Nested versus non-nested cross-validation: lý do cần tách model selection khỏi đánh giá.
- scikit-learn — Cross-validation iterators: các cách chia và giới hạn của cross-validation.
Độ tin cậy tổng thể: High đối với các lỗi đơn vị buffer và hạn chế của holdout 20%; Medium đối với lựa chọn B thay cho A, vì chưa có thực nghiệm model; Medium đối với clean-frame blocks và calibration strategy, vì cần xem metadata đầy đủ.

Kết luận cuối: Tôi nghiêng về B, nhưng không muốn khóa FID-001 ngay hôm nay. Trước hết hãy chạy label-only simulation cho B, kiểm tra clean-frame blocks và đánh giá ảnh hưởng của cable/session. Khi ba vấn đề này được giải quyết, chúng ta mới có cơ sở để khóa split manifest.

Một nguyên tắc phải giữ xuyên suốt: split không được tối ưu để tạo ra điểm số đẹp; split phải bảo vệ được tính trung thực của điểm số.