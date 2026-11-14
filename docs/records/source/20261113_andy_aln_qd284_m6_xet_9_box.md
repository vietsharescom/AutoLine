# QĐ 284 — Andy xét 9 box M6 · dấu hiệu dưới ngưỡng = không lỗi, chỉ ghi nhận (Andy Tin #1406, 2026-11-13, phiên 46)

Bối cảnh: ALN-300 V1 cây lớp, ca M6 — 9 box nhãn ghi mâu thuẫn; Claude dựng tấm [M6_9_box.png](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/M6_9_box.png) (Tin #1405).

Nguyên văn Andy:
> *"F073 vết đen thấy rõ không phải lỗi, dơ bụi. , f117 abrasion nhẹ không thấy mốc. , 147 abrrasion có thấy rõ, 118 abrasion ghi nhận dài chưa phải lỗi, 137 không phải lỗi, 126 abrasion không phải lỗi, 144 abrasion ghi nhận dài chưa phải lỗi, 066 scratch năng, 145 abrassion ghi nhận dài chưa phải lỗi"* (Tin #1406)

Quyết định:
| Box | Andy | Nhóm v4 → v5 |
|---|---|---|
| F073 | vết đen rõ, dơ bụi — không lỗi | abrasion → **không lỗi** |
| F117 | abrasion nhẹ, không thấy mốc | abrasion (mức nhẹ) |
| F147 | abrasion thấy rõ | abrasion (mức rõ) |
| F118 · F144 · F145 | abrasion ghi nhận, dài, chưa phải lỗi | không lỗi (F144 / F145 từ ô F) + ghi nhận abrasion, dài |
| F126 | abrasion, không phải lỗi | ô F → không lỗi + ghi nhận abrasion |
| F137 | không phải lỗi | không lỗi |
| F066 | scratch nặng | long scratch (mức important) |

Luật rút ra (Claude, từ 4 ca F118 / F126 / F144 / F145): **dấu hiệu lỗi dưới ngưỡng + không vết = KHÔNG LỖI; dấu hiệu chỉ ghi nhận** (thuộc tính `dau_hieu_ghi_nhan`) — không phải xung đột.
Tệp: nhóm Andy **v5** [`nhom_andy_v5_20261113.csv`](../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v5_20261113.csv) (v4 giữ nguyên; sha256 `e24aac04a5c1bec3c78baf1ef295c7ef709bf7789cb28e55784f39233a615d35`): abrasion 48 → 47 · không lỗi 3 → 7 · ô F 7 → 4. Chưa di chuyển ảnh cắt.
