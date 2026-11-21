# QĐ 399 — Chốt ngưỡng MÀI MÒN (abrasion) vào technical spec (Andy, phiên 68, 2026-11-20)

Nguyên văn Andy (Tin #2693):
> *"abrasion chốt lại ngưỡng ghi vào technical spec"*

## Quyết định
Bộ ngưỡng mài mòn TẠM (tới khi kiểm độc lập ALN-375) ghi vào `configs/ref018_v3/defect_spec.yaml` thang_muc ABRASION `nguong_chot_qd399` (máy đọc) + Sổ đặc tính sinh lại:
1. Loại trừ: biên sáng do hướng sáng video ≠ mài mòn (so trong cùng ảnh / video).
2. Mài mòn biên (nhẹ): L* p90 ≥ đoạn biên sạch cùng ảnh + 5 · vạch sáng ≥ 1,1× (4 / 4 ảnh Andy khoanh).
3. Vệt mép sợi mài bóng (nhẹ): tương phản ≥ 30 · liền ≥ 0,6 · rộng ≤ 8 px.
4. Mài mòn vùng nhẹ: coh ≥ 0,94 (thang cũ).
5. Lốm đốm ≥ 4 đốm → KHÔNG ĐẠT (QĐ 396).
6. Mài mòn nặng nghi không đạt: điểm kết hợp k ≥ 2,5 (vạch tối mảnh + ô vạch sáng − coh, chuẩn hoá theo mài mòn good) → CỜ NGƯỜI XEM (AUC 0,82; anomaly 11 / 17 · good 9 / 82).
Nguồn số: RPT-055 §12 / §12.4 · SO_DO Tin #2662 / #2671–#2673 / #2682–#2685 / #2691.
