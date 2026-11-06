# ALN-EXP-036 — Box nháp lệch box Andy vẽ kiểu nào? Phân loại nguyên nhân từng vết trên pilot (chia nhỏ · hẹp · ngắn · to · lệch · sót)
ID: ALN-EXP-036 | Version: v1.0 | Status: DONE | Date: 2026-11-05
Truy vết: SRS-CS-006 · QĐ 107 (mục đích: công người) · QĐ 142 (số chính box thẳng) · [ALN-EXP-030](../ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) v0.6 §6 (A nháp thô cao nhất; R tâm 0,76 vs R @ 0,5 0,41 pilot) · [ALN-EXP-034](../ALN-EXP-034_20261104_VET_DAI_Q4/README.md) v1.1 (Q4: 82 % box kéo sửa trên vết dài; box lệch hình cả vết ngắn) | Bước pipeline: 8 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-036 -- python experiments/ALN-EXP-036_20261105_BOX_NHAP_LECH_KIEU_NAO/lk.py` | Phần nặng: `runs/ALN-EXP-036/`
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-186** | Train gộp nguồn? **KHÔNG** (không train, không gọi API, không sinh dự đoán mới) | Chỉ số chính: **tỉ lệ vết theo nhóm nguyên nhân** (pilot 76 vết)
Stage: 0

<!-- Andy phiên 23: Claude đề xuất (a) "đo box nháp lệch box Andy kiểu nào trên pilot" → Andy "làm (a)". DRAFT — chỉ chạy sau khi Andy APPROVE chính README này (QĐ 109). -->

## 1. Mục đích
EXP-030 b2: box nháp thô (A) **đúng chỗ** 76 % vết pilot (R ghép tâm) nhưng chỉ **khớp hình** 41 % (R @ 0,5); Q4 78 % / 16 %. Khoảng chênh = công người sửa hình box. EXP-034 (Q4) đã cho thấy hai nguồn: **chia nhỏ vết dài** và **lệch hình cả vết ngắn**, nhưng chưa đếm theo từng nguyên nhân. Câu hỏi: **mỗi vết "đúng chỗ, sai hình" lệch theo kiểu nào** — để chọn đúng hướng tiếp: quy ước vẽ (FID-014) · luật gộp (ALN-174) · detector học box người vẽ (Stage 2).

## 2. Kết quả trước đây (đọc lại)
| Mã | Kết quả | Ý nghĩa |
|---|---|---|
| EXP-030 b2 (pilot / Q4) | A 0,408 / 0,164 · gộp 0,382 / 0,127 · co 0,276 / 0,109 · SAM / loang thấp hơn | làm gọn box (hẹp lại) **hại** — gợi ý box người **rộng hơn** box máy (V3) |
| EXP-034 (Q4) | 82 % box kéo sửa (U2) nằm trên vết dài · 19 / 35 vết dài "sót" đã phủ ≥ 50 % · vết ngắn R @ 0,5 0,27 vs tâm 0,84 | chia nhỏ + lệch hình cùng lúc |
| EXP-034 §4.4 / QĐ 133 | Hydro "1 vùng = 1 box", ít xoay; Andy xoay 22–48 % box | quy ước Q1–Q4 đã vào FID-014 §3.14 |

## 3. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
### 3.1 Dữ liệu
- **Pilot** 23 ảnh (bỏ P17 / P19) · 76 vết · nhãn bản ALN-176 `runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json` (kiểm sha theo `data_sources.yaml`).
- **Box nháp A** = nháp Stage 1 (`configs/stage1_nhap.yaml`: GPT v2.3 lượt 0 ∪ RF-DETR Hydro 1 kiểm chéo 5 fold seed 0 · gate 0,3 · IoMin 0,5 · top 7 · U2 · dải cáp k = 8) — dựng lại bằng `m3.nap_nhap("pilot")` của EXP-030 (cùng 147 box).
- **Không đọc Q4, không đọc gold E3.** Pilot đã xem nhiều lần → kết quả là **mô tả**, không xác nhận.

### 3.2 Phân loại mỗi vết (luật ghi trước, xét theo thứ tự, vết rơi vào nhóm đầu tiên khớp)
Trục dài = cạnh dài box Andy (AABB; vết xoay dùng AABB bao như số chính QĐ 142). "Box liên quan" = box nháp có tâm nằm trong box Andy **hoặc** chứa tâm box Andy (như R ghép tâm). Box tốt nhất = box liên quan có IoU lớn nhất. `L`, `W` = tỉ lệ cạnh dọc trục / ngang trục của box tốt nhất so với box Andy.
| # | Nhóm | Khi |
|---|---|---|
| 0 | `khop` | IoU box tốt nhất ≥ 0,5 |
| 1 | `sot` | không có box liên quan |
| 2 | `chia_nho` | ≥ 2 box liên quan **và** hộp bao hợp của chúng có IoU ≥ 0,5 với box Andy |
| 3 | `hep` | 0,67 ≤ `L` ≤ 1,5 **và** `W` < 0,67 |
| 4 | `ngan` | `L` < 0,67 **và** `W` ≤ 1,5 |
| 5 | `to` | `L` > 1,5 **hoặc** `W` > 1,5 |
| 6 | `lech` | còn lại (cỡ gần đúng nhưng lệch chỗ) |

### 3.3 Số đo
- **Chính:** số vết + % theo 7 nhóm (76 vết); tách vết dài (tỉ lệ cạnh > 4, như EXP-034) / ngắn · thẳng / xoay.
- **Phụ:** phân bố `L`, `W` (trung vị, p25, p75) trên vết có box liên quan · bề ngang box Andy vs box máy (px) · số box liên quan / vết.
- **Kiểm "nếu thì" (mô tả, không chọn tham số, không áp vào Stage 1):** R @ 0,5 khi **nới bề ngang** mọi box A thêm `×1,5` và `×2` quanh tâm · khi **thay** box liên quan bằng hộp bao hợp (gộp lý tưởng — dùng box Andy để chọn nhóm, nên là **trần**, không phải luật dùng được). Chỉ để ước mỗi hướng gỡ được bao nhiêu vết.

### 3.4 Đọc (ghi trước — chỉ hướng, không phải cổng)
| Nhóm lớn nhất (trong các vết không `khop`, không `sot`) | Hướng đề xuất (Andy quyết, README riêng) |
|---|---|
| `hep` / `to` | **quy ước bề rộng / đệm** — box người rộng (hẹp) hơn máy một cách đều → (i) FID-014 ghi rõ bề rộng box hoặc (ii) detector học từ box người vẽ (Stage 2) |
| `chia_nho` | **luật gộp** (ALN-174) — nhưng EXP-030 cho thấy gộp hình học hiện tại không giúp → cần luật gộp mới, đo trên tập chưa xem |
| `ngan` | máy chỉ bắt **một đoạn** vết → detector / GPT; quy ước vết dài (Q1) |
| `lech` | detector |
Nếu không nhóm nào ≥ 40 % các vết lệch → báo "nhiều nguyên nhân", không chọn một hướng.

### 3.5 Hình
(1) Thanh 7 nhóm (dài / ngắn) · (2) chấm `L` × `W` (ô ranh 0,67 / 1,5) · (3) 12 ví dụ ảnh thật (2 mỗi nhóm lệch) — xanh = Andy, đỏ = box tốt nhất, cam = box liên quan khác.

### 3.6 Kiểm (E11)
| Ô | Điền |
|---|---|
| Đơn vị đếm | vết Andy vẽ (76) |
| Cách ghép | box liên quan theo tâm (2 chiều) + IoU box thẳng (`score.iou`) |
| Nguồn thước | Andy vẽ mù pilot T11 (task 49), crushed sửa ALN-176 (không đổi hình) |
| Gold đọc mấy lần | gold E3 **0** · Q4 **0** |
| Chọn trên thước | không chọn tham số; ngưỡng 0,67 / 1,5 / 4 ghi trước |
| Số trích | EXP-030 §5 · EXP-034 §4 |

### 3.7 Chi phí
0 USD · CPU ~1 phút · Andy ~5 phút xem hình ví dụ.

## 4. Cách chạy
`lk.py` (một bước): nạp nháp A + nhãn pilot → phân loại → số đo → `runs/ALN-EXP-036/ket_qua.json` + 3 hình `figs/` → README §5.

## 5. Kết quả
Chạy 2026-11-05 — `run_exp` COMPLETED `runs/ALN-EXP-036/run-20261105t193647z-a82680/` · [ket_qua.json](ket_qua.json) (bản đủ: `runs/ALN-EXP-036/ket_qua.json`). 0 USD, CPU vài giây. Nháp pilot 147 box (= EXP-030 A). Không đọc Q4 / gold E3.

### 5.1 Nhóm nguyên nhân (76 vết, xét theo thứ tự §3.2)
| Nhóm | Tất cả | Vết dài (tỉ lệ > 4, OBB) | Vết ngắn |
|---|---|---|---|
| `khop` (IoU ≥ 0,5) | **31** | 18 / 54 (33 %) | 13 / 22 (59 %) |
| `sot` (không box nào ghép tâm) | **13** | 10 | 3 |
| `chia_nho` | 5 | 5 | 0 |
| `hep` | 4 | 3 | 1 |
| **`ngan`** (máy chỉ bắt một đoạn) | **13** | **12** | 1 |
| `to` | 8 | 5 | 3 |
| `lech` | 2 | 1 | 1 |
Thẳng / xoay: `khop` 27 / 57 vết thẳng (47 %) · **4 / 19 vết xoay (21 %)**.

![nhóm + L × W](figs/f1_nhom_L_W.png)
*Trái: số vết theo nhóm, tách dài / ngắn. Phải: L (dọc) × W (ngang) của box máy tốt nhất so với box Andy; vạch chấm 0,67 / 1,5.*

![ví dụ](figs/f2_vi_du.jpg)
*2 vết đầu mỗi nhóm lệch (theo thứ tự id, không chọn). Xanh = Andy · đỏ = box máy tốt nhất · cam = box máy liên quan khác.*

### 5.2 Số phụ
- `L` (box máy / Andy, dọc trục) trung vị 0,98 (p25 0,63 · p75 1,12); trên vết **không khớp**: **0,65** (0,38–1,52). `W` trung vị 0,79; không khớp 0,62 (0,50–1,04).
- Bề ngang (px, trung vị): Andy 32,7 · máy 25,0.
- Số box máy liên quan / vết: 0 → 13 vết · 1 → 52 · 2 → 6 · ≥ 3 → 5.

### 5.3 "Nếu thì" (mô tả, không áp vào Stage 1)
| Thử | R @ 0,5 pilot |
|---|---|
| A (nháp thô) | 0,408 |
| Nới cạnh ngắn box máy × 1,5 | 0,395 |
| Nới × 2 | 0,211 |
| Gộp lý tưởng (trần — dùng box Andy để chọn nhóm) | 0,474 |

### 5.4 Đọc theo luật §3.4
32 vết lệch (không `khop`, không `sot`): nhóm lớn nhất **`ngan` 13 / 32 = 40,6 %** — vừa qua mức 40 % → hướng **"máy chỉ bắt một đoạn vết → detector / GPT; quy ước vết dài (Q1)"**. Sát ngưỡng: đọc kèm `sot` (13 vết, 10 vết dài) — cùng một hiện tượng (vết dài bị bắt thiếu hoặc không bắt).
**Kết luận theo luật ghi trước §3.4: ĐẠT** điều kiện "một nhóm ≥ 40 % vết lệch" (`ngan` 40,6 %) → chỉ một hướng (mô tả, không phải cổng).

### Giới hạn gold E3
Không đọc gold E3, không đọc Q4. Pilot đã xem / dùng chọn tham số nhiều lần (EXP-030) → số là **mô tả** trên 76 vết, một người vẽ; không suy ra tỉ lệ chung. `CUNG_VIDEO_KHAC_KHUNG`: không áp dụng (chỉ một thước).

## 6. Đánh giá, bài học
**Kết luận:**
1. **Vấn đề nằm ở vết dài:** 54 / 76 vết pilot là vết dài; chỉ 33 % khớp (vết ngắn 59 %). Vết dài không khớp chủ yếu vì máy **bắt thiếu chiều dài** (`ngan` 12) hoặc **không bắt** (`sot` 10); chia nhỏ (5) và lệch bề ngang (`hep` 3 · `to` 5) là phụ.
2. **Bề ngang không phải nguyên nhân chính:** nới box máy chỉ làm R giảm (× 1,5 → 0,395 · × 2 → 0,211). → **Đính chính giả thuyết V3 ở EXP-030 §6 ý 3** ("box Andy rộng hơn vết nên box gọn bị phạt"): không đúng là nguyên nhân chính; SAM / co / loang thua A vì làm **ngắn / vỡ** box hơn là vì hẹp.
3. **Gộp tốt nhất có thể chỉ thêm ~5 vết** (trần 0,474 so với 0,408) — luật gộp không phải đòn bẩy lớn.
4. **Box xoay của Andy khớp kém** (21 % so với 47 % vết thẳng) — phù hợp QĐ 142 / FID-014 Q2 (chỉ xoay khi xiên rõ).
5. **Hướng đề xuất (Andy quyết, README riêng):** tăng **khả năng bắt trọn vết dài** — (i) RF-DETR học từ box người vẽ LineVue theo quy ước Q1 (1 box / vùng vết liền), tức hướng Stage 2 (ALN-178 / FID-009 phần sau); (ii) GPT prompt yêu cầu "một box trùm cả vết dài" (đo trên tập chưa xem). Không đầu tư thêm vào hậu xử lý box (EXP-030).

**Bài học:**
- Mô tả trên pilot đã xem (76 vết, 1 người vẽ) — không phải số xác nhận. Nhóm lớn nhất 40,6 % sát ngưỡng 40 % ghi trước.
- Bài học: giả thuyết giải thích (EXP-030 §6) nên gắn nhãn V3 và **kiểm ngay bằng phép "nếu thì" rẻ** — ở đây nới bề ngang bác bỏ nó trong vài giây.
- Claude đề xuất (a) mà chưa đối chiếu EXP-034 (đã đo một phần trên Q4) → thu hẹp README; lần sau tra EXP cùng câu hỏi trước khi đề xuất.

## 8. Câu hỏi cho Andy
1. Duyệt README v0.1 để chạy (0 USD, CPU, chỉ pilot) — **Duyệt**.
2. Ngưỡng `L` / `W` 0,67 / 1,5 (lệch ≥ 1,5 lần mới tính) — **Giữ**.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-05 | Chạy (QĐ 147): §5 kết quả + 2 hình · §6: vết dài bị bắt thiếu (`ngan` 12 / `sot` 10); nới bề ngang hại → đính chính EXP-030 §6 ý 3; gộp trần +5 vết |
| v0.1 APPROVED | 2026-11-05 | **QĐ 147** — Andy "duyệt …EXP-036…/README.md" ([nguồn](../../docs/records/source/20261105_andy_aln_qd147_duyet_exp036.md)); §8 theo khuyến nghị |
| v0.1 DRAFT | 2026-11-05 | Bản đầu — Andy "làm (a)" sau EXP-030 b2 |
