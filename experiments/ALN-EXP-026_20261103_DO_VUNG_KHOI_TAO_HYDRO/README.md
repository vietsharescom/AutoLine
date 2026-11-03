# ALN-EXP-026 — Độ vững của khởi tạo Hydro: thêm fold 4–5 + 2 seed cho RF-DETR COCO / Hydro 7 lớp / Hydro 1 lớp (pilot LineVue, 25 ảnh)
ID: ALN-EXP-026 | Version: v1.0 | Status: APPROVED | Date: 2026-11-03
Truy vết: SRS-S1-004, SRS-S1-008 · [ALN-EXP-022](../ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md) (H-a / H-a1: GIÚP, 1 seed, fold 1–3) · [ALN-EXP-021](../ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) (công thức, phép chia 5 fold) · [ALN-RPT-017](../../docs/records/reports/ALN-RPT-017_20261103_KHOI_TAO_HYDRO_VAI_TRO_GPT/README.md) · QĐ 102 / 109 / 112 · [kế hoạch](../../docs/records/Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) v0.6 §00e (làn GPU, song song E3) | Bước pipeline: 10 (Stage 2 — chọn khởi tạo)
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-026 -- python experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/dv.py --buoc <train|cham>` | Phần nặng: `runs/ALN-EXP-026/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-162** | Train gộp nguồn? **KHÔNG** (chỉ nhãn LineVue pilot; Hydro chỉ qua trọng số khởi tạo) | Chỉ số chính: R @ IoU 0,3 trung bình ± dao động theo seed, trên đủ 25 ảnh / 82 vết

<!-- Andy #899–#904: Claude đề xuất kéo "độ vững H-a / H-a1" lên làn GPU song song E3 — QĐ 112 ghi: chưa có README → DRAFT này, chờ Andy duyệt -->

## 1. Mục tiêu
EXP-022: khởi tạo Hydro tăng R @ 0,3 từ 0,35 lên 0,54 (7 lớp) / 0,56 (1 lớp) — nhưng chỉ **1 seed** và **15 ảnh / 43 vết** (fold 1–3); 1 lớp vs 7 lớp chênh ≤ 2 vết.
**Q1:** mức tăng do khởi tạo Hydro có **giữ được** khi đổi seed và khi kiểm **đủ 25 ảnh / 82 vết** (thêm fold 4–5) không?
**Q2:** **Hydro 1 lớp hay 7 lớp** hơn thật (khi tính dao động seed)? → chọn khởi tạo cho P5 (chấm gold E3) và Stage 1.

## 2. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
**Đã thử trước đây?** CAL A2: RF-DETR Hydro 3 seed dao động ±0,4 (đủ nhãn) · CAL A3: 44 box / lớp dao động ±2,2 điểm · LVL-EXP-013: ít nhãn phân tán lớn theo seed → **ít nhãn = dao động seed lớn, cần ≥ 3 seed** · trên LineVue với khởi tạo Hydro: **chưa từng**.
**Thiết kế:** giữ nguyên công thức EXP-021 / 022 (ô 512 gốc, 15 epoch, batch 2 × 8, lr 1e-4, checkpoint cuối, lặp lớp hiếm, `num_classes` cho hydro1).
| Nhánh | Seed | Fold | Lượt train mới |
|---|---|---|---|
| COCO | 0 (có — EXP-021 fold 1–3) · **1 · 2** | **1–5** | f4–5 seed 0 + f1–5 seed 1, 2 = 12 |
| Hydro 7 lớp | 0 (có — EXP-022 fold 1–3) · **1 · 2** | **1–5** | 12 |
| Hydro 1 lớp | 0 (có — EXP-022 fold 1–3) · **1 · 2** | **1–5** | 12 |
36 lượt × ~6 phút ≈ **3,5–4 giờ GPU**, 0 USD. Chạy tuần tự theo thứ tự: f4–5 seed 0 (3 nhánh) → seed 1 → seed 2; dừng sớm được khi xu hướng đã rõ (QĐ 102).
**Đo:** mỗi (nhánh, seed): P · R @ 0,3 · R @ 0,5 · R ghép tâm · vết < 20 px · box ảnh sạch (5 ảnh sạch) trên **25 ảnh / 82 vết**; báo trung bình ± khoảng (min–max) theo seed; KTC bootstrap theo video (15 video).
**Mức ghi trước (mô tả, không cổng):**
- **Q1 VỮNG** nếu R @ 0,3 trung bình của **cả hai** nhánh Hydro ≥ COCO + 0,05 **và** ở mọi seed Hydro ≥ COCO cùng seed; **KHÔNG VỮNG** nếu có seed Hydro ≤ COCO.
- **Q2:** 1 lớp **HƠN** 7 lớp nếu chênh R @ 0,3 trung bình ≥ 0,05 và cùng chiều ở cả 3 seed (tương tự chiều ngược lại); còn lại **NGANG** → chọn theo P / box ảnh sạch.
**Kiểm (E11):** 82 vết b3 (8 bất định ignore) · 0 video chung train ↔ kiểm (phép chia EXP-021, seed 20261111) · checkpoint cuối · không chọn trên tập kiểm · 5 ảnh sạch → box ảnh sạch vẫn là xu hướng (ALN-161).

## 3. Cách chạy
`dv.py` (viết sau khi duyệt; dùng lại `a.py` EXP-021 để dựng dataset fold 4–5 nếu chưa có, `h.py` EXP-022 để train / dự đoán / lấy nháp) → `--buoc train` (36 lượt, chạy tiếp được) → `--buoc cham` → `ket_qua.json` + hình `figs/dv_seed.png` (R theo seed × nhánh). 0 USD · ~3,5–4 giờ GPU.

**Dừng ở 30 / 36 lượt — QĐ 116 (Andy #944 "a", 2026-11-03):** ổ D đầy (0 GB) → train dừng (`coco_s2_f4` dở); chạy tiếp bị guard R20 chặn (dataset EXP-021 có ô P17 / P19 — QĐ 114 / 115, [ALN-RPT-018](../../docs/records/reports/ALN-RPT-018_20261103_NGHIEM_THU_KHOA_GOLD_E3/README.md) §4). Có: 3 nhánh × seed 0 – 1 × fold 1–5 (25 ảnh / 82 vết) + seed 2 × fold 1–3 (15 ảnh / 43 vết). `dv.py --buoc cham` bỏ qua 6 lượt chưa train, ghi `thieu`; so giữa nhánh vẫn cùng ảnh / cùng seed. Kết luận sát ngưỡng 0,05 → **CHƯA RÕ**, không ép.
## 4. Kết quả
(điền sau khi chạy)

## 5. Kết luận
(điền sau khi chạy)

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
(điền sau khi chạy)

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-03 | **APPROVED — QĐ 113** (Andy #905 "…EXP-026…/README.md approve") · `dv.py` · train sau khi L-c xong |
| v0.1 | 2026-11-03 | DRAFT (QĐ 112 ghi độ vững H-a / H-a1 vào làn GPU nhưng chưa có README) — **chờ Andy duyệt** (QĐ 109); chưa viết code, chưa chạy |
