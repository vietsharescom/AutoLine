# EXP-134 — Kiến trúc tích hợp GPT + đặc tính kỹ thuật (bản trình Andy · DRAFT · Tin #1765)
Mã: ALN-EXP-134 / phụ lục kiến trúc | Version: v0.1 DRAFT | Date: 2026-11-15 | Dùng để viết README v1.1 (chưa chạy, chưa tiêu tiền)
Hai bảng: dữ liệu đọc qua [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (sheet 9 + **sheet 11** `ket_qua_cu`) · đặc tính đọc qua [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (`configs/ref018_v3/`).

## 0. Sơ đồ — GPT dùng Specification (Andy + chuyên gia) tích hợp vào VLM: Discovery · Classification · Verification (Andy Tin #1773)
```
 ┌──────────────── SPECIFICATION (Andy + chuyên gia) ─────────────────┐
 │ Sổ đặc tính V3 (configs/ref018_v3/*.yaml — nguồn duy nhất)          │
 │ A định nghĩa / dấu hiệu / không nhầm / định nghĩa âm · A2 tên GPT   │
 │ A3 thang mức · A4 không lỗi & sát ngưỡng · B quy ước box · C/D đặc  │
 │ tính + bằng chứng + quyền · E công thức + chuẩn ảnh (đơn vị sợi)     │
 └───────────────┬─────────────────────────────────────────────────────┘
                 ▼  [S] Spec Pack builder (máy, luật 4 tầng §2, khoá sha) — KHÔNG dán nguyên sheet
        ┌────────┴─────────┐
        │ Spec Pack (JSON) │  thẻ 9 lớp (8 + OTHER) · dấu hiệu tìm · dấu hiệu âm · ngưỡng tầng 1–4 · thang mức · quy ước box
        └────────┬─────────┘
 Ảnh LineVue ────┼──────────────────────────────────────────────────────────────┐
   (registry,    ▼                                                              ▼
    kiểm sha) [1] GPT DISCOVERY (detect)                                [1'] RF-DETR nháp B
              ảnh + Spec Pack → box mới + lớp nghi + feature_id lý do   (đã có, QĐ 311)
                 └──────────────────────┬───────────────────────────────────────┘
                                        ▼
                         Danh sách ứng viên (gộp, giữ nguồn: RF / GPT)
                                        ▼
                         [2] FEATURE ENGINE (Python, đo theo công thức sổ E, trên vùng vết, đơn vị sợi)
                                        ▼
                         Feature Card từng box: feature_id · giá trị · ngưỡng · tầng · trạng thái
                                        ▼
                         [3] GPT CLASSIFICATION
                         ảnh + box + Feature Card + Spec Pack → lớp | UNCERTAIN · mức · feature_id dựa vào
                                        ▼
                         [4] VERIFICATION — 2 lớp kiểm
                         4a máy (code, không GPT): số đo vs ngưỡng tầng 1–2 · định nghĩa âm · quy ước box → khớp / mâu thuẫn
                         4b GPT tự kiểm: "lớp đã gọi có trái dấu hiệu âm / ngưỡng nào không?" → giữ / hạ UNCERTAIN
                                        ▼
                         Đầu ra: lớp + mức + cờ (OK · REVIEW · mâu thuẫn spec)
                                        ▼
                         [5] Andy / chuyên gia xác nhận ──► Verified Spec Data ──► cập nhật Sổ V3 (tầng lên / ngưỡng mới)
                                        ▼
                         [6] Gold (độc lập, không train, không vào prompt) — chấm cuối (QĐ 322)
```
**Vai trò GPT:** Discovery [1] + Classification [3] + hỗ trợ Verification [4b]. **Quyết định cuối không do GPT một mình:** 4a máy kiểm theo số đo + Andy [5] (QĐ 337: chưa đặc tính nào đạt THRESHOLD_VALIDATED).
**Đo thế nào trong EXP-134 (dùng dữ liệu cũ trước — AIMS E0):** Classification: 219 box nhãn Andy v5, A0 = RPT-030 (không chạy lại) vs A1 = có Spec Pack + Feature Card · Discovery: đường cơ sở = RPT-026 (1.509 box GPT không spec) vs GPT + Spec Pack · Verification: % box mâu thuẫn spec mà Andy xác nhận sai.

### Đưa bảng đặc tính cho GPT thế nào (Andy Tin #1773)
**Không dán nguyên sheet, không chép tay từng ô.** Máy đọc YAML V3 → **Spec Pack** (JSON gọn, cùng một bản cho mọi request, khoá sha trong `runs/ALN-EXP-134/khoa.json`):
| Lấy | Bỏ (lý do) |
|---|---|
| mỗi lớp: định nghĩa · dấu hiệu dương · không nhầm với · định nghĩa âm · thang mức · mô tả Andy | cột nội bộ: cong_thuc_version · f_id · p10 / p50 / p90 · V2 tang · transfer_status (GPT không cần, tốn token, dễ rối) |
| mỗi đặc tính tầng 1–4: feature_id · tên · đơn vị · chiều (> / <) · ngưỡng · AUC · nguồn (LV / Hydro) · trạng thái | dòng **Loại** (ngược chiều / một nguồn) — đưa vào sẽ làm GPT sai |
| quy ước box (Discovery) · bảng tên → lớp (để GPT dùng đúng tên node) | hồ sơ dữ liệu, lịch sử, cột tiếng Anh trùng |
Giá trị **từng box** không nằm trong Spec Pack — Feature Engine đo rồi ghép thành Feature Card riêng cho box đó. Sổ cập nhật → Spec Pack tự sinh lại (sha mới = lượt chạy mới).

## Kết quả cũ đã tra (AIMS E0)
| Câu | Đã có | Còn thiếu |
|---|---|---|
| A0 — GPT gọi tên **không** đặc tính | RPT-030: 438 box LineVue / **64 ảnh** + 264 box Hydro, tên GPT `gpt-6.1-sol` + Andy đánh dấu đủ (sheet 11) | — **không chạy lại** |
| Đặc tính có tách lớp không | EXP-118: 345 box, cổng lớp 0,68 (DINOv2 + logistic) | không có GPT |
| **A1 — GPT + đặc tính theo `feature_id` gọi tên đúng hơn A0?** | **không có** | **phần duy nhất cần gọi GPT** |

### Báo cáo thử nghiệm đặc tính (nguồn — Sổ đặc tính sheet C `nguon_phep_do` + sheet F, Andy Tin #1768)
| Báo cáo | Lớp | Nội dung |
|---|---|---|
| [EXP-118](../ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md) | scratch · deposit · abrasion | cổng lớp DINOv2 + đặc tính — 0,677, đặc tính cả ô +0,02 |
| [EXP-114](../ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/README.md) · [115](../ALN-EXP-115_20261114_VUNG_LI_TI_THANG_NGUOI/README.md) · [116](../ALN-EXP-116_20261114_NHO_LEN_HAY_LOM_XUONG/README.md) · [117](../ALN-EXP-117_20261114_DO_SAU_HOM/README.md) | vùng li ti · nhô / lõm · độ sâu hõm | đều KHÔNG ĐẠT, không lên bậc |
| [KHAO_SAT_SCRATCH_HYDRO](../../docs/records/Andy_Note/KHAO_SAT_SCRATCH_HYDRO/ket_luan_thong_ke.md) (ALN-278) | LONG_SCRATCH | 13 đặc tính MEASURED — Hydro mask AUC 0,60–0,97; LineVue box: nham / canh 0,88 · b 0,70 · L_p10 0,71 · **ti_sang 0,60 / L_tb 0,41 ngược chiều** · goc_truc LV chưa đo tin cậy |
| [EXP-096](../ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/README.md) | LONG_SCRATCH | luật scratch, dài / rộng mask |
| [EXP-095](../ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) · [EXP-065](../ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) · `runs/ALN-278/deposit_hydro_day_du.json` | DEPOSIT · WELDED | đã đo — sheet C dòng DEPOSIT / ABRASION / WELDED **có ngưỡng chữ chép từ V2** (vd ABRASION coh ≤ 0,98 · bong_min ≥ 0,05 · DEPOSIT dien_tich_toi ≥ 0,014 sợi² · z HY / LV, chéo HY → LV AUC 0,48–0,77) nhưng **trống cột AUC / n** và trạng thái TAM / REVIEW (sửa Tin #1769: bản trước ghi "trống ngưỡng" là sai) |
| [RPT-046 V1 khảo sát mức](../../docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/khao_sat_muc_do.py) | mức light / important | Hydro AUC 0,79–0,86 |
**Hệ quả cho A1:** lớp có bằng chứng LineVue (LONG_SCRATCH) thì A0 đã 92 %; lớp cần cải thiện (DEPOSIT · ABRASION) thì sổ **chưa có số đo LineVue / ngưỡng** → Feature Card cho 2 lớp này chỉ là số trần không mốc. **Việc trước A1 (0 USD):** đo đặc tính DEPOSIT / ABRASION trên 345 box Andy v5 (registry `exp118_cong_lop`) theo họ công thức sổ, đo trên vết → ghi sổ sheet C (AUC · n · ngưỡng LV).

### Đọc lại EXP-118 (báo cáo đặc tính gần nhất, 14/11 — Andy Tin #1767) → sửa thiết kế
1. **Nhãn Andy đã đổi sau RPT-030:** EXP-118 dùng nhóm Andy **v5** (14/11, sau QĐ 220 / 283 / 284) trên **chính box RPT-030** (cùng ID `A*-nnn`, 219 box trùng). v3 → v5: **welded strand 11 → deposit** (QĐ 220: overheat chưa chảy = deposit) · long scratch 6 → abrasion · gouge-nick 35 → long scratch. → **Đáp án EXP-134 = nhãn v5 trong registry (`exp118_cong_lop`), không dùng v3.**
2. **A0 tính lại trên 219 box, nhãn v5** (tên GPT gộp QĐ 214): **LONG_SCRATCH 169 → 155 (92 %)** · **DEPOSIT 26 → 4 (15 %)**, GPT gọi abrasion 13 · **ABRASION 24 → 11 (46 %)**. (Số 89 % / WELDED 0 ở §4 dưới là trên nhãn v3 — thay bằng số này.)
3. **Máy không GPT đã đạt (EXP-118 §13, 345 box, logistic DINOv2, bỏ-1-video):** recall scratch 0,83 · deposit **0,69** · abrasion **0,52**, macro-F1 0,677 (bão hoà, QĐ 306). → A1 phải hơn **cả** A0 **và** mức này ở DEPOSIT / ABRASION mới có ích.
4. **Đặc tính đo trên cả ô chỉ thêm +0,02** (C3 0,57 vs C2 0,55; hơn hình học box +0,05). EXP-118 §8.5(c): đo đặc tính **trên vết**, đặc tính riêng abrasion (sáng nổi · phá vân · bóng mịn — REF-018 T2-S1). → Feature Card A1 phải đo **trên vùng vết** (mask), không cả box.
5. **Class card thêm mô tả Andy** (EXP-118 §10–§12): abrasion = *"sáng mòn bề mặt — mòn dọc hai mép cáp"* · deposit = *"overheat mảng lớn hướng xoắn dây — chiếm đa số LineVue"* · *"deposit giữa hai sợi"* · ca trộn *"chấm trắng trên nền deposit → tính hết là deposit"*.
6. **Tập chấm:** 219 box có cả A0 (RPT-030) + nhãn v5; 126 box vòng 1–3 (nháp RF) chỉ có nhãn v5, không có A0 → A1 chạy được, so với EXP-118, không so A0.

## 1. Luồng (9 ô)
```
[1] Box RPT-030 (LineVue 438 box · 64 ảnh)  ── lớp Andy v3 (đáp án) ───────────────────────────┐
     ảnh gốc qua registry ALN-DS-003 (kiểm sha)                                                 │
        │                                                                                        │
[2] Nền + sợi tại chỗ: 6 cửa sổ nền cáp lành cùng khung (z6_nen_box) · nền cùng video            │
     (z_mad_video) · bề rộng sợi tại chỗ (hinh_hoc_soi) · mask vết (nếu có)                        │
        │                                                                                        │
[3] Feature Engine — đo theo Sổ đặc tính `machine_spec.yaml`, đúng họ công thức sheet E            │
        │                                                                                        │
[4] Feature Card từng box: feature_id · giá trị · đơn vị · trạng thái 7 bậc · quyen_dung          │
     · khoảng điển hình của lớp (từ sổ)                                                          │
        │                                                                                        │
[5] Class Card 8 lớp + OTHER (`defect_spec.yaml`): dinh_nghia · dau_hieu_duong ·                  │
     khong_nham_voi · **dinh_nghia_am**                                                          │
        │                                                                                        │
[6] Cổng VLM `vlm_gateway.py` (T28a lõi + T28c adapter): prompt `goi_ten` · JSON schema ·        │
     trần USD · log thô · khoá sha (model / prompt / thứ tự box / card)                           │
        │                                                                                        │
[7] GPT `gpt-6.1-sol` (cùng model A0) → mỗi box: lớp | UNCERTAIN + feature_id đã dựa vào         │
        │                                                                                        │
[8] Chấm: A1 ↔ lớp Andy; A0 lấy từ RPT-030 ── so A0 / A1 trên CÙNG 438 box ◄────────────────────┘
     theo lớp · ma trận nhầm · KTC bootstrap theo video · % UNCERTAIN
        │
[9] Ghi: README §8 · Sổ đặc tính sheet F (`ket_qua_exp`) · DATASET_TABLE sheet 11 (dòng A1)
```

## 2. Bộ đặc tính cho GPT — TOÀN BỘ lớp, tốt nhất + mới nhất từ Sổ đặc tính V3 (QĐ 340, Andy Tin #1770)
Andy: *"không chỉ DEPOSIT / ABRASION — phải lấy toàn bộ đặc tính kỹ thuật tốt nhất mới nhất tất cả các lớp, có thể hỗ trợ GPT chẩn đoán hay detect"*. Nguồn duy nhất: [Sổ đặc tính V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) sheet C (bằng chứng) + D (được dùng việc gì) + A (định nghĩa / âm). Luật chọn (máy áp được, đọc YAML):
| Tầng | Điều kiện | Cách đưa GPT |
|---|---|---|
| **1 — bằng chứng LineVue** | LV AUC ≥ 0,70, cùng chiều Hydro | số + ngưỡng + "đã đo LineVue AUC x" |
| **2 — tách cặp lớp trên Hydro** | Hydro AUC ≥ 0,75, LV chưa kiểm | số + ngưỡng + "Hydro, chưa kiểm LineVue" |
| **3 — mức nặng nhẹ** | dòng `muc_*` MEASURED Hydro AUC ≥ 0,79 | chỉ dùng xếp mức, không gọi lớp |
| **4 — ngưỡng tạm** | CANDIDATE có ngưỡng chữ (TAM), chưa AUC | số + "ngưỡng tạm, chưa kiểm" |
| **Loại** | LV ngược chiều / AUC < 0,65 · "chỉ một nguồn — chưa kiểm chéo" · chéo HY → LV < 0,6 | không đưa (ghi lý do trong log) |

| Lớp | Tầng 1 (LineVue) | Tầng 2 (Hydro, tách cặp) | Tầng 3 (mức) | Tầng 4 (tạm) | Loại |
|---|---|---|---|---|---|
| LONG_SCRATCH | nham 0,88 · canh 0,88 · L_p10 0,71 · b 0,70 | goc_truc 0,97 (vs bent / spaced, ≥ 10°) · dai_rong_mask ≥ 6 (vs broken) | rong_box 0,86 | lech_huong (LV 0,68) | ti_sang (LV 0,60) · L_p90 (0,61) · L_tb (0,41 ngược) · coh (0,40) |
| DEPOSIT | — | dL tối hơn nền 0,77 · z_coh (chéo 0,72–0,77) · z_L_p10 (0,66–0,72) | canh 0,81 | dien_tich_toi ≥ 0,014 sợi² · coh ≈ 1 · bong_min thấp | z_canh · z_nham (ngược chiều HY / LV) · z_C (chéo 0,55) |
| ABRASION | — | — | — | coh ≤ 0,98 (≥ 0,99 = loá) · sang_noi > nền · bong_min ≥ 0,05 · rong ≥ 1 sợi | z_* một nguồn |
| WELDED_STRAND | — | coh phá vân 0,90 (vs deposit) | rong_box 0,79 · rong_dai 0,79 | coh + canh ≥ 1,35 | z_* một nguồn |
| CRUSHED | — | coh F038 0,76 | dien_tich_mask 0,82 | dai_rong < 3,5 · vien lõm (X, Y chưa có) | z_* một nguồn |
| BENT_STRAND | — | goc ≈ 3° (vs broken 13°) 0,92 | rong_dai 0,97 | — | z_* |
| BROKEN_STRAND | — | goc ≈ 13° | L_p10 0,88 · dai_box 0,98 | — | z_* |
| SPACED_STRAND | — | không đáy tối 0,84 | rong_box 0,86 | khe song song đều | z_* |
| OTHER (âm) | — | — | — | từ `dinh_nghia_am`: loá coh ≥ 0,99 · khe sợi tối đều đúng chu kỳ · chấm ≤ 0,15 sợi rời rạc = bụi / mốc | — |
**Hai vai trò:** (a) **chẩn đoán** (gọi tên box có sẵn): Feature Card từng box = tầng 1–4 của **mọi lớp** (GPT so box với dấu hiệu từng lớp, không chỉ lớp nghi) · (b) **detect** (Discovery, EXP-133): class card ghi dấu hiệu tìm + ngưỡng hình học (tầng 1–2) + dấu hiệu âm OTHER để GPT không khoanh loá / khe / bụi.
**Giới hạn ghi thật:** chỉ LONG_SCRATCH có bằng chứng LineVue; 0 đặc tính đạt THRESHOLD_VALIDATED → mọi số là gợi ý (QĐ 337). Đo LineVue cho các lớp còn lại (việc (b) Tin #1769) sẽ nâng tầng 2 / 4 lên tầng 1.

### (bảng cũ v0.1 — chỉ đếm số dòng theo trạng thái, giữ để truy vết)
| Lớp | MEASURED (`chi_gan_co`) | CANDIDATE (`chi_tham_khao`) | Họ công thức chính |
|---|---|---|---|
| LONG_SCRATCH | 13 — goc_truc · dai_rong_mask · nham · canh · b · ti_sang · L_p90 · L_p10 · lech_huong · coh · L_tb · luat_scratch · mức rong_box | — | z6_nen_box · hinh_hoc_soi |
| DEPOSIT | 1 (mức canh) | 11 — dL · dien_tich_toi · coh · bong_min · rong · z_C · z_C_p90 · z_coh · z_canh · z_nham · z_L_p10 | z_mad_video · lab_tuyet_doi |
| WELDED_STRAND | 2 | 10 | — |
| ABRASION | — | 8 | — |
| CRUSHED | 1 | 7 — dai_rong · coh · canh · vien · z_ti_sang · z_nham · z_canh | ti_so_nen · z_mad_video |
| BENT / BROKEN / SPACED | 1–2 mỗi lớp | 4 mỗi lớp | — |
**Quyền (QĐ 337):** hiện **0 đặc tính đạt THRESHOLD_VALIDATED** → mọi số chỉ là **gợi ý / tham khảo** cho GPT, không có số nào được tự quyết lớp. Prompt ghi rõ trạng thái cạnh từng số.

## 3. Đổi so với EXP-134 v1.0
| | v1.0 (đã duyệt QĐ 335) | Bản này |
|---|---|---|
| Box | nháp B, pilot 23 + Q4 30 ảnh (chỉ LONG_SCRATCH ≥ 15) | **box RPT-030 438 / 64 ảnh** — đã có Andy chấm |
| A0 | gọi GPT | **lấy RPT-030, 0 USD** |
| A1 đặc tính | 6 số Claude tự viết, 0 `feature_id` | **đặc tính Sổ theo `feature_id` + trạng thái** |
| Class card | sheet A | sheet A **+ `dinh_nghia_am` + khong_nham_voi** |
| Chi phí | ≈ 2 USD (A0 + A1) | **≈ 1–2 USD chỉ A1** (64 request, lượt thử 0,018 USD / request; ước lại sau 2 ảnh) |

## 4. Phải kiểm trước khi chạy (0 USD)
1. **Mask:** họ `hinh_hoc_soi` (dai_rong_mask, goc_truc PCA) cần mask vết; box RPT-030 chỉ có box → dùng mask có sẵn nếu có, nếu không đánh dấu "không đo được" (không tự chế số).
2. **Script đo:** `scripts/do_lop_day_du.py` viết cho Hydro + mask chuyên gia → kiểm chạy được trên ảnh LineVue (nền 6 cửa sổ, bề rộng sợi tại chỗ).
3. **Ghép lớp Andy v3 → cây lớp:** long scratch + **gouge-nick → LONG_SCRATCH** ([QĐ 213](../../docs/records/source/20261109_andy_aln_qd213_gop_gouge_vao_scratch.md) gộp gouge vào scratch · [QĐ 214](../../docs/records/source/20261109_andy_aln_qd214_ten_xuat_scratch.md) tên xuất `scratch`, gồm mọi tên GPT gouge / scrape) · deposit → DEPOSIT · welded → WELDED_STRAND · abrasion → ABRASION · khác / không lỗi → OTHER. *(v0.1 hỏi lại Andy về gouge-nick — sai, đã có QĐ 213 / 214; Andy Tin #1766.)*
   **A0 tính lại theo QĐ 214 (tên GPT scratch / gouge / scrape = LONG_SCRATCH), LineVue 438 box:** LONG_SCRATCH 343 → GPT đúng họ 305 (**89 %**) · ABRASION 29 → 16 (55 %) · DEPOSIT 26 → nhóm bẩn / vật lạ 6 (23 %) · WELDED 30 → **0** (GPT gọi abrasion 19). → A1 cần chứng minh trên **DEPOSIT · WELDED · ABRASION**, LONG_SCRATCH A0 đã cao.
4. **Gold:** ảnh RPT-030 thuộc các video DEV; GPT zero-shot không học, không ví dụ → không rò; ảnh trùng E3 (DEV_REGRESSION) đánh dấu cột riêng.

## 5. Tiêu chí (giữ v1.0, chấm A1 so A0 trên cùng box)
A1 tốt hơn A0 có ý nghĩa (KTC theo video không chồng) ở lớp n ≥ 15 → ĐẠT nhờ số đo → T04 FID-024 + EXP-110 · không hơn → đặc tính chưa giúp GPT, dồn vào Feature Engine / luật (QĐ 334 mục 4).
