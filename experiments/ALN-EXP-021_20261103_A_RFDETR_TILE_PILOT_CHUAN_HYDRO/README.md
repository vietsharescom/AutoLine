# ALN-EXP-021 — Thử nghiệm A: công thức LVL (RF-DETR Small, ô dải cáp độ phân giải gốc) trên nhãn LineVue Andy vẽ lại theo chuẩn Hydro — pilot T11, 5-fold theo video
ID: ALN-EXP-021 | Version: v1.4 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-S1-004, SRS-S1-008 · [ALN-RPT-014 v1.1](../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) §6–§7 · [LVL-EXP-056](../../../LineVue_Label/experiments/LVL-EXP-056_20261025_RFDETR_O_DAI_CAP_2X2/README.md) (công thức, chỉ đọc) · [ALN-EXP-019](../ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) (thước + hàm chấm + GPT đối chứng) · QĐ 97 | Bước pipeline: 10 (Stage 2 — thăm dò sớm) · song song Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-021 -- python experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/a.py --buoc <du_lieu|thu_kho|train|cham>` | Phần nặng: `runs/ALN-EXP-021/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-147** | Train gộp nguồn? **KHÔNG** (chỉ ảnh + nhãn LineVue pilot T11 chuẩn Hydro; **chưa dùng dữ liệu Hydro** — Andy #838) | Chỉ số chính: R ghép tâm + R / P @ IoU 0,3 và 0,5 (bỏ lớp), gộp 5 fold — đặt cạnh GPT E1 cùng ảnh

<!-- Andy #838: "autoline andy đã vẽ lại box mới theo chuẩn hydro. nếu áp dụng đúng những gì model và thuật toán đang làm trên linevue thì kết quả thế nào. chưa cần đề cập hydro dataset" · #840: "toàn bộ những đề xuất trên viết kế hoạch thử nghiệm. ưu tiên của andy trước" -->

## 1. Mục tiêu
LVL đạt kết quả trên xước nhỏ LineVue nhờ **(N1) học thẳng nhãn vết LineVue** + **(N2) ô dải cáp ở độ phân giải gốc** (RPT-014 §6). Nhãn LVL (v1.5) bị khoá (QĐ 92). AutoLine có nhãn mới chuẩn Hydro do Andy vẽ mù: pilot T11 (25 ảnh · 82 vết · 8 `bat_dinh` · 15 video, khoá b3).
- **Q1:** áp **đúng công thức LVL-EXP-056** lên nhãn chuẩn Hydro thì model **có học được** không (vết dài / mảnh, xước < 20 px)?
- **Q2:** so với GPT zero-shot E1 trên **đúng các ảnh kiểm**, model học từ ~20 ảnh hơn hay kém?
- **Q3:** code train theo ô trong AutoLine chạy thông (dùng lại cho Gate 4)?

**Không** phải số cuối: dữ liệu quá ít, 25 ảnh đã xem (khám phá — QĐ 97). Kết quả chỉ là **tín hiệu học được / không**, không chọn model, không thay Gate 4.

### 1b. Thuật toán · mục đích · kỳ vọng (Andy #843 "thử nghiệm này dùng thuật toán gì và mục đích hướng tới mong đợi sau thử nghiệm là gì")
**Thuật toán (4 bước):**
1. **Chuẩn bị ảnh:** cắt dải cáp (khung E1, lề 16 px) → chia dải thành **ô 512 × 512 độ phân giải gốc**, chồng 10 % — vết xước 13–20 px không bị thu còn 3–4 px như khi đưa cả ảnh (LVL-EXP-051 → 056).
2. **Model:** **RF-DETR Small** — detector transformer (backbone DINOv2 + đầu dò box kiểu DETR), khởi tạo trọng số COCO công khai, **train có giám sát trên box Andy vẽ** (chuẩn 7 lớp Hydro).
3. **Công thức train:** chép nguyên LVL-EXP-056 R1-tile (15 epoch · batch 2 × 8 · lr 1e-4 · lặp ảnh lớp hiếm).
4. **Suy luận:** dò từng ô → quy box về toạ độ ảnh gốc → gộp trùng (NMS) → chấm bằng thước + hàm chấm E1.

**Mục đích:** trả lời "**thuật toán này có hiệu quả trên dataset này không**" — (1) học được xước / crushed LineVue chuẩn Hydro không, kể cả vết < 20 px · (2) học từ ~20 ảnh đã hơn GPT zero-shot cùng ảnh chưa · (3) code train theo ô trong AutoLine chạy thông (dùng lại cho Stage 2).

**Kỳ vọng sau thử nghiệm (V3):**
| Kết quả | Nghĩa là | Việc tiếp |
|---|---|---|
| **Có hiệu quả** (R ghép tâm ≥ 2 × GPT, có bắt vết nhỏ) | thuật toán đúng hướng, chỉ cần thêm nhãn | ưu tiên gom nhãn Stage 1 tới ~170 ảnh → Gate 4 train thật |
| **Không hiệu quả** (R ≈ 0) | thiếu nhãn quá nặng, hoặc chuẩn Hydro khó học hơn nhãn v1.5 | phân tích nguyên nhân trước khi đổ công vào Stage 1 |
| **Chưa rõ** | 25 ảnh chưa đủ để thấy | thêm fold / chờ nhãn E2 + E3 |

Dự đoán: ~20 ảnh / ~65 vết mỗi fold → nhiều khả năng **chưa rõ hoặc tín hiệu yếu** (mốc 🔒 LVL: 41 ảnh rất thấp, 85 ảnh mới khá). Dù kết quả nào cũng có ích: biết **cần bao nhiêu nhãn** + có sẵn code cho Stage 2.

## 2. Kế hoạch (v0.2 — theo Andy #842: "chỉ cần đủ đánh giá có xu hướng là ngừng · không có luật nào chặn làm ảnh hưởng chỉ số kết quả đo · mục đích biết thuật toán này có hiệu quả trên dataset này không")
**Nguyên tắc:** không có luật nào **hạn chế** model hay **cắt** kết quả. Các chỉ số dưới đây chỉ là **cách đo** (báo nhiều thước để thấy rõ), không phải điều kiện chặn.

**Chia:** 5-fold **theo video** (15 video → 3 video / fold; seed 20261111). Đây là thứ **duy nhất giữ lại**, và không phải để hạ số: khung liền kề cùng video gần như trùng nhau (LVL: 75 % cặp liền kề gần trùng), chia ngẫu nhiên theo ảnh thì model chỉ "nhớ" ảnh gần giống → số cao giả, **không trả lời** được "thuật toán có hiệu quả trên ảnh mới không". Andy muốn bỏ cả điều này → báo thêm 1 lượt chia ngẫu nhiên theo ảnh, ghi rõ là cận trên.

**Nhánh:** **T1** (lớp Hydro có trong pilot) chính · **T0** (1 lớp `defect`) chỉ chạy nếu T1 cho xu hướng mập mờ.

**Công thức = LVL-EXP-056 R1-tile** (`config.yaml` LVL, đọc 2026-11-03): RF-DETR Small · COCO `models/pretrain/rf-detr-small.pth` · ô 512 × 512 độ phân giải gốc dọc dải cáp E1 (lề 16), chồng 10 %, giữ box ≥ 50 % trong ô · 15 epoch · batch 2 × accum 8 · lr 1e-4 · lặp ảnh lớp hiếm (< 30 box → ×2) · seed 0.

**Không cắt kết quả:**
- Giữ **mọi box** score ≥ 0,01 (không giới hạn top 10); báo đường **R / P theo ngưỡng score** và theo số nháp / ảnh (1, 3, 5, 10, tất cả).
- Báo **cả checkpoint cuối lẫn checkpoint tốt nhất** (best ghi rõ "lạc quan — chọn trên tập kiểm").
- Báo **ngưỡng score tốt nhất** trên tập kiểm (cận trên, ghi rõ) bên cạnh ngưỡng cố định 0,35.

**Đo (cùng một lần chạy, nhiều thước):** R ghép tâm · R / P @ IoU 0,1 · 0,3 · 0,5 · tỉ lệ diện tích box / vết · R theo cạnh ngắn (< 20 / 20–40 / > 40 px) · theo lớp · đặt cạnh **GPT E1 cùng ảnh** (v2.2 / mở / v2.3, 0 USD).

**Dừng khi thấy xu hướng (Andy #842):**
| Bước | Chạy | Dừng nếu | Tiếp nếu |
|---|---|---|---|
| S1 | thử khô 2 epoch (kiểm ô → ảnh gốc ≤ 1 px, đường ống chạy) | lỗi kỹ thuật → sửa | ổn |
| S2 | **fold 1** đủ 15 epoch (~5 phút) | xu hướng **rõ**: R ghép tâm ≥ 2 × GPT v2.2 cùng ảnh, **hoặc** ≈ 0 (< 0,05) | còn mập mờ |
| S3 | thêm fold 2–3 | 3 fold cùng chiều | còn mập mờ |
| S4 | đủ 5 fold (+ T0, + chia ngẫu nhiên nếu cần) | — | — |

**Kết luận viết:** "thuật toán **có / không / chưa rõ** hiệu quả trên dataset này" + các số trên + số fold đã chạy. Không gọi là số cuối (dữ liệu ít, 25 ảnh đã xem — QĐ 97).

**Kiểm theo bài học LVL (AIMS E11) — chỉ ghi để đọc số cho đúng, không chặn:**
| Ô | Điền |
|---|---|
| Đơn vị đếm (BH-M1) | 82 vết b3 · 8 `bat_dinh` = ignore (luật E1) · 18 vết cạnh ngắn < 20 px báo riêng |
| Cách ghép (BH-M2 / M3) | hàm chấm E1 (`tim_vung.cham_anh`), IoU 0,1 / 0,3 / 0,5 + ghép tâm + diện tích box / vết |
| Nguồn gốc thước (BH-M4) | Andy vẽ mù chuẩn Hydro (b3 `91c6fae6…`) |
| Chọn trên tập kiểm (BH-M7 / M8) | có báo số chọn trên tập kiểm (best checkpoint, ngưỡng tốt nhất) — **ghi nhãn "lạc quan"**, đặt cạnh số không chọn |
| Giao nhau train ↔ kiểm (BH-D3) | 0 video chung (chia theo video); lượt chia ngẫu nhiên nếu có ghi "cận trên" |
| Số trích (BH-R8) | LVL-EXP-051 / 056 (🔒 mốc ước) · ALN-EXP-019 §4 |

**Pilot làm train (QĐ 102, Andy #842):** được — mục đích là biết thuật toán có hiệu quả, không giữ pilot làm thước sạch cho EXP này.

## 3. Cách chạy
- **Dữ liệu:** `runs/ALN-044/cvat/vong1_khoa_20261103_b3.json` (sha `91c6fae6…`) · danh sách pilot `runs/ALN-044/pilot/danh_sach.json` (sha `87bec595…`) · khung dải `runs/ALN-EXP-019/dai_cap/dai_cap.json` · ảnh `data/raw/linevue`.
- **Box xoay → huấn luyện:** AABB bao box xoay (như E1) · ô 512 cắt dọc dải; box cắt qua ô giữ khi ≥ 50 % diện tích (luật EXP-056 `min_box_frac`).
- **Bước:** `du_lieu` (chia fold + ô + COCO) → `thu_kho` (2 epoch, kiểm ô → gốc) → `train --fold k` (theo bảng dừng S2–S4) → `cham` (gộp các fold đã chạy, đối chứng GPT, hình).
- **Đầu ra:** `runs/ALN-EXP-021/fold_*/` · `ket_qua.json` · hình: R / IoU theo nhánh vs GPT · R theo cạnh ngắn · 6 ảnh (Andy · model · GPT).
- Chi phí: **0 USD** · ~5 phút GPU / fold (dừng sớm khi thấy xu hướng; tối đa ~1 giờ).

## 4. Kết quả (V0 — `runs/ALN-EXP-021/ket_qua_T1_f123.json`, chép [ket_qua_T1_f123.json](ket_qua_T1_f123.json); dữ liệu `…134002z-b6bfe2` · thử khô `…134013z-4ea019` · train fold 1 `…134119z-d34cb5` · chấm fold 1 `…134646z-a5ca41` · train fold 2–3 + chấm 1–3: hai lượt sau trong `runs/ALN-EXP-021/`)
**Đã chạy theo bảng dừng:** S1 thử khô ĐẠT (ô → ảnh gốc lệch **0,0 px**; 2 epoch 47 s, VRAM 3,7 GB) · S2 fold 1 (4 ảnh / 8 vết — quá ít) → CHƯA RÕ · **S3 fold 1–3: 15 ảnh kiểm / 43 vết / 9 video, không chung video với train → xu hướng rõ, dừng** (QĐ 102). Fold 4–5 và nhánh T0 **không chạy**. Mỗi fold train ~20 ảnh (63–108 ô) · 15 epoch ~5 phút · 0 USD.

| Fold 1–3 (15 ảnh / 43 vết) · thước IoU 0,3 trừ cột tâm | P | R @ 0,3 | **R ghép tâm** | R vết < 20 px (tâm) | box / ảnh | diện tích box / vết |
|---|---|---|---|---|---|---|
| GPT v2.2 (E1) | 0,42 | 0,12 | 0,21 | 0 / 9 | 0,9 | — |
| GPT mở | 0,39 | 0,16 | 0,23 | 0 / 9 | 1,3 | — |
| GPT v2.3 | 0,23 | 0,33 | 0,53 | 4 / 9 | 4,3 | — |
| RF-DETR cuối · ngưỡng 0,35 | 0,25 | 0,09 | 0,19 | 0 / 9 | 1,1 | × 0,44 |
| RF-DETR cuối · ngưỡng 0,2 | 0,14 | 0,37 | 0,56 | 4 / 9 | 7,5 | × 0,99 |
| RF-DETR cuối · **top 5 / ảnh** | 0,11 | 0,19 | 0,35 | 1 / 9 | 5,0 | × 0,62 |
| RF-DETR cuối · **top 10 / ảnh** | 0,10 | **0,33** | **0,58** | 3 / 9 | 10 | × 0,69 |
| RF-DETR best · top 10 (**lạc quan** — chọn trên tập kiểm) | 0,16 | 0,53 | 0,74 | 7 / 9 | 10 | — |
IoU 0,5 · top 10 (cuối): R 0,16 · R tâm 0,58 (GPT v2.3 @ 0,5: R 0,26).

![RF-DETR học ~20 ảnh vs GPT zero-shot cùng 15 ảnh kiểm](figs/a_so_gpt.png)
![4 ảnh kiểm: xanh dương = Andy · đỏ = RF-DETR top 10 (checkpoint cuối)](figs/a_4_anh_top10.jpg)
Hình sinh bằng [figs/ve_a.py](figs/ve_a.py).

**Đọc (Claude, V1):**
1. **Model học được kiểu box chuẩn Hydro của Andy:** box **mảnh, chạy dọc sợi** (hình), diện tích box / vết × 0,6–1,0 — khác hẳn RF-DETR Hydro (EXP-020, box cả dải ~× 5) và GPT (box to quanh vết rõ).
2. **Chỉ với ~20 ảnh, recall ngang prompt GPT tốt nhất:** top 10 R tâm **0,58** / R @ 0,3 **0,33** ≈ GPT v2.3 (0,53 / 0,33); gấp ~2,8 lần GPT v2.2 (0,21). Bắt được **vết < 20 px** (3–4 / 9) — GPT v2.2 / mở bắt 0.
3. **Điểm yếu: độ tin cậy thấp + precision thấp.** Ở ngưỡng cố định 0,35 model gần như im lặng (1,1 box / ảnh, R tâm 0,19 ≈ GPT v2.2); muốn có recall phải lấy 5–10 nháp / ảnh → P 0,10–0,14 (GPT v2.3: 0,23). Đúng dấu hiệu **thiếu dữ liệu** (model chưa chắc).
4. **Còn dư địa:** checkpoint best (lạc quan, chọn trên tập kiểm) R tâm 0,74 / vết nhỏ 7 / 9 → các epoch giữa đã có lúc tốt hơn checkpoint cuối; với nhiều nhãn hơn, khoảng cách này thường thu hẹp (LVL-EXP-056: best vs cuối lệch ±0,16).
5. Theo luật trong code (ngưỡng cố định 0,35, cần ≥ 2 × GPT v2.2) kết luận tự động là "CHƯA RÕ"; theo mức ghi trước ở v0.1 (R tâm > GPT v2.2 **và** R @ 0,3 ≥ 0,15, ở top 10) là **CÓ TÍN HIỆU HỌC**. Hai cách đọc ghi cả, không chọn cách đẹp hơn.

### 4b. Vì sao P thấp — phân tích box sai + điểm tin cậy (Andy #848; offline trên dự đoán đã lưu, 0 USD — [phan_tich_fp.py](phan_tich_fp.py) → [phan_tich_fp.json](phan_tich_fp.json))
![Box sai đến từ đâu (trái) · điểm tin cậy box đúng vs sai (phải) — 15 ảnh kiểm, IoU 0,3](figs/fp_phan_tich.png)

| 15 ảnh kiểm (11 có vết · 4 sạch), IoU 0,3 | RF-DETR top 10 | GPT v2.3 |
|---|---|---|
| Box đúng (TP) | **14** | **14** |
| Box thừa / lệch **trên vết đã có** (tâm rơi vào vết) | 34 + 4 | 18 + 2 |
| Box trên **ảnh sạch** | **40** | 11 |
| Box trên **nền** (không chạm vết) | 48 | 17 |
| Box trong vùng bất định | 10 | 3 |
| Tổng box · P | 150 · **0,09** | 65 · **0,22** |
| P nếu bỏ box ảnh sạch | 0,13 | 0,26 |
| P nếu bỏ thêm box thừa trùng vết | 0,18 | 0,39 |

**Đọc (V1):**
1. **Cùng 14 vết tìm đúng — RF-DETR cần 150 box, GPT cần 65.** Recall ngang là thật; P thấp là do **thừa box**, không phải bắt kém hơn.
2. **~55 % box sai của RF-DETR là lỗi "cách lấy nháp", sửa được không cần train:** 40 box trên ảnh sạch (do **ép đủ 10 nháp / ảnh**) + 34 box thừa trên cùng vết (vết dài mảnh bị cắt thành nhiều box — NMS 0,5 không gộp được box dọc cùng sợi).
3. **~35 % là box trên nền** (48) — đây mới là lỗi "model chưa biết" → cần thêm nhãn / ảnh sạch làm mẫu âm.
4. **Điểm tin cậy tách đúng / sai yếu:** AUROC 0,73; trung vị box đúng 0,26 vs sai 0,22 — model chưa tự tin (ít dữ liệu) → hạ / nâng ngưỡng một mình không cứu được P.
5. **Ở cùng ngân sách box, GPT v2.3 vẫn hơn:** ~4–5 box / ảnh — GPT R @ 0,3 0,33 vs RF-DETR top 5 0,19. RF-DETR chỉ ngang khi lấy gấp đôi số box.

**Hệ quả:** nhận định "Recall tương đương GPT v2.3, Precision quá thấp để làm nháp; ủng hộ detector ở Stage 2, chưa đủ nhãn để thay GPT" **đúng** — và thêm: một nửa P thấp đến từ **cách lấy nháp** (ép top 10, gộp box trùng) → thử **L-b offline** (cổng ảnh sạch theo điểm, gộp box dọc cùng vết, số nháp theo điểm) trước khi kết luận cần bao nhiêu nhãn.

### 4c. L-b offline — đổi cách lấy nháp, không train (Andy #849 "L-b offline"; [lb.py](lb.py) → [lb.json](lb.json); 0 USD)
Trên dự đoán đã lưu (checkpoint cuối, fold 1–3, 15 ảnh / 43 vết, IoU 0,3). 15 biến thể **khai trước** + 4 biến thể **bổ sung sau khi xem số** (ghi rõ, chỉ để chẩn đoán). Chọn trên chính 15 ảnh kiểm → số tốt nhất là **lạc quan** (QĐ 102 khám phá).

![P–R các cách lấy nháp (cỡ chấm = box / ảnh) vs GPT v2.3](figs/lb_luoi.png)

| Cách lấy nháp | P | R @ 0,3 | R ghép tâm | box / ảnh | box trên ảnh sạch | vết < 20 px |
|---|---|---|---|---|---|---|
| V0 top 10 (mốc) | 0,10 | 0,33 | 0,58 | 10 | 40 | 3 / 9 |
| V1 ngưỡng 0,2 | 0,14 | 0,37 | 0,56 | 7,5 | 10 | 4 / 9 |
| V2 cổng ảnh 0,3 + top 10 | 0,16 | 0,30 | 0,51 | 6,0 | **0** | 3 / 9 |
| V3 gộp (IoMin + nối dọc sợi) top 10 | 0,05 | 0,09 | 0,28 | 6,5 | 21 | 0 / 9 |
| V4 cổng + gộp (mọi tổ hợp) | 0,05–0,08 | 0,05–0,07 | 0,19–0,26 | 1,7–4,2 | 0 | 0 / 9 |
| *bổ sung:* chỉ IoMin (không nối) top 10 | 0,11 | 0,37 | **0,67** | 10 | 40 | 4 / 9 |
| *bổ sung:* **cổng 0,3 + IoMin + top 10** | **0,18** | **0,35** | **0,60** | 6,0 | **0** | 4 / 9 |
| *bổ sung:* cổng 0,3 + ngưỡng 0,2 | 0,16 | 0,37 | 0,56 | 6,7 | 0 | 4 / 9 |
| GPT v2.3 (mốc) | 0,23 | 0,33 | 0,53 | 4,3 | 11 | 4 / 9 |

**Đọc (V1):**
1. **Cổng ảnh theo điểm** (ảnh có điểm cao nhất < 0,3 → không nháp) xoá **40 / 40 box trên ảnh sạch**, mất rất ít recall — sửa đúng lỗi "ép top 10".
2. **Bỏ box lồng / trùng (IoMin-NMS) tăng cả recall** (R tâm 0,58 → 0,67): chỗ trống trong top 10 được nhường cho vết khác.
3. **Nối box dọc sợi làm hỏng nặng** (P 0,10 → 0,05): Andy vẽ **từng đoạn vết mảnh riêng**, box nối thành dải dài không còn khớp — **không dùng cách nối**.
4. **Tổ hợp tốt nhất (cổng + IoMin, lạc quan):** P **0,10 → 0,18** (+75 %), R @ 0,3 0,33 → 0,35, 6 box / ảnh, 0 box ảnh sạch — **sát GPT v2.3** (P 0,23 · R 0,33 · 4,3 box) với recall nhỉnh hơn.
5. Phần còn lại của box sai chủ yếu là **box trên nền** → cần thêm nhãn / ảnh sạch làm mẫu âm (không sửa được bằng cách lấy nháp).

**Hệ quả:** cách lấy nháp mặc định cho RF-DETR khi áp dụng (QĐ 104): **cổng ảnh theo điểm + IoMin-NMS + top K**, không nối box; ngưỡng cổng chốt lại trên tập nhãn mới (không dùng 0,3 chọn ở đây làm số cuối).

## 5. Kết luận — ĐẠT mục đích (thấy xu hướng): thuật toán **CÓ TÍN HIỆU HỌC** trên dataset này
Trả lời câu Andy (#838 / #842): **công thức LVL (RF-DETR, ô dải cáp độ phân giải gốc) có hiệu quả trên nhãn LineVue chuẩn Hydro** — chỉ ~20 ảnh đã học đúng kiểu vết mảnh dọc sợi, recall ngang prompt GPT tốt nhất và bắt được vết nhỏ GPT bỏ sót. **Chưa đủ dùng làm nháp:** precision 0,10–0,14 ở mức recall đó, model chưa tự tin → cần thêm nhãn (mốc LVL: 45 → 85 ảnh còn tăng). Không phải số cuối (25 ảnh đã xem, 15 ảnh kiểm — QĐ 97 / 102).

**Hướng tiếp (QĐ 100 — chờ Andy):**
1. **Ưu tiên gom nhãn chuẩn Hydro** (E2 + E3 + lô Stage 1) — đòn bẩy rõ nhất; train lại cùng công thức ở các mốc ~50 / ~100 / ~170 ảnh để vẽ đường học (tập kiểm mới, không chung video).
2. **Cân nhắc RF-DETR làm nguồn nháp sớm** song song GPT khi đạt ~50 ảnh (bổ sung vết nhỏ GPT sót) — cần QĐ đổi bộ FINAL (cold start = GPT + người; detector ở Stage 2).
3. Không cần chạy fold 4–5 / T0 lúc này (xu hướng đã rõ).

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Vì sao không chọn phương án khác:** (a) **RF-DETR Hydro chạy thẳng** (EXP-020) — đã thử, KHÔNG TÍN HIỆU (box cả dải, R tâm 0,07) · (b) **GPT zero-shot làm nguồn nháp duy nhất** (E1 / EXP-019) — chỉ bắt vết to rõ, vết < 20 px ≈ 0 với v2.2 / prompt mở · (c) **đưa cả khung ảnh vào detector** — vết 13–20 px bị thu còn 3–4 px (LVL-EXP-051 → 056), nên chọn ô 512 độ phân giải gốc · (d) **dùng nhãn LVL v1.5** — khoá QĐ 92.
- **Bài học N1 + N2 của LVL đúng trên nhãn AutoLine:** học thẳng nhãn LineVue + ô độ phân giải gốc là thứ làm model "thấy" vết mảnh; model Hydro (EXP-020) và GPT không có hai điều này.
- **Ngưỡng score cố định không hợp model ít dữ liệu** (điểm tin cậy thấp) → báo theo top-K / đường ngưỡng mới thấy tín hiệu (QĐ 102 bỏ luật cắt là đúng).
- **Giới hạn:** 15 ảnh / 43 vết kiểm · 1 seed · 25 ảnh đã xem nhiều lần · số "best" chọn trên tập kiểm (lạc quan) · pilot hết vai thước sạch (QĐ 102).
- **Vì sao dừng ở 3 fold:** fold 1–3 cùng chiều (model ≈ GPT v2.3 recall, P thấp hơn); thêm 2 fold không đổi câu trả lời "có tín hiệu / cần thêm nhãn" (QĐ 102 "đủ xu hướng là ngừng").

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.4 | 2026-11-03 | Andy phiên 18 #859 "báo cáo file thử nghiệm tiếng việt đúng chuẩn": §6 đủ tên mục theo EXP_TEMPLATE + ý "vì sao không chọn phương án khác" (a)–(d) · xuất Word `ALN-EXP-021_BAO_CAO_THU_NGHIEM_v1.4.docx` (scripts/md2docx.py) |
| v1.3 | 2026-11-03 | Andy #849: §4c L-b offline — cổng ảnh + IoMin: P 0,10 → 0,18, R 0,35, 0 box ảnh sạch (sát GPT v2.3, lạc quan); nối box dọc sợi làm hỏng |
| v1.2 | 2026-11-03 | Andy #848: §4b phân tích box sai + điểm tin cậy (offline): cùng 14 TP như GPT v2.3 nhưng 150 vs 65 box; ~55 % FP do cách lấy nháp (ảnh sạch 40, trùng vết 34), ~35 % nền; AUROC điểm 0,73 |
| v1.1 | 2026-11-03 | **DONE** — fold 1–3 (15 ảnh / 43 vết) → **CÓ TÍN HIỆU HỌC**: top 10 R tâm 0,58 / R @ 0,3 0,33 ≈ GPT v2.3, vết < 20 px 3 / 9, box mảnh dọc sợi; P thấp 0,10 → cần thêm nhãn · dừng theo QĐ 102 · 2 hình |
| v1.0 | 2026-11-03 | **APPROVED — QĐ 103** (Andy #845 "approve chạy") · khoá `config.yaml` + `a.py` |
| v0.3 | 2026-11-03 | Andy #843–#844: §1b thuật toán · mục đích · kỳ vọng (bảng 3 kết quả → việc tiếp) |
| v0.2 | 2026-11-03 | Andy #842: bỏ mọi luật cắt kết quả (không top 10 cố định, báo cả checkpoint best / cuối + ngưỡng tốt nhất ghi "lạc quan"), **dừng khi thấy xu hướng** (fold 1 → 3 → 5), T1 chính / T0 nếu cần · QĐ 102 pilot được làm train |
| v0.1 | 2026-11-03 | Kế hoạch DRAFT (Andy #838 / #840 — ưu tiên Andy) · công thức chép LVL-EXP-056 · 5-fold theo video · 3 mức mô tả ghi trước · cần QĐ "pilot làm train thăm dò" |
