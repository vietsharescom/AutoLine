Kết luận duyệt ALN-RPT-046 v1.0
Duyệt hướng và cấu trúc
Duyệt có điều kiện khi triển khai

Tôi đã đọc báo cáo ALN-RPT-046 v1.0, gồm bảng V1–V19, lịch 4 tuần, các quyết định D1–D11/E1–E9 và phần phân tích tối ưu. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Tôi đồng ý với hướng triển khai tổng thể: chuẩn hóa taxonomy và quy chuẩn vẽ trước; xây từ điển đặc tính; kiểm chứng vùng dày và nhãn Hydro; sau đó mới thử tra cứu đặc tính sau RF; lấy công người / ảnh làm thước quyết định. Cũng đồng ý chưa vội huấn luyện lại RF-DETR trong các thử nghiệm đầu.

Tuy nhiên, tôi chưa duyệt chạy nguyên trạng toàn bộ V1–V19. Bản v1.0 có một số tiêu chí kỹ thuật đang được viết như thể đã đủ căn cứ, trong khi thực tế mới là giả thuyết thiết kế. Có một số chỗ cần sửa để tránh tạo ra quy chuẩn sai, đánh giá rò rỉ dữ liệu hoặc kết luận hiệu quả không đáng tin.

Tôi phân loại quyết định như sau:
Phần	Quyết định
V1–V3: taxonomy, REF-018 V3, kiểm kê dữ liệu	Duyệt làm
V4: quy chuẩn vẽ và đồng thuận	Duyệt thiết kế, cần sửa tiêu chí trước khi chạy
V5–V6: kho mẫu và ngưỡng nhìn thấy	Duyệt có điều kiện, cần định nghĩa chọn mẫu và chia tập
V7–V8: từ điển đặc tính, hồ sơ scratch	Duyệt có điều kiện, cần bổ sung kiểm chứng phép đo
V9: deposit / abrasion / gouge / crush / chấm đen	Duyệt khảo sát, chưa duyệt tự động phân lớp
V10: audit Hydro	Duyệt có điều kiện về cách lấy mẫu và phân vai nhãn
V11: RF vùng dày và nối mảnh	Duyệt thí nghiệm, chưa duyệt thay cấu hình vận hành
V12: VLM	Duyệt benchmark, không duyệt dùng tự động
V13: đo công người	Duyệt, cần nâng chất lượng phép đo
V14: thử nghiệm tra cứu sau RF	Chưa duyệt README cho đến khi sửa thiết kế so sánh
V15–V16: khách/cáp mới, thêm Hydro vào detector	Duyệt nghiên cứu sau, không nằm trong đường găng 4 tuần
V17–V19: train lại, lớp khác, nghiệm thu E3	Duyệt định hướng; điều kiện nghiệm thu phải sửa rõ

ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx

1. Những điểm đúng cần giữ nguyên
Tôi không đề nghị viết lại kế hoạch từ đầu. Phần lớn kiến trúc và trình tự của v1.0 là hợp lý.

1.1. Tách ba quy chuẩn
- Canonical taxonomy: định nghĩa lỗi và quan hệ lớp.
- Annotation specification: người vẽ và xác nhận thế nào.
- Machine specification: máy tìm vùng, đo, nối, gợi lớp và từ chối thế nào.
Đây là quyết định quan trọng. Không trộn định nghĩa lỗi với cách vẽ box hoặc với thuật toán hậu xử lý.

1.2. Tách defect_instance, tight_box, review_roi

Duyệt. Cần giữ tách biệt cả trong schema, giao diện và metric. Một vùng xem có thể chứa nhiều instance; một instance có thể có nhiều mảnh; box không phải lúc nào cũng là mask.

1.3. Hydro không phải chuẩn hình học tuyệt đối

Duyệt. Box và lớp Hydro có giá trị cho detector và nhãn ngữ nghĩa, nhưng không dùng làm đáp án hình học tuyệt đối. Mask Hydro cần audit trước khi dùng đo đặc tính.

1.4. Đo chung không có nghĩa là ngưỡng chung

Duyệt. EXP-095 đã cho thấy không được mặc định chuyển ngưỡng giữa Hydro và LineVue. Mỗi đặc tính phải có trạng thái chuyển nguồn rõ ràng.

1.5. Đặc tính chỉ hỗ trợ RF sau khi được kiểm chứng

Duyệt. Không dùng một bảng đặc tính chưa kiểm chứng để sửa nhãn train, rồi dùng chính mô hình đã học từ bảng đó để xác nhận bảng.

1.6. V14 phải lấy công người làm tiêu chí chính

Duyệt. P/R, IoU, số box và chất lượng phân lớp là các chỉ số chẩn đoán; chúng không thay thế số thao tác và thời gian người thực sự phải bỏ ra.

2. Các sửa đổi bắt buộc trước khi chạy
2.1. V4 — Quy chuẩn vẽ: không biến giả thuyết thành luật cứng
Đây là hạng mục quan trọng nhất vì mọi phép đo sau đều phụ thuộc vào chất lượng quy chuẩn.

Trong V4 hiện có các con số: chiều dài tối thiểu 1 sợi, lề tight box bằng 0, review ROI lề 1–2 sợi, tương phản 0,30 hỗ trợ vết tối, agreement số vết ≥85%, kappa lớp ≥0,70, weighted kappa mức độ ≥0,60 và median IoU box ≥0,70. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Tôi duyệt các số này làm mốc đánh giá thử, nhưng cần sửa ba điểm:

A. Không lấy chiều dài ≥1 sợi làm điều kiện loại vết.

Vết nhỏ hơn 1 bề rộng sợi vẫn có thể là lỗi thật. Quy chuẩn phải có ba kết quả:
- CONFIRMED_DEFECT: người xác nhận là lỗi.
- UNCERTAIN_CANDIDATE: có dấu hiệu nhưng chưa đủ căn cứ.
- NON_DEFECT: xác nhận là nền hoặc hiện tượng không phải lỗi.
Chiều dài, bề rộng, tương phản là thuộc tính đo được, không nên tự động phủ quyết kết luận ngữ nghĩa. QĐ 217 ≥0,30 chỉ được áp dụng như bằng chứng hỗ trợ cho nhóm vết tối; không áp cho vết sáng, abrasion hoặc mọi lớp khác.

B. Định nghĩa hình học đủ chính xác để hai người và code áp dụng giống nhau.

V4 phải quy định rõ:
- Tọa độ box là (x_min, y_min, x_max, y_max) hay (x, y, w, h).
- Tọa độ pixel là số nguyên hay số thực; quy tắc làm tròn.
- Quy ước biên phải/dưới là inclusive hay exclusive.
- Box được clip vào ảnh hay giữ tọa độ ngoài ảnh.
- Mask có cùng kích thước ảnh gốc hay kích thước crop.
- Cách biểu diễn instance bị che, đứt đoạn và mảnh rời.
- tight_box ôm vùng nào: vùng pixel được người xác nhận là lỗi, hay vùng bao quanh toàn bộ dấu hiệu liên quan.
- review_roi không được dùng thay tight_box trong đo diện tích/độ rộng.
Nếu không định nghĩa các điều này, median IoU giữa người có thể thấp vì quy ước tọa độ, chứ không phải vì hai người nhận diện khác nhau.

C. Tách độ đồng thuận nhận diện và độ đồng thuận hình học.

Không gộp tất cả vào một con số IoU. V4 cần báo riêng:
1. Agreement lỗi / không lỗi / không chắc.
2. Agreement số instance trong mỗi ROI.
3. Agreement lớp và mức độ.
4. IoU box sau khi ghép cặp instance.
5. Sai khác diện tích và biên mask nếu có.
Khi hai người vẽ nhiều box, phải ghép cặp instance bằng matching một-một; không được lấy IoU trung bình theo thứ tự box hoặc ghép tham lam tùy thứ tự dự đoán. Báo thêm số box không ghép được ở mỗi phía.

Cỡ mẫu V4: 30 ROI chỉ là vòng pilot để tìm lỗi quy chuẩn. Không thể tuyên bố quy chuẩn đạt độ tin cậy cho mọi lớp chỉ từ 30 ROI. Trong 30 ROI này, ≥10 vùng dày đặc là hợp lý để phát hiện lỗi thiết kế, nhưng cần có cả vùng thưa, vết dài, vết mảnh, bóng/loá và trường hợp không chắc.

100 ROI vòng xác nhận nên lấy từ video khác với nhóm đã dùng để sửa quy chuẩn, nếu dữ liệu cho phép. Nếu không đủ video, phải ghi là xác nhận nội bộ trên miền dữ liệu hiện có, không gọi là kiểm chứng độc lập.

Người chấm thứ hai: nếu Kinectrics tham gia, họ phải thật sự vẽ độc lập. Nếu chỉ có Andy vẽ hai lần cách nhau 48 giờ, kết quả chỉ đo được intra-rater repeatability (độ lặp lại của cùng một người), không phải inter-rater agreement (đồng thuận giữa hai người). Không được báo hai lần của Andy như đồng thuận hai người.
Sửa V4 trước khi duyệt README
2.2. V5–V6 — Chọn mẫu và ngưỡng nhìn thấy
V5 đề xuất 30–50 mẫu dương mỗi lớp/cáp và 50–100 nền khó mỗi cáp. V6 đề xuất ≥100 vùng để tìm ngưỡng nhìn thấy. Đây là mục tiêu lấy mẫu ban đầu, nhưng chưa đủ chặt để trở thành quota bắt buộc cho mọi lớp/cáp. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Tôi yêu cầu:
- Không buộc phải có 30–50 mẫu dương ở mọi tổ hợp lớp × cáp nếu dữ liệu thực tế không có đủ.
- Báo rõ số mẫu, số video và số cáp thực có ở từng nhóm.
- Không lấy toàn bộ 10.249 box RF làm kho dương. Box RF là ứng viên; phải xác nhận ngữ nghĩa trước khi đưa vào kho dương.
- Lấy mẫu nền khó có chủ đích: bóng, loá, mép cáp, khe sợi, bụi, mốc, phụ kiện và vân bình thường.
- Lưu xác suất/chính sách chọn mẫu hoặc ít nhất sampling_stratum, để biết tập có bị lệch về vùng RF tự tin cao hay không.
V6 cần tách thành ba phần dữ liệu:
Phần	Dùng làm gì	Có được điều chỉnh ngưỡng?
Calibration	Chọn ngưỡng theo lớp/cáp	Có
Validation	Kiểm tra lựa chọn, so phương án	Không điều chỉnh lặp vô hạn
Test mới theo video	Đánh giá cuối trên video giữ riêng	Không

Nếu dùng cùng 100 vùng để vừa chọn ngưỡng vừa báo P/R cuối thì kết quả sẽ lạc quan. Đường ROC/AUC chỉ cho biết khả năng phân biệt; ngưỡng cuối phải dựa trên chi phí bỏ sót, báo nhầm và thao tác người.
2.3. V7 — Từ điển đặc tính: phải chứng minh phép đo ổn định
V7 liệt kê góc, độ thuôn, bề rộng theo sợi, diện tích, tương phản có dấu, nhám, cạnh, coherence, Gabor, phân nhánh, liên tục, khoảng cách tới lỗi gần nhất, độ sắc mép, depth_visual_proxy, box–mask overlap và các đặc tính khác. Đây là danh sách hợp lý để khảo sát, nhưng không nên triển khai mọi đặc tính thành luật quyết định ngay. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Tôi yêu cầu chia thành ba nhóm:
- Nhóm lõi: góc, chiều dài/rộng theo sợi, diện tích, tương phản có dấu, liên tục/số mảnh.
- Nhóm texture: Laplacian/nhám, cạnh, coherence, Gabor response.
- Nhóm phụ thuộc ngữ cảnh/hình học: khoảng cách tới lỗi khác, mép cáp, box–mask overlap, phân nhánh.
Mỗi đặc tính phải có một đặc tả máy đọc được, tối thiểu:
feature_id
definition
unit
input_representation
measurement_region
preprocessing_version
formula_version
validity_conditions
invalid_reason
source_domain
sample_count
video_count
cable_count
measurement_code_version


Bổ sung ba điều kỹ thuật:
1. Không so sánh các giá trị nếu vùng đo khác nhau mà không gắn cờ. Mask người, mask SAM, vùng pixel lệch nền và box không phải cùng một phép đo.
2. Không dùng giá trị đo khi nền không đáng tin. Phải có background_unreliable và lý do, ví dụ cửa sổ nền bị che, cắt qua mép cáp hoặc có lỗi lân cận.
3. Gabor response là đặc tính đo, chưa phải bằng chứng phân lớp. Cần lưu bank, scale, wavelength, orientation, gamma, phase, chuẩn hóa và version. Gabor/Structure Tensor để tách vết vẫn là thí nghiệm riêng EXP-101, không nhập kết quả đó vào V14 trước khi kiểm chứng.
Phép đo lặp lại cần kiểm tra không chỉ chạy lại cùng một file cho ra cùng số. Cần kiểm tra độ nhạy khi thay đổi crop, mask, vị trí cửa sổ nền và ước lượng trục sợi. Nếu chỉ test deterministic cùng đầu vào, ta mới kiểm tra tính xác định của code, chưa kiểm tra độ ổn định đo.
2.4. V8 — Chung hay riêng: không dùng ba loại cáp để tuyên bố tổng quát
V8 đề xuất AUC trong nguồn, bỏ-1-cáp, chiều đặc tính, khoảng tin cậy và ngưỡng tham khảo ≥0,80 / ≥0,75, không đảo chiều. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Tôi duyệt các ngưỡng đó như bộ lọc sàng lọc nội bộ, không phải chuẩn khoa học hay tiêu chí tự động công nhận COMMON.

Bổ sung:
- AUC phải tính trên cả mẫu lỗi và mẫu nền; báo n dương, n âm, số video và khoảng tin cậy.
- Bootstrap theo video, không coi từng frame là mẫu độc lập.
- Báo kết quả riêng từng cáp; không chỉ báo AUC trung bình gộp.
- COMMON chỉ áp dụng khi cả định nghĩa, phép đo và chiều diễn giải ổn định; ngưỡng quyết định vẫn có thể khác.
- Nếu chỉ có 3 cáp, leave-one-cable-out có 3 lượt. Đây là kiểm tra độ nhạy hữu ích, không chứng minh khả năng tổng quát hóa sang loại cáp mới.
- Nếu vùng đo Hydro và LineVue khác nhau, trước hết phải kiểm tra tương đương vùng đo. Không thể gọi là “cùng đặc tính” chỉ vì tên biến và công thức trùng nhau.
Tôi không duyệt việc tự động chuyển ngưỡng chỉ vì AUC cao. Kết quả EXP-095 đã cảnh báo rõ về chuyện đó.
2.5. V9 — Phân biệt lớp: không ép nhãn khi chuyên gia chưa thống nhất
V9 đề xuất 120–180 vùng cho deposit, abrasion, gouge, crush và chấm đen, có hai người, 5 nhóm đặc tính, confusion matrix và leave-one-video-out. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Duyệt làm khảo sát, với sửa đổi:
- 120–180 là tổng mẫu khảo sát, không đảm bảo đủ để chứng nhận từng lớp.
- Mỗi mẫu có lớp cha, lớp con và UNCERTAIN; không ép chọn một trong các lớp con.
- Không dùng lớp crush nếu ảnh RGB chỉ thể hiện bề mặt và không đủ bằng chứng biến dạng. Có thể giữ SURFACE_DAMAGE + thuộc tính deformation_visible.
- Gouge/nick là các nhãn ứng viên cần được định nghĩa bằng thẻ ảnh và người phân xử; không lấy định nghĩa của chi tiết kim loại khác làm tiêu chuẩn cáp.
- Chấm đen phải tách nguyên nhân quan sát được: deposit thật, bụi, mốc, chấm tối khe sợi, bóng. Không suy diễn từ màu đen thành deposit.
- Macro-F1 phải đi cùng confusion matrix, số mẫu mỗi lớp, tỷ lệ UNCERTAIN và kết quả theo video.
Nếu lớp con không ổn định qua người chấm hoặc leave-one-video-out, giữ nhãn lớp cha trong quyết định vận hành. Dữ liệu vẫn có thể lưu các lớp con ứng viên.
2.6. V10 — Hydro: sửa cách diễn đạt “vẽ lại bằng pixel”
V10 đề xuất audit 142 mask scratch, rồi vẽ lại 150–200 mẫu phân tầng 7 lớp × 3 cáp. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Có một lỗi thiết kế trong câu “vẽ lại hình học Hydro bằng luật pixel”: không được để thuật toán pixel tự tạo ra chuẩn rồi dùng chính chuẩn đó để kiểm thuật toán.

Quy trình đúng:
1. Người xác nhận độc lập vùng lỗi và lớp trên ảnh gốc.
2. Người vẽ mask/box theo Annotation Specification đã duyệt.
3. Thuật toán pixel/SAM tạo kết quả đề xuất trên cùng ảnh.
4. Người đánh giá độc lập sửa hoặc chấp nhận đề xuất.
5. So sánh kết quả thuật toán với hình học do người duyệt, không so với hình học do chính thuật toán tạo.
150–200 mẫu không thể mặc nhiên phủ đủ 7 lớp × 3 cáp. Phải lập bảng kiểm kê số lượng thực tế từng tổ hợp trước khi lấy mẫu. Tổ hợp nào không có dữ liệu thì ghi NOT_AVAILABLE, không lấy mẫu bù bằng tổ hợp khác rồi báo như đã phủ đủ.

Đặc biệt, 142 mask scratch phải được audit riêng về nguồn tạo, độ phân giải, ranh giới và tính nhất quán. Không dùng cả 142 mask vừa để tối ưu thuật toán vừa để báo kết quả kiểm cuối.

2.7. V11 — RF vùng dày: phải đo đúng ba dạng lỗi, không chỉ IoU
V11 là một thí nghiệm cần thiết. Tôi duyệt hướng giữ nguyên model và thay từng yếu tố, thử tile 512 → 384 → 256, sau đó mới tăng độ phân giải, query hoặc thử RF + pixel segmentation. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Nhưng cần bổ sung:

A. Định nghĩa mật độ bằng nhãn người xác nhận, không bằng số box RF.

Các nhóm 1–2, 3–5, ≥6 vết phải được xác định từ số instance được người xác nhận trong Review ROI. Nếu dùng số box RF để phân tầng thì tập kiểm sẽ phụ thuộc vào chính hệ thống đang được đánh giá.

B. Tách ba lỗi RF.
Nhóm lỗi	Cách đo
Không tìm thấy	Instance người xác nhận không có proposal tương ứng
Định vị kém	Có proposal nhưng IoU/độ phủ vùng không đạt
Sai cấu trúc instance	Nhiều vết nhập thành một hoặc một vết bị chia nhiều box

Ngoài recall @IoU 0,3 / 0,5, cần báo số instance, số proposal, tỷ lệ trùng, merge error và fragmentation error.

C. Kiểm soát tile.

Khi đổi 512 → 384 → 256, phải ghi lại:
- Kích thước tile và overlap thực tế.
- Kích thước ảnh trước/sau resize.
- Tỷ lệ pixel trên mỗi bề rộng sợi.
- Vết nằm trên biên tile được ghép lại ra sao.
- Một instance xuất hiện trong nhiều tile được hợp nhất thế nào.
Nếu tile nhỏ làm vết rõ hơn nhưng khiến vết dài bị chia ở biên tile, phải báo cả hai tác động.

D. Tăng query không phải một thay đổi hậu xử lý đơn giản.

num_queries thay đổi cấu hình mô hình; tăng query phải xác nhận implementation, checkpoint, huấn luyện/fine-tune, num_select, VRAM và thời gian. Không được chỉ tăng số box trả ra rồi kết luận mô hình đã tìm được thêm vật thể.

E. M3 phải có định nghĩa có thể chạy lại.

Cần đặc tả cách tính:
- Hướng trục vết ở hai đoạn.
- Khe đo theo trục vết.
- Skeleton/ridge được tạo từ ảnh hoặc mask nào.
- Đường nối kiểm tra ở đâu.
- Tương phản đường nối so với nền tính ra sao.
- Điều kiện nào cho phép nối, điều kiện nào buộc REVIEW.
Không chốt 15° / 30° hoặc 0,25 / 0,5 / 0,75 sợi thành luật sản xuất trước khi có kết quả.

Cỡ mẫu: mục tiêu 200–300 ROI và ≥8 video là hợp lý cho pilot nếu dữ liệu độc lập thực sự có đủ. Nhưng trước tiên V3 phải đếm chính xác số video chưa dùng train. Nếu không đủ 8 video, dùng toàn bộ video còn lại và ghi kết quả là pilot. Không thay thế video độc lập bằng nhiều frame liền kề.
2.8. V12 — VLM: tách prompt development khỏi test
V12 đề xuất Qwen2.5-VL-3B lượng tử trên RTX 2060 6 GB, 100–150 crop, hai lượt hỏi và so sánh đặc tính / VLM / kết hợp. Tôi duyệt benchmark này. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Sửa điều kiện:
- Chia video thành tập phát triển prompt và tập đánh giá cuối. Không được xem kết quả tập đánh giá rồi sửa prompt và vẫn báo tập đó là test.
- Lưu model ID, quantization, runtime, prompt version, ảnh đầu vào, thứ tự ảnh mẫu và output nguyên bản.
- Chạy kiểm tra VRAM, tốc độ, lỗi OOM và độ ổn định theo batch trước khi lấy mẫu lớn.
- So sánh CV, VLM và CV+VLM trên cùng crop, cùng người xác nhận, thứ tự trình bày được cân bằng để giảm thiên lệch.
- VLM không được quyền tạo GT, sửa mask hoặc tự loại box.
- Đánh giá theo từng hiện tượng, đặc biệt bóng/loá/chấm đen; không chỉ báo accuracy gộp.
Nếu 100–150 crop không đủ cho một nhãn, phải ghi nhãn đó là chưa đủ mẫu, không suy ra rằng VLM không có ích hoặc đã đủ tốt.
2.9. V13 — Log công người: 10 ảnh chưa đủ xác nhận sai số 6%
V13 đang dùng FID-009 và mốc log lệch khoảng 6%. Đây mới là kiểm tra ban đầu trên 10 ảnh, chưa đủ chứng minh phép đo thời gian ổn định. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Cần ghi riêng:
- Thời gian mở ảnh và chờ máy.
- Thời gian người thực sự xem và thao tác.
- Thời gian tải/chạy model.
- Thời gian gián đoạn không liên quan đến gán nhãn.
- Số thao tác giữ, sửa, xóa, vẽ, nối, tách, đổi lớp và báo không chắc.
Báo cả giây người chủ động / ảnh và thời gian hoàn tất / ảnh. Không trộn thời gian GPU chạy tự động với thời gian lao động người.

Tối thiểu thử log trên 30 ảnh và đối chiếu thủ công một phần log. Mốc ±6% có thể giữ làm mục tiêu kỹ thuật ban đầu, nhưng phải tính sai số thực tế từ phép kiểm đó.
2.10. V14 — Thí nghiệm chốt: thiết kế A/B hiện chưa đủ chặt
Đây là điểm tôi chưa duyệt chạy README V14.

Hiện V14 so Hạng 1 với Hạng 1 + tra cứu đặc tính, đồng thời có nhánh DINOv2, sửa box/mask và xếp thứ tự review. Nếu tất cả được bật cùng lúc, kết quả tốt/xấu sẽ không cho biết thành phần nào tạo ra thay đổi. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Tôi yêu cầu thiết kế theo hai tầng:

Tầng 1 — kiểm tra hiệu quả của lookup cơ bản
- A: Hạng 1 hiện tại, không thêm lookup.
- B: Hạng 1 + lookup đặc tính, chưa thêm DINOv2, sửa hình học hay thay thứ tự review.
- Cả hai chạy trên cùng một lô ảnh mới, cùng quy chuẩn, cùng người gán nhãn.
- Chia thứ tự A/B cân bằng hoặc dùng thiết kế crossover để giảm hiệu ứng người học và mệt mỏi.
- Người chấm không được nhìn nhãn kết quả cũ trong khi đánh giá lô mới.
Tầng 2 — ablation các nhánh

Chỉ sau khi biết B có lợi hay không, mới thử lần lượt:
- DINOv2-kNN.
- Sửa hình box/mask.
- Ưu tiên thứ tự xem.
- Kết hợp các nhánh đã có bằng chứng riêng.
Thước chính: thời gian người chủ động / ảnh, kèm số thao tác / ảnh. Phải báo median, phân vị 25/75 và phân bố theo ảnh/video; không chỉ báo trung bình.

Thước chất lượng: người xác nhận độc lập trên lô đó, số lỗi thật bị loại nhầm, tỷ lệ báo người đúng và số lỗi bị bỏ sót. Không lấy box cũ vẽ tay làm chuẩn hình học.

Mốc giảm ≥15% công người / ảnh trong V14 chỉ nên là mục tiêu quyết định sơ bộ, không phải ngưỡng thống kê đã được chứng minh. Cần xác định trước mức giảm tối thiểu có ý nghĩa thực tế, khoảng tin cậy và guardrail recall. Nếu số ảnh ít, báo kết quả là pilot và không tuyên bố đã chứng minh hiệu quả.
Chưa duyệt README V14
2.11. V15–V19 — Giữ đúng vai trò nghiên cứu và nghiệm thu
- V15: K=1/3/5/10 là thí nghiệm cold-start; không được gọi hồ sơ là VALIDATED chỉ vì đạt một kết quả trên vài mẫu. Kết quả ban đầu chỉ nên PROVISIONAL, chỉ gợi ý và có quyền từ chối.
- V16: các tỷ lệ Hydro 20%/40% là các nhánh thử, không phải cấu hình mặc định. Phải giữ tập kiểm LineVue cố định, chia theo video, so nhiều seed và ghi rõ tác động theo cáp/lớp. Không để dữ liệu kiểm LineVue lọt vào train hay chọn checkpoint.
- V17: ngưỡng 80–300 vết/lớp là mốc lập kế hoạch, không phải luật đủ dữ liệu. Số video, độ đa dạng hình thái và chất lượng nhãn quan trọng không kém số vết.
- V18: lặp lại cho lớp khác chỉ sau khi khung đo và quy chuẩn lớp đó đã có. Không sao chép ngưỡng scratch sang deposit/crush.
- V19: E3 phải giữ nguyên vai trò tập nghiệm thu cuối. Không dùng E3 để chọn ngưỡng, chọn mô hình, sửa prompt hoặc điều chỉnh quy chuẩn. Khóa phiên bản code, model, config, taxonomy và quy chuẩn trước khi mở E3. Chỉ chạy đánh giá một lần theo kế hoạch nghiệm thu đã duyệt.
Điểm cuối này đặc biệt quan trọng: E3 có box vẽ bằng mắt nên không phải chuẩn hình học tuyệt đối, nhưng vẫn có giá trị như một tập nghiệm thu cố định theo đúng giới hạn đã nêu. Bảo vệ E3 khỏi việc tinh chỉnh lặp lại là điều kiện để giữ giá trị của nó.

3. Trình tự triển khai được duyệt sau khi sửa
Tôi đề nghị giữ mã V1–V19 để không làm mất truy vết, nhưng chỉnh lại thứ tự và các cổng nghiệm thu như sau.
Giai đoạn 1 — Nền tảng và kiểm kê
Duyệt làm ngay
V1 — Taxonomy + mapping

Đầu ra: CANONICAL_CLASSES, SOURCE_CLASS_MAPPING, mapping version và test nhãn mồ côi.

V2 — REF-018 V3

Đầu ra: sổ đặc tính có version, vùng đo, cỡ mẫu, video, cáp, trạng thái kiểm chứng và quyền sử dụng.

V3 — Kiểm kê dữ liệu

Đầu ra: số video thực sự độc lập, danh sách video train/validation/test, số lượng mẫu theo lớp × cáp, kiểm tra tile/proposal RF và dữ liệu Hydro.

Cổng G1: schema và mapping có test; không mất nhãn gốc; danh sách phân chia dữ liệu được đóng băng.

Giai đoạn 2 — Quy chuẩn người
Phải sửa V4 trước README
V4 — Annotation Specification v0.1 → v0.2
- Thẻ ảnh mẫu, cả mẫu dương, âm, không chắc và vùng dày.
- Định nghĩa tọa độ, box, mask, instance, ROI, tách/liền.
- 30 vùng pilot; hai người vẽ độc lập nếu có thể.
- 100 vùng xác nhận sau khi sửa quy chuẩn.
V5 — Kho mẫu xác nhận
- Chọn phân tầng theo lớp, cáp, video, điểm RF.
- Phân biệt mẫu dương, nền khó, nền lành, không chắc.
- Lưu nguồn và lý do chọn mẫu.
V6 — Ngưỡng nhìn thấy
- Calibration riêng với validation/test.
- Tách vết tối, vết sáng, abrasion.
- Chọn ngưỡng theo chi phí người và guardrail bỏ sót.
Cổng G2: quy chuẩn có thể áp dụng lặp lại; các bất đồng lớn đã có quy tắc xử lý; tập test không tham gia sửa quy chuẩn.

Giai đoạn 3 — Đặc tính và dữ liệu tham chiếu
Duyệt có điều kiện
V7 — Feature Dictionary scratch
- Chốt phép đo, đơn vị, vùng đo, preprocessing và version.
- Kiểm tra độ lặp lại và độ nhạy với mask/nền/crop.
- Gabor là một đặc tính trong bank đã version hóa; chưa tự động quyết lớp.
V8 — Hồ sơ scratch LineVue và Hydro
- Kiểm chứng theo video và theo cáp.
- Báo AUC, CI, số dương/âm, chiều và chuyển nguồn.
- Không tự động công nhận ngưỡng chung.
V10 — Audit Hydro có thể chạy song song sau khi V4 có bản đủ dùng; không đợi toàn bộ V8.

Cổng G3: phép đo có thể tái lập; nguồn và vùng đo được truy vết; hồ sơ có trạng thái rõ; chưa đủ chứng cứ thì chỉ gợi ý.

Giai đoạn 4 — Máy và phân lớp
V9 — Khảo sát lớp khác

Giữ UNCERTAIN, lớp cha và thuộc tính; chưa tự động quyết định lớp con.

V11 — RF vùng dày và nối mảnh

Đóng băng baseline, đo riêng lỗi không tìm thấy, định vị kém, nhập/chia instance; chỉ thay từng yếu tố.

V12 — Benchmark VLM

Tập phát triển prompt riêng với tập đánh giá video mới; chỉ gợi ý.

V13 — Đo công người

Xác nhận log trước khi dùng làm thước V14.

Cổng G4: mỗi nhánh có báo cáo riêng, không thay đổi baseline vận hành khi chưa có kết quả.

Giai đoạn 5 — Thử nghiệm giá trị thực tế
V14 cần README mới
V14 — A/B Hạng 1 và Hạng 1 + lookup cơ bản

Chạy trên cùng lô mới, cùng người và quy chuẩn; đo thời gian người, thao tác, lỗi bị loại nhầm và tỷ lệ báo người đúng.

V15–V16: chỉ chạy nghiên cứu bổ sung nếu nguồn lực còn và không làm ảnh hưởng tập kiểm.

V17–V18: chỉ mở khi có quyết định riêng.

V19: nghiệm thu E3 một lần, sau khi khóa toàn bộ cấu hình.

Cổng G5: chỉ giữ lookup trong pipeline nếu giảm công người và không vi phạm giới hạn chất lượng.

4. Sửa lịch và dự toán
Lịch 4 tuần trong báo cáo có thể giữ làm mục tiêu lập kế hoạch, nhưng không nên cam kết rằng V1–V16 chắc chắn hoàn tất trong 4 tuần. V9, V10, V11, V12 có thể phát sinh thiếu mẫu, bất đồng người chấm, lỗi VRAM hoặc cần thêm lượt đo. ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066_v1.0.docx


Tôi đề nghị chỉnh cách báo tiến độ:
Mốc	Điều kiện hoàn thành
Tuần 1	V1–V3 xong; V4 có v0.1 và 30 vùng pilot
Tuần 2	V4 sửa thành v0.2; V5/V6 bắt đầu; V7 có bản từ điển và test
Tuần 3	Có kết quả ban đầu V8/V9/V10/V11/V12/V13; báo rõ phần thiếu mẫu
Tuần 4	Chỉ chạy V14 nếu G1–G4 đạt điều kiện; nếu chưa thì lùi, không bỏ qua cổng

Dự toán 6–10 giờ Andy và 4–6 giờ người thứ hai nên giữ là ước lượng sơ bộ. Đặc biệt, 100 vùng xác nhận, audit Hydro và V14 có thể cần thêm giờ người nếu phát sinh nhiều bất đồng. Không được giảm chất lượng kiểm chứng chỉ để khớp lịch.
5. Điều kiện kỹ thuật chung bắt buộc cho mọi EXP
Tôi đề nghị bổ sung một mẫu README chung, áp dụng từ EXP-110 trở đi.
Trường	Yêu cầu
Mục tiêu	Một câu hỏi chính, không gộp nhiều giả thuyết
Baseline	Mã model, checkpoint, config, code commit, dữ liệu và seed
Dataset manifest	ID ảnh/video, nguồn, cáp, lớp, split, SHA/hash nếu có
Annotation	Version taxonomy, annotation spec, nguồn GT, người xác nhận
Measurement	Version phép đo, vùng đo, đơn vị, preprocessing
Leakage control	Chia theo video; nêu rõ video trùng/không độc lập
Metrics	Công thức, đơn vị, mức IoU, matching và cách tính
Uncertainty	Số mẫu, số video, khoảng tin cậy, mẫu thiếu
Human effort	Giây người / ảnh, thao tác / ảnh, cách ghi log
Decision	PASS / FAIL / INCONCLUSIVE; điều kiện tiếp tục hoặc dừng

Một số quy tắc triển khai:
1. Mỗi thử nghiệm chỉ đổi một nhóm yếu tố chính, trừ khi đó là thí nghiệm ablation được thiết kế rõ.
2. Giữ nguyên kết quả cũ; không ghi đè báo cáo hoặc số đo đã công bố.
3. Không dùng ảnh cùng video ở train và test rồi gọi là kiểm chứng độc lập.
4. Không nâng trạng thái đặc tính lên VALIDATED nếu thiếu số mẫu, vùng đo, version phép đo hoặc số video.
5. Không dùng kết quả trên box vẽ tay cũ làm bằng chứng tuyệt đối cho hình học.
6. Không dùng E3 để lựa chọn, tinh chỉnh hoặc sửa bất cứ thành phần nào trước nghiệm thu.
7. Không thay pipeline đang vận hành chỉ vì một thí nghiệm có P/R tốt hơn; phải xem công người và lỗi bỏ sót.

6. Quyết định duyệt đề xuất
Tôi đề nghị ghi quyết định như sau:
QUYẾT ĐỊNH DUYỆT KẾ HOẠCH ALN-RPT-046 v1.0
Phạm vi: Kế hoạch triển khai sau tư vấn CONS-066 và CONS-067.

Kết luận: Duyệt hướng kiến trúc, cấu trúc 5 giai đoạn và danh mục công việc V1–V19 của ALN-RPT-046 v1.0, kèm các điều chỉnh kỹ thuật bắt buộc trong biên bản duyệt.
1. Phần được duyệt
- V1–V3: taxonomy, REF-018 V3 và kiểm kê dữ liệu.
- V4–V8: quy chuẩn vẽ, kho mẫu, ngưỡng nhìn thấy và từ điển đặc tính scratch, sau khi sửa các yêu cầu kỹ thuật.
- V9–V13: khảo sát lớp khác, audit Hydro, RF vùng dày, VLM và đo công người, theo phạm vi thí nghiệm đã nêu.
- V15–V19: giữ trong backlog nghiên cứu và nghiệm thu; không mặc định phải hoàn thành trong vòng 4 tuần.
2. Điều kiện trước khi chạy
1. V4 phải định nghĩa đầy đủ tọa độ, biên box, mask, instance, tight_box và review_roi; phân biệt độ lặp lại một người với đồng thuận hai người.
2. V5–V6 phải tách calibration, validation và test; không dùng cùng mẫu vừa chọn ngưỡng vừa báo kết quả cuối.
3. V7–V8 phải ghi rõ vùng đo, preprocessing, version phép đo, số mẫu, số video, số cáp và độ không chắc.
4. V10 không được dùng kết quả thuật toán pixel làm ground truth để tự kiểm chính thuật toán.
5. V11 phải phân tầng mật độ theo instance người xác nhận và báo riêng lỗi không tìm thấy, định vị kém, nhập vết và chia mảnh.
6. V12 phải tách tập phát triển prompt khỏi tập đánh giá cuối.
7. V13 phải xác minh chất lượng log thời gian trước khi dùng làm thước V14.
8. V14 phải có thiết kế A/B trên cùng lô ảnh mới, cùng quy chuẩn, cùng người chấm; tách lookup cơ bản khỏi các nhánh DINOv2, sửa hình học và xếp thứ tự review.
9. E3 chỉ dùng nghiệm thu cuối một lần sau khi khóa code, model, config, taxonomy và annotation specification.
3. Nguyên tắc nghiệm thu
- Thước chính: công người thực tế trên mỗi ảnh.
- Thước chất lượng: lỗi thật bị bỏ sót, lỗi thật bị loại nhầm, tỷ lệ báo người đúng và chất lượng theo video/cáp/lớp.
- P/R và IoU là chỉ số chẩn đoán, không thay thế thước công người.
- Mọi ngưỡng đề xuất trong kế hoạch được xem là giả thuyết cho tới khi có kết quả thí nghiệm.
- Mỗi EXP vẫn phải có README và được duyệt trước khi chạy theo QĐ 109.
- Kết quả thiếu mẫu hoặc thiếu video độc lập phải ghi INCONCLUSIVE/PILOT, không nâng trạng thái thành VALIDATED.
Phạm vi duyệt này không đồng nghĩa với phê duyệt chạy ngay tất cả V1–V19, không phê duyệt thay đổi pipeline sản xuất và không phê duyệt huấn luyện lại RF-DETR. Các việc đó cần kết quả và quyết định riêng.

Owner: Andy Phan
Tài liệu gốc: ALN-RPT-046 v1.0
Trạng thái: Duyệt có điều kiện — chờ cập nhật bản triển khai theo biên bản duyệt.




Kết luận cuối: Tôi duyệt ALN-RPT-046 về hướng đi và khung công việc. Ba điểm cần làm đúng nhất trước khi mở rộng là V4 phải tạo ra chuẩn người có thể lặp lại; V7–V8 phải chứng minh phép đo đáng tin; V14 phải là một A/B công bằng trên dữ liệu mới. Nếu ba điểm này được thực hiện nghiêm, kế hoạch mới có cơ sở để trả lời câu hỏi cốt lõi: máy có thực sự giảm công gán nhãn trên ảnh/video mới hay không.