# Andy 2026-11-06 — QĐ 155: duyệt ALN-FID-002 v0.6 (chia LineVue theo video + nghiệm thu E3 + Q4 + chấm điểm ~10 ảnh `_09`)

Nguồn: chat phiên AutoLine 24 (giờ Andy UTC−5, 06/11), hàng đợi phiên 24 #6. Claude trình FID-002 v0.6 DRAFT + 3 câu §6 (khuyến nghị in đậm) và việc sẽ làm (test đỏ → `split/linevue.py` → chọn ~10 khung `_09` → Andy chấm điểm → khoá → chạy nghiệm thu một lần → báo cáo).
Lời Andy (nguyên văn): **"duyệt"**

**Nội dung QĐ 155:**
1. [ALN-FID-002](../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) **v0.6 → APPROVED**.
2. 3 câu §6 theo khuyến nghị: (1) ~10 khung `_09` (≤ 8 cụm `anomaly` + 2 `good`) · (2) Q4 giữ chặn train tới khi Andy quyết lại · (3) đo gần trùng giữa 17 video trước khi khoá.
3. Đổi `configs/gold_registry.yaml` theo FID-002 §3.5 (Q4 chặn train · sửa `gold_images.nhan` trỏ nhãn E3 hiện hành) nằm trong phạm vi duyệt này.
4. **CA-034 đóng** (điều kiện đóng: Andy duyệt FID-002 v0.6).
5. Bộ FINAL: CONS-040 F21 / F22 đã ghi "`_09` một lần · `_14` một lần" (nghiệm thu, không gold) → QĐ 154 / 155 **khớp** bộ FINAL, không cần đổi thiết kế FINAL; chỉ cập nhật chỗ ghi `_09` = gold trong lưu đồ / bảng nếu có (theo QĐ 153 cũ).
