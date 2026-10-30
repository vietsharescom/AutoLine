# ALN-RPT-003 — Danh mục dataset AutoLine + kế hoạch sử dụng: có gì · từ đâu · dùng vào việc gì · khi nào
ID: ALN-RPT-003 | Version: v0.3 | Status: DRAFT | Date: 2026-10-30
Truy vết: SRS-DATA-008, SRS-DATA-010, SRS-DATA-011, SRS-DATA-013, SRS-CS-002
Owner: Andy Phan | Author: Claude AutoLine | Dự án: AutoLine (`project_id: autoline`)
Đọc cho: Andy (duyệt cách dùng dữ liệu trước F0). Theo Andy (tin #36–#37): **chỉ thông tin AutoLine cần** — nhãn / bộ chia / thước v1.5 của LVL không dùng (QĐ 10 / 12), không liệt kê.
**Chỉ chuẩn Hydro** (Andy tin #38 "không đưa mold hay discolation... chỉ chuẩn hydro"): mọi nhãn / vẽ lại / quy đổi theo **7 lớp Hydro** (bảng S1); không lớp mold, discoloration hay lớp ngoài Hydro.
Số: **V0** = đếm trên bản đã nhập `data/raw/` 2026-10-29 · **V3** = ước / đề xuất, chốt trong FID.

---

## 0. Tóm tắt
- **Cập nhật 29/10 (CA-002, PL-E.1):** đã nhập thêm **Wire Rope (ALN-DS-007) · araz (ALN-DS-008) · kinectrics_general_sector2 (ALN-DS-009, chỉ đánh giá)** → **9 bộ đã nhập · 32.617 tệp · 15,61 GB** (V0 `data/DATASET_TABLE.md` 2026-10-29, 0 biến động; bảng §2 dòng 1–6, 8, 10, 11); **còn chưa có:** DS-003 / 004 (tải lại Roboflow) · DS-007 MPCD (không tìm thấy). Bản đầu v0.1: **8 nguồn dữ liệu** liên quan; **6 đã nhập** vào AutoLine (**9.598 tệp ≈ 14,15 GB** — V0 `data/DATASET_TABLE.md`; model SAM 3 + baseline A tính riêng; sha256 đủ — [configs/data_sources.yaml](../../../../configs/data_sources.yaml)); **3 chưa có trên máy** (DS-003 / 004 + Wire Rope cần tải mạng, DS-007 chưa tìm thấy).
- **Hai bộ chính:** **Hydro CableInspect-AD** (chuẩn nhãn + gold + train chính, 4.798 khung / **193 vết**) · **LineVue** (dữ liệu khách đích, 2.241 ảnh **chưa có nhãn** — vẽ mới theo Hydro).
- **Hôm nay chưa bộ nào được train** (`usage` chưa có `train_candidate` / `gold`) — gán theo từng tệp sau FID (a) / (b).

**Bảng sống trong kho (Andy tin #39):** `data/DATASET_TABLE.md` — tự sinh bằng `python scripts/data_table.py` từ `configs/data_sources.yaml` + manifest, so với đĩa; `start` / `end` chạy `--check` để bắt biến động (AIMS D5). Báo cáo này = kế hoạch dùng; bảng trong `data/` = hiện trạng.

## 1. Thuật ngữ dùng trong AutoLine
| Từ | Nghĩa ở AutoLine | Được train? |
|---|---|---|
| **Chuẩn nhãn** | định nghĩa 7 lớp + mức = **bảng S1 Hydro** + bảng mẫu DEC-001 (ALN-REF-007 / 009) | — |
| **Gold** | nhãn **chuẩn** để chấm model (slide James: "never trained on"). Gồm gold Hydro (nhãn chuyên gia) + bộ kiểm LineVue vẽ mới | ❌ không bao giờ |
| **Holdout bàn giao** | ~15 % vết gold, **tách + khoá sha256 trước mọi thí nghiệm**, chạy **một lần** khi bàn giao → số báo khách (CS-009, QĐ 15) | ❌ |
| **k-fold (phần chấm)** | phần gold còn lại chia k phần theo vết; mỗi lượt train trên k−1 phần, chấm trên 1 phần; xoay đủ k lượt → mỗi vết chấm đúng một lần; dùng **giữ / bỏ model** + kết luận theo lớp (QĐ 15) | ❌ ở lượt chấm nó |
| **Validation (dev)** | phần nhỏ **bên trong phần train** của mỗi lượt k-fold, để chọn cấu hình / checkpoint / ngưỡng — **không** chọn trên phần chấm (AIMS E11) | ❌ ở lượt đó |
| **Train** | nhãn đã kiểm đưa vào học. Chỉ nhận bộ có `usage` chứa **`train_candidate`** và không `gold` (kiến trúc luật 2) | ✅ |
| `usage` (manifest) | `define_class` (định nghĩa lớp) · `gold` · `train_candidate` · `eval_only` · `reference` (chỉ tham khảo) — AIMS §13.2 D2 | — |
| **Kho gộp vN** | tập train có phiên bản để train **model nền** (Hydro + LineVue + ngoài), mỗi bản ghi nguồn + sha256 (SRS-DATA-011) | ✅ |
| **Vết / cặp vết-lớp** | đơn vị đếm: 1 vết vật lý = (cáp, `anomaly_id`); một vết có thể mang nhiều lớp → đếm cặp (vết, lớp) | — |
| ~~train_fit / train_dev / hold / test / gold_dev / GT1–3 / I-gold / handover50~~ | tên **LVL** gắn nhãn / phép chia v1.5 — **AutoLine không dùng** (QĐ 10 / 12) | — |

## 2. Danh mục dataset
| # | Thẻ AutoLine | Bộ | Ở đâu (AutoLine) | Ảnh / tệp (V0) | Nhãn có sẵn | Licence | Đã nhập | `usage` hôm nay | Vai trò ở AutoLine |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **ALN-DS-002** | **Hydro CableInspect-AD** | `data/raw/cableinspect_ad/` | 4.798 khung (2.639 có box · 2.159 sạch) · 4.806 tệp · 12,98 GB | ✅ chuyên gia Hydro: 7 lớp · **193 vết** · 236 cặp · 3.864 box · mask | CC BY-NC-SA 4.0 + Kinectrics (QĐ 3 / 8) | ✅ | `define_class`, `reference` | **chuẩn nhãn + gold chính (holdout + k-fold) + train chính** |
| 2 | **ALN-DS-003** | **LineVue** (khách) | `data/raw/linevue/` | 2.241 ảnh · 1,05 GB · 18 nhóm video (`new_inspection_*` 13 · `old_video_*` 4 · `old_defect_folder`) | ❌ (v1.5 không dùng) | riêng khách, toàn quyền (QĐ 36 / 171 / 6) | ✅ | `reference` | **dữ liệu đích:** bộ kiểm LineVue vẽ mới + nhãn train vẽ mới (Stage 1) |
| 3 | ALN-DS-004 | DS-005 transmission-line (Roboflow) | `data/raw/ds005_transmission_line/` | 1.185 ảnh (train 1.038 · valid 99 · test 48) · 2.798 box `Defect` | ⚠️ 1 lớp, không theo Hydro | CC BY 4.0 | ✅ | `reference` | phụ: **vẽ lại** theo chuẩn → kho gộp v3 (chỉ train) |
| 4 | ALN-DS-005 | DS-006 high-voltage lines (Roboflow) | `data/raw/ds006_high_voltage_lines/` | 1.278 ảnh (893 · 257 · 128) · 890 box | ⚠️ `Stains` / `Cracks` cấp ảnh | CC BY 4.0 | ✅ | `reference` | phụ: vẽ lại nếu thấy vết → kho gộp v3 |
| 5 | ALN-DS-006 | OVERHEAT_CERT | `data/raw/overheat_cert/` | 35 tệp · CSV 578 dòng (H 56 · L 445 · X 77) | ý kiến Andy trên nhãn | dẫn xuất | ✅ | `reference` | **chỉ 56 dòng H** = sổ bất đồng với nhãn Hydro (SRS-DATA-002) |
| 6 | ALN-DS-001 | Andytest | `data/raw/andytest/` | 43 ảnh | ❌ | CC BY 4.0 | ✅ | `reference` | chỉ tham khảo (không thuộc 7 lớp Hydro); trùng DS-003 / 004 → lọc khi tải lại |
| 7 | — | DS-003 RF100 · DS-004 cable-damage-algo | **không có trên máy** | 1.318 · 2.000 (LVL) | ⚠️ khác chuẩn | CC BY 4.0 | ❌ | — | phụ: tải lại Roboflow (Andy duyệt) → quy đổi → kho v3 |
| 8 | **ALN-DS-007** | Wire Rope Defects | `data/raw/wire_rope/` (đã nhập 29/10 — CA-002) | 16.529 tệp (train 12.978 · valid 2.654 · test 892 ảnh) | ⚠️ cáp thép, 6 lớp khác Hydro | MIT | ✅ | `reference` | phụ, trọng số thấp, lọc 46 % gần trùng → kho v4 (nếu duyệt) |
| 9 | — | DS-007 MPCD drone | **không tìm thấy** (OPN-05) | — | — | QĐ 8 | ❌ | — | chờ có dữ liệu; ứng viên thay = ALN-DS-008 araz (Y-14) |
| 10 | **ALN-DS-008** | araz (drone, Roboflow YOLOv5) | `data/raw/araz/` (đã nhập 29/10 — Y-14) | 3.963 tệp · 0,18 GB (ảnh + nhãn YOLO; ~1.676 ảnh gốc theo LVL, chưa kiểm) | ⚠️ 1 lớp `broken_cable`, miền xa (drone) | theo Roboflow — **chưa đọc** (V3), kiểm trước khi train | ✅ | `reference` | ứng viên thay DS-007 cho SRS-DATA-006 "mọi loại dây"; chỉ phần quy được về 7 lớp Hydro; train chỉ qua EXP |
| 11 | **ALN-DS-009** | kinectrics_general_sector2 (ống: ăn mòn / nứt) | `data/raw/kinectrics_general_sector2/` (đã nhập 29/10 — Y-15) | 2.527 tệp · 0,21 GB (5 bộ con Roboflow + 7 ảnh `hydro_reference_examples/`) | ✅ có nhãn, nhưng lớp ống — ngoài 7 lớp Hydro | theo từng bộ con — **chưa đọc** (V3), chỉ đánh giá nội bộ | ✅ | `eval_only` | **KHÔNG train** — chỉ đánh giá cold start lớp mới (EXP-009); 7 ảnh mẫu Hydro → tham khảo prompt / class card (FID-008) |
**Model đi kèm (không phải dataset):** SAM 3 `models/sam3/` (công cụ mask) · baseline A RF-DETR `models/baseline_a_lvl_exp056/` (chỉ số tham chiếu N3 — QĐ 12).

## 3. Kế hoạch sử dụng — bộ nào dùng vào việc gì, giai đoạn nào, FID nào
| Bộ | Định nghĩa lớp | Gold: holdout | Gold: k-fold chấm | Train model dự án | Kho gộp model nền | Giai đoạn | FID |
|---|---|---|---|---|---|---|---|
| **Hydro** | ✅ (ảnh mẫu lớp, A4) | ✅ ~15 % vết (~29 vết / ~35 cặp) | ✅ ~164 vết còn lại | — (Hydro không phải dự án khách) | ✅ v1 (phần train của từng lượt) | N1 → N2 → A6 | **(a)** chia · (c) chuẩn hoá · (d) kho |
| **LineVue** | — | ✅ holdout bộ kiểm (khoá trước) | ✅ bộ kiểm vẽ mới (~50 vết / lớp chính — V3) | ✅ nhãn Stage 1 đã sửa | ✅ v2 | N1 → N2 → A5 → A6 | **(b)** bộ kiểm · (c) · (d) |
| DS-005 / 006 / 003 / 004 | — | ❌ | ❌ | — | ✅ v3 sau vẽ lại / quy đổi | sau FID (d) | (c) · (d) |
| Wire Rope (ALN-DS-007) | — | ❌ | ❌ | — | ✅ v4, trọng số thấp (tuỳ chọn) | khi FID-011 cần | (d) |
| araz (ALN-DS-008) | — | ❌ | ❌ | — | ứng viên (drone), qua EXP | sau | (d) |
| kinectrics_general_sector2 (ALN-DS-009) | — | ❌ | ✅ **chỉ đánh giá EXP-009 lớp mới** | — | ❌ không train | E5 | EXP-009 |
| OVERHEAT_CERT (H) | tham khảo khi vẽ / chấm | — | — | — | — | N2 | (b) |
| Andytest | — (chỉ tham khảo) | ❌ | ❌ | — | — | — | — |
**Luật cứng:** gold (holdout + phần chấm) **không bao giờ** vào train — kiểm bằng code (SRS-CS-003); kiểm giao nhau train ↔ gold theo **video + vết** = 0 trước mỗi lần chấm (AIMS E11).

## 4. Hydro — chi tiết (V0, `cable_1/2/3.json`)
| Lớp | Vết | Vết chỉ 1 lớp | Box | Holdout ~15 % (V3) | Qua k-fold ~85 % (V3) | Đủ ~30 vết? (QĐ 11) |
|---|---|---|---|---|---|---|
| spaced strand | 81 | 47 | 1.309 | ~12 | ~69 | ✅ |
| deposit | 39 | 36 | 610 | ~6 | ~33 | ✅ sát |
| broken strand | 31 | 17 | 580 | ~5 | ~26 | ⚠️ |
| crushed | 29 | 22 | 399 | ~4 | ~25 | ⚠️ |
| long scratch | 24 | 22 | 515 | ~4 | ~20 | ❌ |
| welded strand | 17 | 2 | 288 | ~3 | ~14 | ❌ |
| bent strand | 15 | 10 | 163 | ~2 | ~13 | ❌ |
| **Tổng** | **193 vết · 236 cặp** (156 vết 1 lớp · 31 vết 2 lớp · 6 vết 3 lớp) | | **3.864** | ~29 vết | ~164 vết | |
- Chia theo **vết nguyên khối** (QĐ 15), khoá nhóm (cáp, mã vết) gộp 2 mặt (5 vết ở cả 2 mặt — V0) + vùng đệm khung (CT-005).
- **Trước khi chia: thu gọn khung (N1)** — 4.798 khung cho 193 vết (12–17 khung / vết); che **dải xanh** đáy ảnh (CT-007).
- Lớp ❌: thêm vết thật từ LineVue vẽ mới / dataset ngoài mới đo được (QĐ 11).

## 5. LineVue — chi tiết (V0 trên `data/raw/linevue/`)
| Nhóm video | Ảnh | | Nhóm video | Ảnh |
|---|---|---|---|---|
| new_inspection_19 | 284 | | new_inspection_40 | 138 |
| new_inspection_29 | 255 | | new_inspection_15 | 119 |
| new_inspection_20 | 252 | | new_inspection_22 | 107 |
| new_inspection_14 | 226 | | new_inspection_47 | 73 |
| new_inspection_09 | 194 | | new_inspection_49 · _46 | 22 · 11 |
| new_inspection_04 | 173 | | old_video_1…4 | 73 · 65 · 40 · 22 |
| new_inspection_05 | 148 | | old_defect_folder | 39 |
- **Chưa có nhãn AutoLine nào.** Thư mục `good` (991) / `anomaly` (1.250) của khách **không phải đáp án** (SRS-DATA-014).
- **Việc phải làm trước khi dùng (V3, chốt trong FID):** (1) lọc ảnh trùng — LVL ghi 11 ảnh trùng (2.241 → 2.230), AutoLine kiểm lại khi nhập vào kho (chưa kiểm) · (2) thu gọn khung (N1; LVL đo 75 % cặp khung liền kề gần trùng) · (3) chia **theo video**: bộ kiểm (holdout + phần chấm) và train **không chung video**.
- **Đề xuất cho FID (b) (V3, Andy quyết):** lấy **trọn video `new_inspection_14`** (226 ảnh) làm **holdout LineVue** — ở LVL video này luôn bị khoá, **chưa model nào train trên nó** (baseline A cũng không) → sạch nhất để báo khách. Bộ kiểm phần chấm lấy từ 2–3 video khác; phần còn lại → lô vẽ Stage 1 (train).
- **Cỡ:** 3 cỡ dây D1 / D2 / D3; sợi ~72–78 px (mẫu nhỏ) → chuẩn hoá sợi ≈ 75 px (QĐ 14), đo sợi từng ảnh.

## 6. Kho gộp có phiên bản (SRS-DATA-011, FID d) — dữ liệu train model nền
| Bản | Thêm | Điều kiện vào (SRS-DATA-013) |
|---|---|---|
| v1 | Hydro (phần train mỗi lượt k-fold) | ghi nguồn Hydro-Québec; không holdout / không phần chấm |
| v2 | + LineVue nhãn **vẽ mới** theo Hydro | đã qua Stage 1 kiểm; không trùng video với bộ kiểm |
| v3 | + DS-003 / 004 / 005 / 006 đã quy đổi / vẽ lại | chuẩn hoá S1–S5, lọc trùng, về ảnh gốc (bỏ `.rf.<hash>`); Andy xem mẫu quy đổi |
| v4 | + Wire Rope (trọng số thấp) + bộ vẽ lại | nếu Andy duyệt tải |
Mỗi bản: danh sách nguồn + `usage` + sha256 từng tệp; model ghi bản kho đã train.

## 7. Thứ tự việc với dữ liệu
1. ✅ Nhập + kiểm sha256 (A2 — xong 29/10, trừ nguồn tải mạng).
2. **FID (a)** chia gold Hydro (tách holdout trước) · **FID (b)** bộ kiểm LineVue · **FID (c)** chuẩn hoá + thu gọn khung → Andy duyệt (sau PA-001).
3. N1 thu gọn khung (EXP) → N2: chạy chia Hydro + Andy vẽ bộ kiểm LineVue (CVAT riêng — QĐ 13) → khoá sha256.
4. A5 Stage 1: lô LineVue chưa vẽ → nháp → Andy sửa → nhãn train.
5. FID (d) kho gộp v1 → v2 → v3 (→ v4) · A6 train + k-fold + holdout một lần.

## 8. Andy cần quyết (khi duyệt FID — không chặn bây giờ)
| Câu | Đề xuất (V3) | Ở đâu |
|---|---|---|
| Holdout LineVue = trọn video `new_inspection_14`? | có (chưa từng train ở LVL) | FID (b) |
| Cỡ bộ kiểm LineVue (số vết / lớp) | ~50 vết / lớp chính; lớp hiếm ghi "chưa đủ" | FID (b), OPN-07 |
| k (số phần k-fold) | 5 | FID (a) |
| Tải lại DS-003 / 004 | khi FID-011 cần (Wire Rope đã nhập — CA-002) | FID (d) |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.3 | 2026-10-30 | + Bảng Excel [ALN-RPT-003_CHIA_DU_LIEU_THEO_MUC_DICH_v0.3.xlsx](ALN-RPT-003_CHIA_DU_LIEU_THEO_MUC_DICH_v0.3.xlsx) (Andy tin #156 "báo cáo tôi bảng excel về chia datas chi tiết cho các mục đích sử dụng"), sinh bằng [build_chia_du_lieu_xlsx.py](build_chia_du_lieu_xlsx.py) — 9 sheet: mục đích · dataset × mục đích · Hydro theo lớp / fold / phương án / 193 nhóm (MÔ PHỎNG EXP-010, chưa khoá) · LineVue theo video · quyết định mở. **README §3 / §4 (holdout ~15 %) đã cũ** — số mới theo FID-001 v0.1 (20 %) + CONS-009 (đang tư vấn bỏ holdout Hydro); sửa README khi FID-001 chốt |
| v0.2 | 2026-10-29 | §2 thêm dòng 10 **ALN-DS-008 araz** + dòng 11 **ALN-DS-009 kinectrics_general_sector2** (phiên trước nhập + ghi §0 / §3 nhưng sót bảng §2 — Andy tin #79 "thêm vào đủ"); §0 ghi tổng 9 bộ · 32.617 tệp · 15,61 GB (V0 bảng sống), bỏ câu cũ "Wire Rope chưa có" |
| v0.1 | 2026-10-29 | Tạo (Andy tin #36 "lập cho tôi bảng list all dataset và kế hoạch sử dụng chi tiết…" · #37 "chỉ lấy thông tin cần cho autoline only") — số V0 từ `data/raw/` + data_sources.yaml; tham khảo cách trình bày `D:\LineVue_Label\projects\linevue\data\LINEVUE_DATA_REPORT.md` (chỉ đọc, không chép số v1.5) |
