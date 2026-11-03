# Andy 2026-11-03 — QĐ 99: khép bước 6 (VLM tìm vết = E1), viết báo cáo khép lại, chuyển sang phần mới

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 17, hàng đợi #800–#801). Lời Andy nguyên văn:

> **#800:** "việc này các thử nghiệm trước đây đã rút ra kết quả. và đã thử nghiệm rfdetr sẽ bù cho việc này. đọc lại các thử nghiệm trước đây. gpt chỉ có khả năng detect lớn và prompt hạn chế. 44% recall khoảng số này. và phải dùng rfdetr nâng lên 55%"
> **#801:** "vậy thì lưu đồ Bước 6 · VLM tìm vết = E1 viết báo cáo khép lại và chuyển sang phần mới"

Bối cảnh: E1 (ALN-EXP-019, QĐ 94–98) chạy xong LV v2.2 (D6 ×1 INCONCLUSIVE · ×2 DỪNG) · Hydro chẩn đoán · khám phá v2.3 · khám phá prompt mở; rà soát RPT-013 Phụ lục A. Claude trả lời #800: kết luận "GPT chỉ bắt vết lớn, prompt có giới hạn, RF-DETR train bù" đã có ở LVL (EXP-038 / 056, LVL-RPT-033); các số LineVue LVL Andy nhắc đo trên nhãn v1.5 → KHOÁ QĐ 92, không trích; Hydro (không khoá) cùng chiều: G-579 IoU 0,5 GPT-6 Astra R 0,54 vs RF-DETR 7 lớp R 0,67 (spaced 0,15 vs 0,63).

Cách hiểu của Claude (không phải lời Andy):
- **Khép bước 6:** ALN-EXP-019 → DONE; ALN-RPT-013 → v1.0 DONE (báo cáo khép bước 6); ALN-132 → Done; ALN-142 (prompt v2.4 / lô mới cho D6) → Done = **không làm tiếp v2.4** (dừng tối ưu prompt GPT).
- **Kết luận bước 6:** GPT zero-shot = **nháp một phần** (vết to, rõ); vết mảnh / nhỏ / spaced strand để **detector học từ nhãn đã duyệt** (đã biết từ LVL, E1 xác nhận trên thước chuẩn Hydro). Nhãn / số LineVue v1.5 vẫn KHOÁ (QĐ 92 không đổi).
- **"Phần mới"** = Gate 2 của bộ FINAL (CONS-040 §6: "E2 / E3 + khoá Stage 1", mở khi E1 không chạm D6 — ×1 INCONCLUSIVE, Andy quyết mở): việc đầu **ALN-135** chuẩn bị E2 / E3 (khoá 2 tập ảnh LineVue + script bấm giờ) → Andy duyệt → E2 vẽ tay bấm giờ (ALN-031) → E3 sửa nháp (ALN-071 / 133). Chưa tiêu tiền, chưa gọi API.
- Không đổi bộ FINAL về kiến trúc (cold start = GPT + người chốt; Stage 2 = detector học nhãn khách) — chỉ cập nhật bảng kết quả với số E1.
