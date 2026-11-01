# Andy 2026-11-01 — QĐ 64: duyệt ALN-FID-007 → v1.4 APPROVED (hợp đồng taxonomy)

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 9, hàng đợi #405), lời Andy nguyên văn: **"FID-007 v1.3 DRAFT approve được rồi"**

Bối cảnh: GPT kiểm v1.3 (ALN-CONS-030) — "CHƯA SẴN SÀNG", P0.1–P0.4 + P1; hướng đồng thuận (QĐ 63 mục 4b): FID-007 v1.3 sửa P0, duyệt với nghĩa **hợp đồng taxonomy**.

Cách hiểu của Claude (không phải lời Andy):
1. Andy duyệt FID-007; Claude áp **4 sửa đã thống nhất** trước khi ghi duyệt: P0.1 (§3 phạm vi = hợp đồng taxonomy, phụ thuộc FID-014 + REF-014, không prompt / card tự đổi taxonomy) · P0.3 (mã `thieu_thong_tin` — `unclear` không thành `khong_dau_hieu`) · P0.4 (`ngoai_7_lop`, `khong_phai_loi` giữ riêng khi export / train / chấm) · P1 (`de_xuat_may` không bị ghi đè khi người chốt) + canary (g)–(i). Bản duyệt = **v1.4** (khác v1.3 GPT đã kiểm).
2. Câu 7 §6 (D1b 4 loại bất định) duyệt theo khuyến nghị.
3. **Nghĩa của duyệt:** hợp đồng taxonomy (7 lớp, ID, S1, luật vẽ, D1 / D1b). **Chưa** phải chuẩn nhận diện lớp cho model — việc đó ở ALN-126 (QĐ 63, REF-014); P0.2 ma trận 21 cặp làm ở ALN-126 bước 1.
4. Hệ quả: FID-014 cần **v1.2** (engine bước 4 tách `thieu_thong_tin`; YAML nhãn nguồn 5 loại; dòng `UNRESOLVED` không dùng làm luật) — Claude viết, Andy duyệt. Code `classes.py` (ALN-043) kiểm danh sách mã đóng + `de_xuat_may` mở khoá.
