# ALN-EXP-074 — Bóng râm T1-15 v2: không nuốt mảng deposit, bắt cả đoạn cáp trong bóng + bóng nhạt → khoá bước bóng
ID: ALN-EXP-074 | Version: v0.1 | Status: APPROVED (QĐ 228 — Andy "duyệt", phiên 34) | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 222 / 225 · QĐ 221 (T1-15 bước bóng) · [EXP-065 báo cáo v0.4 §7.5](../ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md) (kiểm v1 trên 763 ảnh) · [EXP-067 §0](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) (danh mục) | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-074/`
Loại: **sửa + kiểm bước chuẩn hoá ảnh offline** — không đổi vận hành tới khi khoá | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **KHÔNG** (mask dải cáp SAM 3 đã có cho 763 ảnh) — chạy song song được ngay khi duyệt, không phụ thuộc EXP-067 · 0 USD (QĐ 201)
Backlog: **ALN-236**

## 1. Mục tiêu
Lời Andy (phiên 34): *"phần bóng đã có đặc trưng và kiểm tra đã ghi đầy đủ trong đặc tính kỹ thuật chưa. tương lai khi có image nào có bóng shadow sẽ có ngưỡng và model nhận ra và loại trừ đặc trưng này"* · QĐ 225 điểm 7 (bóng râm là cặp dễ nhầm).

**Kết quả v1 (EXP-065 §7.5, tham số QĐ 221 không chỉnh):** bắt 369 / 389 ảnh Andy xếp Shadow = 94,9 % (old_video_2 chỉ 69 %) · gắn bóng 42 / 374 ảnh không xếp Shadow (đa số bóng thật trên ảnh Deposit) · **nguy hiểm:** có ô vùng bóng trùm chính mảng deposit đen (inspection_20 f48499 · _29 f69853 / f69913) và vùng máy móc (_29 f15032).
**Câu hỏi:** sửa 3 điểm dưới có giữ được mức bắt, bỏ được ca bóng trùm deposit, để khoá T1-15 và đưa vào code vận hành không?

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu**
- 763 ảnh Andy1011 (ảnh gốc ALN-DS-003): dương = 389 ảnh Andy xếp Shadow (5 video: _14 · _47 · old_video_1 / 2 / 3); âm = 374 ảnh chỉ trong Deposit / Discoloration / space strand. Mask dải cáp SAM 3 có sẵn (kho EXP-065).
- Không E3 / Q4. **Chọn tham số (mục c) chỉ trên ảnh KHÔNG để dành**: shadow _47 + old_video_1 / 2 / 3 (164 ảnh) + âm không thuộc _09 / _14. **_14 (225 ảnh shadow, để dành) = phần KIỂM**: chạy một lần với tham số đã chọn, báo riêng, vẫn tính vào tiêu chí khoá (kiểm độc lập). *(QC Claude chính: bản agent để _14 vừa "để dành" vừa nằm trong tiêu chí — đã tách rõ.)*

**Cách làm**
1. **(a) Vùng che vân ≠ bóng:** trong mỗi vùng ứng viên bóng (v1), đo năng lượng vân sợi (coh / biên độ chu kỳ khe theo hàng) so với phần nắng cùng ảnh; vùng tối mà vân bị che (năng lượng vân thấp hơn rõ phần nắng) **loại khỏi bóng** — bóng giữ vân liền, deposit che vân (H-05).
2. **(b) Mốc nắng theo VIDEO:** I_nắng = phân vị 90 % bản đồ chiếu sáng gộp các khung cùng video (thay vì trong từng ảnh) → bắt được ảnh cả đoạn cáp nằm trong bóng.
3. **(c) Bóng nhạt:** thử ngưỡng chiếu sáng 0,80 và 0,85 × nắng (v1: 0,75), **chỉ khi Δb* vùng < 0** (ngả xanh); chọn mức nào thoả tiêu chí trên phần không để dành.
4. Chạy v2 trên 763 ảnh → bảng bắt / gắn theo video và theo thư mục Andy; so v1 cùng ảnh.
5. **Tấm kiểm:** mọi ảnh Deposit có vùng bóng (gồm 4 ô nguy hiểm f48499 · f69853 · f69913 · f15032) → hình viền vùng bóng → Andy chấm "bóng trùm mảng deposit / không".

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **KHOÁ T1-15** | bắt ≥ 95 % ở **mỗi** video có ≥ 20 ảnh shadow · **0** ô bóng trùm mảng deposit trong tấm kiểm Andy · số ảnh không-shadow bị gắn bóng **không tăng** so v1 (42 / 374) → đưa vào `src/autoline` + test, T1-15 trạng thái CO |
| **CHƯA KHOÁ** | đạt 2 / 3 điều kiện → ghi tham số tốt nhất, giữ TẠM, nêu ca còn lỗi |
| **KHÔNG** | còn ô bóng trùm deposit hoặc bắt giảm dưới v1 → giữ v1 TẠM, không đưa vào vận hành |

**Giới hạn biết trước:** nhãn Shadow / không do Andy lướt nhanh theo thư mục (CT-029) — ảnh "âm" có thể có bóng thật Andy không xếp, nên "gắn ở ảnh không-shadow" là cận trên của báo nhầm · old_video_2 chỉ 36 ảnh · tham số Claude đặt, chọn trên chính 763 ảnh (kiểm trên video mới khi có) · bóng cong / nhiều mảng chưa xét riêng.

## 3. Cách chạy
Code viết SAU khi Andy duyệt: `experiments/ALN-EXP-074_20261110_BONG_RAM_V2/bong_v2.py` (dùng lại `kiem_bong.py` / `bong.py` EXP-065) → `runs/ALN-EXP-074/ket_qua.json` + `figs/`. CPU, 0 USD.

## 4. Kết quả
*(chưa chạy)*

## 5. Kết luận
*(chưa chạy)*

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — theo QĐ 225, sau kiểm v1 EXP-065 §7.5 |
