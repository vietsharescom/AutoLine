# ALN-EXP-029 — Gán lớp tự động (khâu B): chọn kỹ thuật tốt nhất theo từng lớp — GPT M1 · DINOv2-kNN · RF-DETR 4 lớp · Hydro 7 giữ đầu 7 lớp (· CLIP tuỳ chọn) — thước Hydro + gold E3
ID: ALN-EXP-029 | Version: v0.3 | Status: DRAFT | Date: 2026-11-04
Truy vết: SRS-S1-005 · QĐ 119 (tự động gán nhãn cao nhất — máy **điền sẵn lớp**, người kiểm) · CONS-040 X5 · [ALN-CONS-044](../../docs/records/consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.1 D7 / D12 / D12.5 / D12.7 · FID-000 v0.7 §3.15 N2 / N5 / N6 · [ALN-EXP-017](../ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) · T11 `runs/ALN-044/m1/ket_qua.json` · [ALN-EXP-027](../ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) | Bước pipeline: 8 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-029 -- python experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/gt.py --buoc <k1|k2|k3|r7k|k4|cham>` | Phần nặng: `runs/ALN-EXP-029/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-167** | Train gộp nguồn? **KHÔNG** (R7k train tiếp Hydro 7 trên 23 ảnh pilot LineVue — Hydro chỉ qua trọng số khởi tạo) | Chỉ số chính: **P / R theo từng lớp + macro-F1** trên vết gold E3 (box gold) và trên 236 đơn vị Hydro; quyết **theo lớp**
Stage: 0

<!-- Andy phiên 19: "chưa thấy đề cập detect [lớp]" · "tối nay thử luôn" · QĐ 119 "duyệt 0-B + 0-F" · "viết từng fid thử nghiệm theo trình tự ưu tiên" (thứ 3).
     v0.3 viết lại theo CONS-044 v1.1 (GPT 3 vòng · Copilot 3 vòng · QĐ 119): bỏ G2 / Grounding DINO · thêm cột Hydro · chấm lớp trên box gold cho mọi nhánh · toàn chuỗi · 3 mức theo lớp · ECE. CHƯA viết code, CHƯA chạy. -->

## 1. Mục tiêu
QĐ 119: AutoLine phải **tự gán đúng lớp**, người chỉ xác nhận / sửa. Thí nghiệm chọn **kỹ thuật gán lớp tốt nhất cho từng lớp** và xác định **lớp nào đã điền sẵn được (L2)**:
- **Q1:** với vùng đã biết là vết (box gold), kỹ thuật nào gán đúng lớp nhất — **theo từng lớp**?
- **Q2:** lớp nào bị nhầm sang lớp nào (crushed ↔ long scratch …); kỹ thuật có biết **từ chối** khi không chắc không; nếu chỉ nhận gợi ý tin cậy cao thì lỗi còn bao nhiêu, độ phủ còn bao nhiêu?
- **Q3:** **toàn chuỗi** — vết máy tự tìm (U2 / Hydro 1) **và** gán đúng lớp được bao nhiêu %?
- **Q4:** kết quả trên **nhãn chuyên gia Hydro** (thước mạnh) có cùng chiều với gold E3 LineVue (thước nội bộ) không?

**Đã thử trước đây:** EXP-017 (Hydro, 236 đơn vị): GPT **M1 0,579** · M2 thuộc tính → luật **0,252 FAIL** (bỏ) · M1 theo lớp: spaced 68 / 81 · long scratch 22 / 24 · welded 11 / 17 · deposit 23 / 39 · broken 18 / 31 · **crushed 10 / 29** · **bent 2 / 15** · T11 (LineVue pilot, box Andy): M1 **44 / 82**, **crushed 0 / 33** (25 → long scratch) · dự án trước: tên tự do GPT trôi, không quy về lớp; hỏi từng lớp → "đồng ý giả"; DINOv2-kNN Hydro ~0,70 (tập khác — chỉ hướng) · EXP-020: RF-DETR Hydro 7 dùng thẳng trên LineVue không tín hiệu.

## 2. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
**Thước (2 cột):**
| Thước | Đơn vị | Lớp có | Ghi chú |
|---|---|---|---|
| **Gold E3 LineVue** | 60 vết lớp (crushed 26 · long scratch 24 · deposit 7 · welded 3); 20 `bat_dinh` không chấm | 4 / 7 | gold nội bộ, cùng 14 lượt quay với pilot; người vẽ = Andy |
| **Hydro (nhãn chuyên gia)** | **cùng 236 đơn vị vết EXP-017** (193 nhóm / 226 khung) | 7 / 7 | mẫu kNN / train **chỉ từ fold khác** (phép chia khoá AutoLine `split_hydro_lock.json`); RF Hydro 7 vào cột này **chỉ khi** kiểm 0 giao nhau giữa dữ liệu train checkpoint (LVL-EXP-010) và 236 đơn vị — không kiểm được → để trống, ghi lý do |

**Kỹ thuật (mọi nhánh chấm trên crop box thước — chống selection bias):**
| Mã | Kỹ thuật | Học từ | Cách ra lớp + độ tin cậy | Chi phí |
|---|---|---|---|---|
| **K1** | GPT-6.1 Sol **M1** (prompt / schema `m1` của `declare`, như T11 / EXP-017; thẻ lớp hồ sơ hydro7, được trả `uncertain`) | không (zero-shot) | **3 lượt**, đa số ≥ 2 / 3; tin cậy = tỉ lệ phiếu; lệch → `uncertain` | gold ~0,6–0,8 USD · Hydro: **dùng lại** kết quả EXP-017 (0 USD) |
| **K2** | **DINOv2-small** embedding crop → **k-NN k = 5** cosine, bỏ phiếu theo khoảng cách | gold E3: 80 vết pilot (bỏ P17 / P19) · Hydro: fold khác | tin cậy = tỉ lệ phiếu × độ gần; xa mọi mẫu (ngưỡng chọn trên mẫu) → `uncertain` | 0 USD |
| **K3** | RF-DETR **đầu 4 lớp** (12 model EXP-027: Hydro 1 / Hydro 7 / COCO / +E2) chạy trên **crop quanh box thước** (box + lề 50 %), lấy lớp của box điểm cao nhất có IoU ≥ 0,3 với box thước | 23 ảnh pilot (± E2) | tin cậy = điểm detector; không box → `uncertain` | 0 USD · ~5 phút GPU |
| **R7k** | RF-DETR khởi tạo **Hydro 7 lớp giữ nguyên đầu 7 lớp** (ánh xạ 4 lớp pilot → ID Hydro, kiểm bằng test), train tiếp 23 ảnh pilot × 3 seed (guard FID-013 trước train) | Hydro + pilot | như K3 | 0 USD · ~18 phút GPU |
| K4 *(tuỳ chọn)* | **CLIP** ViT-L/14-336 so crop với câu mô tả lớp (từ thẻ lớp) | không | softmax; tin cậy = xác suất | 0 USD · cần chép ~0,9 GB (§7) |
| **Kết hợp** | đồng ý ≥ 2 kỹ thuật → lớp đó, tin cậy cao; bất đồng → 2 ứng viên | — | báo riêng "khi K1 và K2 đồng ý" | — |
**Bỏ (có căn cứ):** G2 tên tự do → từ điển (GPT vòng 1 dòng 79; dự án trước) · Grounding DINO (GPT / Copilot) · M2 thuộc tính (FAIL).

**Toàn chuỗi (Q3):** nháp U2 seed 0 và Hydro 1 seed 0 (EXP-027, điểm làm việc đã chốt) × K1 / K2 / K3 → `end_to_end_recall` (% vết gold **tìm được và đúng lớp**) + `end_to_end_precision` (FID-000 v0.7 N2).

**Chỉ số (FID-000 v0.7 N5):** P / R / F1 **theo lớp** · macro-F1 · balanced accuracy · ma trận nhầm · **coverage** · **selective accuracy** · **uncertain rate** · nhất quán 3 lượt (K1) · **ECE theo lớp** (hiệu chỉnh tin cậy) · đường "độ đúng ↔ độ phủ" khi nâng ngưỡng tin cậy · KTC bootstrap theo lượt quay (gold) / cụm (Hydro) · leave-one-video-out (N10).

**Mức ghi trước — theo TỪNG LỚP (thay luật macro của v0.2):**
| Mức | Luật (trên thước gold E3; Hydro làm đối chiếu) | Nghĩa ở Stage 1 |
|---|---|---|
| **Human-assist candidate → L2** (điền sẵn) | P lớp (selective, trên phần không từ chối) cận dưới KTC ≥ **0,60** **và** coverage ≥ **0,50** **và** cùng chiều trên Hydro (nếu có lớp đó) | máy **điền sẵn lớp + tin cậy**, người xác nhận / sửa |
| **Research signal** | hơn baseline (lớp đông nhất) nhưng chưa đạt L2 | điền sẵn **kèm cờ "kiểm kỹ" + 2 ứng viên** |
| **Chưa dùng** | P lớp ≤ baseline hoặc lớp < 5 vết trên gold | để trống — người chọn |
| Auto-accept (L3) | **không quyết ở đây** — cần ≥ 2 lô mới + lỗi lọt (FID-000 v0.7 N6 / N8) | — |
Số 0,60 / 0,50 là **đề xuất Claude (V3)** — GPT vòng 3 khuyên đặt ngưỡng sau khi biết phân bố lỗi; ở đây không có tập riêng để audit trước → **Andy chốt** (§7) trước khi chạy. Lớp welded (3 vết) / deposit (7 vết) trên gold: chỉ xu hướng — dựa vào cột Hydro.

**Kiểm (E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm (BH-M1) | vết lớp (gold 60 · Hydro 236); vết < 20 px báo riêng |
| Cách ghép (BH-M2) | K1–K4 trên crop **box thước** (không ghép); toàn chuỗi: ghép **IoU 0,5** 1–1 (FID-000 §3.5) |
| IoU + lý do (BH-M3) | 0,5 (số chính, CA-029); 0,3 chẩn đoán |
| Nguồn gốc thước (BH-M4) | gold E3: Andy vẽ mù (`86e6344f…`) · Hydro: chuyên gia Hydro-Québec |
| Luật trạng thái (BH-M5) | 3 mức theo lớp ở bảng trên; KTC theo lượt quay / cụm |
| Chọn cấu hình trên tập nào; gold đọc mấy lần (BH-M7 / M8) | k = 5, ngưỡng `uncertain` K2, lề crop K3 **cố định trước** hoặc chọn trên **pilot** (kiểm chéo theo lượt quay); gold E3 **chấm một lượt** (lần đọc thứ 2 sau EXP-027 — §7) · Hydro: fold chấm không dùng chọn |
| Giao nhau (BH-D3 / M9) | mẫu K2 / train R7k chỉ pilot trừ P17 / P19 (guard FID-013) · Hydro: mẫu / train từ fold khác · RF Hydro 7 checkpoint: kiểm giao nhau 236 đơn vị trước khi chấm cột Hydro |
| Thử khô (BH-P3) | 2 vết mỗi kỹ thuật trên **pilot** trước |
| Số trích (BH-R8) | EXP-017 `ket_qua.json` · T11 `runs/ALN-044/m1/ket_qua.json` · EXP-027 `run-20261104t015157z-33f1fa` |

**Chi phí:** GPT ~0,6–0,8 USD (K1 gold, 3 lượt; Hydro dùng lại) · GPU ~30–50 phút (K3 + R7k train + K2) · 0 USD còn lại · chép DINOv2-small 85 MB (+ CLIP 0,9 GB nếu K4).

## 3. Cách chạy
1. `--buoc k1` · `--buoc k2` · `--buoc k3` · `--buoc r7k` (train → dự đoán) · `--buoc k4` (nếu duyệt) → dự đoán lớp + tin cậy, lưu `runs/ALN-EXP-029/`.
2. `--buoc cham` → bảng theo lớp × kỹ thuật × thước + ma trận nhầm + đường độ đúng ↔ độ phủ + toàn chuỗi → `ket_qua.json` + hình → README §4–6 → Word → sổ cái.
Dữ liệu: ALN-DS-003 (gold E3 · pilot b3) · ALN-DS-002 (236 đơn vị EXP-017, phép chia `split_hydro_lock.json`).

## 4. Kết quả
(điền sau khi chạy)

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung — **không phải "độc lập theo video"**. Ảnh cùng cụm gold (P17 / P19) loại khỏi mẫu K2 và train R7k (QĐ 114). Andy vẽ cả pilot lẫn gold. Gold chỉ có 4 / 7 lớp — spaced / broken / bent chỉ đo trên cột Hydro.

## 5. Kết luận
(điền sau khi chạy)

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
(điền sau khi chạy) — Không: M2 thuộc tính (FAIL) · tên tự do → từ điển · hỏi từng lớp · Grounding DINO · gộp crushed / long scratch.

## 7. Câu hỏi cho Andy (trả lời trước khi duyệt)
1. **Ngưỡng L2 theo lớp**: P selective cận dưới ≥ 0,60 và coverage ≥ 0,50 — giữ hay sửa?
2. **Chi GPT ~0,6–0,8 USD** (K1 trên gold, 3 lượt)? **Đề xuất có.**
3. **Chép DINOv2-small 85 MB** (dùng chung EXP-032)? **Đề xuất có.** · **K4 CLIP** (chép ~0,9 GB)? **Đề xuất để sau** (chạy khi K1–K3 không lớp nào đạt L2).
4. **Đọc gold E3 lần 2** cho gán lớp (một lượt)? **Đề xuất có.**

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-04 | Viết lại theo QĐ 119 / CONS-044 v1.1: mục tiêu máy điền sẵn lớp · thước 2 cột (gold E3 + Hydro 236 đơn vị) · mọi nhánh chấm trên crop box thước · R7k · K4 CLIP tuỳ chọn · toàn chuỗi · chỉ số FID-000 v0.7 N5 · **mức theo từng lớp** (L2 / Research / Chưa dùng) thay luật macro · bỏ G2 / Grounding DINO |
| v0.2 | 2026-11-04 | + G2 tên tự do · R7k · câu DINO |
| v0.1 | 2026-11-04 | DRAFT đầu |
