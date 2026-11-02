# Andy 2026-11-01 — QĐ 79: N1 dùng `gpt-6.1-sol`, khoá OpenAI ở LVL `docs/.env`, cho viết code + thử khô

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 11). Nguyên văn Andy:
- #502: **"vào .env của linvue lấy open api key"**
- #503: **"ok"** — trả lời 2 câu Claude hỏi ngay trước: (1) "Dùng `gpt-6.1-sol`?" (2) "Cho tôi viết `config.yaml` + `n1.py` + test đỏ trước, rồi chạy thử khô 5 đơn vị (khoảng 10 lượt gọi, vài xu) để đo token?"

Cách hiểu của Claude (không phải lời Andy):
- Model N1 = `gpt-6.1-sol` (LVL-EXP-037 `config.yaml` dòng 19).
- Khoá đọc **lúc chạy** từ `D:\LineVue_Label\docs\.env` (dòng `API Key = …`); không in, không chép vào `D:\AutoLine`, không ghi log.
- README ALN-EXP-017 → **APPROVED cho phần code + thử khô**; **lượt chính thức chưa được phép** tới khi Andy đặt trần USD (README §2.4) — code chặn khi config chưa có đơn giá + trần.
