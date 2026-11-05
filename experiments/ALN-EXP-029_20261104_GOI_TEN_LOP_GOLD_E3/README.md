# ALN-EXP-029 — Chọn engine điền sẵn lớp cho Stage 1 (khâu B): phân loại crop (DINOv2 kNN · linear probe · prototype · hình học) và RF-DETR (đầu 4 lớp · Hydro 7) — chia theo lượt quay, thước E3 + Q4
ID: ALN-EXP-029 | Version: v1.0 | Status: DONE | Date: 2026-11-04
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

### 4.0 Chi tiết thực thi — chốt TRƯỚC khi mở E3 / Q4 (phiên 22, 04/11; README §2 không đổi)
Code: [gt.py](gt.py) (chuỗi) · [ta.py](ta.py) (tầng A, hàm thuần) · [tb.py](tb.py) (tầng B, hàm thuần) · test `tests/test_exp029.py` (17 test).
| Chỗ README chưa ghi rõ | Chốt (Claude, V3 — chọn trước khi đọc thước) |
|---|---|
| Crop tầng A | hệ số phóng **mỗi cạnh quanh tâm box**: s10 = × 1,10 · s50 = × 1,50; cạnh tối thiểu 32 px (như EXP-017); kẹp trong ảnh; co về 224 × 224 (như EXP-032, không giữ tỉ lệ) |
| Gộp patch | trung bình patch-token (lưới 16 × 16) có **tâm nằm trong box**; không patch nào → patch gần tâm box. CLS = báo phụ (`A*_cls`), luôn cờ |
| Tin cậy dùng cho ngưỡng cờ | A1 tỉ lệ phiếu k = 5 · A2 xác suất lớp · A3 margin cos top-1 − top-2 · K5 xác suất lớp · mốc: không có → luôn cờ |
| Chọn cỡ crop / ngưỡng | **riêng từng engine**, trong từng nhóm, trên OOF để-một-lượt-quay-ra của phần học; hoà crop → s10 |
| Đối chiếu miền Hydro | 236 đơn vị = `chon_don_vi` EXP-017 + fold `split_hydro_lock.json`; học fold khác, đoán fold giữ; cả 2 crop |
| Tầng B — crop quanh box thước | vuông cạnh max(512, 1,1 × cạnh dài box) quanh tâm box, dời vào trong ảnh; dự đoán ngưỡng 0,01 → NMS 0,5 (= EXP-021); box khớp = IoU ≥ 0,3 với box thước, lấy **điểm cao nhất**; không khớp → (iii) sai |
| Tầng B — checkpoint | `last.ckpt` (checkpoint cuối, như EXP-027); `checkpoint_*.ckpt` trung gian xoá, `.pth` giữ |
| Sổ đọc gold | ghi vào sổ chung `runs/ALN-EXP-027/so_doc_gold.jsonl` (lần 1–6 ở đó) → EXP-029 = lần 7. Đọc **một lượt** ở `--buoc cham` cho cả tầng A + B (README §3 dòng 102) — vì vậy **chấm E3 / Q4 dời sang sau 029C**; bước d / e chỉ đọc `du_doan_thuoc.json` (khoá sha) |

**Đính chính phát hiện khi code (V0):**
1. **Pilot học = 76 vết, không phải 80** (§2.1): nhãn khoá b3 có 82 vết, P17 / P19 chứa **6** vết → còn long scratch 35 · crushed 32 · deposit 8 · welded 1. Số 80 ở §2.1 sai từ lúc soạn (không đổi kế hoạch, chỉ đổi mẫu số).
2. **RF-DETR 1.8.3 trả `class_id` 0-based** theo `class_names` (category id COCO 1..N dồn về 0..N−1 — `rfdetr/detr.py` dòng 1944), và **id = số lớp là ô no-object** (dòng 2017). Kiểm tự động bắt được ở thử khô 029C (class_id 0, rồi 4 với K3 4 lớp). `last.ckpt` không lưu `class_names` → RF-DETR gắn tên COCO khi nạp; thứ tự lớp đối chiếu với `args.class_names` của `.pth` cùng lượt train (K3 = crushed · deposit · long scratch · welded strand; R7k = thứ tự Hydro 7, id crushed 2 · deposit 3 · long scratch 4 · welded 6). Box mang ô no-object bị bỏ. Có test.

### 4.1 029B — tầng A trên phần học (khoá `runs/ALN-EXP-029/khoa_tang_A.json` sha `2d49d84d…`, lượt `20261105t034917z-aabdf3`)
Macro-F1 OOF trên **phần học** (để-một-lượt-quay-ra, cỡ crop đã chọn) — dùng để chọn cấu hình, **không phải kết quả thước**:
| Bộ học | Nhóm | n học | A1 kNN | A2 linear probe | A3 prototype | K5 hình học |
|---|---|---|---|---|---|---|
| pilot | 0 | 68 | 0,366 s50 | 0,439 s50 · ngưỡng 0,393 | 0,465 s50 | 0,223 |
| pilot | 1 | 60 | 0,358 s50 | 0,429 s50 | 0,424 s50 | 0,204 |
| pilot | 2 | 54 | 0,328 s50 | 0,305 s50 | 0,314 s50 | 0,225 |
| pilot | 3 | 57 | 0,460 s50 · ngưỡng 0,8 | 0,524 s50 · ngưỡng 0,424 | 0,499 s50 · ngưỡng 0,064 | 0,291 |
| pilot | 4 | 72 | 0,376 s50 | 0,433 s50 · ngưỡng 0,399 | 0,456 s50 · ngưỡng 0,034 | 0,225 |
**Cấu hình triển khai (pilot):** A1 / A2 / A3 crop **s50** (5 / 5 nhóm) · ngưỡng cờ: **A2 0,424** (trung vị) · A1, A3, K5: trung vị = không đạt → **cờ mọi box**. Nhánh phụ pilot + L01: crop s50 (đa số) cả 3 engine; A2 ngưỡng 0,543; A1 / A3 / K5 cờ mọi box. Macro OOF thấp một phần vì welded có 1 vết (F1 = 0 kéo trung bình 4 lớp).

**Đối chiếu miền Hydro** ([hydro_tang_A.json](hydro_tang_A.json), 236 đơn vị, 7 lớp, chỉ mô tả): macro-F1 A1 0,638 / 0,648 · **A2 0,687 / 0,685** · A3 0,640 / 0,660 (s10 / s50) · K5 0,293 · mốc 0,073 — so GPT M1 zero-shot 0,579 (EXP-017).

### 4.2 029C — tầng B (lượt `20261105t035425z-b6391a`, COMPLETED)
10 model (K3 / R7k × 5 nhóm, seed 0, 15 epoch, `last.ckpt`): 334–440 s / model (~67 phút tổng), VRAM đỉnh 4,5–4,7 GB. Guard FID-013 qua mọi lần train.

**Kiểm ánh xạ class_id — đổi cách kiểm TRƯỚC khi mở thước (ghi 05/11 00:xx giờ Andy):** bản v1 (`train_info.kiem_class_id`) đếm **mọi** box dự đoán ngưỡng 0,01 khớp IoU ≥ 0,5 với nhãn ô train → bị pha loãng bởi box điểm thấp (DETR trả hàng trăm truy vấn) → 39–49 % "đúng lớp", dưới mức 50 % tự đặt trong `_kiem_truoc_cham` → chặn chấm. Bản v2 (`kiem_class_id_top1`, `runs/ALN-EXP-029/kiem_class_id_top1.json`): mỗi nhãn lấy box khớp **điểm cao nhất**, so ánh xạ đúng với ánh xạ **lệch ±1**:
| Model | Nhãn có box khớp (12 ô train) | Đúng — ánh xạ đúng | Đúng — lệch −1 / +1 |
|---|---|---|---|
| K3 k0–k4 | 50–54 | **23 · 40 · 12 · 16 · 21** (23–74 %) | 0 / 0 mọi model |
| R7k k0–k4 | 49–52 | **49 · 50 · 52 · 50 · 52** (96–100 %) | 0 / 0 mọi model |
→ **Ánh xạ đúng** cho cả 10 model (lệch ±1 luôn 0). Điều kiện chấm đổi thành "ánh xạ đúng > lệch ±1"; bỏ mức 50 % vì nó đo **độ khớp**, không đo ánh xạ. **Ghi nhận:** K3 (đầu 4 lớp mới, khởi tạo Hydro 1 lớp) chỉ khớp lớp 23–74 % **ngay trên ô train của chính nó** sau 15 epoch — đầu lớp học chưa tới; R7k (giữ đầu 7 lớp Hydro) khớp gần hết. Không đổi công thức train (README §2.3 chốt) — báo như kết quả.

**Thử khô bước chấm** (`--buoc cham --thu-kho`, 12 vết pilot giả làm thước, **không đọc gold E3 / Q4**): chạy trọn A1–A3 (+ CLS) · K5 · mốc · K3 · R7k · nhánh L01 · tổng hợp · luật quyết §2.5 — chỉ kiểm kỹ thuật, số không dùng. Lỗi bắt được: nhóm không có vết thước (chỉ ở thử khô) → bỏ qua nhóm rỗng.

### 4.3 Chấm E3 + Q4 (lượt `20261105t050318z-3212d2`; gold E3 đọc **lần 7**, một lượt cho tầng A + B — sổ `runs/ALN-EXP-027/so_doc_gold.jsonl`; Q4 ghi sổ) · bước e `20261105t050409z-513ce0`
Số vết thước: E3 60 (crushed 26 / 8 lượt / 5 nhóm · long scratch 24 / 7 / 5 · deposit 7 / 4 / 4 · welded 3 / 3 / 3) · Q4 55 (crushed 26 / 8 / 5 · long scratch 22 / 6 / 5 · deposit 7 / 5 / 3). Mọi số ngoài fold lượt quay; [ket_qua.json](ket_qua.json).

![macro-F1](figs/f1_macro_engine.png)
*Hình 1 — macro-F1 (4 lớp) theo engine, bộ học pilot; vạch = min–max 5 nhóm lượt quay. K3 / R7k = tầng B chỉ số (iii) "toàn bộ" (crop không có box khớp = sai).*

| Engine (bộ học pilot) | macro-F1 E3 | macro-F1 Q4 | độ đúng E3 / Q4 | macro 2 lớp (crushed + long scratch) E3 / Q4 | KTC lượt quay (mô tả) E3 / Q4 |
|---|---|---|---|---|---|
| **A1** DINOv2 kNN (s50) | **0,305** | 0,507 | 0,55 / 0,55 | 0,61 / 0,56 | 0,27–0,39 / 0,34–0,64 |
| A2 linear probe (s50) | 0,270 | 0,444 | 0,48 / 0,62 | 0,54 / 0,67 | 0,22–0,36 / 0,33–0,50 |
| A3 prototype (s50) | 0,267 | 0,433 | 0,47 / 0,60 | 0,53 / 0,65 | — |
| K3 RF-DETR 4 lớp (iii) | 0,138 | 0,345 | 0,35 / 0,45 | 0,28 / 0,41 | — |
| **R7k** RF-DETR Hydro 7 (iii) | 0,305 | **0,540** | 0,38 / 0,62 | 0,39 / 0,68 | 0,12–0,49 / 0,40–0,63 |
| K5 chỉ hình học box (đối chứng) | 0,272 | 0,308 | 0,27 / 0,33 | 0,29 / 0,39 | — |
| Đường cơ sở — luôn đoán lớp đông nhất (baseline, không phải "mold") | 0,204 | 0,166 | 0,43 / 0,25 | 0,41 / 0,25 | — |
CLS phụ ≈ patch-pool (± 0,05). Nhánh phụ **+ L01**: A1 0,26 / 0,34 · A2 0,27 / 0,49 — **không hơn** pilot riêng.

**Theo lớp (E3 / Q4, recall · precision):** A1 — crushed 0,73 · 0,54 / 0,54 · 0,56 · long scratch 0,58 · 0,61 / 0,64 · 0,52 · deposit 0 / 0,29 · welded 0 / — . R7k Q4 — crushed 0,69 · 0,62 · long scratch 0,68 · 0,75. **deposit và welded gần như không bao giờ đúng** (ít mẫu học: deposit 8, welded 1).

![nhầm](figs/f2_nham_engine_thang.png)
*Hình 2 — ma trận nhầm engine thắng (A1) trên E3 / Q4: nhầm chủ yếu giữa **crushed ↔ long scratch**; deposit / welded bị đổ về crushed.*

**029D — crushed ↔ long scratch** (nhãn crushed **chưa chỉnh theo QĐ 138**): A2 E3 crushed→long scratch 5 / 26 · **long scratch→crushed 11 / 24**; Q4 6 / 26 · 7 / 22. R7k E3 long scratch→crushed **16 / 24**. Trên E3, vết hẹp (< 15 px) long scratch bị gọi crushed 4 / 6.

**Cờ "kiểm kỹ"** (ngưỡng khoá từ phần học, chỉ A2 có ngưỡng đạt): A2 E3 cờ 58 % · 25 box không cờ đúng **0,52** (KTC 0,35–0,65) · có cờ 0,46; Q4 cờ 62 % · 21 không cờ đúng **0,67** (0,35–0,90) · có cờ 0,59 → cờ **tách kém** phần đúng / sai. Accepted recall A2: E3 crushed 6 / 26 · long scratch 7 / 24; Q4 6 / 26 · 8 / 22.

**Tầng B (i)–(ii):** K3 có box khớp 93 % / 95 % nhưng **nhiều box** 55 % / 84 %; lớp trên box khớp đúng 0,38 / 0,48. R7k khớp 83 % / 91 %, lớp đúng 0,46 / 0,68.

**Đối chiếu miền Hydro** (§4.1): A2 0,687 — cùng engine trên LineVue E3 chỉ 0,270 → khó ở **nhãn / miền LineVue**, không ở DINOv2.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 và Q4 cùng các lượt quay với pilot (khác cụm khung). Chia 5 nhóm lượt quay giảm rò theo video **trong** bộ dữ liệu này, nhưng không tạo bộ kiểm độc lập mới. Andy vẽ cả dữ liệu học lẫn thước. Nhãn crushed chưa chỉnh theo QĐ 138.

Hình phân tích thêm (mô tả, sau khi xem thước; [make_bao_cao.py](make_bao_cao.py)): [f3 cặp crushed ↔ long scratch](figs/f3_cap_crushed_long_scratch.png) · [f4 % box phải sửa lớp](figs/f4_thao_tac_sua_lop.png) · [f5 Hydro vs LineVue](figs/f5_mien_hydro_linevue.png) · [f6 ảnh Q4 bị đảo cặp](figs/f6_vi_du_q4.jpg).

**Báo cáo thử nghiệm (phân tích + hình + đề xuất Đ1–Đ8):** [BAO_CAO_THU_NGHIEM.md](BAO_CAO_THU_NGHIEM.md) · Word `ALN-EXP-029_BAO_CAO_THU_NGHIEM_v1.0.docx` · hình f3–f6: [make_bao_cao.py](make_bao_cao.py).

## 5. Kết luận
**Theo luật ghi trước §2.5: INCONCLUSIVE.** Cùng engine **A1** thắng cả E3 và Q4, nhưng chỉ hơn max(mốc, K5) **+0,033 trên E3** (cần ≥ 0,10) — trên Q4 thì +0,199. Tầng B không thay tầng A (R7k Q4 hơn A1 +0,033 < 0,10; E3 bằng nhau). → Theo §2.5, Stage 1 **không chọn engine theo số gộp**: dòng kế tiếp = **điền mốc lớp đông nhất + cờ "kiểm kỹ" mọi box**, ghi "chưa học được vết đủ tin".

Trả lời Q1–Q4:
- **Q1** (engine nào điền lớp đúng nhất): trên Q4 A1 / R7k (0,51 / 0,54); trên E3 không engine nào tách khỏi đối chứng hình học (K5 0,27). Không ổn định giữa 2 thước.
- **Q2** (ngưỡng cờ): chỉ A2 có ngưỡng đạt trong phần học; trên thước, phần không cờ đúng 0,52 / 0,67 — **không đạt mức 0,80** ghi trước.
- **Q3** (lượt quay chưa thấy): dao động giữa nhóm lớn (A1 E3 0,29–0,42; R7k E3 0,08–0,56) — kết quả **không giữ được** ổn định.
- **Q4** (học vết hay hình box): trên Q4 có học vết (A1 − K5 = +0,20); trên E3 **chưa** (+0,03).
- Lỗi chính = **crushed ↔ long scratch** (đúng chỗ QĐ 138 đã chỉ ra nhãn crushed LineVue phần lớn là vệt xước) + deposit / welded quá ít mẫu học.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Vì sao E3 khó hơn Q4 (V3, chưa tách được):** E3 có 3 welded + 7 deposit (lớp gần như luôn sai, kéo macro 4 lớp); E3 long scratch bị gọi crushed nhiều (11–16 / 24). Box Q4 vẽ dài hơn (EXP-032) → crop s50 chứa nhiều vết hơn. Nhãn crushed chưa chỉnh (QĐ 138) đụng cả học lẫn thước.
- **Đề xuất (chờ Andy, chưa vào kế hoạch):** (1) làm **ALN-176** (xem lại 139 box crushed) **trước** khi chạy lại gán lớp — tầng A chạy lại chỉ vài phút, không train (029B khoá + crop / ngưỡng chọn lại trên pilot mới), nhưng phải đọc gold E3 bản mới (lần 8+) → cần QĐ; (2) trong lúc chờ, Stage 1 theo luật: điền mốc + cờ mọi box, **hoặc** QĐ mới cho dùng **A1 / R7k tạm có cờ** dựa trên Q4 — Andy quyết, không tự đổi luật.
- Bài học: (a) kiểm ánh xạ class_id phải là **top-1 / nhãn so lệch ±1** (đếm mọi box ngưỡng 0,01 bị pha loãng — §4.2); (b) K3 (đầu 4 lớp mới) học lớp kém ngay trên ô train sau 15 epoch → khởi tạo giữ đầu Hydro 7 (R7k) tốt hơn hẳn; (c) DINOv2 rất tốt trên Hydro (0,69) nhưng kém trên LineVue → giới hạn là nhãn / miền, không phải đặc trưng; (d) thêm L01 (box sửa từ nháp) không giúp.
- Không (theo CONS-047): gọi lại GPT M1 (QĐ 135) · few-shot GPT (để đề xuất riêng) · stacking · CLIP (để sau) · đặc trưng bề rộng / sợi và nhám mép (chưa có `soi_px` / mask) · ngưỡng L2 0,75 (Copilot đọc nhầm cận dưới KTC).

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
| v1.0 **DONE** | 2026-11-05 | Chạy 029A → E (QĐ 139): 029B khoá tầng A `2d49d84d…` · 029C 10 model · kiểm class_id v2 (top-1, lệch ±1) · chấm E3 (gold lần 7) + Q4 · **§2.5 = INCONCLUSIVE** (A1 thắng cả 2 thước nhưng E3 chỉ +0,033 so đối chứng) · đính chính pilot 76 vết · §4–§6 |
| v0.7 **APPROVED** | 2026-11-04 | **QĐ 139** (Andy "duyệt") — [nguồn](../../docs/records/source/20261104_andy_aln_qd139_duyet_exp029_v07.md) |
| v0.7 DRAFT | 2026-11-04 | Sửa 10 điểm GPT kiểm v0.6 (Andy "vì sao vẫn còn lỗi. chỉnh lại từng dòng trình file duyệt cuối cùng" + GPT.md): lineage + phạm vi grouped CV · K5 không thứ nguyên · luật INCONCLUSIVE · ngưỡng cờ ngoài fold lồng · tầng B 3 tầng, không xếp ngang · mốc theo fold · mẫu số theo lớp · cấu hình chọn trong fold · kiểm tự động · ngày 04/11 (CA-032). Chờ Andy duyệt chính README này |
| v0.6 DRAFT | 2026-11-04 (ghi nhầm 2026-11-05 — CA-032) | Viết lại §1–§7 theo **CONS-047** (tư vấn Claude · Copilot · GPT) + **QĐ 136** (luôn điền sẵn lớp → chọn engine + ngưỡng cờ) · **QĐ 137** (5 nhóm lượt quay, train lại K3 / R7k, 1 seed) · **QĐ 138** (giới hạn crushed): tầng A (DINOv2 kNN · linear probe · prototype · K5 hình học đối chứng) / tầng B (K3 · R7k) bảng riêng · cùng bộ học pilot, L01 ablation · accepted recall · E3 / Q4 riêng · chuỗi 029A → E. §9 cũ giữ để truy vết. Andy "ok". Chờ Andy duyệt chính README này |
| v0.5 DRAFT | 2026-11-04 | **QĐ 135** (Andy "tại sao không dùng dataset trước mà cứ chạy lại gpt?" → "ok"): K1 GPT M1 **không gọi lại** — dùng T11 pilot (44 / 82, crushed 0 / 33, precision long scratch ~0,58) + EXP-017 Hydro; chi GPT 0 USD; kết hợp / toàn chuỗi dùng K2 · K3 · R7k. Tờ trình §9 (chi 1,2–1,6 USD) **không còn hiệu lực** cho K1. Chờ Andy duyệt chính README này |
| v0.4 DRAFT | 2026-11-04 | Theo **QĐ 134** (Andy đồng ý nội dung §9.5 câu 2–5): thêm Q4 làm thước thứ 2 + cột E3 + Q4 gộp cho N6 · ngưỡng L2 PROVISIONAL · trần GPT 1,6 USD có căn cứ đo (CA-031) · mẫu K2 thêm lô L01 (train, QĐ 132) · toàn chuỗi Q4 = cấu hình khoá QĐ 125 (EXP-035) · gold đọc lần 7 · §7 thay bằng phần đã quyết. Chờ Andy duyệt chính README này |
| v0.3 + tờ trình | 2026-11-04 | Andy phiên 21 "viết trình kế hoạch các phần này" → thêm **§9 tờ trình duyệt**: so sánh kỹ thuật + bằng chứng · **mâu thuẫn FID-000 N6** (4 lớp gold E3 đều < 30 vết → L2 INCONCLUSIVE) + đề xuất thêm Q4 làm thước (crushed 52 · long scratch 46) · số lần đọc gold = lần 4 · thước đã có code v0.9 · DINOv2 đã chép · 5 câu quyết. §1–§7 chưa sửa — sửa thành v0.4 sau khi Andy trả lời |
| v0.3 | 2026-11-04 | Viết lại theo QĐ 119 / CONS-044 v1.1: mục tiêu máy điền sẵn lớp · thước 2 cột (gold E3 + Hydro 236 đơn vị) · mọi nhánh chấm trên crop box thước · R7k · K4 CLIP tuỳ chọn · toàn chuỗi · chỉ số FID-000 v0.7 N5 · **mức theo từng lớp** (L2 / Research / Chưa dùng) thay luật macro · bỏ G2 / Grounding DINO |
| v0.2 | 2026-11-04 | + G2 tên tự do · R7k · câu DINO |
| v0.1 | 2026-11-04 | DRAFT đầu |
