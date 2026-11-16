# ALN-EXP-134 — GPT zero-shot gọi tên 7 box nháp B ở Stage 1 (kiến trúc pilot): có / không kèm số đo đặc tính — trùng Andy bao nhiêu
ID: ALN-EXP-134 | Version: v1.2 | Status: DONE — TÍN HIỆU Feature Card +0,08 macro-F1 (KTC [0,001–0,211]) · GPT A / B đều yếu, gọi NON_DEFECT 47–57 % lỗi thật (EXPLORATORY, §11) · README v1.1 APPROVED §10 (r4) Andy Tin #1818 "duyệt chạy cho đủ chạy mới luôn, kết quả thử nghiệm trước dùng tham khảo" (QĐ 346): chạy MỚI cả A (prompt v2, ảnh sạch) và B (+ Feature Card v2 LOVO) trên 222 box · A0_cũ chỉ tham khảo · trần 5 USD (v1.0: Tin #1737, QĐ 335) | Date: 2026-11-15
Truy vết: SRS-KT-005, SRS-S1-005 · [QĐ 333](../../docs/records/source/20261115_andy_aln_qd333_gpt_don_gian_truoc.md) (GPT đơn giản trước) · [QĐ 334](../../docs/records/source/20261115_andy_aln_qd334_kien_truc_pilot.md) (kiến trúc vận hành pilot) · FID-026 v0.3 lõi T28a + T28c · TASK v0.2 **T32 / T28c** (§6b bước 1b) | Bước pipeline: 9 (Stage 1)
Hai bảng (QĐ 336 / 337): **dữ liệu** = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` bộ nhãn `pilot_t11` · `q4_exp032` (kiểm sha) · **đặc tả** = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) sheet A (class card) · sheet C / E (Feature Card — v1.1: theo `feature_id`)
Owner: Andy Phan | Author: Claude | Dự án: AutoLine | Phần nặng: `runs/ALN-EXP-134/` | Train: KHÔNG | Chi phí: **USD (GPT)** — ước ≤ 3 USD, **trần 5 USD** (§6)

---

## 0. Vì sao
Kiến trúc pilot (QĐ 334): `RF-DETR (nháp B) → Feature Engine → Technical Spec → GPT + class card → Andy review → …`. Trước khi xây Decision Policy / Candidate Store (QĐ 333 hoãn), phải đo **GPT có giúp người gán lớp ở Stage 1 không**. Số cũ: T11 — GPT gọi tên trên **box của Andy** trùng Andy **54 %**, crushed 0 / 33 (class card cũ, 7 lớp Hydro, không số đo). Lần này khác 3 điều: box = **nháp B** (box máy thật ở Stage 1) · class card **cây lớp v1.1** · nhánh **có số đo đặc tính**.

## 1. Câu hỏi
**Q1 (chính):** trên box nháp B trúng vết Andy, GPT gọi đúng lớp Andy bao nhiêu % — **theo lớp**?
**Q2:** đưa **số đo đặc tính + đặc tả** của từng box vào (A1) có tăng độ đúng so với chỉ ảnh + class card (A0) không?
**Q3:** trên box nháp B **không** trúng vết Andy (box rác), GPT có nhận ra "không phải lỗi" (`NON_DEFECT`) không — gợi ý cho người ẩn box nhanh (không tự xoá, QĐ 311 / 316)?

## 2. Dữ liệu (khoá ở Bước 0)
- **Pilot T11** 23 ảnh / 76 vết (nhãn Andy có lớp — dùng được, QĐ 92) + **Q4** 30 ảnh / 55 vết (Andy vẽ mù) — như EXP-119. **Không** E3 · `_09` · `_14` (QĐ 327 / 328).
- **Box hỏi:** nháp B hiện hành (QĐ 311: RF `p23_hydro1` + lọc trùng IoU + **7 box hiện / ảnh**) — dự đoán RF **ngoài fold** đã lưu (pilot OOF seed 0 · Q4 seed 0), dựng đúng như EXP-119 nhánh B. ≤ 53 × 7 = 371 box.
- **Lớp tham chiếu — ghép 1–1 (GPT rà, P0):** mỗi ảnh ghép box nháp B ↔ vết Andy **1–1, tối đa số cặp** (Hungarian trên IoU, chỉ nhận cặp **IoU ≥ 0,3**, QĐ 161) — không box máy nào ghép 2 vết, không vết nào ghép 2 box. 3 nhóm, giữ lineage `box_nhap_id ↔ vet_andy_id` từng dòng:
  - **MATCHED** → lớp Andy (đổi sang cây lớp v1.1 qua `source_class_mapping`) → Q1 / Q2.
  - **UNMATCHED_PROPOSAL** (box máy không ghép) → box rác → **chỉ nhóm này** vào Q3.
  - **UNMATCHED_GT** (vết Andy không có box máy) = RF bỏ sót — **không** phải box rác, không vào Q1–Q3, chỉ báo số.
- **Tách T11 / Q4 (GPT rà, P1):** báo **riêng** từng tập. Q1 / Q2 chỉ trên box MATCHED có lớp Andy đủ điều kiện (T11 chính; Q4 chỉ khi Bước 0 xác nhận có lớp); Q3 tách theo tập. **Không** dùng Q3 trên Q4 bù thiếu mẫu dương của Q1 / Q2.
- **Giới hạn biết trước:** nhãn pilot / Q4 vẽ theo **7 lớp Hydro cũ** (không có ABRASION) → ABRASION không chấm được ở EXP này (ghi INCONCLUSIVE theo lớp); lớp hiếm < 15 box → INCONCLUSIVE theo lớp (QĐ 327 mục 9).

## 3. Cách làm (khoá trước khi chạy)
- **Một request / ảnh** qua lõi T28a (`vlm_gateway.Cong`: tên khoá cây lớp v1.1 · gọi lại 2 lần → UNCERTAIN + `schema_fail` · log · trần USD) + **T28c** adapter OpenAI.
- **Model:** model GPT có thị giác đã dùng ở T11 (`scripts/t11_m1.py` → cấu hình `api.model`) — ghi `model_id` + phiên bản vào `configs/vlm_gateway.yaml` lúc chạy; nhiệt độ 0; 1 lượt.
- **Ảnh gửi:** ảnh gốc + 7 box vẽ viền **đánh số 1–7** (màu cố định) + 7 ô cắt phóng to (vành 0,5 sợi).
- **Đầu ra (schema cố định):** mỗi box `{candidate_id, lop ∈ cây lớp v1.1 (8 lớp) + OTHER + NON_DEFECT + UNCERTAIN, do_tin 0–1, ly_do ≤ 200 ký tự}` — không vẽ lại box. `NON_DEFECT` thêm vào enum **chỉ cho EXP này** (gợi ý, không tự xoá).
- **A0:** ảnh + box đánh số + **class card** (định nghĩa cây lớp v1.1 + REF-018 V3 Phần A định nghĩa âm).
- **A1:** A0 + **Feature Card từng box**: số đo đặc tính đã có (EXP-118 `dac_tinh`: rộng / dài theo sợi · B2 · S · vết tối / sáng · tương phản; chuẩn hoá theo bề rộng sợi `soi_px.json`) + câu đặc tả tương ứng REF-018 V3 (trạng thái hiện tại theo Sổ đặc tính: CANDIDATE / MEASURED — ghi rõ trong card, **không** gọi là chuẩn).
- **Feature Card ghi trạng thái ngay cạnh từng số** (vd `rộng 0,27 sợi [CANDIDATE]` — tên trạng thái 7 bậc của sổ, QĐ 337) + một câu "số đo mô tả, chưa là ngưỡng đã chứng minh" — GPT không được hiểu là đặc tính có thẩm quyền (≥ THRESHOLD_VALIDATED) (GPT rà, P1).
- **Khoá trước khi gọi (GPT rà, P1):** `model_id` + phiên bản · prompt A0 / A1 + class card (sha) · ảnh đầu vào + `box_id` + **thứ tự box** · Feature Card từng box + trạng thái · cấu hình sinh + schema · thời điểm chạy; lưu **request / response thô + lỗi schema**. A0 và A1 chạy trên **cùng** 53 ảnh, cùng box.
- A0 / A1 = **hai điều kiện của cùng một model**, không phải hai nguồn xác nhận độc lập — McNemar chỉ là so ghép cặp.

## 4. Đánh giá · tiêu chí (ghi trước — Andy duyệt)
| Số | Cách tính |
|---|---|
| **Độ đúng lớp** (Q1) | trên box trúng vết Andy: % GPT = lớp Andy, **theo lớp** + tổng, KTC 95 % Wilson; UNCERTAIN tính là chưa đúng (báo riêng tỉ lệ) |
| **A1 − A0** (Q2) | chênh độ đúng trên cùng box, McNemar cặp |
| **NON_DEFECT** (Q3) | **báo nhầm trên box trúng vết (MATCHED → GPT nói NON_DEFECT) — số chính, báo trước** (nguy hiểm hơn) · bắt đúng trên box rác (UNMATCHED_PROPOSAL) — không dùng số này che số báo nhầm |
| **Thao tác ước tính** | số box người vẫn phải chọn / sửa lớp = box sai + UNCERTAIN (so với 100 % khi không có GPT) — **ước tính**, giây thật đo ở T20 EXP-112 |
| Chi phí | USD / ảnh · giây / ảnh · `schema_fail` |

**Tiêu chí (khoá trước):**
- **Lớp X ĐẠT** khi n ≥ 15, độ đúng ≥ 0,80 **và** cận dưới Wilson ≥ 0,65 → đề xuất QĐ cho lớp X lên gợi ý mạnh / PREFILL thử ở T20.
- **EXP ĐẠT** khi ≥ 1 lớp ĐẠT **hoặc** độ đúng tổng ≥ 0,70 → sang **T20 EXP-112** (A/B công người).
- **Số đo có ích** khi A1 − A0 ≥ +0,10 và McNemar p < 0,05 → sang **T04 FID-024** (Feature Engine) + EXP-110.
- **KHÔNG ĐẠT** → Stage 1 giữ nháp B + người chọn lớp; GPT chỉ còn thử Discovery (EXP-133) (QĐ 334).
- NON_DEFECT: báo số, chưa đặt cổng (thông tin cho T20); chỉ là **gợi ý cho Andy ẩn box sau khi xác nhận**, không phải lệnh xoá.
- **Cách diễn giải (GPT rà):** mọi ngưỡng trên là **sàng lọc pilot**, không phải chứng nhận vận hành; "lớp ĐẠT" chỉ cho phép đề xuất thí nghiệm công người T20, không tuyên bố lớp đạt production. Thao tác ước tính không thay giờ người thật (T20).

## 5. Đầu ra
**Kết luận (§11, v1.1): KHÔNG ĐẠT làm bộ gọi lớp chính** (A 0,362 · B 0,446 macro-F1) — Feature Card có tín hiệu (+0,084). EXPLORATORY.
`runs/ALN-EXP-134/` (request / response thô · log · ảnh đánh số) · trong git: `ket_qua.json` · bảng theo lớp A0 / A1 · 6 hình ví dụ (đúng / sai / NON_DEFECT) · README §5 kết quả + §6 đánh giá · sổ cái · cập nhật RPT-046 (QĐ 330).

## 6. Chi phí · rủi ro
- **Chi phí:** 53 ảnh × 2 nhánh = 106 request (+ gọi lại khi sai schema). Ước ≤ 3 USD theo bảng giá trong cấu hình T11; **trần 5 USD** cài vào 
gan_sach_usd_lo` — chạm trần thì máy dừng (T28a T6). Con số ước chính xác tính lại từ token thật của 2 ảnh đầu, báo Andy trước khi chạy hết.
- Gửi ảnh LineVue lên GPT: đã dùng ở T11 / E1 (QĐ 89: GPT dùng được trên mọi bộ).
- **Quyền tiêu tiền:** GPT rà nói EXP bị chặn bởi QĐ 201 — **không đúng hiện hành**: [QĐ 318](../../docs/records/source/20261114_andy_aln_qd318_gpt_truoc_mat_kien_truc_doi_model.md) mục 1 ghi *"QĐ 201 … không còn áp cho phần VLM"*; tiêu tiền vẫn hỏi Andy → README này xin **Andy duyệt riêng số USD**. Chưa duyệt USD = chỉ làm Bước 0 + adapter giả + pipeline offline (0 USD).
- Pilot đã dùng train RF + chọn luật → **không** ảnh hưởng GPT (GPT không học), nhưng box nháp B trên pilot lấy **OOF** để không lạc quan.
- Nhãn tham chiếu theo chuẩn Hydro cũ → độ đúng có thể thấp do **khác định nghĩa**, không chỉ do GPT; báo kèm ma trận nhầm.
- n nhỏ (53 ảnh) → kết quả là **tín hiệu**, không phải chứng nhận.

## 7. Thứ tự
Bước 0 dựng tập (0 USD): nháp B + ghép Andy + đếm n theo lớp → báo Andy nếu lớp chính < 15 · code T28c adapter + prompt (0 USD, test với adapter giả) → chạy 2 ảnh đo token → báo USD ước → chạy đủ A0 / A1 → chấm → báo cáo.

## 8. Đã chạy (V0)
**Bước 0** ([buoc0.py](buoc0.py) → [bo_hoi.json](bo_hoi.json), 0 USD): nháp B = cấu hình "B" EXP-119 (không gate · top-7 · không gộp), pilot OOF seed 0 · Q4 seed 0; ghép 1–1 Hungarian IoU ≥ 0,3. **Nhãn đọc từ registry** `configs/data_sources.yaml` `bo_nhan` (= DATASET_TABLE sheet 9, kiểm sha, bản khoá QĐ 138) — **CA-052**: lượt đầu đọc nhãn cũ trước QĐ 138 qua loader EXP cũ (sai lớp CRUSHED), đã chạy lại.
| Tập | Ảnh | Box nháp B | MATCHED (theo lớp, nhãn QĐ 138) | UNMATCHED_PROPOSAL | UNMATCHED_GT |
|---|---|---|---|---|---|
| Pilot | 23 | 155 | 43 (LONG_SCRATCH 32 · CRUSHED 7 · DEPOSIT 3 · WELDED 1) | 112 | 33 |
| Q4 | 30 | 202 | 24 (LONG_SCRATCH 21 · DEPOSIT 3) | 178 | 31 |
→ Lớp chấm được (n ≥ 15): **chỉ LONG_SCRATCH** (pilot 32 · Q4 21); CRUSHED / DEPOSIT / WELDED / lớp khác = INCONCLUSIVE.
**Lệch so README §3 (ghi thật):** Feature Card A1 **không** dùng `dac_tinh` EXP-118 (cần bản đồ pixel tính sẵn, chỉ có cho ảnh EXP-072) → bộ đo nhỏ tự chứa trong [chay.py](chay.py) `dac_tinh()`: rộng / dài theo sợi · dài/rộng · sáng so nền (SD) · cạnh / nền · góc vân so trục cáp — cùng ý nghĩa, đều gắn trạng thái sổ `[CANDIDATE — chưa có feature_id trong Sổ đặc tính]`.
**Lượt thử** (`chay.py --thu`, 2 ảnh pilot × A0 / A1, model `gpt-6.1-sol` như T11): 4 request · 0 `schema_fail` · token vào 13.532 / ra 4.501 · **0,072 USD** → **ước 106 request ≈ 1,9 USD** (< trần 5). Khoá `runs/ALN-EXP-134/khoa.json` (sha cấu hình · prompt A0 / A1 · bộ hỏi) — `--het` từ chối nếu đổi. **Chờ Andy "chạy hết"** (README §6).

## 9. Ghi cho phiên mới — làm tiếp EXP-134 (Andy Tin #1756 / #1759: "không cần thử nghiệm lại")

### 9a. Vì sao đặc tính kỹ thuật chưa được đưa vào
| Phần | Đã làm (V0, lượt thử) | Lẽ ra theo Sổ đặc tính REF-018 V3 | Thiếu |
|---|---|---|---|
| Class card | lấy sheet A (định nghĩa lớp) | sheet A **+ `dinh_nghia_am`** (cái gì *không* phải lớp này) | định nghĩa âm |
| Feature Card A1 | 6 số đo Claude tự viết trong `chay.py dac_tinh()`: rộng / dài theo sợi · dài/rộng box · sáng so vành · cạnh / vành · góc so **trục cáp** | đặc tính theo `feature_id` + trạng thái sheet C, đo bằng công thức sheet E: nền `z6_nen_box` · chuẩn hoá `z_mad_video` · trục từ mask PCA · `LONG_SCRATCH.goc_truc` so **hướng sợi** | **0 / 6 số có `feature_id`**; công thức + vùng đo khác sổ |
**Nguyên nhân:** hàm `dac_tinh` của EXP-118 cần bản đồ pixel tính sẵn, chỉ có cho ảnh EXP-072 → Claude viết bộ đo tạm thay vì đo theo họ công thức sheet E. Lệch này đã ghi ở §8 nhưng chưa sửa.
**Phải làm (README v1.1, trình Andy duyệt — QĐ 109):** (1) class card thêm `dinh_nghia_am`; (2) Feature Card đo bằng script theo công thức sổ (sheet E, vd `scripts/do_lop_day_du.py` — kiểm trước khi dùng) cho **7 đặc tính MEASURED của LONG_SCRATCH** + CANDIDATE của CRUSHED / DEPOSIT; mỗi số ghi `feature_id` + trạng thái + quyền dùng; (3) kiểm script chạy được trên box nháp B trước khi khoá lại `khoa.json`.

### 9b. Dataset đã kiểm kết quả thử nghiệm trước thế nào — KHÔNG cần thử nghiệm lại
- **EXP-119 / EXP-120** (nền QĐ 311 nháp B) đọc nhãn 
han_thay_the` qua loader EXP cũ (CA-052). Đã đối chiếu **hình học box** với bản khoá QĐ 138 trong registry (`configs/data_sources.yaml` = DATASET_TABLE sheet 9): **pilot 25 / 25 ảnh · Q4 30 / 30 ảnh giống hệt** → số R / số thao tác (không phụ thuộc lớp) **đúng, giữ nguyên**.
- Chỉ số **theo lớp** bị ảnh hưởng (loader cũ gán sai lớp CRUSHED) → EXP-134 Bước 0 **đã chạy lại qua registry** (bảng §8: pilot LONG_SCRATCH 32 · CRUSHED 7 · DEPOSIT 3 · WELDED 1; Q4 LONG_SCRATCH 21 · DEPOSIT 3).
- Bộ nhãn **EXP-118** nay có trong registry; 7 ảnh cùng cụm gold E3 → `loai_khoi_train` → số EXP-118 = số DEV, **không chạy lại**.

### 9c. ~~Thứ tự sau v1.1: lượt thử 2 ảnh → "chạy hết" ≈ 2 USD~~ — **SAI HƯỚNG (Andy Tin #1760): dữ liệu sẵn có đã trả lời, không tiêu tiền**
Andy: *"kiểm tra lại đề xuất hệ thống vì sao cứ thử 2 usd … kiểm tra lại dataset hiện có trong bảng gốc tại sao không dùng"*. Kiểm lại (0 USD, đọc tệp có sẵn):
| Câu EXP-134 hỏi | Dữ liệu đã có | Số |
|---|---|---|
| A0 — GPT zero-shot gọi tên trùng Andy bao nhiêu | [RPT-030](../../docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/README.md) `danh_dau_andy_v3_20261107.csv`: **702 box** có tên GPT (RPT-026 LineVue 438 + EXP-039 Hydro 264) **+ Andy đánh dấu đủ 702** | LineVue (gộp theo QĐ 213 / 214: gouge-nick → LONG_SCRATCH, tên GPT scratch / gouge / scrape = scratch — sửa Tin #1766, bản trước ghi 58 % là sai): LONG_SCRATCH 343 → GPT đúng họ 305 (89 %) · abrasion 29 → 16 (55 %) · welded 30 → GPT "abrasion" 19, **0 gọi welded** · deposit 26 → nhóm bẩn / vật lạ 6 · Hydro deposit 82 → gouge 25 / abrasion 24 |
| A1 — đặc tính số đo có giúp tách lớp | [EXP-118](../ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md): **345 box Andy xếp lớp** (scratch 197 · deposit 85 · abrasion 63, 46 lượt quay, đã vào registry sheet 9) | cổng lớp macro-F1 **0,68**, bão hoà; abrasion recall 0,52 (QĐ 306) |
| n theo lớp | EXP-134 Bước 0 tự dựng 53 ảnh → chỉ LONG_SCRATCH ≥ 15 | 702 / 345 box lớn hơn nhiều lần |
**Vì sao hệ thống vẫn đề xuất chạy 2 USD:** (1) Claude dựng tập mới từ box nháp B trên pilot + Q4 (53 ảnh) thay vì tra kết quả GPT + nhãn Andy đã có — trái dòng CLAUDE.md "Trước khi chạy mới: tra kết quả cũ (dự đoán RF, GPT) đã có" và QĐ 227 / 329; (2) DATASET_TABLE sheet 9 chỉ liệt kê bộ **nhãn vẽ box**, **không** có dòng cho "tên GPT + đánh dấu Andy" (RPT-030) → kiểm registry không thấy; (3) đóng khung "kiến trúc pilot trên box nháp B" làm tưởng phải gọi GPT mới.
**QĐ 338 (Andy Tin #1761 "đồng ý"):** **dừng phần gọi GPT** (đã tiêu 0,072 USD lượt thử) · nếu cần số A1 = ghép bảng RPT-030 (tên GPT) với số đo đặc tính sổ trên cùng box → 0 USD, README riêng · RPT-030 đã đăng ký `configs/data_sources.yaml` `ket_qua_cu` → [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) sheet 11 (bảng chéo người × máy). → §9a (thẻ đặc tính `feature_id`) chỉ cần khi làm phần ghép A1.

## 10. Đề xuất v1.1 — DRAFT, CHỜ ANDY DUYỆT (QĐ 109; Claude không tự ghi APPROVED)
Theo QĐ 338 – 344 (phiên 52). Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) sheet 9 (`exp118_cong_lop`) + 11 (`ket_qua_cu` RPT-030) · đặc tả = [Sổ đặc tính V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT03 Class Card · DT04 ánh xạ tên · DT05 · DT07 Spec Pack · DT08 · DT14 Feature Card). Kiến trúc: [KIEN_TRUC_GPT_DAC_TINH.md](KIEN_TRUC_GPT_DAC_TINH.md) · lưu đồ v1.6 ô 14 → 15 → 16 → 17.

### 10.0 Kết quả cũ đã tra (AIMS E0)
| Đã có | Dùng thế nào |
|---|---|
| RPT-030: 702 box tên GPT tự do + Andy chấm (sheet 11) | **A0_cũ** — đường cơ sở prompt cũ, 0 USD, không chạy lại |
| EXP-118: 222 box gốc (cùng box RPT-030) nhãn Andy **v5** (registry, sha) | **đáp án** (nhãn v3 RPT-030 đã cũ — welded 11 → deposit) |
| EXP-095 `do.json`: 17 chỉ tiêu đo cho 222 / 223 box | **Feature Card** (DT14, `scripts/feature_card.py`), không đo lại |
| EXP-118 §13: DINOv2 logistic recall scratch 0,83 · deposit 0,69 · abrasion 0,52 | mức máy không GPT để so |
| RPT-013 / 027 / 028 · EXP-017: lớp đóng tốt hơn tên tự do; thuộc tính → luật FAIL | căn cứ cấu trúc prompt v2 (QĐ 344) |
| **EXP-017** (Hydro, box chuyên gia): M1 GPT chọn 1 / 7 lớp macro **0,579** · M2 thuộc tính + luật **0,252** FAIL · **M1b (lớp + thuộc tính cùng lượt) và anchor few-shot KHÔNG chạy** (QĐ 78) | **GPT + số đo đặc tính chưa từng thử** → Q1 là câu mới thật |
| EXP-029 / RPT-010 (pilot T11 LineVue): M1 trùng Andy 44 / 82 · crushed 0 / 33 (→ scratch) | thêm đường cơ sở lớp đóng trên LineVue (nhãn cũ) |
| RPT-028: dấu hiệu GPT tả trùng định nghĩa chỉ ở spaced · broken · crushed; "ép bẹp" trả có cho mọi lớp | không hỏi GPT tự đánh giá thuộc tính — số đo do máy (phần 5 prompt) |
| RPT-031: tên "abrasion" GPT trên Hydro phần lớn là deposit | DT04 ghi chú; chấm riêng ABRASION ↔ DEPOSIT |
| **EXP-088** (5 ảnh Q4): Claude áp bảng đặc tính duyệt box GPT — gạch 6 box (5 rác + 1 lệch), **0 box trúng bị gạch**, GPT P 0,08 → 0,17 · **EXP-081**: cờ `khong_thay_vet` 17 / 17 rác, `moc_bui` 13 / 14 rác | bằng chứng cho **Verification 4a** (ô 17); Q3 so cùng kiểu |
| Lượt thử EXP-134 v1.0 (2 ảnh pilot, A0 / A1 Feature Card 6 số tự viết, 0,072 USD) | chỉ là thử máy (4 request, 0 schema_fail); box nháp B ≠ tập v1.1 → không dùng làm số |
| LVL-EXP-037 / 038 / 053 (GPT trên LineVue, chỉ đọc log) | đã gom trong RPT-026 / 027 / 030 — không đọc lại; nhãn LineVue v1.5 khoá (QĐ 92) |
| EXP-121 (Qwen + class card) · EXP-123 (RAG) | README DRAFT, **chưa chạy** — không có kết quả |
Chưa có: GPT trả lời với **prompt v2 lớp đóng**, có / không Feature Card → phần duy nhất cần gọi GPT. Đã tra bằng `scripts/tra_cuu.py` (GPT · prompt · gọi tên · đặc tính · class card) + sổ cái tiêu đề GPT / VLM — không thấy thử nghiệm nào khác trả lời Q1.

### 10.1 Câu hỏi
- **Q1 (Feature Card):** B (prompt v2 + Feature Card) gọi đúng lớp hơn A (prompt v2, ảnh sạch) không — nhất là DEPOSIT / ABRASION?
- **Q2 (prompt lớp đóng):** A hơn A0_cũ (RPT-030, quy đổi qua DT04) không?
- **Q3 (Verification 4b):** % box `kiem_cheo` = CONFLICT_REVIEW; trong đó bao nhiêu thật sự sai lớp.

### 10.2 Dữ liệu · cách làm (khoá trước khi chạy)
- 222 box · **62 ảnh** · nhãn v5: LONG_SCRATCH 170 · ABRASION 27 · DEPOSIT 25. Ảnh > 7 box → tách request ≤ 7 box (thứ tự box khoá).
- Model `gpt-6.1-sol` (như RPT-030) · prompt [goi_ten_v2.yaml](../../configs/prompts/goi_ten_v2.yaml) v2.0.0 `system_A` / `system_B` (sha khoá) · schema strict 11 nhãn · ảnh: toàn cảnh + ô phóng từng box (như v1.0 `anh_gui`) · `{soi_px}` từ DT01.
- B thêm dòng `dong_gpt` của [feature_card_v2_lovo.json](feature_card_v2_lovo.json) (chữ ký bỏ-1-video, sha khoá) cho từng box.
- Chạy qua `vlm_gateway` (T28c), log thô, trần USD.

### 10.3 Đánh giá (ghi trước)
- Theo lớp: recall · precision · F1 · ma trận nhầm · KTC 95 % bootstrap theo video; số chính = lớp n ≥ 15 (cả 3 lớp đủ).
- **B tốt hơn A** khi macro-F1 B − A ≥ 0,05 và KTC theo video không chồng · đánh giá riêng ca thẻ gợi sai (khớp chữ ký nhiều nhất ≠ nhãn Andy) để đo **bị neo**.
- So thêm EXP-118 (máy không GPT) — chỉ mô tả. **Thêm (Copilot):** % lỗi thật bị gọi NON_DEFECT · % UNCERTAIN · USD / ảnh. Kết luận ghi nhãn **EXPLORATORY** (3 lớp · 1 khách · nhãn 1 người).
- Kết quả → README §11 + DATASET_TABLE sheet 11 (dòng mới) + Sổ V3 sheet F.

### 10.4 Chi phí
Ước 2 biến thể × ~75 request × ~0,02 USD ≈ **3 USD** (lượt thử v1.0: 0,018 USD / request) — **trong trần 5 USD (QĐ 335)**. Trình tự: lượt thử 2 ảnh × A / B → báo USD thật → Andy "chạy hết".

### 10.4b Sửa theo phản biện Copilot (Andy Tin #1810, [COPILOT.md](../../docs/records/Andy_Note/COPILOT.md))
| Ý Copilot | Claude đánh giá | Làm |
|---|---|---|
| **Rò rỉ:** Feature Card dựng chữ ký từ EXP-095 đo trên chính các box chấm → A1 lạc quan | **ĐÚNG** — số đo từng box không phụ thuộc nhãn, nhưng *chữ ký lớp* (chỉ tiêu nào tách lớp) học từ chính nhãn các box này | **Chọn phương án B (kiểm chéo theo video), 0 USD:** `feature_card.py` → [feature_card_v2_lovo.json](feature_card_v2_lovo.json): chữ ký lớp LineVue tính **bỏ-1-video** (video của box không tham gia) · lớp < 15 vết LineVue (welded 3) không dựng chữ ký · chữ ký Hydro chỉ ghi tham khảo, **không xếp hạng** (EXP-095: đặc tính riêng nguồn 8 / 8 — thử xếp hạng bằng chữ ký Hydro welded "hút" 55 / 170 scratch) · v1 giữ để so |
| Gọi kết quả là EXPLORATORY | Đồng ý — 3 lớp, 1 khách, nhãn 1 người | thêm nhãn EXPLORATORY vào kết luận |
| Đo NON_DEFECT false alarm · uncertain rate · USD / ảnh | Đồng ý | thêm vào §10.3. Lưu ý: 222 box **đều là lỗi** → đo được "lỗi thật bị gọi NON_DEFECT"; precision trên vùng không lỗi **không đo được** ở tập này |
| Cặp Deposit ↔ Dirt / Mold | Quan trọng nhưng **tập 222 box không có nhãn dirt / mold** → không chấm được ở v1.1; ghi giới hạn (tập vòng 1–3 EXP-118 có ô Andy chấm "không lỗi / khác" nhưng chưa có số đo EXP-095) | ghi giới hạn |
| Số RPT-030 (scratch 89 % · welded 0 %) | **cũ** — trên nhãn v3; nhãn v5 (219 box): scratch 92 % · deposit 15 % · abrasion 46 %, welded đã thành deposit | dùng số v5 |
| Giữ A0 / A1 | Đồng ý; thêm **A0_cũ** (RPT-030, 0 USD) để tách hiệu ứng prompt lớp đóng khỏi hiệu ứng Feature Card | giữ |
**Mô tả sau sửa (0 USD, không phải kết quả):** lớp khớp chữ ký LineVue nhiều nhất = nhãn Andy: scratch **87 / 170** (v1 cùng dữ liệu: 113) · abrasion 19 / 27 · deposit **7 / 25**; nhầm lớn: scratch → deposit 56, deposit → abrasion 11. → chữ ký đơn lẻ **yếu hơn** DINOv2 EXP-118 (recall 0,83 / 0,69 / 0,52); giá trị của Feature Card với GPT là câu Q1 phải đo, không suy trước.

### 10.4c Phản biện Grok (Andy Tin #1811, [GROK.md](../../docs/records/Andy_Note/GROK.md)) + phân tích 0 USD Grok đề xuất
Grok: không chạy, chuyển SUSPENDED; ưu tiên giảm công nháp B + V4; trước hết ghép dữ liệu cũ xem nguồn nào đúng hơn. Claude chạy đúng phân tích Grok đề xuất (AIMS E4 — phân tích lại tệp đã lưu, [so_nguon_goi_lop.py](../../scripts/so_nguon_goi_lop.py) → [so_nguon_goi_lop.json](so_nguon_goi_lop.json)), 218 box chung, nhãn v5:
| Lớp | n | GPT cũ (RPT-030 → DT04) | Máy EXP-118 (C3 vòng gốc, bỏ-1-video) | Chữ ký đặc tính LOVO | GPT sai → máy đúng | GPT sai → chữ ký đúng |
|---|---|---|---|---|---|---|
| LONG_SCRATCH | 169 | **156** | 151 | 87 | 10 / 13 | 3 / 13 |
| DEPOSIT | 25 | **1** | **13** | 7 | 13 / 24 | 7 / 24 |
| ABRASION | 24 | 11 | 6 | **16** | 4 / 13 | 7 / 13 |
→ **Ba nguồn bổ sung nhau, không thay nhau:** GPT mạnh scratch · máy DINOv2 mạnh deposit · chữ ký đặc tính mạnh abrasion; ở deposit GPT sai 24 / 25 mà số đo / máy đúng 7–13. Nghĩa là số đo **có thông tin GPT thiếu** đúng ở lớp GPT yếu → Q1 (GPT có dùng được thông tin đó khi đưa vào Feature Card không) có giá trị thật, không trả lời được bằng dữ liệu cũ.
| Ý Grok | Đánh giá |
|---|---|
| "Dữ liệu cũ đã trả lời phần lớn" · "trái nguyên tắc tra kết quả cũ" | **Không đúng cho Q1** — Grok cũng ghi Q2 (= Q1 ở đây) "chưa trả lời trực tiếp"; §10.0 đã tra đủ, EXP-017 M1b chưa chạy |
| Ưu tiên đường găng (V4 · nháp B · Gold) | **Đúng** — EXP-134 không nằm trên đường găng; QĐ 334 đã đặt EXP-134 **song song** FID-000 + V4, không thay |
| Nhãn chưa theo quy chuẩn V4 | Một phần — V4 là quy chuẩn **vẽ box**; EXP-134 chỉ gọi tên box có sẵn nên ít ảnh hưởng |
| "Nháp B 6,0 thao tác / ảnh" | **Chưa tìm thấy trong hồ sơ** — không dùng số này |
| Ghép dữ liệu cũ trước | **Đúng — đã làm** (bảng trên) |

### 10.4d Checklist P0 / P1 của GPT (Andy Tin #1812, [GPT.md](../../docs/records/Andy_Note/GPT.md)) — kiểm bằng code, 0 USD
| Điều kiện | Kiểm thế nào (bằng chứng) | Kết quả |
|---|---|---|
| **P0 rò rỉ:** chia fold theo VIDEO, không theo ảnh / box | `feature_card.py` `chu_ky_lovo.ky(video)`: tập học = vết có `video ≠ video của box` | ✅ 16 fold video |
| P0: chọn đặc tính + chiều + ngưỡng đều trong fold học | AUC · nhất quán · ngưỡng p90 / p10 nền tính trên `ids` của fold (không dùng `ma_tran_chuan.yaml` toàn bộ dữ liệu cho xếp hạng) | ✅ |
| P0: không dùng nhãn video đang chấm | máy kiểm: **box nằm trong chữ ký của chính nó = 0 / 222** (`kiem_ro_ri` trong JSON) | ✅ |
| P0: ghi video bị loại · n mỗi lớp · chỉ tiêu từng fold | `kiem_ro_ri.fold[video][lớp] = {n_vet_hoc, chi_tieu, bo_video}` | ✅ |
| **P0 quyền:** mỗi số có `feature_id` + trạng thái + quyền, không số nào thành luật | `khop_lop[lớp].chi_tiet[m] = {feature_id, trang_thai, quyen, ho}`; dòng gửi GPT ghi `DEPOSIT.z_coh MEASURED` …; chỉ tiêu chưa có dòng sổ (vd LONG_SCRATCH.z_nham — sổ chỉ có bản họ z6) ghi **CANDIDATE "chưa có dòng — đề xuất thêm sổ"**, không thay công thức gần giống | ✅ |
| P0: không tái dùng A1 v1.0 (6 số tự viết) | §10.0 ghi rõ chỉ là thử máy | ✅ |
| P1 phạm vi: tập toàn box lỗi · 3 lớp | §10.3 / §10.4b: chỉ đo "lỗi thật bị gọi NON_DEFECT"; không suy rộng 8 lớp | ✅ |
| P1 vai trò mốc: A0_cũ tham khảo (khác prompt / nhãn) · EXP-118 baseline máy · **A / B = so sánh chính** | §10.1 / §10.3 | ✅ |
| Còn lại (ghi thật) | phần 4 prompt v2 (cặp lớp khó, số AUC EXP-095 toàn dữ liệu) **dùng chung cho A và B** → không lệch A / B, nhưng làm A lạc quan khi so A0_cũ | ghi giới hạn Q2 |
Quyết định (GPT §4, giữ): B − A ≥ 0,05 macro-F1 + KTC theo video không chồng → tín hiệu, đề xuất EXP-112 (công người thật); B không hơn → không thêm Feature Card; A, B đều yếu → GPT không làm bộ gọi lớp chính; KTC rộng / thiếu mẫu → INCONCLUSIVE. Đạt thống kê ≠ chứng minh giảm công người. Không Discovery · không train · không đổi pipeline trong EXP này.

### 10.4e Andy Tin #1813 — A0 KHÔNG chạy lại, lấy kết quả cũ; chỉ chạy A1 (QĐ 345)
Andy: *"A0: chỉ ảnh + Class Card — trước đây đã từng chạy thì lấy lại thông số trước đây, cần gì phải chạy lại? kiểm tra hàng loạt thử nghiệm trước đây lấy lại dữ liệu rồi so với A1 – Specification"*.
**Truy nguồn từng box (RPT-026 `khao_sat.gom` → `hinh_ten.nap_lv`, 0 USD):** 218 / 222 box có tên GPT cũ, từ 5 lượt LVL (chỉ đọc log):
| Lượt cũ | Kiểu prompt | Box | scratch | deposit | abrasion |
|---|---|---|---|---|---|
| LVL-EXP-053 N1-P1 | **ảnh + thẻ lớp + tên** (= A0 gần nhất; thẻ 7 lớp Hydro, **không có lớp abrasion**) | 34 | 23 / 23 | 0 / 5 | 0 / 6 |
| LVL-EXP-054 · 038 · 037 · 053 N1-P0 | mở / biến thể prompt + tên | 184 | 133 / 146 | 1 / 21 | 11 / 18 |
| **Tổng A0_cũ** | | **218** | **156 / 169** | **1 / 25** (+ 1 box) | **11 / 24** |
**Thiết kế sửa:** A0 = A0_cũ ở trên (0 USD, không gọi GPT) · **chỉ chạy A1** = ảnh + Class Card v2 (cây lớp 1.1, có abrasion) + Feature Card v2 LOVO + số đo pixel, trên 222 box → **≈ 1,5 USD**. So A1 ↔ A0_cũ theo lớp, cùng box, cùng nhãn v5.
**Giới hạn ghi thật:** A0_cũ khác A1 cả ở prompt / thẻ lớp (thẻ cũ 7 lớp Hydro không có abrasion · đa số lượt là prompt mở) lẫn ở Feature Card, và GPT cũ **tự tìm box rồi đặt tên** (A1 gọi tên box cho sẵn) → chênh A1 − A0_cũ là hiệu ứng **gộp "Specification" (thẻ lớp chuẩn + đặc tính)**, không tách riêng phần Feature Card. Nếu sau này cần tách → chạy thêm A (prompt v2, không thẻ đặc tính) ≈ 1,5 USD.

**Tài khoản API (Andy Tin #1817):** khoá `D:/LineVue_Label/docs/.env` dòng `API Key` (project key, tổ chức cá nhân `user-mcm9…`, cùng tài khoản T11 / LVL) — `config.yaml` giữ nguyên; khoá chỉ đọc lúc chạy, không in / ghi.

### 10.5 Mô tả trước khi chạy (0 USD, không phải kết quả)
Feature Card: lớp khớp chữ ký nhiều nhất = nhãn Andy ở LONG_SCRATCH 113 / 170 · ABRASION 15 / 27 · DEPOSIT 7 / 25. Chữ ký lấy từ EXP-095 đo trên phần lớn chính các box này (nhãn v2) → **lạc quan, không dùng làm số chấm**; cho thấy thẻ gợi đúng nhiều ở scratch, yếu ở deposit.

## 11. Kết quả v1.1 (16/11 UTC · 140 / 140 request · 0 schema fail · **1,91 USD** · `runs/ALN-EXP-134/v11/` · [cham_v11.py](cham_v11.py) → `cham.json`) — EXPLORATORY
![recall theo lớp](figs/v11_recall_theo_lop.png)
*Cách đọc: cột = tỉ lệ box gọi đúng lớp Andy v5; A0_cũ / máy EXP-118 = tham khảo (218 box). Hình phải: tỉ lệ lỗi thật GPT gọi NON_DEFECT.* ([ve_v11.py](figs/ve_v11.py))

| Lớp (n) | A recall · P · F1 | B recall · P · F1 | A0_cũ (tham khảo) | Máy EXP-118 (tham khảo) |
|---|---|---|---|---|
| LONG_SCRATCH (170) | 0,28 · 0,71 · 0,40 | **0,36** · 0,81 · 0,50 | 156 / 169 | 151 / 169 |
| DEPOSIT (25) | 0,12 · 1,00 · 0,21 | **0,20** · 0,42 · 0,27 | 1 / 25 | 13 / 25 |
| ABRASION (27) | 0,41 · 0,55 · 0,47 | **0,59** · 0,55 · 0,57 | 11 / 24 | 6 / 24 |
| **macro-F1** | **0,362** [0,215–0,515] | **0,446** [0,326–0,604] | | |
- **Q1 Feature Card:** B − A = **+0,084**, KTC 95 % theo video (16 video) **[0,001 – 0,211]** → đạt tiêu chí ghi trước (≥ 0,05 · cận dưới > 0) → **TÍN HIỆU Feature Card giúp** (sát ngưỡng, EXPLORATORY). Bị neo: 84 box thẻ gợi sai — A đúng 17 · B đúng 17 (không kéo xuống), B theo gợi ý sai 23; 135 box thẻ gợi đúng — A 44 → B **65**.
- **Phát hiện lớn — prompt v2 làm GPT gạt lỗi thật:** gọi **NON_DEFECT 57 % (A) / 47 % (B)** box lỗi thật; scratch → NON_DEFECT **117 / 170 (A)**. A0_cũ (prompt mở / thẻ cũ) gọi đúng scratch 156 / 169 → **Q2: prompt lớp đóng v2 KÉM hơn A0_cũ** ở scratch. Nghi nguyên nhân: phần định nghĩa âm / NON_DEFECT quá mạnh + định nghĩa scratch "chạy DỌC sợi" (mâu thuẫn số đo, T29) — chưa kiểm.
- **Q3 Verification 4b:** CONFLICT 55 (A) / 52 (B) box — **46 / 55 và 43 / 52 sai thật** (≈ 84 %) → kiểm chéo mô tả bắt sai tốt.
- USD / ảnh ≈ 0,015 – 0,017.
**Kết luận (§10.4d):** Feature Card **có tín hiệu giúp** (+0,08) nhưng **A và B đều yếu** (macro-F1 0,36 / 0,45 < máy EXP-118 ở scratch / deposit) → **GPT chưa làm bộ gọi lớp chính**; không PREFILL. Giữ: Feature Card trong luồng GPT (khi dùng) · cờ CONFLICT 4b.
- **Báo cáo thử nghiệm (Andy Tin #1824):** [bao_cao/BAO_CAO_THU_NGHIEM.md](bao_cao/BAO_CAO_THU_NGHIEM.md) + Word `bao_cao/ALN-EXP-134_BAO_CAO_THU_NGHIEM_v1.0.docx` (8 hình). Phân tích lại 0 USD: **93 / 126 (A) · 60 / 104 (B) lý do NON_DEFECT nhắc ngưỡng cỡ** — GPT đọc dòng Severity "no-defect rộng < 0,25 / dài < 1 sợi" của prompt v2 thành luật loại lỗi → nguyên nhân chính scratch bị gạt (thay cho phần "nghi" ở trên). Cờ 4b: KHÔNG RÕ cũng sai 84–91 % → chỉ KHỚP đáng tin.
## 6. Đánh giá · bài học (v1.1)
1. Prompt lớp đóng có định nghĩa âm mạnh → GPT gạt lỗi thành NON_DEFECT; prompt phải cân **định nghĩa âm** với tỉ lệ thực (tập toàn lỗi) — sửa prompt trước khi thử thêm (không tốn thêm khi chưa sửa).
2. Đặc tính đo giúp GPT ở cả 3 lớp (abrasion +0,18 recall) — hướng Spec → VLM có cơ sở; nhưng nguồn tốt nhất từng lớp vẫn khác nhau (§10.4c) → Decision Policy gộp nguồn.
3. Việc tiếp đề xuất (README mới, Andy duyệt): sửa phần định nghĩa âm / scratch (sau T29) → chạy lại A / B nhỏ; học lại bộ gọi lớp DINOv2 + 17 chỉ tiêu.

## 12. Đề xuất v1.3 — chạy lại 222 box với prompt v2.1 — DRAFT, CHỜ ANDY DUYỆT README + USD (QĐ 109)
Andy Tin #1835: *"chạy thử nghiệm 1 với prompt mới 3 lớp xem prompt thế nào"*.
- **Đổi duy nhất:** prompt [goi_ten_v2_1.yaml](../../configs/prompts/goi_ten_v2_1.yaml) v2.1.0 = v2 **bỏ thang mức (Severity)** khỏi Class Card (`scripts/sinh_prompt_goi_ten.py --ban 2.1`). Máy kiểm: cùng Spec Pack sha, 6 phần còn lại **giống hệt từng ký tự** v2 ([test](../../tests/test_prompt_khong_loc_ngam.py), 2 test xanh); system_A 8.353 → 6.654 ký tự; không còn chữ "Severity" / "no-defect".
- **Giữ nguyên:** 222 box · 70 request / nhánh · ảnh gửi · Feature Card v2 LOVO · model `gpt-6.1-sol` · schema. Chạy khô 0 USD đã khớp: `bo_hoi_sha` / `feature_card_sha` / `nhan_sha` **trùng** v1.1 (`runs/ALN-EXP-134/v21/khoa.json`).
- **Còn lại trong prompt (ghi thật):** định nghĩa NON_DEFECT + các dòng "NOT this class when" (vd ABRASION "dưới ngưỡng + không vết = không lỗi") — không bỏ ở lượt này để chỉ đo đúng 1 thay đổi.
- **Chạy:** `chay_v11.py --het --prompt configs/prompts/goi_ten_v2_1.yaml --out runs/ALN-EXP-134/v21` (A + B) → `cham_v11.py --out runs/ALN-EXP-134/v21` → so ghép cặp với v1.1 cùng box.
- **Tiêu chí (ghi trước):** prompt sửa được khi recall LONG_SCRATCH (A) ≥ 0,80 **và** lỗi thật bị gọi NON_DEFECT ≤ 0,15; báo kèm McNemar v2.1 A ↔ v2 A · macro-F1 B − A (KTC video) · đủ bảng như §11 + báo cáo Word.
- **Chi phí:** v1.1 thật 1,91 USD / 140 request; prompt ngắn hơn 20 % → **ước ≈ 1,7–1,9 USD**, trần 3 USD. Có thể chỉ chạy A (≈ 0,9 USD) nếu Andy chỉ muốn xem prompt; Claude đề xuất chạy **A + B** để biết Feature Card còn giúp khi prompt đã sửa.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.3 DRAFT (§12) | 2026-11-15 | Andy Tin #1835: chạy lại 222 box với prompt v2.1 (bỏ Severity) · chạy khô 0 USD khớp bộ hỏi v1.1 · ước 1,7–1,9 USD — chờ Andy duyệt |
| **v1.2 DONE** | 2026-11-16 | §11 kết quả + §6 đánh giá: 140 request, 1,91 USD · B − A +0,084 [0,001–0,211] · NON_DEFECT 57 / 47 % · 4b 84 % |
| **v1.1 APPROVED** | 2026-11-15 | **QĐ 346 (Andy Tin #1818):** duyệt §10 r4 · chạy mới cả A và B (QĐ 345 "chỉ A1" thay bằng chạy đủ) · A0_cũ = tham khảo |
| v1.1 DRAFT (r4 — bản trình duyệt) | 2026-11-15 | §10.4e QĐ 345 (Andy Tin #1813): A0 = kết quả cũ 218 box (5 lượt LVL, truy nguồn từng box) · chỉ chạy A1 ≈ 1,5 USD |
| v1.1 DRAFT (r3) | 2026-11-15 | §10.4c Grok (phân tích 3 nguồn 0 USD) · §10.4d checklist P0 / P1 GPT: rò rỉ 0 / 222 · 16 fold video · feature_id + trạng thái + quyền trong Feature Card |
| v1.1 DRAFT (r2) | 2026-11-15 | §10.4b phản biện Copilot (Tin #1810): Feature Card v2 chữ ký bỏ-1-video · EXPLORATORY · thêm NON_DEFECT / UNCERTAIN / USD |
| v1.1 DRAFT | 2026-11-15 | §10 đề xuất (Andy Tin #1807 "ok"): 222 box nhãn v5 · prompt v2 (QĐ 344) A / B · Feature Card DT14 từ EXP-095 · A0_cũ = RPT-030 · ≈ 3 USD — **chờ Andy duyệt README** |
| **v1.0** | 2026-11-15 | **APPROVED** — QĐ 335 (Andy Tin #1737): nội dung = v0.2 · trần 5 USD |
| v0.2 DRAFT | 2026-11-15 | GPT rà ([tu_van/gpt_20261115.md](tu_van/gpt_20261115.md), Andy Tin #1736): ghép 1–1 Hungarian + MATCHED / UNMATCHED_PROPOSAL / UNMATCHED_GT + lineage · tách báo T11 / Q4 · khoá model / prompt / thứ tự box / Feature Card + lưu thô · trạng thái DESCRIPTIVE_ONLY cạnh số · NON_DEFECT báo nhầm là số chính · diễn giải = sàng lọc pilot. **Không nhận** điểm "chặn QĐ 201" (QĐ 318 đã bỏ cho VLM) |
| v0.1 DRAFT | 2026-11-15 | Tạo (QĐ 333 / 334 — Andy Tin #1735 "OK"; kiến trúc pilot, mục tiêu B) |
