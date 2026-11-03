# Andy 2026-11-03 — QĐ 104: áp dụng RF-DETR ô dải cáp (thử nghiệm A, ALN-EXP-021) vào AutoLine

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 17, hàng đợi #846). Lời Andy nguyên văn:

> **#846:** "xu hướng đã rõ sẽ áp dụng vào autoline. ghi nhận bvcà báo cáo có hình anh đầy đủ."

Bối cảnh: ALN-EXP-021 DONE (fold 1–3, 15 ảnh / 43 vết): RF-DETR ô dải học ~20 ảnh nhãn chuẩn Hydro → top 10 R ghép tâm 0,58 · R @ IoU 0,3 0,33 · P 0,10 ≈ GPT v2.3; box mảnh dọc sợi; P thấp → cần thêm nhãn.

Cách hiểu của Claude (không phải lời Andy) — chi tiết [ALN-RPT-015](../reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md) §6:
1. RF-DETR ô dải độ phân giải gốc (công thức EXP-021 / LVL-EXP-056) = **detector chính thức** của AutoLine cho LineVue chuẩn Hydro (Stage 2, FID-011) — khớp bộ FINAL.
2. **Gom nhãn chuẩn Hydro là ưu tiên**; train lại ở mốc ~50 / ~100 / ~170 ảnh → đường học trên tập mới không chung video (ALN-152).
3. Từ mốc ~50 ảnh: RF-DETR làm **nguồn nháp song song GPT** — đây là **đổi bộ FINAL** (cold start = GPT + người); ghi chú vào lưu đồ, văn bản CONS-040 chưa sửa → Andy xác nhận khi tới mốc.
4. Lấy nháp theo ngưỡng / điểm (không cố định top 10); thêm ảnh sạch + đa dạng loại dây khi train.
