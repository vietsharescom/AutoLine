# ALN-EXP-027 — Bước 2a: chấm nháp Stage 0 trên gold E3 (RF-DETR khởi tạo Hydro 1 lớp / Hydro 7 lớp / COCO · GPT v2.3 · gộp U2) — ô 5 slide 1 "Good enough?"
ID: ALN-EXP-027 | Version: v1.0 | Status: APPROVED | Date: 2026-11-03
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
- `--buoc dai_cap`: **chưa xong.** Máy 2026-11-03: transformers 5.14 nạp Qwen thẳng lên cuda chết native (0xC0000005); vá trong `s0.py` = nạp CPU rồi `.to(cuda)` (cùng trọng số fp16, cùng GPU suy luận — không đổi phương pháp) → nạp được nhưng suy luận báo `CUDA error: unknown error`; GPU tự kiểm (matmul) vẫn tốt → nghi thiếu VRAM (model 3,96 GB + desktop ~1,1 GB / 6 GB). Chạy lại khi GPU rảnh (sau train) + đóng app dùng GPU; không đổi `max_pixels` (khoá E1).
(kết quả chấm điền sau khi chạy)

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung (gom toàn kho, gap 30) — **không phải "độc lập theo video"**. Ảnh cùng cụm gold đã loại khỏi train (QĐ 114: P17 / P19 · CA-027); kiểm ở `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + guard `preflight('train', …)`. Trí nhớ người: Andy vẽ cả pilot lẫn E3 (bộ chặn không phủ).

## 5. Kết luận
(điền sau khi chạy)

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
(điền sau khi chạy)

## 7. Câu hỏi cho Andy — **ĐÃ TRẢ LỜI theo khuyến nghị (QĐ 118, Andy #960)**
1. **Ngưỡng YES / NO ô 5** (§2) — **đề xuất: R ghép tâm ≥ 0,70 và R @ 0,3 ≥ 0,40**, cận dưới KTC ≥ 0,55; Andy sửa số nếu muốn.
2. **Chi GPT ~0,2 USD** (trần 0,5 USD)? **Đề xuất có.**
3. **Có đưa E2 (10 ảnh / 27 box, 0 ảnh cùng cụm gold) vào train không?** Kế hoạch cũ ghi nhãn E2 chỉ đo giờ (QĐ 58 D-B). **Đề xuất: thêm 1 nhánh phụ R1+E2 (33 ảnh, 3 seed, +~25 phút GPU)** để thấy thêm nhãn lên bao nhiêu — nhánh chính vẫn 23 ảnh.
4. **R7 dùng đầu phân lớp mới** (khác EXP-022 / 026)? **Đề xuất có** — so 1 lớp vs 7 lớp công bằng.
5. **Dọn ổ D ≥ 15 GB** trước khi train: xoá `checkpoint_N.ckpt` giữa chừng EXP-021 / 022 / 025 / 026 (~21 GB, không script nào đọc; giữ `last.ckpt`)? **Đề xuất có.**

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-03 | **APPROVED — QĐ 118** (Andy #960): §7 theo khuyến nghị — ngưỡng YES / NO như §2 · GPT ~0,2 USD · thêm nhánh phụ R1+E2 (33 ảnh) · R7 đầu mới · xoá `checkpoint_N.ckpt` |
| v0.2 | 2026-11-03 | Phạm vi QĐ 117: 20 ảnh chỉ mở cổng Stage 0, kiến trúc dài hạn + gold đợt 2 để sau (ALN-164) — vẫn DRAFT |
| v0.1 | 2026-11-03 | DRAFT (Andy phiên 19 #957) — chờ Andy duyệt (QĐ 109) + trả lời §7; chưa viết code, chưa chạy |
