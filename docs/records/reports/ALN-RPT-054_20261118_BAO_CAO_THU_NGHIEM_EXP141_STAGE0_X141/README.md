# ALN-RPT-054 — Báo cáo thử nghiệm EXP-141: Stage 0 lượt 3 (PILOT X141) — toàn chuỗi đặc tả LineVue trên 20 ảnh mới, Andy chấm từng box
ID: ALN-RPT-054 | Version: v1.4 | Status: DONE (PILOT / EXPLORATORY) | Date: 2026-11-18
Truy vết: SRS-KT-004 · SRS-KT-006 · SRS-NFR-008 · TASK v0.2 §8 **T52** · ALN-353 · [EXP-141 v0.3](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) (QĐ 378) · QĐ 377 (CONS-077) · **QĐ 379** · CA-055 · Andy Tin #2315–#2363
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (`CA-LV-x141` 20 ảnh + nhãn box Andy · `CA-LV-c140f` cohort 917) · đặc tả = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 Ngưỡng 1 `buoc_2_la_loi` · Ngưỡng 2 `buoc_2_la_loi_qd368` · DT20 / DT06 đặc tính · DT09 quyền `gan_co`)
**Kết quả cũ đã tra:** ALN-RPT-049 §6–§8 (Ngưỡng 1 chọn + chấm cùng lô 2: bắt 84 % · nhầm 27 %) · EXP-140 v0.5 (917 ảnh → Ngưỡng 2) · EXP-113 lô 1 / 2 (47 / 34,9 s / ảnh) · EXP-119 (recall nháp 0,52–0,53) · EXP-138 (gọi lớp 0,699) · ALN-RPT-052 · ALN-RPT-053.
Chi phí: **0 USD** (GPT tắt) · GPU RTX 2060 local · không train.

---

## ĐÁNH GIÁ CHUNG CỦA ANDY (Tin #2378, 2026-11-18)
> *"đánh giá chung kết quả thử nghiệm detect và annotation rất tốt. còn phần công, gắn cờ tính sau."*

| Phần | Đánh giá | Số |
|---|---|---|
| **Detect** (tìm vết) | ✅ **rất tốt** | tìm vết 0,96 · 97 % box máy trúng vết thật |
| **Annotation** (box + mask + lớp máy điền sẵn) | ✅ **rất tốt** | 136 / 136 box có mask · tên lớp Andy chấp nhận 75 % · sửa box 5 / 138 |
| Công người | ⏸ **tính sau** | 121 s / ảnh không đại diện (trang sửa trong lúc chấm) → đo lại trên video mới (T45, trang "một câu") |
| Gắn cờ "là lỗi" | ⏸ **tính sau** | QĐ 380 luật 3 vùng, số TẠM theo độ sáng (§0c) → kiểm trên video mới (T54) |

**Nguyên nhân vì sao tốt (Andy Tin #2379) — kiểm bằng số của chính thử nghiệm:**
| # | Nguyên nhân (Andy) | Bằng chứng trong EXP-141 |
|---|---|---|
| 1 | **RF-DETR** (tìm box) | chỉ RF đã tìm 25 / 27 vết lỗi (0,93) · 93 / 96 box Andy xem là vết thật — phần lớn công "detect" là của RF-DETR (⚠️ RF đã thấy 10 video này khi train → có thể lạc quan) |
| 1 | **DINOv2** (gọi lớp) | lớp chỉ bằng DINOv2 (bản i) đã được Andy chấp nhận **72 %**; thêm chỉ tiêu Sổ (bản ii) 74 %; thêm chặn ABRASION (bản iii) **75 %** → DINOv2 gánh chính, đặc tả cộng ~+3 điểm |
| — | (thêm) **SAM 3** (mask vết) | 136 / 136 box có mask hợp lệ → nền cho đo đặc tính + ảnh mask Andy kiểm ranh giới |
| 2 | **Technical spec có, nhưng phải chỉnh ngưỡng** | đặc tả đã góp: vùng ABRASION +1 vết (26 / 27 so với RF 25 / 27) · chặn ABRASION +1 điểm lớp · đo đủ chỉ tiêu cho mọi box. **Chưa đúng:** ngưỡng "là lỗi" — cạnh ≥ 88 / ngưỡng good–anomaly đều không đạt (cờ bắt lỗi 54 % / 15 %) → chỉnh theo QĐ 380 (3 vùng, độ sáng) ở T54 |

**Phản biện (Claude, Andy Tin #2380 — RPT-038 §9b T64) — ghi để kiểm ở lượt sau, không chặn việc chạy (Andy Tin #2381 "chạy toàn hệ thống Stage 0 và chỉnh dần, không ngồi chờ"):**
1. Tìm vết 0,96 **lạc quan**: mẫu số = vết Andy giữ + 1 vẽ thêm (điểm abrasion Andy thấy nhưng không vẽ chưa đếm); chấm trên box máy ít vẽ thêm; RF đã thấy 10 video. Đo độc lập trước (EXP-119, GT vẽ riêng) chỉ R@0,3 **0,52–0,53**.
2. "Annotation tốt" **chưa đo chất lượng box / mask** (IoU, 21 % box trùng); lớp 75 % có neo, 25 % sai lớp, DEPOSIT 0 lỗi trong mẫu.
3. "DINOv2 gánh chính" **chưa chứng minh**: 72 vs 75 % trên 24–30 box nằm trong nhiễu; EXP-138 độc lập: 17 chỉ tiêu Sổ 0,699 > DINOv2 0,669.
4. Technical spec không chỉ cần chỉnh ngưỡng: **chỉ tiêu cạnh sai** (AUC 0,61); số 3 vùng chọn + chấm cùng 94 box.
5. "Công tính sau" = hoãn chỉ tiêu chính dự án (QĐ 107); 91–121 s / ảnh ≈ 3 × lô 2.
→ Kiểm ở lượt sau (T45 / T54): ½ ảnh người vẽ trước không thấy box máy (recall độc lập) · công bằng trang "một câu" · so DINOv2 ↔ chỉ tiêu Sổ trên video mới.

## 0. Hai ngưỡng thử — đọc trước (cả báo cáo chỉ dùng hai tên này)
Cả hai cùng đo **một chỉ tiêu**: `d_canh` = năng lượng cạnh trong vết − vành 1 sợi quanh vết (lớn nhất trong box). Box có `d_canh` ≥ ngưỡng → máy gắn **cờ đỏ "nghi lỗi"**; dưới ngưỡng → **trắng** ("khách chấp nhận"). Máy chỉ gắn cờ, không xoá box (DT09).

| | **Ngưỡng 1 — "khó"** | **Ngưỡng 2 — "good / anomaly"** |
|---|---|---|
| Số | **≥ 88** mọi lớp | **theo lớp: SCRATCH ≥ 331,55 · ABRASION ≥ 150,98 · DEPOSIT ≥ 84,03** (UNCERTAIN 84,03) |
| Lấy từ đâu | Andy chấm lô 2 (20 ảnh) → chọn ngưỡng khớp Andy nhất (ALN-RPT-049 §7) | 917 ảnh thư mục khách: mức mà 90 % ảnh **good** không vượt (EXP-140 v0.5) — James chấp nhận vết lớn hơn |
| Quyết định | QĐ 372 (khoá tạm 17/11) | QĐ 368 (cách lấy) · **QĐ 379** (dùng cho EXP-141, Andy Tin #2318) |
| Trong YAML | `buoc_2_la_loi` | `buoc_2_la_loi_qd368` · công tắc `buoc_2_dang_dung: qd368` |
| Trên trang Andy chấm | **không tô** (máy lưu ngầm để so) | **tô đỏ** — đây là màu Andy nhìn thấy |
| Số box đỏ / 138 | **51** | **12** (+ 2 cam vùng ABRASION ở cả hai) |
Andy chấm **một lần**; mỗi box đã có cờ của cả hai ngưỡng → so hai ngưỡng trên cùng nhãn Andy.

## 0b. KẾT QUẢ CHÍNH THỨC SAU HỎI LẠI (v1.2 — Andy Tin #2372, thay số §3–§5 bên dưới)
Andy trả lời trang hỏi lại (`hoi_lai.html`: 31 box ✓, một câu "khách gọi LỖI hay CHẤP NHẬN", không hiện cờ / lớp máy): **28 / 31 trả lời — 23 LỖI · 5 CHẤP NHẬN** (3 chưa trả lời giữ ✓). Trong 27 box trắng Andy ✓, **19 xác nhận đúng là lỗi khách** → CA-055 khép: nhãn ✓ phần lớn đúng nghĩa. Andy: *"làm kiểu này rất nhanh và dễ"* (Tin #2373).
| Chỉ tiêu | Mức đạt | **Ngưỡng 1** (≥ 88) | **Ngưỡng 2** (good / anomaly) | Kết luận |
|---|---|---|---|---|
| Lỗi Andy (sau hỏi lại) | — | **26** box (23 xác nhận + 3 chưa trả lời) · chấp nhận 67 · sai 3 | | |
| Cờ bắt lỗi | ≥ 75 % | **14 / 26 = 54 %** [KTC video 42–65 %] | **4 / 26 = 15 %** [0–35 %] | **KHÔNG ĐẠT** cả hai |
| Cờ đúng | (đoán bừa 27 %) | 14 / 41 = 34 % | 4 / 12 = 33 % | ≈ đoán bừa cả hai |
| Cờ gọn | ≤ 50 % | 38 % | 10 % | ĐẠT |
| Tìm vết (IoU 0,3) | ≥ 0,65 | **26 / 27 = 0,96** (chỉ RF 0,93) | | **ĐẠT** |
| Tên lớp được chấp nhận | ≥ 70 % | (iii) **18 / 24 = 75 %** · (ii) 74 % · (i) 72 % | | ĐẠT |
| AUC cạnh `d_canh` lỗi ↔ không lỗi | — | tất cả **0,61** · SCRATCH 0,64 · ABRASION 0,53 | | cạnh tách yếu |
| Đặc tính tốt nhất (khảo sát) | — | **độ sáng `sang` 0,74** · `d_L_p90` 0,73 · `d_ti_sang` 0,71 · `d_L_tb` 0,71 | | ứng viên cho D1 |
Hai DEPOSIT trước là ✓ nay Andy gọi **chấp nhận** → không còn lỗi deposit nào trong mẫu (khớp §6b: deposit trên ảnh good là bụi / mốc). **Kết luận không đổi:** tìm vết + tên lớp đạt; cờ "là lỗi" bằng một ngưỡng cạnh không đạt ở cả hai ngưỡng; lỗi khách **sáng hơn**, không sắc cạnh hơn.
**Bài học thêm:** trang hỏi lại "một câu, không hiện cờ" nhanh + dễ → dùng làm mẫu cho lượt chấm sau (D3).

## 0c. QUYẾT ĐỊNH SAU THỬ NGHIỆM — luật "là lỗi" 3 vùng (QĐ 380, Andy Tin #2375–#2377)
Andy: *"cờ nghĩa là nghi ngờ ngưỡng, máy không chắc, máy muốn để người quyết"* · *"làm vậy đi"* · *"không cần thử nữa, đi tiếp, ghi vào báo cáo"*.
| Vùng | Máy làm | Người làm |
|---|---|---|
| Chắc chấp nhận (số đo rất thấp) | tự cho qua | không xem |
| Không chắc → cờ (số đo gần ngưỡng) | gắn cờ | quyết |
| Chắc lỗi (số đo rất cao) | tự gán lỗi | chỉ kiểm mẫu |
**Số TẠM (thử nhanh trên 94 box X141 sau hỏi lại — chọn + chấm cùng lô, lạc quan; không chạy EXP-142 theo Andy):**
| Đặc tính | Chắc chấp nhận | Chắc lỗi | Máy tự quyết | Đưa người (cờ) | Lỗi máy cho qua nhầm |
|---|---|---|---|---|---|
| **Độ sáng vết `sang`** (vết sáng hơn vành bao nhiêu, đơn vị L\*) — **chọn** | **< 0,229** | **> 16,2** | **47 / 94 (50 %)**, đúng 43 / 47 (91 %) | 47 / 94 (50 %) | 4 |
| Cạnh `d_canh` (để so) | < 12,8 | > 320 | 13 / 94 (14 %) | 81 / 94 (86 %) | 1 |
→ Ghi vào `configs/chuan_v02_khoa.yaml` mục **`buoc_2_ba_vung_tam`** (Sổ DT15) — **TẠM**, mọi lớp chung (chưa đủ mẫu theo lớp). Theo DT09 (`sang` chưa THRESHOLD_VALIDATED): vùng "chắc chấp nhận" chỉ **xếp xuống cuối, vẫn hiện**; "chắc lỗi" chỉ **xếp lên đầu** — chưa tự ẩn / tự gán. Kiểm thật ở lượt chấm video mới (T45) với trang "một câu" (D3). EXP-142 (DRAFT) **HOÃN**.

## ĐỌC NHANH
| Câu hỏi | Trả lời |
|---|---|
| Máy **tìm vết** có tốt không? | **Có — 31 / 32 vết lỗi có box máy (0,97)**; 93 / 96 box Andy xem là vết thật (97 %) |
| Cờ đỏ **Ngưỡng 2** (đang hiện) đúng không? | 12 cờ đỏ → Andy: **3 ✓ lỗi** · 6 ◐ chấp nhận · 1 ✗ sai · 2 ⧉ trùng → **phần lớn cờ rơi vào vết khách chấp nhận** |
| Cờ đỏ **Ngưỡng 1** đúng không? | 51 cờ đỏ → Andy: **15 ✓** · 23 ◐ · 1 ✗ · 8 ⧉ · 4 không xem → cũng nhiều ◐ hơn ✓ |
| Kết luận cờ | **Cả hai ngưỡng KHÔNG ĐẠT** — một chỉ tiêu cạnh không tách lỗi ↔ chấp nhận (AUC 0,57) |
| Tên lớp máy? | Andy chấp nhận **72 %** (đạt sát mức 70 %) |
| Công người? | 121 s / ảnh — **không đại diện** (trang sửa trong lúc chấm) |
| Đổi Sổ? | **Không** |
⚠️ **Ghi chú lỗi nhãn (CA-055, Andy Tin #2357 / #2359):** Andy chấm ✓ trên **27 box trắng** với ý "máy dự báo theo chuẩn khó ban đầu → sửa lại", **không chủ đích** nghĩa "khách gọi lỗi" → **đã hỏi lại (§0b)**: 19 / 27 đúng là lỗi khách. Bảng ĐỌC NHANH + §3–§5 dưới là **số trước hỏi lại** (giữ để truy vết); số chính thức ở §0b.

## 1. Thử nghiệm là gì
- **Câu hỏi:** chạy toàn chuỗi đặc tả (nháp B → SAM 3 tách vết → đo 17 chỉ tiêu → gọi lớp → cờ "là lỗi" → vùng ABRASION) **đọc ngưỡng từ Sổ** trên ảnh LineVue mới → 6 chỉ tiêu đạt mức nào · cờ đúng thế nào · công người.
- **Dữ liệu:** `X141` = 20 ảnh / 10 video (7 anomaly · 13 good; cáp A 7 · B 2 · C 1 video), chọn từ cohort `X140F` (917 ảnh, đã lọc khung trùng, loại Gold / E3 / Q4 / ảnh đã dùng), sha `eddb45f1bccc`.
- **Chuỗi (ô lưu đồ 02 → 26):** B1 Qwen + SAM 3 dải cáp → B2 px / sợi theo cáp → B3 RF-DETR `p23_hydro1_s0` + NMS IoU 0,5 + top 7 → B4 / B5 SAM 3 crop_zoom P1 + đo `do_full_v5` → B6 gọi lớp → B7 cờ (Ngưỡng 1 + Ngưỡng 2, `ap_chuan`) → B8 vùng ABRASION pixel sáng → B10 màn hình Andy → B11 phân tích.
- **Lượt chạy:** `run-20261117t233806z-cc40c4` (B1–B8, GO 9 / 9, hash không đổi; trang lúc đầu tô theo Ngưỡng 1) → Andy Tin #2318 "ngưỡng khó, nhiều scratch nhỏ" → `run-20261118t000409z-e043c5` + `…001842z-fdfb22` (trang tô theo Ngưỡng 2; chỉ B6–B8 chạy lại, B1–B5 không đổi). Tái lập: 20 / 20 ảnh ra **y hệt** lượt EXP-140 hôm trước.
- **Andy chấm** trên `runs/ALN-EXP-141/review/duyet.html`: ✓ lỗi · ◐ vết thật, khách chấp nhận · ✗ sai (không có vết) · ⧉ trùng · ? · đổi lớp · sửa box · vẽ thêm. Không Gold (nghiệm thu cần video mới T45).

## 2. Máy ra gì
| | Số |
|---|---|
| Đề xuất | **138** (RF-DETR 136 · vùng ABRASION 2) · 136 / 136 có mask hợp lệ |
| Box đỏ | **Ngưỡng 1: 51** · **Ngưỡng 2: 12** · cam (vùng ABRASION): 2 |
| Lớp máy hiện cho Andy | SCRATCH 96 · ABRASION 23 · DEPOSIT 13 · UNCERTAIN 4 |

## 3. Andy chấm gì (2026-11-18)
**Theo màu Andy nhìn thấy trên trang (= Ngưỡng 2):**
| Andy bấm | Tổng | trên 🔴 đỏ | trên 🟠 cam | trên ⚪ trắng |
|---|---|---|---|---|
| ✓ lỗi | 31 | 3 | 1 | **27** (CA-055) |
| ◐ vết thật, chấp nhận | 62 | 6 | 1 | 55 |
| ✗ sai | 3 | 1 | 0 | 2 |
| ⧉ trùng | 29 | 2 | 0 | 27 |
| không xem | 13 | 0 | 0 | 13 |
Vẽ thêm 1 · sửa box 5 · đổi lớp 20 · nút "máy đúng cả ảnh" 0 (mọi box chấm tay).

**Andy chấm gì trên box đỏ của từng ngưỡng:**
| Andy bấm | **Ngưỡng 1** (51 đỏ) | **Ngưỡng 2** (12 đỏ) |
|---|---|---|
| ✓ lỗi | **15** (3 đỏ + 12 trắng trên trang) | **3** |
| ◐ vết thật, chấp nhận | 23 | 6 |
| ✗ sai | 1 | 1 |
| ⧉ trùng | 8 | 2 |
| không xem | 4 | 0 |

## 4. Kết quả 6 chỉ tiêu
Hai cách đọc nhãn (CA-055): **A** = như chấm (✓ = lỗi) · **B** = ✓ trên box trắng coi là "vết thật, chấp nhận".
| Chỉ tiêu | Mức đạt | **Ngưỡng 1** | **Ngưỡng 2** | Kết luận |
|---|---|---|---|---|
| Cờ bắt lỗi (lỗi Andy ✓ có cờ đỏ / cam) | ≥ 75 % | A **16 / 31 = 52 %** [KTC video 35–63 %] · B 4 / 4 | A **4 / 31 = 13 %** [0–28 %] · B 4 / 4 | A: KHÔNG ĐẠT cả hai · B: n = 4, không kết luận |
| Cờ đúng (box đỏ / cam Andy ✓) | báo số (đoán bừa 32 %) | A 16 / 41 = 39 % · B 4 / 41 = **10 %** | A, B 4 / 12 = **33 %** | ≈ đoán bừa — cả hai |
| Cờ gọn (box đỏ / cam / tổng box) | ≤ 50 % | 53 / 138 = 38 % | 14 / 138 = 10 % | ĐẠT cả hai |
| Tìm vết (IoU 0,3) | ≥ 0,65 | **31 / 32 = 0,97** (chỉ RF 0,94; IoU 0,5: 0,94) — không phụ thuộc ngưỡng | | **ĐẠT** (lạc quan: RF đã thấy cả 10 video) |
| Tên lớp được chấp nhận | ≥ 70 % | **21 / 29 = 72 %** — không phụ thuộc ngưỡng | | ĐẠT sát mức (lớp máy hiện khi chấm → neo) |
| Công người | ≤ 28 s / ảnh | 121 s (trung vị 69 · bỏ ảnh đầu 91) — trang sửa trong lúc chấm | | KHÔNG ĐẠT · không đại diện |
**Điểm chắc chắn với mọi cách đọc:** ở cả hai ngưỡng, Andy chấm **◐ chấp nhận nhiều hơn ✓ lỗi** trên box đỏ (Ngưỡng 1: 23 vs 15 · Ngưỡng 2: 6 vs 3).

## 5. Có ngưỡng cạnh nào tốt hơn không (cách đọc A)
![ngưỡng từ nhãn](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/figs/nguong_tu_nhan_andy.png)
*Mỗi chấm = 1 box · đỏ = ✓ lỗi · xanh = ◐ chấp nhận · nét chấm = **Ngưỡng 1 (88)** · nét đứt = **Ngưỡng 2** · xanh lá = ngưỡng rút từ nhãn Andy. Đỏ và xanh lẫn nhau → không ngưỡng cạnh nào tách được.*
| Lớp | AUC cạnh (lỗi ↔ không lỗi) | Ngưỡng 1 bắt · nhầm | Ngưỡng 2 bắt · nhầm | Ngưỡng rút từ nhãn: bắt · nhầm |
|---|---|---|---|---|
| Tất cả | **0,57** | 15 / 30 · 24 / 64 | 2 / 30 · 0 / 64 | 74 → 19 / 30 · 29 / 64 |
| SCRATCH | 0,65 | 10 / 19 · 14 / 40 | 2 / 19 · 0 / 40 | 81 → 13 / 19 · 16 / 40 |
| ABRASION | 0,53 | 4 / 8 · 3 / 8 | 0 / 8 · 1 / 8 | 74 → 5 / 8 · 3 / 8 |
| DEPOSIT | — | 0 / 2 · 7 / 13 | 0 / 2 · 8 / 13 | 2 lỗi có cạnh **âm** → cạnh không đo được lỗi deposit |
*(bảng này tính trên box có số đo cạnh; khác §4 một chút vì §4 tính cả box cam.)*
Đặc tính khác (khảo sát cùng lô, lạc quan): tốt nhất AUC ~0,70 — `d_L_p90` 0,71 · độ sáng 0,70 · dài 0,68. Box Andy ✓ **sáng hơn + dài hơn**, không sắc cạnh hơn (đọc kèm CA-055: có thể là "vết rõ" hơn là "lỗi khách").

## 6. Nhận xét Andy khi chấm
- **N1 ABRASION:** vùng máy 2 (Andy ✓ 1 · ◐ 1); Andy thấy thêm điểm sáng abrasion nhưng không vẽ thêm → chưa đo được độ phủ vùng.
- **N2** box dọc mép cáp (#5 #6 #7 X141-01) không thuyết phục.
- **N3** Ngưỡng 1 gắn nhiều cờ; Ngưỡng 2 hợp James hơn — nhưng §3–§4: cờ Ngưỡng 2 vẫn chưa trúng.
- **N4 box trùng: 29 / 138 (21 %)** — một vết bị chia nhiều box chồng (X141-09: #5 ⊃ #3 ⊃ #1, cờ lệch trong cùng vết).

## 6b. Mẫu X141 không đại diện (Andy Tin #2364–#2366)
Andy: *"toàn bộ mẫu Ngưỡng 2 gần như là đạt theo good và anomaly … các mẫu này chọn không đại diện, toàn là lấy mẫu đạt, có thể là lấy từ good. Lỗi detect là vết đen bụi mốc, dây cáp loại nhỏ"* · *"mẫu này là đạt hết theo Ngưỡng 2 James"* · *"mà rất là nhiều mẫu này"*. Kiểm số:
| Thư mục khách | Ảnh | Box đỏ **Ngưỡng 2** → Andy ✓ | Box đỏ **Ngưỡng 1** → Andy ✓ / ◐ |
|---|---|---|---|
| anomaly | 7 (4 video cáp A) | 6 → **3 ✓** | 29 → 11 ✓ / 10 ◐ |
| good | **13** (cáp A 7 · **cáp B / C 6**) | 6 → **0 ✓** | 22 → 4 ✓ / 13 ◐ |
- **65 % mẫu là ảnh good** (13 / 20) — vì B0c chỉ còn 4 video có ảnh anomaly hợp lệ (§1). Cohort X140F cũng vậy: good 590 / 917 (64 %) — đúng ý Andy "rất nhiều mẫu này".
- **Mọi cờ đỏ Ngưỡng 2 trên ảnh good đều sai** (6 / 6 Andy không ✓): vết đen **bụi / mốc** và **cáp loại nhỏ** (cáp B: X141-17 / 18 / 19 có 5 / 6 cờ). Trên ảnh anomaly cờ đúng 3 / 6.
- **5 / 6 cờ sai đó là lớp DEPOSIT** (1 ABRASION) — vd X141-18 #0 cạnh 95, X141-19 cạnh 86 / 139 (Andy Tin #2367 / #2368, đều ◐): Ngưỡng 2 của DEPOSIT chỉ **84** (vì ảnh good hiếm có vết deposit → p90 thấp, gần Ngưỡng 1), nên chấm đen bụi / mốc trên cáp B bị gọi DEPOSIT và vượt ngưỡng. Cờ đúng (✓) chỉ ở SCRATCH 2 + UNCERTAIN 1, đều trên ảnh anomaly.
- Andy xác nhận bằng hình (Tin #2367–#2371): X141-18 #0 / #1 DEPOSIT cạnh 95 / 168 · X141-19 cạnh 86 / 139 · X141-20 vùng cam ABRASION (khung 28,3 sợi², pixel sáng 3,9) — **đều ◐ vết khách chấp nhận**, và *"giống nhau trong good"*: cùng một kiểu vết lặp lại trên các ảnh good cáp B (bề mặt sợi lấm tấm đen + vệt sáng theo sợi).
- → Mẫu **không đo được "bắt lỗi"** (ít lỗi thật, n = 4 lỗi chắc chắn), nhưng **đo được "cờ nhầm trên ảnh good"** — và đó là chỗ tốn công nhất vì loại ảnh này chiếm đa số.
- Bụi / mốc đã là vùng âm trong Sổ (OTHER · DEPOSIT `khong_nham_voi` "chấm bụi / mốc rời, chỉ tối, không mép sáng") nhưng **chuỗi hiện chưa có bước lọc bụi / mốc** (cờ EXP-081 cũ sai 19 / 22 ở lô 1, không dùng) → đề xuất D5.

## 7. Đánh giá + bài học
1. **Đạt:** tìm vết 0,97 · đo đủ 136 / 136 · tên lớp sát mức · đổi ngưỡng chỉ sửa YAML (đã chứng minh 2 lần).
2. **Chưa đạt:** cờ "là lỗi" bằng một chỉ tiêu cạnh — **cả Ngưỡng 1 lẫn Ngưỡng 2**.
3. **Không kết luận được:** công người · cờ bắt lỗi (CA-055).
4. **Bài học (CA-055):** khoá trang + **in câu hỏi chấm trên đầu trang trước khi chấm** ("✓ = khách gọi LỖI · ◐ = vết thật khách chấp nhận · ✗ = không có vết"); không đổi nghĩa nút giữa lượt; báo cáo phải gọi tên ngưỡng thống nhất ngay từ đầu (Andy Tin #2363).
5. **Giới hạn:** 20 ảnh · 1 người · RF-DETR đã thấy cả 10 video · cáp B / C chỉ ảnh good · **mẫu 65 % good, không đại diện cho bắt lỗi (§6b)** · không Gold → PILOT.

## 8. Đề xuất (chờ Andy — chưa QĐ, chưa làm)
| # | Việc | Vì sao |
|---|---|---|
| D1 | Luật "là lỗi" **nhiều đặc tính theo lớp** (sáng + dài + `d_L_p90` …) học trên nhãn lô 2 + X141, kiểm bỏ-1-video | một chỉ tiêu cạnh không tách (AUC 0,57) ở cả hai ngưỡng |
| D2 | Bỏ trùng **IoMin** (box nằm trong box) trước khi gắn cờ | 21 % box trùng |
| D3 | Lượt chấm sau (video mới T45): trang khoá + câu hỏi in sẵn | đo công sạch + nhãn rõ nghĩa |
| D4 | Andy vẽ thêm điểm sáng abrasion bị sót trên 5–10 ảnh | hạ ngưỡng vùng ABRASION có số |
| D5 | **Lọc bụi / mốc + xét theo cáp (A / B / C)** trước cờ "là lỗi": dùng nhãn ◐ / ✗ trên ảnh good X141 + lô 2 làm mẫu "vết bụi / mốc khách chấp nhận" | 6 / 6 cờ Ngưỡng 2 trên ảnh good là bụi / mốc / cáp nhỏ; ảnh good chiếm 64 % dữ liệu (§6b) |
| D6 | Lượt sau **chọn mẫu đại diện theo mục tiêu**: ½ ảnh anomaly có lỗi rõ (cần video mới T45 — kho chỉ còn 4 video anomaly hợp lệ) + ½ ảnh good nhiều bụi / mốc / cáp B–C | X141 65 % good, chỉ 4 lỗi chắc chắn (§6b) |

## 10. Chạy toàn hệ thống Stage 0 trên cohort 917 ảnh (Andy Tin #2381 "chạy toàn hệ thống, chỉnh dần") — không nhãn người, chỉ phân bố
Chuỗi: nháp B + SAM 3 + đo (đã chạy 17/11, cùng code, sha nháp khớp; X141 chạy lại ra y hệt) → áp mới đọc YAML: lớp + chặn ABRASION · cờ Ngưỡng 1 / 2 · **luật 3 vùng QĐ 380 (số TẠM độ sáng)** · vùng ABRASION · [`cohort.py`](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/cohort.py) → `runs/ALN-EXP-141/cohort/ket_qua_cohort.json` · 0 USD.
![cohort](figs/hinh_cohort.png)
| Box / ảnh (trung bình) | good (590) | anomaly (327) | tất cả (917) |
|---|---|---|---|
| Box nháp | 6,68 | 6,80 | 6,72 |
| Cờ Ngưỡng 1 (≥ 88) | 3,06 | 3,47 | 3,21 |
| Cờ Ngưỡng 2 (good / anomaly) | 0,44 | 1,15 | 0,70 |
| **3 vùng: chắc chấp nhận** (máy cho qua) | 3,54 | 4,39 | **3,85 (57 %)** |
| **3 vùng: cờ — người quyết** | 2,90 | 2,25 | **2,67 (40 %)** |
| **3 vùng: chắc lỗi** (người kiểm mẫu) | 0,24 | 0,16 | **0,21 (3 %)** |
| Vùng ABRASION | 0,08 | 0,07 | 0,08 |
| Ảnh không còn box nào phải xem | 60 | 49 | 109 (12 %) |
| Theo cáp — cờ / chắc lỗi | A 2,70 / 0,17 (752 ảnh) · B 2,83 / 0,28 (102) · **C 2,05 / 0,57** (63) | | |
**Đọc:** (1) Luật 3 vùng giảm box người phải xem từ **6,7 → ~2,9 / ảnh** (−57 %) — ước, chưa có nhãn để biết phần máy cho qua đúng bao nhiêu trên toàn kho (X141: 91 %). (2) ⚠️ **"chắc lỗi" nhiều ở ảnh good hơn anomaly** và **cao nhất ở cáp C (toàn ảnh good)** → ngưỡng độ sáng đang gọi phản xạ sáng của cáp nhỏ là lỗi → **chỉnh dần: ngưỡng `sang` theo cáp** (dùng `soi_px` / loại cáp như vùng ABRASION). (3) Ngưỡng 2 ít cờ hơn ở good (0,44) so với anomaly (1,15) — hướng đúng nhưng (§4) bỏ sót nhiều.

## 9. Hồ sơ
`runs/ALN-EXP-141/`: `go.json` · `chay.json` · `goi_lai.json` · `vet_X141.json` · `may_X141.json` (mỗi box có `co_qd372_88` = Ngưỡng 1 · `co_qd368` = Ngưỡng 2) · `review/` (trang + `verify_ket_qua.json`) · `ket_qua.json` · `dac_tinh_tach.json` · code [`chay_x141.py`](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/chay_x141.py) · [`phan_tich.py`](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/phan_tich.py) · [`dac_tinh_tach.py`](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/dac_tinh_tach.py) · [`trang_duyet_b10.py`](../../../../scripts/trang_duyet_b10.py) · sổ cái SC-20261117-24 / 25 · SC-20261118-01 / 02 / 03.

## Lịch sử
| Version | Ngày | Nội dung |
|---|---|---|
| v1.4 (+nguyên nhân) | 2026-11-18 | Andy Tin #2379: nguyên nhân tốt = RF-DETR + DINOv2 (+ SAM 3 mask) · technical spec có góp nhưng phải chỉnh ngưỡng — bảng bằng chứng |
| v1.4 | 2026-11-18 | Andy Tin #2378: đánh giá chung — detect + annotation **rất tốt**; công + gắn cờ tính sau (đầu báo cáo) |
| v1.3 | 2026-11-18 | Andy Tin #2375–#2377: §0c QĐ 380 luật 3 vùng · số TẠM theo độ sáng (< 0,229 / > 16,2) vào YAML `buoc_2_ba_vung_tam` · không thử thêm (EXP-142 HOÃN) |
| v1.2 | 2026-11-18 | Andy Tin #2372 / #2373: Andy làm trang hỏi lại (28 / 31: 23 lỗi · 5 chấp nhận) → §0b kết quả chính thức (cờ bắt lỗi Ngưỡng 1 54 % · Ngưỡng 2 15 % · AUC cạnh 0,61 · độ sáng 0,74) · CA-055 khép · §3–§5 giữ làm số trước hỏi lại |
| v1.1 (+§6b) | 2026-11-18 | Andy Tin #2364–#2366: §6b mẫu không đại diện (65 % good; 6 / 6 cờ Ngưỡng 2 trên ảnh good là bụi / mốc / cáp nhỏ) · D5 lọc bụi / mốc + theo cáp · D6 chọn mẫu đại diện |
| v1.1 | 2026-11-18 | Andy Tin #2363 "confused quá, không có phần nào ghi ngưỡng 1, 2": §0 định nghĩa **Ngưỡng 1 / Ngưỡng 2**, mọi bảng dùng hai tên này · §3 thêm bảng Andy chấm trên box đỏ từng ngưỡng · §5 thêm cột bắt / nhầm từng ngưỡng |
| v1.0 | 2026-11-18 | Andy Tin #2359: B11 + hai cách đọc nhãn (CA-055) · không hỏi lại |
