# ALN-EXP-030 — Mask SAM 3 trên vết LineVue: 3 kiểu prompt (hộp thẳng · theo OBB · OBB + điểm ±) → lớp nào giao mask tự động được (L2 mask)
ID: ALN-EXP-030 | Version: v0.2 | Status: DRAFT | Date: 2026-11-04
Truy vết: SRS-S1-004 · QĐ 119 (máy điền sẵn mask, người kiểm) · CONS-040 X8 (`box_approved` / `mask_approved` riêng) · ô 4 slide A James · [ALN-CONS-044](../../docs/records/consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.1 D8 · FID-000 v0.7 · kế hoạch §00 P5b · ALN-053 / FID-008 | Bước pipeline: 7 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-030 -- python experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/m3.py --buoc <thu|mask|luoi|cham>` | Phần nặng: `runs/ALN-EXP-030/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-168** | Train gộp nguồn? **KHÔNG** (SAM 3 dùng nguyên, chỉ hình học) | Chỉ số chính: **tỉ lệ mask Andy chấp nhận (Đ) theo lớp × kiểu prompt** + số đo máy (mất vết / tràn sợi)
Stage: 0

<!-- Andy phiên 19: "sam 3 chỉ dựa vào box, box tốt thì mask tốt, không cần thử?" → "đồng ý … làm ngay" (v0.1) · QĐ 119 · "viết từng fid thử nghiệm theo trình tự ưu tiên" (thứ 4).
     v0.2 theo CONS-044 v1.1 (GPT vòng 1 §5 · Copilot Q4): 3 kiểu prompt · số đo máy + Đ / S / H · mask chuẩn người vẽ tuỳ chọn. `m3.py` v0.1 làm kiểu 1; kiểu 2 / 3 thêm khi duyệt. CHƯA chạy. -->

## 1. Mục tiêu
QĐ 119: máy **điền sẵn mask** khi đủ tốt, người chỉ kiểm. Câu hỏi:
- **Q1:** với **box tốt nhất có thể** (box gold), mask SAM 3 trên vết LineVue **dùng được không — theo lớp**?
- **Q2:** vết mảnh **xiên** (32 % box gold là box xoay): prompt **theo OBB** (điểm / box nhỏ dọc trục vết) có hơn hộp thẳng bao ngoài không?
- **Q3:** với **box nháp thật** (gộp U2), mask lệch bao nhiêu so với mask từ box gold?
- **Q4:** lớp nào **giao mask tự động** (L2) · giao + cờ "kiểm kỹ" · **chỉ giao box**?

## 2. Kết quả trước đây (đọc lại — Andy yêu cầu nêu trong kế hoạch)
Đều ở **dự án trước (LVL), trên Hydro**; AutoLine **chưa đo mask trên vết LineVue** (không có thước mask — Andy vẽ box).
| Mã | Thử | Kết quả | Ý nghĩa |
|---|---|---|---|
| LVL-EXP-037 (H5) | box **chuyên gia** → SAM 3 | mIoU **0,483** = **trần** | box hoàn hảo vẫn ~0,48 |
| LVL-EXP-037 (H5) | box **GPT** → SAM 3 | **0,425** | box nháp tốt → gần trần |
| LVL-EXP-003 / 006 | trần theo lớp | welded **0,70** … long scratch **0,32–0,40** · spaced **0,28** | vết mảnh / dài kém dù box hoàn hảo |
| LVL-EXP-025 (H7) | box vs điểm | box **0,420** > điểm 0,271 | dùng box |
| LVL-EXP-008 / 011 (H9) | điểm Qwen → SAM 3 | "tô cả sợi" | điểm đơn hỏng trên cáp |
| LVL-EXP-009 (H14) | mask RF-DETR (Auto_Label) | 0,35 (box 0,64) | mask khó hơn box |
| GPT polygon (RPT-016) | GPT vẽ polygon | 0,346 | kém SAM 3 từ box |
| ALN-EXP-015 / 019 / 027 | SAM 3 **dải cáp** LineVue | iou dự đoán 0,96–0,99 · 30 / 30 đúng | SAM 3 tốt với **vật to** |
**Chưa từng thử:** box + điểm dương / âm · prompt dọc trục OBB · mask trên vết LineVue.

## 3. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
**Dữ liệu:** 60 box lớp gold E3 (Andy vẽ mù, `86e6344f…`; 19 box xoay có `obb`) · box nháp U2 seed 0 khớp vết (IoU ≥ 0,3) từ EXP-027 · SAM 3 local (`models/sam3`, `autoline.dai_cap.Sam3Box` — cùng cách dải cáp).

**3 kiểu prompt (quy tắc cố định, không chọn điểm sau khi xem mask):**
| Kiểu | Prompt | Box không xoay | Box xoay (`obb`) |
|---|---|---|---|
| **P1** hộp thẳng (baseline) | 1 box = hộp thẳng bao box gold | box | hộp thẳng bao `obb` |
| **P2** theo OBB | box + **điểm dương dọc trục dài** | box + 3 điểm dương chia đều trục dài box | hộp thẳng bao `obb` + **3 điểm dương** chia đều trục dài `obb` |
| **P3** OBB + điểm ± | như P2 + **2 điểm âm** | + 2 điểm âm: cách mép box 25 % bề ngắn **ra ngoài**, giữa hai cạnh dài | + 2 điểm âm đối xứng **ngoài cạnh dài `obb`** (khe / sợi bên cạnh), cách mép 25 % bề ngắn `obb` |
Điểm âm có thể làm mask đứt (GPT vòng 1) → không mặc định P3 tốt hơn.

**Đo (cho mỗi box × kiểu):**
| Chỉ số | Định nghĩa | Ai đo |
|---|---|---|
| **Đ / S / H** | Đ dùng được · S sửa ít · H hỏng (tô sai / tràn sợi / mất vết) | **Andy** xem lưới (mặc định Đ, gõ số S / H) — **mù kiểu prompt** (lưới xáo thứ tự, không ghi kiểu) |
| `mat_vet` | mask phủ < 5 % box | máy |
| `to_ca_hop` | mask phủ > 90 % box | máy |
| `tran` | > 20 % diện tích mask nằm ngoài box (tràn sợi / nền) | máy |
| `trong_obb` (box xoay) | % mask nằm trong đa giác `obb` | máy |
| mask IoU nháp ↔ gold (Q3) | mask từ box nháp U2 vs mask từ box gold cùng vết (cùng kiểu prompt) | máy |
Kết quả chia **theo lớp · cỡ (< 20 px / ≥ 20 px) · box xoay / không xoay**.

**Mức ghi trước (theo lớp, kiểu prompt tốt nhất của lớp đó):**
| Kết luận | Luật | Stage 1 |
|---|---|---|
| **GIAO MASK (L2)** | Đ ≥ **70 %** **và** `tran` ≤ 15 % box | máy điền sẵn mask, người kiểm |
| **GIAO + CỜ** | 40 % ≤ Đ < 70 % | điền sẵn mask + cờ "kiểm kỹ mask" |
| **CHỈ BOX** | Đ < 40 % | không điền mask cho lớp đó |
Chọn **kiểu prompt** cho lớp: Đ cao nhất; hoà → ít `tran` hơn; P2 / P3 phải hơn P1 ≥ 10 điểm % Đ mới thay baseline. welded (3) / deposit (7): xu hướng. Đ / S / H **một người** chấm → đủ để quyết "giao mask hay chỉ box", **không** đủ làm benchmark chất lượng mask (GPT / Copilot).

**Kiểm (E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm (BH-M1) | 60 vết lớp gold E3 × 3 kiểu; 20 `bat_dinh` không dùng |
| Cách ghép (BH-M2) | A: không ghép (box gold) · Q3: box nháp ↔ vết gold IoU ≥ 0,3 |
| IoU + lý do (BH-M3) | mask IoU pixel cho Q3; A do người xem (không có mask gold) |
| Nguồn gốc thước (BH-M4) | box Andy vẽ mù; Đ / S / H Andy (không chuyên, cũng là người vẽ box — ghi giới hạn) |
| Luật (BH-M5) | 3 mức theo lớp ở bảng trên |
| Gold đọc mấy lần (BH-M7 / M8) | gold E3 đọc **lần 2** — chỉ hình học box, **không chấm nháp tìm vết**; quy tắc điểm cố định trước |
| Giao nhau (BH-D3 / M9) | không train → không rò |
| Thử khô (BH-P3) | `--buoc thu`: 4 box **pilot** × 3 kiểu |
| Số trích (BH-R8) | §2 (LVL — chỉ hướng) · EXP-027 `run-20261104t015157z-33f1fa` |
**Mask chuẩn người vẽ** (mask IoU độc lập, không chấm SAM 3 bằng SAM 3): **tuỳ chọn, không làm lần này** — Andy vẽ mask ~20 vết nếu muốn số chất lượng (§7).

**Chi phí:** 0 USD · GPU ~10 phút (SAM 3 ~4 GB VRAM) · Andy ~15–20 phút xem lưới (180 ô = 60 × 3).

## 4. Cách chạy
1. `--buoc thu`: 4 box pilot × 3 kiểu → `runs/ALN-EXP-030/thu/`.
2. `--buoc mask`: 60 box gold × 3 kiểu + box nháp U2 khớp → mask + OBB + số đo → `runs/ALN-EXP-030/mask.json`.
3. `--buoc luoi`: lưới 180 ô **xáo thứ tự, ẩn kiểu** → `figs/luoi_mask_gold.jpg` → **Andy gõ danh sách S / H**.
4. `--buoc cham`: bảng lớp × kiểu + cờ máy + Q3 → `ket_qua.json` + hình → README §5–7 → Word → sổ cái.
(`m3.py` v0.1 đã có P1 + đo máy + lưới; v0.2 thêm điểm dương / âm theo quy tắc trên + xáo / ẩn kiểu.)

## 5. Kết quả
**Nhật ký:** 2026-11-04 thử `--buoc thu` (v0.1) → `run_exp` **TỪ CHỐI** (README DRAFT, AIMS §13.1 E2) — chưa chạy gì.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung — không phải "độc lập theo video". Không train, chỉ đọc hình học box gold. Người chấm mask = Andy (không chuyên, cũng là người vẽ box).

## 6. Kết luận
(điền sau khi chạy)

## 7. Đánh giá, bài học — và câu hỏi cho Andy (trả lời trước khi duyệt)
1. Thang **Đ / S / H**, luật **70 % / 40 %** và `tran` ≤ 15 % — giữ hay sửa?
2. **3 kiểu prompt** (180 ô cho Andy xem ~15–20 phút) — giữ, hay chỉ P1 + P2 (120 ô)?
3. **Đọc gold E3 lần 2** (chỉ hình học) — đồng ý?
4. Mask chuẩn người vẽ ~20 vết — **đề xuất không làm lần này**.
5. **Mask chạy sau khi người duyệt box** (D13.g, GPT vòng 3) — Andy chốt (ảnh hưởng FID-009, không ảnh hưởng thí nghiệm này).

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-04 | QĐ 119 / CONS-044 v1.1: 3 kiểu prompt (hộp thẳng · OBB + điểm dương · OBB + điểm ±, quy tắc cố định) · lưới xáo / ẩn kiểu · số đo máy (`trong_obb`, chia theo lớp / cỡ / xoay) · luật theo lớp + `tran` · mask chuẩn người vẽ tuỳ chọn |
| v0.1 | 2026-11-04 | DRAFT — bảng kết quả trước §2 + `m3.py` (P1); `run_exp` từ chối khi DRAFT |
