# ALN-RPT-050 — Báo cáo thử nghiệm phiên 58 + khả thi chạy Hydro và LineVue trên đặc tính kỹ thuật
ID: ALN-RPT-050 | Version: v1.0 | Ngày: 2026-11-17 | Task: **ALN-352** (TASK v0.2 · §6b0 G5 → G7) | Yêu cầu: Andy Tin #2171 / #2175
Nguồn số (chỉ phân tích lại tệp đã lưu, **0 USD, không chạy mới**): [EXP-140](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) v0.5 · [ALN-RPT-049](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/README.md) · [`configs/chuan_v02_khoa.yaml`](../../../../configs/chuan_v02_khoa.yaml) (QĐ 372) · `runs/ALN-EXP-140/hydro_kien_truc_moi.json` · `runs/ALN-EXP-140/pipeline_2_nguon.json` · [ALN-SES-20261117-58](../../sessions/2026-11/ALN-SES-20261117-58.md)
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-002 Hydro · ALN-DS-003 LineVue · CA-LV-x113 · CA-LV-m140) · đặc tả = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (`ma_tran_chuan.yaml`, annotation_spec v0.8)

---

## 0. Tóm tắt một bảng

| # | Thử nghiệm | Dữ liệu | Kết quả chính | Kết luận |
|---|---|---|---|---|
| 1 | EXP-140 v0.5: đo từng vết theo lớp | 917 ảnh LineVue (good 590 · anomaly 327) · 6.166 box | DEPOSIT tách AUC 0,74 · SCRATCH 0,58 · ABRASION 0,49 | Thư mục good / anomaly của khách cho ngưỡng **deposit**, không cho scratch / abrasion |
| 2 | Áp chuẩn: luật theo cỡ | lô 2 Andy (118 box) | bắt 5 / 32 box Andy giữ (16 %) | **Sai cách** — bỏ |
| 3 | Áp chuẩn: năng lượng cạnh | lô 2 (118 box) | cạnh − nền ≥ 88: bắt 28 / 32 · nhầm 23 / 86 · khớp 77 % (AUC 0,85) | Dùng — **QĐ 372 khoá tạm** |
| 4 | Lớp abrasion: "vết sáng → abrasion" | lô 2 (20 ảnh) | scratch đúng bị đổi hết thành abrasion (Andy Tin #2148) | **Sai cách** — bỏ |
| 5 | Abrasion theo VÙNG sáng (v5) | lô 2 (20 ảnh) | 1 / 2 vùng đúng · 0 / 6 vùng sai | Dùng tạm (n nhỏ) |
| 6 | Hydro: box chuyên gia + cạnh thô 88 | 10 khung Cable 1 · 18 box | 0 / 18 vượt | **Sai cách** (box to pha loãng + ngưỡng LineVue) — rút kết luận |
| 7 | Hydro: kiến trúc mới (chuẩn hoá → nháp B → SAM 3 → cạnh) | 10 khung · 70 box máy · 17 lỗi chuyên gia | 7 / 70 box vượt cạnh ≥ 88 | Ngưỡng cạnh **thô** của LineVue không dùng cho Hydro |
| 8 | Pipeline 2 nguồn (ô 09 → chuẩn riêng nguồn, z so nền) | 10 mẫu trộn (5 Hydro + 5 LineVue, đều có lỗi) · 71 box | hồ sơ cáp **10 / 10 đúng** · **69 / 70 box RF bị gọi là lỗi** (+ 1 vùng abrasion LineVue) | Hướng đúng (Andy: "có triển vọng"), luật hiện tại **quá nhạy** |

---

## 1. EXP-140 v0.5 — 917 ảnh LineVue (chi tiết: RPT-049 §3, §6)

![theo lop](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/nguong_theo_lop_v5.png)
*Mỗi hàng 1 lớp · xanh = vết lớn nhất / ảnh good · đỏ = ảnh anomaly · nét đứt = p90 good (ngưỡng QĐ 368).*

| Lớp | Vết good · anomaly | Chỉ tiêu tốt nhất | AUC [KTC video] | Đánh giá |
|---|---|---|---|---|
| SCRATCH | 3.216 · 1.468 | tỉ lệ pixel sáng | 0,58 [0,41–0,69] | không tách (0 / 13 chỉ tiêu) |
| ABRASION | 858 · 320 | tối hơn vành | 0,49 [0,43–0,54] | không tách (0 / 13) |
| DEPOSIT | 243 · 643 | rộng / diện tích / tối | 0,74 [0,68–0,80] | dùng được (8 / 13 chỉ tiêu ≥ 0,70); ngưỡng diện tích > 0,57 sợi² |

**Đọc:** khách chia thư mục theo **cả ảnh** (khớp mức ảnh Andy ≈ 93 %), không theo từng vết — ảnh good vẫn có vết scratch / abrasion to ngang anomaly. Deposit tách được phần lớn vì ảnh good ít có deposit.

## 2. Chuẩn LineVue v0.2 — KHOÁ TẠM (QĐ 372)

![v5](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/may_detect_lo2_v5.jpg)

| Bước | Luật | Số | Bằng chứng |
|---|---|---|---|
| 1 · tìm box | nháp B đóng băng (QĐ 311) → SAM 3 → đo vết | — | — |
| 2 · là lỗi? | năng lượng cạnh trong vết − vành 1 sợi | **≥ 88** | lô 2: AUC 0,85, khớp 77 % |
| 3 · lớp | bộ gọi lớp EXP-138 + chặn abrasion (không sáng & tối → DEPOSIT, còn lại → SCRATCH) | ΔL* ≤ −8 → DEPOSIT | lô 1: tên đúng ~70 % (94 box) |
| 4 · abrasion | VÙNG sáng (Sổ: cụm → 1 box) | mật độ ≥ 0,13 / cửa sổ 3 × 3 sợi · ≥ 2 sợi² · bỏ sáng chung > +5 L* · bỏ sát mép ≤ 0,15 sợi | 1 / 2 đúng · 0 / 6 sai |

Andy đánh giá hình lô 2: scratch ~70 % · deposit ~60 % · abrasion (vạch) 0 % → chuyển sang vùng.
⚠️ Ngưỡng 88 chọn và chấm trên **cùng** lô 2 (118 box, 1 người) → số lạc quan; chưa kiểm trên video khác.

## 3. Thử Hydro — 3 lần

| Lần | Cách | Kết quả | Vấn đề | Hình |
|---|---|---|---|---|
| A (Tin #2156–#2157) | box **chuyên gia** Hydro, đo cạnh cả box, ngưỡng thô 88 | 0 / 18 box vượt (cả deposit đen rõ) | box chuyên gia to hơn vết (T50: 68 % diện tích không phải vết) → pha loãng; không phải kiến trúc mới → **rút kết luận** (Tin #2158) | [hydro_nguong_canh.jpg](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/hydro_nguong_canh.jpg) |
| B (Tin #2159–#2164) | kiến trúc mới: FID-003 nền xám 128 → xoay dọc → sợi 34,4 → 69,3 px → nháp B → SAM 3 → cạnh vết − vành | 70 box máy / 10 khung · **7 / 70 vượt 88** · 17 lỗi chuyên gia | đầu vào đúng quy trình, nhưng vẫn dùng **ngưỡng thô của LineVue** | [hydro_kien_truc_moi.jpg](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/hydro_kien_truc_moi.jpg) |
| C (Tin #2165–#2167) | **pipeline 2 nguồn**: ô 09 nhận hồ sơ → chuẩn riêng nguồn theo Sổ V3 `ma_tran_chuan` (z so nền) | hồ sơ 10 / 10 · 69 / 70 box RF là lỗi | xem §5 | [pipeline_2_nguon.jpg](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/pipeline_2_nguon.jpg) |

![2 nguon](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/pipeline_2_nguon.jpg)

**Lần C — số theo mẫu** (`pipeline_2_nguon.json`):

| Mẫu | Nguồn thật | Ô 09 | Box | Gọi lỗi |
|---|---|---|---|---|
| 1 · 4 · 8 · 9 · 10 | Hydro | HYDRO ✓ | 35 | 34 |
| 2 · 3 · 5 · 6 · 7 | LineVue (anomaly) | LINEVUE ✓ | 36 (35 RF + 1 vùng abrasion) | 36 |

Tên lớp gán: Hydro — scratch 13 · deposit 7 · spaced 6 · welded 4 · broken 4 · LineVue — scratch 24 · deposit 11 · abrasion 1. z vết trung vị 7,2 (khoảng −12,7 … 31,0) so với mốc 0,5–1,2.

## 4. Cách làm sai + bài học

| # | Sai | Biểu hiện | Nguyên nhân | Bài học (áp từ nay) |
|---|---|---|---|---|
| S1 | **Luật theo CỠ** (scratch rộng ≥ 0,33 · abrasion > 0,43 · deposit > 0,57) | lô 2 bắt 5 / 32 box Andy giữ | lấy cỡ từ thư mục khách (mức ảnh), trong khi Andy quyết theo **độ sắc / phá vân** của vết | thử luật trên quyết định Andy mức box trước khi đề xuất; cỡ chỉ còn là thông tin phụ |
| S2 | **"Vết sáng → ABRASION"** | mọi scratch tốt đổi thành abrasion (Tin #2148) | scratch LineVue cũng sáng; box máy là **vạch** nằm trong vùng mài mòn, không phủ vùng | abrasion là **vùng** (Sổ: cụm → 1 box) — không gán lớp abrasion cho vạch; đổi luật lớp phải kiểm trên lô có tên Andy (lô 1, 94 box) trước khi đưa hình |
| S3 | **Cạnh thô 88 cho Hydro** | 0 / 18 rồi 7 / 70 | Hydro khác độ phân giải (34 vs 69 px / sợi), ánh sáng, nền; Sổ V3 **đã có** chỉ tiêu + mốc riêng từng nguồn | **tra Sổ V3 trước khi đặt luật** (Tin #2149 / #2165) — luật Claude tự rút trong ngày ≠ chuẩn |
| S4 | Kết luận từ box chuyên gia Hydro | "ngưỡng không dùng cho Hydro" | box chuyên gia ≠ vết pixel; không qua kiến trúc mới | kết luận về kiến trúc phải đo **trên kiến trúc** (chuẩn hoá → nháp B → SAM 3) |
| S5 | z so nền **cùng ảnh** | 69 / 70 box vượt | nền 40 ô cùng ảnh → MAD hẹp; Sổ dùng nền **cùng video** | làm đúng định nghĩa đơn vị trong Sổ (`don_vi: z_mad_video`) |

---

## 5. Phân tích khả thi: một pipeline chạy cả Hydro + LineVue trên đặc tính kỹ thuật

### 5.1 Ba khâu và tình trạng

| Khâu | Cần gì | Đã có (bằng chứng) | Khả thi |
|---|---|---|---|
| **Ô 09 hồ sơ cáp** | nhận nguồn từ **pixel** (không đọc tên tệp) → chọn chuẩn hoá + chuẩn | luật tỉ lệ nền xanh ≥ 0,25: **10 / 10** (n = 10) | **Cao** cho 2 nguồn hiện có (khác nền rõ); chưa kiểm toàn bộ kho; nguồn thứ 3 (video / khách mới) chưa có luật |
| **Chuẩn hoá theo nguồn** | cắt dải cáp · xoay dọc · sợi → 69,3 px · nền | Hydro FID-003 (4.798 PASS, kiểm sha) · LineVue mask dải lô (Qwen + SAM 3) | **Cao** — chạy được 10 / 10 |
| **Chuẩn riêng nguồn (luật "là lỗi")** | mốc theo nguồn × lớp | Sổ V3 `ma_tran_chuan` (lớp có chỉ tiêu `tach_nen`): LineVue 2 lớp (scratch cạnh AUC 0,95 · deposit coh 0,85) · Hydro 7 lớp (AUC 0,83–1,00) | **Thấp lúc này** — xem 5.2 |

### 5.2 Vì sao luật hiện tại gọi gần hết là lỗi (3 nguyên nhân, kiểm từ code + Sổ)

1. **Mốc Sổ tách VẾT khỏi NỀN, không tách LỖI khỏi CHẤP NHẬN.** Mốc = p90 của nền (`nen_p10_50_90`), tức là "khác nền thì vượt". Mọi vết thật đều khác nền → vượt. Sổ chưa có mốc chấp nhận kiểu QĐ 368 (p90 vết lớn nhất / ảnh good).
2. **Nhiều lớp = nhiều cơ hội vượt.** Luật: lỗi khi **≥ 1 lớp** của nguồn vượt mốc của nó. Mỗi mốc để lọt 10 % nền; ước tính lý thuyết (chỉ tiêu độc lập): Hydro 7 lớp → khoảng 1 − 0,9⁷ ≈ **52 %** ô nền vẫn bị gọi lỗi · LineVue 2 lớp ≈ 19 %. Đây là ước tính, chưa đo.
3. **Nền cùng ảnh, không cùng video** (S5) → MAD hẹp → z phóng to (trung vị 7,2).

Thêm: 10 mẫu **đều có lỗi** (LineVue lấy từ anomaly), RF ép top 7 box / ảnh → **chưa đo được nhầm** trên ảnh good / khung sạch.

### 5.3 Điều kiện cần để chạy được

| # | Điều kiện | Có chưa |
|---|---|---|
| C1 | Ô 09 đúng trên **toàn bộ kho** (Hydro 4.798 + LineVue 2.241), đo bằng pixel | chưa — kiểm rẻ (CPU, 0 USD) |
| C2 | **Nền theo video** cho mỗi video (trung vị + MAD từng đặc tính) đúng như Sổ; video mới → lấy nền từ các khung đầu | chưa — có sẵn số EXP-095 cho video cũ |
| C3 | **Mốc chấp nhận theo nguồn** (tầng 2, trên mốc "khác nền"): LineVue = QĐ 372 đổi sang z · Hydro = cần nguồn "chấp nhận" | LineVue có số thô · **Hydro không có thư mục good** — GT Hydro chỉ có lỗi |
| C4 | **Một chỉ tiêu / lớp** do Sổ chọn + lớp do bộ gọi lớp quyết, không phải "lớp nào vượt nhiều nhất" | chưa — đang lấy lớp bằng độ vượt |
| C5 | Đo **cả khung sạch / ảnh good** để có tỉ lệ nhầm | chưa |
| C6 | Tách bạch: Hydro dùng làm **định nghĩa tham chiếu + mẫu đo**, không là chuẩn lớp / Gold (QĐ 324) | ✅ giữ |

### 5.4 Rủi ro

| Rủi ro | Mức | Giảm bằng |
|---|---|---|
| Hydro không có "good" → không có ngưỡng chấp nhận; pipeline Hydro chỉ nói "khác nền" | **Cao** | dùng khung Hydro không có box chuyên gia làm "sạch" (cần kiểm GT có đủ không) hoặc Andy chọn mốc chấp nhận như LineVue (61 mốc) |
| Ngưỡng 88 của LineVue lạc quan (chọn + chấm trên cùng 118 box) | Cao | kiểm trên Gold `_14` (G7) trước khi dùng để ẩn box |
| Ô 09 chỉ dựa màu nền → video LineVue / khách mới có nền xanh sẽ nhận sai | Trung bình | thêm px / sợi + ánh sáng vào hồ sơ; nguồn lạ → "KHÔNG RÕ" → người chọn |
| Bộ gọi lớp học trên LineVue (F1 abrasion ~0,49); Hydro có 7 lớp riêng | Trung bình | lớp Hydro lấy theo Sổ, không theo bộ gọi lớp LineVue |
| Mẫu nhỏ (10 mẫu · abrasion vùng n = 2) | Trung bình | lô kiểm ≥ 40 ảnh / nguồn gồm cả good |
| Lệch khỏi đường găng (Hydro không nằm trong nghiệm thu LineVue Stage 0) | Trung bình | ALN-350 chạy **song song**, không chen G7 |

### 5.5 Việc phải làm thêm (theo thứ tự, tất cả 0 USD, GPU local)

| # | Việc | Loại | Mã |
|---|---|---|---|
| V1 | Kiểm ô 09 trên toàn kho (chỉ đọc màu nền, không model) | kiểm rẻ | ALN-350 |
| V2 | Tính nền theo video từ số EXP-095 / EXP-140 đã lưu → bảng nền / video | RPT (phân tích lại) | ALN-350 |
| V3 | Luật 2 tầng: (a) khác nền (Sổ) → (b) vượt mốc chấp nhận theo nguồn; một chỉ tiêu / lớp; lớp do bộ gọi lớp | code | ALN-350 |
| V4 | Chạy lại 2 nguồn trên lô ≥ 40 ảnh / nguồn **gồm ảnh good / khung sạch** → P / R / nhầm theo nguồn | **EXP mới — README cần Andy duyệt (QĐ 109)** | ALN-350 |
| V5 | Hydro: nguồn mốc chấp nhận (khung không box / Andy chọn mốc) | Andy quyết | mới (đề xuất) |
| V6 | Đổi QĐ 372 cạnh thô 88 → z theo video, nếu V4 đạt | QĐ mới | ALN-350 |

**Kết luận khả thi:** **Có khả thi, chưa dùng được.** Ô 09 và chuẩn hoá đã chạy đúng 10 / 10. Luật "là lỗi" hiện mới tách được vết khỏi nền, chưa tách được lỗi khỏi vết chấp nhận được. Cần thêm nền theo video và mốc chấp nhận theo nguồn (V2 + V3). Riêng Hydro còn thiếu dữ liệu "chấp nhận" (V5) → đây là chỗ khó nhất.

---

## 6. Tiến độ + việc ưu tiên tiếp (TASK v0.2 §6b0)

| Đường găng | Trạng thái |
|---|---|
| G1–G3 · Stage 0 lô 1 / lô 2 | ✅ |
| **G5 · chuẩn v0.2** | ✅ khoá tạm (QĐ 372) |
| **G7 · Gold `_14`** | ⏸ máy xong (893 box / 130 ảnh) · đo đặc tính dừng ở 50 / 130 · **chờ Andy cho dùng `_14`** (Tin #2162) |
| G8 · chấm thử cổng 1 | chờ G7 |
| G9 · nghiệm thu | chờ T45 video mới + T37 tập đo công |

**Ưu tiên tiếp (một hướng):**
1. **ALN-351 / G7** (đường găng) — cần Andy: *"dùng `_14`"* → Claude đo nốt 80 ảnh + trang verify theo chuẩn khoá → Andy verify. Đây cũng là chỗ kiểm ngưỡng 88 trên video khác (rủi ro §5.4).
2. **ALN-350** song song: V1 + V2 (phân tích lại, không cần README) → viết README EXP cho V4 → Andy duyệt.
3. Push commit `6780ac4` (chờ Andy).
