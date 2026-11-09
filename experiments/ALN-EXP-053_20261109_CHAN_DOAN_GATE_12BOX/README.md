# ALN-EXP-053 — Chẩn đoán offline vì sao model train lại kém `p23`: (A) gate / ngưỡng box + vết mất theo bước · (B) hình học 12 box máy Andy xác nhận
ID: ALN-EXP-053 | Version: v1.0 | Status: DONE (QĐ 204 — nghi phạm chính: hậu xử lý gate theo ảnh + top-7; 4 model ngang nhau khi lọc theo box) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 201 / 204 ([nguồn](../../docs/records/source/20261109_andy_aln_qd204_chan_doan_offline.md)) · GPT.md 09/11 (109 dòng, lưu ở CONS-063 phụ lục) · [EXP-049](../ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) / [050](../ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/README.md) / [051](../ALN-EXP-051_20261109_TRAIN_KHONG_L01/README.md) · [EXP-046](../ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) (truy vết) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-053 -- python experiments/ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/cd.py --buoc tat_ca` | Phần nặng: không (đọc dự đoán đã lưu)
Dự án: AutoLine (project_id: autoline) | Train? **KHÔNG** — không GPU, 0 USD | Chỉ số chính: thao tác / ảnh (pipeline B0) theo gate · vết còn biểu diễn sau từng bước
Stage: 0
Backlog: **ALN-199** (chẩn đoán)

## 1. Mục tiêu
Ba lượt train lại (EXP-049 / 050 / 051) đều kém `p23`. Trước khi train thêm (EXP-052 hoãn), trả lời bằng dữ liệu đã có: (A) **cơ chế gate / top-k** có phải nguồn rác chính, và vết mất ở **detector** hay ở **hậu xử lý**? (B) 12 box `vet_chua_ve` (box máy) có **khác quy ước** box Andy vẽ không?

**Phát hiện khi đọc code (V0, ghi trước khi chạy):** cấu hình `stage1_nhap.yaml` rf = gate 0,3 · IoMin 0,5 · **top-k 7**; dự đoán thô giữ box điểm ≥ 0,01. **Gate tính theo ẢNH** (`truy_vet_anh` dòng 95: ảnh có box RF điểm cao nhất < gate → bỏ hết RF ảnh đó, ngược lại giữ mọi box) → ảnh qua gate nhận **tới 7 box RF bất kể điểm**. Chẩn đoán EXP-049 §4 ("gate 0,3 làm nhiều box qua hơn") mô tả sai cơ chế — sửa ở EXP-049 khi có số.

## 2. Kế hoạch (khoá trước)
- **(A) Quét trên dự đoán đã lưu** (p23 · p33 · p33ak · p23ak × seed 0 / 1 / 2, Q4 30 ảnh, thước cũ), pipeline B0 và chỉ detector, giữ IoMin / top-k / U2 / mask / gộp dài:
  - **gate theo ảnh** ∈ {0,10 · 0,15 · 0,20 · 0,25 · 0,30 · 0,35 · 0,40 · 0,50};
  - **ngưỡng theo box** (biến thể chẩn đoán, pipeline hiện hành không có) ∈ {0,05 · 0,10 · 0,20 · 0,30 · 0,40}, gate giữ 0,3;
  - tỉ lệ ảnh qua gate 0,3 từng model;
  - **vết còn biểu diễn (IoU 0,3 · tâm) sau từng bước** ở cấu hình hiện hành: đầu vào thô → gate + IoMin + top-k → U2 → mask → cuối.
- **(B)** 12 box `vet_chua_ve` pilot vs 76 box Andy vẽ: cạnh ngắn / sợi · cạnh dài / sợi · dài / rộng; box ngoài khoảng p5–p95 của Andy → nhóm `can_xem`, còn lại `dung_quy_uoc`.
- **Dùng kết quả:** Q4 là tập chấm → quét **chỉ để chẩn đoán**, **không chọn gate / ngưỡng trên Q4**. Không đổi cấu hình vận hành, không sửa nhãn. Kết luận dạng "nghi phạm chính" + đề xuất bước tiếp (Andy quyết).

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test: `tests/test_chan_doan_gate.py` (lọc theo điểm · tỉ lệ qua gate theo ảnh · nhóm ngoài khoảng).

## 4. Kết quả — run `ALN-EXP-053` (V0, `ket_qua_gate.json` · `ket_qua_box12.json`); CPU, 0 USD
### 4.1 (A) Gate / ngưỡng box — Q4 30 ảnh, 55 vết, 3 seed, thước cũ, pipeline B0
**Tỉ lệ ảnh qua gate 0,3 (theo ảnh):** p23 0,57 / 0,57 / 0,47 · p33 0,67 / 0,90 / 0,77 · p33ak 0,63 / 0,77 / 0,73 · p23ak 0,60 / 0,73 / 0,80 → model mới cho **thêm ~20 % số ảnh** được nhận tới 7 box RF.
| Model | gate 0,3 (hiện hành) thao tác / R tâm / R@0,3 / box | gate 0,4 | **box ≥ 0,1** | **box ≥ 0,2** | box ≥ 0,3 |
|---|---|---|---|---|---|
| p23 (cũ) | **4,19** / 0,77 / 0,39 / 4,5 | 3,84 / 0,70 / 0,35 | 4,03 / 0,77 / 0,39 | **3,80 / 0,75 / 0,36** | 3,67 / 0,68 / 0,31 |
| p33 (+L01) | 4,89 / 0,78 / 0,36 / 5,2 | 4,31 / 0,74 / 0,36 | 4,56 / 0,79 / 0,36 | 4,22 / 0,78 / 0,35 | 3,90 / 0,76 / 0,33 |
| p33ak (+L01 +âm khó) | 4,71 / 0,79 / 0,37 / 5,1 | 4,27 / 0,75 / 0,34 | 4,26 / 0,78 / 0,36 | 4,04 / 0,76 / 0,34 | 3,86 / 0,73 / 0,31 |
| p23ak (âm khó, không L01) | 4,82 / 0,78 / 0,38 / 5,2 | 4,42 / 0,73 / 0,35 | 4,42 / 0,78 / 0,38 | 4,01 / 0,76 / 0,36 | 3,71 / 0,73 / 0,35 |
![đường đánh đổi](figs/exp053_danh_doi.png)
- **Gate theo ảnh:** đường của p23 nằm trên các model mới. **Ngưỡng theo box:** 4 đường **gần như trùng nhau** → ở cùng mức thao tác, 4 model bắt vết gần như bằng nhau.
- Ngưỡng theo box cho đánh đổi tốt hơn gate theo ảnh với **cả 4 model** (vd p23: box ≥ 0,2 → 3,80 thao tác / R tâm 0,75 so gate 0,4 → 3,84 / 0,70).
**Vết còn biểu diễn theo bước (cấu hình hiện hành, IoU 0,3 · tâm; trung bình 3 seed, trên 55 vết):**
| Model | đầu vào thô (GPT + mọi box RF ≥ 0,01) | sau gate + IoMin + top-7 | sau U2 | sau mask | cuối (gộp dài) |
|---|---|---|---|---|---|
| p23 | 54,0 · 55,0 | 26,7 · 45,0 | 19,3 · 43,0 | 19,3 · 43,0 | 21,3 · 42,3 |
| p33 | 55,0 · 55,0 | 22,0 · 46,7 | 17,3 · 45,0 | 17,3 · 45,0 | 20,0 · 43,0 |
| p33ak | 51,3 · 55,0 | 24,0 · 47,3 | 19,0 · 45,7 | 19,0 · 45,7 | 20,3 · 43,7 |
| p23ak | 53,0 · 55,0 | 26,3 · 46,7 | 19,3 · 45,7 | 19,3 · 45,7 | 20,7 · 43,0 |
(Đầu vào thô có hàng trăm box / ảnh nên gần như mọi vết đều "có đại diện" — mốc trên, không phải năng lực detector.) **Mất nhiều nhất ở bước gate + IoMin + top-7** (IoU 54 → 27), rồi U2 (27 → 19) — khớp EXP-046A.

### 4.2 (B) 12 box `vet_chua_ve` vs 76 box Andy vẽ (chuẩn hoá theo bề rộng sợi)
| Đo | Andy trung vị (p5–p95) | 12 box máy trung vị |
|---|---|---|
| cạnh ngắn / sợi | 0,45 (0,22–1,68) | 0,29 |
| cạnh dài / sợi | 2,61 (0,59–10,69) | **0,89** |
| dài / rộng | 4,2 (1,5–20,3) | 2,5 |
→ box máy **ngắn hơn ~3 lần** (mảnh vết, không phải cả vết như Andy vẽ). 8 / 12 trong khoảng p5–p95 của Andy (`dung_quy_uoc`), **4 / 12 ngoài** (`can_xem`: 2 box P21 · P04 · P16 — quá ngắn / vuông).

## 5. Kết luận: chẩn đoán **ĐẠT** (trả lời được câu hỏi §1) — nghi phạm chính là **hậu xử lý (gate theo ảnh + top-7)**, không phải dữ liệu train
**ĐẠT** (mục tiêu chẩn đoán) — tìm được cơ chế gây rác và đòn bẩy không cần train.
- **Model train lại không kém hơn về phát hiện:** khi lọc theo box, 4 model cho đường đánh đổi gần trùng nhau. Chúng "kém" ở cấu hình hiện hành vì **tự tin hơn → nhiều ảnh qua gate theo ảnh → mỗi ảnh nhận tới 7 box RF bất kể điểm**. Chẩn đoán EXP-049 §4 ("gate 0,3 làm nhiều box qua hơn") mô tả sai cơ chế — đúng là "nhiều **ảnh** qua gate".
- **Đòn bẩy lớn nhất là hậu xử lý:** ngưỡng **theo box** cho đánh đổi tốt hơn gate theo ảnh ở mọi model; bước gate + IoMin + top-7 làm mất ~½ vết theo IoU. Đây là sửa **không cần train**.
- **12 box máy là mảnh ngắn** (dài ~0,9 sợi vs Andy 2,6 sợi) → khác quy ước Andy; 4 / 12 ngoài khoảng. Ảnh hưởng nhỏ so với hậu xử lý, nhưng không nên đưa thẳng vào train.
- **Không** chọn ngưỡng trên Q4 (Q4 là tập chấm). Không đổi cấu hình vận hành.

## 6. Đánh giá, bài học
- Đọc code trước khi giải thích số: "gate" trong pipeline là cổng theo ảnh, không phải ngưỡng box — giải thích sai ở EXP-049 đến từ đoán theo tên tham số.
- Bước tiếp đề xuất (Andy quyết, README riêng): **chọn ngưỡng theo box cho `p23` trên dự đoán out-of-fold pilot** (`rf_cv`, đã có — không đụng Q4) → chấm Q4 **một lần** so cấu hình hiện hành. Offline, 0 USD, vài phút.
- 4 box `can_xem`: loại khỏi nhãn train lượt sau, hoặc Andy nhìn 4 ảnh (trang bấm đúng / sai, không CVAT).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | Quét gate / ngưỡng box + vết theo bước + audit 12 box: model mới không kém về phát hiện; hậu xử lý là đòn bẩy; 12 box máy ngắn hơn ~3 lần |
| v0.1 APPROVED | 2026-11-09 | QĐ 204 — kế hoạch chẩn đoán offline |
