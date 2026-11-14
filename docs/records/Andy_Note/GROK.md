Đánh giá kế hoạch triển khai ALN-RPT-046 v1.01. Đánh giá tổng thểKế hoạch đạt mức tốt và có thể duyệt với điều kiện chỉnh sửa nhỏ.Đây là bản kế hoạch rõ ràng, có thứ tự phụ thuộc hợp lý, lấy công người / ảnh làm thước chính (đúng QĐ 119 và bài học CA-048), và đã hấp thụ hầu hết ý tư vấn quan trọng từ CONS-066 + CONS-067. Việc đưa quy chuẩn vẽ box (H14 / V4) lên trước là điểm mạnh nhất — đúng trọng tâm chủ dự án nêu ở Tin #1334.Tuy nhiên, kế hoạch vẫn còn một số điểm kỹ thuật cần siết chặt trước khi chạy để tránh lặp lại các lỗi đã gặp (đo trên box loãng, rò video, tự xác nhận, quá nhiều việc song song).Kết luận đề xuất:

Duyệt có điều kiện — cho phép bắt đầu Giai đoạn 0 và H14 ngay sau khi chỉnh 5 điểm bắt buộc dưới đây.2. Điểm mạnh (giữ nguyên)
Thứ tự đúng: Quy chuẩn vẽ box → Từ điển đặc tính → Đo trên vùng đúng → Tra cứu sau RF → mới đụng đến train lại.
Tách rõ “đo chung / ngưỡng riêng theo cáp-nguồn” (kiến trúc B).
Ưu tiên LineVue trước, Hydro hỗ trợ (đúng hướng D).
Thước đánh giá chuyển sang công người + xác nhận trên video mới, không còn lấy box vẽ tay cũ làm ground truth hình học.
Có người thứ 2 và đo đồng thuận (IoU instance, kappa) — rất cần thiết.
Có kế hoạch kiểm riêng vùng dày đặc và luật nối mảnh M0–M3.
Có cơ chế “UNCERTAIN / báo người” thay vì ép quyết định.
3. Các điểm bắt buộc phải chỉnh trước khi chạy (Priority P0)
Định nghĩa rõ “vùng đo” cho mọi đặc tính (quan trọng nhất)

Hiện vẫn còn nguy cơ đo lẫn box / mask SAM / pixel lệch nền.

Yêu cầu: Mỗi dòng trong REF-018 V3 phải ghi bắt buộc một trong bốn loại:
mask_nguoi
mask_SAM_duoc_nguoi_chinh
pixel_lech_nen (công thức + tham số)
box (chỉ dùng tạm, ghi rõ hạn chế)
Không được trộn trong cùng một chỉ tiêu khi so sánh Hydro vs LineVue.

Tập kiểm vùng dày đặc phải độc lập video

H15 yêu cầu ≥ 8 video chưa dùng train là đúng, nhưng cần ghi rõ tiêu chí “chưa dùng train” (kể cả không nằm trong pilot, Q4, E3, và không dùng để chọn ngưỡng).

Nếu không đủ 8 video → phải giảm quy mô và ghi rõ giới hạn suy rộng.
Quy chuẩn vẽ box v0.1 phải có phiên bản và ảnh mẫu bắt buộc
Tách rõ 3 khái niệm: tight_box, review_roi, defect_instance.
Ảnh mẫu phải có cả trường hợp “không vẽ”, “vẽ liền”, “vẽ tách”, “vùng trộn”.
Đồng thuận tối thiểu đề xuất giữ: số instance ≥ 85 %, median IoU ≥ 0,70 (khi cùng số instance), kappa lớp ≥ 0,70.

Phạm vi H14b (ngưỡng nhìn thấy)

Không chọn ngưỡng chỉ theo AUC. Phải báo cáo đường P–R và chọn điểm theo ảnh hưởng đến công người / ảnh (đúng như kế hoạch đã viết, nhưng cần nhấn mạnh trong README).
Giới hạn phạm vi tuần 1–2

Hiện có quá nhiều việc song song (H5b, H10, H11(1), H13…).

Đề xuất siết: Tuần 1 chỉ làm H1 + H3 + H14 (+ H14b nếu kịp). Các việc song song khác chỉ được bắt đầu sau khi quy chuẩn v0.1 được Andy duyệt.
4. Các điểm nên cải thiện (P1 – không chặn)
H15 (RF vùng dày đặc): Nên đo thêm “số proposal thực tế trên mỗi ô” và “tỉ lệ query bị trùng” trước khi tăng num_queries. RF-DETR với số query cố định dễ thiếu khi mật độ cao.
H16 (Audit Hydro): Ưu tiên audit 142 mask scratch trước (vì bảng đặc tính đang dựa vào chúng), sau đó mới mở rộng 150–200 mẫu các lớp khác.
H17 (VLM): Chỉ dùng model ≤ 3B (Qwen2.5-VL-3B hoặc tương đương) và đo VRAM + giây thật trên RTX 2060. Prompt 2 lượt là hợp lý. Khi mâu thuẫn với đặc tính pixel → luôn chuyển CONFLICT_REVIEW, không bỏ phiếu.
H11 (chuẩn hoá nhãn pilot): Chỉ chuẩn hoá hình học + lớp theo quy chuẩn mới. Không được dùng đặc tính máy để tạo nhãn train trong vòng đầu (tránh tự xác nhận).
Thêm cột mapping_rule_version và measurement_version vào mọi bảng kết quả.
5. Đánh giá tính khả thi thời gian & nguồn lực
Ước lượng ~4 tuần, Claude 25–28 phiên, Andy 6–10 giờ là khả thi nếu tuân thủ phạm vi tuần 1–2 như trên.
Rủi ro lớn nhất về tiến độ: chờ người thứ 2 và việc Andy phải vẽ/mù 30 vùng. Nên chuẩn bị phương án Andy tự vẽ 2 lần cách ≥ 48 giờ nếu không có người thứ 2 kịp.
0 USD là đúng với ràng buộc hiện tại.
6. Kết luận và đề xuất quyết định
























Hạng mụcĐề xuấtDuyệt tổng thểCó – với 5 điều kiện P0 ở mục 3Cho phép bắt đầu ngayH1 (cây lớp), H3 (cấu trúc REF-018 V3), H14 (quy chuẩn vẽ box v0.1)Chặn tạmMọi đo đặc tính mới (H2, H5, H6…) và mọi thử nghiệm RF cho đến khi quy chuẩn v0.1 được duyệtThước thành công vòng 1(1) Có quy chuẩn v0.1 + đồng thuận đạt ngưỡng, (2) Từ điển scratch có vùng đo rõ ràng và trạng thái MEASURED / DOMAIN_SPECIFIC rõ, (3) Tra cứu sau RF (V14) cho thấy giảm công người trên lô mới hoặc ít nhất không tăngKhuyến nghị hành động tiếp theo của Andy:
Xác nhận 5 điểm P0.
Duyệt hoặc chỉnh draft quy chuẩn vẽ box v0.1 (H14).
Quyết định có người thứ 2 hay Andy tự double-label.
Kế hoạch này đã đi đúng hướng chiến lược (đặc tính kỹ thuật + quy chuẩn vẽ trước, train sau). Chỉ cần siết phần “vùng đo” và phạm vi tuần đầu là đủ chuẩn để triển khai.