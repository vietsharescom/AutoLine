# QĐ 398 — Lưu ngưỡng VÙNG XƯỚC LI TI DÀY ĐẶC vào tiêu chuẩn (Andy, phiên 68, 2026-11-20)

Bối cảnh: Tin #2676 — Andy đưa 22 ảnh mẫu (`data/raw/linevue/Vung day dac`); Claude đo: đặc tính nổi bật nhất = mật độ vạch sáng mảnh, AUC 0,968 (KTC 0,93–0,995), ngưỡng Youden ≥ 3,85 / sợi² (bắt 15 / 17 · R 4 / 73).

Nguyên văn Andy (Tin #2677):
> *"lưu vào. làm tiếp phân tích"*

## Quyết định
Ngưỡng TẠM vùng dày đặc = vạch sáng mảnh ≥ 3,85 / sợi² (`configs/vung_day_dac_v0.yaml`) ghi vào `configs/ref018_v3/defect_spec.yaml` (LONG_SCRATCH muc_anh_bo_sung, v0.8). Mức: ghi nhận vùng `day_dac` (REF-016 V8) — không phải luật không đạt. Phân tích tiếp (định vị vùng trong ảnh, 5 ảnh thiếu mask) — Claude làm.
