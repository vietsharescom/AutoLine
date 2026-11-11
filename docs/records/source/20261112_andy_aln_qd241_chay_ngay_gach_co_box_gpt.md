# QĐ 241 — Chạy ngay EXP-083: kiểm box GPT bằng RF + bảng đặc tính (gạch bỏ / gắn cờ người xem), README viết ngay sau
Ngày: 2026-11-12 (giờ Andy UTC−5) | Nguồn: tin nhắn Andy trong phiên Claude Code

## Lời Andy nguyên văn
Andy: "kết quả gpt sau detect sẽ xuất ra là toạ độ box phải không? ví dụ gpt xuất 10 boxxes , claude thì dựa trên bản thân claude tự detect và áp theo rule sau đó so sánh với gpt. phần nào gpt sai thì gạch bỏ , phần nào cần lable cho human review lại thì gắn cờ"
Claude đề xuất luồng: RF đồng ý → giữ · RF không thấy + cờ "không thấy vết / mốc" → gạch · RF không thấy + không cờ → gắn cờ người xem; hỏi "Andy có cho chạy ngay EXP-083 không?"
Andy: "chạy ngay"

## Quyết định
- Chạy EXP-083 ngay theo ngoại lệ QĐ 109 như QĐ 237 / 239 / 240: chạy trước, README + kết quả viết ngay sau.
- "Người kiểm" = RF-DETR + 2 cờ bảng (T2-S15, T2-S16), không gọi Claude / GPT API (QĐ 201, 0 USD).
- Dữ liệu pilot OOF + Q4; so với B0 và chỉ RF (EXP-082). Không train, không E3, không đổi `stage1_nhap.yaml`.
