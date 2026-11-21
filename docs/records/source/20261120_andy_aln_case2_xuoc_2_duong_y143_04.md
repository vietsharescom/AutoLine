# Andy 2026-11-20 — phiên 68, Tin #2657: CASE 2 — Y143-04 xước 2 đường dọc; vẽ đúng 2–3 box / đường; luật gộp 0,5 sợi "chưa đúng"

## Lời Andy nguyên văn (Tin #2657, kèm ảnh chụp CVAT task 62 khung 1 — `anomaly/…inspection_19…` (Y143-04); khoanh 2 đường xước)
> *"2. trường hợp này sước 2 line từ trên xướng . 4 box và 5 box. Loại này chỉ cần 5 box xước có thể cho lỗi. và nếu vẽ đúng thì lỡi sước dọc từ trên có thể vẻ chỉ 2 box. hoặc 3 box mỗi line. đo lại khoảng cách giữa hai boxes là bao nhiều? trong quy định vẽ box nêu nhỏ hơn 0.5 sơi là gộp chung box. nhưng tôi thấy chưa đúng."*

## Kết quả (bổ sung hồ sơ Tin #2680 — trước đó chỉ ghi ở RPT-038 T66 · SC-20261120-11 · RPT-055 §11.2)
- Đo: `scripts/do_khe_box_xuoc.py` · bảng SO_DO_ANH_ANDY_DAN mục Tin #2657.
- Chốt Tin #2660: luật 0,5 sợi ÁP ĐÚNG → trái 2 · phải 3 box (= ý Andy); lỗi là máy không áp → QĐ 396 (gộp box khe ≤ 0,5 sợi) · test `tests/test_luat_anh.py::test_gop_box_05_soi_y143_04`.
- Câu "chỉ cần 5 box xước có thể cho lỗi" → Andy làm rõ ở Tin #2659 (a): gom lại > 1/2 ảnh = lỗi (luật chuỗi, QĐ 396).
