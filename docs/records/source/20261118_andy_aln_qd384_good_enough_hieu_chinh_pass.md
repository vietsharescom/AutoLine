# QĐ 384 — Good enough lượt hiệu chỉnh (GE20): Andy chấp nhận PASS để đi tiếp; ngưỡng do James hiệu chỉnh sau (Andy Tin #2460, 2026-11-18, phiên 64)

Bối cảnh: Andy cần chạy qua khối Good enough (lưu đồ ô 28–35) cho meeting (Tin #2447 / #2454). Lượt vẽ mù GE20 (20 ảnh Gold `_14`, Andy vẽ 16 ảnh / 37 vết, box máy nháp B ẩn) cho cổng 1 R@IoU 0,3 = 17 / 37 = **0,46** · P 0,16 · R@0,5 0,14 (mức đạt tạm 0,65); cổng 2 công lô OP04 = 54,7 s / ảnh (mức tạm 28 s). Thước FID-000 (`cong_gt.py`) cho tổng NOT_EVALUABLE (không phải Test Gold, không có tập đo công). Andy phát hiện video `_14` là ống kim loại, không phải cáp (Tin #2458). Nguồn số: `runs/GOOD_ENOUGH/ge20_cong1.json` · `runs/GOOD_ENOUGH/ge_20261118_so_da_co.json` · sổ cái SC-20261118-20 / 21.

Nguyên văn Andy (Tin #2460):
> *"andy chấp nhận cho test này pass đề đi tiếp. claude đề xuất. vì đây là test hiệu chỉnh . jame phải là ngưởi trực tiếp hiệu chỉnh sau này. tôi cần test"*

## Quyết định
1. Lượt Good enough GE20 là **test hiệu chỉnh (calibration)**, không phải nghiệm thu. Andy **chấp nhận PASS** để đi tiếp (ô 35 → đi tiếp theo luồng), theo quyết định Andy — **số đo giữ nguyên** (R 0,46 · P 0,16 · công 54,7 s / ảnh), không sửa số, không đổi mức đạt.
2. **Mức đạt / ngưỡng Good enough (0,65 · 28 s) là TẠM**; **James hiệu chỉnh trực tiếp sau này** (người có thẩm quyền về chuẩn khách). Claude không tự nâng / hạ mức.
3. Ghi trạng thái theo đúng mức: `PASS (Andy chấp nhận — hiệu chỉnh)` ≠ `nghiệm thu chính thức`. `nghiem_thu_chinh_thuc = false`; RELEASE / bàn giao khách (ô 53–54) vẫn cần nghiệm thu chính thức trên video cáp mới (T45).
4. Gold `_14` (ống kim loại) không dùng làm bằng chứng nghiệm thu cáp — giữ ở vai thử quy trình (Andy đã dùng cho lượt này).

Áp dụng: sổ cái SC-20261118-22 · TASK v0.2 T36 · `runs/GOOD_ENOUGH/`.
