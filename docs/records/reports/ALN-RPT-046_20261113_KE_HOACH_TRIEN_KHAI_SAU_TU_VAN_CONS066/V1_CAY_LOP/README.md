# V1 — Cây lớp chung L0–L3 + bảng ánh xạ nguồn (ALN-300) · **v1.1 APPROVED (QĐ 289; v1.0 QĐ 287)**

Thuộc: [ALN-RPT-046 kế hoạch chuẩn v1.4](../ALN-RPT-046_KE_HOACH_CHUAN_v1.4.md) §4 V1 · QĐ 277 (D4, D8) · Tin #1393 / #1394 (2026-11-13).
Loại việc: máy làm, **không phải thử nghiệm** (không cần README EXP). Andy xem ~20 phút: **§4 ca mơ hồ** = sheet `ca_mo_ho` trong [CANONICAL_TAXONOMY_v0.1_r2.xlsx](CANONICAL_TAXONOMY_v0.1_r2.xlsx).

## 1. Đã làm
| Bước | Tệp | Nội dung |
|---|---|---|
| 1 | [canonical_classes_v0.1.yaml](../../../../../configs/taxonomy/canonical_classes_v0.1.yaml) | CANONICAL_CLASSES v0.1: 30 node (L0 3 · L1 7 · L2 19 · L3 1); mức độ · thuộc tính · cờ nhãn · trạng thái quyết định tách riêng |
| 2 | [source_class_mapping_v0.1.yaml](../../../../../configs/taxonomy/source_class_mapping_v0.1.yaml) | SOURCE_CLASS_MAPPING v0.1: 66 dòng · 5 nguồn (Hydro · LineVue nhom_andy v3 · lop_andy · thư mục Andy1011 · từ khoá GPT); mỗi dòng có `do_tin` + `mapping_rule_version`; dòng mơ hồ có `ma_mo_ho` M1–M6 |
| 3 | [canonical_taxonomy.py](../../../../../src/autoline/canonical_taxonomy.py) | đọc + kiểm hợp đồng + tra nhãn (`tra`, `tra_chuoi_the`): nhãn lạ → không đoán; thẻ rơi 2 nhánh L0 → `CONFLICT_REVIEW` |
| 4 | [test_canonical_taxonomy.py](../../../../../tests/test_canonical_taxonomy.py) | 35 test xanh: 18 ca nhãn / cây sai bị bắt · gouge → scratch (QĐ 213 / 214) · phủ đủ nhãn CSV v3 + thư mục Andy1011 · Hydro khớp manifest |
| 5 | [CANONICAL_TAXONOMY_v0.1_r2.xlsx](CANONICAL_TAXONOMY_v0.1_r2.xlsx) | sheet `ca_mo_ho` (M1–M6 + căn cứ + dữ liệu đếm) · `cay_lop` (cột `can_cu`) · `anh_xa` (cột `ma_mo_ho`, dòng mơ hồ tô vàng) · `phu_nhan_linevue`; sinh lại: `python scripts/cay_lop_sheet.py` |

**[QĐ 324, 15/11] Chuẩn = cây lớp này + bảng đặc tả có đo (REF-018 V3), chung cho máy và người; bộ lớp tăng / giảm theo khách (QĐ 285).** Định nghĩa Hydro S1 chỉ là tham chiếu ban đầu. *(Bản trước — QĐ 279: lớp có ở Hydro → định nghĩa Hydro S1 làm chuẩn; abrasion → định nghĩa bổ sung LineVue.)*

Giữ nguyên: 7 lớp Hydro + định nghĩa S1 (cây chỉ trỏ [hydro7_manifest.yaml](../../../../../configs/taxonomy/hydro7_manifest.yaml), máy kiểm mức độ khớp) · hồ sơ `hydro7` + `taxonomy.py` không đổi.

## 2. Cây lớp
```
DEFECT (lỗi)
├─ MATERIAL_REMOVAL ── LONG_SCRATCH [Hydro 4] (gồm gouge-nick — QĐ 213 / 214; độ dài = thuộc tính) · ABRASION [LineVue, QĐ 278 / 279]
├─ DEFORMATION ─────── CRUSHED [Hydro 5] · BENT_STRAND [Hydro 3]
├─ STRAND_SEPARATION ─ SPACED_STRAND [Hydro 6] · BROKEN_STRAND [Hydro 1] (QĐ 289)
├─ FUSION ──────────── WELDED_STRAND [Hydro 2] (kim loại chảy — QĐ 220)
└─ SURFACE_DEPOSIT ─── DEPOSIT [Hydro 7] (gồm sém chưa chảy — QĐ 220)
NON_DEFECT (không lỗi)
└─ NON_DEFECT_APPEARANCE ── OTHER (QĐ 280, lớp gom)
                            ├─ cờ (D8): GLARE · SHADOW · DISCOLORATION
                            └─ DIRT_MOLD (N01) · BLACK_SPOT (cảnh báo, đo tách deposit) · STRAND_GAP_DIRT (N03) · NORMAL_TEXTURE (N04)
                               · ACCESSORY (N05) · OUTSIDE_CABLE (N09) · OXIDATION_PITTING (chưa có mẫu) · CORROSION
UNCERTAIN (chưa chắc → người)
└─ UNRESOLVED (hình thái mới ngoài cây — trống)
```
**Không phải lớp:** mức độ (Hydro S1 nguyên chữ; abrasion nhẹ / rõ / nặng) · thuộc tính (hướng · biên / giữa · vùng dày đặc · chồng lấn · sáng / tối · **độ dài** · đứt đoạn · dưới ngưỡng · tình trạng bề mặt cấp ảnh) · cờ nhãn · trạng thái quyết định **[QĐ 311 / 316 / 320] PREFILL · REVIEW · CONFLICT_REVIEW · UNCERTAIN_REVIEW · NO_OPINION — không có REJECT, không xoá candidate** *(bản trước ghi KEEP / REVIEW / REJECT / UNCERTAIN / CONFLICT_REVIEW)*.

## 3. Căn cứ lớp ngoài Hydro + dữ liệu đếm được từ đâu
**Dữ liệu đếm:** [`nhom_andy_v3_20261110.csv`](../../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v3_20261110.csv) — 461 box LineVue. **Box do GPT zero-shot vẽ** (RPT-030 v3: 438 · EXP-045: 23) → Andy đặt tên trên trang đánh dấu (cột `lop_andy`) → Andy chuyển thư mục `runs/ALN-EXP-065/cat_chuan/` (v1 09/11 → v2 QĐ 220 → v3 10/11). **Một người xếp, box lỏng, không phải gold, không phải chuyên gia Hydro.**

| Lớp | Hydro có? | Căn cứ | Dữ liệu | Kết luận |
|---|---|---|---|---|
| gouge-nick | không | QĐ 213: Andy đặt điều kiện "số đo không chênh thì gộp scratch"; đo EXP-065 §8.2: sâu AUC 0,53–0,57 · mất vật liệu 0,52–0,54 · rộng 0,70 (gouge còn hẹp hơn) → **không tách**; QĐ 214: tên xuất `scratch` | 87 box / 19 ảnh / 8 video | **Không có lớp riêng** → LONG_SCRATCH. v0.1 lần đầu Claude để GOUGE_NICK là **sai** (đặt theo CONS-066 / kế hoạch, bỏ qua số đo QĐ 213) — đã sửa |
| abrasion | không | QĐ 212 (định nghĩa Andy: ma sát cạ, càng to càng sáng càng nặng) · QĐ 215 (sáng nổi + phá vân + bóng mịn); EXP-065 §8.9: tách scratch AUC 0,82 · deposit 0,78–0,81; **không tách crushed Hydro** | 48 box / 22 ảnh / 10 video; GPT gọi abrasion 120 lần, Andy đồng ý 18 (15 %) | Giữ lớp LineVue, ghi **PILOT**: mẫu nhỏ + box lỏng + 1 người → đo lại trên box chặt (V4) + người 2 (D9) trước khi FINAL |

Chạy bảng ánh xạ trên 461 box: LONG_SCRATCH 335 (248 + 87 gouge) · DEPOSIT 56 · ABRASION 48 · chưa ánh xạ (`o_F_EXP045`) 7 · khác 5 · WELDED 4 · không lỗi 3 · chấm đen cảnh báo 2 · CRUSHED 1. Cột `lop_andy`: 452 rõ · 9 `CONFLICT_REVIEW`.

## 3b. Lớp phân biệt nhau bằng số nào (Tin #1395 — số cũ, không đo mới)
Nguồn: [EXP-065](../../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) §8.2 / §8.9 / §8.10 · [REF-018](../../../references/ALN-REF-018_20261109_DAC_TA_KY_THUAT_LOI_VA_TEN_LOP.md) §8.1 · [tieu_chuan_ky_thuat.yaml](../../../../../configs/tieu_chuan_ky_thuat.yaml) T2-02 / 05 / 06 / G12 (EXP-069 / 070 / 071). AUC = khả năng tách (0,5 ngẫu nhiên · ≥ 0,75 tốt); [ ] = KTC 95 %. Mọi ngưỡng hiện = **TẠM, chỉ gắn cờ**.

| Cặp | Đặc tính tách tốt nhất | AUC | Cùng bộ? | Kết luận |
|---|---|---|---|---|
| scratch ↔ gouge | sâu · mất vật liệu · rộng | 0,52–0,70 | LV ↔ LV | **không tách → gộp** (QĐ 213) |
| scratch ↔ abrasion | bóng mịn | 0,82 | LV ↔ LV | tách |
| abrasion ↔ deposit | tối · bão hoà | 0,78–0,81 | LV ↔ LV | tách |
| abrasion ↔ nền | sáng nổi · phá vân | 0,72–0,75 | LV | tách vừa |
| **abrasion ↔ crushed** | bề mặt: không đặc tính ≥ 0,70 · z đuôi sáng 0,88 nhưng **ngược giả thuyết** | — | **LV ↔ Hydro (khác bộ)** | **chưa kết luận** — khác camera / cỡ sợi; LineVue gần như không có crushed (v3: 1 box) |
| crushed ↔ scratch | dáng box: dài / tỉ lệ dài-rộng | LV 0,70–0,71 · HY 0,85–0,89 | cùng bộ | tách vừa (LV) / tốt (HY) |
| crushed ↔ bent / spaced / broken | G1 · G4 · G6 · G8 | 0,78–0,88 | HY ↔ HY | tách |
| bent ↔ broken | góc khe tối (bent 3,1° · broken 13,4°) | 0,92 [0,76] | HY ↔ HY | tách **khi có khe tối**; 22 / 31 broken không khe → chưa số |
| bent ↔ spaced | đáy khe tối G4 | 0,84 [0,72] | HY ↔ HY | tách |

**Crushed khác abrasion ở hình, không ở bề mặt:** crushed = **biến dạng** (QĐ 138; viền cáp lõm T2-G14; mặt dập phẳng sáng + viền tối) · abrasion = mất lớp bề mặt, **sợi không biến dạng**. Đo bề mặt (sáng / tối / vân) không tách được là đúng với định nghĩa → phải đo **hình học trên cùng bộ LineVue**.

**Quy tắc mở lớp — ✅ APPROVED QĐ 285 (Andy Tin #1409):** một lớp con được tách khỏi lớp anh em khi (1) có định nghĩa vật lý · (2) ≥ 1 đặc tính AUC ≥ 0,75 **và cận dưới KTC ≥ 0,70** so **từng** lớp lân cận · (3) đo **cùng bộ, cùng loại vùng đo** (RPT-046 §3.4) · (4) n ≥ 30 vết từ ≥ 5 video · (5) người 2 đồng ý (D9). Không đạt → **gán lớp cha** (vd SURFACE_DAMAGE), **không gộp vào lớp anh em** đã có định nghĩa nguồn (vd không nhét abrasion vào crushed Hydro). Mức 0,75 / 0,70 / 30 / 5 do Claude đề xuất, Andy đồng ý; máy giữ ở `quy_tac_mo_lop` (canonical_classes_v0.1.yaml).

## 4. Andy xem — 6 ca mơ hồ (sheet `ca_mo_ho`)
| # | Ca | Hiện để | Claude khuyên |
|---|---|---|---|
| M1 | gouge-nick 87 box | LONG_SCRATCH (QĐ 213 / 214) | ✅ **Andy chốt QĐ 278** |
| M2 | abrasion — lớp LineVue | L3 ABRASION dưới SURFACE_DAMAGE | ✅ **Andy chốt QĐ 278: tách lớp riêng** (ngưỡng TẠM) |
| M3 | welded_doc / welded strand cột lop_andy | WELDED_STRAND chỉ khi thấy kim loại chảy, còn lại DEPOSIT | ✅ **Andy chốt QĐ 279**: welded theo Hydro (chảy, kể cả đứt); overheat dộp chưa chảy = deposit |
| M4 | thư mục "space strand" (Andy1011) | SPACED_STRAND | ✅ **Andy chốt QĐ 281**: hở sợi theo Hydro S1; mức chưa đo (cáp sợi dẹt) |
| M5 | oxy hoá / rỗ · khác (corrosion / bóc lớp) | OTHER › OXIDATION_PITTING · CORROSION | ✅ **Andy chốt QĐ 280**: lớp OTHER gom bụi mốc / đổi màu / bóng / … / corrosion |
| M7 | deposit D-d "chảy TRÀN mặt cáp" (QĐ 258) | DEPOSIT | ✅ **Andy chốt QĐ 283 mục 4**: deposit |
| M6 | 9 box nhãn ghi mâu thuẫn ([M6_9_box.png](M6_9_box.png)) | nhóm Andy v5 | ✅ **Andy xét từng box QĐ 284**: dấu hiệu dưới ngưỡng = không lỗi, chỉ ghi nhận |

## 5. Việc tiếp
V2 (ALN-301) REF-018 V3 dùng `feature_id` gắn node cây này · V3 (ALN-302) kiểm kê + split theo video ghi `taxonomy_version` 0.1.0.

## 6. L3 scratch — ngưỡng theo số khảo sát (Tin #1414–#1416, chưa đưa vào cây)
Nguồn: bảng đặc tính `configs/tieu_chuan_ky_thuat.yaml` (T2-01 · T2-12 · T2-G4 · T2-B1) + kiểm lại [khao_sat_l3_scratch.py](khao_sat_l3_scratch.py) → [json](khao_sat_l3_scratch.json) trên 515 box long scratch Hydro (9 video, mức chuyên gia S1).

| L3 đề xuất | Số khảo sát có | Kết luận |
|---|---|---|
| THIN / WIDE (S1: light < 1/3 sợi · important > 1/3) | Hydro box: light trung vị 1,27 sợi · important 4,61 · **AUC 0,86**, ngưỡng Youden **2,18 sợi** (bắt 87 % important, 25 % light vượt) · mask ước: AUC 0,62 (yếu) · **chỉ 0–9 % vết light đo được < 1/3 sợi** | Số 1/3 sợi của S1 **không đo lại được** bằng box / mask hiện có (box Hydro trùm rộng). Có số tách = bề rộng box 2,18 sợi — **chỉ Hydro**, phụ thuộc cách vẽ box → đây là **mức độ** (light / important), không phải biến thể |
| DISCONTINUOUS (đứt quãng) | T2-B1: **chưa có số** (đo đốm 2 lần không ổn định, EXP-047) | Chưa đủ để đặt ngưỡng → cần khảo sát khe giữa mảnh |
| DENSE_SCRATCH_REGION | T2-12: khe gần nhất 2 vết cùng lớp trung vị **0,48 sợi** · 51 % ≤ 0,5 · 69 % ≤ 1 · T2-G4: LineVue **20 vùng / 78 vết**, Hydro 0 vùng · chấm vùng bớt 0,44 xoá / ảnh (EXP-062) | Có số: **≥ 3 vết, khe ≤ 0,5 sợi** — chỉ LineVue |
| (độ dài, QĐ 214) | ngắn < 1 · vừa 1–3 · dài > 3 sợi: 103 / 148 / 84 box | thuộc tính độ dài (ngưỡng theo QĐ, không phải tối ưu từ số) |

**→ QĐ 291 (Tin #1427):** chưa thêm L3 nào cho scratch; vùng dày đặc giữ là thuộc tính, kiểm ở V4 EXP-A (người vẽ vùng thật). Số kiểm lại (Tin #1426): vùng giả định 20 / 78 gồm E3 4 / 15 → **không E3 16 vùng / 63 vết**; ngưỡng 0,5 sợi = trung vị khe / QĐ 164, chưa kiểm với vùng người vẽ. Nguyên tắc: không có data → gộp vào lớp / nhóm cha.

## 7. Mức độ quy ra số — QĐ 288 (Tin #1418)
[khao_sat_muc_do.py](khao_sat_muc_do.py) → [json](khao_sat_muc_do.json) · [xlsx](khao_sat_muc_do.xlsx) (mọi đặc tính, mọi cặp). 3.820 box Hydro, mức chuyên gia S1, 9 video. Đã thêm 9 dòng vai trò `muc_do` vào REF-018 V3 Machine Spec (MEASURED, chỉ gắn cờ).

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

**Đạt 6 / 9 cặp; chưa đạt deposit · welded 2 cặp.** Chỉ Hydro; nhiều số là cỡ box Hydro (cách vẽ trùm) → chưa áp được cho LineVue; abrasion chưa có số mức.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| **v1.1 APPROVED** | 2026-11-13 | **QĐ 289** (Tin #1422, ý Copilot): BROKEN → STRAND_SEPARATION · bỏ SURFACE_DAMAGE, ABRASION lên L2 · định nghĩa âm / ảnh âm ở REF-018 V3 phần A · sheet [CANONICAL_TAXONOMY_v1.1.xlsx](CANONICAL_TAXONOMY_v1.1.xlsx) |
| v1.0 + sheet | 2026-11-13 | Tin #1420: sheet [CANONICAL_TAXONOMY_v1.0.xlsx](CANONICAL_TAXONOMY_v1.0.xlsx) `cay_lop` / `anh_xa` thêm cột **dac_tinh_ky_thuat** (link sang REF-018 V3 sheet C) + **muc_do_so** (QĐ 288); `do_tin` = độ tin ánh xạ tên nhãn, số đo nằm ở REF-018 V3 |
| v1.0 + §6 / §7 | 2026-11-13 | Tin #1415–#1418: khảo sát L3 scratch + mức độ quy ra số (QĐ 288); cây không đổi |
| **v1.0 APPROVED** | 2026-11-13 | **QĐ 287** (Andy Tin #1413 "ok"): cây lớp + ánh xạ v1.0.0 · 4 ảnh F073 / F126 / F144 / F145 chuyển sang `cat_chuan/không_lỗi/` (thư mục khớp nhóm v5) · việc tiếp ALN-301 V2 |
| v0.1 DRAFT r12 | 2026-11-13 | QĐ 286 (Tin #1412): OTHER = vùng âm khi train |
| v0.1 DRAFT r11 | 2026-11-13 | QĐ 285 (Tin #1409): quy tắc mở lớp APPROVED |
| v0.1 DRAFT r10 | 2026-11-13 | QĐ 284 (Tin #1406): M6 chốt · CSV v5 · M1–M7 hết mơ hồ |
| v0.1 DRAFT r9 | 2026-11-13 | Tin #1404: M7 chốt D-d = deposit |
| v0.1 DRAFT r8 | 2026-11-13 | QĐ 283 (Tin #1403): CSV nhóm Andy v4 — 4 welded → deposit (deposit 60 · welded 0) |
| v0.1 DRAFT r7 | 2026-11-13 | QĐ 282 (Tin #1401): sủi bọt D-f → OTHER · nguồn D-a…D-f · M7 |
| v0.1 DRAFT r6 | 2026-11-13 | QĐ 281 (Tin #1400): M4 chốt |
| v0.1 DRAFT r5 | 2026-11-13 | QĐ 280 (Tin #1398): lớp OTHER gom · M5 chốt |
| v0.1 DRAFT r4 | 2026-11-13 | QĐ 279 (Tin #1397): chuẩn Hydro · abrasion định nghĩa LineVue · M3 chốt |
| v0.1 DRAFT r3 | 2026-11-13 | QĐ 278 (Tin #1396): M1 / M2 chốt |
| v0.1 DRAFT r2 | 2026-11-13 | Tin #1394: bỏ GOUGE_NICK (Claude sai, trái QĐ 213 / 214) → gouge = LONG_SCRATCH · CSV v3 · §3 căn cứ + dữ liệu · sheet `ca_mo_ho` + cột `ma_mo_ho` / `can_cu` · thêm thuộc tính độ dài · tệp r2 (tệp cũ đang mở trong Excel) |
| v0.1 DRAFT | 2026-11-13 | Tạo (ALN-300, Tin #1393) |
