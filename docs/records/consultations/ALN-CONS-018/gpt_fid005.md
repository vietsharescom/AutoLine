Đánh giá chuyên sâu ALN-FID-005 v0.2
APPROVE WITH REQUIRED CHANGES
 Chưa đủ điều kiện IMPLEMENTED / VERIFIED


Kết luận trước: Hướng đi của FID-005 đúng và đây là một FID nền tảng có mức rủi ro cao. Tôi đồng ý với quyết định viết mới score theo hợp đồng FID-000, giữ lại có chọn lọc code LVL, hoãn monitor và fuse, và bắt buộc canary cho từng luật.

Nhưng tôi không khuyến nghị Andy duyệt v0.2 để Claude triển khai nguyên trạng. Có một số điểm có thể làm hệ thống “xanh giả”: test pass nhưng thước đo vẫn sai, manifest tự nhất quán nhưng nhóm vật lý sai, provenance có hash nhưng không chứng minh được nguồn, và release_gate trả kết luận có vẻ chính thức khi ngưỡng hoặc dữ liệu chưa đủ.

FID-005 có một nhiệm vụ quan trọng hơn việc tạo 7 module: xây dựng ranh giới tin cậy của phép đo. Nếu nền này sai, EXP-004 có thể tạo ra kết quả zero-shot trên GOLD rất đẹp nhưng không có giá trị chứng minh.

Tôi chia đánh giá thành 6 phần: các điểm cần giữ, 8 vấn đề P0, các vấn đề P1, thiết kế hợp đồng đo, ma trận canary, và quyết định triển khai.

1. Những quyết định đúng — nên giữ nguyên
Quyết định trong FID-005	Đánh giá	Lý do
Viết mới score theo FID-000	Đúng, P0	Không mang mặc định IoU 0.3 và semantics LVL sang AutoLine
Hoãn monitor, fuse	Đúng	Không cần cho mục tiêu EXP-004; tránh mở rộng bề mặt triển khai
Chỉ chép một phần manifest	Đúng	Tên tệp, split và dHash LVL không được tự động trở thành luật AutoLine
provenance thiếu trường thì từ chối	Đúng về nguyên tắc	Artefact không truy được nguồn không được sử dụng âm thầm
run_exp không ghi đè	Đúng, P0	Bảo vệ tính bất biến của kết quả thí nghiệm
Canary cố ý phá từng module	Rất đúng	Test bình thường chỉ chứng minh trường hợp được kiểm thử; canary kiểm tra khả năng phát hiện vi phạm
Dữ liệu Hydro kiểm tra đối chiếu hydro.py	Đúng, nhưng chưa đủ	Kiểm số lượng tổng không chứng minh đúng group, class, box và split
Tách taxonomy_version và annotation_policy_version	Đúng	Taxonomy và quy tắc vẽ nhãn là hai loại phiên bản khác nhau

Tôi đặc biệt ủng hộ việc không dùng test_lvl_X.py xanh để kết luận code AutoLine tương đương LVL. Đây là một trong những ranh giới cần giữ nghiêm: tái sử dụng code không đồng nghĩa tái sử dụng hợp đồng đo.

2. Tám vấn đề P0 phải sửa trước khi triển khai
P0-1 — match() chưa định nghĩa đủ thuật toán ghép
FID-005 ghi match(iou=0.5) và canary S1–S3, nhưng chưa chốt đầy đủ quy tắc ghép.

Đây là vấn đề nghiêm trọng nhất trong score.

Ví dụ:
- GT có hai box: A, B.
- Prediction có hai box: P1, P2.
- P1 có IoU với A = 0.80, với B = 0.70.
- P2 có IoU với A = 0.75, với B = 0.10.
Nếu ghép tham lam theo IoU cao nhất, P1 sẽ ghép A; P2 không ghép được B. Kết quả 1 TP.

Nếu tối ưu số cặp trước, rồi mới tối ưu tổng IoU, có thể ghép P1–B và P2–A. Kết quả 2 TP.

Hai thuật toán cho recall khác nhau dù đầu vào hoàn toàn giống nhau.

Khuyến nghị: FID-005 phải khóa thuật toán:
1. Chỉ tạo cạnh giữa prediction và GT cùng class, IoU ≥ 0.50.
2. Tìm matching có số cặp tối đa.
3. Trong các matching đạt số cặp tối đa, chọn matching có tổng IoU lớn nhất.
4. Mỗi prediction và GT chỉ được ghép tối đa một lần.
5. Prediction sai class không được ghép; tính FP và GT tương ứng vẫn là FN.
6. Prediction trùng lặp sau khi đã có GT match là FP.
7. Không tự gộp box trong scoring.
Tức là lexicographic objective:
\[
\max \left(
|\text{matches}|,
\sum_{(p,g)\in matches} IoU(p,g)
\right)
\]

Cần khóa cả trường hợp tie: nếu có nhiều matching cùng số cặp và cùng tổng IoU, dùng thứ tự ổn định theo ID prediction/GT hoặc một quy tắc deterministic khác.

Canary bắt buộc: Không chỉ S1 đổi IoU thành 0.3. Phải có một fixture như ví dụ trên, chứng minh thuật toán tham lam cho kết quả sai và thuật toán được chọn trả đúng 2 cặp.

P0-2 — coverage chưa phân biệt rõ hai loại coverage
Trong FID-000, coverage có vai trò quan trọng nhưng FID-005 chỉ ghi “Coverage hai loại”.

Phải đặt tên API và định nghĩa toán học riêng. Không dùng một hàm coverage() trả một số không rõ semantics.

Tối thiểu:
- box_coverage: số GT box được match / tổng GT box.
- group_coverage: số group-class pair có ít nhất một GT được match / tổng group-class pair đủ điều kiện.
Tuy nhiên, cần lưu ý: group recall và group coverage có thể trùng nhau về tử số nếu group được định nghĩa là group-class pair và chỉ cần một hit. Khi đó không nên tạo hai metric khác tên nhưng thực chất cùng một phép đo.

Tôi đề nghị:
Metric	Tử số	Mẫu số	Đơn vị
Box recall/coverage	GT box được match	GT box hợp lệ	Box
Group recall	Group-class pair có ít nhất một match	Group-class pair có GT	Group-class pair
Clean FP rate	Clean frame có ≥1 FP	Clean frame đủ điều kiện	Frame
FP count	Số prediction FP	Không chuẩn hóa	Box

Nếu FID-000 có định nghĩa khác, phải tuân theo FID-000 và ghi rõ mapping. Không được tự ý thay đổi FID-000 trong FID-005.

P0: API phải trả numerator, denominator, value và trạng thái mẫu số bằng 0. Không chỉ trả float.

Ví dụ:
{    "metric": "group_recall",    "numerator": 31,    "denominator": 42,    "value": 0.7381,    "status": "DEFINED",}



Nếu denominator bằng 0:
{    "metric": "group_recall",    "numerator": 0,    "denominator": 0,    "value": None,    "status": "UNDEFINED",}



Không được tự biến undefined thành 0 hoặc 1.

P0-3 — clean_fp có nguy cơ đánh giá nhầm frame không có nhãn thành frame sạch
Đây là lỗi có thể làm precision trông tốt hoặc xấu giả.

Trong AutoLine, một frame không có GT box không tự động có nghĩa là frame sạch. Có thể là:
- Frame chưa được annotate.
- Frame có vùng không chắc chắn.
- Frame bị thiếu nhãn.
- Frame không nằm trong tập đánh giá.
- Frame thực sự sạch.
Do đó, clean_fp chỉ được chạy trên frame có trạng thái sạch được xác nhận theo annotation policy.

Khuyến nghị: Frame hoặc metadata của frame phải có trạng thái riêng, ví dụ:
- ANOMALY_ANNOTATED
- CONFIRMED_CLEAN
- UNCERTAIN
- UNANNOTATED
- EXCLUDED
Tên chính thức phải theo FID-002/SRS-DATA-015 nếu đã quy định; các tên trên chỉ là đề xuất kỹ thuật.

Quy tắc:
- CONFIRMED_CLEAN: được đưa vào clean FP.
- ANOMALY_ANNOTATED: tính TP/FN/FP theo GT.
- UNCERTAIN, UNANNOTATED, EXCLUDED: không được tính là clean.
Canary cần phá trường hợp frame không nhãn bị coi là clean và phải làm test đỏ.

Không được suy ra trạng thái sạch từ len(gt_boxes) == 0.

P0-4 — Bootstrap phải lấy đúng đơn vị độc lập, không chỉ đổi trục lấy mẫu
S4 hiện ghi “bootstrap theo khung thay vì cụm”.

Đúng nhưng chưa đủ.

FID-000 yêu cầu bootstrap theo group/cluster và có cảnh báo phụ thuộc cable/video. Nếu group là đơn vị lấy mẫu nhưng nhiều group vẫn nằm trên cùng cable hoặc video, bootstrap theo group đơn thuần có thể đánh giá thấp độ bất định.

Cần phân biệt:
1. Observation unit: box, frame, group-class pair.
2. Resampling unit: cluster được phép lấy mẫu lại.
3. Reporting unit: domain, cable, pass, class.
Tôi đề nghị FID-005 phải khóa ít nhất:
- Group bootstrap là phép tính chính nếu FID-000 đã chốt như vậy.
- Báo số group và số cluster thực tế.
- Không bootstrap từng frame độc lập.
- Nếu nhiều group cùng cable/video có phụ thuộc đáng kể, phải có sensitivity analysis ở cấp cable/video hoặc ghi rõ giới hạn suy luận.
- Không coi các fold/repeat trên cùng dữ liệu là các mẫu độc lập.
Và một điểm rất quan trọng: bootstrap_ci phải tái lấy mẫu cặp dữ liệu GT/prediction theo cùng cluster, không lấy GT và prediction riêng rẽ.

Nếu lấy độc lập, quan hệ giữa dự đoán và nhãn bị phá vỡ.

Canary S4 phải chứng minh: bootstrap theo frame và bootstrap theo group tạo ra kết quả khác nhau trên fixture có phụ thuộc nội nhóm; đồng thời kiểm tra cùng seed cho kết quả tái lập.

P0-5 — domain_status() và release_gate() phải có trạng thái INCONCLUSIVE thật
FID-005 ghi ngưỡng FID-000 §3.8 còn TẠM và release_gate chỉ chạy thử.

Tôi đồng ý, nhưng cần ngăn code trả một kết luận YES/NO giả khi dữ liệu không đủ.

Hợp đồng tối thiểu phải hỗ trợ ba trạng thái:
- YES: tất cả LCB95 của các metric/domain bắt buộc đạt ngưỡng.
- NO: có ít nhất một UCB95 thấp hơn ngưỡng.
- INCONCLUSIVE: các trường hợp còn lại, bao gồm thiếu dữ liệu, mẫu số bằng 0, số group không đủ, CI không tính được hoặc domain bắt buộc không có.
Đặc biệt:
- Không có group không đồng nghĩa recall = 0.
- Không có clean frame không đồng nghĩa clean FP = 0.
- Không đủ mẫu không đồng nghĩa pass.
- Thiếu domain không được bỏ domain đó khỏi phép lấy min rồi kết luận YES.
- Không dùng pooled score để bù cho domain yếu.
Tôi khuyến nghị API tách:
domain_status(...)release_gate(...)



Trong đó domain_status trả trạng thái từng domain/metric; release_gate tổng hợp đúng danh sách domain bắt buộc và metric bắt buộc.

Quan trọng: Vì ngưỡng còn TẠM, phải có threshold_status="PROVISIONAL" trong output. Không được gọi kết quả đó là “release approved” hoặc “customer gate passed”.

P0-6 — manifest đang trộn physical grouping với temporal grouping
MF6 ghi:
2 khung cách 31 khung → 2 cụm; cách 30 → 1 cụm.

Đây là điểm tôi phản đối mạnh nhất nếu áp dụng chung cho mọi nguồn.

Một khoảng cách frame không tự chứng minh hai ảnh thuộc hai sự kiện vật lý độc lập. Ngược lại, hai ảnh cách xa nhau vẫn có thể cùng một defect qua nhiều pass hoặc hai mặt cáp.

Đã có bối cảnh Hydro:
- 193 anomaly IDs/groups không tương đương 193 defect vật lý độc lập.
- Shared-frame components là đơn vị cần giữ cùng split.
- Cùng anomaly có thể trải qua hai mặt và nhiều pass.
- Không được lấy một ngưỡng frame chung để suy ra độc lập vật lý.
Vì vậy, MF6 không nên là canary cho quy tắc group vật lý chung.

Cần tách tối thiểu ba khái niệm:
1. source_group_id: nhóm theo nguồn dữ liệu / anomaly ID.
2. physical_unit_id: đơn vị vật lý theo định nghĩa domain.
3. independence_cluster_id: đơn vị tối thiểu phải giữ cùng khi split/bootstrap.
Khoảng cách 30/31 frame nếu cần, chỉ là một quy tắc temporal grouping riêng cho một protocol đã xác định, không được nâng thành quy tắc vật lý tổng quát.

Đề nghị thay MF6 bằng canary kiểm tra:
- Hai mặt A/B của cùng physical unit không bị tách thành hai physical unit.
- Shared-frame component không bị tách thành hai independence cluster.
- Hai anomaly ID khác nhau nhưng có shared-frame component phải được giữ cùng cluster.
- Cùng anomaly ID qua các pass được xử lý theo quy tắc domain đã khai báo, không suy ra từ filename hoặc khoảng cách frame.
Nếu muốn giữ test 30/31 frame, đổi tên thành temporal_grouping_protocol_test, chỉ áp dụng cho protocol cụ thể và không được ảnh hưởng physical_unit_id.

P0-7 — provenance cần chứng minh lineage, không chỉ đủ trường và hash
Việc thêm licence vào COMMON là đúng nhưng chưa đủ.

Một artefact có thể có đủ trường:
- weights_sha256
- taxonomy_version
- annotation_policy_version
- licence
nhưng những giá trị đó vẫn có thể do người tạo artefact tự khai báo sai.

Do đó, provenance cần có hai tầng:

Tầng 1 — schema validation
- Thiếu trường bắt buộc → từ chối.
- Sai kind → từ chối.
- Sai loại khi load → từ chối.
- Hash format sai → từ chối.
Tầng 2 — lineage verification
- Hash weights phải khớp file weights thật.
- Hash manifest phải khớp manifest thật.
- Model/config hash phải khớp config dùng khi chạy.
- Dataset/source image hashes phải khớp nguồn.
- Parent artefact phải truy được.
- Artefact cache không có provenance phải bị từ chối.
- Derived artefact phải truy được parent và phép biến đổi.
Cần ghi rõ: provenance hợp lệ về schema không đồng nghĩa provenance đã được xác minh về nguồn.

Đề nghị có hai trạng thái:
- SCHEMA_VALID
- LINEAGE_VERIFIED
Chỉ artefact đạt mức cần thiết theo mục đích sử dụng mới được phép đi tiếp. Với EXP-004 trên GOLD, tôi khuyến nghị yêu cầu LINEAGE_VERIFIED.

Ngoài ra, licence phải là cấu trúc có nguồn gốc và phạm vi sử dụng, không chỉ một chuỗi tự khai. Ít nhất cần phân biệt:
- nguồn dữ liệu;
- giấy phép/điều khoản;
- mục đích được phép;
- trạng thái đã được review hay chưa;
- căn cứ/record phê duyệt.
Không được để licence="internal" trở thành cách lách quyền sử dụng.

P0-8 — run_exp không ghi đè phải chống race condition và ghi dở
N7 hiện nói:
Có RUN_INFO.json hoặc results/ → từ chối, trừ cờ tạo lượt mới rõ ràng.

Đúng về ý tưởng, nhưng kiểm tra kiểu if exists(): ... else: mkdir() không an toàn nếu hai tiến trình chạy đồng thời.

Một tiến trình có thể kiểm tra thư mục chưa tồn tại, tiến trình thứ hai cũng kiểm tra chưa tồn tại, rồi cả hai cùng ghi.

Cần:
1. Tạo run directory bằng thao tác atomic (mkdir/exclusive create).
2. Nếu đã tồn tại thì từ chối.
3. Không cho --force ghi đè run cũ.
4. Nếu muốn chạy lại, tạo run_id hoặc thư mục mới.
5. Ghi file tạm rồi atomic rename cho RUN_INFO.json và kết quả cuối.
6. Có trạng thái RUNNING, COMPLETED, FAILED, INTERRUPTED.
7. Khi crash, không được coi thư mục tồn tại là một kết quả hoàn chỉnh.
8. Run mới phải ghi parent_run_id nếu là rerun có chủ đích, nhưng không được tái sử dụng hoặc sửa artefact cũ.
Tôi đề nghị thay cụm “trừ cờ tạo lượt mới rõ ràng” bằng:

Không có bất kỳ cờ nào cho phép ghi đè. Chỉ cho phép tạo run mới với ID/thư mục mới.

Canary R1 phải kiểm tra không chỉ lần chạy thứ hai mà còn kiểm tra hai process tạo cùng run ID.


3. Các vấn đề P1 — cần sửa để code nền không tạo nợ kỹ thuật
P1-1 — data.py: mô hình dữ liệu đang quá mỏng so với hợp đồng scoring
FID-005 dự kiến chép Frame, Gt, Dataset, load_cableinspect, rồi sửa đơn vị thành (cáp, anomaly_id) gộp hai mặt. Tôi đồng ý với hướng này, nhưng không nên chỉ sửa cách tạo group mà giữ nguyên cấu trúc dữ liệu LVL.

Một Frame phục vụ scoring cần phân biệt được:
- Định danh frame ổn định.
- Domain/source.
- Video, cable, side, pass.
- Frame index hoặc timestamp, nếu có.
- Trạng thái annotation.
- GT boxes và class ID.
- muc và metadata annotation gốc.
- Physical unit / source group / independence cluster.
- Provenance của ảnh và annotation.
Một Gt tối thiểu cần có gt_id ổn định, frame_id, class, box, annotation lineage và các thuộc tính gốc. Không nên để ID chỉ là vị trí trong list, vì thứ tự đọc file thay đổi có thể làm ID đổi.

Dataset cần giữ được cả:
- Danh sách frame;
- Danh sách group/cluster;
- Domain inventory;
- Annotation-policy/taxonomy version;
- Các frame bị loại và lý do;
- Các frame chưa được xác nhận sạch.
Điểm cần sửa: không để load_cableinspect() âm thầm tạo một dataset hợp lệ khi thiếu metadata quan trọng. Nên có chế độ strict mặc định; nếu cho phép degraded loading thì phải khai báo rõ và trả danh sách lỗi, không tự đoán group.
P1-2 — Đừng đồng nhất anomaly_id, physical unit và bootstrap cluster
Đây là phần cần sửa trực tiếp trong mô tả module data.

Hiện FID-005 ghi:
đơn vị = (cáp, anomaly_id) gộp 2 mặt

Cách diễn đạt này chưa đủ chính xác. Nó có thể khiến người triển khai hiểu rằng (cable, anomaly_id) vừa là physical unit, vừa là group để scoring, vừa là cluster để bootstrap.

Ba đơn vị đó không mặc nhiên giống nhau:
Định danh	Vai trò	Không được suy ra từ
source_group_id	Liên kết theo cấu trúc dữ liệu nguồn	Tên file đơn lẻ
physical_unit_id	Nhận diện đơn vị lỗi vật lý theo domain	Chỉ một anomaly_id
independence_cluster_id	Đơn vị giữ nguyên khi split/resample	Khoảng cách frame đơn thuần

Với Hydro, cùng anomaly có thể xuất hiện ở hai mặt hoặc nhiều pass; shared-frame components cũng phải giữ cùng cluster. Vì vậy, data.py nên đọc các quan hệ đã được xác lập trong dữ liệu/protocol, không tự phát minh quan hệ vật lý từ tên file.

Tôi đề nghị thay mô tả module bằng:
Nạp dữ liệu và bảo toàn các định danh source_group_id, physical_unit_id, independence_cluster_id theo manifest/protocol. Không tự suy luận physical independence từ anomaly_id, side hoặc frame distance.

P1-3 — geometry.py: “nguyên tệp” là quyết định không an toàn
FID-005 ghi chép nguyên tệp geometry.py, chỉ đổi GEOMETRY_VERSION.

Tôi không khuyến nghị chép nguyên tệp mà chưa có kiểm tra hợp đồng tọa độ.

Các điểm phải xác nhận:
- Box dùng xyxy, xywh hay dạng khác.
- Tọa độ là pixel index hay pixel boundary.
- x2/y2 có inclusive hay exclusive.
- Tọa độ có thể bằng width/height hay chỉ tối đa width-1/height-1.
- OBB dùng độ góc theo độ hay radian.
- Chiều quay góc và thứ tự 4 đỉnh.
- Quy tắc xử lý box ngoài ảnh, box có diện tích bằng 0.
- Chuyển đổi ảnh gốc ↔ crop ↔ tile có bảo toàn tọa độ không.
Canary G2 “đổi quy ước tọa độ pixel → test OBB đỏ” là đúng hướng, nhưng cần fixture biên cụ thể: box chạm mép ảnh, box rộng 1 pixel, box cao 1 pixel, box nằm ngoài ảnh, OBB góc 0° và góc gần 90°.

Khuyến nghị: chỉ chép các hàm thuần đã kiểm chứng; đổi namespace/version không được coi là chứng minh tương thích. Tạo geometry_contract.md hoặc phần tương đương trong test để định nghĩa quy ước duy nhất.
P1-4 — masks.py: cần phân biệt lỗi dữ liệu và trường hợp mask hợp lệ nhưng rỗng
Canary M3 nói mask rỗng khi tính IoU/Dice không chia cho 0. Nhưng trả về 0, 1 hay undefined đều có thể tạo ra kết quả sai nếu không quy định semantics.

Cần phân biệt:
1. Mask rỗng do dữ liệu lỗi.
2. Mask rỗng hợp lệ vì không có vùng mục tiêu.
3. Cả hai mask đều rỗng.
4. Một mask rỗng, một mask không rỗng.
Với segmentation metric, hai mask rỗng có thể được quy ước là 1 trong một số bài toán, nhưng không được tự áp dụng quy ước đó cho AutoLine nếu FID-000 không yêu cầu.

Tôi đề nghị:
- decode_rle() kiểm tra kích thước, encoding, số pixel và tính hợp lệ.
- mask_iou()/mask_dice() có chính sách rõ cho empty-empty và empty-nonempty.
- Không để mask rỗng đi vào OBB hoặc clDice rồi sinh ra hình học giả.
- clDice phải có test riêng cho skeleton rỗng, đường đứt đoạn và vùng rất mỏng.
- RLE encode/decode phải có round-trip test, không chỉ test decode.
pycocotools cần được pin phiên bản và có test trên môi trường triển khai thực tế. Không nên chỉ thêm vào requirements rồi coi là đã bảo đảm khả năng cài đặt trên Windows.
P1-5 — manifest.py: usage cần là quyền sử dụng có kiểm soát, không phải nhãn tự khai
Việc thêm kiểm tra usage là cần thiết. Tuy nhiên, kiểm tra usage="gold" không lọt vào train_candidate chỉ là một phần.

Nên có allowlist theo mục đích:
- train_candidate
- development
- validation
- gold_evaluation
- diagnostic_only
- quarantine
- excluded
Tên có thể điều chỉnh theo AIMS §13.2 D2, nhưng semantics phải được khóa.

Cần phân biệt:
- Dataset role: dữ liệu được phân vai gì trong protocol.
- Usage permission: được phép dùng cho hành động nào.
- Observed access: thực tế đã được đọc, chạy inference, dùng chọn model hay chưa.
Một ảnh có role gold_evaluation không có nghĩa mọi hành động với nó đều được phép. Ngược lại, ghi usage="development" trong manifest không tự chứng minh ảnh không thuộc GOLD.

Vì thế MF4 chỉ chứng minh một nhánh kiểm tra; cần thêm canary về nguồn dữ liệu thực tế và derived lineage.

Ngoài ra, near_duplicates không dùng để chặn theo FID-013 là hợp lý, nhưng manifest vẫn nên ghi nhận trạng thái duplicate/near-duplicate nếu protocol yêu cầu. Không chặn không đồng nghĩa xóa dấu vết.
P1-6 — prep.py: phụ thuộc FID-003 phải có version và trạng thái rõ
cable_mask lấy theo FID-003 nhưng FID-003 v0.1 vẫn còn các yêu cầu cần sửa trước khi được xem là preprocessing bắt buộc.

Không nên để prep.py import một hàm mask rồi mặc định rằng mask đã đạt chất lượng.

Tối thiểu phải kiểm:
- Mask có tồn tại và đúng kích thước ảnh.
- Mask có version/method.
- Mask có SHA256 và truy được file gốc.
- Có trạng thái PASS, REVIEW, FAIL.
- REVIEW không tự động được coi như PASS.
- allow_degraded không thể biến một mask FAIL thành dữ liệu đạt chuẩn mà không ghi rõ ngoại lệ.
PR2 “có cờ allow_degraded thì chạy” cần giới hạn rõ: chạy để làm gì? Diagnostic, debug hay official evaluation? Tôi đề nghị chỉ cho phép mục đích diagnostic đã khai báo; không cho phép dùng degraded output để đưa ra kết luận gate.

PR3 lệch kích thước trên 5% cần nêu rõ mẫu số và đại lượng đo. Kích thước thực nhận so với thiết kế có thể là chiều dài dải, chiều rộng dải, diện tích hay số pixel. Không nên chỉ dùng cụm “cỡ thực nhận”.
P1-7 — leak_guard(split) chưa phải một giao diện đủ rõ
FID-005 ghi score gọi autoline.leak_guard(split).

Tôi đồng ý không viết lại leak guard, nhưng không nên chỉ truyền một đối tượng split rồi hy vọng guard tự hiểu ngữ cảnh.

Cần định nghĩa rõ scoring context:
- Dataset manifest và hash.
- Fold/split ID.
- Domain.
- Danh sách train/validation/evaluation group hoặc cluster.
- Checkpoint lineage.
- Gold access state.
- Model-selection purpose.
- Diagnostic hay official run.
Guard phải kiểm tra dữ liệu thực tế được scoring sử dụng, không chỉ kiểm tra một cấu hình split tự khai.

Đặc biệt, scoring trên GOLD cần phân biệt hai hành động:
1. Inference/evaluation được cho phép theo chiến dịch đã khóa.
2. Dùng kết quả để chọn model, threshold, prompt, mask color hoặc preprocessing.
Hành động thứ hai có thể làm mất tính độc lập của GOLD.

4. Thiết kế hợp đồng score.py tôi đề nghị khóa trong FID-005
Đây là phần nên được coi là lõi của FID-005. Không cần sửa FID-000, nhưng FID-005 phải hiện thực hóa được hợp đồng đã chốt ở FID-000.
4.1. API không nên trả một con số đơn lẻ
Mỗi metric nên trả một cấu trúc có thể truy vết:
MetricResult(    name="group_recall",    numerator=31,    denominator=42,    value=31 / 42,    status="DEFINED",    domain="Hydro",    unit="group_class_pair",    threshold=None,    ci_lower=None,    ci_upper=None,    sample_count=42,)



Đây là cấu trúc minh họa, không phải yêu cầu phải dùng đúng dataclass này.

Mỗi kết quả phải giữ:
- Tên metric.
- Domain.
- Tử số, mẫu số.
- Đơn vị đếm.
- Giá trị.
- Trạng thái defined/undefined.
- CI nếu có.
- Bootstrap unit.
- Số group/cluster thực tế.
- Metric version.
- Scoring config hash.
Không nên chỉ ghi recall=0.73 trong JSON. Sau này sẽ không biết 0.73 được tính trên 31/42 group hay 730/1000 frame.
4.2. match() phải độc lập với top-K và NMS
Một điểm trong canary S3 cần làm rõ:

FID-005 ghi “NMS sau top-K”. Nhưng thứ tự đúng phụ thuộc hợp đồng inference và FID-000, không nên đưa một quy tắc chung nếu chưa xác định top-K là trước hay sau NMS trong protocol.

Phải tách:
- Raw predictions từ model.
- Prediction filtering.
- NMS.
- Top-K.
- Scoring matching.
match() không được tự gọi NMS, tự gộp box hoặc tự cắt top-K.

Nếu FID-000 quy định top-K trước hay sau NMS, test phải kiểm tra đúng thứ tự đó. Nếu chưa quy định, FID-005 không được tự quyết thay FID-000.

Cũng phải ghi rõ confidence threshold, class mapping và cách xử lý prediction có confidence bằng ngưỡng.
4.3. Không gộp R@10 cũ vào hợp đồng FID-000
Trong code LVL có r_at_k; giữ hàm này có thể hữu ích cho diagnostic, nhưng phải đánh dấu rõ là metric phụ hoặc metric tương thích lịch sử.

Không được để R@10:
- Thay thế group recall.
- Được so trực tiếp với metric FID-000.
- Được dùng làm release gate.
- Được báo chung một cột với metric FID-000 mà không có nhãn phân biệt.
Số R@10 = 0.52, P = 0.60 lịch sử có bối cảnh v1.5 và một class generic; không phải số có thể dùng làm baseline trực tiếp cho scoring mới.
4.4. compare() phải giữ cặp và cùng điều kiện
Dù chưa cho chạy thật, code và canary vẫn cần khóa semantics:
- Hai model phải được chấm trên cùng ảnh, cùng GT, cùng split/cluster.
- Cùng preprocessing và inference policy, trừ biến độc lập đang nghiên cứu.
- So sánh paired theo cluster.
- Không coi các prediction/frame cùng cluster là độc lập.
- Không so hai CI độc lập rồi kết luận model A tốt hơn B chỉ vì CI không chồng lấn hoặc có chồng lấn.
Nếu FID-000 chưa chốt kiểm định so sánh, compare() nên chỉ trả chênh lệch paired và CI mô tả, không trả nhãn “better” hay “winner”.
4.5. report_block() phải thể hiện giới hạn của dữ liệu
Báo cáo không chỉ in metric. Tối thiểu phải có:
- Domain.
- Dataset/manifest hash.
- Taxonomy và annotation-policy version.
- Số frame, box, group, cluster.
- Số clean frame được xác nhận.
- Số frame uncertain/unannotated/excluded.
- Matching config.
- Confidence threshold, NMS/top-K policy.
- Bootstrap unit, số lần resample, seed.
- CI.
- Threshold status.
- Domain status.
- Leakage guard result.
- Provenance status.
Nếu thiếu bất kỳ trường P0 nào, báo cáo phải đánh dấu INCOMPLETE, không tạo báo cáo trông như một kết quả đầy đủ.

5. Ma trận canary — 32 ca hiện tại chưa đủ để chứng minh hợp đồng
FID-005 ghi 32 canary. Tôi đếm được 32 mã trong bảng, nhưng đếm đủ số lượng không đồng nghĩa bao phủ đủ rủi ro.

Tôi đề nghị giữ nguyên canary hiện có, nhưng bổ sung các ca sau.
Mã đề nghị	Module	Phá thử	Kết quả bắt buộc
S6	score	Một prediction có thể match hai GT	Chỉ được match một GT
S7	score	Wrong-class prediction có IoU cao	FP + FN đúng class
S8	score	Hai matching cùng cardinality, khác tổng IoU	Chọn tổng IoU lớn nhất
S9	score	Hai matching bằng cả cardinality và tổng IoU	Kết quả deterministic
S10	score	Frame không có annotation bị coi là clean	Từ chối hoặc loại khỏi clean FP
S11	score	Denominator bằng 0	UNDEFINED, không giả định 0/1
S12	score	Domain bắt buộc bị thiếu	INCONCLUSIVE
S13	score	Có domain UCB thấp hơn threshold	NO, dù pooled metric tốt
S14	score	Threshold còn provisional	Output không được báo gate chính thức
S15	score	Bootstrap tách GT/prediction khỏi cùng cluster	Test đỏ
D4	data	anomaly_id bị dùng thay physical unit	Test đỏ khi quan hệ domain không tương ứng
D5	data	Frame uncertain bị tính là clean	Test đỏ
D6	data	ID dựa vào thứ tự đọc file	ID phải ổn định
MF8	manifest	Gold-derived image vào train qua lineage	Từ chối
MF9	manifest	Manifest ghi development nhưng source thuộc GOLD	Từ chối hoặc yêu cầu kiểm tra nguồn
MF10	manifest	Hai tiến trình build cùng manifest	Không tạo manifest ghi dở/khác nhau
P8	provenance	Hash khai báo đúng format nhưng sai file thật	LINEAGE_VERIFICATION_FAILED
P9	provenance	Parent artefact không tồn tại	Từ chối
P10	provenance	licence tự khai nhưng không có evidence	Không đạt trạng thái review
PR5	prep	Mask trạng thái REVIEW	Không được tự động coi PASS
PR6	prep	Mask đúng kích thước nhưng sai source image	Từ chối qua lineage
R2	run_exp	Hai process tạo cùng run ID	Chỉ một process được cấp quyền tạo
R3	run_exp	Crash giữa lúc ghi RUN_INFO	Không tạo trạng thái COMPLETED giả
R4	run_exp	Cờ force ghi đè run cũ	Không tồn tại đường ghi đè

Không nhất thiết tất cả các ca phải nằm trong test_score.py. Nên tách test theo module như FID-005 đang dự kiến.

Một nguyên tắc quan trọng: Canary phải chứng minh rằng hệ thống phát hiện được lỗi, không chỉ chứng minh exception được ném ra. Exception đúng mã nhưng dữ liệu đã bị ghi dở hoặc đã lọt qua một nhánh khác thì vẫn là thất bại.

6. Đánh giá lại tiêu chí T1–T6
Đây là phần tôi muốn chỉnh nhiều nhất sau phần score: tiêu chí hiện tại thiên về “code chạy được”, trong khi FID-005 cần chứng minh đúng dữ liệu, đúng phép đo và không vượt ranh giới sử dụng.
Tiêu chí	Đánh giá	Điều chỉnh cần thiết
T1 — 7/7 module qua 5 mục	Giữ	Mỗi module phải có source commit/hash, danh sách phần chép/sửa/bỏ, test hợp đồng và kiểm tra dependency
T2 — C01–C18 + 5 ca FID-000 xanh	Chưa đủ	Bổ sung các ca P0 ở phần 5; xanh phải bao gồm expected value tính tay, không chỉ không có exception
T3 — 100% canary đỏ đúng mã	Giữ, nhưng mở rộng	Chạy mutation thực tế; xác nhận test thất bại vì đúng nguyên nhân, không phải lỗi setup
T4 — grep LVL = 0	Cần sửa	Grep chỉ là kiểm tra sơ bộ; cần import/runtime dependency scan và kiểm tra đường dẫn, tên module, dữ liệu LVL
T5 — Hydro nạp đúng 4.798/3.864/193; khớp 6/6	Chưa đủ	Đối chiếu chi tiết theo frame, box, class, group, side/pass, muc, hash; không chỉ tổng số
T6 — run_exp lần 2 từ chối	Giữ, mở rộng	Kiểm tra atomic create, hai process cùng lúc, crash giữa chừng, run cũ không đổi

6.1. T4: grep không chứng minh không phụ thuộc LVL
Tôi đồng ý cần cấm runtime import LVL, nhưng grep:
LineVue_Label
projects/linevue
lvl
mold


có hai hạn chế:
- Có thể báo dương tính giả vì từ lvl xuất hiện trong tài liệu hoặc tên biến không liên quan.
- Có thể bỏ lọt dependency gián tiếp, dynamic import, path được ghép lúc runtime, hoặc dữ liệu LVL được đọc qua một module trung gian.
Nên chia T4 thành:
- T4a: source scan, có allowlist ngoại lệ cụ thể.
- T4b: AST/import scan.
- T4c: runtime test trong môi trường không có thư mục LVL.
- T4d: kiểm tra config và CLI không trỏ về đường dẫn LVL.
Mục tiêu là AutoLine vẫn hoạt động trong môi trường sạch, không phải chỉ là không tìm thấy một chuỗi ký tự.
6.2. T5: không được skip rồi vẫn báo FID-005 xanh hoàn toàn
Đây là vấn đề tôi xem là P0.

FID-005 ghi:
test bỏ qua khi thiếu data/raw

Điều này hợp lý với developer không có dữ liệu tại máy, nhưng không thể dùng kết quả đó để tuyên bố T5 đạt.

Cần có hai trạng thái:
- SKIPPED_NO_DATA: không có dữ liệu để kiểm tra.
- PASS_DATA_VALIDATION: đã nạp và đối chiếu dữ liệu thật.
T5 chỉ đạt khi có PASS_DATA_VALIDATION trong môi trường được chỉ định.

Một pipeline CI không có data có thể xanh ở phần unit test, nhưng trạng thái tổng của FID-005 phải là PARTIAL, không phải PASS.

Với Hydro, cần đối chiếu tối thiểu:
1. 4.798 frame có đúng danh sách và định danh không?
2. 3.864 box có đúng class và tọa độ không?
3. 193 group có đúng quan hệ nguồn không?
4. muc có được bảo toàn không?
5. Hai mặt A/B và các pass có được xử lý đúng không?
6. Các shared-frame components có được giữ đúng không?
Tổng số đúng vẫn có thể che giấu việc một frame bị nhân đôi và một frame khác bị mất.
6.3. T1: 5 mục SO_KE_THUA phải có bằng chứng riêng
Không nên coi một dòng ghi “đã kiểm tra 5 mục” là bằng chứng.

Mỗi module nên có bảng:
Trường	Ý nghĩa
source_path	File LVL gốc
source_commit	Commit/tag thực tế
source_sha256	Hash file nguồn
copied_symbols	Hàm/class được chép
modified_symbols	Hàm/class được sửa
removed_symbols	Hàm/class bị bỏ
new_contract_tests	Test hợp đồng AutoLine
compatibility_status	Tương thích, thay đổi semantics hay không tương thích

Với score.py, source lineage chỉ chứng minh có tham khảo code LVL; không được diễn giải là score AutoLine tương đương score LVL.

7. EXP-004 zero-shot trên GOLD: FID-005 chưa tự động làm cho việc đó an toàn
Mục tiêu FID-005 nói code nền đủ để EXP-004 chấm zero-shot trên GOLD. Tôi cho rằng câu này cần một điều kiện rõ ràng.

Hoàn thành FID-005 không đồng nghĩa đã được phép chạy EXP-004 trên GOLD.

Trước khi chạy, cần có preflight riêng xác nhận:
- Gold manifest đã khóa và hash được xác minh.
- Annotation GOLD được tạo độc lập từ đầu, không phải model draft.
- Checkpoint có lineage và không bị nhiễm dữ liệu GOLD.
- Prompt, taxonomy mapping, preprocessing, confidence threshold và inference config đã khóa trước khi xem kết quả.
- Không dùng kết quả GOLD để chọn model, chỉnh prompt, chọn màu nền, chỉnh mask, chọn threshold hoặc thay đổi pipeline.
- Leak guard xác nhận đúng mục đích evaluation.
- Có log về quyền truy cập GOLD và chiến dịch evaluation.
- Output và báo cáo được lưu thành run mới, bất biến.
Điểm cuối cùng rất quan trọng: zero-shot có nghĩa là không huấn luyện/fine-tune trên tập đánh giá; nó không tự chứng minh prompt, preprocessing hay model selection không từng bị điều chỉnh dựa trên GOLD.

Tôi đề nghị FID-005 ghi rõ:
FID-005 cung cấp các thành phần kỹ thuật cần thiết cho EXP-004. Việc chạy GOLD chỉ được phép sau khi preflight của EXP-004 xác nhận manifest, checkpoint lineage, inference configuration, annotation lineage và gold access policy đều đạt. FID-005 không tự cấp quyền truy cập hoặc sử dụng GOLD.

Điều này cũng phù hợp với ranh giới GOLD đã đặt ra trong các FID trước. 

8. Thứ tự triển khai nên điều chỉnh
Thứ tự hiện tại:

geometry → masks → data → score → manifest → provenance → prep → run_exp

Có thể làm theo thứ tự đó về mặt code, nhưng về mặt kiểm soát rủi ro tôi đề nghị tách thành các cổng.
Gate A — Khóa hợp đồng và dữ liệu
1. Chốt geometry contract và coordinate convention.
2. Chốt schema Frame, Gt, Dataset và các loại group/cluster.
3. Chốt manifest schema, usage và hash.
4. Chốt provenance schema và lineage verification.
Không đạt thì chưa sang scoring

Gate B — Xây dựng phép đo
1. Implement geometry và masks với test biên.
2. Implement data và đối chiếu Hydro thật.
3. Implement match() theo maximum cardinality rồi maximum IoU.
4. Implement metric, bootstrap, domain status và report.
5. Chạy C01–C18, các ca bổ sung và mutation canary.
Không đạt thì chưa dùng kết quả EXP

Gate C — Bảo vệ artefact và run
1. Implement provenance schema validation.
2. Implement lineage verification.
3. Implement prep với trạng thái mask và degraded riêng.
4. Implement atomic run_exp, không overwrite.
5. Chạy runtime LVL isolation và concurrency tests.
Không đạt thì chưa cho phép GOLD preflight

Gate D — Preflight cho EXP-004
1. Kiểm tra checkpoint, prompt, config và manifest đã khóa.
2. Kiểm tra gold access và leak guard.
3. Kiểm tra scoring config, báo cáo và run directory.
4. Chỉ sau khi tất cả PASS mới cho chạy chiến dịch.

Lý do tôi đưa manifest và provenance lên sớm: chúng là nền xác định đang chấm cái gì, bằng nhãn nào, từ nguồn nào. Nếu đợi đến sau scoring mới bổ sung lineage, có thể phải làm lại kết quả đã chạy.

9. Quyết định cuối cùng — Andy nên duyệt gì?
Câu hỏi trong FID-005	Khuyến nghị
Duyệt 7 module, hoãn monitor, fuse?	Duyệt
Chép một phần manifest?	Duyệt có điều kiện — tách grouping, usage và independence
Viết mới score theo FID-000?	Duyệt bắt buộc
Duyệt 32 canary hiện có?	Duyệt, nhưng bổ sung các ca P0
Thêm licence vào COMMON?	Duyệt, đồng thời thêm lineage/evidence
Giữ release_gate chạy thử khi threshold provisional?	Duyệt có điều kiện — không cho trạng thái PASS chính thức
Cho phép T5 skip khi thiếu data?	Duyệt skip ở CI, nhưng không được đánh dấu FID-005 đạt
Cho phép run_exp --force ghi đè?	Không duyệt
Dùng FID-005 làm căn cứ tự động chạy EXP-004 GOLD?	Không duyệt — cần preflight độc lập

Các thay đổi phải đưa vào v0.3
P0 — bắt buộc trước khi code
1. Khóa thuật toán matching: maximum cardinality, sau đó maximum total IoU, deterministic tie-break.
2. Định nghĩa riêng box coverage, group recall và clean FP; trả numerator/denominator/status.
3. Phân biệt confirmed-clean với unannotated/uncertain/excluded.
4. Khóa bootstrap unit, cluster và cách resample paired GT/prediction.
5. Bắt buộc INCONCLUSIVE khi thiếu domain, thiếu mẫu hoặc undefined metric.
6. Bỏ quy tắc 30/31 frame khỏi physical grouping chung; tách source group, physical unit và independence cluster.
7. Thêm lineage verification thực tế cho provenance; schema-valid không đồng nghĩa verified.
8. run_exp atomic, chống race condition, không có đường overwrite.
9. T5 skip phải báo SKIPPED, không được tính PASS.
10. Thêm preflight riêng cho EXP-004 GOLD.
P1 — nên hoàn tất trong v0.3
- Khóa geometry coordinate contract.
- Hoàn thiện empty-mask semantics và RLE round-trip.
- Bổ sung schema và trạng thái annotation cho data.
- Tách role, usage permission và access history trong manifest.
- Khóa trạng thái PASS/REVIEW/FAIL cho cable mask.
- Bổ sung runtime isolation thay vì chỉ grep LVL.
- Bổ sung report metadata và metric config hash.

10. Kết luận tư vấn
Tôi đánh giá FID-005 là một bước chuyển quan trọng: AutoLine bắt đầu có khả năng tự chứng minh dữ liệu nào được dùng, phép đo được tính như thế nào, artefact đến từ đâu và kết quả thí nghiệm có bị ghi đè hay không.

Nhưng có một nguyên tắc tôi muốn nhấn mạnh:

Một thước đo sai nhưng có test xanh nguy hiểm hơn một thước đo chưa có.

Với FID này, ba rủi ro lớn nhất không phải là lỗi Python hay lỗi import:
1. Sai đơn vị độc lập — khiến CI quá hẹp và kết quả tự tin giả.
2. Sai semantics scoring — khiến recall, coverage, precision hoặc clean FP không phản ánh đúng FID-000.
3. Sai lineage/usage — khiến một kết quả có vẻ hợp lệ nhưng thực chất dùng sai dữ liệu, sai checkpoint hoặc đã tiếp xúc GOLD không đúng cách.
Vì vậy, quyết định của tôi là:
APPROVE WITH REQUIRED CHANGES
Cho phép Claude viết FID-005 v0.3 và chuẩn bị test fixtures. Chưa cho phép triển khai theo v0.2 nguyên trạng, chưa tuyên bố FID-005 VERIFIED, và chưa tự động mở cổng EXP-004 GOLD.

Điều kiện mở triển khai scoring chính thức: P0-1 đến P0-8 được phản ánh trong đặc tả và test; các canary có expected result tính tay; T5 có kết quả kiểm tra dữ liệu thật.

Một yêu cầu tôi muốn Andy giữ khi giao Claude: đừng để Claude vừa viết implementation vừa tự sửa expected result của canary để làm test xanh. Expected result phải được tính độc lập từ fixture và hợp đồng FID-000; nếu test đỏ thì sửa implementation hoặc làm rõ hợp đồng, không hạ tiêu chuẩn để hợp thức hóa code.

Bước tiếp theo hợp lý nhất là sửa FID-005 thành v0.3 — Implementation Contract, trong đó mỗi API có input/output, semantics, lỗi phải từ chối, và test chứng minh tương ứng.