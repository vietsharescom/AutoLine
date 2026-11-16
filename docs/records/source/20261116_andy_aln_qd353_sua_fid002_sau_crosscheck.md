# QĐ 353 — Sửa FID-002 v0.7 theo cross-check Copilot + Grok: vai chính theo video + tập con, Hydro một mã TR-HY (fold ra khỏi mã tập), FID-000 M11 trạng thái theo lớp (Andy Tin #1931–#1933, 2026-11-16, phiên 55)

Bối cảnh: Andy gửi FID-002 v0.7 (gói GT, QĐ 351 / 352) cho Copilot và Grok cross-check. Nguyên văn: [Copilot](../consultations/ALN-CONS-075/copilot_crosscheck_fid002_20261116.md) · [Grok](../consultations/ALN-CONS-075/grok_crosscheck_fid002_20261116.md).
- Tin #1931: *"cross check ALN-FID-002 v0.7 1. LineVue mapping ⚠️ Sửa mâu thuẫn vai trò theo video 2.Hydro 5-fold ⚠️ Tách primary role và fold 3. Thiếu quy định rõ về lớp nào đủ điều kiện nghiệm thu"*
- Tin #1932: *"phân tích tổng hợp grok và báo cáo tôi phương án tốt nhất."* → Claude thẩm định, đề xuất gộp 9 chỗ sửa.
- Tin #1933: **"đồng ý. sửa xong trình tôi duyệt fid 002 và chuyển qua tư vấn fid 000"**

## Quyết định (9 chỗ sửa Andy đồng ý)
1. **Vai chính theo video** (`ma_tap` của video); ảnh mang đúng 1 `ma_tap` + có thể nhiều `tap_con` + `chan_train` + `prior_exposure`. Tập con trong video phát triển = **đã tiếp xúc, không độc lập**. Tập độc lập mới (TG / EF / CA) chỉ gán theo trọn video.
2. **VA-LV-e3 / VA-LV-q4 giữ chặn train** (bác đề xuất "E3 primary = TR" của Copilot — làm mất chặn train).
3. **Hydro một mã `TR-HY`** — fold không phải mã tập: `fold_id` từ `split_hydro_lock.json`; `experiment_id` + `fold_role` trong manifest lượt chạy. **Sửa dòng Hydro của QĐ 352** ("TR / VA-HY-f1…5" → `TR-HY` + fold_id).
4. TG-LV-v1: số chấm **không dùng tuyên bố good enough / mở mức tự động / bàn giao**.
5. CA-LV-old: chỉ chỉnh ngưỡng / hồ sơ, không chọn model cuối.
6. Ảnh dẫn xuất kế thừa `ma_tap` + `tap_con` + `chan_train` của ảnh cha.
7. Test: ảnh nhiều tập con vẫn 1 `ma_tap` · ảnh dẫn xuất TG / EF / VA không lọt manifest học · mã Hydro không chứa fold.
8. FID-002 §3.4.2 trỏ FID-000 M11.
9. **FID-000 M11** trạng thái theo lớp: NOT_AVAILABLE · NOT_EVALUABLE · INCONCLUSIVE (< 30 vết độc lập) · chấm theo KTC; không gộp lớp để đủ 30; canary C49.

**Không theo:** `annotation_blind` bắt buộc (trái QĐ 351) · mã "HY-236" không tiền tố vai (trái QĐ 352).

Phát hiện V0 khi sửa: E3 (7 / 20) · Q4 (7 / 30) · pilot (4) · L01 (4) · E2 · x118 (30) có ảnh trong video `old_old_video_1–4` (CA-LV-old), không chỉ trong TR-LV → FID-002 §6 câu hỏi 3.

FID-002 vẫn **v0.7 DRAFT** chờ Andy duyệt; FID-000 §3.16 chuyển tư vấn.
