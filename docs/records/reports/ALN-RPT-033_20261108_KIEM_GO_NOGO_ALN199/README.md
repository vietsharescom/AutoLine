# ALN-RPT-033 — Kiểm GO / NO-GO trước khi train lại RF-DETR (ALN-199): dữ liệu · nhãn · chia video · cỡ ảnh · cấu hình · máy · score.py · EXP-048 vòng 2
ID: ALN-RPT-033 | Version: v0.2 | Status: APPROVED có điều kiện (QĐ 196 — Q1–Q5 duyệt · Q6 chờ xem EXP-048 §2b · chưa GO train) | Date: 2026-11-08
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 194 ([nguồn](../../source/20261108_andy_aln_qd194_exp048_vong2_dinov2_va_aln199_sau.md)) · QĐ 195 ([nguồn](../../source/20261108_andy_aln_qd195_giu_qd194_kiem_go_nogo_aln199.md)) · QĐ 192 · QĐ 114 · QĐ 152 · [ALN-RPT-029](../ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) B4 · [ALN-RPT-032](../ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) D2 · [ALN-EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) (công thức `p23_hydro1`) · [ALN-EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) · [ALN-EXP-048](../../../../experiments/ALN-EXP-048_20261108_LOC_RAC/README.md) §2b · backlog **ALN-199** · bước pipeline 8
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 0

Yêu cầu (Andy gửi `GPT.md` 344 dòng, sha256 `bbb9a92c…`): kiểm thực tế điều kiện train ALN-199, kế hoạch có lệnh / tệp / đầu ra / người / tiêu chí — **không train chính thức, không sửa cấu hình vận hành, không commit**. Mọi số dưới đây là **V1** (đã chạy lệnh / đọc tệp ngày 08/11) trừ khi ghi khác. Lệnh kiểm tạm nằm ở scratchpad phiên (không thuộc repo); kết quả chép vào đây.

## 0. Trả lời 7 câu (§XIV)
| # | Câu | Trả lời | Trạng thái |
|---|---|---|---|
| 1 | Ảnh / box đủ điều kiện train | **Pilot 23 ảnh / 76 box** (25 − P17 / P19 — 6 box) + **L01 10 ảnh / 60 box** = **33 ảnh / 136 box** LineVue · thêm được **13 box `vet_chua_ve`** (pilot 12 · L01 1) nếu Andy duyệt (§13 Q3) | PASS có điều kiện |
| 2 | Ảnh thiếu nhãn / cần audit | Task 56: **36 ảnh, 0 box** (chưa vẽ) · E2 10 ảnh (vai trò đo giờ — không đưa vào) · thước pilot / L01 còn thiếu vết ngoài phần EXP-045 đã audit (EXP-045: ~22 % trên mẫu) — **không đo được phần còn lại** | UNKNOWN |
| 3 | Tập test độc lập từ `_14` | **Làm được về dữ liệu** (226 ảnh, video không có trong train) nhưng **chưa có nhãn** và vai trò trong `gold_registry` đang là `ung_vien` → cần Andy đổi vai trò + xác minh 20–30 ảnh | FAIL (chưa có) |
| 4 | score.py ghép 1-1, P / R / F1 | **Đúng**: IoU = Hungarian (`score._assign`, cực đại số cặp rồi tổng IoU) · tâm = Hungarian (`tim_vung.ghep_tam`) · P tính từ TP / FP (`test_t005_precision_doi_ra_fp_tp`) · `unknown` ngoài precision (`C21_S12`) | PASS |
| 5 | RTX 2060 chạy 3 seed | **Được** với LineVue-only: smoke 1 epoch 23,9 s, VRAM đỉnh 2,76 GB; EXP-027 đo 15 epoch 354 s, đỉnh 4,58 GB. **Nếu train chung Hydro (2.639 ảnh có vết) → chưa đo, có thể nhiều giờ / seed** | PASS (LineVue) · UNKNOWN (Hydro) |
| 6 | EXP-048 vòng 2 thiếu gì | Chỉ thiếu **Andy duyệt §2b** (dữ liệu, mô hình DINOv2-small, GPU sẵn) | PENDING QĐ |
| 7 | ALN-199 | **READY PENDING QĐ** — kỹ thuật chạy được; chưa GO vì: thiếu tập test độc lập (§3) · 3 điểm cấu hình chưa chốt (§13 Q1 / Q2 / Q3) · QĐ 194: chờ EXP-048 vòng 2 | READY PENDING QĐ |

## 1. train_data_inventory
Lệnh: script đọc `runs/ALN-176/cvat/*_khoa_20261105_qd138.json` + `G6.nap_tap()` (EXP-046 `g.py`) + `score.iou`.
| Nguồn | Tệp nhãn | Ảnh | Box | Lớp | bat_dinh | Ảnh không box | Video | Đề xuất |
|---|---|---|---|---|---|---|---|---|
| Pilot T11 | `pilot_t11_khoa_20261105_qd138.json` (task 49, Andy vẽ mù) | 25 → **23** | 82 → **76** | long scratch 60 · crushed 12 · deposit 9 · welded 1 (cả 25 ảnh) | 8 | 5 (P07 · P15 · P18 · P20 · P25) | 15 | Train (bỏ P17 / P19) |
| L01 | `stage1_L01_khoa_20261105_qd138.json` (task 54, người kiểm nháp máy) | 10 | 60 | long scratch 53 · crushed 6 · deposit 1 | 0 | 1 | 10 | Train |
| E2 | `e2_khoa_20261105_qd138.json` (task 51, đo giờ) | 10 | 27 | long scratch 26 · deposit 1 | 21 | 2 | 10 | **Không đưa** (chờ QĐ) |
| Task 56 cách ly | CVAT task 56 (36 ảnh `old_defect_folder`, QĐ 152) | 36 | **0** (job `new`) | — | — | 36 | — | Không đưa (chưa nhãn) |
| Hydro | `data/raw/cableinspect_ad` 4.806 tệp · 3.864 vết / 2.639 ảnh (RPT-029 §3.1) | — | — | 7 lớp | — | — | — | Khởi tạo (như `p23_hydro1`) — train chung = §13 Q1 |
Không cộng tổng trước khi xử lý chia video (§3): pilot và L01 **trùng video** (10 / 10 video L01 có trong pilot).

## 2. annotation_audit
| Kiểm | Pilot | L01 | E2 | Mức |
|---|---|---|---|---|
| Box rộng / cao ≤ 0 | 0 | 0 | 0 | — |
| Box lệch mép ảnh | 1 (P10 box 4, y = −2,9) | 0 | 1 (E2-02, y = −2,5) | Thấp — cắt về 0 khi dựng ô (chưa kiểm `boxes_in_tile` có cắt) |
| Cặp box trùng (IoU ≥ 0,9) | 0 | 0 | 0 | — |
| Cạnh ngắn min / p10 / trung vị (px) | 10,2 / 17,1 / 31,3 | 11,1 / 14,1 / 26,0 | 7,5 / 12,9 / 35,1 | xem §5 |
| `vet_chua_ve` Andy đã đánh (EXP-045 / 047, máy tìm, Andy gán `co_vet`) | **12 box / 9 ảnh** | **1 box** | — | Cần Andy duyệt đưa vào GT train (§13 Q3) |
| Thước thiếu vết ngoài mẫu audit | EXP-045 ~22 % trên mẫu | ? | — | **UNKNOWN** — vết chưa vẽ sẽ thành nền khi train |
Không tự biến vùng chưa vẽ thành âm, không dùng box máy làm GT khi Andy chưa xác nhận. 5 ảnh pilot không box đang thành ô âm (như `p23_hydro1`).

## 3. video_split_manifest (chia khoá `projects/autoline/split/linevue/split_linevue_v1.json`)
- **train** (15 video): `inspection_04 / 05 / 15 / 19 / 20 / 22 / 29 / 40 / 46 / 47 / 49` · `old_video_1…4_20240617` — 1.821 ảnh.
- **nghiem_thu_09**: `inspection_09` — 194 ảnh (đã chấm điểm mù 10 ảnh, **chỉ điểm, không box** → không dùng chấm IoU).
- **test_14**: `inspection_14` — 226 ảnh, **chưa nhãn**; `gold_registry` ghi `trang_thai: ung_vien`.
- **Pilot · E2 · E3 · Q4 · L01 đều nằm trong 15 video train.** Q4 13 video ⊂ pilot 15 video (kiểm `nap_tap`). → E3 / Q4 **không** phải bằng chứng độc lập theo video.
- Gold có dùng khi train / chọn checkpoint không: công thức `p23_hydro1` lấy **checkpoint cuối**, valid = 6 ô của chính tập train (chỉ để trainer chạy) → không chọn trên E3 / Q4; guard `preflight("train")` chặn ảnh gold + cùng cụm (P17 / P19).
### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung — không độc lập theo video. Báo cáo này **không** chấm E3.

## 4. independent_test_plan (`_14`)
1. Andy đổi vai trò `inspection_14`: `ung_vien` → `test_doc_lap` trong `configs/gold_registry.yaml` (QĐ) — guard chặn mọi train / chọn ngưỡng.
2. Claude chọn 30 ảnh phân tầng (theo độ sáng / độ nét / có-không dải cáp; **không** theo điểm model) — seed khoá, sha danh sách.
3. Máy điền sẵn box (checkpoint **hiện tại** `p23_hydro1_s0` + GPT nếu Andy cho — tốn tiền thì hỏi) → CVAT, Andy nhìn ảnh gốc: sửa / xoá / thêm, gắn `bat_dinh`. Ước công Andy ~30–45 phút (V3).
4. Khoá sha → chỉ dùng **một lần** ở cuối (so `p23_hydro1` vs model mới); không chọn ngưỡng trên `_14`.
5. Giới hạn: 1 video · 30 ảnh → KTC rộng, không đại diện toàn LineVue.

## 5. image_resolution_audit
- Dựng dữ liệu (`EXP-027 s0.py` dòng 125–153, cấu hình EXP-021): cắt dải cáp → ô vuông **512 px**, chồng 10 %, giữ box ≥ 50 % diện tích trong ô · lặp ảnh lớp hiếm (< 30 box) × 2.
- Model: `RFDETRSmall`, `resolution: 512`, `patch_size: 16`, `multi_scale: true`, `expanded_scales: true`. Ô 512 vào model 512 → **tỉ lệ ~1 : 1** (không thu nhỏ) ngoài phần đổi cỡ ngẫu nhiên của multi-scale (**dải tỉ lệ chưa kiểm** — UNKNOWN).
- Vết mảnh nhất: cạnh ngắn 10–11 px (< 1 patch 16 px); p10 14–17 px. Rủi ro bỏ sót vết mảnh nhất tồn tại nhưng **chưa đo**. Không đổi resolution ở lượt đầu; nếu cần → biến thể riêng (vd ô 384 phóng lên 512) và hỏi Andy.

## 6. training_config_audit (`runs/ALN-EXP-027/models/p23_hydro1_s0/training_config.json` — đọc trực tiếp)
| Tham số | Giá trị thật | Ghi chú |
|---|---|---|
| Model | RFDETRSmall (`dinov2_windowed_small`, 3 lớp giải mã, 300 truy vấn) | |
| Khởi tạo | `models/rfdetr_hydro_cal_production/checkpoint_best_total.pth` (Hydro **1 lớp** CAL, sha `df4ef674…`) | "hydro1" = khởi tạo 1 lớp |
| Số lớp đầu ra | **4** (crushed · deposit · long scratch · welded strand) — đầu phân lớp mới | ⚠️ RPT-032 D2 ghi "1 lớp" → lệch (§13 Q2) |
| Batch | `batch_size 2` × `grad_accum_steps 8` = **16 hiệu dụng** (tích luỹ gradient) | |
| Epoch / lr | 15 · lr 1e-4 · lr encoder 1,5e-4 · weight decay 1e-4 · warmup 0 · lr_drop 100 (không giảm trong 15 epoch) · EMA 0,993 | |
| Checkpoint dùng | `last.ckpt` → pipeline đọc dự đoán của checkpoint cuối (EXP-027 config: "dùng checkpoint CUỐI, không chọn trên valid") | `checkpoint_best_*` do trainer tự ghi, **không** dùng |
| Seed | 0 / 1 / 2 (tham số `seed` của trainer) | tái lập theo seed — chưa kiểm chạy lại 2 lần ra cùng số |
| Augmentation | mặc định RF-DETR (`aug_config: null`, multi-scale) | |
| Log | `metrics.csv` · `train_info.json` (giây, VRAM) · `guard_report.json` | |

## 7. environment_report
| Kiểm | Kết quả |
|---|---|
| GPU | NVIDIA GeForce RTX 2060, 6.144 MiB, đang dùng 1.892 MiB (CVAT + nuclio SAM2 đang chạy) · driver 610.88 |
| Torch / CUDA | torch 2.13.0+cu130 · CUDA 13.0 · `cuda.is_available() = True` · `import rfdetr` OK |
| Ổ D | trống 55,9 GB; mỗi lượt ~850 MB (last.ckpt 486 MB + 3 × 121 MB .pth) → 3 seed ~2,6 GB |
| **Smoke test** (`runs/ALN-199/smoke/p23_hydro1_s0_1ep`, 1 epoch `dataset_p23` 79 ô) | guard qua · train **23,9 s** · VRAM đỉnh **2.756 MB** · lưu checkpoint · nạp lại `checkpoint_best_total.pth` · suy luận 1 ô 0,9 s (0 box ở ngưỡng 0,1 sau 1 epoch — bình thường, không phải chỉ số) → **PASS** |
| Chạy tiếp khi gián đoạn | trainer có `resume`; chưa thử | UNKNOWN |

## 8. score_py_audit
`src/autoline/score.py` `match()` → `_assign`: Hungarian (`scipy.linear_sum_assignment`), trọng số N + IoU (cực đại số cặp trước, rồi tổng IoU) — 1 GT nhiều dự đoán: chỉ 1 TP, phần còn lại FP; 1 dự đoán nhiều GT: chỉ 1 cặp. Ghép tâm `tim_vung.ghep_tam`: Hungarian trên cặp đủ điều kiện tâm. Test có sẵn (xanh trong 1198): C01–C08 (1-1, FN, FP, 2 dự đoán 1 gold, IoU 0,49 / 0,5), S5–S7 (không tham lam, tất định), S16 (bằng maximum bipartite), C21_S12 (`unknown` ngoài precision), `precision_doi_ra_fp_tp`. Thiếu so với GPT §VIII: ca "đúng tâm, IoU thấp" / "lệch tâm" có test riêng ở `tim_vung` chưa rà — **sẽ thêm khi viết README ALN-199**. → **PASS**.

## 9. baseline_report (giữ nguyên, không sửa số lịch sử)
| Cấu hình | Thao tác / ảnh | R@0,3 | R tâm | Nguồn |
|---|---|---|---|---|
| B0 hiện hành | 4,19 | 0,39 | 0,77 | EXP-046 §4.2 / EXP-048 §4 |
| B3 không gộp | 5,81 | 0,51 | 0,80 | như trên |
| B3 không gộp + lọc vòng 1 | 5,28 | 0,50 | 0,79 | EXP-048 §4 |
Trên Q4 · thước cũ · cùng video với train → chỉ hướng, không phải số độc lập. Checkpoint đường cơ sở: `runs/ALN-EXP-027/models/p23_hydro1_s{0,1,2}/last.ckpt` (giữ nguyên).

## 10. exp048_round2_readiness
Dữ liệu: 359 box pilot (Andy ghi đè 46 · nhãn yếu 322; 15 video) · Q4 30 ảnh 13 video (⊂ pilot) → chia giữ-lại-1-video đã viết ở §2b · DINOv2-small `models/dinov2_small` có · GPU đủ. Thiếu: **Andy duyệt §2b**. Không dùng kết quả EXP-048 để sửa GT ALN-199; không đưa DINOv2 vào train RF-DETR.

## 11. Ước thời gian (số đo vs ước)
| Mục | Giá trị | Loại |
|---|---|---|
| 1 epoch 79 ô | 23,9 s | **đo** (smoke) |
| 15 epoch 79 ô | 354 s | **đo** (EXP-027) |
| 15 epoch pilot 23 + L01 10 (~115 ô, ước theo tỉ lệ ô) | ~8–9 phút / seed · 3 seed ~25–30 phút | ước V3 |
| + Hydro train chung | chưa đo — 2.639 ảnh, có thể nhiều giờ / seed | UNKNOWN |
| Suy luận + chấm Q4 / `_14` | vài phút | ước V3 |
| Chi phí | 0 USD (GPU máy) · GPT điền sẵn `_14` nếu dùng: hỏi trước | |

## 12. GO / NO-GO
| Điều kiện GO (GPT §12) | Trạng thái |
|---|---|
| Dữ liệu train xác định rõ | PASS (33 ảnh / 136 box; + 13 box chờ Q3) |
| GT đủ điều kiện | PASS có điều kiện (thiếu vết ngoài audit — UNKNOWN) |
| Chia video hợp lệ | PASS cho train; **FAIL cho đánh giá** (không có test độc lập) |
| Không rò chưa xử lý | PASS (guard P17 / P19; checkpoint cuối) |
| Lớp được khoá | **PENDING** (4 lớp như đường cơ sở hay 1 lớp như RPT-032 — Q2) |
| Config lưu | PASS (đọc được, dùng lại) |
| Máy chạy được | PASS (smoke) |
| Đường cơ sở + đánh giá tái lập | PASS trên Q4 (chỉ hướng); test độc lập chưa có |
→ **READY PENDING QĐ**.

## 13b. Andy đã quyết (QĐ 196, [nguồn](../../source/20261108_andy_aln_qd196_duyet_rpt033_q1_q5.md))
Q1 Hydro chỉ khởi tạo · Q2 4 lớp như `p23_hydro1` · Q3 đưa 13 box `vet_chua_ve` vào GT train, nguồn `may_andy_xac_nhan` · Q4 `inspection_14` = test độc lập, 30 ảnh máy điền sẵn → Andy xác minh · Q5 E2 không train · **Q6 chờ** (Andy xem nội dung §2b). **Chưa GO train.** Điều kiện trước khi train: (1) EXP-048 vòng 2 xong (QĐ 194) · (2) `_14` → `test_doc_lap` + khoá 30 ảnh đã xác minh · (3) audit nhãn vùng chưa vẽ, không coi vùng không box là âm · (4) README ALN-199 ghi 4 lớp · Hydro chỉ khởi tạo · 13 box · cách đánh giá · (5) Andy duyệt README cuối rồi mới chạy 3 seed. Không tuyên bố model mới tốt hơn đường cơ sở trên dữ liệu độc lập khi chưa có `_14`.

## 13. Andy cần quyết (mỗi câu một lựa chọn — Claude đề xuất)
| # | Câu | Claude đề xuất |
|---|---|---|
| Q1 | Hydro: chỉ khởi tạo (như đường cơ sở) hay train chung? | **Chỉ khởi tạo** ở lượt đầu (giữ công thức; train chung Hydro = biến thể sau, cần đo giờ) |
| Q2 | Đầu ra 4 lớp (như `p23_hydro1`) hay 1 lớp (RPT-032 D2)? | **4 lớp như đường cơ sở** — chỉ đổi dữ liệu để so sạch; pipeline dùng box không theo lớp |
| Q3 | Đưa 13 box `vet_chua_ve` (Andy đã gán `co_vet`, toạ độ box máy) vào GT train, ghi nguồn? | **Đưa vào**, gắn `nguon: may_andy_xac_nhan` |
| Q4 | Đổi `inspection_14` → test độc lập + Andy xác minh 30 ảnh máy điền sẵn? | **Có** — không có thì kết quả ALN-199 chỉ chỉ hướng |
| Q5 | E2 vào train? | **Chưa** (giữ đo giờ) |
| Q6 | Duyệt EXP-048 §2b (QĐ 194: vòng 2 trước ALN-199) | Duyệt khi Andy đọc xong §2b |

## Lịch sử phiên bản
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 APPROVED có điều kiện | 2026-11-08 | QĐ 196: Q1–Q5 duyệt theo đề xuất · Q6 chờ · 5 điều kiện trước train (§13b) |
| v0.1 DRAFT | 2026-11-08 | Kiểm thực tế theo GPT.md (QĐ 195): kiểm kê · chia video · cấu hình thật (4 lớp, khởi tạo Hydro 1 lớp) · smoke PASS · score.py PASS · test độc lập chưa có · 6 câu Andy |
