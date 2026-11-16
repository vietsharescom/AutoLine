# QĐ 344 — Prompt GPT CLASSIFICATION v2 (ô 16) máy sinh từ Sổ đặc tính V3, cấu trúc 6 phần + lớp đóng + kiểm chéo mô tả (Andy Tin #1805, 2026-11-15, phiên 52)

Bối cảnh: Tin #1801 / #1802 — Claude tra kết quả cũ: hỏi tự do → 38 tên lộn xộn, chỉ 2 / 198 box dùng đúng tên lớp (RPT-027); danh sách lớp đóng + định nghĩa ngắn (M1) tốt nhất cho gọi tên; GPT trả thuộc tính → luật suy lớp FAIL 0,252 (EXP-017); đổi prompt không giúp tìm vết (RPT-013). Đề xuất cấu trúc 6 phần + enum bắt buộc + mô tả tự do quy qua từ điển để kiểm chéo.

Nguyên văn Andy:
> *"ok cấu trúc này để Claude viết goi_ten_v2.yaml, má…"* (Tin #1805)

Đã làm:
1. `scripts/sinh_prompt_goi_ten.py` → `configs/prompts/goi_ten_v2.yaml` (v2.0.0) + `goi_ten_v2.schema.json`: 6 phần (1 vai trò + hồ sơ cáp DT01 · 2 nhiệm vụ · 3 Class Card DT03 lớp đóng + âm + thang mức · 4 cặp lớp khó DT08 · 5 cách đọc Feature Card DT07 (chỉ biến thể B) · 6 đầu ra JSON strict: `lop` enum 11 nhãn (8 lớp + OTHER + NON_DEFECT + UNCERTAIN) + `mo_ta` tự do tiếng Anh + `feature_ids`). Khoá: prompt_version · sha từng phần · sha Spec Pack nguồn.
2. `autoline.ten_lop.kiem_cheo(lop, mo_ta)`: mô tả → từ điển DT04 → lệch lớp đã chọn = CONFLICT_REVIEW (Verification 4b) + test.
3. Prompt cũ `configs/prompts/vlm_*.yaml` (7 lớp Hydro, FID-014) giữ để truy vết, không dùng cho EXP-134.
Ghi chú: định nghĩa LONG_SCRATCH "chạy DỌC hướng sợi" trong Class Card vẫn đang chờ Andy quyết (T29 — mâu thuẫn số đo Hydro 140 / 140 lệch > 10°).
