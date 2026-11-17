# QĐ 373 — Một hệ mã việc duy nhất = T (TASK v0.2) + Gantt đường găng sinh máy; G1–G9 / V1–V19 chỉ còn làm tham chiếu (Andy Tin #2192, 2026-11-17, phiên 60)

Bối cảnh: Andy hỏi V1–V4 đến đâu, tiếp V mấy / FID nào (Tin #2190). Claude trả lời "V5 → V19 đã được thay bằng G1–G9". Andy: *"TẠI SAO CÓ KẾ HOẠCH RỒI MÀ LẠI SINH RA G1..."* (Tin #2191). Tra QĐ 362 + SES-56: Andy Tin #2003 hỏi *"trình tự ưu tiên, tập trung đúng gant"* → Claude tự đặt dãy G1–G9 thay vì xếp thứ tự các T đã có và lập Gantt; mỗi G trỏ về một T có sẵn (không thêm việc, chỉ thêm tên) và trùng tên với "G1–G3 hỗ trợ vẽ Gold". RPT-046 có ≥ 6 hệ đánh số chồng nhau (RPT-038 §9b T57). Claude đề xuất một hệ mã T + Gantt máy sinh + sinh lại Word.

Nguyên văn Andy:
> *"SỬA LẠI"* (Tin #2192)

## Quyết định
1. **Mã việc duy nhất = T** (bảng §3 [TASK v0.2](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md)). Việc mới → thêm T vào §3 trước khi làm. Trả lời "làm gì tiếp" = nói **task T nào**.
2. Đường găng TASK §6b0 viết lại bằng T: **T01 ✅ → T02 ✅ (khoá tạm) → T35 → T36 → T27**; G1–G9 và V1–V19 chỉ còn ở cột "Mã cũ" / bảng ánh xạ V → T (KE_HOACH_CHUAN v1.6 §4). "G1–G3" từ nay chỉ còn nghĩa hỗ trợ vẽ Gold (thước đo · hai lượt · nguồn gợi ý).
3. **Gantt sinh máy:** `configs/gantt_task.yaml` (thứ tự + ngày ước Claude) + cột TT bảng §3 (trạng thái — một nguồn) → `scripts/gantt_task.py` → `figs/gantt_task.png` (link TASK §6b0).
4. TASK §6b (bước 0–5, 15/11) đánh dấu lịch sử. Sửa trạng thái cũ: T01 · T02 · T35 · T36 · §4 FID-000 / 002 APPROVED (QĐ 359) · FID-022 v0.1 · lô `_14` 130 ảnh.
5. Sinh lại Word: KE_HOACH_CHUAN v1.6 + TASK v0.2.

Ghi vào: TASK v0.2 §2 / §3 / §6b0 / §6b / lịch sử · KE_HOACH_CHUAN v1.6 §4 + lịch sử · CLAUDE.md (dòng TẬP TRUNG) · sổ cái SC-20261117-14 · RPT-038 §9b T57.
