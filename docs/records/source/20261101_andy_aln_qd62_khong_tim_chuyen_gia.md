# Andy 2026-11-01 — QĐ 62: không tìm chuyên gia cáp

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 9, hàng đợi #398), lời Andy nguyên văn: **"Có tìm chuyên gia cáp không? không có"**

Bối cảnh: GPT (ALN-CONS-030, nguyên văn `ALN-CONS-030/gpt_20261101_fid007_v13.md` từ dòng 120) đề nghị ca khó (bent ↔ spaced, deposit ↔ welded, long scratch ↔ crushed) do người có chuyên môn phân xử và gold LineVue tham chiếu do chuyên gia cáp độc lập làm; Claude (#397) hỏi Andy có tìm chuyên gia không, khuyến nghị "chưa".

Cách hiểu của Claude (không phải lời Andy):
1. **Không tìm chuyên gia cáp** → giữ QĐ 57 (không chuyên gia; khách mới chỉ đưa ảnh + prompt; chuẩn lớp = Hydro qua model; không vẽ lại gold).
2. Nguồn có thẩm quyền chuyên gia duy nhất = bảng S1 + nhãn chuyên gia Hydro (3.864 box). Không có nhãn nguồn `EXPERT_ADJUDICATED` trong dự án.
3. Ca khó chưa có căn cứ → `UNRESOLVED` trong card, engine trả `uncertain` (`chua_co_luat`); model / GPT / Claude không được tự tạo luật thay chuyên gia.
4. Trên LineVue chỉ có **bộ kiểm vận hành** (operational reference set), không gọi là expert gold; không tuyên bố "đúng chuẩn Hydro" / recall chuyên gia trên LineVue.
5. Chưa quyết (chờ Andy): nhãn nguồn `HYDRO_DATA` · thứ tự gap analysis → FID-007 v1.3 P0.3 / P0.4 → ALN-056 → README N1.
