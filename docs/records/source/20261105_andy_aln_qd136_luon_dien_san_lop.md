# Andy 2026-11-05 — QĐ 136: Stage 1 LUÔN điền sẵn lớp tự động (top-1); sai thì người sửa

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 21). Trả lời câu Đ1 của [ALN-CONS-047](../consultations/ALN-CONS-047_20261105_CONSULTATION_REPORT_TONG_HOP_EXP029_GAN_LOP.md) §4 (Claude khuyến nghị (a): chỉ "ứng viên L2", không bật điền sẵn chính thức từ E3 + Q4).
Lời Andy (nguyên văn): **"đ1 điền tự động, và nếu sai thì sửa sẽ nhanh hơn là defect nào cũng click chọn"**.

**Nội dung QĐ 136:**
1. Stage 1: máy **luôn điền sẵn lớp top-1** cho mọi box nháp (không để trống `draft`), kèm độ tin cậy; người xác nhận hoặc đổi lớp. Lý do vận hành: đổi lớp sai = 1 thao tác, bằng thao tác tự chọn lớp; mỗi lớp điền đúng bớt 1 thao tác (lô L01: 58 / 69 box phải gán lớp tay — ALN-RPT-020).
2. Mức L1 / L2 đổi nghĩa: không còn "điền / không điền" mà là **điền sẵn bình thường** vs **điền sẵn + cờ "kiểm kỹ"** (tin cậy thấp hoặc lớp chưa đủ bằng chứng). Tự chấp nhận không cần người (L3) vẫn **không** bật.
3. EXP-029 đổi mục tiêu: chọn **engine điền lớp tốt nhất theo từng lớp** (độ đúng top-1 khi coverage 100 %, ma trận nhầm, ngưỡng cờ "kiểm kỹ") — không còn là cổng bật / tắt L2.
4. Rủi ro phải đo khi chạy Stage 1: người **tin lớp máy điền sai** (automation bias) làm bẩn nhãn train → ảnh gold ẩn (N8) khi có gold đợt 2 + đếm tỉ lệ đổi lớp theo lô; và số giờ có / không điền sẵn (EXP-031).
5. Câu Đ2–Đ4 của CONS-047 chưa quyết.
