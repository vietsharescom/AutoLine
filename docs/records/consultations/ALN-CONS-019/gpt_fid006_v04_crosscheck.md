CROSS-CHECK ALN-FID-006 v0.4 trước code — đối chiếu FID-003 và FID-005
REVISE BEFORE IMPLEMENTATION
Kết luận ngắn: v0.4 đã tiến bộ rõ rệt và đúng hướng ở ba điểm quan trọng: xác minh dòng dõi thay vì tin metadata, GatePass + redeem để chống vé giả/TOCTOU, và tách rõ giới hạn bảo vệ trong ứng dụng khỏi ACL hệ điều hành. Tuy nhiên, tôi chưa khuyến nghị bắt đầu code theo nguyên văn v0.4.

Lý do không phải thiếu thêm canary. Vấn đề là một số hợp đồng giữa FID-003, FID-005 và FID-006 chưa khớp đủ chặt. Nếu code ngay, có nguy cơ tạo ra một cổng train trông có vẻ fail-closed nhưng vẫn có đường lọt do định nghĩa hash, trạng thái, quyền sử dụng và cách xác minh lineage chưa thống nhất.

Tôi giữ nguyên các quyết định đã được duyệt ở FID-005 v1.2; không mở lại QĐ44–46. FID-003 v1.1 vẫn là bản DRAFT, vì vậy những điều FID-006 đang phụ thuộc vào nó phải được ghi là điều kiện phụ thuộc, không được coi là hợp đồng đã được phê duyệt.
1. Những phần tôi đồng ý giữ nguyên
Nội dung FID-006 v0.4	Đánh giá
H1: không tin source_video, xác minh toàn bộ parent chain	Đúng hướng, bắt buộc
Một derived image chỉ có một parent image	Giữ, theo FID-003 v1.1 §3.5b
Xác minh cạnh bằng dựng lại transformation	Đúng hướng, nhưng cần hoàn thiện hợp đồng hash và môi trường dựng lại
H2: file hash + pixel hash + lineage	Bắt buộc, nhưng chưa đủ để nhận diện mọi biến thể dẫn xuất
H3: fold Hydro theo ảnh gốc qua lineage	Bắt buộc
GatePass có sổ vé và redeem	Giữ
Hash bytes ngay lúc đọc, trước giải mã	Giữ; đây là điểm quan trọng để chống TOCTOU
Mỗi điểm vào có mutation test	Giữ
FAILED_INTERNAL tách khỏi vi phạm leakage	Giữ
Gold campaign log trước khi giải phóng dữ liệu	Giữ
Freeze cả ảnh, nhãn và ngữ nghĩa	Giữ
Không tuyên bố ENFORCED khi code train chưa nối	Rất đúng
ACL hệ điều hành nằm ngoài phạm vi FID-006	Giữ đúng mô hình đe doạ

Một điểm cần nhấn mạnh: GatePass không tự chứng minh dữ liệu sạch. Nó chỉ là bằng chứng rằng một tập điều kiện đã được kiểm tra tại thời điểm cấp vé; redeem và loader phải kiểm tra lại những điều kiện có thể thay đổi.

2. P0 — Những điểm phải sửa trước khi code
P0-1. Schema dẫn xuất FID-003 và hash contract FID-005 chưa thống nhất
Đây là vấn đề liên kết quan trọng nhất.

FID-006 hiện dùng các trường:
- source_sha256
- output_sha256
- mask_sha256
Trong khi FID-005 v1.2 đã phân biệt:
- file_sha256: hash bytes của file.
- image_content_id: hash pixel canonical.
- source_sha256 trong FID-005/FID-003 đang có nguy cơ mang nghĩa không nhất quán giữa file hash và pixel hash.
FID-003 v1.1 cũng đang dùng source_sha256 và output_sha256 mà chưa hoàn tất việc phân namespace hash.

Không được để FID-006 tự đoán source_sha256 là hash nào.

Tôi đề nghị sửa hợp đồng trước khi triển khai:
Đối tượng	Trường đề xuất	Ý nghĩa
Ảnh nguồn	source_file_sha256	Hash bytes file nguồn
Ảnh nguồn	source_pixel_sha256	Hash pixel canonical của ảnh nguồn
Mask	mask_file_sha256	Hash bytes file mask
Ảnh đầu ra	output_file_sha256	Hash bytes file đầu ra
Ảnh đầu ra	output_pixel_sha256	Hash pixel canonical
Transformation	transformation_config_hash	Hash cấu hình transformation bất biến
Processor	processor_config_hash	Hash processor/version/config
Annotation	annotation_manifest_sha256	Hash manifest nhãn được tham chiếu

Đây là đề xuất hợp đồng, không phải tuyên bố các tên trường trên đã được FID-003 phê duyệt.

Điều bắt buộc: FID-006 phải gọi API/schema từ FID-005 và FID-003; không được tạo một cách diễn giải hash riêng.

Canary cần thêm:
- Cùng pixel, khác metadata/encoding: file hash khác, pixel hash giống.
- Khác đúng một pixel: pixel hash khác.
- Đổi mask nhưng giữ nguyên ảnh nguồn: lineage verification thất bại.
- Đổi processor version hoặc transformation config: transformation hash phải thay đổi.
- File thay đổi sau manifest nhưng manifest không đổi: load-time verification phải thất bại.
P0-2. “Dựng lại cạnh” chưa có hợp đồng tái lập đầy đủ
L20 nói parent khai giả là ảnh sạch khác thì dựng lại không ra output_sha256, do đó INCONCLUSIVE R20.

Nhưng điều này chỉ đúng nếu hệ thống có thể tái lập transformation một cách xác định.

FID-003 v1.1 §3.5b đã yêu cầu byte-identical output, nhưng cần khóa thêm:
1. Phiên bản Python và thư viện xử lý ảnh.
2. Decoder/encoder và phiên bản cụ thể.
3. PNG mode, bit depth, metadata/chunk ordering.
4. EXIF orientation và color profile handling.
5. Mask bytes và mask canonicalization.
6. Transformation catalog và config hash.
7. Thứ tự thao tác và tham số xử lý.
Nếu thiếu một trong các yếu tố này, hai lần dựng lại có thể khác bytes dù cùng ý nghĩa hình ảnh. Ngược lại, chỉ so pixel hash có thể không phát hiện thay đổi metadata mà chính sách yêu cầu phải giữ nguyên.

Sửa đề xuất: phân biệt hai kết quả:
- RECONSTRUCTION_VERIFIED: dựng lại đúng theo hợp đồng bytes/pixels/config đã khóa.
- RECONSTRUCTION_INCONCLUSIVE: thiếu dependency, thiếu artifact, không tái lập được hoặc hash không đủ căn cứ.
Không dùng một kết quả LINEAGE_VERIFIED chung để ngầm khẳng định mọi cạnh đã được dựng lại.

Canary bổ sung:
- Cùng input/config, hai process độc lập: kết quả phải giống.
- Khác processor version: không được coi là cùng transformation.
- Thiếu mask artifact: INCONCLUSIVE.
- Mask có hash đúng nhưng gắn với parent khác: từ chối.
- Thiếu transformation catalog entry: INCONCLUSIVE.
P0-3. FID-005 LINEAGE_VERIFIED không đồng nghĩa với FID-006 “đủ điều kiện train”
FID-005 v1.2 có tầng SCHEMA_VALID và LINEAGE_VERIFIED. Nhưng FID-006 đang sử dụng:
provenance.verify_lineage → LINEAGE_VERIFIED


rồi kết hợp với một số điều kiện khác để phát hành vé.

Cần ghi rõ:
- SCHEMA_VALID: dữ liệu đúng cấu trúc.
- LINEAGE_VERIFIED: lineage được xác minh theo phạm vi của provenance.
- TRAIN_ELIGIBLE: kết quả quyết định của toàn bộ train gate, không phải trạng thái provenance.
Không nên tạo một status mới tùy tiện trong RPT-007, nhưng có thể định nghĩa TRAIN_ELIGIBLE là kết quả quyết định nội bộ của train gate, không phải trạng thái thay thế trong thang RPT-007.

Đặc biệt, một ảnh có lineage hợp lệ vẫn có thể:
- Là Gold hoặc dẫn xuất từ Gold.
- Thuộc fold đang chấm.
- Thuộc danh sách drop.
- Có status=REVIEW hoặc FAIL.
- Có provenance hợp lệ nhưng không có quyền sử dụng cho train.
Do đó:

LINEAGE_VERIFIED là điều kiện cần, không phải điều kiện đủ để train.
P0-4. GatePass cần khóa cả nội dung và quyền sử dụng, không chỉ manifest + split
GatePass hiện chứa:
- manifest SHA
- lock SHA
- fold
- danh sách (ID, SHA)
- mục đích
- thời điểm
Tôi đề nghị bổ sung các trường sau:
Trường	Lý do
project_id	Không dùng vé giữa các project
dataset_id / dataset_version	Phân biệt bộ dữ liệu
taxonomy_version	Không dùng nhầm hệ lớp
annotation_policy_version	Khóa ngữ nghĩa nhãn
permission_policy_version	Khóa quy tắc sử dụng
provenance_schema_version	Khóa cách diễn giải lineage
guard_version	Biết bộ luật đã cấp vé
dependency_lock_sha256	Khóa môi trường kiểm tra
entrypoint_id	Biết vé được cấp cho điểm train nào
issued_by / issued_at	Truy vết người và thời điểm

Nếu thiếu những trường này, một vé có thể được dùng trong một ngữ cảnh khác mà các hash hiện có vẫn khớp.

Đặc biệt: không chỉ kiểm tra manifest_sha lúc redeem. Phải kiểm tra quyền sử dụng của từng record và lineage của từng ảnh gốc tại thời điểm loader đọc.
P0-5. GatePass hiện có nguy cơ “dùng một lần” không rõ phạm vi
FID-006 ghi vé đã dùng thì từ chối dùng lại. Nhưng chưa định nghĩa:
- Một vé tương ứng một process hay một lượt train?
- Một lượt train có nhiều worker đọc song song thì sao?
- Worker retry một batch có được đọc lại không?
- Crash sau khi redeem nhưng trước khi train bắt đầu thì vé bị tiêu thụ hay được khôi phục?
- Resume train có được cấp vé mới không?
- Một vé có thể được nhiều worker sử dụng đồng thời không?
Tôi đề nghị phân biệt:
- GatePass: quyền cho một training run cụ thể.
- Redeem session: phiên thực thi của run.
- Worker read authorization: quyền đọc file trong session đó.
Một run có thể có nhiều worker nhưng không thể có hai run độc lập cùng tiêu thụ một vé. Resume phải tạo session mới theo checkpoint lineage, không tái sử dụng vé cũ.

Canary bổ sung:
- Hai process redeem cùng một vé đồng thời: chỉ một run được chấp nhận.
- Crash ngay sau redeem: trạng thái INTERRUPTED, không tự động cấp lại.
- Worker retry trong cùng session: được xử lý theo policy đã khóa.
- Resume với checkpoint không có lineage: từ chối.
P0-6. H3 cần đối chiếu cả ảnh gốc và quan hệ cluster/duplicate
FID-006 hiện nói:
ID train ∩ ID fold chấm = ∅
ID train ∩ ID drop = ∅


Đúng, nhưng chưa đủ nếu chỉ so ID.

FID-005 đã xác định:
- frame_id
- image_content_id
- independence_cluster_id
- source_group_id
- physical_unit_id
H3 phải kiểm tra trên ảnh gốc qua lineage, đồng thời dùng locked split để kiểm tra cluster và duplicate relation.

Ví dụ: một ảnh fold chấm được copy/đổi tên thành ảnh khác, có frame_id mới, nhưng image_content_id giống. So ID đơn thuần không bắt được.

Sửa đề xuất:
- Train roots ∩ eval-fold roots = ∅.
- Train roots ∩ drop roots = ∅.
- Train image_content_id không được giao với eval/drop theo quy tắc exact duplicate đã khóa.
- Không để derived child của eval/drop vào train.
- independence_cluster_id phải khớp locked split.
- Không tự suy ra cluster từ filename hoặc source_video.
Không gộp physical_unit_id chỉ vì hai ảnh trùng pixel. Đây là các khái niệm khác nhau.
P0-7. freeze Gold chưa đủ rõ về annotation lineage và quyền sử dụng
FID-006 yêu cầu human_created có bằng chứng mới được đóng băng Gold độc lập. Đây là quyết định hợp lý, nhưng cần tránh đánh đồng:
- human_created
- human_corrected_model_draft
- model_draft
- imported_external
- unknown_origin
Nguồn nhãn là một thuộc tính của annotation lineage, không phải chỉ một trường do người nhập tự khai.

Cần xác định bằng chứng tối thiểu cho human_created:
- Task/CVAT ID.
- Annotation history hoặc audit trail.
- Actor và timestamp.
- Annotation version.
- Không có model draft ancestry.
- Hash ảnh tại thời điểm gán nhãn.
- Taxonomy và annotation policy version.
Nếu không có bằng chứng, unknown_origin, không được tự nâng thành human_created.

Ngoài ra, freeze không nên tự cấp quyền SCORING_AUTHORIZED. Gold được freeze chỉ có nghĩa là nội dung và ngữ nghĩa đã khóa; quyền đọc phải do campaign riêng cấp.
P0-8. read_for_scoring cần ràng buộc checkpoint thật và không chỉ cấu hình khai báo
FID-006 đã nói khóa checkpoint, prompt, preprocessing, taxonomy, scoring config. Nhưng phải phân biệt:
- Checkpoint được khai trong config.
- Checkpoint bytes thực sự được load.
- Checkpoint lineage thực tế.
- Checkpoint có bị lựa chọn/tuning trên Gold hay không.
R23/R26 yêu cầu kiểm checkpoint thật được nạp và kiểm selection lineage. Một model có thể có hash hợp lệ nhưng đã được chọn sau khi xem kết quả Gold.

Vì vậy campaign phải bind tối thiểu:
- checkpoint_file_sha256
- checkpoint_lineage_id
- training_manifest_sha256
- training_fold_lock_sha256
- model_selection_record_sha256
- prompt_hash
- preprocessing_config_hash
- taxonomy_version
- annotation_policy_version
- scoring_config_hash
- gold_manifest_sha256
- campaign_id
score_gold phải xác minh đúng checkpoint đang được load, không lấy hash từ config làm bằng chứng duy nhất.

3. P0 — Các điểm giao trực tiếp với FID-003 cần khóa thêm
P0-9. FID-003 một parent image không có nghĩa là chỉ có một artifact đầu vào
FID-003 v1.1 quy định mỗi derived image có đúng một parent_image_id. FID-006 dùng điều đó để lần ngược ảnh gốc. Tôi đồng ý, nhưng cần làm rõ hai loại quan hệ:
- Image parent: đúng một ảnh cha, dùng để xác định nguồn ảnh và kế thừa role/permission.
- Transformation artifacts: mask, processor config, model revision, prompt/config và các artifact khác tham gia tạo ảnh đầu ra.
Mask không phải parent image thứ hai. Nhưng mask vẫn phải có lineage riêng: được tạo từ ảnh nào, bằng phiên bản nào, hash nào, có bị thay thế không.

Nếu chỉ xác minh parent image mà không xác minh nguồn mask, L20 vẫn có thể bị qua bằng một mask hợp lệ về cấu trúc nhưng lấy từ ảnh khác.

Yêu cầu sửa: verify_edge() phải xác minh đồng thời parent image, mask artifact, transformation catalog/config và output. Một parent image duy nhất không được hiểu thành “chỉ cần kiểm một file đầu vào”.
P0-10. Kế thừa role/permission phải là quy tắc cứng, không chỉ kiểm tra source_video
FID-003 quy định role của derived image kế thừa từ root. FID-006 có kiểm fold qua _root, nhưng chưa diễn đạt đầy đủ việc kế thừa quyền sử dụng.

Ví dụ:
- Root là Gold → child vẫn là Gold, dù child tự khai development.
- Root thuộc scoring fold → child vẫn thuộc scoring fold.
- Root thuộc drop → child vẫn thuộc drop.
- Root có permission hạn chế → child không được tự nâng permission.
- Một lineage có nhiều root hoặc không truy được root → INCONCLUSIVE, không được chọn root “có vẻ sạch”.
Đề nghị: có một hàm duy nhất trả về effective_role, effective_fold, effective_permission và root_set từ lineage đã xác minh. Không cho từng module tự tính các giá trị này.
P0-11. status=PASS là chất lượng mask, không phải quyền train
FID-003 đã phân biệt chất lượng mask với việc ảnh có được phép dùng hay không. FID-006 hiện yêu cầu derived record phải có status == PASS, đúng, nhưng cần ghi rõ điều kiện này chỉ là một trong các điều kiện.

PASS không chứng minh:
- Không mất defect.
- Không nhiễm Gold.
- Không thuộc fold đang chấm.
- Annotation hợp lệ.
- Provenance đầy đủ.
- Được phép train.
Cổng phải kiểm riêng mask_status, lineage, role, permission, annotation policy và fold. Không được tạo suy luận kiểu PASS ⇒ trainable.
P0-12. source_sha256 trong FID-003 schema hiện được FID-006 sử dụng như một hợp đồng đã hoàn chỉnh
FID-006 nói schema dẫn xuất là một nguồn duy nhất từ FID-003 v1.1, nhưng FID-003 v1.1 vẫn DRAFT và trường hash đang cần chỉnh để tương thích FID-005 v1.2.

Vì vậy, câu “schema dẫn xuất = FID-003 v1.1 §3.5 + §3.5b” chưa đủ an toàn để code cứng ngay.

Sửa đề xuất: FID-006 tham chiếu FID-003 approved schema version khi được phê duyệt; trước thời điểm đó, implementation chỉ được làm adapter/test contract, không tự đóng đinh tên trường hash đang tranh chấp. FID-003 và FID-005 phải thống nhất schema trước khi bật train gate thật.

4. P1 — Những điểm nên chỉnh để tránh hiểu sai khi triển khai
#	Vị trí	Vấn đề	Chỉnh sửa đề nghị
P1-1	§3.2 H1	“Dựng lại từng cạnh” chưa chỉ rõ dựng lại từ artifact nào	Định nghĩa verify_edge(parent, mask, transformation, output) và kết quả có mã lỗi cụ thể
P1-2	§3.2 H2	gold_protected chưa có schema/version/hash contract	Khóa danh sách Gold roots bằng immutable manifest/version; không chỉ là tập ID trong bộ nhớ
P1-3	§3.3 bước 1	Kiểm SHA lock và manifest cùng SHA dữ liệu nguồn chưa định nghĩa canonical payload	Chỉ rõ hash bao gồm trường nào, serialization chuẩn nào, version nào
P1-4	§3.3 bước 4	Băm lại toàn bộ manifest rồi bước 6 băm khi đọc có thể tạo hai lần kiểm tra khác nhau	Giữ cả hai: bước 4 là preflight snapshot; bước 6 là kiểm bytes thực sự được loader tiêu thụ
P1-5	§3.3 bước 6	Chưa mô tả loader trả bytes đã băm hay mở lại file sau khi băm	Loader phải băm chính bytes sẽ giải mã; không hash một lần rồi mở lại đường dẫn lần hai
P1-6	§3.3 bước 6	“Dừng cả lượt” cần hành vi với worker/batch đã đọc	Hủy session, không phát hành kết quả train hợp lệ; log worker và batch đã giải phóng
P1-7	§3.3 điểm vào	guard_points.yaml chưa có schema cho trạng thái điểm vào	Mỗi entry cần ID, loại, callable/CLI, owner, guard contract, test mutation, status
P1-8	§3.3 AST scan	AST scan không chứng minh không có đường đọc ảnh ngoài danh sách	Kết hợp runtime instrumentation, monkeypatch/open tracing, test process và scan import; ghi giới hạn rõ
P1-9	§3.1 store	Hard link/junction trên Windows có hành vi phức tạp	Kiểm tra file identity/handle và volume/file ID; chỉ kiểm canonical path là chưa đủ
P1-10	§3.1 StateLog	Hash chain không ngăn admin sửa toàn bộ log và tính lại chain	Đã nêu tamper-evident, nhưng cần external checkpoint/anchor nếu muốn phát hiện rewrite toàn bộ
P1-11	§3.1 gold	close_campaign chưa quy định trạng thái và xử lý campaign crash	Định nghĩa OPEN / INTERRUPTED / CLOSED và điều kiện chuyển trạng thái; không tự mở lại
P1-12	§5 L17	Ghi rõ “hiện lọt” nhưng dùng xfail chặt dễ khiến CI xanh	Tách KNOWN_LIMITATION khỏi pass/fail; không để xfail làm mất cảnh báo trong báo cáo
P1-13	§5 L23	“PNG ↔ JPEG không mất” không phải lúc nào cũng giữ pixel	Đổi tên canary thành re-encode giữ nguyên pixel; kiểm pixel hash, không khẳng định mọi JPEG đều lossless
P1-14	§5 G5	Gộp nhiễm train, model selection trên Gold và lineage không rõ vào một mã	Giữ R23/R26 riêng trong kết quả; tránh một canary báo một mã chung làm mất nguyên nhân
P1-15	§4 T5a–T5d	“Ảnh LineVue còn lại qua cổng” có thể bị hiểu là toàn bộ ảnh không Gold đều trainable	Ghi rõ qua kiểm tra gate ≠ tự động đưa vào train; permission, label, split và quality vẫn phải đạt
P1-16	§2 thứ tự làm	Làm store/gold sau train_gate có thể tạo dependency ngược nếu GatePass cần StateLog	Tách interface/contract trước; triển khai store primitive + StateLog tối thiểu trước GatePass, rồi hoàn thiện module sau

Một điểm riêng về T5: 2.241 ảnh LineVue là inventory đầu vào, không phải 2.241 ảnh đã đủ điều kiện train. T5d phải báo cáo ba tập riêng: eligible, rejected và inconclusive, kèm ID/hash/reason. Không chỉ xuất danh sách ảnh “còn lại”.

5. Những mâu thuẫn hoặc điều kiện chưa được xử lý giữa ba FID
Chủ đề	FID-003	FID-005 v1.2	FID-006 v0.4	Việc cần làm
Hash ảnh	source_sha256, output_sha256	file_sha256, image_content_id	dùng lại source_sha256, output_sha256	Chuẩn hóa namespace file/pixel hash
Lineage	Một parent, dựng lại tất định	LINEAGE_VERIFIED	H1 dựng lại cạnh	Định nghĩa cùng một verification contract
Mask	Mask gắn ảnh nguồn	Prep kiểm manifest/hash	H1 kiểm mask khi dựng lại	Xác minh cả mask artifact và parent
Role	Kế thừa từ root	Manifest/split/role	H3 qua _root	Một hàm tính effective role/fold/permission
PASS	Chất lượng mask	Prep chỉ nhận PASS	Train gate đòi PASS	Ghi rõ PASS không phải permission
Gold	Gold-derived vẫn Gold	Gold manifest/hash	gold_protected + campaign	Một Gold root registry có version/hash
Provenance	Derived manifest	LINEAGE_VERIFIED	Gate yêu cầu LINEAGE_VERIFIED	Không đồng nhất lineage với train eligibility
TOCTOU	Deterministic output	Revalidate bytes khi load cần được thực thi	GatePass + hash khi đọc	Loader băm chính bytes được giải mã
Fold	Derived kế thừa fold	Locked split/cluster	H3 theo root ID	Kiểm thêm duplicate/cluster relation
Dependency	FID-003 v1.1 DRAFT	FID-005 v1.2 APPROVED spec	FID-006 DRAFT	Không code cứng hợp đồng FID-003 chưa duyệt


6. Các lỗi logic ngay trong bộ test — cần sửa trước khi giao Claude code
Có một số chỗ trong §5 hiện tự mâu thuẫn:

A. T2 yêu cầu 100% canary chặn đúng, nhưng L17 được ghi nhận là “hiện lọt” và xfail.

Hai điều này không thể cùng đúng nếu L17 vẫn thuộc mẫu số T2.

Tôi đề nghị phân loại ma trận thành:
- ENFORCEMENT_CANARY: phải đỏ đúng mã vi phạm.
- POSITIVE_CONTROL: phải PASS.
- KNOWN_LIMITATION: chưa chặn được, phải hiện rõ trong report, không được tính xanh.
- MUTATION_CANARY: bỏ từng guard phải làm test thất bại.
L17 thuộc KNOWN_LIMITATION, không được tính là canary enforcement đã đạt. FID-006 không thể báo T2 100% nếu còn limitation này chưa được xử lý hoặc chưa có phạm vi loại trừ được Andy phê duyệt.

B. L19 và L20 đang gộp hai loại lỗi khác nhau.
- Thiếu schema/transformation: lỗi bằng chứng hoặc cấu trúc.
- Có schema nhưng dựng lại không khớp: lỗi xác minh nội dung/dòng dõi.
Nên ghi mã nguyên nhân riêng, nhưng cùng kết quả cuối là không được vào train. Không nhất thiết mọi trường hợp đều phải trả đúng một mã R20 nếu có bằng chứng cho một vi phạm khác rõ ràng hơn.

C. L8/L9 “manifest cha bị sửa” chưa đủ cụ thể.

Phải phân biệt:
- Hash manifest cha không khớp.
- Manifest cha bị thay thế bằng manifest khác hợp lệ.
- Manifest cha vẫn nguyên nhưng file ảnh cha đã thay đổi.
- Artifact transformation/mask bị thay đổi.
- Manifest và artifact cùng bị thay đổi.
Không được để trường hợp thiếu bằng chứng rơi vào PASS.

D. P4 và P5 chưa phải đối chứng PASS thực sự.

P4 diagnostic_only và P5 thiếu provenance đều phải bị từ chối. Chúng là negative controls cho quyền sử dụng, không phải positive controls.

Đối chứng PASS thật sự nên là ảnh train sạch, lineage hợp lệ, permission hợp lệ, split hợp lệ và loader đọc đúng bytes. P1–P3 có thể dùng làm positive controls nếu thỏa đủ các điều kiện này.

E. W7 phải kiểm tra identity của file được mở, không chỉ đường dẫn.

Thay symlink/junction sau preflight có thể được phát hiện nếu loader mở file theo đường dẫn rồi kiểm tra identity/bytes của handle thực tế. Nếu chỉ resolve path một lần, sau đó mở lại path, vẫn còn khoảng TOCTOU.

7. Thứ tự triển khai tôi khuyến nghị
Tôi sẽ điều chỉnh thứ tự trong §2. Không nên làm train_gate trước khi có các primitive mà nó phụ thuộc.
1. Chốt hợp đồng chung FID-003 / FID-005 / FID-006
   
   Khóa hash namespace, derived schema, lineage edge, role inheritance, permission và transformation catalog. Chưa cần code train.
2. Hoàn thiện store tối thiểu và StateLog
   
   Project isolation, atomic append, sequence/hash chain, event identity và kiểm tra đường dẫn/file identity. Đây là nền để ghi vé và log Gold.
3. Vá leak_guard H1–H3
   
   Xác minh full ancestry, kiểm từng cạnh, xác minh mask artifact, root role/permission và Hydro fold theo ảnh gốc + duplicate/cluster relation.
4. Hoàn thiện gold
   
   freeze, verify_frozen, preflight_score, campaign, record_access, read_for_scoring, close_campaign. Phân biệt freeze nội dung với quyền đọc.
5. Làm train_gate và GatePass
   
   Vé được cấp từ kết quả kiểm tra bất biến; redeem có kiểm tra sổ; session và worker authorization được định nghĩa; loader băm chính bytes sẽ giải mã.
6. Nối điểm vào và kiểm tra mutation
   
   Nối import_data, score_gold, gold_task, rồi đăng ký các điểm vào còn lại. Không tuyên bố ENFORCED cho điểm vào chưa được nối.
7. Hoàn thiện project, decide, split_audit
   
   Chỉ sau khi các contract và storage primitive đã ổn định.
Thứ tự này khác đề xuất hiện tại ở một điểm: không nên phát triển GatePass dựa trên một StateLog chưa đủ khả năng ghi vé nguyên tử và chống dùng vé đồng thời. Có thể viết test contract cho GatePass trước, nhưng implementation phải chờ primitive cần thiết.
8. Quyết định đề xuất cho Andy
Câu hỏi §6	Khuyến nghị của tôi
1. Phạm vi module, không chép split, thêm train_gate	Duyệt, nhưng chỉnh dependency/order như §7
2. Vá H1–H3, xác minh cạnh và fold theo root	Duyệt, bổ sung mask artifact, permission và duplicate/cluster
3. GatePass + redeem + hash khi đọc	Duyệt có điều kiện, sau khi chốt P0-1 đến P0-6
4. Canary T1–T7	Duyệt có điều kiện, sửa phân loại canary và mâu thuẫn T2/L17
5. ACL Windows	Duyệt hoãn, đúng mô hình đe dọa đã ghi; phải ghi thành việc môi trường riêng trước khi dùng Gold thật
6. Một chiến dịch, mỗi ảnh giải phóng một lần	Duyệt có điều kiện, phải định nghĩa crash, retry, worker và campaign interruption
7. Đo chi phí hash	Duyệt, không được bỏ kiểm bytes thực tế
8. Ảnh re-encode có thể lọt	Chấp nhận là limitation được công khai, không được báo toàn bộ leakage guard đã hoàn chỉnh
9. Gold LineVue chưa có	Duyệt, test dựng chỉ chứng minh logic, không chứng minh dữ liệu Gold thật
10. Dựng lại chưa tất định	Duyệt nguyên tắc fail-closed, nhưng phải khóa dependency/artifact contract trước
11. Chi phí dựng lại	Duyệt đo ở T7, không được thay bằng tự khai lineage

9. Trạng thái cuối cùng tôi đề nghị
ALN-FID-006 v0.4
REVISE

Không bắt đầu implementation theo nguyên văn v0.4.
- Phạm vi và kiến trúc tổng thể: chấp nhận.
- Các quyết định H1–H3, GatePass, campaign, logging: giữ.
- P0-1 đến P0-12: cần sửa hoặc có hợp đồng phụ thuộc được duyệt trước khi code.
- P1: chỉnh trong bản sửa tiếp theo.
- Status vẫn là DRAFT; chưa có cơ sở chuyển APPROVED.

Quan trọng nhất, cần giữ ranh giới giữa ba kết quả:
1. FID-003: tạo derived artifact và khai báo lineage đúng.
2. FID-005: xác minh schema, manifest, provenance và dữ liệu theo contract.
3. FID-006: thực thi quyền sử dụng dữ liệu, chặn lineage/fold leakage, cấp và redeem quyền train.
Không module nào được tự tuyên bố thay cho hai module còn lại.

Và sau khi code xong FID-006, R20/R31/R25/R18 vẫn phải theo thang RPT-007: IMPLEMENTED_UNWIRED nếu train thật chưa gọi redeem; chỉ chuyển ENFORCED khi mọi điểm vào thực tế đã được nối và mutation test chứng minh không thể đi vòng. VERIFIED còn đòi bằng chứng chạy trên dữ liệu thật tương ứng; thiếu dữ liệu thì SKIPPED_NO_DATA, không phải DONE.

Khuyến nghị thực tế: sửa FID-006 thành v0.5, đồng thời cập nhật FID-003 v1.1 để thống nhất hash và artifact lineage trước khi bắt đầu code. Không cần viết lại toàn bộ FID-006; giữ cấu trúc v0.4 và tập trung sửa các hợp đồng P0. Đây là cách ít làm xáo trộn những quyết định đã thống nhất nhất.