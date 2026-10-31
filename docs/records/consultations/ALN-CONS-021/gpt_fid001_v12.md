CROSS-CHECK ALN-FID-001 v1.2 — trước khi code
Thiết kế chia fold: có nền tảng tốt
 Chưa đủ căn cứ xác nhận split đúng và an toàn để train


Tôi đồng ý với cảnh báo của bạn: Hydro chia sai thì mọi kết quả train, chọn mô hình và đánh giá nội bộ phía sau đều có thể sai theo một cách có hệ thống. Đây không phải lỗi nhỏ của một module split; nó làm hỏng đơn vị độc lập, tạo leakage, khiến metric quá lạc quan hoặc làm mất dữ liệu đánh giá.

Kết luận hiện tại: chưa nên code theo FID-001 v1.2 nguyên trạng. Tôi duyệt hướng thiết kế 5-fold theo cụm, nhưng cần đóng một số điểm P0 trước khi triển khai. Đặc biệt, phải phân biệt ba việc:
1. Chia nhóm/cụm: nhóm nào thuộc fold nào — đây là cấu trúc độc lập cốt lõi.
2. Gán vai train/chọn/chấm và vùng đệm: ảnh nào được phép dùng ở từng lượt — đây là chính sách sử dụng dữ liệu.
3. Chứng minh không rò: hash, lineage, near-duplicate, nguồn video, tương quan vật lý — đây là kiểm soát tính hợp lệ, không thể suy ra chỉ từ việc cụm không bị tách.
FID-001 đã nói đúng rằng không có kết luận LEAK_FREE. Nhưng một số kiểm tra hiện được mô tả chưa đủ để bảo đảm các khẳng định còn lại.
1. P0 — các điểm phải sửa hoặc xác minh trước code
P0.1 — Đơn vị cụm 114 phải được dựng lại độc lập, không chỉ tin vào con số inventory
FID-001 định nghĩa:
- Nhóm = (cable, anomaly_id), gộp mặt A/B và mọi lượt.
- Cụm = thành phần liên thông của các nhóm có chung ít nhất một khung.
- Cụm là đơn vị gán fold.
Đây là lựa chọn hợp lý nếu quan hệ “chung khung” thực sự được dựng từ annotation/frame membership đầy đủ. Nhưng cần khóa rõ thuật toán dựng đồ thị:
- Node là source_group_id, không phải anomaly_id đơn lẻ.
- Edge giữa hai nhóm chỉ được tạo khi cùng xuất hiện trên cùng một frame_id đã chuẩn hóa và duy nhất.
- Thành phần liên thông phải tính bắc cầu: A chung khung với B, B chung khung với C thì A/B/C cùng cụm, kể cả A và C không trực tiếp chung khung.
- Một frame có nhiều nhóm phải nối tất cả các nhóm đó vào cùng thành phần.
- Không được dùng tên file, thứ tự dòng, video hoặc anomaly_id đơn lẻ làm đại diện thay cho khóa định danh.
Canary bắt buộc: A–B chung frame 1, B–C chung frame 2, A–C không chung frame; kết quả phải là một cụm duy nhất. Thêm ca một frame có 3+ nhóm và ca anomaly_id trùng giữa hai cable nhưng phải là hai nhóm khác nhau.

Điểm đáng chú ý: test dựng tay hiện chỉ mô tả A/B chung một khung, C riêng. Nó chưa kiểm tra tính bắc cầu. Nếu implementation chỉ gom các cặp trực tiếp hoặc dùng cách grouping sai, số 114 vẫn có thể xuất hiện nhưng cấu trúc cụm sai.
P0.2 — Phải chứng minh khóa nhóm khớp FID-005, không chỉ khớp số lượng
FID-005 v1.2 đã định nghĩa source_group_id=(cable, anomaly_id) và independence_cluster_id từ locked split; trước đó đã có lỗi chuẩn hóa khóa như C01:000_01 và C1:000_01 khiến giao nhau bằng 0/193.

Do đó, FID-001 phải dùng cùng một hàm chuẩn hóa khóa với FID-005 hoặc một schema chung được kiểm thử. Không được có hai implementation độc lập cho:
- chuẩn hóa cable;
- chuẩn hóa anomaly_id;
- dựng source_group_id;
- ánh xạ source_group_id → independence_cluster_id.
Điều kiện: join đầy đủ hai chiều giữa danh sách nhóm trong split và danh sách nhóm từ dataset/manifest FID-005. Phải báo cáo rõ missing_left, missing_right, duplicate key và collision; không chỉ kiểm tra tổng số 193.

Tôi xem đây là P0 vì một split hoàn toàn có thể có 193 nhóm và 114 cụm nhưng không khớp với nhóm mà code train/score sử dụng.
P0.3 — Cách gán vai fold đang có nguy cơ làm sai ý nghĩa “chọn” và “chấm”
FID-001 nói:
- Mỗi lượt: train 3 fold / chọn 1 fold / chấm 1 fold.
- Fold chọn = fold kế tiếp, modulo 5.
- Cấu hình cuối: chọn trong 4 fold train rồi train lại trên 4.
- Không chọn gì trên fold chấm.
Cần làm rõ bằng bảng chính xác cho cả 5 lượt. Ví dụ, nếu score = Fk, select = F(k+1) mod 5, thì 3 fold còn lại là train. Nhưng dòng “cấu hình cuối: chọn trong 4 fold train rồi train lại trên 4” có thể bị hiểu thành dùng cả fold chấm ở bước chọn cuối.

Tôi đề nghị ghi rõ quy trình:
1. Outer scoring fold được giữ nguyên, không tham gia train, calibration, threshold/model selection hay preprocessing fit.
2. Các quyết định chọn cấu hình chỉ dùng dữ liệu thuộc outer-train.
3. Sau khi chọn xong, có thể train lại trên toàn bộ outer-train theo quy trình đã khóa.
4. Outer-scoring fold chỉ được mở để chấm một lần theo cấu hình đã khóa.
Có một điểm cần đối chiếu trực tiếp với FID-000 v0.5 và FID-005 v1.2: FID-000 yêu cầu hiệu chỉnh lồng trong outer-train; FID-005 đã mô tả nested grouped calibration. Không được coi fold “chọn” kế tiếp là calibration fold nếu điều đó khiến outer-train không còn đủ cấu trúc hoặc làm thay đổi giao thức nested calibration đã duyệt.
P0.4 — Vùng đệm ±0,5 giây: phép tính và phạm vi áp dụng chưa đủ chặt
FID-001 đã ghi rõ đây là cỡ tạm, không tuyên bố đủ chặn rò. Điều đó tốt. Tuy nhiên, các điều kiện sau phải được định nghĩa chính xác trước khi code:
- “Số khung gốc / 30” đang giả định tốc độ 30 fps. Nếu video có frame rate khác, variable frame rate, dropped frames hoặc frame extraction không đều thì 15 frame không nhất thiết bằng 0,5 giây.
- Khoảng cách 15 frame bị drop, 16 frame giữ phải được xác định là khoảng cách tuyệt đối theo frame_no trong cùng video hay theo timestamp thực.
- Vùng đệm phải áp dụng quanh frame của cả vai chọn và chấm, đúng như §3.7, không chỉ quanh frame có box.
- Cần xác định cách xử lý nhiều frame tham chiếu trong cùng video, hai phía của một mốc và trường hợp mốc nằm sát đầu/cuối video.
- Không được drop frame thuộc fold khác chỉ vì nó gần frame scoring mà không ghi rõ drop_reason, reference_frame_id, reference_role, distance_frames và distance_seconds.
Điểm cần sửa: test “cách 15 drop, 16 giữ” chỉ hợp lệ nếu khoảng cách được tính theo định nghĩa đã khóa. Cần thêm test khác video, khác pass, frame number reset, timestamp không đều và hai mốc buffer chồng lấn.

Quan trọng hơn: vùng đệm không được làm thay đổi assignment cluster → fold hoặc mẫu số của thống kê số nhóm theo fold. Nó chỉ thay đổi trạng thái sử dụng frame trong một lượt.
P0.5 — K1 gán khung sạch có thể đưa ảnh âm vào sai fold nếu dùng “vết gần nhất” không đúng khóa
K1: khung sạch được gán theo vết gần nhất cùng video; bằng nhau thì chọn fold nhỏ hơn.

Cần xác định “vết” ở đây là:
- frame có defect group;
- frame có box;
- hay frame chứa annotation có source_group_id.
Nếu một frame có nhiều nhóm hoặc nhiều vết, fold tham chiếu phải duy nhất và không mâu thuẫn. Nếu các mốc gần nhất cùng khoảng cách nhưng thuộc nhiều fold, quy tắc “fold nhỏ hơn” có thể che một tình huống đáng ngờ: ảnh sạch nằm giữa hai vùng có các nhóm khác fold.

Tôi đề nghị:
- Chỉ gán CONFIRMED_CLEAN theo K1 nếu có đúng một kết quả fold sau khi áp dụng tie rule đã khóa.
- Lưu clean_reference_frame_id, clean_reference_group_id hoặc danh sách tham chiếu, khoảng cách và lý do gán.
- Nếu hai phía gần nhất thuộc fold khác nhau, đánh dấu REVIEW/AMBIGUOUS hoặc áp dụng quy tắc bảo thủ đã được Andy duyệt; không âm thầm chọn fold nhỏ hơn.
- UNKNOWN_OR_UNOBSERVABLE tuyệt đối không trở thành negative qua bất kỳ bước buffer, split, prep hoặc loader nào.
Nếu K1 là chính sách đã được Andy duyệt, không tự ý đổi quy tắc nghiệp vụ; nhưng phải chứng minh cách triển khai đúng chính sách và giữ đủ provenance để audit.
P0.6 — Kiểm tra hash không thể chỉ kiểm tra “sha không trùng khác vai”
§3.7 yêu cầu SHA tệp + pixel không trùng khác vai. Nhưng cần định nghĩa vai ở đây là fold, train/select/score, hay cả các domain và phiên bản dataset.

Theo FID-005 v1.2:
- file_sha256 là hash byte tệp;
- image_content_id là hash pixel sau canonicalization;
- hai trường này không thể thay thế nhau.
FID-001 phải ghi rõ:
- file_sha256 được tính trên byte nào, tại thời điểm nào;
- pixel hash dùng cùng canonicalization với FID-005;
- duplicate trong cùng fold có được ghi nhận hay không;
- cùng pixel nhưng khác byte có được xem là duplicate hay không;
- duplicate khác fold có làm split FAIL hay chỉ báo cáo.
Với R08, QĐ35 chấp nhận rủi ro gần trùng, không có nghĩa là đã kiểm tra. Nhưng exact duplicate khác vai vẫn phải là một kiểm tra thực sự. Nếu exact duplicate bị bỏ qua do tên file khác hoặc do chỉ so hash tệp, split có thể leakage ngay cả khi 0 duplicate SHA trong kho hiện tại.
P0.7 — Kiểm tra “không khung nào mang box của 2 fold” chưa đủ để chứng minh không cắt nhóm
Một frame có thể mang box của nhiều nhóm. Ngược lại, một nhóm có thể xuất hiện qua nhiều frame và nhiều pass.

Cần có kiểm tra độc lập theo ba chiều:
1. Mỗi source_group_id chỉ thuộc một fold.
2. Mỗi independence_cluster_id chỉ thuộc một fold.
3. Mỗi frame_id chỉ thuộc một fold assignment; nếu có nhiều group trên frame, tất cả group phải cùng fold.
Ngoài ra, phải kiểm tra mọi frame trong inventory, kể cả frame sạch và unknown, không được biến thành “không có fold” rồi bị bỏ qua khỏi kiểm.

2. P0 — các lỗi cấu trúc trong đặc tả đầu ra và cách tái lập
P0.8 — Một dòng CSV mỗi frame chưa đủ biểu diễn 5 lượt train/chọn/chấm
Đây là điểm tôi muốn nhấn mạnh thêm vì nó có thể làm code đúng thuật toán chia cụm nhưng vẫn chạy sai giao thức đánh giá.

FID-001 xuất hydro_split_v1.csv, mỗi frame một dòng, với các trường:

tep · video · khung · nhom · cum · fold · clean_status · clean_basis · assignment_reason

Nhưng mỗi fold lần lượt có vai trò khác nhau. Ví dụ một frame thuộc F0:
- Ở lượt chấm F0, nó là SCORE.
- Ở lượt chấm F1, nó có thể là TRAIN.
- Ở lượt chấm F4, nó có thể là SELECT.
- Trong một số lượt, nó có thể bị DROP do buffer.
Vì vậy, fold là assignment cố định, còn role và drop là kết quả phụ thuộc outer fold đang chạy. Một CSV một dòng/frame không thể lưu một giá trị role duy nhất mà biểu diễn đúng cả 5 lượt.

Yêu cầu: tách rõ hai lớp dữ liệu:
- Split assignment bất biến: frame_id → fold, group_id → fold, cluster_id → fold, cùng các trạng thái nguồn.
- Fold execution view: được sinh xác định từ split lock + outer_fold + chính sách buffer; mỗi frame có role, drop_reason, reference_frame_id và các thông tin liên quan trong đúng lượt đó.
Không được để mỗi lệnh train tự diễn giải assignment_reason theo cách riêng. Cần có một hàm duy nhất sinh fold view, và train, calibration, score cùng dùng kết quả đó.

Canary phải kiểm tra đủ 5 outer fold, không chỉ một lượt. Với mỗi frame, xác nhận role ở cả 5 lượt đúng quy tắc và không có frame nào vừa SCORE vừa TRAIN/SELECT trong cùng một lượt.
P0.9 — Số liệu buffer 3.102 ảnh cần có bảng phân rã để tránh hiểu nhầm mẫu số
FID-001 báo:
- Toàn bộ khung vai chấm: mất 3.102 ảnh, 2.190 box, 41 cặp.
- Chỉ khung có box: mất 1.742 ảnh, 1.338 box, 18 cặp.
- Lớp mất nhiều nhất 13% ở seed chính, 21,7% ở seed xấu nhất.
Các số này có giá trị, nhưng chưa đủ để biết chúng được tính như thế nào. Cần ghi rõ:
1. 3.102 ảnh là tổng qua cả 5 lượt outer scoring hay số ảnh duy nhất?
2. Một frame bị drop ở nhiều lượt có được đếm nhiều lần không?
3. 2.190 box là số annotation trong các frame bị drop, hay số box duy nhất theo gt_id?
4. 41 cặp là group-class pair bị ảnh hưởng, hay số cặp bị mất hoàn toàn khỏi scoring?
5. “Lớp mất nhiều nhất 13%” có mẫu số là số group-class pair ban đầu, số pair được scoring, hay số pair có ít nhất một frame còn lại?
6. 21,7% ở seed xấu nhất là seed nào và có cùng thuật toán/điều kiện khả thi với seed chính không?
Tôi đề nghị README có bảng phân rã theo outer fold và theo lớp, tối thiểu gồm:
- số frame SCORE ban đầu;
- số frame bị buffer drop;
- số frame SCORE còn lại;
- số box bị drop;
- số group-class pair bị ảnh hưởng;
- số group-class pair không còn frame nào để chấm.
Đặc biệt, phải phân biệt pair bị ảnh hưởng với pair bị mất hoàn toàn. Nếu một pair vẫn còn một frame được chấm thì nó không tương đương với pair bị loại khỏi scoring.

Không nên kết luận 3.102 ảnh là “chi phí tổng” nếu chưa xác định rõ cách đếm qua các lượt. Đây là điểm cần đối chiếu trực tiếp với results/ket_qua_exp012.json, không thể xác minh chỉ từ FID text.
P0.10 — “Tái lập đúng phep_chia_ung_vien.json” chưa phải tiêu chí tái lập đầy đủ
FID-001 yêu cầu cùng seed + nhãn cho cùng SHA-256 và khớp phép chia ứng viên. Nhưng kết quả chia còn phụ thuộc vào:
- thứ tự input;
- thứ tự nhóm và lớp;
- cách chuẩn hóa khóa;
- cách xử lý tie trong greedy best-of-N;
- cách tính điểm D;
- thứ tự candidate khi điểm bằng nhau;
- bước repair;
- thư viện và phiên bản môi trường;
- thứ tự serialize CSV/JSON;
- encoding, newline, sort key và cách biểu diễn giá trị null.
Nếu bất kỳ yếu tố nào thay đổi, cùng seed có thể cho kết quả khác. Ngược lại, một SHA giống nhau chỉ chứng minh byte đầu ra giống nhau, không tự chứng minh thuật toán đúng.

Yêu cầu trước code:
- Khóa thứ tự input và canonical serialization.
- Ghi rõ cách xử lý tie ở từng bước S1 và repair.
- Ghi cấu hình N, seed, objective D, constraint, thuật toán và phiên bản.
- Ghi SHA của input manifest/label source, cấu hình, split code và output.
- Tách assignment_sha256 khỏi hash toàn bộ lock file nếu lock file còn chứa timestamp hoặc metadata thay đổi theo lần chạy.
- Tái lập phải so sánh assignment theo từng group_id, cluster_id, frame_id, không chỉ so SHA tổng.
Nếu phep_chia_ung_vien.json chỉ là kết quả EXP-012 chứ không phải một artifact đã được chuẩn hóa và khóa, thì không nên coi nó là oracle tuyệt đối. Phải xác nhận nó chứa đúng mapping nào và có cùng schema/ID với FID-001 hay không.
P0.11 — “Mỗi ảnh đúng một source_video” cần kiểm tra nguồn thực, không được lấy từ đường dẫn rồi tự xác nhận
§3.7 yêu cầu mỗi ảnh có đúng một source_video, một vai hoặc UNKNOWN; không ảnh thiếu nguồn bị bỏ khỏi kiểm.

Cần kiểm tra nguồn video dựa trên manifest/metadata có provenance, không chỉ parse tên file hoặc thư mục. Các tình huống phải xử lý:
- cùng filename xuất hiện ở hai video;
- ảnh được copy sang thư mục khác;
- frame_no reset theo pass;
- một ảnh không xác định được video;
- một ảnh có metadata video mâu thuẫn với source_group_id;
- frame bị duplicate nhưng khai báo hai nguồn khác nhau.
Nếu không xác định được nguồn, frame phải được giữ trong inventory với trạng thái lỗi/unknown và làm kiểm tra thất bại hoặc inconclusive theo chính sách đã duyệt. Không được bỏ khỏi mẫu số rồi vẫn báo PASS.
P0.12 — Tệp khóa chưa thể hiện đầy đủ phiên bản ngữ nghĩa của split
Lock JSON hiện có danh sách cụm → fold, SHA nhãn nguồn, seed, buffer, phiên bản FID và kết quả kiểm. Tôi đề nghị bổ sung hoặc tham chiếu bất biến đến:
- dataset manifest/version;
- annotation manifest/version;
- taxonomy và class mapping;
- group-key schema/version;
- cluster-building algorithm/version;
- clean-assignment policy/version;
- split algorithm/config/version;
- buffer policy/version;
- input inventory hash;
- output assignment hash;
- code commit hoặc source hash;
- dependency/environment lock;
- kết quả từng integrity check và phiên bản test.
Lý do: thay taxonomy, nhãn, cách dựng group hoặc clean policy có thể làm thay đổi ý nghĩa của split dù file ảnh không đổi. FID-005 cũng yêu cầu gold_version, taxonomy_version, annotation_policy_version và split SHA; split lock phải liên kết được với các version đó.

Không được dùng một split_sha256 duy nhất để đại diện cho toàn bộ nguồn gốc và ngữ nghĩa. Nó là định danh của artifact, không phải bằng chứng rằng mọi đầu vào đều đúng.

3. P1 — những điểm cần hoàn thiện để tránh kết quả có vẻ hợp lệ nhưng diễn giải sai
P1.1 — Bảng lớp × fold đang ghi “Tổng nhóm” nhưng thực chất là tổng group-class pairs
Các hàng cộng lại thành:
- bent: 15;
- broken: 31;
- crushed: 29;
- deposit: 39;
- long scratch: 24;
- spaced: 81;
- welded: 17.
Tổng là 236, khớp số group-class pairs, không phải 193 nhóm duy nhất. Một nhóm có thể mang nhiều lớp nên tổng các hàng không phải số nhóm độc lập.

Dòng tổng theo fold 39, 38, 38, 39, 39 cộng thành 193 có thể là số nhóm duy nhất theo fold. Nhưng bảng đang trộn hai loại đơn vị đếm trong cùng một bảng.

Đề nghị đổi nhãn:
- Các hàng lớp: Số group-class pairs.
- Dòng tổng: Số source_group_id duy nhất.
Và ghi chú rõ một nhóm có thể xuất hiện ở nhiều hàng lớp nhưng chỉ được gán một fold.

Đây không phải lỗi chia fold nếu số liệu được tính đúng; đây là lỗi hợp đồng báo cáo có thể khiến người đọc hiểu sai class support.
P1.2 — Constraint ≥3 nhóm/lớp/fold không chứng minh đủ điều kiện kết luận theo lớp
FID-001 có 3 nhóm/fold cho bent strand. Nhưng FID-000 quy định lớp dưới 30 nhóm là INCONCLUSIVE.

Do đó:
- Điều kiện ≥3 là constraint kỹ thuật để tránh fold trống.
- Nó không biến bent, welded, long scratch hay crushed thành lớp đủ dữ liệu để kết luận.
- Không được dùng việc tất cả 5 fold đều có lớp đó để tuyên bố class-level evaluation đáng tin cậy.
Tôi đồng ý giữ constraint ≥3 nếu EXP-012 chứng minh khả thi và Andy đã duyệt. Nhưng báo cáo phải tách split feasibility khỏi statistical sufficiency.
P1.3 — K1 và clean status phải giữ nguyên trạng thái nguồn
FID-001 dùng clean_basis = dataset_nominal; ghi chú rằng lỗi rất nhẹ có thể sót. Cần giữ đúng giới hạn này trong manifest và báo cáo.

Không được chuyển dataset_nominal thành “ground-truth clean” hoặc “defect-free” ở FID-005. Chỉ CONFIRMED_CLEAN theo chính sách đã khóa mới được dùng cho clean false alarm, và nếu định nghĩa clean vẫn là nominal thì phải thể hiện giới hạn đó. UNKNOWN_OR_UNOBSERVABLE không được coi là clean.
P1.4 — R08 accepted risk phải tồn tại trong kết quả kiểm, không chỉ trong prose
FID-001 nói rõ:
- 0 exact duplicate SHA đã biết trong kho;
- near-duplicate chưa kết luận;
- 52 ứng viên chưa xem;
- QĐ35 chấp nhận rủi ro R08.
Vậy lock phải ghi trạng thái ACCEPTED_RISK, phạm vi chấp nhận, ngày/quyết định và ảnh hưởng đến diễn giải. Không được đổi thành PASS, CHECKED hoặc NO_DUPLICATES.

Và khi FID-006/FID-013 được nối vào train guard, cần xác định liệu R08 vẫn là accepted risk hay có kiểm tra bổ sung. Không được để code train hiểu ACCEPTED_RISK là PASS.
P1.5 — R07 NOT_AVAILABLE không được biến thành một kiểm tra đạt
Không đo được tương quan vật lý dọc cáp và độc lập thực của 114 cụm là giới hạn thực chất. NOT_AVAILABLE phải được giữ như một trạng thái riêng trong lock/report.

Nó không làm giảm mẫu số theo câu chữ FID-001, nhưng cũng không thể được diễn giải thành bằng chứng các cụm độc lập vật lý. Kết luận chỉ nên nói đã chia theo cấu trúc nhóm/chung frame, không nói đã chứng minh độc lập vật lý.
P1.6 — Kết quả 6/6 inventory cần ghi rõ từng số và sai lệch được phép bằng 0
“Khớp 6/6” nên có bảng so sánh expected/observed/delta cho:
- tổng frame;
- frame có box;
- tổng box;
- nhóm;
- group-class pair;
- cluster.
Cần quy định tất cả delta phải bằng 0; không dùng điều kiện “xấp xỉ”. Đồng thời kiểm tra duplicate/missing ID riêng vì tổng số đúng không bảo đảm tập phần tử đúng.
P1.7 — Không được nhầm split lock với leak guard đã được nối dây
FID-001 nói tệp khóa là đầu vào của điểm chặn train, nối dây ở đợt B–D; FID này chỉ cung cấp tệp.

Do đó trạng thái FID-001 DONE không chứng minh:
- mọi entrypoint train đã đọc split lock;
- không có code train tự chia lại;
- preflight("train") đã kiểm tra fold context;
- cache/resume/CLI/Python API đều dùng cùng fold view;
- Gold hoặc derived Gold bị chặn qua toàn bộ lineage.
Phần đó thuộc tích hợp FID-006/FID-013. Phải giữ ranh giới trạng thái: split artifact có thể DONE, nhưng train enforcement chưa được chứng minh chỉ bởi FID-001.
4. Cross-check với các FID liên quan
Tài liệu	Quan hệ với FID-001	Điều kiện phải giữ
FID-000 v0.5	Định nghĩa metric và giao thức đánh giá	5 outer folds; fold chấm không tham gia chọn mô hình/hiệu chỉnh; Hydro không phải customer holdout
FID-005 v1.2	Đọc group, cluster, frame, split và tính metric	Cùng source_group_id, independence_cluster_id, frame_id; split join đầy đủ; bootstrap theo cluster
FID-006	Kiểm tra lineage và ngăn rò dữ liệu	Kiểm tra ancestry, fold context, hash thực tế và dữ liệu dẫn xuất
FID-003 v1.1	Tạo ảnh dẫn xuất sau chia	Vai trò/fold phải kế thừa từ nguồn; derived image không được tự khai báo fold hoặc source
FID-013	Điểm chặn train	Train phải tiêu thụ đúng split lock và fold view đã khóa

Có một ranh giới đặc biệt quan trọng:

FID-001 chỉ có thể chứng minh assignment đúng theo dữ liệu và thuật toán của nó. Nó không thể tự chứng minh ảnh gần trùng không rò, 114 cụm độc lập về mặt vật lý, hoặc mọi đường train đã bị khóa.

Vì vậy không được nâng kết luận của FID-001 thành LEAK_FREE, cũng không được coi R08: ACCEPTED_RISK hoặc R07: NOT_AVAILABLE là PASS.
5. Điều kiện bắt buộc trước khi bắt đầu code
Tôi đề nghị tạo một bản sửa đổi giới hạn, không thiết kế lại toàn bộ quyết định đã được Andy duyệt.
P0 — phải đóng trước code
ID	Việc phải đóng	Bằng chứng chấp nhận
P0.1	Dựng cụm bắc cầu và khóa group key	Canary A–B–C, nhiều nhóm/frame, trùng anomaly ID khác cable
P0.2	Đồng bộ ID với FID-005	Full join hai chiều, không missing/duplicate/collision
P0.3	Khóa giao thức 5 outer folds	Bảng vai đủ 5 lượt; outer-score không tham gia chọn/hiệu chỉnh
P0.4	Định nghĩa buffer chính xác	Quy tắc frame/time, phạm vi, overlap, test boundary và khác video
P0.5	Khóa K1 và xử lý tie	Có reference/provenance; trường hợp hai phía khác fold được xử lý tường minh
P0.6	Chuẩn hóa exact duplicate	Tách file hash/pixel hash; kiểm tra duplicate khác vai
P0.7	Kiểm tra group/cluster/frame	Ba chiều đều PASS, kể cả clean và unknown
P0.8	Tách assignment và fold execution view	Sinh đúng role/drop cho cả 5 outer folds
P0.9	Giải thích mẫu số buffer	Bảng phân rã theo fold/lớp, phân biệt pair bị ảnh hưởng và mất hoàn toàn
P0.10	Khóa tái lập	Canonical ordering, tie, repair, config và source hashes
P0.11	Xác minh nguồn video	Không bỏ ảnh thiếu nguồn; không tự tin nguồn từ filename
P0.12	Hoàn thiện split lock	Đủ version, input hashes, assignment hash, thuật toán và kiểm tra

P1 — phải hoàn thiện trong bản sửa đổi
- Đổi nhãn bảng lớp × fold để phân biệt 236 group-class pairs và 193 nhóm duy nhất.
- Giữ class support dưới 30 ở trạng thái không đủ kết luận theo FID-000.
- Giữ dataset_nominal đúng nghĩa, không nâng thành ground-truth clean tuyệt đối.
- Ghi R08: ACCEPTED_RISK, R07: NOT_AVAILABLE trong artifact và báo cáo.
- Ghi expected/observed/delta cho cả 6 inventory counts.
- Tách trạng thái split artifact khỏi trạng thái train enforcement.
6. Những quyết định đã đúng — không nên mở lại tùy tiện
Tôi đề nghị bảo toàn các quyết định sau, trừ khi kiểm tra dữ liệu thực chứng minh chúng sai:
1. Hydro dùng 5-fold theo cụm, không holdout.
2. Nhóm (cable, anomaly_id) gộp mặt A/B và mọi lượt.
3. Cụm liên thông theo frame chung là đơn vị assignment.
4. S1 best-of-N, N=1.000, seed 20261029; không chọn seed đẹp nhất.
5. Constraint tối thiểu 3 group-class groups mỗi lớp mỗi fold được giữ như điều kiện khả thi, không phải bằng chứng đủ mẫu thống kê.
6. K1 là chính sách gán clean đã được duyệt, nhưng phải giữ provenance và xử lý ambiguity đúng quy tắc.
7. Buffer ±0,5 giây là tham số tạm riêng, không làm thay đổi assignment cụm.
8. R08 là accepted risk theo QĐ35, không giả vờ đã kiểm tra near-duplicate.
9. R14 thuộc kiểm soát train/VLM của FID-003, không dùng để chặn split lock.
10. 32 frame UNKNOWN không được đưa vào tập âm.
7. Quyết định cuối cùng
ALN-FID-001 v1.2 — APPROVE THE SPLIT DESIGN, NOT THE CODE-READY CONTRACT
Chưa code theo v1.2 nguyên trạng
- Thiết kế: chấp nhận hướng 5-fold theo cụm.
- Artifact: chưa thể xác minh chỉ từ nội dung FID rằng 774c59f3… đúng với dữ liệu và phép chia đã mô tả.
- Code: cần đóng P0.1–P0.12 trước khi triển khai.
- Train: chưa được phép xem FID-001 DONE là bằng chứng train đã enforce split.
- Đánh giá: không tuyên bố Hydro LEAK_FREE; không suy rộng kết quả lớp hiếm.

Thứ tự triển khai tôi khuyến nghị:
1. Chốt schema ID và dựng cụm độc lập.
2. Chốt split assignment bất biến và canonical lock.
3. Chốt hàm sinh fold execution view cho 5 lượt.
4. Chốt buffer và clean assignment.
5. Chốt hash, provenance và integrity checks.
6. Viết test dựng tay + canary phá thử.
7. Chạy trên Hydro thật và đối chiếu từng phần tử với artifact EXP-012.
8. Sau đó mới triển khai src/autoline/split/hydro.py.
Một lưu ý về trạng thái DONE: FID-001 tự ghi đã đủ 4 điều kiện và có split lock SHA, nhưng trong nội dung bạn gửi chưa có CSV, JSON lock đầy đủ, README, phep_chia_ung_vien.json, kết quả test hay code. Tôi có thể đánh giá hợp đồng thiết kế, nhưng chưa thể xác nhận các điều kiện DONE đã thực sự xảy ra. Muốn xác minh DONE, cần đối chiếu chính các artifact đó, không chỉ dựa vào dòng lịch sử.

Bước tiếp theo hợp lý nhất là đối chiếu hydro_split_v1.csv, split_hydro_lock.json, phep_chia_ung_vien.json và results/ket_qua_exp012.json theo từng ID, từng fold và từng mẫu số trước khi viết module. Đây là cách tránh tình huống split có vẻ cân bằng, test vẫn xanh, nhưng đơn vị chấm thực tế đã bị chia sai.