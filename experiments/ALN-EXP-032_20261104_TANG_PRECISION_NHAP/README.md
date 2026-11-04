# ALN-EXP-032 — Tăng precision nháp Stage 0 / 1 không mất recall: audit box sai → lọc vùng cáp · lấy nháp · phân tầng đồng thuận → bộ xác minh song song (DINOv2 / Qwen)
ID: ALN-EXP-032 | Version: v0.1 | Status: DRAFT | Date: 2026-11-04
Truy vết: SRS-S1-004 · QĐ 119 · [ALN-CONS-044](../../docs/records/consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.0 D13 / D13.a–i · [ALN-RPT-015](../../docs/records/reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md) §3b–3c · FID-000 v0.7 §3.15 (N1–N4, N9, N10) | Bước pipeline: 8 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-032 -- python experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/tp.py --buoc <audit|loc|xacminh|cham>` | Phần nặng: `runs/ALN-EXP-032/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-169** | Train gộp nguồn? **KHÔNG** (bộ xác minh học từ crop pilot LineVue; không train detector) | Chỉ số chính: **P @ IoU 0,5** và **R @ IoU 0,5** của nháp (FID-000 §3.5 / v0.7 N1), kèm `fp_xoa` / `fp_keo` (N3)
Stage: 0

<!-- Andy phiên 19 (04/11): "duyệt 0-B + 0-F" (QĐ 119) → "approve và viết từng fid thử nghiệm theo trình tự ưu tiên". CHƯA viết code, CHƯA chạy. Hai lần duyệt: README này (bước audit + lọc) · README v0.2 (ngưỡng đặt sau audit, trước khi chấm) — theo GPT vòng 3 dòng 159. -->

## 1. Mục tiêu
Nháp tốt nhất hiện có (gộp U2 = GPT v2.3 + RF-DETR Hydro 1, EXP-027) tìm đủ vết (R tâm 0,722) nhưng **P @ 0,3 chỉ 0,237, R @ 0,5 0,378**, ~7 box / ảnh — người kiểm phải xoá nhiều. QĐ 119: thước đo là **công người kiểm / ảnh**. Thí nghiệm này tìm cách **bớt box sai mà không mất vết**, bằng thuật toán + model song song, **không thay** GPT / RF-DETR.
- **Q1:** box sai của U2 đến từ đâu (bảng nguyên nhân)?
- **Q2:** lọc vùng cáp · IoMin 0,3 / 0,4 · top 7 · cổng ảnh mềm · phân tầng đồng thuận — mỗi cách bớt bao nhiêu box sai, mất bao nhiêu vết?
- **Q3:** bộ xác minh "có vết không" (DINOv2 + phân loại nhẹ · Qwen3-VL 2B có / không) tách box đúng / sai tốt đến đâu (AUROC, % box sai bỏ được / số vết mất)?

**Đã thử trước đây (không lặp):** cổng ảnh 0,3 + IoMin 0,5 + top 10 (đang dùng — P 0,10 → 0,18 pilot) · **nối box dọc sợi → hỏng** (P 0,05) · top 5 → R tâm 0,746 → 0,539 · U5 cổng ảnh RF-DETR chặn box GPT → đánh đổi (mất ~1 vết) · khởi tạo Hydro (P 0,10 → 0,23–0,28). Dự án trước: Qwen **kém tìm vùng** nhưng hợp **xác minh vùng có sẵn** (AUROC 0,78, V2 — chỉ hướng).

## 2. Kế hoạch + mức ghi trước
**Dữ liệu:** pilot T11 (25 ảnh / 82 vết + 8 `bat_dinh`, **bỏ P17 / P19** cùng cụm gold E3) — dự đoán **kiểm chéo** RF-DETR Hydro 1 của EXP-026 (5 fold, seed 0–1; ảnh chấm không nằm trong train của lượt đó) + GPT v2.3 pilot (E1, `runs/ALN-EXP-019/goi_lv_v23.jsonl`) + mask sợi cáp pilot (`runs/ALN-EXP-019/dai_cap/mask/`). **Mọi lựa chọn chỉ trên pilot.** Chấm xác nhận **một lượt** trên gold E3 bằng dự đoán đã lưu của EXP-027 (0 USD) — **gold E3 đọc lần 2** (cần Andy đồng ý, §7) — hoặc chờ lô mới.

| Bước | Làm gì | Ra |
|---|---|---|
| **1 audit** | mọi box sai của U2 trên pilot (IoU 0,5) → gán **nguyên nhân**: tự động — `ngoai_cap` (tâm ngoài mask sợi + dải mép) · `anh_sach` · `thua_tren_vet` (tâm trong vết, = `fp_keo`) · `trong_bat_dinh`; còn lại Claude xem crop gán: `bong_phan_xa` · `ket_cau_soi` · `duong_toi_manh` · `ban` · `khe_soi` · `khac` (ảnh lưới để Andy kiểm) | bảng nguyên nhân + hình; **đề xuất ngưỡng** cho bước 4 → README v0.2 Andy duyệt |
| **2 lọc** (thuật toán, 0 USD) | (a) **lọc vùng cáp**: bỏ box tâm ngoài mask sợi **trừ dải k px sát mép** (k ∈ {0, 8, 16}; giữ sợi lòi) · (b) **IoMin** ∈ {0,3; 0,4; 0,5} · (c) **top K** ∈ {7, 10} · (d) **cổng ảnh mềm**: chặn ảnh chỉ khi RF-DETR điểm cao nhất < g **và** box GPT không lặp ≥ 2 / 3 lượt (3 lượt GPT trên pilot ~0,3 USD — §7) · (e) **phân tầng đồng thuận**: box GPT ∩ RF-DETR (IoMin ≥ 0,5) = tầng **"chắc"**, còn lại = **"nghi"** | lưới cấu hình trên pilot → P / R @ 0,5 · `fp_xoa` · `fp_keo` · box / ảnh · P của tầng "chắc" |
| **3 xác minh** (model song song, 0 USD) | mẫu: **dương** = 80 vết pilot (crop box gold, P17 / P19 bỏ) · **âm có kiểm soát** = box máy pilot có **tâm ngoài mọi vết và `bat_dinh`** + ô sợi cáp trên ảnh sạch đã xác nhận — **không** lấy vùng AI không báo làm âm (GPT vòng 3). (a) **DINOv2-small** embedding crop → hồi quy logistic, **kiểm chéo theo lượt quay** · (b) **Qwen3-VL 2B** (local, có sẵn `models/qwen3vl_2b`) hỏi có / không trên crop, prompt khoá trước | AUROC · đường "% box sai bỏ được ↔ số vết mất" (N9) |
| **4 chấm** (sau README v0.2) | cấu hình tốt nhất bước 2 + bộ xác minh ở ngưỡng đã khoá → **một lượt** trên thước xác nhận | bảng §4 + hình box trên ảnh thật |

**Mức ghi trước (dạng luật — số cụ thể đặt sau audit, README v0.2):**
| Kết luận | Luật |
|---|---|
| **GIÚP** | P @ 0,5 tăng ≥ Δp **và** R @ 0,5 giảm ≤ Δr (Δp / Δr chốt ở v0.2 theo audit) **hoặc** tầng "chắc" đạt P ≥ p* với R toàn bộ không đổi (không xoá box) |
| **KHÔNG GIÚP** | P không tăng ≥ Δp ở mọi cấu hình giữ R |
| **CHƯA RÕ** | khác biệt nằm trong KTC (pilot 23 ảnh / gold 20 ảnh) |
Bộ xác minh **dùng được** khi AUROC (kiểm chéo theo lượt quay) ≥ a* **và** ở ngưỡng chọn bỏ ≥ b* % box sai mà mất ≤ c* vết (a* / b* / c* đặt ở v0.2).

**Kiểm (E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm (BH-M1) | box máy · vết (pilot 82 − box của P17 / P19; gold E3 60) · `bat_dinh` ignore |
| Cách ghép (BH-M2) | 1–1 Hungarian; **số chính IoU 0,5** (FID-000 §3.5, CA-029); R tâm / IoU 0,3 chẩn đoán |
| IoU + lý do (BH-M3) | 0,5 theo FID-000 / QĐ 94; 0,3 để so EXP-027 |
| Nguồn gốc thước (BH-M4) | pilot: Andy vẽ mù (b3 `91c6fae6…`); gold E3: Andy vẽ mù (`86e6344f…`) |
| Luật 3 trạng thái (BH-M5) | GIÚP / KHÔNG / CHƯA RÕ ở bảng trên; KTC bootstrap theo lượt quay + leave-one-video-out (N10) |
| Chọn cấu hình trên tập nào (BH-M7 / M8) | **pilot** (dự đoán kiểm chéo); gold E3 **chấm một lượt** sau khi khoá; mọi lần đọc ghi sổ |
| Giao nhau (BH-D3 / M9) | bộ xác minh: kiểm chéo theo **lượt quay** trên pilot; P17 / P19 loại (cụm gold); guard FID-013 trước khi fit |
| Thử khô (BH-P3) | 2 ảnh pilot cho mỗi bước trước khi chạy cả lưới |
| Số trích (BH-R8) | EXP-026 `run-20261103t220250z-ce0a63` · EXP-027 `run-20261104t015157z-33f1fa` · E1 v2.3 · RPT-015 |

**Chi phí:** 0 USD (thuật toán + DINOv2 + Qwen local) · GPU < 1 giờ · +~0,3 USD nếu chạy 3 lượt GPT trên pilot cho cổng mềm (§7) · chép DINOv2-small 85 MB (§7).

## 3. Cách chạy
1. `--buoc audit` → `runs/ALN-EXP-032/audit.json` + `figs/audit_nguyen_nhan.png` + lưới crop box sai.
2. **Andy duyệt README v0.2** (ngưỡng Δp / Δr / p* / a* / b* / c* theo audit).
3. `--buoc loc` → lưới cấu hình pilot.
4. `--buoc xacminh` → AUROC + đường bỏ box sai / mất vết.
5. `--buoc cham` → một lượt trên thước xác nhận.
Dữ liệu: ALN-DS-003 · nhãn pilot b3 · gold E3 (chỉ bước 5).

## 4. Kết quả
(điền sau khi chạy)

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung — **không phải "độc lập theo video"**. P17 / P19 (cùng cụm gold) loại khỏi mọi bước học / chọn. Andy vẽ cả pilot lẫn gold. Chỉ 4 ảnh gold không có vết lớp → box trên ảnh sạch là xu hướng.

## 5. Kết luận
(điền sau khi chạy)

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
(điền sau khi chạy) — Không: nối box dọc sợi (đã hỏng) · chỉnh trên gold · hỏi GPT có / không từng box (tốn tiền + "đồng ý giả") · thay model chính.

## 7. Câu hỏi cho Andy (trả lời trước khi duyệt)
1. **Chấm xác nhận** trên gold E3 (đọc lần 2, dự đoán đã lưu, 0 USD) **hay** chờ lô mới (lượt quay chưa dùng)? **Đề xuất: gold E3 bây giờ + lặp lại trên lô mới khi có.**
2. **Chép DINOv2-small 85 MB** từ dự án trước vào `models/`? **Đề xuất có.**
3. Cổng ảnh mềm cần **3 lượt GPT trên pilot** (~0,3 USD)? **Đề xuất có** (cũng dùng cho EXP-029 nhất quán 3 lượt).
4. Bước 1 gán nguyên nhân bằng mắt do **Claude** làm (Andy kiểm lưới) — đồng ý?

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-04 | DRAFT (QĐ 119; Andy "viết từng fid thử nghiệm theo trình tự ưu tiên") — chưa viết code, chưa chạy; ngưỡng đặt ở v0.2 sau audit |
