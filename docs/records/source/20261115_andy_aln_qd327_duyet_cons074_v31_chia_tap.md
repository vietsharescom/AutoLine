# QĐ 327 — Duyệt báo cáo tổng hợp rà chéo V3 (ALN-CONS-074 §4, 10 mục): V3 → V3.1 · `_14` Gold v1 có hạn chế · CALIB độc lập để trống · T44 kiểm máy (Andy Tin #1716, 2026-11-15, phiên 51)

Bối cảnh: Andy rà chéo V3 (Tin #1706 phiên 50). GPT trả lời 2 lượt + Grok trả lời phiếu [ALN-CONS-074](../consultations/ALN-CONS-074_20261115_CONSULTATION_REQUEST_CROSS_CHECK_V3_CHIA_TAP.md). Claude tổng hợp + đánh giá + đề xuất cuối 10 mục trong [báo cáo tổng hợp CONS-074 v0.1](../consultations/ALN-CONS-074_20261115_CONSULTATION_REPORT_TONG_HOP_RA_CHEO_V3.md) §4 (Andy Tin #1715 *"có đề xuất cuối cùng của Claude trình báo cáo tôi duyệt"*).

Nguyên văn Andy:
> *"DUYỆT docs/records/consultations/ALN-CONS-074_20261115_CONSULTATION_REPORT_TONG_HOP_RA_CHEO_V3.md"* (Tin #1716)

Quyết định (= CONS-074 REPORT §4, cả 10 mục):
1. V3 giữ, nâng **V3.1** — không chia lại 17 video; manifest thêm `split_role` · `prior_exposure` · `physical_segment_group`.
2. `new_inspection_14` = **Gold v1 có hạn chế** (`COMPROMISED_AUDIT`, `prior_exposure = CATEGORY_ONLY`): vẽ theo V4 + G2, chạy thử quy trình chấm 2 cổng; **không** là bằng chứng good enough cuối.
3. CALIBRATION: chỉ `CALIBRATION_DEV` (dữ liệu cũ, ghi lịch sử); CALIB độc lập để trống tới khi có video mới.
4. `_09` = pilot đo công có ghi tiếp xúc — không là số bàn giao.
5. E3 = `DEV_REGRESSION_BENCHMARK` (không chọn model cuối trên E3, không vào RAG / prompt).
6. old_old_defect_folder = `REFERENCE_ONLY`.
7. **T44** V3.1 kiểm máy local 0 USD: M04 cùng đoạn cáp (hai tầng + Andy xác nhận ca khó) · M05 quét ảnh dẫn xuất (không truy được = UNKNOWN) · M06 lịch sử dùng theo video · M07 bề rộng sợi `_09` / `_14` → GOLD_PREPARATION_GATE. Phần chạy model (DINOv2 ở M04) cần README EXP Andy duyệt trước (QĐ 109).
8. Lineage từ nay cho mọi ảnh dẫn xuất mới; `gold_lock` chặn hậu duệ Gold vào train / tune / prompt / RAG (FID-023).
9. Lớp hiếm → INCONCLUSIVE theo lớp; lớp con không PASS nhờ lớp cha (FID-000 v1.0).
10. Lô mới: gán vai trò + khoá Gold / tập đo công trước khi mở ảnh; Andy xin khách video mới cho Gold v2 + tập đo công (việc gửi ngoài — Andy làm).
Không gửi thêm Copilot.

Thay thế: phần QĐ 295 "V19 trên new_inspection_14" → `_14` là Gold v1 **có hạn chế** (không là test cuối độc lập sạch). Theo QĐ 326: đưa vào RPT-046 TASK v0.2 (T44 + §6c).
