# QĐ 320 — Lưu đồ kiến trúc đích v1.1: hồ sơ sợi vào GPT ngay từ đầu · thêm DINOv2 gọi lớp · đổi tên mức tự động (Andy Tin #1663, 2026-11-15, phiên 49)

Bối cảnh: lưu đồ v1.0 (QĐ 319). Andy hỏi (Tin #1663): *"1. decision policy là gì? và sau đó có nhiều cổng còn prefill làm gì l1 l2 l3. 2. không thấy dino trong lưu đồ? 3. vẽ thêm đường tương tác đặc tính kỹ thuật vào gpt ngay từ đầu hỗ trợ tăng nhận dạng strand"*.

Nguyên văn Andy (mục 3 = lệnh vẽ):
> *"vẽ thêm đường tương tác đặc tính kỹ thuật vào gpt ngay tư đầu hỗ trợ tăng nhận dạng strand"* (Tin #1663)

Quyết định (sửa lưu đồ, không duyệt chạy):
1. **Hồ sơ sợi → GPT ngay từ đầu** (mục 3). Hồ sơ cáp / miền đưa bề rộng sợi và hướng sợi vào **GPT Discovery** (cắt ô phóng theo bề rộng sợi, mô tả vết theo sợi) và vào **prompt gọi tên** của cổng VLM. Cách đưa vào cụ thể (D1 / D2) vẫn đo trong EXP Discovery (RPT-046 §4a.1 c).
2. **DINOv2 vào lưu đồ** (mục 2). Bộ gọi lớp DINOv2-small + đặc tính (EXP-118, logistic, macro-F1 bỏ-1-video 0,68 trên 345 box; cổng 2 bước QĐ 304 / 306) chạy ở **Stage 1** (khi đã có nhãn) và được train lại ở **Stage 2**. Cold start không có DINOv2 vì cần mẫu đã gán (QĐ 317).
3. **Đổi tên cho khỏi nhầm** (mục 1). "L1 / L2 / L3" chỉ dùng cho **mức tự động theo lớp** (QĐ 119, CONS-044): L1 = máy nháp, người chọn lớp · L2 = máy điền sẵn lớp, người bấm xác nhận / sửa · L3 = máy tự chấp nhận, người kiểm mẫu ngẫu nhiên. Ô người làm việc đổi thành **"Người xác nhận"** (trước ghi "L1 human review"). PREFILL = L2.
4. **Decision Policy** = bảng luật gộp ý kiến GPT · DINOv2 · đặc tính VALIDATED → 1 trạng thái / box. Có đường riêng "đặc tính VALIDATED = phiếu riêng" vào Decision Policy.

Lưu đồ: [KIEN_TRUC_DICH_QD319.png](../Andy_Note/KIEN_TRUC_DICH_QD319.png) v1.1 · thiết kế: ALN-FID-026 v0.2.

**Duyệt (Andy Tin #1667, 15/11):** *"duyệt quy trình docs/records/Andy_Note/KIEN_TRUC_DICH_QD319.png. và lưu. số còn lại mai sẽ xem và duyệt từng fid"* → lưu đồ v1.1 (53 ô) = **quy trình hiện hành APPROVED**. FID-026 · KE_HOACH_TASK · README chờ duyệt từng tệp.
