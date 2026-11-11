# Báo cáo thử nghiệm ALN-EXP-065 (giữa kỳ, phiên 32–33) — Đặc tính kỹ thuật bề mặt từng lớp: đo lường + lượng hoá
Phiên bản: v0.4 · Ngày: 2026-11-10 · Người viết: Claude AutoLine · Người chia nhóm / duyệt: Andy Phan
Hồ sơ gốc: [README EXP-065](README.md) v0.4 APPROVED (QĐ 212) §8.0–8.13 (phiên 33: §8.12b đo pixel v3 · §8.12c tấm kiểm ngưỡng) · thử nhỏ [EXP-066](../ALN-EXP-066_20261110_DIEM_PIXEL_CHAM_LAI_RF/README.md) (QĐ 216) · bảng chuẩn `configs/tieu_chuan_ky_thuat.yaml` → [Excel REF-018](../../docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx) (79 dòng) · tổng hợp + kế hoạch: [REF-018 v0.7 §8](../../docs/records/references/ALN-REF-018_20261109_DAC_TA_KY_THUAT_LOI_VA_TEN_LOP.md) · QĐ 212–217 · CA-040 / 041
Mức bằng chứng: **V0** = đo thật trên ảnh gốc (1 bộ / ít mẫu, chưa mẫu độc lập) · **V1** = đo lại được từ `runs/`, có người xác nhận · **V3** = giả thuyết. Chi phí 0 USD (CPU + GPU máy Andy).

## 1. Tóm tắt — đọc phần này là đủ
1. **Câu hỏi (Andy):** từng loại lỗi bề mặt LineVue (đối chiếu Hydro) có đặc tính gì **đo được bằng số**, phân biệt nhau đến đâu, ghi thành tiêu chuẩn kỹ thuật.
2. **Dữ liệu:** bộ ảnh cắt sạch 461 ảnh do **Andy chia lại nhóm** (khoá `nhom_andy_v1_20261109.csv`) · Hydro chuyên gia 3 cáp · dải cáp Qwen + SAM 3 (72 ảnh + F082 / F023) · pilot T11 23 ảnh (EXP-066, tấm kiểm). **Không dùng E3 / Q4** cho chọn ngưỡng.
3. **Quyết định:** QĐ 212 (định nghĩa abrasion) · QĐ 213 gộp gouge vào scratch · QĐ 214 tên xuất `scratch` · QĐ 215 abrasion định nghĩa bằng số đo, ~~không lớp crush LineVue~~ (sửa QĐ 218: LineVue có crush, ít, giữ lớp) · **QĐ 216** duyệt EXP-066 (thử nhỏ) · **QĐ 217 ngưỡng "thấy rõ" = tỉ lệ tương phản 0,30 (vết tối)**.
4. **Kết quả theo lớp (phiên 32, V0):** scratch tách nền 0,88–0,90 · abrasion sáng nổi + phá vân, là thang mức độ, không tách crush bằng bề mặt · deposit tách nền 0,75–0,83, mức theo độ dày / che vân H-05 (0,69–0,78) chứ không theo cỡ S1 · welded LineVue ≠ welded Hydro.
5. **Đo pixel (phiên 33, V1) — kết quả mới:**
   - **Máy bắt đúng** các vết nhỏ trên F082 (Andy xem ảnh gốc). Vết Claude từng đoán "bóng khe" là **vết thật** — dấu + trên hình đã che mất vết.
   - **Ngưỡng z ≤ −2,5 chỉ là ngưỡng BẤT THƯỜNG**, không khớp mắt: hai vết cùng z −2,8 nhưng một đậm, một nhạt.
   - **Tỉ lệ tương phản (nền − vết) / nền khớp mắt người.** Tấm kiểm 35 vết: rõ ≥ 0,30 · mờ ≤ 0,27 → **QĐ 217 chốt 0,30**.
   - **Thấy ≠ lỗi:** nhiều vết rõ không phải lỗi (bụi). Lỗi hay đi kèm **vết sáng sát bên** (cặp tối–sáng) — nhưng phải xét vết nào trong cặp là lỗi (K35: đen = bụi, sáng = abrasion).
   - **Thử nhỏ EXP-066:** điểm pixel xếp hạng box RF trúng / rác **tốt hơn điểm tin cậy RF** (AUC 0,72 vs 0,60, cả 2 seed) — **CHƯA RÕ** theo tiêu chí khoá (KTC chạm 0, 23 ảnh).
6. **Sai sót tự phát hiện:** CA-040 / 041 (phiên 32) · phiên 33: đặt dấu + đặc đè lên điểm cần nhìn (hình v2) → hình kiểm dùng khung rỗng, nhãn đặt ngoài; 19 % ứng viên tấm kiểm là bóng mép cáp → phát hiện khi tự xem trang 1, bỏ dải mép 0,25 sợi trước khi trình.
7. **Việc tiếp:** ALN-224 (vệt đen / bụi / deposit / scratch — dùng ngưỡng 0,30 + cặp tối–sáng) · ALN-228 (ngưỡng vết sáng abrasion) · ALN-225–227 (bent / crushed / spaced / broken — đặc trưng hình học đường khe). Phần nền đo dùng chung (CT-028).

## 2. Kết quả theo lớp (phiên 32 — chi tiết README §8)
| Lớp | Thước (sợi) · đặt cửa sổ | Đặc trưng (trung vị) | Tách (AUC) | Không tách | Mục |
|---|---|---|---|---|---|
| scratch (+ gouge) | cả box | ngang 0,32 · cạnh 1,77 · bóng mịn 0,004 | nền 0,88–0,90 · deposit 0,88 · welded 0,96 | gouge | §8.2–8.4 |
| abrasion | 0,76 × 2,81 · sáng nhất | sáng nổi 2,41 · bóng mịn 0,12 · vân 0,96 | nền 0,72–0,75 · scratch 0,82 | crushed HY · welded LV | §8.9–8.10 |
| deposit | 1,17 × 3,07 · tối nhất | tối −25 · bão hoà +10 · không bóng | nền 0,75–0,83 · abrasion 0,78–0,81 · scratch 0,80–0,82 | deposit HY (cùng lớp) | §8.6, §8.9 |
| deposit — mức | cả box | light / important: tối −4 / −30 · cạnh 1,14 / 0,95 | H-05 0,69–0,78 | S1 cỡ 0,55–0,60 | §8.8 |
| welded LV | 2,86 × 7,95 · chi tiết | cạnh 1,42 · nhám 1,23 · trắng xám | nền 0,88 · welded HY phá vân 0,88 | abrasion LV | §8.9 |
| vị trí ngang | mask SAM 3 | d biên: abrasion 0,54 · scratch 0,77 · welded 0,57 (39 % sát biên) | abrasion vs scratch 0,64 | — | §8.13 |

![Đặc tính nhận ra scratch — mỗi ô là AUC một đặc tính, xanh đậm = tách tốt](figs/dac_trung_scratch.png)
![gouge so với scratch — gần như không tách (cơ sở QĐ 213)](figs/gouge_vs_scratch.png)
![deposit Hydro mức light / important](figs/tam_kiem_deposit_hydro.png)
![abrasion — tấm kiểm sau sửa](figs/tam_kiem_abrasion.png)

## 3. Đo pixel — cách làm (lời thường)
Máy **không học từ nhãn**. Nó so từng điểm trên sợi cáp với **chính chỗ đó trên các sợi lành bên cạnh** (giống chụp mạch xoá nền DSA):
1. **Tìm khe giữa các sợi** theo từng hàng ảnh (khe cong theo mặt trụ — v1 dùng một góc chung nên thất bại).
2. **Đánh vị trí trên sợi:** 0 = sát khe trái · 0,5 = giữa sợi · 1 = sát khe phải.
3. **Dựng "sợi lành":** độ sáng trung vị của các điểm cùng vị trí ngang, cùng sợi, trong ±2,5 sợi dọc cáp.
4. **Trừ nền:** ảnh thật − sợi lành → chỗ lệch nhiều = **bất thường**.

| Bản | Thay đổi | Kết quả |
|---|---|---|
| v1 | khe theo một góc chung | khe cong lọt thành vết giả — không đạt |
| v2 | khe theo từng hàng + nền theo vị trí trên sợi | hết vết giả theo khe; Andy duyệt: **máy bắt đúng** |
| v3 | vùng đo theo mask SAM · che khe không lan · **thêm tỉ lệ tương phản** | 2 vết Andy duyệt vẫn giữ; vết sát ngưỡng z dễ rớt → cần ngưỡng khác z |

![Đo pixel v2 trên F082: ảnh gốc · khe · vị trí trên sợi · bản đồ z · vết máy bắt](figs/pixel/F082/v2_so_sanh.png)

## 4. Andy duyệt mắt F082 (phiên 33)
- Hình v2 đặt **dấu + đặc** lên đúng chỗ cần nhìn → che mất vết; Claude phiên 32 đoán "vết 1 = bóng khe". Andy xem **ảnh gốc màu**: cả hai chỗ (đường mảnh dưới dấu tím · vết nhỏ dưới dấu xanh) là **vết thật** → **máy bắt đúng**.
- Hình kiểm làm lại: phóng to, **khung rỗng, nhãn ngoài ảnh, không dấu +**.
- Andy: vết nhỏ "mờ và nhỏ hơn", đoán 60 % là vết thật (xước nhỏ hoặc bụi) — **so với bề mặt vật liệu thì là bất thường**. Số đo khớp thứ tự mắt: đường mảnh z −4,2 đến −6,1 · 29–99 px; vết nhỏ z −2,8 đến −3,7 · 16–20 px.

![Vết 7 (đường mảnh) và 8 (vết nhỏ) F082 — gốc màu, xám tăng tương phản, khung rỗng](figs/pixel/F082/vet_7_8_ro.png)

**Phát hiện: z không khớp độ đậm mắt thấy.** Andy: vết 5 đậm gần vết 8, vết 6 rất nhạt — nhưng z gần bằng nhau. Lý do: z = chênh **tuyệt đối** ÷ độ nhám chung; mắt thấy chênh **tương đối** so với nền xung quanh.

| Vết F082 | z | Lõi vết | Nền 2 bên | Tỉ lệ tương phản | Andy |
|---|---|---|---|---|---|
| 5 | −2,82 | 34 | 83 | **60 %** | đậm |
| 6 | −2,83 | 131 | 168 | **22 %** | nhạt |
| 7 | −4,20 | 37 | 146 | 74 % | rõ |
| 8 | −3,65 | 17 | 112 | 85 % | rõ |

![Đo pixel v3 F082 — vùng đo theo mask SAM, nhãn = số vết · tỉ lệ tương phản](figs/pixel/F082/v3_so_sanh.png)

## 5. Thử nhỏ EXP-066 — đo pixel có giúp chấm lại box RF không (QĐ 216)
- **Vì sao:** EXP-062 cho thấy RF **thấy vết nhưng xếp hạng kém**; 4 hướng trước (ngưỡng RF, luật gộp, lọc DINOv2, train lại) đều dựa điểm model và chưa đủ.
- **Cách:** pilot 23 ảnh, RF p23 out-of-fold 2 seed, 526 / 511 box điểm ≥ 0,05; điểm pixel P1 = tỉ lệ tương phản lớn nhất trong box.

| Seed | AUC điểm RF | AUC pixel P1 | AUC gộp | Δ gộp − RF | KTC 95 % video |
|---|---|---|---|---|---|
| 0 | 0,61 | **0,73** | 0,71 | +0,11 | [−0,03; +0,19] |
| 1 | 0,59 | **0,72** | 0,71 | +0,12 | [−0,05; +0,20] |

- **Kết luận: CHƯA RÕ** — đúng chiều cả 2 seed, chưa đủ chắc (23 ảnh). Không đổi vận hành.
- Trên 76 vết pilot: box RF ≥ 0,3 chỉ chạm 28–38 vết; **31–42 vết chỉ có box dưới gate 0,3 chạm**; dưới gate trúng ≈ rác (243 / 242) → **vấn đề là xếp hạng, không phải thiếu ngưỡng**.

![EXP-066 — trái: ROC (đỏ pixel, xám RF; càng lên góc trái trên càng tốt) · phải: box RF đang bị gate bỏ, xanh = trúng vết, xám = rác](../ALN-EXP-066_20261110_DIEM_PIXEL_CHAM_LAI_RF/figs/ket_qua.png)

## 6. Tấm kiểm ngưỡng "thấy rõ" (ALN-223) → QĐ 217
- **Soạn:** đo pixel v3 lấy ứng viên z ≥ 2,0 trên pilot 23 ảnh + F023 + ảnh Andy f00082426 (không E3 / Q4) → 4.629 vết tối. Tự xem trang 1 lượt đầu: **6 / 10 ô là bóng mép cáp ↔ nền** → bỏ vết cách mép mask < 0,25 sợi (878 vết, 19 %) → **35 ô** trải tương phản 0,10–0,80, chấm mù (hình không ghi số).
- **Andy chấm 2 câu riêng:** (1) rõ / mờ / không thấy · (2) lỗi / không / không chắc — **thấy ≠ lỗi**.

![Tấm kiểm trang 1 — mỗi ô: trên = ảnh gốc, dưới = khung rỗng vết máy chọn](figs/tam_kiem_223/trang_1.png)

**Kết quả:**

| | Phiếu chấm đầu | Sau Andy xem lại 5 ô lệch |
|---|---|---|
| Ngưỡng tương phản 0,30 khớp mắt | 31 / 35 | **35 / 35** |
| AUC tương phản (rõ vs mờ + không) | 0,886 | **1,00** |
| AUC \|z\| | 0,66 | 0,73 |

5 ô Andy xem lại: **K07** rõ — "biết ngay là lỗi, deposit giữa hai cáp" · **K20** rõ, không lỗi · **K27** rõ hơn K28 (K28 "nhìn kỹ mới thấy"), không lỗi · **K35** rõ — vết đen là bụi (không lỗi), vết sáng ngay cạnh là abrasion (lỗi). Andy: *"không phải andy không thấy. nhưng vì andy không so sánh các vết với nhau. và không biết ngưỡng nào là min. sau khi có số đo andy đã xác nhận lại. không cần test nữa"* → **QĐ 217: ngưỡng thấy rõ = tỉ lệ tương phản 0,30 (vết tối); z chỉ để lấy ứng viên; không làm lượt 2.**

**Lỗi hay không (trong nhóm rõ, V0 — 12 lỗi vs 7 không):** có vết sáng sát bên (≤ 0,3 sợi) AUC 0,77 — lỗi 9 / 12, không lỗi 4 / 7. Phản ví dụ **K35** → cặp tối–sáng chỉ nói "có gì đó ở đây", phải xét **vết nào trong cặp** là lỗi. Mẫu còn ít → làm tiếp ở ALN-224.

![Ghép tấm kiểm với số đo — trái: đường chấm 0,30 tách rõ / mờ · phải: trong nhóm rõ, xanh = lỗi, xám = không lỗi, tím = không chắc; trục dọc thấp = có vết sáng sát bên](figs/tam_kiem_223/ket_qua.png)

## 7. Dùng tiếp cho các lớp khác (CT-028)
| Việc | Loại lỗi | Dùng từ ALN-223 | Cần thêm |
|---|---|---|---|
| ALN-224 | bụi / mốc / deposit / scratch / thô | **ngưỡng 0,30** + cặp tối–sáng | lỗi / không lỗi; K07 deposit trong khe; K17 / K18 |
| ALN-228 | abrasion | tương phản **sáng** + phá vân | ngưỡng vết sáng (chưa kiểm) |
| ALN-225 | bent ↔ crushed | đường khe: cong / gập, bề rộng sợi tại vết | đặc trưng hình học + tấm kiểm riêng |
| ALN-226 | spaced | bề rộng khe + đáy khe tối | ngưỡng light / important |
| ALN-227 | broken | khe đứt quãng + sợi lòi ngoài mask SAM | tách với crushed / bent / spaced |

### 7.1 Dải mép cáp (bỏ) khác vùng sát khe (giữ)
```
   nền │◄ mép cáp ►│ sợi │khe│ sợi │khe│ sợi │◄ mép cáp ►│ nền
       │   (BỎ)    │     │   │     │   │     │   (BỎ)    │
                         ▲       ▲
                    vùng sát khe (GIỮ)
```
- **Dải mép cáp** = biên **ngoài** cả dây cáp giáp nền (đường viền mask SAM). Mặt trụ cong ra sau → mép khuất sáng, luôn tối hơn mặt sợi, pixel lẫn nền → máy báo vết giả. Bằng chứng: bản đầu tấm kiểm 6 / 10 ô trang 1 nằm trên đường này; nhóm tương phản 0,8–0,9 toàn là bóng mép. **Bỏ dải 0,25 sợi (≈ 17 px) dọc mép ngoài.**
- **Vùng sát khe** = **bên trong** cáp, cạnh rãnh giữa 2 sợi. Andy xác nhận vết ở đây là **thật** (vết nhỏ F082, K07 deposit giữa hai sợi) → **giữ**.

![Dải mép cáp (tím, bỏ) và vùng sát khe (giữ) trên ảnh thật — trái: ảnh gốc có chú thích; phải: viền vàng = mép mask SAM, tím = dải bỏ 0,25 sợi, đỏ = vết tối rõ ≥ 0,30, cam = vết mờ, xám đứt = vết bị bỏ vì nằm trong dải mép, xanh lá chấm = ô F141](figs/mep_cap/so_do_mep_cap.png)

### 7.2 Kiểm: dải mép có bỏ nhầm "chấm đen dọc hai biên" (C2) không?
Tình huống C2 Andy chỉ: **F141 số 1 · 2 · 3** — *"chấm đen dọc theo biên cáp như bụi dơ không thấy defect"*. F141 là ảnh Q4 (cùng ảnh F082) → **chỉ chẩn đoán vì Andy chỉ đích danh, không đặt ngưỡng**. Script [`mep_cap_c2.py`](mep_cap_c2.py) (đo pixel v3, ứng viên z ≥ 2,0, CPU, 0 USD) → `runs/ALN-EXP-065/mep_cap_c2.json`.

| | Số |
|---|---|
| Vết tối cả ảnh / bị bỏ vì dải mép | 174 / 27 |
| Ô F141 cách mép cáp | **0,72–1,58 sợi** (dải bỏ chỉ 0,25) |
| Vết tối trong ô F141 / bị bỏ vì dải mép | 47 / **0** |
| Trong ô F141: vết rõ (≥ 0,30) | 4 (còn lại mờ — khớp "bụi dơ, không thấy defect") |

**Kết luận (V0, 1 ảnh):** chấm đen 1–3 nằm cách mép ngoài **0,7–1,6 sợi**, tức trên **mép sợi ngoài cùng**, không phải trên đường mép cáp ↔ nền → dải 0,25 sợi **không bỏ nhầm**. "Biên cáp" Andy nói = sợi sát biên, khác "dải mép" máy bỏ. Cần kiểm thêm trên ảnh C2 khác khi làm ALN-224.

### 7.3 Deposit trên 354 ảnh Andy1011 (ALN-235, phiên 34) — KHÔNG ĐẠT: không chốt được đặc tính deposit khi ảnh không có vị trí
**Câu hỏi:** chốt đặc tính deposit (cỡ · màu · phá vân, có chuẩn hoá bóng T1-15) trên 354 ảnh Andy xếp thư mục Deposit.
**Cách làm** ([deposit_andy1011.py](deposit_andy1011.py), CPU, 0 USD): đo pixel v3 cả dải cáp → ảnh có bóng (T1-15) thì chuẩn hoá + đo lại + bỏ vết chạm ranh giới bóng → ảnh không có box nên **giả định deposit = vết tối rõ (≥ 0,30) LỚN NHẤT** → đo cỡ, màu Lab, coh / cạnh / nhám. Số: `runs/ALN-EXP-065/deposit_andy1011.json`. 353 / 354 ảnh đo được (1 ảnh thiếu số đo gốc); 42 ảnh có bóng.

| Kết quả | Số | Nghĩa |
|---|---|---|
| Quy tắc T2-S16 (≥ 0,014 sợi², rộng ≥ 0,07) trên CẢ ảnh | **100 %** ảnh (cả trước và sau chuẩn hoá bóng) | Mỗi ảnh có trung vị **53 vết tối rõ** (khe, mép sợi, bụi) → luật luôn đúng → **không tách được** ảnh deposit (ảnh bóng cũng 100 %, phiên 33) |
| Chuẩn hoá bóng trên 35 ảnh bóng (phần dùng) | vết rõ trung vị 83 → 79 | Bóng chỉ giải thích một phần nhỏ vết giả; phần lớn vết giả là khe / mép sợi |
| "Vết lớn nhất" có trúng deposit? (tấm kiểm 40 ô, **Claude nhìn sơ bộ — V3, chờ Andy**) | khoảng **15 / 40** trúng (thường chỉ trúng một góc mảng deposit) | Giả định sai phần lớn: máy chọn khe sợi, mép, kẹp; deposit to bị vỡ thành nhiều vết nhỏ |
| Ảnh trùng (frame liền nhau cùng vết) | 354 ảnh ≈ **100–170 vết thật** (gộp frame cách ≤ 30 → 113) · inspection_20 = 100 ảnh | Tấm kiểm hàng 4: 5 frame f00081435…636 cùng một vết; trung vị bị kéo về vài video |
| coh ≤ 0,79 (T2-S17 "nghi welded") trên vết lớn nhất | 13,9 % (dùng) · 2,8 % (để dành) | Mảng deposit xù xì lớn (f00081435…636, coh 0,23–0,53) bị T2-S17 coi là phá vân → luật welded ↔ deposit cần xét lại với deposit dạng khối thô |

![tấm kiểm](figs/deposit_andy1011/tam_kiem.png)

**Kết luận:** số đo "vết lớn nhất" **không phải đặc tính deposit** → **KHÔNG ghi vào tiêu chuẩn làm đặc tính** (trung vị 0,185 sợi² · ΔL* −34 · C* 9,2 · coh 0,98 chỉ lưu trong `runs/`). Đặc tính deposit LineVue giữ như T2-S10 / S16 (box) cho tới khi có vị trí. Ghi vào tiêu chuẩn: (1) T2-S16 không dùng được trên cả ảnh, kể cả sau chuẩn hoá bóng · (2) deposit dạng khối thô có coh thấp (T2-S17).
**Hướng mới (CT-029, chờ Andy):** máy gộp frame trùng → 1 ảnh / vết · máy gom vết tối rõ liền kề thành KHỐI (deposit to bị vỡ) và loại vết dạng khe (dài dọc sợi) · chọn khối → tấm kiểm mẫu cố định ~50 ô / lớp cho Andy xác nhận đúng chỗ (không xem hết ảnh) · nếu máy không chọn đúng chỗ ≥ 80 % → Andy chấm 1 điểm / vết trên ~100–170 vết thật (sau gộp trùng).

### 7.4 Bước máy QĐ 222 thử trên Andy1011 Deposit (ALN-238) — gộp trùng ĐẠT, tìm chỗ CHƯA ĐẠT
[deposit_khoi.py](deposit_khoi.py): gộp frame cách ≤ 30 → **353 ảnh = 113 vết thật** (trung vị 2 frame / vết; inspection_22 có 1 vết 45 frame; inspection_20 100 ảnh → 23 vết; 36 ảnh thư mục cũ = 36 vết). Gom khối: mỗi ảnh trung vị 66 vết tối rõ, bỏ 47 vết dạng vạch, còn 8 khối → khối lớn nhất. Tấm kiểm mẫu 50 ô chia đều video: [tam_kiem_50.png](figs/deposit_khoi/tam_kiem_50.png) + [tam_kiem_50.csv](figs/deposit_khoi/tam_kiem_50.csv).
**Claude nhìn sơ bộ (V3, chờ Andy chấm):** khoảng **20 / 50** khối trúng mảng deposit (thường chỉ một phần) — tốt hơn "vết lớn nhất" (~15 / 40) nhưng **xa ngưỡng 80 %**. Lý do: khe giữa sợi rộng > 0,25 sợi vẫn lọt; nhiều ảnh deposit nhỏ / mờ, không có mảng tối rõ (ô 2, 4, 13, 22, 45) — có thể Andy lướt nhanh nên lẫn ảnh không thấy deposit; ảnh màu cam (ô 25, 35) là ảnh lỗi màu camera.
**Kết luận:** luật pixel tối KHÔNG đủ để tự tìm chỗ deposit. Gộp trùng dùng được ngay (giảm 3 lần việc xem).

![tấm kiểm 50](figs/deposit_khoi/tam_kiem_50.png)

### 7.5 Kiểm bước bóng T1-15 trên Andy1011 (ALN-236) — BẮT TỐT, nhưng có lúc ăn nhầm mảng deposit → CHƯA KHOÁ
[kiem_bong.py](kiem_bong.py), tham số T1-15 giữ nguyên (không chỉnh), 763 ảnh, 0 ảnh thiếu mask. Số: `runs/ALN-EXP-065/kiem_bong.json`.

| | Số |
|---|---|
| **Bắt** — ảnh Andy xếp Shadow có cờ bóng | **369 / 389 = 94,9 %** · Big strand 97 % · Small cable 99 % · Small strand 82 % |
| theo video | _14 96 % · _47 100 % · old_video_1 99 % · old_video_3 100 % · **old_video_2 69 %** |
| **Gắn bóng** ở ảnh Andy không xếp Shadow (Deposit / Discoloration) | 42 / 374 = 11,2 % (inspection_40 8 / 14 · _04 5 / 13 · thư mục cũ 11 / 36) |
| khi có bóng | bóng phủ trung vị 28 % dải cáp · Δb* −13 (ngả xanh, như thử 10 ảnh) |

**Xem hình (Claude, V3):** [sot.png](figs/kiem_bong/sot.png) — sót 2 kiểu: (1) _14 **cả đoạn cáp trong bóng** → không có phần nắng để so · (2) old_video_2 **bóng nhạt** (Δb* ≈ 0, tối ít hơn ngưỡng 0,75). [nham.png](figs/kiem_bong/nham.png) — phần lớn là **bóng thật** trên ảnh Deposit (Andy xếp theo lỗi, không xếp bóng) — không phải lỗi máy; nhưng có ô bóng **trùm lên chính mảng deposit đen** (inspection_20 f48499, _29 f69853 / f69913) và vùng máy móc (_29 f15032) → nguy hiểm: deposit bị coi là bóng thì bị làm sáng lại / bỏ vết.
**Kết luận:** T1-15 giữ **TẠM**, chưa đưa vào `src/`. Cần sửa 2 điểm trước khi khoá: (a) vùng tối nhưng **vân sợi bị che** (deposit) không được tính là bóng — bóng giữ vân sợi liền · (b) bóng phủ cả đoạn → mốc nắng lấy theo video, không theo ảnh. Sửa xong kiểm lại cùng 763 ảnh.

## 8. Việc chờ Andy
1. K17 / K18 "lỗi (đây là khe giữa hai cáp)": khe đó **có lỗi** (như K07) hay khe bình thường?
2. Deposit: H-05 (độ dày / che vân) thay chuẩn cỡ S1? — ALN-229.
3. Welded LineVue: gộp abrasion hay giữ? F079 theo bên nào? — ALN-230 / 233.
4. Tên GPT "surface / strand abrasion" → abrasion hay scratch?
5. Sửa nhãn: 2 box băng dính (A7-006 / A8-006), box trùm kẹp / nền — ALN-233.
6. EXP-066 CHƯA RÕ: thêm ảnh không phải gold để thử lại, hay chờ xong ALN-224?

## 9. Giới hạn
Ít mẫu (deposit LV 29 · abrasion 47 · welded 36; tấm kiểm 35 vết / 25 ảnh; lỗi / không lỗi 12 vs 7) · ngưỡng 0,30 chọn trên chính tấm kiểm, khớp 35 / 35 **sau** khi Andy xem lại 5 ô lệch · chỉ vết tối (vết sáng chưa kiểm) · ảnh 2D không đo độ sâu thật (tối ≠ sâu; bụi cũng tối) · Hydro 33 px / sợi TẠM · EXP-066 23 ảnh, pilot đã dùng nhiều lần. Ngưỡng chỉ dùng gắn cờ / đưa người xem — không đổi nháp B0 (QĐ 173 / 209).

## 10. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-09 | Báo cáo giữa kỳ phiên 32 (kết quả theo lớp, đo pixel v2) |
| v0.2 | 2026-11-10 | Phiên 33: Andy duyệt mắt F082 · đo pixel v3 + tỉ lệ tương phản · EXP-066 (QĐ 216, CHƯA RÕ) · tấm kiểm ALN-223 → QĐ 217 ngưỡng 0,30 · kế hoạch dùng lại CT-028 |
| v0.4 | 2026-11-10 | Phiên 34: §7.3 deposit Andy1011 354 ảnh (ALN-235) KHÔNG ĐẠT — T2-S16 cả ảnh 100 %, vết lớn nhất trúng ~15 / 40, ảnh trùng 354 ≈ 113 vết; hướng mới CT-029 |
| v0.3 | 2026-11-10 | §7.1 sơ đồ + hình dải mép cáp vs vùng sát khe · §7.2 kiểm C2 F141: dải mép 0,25 sợi không bỏ nhầm chấm đen 1–3 (0 / 47 vết) |
