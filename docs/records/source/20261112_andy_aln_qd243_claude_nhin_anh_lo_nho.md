# QĐ 243 — Thử lô nhỏ: Claude tự nhìn ảnh trong phiên Claude Code (công cụ Read), đặt box + gọi lớp, chấm với nhãn pilot
Ngày: 2026-11-12 (giờ Andy UTC−5) | Nguồn: tin nhắn Andy trong phiên Claude Code

## Lời Andy nguyên văn
Claude đề xuất: "Claude tự nhìn 5 ảnh pilot, đặt box và gọi tên lớp, rồi chấm với nhãn bằng cùng thước P / R / F1 như B0 và chỉ RF."
Andy: "thử cho tôi lô nhỏ thử nghiệm khả năng của claude Trong phiên Claude Code này (Claude mở ảnh bằng công cụ Read, như lúc xem các tấm hình hôm nay)"

## Quyết định
- Làm ngay EXP-085 (ngoại lệ QĐ 109 như QĐ 237 / 239–242: chạy trước, README sau).
- 5 ảnh pilot Claude CHƯA xem nhãn (bỏ P01–P06 đã thấy ở EXP-084, P13 ở EXP-083). Claude chỉ xem ảnh + lưới toạ độ, không mở nhãn tới khi chấm; box ghi ra tệp trước khi chấm.
- Không gọi API (không GPT, không Anthropic API), không train, không E3. Chấm IoU 0,3 như EXP-082, so B0 + chỉ RF trên cùng 5 ảnh.
