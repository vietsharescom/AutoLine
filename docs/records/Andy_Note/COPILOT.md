Đánh giá chéo ALN-FID-002 v0.7
Bộ mã TR / VA / CA / EF / TG / RP / LG và thiết kế Gold cho AutoLine

Tôi đã đọc toàn bộ FID-002 v0.7. Đây là một tài liệu rất quan trọng vì nó quyết định dữ liệu nào được train, dữ liệu nào được dùng hiệu chỉnh, dữ liệu nào được nghiệm thu và dữ liệu nào chỉ dùng làm tham chiếu.

Tôi đồng ý với hướng thiết kế, nhưng chưa khuyến nghị Andy duyệt v0.7 nguyên trạng. Có 4 vấn đề cần sửa, trong đó vấn đề số 1 là mâu thuẫn giữa chia tập theo video và mã vai trò theo ảnh.

I. Đánh giá bộ mã 7 loại

Tôi đồng ý với cả 7 mã. Đây là cách phân loại hợp lý cho toàn bộ Hydro, LineVue và khách hàng mới.

Mã	Tên	Mục đích	Có train?	Có chọn model/ngưỡng?
TR	Train	Dữ liệu huấn luyện đã được xác nhận	Có	Có thể dùng phát triển
VA	Validation	Chọn model, dừng train, so phiên bản	Không	Có
CA	Calibration	Hiệu chỉnh ngưỡng, prompt, Cable Profile	Không	Có, trong phạm vi calibration
EF	Effort	Đo thời gian và công người	Không	Không
TG	Test Gold	Nghiệm thu cuối	Không bao giờ	Không
RP	Reference Pixel GT	Kiểm chứng độ chính xác vùng pixel	Không	Chỉ phát triển Pixel Engine
LG	Legacy	Nhãn cũ, chỉ tham khảo	Theo luật riêng	Không
Tôi muốn nhấn mạnh ba mã quan trọng nhất

TR: dữ liệu có thể train nhưng phải là nhãn đã được xác nhận, không phải mọi proposal máy sinh ra.

TG: tuyệt đối không train, không dùng để điều chỉnh prompt, threshold hoặc model.

RP: là tập tham chiếu hình học/pixel, không đồng nghĩa với Test Gold. Ví dụ mask Hydro được Andy xác minh theo Specification có thể là RP-HY-v1 nhưng không tự động trở thành TG-HY.

Đây là phân biệt rất quan trọng.

II. Bốn vấn đề cần sửa trước khi duyệt
Vấn đề 1. Mâu thuẫn giữa chia theo video và chia mã theo ảnh

Đây là lỗi thiết kế quan trọng nhất.

FID-002 quy định:

Mỗi ảnh đúng một vai, gán theo trọn video/cụm trước khi ai mở ảnh.

Nhưng bảng LineVue lại có:

Mã	Nội dung
TR-LV	11 video, 1.582 ảnh
VA-LV-e3	20 ảnh trong video TR
VA-LV-q4	30 ảnh trong video TR
EF-LV-e2	10 ảnh trong video TR

Như vậy cùng một video vừa thuộc TR, vừa có ảnh được gắn VA hoặc EF.

Điều này mâu thuẫn với nguyên tắc chia theo video.

Tôi đề xuất sửa

Phân biệt hai khái niệm:

A. Primary dataset role: vai trò chính của ảnh/video.

B. Exposure history: lịch sử ảnh đã được dùng vào việc gì.

Ví dụ:

Plain Text
Video DEV-01
Primary role = TR-LV
 
Ảnh E3 trong DEV-01:
Primary role = TR-LV
Exposure history:
- VA-LV-e3
- EXP-092
- EXP-102

Như vậy không cần gán cùng một ảnh thành hai vai trò chính.

Nếu muốn giữ VA-LV-e3 như một tập độc lập, phải chia cả video sang VA, không chỉ lấy 20 ảnh từ video TR.

Quyết định đề xuất
E3 và Q4: giữ là tập regression/validation đã tiếp xúc, không gọi độc lập.
L01 và Pilot: giữ lịch sử train.
_09: EF-LV-p09.
_14: TG-LV-v1 có hạn chế.
Video mới: gán vai trước khi mở ảnh.

Tôi yêu cầu sửa điểm này trước khi duyệt FID-002.

Vấn đề 2. Hydro TR/VA theo fold không phải vai trò cố định của dataset

FID-002 ghi:

Plain Text
TR-HY-f1...f5
VA-HY-f1...f5

Hydro có 236 vết, 114 cụm, chia 5-fold.

Một vết có thể:

Là VA trong fold 1.
Là TR trong fold 2.
Là TR trong fold 3.

Điều đó không có nghĩa vết có nhiều vai trò dataset đồng thời.

Đây là vai trò theo từng lần chạy thí nghiệm.

Tôi đề xuất

Giữ:

Plain Text
Primary dataset:
HY-236

Và tách:

Plain Text
Experiment split:
Fold 1 → TR / VA
Fold 2 → TR / VA
...
Fold 5 → TR / VA

Không nên tạo các mã TR-HY và VA-HY khiến người đọc nghĩ đây là hai kho dữ liệu độc lập.

Cần có trường:

Plain Text
experiment_id
fold_id
fold_role

Đây là cách rõ ràng hơn và tránh lỗi khi kiểm tra leakage.

Vấn đề 3. Bốn cờ Gold cần được quy định chặt hơn

Tôi rất đồng ý với bốn cờ:

annotation_blind
model_unseen
development_unseen
physical_segment_independent

Và bổ sung:

Plain Text
prior_proposal_exposure

Nhưng tôi muốn phân biệt rõ:

Cờ	Câu hỏi
annotation_blind	Người vẽ có bị ảnh hưởng bởi kết quả máy không?
model_unseen	Model đang nghiệm thu đã từng thấy ảnh này chưa?
development_unseen	Ảnh/video đã từng dùng chọn prompt, ngưỡng, cấu hình chưa?
physical_segment_independent	Có cùng đoạn cáp vật lý với dữ liệu phát triển không?
prior_proposal_exposure	Ảnh đã từng được xem qua candidate hoặc proposal nào?
Quan điểm của tôi

Đối với Gold nghiệm thu cuối:

model_unseen = TRUE: bắt buộc.
development_unseen = TRUE: bắt buộc.
physical_segment_independent = TRUE: bắt buộc.
annotation_blind: nên bắt buộc đối với người gán lượt đầu, hoặc phải có quy trình kiểm toán độc lập thay thế.

Nếu chỉ dùng proposal của một model khác để tạo Gold, người gán có thể bỏ sót các vùng mà model đó không tìm thấy.

Do đó, Gold cần có lượt người xem toàn ảnh trước khi xem đề xuất máy.

Riêng TG-LV-v1 (_14)

Tôi đồng ý với Claude:

Plain Text
model_unseen = TRUE
development_unseen = FALSE
physical_segment_independent = PROVISIONAL

Do đó:

Không được gọi _14 là Gold nghiệm thu độc lập.

Chỉ dùng để thử quy trình Gold và chẩn đoán.

Vấn đề 4. Thiếu quy định rõ về lớp nào đủ điều kiện nghiệm thu

FID-002 có mục tiêu tối thiểu 30 vết/lớp.

Tôi đồng ý.

Nhưng cần liên kết với Canonical Taxonomy.

Ví dụ LineVue có:

Scratch.
Deposit.
Abrasion.
Crushed.

Không bắt buộc phải có đủ 8 lớp Hydro trong mọi khách hàng.

Đề xuất:

Trường hợp	Quyết định
Có ≥30 vết và Gold độc lập	Được đánh giá
Có <30 vết	INCONCLUSIVE
Không có lớp đó trong nguồn	NOT APPLICABLE
Chưa có định nghĩa chuẩn	NOT EVALUABLE

Không gộp lớp cha để đạt điều kiện PASS.

III. Đánh giá riêng từng mã dữ liệu
1. TR – Train

Tôi đồng ý.

Nhưng cần bổ sung:

Plain Text
annotation_version
specification_version
human_verified
source_candidate_id

Để biết model đã học từ nhãn được tạo theo Specification nào.

Đặc biệt, dữ liệu do pixel engine tự sinh nhưng chưa được Human L1 xác nhận không được tự động đưa vào TR.

2. VA – Validation

Đúng.

Nhưng phải phân biệt:

Validation để chọn model.
Validation để so phiên bản.
Regression test.

E3 và Q4 đã tham gia chọn cấu hình nên không được xem là independent validation.

3. CA – Calibration

Tôi đồng ý tách riêng.

CA được dùng:

Hiệu chỉnh ngưỡng theo cáp.
Hiệu chỉnh prompt.
Hiệu chỉnh Feature Profile.

Nhưng không dùng để báo cáo kết quả nghiệm thu cuối.

4. EF – Effort

Đây là mã tôi đánh giá rất quan trọng với AutoLine.

EF phải đo:

Giây/ảnh.
Số thao tác.
Xóa.
Sửa.
Vẽ thêm.
Đổi lớp.
Xác nhận.

Không chỉ đo số thao tác.

Đặc biệt, EF phải được đo bằng người chưa xem trước ảnh nếu muốn phản ánh công thực tế.

5. TG – Test Gold

Tôi đồng ý tuyệt đối với nguyên tắc:

Plain Text
TG không bao giờ train

Mỗi phiên bản Gold phải:

Có manifest.
Có checksum.
Có provenance.
Có cờ độc lập.
Có lịch sử đọc.
Có quy trình adjudication.
6. RP – Reference Pixel GT

Đây là mã rất quan trọng đối với kiến trúc mới.

RP dùng để:

Đánh giá pixel engine.
Đánh giá mask.
Đánh giá coherence/orientation.
Kiểm tra bám ranh giới vật lý.

Không được dùng RP thay TG để tuyên bố model tổng quát hóa tốt.

7. LG – Legacy

Tôi đồng ý giữ nguyên Hydro GT và LineVue v1.5 cũ.

Không ghi đè.

Không tự động chuyển LG thành TR.

Muốn sử dụng phải có quy trình quy đổi và xác nhận riêng.

IV. Đề xuất hoàn thiện FID-002

Tôi khuyến nghị giữ bộ mã:

Plain Text
TR / VA / CA / EF / TG / RP / LG

Nhưng bổ sung các trường:

Trường	Mục đích
ma_tap	Vai trò chính
video_id	Video nguồn
physical_segment_group_id	Nhóm đoạn cáp vật lý
split_role	Vai trò trong experiment fold
prior_exposure	Lịch sử đã xem
annotation_version	Phiên bản nhãn
specification_version	Phiên bản chuẩn
lineage	Quan hệ ảnh gốc/crop/box/mask
gold_flags	Các cờ Gold

Đây là thiết kế tôi đánh giá phù hợp hơn với Candidate Store và FID-023.

V. Quyết định cuối cùng
Nội dung	Khuyến nghị
Bộ mã 7 loại	✅ Duyệt
LineVue mapping	⚠️ Sửa mâu thuẫn vai trò theo video
Hydro 5-fold	⚠️ Tách primary role và fold role
Test Gold 4 cờ	✅ Duyệt, bổ sung annotation blind
TG-LV-v1 _14	✅ Giữ có hạn chế
TG-HY	✅ Không tạo Gold giả
EF-LV-p09	✅ Giữ là tập đo công
RP-HY-v1	✅ Giữ riêng
Chặn rò theo mã	✅ Bắt buộc
Kết luận quan trọng nhất

Tôi đề xuất Andy duyệt bộ mã và kiến trúc FID-002 sau khi sửa hai điểm: vai trò theo video và cách biểu diễn fold Hydro.

Điểm mạnh nhất của FID-002 là nó không còn coi một tập ảnh chỉ đơn giản là Train hoặc Test.

Nó bắt đầu quản lý được:

Ảnh đã được sử dụng vào đâu.
Model đã từng nhìn thấy gì.
Đặc tính nào đã dùng để hiệu chỉnh.
Video nào thực sự độc lập.
Gold nào đủ điều kiện nghiệm thu.
Dữ liệu nào chỉ là tham khảo.

Đây là nền tảng rất quan trọng để AutoLine có thể xây dựng Ground Truth theo Pixel-first mà không làm mất tính độc lập của dữ liệu huấn luyện và đánh giá.