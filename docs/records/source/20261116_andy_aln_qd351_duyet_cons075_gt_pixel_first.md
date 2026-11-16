# QĐ 351 — Duyệt ALN-CONS-075 v1.0 (xây Ground Truth theo kiến trúc mới) theo HAI MỨC + tổ hợp cờ độc lập cho Test Gold nghiệm thu (Andy Tin #1915, 2026-11-16, phiên 54)

Bối cảnh: [ALN-CONS-075 REPORT v1.0](../consultations/ALN-CONS-075_20261116_CONSULTATION_REPORT_TONG_HOP_XAY_DUNG_GT_PIXEL_FIRST.md) — 3 AI (Copilot · Grok · GPT) + tranh luận Andy ↔ Claude Tin #1889–#1912 + cross-check Grok (§6) / GPT (§7). Claude hỏi (Tin #1914): (1) duyệt theo 2 mức §5? (2) tổ hợp cờ cho Test Gold nghiệm thu = model-unseen + development-unseen + physical-segment-independent (video mới) + 4 điều kiện B4, annotation-blind không bắt buộc?

Nguyên văn Andy (Tin #1915):
> *"1. duyệt theo đúng hai mức trên. Đây là chấp thuận về cấu trúc và hướng kiến trúc, chưa phải lệnh GO thực thi cho B2/B4/B8/B9/B11/B12/B13. 2. Tôi duyệt tổ hợp điều kiện này ở mức hướng thiết kế để đưa vào README V4 v1.1. Chưa phải GO vận hành; Andy vẫn cần duyệt README theo QĐ109 trước khi thực hiện."*

Quyết định:
1. **Mức 1 — duyệt nguyên tắc (có hiệu lực ngay, không cần thử nghiệm):**
   - **B1** GT = pixel measurements + Technical Specification + Human Verification; pixel / thuật toán đề xuất và đo, không tự là GT; nhãn thật do người verify.
   - **B3** tên tập thống nhất + vị trí ô: Train · Validation (DEV) · Calibration · Tập đo công · **Test Gold** (chỉ tập này gọi là Gold; 1 lần / phiên bản đóng băng; không train / tune / prompt / RAG) · Reference Pixel GT; chia theo video (LineVue) / theo cụm khung (Hydro), không 70/15/15; cỡ Test Gold theo số vết / lớp.
   - **B5** chống rò dữ liệu giữ như V3.1 (chia theo video · `gold_lock` · lineage).
   - **B6** `_14` = Gold v1 có hạn chế, chỉ thử quy trình Gold, không phải Test Gold nghiệm thu; Test Gold LineVue = video mới (T45), chưa có → nghiệm thu cuối NOT EVALUABLE, không thay bằng E3 / `_14`; Hydro không có Test Gold cho detector (Legacy + Pixel GT mẫu + bảng bất đồng + bỏ-1-cáp); mọi báo cáo dùng `_14` ghi "Gold v1 có hạn chế — tham khảo".
   - **B7** phủ lớp theo nguồn × cáp × lớp; "8 lớp" = lá hiện có, cây mở rộng theo QĐ 285 / 84 / 324.
   - **B10** `NO_VALID_MASK` / `UNREVIEWED` ≠ `NON_DEFECT`.
   - **B14** góc scratch là đặc tính, không là điều kiện → T29 quyết riêng.
   - **B15** một kho dataset chung; model học trộn không cần biết nguồn; mỗi ảnh giữ metadata nguồn / cáp / video / đoạn cáp; ngưỡng theo nguồn; **chưa** duyệt kết luận "model trộn tốt hơn".
2. **Mức 2 — duyệt hướng, CHƯA GO thực thi:** **B2 · B4 · B8 · B9 · B11 · B12 · B13** — đưa vào README V4 EXP-113 v1.1 (Pixel GT Specification) + README đo bám pixel; chỉ thành quy trình chạy khi Andy duyệt **từng README** (QĐ 109).
3. **Tổ hợp cờ cho Test Gold nghiệm thu (mức hướng thiết kế, đưa vào README V4 v1.1):** **model-unseen + development-unseen + physical-segment-independent** (= video mới) **+ 4 điều kiện B4**; **annotation-blind không bắt buộc** (máy đề xuất trước theo Andy Tin #1897) — Gold ghi cờ `prior_proposal_exposure`. Chưa phải GO vận hành.

Thay đổi so với quyết định cũ: QĐ 325 G1 ("máy không chỉ chỗ ở lượt 1") → theo mức 2, chỉ thay khi README V4 v1.1 được duyệt. Gọi E3 là "gold" (QĐ 154, ALN-030) → nay E3 = Validation (DEV_REGRESSION, QĐ 327 — đã có).

Áp vào (cùng lượt): CONS-075 Status · TASK v0.2 (T01 / T02 / T35 / T20 + task mới đo bám pixel) · KE_HOACH_CHUAN v1.6 §0 · backlog · sổ cái. Khi viết: FID-002 v0.7 (B3 · B6 · B15) · FID-000 v1.0 (B3 · B4 cờ · B6 · B7) · DATASET_TABLE (B3 tên vai trò).
