# QĐ 272 — Kéo sớm EXP-106 (chuỗi RF → đặc trưng → BANG_CHINH → DINOv2-kNN → xếp hạng) trên nhãn pilot, sau EXP-108, không chờ W3 (Andy Tin #1319, 2026-11-13, phiên 44)

Bối cảnh: Andy hỏi (Tin #1318) "khi nào mới làm RF Box → Feature → BANG_CHINH → DINO-kNN → Ranking". Claude trả lời: chuỗi này = W9 (EXP-106 + FID-020, giai đoạn G2 ALN-RPT-045, chờ nhãn W3); EXP-108 đang chạy là bản đầu (Feature + Ranking); đề xuất khi EXP-108 có kết quả thì viết EXP-106 v0.1 = cả chuỗi trên nhãn pilot (BANG_CHINH làm đặc trưng, DINOv2-kNN kho bỏ-1-video), so với EXP-108; chạy lại khi có nhãn W3. Hỏi: "Andy đồng ý hướng kéo sớm EXP-106 sau EXP-108 không?"

Nguyên văn Andy:
> *"ok"* (Tin #1319)

Quyết định:
1. Đổi thứ tự RPT-045: EXP-106 (W9) làm **ngay sau EXP-108**, trên nhãn pilot, không chờ W3; W3 về thì chạy lại kho lớn.
2. README EXP-106 v0.1 vẫn phải Andy duyệt trước khi chạy (QĐ 109).
