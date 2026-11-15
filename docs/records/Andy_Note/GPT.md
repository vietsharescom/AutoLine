Rà chéo ALN-CONS-074 v0.1 — kết luận sơ bộ
Chưa nên khóa V3 làm bộ chia tập chính thức
 Có thể giữ V3 làm bản kiểm kê nền


Tôi đã đọc toàn bộ phiếu và rà các con số, lịch sử sử dụng, vai trò dữ liệu và tám câu hỏi. Kết luận quan trọng nhất:

V3 chia theo video là đúng hướng, nhưng chưa đủ để chứng minh độc lập. Còn ba vấn đề phải giải quyết trước khi khóa Gold:
1. Chưa kiểm tra các video khác mã có quay lại cùng đoạn cáp vật lý hay không.
2. _14 đã được xem và phân nhóm bóng, nên không còn là Gold/test cuối hoàn toàn mù.
3. Chưa có video nào trong bảng hiện tại chứng minh được là một tập CALIBRATION độc lập, chưa từng tham gia train hoặc chọn luật.
Ngoài ra, tôi thấy một số điểm số liệu trong chính phiếu cần đối chiếu lại với manifest trước khi viết gold_lock. Đây là lỗi kiểm kê có thể sửa được, không có nghĩa toàn bộ V3 sai.

Một giới hạn về phạm vi: tôi đang rà phiếu ALN-CONS-074 và số liệu được ghi trong phiếu, chưa chạy lại kiem_ke_v3.py, chưa quét kho data/raw hoặc thư mục runs/. Vì vậy, các kết quả kiểm sha256/dHash trong phiếu được xem là kết quả do V3 báo cáo, chưa phải kết quả tôi tái lập độc lập.

Các điểm cần sửa ngay trong V3
Phát hiện	Nhận xét	Mức
17 video nhưng chưa có nhóm vật lý của đoạn cáp	Chia theo video có thể vẫn rò cùng defect/cùng đoạn cáp	P0
_14: 225 ảnh Shadow, 2 ảnh đổi màu	Không thể gọi là holdout mù sạch	P0
CALIBRATION đề xuất lấy từ 2–3 video phát triển	Các video đó đã có lịch sử dùng cho train/đánh giá/chọn luật; không phải calibration độc lập	P0
_09: 194 ảnh gốc, bảng nghiệm thu 193 ảnh nhưng mô tả bỏ frame 72 ±30	Cần giải thích vì sao chỉ giảm một ảnh	P0
DEV ghi 1.762 ảnh (+ E3 20)	Cộng số ảnh từ 11 video inspection_* còn lại và 4 old_video trong bảng được 1.782, chênh 20 ảnh	P0
_14: 225 Shadow + 2 đổi màu	Cần làm rõ hai nhóm có chồng lấp hay tổng đếm sai, vì 225 + 2 lớn hơn 226	P1
old_old_defect_folder có 39 ảnh, nguồn chưa rõ	Không có video lineage, không nên đưa vào train/validation như dữ liệu độc lập đã xác minh	P1

Hai phép cộng cần được xử lý trước khi tiếp tục:
- 11 video inspection_* phát triển: 1.582 ảnh.
- 4 old_video: 200 ảnh.
- Tổng theo bảng: 1.782 ảnh, không phải 1.762.
Còn _09, nếu quy tắc thật sự là loại toàn bộ ảnh trong phạm vi ±30 frame quanh frame 72, phải ghi rõ cách ánh xạ số frame sang tên ảnh. Nếu chỉ loại một ảnh, phải sửa mô tả thành “loại frame 72”, không ghi ±30.

Các sai lệch này phải được giải quyết bằng script/manifest, không nên sửa bằng cách thay số trực tiếp trong README.

Q1. Chia theo video hiện tại có rò nào chưa thấy?
P0 — Kiểm tra cùng đoạn cáp
Có khả năng rò chưa được phát hiện. Chia theo video ngăn frame liền kề của cùng lượt quay nằm ở hai tập khác nhau, nhưng không chứng minh hai lượt quay khác nhau không ghi lại cùng một đoạn cáp.

Tôi chia rủi ro thành bốn loại:
Loại rò	Kiểm hiện tại	Đánh giá
Trùng file nguyên bản	SHA-256	Đã kiểm theo V3
Ảnh gần trùng nguyên bản	dHash	Đã kiểm theo V3, nhưng dHash không đủ cho mọi biến đổi
Cùng frame/cụm frame trong một video	Tên file và khoảng cách frame	Đã xử lý một phần
Cùng vị trí vật lý trên cáp qua nhiều lượt quay	Chưa có metadata / đối sánh vị trí	Chưa kiểm, rủi ro lớn

Phải bổ sung nhóm độc lập vật lý
Tôi đề nghị thêm trường:
- physical_segment_id: mã đoạn cáp vật lý, nếu xác định được.
- inspection_route_id: tuyến hoặc lượt khảo sát.
- inspection_video_id: mã video hiện tại.
- segment_match_status: MATCHED, POSSIBLE_MATCH, NO_MATCH_EVIDENCE, UNKNOWN.
- match_evidence: mô tả bằng chứng và mức tin cậy.
Khi hai video có khả năng quay cùng một đoạn cáp, phải đưa chúng vào cùng một nhóm khi chia DEV / nghiệm thu / test. Nếu không xác định được, đánh dấu UNKNOWN; không mặc nhiên xem chúng độc lập.
Một lưu ý về các tập đã sử dụng
- E3, Q4 và các ảnh pilot nằm trên video phát triển: chúng không phải holdout độc lập theo video.
- _09 có frame đã xuất hiện trong RPT-030 và EXP-065.
- _14 có lịch sử xem và phân nhóm.
- Các video old_video cũng cần kiểm tra quan hệ vật lý với nhau, không chỉ kiểm tra ảnh trùng.
Kết luận Q1: giữ chia theo video, nhưng nâng đơn vị chia thành physical_segment_group khi có bằng chứng cùng đoạn cáp. Chưa được tuyên bố không rò chỉ dựa trên 0 cặp dHash giữa các video.

Q2. _14 đã được xem và xếp bóng: còn dùng làm Gold/test cuối được không?
P0 — Không dùng làm Gold mù sạch
Tôi không đồng ý với cách gọi _14 là Gold/test cuối độc lập sạch.

Việc Andy đã xem và xếp 225/226 ảnh vào nhóm Shadow có thể tạo thiên lệch chú ý: khi vẽ Gold sau này, người vẽ đã biết những vùng hoặc những ảnh nào đáng nghi. Dù chưa vẽ box, đây vẫn là một dạng tiếp xúc với nội dung dữ liệu.

Nhưng cũng không cần bỏ _14 hoàn toàn.
Phân vai hợp lý
Cách dùng _14	Khuyến nghị
Audit quy trình V4 và G1–G3	Được
Đánh giá khả năng xử lý bóng / đổi màu	Được, nhưng ghi rõ đã được xem và phân nhóm
So sánh mô hình trong phát triển	Được, có ghi sổ và không tuyên bố độc lập
Gold nghiệm thu có giới hạn	Có thể, nếu công khai lịch sử tiếp xúc
Gold/test cuối độc lập sạch	Không
Tuyên bố tổng quát cho khách hàng mới	Không

Có cách nào giảm thiên lệch khi vẽ lại?
Có thể giảm, nhưng không thể xóa lịch sử đã xem:
1. Khóa danh sách ảnh và lịch sử Shadow/Discoloration hiện có.
2. Người vẽ làm lại từ ảnh gốc theo V4, không xem output hệ thống.
3. Ghi rõ prior_exposure = CATEGORY_ONLY.
4. Nếu có người thứ hai, người đó vẽ độc lập và không được biết nhóm Shadow Andy đã gán.
5. Báo cáo riêng kết quả trên vùng Shadow, vùng không Shadow và vùng đổi màu.
Tuy vậy, ngay cả khi làm đủ các bước trên, _14 vẫn không trở thành một holdout chưa từng tiếp xúc.

Đề nghị: dùng _14 làm COMPROMISED_GOLD / AUDIT_BENCHMARK, không dùng để tuyên bố Good enough cuối. Video mới chưa ai xem vẫn là nguồn tốt nhất cho Gold v2 sạch.

Q3. Chia DEV / CALIBRATION / tập đo công / Gold thế nào với 17 video?
P0 — Không tạo CALIBRATION giả độc lập
Tôi không khuyên cố ép các video hiện tại vào đủ bốn vai trò. Chúng có lịch sử sử dụng khác nhau và một số đã tham gia train/chọn luật.
Phân vai tạm thời
Video / nhóm	Vai trò đề xuất	Ghi chú
11 video inspection_* phát triển, trừ _09, _14	DEV	Giữ lịch sử train, pilot, E2, E3, Q4, L01, RPT-030, EXP-065, Andy1011
4 old_video	DEV / domain-reference	Chỉ dùng theo lịch sử; không xem là tập độc lập mới
_09	Effort pilot có điều kiện	Không phải effort holdout sạch nếu cấu hình/rule đã được chọn dựa trên kết quả từ nó
_14	Compromised audit benchmark	Không phải Gold sạch
old_old_defect_folder	Reference / exploratory	Chưa rõ nguồn và video; không đưa vào split độc lập
Video mới chưa dùng	CALIBRATION hoặc Gold	Phải chọn một vai trò trước khi xem kết quả

CALIBRATION: cần phân biệt hai loại
Calibration phát triển: dùng để thử ngưỡng, prompt, cable profile, có thể lấy từ dữ liệu đã có lịch sử. Nhưng sau khi dùng, phải ghi nhận đã tham gia phát triển. Không còn là holdout độc lập.

Calibration độc lập: phải là video/physical segment chưa dùng train hoặc chọn luật trước đó. Trong bảng hiện tại, tôi chưa thấy video nào đủ điều kiện để gọi là calibration độc lập.

Đặc biệt, không nên lấy 2–3 video đã tham gia train RF rồi gắn nhãn CALIBRATION để tạo cảm giác có tập riêng.
Tập đo công
_09 có thể dùng làm pilot đo công, nhưng phải ghi rõ:
- đã có ít nhất một ảnh xuất hiện trong RPT-030 và EXP-065;
- phải xác định ảnh nào và phạm vi frame bị loại;
- nếu annotator đã thấy proposal hoặc kết quả trước đây, cần ghi nhận prior exposure;
- kết quả đo công chỉ có giá trị trên quy trình và tập ảnh đã thử.
Tập đo công không nhất thiết phải là Gold, nhưng phải có một bộ nhãn tham chiếu đủ tin cậy để đo chất lượng cùng lúc. Nếu chỉ đo thời gian mà không biết defect bị bỏ sót, có thể hệ thống trông nhanh hơn vì annotator bỏ qua việc khó.
Gold
- _14: chỉ COMPROMISED_GOLD / AUDIT.
- Video mới chưa xem: ưu tiên GOLD_V2.
- Nếu video mới ít, không cần chia ra quá nhiều nhánh. Có thể ưu tiên Gold sạch trước, rồi dùng một batch mới khác cho calibration hoặc effort sau.
Kết luận Q3: hiện tại chỉ nên coi DEV là nhóm đã có lịch sử phát triển. Không có bằng chứng đủ để tạo một CALIBRATION độc lập từ các video trong bảng. Cần data mới để mở các vai trò độc lập.

Q4. E3 có nên giữ vai trò “so sánh có ghi sổ” không?
P1 — Giữ, nhưng đổi tên và giới hạn quyền
E3 gồm 20 ảnh rải trên 14 video phát triển, cùng các video đã tham gia train hoặc phát triển. Vì vậy:
- Không phải Gold độc lập theo video.
- Không phải test cuối.
- Không nên dùng kết quả E3 để tuyên bố tổng quát.
- Nếu đã nhiều lần đọc và so model, nó có thể trở thành tập validation phát triển và bị overfit qua quyết định của con người.
Tôi đề nghị giữ E3 nhưng đổi vai trò thành:

DEV_REGRESSION_BENCHMARK

Cho phép:
- kiểm tra tái lập kết quả;
- kiểm tra lỗi hồi quy;
- so sánh kỹ thuật nội bộ khi mọi lần chạy đều được ghi log.
Không cho phép:
- dùng E3 làm bằng chứng độc lập cho Good enough;
- dùng kết quả E3 lặp đi lặp lại để chọn model cuối rồi vẫn báo cáo E3 như test;
- đưa ảnh E3 vào train hoặc prompt/RAG nếu mục tiêu là giữ khả năng so sánh lịch sử.
Nếu E3 đã được dùng để chọn mô hình, việc chọn đó phải được ghi trong lịch sử phát triển. Không cần xóa E3, chỉ cần không thổi phồng vai trò của nó.

Q5. Kiểm “cùng đoạn cáp” khi không có metadata vị trí: phương pháp nào rẻ và đáng tin?
P0 — Làm local, theo hai tầng
Tôi không khuyến nghị chỉ dùng DINOv2 hoặc dHash để kết luận hai ảnh có cùng vị trí vật lý trên cáp.
- dHash tốt cho ảnh gần giống toàn cục, nhưng có thể bỏ sót cùng đoạn cáp khi góc quay, ánh sáng, độ phóng đại thay đổi.
- DINOv2 tốt cho truy hồi hình thái/đặc trưng ngữ nghĩa, nhưng hai đoạn cáp khác nhau cùng loại có thể có embedding gần nhau.
- Cần so sánh các dấu hiệu cục bộ của strand, vết trầy, khe, cấu trúc bề mặt và hình học.
Quy trình đề xuất
Tầng 1 — Lọc cặp nghi vấn
- Dùng metadata tên video, thời gian, camera nếu có.
- Dùng DINOv2 embedding hoặc descriptor ảnh để lấy các cặp ứng viên.
- Dùng dHash/pHash để phát hiện gần trùng nhanh.
  
  Tầng 2 — Xác minh cùng đoạn
- Cắt vùng cáp, chuẩn hóa hướng/scale.
- Dùng local feature matching (ví dụ SIFT/RootSIFT) và geometric verification.
- Kiểm tra sự nhất quán của vị trí strand, khe, vết bề mặt và các landmark.
- Với vùng cong, thử căn chỉnh theo dải cáp thay vì chỉ homography toàn ảnh.
  
  Tầng 3 — Người xác nhận cặp khó
- MATCHED
- POSSIBLE_MATCH
- NO_MATCH_EVIDENCE
- UNKNOWN

Điều kiện để coi là cùng đoạn cáp
Không chỉ dựa vào một điểm số embedding. Cần có:
1. Nhiều landmark cục bộ khớp nhau.
2. Hình học khớp nhất quán sau biến đổi.
3. Hướng, thứ tự strand và cấu trúc bề mặt tương thích.
4. Không có mâu thuẫn rõ ràng về hình thái hoặc vị trí.
Cần tạo một bộ kiểm nhỏ gồm cặp đã biết cùng đoạn và cặp chắc chắn khác đoạn để đánh giá false match/false non-match. Nếu không có cặp đã xác nhận, chỉ được dùng công cụ để xếp hạng nghi vấn, không được tự động gộp.

Tài nguyên: có thể làm hoàn toàn local, không cần API hoặc GPU thuê. Bước đầu có thể chạy CPU; RTX 2060 chỉ cần khi thử embedding hoặc mô hình matching nặng hơn.

Q6. Gold tối thiểu cho từng lớp hiếm: có nên gộp lớp cha?
P1 — INCONCLUSIVE theo lớp, không ép gộp
Tôi chọn INCONCLUSIVE theo lớp khi không đủ mẫu. Không được gộp các lớp con chỉ để tạo ra một kết quả PASS đẹp hơn.

Ví dụ:
- WELDED_STRAND: không đủ positive → INCONCLUSIVE.
- BENT_STRAND: không đủ positive → INCONCLUSIVE.
- SPACED_STRAND: không đủ positive → INCONCLUSIVE.
Khi nào được dùng lớp cha?
Chỉ khi taxonomy đã định nghĩa lớp cha trước khi chạy đánh giá và có ý nghĩa nghiệp vụ thực sự.

Ví dụ có thể đánh giá một nhóm cha như STRAND_STRUCTURE_DEFECT, nhưng phải:
- định nghĩa trước những lớp con thuộc nhóm;
- báo cáo kết quả nhóm cha riêng;
- vẫn báo cáo số lượng và kết quả từng lớp con;
- không tuyên bố các lớp con đã PASS.
Cỡ mẫu nên hiểu như thế nào?
Tôi không muốn đặt một con số cứng làm điều kiện PASS cho mọi lớp, vì độ khó và tần suất lớp rất khác nhau.

Có thể dùng mức lập kế hoạch:
Số positive độc lập	Cách diễn giải
Dưới 10	Chỉ mô tả mẫu, không đánh giá recall đáng tin cậy
10–19	Pilot rất nhỏ, khoảng tin cậy rộng
20–29	Có thể xem tín hiệu ban đầu nếu phân bố trên nhiều video
30–50	Mức tham khảo tốt hơn cho đánh giá ban đầu
Trên 50	Vẫn phải xem số video, cable/domain và độ khó

Đây là hướng lập kế hoạch, không phải ngưỡng thống kê đã được chứng minh cho AutoLine.

Điều quan trọng hơn số box là:
- số video độc lập;
- số physical segment độc lập;
- số defect thật;
- số defect mỗi lớp;
- phân bố kích thước và độ khó;
- khoảng tin cậy theo video.
Không bootstrap từng box như thể mọi box độc lập. Nên bootstrap theo video hoặc nhóm đoạn cáp vật lý.

Good enough có thể PASS cho một số lớp đã đủ bằng chứng, đồng thời giữ lớp hiếm ở INCONCLUSIVE. Không cần để một lớp hiếm chặn toàn bộ vận hành nếu phạm vi PASS được ghi rõ; nhưng cũng không được tuyên bố toàn bộ taxonomy đã đạt.

Q7. Khóa ảnh dẫn xuất thế nào để không rò qua crop/resize/normalize?
P0 — SHA-256 ảnh gốc chưa đủ
Tôi đồng ý cần gold_lock, nhưng thiết kế chỉ dựa vào SHA-256 file là chưa đủ.

Ví dụ cùng một ảnh Gold có thể xuất hiện dưới dạng:
- crop;
- resize;
- ảnh đổi màu hoặc normalize;
- ảnh overlay box;
- ảnh đã tô nền;
- tile do RF-DETR tạo;
- ảnh đầu vào GPT;
- cache tensor hoặc embedding.
Các file đó có hash khác ảnh gốc, nhưng vẫn mang thông tin từ Gold.
Thiết kế tôi đề nghị
Mỗi ảnh gốc có một asset_id ổn định. Mỗi ảnh dẫn xuất phải có lineage:
Trường	Ý nghĩa
asset_id	ID ảnh gốc
parent_asset_id	Ảnh nguồn trực tiếp
source_video_id	Video nguồn
physical_segment_group	Nhóm đoạn cáp vật lý
split_role	DEV / CALIBRATION / EFFORT / GOLD
sha256_file	Hash file
pixel_hash	Hash nội dung pixel sau decode/chuẩn hóa
transform_type	crop / resize / normalize / overlay / tile
transform_params	Tham số biến đổi
created_by	Script/model/phiên bản tạo
created_at	Thời điểm tạo

Quy tắc kế thừa
Nếu ảnh gốc thuộc GOLD:
- mọi crop con thuộc GOLD;
- mọi resize thuộc GOLD;
- mọi tile thuộc GOLD;
- mọi ảnh overlay thuộc GOLD;
- mọi embedding/cache sinh từ ảnh đó cũng phải mang lineage GOLD;
- không được dùng những sản phẩm này để train, tune threshold, chọn prompt hoặc làm RAG examples cho hệ thống đang được chấm.
Đây là quy tắc quan trọng nhất: split role phải kế thừa theo nguồn gốc, không theo tên file hoặc thư mục hiện tại.
gold_lock nên khóa những gì?
1. Danh sách video và physical segment group.
2. Danh sách asset ID ảnh gốc.
3. SHA-256 của ảnh gốc.
4. Toàn bộ lineage ảnh dẫn xuất.
5. Phiên bản V4, taxonomy và annotation.
6. Người đã tiếp xúc với ảnh và mức độ tiếp xúc.
7. Các thư mục, cache, model input, RAG index và experiment artifact được kiểm tra.
8. Thời điểm đóng khóa và người phê duyệt.
Tôi đề nghị có script kiểm tra trước mỗi lần train hoặc tuning:
assert no_gold_assets_in_train
assert no_gold_descendants_in_train
assert no_gold_assets_in_calibration
assert no_effort_assets_in_model_selection
assert no_gold_assets_in_rag_index
assert no_unresolved_lineage_for_evaluation_assets


Nếu không xác định được lineage của một crop, không được mặc nhiên xem nó là sạch.

Không nên chỉ quét data/raw. Phải quét cả runs/, thư mục làm việc, cache, dữ liệu trung gian, input GPT và các kho RAG/embedding.

Q8. Những kiểm tra bắt buộc bằng máy nào còn thiếu trước khi vẽ Gold?
P0 — Bổ sung vào V3
Danh sách §1.5 có ba việc đúng: quét ảnh dẫn xuất, kiểm cùng đoạn cáp, đo bề rộng sợi _09/_14 và khóa split. Tôi đề nghị mở rộng thành tám nhóm kiểm.
ID	Kiểm tra bắt buộc	Điều kiện hoàn thành
M01	Đối chiếu số ảnh, số video, số frame	Số liệu README = manifest = script
M02	Kiểm tra video ID và frame ID	Không ảnh không rõ nguồn lọt vào Gold
M03	Exact duplicate + near duplicate	Có báo cáo trùng chéo split
M04	Cùng physical segment giữa video	Có bảng cặp MATCHED/POSSIBLE/UNKNOWN
M05	Quét ảnh dẫn xuất	Có lineage cho crop, tile, resize, overlay
M06	Audit lịch sử sử dụng	Ghi rõ train, calibration, test, prompt, RAG, người đã xem
M07	Đo cable profile	_09, _14 có đo strand width và thuộc tính cần thiết
M08	Kiểm tra khóa và quyền truy cập	Gold không lọt vào train/tune/prompt/RAG

Bổ sung hai kiểm tra tôi xem là rất quan trọng
M09 — Kiểm tra dữ liệu nhãn và artifact

Không chỉ quét ảnh, phải tìm cả:
- JSON annotation;
- CSV box;
- mask PNG;
- file proposal;
- output GPT;
- cache đặc tính;
- log experiment;
- danh sách top-K;
- file crop đã được chọn thủ công.
Một ảnh Gold có thể không xuất hiện trong train, nhưng box hoặc mask của nó vẫn có thể bị đưa vào tập huấn luyện qua một file annotation khác.

M10 — Kiểm tra mọi đường đưa dữ liệu vào hệ thống

Phải xác nhận Gold không lọt vào:
- RF-DETR train loader;
- bộ chọn ngưỡng;
- feature profile fitting;
- prompt development;
- GPT few-shot examples;
- RAG index;
- model checkpoint selection;
- quyết định retrain.
Đặc biệt, Gold chỉ được chạy khi hệ thống đã freeze theo protocol đánh giá. Không sử dụng kết quả Gold để quay lại chọn model hoặc chỉnh threshold rồi vẫn báo cáo đó là đánh giá cuối.
Điều kiện cho phép bắt đầu vẽ Gold
Tôi đề nghị một cổng:
GOLD_PREPARATION_GATE
- Manifest và số lượng đã khớp.
- Video và physical segment group đã được phân vai.
- Lịch sử tiếp xúc đã được khai báo.
- Không còn asset lineage chưa xác định.
- Gold và descendants đã được khóa.
- V4 và quy trình G1–G3 đã được chốt.
- Người vẽ biết rõ đây là Gold độc lập hay Gold có giới hạn.

BLOCKED
Nếu một điều kiện P0 chưa đạt, chưa bắt đầu vẽ Gold dùng cho đánh giá cuối.


Kết luận và thứ tự việc tiếp theo
1. Phán quyết với ALN-CONS-074
Thành phần	Phán quyết
Chia theo video	Giữ
SHA-256 + dHash	Giữ, bổ sung
_14 làm Gold sạch	Không duyệt
_14 làm audit benchmark	Duyệt có giới hạn
_09 làm effort pilot	Có điều kiện
CALIBRATION từ 2–3 video đã phát triển	Không gọi là độc lập
E3	Giữ làm regression benchmark
old_old_defect_folder	Chỉ reference/exploratory
Gold v2 từ video mới	Ưu tiên

2. Thứ tự thực hiện
Tôi đề nghị không vẽ Gold ngay. Làm theo thứ tự:
P0 — Trước khi vẽ Gold
1. Sửa số liệu V3: đối chiếu 1.762/1.782; kiểm tra _09 frame 72 ±30; làm rõ 225 Shadow + 2 đổi màu.
2. Chạy M01–M03: xác minh manifest, frame ID, exact/near duplicate.
3. Chạy M04: tìm các cặp video có khả năng cùng đoạn cáp vật lý.
4. Chạy M05–M06: quét lineage và lịch sử train/tune/prompt/RAG.
5. Chạy M07: đo bề rộng sợi và profile _09 / _14.
6. Chạy M08–M10: khóa Gold và kiểm mọi đường sử dụng dữ liệu.
7. Chốt V4, G1–G3 và quyết định video nào được phép làm Gold.

P1 — Sau khi kiểm xong
8. Tạo V3.1 manifest và báo cáo split theo video/physical segment.
9. Chọn video mới chưa tiếp xúc làm Gold v2 nếu có.
10. Chỉ sau đó mới vẽ Gold và chạy frozen-system evaluation.

3. Một thay đổi kiến trúc dữ liệu cần đưa vào V3.1
V3 hiện đang nghĩ theo đơn vị video. Kiến trúc mới nên quản lý theo đơn vị nguồn gốc:
Customer
  └── Cable / Domain
       └── Physical Segment Group
            └── Inspection Video
                 └── Original Frame
                      └── Derived Crop / Tile / Overlay
                           └── Annotation / Feature / Proposal


Mỗi cấp phải có ID và lineage. Khi chia tập, physical segment group là đơn vị chia cao nhất nếu đã xác định được, video là đơn vị tối thiểu khi chưa có thông tin vật lý tốt hơn.

Bốn vai trò DEV / CALIBRATION / EFFORT / GOLD gắn vào nhóm dữ liệu đã được xác định, không gắn tùy tiện vào từng file crop.
4. Quyết định tôi đề nghị ghi vào sổ
ALN-CONS-074: chấp thuận hướng V3, nhưng chưa chấp thuận khóa split V3 hiện tại để tạo Gold cuối.

Các điều kiện P0:
1. Giải quyết chênh lệch số liệu.
2. Kiểm tra cùng physical segment.
3. Phân loại lại _14 thành dữ liệu đã tiếp xúc.
4. Không tạo CALIBRATION độc lập từ video đã tham gia phát triển.
5. Hoàn tất lineage và gold_lock.
6. Chỉ vẽ Gold cuối sau khi qua GOLD_PREPARATION_GATE.
Điểm mấu chốt: không cần chia 2.241 ảnh thành thật nhiều tập nhỏ cho đủ tên gọi. Cần giữ nguyên lịch sử, chia theo nguồn gốc vật lý và chỉ gọi một tập là độc lập khi có bằng chứng nó thực sự độc lập.

Nguồn rà soát: ALN-CONS-074 v0.1, đặc biệt §1.2–1.5 và Q1–Q8.