# QĐ 304 — Cổng 2 bước trước cây gom: scratch tin cao → cây gom · còn lại → người chọn lớp (Andy Tin #1535, 2026-11-14, phiên 47)

Bối cảnh: EXP-118 KHÔNG ĐẠT (macro-F1 0,57; abrasion recall 0,22) nhưng ở độ tin cao máy gán scratch đúng P 0,90 cho 55 % box. Claude đề xuất 3 hướng: (1) cổng 2 bước dùng ngay · (2) thêm mẫu deposit / abrasion · (3) đặc tính abrasion đo trên vết.

Nguyên văn Andy:
> *"1 trước"* (Tin #1535)

Quyết định:
1. **Cổng 2 bước** (dùng mô hình EXP-118 C3 — DINOv2-small + đặc tính, logistic): box máy gọi **scratch** với độ tin **≥ 0,966** → đi cây gom QĐ 302; mọi box khác → **người chọn lớp**.
2. Trong cây gom, bước 1 "vùng li ti" tạm chuyển **người xem** (kiểm mù 0 / 4 — BANG_40_O §6) tới khi EXP-115 đạt.
3. Hướng (2) thêm mẫu deposit / abrasion và (3) đặc tính abrasion trên vết: để sau.
Số kiểm trên dự đoán bỏ-1-video có sẵn (223 box): [cong_2_buoc.py](../../../experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/cong_2_buoc.py) → README EXP-118 §9.
