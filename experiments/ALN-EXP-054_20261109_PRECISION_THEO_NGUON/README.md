# ALN-EXP-054 — Tăng precision theo nguồn box (offline): ngưỡng RF theo box chọn trên OOF pilot · phân tích GPT / RF · xác nhận Q4 + `_09` theo điểm
ID: ALN-EXP-054 | Version: v1.0 | Status: DONE (QĐ 205 — ngưỡng box 0,10 CHƯA ĐỦ BẰNG CHỨNG; GPT độc quyền 71 % không trúng; U2 loại 52 box RF trùng vết) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 154 / 201 / 204 / 205 ([nguồn](../../docs/records/source/20261109_andy_aln_qd205_exp054_precision_theo_nguon.md)) · [EXP-053](../ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/README.md) · [EXP-021](../ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) (OOF 5-fold theo video) · [ALN-RPT-025](../../docs/records/reports/ALN-RPT-025_20261106_NGHIEM_THU_09/README.md) (nghiệm thu `_09` 17 / 23) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-054 -- python experiments/ALN-EXP-054_20261109_PRECISION_THEO_NGUON/pn.py --buoc tat_ca` | Phần nặng: không
Dự án: AutoLine (project_id: autoline) | Train? **KHÔNG** · CPU · 0 USD · **không gọi GPT** (box GPT đọc tệp đã lưu) | Chỉ số chính: **thao tác người / ảnh**; ràng buộc R tâm / R@0,3; P@0,3 phải tăng
Stage: 0
Backlog: **ALN-199** (cải tiến hậu xử lý)

## 1. Mục tiêu
Precision pipeline hiện hành thấp (P@0,3 = 0,16 trên Q4). EXP-053 cho thấy cổng theo ảnh + top-7 là nguồn rác chính và nhánh GPT nhiều box không khớp. Câu hỏi: **lọc box RF theo điểm** (chọn ngưỡng **không** dùng Q4) có giảm thao tác + tăng precision mà giữ recall không; box rác đến từ nguồn nào?

## 2. Kế hoạch (khoá trước — QĐ 205)
- **054A:** khoá cấu hình (`stage1_nhap.yaml` sha) · kiểm OOF pilot (EXP-022 / 026, 2 seed) **tách theo video** (mỗi video 1 fold, mỗi ảnh 1 lần) · tái lập B0. Không hợp lệ → dừng chọn ngưỡng.
- **054B:** trên **OOF pilot** (23 ảnh, 15 video, 2 seed), B0 vs lọc RF theo box ∈ {0,05 · 0,10 · 0,15 · 0,20 · 0,25 · 0,30 · 0,40}; giữ GPT, cổng ảnh 0,3, IoMin, top-7, U2, mask, gộp dài. Báo P / R / F1 @0,3, P / R @0,5, R tâm, TP / FP / FN, box / thao tác / xoá / vẽ thêm — **2 thước** (cũ · cũ + audit).
  **Luật chọn (khoá):** trong các ngưỡng có R tâm và R@0,3 giảm ≤ 0,02 so B0 **và** P@0,3 tăng → ngưỡng có thao tác / ảnh thấp nhất. **Xếp loại:** ĐẠT = đạt luật **và** KTC 95 % bootstrap video của chênh thao tác < 0 ở mọi seed · CHƯA ĐỦ BẰNG CHỨNG = đạt luật nhưng KTC chứa 0 · KHÔNG ĐẠT = không ngưỡng nào qua luật.
- **054C:** ở B0 trên OOF pilot: box cuối theo **nguồn** (GPT / RF) × **có / không nguồn kia hỗ trợ** (IoU ≥ 0,1 với box nguồn kia; RF ≥ 0,1) × trúng IoU / trúng tâm / không trúng (thước + audit). **Danh sách audit** (`danh_sach_audit.json`): FP theo nhóm · RF đúng bị U2 loại · 4 box máy lệch quy ước (EXP-053). **Không sửa nhãn, không giao Andy.**
- **054D (chỉ khi 054B chọn được ngưỡng):** Q4 30 ảnh × 3 seed, B0 vs ngưỡng đã khoá — chạy **một lần**, không chỉnh theo Q4; **Q4 đã bị xem ở EXP-053** → xác nhận định hướng. `_09`: **đánh giá theo điểm** bằng `cham_diem` khoá (trúng = điểm lỗi trong ≥ 1 box · thừa = box không chứa điểm nào) trên dự đoán đã lưu của lượt QĐ 156 (seed 0) — **không** báo P / R IoU; ghi sổ đọc `so_doc_09.jsonl`. Tái lập kiểm: B0 phải ra 17 / 23 · 65 box như QĐ 156.
- **Giới hạn:** OOF pilot = 5 model cùng công thức train theo fold (đại diện `p23`, không phải chính `p23`) · thước cũ thiếu ~22–30 % vết · Q4 không mù · `_09` 10 ảnh / 23 điểm. Không đổi cấu hình vận hành.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test: `tests/test_precision_nguon.py` (luật chọn ngưỡng · nguồn box · xếp loại 3 mức).

## 4. Kết quả — run `115643z-d7b221` (V0, `ket_qua.json` · `danh_sach_audit.json`); CPU, 0 USD, 0 lượt GPT
2 lượt trước FAILED do lỗi code (`115557z` — `t["box"]` là list · `115631z` — `cham_diem_09` là dict), sửa rồi chạy lại; không có số từ 2 lượt đó.
### 4.1 (054A) Kiểm hợp lệ
- OOF pilot **hợp lệ**: 2 seed × 15 video, mỗi video đúng 1 fold, mỗi ảnh đúng 1 lần.
- Tái lập `_09`: B0 bản dựng lại **trúng 17 / 23 = khớp** QĐ 156, nhưng **59 box / 40 thừa** so bản gốc **65 / 46** → **không tái lập trọn số box** (khác bản gốc 6 box — nghi ở bước gộp vết dài / cách đọc GPT của `stage1_lo.nhap`, chưa truy). So sánh B0 ↔ ngưỡng trên `_09` vẫn cùng một bản dựng nên so được với nhau, nhưng **không so với số 65 / 46 gốc**.
### 4.2 (054B) Ngưỡng RF theo box — OOF pilot (23 ảnh, 2 seed)
| Thước cũ | Thao tác / ảnh | P@0,3 | R@0,3 | F1 | P@0,5 / R@0,5 | R tâm | TP / FP / FN (tb 2 seed) |
|---|---|---|---|---|---|---|---|
| B0 | 4,63 | 0,328 | 0,546 | 0,409 | 0,222 / 0,368 | 0,737 | 41,5 / 89,0 / 34,5 |
| **box ≥ 0,10 (chọn)** | **4,50** | 0,333 | 0,533 | 0,410 | 0,226 / 0,362 | 0,724 | 40,5 / 85,0 / 35,5 |
| box ≥ 0,15 | 4,33 | 0,347 | 0,520 | 0,416 | 0,237 / 0,355 | 0,684 | 39,5 / 77,5 / 36,5 |
| box ≥ 0,20 | 4,11 | 0,359 | 0,493 | 0,416 | 0,244 / 0,336 | 0,651 | 37,5 / 69,5 / 38,5 |
| box ≥ 0,30 | 3,98 | 0,360 | 0,441 | 0,396 | 0,248 / 0,303 | 0,592 | 33,5 / 62,5 / 42,5 |
(thước + audit cùng chiều — `ket_qua.json`.) Luật khoá chọn **0,10** (0,15 trở lên làm R tâm giảm > 0,02). Δ thao tác 0,10 − B0 trung bình 2 seed −0,13; KTC 95 % video: seed 0 [−0,33; **0,00**] · seed 1 [−0,41; **+0,09**] → **CHƯA ĐỦ BẰNG CHỨNG**.
### 4.3 (054C) Box cuối B0 theo nguồn — OOF pilot, 2 seed cộng, thước + audit
| Nhóm | Số box | Trúng IoU | Chỉ trúng tâm | **Không trúng** |
|---|---|---|---|---|
| GPT có RF đỡ | 117 | 55 | 18 | 44 (38 %) |
| **GPT độc quyền** | 55 | 11 | 5 | **39 (71 %)** |
| RF độc quyền | 87 | 35 | 6 | 46 (53 %) |
| RF có GPT đỡ | 2 | 0 | 0 | 2 |
Danh sách audit (`danh_sach_audit.json`, **không sửa nhãn**): FP GPT có đỡ 44 · **FP GPT độc quyền 39** · FP RF độc quyền 46 · FP RF có đỡ 2 · **box RF trùng vết (IoU ≥ 0,3) bị U2 loại 52** · box máy lệch quy ước (EXP-053) 4.
![nguồn + quét](figs/exp054_nguon.png)
### 4.4 (054D) Xác nhận một lần — Q4 (đã bị xem ở EXP-053) + `_09` theo điểm
| Q4 30 ảnh × 3 seed | Thao tác / ảnh | P@0,3 | R@0,3 | R tâm | P@0,5 / R@0,5 |
|---|---|---|---|---|---|
| B0 (thước cũ) | 4,19 | 0,159 | 0,388 | 0,770 | 0,060 / 0,146 |
| box ≥ 0,10 (thước cũ) | **4,03** | **0,166** | 0,388 | 0,770 | 0,062 / 0,146 |
| B0 (thước + audit) | 4,06 | 0,197 | 0,432 | 0,776 | 0,097 / 0,213 |
| box ≥ 0,10 (thước + audit) | 3,92 | 0,202 | 0,426 | 0,771 | 0,098 / 0,208 |
Δ thao tác Q4 (thước cũ) theo seed: −0,07 [−0,19; 0,00] · −0,30 [−0,60; 0,00] · −0,10 [−0,29; 0,00] → luôn ≤ 0, cận trên đúng 0.
`_09` theo điểm (bản dựng lại, seed 0): B0 trúng 17 / 23 · 59 box · 40 thừa → box ≥ 0,10: **trúng 17 / 23 · 57 box · 38 thừa**. Đã ghi sổ đọc `so_doc_09.jsonl`.

## 5. Kết luận: **KHÔNG ĐẠT — CHƯA ĐỦ BẰNG CHỨNG** cho ngưỡng box; tìm ra **2 nguồn rác lớn** cho bước tiếp
**KHÔNG ĐẠT** — ngưỡng box chưa đủ bằng chứng để đổi cấu hình.
- **Ngưỡng RF theo box 0,10:** cải thiện nhỏ nhưng cùng chiều ở cả 3 nơi — pilot −0,13 thao tác / ảnh, Q4 −0,16, `_09` −2 box thừa; precision +0,005–0,007; recall giữ (Q4) hoặc giảm nhẹ 0,013 (pilot). KTC chạm 0 → **chưa đủ bằng chứng**; không đổi cấu hình vận hành. Lợi ích tối đa của riêng bước này nhỏ (~0,1–0,2 thao tác / ảnh).
- **Nguồn rác lớn nhất theo tỉ lệ: box GPT không có RF nào đỡ — 71 % không trúng** (39 / 55), nhưng vẫn giữ 16 lần trúng (11 IoU + 5 tâm) → ứng viên lọc có điều kiện (GPT ablation G2 / G3 của GPT).
- **U2 loại 52 box RF trùng vết** (2 seed) — một phần vết vẫn được box GPT đại diện, nhưng đây là chỗ mất hình học (khớp EXP-046A / F060).
- Precision pilot OOF (0,33) cao hơn Q4 (0,16) với cùng cấu hình — thước pilot do Andy vẽ đủ hơn thước Q4; nhắc lại: precision tuyệt đối phụ thuộc mạnh vào độ đủ của thước.

## 6. Đánh giá, bài học
- Bản dựng lại pipeline cho `_09` lệch 6 box so bản gốc → trước khi dùng `_09` làm nghiệm thu chính thức phải truy chỗ lệch (gộp vết dài / đọc GPT trong `stage1_lo.nhap`).
- Ngưỡng RF đơn lẻ không phải đòn bẩy lớn; cần đánh vào **GPT độc quyền** và **luật U2** — mỗi cái một EXP riêng, đo theo nguồn như 054C.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | Run `115643z-d7b221` (sau 2 lượt lỗi code): OOF hợp lệ · ngưỡng 0,10 cải thiện nhỏ cùng chiều (pilot / Q4 / `_09`) nhưng KTC chạm 0 · nguồn rác: GPT độc quyền + U2 · `_09` dựng lại lệch 6 box |
| v0.1 APPROVED | 2026-11-09 | QĐ 205 — kế hoạch 054A–D |
