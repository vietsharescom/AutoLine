# Andy 2026-11-01 — QĐ 67: chống hậu nghiệm hoá (HARKing) — 5 khoá GPT + một lần chia cho luật người + sổ đếm lượt nhìn

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 9, hàng đợi #425), lời Andy nguyên văn: **"ĐỒNG Y"** kèm đoạn dán: "Thêm §2.1 chống hậu nghiệm hoá vào EXP-016 v0.3. Ghi luật chung vào REF-014, để áp cho cả RPT-009, card và N1. Thêm 2 mục "khám phá" và "sai lệch so với kế hoạch" vào RPT-009. Làm sổ đếm lượt nhìn (code + test)."

Bối cảnh: ALN-CONS-031 v1.1 — GPT đề xuất 5 khoá chống HARKing cho EXP-016; Claude sửa phần fold cho luật người (một lần chia) + thêm đếm lượt nhìn (R28).

Cách hiểu của Claude (không phải lời Andy):
1. **5 khoá** áp cho EXP-016 và mọi bước dùng HYDRO_DATA (RPT-009, card, anchor, prompt, N1): đăng ký trước · khoá phương pháp + hash · tách kết quả theo kế hoạch / khám phá · không dùng fold đang kiểm để đặt luật cho chính fold đó · luật mới phải qua bài kiểm riêng, tiêu chí chốt trước.
2. **Luật máy** đặt theo từng fold (train fold k → chấm fold k). **Luật người** (Andy) dùng **một lần chia**: trang ca khó từ 4 fold, bài kiểm mù từ fold còn lại, bỏ mọi nhóm vết Andy đã xem ở REF-011.
3. **Sổ đếm lượt nhìn** `docs/records/SO_NHIN_FOLD.jsonl` (`scripts/so_nhin.py`): mỗi lần mô tả / đặt luật / chấm trên fold Hydro ghi 1 dòng, chuỗi sha chống sửa; báo cáo phải ghi "đã nhìn N lần".
4. Giữ một bộ tên: 5 nhãn nguồn (QĐ 63) cho card / luật + 4 nhãn trạng thái kết quả (`PRE_REGISTERED` · `EXPLORATORY` · `INSUFFICIENT_EVIDENCE` · `NOT_TESTED`) cho RPT-009 / README.
