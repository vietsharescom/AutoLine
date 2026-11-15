# QĐ 337 — Từ nay không được sai: mọi tài liệu kiến trúc link đúng + cập nhật hai bảng; bảo đảm bằng MÁY KIỂM báo ở mỗi tin (Andy Tin #1750, 2026-11-15, phiên 51)

Bối cảnh: rà soát Tin #1749 tìm 10 chỗ sai / sót với DATASET_TABLE + Sổ đặc tính từ kiến trúc mới (QĐ 319): D1 EXP-134 nhãn cũ (đã sửa) · D2 EXP-119 / 120 loader cũ (hình học trùng — số không sai) · D3 bộ nhãn EXP-118 chưa đăng ký · D4 SRS / SAD / TASK / FID không trỏ DATASET_TABLE · S1 sổ cũ (đã sửa) · S2 FID-026 / `vlm_gateway` / EXP-134 dùng bộ trạng thái riêng (VALIDATED / DESCRIPTIVE_ONLY …) khác 7 bậc của sổ · S3 EXP-134 A1 đặc tính tự viết · S4 kết quả EXP-114…118 chưa vào sổ · S5 SRS / SAD / TASK không trỏ sổ / `feature_id` · S6 Word RPT-046 v1.6 cũ.

Nguyên văn Andy:
> *"andy yêu cầu từ đây về sau không được sai nữa, toàn bộ tài liệu kiến trúc phải link đúng và được cập nhật. đã làm chưa? và làm thế nào ghi vào claude.md có đảm bảo là không bị miss"* (Tin #1750)

Quyết định:
1. Sửa đủ 10 chỗ trong cùng đợt (D1–D4 · S1–S6).
2. **Một bộ trạng thái đặc tính duy nhất = 7 bậc của sổ** (`CANDIDATE … FINAL` + `quyen_dung`); "phiếu có thẩm quyền" ở Decision Policy = trạng thái có quyền tối đa `xep_hang` / `quyet_dinh` (≥ THRESHOLD_VALIDATED). Bỏ bộ tên VALIDATED / DESCRIPTIVE_ONLY / UNVALIDATED / OUT_OF_DOMAIN (ngoài miền = cờ riêng).
3. **Bảo đảm không miss = máy, không chỉ chữ:** `scripts/check_docs.py` thêm kiểm "hai bảng" (tài liệu kiến trúc + FID / EXP mới phải link DATASET_TABLE và Sổ đặc tính; không dùng tên trạng thái ngoài 7 bậc; script EXP mới không đọc thẳng tệp nhãn khoá; sổ không cũ) → **dòng cảnh báo ở MỖI tin** (hook `session_digest --line`, như "Sổ cái thiếu") + test. CLAUDE.md ghi luật + chỉ chỗ máy kiểm.
