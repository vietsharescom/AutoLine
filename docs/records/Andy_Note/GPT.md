Kết quả này đủ mạnh để đưa ra một kết luận kỹ thuật rõ ràng:

Trong phép đo R @ IoU 0,5 trên hai bộ hiện có, không nhánh hậu xử lý nào cải thiện box so với box nháp thô A. A đứng đầu ở cả Pilot (0,408) và Q4 (0,164). Gộp, co box, SAM và loang đều làm giảm R.

Đặc biệt, Q4 là kết quả cần ưu tiên khi đánh giá khả năng khái quát: A đạt 0,164; nhánh đứng thứ hai là Gộp đạt 0,127; E loang chỉ đạt 0,073. Như vậy, E không chỉ chưa chứng minh được lợi ích mà còn thấp hơn A khoảng 55% tương đối trên chỉ số này.

Điều đó ủng hộ quyết định không đưa Gộp/B/C/D/E vào pipeline mặc định để làm gọn box. Nhưng cần diễn đạt đúng phạm vi: đây là kết luận về các cấu hình và phép đo đã chạy, không phải chứng minh rằng mọi thuật toán hậu xử lý đều vô ích.
1. Đọc kết quả theo từng nhánh
Nhánh	Q4 R	So với A	Nhận định
A — nháp thô	0,164	—	Tốt nhất
Gộp	0,127	−22,6%	Thấp hơn A
B — gộp + co	0,109	−33,5%	Co box làm giảm thêm
C — SAM cả ảnh	0,109	−33,5%	Không cải thiện
D — SAM crop	0,091	−44,5%	Kém hơn C
E — loang	0,073	−55,5%	Thấp nhất

Một số kết luận cụ thể:
- Gộp: bản thân phép gộp đã làm giảm R; không có bằng chứng rằng gộp các box sẽ đưa box gần nhãn Andy hơn.
- B so với Gộp: thêm bước co box làm R giảm từ 0,127 xuống 0,109. Đây là dấu hiệu bất lợi cho giả thuyết co box giúp tăng độ khớp.
- C so với D: SAM crop không tốt hơn SAM cả ảnh trong cấu hình đã thử.
- E: kết quả thấp nhất. Điều này phù hợp với cảnh báo từ pilot rằng mask loang có thể không biểu diễn đúng bề rộng và hình dạng vết xước.
2. Hai điểm cần giữ chặt về tính hợp lệ
Thứ nhất, Gộp là phân tích hậu nghiệm.

Gộp không nằm trong kế hoạch ghi trước và nhãn Q4 được mở lại lần thứ hai. Việc có ghi sổ là tốt cho truy vết, nhưng không biến phân tích này thành kiểm định xác nhận đã preregister.

Vì vậy tôi sẽ ghi kết quả Gộp là exploratory / phân tích tách nguyên nhân, không dùng nó làm bằng chứng xác nhận độc lập. Đặc biệt, cần giữ nguyên bản chấm Q4 ban đầu và ghi rõ lần đọc lại, mục đích, thay đổi (nếu có) và người thực hiện. Không được âm thầm thay nhãn cũ bằng nhãn đọc lại.

Thứ hai, chưa có khoảng tin cậy hoặc kiểm định theo cụm.

Các chênh lệch trong bảng là chênh lệch điểm ước lượng. Nếu các box cùng ảnh hoặc cùng video có tương quan, không thể coi từng box là một quan sát độc lập. Muốn khẳng định mức độ chắc chắn của thứ hạng, cần bootstrap theo cụm ảnh/video, giữ nguyên cặp kết quả giữa các nhánh trên cùng đối tượng.

Dù vậy, việc A đứng đầu cả Pilot lẫn Q4 là tín hiệu nhất quán đáng chú ý. Pilot có chọn tham số nên không được dùng làm bằng chứng xác nhận; Q4 mới là kết quả chính để ra quyết định.
3. Quyết định kỹ thuật tôi đề xuất
Đề xuất: giữ A
1. Giữ box nháp thô A làm baseline hình học.
2. Không đưa Gộp, B, C, D hoặc E vào pipeline mặc định với mục đích cải thiện box.
3. Không tiếp tục tinh chỉnh ngưỡng Gộp, co box hoặc loang trên Q4.
4. Giữ nguyên kết quả Q4 ban đầu; đánh dấu phép đo Gộp là phân tích hậu nghiệm.
5. Nếu muốn nghiên cứu phương pháp khác, tạo phiên bản thí nghiệm mới và dùng tập xác nhận chưa mở.
Một điểm quan trọng: A đứng đầu không đồng nghĩa A đã đạt chất lượng box đủ dùng. R = 0,164 trên Q4 vẫn thấp. Kết quả hiện tại chỉ cho biết A là phương án tốt nhất trong nhóm đã thử, không chứng minh box nháp thô đã đủ tốt để bàn giao hoặc huấn luyện.
4. Đoạn kết luận có thể đưa vào sổ quyết định
Kết luận Bước 2: Trong các cấu hình được thử nghiệm, không có bước gộp, co box, SAM hoặc loang nào cải thiện R @ IoU 0,5 so với box nháp thô A khi đối chiếu trực tiếp với box Andy vẽ. A đạt kết quả cao nhất ở cả Pilot (0,408) và Q4 (0,164). Do Pilot có tham gia chọn tham số, Q4 được ưu tiên làm kết quả đánh giá chính. Phân tích Gộp được thực hiện sau khi chấm, không thuộc kế hoạch ghi trước và có một lần đọc lại nhãn Q4; do đó chỉ được xem là phân tích khám phá, không phải kiểm định xác nhận độc lập. Quyết định hiện tại là giữ A làm baseline hình học, không tích hợp các nhánh hậu xử lý đã thử vào pipeline mặc định. Kết luận này giới hạn ở các cấu hình và dữ liệu đã đánh giá; không khẳng định mọi phương pháp hậu xử lý đều không hiệu quả.

Một câu hỏi còn cần làm rõ trước khi khóa FID: 0,164 của A trên Q4 được tính trên cùng một tập box và cùng mẫu số với tất cả các nhánh còn lại, hay có nhánh nào bị loại box / fallback trước khi tính R? Điều này quyết định liệu bảng đang so sánh công bằng chất lượng đầu ra end-to-end hay chỉ chất lượng trên những box còn được tạo ra.