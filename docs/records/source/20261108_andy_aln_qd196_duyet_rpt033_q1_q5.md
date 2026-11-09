# Andy 2026-11-08 — QĐ 196: duyệt có điều kiện ALN-RPT-033 §13 Q1–Q5; Q6 (EXP-048 §2b) chờ xem nội dung; chưa GO train ALN-199

Nguồn: chat phiên AutoLine 30 (giờ Andy UTC−5, 08/11), hàng đợi phiên 30 #4. Andy: "D:\AutoLine\docs\records\Andy_Note\GPT.md cho docs/records/reports/ALN-RPT-033_20261108_KIEM_GO_NOGO_ALN199/README.md". `GPT.md` 21 dòng (Andy soạn cùng GPT), sha256 `ae739d03400f6caa02541a3aadb9a7d5900d4e00f309396b600f6692d47ae4d0`.

Trích nguyên văn:
> Phê duyệt có điều kiện. Tôi ghi nhận phê duyệt các đề xuất trong ALN-RPT-033 v0.1 theo lựa chọn của Claude tại §13:
> Q1 Chỉ dùng Hydro để khởi tạo; không train chung Hydro ở lượt đầu.
> Q2 Giữ đầu ra 4 lớp như p23_hydro1, để so sánh với baseline.
> Q3 Đưa 13 box vet_chua_ve đã được Andy xác nhận vào GT train, ghi rõ nguồn may_andy_xac_nhan.
> Q4 Chọn inspection_14 làm test độc lập; chuẩn bị 30 ảnh để model điền box và Andy xác minh.
> Q5 Không đưa E2 vào train; tiếp tục giữ vai trò đo thời gian.
> Q6 Chưa xác nhận duyệt EXP-048 vòng 2 chỉ dựa trên báo cáo này; cần xem nội dung §2b trước khi chốt.
> Phạm vi phê duyệt: cho phép chuẩn bị dữ liệu, cập nhật kế hoạch và thực hiện các bước kiểm tra cần thiết theo các quyết định trên. Đây chưa phải GO cho train chính thức ALN-199.
> Điều kiện trước khi train: 1. Hoàn tất EXP-048 vòng 2 theo thứ tự QĐ194. 2. Chuyển _14 sang vai trò test_doc_lap sau khi được duyệt và khóa danh sách 30 ảnh đã xác minh. 3. Hoàn tất audit nhãn, đặc biệt các vùng chưa vẽ; không tự coi vùng chưa có box là nền âm. 4. Cập nhật README ALN-199, ghi rõ 4 lớp, Hydro chỉ khởi tạo, 13 box bổ sung và cách đánh giá. 5. Andy duyệt README cuối trước khi chạy 3 seed.
> Các kết quả smoke test và score.py trong báo cáo là PASS; nhưng thiếu test độc lập vẫn là giới hạn lớn. Vì vậy, chưa được tuyên bố mô hình mới tốt hơn baseline trên dữ liệu độc lập.
> Một điểm cần Andy xác nhận: Tôi giữ Q6 ở trạng thái chờ vì báo cáo chỉ ghi "duyệt khi Andy đọc xong §2b", chưa trình bày nội dung §2b. Bạn có thể gửi phần §2b để chốt duyệt EXP-048 vòng 2.

**Nội dung QĐ 196:** Q1–Q5 như trên (duyệt). Q6 chờ. Phạm vi: chuẩn bị dữ liệu + kế hoạch + kiểm; **chưa GO train**; 5 điều kiện trước khi train như trên.
