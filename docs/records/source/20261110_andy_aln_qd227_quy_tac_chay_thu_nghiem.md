# Andy 2026-11-10 — QĐ 227: quy tắc chạy thử nghiệm chương trình chuẩn hoá (dùng lại số đo · lọc trùng EDA trước · nhiều agent)

Nguồn: chat phiên AutoLine 34 (giờ Andy UTC−5, 10/11), hàng đợi phiên 34 #23–#25. Bối cảnh: EXP-067 chạy lại từ đầu, không dùng lại 45 / 56 ảnh LineVue đã đo pixel ở Andy1011 (sơ suất Claude).

Nguyên văn Andy: **"các lưu ý khi chạy: 1 data các lần trước đã đo linvue hay hydro kiềm tra tận dụng lại 2. các box frame trùng nhau cần lọc eda tốt phù hợp trước chạy 3. có thể multi task nhiếu agent"**

**Nội dung QĐ 227** (áp cho EXP-067…076 và mọi lượt đo sau):
1. **Dùng lại số đo cũ:** trước khi chạy, kiểm kho số đo đã có (LineVue / Hydro — `runs/ALN-EXP-065/andy1011/px`, `runs/ALN-EXP-065/deposit_andy1011/px`, `runs/ALN-EXP-065/pixel_v3`, `runs/ALN-EXP-067/*/px` …) cùng cách đo + cùng tham số → dùng lại, chỉ đo phần thiếu; mỗi lượt lưu kết quả sau TỪNG khung (chạy lại bỏ qua khung đã xong).
2. **Lọc trùng bằng EDA trước khi chạy:** box / frame trùng (cùng vết qua nhiều frame liên tiếp, nhiều box cùng vết) phải gộp trước — Hydro theo anomaly_id; LineVue cùng video, số frame cách ≤ 30 = cùng vết. Ghi bảng EDA (số ảnh → số vết) vào README / báo cáo trước khi đo. Thống kê theo vết.
3. **Chạy song song nhiều agent / nhiều tiến trình** được; Claude chính kiểm chất lượng (QĐ 225 / 226) và Andy duyệt README cuối trước khi chạy (QĐ 109).
