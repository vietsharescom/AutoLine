# QĐ 278 — Tách abrasion thành lớp riêng · gộp gouge vào long scratch (Andy Tin #1396, 2026-11-13, phiên 46)

Bối cảnh: ALN-300 (RPT-046 v1.4 V1, cây lớp chung). Claude trình [V1_CAY_LOP README](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/README.md) §3 / §3b: gouge ↔ scratch không tách (AUC 0,52–0,70, EXP-065 §8.2 → QĐ 213 / 214); abrasion tách scratch (0,82) và deposit (0,78–0,81), **chưa kết luận với crushed** (chỉ so khác bộ LineVue ↔ Hydro); khuyên không gộp abrasion vào crushed.

Andy hỏi (Tin #1395): *"liên quan định nghĩa lớp phải có số liệu và ngưỡng … hydro không có gouge và abraasion hai từ này đến từ gpt … có nên để chung là crush? hay phải tách abrassion phụ thuộc vào số liệu thống kê"*

Nguyên văn Andy:
> *"như vậy tách abrassion. gouge thì gộp với long scrathc"* (Tin #1396)

Quyết định (chỉ đúng điều Andy nói — M1 / M2 của V1):
1. **Abrasion = lớp riêng** (L3 `ABRASION` dưới `SURFACE_DAMAGE`), không gộp vào crushed. Định nghĩa theo QĐ 212 / 215; ngưỡng vẫn TẠM.
2. **Gouge / gouge-nick gộp vào long scratch** (`LONG_SCRATCH`) — khẳng định lại QĐ 213 / 214.

Chưa quyết (chờ Andy): quy tắc mở lớp DRAFT ở README §3b · README thử nghiệm đo crushed ↔ abrasion cùng bộ LineVue · M3–M6.
Áp vào: `configs/taxonomy/canonical_classes_v0.1.yaml` · `source_class_mapping_v0.1.yaml` · sheet `ca_mo_ho`.
