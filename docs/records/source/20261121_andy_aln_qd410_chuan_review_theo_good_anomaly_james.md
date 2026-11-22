# QĐ 410 — Chuẩn để NGƯỜI REVIEW (sau Stage 0 / Good enough) = ranh giới GOOD / ANOMALY của khách (James), không theo Hydro (Andy, phiên 71, 2026-11-21)

Nguyên văn Andy (Tin #2857):
> *"1. sau stage 0 là good enough mà human phải review. mà human review thì phải dựa vào chuẩn. 2. nhưng lần trước andy làm là theo hydro rồi tự chấm không đúng. 3. lần này bám theo chuẩn của jame là good và anomally. mặc dù có mix nhau nhưng cơ bản có thể dựa vào đây làm chuẩn. 4. tôi cần có bộ chuẩn này đề đi tiếp."*

## Quyết định
1. Người review (cổng Good enough sau Stage 0 · chấm lô Stage 1) **phải dựa vào một bộ chuẩn**.
2. Chuẩn = **ranh giới GOOD / ANOMALY của khách (James)** — thư mục `data/raw/linevue/good/…` (khách chấp nhận) ↔ `anomaly/…` (không đạt). Thư mục có lẫn nhưng **cơ bản dùng được làm chuẩn**.
3. **Không** dùng chuẩn Hydro để review LineVue (lần trước Andy chấm theo Hydro → không đúng).
4. Claude dựng **bộ chuẩn review LineVue v1** để đi tiếp → [ALN-RPT-059](../reports/ALN-RPT-059_20261121_BO_CHUAN_REVIEW_LINEVUE_V1/README.md) (DRAFT — Andy duyệt nội dung: CLAUDE.md §2 "chuẩn annotation = Andy quyết").

## Bổ sung
- **Andy Tin #2858 "ok"** — duyệt ALN-RPT-059 v1.0 (§5 mục 1–4): bộ chuẩn review LineVue v1 **APPROVED**; dựng lại trang lô Y143 / OP02 / OP03 theo bộ chuẩn (ALN-393).

## Không thuộc QĐ này
- Sửa / dời ảnh trong thư mục khách (không — ảnh lẫn chỉ ghi cờ).
- Thay QĐ 372 (chuẩn vẽ v0.2) / QĐ 396 (luật đạt / không đạt) — bộ chuẩn v1 dựa trên chúng; điểm nào khác → nêu trong RPT-059, Andy quyết.
- Nhãn cũ chuẩn Hydro (pilot / Q4) — giữ làm lịch sử; không dùng làm chuẩn review.

## Ghi vào
ALN-RPT-059 · PROJECT_STATUS §QUYẾT ĐỊNH · SO_CAI SC-20261121-22 · `scripts/bo_chuan_review.py`.
