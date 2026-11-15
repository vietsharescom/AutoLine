# QĐ 315 — Duyệt quy trình 7 bước cold start → Stage 1 cho khách / miền mới làm thiết kế chuẩn (ALN-CONS-071 §2), ghi vào ALN-RPT-046 §3.0 (Andy Tin #1618, 2026-11-14, phiên 48)

Bối cảnh: CONS-071 §4 mục 2. Claude giải thích (Tin #1617) 7 bước: (1) nhận data — khoá hash, manifest khách / cáp / camera / ánh sáng, chia theo video · (2) so hồ sơ nền (median + MAD) → MATCH / NEAR_MATCH / AMBIGUOUS / OUT_OF_DOMAIN / COLD_START; AMBIGUOUS / COLD_START không áp ngưỡng cũ · (3) class card + prompt có phiên bản · (4) chọn 3 tập trước khi ai xem: phát triển · hiệu chỉnh · gold (không train, không chọn ngưỡng) · (5) nháp RF 1 lớp + pixel tìm vùng, Qwen / DINOv2 chỉ gọi lớp trên vùng RF · (6) người xác nhận theo V4, log thời gian · (7) cổng good enough trên gold, công người là chính → PASS_LIMITED / INCONCLUSIVE / FAIL. "Code / chạy từng bước vẫn cần README duyệt riêng."

Nguyên văn Andy:
> *"ok"* (Tin #1618, trả lời "Andy duyệt thì trả lời duyệt 2")

Quyết định:
1. **Chỉ duyệt mục 2** — quy trình 7 bước là **thiết kế chuẩn** cho khách / miền mới; ghi vào ALN-RPT-046 §3.0. Mục 3–5 (vai trò Qwen · danh sách không tự động · README thử gán hồ sơ) chưa duyệt riêng.
2. Hồ sơ nền chỉ nhận miền dữ liệu, không dùng kết luận lớp lỗi; ngưỡng lỗi chỉ dùng phần đã chứng minh chuyển giao.
3. Code / chạy từng bước cần README + Andy duyệt (QĐ 109).
