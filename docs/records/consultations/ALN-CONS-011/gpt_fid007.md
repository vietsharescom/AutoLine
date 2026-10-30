Đánh giá FID bộ lớp AutoLine
1. Kết luận tổng thể
Chưa nên APPROVE để code ngay
Tôi đánh giá bản FID này đúng hướng và có nền tảng tốt, đặc biệt ở quyết định khóa bộ 7 lớp Hydro trước khi Andy bắt đầu vẽ LineVue. Nó xử lý đúng bài học CA-067: taxonomy, cách vẽ và nguồn cấu hình phải thống nhất trước annotation, không để đến khi train mới phát hiện nhãn không tương thích.

Tuy nhiên, hiện có một số điểm cần sửa trước khi đóng FID. Rủi ro lớn nhất không nằm ở việc thiếu test code, mà nằm ở ranh giới giữa taxonomy Hydro, quy tắc áp dụng trên ảnh LineVue và ngữ nghĩa của nhãn mức. Nếu ba phần này chưa được định nghĩa đủ chặt, một file YAML hoàn hảo vẫn có thể tạo ra một bộ dữ liệu không nhất quán.

Tôi đề xuất trạng thái:
- APPROVE WITH CONDITIONS cho kiến trúc và hướng thiết kế.
- Chưa APPROVE triển khai ALN-043 cho đến khi xử lý các điều kiện P0 bên dưới.
- Chưa cho Andy vẽ ALN-031 trước khi có xác nhận và một vòng kiểm tra khả năng áp dụng quy tắc trên ảnh LineVue thực tế.

2. Những điểm thiết kế tốt cần giữ nguyên
Thành phần	Đánh giá	Lý do
Chốt đúng 7 lớp Hydro	Tốt	Giữ taxonomy nhất quán giữa annotation, train và evaluation
Không thêm other	Tốt, có điều kiện	Tránh làm thay đổi taxonomy; nhưng cần định nghĩa rõ cách xử lý vật thể không thuộc 7 lớp
Không train theo mức	Tốt	Phù hợp quyết định SRS-DATA-003; mức là metadata, không phải class
Một box = một lớp	Tốt	Tránh một box mang nhiều class không rõ ngữ nghĩa
Box theo phần lỗi nhìn thấy	Đúng hướng	Giảm việc box bao cả đoạn cáp
Một nguồn classes duy nhất	Rất tốt	Giảm drift giữa CVAT, train và evaluation
Sinh cấu hình CVAT bằng code	Rất tốt	Tránh sai khác do cấu hình thủ công
Test taxonomy và mức	Cần thiết	Phát hiện thay đổi không được phép
Bảng ảnh mẫu từ Hydro	Rất nên làm	Giảm bất đồng giữa người vẽ và quy tắc bằng chữ

Có một nguyên tắc nên được ghi rõ ngay trong FID:
Taxonomy, annotation policy và evaluation policy là ba lớp khác nhau. Chúng phải tương thích, nhưng không được nhập làm một.

Ví dụ: taxonomy có 7 lớp; annotation policy quyết định vẽ gì trên ảnh LineVue; evaluation policy quyết định box nào được xem là TP/FP/FN. Việc cùng dùng một danh sách lớp không tự động giải quyết được hai chính sách còn lại.

3. Các vấn đề cần sửa trước khi APPROVE
P0-1 — Chưa đủ cơ sở để khẳng định định nghĩa mức Hydro có thể áp dụng trực tiếp trên LineVue
Đây là điểm quan trọng nhất.

FID đang lấy bảng S1 làm chuẩn và yêu cầu Andy gán mức trên ảnh LineVue theo bề rộng một sợi. Nhưng hai nguồn ảnh có đặc điểm khác nhau:
- Hydro: bề rộng sợi đo được khoảng 33 px ở median.
- LineVue: ước lượng trước đó khoảng 72–78 px.
- Hình học, góc nhìn, độ phân giải và cách thể hiện lỗi có thể khác nhau.
Dùng tỷ lệ theo bề rộng sợi thay vì ngưỡng pixel tuyệt đối là quyết định hợp lý. Nhưng điều đó chưa chứng minh rằng các ranh giới mức vẫn có thể được Andy áp dụng ổn định trên LineVue.

Ví dụ:
- bent strand: cong lệch nhỏ hơn hay lớn hơn một bề rộng sợi.
- long scratch: bề rộng vết xước nhỏ hơn hay lớn hơn 1/3 bề rộng sợi.
- deposit: kích thước chất bám nhỏ hơn hay lớn hơn một bề rộng sợi.
Cần xác định chính xác đại lượng nào được đo:
- Bề rộng sợi tham chiếu là bề rộng của sợi gần lỗi nhất, sợi bình thường kế bên hay ước lượng trung bình tại vùng đó?
- Khi sợi bị che khuất, cong, xoắn hoặc biến dạng, lấy vị trí nào làm tham chiếu?
- Nếu ảnh không đủ rõ để đo, Andy được phép chọn mức nào?
Đề xuất sửa:

Thêm vào §3.2 một quy tắc chung:
1. Đo trên chính ảnh đang annotation, không quy đổi pixel từ Hydro.
2. Dùng sợi bình thường gần vùng lỗi nhất làm tham chiếu, nếu quan sát được.
3. Không đo ở vùng sợi bị biến dạng nếu có thể tìm được đoạn sợi bình thường lân cận.
4. Nếu không xác định được bề rộng tham chiếu hoặc không phân biệt được hai mức, không tự suy đoán mức.
5. Ghi nhận trường hợp không thể gán mức theo cơ chế đã thống nhất với FID-002; không tự tạo giá trị mức thứ ba hoặc unknown vào taxonomy nếu chưa được định nghĩa.
Đây là đề xuất cần chuyên gia xác nhận, không phải nội dung đã được chứng minh từ S1.
P0-2 — Quy tắc V2 có thể làm mất thông tin về ảnh không đủ điều kiện phân loại
V2 nói ảnh chỉ có lỗi ngoài 7 lớp được xem là “không lỗi theo chuẩn Hydro”.

Cách diễn đạt này dễ bị hiểu sai thành:
Ảnh không có box = ảnh sạch.

Hai trạng thái này không tương đương:
- Không có lỗi thuộc 7 lớp.
- Có lỗi hoặc bất thường nhưng nằm ngoài phạm vi taxonomy.
- Không thể kết luận vì ảnh mờ, che khuất hoặc không đủ thông tin.
Nếu FID-002 đã có trạng thái nhãn, FID này không nên tự tạo thêm hệ trạng thái. Nhưng cần làm rõ rằng “không có box thuộc 7 lớp” không tự động có nghĩa là “ảnh sạch tuyệt đối”.

Đề xuất sửa câu V2 thành:
Các hiện tượng ngoài 7 lớp không được annotation thành defect box trong taxonomy AutoLine. Ảnh chỉ chứa hiện tượng ngoài phạm vi taxonomy không được tính là có defect thuộc 7 lớp. Việc xác nhận ảnh đó là negative/clean hay cần trạng thái khác tuân theo FID-002.

Điều này giúp tránh đưa ảnh có mold, shadow hoặc corrosion vào tập clean negatives một cách máy móc.
P0-3 — V3 “một box = một lớp” chưa giải quyết đầy đủ trường hợp hai lớp chồng lấn
Ví dụ spaced strand bên trái và welded strand bên phải là hai vùng khác nhau. Hai box là hợp lý.

Nhưng cần có quy tắc cho tình huống:
- Hai lớp cùng xuất hiện trên một vùng vật lý.
- Một vùng lỗi có biểu hiện của hai lớp nhưng không thể tách thành hai vùng.
- Hai box chồng lấn một phần.
- Một lớp là nguyên nhân, lớp còn lại là biểu hiện.
Nếu không quy định, hai annotator có thể tạo hai bộ nhãn khác nhau dù nhìn cùng một ảnh.

Đề xuất:
- Hai vùng lỗi có thể phân biệt: tạo hai box, mỗi box một lớp.
- Hai lớp cùng hiện diện nhưng vùng biểu hiện có thể phân tách: tạo hai box theo phần quan sát được.
- Hai lớp cùng hiện diện trên một vùng không thể phân tách: không tự động tạo hai box trùng nhau. Ghi nhận để xử lý theo quy tắc bất đồng của FID-002 hoặc xin quyết định chuyên gia.
- Không gán hai class cho một box.
Điểm cuối cùng phù hợp V3; ba điểm trước cần được bổ sung.
P0-4 — “Box bao trọn phần lỗi nhìn thấy” chưa đủ cụ thể để đảm bảo tính nhất quán
V4 là đúng hướng nhưng cần quy định thêm:
- Có bao gồm vùng chuyển tiếp giữa lỗi và phần bình thường không?
- Có bao gồm phần bị che khuất hoặc phần suy đoán nằm ngoài vùng quan sát không?
- Nếu lỗi kéo dài qua nhiều khung hình, mỗi khung chỉ vẽ phần nhìn thấy hay suy diễn hình dạng từ khung trước?
- Box có được phép bao gồm một phần sợi bình thường nếu không thể tách ranh giới chính xác?
Đề xuất thêm nguyên tắc:
Box chỉ bao vùng lỗi có thể quan sát và xác định trên ảnh hiện tại. Không nội suy phần bị che khuất, không kéo box sang vùng không quan sát được, và không dùng khung hình khác để mở rộng box của khung hiện tại.

Cần có 5–10 ảnh ví dụ để kiểm tra tính áp dụng trước khi chốt.
P0-5 — V7 đang tham chiếu một thành phần thuộc FID-002 chưa được định nghĩa đủ
V7 nói khi không chắc thì dùng trạng thái “không chắc” của FID-002.

Đây là một phụ thuộc quan trọng. FID này cần chốt được:
- Trạng thái đó áp dụng cho class, box hay toàn ảnh?
- Một ảnh có thể có box đã xác định và đồng thời có một vùng không chắc không?
- Box không chắc có được đưa vào train không?
- Box không chắc có được tính trong evaluation không?
- Người vẽ có được tiếp tục annotation các vùng chắc chắn khác trong ảnh không?
Nếu chưa giải quyết trong FID-002, FID này không nên giả định các câu trả lời.

Đề xuất: V7 chỉ được giữ như một interface reference, ghi rõ FID-002 là nguồn định nghĩa trạng thái. FID bộ lớp chỉ định nghĩa rằng trạng thái bất định không phải là một class Hydro và không được tự thêm vào danh sách 7 lớp.

P0-6 — Chưa tách rõ Hydro ID, AutoLine ID và CVAT label ID
Bảng hiện ghi class_id (Hydro id). Nhưng §3.4 nói YAML có id, rồi sinh cấu hình CVAT.

Đây là một điểm dễ gây lỗi tích hợp: ID trong file Hydro không mặc nhiên là ID nội bộ CVAT, và cũng không nên để code train phụ thuộc vào thứ tự ID mà CVAT tự sinh.

Tôi đề xuất cấu trúc có định danh rõ ràng:
Trường	Ý nghĩa	Quy tắc
autoline_class_id	ID ổn định của AutoLine	Do AutoLine quản lý, không đổi tùy tiện
hydro_class_id	ID lớp gốc trong Hydro	Giữ nguyên 1–7
name	Tên lớp chuẩn	Giữ nguyên chính tả, chữ thường
levels	Các mức hợp lệ	Chỉ các mức thuộc lớp đó
source	Nguồn định nghĩa	ALN-REF-007 / S1
cvat_label_id	ID nội bộ do CVAT tạo	Sinh/ánh xạ khi tạo project, không coi là ID chuẩn

Nếu hiện tại muốn dùng Hydro ID làm AutoLine ID thì vẫn được, nhưng phải ghi rõ đó là quyết định dùng chung ID, không phải ngầm đồng nhất hai hệ thống.
P0-7 — T1/T2 có thể bị bỏ qua trên laptop, khiến CI không còn kiểm tra được nguồn gốc taxonomy
Đoạn:
Test bỏ qua T1 / T2 khi máy không có data/raw/.

có thể hợp lý cho laptop không chứa dữ liệu Hydro, nhưng nguy hiểm nếu CI cũng bỏ qua. Khi đó, YAML vẫn có thể bị sửa tên hoặc mức mà pipeline không phát hiện.

Tôi đề xuất tách kiểm tra thành hai tầng:
1. Contract test — luôn chạy: so YAML với một manifest chuẩn đã khóa trong repository, gồm Hydro ID, tên lớp và tập mức. Manifest phải có nguồn, phiên bản, ngày trích xuất và checksum.
2. Source verification — chạy khi có dữ liệu gốc: so manifest với categories trong cả ba file cable_1/2/3.json.
Như vậy:
- Laptop không có data/raw/ vẫn kiểm tra được hợp đồng.
- CI luôn phát hiện thay đổi taxonomy ngoài ý muốn.
- Khi có dữ liệu Hydro, kiểm tra thêm được tính toàn vẹn với nguồn gốc.
Không nên để việc thiếu dataset làm mất khả năng kiểm tra T1/T2.
P0-8 — “Mức bắt buộc” chưa chắc được đảm bảo chỉ bằng cấu hình CVAT
FID ghi thuộc tính muc kiểu select, bắt buộc chọn. Nhưng tiêu chí T4 hiện chỉ kiểm tra JSON được sinh ra có 7 label và thuộc tính muc bắt buộc.

Có thuộc tính trong cấu hình không đồng nghĩa người vẽ không thể bỏ trống thuộc tính đó. Cần kiểm tra hành vi thực tế của phiên bản CVAT mà AutoLine đang sử dụng: cấu hình select, giá trị mặc định, cách export annotation và cách API thể hiện thuộc tính chưa được gán.

Tôi đề xuất:
- Không mặc định giá trị đầu tiên là mức mặc định cho mọi box.
- Nếu CVAT không cưỡng chế được việc chọn mức, thêm validation sau export: box thiếu muc hoặc có giá trị không hợp lệ thì không được chuyển sang trạng thái annotation hoàn tất.
- Có test cho cả trường hợp thiếu thuộc tính, không chỉ test cấu hình sinh ra.
- Kiểm tra round-trip: tạo cấu hình → import vào CVAT → vẽ thử → export → đọc lại → xác nhận class và muc không bị mất hoặc đổi.
Đây là điều kiện quan trọng vì mục tiêu của FID là ngăn lỗi trước khi Andy vẽ, không chỉ tạo ra một file JSON đúng hình thức.

4. Tối ưu thiết kế từng mục
4.1 §3.1 — Bảng 7 lớp
Nên giữ nguyên 7 lớp, tên lớp và 16 cặp lớp × mức. Không có lý do để mở rộng taxonomy trong FID này.

Tuy nhiên, cần bổ sung một số trường trong bảng dữ liệu chuẩn:
Trường bổ sung	Mục đích
class_id	ID ổn định của lớp AutoLine
hydro_class_id	ID gốc Hydro
name	Tên lớp chuẩn
levels	Danh sách mức hợp lệ
level_definitions	Định nghĩa từng mức
level_measurement_rule	Đại lượng dùng để so sánh
source_ref	Tài liệu/phiên bản nguồn
source_version	Phiên bản dữ liệu định nghĩa

Không nên đưa số lượng box Hydro theo mức thành thuộc tính của taxonomy runtime. Các số 119, 102, 359… là thống kê của snapshot dữ liệu V0, không phải đặc tính cố định của lớp. Nên để trong một báo cáo provenance riêng, có ngày và nguồn đếm.

Một lưu ý nữa: 3.864 box là số lượng box trong dữ liệu Hydro, không phải 3.864 defect độc lập. Không dùng các số này để diễn giải độ phổ biến thực tế của lỗi hoặc độ lớn mẫu độc lập.
4.2 §3.2 — Luật vẽ LineVue
Tôi đề xuất phân chia các luật thành ba nhóm để Andy dễ áp dụng:

Nhóm A — Phạm vi taxonomy
- Vẽ các lỗi thuộc 7 lớp, kể cả mức light.
- Không tạo lớp ngoài 7 lớp.
- Hiện tượng ngoài taxonomy không tự động được xem là ảnh clean.
- Không tự tạo other, unknown hoặc mức mới.
Nhóm B — Box và class
- Một box chỉ mang một class.
- Hai vùng lỗi khác class và phân biệt được thì vẽ hai box.
- Không tạo hai box trùng nhau chỉ vì chưa rõ cách phân loại vùng lỗi.
- Box chỉ bao phần lỗi nhìn thấy trên ảnh hiện tại.
- Không nội suy phần bị che khuất hoặc suy diễn từ frame khác.
Nhóm C — Gán mức
- Mức được xác định trên chính frame đang vẽ.
- Dùng bề rộng sợi làm tham chiếu tương đối, không dùng ngưỡng pixel Hydro.
- Nếu không có tham chiếu đáng tin cậy hoặc không phân biệt được mức, chuyển theo quy trình bất định của FID-002.
- Không tự động suy mức từ frame liền kề hoặc từ mức của cùng một vết ở pass khác.
Cách chia này giúp phân biệt ba câu hỏi mà Andy phải trả lời khi vẽ:
1. Có thuộc taxonomy AutoLine không?
2. Box nào đại diện cho vùng lỗi?
3. Nếu thuộc lớp đó thì mức nào?
4.3 §3.3 — Cấu hình CVAT
Tôi khuyến nghị bổ sung một vòng kiểm tra CVAT thực tế, không chỉ kiểm tra JSON.

Các điểm cần khóa:
- Tên 7 label phải đúng tuyệt đối, bao gồm chữ thường và dấu cách.
- Không thêm label ngoài taxonomy.
- muc là thuộc tính của từng shape/box, không phải tag ảnh.
- aln_checklist vẫn là tag ảnh và không bị chuyển thành label.
- Thuộc tính mã vết và trạng thái nhãn thuộc FID-002; FID bộ lớp không tự định nghĩa lại chúng.
- Không cho phép giá trị mức của lớp này xuất hiện trên lớp khác.
Ví dụ: broken strand không được nhận superficial, vì mức đó không thuộc danh sách của lớp này.
4.4 §3.4 — YAML và module đọc
Tôi đồng ý với quyết định một nguồn cấu hình chuẩn duy nhất. Nhưng nên coi đây là một contract có version, không đơn thuần là một file YAML.

Cấu trúc đề xuất:
schema_version: "1.0"
taxonomy_id: "ALN-HYDRO-7"
taxonomy_version: "1.0"
source:
  reference: "ALN-REF-007"
  source_dataset: "Hydro-Quebec"
  source_snapshot: "2026-10-30"

classes:
  - class_id: 1
    hydro_class_id: 1
    name: "broken strand"
    levels:
      - id: "partial"
        definition: "..."
      - id: "complete"
        definition: "..."
      - id: "extracted"
        definition: "..."


Đây là ví dụ cấu trúc, không phải nội dung YAML cuối cùng; định nghĩa mức phải được lấy nguyên văn hoặc dịch sát theo S1 đã khóa.

classes.py nên có các trách nhiệm:
1. Đọc và validate schema.
2. Kiểm tra đúng 7 lớp.
3. Kiểm tra class ID và tên không trùng.
4. Kiểm tra từng lớp có đúng danh sách mức.
5. Từ chối mức không hợp lệ theo lớp.
6. Sinh cấu hình CVAT.
7. Cung cấp mapping chuẩn cho train và evaluation.
8. Xuất taxonomy version/hash để ghi vào metadata của mỗi experiment.
Một điểm quan trọng: model chỉ dùng 7 class; thuộc tính muc được giữ trong annotation và metadata. Module chuyển đổi dữ liệu phải loại muc khỏi target class của model một cách có chủ đích, không phải vô tình bỏ qua.
4.5 §3.5 — Bảng ảnh tham chiếu
Tôi ủng hộ làm, nhưng không nên chỉ cắt 3 box ngẫu nhiên cho mỗi cặp lớp × mức.
Nên làm trước ALN-031
Tôi đề xuất bộ tham chiếu có 3 thành phần:
- Crop: vùng lỗi đủ lớn để quan sát chi tiết.
- Context: ảnh rộng hơn, cho thấy vị trí lỗi trên sợi/cáp.
- Reference overlay: box chuyên gia và một dấu chỉ vị trí bề rộng sợi tham chiếu nếu xác định được.
Mỗi ô cần ghi:
- Class và mức.
- Cable ID.
- Anomaly ID.
- Pass/frame.
- Hydro box ID hoặc chỉ số truy xuất tương ứng.
- Nguồn và giấy phép.
Đặc biệt, 3 ví dụ không nhất thiết đại diện cho toàn bộ biến thiên của một mức. Nên ưu tiên khác biệt về góc nhìn, kích thước, vị trí và cable, đồng thời tránh chọn ba frame gần như trùng nhau của cùng một anomaly group.

Rủi ro bản quyền cần xử lý trước khi đưa ảnh vào tài liệu nội bộ hoặc phân phối: nội dung được ghi là CC BY-NC-SA 4.0. Đây là giấy phép có điều khoản NonCommercial và ShareAlike. Không nên mặc định việc dùng trong dự án AutoLine có mục đích thương mại là được phép. Cần kiểm tra phạm vi quyền sử dụng, điều kiện ghi công và việc tạo crop/biến thể; nếu mục đích sử dụng có yếu tố thương mại, cần xác nhận quyền hoặc xin phép phù hợp trước khi dùng.

5. Tối ưu tiêu chí đạt và test
T1–T5 hiện tại là nền tảng tốt, nhưng còn thiên về kiểm tra cấu trúc. Mục tiêu thực tế là ngăn lỗi taxonomy và annotation lọt vào dữ liệu trước khi Andy vẽ.

Tôi đề xuất mở rộng như sau:
ID	Tiêu chí tối ưu	Phép kiểm tra	Mức
T1	Có đúng 7 class	So với manifest chuẩn và Hydro source	P0
T2	Có đúng 16 cặp class × level	So tập mức từng class với S1	P0
T3	Không có class ngoài 7	Negative test với other, overheating	P0
T4	CVAT config sinh đúng 7 labels và thuộc tính muc	Kiểm tra cấu hình sinh ra	P0
T5	Không thể hoàn tất annotation với mức thiếu/sai	Kiểm tra CVAT thực tế và export validator	P0
T6	Không có mức sai class	Canary: broken strand + superficial phải bị từ chối	P0
T7	ID Hydro và ID AutoLine có mapping rõ	Test mapping và tính duy nhất	P0
T8	Export/import không làm mất class hoặc mức	Round-trip test	P0
T9	Train/evaluation đọc cùng taxonomy version	Kiểm tra metadata và mapping	P0
T10	Andy xác nhận quy tắc trên ảnh LineVue thực tế	Annotation pilot và ghi nhận bất đồng	P0
T11	Reference images có provenance và quyền sử dụng	Manifest, attribution, license review	P1
T12	Thay đổi taxonomy phải đổi version/hash	Versioning test	P1

Canary test nên bổ sung
Ngoài ba canary hiện tại, cần tối thiểu:
1. Thêm class thứ 8 → lỗi.
2. Đổi deposit thành Deposit → lỗi.
3. Thiếu extracted → lỗi.
4. Thêm mức superficial vào broken strand → lỗi.
5. Gán mức light cho welded strand → lỗi.
6. Trùng class_id → lỗi.
7. Trùng tên class → lỗi.
8. Box không có muc → export validator báo lỗi.
9. Box có muc không hợp lệ → báo lỗi.
10. Taxonomy version khác với version được ghi trong experiment → không cho chạy evaluation mà không có xác nhận tương thích.
Đặc biệt: test không được chỉ kiểm tra YAML. Phải kiểm tra cả đường đi:

YAML → classes.py → CVAT config → CVAT annotation export → dataset loader → training/evaluation mapping.

Nếu chỉ test YAML và JSON sinh ra, ta mới chứng minh được cấu hình đúng, chưa chứng minh được dữ liệu thực tế sẽ được đọc đúng.

6. Các câu hỏi cần Andy xác nhận
Tôi đồng ý với ba câu hỏi ban đầu, nhưng đề xuất bổ sung một câu hỏi thứ tư. Không nên gộp những câu hỏi có ảnh hưởng khác nhau vào một quyết định chung.
Câu 1 — Có bắt buộc chọn mức cho từng box không?
Khuyến nghị: Có
Lý do: mức là thông tin cần lưu từ lúc annotation; nếu để trống rồi quay lại bổ sung sau, sẽ phát sinh chi phí và nguy cơ mất thông tin.

Điều kiện: CVAT hoặc export validator phải thực sự phát hiện mức bị thiếu, không chỉ hiển thị thuộc tính trên giao diện.

Câu 2 — Một vết có hai lớp thì vẽ hai box không?
Khuyến nghị: Có, nếu hai vùng có thể phân biệt
Không tạo hai box trùng nhau khi hai lớp không thể tách biệt trên ảnh. Trường hợp không phân biệt được phải chuyển theo quy trình bất đồng, không tự đoán.

Câu 3 — Có làm bảng ảnh mẫu 48 ô trước khi vẽ không?
Khuyến nghị: Có, sau khi xác nhận quyền sử dụng ảnh
Bộ ảnh tham chiếu cần có crop, context và provenance; ưu tiên khác biệt về cable, pass và góc nhìn, không lấy ba frame gần như giống nhau của cùng một anomaly group.

Câu 4 — Có chấp nhận quy tắc đo mức bằng bề rộng sợi trên ảnh LineVue không?
Cần xác nhận bằng pilot
Đề nghị Andy thử trên một tập ảnh đại diện có các mức khác nhau. Nếu không thể áp dụng ổn định, phải sửa quy tắc trước khi vẽ ALN-031.


7. Quy trình pilot nên thêm trước ALN-031
Tôi không khuyến nghị để Andy bắt đầu ngay trên toàn bộ bộ kiểm. Nên có một vòng pilot nhỏ nhưng được thiết kế để kiểm tra khả năng áp dụng FID.
ALN-030 — Taxonomy & Annotation Rule Pilot
Mục tiêu không phải tạo thêm dữ liệu train, mà kiểm tra xem bộ quy tắc có thể được áp dụng nhất quán trên LineVue hay không.

Đề xuất thực hiện:
1. Chọn một tập ảnh LineVue đại diện, bao gồm ảnh có lỗi rõ, lỗi nhẹ, nhiều lớp cùng xuất hiện, ảnh khó xác định và ảnh không có lỗi thuộc 7 lớp.
2. Andy annotation theo FID dự thảo.
3. Ghi lại mọi trường hợp:
   - Không xác định được class.
   - Không phân biệt được mức.
   - Không xác định được bề rộng sợi tham chiếu.
   - Hai lớp chồng lấn.
   - Không xác định được ranh giới box.
   - Ảnh có hiện tượng ngoài taxonomy.
4. Đối chiếu với chuyên gia hoặc người review thứ hai.
5. Phân loại bất đồng theo nguyên nhân: taxonomy, định nghĩa mức, box geometry, ảnh không đủ thông tin hay quy trình.
6. Sửa FID và test tương ứng trước khi khóa.
Không nên đặt một con số pilot tùy ý rồi tuyên bố đủ đại diện. Kích thước pilot cần bao phủ được các trường hợp khó nêu trên; nếu không có ví dụ cho một tình huống thì tình huống đó vẫn chưa được xác nhận.

Điều kiện qua ALN-030:
- Không còn câu hỏi P0 chưa có quyết định.
- Các trường hợp bất định có cách xử lý thống nhất.
- Andy có thể áp dụng quy tắc mà không phải tự phát minh cách xử lý.
- Bộ test phản ánh các quyết định đã được chốt.
- FID và taxonomy version được khóa trước ALN-031.

8. Rủi ro còn lại sau khi tối ưu
Rủi ro	Mức độ	Biện pháp
Mức Hydro không chuyển giao ổn định sang LineVue	Cao	Pilot trước ALN-031
Ảnh ngoài 7 lớp bị hiểu nhầm là clean	Cao	Tách taxonomy scope khỏi trạng thái ảnh trong FID-002
Box chồng lấn nhiều lớp không có quy tắc	Cao	Thêm quy tắc V3 và canary
CVAT cho phép box thiếu mức	Cao	Export validator và round-trip test
ID Hydro/CVAT/AutoLine bị nhầm	Cao	Mapping ID rõ ràng
Người vẽ hiểu khác nhau về ranh giới box	Trung bình–cao	Reference images và pilot
Ảnh mẫu Hydro không đủ quyền sử dụng	Cao	Xác nhận license trước khi phân phối
Thay đổi YAML làm thay đổi kết quả cũ	Cao	Version/hash trong mọi experiment
Mức bị đưa nhầm thành class khi train	Trung bình–cao	Dataset loader test và kiểm tra target schema


9. Đề xuất thứ tự triển khai tối ưu
1. Bước 1 — Khóa nội dung taxonomy
   
   Xác minh 7 class, 16 cặp mức, ID, tên và định nghĩa S1. Tạo manifest có provenance.
   Có thể thực hiện ngay
2. Bước 2 — Sửa FID bộ lớp
   
   Bổ sung P0-1 đến P0-8, tách rõ taxonomy, annotation policy và evaluation policy.
3. Bước 3 — Andy xác nhận quy tắc
   
   Chốt 4 câu hỏi ở §7 và ghi nhận quyết định. Không để các lựa chọn quan trọng chỉ nằm trong trao đổi miệng.
4. Bước 4 — ALN-030 pilot
   
   Kiểm tra quy tắc trên ảnh LineVue thực tế, ghi lại trường hợp khó và bất đồng.
5. Bước 5 — ALN-043 implementation
   
   Viết YAML, classes.py, CVAT generator, validator và test. Kiểm tra round-trip.
6. Bước 6 — Khóa taxonomy và cấu hình CVAT
   
   Đóng version/hash, lưu cấu hình sinh ra và biên bản xác nhận.
7. Bước 7 — ALN-031
   
   Andy bắt đầu annotation bộ kiểm theo FID đã APPROVED.

Lưu ý về thứ tự: nếu ALN-030 hiện được định nghĩa trong hệ thống là bước chọn ảnh bộ kiểm hoặc chốt nhãn bộ kiểm, thì không được thay đổi phạm vi của ALN-030 chỉ để đưa pilot vào. Có thể tạo một task con riêng, hoặc một hoạt động pilot trước ALN-030. Cần giữ đúng ranh giới đã được phê duyệt của FID-002.

10. Quyết định cuối cùng tôi đề xuất
Nội dung	Quyết định
7 lớp Hydro	Giữ nguyên
16 cặp lớp × mức S1	Giữ nguyên
Train và chấm theo class, không theo mức	Giữ nguyên
Lưu mức trong annotation	Giữ nguyên
Bắt buộc chọn mức	Đồng ý có điều kiện
Một box = một class	Giữ nguyên
Hai lớp có vùng riêng biệt → hai box	Giữ nguyên, bổ sung trường hợp chồng lấn
Không vẽ ngoài 7 lớp	Giữ nguyên, sửa cách diễn giải clean
Mức đo theo bề rộng sợi LineVue	Giữ nguyên nguyên tắc, cần pilot xác nhận
CVAT config sinh bằng code	Giữ nguyên, bổ sung round-trip test
YAML là nguồn cấu hình chuẩn	Giữ nguyên, thêm manifest/version/hash
48 ảnh mẫu Hydro	Nên làm, sau license review và kiểm tra tính đại diện
Cho Andy bắt đầu ALN-031 ngay	Chưa

Kết luận: FID có kiến trúc đúng và nên được giữ làm nền tảng cho taxonomy AutoLine. Nhưng chưa nên APPROVE triển khai chỉ dựa trên T1–T5 hiện tại. Tôi sẽ yêu cầu xử lý trước ba nhóm vấn đề: (1) định nghĩa mức có áp dụng được trên LineVue hay không, (2) ranh giới giữa defect ngoài taxonomy và ảnh clean, (3) tính cưỡng chế của thuộc tính mức trên CVAT. Sau đó chạy pilot, khóa version và mới bắt đầu vẽ bộ kiểm.

Điều quan trọng nhất: đừng để ALN-043 chỉ tạo ra một cấu hình đúng về mặt kỹ thuật nhưng chưa chứng minh được Andy có thể annotation đúng và nhất quán theo cấu hình đó.