Đánh giá ALN-EXP-033 v0.1 — Vì sao phải chấm lại và cần bổ sung gì?
Kết luận sơ bộ: nên duyệt hướng làm ALN-EXP-033, nhưng chưa nên duyệt README v0.1 để chạy nguyên trạng. Lý do chấm lại là có cơ sở truy vết và sửa sai phương pháp rõ ràng: EXP-027 đã dùng R ghép tâm làm số cổng ô 5, trong khi QĐ 94 quy định IoU 0,5 là thước chính. Vì vậy, số cũ không thể tiếp tục được trình bày như số chính thức theo quyết định đã duyệt. Cách xử lý đúng là giữ nguyên dự đoán đã lưu, chấm lại bằng thước chuẩn, công bố chênh lệch và không sửa ngược kết quả cũ. Đây là hiệu chỉnh phép đo, không phải chạy lại mô hình hay tìm cấu hình tốt hơn. README(4).md


Có một điểm quan trọng: EXP-033 không nhằm chứng minh mô hình tốt hơn, cũng không tạo một bộ kiểm thử độc lập mới. Nó nhằm trả lời hai câu hỏi hẹp hơn:
1. Nếu dùng đúng thước FID-000 v0.8, ba nguồn dự đoán được nêu trong README có kết quả R/P box @ IoU 0,5 là bao nhiêu?
2. Kết quả đó dao động thế nào khi lần lượt bỏ từng lượt quay trong 14 lượt của gold E3?
1. Vì sao bắt buộc phải chấm lại?
Thứ nhất — sửa sai lệch giữa quyết định và cách đo. Nếu QĐ 94 đã chọn IoU 0,5 làm số chính thì báo cáo dùng R ghép tâm làm số cổng chính là không nhất quán. Ghép tâm có thể vẫn hữu ích như một chỉ số chẩn đoán, nhưng không thể thay thế IoU 0,5. Chấm lại giúp đưa EXP-027 về cùng một định nghĩa đo lường với các thí nghiệm sau.

Thứ hai — không được lấy số mới để ghi đè số cũ. README đã ghi đúng nguyên tắc: không sửa số đã chạy trong EXP-027; bổ sung số IoU 0,5 theo FID-000 v0.8 và giải thích khác biệt do quy tắc ghép. Điều này bảo toàn lịch sử, tránh tạo cảm giác EXP-027 ban đầu đã dùng đúng thước.

Thứ ba — phải kiểm tra độ nhạy theo lượt quay. Gold E3 có 20 ảnh nhưng thuộc 14 lượt quay. Nếu một lượt có nhiều ảnh khó hoặc dễ, kết quả gộp có thể bị chi phối bởi lượt đó. LOVO giúp nhận diện mức độ phụ thuộc này. Đây là lý do bổ sung N10 khi số lượt quay dưới 20, theo nội dung README.

Thứ tư — đóng CA-029 bằng bằng chứng có thể kiểm tra lại. CA-029 không thể đóng chỉ bằng lời giải thích rằng số cũ dùng ghép tâm. Cần có kết quả tính lại từ dự đoán đã lưu, đầu vào đã khóa, đúng phiên bản scorer, kèm kiểm tra canary và liên kết ngược từ EXP-027.
2. Điểm cần sửa trước khi chạy
Có một giới hạn lớn hơn README v0.1 hiện nhấn mạnh: LOVO trên dự đoán đã lưu không phải leave-one-video-out cross-validation theo nghĩa huấn luyện/kiểm định độc lập. Đây là phép phân tích độ nhạy kiểu bỏ lần lượt một lượt quay khỏi phép tính.

Vì sao phải gọi đúng tên? Dự đoán đã được tạo trước đó. Script mới chỉ chấm lại chúng; nó không huấn luyện lại mô hình trên 13 lượt rồi dự đoán lượt thứ 14. Do đó:
- LOVO cho biết tổng R/P có bị một lượt quay chi phối hay không.
- LOVO không chứng minh mô hình tổng quát hóa sang video chưa từng thấy.
- LOVO không khắc phục việc gold E3 có cùng 14 lượt quay với pilot, dù cụm khung hình khác.
- Nếu mô hình hoặc cấu hình từng được chọn/tinh chỉnh bằng pilot từ các lượt quay đó, phép chấm lại không xóa được ảnh hưởng ấy.
Tôi đề nghị đổi cách diễn đạt trong README và báo cáo thành “leave-one-video-out sensitivity analysis trên dự đoán cố định”; có thể giữ tên kỹ thuật lovo trong mã nếu đã thống nhất, nhưng phần báo cáo phải nói rõ đây không phải CV huấn luyện.
Các bổ sung bắt buộc
Mục	Vấn đề của v0.1	Bổ sung cần có
Phạm vi LOVO	Dễ bị hiểu là kiểm định tổng quát hóa	Ghi rõ chỉ bỏ lượt quay khỏi phép chấm, không retrain / regenerate prediction
Tính độc lập	E3 dùng chung 14 lượt quay với pilot	Gắn nhãn CUNG_VIDEO_KHAC_KHUNG; không gọi independent video test
Đơn vị mẫu	60 box, 20 ảnh, 14 lượt quay	Báo cáo đủ cả ba; đơn vị nhóm độc lập ở đây là lượt quay, không phải 60 box
Khoảng bất định	Min–max LOVO không phải CI	Ghi riêng min–max; không gọi là 95% CI và không suy ra xác suất tổng quát hóa
Định nghĩa ghép	“box không theo lớp” chưa đủ chi tiết	Chốt 1–1 matching, tiêu chí tối ưu, xử lý box trùng/không ghép và cách tính P/R theo FID-000 v0.8
So sánh cũ–mới	Khác luật ghép giữa E1 cũ và scorer mới	Có bảng đối chiếu cùng nguồn × seed, nêu rõ khác biệt do thước; không chọn kết quả thuận lợi hơn
Đầu vào	Nêu SHA rút gọn	Khi chạy, lưu SHA-256 đầy đủ cho gold, danh sách ảnh, từng prediction, điểm làm việc và phiên bản scorer
Tính tái lập	Chỉ ghi canary xanh	Lưu lệnh chạy, commit, môi trường, log, số bản ghi đọc/ghi và kiểm tra đầu vào không bị thay đổi

README(4).md
 Pasted markdown(6).md

3. Các điểm kỹ thuật cần làm rõ trong README v0.2
A. Chốt chính xác ba nguồn được dùng để đóng CA-029.

Phần đầu vào liệt kê RF-DETR hydro1, hydro7, coco với seed 0, 1, 2; GPT v2.3 lượt 0; U2 là s0.gop_u2. Nhưng tiêu chí đóng CA-029 chỉ nêu ba nguồn: Hydro 1, GPT v2.3 và U2.

Cần thêm bảng khai báo phạm vi:
Nguồn	Prediction được chấm	Vai trò
RF-DETR Hydro1	Ghi rõ seed nào hoặc cách gộp 3 seed	Nguồn cổng
GPT v2.3	Ghi rõ JSONL / lượt 0	Nguồn cổng
U2	s0.gop_u2	Nguồn cổng
Hydro7 / COCO	Ghi rõ có chấm hay chỉ lưu làm đầu vào phụ	Chẩn đoán, không tự động đưa vào tiêu chí đóng CA-029

Không để tình trạng script chấm nhiều nguồn nhưng báo cáo chỉ chọn một phần mà không giải thích. Nếu ba seed được gộp, phải ghi rõ phép gộp và giữ được kết quả từng seed; không chỉ lưu số tổng.

B. Làm rõ mẫu số P/R và các trạng thái đặc biệt.

README đã liệt kê TP, fp_xoa, fp_trung, fp_keo, bat_dinh, p_tam, box_anh_sach, nhưng chưa nói rõ mỗi loại tham gia vào tử số/mẫu số nào.

Bổ sung một bảng hợp đồng chấm điểm, lấy đúng định nghĩa từ FID-000 v0.8:
- Số TP và số gold được ghép.
- Số dự đoán không ghép và cách phân loại FP.
- Các trạng thái bat_dinh và p_tam được xử lý thế nào trong P/R.
- box_anh_sach được tính ở cấp ảnh hay cấp box.
- Gold không có dự đoán tương ứng được tính vào FN ra sao.
- Một prediction không được ghép với nhiều gold; một gold không được ghép với nhiều prediction.
Đặc biệt, 20 vùng bat_dinh trong E3 không được âm thầm coi là gold defect hoặc gold negative. Phải thể hiện cách scorer xử lý chúng theo đúng hợp đồng v0.8. Nếu scorer không có quy tắc rõ ràng cho một trạng thái, dừng và sửa đặc tả trước khi chạy, không tự đặt quy tắc trong EXP-033.

C. LOVO phải báo cả số tổng lẫn mức ảnh hưởng của từng lượt.

Chỉ ghi min–max là chưa đủ để người đọc hiểu lượt quay nào làm thay đổi kết quả. Tôi đề nghị mỗi nguồn có bảng:
Lượt quay bị bỏ	Số ảnh còn lại	Số gold còn lại	R box @ 0,5	P @ 0,5	ΔR so với tổng	ΔP so với tổng
Tổng 14 lượt	20	60	…	…	0	0
Bỏ lượt 1	…	…	…	…	…	…
…	…	…	…	…	…	…
Bỏ lượt 14	…	…	…	…	…	…

Nếu lượt bị bỏ không có gold box hoặc không có prediction thì vẫn phải ghi nhận lượt đó và giải thích cách xử lý. Không được chỉ xuất các lượt có kết quả thuận lợi hoặc đủ dữ liệu.

Ngưỡng chênh > 0,10 trong v0.1 có thể giữ làm cờ mô tả phụ thuộc lượt quay, nhưng phải ghi rõ đây không phải ngưỡng đạt/không đạt, không làm thay đổi QĐ 119. Nên báo cả ΔR và ΔP, không chỉ một chỉ số.

D. Không được diễn giải LOVO min–max thành khoảng tin cậy.

Bỏ một lượt quay mỗi lần tạo ra các tập con chồng lấn nhau. Min–max chỉ là khoảng dao động quan sát được trong 14 phép bỏ lượt, không phải CI 95%, không phải sai số chuẩn và không phải bằng chứng về hiệu năng trên video mới. Cần thêm câu này vào phần giới hạn.

E. Kiểm soát tính toàn vẹn đầu vào.

Trước khi chấm, script cần xác minh:
1. SHA của gold và danh sách ảnh khớp với giá trị đã khóa.
2. Mỗi ảnh gold ánh xạ đúng sang run trong danh sách 14 lượt.
3. Mỗi prediction thuộc đúng ảnh, đúng nguồn, đúng seed/lượt.
4. Không thiếu ảnh hoặc thiếu prediction mà không có bản ghi lỗi rõ ràng.
5. Không sửa, tái tạo, lọc hoặc chọn lại prediction trong EXP-033.
6. Đầu ra có manifest ghi phiên bản code, commit, scorer v0.8 và hash của mọi đầu vào.
Nếu một prediction không tìm thấy, không được tự coi là ảnh không có dự đoán; phải báo lỗi thiếu đầu vào và dừng hoặc xử lý theo một chính sách đã định trước.
4. Đề xuất bổ sung trực tiếp vào README
Có thể thêm các đoạn dưới đây vào v0.2.
1.1. Phân biệt chấm lại và kiểm định độc lập
ALN-EXP-033 là phép chấm lại dự đoán cố định của EXP-027 theo FID-000 v0.8. Thí nghiệm không gọi lại mô hình, không sinh prediction mới, không huấn luyện, không tinh chỉnh và không chọn cấu hình.

Phần leave-one-video-out (LOVO) trong thí nghiệm này là phân tích độ nhạy của phép chấm trên prediction đã lưu: lần lượt loại một lượt quay khỏi tập gold và tính lại chỉ số trên phần còn lại. Không huấn luyện lại mô hình trên các lượt còn lại và không dự đoán lượt bị loại. Vì vậy, LOVO ở đây không phải cross-validation để ước lượng khả năng tổng quát hóa sang video mới.

Gold E3 có 20 ảnh thuộc 14 lượt quay; các lượt quay này cũng xuất hiện trong pilot nhưng khác cụm khung hình. Kết quả phải mang nhãn CUNG_VIDEO_KHAC_KHUNG, không được gọi là kiểm định độc lập theo video. LOVO chỉ đánh giá mức độ nhạy của số tổng với từng lượt quay trong tập E3 hiện có.
2.1. Phạm vi nguồn và seed
Trước khi chạy, lập bảng manifest xác định chính xác:
- Nguồn nào thuộc nhóm số chính dùng để đóng CA-029.
- Prediction file và seed/lượt tương ứng của từng nguồn.
- Quy tắc tổng hợp seed nếu có.
- Nguồn nào chỉ được chấm để chẩn đoán, không tham gia kết luận đóng CA-029.
Không được chọn seed hoặc nguồn sau khi xem kết quả. Lưu kết quả từng seed trước khi tổng hợp; không chỉ lưu số đã gộp.
3.1. Hợp đồng chấm điểm và kiểm tra đầu vào
Sử dụng nguyên trạng quy tắc FID-000 v0.8; không tạo quy tắc ghép hoặc quy tắc loại trừ riêng trong EXP-033. Báo cáo số lượng TP, FN, prediction không ghép và từng nhóm FP theo đúng định nghĩa của scorer.

Các trạng thái bat_dinh, p_tam và box_anh_sach phải được xử lý đúng theo hợp đồng v0.8, có số đếm riêng. Không tự chuyển bat_dinh thành defect hoặc negative. Nếu một trạng thái chưa có quy tắc xác định trong scorer, dừng để làm rõ trước khi chạy.

Mỗi prediction chỉ được ghép tối đa với một gold; mỗi gold chỉ được ghép tối đa với một prediction. Báo cáo rõ tiêu chí ghép và cách xử lý prediction/gold không ghép.

Trước khi tính điểm, kiểm tra SHA-256 đầy đủ của gold, danh sách ảnh, prediction, điểm làm việc và scorer; kiểm tra ánh xạ ảnh → lượt quay; kiểm tra đủ prediction cho từng ảnh, nguồn và seed. Thiếu hoặc sai ánh xạ phải được ghi thành lỗi, không tự coi là ảnh không có prediction.
5.1. Cách đọc kết quả LOVO
LOVO báo cáo:
- Chỉ số tổng trên đủ 14 lượt quay.
- Kết quả khi bỏ từng lượt quay: số ảnh, số gold còn lại, R box @ IoU 0,5, P @ IoU 0,5.
- Chênh lệch của từng kết quả so với số tổng.
- Min–max và lượt quay tạo ra hai đầu khoảng.
Min–max LOVO là khoảng dao động quan sát được từ các phép bỏ một lượt quay, không phải khoảng tin cậy 95%, không phải ước lượng sai số chuẩn và không chứng minh khả năng tổng quát hóa sang video mới.

Cờ phụ thuộc lượt quay khi độ lệch vượt 0,10 là cảnh báo mô tả. Cờ này không phải tiêu chí đạt/không đạt mới và không tự thay đổi QĐ 119.
6.1. Giới hạn diễn giải
EXP-033 chỉ sửa tính nhất quán của phép đo và mô tả độ nhạy theo lượt quay trên prediction đã lưu. Thí nghiệm không:
- Tạo tập kiểm định độc lập mới.
- Loại bỏ ảnh hưởng của việc pilot và gold E3 có chung lượt quay.
- Chứng minh khả năng tổng quát hóa sang video mới.
- Chứng minh mô hình đạt hiệu năng phân loại theo lớp hoặc recall theo defect group.
- Mở lại lựa chọn mô hình, cấu hình hoặc quyết định cổng ô 5.
Mọi kết luận phải giới hạn ở R box / P box theo thước đã nêu và trong phạm vi gold E3 hiện có.




5. Điều kiện duyệt chạy và đóng CA-029
Tôi đề xuất tách rõ hai quyết định:
- Duyệt chạy: sau khi bổ sung các điểm A–E ở trên, xác nhận script dùng đúng scorer v0.8 và prediction đã lưu. Không cần chạy API hoặc GPU; chỉ là xử lý CPU theo README.
- Đóng CA-029: chỉ sau khi có báo cáo kết quả thực tế, bảng đối chiếu số cũ–mới, bảng LOVO, canary C29–C39 xanh, và README EXP-027 được cập nhật để trỏ đến kết quả mới.
Một lưu ý: canary xanh chỉ chứng minh các kiểm thử scorer đã qua, không tự chứng minh dữ liệu đầu vào đúng hoặc kết quả có ý nghĩa thống kê. Cần cả kiểm tra manifest và báo cáo số lượng đầu vào thực tế.
6. Quyết định đề xuất
Chưa duyệt chạy v0.1 nguyên trạng
- Giữ mục tiêu, đầu vào đã khóa và nguyên tắc không sửa kết quả EXP-027.
- Sửa tên/diễn giải LOVO để tránh nhầm với cross-validation.
- Bổ sung hợp đồng xử lý trạng thái và mẫu số P/R.
- Chốt chính xác nguồn/seed tham gia đóng CA-029.
- Bổ sung bảng kết quả từng lượt quay và kiểm tra tính toàn vẹn đầu vào.
- Sau đó duyệt chạy.
Tôi không đề xuất đổi QĐ 119 hoặc mở lại cổng ô 5. Đây là hành động khắc phục lỗi báo cáo thước đo, không phải một vòng tối ưu mô hình. Tuy nhiên, cũng không nên ghi CA-029 là “đã đóng” chỉ vì script chạy xong: phải có đủ artefact và liên kết truy vết như mục 5.

Nguồn hiện có cho thấy README v0.1 đang ở trạng thái DRAFT và kết quả chưa chạy; vì vậy các nội dung trên là đánh giá thiết kế và đề xuất sửa, chưa phải xác nhận code hay canary đã được thực thi. README(4).md