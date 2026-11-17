Duyệt ALN-EXP-141 v0.2 — trước thử nghiệm
DUYỆT CÓ ĐIỀU KIỆN — CHƯA GO CHẠY X141
Tôi đã đọc toàn bộ README v0.2, gồm nguồn dữ liệu, bảng đối chiếu Technical Specification, chuỗi B0a–B11, sáu chỉ tiêu, rủi ro và lịch sử sửa đổi.

Kết luận: Tôi đồng ý với mục tiêu, phạm vi PILOT và hướng kiến trúc của EXP-141. Tuy nhiên, chưa nên chạy trên 20 ảnh X141 cho đến khi đóng các điểm P0 dưới đây. Lý do chính không phải thiếu thêm mô hình, mà là phải bảo đảm máy thực sự chạy đúng đặc tả đang được kiểm tra và kết quả đo không bị sai lệch bởi cách review.
1. Những phần tôi duyệt
Phần	Kết luận	Lý do
PILOT_X141, không phải nghiệm thu	Duyệt	Phân biệt rõ pilot với Gold v2 và good-enough
GPT tắt, không train, 0 USD	Duyệt	Giữ đúng giới hạn thử nghiệm
Chạy máy trên 917 ảnh, người review 20 ảnh	Duyệt	Phân biệt thống kê phân bố với đánh giá có nhãn
X141 gồm 20 ảnh / 10 video	Duyệt có giới hạn	Phù hợp pilot công người; chưa đủ để kết luận tổng quát
RF-DETR một lớp, box còn lại vẫn lưu	Duyệt	Không biến top 7 thành cơ chế loại bỏ ứng viên
SAM 3 tách vết, đo 17 đặc tính, gọi lớp và cờ	Duyệt hướng	Đúng mục tiêu kiểm tra toàn chuỗi
Bản có / không đặc tính trên cùng box	Duyệt hướng	Có thể so sánh có kiểm soát nếu sửa cách đo và review
X141 không dùng làm train hay Gold	Duyệt	Tránh biến dữ liệu pilot thành dữ liệu huấn luyện hoặc nghiệm thu

Các giới hạn về model đã thấy video, cáp B/C không có ảnh lỗi và việc X140F đã được đo trước được README ghi nhận tương đối rõ. Đây là điểm tốt, cần giữ nguyên trong báo cáo kết quả. 【turn82file0】
2. P0 — phải sửa trước khi chạy
P0.1. Khóa được sự tương đương giữa Sổ đặc tính và code
Đây là điều kiện quan trọng nhất.

README tự xác nhận hiện trạng:
- Công thức 17 đặc tính trong Sổ đang ghi phiên bản cũ, không khớp do_full_v5.
- Bộ gọi lớp goi_lop_full.joblib chưa được ghi đầy đủ vào Sổ.
- Các ngưỡng và tham số trong vung_abrasion.py còn viết cứng.
- Ba tham số ẩn chưa được đưa vào YAML.
- DT00b chưa kiểm tra đầy đủ sự tương ứng giữa Sổ, YAML và code.
B0a/B0b đi đúng hướng, nhưng tôi yêu cầu đầu ra kiểm tra phải cụ thể hơn:
1. Mỗi đặc tính có feature_id, công thức, đơn vị, vùng đo, điều kiện hợp lệ và phiên bản công thức.
2. d_canh phải được xác định rõ là một trong 17 đặc tính hay là đặc tính thứ 18. Không để số lượng đặc tính trong Sổ, code và bộ gọi lớp khác nhau.
3. Mọi tham số ẩn phải có tên, đơn vị, giá trị, phạm vi áp dụng theo cáp/lớp và nguồn cấu hình.
4. Bộ gọi lớp phải ghi đủ danh sách đầu vào, thứ tự đầu vào, xử lý giá trị thiếu, phiên bản và SHA-256 model.
5. DT00b phải kiểm tra được giá trị và công thức thực tế, không chỉ kiểm tra tên feature hoặc tên file.
6. Thay <commit> bằng commit SHA thực tế hoặc một mã phiên bản bất biến tương đương. Không được để placeholder trong bản khóa.
Điểm đặc biệt: việc sửa Sổ không tự động chứng minh code đúng. Cần có kiểm thử đối chiếu đầu ra trên cùng input: code hiện tại, code sau ap_chuan.py, và giá trị được tính theo đặc tả đã khóa.
P0.2. B0b phải xác định chính xác phép tái lập lô 2
README ghi yêu cầu tái lập 27 / 5 / 23 / 63, nhưng chưa giải thích ngay tại đây bốn con số lần lượt là gì, lấy từ file nào và so sánh theo điều kiện nào.

Tôi yêu cầu ghi rõ:
- Tên bốn đại lượng, đơn vị và mẫu số.
- Dataset manifest và SHA của lô 2.
- Model, code, YAML, NMS, preprocessing, tham số inference và phiên bản đặc tính.
- Sai số cho phép: tuyệt đối hay tương đối, và tiêu chí nào buộc dừng.
- File kết quả cũ được dùng làm chuẩn đối chiếu.
Không được coi việc tái lập bốn con số là đạt nếu chỉ khớp tổng số mà sai phân bố theo ảnh, box hoặc lớp.

Quy tắc: B0b không đạt thì dừng, không chạy X141. Nếu tái lập được với tham số cũ nhưng thay đổi khi dùng px/sợi theo từng cáp, phải lưu bảng chênh lệch riêng; không được trộn hai cấu hình trong cùng một kết quả.
P0.3. Sửa cách review để đo độ đúng của tên lớp
Đây là điểm tôi chưa đồng ý với thiết kế B10 hiện tại.

B10 dự kiến hiển thị đồng thời cờ và tên lớp máy. Rủi ro neo theo gợi ý máy đã được ghi ở §7, nhưng chỉ ghi rủi ro là chưa đủ. Nếu Andy nhìn thấy tên lớp máy trước khi chọn lớp, chỉ tiêu “tên lớp đúng” có thể đo mức độ Andy chấp nhận gợi ý, không phải độ đúng độc lập của bộ gọi lớp.

Tôi yêu cầu chia review tên lớp thành hai lượt:
1. Lượt độc lập: Andy xem box và ảnh nhưng chưa thấy tên lớp máy; chọn lớp hoặc UNCERTAIN.
2. Lượt có hỗ trợ: mới hiện tên lớp máy; Andy xác nhận hoặc đổi lớp. Ghi nhận việc đổi lớp và lý do.
Kết quả phải tách:
- class_accuracy_blind: độ đúng trước khi xem gợi ý máy.
- class_acceptance_after_reveal: tỷ lệ chấp nhận sau khi xem gợi ý.
- class_correction_rate: tỷ lệ phải sửa gợi ý máy.
Không dùng tỷ lệ chấp nhận sau khi hiện tên lớp làm bằng chứng duy nhất rằng bộ gọi lớp chính xác.
P0.4. Khóa định nghĩa phép tính sáu chỉ tiêu
Bảng §4 đã có hướng đo đúng, nhưng cần định nghĩa chính xác đơn vị và phép ghép trước khi chạy. 【turn82file0】

Cờ bắt lỗi

Công thức hiện tại:
\[
\frac{\text{box Andy giữ có cờ đỏ}}
{\text{tổng box Andy giữ}}
\]

Đây là tỷ lệ box lỗi được gắn cờ trong các box Andy xác nhận, gần với recall của cờ trên các box được giữ. Không phải precision của cờ. Giữ được công thức, nhưng nên gọi tên chính xác.

Cờ gọn
\[
\frac{\text{box cờ đỏ}}
{\text{tổng box được xét}}
\]

Đây là tỷ lệ workload bị đưa vào cờ đỏ. Cần nêu rõ mẫu số là toàn bộ box trước hay sau dedup và trước hay sau lọc ngoài cable strip.

Cờ đúng
\[
\frac{\text{box cờ đỏ Andy xác nhận là lỗi}}
{\text{tổng box cờ đỏ được Andy đánh giá}}
\]

Cần giữ riêng với chỉ tiêu cờ bắt lỗi. Không gộp hai tỷ lệ này.

Tìm vết

Công thức hiện tại dùng “vết máy tìm / (vết máy tìm + Andy vẽ thêm)” cần được làm rõ:
- Ghép box/mask máy với Reference bằng quy tắc one-to-one nào?
- Một vết bị chia thành nhiều box được tính ra sao?
- Box trùng từ RF và PIXEL_REGION được dedup thế nào?
- Một box máy ghép với hai vết người vẽ có được tính là một hay hai?
- IoU 0,3 là ngưỡng chính, IoU 0,5 là báo cáo phụ — cần giữ nhất quán.
Không dùng số lượng box thay thế số lượng defect instance. Nếu không có quy tắc ghép một-một, recall có thể bị tăng hoặc giảm tùy cách đếm.

Tên lớp đúng

Phải chốt mẫu số là các box có Reference class hợp lệ, đã được Andy đánh giá, và không phải UNCERTAIN. Cần báo cả số lượng mẫu theo lớp; không chỉ báo tỷ lệ tổng.
P0.5. Không gọi “có đặc tính” là cải thiện nhờ đặc tính nếu nhánh can thiệp vẫn gộp nhiều thay đổi
Hiện hai nhánh gồm:
- Không đặc tính: DINOv2 chỉ ảnh.
- Có đặc tính: DINOv2 + 17 đặc tính + chặn ABRASION.
Do đó, nếu nhánh có đặc tính tốt hơn, chưa thể kết luận phần tăng đến từ 17 đặc tính. Nó có thể đến từ chặn ABRASION.

Tôi chấp nhận phép so sánh này cho pilot nếu báo đúng tên là:

DINOv2-only so với DINOv2 + 17 features + ABRASION gate.

Không viết kết luận “17 đặc tính làm tăng độ chính xác” nếu chưa tách ablation. Bản thử nghiệm sau có thể tách riêng:
- DINOv2-only.
- DINOv2 + 17 đặc tính.
- DINOv2 + 17 đặc tính + ABRASION gate.
Đối với X141, không cần mở rộng thêm nhánh nếu vượt ngân sách pilot; chỉ cần giới hạn đúng kết luận.
P0.6. Xác định rõ nguồn và trạng thái của box/mask
Tôi muốn mỗi box và mask có lineage đủ để truy ngược:
- RF_DETR, PIXEL_REGION, hoặc nguồn khác.
- Box gốc, box sau NMS, box sau lọc cable strip.
- Mask từ SAM, mask đã sửa, mask lỗi hoặc không có mask.
- validity và failure_reason.
- Feature nào không đo được và lý do.
- Box nào là box trùng sau merge/dedup.
NO_VALID_MASK không được hiểu là không có lỗi. Box không có mask hợp lệ vẫn phải được tính trong đánh giá box nếu Reference xác nhận có defect. Nếu không, kết quả sẽ vô tình chỉ đánh giá những vùng mà SAM đã tách được.
3. P1 — nên bổ sung vào README trước khi khóa bản chạy
1. Báo cáo theo video và cáp: 20 ảnh là pilot, 10 video là đơn vị nhóm; không xem 20 ảnh là 20 quan sát độc lập.
2. Báo số lượng mẫu bên cạnh tỷ lệ: ví dụ 75% phải kèm n/N. Với số mẫu nhỏ, tỷ lệ cao vẫn có thể không ổn định.
3. Báo riêng cáp B/C: không có defect trong mẫu thì kết quả gọi lớp và bắt lỗi phải là NOT EVALUABLE, không phải 100% đúng.
4. Báo active_seconds và thời gian chờ riêng: không cộng thời gian GPU hoặc thời gian máy xử lý vào công người.
5. Lưu thao tác review: giữ, bỏ, đổi lớp, sửa box, vẽ thêm, mở rộng/thu nhỏ, và trạng thái chưa chắc chắn.
6. Không dùng kết quả 917 ảnh để báo P/R: phần này chỉ được dùng báo phân bố, số ứng viên, tỷ lệ mask hợp lệ và phân bố đặc tính.
7. Không tự động nâng bậc feature: kết quả pilot chỉ được đưa ra đề xuất. Một dòng ĐẠT trên X141 không tự động đủ điều kiện chuyển THRESHOLD_VALIDATED hoặc cấp quyền xep_hang.
4. Sáu chỉ tiêu §4: tôi chấp nhận mức mục tiêu, nhưng không chấp nhận coi đó là chuẩn nghiệm thu
Chỉ tiêu	Mức mục tiêu trong README	Cách tôi chấp nhận kết quả
Công người	≤ 28 giây/ảnh	Mục tiêu pilot, phải so với chất lượng cuối tương đương
Cờ bắt lỗi	≥ 75%	Báo n/N, theo video và lớp
Cờ gọn	≤ 50%	Báo tỷ lệ workload, không suy ra độ chính xác
Cờ đúng	Báo số	Báo precision của cờ, kèm mẫu số
Tìm vết	≥ 0,65	Báo IoU 0,3 chính và 0,5 phụ, có quy tắc ghép
Tên lớp đúng	≥ 70%	Ưu tiên kết quả trước khi hiện gợi ý máy

Có hai điểm cần nhấn mạnh:
- Mốc công người 28 giây/ảnh là mục tiêu giảm 20% so với 34,9 giây/ảnh, không phải bằng chứng rằng hệ thống đã tiết kiệm công nếu chất lượng cuối thấp hơn.
- Không nên kết luận “đạt” chỉ dựa trên tỷ lệ tổng khi khoảng tin cậy theo video còn rộng. README đã ghi “CHƯA RÕ” khi KTC chồng mức; cần giữ nguyên quy tắc này.
5. Điều kiện GO cuối cùng
Checklist trước khi chạy X141

0/7 điều kiện được xác nhận


[ ] B0a: Sổ V3, DT00b, YAML và code đồng bộ; không còn placeholder commit.
[ ] B0b: tái lập lô 2 theo đúng bốn đại lượng đã định nghĩa; lưu artifact đối chiếu.
[ ] B0c: X140F và X141 đăng ký registry, manifest, SHA-256 và leak guard pass.
[ ] B10: review hai lượt cho tên lớp; ghi active_seconds và thao tác.
[ ] §4: công thức sáu chỉ tiêu, matching, dedup và mẫu số được khóa.
[ ] Mọi cấu hình/model/code/prompt/SAM/NMS/preprocessing được pin hash; GPT tắt, train tắt.
[ ] Andy duyệt README phiên bản cuối theo QĐ109.
Danh sách này dùng để tự kiểm tra; không thay thế xác nhận kỹ thuật hoặc quyết định của Andy.

Sau khi đủ các điều kiện trên: có thể GO chạy B1–B11 trên X141 theo đúng phạm vi pilot. Nếu một điều kiện P0 chưa đạt, dừng ở bước chuẩn bị tương ứng; không chạy nửa chuỗi rồi dùng kết quả để kết luận toàn chuỗi.
6. Quyết định cuối
- Duyệt: mục tiêu, kiến trúc, phạm vi PILOT_X141, hai nhánh có/không đặc tính, giới hạn dữ liệu, GPT tắt, không train.
- Duyệt có điều kiện: B0a–B0c, B1–B11 sau khi đóng P0 và khóa README.
- Chưa duyệt: chạy X141 ngay theo nguyên trạng v0.2; nâng bậc đặc tính dựa trên kết quả pilot; dùng X141 làm Gold hoặc nghiệm thu good-enough.
- Trạng thái hiện tại: README v0.2 vẫn là DRAFT, chờ Andy duyệt theo QĐ109. Tôi không coi việc tư vấn này là quyết định chính thức thay Andy.
Điểm quan trọng nhất: EXP-141 phải chứng minh rằng toàn chuỗi đang chạy đúng Technical Specification đã khóa, rồi mới đo xem chuỗi đó giúp con người bao nhiêu. Không được để chính luật đang thử nghiệm trở thành thước chấm cho kết quả của nó.