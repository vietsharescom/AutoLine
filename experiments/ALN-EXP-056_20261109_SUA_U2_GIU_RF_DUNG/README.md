# ALN-EXP-056 — Sửa U2 để giữ box RF trúng vết (± bỏ GPT độc quyền) — offline
ID: ALN-EXP-056 | Version: v1.0 | Status: DONE (QĐ 206 — KHÔNG ĐẠT / CHƯA ĐỦ BẰNG CHỨNG: Ur an toàn lợi nhỏ; sửa U2 không bù vết mất khi bỏ GPT độc quyền) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 201 / 205 / 206 ([nguồn](../../docs/records/source/20261109_andy_aln_qd206_exp055_056.md)) · [EXP-054](../ALN-EXP-054_20261109_PRECISION_THEO_NGUON/README.md) §4.3 (U2 loại 52 box RF trúng vết) · [EXP-055](../ALN-EXP-055_20261109_LOC_GPT_DOC_QUYEN/README.md) §5 (đề xuất kết hợp) · [EXP-046](../ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) (biến thể U2 B2 / B4 trên thước cũ) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-056 -- python experiments/ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/u2.py --buoc tat_ca` | Phần nặng: không
Dự án: AutoLine (project_id: autoline) | Train? **KHÔNG** · CPU · 0 USD · không gọi GPT | Chỉ số chính: **thao tác / ảnh**; R tâm / R@0,3; box rác / ảnh (good · lỗi); vết mất
Stage: 0
Backlog: **ALN-199** (cải tiến hậu xử lý)

## 1. Mục tiêu
U2 (gộp GPT + RF, ưu tiên GPT, bỏ box IoMin ≥ 0,5 với box đã giữ) loại 52 box RF trúng vết trên pilot (EXP-054). (A) Các ca đó thuộc loại nào, có làm **mất hẳn vết** không? (B) Đổi luật U2 có giữ được vết mà không thêm rác không — và có bù được vết mất khi bỏ GPT độc quyền (G1, EXP-055) không?

## 2. Kế hoạch (khoá trước)
- **(A) Phân loại** (OOF pilot, 2 seed, U0, thước + audit): mỗi box RF bị U2 loại mà IoU ≥ 0,3 với một vết → nguồn box chặn (GPT / RF) × quan hệ (`rf_trong_chan` · `chan_trong_rf` · `giao`, ngưỡng chứa 0,8) × vết **còn đại diện theo tâm** ở đầu ra cuối hay **MẤT_VẾT**.
- **(B) Nhánh:** U0 hiện hành (IoMin) · **Ur** = "u2r" (box RF điểm ≥ 0,5 chứa mảnh GPT nhỏ hơn → bỏ mảnh GPT, giữ RF) · **Ui** = U2 theo IoU 0,5 (chứa không còn tính là trùng) · U0+G1 · Ur+G1 · Ui+G1 (G1 = bỏ mọi GPT độc quyền như EXP-055). Các luật có sẵn trong `truy_vet_anh` (EXP-046). Còn lại pipeline giữ nguyên.
- **Chọn trên OOF pilot** (luật QĐ 205: R tâm, R@0,3 giảm ≤ 0,02, P@0,3 tăng → thao tác thấp nhất); xếp loại ĐẠT / CHƯA ĐỦ BẰNG CHỨNG / KHÔNG ĐẠT. **Q4 một lần:** U0 · U0+G1 · nhánh chọn.
- **Báo** như EXP-055 (P / R / F1 @0,3, P / R @0,5, R tâm, thao tác, rác / ảnh good · lỗi, vết mất) — 2 thước.
- **Giới hạn:** Q4 không độc lập (đã xem ở 053–055); thước thiếu vết; OOF pilot là model theo fold. Không đổi cấu hình vận hành.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test: `tests/test_sua_u2.py` (quan hệ chứa / giao).

## 4. Kết quả — run `ALN-EXP-056` (V0, `ket_qua.json`); CPU, 0 USD, 0 lượt GPT
### 4.1 (A) 52 box RF trúng vết bị U2 loại (OOF pilot, 2 seed, U0, thước + audit) — box chặn **đều là GPT**
| Quan hệ với box GPT chặn | Vết vẫn còn box khác đại diện (tâm) | **MẤT VẾT ở đầu ra** |
|---|---|---|
| RF nằm trong GPT | 13 | 2 |
| GPT nằm trong RF (mảnh GPT nhỏ chặn box RF lớn) | 20 | 4 |
| Giao nhau | 10 | 3 |
| **Tổng 52** | **43 (83 %)** | **9 (17 %)** |
→ Phần lớn (43 / 52) vết vẫn có box GPT đại diện — mất **hình học**, không mất vết; 9 ca mất hẳn vết.
### 4.2 (B) Biến thể U2 — OOF pilot (thước cũ; thước + audit cùng chiều)
| Nhánh | Thao tác / ảnh | P@0,3 | R@0,3 | R tâm | P / R @0,5 | Rác / ảnh good · lỗi | Vết mất IoU · tâm | KTC Δ thao tác (seed 0 · 1) |
|---|---|---|---|---|---|---|---|---|
| U0 hiện hành | 4,63 | 0,328 | 0,546 | 0,737 | 0,222 / 0,368 | 3,95 · 3,81 | — | — |
| **Ur (chọn)** | 4,59 | 0,332 | 0,553 | **0,743** | 0,218 / 0,362 | 3,90 · 3,81 | 0 · 0 | [−0,27; 0,10] · [0; 0] |
| Ui | 4,33 | 0,361 | 0,559 | 0,704 ✗ | 0,217 / 0,336 | 3,30 · 3,58 | 4,0 · 4,5 | [−0,74; −0,11] · [−0,50; 0,17] |
| U0+G1 | 3,94 | 0,372 | 0,500 | 0,658 ✗ | 0,256 / 0,342 | 2,80 · 3,08 | 3,5 · 6,0 | [−1,22; −0,26] · [−1,05; −0,40] |
| Ur+G1 | 3,89 | 0,377 | 0,507 | 0,665 ✗ | 0,251 / 0,336 | 2,75 · 3,08 | 3,5 · 6,0 | [−1,26; −0,38] · [−1,05; −0,40] |
| Ui+G1 | 3,63 | 0,418 | 0,520 | 0,638 ✗ | 0,254 / 0,316 | 2,25 · 2,85 | 7,0 · 9,5 | [−1,59; −0,81] · [−1,18; −0,50] |
Luật QĐ 205 chọn **Ur** (duy nhất qua giới hạn recall và P tăng) → KTC chứa 0 → **CHƯA ĐỦ BẰNG CHỨNG**.
### 4.3 Q4 một lần (3 seed, thước cũ)
| Nhánh | Thao tác / ảnh | P@0,3 | R@0,3 | R tâm | P / R @0,5 | KTC Δ thao tác |
|---|---|---|---|---|---|---|
| U0 | 4,19 | 0,159 | 0,388 | 0,770 | 0,060 / 0,146 | — |
| **Ur** | 4,14 | 0,163 | 0,394 | 0,770 | 0,065 / 0,158 | [−0,29; 0] · [−0,10; 0] · [0; 0] |
| U0+G1 | 3,86 | 0,171 | 0,382 | 0,758 | 0,066 / 0,146 | [−0,52; 0,04] · [−0,63; −0,09] · [−0,82; −0,19] |
![U2](figs/exp056_u2.png)

## 5. Kết luận: **KHÔNG ĐẠT — CHƯA ĐỦ BẰNG CHỨNG**; Ur an toàn (không mất vết ở cả 2 tập) nhưng lợi rất nhỏ; sửa U2 **không bù** được vết mất khi bỏ GPT độc quyền
**KHÔNG ĐẠT** — chưa đổi cấu hình vận hành.
- **Ur** (khi box RF điểm ≥ 0,5 chứa mảnh GPT → giữ RF, bỏ mảnh): cùng chiều tốt ở cả pilot và Q4 (thao tác −0,04 / −0,04, R@0,3 +0,007, R@0,5 Q4 +0,012), **không mất vết** — nhưng nhỏ, KTC chạm 0 → chưa đổi cấu hình.
- **Ui** (U2 theo IoU) giảm thao tác hơn nhưng mất ~4–5 vết / seed ở pilot → loại.
- **Kết hợp với G1** không lấy lại vết: Ur+G1 vẫn mất 6 vết tâm như U0+G1 → các vết chỉ GPT độc quyền bắt được là vết **RF không thấy** (không phải bị U2 loại). Muốn bỏ GPT độc quyền mà không mất vết thì **detector RF phải bắt được chúng** — tức là cần nhãn / model tốt hơn, không phải hậu xử lý.
- 43 / 52 box RF bị loại vẫn có box GPT đại diện vết → U2 chủ yếu làm **xấu hình học** (box GPT thay box RF), một nguyên nhân của P / R @0,5 thấp.

## 6. Đánh giá, bài học
- Hậu xử lý an toàn còn lại (ngưỡng RF 0,10 ở EXP-054 · Ur) mỗi cái chỉ ~0,05–0,15 thao tác / ảnh; gộp lại ước ~0,2 (chưa đo — có thể kiểm 1 lượt).
- Đòn bẩy lớn (bỏ GPT độc quyền: −0,3 đến −0,7 thao tác / ảnh) bị chặn bởi **recall của RF** → quay về nhãn / detector.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | (A) 52 ca: 43 còn đại diện, 9 mất vết · (B) Ur chọn, CHƯA ĐỦ; Ui / +G1 mất vết; kết luận: đòn bẩy lớn bị chặn bởi recall RF |
| v0.1 APPROVED | 2026-11-09 | QĐ 206 — kế hoạch (A) + (B) |
