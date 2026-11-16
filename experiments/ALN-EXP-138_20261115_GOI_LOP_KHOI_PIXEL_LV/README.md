# ALN-EXP-138 — Gọi lớp LineVue 3 lớp bằng KHỐI PIXEL máy tự gom trong box (pixel-region) ↔ đo cả box
ID: ALN-EXP-138 | Version: v1.2 | Status: DONE — KHỐI ↔ BOX NGANG (khối giúp ABRASION ở C2; không áp dụng SCRATCH) · máy hơn GPT ≈ +0,2 macro-F1 (EXPLORATORY) · README APPROVED — [QĐ 349](../../docs/records/source/20261115_andy_aln_qd349_duyet_exp138.md) (Andy Tin #1866 "ok") | Date: 2026-11-15
Truy vết: SRS-KT-005 · QĐ 319 / 324 (kiến trúc đi từ pixel, lớp gọi sau) · QĐ 92 (không nhãn LineVue v1.5) · QĐ 201 (máy Andy) · TASK v0.2 T32 (nhánh máy) | Bước pipeline: 9 · lưu đồ v1.6 ô 14 (đo pixel) → ô 17 (bộ gọi lớp)
Yêu cầu: Andy Tin #1860 *"ground truth của người sẽ bị sai không đồng nhất. đó là lý do phải dùng phương pháp pixel"* · #1863 *"nếu thử nghiệm trên pixel giống linvue thì kết quả sẽ cao hơn"* · #1864 *"tại sao không thử linvue pixel trên classes của linvue"* · #1865 *"thử lớp đang có"*
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) sheet 9 `exp118_cong_lop` (registry, kiểm sha) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (17 chỉ tiêu, công thức DT05 / DT06)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-138/` | Train: logistic trên đặc trưng đóng băng (không train detector) | Chi phí: **0 USD** · GPU RTX 2060

---

## 0. Vì sao
EXP-118 (LineVue — box do **máy** đặt: 219 GPT RPT-030 + 4 EXP-045 + 122 RF-DETR, **lớp Andy gán**, Andy Tin #1871) và EXP-137 (Hydro — box chuyên gia) đều đo **trên cả box**: đặc trưng là pixel, nhưng **vùng đo do người chọn** → box gồm cả nền lành + lỗi bên cạnh, và box lệch (máy đặt hoặc người đặt — Hydro C3:108_00 · C3:105_00, Andy Tin #1858 / #1859) làm máy đo sai chỗ. Trên LineVue, EXP-094 đã làm kiểu khác: **máy tự gom khối pixel lệch nền** quanh điểm Andy — nhưng chỉ cho DEPOSIT, chỉ đo dải thông số, **chưa gọi lớp**. Câu hỏi: đo trên **khối pixel máy tìm** thay cho cả box thì gọi lớp trên dữ liệu khách có cao hơn không.

## 1. Câu hỏi
- **Q1:** trên 345 box LineVue Andy xếp lớp (SCRATCH · DEPOSIT · ABRASION), gọi lớp bằng đặc trưng đo trên **khối pixel** cao hơn đo trên **cả box** bao nhiêu (macro-F1, theo lớp — nhất là ABRASION 0,49)?
- **Q2:** bao nhiêu box máy **không tìm được khối rõ** (EXP-094: 53 % điểm DEPOSIT "mờ")?

## 1a. Kết quả cũ đã tra (AIMS E0, QĐ 339)
| Đã có | Dùng thế nào |
|---|---|
| EXP-118 §13 (345 box, bỏ-1-video): logistic DINOv2 + đặc tính **trên box** macro-F1 **0,677** (scratch 0,85 · deposit 0,70 · abrasion 0,49) | mốc so — nhưng **chạy lại nhánh "box" bằng chính code EXP-138** để hai nhánh chỉ khác vùng đo |
| EXP-094 v0.4 `khao_sat_v04.ban_do()` — bản đồ pixel L* a* b* · tối / sáng · nhám · cạnh · coh · dải tối | dùng nguyên hàm để tìm khối + đo |
| EXP-095 `do_dac_trung.py` — mask dải cáp LineVue (`mask_sam`), nền 6 cửa sổ cùng khung, 17 chỉ tiêu z | dùng nguyên |
| GPT trên cùng box: A0_cũ RPT-030 (218 box) · EXP-134 v2 A / B (222 box) | so tham khảo |
| Gọi lớp bằng khối pixel trên LineVue | **chưa tìm thấy trong hồ sơ** → phần mới |

## 2. Dữ liệu
- **345 box** `exp118_cong_lop` (registry `configs/data_sources.yaml`, kiểm sha; nhãn Andy v5): LONG_SCRATCH 197 · DEPOSIT 85 · ABRASION 63 · 185 ảnh · 46 lượt quay. Loại 7 ảnh `loai_khoi_train` (cụm gold E3) khỏi phần học như registry ghi.
- Không dùng: gold E3 · Q4 · `inspection_09` / `_14` · nhãn LineVue v1.5 (QĐ 92).

## 3. Cách làm (khoá trước)
1. Mỗi ảnh: mask dải cáp + bản đồ pixel (`ban_do`, EXP-094) + nền 6 cửa sổ cùng khung (EXP-095).
2. **Khối pixel** trong box nới 0,5 sợi: pixel thuộc dải cáp có **ít nhất 1** bản đồ lệch nền cùng ảnh quá 2 MAD — tối (L* thấp) · sáng (L* cao) · nhám (|Laplace|) · cạnh (gradient). Gộp thành phần liên thông, bỏ thành phần < 0,02 sợi²; khối = hợp các thành phần còn lại. **Không có khối** → ghi `khong_khoi`, dùng lõi box (báo riêng).
3. Hai vùng đo, **cùng code, cùng 17 chỉ tiêu z + cỡ vùng theo sợi**:
   - **BOX** = lõi box co 15 % (như EXP-095 / 137).
   - **KHỐI** = khối pixel ở bước 2.
   DINOv2-small: BOX = ô cắt quanh box (như EXP-118); KHỐI = ô cắt quanh khung bao của khối, nới 0,5 sợi.
4. Bộ gọi lớp (logistic cân lớp, C = 1, chuẩn hoá trong phần học), mỗi vùng 3 bộ: **C1** DINOv2 · **C2** 17 chỉ tiêu · **C3** cả hai. Chia **bỏ-1-video** (như EXP-118).

## 4. Đánh giá · tiêu chí (ghi trước)
- Theo lớp: recall · precision · F1 · ma trận nhầm · macro-F1 · KTC 95 % bootstrap theo video (2.000 lần, seed 20261115) · chênh KHỐI − BOX ghép cặp cùng box.
- % box `khong_khoi` theo lớp; số chính tính trên **mọi box** (box không khối dùng lõi box).
| Kết luận | Điều kiện |
|---|---|
| **PIXEL-REGION TỐT HƠN** | C3 KHỐI − C3 BOX ≥ +0,05 macro-F1 **và** cận dưới KTC > 0 |
| NGANG | chênh trong ±0,05 hoặc KTC chứa 0 → giữ đo box (rẻ hơn), ghi lớp nào khối giúp |
| KÉM HƠN | chênh ≤ −0,05 |
| Lớp X không áp dụng khối | `khong_khoi` > 30 % box của lớp X |
- So thêm (mô tả, không quyết định): GPT A0_cũ / EXP-134 trên cùng box · EXP-118 §13 (0,677).
- Kết luận gắn **EXPLORATORY** (1 khách, nhãn 1 người, 3 lớp).

## 5. Đầu ra
**Kết luận (§10): KHÔNG ĐẠT "pixel-region tốt hơn" — NGANG** (C3 KHỐI − BOX -0.014). EXPLORATORY.
`runs/ALN-EXP-138/` (khối từng box · đặc trưng · dự đoán) · `ket_qua.json` · hình: recall theo lớp BOX ↔ KHỐI ↔ GPT · ma trận nhầm · **tấm khối** (vẽ khối máy tìm lên 30 box, 10 / lớp, để Andy đối chiếu mắt) · báo cáo Word · sổ cái · DATASET_TABLE sheet 11.

## 6. Rủi ro
- Ngưỡng 2 MAD cố định cho mọi lớp — có thể bắt nhầm vân sợi / phản xạ thành khối (ghi tỉ lệ khối / box); không chỉnh sau khi xem kết quả.
- DEPOSIT nhạt / mảng lớn làm nền tối theo (EXP-094) → nhiều `khong_khoi`.
- `inspection_29` chiếm nhiều box SCRATCH → báo riêng fold `_29`.

## 7. Thứ tự
Andy duyệt README → script `goi_lop_khoi.py` (registry, kiểm sha) → tấm khối 30 box **trước** khi chấm (Andy xem nhanh khối có đúng chỗ không) → C1 / C2 / C3 × BOX / KHỐI → báo cáo Word cùng lượt.

## 8. Đã chạy (bước "tấm khối trước khi chấm", §7) — DỪNG CHẤM, chờ Andy
![tấm khối 30 box](figs/tam_khoi_30_box.jpg)
*Đỏ = khối pixel máy gom (§3.2: lệch nền > 2 MAD ở L* / nhám / cạnh). Khung cam = box (máy đặt: GPT RPT-030 / RF-DETR; lớp Andy gán).*
1. **Khối KHÔNG đúng chỗ ở phần lớn box:** máy bắt cả **khe tối bình thường giữa các sợi** và mép sợi sáng (đều lệch > 2 MAD so vành nền) → khối = vân cáp, không phải vết. Cách §3.2 thô, chưa trừ cấu trúc sợi.
2. **Đã có cách đúng trong hồ sơ, Claude bỏ sót khi viết README:** EXP-065 `nen_theo_soi_v3.py` — nền **theo vị trí ngang trên sợi**, che khe thường, z = lệch ÷ độ nhám MAD (ALN-223, Andy duyệt mắt: *"máy bắt đúng"*). Cần mask dải cáp; ảnh chưa có mask → chạy SAM 3 trên GPU máy (0 USD).
3. **Lỗi registry `exp118_cong_lop` (phát hiện khi chạy):** 122 / 185 ảnh (box vòng 1–3) ghi tên ảnh GỐC nhưng **sha + toạ độ box là của ẢNH CẮT** `Andy1011/KHAO_SAT_DAC_TINH/…/anh_cat/` (122 / 122 khớp sha ảnh cắt). Ảnh cắt nằm trong **`Andy1011/` — thư mục đang chờ xoá** → xoá thì mất 122 box. Script tạm đọc ảnh cắt (kiểm sha).
→ Đề xuất v1.1 (chờ Andy): khối = vết của `nen_theo_soi_v3` (+ chạy SAM 3 mask cho ảnh thiếu, GPU, 0 USD) → vẽ lại tấm khối → Andy xem → mới chấm.

## 9. v1.1 — Andy Tin #1869 "a": khối = vết `nen_theo_soi_v3`
- **Đổi duy nhất §3.2:** khối = các vết |z| ≥ K, dài ≥ MIN_DAI của EXP-065 `nen_theo_soi_v3.do()` (nền theo vị trí ngang trên sợi, che khe thường) trong box. Mọi phần khác giữ §3 (17 chỉ tiêu vùng − vành · DINOv2 · logistic · bỏ-1-video · tiêu chí §4).
- Mask dải cáp: 63 ảnh gốc đã có (kho EXP-065) + **122 ảnh cắt chạy Qwen3-VL 2B + SAM 3** bằng `dai_cap_065.chay` ([mask_anh_cat.py](mask_anh_cat.py), GPU, 0 USD). Mask mới dùng cho **cả BOX và KHỐI** (cùng điều kiện).
- Thứ tự (sửa theo Andy Tin #1870): mask → tìm khối v3 → **Claude tự kiểm** tấm khối (khối có bắt khe sợi thường không) → máy chấm (so nhãn Andy có sẵn) → báo cáo. **Bỏ bước "Andy xem"** — đo pixel là việc máy, Andy không phải duyệt hình.

## 10. Kết quả v1.1 (16/11 · lượt `20261116t050110z-3343e6` · 0 USD · không gọi GPT) — [báo cáo](BAO_CAO_THU_NGHIEM.md)
![tấm khối v1.1](figs/tam_khoi_30_box.jpg)
*Claude tự kiểm tấm khối v1.1: khối nằm trên vết (vạch xước, mảng mài mòn) — không còn tô khe sợi như v1.0.*
![máy ↔ GPT](figs/H1_may_vs_gpt.png)
![BOX ↔ KHỐI](figs/H2_box_vs_khoi.png)

**10.1 KHỐI ↔ BOX (343 box, bỏ-1-video):**
| Bộ | BOX macro-F1 [KTC] | KHỐI macro-F1 [KTC] | ABRASION BOX → KHỐI |
|---|---|---|---|
| C1 | 0.669 [0.58, 0.709] | 0.666 [0.593, 0.714] | 0.508 → 0.524 |
| C2 | 0.699 [0.625, 0.736] | 0.692 [0.623, 0.734] | 0.587 → 0.651 |
| C3 | 0.696 [0.615, 0.753] | 0.682 [0.597, 0.742] | 0.524 → 0.571 |
- C3 KHỐI − C3 BOX = **-0.014** KTC [-0.09, 0.051] → **NGANG (EXPLORATORY)** (tiêu chí §4).
- Không tìm được khối: SCRATCH 83 / 197 (**42 % > 30 % → khối KHÔNG ÁP DỤNG cho SCRATCH**: vạch mảnh dưới ngưỡng dài / nằm trong khe) · DEPOSIT 12 / 83 · ABRASION 9 / 63.
- Khối **giúp ABRASION** khi chỉ dùng 17 chỉ tiêu (C2: 0.587 → 0.651) — lớp trước đây yếu nhất (EXP-118 0,52).

**10.2 Máy ↔ GPT trên 216 box chung (Andy Tin #1874; box GPT tìm, lớp Andy gán; GPT không gọi lại):**
| Nguồn | macro-F1 [KTC video] | SCRATCH | DEPOSIT | ABRASION |
|---|---|---|---|---|
| Máy C2 BOX | 0.687 [0.616, 0.769] | 0.87 | 0.652 | 0.667 |
| Máy C2 KHỐI | 0.673 [0.589, 0.756] | 0.817 | 0.652 | 0.75 |
| Máy C3 BOX | 0.643 [0.51, 0.793] | 0.888 | 0.739 | 0.375 |
| GPT tên tự do (A0_cũ) | 0.47 [0.347, 0.543] | 0.923 | 0.043 | 0.458 |
| GPT lớp đóng + Feature Card (EXP-134 B) | 0.462 [0.33, 0.634] | 0.361 | 0.217 | 0.625 |
- **Máy (không GPT) hơn GPT ≈ +0,2 macro-F1** trên cùng box; KTC máy C2 và GPT không chồng. GPT chỉ hơn ở SCRATCH (tên tự do 0,92). DEPOSIT: máy 0,65–0,74 ↔ GPT ≤ 0,22.
- Kết luận gắn **EXPLORATORY** (1 khách, nhãn 1 người, 3 lớp; DEPOSIT / ABRASION ~ 24 box trong tập chung).
- Nguồn box: 219 box gốc do GPT tìm ở các lượt LVL cũ (RPT-026) — Andy chưa trả lời có dùng tiếp phần này không (Tin #1872); 122 box vòng 1–3 (RF-DETR) không có kết quả GPT nên không vào §10.2.

## 6. Đánh giá, bài học (kết quả §10)
1. Khối pixel v3 tìm **đúng chỗ vết** (tự kiểm tấm khối) nhưng gọi lớp **không cao hơn** đo cả box — box GPT / RF đã khá sát vết; đặc trưng (vùng − vành) ít đổi.
2. Khối có ích cho **ABRASION** (mảng sáng, box rộng) khi dùng chỉ tiêu đo; **không dùng cho SCRATCH mảnh** (42 % box không ra khối).
3. Trên dữ liệu khách, **máy không GPT hơn GPT ≈ +0,2 macro-F1** cùng box — khớp EXP-137 (Hydro). GPT giữ cho SCRATCH.
4. Bài học quy trình: v1.0 Claude viết bộ tìm khối mới thay vì dùng `nen_theo_soi_v3` đã có (Andy đã duyệt mắt) → mất 1 lượt; trước khi viết thuật toán đo phải tra kết quả cũ (QĐ 339).

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| **v1.2 DONE** | 2026-11-16 | §10 kết quả: KHỐI ↔ BOX ngang · ABRASION C2 tăng · máy ↔ GPT 216 box 0,69 vs 0,47 |
| v1.1 | 2026-11-15 | Andy Tin #1869 "a": khối = vết nen_theo_soi_v3 · mask SAM 3 cho 122 ảnh cắt |
| v1.0 APPROVED | 2026-11-15 | QĐ 349 · §8 tấm khối: khối bắt khe sợi thường → dừng chấm · lỗi registry 122 ảnh cắt Andy1011 |
| v0.1 DRAFT | 2026-11-15 | Tạo (Andy Tin #1865 "thử lớp đang có") — 345 box LineVue · khối pixel ↔ box · 0 USD |
