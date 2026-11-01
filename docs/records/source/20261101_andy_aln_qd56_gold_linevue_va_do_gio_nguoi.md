# Andy 2026-11-01 — QĐ 56: gold LineVue (V11) + đo giờ người (V10) theo ALN-CONS-026 §4.22

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 8, hàng đợi #332), lời Andy nguyên văn: **"đồng ý claude"**

Ngay trước đó (Tin #331) Claude đề xuất ở ALN-CONS-026 v0.22 §4.22 và hỏi 4 câu (§4.5 câu 12):
- (a) Chọn khung gold LineVue theo cụm EDA, không chờ thu gọn khung?
- (b) Chia gold theo P-a hay P-b? (P-a đề xuất: 1 video gold cổng + 1 video holdout bàn giao chạy một lần — đúng SRS-CS-009 · P-b: gộp 2 video làm gold cổng, holdout dựng sau)
- (c) Mức recall cho phép bao nhiêu? "Lớp trọng yếu" là gì? (đề xuất: recall giảm ≤ 0,05; lớp trọng yếu = các lớp đủ ~30 vết độc lập trong gold)
- (d) Có đo nhánh nháp GPT trước khi có model nền không?
Kèm: "Andy chốt xong, tôi viết FID-002 và README EXP-006."

Cách hiểu của Claude (không phải lời Andy):
1. "đồng ý claude" = nhận **khuyến nghị Claude** cho cả 4 câu: **(a) có** · **(b) P-a** · **(c) recall giảm ≤ 0,05; lớp trọng yếu = lớp có ≥ ~30 vết độc lập trong gold LineVue (đếm ở bước G2)** · **(d) có**.
2. (a) là cách hiểu SRS-DATA-005 **cho riêng gold**: "đã thử thu gọn khung" = EXP-011 (KHÔNG ĐẠT); gold chọn 1–2 khung / cụm @ 30 khung (EXP-000). Thu gọn khung cho **train** vẫn theo FID-015 / EXP-001.
3. Cho Claude viết **FID-002 (DRAFT)** + **README EXP-006 (DRAFT)** theo §4.22; cả hai cần Andy duyệt trước khi chạy.
4. **Không** bao gồm §4.5 câu 0–11 (kết luận §4.20, FID-014 v0.2, FID-000 v0.7, FID-007 D1, thuê chuyên gia…) — các câu đó chưa chốt.
