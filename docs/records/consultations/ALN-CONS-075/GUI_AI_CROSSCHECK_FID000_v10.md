# Phiếu cross-check ALN-FID-000 v1.0 (§3.16) — gửi Copilot / Grok / GPT
Ngày: 2026-11-16 | Người gửi: Andy Phan | Soạn: Claude AutoLine | Gốc: QĐ 351 / 352 / 353 · CONS-075 v1.0
**Cách gửi:** dán phiếu này + đính kèm tệp `docs/features/ALN-FID-000_20261029_THUOC_DO.md` (348 dòng). AI đã tư vấn CONS-075 → không cần gửi lại REF-013.

## 1. Bối cảnh ngắn (đủ để đọc tệp)
- AutoLine = pipeline tự gán nhãn lỗi cáp điện cao thế; máy điền sẵn box + lớp + mask, người chỉ xác nhận / sửa. Thước đo = chất lượng **và** công người / ảnh.
- **FID-000 = hợp đồng chỉ số** (thước chấm). v0.9 đã APPROVED (§3.0–§3.15: ghép IoU, KTC 95 % bootstrap, 2 tầng, N1–N12). **v1.0 = chỉ phần thêm §3.16 (M1–M11)**, theo kiến trúc mới:
  - QĐ 322: Gold là **cổng chấm**, không phải điều kiện bắt đầu; chưa có Gold hợp lệ → NOT EVALUABLE.
  - QĐ 351 (CONS-075): GT = pixel đo + Technical Specification + người verify; máy được đề xuất trước Gold **nếu** nguồn đề xuất đóng băng, khác bản đang chấm. Mức 2 (B4 / B11) còn là hướng, chờ README EXP-113 v1.1.
  - QĐ 352 / 353: bộ mã tập TR · VA · CA · EF · **TG (chỉ tập này là Gold)** · RP · LG; vai chính theo **video**; ảnh có `tap_con` + `chan_train`; Hydro một mã `TR-HY` (fold ở `fold_id`).
- Thực tế dữ liệu: LineVue **chưa có TG sạch** (`_14` = TG-LV-v1 có hạn chế, `development_unseen` ✗); Hydro **không có TG** (cáp đã học). EF sạch chờ video mới.

## 2. Phần cần kiểm
§3.16 bảng M1–M11 + "Đầu ra code" + canary C41–C49 + câu hỏi 22 / 22b / 23. **Không cần** kiểm lại §3.0–§3.15 trừ khi M1–M11 mâu thuẫn với chúng.

## 3. Câu hỏi
1. **Mâu thuẫn nội bộ:** M1–M11 có chỗ nào trái §3.0–§3.15 (v0.9) mà chưa gạch / chưa ghi "thay"? Nêu số mục.
2. **M3 + M5:** NOT EVALUABLE vs INCONCLUSIVE — ranh giới đã đủ rõ để code `trang_thai_cong()` không mơ hồ? Ca nào rơi vào cả hai?
3. **M4 (máy đề xuất trước Gold):** điều kiện "nguồn đóng băng, khác bản đang chấm, hash trong manifest" có đủ chặn thiên vị neo? Thiếu gì (vd model cùng họ / cùng dữ liệu train)?
4. **M6 `R_nguoi_them`:** ngưỡng TẠM (chênh > 0,20 hoặc < 10 box người thêm) hợp lý? Có cách đo rò thuật toán tốt hơn?
5. **M7 mask:** `mask_coverage` trước, chất lượng có điều kiện sau; SCRATCH dùng khoảng cách đường tâm — đủ cho vết mảnh 1–3 px? Đề xuất chỉ số cụ thể nếu không.
6. **M11 trạng thái theo lớp:** 30 vết độc lập (đếm theo cụm) có quá cao với LineVue (lớp hiếm ~1–9 vết)? Có nên có mức "chấm thăm dò" dưới 30 mà không thành PASS?
7. **M10 + M2:** cổng good enough = cổng 1 (TG) + cổng 2 (EF) cùng YES. Khi chỉ có TG-LV-v1 (hạn chế) và EF-LV-p09 (pilot) → mọi kết quả = tham khảo. Thiết kế này có làm dự án **không bao giờ** có kết luận trước video mới không? Có lối đi hợp lệ nào?
8. **Canary C41–C49:** thiếu ca phản chứng nào quan trọng?

## 4. Cách trả lời
Mỗi câu: **Đồng ý / Sửa / Phản đối** + lý do + mục FID-000 bị ảnh hưởng. Cuối bài: bảng P0 (sửa trước khi duyệt) / P1 (nên sửa) / P2 (để sau). Ghi rõ chỗ nào là ý kiến (không có số).
