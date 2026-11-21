# QĐ 397 — Gom box RF điểm thấp thành BOX VÙNG + bổ sung tiêu chuẩn từ #2674 (Andy, phiên 68, 2026-11-20)

Bối cảnh: Tin #2674 — OP03-04: vùng xước nhẹ dày đặc (box 1 + vùng 2) và 2 vùng mài mòn lớn (6, 7) máy không hiện. Claude đo: RF CÓ thấy cả 3 vùng (điểm 0,05–0,12) nhưng bị `top_k: 7` (QĐ 311) cắt; đề xuất gom box điểm thấp chồng nhau thành 1 box vùng.

Nguyên văn Andy (Tin #2675):
> *"đồng ý và bổ sung #2674"*

## Quyết định (chỉ phần đã trình — CA-034)
1. **Gom vùng** (`scripts/gom_vung.py` · `configs/gom_vung_v0.yaml` v0.2): box ngoài top-k điểm ≥ 0,04, không trùng box đang hiện, chồng nhau ≥ 3 box → 1 box vùng lớp UNCERTAIN (người gán lớp); giữ `top_k: 7` QĐ 311. Áp lên CVAT task 63 / 64 (OP02 / OP03) cho ảnh chưa xác nhận.
2. **Bổ sung tiêu chuẩn #2674** (`configs/ref018_v3/defect_spec.yaml`):
   - xước nhẹ dạng đốm sát nhau = **vùng dày đặc** (REF-016 V8) — đo bằng VẠCH SÁNG MẢNH (không phải vết tối: lý do EXP-072 không ra ngưỡng); OP03-04: 5,0–6,4 vạch / sợi² ↔ mặt cáp 2,3 — ngưỡng chưa đặt (1 ảnh);
   - xước rời **dài < 3 sợi → chấp nhận** (box 3 / 4 / 5);
   - **mài mòn vùng** sáng (L* p90 80–85 ↔ 56), nhám ×2, vân còn (coh 0,97–0,98) = mức nhẹ.
Không gồm: đổi top_k · đổi luật không đạt (QĐ 396).
