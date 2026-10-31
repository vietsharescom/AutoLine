Đánh giá chuyên sâu ALN-FID-006 v0.2 — “Cảnh sát bắt mọi người tuân luật”
APPROVE WITH REQUIRED CHANGES
 Safety-critical — P0


Kết luận: Tôi đồng ý với kiến trúc cốt lõi của FID-006: kho dự án có cô lập, GOLD chỉ có một đường đọc, và đặc biệt là code train chỉ được nhận GatePass, không nhận đường dẫn dữ liệu tự do.

Đây là FID có vai trò khác FID-005:
- FID-005 xây thước đo và kiểm tra nguồn gốc: kết quả được tính đúng không, dữ liệu/artefact có truy được không?
- FID-006 thực thi luật sử dụng dữ liệu: ai được đọc GOLD, dữ liệu nào được vào train, fold nào bị cấm, dẫn xuất có mang theo lệnh cấm của nguồn không, và có đường nào đi vòng qua guard không?
Tôi muốn nhấn mạnh một điều: “cảnh sát” không thể chỉ đứng ở cổng chính. Nó phải kiểm soát mọi lối vào, mọi bản sao, mọi dẫn xuất và mọi hành động có thể làm thay đổi trạng thái tin cậy.

FID-006 v0.2 đã nhận diện đúng ba lỗ hổng H1–H3, nhưng còn một số điểm có thể khiến guard báo PASS trong khi dữ liệu thực tế vẫn vi phạm. Đặc biệt, GatePass không tự động bảo đảm an toàn nếu có thể giả mạo, tái sử dụng, hoặc bị code train bỏ qua.

Tôi sẽ đánh giá theo mức độ nguy hiểm, không theo thứ tự module.

1. Kiến trúc tổng thể: đúng hướng, nhưng phải khóa ranh giới trách nhiệm
Mô hình thực thi đề xuất
Nguồn dữ liệu / manifest / artefact

Ảnh gốc · ảnh dẫn xuất · nhãn · checkpoint · split lock


Leak Guard — kiểm tra luật

Nguồn gốc · hash nội dung · GOLD ancestry · fold · usage · provenance · policy


Train Gate — cấp quyền có giới hạn
GatePass
Chỉ cấp khi toàn bộ điều kiện bắt buộc PASS


Training entry point

Chỉ tiêu thụ tập dữ liệu đã được GatePass cho phép


GOLD — đường đọc riêng

gold.read_for_scoring() → preflight → access log → scoring campaign

Không cho train, tuning, prompt selection hoặc preprocessing selection.


Tôi muốn tách rõ 4 trách nhiệm:
Thành phần	Trách nhiệm	Không được làm
project	Xác nhận cấu hình dự án hợp lệ	Tự cấp quyền train
store	Cô lập dữ liệu, artefact, trạng thái và log	Tạo đường đọc GOLD thay thế
gold	Kiểm soát truy cập GOLD, freeze, provenance và access log	Trở thành một API đọc dữ liệu tổng quát
leak_guard	Kiểm tra vi phạm các luật leakage	Tự tạo quyền train
train_gate	Tổng hợp kiểm tra và cấp GatePass	Bỏ qua bất kỳ guard nào
decide	Ghi nhận quyết định có người chịu trách nhiệm	Thay guard tự quyết định dữ liệu an toàn

Một chỉnh sửa quan trọng: GatePass là giấy phép thực thi có điều kiện, không phải chứng nhận rằng toàn bộ dự án vĩnh viễn an toàn. Quyền đó phải gắn với đúng manifest, đúng split, đúng fold, đúng checkpoint lineage và đúng cấu hình.

2. Tám vấn đề P0 cần sửa trước khi triển khai
P0-1 — H1: Không thể chỉ yêu cầu parent_image_id rồi tin cây parent
Đây là lỗ hổng nghiêm trọng và cách sửa trong v0.2 mới giải quyết một phần.

FID-006 yêu cầu:
Manifest derived: mọi bản ghi bắt buộc có parent, thiếu → INCONCLUSIVE R20.

Tôi đồng ý, nhưng cần kiểm tra sâu hơn.

Ví dụ:
gold image
  └── crop A
        └── normalize B
              └── resize C


Nếu C khai parent là một ảnh development sạch thay vì B, thì truy ngược từ C sẽ không gặp GOLD.

Do đó, chỉ kiểm tra parent tồn tại là chưa đủ. Phải xác minh parent-child lineage bằng nội dung và bản ghi bất biến.

Yêu cầu:
1. Mỗi derived image có đúng một hoặc nhiều parent được khai báo rõ.
2. Parent phải tồn tại trong manifest hoặc registry có thẩm quyền.
3. Hash parent phải khớp nội dung thật.
4. Hash child phải khớp nội dung thật.
5. Transformation phải có định danh/version/config.
6. Quan hệ parent-child phải bất biến sau khi đăng ký.
7. Phát hiện cycle.
8. Truy ngược toàn bộ ancestry đến root.
9. Nếu bất kỳ parent nào là GOLD hoặc GOLD-derived, child phải bị cấm train.
10. Nếu không thể xác minh một cạnh trong lineage, trạng thái phải INCONCLUSIVE, không được giả định sạch.
Đặc biệt, không nên để một ảnh có nhiều parent nhưng chỉ kiểm tra parent đầu tiên.

Ví dụ ảnh tổng hợp từ hai nguồn:
clean development image ─┐
                         ├─ composite image
gold image ──────────────┘


Ảnh composite vẫn mang nguồn GOLD và phải bị chặn.

Đề nghị sửa schema: dùng parent_image_ids: [] thay vì chỉ parent_image_id, hoặc quy định rõ transformation chỉ cho phép một parent. Nếu cho phép nhiều parent, phải kiểm tra tất cả.

Canary mới:
- Một child có hai parent, một sạch và một GOLD.
- Child khai parent sạch trước, GOLD sau.
- Guard vẫn phải trả R20.
P0-2 — H2: Hash file chưa đủ để chống ảnh GOLD bị sao chép hoặc biến đổi
V0.2 đã sửa theo hướng so SHA/pixel với gold_protected, nhưng cần xác định rõ phạm vi phát hiện.

Có ba trường hợp:
Tình huống	SHA256 file	Pixel hash	Nhận định
Copy nguyên file, đổi tên	Bắt được	Bắt được	Phải chặn
Re-encode cùng ảnh, metadata khác	Có thể không bắt	Có thể bắt nếu chuẩn hóa pixel đúng	Cần kiểm tra
Crop/resize/đổi màu ảnh GOLD	Không bắt trực tiếp	Không bắt nếu pixel thay đổi	Phải dựa vào lineage

Đặc biệt, pixel hash chỉ bắt được ảnh có cùng nội dung pixel theo quy tắc chuẩn hóa. Nó không chứng minh hai ảnh không cùng nguồn khi một ảnh đã crop, resize, tô nền hoặc chỉnh màu.

Do đó, cần ba tầng bảo vệ:
- Exact file identity: SHA256 file bytes.
- Decoded pixel identity: hash pixel sau khi decode theo quy ước cố định, có lưu decoder/color handling.
- Transformation lineage: parent ancestry đã xác minh.
Có thể bổ sung near-duplicate/visual similarity như một cảnh báo điều tra, nhưng không được lấy nó làm bằng chứng duy nhất để chặn hoặc cho qua nếu FID-013 đã cấm dùng dHash toàn khung.

Tôi nhấn mạnh: không tìm thấy hash trùng không đồng nghĩa ảnh không phải GOLD-derived.

Canary L14 hiện chỉ kiểm cùng pixel. Cần thêm ca re-encode, crop, resize và background normalization. Những ca này phải được bắt bằng lineage, không được kỳ vọng SHA bắt được.
P0-3 — H3: check_fold phải kiểm tra tập thực sự được train, không chỉ manifest khai báo
Đây là điểm quan trọng nhất của nhánh Hydro.

V0.2 nói:
Đối chiếu split_hydro_lock.json + cờ drop.

Nhưng cần làm rõ:
- split_hydro_lock.json là nguồn chuẩn nào?
- manifest và lock có cùng dataset hash không?
- Fold được kiểm tra có nằm trong danh sách fold được khóa không?
- Frame nào thuộc evaluation fold?
- drop_f<k> có thể được đổi tên hoặc bị bỏ khỏi manifest không?
- Dữ liệu train có thể được nạp từ một manifest phụ hoặc cache khác không?
Tôi đề nghị guard kiểm tra theo tập ID và hash:
\[
TrainIDs \cap EvalFoldIDs = \varnothing
\]

\[
TrainIDs \cap DropIDs = \varnothing
\]

Đồng thời kiểm tra ancestry của từng ảnh train để bảo đảm không có ảnh dẫn xuất từ evaluation fold.

Không được chỉ kiểm tra ảnh gốc. Ví dụ:
evaluation frame
  └── crop
        └── normalized image
              └── train candidate


Nếu crop không còn tên hoặc frame ID gốc, guard phải truy được ancestry để chặn.

Một điểm nữa: fold không được chỉ là số nguyên tùy ý do caller truyền. Phải xác minh fold đó tồn tại trong lock và lock có đúng dataset/split version.

Tôi đề nghị F1/F2 bổ sung ca derived image của evaluation fold và drop frame, không chỉ ảnh gốc.
P0-4 — GatePass có nguy cơ trở thành “vé giả” nếu không ràng buộc
FID-006 chọn một thiết kế rất tốt:
Code train chỉ nhận GatePass, không nhận đường dẫn tự do.

Nhưng một class Python tên GatePass không phải security boundary. Bất kỳ module nào cũng có thể tự tạo object nếu constructor mở.

Ví dụ:
fake = GatePass(    images=["gold-derived.png"],    manifest_sha256="...")



Nếu code train chỉ kiểm tra isinstance(GatePass), cổng đã bị đi vòng.

Tôi yêu cầu thiết kế GatePass theo các điều kiện:
1. Constructor không public hoặc không cho caller tự tạo hợp lệ.
2. Chỉ train_gate có thể phát hành.
3. Có token/nonce hoặc signature kiểm tra tính toàn vẹn.
4. Gắn với manifest hash, split-lock hash, fold, purpose, dataset hash.
5. Gắn với thời điểm cấp và thời hạn hiệu lực hoặc trạng thái sử dụng.
6. Gắn với đúng danh sách file ID và SHA256.
7. Kiểm tra lại nội dung trước khi training thực sự đọc.
8. Không tái sử dụng cho fold khác, manifest khác hoặc mục đích khác.
9. Không cho sửa danh sách ảnh sau khi cấp.
Tôi còn muốn thêm một thuộc tính:

purpose = "train"

Vì một GatePass cho train không thể dùng làm quyền scoring, và ngược lại.

Quan trọng: GatePass chỉ chứng minh guard đã cấp quyền cho một tập dữ liệu tại một thời điểm. Nếu file thay đổi sau khi cấp, quyền phải mất hiệu lực.

Canary W3 cần thử giả mạo GatePass, không chỉ gọi train với None.
P0-5 — “Mọi người phải đi qua cổng” cần kiểm soát mọi điểm vào thực tế
Đây là phần phù hợp nhất với câu “cảnh sát bắt mọi người tuân luật”.

FID-006 ghi sẽ nối:
- train
- score_gold
- import_data
- gold_task
Nhưng chưa liệt kê đầy đủ các con đường có thể đưa dữ liệu vào hoặc tạo artefact.

Cần lập inventory các điểm vào:
Điểm vào	Hành động	Guard bắt buộc
CLI train	Huấn luyện	train_gate
Python training API	Huấn luyện từ code	GatePass
import_data	Đưa ảnh/nhãn vào kho	Manifest + provenance + usage
gold_task	Tạo/chỉnh task GOLD	Gold policy + annotation lineage
score_gold	Đọc và chấm GOLD	Gold preflight + access log
prep	Tạo ảnh dẫn xuất	Parent lineage + usage propagation
cache/load	Đọc artefact/dataset cache	Provenance + ancestry + hash
resume training	Tiếp tục checkpoint	Kiểm tra lại GatePass và lineage
export/copy	Xuất ảnh hoặc artefact	Không được xóa nhãn nguồn và lineage
Notebook/script trực tiếp	Chạy pipeline thủ công	Không có quyền bypass

Điều này không có nghĩa mọi hàm đều phải gọi cùng một guard. Nhưng mọi điểm có thể tạo ra hoặc sử dụng dữ liệu phải có kiểm soát tương ứng.

Tôi không chấp nhận kết luận ENFORCED chỉ vì CLI train đã gọi guarded_train. Nếu Python API, notebook, resume hoặc script khác vẫn nhận đường dẫn tùy ý, hệ thống chưa thực thi luật trên toàn bộ bề mặt.

W1 “bỏ preflight khỏi guarded_train” chỉ kiểm tra một điểm. Cần mutation cho từng entry point trong inventory.
P0-6 — gold.read_for_scoring() phải khóa cả mục đích sử dụng sau khi đọc
FID-006 làm đúng khi yêu cầu GOLD chỉ qua autoline.gold.

Nhưng một API đọc GOLD duy nhất chưa giải quyết hết vấn đề. Caller có thể đọc GOLD qua API hợp lệ rồi dùng kết quả để:
- Chọn model.
- Chọn prompt.
- Chọn threshold.
- Chọn màu mask.
- Chọn preprocessing.
- Chọn class mapping.
- Chỉnh inference configuration.
Do đó, phải tách rõ được phép đọc để đánh giá và được phép dùng kết quả vào việc gì.

Tôi đề nghị read_for_scoring() cần nhận một scoring campaign đã đăng ký, không chỉ purpose="score_gold" dạng chuỗi.

Campaign phải khóa:
- campaign ID;
- model/checkpoint hash;
- prompt hash;
- preprocessing config hash;
- taxonomy/annotation policy version;
- scoring config hash;
- gold manifest hash;
- thời điểm mở và trạng thái;
- người/actor thực hiện;
- mục đích và quyền được phép.
Kết quả GOLD phải được lưu vào campaign bất biến. Nếu muốn chạy một chiến dịch mới, phải tạo campaign mới và ghi lý do.
Vấn đề usage.jsonl
Hash chain của usage.jsonl chỉ chứng minh log chưa bị sửa nếu thiết kế và khóa hash đúng. Nó không tự chứng minh:
- Không có đường đọc ngoài read_for_scoring.
- Log ghi đầy đủ mọi lần truy cập.
- Người vận hành không xóa cả file và tạo lại.
- Một dòng log không khai sai actor hoặc campaign.
Cần có nguồn kiểm soát độc lập cho log: append-only, sequence number, event ID, actor, campaign, action, gold manifest hash và kết quả. Nếu môi trường chưa có cơ chế lưu trữ chống sửa, phải ghi rõ giới hạn; không nên gọi là audit-proof.

Canary G6 sửa log là cần thiết nhưng phải thêm ca xóa toàn bộ log hoặc rollback về phiên bản cũ.
P0-7 — freeze() không được chỉ đóng băng file; phải đóng băng cả định nghĩa GOLD
G1/G2/G3 là các canary tốt. Tuy nhiên, GOLD không chỉ là tập ảnh và file annotation.

Một phiên bản GOLD cần khóa:
- Danh sách ảnh và hash.
- Pixel identity hoặc quy tắc decode.
- Annotation file và hash.
- Taxonomy version.
- Annotation policy version.
- Mapping class ID.
- Các thuộc tính như muc.
- Danh sách uncertain/excluded và lý do.
- Provenance/annotation lineage.
- Gold manifest hash.
- Quy tắc scoring tương ứng.
Nếu annotation được sửa nhưng ảnh không đổi, phiên bản GOLD đã thay đổi. Nếu class mapping thay đổi nhưng annotation JSON không đổi, ý nghĩa GT cũng thay đổi.

Vì thế freeze() nên tạo một snapshot gồm image + annotation + semantics + lineage, không chỉ khóa folder.

Cần có version mới khi bất kỳ thành phần nào trong snapshot thay đổi. Không được sửa tại chỗ phiên bản đã freeze.
G3 — gold_assisted
Canary G3 yêu cầu vẽ từ nháp nhưng không khai gold_assisted thì không đóng băng.

Tôi đồng ý, nhưng nên định nghĩa nguồn của bản nháp. Không chỉ có một cờ:
- model_draft
- human_created
- human_corrected_model_draft
- imported_external_annotation
- unknown_origin
Với yêu cầu GOLD độc lập, chỉ khai gold_assisted=false không đủ; cần có annotation lineage chứng minh. Nếu không chứng minh được, trạng thái phải INCONCLUSIVE, không được đóng băng như annotation độc lập.
P0-8 — score_mask và decide không được biến GOLD thành công cụ chọn ngưỡng
SM2 cấm chọn threshold trên GOLD. Đây là đúng, nhưng cần mở rộng.

Các hoạt động sau đều có thể là model selection hoặc evaluation leakage:
- Chọn IoU threshold.
- Chọn confidence threshold.
- Chọn NMS threshold.
- Chọn top-K.
- Chọn mask scoring threshold.
- Chọn màu nền.
- Chọn preprocessing.
- Chọn prompt.
- Chọn class mapping.
- Chọn phiên bản checkpoint.
Nếu score_mask chỉ cấm một ngưỡng mà vẫn cho phép người dùng xem GOLD mask score rồi điều chỉnh pipeline, luật chưa đủ.

Tôi đề nghị score_mask chỉ được dùng trong hai ngữ cảnh:
1. Development/diagnostic dataset, có quyền điều chỉnh.
2. GOLD campaign đã khóa, chỉ để báo cáo đánh giá, không có quyền ghi ngược vào config hoặc quyết định lựa chọn model.
decide là human decision log, nhưng không được phép hợp thức hóa một vi phạm bằng cách ghi “Andy approved”. Người có thẩm quyền có thể quyết định xử lý ngoại lệ theo quy trình; không thể biến dữ liệu GOLD đã bị dùng sai thành dữ liệu sạch trở lại.

3. Bốn vấn đề P0 bổ sung — cần đưa vào v0.3
Tám điểm trên là các lỗi về logic chính sách. Còn bốn điểm sau liên quan đến việc thực thi ở mức hệ thống. Tôi đánh giá chúng cũng là P0 vì có thể làm vô hiệu các kiểm tra đã thực hiện.
P0-9 — Hash lúc cấp GatePass nhưng file thay đổi trước khi train: lỗi TOCTOU
FID-006 hiện mô tả:
1. Băm lại toàn bộ tệp trong manifest.
2. Trả GatePass.
3. Code train sử dụng danh sách ảnh trong GatePass.
Vẫn còn một cửa sổ thời gian nguy hiểm:
T1: train_gate kiểm tra SHA256 → PASS
T2: GatePass được cấp
T3: file ảnh bị thay đổi
T4: training đọc file đã thay đổi


Đây là lỗi time-of-check to time-of-use (TOCTOU).

Không nên hiểu rằng băm lại trước khi cấp GatePass đã bảo vệ được dữ liệu trong suốt training.

Yêu cầu sửa:
- Ưu tiên tạo một snapshot/staging dataset bất biến theo manifest hash, rồi training chỉ đọc snapshot đó.
- Hoặc kiểm tra hash trên đúng bytes được training tiêu thụ, không phải một lần kiểm tra trước đó trên đường dẫn.
- Nếu file thay đổi, GatePass mất hiệu lực và training phải dừng.
- Không cho phép symlink trỏ ra ngoài vùng dự án hoặc thay đổi đích sau kiểm tra.
- Log phải ghi dataset snapshot ID, manifest hash và danh sách file hash thực tế.
Canary mới:
Mã	Phá thử	Kết quả
W6	Sửa ảnh sau khi GatePass được cấp, trước khi train đọc	Dừng
W7	Thay symlink sau preflight	Dừng
W8	Thay manifest sau khi GatePass được cấp	Dừng

Tôi ưu tiên snapshot bất biến hơn việc chỉ băm lại nhiều lần. Băm lại toàn bộ file mỗi lần train có thể chấp nhận ở quy mô hiện tại, nhưng không giải quyết được TOCTOU nếu sau lần băm cuối file vẫn có thể bị sửa.
P0-10 — Phải xác định threat model: Python guard không phải ranh giới bảo mật tuyệt đối
Đây là điểm cần ghi thẳng trong FID-006.

Nếu mọi code chạy dưới cùng một tài khoản hệ điều hành có quyền đọc thư mục GOLD, thì một script Python có thể bỏ qua autoline.gold và mở file trực tiếp.

Tương tự:
- store chặn đường dẫn bằng Python không có nghĩa hệ điều hành không cho đọc.
- GatePass không ngăn được một script khác đọc file trực tiếp.
- usage.jsonl không ghi được những lần đọc diễn ra bên ngoài cơ chế log.
- AST scan không thể chứng minh không có một lệnh đọc dữ liệu được tạo động hoặc gọi qua thư viện khác.
Vì vậy, cần tuyên bố rõ FID-006 bảo vệ trước loại đối tượng nào:
Threat model	Khả năng bảo vệ
Người phát triển vô tình gọi sai API	Python guard + test có thể kiểm soát tốt
Code AutoLine thông thường bị cấu hình sai	Guard wiring + GatePass + manifest có thể kiểm soát
Script khác cùng quyền hệ điều hành cố tình đọc GOLD trực tiếp	Python guard đơn thuần không đủ
Người có quyền quản trị máy sửa file/log	Cần cơ chế lưu trữ và kiểm soát độc lập; không thể tuyên bố chống sửa tuyệt đối

Khuyến nghị: ghi FID-006 là một lớp thực thi chính sách ở ứng dụng, kết hợp với quyền truy cập filesystem/process phù hợp. Nếu GOLD nằm trong thư mục mà mọi tiến trình AutoLine đều đọc được, không được tuyên bố gold là “đường đọc duy nhất” theo nghĩa bảo mật hệ điều hành.

Ở mức triển khai có thể dùng:
- Thư mục GOLD có ACL hạn chế.
- Chỉ tiến trình/dịch vụ scoring được cấp quyền đọc.
- Training process không được cấp quyền đọc GOLD.
- Kho log được append-only và có quyền ghi tách biệt.
- Scoring process chỉ nhận đúng snapshot/campaign đã được cấp.
Đây là khác biệt giữa enforcement trong code và enforcement ở môi trường thực thi. FID-006 cần báo cáo riêng hai mức đó.
P0-11 — gold.read_for_scoring() cần xử lý read-once và crash recovery
T6 ghi:
holdout khách đọc lần 2 → từ chối.

Tôi đồng ý với nguyên tắc bảo vệ holdout, nhưng cần định nghĩa “đọc lần 2” chính xác.

Ví dụ scoring campaign bị crash sau khi đọc 200/420 ảnh. Nếu chạy lại từ đầu, 200 ảnh đầu đã bị đọc lần thứ hai. Nếu tiếp tục từ ảnh 201, hệ thống phải chứng minh được vị trí dừng và không làm lặp các ảnh đã đọc.

Có ba trạng thái khác nhau:
1. Một ảnh đã được đọc thành công trong campaign.
2. Một ảnh đã được mở nhưng scoring chưa hoàn tất.
3. Một lần truy cập bị từ chối hoặc thất bại trước khi dữ liệu được giải phóng.
Không nên coi ba trạng thái này giống nhau.

Tôi đề nghị:
- Ghi access event trước khi trả bytes ảnh cho caller.
- Nếu không ghi log thành công thì không trả dữ liệu.
- Ghi campaign_id, image_id, manifest hash, actor, action, event ID, sequence number và trạng thái.
- Định nghĩa rõ retry/resume có được phép không.
- Với holdout một lần đọc, không được tạo một campaign mới để lặp lại phép đo mà không có phê duyệt theo policy.
- Nếu crash xảy ra, trạng thái campaign là INTERRUPTED, không tự động coi là FAILED vô hại hoặc COMPLETED.
Có một quyết định Andy cần chốt: quy tắc “một lần đọc” là một lần đọc mỗi ảnh, một lần đọc toàn bộ dataset, hay một lần evaluation campaign?

Tôi khuyến nghị dùng một campaign đánh giá được cấp quyền một lần, trong đó mỗi ảnh chỉ được giải phóng cho scoring một lần. Recovery phải dựa trên trạng thái đã ghi nhận; không cho phép đọc lại ảnh đã giải phóng. Nếu không thể tiếp tục mà không đọc lại, campaign phải kết thúc INTERRUPTED và cần quyết định có thẩm quyền trước khi tạo campaign khác.
P0-12 — store phải chống đường dẫn thoát vùng, không chỉ kiểm tra chuỗi path
ST2 và ST3 rất cần thiết nhưng chưa đủ nếu chỉ kiểm tra:
str(path).startswith(str(project_root))



Một đường dẫn có thể thoát vùng dự án thông qua:
- ..
- Symlink.
- Junction trên Windows.
- Đường dẫn tương đối được resolve ở working directory khác.
- File hard link.
- Thay đổi symlink sau preflight.
Với Windows, cần kiểm tra cả hành vi của junction/reparse point, không chỉ symlink POSIX.

Yêu cầu:
- Canonicalize và resolve đường dẫn trước khi kiểm tra.
- Xác nhận đường dẫn cuối nằm trong project root đã khóa.
- Cấm symlink/junction thoát vùng đối với vùng dữ liệu nhạy cảm.
- Thực hiện kiểm tra trên file handle thực tế khi có thể, không chỉ trên chuỗi path.
- Từ chối path traversal và phát hiện file identity không đúng.
- Không để một project có thể tham chiếu trực tiếp dữ liệu nội bộ của project khác.
ST2 nên có các fixture ../, symlink, junction và đường dẫn Windows có ký tự đặc biệt.

4. Đánh giá chi tiết từng module
4.1. project.py — validator cấu hình
Giữ hướng hiện tại
Bỏ _validate_bench là hợp lý nếu đây là phần thuộc đề bài cũ. Tuy nhiên, validate_project phải kiểm tra cấu hình dự án đủ chặt để các module khác không tự diễn giải khác nhau.

Nên xác minh:
- project_id đúng autoline.
- Schema/config version được hỗ trợ.
- Danh sách class ID không trùng và đúng taxonomy.
- Taxonomy version và annotation policy version.
- Các đường dẫn nằm trong project root.
- Domain và dataset roles hợp lệ.
- Các cấu hình guard points bắt buộc không bị thiếu.
- Các policy không được âm thầm dùng giá trị mặc định khi thiếu.
PJ1 hiện mới kiểm tra lớp ngoài 7 lớp và class ID trùng. Cần bổ sung canary thiếu taxonomy version, policy version và đường dẫn ngoài project root.

Không nên để một autoline.project.yaml hợp lệ về YAML nhưng sai semantics vẫn được coi là dự án hợp lệ.
4.2. store.py — cô lập và sổ trạng thái
Đây là module có ảnh hưởng rộng, vì nếu store không đáng tin thì gold, manifest, provenance và decision log đều có thể mất giá trị.

Tôi đồng ý giữ ProjectStore và StateLog, nhưng cần xác định:

Hash chain không tự bảo đảm log không thể bị viết lại toàn bộ.

Ví dụ, nếu ai đó có quyền sửa toàn bộ file log, họ có thể tính lại hash chain từ đầu. Vì vậy, nên có:
- Event ID và sequence number tăng đơn điệu.
- Hash của event trước.
- Project ID.
- Actor.
- Timestamp.
- Action và object ID.
- Event payload hash.
- Checkpoint định kỳ được lưu ở nơi có quyền ghi khác.
- Phát hiện rollback hoặc thiếu event.
Nếu chưa có external anchor hoặc quyền lưu trữ độc lập, chỉ nên gọi là tamper-evident trong phạm vi giả định cụ thể, không gọi là tamper-proof.

ST4 cần thêm các ca:
- Xóa event cuối.
- Xóa một event giữa chuỗi.
- Đổi thứ tự event.
- Quay về snapshot cũ.
- Tạo lại cả log với hash chain hợp lệ nhưng thiếu checkpoint bên ngoài.
4.3. gold.py — một đường đọc, nhưng phải là một đường đọc có hợp đồng
Tôi đồng ý với các API freeze, check_provenance, read_for_scoring.

Nhưng nên tách rõ:
- freeze() — tạo phiên bản GOLD bất biến.
- verify_frozen() — kiểm tra phiên bản đã freeze không đổi.
- preflight_score() — xác nhận campaign đủ điều kiện.
- read_for_scoring() — chỉ trả dữ liệu đã được cấp quyền.
- record_access() — ghi sự kiện truy cập.
- close_campaign() — đóng campaign và khóa trạng thái.
Không nên để read_for_scoring() vừa kiểm tra, vừa đọc, vừa ghi log, vừa quyết định model có hợp lệ không trong một hàm quá lớn. Có thể orchestration bên ngoài, nhưng mỗi bước cần kết quả và lỗi riêng.
G5 — checkpoint nhiễm GOLD
Canary G5 là P0, nhưng không nên chỉ kiểm tra một cờ gold_contaminated.

Cần truy checkpoint ancestry:
base checkpoint
  └── training run
        └── fine-tune
              └── selected checkpoint


Phải xác định các run đã sử dụng:
- Ảnh GOLD.
- Ảnh dẫn xuất GOLD.
- Nhãn GOLD.
- Metric GOLD.
- GOLD để chọn model hoặc threshold.
Không phải chỉ train trực tiếp trên ảnh GOLD mới là nhiễm. Checkpoint được chọn vì kết quả GOLD cũng có thể đã bị selection contamination.

Cần phân biệt:
- TRAIN_DATA_CONTAMINATION
- MODEL_SELECTION_CONTAMINATION
- PROMPT_OR_THRESHOLD_TUNING_CONTAMINATION
- UNKNOWN_LINEAGE
Nếu không truy được lineage, không được kết luận checkpoint sạch.
4.4. split_audit.py — không chép dHash là đúng, nhưng không được bỏ audit duplicate
FID-013 cấm dựa vào dHash toàn khung để chặn leakage. Tôi đồng ý không chép phần đó vào AutoLine.

Tuy nhiên, không nên hiểu rằng split audit không cần kiểm tra duplicate.

Cần phân biệt:
- DHash toàn khung: không dùng làm căn cứ chặn.
- Exact file SHA256: phát hiện bản sao file.
- Decoded pixel hash: phát hiện cùng nội dung pixel.
- Shared-frame/lineage relation: phát hiện quan hệ nguồn.
- Near-duplicate analysis: diagnostic, không tự động quyết định độc lập nếu chưa có protocol.
assign, roles_hash, permission cần có semantics cụ thể; permission không được chỉ là một nhãn tự khai.
4.5. score_mask.py — không để mask metric trở thành cổng hợp thức hóa GOLD
SM1 mask GOLD rỗng → ScoreError là hợp lý nếu đây là trường hợp dữ liệu không hợp lệ theo contract.

Nhưng phải phân biệt:
- Mask rỗng do annotation lỗi.
- Mask rỗng do đối tượng thực sự không có.
- Mask bị thiếu.
- Mask chưa được annotate.
Không được dùng cùng một exception cho tất cả nếu sẽ làm mất dấu nguyên nhân.

SM2 cấm chọn ngưỡng trên GOLD là đúng nhưng phải có canary cho việc sửa config sau khi đọc GOLD. Nếu campaign config hash thay đổi, phải đánh dấu campaign không còn hợp lệ.
4.6. decide.py — ghi quyết định người, không ghi đè sự thật
Đây là thiết kế đúng và nên giữ.

D1 thiếu người/lý do → DecisionError; D2 gold hash không khớp → DecisionError.

Tôi đề nghị mỗi quyết định còn có:
- decision_id
- actor_id
- timestamp
- decision_type
- target_id
- evidence_refs
- reason
- policy_version
- previous_state_hash
- decision_hash
Quyết định mới phải append, không sửa quyết định cũ. Nếu quyết định trước sai, ghi quyết định thay thế và liên kết tới quyết định trước.

Người có thẩm quyền được quyết định xử lý ngoại lệ; không được sửa lịch sử để làm cho vi phạm chưa từng xảy ra.

5. Đánh giá ma trận canary §5
Tôi đánh giá cao việc v0.2 đã mở rộng canary thành các tình huống phá thực tế. Nhưng cần phân biệt ba loại test; nếu trộn chúng, kết quả 100% xanh/đỏ có thể gây hiểu nhầm.
Loại test	Câu hỏi cần chứng minh	Ví dụ
Negative control	Vi phạm có bị chặn không?	GOLD-derived vào train
Positive control	Dữ liệu hợp lệ có được đi qua không?	Ảnh train sạch đã tô nền
Mutation test	Nếu bỏ một luật hoặc một điểm gọi guard, test có phát hiện không?	Xóa preflight() khỏi guarded_train()

T2 và T4 không thay thế nhau:
- T2 chứng minh các tình huống vi phạm đã định nghĩa bị phát hiện.
- T4 chứng minh việc phá implementation làm test đỏ.
- T3 chứng minh guard không chặn nhầm trường hợp hợp lệ.
Tôi đề nghị mỗi canary có thêm 4 trường: expected_guard, expected_status, expected_object, mutation_target. Như vậy, khi canary đỏ, ta biết nó đỏ vì đúng luật nào, trên object nào.
5.1. R20 — nhóm L1–L16
Canary	Đánh giá	Bổ sung
L1–L3	Đúng	Kiểm tra ancestry qua nhiều tầng
L4	Rất quan trọng	Không tin source_video do child tự khai
L5–L7	Đúng	Bổ sung parent nhiều nguồn và cycle dài hơn 2 node
L8–L9	Đúng	Kiểm tra hash manifest cha và hash nội dung
L10	Đúng	Không có source video thì không suy ra sạch
L11	Đúng	Phải kiểm cả nhãn và annotation lineage
L12–L13	Đúng	Cần bảo toàn usage/permission qua mọi tầng
L14	Chưa đủ	Thêm re-encode, crop, resize, tô nền
L15	Đúng nhưng cần thêm	Thử sửa sau khi cấp GatePass
L16	Đúng	Thêm positive control cho ảnh dẫn xuất nhiều tầng từ train sạch

L4 có giá trị đặc biệt. Một trường source_video sạch do chính bản ghi dẫn xuất khai báo không phải là bằng chứng nguồn gốc. Guard phải truy đến root đã được xác minh.
5.2. Fold — F1–F6
Canary	Đánh giá	Bổ sung
F1	Đúng	Thêm ảnh dẫn xuất của evaluation fold
F2	Đúng	Thêm đổi tên drop_f<k> hoặc bỏ cờ drop
F3	Đúng	UNKNOWN_OR_UNOBSERVABLE không được thành negative
F4	Đúng	Kiểm tra cả lock hash và dataset hash
F5	Đúng	Thiếu lock phải INCONCLUSIVE, không tự tạo split
F6	Đúng	Thêm train đúng fold nhưng có ảnh thuộc ancestry evaluation

Đặc biệt, F6 không nên chỉ chứng minh rằng một manifest đúng fold được chấp nhận. Nó cần chứng minh rằng ảnh hợp lệ được chấp nhận trong khi các ảnh bị cấm không bị bỏ sót.
5.3. Wiring — W1–W5
W1–W5 là các canary quan trọng nhất để kiểm tra ý tưởng “cổng duy nhất”.

Nhưng W1 mới phá một hàm gọi guard. Cần mutation trên toàn bộ entry point đã lập inventory ở P0-5:
- CLI train.
- Python API.
- Resume.
- Import.
- Prep.
- Gold scoring.
- Cache loading.
- Notebook/script entry point được hỗ trợ.
W4 “tìm cờ bỏ qua trong code = 0” là một kiểm tra tĩnh hữu ích, nhưng không chứng minh không có đường vòng. Cần thêm runtime test gọi trực tiếp từng entry point.

W3 cũng cần bổ sung:
- GatePass giả do caller tự tạo.
- GatePass đã bị sửa.
- GatePass của fold 1 đưa vào fold 2.
- GatePass đã hết hiệu lực.
- GatePass của manifest cũ dùng với manifest mới.
- GatePass đã sử dụng lại khi policy cấm tái sử dụng.
5.4. Module canary
- ST1–ST4: đúng, nhưng bổ sung symlink/junction, rollback log, xóa event và hard link.
- G1–G6: đúng, nhưng cần freeze cả annotation semantics, kiểm tra log bị rollback và model-selection contamination.
- PJ1: chưa đủ; thêm taxonomy/policy version và đường dẫn ngoài root.
- SM1–SM2: đúng nhưng cần phân biệt mask rỗng do lỗi với mask chưa có annotation; thêm config mutation sau khi đọc GOLD.
- D1–D2: đúng; thêm decision append-only và kiểm tra decision không thể thay thế lịch sử access.

6. Tiêu chí T1–T6: có hai điểm cần sửa rất quan trọng
T1 — 6/6 module qua SO_KE_THUA
Giữ tiêu chí này. Nhưng mỗi module phải có bằng chứng riêng cho 5 mục SO_KE_THUA, không chỉ một dòng “đã kiểm tra”.

Đặc biệt store, gold, split_audit là những module có semantics khác LVL. Không được ghi “chép nguyên tệp” rồi kết luận tương thích.
T2 — 100% canary đỏ đúng mã R
Giữ, nhưng phải phân biệt:
- Canary cố ý đưa dữ liệu vi phạm → phải bị từ chối đúng rule.
- Canary lỗi nội bộ → phải báo lỗi nội bộ, không được giả làm R20/R31.
- Không đủ bằng chứng → INCONCLUSIVE.
- Mutation làm mất kiểm tra → test phải đỏ.
Tôi không chấp nhận cách bắt mọi exception rồi quy về R20. Nếu lỗi manifest, lỗi file I/O hoặc lỗi cấu hình bị quy thành R20, báo cáo sẽ không còn chỉ ra nguyên nhân thực.
T3 — L16 và F6 PASS
Hai positive control này cần thiết nhưng quá ít.

Nên thêm:
- Ảnh train sạch gốc → PASS.
- Ảnh train sạch crop → PASS.
- Ảnh train sạch normalized → PASS.
- Ảnh train sạch qua nhiều tầng → PASS.
- Ảnh thuộc fold train hợp lệ → PASS.
- Ảnh thuộc fold khác được phép dùng theo protocol → PASS.
- Ảnh diagnostic-only → không được tự động vào train.
- Ảnh có provenance chưa đủ → không được PASS chỉ vì không phát hiện GOLD.
Điểm cuối cùng rất quan trọng: không bị phát hiện vi phạm không đồng nghĩa có bằng chứng được phép sử dụng.
T4 — Mutation từng lệnh gọi / từng check
Tôi đồng ý 100%, nhưng phải có mutation inventory. Không chỉ thử một vài mutation tiêu biểu.

Mỗi điểm enforcement cần một test tương ứng. Ví dụ:
Enforcement point	Mutation	Test phải đỏ
Train CLI	Bỏ guarded_train	CLI wiring test
Python train API	Nhận path tự do	API contract test
import_data	Bỏ provenance check	Import guard test
prep	Bỏ ancestry propagation	Derived lineage test
score_gold	Bỏ preflight	Gold access test
resume	Bỏ GatePass revalidation	Resume gate test
Cache loader	Bỏ provenance check	Cache guard test

T5 — Dữ liệu thật: có lỗi số liệu cần xác minh trước
P0 — kiểm tra lại câu chữ và inventory
FID-006 ghi:
7.039 ảnh LineVue: 420 gold + 39 cách ly bị chặn, train PASS.

Con số này có vấn đề so với inventory đã được xác lập trước đó:
- LineVue: 2.241 ảnh.
- Hydro: 4.798 frame.
- Tổng inventory hai nguồn: 7.039.
- GOLD LineVue: 420 ảnh từ hai video new_inspection_09 và new_inspection_14.
- Có 39 file PNG mang phần mở rộng .jpg trong inventory LineVue; đây là một vấn đề định dạng file, không tự động đồng nghĩa 39 ảnh bị cách ly.
Do đó, câu “7.039 ảnh LineVue” rất có khả năng đang gộp tổng hai domain vào LineVue hoặc nhầm 39 file định dạng với 39 ảnh quarantine. Đây không phải sai số nhỏ: nó ảnh hưởng trực tiếp đến bằng chứng T5.

Cần sửa thành các inventory riêng:
Dataset	Tổng nguồn	GOLD	Quarantine	Train candidate
LineVue	2.241 ảnh	420 ảnh	Cần xác nhận 39 hay số khác	Tính từ manifest
Hydro	4.798 frame	Không có GOLD video riêng theo policy hiện tại	Theo manifest	Theo từng fold
Tổng nguồn	7.039	Không cộng chồng	Không cộng chồng	Không dùng như một domain

Đối với 39 file PNG có phần mở rộng .jpg, phải kiểm tra nội dung thực tế và ghi trạng thái format. Không được tự động chuyển chúng thành quarantine chỉ vì extension sai; cũng không được tự động chấp nhận chúng như file JPEG.

Tôi đề nghị T5 chia thành:
- T5a: LineVue inventory đúng 2.241 ảnh.
- T5b: 420 GOLD bị chặn khỏi train.
- T5c: các file quarantine thực tế bị chặn; ghi số lượng và lý do.
- T5d: các file được phép train qua gate; có danh sách ID/hash.
- T5e: Hydro 4.798 frame, đối chiếu 5 fold.
- T5f: mỗi fold, tập train không chứa bất kỳ evaluation frame hoặc drop frame nào, kể cả dẫn xuất.
- T5g: mọi con số đều truy được về manifest hash.
Không chấp nhận T5 chỉ bằng tổng số. Cần có danh sách file, ID, SHA, role, usage và kết quả gate để kiểm tra.
T6 — GOLD access log và holdout read lần 2
Giữ tiêu chí nhưng phải bổ sung quy tắc read-once/crash recovery ở P0-11.

Đặc biệt, nếu access log không ghi được thì read_for_scoring phải từ chối trả dữ liệu. Không được “đọc trước, ghi log sau”.

7. Phụ thuộc FID-005: hiện chưa được phép coi là đã thỏa mãn
Đây là điều kiện triển khai quan trọng.

FID-006 ghi phụ thuộc:
FID-005 xong trước (score, masks, manifest, provenance).

Nhưng theo đánh giá trước, FID-005 v0.2 vẫn cần sửa thành v0.3 và chưa có bằng chứng IMPLEMENTED/VERIFIED.

Vì vậy, không nên cho FID-006 triển khai tích hợp dựa trên những API FID-005 chưa khóa.

Cụ thể:
Phụ thuộc	FID-006 cần gì	Điều kiện
manifest	Source ID, hash, usage, parent lineage	Schema và semantics được khóa
provenance	Schema validation + lineage verification	Không chỉ kiểm tra đủ trường
masks	Mask version, source hash, trạng thái	PASS/REVIEW/FAIL rõ
score	Scoring context, config hash, GOLD policy	Không dùng metric để tuning GOLD
leak_guard	API preflight ổn định	Không tự khai split/lineage
run_exp	Run ID và kết quả bất biến	Không overwrite, có trạng thái

Có thể chuẩn bị thiết kế FID-006 song song, nhưng phải tránh hai FID cùng định nghĩa một trường theo hai cách khác nhau. Ví dụ parent_image_id, source_image_id, usage, role, manifest_hash, taxonomy_version phải có một schema thống nhất.

8. Trạng thái ENFORCED — v0.2 đang phân loại đúng hướng, nhưng cần điều kiện chứng minh rõ hơn
Tôi đồng ý với sự thận trọng trong §3.4:
- R20, R31, R25, R18: IMPLEMENTED_WIRED_GATE.
- Chỉ khi đợt 3d đưa code train thật đi qua GatePass mới có thể xem là ENFORCED.
- R23, R27 có thể đạt ENFORCED qua score_gold nếu thỏa điều kiện.
Nhưng cần tránh hiểu rằng IMPLEMENTED_WIRED_GATE là đã ngăn được mọi đường train.

Tôi đề nghị thống nhất cách báo cáo:
Trạng thái	Điều kiện
DESIGNED	Có thiết kế luật
APPROVED	Có quyết định phê duyệt
IMPLEMENTED	Có code thực thi
WIRED	Các entry point đã gọi code đó
ENFORCED	Mọi đường thực thi thuộc phạm vi đều bị kiểm soát, có test phá đường vòng
VERIFIED	Có bằng chứng chạy trên môi trường và dữ liệu thực tế theo tiêu chí đã chốt

Với FID-006, không nên tuyên bố ENFORCED chỉ từ unit test hoặc test bằng hàm train giả.
Điều kiện riêng cho R20
R20 chỉ ENFORCED khi:
1. Derived lineage được xác minh đầy đủ.
2. Mọi phép biến đổi giữ ancestry.
3. Manifest và nội dung được kiểm tra.
4. Tất cả training entry points đều đi qua GatePass.
5. GatePass không thể giả mạo hoặc tái sử dụng sai.
6. Nội dung train thực tế không thể thay đổi sau kiểm tra.
7. Có mutation test phá từng đường vào.
Điều kiện riêng cho R23
R23 cần chứng minh:
- Checkpoint ancestry truy được.
- Không có ảnh GOLD hoặc dẫn xuất GOLD trong training.
- Không có selection contamination từ GOLD.
- Không có checkpoint nguồn không xác định được lineage.
- score_gold kiểm tra checkpoint thực tế được dùng, không chỉ một trường khai báo trong config.
Điều kiện riêng cho R27
R27 cần chứng minh:
- Mọi GOLD access được ghi nhận.
- Log không bị sửa hoặc rollback trong threat model đã công bố.
- Log ghi trước khi giải phóng dữ liệu.
- Campaign và image ID được truy xuất.
- Không có đường đọc ngoài API được phép trong phạm vi enforcement.
Một lưu ý: R20, R31, R25, R18 có thể đã được triển khai và nối vào gate, nhưng khi code train thật chưa được khóa vào gate thì không được ghi “training đã bị chặn toàn diện”.

9. Những thay đổi tôi muốn đưa vào FID-006 v0.3
P0 — bắt buộc
1. H1: xác minh toàn bộ parent ancestry; hỗ trợ nhiều parent hoặc cấm rõ nhiều parent.
2. H2: phân biệt file SHA, decoded pixel identity và transformation lineage.
3. H3: kiểm tra fold bằng ID/hash thực tế, bao gồm derived images.
4. GatePass: không thể tự tạo, không thể sửa, không thể tái sử dụng sai context.
5. Lập inventory đầy đủ mọi entry point có thể đọc, import, transform, train, resume hoặc score.
6. GOLD: dùng campaign đã khóa, access log write-ahead, quy tắc read-once và recovery rõ.
7. Freeze GOLD: khóa ảnh, annotation, taxonomy, annotation policy, class mapping và lineage.
8. score_mask: không được dùng kết quả GOLD để lựa chọn threshold/preprocessing/model.
9. Chống TOCTOU giữa kiểm tra hash và lúc training đọc file.
10. Công bố threat model; không tuyên bố Python guard là bảo vệ filesystem tuyệt đối.
11. store: kiểm tra canonical path, symlink/junction và đường dẫn thoát vùng.
12. T5: sửa lỗi inventory 7.039 và tách LineVue/Hydro.
13. T5 skip phải là SKIPPED, không được tính PASS.
14. Định nghĩa điều kiện ENFORCED riêng cho R20, R23, R27, R31, R25 và R18.
P1 — nên hoàn tất trong v0.3
- Hoàn thiện StateLog với external checkpoint hoặc mô tả rõ giới hạn tamper-evident.
- Bổ sung annotation lineage cho gold_assisted.
- Bổ sung checkpoint selection contamination.
- Bổ sung positive controls cho nhiều dạng derived image sạch.
- Bổ sung decision append-only.
- Bổ sung canary rollback/xóa log.
- Bổ sung runtime test trong môi trường không có quyền đọc trực tiếp GOLD.
- Tách trạng thái BLOCKED, INCONCLUSIVE, FAILED_INTERNAL, PASS.

10. Quyết định cuối cùng cho Andy
Câu hỏi	Quyết định
Duyệt 6 module, không chép split LVL?	Duyệt
Chép split_audit một phần, bỏ dHash toàn khung?	Duyệt
Vá H1–H3?	Duyệt bắt buộc
Thêm train_gate và GatePass?	Duyệt bắt buộc, nhưng bổ sung tính bất biến và chống giả mạo
Code train chỉ nhận GatePass?	Duyệt, đồng thời kiểm soát mọi entry point
GOLD chỉ đọc qua autoline.gold?	Duyệt có điều kiện — phải có enforcement ở môi trường thực thi
Freeze GOLD và usage log?	Duyệt, cần khóa semantics và audit
100% canary hiện tại?	Duyệt, nhưng bổ sung P0
T5 hiện tại?	Không duyệt — cần sửa inventory và cách đối chiếu
Cho phép tuyên bố R20 ENFORCED sau 3b?	Không — đúng như v0.2, phải chờ training entry point thật ở 3d
Cho phép tuyên bố FID-006 VERIFIED khi test dựng tay xanh?	Không

Kết luận
APPROVE WITH REQUIRED CHANGES
Cho phép viết FID-006 v0.3 và chuẩn bị implementation/test fixtures. Chưa cho phép triển khai nguyên trạng v0.2.

Ba điều kiện quan trọng nhất:
1. Không có đường nào đưa GOLD hoặc GOLD-derived vào train, kể cả qua nhiều tầng dẫn xuất và cache.
2. Không có đường nào bỏ qua GatePass hoặc sử dụng GatePass đã hết hiệu lực/sai context.
3. Không được tuyên bố ENFORCED nếu chưa kiểm tra mọi entry point và chưa có bằng chứng trên môi trường thực tế.

Tôi muốn Andy nhìn FID-006 theo một nguyên tắc:

FID-006 không chỉ phát hiện người vi phạm. Nó phải khiến hành động vi phạm không thể tiếp tục trong phạm vi hệ thống mà nó tuyên bố bảo vệ.

Và nếu không đủ bằng chứng để xác định một ảnh sạch, một checkpoint sạch hoặc một quyền truy cập hợp lệ, cảnh sát phải dừng lại — không được tự suy đoán vô tội.

Điểm cần ưu tiên nhất trong v0.3 là GatePass + lineage + TOCTOU + toàn bộ entry points. Đây là bốn thành phần quyết định FID-006 có thật sự là enforcement layer hay chỉ là một tập hợp hàm kiểm tra.

Bước tiếp theo tôi đề xuất: viết lại FID-006 v0.3 thành implementation contract, bắt đầu bằng schema GatePass, lineage graph và bảng inventory enforcement points; sau đó mới phân công Claude triển khai từng module.