# QĐ 249 — Thử cùng lúc GPT + RF tìm box, Claude áp bộ luật duyệt — trên dữ liệu Hydro
Ngày: 2026-11-12 (giờ Andy UTC−5) | Nguồn: tin nhắn Andy trong phiên Claude Code

## Lời Andy nguyên văn
Claude báo: RF p23_hydro1 khởi tạo từ model Auto_Label đã train trên Hydro → RF trên Hydro không công bằng; đề xuất chỉ GPT + Claude.
Andy: "thử nghiệm cùng lúc gpt claude rf áp dụng rule cho data hydro"

## Quyết định
- Làm ngay EXP-091 (ngoại lệ QĐ 109 như QĐ 237 / 239–248: chạy trước, README sau), GỒM RF theo lời Andy; mọi số có RF ghi cảnh báo "RF có thể đã học khung này".
- GPT = câu trả lời đã lưu EXP-019 (goi_hy.jsonl, v2.2 zoom ×1) — không gọi GPT mới. RF p23_hydro1_s0 chạy GPU máy trên dải cáp Hydro.
- 5 khung Hydro E1 nhóm "chua_xem", chọn bằng seed (Claude không xem nhãn trước). Claude duyệt hợp box (nguồn g / r / b) bằng bộ luật EXP-086 đã sửa theo EXP-090: khi trùng giữ box to hơn, bỏ luật 9.
- Số chính Hydro: IoU 0,5 (QĐ 161), kèm 0,3. Không train, không E3, 0 USD.
