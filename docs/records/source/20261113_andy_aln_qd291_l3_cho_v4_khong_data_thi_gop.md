# QĐ 291 — L3 scratch chờ V4; không có data thì gộp chung vào nhóm (Andy Tin #1427, 2026-11-13, phiên 46)

Bối cảnh: Andy hỏi DENSE_SCRATCH_REGION có số liệu không (Tin #1426). Claude: có số mô tả (khe cùng lớp 249 cặp, trung vị 0,48 sợi · vùng giả định không E3 16 vùng / 63 vết · Q4 −0,44 xoá / ảnh) nhưng ngưỡng 0,5 sợi chưa kiểm với vùng người vẽ (0 region_box), chưa tách riêng scratch → khuyên chưa thêm L3, kiểm ở V4.

Nguyên văn Andy:
> *"ok. và nếu không có data thì gộp chung vào nhó"* (Tin #1427)

Quyết định:
1. **Chưa thêm L3 nào cho scratch** (THIN / WIDE = mức QĐ 288 / 290 · DEEP không đo được · DISCONTINUOUS chưa có số · DENSE chờ kiểm). "Vùng dày đặc" giữ là **thuộc tính** `mat_do: vung_day_dac`.
2. Kiểm DENSE ở **V4 EXP-A** (người vẽ vùng thật, so thuật toán `rs.py` EXP-062).
3. **Nguyên tắc chung: biến thể / lớp con nào không có data đủ (QĐ 285) → gộp chung vào nhóm cha**, không tách.
