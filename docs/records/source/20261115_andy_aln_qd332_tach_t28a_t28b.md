# QĐ 332 — Tách T28 thành T28a (VLM Gateway Foundation, làm ngay) và T28b (Decision Policy Integration, sau FID-023 / 024 / 025) (Andy Tin #1728, 2026-11-15, phiên 51)

Bối cảnh: QĐ 331 duyệt FID-026 v0.3; Claude code xong phần nền (`vlm_gateway.py`, 18 test, 0 USD) và ghi việc tách T28a / T28b chưa được duyệt như đổi kế hoạch (TASK §6d vấn đề 2).

Nguyên văn Andy (dán + viết):
> *"2. Tách thành T28a và T28b · T28a — VLM Gateway Foundation · Làm ngay, không cần chờ FID-024/025."*
> *"T28b — Decision Policy Integration · Làm sau khi FID-023, FID-024 và FID-025 có interface ổn định."* (Tin #1728)

Quyết định:
1. **T28a — VLM Gateway Foundation**: schema tên khoá · adapter · ngân sách · top-k · log · bảng luật `quyet_dinh` chạy với đầu vào test — **làm ngay** (đã code 15/11, 18 test).
2. **T28b — Decision Policy Integration**: nối `quyet_dinh` với candidate thật (FID-023 Candidate Store), đặc tính có `validity_status` (FID-024 Feature Engine) và hồ sơ cáp / miền (FID-025) — **chỉ làm khi 3 FID đó có interface ổn định**.
