# QĐ 355 — Sửa README EXP-113 v1.1 theo cross-check Copilot + GPT: định nghĩa pixel 3 vùng vào Sổ đặc tính v0.4, bảng năng lực tách riêng, neo B2 theo proposal + đối chứng B1r, provenance tách / gộp, test V1–V15 (Andy Tin #1939–#1942, 2026-11-16, phiên 55)

Bối cảnh: phiếu [GUI_AI_CROSSCHECK_EXP113_v11](../consultations/ALN-CONS-075/GUI_AI_CROSSCHECK_EXP113_v11.md). Nguyên văn: [Copilot](../consultations/ALN-CONS-075/copilot_crosscheck_exp113_20261116.md) · [GPT](../consultations/ALN-CONS-075/gpt_crosscheck_exp113_20261116.md). Grok chưa trả lời.
- Tin #1939: *"ohân tích đánh giá chi tiết copilot. trình báo cáo"* · Tin #1940: *"continue"*
- Tin #1941: *"phân tích đánh giá chi tiết copilot. trình báo cáo …GPT.md"* (tệp GPT)
- Tin #1942: **"đồng ý"** (13 chỗ sửa Claude trình ở Tin #1941)

## Quyết định (13 chỗ)
1. **Định nghĩa pixel theo lớp → Sổ đặc tính** (`defect_spec.yaml` v0.3 → **v0.4**: `pixel_bang_chung` · `pixel_ngu_canh` · `pixel_chong_lan` cho 8 lớp + OTHER; Excel sheet A thêm cột). README EXP-113 chỉ trỏ phiên bản (GPT câu 7; thay schema 11 trường của Copilot).
2. **Bảng năng lực công cụ** tách khỏi định nghĩa; mỗi số ghi nguồn (SAM 3 = EXP-099 Hydro · ra khối = EXP-138 LineVue), EXPLORATORY.
3. Tên lớp chuẩn `*_STRAND`.
4. Biên mờ = `AMBIGUOUS_BOUNDARY` + vùng lõi; hiện tượng chồng = 2 annotation; cặp dễ nhầm theo Sổ.
5. Neo B2: đơn vị proposal; ghép proposal ↔ B ↔ B1r ↔ B2; 3 loại neo có tử / mẫu; cờ 0,30 = ngưỡng vận hành chưa hiệu chuẩn.
6. **Lượt vẽ lại mù K3 (B1r) làm đối chứng** thay đổi tự phát; thứ tự B → B1r → B2, xáo ROI; báo hiệu B2 − B1r. (Claude sửa nhận định Tin #1940 "neo = cận dưới" — chỉ đúng một nửa.)
7. B2 = `WORKFLOW_ANCHOR_AND_TIME_PILOT · NOT_GOLD · NOT_MODEL_UNSEEN`; lưu 3 tệp B / machine / B2; provenance từng thành phần nguồn đề xuất.
8. Provenance tách / gộp / sửa / bỏ; `UNCLASSIFIED_PROVENANCE`, không tự gán.
9. Gold: ẩn tên nguồn ≠ blind → `machine_assisted`.
10. Hai luồng: nhãn vận hành (train được) ↔ Gold (máy vẫn đề xuất trước theo QĐ 351 B4, không train).
11. Ba loại đồng thuận (intra-rater · human–AI · inter-annotator); PASS (1)–(4) giữ QĐ 296.
12. Unit test V1–V15 (mù kiểm ở tầng dữ liệu).
13. QĐ này + sổ cái; P2 ghi chờ (B3 ROI chưa xem · phân tầng theo nguồn).

**Không theo:** Gold "không xem máy lượt đầu" (Copilot — trái QĐ 351 B4 / Andy #1897) · schema 11 trường mới (→ Sổ) · B2 sau spec v0.2 · nhập FID-000 M11 vào tiêu chí PASS EXP-113.

README EXP-113 vẫn **v1.1 DRAFT** — chờ Andy duyệt (QĐ 109); v1.0 (QĐ 296) giữ hiệu lực.
