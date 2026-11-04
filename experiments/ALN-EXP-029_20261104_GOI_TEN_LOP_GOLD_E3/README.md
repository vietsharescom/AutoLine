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

## 9. Tờ trình duyệt — tổng hợp (đọc phần này là đủ để quyết)

### 9.1. Việc gì, vì sao
QĐ 119: máy phải **điền sẵn lớp**, người chỉ xác nhận / sửa. Hiện chưa biết **kỹ thuật nào gán lớp đúng nhất cho từng lớp** trên vết LineVue, và lớp nào đã đủ tin để điền sẵn (L2). EXP-029 so 4 kỹ thuật (+ 1 tuỳ chọn) trên **cùng crop box thước** (box gold — tách khâu tìm vết khỏi khâu gán lớp), theo từng lớp, có từ chối (`uncertain`) và độ phủ.

### 9.2. So sánh kỹ thuật (đã có gì, kỳ vọng gì)
| Mã | Kỹ thuật | Bằng chứng đã có (V0 — số trong hồ sơ) | Kỳ vọng / rủi ro |
|---|---|---|---|
| K1 | GPT M1 zero-shot, 3 lượt đa số | Hydro EXP-017: **0,579** (crushed 10 / 29 · bent 2 / 15) · LineVue T11: 44 / 82, **crushed 0 / 33** · gọi 3 lượt (RPT-019 §5): đổi tên 13 %, sai ổn định 27–35 %, không có điểm tin cậy | 3 lượt chỉ sửa phần "đổi tên", **không** sửa phần sai ổn định → crushed nhiều khả năng vẫn yếu |
| K2 | DINOv2-small k-NN (k = 5) trên 80 vết pilot | dự án trước ~0,70 trên tập khác (chỉ hướng) · model **đã có** `models/dinov2_small` | học từ chính ảnh LineVue → kỳ vọng hơn K1 ở crushed / long scratch; ít mẫu deposit / welded |
| K3 | RF-DETR đầu 4 lớp (13 thư mục model EXP-027 có sẵn) chạy trên crop | chưa đo lớp riêng | 0 USD, ~5 phút GPU |
| R7k | Hydro 7 lớp giữ đầu 7 lớp, train tiếp pilot | chưa thử | ~18 phút GPU |
| K4 | CLIP (tuỳ chọn) | — | để sau, chỉ khi K1–K3 không lớp nào đạt |

### 9.3. Thay đổi từ khi viết v0.3 — cần Andy quyết (quan trọng)
1. **Mâu thuẫn với FID-000 N6 (đã APPROVED, QĐ 120):** lớp có **< 30 vết** trên thước dùng để xét → L2 **INCONCLUSIVE, giữ L1**. Gold E3 chỉ có crushed 26 · long scratch 24 · deposit 7 · welded 3 → **cả 4 lớp dưới 30**. Chạy trên gold E3 một mình thì **không lớp nào được kết luận L2**, chỉ ra "ứng viên L2" — bảng mức §2 phải đọc theo N6.
2. **Cách gỡ (đề xuất):** thêm **lô Q4** (Andy vẽ mù, khoá `a5a13fa8…`: crushed 26 · long scratch 22 · deposit 7) làm **thước thứ 2** → gộp E3 + Q4: **crushed 52 · long scratch 46** (≥ 30 → xét L2 được) · deposit 14 · welded 3 (vẫn INCONCLUSIVE). Điều kiện: Q4 dùng làm **thước** (không vào train / mẫu K2) — đây chính là câu "Q4: thước hay train" Andy đang để mở. Q4 cùng lượt quay với pilot (`CUNG_VIDEO_KHAC_KHUNG` như E3).
3. **Số lần đọc gold E3:** sổ `so_doc_gold.jsonl` đã có **6** lần (2 lượt chấm EXP-027 + EXP-033 lovo + 3 lần vẽ hình minh hoạ EXP-033 `make_anh.py`) → EXP-029 là lần **thứ 7**, không phải "lần 2" như §2 / §7 ghi.
4. **Thước đã có code:** `class_metrics` (N5) · `muc_tu_dong` (N6) · `precision_ba_loai` (N2) trong `score.py` FID-000 v0.9, canary C29 / C32 / C37 xanh → EXP-029 chỉ cần code chạy kỹ thuật, không cần viết thước mới.
5. **DINOv2-small đã chép** (dùng cho EXP-032) → câu 3 §7 về chép DINOv2 không còn cần.

### 9.4. Chi phí · thời gian · rủi ro
- **Chi phí ước tính (V3):** GPT K1 trên E3 ~0,6–0,8 USD; nếu thêm Q4 (55 vết × 3 lượt) thêm khoảng tương đương → **tổng ~1,2–1,6 USD**. Hydro: dùng lại EXP-017 (0 USD). GPU ~30–50 phút. Andy: 0 phút (không phải chấm tay).
- **Rủi ro chính:** ít vết / lớp → KTC rộng; người vẽ thước = Andy (một người); Q4 + E3 cùng lượt quay với pilot (mẫu K2 / train R7k) → lạc quan hơn video mới. Ghi giới hạn, không chặn.
- **Không thay đổi:** QĐ 119 · L3 không quyết ở đây.

### 9.5. Andy cần quyết
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | Duyệt README để chạy (bản v0.4 sửa §2 theo 9.3: mức đọc theo N6, số lần đọc gold) | **Duyệt** |
| 2 | Thêm **Q4 làm thước thứ 2** cho gán lớp (Q4 → thước, không train) | **Có** — để xét L2 được cho crushed / long scratch ngay |
| 3 | Ngưỡng L2: P selective cận dưới KTC ≥ **0,60** và coverage ≥ **0,50** | **Giữ, `PROVISIONAL`** (N6) — chỉnh sau khi thấy phân bố lỗi |
| 4 | Chi GPT ~1,2–1,6 USD (K1 trên E3 + Q4, 3 lượt) — hoặc ~0,6–0,8 USD nếu chỉ E3 | **Có** |
| 5 | K4 CLIP (chép ~0,9 GB) | **Để sau** |

### 9.6. Sau khi duyệt
Code `gt.py` (k1 / k2 / k3 / r7k / cham) → thử khô 2 vết / kỹ thuật trên pilot → chạy → bảng lớp × kỹ thuật × thước + ma trận nhầm + đường độ đúng ↔ độ phủ + toàn chuỗi (U2 / Hydro 1) → README §4–6 + hình + Word → sổ cái → **cấu hình lớp cho FID-009** (lớp nào L2 / kiểm kỹ / để trống).

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 + tờ trình | 2026-11-04 | Andy phiên 21 "viết trình kế hoạch các phần này" → thêm **§9 tờ trình duyệt**: so sánh kỹ thuật + bằng chứng · **mâu thuẫn FID-000 N6** (4 lớp gold E3 đều < 30 vết → L2 INCONCLUSIVE) + đề xuất thêm Q4 làm thước (crushed 52 · long scratch 46) · số lần đọc gold = lần 4 · thước đã có code v0.9 · DINOv2 đã chép · 5 câu quyết. §1–§7 chưa sửa — sửa thành v0.4 sau khi Andy trả lời |
| v0.3 | 2026-11-04 | Viết lại theo QĐ 119 / CONS-044 v1.1: mục tiêu máy điền sẵn lớp · thước 2 cột (gold E3 + Hydro 236 đơn vị) · mọi nhánh chấm trên crop box thước · R7k · K4 CLIP tuỳ chọn · toàn chuỗi · chỉ số FID-000 v0.7 N5 · **mức theo từng lớp** (L2 / Research / Chưa dùng) thay luật macro · bỏ G2 / Grounding DINO |
| v0.2 | 2026-11-04 | + G2 tên tự do · R7k · câu DINO |
| v0.1 | 2026-11-04 | DRAFT đầu |
