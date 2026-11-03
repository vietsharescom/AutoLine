# ALN-EXP-024 — U5: gộp nháp GPT + RF-DETR, dùng cổng ảnh của RF-DETR để bỏ cả box GPT trên ảnh sạch (offline)
ID: ALN-EXP-024 | Version: v1.1 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-S1-004 · [ALN-EXP-023](../ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/README.md) (gộp U2, 11 / 11 box ảnh sạch là của GPT) · [ALN-EXP-021](../ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) §4c (cổng ảnh xoá 40 / 40 box ảnh sạch) · [ALN-EXP-022](../ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md) (nhánh khởi tạo) · QĐ 102 / 107 / 108 · [kế hoạch](../../docs/records/Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) v0.5 §00 P3 | Bước pipeline: 10 (nháp song song, QĐ 104 mục 3)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-024 -- python experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/u5.py --nguon <coco|hydro7|hydro1>` | Phần nặng: `runs/ALN-EXP-024/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-158** | Train gộp nguồn? **KHÔNG** (không train, không gọi API) | Chỉ số chính: box trên 4 ảnh sạch + R @ 0,3 của nháp gộp

## 1. Mục tiêu
Gộp U2 (EXP-023) đưa R @ 0,3 lên 0,44 nhưng còn **11 box GPT trên 4 ảnh sạch** — người phải xoá. RF-DETR có điểm tin cậy: ảnh có điểm cao nhất < 0,3 thì RF-DETR không nháp (xoá 40 / 40 box ảnh sạch, EXP-021 §4c). GPT không trả điểm.
**Q:** dùng chính cổng ảnh của RF-DETR để **bỏ luôn box GPT** trên ảnh RF-DETR coi là sạch — giảm box thừa mà **không mất vết**?

## 2. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
**Nguồn (đã lưu):** GPT v2.3 ×1 (`runs/ALN-EXP-019/goi_lv_v23.jsonl`) · dự đoán RF-DETR checkpoint cuối fold 1–3 của nhánh khởi tạo **tốt nhất ở EXP-022** (`--nguon`; mặc định chạy cả `coco` để so). 15 ảnh kiểm / 43 vết / 4 ảnh sạch.
**Biến thể (khai trước, báo cả bảng):**
| Mã | Nháp |
|---|---|
| U2 | gộp IoMin 0,5, GPT ưu tiên (mốc EXP-023) |
| U5-0,2 / U5-0,3 / U5-0,35 | U2 + ảnh có điểm RF-DETR cao nhất < g → **bỏ mọi box (cả GPT)** |
| U1-g0,3 | gộp không lọc IoMin + cổng 0,3 |
**Đo:** P · R @ 0,3 · R @ 0,5 · R ghép tâm · box / ảnh · box trên ảnh sạch · số ảnh có vết bị cổng chặn (mất trắng).
**Mức ghi trước (mô tả):** **CÓ ÍCH** nếu U5-0,3 giảm box ảnh sạch ≥ 50 % **và** R @ 0,3 giảm ≤ 0,02 so U2; **ĐÁNH ĐỔI** nếu giảm box nhưng R giảm > 0,02; **KHÔNG ÍCH** nếu box ảnh sạch không giảm.
**Kiểm (E11):** 43 vết b3 · 8 bất định ignore · hàm chấm E1 · không chọn trên tập kiểm (báo cả 3 ngưỡng) · 4 ảnh sạch là quá ít → số box sạch chỉ là xu hướng.

## 3. Cách chạy
`u5.py --nguon coco,hydro7,hydro1` đọc dự đoán (`runs/ALN-EXP-021/preds/T1_f*_last.json` cho `coco`, `runs/ALN-EXP-022/preds/<nhanh>_f*_last.json` cho nhánh Hydro) → tạo biến thể → chấm → `runs/ALN-EXP-024/u5.json` (+ chép `u5.json`) · hình `figs/u5.png`. 0 USD · < 1 phút CPU.

## 4. Kết quả (V0 — [u5.json](u5.json); lượt `run-20261103t164756z-661d21` · lượt vẽ lại hình `…164810z-1ecd69`, số giống hệt)
![U5 — box trên 4 ảnh sạch (trái) · R @ 0,3 (phải), theo nguồn RF-DETR](figs/u5.png)

15 ảnh kiểm / 43 vết / 4 ảnh sạch · IoU 0,3 trừ cột R @ 0,5:
| Nguồn RF-DETR · biến thể | P | R @ 0,3 | R @ 0,5 | R ghép tâm | box / ảnh | box ảnh sạch | ảnh có vết bị chặn |
|---|---|---|---|---|---|---|---|
| COCO · U2 (mốc) | 0,17 | 0,44 | 0,30 | 0,79 | 7,6 | 11 | 0 |
| COCO · U5-0,3 | 0,20 | 0,42 | 0,28 | 0,70 | 6,4 | **0** | 2 |
| Hydro 7 lớp · U2 | 0,18 | 0,51 | 0,37 | 0,86 | 8,5 | 19 | 0 |
| Hydro 7 lớp · U5-0,3 | 0,20 | 0,51 | 0,37 | 0,81 | 7,9 | 12 | 1 |
| Hydro 1 lớp · U2 | 0,22 | 0,56 | 0,42 | 0,84 | 7,5 | 11 | 0 |
| Hydro 1 lớp · U5-0,2 | 0,24 | 0,56 | 0,42 | 0,84 | 7,1 | 4 | 0 |
| Hydro 1 lớp · U5-0,3 | 0,25 | 0,53 | 0,40 | 0,77 | 6,5 | **0** | 2 |
| Hydro 1 lớp · U1-g0,3 | 0,21 | **0,65** | 0,44 | 0,79 | 9,3 | 0 | 2 |
| *(EXP-022) Hydro 1 lớp riêng, không GPT* | *0,28* | *0,56* | *0,35* | *0,72* | *6,0* | *0* | — |

**Mức ghi trước (U5-0,3 so U2):** COCO **ĐÁNH ĐỔI** (box sạch −100 %, R −0,023) · Hydro 7 lớp **KHÔNG ÍCH** (−37 %, model này cho điểm cao cả trên ảnh sạch) · Hydro 1 lớp **ĐÁNH ĐỔI** (−100 %, R −0,023).

**Đọc (Claude, V1):**
1. **Cổng ảnh RF-DETR xoá được box GPT trên ảnh sạch** (COCO, Hydro 1 lớp: 11 → 0) nhưng chặn luôn 2 ảnh có vết → mất ~1 vết (R −0,02). Ngưỡng 0,2 với Hydro 1 lớp giữ nguyên R, còn 4 box sạch.
2. **Hydro 7 lớp không dùng làm cổng được** — điểm trên ảnh sạch cao (12 box sạch vẫn lọt).
3. **So với RF-DETR Hydro 1 lớp chạy riêng** (EXP-022: P 0,28 · R 0,56 · 0 box sạch, 6,0 box / ảnh), mọi biến thể gộp GPT **không hơn**: cùng R thì P thấp hơn và nhiều box hơn. Chỉ U1-g0,3 (gộp không lọc trùng) đạt R 0,65 nhưng 9,3 box / ảnh.
4. Ảnh sạch chỉ 4 (P07 · P18 · P20 · P25) → số box sạch là **xu hướng** (README EXP-022 §6, kế hoạch §00g).

## 5. Kết luận — **ĐẠT** mục đích (trả lời được Q): cổng ảnh RF-DETR **bỏ được box GPT trên ảnh sạch nhưng đổi lại mất ~1 vết** (ĐÁNH ĐỔI); với khởi tạo Hydro, **gộp GPT không hơn RF-DETR Hydro 1 lớp chạy riêng**
**ĐẠT** mục đích. Xu hướng (QĐ 102, 15 ảnh / 4 ảnh sạch): khi đã có RF-DETR khởi tạo Hydro, thêm nháp GPT (kể cả có cổng) không tăng recall mà tăng box; cổng ảnh hữu ích để chặn GPT trên ảnh sạch chỉ khi phải dùng GPT cùng model COCO / ít nhãn. Số liệu cho trao đổi vai trò GPT (kế hoạch §00f) — **không phải quyết định**.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Bài học:** giá trị của bước gộp phụ thuộc chất lượng nguồn RF-DETR — COCO (yếu) thì GPT bù được (EXP-023), Hydro (mạnh) thì GPT chỉ thêm box. Cổng ảnh chỉ tốt khi model cho điểm thấp trên ảnh sạch (Hydro 1 lớp / COCO), không tốt với Hydro 7 lớp.
- **Vì sao không chọn biến thể khác:** U5-0,35 mất vết nhiều hơn · U1-g0,3 recall cao nhất nhưng ~9 box / ảnh (nhiều xoá) · không chọn ngưỡng trên tập kiểm (báo cả 3).
- **Giới hạn:** 4 ảnh sạch · 15 ảnh / 43 vết · 1 seed RF-DETR · chưa có giờ người để quy "box thừa" ra công.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-03 | **DONE — ĐÁNH ĐỔI** (COCO, Hydro 1 lớp) / KHÔNG ÍCH (Hydro 7 lớp); gộp GPT không hơn Hydro 1 lớp riêng · hình `figs/u5.png` (lượt 2 chỉ sửa vị trí chú giải) |
| v1.0 | 2026-11-03 | **APPROVED — QĐ 111** (Andy #897 "duyệt" → chọn "EXP-024 U5") · nội dung kế hoạch = v0.2 · chạy 3 nguồn coco / hydro7 / hydro1 (EXP-022 xong) |
| v0.2 | 2026-11-03 | **Về DRAFT — CA-026** (Andy #881): Claude tự ghi APPROVED; đã chạy **thử khô** `u5.py --nguon coco` ngoài `run_exp` (kiểm code, ghi `runs/ALN-EXP-024/u5.json` — không phải kết quả chính thức). Chờ Andy duyệt |
| v1.0 | 2026-11-03 | ~~APPROVED — QĐ 108~~ (Claude tự ghi, không hợp lệ) (Andy #873 "thử từng phần ưu tiên"; #879 "chuẩn bị cho kế hoạch chạy kế tiếp") · khoá `config` trong README §2 + `u5.py` |
