# ALN-RPT-013 — Phụ lục A: Rà soát các lần chạy GPT / Qwen trước đây — Hydro · LineVue · prompt
ID: ALN-RPT-013-A | Version: v0.2 | Status: DRAFT | Date: 2026-11-03
Owner: Andy Phan | Author: Claude | Yêu cầu: Andy #794 (phiên 17) — "review lại các thử nghiệm trước đây … tách riêng đánh giá gpt trên hydro và prompt … lý do là prompt hay là do space strand tiêu chuẩn chuyên gia khó … tương tự cho linevue … so sánh gpt và qwen và prompt … lập bảng dữ liệu"
Nguồn số: README / `results/` của LVL-EXP-001 · 002 · 014 · 036 · 037, `D:\Auto_Label` CAL-EXP-051 / 054 / 055, LVL-RPT-002 · 022 · 028, ALN-EXP-019 (E1) · bảng [bang_ket_qua_thi_nghiem.md](../../BO_CHOT/bang_ket_qua_thi_nghiem.md).
**Chấm lại hôm nay (0 USD, không gọi API, chỉ đọc dự đoán đã lưu):** 4 script trong [ra_soat/](ra_soat/) — số đánh dấu **[mới]**. Mức tin: [mới] = V0 (chạy thật) · số trích README cũ = V1.

**Truy vết (Andy #804) — mã được trích → tệp gốc:**
| Mã | Tệp gốc | Hình (chép vào RPT-013 `figs/`) |
|---|---|---|
| CAL-EXP-051 / 055 (GPT-6 Astra / 6.1 Sol) | dự đoán đã lưu `D:\LineVue_Label\runs\LVL-EXP-001\stored\` · [LVL-EXP-001 README](../../../../../LineVue_Label/experiments/LVL-EXP-001_20261011_QWEN_ZEROSHOT_HYDRO579/README.md) · `D:\Auto_Label\docs\records\CAL-EXP-055_20261005_GPT_FAMILY_PARTIAL.md` | — |
| LVL-EXP-001 / 002 (Qwen Hydro) | [EXP-001](../../../../../LineVue_Label/experiments/LVL-EXP-001_20261011_QWEN_ZEROSHOT_HYDRO579/README.md) · [EXP-002](../../../../../LineVue_Label/experiments/LVL-EXP-002_20261011_QWEN_ZEROSHOT_HYDRO_VAL_V03/README.md) | — |
| LVL-EXP-003 (SAM 3 trần) | [EXP-003](../../../../../LineVue_Label/experiments/LVL-EXP-003_20261012_SAM3_MASK_OBB_HYDRO/README.md) | [nguon_lvl003_sam3_tier_a.png](figs/nguon_lvl003_sam3_tier_a.png) |
| LVL-EXP-037 (GPT H20 + L50) | [EXP-037](../../../../../LineVue_Label/experiments/LVL-EXP-037_20261019_GPT_LINEVUE_50_ANH/README.md) | [nguon_lvl037_h20_examples.jpg](figs/nguon_lvl037_h20_examples.jpg) · [h20_spaced_4_khung.jpg](figs/h20_spaced_4_khung.jpg) |
| LVL-RPT-011 v0.9 (theo lớp, SAM 3) | [docx](../../../../../LineVue_Label/docs/records/reports/LVL-RPT-011_20261014_TONG_HOP_THU_NGHIEM_HYDRO/LVL-RPT-011_TONG_HOP_THU_NGHIEM_HYDRO_v0.9.docx) | — |
| LVL-RPT-002 (khảo sát Qwen / GPT) | [RPT-002](../../../../../LineVue_Label/docs/records/reports/LVL-RPT-002_20261011_KHAO_SAT_QWEN/README.md) | — |
| LVL-RPT-022 (notebook GPT, sơn cam) | [RPT-022](../../../../../LineVue_Label/docs/records/reports/LVL-RPT-022_20261021_MEETING_GPT_PIPELINE_LINEVUE/README.md) | — |
| ALN-EXP-017 (gọi tên M1 / M2) | [EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) | [nguon_aln017_n1_theo_lop.png](figs/nguon_aln017_n1_theo_lop.png) |
| ALN-EXP-019 (E1) | [EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) | [lv_3_prompt.png](figs/lv_3_prompt.png) · [hy_chan_doan.png](figs/hy_chan_doan.png) |
| ALN-RPT-010 (T11 gọi tên) | [RPT-010](../ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md) | — |

> 🔒 **KHOÁ QĐ 92:** các lần chạy LineVue chấm trên nhãn Andy v1.5 (LVL-EXP-038 · 041 · 046–050 · 053 · 054 · LVL-RPT-024 / 026 / 028 phần thước) **chỉ liệt kê tên, không trích số** (§2.3). Muốn dùng số đó phải có QĐ mới của Andy.

---

## 0. Tóm tắt — 3 câu trả lời

| Câu Andy | Trả lời (căn cứ) |
|---|---|
| 1. Hydro: E1 hôm nay kém hơn trước là **do prompt** hay do **spaced strand khó**? | **Chủ yếu do bộ khung khác + spaced strand khó; prompt chỉ phần nhỏ.** Trên **cùng 31 khung, cùng thước** [mới]: prompt cũ (GPT-6 Astra) R 0,43 / P 0,77 vs E1 v2.2 R 0,36 / P 0,53 @ IoU 0,5 → chênh R 3 vết / 47. Spaced: **1 / 15 vs 0 / 15**. Prompt cũ còn **nêu thẳng tên "spaced strand"** mà spaced cả 579 khung vẫn chỉ R 0,15 @ 0,5. Số "tốt hơn" trước đây (R 0,54–0,65) đo trên G-579 = 441 box của **29 lỗi vật lý** (nhiều khung lặp một vết dễ), E1 = 389 vết / 114 cụm (rải đều, khó hơn) |
| 2. LineVue: GPT + prompt trước đây ra sao? | Số **hợp lệ** chỉ có: cấp ảnh L50 (nhãn thư mục khách) và E1 trên pilot T11. Các số vết trước đây đều trên nhãn v1.5 → **KHOÁ QĐ 92**. E1: prompt quyết định mạnh — v2.2 R 0,10 → v2.3 R 0,26 (long scratch 3 → 13 / 39) nhưng P 0,42 → 0,20 |
| 3. GPT vs Qwen | **GPT hơn Qwen rõ ở mọi phép đo cùng tập** (Hydro: 72–74 vs 22–31 F1; LineVue cấp ảnh: báo nhầm ảnh tốt 0,40 vs 1,00). Qwen **không bao giờ tìm được spaced strand** (R ≤ 0,08). Đổi prompt Qwen thay đổi kết quả mạnh hơn GPT (Qwen2.5-3B: prompt v1 0 box → v2 F1 22,4) |

---

## 1. GPT trên Hydro — mọi lần chạy

### 1.1 Bảng các lần chạy
| # | Lần chạy (ngày) | Model | Prompt (tóm tắt) | Đầu vào | Bộ | Thước | P | R | F1 | spaced strand |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CAL-EXP-051 (05/10) — chấm lại LVL-EXP-001 | GPT-6 Astra | **ngắn, liệt kê 7 tên lớp làm ví dụ** ("physical surface defects (e.g. broken strand … spaced strand)"), có `confidence` | ảnh nguyên | G-579 (579 khung · 441 box · 29 lỗi vật lý) | IoU 0,3, ngưỡng tin chọn trên gold (lạc quan) | 0,87 | 0,65 | 0,744 | **43 / 131 (0,33)** [mới] |
| G1b | như G1 | | | | | **IoU 0,5** | 0,73 [mới] | 0,54 [mới] | 0,62 | **20 / 131 (0,15)** [mới] |
| G2 | CAL-EXP-055 (05/10) | GPT-6.1 Sol | như G1 | ảnh nguyên | 234 khung (hết credit) | IoU 0,3 | — | — | 0,777 (Astra cùng khung 0,817) | chưa tách |
| G3 | LVL-EXP-037 A-box (19/10) | GPT-6.1 Sol | **mở**, không tên lớp: "Find every defect on the cable that may need repair … tight bounding box and a short name" | ảnh nguyên | H20 (20 khung · 20 vết) | IoU 0,3 | 0,92 | 0,55 | 0,69 | **0 / 4** [mới] |
| G3b | như G3 | | | | | IoU 0,5 [mới] | 0,83 | 0,50 | 0,63 | **0 / 4** |
| G4 | LVL-EXP-037 J-box | GPT-6.1 Sol | hỏi **1 lớp / lượt** (7 lượt / khung) | ảnh nguyên | H20 | IoU 0,3 có lớp | 0,13 | 0,55 | 0,20 | 0 / 4 (11 FP) |
| G5 | LVL-EXP-037 Jd-box | GPT-6.1 Sol | J + **định nghĩa chuyên gia** | ảnh nguyên | H20 | IoU 0,3 có lớp | 0,12 | 0,65 | 0,20 | 2 / 4 (11 FP) |
| G6 | LVL-EXP-037 A-point | GPT-6.1 Sol | mở, trả điểm | ảnh nguyên | H20 | điểm → SAM 3 | 0,35 | 0,30 | 0,32 | 0 / 4 |
| G7 | **ALN-EXP-019 E1-HY v2.2** (03/11) | GPT-6.1 Sol | trung tính dài + **danh sách "Do not report" (… thin scratches … gaps between strands)** | **dải cáp ×1** | 226 khung · 389 vết · 114 cụm | IoU 0,5 | 0,42 | 0,30 | — | **7 / 122 (0,06)** |
| G7b | E1-HY ×2 | | | dải ×2 | | | 0,38 | 0,29 | — | — |

### 1.2 Phép so công bằng: cùng 31 khung, cùng thước (box chuyên gia E1, Hungarian 1–1 bỏ lớp) [mới]
31 khung = giao của G-579 và 226 khung E1 · 47 vết (spaced 15 · crushed 9 · broken 6 · deposit 6 · welded 6 · long scratch 4 · bent 1). Script [ra_soat/cung_khung.py](ra_soat/cung_khung.py).

| Nguồn | IoU | P | R | TP · FP · FN | box / khung | spaced | welded | deposit | crushed | broken | long scratch |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 GPT-6 Astra — prompt cũ, ảnh nguyên | 0,3 | 0,96 | 0,53 | 25 · 1 · 22 | 0,84 | 3 / 15 | 6 / 6 | 5 / 6 | 7 / 9 | 1 / 6 | 2 / 4 |
| G7 GPT-6.1 Sol — E1 v2.2, dải ×1 | 0,3 | 0,72 | 0,49 | 23 · 9 · 24 | 1,03 | 2 / 15 | 6 / 6 | 4 / 6 | 6 / 9 | 1 / 6 | 3 / 4 |
| G1 | **0,5** | **0,77** | **0,43** | 20 · 6 · 27 | 0,84 | **1 / 15** | 6 / 6 | 5 / 6 | 6 / 9 | 0 / 6 | 1 / 4 |
| G7 | **0,5** | **0,53** | **0,36** | 17 · 15 · 30 | 1,03 | **0 / 15** | 6 / 6 | 4 / 6 | 5 / 9 | 0 / 6 | 1 / 4 |

**Đọc bảng:**
1. **Recall gần nhau** (20 vs 17 TP @ 0,5; 25 vs 23 @ 0,3) → prompt v2.2 **không** làm GPT mất phần lớn vết. Chênh R tổng giữa G1 (0,54) và G7 (0,30) phần lớn do **bộ khung** (§1.3).
2. **Precision G1 cao hơn** (0,77 vs 0,53) nhưng G1 được lọc bằng ngưỡng `confidence` 0,85 **chọn trên chính gold** (lạc quan); E1 không có ngưỡng. Thêm khác model (Astra hơn 6.1 Sol ~4 điểm F1 cùng khung, G2).
3. **Spaced: cả hai gần 0** (1 / 15 vs 0 / 15) dù prompt G1 **có tên "spaced strand"**, prompt G7 có câu "do not report … gaps between strands". → câu chặn của v2.2 có thể làm tệ thêm chút ít, nhưng **gốc là GPT không thấy spaced theo cách chuyên gia đánh box**.
4. n = 31 khung / 47 vết, không KTC → **mô tả**.

### 1.3 Vì sao G-579 "dễ" hơn 226 khung E1
| | G-579 (G1) | E1 226 khung (G7) |
|---|---|---|
| Box / lỗi vật lý | 441 box / **29 lỗi vật lý** → trung bình 15 khung / lỗi (cùng một vết lặp nhiều khung) | 389 vết / 114 cụm / 193 nhóm (chọn theo đơn vị, rải đều) |
| welded (dễ, to) | 56 box, R 0,98 | 33 vết, R 0,85 |
| spaced | 131 box (30 %) | 122 vết (31 %) |
| Ngưỡng | chọn trên gold | không ngưỡng |
→ cùng tỉ lệ spaced, nhưng G-579 có ít lỗi vật lý khác nhau, nhiều khung lặp vết dễ (welded / deposit) → R tổng cao.

### 1.4 Spaced strand — vì sao khó (căn cứ)
| Căn cứ | Số | Nguồn |
|---|---|---|
| Mọi VLM zero-shot, mọi prompt | GPT R @ 0,5: 0,15 (G1) · 0 / 4 (G3) · 0,06 (G7); Qwen ≤ 0,08 (§3) | §1.1, §3 |
| Nêu tên lớp / định nghĩa không cứu | G1 có tên lớp → 0,15; G5 có định nghĩa → 2 / 4 nhưng 11 FP | G1, G5 |
| Cách chuyên gia vẽ box | box spaced chỉ đánh **đoạn nặng nhất**, mask đánh **cả khe** — box phủ mask trung vị 73 % | LVL-EXP-037 §2b |
| Ngay cả trần hình học thấp | SAM 3 từ **box chuyên gia** → mask spaced IoU **0,28–0,29** (thấp nhất 7 lớp) | LVL-EXP-003 / 006 |
| Hình 4 khung H20 | GPT không đặt box nào gần vùng spaced (IoU tốt nhất 0–0,03) | ![4 khung spaced H20](figs/h20_spaced_4_khung.jpg) |
| Model có train thì học được | RF-DETR 7 lớp: spaced R 0,63 @ 0,5 [mới] · F1 0,77 (CAL) / 0,83 (LVL-EXP-010) | G-579 |
| **LVL-RPT-011 v0.9 (14/10), bảng theo lớp, gold v1 289 khung, F1 @ 0,3** | spaced (124 nhãn gold): **zero-shot "James" (Qwen hỏi 1 lớp / lượt, prompt "spaced strand on the cable") 0,02** vs **RF-DETR train (EXP-010) 0,83** (3 lượt 0,80–0,85). Cùng bảng: welded 0,54 vs 0,89 · broken 0,20 vs 0,75 · long scratch 0,02 vs 0,18 · bent 0,01 vs 0,00 | [LVL-RPT-011 docx](../../../../../LineVue_Label/docs/records/reports/LVL-RPT-011_20261014_TONG_HOP_THU_NGHIEM_HYDRO/LVL-RPT-011_TONG_HOP_THU_NGHIEM_HYDRO_v0.9.docx) |
| LVL-RPT-011 v0.9, SAM 3 theo lớp (179 mask spaced) | box chuyên gia → mask spaced **0,29** (tô kín box 0,24, SAM 3 chỉ +0,04) · từ điểm 0,22 — "SAM 3 works on compact defects, fails on thin or long ones" | như trên |

**Kết luận 1 (V1):** spaced strand là **giới hạn của VLM zero-shot với chuẩn vẽ của chuyên gia**, không phải lỗi prompt. Không nên tốn thêm tiền thử prompt cho spaced trên Hydro; spaced để detector học (Stage 2). Prompt E1 có ảnh hưởng tới **precision** và có thể tới **long scratch** (§1.5) — cần kiểm trên LineVue, không cần Hydro.

### 1.5 Theo lớp — G1 (G-579) vs G7 (E1 226), IoU 0,5 (khác bộ — chỉ chỉ hướng)
| Lớp | G1 Astra, prompt cũ | G7 v2.2 | Ghi chú |
|---|---|---|---|
| welded | 55 / 56 (0,98) | 28 / 33 (0,85) | dễ ở mọi prompt |
| deposit | 60 / 75 (0,80) | 34 / 57 (0,60) | |
| long scratch | 48 / 63 (0,76) | 8 / 38 (**0,21**) | **giảm mạnh** — v2.2 có "do not report small or thin scratches"; cùng 31 khung thì 1 / 4 = 1 / 4 (quá ít để kết luận) |
| crushed | 43 / 68 (0,63) | 16 / 44 (0,36) | |
| bent | 7 / 10 (0,70) | 7 / 24 (0,29) | |
| broken | 7 / 38 (0,18) | 18 / 71 (0,25) | khó cả hai |
| spaced | 20 / 131 (0,15) | 7 / 122 (0,06) | khó cả hai |

---

## 2. GPT trên LineVue — mọi lần chạy

### 2.1 Số hợp lệ (không thuộc khoá QĐ 92)
| # | Lần chạy | Model | Prompt | Đầu vào | Bộ / thước | Kết quả |
|---|---|---|---|---|---|---|
| L1 | LVL-EXP-037 A-box (19/10) | GPT-6.1 Sol | mở (như G3) | ảnh nguyên | L50: 25 anomaly / 25 good — **nhãn thư mục khách, cấp ảnh** | R ảnh 0,64 (0,45–0,80) · báo nhầm ảnh tốt 0,28 · P 0,70 · box / ảnh có báo 1,7 · mask SAM 3 trung vị 0,15 % khung |
| L1b | LVL-EXP-037 A-point | GPT-6.1 Sol | mở, điểm | ảnh nguyên | L50 | R 0,68 · FPR 0,32 · SAM 3 từ điểm **tô cả sợi cáp** |
| L1c | LVL-EXP-037 R (lặp A-box) | GPT-6.1 Sol | y hệt L1 | ảnh nguyên | L50 | có / không lỗi trùng 46 / 50 · IoU box lặp 0,80 · **tên lỗi trùng chỉ 0,46** |
| L2 | LVL-RPT-022 (21/10, notebook Andy) | GPT-6.1 Sol | mở (EXP-037) | ảnh nguyên | 2 ảnh `inspection_04` có mảng sơn cam | GPT **không** khoanh sơn → giả thuyết: "defect that may need repair" làm GPT coi sơn là dấu đánh dấu (V3) |
| L3 | ALN T11 / RPT-010 (02/11) | GPT-6.1 Sol | **gọi tên** trên box Andy (7 lớp Hydro) | box Andy | 25 ảnh / 82 box | trùng nhãn Andy 44 / 82 · **crushed 0 / 33** (→ long scratch) |
| L4 | **E1-LV v2.2** (03/11) | GPT-6.1 Sol | trung tính + "Do not report … thin scratches …" | dải ×1 | pilot T11 25 ảnh / 82 vết, IoU 0,5 | **P 0,42 · R 0,10** · 0,8 box / ảnh · 11 / 25 ảnh 0 box · long scratch 3 / 39 · crushed 2 / 33 · deposit 2 / 9 · welded 1 / 1 · cạnh ngắn < 20 px 0 / 18 |
| L4b | E1-LV v2.2 ×2 | | | dải ×2 | | P 0,25 · R 0,07 |
| L5 | **E1-LV v2.3 (khám phá, QĐ 97)** | GPT-6.1 Sol | v2.2 sửa câu loại trừ xước | dải ×1 | pilot T11 (đã xem) | **P 0,20 · R 0,26** · R ghép tâm 0,54 · long scratch **13 / 39** · crushed 5 / 33 · deposit 2 / 9 · welded 1 / 1 |
| L6 | **E1-LV prompt mở EXP-037 (khám phá, QĐ 98, phiên 17)** | GPT-6.1 Sol | mở như L1, không "Do not report" | dải ×1 | pilot T11 (đã xem), 25 lượt, 0,12 USD | **P 0,32 · R 0,15** · R tâm 0,26 · 1,6 box / ảnh · long scratch 6 / 39 · crushed 4 / 33 · deposit 1 / 9 · welded 1 / 1 · < 20 px 0 / 18 — [EXP-019 §4.4](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) |

### 2.2 Đọc
1. **Prompt ảnh hưởng mạnh trên LineVue** (khác Hydro): chỉ sửa một câu loại trừ xước → R ×2,6, P ÷2 (L4 → L5). Lý do (V1): vết LineVue nhỏ (long scratch trung vị cạnh ngắn 23,5 px vs Hydro 55 px — RPT-013 §3b), nên câu "do not report small / thin scratches" chặn đúng lớp chính của LineVue.
2. **R ghép tâm 0,54 ≫ R IoU 0,26** (L5): một nửa vết GPT đặt đúng chỗ nhưng box không khít (vết xiên mảnh, box thẳng trục) → thước IoU 0,5 phạt nặng.
3. **Prompt mở kiểu EXP-037 đã chạy (L6, QĐ 98):** R 0,15 — **giữa** v2.2 và v2.3; bỏ câu cấm không đủ, vết < 20 px vẫn 0 / 18. Chỉ dặn rõ "xước hẹp phải báo" (v2.3) mới tăng recall, kèm FP ×3–4. → GPT mặc định không coi xước mảnh là lỗi; prompt là đường đánh đổi P ↔ R, không có prompt "thắng" trên 25 ảnh.
4. Trên LineVue pilot **không có spaced / broken / bent** (Andy vẽ: long scratch 39 · crushed 33 · deposit 9 · welded 1) → câu hỏi spaced không đặt ra ở LineVue lúc này.

### 2.3 🔒 KHOÁ QĐ 92 — có chạy, không trích số
| Lần chạy | GPT / Qwen / prompt đã thử | Vì sao khoá |
|---|---|---|
| LVL-EXP-038 (19/10) | GPT cắt cáp ×2 · nguyên khung · Qwen 4B · bản đồ bất thường | thước = nhãn Andy v1.5 (dựng một phần từ chính đề xuất máy) |
| LVL-EXP-041 / 040 | Qwen 4B + SAM 3 cả chuỗi | thước v1.5 |
| LVL-EXP-046 – 050 | GPT S2 · Qwen xếp hạng / few-shot · bản đồ S3–S5 | thước v1.5 |
| LVL-EXP-053 / 054 | 4 nguồn nháp · **prompt v1.6 GPT / Qwen** | thước v1.5 (24 ảnh vẽ mù, lẫn mold) |
| LVL-RPT-024 / 026 / 028 / 032 | tổng hợp các số trên | như trên |
Các lần này **có** so prompt (mở / đóng / định nghĩa / cắt ×2 / ô nhỏ) trên LineVue; nếu Andy muốn dùng để rút bài học prompt (không dùng làm thước) → cần **QĐ mới** nới QĐ 92 cho mục đích đó.

---

## 3. GPT vs Qwen — cùng tập, cùng thước

### 3.1 Hydro
| # | Lần chạy | Bộ / thước | GPT | Qwen | Ghi chú prompt |
|---|---|---|---|---|---|
| Q1 | LVL-EXP-001 / CAL (chấm lại đáp án đúng góc xoay) | G-579, IoU 0,3, gộp | **GPT-6 Astra 74,4** (P 87 · R 65) | Qwen3-VL-2B **30,6** (P 21 · R 59) · Qwen2.5-VL-3B **23,1** · InternVL3-2B 2,8 · (GPT-4o 7,0) | GPT hỏi 1 lần "defect"; Qwen3 hỏi **7 lần theo lớp** + NMS |
| Q1b | như Q1, theo lớp [mới], IoU 0,5 | G-579 | Astra: spaced 0,15 · welded 0,98 · deposit 0,80 · long scratch 0,76 | Qwen2.5-3B: spaced **0,04** · welded 0,46 · deposit 0,53 · long scratch **0** · crushed 0,03 · broken 0 · bent 0 | |
| Q2 | CAL-EXP-054 | G-579 | Astra 72,1 (đáp án cũ) | Qwen2.5-3B prompt v1: **0 box**; prompt v2: **22,4** (báo nhầm 52 % khung sạch) | **Qwen rất nhạy prompt**; prompt v2 chọn trên val (lạc quan) |
| Q3 | LVL-EXP-002 | gold v1 289 khung, theo lớp, IoU 0,3 | — | 2B / 4B gộp 33,3 / 30,5 · spaced **1,9** · long scratch 0,5 / 2,0 · bent 0,6 / 0 · welded 9,9 / 48,9 | hỏi 1 lớp / lượt ("spaced strand on the cable") → trả box ở mọi khung |
| Q4 | LVL-EXP-014 | gold v1 289 khung, **không lớp** | — | tốt nhất 2B **điểm** P 0,66 · R 0,38 · F1 0,49 | hỏi 1 lần chính xác hơn hỏi 7 lần |
| Q5 | LVL-EXP-037 / 005 / 008 | H20, IoU 0,3 | A-box (mở) **0,69** · J-box (1 lớp / lượt) 0,20 | Qwen 2B / 4B box (1 lớp / lượt) **0,06 / 0,08** · điểm 0,05 / 0,07 | cùng kiểu hỏi 1 lớp / lượt: GPT 0,20 vs Qwen ≤ 0,08 |

### 3.2 LineVue
| # | Lần chạy | Bộ / thước | GPT | Qwen | Ghi chú |
|---|---|---|---|---|---|
| Q6 | LVL-EXP-036 / 037 (20 ảnh chung) | cấp ảnh, nhãn thư mục khách | A-box: R 0,70 · **báo nhầm ảnh tốt 0,40** · mọi box trên cáp | Qwen3-VL-4B box (prompt mở): R 1,00 · **báo nhầm 1,00** · 11 / 20 box = cả đoạn cáp · 6 / 20 trên bu-lông | cùng prompt mở |
| Q7 | LVL-EXP-017 (296 ảnh) vs EXP-037 (50 ảnh) — **khác mẫu** | cấp ảnh | GPT A-box R 0,64 · FPR 0,28 | Qwen 2B **điểm** R 0,61 · FPR 0,33 · Qwen 2B **box** báo lỗi **99 %** ảnh tốt | Qwen điểm ≈ GPT cấp ảnh; Qwen box vô dụng |
| Q8 | LVL-EXP-018 | 296 ảnh, Youden | — | prompt kiểu khách **0,05** · hỏi mở 0,12 · tên lặp từ gợi ý | Qwen nhạy prompt, tự đặt tên kém |
| Q9 | E1 (pilot T11) | IoU 0,5 vết | v2.2 R 0,10 · v2.3 R 0,26 | **chưa chạy Qwen** | — |

### 3.3 Nhận xét (V1 — rút từ bảng, chưa phải quyết định)
1. **GPT > Qwen ở mọi phép so cùng tập** — Hydro F1 gộp 72–74 vs 22–33; theo lớp GPT hơn ở mọi lớp; LineVue cấp ảnh GPT báo nhầm 0,40 vs Qwen 1,00. Khớp bộ FINAL (CONS-040: cold start = GPT zero-shot).
2. **Spaced strand: không VLM nào làm được** (GPT 0–0,15 · Qwen 0,02–0,08 @ mọi thước) → **lớp cho detector học**, không phải lớp cho prompt.
3. **Lớp GPT làm tốt trên Hydro:** welded · deposit · (long scratch khi prompt không chặn) · bent. Lớp yếu: spaced · broken · crushed.
4. **Kiểu hỏi:** hỏi mở / không lớp > hỏi 1 lớp / lượt (GPT 0,69 vs 0,20; Qwen 0,49 không lớp vs ≤ 0,33 theo lớp) — hỏi theo lớp làm mô hình báo lớp cả khi vắng (~50 % lượt).
5. **Box > điểm** cho cả GPT và Qwen khi đưa vào SAM 3 (GPT mask 0,425 vs 0,137).
6. **Độ nhạy prompt:** Qwen rất nhạy (0 box ↔ 22,4); GPT trên Hydro ít nhạy (cùng 31 khung R 0,43 vs 0,36 dù prompt rất khác); GPT trên LineVue **nhạy** (v2.2 → v2.3 R ×2,6) vì vết LineVue nhỏ và câu loại trừ chặn đúng lớp chính.
7. **Không cần chạy lại Hydro** cho câu hỏi prompt: dữ liệu cũ + E1 đã đủ trả lời (Andy #793 / CA-025).

---

## 4. Đề xuất (chờ Andy — chưa làm)
| # | Đề xuất | Chi phí | Ghi chú |
|---|---|---|---|
| 1 | Bỏ Hydro khỏi ALN-142 (đã ghi #793) | 0 | — |
| 2 | Spaced strand ghi vào bố trí lớp: **không giao GPT zero-shot**, để detector học (Stage 2) | 0 | đổi bố trí → **cần QĐ** + cập nhật bộ FINAL (RPT-012 luật 8) |
| 3 | ~~Nhánh prompt mở EXP-037 trên 25 ảnh pilot~~ → **ĐÃ CHẠY (QĐ 98)**: R 0,15 · P 0,32 (L6) | 0,12 USD thật | khám phá, không tính D6 |
| 4 | Quyết có nới QĐ 92 cho **bài học prompt** LineVue (§2.3, chỉ đọc, không làm thước) không | 0 | QĐ mới |

## 5. Giới hạn
- Mọi bảng chung tập Hydro là **mô tả** (31 khung / 47 vết; H20 20 vết) — không KTC.
- Model khác nhau giữa lần chạy (Astra / 6.1 Sol); ngưỡng tin G1 chọn trên gold.
- Thước khác nhau giữa các dòng (IoU 0,3 / 0,5, có lớp / không lớp, cấp ảnh) — chỉ so trong cùng dòng / cùng bảng.
- Nhãn thư mục khách LineVue sai một phần (7 / 10 "good" có lỗi — RPT-010) → số cấp ảnh L1 / Q6 / Q7 chỉ tham khảo.

## 6. Lịch sử
| Bản | Ngày | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-03 | QĐ 98 (Andy #795–#797): thêm L6 prompt mở EXP-037 trên pilot T11 (đã chạy) · §2.2 ý 3 · §4 đề xuất 3 xong |
| v0.1 | 2026-11-03 | Andy #794 — bản đầu: 3 bảng (GPT Hydro · GPT LineVue · GPT vs Qwen) + chấm lại 0 USD (H20 theo lớp · G-579 theo lớp · cùng 31 khung) + hình 4 khung spaced |
