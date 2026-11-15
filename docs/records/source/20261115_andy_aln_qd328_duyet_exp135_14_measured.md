# QĐ 328 — Duyệt chạy ALN-EXP-135 v0.3 (M04 cùng đoạn cáp) · `_14` prior_exposure = MEASURED · cập nhật RPT-046 trước khi làm chi tiết (Andy Tin #1723, 2026-11-15, phiên 51)

Bối cảnh: T44 / ALN-329 (QĐ 327). Claude chạy M05 / M06 / M07 (`scripts/v31_kiem_may.py`), viết README EXP-135; Grok + GPT rà README (lưu `experiments/ALN-EXP-135_…/tu_van/`) → v0.3. M05 phát hiện `_14` đã bị đo ở EXP-065 (94 ảnh) + luật bóng T1-15 thử trên 10 ảnh `_14` + 5 ảnh Andy từng xếp Deposit. Claude (Tin #1722) trình 2 việc: duyệt chạy EXP-135 v0.3 · nâng `_14` lên MEASURED.

Nguyên văn Andy:
> *"đồng ý. và nhớ phải cập nhật toàn bộ vào chung báo cáo rpt 46. và kế hoạch task trước khi đi chi tiết"* (Tin #1723)

Quyết định:
1. **ALN-EXP-135 README v0.3 APPROVED** — được chạy (0 USD, local; Andy xem ≤ 40 cặp ở tầng 3).
2. **`new_inspection_14` `prior_exposure` = MEASURED** (thay CATEGORY_ONLY): không dùng `_14` để đánh giá luật bóng (T1-15) và deposit-trong-bóng; vẫn là Gold v1 có hạn chế (QĐ 327 mục 2).
3. **Cách làm (lặp lại QĐ 326):** mọi kết quả / việc mới → cập nhật **ALN-RPT-046** (KE_HOACH_CHUAN + KE_HOACH_CHI_TIET_TASK) **trước**, rồi mới làm chi tiết.
