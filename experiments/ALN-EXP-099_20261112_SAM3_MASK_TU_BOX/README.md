# ALN-EXP-099 — SAM 3 vẽ mask vết từ box (thay mask LineVue chưa có) — kiểm trên Hydro bằng mask chuyên gia
ID: ALN-EXP-099 | Version: v1.0 | Status: DONE — MỘT PHẦN (README v0.1 APPROVED Andy "ok" Tin #1236, QĐ 264) | Date: 2026-11-12
Truy vết: SRS-DATA-001 / 002 · QĐ 89 / 109 / 201 / 262 · `src/autoline/mask_obb.py` (`xu_ly`, SAM 3 crop_zoom — EXP-030 nhánh C) · `scripts/mask_scratch_lv.py` (thử 30 box LineVue, `thu_mask_30`) · `scripts/goc_truc_vet.py` | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Backlog: ALN-285 · ALN-278 | Yêu cầu: Andy Tin #1232 *"có cách nào khác thay cho mask linevue chưa có"* → **B** (Tin #1234) · "both" (Tin #1235)
Loại: **đo** — không train, không GPT, GPU máy Andy (RTX 2060), 0 USD

## 1. Mục tiêu
Lấy lại **góc trục vết** (chỉ tiêu tầng 1 mạnh nhất của scratch Hydro: 100 % vết > 10°) cho LineVue bằng cách cho **SAM 3 vẽ mask từ box**. Mask pixel đã KHÔNG ĐẠT (IoU 0,04, bắt rãnh sợi — QĐ 262), nên SAM phải qua **cổng IoU trên Hydro** trước khi dùng cho LineVue.

## 2. Dữ liệu
- **Cổng (Hydro):** box chuyên gia có mask, 7 lớp (976 mask, `runs/ALN-EXP-097/hinh_mask.json`); scratch đủ 142 mask + mỗi lớp khác ≤ 6 khung / vết (seed 20261112).
- **Áp (LineVue, chỉ khi qua cổng):** box Andy vẽ pilot T11 (bỏ P17 / P19) · E2 · L01 · Q4; ⛔ không E3 · không nhãn v1.5 (QĐ 92).
- **Ghi kèm:** 30 tấm `thu_mask_30` (Andy chấm mắt khi rảnh — không chặn).

## 3. Cách làm
1. SAM 3 `xu_ly(che_do = crop_zoom, prompt = P1 box)` trên box Hydro (như EXP-030 nhánh C) → mask.
2. So mask chuyên gia: IoU · precision · recall pixel; **góc trục** SAM so góc trục chuyên gia (|Δ góc|), và % vết scratch còn > 10°.
3. Biến thể ghi kèm: P2 (box + 3 điểm trục) — chỉ khi P1 hụt cổng.
4. Qua cổng → chạy LineVue box Andy vẽ → góc trục scratch LineVue (phân bố) → đưa góc vào luật EXP-098.

## 4. Tiêu chí (khoá trước, trên Hydro scratch)
| Kết luận | Điều kiện |
|---|---|
| **ĐẠT** — dùng mask SAM đo góc trục LineVue | IoU trung vị ≥ 0,50 VÀ |Δ góc| trung vị ≤ 5° VÀ ≥ 85 % vết scratch giữ góc > 10° |
| **MỘT PHẦN** — chỉ dùng góc SAM làm cờ báo người | IoU trung vị ≥ 0,30 HOẶC |Δ góc| trung vị ≤ 8° |
| **KHÔNG ĐẠT** — giữ luật box EXP-098, xét cách C (lọc đường xước theo hướng) | dưới mức trên |
Lớp khác (crushed / broken …) ghi kèm IoU, không dùng để kết luận.

**§4b. Tiêu chí SỬA SAU KẾT QUẢ (QĐ 266, Andy Tin #1256, 13/11)** — §4 giữ nguyên cho mục tiêu góc trục scratch. Lý do: LineVue hiện chưa có mask nào (đường cơ sở = người tự vẽ mask), QĐ 119 cần máy điền sẵn mask → mask nháp SAM dùng được ở mức L1 dù chưa đạt cổng góc trục (tranh luận T23, ALN-RPT-038 §9b).
| Mức | Điều kiện (theo từng lớp, mask chuyên gia Hydro) |
|---|---|
| **ĐẠT mức L1** — SAM 3 vẽ mask nháp từ box, người sửa | IoU trung vị ≥ 0,45 VÀ precision pixel ≥ 0,65 |
| Không đạt — người vẽ mask | dưới mức trên |

## 5. Kết quả (V0 — chạy máy, số đọc từ ket_qua*.json trong thư mục)
Chạy 13/11 (`sam_hydro.py`, 855 mask Hydro, 1.046 s GPU RTX 2060, 0 USD). Số: [ket_qua_hydro.json](ket_qua_hydro.json) · từng mask `runs/ALN-EXP-099/sam_hydro.json` · log `runs/ALN-EXP-099/log_sam.txt`. Lần chạy đầu 12/11 chết (mã 5) do chạy cùng lúc 3 việc nặng, hết RAM — chạy lại một mình.

![kết quả](figs/ket_qua_hydro.png)
*Cách đọc: trái = IoU trung vị mask SAM so mask chuyên gia từng lớp (vạch xanh 0,50 = ĐẠT, cam 0,30 = MỘT PHẦN); phải = cột xanh: % vết có góc chuyên gia > 10° mà SAM vẫn > 10° (cổng 0,85) · cột cam: |Δ góc| trung vị (cổng 5°).*

| Lớp | n mask | IoU trung vị [p10 … p90] | precision · recall | \|Δ góc\| trung vị | giữ góc > 10° |
|---|---|---|---|---|---|
| **long scratch** | 142 | **0,22** [0,04 … 0,78] | 0,31 · 0,55 | **5,0°** | **0,38** (130 vết) |
| deposit | 166 | 0,51 [0,14 … 0,88] | 0,95 · 0,62 | 3,0° | 0,54 |
| crushed | 102 | 0,47 [0,15 … 0,78] | 0,68 · 0,70 | 4,1° | 0,78 |
| welded strand | 66 | 0,59 [0,36 … 0,79] | 0,98 · 0,61 | 4,4° | 1,00 |
| broken strand | 94 | 0,53 [0,03 … 0,79] | 0,86 · 0,71 | 2,4° | 0,91 |
| bent strand | 38 | 0,31 [0,15 … 0,72] | 0,77 · 0,33 | 1,6° | — |
| spaced strand | 247 | 0,17 [0,04 … 0,40] | 0,40 · 0,28 | 1,5° | 0,09 |

**Kết luận (tiêu chí §4, scratch):** **MỘT PHẦN** — chỉ đạt vế "|Δ góc| ≤ 8°" (5,0°); IoU 0,22 < 0,30 và giữ góc > 10° chỉ 38 % (cổng ĐẠT 85 %).

**Kết luận (tiêu chí §4b, QĐ 266, mask nháp L1 theo lớp):** **ĐẠT L1: welded (0,59 · 0,98) · broken (0,53 · 0,86) · deposit (0,51 · 0,95) · crushed (0,47 · 0,68)** · không đạt: scratch (0,22 · 0,31) · spaced (0,17 · 0,40) · bent (0,31 · 0,77). Số đo trên Hydro; LineVue chưa có mask đáp án. Mask scratch LineVue: thử Mask2Former Hydro ở [EXP-100](../ALN-EXP-100_20261113_MASK2FORMER_THU_MASK_30/README.md) (DRAFT).

## 6. Đánh giá
- **SAM 3 vẽ tốt vết DẠNG MẢNG** (welded / broken / deposit / crushed IoU 0,47–0,59, precision 0,68–0,98) nhưng **kém với vết MẢNH, DÀI** (scratch 0,22 · spaced 0,17): SAM ăn sang sợi lân cận (precision scratch 0,31) → trục mask bị kéo theo hướng sợi → **62 % vết scratch mất góc > 10°**. Đúng chỗ cần góc trục nhất thì SAM hỏng.
- Hệ quả: **không dùng mask SAM làm cổng góc trục scratch LineVue** (sẽ mất ~60 % scratch). Theo §4 MỘT PHẦN: góc SAM chỉ được làm **cờ báo người**, không tự nhận.
- Ghi kèm hữu ích: với **deposit / welded / broken** mask SAM khá sát (IoU ≥ 0,5) → có thể dùng đo đặc tính mảng LineVue sau này (cần README riêng).
- Hướng tiếp cho góc trục scratch: **cách C** (lọc đường xước theo hướng, Tin #1232) hoặc P2 (box + 3 điểm trục) — chỉ khi Andy cho; trước mắt giữ **luật thước box EXP-098**.

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | DRAFT theo Andy Tin #1232–#1235 · APPROVED Andy Tin #1236 (QĐ 264) |
| v1.0 | 2026-11-13 | DONE — MỘT PHẦN: scratch IoU 0,22 · Δ góc 5,0° · giữ góc > 10° 38 %; vết mảng IoU 0,47–0,59 |
| v1.1 | 2026-11-13 | QĐ 266 (Andy Tin #1256): thêm §4b tiêu chí mask nháp L1 theo lớp (sửa sau kết quả, ghi rõ) → welded / broken / deposit / crushed ĐẠT L1; số không đổi |
