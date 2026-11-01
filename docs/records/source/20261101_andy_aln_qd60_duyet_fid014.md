# Andy 2026-11-01 — QĐ 60: duyệt ALN-FID-014 (khai báo lớp — card, prompt, anchor, gọi tên theo thuộc tính)

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 9, hàng đợi #387), lời Andy nguyên văn: **"docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md approve"**

Ngay trước đó (#384–#386) Claude viết FID-014 v0.2 theo ALN-CONS-028 F05, F07–F14, F29 + nháp CONS-026 §4.18.6, rồi thêm Phụ lục A (nội dung khoá 12 trường) + Phụ lục B (câu hỏi kiểm cho AI) để tệp tự đủ khi gửi AI đã tư vấn trước (Andy #386).

Cách hiểu của Claude (không phải lời Andy):
1. Andy **duyệt FID-014** → Status **v1.0 APPROVED**; nội dung = v0.2 (gồm Phụ lục A, B), không đổi chữ.
2. **5 câu §6 duyệt theo khuyến nghị:** (1) nội dung v0.2 · (2) nhánh T11a → `out_of_scope`, T11b → `not_defect`, kèm dấu hiệu lỗi → `uncertain` · (3) 6 mã `uncertainty_reason` mới vào FID-007 D1 qua **FID-007 v1.3** (viết ngay, bước 2) · (4) chữ khách chỉ lưu hồ sơ, anchor Hydro theo fold, tiếng Anh bản model · (5) gọi tên bằng VLM là đối tượng đo của N1, người chọn lớp cuối.
3. Andy duyệt **không chờ GPT kiểm Phụ lục B** — ghi để biết; nếu sau này GPT kiểm và có P0 → sửa = phiên bản mới + QĐ mới.
4. Mở khoá **ALN-056** (code `declare.py` + `g5.py` + 3 chỗ vướng `leak_guard`, test đỏ trước) và **ALN-119** (README N1 dùng FID này).
5. Không bao gồm: commit / push; chạy GPT (N1 cần README chốt tiêu chí trước).
