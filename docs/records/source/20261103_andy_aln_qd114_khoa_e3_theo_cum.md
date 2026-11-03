# Andy 2026-11-03 — QĐ 114: khoá gold E3 theo TOÀN BỘ cụm khung · bảng dataset phải ghi biến động bộ nhãn

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 19, hàng đợi #924). Lời Andy nguyên văn:

> "cập nhật các biến động vào đây và trong kế hoạch chồng rò phải kiềm tra trong này xem có gần frame hay gì cùng video? ví dụ Nếu P18 nằm trong cùng cụm với P17 hoặc P19 thì P18 cũng là rủi ro và nên bị loại khỏi train theo cùng quy tắc. Tôi sẽ không quyết định dựa trên mã ảnh P17/P19 riêng lẻ nữa, mà dựa trên toàn bộ cụm khung mà E3-02 và E3-07 thuộc về. Đó là cách nhất quán với LG‑2b và CA‑027."

("vào đây" = `data/DATASET_TABLE.md` / `data/DATASET_TABLE.xlsx`, Andy gửi ở tin trước.)

Cách hiểu của Claude (không phải lời Andy):
1. **Quy tắc:** đơn vị khoá = **cụm khung** chứa ảnh gold E3 (gom trên toàn kho LineVue, gap 30 khung), không phải mã ảnh pilot riêng lẻ. Mọi ảnh thuộc cụm khoá (pilot, E2, lô Stage 1 sau này) **bị loại khỏi train** — FID-013 v1.2 §3.3b câu 10 → phương án (b) theo cụm.
2. **Bảng dataset** (`data/DATASET_TABLE.*`) phải ghi biến động bộ nhãn (pilot · E2 · gold E3) và có phần kiểm rò theo cụm / khung / lượt quay — kế hoạch chống rò đối chiếu ở bảng này (CA-028).
3. Kết quả kiểm (V0, 2026-11-03, chỉ đọc): cụm của E3-02 (`inspection_05`, 14 ảnh, khung 96450–96534) chứa pilot **P19**; cụm của E3-07 (`inspection_47`, 17 ảnh, khung 30257–30347) chứa pilot **P17**; không ảnh pilot / E2 nào khác trong 20 cụm E3; P18 (`old_old_video_3`) không thuộc cụm khoá nào. Như nhau khi gộp `anomaly` / `good`.
