Tư vấn ALN-FID-007 v1.0 — Bộ lớp AutoLine
Giữ nguyên 7 lớp Hydro
 Cần khóa thêm một số điểm trước khi Andy vẽ Gold


Kết luận chính của tôi: không nên thêm lớp thứ 8, không nên tách mức thành class, và không nên thay taxonomy 7 lớp đã được Andy duyệt. Hướng thiết kế của FID-007 đúng: taxonomy, annotation policy và scoring policy tách riêng; mức S1 được giữ ở nhãn chuẩn nhưng không đưa vào target detection; bất định được quản lý riêng, không biến thành lớp mới.

Tuy nhiên, cần phân biệt hai câu hỏi:
- Bộ 7 lớp có phù hợp để làm taxonomy AutoLine không? Có, nên giữ.
- FID-007 đã đủ rõ để một người vẽ LineVue Gold mà không phải tự phát minh quy tắc chưa? Chưa thể kết luận. Có một số điểm còn mơ hồ về ranh giới giữa lớp, cách đo mức, vùng bất định và nguồn cấu hình chuẩn.
Tôi đánh giá tài liệu theo ba mức: điều đã chốt nên bảo toàn; điều cần khóa trước ALN-031; điều phải để pilot xác nhận, không tự nâng thành định nghĩa chuyên gia.

1. Quyết định về taxonomy: giữ nguyên 7 lớp
ID	Class	Số mức	Đánh giá
1	broken strand	3	Giữ
2	welded strand	3	Giữ
3	bent strand	2	Giữ
4	long scratch	2	Giữ
5	crushed	2	Giữ
6	spaced strand	2	Giữ
7	deposit	2	Giữ

Tổng: 7 lớp, 16 cặp lớp × mức, 3.864 box Hydro có mức theo số liệu V0 trong FID-007.

Tôi ủng hộ các quyết định sau:
1. Không thêm other, overheating, mold, shadow, discolouration.
2. Không biến mức light thành một class riêng.
3. Không dùng mức làm target detection.
4. Không đồng nhất các giá trị mức cùng chữ giữa hai lớp. Ví dụ partial của broken strand không phải partial của welded strand.
5. Không sử dụng ID nội bộ CVAT như ID chuẩn.
6. Không sao chép logic phân lớp từ LVL v1.5.
Lý do: AutoLine cần một không gian class ổn định cho train và scoring. Nếu tách mức thành class, số class tăng, dữ liệu vốn đã ít ở một số nhóm lại bị phân mảnh, và kết quả detection sẽ không còn cùng ý nghĩa với quyết định SRS-DATA-003.

Một lưu ý về số liệu: 3.864 là số box, không phải 3.864 lỗi độc lập. 193 nhóm là đơn vị nhóm lỗi Hydro; 236 là số cặp (nhóm, lớp). Khi báo cáo support, phải giữ đúng ba đơn vị này.

2. P0 — các điểm phải khóa trước khi Andy vẽ Gold
P0.1 — Nguồn cấu hình chuẩn đang có nguy cơ thành hai nguồn sự thật
FID-007 vừa nói:
- configs/taxonomy/hydro7_manifest.yaml là manifest khóa trong repo.
- configs/projects/autoline.project.yaml là nguồn duy nhất cho CVAT, train, chấm, báo cáo.
Nếu cả hai file đều chứa đầy đủ 7 lớp và 16 mức, chúng có thể lệch nhau sau một lần sửa. Khi đó CVAT đọc một định nghĩa, train đọc một định nghĩa khác, nhưng cả hai vẫn có thể qua test riêng.

Khuyến nghị: chọn một nguồn canonical duy nhất.

Tôi nghiêng về:
- hydro7_manifest.yaml: nguồn chuẩn có version, định nghĩa class, mức, S1, provenance và hash.
- autoline.project.yaml: chỉ tham chiếu taxonomy_id, taxonomy_version, manifest_sha256 và các cấu hình project khác; không sao chép lại danh sách class/mức.
Nếu Andy muốn project.yaml làm canonical thì làm ngược lại: manifest là artifact được sinh ra và khóa từ project config. Nhưng không được để cả hai cùng có quyền định nghĩa.

Đây là P0 vì mục tiêu của FID-007 chính là một bộ lớp duy nhất.
P0.2 — Ranh giới broken strand và welded strand chưa đủ để người vẽ phân biệt trong trường hợp khó
Đây là điểm chuyên môn tôi quan tâm nhất.

Theo định nghĩa S1 trong tài liệu:
- broken strand / extracted: sợi đứt, một phần thò ra ngoài cáp.
- welded strand / deep: một sợi bị đứt rời do nóng chảy.
Hai mô tả có vùng giao nhau về hình ảnh: đều có thể thấy sợi bị đứt hoặc biến dạng, nhưng nguyên nhân/hiện tượng được mô tả khác nhau.

D2 đã đúng khi yêu cầu rà kỹ welded trong vùng spaced/broken. Tuy nhiên, D2 hiện mới là cảnh báo phải chú ý, chưa phải quy tắc quyết định.

Không nên tự đặt thứ tự ưu tiên kiểu:
- thấy sợi thò ra → luôn broken;
- thấy vùng nóng chảy → luôn welded;
- hoặc một hiện tượng chỉ được có một class.
Những quy tắc đó cần được xác nhận từ ảnh chuyên gia và pilot, không được suy diễn từ tên class.

Khuyến nghị thêm một bảng phân xử tình huống vào ALN-044:
Tình huống quan sát	Cách xử lý
Sợi đứt, có dấu hiệu nóng chảy nhận diện được	Pilot xác nhận broken, welded hay hai vùng riêng
Sợi đứt và thò ra nhưng không thấy dấu hiệu nóng chảy	Không tự suy ra welded
Vùng spaced có một phần biểu hiện welded tách được	Áp dụng B2, hai box nếu vùng biểu hiện thực sự phân biệt
Không phân biệt được lớp tại vùng đó	D1, bất định cấp vùng
Ảnh mờ, không đủ chi tiết để quyết định	Không đoán lớp

Bảng này không thay thế định nghĩa Hydro. Nó giúp Andy không phải tự sáng tạo luật trong lúc vẽ.
P0.3 — B3 “hai lớp cùng vùng không tách được” phải được xem là luật tạm, không phải chân lý từ số liệu IoU
FID-007 có số liệu:
- 342 cặp box khác lớp cùng mã vết chồng nhau;
- 0 cặp có IoU ≥ 0,5;
- 330 cặp dưới 0,3;
- 12 cặp từ 0,3 đến 0,5.
Số liệu đó hỗ trợ nhận định rằng các box chuyên gia phần lớn không chồng nhiều về hình học. Nhưng nó không chứng minh rằng hai lớp không thể cùng tồn tại trên một vùng ảnh.

Tôi đồng ý giữ B3 như luật tạm:
- vùng biểu hiện phân biệt được → hai box;
- vùng không phân biệt được → bất định;
- không vẽ hai box gần trùng chỉ để thể hiện hai class.
Nhưng phải thêm hai điều:
1. Pilot phải ghi riêng số trường hợp B3 thực sự gặp, không chỉ ghi số lượng box.
2. Nếu chưa gặp tình huống đủ rõ để xác nhận, ghi chưa xác nhận; không được coi B3 đã được kiểm chứng.
Đừng dùng IoU 0,5 làm ngưỡng quyết định B3. IoU là chỉ số hình học, không phải tiêu chuẩn phân loại hiện tượng.
P0.4 — C4 đo bề rộng sợi cần có quy trình thao tác cụ thể
Tôi đồng ý với C3: không dùng thước pixel Hydro để áp lên LineVue.

C4 cũng có hướng đúng: đo sợi bình thường gần vùng lỗi, vuông góc với trục sợi, ưu tiên cùng mặt phẳng và cùng vùng ảnh.

Nhưng “đoạn sợi bình thường gần nhất” vẫn có thể tạo ra nhiều cách đo khác nhau khi:
- sợi bị nghiêng hoặc xoắn;
- sợi bị che;
- có nhiều sợi nằm ở các mặt phẳng khác nhau;
- ảnh có phối cảnh hoặc biến dạng;
- không xác định được trục sợi tại vùng tham chiếu.
Tôi đề nghị bổ sung quy trình thao tác ngắn:
1. Xác định vùng lỗi.
2. Tìm đoạn sợi bình thường gần nhất có thể quan sát rõ.
3. Xác định trục sợi tại đoạn tham chiếu.
4. Đo vuông góc trục sợi.
5. Lưu ảnh tham chiếu và vị trí đo khi mức cần so với ngưỡng.
6. Nếu không có đoạn đo đáng tin cậy, dùng khong_do_duoc.
Không lấy trung bình nhiều sợi. Không dùng một kích thước pixel cố định cho toàn video.

Cần pilot kiểm tra riêng: hai lần đo độc lập trên cùng ảnh có thường dẫn tới cùng quyết định mức hay không. Nếu khác nhau, ghi nguyên nhân là do chọn sợi tham chiếu, hướng đo, ảnh thiếu thông tin hay ranh giới S1.
P0.5 — Luật mức C5 đúng, nhưng phải khóa cách xử lý trường hợp bằng ngưỡng
Tôi đánh giá cao quyết định không tự sửa S1 từ </> thành ≤/≥.

Cách xử lý dung_ranh_gioi là hợp lý: đo được nhưng đúng ngưỡng thì không ép thành một mức.

Cần bảo đảm ba lý do không bị trộn:
- khong_do_duoc: không có phép đo đáng tin cậy.
- dung_ranh_gioi: đo được, kết quả nằm đúng ranh giới.
- dinh_tinh_khong_ro: định nghĩa mức không thể phân biệt bằng phép đo.
Đồng thời, muc của box bất định không được tự động gán mức đầu tiên. Không được để CVAT hoặc converter điền mặc định.
P0.6 — Hợp đồng D1 phải được khóa xuyên suốt FID-002 và FID-000
D1 là một quyết định kiến trúc quan trọng, không phải chỉ là cách ghi chú của người vẽ.

Tôi đồng ý với sáu điểm:
- bất định ở cấp vùng;
- vùng chắc chắn cùng ảnh vẫn được vẽ;
- vùng bất định vẫn export;
- bất định không vào train;
- không có class chắc chắn;
- lý do bất định được mã hóa riêng.
Nhưng điểm thứ sáu về scoring đang để mở: “FID-000 / FID-002 quyết định”.

Đây là chỗ phải xử lý trước khi Gold được vẽ. Nếu không, cùng một vùng bất định có thể bị coi là FP trong một pipeline và bị loại khỏi scoring trong pipeline khác.

Đề nghị: FID-002 phải xác định schema và cách lưu vùng bất định; FID-000 phải quy định rõ vùng đó tác động đến matching, FP/FN và mẫu số ra sao. Không được mặc định vùng bất định là vùng sạch, cũng không được mặc định box dự đoán trên đó là FP.

Cần test trường hợp một ảnh có:
- một box chắc chắn;
- một vùng bất định;
- một vùng không thuộc taxonomy.
Loader, train và scorer phải giữ được sự phân biệt này.

P0.7 — Validator phải phân biệt box chắc chắn và vùng bất định
Có một xung đột nhỏ nhưng rất dễ gây lỗi dữ liệu giữa §3.2 D1 và §3.3:
- D1 yêu cầu box bất định được export nhưng không có class chắc chắn.
- T5 lại yêu cầu box thiếu muc phải bị chặn.
- T5 còn yêu cầu không cho muc = __chua_chon__.
Nếu validator không phân biệt loại annotation, nó có thể từ chối chính những vùng bất định mà D1 yêu cầu phải lưu.

Tôi đề nghị schema phân biệt tối thiểu:
Loại annotation	Class	muc	Trạng thái
Box chắc chắn	Một trong 7 class	Bắt buộc, đúng tập mức của class	Được xem xét đưa vào train
Vùng bất định	Không có class chắc chắn	Không có mức chắc chắn	Export, loại khỏi train
Annotation chưa hoàn tất	Có thể đã chọn class	Thiếu hoặc chưa chọn mức	Validator chặn hoàn tất

Vùng bất định cần có uncertainty_reason theo D1. Không nên dùng một class giả hoặc một giá trị mức giả để lách schema.

Đây là điểm cần đồng bộ với FID-002 trước khi tạo CVAT project chính thức.
P0.8 — Phải phân biệt taxonomy_version và annotation_policy_version ở mọi artifact
Quyết định tách hai version là đúng.

Ví dụ:
- Thay đổi tên class hoặc danh sách mức hợp lệ → thay taxonomy_version.
- Giữ nguyên 7 class nhưng sửa B3, C4, B5 hoặc D1 → thay annotation_policy_version.
- Thay cả hai → tăng cả hai.
Không được chỉ tăng một version chung rồi làm mất khả năng truy vết. Cũng không được sửa luật vẽ cũ mà vẫn giữ annotation policy version cũ.

T12a nên được kiểm tra trên cả ba cấp:
1. CVAT project/task.
2. Export annotation.
3. Dataset manifest sau khi đọc export.
Nếu metadata chỉ có ở CVAT project nhưng mất khi export, dữ liệu sau này không còn chứng minh được nó được vẽ theo phiên bản nào.

3. P1 — các điểm nên hoàn thiện để taxonomy thực sự dùng được lâu dài
P1.1 — Bảng ảnh mẫu 51 ô cần bảo đảm đa dạng theo nhóm độc lập, không chỉ đủ số lượng
Cấu trúc 16 cặp lớp × mức × 3 ví dụ, cộng 3 ví dụ welded đi kèm lớp khác, là hợp lý cho tài liệu hướng dẫn.

Nhưng cần phân biệt:
- 3 box;
- 3 frame;
- 3 nhóm lỗi độc lập;
- 3 cáp hoặc 3 lượt khác nhau.
Ba box lấy từ cùng một nhóm lỗi không tạo ra ba ví dụ độc lập về hình thái.

Vì vậy, tôi đề nghị đổi ưu tiên chọn mẫu thành:
1. Khác source_group_id trước.
2. Khác cáp và lượt tiếp theo.
3. Khác video nếu có thể.
4. Không lấy các frame gần nhau của cùng nhóm để lấp đủ số ô.
Nếu một mức hiếm không có đủ 3 nhóm độc lập, giữ LIMITED hoặc INSUFFICIENT. Không cố tìm đủ 3 ví dụ bằng cách lấy nhiều frame của cùng một vết.

Điểm này đặc biệt quan trọng với bent / important, vì tài liệu đã ghi nhận chỉ có 16 box V0. 16 box không có nghĩa là 16 nhóm độc lập.
P1.2 — Phải giữ ranh giới giữa tài liệu hướng dẫn cho người và anchor cho model
FID-007 đã làm đúng khi quy định bảng REF-011 chỉ dùng cho người đọc khi vẽ Gold LineVue.

Tôi muốn giữ nghiêm ranh giới đó:
- Người vẽ có thể tham khảo ảnh Hydro từ bảng mẫu.
- VLM/model không được tự động dùng cùng toàn bộ bảng đó làm prompt, class card hay anchor.
- Anchor cho Hydro phải theo outer fold và chỉ lấy từ phía train.
- Anchor khi chấm LineVue Gold không được lấy từ hai video Gold hoặc ảnh dẫn xuất của chúng.
- Mỗi anchor phải truy được về ảnh nguồn, video, transformation và hash.
Có một điểm cần làm rõ trong trường permitted_use: bảng mẫu có thể chứa các giá trị human_reference, model_anchor, training, nhưng quyền sử dụng không nên được hiểu là tự động chuyển từ artifact này sang artifact khác. Tôi đề nghị mỗi anchor có manifest sử dụng riêng, không suy ra quyền dùng model chỉ vì ảnh đã nằm trong REF-011.
P1.3 — Giấy phép Hydro cần được tách khỏi quyết định kỹ thuật về anchor
FID-007 ghi CC BY-NC-SA 4.0, dùng nội bộ làm tài liệu hướng dẫn vẽ, không phát hành ra ngoài; model use và giao khách cần kiểm riêng.

Đây là giới hạn phải giữ nguyên. Quyết định nội bộ QĐ 3/QĐ 8 không tự mở rộng quyền từ chủ sở hữu dữ liệu.

Tôi không thể xác nhận quyền pháp lý từ nội dung FID này. Về thiết kế hệ thống, nên có trạng thái quyền sử dụng riêng cho:
- human reference;
- internal model development;
- model anchor/prompt;
- customer delivery;
- external distribution.
Chưa có xác nhận quyền cho mục đích nào thì không đánh dấu mục đích đó là được phép. Đặc biệt, không nên để một trường permitted_use: model_anchor được hiểu là giấy phép đã được xử lý.
P1.4 — Bài kiểm 20 box đo mức độ hiểu quy tắc, không đo năng lực annotation hoàn chỉnh
T10 được thiết kế đúng khi:
- chọn 20 box ngẫu nhiên có phân tầng theo lớp;
- không trùng 51 ô mẫu;
- che class và mức;
- Andy tự gán;
- class agreement là chỉ báo chính, mức agreement là tham khảo.
Nhưng 20 box không thể chứng minh Andy đã phân loại chính xác trên toàn bộ phân bố LineVue. Đặc biệt, bài kiểm Hydro không chứng minh khả năng áp dụng luật trên dây, nền và cỡ sợi khác của LineVue.

Tôi đề nghị báo cáo thêm:
- kết quả theo từng lớp;
- lỗi nhầm class;
- lỗi nhầm mức;
- trường hợp không đủ thông tin;
- trường hợp cần bất định nhưng người vẽ đã đoán.
Không tạo một điểm tổng hợp để chứng nhận người vẽ. T10 là công cụ tìm chỗ câu chữ chưa rõ, đúng như FID đã quy định.
P1.5 — Pilot LineVue phải đo được sự nhất quán của cả quyết định và hình học
T11 đã có vòng vẽ lại sau ít nhất một ngày. Đây là cách tốt để phát hiện luật khiến chính người vẽ thay đổi quyết định.

Tôi đề nghị biên bản T11 ghi riêng bốn loại thay đổi:
Thành phần	So sánh
Class	Có đổi class không?
Mức	Có đổi mức hoặc chuyển sang bất định không?
Số box	Có thêm, bỏ, tách hoặc gộp box không?
Hình học	Box có dịch chuyển, mở rộng hoặc thu hẹp đáng kể không?

Cũng nên phân loại nguyên nhân thay đổi theo các nhóm đã nêu trong FID:
- taxonomy;
- định nghĩa mức;
- hình học box;
- ảnh thiếu thông tin;
- quy trình.
Không đặt ngưỡng pass/fail mới khi QĐ37 đã nói không đặt ngưỡng. Và không gọi kết quả này là inter-annotator agreement: vẫn chỉ có một người vẽ.
P1.6 — B4 phải được giữ tách biệt với luật matching của FID-000
Tôi đồng ý B4: cùng class, cùng vết không tự động gộp thành một box; hai vùng rời nhau rõ trên frame hiện tại thì vẽ riêng.

Điều này tương thích với FID-000:
- matching một-một;
- không tự gộp box;
- một prediction không được dùng để match nhiều GT;
- coverage đo mức bao phủ box.
Nhưng phải giữ một phân biệt trong báo cáo:

Group-class recall không phải là frame-level recall hay box-level coverage.

Một group-class pair có thể được tính là đã phát hiện nếu chỉ một frame có một prediction đúng, trong khi những box khác của cùng nhóm vẫn bị bỏ sót. Vì vậy, B4 làm cho việc giữ box-level coverage trong FID-000 càng quan trọng.

Không được dùng kết quả group recall để tuyên bố model đã phát hiện đầy đủ mọi biểu hiện rời của cùng một lỗi.
P1.7 — Mức phải được giữ ở dữ liệu chuẩn, không biến mất trong quá trình chuyển dữ liệu
Tôi ủng hộ thiết kế bốn tầng:
1. Nguồn annotation: giữ mức.
2. Bản ghi chuẩn: giữ mức và provenance.
3. Target model: bỏ mức có chủ đích.
4. Bản ghi chấm: giữ mức để phân tích.
Nhưng phải kiểm tra bộ chuyển dữ liệu không chỉ bằng việc target không có muc. Nó còn phải chứng minh:
- dữ liệu chuẩn vẫn có muc;
- class mapping vẫn chính xác;
- mức sai class bị từ chối;
- bản ghi báo cáo không mất mức;
- không tự gán mức mặc định;
- box bất định không bị biến thành box chắc chắn khi chuyển đổi.
Đây là nơi nên có canary riêng cho từng tầng, không chỉ một test tổng hợp.
P1.8 — Cần kiểm tra việc dùng muc trong FID-001
FID-007 nói muc được giữ để báo cáo và phân tầng khi chia. Trong khi FID-001 đã chốt mức lỗi chỉ báo cáo, không làm mục tiêu chia fold.

Hai tài liệu cần thống nhất cách hiểu:
- Nếu muc chỉ dùng để báo cáo phân bố theo fold: không có xung đột.
- Nếu muc ảnh hưởng objective hoặc repair của thuật toán S1: phải sửa vì trái với QĐ26(5), trừ khi Andy đã duyệt một quyết định mới.
Tôi khuyến nghị muc là metadata phục vụ audit và báo cáo; không làm objective tối ưu split. Nếu cần kiểm tra cân bằng mức, chỉ báo cáo chênh lệch sau khi chia, không âm thầm thay assignment đã khóa.

4. Những điểm cần đối chiếu với các FID khác
FID	Điểm cần thống nhất với FID-007
FID-000 v0.5	Class-only matching; không đưa muc vào điều kiện TP/FP/FN; xử lý vùng bất định và vùng ngoài taxonomy phải rõ
FID-001 v1.2	muc không được âm thầm trở thành objective tối ưu split; group/class counts không được nhầm với số box
FID-002	Phải triển khai đúng D1: vùng bất định cấp box, có lý do, export được, không vào train
FID-003 v1.1	Annotation, class mapping và provenance phải được giữ khi tạo ảnh dẫn xuất; không để preprocessing làm mất vùng lỗi
FID-005 v1.2	GT chuẩn giữ muc; model target bỏ muc; scoring/reporting vẫn truy được mức và annotation policy
FID-006 / FID-013	Anchor và ảnh dẫn xuất phải kế thừa lineage, role và quyền sử dụng; không tự khai báo là dữ liệu train hợp lệ

Có một giới hạn trong lần review này: tôi chưa có nguyên văn S1 và các ảnh nguồn REF-009/REF-011 để đối chiếu chuyên môn từng định nghĩa. Vì vậy, tôi đánh giá được tính nhất quán của hợp đồng FID-007 và những chỗ có nguy cơ khiến người vẽ hiểu khác nhau, nhưng không xác nhận bản dịch S1 là chính xác tuyệt đối so với tài liệu chuyên gia Hydro-Québec.
5. Thứ tự công việc tôi khuyến nghị
Không cần làm lại FID-007 từ đầu. Tôi đề nghị triển khai theo thứ tự sau:
Thứ tự	Công việc	Đầu ra cần có
1	Chọn một nguồn taxonomy canonical	Manifest và project config không còn hai nguồn định nghĩa
2	Hoàn thiện schema annotation chắc chắn/bất định	FID-002 tương thích D1 và validator
3	Khóa các tình huống phân biệt class khó	Bảng tình huống broken/welded/spaced và các trường hợp B3
4	Viết quy trình đo C4/C5	Hướng dẫn thao tác mức trên ảnh LineVue
5	Sinh REF-011	51 ô, có kiểm tra đa dạng theo nhóm và quyền sử dụng
6	Làm T10	Biên bản bài kiểm 20 box
7	Chạy ALN-044	Pilot 20–30 ảnh và vòng vẽ lại
8	Sửa annotation policy nếu pilot phát hiện lỗi	Version mới, test mới, không sửa âm thầm
9	Chạy T8/T12a	Round-trip CVAT, xác minh class, mức, version và hash
10	Mới bắt đầu ALN-031	Vẽ bộ kiểm LineVue theo taxonomy và policy đã khóa

6. Quyết định tư vấn
ALN-FID-007 v1.0 — GIỮ TAXONOMY, HOÀN THIỆN ANNOTATION POLICY TRƯỚC GOLD
Taxonomy 7 lớp
Giữ nguyên

16 cặp lớp × mức S1
Giữ nguyên

Box một lớp, mức theo frame
Giữ nguyên

B2/B3, C4 và D1
Cần pilot/khóa giao diện

CVAT round-trip và version/hash
Phải xác minh

LineVue Gold
Chưa bắt đầu vẽ


Ba điều tôi muốn Andy đặc biệt giữ vững:
1. Không vì khó phân biệt mà thêm class other hoặc biến mức thành class.
2. Không vì muốn dữ liệu sạch mà ép mọi vùng chưa rõ thành một trong bảy lớp.
3. Không vì đã duyệt FID mà mặc định người vẽ có thể áp dụng chính xác luật trên LineVue.
Bài học CA-067 rất đáng giữ: chi phí lớn không nằm ở việc thêm vài dòng code, mà nằm ở việc phát hiện taxonomy hoặc luật vẽ không đủ rõ sau khi đã có hàng trăm annotation.

Bước tiếp theo tôi có thể làm là lập bản cross-check chi tiết FID-007 ↔ FID-002 ↔ FID-000, chỉ ra từng trường dữ liệu và quy tắc nào phải thống nhất trước khi tạo CVAT project chính thức.