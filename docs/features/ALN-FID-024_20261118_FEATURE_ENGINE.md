# ALN-FID-024 — Feature Engine: đo đặc tính từng candidate (bản AS-BUILT — mô tả code đang chạy)
ID: ALN-FID-024 | Version: v0.1 | Status: DRAFT (as-built) | Date: 2026-11-18
Truy vết: SRS-KT-004 · SRS-KT-006 | Bước pipeline: lưu đồ kiến trúc ô 14 (Stage 0) · ô 41 (Stage 1) · TASK v0.2 **T04** (+ T30 góc lệch sợi)
Owner: Andy Phan | Author: Claude | Làm ở (đang chạy): `experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet_v4.py` (`do_full_v5`) · `experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/goi_lop_khoi.py` (`soi_px`) · `src/autoline/bam_pixel.py` · `src/autoline/mask_obb.py` (SAM 3) · `src/autoline/ap_chuan.py` (`soi_px` theo cáp, `vung_ba`, `vung_abrasion`) · tham số `configs/chuan_v02_khoa.yaml`
Hai bảng (QĐ 336 / 337): dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` · đặc tả = [Sổ đặc tính REF-018 V3](../records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT05 · DT06 · DT09 · DT20)
Dự án: AutoLine · Căn cứ: QĐ 334 (kiến trúc PILOT: RF → Feature Engine → Technical Spec) · QĐ 340 (Sổ V3) · QĐ 378 (EXP-141) · QĐ 380 (3 vùng) · QĐ 382 (Claude ghi hồ sơ, không mở EXP mới) · Andy Tin #2435 / #2436

> **Vì sao viết bây giờ (Tin #2435):** TASK v0.2 ghi FID-024 "chưa viết" vì chờ FID-023 (HOÃN, QĐ 333). Thực tế Feature Engine **đã chạy thật** trong EXP-140 / EXP-141 / Stage 1 mà không có hồ sơ → FID này ghi đúng cái đang chạy + phần còn thiếu. Không đổi thuật toán.

## 1. Mục tiêu
Mỗi box ứng viên → mask vết (SAM 3) → **17 chỉ tiêu đo theo sợi** (chuẩn hoá theo px / sợi của từng cáp) → dùng cho gọi lớp (ô 16 / 41), cờ "là lỗi" 3 vùng (ô 17), vùng ABRASION, màn hình người xác nhận.

## 2. Phạm vi
| Làm (đang chạy) | Chưa làm / không làm |
|---|---|
| Đo mọi box nháp B trong dải cáp (không cổng, QĐ 311) | Đọc từ Candidate Store chung (FID-023 HOÃN) — hiện đọc thẳng `runs/STAGE1/lo_*/nhap.json` |
| px / sợi theo cáp A 69,3 · B 56,0 · C 43,6 (`soi_px_theo_cap`) | `validity_status` từng chỉ tiêu (cần EXP-110 độ ổn định — chưa chạy) |
| SAM 3 crop_zoom P1, mask ∩ dải cáp; box không có mask → `NO_VALID_MASK`, vẫn giữ | Góc lệch sợi (T30) — chưa tin cậy, **không** đưa vào cổng / luật |
| Ghi số đo thô theo vết, lớn nhất theo box cho luật | Hydro / khách khác (giai đoạn 2, QĐ 374) |

## 3. Cách làm (as-built)
`ảnh (sha khớp registry) → dải cáp (Qwen + SAM 3, lo_*/dai_cap/mask) → box nháp B → SAM 3 trong box → mask vết → do_full_v5: bề rộng · diện tích · dài (sợi) · cạnh d_canh · độ sáng sang · d_L_p90 · d_ti_sang · d_L_tb … (17 chỉ tiêu Sổ V3, DT05 / DT06 / DT20) → ap_chuan: lớp sau chặn ABRASION · vung_ba (sang < 0,229 / > 16,2, TẠM) · vung_abrasion (pixel sáng, theo cáp)`.
Đã chạy thật: EXP-140 (917 ảnh, 6.852 vết) · EXP-141 (X141 136 / 136 box có mask; tái lập 20 / 20 ảnh y hệt) · Stage 1 lô Y143 / OP02 / OP03 / OP04 / OP04M.

## 4. Tiêu chí đạt
| Tiêu chí | Hiện trạng |
|---|---|
| Mọi box có số đo hoặc `NO_VALID_MASK` (không mất box) | ✅ X141 136 / 136 |
| Tái lập: chạy lại cùng ảnh → cùng số | ✅ 20 / 20 ảnh (EXP-141) |
| Ngưỡng / px-sợi đọc từ YAML, không viết cứng trong chuỗi đang chạy | ✅ chuỗi Stage 1 · ⚠️ 4 chỗ CŨ trong code EXP-113 (ngoài chuỗi, `ban_do_dac_ta.py`) |
| Độ ổn định từng chỉ tiêu → `validity_status` | ❌ chưa đo (EXP-110 / T05) |

## 5. Test
`tests/test_ap_chuan.py` (3 vùng theo cáp · soi_px · chặn ABRASION) · `tests/test_stage1_xu_ly_lo.py`. **Thiếu:** test riêng cho `do_full_v5` (module còn nằm trong `experiments/`).

## 6. Rủi ro + việc tiếp
- Code đo nằm trong `experiments/` → **khuyến nghị: chuyển `do_full_v5` + `soi_px` vào `src/autoline/feature_engine.py` kèm test** (refactor, không đổi số; kiểm tương đương bằng X141).
- Chỉ tiêu cạnh `d_canh` tách lỗi yếu (AUC 0,61); độ sáng `sang` tốt nhất (0,74) nhưng số chọn + chấm cùng lô → đo lại theo lô Stage 1.
- `validity_status` chưa có → mọi chỉ tiêu ở mức MEASURED (chỉ hiện cho người), chưa THRESHOLD_VALIDATED, trừ ngưỡng đã có QĐ (DT09).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-18 | Bản as-built đầu (Andy Tin #2435 / #2436): ghi lại Feature Engine đang chạy ở EXP-140 / 141 / Stage 1 + phần thiếu |
