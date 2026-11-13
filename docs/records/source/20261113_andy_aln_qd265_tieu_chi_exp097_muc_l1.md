# QĐ 265 — Tiêu chí mới cho ALN-EXP-097: ĐẠT mức L1 (máy gợi ý lớp, người xác nhận) = scratch P ≥ 0,60 và R (tự nhận + báo) ≥ 0,60 (Andy Tin #1253, 2026-11-13, phiên 43)

Bối cảnh: Claude báo kết quả EXP-097 (Tin #1249): scratch P 0,61 (cả nền) · 0,84 (trong vết) · R tự nhận 0,43 · R tự nhận + báo 0,65 → KHÔNG ĐẠT theo §4 (P ≥ 0,90, R ≥ 0,85; tiêu chí Claude viết, Andy duyệt QĐ 263).

Nguyên văn Andy:
> *"097 chữ ký, tính cả nền 0,61 0,43 0,65 0,50 cao hơn rất nhiều vì sao đặt ngưỡng này cao vậy? chỉnh lại chấp nhận thì sao"* (Tin #1250)
> *"p là xác xuất? p 90 là 10 lỗi sót 1 lỗi?"* (Tin #1251)
> *"hiện nay linevue precision cao nhất o.3 vì sao đặt nghưỡng 0.9"* (Tin #1252)

Claude (Tin #1252): ngưỡng 0,90 chép kiểu "máy tự nhận không người xem" (L2 / L3), không neo vào đường cơ sở (baseline); 0,30 (tìm vết) ≠ 0,61 (gọi lớp trên vết) — 2 bước khác nhau. Đề xuất: ĐẠT mức L1 (máy gợi ý lớp, người xác nhận mọi box) khi scratch P ≥ 0,60 và R (tự nhận + báo) ≥ 0,60; giữ P ≥ 0,90 cho máy tự nhận không người. "Andy duyệt tiêu chí mới này không?"

> *"đồng ý"* (Tin #1253)

Quyết định:
1. EXP-097 thêm tiêu chí **sửa sau kết quả** (ghi rõ, không xoá tiêu chí cũ): **ĐẠT mức L1** = scratch P ≥ 0,60 VÀ R (tự nhận + báo) ≥ 0,60. Mức tự nhận không người (L2 / L3) giữ P ≥ 0,90 · R ≥ 0,85.
2. Kết quả số không đổi. Theo tiêu chí mới: **scratch ĐẠT mức L1** (P 0,61 · R+báo 0,65); 6 lớp còn lại theo tiêu chí cũ của từng lớp (P ≥ 0,75) — chỉ spaced (0,97) và welded (0,75) đạt.
3. Giới hạn ghi kèm: chữ ký không chuyển cáp (bỏ-1-cáp P 0,25) → dùng cho cáp đã có nhãn hoặc sau hiệu chỉnh vài ảnh; P trên box RF (sau RF) chưa đo.
4. QĐ này **chỉ đổi tiêu chí kết luận EXP-097**; đưa chữ ký vào BANG_CHINH / pipeline chưa nằm trong QĐ (hỏi riêng — CA-034).
