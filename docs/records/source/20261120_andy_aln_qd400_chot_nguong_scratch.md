# QĐ 400 — Chốt ngưỡng XƯỚC (scratch) vào technical spec (Andy, phiên 68, 2026-11-20)

Nguyên văn Andy (Tin #2695):
> *"scratch đã có ngưỡng rồi. bổ sung ngay vào technical spec"*

## Quyết định
Bộ ngưỡng xước TẠM (tới kiểm độc lập ALN-375) ghi vào `configs/ref018_v3/defect_spec.yaml` thang_muc LONG_SCRATCH `nguong_chot_qd400` (máy đọc) + Sổ đặc tính sinh lại:
1. Gộp box khe ≤ 0,5 sợi (QĐ 164 / 396).  2. Xước rời dài < 3 sợi → chấp nhận.
3. Gom lại ≥ 7,8 sợi → KHÔNG ĐẠT — chỉ trên box đã lọc / người sửa (ALN-376).
4. Vùng dày đặc: cả ảnh vạch sáng ≥ 3,85 / sợi² · ô ≥ 7,5 (QĐ 398) → ghi nhận `day_dac`.
5. Nổi / lõm lấm chấm (+ crush nhỏ): chấm tối ≥ 2,0 / sợi² → ghi nhận / cờ.
6. Dọc trục: chưa ngưỡng pixel — dùng gom lại.
7. Xước nặng (anomaly): % pixel vạch sáng ô dày nhất ≥ 16 (hỗ trợ coh < 0,93) → nghi không đạt → người xem.
Nguồn số: RPT-055 §11 / §12 · SO_DO Tin #2657–#2694.
