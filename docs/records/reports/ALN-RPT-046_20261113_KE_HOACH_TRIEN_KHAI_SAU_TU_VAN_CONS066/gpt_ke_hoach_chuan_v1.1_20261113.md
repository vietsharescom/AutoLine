KẾ HOẠCH TRIỂN KHAI AUTOLINE

Chuẩn hoá dữ liệu, đặc tính kỹ thuật, mô hình AI và đánh giá hiệu quả gán nhãn

Mã tài liệu: ALN-RPT-046
Phiên bản: v1.1
Trạng thái: DỰ THẢO CUỐI — chờ chủ dự án phê duyệt
Chủ dự án: Andy Phan
Phạm vi: AutoLine — hỗ trợ phát hiện và gán nhãn lỗi trên ảnh cáp điện cao áp
Cơ sở lập kế hoạch: ALN-RPT-046 v1.0; CONS-066; CONS-067; các quyết định dự án đang có hiệu lực
Nguyên tắc ngân sách: 0 USD; chạy trên máy cục bộ hiện có
Thời gian dự kiến: 4 tuần cho phần việc ưu tiên, có thể kéo dài nếu các điều kiện dữ liệu và kiểm định chưa đạt

1. TÓM TẮT ĐIỀU HÀNH

1.1. Mục tiêu dự án

Mục tiêu chính của AutoLine không phải chỉ tăng Precision, Recall hoặc F1 của mô hình. Mục tiêu vận hành là:

Giảm thời gian và số thao tác thực tế mà con người phải bỏ ra để tạo ra bộ nhãn lỗi cáp có chất lượng chấp nhận được.

Hệ thống cần hỗ trợ người gán nhãn ở các công đoạn:

Phát hiện vùng có khả năng chứa lỗi.

Đo đặc tính kỹ thuật của vùng nghi lỗi.

Đề xuất lớp lỗi, mức độ và độ tin cậy.

Phân biệt trường hợp có thể giữ, cần xem lại hoặc phải loại.

Hỗ trợ chỉnh sửa hình học box hoặc mask khi có đủ căn cứ.

Đưa trường hợp không chắc chắn cho con người quyết định.

Không được coi việc tăng số box máy tạo ra là cải thiện nếu số thao tác sửa, xoá, vẽ lại hoặc kiểm tra của con người tăng lên.

1.2. Hiện trạng làm căn cứ

Hạng mục

Số liệu hiện có

Cách diễn giải

Công người trên Q4

2,59 thao tác/ảnh với B3; 1,83 thao tác/ảnh khi vẽ tay

Pipeline hiện tại chưa giảm công

Thời gian

1,97 phút/ảnh trên thử nghiệm 10 ảnh

Mẫu nhỏ, chưa đại diện cho vận hành theo lô

RF coverage

95–97% vết Andy vẽ trên pilot/Q4 tại IoU 0,3

Không phải độ phủ trên ground truth độc lập

REF-018 V2

61 dòng; 0 dòng APPROVED

Chưa đủ điều kiện dùng làm bộ quyết định tự động

Chuyển ngưỡng Hydro ↔ LineVue

0/8 lớp chuyển được theo EXP-095

Không giả định ngưỡng phổ quát giữa hai nguồn

Scratch Hydro

515 box, 24 vết, 142 mask

Box và mask có mức độ tin cậy hình học khác nhau

Scratch LineVue

171 box Andy trong EXP-098; 30 box trong EXP-100

Nhãn tham khảo, không mặc nhiên là ground truth hình học

RF proposals

10.249 box trên 1.408 ảnh

Là đề xuất máy, không phải 10.249 mẫu lỗi đã xác nhận

Các số liệu trên là điểm xuất phát, không phải tiêu chí nghiệm thu cho phiên bản tiếp theo.

1.3. Kiến trúc được chọn

Áp dụng kiến trúc B, thứ tự D:

Một RF detector chung để tìm vùng nghi lỗi.

Một từ điển đặc tính kỹ thuật dùng chung về định nghĩa và phép đo.

Hồ sơ hiệu chỉnh và ngưỡng riêng theo nguồn dữ liệu, loại cáp và điều kiện ảnh khi cần.

Một tầng quyết định có khả năng trả về KEEP, REVIEW, REJECT hoặc UNCERTAIN.

LineVue là nguồn ưu tiên cho mục tiêu triển khai hiện tại.

Hydro là nguồn hỗ trợ huấn luyện, tham chiếu ngữ nghĩa và nghiên cứu; không tự động dùng ngưỡng Hydro cho LineVue.

Không gộp mọi đặc tính và ngưỡng thành một bảng quyết định chung nếu chưa có bằng chứng chuyển nguồn.

1.4. Kết quả cuối cùng cần trả lời

Sau giai đoạn ưu tiên, dự án phải trả lời được câu hỏi:

Việc đo và tra cứu đặc tính sau RF có làm giảm công người gán nhãn trên một lô LineVue mới, độc lập với dữ liệu phát triển hay không?

Nếu không chứng minh được lợi ích vận hành, không đưa tầng đặc tính vào chế độ tự động sản xuất. Có thể giữ nó như công cụ hỗ trợ người gán nhãn.

2. NGUYÊN TẮC QUẢN TRỊ VÀ CHUẨN MỰC

Kế hoạch áp dụng các nguyên tắc quản lý chất lượng và vòng đời AI phù hợp với quy mô AutoLine. Đây là cách tổ chức triển khai theo định hướng tiêu chuẩn quốc tế, không phải tuyên bố dự án đã được chứng nhận hoặc tuân thủ đầy đủ một tiêu chuẩn ISO.

2.1. Các nguyên tắc tham chiếu

Tham chiếu

Nguyên tắc được áp dụng trong AutoLine

ISO/IEC 42001:2023

Quản trị hệ thống AI, vai trò chịu trách nhiệm, kiểm soát vòng đời, theo dõi và cải tiến

ISO/IEC 23894:2023

Nhận diện, đánh giá, xử lý và theo dõi rủi ro AI

ISO/IEC 5259 series

Quản lý chất lượng dữ liệu dùng cho phân tích và học máy

ISO/IEC 23053:2022

Mô tả hệ thống AI/ML và các thành phần trong vòng đời

ISO/IEC TS 4213:2022

Tham khảo phương pháp đánh giá hiệu năng phân loại học máy

Các tiêu chuẩn này được dùng làm khung tham chiếu. Khi cần tuyên bố phù hợp chính thức, phải đối chiếu toàn văn tiêu chuẩn, phạm vi áp dụng và bằng chứng thực hiện. Không suy ra chứng nhận từ việc áp dụng một số thực hành.

2.2. Nguyên tắc bắt buộc

A. Truy xuất nguồn gốc

Mỗi kết quả phải truy ngược được:

Dataset, video, ảnh và nguồn nhãn.

Phiên bản taxonomy.

Phiên bản annotation specification.

Phiên bản phép đo và mã nguồn.

Model checkpoint, cấu hình và seed.

Tập train, validation và test.

README và quyết định phê duyệt thử nghiệm.

B. Tách dữ liệu theo video

Không chia ngẫu nhiên theo frame nếu các frame thuộc cùng video hoặc có tương quan hình ảnh cao. Việc chia train/validation/test phải theo video hoặc nhóm nguồn độc lập phù hợp.

Q4 không được xem là test độc lập nếu còn chia sẻ phần lớn video với train. E3 được bảo vệ làm tập nghiệm thu cuối; không dùng để phát triển prompt, chọn ngưỡng, chọn mô hình hoặc sửa pipeline.

C. Tách phát triển và đánh giá

Không dùng cùng một mẫu để:

Chọn đặc tính.

Chọn ngưỡng.

Tinh chỉnh quy tắc.

Báo cáo kết quả cuối cùng.

Nếu dữ liệu ít, phải ghi rõ đây là kết quả exploratory/pilot, không gọi là xác nhận tổng quát.

D. Con người giữ quyền quyết định

AI là công cụ hỗ trợ. Trường hợp không đủ bằng chứng phải chuyển REVIEW hoặc UNCERTAIN, không tự ép thành một lớp lỗi.

E. Không thay đổi tiêu chí sau khi xem kết quả

Mọi thay đổi định nghĩa, ngưỡng, cách matching hoặc cách tính metric sau khi xem tập đánh giá phải được ghi thành phiên bản mới và đánh giá trên dữ liệu độc lập khác.

3. KIẾN TRÚC KỸ THUẬT MỤC TIÊU

3.1. Luồng xử lý

Nhận ảnh và xác định nguồn, loại cáp, camera và điều kiện ảnh nếu có.

RF-DETR tạo vùng đề xuất.

Kiểm tra chất lượng và nguồn gốc proposal.

Đo đặc tính trong vùng phù hợp.

Tra cứu hồ sơ đặc tính theo nguồn/cáp.

Đề xuất lớp lỗi, thuộc tính, mức độ và độ tin cậy.

Đưa ra trạng thái xử lý.

Người gán nhãn xác nhận hoặc chỉnh sửa.

Ghi log thao tác, thời gian và kết quả cuối.

3.2. Các trạng thái quyết định

Trạng thái

Ý nghĩa

Hành động

KEEP

Có đủ căn cứ giữ đề xuất

Giữ, người có thể xác nhận

REVIEW

Có khả năng là lỗi nhưng cần kiểm tra

Đưa vào hàng chờ

REJECT

Có đủ căn cứ xác định là nền hoặc không phải lỗi

Loại theo quyền người dùng hoặc quy tắc đã duyệt

UNCERTAIN

Không đủ căn cứ phân loại

Không tự gán lớp; chuyển người xem

CONFLICT_REVIEW

Các nguồn gợi ý mâu thuẫn

Giữ cả thông tin và yêu cầu phân xử

Không dùng một ngưỡng confidence duy nhất để thay thế toàn bộ các trạng thái trên.

3.3. Tách ba loại hình học

defect_instance: một đối tượng lỗi vật lý hoặc một đơn vị lỗi theo quy chuẩn.

tight_box: box ôm sát vùng lỗi được xác nhận.

review_roi: vùng rộng hơn để người xem xét ngữ cảnh, có thể bao gồm lề theo số sợi.

Không dùng review_roi làm box ground truth để tính localization mà không chuyển đổi theo quy chuẩn.

Với vết đứt đoạn, phải lưu quan hệ giữa các mảnh bằng fragment_ids hoặc cấu trúc tương đương. Không tự gộp các mảnh chỉ vì khoảng cách gần.

4. KẾ HOẠCH TRIỂN KHAI V1–V19

GIAI ĐOẠN 1 — CHUẨN BỊ TAXONOMY, TỪ ĐIỂN VÀ DỮ LIỆU

V1. Cây lớp lỗi và bảng ánh xạ nguồn

Mục tiêu: Tạo taxonomy chuẩn để Hydro và LineVue có thể được ánh xạ mà không làm mất định nghĩa gốc của từng nguồn.

Thực hiện:

Xây các tầng L0–L3.

L0: DEFECT, NON_DEFECT, UNCERTAIN.

L1: nhóm bản chất vật lý như Material Removal, Deformation, Strand Separation, Fusion, Surface Deposit, Non-defect.

L2: lớp chuẩn.

L3: subtype hoặc biến thể.

Tách class, attribute, severity và decision status.

Có bảng ánh xạ từ nhãn nguồn sang lớp chuẩn.

Ghi mapping_rule_version.

Giữ nguyên định nghĩa nhãn LineVue và Hydro tại nguồn; không âm thầm đổi nghĩa.

Đầu vào: Danh sách nhãn LineVue, Hydro và các quyết định dự án đang có hiệu lực.

Đầu ra: CANONICAL_CLASSES v0.1, SOURCE_CLASS_MAPPING v0.1.

Đánh giá: Mọi nhãn nguồn phải có ánh xạ hoặc được đánh dấu chưa ánh xạ; test máy kiểm tra nhãn không hợp lệ; Andy duyệt các trường hợp mơ hồ.

Ước lượng: 0,5 phiên máy; Andy khoảng 20 phút duyệt.

V2. REF-018 V3 — Sổ đặc tính kỹ thuật

Mục tiêu: Chuyển REF-018 từ bảng mô tả/ngưỡng rời rạc thành từ điển đặc tính có thể kiểm tra và truy xuất.

Thực hiện:
Tách ba lớp tài liệu:

Defect Specification: định nghĩa lỗi, không lỗi và chưa chắc.

Annotation Specification: con người phải vẽ và ghi nhãn như thế nào.

Machine Specification: máy đo, phát hiện, nối mảnh, phân lớp và từ chối như thế nào.

Mỗi đặc tính phải có:

feature_id.

Định nghĩa và ý nghĩa vật lý.

Đơn vị.

Công thức và phiên bản.

Vùng đo.

Đầu vào: ảnh, box, mask hoặc vùng nền.

Điều kiện hợp lệ.

Lý do không hợp lệ.

Nguồn dữ liệu.

Số mẫu, số video và số loại cáp.

Kết quả theo từng nguồn/cáp.

AUC hoặc metric phù hợp nếu có.

Trạng thái chuyển nguồn.

Quyền sử dụng trong quyết định.

Giữ nguyên số liệu V2 nhưng đánh dấu trạng thái thực tế. Không biến số liệu cũ thành MEASURED nếu thiếu vùng đo, n hoặc phiên bản phép đo.

Đầu ra: REF-018 V3 và module đọc/kiểm tra.

Đánh giá: Test tự động cảnh báo khi thiếu trường bắt buộc; kiểm tra khả năng đọc bảng; kiểm tra 5 dòng mẫu.

Ước lượng: 1 phiên.

V3. Kiểm kê dữ liệu và chia tập

Mục tiêu: Xác định dữ liệu nào thực sự độc lập và đủ điều kiện cho từng thử nghiệm.

Thực hiện:

Đếm video LineVue chưa dùng để train.

Kiểm tra video/frame trùng hoặc gần trùng.

Kiểm tra nguồn và hướng cáp Hydro.

Kiểm tra Hydro có trường severity hay không.

Kiểm kê model, cấu hình RF và số proposal.

Lập manifest ảnh/video và checksum.

Xác định train, development, validation và test theo video.

Đánh dấu rõ các tập có liên hệ hoặc rò rỉ nguồn.

Đầu ra: Data manifest, bảng split và báo cáo chất lượng dữ liệu.

Đánh giá: Mọi ảnh phải truy được về video/nguồn; không có video giao nhau giữa các tập được tuyên bố độc lập; các trường thiếu được ghi rõ.

Ước lượng: 0,5 phiên.

GIAI ĐOẠN 2 — QUY CHUẨN VẼ VÀ THƯỚC ĐÁNH GIÁ CỦA CON NGƯỜI

V4. EXP-A — Quy chuẩn annotation box và kiểm tra đồng thuận

Mục tiêu: Thiết lập chuẩn hình học và ngữ nghĩa trước khi dùng nhãn để đánh giá máy.

Thực hiện:

Định nghĩa CONFIRMED_DEFECT, UNCERTAIN_CANDIDATE, NON_DEFECT.

Định nghĩa tight_box, review_roi, defect_instance.

Quy định tọa độ, hệ trục, quy tắc biên, làm tròn, clipping và định dạng lưu.

Quy định cách xử lý lỗi sát nhau, khác lớp, vết dài, vết đứt đoạn, vùng dày và vùng bị che.

Quy định severity riêng theo từng lớp.

Tạo bộ ảnh mẫu dương, âm, khó và trường hợp không vẽ.

Quy định cách ghi fragment và quan hệ giữa các mảnh.

Tương phản 0,30 chỉ là dấu hiệu hỗ trợ đối với lỗi tối theo QĐ 217; không áp dụng thành điều kiện loại bỏ mọi lỗi sáng hoặc lớp khác.

Không dùng chiều dài tối thiểu một sợi để loại bỏ một lỗi nhỏ nhưng có thật. Đây là tiêu chí gợi ý phân loại/kiểm tra, không phải luật phủ nhận sự tồn tại của lỗi.

Kiểm tra đồng thuận:

Pilot 30 vùng phân tầng, có ít nhất 10 vùng dày nếu dữ liệu cho phép.

Hai người gán nhãn độc lập và không xem nhãn của nhau.

Nếu không có người thứ hai, Andy gán lại sau ít nhất 48 giờ; kết quả này chỉ đo intra-rater, không thay thế inter-rater.

Sau pilot, sửa quy chuẩn thành v0.2.

Tiếp tục xác nhận trên khoảng 100 vùng nếu nguồn dữ liệu cho phép.

Đánh giá:

Đồng thuận có/không có lỗi.

Số instance.

Đồng thuận lớp và severity.

Cohen’s kappa hoặc metric phù hợp với loại nhãn.

Weighted kappa cho severity nếu phù hợp.

IoU box sau matching một-một.

Số trường hợp không ghép được.

Thời gian gán nhãn mỗi vùng.

Các mốc 85% đồng thuận, kappa 0,70 và IoU 0,70 trong kế hoạch là mục tiêu pilot nội bộ, không phải tiêu chuẩn quốc tế. Nếu không đạt, phải sửa định nghĩa hoặc ảnh mẫu trước khi mở rộng.

Đầu ra: Annotation Specification v0.1 → v0.2, Class Cards và báo cáo bất đồng.

Ước lượng: 2 phiên; Andy khoảng 4 giờ; người thứ hai khoảng 4 giờ.

V5. Kho mẫu người xác nhận

Mục tiêu: Xây kho mẫu dương, âm khó và chưa chắc có nguồn gốc rõ ràng.

Thực hiện:

Mở rộng trang review ALN-282.

Chọn mẫu phân tầng theo RF score, loại cáp, video và nhóm lỗi.

Ghi lớp, trạng thái, lý do không lỗi và người xác nhận.

Nhóm âm khó gồm bụi, mốc, bóng, loá, mép cáp, khe sợi, phụ kiện và chấm tối trong khe.

Không lấy proposal RF làm positive chỉ vì model đã phát hiện.

Chỉ đưa vào kho positive sau khi người xác nhận theo V4.

Không dùng E3 làm kho phát triển.

Đầu vào: 10.249 RF proposals, 1.408 ảnh LineVue và Annotation Specification V4.

Đầu ra: Kho mẫu có version và provenance.

Đánh giá: Kiểm tra độ phủ theo cáp/video/lớp; số mẫu thiếu; số ảnh trùng; tỷ lệ uncertain; xác nhận không có E3 trong kho phát triển.

Lưu ý: Mục tiêu 30–50 positive/lớp/cáp và 50–100 hard negative/cáp là mục tiêu lấy mẫu khi dữ liệu cho phép, không phải điều kiện giả định rằng mọi lớp đều có đủ mẫu.

Ước lượng: 0,5 phiên máy; 2–4 giờ người xác nhận.

V6. Ngưỡng nhìn thấy theo số đo

Mục tiêu: Xác định giới hạn quan sát và khả năng phát hiện theo lớp/cáp, không chọn ngưỡng chỉ vì AUC cao.

Thực hiện:

Lấy mẫu lỗi rõ, lỗi nhẹ, nền lành và hard negative.

Đo tương phản, chiều dài, chiều rộng theo sợi, diện tích và tính liên tục.

Phân tích theo lớp và loại cáp.

Dùng đường Precision–Recall hoặc ROC phù hợp.

Chọn điểm vận hành theo chi phí bỏ sót, báo nhầm và công người.

Dùng bootstrap theo video nếu số video đủ; không bootstrap frame như thể mọi frame độc lập.

Đầu ra: Bảng ngưỡng nhìn thấy v0.1 theo lớp/cáp, kèm độ bất định.

Đánh giá: Báo cáo P/R, số positive/negative, số video/cáp, confidence interval và chi phí thao tác.

Ước lượng: 1 phiên.

GIAI ĐOẠN 3 — TỪ ĐIỂN ĐẶC TÍNH VÀ KIỂM ĐỊNH ĐẶC TÍNH

V7. EXP-110 — Feature Dictionary và độ lặp lại phép đo

Mục tiêu: Chuyển các đặc tính đang có thành phép đo có định nghĩa, phiên bản và điều kiện sử dụng rõ ràng.

Nhóm đặc tính ưu tiên:

Hình học: góc lệch sợi, chiều dài, chiều rộng theo sợi, diện tích, độ thuôn.

Texture: nhám, năng lượng cạnh, coherence.

Tương phản: local contrast, signed contrast, độ sáng tương đối với nền.

Cấu trúc: số mảnh, liên tục, phân nhánh, khoảng cách tới lỗi gần nhất.

Hướng: hướng vân và đáp ứng Gabor theo hướng.

Ngữ cảnh: khoảng cách mép cáp, vùng nền cục bộ và cấu trúc sợi lân cận.

Đặc tính phụ: depth_visual_proxy, box-mask overlap, box width/strand width.

Không dùng physical_depth nếu chỉ có ảnh RGB 2D. depth_visual_proxy chỉ là chỉ dấu hình ảnh gián tiếp, không phải phép đo độ sâu vật lý.

Thực hiện:

Dùng lại code và kết quả EXP-095/096/097/101 khi phù hợp.

Ghi rõ công thức, vùng đo và phiên bản code.

Đo trên mask người, mask SAM và box ở các nhánh riêng.

Kiểm tra độ nhạy khi thay crop, mask, nền hoặc hướng cáp.

Ghi trạng thái không hợp lệ thay vì ép ra số.

Giữ cả raw value và normalized value.

Giữ dấu của tương phản, không chuẩn hóa mất chiều sáng/tối.

Đưa gabor_response vào danh mục đo; không coi Gabor là bộ phân loại đã được xác nhận.

Gabor bank cố định làm baseline; tối ưu bank hoặc dùng PSO/GA chỉ sau khi có tập validation độc lập theo video.

Đầu ra: FEATURE_DICTIONARY v0.1, module đo có version, unit tests và báo cáo repeatability.

Đánh giá:

Cùng đầu vào, cùng version phải cho kết quả xác định.

Độ lệch khi đổi mask/vùng đo phải được lượng hóa.

Mỗi đặc tính có n, số video, số cáp và điều kiện hợp lệ.

Không chuyển trạng thái sang MEASURED nếu thiếu n, vùng đo hoặc version.

Ước lượng: 1,5 phiên.

V8. Kiểm định đặc tính chung và đặc tính riêng theo nguồn/cáp

Mục tiêu: Xác định đặc tính nào dùng chung được về phép đo và đặc tính nào cần hiệu chỉnh riêng.

Phân loại trạng thái:

COMMON: phép đo và hành vi đã được kiểm tra trong phạm vi xác định.

COMMON_MEASURE_DOMAIN_THRESHOLD: phép đo chung, ngưỡng riêng theo domain.

DOMAIN_SPECIFIC: chỉ có căn cứ trong một domain/cáp.

UNVALIDATED: chưa đủ bằng chứng.

Thực hiện:

So sánh Hydro và LineVue.

Phân tích theo từng loại cáp.

Kiểm tra leave-one-cable-out.

Kiểm tra bootstrap theo video.

Ghi AUC, PR, CI và cỡ mẫu.

Không lấy AUC trong nguồn làm bằng chứng tự động chuyển ngưỡng sang nguồn khác.

Không coi ba loại cáp là đại diện cho mọi loại cáp mới.

Đầu ra: Hồ sơ transfer status và decision eligibility cho từng đặc tính.

Đánh giá: Báo cáo riêng từng nguồn/cáp; ghi rõ đặc tính nào chỉ được gợi ý, đặc tính nào đủ điều kiện tham gia quyết định.

Các mốc AUC 0,80 hoặc 0,75 chỉ là mốc sàng lọc nội bộ. Không được tự động phê duyệt đặc tính chỉ vì vượt mốc này.

Ước lượng: 1,5 phiên.

V9. Ranh giới lớp lỗi và thuộc tính phụ

Mục tiêu: Kiểm tra khả năng phân biệt deposit, abrasion, gouge/nick, crush và các dấu hiệu phụ trong LineVue.

Thực hiện:

Giữ lớp con trong dữ liệu khi có căn cứ.

Cho phép lớp cha SURFACE_DAMAGE.

Cho phép UNCERTAIN.

Ghi các thuộc tính như texture disruption, edge sharpness, signed contrast, strand-relative area, shadow và discoloration.

Chấm đen/mốc phân tích theo các nhóm giả thuyết: bụi, mốc, deposit thật, chấm tối trong khe và bóng.

Không dùng màu sáng/tối làm tiêu chí duy nhất để xác định lớp.

Không suy luận độ sâu vật lý từ RGB.

Kiểm tra ba phương án: lớp riêng; lớp cha + thuộc tính; lớp riêng có quyền uncertain.

Đầu vào: V4, V5 và các ảnh LineVue đã xác nhận.

Đầu ra: Class Cards và báo cáo ranh giới lớp.

Đánh giá: Macro-F1, confusion matrix, precision/recall từng lớp, số uncertain, kết quả theo video và tỷ lệ bất đồng người gán nhãn.

Ước lượng: 2 phiên.

V10. EXP-C — Audit nhãn Hydro và 142 mask scratch

Mục tiêu: Xác định nhãn Hydro dùng được cho nhiệm vụ nào; không coi toàn bộ box/mask hiện tại là ground truth hình học tuyệt đối.

Thực hiện:

Giữ nhãn Hydro cho huấn luyện detector hoặc tham chiếu ngữ nghĩa trong phạm vi được xác nhận.

Audit độc lập 142 mask scratch.

Lấy mẫu phân tầng theo lớp, cáp và chất lượng nhãn.

Người xác nhận vùng và lớp trước.

Máy có thể đề xuất mask; người chỉnh theo V4.

Người thứ hai kiểm chéo 20–30% nếu có thể.

Nếu không có người thứ hai, ghi rõ đây là kiểm tra một người và giới hạn kết luận.

Lưu nguồn nhãn, người sửa, phiên bản và lịch sử hình học.

Đầu ra: Bảng mức độ sử dụng được của Hydro theo lớp/nhiệm vụ; tập hình học đã được người xác nhận.

Đánh giá:

IoU và boundary F-score khi có nhãn đối chiếu phù hợp.

Sai khác diện tích.

Số lần sửa.

Thời gian sửa.

Tỷ lệ trường hợp không thể phân xử.

Ước lượng: 2 phiên; Andy hoặc người duyệt khoảng 1–2 giờ.

GIAI ĐOẠN 4 — RF VÙNG DÀY, VLM VÀ ĐO HIỆU QUẢ VẬN HÀNH

V11. EXP-B — RF ở vùng dày đặc và nối mảnh

Mục tiêu: Xác định nguyên nhân RF bỏ sót, định vị sai, gộp nhầm hoặc chia một lỗi thành nhiều proposal trong vùng dày.

Định nghĩa dữ liệu:

Mật độ phải dựa trên số instance do người xác nhận, không dựa trên số box RF.

Phân tầng: 1–2, 3–5, từ 6 instance trở lên; thêm nhóm không thể đếm riêng.

Mục tiêu 200–300 ROI và ít nhất 8 video độc lập nếu dữ liệu thực sự có. Nếu không đủ, dùng toàn bộ video độc lập hiện có và ghi kết quả là pilot.

Thí nghiệm RF — mỗi lượt thay một yếu tố:

Tile 512 làm baseline.

Tile 384.

Tile 256 chỉ trên vùng dày.

Thử độ phân giải đầu vào.

Thử số query sau khi xác minh cấu hình model và khả năng fine-tune.

So sánh RF proposal với phương án RF ROI + pixel segmentation.

Không đồng nhất num_select với num_queries. Mọi thử nghiệm query phải xác minh kiến trúc, cấu hình huấn luyện và giới hạn VRAM thực tế.

Thử nghiệm nối mảnh:

M0: baseline theo quy tắc hiện tại.

M1: khe theo trục vết 0,25 / 0,5 / 0,75 bề rộng sợi.

M2: bổ sung điều kiện lệch hướng 15° / 30°.

M3: bổ sung skeleton, tính liên tục và tương phản nối.

Các giá trị trên là nhánh thí nghiệm, không phải quy chuẩn vẽ cho con người. Không dùng khoảng cách 0,5 sợi làm luật nối duy nhất. Không tự động gộp hai lỗi khác instance hoặc khác lớp.

Ba nhóm lỗi phải báo cáo riêng:

Miss: không có proposal phù hợp.

Localization error: có proposal nhưng hình học không đạt.

Instance merge/fragmentation: gộp nhầm hoặc chia một instance thành nhiều proposal.

Đầu ra: Cấu hình RF tốt nhất trong phạm vi kiểm tra, quy tắc nối được đánh giá, báo cáo box lifecycle.

Đánh giá:

Recall @IoU 0,3 và 0,5.

Recall theo từng instance và mật độ.

Tỷ lệ merge nhầm.

Tỷ lệ fragmentation.

Số thao tác và thời gian người.

VRAM và runtime.

Bootstrap theo video nếu đủ số video.

Ước lượng: 3 phiên máy; người xác nhận sử dụng kho V5.

V12. EXP-D — Đánh giá VLM cục bộ

Mục tiêu: Kiểm tra liệu VLM chạy cục bộ có giúp mô tả hoặc gợi ý nhãn cho các dấu hiệu phụ mà feature truyền thống khó phân biệt hay không.

Cấu hình thử nghiệm:

Bắt đầu với Qwen2.5-VL-3B quantized trên RTX 2060 6GB.

Đo VRAM và runtime thực tế trước khi chạy lô.

Không mặc định 7B có thể chạy ổn định.

Prompt lượt 1: mô tả dấu hiệu quan sát được, không ép lớp.

Prompt lượt 2: chọn trong taxonomy đã duyệt, tối đa 3 nhãn và có UNCERTAIN.

Đầu vào gồm crop RF, crop rộng có sợi lân cận, ảnh mẫu và ảnh đối chứng bóng/loá.

Khoảng 100–150 crop là quy mô pilot; prompt development và test phải tách theo video.

So sánh ba phương án:

Feature/CV.

VLM.

Feature/CV + VLM.

Cùng một bộ crop, cùng điều kiện đầu vào, thứ tự đánh giá được kiểm soát.

Đầu ra: Báo cáo chất lượng gợi ý, runtime, VRAM và nhóm lỗi phù hợp.

Đánh giá:

Precision theo nhãn.

Tỷ lệ uncertain.

Tỷ lệ conflict.

Thời gian người tăng/giảm.

Lỗi do VLM tự suy diễn hoặc mô tả không có bằng chứng.

VLM không tạo ground truth và không được dùng để phân xử chính nó. Mâu thuẫn giữa VLM và CV phải đưa vào CONFLICT_REVIEW.

Ước lượng: 1,5 phiên.

V13. Ghi log công người theo lô

Mục tiêu: Đảm bảo số thao tác và thời gian đo được có thể tin cậy.

Thực hiện:
Ghi riêng các hành động:

Keep.

Edit.

Delete.

Draw.

Join.

Split.

Reclassify.

Mark uncertain.

Phân biệt:

Thời gian thao tác chủ động của người.

Thời gian chờ hệ thống.

Thời gian inference.

Thời gian gián đoạn hoặc không thao tác.

Kiểm tra đối chiếu log FID-009 với hành động thực tế trên giao diện. Mốc sai lệch khoảng 6% trong thử 10 ảnh chỉ là kết quả ban đầu; cần kiểm tra trên ít nhất 30 ảnh và nhiều loại thao tác trước khi dùng làm ngưỡng kiểm soát.

Đầu ra: Bảng thời gian và thao tác theo ảnh/lô.

Đánh giá: Đối chiếu log và quan sát thực tế; báo cáo sai lệch, ảnh lỗi và hành động bị thiếu.

Ước lượng: 0,3 phiên.

V14. EXP-112 — Thử nghiệm chốt: tra cứu đặc tính sau RF có giảm công người không?

Mục tiêu: Đây là thử nghiệm quyết định giá trị vận hành của kiến trúc đặc tính.

Hai nhánh so sánh:

A: Stage 1 Hạng 1 hiện hành.

B: Hạng 1 + đo và tra cứu đặc tính đã được kiểm định.

Không thêm đồng thời DINOv2, chỉnh hình box, thay thứ tự review và nhiều cơ chế mới vào cùng một nhánh thử nghiệm ban đầu.

Nếu cần đánh giá các nhánh bổ sung, thực hiện ablation riêng sau khi so sánh A/B cơ bản.

Thiết kế:

Dùng lô LineVue mới, không dùng dữ liệu đã dùng phát triển ngưỡng hoặc prompt.

Cùng bộ ảnh cho A và B.

Cùng quy chuẩn annotation.

Cùng điều kiện phần cứng.

Cùng người đánh giá hoặc thiết kế crossover có kiểm soát.

Thứ tự A/B được cân bằng để giảm ảnh hưởng học trước và mệt mỏi.

Nhãn tham chiếu do người xác nhận độc lập với đầu ra máy.

Metric chính:

Thời gian chủ động của người trên mỗi ảnh.

Số thao tác trên mỗi ảnh.

Công sửa/xoá/vẽ/ghép/tách.

Số lỗi thật bị loại nhầm.

Số lỗi bị bỏ sót.

Tỷ lệ uncertain và thời gian xử lý uncertain.

P/R, F1 và IoU là metric chất lượng hỗ trợ; không thay thế metric công người.

Guardrails:

Không chấp nhận giảm công bằng cách làm tăng bỏ sót lỗi thật.

Không chấp nhận giảm thao tác bằng cách tự động loại các vùng khó.

Báo cáo median, IQR và phân bố theo video/lớp/cáp.

Có khoảng bất định; không kết luận từ một trung bình đơn lẻ.

Mốc giảm công 15% là mục tiêu nghiên cứu nội bộ, không phải ngưỡng chứng minh thống kê. Cỡ mẫu phải được xác định theo biến thiên thời gian và mức chênh lệch cần phát hiện; nếu chưa đủ, kết luận chỉ là pilot.

Đầu ra: Báo cáo A/B, khuyến nghị giữ, sửa hoặc dừng tầng đặc tính.

Ước lượng: 2,5 phiên máy; người xác nhận khoảng 2–4 giờ.

GIAI ĐOẠN 5 — MỞ RỘNG SAU KHI CÓ BẰNG CHỨNG

V15. Hiệu chỉnh cho khách hàng hoặc loại cáp mới ít dữ liệu

Mục tiêu: Xác định lượng dữ liệu tối thiểu cần có để hiệu chỉnh một hồ sơ mới.

Thực hiện:

Thử K = 1, 3, 5, 10 mẫu lỗi.

Có ảnh nền lành cùng nguồn.

Dùng leave-one-cable-out hoặc leave-one-domain-out trong phạm vi dữ liệu cho phép.

Chỉ hiệu chỉnh đặc tính đã có bằng chứng cần hiệu chỉnh.

Không mặc định dịch toàn bộ ngưỡng z.

Đánh dấu hồ sơ COLD_START, PROVISIONAL hoặc VALIDATED.

Đầu ra: Quy trình cold-start và bảng mức dữ liệu tối thiểu mang tính provisional.

Đánh giá: P/R, báo nhầm trên nền lành, hiệu năng trên video không dùng phát triển và độ bất định.

Ước lượng: 1,5 phiên.

V16. Thử nghiệm bổ sung Hydro vào detector

Mục tiêu: Kiểm tra Hydro có cải thiện khả năng tìm vùng trên LineVue mà không làm giảm hiệu năng LineVue hay không.

Thực hiện:

H0: LineVue hiện hành.

H1: LineVue + Hydro cùng lớp với tỷ lệ thử nghiệm.

H2: thêm lớp Hydro mới.

H3: trộn cân bằng.

Có nhánh hard negative và trọng số mẫu nếu có lý do.

Giữ nguyên tập kiểm LineVue.

Chia theo video.

Dùng nhiều seed nếu khả năng tính toán cho phép.

Không thay đổi đồng thời nhiều yếu tố.

Đầu ra: Báo cáo so sánh có/không thêm Hydro và khuyến nghị.

Đánh giá: P/R theo lớp/cáp, khoảng bất định, công người và hiện tượng suy giảm trên LineVue.

Nếu LineVue giảm đáng kể hoặc công người tăng, quay về H0. Không đưa nhánh Hydro vào sản xuất chỉ vì metric trung bình tăng.

Ước lượng: 3 phiên máy.

V17. Chuẩn hoá nhãn pilot và quyết định train lại RF

Phần 1 — Chuẩn hoá nhãn:

Chọn mẫu pilot có người xác nhận.

Chuẩn hoá lớp, box, thuộc tính và severity theo V4/V7.

Giữ nguồn gốc nhãn.

Không đưa nhãn chưa xác nhận vào tập chuẩn.

Phần 2 — Train lại RF:

Chỉ thực hiện khi có đủ dữ liệu chất lượng và có quyết định riêng.

Mốc 80–300 vết/lớp là định hướng lấy mẫu ban đầu, không phải quy luật phổ quát.

Phải xét số video, độ đa dạng, cáp, chất lượng nhãn và tỷ lệ lỗi hiếm.

So sánh với p23 trên lô mới độc lập.

Đầu ra: Bộ nhãn pilot đã chuẩn hoá và báo cáo quyết định train lại.

Đánh giá: P/R, công người, theo video/lớp/cáp; không chỉ dựa vào metric train/validation.

Ước lượng: 1 phiên cho chuẩn hoá; ít nhất 2 phiên cho train/evaluate nếu được duyệt.

V18. Mở rộng sang các lớp lỗi khác

Sau khi scratch có quy trình ổn định, lặp lại chu trình:

Feature Dictionary → Validation → Operational A/B

Ưu tiên:

Welded strand.

Spaced strand.

Bent strand.

Broken strand.

Các lớp khác theo mức độ sẵn có của dữ liệu.

Không sao chép ngưỡng scratch sang lớp khác. Mỗi lớp phải có hồ sơ dữ liệu, đặc tính và quyết định riêng.

Đầu ra: Hồ sơ đặc tính và kết quả đánh giá theo từng lớp.

Ước lượng: Khoảng một tuần/lớp, phụ thuộc dữ liệu và người xác nhận.

V19. Nghiệm thu cuối trên E3

Mục tiêu: Đánh giá cuối cùng trên tập E3 được bảo vệ.

Điều kiện trước khi mở E3:

Khoá model checkpoint.

Khoá mã nguồn và commit.

Khoá cấu hình inference.

Khoá taxonomy.

Khoá annotation specification.

Khoá metric và matching rule.

Lưu checksum và manifest.

Ghi rõ người thực hiện và thời điểm đánh giá.

E3 chỉ được dùng cho đánh giá cuối một lần theo quy trình đã duyệt. Không dùng kết quả E3 để chỉnh ngưỡng, prompt, taxonomy hoặc model rồi báo cáo lại trên chính E3 như một kết quả độc lập.

Đầu ra: Báo cáo nghiệm thu, giới hạn sử dụng và danh sách rủi ro còn tồn tại.

Đánh giá: Theo protocol được khoá trước. E3 gồm 20 ảnh/60 vết theo hồ sơ hiện tại; đây là tập nhỏ và các box cũng có yếu tố đánh giá bằng mắt, vì vậy kết quả phải được diễn giải là nghiệm thu trong phạm vi tập này, không phải bằng chứng tổng quát cho mọi nguồn cáp.

Ước lượng: 1 phiên.

5. THIẾT KẾ ĐÁNH GIÁ VÀ QUY TẮC THỐNG KÊ CHUNG

5.1. Matching box

Không dùng phép ghép tham lam đơn giản nếu có nhiều box gần nhau.

Quy trình:

Xác định điều kiện matching trước, ví dụ IoU tối thiểu.

Tìm matching một-một tối đa số cặp hợp lệ.

Nếu có nhiều matching cùng số cặp, tối ưu tiêu chí phụ đã định nghĩa trước.

Báo cáo TP, FP, FN và unmatched.

Không để một prediction ghép với nhiều GT hoặc ngược lại.

Báo cáo tối thiểu:

IoU 0,3 là metric chính theo quy ước dự án hiện tại.

IoU 0,5 là metric bổ sung.

Center matching chỉ là chẩn đoán khi phù hợp.

Báo cáo theo lớp, kích thước, mật độ, cáp và video.

5.2. Đo công người

Metric vận hành chính:

Human effort per image = active human time + action counts

Không gộp thời gian inference vào thời gian người thao tác. Phải báo cáo riêng thời gian máy, thời gian chờ và thời gian người chủ động.

Các hành động phải phân biệt: keep, edit, delete, draw, join, split, reclassify, uncertain.

5.3. Khoảng bất định và tính độc lập

Báo cáo số ảnh, số video, số cáp và số lỗi.

Khi bootstrap, đơn vị lấy mẫu phải phù hợp với cấu trúc phụ thuộc; ưu tiên video thay vì frame.

Báo cáo confidence interval khi cỡ mẫu cho phép.

Không diễn giải chênh lệch nhỏ trên vài video là cải thiện chắc chắn.

Kết quả theo lớp hiếm phải ghi rõ số mẫu và độ bất định.

5.4. Không trộn ba loại bằng chứng

Mọi báo cáo phải phân biệt:

Kết quả đo: số liệu trực tiếp từ thí nghiệm.

Kết quả pilot: có dữ liệu nhưng chưa đủ để khẳng định tổng quát.

Giả thuyết/đề xuất: chưa được kiểm nghiệm.

Không đổi trạng thái từ giả thuyết sang đã xác nhận chỉ vì một lần chạy cho kết quả tốt.

6. CỔNG KIỂM SOÁT VÀ ĐIỀU KIỆN CHUYỂN GIAI ĐOẠN

Các cổng dưới đây là cơ chế quản trị đề xuất của bản v1.1. Chúng không thay thế quy định phê duyệt README đang có hiệu lực.

G1 — Sẵn sàng dữ liệu và taxonomy

Điều kiện:

V1 hoàn thành.

V2 có schema và version.

V3 có manifest và split theo video.

Nhãn chưa ánh xạ được ghi rõ.

Không có tuyên bố độc lập cho tập còn trùng video.

Không đạt: tiếp tục chuẩn bị dữ liệu; không mở rộng đánh giá mô hình.

G2 — Sẵn sàng annotation

Điều kiện:

V4 có quy chuẩn và ảnh mẫu.

Có kết quả pilot đồng thuận.

Bất đồng được ghi lại.

V5 có nguồn gốc và trạng thái xác nhận.

V6 tách được lỗi rõ, lỗi nhẹ và nền khó.

Không đạt: sửa annotation specification; không lấy nhãn chưa ổn định làm ground truth.

G3 — Sẵn sàng đo đặc tính

Điều kiện:

V7 có định nghĩa, công thức, vùng đo và version.

V8 có phân tích theo nguồn/cáp.

Đặc tính không đủ bằng chứng ở trạng thái UNVALIDATED.

Không dùng ngưỡng chuyển nguồn chưa được xác nhận.

Không đạt: giữ đặc tính ở chế độ đo/nghiên cứu, không cho tự quyết.

G4 — Sẵn sàng thử nghiệm hệ thống

Điều kiện:

V9 có báo cáo ranh giới lớp.

V10 có audit nhãn Hydro.

V11 có phân tích riêng miss, localization, merge và fragmentation.

V12 có benchmark runtime và chất lượng.

V13 log công người đã được kiểm tra.

Không đạt: không tích hợp các nhánh mới vào pipeline vận hành.

G5 — Sẵn sàng thử nghiệm chốt và nghiệm thu

Điều kiện:

V14 có thiết kế A/B trên lô mới.

Metric và guardrails được khoá trước.

Không có rò rỉ dữ liệu.

Kết quả công người và chất lượng được báo cáo đồng thời.

Chỉ sau đó mới quyết định V15–V18.

V19 thực hiện trên E3 sau khi khoá toàn bộ cấu hình.

Không đạt: không tuyên bố hệ thống đã giảm công hoặc đã sẵn sàng sản xuất.

7. QUẢN LÝ THỬ NGHIỆM, MÃ NGUỒN VÀ TÀI LIỆU

Mọi thử nghiệm cần phê duyệt README theo QĐ 109 trước khi chạy.

README tối thiểu phải có:

Mã và tên thử nghiệm.

Câu hỏi nghiên cứu.

Giả thuyết.

Phạm vi và giới hạn.

Dataset manifest và split.

Đầu vào, đầu ra.

Model, checkpoint, config, seed.

Biến độc lập và biến kiểm soát.

Metric và matching rule.

Cỡ mẫu và cách lấy mẫu.

Điều kiện dừng.

Rủi ro và phương án xử lý.

Kết quả dự kiến không được diễn giải quá mức.

Người phê duyệt.

Kết quả thực tế và sai lệch so với kế hoạch.

Mỗi lần chạy phải lưu:

Commit hoặc source version.

Checkpoint hash.

Config hash.

Dataset manifest hash.

Seed.

Log runtime/VRAM.

Prediction và kết quả matching.

Báo cáo metric.

Các trường hợp lỗi đại diện.

Không ghi đè kết quả cũ. Mỗi lần sửa quy tắc hoặc code phải tạo phiên bản có thể truy lại.

8. LỊCH TRIỂN KHAI VÀ NGUỒN LỰC

8.1. Lịch dự kiến

Thời gian

Hạng mục

Kết quả cần đạt

Tuần 1

V1, V2, V3, khởi động V4

Taxonomy, schema, manifest, annotation v0.1

Tuần 2

Hoàn thiện V4, V5, V6, V7; khởi động V10/V11 nếu đủ điều kiện

Quy chuẩn nhãn, kho mẫu, feature dictionary

Tuần 3

V8, V9, V10, V11, V12, V13, V15/V16 ở nhánh nghiên cứu riêng

Báo cáo đặc tính, Hydro, RF vùng dày, VLM, log

Tuần 4

V14

Kết quả A/B về công người và chất lượng

Sau tuần 4

V17, V18, V19

Chuẩn hoá nhãn, mở rộng lớp, nghiệm thu E3

Lịch 4 tuần là kế hoạch mục tiêu, không phải cam kết hoàn thành bất kể chất lượng dữ liệu. Nếu V4 hoặc các điều kiện dữ liệu chưa đạt, phải lùi các bước phụ thuộc; không bỏ qua kiểm định để giữ lịch.

8.2. Nguồn lực

Nguồn lực

Dự kiến

Máy tính

Máy cục bộ hiện có, RTX 2060 6GB

Ngân sách

0 USD

Claude/ChatGPT

Hỗ trợ phân tích, viết tài liệu, code và kiểm tra

Andy

Chủ dự án, duyệt quy chuẩn, quyết định thử nghiệm và nghiệm thu

Người thứ hai

Kiểm tra độc lập V4 và một phần V10 nếu có

Thời gian máy

Khoảng 25–28 phiên cho V1–V17(1), theo ước lượng của bản gốc

Thời gian Andy

Khoảng 6–10 giờ

Người thứ hai

Khoảng 4–6 giờ

V18

Tính riêng theo từng lớp

Các ước lượng thời gian phải cập nhật sau tuần đầu. Không được xem đây là dự báo chắc chắn về tốc độ hoàn thành.

9. RỦI RO CHÍNH VÀ BIỆN PHÁP KIỂM SOÁT

Rủi ro

Hậu quả

Biện pháp

Box cũ không phải ground truth hình học

Metric localization sai lệch

V4 tạo chuẩn mới; box cũ chỉ là nhãn tham khảo

Rò rỉ video

Kết quả quá lạc quan

Chia tập theo video và kiểm manifest

Đặc tính phụ thuộc mask

Ngưỡng không ổn định

Ghi vùng đo, đo độ nhạy, gắn cờ

Chuyển ngưỡng giữa nguồn

Báo nhầm hoặc bỏ sót

Hồ sơ riêng theo domain/cáp

RF gộp hoặc chia vết

Sai số instance và tăng công sửa

Box lifecycle; đo merge/fragmentation riêng

VLM suy diễn

Tạo nhãn sai có vẻ thuyết phục

Chỉ gợi ý, có uncertain và conflict review

Thiếu người thứ hai

Không đo được inter-rater

Ghi rõ giới hạn; không gọi intra-rater là đồng thuận giữa người

E3 bị dùng để tinh chỉnh

Mất giá trị nghiệm thu

Khoá E3 và quy trình mở tập

Giảm thao tác nhưng tăng bỏ sót

Lợi ích giả

Guardrails chất lượng và kiểm tra độc lập

Thiếu dữ liệu lớp hiếm

Kết luận không đáng tin

Ghi UNVALIDATED; không ép đủ mẫu bằng cách lấy proposal máy làm GT

10. TIÊU CHÍ THÀNH CÔNG CỦA KẾ HOẠCH

Kế hoạch được xem là đạt mục tiêu nghiên cứu khi có đủ bằng chứng để trả lời:

Annotation Specification có giúp người gán nhãn tạo nhãn nhất quán hơn không?

Các đặc tính kỹ thuật có phép đo tái lập được không?

Đặc tính nào dùng chung được về phép đo, đặc tính nào cần ngưỡng riêng?

RF đang thất bại do miss, localization hay merge/fragmentation?

Hydro có thể hỗ trợ nhiệm vụ nào mà không làm sai lệch LineVue?

VLM có tăng giá trị hỗ trợ sau khi tính cả thời gian người kiểm tra không?

Tầng tra cứu đặc tính sau RF có giảm công người trên lô mới không?

Chất lượng lỗi thật có được bảo toàn khi giảm thao tác không?

Tiêu chí triển khai: Chỉ đưa một thành phần vào pipeline vận hành khi có bằng chứng phù hợp với nhiệm vụ, nguồn dữ liệu và phạm vi sử dụng đã xác định. Thành phần chưa đủ bằng chứng phải ở chế độ nghiên cứu hoặc hỗ trợ người.

11. CÁC QUYẾT ĐỊNH CẦN CHỦ DỰ ÁN PHÊ DUYỆT

11.1. Nhóm D1–D11

Các quyết định kiến trúc và phạm vi trong ALN-298 phải được ghi nhận riêng theo trạng thái:

Đồng ý.

Đồng ý có sửa.

Không đồng ý.

Không tự xem việc viết lại kế hoạch là bằng chứng Andy đã phê duyệt các quyết định này.

11.2. Nhóm E1–E9

Đề xuất giữ các nguyên tắc:

E1: Không dùng box cũ của Andy/Hydro làm ground truth hình học tuyệt đối.

E2: Quy chuẩn vẽ phải có số đo, ảnh mẫu và mục đích sử dụng.

E3: Tách tight_box, review_roi, defect_instance.

E4: Không dùng khoảng cách 0,5 sợi làm luật bắt buộc cho người hoặc luật nối duy nhất của máy.

E5: Kiểm tra vùng dày trước khi tăng query hoặc đổi kiến trúc.

E6: Hydro dùng cho detector/ngữ nghĩa; hình học chỉ dùng sau audit.

E7: Giữ lớp con và thuộc tính; cho phép lớp cha và uncertain.

E8: VLM chỉ gợi ý mô tả/nhãn, không tạo ground truth.

E9: Có người thứ hai cho vòng xác nhận khi có thể; nếu không, ghi rõ giới hạn intra-rater.

11.3. Phê duyệt thử nghiệm

Sau khi phê duyệt kế hoạch tổng thể, từng thử nghiệm vẫn phải có README riêng được duyệt theo QĐ 109 trước khi chạy.

Phê duyệt kế hoạch không đồng nghĩa với phê duyệt mọi thay đổi code, mọi lần train hoặc mọi nhánh thí nghiệm.

12. KẾT LUẬN VÀ KIẾN NGHỊ

Kiến nghị triển khai AutoLine theo thứ tự:

Chuẩn hoá taxonomy và dữ liệu.

Khoá quy chuẩn annotation.

Xây kho mẫu có người xác nhận.

Chuẩn hoá phép đo và từ điển đặc tính.

Kiểm định đặc tính theo nguồn/cáp.

Audit Hydro và phân tích RF vùng dày.

Đánh giá VLM như một bộ gợi ý.

Đo công người một cách có thể kiểm chứng.

Thực hiện A/B V14 trên lô mới.

Chỉ mở rộng train, lớp và nghiệm thu sau khi có bằng chứng.

Quyết định kỹ thuật cốt lõi: RF tìm vùng; feature dictionary đo và mô tả; hồ sơ theo domain/cáp hiệu chỉnh; tầng quyết định có quyền từ chối; con người giữ quyền xác nhận.

Quyết định vận hành cốt lõi: Không tối ưu detector chỉ để có nhiều box hơn. Tối ưu toàn bộ quy trình để giảm công người mà không làm tăng bỏ sót lỗi thật.

Khuyến nghị cuối: Phê duyệt ALN-RPT-046 v1.1 làm kế hoạch điều hành sau khi Andy xác nhận các quyết định D/E. V1–V3 có thể chuẩn bị; các thử nghiệm cần README được duyệt riêng. V14 là thử nghiệm quyết định giá trị vận hành. V19 là nghiệm thu cuối trên E3 đã được bảo vệ.

Kết thúc tài liệu ALN-RPT-046 v1.1
Trạng thái phê duyệt: Chờ chủ dự án xác nhận
Không được hiểu là: kết quả thử nghiệm đã hoàn tất, pipeline đã được nghiệm thu hoặc hệ thống đã đạt chứng nhận ISO.

------------
Những điểm tôi đã chủ động chỉnh so với v1.0
1. Không còn coi 4 tuần là cam kết cứng. Lịch phụ thuộc chất lượng nhãn, số video độc lập và khả năng kiểm tra của người thứ hai.
2. Tách rõ ground truth ngữ nghĩa và ground truth hình học. Box Hydro/LineVue cũ không được mặc định là chuẩn hình học tuyệt đối.
3. Sửa cách hiểu về đồng thuận người gán nhãn. Andy tự gán hai lần chỉ đo tính nhất quán của chính Andy, không đo đồng thuận giữa hai người.
4. Làm rõ cách matching. Không để một prediction ghép nhiều GT; phải báo cả unmatched, merge và fragmentation.
5. V14 trở thành thử nghiệm quyết định. A/B trên cùng lô mới, kiểm soát người đánh giá và không trộn nhiều cải tiến cùng lúc.
6. E3 được bảo vệ. Chỉ mở sau khi khóa model, code, config, taxonomy, annotation spec và metric.
7. Không tuyên bố đạt chuẩn ISO. Bản này áp dụng các nguyên tắc tham chiếu; ISO/IEC 42001 là tiêu chuẩn hệ thống quản lý AI, ISO/IEC 23894 là hướng dẫn quản trị rủi ro AI, còn ISO/IEC 5259 tập trung chất lượng dữ liệu cho ML. 
   AI management systems+2
Đề nghị của tôi: lấy v1.1 làm bản trình duyệt, nhưng chưa ghi trạng thái APPROVED và chưa chạy các EXP cho đến khi Andy xác nhận D/E và duyệt README tương ứng. Đây là điểm quan trọng để không nhầm giữa kế hoạch đã viết xong và thử nghiệm đã được phép chạy.