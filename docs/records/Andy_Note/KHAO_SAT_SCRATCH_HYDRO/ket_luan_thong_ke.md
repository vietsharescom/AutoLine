# Kết luận thống kê — scratch Hydro (Andy Tin #1174)

![phân bố](figs/tk_phan_bo_vet_nen.png)

![AUC + μ theo cáp](figs/tk_auc_mu_theo_cap.png)

KẾT LUẬN THỐNG KÊ — chỉ tiêu nổi trội của scratch Hydro (Andy Tin #1174) · sinh bằng scripts/thong_ke_chi_tieu.py

Dữ liệu: vết = 142 box có mask chuyên gia (C1 43 · C2 40 · C3 59); nền = 2213 cửa sổ cáp lành cùng video; z = (giá trị − trung vị nền video) ÷ MAD nền video.

Cách đọc: μ = trung bình · σ = độ lệch chuẩn · SE = σ/√n (sai số của μ) · KTC95 = μ ± 1,96 SE · Cohen d = (μ vết − μ nền) / σ chung (0,8 lớn · ≥ 2 rất lớn) · AUC: 0,5 = không tách · 1 = tách hẳn · 'chuẩn?' = kiểm D'Agostino p ≥ 0,05.

Luật chọn tầng (khoá trước): TẦNG 1 = cùng chiều + AUC ≥ 0,80 ở CẢ 3 cáp · TẦNG 2 = AUC chung ≥ 0,70 nhưng yếu / đổi chiều ở ≥ 1 cáp · LOẠI = AUC chung < 0,70.

GIẢI THÍCH TỪNG CHỈ TIÊU (đọc cùng biểu đồ tk_phan_bo_vet_nen.png và tk_auc_mu_theo_cap.png):

• Góc trục vết lệch sợi: vết μ 18.6° σ 8.1°, KTC95 μ 17.26 … 19.94°; bent + spaced μ 3.4°. 93% mask ≥ 10°, AUC ↔ bent + spaced 0.97. Theo cáp: C1 μ +15.3 (σ 7.3), AUC 0.95 · C2 μ +18.2 (σ 7.4), AUC 0.97 · C3 μ +21.4 (σ 8.3), AUC 0.98. Phân bố vết KHÔNG chuẩn (lệch +1.0, nhọn +0.6) → dùng trung vị / phân vị, không dùng μ ± 2σ. → TẦNG 1.

• Tỉ lệ pixel sáng (cao hơn nền): vết μ +7.95 σ 5.71 (SE 0.48, KTC95 μ 7.02 … 8.89); nền μ +0.33 σ 1.58. Cohen d 1.8, AUC 0.92; ở ngưỡng p95 nền (z +3.15) bắt 78% vết. Phân bố vết KHÔNG chuẩn (lệch +0.3, nhọn -0.9) → dùng trung vị / phân vị, không dùng μ ± 2σ. Theo cáp: C1 μ +2.7 (σ 2.7), AUC 0.76 · C2 μ +13.0 (σ 5.3), AUC 0.99 · C3 μ +8.4 (σ 4.2), AUC 0.97. → TẦNG 2.

• Độ sáng chỗ sáng nhất (L* p90) (cao hơn nền): vết μ +3.45 σ 2.91 (SE 0.24, KTC95 μ 2.97 … 3.92); nền μ -0.33 σ 1.75. Cohen d 1.6, AUC 0.90; ở ngưỡng p95 nền (z +1.86) bắt 77% vết. Phân bố vết gần chuẩn. Theo cáp: C1 μ +1.5 (σ 2.5), AUC 0.74 · C2 μ +7.1 (σ 1.7), AUC 1.00 · C3 μ +2.4 (σ 1.0), AUC 0.94. → TẦNG 2.

• Độ sáng trung bình (L* tb) (cao hơn nền): vết μ +3.49 σ 4.01 (SE 0.34, KTC95 μ 2.83 … 4.15); nền μ -0.25 σ 1.60. Cohen d 1.2, AUC 0.85; ở ngưỡng p95 nền (z +1.86) bắt 65% vết. Phân bố vết KHÔNG chuẩn (lệch +0.7, nhọn +0.4) → dùng trung vị / phân vị, không dùng μ ± 2σ. Theo cáp: C1 μ +0.9 (σ 2.3), AUC 0.71 · C2 μ +8.7 (σ 3.1), AUC 1.00 · C3 μ +1.9 (σ 1.6), AUC 0.85. → TẦNG 2.

• Độ nhám (cao hơn nền): vết μ +3.64 σ 2.59 (SE 0.22, KTC95 μ 3.21 … 4.07); nền μ +0.01 σ 1.46. Cohen d 1.7, AUC 0.89; ở ngưỡng p95 nền (z +2.37) bắt 67% vết. Phân bố vết KHÔNG chuẩn (lệch +0.3, nhọn -0.8) → dùng trung vị / phân vị, không dùng μ ± 2σ. Theo cáp: C1 μ +4.2 (σ 3.4), AUC 0.82 · C2 μ +4.3 (σ 2.4), AUC 0.93 · C3 μ +2.8 (σ 1.6), AUC 0.92. → TẦNG 1.

• Năng lượng cạnh (cao hơn nền): vết μ +3.38 σ 2.44 (SE 0.20, KTC95 μ 2.98 … 3.78); nền μ -0.06 σ 1.46. Cohen d 1.7, AUC 0.89; ở ngưỡng p95 nền (z +2.18) bắt 65% vết. Phân bố vết gần chuẩn. Theo cáp: C1 μ +4.0 (σ 3.2), AUC 0.82 · C2 μ +3.9 (σ 2.0), AUC 0.94 · C3 μ +2.6 (σ 1.8), AUC 0.91. → TẦNG 1.

• Hướng vân lệch sợi (cao hơn nền): vết μ +5.97 σ 6.36 (SE 0.53, KTC95 μ 4.92 … 7.01); nền μ +0.23 σ 1.65. Cohen d 1.2, AUC 0.80; ở ngưỡng p95 nền (z +3.27) bắt 59% vết. Phân bố vết KHÔNG chuẩn (lệch +1.1, nhọn +2.2) → dùng trung vị / phân vị, không dùng μ ± 2σ. Theo cáp: C1 μ +3.7 (σ 5.8), AUC 0.67 · C2 μ +4.2 (σ 2.7), AUC 0.88 · C3 μ +8.8 (σ 7.4), AUC 0.84. → TẦNG 2.

• Độ vàng b* (thấp hơn nền): vết μ -1.50 σ 2.06 (SE 0.17, KTC95 μ -1.84 … -1.16); nền μ +0.20 σ 1.55. Cohen d -0.9, AUC 0.76; ở ngưỡng p95 nền (z -2.01) bắt 37% vết. Phân bố vết KHÔNG chuẩn (lệch +0.7, nhọn +5.0) → dùng trung vị / phân vị, không dùng μ ± 2σ. Theo cáp: C1 μ -0.5 (σ 2.1), AUC 0.65 · C2 μ -3.0 (σ 2.1), AUC 0.88 · C3 μ -1.2 (σ 1.3), AUC 0.77. → TẦNG 2.

• Độ đồng hướng vân (coh) (thấp hơn nền): vết μ -0.90 σ 3.43 (SE 0.29, KTC95 μ -1.47 … -0.34); nền μ -0.09 σ 1.51. Cohen d -0.3, AUC 0.60; ở ngưỡng p95 nền (z -2.66) bắt 32% vết. Phân bố vết KHÔNG chuẩn (lệch +0.1, nhọn -0.8) → dùng trung vị / phân vị, không dùng μ ± 2σ. Theo cáp: C1 μ -1.8 (σ 2.6), AUC 0.72 · C2 μ +3.1 (σ 2.0), AUC 0.12 · C3 μ -3.0 (σ 2.3), AUC 0.83. → LOẠI.

• Tỉ lệ pixel tối (thấp hơn nền): vết μ -0.67 σ 1.58 (SE 0.13, KTC95 μ -0.93 … -0.41); nền μ -0.01 σ 1.49. Cohen d -0.4, AUC 0.65; ở ngưỡng p95 nền (z -2.27) bắt 11% vết. Phân bố vết KHÔNG chuẩn (lệch +1.3, nhọn +2.4) → dùng trung vị / phân vị, không dùng μ ± 2σ. Theo cáp: C1 μ +0.5 (σ 0.9), AUC 0.38 · C2 μ -1.6 (σ 0.9), AUC 0.80 · C3 μ -0.9 (σ 1.8), AUC 0.76. → LOẠI.

KẾT LUẬN CHỌN CHỈ TIÊU:

  TẦNG 1 (nhận dạng chính, dùng chung mọi cáp): Độ nhám, Năng lượng cạnh, Góc trục vết lệch sợi

  TẦNG 2 (hỗ trợ / xác nhận, ngưỡng theo cáp): Tỉ lệ pixel sáng, Độ sáng chỗ sáng nhất (L* p90), Độ sáng trung bình (L* tb), Hướng vân lệch sợi, Độ vàng b*

  LOẠI (không tách được): Độ đồng hướng vân (coh), Tỉ lệ pixel tối

KHÁC NHAU THEO CÁP (μ z của vết):

  C1: chỉ tiêu mạnh nhất Năng lượng cạnh AUC 0.82 (μ +4.0) · Độ nhám AUC 0.82 (μ +4.2) · Tỉ lệ pixel sáng AUC 0.76 (μ +2.7)

  C2: chỉ tiêu mạnh nhất Độ sáng trung bình (L* tb) AUC 1.00 (μ +8.7) · Độ sáng chỗ sáng nhất (L* p90) AUC 1.00 (μ +7.1) · Tỉ lệ pixel sáng AUC 0.99 (μ +13.0)

  C3: chỉ tiêu mạnh nhất Tỉ lệ pixel sáng AUC 0.97 (μ +8.4) · Độ sáng chỗ sáng nhất (L* p90) AUC 0.94 (μ +2.4) · Độ nhám AUC 0.92 (μ +2.8)

LIÊN KẾT BẢNG ĐẶC TÍNH KỸ THUẬT (Andy Tin #1175): kết luận này đã ghi vào configs/tieu_chuan_ky_thuat.yaml — dòng gốc T2-K1 + bang_loi scratch (góc · z_nham · z_canh = TẦNG 1 chính; z_ti_sang · z_L_p90 · z_L_tb · z_lech_huong · z_b = TẦNG 2 phụ; luat_2_trong_5; z_coh LOẠI), trạng thái CHỜ ANDY REVIEW → xem docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx sheet '2 Dac tinh loi' (lớp Scratch) và sheet '10 Tat ca dong' (T2-K1).

Giới hạn: 24 vết / 142 mask (mask chỉ video 01 mỗi cáp); box trong cùng vết tương quan (các khung liền nhau) → SE / KTC lạc quan; nền là cửa sổ cỡ box (lớn hơn mask); đo trên mask chuyên gia — chưa kiểm trên vùng máy tạo; chưa kiểm cáp mới (ALN-279 cổng 1).
