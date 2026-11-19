# QĐ 393 — Duyệt làm RPT-056 Giai đoạn 4 (ALN-371, tầng G — gọn quy tắc + quản trị chỉ dẫn & bias) (Andy Tin #2567, 2026-11-19, phiên 66)

Bối cảnh: RPT-056 v0.3 (QĐ 390) — lộ trình §F.4 mỗi giai đoạn Andy duyệt riêng. GĐ 1 xong (QĐ 392). Andy Tin #2565 cho thêm backlog GĐ 2 / 3 / 4 (ALN-369 / 370 / 371); Tin #2566 hỏi "ALN-371 là gì" — Claude giải thích 5 phần (Sổ quy tắc · phát hiện trùng / xung đột · quản trị memory · ngân sách ngữ cảnh · bias audit trong `end`), khuyến nghị làm GĐ 4 trước GĐ 2.

Nguyên văn Andy:
> *"đồng ý ALN-371 (GĐ 4, tầng G)"* (Tin #2567)

## Quyết định
Làm ALN-371 = RPT-056 §F.4 GĐ 4 + §H.4 / §H.5: Sổ quy tắc `configs/quy_tac.yaml` (4 trường G) · máy phát hiện trùng / xung đột · quản trị memory · ngân sách ngữ cảnh tự nạp · bias audit hai chiều trong `end`. 0 USD.

Không thuộc QĐ này (theo lời giải thích Tin #2566 Andy đã đồng ý): **bỏ / gộp quy định cụ thể vẫn do Andy duyệt** — Claude lập danh sách đề xuất; sửa CLAUDE.md toàn cục (tệp riêng Andy) chỉ đề xuất · GĐ 2 / 3 (ALN-369 / 370) duyệt riêng · commit / push.
