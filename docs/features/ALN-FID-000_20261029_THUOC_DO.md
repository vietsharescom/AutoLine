# ALN-FID-000 — Thước đo AutoLine (hợp đồng chỉ số): một bộ luật đo · 2 tầng · đơn vị · mẫu số · ghép · KTC · nghiệm thu · báo cáo
ID: ALN-FID-000 | Version: v0.5 | Status: APPROVED | Date: 2026-10-30
Truy vết: SRS-CS-002, SRS-CS-006, SRS-CS-009, SRS-CS-010, SRS-S1-004, SRS-S1-006, SRS-S1-007, SRS-S2-004, SRS-DATA-014, BO-04, ACC-03, ACC-04, ACC-05, OPN-07
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: đặc tả (văn bản này) → code `src/autoline/score/` khi chép đợt 3a (FID-005) + test canary
Dự án: AutoLine (project_id: autoline)
Đầu vào: ALN-EXP-000 v1.0 · ALN-EXP-010 v1.2 (V0) · ALN-CONS-002…005 · ALN-CONS-006 / 007 (một thước) · **ALN-CONS-008 (GPT phản biện v0.3)** · QĐ 5 / 11 / 15 / 18 / 22 · Andy tin #138, #142, #144 ("ok" hướng v0.4)

## 1. Mục tiêu (1–2 câu)
**AutoLine có MỘT thước đo**: một bộ luật đo bất biến cho mọi bộ dữ liệu và mọi khách (Andy tin #138; CONS-007). Bản v0.4 là **hợp đồng chỉ số**: khoá **đại lượng cần đo và cách đo** (định nghĩa, mẫu số, đơn vị, cấu trúc KTC). **Ngưỡng nghiệm thu để tạm, chưa khoá** (CONS-008, Andy tin #144): ngưỡng chỉ có ý nghĩa khi đại lượng đã đúng, và phải có số đo giờ người làm căn cứ.

## 2. Phạm vi — làm / không làm
**Làm:** 4 tầng của thước (§3.0) · **2 tầng đánh giá**: chất lượng kỹ thuật và hiệu quả quy trình (§3.3) · **chỉ đầu ra box** · ngưỡng tạm (§3.8) · canary C01–C18 + phản chứng (§5).
**Không làm (v0.4):**
- đầu ra **OBB / mask**: mở rộng sau, khi sản phẩm có loại đầu ra đó;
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
| **Tập hiệu chỉnh** (validation Hydro, theo cụm; sau này thêm tập hiệu chỉnh LineVue) | chọn cấu hình, checkpoint, **ngưỡng confidence** | không, trong fold đó |
| Phần chấm k-fold Hydro | phát triển, giữ / bỏ thay đổi (QĐ 15); mỗi nhóm chấm đúng 1 lần, gộp dự đoán 5 fold | có, ở fold khác |
| ~~Holdout Hydro~~ | **BỎ — QĐ 25** (2026-10-30): Hydro không có holdout; toàn bộ vào 5-fold theo cụm. Bộ test cuối (CS-009, ACC-05) = gold khách LineVue | — |
| **Gold LineVue** | **cổng nghiệm thu**; **không** dùng để chọn model / ngưỡng | không bao giờ |
- Hôm nay thước chỉ chấm được trên Hydro; LineVue chỉ chấm khi có gold FID-002. Trước đó mọi số LineVue là **thăm dò**.
- **Nguồn đáp án** (BH-M4): chỉ do người (Hydro: chuyên gia Hydro-Québec; LineVue: Andy theo chuẩn Hydro). Không dùng nhãn v1.5 (QĐ 12) hay box do model đang chấm sinh ra. Chỉ 7 lớp Hydro (QĐ 18).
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
- **NMS chạy trước** (cùng lớp, IoU 0,5), rồi mới lấy 10 box điểm cao nhất.
- Cặp (nhóm, lớp) được tính tìm thấy khi **≥ 1 khung** có box đúng trong top 10.
- K = 10 khoá. Nguồn không có điểm → không tính, ghi lý do.
- Canary: hai vết thật nằm sát nhau, NMS không được xoá box đúng của vết thứ hai (C17).

### 3.7 Đủ dữ liệu + phạm vi lớp (sửa v0.4)
- **Phạm vi lớp hỗ trợ** khai **trước khi chấm**: danh sách lớp AutoLine cam kết cho miền đó. Mặc định 7 lớp Hydro.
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
- **ĐẠT** = cận dưới KTC 95 % của hiệu > 0 và hiệu ≥ **δ** · **KHÔNG ĐẠT** = cận trên ≤ 0 · còn lại **INCONCLUSIVE**.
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

**Đầu ra code (FID-005):**
- `match(pred, gold, iou=0.5, by_class=True)` · `recall_detect_pair()` · `recall_detect_group()` · `coverage(kind="raw"|"workflow", per="group_pass")` · `clean_fp()` · `r_at_k(k=10, nms_first=True)`
- `bootstrap_ci(metric, resample_unit, strata, n=2000, seed)` · `domain_status(tier=1|2)` · `release_gate(domains, policy="A"|"D")` · `compare()` · `leak_guard(split)`
- `report_block()` (9 phần §3.11)
- JSON ghi phiên bản FID-000, phiên bản gold, ngưỡng confidence + tập hiệu chỉnh, phạm vi lớp.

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

Bài học áp dụng: `ALN-REF-008 BH-TOP1` · `BH-M1` · `BH-M2` · `BH-M3` · `BH-M4` · `BH-M5` · `BH-M6` (§5) · `BH-M7 / M8` · `BH-M9` (§3.12) · AIMS E10 / E11.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.4 APPROVED | 2026-10-29 | **Andy duyệt** (tin #145 "ok"; QĐ 23): hợp đồng chỉ số §3.0–§3.7, §3.9, §3.11–§3.12 + cổng tầng 1 + tầng 2, A nay / D sau, Hydro không vào cổng + câu 6 (IoU 0,5 chính). **Ngưỡng §3.8 + δ vẫn TẠM** — chốt ở phiên bản sau khi có S1-007 / EXP-004 / EXP-006. AIMS E11-3 sửa cho khớp (v2.5) |
| v0.4 | 2026-10-29 | **Hợp đồng chỉ số** (GPT phản biện v0.3 → tổng hợp ALN-CONS-008 → Andy tin #144 "ok"). **Sửa lỗi v0.3:** precision 0,30 = **2,33** box sai / box đúng (v0.3 ghi "~2") · Coverage tách **Raw-frame / Workflow**, chốt mẫu số (lượt không có quan sát không tính sót) · bootstrap Hydro theo **114 cụm** (v0.3 theo nhóm) · **bỏ tự gộp** 85 box cùng lớp / nhóm / khung. **Thêm:** **2 tầng** (kỹ thuật + hiệu quả quy trình S1-004 / S1-007, nơi đo FID-010 / EXP-006) · đơn vị lấy mẫu lại theo từng chỉ số · **phạm vi lớp hỗ trợ** + "đủ bằng chứng cho X / 7 lớp" · tập hiệu chỉnh ngưỡng confidence (không dùng gold; ngưỡng theo miền cần tập hiệu chỉnh của miền) · R@10 khoá cách tính (10 / ảnh, NMS trước, số phụ) · canary C17 / C18 · phản chứng 8. **Thu hẹp:** chỉ đầu ra **box** (OBB / mask để sau). **Đổi tên:** Recall phát hiện (nhóm, lớp). **Ngưỡng 0,50 / 0,50 / 0,30 và δ 0,03 → TẠM**, chưa khoá; cổng thật = tầng 2 (giờ −20 %, SRS-S1-004) |
| v0.5 | 2026-10-30 | QĐ 25 (Andy Tin #183): bỏ holdout Hydro — dòng tập "Holdout Hydro" + sơ đồ + luật chọn; bộ test cuối = gold khách. Không đổi hợp đồng chỉ số khác |
| v0.3 | 2026-10-29 | Andy tin #138 → phiếu CONS-006 → tổng hợp CONS-007 → tin #142: một thước 4 tầng · vai trò miền · cổng A nay / D sau · recall (nhóm, lớp) · luật ghép chặt · báo nhầm khung sạch · canary C01–C16 |
| v0.2 | 2026-10-29 | Andy tin #136 + EXP-010 v1.2, CONS-002…005, QĐ 22: bộ × tập · Coverage theo (nhóm, lượt) · báo cáo 6 phần · chống rò |
| v0.1 | 2026-10-29 | Bản đầu (Andy tin #87; đầu vào EXP-000 v1.0) |
