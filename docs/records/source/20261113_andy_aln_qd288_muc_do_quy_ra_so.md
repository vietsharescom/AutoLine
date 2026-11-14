# QĐ 288 — Định nghĩa mức (light / important …) phải quy ra số từ khảo sát (Andy Tin #1418, 2026-11-13, phiên 46)

Bối cảnh: Claude báo (Tin #1415–#1417) ngưỡng S1 "1/3 sợi" của scratch không đo lại được trên box / mask Hydro; Andy trước đó: *"ngưỡng phải dựa vào số liệu khảo sát"* (Tin #1415).

Nguyên văn Andy:
> *"khi đã phân defect type là thống nhất , và cả định nghĩa light hay importan phải quy ra số"* (Tin #1418)

Quyết định:
1. Sau khi bộ lớp thống nhất (V1, QĐ 287), **mọi mức độ** (light / important · superficial / partial / deep · partial / complete / extracted · abrasion nhẹ / rõ / nặng) phải có **định nghĩa bằng số** lấy từ **số liệu khảo sát**, không chỉ chữ S1.
2. Ngưỡng số đưa vào REF-018 V3 Machine Spec (vai trò `muc_do`), trạng thái theo thang 7 bậc; chưa đủ số → ghi thiếu.

Khảo sát cùng lượt (Claude, mô tả số đã đo — QĐ 227): [khao_sat_muc_do.py](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/khao_sat_muc_do.py) trên 3.820 box Hydro có mức chuyên gia (7 lớp, 9 video), AUC + KTC bootstrap theo video:

| Lớp · cặp mức | Số tách tốt nhất (Hydro) | AUC [KTC video] | Ngưỡng | Bắt mức nặng / mức nhẹ vượt | Đạt QĐ 285 (≥ 0,75 · cận dưới ≥ 0,70)? |
|---|---|---|---|---|---|
| scratch light → important | bề rộng box (sợi) | 0,86 [0,77–0,90] | > 2,18 sợi | 87 % / 25 % | ✅ |
| crushed light → important | diện tích mask (sợi²) | 0,82 [0,76–0,99] | > 1,83 sợi² | 100 % / 39 % | ✅ |
| bent light → important | bề rộng dải tối | 0,97 [0,93–1,00] | > 0,65 | 100 % / 7 % | ✅ |
| spaced light → important | bề rộng box (sợi) | 0,86 [0,73–0,92] | > 4,86 sợi | 81 % / 17 % | ✅ |
| deposit light → important | năng lượng cạnh (ít cạnh hơn) | 0,81 [0,67–0,89] | < 108 | 88 % / 43 % | ❌ cận dưới 0,67 |
| welded superficial → partial | bề rộng box (sợi) | 0,79 [0,63–0,90] | > 3,28 sợi | 62 % / 15 % | ❌ cận dưới 0,63 |
| welded partial → deep | bề rộng dải tối | 0,79 [0,69–0,91] | > 0,68 | 68 % / 22 % | ❌ cận dưới 0,69 |
| broken partial → complete | L* p10 (tối hơn) | 0,88 [0,73–0,98] | < −34 | 81 % / 9 % | ✅ |
| broken complete → extracted | chiều dài box (sợi) | 0,98 [0,96–0,99] | > 3,56 sợi | 97 % / 11 % | ✅ |

Giới hạn: chỉ Hydro (LineVue chưa có mức chuyên gia) · nhiều số là cỡ **box Hydro** (cách vẽ trùm rộng) → chưa chuyển được sang box LineVue · abrasion chưa có số mức.
