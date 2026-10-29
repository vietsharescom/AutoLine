# Andy 2026-10-29 — rà soát mục F (Model / pipeline): duyệt thêm yêu cầu F5 / F7 / F8; F4 (RT-DETR) để mở

Nguồn: chat phiên LVL 2026-10-29 (hàng đợi LVL #2278–#2279), lời Andy nguyên văn. Căn cứ số liệu: hồ sơ LVL (V0) đã tóm ở SRS AutoLine §1 "Xuất phát điểm" (LVL-CONS-051 Phần 1, LVL-RPT-034 / EXP-052 / EXP-056).

## Claude đề xuất (#2278)
"Nếu Andy 'ok', tôi sẽ đề xuất (chưa sửa gì):
- F5: thêm 2 yêu cầu: bỏ gọi tên lớp bằng ảnh mẫu (dùng danh sách tên cố định), và sửa xếp hạng nháp, đo bằng recall trong top-10.
- F7: thêm bước đo giờ vẽ tay làm mốc, trước thí nghiệm phân xử.
- F8: thêm tốc độ và VRAM vào P1-005.
- F4 cần Andy quyết: thử RT-DETR làm nhánh phụ, hay chỉ giữ RF-DETR?"

## Lời Andy (#2279)
"ok"

## Cách hiểu của Claude (không phải lời Andy)
- "ok" = duyệt F5 / F7 / F8 như đề xuất. F4 (RT-DETR) **chưa được trả lời** → ghi câu mở OPN-09, giữ RF-DETR Small làm detector chính tới khi Andy quyết.
