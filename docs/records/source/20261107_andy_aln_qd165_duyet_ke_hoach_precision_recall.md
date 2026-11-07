# Andy 2026-11-07 — QĐ 165: duyệt kế hoạch gộp tăng precision + recall (ALN-CONS-054 §4 → ALN-RPT-032 v1.0)

Nguồn: chat phiên AutoLine 27 (giờ Andy UTC−5, 07/11), hàng đợi phiên 27 #41.

Bối cảnh: [ALN-CONS-054](../consultations/ALN-CONS-054_20261107_CONSULTATION_REPORT_TONG_HOP_KE_HOACH_PRECISION_RECALL.md) v0.3 tổng hợp tư vấn Copilot · Grok · GPT cho [ALN-RPT-032](../reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) v0.1. Claude hỏi: *"Andy duyệt §4 thì Claude sửa RPT-032 lên v0.2, ghi backlog, rồi viết README cho 2 việc đầu là khoá quy tắc vẽ và F1."*

Lời Andy (nguyên văn): **"duyệt"**

**Nội dung QĐ 165 (đúng CONS-054 §4, không thêm):**
1. Kế hoạch tăng P / R LineVue gồm 8 giai đoạn: **0 M0** khoá protocol vẽ v1 · **1 F1 + FN audit** (trang 2 tầng, cổng quyết: "vết thật chưa vẽ" ≥ 25 % box xoá → sửa thước M1a trước) · **2 D1** duyệt box 79 ảnh (= B2-box, 1 lớp, không chờ B1) · **3 F2 + D2** ảnh rỗng + ablation âm khó A / B / C · **4 D3** độ phân giải (ô gốc, không crop hẹp + resize) · **5 F3** ngưỡng chọn trên validation theo video · **6 F4 verifier có điều kiện** · **7 nghiệm thu mù** E3 + Q4 + tập video mới 20–30 ảnh. Song song: **M1b** đo lặp 20 ảnh (≥ 48 giờ) · luồng L chuẩn lớp.
2. Đích vòng 1 (ghi trước, V3): P @ 0,3 ≥ 0,30 · R @ 0,3 ≥ 0,50 · R tâm ≥ 0,85 · công người / ảnh −25 %.
3. Hệ quả: **B2 tách** thành B2-box (ALN-196) và B2-lớp (sau B1). Mỗi giai đoạn có thí nghiệm vẫn cần README riêng Andy duyệt (QĐ 109). Mục CONS-054 §5 (không nhận) giữ nguyên.
