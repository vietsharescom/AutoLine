# QĐ 244 — Lô nhỏ: Claude tự nhìn ảnh + áp bảng đặc tính kỹ thuật (luật đơn vị sợi), chấm với nhãn pilot
Ngày: 2026-11-12 (giờ Andy UTC−5) | Nguồn: tin nhắn Andy trong phiên Claude Code

## Lời Andy nguyên văn
"thử nghiệm áp "đặc tính kỹ thuật vào với khả năng của riêng claude" làm cho tôi lô nhỏ đánh giá khả năng"

## Quyết định
- Làm ngay EXP-086 (ngoại lệ QĐ 109 như QĐ 237 / 239–243: chạy trước, README sau).
- Claude nhìn ảnh trong phiên (Read, không API), áp các dòng bảng `configs/tieu_chuan_ky_thuat.yaml` ghi sẵn TRƯỚC khi nhìn (luat_ap_dung.md); ảnh lưới có thước 1 sợi.
- 5 ảnh pilot Claude chưa thấy nhãn: P12, P14, P15, P16, P17 (P01–P11, P13 đã thấy). Box khoá sha trước khi chấm; so EXP-085 (không bảng), B0, chỉ RF. Không train, không E3, 0 USD.
