# ALN-EXP-NNN — <Tên thí nghiệm ngắn>
ID: ALN-EXP-NNN | Version: v0.1 | Status: DRAFT | Date: YYYY-MM-DD
Truy vết: SRS-…, SRS-… | Bước pipeline: N (kiểm bước nào — AIMS §14.0)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-NNN -- <lệnh>` | Phần nặng: `runs/ALN-EXP-NNN/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG / CÓ — đủ điều kiện (a)–(f) SRS-DATA-013 (AIMS §13.2 D3) | Chỉ số chính theo E10 (§13.1)
Stage: 0 / 1 / 2 (giữ đúng một số) <!-- Stage: 0 hoặc config.yaml `cham_tren: gold_e3` → bắt buộc mục "Giới hạn gold E3" dưới (FID-013 v1.2 §3.3b-5, QĐ 115; check_docs đỏ nếu thiếu) -->

<!-- Mẫu thí nghiệm (docs/iso/AIMS_MANUAL.md §13.1). Tạo thư mục experiments/ALN-EXP-NNN_YYYYMMDD_TEN/, chép file này thành README.md,
     điền mục 1–3 + config.yaml → Andy duyệt (Status APPROVED) → chạy bằng run_exp.py → điền 4–6 → Status DONE. -->

## 1. Mục tiêu
## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
| Tiêu chí | Ngưỡng | Đơn vị đếm |
|---|---|---|

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11 — bắt buộc điền trước khi duyệt):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | |
| Nguồn gốc thước (người / model nào vẽ; không do ứng viên sinh) (BH-M4) | |
| Luật kết luận 3 trạng thái ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE + KTC (BH-M5) | |
| Chọn cấu hình / checkpoint trên tập nào; test / holdout đọc mấy lần (BH-M7 / M8) | |
| Giao nhau train ↔ tập kiểm theo video + vết = 0 (lệnh kiểm) (BH-D3 / M9) | |
| GPU dài: đã thử khô trên vài ảnh đúng bản code? ghi kết quả dần? (BH-P3) | |
| Số trích từ EXP khác ghi mã + lượt (thử / chính thức) + dòng (BH-R8, AIMS E14) | |
## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ: `![mô tả](figs/ten.png)`)
### Giới hạn gold E3 (chỉ khi `Stage: 0` hoặc chấm gold E3 — xoá mục này nếu không)
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung (gom toàn kho, gap 30) — **không phải "độc lập theo video"**. Ảnh cùng cụm gold đã loại khỏi train (QĐ 114: P17 / P19 · CA-027); kiểm ở `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + guard `preflight('train', …)`.
## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
## 6. Đánh giá, bài học, vì sao không chọn phương án khác
## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | YYYY-MM-DD | Kế hoạch |
