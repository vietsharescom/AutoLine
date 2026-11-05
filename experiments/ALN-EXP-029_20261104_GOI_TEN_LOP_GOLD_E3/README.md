# ALN-EXP-029 — Chọn engine điền sẵn lớp cho Stage 1 (khâu B): phân loại crop (DINOv2 kNN · linear probe · prototype · hình học) và RF-DETR (đầu 4 lớp · Hydro 7) — chia theo lượt quay, thước E3 + Q4
ID: ALN-EXP-029 | Version: v0.7 | Status: APPROVED | Date: 2026-11-04
Truy vết: SRS-S1-005 · **QĐ 136** (luôn điền sẵn lớp top-1) · **QĐ 137** (train lại K3 / R7k theo 5 nhóm lượt quay) · **QĐ 138** (crushed LineVue — giới hạn, chỉnh sau ALN-176) · QĐ 135 (không gọi lại GPT M1) · QĐ 134 (Q4 làm thước) · QĐ 119 · [ALN-CONS-047](../../docs/records/consultations/ALN-CONS-047_20261105_CONSULTATION_REPORT_TONG_HOP_EXP029_GAN_LOP.md) v0.4 (tư vấn Claude · Copilot · GPT) · [ALN-RPT-021](../../docs/records/reports/ALN-RPT-021_20261105_KIEM_DINH_NGHIA_CRUSHED/README.md) · FID-000 §3.15 N5 · FID-009 phần B · [ALN-EXP-017](../ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) · T11 `runs/ALN-044/m1/ket_qua.json` · [ALN-EXP-027](../ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) | Bước pipeline: 8 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-029 -- python experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/gt.py --buoc <a|b|c|d|e>` | Phần nặng: `runs/ALN-EXP-029/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-167** | Train gộp nguồn? **KHÔNG** (K3 / R7k train trên pilot LineVue; Hydro chỉ qua trọng số khởi tạo) | Chỉ số chính: **độ đúng top-1 theo từng lớp khi máy điền mọi box** (recall + precision lớp, macro-F1) **trên fold lượt quay giữ lại**, báo E3 · Q4 riêng
Stage: 0

<!-- v0.6 viết lại §1–§7 theo CONS-047 + QĐ 136 / 137 / 138. v0.7 sửa 10 điểm GPT kiểm v0.6 (Andy chuyển GPT.md: "REVISE — APPROVE AFTER FIXES") + đính chính ngày (CA-032: hồ sơ ghi 05/11 là ngày UTC; giờ Andy UTC−5 vẫn 04/11). Andy "ok" ở phiên 21 = đồng ý SOẠN v0.6, KHÔNG phải duyệt README. §9 cũ giữ để truy vết. CHƯA viết code, CHƯA chạy. -->

## 1. Mục tiêu
QĐ 136: Stage 1 **luôn điền sẵn lớp top-1** cho mọi box nháp; người xác nhận hoặc đổi lớp (đổi sai = 1 thao tác, bằng tự chọn; mỗi lớp đúng bớt 1 thao tác — lô L01: 58 / 69 box phải gán tay). EXP-029 trả lời:
- **Q1:** với box đã biết vị trí (box thước), **engine nào điền lớp đúng nhất cho từng lớp** khi phải điền **mọi** box?
- **Q2:** dưới **ngưỡng tin cậy** nào thì gắn cờ **"kiểm kỹ"** (độ đúng phần không cờ cao, phần có cờ thấp)?
- **Q3:** kết quả có giữ được khi **lượt quay chưa thấy** lúc học (chia theo lượt quay)?
- **Q4:** engine có học **vết** hay chỉ học **hình dạng box** của người vẽ (so với đối chứng hình học K5)?
Đầu ra: **cấu hình lớp cho FID-009 phần B** (engine điền + ngưỡng cờ theo lớp).

**Đã biết (không chạy lại):** GPT M1 zero-shot — pilot LineVue 44 / 82, **crushed 0 / 33** (25 → long scratch), precision long scratch ≈ 0,58; Hydro 0,579 (EXP-017) → **M1 không dùng làm engine** (QĐ 135). RF-DETR Hydro 7 lớp dùng thẳng trên LineVue: không tín hiệu (EXP-020).

![M1 T11](figs/m1_t11_pilot.png)
*GPT M1 trên pilot LineVue (T11): xám = box Andy vẽ, xanh = M1 gọi đúng; phải = nhầm hay gặp (`ve_m1_t11.py`, chỉ đọc kết quả đã có).*

**Giới hạn lớp (QĐ 138, ALN-RPT-021):** nhãn "crushed" LineVue của Andy phần lớn là vệt xước dọc sợi — định nghĩa Hydro (lõm / dập cục bộ) khó áp; **chưa chỉnh** (ALN-176). Mọi số crushed / long scratch trong thí nghiệm này mang nhãn **"crushed chưa chỉnh theo QĐ 138"**; không dùng chúng để chốt định nghĩa.

## 2. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
### 2.1 Dữ liệu
| Vai trò | Bộ | Vết theo lớp | Ghi chú |
|---|---|---|---|
| **Học (chính)** | pilot T11 b3, 23 ảnh (bỏ P17 / P19, QĐ 114) | 80: crushed 33 · long scratch 39 · deposit 7 · welded 1 | 15 lượt quay |
| Học (nhánh phụ — ablation) | + lô L01 (bộ `stage1_L01`, QĐ 132) | + 60: crushed 33 · long scratch 26 · deposit 1 | box sửa từ nháp máy → **không vào số chính** |
| **Thước 1** | gold E3 (`86e6344f…`) | 60: crushed 26 · long scratch 24 · deposit 7 · welded 3 | đọc **một lượt — lần 7** (sổ `so_doc_gold.jsonl`) |
| **Thước 2** | Q4 (`a5a13fa8…`, QĐ 134) | 55: crushed 26 · long scratch 22 · deposit 7 | ghi sổ `runs/ALN-EXP-029/so_doc_q4.jsonl` |
| Đối chiếu miền | Hydro 236 đơn vị (EXP-017, phép chia `split_hydro_lock.json`) | 7 lớp | **chỉ tầng A**, mẫu học từ fold khác; không dùng để quyết LineVue |
E3 · Q4 · pilot cùng các lượt quay (khác cụm khung) → `CUNG_VIDEO_KHAC_KHUNG`.

### 2.2 Chia theo lượt quay (QĐ 137) — **grouped CV nội bộ, KHÔNG phải kiểm định video mới**
- **029A — lineage (bắt buộc ĐẠT trước mọi bước học):** manifest **mọi ảnh** pilot · L01 · E3 · Q4: mã ảnh · sha256 · lượt quay (`run`, đọc từ tên tệp bằng `leak_guard._run_of`) · số khung · cụm khung (`lv_clusters`, khoảng hở 30 khung). Kiểm, **dừng nếu vi phạm**: (a) 0 ảnh trùng sha giữa các bộ; (b) 0 ảnh học cùng cụm khung với ảnh thước; (c) mỗi lượt quay thuộc **đúng một** nhóm — mọi ảnh (học lẫn thước) của lượt đó đi cùng nhóm; (d) ảnh thiếu `run` / số khung → dừng (không đoán).
- **Gom nhóm:** các lượt quay có ảnh thước (E3 + Q4) chia **5 nhóm** cân số vết thước (thuật toán tham lam theo số vết giảm dần, seed cố định); lượt quay chỉ có ảnh học → không vào nhóm chấm, luôn được dùng để học. Khoá `runs/ALN-EXP-029/fold.json` + sha **trước** khi học.
- Với nhóm k: **mọi ảnh học thuộc lượt quay của nhóm k bị loại** (pilot, L01) → học → dự đoán vết E3 / Q4 của nhóm k. Mỗi vết thước được dự đoán **một lần**, bởi model chưa thấy lượt quay của nó.
- **Phạm vi kết luận:** đây là kiểm chéo theo lượt quay **trong cùng tập video** khách đã quay (14–15 lượt); không chứng minh hiệu năng trên video / đợt quay mới. Không chia ngẫu nhiên theo box / crop.

### 2.3 Engine
**Tầng A — phân loại crop** (cùng crop quanh box thước, cùng bộ học; không định vị):
| Mã | Engine | Tin cậy |
|---|---|---|
| **A1** | DINOv2-small → **kNN k = 5** cosine | tỉ lệ phiếu · margin top-1 / top-2 · khoảng cách láng giềng gần nhất |
| **A2** | DINOv2-small → **linear probe** (logistic, cân lớp, L2 cố định C = 1) | xác suất lớp |
| **A3** | DINOv2-small → **prototype** (trung bình embedding mỗi lớp, cosine) | khoảng cách tới prototype · margin |
| **K5** | **chỉ hình học box, không pixel ảnh** — 4 đặc trưng không thứ nguyên: tỉ lệ cạnh (dài / ngắn, cạnh thật của OBB nếu có) · cạnh ngắn ÷ chiều cao ảnh · cạnh dài ÷ chiều cao ảnh · diện tích ÷ diện tích ảnh (mọi ảnh LineVue 1.920 × 1.080) → logistic, chuẩn hoá z **fit trên phần học của fold** | xác suất — **đối chứng**, không làm engine. Số 65–71 % ở CONS-046 là **trong mẫu** (ngưỡng chọn trên chính dữ liệu) — không phải năng lực tổng quát |
| Mốc | luôn đoán lớp đông nhất **trong phần học của từng nhóm** (không tính trên toàn pilot hay thước) | — |
Đặc trưng DINOv2: **gộp patch-token trong vùng box** (+ CLS báo phụ). 2 cỡ crop (sát box + 10 % · box + 50 %): **trong mỗi nhóm k**, chọn bằng kiểm chéo lồng (để-một-lượt-quay-ra) **chỉ trên phần học của nhóm k** (macro-F1); không dùng E3 / Q4 để chọn. Cấu hình triển khai duy nhất (cho FID-009): cỡ crop được chọn ở **đa số nhóm** (hoà → sát box + 10 %).

**Tầng B — detector-assisted** (báo **bảng riêng**, không xếp hạng chung tầng A):
| Mã | Engine | Train | Báo thêm |
|---|---|---|---|
| **K3** | RF-DETR Small ô dải, khởi tạo Hydro 1 lớp, **đầu 4 lớp mới** (như R1 EXP-027) | pilot theo 5 nhóm, **1 seed / nhóm** | chạy trên crop quanh box thước, báo **3 tầng**: (i) phát hiện — % crop có box khớp (IoU ≥ 0,3) · không box · nhiều box; (ii) lớp **trên box khớp**; (iii) **toàn bộ** — mọi box thước trong mẫu số, crop không có box khớp = **sai** |
| **R7k** | RF-DETR khởi tạo Hydro 7 lớp, **giữ đầu 7 lớp** (ánh xạ 4 lớp pilot → ID Hydro, có test) | như K3 | như K3 |
10 lần train (~5–6 phút / lần, đo EXP-027) ≈ **55 phút GPU**, ≈ 8,5 GB đĩa (ổ D trống 57 GB, 05/11). Guard FID-013 trước mỗi lần train.

### 2.4 Chỉ số (mọi chỉ số trên dự đoán **ngoài fold**)
- **Theo lớp, coverage 100 %** (máy điền mọi box — QĐ 136): recall lớp · precision lớp (khi máy nói lớp đó) · F1 · ma trận nhầm (crushed → long scratch và ngược lại báo riêng).
- Tổng: độ đúng top-1 · macro-F1 · balanced accuracy.
- **Cờ "kiểm kỹ":** trong mỗi nhóm k, ngưỡng tin cậy chọn trên dự đoán **ngoài fold lồng** (để-một-lượt-quay-ra) của **phần học nhóm k** — không dùng dự đoán trong mẫu — là ngưỡng **thấp nhất** cho độ đúng phần không cờ ≥ **0,80** với ≥ **20** box không cờ; **không ngưỡng nào đạt → cờ mọi box** của engine đó. Khoá ngưỡng trước khi mở E3 / Q4. Triển khai: trung vị ngưỡng 5 nhóm. Trên thước báo: % box có cờ · số box không cờ + KTC 95 % · độ đúng phần không cờ / có cờ · **accepted recall** = (gold lớp c được điền đúng **và** không cờ) / (tổng gold lớp c). Số box không cờ < 20 → không tuyên bố độ đúng phần không cờ.
- Theo lượt quay / nhóm: kết quả **từng nhóm** + min–max; báo **E3 riêng · Q4 riêng**; gộp chỉ mô tả.
- **Mỗi lớp:** số vết · **số lượt quay có lớp đó** · **số nhóm có lớp đó** — 52 crushed / 46 long scratch không phải 52 / 46 quan sát độc lập (14 lượt quay, một người vẽ). deposit / welded: chỉ mô tả; broken / bent / spaced: **không có thước LineVue**, không kết luận.
- KTC bootstrap theo lượt quay — chỉ mô tả (14 lượt, không ổn định — GPT); ECE chỉ mô tả.
- **Không** báo "nhất quán khung kề" lần này (cần ghép cùng vết qua khung — để sau, ghi đề xuất).

### 2.5 Quyết theo lớp (ghi trước)
| Kết luận | Luật (trên thước, ngoài fold) | Stage 1 |
|---|---|---|
| **Engine điền lớp (tầng A)** | **cùng một** engine A có macro-F1 cao nhất **riêng trên E3 và riêng trên Q4**, **và** trên **mỗi** thước hơn **cả mốc lẫn K5** ≥ **0,10** macro-F1 | điền lớp bằng engine này; dưới ngưỡng tin cậy → cờ "kiểm kỹ" |
| **INCONCLUSIVE** | E3 và Q4 chọn **hai engine khác nhau**, hoặc engine thắng không vượt mốc / K5 ≥ 0,10 ở **cả hai** thước | không chọn theo số gộp; Stage 1 dùng dòng dưới |
| **Chưa có engine tốt** | không engine nào hơn K5 ≥ 0,10 | vẫn điền (QĐ 136) bằng **mốc lớp đông nhất** + cờ "kiểm kỹ" mọi box; ghi "chưa học được vết" |
| Lớp < 30 vết trên E3 + Q4 (deposit 14 · welded 3) | chỉ mô tả | điền theo engine chung, luôn cờ |
| Tự chấp nhận (L3) | **không xét** | — |
**Tầng B quyết riêng, không xếp hạng ngang tầng A** (detector có bước tìm box trong crop): tầng B chỉ được chọn thay tầng A khi chỉ số **(iii) toàn bộ** (box không tìm thấy = sai) của nó hơn engine A tốt nhất ≥ 0,10 macro-F1 **trên cả E3 và Q4**; không thì tầng B chỉ báo cáo.

**Ngưỡng 0,10 và 0,80 là quy ước vận hành chốt trước** (đủ lớn so với dao động giữa nhóm ở cỡ mẫu này — Claude, V3), **không** phải ngưỡng khoa học đã chứng minh.

### 2.6 Kiểm (E11)
| Ô | Điền |
|---|---|
| Đơn vị đếm | vết lớp (E3 60 · Q4 55 · Hydro 236); `bat_dinh` không chấm |
| Cách ghép | tầng A: không ghép (crop box thước) · tầng B: box detector ↔ box thước IoU ≥ 0,3 trong crop |
| Nguồn gốc thước | E3 / Q4: Andy vẽ mù · Hydro: chuyên gia |
| Chọn cấu hình trên tập nào | cỡ crop, ngưỡng cờ: **pilot** kiểm chéo theo lượt quay; k = 5, C = 1 cố định trước |
| Giao nhau | 029A kiểm: 0 ảnh học cùng cụm khung gold; 0 ảnh học thuộc lượt quay của nhóm đang chấm; guard FID-013 trước train |
| Thử khô | 2 vết / engine trên pilot — **chỉ kiểm kỹ thuật**, không dùng để chọn engine / cấu hình |
| Kiểm tự động (dừng nếu sai) | số box vào = số box ra mỗi bước · ánh xạ class ID 4 lớp ↔ 7 lớp Hydro (test) · toạ độ crop trong ảnh, crop rỗng → dừng · embedding NaN / Inf → dừng · model không trả dự đoán → ghi và tính sai (tầng B) · **0 ảnh thước trong dữ liệu học / ngân hàng** (kiểm theo sha + mã ảnh) |
| Số trích | T11 · EXP-017 · EXP-027 `train_info.json` · CONS-046 (K5 hình học 65–71 % trên dữ liệu học) |

### 2.7 Chi phí
0 USD API · GPU ≈ 55 phút (tầng B) + vài phút (DINOv2) · ≈ 8,5 GB đĩa (giữ checkpoint; xoá phải hỏi Andy) · Andy 0 phút.

## 3. Cách chạy (chuỗi 029A → E)
1. `--buoc a` — audit lineage: manifest ảnh · box · lượt quay · nguồn nhãn · cụm khung cho pilot / L01 / E3 / Q4; dựng + khoá 5 nhóm (`fold.json`).
2. `--buoc b` — tầng A: đặc trưng DINOv2 (2 cỡ crop) → chọn cỡ crop + ngưỡng cờ trên pilot → A1 / A2 / A3 / K5 / mốc theo 5 nhóm (chính: pilot; phụ: + L01) → dự đoán E3 / Q4; Hydro (tầng A).
3. `--buoc c` — tầng B: train K3 / R7k × 5 nhóm (1 seed) → dự đoán trên crop box thước.
4. `--buoc d` — crushed ↔ long scratch: nhầm hai chiều · theo cỡ box · theo lượt quay.
5. `--buoc e` — bảng quyết theo lớp (§2.5) + hình → README §4–6 → báo cáo + sổ cái → cấu hình lớp FID-009 phần B.
Đọc gold E3 **một lần** ở bước chấm (b + c cùng một lượt đọc, ghi sổ); Q4 ghi sổ.

## 4. Kết quả
(điền sau khi chạy)

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 và Q4 cùng các lượt quay với pilot (khác cụm khung). Chia 5 nhóm lượt quay giảm rò theo video **trong** bộ dữ liệu này, nhưng không tạo bộ kiểm độc lập mới. Andy vẽ cả dữ liệu học lẫn thước. Nhãn crushed chưa chỉnh theo QĐ 138.

## 5. Kết luận
(điền sau khi chạy)

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
(điền sau khi chạy) — Không (theo CONS-047): gọi lại GPT M1 (QĐ 135) · few-shot GPT (để đề xuất riêng) · stacking · CLIP (để sau) · đặc trưng bề rộng / sợi và nhám mép (chưa có `soi_px` / mask) · ngưỡng L2 0,75 (Copilot đọc nhầm cận dưới KTC).

## 7. Tờ trình duyệt v0.7 — đối chiếu 10 điểm GPT (kiểm v0.6: "REVISE — APPROVE AFTER FIXES")
| # | GPT nêu | Sửa ở v0.7 | Mục |
|---|---|---|---|
| 1 | Fold chưa chứng minh độc lập | 029A kiểm lineage (sha · cụm khung · mỗi lượt quay đúng 1 nhóm · thiếu `run` → dừng); ghi rõ **grouped CV nội bộ, không phải video mới** | §2.2 |
| 2 | K5 phụ thuộc pixel / có thể rò | K5 chỉ 4 đặc trưng **không thứ nguyên**, chuẩn hoá fit trong phần học; 65–71 % ghi là **trong mẫu** | §2.3 |
| 3 | Luật chọn chưa chặt | "cùng chiều" = **cùng engine thắng riêng E3 và riêng Q4**, vượt mốc / K5 ≥ 0,10 trên **mỗi** thước; khác nhau → **INCONCLUSIVE**; 0,10 / 0,80 ghi là quy ước vận hành | §2.5 |
| 4 | Ngưỡng cờ có thể overfit | chọn trên dự đoán **ngoài fold lồng** của phần học; ≥ 20 box không cờ; không đạt → cờ mọi box; khoá trước khi mở thước; báo KTC | §2.4 |
| 5 | Tầng B xếp ngang tầng A | báo 3 tầng (phát hiện · lớp trên box khớp · **toàn bộ, không box = sai**); B chỉ thay A khi hơn ở chỉ số toàn bộ trên cả hai thước | §2.3 · §2.5 |
| 6 | Mốc lớp đông nhất có thể rò | tính **trong phần học từng nhóm** | §2.3 |
| 7 | Mẫu số theo lớp | thêm số lượt quay / số nhóm có lớp + kết quả từng nhóm; deposit / welded mô tả; broken / bent / spaced không kết luận | §2.4 |
| 8 | Cấu hình chưa khoá | cỡ crop + ngưỡng chọn **trong từng nhóm** bằng CV lồng; cấu hình triển khai = đa số nhóm / trung vị (ghi trước) | §2.3 · §2.4 |
| 9 | Thử khô chưa đủ | thêm danh sách **kiểm tự động** (dừng nếu sai); thử khô không dùng để chọn | §2.6 |
| 10 | Ngày + trạng thái | ngày **04/11** (CA-032: trước ghi ngày UTC 05/11); "Andy ok" = đồng ý soạn, **không** phải duyệt — README vẫn **DRAFT** | đầu tệp · Lịch sử |
**Không đổi:** 0 USD API · ~55 phút GPU · ~8,5 GB đĩa · gold E3 đọc một lượt (lần 7) · Q4 ghi sổ · không gọi GPT.

**Andy cần quyết:** duyệt chính README **v0.7** để chạy 029A → E. (Hoặc gửi lại GPT kiểm lần cuối — GPT đề nghị như vậy.)

## 9. Tờ trình cũ (v0.3 – v0.5) — giữ để truy vết; đã thay bởi §7 v0.6 (CONS-047 · QĐ 136–138)

### 9.1. Việc gì, vì sao
QĐ 119: máy phải **điền sẵn lớp**, người chỉ xác nhận / sửa. Hiện chưa biết **kỹ thuật nào gán lớp đúng nhất cho từng lớp** trên vết LineVue, và lớp nào đã đủ tin để điền sẵn (L2). EXP-029 so 4 kỹ thuật (+ 1 tuỳ chọn) trên **cùng crop box thước** (box gold — tách khâu tìm vết khỏi khâu gán lớp), theo từng lớp, có từ chối (`uncertain`) và độ phủ.

### 9.2. So sánh kỹ thuật (đã có gì, kỳ vọng gì)
| Mã | Kỹ thuật | Bằng chứng đã có (V0 — số trong hồ sơ) | Kỳ vọng / rủi ro |
|---|---|---|---|
| K1 | GPT M1 zero-shot, 3 lượt đa số | Hydro EXP-017: **0,579** (crushed 10 / 29 · bent 2 / 15) · LineVue T11: 44 / 82, **crushed 0 / 33** · gọi 3 lượt (RPT-019 §5): đổi tên 13 %, sai ổn định 27–35 %, không có điểm tin cậy | 3 lượt chỉ sửa phần "đổi tên", **không** sửa phần sai ổn định → crushed nhiều khả năng vẫn yếu |
| K2 | DINOv2-small k-NN (k = 5) trên 80 vết pilot | dự án trước ~0,70 trên tập khác (chỉ hướng) · model **đã có** `models/dinov2_small` | học từ chính ảnh LineVue → kỳ vọng hơn K1 ở crushed / long scratch; ít mẫu deposit / welded |
| K3 | RF-DETR đầu 4 lớp (13 thư mục model EXP-027 có sẵn) chạy trên crop | chưa đo lớp riêng | 0 USD, ~5 phút GPU |
| R7k | Hydro 7 lớp giữ đầu 7 lớp, train tiếp pilot | chưa thử | ~18 phút GPU |
| K4 | CLIP (tuỳ chọn) | — | để sau, chỉ khi K1–K3 không lớp nào đạt |

### 9.3. Thay đổi từ khi viết v0.3 — cần Andy quyết (quan trọng)
1. **Mâu thuẫn với FID-000 N6 (đã APPROVED, QĐ 120):** lớp có **< 30 vết** trên thước dùng để xét → L2 **INCONCLUSIVE, giữ L1**. Gold E3 chỉ có crushed 26 · long scratch 24 · deposit 7 · welded 3 → **cả 4 lớp dưới 30**. Chạy trên gold E3 một mình thì **không lớp nào được kết luận L2**, chỉ ra "ứng viên L2" — bảng mức §2 phải đọc theo N6.
2. **Cách gỡ (đề xuất):** thêm **lô Q4** (Andy vẽ mù, khoá `a5a13fa8…`: crushed 26 · long scratch 22 · deposit 7) làm **thước thứ 2** → gộp E3 + Q4: **crushed 52 · long scratch 46** (≥ 30 → xét L2 được) · deposit 14 · welded 3 (vẫn INCONCLUSIVE). Điều kiện: Q4 dùng làm **thước** (không vào train / mẫu K2) — đây chính là câu "Q4: thước hay train" Andy đang để mở. Q4 cùng lượt quay với pilot (`CUNG_VIDEO_KHAC_KHUNG` như E3).
3. **Số lần đọc gold E3:** sổ `so_doc_gold.jsonl` đã có **6** lần (2 lượt chấm EXP-027 + EXP-033 lovo + 3 lần vẽ hình minh hoạ EXP-033 `make_anh.py`) → EXP-029 là lần **thứ 7**, không phải "lần 2" như §2 / §7 ghi.
4. **Thước đã có code:** `class_metrics` (N5) · `muc_tu_dong` (N6) · `precision_ba_loai` (N2) trong `score.py` FID-000 v0.9, canary C29 / C32 / C37 xanh → EXP-029 chỉ cần code chạy kỹ thuật, không cần viết thước mới.
5. **DINOv2-small đã chép** (dùng cho EXP-032) → câu 3 §7 về chép DINOv2 không còn cần.

### 9.4. Chi phí · thời gian · rủi ro
- **Chi phí ước tính (V3):** GPT K1 trên E3 ~0,6–0,8 USD; nếu thêm Q4 (55 vết × 3 lượt) thêm khoảng tương đương → **tổng ~1,2–1,6 USD**. Hydro: dùng lại EXP-017 (0 USD). GPU ~30–50 phút. Andy: 0 phút (không phải chấm tay).
- **Rủi ro chính:** ít vết / lớp → KTC rộng; người vẽ thước = Andy (một người); Q4 + E3 cùng lượt quay với pilot (mẫu K2 / train R7k) → lạc quan hơn video mới. Ghi giới hạn, không chặn.
- **Không thay đổi:** QĐ 119 · L3 không quyết ở đây.

### 9.5. Andy cần quyết
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | Duyệt README để chạy (bản v0.4 sửa §2 theo 9.3: mức đọc theo N6, số lần đọc gold) | **Duyệt** |
| 2 | Thêm **Q4 làm thước thứ 2** cho gán lớp (Q4 → thước, không train) | **Có** — để xét L2 được cho crushed / long scratch ngay |
| 3 | Ngưỡng L2: P selective cận dưới KTC ≥ **0,60** và coverage ≥ **0,50** | **Giữ, `PROVISIONAL`** (N6) — chỉnh sau khi thấy phân bố lỗi |
| 4 | Chi GPT ~1,2–1,6 USD (K1 trên E3 + Q4, 3 lượt) — hoặc ~0,6–0,8 USD nếu chỉ E3 | **Có** |
| 5 | K4 CLIP (chép ~0,9 GB) | **Để sau** |

### 9.6. Sau khi duyệt
Code `gt.py` (k1 / k2 / k3 / r7k / cham) → thử khô 2 vết / kỹ thuật trên pilot → chạy → bảng lớp × kỹ thuật × thước + ma trận nhầm + đường độ đúng ↔ độ phủ + toàn chuỗi (U2 / Hydro 1) → README §4–6 + hình + Word → sổ cái → **cấu hình lớp cho FID-009** (lớp nào L2 / kiểm kỹ / để trống).

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.7 **APPROVED** | 2026-11-04 | **QĐ 139** (Andy "duyệt") — [nguồn](../../docs/records/source/20261104_andy_aln_qd139_duyet_exp029_v07.md) |
| v0.7 DRAFT | 2026-11-04 | Sửa 10 điểm GPT kiểm v0.6 (Andy "vì sao vẫn còn lỗi. chỉnh lại từng dòng trình file duyệt cuối cùng" + GPT.md): lineage + phạm vi grouped CV · K5 không thứ nguyên · luật INCONCLUSIVE · ngưỡng cờ ngoài fold lồng · tầng B 3 tầng, không xếp ngang · mốc theo fold · mẫu số theo lớp · cấu hình chọn trong fold · kiểm tự động · ngày 04/11 (CA-032). Chờ Andy duyệt chính README này |
| v0.6 DRAFT | 2026-11-04 (ghi nhầm 2026-11-05 — CA-032) | Viết lại §1–§7 theo **CONS-047** (tư vấn Claude · Copilot · GPT) + **QĐ 136** (luôn điền sẵn lớp → chọn engine + ngưỡng cờ) · **QĐ 137** (5 nhóm lượt quay, train lại K3 / R7k, 1 seed) · **QĐ 138** (giới hạn crushed): tầng A (DINOv2 kNN · linear probe · prototype · K5 hình học đối chứng) / tầng B (K3 · R7k) bảng riêng · cùng bộ học pilot, L01 ablation · accepted recall · E3 / Q4 riêng · chuỗi 029A → E. §9 cũ giữ để truy vết. Andy "ok". Chờ Andy duyệt chính README này |
| v0.5 DRAFT | 2026-11-04 | **QĐ 135** (Andy "tại sao không dùng dataset trước mà cứ chạy lại gpt?" → "ok"): K1 GPT M1 **không gọi lại** — dùng T11 pilot (44 / 82, crushed 0 / 33, precision long scratch ~0,58) + EXP-017 Hydro; chi GPT 0 USD; kết hợp / toàn chuỗi dùng K2 · K3 · R7k. Tờ trình §9 (chi 1,2–1,6 USD) **không còn hiệu lực** cho K1. Chờ Andy duyệt chính README này |
| v0.4 DRAFT | 2026-11-04 | Theo **QĐ 134** (Andy đồng ý nội dung §9.5 câu 2–5): thêm Q4 làm thước thứ 2 + cột E3 + Q4 gộp cho N6 · ngưỡng L2 PROVISIONAL · trần GPT 1,6 USD có căn cứ đo (CA-031) · mẫu K2 thêm lô L01 (train, QĐ 132) · toàn chuỗi Q4 = cấu hình khoá QĐ 125 (EXP-035) · gold đọc lần 7 · §7 thay bằng phần đã quyết. Chờ Andy duyệt chính README này |
| v0.3 + tờ trình | 2026-11-04 | Andy phiên 21 "viết trình kế hoạch các phần này" → thêm **§9 tờ trình duyệt**: so sánh kỹ thuật + bằng chứng · **mâu thuẫn FID-000 N6** (4 lớp gold E3 đều < 30 vết → L2 INCONCLUSIVE) + đề xuất thêm Q4 làm thước (crushed 52 · long scratch 46) · số lần đọc gold = lần 4 · thước đã có code v0.9 · DINOv2 đã chép · 5 câu quyết. §1–§7 chưa sửa — sửa thành v0.4 sau khi Andy trả lời |
| v0.3 | 2026-11-04 | Viết lại theo QĐ 119 / CONS-044 v1.1: mục tiêu máy điền sẵn lớp · thước 2 cột (gold E3 + Hydro 236 đơn vị) · mọi nhánh chấm trên crop box thước · R7k · K4 CLIP tuỳ chọn · toàn chuỗi · chỉ số FID-000 v0.7 N5 · **mức theo từng lớp** (L2 / Research / Chưa dùng) thay luật macro · bỏ G2 / Grounding DINO |
| v0.2 | 2026-11-04 | + G2 tên tự do · R7k · câu DINO |
| v0.1 | 2026-11-04 | DRAFT đầu |
