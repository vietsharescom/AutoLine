# Andy 2026-11-06 — QĐ 154: nghiệm thu LineVue = cấu hình khoá chạy một lần trên E3 + Q4 (đáp án đã có) + Andy chấm điểm ~10 ảnh `_09` — KHÔNG vẽ gold `_09`

Nguồn: chat phiên AutoLine 24 (giờ Andy UTC−5, 06/11), hàng đợi phiên 24 #3–#5.

Lời Andy (nguyên văn, theo thứ tự):
- #2 (hỏi về gold `_09` 40–60 khung vẽ mù trong FID-002 v0.5): "vì sao vẽ lại làm gì"
- #3: "kế hoạch là chạy nghiệm thu / cần gì nữa phải thử"
- #4: "đáp án đã có 5 pilot rồi"
- #5 (chọn giữa (a) chỉ E3 + Q4 · (b) E3 + Q4 thêm chấm điểm ~10 ảnh `_09`): **"B"**

**Nội dung QĐ 154:**
1. **Không vẽ gold `_09`.** Mục 3 của QĐ 153 ("`_09` = gold Andy vẽ mù 40–60 khung, thay phần `_09` của QĐ 57") **không phải lời Andy** — Claude tự thêm khi ghi QĐ 153 (Andy chỉ nói "A" = chia theo video) → **CA-034**. Mục 3 đó bỏ; QĐ 57 mục 2 (nghiệm thu một lần bằng chấm điểm, không box chuẩn, không lớp) giữ.
2. **Thước nghiệm thu = bộ đã có đáp án, chưa train:** gold **E3** (20 ảnh, vẽ mù, chưa bao giờ train) + **Q4** (30 ảnh, chưa train; đã dùng chọn cấu hình EXP-032 / 030 → ghi cờ lạc quan). Pilot (RF-DETR đã học) · E2 (kế hoạch học ô 11) · L01 (lô Stage 1 học) **không** dùng làm thước.
3. **Thêm điểm đo video mới:** Andy **chấm điểm mù** vị trí có lỗi trên ~10 ảnh `_09` (QĐ 57 — không box, không lớp) **trước** khi xem kết quả máy; sau đó cấu hình khoá chạy một lần trên các ảnh đó và so.
4. Cấu hình chạy nghiệm thu = cấu hình nháp hiện hành khoá (box nháp thô A — QĐ 148 / 149), khoá sha trước khi chạy; chạy **một lần**.
5. Chia theo video (QĐ 153 mục 1–2) **giữ**: train 15 video · `_09` (chấm điểm nghiệm thu) · `_14` mở một lần lúc bàn giao.
6. Giới hạn ghi trong báo cáo: E3 / Q4 cùng video với ảnh train → số = "đoạn khác cùng video"; `_09` chấm điểm = số thô video mới (~10 ảnh).
7. FID-002 → **v0.6 DRAFT** theo QĐ này — Andy duyệt trước khi code / chạy (QĐ 109).
