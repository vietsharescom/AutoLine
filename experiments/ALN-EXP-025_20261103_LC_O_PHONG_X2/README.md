# ALN-EXP-025 — L-c: RF-DETR ô dải **phóng ×2** (ô 256 gốc → 512) cho vết nhỏ — khởi tạo Hydro 1 lớp, pilot LineVue chuẩn Hydro, fold 1–3
ID: ALN-EXP-025 | Version: v1.1 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-S1-004, SRS-S1-008 · [ALN-EXP-022](../ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md) (mốc ×1, khởi tạo Hydro) · [ALN-EXP-021](../ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) (dữ liệu, phép chia, thước) · [ALN-RPT-017](../../docs/records/reports/ALN-RPT-017_20261103_KHOI_TAO_HYDRO_VAI_TRO_GPT/README.md) · QĐ 102 / 107 / 109 · [kế hoạch](../../docs/records/Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) v0.5 §00 P4 | Bước pipeline: 10 (Stage 2 — cấu hình)
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-025 -- python experiments/ALN-EXP-025_20261103_LC_O_PHONG_X2/lc.py --buoc <du_lieu|train|cham>` | Phần nặng: `runs/ALN-EXP-025/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-155** | Train gộp nguồn? **KHÔNG** (chỉ nhãn LineVue pilot; Hydro chỉ qua trọng số khởi tạo) | Chỉ số chính: vết < 20 px + R @ IoU 0,3 / 0,5 so ×1 (EXP-022 `hydro1`)

<!-- Andy #847 đề xuất L-c (phiên 17) · #900 "L-c phóng ô ×2" (chọn trong danh sách ưu tiên #899) -->

## 1. Mục tiêu
Vết LineVue nhỏ (cạnh ngắn trung vị ~28 px; 9 / 43 vết kiểm < 20 px). Ô 512 độ phân giải gốc (×1) đã giữ được chi tiết (EXP-021 / 022), nhưng RF-DETR Small vẫn có thể bỏ sót vết rất mảnh.
**Q:** cắt ô **256 × 256 ở độ phân giải gốc rồi phóng ×2 lên 512** (model thấy vết to gấp đôi) có bắt thêm **vết < 20 px** và vẽ box **khít hơn** (R @ 0,5) không — và phải trả giá bao nhiêu (box thừa, vết dài bị cắt qua nhiều ô)?

## 2. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
**Đã thử trước đây?**
| Nơi | Thử gì | Kết quả | Áp dụng |
|---|---|---|---|
| AutoLine E1 (EXP-019) | **GPT** dải cáp ×2 | **kém hơn ×1** (R @ 0,5 0,07 vs 0,10) | GPT ≠ detector học có giám sát; không suy cho RF-DETR |
| LVL-EXP-038 🔒 | GPT cắt cáp ×2 | tốt hơn ×1 (số v1.5 khoá QĐ 92) | chỉ hướng |
| Auto_Label (CAL) | RF-DETR **768 px** cả khung Hydro, ít nhãn | +2,0 / +2,41 F1 (đạt) | tăng phân giải giúp vết nhỏ khi ít nhãn |
| Auto_Label (CAL) | RF-DETR ô 960 × 540 train tiếp | 77,7 vs 80,6 (âm) | ô to, train tiếp — khác cách ở đây |
| — | **RF-DETR ô phóng ×2 trên LineVue** | **chưa từng** | → thử nghiệm này |

**Giữ nguyên EXP-022 `hydro1`:** khởi tạo RF-DETR Small **Hydro 1 lớp** (CAL production, sha `df4ef674…`; nhánh P cao nhất, 0 box ảnh sạch, vết < 20 px 7 / 9 → còn chỗ tăng) · phép chia + 15 ảnh kiểm / 43 vết của EXP-021 · 15 epoch · batch 2 × 8 · lr 1e-4 · seed 0 · checkpoint cuối · lặp lớp hiếm như EXP-021 · `num_classes` = số lớp dữ liệu.
**Chỉ đổi:** cách cắt ô — dải cáp E1 (lề 16) → **lưới** ô **256 × 256 gốc** phủ cả bề ngang lẫn chiều dài dải (dải rộng > 256 px nên 1 cột không đủ), chồng 10 % mỗi chiều, giữ box ≥ 50 % trong ô → **phóng ×2 (bicubic) lên 512**, box ×2. Suy luận: ô 256 → phóng ×2 → dò → box ÷ 2 → quy về ảnh gốc → NMS 0,5 → cách lấy nháp mặc định (cổng 0,3 + IoMin + top 10). Số ô ~×4 so ×1 → thời gian ~×3–4.
**Đo (đặt cạnh `hydro1` ×1 của EXP-022, cùng 15 ảnh):** P · R @ 0,3 · R @ 0,5 · R ghép tâm · **vết < 20 px / 20–40 / > 40** · box / ảnh · box ảnh sạch · **long scratch riêng** (vết dài dễ bị cắt) · thời gian train / suy luận.
**Mức ghi trước (mô tả, không cổng):**
- **GIÚP VẾT NHỎ:** vết < 20 px tăng ≥ 2 / 9 (7 → 9) **và** R @ 0,3 không giảm quá 0,05.
- **ĐÁNH ĐỔI:** vết nhỏ tăng nhưng R @ 0,3 hoặc long scratch giảm > 0,05, hoặc box / ảnh tăng > 50 %.
- **KHÔNG GIÚP:** vết < 20 px không tăng.
(1 seed, 9 vết nhỏ → ±1 vết là nhiễu; kết quả là xu hướng — QĐ 102.)
**Kiểm theo bài học LVL (E11):** 43 vết b3 (8 bất định ignore) · 0 video chung train ↔ kiểm · checkpoint cuối · không chọn trên tập kiểm · chỉ 4 ảnh sạch → box ảnh sạch là xu hướng.

## 3. Cách chạy
`lc.py` (viết sau khi duyệt, dùng lại hàm của EXP-021 `a.py` + EXP-022 `h.py`): `--buoc du_lieu` (ô 256 → 512, COCO, fold 1–3; thử khô: kiểm box ô → ảnh gốc lệch ≤ 1 px) → `--buoc train` (3 fold) → `--buoc cham` (dự đoán, lấy nháp, chấm, hình `figs/lc_so_sanh.png`). 0 USD · ước ~1 giờ GPU (V3).

## 4. Kết quả (V0 — [ket_qua.json](ket_qua.json); dữ liệu `…170308z-90df95` · thử khô `…170310z-883e6e` (151 box, lệch 0,000 px) · train 3 fold · chấm `…175736z-9d844e`)
![L-c — tỉ lệ vết chạm tâm theo cỡ (trái) · R / P chung (phải): ×1 vs ×2](figs/lc_so_sanh.png)

15 ảnh kiểm / 43 vết / 4 ảnh sạch · RF-DETR khởi tạo Hydro 1 lớp · cách lấy nháp mặc định:
| | P | R @ 0,3 | R @ 0,5 | R ghép tâm | box / ảnh | box ảnh sạch | vết < 20 px (IoU 0,3 · tâm) | crushed @ 0,3 | long scratch @ 0,3 |
|---|---|---|---|---|---|---|---|---|---|
| ×1 — ô 512 gốc (EXP-022) | **0,28** | **0,56** | 0,35 | 0,72 | **6,0** | **0** | 7 · 7 / 9 | **10 / 16** | 11 / 20 |
| ×2 — ô 256 phóng 512 (L-c) | 0,20 | 0,51 | 0,33 | **0,84** | 7,9 | 10 | 6 · 8 / 9 | 7 / 16 | 11 / 20 |

Chi phí ×2: 260 ô (×1: 75) · train 860–1.209 s / fold (×1: 324–438 s, **~×3**) · VRAM ≤ 4,7 GB · suy luận 3–5 s / 4–6 ảnh.

**Mức ghi trước:** vết < 20 px +1 (7 → 8, theo ghép tâm) · R @ 0,3 −0,047 · box / ảnh +32 % → **KHÔNG RÕ (+1 vết nhỏ = nhiễu)** — không đạt GIÚP VẾT NHỎ (cần +2), cũng chưa chạm ngưỡng ĐÁNH ĐỔI (R −0,05 / box +50 %) dù sát.

**Đọc (Claude, V1):**
1. **Phóng ×2 làm model "thấy" nhiều chỗ hơn** — R ghép tâm 0,72 → 0,84, vết > 40 px chạm tâm 13 / 13 — **nhưng box kém khít**: R @ 0,3 / 0,5 giảm, tức box đặt đúng chỗ nhưng sai hình (vết dài bị cắt qua nhiều ô nhỏ).
2. **Báo nhầm tăng:** P 0,28 → 0,20, ảnh sạch 0 → 10 box — ô nhỏ phóng to làm vân sợi / phản quang giống vết hơn.
3. **Vết nhỏ không lên rõ** (+1 / 9) — với khởi tạo Hydro, ô 512 gốc đã đủ chi tiết; nút thắt vết nhỏ không phải độ phân giải.
4. **Crushed giảm** (10 → 7 / 16): crushed cần ngữ cảnh rộng hơn (vết lõm trên nhiều sợi), ô 256 cắt mất ngữ cảnh.
5. Train ~×3 thời gian.

## 5. Kết luận — **ĐẠT** mục đích (trả lời được Q): phóng ô ×2 **không giúp** rõ vết nhỏ (KHÔNG RÕ, +1 / 9) mà **đổi lấy** P thấp hơn, box thừa trên ảnh sạch và ×3 thời gian
**ĐẠT** mục đích. Xu hướng (QĐ 102): với RF-DETR khởi tạo Hydro, **giữ ô 512 độ phân giải gốc (×1)** — ×2 chỉ tăng "chạm tâm" nhưng làm box kém khít và báo nhầm nhiều hơn. Không đề xuất dùng ×2 cho nháp.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Bài học:** với detector học có giám sát và khởi tạo tốt, độ phân giải gốc (ô 512) đã đủ cho vết LineVue ~13–20 px; phóng to làm mất ngữ cảnh (crushed, vết dài) và khuếch đại vân sợi → báo nhầm. Khác GPT (E1: ×2 cũng kém hơn ×1) và khác CAL 768 px (tăng phân giải **cả khung** giữ ngữ cảnh).
- **Phát hiện khi viết code:** hàm cắt 1 cột ô của EXP-021 chỉ đúng khi ô ≥ bề ngang dải; ô 256 phải cắt lưới 2 chiều (đã ghi README v1.0).
- **Vì sao không chọn biến thể khác:** không thử ×1,5 / ô 384 hay chồng ô lớn hơn (ngoài kế hoạch; xu hướng ×2 đã đủ để không ưu tiên hướng này) · không đổi cách lấy nháp (để so sạch).
- **Giới hạn:** 1 seed · 15 ảnh / 43 vết · 9 vết < 20 px · 4 ảnh sạch.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-03 | **DONE — KHÔNG RÕ** (vết nhỏ +1 / 9; P 0,28 → 0,20 · R @ 0,3 0,56 → 0,51 · ảnh sạch 0 → 10 box · train ×3) → giữ ô ×1 · hình `figs/lc_so_sanh.png` |
| v1.0 | 2026-11-03 | **APPROVED — QĐ 112** (Andy #904 "sửa lại và approve") · làm rõ khi viết code: ô 256 cắt **lưới 2 chiều** (hàm 1 cột của EXP-021 sẽ hụt mép dải) — không đổi mục đích / thước / mức ghi trước |
| v0.1 | 2026-11-03 | DRAFT (Andy #900 "L-c phóng ô ×2") — **chờ Andy duyệt** (QĐ 109); chưa viết code, chưa chạy |
