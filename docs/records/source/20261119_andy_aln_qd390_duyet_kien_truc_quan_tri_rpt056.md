# QĐ 390 — Duyệt kiến trúc quản trị và kiểm soát AI ALN-RPT-056 v0.3 (Andy Tin #2554, 2026-11-19, phiên 65)

Bối cảnh: Andy Tin #2541 / #2542 yêu cầu tư vấn kiến trúc theo nguyên tắc "AI suy luận, máy kiểm soát, bằng chứng xác minh, con người quyết định" → RPT-056 v0.1; Tin #2547 tích hợp ALN-361 (tầng G) → v0.2; Tin #2550 nguyên tắc tự phát hiện sai lệch; Tin #2552 "bổ sung" → v0.3. Claude giải thích quyết định 1 (Tin #2553).

Nguyên văn Andy:
> *"Không chỉ xây dựng Claude Code làm việc đúng quy trình AUTOLINE, mà xây dựng một hệ thống có khả năng phát hiện khi chính Claude, dữ liệu đầu vào hoặc cơ chế quản trị đang tạo ra sai lệch."* (Tin #2550)
>
> *"1 ok"* (Tin #2554 — trả lời quyết định 1 của RPT-056 v0.3)

## Quyết định (đúng phạm vi quyết định 1 — CA-034)
1. **Duyệt kiến trúc** [ALN-RPT-056 v0.3](../reports/ALN-RPT-056_20261119_TU_VAN_KIEN_TRUC_QUAN_TRI_CLAUDE/README.md): 6 tầng A–F (AI · tri thức dự án · quy trình · kiểm soát thực thi · đảm bảo chất lượng · thẩm quyền Andy) + **tầng G cắt ngang** (quản trị chỉ dẫn & bias) + **§I ba nguồn sai lệch tự phát hiện** (Claude · dữ liệu đầu vào · cơ chế quản trị) + **một Sổ quy tắc máy đọc**.
2. Đây là **hướng thiết kế**, chưa phải lệnh triển khai: không đổi code / quy định / cài đặt bởi QĐ này. Mỗi giai đoạn (RPT-056 §F.4 GĐ 1–4) Andy duyệt riêng.

## Còn chờ Andy (không thuộc QĐ này)
- Quyết định 2 — S2: giữ hay bỏ cho phép sẵn `git commit*` / `git add*` (`~/.claude/settings.json`).
- Quyết định 3 — luật phân xử "hỏi ↔ làm".
- Quyết định 4 — làm GĐ 1 ngay không (gồm sửa dòng nhắc hàng đợi `session_digest.queue()`).
