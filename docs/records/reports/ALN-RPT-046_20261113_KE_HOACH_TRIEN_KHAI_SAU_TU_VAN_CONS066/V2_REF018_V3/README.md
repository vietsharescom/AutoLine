# V2 — REF-018 V3: sổ đặc tính kỹ thuật (ALN-301) · **v1.2** (v1.0 APPROVED QĐ 292 · Phần D QĐ 297 / 298 · rà xong 14/11)

Thuộc: [ALN-RPT-046 kế hoạch chuẩn v1.4](../ALN-RPT-046_KE_HOACH_CHUAN_v1.4.md) §4 V2 · QĐ 277 (D10: ngừng thêm ngưỡng vào V2, dựng V3 3 phần, không xoá số cũ) · cây lớp [V1 v1.0](../V1_CAY_LOP/README.md) (QĐ 287).
Loại việc: máy làm, **không phải thử nghiệm**. Andy xem: **§3 năm dòng mẫu** (~10 phút).

## 1. Đã làm
| Phần | Tệp máy (nguồn) | Nội dung |
|---|---|---|
| A Defect Specification | [defect_spec.yaml](../../../../../configs/ref018_v3/defect_spec.yaml) | 9 mục (8 lớp lỗi theo cây v1.0 + OTHER): định nghĩa · chuẩn nguồn (Hydro S1 / LineVue QĐ) · mức · dấu hiệu dương · ảnh · train (lớp / vùng âm) |
| B Annotation Specification | [annotation_spec.yaml](../../../../../configs/ref018_v3/annotation_spec.yaml) v0.2 | 5 hình học (defect_instance · tight_box · review_roi · **DENSE_REGION** · **uncertain_box**) · liên kết `defect_id · fragment_id · parent_region_id · class_id · annotation_version` · **quy tắc vùng li ti** (tách lớp khi phân biệt được · `mixed` · chưa chắc lớp → 1 candidate) · không dùng khe 0,5 sợi để gộp — theo EXP-113 v1.0 (QĐ 296); **số đo + ngưỡng vùng li ti: CHƯA CÓ** (EXP-072 / V4 / V11) |
| C Machine Specification | [machine_spec.yaml](../../../../../configs/ref018_v3/machine_spec.yaml) v0.2 | **70 dòng** (61 từ V2 không mất số + 9 dòng mức QĐ 290); mỗi dòng: `feature_id` · `f_id` · `ho_cong_thuc` · `cong_thuc_version` · node · vùng đo theo nguồn · `bat_dinh` (p10 / p50 / p90 + n) · trạng thái · quyền · `v2` |
| D Decision Specification | [decision_spec.yaml](../../../../../configs/ref018_v3/decision_spec.yaml) | đặc tính nào được dùng vào việc gì (QĐ 297 / 298) — §4b |
| Từ điển đặc tính | [feature_dictionary.yaml](../../../../../configs/ref018_v3/feature_dictionary.yaml) · sinh: `python scripts/ref018_tu_dien.py` | 28 khái niệm F · 8 họ công thức · **8 khái niệm cùng tên nhiều họ** (coh · canh · nham · L_p10 · ti_sang · lech_huong · C · rong_dai) → không so / không dùng chung ngưỡng giữa họ |
| Đọc / kiểm | [ref018_v3.py](../../../../../src/autoline/ref018_v3.py) · `tieu_chuan.doc_v3()` | cảnh báo (không chặn): thiếu trường · vùng đo · trạng thái / quyền · node · version · Phần D (thiếu dòng · việc lạ · loại box sớm) |
| Test | [test_ref018_v3.py](../../../../../tests/test_ref018_v3.py) | 24 xanh |
| Excel xem | [ALN-REF-018_V3_SO_DAC_TINH.xlsx](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) | sheet D_khung_muc_dich · D_decision_spec · C · A · B · E_feature_dictionary · E_ho_cong_thuc; ô vàng = Claude suy, cần kiểm · sinh lại: `python scripts/ref018_v3.py --excel` |

Thang trạng thái (CONS-066 P68) + bậc 0: **CANDIDATE** (chưa đủ) < MEASURED < MEASUREMENT_REVIEWED < SEMANTIC_VALIDATED < THRESHOLD_VALIDATED < TRANSFER_VALIDATED < OPERATIONAL_VALIDATED < FINAL. Quyền dùng tối đa: CANDIDATE = chỉ tham khảo · MEASURED…SEMANTIC = chỉ gắn cờ · THRESHOLD / TRANSFER = xếp hạng · OPERATIONAL / FINAL = quyết định.

## 2. Kết quả (máy suy, chưa ai duyệt) — cập nhật 14/11
| | 13/11 (v1.0) | **14/11 (v1.2)** |
|---|---|---|
| Số dòng | 61 | **70** (+ 9 mức QĐ 290) |
| **MEASURED** (n + vùng đo + nguồn phép đo ở ≥ 1 nguồn) | 10 | **21** (12 scratch + 9 mức) |
| CANDIDATE | 51 | 49 |
| Cao hơn MEASURED | 0 | 0 |
| Có `cong_thuc_version` (script + commit) | 0 | **62** |
| `bat_dinh` tách số p10 / p50 / p90 | 0 | 11 nguồn-dòng (còn lại dải nằm trong chữ) |
| Cảnh báo | 61 / 61 | **8 / 70** — chỉ còn "chưa có cong_thuc_version": số nằm trong tài liệu chuẩn REF-015 / thẻ lớp, không có script (ABRASION.rong · DEPOSIT.dL / bong_min / rong · WELDED.dL · SPACED / BENT / BROKEN.goc) |
| Được gắn cờ (Phần D) | — | 17 · **loại box 0** |

+2 MEASURED (14/11): `LONG_SCRATCH.dai_rong_mask` · `luat_scratch` — EXP-096 đo trên mask chuyên gia Hydro → điền vùng đo `mask_nguoi` (Claude suy, ô vàng). Không có AUC → Phần D vẫn chưa được làm gì.
Theo lớp: scratch 13 · deposit 12 · welded 12 · abrasion 8 · crushed 8 · broken 6 · spaced / bent 5 · corrosion 1.

## 3. Andy xem 5 dòng mẫu
| # | feature_id | Chỉ tiêu | Hydro | LineVue | Trạng thái · quyền | Vì sao |
|---|---|---|---|---|---|---|
| 1 | LONG_SCRATCH.nham | độ nhám | z ≥ 2,37 · AUC 0,89 · n 142 · mask | AUC 0,88 · n 209 · box GPT | **MEASURED** · chỉ gắn cờ | đủ n + vùng đo cả 2 nguồn; **khác vùng đo** (mask ↔ box) → chưa so chung được (RPT-046 §3.4) |
| 2 | LONG_SCRATCH.goc_truc | góc trục vết lệch sợi | ≥ 10° · AUC 0,97 · n 140 · mask | chưa tin cậy (pixel không đạt IoU) · n 200 | **MEASURED** · chỉ gắn cờ | Hydro đủ; LineVue có n nhưng phép đo chưa đạt |
| 3 | ABRASION.coh | phá vân | — (Hydro không có lớp) | 0,96 [0,69–1,04] · 47 box Andy | CANDIDATE · tham khảo | số nằm trong chữ, cột n trống → phải điền n / vùng đo mới lên MEASURED |
| 4 | DEPOSIT.dL | ΔL* (tối) | tối hơn nền, AUC 0,77 (chữ) | −22,94 [−41 … −12] | CANDIDATE · tham khảo | AUC / n không có cột riêng; LineVue đo theo nhóm v1 (cần đo lại theo v5) |
| 5 | BENT_STRAND.goc | góc so với sợi | ≈ 3° vs broken 13°, AUC 0,92, 15 vết (chữ) | — | CANDIDATE · tham khảo | có số tốt nhưng **chỉ trong chữ** → điền n = 15, vùng đo, AUC vào cột là lên MEASURED |

Andy trả lời: "đồng ý cách xếp" hoặc chỉ dòng sai.

## 4. Còn thiếu (ghi thật) — rà 14/11 (Andy Tin #1494 "làm cho xong v2 trước khi qua v3")
**V2 làm xong phần máy làm được không cần đo lại.** Còn lại thuộc bước sau hoặc cần Andy:

| # | Còn thiếu | Thuộc | Vì sao chưa làm ở V2 |
|---|---|---|---|
| 1 | 8 dòng chưa `cong_thuc_version` | V5 / V7 đo lại | số nằm trong tài liệu chuẩn, không có script |
| 2 | 8 khái niệm cùng tên nhiều họ công thức → chọn 1 họ | V5 / V7 | phải đo lại cùng họ mới so được |
| 3 | `so_video` · `so_cap` · `transfer_status` · hồ sơ theo cáp (P8) | **V3** (danh sách cáp / video) → V5 / V7 | V3 cho danh sách cáp |
| 4 | Số deposit / welded / abrasion LineVue đo theo nhóm v1–v3 → đo lại theo v5 (QĐ 283 / 284) | V5 / V7 | đo lại |
| 5 | Ngưỡng vùng li ti (mật độ / `eps`) | EXP-072 (P3–P4) | **cần Andy chấm 40 ô** |
| 6 | Quy ước vẽ vùng li ti đã kiểm 2 người | V4 pilot (P5) | thử nghiệm đã duyệt |
| 7 | Thuật toán gom cụm + tách lớp trong vùng (P6) | V11 EXP-B | README mới, chờ duyệt |
| 8 | Vùng đo **Claude suy** (ô vàng) · 58 ô "việc" Phần D Claude suy | Andy kiểm | — |
| 9 | ⚠️ **Định nghĩa scratch "chạy DỌC hướng sợi"** (defect_spec, từ T2-01) **mâu thuẫn số đo**: Hydro 140 vết **100 % lệch sợi > 10°** (p50 16,3°); Hydro S1 chỉ định nghĩa theo bề rộng (light < 1/3 sợi), không nói hướng | **Andy quyết** | đổi định nghĩa lớp = việc của Andy |

## 4b. Phần D Decision Specification — "đặc tính nào được dùng vào việc gì" (QĐ 297, 14/11)
**Mục đích:** máy đo được nhiều số trên mỗi box; Phần D ghi rõ với từng số đo máy được làm gì với box và cần bằng chứng gì — để máy **không tự xoá vết thật bằng số chưa kiểm** (EXP-102 mất vết do top-7 + cổng · EXP-104 / 106 / 108 / 109 hậu xử lý chỉ đổi R ↔ công). Mục tiêu dự án = bớt công người (QĐ 107): loại đúng box sai thì bớt xoá, loại nhầm box đúng thì mất vết → quyền loại box đi sau bằng chứng.

Tệp: [decision_spec.yaml](../../../../../configs/ref018_v3/decision_spec.yaml) (chỉ cột **việc** ghi tay) · tính: `ref018_v3.quyet_dinh_dong()` · Excel sheet `D_khung_muc_dich` + `D_decision_spec` · test 5.

| Hành động máy với box | Rủi ro nếu số sai | Trạng thái tối thiểu |
|---|---|---|
| gắn cờ — chú thích "nghi …" | gần như không | MEASURED |
| xếp hạng — box chắc lên duyệt trước | thấp | THRESHOLD_VALIDATED |
| gợi lớp — điền sẵn lớp, người sửa | vừa (người bị neo) | THRESHOLD_VALIDATED, trong phạm vi |
| chấm mức — điền sẵn mức | vừa | THRESHOLD_VALIDATED, trong phạm vi |
| **loại box** — người không thấy | **cao: mất vết thật** | **OPERATIONAL_VALIDATED** (bớt xoá mà R không giảm, video riêng) |

**Phạm vi** = nguồn có n + vùng đo + **AUC**; nguồn khác = chưa được.

**Kết quả 70 dòng (máy tính, 14/11):**
| Việc | Số dòng | Được gắn cờ | Ghi chú |
|---|---|---|---|
| tìm vết (vết ↔ nền) | 53 | 7 (scratch, Hydro + LineVue) | 46 CANDIDATE — số trong chữ, thiếu n / vùng đo / AUC |
| gọi lớp (lớp ↔ lớp) | 5 | 1 (goc_truc, **chỉ Hydro**) | LineVue n 200 nhưng chưa AUC → ngoài phạm vi |
| chấm mức | 9 | 9 (chỉ Hydro) | QĐ 290 ngưỡng tạm |
| luật gộp | 1 | 0 | EXP-096 / 097 KHÔNG ĐẠT |
| không dùng (V2 loại) | 2 | 0 | |
| **Loại box** | | **0 / 70** | |

58 / 70 cột "việc" do **Claude suy** (ô vàng Excel): AUC trong V2 so vết ↔ nền → "tìm vết"; 5 dòng so lớp ↔ lớp → "gọi lớp". Andy kiểm.
Excel đã sinh lại 14/11 (Tin #1482): sheet `D_khung_muc_dich` + `D_decision_spec` đứng đầu tệp.

## 5. Việc tiếp
V3 (ALN-302) kiểm kê + split theo video → điền `so_video` / `so_cap` cho Machine Spec · README V4 EXP-A (ALN-303) trình Andy.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-14 | Andy Tin #1494 "làm cho xong v2": **P1** defect_spec scratch bỏ luật khe 0,5 sợi (→ giả thuyết V4) · annotation_spec v0.2 (DENSE_REGION · uncertain_box · liên kết id · quy tắc vùng li ti) · **P2** từ điển đặc tính 28 F + họ công thức + `cong_thuc_version` 62 / 70 + `bat_dinh` · QĐ 298 coh / L_tb · §1 / §2 / §4 rà lại |
| v1.1 | 2026-11-14 | **QĐ 297** (Andy Tin #1481): thêm Phần D Decision Specification (§4b) · double check Copilot: [DOUBLE_CHECK_COPILOT_20261114.md](DOUBLE_CHECK_COPILOT_20261114.md) |
| **v1.0 APPROVED** | 2026-11-13 | **QĐ 292** (Andy Tin #1428): V3 chính thức, V2 đóng băng · thêm 9 dòng mức (QĐ 288 / 290) · phần A định nghĩa âm (QĐ 289) |
| v0.1 DRAFT | 2026-11-13 | Tạo (ALN-301, sau QĐ 287 Tin #1413) |
