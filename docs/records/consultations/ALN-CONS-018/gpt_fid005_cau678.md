Cross-check ALN-FID-005 v1.0 — trước khi giao code
Đặc tả đã được duyệt theo QĐ 44
 Chưa đủ căn cứ xác nhận code đạt


Kết luận: FID-005 v1.0 đã hấp thụ phần lớn các yêu cầu kỹ thuật quan trọng của lần phản biện trước: viết mới score và stats, nối dữ liệu với split lock, provenance hai tầng, canary theo từng lỗi, kiểm tra từng phần tử Hydro và run_exp chống ghi đè. Đây là một bước tiến thực chất so với v0.2.

Tuy nhiên, khi cross-check kỹ nội dung v1.0, tôi thấy 4 vấn đề cần xử lý trước khi code được coi là triển khai đúng hợp đồng, trong đó có hai điểm mâu thuẫn ngay bên trong FID. Ngoài ra còn một số chỗ cần khóa rõ để tránh hai người viết code hiểu khác nhau.

Lưu ý về phạm vi: đây là kiểm tra đặc tả và tính nhất quán với các quyết định AutoLine đã có, chưa phải kiểm tra trực tiếp source code. Không có source code của tám module trong nội dung hiện tại nên tôi không kết luận module nào đã IMPLEMENTED hay VERIFIED.
1. Bốn vấn đề quan trọng nhất
P0-1 — Q1–Q3 đang chờ Andy nhưng một số yêu cầu đã được viết như luật bắt buộc
Đây là vấn đề cần sửa trước tiên.

§6 xác nhận Q1–Q3 của FID-000 chưa được Andy duyệt riêng. Nhưng ở các phần khác, FID-005 đã đưa một số nội dung liên quan vào schema, hợp đồng đo và tiêu chí nghiệm thu như thể đã chốt.
Nội dung	Vị trí	Vấn đề
Box Hydro dùng rotation_correct	§3.1, D5	Q1 chưa duyệt nhưng schema đã bắt buộc box_method=rotation_correct
Không NMS trước ghép số chính	§3.2, S9	Q2 chưa duyệt nhưng hợp đồng và canary đã mô tả một cách xử lý cụ thể
clean_status và mẫu số	§3.1, §3.2, D8, S12, T5	Q3 chưa duyệt nhưng có quy tắc và số liệu kiểm tra mang ý nghĩa phân loại sạch/UNKNOWN

§6 đã nói D5, S9, S12 và phần mẫu số theo clean_status phải chờ. Nhưng điều đó chưa được phản ánh đầy đủ ở các phần triển khai.

Cần sửa:
- Gt.box_method có thể là trường bắt buộc để lưu nguồn phương pháp annotation, nhưng chưa được ép giá trị rotation_correct cho tới khi Q1 được duyệt.
- D5 phải ở trạng thái BLOCKED_PENDING_Q1.
- Không đưa logic NMS trước ghép vào số chính trước khi Q2 được duyệt. S9 không được dùng làm điều kiện nghiệm thu hiện hành.
- clean_status có thể được nạp và lưu nguyên trạng từ split lock; nhưng không được tự diễn giải thành quy tắc mẫu số chính thức khi Q3 chưa duyệt.
- D8, S12 và phần nghiệm thu T5 liên quan đến ngữ nghĩa clean/UNKNOWN phải phân biệt kiểm tra cấu trúc dữ liệu với kiểm tra hợp đồng chấm điểm.
Đặc biệt, §3.2 viết:
match(...): ... không tự NMS, top-K, gộp box.

Trong khi S9 lại có canary liên quan đến NMS trước ghép. Hai nội dung có thể cùng tồn tại nếu S9 chỉ là kiểm tra một phương án bị cấm, nhưng vì Q2 chưa được duyệt, phải ghi rõ S9 là canary chờ quyết định, không phải luật đã có hiệu lực.

Đánh giá: P0 vì nếu code hóa các nội dung đang chờ duyệt, FID-005 sẽ tự quyết định thay Andy một phần hợp đồng FID-000.

P0-2 — physical_unit_id đang bị lẫn với định danh ảnh trùng SHA
Đây là lỗi mô hình dữ liệu có thể gây sai đơn vị đánh giá.

§3.1 định nghĩa:
- source_group_id: (cable, anomaly_id).
- physical_unit_id: bằng source_group_id trên Hydro, có thể khác khi có bằng chứng.
- independence_cluster_id: cụm chung khung từ split lock.
Nhưng MF8 lại yêu cầu:
Hai tệp cùng SHA, khác tên → cùng physical_unit_id, chấm đếm 1.

Hai khái niệm này không tương đương:
- Cùng SHA chứng minh hai tệp có cùng nội dung byte.
- Cùng physical unit nói rằng chúng đại diện cùng một đơn vị vật lý / đối tượng lỗi.
- Cùng independence cluster nói rằng chúng phải được giữ cùng nhau khi chia tập hoặc bootstrap.
Một ảnh trùng byte không tự chứng minh hai bản ghi thuộc cùng một lỗi vật lý. Ngược lại, cùng một lỗi vật lý có thể được chụp thành nhiều ảnh khác SHA.

Ví dụ: hai video có thể chứa một ảnh bị sao chép nguyên vẹn, nhưng hai bản ghi nguồn vẫn có các quan hệ vật lý và lineage cần được bảo toàn. Không nên dùng thao tác deduplicate file để tự động gộp đơn vị lỗi.

Đề nghị sửa mô hình thành bốn định danh riêng:
Định danh	Ý nghĩa	Nguồn quyết định
source_group_id	Nhóm lỗi theo dữ liệu nguồn	cable, anomaly_id
physical_unit_id	Đơn vị lỗi vật lý	Bằng chứng vật lý / quy tắc nguồn được duyệt
independence_cluster_id	Đơn vị không được tách khi split/bootstrap	Tệp chia khóa
content_sha256 hoặc image_content_id	Nội dung ảnh trùng nhau	Hash tệp hoặc hash pixel theo quy ước riêng

MF8 nên sửa thành:
- Hai tệp cùng SHA → cùng image_content_id.
- Manifest ghi nhận quan hệ duplicate.
- Quy tắc đếm ảnh trùng và xử lý khi chấm phải theo hợp đồng riêng.
- Không tự gộp physical_unit_id chỉ vì cùng SHA.
- Nếu cần gộp physical unit, phải có bằng chứng và quy tắc rõ ràng.
Cũng cần phân biệt source_sha256 của Frame là hash tệp hay hash pixel. Không được dùng hai loại hash thay thế nhau.

Đánh giá: P0 vì lỗi này có thể làm sai mẫu số, đơn vị bootstrap, số nhóm lỗi và kết quả so sánh.

P0-3 — Thuật toán Hungarian chưa được đặc tả đủ để bảo đảm tối ưu đúng thứ tự
FID-005 đã cải thiện đáng kể phần matching:
1. Tối đa số cặp ghép.
2. Sau đó tối đa tổng IoU.
3. Tie-break theo pred_id, gt_id.
Đây là thứ tự đúng với hợp đồng đang mô tả.

Tuy nhiên, cách viết:
Hungarian, trọng số N + IoU

chưa đủ để code độc lập và bảo đảm đúng.

Nếu dùng một trọng số tổng hợp, cần chứng minh hệ số N lớn đủ để mọi phương án có nhiều cặp hơn luôn thắng mọi phương án có ít cặp hơn, bất kể tổng IoU. Đồng thời phải xác định cách xử lý các cặp không đủ ngưỡng IoU.

Đề nghị khóa thuật toán thành hai tầng:
- Tầng 1: tối ưu số cặp hợp lệ, chỉ những cặp có IoU >= threshold mới được tham gia.
- Tầng 2: trong tập lời giải có số cặp tối đa, tối ưu tổng IoU.
- Tầng 3: nếu vẫn hòa, áp dụng thứ tự từ điển (pred_id, gt_id) để có kết quả xác định.
Không nên thêm epsilon tùy tiện để tạo tie-break vào tổng IoU, vì epsilon có thể thay đổi thứ tự tối ưu IoU thật.

Cần bổ sung rõ:
- Cách biểu diễn cạnh không hợp lệ trong ma trận Hungarian.
- Cách thêm dummy nodes.
- Cách xử lý ID trùng, ID thiếu.
- Cách xử lý IoU không hữu hạn (NaN, Inf).
- Tie-break phải độc lập với thứ tự đầu vào.
S5–S7 hiện là bộ test tốt, nhưng chưa chứng minh hết các điều kiện trên.

Đánh giá: P0 vì một bộ matching có thể qua các fixture hiện tại nhưng vẫn sai ở các ma trận lớn hoặc trường hợp hòa.

P0-4 — stats.bootstrap_ci chưa khóa đủ hợp đồng thống kê
§3.2 đã khóa đúng điểm quan trọng: bootstrap theo independence_cluster_id, gold và prediction của cùng cụm phải đi cùng nhau, fold không phải đơn vị mẫu độc lập.

Nhưng chữ ký hiện tại:
bootstrap_ci(metric, resample_unit, strata, n=2000, seed)



vẫn chưa đủ để hai người triển khai cho cùng một kết quả.

Còn thiếu:
- Loại khoảng tin cậy: percentile, BCa hay phương pháp khác?
- Mức tin cậy: 95% hay giá trị khác?
- Cách lấy mẫu cụm có hoàn lại.
- Khi phân tầng, lấy mẫu trong từng tầng hay giữ tỷ lệ tầng?
- Cách xử lý bootstrap replicate có mẫu số bằng 0.
- Điều kiện tối thiểu về số cụm.
- Trả UNDEFINED hay INCONCLUSIVE khi không đủ dữ liệu.
- Wilson áp dụng cho loại tỷ lệ nào và đơn vị đếm nào.
- Đối với so sánh hai model, hai model có dùng cùng bootstrap sample để giữ paired comparison không?
ST1–ST3 chưa bao phủ các trường hợp này.

Đề nghị: thêm một mục BootstrapContract vào FID-005, khóa đầy đủ thuật toán và output. Không cần thay đổi ý tưởng lấy mẫu theo cluster; chỉ cần làm cho nó tái lập và kiểm chứng được.

2. Các vấn đề P1 cần bổ sung trước khi hoàn tất code
2.1. Schema data: tên trường chưa nhất quán
§3.1 dùng independence_cluster_id, nhưng Frame lại khai báo cluster_id.

Đề nghị chỉ dùng một tên xuyên suốt:
independence_cluster_id



Tương tự, cần xác định fold thuộc về:
- frame;
- cluster;
- group;
- hay vai trò của frame trong một split cụ thể.
Về mặt logic, fold được gán ở cấp đơn vị chia tập và phải được kế thừa xuống các frame liên quan. Không nên cho phép các frame trong cùng cluster có fold khác nhau.

Frame.frame_id hiện là tên tệp không đuôi. Cần kiểm tra khả năng trùng tên giữa domain/video/cable. Nếu chỉ dùng tên tệp, phải có quy tắc duy nhất toàn dataset; nếu không, nên có ID định danh toàn cục và giữ filename riêng.
2.2. Khóa nhóm phải có phạm vi duy nhất và kiểm tra toàn phần
D4 và D7 đã giải quyết đúng vấn đề khóa lệch C01:000_01 và C1:000_01.

Tuy nhiên, hàm khóa chung cần khóa thêm:
- Chuẩn hóa cable trước khi tạo khóa.
- Xác định anomaly_id có duy nhất toàn Hydro hay chỉ trong một phạm vi nguồn.
- Không được tự chuyển đổi một giá trị lỗi thành khóa hợp lệ.
- Kiểm tra không mất group khi nối với split lock.
- Kiểm tra không nhân bản group khi join.
- Kiểm tra mọi frame thuộc đúng một nhóm theo hợp đồng.
Tôi đồng ý với nguyên tắc không có phép nối thiếu dữ liệu rồi âm thầm bỏ qua.
2.3. confidence threshold cần ràng buộc chặt với tập hiệu chỉnh
FID-005 nói ngưỡng confidence là một giá trị duy nhất, đọc từ cấu hình có nguồn và không quét trên tập chấm.

Đúng, nhưng cần yêu cầu provenance của ngưỡng ghi rõ:
- calibration dataset/manifest hash;
- split hoặc partition dùng để hiệu chỉnh;
- metric/criterion dùng chọn ngưỡng;
- người hoặc chương trình chọn;
- phiên bản cấu hình;
- hash cấu hình;
- thời điểm khóa.
Nếu không, code có thể không quét ngưỡng trên tập chấm nhưng vẫn nhận một ngưỡng được chọn từ chính tập chấm ở bước trước.
2.4. r_at_k phải tách biệt rõ với số chính
r_at_k(k=10) được mô tả có NMS cùng lớp trước top-10 và là số phụ.

Cần ghi rõ trong MetricResult hoặc scoring config rằng:
- Đây là metric phụ, không thay thế số chính.
- NMS của R@10 không được tái sử dụng ngầm cho match() số chính.
- Thứ tự NMS → top-K là cố định cho R@10.
- Cấu hình NMS, IoU NMS và top-K phải nằm trong hash cấu hình chấm.
Nếu không, code có thể dùng chung một pipeline prediction rồi vô tình áp NMS cho cả số chính.
2.5. Provenance hai tầng đúng hướng, nhưng P1–P8 chưa đủ chứng minh lineage
Tách SCHEMA_VALID và LINEAGE_VERIFIED là một thiết kế tốt.

Nhưng hiện P8 mới kiểm tra cha không tồn tại. Chưa thấy test cho:
- Chuỗi cha nhiều tầng.
- Chu kỳ lineage.
- Cha có hash sai.
- Artefact cha bị thay đổi sau khi provenance được tạo.
- Một artefact có nhiều cha.
- Một cha thuộc Gold.
- Cache được tạo từ một artefact không có provenance.
- File cấu hình khai báo đúng hash nhưng bị thay sau khi kiểm tra.
Đặc biệt, §3.3 viết “cha truy được”, nhưng chưa quy định truy đến đâu: cha trực tiếp hay toàn bộ ancestry.

Tôi đề nghị FID-005 khóa mức kiểm tra hash thực tế của artefact và liên kết cha trực tiếp; phần lineage Gold sâu hơn phải dùng cùng hợp đồng với FID-006, không tự xây một cơ chế thứ hai.

licence cũng cần tra được mã DS và dòng SRS-DATA-015 từ registry hoặc bảng nguồn có thể kiểm chứng, không chỉ kiểm tra chuỗi có đúng định dạng.
2.6. leak_guard(context) có dependency cần khóa interface
FID-005 nói gọi autoline.leak_guard, không viết lại. Đây là quyết định đúng.

Nhưng context hiện gồm:
- manifest hash;
- fold;
- domain;
- danh sách nhóm/cụm train, calibration, scoring;
- checkpoint;
- purpose.
Cần khóa interface với FID-006:
- Tên field và kiểu dữ liệu.
- Cách truyền danh sách ID và hash.
- Kết quả trả về.
- Lỗi nào làm từ chối.
- Không có leak_guard hoặc phiên bản API không tương thích thì hành vi là gì.
Đây là dependency thực sự, không nên để code FID-005 tự tạo một interface tạm rồi FID-006 phải sửa ngược lại.

Cũng cần nhớ các lỗ hổng H1–H3 đã phát hiện ở leak_guard.py v0. Không được coi lời gọi leak_guard() là bằng chứng tự thân rằng lineage Gold và fold đã được bảo vệ đầy đủ.
2.7. manifest.build cần kiểm tra snapshot đầu vào
MF7 và MF10 đã kiểm tra deterministic build và ghi tệp nguyên tử. Tốt.

Nhưng atomic write không tự đảm bảo dữ liệu nguồn không thay đổi giữa lúc đọc và lúc hash.

Cần thêm kiểm tra:
- Tệp ảnh thay đổi trong khi build.
- Tệp biến mất sau khi scan nhưng trước khi hash.
- Cùng một manifest được hai tiến trình build đồng thời.
- Tệp manifest được thay thế giữa lúc build và lúc dùng.
- Hash của ảnh và hash ghi trong manifest phải tương ứng với cùng một snapshot.
MF8 cần sửa như P0-2: hash trùng không đồng nghĩa physical unit trùng.
2.8. run_exp cần bổ sung hành vi khi crash và khởi động lại
Thiết kế mkdir nguyên tử là đúng để chống hai tiến trình cùng tạo một lượt.

Nhưng còn một trường hợp:
1. Tạo thư mục lượt thành công.
2. Tiến trình crash trước khi ghi RUN_INFO.json.
3. Lần chạy tiếp theo thấy thư mục đã tồn tại và từ chối.
Điều này an toàn hơn ghi đè, nhưng cần quy định trạng thái của thư mục đó: INCOMPLETE, ABANDONED hay FAILED.

Không nên tự động tiếp tục hoặc tái sử dụng thư mục lượt cũ. Nếu cần retry, phải tạo run mới và có parent_run_id.

R3 cần kiểm tra cả crash trước khi ghi RUNNING, giữa lúc ghi RUNNING, và trong giai đoạn hoàn tất. Không chỉ kiểm tra một điểm crash duy nhất.

3. Cross-check các tiêu chí T1–T7 và canary
Tiêu chí	Đánh giá	Nhận xét
T1 — SO_KE_THUA	Đạt về thiết kế	Đúng khi tag chưa truy cập được thì ghi SHA nguồn; không tự nhận tương đương tag
T2 — C01–C18 + FID-000	Cần phân loại	Không thể yêu cầu tất cả case liên quan Q1–Q3 xanh như luật đã duyệt
T3 — Mutation	Đạt về hướng	Phải phân biệt test đỏ đúng luật với test đỏ do lỗi dựng fixture
T4 — Không phụ thuộc LVL	Cần mở rộng	AST scan chưa bắt được mọi đường import động, subprocess, config và đường dẫn runtime
T5 — Hydro	Cần tách	Đối chiếu từng phần tử là đúng; phần clean semantics chờ Q3
T6 — run_exp	Cần mở rộng	Cần kiểm tra trạng thái thư mục sau crash và retry
T7 — Không thể làm ngầm	Đạt về ý tưởng	Cần thêm canary cho các lỗ hổng matching, bootstrap và threshold provenance

Riêng T5 — không nên gộp tất cả vào một PASS
Tôi đề nghị tách T5 thành các phần:
- T5a: danh sách 4.798 frame Hydro, đối chiếu từng ID.
- T5b: 3.864 GT, đối chiếu gt_id, class, box, muc, rotation.
- T5c: 193 group, 236 group/class pairs, 114 independence clusters, 5 nhóm hai mặt.
- T5d: fold từng group/cluster, đối chiếu split lock và SHA.
- T5e: clean_status từng frame, kiểm tra giá trị nguồn; chưa diễn giải mẫu số chính thức khi Q3 chưa duyệt.
- T5f: kiểm tra không thiếu/không thừa phần tử, không chỉ so tổng.
- T5g: ghi manifest hash, split hash và phiên bản nguồn.
Thiếu data/raw phải là SKIPPED_NO_DATA, không phải PASS. FID-005 không được ghi DONE nếu T5 chưa thực hiện được.

Đây là một điều kiện rất quan trọng: không được biến việc không có dữ liệu kiểm tra thành bằng chứng code đúng.

4. Những điểm tôi đồng ý giữ nguyên
Các quyết định sau trong v1.0 nên được bảo toàn, không nên quay lại cách làm cũ của LVL:
1. Viết mới score theo FID-000, không mang mặc định IoU 0,3 và cách quét confidence của LVL.
2. Tách stats khỏi lõi đo.
3. Dùng một hàm khóa group chung giữa data và split.
4. Nối toàn phần với split lock; không âm thầm bỏ frame/group thiếu.
5. Tách source_group_id, physical_unit_id và independence_cluster_id.
6. MetricResult có tử số, mẫu số, trạng thái, đơn vị và hash cấu hình.
7. Mẫu số 0 là UNDEFINED, không tự trả 0 hoặc 1.
8. Tách SCHEMA_VALID và LINEAGE_VERIFIED.
9. prep không nhận mask REVIEW/FAIL cho mục đích official.
10. allow_degraded chỉ dùng cho diagnostic_only.
11. run_exp không có cờ ghi đè và tạo lượt mới.
12. Không cấp quyền chạy Gold qua FID-005.
Các quyết định này phù hợp với hướng AutoLine: số liệu phải truy được nguồn, và một kết quả có vẻ đẹp nhưng không truy được dữ liệu/cấu hình không được coi là kết quả đáng tin.
5. Bảng sửa đề nghị trước khi code
Ưu tiên	Việc cần làm	Cách xử lý
P0	Q1–Q3 chưa duyệt nhưng nội dung đã xuất hiện như luật	Gắn trạng thái pending cho schema semantics, D5/S9/S12 và mẫu số clean
P0	SHA ảnh bị dùng để gộp physical unit	Tách image_content_id khỏi physical_unit_id; sửa MF8
P0	Matching chưa khóa đủ thuật toán tối ưu nhiều tầng	Bổ sung hợp đồng Hungarian, dummy nodes, invalid edges, tie-break
P0	Bootstrap chưa khóa phương pháp thống kê	Bổ sung BootstrapContract
P1	cluster_id và independence_cluster_id không thống nhất	Chỉ dùng một tên
P1	Fold chưa xác định rõ cấp gán	Khóa ở group/cluster, kiểm tra tính nhất quán
P1	Threshold provenance còn thiếu	Ghi calibration manifest, partition, criterion và hash
P1	Provenance lineage chưa đủ test	Bổ sung ancestry, cycle, parent hash, cache và multi-parent
P1	Interface leak_guard chưa khóa	Đồng bộ schema với FID-006
P1	Manifest build chưa bảo đảm snapshot	Bổ sung mutation/race canary
P1	run_exp chưa có hợp đồng crash recovery	Bổ sung trạng thái incomplete và quy tắc retry
P1	T5 và T2 có phần phụ thuộc Q1–Q3	Tách test cấu trúc khỏi test hợp đồng đã duyệt

6. Quyết định triển khai tôi đề xuất
Không cần mở lại toàn bộ QĐ 44. QĐ 44 đã duyệt câu 1–4; các sửa đổi ở đây nhằm làm cho code tuân thủ đúng phần đã duyệt và không tự giải quyết câu 5.
Có thể triển khai ngay
GO
- geometry, masks: phần không phụ thuộc quyết định Q1.
- data: schema nền, khóa group, split lock, kiểm tra hash và tính toàn phần.
- score: matching và MetricResult theo các phần FID-000 đã thực sự được duyệt.
- stats: sau khi khóa BootstrapContract.
- manifest: hash, deterministic build, usage và kiểm tra snapshot.
- provenance: schema validation và kiểm tra hash thực tế.
- run_exp: atomic creation và no-overwrite.

Chưa được tự quyết định trong code
BLOCKED
- Q1: bắt buộc box gold Hydro dùng rotation_correct.
- Q2: quy tắc NMS đối với số chính.
- Q3: ngữ nghĩa clean_status và mẫu số khung sạch.
- D5, S9, S12 và phần T5 liên quan ngữ nghĩa Q1–Q3.
- Interface enforcement của leak_guard nếu FID-006 chưa khóa API tương ứng.
  
  Không được tuyên bố
NOT VERIFIED
- FID-005 đã IMPLEMENTED chỉ vì đặc tả APPROVED.
- Canary đã ENFORCED chỉ vì đã viết test.
- LINEAGE_VERIFIED đồng nghĩa với không thể có Gold leakage.
- T5 PASS khi thiếu dữ liệu Hydro.
- Số liệu PROVISIONAL là kết luận gate chính thức.

7. Kết luận cuối
Tôi đánh giá FID-005 v1.0 là đặc tả đã được duyệt, có chất lượng tốt và đủ cơ sở để bắt đầu triển khai theo từng cổng, nhưng chưa nên giao code với cách hiểu “mọi dòng trong FID đều đã là luật cuối cùng”.

Bốn việc cần xử lý trước khi chốt hợp đồng code là:
1. Tách rõ các phần đang chờ Q1–Q3.
2. Sửa định nghĩa trùng SHA và physical_unit_id.
3. Khóa chính xác thuật toán matching.
4. Khóa BootstrapContract.
Sau đó mới nên chốt interface giữa score, stats, manifest, provenance và leak_guard, tránh viết xong rồi phải sửa API khi FID-006 triển khai.

Verdict: APPROVED AS SPECIFICATION; IMPLEMENTATION STARTABLE WITH BLOCKED ITEMS; NOT YET VERIFIED.

Đây là điểm tôi muốn giữ nghiêm: FID-005 v1.0 có thể được APPROVED, nhưng code chỉ được đánh dấu hoàn thành khi từng cổng có bằng chứng thực tế, đặc biệt là T5 dữ liệu thật và T3 mutation.

----------------
Tôi đánh giá ba câu này theo góc độ khóa luật đo lường và tính nhất quán với FID-005 v1.0, FID-000 và FID-006 như sau.
Kết luận chung
Câu 6: Đồng ý


Câu 7: Đồng ý có điều kiện


Câu 8: Chưa đủ căn cứ duyệt
Câu 6 — Ảnh trùng nội dung thì chấm thế nào?
Chọn (a): vẫn đếm mỗi khung hình một lần, đồng thời báo số khung trùng.

Lý do:
- FID-000 hiện đang đo theo khung hình và nhóm lỗi; gộp ảnh sẽ thay đổi mẫu số và cách diễn giải metric.
- 11 ảnh trùng của LineVue là thông tin cần công khai, không phải lý do tự động thay đổi luật chấm.
- Hydro chưa có ảnh trùng được xác nhận, nên chưa có căn cứ để áp dụng một quy tắc gộp chung.
Điều kiện cần ghi thêm:
1. Báo số ảnh trùng, số nhóm chứa ảnh trùng và danh sách ID liên quan.
2. Không tự ý xóa ảnh hoặc gộp GT khi tính metric chính.
3. Kiểm tra ảnh trùng không làm sai lệch bootstrap: các ảnh thuộc cùng cụm phụ thuộc phải được resample cùng cụm theo independence_cluster_id của FID-005.
4. Phân biệt ảnh trùng chính xác với ảnh gần giống; không tự động gộp near-duplicate.
Câu 7 — Khi nào KTC bootstrap không kết luận được?
Có thể chấp nhận ngưỡng 5% như một quy tắc vận hành tạm thời, nhưng không được coi đây là ngưỡng đã có căn cứ thực nghiệm.

Với 2.000 lần bootstrap:
- Số lần không tính được do mẫu số bằng 0: invalid_replicates.
- Tỷ lệ không tính được: invalid_replicates / 2000.
- Nếu tỷ lệ lớn hơn 5%: metric lớp đó ghi INCONCLUSIVE, không công bố KTC như kết quả hợp lệ.
- Nếu tỷ lệ không vượt 5%: có thể tính KTC từ các lần hợp lệ, nhưng phải báo số lần bị loại và tỷ lệ loại.
Có hai điểm cần khóa rõ trong FID-005:
1. Không được hiểu “bỏ và đếm lại” là tiếp tục lấy mẫu cho đến khi đủ 2.000 mẫu hợp lệ rồi giấu số lần thất bại. Phải lưu cả số lần thử, số lần hợp lệ và số lần không hợp lệ.
2. Trường hợp không đủ mẫu hợp lệ hoặc không thể tính KTC vì nguyên nhân khác cũng phải dẫn đến INCONCLUSIVE, không được tự động bỏ qua.
Ngưỡng 5% nên mang trạng thái PROVISIONAL, chờ Andy duyệt hoặc có phân tích độ nhạy. Không được dùng nó để tuyên bố chất lượng mô hình tốt hơn.
Câu 8 — Duyệt FID-005 v1.1
Chưa nên trả lời APPROVED ngay chỉ dựa trên mô tả tóm tắt.

Tôi đồng ý với hướng sửa, nhưng cần phân biệt hai việc:
- Duyệt nguyên tắc: có thể đồng ý với hướng sửa được mô tả.
- Duyệt toàn văn v1.1: cần đối chiếu chính xác từng thay đổi, đặc biệt những phần ảnh hưởng đến phép đo và các điều kiện chờ duyệt.
Các điểm bắt buộc phải kiểm tra:
Hạng mục	Điều kiện để duyệt
Q1–Q3	Được tách rõ thành câu hỏi chờ Andy duyệt; không có code tự chọn phương án khi chưa duyệt
MF8	Có mô tả lỗi, cách sửa, test tái hiện lỗi cũ và test xác nhận đã sửa
Ghép box	Đúng quy tắc một-một, class-aware, tối đa cardinality rồi tối đa tổng IoU; tie-break xác định
Bootstrap	Resample theo independence_cluster_id, không coi fold là cụm độc lập; lưu số lần hợp lệ và không hợp lệ
19 canary mới	Có ID, mục tiêu, điều kiện đầu vào, kết quả kỳ vọng và lý do phải fail/pass
Tổng 82 canary	Có danh sách kiểm kê, không chỉ ghi tổng số; phân biệt canary âm tính, dương tính và mutation
Trạng thái	APPROVED văn bản không đồng nghĩa IMPLEMENTED, WIRED, ENFORCED hoặc VERIFIED

Một lưu ý quan trọng: câu 7 và câu 8 không nên bị nhập làm một. Nếu ngưỡng 5% chưa được Andy duyệt, FID-005 vẫn có thể ghi nhận quy tắc bootstrap và trạng thái ngưỡng PROVISIONAL; không được biến đề xuất 5% thành tiêu chuẩn chính thức chỉ vì v1.1 được duyệt.
Nội dung trả lời đề xuất cho FID-005
Có thể gửi lại ngắn gọn như sau:
Câu 6: Chọn (a). Ảnh trùng vẫn được tính theo từng khung hình trong metric chính, không gộp mẫu số. Báo cáo riêng số ảnh trùng và nhóm chứa ảnh trùng. Bootstrap vẫn phải tuân theo independence_cluster_id.

Câu 7: Đồng ý đề xuất ngưỡng 5% ở trạng thái PROVISIONAL. Với 2.000 lần bootstrap, nếu hơn 100 lần không tính được do mẫu số bằng 0 thì metric lớp đó ghi INCONCLUSIVE. Báo đầy đủ số lần thử, hợp lệ và không hợp lệ; không được che số lần thất bại bằng cách lấy mẫu bù.

Câu 8: Đồng ý hướng sửa v1.1, nhưng chỉ APPROVE toàn văn sau khi kiểm tra nội dung MF8, Q1–Q3, quy tắc ghép box, bootstrap và danh sách đầy đủ 82 canary. Q1–Q3 tiếp tục là trạng thái chờ Andy duyệt, không được coi là đã khóa.

Đề nghị: gửi toàn văn FID-005 v1.1 để tôi cross-check trực tiếp trước khi chốt Câu 8. Hiện tôi mới có nội dung ba câu trả lời, chưa có đủ văn bản sửa đổi để xác nhận 19 canary mới và MF8 đã được xử lý đúng.