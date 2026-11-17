# ALN-EXP-140 — Ngưỡng vết theo thông số đo: máy detect + đo từng vết trên toàn bộ mẫu LineVue, so thư mục khách good ↔ anomaly
ID: ALN-EXP-140 | Version: v0.5 | Status: APPROVED — [QĐ 367](../../docs/records/source/20261117_andy_aln_qd367_duyet_exp140_v05.md) (Andy Tin #2065) · v0.4 APPROVED QĐ 365 (Andy Tin #2043) · v0.3 QĐ 364 | Date: 2026-11-17
Truy vết: SRS-KT-005 · QĐ 324 (chuẩn = đặc tả đo) · QĐ 351 B15 · QĐ 339 (dùng lại RF đã lưu) · QĐ 92 · QĐ 201 · TASK v0.2 T09 (ngưỡng nhìn thấy theo số đo) · Stage 0 lượt 1 (EXP-113 SC-20261116-28) | Bước pipeline: 8 · lưu đồ v1.7 ô 14 (đo) → 17 (luật)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-140 -- python experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet.py` | Phần nặng: `runs/ALN-EXP-140/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train) | Chỉ số chính: phân vị thông số vết trong good · tỉ lệ ảnh vượt ngưỡng
Stage: 0
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue — ảnh qua manifest, kiểm sha; thư mục `good` / `anomaly` là nhãn khách) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (LONG_SCRATCH · DEPOSIT · ABRASION: dài / rộng theo sợi)
Yêu cầu: Andy Tin #2033 *"ngưỡng long scratch do tôi đặt ra thấp quá tự làm khó cho claude và andy … so sánh 2 folder của good và anomaly có rút ra được ngưỡng các vết"* · Tin #2034 *"James đã tự phân ra 2 phần good và anomaly theo cảm tính mà không có pixel hay đo lường. theo họ good có nghĩa là đã chấp nhận và có thể một số anomaly bị lẫn vào. vậy claude cho detect phân tích toàn bộ defect từng mẫu lấy ngưỡng bằng thông số."*

## 1. Mục tiêu
Rút **ngưỡng vết bằng thông số đo** (thay ngưỡng scratch hiện quá thấp — Stage 0 lượt 1: Andy giữ 76 box trong 16 ảnh good). Nguyên tắc: thư mục **good = khách đã chấp nhận** (chia bằng mắt, có thể lẫn anomaly) → vết trong good cho biết **cỡ vết khách bỏ qua**; ngưỡng = phân vị cao của vết trong good, không lấy vết lớn nhất (vì có lẫn).
Đã tra (0 USD, `experiments/ALN-EXP-113_…/so_good_anomaly.py`): **đo trên BOX RF** thì good ≈ anomaly (AUC box ≈ 0,50; ảnh, rộng box lớn nhất 0,67) — box RF học kiểu Hydro, rộng hơn vết → phải đo **chính vết** (khối pixel), không đo box.

## 1a. Kết quả cũ đã tra (AIMS E0, QĐ 339)
| Đã có | Trả lời được gì | Thiếu gì |
|---|---|---|
| DATASET_TABLE sheet 9 (bộ nhãn) · sheet 11 (`ket_qua_cu`) — LineVue chỉ có nhãn lớp cho 345 box (exp118_cong_lop), không có nhãn mức độ / ngưỡng | lớp của 345 box | ngưỡng vết khách chấp nhận |
| ALN-282 `rf_nhap.json` (RF trên 1.408 ảnh) · `so_good_anomaly.py` (16/11) | box RF good ≈ anomaly (AUC 0,50) | đo trên vết, không trên box |
| ALN-223 / QĐ 219 ngưỡng "thấy rõ" tương phản 0,30 · EXP-081 cờ T2-S15 / S16 | vết thấy / không thấy | sai trên Stage 0 lượt 1 (19 / 22 Andy Đúng) |
| Stage 0 lượt 1 (SC-20261116-28): Andy giữ 76 box trong 16 ảnh good | ngưỡng Andy < khách | ngưỡng bằng số |
→ Dùng lại RF đã lưu; **chạy mới** chỉ phần đo vết bằng khối pixel.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu:** 1.408 ảnh đại diện (đã lọc trùng khung, `chi_muc.csv` ALN-282) của 2.241 ảnh LineVue; **loại** `inspection_14` (TG) · `inspection_09` (EF) · 20 ảnh E3 + 30 ảnh Q4 + cụm khung ± 30 (QĐ 351 / 353) → báo số còn lại theo good / anomaly / video.
**Detect:** dùng lại box RF đã lưu (`rf_nhap.json`, p23_hydro1, ALN-282 — QĐ 339, không chạy lại RF).
**Đo vết (máy, không người):** trong mỗi box, khối pixel `nen_theo_soi_v3` (EXP-065 / 138; xoay về trục dọc theo `huong_cap`) → vết = thành phần khối lớn nhất; đo **dài · rộng · diện tích (sợi, sợi²)** · **tương phản ΔL\*** · nhám; box không ra khối → "không thấy vết" (đếm riêng).
**Mốc mức ảnh (v0.2, Andy Tin #2035 / #2037):** Andy xếp ~20 ảnh / nhóm trên [`trang_chon_muc.py`](trang_chon_muc.py) (120 ảnh ngẫu nhiên seed 140: 60 anomaly + 60 good, đã loại chặn rò + ảnh Stage 0 lượt 1) vào **Lỗi NẶNG · Lỗi NHẸ · Có vết CHẤP NHẬN · SẠCH**. Ngưỡng chính = mức tách **NẶNG** khỏi (CHẤP NHẬN + SẠCH) trên thông số vết lớn nhất ảnh; NHẸ báo riêng (vùng xám). Thư mục khách chỉ dùng kiểm chéo.
**Giả thuyết đặt trước (v0.3, Andy Tin #2040 / #2041 — tranh luận trước khi đo):** 2 trục — **lớp** (là gì, Sổ) ≠ **mức** (cỡ, đo theo sợi; độ sáng chỉ để biết vết có thật). Ví dụ Andy chỉ: ![6 ảnh](figs/vi_du_andy_6_anh.jpg) (trái → phải: A041 NẶNG — một mảng deposit to ~1 sợi · G085 / G107 / G110 CHẤP NHẬN — rất nhiều vạch xước MẢNH phủ rộng · G102 SẠCH — vạch mờ · G114 CHẤP NHẬN — chuỗi chấm sáng dọc sợi). → Claude **rút lại** dự đoán "tổng diện tích vết tách tốt nhất" (G085 / G110 trầy nhiều vẫn chấp nhận). Luật kiểm, xếp theo khả năng: **A** ảnh lỗi = có ≥ 1 vết **dày / mảng** (rộng ≥ T sợi; tiền lệ Hydro S1: scratch 1/3 sợi, deposit / crushed 1 sợi) — vạch mảnh dù nhiều = chấp nhận · **B** tổng diện tích vết · **C** số vết (dự đoán B, C kém). Thông số chính: **bề rộng + diện tích vết lớn nhất (sợi)**, phân theo lớp gợi ý.
**Phân tích:**
1. Phân bố từng thông số **vết trong good** vs **vết trong anomaly** (mức vết + mức ảnh = vết lớn nhất ảnh) · AUC.
2. **Ngưỡng đề xuất** mỗi thông số = **p95 vết trong good** (+ báo p90 / p99): vết dưới ngưỡng = "khách chấp nhận".
3. Kiểm ngưỡng: % ảnh anomaly có ≥ 1 vết vượt ngưỡng (bắt) · % ảnh good có vết vượt (good lẫn anomaly / ngưỡng chặt) · theo video (KTC bootstrap theo video).
4. Áp ngưỡng lên Stage 0 lượt 1 (115 box Andy đã duyệt): bao nhiêu box Andy giữ bị coi là "khách chấp nhận".
**Tiêu chí:** không PASS / FAIL — kết quả = **bảng ngưỡng đề xuất** + 3 số kiểm; Andy quyết ngưỡng bằng QĐ. Cờ: AUC mức ảnh < 0,6 ở mọi thông số → thư mục khách không phản ánh thông số vết → báo, không ép ngưỡng.

## 2b. v0.5 DRAFT — ngưỡng chấp nhận THEO LỚP, đo TỪNG VẾT trên toàn bộ ảnh (Andy Tin #2060–#2064, 17/11 — thay bước 3 cũ)
**Yêu cầu:** Tin #2060 *"tiêu chuẩn của jame trong folder good thì họ chấp nhận nhiều defect … từng defect … nâng ngưỡng lên … abrasion … đo đạt số liệu trong ảnh good lấy số đó để nâng ngưỡng"* · Tin #2063 *"đọc tất cả ảnh thống kê defect đo số liệu lấy lại chuẩn ngưỡng defect"* · Tin #2064 "ok". Tranh luận: RPT-038 §9b T53.
**Vì sao cả hai thư mục (không chỉ anomaly):** nhãn khách là nhãn ẢNH → vết trong `good` đều là vết khách chấp nhận (**sàn**); trong `anomaly` chỉ vết lớn nhất ảnh có thể là lý do lỗi (**trần**); vết nhỏ trong ảnh anomaly không biết khách nhận hay không → không dùng làm mẫu chấp nhận.
**Dữ liệu:** lô `X140F` = ảnh đại diện còn lại sau loại `_14` (TG) · `_09` (EF) · E3 / Q4 + cụm khung · 120 ảnh mốc · lô X113V1 / V2 (`do_vet_v4.py lo_full`, ước ~940 ảnh; số thật báo khi ghi lô) — ALN-DS-003 qua manifest, kiểm sha.
**Detect + đo (như v0.4, đã duyệt QĐ 365):** nháp B không cổng (`stage1_lo.py nhap --lo X140F`, top 7 / ảnh) → SAM 3 crop_zoom P1 trong box ∩ dải cáp → **từng vết**: dài · rộng trung vị · rộng p90 · diện tích (sợi, sợi²) · ΔL\* (tối / sáng so vành 1 sợi). **Mới:** ghi **mỗi vết một dòng** (không chỉ max / ảnh) → `runs/ALN-EXP-140/vet_full.xlsx` (ảnh · video · thư mục · box · vết · lớp · số đo).
**Lớp mỗi box:** bộ gọi lớp máy EXP-138 (`goi_lop_khoi`, 3 lớp LONG_SCRATCH · DEPOSIT · ABRASION, DINOv2 + đặc tính, học trên 345 box Andy ALN-DS-010 — không phải nhãn LineVue v1.5; EXP-138 chỉ chạy bỏ-1-video, chưa lưu model → **fit lại một lần trên đủ 345 box, cùng cấu hình + `SEED` của EXP-138**, lưu `runs/ALN-EXP-140/goi_lop_full.joblib` + sha) + xác suất; xác suất < 0,5 → `CHUA_RO`. **Rủi ro biết trước:** macro-F1 ≈ 0,68, **ABRASION F1 ≈ 0,49** → ngưỡng abrasion nhiễu nhất; báo ma trận + số vết `CHUA_RO`.
**Phân tích (đặt trước, không sửa sau):**
1. Mỗi lớp × thông số (rộng p90 · diện tích · dài · ΔL\*): **sàn** = p90 / **p95** / p99 vết trong `good` · **trần** = phân bố vết lớn nhất / ảnh `anomaly` (p5 / p10 / p50) · AUC (vết lớn nhất / ảnh: anomaly ↔ good) · KTC bootstrap theo video.
2. **Ngưỡng đề xuất** mỗi lớp = sàn p95 · kiểm: % ảnh anomaly còn ≥ 1 vết vượt (bắt) · % ảnh good có vết vượt (nhầm) · theo video.
3. **Mốc Andy** (SO_DO_ANH_ANDY_DAN, Tin #2061 / #2062): abrasion good `_04 f00005656_000043` phải dưới ngưỡng abrasion · scratch good `_09 f00071978_000009` (EF — **chỉ minh hoạ**, không dùng chọn số). Andy gửi thêm mốc anomaly nhỏ nhất / lớp (ngoài `_09` / `_14`) → phải trên ngưỡng; lệch → xem từng vết, không chỉnh ngưỡng âm thầm.
4. Áp lên Stage 0 lô 1 (115 box Andy duyệt): bao nhiêu box Andy giữ rơi dưới ngưỡng.
**[QĐ 368, Andy Tin #2077 — sửa trước khi có số] Ngưỡng CHÍNH = p90 "vết lớn nhất / ảnh" trong `good`** (90 % ảnh good không còn vết vượt = "phù hợp đại đa số good"; James chia cảm tính) · **luôn ra ngưỡng**; AUC chỉ quyết cách dùng: ≥ 0,85 ẩn · 0,70–0,85 xếp hạng · < 0,70 chỉ ghi chú (người xem đủ). Dòng dưới là luật cũ v0.5, phần "không ngưỡng" hết hiệu lực.
**Luật quyết (đặt trước):** lớp có ≥ 30 vết `good` + ≥ 5 video (như QĐ 285) mới ra ngưỡng riêng; thiếu → gộp chung "mọi lớp" (v0.4). AUC lớp ≥ 0,85 → đề xuất **ẩn** vết dưới ngưỡng (người vẫn mở "xem thêm") · 0,70–0,85 → **xếp hạng** (dưới ngưỡng xuống cuối) · < 0,70 → không ngưỡng cho lớp đó. Andy chốt ngưỡng bằng QĐ; số ĐÃ ĐO → Sổ đặc tính V3 (`configs/ref018_v3/` + `ref018_v3.py --excel`, trạng thái theo 7 bậc).
**Chạy:** `do_vet_v4.py lo_full` → `python scripts/stage1_lo.py nhap --lo X140F` → `do_full` (sửa: ghi từng vết + lớp) qua `scripts/run_exp.py` (`--parent-run-id` lượt v0.4) · RTX 2060 local · **0 USD** · không GPT · không train · ước vài giờ (SAM 3 mỗi box).
**Kết quả mong đợi (dự đoán ghi trước):** scratch tách tốt nhất theo **rộng** (vạch chấp nhận ≤ 0,07 sợi, Tin #2062); abrasion yếu nhất (mốc `_04` không nổi hơn nền, Tin #2061 + lớp máy F1 0,49).

### 2c. Ngưỡng TẠM ngay (Andy Tin #2084 — trong lúc chờ v0.5): dùng lại số v0.4 trên ảnh Andy đã xếp (0 USD, phân tích lại `ket_qua_v4.json`)
Trung vị [min – max] thông số vết lớn nhất / ảnh (sợi · sợi² · ΔL\*):
| Nhóm Andy | n | rộng p90 | diện tích max | tổng diện tích | dài max | tối max | sáng max |
|---|---|---|---|---|---|---|---|
| good_abrasion (Tin #2045) | 13 | 0,28 [0,22–0,43] | 0,86 [0,17–5,11] | 2,54 [0,90–6,97] | 9,4 | 6,3 [0,7–23,9] | 5,5 |
| anomaly abrasion giống good (Tin #2046) | 3 | 0,33 [0,19–0,35] | 0,85 | 1,99 | 4,9 | 9,1 | 9,2 |
| SẠCH | 16 | 0,33 | 0,99 | 2,00 | 6,7 | 12,4 | 6,1 |
| CHẤP NHẬN | 50 | 0,29 [0,14–1,38] | 1,01 | 2,50 | 9,3 | 11,1 | 6,8 |
| NHẸ | 25 | 0,27 [0,18–0,51] | 0,73 | 1,90 | 6,2 | **17,5** | 3,8 |
| NẶNG | 29 | **0,48** [0,28–1,49] | **3,11** | **4,13** | 14,6 | 18,3 | 5,3 |
Ngưỡng tạm đang dùng (QĐ 365 / 366): **rộng p90 ≥ 0,35 sợi hoặc tổng diện tích ≥ 3,6 sợi²** = nghi NẶNG (mọi lớp). Abrasion: good và anomaly Andy chọn **không tách** (n 3). Tín hiệu mới: NHẸ **tối hơn** chấp nhận (tối max 17,5 vs 11,1) — chưa kiểm AUC. Scratch / deposit chưa có nhóm Andy theo lớp → cần ảnh gần ranh giới mỗi lớp.

**Mốc theo lớp Andy chọn (Tin #2087–#2094, `runs/ALN-EXP-140/chon_muc/moc_lop_andy_20261117.json`) → ngưỡng TẠM theo lớp** (số v0.4, vết lớn nhất / ảnh):
| Lớp | Mốc good | rộng p90: min / trung vị / p90 / max | dài max | **Ngưỡng tạm chấp nhận** | NẶNG (29) rộng p10 / p50 |
|---|---|---|---|---|---|
| SCRATCH | 9 (G090 · G085 · G107 · G110 · G095 · G068 · G078 · G088 · G106) | 0,14 / 0,27 / — / 0,57 (G095; 8 / 9 ≤ 0,30) | 3,5–20,8 | **rộng p90 ≤ 0,30 sợi** (dài / tối không dùng) | 0,32 / 0,48 |
| ABRASION | 14 (G065 · G085 · G102 · G107 · G114 · G073 · G103 · G101 · G099 · G086 · G082 · G067 · G091 · G072) | 0,22 / 0,34 / 0,42 / 0,43 | 4,2–33,6 | **rộng p90 ≤ 0,43 sợi** · tổng diện tích ≤ ~4,1 (p90; G114 6,97 ngoại lệ) | 0,32 / 0,48 (AUC NẶNG > abrasion good 0,81) |
| DEPOSIT | chưa có | — | — | — | — |
**Scratch anomaly (Tin #2095, 10 mốc A031 · A016 · A020 · A022 · A011 · A053 · A046 · A028 · A043 · A005):** rộng p90 min / trung vị / max 0,18 / 0,33 / 0,93 · **AUC anomaly ↔ good 0,69** (≥ 0,33: bắt 6 / 10 · nhầm good 1 / 9) · tối max AUC 0,60 · diện tích / dài ≈ 0,5 → ranh giới scratch **≈ 0,30–0,33 sợi**, chồng lấn (4 anomaly mảnh ≤ 0,29 nhưng rất tối 27–38 L\*); A016 Andy xếp CHẤP NHẬN ở v0.2 nhưng nay gọi anomaly scratch.
**Deposit anomaly (Tin #2096, 17 mốc; NẶNG 14 · NHẸ 3)** so 59 ảnh good chấp nhận + sạch: **tối max AUC 0,74** (p50 21,2 vs 11,2 L\*; ≥ 17,7: bắt 12 / 17 · nhầm 14 / 59) · tổng diện tích 0,70 · rộng p90 0,68 · sáng 0,35 (deposit không sáng) → deposit tách bằng **độ tối**; chưa có mốc deposit good.
G085 · G107 có trong cả hai nhóm (ảnh có scratch + abrasion). Abrasion good **sáng hơn** NẶNG (sáng max p50 8,0 vs 5,3) → độ sáng = dấu hiệu lớp abrasion, không phải mức nặng. Giới hạn: NẶNG là mọi lớp; chưa có mốc anomaly theo lớp; v0.4 chỉ 7 box / ảnh.

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
ALN-DS-003 qua `data/raw/linevue/manifest_sha256.json` (kiểm sha từng ảnh) · RF đã lưu (sha ghi vào kết quả) · khối `nen_theo_soi_v3` + `src/autoline/huong_cap.py` · bề rộng sợi theo video (EXP-044 `soi_px.json`) · CPU / GPU local, **0 USD**, không GPT, không train. Ước ~1–2 giờ máy.

### Giới hạn gold E3
Không chấm trên gold E3: 20 ảnh E3 + cụm khung ± 30 bị **loại** khỏi dữ liệu (QĐ 351 / 353). Ảnh còn lại có thể **CUNG_VIDEO_KHAC_KHUNG** với E3 / Q4 (cùng video phát triển, khác khung) — chỉ dùng để rút ngưỡng, không báo như số nghiệm thu.

## 4. Kết quả
run-20261116t232011z-cf4a67 (0 USD; mask dải cáp bổ sung 67 ảnh bằng `dai_cap_065.chay`) → `runs/ALN-EXP-140/ket_qua.json` · [figs/nguong_theo_muc.png](figs/nguong_theo_muc.png). AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): rộng vết max 0,81 · rộng p90 0,77 · diện tích max 0,71 · dài max 0,71 · tổng diện tích 0,77 · số vết 0,79; NHẸ ↔ chấp nhận 0,58–0,62. **PHÉP ĐO HỎNG — không dùng làm ngưỡng:** (1) bề rộng vết đo được chỉ 0,01–0,2 sợi (1–10 px) — khối `nen_theo_soi_v3` ra **viền / chấm mảnh**, không ra mảng vết (A041: mảng deposit ~1 sợi đo thành 1 vết 0,02 sợi², rộng 0,015 sợi); (2) **36 / 120 ảnh không có box RF** (G085, G107, G102 …) vì RF ALN-282 có cổng cả ảnh 0,3 → không đo được vết nào. Theo luật đặt trước: số rơi vùng 0,70–0,85 nhưng phép đo không phản ánh "vết dày" → **KHÔNG kết luận ngưỡng**. Đề xuất v0.4: box = nháp B không cổng (QĐ 311) chạy lại trên 120 ảnh · vết = mask SAM 3 trong box (4H Hydro: SAM bám hơn khối, IoU 0,50 / 0,09) → đo lại

![nguong](figs/nguong_theo_muc.png)

**v0.4 (QĐ 365) — SAM 3 trong box nháp B không cổng** (lô X140M: 120 ảnh, 804 box, 0 USD; `ket_qua_v4.json`): phép đo **hợp lý** — A041 (deposit NẶNG) vết rộng p90 **0,98 sợi** · diện tích 3,2 sợi²; abrasion good rộng ~0,2 sợi. AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): **tổng diện tích 0,80** (ngưỡng 3,6 sợi²: bắt 22 / 29 NẶNG · nhầm 11 / 66 chấp nhận · NHẸ 5 / 25) · **rộng vết dày nhất p90 0,79** (≥ 0,35 sợi: 24 / 29 · nhầm 23 / 66) · diện tích max 0,75 · dài max 0,70 · tối max 0,62 · sáng max 0,43 · số vết 0,51 (vô nghĩa: top 7 / ảnh). **NHẸ ↔ chấp nhận ≈ 0,40** — NHẸ không khác CHẤP NHẬN theo mọi thông số. Ngoại lệ chấp nhận có số to: G114 (chuỗi chấm sáng) diện tích 5,1 · sáng 17. Nhóm Andy: good / abrasion (13) ↔ anomaly / abrasion giống good (3): như nhau về cỡ (rộng p90 0,28 / 0,33 · tổng 2,5 / 2,0), nhóm anomaly tối / sáng hơn chút (tối 6,3 / 9,1 · sáng 5,5 / 9,2) — n = 3, chỉ tín hiệu. **Theo luật đặt trước: AUC tốt nhất 0,80 ∈ [0,70; 0,85) → XẾP HẠNG, không lọc** (lọc ở 3,6 sợi² sẽ ẩn 7 / 29 NẶNG)

![nguong v4](figs/nguong_theo_muc_v4.png)

**v0.5 (QĐ 367 / 368) — 917 ảnh lô X140F (good 590 · anomaly 327), 6.166 box nháp B, đủ đặc tính Sổ theo vết** (run-20261117t015110z-79d876 đo · run-20261117t030914z-7cf8d0 phân tích · 0 USD) → `runs/ALN-EXP-140/vet_full.xlsx` · `nguong_v5.xlsx` (sheet ngưỡng + khoảng đặc tính) · [figs/nguong_theo_lop_v5.png](figs/nguong_theo_lop_v5.png). Vết good: scratch 3.216 · abrasion 858 · deposit 243 (10 video).
| Lớp | Thông số tốt nhất | AUC ảnh anomaly ↔ good [KTC video] | Ngưỡng QĐ 368 (p90 vết lớn nhất / ảnh good) | Luật |
|---|---|---|---|---|
| LONG_SCRATCH | (mọi thông số ≤ 0,58) | rộng p90 0,42 · tối 0,55 | rộng p90 0,62 · tối 39,6 | chỉ ghi chú — thư mục khách KHÔNG tách |
| ABRASION | (mọi thông số ≤ 0,49) | rộng p90 0,46 | rộng p90 0,48 · diện tích 2,53 | chỉ ghi chú — KHÔNG tách |
| **DEPOSIT** | rộng p90 / diện tích / dài / tối | **0,74 [0,68–0,80]** | **diện tích ≤ 0,57 sợi²** · rộng p90 ≤ 0,25 · tối ≤ 12,2 | **XẾP HẠNG** (bắt 161–164 / 327, nhầm 59 / 590) |
| TẤT CẢ | tối p10 | 0,67 | tối ≤ 41,2 | chỉ ghi chú |
Đọc: theo thư mục khách, chỉ **deposit** có ngưỡng có nghĩa (ảnh good gần như không có vết deposit to). Scratch / abrasion: ảnh good chứa vết to ngang ảnh anomaly (AUC ≤ 0,5) → p90 good (scratch 0,62) **không dùng thay** ngưỡng tạm từ mốc Andy (scratch < 0,33 · abrasion ≤ 0,43, §2c). Giới hạn: lớp do máy gọi (F1 abrasion ~0,49); mốc Andy (X140M / X140A) chưa đo đủ đặc tính.

![nguong v5](figs/nguong_theo_lop_v5.png)

## 5. Kết luận
**v0.3: phép đo hỏng (không dùng).** **v0.4: MỘT PHẦN** — mức NẶNG tách được khỏi chấp nhận ở AUC 0,79–0,80 (tổng diện tích vết · bề rộng vết dày nhất, theo sợi) → dùng **xếp hạng** (vết / ảnh vượt ngưỡng hiện trước), **chưa đủ để lọc ẩn**; NHẸ không tách được khỏi CHẤP NHẬN (vùng xám); độ sáng không giúp; số vết bị top 7 chặn. Mẫu nhỏ (29 NẶNG), 1 lô.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- Không dùng điểm RF làm ngưỡng: Stage 0 lượt 1 — nâng ngưỡng điểm mất box Đúng nhanh (≥ 0,3 giữ 35 / 95); điểm RF chưa chuẩn trên LineVue (model Hydro).
- Không dùng cỡ box RF: good ≈ anomaly (AUC 0,50).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.5 — thêm đặc tính (Andy Tin #2079) | 2026-11-17 | Mỗi vết thêm **đủ đặc tính Sổ** (EXP-094 `ban_do` + EXP-095 `_vung_do`: L* tb / p10 / p90 · tỉ lệ tối / sáng · a* b* C* · nhám · cạnh · **tensor cấu trúc coh + lệch hướng** · chấm · dải tối), dạng vết − vành 1 sợi quanh vết (`d_*`) + giá trị vết (`v_*`) + tâm vết; lưu nhãn vết từng ảnh `runs/ALN-EXP-140/mask_v5/*.npz`; bảng `nguong_v5.xlsx` (sheet ngưỡng + **khoảng đặc tính good ↔ anomaly** p5–p95 theo lớp). Lượt run-20261117t012757z-3f8681 (chỉ cỡ + độ sáng) **dừng ở 150 / 917**, chạy lại đủ. Thử 2 ảnh (lô X140T) OK |
| v0.5 — sửa luật (QĐ 368) | 2026-11-17 | Andy Tin #2077: ngưỡng chính = p90 vết lớn nhất / ảnh good, luôn ra ngưỡng; AUC chỉ quyết ẩn / xếp hạng / ghi chú. Sửa lúc đo vết đang chạy, chưa có số. `do_sha256` lượt đo sẽ là sha tệp ĐÃ sửa (hàm phân tích; hàm đo không đổi) |
| **v0.5 APPROVED** | 2026-11-17 | **QĐ 367** (Andy Tin #2065 "duyệt EXP-140 v0.5") |
| v0.5 DRAFT | 2026-11-17 | Andy Tin #2060–#2064: §2b — ngưỡng chấp nhận theo LỚP, đo từng vết ~940 ảnh (lô X140F), sàn good p95 / trần anomaly vết lớn nhất, lớp = bộ gọi lớp EXP-138, mốc Andy Tin #2061 / #2062. Chờ Andy duyệt README (QĐ 109) |
| v0.4 — kết quả | 2026-11-16 | **v0.4 (QĐ 365) — SAM 3 trong box nháp B không cổng** (lô X140M: 120 ảnh, 804 box, 0 USD; `ket_qua_v4.json`): phép đo **hợp lý** — A041 (deposit NẶNG) vết rộng p90 **0,98 sợi** · diện tích 3,2 sợi²; abrasion good rộng ~0,2 sợi. AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): **tổng diện tích 0,80** (ngưỡng 3,6 sợi²: bắt 22 / 29 NẶNG · nhầm 11 / 66 chấp nhận · NHẸ 5 / 25) · **rộng vết dày nhất p90 0,79** (≥ 0,35 sợi: 24 / 29 · nhầm 23 / 66) · diện tích max 0,75 · dài max 0,70 · tối max 0,62 · sáng max 0,43 · số vết 0,51 (vô nghĩa: top 7 / ảnh). **NHẸ ↔ chấp nhận ≈ 0,40** — NHẸ không khác CHẤP NHẬN theo mọi thông số. Ngoại lệ chấp nhận có số to: G114 (chuỗi chấm sáng) diện tích 5,1 · sáng 17. Nhóm Andy: good / abrasion (13) ↔ anomaly / abrasion giống good (3): như nhau về cỡ (rộng p90 0,28 / 0,33 · tổng 2,5 / 2,0), nhóm anomaly tối / sáng hơn chút (tối 6,3 / 9,1 · sáng 5,5 / 9,2) — n = 3, chỉ tín hiệu. **Theo luật đặt trước: AUC tốt nhất 0,80 ∈ [0,70; 0,85) → XẾP HẠNG, không lọc** (lọc ở 3,6 sợi² sẽ ẩn 7 / 29 NẶNG) |
| **v0.4 APPROVED** | 2026-11-16 | **QĐ 365** (Andy Tin #2043): box = nháp B không cổng (lô `X140M`, [`do_vet_v4.py`](do_vet_v4.py) lo → `stage1_lo.py nhap`) · vết = mask SAM 3 crop_zoom P1 trong box ∩ dải cáp · luật như v0.3 |
| v0.3 — chạy, phép đo hỏng | 2026-11-16 | run-20261116t232011z-cf4a67 (0 USD; mask dải cáp bổ sung 67 ảnh bằng `dai_cap_065.chay`) → `runs/ALN-EXP-140/ket_qua.json` · hình §4. AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): rộng vết max 0,81 · rộng p90 0,77 · diện tích max 0,71 · dài max 0,71 · tổng diện tích 0,77 · số vết 0,79; NHẸ ↔ chấp nhận 0,58–0,62. **PHÉP ĐO HỎNG — không dùng làm ngưỡng:** (1) bề rộng vết đo được chỉ 0,01–0,2 sợi (1–10 px) — khối `nen_theo_soi_v3` ra **viền / chấm mảnh**, không ra mảng vết (A041: mảng deposit ~1 sợi đo thành 1 vết 0,02 sợi², rộng 0,015 sợi); (2) **36 / 120 ảnh không có box RF** (G085, G107, G102 …) vì RF ALN-282 có cổng cả ảnh 0,3 → không đo được vết nào. Theo luật đặt trước: số rơi vùng 0,70–0,85 nhưng phép đo không phản ánh "vết dày" → **KHÔNG kết luận ngưỡng**. Đề xuất v0.4: box = nháp B không cổng (QĐ 311) chạy lại trên 120 ảnh · vết = mask SAM 3 trong box (4H Hydro: SAM bám hơn khối, IoU 0,50 / 0,09) → đo lại |
| **v0.3 APPROVED** | 2026-11-16 | **QĐ 364** (Andy Tin #2042 "ok"). Mask dải cáp thiếu (67 / 120) → bổ sung bằng `dai_cap_065.chay` (EXP-065) |
| v0.3 DRAFT | 2026-11-16 | Andy Tin #2039–#2041 tranh luận trước khi đo: tách lớp ↔ mức; 6 ảnh ví dụ ([figs/vi_du_andy_6_anh.jpg](figs/vi_du_andy_6_anh.jpg)) bác dự đoán "tổng diện tích" → luật A (vết dày / mảng ≥ T sợi) xếp đầu. Chờ Andy duyệt README |
| v0.2 DRAFT — mốc Andy xong | 2026-11-16 | Andy Tin #2038: `chon_muc_ket_qua.json` (23:05 UTC) → `runs/ALN-EXP-140/chon_muc/` — **xếp đủ 120 / 120**: NẶNG 29 · NHẸ 25 · CHẤP NHẬN 50 · SẠCH 16. So thư mục khách: anomaly → NẶNG 28 · NHẸ 25 · CHẤP NHẬN 6 · SẠCH 1; good → CHẤP NHẬN 44 · SẠCH 15 · NẶNG 1 (thư mục khách khớp mức Andy ≈ 93 %). Chờ Andy duyệt README để chạy đo (QĐ 109) |
| v0.2 DRAFT | 2026-11-16 | Andy Tin #2035 / #2037 "OK": thêm mốc 4 nhóm do Andy xếp (trang chọn mức, 120 ảnh) — ngưỡng = NẶNG ↔ (CHẤP NHẬN + SẠCH). Chờ Andy duyệt README (QĐ 109) |
| v0.1 DRAFT | 2026-11-16 | Andy Tin #2033 / #2034. Chờ Andy duyệt README (QĐ 109) |
