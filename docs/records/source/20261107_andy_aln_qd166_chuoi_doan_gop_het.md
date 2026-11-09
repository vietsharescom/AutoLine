# Andy 2026-11-07 — QĐ 166: chuỗi đoạn vết A–B–C gộp hết (luật 0,5 sợi)

Nguồn: chat phiên AutoLine 28 (giờ Andy UTC−5, 07/11), hàng đợi phiên 28 #2–4.

Bối cảnh: GPT phản biện [ALN-REF-016](../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) v0.1 (P0.2): chuỗi ≥ 3 đoạn cùng trục, mỗi khe liền kề ≤ 0,5 sợi nhưng hai đầu xa nhau — gộp dây chuyền hay đặt trần chiều dài? Claude giải thích: 0,5 sợi là ranh giới (khe ≤ 0,5 sợi → gộp 1 box; > 0,5 sợi → tách); code hiện tại `gop_vet_dai` (`src/autoline/be_rong_soi.py`) lặp tới khi ổn định = gộp hết chuỗi, không trần chiều dài; EXP-044 (Q4 ĐẠT) chạy theo cách này. Claude hỏi: "Andy giữ cách hiện tại (gộp hết) không?"

Lời Andy (nguyên văn): **"đồng ý duyệt"**

**Nội dung QĐ 166:** chuỗi đoạn vết cùng trục mà **mọi khe liền kề ≤ 0,5 sợi → gộp hết thành 1 box**, không đặt trần chiều dài (giữ code hiện tại). Có một khe > 0,5 sợi → tách tại khe đó. Áp cho máy (nháp Stage 1) và người vẽ (REF-016 V2 / V6).

Không thuộc QĐ này (chưa duyệt): các sửa khác của REF-016 v0.2 theo phản biện GPT · 3 câu §3.8 · đổi cách đo khe sang trục cáp (hiện đo theo trục dọc ảnh — ghi thật vào REF-016 khi viết v0.2).
