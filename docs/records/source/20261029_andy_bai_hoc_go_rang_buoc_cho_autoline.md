# Andy 2026-10-29 — bài học gỡ ràng buộc + bài học toàn bộ thí nghiệm LVL cho AutoLine (căn cứ BG v1.1 §11b, v1.2 §11c)

Nguồn: chat phiên LVL 2026-10-29 (hàng đợi LVL #2288–#2291), lời Andy nguyên văn (giữ lỗi gõ). Viết bù 2026-10-29 theo yêu cầu AutoLine ALN-RPT-002 §9.2 H-08 / §4.3 N1 (LVL #2292).

## #2288
"báo cáo trước đây khi bỏ những ràng buộc rule thì kết quả thử nghiệm rất tốt. rule có hai mặt tốt xấu phải cân đối cho lợi ích. bá cáo tôi autoline đang ràng buộc rule thế nào? double check lại việc tháo dỡ rule trước đây ở linevue là gì mà hệ th6óg kết quả thử nghiệm tốt lện."

## #2289 (sau khi Claude LVL đề xuất thêm mục "Bài học gỡ ràng buộc LVL" vào tệp bàn giao, nâng v1.1)
"ok"

## #2290
"ở linevue thử nghiệm rất nhiều cho cải tiến nâng cấp. nhiều bài học từ dataset, từ lớp, từ model và pipeline, cả tiêu chuần rule...báo cáo rà xét hết các thử nghiệm báo cáo. có bài học gì áp dụng cho autoline nhằm hạn chế sai số cũng như code chính xác hơn"

## #2291
"gộp thành file và ghi tin nhắn autoline phải lưu vào hệ thống khi cần có thể link các bài học tham khảo"

## Ghi chú của Claude (không phải lời Andy)
- #2289 "ok" = duyệt thêm §11b vào `BAN_GIAO_DAY_DU_AUTOLINE` v1.1 (đề xuất gửi Andy ngay trước đó, LVL #2288).
- #2291 = gộp bài học vào v1.2 §11c (mã `BH-…`) + AutoLine lưu thành ALN-REF-008.
- **Đính chính sau (LVL #2292):** §11b v1.1 / v1.2 lấy bước tăng R@10 0,08 → 0,49 từ **bản thử 45 ảnh** của LVL-EXP-056; lượt **chính thức 85 ảnh** cho model cả ảnh R0-full = R1-tile ô dải cáp (R@10 0,52 = 0,52) — xem `TRA_LOI_ALN_RPT_002_20261029.md`.
