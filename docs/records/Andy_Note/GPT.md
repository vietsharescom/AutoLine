ALN-CONS-015 — Đánh giá chuyên gia ALN-FID-003 v0.1
APPROVE WITH REQUIRED CHANGES
1. Kết luận điều hành
Tôi đồng ý với hướng chuẩn hóa ảnh bằng cách che vùng ngoài mask cáp, và đồng ý nguyên tắc áp dụng thống nhất cho mọi ảnh thay vì chỉ xử lý ảnh có thước hoặc dấu nền.

Tuy nhiên, tôi chưa duyệt FID-003 v0.1 để triển khai thành bước bắt buộc trước train/VLM. Lý do không nằm ở ý tưởng che nền, mà ở chỗ tài liệu đang gộp ba vấn đề kỹ thuật khác nhau thành một bước:
1. Segmentation vùng cáp: xác định chính xác phần nào là cáp, bao gồm sợi chìa và vùng chuyển tiếp.
2. Image normalization: thay pixel ngoài vùng cáp bằng một giá trị cố định, xử lý viền xanh và giữ nguyên hình học ảnh.
3. Model input policy: xác định train/VLM thực sự nhận ảnh đã chuẩn hóa nào, với kích thước, màu sắc và metadata gì.
Nếu không tách ba phần này, có thể tạo ra một bộ ảnh trông sạch hơn nhưng làm mất chính đối tượng mà model cần học.

Điểm tôi lo nhất là: mask sai ở biên cáp có thể làm mất defect, còn mask đúng nhưng tô nền không phù hợp có thể làm thay đổi phân phối ảnh và khiến model học một artifact mới.

Đặc biệt, FID này đang đề xuất áp dụng cho cả Hydro và LineVue, nhưng hai domain có hình học và đặc tính ảnh rất khác nhau. Cùng một thuật toán xử lý không đồng nghĩa cùng một chất lượng mask.

Tôi đề nghị giữ mục tiêu và cấu trúc FID, nhưng phải sửa một số P0 trước khi QĐ 36 được xem là đã được triển khai đúng.

2. Đánh giá tổng thể theo từng quyết định
Nội dung	Đánh giá	Quyết định
Che ngoài mask trên mọi ảnh	Đúng hướng, tránh xử lý có điều kiện theo dấu nền	Giữ
Hydro mask theo màu + phục hồi sợi chìa	Có cơ sở, nhưng cần kiểm chứng mask topology và biên	Sửa
LineVue mask SAM 3	Có thể dùng, nhưng box “the cable” không đủ bảo đảm mask đúng	Sửa
Một màu nền cố định	Hợp lý để thử nghiệm, chưa đủ cơ sở khóa màu	EXP
Giữ nguyên kích thước và tọa độ box	Đúng về hệ tọa độ, nhưng phải kiểm tra box còn tương thích vùng ảnh sau mask	Giữ + bổ sung
T1 kiểm 60 ảnh	Không đủ chứng minh 0 điểm thước trên toàn bộ dữ liệu	Sửa
T2 tỷ lệ tâm box trong mask	Chưa đủ để chứng minh không mất defect	Sửa mạnh
T3 0 pixel xanh toàn bộ Hydro	Có thể là tiêu chí quá cứng hoặc không đo đúng mục tiêu	Sửa
T4 không sửa raw	Bắt buộc	Giữ
T5 màu không kém ảnh gốc	Cần định nghĩa metric, fold và ngưỡng	Sửa
Dự phòng tô dải đáy	Có thể dùng cho thử nghiệm có giới hạn, không phải dữ liệu train chuẩn	Giới hạn


3. Phân tích kỹ thuật sâu
3.1. Mask thân cáp và sợi chìa — điểm quan trọng nhất
Quan điểm: giữ cách kết hợp mask theo màu trên Hydro và SAM 3 trên LineVue, nhưng không được coi kết quả mask tự động là ground truth.




















8










Hydro
Mask theo màu xanh là một lợi thế vì nền Hydro có tính đồng nhất. Tuy nhiên, có ba tình huống nguy hiểm:
- Sợi cáp bị ánh sáng xanh phản chiếu, khiến một phần cáp bị nhận nhầm là nền.
- Sợi chìa tách khỏi thân cáp, không còn kết nối pixel với vùng chính.
- Vùng lỗi có màu/độ sáng gần nền hơn vùng cáp bình thường.
Phương án “cộng lại vùng sợi chìa bằng SAM 3 hoặc phần không xanh dính thân cáp” chưa đủ chặt. Nó có thể tạo ra hai loại lỗi:
- False exclusion: sợi lỗi bị tô mất.
- False inclusion: nền hoặc thước bị giữ lại như một phần cáp.
Tôi muốn tách riêng ba mask:
- M_cable_core: thân cáp chính.
- M_strand_extension: các sợi chìa được xác nhận thuộc cáp.
- M_final: hợp của hai vùng sau kiểm tra.
\[
M_{\text{final}} =
M_{\text{cable\_core}} \cup M_{\text{strand\_extension}}
\]

Không nên chỉ dùng phép dilation đơn giản để nối sợi chìa vào thân cáp. Dilation có thể kéo cả nền, thước hoặc vật thể gần cáp vào mask.
LineVue
SAM 3 có thể là lựa chọn phù hợp, nhưng cần chú ý:
- Box prompt “the cable” chỉ là vùng gợi ý, không đảm bảo mask không bỏ sợi chìa.
- Nếu ảnh có nhiều đoạn cáp, vùng chồng lấn hoặc vật thể chạm vào cáp, SAM có thể hợp nhất sai.
- Các đoạn cáp có vùng tối, phản quang hoặc bị che khuất có thể tạo mask không liên tục.
Tôi không phản đối việc dùng SAM 3. Nhưng không được dùng tiêu chí “SAM 3 trả về mask” làm tiêu chí mask đạt.

Cần có bước kiểm tra tối thiểu:
1. Mask có giữ được toàn bộ phần cáp nhìn thấy?
2. Mask có giữ các sợi chìa?
3. Mask có giữ thước hoặc dải xanh không?
4. Mask có bao gồm nền không liên quan?
5. Mask có tạo lỗ hoặc đường cắt bất thường trong thân cáp không?
Đặc biệt, cần kiểm tra các vùng biên nơi cáp tiếp xúc với nền. Đây là vùng có rủi ro cao nhất.

Chỗ có thể đang sai: FID đang coi “ngoài mask” là “nền”. Hai khái niệm này không tương đương. Một pixel ngoài mask có thể là sợi cáp bị phân đoạn thiếu, và khi tô nền thì defect đó bị xóa vĩnh viễn khỏi ảnh dẫn xuất.

3.2. Tô một màu cố định ngoài mask — đúng hướng, nhưng chưa đủ điều kiện khóa
Quan điểm: đồng ý thử đen, xanh đậm/tím và xám 128; không duyệt màu cuối cùng trước EXP.

Tôi muốn nhấn mạnh rằng đây không đơn thuần là chọn màu nào đẹp hơn. Nó là quyết định về phân phối dữ liệu đầu vào của model.

Ba khả năng:
- Đen: tạo tương phản cao, dễ tách nền, nhưng có thể tạo biên nhân tạo rất mạnh.
- Xanh đậm/tím: có thể giảm tương phản với một số artifact, nhưng cần cẩn trọng nếu màu này tương quan với một domain hoặc dấu hiệu defect.
- Xám 128: trung tính hơn về cảm nhận, nhưng có thể tạo một vùng có màu sắc và texture hoàn toàn khác ảnh thực.









Đen










Xanh đậm










Xám 128


Cần đo một vấn đề mà FID chưa đề cập: model có thể học đường viền của mask thay vì defect.

Ví dụ, nếu các lỗi broken strand thường tạo ra phần mask nhô ra, model có thể học hình dạng silhouette hoặc artifact do SAM 3 tạo ra. Điều này không nhất thiết phản ánh khả năng nhận diện defect trên ảnh gốc.

Tôi đề nghị EXP màu phải có ít nhất các chỉ số:
- Metric chung theo detector và cùng split.
- Metric riêng broken strand.
- Số false positives gần biên mask.
- Số dự đoán nằm hoàn toàn ngoài mask.
- Chênh lệch metric giữa các domain.
- Tỷ lệ ảnh có vùng mask bị thiếu hoặc thừa trong audit mẫu.
Đặc biệt, không chỉ so metric chung. Nếu màu làm metric chung tăng nhưng broken strand giảm đáng kể, không thể gọi màu đó là tốt hơn.

Một vấn đề phương pháp học máy: Nếu dùng cùng một detector và cùng fold để chọn màu, detector có thể được chọn theo chính điều kiện màu đó. Đây là phép so sánh có ích cho quyết định engineering, nhưng kết quả màu tốt nhất vẫn cần được xác nhận trên dữ liệu chưa tham gia lựa chọn màu. Không dùng tập gold để chọn màu.

3.3. Có một lỗi kiến trúc cần giải quyết: vòng phụ thuộc Qwen → SAM 3 → chuẩn hóa → Qwen
Đây là P0, không chỉ là chi tiết triển khai.

FID viết:
LineVue: mask SAM 3 (Qwen box "the cable" → SAM 3), kiểm lại.

Nhưng mục tiêu FID lại yêu cầu chuẩn hóa ảnh trước khi VLM chạy.

Nếu Qwen phải nhìn ảnh để tìm box cáp, rồi box đó mới đưa vào SAM 3 để tạo mask, thì Qwen đã phải chạy trên ảnh gốc trước khi có ảnh chuẩn hóa. Đây là một vòng phụ thuộc:
\[
I_{\text{raw}}
\xrightarrow{Qwen}
B_{\text{cable}}
\xrightarrow{SAM3}
M_{\text{cable}}
\xrightarrow{normalize}
I_{\text{normalized}}
\xrightarrow{VLM}
\text{defect regions}
\]

Không nhất thiết phải bỏ thiết kế này. Nhưng phải định nghĩa rõ hai vai trò:
- Bootstrap segmentation: Qwen hoặc công cụ khác chỉ xác định vùng cáp để tạo mask. Đây là ngoại lệ có kiểm soát, được phép dùng ảnh gốc.
- Operational VLM inference: VLM tìm lỗi trên ảnh đã chuẩn hóa, không sử dụng kết quả bootstrap làm kết quả tìm lỗi.
Không được gọi bước bootstrap là “VLM đã chạy sau chuẩn hóa”.

Nếu không muốn Qwen nhìn ảnh gốc ngay cả trong bootstrap, cần thay cách tạo box: dùng text prompt trực tiếp cho SAM 3 nếu phiên bản và API đang dùng hỗ trợ đúng workflow đó, hoặc dùng phương pháp segmentation khác. Phải kiểm tra khả năng thực tế, không giả định API có hỗ trợ.

Yêu cầu bổ sung vào FID:
- Ghi rõ model/tool tạo box bootstrap.
- Ghi rõ ảnh đầu vào bootstrap là raw hay derived.
- Ghi version và hash của box bootstrap.
- Không cho phép output bootstrap trở thành pseudo-label defect.
- Không cho phép ảnh gold bị truy cập để tạo mask nếu quy định cách ly không cho phép.
Một rủi ro vận hành khác: RTX 2060 chỉ có 6 GB VRAM. Nếu Qwen và SAM 3 cùng nằm trên GPU, peak memory có thể khác đáng kể so với benchmark từng model riêng. Nên quy định chạy tuần tự, giải phóng model/cache khi chuyển giai đoạn, trừ khi có benchmark riêng chứng minh chạy đồng thời an toàn.
P0 — phải giải quyết trước khi IMPLEMENTED
3.4. Giữ sợi chìa: cần định nghĩa thế nào là “thuộc cáp”
Tôi đồng ý với mục tiêu giữ sợi chìa, đặc biệt là broken strand. Nhưng câu “phần không xanh dính thân cáp” có thể gây lỗi ở cả hai chiều:
- Một sợi chìa có màu gần xanh có thể bị bỏ.
- Một vùng nền không xanh chạm vào thân cáp có thể được giữ lại.
Không nên dùng riêng điều kiện kết nối pixel để xác định một phần ảnh có thuộc cáp hay không.

Tôi đề nghị có ba trạng thái trong quy trình kiểm tra mask:
Trạng thái	Ý nghĩa	Xử lý
KEEP_CORE	Thân cáp xác định rõ	Giữ
KEEP_EXTENSION	Sợi chìa được xác nhận thuộc cáp	Giữ
UNCERTAIN_BOUNDARY	Không chắc là sợi cáp hay nền/vật thể khác	Không tự động tô; đưa vào kiểm tra

Không cần thêm class lỗi hoặc thuộc tính cho dữ liệu train. Đây là trạng thái nội bộ của pipeline chuẩn hóa.

Không được mặc định mọi vùng nối với thân cáp đều là cáp. Cũng không được mặc định vùng tách rời khỏi thân cáp là nền.

Một điểm nữa: FID cần phân biệt:
- Mask của thân cáp.
- Mask của phần cáp có thể nhìn thấy.
- Mask của vùng cần giữ để không làm mất defect.
Ba mask này có thể không hoàn toàn giống nhau. Đặc biệt, box broken strand có thể chứa phần sợi chìa nằm ngoài silhouette thân cáp bình thường.

Tôi đề nghị kiểm tra mask bằng overlay trên ảnh gốc, không chỉ xem ảnh đã tô nền. Ảnh đã tô có thể trông sạch nhưng che mất lỗi ở biên.
3.5. Viền xanh và cách tô nền: không nên áp dụng quy tắc “0 pixel xanh” quá rộng
Quan điểm: đồng ý loại bỏ viền xanh ngoài cáp, nhưng T3 hiện chưa định nghĩa đúng phạm vi kiểm tra.

Nếu T3 yêu cầu 0 pixel xanh trên toàn bộ ảnh Hydro, có thể vô tình yêu cầu loại bỏ cả pixel xanh thực sự nằm trên bề mặt cáp do phản quang hoặc ánh sáng.

Điều cần kiểm soát là:
- Pixel nền xanh nằm ngoài mask.
- Pixel xanh còn sót ở vùng biên do mask thiếu.
- Pixel xanh bị giữ lại nhầm vì mask mở rộng.
Không nên bắt buộc xóa mọi pixel xanh trong vùng cáp. Mục tiêu là loại bỏ thông tin nền có thể gây leakage, không phải biến đổi màu vật lý của cáp.

Tôi đề xuất viết lại T3 theo hai phép kiểm:
1. background_green_residual: vùng xanh nhận diện được nằm ngoài mask sau chuẩn hóa.
2. cable_color_preservation: mức thay đổi pixel bên trong vùng cáp giữa ảnh gốc và ảnh dẫn xuất.
Phép thứ nhất kiểm tra nền; phép thứ hai bảo đảm không làm biến dạng cáp. Ngưỡng nhận diện xanh phải được định nghĩa bằng thuật toán màu cụ thể từ EXP-013, không chỉ nói “theo luật màu”.

4. Đánh giá các tiêu chí T1–T5
T1 — Hết thước
Cần sửa
Vấn đề: “0 điểm trắng thước ngoài mask trên toàn bộ ảnh; xem mẫu 60 ảnh” đang trộn hai mức kiểm chứng.
- 0 điểm trắng là tiêu chí pixel-level.
- Xem mẫu 60 ảnh là kiểm tra thủ công ở mức image-level.
Nếu chỉ xem 60 ảnh thì không thể khẳng định toàn bộ ảnh không còn thước.

Tôi đề xuất:
Phần kiểm tra	Phạm vi	Tiêu chí
T1a — tự động	100% ảnh Hydro và LineVue được đưa vào pipeline	Chạy detector/luật phát hiện thước và ghi residual
T1b — thủ công	Mẫu có phân tầng theo domain và tình huống	Không còn thước nhìn thấy được trong vùng được kỳ vọng phải che
T1c — lỗi mask	Các ảnh có thước chạm/đè lên cáp	Không làm mất phần cáp hoặc defect tại vùng tiếp xúc

Không nên chỉ kiểm tra thước trắng. Cần kiểm tra các dấu nền khác nếu chúng nằm trong vùng ngoài cáp và có thể tạo shortcut cho model.

Điểm cần làm rõ: Nếu thước chạm vào cáp hoặc nằm đè lên cáp, mask thân cáp có thể giữ một phần thước. FID hiện chưa có cách xử lý trường hợp này. Tô toàn bộ ngoài mask sẽ không giải quyết được vật thể nằm trong mask.
T2 — Không mất lỗi
P0 — tiêu chí hiện tại chưa chứng minh được điều cần chứng minh
Tôi không đồng ý dùng tỷ lệ tâm box nằm trong mask làm bằng chứng chính rằng không mất lỗi.

Ví dụ:
- Tâm box vẫn nằm trong thân cáp.
- Nhưng đầu sợi chìa nằm ngoài mask.
- Khi tô nền, đầu sợi bị xóa.
- Tâm box vẫn nằm trong mask, T2 vẫn đạt.
Vì vậy, T2 có thể đạt trong khi lỗi đã bị cắt mất.

Cần tách ít nhất ba phép đo:

T2a — Box-center retention
\[
R_{\text{center}} =
\frac{\#\text{box có tâm nằm trong vùng giữ}}
{\#\text{box kiểm tra}}
\]

Giữ tiêu chí hiện tại như một chỉ số phụ, nếu muốn.

T2b — Box-area retention
\[
R_{\text{box}} =
\frac{|B \cap M_{\text{final}}|}
{|B|}
\]

Đo tỷ lệ diện tích box được giữ lại. Báo phân phối và tỷ lệ box có coverage thấp, thay vì chỉ báo trung bình.

T2c — Defect visibility retention

Kiểm tra trực quan từng vùng defect có nguy cơ bị mask cắt, đặc biệt là phần sợi chìa và defect nằm sát biên cáp. Đây mới là phép kiểm gần nhất với mục tiêu “không mất lỗi”.

Tôi không đề xuất tự đặt một ngưỡng mới cho T2b khi chưa xem phân phối box. Box gốc có thể chứa nền xung quanh defect, nên coverage 100% không nhất thiết là tiêu chí hợp lý.
Về ngưỡng 99,5% và 98%
Tôi chưa duyệt hai ngưỡng này.

Lý do:
- Chưa biết 180 ảnh được thử thuộc domain nào, có bao nhiêu box và bao nhiêu broken strand.
- 100% và 93,96% được nhắc đến nhưng chưa rõ là chỉ số nào, mẫu số là gì.
- 98% đối với broken strand có thể vẫn cho phép mất một số lỗi quan trọng; số lượng box thực tế quyết định mức rủi ro.
- Nếu mẫu số nhỏ, tỷ lệ phần trăm có thể gây cảm giác chính xác giả.
Ví dụ, 98% trên 50 box là 49 box; trên 500 box là 490 box. Số lỗi bị mất có ý nghĩa rất khác nhau.

Tôi đề nghị không khóa ngưỡng T2 trước khi xác định mẫu số, phân tầng theo class/domain và kiểm tra từng trường hợp thất bại. Với broken strand, nên có danh sách các box bị mask cắt và review từng box, không chỉ dựa trên tỷ lệ tổng.
T3 — Nền thống nhất
Cần sửa
T3 hiện chỉ yêu cầu toàn bộ ảnh Hydro. Trong khi mục tiêu FID nói mọi ảnh, mọi nguồn.

Nếu LineVue cũng phải đi qua cùng bước chuẩn hóa thì phải có tiêu chí tương đương cho LineVue. Không nên yêu cầu “0 pixel xanh” trên LineVue nếu nền của LineVue không phải xanh; nhưng phải kiểm tra đúng artifact cần loại bỏ và tính toàn vẹn của vùng cáp.

Tôi đề xuất:
- Hydro: đo residual màu xanh ngoài mask theo luật EXP-013.
- LineVue: đo residual nền/vật thể ngoài mask theo quy tắc phù hợp với ảnh hiện trường.
- Cả hai: đo bảo toàn pixel trong vùng giữ, đặc biệt vùng biên.
T4 — Không đụng gốc
Giữ nguyên
Tôi đồng ý hoàn toàn với T4.

Nhưng nên kiểm tra hash của toàn bộ file data/raw, không chỉ dựa vào data_table --check. Bảng dữ liệu có thể không phản ánh tất cả file hoặc metadata thay đổi.

Đề xuất:
- Raw mount/read-only hoặc đặt quyền chỉ đọc trong quy trình.
- Lập manifest hash trước khi chạy.
- So sánh hash sau khi chạy.
- Không ghi output vào thư mục raw.
- Nếu có thay đổi hash, dừng pipeline và báo lỗi.
T5 — Chọn màu
Chưa đủ định nghĩa để chốt
Tôi đồng ý so sánh ảnh gốc với ba màu, cùng detector và cùng cấu hình.

Nhưng câu “màu chọn không kém ảnh gốc ở chỉ số chung và broken strand trên cùng thước” chưa có ngưỡng và chưa định nghĩa “không kém”.

Cần chốt:
1. Chỉ số chung là gì? Recall, precision, coverage hay metric khác?
2. Đánh giá trên fold nào?
3. Có sử dụng cùng split và cùng checkpoint không?
4. “Không kém” là bằng nhau tuyệt đối, hay cho phép một biên suy giảm?
5. Có cần kiểm tra độ ổn định trên nhiều seed không?
Đặc biệt, theo nguyên tắc FID-000, Hydro là benchmark phát triển, LineVue GOLD là cổng khách hàng độc lập. Không được chọn màu bằng cách nhìn kết quả trên LineVue GOLD, vì như vậy biến gold thành tập chọn cấu hình. Nếu cần so sánh màu trên LineVue, phải dùng tập development được phép sử dụng và tách biệt với gold.

Cũng không nên gộp Hydro và LineVue thành một chỉ số duy nhất. Màu có thể tốt trên nền xanh Hydro nhưng kém trên ảnh hiện trường LineVue. Phải báo riêng từng domain.

5. S1–S5 và thu gọn khung: đang có vấn đề về ranh giới phạm vi
Đây là một điểm quản trị thiết kế cần sửa ngay.

Tiêu đề FID ghi:
Chuẩn hoá ảnh: che nền ngoài cáp (bắt buộc trước train / VLM) + S1–S5 + thu gọn khung

Nhưng mục 2 lại nói S1, S2, S3, S5 và thu gọn khung thuộc Đợt 2, sau EXP.

Hai cách diễn đạt này tạo ra nguy cơ người triển khai hiểu rằng S1–S5 đã là yêu cầu của FID v0.1.

Tôi đề nghị:
- Đổi tiêu đề thành “Chuẩn hóa ảnh — segmentation vùng cáp và che nền ngoài mask”.
- Ghi rõ FID v0.1 chỉ quản lý Đợt 1.
- S1–S5 và thu gọn khung được ghi là các hạng mục tương lai, chưa được phép triển khai theo FID này.
- Mỗi hạng mục Đợt 2 cần có EXP hoặc FID bổ sung với tiêu chí riêng.
Đặc biệt, không được trộn crop và masking:
- Masking thay đổi pixel, giữ nguyên hệ tọa độ ảnh.
- Crop thay đổi hệ tọa độ và kích thước ảnh.
- Resize thay đổi tỷ lệ tọa độ.
- Rotation cũng làm thay đổi mapping box.
Nếu về sau crop ảnh LineVue, phải có phép biến đổi tọa độ box tương ứng và kiểm tra round-trip:
\[
B_{\text{original}}
\rightarrow B_{\text{crop}}
\rightarrow B_{\text{original}}
\]

FID v0.1 đang yêu cầu giữ tọa độ box, vì vậy crop không được âm thầm đưa vào pipeline Đợt 1.
6. Dẫn xuất và lineage — phần này cần nâng thành hợp đồng dữ liệu
Tôi đồng ý cách tổ chức:

data/derived/<source>_nen_v1/

và nguyên tắc không sao chép nhãn.

Nhưng lineage hiện tại:

anh_goc → sha → mask → mau → phien_ban

chưa đủ để tái tạo chính xác ảnh dẫn xuất.

Tôi đề nghị mỗi ảnh có một record tối thiểu:
Trường	Ý nghĩa
source_image_id	ID ảnh gốc
source_sha256	Hash ảnh gốc
mask_id	ID mask
mask_sha256	Hash mask
mask_method	color / SAM3 / hybrid
mask_model_revision	Phiên bản model hoặc thuật toán
mask_prompt_hash	Hash prompt nếu có
normalization_version	Phiên bản FID/config
background_color	Màu tô thực tế
processor_config_hash	Hash cấu hình xử lý
output_sha256	Hash ảnh dẫn xuất
box_transform	Identity ở Đợt 1
status	PASS / REVIEW / FAIL

Một nguyên tắc quan trọng: không chỉ lưu hash của mask, phải lưu được chính mask và cách tạo mask. Hash chỉ xác nhận nội dung, không tái tạo nội dung.
Vấn đề riêng với gold
Tôi đồng ý ảnh gold dẫn xuất vẫn là gold. Nhưng cần làm rõ quyền truy cập:
- Không dùng gold để lựa chọn màu.
- Không dùng gold để điều chỉnh thuật toán mask.
- Không tạo pseudo-label từ gold.
- Nếu một ảnh gold được chuẩn hóa để đánh giá, phải giữ nguyên lineage từ ảnh gốc đến ảnh đánh giá.
- Người thực hiện normalization không được xem kết quả chấm gold nếu điều đó có thể làm lộ thông tin đánh giá.
Đây là điểm cần liên kết với leakage guard, không chỉ ghi một câu R20 trong FID.

7. Đánh giá rủi ro và các điểm còn thiếu
Rủi ro	Mức	Nhận xét và cách xử lý
Mask bỏ sợi chìa	P0	Bổ sung T2c, review vùng broken strand
Qwen bootstrap chạy trên raw	P0	Định nghĩa ngoại lệ bootstrap và lineage
Mask SAM 3 sai trên LineVue	P0	Có kiểm tra mask và trạng thái REVIEW
T1 kiểm mẫu 60 nhưng tuyên bố toàn bộ	P0	Tự động kiểm toàn bộ, audit thủ công phân tầng
T2 dùng tâm box để chứng minh không mất defect	P0	Thêm box-area retention và defect visibility
T3 yêu cầu 0 pixel xanh quá rộng	P0	Chỉ đo residual nền ngoài mask
Chọn màu trên gold	P0	Cấm; sử dụng development data
Model học đường viền mask	P1	Đo FP gần biên và xác nhận trên dữ liệu độc lập
Thước chạm vào cáp	P1	Quy định xử lý vùng chồng lấn
Ánh xanh hắt lên cáp	P1	Đo preservation vùng cáp, không xóa màu theo luật nền
Chạy SAM 3/Qwen cùng lúc trên 6 GB	P1	Benchmark tuần tự trước
S1–S5 bị triển khai sớm	P0 quản trị	Sửa tiêu đề và ranh giới phạm vi
Crop làm sai tọa độ box	P0 nếu triển khai crop	Tách khỏi Đợt 1


8. Tôi đề xuất sửa bộ tiêu chí đạt thành T1–T7
Không nhất thiết phải tăng nhiều tiêu chí, nhưng phải tách được những vấn đề hiện đang bị gộp.
ID	Tiêu chí đề xuất	Phạm vi	Quyết định
T1	Kiểm tra residual thước/vật thể nền sau mask	Toàn bộ ảnh tự động + audit phân tầng	Sửa
T2	Box-center retention, box-area retention, defect visibility retention	Theo class/domain	Sửa mạnh
T3	Residual nền xanh ngoài mask và các artifact ngoài mask	Hydro + LineVue	Sửa
T4	Hash raw không đổi, không ghi output vào raw	Toàn bộ raw	Giữ
T5	So sánh màu nền trên development data, cùng detector/config/split, báo riêng domain	Hydro + LineVue development	Sửa
T6	Mask quality audit: false exclusion, false inclusion, boundary errors	Mẫu phân tầng	Bổ sung
T7	Lineage đầy đủ và tái tạo được ảnh dẫn xuất	Toàn bộ ảnh dẫn xuất	Bổ sung

T6 — Mask quality audit
Tôi đề nghị không dùng một mẫu ngẫu nhiên đơn thuần.

Mẫu audit phải có các trường hợp:
- Cáp rõ, nền rõ.
- Cáp phản quang hoặc ánh sáng không đồng đều.
- Sợi chìa, đặc biệt broken strand.
- Defect sát biên.
- Cáp chồng lấn hoặc vật thể tiếp xúc cáp.
- Thước nằm gần hoặc chạm cáp.
- Ảnh mờ.
- Mask SAM 3 có nhiều thành phần hoặc lỗ bất thường.
Có thể dùng 60 ảnh làm mẫu audit đầu tiên, nhưng phải chia theo domain và nhóm rủi ro. Không được gọi đó là chứng minh chất lượng của toàn bộ dataset. Tôi ưu tiên một số lượng ảnh có rủi ro cao hơn một mẫu ngẫu nhiên lớn nhưng thiếu tình huống khó.
T7 — Lineage
Một ảnh dẫn xuất chỉ được đưa vào train/VLM khi:
- Có ảnh gốc hợp lệ.
- Có mask và hash mask.
- Có version cấu hình normalization.
- Có hash ảnh đầu ra.
- Không làm thay đổi nhãn gốc.
- Không vi phạm gold isolation.
- Không ở trạng thái REVIEW hoặc FAIL.

9. Vấn đề của phương án dự phòng 3.4
Tôi chỉ duyệt 3.4 như một cơ chế chạy zero-shot tạm thời, không duyệt nó như một phương án chuẩn hóa thay thế.

Tô dải đáy từ hàng 820 trên Hydro có ba giới hạn:
1. Chỉ có tác dụng với một vùng nền ở vị trí cố định.
2. Không xử lý được thước hoặc artifact ở những vị trí khác.
3. Có nguy cơ ảnh hưởng đến thân cáp và box đã được ghi nhận trong EXP-013.
Số liệu 29 ảnh thân cáp + 7 box bị ảnh hưởng là dữ liệu bạn cung cấp từ EXP-013. Tôi không xem đây là lỗi nhỏ.

Tôi đề nghị bổ sung các điều kiện:
- Chỉ chạy trên Hydro.
- Chỉ phục vụ zero-shot thử nghiệm có nhãn điều kiện rõ ràng.
- Không dùng làm dữ liệu train chính thức.
- Không gộp kết quả với ảnh đã chuẩn hóa bằng FID-003.
- Output có tên thư mục và manifest khác biệt, ví dụ hydro_bottom_strip_fallback_v0.
- Không đưa ảnh gold vào fallback nếu chưa có quyền sử dụng rõ ràng.
Nếu zero-shot chỉ nhằm kiểm tra model có chạy được, fallback có thể hữu ích. Nhưng nếu mục đích là đánh giá chất lượng VLM thì vùng nền bị tô có thể làm kết quả không còn đại diện cho input thật.

10. Phán quyết từng câu hỏi Andy cần quyết định
Câu hỏi	Tư vấn của tôi
1. Duyệt tô ngoài mask trên mọi ảnh?	Duyệt có điều kiện. Phải có mask quality gate, xử lý vùng chưa chắc chắn và kiểm tra defect retention.
2. Duyệt T2 99,5% / 98%?	Chưa duyệt. Cần xác định mẫu số, box-area và defect visibility trước.
3. Dự phòng 3.4 cho zero-shot?	Duyệt có giới hạn. Không dùng làm dữ liệu train chuẩn hoặc benchmark chính thức.
4. SAM 3 trên RTX 2060 6 GB?	Cần benchmark thực tế. Chạy tuần tự với Qwen, đo VRAM và thời gian.
5. Ánh xanh hắt lên cáp?	Chưa được giải quyết. Không dùng luật màu nền để xóa pixel bên trong vùng cáp.
6. Nền phẳng có làm detector tệ hơn?	Có rủi ro thực tế. Cần so sánh cùng detector, cùng split, xác nhận độc lập.


11. Đề nghị cấu trúc lại FID-003 trước khi duyệt
Tôi đề nghị không viết lại toàn bộ từ đầu. Giữ các phần tốt, nhưng bổ sung các mục sau:
1. §3.1.1 — Định nghĩa mask và vùng giữ: phân biệt thân cáp, sợi chìa, vùng biên không chắc chắn.
2. §3.1.2 — Bootstrap segmentation: làm rõ Qwen → SAM 3 và ngoại lệ sử dụng ảnh raw.
3. §3.1.3 — Mask quality gate: kiểm tra false exclusion, false inclusion và boundary error.
4. §3.2 — Màu nền: giữ EXP chọn màu, định nghĩa rõ residual ngoài mask và bảo toàn màu trong mask.
5. §3.3 — Lineage: bổ sung mask/config/output hash và trạng thái PASS/REVIEW/FAIL.
6. §4 — T1–T7: thay tiêu chí hiện tại theo bảng đề xuất.
7. §5 — Tests: thêm canary cho sợi chìa, thước chạm cáp, mask bị thiếu, mask thừa, box bị cắt và sai lineage.
8. §6 — Rủi ro: thêm vòng phụ thuộc bootstrap và nguy cơ model học artifact biên mask.
9. §7 — Version: ghi rõ S1–S5 và crop chưa thuộc v0.1.
12. Kết luận chuyên gia
Phán quyết: APPROVE WITH REQUIRED CHANGES
Giữ nguyên quyết định kiến trúc: mọi ảnh cần qua normalization thống nhất trước khi train và VLM inference chính thức.

Chưa cho phép chuyển FID-003 sang IMPLEMENTED/ENFORCED cho đến khi xử lý xong các P0:
- Vòng phụ thuộc Qwen bootstrap → SAM 3.
- Định nghĩa vùng giữ để không cắt sợi chìa.
- T2 phải đo được defect visibility, không chỉ box center.
- T1/T3 phải phân biệt kiểm tra tự động toàn bộ và audit thủ công.
- T5 phải bảo vệ LineVue GOLD khỏi việc lựa chọn màu.
- Sửa ranh giới S1–S5/crop.
- Có lineage tái tạo được cho từng ảnh.

Một nhận định quan trọng: FID-003 không chỉ là một tiện ích xử lý ảnh. Nó là một phép biến đổi dữ liệu đầu vào có thể ảnh hưởng đồng thời đến train, VLM inference, SAM 3 và khả năng đánh giá độc lập. Vì vậy, không nên lấy tiêu chí “ảnh nhìn sạch” làm bằng chứng hoàn thành.

Tôi muốn nhấn mạnh thêm: mục tiêu đúng không phải là xóa sạch mọi thứ ngoài thân cáp bằng mọi giá; mục tiêu là loại bỏ thông tin nền không liên quan mà không xóa thông tin thị giác cần thiết để nhận diện lỗi. Nếu phải lựa chọn giữa một ít nền còn sót và một phần broken strand bị tô mất, trong giai đoạn này phải ưu tiên không làm mất defect, đồng thời đưa vùng không chắc chắn vào kiểm tra thay vì tự động quyết định.

Đó là điều kiện để FID-003 thực sự giảm rủi ro cho AutoLine, thay vì chỉ tạo ra một tập ảnh có vẻ đồng nhất hơn.