# QĐ 242 — Claude tự dò bề mặt cáp bằng pixel + bảng đặc tính (không GPT, không RF), làm lô mẫu pilot cho Andy xem
Ngày: 2026-11-12 (giờ Andy UTC−5) | Nguồn: tin nhắn Andy trong phiên Claude Code

## Lời Andy nguyên văn
"claude tự detect bề mặt cáp biết được pixel trên cáp từng đốm nhỏ là gì ? mold hay scratch...và claude đã làm ra được bảng đặc tính kỹ thuật. claude tự làm cho tôi lô mẫu trên pilot tôi xem"

## Quyết định
- Làm ngay EXP-084 (ngoại lệ QĐ 109 như QĐ 237 / 239 / 240 / 241: chạy trước, README sau).
- Bộ dò chỉ dùng pixel ảnh + mask dải cáp + số trong bảng `configs/tieu_chuan_ky_thuat.yaml` (đọc theo mã dòng): tìm đốm lệch so với nền → gắn lớp theo cây quyết định EXP-081 (scratch · deposit · crushed · mốc / bụi).
- Lô mẫu pilot T11 (23 ảnh) có hình cho Andy xem; chấm với nhãn pilot chỉ để báo số (không chỉnh ngưỡng theo nhãn). 0 USD, không GPT / RF, không train, không E3.
