# Andy 2026-11-04 — QĐ 132: duyệt ALN-EXP-034 v0.1 · thêm lý do `duplicate` · nhãn L01 vào train · xoá CVAT project 14

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 21). Andy nói **"đạt đi tiếp"** (chấp nhận nghiệm thu ALN-RPT-020), rồi trả lời hộp hỏi 4 câu của Claude:
1. ALN-EXP-034 (vết dài Q4, C1 / C2 / C3, ngưỡng tỉ lệ cạnh > 4, đoạn ≤ 3 × cạnh ngắn, 0 USD, không đọc gold E3) — Andy chọn **"Duyệt, chạy (Recommended)"**.
2. Thêm lý do loại bỏ thứ 7 `duplicate` — Andy chọn **"Có thêm (Recommended)"**.
3. Nhãn Andy gán cho 10 ảnh lô L01 — Andy chọn **"Đưa vào train (Recommended)"**.
4. Xoá CVAT project 14 / task 53 (bản nhãn tiếng Việt, chưa ai làm) — Andy chọn **"Xoá"**.

**Nội dung QĐ 132:**
1. README [ALN-EXP-034](../../../experiments/ALN-EXP-034_20261104_VET_DAI_Q4/README.md) v0.1 **APPROVED** (QĐ 109) → chạy.
2. FID-009 §3.4: lý do loại bỏ = 7 — `shadow` · `texture` · `dirt` · `gap` · `dark_line` · `background` · **`duplicate`** (box thừa / trùng trên vết đã có box). Áp từ lô sau.
3. `runs/STAGE1/lo_L01/nhan_da_kiem.json` đăng ký bộ nhãn **dùng được để train** (nguồn: Andy kiểm nháp máy trên CVAT, Stage 1) — ghi nguồn; không phải gold, không phải thước.
4. Xoá CVAT project 14 (task 53) — không có nhãn người; tệp trạng thái đã giữ ở `runs/STAGE1/lo_L01/*_project14.json`.
