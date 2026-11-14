# QĐ 290 — Nhận 6 ngưỡng mức (light / important …) làm ngưỡng TẠM (Andy Tin #1424, 2026-11-13, phiên 46)

Bối cảnh: QĐ 288 (mức phải quy ra số) — khảo sát 3.820 box Hydro, 6 / 9 cặp mức đạt quy tắc QĐ 285. Claude hỏi có nhận 6 ngưỡng làm ngưỡng tạm; Andy hỏi lại "1 có phải là chấm đen" (Tin #1423), Claude giải thích (không phải; máy chỉ gợi ý mức, người chốt).

Nguyên văn Andy:
> *"đồng ý"* (Tin #1424)

Quyết định — 6 ngưỡng TẠM (máy gợi ý mức, người chốt; chỉ gắn cờ):
| Lớp | Mức nặng khi | AUC [KTC video] |
|---|---|---|
| scratch light → important | bề rộng box > 2,18 sợi | 0,86 [0,77–0,90] |
| crushed light → important | diện tích mask > 1,83 sợi² | 0,82 [0,76–0,99] |
| bent light → important | bề rộng dải tối > 0,65 | 0,97 [0,93–1,00] |
| spaced light → important | bề rộng box > 4,86 sợi | 0,86 [0,73–0,92] |
| broken partial → complete | L* p10 < −34 | 0,88 [0,73–0,98] |
| broken complete → extracted | dài box > 3,56 sợi | 0,98 [0,96–0,99] |
Máy: trường `chap_nhan_tam` trên 6 dòng `muc_do` trong `configs/ref018_v3/machine_spec.yaml` (trạng thái giữ MEASURED, quyền chỉ gắn cờ). Giới hạn: chỉ Hydro, box Hydro; chưa áp cho LineVue. Chưa nhận: deposit · welded (chưa đạt).

Bổ sung (Andy Tin #1425): *"chờ có data thì sẽ cập nhật lại"* — ngưỡng tạm này cập nhật lại khi có dữ liệu mới (mức LineVue, deposit / welded, box chặt V4); cập nhật = dòng mới trong REF-018 V3 + QĐ mới.
