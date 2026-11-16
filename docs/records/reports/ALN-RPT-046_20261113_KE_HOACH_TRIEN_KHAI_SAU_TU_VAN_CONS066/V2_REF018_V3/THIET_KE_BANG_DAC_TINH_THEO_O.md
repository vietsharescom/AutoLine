# Thiết kế: bảng đặc tính nào → ô nào trên lưu đồ → máy / GPT / RF-DETR dùng thế nào (Andy Tin #1787 – #1791)
Mã: ALN-RPT-046 / V2 phụ lục | Version: v0.1 DRAFT | Date: 2026-11-15 | Phiên 52
Lưu đồ: [KIEN_TRUC_DICH_QD319.png](../../../Andy_Note/KIEN_TRUC_DICH_QD319.png) (nguồn `.mmd`) · Sổ: [ALN-REF-018_V3_SO_DAC_TINH.xlsx](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (nguồn `configs/ref018_v3/`) · dữ liệu: [DATASET_TABLE](../../../../../data/DATASET_TABLE.xlsx).
Nguyên tắc: **một nguồn YAML → hai dạng**: sheet cho Andy đọc + hàm cho code đọc (`autoline.spec_pack`: `build()` · `view(ten)`). Không ô nào đọc Excel.

## 0. Ô nào cần đặc tính kỹ thuật · dùng sheet nào · dùng để làm gì (Andy Tin #1793)
Cách dùng: **CODE** = máy đọc YAML tính toán / chạy luật · **TÍCH HỢP** = đưa vào prompt GPT · **SO SÁNH** = đối chiếu / gắn cờ / chấm / người xem.
| Ô | Việc | Cần đặc tính? | Sheet (nguồn máy) | Dùng để |
|---|---|---|---|---|
| 02b | chuẩn hoá ảnh, cắt dải cáp | có — đơn vị sợi | V1_cap_vat_lieu · E_chuan_anh | CODE |
| 05 | CALIBRATION khách mới | có | V1 + 0_MA_TRAN_CHUAN | SO SÁNH (hiệu chỉnh ngưỡng / profile) |
| 08 | Define Class | có | 0_THE_LOP · A2_quy_doi_ten_gpt | TÍCH HỢP |
| **09** | hồ sơ cáp / miền | **có — đặc tính cáp** | **V1_cap_vat_lieu** | CODE + SO SÁNH (MATCH / NEAR / OOD) |
| 10 | RF-DETR proposal | không (học pixel); chỉ nhận mức tin từ 09 | — | — |
| **11** | pixel candidate | **có** | 0_MA_TRAN_CHUAN · V6_other_am_co | CODE |
| **12** | GPT Discovery | **có — mô tả, không số từng box** | 0_THE_LOP · V5_quy_dinh_box · V4_vung_li_ti · V6 · V1 (bề rộng sợi) | TÍCH HỢP |
| 13 | Candidate Store | không | — | — |
| **14** | đo đặc tính mọi candidate | **có — 17 chỉ tiêu** | 0_MA_TRAN_CHUAN · E_feature_dictionary / E_ho_cong_thuc | CODE |
| **15** | Feature Card | **có** | 0_TONG_HOP_MODEL (ngưỡng · tầng · quyền) | CODE (ghép) + TÍCH HỢP |
| 15a | RAG ví dụ | có | 0_THE_LOP · 0_TONG_HOP_MODEL | TÍCH HỢP |
| **16 / 49** | GPT Classification | **có — số từng box** | 0_THE_LOP · Feature Card · V3_cap_lop_kho | TÍCH HỢP |
| **17** | Decision Policy + Verification | **có** | D_decision_spec · 0_TONG_HOP_MODEL · V3 · V6 | CODE (luật) + SO SÁNH |
| 19–24 | chia luồng L1 / L2 / L3 | có — quyền theo lớp | D_decision_spec | CODE |
| 25 / 42 / 50 | người xác nhận | có (xem) | V2 · V3 · V6 + Feature Card hiển thị | SO SÁNH (người đọc) |
| 28 | đóng băng phiên bản | có | sha Spec Pack + YAML sổ | CODE (khoá) |
| 28a | vẽ Gold | có | V5_quy_dinh_box · 0_THE_LOP | SO SÁNH (vẽ theo chuẩn) |
| 30 | đánh giá trên Gold | có | V5 (đơn vị đếm · vùng `day_dac`) · 0_THE_LOP | SO SÁNH (chấm) |
| 40 / **41** | Stage 1 candidate + đo + gọi lớp | **có** | như 11 · 14 · 15 · 17 · 0_MA_TRAN_CHUAN (bộ gọi lớp) | CODE + TÍCH HỢP |
| **46** | kiểm nhãn trước train | **có** | 0_TONG_HOP_MODEL · V5 · V6 | CODE (gắn cờ, không xoá) |
| **47 / 52** | train RF-DETR · train lại bộ gọi lớp | RF: **không ngưỡng**, cần dữ liệu đúng chuẩn · bộ gọi lớp: **có** | RF: DATASET_TABLE · V5 · V6 (vùng âm) · bộ gọi lớp: 0_MA_TRAN_CHUAN | CODE |
| 54 | bàn giao khách | có | Sổ V3 + Spec Pack (phiên bản) | bàn giao chuẩn |
Không cần đặc tính: 01 · 02 · 02a · 03 · 04 · 06 · 07 · 10 · 13 · 26 · 27 / 43 · 29 · 31 · 32 · 35a · 36 · 37 · 39 · 45 · 48.

## 1. Bảng hiện có trong Sổ V3 (sinh 15/11)
| Sheet (Andy đọc) | Nguồn máy | Nội dung |
|---|---|---|
| V1_cap_vat_lieu | `bang_view.yaml` | hồ sơ cáp: bề rộng sợi · rộng cáp · số sợi · L* / C* / nhám / coh nền — theo nguồn, video, loại cáp |
| V2_dac_tinh_lop | `bang_view.yaml` | 8 lớp: định nghĩa + chỉ tiêu tách khỏi nền |
| V3_cap_lop_kho | `bang_view.yaml` | 24 cặp lớp ↔ lớp (EXP-095) + welded ↔ deposit · bent ↔ broken · crushed ↔ abrasion · cổng EXP-118 |
| V4_vung_li_ti | `bang_view.yaml` | vùng li ti / chồng lấn: quy ước + EXP-072 / 114–117 (đều KHÔNG ĐẠT) |
| V5_quy_dinh_box | `bang_view.yaml` | quy ước đếm / vẽ box (REF-016 + T2-G / 12 / 13), V4 chờ |
| V6_other_am_co | `bang_view.yaml` | OTHER · định nghĩa âm từng lớp · không lỗi / sát ngưỡng · cờ EXP-081 / 079 |
| 0_MA_TRAN_CHUAN | `ma_tran_chuan.yaml` | **cùng 17 chỉ tiêu × mọi lớp** (AUC vết ↔ nền, z) |
| 0_TONG_HOP_MODEL | `spec_pack.json` | Spec Pack: 57 đặc tính tầng 1–4 + 13 dòng loại |
| 0_THE_LOP | `spec_pack.json` | thẻ lớp: định nghĩa · dấu hiệu · âm · thang mức |
| A–F | YAML V3 | chi tiết (bằng chứng, quyền, công thức, kết quả EXP) |

## 2. Bảng → ô lưu đồ → ai dùng
| Ô lưu đồ | Việc | Bảng cần (máy đọc) | Ghi chú |
|---|---|---|---|
| **00** Tri thức nền | giữ chuẩn | toàn bộ Sổ V3 + DATASET_TABLE | nơi cất, không xử lý |
| **08** Define Class | Class Card + prompt | 0_THE_LOP (A · A3 thang mức · âm) + A2 quy đổi tên GPT | đi vào 12 · 16 |
| **09** Hồ sơ cáp / miền | đo nền ảnh mới, so hồ sơ đã biết → MATCH / NEAR / OOD / COLD_START | **V1_cap_vat_lieu** (chỉ tiêu §3) | FID-025 (T18) chưa viết; số đã có ở EXP-095 + EXP-044 |
| **11** Pixel candidate | tìm vùng lệch nền | 0_MA_TRAN_CHUAN (chỉ tiêu tách nền, z) + V6 âm (khe · mép · loá) | |
| **12** GPT Discovery | GPT tự tìm box | 0_THE_LOP + hồ sơ sợi (09) + V5 quy ước box + V4 vùng li ti + V6 âm | **không có số đo từng box** (chưa có box) |
| **14** Đo đặc tính | đo mọi candidate | E công thức + **17 chỉ tiêu 0_MA_TRAN_CHUAN** (z so nền cùng video từ 09) | cùng một bộ cho mọi box |
| **15** Feature Card | thẻ từng box | số đo 14 + ngưỡng / tầng / quyền từ 0_TONG_HOP_MODEL | |
| **16** GPT Classification | GPT gọi tên box có sẵn | 0_THE_LOP + **Feature Card từng box** + V3 cặp lớp khó | EXP-134: A0 không thẻ · A1 có thẻ |
| **17** Decision Policy (+ Verification) | gộp ý kiến · kiểm | D quyền + 0_TONG_HOP_MODEL + V3 + V6 cờ | chỉ đặc tính ≥ THRESHOLD_VALIDATED được quyết; hiện 0 → chỉ gắn cờ |
| **41** Stage 1 đo + gọi lớp | như 14–17 + bộ gọi lớp DINOv2 | như 14–17 | |
| **46** Kiểm nhãn trước train | đặc tính gắn cờ nhãn lệch | 0_TONG_HOP_MODEL (ngưỡng) + V5 (box đúng quy ước?) + V6 (box trên vùng âm?) | không tự xoá nhãn |
| **47** Train RF-DETR 1 lớp | học tìm box | **DATASET_TABLE** (nhãn đã xác nhận · vai trò video · `loai_khoi_train`) + **V5** (box vẽ cùng quy ước) + **V6** (ảnh / vùng âm làm hard negative) + V4 (box vùng `day_dac` xử lý riêng) | RF học từ pixel — **không cần ngưỡng đặc tính** |
| **47** Train lại bộ gọi lớp | logistic trên DINOv2 + đặc tính | 17 chỉ tiêu 0_MA_TRAN_CHUAN (số từng box) + nhãn DATASET_TABLE | EXP-118 C3 |

### 2b. Ô 41 / 47 — "bộ gọi lớp EXP-118" và đặc tính kỹ thuật (Andy Tin #1792, kiểm code)
- Nhãn ô 41 ghi "logistic trên DINOv2 + đặc tính (EXP-118, macro-F1 0,68)" — **không khớp số thật**: 0,68 là **chỉ embedding DINOv2** (vòng 2 / 3, `hoc_lai_vong*.py` không dùng đặc tính). Bản có đặc tính (C3) chỉ ở vòng gốc: 0,57 vs 0,55 không đặc tính (+0,02).
- "Đặc tính" của EXP-118 ([cong_lop.py](../../../../../experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/cong_lop.py) `dac_tinh()`) = rộng / dài / diện tích box theo sợi + số / tương phản đốm tối / sáng (chỉ có cho ảnh EXP-072) — **không phải 17 chỉ tiêu Sổ V3**, không `feature_id`.
- → Bộ gọi lớp hiện **chưa dùng đặc tính kỹ thuật của sổ**. Muốn đúng thiết kế: học lại logistic trên DINOv2 + 17 chỉ tiêu `0_MA_TRAN_CHUAN` (số từng box đã có ở EXP-095 cho 222 / 223 box gốc) — cần README EXP, 0 USD CPU. Sửa chữ ô 41 cùng lượt khi Andy duyệt.

## 3. Ô 09 — hồ sơ cáp: đặc tính gì
Có. Chỉ tiêu **của cáp / nền** (không phải của lỗi), đo trên vùng cáp lành; EXP-095 đã đo 27 video (Hydro 9 · LineVue 18), EXP-044 bề rộng sợi LineVue:
| Chỉ tiêu | Đơn vị | Dùng để | Ví dụ |
|---|---|---|---|
| bề rộng 1 sợi | px | **đơn vị đo mọi lỗi** (rộng / dài theo sợi), ô phóng cho GPT | Hydro ~35 · LineVue A 69 / B 56 / C 44 · `_09` 71,2 |
| rộng cáp · số sợi ngang | px · sợi | nhận loại cáp | Hydro 299 px · 8,5 sợi |
| L* nền (trung vị) | CIELAB | chuẩn độ sáng — z vết so nền | Hydro 60–70 · LineVue 48–56 |
| C* nền | CIELAB | chuẩn màu (deposit / corrosion) | Hydro 2–4 · LineVue 7–11 |
| nhám nền | \|Laplace\| | chuẩn kết cấu | Hydro 4,4–6,2 · LineVue ~2 |
| coh toàn cáp (structure tensor) | 0–1 | vân sợi đều hay rối | Hydro C2 0,6 (rối) · C1 / C3 0,82–0,85 · LineVue 0,92 |
| hướng sợi | độ | góc vết so sợi (scratch / bent / broken) | ⚠️ LineVue chưa đo tin cậy (T30) |
Kết quả ô 09: MATCH / NEAR / OOD / COLD_START → chỉ chỉnh mức tin, ngưỡng, cờ; **không tắt nguồn candidate**.

## 4. GPT ba vai trò — có dùng đặc tính không (Tin #1791)
| Vai trò (ô) | Đầu vào GPT | Có số đo đặc tính? | Ra |
|---|---|---|---|
| **Discovery** (12) | ảnh + thẻ lớp + hồ sơ sợi + quy ước box + dấu hiệu âm | **Không** số từng box (chưa có box); có **mô tả lớp bằng đặc tính** + ô phóng theo bề rộng sợi | box mới + lớp nghi |
| **Classification** (16) | ảnh + box + thẻ lớp + **Feature Card box đó** + cặp lớp khó | **Có** (biến thể A1 / B) | lớp \| UNCERTAIN + feature_id dựa vào |
| **Verification** (17 · 4b) | lớp GPT vừa gọi + số đo + ngưỡng + định nghĩa âm | **Có** — đối chiếu | giữ / hạ UNCERTAIN / cờ mâu thuẫn |
Verification phần máy (4a) đọc thẳng số + ngưỡng, không cần GPT.

## 4b. Feature Card (DT14) gắn lớp — GPT hưởng lợi từ việc đặc tính đã mang tên lớp (Andy Tin #1806)
Mỗi đặc tính trong Spec Pack (DT07) đã thuộc một lớp (`node`) + ngưỡng + chiều. Feature Card từng box nên ghi **khớp chữ ký lớp nào**, không chỉ số trần:
```
B3: nham z +3,1 (≥ 2,6 ✓ LONG_SCRATCH t1) · canh z +2,4 (✓ LONG_SCRATCH t1) · z_coh −0,2 (✗ DEPOSIT t1 cần < nền) · L_p90 …
    → khớp chữ ký: LONG_SCRATCH 3/4 tầng 1 · DEPOSIT 0/4 · ABRASION 1/3 · cặp khó scratch ↔ abrasion: L_tb abrasion sáng hơn (0,84)
```
Lợi: GPT nhận sẵn "số đo nghiêng về lớp nào" bằng đúng tên lớp chuẩn (cây lớp + DT04 ánh xạ tên) thay vì tự diễn giải số z. Rủi ro: GPT bị neo vào gợi ý chưa kiểm (0 đặc tính THRESHOLD_VALIDATED) → đúng là câu A / B của EXP-134 đo (A ảnh sạch · B có thẻ); chấm riêng ca thẻ gợi sai.

## 5. Còn thiếu để code đọc được hết
| Thiếu | Ô | Việc |
|---|---|---|
| Module hồ sơ cáp (MATCH / OOD) | 09 | FID-025 (T18) |
| Sinh Feature Card từ số EXP-095 (222 box) | 15 | script nhỏ, 0 USD |
| Hướng sợi LineVue | 09 · 14 | T30 |
| Quy ước box chính thức (V4) | 46 · 47 | T01 / T02 |
