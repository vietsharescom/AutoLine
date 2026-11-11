# ALN-EXP-079 — Áp bảng đặc tính kỹ thuật lên đầu ra B0: bộ kiểm box có làm pipeline tốt hơn không
ID: ALN-EXP-079 | Version: v0.3 | Status: APPROVED — QĐ 237 (Andy "ưu tiên cho chạy thử mà chưa cần kế hoạch thử nghiệm viết sau") · ĐÃ CHẠY lượt thử 11/11 | Date: 2026-11-11
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 109 (ngoại lệ QĐ 237) / 131 / 161 / 164 / 192 / 201 / 235 · [EXP-078](../ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/BAO_CAO_THU_NGHIEM.md) · [RPT-037 §0 P1](../../docs/records/reports/ALN-RPT-037_20261110_KE_HOACH_DAC_TINH_THEO_LOI_MODEL/README.md) · tiêu chuẩn T2-S0 / T2-S15 / T2-G4 | Bước pipeline: 8 (ô 5 Good enough?)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-079/` · Code: [kiem_box.py](kiem_box.py)
Loại: thử hậu xử lý offline trên đầu ra B0 đã lưu | Train? KHÔNG · GPT? KHÔNG · E3? KHÔNG · 0 USD · không đổi `stage1_nhap.yaml`
⚠️ **Kế hoạch viết SAU khi chạy (QĐ 237)** — tiêu chí §2 là luật A–D đề xuất sẵn (EXP-076 §2b), không chọn sau khi xem số; vẫn đọc thận trọng.

## 1. Mục đích
Andy: *"bảng đặc tính hiện nay có thể áp dụng ngay và cho chạy thử mẫu test xem pipeline có hiệu quả không"* · *"tôi muốn biết bảng đặc tính kỹ thuật có tác dụng"* · *"cần thử để biết bảng đặc tính nên viết chi tiết thế nào"*.
**Gỡ lỗi nào trên B0:** báo nhầm = 67–73 % công người (EXP-078), chủ yếu box chỉ-GPT.

## 2. Dữ liệu · cách làm · tiêu chí
- **Data:** đầu ra B0 **đã có** (ô 3–4 GPT + RF → B0) trên pilot T11 23 ảnh / 76 vết (OOF 2 seed) + Q4 30 ảnh / 55 vết (3 seed). Kiểm ở **ô 5 Good enough?**. Không đụng ô 1 define class, không E3.
- **Kiểm** (không dò trên dữ liệu này; ⚠️ **chỉ K4 + K6 lấy từ bảng tiêu chuẩn** — K1 / K2 / K3 là luật hình học Claude đặt ở EXP-078, xem §2b): K1 mép (≤ 0,5 sợi) · K2 vạch (cạnh ngắn ≤ 0,35 sợi, dài / ngắn ≥ 4) · K3 chấm (≤ 0,36 sợi²) · K4 không vết rõ (không có thành phần ≥ π(0,15 sợi)² px lệch ≥ 30 % so nền — T2-S15 + chấm T2-S0) · K6 gộp vùng dày đặc (≥ 3 box, khe ≤ 0,5 sợi — T2-G4). Box GPT + RF cùng chỉ: miễn kiểm. Bóng T1-15: chưa áp (chưa khoá).
- Box bị cờ = người bỏ qua (đo thử). Chấm như B0: P / R / F1 @IoU 0,3 · R tâm · thao tác / ảnh.
- **Tiêu chí (luật A–D đề xuất EXP-076 §2b):** **A** = thao tác giảm **và** R tâm giảm ≤ 0,03 ở cả 2 tập · **B** = cùng chiều nhưng chỉ 1 tập · **C (gây hại)** = R tâm giảm > 0,03 hoặc thao tác tăng.


### 2b. Mapping kiểm ↔ bảng tiêu chuẩn ↔ code (sửa 11/11 theo Andy hỏi "bảng nào, tiêu chí gì, link mapping")
Bảng: [`configs/tieu_chuan_ky_thuat.yaml`](../../configs/tieu_chuan_ky_thuat.yaml) → Excel [ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx](../../docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx). Code: [kiem_box.py](kiem_box.py) — **ngưỡng gõ cứng dòng 31, KHÔNG đọc từ YAML**.
| Kiểm | Ngưỡng trong code | Dòng tiêu chuẩn | Khớp bảng? |
|---|---|---|---|
| K1 mép | tâm box ≤ **0,5 sợi** tới mép mask (`MEP`, dòng 31 · dùng dòng 144) | T2-S15 có "bỏ bóng dọc MÉP: cách mép < **0,25** sợi **và** dài ≥ 0,5 **và** cao / rộng ≥ 4" — áp cho **vết pixel**, không cho box | ❌ **Claude đặt** (EXP-078), khác bảng |
| K2 vạch | cạnh ngắn ≤ **0,35 sợi** và dài / ngắn ≥ **4** (`VACH_N`, `VACH_TL` · dòng 147) | T1-09 vết nhỏ nhất ≥ **0,25** sợi · T2-B1 "dưới 0,25 sợi hoặc dài < 1 sợi → **cờ sát ngưỡng**" (không loại) | ❌ **Claude đặt**, khác bảng |
| K3 chấm | diện tích box ≤ **0,36 sợi²** (`CHAM` · dòng 149) | T2-S16 chấm / mốc: vết **≤ 0,014 sợi²** (vết pixel, không phải box) | ❌ **Claude đặt**, khác bảng |
| K4 không vết rõ | không có thành phần ≥ π(0,15 sợi)² px lệch ≥ **30 %** so vành (`TL` · hàm `co_vet_ro` dòng 43 · dùng dòng 151) | **T2-S15** ngưỡng thấy rõ **0,30** (QĐ 217) + cỡ chấm theo luật T2-S0 / T2-S3 | ✅ có nguồn bảng (cách áp lên box là của Claude) |
| K6 gộp vùng | ≥ 3 box, khe ≤ **0,5 sợi** (`KHE_VUNG` · hàm `gop_vung` dòng 64) | **T2-G4** "3 vết · 0,5 sợi" + QĐ 164 | ✅ |
→ Kết quả "C — gây hại" của K1 / K2 / K3 là của **luật Claude tự đặt**, chưa phải của bảng tiêu chuẩn. Lượt sau: code đọc ngưỡng từ YAML (mỗi kiểm ghi mã dòng), và bảng thêm cột "ngưỡng lọc box" đo trên TP ↔ FP.

## 3. Cách chạy
`python experiments/ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/kiem_box.py` (lượt thử chạy trực tiếp; lượt chính thức qua `run_exp.py`).

## 4. Kết quả (lượt thử 11/11, V0 — [ket_qua.json](ket_qua.json))
![so sánh](figs/so_sanh.png)
| Biến thể | Pilot P · R · **F1** · R tâm (Δ) · thao tác (Δ) | Q4 P · R · **F1** · R tâm (Δ) · thao tác (Δ) |
|---|---|---|
| **B0** | 0,33 · 0,55 · **0,41** · 0,74 · 4,63 | 0,16 · 0,39 · **0,23** · 0,77 · 4,19 |
| K1 mép | 0,36 · 0,47 · 0,41 · 0,63 (−0,11) · 4,02 (−0,61) | 0,14 · 0,30 · 0,19 · 0,65 (−0,12) · 4,04 (−0,14) |
| K2 vạch | 0,29 · 0,34 · 0,31 · 0,50 (−0,24) · 4,48 | 0,17 · 0,30 · 0,21 · 0,64 (−0,13) · 3,44 |
| K3 chấm | 0,32 · 0,38 · 0,35 · 0,53 (−0,21) · 4,20 | 0,19 · 0,34 · 0,25 · 0,61 (−0,16) · 3,34 |
| K4 không vết rõ | 0,34 · 0,32 · 0,33 · 0,46 (−0,28) · 3,85 | 0,22 · 0,33 · 0,27 · 0,61 (−0,16) · 2,81 |
| K1–4 | 0,32 · 0,18 · 0,23 · 0,28 (−0,46) · 3,63 | 0,18 · 0,17 · 0,17 · 0,33 (−0,44) · 2,67 |
| **K6 gộp vùng** | 0,33 · 0,49 · 0,39 · 0,66 (−0,08) · 4,52 (−0,11) | **0,19 · 0,40 · 0,26** · 0,70 (−0,07) · **3,64 (−0,54)** |
Box bị cờ (trên ~130 box / tập): pilot K1 27 · K2 37 · K3 42 · **K4 60** · Q4 K1 16 · K2 35 · K3 37 · **K4 53**.
![ảnh kiểm](figs/anh_kiem.png)

### 4b. Lượt v2 (11/11, Andy "sửa ngay tăng hiệu quả đặc tính kỹ thuật và chạy lại ngay") — [kiem_box_v2.py](kiem_box_v2.py) · [ket_qua_v2.json](ket_qua_v2.json)
**Sửa:** không gõ cứng ngưỡng. Đo 9 đặc trưng của box máy **ĐÚNG** (khớp / nằm trên vết, 118 box) ↔ **SAI** (xoá, 126 box) trên B0 **pilot OOF** → mỗi đặc trưng: ngưỡng loại nhiều box sai nhất mà chỉ loại 5 % box đúng → giữ đặc trưng AUC ≥ 0,65 → **ghi dòng mới [T2-L1](../../configs/tieu_chuan_ky_thuat.yaml) "Ngưỡng lọc box máy"** → code **đọc lại từ YAML** → áp pilot + **Q4 một lần**.
| Đặc trưng (pilot) | AUC đúng ↔ sai | Loại box sai (ở 5 % box đúng) |
|---|---|---|
| **tương phản p95 trong box** | **0,72** | **21 %** (loại khi < 0,33) |
| vết lệch ≥ 0,30 lớn nhất (T2-S15) | 0,60 | 25 % |
| dài / ngắn · cạnh ngắn · mép · chỉ-GPT · điểm RF · diện tích · số box gộp | 0,50–0,57 | 0–18 % |
→ Chỉ **tương phản p95** đạt AUC ≥ 0,65 → T2-L1 = "tương phản p95 < 0,33 → cờ".

![v2](figs/v2_so_sanh.png)
| Biến thể | Pilot P · F1 · R tâm (Δ) · thao tác (Δ) | **Q4 (một lần)** P · F1 · R tâm (Δ) · thao tác (Δ) |
|---|---|---|
| B0 | 0,33 · 0,41 · 0,74 · 4,63 | 0,16 · 0,23 · 0,77 · 4,19 |
| **+ T2-L1 (tương phản p95)** | **0,36 · 0,42** · 0,70 (−0,03) · **4,20 (−0,43)** | **0,17 · 0,24 · 0,76 (−0,01) · 3,89 (−0,30)** |
| + K6 gộp vùng | 0,33 · 0,39 · 0,66 (−0,08) · 4,52 | 0,19 · 0,26 · 0,70 (−0,07) · 3,64 |
| + T2-L1 + K6 | 0,36 · 0,40 · 0,63 (−0,11) · 4,11 | 0,21 · 0,27 · 0,70 (−0,07) · 3,34 (−0,84) |
**Kết luận v2:** **T2-L1 có tác dụng.** Q4 (chưa dùng chọn ngưỡng): thao tác −0,30 / ảnh (−7 %), F1 +0,01, R tâm −0,006 → **mức A trên Q4**. Pilot (chính tập chọn ngưỡng): −0,43 thao tác, R tâm −0,033 (sát ngưỡng 0,03) → **B**. K6 gộp vùng giảm thao tác nhiều nhất nhưng mất vết (R tâm −0,07) → cần điều kiện chặn gộp (P2). **Bài học viết bảng:** đặc trưng tách box đúng / sai **không phải** cỡ / hình / mép (AUC ~0,5), mà là **độ tương phản trong box**. Bảng cần viết theo đặc trưng đo trên box máy (cột lọc), không theo vết ↔ nền.

### 4c. Lượt v3 (11/11 phiên 36, Andy "làm NGAY — QĐ 237 áp tiếp") — T2-L1 trên 2 bộ CHƯA dùng chọn ngưỡng — [kiem_box_v3.py](kiem_box_v3.py) · [ket_qua_v3.json](ket_qua_v3.json)
**Gỡ lỗi nào trên B0:** box máy báo nhầm, đo trên box cuối B0 của chính L01 / E2. **Ngưỡng:** đọc YAML [T2-L1](../../configs/tieu_chuan_ky_thuat.yaml) `loc_box.tp95` < 0,3306, không chọn lại. Box GPT + RF cùng chỉ được miễn. Cấu hình `stage1_nhap.yaml` hiện hành.
- **L01:** [lô Stage 1](../../runs/STAGE1/lo_L01) gồm 10 ảnh / 60 vết, GPT v2.3 + RF `p23_hydro1_s0` có sẵn, nhãn [stage1_L01_khoa_20261105_qd138.json](../../runs/ALN-176/cvat/stage1_L01_khoa_20261105_qd138.json). ⚠️ Nhãn do người sửa từ nháp máy nên **nghiêng theo máy**.
- **E2:** 10 ảnh / 27 vết (+ 21 vùng bất định), nhãn [e2_khoa_20261105_qd138.json](../../runs/ALN-176/cvat/e2_khoa_20261105_qd138.json). RF `p23_hydro1_s0` chạy mới trên GPU máy (978 box thô, 0 USD), **không GPT** nên B0 chỉ có phần RF.

![v3](figs/v3_so_sanh.png)
| Bộ | Biến thể | P | R | **F1** @0,3 | R tâm (Δ) | box / ảnh | thao tác / ảnh (Δ) | vết mất | Luật |
|---|---|---|---|---|---|---|---|---|---|
| L01 | B0 | 0,81 | 0,85 | **0,83** | 0,85 | 6,3 | 2,10 | — | |
| L01 | + T2-L1 | 0,79 | 0,77 | **0,78** | 0,77 (−0,083) | 5,8 | 2,60 (+0,50) | 6 | **C** |
| E2 | B0 (chỉ RF) | 0,35 | 0,37 | **0,36** | 0,52 | 3,7 | 3,20 | — | |
| E2 | + T2-L1 | 0,35 | 0,37 | **0,36** | 0,52 (0) | 3,7 | 3,20 (0) | 0 | **D** (không cờ box nào) |

![ảnh](figs/v3_anh.png)
**Vì sao:**
- L01 cờ 5 / 63 box, và **cả 5 đều là box đúng**: 4 box GPT nằm trên vết mờ, 1 box RF. Không cờ trúng box sai nào.
- Box sai của B0 trên L01 / E2 có tương phản p95 trung vị **0,85**, cao như box đúng. Như vậy báo nhầm ở hai bộ này là vết **rõ** (chấm / khe / loá), không phải box GPT trên nền trơn như pilot / Q4.
- E2 không có GPT, box RF thấp nhất có p95 = 0,40 > 0,33 nên T2-L1 không cờ box nào. Trên E2, T2-L1 **chưa được kiểm thật**.

**Kết luận v3:** T2-L1 **không tổng quát**: Q4 = A, pilot = B, **L01 = C**, E2 = không kiểm được. **Không đưa vào `stage1_nhap.yaml`**; T2-L1 giữ trạng thái TẠM. Đặc trưng tương phản chỉ bắt được box GPT trên nền trơn. Muốn gỡ báo nhầm ở box rõ thì phải dùng đặc trưng khác (hình dạng chấm / khe, bụi / mốc — EXP-045: 43 % box rác là bụi / mốc).

> ⚠️ **SỬA KẾT LUẬN (11/11, CA-044):** kết luận v1 "bảng gây hại" là **SAI**. v1 dùng 3 luật Claude tự đặt (K1–K3) và đem box bị cờ đi **xoá**, trong khi bảng ghi "TẠM — chỉ cờ". Cái gây hại là luật + cách áp của Claude, **không phải bảng tiêu chuẩn**. Cách áp đúng (gợi ý lớp / cờ / gom, không xoá, đọc YAML theo mã dòng): EXP-081 (QĐ 239) + RPT-037 §0.6.

## 5. Kết luận — **C (gây hại) với mọi kiểm theo ngưỡng hiện tại** (K1–K3 là luật Claude, không phải bảng — §2b); K6 gộp vùng là tín hiệu tốt nhất nhưng vẫn mất vết
1. **Bảng đặc tính hiện tại CHƯA dùng được để lọc box:** mỗi kiểm cắt **20–46 % box** nhưng **precision gần như không đổi** (pilot 0,33 → 0,29–0,36) → kiểm **không phân biệt box đúng / sai**, cắt cả vết thật → R tâm giảm 0,08–0,28 (vượt 0,03).
2. **Vì sao:** ngưỡng trong bảng được đo theo **"vết khác nền thế nào"** trong box chuyên gia, **không** theo **"box máy đúng khác box máy sai thế nào"**. Long scratch LineVue thật cũng **mảnh (vạch), nhỏ, mờ, gần mép** → bị K2 / K3 / K4 / K1 cắt nhầm.
3. **K6 gộp vùng dày đặc** có lợi rõ nhất (Q4 F1 0,23 → 0,26, thao tác −0,54) nhưng R tâm −0,07 → cần điều kiện không gộp qua vết tách xa (đúng việc P2).
4. **Bảng đặc tính nên viết thế nào (trả lời Andy):** mỗi dòng dùng để lọc phải có thêm **3 cột đo trên box MÁY**:
   - **(a) đặc trưng + ngưỡng tách box đúng / sai** (AUC TP ↔ FP trên đầu ra B0, không phải vết ↔ nền);
   - **(b) % box sai bị loại / % box đúng bị loại** ở ngưỡng đó;
   - **(c) theo lớp** — vì scratch mảnh, deposit loang.
   Ví dụ: "vạch" là dấu hiệu **của scratch thật**, không phải của rác → không dùng làm luật loại.

**Việc kế đề xuất:** đo **phân bố đặc trưng của box TP ↔ FP trên B0** (pilot OOF), mỗi đặc trưng (cỡ, tương phản, phá vân, cạnh, nhám, màu, vị trí, nguồn GPT / RF, điểm RF) → chọn ngưỡng trên pilot, kiểm Q4 một lần → ghi 3 cột (a)(b)(c) vào bảng tiêu chuẩn. Đây chính là "đặc tính kỹ thuật để lọc box" đúng mục đích.

Giới hạn: tiêu chí viết sau khi chạy (QĐ 237) · pilot dùng chọn ngưỡng nhiều lần · ~15 video · bóng chưa áp · E2 chưa có.

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-11 | Lượt v3 (phiên 36, QĐ 237 áp tiếp): T2-L1 đọc YAML trên L01 (C: cờ 5 box đều đúng, mất 6 vết) + E2 chỉ RF (không cờ box nào) → không tổng quát, không đưa vào vận hành |
| v0.2 | 2026-11-11 | Lượt v2: ngưỡng đo trên box đúng ↔ sai (pilot), ghi YAML T2-L1, đọc từ YAML; T2-L1 tương phản p95 → Q4 mức A, pilot B |
| v0.1 | 2026-11-11 | QĐ 237 — chạy thử trước, README + kết quả viết ngay sau |
