# QĐ 366 — Stage 0 lô 2: xếp hạng "NGHI NẶNG" theo ngưỡng EXP-140 v0.4 (Andy Tin #2049, 2026-11-16, phiên 56)

Bối cảnh: EXP-140 v0.4 (QĐ 365) — vết đo bằng SAM 3 trong box nháp B: NẶNG ↔ (CHẤP NHẬN + SẠCH) AUC 0,80 (tổng diện tích vết, ngưỡng 3,6 sợi²) / 0,79 (bề rộng vết dày nhất p90, ngưỡng 0,35 sợi); theo luật đặt trước (0,70–0,85) → **xếp hạng, không lọc**. Claude đề xuất áp cho lô 2 (Tin #2046 kết quả · #2047 "duyệt" = Andy xét nhóm nghi nặng trước) → Andy Tin #2049: **"ok"**.

## Quyết định
1. Stage 0 **lô 2** = 20 ảnh mới (`stage1_lo.py chon --lo X113V2 --seed 1132`) → nháp B (QĐ 311) → lớp gợi ý DINOv2 → SAM 3 đo vết trong box.
2. Cờ **box nghi nặng** = vết rộng p90 ≥ 0,35 sợi · **ảnh nghi nặng** = tổng diện tích vết ≥ 3,6 sợi² hoặc có box nghi nặng. Nghi nặng **xếp đầu**, không ẩn / xoá box nào.
3. Sau lô 2: so lô 1 (136 box · 47 s / ảnh · Đúng 83 %) — công + tỉ lệ đúng nhóm nghi nặng → quyết lọc hay giữ xếp hạng.
