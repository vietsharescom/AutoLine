# ALN-EXP-028 — Tô nền dải cáp LineVue màu tương phản cao (RF-DETR Hydro 1 lớp + GPT v2.3) — so với EXP-027 không tô nền, chấm gold E3
ID: ALN-EXP-028 | Version: v0.1 | Status: DRAFT | Date: 2026-11-03
Truy vết: SRS-S1-004, SRS-CS-011 · [FID-003](../../docs/features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) §3.1–§3.3 (vùng `M` / `U` / `BG`, chỉ tô `BG`) · ALN-036 (Andy #373 "chọn màu nền cố định theo tương phản") · kế hoạch [§00e dòng 2a′](../../docs/records/Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) · [ALN-EXP-027](../ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) (mốc không tô nền) | Bước pipeline: 3 (chuẩn hoá ảnh) → 8 (Gate 2)
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-028 -- python experiments/ALN-EXP-028_20261103_TO_NEN_DAI_CAP_LV/tn.py --buoc <mau|to|train|gpt|cham>` | Phần nặng: `runs/ALN-EXP-028/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-166** | Train gộp nguồn? **KHÔNG** (chỉ nhãn LineVue pilot; Hydro chỉ qua trọng số khởi tạo) | Chỉ số chính: **R ghép tâm + R @ IoU 0,3** trên gold E3 (60 vết) + **box báo nhầm có tâm ngoài thân cáp**
Stage: 0

<!-- Andy phiên 19 (sau compact): "biên còn rộng thấy dưới đất" · "trước đây linevue đã có tô màu xung quanh. và nên chọn nền có độ tương phản tốt" · chọn (b): chạy xong EXP-027 không tô làm mốc rồi mới EXP-028. CHƯA viết code, CHƯA chạy. -->

> **HOÃN (2026-11-03):** Andy phiên 19: "gold E3 lần thứ 2 tô nền màu phải không? chưa cần cho lần này. lưu note và kế hoạch lại" → **HOÃN** (README v0.1 giữ làm kế hoạch, không chạy lúc này; ưu tiên rà Stage 0). Ghi chú: "gold E3 lần 2" = chấm lại trên **cùng 20 ảnh gold E3 (nhãn không đổi), ảnh dải đã tô nền**.

## 1. Mục tiêu
Dải cáp LineVue hiện cắt bằng **hình chữ nhật bao mask SAM 3 + lề 16 px** trên ảnh gốc → phần cáp chỉ chiếm **73–92 %** khung cắt (cáp nhỏ 165–171 px: 73–75 %; đo trên 30 dải E3 / E2, `runs/ALN-EXP-027/dai_cap/dai_cap.json`, V0) — còn lại là đất / cỏ / khung đỡ.
- **Q1:** tô phần **chắc chắn là nền** bằng **một màu cố định có tương phản cao với cáp** có làm nháp tốt hơn không — R ghép tâm / R @ 0,3 / P trên gold E3, và **box báo nhầm nằm ngoài thân cáp** có giảm không.
- **Q2:** tác dụng khác nhau giữa RF-DETR (học từ dải tô nền) và GPT zero-shot (chỉ xem dải tô nền)?

**Đã thử trước đây?** LVL QĐ 110 / LVL-EXP-046 §4g: tô nền LineVue kiểu xanh Hydro → **KHÔNG ĐẠT** (Andy #359; chỉ dùng hướng, không trích số — QĐ 92). LVL-EXP-022 / 023 thay nền (cấp ảnh). AutoLine: Hydro đã tô xám 128 (`normalize.py`, RPT-011, 4.798 / 4.798 PASS) nhưng **LineVue chưa từng tô nền** (E1, EXP-021…027 đều ảnh gốc). Khác LVL: lần này màu chọn **bằng số đo tương phản**, giữ dải sát mép (vùng `U`), chấm trên gold E3 vẽ mù.

## 2. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy — không sửa sau)
**Vùng (theo FID-003 §3.1, áp cho LineVue):** `M` = mask SAM 3 thân cáp (đã có: pilot 25 `runs/ALN-EXP-019/dai_cap/mask/`, E3 20 + E2 10 `runs/ALN-EXP-027/dai_cap/mask/`) · `U` = dải **k px** quanh `M` (giữ — sợi lòi, sợi đứt, broken strand) · `BG` = phần còn lại trong khung cắt → **tô**. Không đổi pixel trong `M` / `U`; giữ khung cắt + toạ độ box (lề 16 như EXP-027).

**Chọn tham số — CHỈ trên 25 ảnh pilot, không đọc gold E3 (R26):**
| Tham số | Ứng viên | Luật chọn (ghi trước) |
|---|---|---|
| bề rộng `U` (k) | 0 · 4 · 8 · 16 px | k **nhỏ nhất** sao cho **0 / 82 box pilot có phần nhìn thấy nằm trong `BG`** (đo: diện tích box ∩ `BG` = 0; ca giao → Andy xem tận mắt như T2d FID-003) |
| màu nền | xám 128 (như Hydro) · đen (0, 0, 0) · xanh lá (0, 160, 0) · tím (200, 0, 200) · xanh dương (0, 0, 200) | đo màu điểm ảnh trong `M` (cả vùng sáng và bóng đổ) trên 25 pilot, không gian Lab → chọn màu có **ΔE2000 phân vị 5 % lớn nhất** tới điểm ảnh cáp (tương phản với cả phần cáp tối nhất); hoà → chọn màu đứng trước trong danh sách |

**Nhánh (cùng thước EXP-027):**
| Nhánh | Model / cách | Train trên | Chấm |
|---|---|---|---|
| **T1 (chính)** | RF-DETR Small ô dải 512, khởi tạo **Hydro 1 lớp** (sha `df4ef674…`) — nhánh chính EXP-026 / 027 | 23 ảnh pilot **tô nền** (trừ P17 / P19, QĐ 114) · 3 seed | dải E3 **tô nền** |
| TG | GPT-6.1 Sol **v2.3** (prompt khoá, sha `cd98bbdb…`, không sửa) | — | dải E3 **tô nền** · ~0,16 USD |
| mốc | EXP-027 R1 (Hydro 1 lớp, 3 seed) + G (GPT v2.3) **không tô nền** — dùng lại dự đoán đã có, không chạy lại | — | — |
Công thức RF-DETR, điểm làm việc (cổng 0,3 · top 10 · IoMin 0,5 — EXP-027 `diem_lam_viec.json`), thước, bootstrap theo lượt quay **giữ nguyên EXP-027**.

**Đo:** như EXP-027 (R ghép tâm · R @ 0,3 / 0,5 · P · box / ảnh · theo cỡ < 20 px · theo lớp) **+ box báo nhầm có tâm ngoài `M ∪ U`** (box trên nền) — so cặp cùng ảnh, cùng seed.

**Mức ghi trước:**
| Kết luận | Luật (đề xuất Claude, V3 — Andy sửa / chốt) |
|---|---|
| **GIÚP** | R ghép tâm **hoặc** R @ 0,3 tăng ≥ 0,05 (TB 3 seed, cùng chiều cả 3 seed với RF-DETR) **và** P không giảm quá 0,05 |
| **HẠI** | R ghép tâm hoặc R @ 0,3 giảm ≥ 0,05 cùng chiều |
| **NGANG** | còn lại → ghi thêm số box trên nền (nếu giảm rõ: tô nền vẫn có ích cho người duyệt) |
Báo riêng RF-DETR (T1 vs R1) và GPT (TG vs G). Không chốt kiến trúc dài hạn (QĐ 117 — 20 ảnh gold).

**Kiểm (E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | vết gold E3 (60); vết < 20 px theo cạnh ngắn `obb`; 20 `bat_dinh` ignore |
| Cách ghép (BH-M2) | ghép tâm 1–1 (chính) + IoU 0,3 / 0,5 (phụ) — như EXP-027 |
| IoU + lý do (BH-M3) | 0,3 cho vết mảnh dài; 0,5 để so EXP cũ |
| Nguồn gốc thước (BH-M4) | Andy vẽ mù CVAT task 50, khoá sha `86e6344f…` — không do model sinh |
| Luật 3 trạng thái + KTC (BH-M5) | GIÚP / HẠI / NGANG ở bảng trên; KTC bootstrap theo lượt quay (14), 2.000 lần, so cặp |
| Chọn cấu hình trên tập nào; gold đọc mấy lần (BH-M7 / M8) | k + màu chọn trên **25 ảnh pilot**; điểm làm việc lấy nguyên EXP-027 · gold E3 **lần đọc thứ 2** (sau EXP-027) — ghi sổ đọc; cấu hình chốt + sha vào `config.yaml` **trước** `cham` |
| Giao nhau train ↔ kiểm (BH-D3 / M9) | guard `preflight('train', images=…)` trước dựng tập (FID-013 v1.2) — 0 ảnh gold / cùng cụm khung gold; ảnh tô nền là **dẫn xuất** → khai dòng dõi parent + mask + màu + k (FID-003 §3.5b) |
| GPU dài: thử khô (BH-P3) | thử khô 1 epoch 1 seed trước; ghi `train_info.json` dần |
| Số trích EXP khác (BH-R8) | EXP-027 (lượt chính thức khi DONE) · EXP-026 `run-20261103t220250z-ce0a63` · E1 EXP-019 v1.1 |

**Chi phí:** GPT ~0,16 USD (20 ảnh × 1, trần 0,5 USD) · GPU 3 lượt × ~6 phút ≈ 20 phút · ổ D ~3 GB (ổ D trống 54,5 GB lúc viết).

## 3. Cách chạy
1. `--buoc mau`: đo màu cáp trong `M` (25 pilot) → bảng ΔE2000 các màu ứng viên + chọn k theo box pilot → `runs/ALN-EXP-028/chon_mau_k.json` + hình mẫu → **Andy xem hình dải tô nền trước khi train**.
2. `--buoc to`: tạo dải tô nền cho 25 pilot + 20 E3 (dẫn xuất, khai dòng dõi) → ảnh ghép kiểm.
3. `--buoc train`: RF-DETR Hydro 1 lớp × 3 seed trên 23 pilot tô nền (guard trước).
4. `--buoc gpt`: GPT v2.3 trên 20 dải E3 tô nền.
5. `--buoc cham`: so cặp với EXP-027 → `ket_qua.json` (`limitations: [CUNG_VIDEO_KHAC_KHUNG]`) + hình (cột theo nhánh · box trên dải tô nền / không tô).
Dữ liệu: ALN-DS-003 · nhãn train `runs/ALN-044/cvat/vong1_khoa_20261103_b3.json` (sha `91c6fae6…`) · gold `runs/ALN-135/cvat/e3_khoa_20261103.json` (sha `86e6344f…`).

## 4. Kết quả
(điền sau khi chạy)

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung (gom toàn kho, gap 30) — **không phải "độc lập theo video"**. Ảnh cùng cụm gold đã loại khỏi train (QĐ 114: P17 / P19 · CA-027); kiểm ở `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + guard `preflight('train', …)`. Trí nhớ người: Andy vẽ cả pilot lẫn E3 (bộ chặn không phủ). Gold E3 đọc lần 2 (sau EXP-027).

## 5. Kết luận
(điền sau khi chạy)

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
(điền sau khi chạy)

## 7. Câu hỏi cho Andy (trả lời trước khi duyệt)
1. **Màu nền:** để máy chọn theo ΔE2000 trong 5 màu ứng viên (§2), hay Andy chỉ định một màu?
2. **Luật GIÚP / HẠI / NGANG** (§2, ngưỡng 0,05) — giữ hay sửa?
3. **Chỉ nhánh Hydro 1 lớp + GPT** (đề xuất, rẻ) hay chạy cả Hydro 7 lớp / COCO (+~40 phút GPU)?
4. **Đọc gold E3 lần 2** cho thí nghiệm này — đồng ý?

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-03 | **HOÃN** — Andy phiên 19: "gold E3 lần thứ 2 tô nền màu phải không? chưa cần cho lần này. lưu note và kế hoạch lại" → **HOÃN** (README v0.1 giữ làm kế hoạch, không chạy lúc này; ưu tiên rà Stage 0). |
| v0.1 | 2026-11-03 | DRAFT (Andy phiên 19 chọn (b)) — chờ Andy duyệt (QĐ 109) + trả lời §7; chưa viết code, chưa chạy |
