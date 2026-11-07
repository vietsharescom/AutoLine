# ALN-EXP-045 — F1 + FN audit: box máy sai vì đâu, vết máy bỏ sót là gì
ID: ALN-EXP-045 | Version: v0.1 | Status: DRAFT | Date: 2026-11-07
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 119 · QĐ 161 · QĐ 164 · **QĐ 165** ([RPT-032](../../docs/records/reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) §3A giai đoạn 1) · protocol [ALN-REF-016](../../docs/records/references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) v0.1 | Bước pipeline: 8 (Good enough? — chẩn đoán nháp)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-045 -- python experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/f1.py --buoc <gom|trang|tong_hop>` | Phần nặng: `runs/ALN-EXP-045/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG — không train | Chỉ số chính theo E10 (§13.1): không đo P / R model; đo **tỉ lệ nguyên nhân** + **tỉ lệ "vết thật chưa vẽ"**
Stage: 0
Backlog: **ALN-203** · 0 USD · Andy gán 30–60 phút

## 1. Mục tiêu
Trả lời 3 câu trước khi đầu tư train lại / verifier (CONS-054 §4):
1. **Box máy bị "xoá" là gì?** — rác thật (N01–N05), lỗi hình học (trùng · một box phủ nhiều vết · lệch), hay **vết thật thước chưa vẽ**?
2. **Nguyên nhân rác nào lớn nhất** (Pareto theo số box) → chọn loại âm khó cho F2.
3. **Vết máy bỏ sót (FN) là loại gì** — vết mảnh / nhỏ · mờ · bị gộp vào box khác · máy có box nhưng lệch · ngoài dải cáp?

Căn cứ phải làm: L01 người duyệt thật chỉ loại **10 / 69 box (14 %)**, trong khi thước Q4 tính **~72 %** box là "xoá" (EXP-044: xoá 3,84 / 5,33 box / ảnh). Nếu nhiều "xoá" là vết thật chưa vẽ → precision đang bị đo thấp giả, phải sửa thước (M1a) trước.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
### 2.1 Mẫu (đếm lại khi `gom`; số dưới là ước V3)
| Nhóm | Nguồn | Ước | Dùng |
|---|---|---|---|
| A — box máy không ghép nhãn pilot | EXP-032 `audit.json` (pilot U2 seed 0, 71 box "cần xem"; Claude đã gán mắt, Andy **chưa** kiểm cột nào) | 71 | chẩn đoán + ứng viên âm khó F2 |
| B — box Andy xoá ở L01 | `runs/STAGE1/lo_L01/mau_am.json` | 10 | chẩn đoán + ứng viên âm khó |
| C — box máy "xoá" trên Q4 | dự đoán đã lưu EXP-044 (gộp 0,5 sợi, seed 0) | ~115 | **chỉ phân tích** (thước — không train, không chọn ngưỡng) |
| D — box máy "xoá" trên E3 | EXP-033 (59 box cần xoá) | ~59 | **chỉ phân tích** |
| E — FN: box người không ghép @ 0,3 | Q4 + E3 (EXP-044 / EXP-033) + L01 `vet_sot.json` (3) | ~40–60 | FN audit |
| F — đối chứng trộn mù | box máy đã ghép TP (pilot + L01) ~30 + ô dải cáp sạch ~20 | ~50 | kiểm người gán không thiên "xoá" |
Tổng ~300–350 ô; nếu Andy chỉ đủ 60 phút → làm A + B + C + E trước (D để lượt 2).

### 2.2 Trang gán (2 tầng, mù nguồn, thứ tự xáo, seed 0)
Mỗi ô: crop quanh box (box đỏ, cạnh lề 1 sợi) + ảnh nhỏ cả dải cáp; không ghi nguồn (máy / người · GPT / RF · tập).
- **Tầng 1 — trạng thái:** `vet_dung` (vết thật, box ổn) · `vet_lech` (vết thật, box sai hình) · `vet_chua_ve` (vết thật, thước chưa có) · `trung` (trùng box khác) · `phu_nhieu` (1 box phủ nhiều vết) · `khong_vet` · `bat_dinh`.
- **Tầng 2 — chỉ khi `khong_vet`:** N01 bụi / bẩn · N02 bóng / phản sáng · N03 khe sợi · N04 kết cấu · N05 bu-lông / kẹp / phụ kiện · N09 ngoài dải cáp · N10 khác.
- **Ô FN (nhóm E):** hiện box người; Andy chọn: `vet_mo` · `vet_manh_nho` · `bi_gop` · `may_lech` (máy có box gần nhưng IoU < 0,3) · `khong_phai_vet` (thước sai) · `bat_dinh`. Claude điền sẵn gợi ý từ hình học (khoảng cách tới box máy gần nhất) — Andy sửa.
- Phím tắt + lưu CSV như `danh_dau.html` (RPT-030), nạp lại được.

### 2.3 Tiêu chí (ghi trước)
| Tiêu chí | Ngưỡng | Đơn vị đếm |
|---|---|---|
| T1 Đủ mẫu | Andy gán ≥ 80 ô thuộc A + B + C (ngưỡng Grok / GPT) | ô |
| T2 Người không thiên "xoá" | nhóm F TP: ≥ 80 % gán `vet_dung` / `vet_lech` | ô F |
| T3 **Cổng quyết (QĐ 165)** | tỉ lệ `vet_chua_ve` trong A + B + C ≥ **25 %** → mở **M1a** (ALN-197) trước F2 | ô |
| T4 Pareto | nguyên nhân lớn nhất chiếm ≥ 40 % `khong_vet` → F2 ưu tiên âm khó loại đó; không có → âm khó trộn đều | ô `khong_vet` |
Kết luận: **ĐẠT** = T1 + T2 đạt (số dùng được, kèm KTC 95 % bootstrap theo video); **INCONCLUSIVE** = T1 hoặc T2 không đạt. T3 / T4 là **hướng đi**, không phải đạt / không đạt.

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | 1 ô = 1 box (máy hoặc người); không bỏ box nhỏ |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | ghép 1–1 IoU 0,3 (QĐ 161) để xác định "xoá" / FN; ghép tâm chỉ ghi kèm |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | 0,3 — vết LineVue mảnh (TV rộng ~25 px) |
| Nguồn gốc thước (BH-M4) | thước = nhãn Andy (E3 · Q4 · pilot · L01); nhãn F1 cũng do Andy, mù nguồn |
| Luật kết luận 3 trạng thái + KTC (BH-M5) | §2.3; KTC 95 % bootstrap theo video |
| Chọn cấu hình trên tập nào; test đọc mấy lần (BH-M7 / M8) | không chọn cấu hình; E3 / Q4 dùng dự đoán đã lưu, đọc 1 lần cho chẩn đoán |
| Giao nhau train ↔ kiểm theo video + vết (BH-D3 / M9) | không train; crop C / D / E **không** đưa vào mẫu âm F2 (guard `leak_guard`) |
| GPU dài (BH-P3) | không GPU |
| Số trích từ EXP khác (BH-R8, E14) | EXP-044 `q4_ket_qua.json` (lượt chính, 0,5 sợi) · EXP-033 (E3 59 box) · EXP-032 `audit.json` |

## 3. Cách chạy
1. `--buoc gom`: gom 6 nhóm từ tệp đã lưu (không chạy model), ghi `runs/ALN-EXP-045/o.json` + sha; đếm thật thay ước §2.1.
2. `--buoc trang`: sinh `trang_f1.html` (crop JPEG, mù nguồn, xáo seed 0) → Andy gán → tải `f1_andy_v1_YYYYMMDD.csv`.
3. `--buoc tong_hop`: Pareto · tỉ lệ `vet_chua_ve` · loại FN · theo nhóm / cáp A B C · KTC → §4 + hình + sổ cái.
Test trước code: `tests/test_f1_audit.py` (mù nguồn: html không chứa tên tập / nguồn; nhóm C / D / E bị chặn khỏi danh sách âm khó).

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung (gom toàn kho, gap 30) — **không phải "độc lập theo video"**. Ảnh cùng cụm gold đã loại khỏi train (QĐ 114: P17 / P19 · CA-027); kiểm ở `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + guard `preflight('train', …)`. Ở đây E3 chỉ để chẩn đoán, không train.

## 4. Kết quả
(chưa chạy)
## 5. Kết luận: —
## 6. Đánh giá, bài học
(sau khi chạy)
## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-07 | Kế hoạch — QĐ 165 giai đoạn 1; gộp ý Copilot (nhãn trùng / quá to) · Grok (100–150 box) · GPT (2 tầng, FN audit, N06 tách khỏi FP) |
