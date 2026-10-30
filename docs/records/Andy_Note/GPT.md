Phản biện tư vấn bộ lớp Hydro 7 — FID taxonomy và luật vẽ
APPROVE WITH REQUIRED CHANGES
Nhận định chung: Đây là một bản tư vấn có cấu trúc tốt, và quan trọng hơn, đã xử lý đúng một sai lầm kiến trúc từng xuất hiện ở LVL: không để taxonomy, luật vẽ và luật chấm trộn vào nhau.

Tôi ủng hộ hướng một taxonomy 7 lớp có phiên bản, một nguồn cấu hình, sinh CVAT bằng code, validator sau export và pilot trước ALN-031.

Tuy nhiên, có một điểm cần phân biệt ngay:
- Chốt được taxonomy Hydro 7 lớp không đồng nghĩa đã chứng minh taxonomy áp dụng tốt trên LineVue.
- Andy hiểu bảng S1 trên Hydro không đồng nghĩa Andy có thể áp dụng nhất quán luật vẽ trên ảnh LineVue.
- CVAT export đúng cấu hình không đồng nghĩa nhãn thực tế đã đúng về mặt chuyên môn.
Vì vậy, tôi đồng ý với mục tiêu, nhưng chưa đồng ý đánh dấu FID DONE chỉ dựa trên T1–T11 như hiện tại. Có một số tiêu chí cần chỉnh để không tạo ra bằng chứng đạt giả.

1. Điểm mạnh: ba chính sách đã được tách đúng
Chính sách	Phạm vi	Nơi chịu trách nhiệm
Taxonomy	7 lớp và tập mức hợp lệ của từng lớp	FID này
Annotation policy	Vẽ gì, box thế nào, gán mức ra sao trên ảnh	FID này
Evaluation policy	TP, FP, FN, matching, group recall, coverage, precision	FID-000

Đây là ranh giới cần giữ.

Ví dụ, hiện tượng mold, shadow, discolouration không thuộc 7 lớp không có nghĩa ảnh đó là clean. Đó là phân biệt đúng giữa phạm vi taxonomy và trạng thái ảnh.

Tương tự, một vùng có hai lớp không nhất thiết tạo hai box trùng nhau. Luật B2/B3 đã cố gắng phân biệt trường hợp có thể tách vùng biểu hiện và trường hợp không thể tách.

Tôi đề nghị giữ nguyên kiến trúc này, không đưa trạng thái bất định hoặc mã vết xuyên khung vào taxonomy.
2. P0 — Những điểm phải sửa trước khi APPROVE
P0-1. C3–C5 chưa chứng minh được thước đo mức có thể chuyển từ Hydro sang LineVue
Đây là rủi ro chuyên môn lớn nhất.

C3 quy định đo theo bề rộng một sợi trên ảnh đang vẽ. C4 chọn sợi bình thường gần vùng lỗi nhất. C5 yêu cầu không đoán nếu không có sợi tham chiếu hoặc không phân biệt được mức.

Hướng này hợp lý hơn việc dùng một ngưỡng pixel cố định từ Hydro. Nhưng vẫn còn một câu hỏi chưa được giải quyết:

Bề rộng sợi nhìn thấy trên LineVue có đại diện đúng cho thước đo mà chuyên gia Hydro dùng trong S1 không?

Ví dụ:
- Ảnh có phối cảnh khiến sợi ở gần và xa có bề rộng khác nhau.
- Sợi bình thường gần vùng lỗi bị che hoặc bị biến dạng.
- Cáp bị xoay, sợi bị nghiêng.
- Vết xước có hướng không vuông góc với sợi.
- Vùng lỗi kéo dài qua nhiều sợi với bề rộng không đồng nhất.
Nếu không có quy tắc đo trong các trường hợp này, hai người có thể cùng hiểu C3–C4 nhưng vẫn chọn sợi tham chiếu khác nhau.

Đề nghị: bổ sung quy tắc thao tác đo:
1. Chọn đoạn sợi bình thường gần nhất có thể quan sát rõ.
2. Đo bề rộng vuông góc với trục sợi, không đo theo chiều dài sợi.
3. Nếu có nhiều sợi tham chiếu khả dụng, ưu tiên sợi cùng mặt phẳng và cùng vùng ảnh với lỗi.
4. Không lấy trung bình nhiều sợi nếu chưa có quy định chuyên gia.
5. Nếu không thể xác định một tham chiếu đáng tin cậy, chuyển bất định theo FID-002.
Quan trọng: đây là đề xuất để pilot, không phải định nghĩa chuyên gia Hydro đã được xác nhận. Cần ghi đúng trạng thái bằng chứng.
P0-2. Ranh giới mức có dấu < và > nhưng chưa xử lý trường hợp bằng ngưỡng
Bảng S1 hiện dùng:
- Bent: nhỏ hơn / lớn hơn một bề rộng sợi.
- Long scratch: nhỏ hơn / lớn hơn 1/3 bề rộng sợi.
- Crushed: nhỏ hơn / lớn hơn một bề rộng sợi.
- Deposit: nhỏ hơn / lớn hơn một bề rộng sợi.
Nhưng trường hợp bằng đúng ngưỡng thì sao?

Ví dụ:
\[
w_{\text{scratch}} = \frac{1}{3}w_{\text{strand}}
\]

Không có mức nào được xác định theo câu chữ hiện tại.

Tôi không đề nghị tự sửa S1 thành ≤ hoặc ≥, vì đó là thay đổi định nghĩa chuyên gia. Cần đưa vào danh sách câu hỏi cần xác nhận hoặc quy định cách xử lý biên bằng cơ chế bất định.

Tương tự, phải phân biệt:
- Không đo được vì ảnh không rõ.
- Đo được nhưng nằm đúng ranh giới.
- Hai mức có định nghĩa định tính chứ không phải ngưỡng hình học.
Ba trường hợp này không nên dùng chung một lý do bất định.
P0-3. B3 dùng thống kê IoU để hỗ trợ luật vẽ là chưa đủ
Dữ liệu hiện tại:
- 342 cặp box khác lớp cùng mã vết chồng nhau.
- 330 cặp IoU dưới 0,3.
- 12 cặp IoU từ 0,3 đến 0,5.
- 0 cặp IoU từ 0,5 trở lên.
Đây là bằng chứng hữu ích cho thấy chuyên gia Hydro thường không vẽ hai box gần trùng nhau.

Nhưng nó không chứng minh rằng hai lớp không thể cùng biểu hiện trên một vùng không tách được.

Vì sao?

IoU đo hình học của hai box, không đo khả năng phân biệt hai hiện tượng. Hai box có thể chồng một phần lớn nhưng vẫn đại diện cho hai biểu hiện có thể phân biệt. Ngược lại, hai box có IoU thấp vẫn có thể cùng mô tả một vùng biểu hiện không thể phân loại riêng.

Do đó:
- B2: hai vùng phân biệt được → hai box, có thể chồng một phần. Giữ.
- B3: cùng một vùng không tách được → không tạo hai box gần trùng. Giữ về nguyên tắc.
- Nhưng căn cứ xác nhận B3 phải là quy tắc chuyên môn và ví dụ được chuyên gia duyệt, không phải chỉ là phân bố IoU.
Cần đưa ít nhất một ví dụ thực tế cho từng tình huống:
- Hai lớp tách được.
- Hai lớp chồng một phần nhưng vẫn tách được.
- Hai lớp không thể phân biệt riêng.
- Một hiện tượng chỉ giống lớp thứ hai nhưng không đủ căn cứ vẽ lớp đó.
Nếu chưa có ví dụ cuối cùng, B3 cần ghi là quy tắc tạm chờ xác nhận trong pilot.
P0-4. B4 “cùng lớp, cùng vết, một ảnh = một box” cần làm rõ cách xác định một vết
Luật này có thể tạo ra sự không nhất quán khi một ảnh có hai vùng lỗi cùng lớp.

Ví dụ:
- Hai đoạn broken strand cách nhau một đoạn sợi bình thường.
- Hai vùng deposit rời nhau nhưng cùng thuộc một khu vực cáp.
- Một vết kéo dài nhưng có đoạn bị che.
Câu “chỉ tách khi phần lỗi rời nhau rõ (khoảng hở thấy được)” là đúng hướng, nhưng cần nói rõ khoảng hở phải là:
- Khoảng hở có thể quan sát được trên ảnh hiện tại.
- Không phải khoảng hở suy ra từ frame trước/sau.
- Không được gộp hai vùng rời nhau chỉ vì chúng cùng anomaly ID.
Tôi đề nghị bổ sung:
Cùng lớp và cùng vết không tự động đồng nghĩa một box. Một box bao một vùng biểu hiện liên tục có thể quan sát được trên ảnh hiện tại. Tách box khi hai vùng biểu hiện rời nhau rõ trên ảnh hiện tại. Không dùng mã vết xuyên khung để gộp các vùng hình học rời nhau.

Cũng cần ghi rõ: luật này là luật vẽ, còn việc một hoặc nhiều box được matching thế nào vẫn do FID-000.
P0-5. D1 phụ thuộc FID-002 nhưng chưa có hợp đồng đủ rõ giữa hai FID
D1 nói không chắc lớp/mức/có lỗi thì không đoán, chuyển FID-002. Đây là đúng.

Nhưng cần tránh tình trạng FID này yêu cầu dùng bất định mà FID-002 chưa quy định được cách trả kết quả.

Cần thống nhất tối thiểu:
- Bất định ở cấp ảnh hay cấp vùng/box?
- Một ảnh có vùng chắc chắn và vùng bất định thì có được vẽ vùng chắc chắn không?
- Box bất định có được export không?
- Bất định có vào train không?
- Bất định có được tính trong tập đánh giá không?
- Lý do bất định là không chắc lớp, không chắc mức, không đủ quan sát hay không chắc có lỗi?
FID taxonomy không cần trả lời toàn bộ, nhưng phải có interface contract với FID-002. Nếu chưa có, T11 không thể tuyên bố đã giải quyết mọi tình huống bất định.
P0-6. T11 chưa đo được tính nhất quán của Andy
Mục tiêu của dự án nêu rõ:
chứng minh Andy áp dụng nhất quán được.

Nhưng T11 hiện là một người vẽ khoảng 20–30 ảnh, Claude đối chiếu với bảng mẫu và luật. Cách làm này hữu ích để tìm câu hỏi và lỗi diễn giải, nhưng chưa đủ để chứng minh tính nhất quán.

Nó đo được:
- Andy có hiểu luật không.
- Có tình huống nào không biết xử lý không.
- Luật có đủ rõ để thực hiện không.
- Có lỗi thao tác nào cần sửa không.
Nó chưa đo được:
- Andy có lặp lại quyết định giống nhau khi gặp ảnh tương tự không.
- Andy có nhất quán giữa các lớp và mức không.
- Người thứ hai có đồng ý với Andy không.
Đề nghị thêm một vòng kiểm tra lặp lại nhỏ:
- Chọn một tập ảnh pilot cố định.
- Andy thực hiện lần đầu.
- Sau một khoảng thời gian, đưa lại một phần ảnh đã xáo trộn, không hiển thị kết quả cũ.
- So sánh lớp, mức, số box và vùng box.
- Ghi nguyên nhân bất đồng.
Đây là đo intra-annotator consistency, không phải inter-annotator agreement. Không cần biến nó thành cổng thống kê lớn, nhưng cần có để hỗ trợ mục tiêu “Andy áp dụng nhất quán”.

3. Các vấn đề P1 — chưa nhất thiết chặn hướng thiết kế, nhưng phải xử lý trước khi dùng rộng
P1-1. Manifest phải khoá cả nội dung định nghĩa, không chỉ tên lớp và danh sách mức
§3.4 đang làm đúng khi có hydro7_manifest.yaml, hash khối categories và taxonomy_version.

Nhưng một taxonomy có thể giữ nguyên 7 tên lớp và 16 cặp mức mà vẫn thay đổi ý nghĩa do sửa định nghĩa hoặc dịch thuật.

Tôi đề nghị manifest có tối thiểu:
- taxonomy_id, taxonomy_version, schema_version.
- class_id, hydro_class_id, name.
- Danh sách mức hợp lệ theo lớp.
- Định nghĩa gốc S1 và bản dịch được duyệt.
- Nguồn, phiên bản/ngày nguồn, hash dữ liệu categories.
- Hash toàn bộ nội dung manifest.
- Lịch sử thay đổi và lý do thay đổi.
Không nên chỉ hash categories rồi coi đó là hash của taxonomy. Hai thứ có mục đích khác nhau:
- Hash categories: chứng minh cấu trúc nhãn Hydro nguồn không đổi.
- Hash manifest: chứng minh cấu hình AutoLine, bao gồm định nghĩa và quy tắc đã duyệt, không đổi.
Cũng cần phân biệt taxonomy_version với phiên bản luật vẽ. Nếu sau này thay B4 hoặc C4 mà không đổi 7 lớp và 16 mức, taxonomy có thể vẫn giữ phiên bản cũ, nhưng annotation policy phải có phiên bản mới. Nếu không tách, rất khó truy nguyên một bộ nhãn được tạo theo luật vẽ nào.
P1-2. Cần xác định rõ mức bị loại khỏi target ở từng tầng dữ liệu
Quyết định train và chấm theo lớp, không theo mức, là hợp lý theo SRS-DATA-003.

Nhưng câu:
Bộ chuyển dữ liệu bỏ muc khỏi target có chủ đích.

cần được triển khai và kiểm chứng cụ thể hơn.

Phải phân biệt:
1. Annotation source: vẫn lưu muc cho từng shape.
2. Canonical annotation record: giữ class_id, muc, source ID và provenance.
3. Model target: chỉ có class và geometry, không có muc.
4. Evaluation record: luật chấm FID-000 dùng class và geometry; mức được giữ để phân tích theo mức nếu cần.
Canary T10 hiện kiểm tra bộ chuyển dữ liệu không đưa muc vào target. Nhưng cần kiểm tra thêm trường hợp:
- muc bị mất khỏi dữ liệu gốc.
- muc sai lớp.
- muc hợp lệ nhưng khác nhau giữa các frame.
- Pipeline tạo target đúng nhưng metadata báo cáo bị mất.
Tôi đề nghị test theo hướng không làm mất thông tin gốc trong quá trình chuyển đổi: bỏ mức khỏi target không đồng nghĩa xoá mức khỏi dữ liệu chuẩn.
P1-3. T9 — 51 ô mẫu không đồng nghĩa 51 ví dụ độc lập hoặc đủ đại diện
Cấu trúc 16 cặp lớp-mức × 3 ví dụ cộng 3 ví dụ welded đi kèm là một khởi đầu tốt.

Nhưng phải kiểm tra tính đa dạng thực sự:
- Khác nhóm vết, không chỉ khác frame.
- Khác video/cáp/pass nếu dữ liệu cho phép.
- Không chọn nhiều box từ cùng một nhóm rồi gọi là ba ví dụ.
- Không để một mức chỉ có một kiểu hình ảnh điển hình.
- Có ví dụ biên hoặc khó, không chỉ ví dụ rõ ràng.
Đặc biệt, bent strand / important chỉ có 16 box nguồn theo số liệu V0. Có thể chọn được 3 box, nhưng không có nghĩa đã có đủ đa dạng để đại diện định nghĩa mức này.

Nên bổ sung hai trường cho từng ô:
- diversity_status: ADEQUATE, LIMITED, INSUFFICIENT.
- selection_reason: lý do chọn ví dụ.
Nếu không đủ ví dụ khác nhóm, phải ghi thiếu bằng chứng thay vì lấy nhiều frame gần nhau.

Một điểm quan trọng khác: bảng mẫu có quyền được người vẽ xem, nhưng không tự động có quyền dùng làm anchor cho VLM. Việc tách hai audience ở §3.5 là đúng. Tuy nhiên, nếu dùng cho VLM theo fold, cần kiểm soát cả ảnh crop và ảnh biến đổi từ ảnh gốc; chỉ kiểm hash ảnh gốc là chưa đủ.
P1-4. Giấy phép CC BY-NC-SA 4.0 cần được kiểm tra theo mục đích sử dụng thực tế
Tôi không kết luận việc dùng nội bộ hiện tại là vi phạm. Nhưng câu:
dùng nội bộ làm tài liệu hướng dẫn vẽ nằm trong phạm vi đã duyệt

chưa tự chứng minh quyền sử dụng cho mọi hoạt động sau này.

Cần tách:
- Xem ảnh để đào tạo người gán nhãn nội bộ.
- Lưu crop/overlay trong repository.
- Dùng ảnh làm prompt hoặc anchor cho VLM.
- Dùng ảnh trong train/evaluation.
- Phát hành tài liệu hoặc sản phẩm ra ngoài.
CC BY-NC-SA có điều kiện NonCommercial và ShareAlike. Một quyết định nội bộ không tự động thay thế quyền của chủ sở hữu hoặc mở rộng giấy phép. Nếu phạm vi sử dụng có liên quan hoạt động thương mại, cần kiểm tra văn bản cấp quyền riêng hoặc xác nhận pháp lý.

Khuyến nghị: đưa trường permitted_use vào bảng ảnh mẫu, ví dụ human_reference, internal_documentation, model_anchor, training, external_distribution. Không cho phép một ảnh tự động chuyển từ audience người sang audience model chỉ vì đã được đưa vào REF-011.
P1-5. T10 — bài kiểm 20 box có giá trị chẩn đoán, không phải chứng minh năng lực
Tôi đồng ý với Copilot/GPT rằng bài kiểm Hydro giúp phát hiện Andy hiểu sai taxonomy hay không.

Nhưng khoảng 3 box/lớp không đủ để đánh giá độ nhất quán theo mức. Đặc biệt, 16 cặp lớp-mức không thể được bao phủ đầy đủ bằng 20 box.

T10 không nên được diễn giải thành “Andy đã đạt chuẩn annotation”. Nó chỉ cho biết:
- Những định nghĩa nào Andy hiểu ngay.
- Những lớp nào có nhầm lẫn.
- Những mức nào cần xem lại.
- Những câu chữ nào trong FID chưa đủ rõ.
Tôi đề nghị giữ T10 là bài kiểm hiểu định nghĩa, không đặt ngưỡng đạt/trượt. Nếu lớp lệch từ 2/3 box trở lên thì xem lại, nhưng cũng nên ghi nhận một lỗi đơn lẻ có mức độ nghiêm trọng cao, không chỉ đợi đến hai lỗi.

Và vì box được chọn ngẫu nhiên, cần lưu seed, danh sách box, cách phân tầng và xác nhận rằng 20 box không trùng 51 ô mẫu.
P1-6. T11 — Claude không thể thay thế chuyên gia thứ hai
Cách làm hiện tại là Andy vẽ, Claude đối chiếu với bảng mẫu Hydro và luật. Điều này có thể hỗ trợ phát hiện bất nhất giữa hành động và văn bản, nhưng không tạo ra một phép đo độc lập về độ đúng chuyên môn.

Cần tránh ba cách diễn đạt:
- “Claude xác nhận nhãn đúng.”
- “Đã có kiểm tra độc lập.”
- “Đã chứng minh đồng thuận.”
Thay bằng:
Claude hỗ trợ rà soát tính nhất quán giữa nhãn Andy tạo ra, luật vẽ đã duyệt và các ví dụ tham chiếu. Đây không phải đánh giá chuyên gia độc lập.

Tôi cũng ủng hộ vòng vẽ lặp lại một phần ảnh. Đây là cách rẻ để đo mức ổn định nội tại của Andy. Nên lưu:
- Hai lần annotation với ID riêng.
- Thứ tự ảnh được xáo trộn.
- Khoảng thời gian giữa hai lần.
- So sánh class, level, số box và hình học box.
- Nguyên nhân thay đổi quyết định.
Không cần đặt ngưỡng thống kê lớn ngay từ đầu. Mục đích là tìm luật chưa rõ trước ALN-031.

4. Hai vấn đề kiến trúc cần đặc biệt lưu ý
4.1. T12 không nên hoàn toàn không chặn ALN-031
Tôi không phản đối việc để phần tích hợp RUN_INFO.json hoàn chỉnh cùng ALN-040/N7.

Nhưng nếu ALN-031 bắt đầu tạo bộ kiểm trước khi taxonomy version/hash được ghi vào artifact annotation, dự án có thể gặp tình huống:
- Có bộ nhãn đã vẽ.
- Không biết bộ nhãn được tạo theo manifest nào.
- Sau đó taxonomy hoặc luật vẽ thay đổi.
- Không thể xác định cần vẽ lại phần nào.
Vì vậy nên tách T12 thành hai mức:
Thành phần	Mức ưu tiên
Ghi taxonomy version + manifest hash vào metadata của CVAT project/task và export	P0 trước ALN-031
Ghi taxonomy version + hash vào RUN_INFO.json mọi lượt chạy	P1, có thể hoàn thiện cùng ALN-040

Nói cách khác, không cần chờ toàn bộ nền tảng run logging, nhưng không được tạo annotation gold không có taxonomy provenance.
4.2. Một nguồn cấu hình không có nghĩa mọi tầng đều dùng cùng một biểu diễn
configs/projects/autoline.project.yaml làm nguồn duy nhất là quyết định tốt. Tuy nhiên, CVAT, model training, evaluator và báo cáo có các schema khác nhau.

Không nên cố dùng nguyên một cấu trúc YAML làm input trực tiếp cho mọi hệ thống. Nên có một chuẩn canonical và các adapter:
hydro7_manifest.yaml
        |
        v
autoline.project.yaml
        |
        v
src/autoline/classes.py
        |
        +---- CVAT adapter
        |
        +---- annotation validator
        |
        +---- train target adapter
        |
        +---- evaluation adapter
        |
        +---- report adapter


Mỗi adapter phải giữ được taxonomy version/hash. Khi một adapter không thể biểu diễn đầy đủ thông tin, phải báo lỗi hoặc lưu metadata tương ứng, không được tự ý bỏ thông tin.

Điều này đặc biệt quan trọng với muc: CVAT lưu theo shape, train bỏ khỏi target, báo cáo vẫn cần truy xuất được.
5. Đánh giá từng tiêu chí T1–T12
Tôi đề nghị phân loại lại mức độ chặn như sau:
Tiêu chí	Đánh giá	Quyết định
T1 — 7 lớp, ID, tên, nguồn	Đúng hướng	P0, giữ
T2 — 16 cặp lớp-mức	Đúng hướng	P0, giữ
T3 — Không lớp ngoài taxonomy	Đúng hướng	P0, giữ
T4 — Cấu hình CVAT	Cần kiểm tra cả cấu hình và project thực tế	P0, giữ
T5 — Validator thiếu/sai mức	Rất quan trọng	P0, giữ
T6 — Mức sai lớp bị từ chối	Rất quan trọng	P0, giữ
T7 — Mapping ID	Đúng hướng	P0, giữ
T8 — CVAT round-trip	Cần kiểm trên CVAT thật	P0, giữ
T9 — Bảng mẫu 51 ô	Cần kiểm provenance, tính đa dạng, quyền sử dụng	P0, giữ
T10 — Bài kiểm 20 box	Chỉ là kiểm tra chẩn đoán	P0 về việc hoàn thành, không phải cổng năng lực
T11 — Pilot LineVue	Cần thêm kiểm tra lặp lại và giới hạn kết luận	P0, giữ
T12 — Version/hash	Phải tách metadata annotation và run logging	P0 một phần, P1 một phần

Một điểm tôi muốn nhấn mạnh: P0 không có nghĩa là mọi tiêu chí đều cần một ngưỡng thống kê. T10 có thể là tiêu chí bắt buộc phải thực hiện nhưng không có ngưỡng đạt/trượt. T11 có thể là tiêu chí phải xử lý hết các câu hỏi P0, chứ không phải yêu cầu một tỷ lệ đồng thuận tùy ý.
6. Đề nghị chỉnh lại T11 — cổng quan trọng nhất trước ALN-031
Tôi sẽ chia T11 thành bốn kết quả độc lập:
Kết quả	Bằng chứng
T11a — Luật áp dụng được	Andy hoàn thành annotation pilot mà không phải tự phát minh luật
T11b — Luật đủ rõ	Mọi câu hỏi P0 được giải quyết hoặc chuyển có chủ đích sang FID-002
T11c — Nhất quán nội tại	Kết quả vòng annotation lặp lại được so sánh và giải thích
T11d — Phạm vi LineVue	Các tình huống được pilot có kết luận; tình huống chưa xuất hiện được ghi rõ chưa xác nhận

Một số tình huống bắt buộc cần xuất hiện trong pilot:
- Lỗi rõ và lỗi nhẹ.
- Hai lớp cùng xuất hiện nhưng tách được.
- Hai lớp cùng vùng nhưng không tách được.
- Một lớp có nhiều vùng rời nhau.
- Không xác định được sợi tham chiếu.
- Mức nằm gần ranh giới.
- Hiện tượng ngoài taxonomy.
- Ảnh mờ hoặc thiếu thông tin.
- Một vùng chắc chắn và một vùng bất định trong cùng ảnh.
Nếu 20–30 ảnh không bao phủ đủ các tình huống này, không cần cố tăng số ảnh để đủ số lượng. Có thể bổ sung ảnh có chủ đích từ các video không thuộc gold, nhưng phải ghi rõ đây là mẫu tình huống bổ sung, không phải mẫu ngẫu nhiên đại diện cho LineVue.

Điều kiện quan trọng: Pilot không được dùng new_inspection_09 và new_inspection_14, cũng không dùng ảnh dẫn xuất từ hai video này.
7. Bộ lớp đề nghị sau chỉnh sửa
Tôi đề nghị giữ nguyên quyết định taxonomy cốt lõi:
ALN-HYDRO-7
Giữ 7 lớp

1. broken strand	partial · complete · extracted
2. welded strand	superficial · partial · deep
3. bent strand	light · important
4. long scratch	light · important
5. crushed	light · important
6. spaced strand	light · important
7. deposit	light · important


16 cặp lớp-mức

Train và chấm theo lớp; giữ mức ở annotation và metadata để báo cáo, phân tầng.

Không nên thay đổi 7 lớp hoặc tự điều chỉnh định nghĩa S1 trong FID này. Các điểm chưa rõ về ranh giới mức cần được ghi thành câu hỏi cần xác nhận, không tự sửa định nghĩa chuyên gia.
8. Kết luận và thứ tự công việc
Đồng ý hướng thiết kế
 Chưa APPROVE FID DONE


Tôi đề nghị xử lý theo thứ tự:
1. Chốt interface với FID-002: bất định cấp ảnh/vùng, box chắc chắn trong ảnh có vùng bất định, và xử lý mức không xác định.
2. Sửa luật C3–C5: thao tác chọn sợi tham chiếu, đo vuông góc, trường hợp ngưỡng bằng và không đủ căn cứ.
3. Sửa B3/B4: không dùng IoU làm bằng chứng duy nhất; làm rõ một vùng liên tục và các vùng rời nhau.
4. Hoàn thiện manifest: hash toàn bộ taxonomy, phiên bản luật vẽ riêng, metadata provenance cho CVAT task/export.
5. Sinh và rà bảng mẫu: 51 ô, kiểm tra tính đa dạng và phạm vi giấy phép.
6. T10: Andy làm bài kiểm Hydro, ghi lỗi hiểu định nghĩa.
7. T11 / ALN-044: pilot LineVue, thêm vòng annotation lặp lại.
8. Sau khi xử lý hết câu hỏi P0: duyệt FID taxonomy trước ALN-031.
Ba câu hỏi tôi muốn Andy xác nhận trước khi khoá
1. Mức ở đúng ranh giới </> của S1: có chấp nhận chuyển sang bất định nếu không có quy tắc chuyên gia rõ ràng không?
2. Metadata taxonomy: có đồng ý bắt buộc ghi version + manifest hash ngay trên CVAT project/task và export, trước ALN-031 không?
3. Pilot lặp lại: có đồng ý Andy vẽ lại một phần ảnh sau một khoảng thời gian để kiểm tra tính nhất quán nội tại không?
Kết luận chuyên môn của tôi: phần taxonomy 7 lớp đã đủ cơ sở để giữ làm ứng viên chuẩn. Phần cần chứng minh thêm không phải là “Hydro có 7 lớp hay không”, mà là luật vẽ và luật gán mức có chuyển giao được sang LineVue mà không buộc Andy phải tự diễn giải mỗi lần gặp một trường hợp khó hay không.

Đây mới là điều kiện thực sự quyết định liệu ALN-031 có tránh được một lần lặp lại bài học CA-067 hay không.