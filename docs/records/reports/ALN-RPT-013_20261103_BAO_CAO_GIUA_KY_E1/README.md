# ALN-RPT-013 — Báo cáo giữa kỳ E1 (bước 6): GPT tìm vùng lỗi trên dải cáp — kết quả LineVue, sai sót CA-024, nhận định, đề xuất
ID: ALN-RPT-013 | Version: v1.4 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-CS-004, SRS-CS-006 · [ALN-EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) v1.1 · QĐ 94 / 95 / 96 / 97 · [CONS-042](../../consultations/ALN-CONS-042_20261102_CONSULTATION_REPORT_TONG_HOP_E1_GPT_TIM_VUNG.md) · CA-024 · ALN-132 · bước 6 pipeline (slide 1 ô 3 "VLM finds items")
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Yêu cầu: Andy #779 "viết báo cáo đến thời điểm này có biểu đồ hình ảnh và nhận định đề xuất" · #787 "tổng hợp các tư vấn và nhận xét viết báo cáo có đính kèm kết quả và nhận định tiếp theo" · #794 rà soát GPT / Qwen / prompt · #799 "viết báo cáo cập nhật hình ảnh và bài học vào"

## ★ 6 ĐIỂM NHẤN MẠNH (Andy #803 · #804 "có hình ảnh và link trace", v1.2)
> 🔒 = số / hình LineVue của LVL đo trên nhãn Andy v1.5 — **KHOÁ QĐ 92**: trích **theo yêu cầu Andy #803 / #804 làm bối cảnh lịch sử**, không làm thước, không làm căn cứ chọn model. Còn lại = Hydro (nhãn chuyên gia) hoặc AutoLine pilot T11 (luật 7 lớp Hydro). Mọi hình chép nguyên từ thí nghiệm gốc (tên tệp `nguon_<mã>_…`); số chấm lại hôm nay (0 USD) ghi **[mới]**.

### 1. GPT trên Hydro — khó khăn với spaced strand
| Lần chạy | Prompt / đầu vào | spaced strand (R) | Lớp khác (R @ 0,5) | Trace |
|---|---|---|---|---|
| CAL-EXP-051 GPT-6 Astra · G-579 | P1 "defect" (**nêu tên 7 lớp**) · ảnh nguyên | **20 / 131 = 0,15** @ 0,5 · 0,33 @ 0,3 [mới] | welded 0,98 · deposit 0,80 · long scratch 0,76 · crushed 0,63 · broken 0,18 [mới] | [LVL-EXP-001 README](../../../../../LineVue_Label/experiments/LVL-EXP-001_20261011_QWEN_ZEROSHOT_HYDRO579/README.md) · [ra_soat/g579_theo_lop.py](ra_soat/g579_theo_lop.py) |
| LVL-EXP-037 GPT-6.1 Sol · H20 | P2 mở · ảnh nguyên | **0 / 4** (IoU tốt nhất 0–0,03) [mới] | F1 0,69 (P 0,92 · R 0,55) @ 0,3 | [LVL-EXP-037 README §4.2](../../../../../LineVue_Label/experiments/LVL-EXP-037_20261019_GPT_LINEVUE_50_ANH/README.md) · [ra_soat/h20_theo_lop.py](ra_soat/h20_theo_lop.py) |
| ALN-EXP-019 E1-HY · 226 khung | P3 v2.2 · dải ×1 | **7 / 122 = 0,06** | welded 28 / 33 · deposit 34 / 57 | [EXP-019 §4.2](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) |
| Cùng 31 khung G-579 ∩ E1 | P1 vs P3 | **1 / 15 vs 0 / 15** [mới] | R tổng 0,43 vs 0,36 | [Phụ lục A §1.2](PHU_LUC_A_RA_SOAT_GPT_QWEN_PROMPT.md) · [ra_soat/cung_khung.py](ra_soat/cung_khung.py) |
| Đối chứng: Qwen 2B / 4B · gold v1 | 1 lớp / lượt | F1 0,02 | — | [LVL-RPT-011 v0.9 docx](../../../../../LineVue_Label/docs/records/reports/LVL-RPT-011_20261014_TONG_HOP_THU_NGHIEM_HYDRO/LVL-RPT-011_TONG_HOP_THU_NGHIEM_HYDRO_v0.9.docx) · [LVL-EXP-002](../../../../../LineVue_Label/experiments/LVL-EXP-002_20261011_QWEN_ZEROSHOT_HYDRO_VAL_V03/README.md) |
| Đối chứng: SAM 3 từ **box chuyên gia** | — | mask IoU **0,28** (thấp nhất 7 lớp) | welded 0,70 | [LVL-EXP-003](../../../../../LineVue_Label/experiments/LVL-EXP-003_20261012_SAM3_MASK_OBB_HYDRO/README.md) |

**Lý do (V1):** box chuyên gia spaced chỉ khoanh **đoạn nặng nhất** của khe (box phủ mask trung vị 73 % — LVL-EXP-037 §2b); khe giữa sợi giống "khe bình thường" → VLM không thấy dù có tên lớp, có định nghĩa. Model train thì học được (RF-DETR 0,63 @ 0,5 — mục 5).

![H20 — 4 khung có spaced strand: xanh lá đậm = box chuyên gia spaced, đỏ = GPT (không khoanh)](figs/h20_spaced_4_khung.jpg)
![LVL-EXP-037 Hình 5 — H20: hàng 2 = spaced strand bị sót ở cả 3 cách hỏi (A mở · J 1 lớp / lượt · Jd + định nghĩa)](figs/nguon_lvl037_h20_examples.jpg)
![E1-HY — R theo lớp: spaced strand 7 / 122](figs/hy_chan_doan.png)
![LVL-EXP-003 — SAM 3 từ box chuyên gia: spaced strand thấp nhất](figs/nguon_lvl003_sam3_tier_a.png)

### 2. GPT trên LineVue — khó khăn với prompt và xước nhỏ, dài mảnh (elongated)
| Prompt (nguyên văn: [Phụ lục B](PHU_LUC_B_NGUYEN_VAN_PROMPT.md)) | P | R | long scratch | vết < 20 px | R ghép tâm | box / ảnh |
|---|---|---|---|---|---|---|
| P3 v2.2 — cấm "small or thin scratches" | 0,42 | **0,10** | 3 / 39 | 0 / 18 | 0,18 | 0,8 |
| P2 mở EXP-037 — không câu cấm | 0,32 | 0,15 | 6 / 39 | 0 / 18 | 0,26 | 1,6 |
| P4 v2.3 — dặn "scratches along a strand, even when narrow" | 0,20 | **0,26** | 13 / 39 | 4 / 18 | 0,54 | 4,3 |
Pilot T11, 25 ảnh / 82 vết b3, dải ×1, IoU 0,5. Trace: [EXP-019 §4.1 / §4.3 / §4.4](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) · `ket_qua_lv*.json` · từng box `runs/ALN-EXP-019/tung_box_lv.csv` (§4b).

**Lý do (V1):** vết LineVue nhỏ (long scratch cạnh ngắn trung vị 23,5 px vs Hydro 55 px — §3b); câu cấm chặn đúng lớp chính; bỏ cấm chưa đủ, phải dặn rõ mới bắt vết nhỏ, đổi lại box sai tăng 3–4 lần; box thẳng trục không khít vết xiên mảnh (R tâm 0,54 ≫ R IoU 0,26).

![3 prompt cùng 25 ảnh — tổng · theo lớp · theo cỡ vết](figs/lv_3_prompt.png)
![E1-LV v2.2 — 25 ảnh ×1: đỏ = GPT, xanh / trắng = Andy](figs/lv_25_anh_x1.png)

### 3. GPT trên ảnh cắt cáp — không vượt ~44 %
| Lần chạy | Thước | Kết quả | Trace |
|---|---|---|---|
| 🔒 LVL-EXP-038 S2 GPT cắt cáp ×2 (prompt P2) | Gold LineVue v1 LVL, 50 ảnh / 188 vết, IoU ≥ 0,3 (KHOÁ QĐ 92) | **F1 0,44 · P 0,77 · R 0,31**; nguyên khung F1 0,26; Qwen 4B 0,07 | [LVL-EXP-038 README §0 / §4](../../../../../LineVue_Label/experiments/LVL-EXP-038_20261019_LINEVUE_GOLD_DEV50/README.md) |
| Giới hạn của số trên | thước dựng **một phần từ chính đề xuất GPT** (60 / 188 vết có GPT) → lạc quan | — | LVL-RPT-024 / 026 (bảng kết quả L7) |
| AutoLine pilot T11 (không khoá) | 82 vết Andy chuẩn Hydro, IoU 0,5 | R tối đa **0,26** (v2.3) ở mọi prompt | mục 2 |

![🔒 LVL-EXP-038 — mức vết theo nguồn: GPT cắt cáp ×2 F1 0,44 (KHOÁ QĐ 92, thước nhãn v1.5)](figs/nguon_lvl038_defect_level_by_source_KHOA_QD92.png)

### 4. GPT trích thuộc tính dùng cho annotation — FAIL
| Cách | Mô tả | Top-1 macro 7 lớp (Hydro, 236 đơn vị) | Trace |
|---|---|---|---|
| **M2** | GPT trả 12 thuộc tính (không tên lớp) → luật G5 suy lớp | **0,252 → FAIL** | [ALN-EXP-017 README](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) |
| **M1** | GPT chọn thẳng 1 trong 7 lớp + `uncertain` | **0,579** · Δ M2 − M1 = −0,327 [−0,394; −0,260] | như trên · `runs/ALN-EXP-017/chinh/ket_qua.json` |
| M1 trên LineVue T11 | gọi tên trên 82 box Andy | trùng Andy 44 / 82 · **crushed 0 / 33** (→ long scratch) | [ALN-RPT-010](../ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md) |
→ quy trình **thuộc tính → luật không dùng được**; M1 chỉ là **gợi ý**, người chốt. 1.416 lượt, 8,07 USD.

![ALN-EXP-017 — M1 (xanh) vs M2 thuộc tính (cam) theo lớp](figs/nguon_aln017_n1_theo_lop.png)

### 5. RF-DETR đã thử sau GPT để bù xước / vết dài mảnh
| Lần chạy | Dữ liệu / thước | Kết quả | Trace |
|---|---|---|---|
| 🔒 LVL-EXP-056 RF-DETR Small R1-tile (ô dải cáp) | train 85 ảnh LineVue / 566 vết **nhãn v1.5** · VALID 15 ảnh / 172 vết, luật chạm K 10 (KHOÁ QĐ 92) | **R 0,52 · P 0,59** (nguồn cũ có GPT — N3: 0,29 / 0,48); bỏ mold → R 0,62; **IoU ≥ 0,3: R 0,31**; long scratch R1-tile 0,78 · crushed 0,53 | [LVL-RPT-033 §0 / §A](../../../../../LineVue_Label/docs/records/reports/LVL-RPT-033_20261027_BAO_CAO_CAI_TIEN_SAU_EXP056/README.md) · [LVL-EXP-056](../../../../../LineVue_Label/experiments/LVL-EXP-056_20261025_RFDETR_O_DAI_CAP_2X2/README.md) |
| Mục tiêu đặt ra | QĐ 143 (LVL) | **R 0,55 / F1 0,60** — chưa đạt | LVL-RPT-033 Q8 |
| Hydro (không khoá) · G-579 IoU 0,5 | RF-DETR 7 lớp train đủ vs GPT-6 Astra | R **0,67 vs 0,54** · spaced **0,63 vs 0,15** · crushed 0,71 vs 0,63 · long scratch 0,56 vs 0,76 [mới] | [Phụ lục A §1.4](PHU_LUC_A_RA_SOAT_GPT_QWEN_PROMPT.md) · [ra_soat/g579_theo_lop.py](ra_soat/g579_theo_lop.py) |
| **Model nền Hydro đã train (không khoá — nhãn Hydro)** · LVL-EXP-010 (13–14/10) | RF-DETR Small 7 lớp, khởi tạo COCO · train Hydro TRAIN v3 3.296 khung (2.162 train + train-val) · 15 epoch · 3 seed (2,6–3,0 giờ / seed) → gold LVL 289 khung, F1 @ IoU 0,3 | **có lớp 0,641–0,655** (P 0,73–0,81 · R 0,54–0,57) · không lớp 0,70 · welded 0,89 · **spaced 0,83** · broken 0,75 · deposit 0,62 · crushed 0,55 · **long scratch 0,18** · bent 0,00 | [LVL-EXP-010 README](../../../../../LineVue_Label/experiments/LVL-EXP-010_20261013_STAGE2_TRAIN_AUTOLABEL_RECIPE/README.md) · [báo cáo v1.2](../../../../../LineVue_Label/experiments/LVL-EXP-010_20261013_STAGE2_TRAIN_AUTOLABEL_RECIPE/report_v1.2.docx) · [eval_full.json](../../../../../LineVue_Label/experiments/LVL-EXP-010_20261013_STAGE2_TRAIN_AUTOLABEL_RECIPE/results/eval_full.json) · checkpoint `D:\LineVue_Label\runs\LVL-EXP-010\full\box_s0–s2\checkpoint_best_total.pth` (127 MB / seed) · [bảng kết quả H11 / A16 / T3](../../BO_CHOT/bang_ket_qua_thi_nghiem.md) |
| Model nền Hydro **dùng thẳng** trên LineVue · LVL-EXP-038 S6 (19/10) | 50 ảnh LineVue, **đếm hình học** box ngoài dải cáp (không dùng nhãn Andy) | **125 / 137 box ngoài cáp → 0 giữ** — thất bại khi chưa cắt dải / chuẩn hoá cỡ sợi | [bảng kết quả I.2 / L7](../../BO_CHOT/bang_ket_qua_thi_nghiem.md) |
| **Có chuẩn hoá** · [ALN-EXP-020](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/README.md) Gate 3 (QĐ 101, 03/11) | checkpoint `box_s0` trên 25 ảnh pilot, thước + hàm chấm E1: R0 khung nguyên · R1 dải xoay 90° · R2 xoay + ×0,5 | R0 20 / 20 box ngoài dải · R1 R tâm 0,09 · **R2 R tâm 0,07** (P 0,05) vs GPT v2.2 0,18 — **KHÔNG TÍN HIỆU**: model khoanh cả dải (deposit / spaced), chỉ welded P09 trúng | [EXP-020 §4–§5](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/README.md) · [hình](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/figs/g3_6_anh_r2.jpg) |
Checkpoint LVL (baseline_a) train trên nhãn v1.5 **cấm dùng** (QĐ 92) → muốn có RF-DETR LineVue phải train lại trên nhãn chuẩn Hydro (Stage 1 → 2). **Checkpoint Hydro LVL-EXP-010 KHÔNG thuộc khoá** (chỉ nhãn Hydro chuyên gia; `configs/cam_dung.yaml` chỉ khoá baseline_a) → **ứng viên Gate 3** (ALN-139, CONS-040 X3): chạy `box_s0` trên 25 ảnh pilot **có cắt dải + chuẩn hoá cỡ sợi** (QĐ 14 — chưa ai đo bản này), so GPT cùng ảnh, chỉ mô tả. Giới hạn: train trên phép chia LVL → **không chấm được trên gold Hydro 5-fold của AutoLine**; long scratch (lớp chính LineVue) chỉ 0,18 trong miền Hydro. Không cần train lại 4,6 giờ (Andy #820–#821).

![LVL-EXP-010 Hình 1 — RF-DETR Hydro 7 lớp theo lớp trên gold LVL 289 khung (xanh = train, xám = zero-shot Stage 1); spaced 0,83 · long scratch 0,18 — nhãn Hydro, không khoá](figs/nguon_lvl010_rfdetr_hydro_theo_lop.png)

![🔒 LVL-EXP-056 Hình 2 — recall theo lớp RF-DETR (KHOÁ QĐ 92, nhãn v1.5 có mold)](figs/nguon_lvl056_fig2_recall_theo_lop_KHOA_QD92.png)
![🔒 LVL-EXP-056 Hình 1c — luật chạm vs IoU: cùng nháp, số đổi rất mạnh theo luật ghép (KHOÁ QĐ 92)](figs/nguon_lvl056_fig1c_cham_vs_iou_KHOA_QD92.png)

### 6. Khoảng cách chuẩn Hydro ↔ LineVue
| Khác biệt | Hydro | LineVue | Trace |
|---|---|---|---|
| spaced strand | 31 % vết (122 / 389 E1) | pilot T11: **0 vết** | EXP-019 §3.2 / §4.2 |
| xước nhỏ (long scratch, cạnh ngắn trung vị) | 55 px | **23,5 px** | §3b (kiểm log phiên 16) |
| đường kính sợi | ~31–37 px | ~56–74 px (mẫu nhỏ, V3) | [ALN-EXP-000](../../../../experiments/ALN-EXP-000_20261029_EDA_0/README.md) · [ALN-EXP-016](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) |
| đốm đen / chấm nhỏ | **không vẽ** (chuẩn Hydro; QĐ 83, CONS-040 X1) | rất nhiều | QĐ 83 · CONS-040 |
| loại dây | 1 kiểu, phòng thí nghiệm nền xanh | 3–5 kiểu (sợi tròn nhỏ, cáp to nhiều sợi, sợi dẹt), ngoài trời | QĐ 96 bối cảnh |
→ **hạn chế bằng train** trên nhãn LineVue đã duyệt (6a).

![ALN-EXP-000 — cỡ sợi: Hydro ~31–37 px vs LineVue ~56–74 px](figs/nguon_aln000_co_soi.png)

**6a — Đề xuất Andy: train spaced strand, xước nhỏ, đốm đen** trên nhãn LineVue đã duyệt (Stage 1 → 2, đúng bộ FINAL). ⚠️ **Cần QĐ trước khi làm:** "đốm đen" hiện **không vẽ** theo chuẩn Hydro (QĐ 83, CONS-040 X1) — muốn train phải quyết (i) thêm lớp / thuộc tính riêng cho đốm đen hay (ii) giữ chuẩn Hydro và để đốm đen là vùng âm. Spaced strand chưa có mẫu LineVue (pilot 0 vết) → cần lô có spaced trước khi train.
**6b —** *(Andy chưa ghi — chờ bổ sung)*

## KHÉP BƯỚC 6 — VLM tìm vết = E1 (v1.0, QĐ 99, Andy #800–#801)
**Bước 6 đóng.** Các mục bên dưới (§0–§7d) giữ làm hồ sơ diễn biến; phần này là kết luận cuối.

| Câu hỏi bước 6 (slide 1 ô 3 "VLM finds items") | Trả lời cuối | Căn cứ |
|---|---|---|
| GPT zero-shot có tự tìm vùng lỗi đủ làm nháp trên LineVue không? | **Chỉ một phần** — bắt vết **to, rõ** (welded, deposit, vết > 40 px); gần như không bắt vết < 20 px, crushed nhỏ. Lượt chính v2.2 ×1 **P 0,42 · R 0,10** (D6 INCONCLUSIVE) · ×2 DỪNG | §4, EXP-019 §4.1 |
| Sửa prompt có cứu được không? | **Không đáng kể** — 3 prompt (v2.2 · mở EXP-037 · v2.3) = 3 điểm trên một đường đánh đổi P ↔ R (R 0,10 / 0,15 / 0,26; P 0,42 / 0,32 / 0,20); Hydro cùng 31 khung prompt cũ ≈ v2.2 | §4d, Phụ lục A §1.2 |
| Hydro? | v2.2 P 0,42 · R 0,30 (chẩn đoán); **spaced strand 7 / 122** — mọi VLM ≤ 0,15 ở mọi prompt; RF-DETR train 0,63 | §4c, Phụ lục A §1.4 |
| Vậy làm gì? | **Đã biết từ LVL** (EXP-038 / 056, LVL-RPT-033 — số LineVue KHOÁ QĐ 92): GPT có trần, RF-DETR học nhãn mới bù. Hydro (không khoá) cùng chiều: G-579 IoU 0,5 GPT-6 Astra **R 0,54** vs RF-DETR 7 lớp **R 0,67** (spaced 0,15 vs 0,63) → **dừng tối ưu GPT; vết mảnh / spaced để detector học nhãn đã duyệt** (Stage 1 → 2, đúng bộ FINAL) | Phụ lục A §1.1 G1b, §1.4 |
| Chi phí | E1 tổng ≈ **4,74 USD** (trần 7): LV v2.2 + v2.3 + mở ≈ 1,1 · Hydro 3,65 (CA-025: phần lớn trùng số đã có) | §3.5 EXP-019 |

![3 prompt cùng 25 ảnh — vết nhỏ chỉ v2.3 bắt được, kèm nhiều box sai](figs/lv_3_prompt.png)
![Hydro — spaced strand: GPT không khoanh (4 khung H20)](figs/h20_spaced_4_khung.jpg)

**Bài học (chi tiết §6c):** (1) prompt không phải đòn bẩy chính · (2) GPT zero-shot = nháp một phần · (3) chọn nháp bằng **giờ công** (E2 / E3), không bằng P / R · (4) **tra kết quả cũ trước khi làm / tiêu tiền** — kết luận bước 6 đã có ở LVL, E1 chỉ xác nhận trên thước chuẩn Hydro (CA-025 mở rộng) · (5) 25 ảnh pilot đã mòn → quyết định cần lô mới.

**Chuyển sang (QĐ 99):** **Gate 2** bộ FINAL (CONS-040 §6 "E2 / E3 + khoá Stage 1"): **ALN-135** chuẩn bị E2 / E3 (khoá 2 tập ảnh LineVue mới chưa xem + script bấm giờ) → Andy duyệt → **E2** vẽ tay bấm giờ (ALN-031) → **E3** sửa nháp GPT v2.2 / v2.3 bấm giờ (ALN-133 / 071). Song song: ALN-143 (CA-024) · ALN-139 RF-DETR diagnostic (Gate 3) tuỳ Andy.

## 0. Tổng hợp tư vấn và nhận xét (v0.3)
| Nguồn | Nội dung chính | Tệp |
|---|---|---|
| GPT lượt 1–4 (thiết kế, trước khi chạy) | E1 phải trả lời 3 câu riêng (tìm được bao nhiêu vết · tạo bao nhiêu box sai · có giúp người sửa nhanh hơn — câu 3 chỉ E2 / E3); `defect_id`; D6 4 trạng thái; bootstrap; Hydro bắt buộc | [CONS-041/gpt_20261102.md](../../consultations/ALN-CONS-041/gpt_20261102.md) → tổng hợp [CONS-042](../../consultations/ALN-CONS-042_20261102_CONSULTATION_REPORT_TONG_HOP_E1_GPT_TIM_VUNG.md) · QĐ 94 |
| Andy (thiết kế + chuẩn vết) | 4 mối lo (#736) · `defect_id` 10 / 10 riêng · khung sát mask + lề (sợi lòi) · **thước theo chuẩn chuyên gia Hydro, không vẽ mốc / xước nhỏ / đổi màu / bóng / chấm đen** · LineVue 3–5 loại dây (sợi tròn / dẹt) · GPT hay báo nhầm trên nền / bê tông / rừng / khung đỡ | QĐ 95 / 96, `source/20261103_andy_aln_qd96_…` |
| Andy (đọc kết quả từng ảnh, #785) | P01 / P02 xước không nổi bật → không thấy · P03 thấy deposit có màu, sót deposit lớn (bóng râm?) · P04 đốm trắng gom · P05 chỉ vết to nhất · P09 welded OK · P10 xước nhỏ vẫn nhận · P15 box to trên cáp sạch · P19 sót deposit lớn | ALN-EXP-019 §4.1b |
| **GPT lượt 5 (đọc kết quả E1, 03/11)** | E1 hoàn thành tốt vai trò chẩn đoán · **xung đột prompt ↔ taxonomy** ở 2 lớp (long scratch LV, spaced strand Hydro) — "prompt dùng dấu hiệu hình ảnh có thể xuất hiện ở defect để loại FP" · R tâm 0,51 **không** được đọc là recall · **chưa lấy v2.3 làm cấu hình E3** (P 0,20, 3,3 box sai / ảnh) · thứ tự: khoá E1 → kiểm lỗi taxonomy bằng 2 nhóm ảnh (xem nhãn trước, không xem GPT trước) → thiết kế prompt v2.4 (chưa chạy) → chạy trên **lô LineVue mới chưa xem** · nếu vẫn chạy E3 thì ghi là **thăm dò workflow** · thêm mục "Prompt–taxonomy conflict" vào báo cáo | [CONS-041/gpt_20261103_ket_qua_e1.md](../../consultations/ALN-CONS-041/gpt_20261103_ket_qua_e1.md) sha `89144d06…` (chép từ `Andy_Note/GPT.md`) |

| **Copilot (đọc kết quả E1, 03/11)** | GPT **có nhìn thấy** vùng nghi lỗi; hiệu năng **bị wording prompt chi phối mạnh**; vấn đề là cân bằng R ↔ FP, không phải GPT "mù" · kết luận E1 không ủng hộ "GPT không phát hiện được lỗi" · câu còn lại cần **E3** trả lời: R cao hơn + nhiều FP hơn có giúp người nhanh hơn vẽ tay không | [CONS-041/copilot_20261103_ket_qua_e1.md](../../consultations/ALN-CONS-041/copilot_20261103_ket_qua_e1.md) (chép từ `Andy_Note/COPILOT.md`) |

**So GPT lượt 5 ↔ Copilot:** cùng nhận định chính (prompt ↔ taxonomy; trade-off R ↔ FP; GPT thấy vùng nghi lỗi). **Khác ở bước tiếp:** Copilot hướng sang **E3 ngay** để đo giờ; GPT **chưa khoá cấu hình cho E3**, sửa prompt + lô mới trước, nếu chạy E3 sớm thì ghi "thăm dò workflow". **Claude kiểm chứng:** Copilot dùng chữ "xác nhận giả thuyết" và "phân tích nguyên nhân cho thấy" — quá mạnh: v2.3 là **khám phá trên 25 ảnh đã xem** (chỉ *ủng hộ*), spaced strand **chưa kiểm** ảnh (V3). Điểm Copilot đúng và quan trọng: chỉ đo giờ (E2 / E3) mới trả lời "có giúp nhanh hơn không" — F1 không trả lời được. → §7: E2 làm ngay (không phụ thuộc GPT); E3 chính thức sau lô mới; E3 thăm dò là tuỳ chọn Andy (bước 6).

**Claude đối chiếu GPT lượt 5:** đồng ý toàn bộ hướng và thứ tự; 2 điểm thêm — (a) "kiểm lỗi taxonomy" làm được rẻ bằng ảnh có sẵn (không gọi GPT): Hydro có 115 spaced strand bị sót, xem crop chuyên gia trước rồi mới mở box GPT; (b) ngoài 2 lớp bị prompt chặn, từng box cho thấy thêm 3 kiểu lỗi **không do prompt** (tương phản màu, deposit trong bóng râm, box không khít) — prompt v2.4 chỉ sửa được một phần, phải ghi kỳ vọng thấp.

> **v0.2 — đã đủ 3 phần chạy GPT:** E1-LV lượt chính (v2.2) · E1-HY chẩn đoán (v2.2, 516 / 516 lượt sau khi đổi key) · khám phá v2.3 trên LV (60 / 60). Tổng chi ≈ **4,63 USD** (giá V2 chưa xác nhận; trần 7). Số là V0 (đọc từ tệp kết quả) trừ chỗ ghi V1 / V3. Mới ở v0.2: §4b, §4c, §6, §7 viết lại.
>
> **Tóm tắt v0.2 (đọc cái này trước):**
> | | LV v2.2 (chính) | LV v2.3 (khám phá, 25 ảnh đã xem) | Hydro v2.2 (chẩn đoán) |
> |---|---|---|---|
> | P · R (×1) | 0,42 · **0,10** | 0,20 · **0,26** | 0,42 · **0,30** |
> | R ghép tâm (đúng chỗ, chưa cần khít) | 0,18 | 0,54 | 0,51 |
> | box sai / ảnh | 0,44 | 3,32 | (khung sạch 0,28) |
> | D6 | ×1 INCONCLUSIVE · ×2 DỪNG | (không dùng cho D6) | (không áp D6) |
> **Đọc nhanh:** GPT zero-shot tìm vết **lớn / rõ** khá (welded, deposit), **kém** vết mảnh / khe sợi. Hai lần prompt chặn nhầm đúng một lớp đang chấm (v2.2: "thin scratches" → long scratch; "gaps between strands" → spaced strand). Khoảng 1 / 2 vết được GPT đặt box **đúng chỗ nhưng không khít** (R tâm ≈ 2 × R IoU).

## 1. Tóm tắt
1. **Câu hỏi bước 6:** ở cold start (chưa có nhãn khách), GPT zero-shot có tự **tìm được vùng lỗi** trên dải cáp đủ tốt để làm nháp cho người sửa không? Thước LineVue = 82 box Andy vẽ mù trên 25 ảnh pilot (chuẩn chuyên gia Hydro, chỉ vết đáng kể).
2. **Kết quả lượt chính (prompt v2.2, cắt dải ×1):** **P 0,42 · R 0,10** (8 / 82 vết khớp IoU 0,5). Cổng dừng D6: **×1 INCONCLUSIVE · ×2 DỪNG**. GPT trả rất ít box (0,8 / ảnh, 11 / 25 ảnh trả 0) — bắt được vết **lớn, rõ** (deposit, welded), bỏ gần hết **long scratch mảnh** và crushed nhỏ.
3. **Nhận định chính:** R thấp phần lớn do **prompt** — câu loại trừ "small or thin scratches, thin dark lines" (viết để bỏ mốc / xước li ti theo chuẩn Hydro) đã chặn luôn **long scratch**, lớp chiếm 39 / 82 vết. Đây là lỗi soạn prompt của Claude.
4. **Andy đã chọn (QĐ 97):** sửa prompt v2.3 (xước dọc sợi kể cả hẹp phải báo), chạy lại 60 lượt — **khoá là thí nghiệm khám phá trên 25 ảnh đã xem**, không phải phép đo độc lập.
5. **Sai sót đã sửa (CA-024):** bước xuất nhãn CVAT bỏ mất góc xoay box → 24 / 90 box xiên của Andy bị lưu sai (thành dải ngang). Phát hiện **trước khi gọi GPT**, đã xuất lại (bản b3), không số nào bị nhiễm.
6. ~~**Việc chờ:** Andy nạp tiền API → chạy nốt v2.3 + Hydro~~ — đã chạy xong (v0.2).
7. **Cập nhật v0.6 (phiên 17) — đính chính ý 3:** rà soát các lần chạy cũ ([Phụ lục A](PHU_LUC_A_RA_SOAT_GPT_QWEN_PROMPT.md)) + lượt prompt **mở** kiểu LVL-EXP-037 (QĐ 98, §4d) cho thấy prompt **không phải** nguyên nhân chính: bỏ hết câu cấm chỉ nâng R 0,10 → 0,15, vết < 20 px vẫn 0 / 18; trên Hydro cùng 31 khung prompt cũ và v2.2 cho R gần nhau (0,43 vs 0,36). Gốc là **GPT zero-shot không thấy vết mảnh / nhỏ** (xước < 20 px, crushed nhỏ, spaced strand). Bài học: **§6c**; kế hoạch: **§7d**.

## 2. Bước 6 làm gì
| | E1-LV (LineVue) | E1-HY (Hydro) |
|---|---|---|
| Ảnh | 25 ảnh pilot, 15 video | 226 khung có lỗi + 32 khung sạch, 18 video |
| Thước | 82 box Andy vẽ mù (b3, có góc xoay) + 8 vùng `bat_dinh` | 389 box chuyên gia · 193 nhóm vết · 114 cụm |
| Vai trò | **quyết D6** (có sang E3 đo giờ sửa nháp không) + chọn ×1 / ×2 | **chẩn đoán**: GPT tìm vết thật đến đâu so với nhãn chuyên gia |
| Cách đo | GPT chỉ thấy dải cáp đã cắt, không thấy box Andy, không được tên lớp → so box GPT với box Andy: IoU 0,5 ghép 1–1 (chính) · ghép tâm, Defect Coverage, phủ / gộp (chẩn đoán) · KTC 95 % bootstrap theo video (LV) / cụm (Hydro) | như LV |

**Cổng D6 (QĐ 94)** — trên P, R @ IoU 0,5, KTC theo video: DỪNG (cận trên P < 0,5 **và** R < 0,2) · TIẾP (cận dưới P ≥ 0,5 **và** R ≥ 0,2) · TIẾP — CẢNH BÁO (một trong hai) · INCONCLUSIVE (còn lại → Andy quyết).

## 3. Diễn biến (phiên 16, 02–03/11)
| # | Mốc | Kết quả |
|---|---|---|
| 1 | README E1 v0.1 → phiếu tư vấn CONS-041 (Andy thêm 4 mối lo) | GPT 4 lượt; Claude phản biện 3 điểm sai số liệu → CONS-042 |
| 2 | **QĐ 94** | D6 thành 4 trạng thái, KTC theo video; ghép tâm chỉ chẩn đoán |
| 3 | **QĐ 95** | README v1.0 APPROVED, Gate 1 mở |
| 4 | Dải cáp 25 ảnh (Qwen 2B → SAM 3) | 25 / 25, 0 cờ |
| 5 | **CA-024** (Andy: "box đỏ này khg phải andy tìm") | export CVAT bỏ `rotation` → sửa code + test → xuất lại task 49 → khoá **b3**; `defect_id` 10 / 10 cặp riêng |
| 6 | Khung dải: Andy muốn sát mask, lo sợi lòi | LV mask SAM 3 + lề 16 (0 box bị cắt) · Hydro lề 32 (1 / 389) |
| 7 | **QĐ 96** — prompt v2.1 → v2.2 | chuẩn vết Hydro: bỏ mốc / xước nhỏ / đổi màu / bóng / vạch đen; cáp sợi tròn hoặc dẹt; bỏ nền đất / bê tông / rừng / khung đỡ |
| 8 | Thử khô 6 lượt | 0 lỗi, `gpt-6.1-sol`, ước E1 3,7 USD; ảnh ×2 ~3.250 token vs ×1 ~1.350 (API không thu ×2 về ×1) |
| 9 | **E1-LV 60 lượt** | §4 |
| 10 | **QĐ 97** — khám phá prompt v2.3 | dừng 6 / 60 — hết tiền API (key cũ thuộc tổ chức OpenAI khác) |
| 11 | E1-HY (song song) | dừng 192 / 516 — hết tiền API |
| 12 | Andy tạo `D:\AutoLine\.env` (tổ chức còn tiền) | v2.3 xong 60 / 60 · Hydro xong 516 / 516 |

![Tiến độ lượt GPT](figs/tien_do_luot_gpt.png) — số liệu: [figs/tien_do_luot_gpt.json](figs/tien_do_luot_gpt.json)

## 3b. Lịch sử prompt GPT tìm vùng (Andy #791 "viết vào báo cáo prompt các lần")
Nguồn: các tệp đã khoá trong [ALN-EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/) — sha tính lại khi sinh mục này; prompt dùng ở mỗi lượt kiểm từ trường `prompt_sha256` trong log gọi GPT (V0). **Lượt chính: LineVue và Hydro dùng cùng một prompt v2.2.**

| Bản | Tệp · sha256 (8 ký tự) | Quyết định | Dùng ở đâu | Thay đổi chính |
|---|---|---|---|---|
| **v1** | [prompt_v1.txt](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/prompt_v1.txt) · `041a0aba` | QĐ 95 (README v1.0) | **chưa từng gửi GPT** — thay trước khi chạy | F05 nguyên gốc: 'mọi vết kể cả mờ / nhỏ', không tên lớp |
| **v2.1** | [prompt_v21.txt](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/prompt_v21.txt) · `a040fb35` | QĐ 96 | **chưa từng gửi GPT** — thay bởi v2.2 trước khi chạy | bỏ 'faint or minor'; chuẩn vết theo chuyên gia Hydro (Andy #770–#771c); loại trừ chấm / xước nhỏ / mốc / đổi màu / bóng / vạch đen; nêu cáp sợi tròn hoặc dẹt |
| **v2.2** | [prompt.txt](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/prompt.txt) · `3ae87cae` | QĐ 96 bổ sung (Andy #775) | **lượt chính:** thử khô 6 · LineVue 60 · **Hydro 516** — cả LV và Hydro cùng prompt này | v2.1 + dòng 3: bỏ nền đất, bê tông, cỏ, rừng bên dưới, khung đỡ / thanh / con lăn, dây khác; 'Every box must lie on the conductor' |
| **v2.3** | [prompt_v23.txt](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/prompt_v23.txt) · `cd98bbdb` | QĐ 97 (Andy #777) | **khám phá** LineVue 60 lượt (25 ảnh đã xem) — **Hydro chưa chạy** | đoạn Report / Do not report viết lại: xước dọc sợi kể cả hẹp phải báo; liệt kê dạng hư hại; chỉ bỏ xước rất ngắn li ti, chấm, vạch đen chỉ là đổi màu… |
| **v2.4** | *(dự thảo, chưa khoá)* | chờ Andy | dự kiến: cùng prompt cho LV + Hydro | nới có kiểm soát (GPT lượt 6): mô tả theo dấu hiệu vật lý, không loại theo kích thước / hẹp / tối; khe bất thường so với xung quanh; + 3 câu Claude: soi vùng bóng râm · xước có thể cùng màu kim loại · không vẽ box trên vùng sạch |

**Kết quả theo bản (×1):** v2.2 LV P 0,42 · R 0,10 | v2.2 Hydro P 0,42 · R 0,30 (spaced strand 7 / 122) | v2.3 LV (khám phá) P 0,20 · R 0,26 (long scratch 13 / 39).

<details><summary>Nguyên văn v1</summary>

```text
This image is a strip cut along an overhead power-line cable (a stranded metal conductor).
Only consider the cable itself; ignore the background, clamps, bolts and support hardware.
Scan the cable systematically from one end of the strip to the other.
Report every visible anomaly on the cable surface or strands, including faint or minor ones.
Do not limit the number of findings. Do not name or classify the anomaly, and do not skip a
candidate because its type is unclear.
Use one bounding box for one continuous, visually connected anomaly; for a long continuous
scratch or strand defect, use one box covering its full visible extent. Use separate boxes
only for visually separate anomalies with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no anomaly, return an empty list.
```
</details>

<details><summary>Nguyên văn v2.1</summary>

```text
This image is a strip cut along an overhead power-line conductor. The conductor may be built
from round strands or from wide, flat strands, and strand size differs between cables.
Only consider the conductor itself; ignore the background, clamps, bolts and support hardware.
Scan the conductor systematically from one end of the strip to the other.
Report every area of clear, significant physical damage to the conductor: damage that visibly
changes the shape, continuity or surface of the metal over an area, and larger foreign material
built up on the surface.
Do not report: tiny pits or dents, rows of small dots, small or thin scratches, thin dark lines
or black marks, mold spots, stains, dirt, discoloration, shadows, reflections, or the normal
texture and gaps between strands.
Do not name or classify the damage, and do not skip a candidate because its type is unclear.
Use one bounding box for one continuous, visually connected damage area; for a long continuous
scratch or strand defect, use one box covering its full visible extent. Use separate boxes
only for visually separate damage areas with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no damage, return an empty list.
```
</details>

<details><summary>Nguyên văn v2.2</summary>

```text
This image is a strip cut along an overhead power-line conductor. The conductor may be built
from round strands or from wide, flat strands, and strand size differs between cables.
Only consider the conductor itself. Ignore everything else, even where it appears inside the
strip: the ground, soil, concrete, grass, trees or forest below, the metal support frame and
the bars or rollers crossing the conductor, brackets, clamps, bolts and any other wires.
Every box must lie on the conductor.
Scan the conductor systematically from one end of the strip to the other.
Report every area of clear, significant physical damage to the conductor: damage that visibly
changes the shape, continuity or surface of the metal over an area, and larger foreign material
built up on the surface.
Do not report: tiny pits or dents, rows of small dots, small or thin scratches, thin dark lines
or black marks, mold spots, stains, dirt, discoloration, shadows, reflections, or the normal
texture and gaps between strands.
Do not name or classify the damage, and do not skip a candidate because its type is unclear.
Use one bounding box for one continuous, visually connected damage area; for a long continuous
scratch or strand defect, use one box covering its full visible extent. Use separate boxes
only for visually separate damage areas with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no damage, return an empty list.
```
</details>

<details><summary>Nguyên văn v2.3</summary>

```text
This image is a strip cut along an overhead power-line conductor. The conductor may be built
from round strands or from wide, flat strands, and strand size differs between cables.
Only consider the conductor itself. Ignore everything else, even where it appears inside the
strip: the ground, soil, concrete, grass, trees or forest below, the metal support frame and
the bars or rollers crossing the conductor, brackets, clamps, bolts and any other wires.
Every box must lie on the conductor.
Scan the conductor systematically from one end of the strip to the other.
Report every area of clear physical damage to the conductor, including:
- scratches or abrasion marks running along a strand, even when they are narrow;
- strands that are dented, flattened or crushed;
- strands that are broken, separated, bent or fused;
- larger foreign material built up on the surface.
Do not report: tiny isolated pits or dots, rows of small dots, very short tiny scratch marks,
dark lines or black marks that are only discoloration with no visible damage to the metal,
mold spots, stains, dirt, discoloration, shadows, reflections, or the normal texture and gaps
between strands.
Do not name or classify the damage, and do not skip a candidate because its type is unclear.
Use one bounding box for one continuous, visually connected damage area; for a long continuous
scratch or strand defect, use one box covering its full visible extent. Use separate boxes
only for visually separate damage areas with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no damage, return an empty list.
```
</details>

<details><summary>Dự thảo v2.4 (chưa khoá — Andy duyệt rồi mới khoá sha)</summary>

```text
This image is a strip cut along an overhead power-line conductor. The conductor may be built
from round strands or from wide, flat strands, and strand size differs between cables.
Only consider the conductor itself. Ignore everything else, even where it appears inside the
strip: the ground, soil, concrete, grass, trees or forest below, the metal support frame and
the bars or rollers crossing the conductor, brackets, clamps, bolts and any other wires.
Every box must lie on the conductor.
Scan the conductor systematically from one end of the strip to the other, and inspect shaded
or darker parts of the conductor as carefully as bright parts.
Report visible physical damage to the conductor regardless of its apparent size or width.
Do not use small size, narrow appearance, dark appearance, or orientation alone as reasons
to reject a candidate.
Include:
- scratches or abrasion marks on or along a strand, including narrow and small scratches
  when visible physical damage is present; a scratch may have the same colour as the metal;
- abnormal separation or spacing between strands, when the gap or strand arrangement
  visibly differs from the normal strand structure nearby;
- strands that are dented, flattened, crushed, broken, separated, bent, or fused;
- substantial foreign material attached to the conductor surface.
Do not report normal strand gaps, normal strand texture, shadows, reflections, dirt, stains,
discoloration, or dark lines that show no visible physical damage to the metal. Do not report
tiny isolated dots or pits without a visible damage pattern.
Do not draw a box over a clean area or along a whole strand unless damage is visible there.
Do not name or classify the damage, and do not skip a candidate because its type is unclear.
Use one tight bounding box for one continuous, visually connected damage area; for a long
continuous scratch or strand defect, use one box covering its full visible extent. Use
separate boxes only for visually separate damage areas with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no damage, return an empty list.
```
</details>


## 4. Kết quả E1-LV (lượt chính, prompt v2.2) — V0
| Chỉ số | ×1 | ×2 |
|---|---|---|
| TP · FP · FN · ignore | 8 · 11 · 74 · 1 | 6 · 18 · 76 · 1 |
| **P** (KTC 95 %) | **0,421** (0,143–0,643) | 0,250 (0,103–0,444) |
| **R** (KTC 95 %) | **0,098** (0,025–0,196) | 0,073 (0,037–0,118) |
| F1 | 0,158 | 0,113 |
| **D6** | **INCONCLUSIVE** | **DỪNG** |
| R ghép tâm · Defect Coverage · phủ ≥ 50 % | 0,183 · 0,195 · 0,110 | 0,183 · 0,207 · 0,146 |
| box GPT / ảnh · ảnh 0 box | 0,80 · 11 / 25 | 1,00 · 10 / 25 |
| FP / ảnh (ảnh có lỗi · không lỗi) | 0,44 (0,50 · 0,20) | 0,72 (0,85 · 0,20) |
| Chi phí LV | 0,36 USD · 9 giây / lượt | |

![P / R ×1 / ×2 và sàn D6](figs/lv_p_r_d6.png)

![R theo lớp và theo bề rộng vết](figs/r_theo_lop_va_co.png)

**R theo lớp (×1):** long scratch 3 / 39 · crushed 2 / 33 · deposit 2 / 9 · welded 1 / 1. **Theo bề rộng vết:** < 20 px **0 / 18** · 20–40 px 2 / 42 · > 40 px 6 / 22.

![25 ảnh dải ×1 — đỏ = box GPT · xanh dương = box Andy xoay · trắng = box Andy thẳng (A = số box Andy, G = số box GPT)](figs/lv_25_anh_x1.png)

**Độ ổn định (×2, 5 ảnh × 3 lượt):** P05, P06 lặp lại đúng 1 box; P11, P19 cả 3 lượt 0 box; P02 2 / 3 / 1 box, không box nào lặp lại.

## 4a. Phân tích từng box (Andy #785) — nhận xét Andy đối chiếu số liệu
Chi tiết: [ALN-EXP-019 §4.1b](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) + bảng `runs/ALN-EXP-019/tung_box_lv.csv`. Số liệu **xác nhận cả 8 nhận xét của Andy** (P01, P02, P03, P04, P05, P09, P10, P15, P19). Năm kiểu lỗi:
1. GPT tìm theo **tương phản màu**, không theo hình học vết → sót xước cùng màu kim loại.
2. **Deposit lớn bị sót ở cả 2 prompt** (P03 b1, b9 · P19 b0) — nghi **bóng râm** (Andy, V3).
3. **Đúng chỗ nhưng không khít** (P10 b8 IoU 0,36) → IoU tính 1 FP + 1 FN.
4. **Ảo giác box to** trên bề mặt sạch (P15, 18,9 % dải).
5. Prompt chặn nhầm lớp.

## 4b. Khám phá prompt v2.3 (QĐ 97) — **25 ảnh đã xem, không phải phép đo độc lập** — V0
| ×1 | v2.2 (chính) | v2.3 (khám phá) |
|---|---|---|
| TP · FP · FN | 8 · 11 · 74 | 21 · 83 · 61 |
| P · R | 0,42 · 0,10 | 0,20 · **0,26** |
| R ghép tâm · box GPT / ảnh | 0,18 · 0,8 | 0,54 · 4,3 |
| long scratch · crushed · deposit | 3/39 · 2/33 · 2/9 | **13/39** · 5/33 · 2/9 |

![v2.2 vs v2.3](figs/lv_v22_vs_v23.png)

Sửa câu loại trừ xước → GPT báo nhiều gấp 5 → R tăng 2,6 lần, P giảm một nửa. Giả thuyết "prompt v2.2 chặn long scratch" được ủng hộ (V1, khám phá). *(v0.6: đọc lại cùng §4d — v2.3 tăng recall vì **dặn thêm** báo xước hẹp, không chỉ vì bỏ câu cấm.)*

## 4d. Khám phá prompt MỞ kiểu LVL-EXP-037 (QĐ 98, phiên 17) — **25 ảnh đã xem, không phải phép đo độc lập** — V0
**Câu hỏi:** recall thấp là do **các câu cấm** trong prompt E1, hay do **GPT không thấy** vết nhỏ? Prompt mở = nguyên văn LVL-EXP-037 `A_box` ("Find every defect on the cable that may need repair. For each defect give one tight bounding box.") — **không có** danh sách "Do not report". Cùng 25 ảnh, cùng dải ×1, cùng thước b3. 25 lượt, 0,12 USD ([EXP-019 §4.4](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md)).

| ×1, IoU 0,5 | v2.2 — cấm nhiều | **mở — không cấm** | v2.3 — dặn báo xước hẹp |
|---|---|---|---|
| P · R | 0,42 · 0,10 | **0,32 · 0,15** | 0,20 · 0,26 |
| TP · FP | 8 · 11 | 12 · 26 | 21 · 83 |
| R ghép tâm · box / ảnh | 0,18 · 0,8 | 0,26 · 1,6 | 0,54 · 4,3 |
| long scratch · crushed | 3 / 39 · 2 / 33 | 6 / 39 · 4 / 33 | 13 / 39 · 5 / 33 |
| vết cạnh ngắn < 20 px · 20–40 · > 40 | 0 / 18 · 2 / 42 · 6 / 22 | **0 / 18** · 6 / 42 · 6 / 22 | 4 / 18 · 12 / 42 · 5 / 22 |

![3 prompt cùng 25 ảnh — tổng · theo lớp · theo cỡ vết](figs/lv_3_prompt.png)

**Đọc (V1):** prompt mở nằm **giữa** hai prompt E1. Bỏ câu cấm không làm GPT thấy vết nhỏ (< 20 px vẫn 0 / 18); chỉ khi **dặn rõ** "xước dọc sợi kể cả hẹp phải báo" (v2.3) mới có vết nhỏ — kèm 3,3 box sai / ảnh. Vết > 40 px: cả 3 prompt như nhau (5–6 / 22). → Ba prompt là ba điểm trên **một đường đánh đổi P ↔ R**; KTC chồng nhau → không prompt nào "thắng".

## 4c. E1-HY — chẩn đoán (prompt v2.2) — V0
| ×1 · 226 khung / 389 vết chuyên gia / 114 cụm | |
|---|---|
| TP · FP · FN | 118 · 164 · 271 |
| P (KTC theo cụm) · R (KTC) | **0,418** (0,332–0,515) · **0,303** (0,253–0,362) |
| R ghép tâm · box / khung · khung 0 box | 0,512 · 1,25 · 46 / 226 |
| R nhóm chưa xem · đã xem · hỗn hợp | 0,29 · 0,43 · 0,20 |
| 32 khung sạch | 0,28 box sai / khung · 4 / 32 khung có box |
| R theo lớp | welded 28/33 · deposit 34/57 · crushed 16/44 · bent 7/24 · broken 18/71 · long scratch 8/38 · **spaced 7/122** |

![Hydro chẩn đoán](figs/hy_chan_doan.png)

Spaced strand gần như không tìm được — prompt v2.2 có "Do not report … gaps between strands", mà spaced strand **chính là khe giữa sợi bất thường** (V3). Không so trực tiếp số Hydro với LineVue làm kết luận (khác người vẽ, khác miền, tập Hydro tuyển chọn).

## 5a. Xung đột prompt ↔ taxonomy quan sát trong E1 (theo GPT lượt 5)
| # | Câu loại trừ trong prompt v2.2 | Lớp bị ảnh hưởng | Số quan sát | Giả thuyết (chưa xác nhận) | Kiểm chứng / giới hạn |
|---|---|---|---|---|---|
| 1 | "Do not report: … small or thin scratches, thin dark lines or black marks …" | **long scratch** (LineVue; lớp Hydro vốn mảnh: "narrower than 1/3 strand") | LV v2.2 **3 / 39** → v2.3 (bỏ "thin", thêm "scratches along a strand, even when narrow") **13 / 39** | GPT coi long scratch là "thin scratch" → bỏ | v2.3 chỉ là **khám phá trên 25 ảnh đã xem**; FP tăng 11 → 83 (3,3 box sai / ảnh) → chưa rõ phần nào do câu loại trừ, phần nào do GPT báo hào phóng hơn |
| 2 | "Do not report: … the normal texture and gaps between strands" | **spaced strand** (Hydro: "strands separated … inner layer visible") | Hydro v2.2 **7 / 122** (thấp nhất mọi lớp) | GPT coi khe bất thường là "khe bình thường" → bỏ | **chưa kiểm**: cần xem các spaced strand bị sót có khe rõ không, GPT có box gần đó không (§7 bước 2) |
**Điểm chung:** prompt dùng **dấu hiệu hình ảnh có thể xuất hiện ở chính defect** để loại FP → giảm recall của lớp cần tìm. **Luật cho prompt sau:** mỗi câu loại trừ phải đối chiếu định nghĩa từng lớp trong taxonomy trước khi khoá; loại trừ theo **ngữ cảnh** ("normal, regular gaps" vs "abnormally widened gap") chứ không theo hình thức ("thin", "gap").

## 5. Sai sót CA-024 (đã sửa trước khi gọi GPT)
Hàm xuất nhãn CVAT (`scripts/cvat_t11.py`) chỉ đọc 4 toạ độ, bỏ trường góc xoay → box Andy vẽ **xiên dọc vết** bị lưu thành box chưa xoay; box xoay gần 90° hiện thành **dải ngang cắt qua cáp**. Andy phát hiện khi xem ảnh kiểm dải cáp.

| Trước (b2, mất góc xoay) | Sau (b3, đúng góc xoay) |
|---|---|
| ![6 box "ngang" — thực ra là box xoay mất góc](figs/ca024_box_mat_goc_xoay.png) | ![25 dải cáp với box Andy đúng góc (xanh dương)](figs/dai_cap_25_anh_b3.png) |

Sửa: `doc_task` đọc `rotation` → lưu `obb` + `bbox` bao (test đỏ trước → xanh) · xuất lại task 49 (cập nhật cuối 02/11 12:53 UTC = giờ khoá b2, cùng nét vẽ mù) · 24 / 90 box có xoay · 0 box lệch ngoài góc xoay. **Ảnh hưởng còn mở:** GPT gọi tên lớp ở pilot T11 trước đây (RPT-010) cắt ảnh từ box sai → cần ghi lại ở RPT-010.

## 6. Nhận định (Claude)
**Bổ sung v0.2 (sau khi có v2.3 + Hydro):**
- **A. ~~Prompt là đòn bẩy lớn nhất~~ (đính chính v0.6 — xem §6c bài học 1), nhưng mỗi câu loại trừ đều có giá.** Hai lần loại trừ chặn nhầm một lớp (long scratch ở LV, spaced strand ở Hydro). Muốn loại mốc / chấm / bóng theo chuẩn Hydro mà không mất lớp thật, câu loại trừ phải được **đối chiếu với định nghĩa từng lớp** trước khi khoá.
- **B. GPT "thấy" nhiều hơn số IoU cho thấy:** R ghép tâm ≈ 0,51–0,54 trên cả Hydro (v2.2) và LV (v2.3) — khoảng một nửa vết có box GPT ở **đúng chỗ** nhưng không khít (box thẳng trục bao vết xiên). Với người sửa, đó là nháp có ích (chỉ cần chỉnh khung) — nhưng chỉ E2 / E3 (đo giờ) trả lời được có nhanh hơn vẽ tay hay không.
- **C. Đánh đổi R ↔ P rất rõ:** v2.2 dè dặt (0,8 box / ảnh, P 0,42) · v2.3 hào phóng (4,3 box / ảnh, P 0,20). Chưa có prompt nào vừa R ≥ 0,2 vừa P ≥ 0,5 trên LV.
- **D. Trên Hydro, cùng prompt, GPT khá hơn rõ** (R 0,30 vs 0,10 LV) — phù hợp với nhận xét của Andy: dây LineVue (trung thế, nhiều loại, sợi dẹt, mốc / xước nhỏ trên giá đỡ) khó hơn dây Hydro.

**Nhận định v0.1 (trước khi có v2.3 + Hydro):**
1. **GPT zero-shot với prompt v2.2 quá dè dặt trên LineVue** — tìm được vết lớn, rõ (deposit, welded: các box đỏ ở P03, P05, P09 trùng vết Andy) nhưng gần như bỏ hết vết mảnh. R 0,10 không đủ để làm nháp có ích: người sửa sẽ phải tự vẽ ~90 % vết. (V0 cho số, V1 cho cách đọc hình.)
2. **Nguyên nhân nhiều khả năng nằm ở prompt, không hẳn ở năng lực GPT** (V3, chưa kiểm — *v0.6: đã kiểm, **không đúng phần lớn**: §4d, §6c*): câu loại trừ "small or thin scratches, thin dark lines" xung đột trực tiếp với lớp long scratch (vốn mảnh, Hydro: "narrower than 1/3 strand"). Lượt v2.3 (QĐ 97) sẽ cho biết — nhưng chỉ là **khám phá** vì sửa sau khi đã xem số trên cùng 25 ảnh.
3. **P 0,42 ở ×1 không xấu**: khi GPT báo, gần nửa là vết thật; FP gồm **box to trên ảnh không lỗi** (P15, 18,9 % dải; *đính chính v0.2: P06 là TP, IoU 0,78 — bản v0.1 ghi nhầm*) và vết GPT thấy mà Andy không vẽ (theo chuẩn Hydro không phải lỗi). Không có FP nhỏ (< 10 px) — câu loại trừ đã có tác dụng.
4. **×2 không giúp** trên LineVue (R thấp hơn, FP / ảnh cao hơn), dù API thật sự nhận ảnh chi tiết hơn (token ×2 ≈ 2,4 lần ×1). Ở bước này, giới hạn là **cách hỏi**, không phải độ phân giải.
5. **25 ảnh pilot rất ít và lệch loại dây**: LineVue có 3–5 kiểu dây (sợi tròn nhỏ, cáp to nhiều sợi mảnh, sợi dẹt bản rộng không có broken strand); pilot không có broken / bent / spaced. Không suy ra kết luận chiến lược.
6. **Bài học quy trình:** (a) xem ảnh kiểm trước khi chạy đã bắt được CA-024 — giữ bước "Andy xem ảnh ghép" bắt buộc; (b) mọi câu loại trừ trong prompt phải đối chiếu từng lớp trong thước trước khi khoá; (c) cần dự phòng tiền API trước lượt dài.

## 6c. Bài học từ E1 + rà soát (v0.6 — thay §6 A / v0.1 ý 2 khi lệch)
| # | Bài học | Căn cứ (số) | Hệ quả cho kế hoạch |
|---|---|---|---|
| 1 | **Prompt không còn là đòn bẩy chính.** Ba prompt rất khác nhau chỉ đưa GPT trượt trên cùng một đường đánh đổi P ↔ R | LV: v2.2 0,42 / 0,10 · mở 0,32 / 0,15 · v2.3 0,20 / 0,26 (§4d) · Hydro cùng 31 khung: prompt cũ R 0,43 vs v2.2 0,36 (Phụ lục A §1.2) | **Dừng vòng sửa prompt** (không làm v2.4) — chi phí thêm không đổi được bước nhảy |
| 2 | **GPT zero-shot chỉ làm được phần việc "vết to, rõ".** Mạnh: welded, deposit, vết > 40 px. Yếu ở mọi prompt: xước < 20 px, crushed nhỏ, **spaced strand** | LV vết < 20 px: 0 / 18 ở v2.2 và mở · Hydro welded 28 / 33, spaced 7 / 122 · spaced mọi VLM ≤ 0,15, SAM 3 trần 0,29, RF-DETR train 0,63–0,83 (Phụ lục A §1.4) | Nháp GPT ở cold start = **nháp một phần**; lớp mảnh / nhỏ để **detector học từ nhãn đã duyệt** (Stage 1 / 2 slide James) |
| 3 | **Chọn prompt bằng giờ công người sửa, không bằng P / R.** v2.2: ít box, sót nhiều → vẽ thêm nhiều. v2.3: một nửa vết có box đúng chỗ (R tâm 0,54) nhưng không khít + 3,3 box sai / ảnh → xoá / chỉnh nhiều | §4b, §4d | Câu "nháp nào nhanh hơn vẽ tay" chỉ **E2 / E3** (bấm giờ) trả lời — đúng thước "good enough" của đề bài |
| 4 | **Tra kết quả cũ trước khi tiêu tiền.** Chấm lại dự đoán đã lưu (0 USD) đã trả lời câu Hydro mà E1-HY tốn 3,65 USD | CA-025 · Phụ lục A | Mọi lượt API ghi trước "số tương đương đã có? · chi phí · lợi ích mới" |
| 5 | **25 ảnh pilot đã "mòn".** Đã xem nhiều lần, sửa prompt theo chính số trên đó → mọi số mới chỉ là khám phá | QĐ 97 · QĐ 98 | Quyết định cần **lô LineVue mới chưa xem** |

## 7d. Kế hoạch đề xuất (v0.6 — chờ Andy, thay §7 bước 3 v2.4)
| Bước | Việc | Ai | Gọi GPT? | Ghi chú |
|---|---|---|---|---|
| 1 | **Khoá E1**: kết luận "GPT zero-shot = nháp một phần (vết to, rõ); prompt không phải đòn bẩy chính"; EXP-019 → DONE | Claude · Andy duyệt | không | QĐ |
| 2 | **Không làm prompt v2.4** (bỏ §7 bước 3, ALN-142 phần v2.4) | Andy | không | QĐ |
| 3 | **E2 / E3 bấm giờ** trên **lô LineVue mới chưa xem**: vẽ tay vs sửa nháp v2.2 vs sửa nháp v2.3 → chọn prompt theo giờ công | Andy vẽ / sửa · Claude script | có (~0,5 USD cho 2 prompt × 20–30 ảnh, ước theo §4d — chưa kiểm) | ALN-135 / 031 |
| 4 | **Spaced strand + vết mảnh → detector** (Stage 1 / 2): ghi vào bố trí lớp | Andy | không | đổi bố trí → QĐ + cập nhật bộ FINAL (RPT-012 luật 8) |
| 5 | Giữ: Gate 3 RF-DETR Hydro diagnostic (ALN-139) · CA-024 hậu quả (ALN-143) | Claude | không | như §7 |

## 7. Nhận định tiếp theo + kế hoạch (v0.3 — thay §7 v0.2 khi lệch)
**Kết luận hiện tại:**
- E1 đã làm xong vai trò **chẩn đoán**: GPT zero-shot tìm được vùng **lớn / tương phản cao** (welded 28 / 33, deposit 34 / 57 trên Hydro), **yếu** với vết mảnh cùng màu kim loại và khe sợi; LineVue khó hơn Hydro.
- **Chưa khoá cấu hình GPT cho E3.** v2.2 quá dè dặt (R 0,10), v2.3 quá nhiều box sai (3,3 / ảnh). D6 lượt chính: ×1 INCONCLUSIVE · ×2 DỪNG.
- R ghép tâm 0,51–0,54 chỉ là **dấu hiệu box không khít**, không phải recall.

| Bước | Việc | Ai | Gọi GPT? | Điều kiện / kết quả mong đợi |
|---|---|---|---|---|
| 1 | **Khoá kết quả E1** như hiện có: LV v2.2 (chính) · Hydro v2.2 (chẩn đoán) · LV v2.3 (khám phá) — không gộp, không ghi đè; EXP-019 → DONE (kết luận: INCONCLUSIVE / chẩn đoán) | Claude · Andy duyệt | không | QĐ |
| 2 | **Kiểm xung đột prompt ↔ taxonomy** bằng ảnh có sẵn: (a) 115 spaced strand Hydro bị sót — xem crop chuyên gia trước, rồi mới mở box GPT gần đó; (b) long scratch LV — tách 83 FP v2.3 theo loại hình ảnh (mép sợi, bóng, mốc, khe…) | Claude dựng ảnh · Andy xem | không | biết phần nào do câu loại trừ, phần nào do GPT |
| 3 | **Thiết kế prompt v2.4** (chưa chạy): loại trừ theo ngữ cảnh ("normal, regular gaps" / "very short isolated marks"), tường minh long scratch + khe bất thường là lỗi, soi vùng bóng râm, không vẽ box trên vùng sạch, box sát vết | Claude soạn · Andy duyệt | không | khoá sha trước khi xem số mới |
| 4 | **Lô LineVue mới chưa xem** (~20–30 ảnh, nhiều loại dây, ngoài pilot / gold LVL / `_09` / `_14`) — Andy vẽ mù theo chuẩn Hydro → chạy v2.4 → **D6 tính trên lô này** | Andy vẽ · Claude chạy | có (~1 USD) | QĐ mới; nếu chưa có lô mới thì mọi số v2.4 ghi "khám phá" |
| 5 | Song song: **E2 vẽ tay ~10 ảnh bấm giờ** (ALN-031 / 135) — mốc giờ cho câu 3 | Andy · Claude script | không | — |
| 6 | Nếu muốn đo thao tác sớm: E3 với cấu hình hiện có, **ghi rõ "thăm dò workflow — không xác nhận chất lượng detector"** | Andy quyết | có | tuỳ chọn |
| 7 | Gate 3 RF-DETR Hydro diagnostic trên 25 ảnh pilot (ALN-139) — so mô tả với GPT cùng ảnh | Claude README · Andy duyệt | không | sau bước 1 |
| 8 | Ghi ảnh hưởng CA-024 lên RPT-010 + rà `cvat_t8.py` | Claude | không | ngay |

**CA-025 (Andy #793):** phần Hydro 516 lượt (3,65 USD) phần lớn trùng số đã có trong bộ FINAL (GPT-6.1 Sol Hydro: CAL-EXP-055 F1 77,7 · H20 P 0,92 R 0,55). Từ nay: Hydro chỉ chạy **mẫu nhỏ có mục tiêu** (vd ~30 khung spaced strand để kiểm câu loại trừ của prompt mới); mọi lượt gọi API phải ghi trước "số tương đương đã có? · chi phí · lợi ích mới".

## 7b. Đề xuất (v0.2 — giữ để truy vết)
| # | Đề xuất | Ai | Điều kiện |
|---|---|---|---|
| 1 | **Quyết D6 lượt chính:** ×1 INCONCLUSIVE · ×2 DỪNG → em đề xuất **không mở E3 bằng số pilot**; chuyển sang #2 | Andy | QĐ |
| 2 | **Prompt v3 soạn đối chiếu từng lớp** (giữ loại trừ mốc / chấm / bóng / đổi màu; tường minh "long scratches and abnormally widened gaps between strands ARE damage"; thêm "draw the box tight around the damaged strand") → **khoá trước**, chạy trên **lô LineVue mới chưa xem** (~20–30 ảnh, nhiều loại dây, ngoài pilot / gold LVL / `_09` / `_14`, Andy vẽ mù theo chuẩn Hydro) — số này mới dùng cho D6 / mở E3 | Claude soạn · Andy duyệt + vẽ · Claude chạy | QĐ mới · ~1 USD |
| 3 | Báo thêm **thước "đúng chỗ"** (ghép tâm / phủ) làm số chẩn đoán chính bên cạnh IoU khi đọc lô mới — vì phần lớn lỗi của GPT là box không khít | Claude | cùng #2 |
| 4 | Song song (không chờ GPT): **E2 vẽ tay ~10 ảnh có bấm giờ** (ALN-031, ALN-135) để có mốc giờ — cần cho mọi quyết định "nháp có giúp nhanh hơn" | Andy vẽ · Claude script | ALN-135 |
| 5 | Theo bộ FINAL: chuẩn bị **Gate 3 RF-DETR Hydro diagnostic** (ALN-139) trên cùng 25 ảnh pilot, thước E1 — so với GPT cùng ảnh (chỉ mô tả) | Claude README · Andy duyệt | E1 đã khoá cấu hình |
| 6 | Ghi ảnh hưởng CA-024 lên RPT-010 (T11 M1 cắt từ box sai) + rà `cvat_t8.py` có cùng lỗi bỏ `rotation` | Claude | ngay |

## 7c. Rà soát các lần chạy GPT / Qwen trước đây (Andy #794, v0.5)
Chi tiết: **[Phụ lục A](PHU_LUC_A_RA_SOAT_GPT_QWEN_PROMPT.md)** (3 bảng: GPT Hydro · GPT LineVue · GPT vs Qwen; chấm lại 0 USD bằng [ra_soat/](ra_soat/)). Ý chính (V1):
- **Hydro — cùng 31 khung, cùng thước, IoU 0,5:** prompt cũ (GPT-6 Astra) R 0,43 / P 0,77 vs E1 v2.2 R 0,36 / P 0,53 → recall gần nhau; số "tốt hơn" trước đây chủ yếu do **bộ khung khác** (G-579 = 441 box / 29 lỗi vật lý).
- **Spaced strand gần 0 ở mọi VLM, mọi prompt** (GPT 0–0,15 · Qwen ≤ 0,08; prompt cũ có nêu tên lớp vẫn 0,15); RF-DETR train 0,63–0,83; SAM 3 từ box chuyên gia chỉ 0,29 → **giới hạn VLM với chuẩn vẽ chuyên gia, không phải prompt**.
- **LineVue:** prompt ảnh hưởng mạnh (v2.2 → v2.3 R 0,10 → 0,26); số vết LineVue trước đây đều trên nhãn v1.5 → KHOÁ QĐ 92.
- **GPT > Qwen** ở mọi phép so cùng tập (Hydro 72–74 vs 22–33 F1; LineVue báo nhầm ảnh tốt 0,40 vs 1,00).

![4 khung H20 có spaced strand — xanh lá đậm = box chuyên gia spaced · xanh nhạt = lỗi khác · đỏ = GPT A-box (LVL-EXP-037)](figs/h20_spaced_4_khung.jpg)

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.4 | 2026-11-03 | ★ điểm 5 thêm dòng **ALN-EXP-020** (Gate 3, QĐ 101): RF-DETR Hydro có chuẩn hoá vẫn KHÔNG TÍN HIỆU trên LineVue |
| v1.3 | 2026-11-03 | (Andy #820–#821 "phần này trước kia đã train … cập nhật toàn bộ vào lưu đồ và báo cáo … cả đường link") ★ điểm 5 thêm 2 dòng: **model nền Hydro LVL-EXP-010** (số + link README / báo cáo / eval / checkpoint + hình theo lớp) và **dùng thẳng thất bại** (LVL-EXP-038 S6) · ghi checkpoint Hydro không khoá → ứng viên Gate 3 · QĐ 100 |
| v1.2 | 2026-11-03 | (Andy #804 "rà lại toàn bộ báo cáo các kết quả trước đây khi viết trích vào có hình ảnh và link trace") phần ★ viết lại thành 6 mục, mỗi mục bảng số + **link trace** về README / báo cáo gốc + **hình gốc** (9 hình, tệp `nguon_*`; hình LVL v1.5 ghi KHOÁ QĐ 92) · sửa cỡ sợi LineVue theo hình EXP-000 (~56–74 px, V3) |
| v1.1 | 2026-11-03 | (Andy #803) phần **★ 6 điểm nhấn mạnh** đầu báo cáo (spaced Hydro · prompt + xước nhỏ LineVue · trần ~44 % 🔒 · thuộc tính M2 FAIL · RF-DETR bù 🔒 RPT-033 · khoảng cách chuẩn + đề xuất train) · **Phụ lục B** nguyên văn 4 prompt · số LVL v1.5 trích có nhãn KHOÁ QĐ 92 theo yêu cầu Andy |
| v1.0 | 2026-11-03 | **DONE — báo cáo khép bước 6 (QĐ 99**, Andy #801): phần "KHÉP BƯỚC 6" đầu báo cáo (kết luận cuối · Hydro GPT vs RF-DETR · chi phí · bài học · chuyển Gate 2) |
| v0.6 | 2026-11-03 | (Andy #799 "viết báo cáo cập nhật hình ảnh và bài học vào", phiên 17) §4d prompt mở EXP-037 (QĐ 98) + hình `lv_3_prompt.png` · §6c bài học 5 điểm · §7d kế hoạch đề xuất (không làm v2.4, sang E2 / E3 bấm giờ, spaced → detector) · đính chính §1 ý 3, §6 A, §6 v0.1 ý 2 (prompt không phải nguyên nhân chính) |
| v0.5 | 2026-11-03 | (Andy #794, phiên 17) §7c + Phụ lục A rà soát GPT / Qwen / prompt trên Hydro + LineVue (chấm lại dự đoán đã lưu, 0 USD) · hình 4 khung spaced H20 · số LVL-RPT-011 theo lớp |
| v0.4 | 2026-11-03 | (Andy #791) §3b lịch sử prompt v1 → v2.4 dự thảo: sha, quyết định, nơi dùng (kiểm từ log), thay đổi, nguyên văn từng bản · xác nhận LV + Hydro lượt chính cùng prompt v2.2 · lưu GPT lượt 6 "nới có kiểm soát" (`ALN-CONS-041/gpt_20261103_thu_noi_prompt.md`) |
| v0.3 | 2026-11-03 | (Andy #787–#788) §0 tổng hợp tư vấn + nhận xét (GPT lượt 1–5, **Copilot**, Andy) + so GPT ↔ Copilot · §5a xung đột prompt ↔ taxonomy · §7 kế hoạch 8 bước theo thứ tự GPT lượt 5 + 2 điểm Claude thêm · nguyên văn GPT lượt 5 lưu `ALN-CONS-041/gpt_20261103_ket_qua_e1.md` |
| v0.2 | 2026-11-03 | + khám phá v2.3 (§4b) · E1-HY chẩn đoán (§4c) · tóm tắt 3 phần · nhận định A–D · đề xuất viết lại · đổi key API |
| v0.1 | 2026-11-03 | Báo cáo giữa kỳ (Andy #779): E1-LV lượt chính · CA-024 · tiến độ dừng do hết tiền API · nhận định · 6 đề xuất. Hình: [ve.py](ve.py) |
