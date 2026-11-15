# ALN-EXP-134 — GPT zero-shot gọi tên 7 box nháp B ở Stage 1 (kiến trúc pilot): có / không kèm số đo đặc tính — trùng Andy bao nhiêu
ID: ALN-EXP-134 | Version: v1.0 | Status: APPROVED — Andy Tin #1737 "OK" (QĐ 335): README v0.2 + trần 5 USD | Date: 2026-11-15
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
`runs/ALN-EXP-134/` (request / response thô · log · ảnh đánh số) · trong git: `ket_qua.json` · bảng theo lớp A0 / A1 · 6 hình ví dụ (đúng / sai / NON_DEFECT) · README §5 kết quả + §6 đánh giá · sổ cái · cập nhật RPT-046 (QĐ 330).

## 6. Chi phí · rủi ro
- **Chi phí:** 53 ảnh × 2 nhánh = 106 request (+ gọi lại khi sai schema). Ước ≤ 3 USD theo bảng giá trong cấu hình T11; **trần 5 USD** cài vào `ngan_sach_usd_lo` — chạm trần thì máy dừng (T28a T6). Con số ước chính xác tính lại từ token thật của 2 ảnh đầu, báo Andy trước khi chạy hết.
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

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| **v1.0** | 2026-11-15 | **APPROVED** — QĐ 335 (Andy Tin #1737): nội dung = v0.2 · trần 5 USD |
| v0.2 DRAFT | 2026-11-15 | GPT rà ([tu_van/gpt_20261115.md](tu_van/gpt_20261115.md), Andy Tin #1736): ghép 1–1 Hungarian + MATCHED / UNMATCHED_PROPOSAL / UNMATCHED_GT + lineage · tách báo T11 / Q4 · khoá model / prompt / thứ tự box / Feature Card + lưu thô · trạng thái DESCRIPTIVE_ONLY cạnh số · NON_DEFECT báo nhầm là số chính · diễn giải = sàng lọc pilot. **Không nhận** điểm "chặn QĐ 201" (QĐ 318 đã bỏ cho VLM) |
| v0.1 DRAFT | 2026-11-15 | Tạo (QĐ 333 / 334 — Andy Tin #1735 "OK"; kiến trúc pilot, mục tiêu B) |
