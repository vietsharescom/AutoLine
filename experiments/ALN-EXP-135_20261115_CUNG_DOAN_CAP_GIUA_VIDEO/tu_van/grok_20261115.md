Phê duyệt ALN-EXP-135 v0.1 DRAFT1. Đánh giá tổng thểKế hoạch tốt, đúng trọng tâm và kỹ thuật vững.Đây là thí nghiệm cần thiết sau rà chéo CONS-074. Việc chỉ chia theo mã video là không đủ; phải kiểm khả năng hai video khác mã quay cùng đoạn cáp vật lý. Thiết kế 3 tầng (DINOv2 + dHash → SIFT + hình học → người xác nhận) là cách tiếp cận hợp lý và thận trọng.Kết luận: Duyệt có điều kiện nhẹ — cho phép chạy sau khi chỉnh 3 điểm P0 dưới đây.2. Điểm mạnh
Đúng vấn đề: rủi ro rò “cùng đoạn cáp vật lý” là có thật và chưa được kiểm.
Thiết kế đa tầng giảm cả false positive lẫn false negative.
Có mẫu dương / âm khóa trước để calibrate ngưỡng → tránh nhìn dữ liệu thật rồi chỉnh.
Tách rõ trạng thái MATCHED / POSSIBLE_MATCH / NO_MATCH_EVIDENCE / UNKNOWN — không tuyên bố “đã chứng minh độc lập” khi không đủ bằng chứng.
Ưu tiên kiểm _14 và _09 (Gold và tập đo công).
Chi phí 0 USD, chạy local, không train.
Có tầng người xác nhận các ca khó (rất cần thiết vì cáp xoắn trông giống nhau).
3. Điểm bắt buộc chỉnh trước khi chạy (P0)
Xác nhận loại cáp của _14

Hiện chỉ ước lượng từ pixel (~60–64 px).

Yêu cầu: Trong Bước 0 phải so _14 với cả 3 video cáp B (không chỉ giả định là cáp A). Nếu bề rộng sợi gần cáp B hơn thì chuyển nhóm so sánh.
Ngưỡng τ1 và τ2 phải khóa hoàn toàn trước khi nhìn cặp thật

Đã ghi đúng ý, nhưng cần nhấn mạnh trong code:
Tính τ1 / τ2 chỉ trên mẫu dương (khung kề cùng video) và mẫu âm (khác cáp).
Lưu nguong.json + hash cấu hình trước khi chạy tầng 1 trên 98 cặp thật.

Giới hạn tầng 3 (Andy xác nhận)

≤ 40 cặp khung là hợp lý.

Yêu cầu thêm: Ưu tiên tuyệt đối các cặp liên quan đến _14 và _09. Chỉ đưa các cặp khác vào nếu còn slot.
4. Điểm nên bổ sung (P1 – không chặn)
Báo cáo thêm phân bố số inlier (n_in) của mẫu dương vs âm để minh họa khả năng tách của tầng 2.
Ghi rõ trong kết quả: “NO_MATCH_EVIDENCE ≠ đã chứng minh độc lập” (vì điều kiện chiếu sáng / góc khác ngày có thể làm SIFT thất bại).
Nếu Q3 không đạt (không tách được mẫu biết trước), không được phép đưa ra bất kỳ kết luận MATCHED nào.
5. Đánh giá tiêu chí thành côngTiêu chí Q3 (≥ 95 % bắt dương, ≤ 1 % báo nhầm âm) là chặt và đúng mức cần thiết.Cổng GOLD_PREPARATION_GATE cũng hợp lý: _14 chỉ được coi là sạch khi không có MATCHED với DEV và mọi POSSIBLE đã được Andy xử lý.6. Rủi ro còn lại (chấp nhận được)





























Rủi roMứcCách giảm trong kế hoạchCáp xoắn đều → embedding gần nhauCaoChỉ dùng tầng 1 để lọc, kết luận bằng SIFT + ngườiKhác ngày quay → SIFT yếuTrung bìnhCó trạng thái POSSIBLE + UNKNOWN, không ép buộc_14 sai loại cápTrung bìnhĐã yêu cầu kiểm thêm với cáp BAndy xem thêm khung _14/_09ThấpChỉ xem ảnh gốc, không xem nháp hệ thống7. Kết luận phê duyệt
























Hạng mụcQuyết địnhDuyệt thí nghiệmCóCho phép viết code / chạySau khi cập nhật 3 điểm P0 vào READMEƯu tiênCao (chặn chuẩn bị Gold)Thời gian ước tính< 1 giờ máy + thời gian Andy xem ≤ 40 cặpTóm tắt cho Andy:

Thí nghiệm này cần làm trước khi vẽ Gold. Thiết kế hiện tại đã đủ chặt. Chỉ cần siết thêm phần xác nhận loại cáp _14 và quy trình khóa ngưỡng là có thể chạy.