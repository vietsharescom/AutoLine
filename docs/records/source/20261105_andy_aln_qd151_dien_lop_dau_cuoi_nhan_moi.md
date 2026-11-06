# Andy 2026-11-05 — QĐ 151: ALN-182 đo điền lớp trên nhãn mới — số chính đầu-cuối từ box nháp Stage 0 + chẩn đoán trên box ground truth

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 23, giờ Andy UTC−5). Andy: "crushed + long scratch tôi đã tách vẽ ra rồi sao còn ở đây? thử nghiêm này sẽ chạy từ stagoe 0 hay chạy từ ground truth" → Claude nhận sai (ALN-181 gộp cặp dựa EXP-029 nhãn cũ) · "vì sao không chạy từ đầu stage 0, thử nghiệm này viết trong thử nghiệm nào" → Claude: EXP-029 README §9.1 chọn box ground truth (tư vấn CONS-047, Andy duyệt README QĐ 139); đề xuất ALN-182 báo cả hai số.
Lời Andy (nguyên văn): **"làm đi"**

**Nội dung QĐ 151:**
1. ALN-181 (gộp crushed + long scratch làm lớp tạm) **bỏ** — lỗi thời sau ALN-176 (119 / 139 crushed đã đổi sang long scratch).
2. ALN-182 thành thí nghiệm mới **ALN-EXP-038**: nhãn mới QĐ 138; **số chính = đầu-cuối** (box nháp Stage 0 thô A → máy điền lớp → vết vừa khớp box vừa đúng lớp); **chẩn đoán** = trên box ground truth.
3. "làm đi" = cho Claude **viết README DRAFT** — chưa phải duyệt README (QĐ 109): chạy sau khi Andy duyệt chính README.