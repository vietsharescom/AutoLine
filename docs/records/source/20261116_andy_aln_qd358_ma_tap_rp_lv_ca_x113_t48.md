# QĐ 358 — Bổ sung mã tập RP-LV-v1 + CA-LV-x113 vào FID-002 v0.7; T48 dùng lại RP-HY-v1 của EXP-139 (Andy Tin #1953–#1955, 2026-11-16, phiên 55)

Bối cảnh: Andy Tin #1953 *"rà cập nhật còn thiếu sót gì không? tính đồng bộ của nguyên package này cần kiểm tra có gì liên quan."* → Claude rà gói GT, tìm 2 thiếu sót cần quyết: (1) T48 (Hydro Pixel GT) chồng EXP-139 Bước 1H — cùng xây Reference Hydro, hai cách khác nhau; (2) FID-002 §3.2 chưa có mã cho Reference LineVue của EXP-139 và nhãn pilot EXP-113. Tin #1954 "close" (đóng Word) · Tin #1955 **"ok"** (đồng ý khuyến nghị).

## Quyết định
1. **RP-LV-v1** = tập con (TR-LV + CA-LV-old), 30–50 ROI EXP-139, Reference LineVue verify chéo nguồn, **chặn train**, không phải Gold.
2. **CA-LV-x113** = tập con (TR-LV + CA-LV-old), nhãn đo quy chuẩn vẽ EXP-113 (30 pilot + ~100 xác nhận), **chặn train**, không Gold.
3. **RP-HY-v1 tạo ở EXP-139 Bước 1H (T47); T48 dùng lại**, chỉ mở rộng sau cổng Hydro — không xây Reference Hydro lần hai.

Ghi vào: FID-002 v0.7 §3.2 / §3.3 · EXP-113 v1.1 §2.13 (f) · TASK v0.2 T48. Gói GT vẫn DRAFT, Andy duyệt một lần (ALN-339).
