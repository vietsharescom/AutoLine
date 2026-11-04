# ALN-EXP-032 — Báo cáo thử nghiệm: tăng precision nháp — audit · lọc thuật toán · bộ xác minh · xác nhận trên lô mới
Phiên bản: v1.0 | Ngày: 2026-11-04 | Người viết: Claude AutoLine | Người đọc: Andy Phan
Kế hoạch: [README EXP-032](README.md) v1.0 DONE · QĐ 121–127 · Thước: FID-000 v0.8 (số chính IoU 0,5)
Trạng thái: **xong 4 bước**. Mục 1–4d là **`CV-pilot` khám phá** trên 23 ảnh pilot; **mục 4e là số xác nhận một lượt** trên lô Q4 30 ảnh mới (`deployment-shift unverified`).

## Kết luận một dòng
Trên ảnh mới, cấu hình khoá **bớt ~29 % box người phải xoá mà không mất thêm vết**, nhưng precision gần như không đổi; cái giúp là **top 7** — "GPT lặp 3 lượt" không lặp lại. Phát hiện lớn nhất: **thước IoU 0,5 lệch mạnh theo cách vẽ box vết dài** → cần chốt quy ước vẽ (FID-014) trước khi đo tiếp.

## 0. Tóm tắt một trang
| Câu hỏi | Trả lời (V0, 23 ảnh, khám phá) |
|---|---|
| Box sai đến từ đâu? | 142 box sai: **38 % nằm trên vết thật** (nhiều đoạn cho 1 vết / lệch hình) · 12 box GPT trên ảnh không vết · **71 box trên thân cáp** (kết cấu sợi, mép, bóng) · 20 box có thể là vết thật chưa vẽ |
| Thuật toán rẻ nào giúp? | **top 7 + chỉ giữ box GPT lặp ≥ 2 / 3 lượt**: box phải xoá **88 → 48 (−45 %)**, P 0,18 → **0,25**, R giữ 0,42 (seed 1: −36 %, mất 1 vết). Giá: 3 lượt GPT / ảnh |
| Không giúp | IoMin 0,3 / 0,4 · cổng ảnh mềm · đồng ý cục bộ (luật khoá trước) · chỉ giữ tầng "chắc" (mất nửa số vết) |
| Bộ xác minh model? | **Chưa dùng được**: DINOv2 AUROC 0,66–0,71, Qwen 2B 0,59; bỏ không mất vết chỉ 11 / 70 box sai |
| Lô quyết định | `old_old_defect_folder` 39 ảnh — **0 gần trùng** với kho; chờ Andy vẽ mù |

## 1. Mục đích
Nháp tốt nhất hiện có (gộp U2 = GPT v2.3 + RF-DETR Hydro 1) tìm được nhiều vết nhưng **~3 / 4 box là sai** → người kiểm phải xoá nhiều. QĐ 119 lấy **công người kiểm / ảnh** làm thước. EXP-032 trả lời: box sai đến từ đâu, và **cách rẻ nào bớt được box sai mà không mất vết**.

## 2. Dữ liệu và cách làm
- **Ảnh:** 23 ảnh pilot LineVue (25 − P17 / P19 cùng cụm khung với gold E3), **76 vết** Andy vẽ mù (nhãn b3) + vùng bất định. **Không đọc gold E3.**
- **Nháp:** GPT v2.3 (đã chạy ở E1) + RF-DETR Hydro 1 lớp **dự đoán kiểm chéo** (ảnh chấm không nằm trong train của lượt đó; seed 0 và seed 1) → điểm làm việc EXP-027 (cổng ảnh 0,3 · IoMin 0,5 · top 10) → gộp U2.
- **Chấm:** ghép 1–1 ở **IoU 0,5** (số chính, FID-000). Box sai chia: **trùng** (trên vết đã có box khớp → xoá) · **lệch hình** (trên vết chưa khớp, IoU < 0,5 → kéo sửa) · **ảnh không vết** · **ngoài sợi cáp** · còn lại xem bằng mắt (**mù nguồn** — không biết box của GPT hay RF-DETR).
- **Chi phí:** 0 USD · CPU · 5 lượt `run_exp` (`run-20261104t043816z-a2666e` → `…044756z-a0be0b`).

## 3. Bước 1 — box sai của nháp đến từ đâu
**Kết quả:** 179 box nháp trên 23 ảnh (7,8 box / ảnh) · **32 đúng** · P @ 0,5 = **0,184** · R @ 0,5 = **0,421** (32 / 76 vết) — khớp thước EXP-027.

![Box nháp U2 theo nhóm và nguồn](figs/audit_nguyen_nhan.png)

| Nhóm | GPT | RF-DETR | Tổng | Người duyệt |
|---|---|---|---|---|
| đúng | 19 | 13 | **32** | giữ |
| trùng trên vết đã khớp | 19 | 6 | **25** | xoá (nhanh — đúng chỗ vết) |
| lệch hình | 19 | 10 | **29** | kéo sửa |
| ảnh không vết | 12 | 0 | 12 | xoá |
| ngoài sợi cáp | 0 | 5 | 5 | xoá |
| trên thân cáp (kết cấu sợi 20 · nền 17 · bóng 10 · đường tối 6 · khác 18) | 27 | 44 | **71** | xoá |
| trong vùng bất định (không tính) | 3 | 2 | 5 | — |

**Ảnh thật — mọi box nháp tô màu theo nhóm** (xanh lá mảnh = vết Andy vẽ):

![3 ảnh pilot với box nháp theo nhóm](figs/vi_du_anh_nguyen.png)

**Ví dụ từng nhóm** (đỏ = box nháp · xanh lá = vết Andy · vàng = bất định):

![Ví dụ từng nhóm box](figs/vi_du_nhom_box.png)

**Nhận định bước 1:**
1. **54 / 142 box sai (38 %) nằm trên vết thật** (trùng + lệch hình), GPT chiếm 38. Ảnh P06 cho thấy rõ: Andy vẽ **một box dài** cho vết xước dài, còn nháp vẽ **nhiều đoạn** → các đoạn bị tính "trùng" / "lệch hình". Đây một phần là **khác quy ước vẽ**, không hẳn là model sai.
2. **12 box trên ảnh không vết đều của GPT** (RF-DETR có cổng ảnh).
3. **71 box trên thân cáp** (kết cấu / khe sợi, mép thân cáp, bóng sáng) — loại "model chưa biết", đúng chỗ mà bộ xác minh (bước 3) nhắm tới.
4. **20 box có dấu nhỏ** (chấm lõm, xước nhẹ, bám) — có thể là vết thật Andy chưa vẽ; nếu đúng thì P thật cao hơn số đếm. **Cần Andy phân xử** ([phiếu kiểm](audit_andy_kiem.md)).
5. **Tầng "chắc"** (box GPT và RF-DETR cùng thấy): 57 box, chỉ 12 đúng (P 0,21) — hai nguồn đồng ý **không** đáng tin hơn.

## 4. Bước 2 — lọc bằng thuật toán (không train, không tiền)

![P ↔ R các cấu hình lọc, 2 seed](figs/loc_pr.png)

| Cấu hình | seed 0: P @ 0,5 · R @ 0,5 · box / ảnh · box phải xoá · vết mất | seed 1: P · R · box phải xoá · vết mất |
|---|---|---|
| **U2 gốc** | 0,184 · 0,421 · 7,8 · 88 · 44 | 0,146 · 0,382 · 105 · 47 |
| lọc mask sợi k = 8 px | 0,189 · 0,421 · 7,6 · **83** · 44 | 0,151 · 0,382 · **98** · 47 |
| IoMin 0,4 | 0,177 · 0,408 · 7,8 · 88 · 45 | 0,141 · 0,368 · 107 · 48 |
| **top 7** | **0,217** · 0,408 · **6,4** · **61** · 45 | **0,168** · 0,355 · **77** · 49 |
| mask k = 8 + IoMin 0,4 + top 7 | 0,208 · 0,395 · 6,4 · 62 · 46 | 0,164 · 0,342 · 76 · 50 |
| chỉ giữ tầng "chắc" | 0,218 · **0,158** · 2,5 · 15 · **64** | 0,262 · 0,224 · 18 · 59 |
(KTC 95 % theo lượt quay, seed 0: U2 P 0,12–0,23 · R 0,30–0,53; top 7 P 0,14–0,28 · R 0,30–0,50 — các cấu hình **chồng KTC** nhau.)

**Nhận định bước 2:**
1. **Top 7 là phép duy nhất bớt rõ công xoá:** −27 / −28 box phải xoá ở 2 seed, đổi lại mất 1 / 2 vết; P chỉ +0,02–0,03.
2. **Lọc mask sợi k = 8:** −5 / −7 box, **0 vết mất** — an toàn nhưng lợi nhỏ (chỉ 5 box ngoài sợi cáp).
3. **IoMin 0,3 / 0,4 kém hơn gốc** ở cả 2 seed — box thừa trên vết là từng đoạn không chồng nhau, IoMin không gom được.
4. **Chỉ giữ tầng "chắc" mất quá nhiều vết** (R 0,42 → 0,16) → chỉ dùng làm cờ ưu tiên, không xoá.
5. **Chỉ một lượt GPT: thuật toán rẻ bớt được ~30 % box phải xoá, P vẫn ~0,2.**

### 4b. Thêm 2 lượt GPT (QĐ 124, 46 lượt, 0,396 USD)
| Cấu hình | seed 0: P · R · box / ảnh · box phải xoá · vết mất | seed 1: P · R · box phải xoá · vết mất |
|---|---|---|
| U2 gốc | 0,184 · 0,421 · 7,8 · 88 · 44 | 0,146 · 0,382 · 105 · 47 |
| (d) cổng ảnh mềm | 0,188 · 0,421 · 7,6 · 84 · 44 | 0,149 · 0,382 · 101 · 47 |
| (f) đồng ý cục bộ | 0,187 · 0,421 · 7,7 · 85 · 44 | 0,147 · 0,382 · 103 · 47 |
| (f') chỉ giữ box GPT lặp ≥ 2 / 3 | 0,206 · **0,434** · 7,2 · 75 · **43** | 0,160 · 0,395 · 95 · 46 |
| **(c + f') top 7 · GPT lặp ≥ 2 / 3** | **0,250** · **0,421** · **5,7** · **48** · 44 | **0,189** · 0,368 · **67** · 48 |
(KTC 95 % seed 0 của c + f': P 0,17–0,32 · R 0,30–0,53 — chồng KTC với U2 gốc.)
**Nhận định:** luật (d) / (f) khoá trước gần như không tác dụng; nhưng **độ lặp của GPT qua 3 lượt là tín hiệu tin cậy thật** — box GPT chỉ xuất hiện 1 / 3 lượt phần lớn là box sai. Ghép với top 7 cho cấu hình tốt nhất: **gần một nửa số box phải xoá biến mất, không mất vết** (seed 0). Đây là cấu hình chọn **sau khi xem số** → phải xác nhận ở bước 4.

## 4c. Bước 3 — bộ xác minh "có vết không" (GPU, 0 USD; nhãn âm = nhãn mắt Claude, chưa Andy kiểm)

![Bộ xác minh: bỏ box sai đổi lấy mất box đúng](figs/xacminh_duong.png)

| Bộ xác minh | AUROC | box sai bỏ được khi mất 0 / ≤ 2 / ≤ 4 box đúng |
|---|---|---|
| DINOv2-small + logistic, học box máy | 0,664 | 1 / 10 / 10 |
| DINOv2-small + logistic, dương = box người vẽ | **0,714** | **11** / 13 / 29 |
| Qwen3-VL 2B hỏi có / không | 0,585 | 0 / 5 / 5 |
(156 box máy: 86 trên vết · 70 không vết; kiểm chéo bỏ-một-lượt-quay.)
**Nhận định:** **chưa dùng được.** Nhóm khó nhất (bóng, kết cấu sợi, nền thân cáp — AUROC 0,58–0,67) lại là nhóm box sai lớn nhất. Qwen 2B gần như đoán mò. Nguyên nhân chính: chỉ 70 mẫu âm trên 23 ảnh. Hướng tiếp (D13 P3): lấy **box người xoá ở Stage 1** làm mẫu âm thật rồi đo lại.

## 4d. Lô quyết định (bước 4)
`old_old_defect_folder` 39 ảnh — dHash 256 bit: khoảng cách nhỏ nhất tới 2.202 ảnh còn lại của kho là **62** (trung vị 77) → **không ảnh nào gần trùng** với kho / pilot / E2 / E3. Trong lô có 4 cặp gần trùng nhau → gom thành cụm khi chấm. **⚠ CA-030 (sau khi Andy "ok"):** nguồn này **đang cách ly** trong `gold_registry.yaml` — 39 / 39 ảnh là **PNG đuôi .jpg**, cỡ lẻ ~1.670 × 935 (ảnh camera: JPEG 1.920 × 1.080), toàn ảnh lỗi, nguồn chưa rõ → **chưa tạo task**, chờ Andy chọn lại lô.

## 4e. Bước 4 — xác nhận MỘT lượt trên lô mới Q4 (30 ảnh kho chưa xem, Andy vẽ mù; GPT 90 lượt 0,732 USD)
| Cấu hình (TB 3 seed) | P @ 0,5 | R @ 0,5 | R tâm | box / ảnh | box phải xoá | vết mất |
|---|---|---|---|---|---|---|
| **U2 gốc** | 0,049 | 0,170 | 0,818 | 6,4 | 81,0 | 45,7 |
| chỉ top 7 | 0,059 | 0,170 | 0,782 | 5,3 | 63,3 | 45,7 |
| chỉ GPT lặp ≥ 2 / 3 | 0,049 | 0,164 | 0,812 | 6,2 | 79,0 | 46,0 |
| **cấu hình khoá** (top 7 · GPT lặp · mask k = 8) | **0,060** | 0,164 | 0,776 | **5,0** | **57,7** | 46,0 |
(KTC 95 % theo lượt quay chồng hoàn toàn giữa U2 và cấu hình khoá.)

**Vì sao R @ 0,5 trên Q4 thấp (0,17) mà R tâm cao (0,82)?** Andy vẽ box ở Q4 **dài hơn hẳn**:

![Cỡ box Andy vẽ theo lô](figs/q4_co_box.png)

![Q4: box Andy dài trùm đoạn sợi (xanh lá) — nháp trúng chỗ nhưng chia đoạn (cam)](figs/q4_vi_du.png)

**Nhận định bước 4:**
1. Cấu hình khoá **bớt ~29 % box phải xoá** (cả 3 seed cùng chiều), box / ảnh 6,4 → 5,0, **không mất thêm vết đáng kể**; P chỉ +0,011 → theo luật ghi trước là **KHÔNG GIÚP theo P**, **giúp vừa theo công xoá**.
2. Lợi đến từ **top 7**; **GPT lặp ≥ 2 / 3 không lặp lại** trên ảnh mới → bỏ 3 lượt GPT (đỡ ×3 tiền).
3. **Quy ước vẽ** là biến ẩn lớn nhất: cùng một nháp, lô vẽ box dài cho R @ 0,5 thấp gấp đôi lô vẽ box ngắn.

## 5. Giới hạn
- 23 ảnh / 76 vết / 15 lượt quay; cấu hình chọn **sau khi xem** trên chính tập này (QĐ 123) → số **lạc quan**; xác nhận ở bước 4 trên lô video chưa dùng.
- Nhãn nhóm "trên thân cáp" do **Claude** gán bằng mắt (mù nguồn), **Andy chưa kiểm**.
- Pilot chỉ có 4 lớp (crushed · long scratch · deposit · welded 1 vết); không nói gì về broken / bent / spaced.
- Dự đoán RF-DETR là **kiểm chéo** (model 4 / 5 pilot) — model thật học cả 23 ảnh có thể khác.

## 6. Đề xuất — Andy quyết
| # | Việc | Ghi chú |
|---|---|---|
| 1 | **Chốt quy ước vẽ vết dài** trong FID-014 (một box dài trùm đoạn sợi **hay** nhiều box theo đoạn vết thấy rõ) — **P0** | không chốt thì số IoU 0,5 không so được giữa các lô; cân nhắc thêm thước theo **phủ vết** (tỉ lệ vết được box nháp phủ) cạnh IoU 0,5 |
| 2 | Nháp Stage 1 = **U2 + top 7 + mask k = 8, GPT 1 lượt** | bỏ "GPT 3 lượt" (không lặp lại trên ảnh mới) |
| 3 | Bộ xác minh: đo lại khi Stage 1 có box người xoá (D13 P3) | 70 mẫu âm quá ít |
| 4 | Kiểm phiếu [audit_andy_kiem.md](audit_andy_kiem.md) (20 mã "nghi vết thật") | đổi số bước 1 / 3 |
| 5 | Lô Q4 sau khi chấm: cho vào nhãn Stage 1 / train hay giữ làm thước | QĐ 126 câu 4 |
