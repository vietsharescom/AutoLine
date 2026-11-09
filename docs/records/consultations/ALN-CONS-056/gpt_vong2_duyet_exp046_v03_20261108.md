Kết luận duyệt ALN-EXP-046 v0.3
Duyệt có điều kiện — chỉ cho chạy 046A
 Chưa duyệt 046B / 046C


Tôi đánh giá v0.3 đã tổng hợp đúng hướng tư vấn trước và đủ chặt để chuyển sang triển khai truy vết 046A, nhưng tôi chưa khuyến nghị chạy ngay trước khi sửa một số điểm về cách ghép, truy nguồn và diễn giải kết luận.

Điểm tiến bộ quan trọng nhất là tài liệu đã tách ba câu hỏi thành ba phần tuần tự: 046A xác định vết mất ở đâu; 046B kiểm tra U2r; 046C kiểm tra gộp xiên. Việc chỉ chạy 046A, không train, không GPU, không thêm ngưỡng và không chọn cấu hình là quyết định đúng. Pasted markdown(1).md

1. Những phần tôi đồng ý duyệt
Hạng mục	Đánh giá
Tách 046A / 046B / 046C	Đúng. Không trộn truy vết lỗi với chọn luật mới.
Chỉ đọc dự đoán đã lưu	Đúng. Không phát sinh thay đổi mô hình hoặc dữ liệu train.
Khóa stage1_nhap.yaml	Đúng. Giữ nguyên hành vi pipeline để phép truy vết có ý nghĩa.
Ghi source, source_box_id, drop_reason, matched_source_box	Đúng hướng; đủ nền tảng để truy nguyên box bị loại.
Ghi merge_parent_ids	Cần thiết để biết box cuối đến từ những box nào.
Đo L_s qua từng bước	Đúng trọng tâm: xác định vết biến mất ở gate/top-k, U2, mask hay gộp dài.
Truy nguồn 85 box audit	Rất cần thiết, nhưng phải khóa quy tắc đối chiếu như mục 2 dưới đây.
Chờ ALN-197 trước khi chọn luật mới	Đúng. Không nên dùng thước cũ để chốt U2r hoặc gộp xiên.

Các giới hạn đầu vào cũng được ghi nhận trung thực: RF đã qua NMS giữa ô cắt, không có box trước NMS; vì vậy 046A chỉ có thể truy từ sau NMS. Đây là giới hạn đo lường hợp lý, không phải lý do để chạy lại model trong thí nghiệm này. Pasted markdown(1).md

2. Các điểm bắt buộc sửa trước khi chạy
2.1. Phải làm rõ quy tắc ghép 1–1 trong L_s
Hiện tài liệu định nghĩa một vết được biểu diễn nếu có ít nhất một box máy ghép theo IoU 0,3 hoặc ghép tâm; đồng thời yêu cầu báo cả hai cách. Tuy nhiên, chưa khóa rõ việc một box máy có được dùng để biểu diễn nhiều vết thước hay không.

Đây là điểm quan trọng. Ví dụ, một box máy rất lớn có thể chứa tâm của hai vết thước khác nhau. Nếu tính cả hai vết là được biểu diễn, L_s sẽ đánh giá quá tốt khả năng giữ vết của pipeline.

Yêu cầu sửa:
- Mỗi phương pháp ghép phải dùng ghép 1–1, không tái sử dụng một box máy cho nhiều vết thước.
- IoU và ghép tâm là hai phép đo độc lập; không lấy hợp của chúng thành một kết quả duy nhất.
- Nếu có trường hợp một-nhiều hoặc nhiều-một, ghi riêng đúng như tài liệu đã dự kiến, nhưng không tính chúng thành nhiều TP trong kết quả ghép 1–1.
- Nêu rõ thuật toán xử lý trường hợp nhiều cặp cùng đạt điều kiện ghép, để kết quả không phụ thuộc thứ tự duyệt.
Đề nghị sửa định nghĩa tại §2, bước 2 trước khi triển khai. Pasted markdown(1).md

2.2. Không được dùng kết luận “không thấy lỗi” theo cách hiện tại
Tài liệu ghi trạng thái KHÔNG THẤY LỖI nếu A1 không có ca nào ngoài F060. Nhưng F060 chính là ca đã có bằng chứng RF-DETR phát hiện đúng vết, sau đó box bị U2 loại và đầu ra cuối không còn biểu diễn tốt vết đó.

Nếu F060 được loại khỏi A1 vì đã biết trước, kết luận “không thấy lỗi” sẽ gây hiểu nhầm: thí nghiệm vẫn có một lỗi đã biết, chỉ là không phát hiện thêm lỗi mới.

Yêu cầu sửa thành ba trạng thái:
1. CÓ LỖI ĐÃ BIẾT, CÓ THÊM LỖI MỚI: F060 và ít nhất một ca mới thỏa A1.
2. CÓ LỖI ĐÃ BIẾT, CHƯA THẤY LỖI MỚI: F060 được tái hiện, nhưng không tìm thấy ca mới trong phạm vi dữ liệu đã kiểm.
3. CHƯA TÁI HIỆN ĐƯỢC LỖI ĐÃ BIẾT: F060 không được tái hiện theo điều kiện truy vết đã khóa. Trạng thái này không đồng nghĩa U2 không có lỗi; phải điều tra sai khác đầu vào, cấu hình hoặc cách tái hiện.
Nếu F060 không thuộc tập chạy 046A, cần ghi rõ điều đó và không dùng nó làm ca kiểm chứng trong kết luận.

Tôi không muốn một lỗi đã biết biến mất khỏi kết luận chỉ vì nó được xem là ngoại lệ. Pasted markdown(1).md

2.3. Khóa cách đối chiếu 85 box audit với bảng truy vết
Tài liệu ghi “khớp tọa độ với bảng (1)” để tìm nguồn G/R/gộp. Cụm này chưa đủ để tái lập kết quả.

Cần bổ sung:
- Đối chiếu theo tọa độ nào: tọa độ box cuối, box audit, hay box cha trước khi gộp?
- Dùng tiêu chí nào để coi hai box là cùng một box?
- Nếu một box audit khớp nhiều box truy vết, hoặc một box truy vết có thể khớp nhiều box audit, xử lý thế nào?
- Nếu không tìm được quan hệ chắc chắn, phải ghi unmatched và lý do; không ép gán nguồn.
Ưu tiên dùng source_box_id và merge_parent_ids để truy ngược lineage. Đối chiếu tọa độ chỉ nên là phương án bổ trợ khi không có quan hệ ID trực tiếp.

Nếu không khóa quy tắc này, bảng “rác thật × nguồn G/R/gộp” có nguy cơ tạo ra kết luận nguồn sai. Pasted markdown(1).md

2.4. Phân biệt box GPT thô và box RF sau NMS
Ở §2, đầu vào được mô tả là dự đoán RF sau NMS và GPT lượt 0. Nhưng bảng L_s gọi giai đoạn đầu là “thô sau NMS”, dễ khiến người đọc hiểu rằng cả GPT lẫn RF đều có cùng trạng thái xử lý đầu vào.

Cần đổi tên thành một tên trung tính, chẳng hạn raw_input, đồng thời ghi rõ:
- RF: sau NMS, trước gate/top-k/U2.
- GPT: đầu ra lượt 0 theo cấu hình hiện hành, trước các bước hậu xử lý của pipeline.
- Không có RF trước NMS trong 046A.
Việc này giúp tránh so sánh sai giữa hai nguồn và giữ đúng giới hạn đã xác nhận. Pasted markdown(1).md

2.5. Phân bố điểm RF sáu nhóm phải ghi rõ nhóm có chồng lấn
Sáu nhóm hiện tại gồm: bị U2 bỏ, được giữ, khớp thước, không khớp, chứa GPT, bị GPT chứa. Đây không phải sáu nhóm loại trừ lẫn nhau. Một box có thể vừa bị U2 bỏ vừa thuộc nhóm “RF bị GPT chứa”.

Cần ghi ngay trong bảng hoặc chú thích:
- Đây là các thuộc tính phân loại có thể chồng lấn.
- Không cộng sáu số lượng để suy ra tổng số box RF.
- Có thể báo thêm bảng phân hoạch loại trừ lẫn nhau nếu muốn biết cơ cấu toàn bộ box.
Nếu không chú thích, người đọc dễ diễn giải sai biểu đồ. Pasted markdown(1).md

3. Các điểm nên bổ sung để kết quả 046A có thể dùng ra quyết định
Đây không phải lý do bác kế hoạch, nhưng nên thêm vào README trước khi chạy để tránh phải giải thích sau khi đã có kết quả.

3.1. Tách số liệu gate và top-k trong bảng truy vết

Hiện L_s gộp gate + top 7 thành một giai đoạn. Cách này phù hợp với câu hỏi tổng thể của 046A, nhưng bảng box đã có drop_reason = gate và topk. Tôi đề nghị báo thêm số vết mất do gate và do top-k riêng, bên cạnh số tổng của giai đoạn kết hợp. Như vậy nếu giai đoạn này là nguồn mất vết lớn, ta biết cần xem xét bước nào trước.

3.2. Không gọi mọi FN trong bảng là lỗi detector

Bảng FN đã có pipeline_loss_stage và phân loại V6b/V6c/V8/V9. Cần giữ thêm cách diễn giải phân biệt:
- Không có box thô phù hợp: có thể là lỗi phát hiện.
- Có box thô nhưng bị loại ở hậu xử lý: lỗi pipeline hậu xử lý.
- Có box nhưng hình học không phù hợp thước: cần kiểm tra cả chất lượng dự đoán và quy tắc vẽ GT.
- GT thiếu hoặc vẽ rộng: không được tự động quy thành lỗi detector.
Điểm này đặc biệt quan trọng vì EXP-045 đã phát hiện 19/85 box bị xóa thuộc nhóm thước thiếu, 9 lỗi hình học và 14 bất định; đây là mẫu được chọn vì box bị xóa, không phải mẫu ngẫu nhiên. Không được dùng tỷ lệ này để suy ra cơ cấu lỗi toàn pipeline. 

3.3. Báo mẫu số của L_s theo từng tập và seed

Tôi đề nghị mỗi bảng phải ghi rõ:
- Số ảnh thực sự có dự đoán hợp lệ.
- Số vết thước được dùng làm mẫu số.
- Số vết bị loại hoặc không thể đánh giá, kèm lý do.
- Kết quả riêng từng seed và tổng hợp theo ảnh/video.
Không gộp pilot và Q4 thành một con số duy nhất nếu hai tập có nguồn thước và điều kiện dự đoán khác nhau. Cũng không xem các seed là những mẫu ảnh độc lập.

3.4. Giữ nguyên giới hạn của thước cũ

Tài liệu đã ghi pilot dùng T11, Q4 dùng Q4_legacy_diagnostic, chưa theo REF-016 v1.1. Đây là ghi chú đúng và phải được giữ trong báo cáo kết quả. L_s ở 046A chỉ là mô tả trên thước cũ, không phải recall chuẩn cuối cùng. Sau ALN-197 phải tính lại trên thước mới, không lấy số 046A làm số chuẩn để chọn U2r hoặc gộp xiên. Pasted markdown(1).md

4. Đánh giá phần 046B và 046C
Tôi đồng ý giữ chúng ở trạng thái khung, chưa chạy.
- 046B: U2 baseline phải được chạy lại trên thước mới trước khi so với U2r-0.5. U2r-all chỉ nên là số mô tả. Ngưỡng RF 0.5 không được xem là xác suất đã hiệu chỉnh.
- 046C: Cách chiếu bốn góc box lên trục sợi tốt hơn dùng khoảng cách tâm hoặc góc ±20° đơn giản. Cần giữ điều kiện không gộp trong vùng dày đặc và phân biệt same_defect với different_defect.
- Cả hai: phải đánh giá đồng thời công người và an toàn P/R/F1, L_s, box đúng bị loại và gộp nhầm. Không chọn chỉ vì giảm thao tác. Bootstrap theo video là phù hợp hơn bootstrap từng ảnh trong bối cảnh dữ liệu có tương quan theo video.
Tôi đặc biệt đồng ý với việc ghi rõ 0,1 thao tác/ảnh và ΔR ≤ 0,02 chỉ là ngưỡng vận hành chọn tay, không phải ngưỡng thống kê hay kết quả đã được chứng minh. Pasted markdown(1).md

5. Quyết định duyệt chính thức
Tôi đề nghị ghi quyết định như sau:
Phạm vi	Quyết định
ALN-EXP-046 v0.3 — thiết kế 046A	Duyệt có điều kiện
Chạy truy_vet trên dữ liệu đã lưu	Được phép sau khi sửa các điểm 2.1–2.5
Thay đổi model, train, gọi GPT, thêm ngưỡng	Không được phép trong 046A
Chọn U2r hoặc thay luật U2	Chưa duyệt
Chọn luật gộp xiên	Chưa duyệt
Dùng kết quả thước cũ làm kết luận cuối	Không được phép

Trước khi chạy, tôi yêu cầu Andy hoàn thành 5 sửa đổi bắt buộc:
- [ ] Khóa ghép 1–1 cho cả IoU và ghép tâm.
- [ ] Sửa ba trạng thái kết luận để không che khuất lỗi đã biết F060.
- [ ] Khóa quy tắc đối chiếu 85 box audit với bảng truy vết và lineage.
- [ ] Đổi tên, phân biệt đầu vào RF sau NMS và GPT lượt 0.
- [ ] Chú thích sáu nhóm phân bố điểm RF có thể chồng lấn.
Sau đó chạy test trước theo §3, đặc biệt test bảo đảm đầu ra cuối không đổi so với pipeline hiện hành. Nếu test không đạt thì dừng, không chạy toàn bộ 046A.

Nhận xét cuối: v0.3 đã giải quyết được vấn đề lớn nhất của bản trước: không còn cố chọn một biến thể U2r/gộp xiên khi chưa biết chính xác vết mất ở bước nào. Đây là một thiết kế thí nghiệm có kỷ luật và phù hợp với tình trạng dữ liệu hiện tại. Tôi không yêu cầu mở rộng thêm phạm vi 046A; chỉ cần sửa các điểm trên, rồi chạy đúng thiết kế đã khóa.

Kết luận: DUYỆT CÓ ĐIỀU KIỆN 046A. Chưa duyệt 046B/046C.