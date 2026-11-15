# QĐ 308 — Điền sẵn "vùng li ti" (DENSE_REGION) mức L1 cho box có cờ (Andy Tin #1561, 2026-11-14, phiên 48)

Bối cảnh: ALN-313 câu (b). Cờ "nghi vùng li ti" B ≥ 0,19 sợi ở T 70 (EXP-115 §9) trên 34 ô: TP 8 · FP 5 · FN 1 · TN 20 → R 0,89 · P 0,62 · F1 0,73 (bỏ-1-video 0,56 / 0,56).
Andy (Tin #1560): *"vậy là tốt!, tại sao không đề xuất luôn là vùng liti? nếu không gắn cờ thì sẽ có 5 box dư reviewer xoá tốn công? còn gằn cờ thì như thế nào?"*
Claude đề xuất (Tin #1560): box có cờ → máy điền sẵn kiểu DENSE_REGION, người xác nhận / sửa (L1, QĐ 119). 5 FP không phải box xoá — là scratch thật, người chỉ đổi kiểu sang "1 vết". Công trên 34 ô: 14 lần quyết (cờ chỉ xếp hàng) → 6 lần sửa (điền sẵn); ước bỏ-1-video ~8.

Nguyên văn Andy:
> *"ok"* (Tin #1561)

Quyết định:
1. Box scratch qua cổng QĐ 304 có **B ≥ 0,19 sợi (T 70)** → máy **điền sẵn kiểu DENSE_REGION (vùng li ti)**, mức **L1**: người bấm xác nhận hoặc đổi sang "1 vết".
2. Thay phần "b1 vùng li ti tạm người xem" của QĐ 304 / cây gom QĐ 302.
3. Không tự gán (L2 / L3) tới khi kiểm trên video mới (V4) đạt.
4. ALN-313 đóng.
