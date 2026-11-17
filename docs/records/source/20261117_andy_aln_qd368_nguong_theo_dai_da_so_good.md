# QĐ 368 — EXP-140 v0.5: ngưỡng chính = mức phù hợp ĐẠI ĐA SỐ ảnh good (James chia cảm tính) (Andy Tin #2077, 2026-11-17, phiên 58)

Bối cảnh: Tin #2061–#2076 — đo nhanh 7 ảnh `_04` + toàn video `_04` (169 ảnh, AUC good ↔ anomaly 0,57) + `_05` (140 ảnh, AUC ≈ 0,5): good và anomaly chồng lấn lớn; ảnh good mốc nằm nhóm 8 % nhám nhất good (lẫn). README v0.5 (QĐ 367) đặt "AUC < 0,70 → không ngưỡng cho lớp".

Nguyên văn Andy:
> *"jame cũng cảm tính phân biệt good và anomally. Claude khảo sát thông số từng ảnh từng vết đo đạt đưa ra ngưỡng nào đó mà phù hợp đại đa số của good hiện nay là được."* (Tin #2077)

## Quyết định (sửa §2b EXP-140 v0.5 TRƯỚC khi chạy phân tích — đo vết đang chạy, chưa có số)
1. **Ngưỡng chính mỗi lớp × thông số = p90 của "vết lớn nhất / ảnh" trong good** → 90 % ảnh good không còn vết vượt ngưỡng (= "phù hợp đại đa số good"). Báo kèm p80 / p95 ảnh và p90 / p95 / p99 vết.
2. **Luôn ra ngưỡng** (bỏ "AUC < 0,70 → không ngưỡng"). AUC anomaly ↔ good chỉ quyết **cách dùng**: ≥ 0,85 ẩn vết dưới ngưỡng · 0,70–0,85 xếp hạng · < 0,70 ngưỡng chỉ ghi chú, người vẫn xem đủ (vì thư mục anomaly không tách được bằng số).
3. Lớp thiếu mẫu (< 30 vết good / < 5 video) → dùng ngưỡng TAT_CA. Andy chốt số cuối bằng QĐ sau khi xem bảng.
