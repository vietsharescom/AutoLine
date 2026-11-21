# QĐ 402 — Phân vai tiêu chí XƯỚC: chính / phụ / tham khảo (Andy, phiên 70, 2026-11-21)

Nguyên văn Andy (Tin #2750), trả lời đề xuất Tin #2749 (ALN-387) — 3 bước "nếu Andy duyệt, Claude sẽ: 1 sửa defect_spec v0.14 thêm `vai` · 2 chạy lại `ap_spec_xuoc.py` 409 ảnh độc lập · 3 ALN-376 lọc box trước gom":
> *"duyệt 1 2 3"*

## Quyết định (phạm vi: đúng đề xuất Tin #2749, không hơn)
`defect_spec.yaml` LONG_SCRATCH `nguong_chot_qd400` thêm trường `vai`:
- **CHÍNH** (máy kết luận ảnh): `gom_lai_khong_dat` (gom ≥ 7,8 sợi — chỉ trên box đã lọc, ALN-376) + `gop_box` (khe ≤ 0,5 sợi) + `roi_chap_nhan` (< 3 sợi).
- **PHỤ** (chỉ cờ người xem, không tự kết luận): `vung_day_dac` (3,85 / 7,5) · `noi_lom_lam_cham` (2,0).
- **THAM KHẢO** (ghi số đo, không cờ): `nang_nghi_khong_dat` (16 %).
- `doc_truc`: không có ngưỡng pixel.
Ngưỡng số KHÔNG đổi trong QĐ này (đổi ngưỡng / chuẩn hoá theo video = đề xuất sau khi đo, Andy quyết).
Căn cứ: CVAT task 65 (Andy chấm 10 / 10 box: nổi / lõm 3 / 6 đúng · xước nặng 2 / 4) · `ap_spec_xuoc` 409 ảnh · Y143 luật gom 11 / 11.
