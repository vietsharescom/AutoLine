# ALN-EXP-067 — Đặc tính VẾT theo lớp: đo pixel trong box chuyên gia Hydro, so LineVue cùng thước (QĐ 222 / 223)
ID: ALN-EXP-067 | Version: v0.2 | Status: APPROVED (§1–3 đợt 1 deposit: QĐ 224 · §0 khung + danh mục: QĐ 226 — Andy "duyệt") · README con EXP-068…076 DRAFT, mỗi bản Andy duyệt riêng | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 217 / 221 / 222 / 223 · [EXP-065 báo cáo v0.4 §7.3–7.5](../ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md) (ảnh không vị trí → không chốt được deposit) · tiêu chuẩn `configs/tieu_chuan_ky_thuat.yaml` T2-01…08 / T2-S10…S17 | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-067/`
Loại: **đo + thống kê offline** — không đổi vận hành, không thêm rule | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? chỉ nếu thiếu mask dải cáp Hydro (SAM 3, máy Andy) · 0 USD (QĐ 201)
Backlog: **ALN-237** (deposit trước) → mở rộng mọi lớp

## 0. Khung chương trình CHUẨN HOÁ TIÊU CHUẨN AutoLine (QĐ 225, v0.2)
**Lời Andy (phiên 34):** chuẩn hoá lại định nghĩa + tiêu chuẩn kỹ thuật — (1) ngành cáp điện, Hydro + LineVue đại diện · (2) bám đề bài Kinectrics auto-label zero-shot · (3) bám pipeline model đang chạy · (4) tăng recall / precision / F1 · (5) khảo sát toàn bộ vết 2 bộ từ pixel thật · (6) mỗi lớp: là gì, kích thước, màu, nhận dạng, ngưỡng — 7 lớp, abrasion / other đề xuất sau · (7) **bộ đặc trưng phân biệt cặp dễ nhầm** (spaced ↔ bent, vùng long scratch dày đặc, mốc đen, bóng râm …) → tiêu chuẩn cho thiết kế + hỗ trợ model. [Nguồn QĐ 225](../../docs/records/source/20261110_andy_aln_qd225_khung_chuan_hoa_tieu_chuan.md)

**Đầu ra chung:** mỗi lớp một THẺ trong `configs/tieu_chuan_ky_thuat.yaml` (định nghĩa · kích thước vết pixel min / p10 / trung vị / p90 / max theo bộ · màu / độ tối · nhận dạng · ngưỡng TẠM → CHỐT sau chia gold · mức) + BẢNG CẶP DỄ NHẦM (đặc trưng tách, AUC, ngưỡng, ca nhầm còn lại). Thống kê theo VẾT; box người vẽ chỉ là chỗ tìm (QĐ 222). Không train; CPU / GPU máy, 0 USD (QĐ 201).

**Dữ liệu sẵn (Hydro theo vết anomaly_id · LineVue box nhóm Andy v2, bỏ E3 / Q4):**
| Lớp | Hydro box / vết (light · important) | LineVue box |
|---|---|---|
| deposit | 610 / 39 (402 · 208) | 56 |
| long scratch (+ gouge, QĐ 213) | 515 / 24 (394 · 121) | 248 + 87 gouge |
| welded strand | 288 / 17 | 4 |
| crushed | 399 / 29 (316 · 83) | 1 |
| spaced strand | 1.309 / 81 (943 · 366) | Andy1011 2 ảnh (không box) |
| bent strand | 163 / 15 (147 · 16) | 0 |
| broken strand | 580 / 31 | 0 |
| abrasion (LineVue) | — | 47 |
→ lớp hình dạng **LineVue gần như không có mẫu** — thẻ lớp đó dựng từ Hydro, LineVue chỉ kiểm khi có mẫu (cần Andy gom như Andy1011, tuỳ chọn).

**Danh mục thử nghiệm (thứ tự chạy; mỗi README chờ Andy duyệt riêng — QĐ 109)**
| # | EXP | Nội dung | Phụ thuộc | Trạng thái | Máy chạy gì | Thời gian (ước, 8 tiến trình CPU) |
|---|---|---|---|---|---|---|
| 1 | **EXP-067** (này) | Đợt 1 deposit: đo vết trong box, Hydro ↔ LineVue, 4 số box ↔ pixel | — | APPROVED · đang chạy | 173 khung (Hydro 117 + LineVue 56): bóng → đo pixel cả dải cáp → khối trong box → 13 đặc tính × (vết + 3 nền) | **~1 giờ** (1 tiến trình ~4 giờ, đã đổi) + báo cáo 15 phút |
| 2 | [EXP-068](../ALN-EXP-068_20261110_DO_PIXEL_V4_MANG_TO/README.md) | Đo pixel **v4**: nền theo sợi lành (không trung vị cửa sổ ±2,5 sợi) để thấy **mảng to** + loại khe rộng | chỉ chạy nếu EXP-067 cho thấy mảng to bị nuốt vào nền | DRAFT | viết hàm đo v4 + đo lại đúng 173 khung EXP-067, so v3 ↔ v4 | code ~1 giờ · máy ~1 giờ · Andy tấm kiểm 50 ô ~5 phút |
| 3 | [EXP-069](../ALN-EXP-069_20261110_LOP_BE_MAT/README.md) | Đợt 2 lớp **bề mặt**: scratch (+ gouge) · welded · abrasion LV — thẻ lớp | EXP-067 (+ 068 nếu cần) | DRAFT | `do_vet_box.py` 4 lớp: Hydro (24 + 17 + 29 vết) × ≤ 3 khung ≈ 210 khung + LineVue ≈ 300 ảnh box | máy **~2–2,5 giờ** · so cặp ~30 phút code |
| 4 | [EXP-070](../ALN-EXP-070_20261110_LOP_HINH_DANG/README.md) | Đợt 3 lớp **hình dạng**: bent · crushed · spaced · broken — đặc trưng hình học đường khe / sợi | — (code mới) | DRAFT | dò khe + 8 đặc trưng G1–G8 trên Hydro (15 + 29 + 81 + 31 vết) × ≤ 3 ≈ 470 khung | code **~2 giờ** (mới hoàn toàn) · máy ~45 phút · (phương án B GPU SAM 3 +1 giờ, chỉ nếu A yếu) |
| 5 | [EXP-071](../ALN-EXP-071_20261110_CAP_SPACED_BENT/README.md) | Cặp **spaced ↔ bent** (chuyên gia cũng nhầm) | EXP-070 | DRAFT | dùng lại số EXP-070 + 3 đặc trưng thêm cho 96 vết | ~30 phút |
| 6 | [EXP-072](../ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/README.md) | **Vùng long scratch dày đặc** LineVue: mật độ vết, ngưỡng "dày đặc" ↔ vết rời, box vùng | EXP-069 | DRAFT | dùng lại số đo EXP-069, tính mật độ / khoảng cách / hướng trên 335 box | ~30 phút · Andy tấm kiểm 20 ô ~5 phút |
| 7 | [EXP-073](../ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/README.md) | **Mốc / bụi đen ↔ deposit** trên mẫu mới (T2-S16), tên lớp mốc / bụi | EXP-067 | DRAFT | đọc vết ngoài box từ px EXP-067 + đo màu ≤ 5 vết / khung | ~30 phút · Andy loại vết là lỗi thật ~5 phút |
| 8 | [EXP-074](../ALN-EXP-074_20261110_BONG_RAM_V2/README.md) | **Bóng râm** T1-15 v2: vùng che vân ≠ bóng · mốc nắng theo video → kiểm lại 763 ảnh → khoá | — | APPROVED (QĐ 228) · **HOÃN** — Andy: bóng râm + discoloration để sau | phát hiện bóng v2 trên 763 ảnh (2 mức 0,80 / 0,85) + tấm kiểm | code ~1 giờ · máy **~15 phút** · đạt → đưa vào `src` + test ~1 giờ |
| 9 | [EXP-075](../ALN-EXP-075_20261110_WELDED_DEPOSIT_KHOI_THO/README.md) | **Welded ↔ deposit overheat / khối thô** (T2-S17 sửa) | EXP-067 / 069 | DRAFT | dùng lại khối EXP-067 / 069 + 4 đặc trưng mới trên ~60 vết | ~45 phút |
| 10 | [EXP-076](../ALN-EXP-076_20261110_CO_TIEU_CHUAN_VAO_PIPELINE/README.md) | **Tổng hợp → cờ hậu xử lý trên pipeline B0**, đo recall / precision / F1; đề xuất lớp mở rộng (abrasion / other) | EXP-067…075 · QĐ luật kết luận (QĐ 209) | DRAFT | áp cờ lên đầu ra B0 pilot 25 ảnh (OOF) + Q4 một lần; GPU chỉ nếu chạy lại RF-DETR | ~1–2 giờ (GPU nếu cần ~30 phút) |
### 0.1 BẢNG PHỦ KHẢO SÁT — mỗi lớp × Hydro / LineVue × cũ / mới (phiên 34, Andy: "khảo sát là trên cả hydro và linevue … list bảng ra xem còn thiếu phần nào")
Ký hiệu: **✓c** = đã có, cách đo CŨ (box / pixel v2–v3, chưa chuẩn hoá bóng — chỉ đối chiếu) · **⏳** = đang chạy · **◻** = đã duyệt, chưa chạy · **◇** = DRAFT chờ duyệt · **✗** = THIẾU · **—** = không có mẫu.

| Lớp | Hydro — cũ | Hydro — mới (vết pixel) | LineVue — cũ | LineVue — mới (vết pixel) | Mức light / important | Cặp dễ nhầm | **Còn thiếu** |
|---|---|---|---|---|---|---|---|
| deposit | ✓c cỡ box T2-03 · bề mặt T2-S10 · mức S1 / H-05 T2-S13 · màu T2-S16 (111) · coh T2-S17 | ⏳ EXP-067 (39 vết) | ✓c box 29 (T2-S10) · mốc 18 (T2-S16) · Andy1011 353 ảnh KHÔNG ĐẠT (không vị trí) | ⏳ EXP-067 (≈ 33 vết) | ⏳ Hydro (067 AUC important ↔ light) · LV — | mốc ◻ 073 · welded thô ◻ 075 · bóng ◇ 074 hoãn | đối chiếu cũ ↔ mới (the_lop) |
| long scratch (+ gouge) | ✓c cỡ box T2-01 · dáng box ↔ crushed | ◻ EXP-069 (24 vết) | ✓c T2-S7 (v0 sai) → T2-S15 ngưỡng thấy rõ 0,30 (tấm kiểm 35 vết) · vị trí T2-S14 · QĐ 213 gộp gouge | ◻ EXP-069 (335 box / 55 ảnh) | ✗ chưa kế hoạch | crushed ◻ 069 · vùng dày đặc ◇ 072 · khe / mép ◇ 068 | mức (Hydro) · ngưỡng vết SÁNG (ALN-228) |
| welded strand | ✓c box T2-S11 · coh T2-S17 (51) | ◻ EXP-069 (17 vết) | ✓c v1 36 box → QĐ 220 còn 4 (số v1 phải đo lại) | ◻ EXP-069 (4 — chỉ mô tả) | — Hydro không có mức | deposit thô ◻ 075 | mẫu welded LineVue thật (4) |
| crushed | ✓c cỡ box · coh 0,84 · vs abrasion bề mặt AUC 0,61 | ⏳ EXP-070 hình dạng (29 vết) · ◻ 069 bề mặt | ✓c QĐ 218 có crush, 1 box | — (1) | ✗ (Hydro 316 / 83 chưa đo theo vết pixel) | abrasion ◻ 069 · broken ⏳ 070 · scratch ◻ 069 | mức · mẫu LineVue |
| spaced strand | ✓c cỡ box (RPT-009) · luật H-01 / H-04 bằng mắt | ⏳ EXP-070 (81 vết) | — (Andy1011 2 ảnh, không box) | — | ✗ (943 / 366) | bent ◻ 071 · broken ⏳ 070 · welded ✓c H-03 | mức · mẫu LineVue |
| bent strand | ✓c cỡ box · luật H-01 (T01 16 / 18) | ⏳ EXP-070 (15 vết) | — | — | ✗ (147 / 16) | spaced ◻ 071 | mẫu LineVue |
| broken strand | ✓c cỡ box | ⏳ EXP-070 (31 vết) | — | — | — | crushed / spaced ⏳ 070 | mẫu LineVue |
| abrasion (lớp LineVue) | — (Hydro không có lớp) | — (so crushed Hydro) | ✓c T2-S12 47 box (bề mặt, box) · QĐ 212 / 215 | ◻ EXP-069 (47 box, vết SÁNG) | ✗ thang nhẹ / rõ / nặng chưa đo | crushed ◻ 069 + 070 · loá ◻ 069 | ngưỡng vết sáng (ALN-228) · thang mức |
| **Không lỗi / cảnh báo:** mốc · bụi đen | ✗ | ◻ EXP-073 (vết nhỏ ngoài box) | ✓c kho_ve 18 vết | ◻ EXP-073 | — | deposit | tên lớp cảnh báo (Andy) |
| bóng râm | — (phòng thí nghiệm, nền xanh) | — | ✓c T1-15 763 ảnh, bắt 94,9 % | ◇ EXP-074 HOÃN | — | deposit | Andy để sau |
| discoloration | — | — | ✓c 40 ảnh quét nâu đỏ | ✗ HOÃN | — | deposit | Andy để sau |
| loá (sáng mà vân nguyên) | — | — | ✓c QĐ 215 định tính | ◻ EXP-069 | — | abrasion | — |
| khe / mép sợi ↔ vết thật | ✗ | ◇ EXP-068 | ✓c T2-S15 dải mép 0,25 sợi · khe rộng lọt (EXP-065 §7.4) | ◇ EXP-068 | — | mọi lớp tối | duyệt 068 |
| vùng long scratch dày đặc | ✓c (24 vết, chỉ so) | ◇ EXP-072 | ✓c QĐ 174 box vùng (mắt) | ◇ EXP-072 | — | scratch rời | duyệt 072 |

**THIẾU CHUNG (mọi lớp):**
1. **Bước tổng hợp `the_lop.py`** (Andy phiên 34 "viết vào cho đủ"): mỗi lớp 1 thẻ AutoLine — cột LineVue cũ (nêu cách đo) · LineVue mới · Hydro mới · **kết luận AutoLine** (chung / riêng / lệch do cách đo) → ghi `tieu_chuan_ky_thuat.yaml` + Excel. Chạy sau MỖI EXP.
2. **Mức light / important theo vết pixel** — mới có trong EXP-067 (deposit); 069 / 070 chưa có → thêm vào `the_lop.py` (AUC important ↔ light Hydro mỗi lớp, dùng số đo sẵn, không đo thêm).
3. Lớp hình dạng **không có mẫu LineVue** → thẻ ghi "chỉ Hydro, chưa kiểm LineVue"; muốn kiểm cần Andy gom (tuỳ chọn).
4. EXP-068 / 072 / 076 chưa duyệt; 074 + discoloration hoãn.
5. Ngưỡng chỉ TẠM tới khi chia gold Hydro (ALN-025).

**Quy tắc chạy chung (QĐ 227 — áp mọi EXP trong danh mục):** (1) trước khi đo, kiểm kho số đo cũ cùng cách đo (`runs/ALN-EXP-065/andy1011/px`, `deposit_andy1011/px`, `pixel_v3`, `runs/ALN-EXP-067/*/px`) → dùng lại, chỉ đo phần thiếu; lưu kết quả sau TỪNG khung · (2) bảng **EDA "ảnh / box → vết"** trước khi đo: Hydro theo anomaly_id; LineVue cùng video, số frame cách ≤ 30 = cùng vết (ảnh thư mục cũ không số frame = 1 vết) — EXP-067 deposit LineVue: **56 box ≈ 33 vết** (15 cụm frame + 18 ảnh thư mục cũ) → thống kê lại theo vết (`gom_vet_lv`), lệch so §2 bước 1 "1 box = 1 vết" ghi trong báo cáo · (3) chạy song song nhiều agent / tiến trình, Claude chính QC.

**Vì sao EXP-067 lâu:** mỗi khung ~90 giây — đo pixel v3 chạy vòng Python theo từng hàng cả dải cáp (Hydro xoay dọc dài 1.920 hàng) + mỗi đặc tính màu ghi / đọc lại cả ảnh ra đĩa (4 lần / box). 1 tiến trình × 173 khung ≈ 4 giờ → chạy 8 tiến trình song song (máy 12 luồng) ≈ 1 giờ. Tổng chương trình (máy + code, chạy song song theo phụ thuộc): **khoảng 1,5–2 ngày làm việc**, chưa tính thời gian Andy duyệt / xem tấm kiểm.
Cặp abrasion ↔ crushed ↔ loá nằm trong EXP-069 + 070; khe sợi / mép ↔ vết thật nằm trong EXP-068.

## 1. Mục tiêu
Lời Andy (phiên 34, 10/11): *"cách phối hợp tận dụng chuẩn box đã vẽ của chuyên gia … trong hình có bao nhiêu box ground truth và sau này so với px của claude … kết hợp đặc trưng deposit của linevue so sánh tìm đặc trưng chuẩn chung"* · *"hydro chuyên gia họ đã kiểm tra kỹ"* · *"ok cho kế hoạch thử, vì rất nhiều các loại lỗi khác nhau đều phải gom"*.

**Câu hỏi:** với mỗi lớp lỗi, **vết** (pixel máy đo, không phải box) có đặc tính gì — cỡ theo sợi, độ tương phản, màu, phá vân — trên Hydro và LineVue; đặc tính nào **chung** cho cả 2 bộ (dùng làm chuẩn), đặc tính nào **riêng** (do camera / cách vẽ)?
**Vì sao cần:** EXP-065 §7.3–7.4: không có vị trí thì máy chọn nhầm khe / mép (trúng ~15–20 / 50). Box chuyên gia cho **vị trí + lớp + mức** sẵn — dùng box làm "chỗ tìm", đo vết bên trong (QĐ 222).
**Một quy trình cho mọi lớp:** chạy **deposit trước** (lớp đang làm), cùng code chạy tiếp 6 lớp Hydro còn lại khi Andy cho.

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu**
- **Hydro** ALN-DS-002 `data/raw/cableinspect_ad/cable_1|2|3.json`: mọi khung có box của lớp đang xét; tin nhãn chuyên gia (QĐ 223). Sợi 33 px (TẠM, T1-04).
- **LineVue** ALN-DS-003: box có lớp do Andy xếp (`nhom_andy_v2_20261110.csv`, deposit 61 = 29 gốc + 32 overheat) — box = chỗ tìm, giống Hydro. Sợi theo bảng EXP-044.
- **Không** E3 / Q4 · không nhãn / số LineVue v1.5 (QĐ 92). **Gold Hydro chưa chia (ALN-025)** → EXP-067 **chỉ mô tả + AUC, KHÔNG chốt ngưỡng**; ngưỡng chọn sau khi chia gold, trên phần không gold.

**Cách làm**
0. **Bảng kê từng khung** (`bang_ke_<lop>.csv`): tệp · cáp · frame · số box **mọi lớp** · anomaly_id + mức (light / important) từng box lớp đang xét · nguồn (Hydro / LineVue) · gold? (trống tới ALN-025). Mask dải cáp: Hydro `cable_N_seg.json` nếu dùng được (kiểm ở bước này), thiếu → SAM 3 cấu hình EXP-019.
1. **Gộp trùng theo VẾT:** Hydro theo anomaly_id (≤ 3 khung / vết, seed cố định 20261110); LineVue theo box (đã 1 box / vết). **Mọi thống kê theo vết**, không theo khung.
2. **Chuẩn hoá ảnh:** bước bóng T1-15 (bản hiện hành, ghi rõ phiên bản) → đo pixel v3 (QĐ 217: vết tối / sáng tỉ lệ tương phản ≥ 0,30) trong mask dải cáp.
3. **Vết của box** = các vết rõ có tâm trong box (box nới 0,25 sợi); gom vết liền kề thành khối (như `deposit_khoi.py`); **khối lớn nhất trong box** = vết đại diện.
4. **Đặc tính vết** (cùng hàm cho 2 bộ): diện tích / rộng / dài (sợi) · tỉ lệ tương phản · ΔL* · C* · Δa* / Δb* · coh (phá vân) · cạnh · nhám · khối tối.
5. **Nền so sánh:** cửa sổ cùng cỡ khối, trong dải cáp, **ngoài mọi box**, cùng ảnh (3 cửa sổ / vết).
6. **4 số box ↔ pixel** mỗi bộ: (a) đặc tính vết trong box · (b) diện tích vết / diện tích box (box vẽ rộng bao nhiêu) · (c) vết rõ ngoài mọi box / khung · (d) % box không có vết rõ.

**Tiêu chí (mỗi lớp, mỗi đặc tính)**
| Kết luận | Điều kiện |
|---|---|
| **CHUẨN CHUNG** | AUC vết ↔ nền ≥ 0,70 ở **cả** Hydro và LineVue, **cùng chiều**, KTC 95 % bootstrap theo vết cận dưới > 0,60 ở cả hai |
| **RIÊNG TỪNG BỘ** | đạt ở một bộ, không đạt bộ kia — ghi riêng cột Hydro / LineVue |
| **KHÔNG DÙNG** | AUC < 0,60 ở cả hai |
Thêm (chỉ mô tả): min / p10 / trung vị / p90 / max đặc tính theo bộ · theo mức chuyên gia (light ↔ important, AUC) · (b)(c)(d) ở trên.

**Kết quả ghi vào:** tiêu chuẩn cột **"cỡ vết (pixel)"** cạnh "cỡ box — tham khảo cách vẽ" (QĐ 222) · báo cáo §4 có hình + tấm kiểm 20 vết / lớp / bộ (Andy xem khối máy chọn trong box có đúng vết không).

**Giới hạn biết trước:** sợi Hydro 33 px TẠM · bước bóng T1-15 chưa khoá (EXP-065 §7.5: có lúc trùm mảng deposit đen → kiểm riêng vết nằm trong vùng bóng) · LineVue deposit 61 box từ GPT + Andy xếp (không phải chuyên gia) · vết sáng (abrasion) ngưỡng 0,30 chưa kiểm (ALN-228) · lớp hình dạng (bent / crushed / spaced / broken) có thể không có vết tối / sáng rõ → đặc tính hình học để README sau.

## 3. Cách chạy
`python experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/do_vet_box.py --lop deposit` → `runs/ALN-EXP-067/<lop>/` · hình `figs/<lop>/`. Ảnh ALN-DS-002 / 003; seed 20261110; CPU (+ GPU mask nếu thiếu), 0 USD. Code viết SAU khi Andy duyệt.

## 4. Kết quả — đợt 1 DEPOSIT (phiên 34, 10/11)
Chạy: `do_vet_box.py --lop deposit`, 8 tiến trình CPU (~45 phút; bản 1 tiến trình dừng ở 20 / 173 — CA: không lưu từng khung, không dùng lại số Andy1011, QĐ 227). Số: `runs/ALN-EXP-067/deposit/ket_qua.json` (thống kê theo vết, LineVue gộp frame ≤ 30 theo QĐ 227; bản "1 box = 1 vết" giữ ở `ket_qua_1box_1vet.json`). Thẻ lớp: [the_lop/deposit.md](../../docs/records/references/ALN-REF-018/the_lop/deposit.md).
**Dữ liệu thực chạy:** Hydro 117 khung / 120 box / **39 vết** (37 có vết tối rõ) · LineVue 54 / 56 khung (**2 khung lỗi**: 1 SyntaxError + 1 OSError — nhiều khả năng do Claude sửa `do_vet_box.py` khi tiến trình con đang nạp; không chạy lại) → **22 vết** (21 có vết rõ). Lệch kế hoạch §2 bước 1: LineVue gộp theo vết (QĐ 227), ghi rõ.

**4 số box ↔ pixel**
| Số | Hydro | LineVue |
|---|---|---|
| (a) diện tích vết tối rõ / box (trung vị) | **1,4 %** | **1,7 %** |
| (b) vết tối rõ NGOÀI mọi box / khung (trung vị · ≥ 0,014 sợi²) | **67 · 29** | 19 · 4 |
| (c) box không có vết tối rõ | 10,8 % | 7,4 % |
| khung có bóng (T1-15) | 0 | 10 |

**Đặc tính vết (trung vị [p10–p90]) + AUC vết ↔ nền cùng khung** — đầy đủ ở thẻ lớp:
| Đặc tính | Hydro | LineVue | AUC Hydro | AUC LineVue | Kết luận |
|---|---|---|---|---|---|
| diện tích tối (sợi²) | 0,20 [0,05–0,93] | 0,29 [0,03–0,69] | — | — | mô tả |
| rộng / dài (sợi) | 0,67 / 1,26 | 1,11 / 2,43 | — | — | mô tả |
| ΔL* | −28 | −33 | 0,40 | 0,25 | YẾU |
| coh (phá vân) | 0,88 | 0,98 | **0,17 (= 0,83 đảo)** | 0,26 [0,05–0,49] | RIÊNG Hydro |
| chênh sáng | −8,9 | −8,5 | **0,20 (= 0,80)** | 0,24 [0,09–0,45] | RIÊNG Hydro |
| bóng mịn | 0,06 | 0,07 | **0,16 (= 0,84)** | 0,43 | RIÊNG Hydro |
| Δa* | +2,0 | +0,5 | 0,72 | 0,63 | RIÊNG Hydro |
| C* · cạnh · nhám · bão hoà · tối lõm · sáng nổi | — | — | 0,66–0,73 / thấp | 0,40–0,66 | YẾU |
→ **0 đặc tính CHUẨN CHUNG.** LineVue cùng chiều Hydro ở coh / chênh sáng / ΔL* nhưng 22 vết → KTC quá rộng (cận trên 0,43–0,49).

**Mức light ↔ important (Hydro, 15 / 22 vết):** diện tích vết **0,82** · rộng **0,80** · dài 0,76 · vết / box 0,71 · coh 0,29 (= **0,71**: important phá vân nhiều hơn) · cạnh 0,31 (= 0,69: important ít cạnh — che vân, khớp H-05).

**Tấm kiểm (Claude nhìn, V3 — chờ Andy):** [tam_kiem_Hydro.png](figs/deposit/tam_kiem_Hydro.png) · [tam_kiem_LineVue.png](figs/deposit/tam_kiem_LineVue.png) · [so_sanh.png](figs/deposit/so_sanh.png). (1) Khối đỏ thường chỉ phủ **một phần** mảng đen to (C1:010, C2:050, C2:051, C3:086) → đo pixel v3 nuốt mảng to vào nền (đúng nghi ngờ). (2) **Deposit Hydro có nhiều màu: vàng / cam (C1:013, C2:054, C3:085), trắng (C2:052)** — KHÔNG tối → máy chỉ tìm vết TỐI nên bỏ sót hẳn. (3) LineVue: một số box trùm kẹp / băng dính (A8-006) → khối rơi vào kẹp.

![Hydro](figs/deposit/tam_kiem_Hydro.png)
![LineVue](figs/deposit/tam_kiem_LineVue.png)
![so sánh](figs/deposit/so_sanh.png)

**Hình các lớp đợt 2 (EXP-069 chạy bằng cùng `do_vet_box.py`, kết quả ở README EXP-069):** [figs/long_scratch/](figs/long_scratch/) · [figs/welded_strand/](figs/welded_strand/) · [figs/crushed/](figs/crushed/) · [figs/abrasion/](figs/abrasion/).

## 5. Kết luận — đợt 1 deposit: **CHƯA ĐẠT chuẩn chung** (2 phát hiện dùng được + 2 giới hạn cách đo)
1. **Dùng được:** mức deposit Hydro theo **cỡ VẾT pixel** tách important ↔ light AUC 0,82 (cỡ BOX trước đây chỉ 0,55–0,60, T2-S13) → ủng hộ đo vết thay box (QĐ 222); kèm "che vân" (coh / cạnh ~0,7) khớp H-05.
2. **Dùng được (riêng Hydro):** deposit = vết **phá vân + tối hơn + ít bóng** so nền (AUC 0,80–0,84); LineVue cùng chiều nhưng ít mẫu.
3. **Giới hạn A — mảng to bị nuốt:** vết chỉ ~1,5 % box → điều kiện chạy **EXP-068 (pixel v4) ĐÃ ĐỦ** — cần Andy duyệt 068.
4. **Giới hạn B — deposit có màu / sáng:** cách đo chỉ tìm vết TỐI → bỏ sót deposit vàng / cam / trắng. Cần nhánh "vết MÀU" (lệch màu so nền, như quét nâu đỏ) — **chưa có trong kế hoạch** → đề xuất thêm vào EXP-068.
5. **Vết tối rõ ngoài box Hydro 67 / khung** (29 to) → mọi luật "vết tối rõ = lỗi" trên cả ảnh sẽ báo nhầm nặng; chỉ dùng trong vùng đã có box / ứng viên.
Ngưỡng: không chốt (gold Hydro chưa chia, ALN-025).

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — sau QĐ 222 / 223 + Andy "ok cho kế hoạch thử" → APPROVED QĐ 224 |
| v0.2 | 2026-11-10 | §0 khung chương trình QĐ 225 + danh mục EXP-068…076 (DRAFT); §1–3 đợt 1 không đổi |
