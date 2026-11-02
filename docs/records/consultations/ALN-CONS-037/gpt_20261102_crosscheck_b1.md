Tôi đã rà soát bản EXP-018 lần cuối dựa trên mục tiêu Stage 0, các quyết định CONS-028/QĐ-88 và kết quả thử khô B1–B2.

Kết luận: CHƯA ĐỒNG Ý cho chạy lượt train chính thức B3. Hướng detector-first và mục tiêu Stage 0 là hợp lý. Tuy nhiên, kết quả B1 đã phát hiện lỗi ảnh hưởng trực tiếp đến tính đại diện của dữ liệu train: box dài bị cắt qua ranh ô khiến phần lớn box long scratch và một phần spaced strand bị loại. Ngoài ra, số liệu box trong bản hiện tại chưa tự đối soát được. Hai điểm này phải xử lý trước khi khóa dataset và train.
1. Các điểm tôi đồng ý
Hạng mục	Nhận xét
Mục tiêu Stage 0	Đúng phạm vi: kiểm tra pipeline và thu số liệu ban đầu, không tuyên bố model nền chính thức hoặc đạt cổng Good enough
Hydro ảnh gốc → LineVue ảnh gốc	Hợp lý cho lượt thử đầu, tránh khác biệt masked/unmasked do tiền xử lý
Không dùng LineVue để chọn checkpoint	Đúng; tránh dùng tập đích để lựa chọn model
Fold 0 làm valid, fold 1–4 làm train	Đúng về nguyên tắc nếu split theo frame/cluster trước khi tạo tile và áp dụng buffer đúng
LineVue 25 ảnh T11	Có thể dùng làm đối chiếu vận hành với Andy, nhưng không gọi là ground truth hay recall thực
S1-d	Ghi INCONCLUSIVE cho câu hỏi “nhanh hơn” là đúng vì chưa có mốc thời gian vẽ tay
Báo cả IoU 0,3 và 0,5	Hợp lý; cần giữ rõ luật ghép tâm 1–1 và không đổi luật sau khi xem kết quả

2. P0 — Phải sửa trước B3
P0.1 — Luật chia tile đang làm rơi box dài có hệ thống
Theo số liệu bạn đưa:
- 394/3.560 box bị rơi.
- long scratch: 180/495, tương đương 36,4%.
- spaced strand: 166/1.199, tương đương 13,8%.
- crushed: 30/376, tương đương 8,0%.
- 393/394 trường hợp do box dài cắt qua ranh tile, khiến mỗi mảnh nhỏ hơn ngưỡng giữ 50%.
Đây không còn là mất dữ liệu ngẫu nhiên. Cơ chế hiện tại gây thiên lệch theo hình dạng và lớp. Nếu train ngay, model có thể học thiếu nghiêm trọng các defect dài; kết quả Hydro valid và LineVue sẽ khó diễn giải.

Tôi không khuyến nghị chốt ngay quy tắc:
Giữ mảnh box khi mảnh ≥50% HOẶC dài ≥64 px theo trục cáp.

Lý do: một box gốc có thể tạo ra nhiều mảnh ≥64 px ở nhiều tile. Nếu mỗi mảnh đều được xem là một đối tượng độc lập, một defect có thể bị nhân thành nhiều target. Ngược lại, nếu giữ box nguyên nhưng phần lớn box nằm ngoài tile, nhãn có thể không còn khớp với ảnh đầu vào.

Hướng sửa nên ưu tiên:
1. Thử tile có overlap lớn hơn hoặc thay đổi vị trí tile để giảm trường hợp defect dài bị cắt.
2. Định nghĩa rõ cách xử lý box giao ranh: box gốc, box bị clip, hoặc ignore region; không trộn các cách.
3. Mỗi defect gốc phải giữ được ID để truy vết các tile/mảnh phát sinh từ nó.
4. Nếu một defect xuất hiện ở nhiều tile, phải có quy tắc tránh nhân target và tránh tính trùng khi đánh giá.
5. Kiểm tra riêng theo lớp, chiều dài box, số tile bị cắt và defect group trước khi chốt.
Ngưỡng 64 px chỉ nên là giả thuyết để thử, không phải ngưỡng kỹ thuật đã được chứng minh. Nếu dùng, cần đăng ký trước khi dựng lại dataset và giải thích vì sao ngưỡng đó phù hợp với độ phân giải, chiều rộng cáp và kích thước defect.
P0.2 — Số box chưa đối soát được
Bản hiện tại có ba con số:
- Tổng box Hydro: 3.864.
- Box sau bỏ vùng đệm: 3.560.
- Box rơi khi dựng tile: 394.
- Box trong train + valid: 2.687 + 675 = 3.362.
Nhưng:
\[
3.560 - 394 = 3.166
\]

Trong khi số box được ghi nhận trong tile là 3.362, chênh 196 box.

Cần làm rõ trước khi chạy:
- 3.560 là số box gốc sau buffer hay số box đã được phân bổ vào tile?
- 394 là số box gốc bị loại hoàn toàn, hay số lần box bị loại ở cấp tile?
- 3.362 là số defect gốc duy nhất hay tổng số annotation sau khi một box xuất hiện ở nhiều tile?
- Có box nào được tính nhiều lần do tile overlap hoặc do một box sinh nhiều mảnh không?
Tôi cần một bảng reconciliation có các cột tối thiểu:

source_box_id, fold, defect_group, class, tile_ids, original_area, retained_area, retention_status, number_of_fragments, reason_dropped.

Không nên chỉ sửa phần mô tả trong báo cáo. Cần kiểm tra lại dữ liệu và manifest thực tế.
P0.3 — Sửa luật dựng tile thì phải tạo lại dataset và khóa lại SHA
Vì B1 đã chạy và phát hiện lỗi, bản dataset hiện tại không còn là dataset phù hợp để dùng cho B3 nếu chưa xử lý box rơi.

Sau khi sửa:
- Chạy lại dataset.
- Lưu cấu hình tile và luật box clipping/retention.
- Lưu SHA của ảnh, annotation đầu vào, manifest, config và INFO.json.
- Xuất thống kê trước/sau theo lớp và theo defect group.
- Xác nhận train/valid không có defect group hoặc frame bị giao nhau.
- Ghi lại phiên bản dataset; không ghi đè kết quả V0 như thể chưa từng tồn tại.
V0 vẫn giữ làm bằng chứng thử khô và ghi nhận lỗi. Dataset sửa phải có phiên bản hoặc run ID mới.
3. P1 — Nên bổ sung trước khi khóa kế hoạch
P1.1 — S1-b cần nói rõ metric nào là chính
Hiện tại S1-b có recall/precision theo lớp, ghép tâm 1–1, IoU 0,3 và 0,5, thêm mAP50.

Tôi đề nghị ghi rõ:
- Primary: precision/recall theo lớp với luật ghép tâm 1–1 tại IoU ≥ 0,5.
- Diagnostic: cùng cách ghép tại IoU ≥ 0,3.
- Secondary: RF-DETR mAP50 theo cách tính chuẩn của framework.
- Báo support theo lớp: số box và số defect group trong valid.
- Nếu một lớp có quá ít defect group, ghi INSUFFICIENT_EVIDENCE, không diễn giải kết quả như bằng chứng model nhận diện tốt hoặc kém.
Lưu ý: mAP50 của framework có thể dùng cách matching khác với metric ghép tâm 1–1 của bạn. Không nên trình bày chúng như hai cách tính tương đương.
P1.2 — S1-c không được gọi là recall thực trên LineVue
Tên metric nên đổi thành:
- coverage_of_Andy_reference_boxes: tỷ lệ box Andy có box model ghép được.
- class_agreement_with_Andy: mức đồng thuận lớp trên các box ghép được.
- proposals_per_image.
- unmatched_proposals.
- proposals_on_Andy_marked_non_defect_regions.
Lý do: Andy không phải chuyên gia cáp, và 25 ảnh pilot không phải bộ nhãn chuyên gia. Các box Andy chưa đánh dấu cũng không thể mặc định là negative.
P1.3 — Threshold suy luận
Nếu dùng một threshold cố định, cần ghi rõ đó là threshold vận hành thử, không phải xác suất đã hiệu chuẩn.

Có thể báo thêm bảng kết quả ở một số threshold đã đăng ký trước, nhưng không chọn threshold tốt nhất dựa trên 25 ảnh LineVue rồi báo như kết quả độc lập.
P1.4 — Kết quả thử khô B2
B2 cho thấy:
- 1 epoch: 1.108 giây.
- VRAM đỉnh: 4.578 MB/6 GB.
- Ước lượng 15 epoch khoảng 4,6 giờ.
Tôi đồng ý dùng B2 để lập kế hoạch tài nguyên. Nhưng 15 epoch chưa phải cấu hình đã được xác nhận. Số epoch, early stopping, patience và metric chọn checkpoint phải được ghi vào config trước B3. Không dùng LineVue để quyết định checkpoint.
4. Bảng quyết định cuối
Hạng mục	Quyết định
Mục tiêu Stage 0	Đồng ý
Hydro ảnh gốc → LineVue ảnh gốc	Đồng ý
RF-DETR Small	Đồng ý cho thử nghiệm
Fold 0 valid, fold 1–4 train	Đồng ý có điều kiện
Luật giữ box hiện tại ≥50%	Không đồng ý
Luật mới ≥50% hoặc ≥64 px	Chưa chốt
Đối soát 3.560 / 394 / 3.362	Chưa đạt
S1-b và S1-c	Cần làm rõ metric và cách gọi
B2 đo tốc độ	Chấp nhận làm thử khô
Chạy B3	Chưa cho chạy

5. Điều kiện để tôi đồng ý B3
Chỉ cần xử lý đúng bốn việc sau:
1. Sửa luật chia tile/giữ box, đặc biệt với box dài và các lớp long scratch, spaced strand.
2. Đối soát được toàn bộ số box từ 3.864 box nguồn đến box train/valid và box bị loại.
3. Tạo lại dataset, xác nhận không leakage giữa train và valid, lưu SHA và thống kê theo lớp.
4. Khóa config B3: tile, overlap, box clipping, sampling ô trống, epoch/early stopping, threshold suy luận và metric.
Sau đó có thể chạy Stage 0. Không cần đợi EXP-004 hay một model nền chính thức mới được phép thử pipeline.

Một lưu ý về phạm vi: ngay cả khi B3 chạy thành công và S1-b/S1-c có số liệu tốt, kết luận vẫn chỉ là lượt thử Stage 0 trên cấu hình và dữ liệu đã đăng ký. Nó chưa chứng minh model chuyển giao tốt sang LineVue, chưa chứng minh độ chính xác chuyên gia, và chưa chứng minh tiết kiệm thời gian so với vẽ tay.

Tôi đồng ý với hướng và mục tiêu của EXP-018, nhưng chưa đồng ý với dataset B1 V0 và việc bắt đầu B3 ngay lúc này.