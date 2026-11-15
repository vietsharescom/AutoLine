DUYỆT CÓ ĐIỀU KIỆN
Tôi đã đối chiếu toàn bộ báo cáo ALN-CONS-070 v1.0. Kết luận: đồng ý kiến trúc Andy và duyệt kế hoạch §6 làm lộ trình triển khai sau V2, với một số điều kiện kỹ thuật dưới đây.
1. Duyệt kiến trúc
Tôi xác nhận nguyên lý:
Tiêu chuẩn kỹ thuật là thông số dẫn đường và là thước đo, không phải giới hạn học của model. Tiêu chuẩn sinh nhãn; con người xác nhận; model học thêm đặc trưng để nâng độ chính xác vượt các luật cố định. Gold độc lập kiểm chứng tiến bộ.

Đồng ý các điểm cấu trúc:
- Không khóa box RF cũ làm giới hạn tìm kiếm, hình học hay ground truth mặc định.
- Giữ detector RF-DETR một lớp defect trước; bộ gọi lớp là tầng riêng.
- Phân biệt rf_proposal_box, pixel_candidate_region, tight_box, review_roi, training_box.
- Không đưa nhãn máy chưa được L1 xác nhận vào tập train.
- Model được học vượt luật nhưng không được tự định nghĩa lại bản chất defect.
- Không dùng gold để train.
Đây là kiến trúc có cơ sở và phù hợp với mục tiêu giảm công annotation. ALN-CONS-070_20261114_CONSULTATION_REPORT_TONG_HOP_KIEN_TRUC_ANDY.md

2. Duyệt kế hoạch §6
Hạng mục	Quyết định	Điều kiện
1a. V4 Bước 0	Duyệt	Hoàn thiện quy chuẩn box và provenance
1b. ALN-317	Duyệt	Đo toàn bộ box RF, chưa tự loại box
1c. Đối chứng T34	Duyệt thử nghiệm	Chỉ kiểm tra giả thuyết, không dùng kết quả âm để bác bỏ toàn bộ kiến trúc
2. Kho mẫu âm N1/N2/N3	Duyệt hướng	Chấm mù, có lý do âm, loại _09 và _14
3. Ngưỡng âm theo cáp	Duyệt nghiên cứu	Không mặc định đạt R ≥ 0,90 và giảm 50% box
4. EXP-121	Duyệt hướng	Cần phê duyệt README EXP riêng trước khi chạy
5. Sinh nhãn + L1	Duyệt có điều kiện	Chỉ triển khai khi tiêu chuẩn, provenance và quy trình xác nhận đã đủ
6. Train RF-DETR	Chưa duyệt chạy	Chờ có nhãn chuẩn đã xác nhận và thiết kế đối chứng
7. Vòng cải thiện	Duyệt nguyên lý	Mỗi vòng phải có đánh giá độc lập

ALN-CONS-070_20261114_CONSULTATION_REPORT_TONG_HOP_KIEN_TRUC_ANDY.md
3. Năm điều kiện bắt buộc
P0 — Không biến ngưỡng thành sự thật tuyệt đối.

Ngưỡng bước 3 là giả thuyết thực nghiệm. Nếu không đạt mục tiêu giảm 50% box, kiến trúc vẫn có thể tiếp tục ở chế độ giữ ứng viên, phân tầng REVIEW và xác nhận L1.

P0 — Không để nhãn sinh tự xác nhận chính nó.

Phải lưu nguồn nhãn, phiên bản tiêu chuẩn, phiên bản code, box gốc, kết quả máy, người xác nhận và mọi chỉnh sửa.

P0 — Bảo vệ dữ liệu độc lập.

Không dùng _14 làm dữ liệu phát triển, kể cả các ảnh Shadow đã từng được xem. _09 chỉ dùng theo vai trò đánh giá đã quy định, không đưa vào kho mẫu hoặc huấn luyện. Gold E3 và Hydro gold cũng không train.

P1 — Đối chứng train phải công bằng.

Thí nghiệm 1c dùng cùng checkpoint, seed, cấu hình và quy trình đánh giá. 19 vết audit là một phép thử nhỏ; nếu không thấy cải thiện thì chưa đủ chứng minh giả thuyết sai.

P1 — Phải chứng minh hiệu quả thực tế.

Không chỉ đo precision, recall, F1. Phải đo:
- Vết thật được phát hiện, kể cả vết GT cũ bỏ sót.
- Box sai phải xóa.
- Vết bị bỏ sót phải vẽ thêm.
- Thời gian người thực sự bỏ ra mỗi ảnh.
- Chất lượng nhãn sau xác nhận.
4. Thứ tự triển khai cuối cùng
Tôi đồng ý giữ thứ tự của Claude, với một điều chỉnh nhỏ: EXP-121 có thể chuẩn bị song song, không cần chờ hoàn tất ngưỡng âm, vì đây là nhánh nghiên cứu gọi lớp riêng.
1. V4 Bước 0: khóa quy chuẩn annotation và provenance.
2. ALN-317: đo đặc tính trên toàn bộ kho box RF, không loại.
3. Đối chứng T34: kiểm tra ảnh hưởng của 19 vết audit đến train.
4. Kho mẫu âm: xây dựng và chấm mù N1/N2/N3.
5. Thử ngưỡng dương/âm theo cáp và video độc lập.
6. EXP-121: thử Qwen + class card đối chiếu DINOv2.
7. Sinh nhãn theo tiêu chuẩn, L1 xác nhận, rồi mới train RF-DETR.
8. Đánh giá model mới và quyết định vòng cải thiện tiếp theo.
5. Những việc không được làm
- Không train thêm chỉ bằng nhãn box tay cũ rồi kỳ vọng tự nhiên vượt p23.
- Không dùng ngưỡng Hydro áp thẳng cho LineVue hoặc ngược lại.
- Không tự xóa box khi chưa có bằng chứng đủ mạnh.
- Không dùng Qwen làm ground truth.
- Không đưa dự đoán chưa xác nhận vào tập train.
- Không tuyên bố model mới tốt hơn chỉ vì khớp tiêu chuẩn pixel tốt hơn.

Quyết định cuối cùng
DUYỆT ALN-CONS-070 v1.0
Duyệt kiến trúc Andy và lộ trình triển khai §6 có điều kiện như trên.
- Kiến trúc: Đồng ý.
- V4 Bước 0 và ALN-317: Được tiến hành.
- Đối chứng T34: Được tiến hành ở mức thí nghiệm.
- Sinh nhãn hàng loạt và train model mới: Chờ các điều kiện kiểm soát nhãn đạt yêu cầu.
- E3, Hydro gold và _14: Tiếp tục bảo vệ.

Điểm quan trọng nhất: đừng quay lại vòng lặp train trên nhãn cũ. Giai đoạn tiếp theo phải tạo ra được nguồn nhãn mới có chất lượng, có thể truy xuất và được con người xác nhận. Đó là bước chuyển thực sự từ kiến trúc cũ sang kiến trúc Andy.

Lưu ý: đây là kết luận tư vấn và duyệt về mặt định hướng kỹ thuật; từng EXP vẫn cần README và quyết định triển khai riêng theo quy trình dự án.