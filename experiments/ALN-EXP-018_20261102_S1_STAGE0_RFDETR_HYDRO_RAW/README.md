# ALN-EXP-018 — S1: chạy thử Stage 0 — model nền RF-DETR Small 7 lớp train trên ảnh Hydro gốc, đề xuất trên ảnh LineVue
ID: ALN-EXP-018 | Version: v0.2 | Status: DRAFT | Date: 2026-11-02
Truy vết: SRS-S1-003, SRS-S1-004, SRS-DATA-013 | Bước pipeline: 6 · J03 (kế hoạch `ke_hoach` S1, ALN-057) — song song bước 3 (QĐ 89)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-018 -- python scripts/s1_stage0.py <dataset|train|predict|so>` | Phần nặng: `runs/S1/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (chỉ Hydro) | Chỉ số chính theo E10: phát hiện có lớp — recall / precision ghép tâm 1–1 theo lớp (FID-000), mô tả

## 1. Mục tiêu
Chạy **lần đầu** đường Stage 0 detector-first (CONS-028 F03, QĐ 88): model nền RF-DETR Small 7 lớp train trên **ảnh Hydro gốc** (cách A, Andy #661) → đề xuất box + lớp trên **ảnh LineVue gốc** → biết (a) đường chạy thông từ đầu tới cuối, (b) model tìm được bao nhiêu vết Andy đã vẽ, lớp đúng tới đâu, (c) số đầu tiên cho T5 FID-003 (RAW). **Không phải** model nền chính thức (EXP-004 5-fold làm sau), **không phải** cổng "Good enough?" chính thức (chưa có mốc giờ vẽ tay ALN-031).

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi train — không sửa sau)
| # | Câu hỏi | Đo gì | Đơn vị | Tiêu chí |
|---|---|---|---|---|
| S1-a | Đường chạy thông? | dataset → train → suy luận LineVue → so với nhãn Andy → (tuỳ chọn) đẩy CVAT | lượt | **ĐẠT** khi chạy hết không lỗi, mọi tệp có sha + INFO |
| S1-b | Model học được trên Hydro? | valid fold 0 (1.144 ô, 675 box): recall / precision ghép tâm 1–1, IoU ≥ 0,3 và 0,5, **theo lớp** + mAP50 của RF-DETR (số phụ) | box | **mô tả, không ngưỡng**; báo đủ 7 lớp |
| S1-c | Trên LineVue model tìm được gì? | 25 ảnh pilot T11 (Andy đã vẽ mù vòng 1: 82 box lớp + 8 bất định, khoá sha `1354d48b…`): recall vết Andy · số đề xuất / ảnh · lớp trùng Andy · đề xuất trên vùng Andy ghi `khong_phai_loi` | box, ảnh | **mô tả, không ngưỡng**; nhãn Andy không phải chuyên gia (ghi giới hạn) |
| S1-d | Andy sửa nhanh hơn vẽ? (tuỳ chọn, cần Andy) | 20 ảnh LineVue **mới** (video không gold, seed cố định) đẩy lên CVAT có đề xuất → Andy sửa: % box giữ / xoá / thêm · đổi lớp · phút / ảnh | box, phút | mô tả; chưa có mốc giờ vẽ tay → **INCONCLUSIVE** cho câu "nhanh hơn" |
**Kết luận lượt:** PASS / FAIL / INCONCLUSIVE / NOT_RUN theo từng dòng (CONS-036 §0 dòng 7). Không gộp một điểm.

**Kiểm theo bài học LVL (E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | box; vết LineVue nhỏ (cạnh ngắn trung vị 27,8 px) → báo thêm theo cỡ |
| Cách ghép (BH-M2) | tâm 1–1 (FID-000) + IoU 0,3 / 0,5 làm số phụ |
| IoU + lý do (BH-M3) | IoU 0,5 khắt khe với vết LineVue nhỏ (CONS-034 Q9) → báo cả 0,3 |
| Nguồn gốc thước (BH-M4) | Hydro: box chuyên gia · LineVue: Andy vẽ mù vòng 1 (không phải chuyên gia) |
| Luật kết luận 3 trạng thái (BH-M5) | §2: mô tả; PASS chỉ cho S1-a |
| Chọn checkpoint trên tập nào (BH-M7 / M8) | checkpoint tốt nhất theo valid fold 0 (mặc định RF-DETR) + checkpoint cuối; không chọn theo LineVue |
| Giao nhau train ↔ kiểm (BH-D3 / M9) | train fold 1–4 bỏ khung đệm `drop_f0` (522 khung); valid fold 0; LineVue không train; gold LineVue (`new_inspection_09`, `_14`) không đụng |
| GPU dài: thử khô? (BH-P3) | B2 đo tốc độ (lượt `thu_do_toc_do`) trước lượt chính |
| Số trích (E14) | ghi mã + lượt |

## 3. Cách chạy
- **Dữ liệu (B1, xong 2026-11-02):** `scripts/s1_stage0.py dataset` — ảnh Hydro **gốc** `data/raw/cableinspect_ad`, box chuyên gia `rotation_correct`, ô 512 × 512 (4 ô / khung theo x, y căn giữa thân cáp theo mask M_CORE của FID-003 — chỉ chọn vị trí, điểm ảnh gốc), box giữ khi ≥ 50 % trong ô, ô không box giữ 1 : 1 (seed 20261102). Kết quả `runs/S1/dataset/INFO.json`: train 4.690 ô / 2.687 box · valid 1.144 ô / 675 box · **502 / 3.864 box không vào ô** (ngoài dải 512 px quanh thân cáp hoặc cắt < 50 %) — giới hạn ghi ở §4. **Kiểm theo lớp (2026-11-02, CONS-037 Copilot, V0; tính trên 3.560 box sau bỏ vùng đệm): rơi 394 — long scratch 180 / 495 (36,4 %) · spaced 166 / 1.199 (13,8 %) · crushed 30 / 376 (8,0 %) · broken 17 / 514 (3,3 %) · deposit 1 · bent 0 · welded 0; nguyên nhân 393 / 394 = box dài bị cắt qua ranh ô, mỗi mảnh < 50 % (không phải ngoài dải cáp). → PHẢI sửa luật cắt trước B3** (vd giữ mảnh box khi mảnh ≥ 50 % HOẶC dài ≥ 64 px theo trục cáp; hoặc ô chồng lớn hơn).
- **Model:** RF-DETR Small, trọng số pretrain `models/pretrain/rf-detr-small.pth` (sha `d81979a9…`, chép từ LVL, Apache-2.0); batch 2 · grad_accum 8 · lr 1e-4 (công thức LVL-EXP-056) · seed 20261102. **Đăng ký trước B3 (2026-11-02, CONS-038 §4):** dữ liệu `runs/S1/dataset_v2` (sha annotations train `47b6f824…` · valid `560ec845…`, ghi lại vào `INFO.json` lúc train) · **max_epochs 15 · dừng sớm patience 3** (mAP valid fold 0 không tăng 3 epoch liền) · lưu best + last — hằng số `DATASET` / `MAX_EPOCHS` / `PATIENCE` trong `scripts/s1_stage0.py`. Lệnh B3: `python scripts/s1_stage0.py train --tag b3_v2` (mặc định đã là v2 / 15 / 3). **Sửa lỗi 2026-11-02:** trước đó `--dataset` đọc nhưng không dùng → `train` lấy nhầm dataset V0; B2 đo tốc độ chạy trên V0 (đúng ý định khi ấy).
- **Suy luận LineVue:** ảnh gốc, lưới ô 512 chồng 10 % phủ cả ảnh (chưa có mask dải cáp LineVue — EXP-015 hoãn) → gộp NMS → box + lớp + điểm tin.
- **Phần cứng:** RTX 2060 6 GB.

## 4. Kết quả
### 4.0 Thử khô (2026-11-02, chưa APPROVED — chỉ chuẩn bị + đo, không phải kết quả thí nghiệm)
| Lượt | Mục đích | Kết quả (V0) |
|---|---|---|
| B1 dựng dữ liệu (`runs/S1/dataset/INFO.json`) | ô 512 từ ảnh Hydro gốc | 5.834 ô (train 4.690 · valid 1.144) · 296 giây · **394 / 3.560 box rơi**: long scratch 36,4 % · spaced 13,8 % · crushed 8,0 % · broken 3,3 % — 393 do box dài cắt qua ranh ô → phải sửa luật cắt (CONS-038 §4) |
| B2 đo tốc độ (`runs/S1/models/thu_do_toc_do/INFO.json`) | giây / epoch + VRAM để ước thời gian train | **1 epoch = 1.108 giây (18,5 phút)** · VRAM đỉnh 4.578 MB / 6 GB → 15 epoch ≈ 4,6 giờ. mAP sau 1 epoch không dùng (chưa học, dữ liệu sẽ dựng lại) |
![Box rơi theo lớp](figs/box_roi_theo_lop.png)
*Hình 1:* tỉ lệ box chuyên gia **không vào được ô train**, theo lớp — đỏ = dataset V0 (luật cũ, rơi 394), xanh = dataset v2 (luật mới, rơi 1). Sau sửa, **mọi lớp đều được dùng gần đủ** để train.

**Dataset v2 (2026-11-02, sửa theo GPT cross-check P0.1–P0.3 + CONS-038; V0 `runs/S1/dataset_v2/INFO.json` + `doi_soat.csv` từng box):** luật cắt v2 = giữ mảnh khi ≥ 50 % diện tích **hoặc** (dài theo trục x ≥ 64 px **và** cao ≥ 50 % box) — 64 px ≈ 1,7 bề rộng sợi (EXP-016), giả thuyết đăng ký trước · ô âm chỉ từ khung `CONFIRMED_CLEAN` và không chạm box nào · thư mục mới, V0 giữ nguyên. **Đối soát:** 3.864 box = 304 trong khung vùng đệm (bỏ) + 3.560 trong tập; 3.560 = 1.957 giữ 1 ô + 1.602 nhân bản nhiều ô + **1 rơi** (broken, ngoài dải y). Ô: train 7.582 (3.791 có box) · valid 1.970 (985 có box). sha annotations train `47b6f824…` · valid `560ec845…`. Ước train: ~30 phút / epoch (tỉ lệ ô so B2) → 15 epoch ≈ 7,5 giờ.

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
*(điền sau khi chạy)*

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Vì sao ảnh gốc, không ảnh tô nền:** LineVue chưa có mask dải cáp (EXP-015 hoãn) — train tô nền mà chạy LineVue nguyên nền sẽ lệch miền (Andy #661 cách A).
- **Vì sao 1 model, không 5-fold:** mục tiêu S1 là thông đường + số đầu tiên; 5-fold = EXP-004.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-02 | Kế hoạch (Andy #664 "làm ngay", #670 "làm tiếp theo trình tự đúng kế hoạch … chạy stage 0"): B1 dữ liệu xong; chờ B2 + Andy duyệt |
| v0.2 | 2026-11-02 | Andy #682 "sửa cập nhật ngay": §3 đăng ký dataset_v2 + sha · max_epochs 15 · patience 3; sửa lỗi `--dataset` không dùng; **bỏ bước "GPT kiểm lại dataset v2"** (Claude tự thêm, không có trong CONS-038 §5 — QĐ 89). Còn: Andy duyệt → APPROVED → B3 |
