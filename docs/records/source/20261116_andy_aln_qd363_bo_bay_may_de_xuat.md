# QĐ 363 — Bỏ đề xuất bẫy: trang verify Stage 0 chỉ có đề xuất máy thật (Andy Tin #2016, 2026-11-16, phiên 56)

Bối cảnh: QĐ 360 / 361 / 362 đưa "đề xuất bẫy" ≈ 20 % vào lượt verify EXP-113 để đo neo. Gói V1 (G2) dựng 143 đề xuất có 27 bẫy. Andy Tin #2011 *"tại sao tốn thời gian vào đây nhiều quá"*; Claude nhận đi vòng (EXP-113 không còn cổng chặn, 20 ảnh verify = lượt chạy Stage 0). Andy Tin #2016: **"không cần thử mù nữa. máy đề xuất luôn"**.

## Quyết định
1. **Bỏ bẫy** khỏi lượt verify: gói `runs/ALN-EXP-113/verify_v1/` dựng lại với tỉ lệ bẫy 0 → **136 đề xuất nháp B thật** + lớp gợi ý (run-20261116t211904z-da0e10). QĐ 360 mục 2 / QĐ 361 phần bẫy **hết hiệu lực**; không đo "tỉ lệ bắt bẫy".
2. Lượt verify 20 ảnh = **lượt chạy Stage 0** (máy đề xuất → người xác nhận / sửa → nhãn + công người), không phải thử nghiệm quy chuẩn.
3. Code bẫy (`nhan_verify_de_xuat.py` · `bay.json`) giữ nguyên, không dùng (tỉ lệ 0) — bật lại chỉ khi có QĐ mới.

Ghi vào: EXP-113 README (lịch sử) · TASK v0.2 §6b0 · backlog ALN-345 · sổ cái SC-20261116-27.
