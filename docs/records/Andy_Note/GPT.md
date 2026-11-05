GPT review — ALN-FID-008 v0.1 trước khi code
Chưa duyệt code theo FID hiện tại
 Có thể duyệt có điều kiện sau khi sửa


Tôi xem FID-008 là tài liệu rất quan trọng vì nó không chỉ định nghĩa một hàm xử lý mask. Nó sẽ quyết định cách AutoLine biến box nháp thành OBB, cách so sánh SAM 3 với hình học, và dữ liệu kỹ thuật mà EXP-030 dùng để kết luận.

Kết luận sơ bộ của GPT: hướng kiến trúc đúng, nhưng v0.1 có một số lỗi thiết kế có thể làm kết quả thử nghiệm sai ngay cả khi toàn bộ unit test đều PASS. Tôi không khuyên Andy duyệt nguyên trạng để code.

Tôi sẽ phân biệt rõ:
- Lỗi cần sửa trước code: có thể làm sai tọa độ, sai hình học hoặc sai phép so sánh.
- Giả định cần ghi PROVISIONAL: có thể thử, nhưng chưa có bằng chứng đủ mạnh.
- Cải tiến nên làm: không nhất thiết chặn code, nhưng nên đưa vào thiết kế từ đầu.
ALN-FID-008_20261104_MASK_OBB.md
1. Các lỗi thiết kế cần sửa trước khi viết code
1.1 crop và crop_zoom hiện chưa phải hai chế độ khác nhau
Trong §3.1, cả crop và crop_zoom đều:
- Cắt crop vuông quanh box.
- Pad thành hình vuông.
- Đưa qua processor 1008.
- Ánh xạ mask về ảnh gốc.
Khác biệt duy nhất được ghi là crop_zoom lưu hệ số 1008 / S. Nhưng lưu hệ số không làm thay đổi thuật toán. Vì processor đã phóng crop lên 1008, hai chế độ có thể tạo cùng một đầu vào.
Cần sửa
Tôi đề nghị định nghĩa lại:
Chế độ	Ý nghĩa thực tế cần chốt
full	Đưa toàn ảnh qua processor
crop	Crop quanh box, giữ nguyên quy mô crop theo quy tắc đã định, rồi processor xử lý
crop_zoom	Crop quanh box và chủ động chọn tỷ lệ phóng / vùng ngữ cảnh trước khi processor xử lý

Nếu không có khác biệt đầu vào thực tế, bỏ một chế độ. Không nên có hai tên cấu hình nhưng thực hiện cùng một phép biến đổi.

Cần ghi rõ: S là cạnh crop trước hay sau padding; hệ số phóng được tính từ vùng ảnh thật hay cả phần padding; và box được biểu diễn trong hệ tọa độ nào ở từng bước.
1.2 Ánh xạ crop về ảnh gốc chưa đủ thông tin để xử lý crop sát biên
FID ghi crop bị kẹp trong ảnh, sau đó pad thành vuông, rồi dán mask về ảnh gốc tại (x0, y0). ALN-FID-008_20261104_MASK_OBB.md


Vấn đề: khi crop chạm mép ảnh, phần padding không thuộc ảnh gốc. Nếu chỉ dán toàn bộ mask vuông tại (x0, y0), tọa độ có thể bị lệch.

Ví dụ: box sát mép trái, crop thật chỉ còn 180 px nhưng cần pad thêm 76 px để đủ vuông. Nếu không ghi phần pad trái/phải/trên/dưới và cắt bỏ phần pad trước khi dán, mask sẽ lệch.
P0 — sửa trước code
Đầu ra metadata cần có tối thiểu:
- crop_xyxy_original: vùng crop thật trong ảnh gốc.
- pad_ltrb: số pixel pad từng phía.
- crop_size_original.
- crop_size_padded.
- resize_scale_x, resize_scale_y hoặc phép biến đổi tọa độ đầy đủ.
- mask_lowres_hw, mask_postprocess_hw.
- Quy tắc nội suy và threshold khi chuyển mask về ảnh gốc.
Tôi muốn test khứ hồi T1 không chỉ với crop nằm giữa ảnh, mà phải có bốn ca: sát trái, sát phải, sát trên, sát dưới và một ca ở góc ảnh. Kiểm thêm crop không vuông, padding bất đối xứng và mask có điểm đánh dấu ở đúng tọa độ đã biết.

Lưu ý: test “dán rồi cắt lại bằng cùng một hàm” có thể vẫn PASS nếu cả hai hàm cùng mắc một lỗi. Nên có test tọa độ chuẩn độc lập, ví dụ một điểm hoặc hình chữ nhật có tọa độ gốc đã biết.
1.3 OBB robust có nguy cơ bị lỗi ngay từ bước PCA sơ bộ
§3.3 đề xuất:
1. PCA trên toàn bộ pixel mask.
2. Loại thành phần nhỏ hơn 5% và xa trục hơn 3 lần bề rộng robust.
3. PCA lại.
4. Lấy percentile 2/98.
Vấn đề nằm ở bước 2: trục sơ bộ có thể đã bị chấm đen hoặc thành phần nhiễu kéo lệch, khiến phép đo “xa trục” không còn phản ánh đúng khoảng cách cần loại.

Ngoài ra, FID chưa định nghĩa chính xác bề rộng robust ở bước lọc đầu tiên được tính như thế nào. Nếu nó lại phụ thuộc vào trục PCA sơ bộ, thuật toán có thể tự củng cố một trục sai.
P0 — cần định nghĩa thuật toán
Tôi đề nghị không chỉ ghi “PCA robust”. Cần ghi thành thuật toán xác định, có thứ tự và trường hợp thất bại:
- Tạo connected components.
- Tính đặc trưng từng thành phần: diện tích, tâm, chiều dài, chiều rộng, hướng.
- Xác định thành phần ứng viên theo quy tắc được ghi trước.
- Ước lượng trục chính từ tập ứng viên.
- Kiểm tra độ ổn định trục khi loại từng thành phần.
- Nếu trục không ổn định hoặc có nhiều cụm cạnh tranh, trả obb_uncertain.
Một câu hỏi quan trọng: FID muốn tạo một OBB cho một defect group hay một OBB cho từng connected component? Hiện tại tài liệu chưa giải quyết dứt điểm.
1.4 Vết cong không thể mặc định có một trục chính đại diện tốt
T2 yêu cầu mask tổng hợp có vết cong, nhưng tiêu chí đúng trục ±2° và chiều dài ±5% không định nghĩa được một cách duy nhất cho vết cong.

Một vết cong có thể có:
- Trục PCA tổng thể.
- Trục tiếp tuyến thay đổi theo từng đoạn.
- Hình chữ nhật bao toàn vết.
- Nhiều OBB đoạn.
Đây là các đại lượng khác nhau.
P0 — sửa T2
Tôi đề xuất:
- Với vết thẳng: kiểm tra trục, chiều dài, chiều rộng.
- Với vết cong: không bắt buộc OBB phải đạt ±2°; kiểm tra thuật toán trả obb_uncertain hoặc fallback theo quy tắc đã ghi trước.
- Nếu dự án muốn biểu diễn vết cong bằng nhiều OBB, đó là một tính năng khác, cần đặc tả riêng.
Không nên ép thuật toán phải tạo một OBB “đúng” cho hình dạng mà bản thân OBB không mô tả tốt.
1.5 Hai vết song song gần nhau: chưa có chính sách về instance
T2 có ca “2 vết song song sát nhau”, nhưng chưa nói kết quả mong đợi là:
- Một OBB chứa cả hai.
- Hai OBB riêng.
- obb_uncertain.
- Fallback về box ban đầu.
Nếu hai vết là hai defect instance khác nhau nhưng SAM nối mask thành một thành phần, thuật toán có thể tạo OBB bao cả hai. OBB có thể hợp lệ về hình học nhưng sai về ngữ nghĩa.

Phải phân biệt defect_group_id với connected component. Một defect group có thể chứa nhiều mảnh mask; nhưng hai defect group khác nhau không được tự động gộp chỉ vì gần nhau và cùng trục.

Đây là một yêu cầu quan trọng để tránh biến “nhiều vết gần nhau” thành một lỗi duy nhất.

2. Nhánh B — đối chứng hình học có một vấn đề công bằng
§3.4 ghi nhánh B gồm:
- Gộp box cùng trục.
- Co bề ngang bằng mặt cắt độ sáng.
Trong khi nhánh C/D cũng dùng bước gộp trước khi đưa box vào SAM. ALN-FID-008_20261104_MASK_OBB.md


Tôi thấy cần tách rõ hơn:
Nhánh	Xử lý
A	Box thô
B1	Gộp box cùng trục
B2	Gộp + co bề ngang hình học
C	Gộp + SAM full/crop → OBB
D	Gộp + SAM crop_zoom → OBB

Lý do: nếu so C/D với B2, ta đang so hai phương án xử lý hoàn chỉnh. Điều đó hữu ích cho quyết định chọn pipeline, nhưng chưa tách được SAM đóng góp bao nhiêu so với riêng thao tác gộp.

B1 giúp biết gộp box tự nó cải thiện bao nhiêu. B2 giúp biết co hình học đóng góp thêm bao nhiêu. C/D giúp biết SAM có tạo thêm lợi ích so với các bước hình học đó hay không.
2.1 Co bề ngang bằng FWHM chưa đủ tin cậy
FID mô tả mặt cắt độ sáng, chọn đỉnh lệch nền lớn nhất, lấy bề rộng tại nửa đỉnh rồi cộng lề 2 px mỗi bên. ALN-FID-008_20261104_MASK_OBB.md


Tôi thấy có ít nhất năm rủi ro:
1. Vết có thể sáng hơn nền hoặc tối hơn nền; cần định nghĩa độ lệch có dấu hay trị tuyệt đối.
2. Bóng khe sợi có thể tạo đỉnh mạnh hơn vết.
3. Nếu vết cong hoặc lệch trục, trung bình dọc trục có thể làm nhòe mặt cắt.
4. Nhiễu ánh sáng và phản xạ làm nền trung vị không đại diện.
5. Mức xám phụ thuộc cách chuyển ảnh màu sang grayscale và điều kiện chiếu sáng.
Do đó, FWHM không phải phép đo chiều rộng vết đáng tin cậy chỉ vì test được một vạch tối 3 px trên nền nhiễu.

Tôi đề nghị giữ nó ở B2 như phương pháp thử nghiệm, nhưng:
- Ghi rõ kênh ảnh / cách chuyển grayscale.
- Kiểm tra cả vết sáng và vết tối.
- Có trường hợp bóng/khe sợi.
- Có trường hợp nền không đồng đều.
- Không co nếu không xác định được đỉnh có ý nghĩa.
- Log profile mặt cắt và lý do quyết định co/không co.
Đặc biệt, m = 2 px là giá trị V3. Không nên coi đó là lề vật lý đã được xác nhận.
3. Các ngưỡng và luật trong FID: ghi trước không có nghĩa là đã có căn cứ
FID ghi nhiều ngưỡng PROVISIONAL: 5%, 3×, 2%, 10 px, 15°, 1,5×, 0,3×, g = 1, m = 2 px. ALN-FID-008_20261104_MASK_OBB.md


Tôi ủng hộ ghi trước để tránh thay đổi luật sau khi nhìn kết quả E3/Q4. Nhưng cần tránh hiểu nhầm: preregistered threshold không đồng nghĩa với scientifically justified threshold.

Đánh giá từng ngưỡng:
Ngưỡng	Nhận xét GPT	Việc cần làm
Thành phần nhỏ hơn 5% mask	Có thể loại nhiễu, nhưng một vết thật có thể bị đứt thành mảnh nhỏ	Test vết đứt đoạn và nhiều thành phần
Xa trục hơn 3× bề rộng robust	Chưa định nghĩa bề rộng robust ở bước này	Định nghĩa công thức và thứ tự tính
Mask nhỏ hơn 10 px	Không rõ tính trên mask gốc hay mask đã resize	Chuẩn hóa đơn vị về pixel ảnh gốc
Mask nhỏ hơn 2% box	Cơ sở từ tỷ lệ bề ngang vết chưa đủ để suy ra tỷ lệ diện tích	Cần kiểm tra trên box thật
Lệch trục hơn 15°	Chỉ áp dụng rõ với box thẳng; box xoay chưa có luật	Định nghĩa góc tham chiếu cho cả box xoay
OBB lớn hơn 1,5× diện tích box	Là proxy phát hiện tràn, chưa chứng minh ngưỡng phù hợp	Test chấm đen, nhiễu và mask hợp lệ
Cạnh dài OBB nhỏ hơn 0,3× cạnh dài box	Có thể loại mask không đủ chiều dài, nhưng cũng có thể loại một vết thật chỉ chiếm một phần box	Kiểm tra box nháp có chứa nhiều vùng hay box dư
g = 1	Bề rộng box chưa chắc là bề rộng sợi	Đo bề rộng sợi LineVue hoặc coi đây là tham số thăm dò
m = 2 px	Chưa có căn cứ vật lý	Giữ provisional, đo độ nhạy

Một yêu cầu tôi muốn bổ sung vào FID: lưu kết quả khi thay đổi từng ngưỡng trong một phân tích độ nhạy riêng, nhưng không dùng phân tích đó để chọn ngưỡng thắng trên E3/Q4. Chọn tham số trên pilot, khóa cấu hình, rồi mới chạy đánh giá chính thức.
4. Gộp box cùng trục: có nguy cơ gộp nhầm nhiều lỗi
Luật gộp hiện tại dựa trên:
- Lệch góc ≤ 10°.
- Khoảng lệch ngang ≤ 0,5 lần bề ngang box rộng hơn.
- Khoảng hở dọc trục ≤ g × bề ngang box rộng hơn.
- Lặp cho đến khi không còn cặp. ALN-FID-008_20261104_MASK_OBB.md
Tôi có bốn phản biện:

Thứ nhất — hướng trục phải là hướng không phân biệt đầu/cuối. Hai box có hướng 2° và 178° thực chất gần song song, nhưng phép trừ góc trực tiếp cho kết quả 176°. Cần chuẩn hóa góc theo trục không định hướng.

Thứ hai — khoảng hở dọc trục phải định nghĩa chính xác. Nếu hai box chồng nhau theo chiều dài thì gap bằng bao nhiêu? Nếu box xoay thì chiếu lên trục chung nào? Không thể để hai người code hiểu khác nhau.

Thứ ba — gộp lặp có thể tạo hiệu ứng dây chuyền. A gần B, B gần C, nhưng A không gần C. Gộp lặp có thể biến ba vùng thành một box rất dài. Đây có thể là đúng nếu đó là một vết bị detector chia nhỏ, nhưng sai nếu là ba defect instance riêng.

Thứ tư — bất biến thứ tự đầu vào chưa đủ chứng minh gộp đúng. Thuật toán có thể luôn cho cùng kết quả bất kể thứ tự, nhưng vẫn gộp sai về ngữ nghĩa.

Đề xuất sửa:
- Định nghĩa axis_angle_difference theo trục không định hướng.
- Định nghĩa khoảng hở và khoảng lệch ngang bằng phép chiếu hình học.
- Giữ source_box_ids và merge_group_id.
- Có test A–B–C dây chuyền.
- Không cho phép gộp qua hai defect_group_id khác nhau nếu danh tính nhóm đã được xác định độc lập.
- Nếu chưa có group ID đáng tin cậy, log gộp là đề xuất hình học, không gọi đó là xác nhận cùng một lỗi.

5. Prompt P2 — ba điểm dương có thể làm SAM tô sai nhiều hơn
P2 đặt ba điểm dương ở 25%, 50%, 75% trục dài box. Đây là cách thử hợp lý, nhưng không chắc ba điểm đó nằm trên vết thật.

Ví dụ:
- Box dài nhưng chứa nhiều đoạn scratch rời.
- Box bao cả vết và khe sợi.
- Box nháp lệch khỏi vết.
- Vết chỉ nằm ở một phần box.
- Box gộp từ nhiều box nhỏ có khoảng trống ở giữa.
Ba điểm tự động có thể rơi vào vùng không có lỗi. Khi đó P2 có thể làm kết quả tệ hơn P1.

Tôi đề nghị:
- Giữ P1 là baseline.
- P2 là nhánh thử nghiệm, không mặc định là cấu hình tốt hơn.
- Log tọa độ từng điểm trong ảnh gốc và crop.
- Kiểm tra điểm nằm trong box, nằm trong crop và không rơi vào padding.
- Không chọn P1/P2 dựa trên kết quả của tập đánh giá chính thức.
- Chưa thêm điểm âm ở phiên bản này, trừ khi có một nhóm lỗi xác định trước cần kiểm tra.
Cần sửa câu mô tả “điểm dương dọc trục” thành “điểm dương được sinh tự động từ trục box nháp”. Không nên gọi chúng là điểm trên vết thật vì hệ thống chưa biết ground truth mask.
6. Ba trạng thái OBB — đúng hướng nhưng điều kiện còn thiếu
Tôi ủng hộ ba trạng thái fallback_original_box, obb_uncertain, obb_generated. Đây là thiết kế an toàn hơn ép mọi mask tạo OBB. ALN-FID-008_20261104_MASK_OBB.md


Nhưng thứ tự kiểm tra hiện tại chưa xử lý đủ trường hợp:
- Mask rỗng: phải fallback hay uncertain?
- Sau khi lọc thành phần, mask không còn pixel: trạng thái nào?
- Mask có đúng 3 thành phần nhưng ba thành phần rất xa nhau: generated hay uncertain?
- Box gốc xoay: điều kiện lệch trục 15° được tính thế nào?
- Mask nằm trong box nhưng OBB hợp lệ chỉ bao một phần vết: generated hay uncertain?
- Một mask có hai cụm song song: một OBB hay hai?
Tôi đề nghị định nghĩa thứ tự:
1. Kiểm tra dữ liệu đầu vào và tọa độ.
2. Mask rỗng hoặc quá nhỏ theo quy tắc đã khóa → fallback_original_box.
3. Kiểm tra thành phần, độ ổn định trục và hình học.
4. Không ổn định / nhiều cách diễn giải → obb_uncertain.
5. Chỉ khi vượt qua toàn bộ kiểm tra → obb_generated.
Và obb_uncertain phải giữ box gốc khi dùng trong pipeline, nhưng vẫn lưu OBB ứng viên để phục vụ phân tích. Không được ghi đè mất kết quả máy.
7. Đánh giá bộ test T1–T7
Bộ test hiện tại là điểm tốt của FID, đặc biệt việc yêu cầu viết test trước và có phá thử. Nhưng tôi chưa cho rằng T1–T7 đủ để xác nhận module an toàn. ALN-FID-008_20261104_MASK_OBB.md

Test	Đánh giá	GPT yêu cầu bổ sung
T1 — crop mapping	Chưa đủ	Test tọa độ độc lập, crop sát cả 4 cạnh và góc, padding bất đối xứng
T2 — 7 mask tổng hợp	Chưa đủ	Định nghĩa kết quả kỳ vọng cho vết cong, hai vết song song, vết đứt đoạn
T3 — chấm đen không kéo OBB	Có ích	Thử chấm đen ở nhiều vị trí, kích thước và diện tích; cả chấm nối với mask
T4 — gộp box	Chưa đủ	Test dây chuyền A–B–C, góc 0°/180°, box xoay, box chồng lấn, hai nhóm lỗi
T5 — co bề ngang	Chưa đủ	Thử vết sáng/tối, bóng khe sợi, nền không đồng đều, nhiễu và nhiều đỉnh
T6 — số box và tọa độ	Cần sửa	Tách số box trước gộp, sau gộp; kiểm tra provenance và group ID
T7 — 4 box pilot	Chỉ là smoke test	Không được gọi là kiểm định chất lượng hoặc chọn cấu hình chính thức

Các test P0 tôi muốn bổ sung
Nhóm 1 — Hình học và tọa độ
- [ ] Crop sát mép và góc ảnh.
- [ ] Padding bất đối xứng.
- [ ] Box thẳng và box xoay.
- [ ] Chuyển đổi crop → ảnh gốc → crop.
- [ ] Mask không bị dịch, co giãn hoặc cắt mất.

Nhóm 2 — Mask và OBB
- [ ] Mask rỗng.
- [ ] Mask một pixel / diện tích rất nhỏ.
- [ ] Mask có nhiễu xa trục.
- [ ] Mask gồm nhiều thành phần.
- [ ] Hai vết song song.
- [ ] Vết cong.
- [ ] Vết đứt đoạn.
- [ ] Box bao rộng hơn vùng mask.

Nhóm 3 — Gộp box
- [ ] Hai box cùng trục và cùng group.
- [ ] Hai box cùng trục nhưng khác group.
- [ ] Ba box gộp dây chuyền.
- [ ] Hai box chồng lấn.
- [ ] Hai box gần song song nhưng không cùng vết.
- [ ] Thứ tự đầu vào khác nhau cho kết quả xác định.

Nhóm 4 — Co bề ngang
- [ ] Vết tối.
- [ ] Vết sáng.
- [ ] Khe sợi tối hơn vết.
- [ ] Nền sáng không đồng đều.
- [ ] Nhiều đỉnh cường độ.
- [ ] Không đủ tín hiệu thì giữ box gốc.

Một điểm rất quan trọng: test tổng hợp không thay thế kiểm tra trên ảnh thật
T2 có thể chứng minh thuật toán thực hiện đúng theo các ca đã thiết kế. Nó không chứng minh thuật toán xử lý đúng các vết LineVue thực tế.

T7 với 4 box chỉ nên được gọi là technical_dry_run. Không dùng 4 box để chọn ngưỡng OBB, chọn P1/P2, hoặc tuyên bố crop tốt hơn full image.

8. Metadata và API: cần chỉnh trước khi code
Đầu ra §3.5 có nhiều trường hữu ích, nhưng chưa đủ để tái lập và kiểm toán từng bước. ALN-FID-008_20261104_MASK_OBB.md


Tôi đề nghị bổ sung:
Nhóm	Trường cần có
Nhận dạng	image_id, source_box_id, defect_group_id, merge_group_id
Đầu vào	box_original_xyxy, box_input_xyxy, box_coordinate_frame
Crop	crop_xyxy_original, pad_ltrb, crop_size, resize_scale
Prompt	prompt_type, positive_points, tọa độ và hệ tọa độ điểm
Mask	mask_raw_shape, mask_processed_shape, mask_threshold, mask_binary_path
OBB	obb_candidate, obb_used, obb_status, obb_reason
Hình học	component_count_before, component_count_after, axis_angle, length_px, width_px
Gộp	source_box_ids, merge_reason, merge_parameters
Thời gian	sam_inference_ms, postprocess_ms, total_ms
Tái lập	sam_model_version, processor_config_hash, code_version, config_hash

Một số tên tiếng Việt hiện tại như che_do, trang_thai, ly_do có thể dùng nội bộ, nhưng tôi khuyên API và metadata nên thống nhất tiếng Anh snake_case để tránh phải chuyển đổi khi tích hợp với CVAT, báo cáo và pipeline.
Nên tách hàm thuần và lớp SAM
Thiết kế module nên có hai lớp trách nhiệm:
- mask_obb.py: crop mapping, hình học, OBB, merge, validation, metadata. Các hàm này chạy được không cần GPU.
- Sam3Crop: gọi SAM 3, xử lý prompt, nhận mask, ghi thông tin inference.
Điểm này FID đã định hướng đúng. Tôi chỉ muốn nhấn mạnh: unit test của phần hình học không được phụ thuộc model SAM hoặc tải GPU.

Ngoài ra, hàm xu_ly(...) hiện gom khá nhiều chức năng. Nên để từng bước có đầu vào/đầu ra xác định, dễ test riêng và dễ xác định lỗi đến từ crop, SAM, OBB hay merge.

9. Phương án FID-008 v0.2 tôi đề nghị
Tôi không muốn sửa FID thành một thuật toán quá phức tạp ngay từ đầu. Nên khóa những gì cần thiết để không code sai, còn các tham số thực nghiệm để provisional.
Hạng mục	Quyết định GPT
Mục tiêu U1	Giữ
Tách nhánh hình học và SAM	Giữ, làm rõ B1/B2/C/D
Crop và crop_zoom	Sửa định nghĩa, loại trùng chức năng
Padding và ánh xạ mask	Bổ sung đầy đủ trước code
Prompt P1/P2	Giữ làm hai cấu hình thử, không mặc định P2 tốt hơn
PCA + percentile	Giữ hướng, cần định nghĩa thuật toán robust cụ thể
Ba trạng thái OBB	Giữ, bổ sung điều kiện và thứ tự xử lý
Gộp box cùng trục	Giữ, sửa định nghĩa trục, gap, group và dây chuyền
Co bề ngang FWHM	Giữ như nhánh thăm dò B2, không coi là phép đo chuẩn
Ngưỡng §3.3/3.4	PROVISIONAL, phải có phân tích độ nhạy
T1–T7	Bổ sung test P0 như §7
Metadata	Bổ sung để tái lập và kiểm toán
4 box pilot	Chỉ smoke test, không kết luận chất lượng

10. Các câu hỏi phải giải quyết trước khi Andy phê duyệt
Đây là những câu tôi cho là cần có câu trả lời cụ thể trong FID-008 v0.2:
1. crop và crop_zoom khác nhau chính xác ở phép biến đổi nào?
2. Crop sát mép ảnh được pad thế nào và ánh xạ ngược có loại bỏ phần padding không?
3. OBB được tạo cho từng defect_group_id hay từng connected component?
4. Khi hai vết song song gần nhau, kết quả mong đợi là một OBB, hai OBB hay uncertain?
5. Vết cong được xử lý thế nào nếu một OBB duy nhất không mô tả tốt?
6. Nhánh B1 (chỉ gộp) và B2 (gộp + co) có được tách để đo đóng góp riêng không?
7. obb_uncertain có giữ OBB ứng viên để phân tích, đồng thời dùng box gốc trong pipeline không?
8. Các ngưỡng provisional được chọn trên pilot nào và khóa trước khi đọc E3/Q4 ra sao?

11. Quyết định cuối cùng của GPT
Không duyệt FID-008 v0.1 để code nguyên trạng
Nhưng không bác bỏ thiết kế. Tôi khuyến nghị sửa thành v0.2 rồi duyệt có điều kiện.

Kiến trúc tổng thể
Đồng ý

Tách hình học và SAM, mask là trung gian, có fallback và test độc lập.
Đặc tả hiện tại
Chưa đạt

Crop mapping, OBB robust, gộp box và co bề ngang chưa đủ chặt để code an toàn.
Các ngưỡng
Provisional

Không được xem là tiêu chuẩn kỹ thuật đã xác nhận.
Test
Cần bổ sung

T1–T7 chưa đủ kiểm tra các tình huống có thể làm sai kết quả thực tế.

Ưu tiên sửa theo thứ tự: (1) crop/padding/toạ độ, (2) phân định defect group và connected component, (3) OBB robust và trạng thái uncertain, (4) nhánh B1/B2 để so sánh công bằng, (5) merge box, (6) co bề ngang, (7) metadata và test.

Tôi muốn nhấn mạnh một nguyên tắc cho AutoLine: đừng để unit test PASS tạo cảm giác rằng thuật toán đã đúng trên dữ liệu công nghiệp. Test chứng minh code tuân thủ đặc tả; thử nghiệm trên dữ liệu độc lập mới cung cấp bằng chứng rằng đặc tả và thuật toán có ích cho dự án.

Nếu Andy đồng ý, bước tiếp theo nên là sửa FID-008 thành v0.2 DRAFT theo các điểm chặn ở trên, chưa viết code cho tới khi Andy duyệt bản sửa.