# ALN-FID-000 — Thước đo AutoLine (hợp đồng chỉ số): một bộ luật đo · 2 tầng · đơn vị · mẫu số · ghép · KTC · nghiệm thu · báo cáo
ID: ALN-FID-000 | Version: v0.9 | Status: APPROVED | Date: 2026-11-04 · **v1.0 APPROVED — QĐ 359** (Andy Tin #1956; §3.16 gói GT, QĐ 322 / 351–354; câu 22 / 22b / 23 theo khuyến nghị — ngưỡng §3.8 / δ / N6 / M6 vẫn TẠM)
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (mã tập QĐ 352) · đặc tả = [Sổ đặc tính REF-018 V3](../records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) · gói GT cùng [FID-002 v0.7](ALN-FID-002_20261101_GOLD_LINEVUE.md) · README EXP-113 v1.1 · README T47
Truy vết: SRS-CS-002, SRS-CS-006, SRS-CS-009, SRS-CS-010, SRS-S1-004, SRS-S1-006, SRS-S1-007, SRS-S2-004, SRS-DATA-014, BO-04, ACC-03, ACC-04, ACC-05, OPN-07 | Bước pipeline: 5 · J02 (dùng lại ở bước 8 · J05)
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: đặc tả (văn bản này) → code `src/autoline/score.py` · `src/autoline/stats.py` (chép đợt 3a, FID-005) + test canary
Dự án: AutoLine (project_id: autoline)
Đầu vào: ALN-EXP-000 v1.0 · ALN-EXP-010 v1.2 (V0) · ALN-CONS-002…005 · ALN-CONS-006 / 007 (một thước) · **ALN-CONS-008 (GPT phản biện v0.3)** · QĐ 5 / 11 / 15 / 18 / 22 · Andy tin #138, #142, #144 ("ok" hướng v0.4)

## 1. Mục tiêu (1–2 câu)
**AutoLine có MỘT thước đo**: một bộ luật đo bất biến cho mọi bộ dữ liệu và mọi khách (Andy tin #138; CONS-007). Bản v0.4 là **hợp đồng chỉ số**: khoá **đại lượng cần đo và cách đo** (định nghĩa, mẫu số, đơn vị, cấu trúc KTC). **Ngưỡng nghiệm thu để tạm, chưa khoá** (CONS-008, Andy tin #144): ngưỡng chỉ có ý nghĩa khi đại lượng đã đúng, và phải có số đo giờ người làm căn cứ.

## 2. Phạm vi — làm / không làm
**Làm:** 4 tầng của thước (§3.0) · **2 tầng đánh giá**: chất lượng kỹ thuật và hiệu quả quy trình (§3.3) · **chỉ đầu ra box** · ngưỡng tạm (§3.8) · canary C01–C18 + phản chứng (§5).
**Không làm (v0.4):**
- đầu ra **OBB / mask**: mở rộng sau, khi sản phẩm có loại đầu ra đó; **[đã mở]** mask vào phạm vi từ **N12 v0.7** (QĐ 119 / 120) và **M7 v1.0** (§3.16, bảng 3.16b) — mask là chỉ số tầng 1 **riêng**, không vào mẫu số / điều kiện cổng box (§3.3 giữ cho box);
- khoá ngưỡng và δ: chốt sau khi có S1-007 / EXP-004 / EXP-006;
- code chia gold (FID-001) · bộ kiểm LineVue (FID-002, FID-007) · đo giờ người (FID-010 / EXP-006 là nơi đo) · Stage 0 (FID-008). Không chạy model.

## 3. Cách làm (đầu vào → xử lý → đầu ra; lệnh / model / cấu hình)
### 3.0 Một thước, 4 tầng
| Tầng | Chung cho mọi miền? | Mục |
|---|---|---|
| **1. Chỉ số** | **một bộ** | đơn vị §3.2 · chỉ số §3.3 · ghép §3.4 · IoU §3.5 · R@K §3.6 · KTC §3.9 |
| **2. Giao thức** | luật chung; **tập chấm riêng theo bộ** (FID-001 / FID-002 tạo, không đổi chỉ số / ngưỡng) | §3.1 |
| **3. Luật nghiệm thu** | **một logic** (3 trạng thái theo cận KTC) | §3.7–§3.8 |
| **4. Báo cáo** | **một khối mẫu**, luôn riêng từng miền | §3.11 |
**Không có "thước Hydro" hay "thước LineVue"**: như một barem cho nhiều đề thi.
**Luật bất biến:** không sửa FID-000 chỉ vì một miền không đạt. Sửa thước chỉ khi có lý do kỹ thuật, có phiên bản mới, và chấm lại kết quả cũ trên cùng dự đoán nếu muốn so.

### 3.1 Giao thức: miền, tập chấm, vai trò
| Miền | Vai trò | Vào cổng nghiệm thu? |
|---|---|---|
| **Hydro** (ALN-DS-002, phòng thí nghiệm, nhãn chuyên gia) | **miền nguồn**: train, phát triển, so sánh, kiểm tụt | **không** |
| **LineVue** (ALN-DS-003, hiện trường khách đầu tiên) | **miền khách đích** | **có** — cổng hiện tại (A) |
| Khách 2, 3… | miền triển khai khi AutoLine **cam kết hỗ trợ** | có → cổng D (§3.8) |
```
HYDRO — miền nguồn                                      LINEVUE — miền khách đích
193 nhóm → 114 cụm chung khung (FID-001)                chia theo VIDEO (FID-002)
├─ ~~HOLDOUT ~20 % cụm~~ BỎ (QĐ 25) — Hydro: 5-fold toàn bộ,         ├─ GOLD = video holdout, Andy vẽ theo chuẩn Hydro
│   chấm 1 lần cuối dự án, chỉ số tổng, kiểm tụt         │   KHÔNG train · KHÔNG chọn model / ngưỡng → CỔNG (A)
└─ PHÁT TRIỂN ~80 % → 5-fold theo cụm                   ├─ (sau) TẬP HIỆU CHỈNH LineVue = video khác gold
    mỗi fold: train (4 / 5) ─┬─ validation = tập hiệu   │   — chỉ để chỉnh ngưỡng confidence theo miền
                             │   chỉnh Hydro (theo cụm) └─ (sau, Stage 1) TRAIN LineVue = video khác, Andy sửa nháp
                             └─ phần chấm (1 / 5)
```
| Tập | Dùng để | Có train không |
|---|---|---|
| **Tập hiệu chỉnh** (validation Hydro, theo cụm, **lấy bên trong 4 / 5 phần train của fold đó — không bao giờ là 1 / 5 phần chấm**, QĐ 26 (2); sau này thêm tập hiệu chỉnh LineVue) | chọn cấu hình, checkpoint, **ngưỡng confidence** | không, trong fold đó |
| Phần chấm k-fold Hydro | phát triển, giữ / bỏ thay đổi (QĐ 15); mỗi nhóm chấm đúng 1 lần, gộp dự đoán 5 fold | có, ở fold khác |
| ~~Holdout Hydro~~ | **BỎ — QĐ 25** (2026-10-30): Hydro không có holdout; toàn bộ vào 5-fold theo cụm. Bộ test cuối (CS-009, ACC-05) = gold khách LineVue | — |
| **Gold LineVue** | **cổng nghiệm thu**; **không** dùng để chọn model / ngưỡng | không bao giờ |
- **Làm rõ sơ đồ (v0.6, GPT P0-1; luật đã có ở QĐ 26 (2), không đổi):** mỗi fold ngoài = 4 / 5 cụm **train ngoài** (trong đó tách **train trong** + **hiệu chỉnh trong** để chọn cấu hình / checkpoint / ngưỡng) + 1 / 5 cụm **chấm ngoài** (chỉ chấm, không chọn gì). Dò hướng: train 3 / chọn 1 / chấm 1. Gộp dự đoán chấm ngoài của 5 fold → mỗi nhóm chấm đúng 1 lần. Cụm đã dùng để chọn thì không là phần chấm độc lập của fold đó.
- Hôm nay thước chỉ chấm được trên Hydro; LineVue chỉ chấm khi có gold FID-002. Trước đó mọi số LineVue là **thăm dò**.
- ~~**Nguồn đáp án** (BH-M4): chỉ do người (Hydro: chuyên gia Hydro-Québec; LineVue: Andy theo chuẩn Hydro). Không dùng nhãn v1.5 (QĐ 12) hay box do model đang chấm sinh ra. Chỉ 7 lớp Hydro (QĐ 18).~~ → **v1.0 §3.16 M4**: đáp án = **người verify** theo Pixel GT Spec (V4) trên đề xuất máy từ **nguồn đóng băng khác bản đang chấm**; box của **bản đang chấm** vẫn cấm; cây lớp AutoLine (QĐ 324); không dùng nhãn v1.5 (QĐ 92).
- **Gold giữ nguyên như người vẽ:** **không tự gộp** các box cùng lớp, cùng nhóm, cùng khung (85 box — EXP-010 S2), vì có thể là 2 vết thật (CONS-008). Báo riêng số ca. Nếu cần gộp thì Andy phân xử trên ảnh mẫu, ghi thành phiên bản gold mới.
- **LineVue 3 trạng thái nhãn:** *confirmed clean* · *customer good flag* (không phải nhãn âm — SRS-DATA-014) · *unknown*. Chỉ *confirmed clean* dùng để đo báo nhầm.

### 3.2 Đơn vị — phân tầng
| Tầng | Đơn vị |
|---|---|
| **Ghép** | box trên từng khung |
| **Gộp Recall phát hiện** | **cặp (nhóm, lớp)**; nhóm báo kèm. Hydro: 193 nhóm · 236 cặp. LineVue: vết có mã xuyên khung |
| **Gộp Coverage** | (nhóm, lượt) → trung bình theo nhóm |
| **Gộp Precision / báo nhầm** | box / khung |
| **Lấy mẫu lại (KTC)** | theo từng chỉ số, §3.9 |
| **Phân tầng báo cáo** | lớp · cáp (Hydro) / video (LineVue) · lượt · miền |
| **Chia tập** | Hydro: cụm chung khung (114) · LineVue: video (kiểm nhóm–video liên thông khi có mã vết) |
- 193 nhóm, 114 cụm, 3 cáp, 18 video, ảnh, box là các đơn vị khác nhau; **không** đơn vị nào là "số mẫu độc lập thống kê". **30–50 ảnh không phải 30–50 mẫu.**
- **Luật vết nhỏ:** box gold có cạnh ngắn < 16 px (Hydro: 3 / 3.864) vẫn tính, báo riêng.

### 3.3 Chỉ số — 2 tầng (sửa v0.4)
**Tầng 1 — chất lượng kỹ thuật** (đo tại điểm vận hành cố định, IoU 0,5):
| Chỉ số | Định nghĩa + mẫu số | Vai trò |
|---|---|---|
| **Recall phát hiện (nhóm, lớp)** | số cặp (nhóm, lớp) **được phát hiện ít nhất một lần** / tổng cặp có trong tập chấm. Một cặp được phát hiện khi có ≥ 1 khung có dự đoán đúng lớp, IoU ≥ 0,5 với một box gold của cặp. **Không** phải tỉ lệ phát hiện đầy đủ vết | chính |
| Recall phát hiện nhóm | nhóm có ít nhất 1 lớp được phát hiện | báo kèm (không thay cặp) |
| **Raw-frame Coverage** | box gold được ghép trúng / box gold, trên **mọi khung có gold** của tập chấm. Tính theo (nhóm, lượt) rồi trung bình theo nhóm; báo kèm bản gộp theo box | chính — năng lực model trên dữ liệu gốc |
| **Workflow Coverage** | như trên nhưng chỉ trên **các khung thực sự đưa người sửa** (sau thu gọn EXP-001). Hydro không thu gọn nên bằng Raw-frame | chính khi có thu gọn — chất lượng đầu vào của quy trình |
| **Precision box** | TP / (TP + FP). **Precision 0,30 ⇔ 2,33 box sai / 1 box đúng** ((1 − 0,30) / 0,30) | chính |
| **Báo nhầm trên khung sạch đã xác nhận** | FP / khung sạch · % khung sạch có ≥ 1 FP · theo video. Mẫu số chỉ gồm khung *confirmed clean* | báo; thành điều kiện cổng khi có tập CT-019 (§3.8) |
| Box ở mép ảnh · box "rất nhỏ" (EXP-010 S6) | báo riêng | phụ |
**Mẫu số của Coverage:** chỉ tính box gold **thực sự có mặt và được gán nhãn** trong khung đủ điều kiện chấm. Một lượt không quan sát thấy vết (không có box gold) **không** bị tính là sót.

**Tầng 2 — hiệu quả quy trình** (cổng thật cho giá trị sản phẩm — SRS-S1-004 / S1-007; nơi đo: FID-010 / EXP-006):
| Chỉ số | Định nghĩa |
|---|---|
| **Tiết kiệm thời gian** | 1 − (giờ sửa nháp AutoLine / giờ vẽ tay), cùng tập ảnh / vết, cùng chuẩn vẽ, cùng người hoặc người được kiểm soát. Giờ sửa gồm xoá box sai, chỉnh box lệch và vẽ thêm box sót |
| Mốc giờ vẽ tay | phút / ảnh và phút / vết, vẽ từ đầu không nháp (S1-007; đo ở lượt 1 vẽ mù khi Andy vẽ FID-002) |
| Tỉ lệ box xoá / chỉnh / thêm | trên mỗi ảnh, mỗi vết |
| % ảnh có nháp vô ích | nháp làm chậm hơn vẽ tay |
Hai tầng **không cộng thành một điểm**. Chỉ số kỹ thuật không thay thế được hiệu quả công việc thực tế.

### 3.4 Ghép (BH-M2 · AIMS E11-3)
1. Ghép **trong từng khung**, **theo lớp**, **1–1**.
2. Chỉ nhận cặp **IoU ≥ 0,5** (0,5 là ghép).
3. **Ưu tiên số cặp hợp lệ lớn nhất**, sau đó mới tối đa tổng IoU.
4. **Sai lớp, đúng vị trí = 1 FP + 1 FN.**
5. Hai dự đoán cùng khớp một gold → 1 TP + 1 FP.
6. **Ngưỡng confidence khoá trước** khi chạy gold, chọn trên **tập hiệu chỉnh** (§3.1). Ngưỡng riêng cho một miền chỉ được chọn trên **tập hiệu chỉnh của miền đó** (video khác gold). Hiện LineVue chưa có tập hiệu chỉnh → dùng ngưỡng Hydro, ghi rõ trong báo cáo. Ngưỡng là **cấu hình vận hành**, không phải định nghĩa chỉ số.
7. Kết quả gọi là **"đánh giá tại điểm vận hành cố định"**, không gọi là COCO AP.
8. **Không phân lớp** (nguồn nháp 1 lớp, vị trí chấm của C — SRS-S1-004): ghép bỏ qua lớp, báo riêng "chỉ vị trí".

### 3.5 IoU (BH-M3 · E10 · BO-04) — chỉ box
- **Chính: IoU 0,5** (box thẳng).
- **Chẩn đoán:** **IoU 0,75** (định vị chặt) · **ghép tâm 1–1** (tâm dự đoán nằm trong box gold) · IoU 0,3 (so với số cũ LVL). Ghép tâm **không** thay IoU làm số chính: nó không kiểm được kích thước và hình dạng box. Báo **theo lớp**, nhất là lớp mảnh / chéo (long scratch, spaced).
- Lý do 0,5: cạnh ngắn box Hydro trung vị 56–130 px, chỉ 3 box < 16 px (EXP-000 T3).
- Model có điểm: báo thêm mAP@[.5:.95] + AP50 theo COCO (E10), tách khỏi số ở điểm vận hành cố định.

### 3.6 R@10 (SRS-S1-006 · E11-4) — số phụ, không làm cổng
- **10 box tổng cộng mỗi ảnh**, không phải 10 box / lớp.
- **NMS chạy trước** (cùng lớp, IoU 0,5), rồi mới lấy 10 box điểm cao nhất. **Làm rõ (v0.6):** sau NMS theo lớp, xếp **toàn bộ** box còn lại của ảnh theo confidence, lấy tối đa 10 / ảnh — không lấy top-10 từng lớp.
- Cặp (nhóm, lớp) được tính tìm thấy khi **≥ 1 khung** có box đúng trong top 10.
- K = 10 khoá. Nguồn không có điểm → không tính, ghi lý do.
- Canary: hai vết thật nằm sát nhau, NMS không được xoá box đúng của vết thứ hai (C17).

### 3.7 Đủ dữ liệu + phạm vi lớp (sửa v0.4)
- **Phạm vi lớp hỗ trợ** khai **trước khi chấm**: danh sách lớp AutoLine cam kết cho miền đó. ~~Mặc định 7 lớp Hydro.~~ **v1.0:** mặc định = các lá cây lớp AutoLine **có trong nguồn đó** (QĐ 324 / 351 B7); ghi "đủ bằng chứng cho X / N lớp" (N = số lá trong phạm vi), lớp không có mẫu → NOT_AVAILABLE.
- Báo **trạng thái từng lớp** trong phạm vi (YES / NO / INCONCLUSIVE). **Không được tuyên bố "hỗ trợ đủ 7 lớp"** khi có lớp INCONCLUSIVE hoặc NO; ghi rõ "đủ bằng chứng cho X / 7 lớp".
- Lớp có **< 30 nhóm** trong tập chấm → "chưa đủ để kết luận theo lớp" (**QĐ 11**). Căn cứ thêm: độ rộng KTC dự kiến (§3.9). Hydro: bent 15 · welded 17 · long scratch 24 · crushed 29.
- Một miền chỉ kết luận YES / NO khi **đủ số vết độc lập** (đếm theo cặp (nhóm, lớp), số video, số khung sạch đã xác nhận). Thiếu thì **INCONCLUSIVE**, không nới luật. Lát mỏng EXP-004 (30–50 ảnh) là **thăm dò**.

### 3.8 Luật nghiệm thu — logic khoá, **ngưỡng TẠM** (sửa v0.4)
**Logic (khoá):**
- Mỗi miền, mỗi tầng ra một trạng thái: **YES** = cận dưới KTC 95 % của mọi chỉ số chính ≥ ngưỡng **và** đủ dữ liệu · **NO** = cận trên của ít nhất một chỉ số < ngưỡng · còn lại **INCONCLUSIVE**.
- **Cổng giao hàng:** tầng 1 YES (điều kiện cần) **và** tầng 2 YES (điều kiện đủ, giá trị sản phẩm).
- **Hiện tại — A:** xét trên miền LineVue (gold). **Nhiều miền đã cam kết — D:** mọi miền phải YES; một miền NO → NO; một miền INCONCLUSIVE → INCONCLUSIVE; không bỏ miền thiếu dữ liệu.
- **Không** dùng số gộp dữ liệu thô (B) hay trung bình theo miền (C) làm cổng. Ví dụ: recall 0,90 trên 190 nhóm Hydro + 0,20 trên 30 vết LineVue → gộp 0,805, che chỗ hỏng.
- Hydro báo cùng chỉ số để phát triển / kiểm tụt; không vào cổng.

**Ngưỡng (TẠM — chưa khoá, dùng cho lát mỏng EXP-004 và để theo dõi):**
| Tầng | Chỉ số | Ngưỡng tạm | Chốt khi |
|---|---|---|---|
| 1 | Recall phát hiện (nhóm, lớp) | 0,50 | có S1-007 + EXP-004 / EXP-006 |
| 1 | Workflow Coverage (Raw-frame nếu chưa thu gọn) | 0,50 | như trên |
| 1 | Precision box | 0,30 (= 2,33 box sai / box đúng) | như trên |
| 1 | Báo nhầm trên khung sạch đã xác nhận | (chưa đặt) | có tập CT-019 + số giờ xoá box sai |
| 2 | Tiết kiệm thời gian | **≥ 20 %** và recall phát hiện lớp đủ vết không giảm (cận dưới hiệu ≥ −0,03) — **đã có trong SRS-S1-004** | đo được mốc S1-007 |
Ngưỡng tầng 1 được chọn lại từ **mức chất lượng tối thiểu để tầng 2 đạt**, không chọn tuỳ ý.

### 3.9 KTC — đơn vị lấy mẫu lại theo từng chỉ số (sửa v0.4)
| Chỉ số | Hydro | LineVue |
|---|---|---|
| Recall phát hiện · Coverage | lấy mẫu lại **theo cụm** (114), giữ nguyên mọi nhóm và cặp trong cụm | theo **vết**, phân tầng theo video |
| Precision box | theo cụm cho khung có vết; khung sạch theo **đoạn video sạch** | theo khung, phân tầng theo video |
| Báo nhầm khung sạch | — (Hydro chưa có tập sạch đã xác nhận) | theo khung sạch, phân tầng theo video |
| Tiết kiệm thời gian | — | theo ảnh / vết đo giờ, ghép cặp AutoLine với vẽ tay |
- 2.000 lần, seed cố định. **Không** lấy mẫu lại theo ảnh hay box như thể độc lập.
- **Hydro:** báo thêm **độ nhạy theo cáp**; chỉ 3 cáp nên không bootstrap ở cấp cáp.
- **LineVue:** gold chỉ 2 video → KTC chỉ phản ánh bất định giữa các vết. Kết luận phải ghi **"trên tập video gold vX"**, không mặc nhiên đại diện cho mọi điều kiện thu thập của LineVue.
- Độ rộng dự kiến Hydro (Wilson, recall 0,7, 5-fold gộp): ± 0,10 (spaced) · ± 0,14 (deposit) · ± 0,15 (broken) · ± 0,16 (crushed) · ± 0,17 (long scratch) · ± 0,20 (welded) · ± 0,21 (bent). Lấy mẫu lại theo cụm sẽ cho KTC **rộng hơn hoặc bằng** con số này.
- Welded strand đi kèm lớp khác ở 15 / 17 nhóm → ghi chú "không độc lập với lớp đi kèm".

### 3.10 So sánh hai ứng viên — 3 trạng thái (BH-M5 · SRS-S2-004)
- Hiệu ghép cặp (paired bootstrap theo §3.9, cùng tập, cùng thước, cùng ngưỡng confidence): ứng viên mới − mốc.
- **ĐẠT** = cận dưới KTC 95 % của hiệu > 0 và hiệu ≥ **δ** · **KHÔNG ĐẠT** = cận trên ≤ 0 · còn lại **INCONCLUSIVE**. **Làm rõ (v0.6, GPT P0-7):** "hiệu ≥ δ" là **ước lượng điểm** của Δ = mới − mốc (không đòi cận dưới ≥ δ); bootstrap ghép cặp dùng **cùng chỉ số cụm rút** cho 2 model (FID-005 v1.3 `stats`).
- **δ = 0,03 TẠM, chưa khoá**: chốt theo mức cải thiện có ý nghĩa với công sửa.
- Chọn trên tập hiệu chỉnh; giữ / bỏ trên phần chấm k-fold Hydro; cổng trên gold LineVue; ~~holdout Hydro 1 lần~~ (bỏ — QĐ 25); bộ test cuối = gold khách 1 lần (BH-M7 / M8).
- So hai model chỉ trên **cùng phiên bản gold, cùng chia, cùng cấu hình suy luận, cùng ngưỡng**.

### 3.11 Khối báo cáo bắt buộc
1. **Trạng thái cổng** (tầng 1 · tầng 2 · tổng) và "số miền đã cam kết đạt / tổng".
2. **Bảng theo miền:** chỉ số chính + KTC + trạng thái. Hydro ghi "phát triển / kiểm tụt".
3. **Theo lớp** trong phạm vi lớp hỗ trợ, kèm số cặp (nhóm, lớp) và trạng thái từng lớp; ghi "đủ bằng chứng cho X / 7 lớp".
4. **Theo cáp** (Hydro) / **theo video** (LineVue) / theo lượt; cảnh báo khi một cáp / video tụt dưới KTC của số tổng.
5. **k-fold:** mỗi nhóm chấm mấy lần (= 1), cách gộp dự đoán qua các fold.
6. **Số chính + chẩn đoán:** IoU 0,5 · IoU 0,75 · ghép tâm · IoU 0,3 · recall nhóm · Raw-frame và Workflow Coverage · Coverage gộp theo box · báo nhầm khung sạch · số ca box gold cùng lớp / nhóm / khung.
7. **Phiên bản + cấu hình:** FID-000 vX.Y · phiên bản gold · ngưỡng confidence và tập hiệu chỉnh đã dùng · phạm vi lớp.
8. **Số tham khảo** (không phải cổng): trung bình theo miền, miền thấp nhất, khi có ≥ 2 miền.
9. Câu kết luận có giới hạn: "trên tập video gold vX".

### 3.12 Chống rò khi chấm (EXP-010 v1.2 §4.7b)
Hàm chấm **từ chối chạy** khi tập chấm và tập train (hoặc tập hiệu chỉnh) giao nhau theo:
- (a) nhóm (`group_id`);
- (b) khung;
- (c) video holdout LineVue;
- (d) một nhóm LineVue có ở cả video train / hiệu chỉnh lẫn video gold (kiểm khi có mã vết).

Bằng chứng hiện có: phân chia thử EXP-010 đạt 9 / 9 PASS.

### 3.13 Khi thêm khách mới
Định nghĩa chỉ số và luật nghiệm thu không đổi; cái thêm là **một miền, một gold, một phạm vi lớp**. Khách mới thành miền đã cam kết sau khi:
- ghi đặc điểm thu thập;
- có gold độc lập;
- đủ dữ liệu (§3.7);
- có quyết định của Andy.

Gold đã khoá không sửa âm thầm; sửa thì ra phiên bản mới. Sổ đăng ký miền viết khi có khách thứ hai.

### 3.14 Bổ sung v0.6 — **APPROVED, QĐ 50** (Andy Tin #527 "duyệt FID-000", câu 8–15)
Các câu "Làm rõ (v0.6…)" tại §3.1, §3.6, §3.10 hiệu lực cùng mục này.
Căn cứ: CONS-018 §2.4 (kiểm `score`, `data` trên dữ liệu thật) · [ALN-CONS-020](../records/consultations/ALN-CONS-020_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID000.md) (GPT kiểm chéo v0.5). Chia 2 loại: **(L) làm rõ luật đã duyệt** — không đổi đại lượng · **(M) luật mới** — cần Andy duyệt từng câu ở §6.

| Mã | Loại | Nội dung | Nguồn |
|---|---|---|---|
| **Q1** | M | **Box gold Hydro từ box xoay = `rotation_correct`** (bao đa giác xoay sau khi cắt theo khung ảnh); cách lấy box ghi trong phiên bản gold (§3.11 mục 7); đổi cách = phiên bản gold mới. V0: 260 / 3.864 box có góc xoay, **108** box IoU < 0,5 giữa hai cách | CONS-018 §2.4 D-b |
| **Q2** | M | **Số chính không NMS trước ghép**; chấm đầu ra model như vận hành, sau ngưỡng confidence; model tự có NMS bên trong thì ghi trong cấu hình suy luận. NMS cùng lớp chỉ trong R@10. Dự đoán không phải box (điểm, cạnh 0) không ghép số chính (làm rõ §3.5) | CONS-018 S-c · GPT P1-3 |
| **Q3** | M | **Trạng thái khung + 3 nhóm FP.** Hydro: `DEFECT_PRESENT` 2.639 · `CONFIRMED_CLEAN` 2.127 · `UNKNOWN_OR_UNOBSERVABLE` 32 (tệp chia FID-001). Khung UNKNOWN **không vào mẫu số nào**. Báo FP thành 3 nhóm: (a) trên khung có gold, không ghép được · (b) trên `CONFIRMED_CLEAN` · (c) trên UNKNOWN — **báo riêng, không vào Precision, không vào báo nhầm khung sạch**. Báo nhầm khung sạch Hydro: tính trên K1, **chỉ báo, không vào cổng**. `customer good flag` không bao giờ là bằng chứng âm | CONS-018 D-d / D-e · GPT P0-3 |
| A1 | L | Tập hiệu chỉnh nằm trong 4 / 5 train của fold (đã sửa §3.1) | QĐ 26 (2) · GPT P0-1 |
| A2 | L | δ là ước lượng điểm; bootstrap ghép cặp cùng chỉ số cụm (đã sửa §3.10) | GPT P0-7 |
| A3 | L | R@10: NMS theo lớp → xếp toàn ảnh → 10 / ảnh (đã sửa §3.6) | GPT P1-4 |
| A4 | L | **Tầng cổng:** tầng 1 chỉ xét chỉ số **được khai là điều kiện cổng, có ngưỡng hiệu lực và đủ dữ liệu**; báo nhầm khung sạch **chưa vào cổng** tới khi đặt ngưỡng (đúng §3.8 "chưa đặt"). Tầng 2 thiếu mốc giờ / thiếu dữ liệu → **INCONCLUSIVE**, không coi là "không áp dụng". Tầng 2 = **cả hai**: tiết kiệm ≥ 20 % **và** recall phát hiện (nhóm, lớp) của từng lớp đủ vết không giảm (cận dưới hiệu ghép cặp ≥ −0,03), cùng tập ảnh / vết | §3.8, SRS-S1-004 · GPT P0-6 |
| A5 | L | Ngưỡng còn TẠM → mọi trạng thái cổng mang `threshold_status: PROVISIONAL`, không phải nghiệm thu chính thức; JSON ghi phiên bản chính sách ngưỡng, ngưỡng, ngưỡng confidence, tập hiệu chỉnh | §3.8 · GPT P1-6 |
| A6 | L | KTC: FID-000 giữ **nguyên tắc** (đơn vị lấy mẫu theo chỉ số, 95 %, 2.000 lần, seed); **thuật toán thực thi = FID-005 v1.3 `stats`** (phân vị, không rút bù, > 5 % lần bỏ → INCONCLUSIVE, gộp cụm có ảnh trùng — QĐ 47). Code không được đổi đơn vị lấy mẫu | GPT P1-1 |
| A7 | L | Báo **cùng lúc** Recall phát hiện (nhóm, lớp) · Raw-frame Coverage · Coverage theo box, kèm câu "Recall phát hiện ≠ phát hiện đủ vết" ngay trong bảng báo cáo | §3.3 · GPT P1-2 |
| A8 | L | Phạm vi lớp hỗ trợ khoá **trước khi chấm**, gắn taxonomy, ánh xạ lớp, phiên bản gold, cấu hình chấm; không loại lớp sau khi xem kết quả. Phân biệt "lớp không cam kết" với "lớp cam kết nhưng INCONCLUSIVE" | §3.7 · GPT P1-5 |
| A9 | L | `fid000_version` ghi phiên bản **đã duyệt hiệu lực** (v0.5 / v0.6), không ghi "v0.4" (nhãn lịch sử trong §1, §3.3) | GPT §4 |
| **B1** | M | **Retention Coverage** = box gold nằm trong khung được giữ sau thu gọn / tổng box gold trên khung đủ điều kiện. **Báo bắt buộc** cạnh Workflow Coverage; Workflow Coverage không được báo một mình. Cổng = luật thắng EXP-001 đã có (phủ 100 % clip anomaly LineVue, ≥ 99 % Hydro); không thêm ngưỡng tầng 1 mới | GPT P0-2 |
| **B2** | M | **LineVue:** báo nhầm khung sạch và Precision lấy mẫu theo **đoạn video sạch / đoạn có vết** (khung liền kề tương quan), không theo từng khung; báo số vết · số khung · số video; không báo KTC như thể đã lấy mẫu cấp video khi chỉ có 2 video | GPT P0-4 |
| **B3** | M | **Đủ dữ liệu theo chỉ số** (§3.7): luôn báo số đơn vị đếm (cặp, nhóm, lượt, cụm, video, đoạn sạch). Luật đã có: lớp < 30 nhóm → INCONCLUSIVE theo lớp (QĐ 11). Thêm: **LineVue, lớp chỉ có ở 1 trong 2 video gold → INCONCLUSIVE theo lớp**. Không thêm ngưỡng số khác khi chưa có căn cứ; `domain_status` không tự đặt ngưỡng | GPT P0-5 |
| **B4** | M | **Đơn vị vết LineVue** = mã vết do FID-002 cấp (join manifest / nhãn đã khoá, không suy từ tên tệp / thư mục). Không có mã vết → **không tính** Recall (nhóm, lớp) LineVue (INCONCLUSIVE). Mã vết trùng giữa 2 video mà không có bằng chứng cùng vết vật lý → **không tự gộp**, báo | GPT P0-8 |

**Đầu ra code (FID-005):**
- `match(pred, gold, iou=0.5, by_class=True)` · `recall_detect_pair()` · `recall_detect_group()` · `coverage(kind="raw"|"workflow", per="group_pass")` · `clean_fp()` · `r_at_k(k=10, nms_first=True)`
- `bootstrap_ci(metric, resample_unit, strata, n=2000, seed)` · `domain_status(tier=1|2)` · `release_gate(domains, policy="A"|"D")` · `compare()` · `leak_guard(split)`
- `report_block()` (9 phần §3.11)
- JSON ghi phiên bản FID-000, phiên bản gold, ngưỡng confidence + tập hiệu chỉnh, phạm vi lớp.

### 3.15 Bổ sung v0.7 — **APPROVED, QĐ 120** (Andy "approve", 2026-11-04; [nguồn](../records/source/20261104_andy_aln_qd120_duyet_fid000_v07.md)) (QĐ 119 · CA-029 · ALN-CONS-044 D4 / D5 / D7 / D12.7 / D13.e / 0-F)
v0.6 (§3.0–§3.14) **vẫn hiệu lực**; mục này **thêm** chỉ số cho Stage 0 / 1 tự động hoá, không đổi định nghĩa cũ. Nguồn: [QĐ 119](../records/source/20261104_andy_aln_qd119_duyet_cons044_tu_dong_hoa.md) · [ALN-CONS-044](../records/consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.0.

| Mã | Nội dung | Vì sao |
|---|---|---|
| **N1 — Số chính cổng nháp** | Mọi README cổng nháp (Stage 0 / 1) ghi rõ ở §2: **"số chính = R / P @ IoU 0,5 (FID-000 §3.5, QĐ 94)"**; R ghép tâm · IoU 0,3 · thước `obb` = **chẩn đoán**, báo cạnh, **không** làm điều kiện cổng. `check_docs` (đề xuất): README có `Stage: 0` / `1` mà ngưỡng cổng chỉ nêu R tâm → vi phạm. **Đơn vị LineVue (khớp B4 v0.6):** LineVue chưa có mã vết xuyên khung → số chính gọi là **"R box @ 0,5"** (đơn vị = box gold trên ảnh), **không** gọi là Recall phát hiện (nhóm, lớp) — chỉ số đó trên LineVue vẫn **INCONCLUSIVE** tới khi có mã vết (B4). KTC lấy mẫu lại theo **lượt quay** (cụm khung liền kề, B2). **v0.9 (QĐ 129) — mẫu số P @ 0,5:** box máy loại `bat_dinh` của N3 (không khớp gold, tâm trong vùng `bat_dinh`) **ra khỏi mẫu số**: P @ 0,5 = TP / (box máy − box loại `bat_dinh`); box đã khớp vẫn là TP dù tâm trong vùng; P mọi box báo cạnh làm chẩn đoán (`P_05_moi_box`) · canary C40 | CA-029 · QĐ 129 (EXP-027 lấy R tâm làm số cổng) · B4 v0.6 |
| **N2 — Ba loại precision** | `box_precision` (box máy khớp vết, bỏ lớp) · `class_precision` (trong box **đúng vùng**, lớp đúng) · `end_to_end_precision` (box đúng vùng **và** đúng lớp / tổng box máy). Recall tương ứng: `box_recall` · `class_recall_on_found` · `end_to_end_recall` ("% vết tìm được **và** gọi đúng lớp") | GPT vòng 3 · Copilot vòng 2 (toàn chuỗi) |
| **N3 — Ba loại box sai cho người duyệt** (v0.8: thêm `fp_trung`) | `fp_xoa` = box máy **không** chạm vết (tâm ngoài mọi box gold + `bat_dinh`) → người phải **xoá** · **`fp_trung`** = tâm trong một vết **đã được box máy khác khớp** (ghép 1–1 @ 0,5) → box thừa, người phải **xoá** (cờ `duplicate_of`) · `fp_keo` = tâm trong vết **chưa được khớp** nhưng IoU < 0,5 → người chỉ **kéo sửa**. Box có tâm trong `bat_dinh` không thuộc loại nào (báo riêng). Báo `p_tam` = 1 − (fp_xoa + fp_trung) / box máy cạnh P @ 0,5 | D13 (công xoá ≠ công kéo) · QĐ 121 (GPT tư vấn EXP-032 T1) |
| **N4 — Box trên ảnh / đoạn sạch** | `box_anh_sach` = **tổng** box máy trên ảnh không có vết lớp + **số ảnh** đó (không ghi "box / ảnh" mập mờ); LineVue lấy mẫu theo đoạn video (B2 v0.6) | CONS-043 dòng 17 (đọc nhầm) |
| **N5 — Chỉ số gọi lớp** | trên box gold (khâu B riêng): **macro-F1** · **balanced accuracy** · **P / R theo lớp** · **ma trận nhầm** · **coverage** (tỉ lệ box model dám gợi ý) · **selective accuracy** (độ đúng trên phần không từ chối) · **uncertain rate** · **nhất quán 3 lượt** (VLM) · **ECE theo lớp** (hiệu chỉnh tin cậy). Không dùng **một** số macro top-1 để quyết; không để macro bù lớp trọng yếu | GPT vòng 1 §3 · vòng 2 |
| **N6 — Mức tự động (QĐ 119)** | **L2 lớp** cho lớp c khi (trên thước khoá): `class_precision_c` cận dưới KTC ≥ ngưỡng L2_c **và** coverage_c ≥ ngưỡng · **L3** khi điều kiện L2 giữ qua **≥ 2 lô mới** (lượt quay chưa dùng) + `loi_lot_c` (N8) ≤ ngưỡng. Ngưỡng **đặt sau audit** phân bố lỗi + chi phí bỏ sót từng lớp, **khoá trước** lô đánh giá; `threshold_status: PROVISIONAL` tới khi Andy duyệt (A5 v0.6). **Đủ dữ liệu (dùng lại QĐ 11, không thêm số mới):** lớp có **< 30 vết** trên thước dùng để xét → trạng thái L2 / L3 của lớp đó = **INCONCLUSIVE, giữ L1** (người chọn / xác nhận lớp từng box). Hiện gold E3: crushed 26 · long scratch 24 · deposit 7 · welded 3 → **cả 4 lớp chưa đủ** để xét L2; số vết tăng dần qua lô Stage 1 (nhãn người đã duyệt, không phải gold) + gold đợt 2 | QĐ 119 · GPT vòng 3 dòng 159 · QĐ 11 |
| **N7 — Công người kiểm (thước mục tiêu QĐ 119)** | đo ở vận hành (FID-009 log): **% ảnh chấp nhận nguyên** · **thao tác / ảnh** = xoá + thêm + sửa hình + đổi lớp + sửa mask (đếm riêng từng loại) · **phút active / ảnh** (tách active / idle / chờ API; `working_time` CVAT không phải giờ lao động) · **phút / vết đã xác minh** · theo lớp, theo nguồn nháp | QĐ 119 · GPT vòng 1 §6 |
| **N8 — Lỗi lọt qua người** | cài **ảnh gold ẩn** (người không biết) vào mỗi lô vận hành: `loi_lot` = nhãn cuối người chấp nhận sai so gold / tổng vết gold ẩn — theo lớp; ảnh gold ẩn **không** vào train, đăng ký `gold_registry` | QĐ 119 0-F.4 (automation bias) |
| **N9 — Bộ xác minh (verifier)** | AUROC · **false acceptance rate** (box sai được cho qua) · **false rejection** (box đúng bị loại = vết mất) · ở điểm vận hành: % box sai bỏ được / số vết mất | GPT vòng 3 · EXP-032 |
| **N10 — Độ nhạy theo lượt quay** | kèm bootstrap: **leave-one-video-out** (bỏ lần lượt từng lượt quay, báo khoảng min–max của số chính) khi số lượt quay < 20 | GPT vòng 1 dòng 213 |
| **N11 — Chi phí** | **USD API / ảnh** · **giây GPU / ảnh** cho mỗi nguồn nháp / kỹ thuật | GPT vòng 3 |
| **N12 — Mask (mở phạm vi §2: QĐ 119 có điền sẵn mask)** | Đánh giá mask **tách khỏi box**, theo lớp, chỉ trên box đã đúng vùng (khâu C). **Khi chưa có mask gold** (hiện gold E3 chỉ có box / OBB): (a) số đo máy — tỉ lệ mask phủ trong box (`mask_fill`) · phần mask tràn ra ngoài box (`mask_tran`) · số mảnh rời; (b) **Andy chấm Đ / S / H** từng mask (Đạt · Sửa nhẹ · Hỏng) → **% Đ theo lớp** = số chính tạm. **Khi có mask người đã sửa** (Stage 1, `mask_approved`): **mask IoU** với mask người (số chính, ngưỡng ghép 0,5) + **boundary IoU** (chẩn đoán cho vết mảnh / xiên) + phút sửa mask (N7). Mask bật tự động cho lớp c theo N6 (L2 mask riêng với L2 lớp) | QĐ 119 · CONS-044 D6.6 / D8 · EXP-030 |

**Đầu ra code (đề xuất, sau khi duyệt):** `score.py` thêm `precision_ba_loai()` · `fp_hai_loai()` · `class_metrics(conf_matrix, coverage, selective, ece)` · `lovo()` · `mask_metrics(fill, tran, manh, iou, boundary_iou)`; `stats.py` giữ bootstrap; báo cáo JSON ghi `fid000_version: v0.7`. Test: canary mới C29–C38 (một case cho mỗi N2–N5, N9, N10, N12; thêm C37 lớp < 30 vết → L2 INCONCLUSIVE · C38 LineVue không mã vết → Recall (nhóm, lớp) INCONCLUSIVE, chỉ báo R box · C39 (v0.8) 2 box máy cùng tâm trong 1 vết, 1 box khớp @ 0,5 → 1 TP + 1 `fp_trung` (không phải `fp_keo`); box tâm trong `bat_dinh` → không vào loại FP nào) — test đỏ trước, code sau (AIMS §9).

**Câu hỏi v0.7 cho Andy (duyệt bằng tên "FID-000 v0.7", từng mã hoặc cả bộ):** 16. **N1** số chính cổng nháp = R / P @ 0,5; LineVue gọi "R box", Recall (nhóm, lớp) INCONCLUSIVE tới khi có mã vết — **khuyến nghị: duyệt** · 17. **N2–N5** chỉ số precision / box sai / ảnh sạch / gọi lớp — **duyệt** · 18. **N6** L2 / L3 theo lớp, lớp < 30 vết giữ L1 — **duyệt** · 19. **N7–N8** công người kiểm + gold ẩn — **duyệt** · 20. **N9–N11** — **duyệt** · 21. **N12** mask (Đ / S / H khi chưa có mask gold; mask IoU khi có mask người sửa) — **duyệt**.

### 3.16 Bổ sung v1.0 — **DRAFT, gói GT** (T36 · QĐ 322 · [QĐ 351](../records/source/20261116_andy_aln_qd351_duyet_cons075_gt_pixel_first.md) · [QĐ 352](../records/source/20261116_andy_aln_qd352_bo_ma_tap_du_lieu.md) · [QĐ 353](../records/source/20261116_andy_aln_qd353_sua_fid002_sau_crosscheck.md) · [QĐ 354](../records/source/20261116_andy_aln_qd354_sua_fid000_sau_crosscheck.md) · [CONS-075 v1.0](../records/consultations/ALN-CONS-075_20261116_CONSULTATION_REPORT_TONG_HOP_XAY_DUNG_GT_PIXEL_FIRST.md))
**Quan hệ với §2–§3.15 (Grok câu 1 · GPT câu 1):** §3.0–§3.15 **vẫn hiệu lực**; **khi xung đột, M1–M11 thắng**. Chỗ bị thay đã ghi rõ: §3.1 nguồn đáp án (→ M4) · §3.7 "mặc định 7 lớp Hydro" (→ M11) · §2 "mask mở rộng sau" (→ M7, đã mở từ N12 v0.7) · N12 (→ bảng 3.16b). Ghép IoU · KTC · 2 tầng · N1–N11 giữ; ngưỡng §3.8 / δ / N6 / M6 **vẫn TẠM**. M5 / M6 / M7 dựa trên QĐ 351 **mức 2** (B4 / B11) → chỉ áp khi README EXP-113 v1.1 / T47 được duyệt.

| Mã | Nội dung | Ô lưu đồ | Căn cứ |
|---|---|---|---|
| **M1 — Đóng băng có phiên bản** | Mỗi lần chấm ghi `fid000_version` · **hash cấu hình đã resolve toàn bộ** (mọi tham số có thể đổi đầu ra: tiền xử lý · resize / tiling · NMS · ngưỡng confidence · tham số suy luận · prompt · policy · cây lớp · `cong_lop.yaml` · phiên bản feature / luật) **+ git commit + sha256 trọng số model** · **mã + phiên bản tập** (vd `TG-LV-v2`). Thiếu một trong các mục → **từ chối chấm**. Không liệt kê tay từng thành phần: hash lấy trên cấu hình đã resolve để không sót. Không chỉnh hệ trong lúc chấm; Gold đã khoá không sửa âm thầm (§3.13) | 28 · 29 | QĐ 322 · T36 · GPT P0 |
| **M2 — Hai cổng = ô 33 / 34** | **Cổng 1 chất lượng** (ô 33) = tầng 1 §3.3 trên **TG**; **cổng 2 công người** (ô 34) = tầng 2 (N7) trên **EF**; **good enough** (ô 35) = cả hai YES (đúng §3.8 "cổng giao hàng" v0.9 — không đổi). Không thay EF bằng TG hay ngược lại. Ngưỡng còn **PROVISIONAL** (§3.8 / A5) → hai cổng YES vẫn **không phải nghiệm thu chính thức** | 33 · 34 · 35 | QĐ 316 / 322 · GPT câu 2 |
| **M3 — Trạng thái từng cổng + tổng** | Mỗi lần chấm trả **3 trạng thái riêng**: `cong_1` (TG) · `cong_2` (EF) · `tong`. Giá trị: **YES · NO · INCONCLUSIVE** (§3.8) + **NOT_EVALUABLE** = không đủ điều kiện thực hiện phép chấm có ý nghĩa (không có TG hợp lệ · TG không đạt tổ hợp M5 · không có EF hợp lệ — "có tệp EF" ≠ "EF hợp lệ"). **INCONCLUSIVE** = đã chấm trên tập hợp lệ nhưng chưa đủ bằng chứng (ít vết · KTC cắt ngưỡng). Một cổng thiếu điều kiện **không xoá** trạng thái cổng kia. **`tong` theo ưu tiên NO > NOT_EVALUABLE > INCONCLUSIVE > YES** (bảng 3.16a); YES chỉ khi hai cổng YES. Kèm `nguong` = APPROVED / PROVISIONAL và `ly_do` (danh sách). NOT_EVALUABLE **không tự thành PASS** và **không dừng vận hành**: vận hành tiếp có người xác nhận, không lên Stage 1 (ô 35a); quyết định nội bộ trong lúc chờ theo bảng 3.16c | 33 · 34 · 35 · 35a | QĐ 322 · QĐ 351 B6 · GPT câu 2 · Grok câu 2 |
| **M4 — Nguồn đáp án** (thay §3.1 dòng gạch) | Đáp án = người verify theo **Pixel GT Spec** (EXP-113 v1.1). Máy được đề xuất trước **chỉ khi** nguồn đề xuất **đóng băng, khác bản đang chấm**. Manifest TG ghi **provenance đề xuất**: model · phiên bản · checkpoint · `proposal_model_family` · `proposal_train_data_hash` (danh sách tập train / development nguồn đề xuất đã dùng) · code · prompt · policy · tiền xử lý · thời điểm sinh. Box **và mask** của bản đang chấm cấm làm đáp án. Cờ **`cung_ho_he_cham`** (cùng họ model / cùng checkpoint gốc / cùng dữ liệu train với hệ đang chấm) → kết quả thêm cảnh báo, **không cấm** (nguồn đề xuất Stage 1 tất yếu học trên TR; thiên vị neo đo bằng M6). Người verify được **bỏ · thêm · vẽ lại · đánh `UNCERTAIN`**; lưu đề xuất máy · bản người sửa · lý do. Gold đã thấy đề xuất = **`machine_assisted`**, **không** gọi `annotation_blind`. Lớp theo cây lớp AutoLine. Nhãn v1.5 cấm (QĐ 92). Hydro: `LG-HY` là Legacy, không vào cổng | 28a | QĐ 351 B1 / B2 / B4 · QĐ 324 · GPT câu 3 · Grok câu 3 |
| **M5 — Cờ độc lập + tổ hợp nghiệm thu** | Đọc manifest TG (FID-002 v0.7 §3.4): `annotation_blind` · `model_unseen` · `development_unseen` · `physical_segment_independent` · `prior_proposal_exposure` (nguồn + hash mọi đề xuất / overlay người verify đã thấy). **4 điều kiện B4** (CONS-075 B4, chép nguyên): **(1)** nguồn đề xuất đóng băng, khác bản đang chấm, hash trong manifest, không áp ngược · **(2)** trộn nguồn, ẩn nguồn khi người verify · **(3)** người xem **toàn ảnh**, mỗi box ghi `may_de_xuat` / `nguoi_them` · **(4)** báo recall theo nguồn box (M6). G1 / G2 / bản cuối lưu không ghi đè. **Tổ hợp nghiệm thu** = `model_unseen` + `development_unseen` + `physical_segment_independent` + B4 (1)–(4) có bằng chứng trong manifest; `annotation_blind` không bắt buộc (QĐ 351). **Cờ không có bằng chứng (lineage / log) = FALSE**, không mặc định TRUE; "video mới" **không tự chứng minh** `physical_segment_independent` — cần xác nhận đoạn cáp + lịch sử tiếp xúc. `model_unseen` xét theo **dữ liệu train thật** của model (lineage video / đoạn cáp), không theo tên / phiên bản. Không đạt → chạy vẫn được, kết quả ghi **"tham khảo"**, cổng = **NOT_EVALUABLE**. `TG-LV-v1` (`_14`) không đạt → luôn "tham khảo" | 33 · 35 | QĐ 351 B4 (mức 2) · GPT câu 3 / P0 · FID-002 R2 |
| **M6 — Recall theo nguồn box (provenance)** | Mỗi box Gold có nguồn `may_de_xuat` / `nguoi_them` (thiếu nguồn → **không tự gán**; M6 báo "box không phân loại", không tính). Báo **`R_all` · `R_may_de_xuat` · `R_nguoi_them`** + `n` từng nhóm + `R_nguoi_them` theo **lớp · video · cỡ vết** + tỉ lệ box người thêm; **cùng luật ghép / IoU / lớp / cấu hình** với R tổng. `n_nguoi_them` = 0 → `R_nguoi_them` = **NOT_AVAILABLE** (không chia 0, không tính chênh); < 10 → **`INSUFFICIENT_AUDIT_SAMPLE`**. `R_all − R_nguoi_them` > 0,20 → **cờ cần điều tra** (TẠM), **không** là kết luận rò — chênh có thể do vết người thêm khó hơn. Kết luận rò cần **audit độc lập** (người thứ hai tìm vết từ ảnh gốc, hoặc mẫu chọn trước khi xem đề xuất) — P2, khi có người | 30 | QĐ 351 B4 (mức 2) · GPT câu 4 |
| **M7 — Mask: phủ vết trước, chất lượng sau** (thay một phần N12 — bảng 3.16b) | (a) **`mask_coverage`** = vết thật có mask hợp lệ / mọi vết thật — `NO_VALID_MASK` **ở trong mẫu số**; (b) **chất lượng mask có điều kiện** trên vết có mask hợp lệ **và có RP đối chiếu**; thiếu RP → chất lượng mask = **NOT_EVALUABLE** (mask `LG-HY` chưa xác minh chỉ là `legacy_reference`). Không báo IoU chỉ trên vùng tạo được mask. Mask là **chỉ số tầng 1 riêng**, không vào mẫu số / điều kiện cổng box. **SCRATCH / vết mảnh:** chỉ số chính `skeleton_precision` · `skeleton_recall` · `centerline_distance_p50 / p95` (đối xứng, px) · `fragment_recall`; chẩn đoán `clDice` · `boundary_f1_tol1px` · `false_connection_rate`; báo theo **bề rộng 1 / 2 / 3 / > 3 px**; Dice / IoU không đơn độc quyết định. **Định nghĩa** (tạo skeleton · xử lý nhánh · khoảng cách đối xứng · ghép mảnh) **và ngưỡng** nằm ở README T47 (EXP-139) có phiên bản riêng, không đặt trong FID-000 | 14r · 30 | QĐ 351 B10 / B11 · GPT câu 5 · Grok câu 5 |
| **M8 — Trạng thái không phải âm** | `NO_VALID_MASK` · `UNREVIEWED` (= `not_assessed`) · `UNCERTAIN` **không** tính là âm / TN / khung sạch; chỉ *confirmed clean* (§3.1) đo báo nhầm. `NO_VALID_MASK` của vết thật vẫn tính trong recall box | 30 | QĐ 351 B10 |
| **M9 — Báo theo nguồn × cáp × lớp + mã tập** | Khối báo cáo §3.11 thêm: mã tập (QĐ 352) cho mọi số · bảng **nguồn × cáp × lớp**, giữ phân tầng **video** (LineVue) và **cụm** (Hydro) · trạng thái lớp theo M11 · số gộp nhiều nguồn chỉ là tham khảo, **không thành kết luận cổng** (§3.8). Bảng báo cáo **không tự cho quyền** PREFILL: mức tự động N6 mở theo **nguồn × lớp**, mỗi lần mở có cổng riêng + cổng 2 (công người) | 30 · 33 · 34 | QĐ 351 B7 / B9 / B15 · GPT P1 |
| **M10 — Tập nào chấm gì** | **TG** → cổng 1 · **EF** → cổng 2 · **VA** → so phiên bản / chọn model (§3.10), **không gọi là nghiệm thu** · **CA** → chỉnh ngưỡng · **RP** → độ đúng mask (M7) · **TR / LG** → không chấm cổng. Báo cáo dùng số VA ghi "số Validation (DEV)". Bảng 3.16c = được kết luận gì từ tập nào | — | QĐ 351 B3 · QĐ 352 · GPT câu 7 |
| **M11 — Trạng thái theo lớp** (QĐ 353 / 354) | Phạm vi lớp **khoá trước khi chấm** (A8), ghi trong manifest TG cùng số **vết độc lập** / lớp — đếm theo mã vết + cụm / video vật lý, **không theo box**; 30 vết trong cùng một đoạn cáp ≠ 30 quan sát độc lập; lớp chỉ có ở 1 video → luật LineVue B3 (§3.15). Mỗi lớp nhận **đúng một trạng thái**: **`KHONG_CAM_KET`** = lớp ngoài phạm vi hỗ trợ đã khoá (A8) · **NOT_AVAILABLE** = lớp trong phạm vi nhưng tập chấm không có mẫu (M9; không phải lỗi hệ) · **NOT_EVALUABLE** = lớp chưa có định nghĩa chuẩn ở Sổ đặc tính sheet A **hoặc** TG không đạt M5 (ưu tiên hơn INCONCLUSIVE khi trùng) · **INCONCLUSIVE** = < 30 vết độc lập (QĐ 11, B3) · còn lại **chấm** → YES / NO / INCONCLUSIVE theo KTC (§3.8). **Nhãn mức bằng chứng** (chỉ để báo cáo, **không** thay ngưỡng 30): 1–9 vết **EXPLORATORY** (mô tả) · 10–29 **PRELIMINARY** (báo KTC + số video + cảnh báo) · ≥ 30 **DU_NGUONG** (được xét YES / NO). Không gộp lớp cha / lớp lân cận để đủ 30; không ép đủ 8 lớp (QĐ 351 B7). Báo "đủ bằng chứng cho X / N lớp trong phạm vi" | 30 · 33 · 35 | QĐ 11 · A8 · QĐ 351 B3 / B7 · QĐ 353 · GPT câu 6 · Grok câu 6 |

**Bảng 3.16a — trạng thái tổng (M3)** · ưu tiên NO > NOT_EVALUABLE > INCONCLUSIVE > YES
| `cong_1` (TG) | `cong_2` (EF) | `tong` |
|---|---|---|
| YES | YES | YES (nếu `nguong` = APPROVED; PROVISIONAL → "YES tạm", không nghiệm thu chính thức) |
| NO | bất kỳ | NO |
| bất kỳ | NO | NO |
| NOT_EVALUABLE | YES / INCONCLUSIVE / NOT_EVALUABLE | NOT_EVALUABLE |
| YES / INCONCLUSIVE | NOT_EVALUABLE | NOT_EVALUABLE |
| INCONCLUSIVE | YES / INCONCLUSIVE | INCONCLUSIVE |
| YES | INCONCLUSIVE | INCONCLUSIVE |
Mọi dòng vẫn báo riêng `cong_1` và `cong_2` (vd TG hợp lệ YES + chưa có EF → `cong_1` YES · `cong_2` NOT_EVALUABLE · `tong` NOT_EVALUABLE).

**Bảng 3.16b — N12 ↔ M7 (GPT P0)**
| Phần N12 (v0.7) | Từ v1.0 |
|---|---|
| Đánh giá mask tách khỏi box, theo lớp | **giữ** |
| (a) `mask_fill` · `mask_tran` · số mảnh — số đo máy khi chưa có mask gold | **giữ làm chẩn đoán**; không là số chính |
| (b) Andy chấm Đ / S / H, % Đ theo lớp = số chính tạm | **giữ cho tới khi có RP** của lớp đó; có RP → thay bằng (c) |
| Mask IoU với mask người sửa (số chính, ghép 0,5) + boundary IoU | **thay** bằng M7: `mask_coverage` (mẫu số gồm `NO_VALID_MASK`) + chất lượng có điều kiện **trên RP**; vết mảnh dùng nhóm skeleton |
| "chỉ trên box đã đúng vùng (khâu C)" | **thay một phần**: coverage tính trên **mọi vết thật**; chất lượng mới chỉ trên vết có mask hợp lệ |
| Mask bật tự động cho lớp c theo N6 | **giữ** (M9: mở theo nguồn × lớp) |

**Bảng 3.16c — được kết luận gì từ tập nào (M10 · GPT câu 7)**
| Việc | Tập | Kết luận được phép |
|---|---|---|
| Kiểm code, chỉ số, regression | dữ liệu dựng tay (canary) · tập phát triển | về implementation |
| So phiên bản / chọn model | VA | DEV / Validation — không nghiệm thu |
| Chất lượng tham khảo | TG-LV-v1 | tham khảo — không PASS, không good enough, không bàn giao |
| Thử quy trình, đo thao tác sơ bộ | EF-LV-p09 | pilot — không PASS cổng 2 |
| Nghiệm thu chất lượng | TG mới đạt M5 | xét cổng 1 |
| Nghiệm thu công người | EF sạch đúng vai | xét cổng 2 |
Không có trạng thái "good enough tạm / pilot" (bác Grok câu 7 — trái FID-002 v0.7 §3.4 mục 5).

**Đầu ra code (sau khi duyệt):** `score.py` ghi `fid000_version: v1.0` + `ma_tap` + hash cấu hình đã resolve (M1); `trang_thai_cong(tg_manifest, ef_manifest, ket_qua)` trả **object** `{cong_1, cong_2, tong, nguong, ly_do[]}` (M3 / M5), không trả một giá trị đơn; `kiem_to_hop_m5(manifest)` (cờ thiếu bằng chứng = FALSE); `recall_theo_nguon()` (M6); `mask_coverage()` + `mask_metrics(...)` có điều kiện RP (M7; chỉ số skeleton theo README T47); bộ lọc trạng thái không-âm (M8); `trang_thai_lop(manifest_tg, so_vet)` + `muc_bang_chung()` (M11).
**Canary đỏ trước (C41–C49 + mở rộng QĐ 354):**
- **C41** thiếu hash cấu hình · thiếu `fid000_version` · thiếu mã / phiên bản tập · thiếu sha trọng số → từ chối chấm.
- **C42** ma trận: thiếu lần lượt `model_unseen` · `development_unseen` · `physical_segment_independent` · từng điều kiện B4 (1)–(4) · khai TRUE nhưng thiếu lineage → NOT_EVALUABLE.
- **C43** không có EF → `cong_2` NOT_EVALUABLE **và `cong_1` giữ trạng thái riêng**.
- **C44** box **hoặc mask** của bản đang chấm làm đáp án · hash nguồn đề xuất = hash hệ đang chấm → từ chối.
- **C45** 0 box người thêm → NOT_AVAILABLE · 5 box → `INSUFFICIENT_AUDIT_SAMPLE` · đúng 10 box → tính, ngưỡng ghi TẠM.
- **C46** 10 vết, 4 `NO_VALID_MASK` → coverage 0,6, chất lượng trên 6 · 0 mask hợp lệ → coverage 0, chất lượng NOT_EVALUABLE · thiếu RP → chất lượng NOT_EVALUABLE.
- **C47** `UNREVIEWED` · `UNCERTAIN` · `NO_VALID_MASK` không vào khung sạch / TN.
- **C48** số trên VA bị gắn "nghiệm thu" ở báo cáo **hoặc** API trạng thái cổng → test đỏ.
- **C49** (M11) lớp 12 vết → INCONCLUSIVE + PRELIMINARY dù P / R cao · lớp vắng → NOT_AVAILABLE · gộp 2 lớp con để đủ 30 → test đỏ.
- **C50** `model_unseen` + `development_unseen` TRUE nhưng `physical_segment_independent` FALSE / UNKNOWN → NOT_EVALUABLE.
- **C51** có tệp EF nhưng vai / độc lập không đạt (vd EF-LV-p09) → `cong_2` NOT_EVALUABLE.
- **C52** nguồn đề xuất khác hash nhưng cùng checkpoint / dữ liệu train → cờ `cung_ho_he_cham`, không tự coi độc lập.
- **C53** box Gold thiếu nguồn `may_de_xuat` / `nguoi_them` → "box không phân loại", không tự gán.
- **C54** lớp ngoài phạm vi → `KHONG_CAM_KET`; lớp trong phạm vi không mẫu → NOT_AVAILABLE (hai trạng thái khác nhau).
- **C55** hai cổng YES, `nguong` PROVISIONAL → không gắn "nghiệm thu chính thức".
- **C56** lớp 1–9 vết → EXPLORATORY · 10–29 → PRELIMINARY · không PASS theo lớp.
- **C57** Hydro tốt + LineVue kém, số gộp cao → số gộp không thành kết luận cổng.
- **C58** recall cao nhưng M5 không đạt → vẫn "tham khảo" / NOT_EVALUABLE.
- **C59** (P2, theo T47) SCRATCH 1 px lệch 1 px → báo skeleton / centerline theo dung sai, Dice không đơn độc quyết định.
- **C60** (P2, theo T47) mask nối nhầm 2 vết tách biệt → `false_connection_rate` bắt được.
- **C61** `cong_1` NO + `cong_2` NOT_EVALUABLE → `tong` NO, vẫn báo `cong_2` NOT_EVALUABLE.
- **C62** lớp NOT_EVALUABLE (TG không đạt M5) **và** < 30 vết → NOT_EVALUABLE (ưu tiên hơn INCONCLUSIVE).
- **C63** "video mới" không có xác nhận đoạn cáp → `physical_segment_independent` FALSE.

**Câu hỏi v1.0 cho Andy (duyệt cùng gói GT):** 22. **M1–M4 · M8–M10 + bảng 3.16a / 3.16c** (nguyên tắc QĐ 351 mức 1 + QĐ 322 / 354) — **khuyến nghị: duyệt** · 22b. **M11** trạng thái theo lớp + nhãn mức bằng chứng (QĐ 353 / 354) — **khuyến nghị: duyệt cùng M1–M4** · 23. **M5–M7 + bảng 3.16b** (QĐ 351 mức 2) — **khuyến nghị: duyệt cùng README EXP-113 v1.1 / T47**; ngưỡng M6 (0,20 · 10 box) TẠM; định nghĩa + ngưỡng chỉ số skeleton ở T47.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy; số + đơn vị đếm)
- **Hợp đồng chỉ số (v0.4) APPROVED** khi Andy duyệt định nghĩa §3.0–§3.7, §3.9, §3.11–§3.12 (đại lượng, mẫu số, đơn vị, KTC). Ngưỡng §3.8 và δ để TẠM.
- **FID-000 DONE** khi:
  1. ngưỡng + δ được chốt (phiên bản mới, căn cứ S1-007 / EXP-004 / EXP-006);
  2. code `score` (FID-005) qua toàn bộ canary C01–C18 và các ca phản chứng §5;
  3. mọi README EXP sau trích "thước FID-000 vX.Y" và báo đủ khối §3.11.

## 5. Test / phép đo (test nào, phá thử nào, ghi kết quả vào ALN-RECORD nào)
Test canary (`tests/test_score.py`, viết cùng FID-005), dữ liệu dựng tay, kết quả tính tay:
| Mã | Đầu vào | Kết quả bắt buộc |
|---|---|---|
| C01 | 1 gold, 1 dự đoán đúng | 1 TP |
| C02 | 1 gold, không dự đoán | 1 FN |
| C03 | 1 dự đoán, không gold | 1 FP |
| C04 | 2 gold, 2 dự đoán khớp | 2 TP |
| C05 | 2 dự đoán cùng khớp 1 gold | 1 TP + 1 FP |
| C06 | đúng vị trí, sai lớp | 1 FP + 1 FN |
| C07 | IoU đúng 0,5 | ghép |
| C08 | IoU 0,49 | không ghép |
| C09 | nhóm nhiều khung, 1 khung trúng | cặp được phát hiện; Coverage không thành 100 % |
| C10 | nhóm 2 lớp, trúng 1 lớp | 1 / 2 cặp; recall nhóm = 1 |
| C11 | nhóm ở cả video train và video gold | `leak_guard` từ chối |
| C12 | nhóm nhiều lượt bị chia 2 phía | `leak_guard` từ chối |
| C13 | nhóm không có dự đoán | không chia cho 0, không bỏ khỏi mẫu số |
| C14 | miền quá ít vết | INCONCLUSIVE |
| C15 | miền A đạt, miền B không, policy D | cổng không YES |
| C16 | thêm miền mới | chỉ số, ngưỡng, kết quả miền cũ không đổi |
| **C17** | 2 vết thật sát nhau, cùng lớp | NMS trước top-10 không xoá box đúng của vết thứ hai |
| **C18** | 2 box gold cùng lớp, cùng nhóm, cùng khung (vết tách) | **không** tự gộp: 2 gold; 1 dự đoán khớp (IoU ≥ 0,5) một trong hai → 1 TP + 1 FN; 1 dự đoán phủ cả hai nhưng IoU < 0,5 với từng box → 1 FP + 2 FN |
Thêm:
- **Coverage hai loại:** nhóm 2 lượt (A: 4 box trúng 2; B: 1 box trúng 1) → Raw-frame theo (nhóm, lượt) 0,75 · theo box 0,6. Thu gọn chỉ giữ 2 khung lượt A (2 box, trúng 1) → Workflow (0,5 + 1,0) / 2 = 0,75.
- **Lượt không có quan sát:** nhóm có 3 lượt nhưng lượt 3 không có box gold → mẫu số chỉ 2 lượt.
- **Precision ↔ FP / TP:** P = 0,30 → FP / TP = 2,33.
- **Ghép ưu tiên số cặp:** ca mà tối đa tổng IoU cho 1 cặp nhưng có cách cho 2 cặp → chọn 2 cặp.
- **Bootstrap:** cùng seed → cùng KTC · Hydro lấy mẫu lại theo cụm (2 nhóm cùng cụm luôn đi cùng nhau) · precision khung sạch lấy mẫu theo khung.
- **3 trạng thái:** KTC trên ngưỡng → YES · dưới → NO · cắt qua → INCONCLUSIVE · một chỉ số INCONCLUSIVE → không YES · tầng 1 YES + tầng 2 INCONCLUSIVE → cổng INCONCLUSIVE.
- **Phạm vi lớp:** 1 lớp INCONCLUSIVE → báo cáo không được ghi "hỗ trợ đủ 7 lớp".
- **Hydro không vào cổng** · `compare()` trên holdout đã đọc → từ chối · `report_block()` thiếu phần theo cáp / video, phiên bản gold hoặc tập hiệu chỉnh → lỗi.
- **Canary v0.6 (GPT §5, Claude chọn lọc):** C19 phần chấm ngoài bị dùng chọn ngưỡng → từ chối (R26) · C20 khung có gold bị loại khi thu gọn → Retention Coverage giảm, Workflow Coverage không được báo một mình (B1) · C21 dự đoán không ghép trên UNKNOWN → không vào báo nhầm khung sạch, không vào Precision (Q3) · C22 cụm xuyên 2 tầng → từ chối (FID-005 D16) · C23 2 video có mã vết trùng, không bằng chứng → không tự gộp (B4) · C24 tầng 1 YES, tầng 2 thiếu mốc giờ → tổng INCONCLUSIVE (A4) · C25 chỉ số chính chưa có ngưỡng hiệu lực → không vào cổng, không tự YES (A4) · C26 ngưỡng tạm cho kết quả đạt → `PROVISIONAL`, không nghiệm thu chính thức (A5) · C27 dự đoán điểm ở tâm gold → 0 TP số chính (Q2) · C28 đổi `rotation_correct` ↔ bbox thô → phiên bản gold khác (Q1).
- **Phản chứng tổng hợp:**
  1. tốt Hydro, rất kém LineVue → NO dù số gộp cao;
  2. trung bình cả hai;
  3. tốt LineVue, kém Hydro → cổng theo LineVue, cảnh báo tụt Hydro;
  4. tốt cả hai → YES (nếu tầng 2 đạt);
  5. recall cao, precision thấp → NO;
  6. recall tốt, Coverage kém → NO;
  7. số tổng đạt nhưng một lớp đủ nhóm thất bại → cảnh báo theo lớp;
  8. tầng 1 đạt, tầng 2 không đạt (nháp chậm hơn vẽ tay) → NO.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Duyệt hợp đồng chỉ số v0.4** (định nghĩa, mẫu số, đơn vị, KTC, 2 tầng, phạm vi lớp, chỉ box) — **khuyến nghị duyệt**; ngưỡng và δ để TẠM.
2. **Cổng = tầng 1 (kỹ thuật) và tầng 2 (giờ người S1-004)**; A nay, D khi nhiều miền; Hydro không vào cổng — **khuyến nghị đồng ý**.
3. **Câu hỏi 6 (đã trả lời theo CONS-008):** IoU 0,5 là số chính; IoU 0,75 và ghép tâm là chẩn đoán. Sửa câu E11-3 trong AIMS cho khớp khi Andy duyệt.
4. Rủi ro: chưa có mốc giờ vẽ tay (S1-007) → tầng 2 chưa tính được; cổng giao hàng INCONCLUSIVE cho tới khi Andy vẽ FID-002 lượt 1 có bấm giờ.
5. Rủi ro: gold LineVue nhỏ (2 video) → KTC rộng, kết luận giới hạn "trên tập video gold vX".
6. Rủi ro: 4 / 7 lớp Hydro < 30 nhóm → "đủ bằng chứng cho X / 7 lớp" có thể thấp ở vòng đầu.
7. Rủi ro: chưa có tập hiệu chỉnh LineVue → dùng ngưỡng confidence chọn trên Hydro, có thể lệch trên LineVue; ghi rõ trong báo cáo.

**Câu hỏi v0.6 (§3.14; duyệt bằng tên "FID-000", từng câu hoặc cả bộ):**
8. **Q1** box gold Hydro = `rotation_correct`? **Khuyến nghị: duyệt.**
9. **Q2** số chính không NMS trước ghép? **Khuyến nghị: duyệt.**
10. **Q3** 3 nhóm FP; UNKNOWN ngoài mọi mẫu số; khung sạch Hydro chỉ báo? **Khuyến nghị: duyệt.**
11. **B1** Retention Coverage báo bắt buộc cạnh Workflow Coverage (cổng = luật EXP-001 đã có)? **Khuyến nghị: duyệt.**
12. **B2** LineVue lấy mẫu Precision / báo nhầm khung sạch theo đoạn video? **Khuyến nghị: duyệt.**
13. **B3** LineVue lớp chỉ ở 1 / 2 video gold → INCONCLUSIVE theo lớp; không thêm ngưỡng số khác? **Khuyến nghị: duyệt.**
14. **B4** đơn vị vết LineVue = mã vết FID-002; không mã → không tính Recall LineVue; mã trùng 2 video không tự gộp? **Khuyến nghị: duyệt.**
15. **A1–A9** làm rõ, không đổi luật? **Khuyến nghị: duyệt.**

**Kết quả (QĐ 50, Andy Tin #527 "duyệt FID-000"):** câu 8–15 duyệt theo khuyến nghị → v0.6 APPROVED. [Nguồn](../records/source/20261030_andy_aln_qd50_duyet_fid000_v06.md)

Bài học áp dụng: `ALN-REF-008 BH-TOP1` · `BH-M1` · `BH-M2` · `BH-M3` · `BH-M4` · `BH-M5` · `BH-M6` (§5) · `BH-M7 / M8` · `BH-M9` (§3.12) · AIMS E10 / E11.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 APPROVED — code (ALN-340) | 2026-11-16 | [`src/autoline/cong_gt.py`](../../src/autoline/cong_gt.py) M1 / M3 / M4 / M5 / M6 / M7 / M8 / M10 / M11 + [`tests/test_cong_gt.py`](../../tests/test_cong_gt.py) **canary C41–C58 · C61–C63 xanh** (54 test, gồm bảng 3.16a đủ 10 tổ hợp + đồng bộ `tg_khong_dat_to_hop` registry); C59 / C60 = `tests/test_bam_pixel.py` K1 / K4 · chỉ số mask chi tiết `src/autoline/bam_pixel.py`. Trạng thái YES / NO / INCONCLUSIVE từng cổng vẫn tính bằng §3.3 / §3.8 (`score.py`) rồi đưa vào `trang_thai_cong()` |
| **v1.0 APPROVED** | 2026-11-16 | **QĐ 359** (Andy Tin #1956 "duyệt và commit") — câu 22 (M1–M4 · M8–M10 + bảng 3.16a / c) · 22b (M11) · 23 (M5–M7 + bảng 3.16b, cùng README EXP-113 v1.1 / EXP-139 v0.3) duyệt theo khuyến nghị; ngưỡng vẫn TẠM. Việc tiếp: code canary C41–C63 (ALN-340) |
| v1.0 DRAFT (§3.16, sửa sau cross-check) | 2026-11-16 | **QĐ 354** (Andy Tin #1937 "đồng ý") theo [GPT](../records/consultations/ALN-CONS-075/gpt_crosscheck_fid000_chinh_thuc_20261116.md) + [Grok](../records/consultations/ALN-CONS-075/grok_crosscheck_fid000_20261116.md): dòng "M1–M11 thắng khi xung đột" · M1 hash cấu hình đã resolve + commit + sha trọng số · **M3 ba trạng thái `cong_1` / `cong_2` / `tong` + bảng 3.16a (NO > NOT_EVALUABLE > INCONCLUSIVE > YES) + `nguong` PROVISIONAL** · M4 provenance đề xuất + `machine_assisted` + cờ cùng họ (không cấm) · M5 chép 4 điều kiện B4, cờ thiếu bằng chứng = FALSE · M6 recall theo nguồn box, `INSUFFICIENT_AUDIT_SAMPLE`, chênh chỉ là cờ điều tra · M7 thiếu RP → NOT_EVALUABLE + tên chỉ số skeleton (định nghĩa ở T47) + bảng 3.16b N12 ↔ M7 · §2 ghi mask đã mở · M11 `KHONG_CAM_KET` ≠ NOT_AVAILABLE + nhãn EXPLORATORY / PRELIMINARY / DU_NGUONG (giữ 30) · bảng 3.16c tập → kết luận · canary C41–C49 mở rộng + C50–C63. Không theo: hạ ngưỡng 30 · cấm nguồn đề xuất học TR · ngưỡng 15–20 % người thêm · "Pilot good enough" |
| v1.0 DRAFT (§3.16) | 2026-11-16 | **Gói GT** (T36 · Andy Tin #1927; QĐ 322 / 351 / 352): M1 đóng băng có phiên bản · M2 hai cổng = ô 33 / 34 · M3 thêm NOT EVALUABLE · M4 nguồn đáp án = người verify trên đề xuất máy khác bản đang chấm (gạch §3.1 "chỉ do người · 7 lớp Hydro") · M5 cờ độc lập + tổ hợp nghiệm thu · M6 recall phần người thêm · M7 mask phủ vết trước (sửa N12) · M8 trạng thái không-âm · M9 nguồn × cáp × lớp + mã tập · M10 tập nào chấm gì · §3.7 bỏ "mặc định 7 lớp Hydro" · canary C41–C48. Chờ Andy duyệt (QĐ 109); v0.9 hiệu lực tới khi duyệt |
| v0.8 APPROVED | 2026-11-04 | **QĐ 121** (Andy "duyệt cập nhật vào đồng thuận. ý kiến đề xuất cuối cùng claude"; GPT tư vấn EXP-032 T1): N3 thêm **`fp_trung`** (box trùng trên vết đã khớp → xoá), tách khỏi `fp_keo` (chỉ vết chưa khớp → kéo sửa); `bat_dinh` không vào loại FP nào · canary C39. [Nguồn](../records/source/20261104_andy_aln_qd121_duyet_dong_thuan_exp032.md) |
| v0.9 APPROVED | 2026-11-04 | **QĐ 129** (Andy "aprrove." tờ trình ALN-EXP-033 v0.3 §9.6 câu 2 = (a)): N1 thêm luật mẫu số P @ 0,5 — box loại `bat_dinh` (N3) ra khỏi mẫu số; P mọi box = chẩn đoán. Lý do: v0.8 N3 nói box này "không thuộc loại FP nào" nhưng N1 chưa nói mẫu số → code tính như sai, lệch thước E1 cũ (`ignore`). Code `so_chinh_nhap(bat_dinh=…)` · canary C40. [Nguồn](../records/source/20261104_andy_aln_qd129_duyet_exp033_v03.md) |
| v0.7 APPROVED | 2026-11-04 | **QĐ 120** (Andy "approve"): §3.15 N1–N12 hiệu lực, câu 16–21 duyệt theo khuyến nghị; ngưỡng N6 vẫn PROVISIONAL. [Nguồn](../records/source/20261104_andy_aln_qd120_duyet_fid000_v07.md) |
| v0.7 DRAFT (§3.15) | 2026-11-04 | **Đề xuất — chờ Andy duyệt** (QĐ 119 · CA-029 · CONS-044): N1 số chính cổng nháp = IoU 0,5 · N2 ba loại precision · N3 box sai xoá / kéo · N4 box ảnh sạch (tổng + số ảnh) · N5 chỉ số gọi lớp (macro-F1, balanced, coverage, selective, uncertain, ECE) · N6 mức tự động L2 / L3 theo lớp · N7 công người kiểm · N8 lỗi lọt (gold ẩn) · N9 bộ xác minh · N10 leave-one-video-out · N11 chi phí. v0.6 vẫn hiệu lực. **Sửa cùng ngày (Andy "ok vậy sửa đi"):** N1 khớp B4 (LineVue = "R box", Recall (nhóm, lớp) INCONCLUSIVE, KTC theo lượt quay) · N6 lớp < 30 vết → INCONCLUSIVE giữ L1 (QĐ 11) · thêm **N12 mask** · canary C29–C38 · câu hỏi 16–21. Vẫn DRAFT |
| v0.4 APPROVED | 2026-10-29 | **Andy duyệt** (tin #145 "ok"; QĐ 23): hợp đồng chỉ số §3.0–§3.7, §3.9, §3.11–§3.12 + cổng tầng 1 + tầng 2, A nay / D sau, Hydro không vào cổng + câu 6 (IoU 0,5 chính). **Ngưỡng §3.8 + δ vẫn TẠM** — chốt ở phiên bản sau khi có S1-007 / EXP-004 / EXP-006. AIMS E11-3 sửa cho khớp (v2.5) |
| v0.4 | 2026-10-29 | **Hợp đồng chỉ số** (GPT phản biện v0.3 → tổng hợp ALN-CONS-008 → Andy tin #144 "ok"). **Sửa lỗi v0.3:** precision 0,30 = **2,33** box sai / box đúng (v0.3 ghi "~2") · Coverage tách **Raw-frame / Workflow**, chốt mẫu số (lượt không có quan sát không tính sót) · bootstrap Hydro theo **114 cụm** (v0.3 theo nhóm) · **bỏ tự gộp** 85 box cùng lớp / nhóm / khung. **Thêm:** **2 tầng** (kỹ thuật + hiệu quả quy trình S1-004 / S1-007, nơi đo FID-010 / EXP-006) · đơn vị lấy mẫu lại theo từng chỉ số · **phạm vi lớp hỗ trợ** + "đủ bằng chứng cho X / 7 lớp" · tập hiệu chỉnh ngưỡng confidence (không dùng gold; ngưỡng theo miền cần tập hiệu chỉnh của miền) · R@10 khoá cách tính (10 / ảnh, NMS trước, số phụ) · canary C17 / C18 · phản chứng 8. **Thu hẹp:** chỉ đầu ra **box** (OBB / mask để sau). **Đổi tên:** Recall phát hiện (nhóm, lớp). **Ngưỡng 0,50 / 0,50 / 0,30 và δ 0,03 → TẠM**, chưa khoá; cổng thật = tầng 2 (giờ −20 %, SRS-S1-004) |
| v0.6 APPROVED | 2026-10-30 | **QĐ 50** (Andy Tin #527 "duyệt FID-000", câu 8–15). Nội dung soạn ở bản đề xuất §3.14: Q1–Q3 (CONS-018 §2.4, chờ Andy từ Tin #473) + GPT kiểm chéo v0.5 (CONS-020, Andy Tin #525): 7 câu luật mới (Q1–Q3, B1–B4) + 9 làm rõ (A1–A9, sửa tại chỗ §3.1, §3.6, §3.10) · canary C19–C28 · câu 8–15 §6 |
| v0.5 | 2026-10-30 | QĐ 25 (Andy Tin #183): bỏ holdout Hydro — dòng tập "Holdout Hydro" + sơ đồ + luật chọn; bộ test cuối = gold khách. Không đổi hợp đồng chỉ số khác |
| v0.3 | 2026-10-29 | Andy tin #138 → phiếu CONS-006 → tổng hợp CONS-007 → tin #142: một thước 4 tầng · vai trò miền · cổng A nay / D sau · recall (nhóm, lớp) · luật ghép chặt · báo nhầm khung sạch · canary C01–C16 |
| v0.2 | 2026-10-29 | Andy tin #136 + EXP-010 v1.2, CONS-002…005, QĐ 22: bộ × tập · Coverage theo (nhóm, lượt) · báo cáo 6 phần · chống rò |
| v0.1 | 2026-10-29 | Bản đầu (Andy tin #87; đầu vào EXP-000 v1.0) |
| v0.6 · ghi chú | 2026-10-31 | Sửa chữ theo QĐ 55 (Andy "ok hết"), không đổi nội dung đã duyệt: dòng "Làm ở" ghi đúng tệp `score.py` + `stats.py` (trước ghi thư mục `score/` không có) · dòng "Bước pipeline: 5" |
