# QĐ 266 — Tiêu chí mới cho ALN-EXP-099: SAM 3 mask từ box ĐẠT mức L1 (mask nháp, người sửa) khi IoU trung vị ≥ 0,45 và precision ≥ 0,65 theo lớp (Andy Tin #1256, 2026-11-13, phiên 43)

Bối cảnh: sau QĐ 265 (tiêu chí L1 EXP-097), Andy hỏi *"vì sao không đưa vào EXP-099 SAM 3 IoU trung vị … welded · broken · deposit · crushed 0,47–0,59"* (Tin #1254). Claude (Tin #1254): README EXP-099 chỉ nhắm góc trục scratch, lớp khác "ghi kèm, không kết luận" — cùng lỗi T22 (không neo đường cơ sở: LineVue hiện chưa có mask nào). Đề xuất: lớp nào IoU trung vị ≥ 0,45 và precision ≥ 0,65 → ĐẠT L1 (SAM 3 vẽ mask nháp từ box, người sửa).

Andy hỏi tiếp *"tại sao khg dùng mask áp lên sam 3 hay rf seg"* (Tin #1255) — Claude trả lời: đã train seg trên mask Hydro (RF-DETR-Seg lỗi dài 0,29 · Mask2Former 0,50), đề xuất README thử Mask2Former Hydro trên box LineVue, kiểm bằng `thu_mask_30`.

Nguyên văn Andy:
> *"1. đồng ý ngưỡng đề xuất tren Tin #1254 Tin #1253 ghi vào báo cáo và thử nghiệm thu_mask_30"* (Tin #1256)

Quyết định:
1. EXP-099 thêm tiêu chí **sửa sau kết quả** §4b (giữ §4): **ĐẠT mức L1 theo lớp** = IoU trung vị ≥ 0,45 VÀ precision ≥ 0,65 → **welded (0,59 · 0,98) · broken (0,53 · 0,86) · deposit (0,51 · 0,95) · crushed (0,47 · 0,68) ĐẠT L1**; scratch (0,22 · 0,31) · spaced (0,17 · 0,40) · bent (0,31 · 0,77) không đạt. Số đo trên Hydro; LineVue chưa có mask đáp án.
2. Ngưỡng Tin #1253 (QĐ 265, EXP-097) và Tin #1254 (QĐ này) ghi vào báo cáo: README EXP-097 / 099 · ALN-RPT-038 §9b (T22 / T23) · sổ cái.
3. "Thử nghiệm thu_mask_30" = Claude viết README EXP mới (DRAFT, QĐ 109 — lệnh chung ≠ duyệt README Andy chưa xem): Mask2Former Hydro (đề xuất Tin #1255) so SAM 3 / pixel trên 30 box scratch LineVue `thu_mask_30`; chờ Andy duyệt README trước khi chạy.
