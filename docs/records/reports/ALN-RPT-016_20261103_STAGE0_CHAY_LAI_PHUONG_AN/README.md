# ALN-RPT-016 — Stage 0 chạy lại từ đầu: đánh giá dữ liệu · model · thuật toán tốt nhất đã thử → phương án
ID: ALN-RPT-016 | Version: v1.0 | Status: DRAFT | Date: 2026-11-03
Truy vết: [slide 1 James](../../source/20261009_james_slides/1.jpg) (ô 1–5 · YES / NO) · SRS ACC-04 · SRS-CS-001…006 · QĐ 19 ([nguồn](../../source/20261029_andy_aln_qd19_khach_it_du_lieu_stage0_lap.md)) · [bảng kết quả](../../BO_CHOT/bang_ket_qua_thi_nghiem.md) Phần I · [ALN-RPT-013](../ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md) · [ALN-RPT-014](../ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) · [ALN-RPT-015](../ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md) · [ALN-EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md)
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Yêu cầu: Andy phiên 18 #861 *"stage 0 nếu chạy thử nghiệm từ đầu thì thế nào. đánh giá dữ liệu model thuật toán mà những gì đã thử tốt nhất. báo cáo phương án"*

## 0. Tóm tắt
| Câu hỏi | Trả lời (mức tin) |
|---|---|
| Stage 0 theo James là gì | 5 ô: (1) khai lớp → (2) **gold nhỏ, không bao giờ train** → (3) VLM tìm vết → (4) SAM 3 box → mask → OBB → (5) **chấm nháp trên gold: Good enough?** — **YES** → Stage 1 có nháp · **NO** → **người gán từ đầu trong CVAT, Stage 1 bắt đầu** (slide 1) |
| AutoLine đã làm tới đâu | ô 1 XONG (7 lớp Hydro) · ô 2 **chưa có gold LineVue thật** (pilot 25 ảnh đã làm thước E1 rồi bị dùng làm train ở EXP-021) · ô 3 XONG (E1) · ô 4 chưa chạy trên LineVue · ô 5 **chưa chốt** — FINAL đổi ô 5 thành cổng giờ công F26 (E2 / E3) |
| Ô 5 nếu chấm theo đúng slide | **NO** cho vết mảnh / nhỏ (V1): GPT tốt nhất (v2.3) R ghép tâm 0,53 · R @ 0,3 0,33 · P 0,23 · vết < 20 px 4 / 9 trên 15 ảnh; v2.2 R @ 0,5 0,10 trên 25 ảnh → theo slide: **người gán từ đầu**, Stage 1 bắt đầu ngay |
| Tốt nhất đã thử, theo khâu | tìm vùng 0 nhãn: **GPT-6.1 Sol trên dải cáp** · cắt dải cáp: **Qwen3-VL 2B + SAM 3** · mask: **SAM 3 với prompt box** · detector khi có nhãn: **RF-DETR Small ô 512 độ phân giải gốc, khởi tạo COCO** · gọi tên: GPT M1 (gợi ý, người chốt) |
| Không dùng | Qwen / Grounding DINO / SAM 3 prompt chữ làm bộ tìm · RF-DETR Hydro chạy thẳng (EXP-020) · nhãn LVL v1.5 (QĐ 92) |
| Đề xuất | **Phương án B** (§5): chấm ô 5 đúng slide trên **gold LineVue mới 20 ảnh (danh sách E3 đã khoá)** → nhánh NO → Stage 1 người gán (nháp GPT + RF-DETR chỉ để gợi ý) → RF-DETR ô dải train lại theo mốc ~50 / ~100 / ~170 ảnh; giờ công đo song song, không chặn |

## 1. Stage 0 theo slide 1 — đối chiếu đã làm
| Ô (slide 1) | James | AutoLine đã làm | Trạng thái | Nguồn |
|---|---|---|---|---|
| 1 · Define class | type, anchors, prompts | 7 lớp Hydro, không `other` (QĐ 18) · FID-007 · bảng mẫu 51 ô · luật vẽ chuẩn Hydro | **XONG** | QĐ 18 · QĐ 90 (FID-007 DONE) |
| 2 · Build gold set | người gán bộ nhỏ, **never trained on** | Hydro: gold nghiên cứu 5-fold 114 cụm (khoá `774c59f3…`) · LineVue: pilot T11 25 ảnh / 82 vết (khoá b3 `91c6fae6…`) làm thước E1 — **nhưng đã dùng làm train ở EXP-021 (QĐ 102)** → không còn là gold | Hydro XONG · **LineVue THIẾU** | FID-001 v1.2 · ALN-044 · EXP-021 |
| 3 · VLM finds items | box / point; Qwen local, GPT nếu được phép | E1: GPT-6.1 Sol trên dải cáp ×1 / ×2, 4 prompt · Qwen bị loại làm bộ tìm | **XONG (QĐ 99)** | ALN-EXP-019 · RPT-013 |
| 4 · SAM 3 makes masks | box → mask → OBB | SAM 3 đã dùng cắt **dải cáp**; mask **vết** trên LineVue chưa chạy (FID-008 chưa viết) | **CHƯA** | ALN-053 |
| 5 · Good enough? | chấm nháp trên gold → YES / NO | FINAL (QĐ 93) thay bằng **giờ công F26** (E2 vẽ tay vs E3 sửa nháp) — chưa chạy | **CHƯA CHỐT** | CONS-040 Gate 2 |
| NO → People label | Stage 1 bắt đầu từ đầu trong CVAT | — | chưa | — |

**Nhận xét (V1):** AutoLine **đi lệch slide ở ô 2 và ô 5**: không dựng gold LineVue riêng (QĐ 57 cho "gold khách tuỳ chọn") và đổi cổng chấm nháp thành cổng giờ công. Hệ quả: E1 xong mà vẫn **không đi được nhánh nào** (chờ E2 / E3), nên ô 6–10 của Stage 1 chưa mở. Theo đúng slide, kết quả E1 đã đủ để đi nhánh **NO → người gán**.

## 2. Đánh giá dữ liệu
| Bộ | Có gì | Dùng được cho Stage 0 LineVue? | Mức tin |
|---|---|---|---|
| **Hydro CableInspect-AD** | 4.798 khung · 3.864 box · 193 lỗi vật lý · 7 lớp · nhãn chuyên gia · nền xanh, cáp ngang, phòng thí nghiệm | **Không trực tiếp:** model học Hydro chạy thẳng LineVue KHÔNG TÍN HIỆU (EXP-020, R tâm 0,07). Dùng được: chuẩn lớp, ảnh mẫu, so prompt, ứng viên khởi tạo (chưa chứng minh) | Mạnh (trong miền) |
| **LineVue — ảnh** | 2.241 ảnh / 18 video · robot ngoài trời, cáp dọc, ≥ 3 loại dây · vết nhỏ (cạnh ngắn trung vị 27,8 px) · thư mục `good` / `anomaly` **không khớp vết** | Có — là dữ liệu khách; kho chưa xem còn **1.544 ảnh** sau loại pilot / Gold LVL / cụm ≤ 30 khung (ALN-135) | Mạnh (đếm) |
| **LineVue — mask dải cáp** | 882 mask (LVL) + 25 dải pilot (E1) | Có — bước cắt dải trước VLM / detector | Vừa |
| **LineVue — pilot T11** | 25 ảnh · 82 vết · 8 bất định · long scratch 39 · crushed 33 · deposit 9 · welded 1 · **0 spaced / broken / bent** | Train / khám phá (đã dùng ở EXP-021) — **không còn là gold** | Yếu (25 ảnh, người không chuyên) |
| **LineVue — danh sách E2 / E3** | 10 + 20 ảnh chưa xem, khoá `8489faa9…`, E3 trải 14 video | **Ứng viên gold LineVue** (20 ảnh E3) nếu Andy vẽ và không train | — (chưa vẽ) |
| `_09` / `_14` | 194 / 226 ảnh niêm phong | `_14` = holdout bàn giao, mở 1 lần (F22) — không dùng ở Stage 0 | — |
| Nhãn LVL v1.5 | 5 bộ test cũ + checkpoint baseline A | **KHOÁ QĐ 92** — cấm dùng | — |

### 2b. Ảnh thuộc train set đã qua GPT / detector (Andy #862 — kiểm V0, chấm lại offline 0 USD từ `runs/ALN-EXP-019/goi_hy.jsonl`, tổng khớp EXP-019: P 0,418 · R 0,303)
**Hydro — phép chia AutoLine** ([split_hydro_lock.json](../../../../projects/autoline/split/split_hydro_lock.json), FID-001 v1.2 DONE: 4.798 khung · 5-fold theo 114 cụm, sha `774c59f3…`; **không có train cố định** — QĐ 25 bỏ holdout Hydro, mỗi fold lần lượt làm phần chấm, 4 fold còn lại là train). GPT-6.1 Sol tìm vùng (E1, prompt v2.2, dải cáp) đã chạy **258 / 4.798 khung (~5 %)** = 226 khung có lỗi + 32 khung sạch; trải đủ 5 fold:
| Fold AutoLine | Khung có lỗi | Vết | ×1: P · R @ 0,5 · R ghép tâm | ×2: P · R @ 0,5 · R ghép tâm |
|---|---|---|---|---|
| 0 | 48 | 89 | 0,29 · 0,25 · 0,47 | 0,30 · 0,27 · 0,47 |
| 1 | 47 | 74 | 0,48 · 0,31 · 0,53 | 0,43 · 0,30 · 0,47 |
| 2 | 44 | 75 | 0,47 · 0,33 · 0,53 | 0,52 · 0,40 · 0,61 |
| 3 | 44 | 73 | 0,57 · 0,36 · 0,52 | 0,34 · 0,25 · 0,47 |
| 4 | 43 | 78 | 0,37 · 0,28 · 0,51 | 0,32 · 0,22 · 0,46 |
| **tổng** | **226** | **389** | **0,42 · 0,30 · 0,51** | 0,38 · 0,29 · 0,50 |

→ GPT bắt ~1 / 3 vết Hydro theo IoU 0,5, ~1 / 2 theo ghép tâm; dao động giữa fold P 0,29–0,57 (V1). Cùng 226 khung còn có GPT **gọi tên** trên box chuyên gia (EXP-017, 1.416 lượt, M1 0,579). **Detector:** AutoLine **chưa tự train** model nào trên Hydro; checkpoint RF-DETR Hydro đang có là **chép từ LVL-EXP-010** (SO_KE_THUA) — chỉ dùng chạy thẳng LineVue ở EXP-020. *(v1.0 bản đầu dùng nhầm split LVL TRAIN v3 — Andy #863 sửa: phải theo phép chia AutoLine.)*

**LineVue** — AutoLine chỉ có **1 train set = pilot T11 25 ảnh** (dùng làm train ở EXP-021, QĐ 102):
| Nguồn | Ảnh | Kết quả (IoU 0,5 trừ khi ghi khác, 82 vết) |
|---|---|---|
| GPT v2.2 (E1) | 25 / 25 | P 0,42 · R 0,10 |
| GPT prompt mở (E1) | 25 / 25 | P 0,32 · R 0,15 |
| GPT v2.3 (E1) | 25 / 25 | P 0,20 · R 0,26 |
| GPT gọi tên trên box Andy (T11) | 25 / 25 | trùng nhãn Andy 44 / 82 · crushed 0 / 33 |
| RF-DETR Hydro chạy thẳng (EXP-020) | 25 / 25 | R ghép tâm 0,07 — KHÔNG TÍN HIỆU |
| RF-DETR học pilot (EXP-021, kiểm chéo fold 1–3) | 15 / 25 (10 ảnh fold 4–5 chưa chấm) | top 10: R ghép tâm 0,58 · R @ 0,3 0,33 · P 0,10 |
Các lượt GPT của LVL trên LineVue (L50 50 ảnh · Gold LVL v1 50 ảnh · GT1–GT3) chấm bằng nhãn v1.5 → **số KHOÁ QĐ 92**, không trích.

**Kết luận dữ liệu (V1):** điểm nghẽn là **nhãn LineVue chuẩn Hydro**: hiện chỉ 25 ảnh, lệch lớp (không có spaced / broken / bent), và đã dùng hết vai trò thước. Ảnh thô đủ (1.544 ảnh chưa xem).

## 3. Model / thuật toán tốt nhất đã thử, theo khâu
| Khâu (ô slide) | Tốt nhất | Số tốt nhất (thước) | Mức tin | Không dùng (đã thử, thua) |
|---|---|---|---|---|
| Cắt dải cáp (trước ô 3) | **Qwen3-VL 2B khoanh cáp → SAM 3 mask → cắt sát + lề 16 px** | 25 / 25 dải, 0 / 82 box bị cắt (E1) | Vừa | — |
| **Ô 3 — tìm vùng, 0 nhãn** | **GPT-6.1 Sol trên dải cáp ×1, prompt v2.3** | LineVue 15 ảnh: R tâm 0,53 · R @ 0,3 0,33 · P 0,23 · vết < 20 px 4 / 9 · Hydro (GPT-6 Astra) F1 72,1 @ 0,3 | Vừa (LineVue) · Mạnh (Hydro) | Qwen 2B / 4B (Hydro 0,30–0,49) · Grounding DINO (F1 2,6) · SAM 3 prompt chữ (6,1) · GPT-4o (7,0) · VLM nhỏ local |
| Gọi tên lớp (gợi ý) | **GPT M1** — người chốt | Hydro 0,579 · LineVue trùng Andy 54 %, crushed 0 / 33 | Vừa | — (DINOv2-kNN 0,70 Hydro: ứng viên, chưa thử LineVue) |
| **Ô 4 — mask** | **SAM 3 với prompt box** (không điểm) | Hydro: từ box GPT 0,425 ≈ trần 0,483 · lỗi dài kém (long scratch 0,32–0,40) · LineVue **chưa có thước** | Mạnh (Hydro) | SAM 3 prompt điểm (0,27) · GPT polygon (0,346) |
| **Detector khi có nhãn khách** (Stage 1–2) | **RF-DETR Small, ô 512 độ phân giải gốc dọc dải cáp, khởi tạo COCO** (công thức LVL-EXP-056) · lấy nháp: cổng ảnh + IoMin-NMS + top K | ~20 ảnh LineVue: R tâm 0,58 · R @ 0,3 0,33 · P 0,10 (L-b: 0,18, lạc quan) ≈ GPT v2.3 · Hydro đủ nhãn: F1 83,05 · 44 box / lớp: 72,1 | Yếu (LineVue) · Mạnh (Hydro) | RF-DETR Hydro chạy thẳng LineVue (KHÔNG TÍN HIỆU) · YOLO11n (thua ~5) · cả khung ảnh (vết thu còn 3–4 px) |
| Mask khi có nhãn mask | Mask2Former Swin-T (Hydro F1 mask 84,7) | chỉ Hydro | Vừa–Mạnh | RF-DETR-Seg (74,2) |

**Ba điều bằng chứng nói rõ (V1):**
1. **Zero-shot chỉ cho nháp một phần trên LineVue:** GPT bắt vết to rõ; vết mảnh / nhỏ / spaced phần lớn sót, ở mọi prompt (RPT-013).
2. **Detector học nhãn cùng miền mới đủ chất lượng:** Hydro 83 (có nhãn) vs 72 (zero-shot); LineVue ~20 ảnh đã ngang GPT tốt nhất (EXP-021). Đường học Hydro: F1 tăng theo **số lỗi vật lý**, không theo số khung (CAL A4, LVL-EXP-012 / 013).
3. **Nhãn qua công cụ + người duyệt kỹ ≈ nhãn chuyên gia** (Hydro 79,7 vs 79,8 — CAL A12); duyệt qua loa mất ~5,5 điểm → vòng Stage 1 có cơ sở, nhưng người duyệt phải kỹ.

![RF-DETR học ~20 ảnh LineVue vs GPT zero-shot cùng 15 ảnh kiểm](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png)

## 4. Nếu chạy lại Stage 0 từ đầu — cấu hình tốt nhất hiện có
| Ô | Làm | Model / thuật toán | Đầu ra | Chi phí ước (V2–V3) |
|---|---|---|---|---|
| 1 | giữ nguyên | 7 lớp Hydro (FID-007) | — | 0 |
| 2 | **dựng gold LineVue mới**: Andy vẽ **20 ảnh E3** (14 video, chưa xem) theo luật chuẩn Hydro, khoá sha, **đăng ký gold_registry → không bao giờ train** | CVAT (`cvat_t11.py` dùng lại) | gold LineVue ~60–70 vết (ước theo pilot ~3,3 vết / ảnh) | công Andy (~20 ảnh) |
| 3 | nháp tìm vùng trên gold | dải cáp Qwen3-VL 2B + SAM 3 → **GPT-6.1 Sol v2.3 ×1** | box nháp | ~0,1 USD / 25 ảnh (theo lượt prompt mở E1: 0,12 USD) |
| 3b (thêm) | nháp detector | RF-DETR ô dải EXP-021 (25 ảnh pilot) · cổng ảnh + IoMin + top K | box nháp | 0 USD · vài phút GPU |
| 4 | mask cho box nháp | SAM 3 prompt box (FID-008) | mask / OBB | 0 USD · GPU |
| 5 | **chấm nháp trên gold** — ngưỡng **ghi trước** (ACC-04 / OPN-07) | thước E1 (ghép tâm + IoU 0,3 / 0,5) theo lớp | YES / NO + chất lượng nháp theo lớp | 0 |
| → | **NO** (dự đoán) → Stage 1: người gán lô mới trong CVAT, nháp chỉ để gợi ý; **YES** → Stage 1 sửa nháp | — | nhãn LineVue đã duyệt | công Andy |

**Dự đoán ô 5 (V3):** NO — GPT R @ 0,3 ~0,3, RF-DETR 25 ảnh chưa đủ tin cậy. Giá trị của việc chạy lại: có **gold LineVue sạch** để chấm mọi model về sau (slide 1: *"Gold set scores every model, now and later"*) — điều AutoLine đang thiếu.

## 5. Phương án
| | **A — giữ FINAL hiện tại** | **B — chạy lại ô 2 + ô 5 đúng slide (đề xuất)** | **C — model nền Hydro trước** |
|---|---|---|---|
| Làm gì | E2 vẽ tay 10 ảnh → D9 → pipeline v0 + SAM 3 → E3 sửa nháp 20 ảnh → F26 giờ công → rồi mới mở Stage 1 | gold LineVue 20 ảnh E3 → chấm GPT + RF-DETR trên gold (ô 5) → nhánh NO / YES → **mở Stage 1 ngay** (ô 6–10) → RF-DETR train lại theo mốc ~50 / ~100 / ~170 ảnh, chấm trên gold | train RF-DETR Hydro trên phép chia AutoLine (H1) / ô dải Hydro (H-b) → làm khởi tạo cho LineVue |
| Khớp slide James | lệch ô 5 (cổng giờ công thay cổng chất lượng) | **khớp ô 2, ô 5, nhánh NO** | lệch (Hydro không phải dữ liệu khách; QĐ 19 coi là chỗ dựa nhưng EXP-020 thất bại) |
| Tăng recall | không trực tiếp (E2 / E3 không train — QĐ 58) | **có** — mỗi lô Stage 1 thêm nhãn train; gold đo được recall thật | chưa rõ — H-a (~20 phút) trả lời rẻ trước |
| Công Andy | 10 + 20 ảnh (đo giờ) rồi mới gán lô | 20 ảnh gold + các lô Stage 1 (bấm giờ song song → có sẵn số cho F26) | 0 (chỉ GPU) |
| Chi phí máy | ~0,5 USD (kế hoạch E1–E3) | ~0,1 USD / lô GPT + GPU vài phút / lần train | 1 fold ~6 giờ · 5 fold ~14–30 giờ GPU |
| Rủi ro | INCONCLUSIVE cao (mẫu nhỏ, nháp yếu) → tốn công mà không mở được Stage 1 | gold 20 ảnh nhỏ → KTC rộng; người gán không chuyên | tốn GPU, có thể không chuyển miền được |
| Cần quyết | duyệt danh sách E2 / E3 | **QĐ mới:** (1) gold LineVue = 20 ảnh E3 (sửa QĐ 57 "gold khách tuỳ chọn" cho dự án này) · (2) ô 5 chấm chất lượng nháp trên gold, cổng giờ F26 dời sau · (3) nhãn lô Stage 1 được train (sửa QĐ 58 cho lô, E3 vẫn không train vì là gold) · (4) ngưỡng ô 5 ghi trước | duyệt README H1 / H-b |

**Đề xuất (Claude):** **B**, chạy kèm **H-a** (khởi tạo Hydro, ~20 phút GPU, 0 USD) để biết C có đáng làm không. B thay đề xuất QĐ 105 trước đó (bản B dùng E3 làm gold, khớp slide 1 hơn).

**Ngưỡng ô 5 — gợi ý để Andy chốt trước khi chấm (V3, chưa có căn cứ đo):** YES nếu nháp đạt **R ghép tâm ≥ 0,7 và P ≥ 0,3** trên gold theo vết chung (báo riêng theo lớp, ACC-04 b). Dưới mức đó → NO.

## 6. Việc tiếp nếu Andy chọn B
1. Ghi QĐ + cập nhật bộ FINAL (lưu đồ · CONS-040 Gate 2 · `bo_chot.yaml`) + SRS (CS-002, CS-006) + pipeline cùng lượt (RPT-012 luật 8).
2. Đăng ký 20 ảnh E3 vào `configs/gold_registry.yaml` (leak_guard chặn train) → đẩy CVAT → Andy vẽ (chạy `bam_gio.py` song song).
3. Chấm GPT v2.3 (~0,1 USD — xin Andy) + RF-DETR EXP-021 trên gold → báo ô 5 + sổ cái.
4. Lô Stage 1 đầu: 10 ảnh E2 + ~20 ảnh mới → nháp → Andy duyệt → train lại RF-DETR (mốc ~55 ảnh) → chấm gold → đường học.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-03 | Andy phiên 18 #861 — viết mới: đối chiếu slide 1 · đánh giá dữ liệu · model tốt nhất theo khâu · cấu hình chạy lại Stage 0 · 3 phương án A / B / C, đề xuất B |
