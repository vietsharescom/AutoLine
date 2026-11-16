# ALN-EXP-137 — Báo cáo thử nghiệm: bộ gọi lớp MÁY (DINOv2 + 17 chỉ tiêu) trên 7 lớp Hydro, so với GPT
ID: ALN-EXP-137-BC | Version: v1.1 | Status: DONE — v1.1 ĐẠT · v1.2: cáp lạ CHUYỂN MỘT PHẦN · khe BENT MỘT PHẦN · luật ô 17 chưa được chọn (EXPLORATORY) | Date: 2026-11-15 (chạy 16/11 UTC)
Owner: Andy Phan | Author: Claude | Kế hoạch: [README EXP-137 v1.0 APPROVED (QĐ 347)](README.md) · TASK v0.2 **T32c** · lưu đồ v1.6 ô 17
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (Hydro ALN-DS-002 · sheet 11 dòng mới `exp137_may_c3_hydro`) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (17 chỉ tiêu theo công thức DT05 / DT06)
**0 USD** · GPU RTX 2060 · lượt chạy `20261116t034222z-3d33d3` · script [goi_lop_may.py](goi_lop_may.py) · hình [ve_hinh.py](ve_hinh.py)

---

## 1. Tóm tắt
| Câu hỏi | Kết quả | Nhận định |
|---|---|---|
| **Q1** Máy gọi đúng 7 lớp Hydro tới đâu (vết chưa học) | **C3 macro-F1 0,744** [KTC theo cụm 0,67 – 0,81] | **ĐẠT** tiêu chí ghi trước (≥ 0,70) |
| **Q2** Máy hơn GPT M1 ở lớp nào | C3 − M1 = **+0,18** macro-F1 [0,09 – 0,27]. Hơn rõ ở **CRUSHED** (18 so với 10 / 29, p = 0,02) | máy hơn GPT ở 6 / 7 lớp; GPT chỉ hơn ở SCRATCH (22 so với 19 / 24, không có ý nghĩa thống kê) |
| **Q3** DINOv2 hay chỉ tiêu đo gánh | C1 DINOv2 0,738 · C2 chỉ tiêu 0,579 · C3 0,744 | **DINOv2 gánh chính**; chỉ tiêu đo thêm ít (+0,006), giúp CRUSHED và SCRATCH |
| Lớp gợi ý mạnh (recall ≥ 0,80, Wilson ≥ 0,65) | **SPACED · BROKEN · WELDED** | có thể đề xuất PREFILL thử cho 3 lớp này |
| Lớp vẫn yếu | **BENT 5 / 15 (33 %)** — 7 / 15 bị gọi SPACED | máy và GPT đều nhầm BENT ↔ SPACED |

## 2. Dữ liệu và cách làm
- **236 vết chuyên gia Hydro**, 7 lớp: SPACED 81 · DEPOSIT 39 · BROKEN 31 · CRUSHED 29 · SCRATCH 24 · WELDED 17 · BENT 15. Đúng các vết GPT M1 đã gọi ở EXP-017 → so ghép cặp từng vết.
- Mỗi vết ≤ 4 khung (941 bản ghi). Đặc trưng lấy trung bình (DINOv2) / trung vị (chỉ tiêu) theo vết.
- **C1** = logistic trên embedding DINOv2-small (cắt box + lề 0,5 sợi, như EXP-118). **C2** = logistic trên 17 chỉ tiêu z (so nền cùng video) + 3 cỡ box theo sợi. **C3** = cả hai.
- **Chia 5 fold khoá của EXP-017** (114 cụm khung liền nhau, cụm không tách học / thử). Chuẩn hoá trong fold học.
- Số đo dùng **vùng lõi box, không dùng mask seg** — giống khách mới chỉ có box.
- Lệch so README §3 ý 4: **không chạy C3-gộp** (Hydro + LineVue). Lý do: số đo LineVue trong `do.json` gắn nhãn nhóm Andy v2 (cũ); muốn gộp phải đọc nhãn v5 qua registry và ghép lại từng box — để lượt sau nếu cần (CA-052).

## 3. Kết quả

### 3.1 Recall theo lớp
![Hình 1 — recall theo lớp: GPT M1 · C1 · C2 · C3](figs/H1_recall_theo_lop.png)
*Hình 1. Đường đỏ = 0,80. GPT M1 = EXP-017 (chọn 1 / 7 lớp + class card, 3 lượt, đa số).*

| Lớp (n) | GPT M1 | C1 DINOv2 | C2 chỉ tiêu | **C3 cả hai** | C3 precision | Wilson C3 |
|---|---|---|---|---|---|---|
| SPACED (81) | 0,84 | 0,94 | 0,80 | **0,94** | 0,89 | 0,86 – 0,97 |
| DEPOSIT (39) | 0,59 | 0,85 | 0,41 | **0,80** | 0,89 | 0,65 – 0,89 |
| BROKEN (31) | 0,58 | 0,87 | 0,74 | **0,84** | 0,79 | 0,67 – 0,93 |
| CRUSHED (29) | 0,34 | 0,52 | 0,59 | **0,62** | 0,72 | 0,44 – 0,77 |
| SCRATCH (24) | **0,92** | 0,71 | 0,58 | 0,79 | 0,73 | 0,60 – 0,91 |
| WELDED (17) | 0,65 | 0,88 | 0,71 | **0,88** | 0,88 | 0,66 – 0,97 |
| BENT (15) | 0,13 | 0,40 | 0,33 | 0,33 | 0,33 | 0,15 – 0,58 |
| **macro-F1** | 0,567 | 0,738 | 0,579 | **0,744** | | |

### 3.2 macro-F1 và khoảng tin cậy
![Hình 2 — macro-F1 với KTC 95 % theo cụm](figs/H2_macro_f1_ktc.png)
*Hình 2. KTC bootstrap 2.000 lần theo 114 cụm. KTC của C3 (0,67 – 0,81) và GPT M1 (0,48 – 0,63) không chồng nhau.*

### 3.3 Máy ↔ GPT M1 từng lớp (cùng vết, McNemar)
| Lớp | Máy C3 đúng | GPT M1 đúng | Chênh recall | p |
|---|---|---|---|---|
| SPACED | 76 / 81 | 68 / 81 | +0,10 | 0,04 |
| DEPOSIT | 31 / 39 | 23 / 39 | +0,21 | 0,10 |
| BROKEN | 26 / 31 | 18 / 31 | +0,26 | 0,06 |
| **CRUSHED** | **18 / 29** | 10 / 29 | **+0,28** | **0,02** |
| SCRATCH | 19 / 24 | 22 / 24 | −0,13 | 0,38 |
| WELDED | 15 / 17 | 11 / 17 | +0,24 | 0,22 |
| BENT | 5 / 15 | 2 / 15 | +0,20 | 0,45 |

### 3.4 Ma trận nhầm
![Hình 3 — ma trận nhầm GPT M1 và máy C3](figs/H3_ma_tran_nham.png)
*Hình 3. Hàng = chuyên gia Hydro, cột = gọi.*

- Cặp nhầm lớn nhất của máy: **BENT → SPACED 7 / 15**. GPT M1 cũng nhầm cặp này (6 / 15).
- CRUSHED của máy rải ra nhiều lớp (SCRATCH 3 · BENT 2 · BROKEN 2 · DEPOSIT 2), không dồn về một lớp như GPT (GPT: CRUSHED → SCRATCH 8).

### 3.5 Vì sao BENT bị gọi SPACED
![Hình 4 — BENT bị gọi SPACED (hàng trên) so với SPACED thật (hàng dưới)](figs/H4_bent_vs_spaced.png)
*Hình 4. Hàng trên: 3 vết chuyên gia ghi BENT mà máy gọi SPACED. Hàng dưới: SPACED thật. Cả hai đều là khe tối dọc sợi; BENT khác ở chỗ sợi lệch / gập tại khe (khe hình thang), chi tiết nhỏ so với cỡ box.*

### 3.6 Vết đã xem ↔ chưa xem
95 vết đã được xem khi đặt luật EXP-017. macro-F1 C3: đã xem 0,80 · **chưa xem 0,68**; GPT M1: 0,58 · 0,55. Trên vết chưa xem máy vẫn hơn GPT, nhưng số máy thật sự nên đọc là **khoảng 0,68 – 0,74**.

## 4. Nhận định
1. **Máy gọi lớp tốt hơn GPT trên Hydro** (+0,18 macro-F1, KTC không chồng), 0 USD, chạy dưới 1 phút sau khi có embedding. Với Hydro, đường chính để gọi lớp nên là máy, không phải GPT.
2. **DINOv2 là phần chính.** 17 chỉ tiêu đo một mình chỉ 0,58 (≈ GPT), thêm vào DINOv2 chỉ +0,006. Chỉ tiêu đo vẫn có ích ở chỗ khác: giải thích cho người (Feature Card), và giúp CRUSHED.
3. **Mỗi bên mạnh một chỗ:** GPT tốt nhất ở SCRATCH (92 %), máy tốt ở 6 lớp còn lại. Cùng kết luận với EXP-134 §10.4c trên LineVue → **ô 17 Decision Policy nên chọn nguồn theo lớp**.
4. **BENT vẫn là điểm mù chung** (máy 33 %, GPT 13 %). Cần tín hiệu riêng: hình dạng khe (hình thang ↔ song song) hoặc góc lệch sợi tại khe (Sổ đặc tính: bent lệch ≈ 3°, broken ≈ 13°, EXP-070 AUC 0,92). Chỉ có 15 vết → muốn chắc phải thêm mẫu.
5. **So với LineVue (EXP-118):** cùng cách làm, LineVue 3 lớp chỉ đạt 0,677 (abrasion 0,49). Hydro sạch, vết nhân tạo → dễ hơn. Số Hydro **không chuyển sang LineVue** (EXP-095: đặc tính riêng nguồn 8 / 8).

## 5. Bảng 8 lớp — nguồn tốt nhất hiện có (0 USD, tổng hợp)
| Lớp | Nguồn dữ liệu | Máy (DINOv2 + chỉ tiêu) | GPT tốt nhất | Nên dùng |
|---|---|---|---|---|
| SCRATCH | LineVue (EXP-118) · Hydro | LV 0,83 · HY 0,79 | LV 0,92 (tên tự do) · HY 0,92 (M1) | GPT hoặc máy — cả hai tốt |
| ABRASION | LineVue | 0,52 | 0,59 (EXP-134 B) | chưa đủ — người chọn |
| DEPOSIT | LineVue · Hydro | LV 0,69 · HY 0,80 | LV 0,20 · HY 0,59 | **máy** |
| SPACED | Hydro | **0,94** | 0,84 | **máy** |
| BROKEN | Hydro | **0,84** | 0,58 | **máy** |
| WELDED | Hydro | **0,88** | 0,65 | **máy** |
| CRUSHED | Hydro | 0,62 | 0,34 | máy, nhưng người xác nhận |
| BENT | Hydro | 0,33 | 0,13 | **người** (chưa nguồn nào đủ) |
*Recall. LineVue = nhãn Andy v5; Hydro = chuyên gia. Hydro là mẫu tham chiếu (QĐ 324), không phải nghiệm thu khách.*

## 6. Giới hạn
- 1 nguồn Hydro, 3 cáp, vết nhân tạo. Kết luận **EXPLORATORY**.
- Lớp nhỏ (BENT 15 · WELDED 17) → KTC rộng.
- Fold khoá của EXP-017 chia theo cụm khung, **không** chia theo cáp. Chưa đo "học cáp 1–2, thử cáp 3" (gần với khách mới hơn).
- Đáp án là chuyên gia Hydro; trên Hydro không có lớp ABRASION.

## 7. Đề xuất (chờ Andy)
1. **Ô 17 Decision Policy chọn nguồn theo lớp** theo bảng §5 — ghi vào kế hoạch (RPT-046 / TASK) khi Andy đồng ý.
2. **Kiểm khó hơn, 0 USD:** chạy lại C3 với chia **bỏ-1-cáp** để xem máy giữ được bao nhiêu khi gặp cáp mới.
3. **BENT:** thêm chỉ tiêu hình dạng khe / góc lệch tại khe vào C3 (đã có trong Sổ đặc tính) — 0 USD.
4. GPT (EXP-134 §12 prompt v2.1 · EXP-136) **để sau** — với Hydro, máy đã hơn GPT; GPT chỉ cần cho SCRATCH / ABRASION LineVue.

## 8. Phần v1.2 — cáp lạ · hình dạng khe BENT · luật ô 17 (QĐ 348, Andy Tin #1848)
Lượt `20261116t040424z-8e39df` (đo bù khe 80 vết, 240 việc, 0 lỗi) + `20261116t040849z-2b4f47` ([v12.py](v12.py) → `runs/ALN-EXP-137/v12.json`). 0 USD. Tiêu chí khoá ở README §10.6 / §11.5 / §12.6 trước khi chạy.

### 8.1 Bỏ-1-cáp: máy trên CÁP LẠ → **CHUYỂN MỘT PHẦN**
![Hình 5 — cáp quen ↔ cáp lạ ↔ GPT M1](figs/H5_cap_quen_cap_la.png)
*Hình 5. Cùng 236 vết. Cáp quen = chia cụm (§3). Cáp lạ = học 2 cáp, thử cáp còn lại, gộp 3 lượt.*

| Bộ | Cáp quen | **Cáp lạ** | Tụt |
|---|---|---|---|
| C1 DINOv2 | 0,738 | 0,567 | −0,17 |
| C2 17 chỉ tiêu | 0,579 | 0,413 | −0,17 |
| C3 cả hai | 0,744 | **0,607** [0,53–0,67] | −0,14 |
| C4 = C3 + khe | 0,741 | 0,627 [0,55–0,69] | −0,11 |
| GPT M1 | 0,567 | 0,567 (không học, không đổi) | 0 |

- C3 cáp lạ 0,607 < 0,65 và C3 − GPT M1 = [−0,05; +0,14] (chứa 0) → không đạt "CHUYỂN ĐƯỢC"; còn hơn GPT ở 5 / 7 lớp → **CHUYỂN MỘT PHẦN**.
- Tụt mạnh nhất: **WELDED 0,88 → 0,53** (thấp hơn GPT 0,65) · DEPOSIT 0,80 → 0,62 · BENT 0,33 → 0,20. Giữ tốt: SPACED 0,85 · SCRATCH 0,79 · BROKEN 0,74.
- Theo từng cáp (chỉ tham khảo, lớp nhỏ): C3 cáp 1 0,63 · cáp 2 0,54 · cáp 3 0,59.
- **Ý nghĩa:** một phần số §3 là máy "quen cáp". Gặp cáp lạ máy vẫn ngang hoặc hơn GPT, nhưng không còn hơn rõ ràng. Với khách mới thật (khác camera, khác loại cáp) số còn có thể thấp hơn → **máy cần một ít nhãn của chính khách** (Stage 1 học lại) trước khi điền sẵn các lớp tụt mạnh.
- Chỉ tiêu z (C2) tụt **ngang** DINOv2 (−0,17) — trái kỳ vọng §10.2 Q6.

### 8.2 Hình dạng khe cho BENT → **MỘT PHẦN** (không đạt 0,60)
![Hình 6 — BENT / SPACED: C3 · C4 · C5](figs/H6_bent_khe.png)
*Hình 6. Đường đỏ = ngưỡng BENT 0,60. G1–G8 đủ 236 / 236 vết (156 EXP-070 + 80 đo bù).*

| | BENT cáp quen | BENT cáp lạ | SPACED cáp quen | macro cáp quen |
|---|---|---|---|---|
| C3 | 5 / 15 (0,33) | 0,20 | 0,94 | 0,744 |
| C4 = C3 + khe (1 mô hình) | 0,40 | 0,20 | 0,96 | 0,741 → **KHÔNG** |
| C5 hai tầng (tầng 2 chỉ khe) | **0,47** | **0,40** | 0,85 (−0,09) | 0,731 → **MỘT PHẦN** |

- Thêm khe vào chung một mô hình (C4) hầu như không đổi BENT: 10 chỉ tiêu khe bị "chìm" giữa 404 chiều DINOv2.
- Hai tầng (C5) kéo BENT lên 7 / 15 nhưng làm SPACED mất 7 vết (0,94 → 0,85) — đổi chỗ nhầm, chưa tách sạch.
- EXP-071 trước đây tách SPACED ↔ BENT AUC 0,87 (chỉ trên 2 lớp, xếp hạng); khi phải gọi lớp cứng trong 7 lớp thì chưa đủ. 15 vết BENT là quá ít để học ranh giới → **BENT giữ "người chọn"**.

### 8.3 Luật ô 17 → **chưa được chọn** (đạt LineVue, không đạt Hydro)
![Hình 7 — luật ô 17 ↔ đối chứng](figs/H7_luat_o17.png)
*Hình 7. Hydro dùng dự đoán máy **cáp lạ** (giảm lạc quan so §9). Công ước tính = sai × 2 + trống × 1 + đúng × 0,2 (đơn vị tương đối, KHÔNG phải giây; r = 2 giả định — giây thật đo ở T20).*

| Luật | Hydro: đúng · sai · trống | công (r = 2) | LineVue: đúng · sai · trống | công (r = 2) |
|---|---|---|---|---|
| Không điền | 0 · 0 · 236 | 236 | 0 · 0 · 219 | 219 |
| Chỉ GPT | 154 · 79 · 3 | 192 | 168 · 51 · 0 | 136 |
| Chỉ máy | 162 · 74 · 0 | 180 | 171 · 48 · 0 | 130 |
| **Chỉ khi máy = GPT** | 113 · **11** · 112 | **157** | 143 · 15 · 61 | 120 |
| **Luật ô 17** | 157 · 56 · 23 | 166 | 168 · **21** · 30 | **106** |

- **LineVue:** luật ô 17 tốt nhất (công 106, sai 9,6 %) ✅.
- **Hydro (cáp lạ):** luật ô 17 sai 56 / 236 = 24 % > 15 % và công cao hơn "chỉ khi máy = GPT" → ❌. Lý do: trên cáp lạ máy tụt ở WELDED / DEPOSIT — đúng nhóm luật giao cho máy.
- Tiêu chí §12.6 cần đạt **cả 2 nguồn** → `o17_v1` **chưa được chọn** làm luật đầu vào T20. Luật đối chứng đứng đầu cả hai nguồn ở mức "ít sai": **chỉ điền khi máy = GPT** (sai 5 % Hydro · 7 % LineVue, đổi lại 47 % / 28 % để trống).
- Cả 4 cách điền sẵn vẫn ít công hơn **không điền** ở mọi r = 1–3.

### 8.4 Bảng "nên dùng nguồn nào" — sửa theo cáp lạ
| Lớp | Máy cáp lạ | GPT | Đề xuất mới |
|---|---|---|---|
| SPACED | 0,85 | 0,84 | máy = GPT → điền khi hai bên đồng ý |
| BROKEN | 0,74 | 0,58 | máy |
| SCRATCH | 0,79 | 0,92 | GPT |
| DEPOSIT | 0,62 (LV 0,69) | 0,59 (LV ≤ 0,20) | máy, người xác nhận |
| CRUSHED | 0,52 | 0,34 | máy, người xác nhận |
| WELDED | 0,53 | 0,65 | **không tin riêng nguồn nào** → khi đồng ý |
| BENT · ABRASION | ≤ 0,40 · 0,52 | ≤ 0,13 · 0,59 | người chọn |

## 9. Đề xuất sau v1.2 (chờ Andy)
1. **Luật đầu vào T20 = "chỉ điền khi máy = GPT"** (ít sai nhất ở cả 2 nguồn) — hoặc lai: "máy = GPT" + BROKEN / SCRATCH theo nguồn mạnh. Nếu lai → `o17_v3`, chấm lại trên dữ liệu khác (README §12.2: không sửa luật trên chính số này).
2. **Stage 1 học lại với nhãn khách** là bắt buộc trước khi máy điền sẵn một mình (cáp lạ tụt 0,14).
3. BENT: cần thêm mẫu (chỉ 15 vết) hoặc nhiều khung liên tiếp; tạm để người chọn.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-15 | §8 phần v1.2 (QĐ 348): cáp lạ 0,607 · khe BENT C5 0,47 · luật ô 17 đạt LineVue, không đạt Hydro · §9 đề xuất |
| v1.0 | 2026-11-15 | Tạo — kết quả lượt `20261116t034222z-3d33d3` |
