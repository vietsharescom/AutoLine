Phản biện kế hoạch giảm rủi ro do leakage (trước khi khóa split Hydro)Kế hoạch này tốt hơn nhiều so với các bản trước: mục tiêu rõ, phạm vi kiểm soát được, tiêu chí ĐẠT/INCONCLUSIVE được định nghĩa trước, và không cố gắng giải quyết mọi thứ cùng lúc. Đây là hướng đúng để trả lời các câu hỏi còn mở trước ALN-028.Tuy nhiên vẫn còn một số điểm cần phản biện để tránh lãng phí công sức hoặc đưa ra quyết định dựa trên tín hiệu yếu.1. Điểm mạnh (giữ vững)
Tách rõ không khóa split ở EXP này, chỉ chuẩn bị đặc tả + manifest ứng viên → đúng vai trò.
Tiêu chí T1–T8 được chốt trước, có trạng thái INCONCLUSIVE rõ ràng → tránh “sửa cho đẹp rồi tuyên PASS”.
Ưu tiên đúng thứ tự: toàn vẹn cấu trúc (R01–R04) → phân tầng → khung sạch → đệm → gần trùng → dải xanh.
Dùng nhiều seed chỉ để đo dao động, không chọn seed đẹp nhất → tránh data snooping.
Phân 3 trạng thái khung sạch (DEFECT_PRESENT / UNKNOWN_OR_UNOBSERVABLE / CONFIRMED_CLEAN) là bước tiến quan trọng so với trước.
2. Phản biện theo từng phầnPhần A – Phân tầng (S1 vs S2)
Điểm lệch D định nghĩa khá hợp lý (ưu tiên cặp nhóm-lớp, sau đó cáp).
Tuy nhiên iterative stratification trên cụm (S2) với chỉ 114 cụm và multi-label mạnh (đặc biệt welded) có thể không ổn định hơn expected.
Khuyến nghị: Nếu S2 thắng S1 dưới 5% thì vẫn ưu tiên S1 (đơn giản, dễ giải thích, dễ tái lập). Chỉ chọn S2 khi thắng rõ và ổn định trên 20 seed.
Thiếu: Báo cáo thêm độ lệch max-min theo lớp hiếm (bent, welded, long scratch) vì đây mới là chỗ đau thật.
Phần B – Khung sạch (quan trọng nhất hiện nay)

Đây là phần có giá trị cao nhất trong toàn bộ kế hoạch.
3 trạng thái là đúng hướng.
So K1 / K2 / K3 là cần thiết.
Tuy nhiên tiêu chí T5 hơi cứng: “% khung sạch kề vai khác = 0 và giữ ≥ 90% CONFIRMED_CLEAN”.
→ Có thể không có phương án nào đạt cả hai. Nên chấp nhận trade-off và chọn phương án giảm mạnh nhất tỷ lệ kề vùng chấm, đồng thời báo rõ số khung UNKNOWN bị loại.
Nên đo thêm: phân bố khoảng cách (theo giây) từ khung sạch đến vết gần nhất theo từng phương án.
Phần C – Vùng đệm
Việc chỉ chọn cỡ tạm và để cỡ cuối cho Bước 2 (có model) là quyết định đúng.
Ngưỡng thời gian (0 / 0.1 / 0.3 / 0.5s) hợp lý hơn đơn vị ảnh.
Điểm yếu: Tiêu chí T6 (“nếu lớp mất > 25% nhóm train thì hạ xuống”) hơi máy móc. Nên nhìn đồng thời:
% ảnh chấm còn khung kề
Số nhóm rare class bị mất đại diện
Độ ổn định giữa các seed
rồi mới chọn cỡ tạm.

Phần D – Gần trùng khác vai (R08)
Quyết định hash trong vùng cáp thay vì toàn khung là bài học đúng từ RPT-007.
Xem tay tối đa 30 cặp mỗi loại là thực tế.
Rủi ro: Nếu vùng cáp detect không ổn định (đặc biệt cable 2 mờ), hash sẽ nhiễu → nhiều false candidate. Cần có fallback hoặc báo cáo tỷ lệ ảnh không detect được vùng cáp.
Phần E – Dải xanh (R14)
Đây là kiểm tra blocking về mặt rủi ro, dù kế hoạch nói “T8 không chặn phép gán”.
60 ảnh xem tay là mức tối thiểu chấp nhận được, nhưng nên ưu tiên mạnh các ảnh có box nằm gần đáy.
Nếu phát hiện bất kỳ ảnh nào lộ băng → phải nâng thành vấn đề của FID-003 trước khi train, không chỉ “ghi nhận”.
Phần F – Kiểm toàn vẹn
Bộ kiểm K1–K3 + L06/L07/L12/L13 là đủ cho giai này.
Ghi R07 = NOT_AVAILABLE là trung thực.
3. Các rủi ro còn lại của bản kế hoạch


































Rủi roMứcGhi chúTiêu chí T5 quá cứng → dễ INCONCLUSIVECaoCần nới hoặc chấp nhận trade-off rõ ràngVùng cáp detect không ổn định làm hỏng Phần DTrung bình–CaoCable 2 là điểm yếuChỉ dùng 1 seed chính cho ứng viênThấpĐúng với QĐ, nhưng phải báo dao động từ 20 seedKhông đo được “độ độc lập thật” của cụmTrung bìnhR10 vẫn là limitationT8 (dải xanh) bị xếp quá thấpCaoĐây là shortcut học được rất mạnh4. Khuyến nghị điều chỉnh trước khi chạy
Nới T5: Đạt nếu không có khung UNKNOWN vào tập âm và tỷ lệ khung sạch kề vai khác giảm mạnh (ví dụ < 2–3%), đồng thời giữ được phần lớn CONFIRMED_CLEAN. Không bắt buộc = 0.
Thêm báo cáo bắt buộc:
Độ lệch max-min của 3 lớp hiếm nhất theo 20 seed.
Phân bố khoảng cách sạch → vết (giây) theo từng phương án K.

Phần E (dải xanh): Nếu có bất kỳ ảnh lộ băng trong 60 ảnh → đánh dấu FAIL cho T8 và bắt buộc xử lý ở FID-003 trước train đầu tiên.
Giữ nguyên việc không chọn seed đẹp và chỉ dùng seed chính cho manifest ứng viên.
Thêm hạn chế rõ trong limitations: “Không kiểm được tương quan vật lý dọc cáp (R07) và mức độ độc lập thật của 114 cụm (R10)”.
5. Kết luận tổng thểKế hoạch đủ tốt để chạy, và là bước cần thiết trước khi khóa split. Giá trị lớn nhất nằm ở:
Phần B (khung sạch)
Phần A (so sánh thuật toán phân tầng)
Phần E (dải xanh)
Phần C (đệm) và D (gần trùng) mang tính bổ sung, không nên để chúng làm chậm tiến độ nếu gặp khó kỹ thuật.Ưu tiên thực thi đề xuất:
Phần F + A (toàn vẹn + phân tầng)
Phần B (khung sạch)
Phần E (dải xanh)
Phần C & D
Nếu chỉ có thời gian làm chắc 3 phần, hãy làm F + A + B + E. Đó là tổ hợp giảm rủi ro rò rỉ thực tế nhất trước khi khóa phép chia.