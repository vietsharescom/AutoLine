# Hoàn tất Sổ đặc tính V3 — còn thiếu gì · kế hoạch đã có · việc cần làm (báo cáo · Andy Tin #1775)
Mã: ALN-RPT-046 / V2 phụ lục | Version: v0.1 DRAFT | Date: 2026-11-15 | Phiên 52
Sổ: [ALN-REF-018_V3_SO_DAC_TINH.xlsx](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (nguồn `configs/ref018_v3/`) · dữ liệu: [DATASET_TABLE](../../../../../data/DATASET_TABLE.xlsx) sheet 9 + 11.
Mục đích hoàn tất: Spec Pack đưa GPT (EXP-134 / 133, QĐ 340) và cổng máy (Decision Spec) dùng số **đã đo trên LineVue**, có n · AUC · ngưỡng · cách tính.

## 1. Hiện trạng sổ (đếm máy 15/11)
| | Số |
|---|---|
| Dòng đặc tính | 70 — MEASURED 21 (13 scratch + 9 mức Hydro) · CANDIDATE 49 |
| Có số LineVue (n + AUC) | **chỉ LONG_SCRATCH** (box GPT, n 209) |
| Có AUC Hydro | scratch 10 dòng · mức 9 dòng · số khác nằm **trong chữ** (vd BENT góc 3° vs 13° AUC 0,92 n 15 · WELDED coh 0,90 · DEPOSIT dL 0,77) |
| Lên THRESHOLD_VALIDATED | **0** → chưa số nào được gợi lớp / xếp hạng; chỉ gắn cờ |
| Từ điển chỉ tiêu (sheet E) | 28 F, **thiếu cột cách tính từng chỉ tiêu**; 22 mã V2 (`tuong_phan` · `z_*` …) chưa có |

## 2. Còn thiếu — gộp từ [V2 README §4](README.md) (14/11) + phát hiện 15/11
| # | Thiếu | Ai / gì làm | Có thể làm ngay? |
|---|---|---|---|
| T1 | Số đang nằm trong chữ chưa lên cột n / AUC / vùng đo (BENT · BROKEN · SPACED góc · WELDED coh · DEPOSIT dL · ABRASION coh 47 box …) | máy nhập lại từ nguồn đã ghi | **có — 0 USD, không đo mới** |
| T2 | V2 sheet "7 Chỉ tiêu đo" (cách tính 33 chỉ tiêu) chưa sang V3 sheet E | máy chuyển (như QĐ 341) | **có** |
| T3 | 8 dòng chưa `cong_thuc_version` (không có script) · 8 khái niệm nhiều họ công thức → chọn 1 họ | đo lại cùng họ | EXP-110 (V7) |
| T4 | DEPOSIT / WELDED / ABRASION LineVue đo theo nhóm Andy v1–v3 → **đo lại theo nhãn v5** (QĐ 283 / 284 / 220) | đo lại trên 345 box v5 (registry `exp118_cong_lop`) | EXP-110 (V7) |
| T5 | CRUSHED / BENT / BROKEN / SPACED: **gần như không có mẫu LineVue** (crushed 5 mẫu sổ EXP-118 · old_defect 36 ảnh chưa vẽ) | kho mẫu người xác nhận | V5 (T08) + Andy vẽ old_defect (ALN-189) |
| T6 | `so_video` · `so_cap` · `transfer_status` (chung / riêng theo nguồn, cáp) | so Hydro ↔ LineVue 2 chiều, bỏ-1-cáp | EXP-111 (V8) |
| T7 | Góc lệch sợi LineVue chưa tin cậy (mask pixel không đạt IoU) → `goc_truc` LV trống | sửa phép đo | T30 trong FID-024 |
| T8 | Máy đo đặc tính mọi box (Feature Engine có version) | code | FID-024 (T04) — chưa viết |
| T9 | Ngưỡng nhìn thấy · ngưỡng dương / âm theo cáp | chia calibration / validation / test theo video | EXP-125 (V6, T09) · EXP-126 (T11) |
| T10 | Ngưỡng vùng li ti | Andy chấm 40 ô EXP-072 | Andy |
| T11 | ⚠️ Định nghĩa scratch "chạy DỌC sợi" mâu thuẫn số đo (Hydro 140 / 140 lệch > 10°) | **Andy quyết** | T29 (ALN-326) |
| T12 | 58 ô "việc" Phần D + vùng đo do Claude suy (ô vàng) | Andy kiểm | Andy |
| T13 | **Spec Pack** (bảng tổng hợp đưa GPT, luật 4 tầng QĐ 340) | máy sinh từ YAML | **có** — sau T1 / T2 |

## 2b. Đã đo rồi — tra sổ cái (Andy Tin #1776 / #1777)
| SC | Thử nghiệm | Lớp | Số đã có | Nhãn lúc đo | Đã vào cột AUC / n sổ V3? |
|---|---|---|---|---|---|
| [SC-20261112-20](../../../Andy_Note/Main%20reports/SO_CAI_AUTOLINE.md#sc-20261112-20) | [EXP-095](../../../../../experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) | **8 lớp**, 665 vết (LineVue 429) | trong nguồn AUC 0,85–1,00: welded coh 0,99 · broken lệch hướng 0,96 · crushed mảnh sáng 0,92 · scratch / abrasion LV cạnh + nhám 0,93–0,95 · deposit Hydro màu 0,87; chéo nguồn không chuyển ngưỡng | nhóm Andy v2 / v3 (12/11) | **không** — dòng `z_*` sổ chỉ ghi "chỉ một nguồn" |
| [SC-20261110-23](../../../Andy_Note/Main%20reports/SO_CAI_AUTOLINE.md#sc-20261110-23) | [EXP-069](../../../../../experiments/ALN-EXP-069_20261110_LOP_BE_MAT/README.md) | abrasion LV · crushed Hydro | abrasion phá vân / cạnh / sáng nổi 0,81–0,86 · crushed phá vân 0,85 | nhóm v2 | **không** |
| [SC-20261110-25](../../../Andy_Note/Main%20reports/SO_CAI_AUTOLINE.md#sc-20261110-25) | [EXP-075](../../../../../experiments/ALN-EXP-075_20261110_WELDED_DEPOSIT_KHOI_THO/README.md) | welded ↔ deposit Hydro | rộng vết 0,76 · luật coh ≤ 0,79 + rộng > 0,85 sợi | Hydro | một phần (chữ) |
| [SC-20261109-30](../../../Andy_Note/Main%20reports/SO_CAI_AUTOLINE.md#sc-20261109-30) | EXP-065 | deposit · welded · abrasion LV | `runs/ALN-EXP-065/khao_sat_LV_*.json` | nhóm v1 / v2 | chữ |
| [SC-20261114-10](../../../Andy_Note/Main%20reports/SO_CAI_AUTOLINE.md#sc-20261114-10) | EXP-118 | scratch · deposit · abrasion | 6 đặc tính cả ô trong bộ phân loại (C3 +0,02) | **v5** | không (không có AUC từng đặc tính) |
→ **Sửa T1 / T4:** số đã có rất nhiều nhưng **chưa vào cột AUC / n của sổ** — việc đầu = **nhập số EXP-095 / 069 / 075 / 065 vào sổ** (ghi rõ nhãn lúc đo). "Đo lại theo v5" chỉ cần cho box đổi lớp v3 → v5 (QĐ 283: 4 box welded → deposit · QĐ 284: abrasion 47) — kiểm số box đổi trước (rẻ), không đo lại cả bộ. Claude chưa tìm thấy lượt đo từng đặc tính trên nhãn v5 trong sổ cái — nếu có SC khác, Andy chỉ giúp.

## 3. Kế hoạch đã có (TASK v0.2 / KE_HOACH_CHUAN v1.6) — tình trạng
| Bước | Mã | Nội dung (tóm) | Trạng thái | Lấp mục thiếu |
|---|---|---|---|---|
| V5 · T08 | ALN-319 | Kho mẫu dương / âm khó / nền lành người xác nhận (30–50 dương / lớp / cáp khi có) | ⏳ chờ T02 · T04 | T5 |
| V6 · T09 | **EXP-125** | Ngưỡng nhìn thấy, chia calibration / validation / test theo video | chưa viết | T9 |
| V7 · T05 | **EXP-110** | Feature Dictionary v0.1 + độ ổn định phép đo (14 trường đặc tả · mask người / SAM / box nhánh riêng · nền 3 vòng · Gabor bank cố định); dùng lại code EXP-095 / 096 / 097 / 101 | chưa viết | T3 · T4 · (T1 · T2) |
| V8 · T10 | **EXP-111** | Đặc tính chung / riêng theo nguồn / cáp, chuyển 2 chiều, bỏ-1-cáp | chưa viết | T6 |
| T04 · T30 | **FID-024** | Feature Engine mọi candidate + sửa góc lệch sợi | chưa viết | T7 · T8 |
| T11 | **EXP-126** | Ngưỡng dương / âm theo cáp | chưa viết | T9 |
| V9 · T12 | MÁY | Ranh giới lớp + UNKNOWN_CLASS → cây lớp v1.2 | ⏳ chờ T08 · T29 | T5 · T11 |
| 1b | ALN-317 | Máy đo đặc tính mọi box RF (pilot + Q4), chỉ đo + ghi | README chờ viết | T8 |
**Nhận xét:** kế hoạch đủ ý nhưng **mọi bước đo đều "chưa viết"** và nối đuôi nhau (V5 chờ V4 → V7 chờ T04 …). Dữ liệu cho phần lớn đã có sẵn (345 box v5 · pilot / Q4 / L01 · Hydro 3.864 box + 142 mask · ALN-278 · EXP-065 / 095 / 096) → theo AIMS E0 làm phần dùng dữ liệu có sẵn trước, không chờ kho mẫu mới.

## 4. Đề xuất thứ tự (0 USD · mỗi bước thuộc task trên)
| # | Việc | Task | Loại | Kết quả |
|---|---|---|---|---|
| 1 | Nhập số trong chữ lên cột n / AUC / vùng đo (T1) + chuyển sheet 7 cách tính (T2) | T46 / V2 | máy, không đo | sổ có số thật ở cột; nhiều dòng lên MEASURED |
| 2 | Sinh **Spec Pack** v0 từ sổ (T13) — Andy xem đúng thứ GPT nhận | T32 (EXP-134) | máy | tệp JSON + bảng xem |
| 3 | Viết **FID-024** Feature Engine (gom code ALN-278 `do_lop_day_du.py` · EXP-095 / 096; đo trên vùng vết; T30 góc sợi) | T04 · T30 | FID → Andy xem | module đo có version + test |
| 4 | README **EXP-110** (V7): đo **mọi chỉ tiêu × mọi lớp có mẫu** trên dữ liệu có sẵn (345 box v5 + bộ nhãn sheet 9 + Hydro mask) → n · AUC LineVue · ổn định phép đo | T05 | EXP → Andy duyệt | lấp T3 · T4; DEPOSIT / ABRASION lên số LineVue |
| 5 | README **EXP-111** (V8) chung / riêng Hydro ↔ LineVue | T10 | EXP → duyệt | `transfer_status` (T6) |
| 6 | Kho mẫu V5 cho lớp thiếu mẫu (crushed · bent · broken · spaced) + Andy vẽ old_defect 36 ảnh | T08 · ALN-189 | người | lấp T5 |
| 7 | EXP-125 / 126 ngưỡng nhìn thấy / theo cáp | T09 · T11 | EXP | THRESHOLD_VALIDATED đầu tiên |
| — | Andy song song: quyết T11 (scratch dọc / chéo) · kiểm T12 (ô vàng) · chấm T10 (40 ô) | T29 | Andy | |
EXP-134 A1 chạy được sau bước 2 (Spec Pack có số hiện có, ghi rõ tầng); chạy lại có ý nghĩa hơn sau bước 4.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-15 | Tạo theo Andy Tin #1775 — gom V2 README §4 + TASK v0.2 + KE_HOACH_CHUAN v1.6 V5–V9 + phát hiện phiên 52 |
