LineVue (25 ảnh pilot, nhãn vận hành Andy)
Prompt v2.2 quá bảo thủ: GPT chỉ trả trung bình 0,8 box/ảnh, 11/25 ảnh không có box; bỏ sót phần lớn long scratch và crushed nhỏ. Kết quả: P = 0,42, R = 0,10. GPT chủ yếu phát hiện được các vết lớn, rõ như deposit và welded.
Prompt v2.3 xác nhận giả thuyết prompt: bỏ điều kiện loại trừ vết mảnh làm Recall tăng mạnh (0,10 → 0,26), Recall ghép tâm tăng (0,18 → 0,54), long scratch tăng từ 3/39 → 13/39. Tuy nhiên FP tăng rất mạnh (11 → 83), Precision giảm (0,42 → 0,20).
Kết luận LineVue: GPT zero-shot có nhìn thấy vùng nghi lỗi, nhưng đang nằm ở trạng thái trade-off mạnh giữa Recall và FP. Chưa đủ bằng chứng để kết luận GPT hữu ích hay vô ích cho workflow; cần E3 để đo tác động thực lên giờ người.
Hydro (226 khung, 389 box chuyên gia)
Với prompt v2.2, GPT đạt P = 0,42, R = 0,30, Recall ghép tâm 0,51.
GPT tìm tốt các lỗi nổi bật như welded (28/33) và deposit (34/57).
GPT tìm rất kém spaced strand (7/122).
Phân tích nguyên nhân cho thấy prompt chứa câu “Do not report gaps between strands”, trong khi spaced strand chính là khe bất thường giữa các sợi. Nghĩa là prompt đang tự loại bỏ một trong các lớp mục tiêu.
Kết luận chung E1

Kết quả E1 không ủng hộ nhận định “GPT không phát hiện được lỗi”. Ngược lại, dữ liệu Hydro và bản khám phá v2.3 cho thấy GPT có khả năng nhận ra đáng kể các vùng bất thường, nhưng hiệu năng bị chi phối rất mạnh bởi wording của prompt. Vấn đề hiện tại không phải GPT hoàn toàn mù với lỗi, mà là cân bằng giữa Recall và số lượng báo sai (FP). Câu hỏi còn lại cần E3 trả lời là: GPT với Recall cao hơn nhưng nhiều FP hơn có thực sự giúp người gán nhãn nhanh hơn vẽ tay hay không?