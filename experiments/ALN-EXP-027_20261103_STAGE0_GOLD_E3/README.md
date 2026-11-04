# ALN-EXP-027 — Bước 2a: chấm nháp Stage 0 trên gold E3 (RF-DETR khởi tạo Hydro 1 lớp / Hydro 7 lớp / COCO · GPT v2.3 · gộp U2) — ô 5 slide 1 "Good enough?"
ID: ALN-EXP-027 | Version: v1.2 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-S1-004, SRS-S1-008, SRS-CS-011 · kế hoạch [§00e bước 2a / §00b P5](../../docs/records/Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) (QĐ 112) · [ALN-RPT-016](../../docs/records/reports/ALN-RPT-016_20261103_STAGE0_CHAY_LAI_PHUONG_AN/README.md) phương án B · [ALN-EXP-026](../ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/README.md) (khởi tạo Hydro VỮNG) · [ALN-RPT-018](../../docs/records/reports/ALN-RPT-018_20261103_NGHIEM_THU_KHOA_GOLD_E3/README.md) (khoá gold E3) | Bước pipeline: 8 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-027 -- python experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/s0.py --buoc <dai_cap|train|gpt|cham>` | Phần nặng: `runs/ALN-EXP-027/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-156** | Train gộp nguồn? **KHÔNG** (chỉ nhãn LineVue pilot; Hydro chỉ qua trọng số khởi tạo) | Chỉ số chính: **R ghép tâm + R @ IoU 0,3** của nháp trên gold E3 (60 vết), P đi kèm
Stage: 0

<!-- Andy phiên 19 #957 soạn · #960 "ả lời 5 câu ở §7 rồi duyệt README ok" → QĐ 118 APPROVED, §7 theo khuyến nghị. -->

## 1. Mục tiêu
Ô 5 slide 1 James — **nháp Stage 0 có "đủ tốt" chưa** — đo trên ảnh **chưa từng train, Andy vẽ mù** (gold E3, 20 ảnh / 60 vết / 14 lượt quay), không phải trên pilot đã dùng chọn cách làm.
- **Q1 (cổng ô 5):** nháp tốt nhất đạt ngưỡng YES / NO Andy chốt trước (§2) không → YES: sang Stage 1 (sửa nháp, bước 2b đo giờ) · NO: Stage 1 vẫn chạy nhưng nháp chỉ là gợi ý, ưu tiên thêm nhãn (đường học P6).
- **Q2:** nguồn nháp nào tốt nhất trên gold — RF-DETR (Hydro 1 lớp / Hydro 7 lớp / COCO) · GPT-6.1 Sol v2.3 zero-shot · gộp U2 (GPT + RF-DETR) → trả lời luôn câu §00f "GPT nối tiếp hay gộp".
- **Q3 (phụ):** số trên pilot (EXP-021 … 026) có **giữ** khi sang ảnh độc lập không (pilot: Hydro 1 lớp R @ 0,3 0,56 · GPT v2.3 0,33).

**Phạm vi (QĐ 117, Andy #959 "20 ảnh (60 vết) đủ để mở cổng Stage 0 làm trước và sau này hiệu chỉnh sau"):** 20 ảnh / 60 vết chỉ dùng **mở cổng Stage 0**. **Không** chốt kiến trúc dài hạn (khởi tạo, 1 / 7 lớp, gộp GPT) từ thí nghiệm này — KTC rộng, welded 3 vết, deposit 7 vết. Mở rộng gold + hiệu chỉnh kết luận ở **ALN-164** (gold đợt 2: A vẽ thêm từ 1.544 ảnh chưa xem · B lượt quay `_09` / `_14` độc lập theo video) và đường học P6.

## 2. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy — không sửa sau)
**Đã thử trước đây?** Pilot (khám phá, QĐ 102): EXP-021 (COCO, R @ 0,3 0,33) · EXP-022 / 026 (Hydro 1 lớp 0,56 · Hydro 7 lớp 0,53 · COCO 0,44, 3 seed) · EXP-023 (gộp GPT + RF-DETR chỉ bổ trợ khi RF-DETR yếu) · E1 / EXP-019 (GPT v2.3 pilot R 0,26 – 0,33). **Chưa từng** chấm trên gold LineVue độc lập.

**Nguồn nháp (5 nhánh):**
| Nhánh | Model / cách | Train trên | Ghi chú |
|---|---|---|---|
| **R1 (chính)** | RF-DETR Small ô dải 512, khởi tạo **Hydro 1 lớp** (CAL, sha `df4ef674…`) | **23 ảnh pilot** (25 − P17 / P19, QĐ 114) · toàn bộ, không fold | đề xuất chính từ EXP-026 |
| R7 | như R1, khởi tạo **Hydro 7 lớp** (LVL-EXP-010 `box_s0`, sha `1465e0c2…`) **có `num_classes` = đầu phân lớp mới** | như R1 | đối chứng công bằng — bỏ yếu tố nhiễu "giữ đầu 7 lớp" của EXP-022 / 026 (§6 EXP-026) |
| R0 | như R1, khởi tạo **COCO** | như R1 | mốc |
| G | GPT-6.1 Sol **v2.3** zero-shot, dải cáp ×1 (prompt khoá E1, sha `cd98bbdb…`) | — | ~0,2 USD · 20 ảnh |
| U2 | gộp G + nhánh RF-DETR tốt nhất **trên pilot** (R1 nếu không có gì khác) — GPT ưu tiên, IoMin | — | luật gộp EXP-023 |
| R1+E2 (phụ, QĐ 118) | như R1 | **23 ảnh pilot + 10 ảnh E2** (27 box, 0 ảnh cùng cụm gold) = 33 ảnh | thêm nhãn lên bao nhiêu — không dùng cho cổng |
Mỗi nhánh RF-DETR × **3 seed** (0 / 1 / 2) → báo trung bình + min–max; công thức EXP-021 / 026 giữ nguyên (15 epoch, batch 2 × 8, lr 1e-4, checkpoint cuối).

**Cách lấy nháp (chốt trước, chọn trên pilot — không chọn trên gold, R26):** điểm làm việc (cổng ảnh · ngưỡng điểm · top K · IoMin) chọn bằng dự đoán **đã có** của EXP-026 seed 0–1 trên 5 fold pilot: **tối đa hoá R ghép tâm với P ≥ P mặc định** (cổng 0,3 · IoMin 0,5 · top 10); cấu hình chọn được ghi vào `config.yaml` + sha **trước** khi chạy `cham`. Báo thêm điểm mặc định để so.

**Thước (chốt):** thước E1 khoá b3 (IoU 0,3 / 0,5 + ghép tâm 1–1, 20 `bat_dinh` ignore, vết < 20 px theo cạnh ngắn `obb`) trên **60 vết gold E3** · **thêm thước có box xoay** (32 % vết E3 xoay): (a) tâm box máy nằm trong `obb` · (b) IoU đa giác box máy ↔ `obb` ≥ 0,3 — báo song song, không thay thước chính.
**Đo:** R ghép tâm · R @ 0,3 · R @ 0,5 · P · box / ảnh · box trên ảnh sạch (E3 có **1** ảnh sạch — xu hướng) · theo lớp (crushed 26 · long scratch 24 · deposit 7 · welded 3) · theo cỡ (< 20 px) · KTC 95 % bootstrap **theo lượt quay** (14), 2.000 lần.

**Mức ghi trước — Q1 cổng ô 5 (ANDY CHỐT trước khi chấm):**
| Kết luận | Luật (đề xuất Claude, V3 — chưa có căn cứ đo; Andy sửa / chốt) |
|---|---|
| **YES** | nháp tốt nhất: **R ghép tâm ≥ 0,70** **và** **R @ 0,3 ≥ 0,40** (trung bình 3 seed nếu RF-DETR) **và** cận dưới KTC R ghép tâm ≥ 0,55 |
| **NO** | R ghép tâm < 0,55 hoặc R @ 0,3 < 0,30 |
| **CHƯA RÕ** | còn lại (KTC chồng ngưỡng) → bước 2b đo giờ quyết |
**Q2:** nhánh A hơn B khi chênh R ghép tâm ≥ 0,05 **và** cùng chiều ở 3 seed (RF-DETR); còn lại NGANG → chọn theo P / box ảnh sạch (như EXP-026).

**Kiểm (E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | vết gold E3 (60); vết < 20 px theo cạnh ngắn `obb`; 20 `bat_dinh` ignore |
| Cách ghép (BH-M2) | ghép tâm 1–1 (chính) + IoU 0,3 / 0,5 (phụ) + thước box xoay (phụ) |
| IoU + lý do (BH-M3) | 0,3 cho vết mảnh dài (box máy hẹp hơn vết xiên); 0,5 để so EXP cũ |
| Nguồn gốc thước (BH-M4) | Andy vẽ mù CVAT task 50, không đề xuất máy, khoá sha `86e6344f…` |
| Luật 3 trạng thái + KTC (BH-M5) | YES / NO / CHƯA RÕ ở bảng trên; KTC bootstrap theo lượt quay |
| Chọn cấu hình trên tập nào; gold đọc mấy lần (BH-M7 / M8) | chọn trên 5 fold pilot (EXP-026); gold E3 **chấm 1 lượt chính thức**, mọi lần đọc ghi sổ (LG-5, `score_decision` — cấu hình đổi sau khi đọc → cờ `changed_after_read` hiện trong báo cáo) |
| Giao nhau train ↔ kiểm (BH-D3 / M9) | guard `preflight('train', images=…)` + `dataset_dir=` trước dựng tập / `.train(` (FID-013 v1.2): **0 ảnh gold / cùng cụm khung gold** trong 23 ảnh train — đỏ thì dừng; `data_table --check` 0 |
| GPU dài: thử khô (BH-P3) | thử khô 1 epoch 1 nhánh trước; ghi `train_info.json` dần, chạy tiếp được |
| Số trích EXP khác (BH-R8) | EXP-026 `run-20261103t220250z-ce0a63` · EXP-022 / 023 v1.x · EXP-019 v1.1 |

**Chi phí:** GPT ~0,2 USD (20 ảnh ×1, trần 0,5 USD) · GPU: dải cáp Qwen + SAM 3 cho 20 ảnh E3 ~5 phút + 9 lượt train × ~8 phút ≈ **1,2–1,5 giờ** · **ổ D cần ≥ 15 GB trống** (9 lượt × ~1,3 GB checkpoint; xoá `checkpoint_N.ckpt` giữa chừng sau mỗi lượt — chỉ giữ `last.ckpt`).

## 3. Cách chạy
1. `--buoc dai_cap`: dải cáp 20 ảnh E3 (Qwen3-VL 2B box → SAM 3 mask → crop, cùng cách EXP-019 / 015) → Andy xem hình kiểm dải (như E1).
2. `--buoc train`: dựng ô 23 ảnh pilot (guard trước) → 3 nhánh × 3 seed.
3. `--buoc gpt`: GPT v2.3 trên dải cáp 20 ảnh E3 (prompt khoá, không ảnh mẫu từ cụm gold — R30).
4. `--buoc cham`: dự đoán 20 ảnh E3 → lấy nháp theo điểm làm việc đã chốt → gộp U2 → chấm → `ket_qua.json` (có `limitations: [CUNG_VIDEO_KHAC_KHUNG]`) + hình (cột theo nhánh · box trên ảnh thật có `obb`).
Dữ liệu: ALN-DS-003 · nhãn train `runs/ALN-044/cvat/vong1_khoa_20261103_b3.json` (sha `91c6fae6…`) · gold `runs/ALN-135/cvat/e3_khoa_20261103.json` (sha `86e6344f…`).

## 4. Kết quả
**Nhật ký chạy (V0):**
- `--buoc diem` (`run-20261103t235212z-5e5d54`): điểm làm việc chọn trên dự đoán EXP-026 seed 0–1 (pilot) = **mặc định** — cổng 0,3 · không ngưỡng box · top 10 · IoMin 0,5 (R tâm 0,746 · P 0,248 trên pilot); không cấu hình nào trong lưới vừa giữ P ≥ mặc định vừa tăng R tâm. `runs/ALN-EXP-027/diem_lam_viec.json`.
- `--buoc thu_kho` (`…235246z-af8c8f`): 1 epoch Hydro 1 lớp p23 — 23 ảnh (guard `preflight` qua, không P17 / P19), 78 ô train / 136 box, 9 ô lặp lớp hiếm, 27 s, VRAM 2,8 GB.
- `--buoc train` (`…235346z-0911fa`): đang chạy 9 lượt p23.
- `--buoc train` (`…235346z-0911fa`) **XONG 9 / 9** (p23 × hydro1 / hydro7 / coco × seed 0–2, 15 epoch, ~5–6 phút / lượt, VRAM đỉnh ~4,6 GB, xong 19:42 giờ máy); p23e2 bỏ qua vì chưa có dải cáp E2.
- `--buoc dai_cap` (`run-20261104t011150z-77bd96`) **XONG 30 / 30** (20 E3 + 10 E2) sau khi GPU rảnh (0,9 GB dùng trước khi chạy; VRAM đỉnh 4.437 MB): 0 ảnh có cờ · 0 mask chạm biên crop · SAM 3 iou 0,958–0,995 · `runs/ALN-EXP-027/dai_cap/kiem_25_dai_cap.png` (tên tệp + dòng in "25 dải" là chữ cứng từ code E1 — thật 30). 3 ảnh "cắt 1 box": E3-03 welded 66 % trong crop · E3-08 welded 87 % trong crop (box welded rộng hơn dải cáp, tâm vẫn trong) · E3-14 box cắt là `bat_dinh` (ignore). Chờ Andy xem hình trước `gpt` / `cham`.
- `--buoc dai_cap` (lần đầu): **chưa xong.** Máy 2026-11-03: transformers 5.14 nạp Qwen thẳng lên cuda chết native (0xC0000005); vá trong `s0.py` = nạp CPU rồi `.to(cuda)` (cùng trọng số fp16, cùng GPU suy luận — không đổi phương pháp) → nạp được nhưng suy luận báo `CUDA error: unknown error`; GPU tự kiểm (matmul) vẫn tốt → nghi thiếu VRAM (model 3,96 GB + desktop ~1,1 GB / 6 GB). Chạy lại khi GPU rảnh (sau train) + đóng app dùng GPU; không đổi `max_pixels` (khoá E1).
- `--buoc train` p23e2 (`run-20261104t013054z-98cab7`, Start-Process tách riêng): 3 / 3 lượt Hydro 1 lớp trên 33 ảnh (23 pilot + 10 E2).
- `--buoc gpt` (`run-20261104t013105z-dc5948`): 20 / 20 dải E3, **0,160 USD** (giá V2 chưa xác nhận).
- `--buoc cham` lần 1 (`run-20261104t015043z-c7e02f`) **FAILED** sau khi đã đọc gold (ghi `runs/ALN-EXP-027/so_doc_gold.jsonl`): `KeyError: 'yes'` — YAML đọc khoá `yes` / `no` thành boolean. Sửa: chỉ thêm nháy cho 2 khoá trong `config.yaml` (ngưỡng **không đổi**: YES 0,70 / 0,40 / 0,55 · NO 0,55 / 0,30); chưa in số nào trước khi lỗi. Lần 2 (`run-20261104t015157z-33f1fa`) **COMPLETED** → `ket_qua.json`. Sổ đọc gold: 2 dòng, cùng gold sha + điểm làm việc, khác config sha chỉ do sửa nháy.

**Kết quả trên gold E3 (V0 — 20 ảnh / 60 vết, điểm làm việc mặc định; RF-DETR = trung bình 3 seed [min–max]):**
| Nhánh | R ghép tâm | KTC dưới R tâm (TB) | R @ 0,3 | R @ 0,5 | P @ 0,3 | box / ảnh | box trên 4 ảnh không có vết lớp | R tâm ∈ obb |
|---|---|---|---|---|---|---|---|---|
| RF-DETR COCO | 0,433 [0,40–0,48] | 0,250 | 0,261 | 0,144 | 0,162 | 5,1 | 13,0 | 0,400 |
| RF-DETR Hydro 7 lớp | 0,567 [0,50–0,65] | 0,376 | 0,400 | 0,250 | 0,189 | 6,8 | 26,7 | 0,539 |
| RF-DETR Hydro 1 lớp (R1) | 0,567 [0,52–0,63] | 0,355 | 0,422 | 0,283 | 0,226 | 6,0 | 23,3 | 0,533 |
| GPT v2.3 (1 lượt) | 0,550 | 0,466 | 0,367 | 0,283 | **0,328** | 3,7 | 14,0 | 0,517 |
| **Gộp U2 GPT + Hydro 1** | **0,722 [0,72–0,73]** | **0,615** | **0,517** | **0,378** | 0,237 | 7,1 | 29,7 | **0,700** |
| *phụ:* Hydro 1 + E2 (33 ảnh) | 0,628 [0,47–0,75] | 0,428 | 0,472 | 0,311 | 0,258 | 6,0 | 13,3 | 0,617 |

![Kết quả EXP-027](figs/exp027_ket_qua.png) — vẽ bằng [figs/ve_ket_qua.py](figs/ve_ket_qua.py)

**Box trên ảnh thật (6 ảnh gold E3 × 3 nguồn, seed 0, điểm làm việc đã chốt):** xanh lá = vết Andy (gold, box xoay vẽ đúng `obb`) · xanh dương = nháp khớp vết (IoU ≥ 0,3) · đỏ = nháp không khớp · vàng = bất định.

![6 ảnh gold E3 × GPT / RF-DETR Hydro 1 / gộp U2](figs/anh_that_e3.jpg) — vẽ bằng [figs/ve_anh_that.py](figs/ve_anh_that.py)

Đọc hình (V1, Claude nhìn — 6 ảnh, không thay số §4):
- **E3-16 (ảnh sạch thật):** GPT vẽ **5 box sai** (vệt sáng / bóng trên sợi); RF-DETR **0 box** (cổng ảnh 0,3 chặn); gộp U2 **kế thừa nguyên 5 box sai của GPT** → nguồn chính của "box trên ảnh không có vết".
- **E3-05 (một vệt đen dài):** GPT **1 box đúng, 0 sai**; RF-DETR bắt đúng nhưng thêm ~8 box nhỏ sai quanh vệt → P thấp của RF-DETR là **box nhỏ thừa**.
- **E3-01 (9 vết mảnh):** RF-DETR và gộp bắt được nhiều vết mảnh dọc sợi hơn GPT; GPT vẽ box rộng hơn vết.
- **E3-03 (welded + xước chéo):** cả 3 nguồn lệch hình — box thẳng không ôm được vết xiên dài (giải thích R @ 0,5 thấp, R tâm cao).
- **E3-17 / E3-18 (cáp to 490 px):** GPT bắt vùng xước rộng E3-18 (1 box to), RF-DETR bỏ sót; gộp giữ được cả hai → minh hoạ vì sao gộp > mỗi nguồn.

**Theo lớp (R ghép tâm, seed 0):** gộp U2 — crushed 17 / 26 · long scratch 20 / 24 · deposit 3 / 7 · welded 3 / 3 · Hydro 1 — 12 / 26 · 17 / 24 · 2 / 7 · 2 / 3 · GPT — 10 / 26 · 18 / 24 · 2 / 7 · 3 / 3. **Vết < 20 px (19 vết):** gộp U2 13 / 19 (tâm) · Hydro 1 11 / 19 · GPT 8 / 19.
**Theo seed (R tâm):** Hydro 1 0,550 / 0,517 / 0,633 · Hydro 7 0,550 / 0,650 / 0,500 · COCO 0,483 / 0,400 / 0,417 · gộp U2 0,717 / 0,717 / 0,733 · Hydro 1 + E2 0,750 / 0,667 / 0,467.
"Box trên ảnh không có vết lớp" = tổng box trên **4 ảnh** gold không có box lớp (E3-11 / 12 / 14 có `bat_dinh`, E3-16 sạch thật) — không phải 1 ảnh sạch như README ghi trước; chỉ xem xu hướng.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung (gom toàn kho, gap 30) — **không phải "độc lập theo video"**. Ảnh cùng cụm gold đã loại khỏi train (QĐ 114: P17 / P19 · CA-027); kiểm ở `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + guard `preflight('train', …)`. Trí nhớ người: Andy vẽ cả pilot lẫn E3 (bộ chặn không phủ).

## 5. Kết luận
> **[v1.2 — CA-029 / QĐ 119, 2026-11-04]** Cổng ở §2 lấy **R ghép tâm** làm số chính — **lệch QĐ 94 / CONS-040 X2** (ghép tâm chỉ chẩn đoán, **số chính IoU 0,5**). Số đã chạy **không sửa**. Theo IoU 0,5 (cùng `ket_qua.json`, TB 3 seed): **gộp U2 0,378** (0,367–0,383) · Hydro 1 0,283 · GPT 0,283 · Hydro 7 0,250 · COCO 0,144. QĐ 119 gọi kết luận là **"YES có giới hạn"**: nháp gộp đủ vết để người sửa; chưa chứng minh giảm giờ (Kinectrics đo); P 0,237. Ô "box trên ảnh không có vết lớp" = **tổng** trên 4 ảnh (~7,4 / ảnh). Leave-one-video-out: việc bổ sung (dự đoán đã lưu, chưa chạy).

**Q1 cổng ô 5: YES (theo luật ghi trước, sát ngưỡng).** Nháp tốt nhất = **gộp U2 (GPT v2.3 + RF-DETR Hydro 1 lớp)**: R ghép tâm **0,722** (≥ 0,70) · R @ 0,3 **0,517** (≥ 0,40) · KTC dưới R tâm **0,615** (≥ 0,55); ổn định qua 3 seed (0,717–0,733).
**Q2:** gộp U2 **HƠN** mọi nguồn đơn (cùng chiều 3 seed). Không nguồn đơn nào đạt YES: RF-DETR Hydro 1 / Hydro 7 0,567 · GPT 0,550 · COCO 0,433. Hydro 1 vs Hydro 7 **NGANG** (như EXP-026); khởi tạo Hydro > COCO (giữ khi sang gold).
**Q3:** số pilot **giữ** khi sang ảnh độc lập về khung: Hydro 1 R @ 0,3 pilot 0,56 → gold 0,42 (giảm); GPT v2.3 0,33 → 0,37 (giữ); gộp bổ trợ rõ hơn trên gold (+0,15 R tâm) so với pilot.
**Đọc kèm (bắt buộc):** P chỉ **0,24** (~3 / 4 box nháp là sai), ~7 box / ảnh, ~30 box trên 4 ảnh không có vết lớp → YES ở đây = **nháp tìm đủ vết để người sửa**, **chưa** chứng minh tiết kiệm giờ. R @ 0,5 chỉ 0,38 (box nháp lệch hình). → **Bước 2b (giờ người, F26) vẫn cần** để biết nháp có giúp nhanh hơn vẽ tay.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
1. **GPT và RF-DETR bắt vết khác nhau** → gộp mới vượt ngưỡng; đúng giả thuyết EXP-023 (bổ trợ) và trả lời §00f: ở Stage 0, **gộp** tốt hơn GPT nối tiếp riêng (về recall); cái giá là P thấp hơn GPT riêng (0,24 vs 0,33).
2. **Thêm 10 ảnh E2 vào train** nâng Hydro 1 từ 0,567 → 0,628 R tâm (deposit 2 / 7 → 7 / 7 ở seed 0) nhưng dao động seed lớn (0,47–0,75) → thêm nhãn có ích, cần đường học (P6) để chắc.
3. **Giới hạn:** 20 ảnh / 60 vết, 14 lượt quay chung với pilot (`CUNG_VIDEO_KHAC_KHUNG`), welded 3 vết, deposit 7 vết → không chốt kiến trúc dài hạn (QĐ 117 → ALN-164 gold đợt 2). Dải cáp còn 8–27 % nền (Andy: tô nền → EXP-028, hoãn). GPT 1 lượt (không seed).
4. **Lỗi quy trình:** khoá YAML `yes` / `no` thành boolean → lượt `cham` 1 đọc gold rồi lỗi; ngưỡng không đổi, ghi sổ đọc. Bài học: khoá ngưỡng trong YAML luôn để trong nháy.
5. **Việc kế:** QĐ cổng ô 5 (Andy) → 2b: công cụ đẩy nháp vào CVAT + đếm thao tác (ALN-133) · README 2b (lô ~20 ảnh mới, bấm giờ vẽ tay + sửa nháp gộp U2) · FID-008 mask SAM 3.

## 7. Câu hỏi cho Andy — **ĐÃ TRẢ LỜI theo khuyến nghị (QĐ 118, Andy #960)**
1. **Ngưỡng YES / NO ô 5** (§2) — **đề xuất: R ghép tâm ≥ 0,70 và R @ 0,3 ≥ 0,40**, cận dưới KTC ≥ 0,55; Andy sửa số nếu muốn.
2. **Chi GPT ~0,2 USD** (trần 0,5 USD)? **Đề xuất có.**
3. **Có đưa E2 (10 ảnh / 27 box, 0 ảnh cùng cụm gold) vào train không?** Kế hoạch cũ ghi nhãn E2 chỉ đo giờ (QĐ 58 D-B). **Đề xuất: thêm 1 nhánh phụ R1+E2 (33 ảnh, 3 seed, +~25 phút GPU)** để thấy thêm nhãn lên bao nhiêu — nhánh chính vẫn 23 ảnh.
4. **R7 dùng đầu phân lớp mới** (khác EXP-022 / 026)? **Đề xuất có** — so 1 lớp vs 7 lớp công bằng.
5. **Dọn ổ D ≥ 15 GB** trước khi train: xoá `checkpoint_N.ckpt` giữa chừng EXP-021 / 022 / 025 / 026 (~21 GB, không script nào đọc; giữ `last.ckpt`)? **Đề xuất có.**

## 7b. Bổ sung CA-029 — số chính theo thước đúng (ALN-EXP-033, 2026-11-04)
Số trong README này **không sửa** (CA-029). Số cổng ô 5 theo QĐ 94 (**R box @ IoU 0,5**) đã được chấm lại trên **chính dự đoán đã lưu** bằng `score.py` FID-000 v0.9 ở [ALN-EXP-033](../ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/README.md) v1.0 §5: **U2 R box @ 0,5 = 0,378** (bỏ 1 lượt quay: 0,327–0,411) · P @ 0,5 = 0,174 · Hydro 1 0,283 / 0,153 · GPT v2.3 0,283 / 0,254. R @ 0,5 khớp tuyệt đối số `r05` ở §4. R ghép tâm (0,722) chỉ là **chẩn đoán**, không phải số cổng.

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-04 | CA-029 / QĐ 119: ghi lệch QĐ 94 (R tâm làm số cổng) + bảng IoU 0,5 + "YES có giới hạn" — không đổi số |
| v1.1 | 2026-11-04 | **DONE** — chạy đủ (train 9 + 3 · dải cáp 30 · GPT 0,16 USD · chấm): cổng ô 5 **YES** sát ngưỡng (gộp U2 R tâm 0,722 · R @ 0,3 0,517 · KTC dưới 0,615), P 0,24; lượt chấm 1 lỗi khoá YAML (ngưỡng không đổi) |
| v1.0 | 2026-11-03 | **APPROVED — QĐ 118** (Andy #960): §7 theo khuyến nghị — ngưỡng YES / NO như §2 · GPT ~0,2 USD · thêm nhánh phụ R1+E2 (33 ảnh) · R7 đầu mới · xoá `checkpoint_N.ckpt` |
| v0.2 | 2026-11-03 | Phạm vi QĐ 117: 20 ảnh chỉ mở cổng Stage 0, kiến trúc dài hạn + gold đợt 2 để sau (ALN-164) — vẫn DRAFT |
| v0.1 | 2026-11-03 | DRAFT (Andy phiên 19 #957) — chờ Andy duyệt (QĐ 109) + trả lời §7; chưa viết code, chưa chạy |
