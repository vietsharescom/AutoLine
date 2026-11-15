
Worked for 29s
Tôi đã đọc lại toàn bộ KIEN_TRUC_MOI_20261114.html (159 dòng), đối chiếu với các chỉnh sửa #1646.1–#1646.4. Bản cũ có đúng khung Cold Start → Stage 1 → Stage 2, nhưng cần sửa luồng dữ liệu và các cổng quyết định, không chỉ đổi nhãn ô. 
KIEN_TRUC_MOI_20261114.html

Tôi chốt bản vẽ dưới đây theo phán quyết duyệt kiến trúc có điều kiện, chưa duyệt chạy. Các thay đổi trọng yếu đã được đưa vào:

Gold được chia theo video từ đầu, vẽ độc lập; sau khi đóng băng hệ thống phải có luồng chạy hệ thống trên Gold → Evaluation.

RF-DETR và pixel vẫn tạo candidate khi OOD; Profile chỉ điều chỉnh độ tin cậy, ngưỡng và cờ, không chặn nguồn tạo candidate.

GPT A/B là hai cấu hình thử nghiệm, không phải hai phiếu. Cấu hình vận hành mặc định là A – ảnh sạch; chỉ chuyển sang B nếu thử nghiệm chứng minh tốt hơn.

PREFILL xét theo từng lớp: chỉ lớp đã qua cổng L1 → L2 → L3 theo QĐ 119 mới được điền sẵn; lớp chưa đạt chỉ hiển thị tên GPT như gợi ý và phải REVIEW.

Tập đo công tách khỏi Gold; ưu tiên video chưa ai xem hoặc người đo khác, theo yêu cầu Kinectrics tại QĐ 119.

INCONCLUSIVE tạo Gold v2 từ video mới; không sửa Gold v1.

Giữ mã ô James [J1-n], [J2-n]; Stage 2 vẫn là nhánh cần README và phê duyệt riêng.

Lưu đồ kiến trúc AutoLine — bản chỉnh sửa cuối
STAGE 2 · Slide 2 James, hàng dưới · PHÊ DUYỆT RIÊNG
STAGE 1 · Slide 2 James, hàng trên
ĐÁNH GIÁ GIÁ TRỊ VẬN HÀNH ★ · TẬP RIÊNG
[J1-5] GOOD-ENOUGH EVALUATION ★
COLD START · Slide 1 James
0 · TIẾP NHẬN VÀ CHIA DATA ★
[J1-3] TẠO CANDIDATE · mọi nguồn đều chạy ★
Kiểm nhãn trước train ★đặc tính gắn cờ nhãn lệch →người xem lạikhông tự xoá nhãn
[J2-6] Train RF-DETR 1 lớpchỉ nhãn L1 đã xác nhậnALN-322 · cần README + QĐduyệt chạy
[J2-7] Model tạo draft
GPT VLM Gatewayxử lý conflict / uncertain / lớpmớichỉ giảm gọi khi có bằngchứng vận hành
[J2-8] Human verify
[J2-9] Có cần retrain?
[J2-10] Retrain có kiểm soátchỉ giữ model nếu tốt hơn trênvalidation độc lậpGold cuối được bảo vệ, khôngtuning lặp
[J2-1] Nhận batch mới
[J2-2] RF + pixel + GPTDiscoverytạo candidate · GPT gọi tên /kiểm vùng
◆ Đo đặc tính + Profile +Decision PolicyPREFILL chỉ cho lớp đã qua L1→ L2 → L3
[J2-3] SAM 3 · tuỳ chọnchỉ dùng mask sau khi ngườisửa
[J2-4] L1 xác nhận / sửa / vẽthêmlớp chưa qua cổng vẫn REVIEW
[J2-5] Đủ nhãn L1 theo lớpvà chất lượng / công người đạtyêu cầu?
Chạy quy trình đã chọntrên tập đo công độc lập
Đo giây / ảnh và thao tácngườixác nhận · sửa · xoá · vẽ · phânlớp lạingười đo không nhớ ảnh từvòng phát triển
Đóng băng hệ thống có phiênbảnmodel · prompt · profile ·feature codengưỡng · policy · cấu hình
Chạy hệ thống ĐÃ ĐÓNGBĂNGtrên ảnh Gold v1không chỉnh sửa trong lúcchấm
Evaluation trên Gold ★candidate recall · box /localizationlớp theo từng lớp · n · CIlớp hiếm thiếu mẫu =INCONCLUSIVE
Good enough?
RF-DETR 1 lớptạo proposal · giữ toàn bộ box
◆ Pixel candidatetìm vùng lệch nền / cấu trúcsợi
GPT Discoverynguồn candidate bổ sungcó ngân sách theo ảnh
[J1-1] DEFINE CLASSClass Card + Prompt có phiênbảnkhai báo lớp / thuộc tính /trường hợp chưa rõ
◆ Hồ sơ cáp / miềnđo nền: bề rộng, hướng sợi,màu, nhám...MATCH / NEAR / OOD /COLD_START
Candidate Store ★candidate_id · box · source ·lineagekhông xoá proposal chỉ vì điểmthấp
◆ Đo đặc tính từng candidateraw + normalized · validity flagbox / pixel region / mask đãngười sửa
◆ Feature Card + ảnh đầu vàođặc tính mặc địnhDESCRIPTIVE_ONLYVALIDATED chỉ theo từng lớp ×miền × cáp
GPT VLM Gateway · QĐ 318A/B là THỬ NGHIỆM, khôngphải hai phiếuProduction mặc định A: ảnhsạchB chỉ thay A nếu A/B chứngminh tốt hơn
Decision Policy ★xét VLM + lineage + profile +feature validitychỉ VALIDATED mới được phảnđối kết luận VLMA và B không được tính là haibằng chứng độc lập
Cổng PREFILL theo TỪNG LỚP★L1 → L2 → L3 theo QĐ 119?
PREFILL lớp đã qua đủ cổngđiền sẵn để L1 xác nhận
REVIEW lớp chưa qua cổngtên GPT chỉ là GỢI Ýkhông điền sẵn / không dẫndắt xác nhận
CONFLICT_REVIEWnguồn mâu thuẫn / lineagekhông độc lập
UNCERTAIN_REVIEWchưa đủ căn cứ phân lớp
NO_OPINIONkhông có ý kiến có thẩm quyền
L1 HUMAN REVIEW ★xác nhận / sửa lớp / sửa box /vẽ thêmlog thao tác + thời gian thực
[J1-4] SAM 3 · TUỲ CHỌNbox → mask · người sửa masktrước khi đo
Ảnh mới · khách / loại cáp / lô
Hash · manifest · metadata ·video ID
Chia tập theo VIDEO ngay từđầutrước khi xem proposal
DEVphát triển / thử nghiệm
CALIBRATIONhiệu chỉnh ngưỡng / prompt
GOLD v1vẽ độc lập theo V4không xem nháp · không train
TẬP ĐO CÔNG ★video chưa ai xem hoặc ngườiđo khácKinectrics theo QĐ 119
Quay lại DEV / sửa hệ thốngkhông sửa Gold v1
Bổ sung video độc lậptạo GOLD v2 mớigiữ nguyên Gold v1
chỉ điều chỉnh mức tin / ngưỡng /cờKHÔNG tắt nguồn candidate
Đạt
Chưa đạt
PASS
FAIL
INCONCLUSIVE
Chưa
Có · cần phê duyệt
Không
Đủ · qua cổng riêng
Gold độc lập · đánh giá theo kếhoạchkhông dùng làm tập train
Ba thử nghiệm phải tách riêng
Thử nghiệm

Câu hỏi cần trả lời

Không được kết luận nhầm

Discovery

RF + pixel + GPT Discovery có tăng candidate recall và giảm số vết người phải tự vẽ không?

GPT tạo nhiều box hơn không đồng nghĩa tốt hơn.

VLM A/B

A (ảnh sạch) hay B (ảnh + overlay + Feature Card) giúp gọi lớp chính xác hơn trên cùng candidate list?

A/B không phải hai người đánh giá độc lập.

Giá trị vận hành

Quy trình được chọn có giảm giây/ảnh và thao tác người mà không làm giảm chất lượng không?

Không đo công trên Gold mà người vẽ đã xem hoặc nhớ ảnh.

Lưu ý về luồng Gold: Gold v1 dùng để chấm hệ thống đã đóng băng theo kế hoạch đánh giá. Nếu FAIL, quay lại DEV; nếu INCONCLUSIVE, tạo Gold v2 từ video mới. Không chỉnh prompt, ngưỡng hay model dựa trên lỗi Gold v1 rồi tiếp tục báo cáo Gold v1 như một đánh giá độc lập.

Điều kiện trước khi triển khai
Kiến trúc: có thể dùng bản này làm kiến trúc đích sau khi Andy xác nhận.

Discovery, A/B và Stage 2: mỗi nhánh phải có README riêng, ngân sách và tiêu chí đánh giá; cần Andy duyệt theo QĐ 109 trước khi chạy.

GPT production: mặc định cấu hình A; không tự động chuyển B nếu chưa có kết quả A/B.

PREFILL: phải có bảng trạng thái đạt/chưa đạt cho từng lớp theo QĐ 119. Không được dùng trạng thái chung của cả lô để suy ra mọi lớp đều đủ điều kiện.

Gold và đo công: hai tập khác mục đích, không tráo vai trò. Gold không train; tập đo công phải giảm thiên lệch do người đo đã quen ảnh.

Stage 2: không tự động bắt đầu chỉ vì Stage 1 có đủ nhãn. Đây là một cổng phê duyệt thực nghiệm riêng.

Kết luận: Đây là bản lưu đồ kiến trúc đã tiếp thu #1646.1–#1646.4 và sửa các điểm đứt logic của sơ đồ cũ. Tôi không xem việc duyệt bản vẽ này là phê duyệt chạy thử, huấn luyện hay đưa vào production.