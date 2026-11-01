# Andy 2026-11-01 — QĐ 57: khách mới không vẽ lại — model Hydro đề xuất, người kiểm / sửa; bỏ các ràng buộc chặn chạy (ALN-CONS-026 §4.24)

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 8, hàng đợi #345), lời Andy nguyên văn: **"tôi đồng ý. Andy trả lời "ok" thì tôi ghi QĐ 57 và sửa một lượt: SRS (các mục trên), pipeline_map, FID-002, FID-007, CONS-027 (trước khi gửi GPT / Copilot)."**

Lời Andy trước đó (cùng phiên):
- #341: "không có chuyên gia. andy là người code cũng là review. như đã đề cập phải dùng hydro làm chuẩn trích đặc trưng và tất cả dataset sau này phải theo. nếu andy vẽ sai thì sẽ không đúng hydro. andy có thể hỗ trợ khi mà hydro đề xuất và verify chỉnh sửa."
- #343: "linevue là data khách hàng mới. phải thiết kế để mỗi khi có khách hàng mới chỉ viết prompt qua model đề xuất chỉnh sửa. nếu khách mới data mới phải vẽ lại là không tối ưu là chưa được. vì sao gpt không cần gì hết mà vẫn hoạt động được."
- #344: "kiểm tra lại báo cáo đang ràng buộc gì mà hệ thống không chạy được. cứ vòng vòng vì những quy định phi lý."

Đề xuất Andy đồng ý (Tin #344, ALN-CONS-026 §4.24) — 7 chỗ:
1. Cổng "Good enough?" = số đo trên **lô sửa đầu tiên** (% box giữ / xoá / thêm, % đổi lớp, phút / ảnh); gold vẽ theo từng khách = tuỳ chọn.
2. Nghiệm thu AutoLine **một lần** = Andy chấm điểm chỗ có lỗi trên ~10 ảnh LineVue (không box chuẩn, không lớp).
3. SRS-DATA-004: nhãn LineVue = model Hydro đề xuất + người sửa.
4. Train model nền Hydro ngay sau bước 3 (chuẩn hoá ảnh), không chờ bước 10.
5. Thu gọn khung = tối ưu công, không chặn.
6. Pilot FID-007 = Andy kiểm đề xuất máy, không vẽ tay.
7. Chỉ gửi AI cho quyết định lớn.

Cách hiểu của Claude (không phải lời Andy):
- Thay phần **G4 "Andy vẽ mù"** của QĐ 56; phần khác của QĐ 56 giữ: chọn khung theo cụm thời gian, `_09` / `_14` cách ly, lớp trọng yếu = lớp ≥ ~30 vết, luật thắng −20 % giờ + recall giảm ≤ 0,05, đo nhánh GPT trước model nền.
- Đo giờ vẽ tay (SRS-S1-007) giữ **nhỏ** (~10 ảnh) chỉ để có mốc −20 %; nhãn vẽ tay **không vào train**.
- Biện pháp chống đo vòng tròn (Tin #341–#342): đề xuất từ ≥ 2 nguồn (model Hydro + GPT), ẩn nguồn khi Andy kiểm; box Andy thêm gắn `human_added`; ~10 ảnh chấm điểm mù trước khi xem đề xuất; số của model đã sinh đề xuất gắn cờ lạc quan.
- Giữ: gold Hydro không train · chặn rò bằng code · 7 lớp Hydro, không `other` · licence · không dùng nhãn v1.5 · chưa tự nhận nháp · FID-003 che thước.
- SRS bản mới v3.4 — lời Andy là duyệt (như các bản v3.1–v3.3).
