# ALN-EXP-069 — Đợt 2 lớp BỀ MẶT: long scratch (+ gouge) · welded strand · abrasion — thẻ lớp + cặp abrasion ↔ crushed ↔ loá
ID: ALN-EXP-069 | Version: v0.1 | Status: APPROVED (QĐ 229 — Andy "ok", phiên 34) | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 212 / 213 / 215 / 217 / 220 / 222 / 225 · [EXP-067](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) (cùng quy trình) · tiêu chuẩn T2-01 / T2-08 / T2-S11 / T2-S12 / T2-S17 | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-069/`
Loại: **đo + thống kê offline** — không đổi vận hành | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **CÓ, chỉ mask dải cáp SAM 3** cho ảnh LineVue chưa có mask (chạy trước, song song được với thử nghiệm khác) · 0 USD (QĐ 201)
Backlog: **ALN-240** · Phụ thuộc: EXP-067 xong (+ EXP-068 nếu v4 được chọn)

## 1. Mục tiêu
Lời Andy (QĐ 225): *"phải tìm ra sự khác biệt của từng đặc tính lỗi … kích thước độ lớn màu sắc, nhận dạng, ngưỡng … tương tự cho tất cả các defect"* · *"có thể có abrasion hay other sau khi khảo sát sẽ đề xuất"*.
**Câu hỏi:** thẻ lớp (kích thước vết · độ tối / sáng · màu · phá vân · nhám) của **long scratch** (gồm gouge, QĐ 213), **welded strand**, **abrasion** (lớp LineVue) trên Hydro + LineVue cùng thước; abrasion tách được crushed / loá bằng gì.

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu** (EXP-067 §0):
| Lớp | Hydro box / vết | LineVue box |
|---|---|---|
| long scratch (+ gouge) | 515 / 24 | 248 + 87 gouge |
| welded strand | 288 / 17 | 4 (chỉ mô tả) |
| abrasion | — | 47 |
| crushed (đối chứng cho abrasion) | 399 / 29 | 1 |
Hydro ≤ 3 khung / anomaly_id (seed 20261110) · LineVue `nhom_andy_v2_20261110.csv` bỏ E3 / Q4 · gold Hydro chưa chia (ALN-025) → **chỉ mô tả + AUC, không chốt ngưỡng**.

**Cách làm** — đúng `do_vet_box.py` EXP-067 (`--lop`), đo pixel v3 hoặc v4 theo kết luận EXP-068:
1. Bóng T1-15 → đo pixel cả dải → vết rõ tỉ lệ tương phản ≥ 0,30 (QĐ 217).
2. Mỗi box: vết có tâm trong box nới 0,25 sợi → **KHÔNG bỏ vạch** (scratch là vạch) → khối lớn nhất. Lớp có vết SÁNG (abrasion, welded LineVue): khối tính riêng cho vết sáng; ngưỡng sáng 0,30 **chưa kiểm** (ALN-228) → kết quả vết sáng ghi riêng, mức V0.
3. Đặc tính khối: diện tích / rộng / dài (sợi) · dài / rộng · góc so trục cáp (độ) · tỉ lệ tương phản · ΔL* · C* · Δa* / Δb* · coh (phá vân) · cạnh · nhám · sáng nổi · bóng mịn · vết / box.
4. Nền: 3 cửa sổ cùng cỡ, trong dải, ngoài mọi box, cùng khung. Thống kê theo VẾT.
5. **Cặp abrasion ↔ crushed ↔ loá:** abrasion LV vs crushed Hydro vs "loá" (vết sáng ngoài mọi box có coh ≈ 1, cùng ảnh LineVue) — AUC từng đặc tính, so đặc tính hình dạng sợi từ EXP-070 khi có.
6. Cặp scratch ↔ gouge (kiểm QĐ 213 gộp đúng): AUC gouge vs scratch LineVue; AUC < 0,65 mọi đặc tính → gộp giữ nguyên.

**Tiêu chí (mỗi lớp, mỗi đặc tính — như EXP-067)**
| Kết luận | Điều kiện |
|---|---|
| **CHUẨN CHUNG** | AUC vết ↔ nền ≥ 0,70 ở cả Hydro và LineVue, cùng chiều, cận dưới KTC 95 % (bootstrap theo vết) > 0,60 |
| **RIÊNG TỪNG BỘ** | đạt một bộ |
| **KHÔNG DÙNG** | AUC < 0,60 cả hai |
| Cặp lớp (abrasion ↔ crushed ↔ loá) | **TÁCH ĐƯỢC** khi ≥ 1 đặc tính AUC ≥ 0,75 (cận dưới > 0,65); không → ghi "cần hình dạng sợi (EXP-070)" |
Đầu ra: thẻ 3 lớp vào `configs/tieu_chuan_ky_thuat.yaml` (cột cỡ vết pixel cạnh cỡ box tham khảo, QĐ 222) + tấm kiểm 20 vết / lớp / bộ.

**Giới hạn biết trước:** welded LineVue 4 box, crushed LineVue 1 → so khác bộ chỉ mô tả · abrasion chỉ có LineVue, nhãn do Andy xếp (không chuyên gia) · scratch mảnh < 0,25 sợi ở Hydro 33 px / sợi ≈ 8 px, gần giới hạn đo · vùng scratch dày đặc LineVue để EXP-072.

## 3. Cách chạy
`python experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/do_vet_box.py --lop "long scratch" | "welded strand" | abrasion` (+ phần so cặp `experiments/ALN-EXP-069_20261110_LOP_BE_MAT/so_cap.py`) → `runs/ALN-EXP-069/`. Mask SAM 3 thiếu: `dai_cap_065.chay(...)` GPU máy, chạy trước. **Code viết SAU khi Andy duyệt.**

## 4. Kết quả (phiên 34, 10/11 — chạy từng lớp; crushed + abrasion đang chạy)
Chạy `do_vet_box.py --lop …` (EXP-067, đo pixel v3, gộp vết QĐ 227). **Lỗi Claude đã sửa giữa chừng:** lượt đầu box LineVue scratch không được đo (tên nhóm `long_scratch` ≠ `long scratch`) và chưa gộp frame → sửa, chạy lại LineVue (Hydro dùng lại cache). Số: `runs/ALN-EXP-067/<lop>/ket_qua.json`; thẻ lớp: [long_scratch](../../docs/records/references/ALN-REF-018/the_lop/long_scratch.md) · [welded_strand](../../docs/records/references/ALN-REF-018/the_lop/welded_strand.md).

**long scratch (+ gouge)** — Hydro 24 vết / 74 box · LineVue 332 box → **42 vết**:
| Đặc tính | Hydro AUC vết ↔ nền | LineVue AUC | Kết luận |
|---|---|---|---|
| **cạnh** (nhiều biên sắc) | **0,90 [0,82–0,97]** | **0,88 [0,80–0,95]** | **CHUẨN CHUNG** (đặc tính chung đầu tiên của chương trình) |
| **nhám** | **0,81 [0,68–0,92]** | **0,76 [0,63–0,87]** | **CHUẨN CHUNG** |
| phá vân (coh) | 0,46 | 0,21 (= 0,79) | RIÊNG LineVue |
| tối hơn (ΔL*) | 0,46 | 0,29 (= 0,71) | RIÊNG LineVue |
| sáng nổi | 0,69 | 0,74 | RIÊNG LineVue |
Cỡ vết (trung vị): rộng 0,32 sợi cả 2 bộ · dài 0,81 (Hydro) / 1,25 (LineVue) sợi · vết / box **0,13 % Hydro** (box Hydro rất dài) / 10,7 % LineVue · box không có vết rõ 13,5 % / 14,2 %. Mức Hydro light ↔ important: yếu (sáng nổi 0,74, còn lại < 0,66).

**welded strand** — Hydro 17 vết (51 box) · LineVue 4 box → 2 vết (chỉ mô tả):
| Đặc tính Hydro | AUC vết ↔ nền |
|---|---|
| tối hơn (ΔL*) | 0,04 (= **0,96**) |
| ít bóng mịn | 0,02 (= **0,98**) |
| chênh sáng âm | 0,14 (= 0,86) |
| cạnh · nhám · Δa* · bão hoà | 0,86 · 0,82 · 0,84 · 0,79 |
| phá vân (coh) | 0,23 (= 0,77) |
Cỡ vết Hydro: rộng 1,39 · dài 2,03 sợi · 0,47 sợi² (to hơn deposit 0,20). LineVue 2 vết → không kết luận chung (THIẾU mẫu).

**crushed** — Hydro 29 vết / 87 box (LineVue 0 sau bỏ Q4): phá vân coh **0,15 (= 0,85)** · ít bóng mịn 0,21 (= 0,79) · C* 0,74 vs nền; cỡ vết rộng 0,42 · dài 0,73 sợi; **29 % box không có vết tối rõ** (crushed là biến dạng hình — xem EXP-070); mức light ↔ important theo cỡ vết 0,74–0,75. Thẻ: [crushed](../../docs/records/references/ALN-REF-018/the_lop/crushed.md).

**abrasion** — LineVue 42 box → **16 vết** (15 khung có bóng): phá vân 0,14 (= **0,86**) · cạnh **0,82** · sáng nổi **0,81** · tối 0,25 (= 0,75) · nhám 0,72. Thẻ: [abrasion](../../docs/records/references/ALN-REF-018/the_lop/abrasion.md). ⚠️ **Lệch kế hoạch §2 bước 2:** khối đại diện lấy từ vết TỐI (code chung) — chưa tách khối vết SÁNG riêng cho abrasion như README ghi → số abrasion là V0, cần chạy lại nhánh vết sáng (cùng ALN-228).

**Cặp abrasion (LineVue 16) ↔ crushed (Hydro 27) — khác bộ, CHỈ MÔ TẢ:** AUC C* 0,85 (lệch camera, không dùng) · tỉ lệ tương phản 0,82 · coh 0,82 (crushed phá vân hơn) · cạnh 0,81. Camera / cách vẽ khác → không kết luận tách; dùng thêm hình dạng EXP-070 (crushed G3 / G5) khi có crushed LineVue.

## 5. Kết luận (phiên 34) — ĐẠT MỘT PHẦN
1. **long scratch: CHUẨN CHUNG Hydro + LineVue** — cạnh (0,90 / 0,88) + nhám (0,81 / 0,76) → đưa vào thẻ scratch AutoLine (TẠM, ngưỡng sau chia gold).
2. **welded / crushed: chỉ Hydro** (welded tối + ít bóng 0,96–0,98; crushed phá vân 0,85); LineVue thiếu mẫu (welded 2 vết, crushed 0).
3. **abrasion: chỉ LineVue** (phá vân + cạnh + sáng nổi 0,81–0,86) — đo trên vết tối (lệch kế hoạch) → làm lại nhánh vết sáng.
4. abrasion ↔ crushed: không kết luận được bằng bề mặt khác bộ (như T2-S12) → cần crushed LineVue hoặc hình dạng.
5. Loá (vết sáng vân nguyên) + scratch ↔ gouge: **chưa làm** (cần nhánh vết sáng + so_cap.py) → ghi việc còn lại.

## 5. Kết luận
*(chưa chạy)*

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — QĐ 225, danh mục EXP-067 §0 |
