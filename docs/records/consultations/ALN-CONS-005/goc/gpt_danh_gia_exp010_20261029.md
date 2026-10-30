2. Những điểm tôi chưa đồng ý hoặc cần làm rõ
2.1. Cần phân biệt “group split” và “cluster split” thật rõ
Báo cáo định nghĩa:
- Defect group = (cable, anomaly_id).
- Split cluster = các groups có ít nhất một frame chung.
- Có 193 groups, được gom thành 114 clusters.
Cách này có lý: nếu hai groups cùng xuất hiện trong một frame, không nên để chúng rơi vào hai phía train và evaluation. Nhưng có một điều kiện bắt buộc:

Một defect group phải luôn nằm trọn trong một split, bất kể nó xuất hiện ở bao nhiêu pass, video hay side.

Tức là không được chia frame của cùng một anomaly_id ra train và evaluation. Sau đó mới gom các groups có frame chung thành connected cluster để giữ thêm ràng buộc đồng xuất hiện.

Tôi đề nghị FID-001 phải có hai kiểm tra leakage riêng:
1. group_id không xuất hiện ở cả train và evaluation.
2. shared_frame_id không xuất hiện ở cả train và evaluation.
Báo cáo đã ghi nhận 0 shared frames ở các scheme, nhưng nên công bố rõ cả kiểm tra group-level, thay vì để người đọc phải suy ra từ định nghĩa cluster. ALN-EXP-010_20261029_GROUP_EDA_v1.1.docx

2.2. Kết quả F2 tốt, nhưng chưa đủ để kết luận F2 là lựa chọn cuối cùng
S8 so sánh:
Phương án	Frames giữ lại	Giảm	Group–class coverage	Box coverage
F0 — all frames	2.639	0%	100%	100%
F1 — 1 frame/pass	481	81,8%	99,2%	20,9%
F2 — 2 frames/pass	924	65,0%	100%	38,5%

F2 có ưu điểm đáng kể:
- Giữ 100% group coverage.
- Giữ 100% group–class coverage.
- Giữ 100% group–video coverage.
- Giảm 65% số frame so với F0.
- Mean visual diversity gần F0 hơn F1.
Tuy nhiên, có một vấn đề lớn: F2 chỉ giữ 38,5% box coverage. Nghĩa là chỉ giữ được một phần tương đối nhỏ các annotation boxes ban đầu.

Điều này không tự động chứng minh F2 không tốt. Một damage group có thể được nhìn thấy trên nhiều frame với các box gần như trùng lặp. Nhưng nó có nghĩa là “giữ được tất cả group–class pairs” không đồng nghĩa với “giữ được đủ sự đa dạng cần thiết để train detector”.

Ví dụ, một group–class pair có thể còn một frame đại diện nhưng mất:
- Các box nhỏ hơn hoặc khó phát hiện hơn.
- Các hình thái khác nhau của defect trong cùng pass.
- Các trường hợp defect ở rìa ảnh.
- Những biến thể về góc nhìn, độ sáng hoặc độ sắc nét.
Đề xuất: F2 nên được đưa vào EXP-001 làm ứng viên chính, nhưng không được chốt là training dataset chính thức ngay bây giờ.

EXP-001 cần so sánh ít nhất ba phương án:
- F0: toàn bộ frame trong phạm vi dữ liệu đủ điều kiện.
- F1: một frame mỗi pass.
- F2: hai frame mỗi pass.
Ngoài coverage hiện có, cần đo thêm phân bố box size, số box/group, số box/class, độ đa dạng vị trí box và tỷ lệ box nhỏ được giữ lại.
ALN-EXP-010_20261029_GROUP_EDA_v1.1.docx
2.3. Phải giải thích vì sao F0 chỉ có 2.639 frames, không phải 4.798
Đây là điểm cần làm rõ trong tài liệu.

Báo cáo mô tả Hydro có 4.798 frames, nhưng bảng S8 ghi F0 “all frames” là 2.639. Người đọc có thể hiểu nhầm rằng F0 là toàn bộ dataset Hydro.

Có thể F0 ở đây chỉ là tập frames có liên quan đến các defect groups hoặc nằm trong phạm vi đủ điều kiện thinning. Nhưng báo cáo chưa giải thích ngay tại bảng S8.

Cần bổ sung:
- 2.639 frames được lấy từ tập nào?
- 2.159 frames còn lại là clean frames hay bị loại bởi điều kiện nào?
- EXP-001 có thinning cả clean frames hay chỉ defect-associated frames?
- Nếu clean frames được giữ riêng, chúng được đưa vào training như thế nào?
Điều này quan trọng vì detector cần cả positive và negative examples. Không thể chỉ tối ưu số frame có defect mà bỏ qua việc đại diện cho cable sạch.
ALN-EXP-010_20261029_GROUP_EDA_v1.1.docx
2.4. Không nên diễn giải 114 clusters là 114 mẫu độc lập về mặt thống kê
114 là số cluster theo quy tắc kết nối shared-frame. Đây là đơn vị tổ chức split, không chứng minh 114 clusters độc lập về vật lý hoặc acquisition.

Chính báo cáo cũng ghi nhận phụ thuộc theo cable. Vì vậy:
- 193 groups là số damage groups được chuyên gia định danh.
- 114 clusters là số đơn vị split sau khi áp dụng ràng buộc shared-frame.
- 3 cables là các acquisition contexts lớn.
- 18 videos là các tổ hợp side × pass.
Không nên thay thế khái niệm này cho nhau. Đặc biệt, không nên báo cáo “n = 114 independent defects” hoặc “n = 193 statistically independent samples”.

Tôi đồng ý với ghi chú giới hạn ở §7: physical/acquisition independence chưa được chứng minh. ALN-EXP-010_20261029_GROUP_EDA_v1.1.docx

2.5. Đề xuất holdout và 5-fold CV cần được diễn giải đúng mục đích
Holdout 20% có 39 evaluation groups, nhưng nhiều class chỉ có 3–7 groups. Theo quy tắc R2 của báo cáo, 6/7 classes có ít hơn 10 evaluation groups. Vì vậy, lựa chọn 5-fold CV cho development scoring là hợp lý.

Tuy nhiên, 5-fold CV không giải quyết được hoàn toàn vấn đề ít group:
- Bent strand chỉ có 15 groups.
- Welded strand chỉ có 17 groups.
- Long scratch chỉ có 24 groups.
- Crushed chỉ có 29 groups.
Mỗi fold evaluation sẽ có rất ít groups của các class này. Metric per-class vì vậy có thể dao động mạnh.

Tôi đề nghị kết quả model sau này phải báo cáo đồng thời:
1. Metric tổng hợp trên toàn bộ evaluation groups.
2. Metric theo từng class, kèm số groups thực tế.
3. Metric theo từng cable.
4. Confidence interval ở cấp group, không bootstrap từng frame hoặc box như thể chúng độc lập.
5. Số lần một group được đánh giá qua các fold và cách tổng hợp prediction.
5-fold CV ở đây là phương án đánh giá phát triển tốt hơn holdout đơn, chứ không phải bằng chứng rằng dataset đã đủ lớn để kết luận chắc chắn cho mọi class.
3. Đánh giá riêng phần LineVue
Phần LineVue có giá trị, nhưng phải giữ đúng giới hạn của dữ liệu hiện tại.

Báo cáo cho biết:
- Median anomaly cluster: 10 images, trải trên 57 frames.
- P90: 21 images, trải trên 123 frames.
- Median khoảng cách giữa hai anomaly clusters liên tiếp: 3.193,5 frames.
- Chỉ 22/94 khoảng cách giữa các clusters có chứa một ảnh trong folder good.
Điều này gợi ý LineVue có các anomaly clusters tương đối ngắn và cách xa nhau; phần lớn khoảng cable giữa các clusters không được trích xuất thành ảnh trong dataset hiện tại.

Hệ quả đối với thiết kế dữ liệu: LineVue có thể cung cấp nhiều ảnh anomaly nhưng chưa chắc cung cấp đủ ảnh clean để đánh giá false positives trên cable sạch.

Tôi đề nghị FID-002 phải phân biệt rõ ba trường hợp:
- confirmed clean: có xác nhận chuyên môn rằng vùng cable không có defect.
- customer good flag: ảnh nằm trong folder good, nhưng chưa được xác nhận ground truth.
- unlabeled / unknown: chưa có đủ thông tin để kết luận.
Không nên dùng good folder làm negative ground truth. Điều này cũng phù hợp với phát hiện cũ trong EXP-000 rằng customer flags không đồng nghĩa với ground truth.

Ngoài ra, EXP-011 nên đo displacement và duplicate content trước khi loại ảnh. Khoảng cách frame lớn không tự chứng minh rằng hai ảnh khác nhau về nội dung; ngược lại, khoảng cách frame nhỏ cũng không tự động chứng minh hai ảnh là duplicate.
ALN-EXP-010_20261029_GROUP_EDA_v1.1.docx
4. Đánh giá các đề xuất trong §6
Đề xuất	Đánh giá	Quyết định tôi khuyến nghị
FID-001: split theo cluster 114	Đồng ý	Bổ sung kiểm tra group-level leakage
Drop train frames trong ±15 frames quanh evaluation group	Đồng ý có điều kiện	Giữ như quy tắc bảo vệ bổ sung; kiểm tra theo từng video
Development scoring bằng 5-fold CV	Đồng ý	Báo cáo per-class, per-cable và group-level CI
FID-000: score theo group và group–class pair	Đồng ý	Không dùng box làm đơn vị độc lập để tính sample size
EXP-001: giữ mọi pass, thinning bên trong pass	Đồng ý	Giữ nguyên
EXP-001: F2 là ứng viên chính	Đồng ý có điều kiện	Phải so sánh với F0/F1 và kiểm tra box-size coverage
FID-002: LineVue cần bổ sung clean samples	Đồng ý	Tách confirmed clean khỏi customer good flag
Class dưới 30 groups: chưa kết luận	Đồng ý	Không dùng các class này làm cổng quyết định độc lập

ALN-EXP-010_20261029_GROUP_EDA_v1.1.docx
Một điểm tôi muốn nhấn mạnh: quy tắc ±15 frames chỉ xử lý rủi ro gần nhau trong cùng video. Nó không thay thế group-level split, cũng không bảo đảm loại hết sự tương quan giữa các video hoặc acquisition conditions. Vì thế nên coi đây là lớp bảo vệ bổ sung, không phải đơn vị split chính.
5. Các việc cần yêu cầu bổ sung trước khi tiến hành
Tôi sẽ không yêu cầu chạy lại toàn bộ EXP-010. Báo cáo đã có nhiều kết quả tốt; nên bổ sung đúng những phần còn thiếu để tránh lãng phí.
P0 — Bắt buộc trước FID-001
1. Xuất bảng chứng minh mỗi anomaly_id chỉ thuộc một split.
2. Xuất bảng chứng minh không có shared_frame_id giữa train và evaluation.
3. Xác nhận rõ 114 clusters được tạo ra từ những quy tắc nào, và toàn bộ các pass/side của một defect group được giữ cùng nhau.
4. Làm rõ phạm vi 2.639 frames trong F0 so với tổng 4.798 frames.

P1 — Bắt buộc trước khi chốt EXP-001
5. Phân tích box coverage theo class, box size và group.
6. Đếm số box nhỏ, box ở rìa ảnh được giữ trong F1/F2.
7. So sánh độ đa dạng hình ảnh trong từng pass, không chỉ mean dHash.
8. Xác định chiến lược giữ clean frames và negative examples.

P2 — Cần trước khi kết luận về generalization
9. Báo cáo mức độ phụ thuộc theo cable và video.
10. Xác định giới hạn của 3-cable dataset đối với khả năng tổng quát hóa.
11. Xây dựng LineVue clean/negative validation set có ground truth được xác nhận.

6. Trình tự triển khai tôi đề xuất
1. ALN-EXP-010 — DONE
   
   Group-level EDA, similarity, split sensitivity, thinning candidates và LineVue cluster structure.
   Hoàn thành
2. FID-000 — Measurement & Evaluation Standard
   
   Khóa đơn vị đo: frame, box, defect group, group–class pair, cluster và cable. Quy định metric, aggregation và confidence interval.
3. FID-001 — Hydro Split
   
   Tạo group/cluster-level 5-fold split, kiểm tra leakage và xuất manifest bất biến.
4. EXP-001 — Frame Thinning
   
   So sánh F0/F1/F2, đo box coverage và giữ đầy đủ pass. Chọn chiến lược bằng tiêu chí được khóa trước khi xem kết quả.
5. FID-002 — LineVue Evaluation Set
   
   Xác định target-domain evaluation set, phân biệt confirmed clean, customer flags và unlabeled.
6. EXP-002 — Baseline / Transfer Evaluation
   
   Chỉ bắt đầu sau khi Hydro split, LineVue gold và measurement standard đã sẵn sàng.

Thứ tự FID-002 có thể được chuẩn bị song song với FID-001 và EXP-001, nhưng phải hoàn thành trước khi dùng LineVue để kết luận về khả năng transfer của model.
7. Hai vấn đề về reproducibility và quản lý bằng chứng
Có hai điểm nhỏ nhưng tôi không muốn bỏ qua:
- Báo cáo ghi official run có commit a7d384a nhưng uncommitted changes: true. Vì vậy cần xác định chính xác script và config nào đã chạy, những thay đổi chưa commit là gì, và kết quả có thể tái tạo từ commit đó hay không.
- v1.1 nói rõ các hình được vẽ lại, không tính lại thống kê. Đây là cách làm hợp lý, nhưng cần bảo đảm các bảng, figures, CSV, JSON và README cùng trỏ đến một bộ kết quả chính thức.
Tôi khuyến nghị không sửa đè kết quả EXP-010. Nếu phát hiện sai sót thì tạo amendment hoặc bản v1.2, giữ nguyên run gốc và ghi rõ phần nào được tính lại.
ALN-EXP-010_20261029_GROUP_EDA_v1.1.docx

8. Kết luận cuối cùng
EXP-010: PASS ở cấp độ EDA
Tôi đánh giá EXP-010 là một báo cáo tốt, có tính hệ thống và đã tạo ra các quyết định thiết kế quan trọng. Đặc biệt, ba phát hiện có giá trị cao nhất là:
1. Hydro phải được chia theo defect group/cluster, không chia ngẫu nhiên theo frame.
2. Các pass chứa thông tin khác nhau; phải giữ pass, chỉ giảm frame bên trong từng pass.
3. Số lượng group theo class thấp hơn nhiều so với số lượng frame/box; kết quả model phải được đánh giá theo group và cable.
Nhưng tôi chưa đề nghị chuyển ngay sang training. Còn ba điểm phải giải quyết: kiểm chứng group-level leakage trong FID-001, làm rõ phạm vi F0 = 2.639 frames, và đánh giá xem F2 có giữ đủ sự đa dạng box cần thiết cho object detection hay không.

Quyết định của tôi: chấp nhận EXP-010 v1.1 làm bằng chứng đầu vào cho thiết kế FID-000, FID-001 và EXP-001; không chấp nhận việc diễn giải F2 là phương án tối ưu cuối cùng, hoặc coi 193 groups/114 clusters là 193/114 mẫu độc lập về thống kê.

Bước tiếp theo hợp lý nhất là hoàn thiện FID-000 và FID-001, đồng thời giao EXP-001 kiểm chứng F2 bằng box-level coverage và visual diversity — thay vì chỉ tối ưu số lượng frame được giảm.