# ALN-EXP-038 — Điền lớp Stage 1 trên nhãn mới (sau ALN-176): đầu-cuối từ box nháp Stage 0 + chẩn đoán trên box ground truth
ID: ALN-EXP-038 | Version: v0.1 | Status: DRAFT | Date: 2026-11-05
Truy vết: SRS-S1-005 · **QĐ 151** (hướng: số chính đầu-cuối + chẩn đoán box GT) · QĐ 136 (luôn điền sẵn lớp) · QĐ 138 / ALN-176 (nhãn crushed đã sửa) · QĐ 148 (box nháp thô A) · QĐ 149 (giao box / OBB + lớp) · QĐ 142 (số chính box thẳng) · [ALN-EXP-029](../ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) v1.0 (INCONCLUSIVE trên nhãn cũ) | Bước pipeline: Stage 1 ô 7–8 (điền lớp) · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-038 -- python experiments/ALN-EXP-038_20261105_DIEN_LOP_DAU_CUOI_NHAN_MOI/dl.py --buoc <a|b|cham>` | Phần nặng: `runs/ALN-EXP-038/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-182** (thay ALN-181) | Train gộp nguồn? **KHÔNG** (học trên pilot; L01 chỉ nhánh phụ) | Chỉ số chính: **R đầu-cuối @ IoU 0,5** = vết có box nháp khớp **và** lớp điền đúng / số vết (từng thước E3 · Q4)
Stage: 0

## 1. Mục tiêu
Andy phiên 23: *"crushed + long scratch tôi đã tách vẽ ra rồi sao còn ở đây? thử nghiệm này sẽ chạy từ stage 0 hay chạy từ ground truth"* → *"vì sao không chạy từ đầu stage 0"* → *"làm đi"*.
EXP-029 đo bộ điền lớp trên **box ground truth** (box Andy vẽ) và trên **nhãn crushed cũ** → INCONCLUSIVE, lỗi chính crushed ↔ long scratch. Sau ALN-176 Andy đã đổi **119 / 139** box crushed sang long scratch. Câu hỏi:
- **Q1 (số chính — đầu-cuối):** Stage 1 thật: box nháp Stage 0 (QĐ 148) → máy điền lớp → bao nhiêu vết **vừa có box khớp vừa đúng lớp**, người phải đổi lớp bao nhiêu box?
- **Q2 (chẩn đoán — box GT):** khi box đúng, máy gọi lớp đúng bao nhiêu (tách lỗi tìm vết khỏi lỗi gọi lớp)?
- **Q3:** engine nào (A1 / A2 / A3) hơn **đường cơ sở (baseline) "luôn điền lớp đông nhất"** — sau ALN-176 lớp đông nhất là long scratch, đường cơ sở này đã rất mạnh — và có bắt được lớp ít (crushed · deposit · welded) không?

## 2. Kết quả trước đây (đọc lại)
| Nguồn | Số | Ghi chú |
|---|---|---|
| EXP-029 (nhãn cũ, box GT) | macro-F1 A1 E3 0,305 / Q4 0,507 · đường cơ sở 0,204 / 0,166 · K5 0,272 / 0,308 | INCONCLUSIVE; deposit / welded gần như luôn sai |
| ALN-176 / RPT-021 v1.1 (QĐ 138) | đổi 119 · giữ 20 crushed (pilot 12 · L01 6 · E3 2 · E2 0 · Q4 0) | nhãn mới khoá `runs/ALN-176/cvat/*_qd138.json` |
| EXP-030 b2 / EXP-036 | box nháp thô A: R @ 0,5 pilot 0,408 · Q4 0,164 · R tâm ~0,76–0,82 · pilot khớp 31 / 76 vết | box nháp lệch vết dài |
| L01 (RPT-020) | 58 / 69 box máy phải gán lớp tay (phần A lớp để trống) | đo công người |

## 3. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
### 3.1 Dữ liệu (nhãn mới QĐ 138 — đăng ký `configs/data_sources.yaml`)
| Vai trò | Bộ | Vết theo lớp (nhãn mới) | Ghi chú |
|---|---|---|---|
| **Học (chính)** | pilot T11, 23 ảnh (bỏ P17 / P19, QĐ 114) | 76: long scratch 55 · crushed 12 · deposit 8 · welded 1 (V0, đếm tệp nhãn học) | 15 lượt quay |
| Học (nhánh phụ) | + L01 | + 60: long scratch 53 · crushed 6 · deposit 1 (V0) | sửa từ nháp máy → **không vào số chính** |
| **Thước 1** | gold E3 (nhãn `7c8fbdf6…`) | 60: long scratch 48 · deposit 7 · welded 3 · crushed 2 (V2 — **suy** từ số đổi ALN-176, chưa mở tệp) | đọc **một lượt** ở `--buoc cham`, sổ `runs/ALN-EXP-027/so_doc_gold.jsonl` (lần 13) |
| **Thước 2** | Q4 (nhãn `79338b8b…`) | 55: long scratch 48 · deposit 7 · crushed 0 (V2 — suy) | sổ `runs/ALN-EXP-038/so_doc_q4.jsonl` |
E3 · Q4 · pilot cùng các lượt quay (khác cụm khung) → `CUNG_VIDEO_KHAC_KHUNG`. Nhóm lượt quay: **dùng lại** `runs/ALN-EXP-029/fold.json` (5 nhóm, sha `6af22798…`) — kiểm sha trước khi học.

### 3.2 Box nháp Stage 0 (đã có — không gọi lại API, không train)
Cấu hình khoá `configs/stage1_nhap.yaml` (QĐ 125: GPT v2.3 lượt 0 ∪ RF-DETR `p23_hydro1` gate / IoMin / top 7, U2, tâm trong dải cáp giãn 8 px), **box thô A** (QĐ 148):
| Bộ | GPT | RF-DETR | Mask dải cáp |
|---|---|---|---|
| pilot | `runs/ALN-EXP-019/goi_lv_v23.jsonl` | kiểm chéo 5 fold seed 0 (EXP-032 `tp.rf_cv(0)`) | `runs/ALN-EXP-019/dai_cap/mask` |
| E3 | `runs/ALN-EXP-027/goi_e3_v23.jsonl` | `runs/ALN-EXP-027/preds/p23_hydro1_s0.json` | `runs/ALN-EXP-027/dai_cap/mask` |
| Q4 | `runs/ALN-EXP-032/q4/goi_q4_v23_3luot.jsonl` | `runs/ALN-EXP-032/q4/preds/p23_hydro1_s0.json` | `runs/ALN-EXP-032/q4/dai_cap/mask` |
Dùng lại `nap_nhap` của EXP-030 (`m3.py`), thêm nhánh E3 cùng công thức.

### 3.3 Engine điền lớp (tầng A EXP-029 — hàm thuần `ta.py`, không đổi)
A1 DINOv2-small kNN k 5 · A2 linear probe C 1 · A3 prototype · K5 chỉ hình học box (đối chứng) · **đường cơ sở = lớp đông nhất trong phần học nhóm** (= long scratch ở mọi nhóm, V2). Cỡ crop (s10 / s50) + ngưỡng cờ "kiểm kỹ" chọn **lại** trên pilot nhãn mới bằng kiểm chéo lồng để-một-lượt-quay-ra (như EXP-029 §2.3 / §2.4), khoá `khoa_lop.json` + sha **trước** khi mở E3 / Q4. Tầng B (RF-DETR R7k / K3 có đầu lớp) **không** chạy lại (≈ 67 phút GPU) — xem §9 câu 3.
Mỗi box (GT hoặc nháp) được đoán bởi engine **chưa thấy lượt quay của nó** (học pilot trừ lượt quay của nhóm đang chấm; pilot đầu-cuối: để-một-lượt-quay-ra).

### 3.4 Chỉ số (ghi trước)
**Ghép box nháp ↔ vết:** `score.match_frames` 1–1, box thẳng (QĐ 142); `bat_dinh` không chấm.
| Chỉ số | Định nghĩa | Vai trò |
|---|---|---|
| **R đầu-cuối @ 0,5** | vết có box nháp khớp IoU ≥ 0,5 **và** lớp điền = lớp vết / số vết | **số chính** (từng thước) |
| Lớp đúng trên box khớp @ 0,5 | đúng lớp / box nháp khớp | tách lỗi lớp khỏi lỗi box |
| R đầu-cuối tâm | như trên, ghép theo tâm (`R_tam`, FID-000) | chẩn đoán — nhiều vết hơn (IoU 0,5 chỉ ~9 / 55 vết Q4) |
| **Box phải đổi lớp** | box nháp khớp (tâm) có lớp điền sai — số + % + / ảnh | thao tác người (QĐ 136) |
| Box GT — chẩn đoán | độ đúng · recall / precision từng lớp · ma trận nhầm · macro-F1 trên các lớp có ≥ 1 vết thước | so EXP-029 |
| Lớp ít (crushed · deposit · welded) | recall gộp + từng lớp (số đếm, không %) | Q3 |
| Cờ "kiểm kỹ" | % box có cờ · độ đúng phần không cờ / có cờ (như EXP-029) | mô tả |
KTC 95 % bootstrap theo lượt quay (cặp với đường cơ sở). Báo **E3 riêng · Q4 riêng**; pilot (OOF) chỉ mô tả.

### 3.5 Quyết (ghi trước)
| Kết luận | Luật (trên **cả** E3 và Q4, ghép tâm, ngoài fold) | Stage 1 (FID-009 phần B) |
|---|---|---|
| **Engine điền lớp** | cùng một engine A: số box phải đổi lớp **ít hơn đường cơ sở** trên mỗi thước **và** recall lớp ít gộp ≥ 1 / 3 trên E3 + Q4 gộp | điền bằng engine này; dưới ngưỡng → cờ |
| **Điền lớp đông nhất** | không engine nào đạt dòng trên | điền **long scratch** mọi box + cờ những box engine A tốt nhất nói khác (người xem kỹ) |
| Lớp < 10 vết trên E3 + Q4 (crushed 2 · welded 3) | chỉ mô tả | luôn cờ khi máy nói lớp đó |
Ngưỡng 1 / 3 là quy ước vận hành chốt trước (Claude, V3) — không phải ngưỡng khoa học.

### 3.6 Kiểm (E11)
| Ô | Điền |
|---|---|
| Đơn vị đếm | vết (E3 60 · Q4 55) · box nháp (E3 / Q4 đếm ở `--buoc a`, không mở nhãn) |
| Cách ghép | 1–1 `score.match_frames`, IoU 0,5 box thẳng (chính) · tâm (chẩn đoán) |
| Nguồn gốc thước | Andy vẽ mù (E3, Q4); nhãn sửa crushed QĐ 138 (Andy xem lại cùng task 55) |
| Chọn cấu hình trên tập nào | crop + ngưỡng cờ: **pilot** kiểm chéo lồng; k 5, C 1 cố định |
| Giao nhau | 0 ảnh học trong thước (sha + mã) · nhóm lượt quay `fold.json` EXP-029 · P17 / P19 bỏ |
| Thử khô | 12 vết pilot giả thước — chỉ kỹ thuật |
| Kiểm tự động (dừng nếu sai) | số box vào = ra · sha nhãn mới khớp `data_sources.yaml` · sha `fold.json` · embedding NaN → dừng · khoá `khoa_lop.json` tồn tại trước khi mở thước |
| Số trích | EXP-029 §4 · EXP-030 §5 · EXP-036 §5 · RPT-021 v1.1 §5 |

### 3.7 Chi phí
**0 USD** (không gọi API) · GPU vài phút (DINOv2 trên crop) · không train · Andy 0 phút.

## 4. Cách chạy
1. `--buoc a` — kiểm sha nhãn mới + `fold.json` · dựng box nháp pilot / E3 / Q4 (đếm, **không mở nhãn thước**).
2. `--buoc b` — đặc trưng DINOv2 crop box GT pilot + crop box nháp 3 bộ · chọn crop + ngưỡng cờ trên pilot → khoá `khoa_lop.json`.
3. `--buoc cham` — đọc E3 (một lượt, ghi sổ) + Q4 (ghi sổ) → chỉ số §3.4 → luật §3.5 → `ket_qua.json` + hình → README §5–7 → báo cáo + sổ cái → đề xuất FID-009 phần B.

## 5. Kết quả
*(chưa chạy — README DRAFT)*

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: E3 và Q4 cùng các lượt quay với pilot (khác cụm khung). Chia nhóm lượt quay giảm rò **trong** bộ dữ liệu này, không tạo bộ kiểm độc lập. Andy vẽ cả dữ liệu học lẫn thước và tự sửa nhãn crushed (QĐ 138). Gold E3 đã đọc 12 lần (lần này 13).

## 6. Đánh giá, bài học
*(sau khi chạy)*

## 9. Tờ trình — Andy cần quyết
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | Số chính = **R đầu-cuối @ IoU 0,5** (theo QĐ 142 / CA-029), nhưng **luật quyết engine dùng ghép tâm** (IoU 0,5 chỉ ~9 / 55 vết Q4 khớp — quá ít để so lớp) | **Đồng ý** |
| 2 | So với **đường cơ sở "luôn long scratch"** (sau ALN-176 long scratch ≈ 80–87 % vết thước) — engine phải **bớt box đổi lớp** và bắt được lớp ít ≥ 1 / 3 | **Đồng ý** |
| 3 | Tầng B (RF-DETR R7k có đầu lớp, ~67 phút GPU) **không** chạy lại lần này | **Không chạy** — để sau nếu tầng A không đạt |
| 4 | Duyệt README v0.1 để code `dl.py` (test trước cho phần ghép + đếm) và chạy | **Duyệt** |

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-05 | Bản đầu theo **QĐ 151** (Andy "làm đi" sau đề xuất: số chính đầu-cuối từ nháp Stage 0 + chẩn đoán box GT, nhãn mới ALN-176). **Chờ Andy duyệt chính README này** (QĐ 109) |
