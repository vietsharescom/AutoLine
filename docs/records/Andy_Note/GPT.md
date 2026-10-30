Phản biện kế hoạch EXP trước khi khoá Hydro — ALN-028
APPROVE WITH REQUIRED CHANGES
Đánh giá tổng thể: Kế hoạch có cấu trúc tốt và đã chuyển đúng trọng tâm từ “chia fold rồi kiểm tra leakage” sang “đo trước các yếu tố có thể làm phép chia sai”. Đặc biệt, việc tách rõ phần phân tầng, trạng thái khung sạch, chi phí buffer, near-duplicate, dải xanh và kiểm toàn vẹn là hợp lý.

Tôi đồng ý với nguyên tắc quan trọng nhất: EXP này chỉ tạo bằng chứng và phép chia ứng viên; không tự khoá Hydro. ALN-028 mới là điểm khoá sau khi Andy duyệt FID-001 v0.2.

Tuy nhiên, bản hiện tại có một số tiêu chí có thể tạo ra kết luận PASS mạnh hơn bằng chứng thực tế. Có 6 điểm cần sửa trước khi chạy chính thức. Trong đó, 4 điểm là P0 vì ảnh hưởng trực tiếp đến tính hợp lệ của kết luận.
1. Sáu vấn đề P0 cần sửa
P0-1 — CONFIRMED_CLEAN = còn lại là định nghĩa không an toàn
Đây là lỗi nghiêm trọng nhất trong Phần B.

Hiện tại:
- DEFECT_PRESENT: có box.
- UNKNOWN_OR_UNOBSERVABLE: nằm trong khoảng theo dõi của một vết mà không có box.
- CONFIRMED_CLEAN: tất cả trường hợp còn lại.
Suy luận “không có box và không nằm trong khoảng theo dõi đã biết ⇒ sạch” không được dữ liệu hiện tại bảo đảm.

Một khung không có box có thể là:
- Không có lỗi.
- Có lỗi nhưng chuyên gia chưa đánh dấu.
- Không đủ rõ để quan sát.
- Nằm trong khoảng giữa hai lần quan sát mà chưa xác định được trạng thái.
- Có lỗi ngoài vùng hoặc ngoài phạm vi annotation.
R36 đã cho thấy có 6/494 cặp nhóm-video có khoảng hở; 39 khung trong khoảng hở, trong đó 32 khung đang được đánh dấu clean. Đây chính là bằng chứng cho thấy trạng thái clean không thể suy ra chỉ từ việc thiếu box.

Sửa đề xuất: tách điều kiện quan sát được khỏi điều kiện không có box.
Trạng thái	Điều kiện cần
DEFECT_PRESENT	Có ít nhất một box hợp lệ trong khung
UNKNOWN_OR_UNOBSERVABLE	Có bằng chứng về khoảng hở, vùng không quan sát được, hoặc không đủ căn cứ xác nhận sạch
CONFIRMED_CLEAN	Không có box, nằm ngoài các khoảng không xác định, và có căn cứ xác nhận khả năng quan sát/đánh giá sạch

Không được định nghĩa CONFIRMED_CLEAN bằng phép phủ định của hai trạng thái còn lại.

Cần thêm trường nguồn gốc cho trạng thái sạch: ai xác nhận, theo quy tắc nào, và xác nhận ở cấp khung hay đoạn video. Nếu chưa có xác nhận, trạng thái phải là UNKNOWN_OR_UNOBSERVABLE, không phải clean.

Hệ quả: T5 hiện tại chưa đủ để chứng minh K1/K2/K3 không đưa khung không xác định vào tập âm. Phải sửa định nghĩa trước khi chạy.
P0-2 — T5 đặt điều kiện “0 khung sạch kề vai khác” nhưng chưa định nghĩa đúng đối tượng cần chặn
Kế hoạch đo:
% khung sạch kề (≤ 0,5 s, cùng video) vùng chấm vai khác.

Tôi hiểu ý định là ngăn một khung sạch ở train nằm sát vùng được chấm ở fold khác. Nhưng tiêu chí hiện chưa xác định:
1. “Kề” tính từ khung sạch đến box, đến nhóm lỗi, hay đến toàn bộ đoạn video có vai khác?
2. Có tính cả khung thuộc cùng một cụm nhưng không có box không?
3. Nếu một khung sạch nằm sát hai nhóm lỗi khác nhau thì xử lý thế nào?
4. Nếu hai vùng chấm khác vai cách nhau dưới 0,5 giây nhưng không cùng một defect thì có cần loại toàn bộ khung sạch ở giữa không?
Nếu không định nghĩa rõ, cùng một dữ liệu có thể cho kết quả khác nhau tùy cách viết code.

Sửa đề xuất: tạo một khái niệm riêng là CLEAN_TO_SCORED_EXPOSURE, tính theo thời gian giữa khung sạch và vùng chấm thuộc vai khác. Báo cáo ít nhất:
- Số khung sạch có exposure.
- Số cặp khung sạch–vùng chấm.
- Khoảng cách thời gian nhỏ nhất, trung vị, p95.
- Số exposure theo video, fold, lớp và trạng thái khung sạch.
Tách hai câu hỏi:
- T5a: Có khung UNKNOWN_OR_UNOBSERVABLE nào lọt vào tập âm không? Mục tiêu 0.
- T5b: Còn bao nhiêu khung sạch bị phơi nhiễm gần vùng chấm khác vai? Đo theo ngưỡng thời gian; không nên gộp thành một điều kiện 0 duy nhất trước khi biết phân bố.
Lưu ý: ngưỡng 0,5 giây đang được dùng cho T5 và Phần C. Không nên mặc nhiên coi đó là một ngưỡng có ý nghĩa vật lý nếu chưa xác định frame rate/timestamp thực tế.
P0-3 — T6 chọn buffer tạm ±0,5 giây nhưng chưa có tiêu chí định lượng phần leakage còn lại
Quy tắc hiện tại:
- Mặc định ±0,5 giây.
- Nếu lớp nào mất hơn 25% nhóm train ở một fold thì giảm về ±0,3 giây.
- Nếu vẫn vượt thì INCONCLUSIVE.
Điểm yếu: quy tắc này chỉ xét chi phí mất dữ liệu, chưa xét mức giảm phơi nhiễm.

Ví dụ, ±0,5 giây có thể làm mất nhiều khung train nhưng vẫn còn nhiều khung kề vùng chấm. Ngược lại, ±0,3 giây có thể giữ nhiều dữ liệu hơn nhưng mức exposure còn lại chưa biết.

Vì vậy, kết luận “±0,5 giây là cỡ tạm” hiện có nguy cơ là quyết định theo quy ước, không phải quyết định dựa trên kết quả EXP.

Sửa đề xuất: với từng ngưỡng, bắt buộc báo cáo hai trục:
Trục	Chỉ số
Leakage còn lại	% ảnh chấm còn khung kề ở train; số cặp exposure; phân bố khoảng cách
Chi phí buffer	Ảnh, box, nhóm và nhóm-lớp bị loại; tỷ lệ mất theo fold và lớp

Cỡ tạm phải được chọn từ đường đánh đổi này. Quy tắc 25% chỉ nên là giới hạn cảnh báo chi phí, không phải lý do tự động giảm buffer.

Tôi cũng phản biện giả định “khung gốc / 30” nếu chưa xác nhận toàn bộ video có frame rate cố định 30 fps. Hai video 30 fps được ghi nhận trong R06 không chứng minh cả 18 video đều có cùng tốc độ khung hình.

Ưu tiên dùng timestamp thực tế. Chỉ quy đổi frame gốc / 30 khi metadata xác nhận frame rate tương ứng.

Kết luận: T6 có thể đưa ra một cỡ buffer tạm, nhưng không được gọi là buffer đã đủ để chặn leakage. Cần ghi rõ residual exposure còn lại.
P0-4 — Phần D lấy mẫu 30 cặp để xem tay không đủ cơ sở cho tiêu chí T7 = 0
Đây là mâu thuẫn giữa phương pháp kiểm tra và tiêu chí đạt.

T7 yêu cầu:
0 cặp khác vai thuộc loại trùng / nén lại / cắt khác sau xem tay.

Nhưng nếu số cặp nghi ngờ vượt 30, kế hoạch chỉ xem 30 cặp mỗi loại. Như vậy, phần chưa xem vẫn có thể chứa near-duplicate khác vai.

Không thể dùng kết quả “0 trong mẫu 30” để kết luận “0 trên toàn bộ tập”.

Sửa đề xuất:
- Chạy thuật toán tìm ứng viên trên toàn bộ cặp khác vai.
- Phân loại tự động các cặp có bằng chứng đủ mạnh.
- Xem tay toàn bộ cặp có khả năng là trùng/nén/cắt khác.
- Nếu số lượng quá lớn, không được kết luận T7 PASS chỉ bằng mẫu 30. Kết quả phải là INCONCLUSIVE hoặc phải có một quy trình phân loại được kiểm chứng với tỷ lệ bỏ sót định lượng.
Mẫu 30 có thể dùng để khảo sát chất lượng detector hoặc báo cáo minh hoạ, không thể dùng làm bằng chứng duy nhất cho yêu cầu 0 near-duplicate.

Ngoài ra, pHash ≤ 6 chỉ là bộ sinh ứng viên. Cần đánh giá khả năng bỏ sót khi:
- Crop thay đổi nhiều.
- Vùng cáp bị dịch chuyển.
- Ảnh bị nén hoặc đổi kích thước.
- Hai ảnh có nội dung gần giống nhưng khác góc nhìn.
Không nên mặc định rằng pHash vùng cáp ≤ 6 sẽ tìm được tất cả cặp cần kiểm.

2. Phần A — Phân tầng S1 và S2: hợp lý nhưng D chưa đủ tốt
Tôi đồng ý với việc chỉ so S1 và S2, không mở lại A/C.
- S1: best-of-1.000 theo cách EXP-010.
- S2: iterative stratification trên cụm.
- Cặp nhóm-lớp là mục tiêu chính.
- Số nhóm và cáp là mục tiêu phụ.
- Mức và lượt chỉ báo cáo, không ép cân bằng.
Tuy nhiên, công thức:
\[
D = \sum_{\text{lớp}}(\max_{\text{fold}}-\min_{\text{fold}})
+0.5\sum_{\text{cáp}}(\max_{\text{fold}}-\min_{\text{fold}})
\]

có 3 vấn đề.

Thứ nhất: chưa chuẩn hoá thang đo.

Số cặp nhóm-lớp và số nhóm theo cáp có thể có quy mô rất khác nhau. Hệ số 0,5 không tự động chứng minh rằng cáp có trọng số bằng một nửa lớp.

Thứ hai: thiếu thành phần số nhóm tổng thể mỗi fold.

Phần mô tả nói số nhóm là mục tiêu phụ, nhưng D hiện chỉ có số nhóm theo cáp. Hai phép chia có thể có chênh lệch tổng số nhóm/fold mà D không phản ánh đầy đủ.

Thứ ba: min–max không phản ánh đầy đủ độ lệch.

Hai phép chia có cùng khoảng max–min vẫn có thể có phân bố khác nhau ở các fold. Ví dụ, một fold có thể chứa phần lớn nhóm của một lớp, trong khi các fold còn lại gần bằng nhau.

Sửa đề xuất:
- Giữ D hiện tại như một chỉ số đơn giản để so với EXP-010.
- Bổ sung bảng phân bố thực tế fold × lớp, fold × cáp, tổng số nhóm/fold.
- Báo cáo thêm độ lệch so với mục tiêu 1/5 của từng lớp và từng cáp.
- Không để một điểm D duy nhất thay thế bảng phân bố.
Nếu vẫn dùng D làm tiêu chí chọn thuật toán, cần ghi rõ vì sao trọng số 0,5 hợp lý và cố định nó trước khi chạy.
T3 — ≥3 nhóm mỗi lớp mỗi fold cần kiểm tra tính khả thi trước
Đây là tiêu chí cứng, nhưng có lớp rất ít nhóm:
- Bent strand: 15 nhóm.
- Welded strand: 17 nhóm.
Với bent strand, yêu cầu ≥3 nhóm ở cả 5 fold đồng nghĩa phải phân bố chính xác 3 nhóm/fold, không còn dư địa cho mất nhóm.

Đây là ràng buộc rất chặt. Nó có thể làm S1 hoặc S2 không khả thi khi đồng thời phải giữ nguyên các cụm chia sẻ frame và các nhóm đa lớp.

Tôi không đề nghị hạ ngưỡng ngay. Tôi đề nghị thêm một bước kiểm tra tính khả thi toán học trước khi chạy lựa chọn thuật toán:
- Số nhóm độc lập có từng lớp.
- Số nhóm-lớp.
- Số nhóm đa lớp.
- Số cụm chứa nhóm của lớp hiếm.
- Những ràng buộc nào có thể xung đột.
Nếu T3 không đạt, phải ghi rõ là không khả thi dưới ràng buộc hiện tại, không được âm thầm đổi seed hoặc nới điều kiện để lấy PASS.
Seed và phép so sánh
Cần ghi chính xác danh sách 20 seed, cách tạo 3 seed phụ 1, 2, 3, và xác định 3 seed phụ có trùng trong 20 seed hay không.

Tôi đồng ý không chọn seed đẹp nhất. Nhưng T4 nên báo cáo:
- D trung bình.
- D trung vị.
- D lớn nhất.
- Số seed mà S2 tốt hơn S1.
- Mức chênh lệch tương đối theo từng seed.
Nếu chênh lệch trung bình dưới 5%, giữ S1 là quyết định hợp lý vì đơn giản hơn. Nhưng cần xác định trước cách tính phần trăm khi D của S1 bằng 0.
3. Phần B — K1/K2/K3: cần phân biệt phương pháp gán vai và phương pháp chọn khung
Ba phương án đang được so:
- K1: gán theo vết gần nhất.
- K2: gán theo đoạn sạch liền nhau.
- K3: kho âm riêng theo video.
Đây là ba chiến lược khác nhau, nhưng chưa chắc chúng đang giải cùng một bài toán.
K1 — Gán theo vết gần nhất
Rủi ro là một khung sạch có thể gần nhiều vết thuộc các nhóm khác nhau, hoặc hai vết gần nhất thuộc hai fold khác nhau.

Cần định nghĩa:
- Khoảng cách đến vết tính theo timestamp hay frame index?
- Nếu gần hai vết bằng nhau thì xử lý thế nào?
- Nếu hai vết ở hai vai khác nhau thì khung sạch có bị loại không?
- Nếu một khung nằm trong khoảng hở của một vết nhưng gần một vết khác thì trạng thái nào ưu tiên?
Không nên gán khung sạch vào fold chỉ vì nó gần nhất với một nhóm.
K2 — Đoạn sạch liền nhau
Đây có vẻ là phương án có cơ sở tốt hơn để tránh phân mảnh đoạn video. Tuy nhiên, câu:
đoạn nằm giữa 2 vai → cắt theo luật ở config.yaml

chưa đủ đặc tả. Cần xác định đoạn video được chia theo:
- Ranh giới thời gian của vùng chấm.
- Ranh giới cụm.
- Ranh giới fold.
- Hay một tổ hợp các điều kiện trên.
Đặc biệt, nếu một đoạn sạch nằm giữa hai vùng chấm thuộc hai fold khác nhau, phải nói rõ đoạn đó:
- Bị loại khỏi cả hai vai;
- Được giữ trong một kho âm riêng;
- Hay được gán theo một quy tắc độc lập với fold.
K3 — Kho âm riêng theo video
Đây là phương án cần làm rõ nhất về mục đích sử dụng.

Nếu kho âm riêng chỉ dùng làm tập train, nó không phải là một phần của phép đánh giá 5-fold theo cùng cách với K1/K2. Nếu kho âm được đưa vào nhiều fold, nguy cơ chia sẻ cùng một đoạn video giữa train và eval vẫn tồn tại.

Sửa đề xuất: với mỗi K, phải xuất ra bảng vai trò cuối cùng ở cấp image_id, video_id, timestamp, source_group, fold, clean_status, assignment_reason.

Đặc biệt, K3 cần khai báo rõ kho âm:
- Chỉ dùng train hay có dùng eval?
- Có được chia sẻ giữa các fold không?
- Có phải cùng một video chứa vùng chấm ở fold khác không?
- Có áp dụng buffer không?
Không nên chọn K chỉ dựa vào số lượng khung sạch giữ lại. Ưu tiên tính đúng đắn của trạng thái sạch và mức phơi nhiễm; số lượng khung giữ lại là tiêu chí sau.
4. Phần C — Buffer: đơn vị thời gian phải nhất quán với dữ liệu thực tế
Tôi đồng ý so sánh các ngưỡng:
- 0 giây.
- ±0,1 giây.
- ±0,3 giây.
- ±0,5 giây.
Và dùng ±1, ±3, ±5 ảnh như đối chiếu phụ.

Nhưng cần làm rõ 3 điểm:
1. Thời gian phải được tính theo timestamp hoặc frame rate đã xác minh. Không được mặc định 30 fps cho toàn bộ Hydro chỉ vì có hai video 30 fps.
2. Buffer phải áp dụng nhất quán ở hai phía của vùng chấm. Cần ghi rõ cách xử lý biên đầu/cuối video và vùng chấm gần nhau.
3. Báo cáo mất dữ liệu theo đơn vị nhóm-lớp, không chỉ nhóm. Một nhóm đa lớp bị mất có thể làm mất đại diện của nhiều lớp; số nhóm bị mất không phản ánh hết chi phí.
Tôi đề nghị bảng kết quả mỗi ngưỡng có các cột:
Chỉ số	Mục đích
Ảnh train bị loại	Chi phí dữ liệu
Box train bị loại	Chi phí annotation
Nhóm bị mất	Chi phí ở cấp nhóm
Cặp nhóm-lớp bị mất	Chi phí đại diện lớp
Nhóm còn lại/lớp/fold	Kiểm tra mất cân bằng
Exposure còn lại	Hiệu quả giảm leakage
Video/fold bị ảnh hưởng	Phát hiện tập trung chi phí

Một điểm cần tránh: không được dùng “số box mất” như đại diện chính cho chi phí, vì các nhóm có số box/frame khác nhau rất nhiều.
5. Phần D — Near-duplicate: vùng cáp đúng, nhưng phải kiểm cả chất lượng ROI
Việc không dùng pHash toàn khung là đúng với bài học RPT-007: nền kim loại/rack có thể tạo false positive.

Tuy nhiên, dùng vùng cáp của EXP-000 cũng có một giả định cần kiểm chứng: vùng cáp phải được định vị đúng và đủ ổn định trên tất cả ảnh.

EXP-000 đã cho thấy một số phép đo vùng cáp ở LineVue không đáng tin; dù Hydro tốt hơn, vẫn cần chứng minh ROI Hydro không bị lệch ở:
- Ảnh khác pass.
- Ảnh khác cable/side.
- Ảnh bị crop hoặc thay đổi kích thước.
- Ảnh có băng dán/dải xanh.
Sửa đề xuất:
- Lưu ROI và chất lượng ROI cho từng ảnh.
- Ảnh ROI không hợp lệ phải được đánh dấu ROI_UNRELIABLE, không được coi là đã kiểm near-duplicate.
- Báo cáo số cặp ứng viên pHash theo từng ngưỡng, không chỉ ≤6.
- Với cặp nghi ngờ, lưu cả ảnh gốc, ROI, ảnh căn chỉnh và SSIM.
- Tách rõ NEAR_DUPLICATE_CONFIRMED, SAME_VIDEO_ADJACENT, SIMILAR_BUT_NOT_DUPLICATE, UNRESOLVED.
Một điểm về số liệu: kế hoạch nói toàn bộ 4.798 ảnh; RPT-007 có chỗ ghi 4.806 file khi nói exact duplicate. Cần đối chiếu inventory, không được dùng lẫn số file và số frame. T1 phải ghi rõ 4.798 là số ảnh hợp lệ theo manifest nào; 4.806 là số file ở inventory nào, nếu con số đó vẫn còn hiệu lực.
6. Phần E — Dải xanh: 60 ảnh không đủ chứng minh 0 ảnh lộ băng
Tôi đồng ý dò dải màu trên toàn bộ ảnh và báo cáo:
- Có/không.
- Chiều cao.
- Ảnh lệch.
- Box chồng dải.
Nhưng tiêu chí:
100% ảnh có dải · 0/60 ảnh lộ băng.

không chứng minh được rằng không có ảnh nào trong 4.798 ảnh lộ băng.

Nếu 0/60 ảnh được chọn ngẫu nhiên có băng lộ, điều đó vẫn không loại trừ tỷ lệ ảnh lộ băng nhỏ nhưng có ý nghĩa. Đặc biệt, băng có thể tập trung ở một video, pass hoặc side cụ thể.

Sửa đề xuất:
- Dò tự động trên 100% ảnh.
- Chia tầng kiểm tra tay theo video, cable, side, pass và trạng thái box.
- Ưu tiên các ảnh có dấu hiệu dải xanh không ổn định, box chồng dải, hoặc vùng sát dải có cấu trúc bất thường.
- Lưu danh sách ảnh được kiểm tra, lý do chọn, người xem và kết quả.
- Nếu vẫn chỉ xem 60 ảnh, kết luận phải là “không phát hiện trong mẫu đã xem”, không phải “đã xác nhận toàn bộ ảnh không lộ băng”.
Ngoài ra, cần phân biệt:
- Dải xanh có mặt trong ảnh.
- Dải xanh che băng dán.
- Dải xanh có che box lỗi.
- Phần ảnh phía trên dải xanh có đủ thông tin để nhận diện lỗi hay không.
Đây là bốn câu hỏi khác nhau. Việc 100% ảnh có dải xanh không đồng nghĩa với việc dải xanh che đủ băng dán.

Tôi cũng muốn làm rõ vai trò của Claude trong bước xem tay. Nếu Claude là công cụ hỗ trợ xem ảnh, còn Andy là người xác nhận cuối cùng, cần ghi rõ. Không nên gộp “Claude + Andy xác nhận” thành một nguồn xác nhận chuyên gia duy nhất.
7. Phần F — Kiểm toàn vẹn: cần ánh xạ từng kiểm tra tới R01–R04
T2 hiện ghi K1–K3, L06, L07, L12 = 0 vi phạm. Nhưng tên kiểm tra chưa đủ để chứng minh đã chặn hết bốn rủi ro cấu trúc.

Cần có bảng ánh xạ rõ:
Rủi ro	Điều phải chứng minh	Kiểm tra tối thiểu
R01 — cùng vết qua các khung	Một vết không nằm ở nhiều vai	Mọi nhóm/vết có đúng một fold
R02 — cùng vết qua các pass	Các pass của cùng anomaly không bị tách	Cùng anomaly_id không bị chia
R03 — cùng vết qua mặt A/B	Hai mặt của cùng anomaly không bị tách	Mapping cable + anomaly + side
R04 — một ảnh chứa nhiều vết	Ảnh chung không thuộc nhiều vai	Toàn bộ shared-frame component nằm trong một fold

Lưu ý R04: kiểm tra group ID đơn lẻ là chưa đủ. Ảnh chứa nhiều anomaly có thể kết nối các nhóm lại thành một component lớn. Phải kiểm tra tính toàn vẹn của component được tạo từ quan hệ chia sẻ frame.

Tôi đề nghị bổ sung các kiểm tra:
- Mỗi ảnh có đúng một source_video.
- Mỗi ảnh có đúng một vai/fold.
- Mỗi shared-frame component có đúng một fold.
- Mỗi anomaly ID không vượt qua fold.
- Mỗi nhóm có đầy đủ mapping cable/side/pass.
- Mỗi ảnh sạch có trạng thái hợp lệ và lý do gán.
- Không có ảnh thiếu provenance được âm thầm bỏ khỏi kiểm tra.
R07 = NOT_AVAILABLE phải xuất hiện trong báo cáo giới hạn. Nó không được biến thành PASS chỉ vì không có dữ liệu kiểm tra.

Một điểm nữa: T2 yêu cầu kiểm trên phép chia ứng viên và cả 20 seed, nhưng phần đầu có thêm 3 seed phụ. Phải nói rõ T2 áp dụng cho 20 seed hay toàn bộ 23 seed. Tôi nghiêng về kiểm toàn vẹn trên tất cả phép chia được tạo, kể cả seed phụ, để tránh một đường chạy phụ tạo ra kết quả không an toàn.

8. Những điểm nên giữ nguyên
Tôi không đề nghị mở rộng phạm vi EXP. Các lựa chọn sau đây là đúng và nên giữ:
- Không so phương án A/C.
- Không dùng model.
- Không làm LineVue trong EXP này.
- Không sửa dữ liệu tự động.
- Không chọn seed đẹp nhất.
- Không dùng mức/lượt làm mục tiêu cân bằng chính.
- Không chọn buffer cuối cùng khi chưa có model theo QĐ 26(3).
- Không gọi kết quả là LEAK_FREE.
- Lưu manifest trước, báo vi phạm, ghi quyết định, tạo manifest sau và kiểm lại.
- R07 phải được công khai là chưa có dữ liệu.
- T8 không chặn phép chia nhưng phải chuyển sang FID-003 trước lần train đầu nếu không đạt.
Một điểm cần giữ rất chặt: NOT_APPLICABLE, NOT_AVAILABLE, INCONCLUSIVE và PASS phải là các trạng thái khác nhau. Không được dùng NOT_AVAILABLE để làm giảm mẫu số của một tiêu chí rồi tuyên bố PASS.
9. Đề nghị sửa cấu trúc FID-001 v0.2 thành 8 phần
Để FID-001 v0.2 đủ làm căn cứ cho ALN-028, tôi đề nghị giữ nguyên phạm vi nhưng tổ chức lại thành 8 phần dưới đây. Mục đích là làm cho mỗi quyết định có đầu vào, phép kiểm và đầu ra độc lập.
Phần	Nội dung cần có	Đầu ra bắt buộc
1	Scope, nguồn dữ liệu và inventory	Manifest nguồn, số ảnh/file, hash, video, cable/side/pass, timestamp, giới hạn dữ liệu
2	Đơn vị độc lập và cấu trúc nhóm	Mapping ảnh → anomaly → group-class → shared-frame cluster; kiểm tra quan hệ nhiều-nhiều
3	Thuật toán phân tầng S1/S2	Đặc tả thuật toán, seed cố định, config, D và bảng phân bố fold × lớp/cáp/tổng nhóm
4	Trạng thái khung sạch và gán vai K1/K2/K3	Định nghĩa ba trạng thái, căn cứ xác nhận, assignment reason, số khung mỗi vai
5	Phân tích buffer R05	Bảng leakage còn lại ↔ dữ liệu mất theo từng ngưỡng; cỡ tạm và giới hạn
6	Near-duplicate R08 và dải xanh R14	Báo cáo pHash/SSIM, danh sách cặp chưa giải quyết, ROI quality, kết quả dò dải và kiểm tay
7	Kiểm toàn vẹn và nguồn gốc	Bảng kiểm R01–R04, R07, R08, L06/L07/L12/L13; manifest ứng viên và guard report
8	Kết luận, giới hạn và điều kiện ALN-028	PASS/FAIL/INCONCLUSIVE theo từng tiêu chí; danh sách quyết định cần Andy duyệt; không tự khoá split

Tôi đề nghị bổ sung một nguyên tắc xuyên suốt:
Mọi phép đo phải có input_manifest_sha256, config_sha256, code_version, timestamp và evidence_path. Mọi kết quả xem tay phải có danh sách đối tượng được xem, người xác nhận và kết quả phân loại.

10. Sửa tiêu chí đạt — đề nghị cụ thể
Tôi không đề nghị thay đổi toàn bộ ngưỡng đã chốt. Chỉ nên điều chỉnh những tiêu chí hiện có nguy cơ tạo PASS giả.
Tiêu chí	Đề nghị
T1 — đối chiếu số liệu	Giữ 6/6, nhưng ghi rõ inventory và đơn vị đếm
T2 — toàn vẹn	Giữ 0 vi phạm; bổ sung kiểm tra riêng R01–R04 và áp dụng cho mọi seed đã chạy
T3 — đủ lớp	Giữ ≥3 nhóm/lớp/fold; thêm kiểm tra khả thi trước khi sinh phép chia
T4 — chọn thuật toán	Giữ luật 25%; phải báo cả exposure còn lại và chi phí
T7 — near-duplicate	Không PASS nếu chỉ xem mẫu 30; toàn bộ ứng viên nghi ngờ phải được giải quyết hoặc kết luận INCONCLUSIVE
T8 — dải xanh	Giữ dò tự động 100%; 60 ảnh chỉ là mẫu kiểm tay, không chứng minh 0/4.798 ảnh lộ băng

Tôi đề nghị thêm một điều kiện chung: không được tuyên bố cả lượt PASS nếu còn cặp near-duplicate chưa giải quyết, ảnh không có provenance, hoặc trạng thái clean chưa đủ căn cứ.

Đối với R07, kết luận của lượt có thể vẫn là PASS theo phạm vi đã kiểm, nhưng phải ghi rõ NOT_AVAILABLE và không được diễn giải rằng đã chứng minh không có leakage từ các vùng lỗi vật lý khác nhau.
11. Các hình bắt buộc: giữ danh sách, nhưng bổ sung một số hình
Danh sách hình hiện tại nhìn chung đúng. Tôi đề nghị bổ sung:
1. Sơ đồ liên kết dữ liệu: ảnh → video → anomaly → group-class → shared-frame cluster → fold. Hình này giúp phát hiện việc một ảnh nối nhiều anomaly.
2. Bản đồ trạng thái khung sạch theo timeline: hiển thị DEFECT_PRESENT, UNKNOWN_OR_UNOBSERVABLE, CONFIRMED_CLEAN, vai/fold và vùng buffer.
3. Đường đánh đổi buffer: trục X là buffer; trục Y trái là exposure còn lại; trục Y phải là nhóm-lớp/box/ảnh bị mất. Phải hiển thị riêng từng lớp.
4. Near-duplicate audit grid: ảnh gốc, ROI, ảnh căn chỉnh, pHash distance, SSIM và kết luận xem tay. Cần thể hiện cả cặp đã loại trừ và cặp chưa giải quyết.
5. Dải xanh theo video/pass: ảnh đại diện, chiều cao dải, tỷ lệ box chồng dải, các ảnh ngoại lệ.
Các hình này không chỉ để minh hoạ báo cáo. Chúng phải truy ngược được về ID trong manifest.
12. Những việc phải hoàn thành trước khi chạy chính thức
Tôi sẽ không yêu cầu thêm một EXP mới. Chỉ cần sửa và kiểm tra bản kế hoạch hiện tại theo danh sách sau:
- [ ] Sửa định nghĩa CONFIRMED_CLEAN; không dùng “còn lại”.
- [ ] Định nghĩa chính xác CLEAN_TO_SCORED_EXPOSURE.
- [ ] Chốt cách dùng timestamp/frame rate cho buffer.
- [ ] Bổ sung chỉ số leakage còn lại vào T6.
- [ ] Không dùng mẫu 30 cặp để tuyên bố T7 = 0 trên toàn bộ tập.
- [ ] Kiểm tra chất lượng ROI trước khi kết luận đã kiểm near-duplicate.
- [ ] Bổ sung điều kiện khả thi cho T3.
- [ ] Đặc tả seed chính, 20 seed và 3 seed phụ.
- [ ] Ánh xạ R01–R04 tới từng kiểm tra cụ thể.
- [ ] Đối chiếu chênh lệch inventory 4.798 ảnh và 4.806 file.
- [ ] Làm rõ vai trò Claude và Andy trong xác nhận R14.
- [ ] Chốt đầu ra NOT_AVAILABLE cho R07 và danh sách giới hạn còn lại.

13. Kết luận tư vấn
Giữ phạm vi EXP
 Chưa duyệt chạy chính thức


Tôi đồng ý với hướng làm và không thấy cần mở rộng sang các rủi ro ngoài R01–R08, R14, R36–R37 trong lượt này.

Nhưng có ba kết luận không được phép đưa ra quá mức bằng chứng:
1. Không có box không đồng nghĩa với clean. Đây là điều kiện nền tảng của tập âm.
2. Không phát hiện near-duplicate trong mẫu không đồng nghĩa không có near-duplicate khác vai. Đây là điều kiện nền tảng của T7.
3. Buffer lớn không tự động có nghĩa leakage thấp. Phải đo đồng thời exposure còn lại và dữ liệu bị mất.
Tôi đề nghị giữ quy trình quyết định như sau:
1. Sửa kế hoạch EXP và config
   
   Chốt lại định nghĩa clean, exposure, buffer, near-duplicate và seed.
2. Chạy thử khô --limit-groups 20
   
   Kiểm tra code, schema, mapping, hình và manifest; không dùng kết quả thử khô để tuyên bố PASS.
3. Chạy EXP chính thức
   
   Giữ manifest bất biến, lưu kết quả từng phần và không sửa dữ liệu tự động.
4. Đánh giá từng tiêu chí
   
   Tách PASS, FAIL, INCONCLUSIVE và NOT_AVAILABLE; công khai residual risks.
5. Andy duyệt FID-001 v0.2
   
   Chỉ sau đó mới đưa phép chia ứng viên qua ALN-028 để khoá.
Quyết định cuối của tôi: kế hoạch đạt mức đủ tốt về hướng tiếp cận, nhưng chưa đạt mức đặc tả đủ chặt để chạy chính thức và tin vào kết quả PASS. Bốn sửa đổi quan trọng nhất là P0-1 đến P0-4. Nếu xử lý đủ bốn điểm này và các kiểm tra toàn vẹn được ánh xạ rõ, tôi sẽ ủng hộ chạy EXP chính thức mà không cần mở rộng phạm vi.

Một giới hạn cần ghi rõ trong RPT-007: kể cả khi EXP đạt, kết quả chỉ chứng minh các loại leakage đã được kiểm tra trong phạm vi và chất lượng bằng chứng tương ứng; không chứng minh Hydro hoàn toàn độc lập về mặt vật lý, không loại trừ exposure từ pretraining, và không thay thế đánh giá bằng model ở Bước 2.