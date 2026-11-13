# QĐ 270 — Duyệt ALN-EXP-104 v0.1 (W5 sửa top-7 + gate cả ảnh Hạng 1) — chạy trước nhãn W3 (Andy Tin #1314, 2026-11-13, phiên 44)

Bối cảnh: Claude trình README EXP-104 v0.1 DRAFT (Tin #1313): lưới gate {không, 0,1, 0,2, 0,3} × ngưỡng điểm box {không, 0,05, 0,1, 0,15, 0,2} × top-k {7, 10, 15, 20, không} = 100 tổ hợp; chọn bỏ-1-video trên pilot (thao tác / ảnh thấp nhất với R ≥ Hạng 1); Q4 chẩn đoán 1 lần; tiêu chí ĐẠT / MỘT PHẦN / KHÔNG ĐẠT §4; lệch RPT-045 (W5 chạy trước nhãn W3) — hỏi "Andy chọn chạy W5 ngay hay chờ W3?" và "Andy duyệt README EXP-104 để Claude chạy?".

Nguyên văn Andy:
> *"duyệt"* (Tin #1314)

Quyết định:
1. [EXP-104 v0.1](../../../experiments/ALN-EXP-104_20261113_SUA_TOP7_GATE_HANG1/README.md) → APPROVED nguyên văn; tiêu chí §4 khoá.
2. Chạy ngay (trước nhãn W3) — Claude hiểu "duyệt" trả lời cả câu hỏi chạy ngay vì README ghi rõ lệch RPT-045 §4; nếu Andy muốn chờ W3 thì nói lại.
3. Kết quả ĐẠT chỉ dẫn tới **đề xuất** QĐ đổi `configs/stage1_nhap.yaml`; không tự đổi.
