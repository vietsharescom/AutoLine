Tư vấn chuyên sâu FID-005 — Code nền đợt 3a (hình học, mask, thước đo, dữ liệu, provenance)Đây là FID hạ tầng quan trọng nhất hiện tại. Nếu làm tốt, mọi EXP sau (đặc biệt EXP-004 zero-shot) sẽ chấm đúng hợp đồng và có truy xuất nguồn. Nếu làm ẩu, toàn bộ số liệu sau này sẽ không đáng tin. Bản v0.2 đã tiến bộ rõ so với v0.1 (đã đọc code LVL thật, sửa mô tả sai, thêm canary đầy đủ). Dưới đây là đánh giá chuyên sâu.1. Đánh giá tổng thểĐiểm mạnh:
Phạm vi được cắt đúng: hoãn monitor và fuse là quyết định tốt.
Quyết định viết mới score theo FID-000 thay vì chép LVL là đúng đắn và quan trọng.
Ma trận canary §5 rất tốt (32 canary, mỗi module đều có phá thử cụ thể).
run_exp không ghi đè (N7) được đưa vào tiêu chí T6.
Tách rõ “chép có kiểm soát” vs “viết mới” và yêu cầu ghi nguồn (commit + sha256).
Điểm cần thận trọng:
Khối lượng canary lớn → dễ viết test qua loa hoặc bỏ sót.
score viết mới là phần khó và dễ lệch hợp đồng FID-000 nhất.
data phải gộp đúng (cáp + anomaly_id) hai mặt — đây là chỗ dễ sai thầm lặng.
Provenance thêm trường bắt buộc sẽ làm artefact cũ bị từ chối (đúng chủ ý, nhưng cần thông báo rõ).
2. Phản biện từng quyết định quan trọngQuyết định 1: Viết mới score theo FID-000
Đúng và cần thiết. Code LVL cũ dùng IoU mặc định 0.3, có tự gộp box, NMS sau top-K… không khớp hợp đồng FID-000 (IoU 0.5, không tự gộp, bootstrap theo cụm, v.v.).
Rủi ro lớn nhất của FID này nằm ở đây: dễ viết ra API trông đúng nhưng lệch tinh thần (ví dụ bootstrap theo frame thay vì cluster, hoặc matching không ưu tiên đúng).
Khuyến nghị:
Viết score theo đúng thứ tự ưu tiên trong FID-000 §3.
Mọi hàm công khai phải có docstring nêu rõ đơn vị đếm (pair / group / cluster).
Canary S1–S5 phải được viết trước khi implement xong phần còn lại.

Quyết định 2: Chép geometry và masks gần như nguyên tệp
Chấp nhận được nếu chỉ đổi tên version và import.
Tuy nhiên cần kiểm tra kỹ quy ước tọa độ (pixel center vs corner) và xử lý mask rỗng / multi-part. Canary G1, G2, M1–M3 là đúng chỗ đau.
Quyết định 3: data phải gộp hai mặt
Đây là điểm cực kỳ quan trọng. Nếu vẫn tách A/B thì toàn bộ split và chấm sẽ sai.
Canary D1 là bắt buộc và phải đỏ thật sự.
Quyết định 4: Provenance thêm licence + đổi tên trường
Đúng với SRS-DATA-015.
Hệ quả: artefact LVL cũ sẽ bị từ chối → đây là chủ ý tốt, nhưng cần ghi rõ trong limitations và có đường migrate nếu sau này cần đọc lại kết quả cũ.
Quyết định 5: manifest chỉ chép một phần
Đúng. Không được mang theo logic splitter / train_roles của LVL.
Các canary MF1–MF7 khá toàn diện, đặc biệt MF4/MF5 (usage) và MF6 (cụm).
3. Đánh giá ma trận canaryMa trận hiện tại tốt hơn mức trung bình của các dự án tương tự. Tuy nhiên:
Một số canary còn mang tính “kiểm tra tồn tại” hơn là “kiểm tra đúng hành vi hợp đồng” (đặc biệt ở score).
Cần bổ sung hoặc làm rõ:
Matching có ưu tiên đúng số cặp không?
recall_detect_pair vs recall_detect_group có tách bạch?
Bootstrap có thực sự theo cụm (cluster) hay vẫn lỡ theo frame?
clean_fp có loại đúng khung trong khoảng hở (UNKNOWN) không?

Khuyến nghị: Trước khi viết code score, hãy viết xong toàn bộ C01–C18 + 5 ca thêm từ FID-000 §5 dưới dạng test thất bại (red). Đây là cách chắc chắn nhất để không lệch hợp đồng.4. Rủi ro thực tế và mức độ nghiêm trọng







































Rủi roMứcGhi chúscore lệch hợp đồng FID-000Rất caoHậu quả lan toàn bộ EXP saudata không gộp đúng hai mặtCaoSai đơn vị độc lậpCanary viết xong nhưng không đủ mạnhCaoTạo cảm giác an toàn giảProvenance quá chặt làm khó làm việc ngắn hạnTrung bìnhChấp nhận được, đúng chủ ýMang theo hành vi LVL cũ (IoU 0.3, tự gộp…)CaoĐã có chủ trương viết mới, cần giữ vữngrun_exp vẫn ghi đè được bằng cách nào đóTrung bìnhT6 phải thật sự chặn5. Trả lời các câu hỏi cho Andy
Duyệt 7 module, hoãn monitor + fuse, chép một phần manifest?
→ Duyệt. Phạm vi hợp lý.
score viết mới theo FID-000?
→ Duyệt mạnh. Đây là quyết định đúng đắn nhất trong bản v0.2.
Duyệt ma trận canary §5?
→ Duyệt với điều kiện phải review kỹ nhóm canary của score (S1–S5) và bổ sung nếu thiếu hành vi hợp đồng.
Rủi ro ngưỡng TẠM trong release_gate: chấp nhận được ở giai này, miễn là code không hard-code ngưỡng giả định là đã chốt.
Provenance từ chối artefact cũ: đúng chủ ý, nên giữ.
6. Khuyến nghị điều chỉnh trước khi implement
Viết toàn bộ test score (C01–C18 + 5 ca) trước khi viết implementation (test-first cho phần quan trọng nhất).
Thêm vào tiêu chí T2: “Tất cả hàm công khai của score có docstring nêu rõ đơn vị đếm và điều kiện tiên quyết”.
Trong data: bắt buộc test case có anomaly xuất hiện ở cả hai mặt A và B → phải thành 1 nhóm.
provenance: liệt kê rõ danh sách trường COMMON bắt buộc trong docstring và trong test P1.
Giữ nguyên quyết định không mang logic splitter của LVL vào manifest.
7. Kết luậnFID-005 v0.2 đã ở mức đủ tốt để triển khai, và là một trong những FID hạ tầng quan trọng nhất. Quyết định viết mới score theo đúng FID-000 là điểm sáng lớn nhất.Thứ tự ưu tiên khi làm:
geometry + masks (nền tảng)
data (đơn vị độc lập)
score (viết mới + test-first)
provenance + manifest
prep + run_exp
Nếu chỉ làm chắc một thứ, hãy làm chắc score + data. Hai module này quyết định phần lớn độ tin cậy của mọi con số sau này.