# Andy 2026-11-06 — QĐ 153: chia LineVue theo VIDEO — train 15 video · gold `_09` · test `_14` (phương án A)

Nguồn: chat phiên AutoLine (phiên 23, giờ Andy UTC−5; tin gửi sau 00:00 ngày 06/11). Sau CA-033 (thử nghiệm LineVue chạy khi chưa có phép chia chính thức), Claude so 2 phương án: **A theo video** (5 bộ đã rút — pilot · E2 · E3 · Q4 · L01, 95 ảnh — đều thuộc 15 video phía train, 0 xung đột; đo được video mới) và **B theo defect / đoạn lỗi** (LineVue không có mã vết, cần đệm ≥ 300 khung, Q4 Q20 / Q03 cách pilot 138 / 246 khung → xung đột). Claude khuyến nghị A.
Lời Andy (nguyên văn): **"A"**

**Nội dung QĐ 153:**
1. LineVue (ALN-DS-003, 17 video · 2.202 ảnh + thư mục `old_old_defect_folder`) **chia theo trọn video**:
   - **Train** (+ kiểm nội bộ): 15 video, 1.782 ảnh (81 %) — pilot · L01 · E2 (+ 36 ảnh QĐ 152) để học; E3 · Q4 lùi thành **kiểm nội bộ** (dev, cùng video với train).
   - **Val = gold:** trọn video `new_inspection_09` (194 ảnh, 8,7 %) — ~~Andy **vẽ mù** ~40–60 khung chọn theo cụm (FID-002 §3.1); chấm mọi model,~~ *(QĐ 154: chấm điểm ~10 ảnh nghiệm thu, không vẽ)* không bao giờ train.
   - **Test:** trọn video `new_inspection_14` (226 ảnh, 10,1 %) — mở **một lần** lúc bàn giao.
2. Căn cứ (Claude đo 05/11, V2 dHash): gần trùng giảm theo khoảng khung (29 % @21–30 khung · 5 % @121–300) → chia trọn video không cần đệm; Andy: mỗi inspection quay một lần (không quay lại cùng cáp như Hydro).
3. **[BỎ — QĐ 154 / CA-034, 06/11 phiên 24: mục này Claude tự thêm, không phải lời Andy "A"; Andy "vì sao vẽ lại làm gì" · "đáp án đã có 5 pilot rồi" → `_09` giữ QĐ 57 (chấm điểm ~10 ảnh), không vẽ gold.]** ~~Thay phần `_09` của QĐ 57 / CONS-028 F21–F22 (`_09` = nghiệm thu một lần bằng chấm điểm, không vẽ gold) → `_09` = gold vẽ mù dùng nhiều lần, mỗi lần đọc ghi sổ.~~ `_14` giữ như cũ. Bộ FINAL (CONS-040 · lưu đồ) cập nhật cùng lượt khi FID-002 v0.5 được duyệt.
4. FID-002 viết lại v0.5 DRAFT theo QĐ này — Andy duyệt trước khi chọn khung / vẽ (QĐ 109). Thí nghiệm LineVue mới chờ FID-002 APPROVED (CA-033).
