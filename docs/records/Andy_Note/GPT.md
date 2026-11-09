Hai kết quả này làm rõ hướng kỹ thuật tiếp theo của AutoLine:

EXP-059 cho thấy gộp hai sửa an toàn có tín hiệu giảm thao tác, nhưng chưa đủ bằng chứng để thay đổi pipeline. EXP-060 cho thấy phần lớn vết GPT cứu được không phải do RF hoàn toàn không phát hiện, mà do RF phát hiện đúng vị trí nhưng chấm điểm quá thấp.

Vì vậy, tôi đồng ý với hướng ưu tiên chuyển từ “bỏ box GPT rác” sang cải thiện khả năng giữ và xếp hạng box RF điểm thấp, trước hết ở lớp crushed. Tuy nhiên, cần phân biệt hai việc: giữ box RF yếu khi GPT đồng thuận là một thay đổi hậu xử lý; ngưỡng riêng theo lớp là một thay đổi quyết định điểm. Chưa nên gộp cả hai vào một thử nghiệm mà không có ablation riêng.
1. Đọc kết quả cùng nhau
Phát hiện	Ý nghĩa	Mức độ tin cậy
EXP-059 giảm khoảng 0,17 thao tác/ảnh ở pilot và 0,20 ở Q4	Hai sửa hậu xử lý có tín hiệu lợi ích nhất quán	Chưa đủ bằng chứng thống kê
Q4 không mất vết theo cả IoU và tâm	Tín hiệu an toàn đáng chú ý	Tốt trong Q4 đã kiểm tra, chưa chứng minh trên video độc lập
15/18 vết chỉ GPT bắt có box RF ôm đúng vết nhưng điểm dưới 0,30	RF có khả năng định vị, vấn đề chủ yếu nằm ở điểm số và thứ hạng	Bằng chứng chẩn đoán khá rõ
11/18 vết là crushed	Có thể tồn tại vấn đề riêng của lớp này	Giả thuyết về nhãn cũ cần xác minh
6–8 box gộp nhầm nhiều vết xuất hiện ở mọi nhánh	Rủi ro gộp nhầm chưa được giải quyết	Cần xây dựng thước đo và điều tra riêng

EXP-060 chia 18 vết thành 12 vết RF thấy yếu, 3 vết RF thấy ở mức trung bình và 3 vết RF không thấy. Các box RF yếu có IoU với vết khoảng 0,3–0,8 nhưng điểm chỉ 0,01–0,09. Đây là căn cứ để ưu tiên nghiên cứu cách giữ box điểm thấp, thay vì lập tức đầu tư thêm dữ liệu hoặc tăng độ phân giải. README(20261109-124102).md

2. Tôi đề xuất ba hướng, theo thứ tự ưu tiên
Hướng A — Giữ RF yếu khi GPT đồng thuận tại cùng vị trí.

Đây là hướng nên thử đầu tiên vì có bằng chứng trực tiếp từ EXP-060 và không cần huấn luyện lại:
- Giữ box RF điểm thấp, ví dụ từ 0,01 đến dưới 0,10, nếu có box GPT hỗ trợ cùng vị trí.
- Dùng điều kiện giao nhau đã định nghĩa trước, chẳng hạn IoU ≥ 0,10.
- Không giữ tất cả box RF điểm thấp trên toàn ảnh; chỉ giữ những box có bằng chứng đồng thuận.
- Theo dõi riêng các trường hợp GPT và RF cùng định vị đúng một vết, nhưng hình học box khác nhau.
G2a trong EXP-055 đã có tín hiệu giảm khoảng 0,20 thao tác/ảnh trên pilot, nhưng chưa được chấm Q4. Vì vậy, đây là ứng viên cần kiểm chứng, chưa phải giải pháp đã đạt.

Hướng B — Kiểm tra ngưỡng riêng cho crushed.

Không nên đơn giản hạ ngưỡng RF cho tất cả các lớp. Thay vào đó:
- Thống kê phân bố điểm RF của từng lớp trên các box đúng và box rác.
- Tính riêng recall và false positive khi thay đổi ngưỡng crushed.
- Kiểm tra các trường hợp crushed bị dự đoán thành long scratch hoặc lớp khác.
- So sánh với các lớp deposit và long scratch để tránh lợi ích giả do chỉ tăng số box.
Đặc biệt, giả thuyết p23 học nhãn crushed cũ trước khi QĐ138 chuyển 20 box sang long scratch là đáng kiểm tra, nhưng EXP-060 chưa chứng minh đây là nguyên nhân gây điểm thấp. Cần kiểm tra lịch sử nhãn và dự đoán từng box trước khi quyết định sửa nhãn hoặc huấn luyện lại.

Hướng C — Xác định phần RF thực sự không phát hiện.

Chỉ 3/18 vết không có box RF nào có tâm trong vết. Nhóm này cần được tách riêng, vì giải pháp giữ box yếu không giúp được chúng. Cần xem chúng có chung đặc điểm về loại vết, chất lượng ảnh, vị trí trên cáp hay video không. Chưa có đủ bằng chứng để kết luận cần thêm dữ liệu.
3. Thiết kế thử nghiệm tiếp theo
Tôi đề xuất một thử nghiệm CPU offline mới, tạm gọi là EXP-061 — Khôi phục recall từ RF điểm thấp.
Nhánh	Quy tắc	Câu hỏi cần trả lời
B0	Pipeline hiện hành	Mốc so sánh
B1	Cấu hình gộp EXP-059	Lợi ích nền của hai sửa an toàn
B2	B1 + giữ RF yếu khi GPT đồng thuận	Có phục hồi được các vết G1 bỏ mất không?
B3	B1 + ngưỡng riêng cho crushed	Có cải thiện recall lớp crushed không?
B4	B1 + cả hai hướng A và B	Hai giải pháp có bổ trợ hay gây tăng box rác?

Các nhánh phải giữ nguyên dữ liệu, checkpoint, cách tính điểm và quy tắc matching. Nếu chỉ có thể dùng lại dự đoán đã lưu thì phải ghi rõ phạm vi dự đoán nào đủ điều kiện cho từng nhánh.
Tiêu chí cần khóa trước khi chạy
1. Thao tác/ảnh, tách ảnh good và ảnh lỗi.
2. P/R/F1 @IoU 0,3; P/R @IoU 0,5; recall tâm.
3. Recall riêng cho crushed, long scratch, deposit.
4. Số vết chỉ GPT bắt được nhưng được RF khôi phục.
5. Số box rác được thêm vào.
6. Số trường hợp một box phủ tâm của từ hai vết trở lên; phân biệt gộp nhầm hai vết khác nhau với box rộng nhưng vẫn hợp lý.
7. Số vết mất và lý do mất qua từng stage: gate, top-7, U2, merge.
Không chọn nhánh chỉ dựa vào thao tác/ảnh. Cần có giới hạn recall và false merge được khóa trước. Q4 đã được xem nhiều lần nên chỉ dùng làm tập chẩn đoán; xác nhận cuối cùng vẫn cần video độc lập có GT box.
4. Quyết định tôi khuyến nghị
- Giữ cấu hình EXP-059 làm ứng viên thử nghiệm, chưa đưa vào production.
- Ưu tiên B2: giữ RF yếu khi GPT đồng thuận.
- Chạy B3 như một ablation riêng để kiểm tra vấn đề crushed, không thay đổi nhãn trong thử nghiệm này.
- Chưa huấn luyện lại, chưa đổi checkpoint, chưa thay đổi ngưỡng production.
- Đưa false merge thành một chỉ số chính thức, vì hiện tại đây là rủi ro chưa được đo đủ tốt.
Kết luận chiến lược: EXP-060 đã thay đổi cách nhìn về nút thắt của RF-DETR. Vấn đề lớn nhất hiện thấy không phải detector hoàn toàn không nhìn thấy vết, mà là một số vết đã được định vị nhưng điểm quá thấp để vượt qua hậu xử lý. Đây là cơ hội cải thiện recall bằng hậu xử lý trước khi phải đầu tư thêm dữ liệu hoặc GPU.
hợp lý về chiến lược và nên dùng làm hướng thiết kế thử nghiệm tiếp theo, nhưng cần bổ sung một số điều kiện để tránh kết luận quá sớm rằng đã tìm được cách bỏ GPT độc quyền mà không mất recall.

Điểm quan trọng là phải kết hợp ba kết quả: EXP-055 cho biết bỏ GPT độc quyền giảm thao tác nhưng mất recall; EXP-059 cho thấy sửa an toàn có tín hiệu lợi ích nhưng chưa đủ bằng chứng; EXP-060 chỉ ra phần lớn vết bị mất thực ra RF đã định vị được nhưng điểm thấp.
1. Phân tích đề xuất (a): Có dùng S3 làm cấu hình vận hành không?
Tôi đồng ý: chưa đổi cấu hình vận hành.

S3 có tín hiệu tích cực:
Chỉ số	Pilot	Q4
Giảm thao tác/ảnh	0,17	0,20
Recall @0,3	0,546 → 0,540	0,388 → 0,394
Recall tâm	0,737 → 0,730	0,770 → 0,770
Vết mất	1/2 seed	0

Có ba lý do để chưa triển khai:

Thứ nhất, lợi ích chưa đạt tiêu chí thống kê. Khoảng tin cậy của chênh lệch thao tác chạm 0. Vì vậy, không thể khẳng định mức giảm thao tác là lợi ích thực sự thay vì biến động theo video hoặc seed.

Thứ hai, pilot vẫn mất một vết. Dù chỉ xảy ra ở một trong hai seed, đây là tín hiệu cần giải thích. Q4 không mất vết không đủ để xóa bỏ rủi ro này, nhất là Q4 không phải tập độc lập.

Thứ ba, chỉ số gộp nhầm 6–8 box mỗi tập chưa có baseline đủ rõ. Không thể xem nó là an toàn chỉ vì số lượng giống nhau giữa các nhánh. Cần phân biệt:
- Một box rộng nhưng vẫn mô tả đúng một vết.
- Một box phủ tâm của hai vết khác nhau.
- Hai vết riêng biệt bị hợp nhất thành một box, gây mất khả năng chỉnh sửa độc lập.
Do đó, quyết định hợp lý là:

Chưa triển khai
 Giữ S3 làm cấu hình ứng viên và dùng nó làm baseline trong thử nghiệm tiếp theo.
2. Phân tích đề xuất (b): Kết hợp giữ RF yếu và ngưỡng riêng crushed
Tôi đồng ý với giả thuyết chính:
Có thể bỏ phần lớn GPT độc quyền nếu RF được giữ lại khi đã định vị đúng nhưng điểm thấp, đặc biệt với lớp crushed.

Bằng chứng hỗ trợ:
- EXP-055: G1 giảm 0,70 thao tác/ảnh trên pilot và 0,33 trên Q4, nhưng recall tâm pilot giảm 0,079.
- EXP-060: 15/18 vết chỉ GPT bắt có box RF định vị đúng; 12/18 vết có RF score dưới 0,10.
- 11/18 vết thuộc lớp crushed.
- Chỉ 3/18 vết thực sự không có box RF nào.
Điều này gợi ý rằng phần lớn recall có thể phục hồi bằng cách cải thiện việc giữ box RF yếu, thay vì yêu cầu detector phát hiện một vị trí hoàn toàn mới. README(20261109-121948).md
 README(20261109-124102).md


Tuy nhiên, cần phân biệt hai cơ chế:
1. Đồng thuận GPT–RF: RF yếu được giữ vì GPT cũng chỉ vào cùng vị trí.
2. Ngưỡng riêng crushed: RF được giữ theo điểm số và lớp dự đoán, kể cả khi không có GPT hỗ trợ.
Hai cơ chế này có rủi ro khác nhau. Cơ chế thứ nhất phụ thuộc GPT và khả năng hai box giao nhau; cơ chế thứ hai có nguy cơ tăng false positive nếu ngưỡng thấp của crushed giữ lại nhiều box rác.

Vì vậy, không nên chỉ chạy một nhánh kết hợp rồi kết luận không biết lợi ích đến từ đâu.
3. Thiết kế thử nghiệm đề xuất — EXP-061
Tôi đề nghị đặt tên:

ALN-EXP-061 — Khôi phục recall khi loại GPT độc quyền bằng RF yếu và ngưỡng riêng crushed.

Đề xuất thiết kế
 Offline, CPU, 0 USD, không gọi GPT, không train.
Các nhánh thử nghiệm
Nhánh	Quy tắc	Vai trò
B0	Pipeline hiện hành	Đối chứng gốc
B1	S3 — cấu hình gộp EXP-059	Baseline mới
B2	B1 + giữ RF yếu khi GPT đồng thuận	Kiểm tra cơ chế đồng thuận
B3	B1 + ngưỡng riêng crushed	Kiểm tra cơ chế theo lớp
B4	B1 + cả hai cơ chế	Kiểm tra gói giải pháp hoàn chỉnh

Trong đó:

B2 — giữ RF yếu khi GPT đồng thuận
- RF score từ 0,01 đến dưới 0,10.
- Có box GPT cùng vị trí, với điều kiện IoU được khóa trước.
- Box RF được đưa qua các bước hậu xử lý còn lại, không tự động miễn trừ khỏi kiểm tra gộp nhầm.
- Ghi lại từng box được giữ và lý do.
B3 — ngưỡng riêng crushed
- Không tự ý chọn một ngưỡng tối ưu trên Q4.
- Khảo sát đường cong precision–recall trên OOF pilot.
- So sánh ngưỡng crushed với ngưỡng hiện hành.
- Theo dõi cả box crushed đúng và box rác bị dự đoán crushed.
- Kiểm tra ảnh hưởng của các box có lịch sử nhãn thay đổi theo QĐ138.
B4 — kết hợp

B4 là ứng viên chính để đánh giá mục tiêu cuối cùng: giảm thao tác nhờ bỏ GPT độc quyền nhưng vẫn bảo toàn các vết mà GPT từng cứu được.
Quy trình đánh giá
1. Khóa thiết kế
   
   Chốt quy tắc đồng thuận, ngưỡng crushed, matching, tiêu chí recall và false merge.
2. Chọn trên OOF pilot
   
   Chạy B0–B4 trên cùng 23 ảnh, 2 seed. Chọn ứng viên theo luật đã khóa trước.
3. Khóa ứng viên
   
   Lưu cấu hình, hash, danh sách box được giữ/bỏ, lý do và kết quả pilot. Không điều chỉnh tiếp theo Q4.
4. Chấm Q4 một lần
   
   Chạy ứng viên đã khóa cùng B0 và B1 để đo mức cải thiện trên tập thứ hai.
5. Kết luận
   
   Đạt, chưa đủ bằng chứng hoặc không đạt. Không tự động đưa vào production.

4. Những tiêu chí cần bổ sung trước khi phê duyệt
Tôi đề nghị khóa các tiêu chí sau.
Tiêu chí	Điều kiện đề xuất
Thao tác/ảnh	Phải giảm so với B1; báo CI theo video
Recall tâm	Không giảm quá 0,02 so với B1
Recall @0,3	Không giảm quá 0,02 so với B1
Precision @0,3	Không giảm
Recall crushed	Phải cải thiện hoặc giữ được các vết GPT độc quyền đã xác định
False merge	Không tăng số trường hợp gộp hai vết khác nhau
Vết mất	Truy vết từng vết, tách IoU và center match
Ảnh good	Box rác/ảnh không được tăng đáng kể

Các giới hạn 0,02 ở đây là ngưỡng quản trị đề xuất, không phải giới hạn đã được chứng minh bằng thống kê. Cần ghi rõ trong README để tránh hiểu nhầm.

Đặc biệt, tôi đề nghị bổ sung một bảng audit riêng cho 18 vết EXP-060:
- 15 vết RF thấy yếu.
- 3 vết RF không thấy.
- 11 vết crushed.
- Box RF được giữ bởi B2, B3, B4 hay không.
- Vết có được đại diện trong kết quả cuối hay không.
- Có bị gộp nhầm với vết khác hay không.
Như vậy, chúng ta không chỉ biết recall tổng thể tăng hay giảm, mà còn biết chính xác cơ chế nào phục hồi từng vết.
5. Một rủi ro quan trọng: crushed và nhãn lịch sử
Tôi muốn nhấn mạnh một điểm trước khi chạy B3.

Nếu p23 được huấn luyện với nhãn crushed cũ, trong khi QĐ138 đã chuyển 20 box từ crushed sang long scratch, thì ngưỡng riêng crushed có thể không giải quyết đúng nguyên nhân.

Có ba khả năng:
1. Model vẫn nhận diện đúng hình dạng nhưng gán sai lớp.
2. Model gán đúng crushed nhưng score thấp.
3. Nhãn huấn luyện không nhất quán khiến cả score và phân lớp bị ảnh hưởng.
EXP-060 hiện mới hỗ trợ nhận định rằng RF chấm điểm thấp ở những vết này. Nó chưa đủ để xác định trường hợp nào trong ba trường hợp trên là chủ yếu.

Vì vậy, B3 phải ghi lại class dự đoán, score của từng class nếu có, class GT và lịch sử chuyển nhãn. Nếu chỉ lưu maximum score thì chưa đủ để chẩn đoán.

6. Kết luận và quyết định khuyến nghị
Quyết định	Khuyến nghị
S3 làm cấu hình vận hành	Chưa
Giữ S3 làm baseline tiếp theo	Có
Thử giữ RF yếu khi GPT đồng thuận	Ưu tiên
Thử ngưỡng riêng crushed	Có, tách ablation
Kết hợp hai giải pháp	Nhánh mục tiêu B4
Huấn luyện lại	Chưa
Thay đổi production	Chưa

Kết luận của tôi: đề xuất (a) và (b) có logic rất tốt khi đặt cạnh EXP-055, 059 và 060. Tôi ủng hộ thiết kế EXP-061 với B4 là nhánh mục tiêu, nhưng phải có B2 và B3 để chứng minh riêng đóng góp của từng cơ chế.

Mục tiêu −0,3 đến −0,7 thao tác/ảnh nên được giữ như mục tiêu kỳ vọng để kiểm tra, không phải mức lợi ích đã được EXP-059 hoặc EXP-060 xác nhận. EXP-055 cho thấy mức giảm này có thể đạt khi bỏ GPT độc quyền, nhưng phải trả giá bằng recall; EXP-061 cần chứng minh có thể giữ được phần lợi ích đó mà không lặp lại sự đánh đổi này.

Trạng thái: đề xuất thiết kế, chưa phải phê duyệt chạy EXP-061.