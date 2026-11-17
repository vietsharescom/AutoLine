# ALN-RPT-049 — Báo cáo kiểm tra dữ liệu LineVue: thư mục good ↔ anomaly của khách
ID: ALN-RPT-049 | Version: v1.0 | Ngày: 2026-11-17 | Yêu cầu: Andy Tin #2121 / #2124 *"báo cáo tôi kết quả kiểm tra data good và anomaly linevue"*
Nguồn số: [EXP-140](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) v0.2 / v0.4 / v0.5 · [EXP-113 §6C](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · [SO_DO_ANH_ANDY_DAN](../../Andy_Note/SO_DO_ANH_ANDY_DAN.md) · QĐ 364–369 · 0 USD
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue · CA-LV-x113 · CA-LV-m140) · đặc tả = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (annotation_spec v0.8)

## 1. Câu hỏi
Khách (James) chia ảnh LineVue thành 2 thư mục **good** (chấp nhận) và **anomaly** (lỗi) bằng mắt, không đo. Thư mục này có dùng làm **ngưỡng kỹ thuật** (vết cỡ nào là lỗi) được không?

## 2. Dữ liệu
| | Ảnh |
|---|---|
| LineVue tổng | 2.241 (anomaly 1.250 · good 991) → 1.408 ảnh đại diện sau lọc trùng khung |
| Andy xếp mức ảnh (EXP-140 v0.2) | 120 (60 anomaly + 60 good) |
| Máy đo từng vết, đủ đặc tính Sổ (EXP-140 v0.5) | **917** (good 590 · anomaly 327) · 6.166 box · 4.381 vết good — loại `_09` · `_14` · E3 · Q4 · ảnh mốc |
| Mốc Andy chọn theo lớp (17/11) | 61 (scratch 9 good / 10 anomaly · abrasion 14 / 8 · deposit 6 / 17) |
| Áp thử lên video `_14` | 130 ảnh (good 94 · anomaly 36) · 893 box máy đề xuất |

## 3. Kết quả
![tong hop](figs/tong_hop.png)

| # | Kiểm tra | Kết quả |
|---|---|---|
| ① | Mức ảnh Andy ↔ thư mục khách | **khớp ≈ 93 %** — anomaly: NẶNG 28 · NHẸ 25 · CHẤP NHẬN 6 · SẠCH 1; good: CHẤP NHẬN 44 · SẠCH 15 · NẶNG 1 |
| ② | Đo vết, mọi lớp gộp (120 ảnh, v0.4) | NẶNG ↔ chấp nhận **AUC 0,80** (tổng diện tích) · 0,79 (bề rộng); **NHẸ ≈ chấp nhận** (không tách) |
| ③ | Đo vết theo lớp (917 ảnh, v0.5) | **DEPOSIT tách AUC 0,74**; **SCRATCH 0,58 · ABRASION 0,49 — không tách** (ảnh good có vết to ngang anomaly) |
| ④ | Mốc Andy theo lớp | scratch good rộng ≤ 0,30 sợi (8 / 9), anomaly trung vị 0,33 (AUC 0,69) · abrasion good rộng ≤ 0,43 · deposit good khi vết nhỏ (G066 tối 59 L\* nhưng 0,40 sợi² vẫn good) |
| ⑤ | Kiểm từng video (đo nhanh nửa cáp) | `_04` 169 ảnh AUC 0,57 — 1 ảnh good nằm 8 % nhám nhất (lẫn) · `_05` 140 ảnh ≈ 0,5 |
| ⑥ | Andy verify Stage 0 | lô 1: bỏ 20 box, **19 trong ảnh good** · lô 2 chấm theo thư mục khách: máy đúng 27 % |
| ⑦ | Áp chuẩn v0.2 lên `_14` | ảnh có ≥ 1 vết cần vẽ: good 38 % · anomaly 69 %; box cần vẽ: good 7 % · anomaly 19 % — **11 / 36 ảnh anomaly không có vết vượt ngưỡng** (xem khi verify Gold) |

![theo lop](figs/nguong_theo_lop_v5.png)
*Hình v0.5: mỗi hàng một lớp; xanh = vết lớn nhất mỗi ảnh good, đỏ = mỗi ảnh anomaly, nét đứt = p90 good. Deposit đỏ lệch phải rõ; scratch / abrasion xanh ≈ đỏ.*

## 4. Kết luận
1. Thư mục khách đúng ở **mức ảnh** (nặng ↔ chấp nhận, 93 %) nhưng **không đúng ở mức từng vết** cho scratch / abrasion — ảnh good vẫn chứa vết to ngang anomaly (James chia cảm tính, theo cả ảnh).
2. **Deposit** là ngoại lệ: ảnh good hầu như không có vết deposit to → ngưỡng lấy được từ thư mục khách.
3. **Ánh sáng (tối / sáng) cho biết LỚP; cỡ (rộng / diện tích) cho biết CÓ PHẢI LỖI.**
4. Chuẩn v0.2 đề xuất (chờ Andy "ok", Tin #2123):

| Lớp | Nhận lớp bằng | Là lỗi khi | Nguồn số |
|---|---|---|---|
| SCRATCH | vạch mảnh liên tục | rộng ≥ 0,33 sợi | mốc Andy (thư mục khách không tách) |
| ABRASION | mặt sợi sáng / xơ, phá vân | rộng > 0,43 sợi hoặc tổng > 4 sợi² | mốc Andy |
| DEPOSIT | dấu tối, gọn | diện tích vết > 0,57 sợi² | thư mục khách (v0.5, AUC 0,74) |

## 5. Giới hạn
- Lớp mỗi vết do máy gọi (bộ gọi lớp EXP-138, abrasion F1 ~0,49) → số theo lớp nhiễu nhất ở abrasion.
- Mốc abrasion anomaly ít và dồn ở video `_04`; 3 mốc cùng cụm khung ảnh E3 + mốc `_09` chỉ minh hoạ.
- Đo nhanh nửa cáp (⑤) thô, không thấy abrasion cục bộ — chỉ dùng phát hiện ảnh lẫn.
- Mọi số là phân tích nội bộ (DEV), chưa phải nghiệm thu — nghiệm thu cần Gold verify (G7 / G8) và video mới (T45).

## 6. Ngưỡng kỹ thuật từng chỉ tiêu (Andy Tin #2127) — EXP-140 v0.5, 917 ảnh
Mỗi chỉ tiêu: **ngưỡng chấp nhận** = p90 của "vết lớn nhất / ảnh" trong good (QĐ 368: 90 % ảnh good không có vết vượt) · vết good p95 (mức vết) · AUC ảnh anomaly ↔ good (0,5 = không tách) · bắt / nhầm = số ảnh anomaly / good có vết vượt ngưỡng. Chỉ tiêu "− nền" = trong vết trừ vành 1 sợi quanh vết.
⚠️ Deposit: AUC ≈ 0,74 gần như mọi chỉ tiêu cỡ / tối — phần lớn do **ảnh good ít có vết deposit** (vết lớn nhất = 0), tức đo "có deposit hay không" nhiều hơn "deposit cỡ nào".
**SCRATCH** — vết good 3216 · anomaly 1468 · 10 video

| Chỉ tiêu | Đơn vị | Ngưỡng chấp nhận (p90 ảnh good) | Vết good p95 | AUC anomaly ↔ good [KTC video] | Bắt anomaly / nhầm good | Đánh giá |
|---|---|---|---|---|---|---|
| Bề rộng vết dày nhất p90 | sợi | 0.62 | 0.53 | 0.42 [0.29–0.53] | 5/327 · 59/590 | không tách |
| Bề rộng trung vị | sợi | 0.28 | 0.24 | 0.40 [0.28–0.50] | 8/327 · 58/590 | không tách |
| Diện tích vết | sợi² | 3.68 | 2.42 | 0.39 [0.27–0.52] | 0/327 · 59/590 | không tách |
| Chiều dài vết | sợi | 19.45 | 13.75 | 0.41 [0.29–0.54] | 4/327 · 59/590 | không tách |
| Tối hơn vành (ΔL*) | L* | 33.42 | 25.91 | 0.51 [0.42–0.59] | 40/327 · 59/590 | không tách |
| Sáng hơn vành (ΔL*) | L* | 15.89 | 12.58 | 0.39 [0.32–0.48] | 15/327 · 59/590 | không tách |
| Tối nhất (−ΔL* p10) | L* | 39.61 | 32.55 | 0.55 [0.45–0.65] | 69/327 · 58/590 | không tách |
| Sáng nhất (ΔL* p90) | L* | 25.29 | 23.14 | 0.51 [0.40–0.58] | 47/327 · 58/590 | không tách |
| Độ nhám (Laplace) − nền |  | 24.78 | 22.09 | 0.50 [0.40–0.60] | 40/327 · 59/590 | không tách |
| Năng lượng cạnh − nền |  | 331.55 | 286.28 | 0.50 [0.41–0.60] | 35/327 · 59/590 | không tách |
| Tỉ lệ pixel sáng − nền |  | 0.28 | 0.28 | 0.58 [0.41–0.69] | 58/327 · 59/590 | không tách |
| Độ màu C* − nền |  | 3.18 | 2.52 | 0.43 [0.35–0.51] | 26/327 · 59/590 | không tách |
| Tensor: đồng hướng coh − nền |  | 0.06 | 0.05 | 0.48 [0.41–0.56] | 31/327 · 59/590 | không tách |

**ABRASION** — vết good 858 · anomaly 320 · 10 video

| Chỉ tiêu | Đơn vị | Ngưỡng chấp nhận (p90 ảnh good) | Vết good p95 | AUC anomaly ↔ good [KTC video] | Bắt anomaly / nhầm good | Đánh giá |
|---|---|---|---|---|---|---|
| Bề rộng vết dày nhất p90 | sợi | 0.48 | 0.66 | 0.46 [0.33–0.56] | 24/327 · 59/590 | không tách |
| Bề rộng trung vị | sợi | 0.25 | 0.30 | 0.44 [0.31–0.54] | 14/327 · 59/590 | không tách |
| Diện tích vết | sợi² | 2.53 | 4.47 | 0.45 [0.33–0.55] | 17/327 · 59/590 | không tách |
| Chiều dài vết | sợi | 19.03 | 25.38 | 0.45 [0.34–0.54] | 23/327 · 59/590 | không tách |
| Tối hơn vành (ΔL*) | L* | 15.20 | 23.03 | 0.49 [0.43–0.54] | 36/327 · 59/590 | không tách |
| Sáng hơn vành (ΔL*) | L* | 14.49 | 17.25 | 0.43 [0.32–0.52] | 16/327 · 59/590 | không tách |
| Tối nhất (−ΔL* p10) | L* | 23.29 | 31.04 | 0.49 [0.44–0.54] | 39/327 · 59/590 | không tách |
| Sáng nhất (ΔL* p90) | L* | 16.29 | 21.96 | 0.44 [0.34–0.53] | 19/327 · 59/590 | không tách |
| Độ nhám (Laplace) − nền |  | 11.57 | 14.97 | 0.46 [0.37–0.54] | 35/327 · 59/590 | không tách |
| Năng lượng cạnh − nền |  | 150.98 | 195.41 | 0.47 [0.37–0.55] | 36/327 · 59/590 | không tách |
| Tỉ lệ pixel sáng − nền |  | 0.26 | 0.46 | 0.48 [0.38–0.55] | 29/327 · 59/590 | không tách |
| Độ màu C* − nền |  | 1.33 | 1.91 | 0.46 [0.38–0.54] | 16/327 · 59/590 | không tách |
| Tensor: đồng hướng coh − nền |  | 0.03 | 0.04 | 0.45 [0.39–0.51] | 26/327 · 59/590 | không tách |

**DEPOSIT** — vết good 243 · anomaly 643 · 10 video

| Chỉ tiêu | Đơn vị | Ngưỡng chấp nhận (p90 ảnh good) | Vết good p95 | AUC anomaly ↔ good [KTC video] | Bắt anomaly / nhầm good | Đánh giá |
|---|---|---|---|---|---|---|
| Bề rộng vết dày nhất p90 | sợi | 0.25 | 0.67 | 0.74 [0.68–0.80] | 164/327 · 59/590 | **dùng được (≥ 0,70)** |
| Bề rộng trung vị | sợi | 0.16 | 0.29 | 0.73 [0.66–0.78] | 127/327 · 58/590 | **dùng được (≥ 0,70)** |
| Diện tích vết | sợi² | 0.57 | 4.16 | 0.74 [0.68–0.79] | 161/327 · 59/590 | **dùng được (≥ 0,70)** |
| Chiều dài vết | sợi | 4.23 | 24.97 | 0.74 [0.68–0.79] | 155/327 · 59/590 | **dùng được (≥ 0,70)** |
| Tối hơn vành (ΔL*) | L* | 12.72 | 29.31 | 0.74 [0.66–0.79] | 153/327 · 59/590 | **dùng được (≥ 0,70)** |
| Sáng hơn vành (ΔL*) | L* | 0.00 | 12.38 | 0.55 [0.52–0.61] | 60/327 · 44/590 | không tách |
| Tối nhất (−ΔL* p10) | L* | 12.18 | 33.27 | 0.74 [0.65–0.78] | 155/327 · 59/590 | **dùng được (≥ 0,70)** |
| Sáng nhất (ΔL* p90) | L* | 0.00 | 11.69 | 0.59 [0.55–0.65] | 89/327 · 50/590 | không tách |
| Độ nhám (Laplace) − nền |  | 6.49 | 13.99 | 0.73 [0.67–0.76] | 126/327 · 59/590 | **dùng được (≥ 0,70)** |
| Năng lượng cạnh − nền |  | 84.03 | 180.69 | 0.73 [0.67–0.77] | 135/327 · 59/590 | **dùng được (≥ 0,70)** |
| Tỉ lệ pixel sáng − nền |  | 0.00 | 0.10 | 0.60 [0.56–0.64] | 86/327 · 31/590 | yếu (0,60–0,70) |
| Độ màu C* − nền |  | 0.37 | 3.11 | 0.64 [0.61–0.68] | 103/327 · 59/590 | yếu (0,60–0,70) |
| Tensor: đồng hướng coh − nền |  | 0.02 | 0.15 | 0.61 [0.57–0.67] | 78/327 · 59/590 | yếu (0,60–0,70) |

## 7. Bảng ngưỡng phân loại cuối + áp thử (Andy Tin #2130)
Script [`ap_chuan_v02.py`](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/ap_chuan_v02.py) → `runs/ALN-EXP-140/ap_chuan_v02.json` · đo lại lô 1 / 2 đủ đặc tính (`vet_X113V1/2.json`) · 0 USD.

**Áp thử luật CỠ (chuẩn v0.2 tạm: scratch rộng ≥ 0,33 · abrasion rộng > 0,43 / tổng > 4 · deposit > 0,57 sợi²):**
| Tập | Kết quả |
|---|---|
| 917 ảnh theo thư mục khách | ảnh có lỗi: anomaly 209 / 327 (64 %) · good 253 / 590 (43 %) — tách yếu |
| Lô 2 (Andy chấm theo chuẩn khách, 118 box) | khớp 80 / 118 · **box Andy giữ: luật chỉ bắt 5 / 32 (16 %)** |
| Lô 1 (chuẩn vết cũ, 115 box) | khớp 17 / 115 (Andy lô 1 giữ cả vết nhỏ) |
→ Luật cỡ KHÔNG khớp quyết định của Andy.

**Chỉ tiêu nào khớp Andy giữ ↔ bỏ (mức box, AUC):** lô 2 — **năng lượng cạnh 0,85** · **độ nhám 0,82** · tối nhất 0,76 · tỉ lệ pixel tối 0,74 · cỡ (rộng / diện tích / dài) không nằm trong nhóm đầu. Lô 1 — lệch hướng 0,86 · cạnh 0,70 · nhám 0,70 · box bỏ lại TO hơn (vết giả: bóng / mép).
| Luật (ngưỡng chọn trên lô 2) | Lô 2: giữ bắt / bỏ nhầm / khớp | Áp lô 1: giữ bắt / bỏ nhầm |
|---|---|---|
| **cạnh − nền ≥ 88** | **28 / 32 · 23 / 86 · 91 / 118 (77 %)** | 48 / 95 · 4 / 20 |
| nhám − nền ≥ 7,7 | 23 / 32 · 18 / 86 · 91 / 118 | 45 / 95 · 4 / 20 |
| cạnh ≥ 120 hoặc nhám ≥ 10 | 21 / 32 · 13 / 86 · 94 / 118 | 43 / 95 · 4 / 20 |
Mức ảnh theo thư mục khách (917): cạnh / nhám AUC 0,53 — thư mục khách (nhãn cả ảnh) không phản ánh được box.

**Bảng ngưỡng phân loại cuối (đề xuất, chờ Andy):**
| Bước | Luật | Số | Bằng chứng |
|---|---|---|---|
| 1 · là lỗi? (mọi lớp) | vết có **cạnh sắc / kết cấu bị phá** | năng lượng cạnh − nền ≥ 88 (hoặc nhám − nền ≥ 7,7) | Andy lô 2: AUC 0,85, khớp 77 % (ngưỡng chọn trên chính lô này → lạc quan) |
| 1 · deposit thêm | vết tối đủ to | diện tích > 0,57 sợi² | 917 ảnh AUC 0,74 |
| 1 · mắt thấy | tương phản | ≥ 0,30 | T2-S15 |
| 2 · lớp gì? | ánh sáng nhận lớp | sáng / xơ → abrasion · tối / gọn → deposit · vạch mảnh liên tục → scratch | v0.5 + mốc Andy |
| 3 · box | trọn một vết liên tục | — | EXP-113 §6C |
Cỡ scratch (0,33) / abrasion (0,43) chuyển thành **thông tin phụ**, không là luật chính. Giới hạn: 1 lô 118 box, 1 người; cần kiểm trên Gold `_14` (G7) trước khi dùng ẩn box.

## 8. Báo cáo chi tiết: áp thử chuẩn QĐ 372 trên Stage 0 lô 2 (Andy Tin #2246 — tổng hợp lại, số kiểm lại 17/11 phiên 60, 0 USD)
**Nguồn số:** `runs/ALN-EXP-140/vet_X113V2.json` (đo vết) × `runs/ALN-EXP-113/verify_v2/verify_ket_qua.json` (Andy giữ / bỏ từng box) · `ap_chuan_v02.json` · nhật ký Andy chấm hình [SES-58](../../sessions/2026-11/ALN-SES-20261117-58.md) Tin #2127–#2155 · code `ap_chuan_v02.py` · `ve_ap_chuan.py` · `vung_abrasion.py`.

### 8.1. Thử nghiệm là gì
- **Câu hỏi:** luật nào trên số đo đặc tính khớp với quyết định Andy "giữ (là lỗi) / bỏ (chấp nhận)" từng box?
- **Dữ liệu:** Stage 0 **lô 2** = 20 ảnh LineVue mới (X113V2) · nháp B 125 box · Andy đã chấm **118 box** theo **chuẩn khách** (giữ 32 · bỏ 86). Kiểm phụ: lô 1 (20 ảnh, 115 box, chuẩn vết cũ) · 917 ảnh (thư mục khách, mức ảnh).
- **Chuỗi chạy:** nháp B (RF-DETR · top 7) → SAM 3 tách vết trong box → đo đặc tính Sổ V3 (vết − vành 1 sợi) → bộ gọi lớp v0.5 → luật "là lỗi" → hình máy detect → **Andy chấm hình**.
- **Không phải thử nghiệm độc lập:** ngưỡng được **chọn và chấm trên cùng lô 2** → số lạc quan.

### 8.2. Các vòng thử (17/11, phiên 58)
| Vòng | Luật | Kết quả | Andy |
|---|---|---|---|
| 1 | luật **CỠ** (QĐ 369: scratch rộng ≥ 0,33 · abrasion > 0,43 · deposit > 0,57 sợi²) | lô 2 khớp 80 / 118 nhưng **chỉ bắt 5 / 32 box Andy giữ** | — loại |
| 2 | chọn chỉ tiêu theo AUC box lô 2 → **cạnh − vành ≥ 88** | khớp 91 / 118 (77 %) | xem hình 4 nhóm |
| 3 | thêm luật "vết sáng → ABRASION" | sửa mục 2 / 5 / 6 / 7 nhưng **biến scratch tốt thành abrasion** | "sai nặng" (Tin #2148) → bỏ |
| v3 | giữ luật **chặn**: abrasion tối → DEPOSIT · nhỏ / không sáng → SCRATCH | scratch ~70 % · deposit ~60 % · abrasion 0 % | "tạm chấp nhận" (Tin #2150) |
| — | thêm góc lệch ≥ 3° | lô 2 bỏ nhầm 23 → 7 nhưng giữ bắt 27 → 18 / 32 | không dùng |
| v4 | **abrasion theo VÙNG** (mật độ pixel sáng 3 × 3 sợi ≥ 0,13, ≥ 2 sợi²) | 11 vùng: bắt mục 1 / 3 / 4 · ~8 vùng sai (ảnh good, mép cáp) | "nhạy quá" (Tin #2153) |
| **v5** | v4 + bỏ vùng sáng chung (> +5 L*) + bỏ sát mép (≤ 0,15 sợi); tensor thử, **không tách** (coh 0,91–0,95 cả đúng lẫn sai) | còn 1 vùng (đúng), mất 1 vùng đúng | **"tạm chấp nhận ngưỡng này khoá lại"** (Tin #2155) → **QĐ 372** |

### 8.3. Kết quả luật khoá (cạnh ≥ 88) trên 118 box lô 2
| | Máy: lỗi (≥ 88) | Máy: dưới ngưỡng |
|---|---|---|
| **Andy giữ (lỗi) — 32** | **27** (bắt) | 5 (sót) |
| **Andy bỏ (chấp nhận) — 86** | 23 (nhầm) | **63** (bỏ đúng) |
Khớp **90 / 118 = 76 %** · bắt 84 % · nhầm 27 % · hình [lo2_nguong_moi_4_nhom.jpg](figs/lo2_nguong_moi_4_nhom.jpg).
⚠️ **Mức đoán bừa = 73 %** (86 / 118 box là "bỏ" → luật "gọi tất cả không lỗi" đã khớp 73 %) → "khớp 76–77 %" chỉ hơn ~4 điểm; đọc **bắt 84 % / nhầm 27 %** thay vì "khớp" (Andy Tin #2249). Với người: 20 ảnh → 50 box máy gọi lỗi · xoá 23 · vẽ thêm 5.

| Theo lớp (lớp sau Andy) | giữ: bắt / sót | bỏ: nhầm / bỏ đúng |
|---|---|---|
| LONG_SCRATCH | 18 / 3 | 12 / 39 |
| DEPOSIT | 7 / 2 | 4 / 3 |
| ABRASION (box vạch) | 2 / 0 | 7 / 21 — vì vậy QĐ 372 không vẽ box abrasion vạch, lấy abrasion theo **vùng** |

| Theo thư mục khách | giữ: bắt / sót | bỏ: nhầm / bỏ đúng |
|---|---|---|
| ảnh good | 9 / 2 | **21** / 58 — phần lớn box nhầm nằm trong ảnh good |
| ảnh anomaly | 18 / 3 | 2 / 5 |

- **Tên lớp** (kiểm trên lô 1, 94 box Andy có lớp): bộ gọi lớp trang 67 / 94 · v0.5 65 / 94 (~70 %).
- **Abrasion vùng (v5):** 1 / 2 vùng đúng · 0 / 6 vùng sai — n quá nhỏ.
- **Áp lô 1** (chuẩn cũ): giữ bắt 48 / 95 · bỏ nhầm 4 / 20.
- **Áp 917 ảnh** (mức ảnh, Tin #2228 / RPT-052): ~3 box / ảnh vượt 88 ở **mọi** ảnh (good 46 % box · anomaly 51 %) → không tách ảnh good ↔ anomaly.

### 8.4. Đánh giá
1. **Mức box:** luật cạnh ≥ 88 khớp Andy 76 % trên lô 2 — tốt nhất trong các luật đã thử, nhưng **lạc quan** (chọn + chấm cùng lô, 1 người, 20 ảnh).
2. **Nhầm chủ yếu ở ảnh good** (21 / 23) — vết cạnh sắc mà khách chấp nhận.
3. **Abrasion vạch không dùng được**; abrasion vùng mới thử trên 2 vùng đúng.
4. **Chưa có đánh giá trên ảnh mới** với đủ chuỗi QĐ 372 → T52 (Stage 0 lượt 3, ≥ 8 video, README Andy duyệt).