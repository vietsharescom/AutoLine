# Andy 2026-11-05 — QĐ 152: đưa 39 ảnh `old_old_defect_folder` (đang cách ly) vào dữ liệu — chỉ học, cắt dải cáp như mọi ảnh

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 23, giờ Andy UTC−5). Sau khi xem trang ALN-189: C38 bent strand · "phần còn lại đa phần là welded rất tốt. vì đang thiếu" · "khung robot nào? cắt dãi quy về cũng cáp là xong" · "khung đó cũng giống tất cả support, nó rộng hơn bình thướng". Claude đề xuất (1) gỡ cách ly → chỉ học (2) cắt dải cáp (3) Andy vẽ CVAT.
Lời Andy (nguyên văn): **"đưa dataset này vào"**

**Nội dung QĐ 152:**
1. 39 ảnh `old_old_defect_folder` (RPT-007 R18) **thả cách ly cho mục đích `train`** — `configs/gold_registry.yaml` `releases` (cơ chế có sẵn của bộ chặn rò: thả đúng mục đích, mục đích khác vẫn chặn). Vẫn nằm trong `quarantined_videos` → **không** vào lô Stage 1 rút ngẫu nhiên, **không** làm gold / thước / nhãn giả.
2. Xử lý như mọi ảnh LineVue: **cắt dải cáp + chuẩn hoá cỡ sợi** (QĐ 14). Thanh kim loại sau cáp = support (rộng hơn bình thường), không phải khung robot.
3. Andy **vẽ mù** box + lớp trên CVAT (không nháp máy), theo FID-014 → khoá nhãn → đăng ký bộ nhãn `cach_ly_c39` (vai trò `train`, ghi nguồn) trong `configs/data_sources.yaml`.
4. Mục đích: lớp hiếm đang thiếu — **welded strand** (Andy: phần lớn) + **bent strand** (C38).