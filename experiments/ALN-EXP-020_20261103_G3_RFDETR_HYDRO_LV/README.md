# ALN-EXP-020 — Gate 3: model nền RF-DETR Hydro 7 lớp (LVL-EXP-010) chạy thử trên 25 ảnh pilot LineVue — có chuẩn hoá (xoay + cỡ sợi) vs không
ID: ALN-EXP-020 | Version: v1.1 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-S1-004, SRS-DATA-006 / 007 · [CONS-040](../../docs/records/BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) X3 / A4 / A7 / §6 Gate 3 · QĐ 14 (chuẩn hoá cỡ sợi) · QĐ 93 · QĐ 100 · [ALN-RPT-013 v1.3](../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md) ★ điểm 5 | Bước pipeline: 6 (nhánh phụ "3 alt") · Gate 3
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-020 -- python experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/g3.py --buoc <thu_kho|chay|cham>` | Phần nặng: `runs/ALN-EXP-020/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-139** | Train gộp nguồn? **KHÔNG** (không train — chỉ suy luận checkpoint có sẵn) | Chỉ số chính: TP / FP / FN · P / R @ IoU 0,5 ghép 1–1 bỏ lớp + R ghép tâm + `FP / ảnh` + box ngoài dải cáp — **cùng thước E1**, đặt cạnh GPT cùng ảnh

<!-- Andy #820–#831 (phiên 17): "phần này trước kia đã train. lấy lại kết quả" · "tập trung vào thử model" — kết quả train tốt trong Hydro; câu hỏi là có mang sang LineVue được không. -->

## 1. Mục tiêu
Checkpoint RF-DETR Small **7 lớp Hydro** đã train ở LVL-EXP-010 (trong miền Hydro: F1 có lớp 0,655 seed 0 @ IoU 0,3; spaced 0,83 · long scratch 0,18 — V3 đọc README LVL). Dùng thẳng trên LineVue đã **thất bại** (LVL-EXP-038 S6: 125 / 137 box ngoài cáp — đếm hình học, V3). Câu hỏi của EXP này:
1. **Q1:** khi đưa ảnh LineVue về **đúng hình dạng model đã học** (cáp nằm ngang, sợi ~33 px, khung 1920 × 1080), model có khoanh **trên cáp** và trúng vết Andy không?
2. **Q2:** nó bắt được vết nào **GPT bỏ sót** (E1, cùng 25 ảnh) — đặc biệt xước mảnh / vết < 20 px?
3. **Q3:** lớp model gán so với lớp Andy (ma trận nhầm lớp, mô tả).

**Không** chọn model, **không** gọi accuracy / recall độc lập (25 ảnh đã xem — QĐ 97), **không** vào E3 / workflow (X3). Kết quả chỉ sang **Gate 4** (khởi tạo Stage 2: COCO vs checkpoint Hydro — A7).

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Ba cấu hình** (cùng checkpoint, cùng ngưỡng; báo cả ba, không chọn trên 25 ảnh):
| Mã | Đầu vào model | Vì sao |
|---|---|---|
| **R0** | khung LineVue nguyên 1920 × 1080 (cáp đứng) | tái lập điều kiện thất bại cũ (LVL-EXP-038 S6) làm mốc |
| **R1** | dải cáp E1 (`crop_xyxy`, lề 16 px) **xoay 90°** (cáp nằm ngang) · giữ cỡ ×1 · đặt giữa khung 1920 × 1080 nền xám trung tính | tách hiệu ứng **hướng cáp** |
| **R2 (chính)** | như R1 + **thu ×0,5** (sợi LineVue ~56–78 px → ~28–39 px ≈ Hydro 31–38 px; EXP-000 / LVL-DAY-20261028, mẫu nhỏ — V2) | đúng QĐ 14: cùng hướng + cùng cỡ sợi, cùng khung model đã học (train trên khung 1920 × 1080, `square_resize_div_64`, `multi_scale` — V0 đọc `args` checkpoint) |

Box model → **quy ngược** (bỏ khung nền → xoay ngược → chia hệ số → cộng `crop_xyxy`) về toạ độ ảnh gốc rồi chấm; box Andy không đổi.

| Tiêu chí | Ngưỡng / luật | Đơn vị đếm |
|---|---|---|
| C0 kỹ thuật | 25 / 25 ảnh × 3 cấu hình chạy, 0 lỗi; quy ngược đúng (thử khô: box Andy đi xuôi rồi ngược khớp ≤ 1 px) | ảnh |
| Ngưỡng score | **0,35** = ngưỡng LVL-EXP-010 seed 0 chọn trên **train-val Hydro** (V3) — không chọn trên pilot; báo thêm đường R / P theo ngưỡng 0,1–0,6 (mô tả) | — |
| Kết quả (mô tả, ghi trước) | **CÓ TÍN HIỆU** nếu R2: R ghép tâm ≥ R ghép tâm GPT v2.2 ×1 (0,18) **và** box ngoài dải cáp ≤ 20 % · **KHÔNG TÍN HIỆU** nếu R2: R ghép tâm < 0,10 **hoặc** box ngoài dải > 50 % · còn lại **KHÔNG RÕ**. Mọi mức chỉ là tín hiệu cho Gate 4, không phải quyết định chọn model | vết (82 box b3) |

**Kiểm theo bài học LVL (AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | 82 vết Andy (b3, `defect_id` 10 / 10 riêng) + 8 `bat_dinh` theo luật E1 (ignore, không FN); báo riêng vết cạnh ngắn < 20 px (18 vết) |
| Cách ghép (BH-M2) | 1–1 Hungarian IoU 0,5 bỏ lớp (chính) + `center_hit_v0` (chẩn đoán) — **tái dùng hàm chấm E1** (`e1.py`), không viết lại |
| IoU + lý do (BH-M3) | IoU 0,5 như E1 để đặt cạnh GPT; vết mảnh xiên → ghép tâm báo kèm |
| Nguồn gốc thước (BH-M4) | Andy vẽ mù theo luật 7 lớp Hydro (pilot T11, khoá b3 sha `91c6fae6…`); ứng viên (RF-DETR) không dự phần vẽ |
| Luật kết luận (BH-M5) | 3 mức mô tả ở trên + KTC bootstrap theo video (như E1) — báo, không quyết |
| Chọn cấu hình / checkpoint trên tập nào (BH-M7 / M8) | checkpoint `box_s0` + ngưỡng 0,35 chốt từ LVL-EXP-010 (train-val Hydro); 3 cấu hình báo đủ, **không chọn** trên pilot |
| Giao nhau train ↔ tập kiểm (BH-D3 / M9) | = 0 theo cấu tạo: checkpoint chỉ học ảnh Hydro; pilot là LineVue (không `_09` / `_14`) |
| GPU dài / thử khô (BH-P3) | ~3 × 25 lượt suy luận (vài phút GPU, 0 USD); thử khô 2 ảnh (P01, P09) vẽ box xuôi / ngược + 1 hình kiểm trước lượt chính |
| Số trích (BH-R8) | LVL-EXP-010 v1.2 §4 dòng 47 (seed 0) · LVL-EXP-038 S6 (qua bảng kết quả L7, đếm hình học) · GPT: ALN-EXP-019 §4 (`ket_qua_lv*.json`) |

## 3. Cách chạy
- **Checkpoint:** `models/rfdetr_hydro_lvl_exp010/box_s0/checkpoint_best_total.pth` sha256 `1465e0c22717ffb9ff272dbfb98b47b5bb267811ee4c89e1d4dacd90848cdd06` (chép từ LVL, [SO_KE_THUA](../../docs/records/SO_KE_THUA.md)) · `RFDETRSmall` · `rfdetr` 1.8.3 (cùng bản train) · `class_names` = 7 lớp Hydro (V0).
- **Ảnh + dải:** 25 ảnh pilot T11, `crop_xyxy` từ `runs/ALN-EXP-019/dai_cap/dai_cap.json` (E1, Andy đã duyệt khung dải) · thước `runs/ALN-044/cvat/vong1_khoa_20261103_b3.json` sha `91c6fae6…`.
- **Đối chứng GPT cùng ảnh:** `runs/ALN-EXP-019/ket_qua_lv.json` (v2.2 ×1) · `ket_qua_lv_v23.json` · `ket_qua_lv_mo.json` — chỉ đọc.
- **Đầu ra:** `runs/ALN-EXP-020/du_doan_<R0|R1|R2>.jsonl` (box gốc + score + lớp) · `ket_qua.json` · hình `figs/` (25 ảnh R2 box model vs Andy vs GPT · cột so GPT · ma trận nhầm lớp).
- Chi phí: 0 USD; licence Hydro CC BY-NC-SA → chỉ thử nghiệm (X7).

## 4. Kết quả (V0 — `runs/ALN-EXP-020/ket_qua.json`, chép [ket_qua.json](ket_qua.json); run thử khô `…125058z-9f543d` · chạy `…125227z-b2de4e` · chấm `…125241z-d8f7f3`)
**Kiểm kỹ thuật (C0):** 25 / 25 ảnh × 3 cấu hình, 0 lỗi · thử khô P01 / P09: box Andy đi xuôi rồi ngược lệch **0,0 px** · hình thử khô (`runs/ALN-EXP-020/thu_kho/`) box Andy nằm đúng vết trên ảnh đã xoay / thu. **Hàm chấm tái dùng đúng:** GPT tính lại khớp E1 (v2.2 P 0,421 · R 0,098 · R tâm 0,183; v2.3 0,202 / 0,256 / 0,537; mở 0,316 / 0,146 / 0,256).
**Lệch kỹ thuật so với kế hoạch (ghi thật):** model trả `class_id = 7` (ô logit thừa ngoài 7 lớp — `rfdetr` 1.8.3 đánh 0-based theo `class_names`) ở ngưỡng thấp → lượt `chay` đầu lỗi `IndexError` (run `…125126z-9d005a` FAILED); sửa: giữ box, nhãn `slot7_khong_lop`, vẫn chấm bỏ lớp. Ở ngưỡng 0,35 **0** box như vậy (R0 có 5 box ở mọi ngưỡng ≥ 0,10).

| ×1 · ngưỡng 0,35 · 25 ảnh / 82 vết | P @ 0,5 | R @ 0,5 [KTC] | R ghép tâm [KTC] | box / ảnh | box ngoài dải | vết < 20 px (tâm) |
|---|---|---|---|---|---|---|
| GPT v2.2 (E1 chính) | 0,42 | 0,10 | 0,18 [0,09; 0,31] | 0,80 | 0 | 0 / 18 |
| GPT mở (khám phá) | 0,32 | 0,15 | 0,26 | 1,56 | 0 | 0 / 18 |
| GPT v2.3 (khám phá) | 0,20 | 0,26 | 0,54 | 4,28 | 0 | 7 / 18 |
| **RF-DETR R0** khung nguyên | 0,00 | 0,00 | 0,00 | 0,80 | **20 / 20 (100 %)** | 0 / 18 |
| **RF-DETR R1** dải xoay ×1 | 0,09 | 0,02 [0; 0,08] | 0,09 [0,03; 0,17] | 0,88 | 0 | 0 / 18 |
| **RF-DETR R2** xoay + ×0,5 (chính) | 0,05 | 0,01 [0; 0,05] | **0,07** [0,02; 0,15] | 0,76 | 0 | 0 / 18 |

![P / R / R tâm — GPT 3 prompt vs RF-DETR R0 / R1 / R2](figs/g3_so_gpt.png)
![6 ảnh: xanh dương = Andy · xanh lá = GPT v2.2 · đỏ = RF-DETR R2 (nhãn lớp model)](figs/g3_6_anh_r2.jpg)
Hình sinh bằng [figs/ve_g3.py](figs/ve_g3.py) (đọc `runs/ALN-EXP-020/ket_qua.json` + `preds_cham.json`).

**Đọc (Claude, V1 từ số + hình):**
1. **R0 tái lập thất bại cũ:** 20 / 20 box ngoài dải cáp (LVL-EXP-038: 125 / 137) — model Hydro không nhận ra cáp đứng trên nền đất / cây.
2. **Xoay + cắt dải sửa được "ngoài cáp" (0 %), nhưng không sửa được "tìm vết":** R1 / R2 R tâm 0,09 / 0,07. Box R2 trung bình **~340.000 px²** (≈ cả dải 319 × 1080) — model **khoanh cả đoạn cáp** thành một vết (P01, P03, P11, P19 trong hình), gán `deposit` (13 / 19 box R2) hoặc `spaced_strand` (13 / 22 box R1). Diễn giải (V1): sợi xoắn chéo của cáp LineVue (nhiều lớp sợi, bóng chéo) trông như "khe giữa sợi" / "bám bẩn" theo hình ảnh Hydro (cáp lab, nền xanh, sợi song song).
3. **Thu ×0,5 (QĐ 14) không giúp thêm** (R2 ≤ R1 ở mọi ngưỡng — đường ngưỡng trong `ket_qua.json`): lệch miền không chỉ là cỡ sợi.
4. **Chỗ trúng duy nhất có ý nghĩa:** welded P09 (box khít, đúng lớp `welded_strand`) — vết to, rõ, giống Hydro. Ma trận nhầm lớp R2: 1 cặp IoU ≥ 0,5 (welded → welded); R1: 2 cặp (long scratch → long_scratch, welded → welded).
5. **Bổ sung cho GPT gần như không có:** R2 bắt (tâm) 6 vết, GPT v2.2 bắt 16; chỉ **2** vết R2 bắt mà GPT sót (P11:b1, P19:b1 — đều nằm trong box phủ cả dải, không phải khoanh đúng vết).
6. Đường ngưỡng (0,10 → 0,60): R2 R tâm cao nhất 0,12 ở ngưỡng 0,10 (3,7 box / ảnh) — hạ ngưỡng không đổi kết luận.

## 5. Kết luận — **KHÔNG TÍN HIỆU** (mức ghi trước README §2: R2 R ghép tâm 0,073 < 0,10)
**KHÔNG ĐẠT** (theo nghĩa: checkpoint Hydro **không** cho tín hiệu chuyển giao sang LineVue — mức mô tả ghi trước = KHÔNG TÍN HIỆU; không phải phép chọn / loại model, X3).
Checkpoint RF-DETR Hydro 7 lớp (LVL-EXP-010, tốt trong miền Hydro: F1 có lớp 0,655) **không mang sang LineVue được** dù đã cắt dải + xoay cáp ngang + đưa sợi về cùng cỡ: model khoanh cả đoạn cáp, gần như không định vị vết Andy. Chỉ vết to giống Hydro (welded) là trúng. **Không** phải quyết định chọn / loại model (X3) — là tín hiệu cho Gate 4.

**Hướng mới đề xuất (QĐ 100 — chờ Andy):**
1. **Gate 4 (A7): ưu tiên khởi tạo COCO**, checkpoint Hydro chỉ là nhánh so sánh — vì không có tín hiệu chuyển giao zero-shot. Câu "khởi tạo Hydro có giúp fine-tune LineVue không" vẫn mở, chỉ trả lời được khi có nhãn LineVue đã duyệt (Stage 1).
2. **Detector cho LineVue phải học nhãn LineVue** (Stage 1 → 2, đúng bộ FINAL) — củng cố ALN-145 (vết mảnh / spaced → detector học nhãn đã duyệt, không giao model Hydro zero-shot).
3. **Không đầu tư thêm** vào chuẩn hoá ảnh cho model Hydro zero-shot (xoay / cỡ / nền) — R1 → R2 không cải thiện; lệch là ở hình dáng cáp (xoắn nhiều lớp) chứ không chỉ cỡ.
4. Đường chính không đổi: **bước 7 SAM 3 (FID-008) → bước 8 E2 / D9 / E3**.

## 6. Đánh giá, bài học
- **Tra kết quả cũ trước khi chạy (CA-025) — đã làm đúng lần này:** dùng lại checkpoint có sẵn (0 giờ train, 0 USD), không train lại 4,6 giờ.
- **Chuẩn hoá hình học là cần nhưng không đủ:** sửa được "ngoài cáp" (100 % → 0 %), không sửa được hiểu vết — lệch miền Hydro (lab, nền xanh, cáp song song) → LineVue (ngoài trời, cáp xoắn) nằm ở hình thái vật thể.
- **Giới hạn:** 25 ảnh đã xem (mô tả, không phải đo độc lập) · pilot không có spaced / broken / bent (lớp model mạnh nhất trong Hydro) · 1 seed (`box_s0`) · thước Andy (người không chuyên) · hệ số ×0,5 từ mẫu nhỏ sợi (V2).
- **Vì sao không thử thêm** (seed khác, ngưỡng khác, tile nhỏ hơn): đường ngưỡng đã cho thấy trần thấp; R1 ≈ R2; thêm biến thể trên 25 ảnh đã mòn là chọn cấu hình trên tập kiểm (BH-M7).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-03 | **DONE** — chạy 25 ảnh × R0 / R1 / R2 (0 USD) · §4 kết quả + 2 hình · §5 **KHÔNG TÍN HIỆU** (R2 R tâm 0,073) + hướng mới (QĐ 100) · §6 bài học · lệch kỹ thuật `class_id 7` ghi §4 |
| v1.0 | 2026-11-03 | **APPROVED — QĐ 101** (Andy #832 "duyệt") · khoá `config.yaml` + `g3.py` |
| v0.1 | 2026-11-03 | Kế hoạch DRAFT (Andy #831 "tập trung vào thử model") — 3 cấu hình R0 / R1 / R2, ngưỡng 0,35 từ LVL-EXP-010, thước + hàm chấm E1, 3 mức mô tả ghi trước |
