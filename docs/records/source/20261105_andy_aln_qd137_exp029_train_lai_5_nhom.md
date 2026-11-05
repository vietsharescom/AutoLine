# Andy 2026-11-05 — QĐ 137: EXP-029 train lại K3 / R7k theo 5 nhóm lượt quay

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 21). Trả lời câu Đ2 của [ALN-CONS-047](../consultations/ALN-CONS-047_20261105_CONSULTATION_REPORT_TONG_HOP_EXP029_GAN_LOP.md) §4 (lựa chọn: (a) đủ 14 lượt ~2,6 h GPU · (b) gom 5 nhóm lượt quay ~1 h · (c) không train lại, chỉ báo "trong cùng video"; Claude khuyến nghị (b)).
Lời Andy (nguyên văn): **"đ2 ok"**.

**Nội dung QĐ 137:** EXP-029 tầng B (K3 RF-DETR 4 lớp · R7k Hydro 7 giữ đầu 7 lớp) **train lại theo 5 fold nhóm lượt quay**: mỗi fold bỏ hẳn các lượt quay của fold đó khỏi dữ liệu train (pilot + mọi nguồn cùng lượt), chấm vết E3 / Q4 thuộc các lượt đó; chia 5 nhóm cân số vết, khoá trước khi chạy. Ước ~1 h GPU (đo: 307–354 giây / model / 15 epoch, EXP-027). Kiểm dung lượng đĩa trước khi train — 05/11: ổ D trống 57,2 GB; 1 thư mục model ≈ 0,85 GB. **Đính chính ước tính (Claude):** "~1 h" là 1 seed mỗi biến thể (5 fold × 2 = 10 model ≈ 55 phút, ≈ 8,5 GB); nếu R7k giữ 3 seed như README thì 20 model ≈ 1,8 h, ≈ 17 GB — chọn số seed ở README v0.6. Tầng A (K2 / linear probe / prototype / K5) bỏ mẫu cùng lượt quay khỏi ngân hàng / tập học — 0 USD.
Đ3 (kiểm định nghĩa crushed) · Đ4 (README v0.6) chưa quyết.
