# ALN-EXP-143 — Kiểm chứng toàn chuỗi Stage 0 (lô Y143): tìm vết → pixel → Specification 3 vùng → lớp → người xác nhận → công
ID: ALN-EXP-143 | Version: v0.1 | Status: DRAFT — HOÃN — Andy Tin #2386 "tại sao cứ test hoài mà không đi tiếp" → lô Y143 dùng làm **Stage 1 lô 1** (vận hành, `scripts/stage1_trang.py`); 7 mắt xích đo kèm trong lúc vận hành | Date: 2026-11-18
Truy vết: SRS-NFR-008 · SRS-S1-001 · TASK v0.2 **§9** (Andy Tin #2381 / #2382 / #2384) · **T54** (QĐ 380 luật 3 vùng) · ALN-355 · ALN-RPT-054 (EXP-141 + cohort §10) · CA-055 (bài học chấm)
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (ALN-DS-003 qua manifest, kiểm sha · lô `Y143` từ cohort `CA-LV-c140f` · nhãn ra `CA-LV-y143`, CHẶN TRAIN) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 `buoc_2_ba_vung_tam` · Ngưỡng 1 / 2 · DT09 quyền)
Owner: Andy Phan | Author: Claude | Chi phí: **0 USD** · không GPU (dùng số đo cohort đã có) · không train
**Kết quả cũ đã tra:** ALN-RPT-054 §0b (X141: tìm vết 0,96 lạc quan · tên lớp 75 % có neo · cờ 1 ngưỡng không đạt · AUC độ sáng 0,74) · §10 (cohort: 3 vùng → 2,9 box / ảnh người xem; "chắc lỗi" cao ở ảnh good + cáp C) · EXP-119 (recall độc lập 0,52–0,53) · EXP-138 (chỉ tiêu Sổ 0,699 ↔ DINOv2 0,669) · ung_vien: kho chỉ còn **8 cụm anomaly** hợp lệ.

## 1. Câu hỏi — 7 mắt xích (TASK §9)
| # | Mắt xích | Đo trên lô Y143 | Mức đạt |
|---|---|---|---|
| 1 | Tìm được defect | **recall độc lập**: vết Andy vẽ ở 12 ảnh VẼ MÙ ↔ box máy (IoU 0,3; kèm 0,5) | ≥ 0,65 |
| 2 | Đo đúng pixel | trang [`cham_mask.html`](../../runs/ALN-EXP-143/mask/cham_mask.html): 40 mask X141 — ĐẠT / TO / NHỎ / LỆCH | ≥ 80 % ĐẠT |
| 3 | Áp Specification (3 vùng TẠM) | trên 12 ảnh XÁC NHẬN: phần máy tự quyết (chắc chấp nhận + chắc lỗi) đúng · box đưa người | đúng ≥ 90 % · cờ ≤ 50 % |
| 4 | Gọi đúng lớp | lớp Andy chọn **không thấy lớp máy** ↔ lớp máy (+ so DINOv2 ↔ chỉ tiêu Sổ) | ≥ 70 % |
| 5 | Người xác nhận | trang khoá + câu hỏi in sẵn; log mọi thao tác | đủ log, 0 đổi nghĩa nút |
| 6 | Giảm công | giây / ảnh: XÁC NHẬN ↔ VẼ MÙ (cùng người, cùng lô, cùng thư mục) | xác nhận nhanh hơn ≥ 30 % |
| 7 | Dữ liệu train RF-DETR | đếm nhãn đạt chuẩn tích luỹ (lô 2 + X141 + Y143) | báo số; train khi ≥ ~200 ảnh (T53) |

## 2. Dữ liệu — lô `Y143` (đã chọn trước khi ai xem, khoá sha `f929f23391c9`)
[`chon_lo_y.py`](chon_lo_y.py) từ cohort X140F, cùng luật loại như X141 (ảnh đã dùng · cùng cụm khung · Gold / cách ly · EXP-118) + loại X141:
| | VẼ MÙ | XÁC NHẬN | Tổng |
|---|---|---|---|
| anomaly (hết 8 cụm còn lại: `_04` · `_19` · `_20`) | 4 | 4 | 8 |
| good (ưu tiên ảnh máy nhiều "chắc lỗi" / cờ; cáp B / C ≥ 6) | 8 | 8 | 16 |
Cáp A 17 · B 5 · C 2. Giới hạn ghi trước: **model_video_exposed** (RF đã thấy các video) · chỉ 8 anomaly (kho cạn — nghiệm thu thật cần video mới **T45**) · good chọn có chủ đích (nơi máy dễ sai) → số cờ nhầm sẽ **cao hơn** trung bình kho.

## 3. Chuỗi (không chạy lại GPU — QĐ 227 / 339)
Nháp B X140F (top 7) + mask SAM 3 + đặc tính (`vet_full.json`, cùng code `do_full_v5`, chạy 17/11; X141 chạy lại ra y hệt) → lớp v0.5 + chặn ABRASION → **3 vùng** (`ap_chuan.vung_ba`, YAML) + Ngưỡng 1 / 2 lưu `may_Y143.json` (**không** đưa lên trang) → trang [`duyet.html`](../../runs/ALN-EXP-143/review/duyet.html) ([`dung_trang_y.py`](dung_trang_y.py)): ảnh VẼ MÙ không box · ảnh XÁC NHẬN box máy, **ẩn cờ + lớp máy** · câu hỏi chấm in đầu trang.

## 4. Andy làm (~1 giờ 10 phút)
1. Mở [`duyet.html`](../../runs/ALN-EXP-143/review/duyet.html): ảnh VẼ MÙ → 🔍 kéo quanh mọi vết LỖI + chọn lớp; ảnh XÁC NHẬN → mỗi box ✓ / ◐ / ✗ / ⧉, chọn lớp cho ✓, vẽ thêm vết sót. **Không** dùng nút "Máy đúng cả ảnh" (cờ ẩn). → ⬇ Tải kết quả → `runs/ALN-EXP-143/review/verify_ket_qua.json`.
2. Mở [`cham_mask.html`](../../runs/ALN-EXP-143/mask/cham_mask.html): 40 mask → ⬇ → `runs/ALN-EXP-143/mask/cham_mask_ket_qua.json`.

## 5. Kết quả báo + quyết sau
Bảng 7 mắt xích (ĐẠT / KHÔNG ĐẠT / CHƯA RÕ, KTC bootstrap theo video) + hình. Từ nhãn → **chỉnh dần**: ngưỡng 3 vùng theo cáp (cohort §10: cáp C) · luật lọc bụi / mốc (D5) · bỏ trùng IoMin (D2) → QĐ Andy → lượt kế.

## Lịch sử
| Version | Ngày | Nội dung |
|---|---|---|
| v0.1 DRAFT | 2026-11-18 | Andy Tin #2384 "làm song song": lô Y143 chọn + trang chấm + trang mask dựng sẵn · chờ Andy duyệt README |
