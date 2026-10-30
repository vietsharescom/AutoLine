Tôi đồng ý với hướng chuyển từ “cố gắng xử lý mọi rủi ro” sang “dùng code chặn một tập rủi ro có tác động cao, chi phí kiểm soát thấp và có thể cưỡng chế”. Đây là quyết định thực tế hơn cho AutoLine.

Đánh giá sơ bộ: đề xuất này tốt về kiến trúc và tư duy enforcement, nhưng chưa nên APPROVE nguyên trạng. Có 5 điểm P0 cần chỉnh trước khi giao code. Nếu không, ta có thể tạo ra một leak_guard.py rất nghiêm nhưng vẫn chặn sai, bỏ lọt đường vào, hoặc làm mất khả năng tái lập thí nghiệm.

Điểm quan trọng nhất: không cần code hóa cả 39 rủi ro. Cần code hóa những luật có thể kiểm tra tự động và có thể ngăn vi phạm tại đúng điểm thực thi. Những rủi ro còn lại phải được ghi nhận là giới hạn, không giả vờ rằng đã được giải quyết.
1. Đánh giá phạm vi 7 bộ chặn
Bộ chặn	Đánh giá	Khuyến nghị
LG-1 — đầu vào sạch	Rất đáng làm	Giữ, nhưng sửa định nghĩa prompt bất biến
LG-2 — sổ video gold	Ưu tiên cao nhất	Giữ, bổ sung kiểm tra lineage và nguồn checkpoint
LG-3 — cổng dữ liệu	Đáng làm	Giữ, nhưng không mặc định loại old_defect_folder khỏi mọi mục đích
LG-4 — chọn và so	Đúng hướng	Giữ, bổ sung định nghĩa selection/evaluation rõ ràng
LG-5 — sổ đọc gold	Cần thiết	Giữ, nhưng phân biệt holdout một lần với gold decision nhiều lần
LG-6 — sổ anchor	Cần thiết	Giữ, cần kiểm tra nguồn ảnh dẫn xuất và phạm vi fold
LG-7 — fit và gold trắng	Rất quan trọng	Giữ, nhưng phải phân biệt fit, transform và annotation

Tôi sẽ không mở rộng thêm thành 10–15 bộ chặn. Bảy bộ là đủ để quản lý. Nên tập trung làm đúng bảy bộ này.
2. Năm điểm P0 cần sửa
P0-1. preflight() chưa đủ nếu caller tự khai báo context
Thiết kế hiện tại:
preflight(kind, ctx)



có một điểm yếu: nếu ctx do chính lệnh train hoặc VLM truyền vào tự tạo, caller có thể vô tình hoặc cố ý bỏ thiếu thông tin.

Ví dụ:
ctx = {    "train_videos": [],    "model_id": "model_x"}



Guard thấy danh sách rỗng và có thể cho qua, dù model thực tế đã được train trên ảnh thuộc video gold.

Nguyên tắc sửa: Guard phải đọc provenance từ manifest/artifact đáng tin cậy, không tin những trường do caller tự khai báo.

Tôi đề nghị:
- preflight() nhận ID của manifest/model artifact.
- Guard tự đọc và xác minh manifest.
- Manifest phải có hash và schema version.
- Các ảnh dẫn xuất phải truy được lineage về ảnh nguồn.
- Không truy được lineage → INCONCLUSIVE, dừng.
- Caller không được tự truyền train_videos=[] để chứng minh model sạch.
Đây là khác biệt giữa kiểm tra một lời khai và kiểm tra bằng chứng.
P0-2. LG-2: train_videos chưa đủ để chứng minh checkpoint sạch
Đây là bộ chặn quan trọng nhất.

Bạn đề xuất:
train_videos:
  - cable_1_A01
  - cable_2_B02


Cách này hữu ích, nhưng chỉ chứng minh được nguồn video nếu danh sách được tạo từ toàn bộ dữ liệu thực sự dùng để train.

Nó chưa chứng minh được:
- Ảnh crop có nguồn từ video nào.
- Pseudo-label được sinh từ ảnh nào.
- Checkpoint kế thừa từ checkpoint nào.
- Model đã được fine-tune từ model có provenance không rõ hay chưa.
- Dataset đóng gói có chứa ảnh gold hay không.
Tôi đề nghị provenance của model có cấu trúc tối thiểu như sau:
Trường	Ý nghĩa
model_id	ID checkpoint
parent_model_ids	Các checkpoint dùng để khởi tạo / fine-tune
training_manifest_sha256	Hash manifest train thực tế
training_image_count	Số ảnh thực tế đã dùng
source_video_set	Tập video truy ngược từ manifest
source_lineage_complete	Có truy được toàn bộ nguồn không
training_code_version	Phiên bản code train
pretrained_source	Model pretrained ban đầu
provenance_status	CLEAN_PROVEN / CONTAMINATED / UNKNOWN_PROVENANCE

Điểm quan trọng: source_video_set phải được tính từ manifest, không phải do người chạy khai báo.

Về LVL-EXP-056: theo đề xuất mới, checkpoint này được ghi CONTAMINATED với new_inspection_09. Nếu bằng chứng này đã được xác minh, nó không còn đủ điều kiện làm Baseline A hợp lệ trên gold. Có thể giữ để đối chiếu lịch sử hoặc thử nghiệm diagnostic, nhưng không được đưa vào bảng kết quả gate.

Ngoài ra, cần tách zero-shot pretrained khỏi model có provenance nội bộ.

train_videos: [] không đồng nghĩa với CLEAN_PROVEN. Model pretrained bên ngoài có thể đã tiếp xúc dữ liệu công khai mà ta không biết. Nên ghi:
provenance_status: EXTERNAL_PRETRAIN_UNVERIFIED


và cho phép chạy theo chính sách riêng của QĐ 29, đồng thời gắn giới hạn R24 vào báo cáo. Không được biến trạng thái này thành CLEAN_PROVEN.
P0-3. LG-1: mã mờ và prompt bất biến đang gộp hai vấn đề
Tôi đồng ý với opaque_image_id, nhưng cần sửa cách định nghĩa.

Hiện tại:
opaque_image_id = "img_" + sha256(ảnh)[:16]



Có ba vấn đề.

Thứ nhất — hash bytes và hash nội dung ảnh khác nhau.

Cùng một ảnh có thể được lưu dưới dạng PNG và JPEG, hoặc được encode lại. Hash file sẽ khác dù nội dung hình ảnh gần như giống nhau.

Nên có hai hash riêng:
- source_file_sha256: định danh chính xác file nguồn.
- canonical_pixel_sha256: định danh pixel sau giải mã và chuẩn hóa theo quy tắc cố định.
opaque_image_id nên được tạo từ canonical pixel hash hoặc từ ID ngẫu nhiên được quản lý trong manifest. Không nên dùng 16 ký tự đầu của hash mà không có kiểm tra collision.

Thứ hai — đổi định dạng không tự động loại bỏ metadata.

Cần quy định việc decode và re-encode phải loại bỏ metadata không cần thiết, chẳng hạn EXIF, tên nguồn hoặc comment chứa đường dẫn. Định dạng đầu ra, kích thước, màu và chính sách xử lý alpha phải cố định.

Thứ ba — prompt giống nhau không chứng minh toàn bộ request giống nhau.

Cần kiểm tra cả payload gửi đi:
- system prompt.
- user prompt.
- image metadata.
- tên file / MIME type.
- đường dẫn.
- các trường bổ sung trong API request.
- log và cache key.
Tôi đề nghị đổi bất biến thành:
Với hai ảnh có cùng cấu hình gọi VLM, nội dung request được phép khác nhau ở pixel payload và opaque ID; mọi trường metadata, prompt template, system instruction và thông tin ngữ cảnh khác phải giống nhau, không phụ thuộc nhãn hoặc nguồn ảnh.

T2 hiện tại nên kiểm tra cả prompt lẫn payload, không chỉ chuỗi prompt.

Một giới hạn cần ghi rõ: LG-1 chặn thông tin nhãn lọt qua metadata và đường dẫn; nó không thể chứng minh mô hình không suy ra lỗi từ chính nội dung pixel. Đó là nhiệm vụ của đánh giá mô hình, không phải leakage guard.
P0-4. LG-5: quy tắc đọc holdout đang có khả năng mâu thuẫn
Bạn viết:
- gold_role = holdout: đã có một dòng đọc thì lần hai dừng.
- Đổi cấu hình sau khi đọc: ghi changed_after_read, không tự chặn vì gold decision được chấm nhiều lần.
Hai câu này cần phân biệt rõ.

Nếu holdout chỉ được chấm một lần, thì không thể vừa cho phép chấm nhiều lần với cấu hình khác, vừa tuyên bố giữ được tính độc lập của holdout.

Tôi đề nghị tách ba hành động:
Hành động	Chính sách
score_holdout	Chỉ một lần cho một release/evaluation campaign
view_existing_report	Cho phép xem lại báo cáo đã có, không đọc lại ảnh hoặc tính lại điểm
rescore_holdout	Mặc định từ chối; chỉ tạo campaign mới khi Andy phê duyệt và ghi rõ holdout đã bị tiếp xúc

Nếu có thay đổi model, threshold, config hoặc preprocessing sau khi đã xem holdout, lần chấm sau không còn là đánh giá độc lập ban đầu.

Tôi cũng đề nghị log thêm:
- evaluation_campaign_id.
- model_sha256.
- config_sha256.
- manifest_sha256.
- result_artifact_sha256.
- result_recipients.
changed_after_read phải được hiển thị rõ trong báo cáo, không được chỉ nằm trong JSON log.

Không có code nào ngăn được con người nhớ kết quả đã xem. Vì vậy LG-5 là cơ chế kiểm soát truy cập và lưu dấu, không phải cơ chế xóa ảnh hưởng của con người.
P0-5. LG-7: fixed: true và annotation_origin: human_blank không nên là bằng chứng tự khai
Hai trường này có thể bị dùng sai.

Ví dụ:
fixed: true


không chứng minh tham số thực sự được xác định trước khi xem dữ liệu. Một tham số được fit trên toàn bộ dataset vẫn có thể bị khai báo fixed: true.

Tương tự:
annotation_origin: human_blank


không chứng minh người gán nhãn chưa từng nhìn thấy draft của mô hình.

Tôi đề nghị:
- Tham số cố định phải thuộc cấu hình đã version hóa và khóa hash trước khi chạy.
- Tham số fit phải có fit_image_ids và manifest nguồn.
- Task gold phải lưu snapshot trạng thái CVAT lúc tạo: số annotation bằng 0, task ID, image manifest hash và timestamp.
- Sau đó ghi lịch sử thay đổi annotation.
- Quy trình gold phải ghi nhận độc lập việc người gán nhãn không xem draft; code chỉ xác minh được một phần của quy trình này.
Không nên để một trường boolean tự khai là bằng chứng duy nhất để vượt guard.

3. Ba điểm P1: không cần viết lại kiến trúc, nhưng cần chỉnh trước khi triển khai
P1-1. T14 quét AST không chứng minh mọi điểm vào đều được bảo vệ
Tôi đồng ý cần test_guard_wiring.py. Nhưng quét AST và đối chiếu guard_points.yaml chỉ là một lớp kiểm tra.

Nó có thể bỏ sót:
- Hàm gọi gián tiếp qua wrapper.
- Hàm được tạo động.
- Entry point nằm ngoài src/autoline/.
- API hoặc CLI gọi trực tiếp module cấp thấp.
- Test khai báo điểm vào nhưng không thực sự chạy đường đi đó.
Nên kết hợp ba lớp:
1. Registry: khai báo danh sách entry point được phép.
2. Static test: quét AST để tìm entry point mới hoặc đường gọi không được khai báo.
3. Runtime integration test: gọi thực tế từng entry point và xác minh guard được gọi trước hành động nhạy cảm.
Quan trọng hơn, các thao tác nhạy cảm nên được đặt sau một API có kiểm soát. Không nên để code có thể gọi thẳng train(), score_gold() hoặc gửi request VLM mà không qua lớp bảo vệ.

T14 cần kiểm tra cả trường hợp một entry point đã khai báo nhưng bị sửa code để bỏ lời gọi preflight().
P1-2. LG-4: diagnostic-only không nên bị cấm khỏi mọi hoạt động so sánh
Bạn viết:
diagnostic_only: true → kind = compare dừng.

Tôi đồng ý không để kết quả diagnostic lọt vào bảng so sánh mô hình chính thức. Nhưng không nhất thiết phải cấm việc so sánh các kết quả diagnostic với nhau.

Nên phân biệt:
- official_model_comparison: chỉ nhận kết quả hợp lệ, không diagnostic.
- diagnostic_analysis: cho phép so sánh các thử nghiệm chẩn đoán, nhưng kết quả không được chuyển vào leaderboard, model selection hoặc customer gate.
Như vậy vẫn giữ được giá trị của các thí nghiệm đo leakage mà không làm bẩn kết quả chính thức.
P1-3. LG-3: old_defect_folder nên được quarantine trước khi quyết định loại
Tôi đồng ý không cho 39 ảnh này vào gold khi nguồn gốc chưa rõ.

Nhưng việc cho phép train sau khi chuẩn hóa cỡ và định dạng chưa đủ. Chuẩn hóa ảnh không giải quyết được:
- Chúng có trùng với tập ảnh khác không.
- Có cùng video với gold không.
- Nguồn nhãn có hợp lệ không.
- Có thuộc tập dùng để phát triển model trước đó không.
Đề nghị trạng thái mặc định là QUARANTINED, chỉ được đưa vào một mục đích cụ thể sau khi xác minh provenance, trùng ảnh và nguồn nhãn.

Đừng biến normalized=true thành giấy phép cho ảnh đi vào train.

4. Một số vấn đề trong tiêu chí nghiệm thu và bộ test
4.1. Không nên dùng “100% canary đỏ” làm tiêu chí duy nhất
Tôi đồng ý 100% canary phải đỏ. Nhưng cần định nghĩa mẫu số cho chính xác.

Hiện T9 gộp ba rủi ro R25 / R18 / R21. T12 gộp R30 / R40. T13 gộp R32 / R33 / R29.

Nếu một test dừng vì R25 thì chưa chứng minh R18 và R21 cũng được chặn.

Tôi đề nghị dùng ma trận:
Luật	Canary vi phạm riêng	Điểm vào cần kiểm	Kết quả
R16	T1, T2, T3	VLM local, VLM API	Đỏ đúng R16
R17	T4	VLM, log, cache	Đỏ đúng R17
R20	T5, T6	train, pseudo-label	Đỏ đúng R20
R31	T7	pseudo-label, train	Đỏ đúng R31
R23	T8	score_gold	Đỏ đúng R23
R25	T9a	import label, train	Đỏ đúng R25
R18	T9b	import_data, gold_task, train	Đỏ đúng R18
R21	T9c	import_data	Đỏ đúng R21
R26	T10a	score_eval, selection	Đỏ đúng R26
R35	T10b	compare	Đỏ đúng R35
R27	T11	score_gold, read_for_scoring	Đỏ đúng R27
R30	T12a	VLM anchor	Đỏ đúng R30
R40	T12b	VLM anchor	Đỏ đúng R40
R32	T13a	fit preprocessing	Đỏ đúng R32
R33	T13b	augmentation	Đỏ đúng R33
R29	T13c	gold_task	Đỏ đúng R29

Đây không có nghĩa phải viết 16 bộ test lớn. Có thể dùng fixture và helper chung. Nhưng mỗi luật phải có ít nhất một tình huống vi phạm riêng, và phải chứng minh đúng mã lỗi được phát ra.
4.2. T14 cần kiểm tra ma trận entry point × guard
Tôi muốn sửa tiêu chí T14 thành:
- Mỗi entry point nhạy cảm đã đăng ký phải có ít nhất một integration test.
- Test xác nhận preflight được gọi trước hành động.
- Test xác nhận nếu guard ném lỗi thì hành động không được thực thi.
- Entry point mới chưa khai báo phải làm CI đỏ.
- Entry point đã khai báo nhưng bỏ lời gọi guard cũng phải làm CI đỏ.
Ví dụ:
Entry point	Guard bắt buộc
vlm_call	LG-1, LG-6
train	LG-2, LG-3, LG-7
pseudo_label	LG-2
score_eval	LG-4
score_gold	LG-2, LG-5
compare	LG-4
import_data	LG-3
gold_task	LG-3, LG-7

Bảng này chỉ là khung. Khi viết code cần liệt kê cả các đường gọi thực tế, không chỉ 8 giá trị kind.
4.3. Tiêu chí 0 vi phạm trên 7.039 ảnh cần tách thành hai phép đo
Phép cộng của bạn đúng:
\[
2.241 + 4.798 = 7.039
\]

Nhưng không nên gọi đây là một manifest train hợp lệ duy nhất.

Cần phân biệt:
- Raw inventory: toàn bộ ảnh nguồn.
- Training-eligible manifest: ảnh được phép dùng để train.
- Gold manifest: ảnh thuộc vùng bảo vệ.
- Quarantined manifest: ảnh chưa đủ bằng chứng để sử dụng.
Nếu 420 ảnh ni_09 và ni_14 được coi là gold ứng viên, chúng phải được loại khỏi training-eligible manifest. Kiểm tra trên raw inventory có thể xác nhận bộ chặn nhận diện đúng ảnh, nhưng không thể dùng raw inventory để tuyên bố preflight(train) có 0 vi phạm.

Ngoài ra, tiêu chí mã mờ phải phân biệt:
- Hai file khác nhau nhưng cùng nội dung ảnh: cùng canonical ID là hợp lệ nếu ID định danh nội dung.
- Hai nội dung pixel khác nhau nhưng cùng opaque ID: collision, phải dừng.
Không được coi mọi trường hợp ID lặp là lỗi.

5. R40 cần được chính thức hóa
LG-6 đưa R40 vào, nhưng danh mục RPT-007 hiện có 39 mục. Đây là một thay đổi phạm vi.

Tôi không phản đối thêm R40. Nhưng cần làm rõ:
- R40 là rủi ro mới hay một phần mở rộng của R30?
- Căn cứ nào từ FID-007 §3.5?
- Vì sao cần mã riêng?
- Canary nào kiểm tra riêng R40?
- R40 có thuộc SRS hay chỉ là luật triển khai?
Không nên đưa một mã rủi ro mới vào code rồi để nó không có định nghĩa chính thức trong risk register.

Nếu R40 thực chất chỉ là trường hợp audience: human của anchor, có thể gộp vào R30. Nếu nó là một cơ chế độc lập, giữ R40 và cập nhật RPT-007.

6. Thứ tự triển khai: tôi đồng ý làm ngay, nhưng cần hiểu đúng trạng thái từng đợt
Đề xuất A → B → C → D hợp lý về phụ thuộc. Tuy nhiên, có một điểm cần nhấn mạnh:

Đợt A chưa làm AutoLine được bảo vệ khỏi leakage.

Đợt A chỉ tạo nền tảng:
- Hàm guard.
- Schema.
- Error codes.
- Canary tests.
- Guard report.
- Kiểm tra manifest.
Nếu chưa nối vào các điểm thực thi thì chưa có luật nào thực sự được enforcement trong pipeline.

Tôi đề nghị ghi trạng thái như sau:
Đợt	Kết quả thực tế	Trạng thái được phép ghi
A	Có guard, canary, test manifest	IMPLEMENTED_UNWIRED
B	Nối vào dữ liệu, train, gold, provenance	ENFORCED cho các luật đã nối và test
C	Nối vào VLM và anchor	ENFORCED cho LG-1, LG-6
D	Nối vào train, fit, augmentation, selection, compare	ENFORCED cho các luật tương ứng

Không chuyển toàn bộ RPT-007 từ DECIDED sang ENFORCED chỉ vì đợt A đã hoàn thành.

Một luật chỉ được ENFORCED khi:
1. Có code.
2. Có canary.
3. Có integration test.
4. Được gọi ở tất cả điểm vào thuộc phạm vi.
5. Đã chạy trên manifest thực tế.
6. Có bằng chứng kết quả.
Thứ tự ưu tiên thực tế của tôi:
- Làm A ngay sau khi FID được duyệt.
- Hoàn thành B trước khi sử dụng checkpoint để chấm gold hoặc đưa dữ liệu vào train chính thức.
- Hoàn thành C trước lần gọi VLM zero-shot đầu tiên.
- Hoàn thành D trước khi tuyên bố quy trình train / selection / augmentation đã được bảo vệ.
EXP-012 chạy song song là đúng, vì nó giải quyết split và dữ liệu Hydro, không phải thay thế LG-1 đến LG-7.

7. Có nên thêm SRS-CS-011 không?
Nên thêm
Tôi đồng ý đề xuất thêm yêu cầu SRS. Nhưng câu hiện tại hơi rộng và dễ khiến người đọc hiểu rằng mọi rủi ro leakage đều được code ngăn chặn.

Nên giới hạn SRS-CS-011 vào đúng phạm vi bảy bộ chặn:
SRS-CS-011 — Automated Leakage Guard Enforcement
AutoLine SHALL enforce the approved leakage-control rules through mandatory software guards at all registered execution entry points within the scope of LG-1 through LG-7.

The system SHALL reject execution when a required leakage check fails or when the evidence required to establish compliance is unavailable.

The system SHALL maintain auditable guard reports, including the checked input manifest, configuration hash, code version, violations, and unresolved limitations.

The system SHALL prevent diagnostic-only results from entering official model selection, comparison, or customer acceptance decisions.

A guard SHALL be considered ENFORCED only when its implementation, violation canary, runtime wiring tests, and validation against the applicable real manifest have passed.

Passing the leakage guards SHALL NOT be interpreted as proof that all possible data leakage, external pretraining exposure, or human information exposure has been eliminated.




Tôi chọn câu cuối vì nó bảo vệ tính trung thực của toàn bộ hệ thống: code chặn được những gì code có thể kiểm tra, không tuyên bố nhiều hơn.

8. Quyết định đối với bốn câu hỏi của Andy
Câu hỏi	Khuyến nghị
Thêm SRS-CS-011?	Có, theo phạm vi LG-1 đến LG-7
Coi ni_09 và ni_14 là gold ứng viên ngay?	Có, quarantine theo video từ bây giờ; FID-002 sẽ chốt chính thức
Không có --skip-guard / --force?	Đồng ý, không có đường bỏ qua trong luồng chính thức
Làm A ngay, B–D theo phụ thuộc, EXP-012 song song?	Đồng ý, nhưng A không được ghi ENFORCED

Một lưu ý cho lựa chọn không có đường vòng: vẫn cần khả năng chạy test canary và thí nghiệm diagnostic. Nên thực hiện chúng trong môi trường test / diagnostic tách biệt, không có quyền ghi vào kết quả chính thức, thay vì tạo cờ bỏ qua guard trong pipeline production.

9. Phán quyết cuối cùng
APPROVE WITH REQUIRED CHANGES
Tôi không đề nghị tăng số bộ chặn. Giữ nguyên bảy bộ LG-1 đến LG-7. Đây là phạm vi vừa sức và có giá trị thực tế cao.

Trước khi duyệt FID, yêu cầu sửa đúng các điểm sau:
Ưu tiên	Thay đổi bắt buộc
P0	LG-2: provenance phải truy ngược từ manifest thực tế và checkpoint cha, không tin train_videos tự khai
P0	LG-1: định nghĩa canonical image, loại metadata và kiểm tra toàn bộ request, không chỉ prompt
P0	LG-5: tách score_holdout, view_existing_report, rescore_holdout
P0	LG-7: fixed: true và human_blank không được là bằng chứng tự khai duy nhất
P0	T9, T12, T13: tách canary theo từng luật, không để một lỗi che lỗi khác
P1	T14: thêm runtime integration test cho từng điểm vào
P1	LG-4: tách diagnostic analysis khỏi official comparison
P1	LG-3: quarantine old_defect_folder cho đến khi xác minh provenance
P1	R40: chính thức hóa hoặc gộp vào R30
P1	Đổi trạng thái đợt A thành IMPLEMENTED_UNWIRED, không phải ENFORCED

Quan điểm chiến lược của tôi: đây là cách làm đúng cho AutoLine. Không cần giải quyết mọi nguy cơ bằng code. Cần chọn đúng những rủi ro có thể gây hỏng kết quả nghiêm trọng, biến chúng thành điều kiện từ chối chạy, rồi lưu lại bằng chứng cho từng lần thực thi.

