# ALN-FID-026 — Cổng VLM + phối hợp gọi tên lớp (GPT ↔ đặc tính kỹ thuật ↔ người xác nhận)
ID: ALN-FID-026 | Version: v0.3 | Status: DRAFT | Date: 2026-11-15
Truy vết: SRS-CS-001, SRS-S1-005 | Bước pipeline: 8 · ô James [J1-3] / [J1-5] / [J2-2] / [J2-4] · kiến trúc đích QĐ 319
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: (chưa code) dự kiến `src/autoline/vlm_gateway.py` · `configs/vlm_gateway.yaml` · `configs/prompts/vlm_chon_lop.schema.json` (sửa enum) · `tests/test_vlm_gateway.py`
Dự án: AutoLine · Backlog: **ALN-325** · Căn cứ: [QĐ 318](../records/source/20261114_andy_aln_qd318_gpt_truoc_mat_kien_truc_doi_model.md) (GPT trước mắt, kiến trúc đổi model) · [QĐ 319](../records/source/20261114_andy_aln_qd319_duyet_kien_truc_dich.md) (kiến trúc đích, [lưu đồ](../records/Andy_Note/KIEN_TRUC_DICH_QD319.png)) · Andy Tin #1653–#1661 (giải thích ở [RPT-046 §4a.1](../records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md)) · FID-014 (class card, schema M1) · cây lớp v1.1 (QĐ 287 / 289) · REF-018 V3 (trạng thái đặc tính)
Thay số FID-026 cũ trong kế hoạch task v0.1 ("bộ gọi lớp DINOv2 + Qwen + novelty") → nay là cổng VLM chung; DINOv2 / Qwen là model cắm vào cổng sau (QĐ 318).

## 1. Mục tiêu
Một **cửa chung** cho mọi lời gọi VLM (GPT nay, Qwen / model khác sau) để: (a) tên lớp **luôn đúng danh sách chuẩn**, (b) **phối hợp** tên GPT với đặc tính kỹ thuật và người L1 bằng **bảng luật cố định**, không bỏ phiếu ngầm, (c) đổi model mà không sửa pipeline, (d) log + ngân sách.

## 2. Phạm vi
**Làm:** đầu vào / đầu ra chuẩn · schema khoá tên · bảng luật Decision Policy (§3.4) · PREFILL theo lớp · log + ngân sách · 2 vai GPT (Discovery / gọi tên).
**Không làm:** chạy GPT / đo (thử nghiệm Discovery, VLM A/B, giá trị vận hành = README riêng, QĐ 109) · đổi cây lớp (V1 / FID-007 là nguồn) · tự khai lớp mới (QĐ 316) · đo đặc tính (FID-024 / ALN-317).

## 3. Thiết kế

### 3.1 Hai vai GPT (Tin #1659)
| | GPT Discovery (trước Candidate Store) | GPT gọi tên qua cổng (sau đo đặc tính) |
|---|---|---|
| Việc | tìm thêm box RF / pixel sót | gọi tên + kiểm từng box đã đánh số |
| Đầu vào | ảnh (+ hồ sơ sợi D1 / + box RF·pixel D2 — chọn nhánh bằng EXP Discovery, RPT-046 §4a.1 c) | ảnh + box đánh số (cấu hình A) · + Feature Card (cấu hình B) |
| Đầu ra | **box** mới (x, y, w, h) → Candidate Store, nguồn = `gpt_discovery` | theo `candidate_id`: `lop` · `mo_ta` · `do_tin` · `ly_do` — **không vẽ lại box** |
| Khi chạy | cold start luôn · Stage 1 chỉ OOD / audit (QĐ 319) | luôn |
Dùng **box, không dùng điểm** (Tin #1660): box > điểm khi làm prompt mask trên Hydro (0,42 vs 0,27) · vết dài cần chiều dài · E1 chấm bằng box IoU. Gộp 2 vai thành 1 lượt / ảnh ở cold start = nhánh đo trong EXP Discovery, chưa mặc định.

### 3.2 Khoá tên lớp (Tin #1656)
- Trường `lop` = **JSON schema enum** theo cây lớp v1.1: `LONG_SCRATCH · ABRASION · CRUSHED · BENT · SPACED · BROKEN · WELDED · DEPOSIT · OTHER · UNCERTAIN`. Ngoài danh sách → từ chối, gọi lại (tối đa N lần, ghi log), vẫn hỏng → `UNCERTAIN` + cờ `schema_fail`.
- Hiện trạng: [vlm_chon_lop.schema.json](../../configs/prompts/vlm_chon_lop.schema.json) đã có enum **7 lớp Hydro** (FID-014 M1) → phải nâng lên cây lớp v1.1 (thêm ABRASION · OTHER).
- Class card ghi gộp: "gouge / nick → LONG_SCRATCH" (QĐ 213 / 278). Tên tự do GPT muốn nói → trường `mo_ta`, không vào `lop`.
- Lớp chặn 2: SOURCE_CLASS_MAPPING (V1, 72 dòng) cho tên lạ lọt vào dữ liệu cũ.
- Bộ tên do **Andy quyết** (Claude / AI tư vấn đề xuất, chuẩn Hydro QĐ 18). GPT chỉ **chọn trong danh sách**.

### 3.3 Đầu vào đặc tính (Tin #1658)
Hai lần đo, hai đối tượng: **hồ sơ cáp / miền** = nền (1 lần / ảnh — thước) · **đặc tính candidate** = trong từng box (rộng / sợi · góc lệch sợi · sáng / tối hơn nền · cắt mấy sợi · coh). Số vết được **chuẩn hoá bằng số nền** (vd rộng 8 px / sợi 30 px = 0,27 sợi). Mỗi đặc tính mang `validity_status` theo **lớp × miền × cáp**: `VALIDATED` · `DESCRIPTIVE_ONLY` (mặc định) · `UNVALIDATED` · `OUT_OF_DOMAIN`.

### 3.4 Decision Policy — phối hợp GPT ↔ đặc tính (Tin #1661)
Đặc tính **VALIDATED** chạm ngưỡng = **phiếu thứ 2 độc lập** với GPT cấu hình A (số đo pixel ↔ nhìn ảnh). Cấu hình B (GPT đã đọc Feature Card) → **không độc lập**, chỉ tính 1 phiếu.
| Đặc tính (VALIDATED) | GPT (cấu hình A) | Trạng thái | Hành động |
|---|---|---|---|
| X | X | 2 phiếu cùng ý | **PREFILL** X nếu lớp X đã qua cổng; chưa → REVIEW (gợi ý X) |
| X | Y | xung đột | **CONFLICT_REVIEW** — hiện cả 2, người phân xử |
| X | UNCERTAIN | — | **REVIEW**, gợi ý X theo đặc tính |
| *không VALIDATED* | X | GPT một mình | PREFILL nếu lớp X qua cổng · chưa → REVIEW, tên GPT chỉ gợi ý |
| *không VALIDATED* | UNCERTAIN | — | **UNCERTAIN_REVIEW** |
| không có thẩm quyền | — | — | đặc tính = **NO_OPINION** (không đổi thành UNCERTAIN) |
Luật thêm: GPT Discovery + GPT gọi tên trên cùng box = **cùng nguồn, 1 bằng chứng** · A / B không là 2 phiếu · đặc tính DESCRIPTIVE_ONLY **không** tạo xung đột · không trạng thái nào tự thành nhãn — người L1 luôn xác nhận.
**Một ngưỡng thường chỉ tách 1 lớp với phần còn lại** (vd "lệch > 10° → scratch / không"), không chọn giữa 8 lớp → mỗi lớp có bộ đặc tính riêng; nhiều đặc tính VALIDATED cùng chỉ lớp khác nhau → CONFLICT_REVIEW.

### 3.5 Mức tự động theo lớp (QĐ 119 / CONS-044) + lộ trình
**L1** = máy nháp, người chọn lớp (REVIEW, tên máy chỉ gợi ý) · **L2** = máy **điền sẵn** lớp (PREFILL), người bấm xác nhận / sửa · **L3** = máy **tự chấp nhận**, người chỉ kiểm mẫu ngẫu nhiên + ảnh gold cài ẩn. "L1 / L2 / L3" chỉ dùng cho mức tự động; người làm việc gọi là **người xác nhận** (QĐ 320). Bảng `cong_lop.yaml`: mỗi lớp × miền: mức hiện tại + bằng chứng. Hiện trạng (15/11): **0 đặc tính VALIDATED** (REF-018 V3: cao nhất MEASURED, chỉ gắn cờ); tốt nhất scratch góc lệch sợi Hydro AUC 0,97 n 140 nhưng LineVue phép đo chưa tin cậy; ngưỡng không chuyển nguồn (EXP-095 0 / 8); GPT gọi tên pilot T11 trùng Andy 54 %, crushed 0 / 33 → **trước mắt GPT gọi tên một mình, mọi lớp REVIEW**. Lớp nào có đặc tính VALIDATED trên đúng cáp → đặc tính gọi tên lớp đó, GPT chỉ kiểm chéo / lo lớp khác → tự động hoá lớp đó trước, tiền GPT giảm dần.

### 3.5b Bộ gọi lớp DINOv2 — phiếu thứ 3 ở Stage 1 (QĐ 320)
**Bộ gọi lớp** = logistic trên embedding **DINOv2-small đóng băng** (không train DINOv2) + đặc tính đo; Stage 2 chỉ **train lại phần logistic**; dùng ở cold start chỉ khi kho tri thức nền K0 có bộ đã train **cùng miền / loại cáp** (QĐ 323 / 324). DINOv2-small + đặc tính, logistic (EXP-118; QĐ 304 / 306): macro-F1 bỏ-1-video **0,68** trên 345 box; cổng 2 bước: scratch tin ≥ 0,966 → máy gán, abrasion + tin thấp → người. Chạy ở **Stage 1** (cần nhãn đã gán — cold start không có) · train lại ở Stage 2. **Không độc lập với đặc tính** (đã dùng đặc tính làm đầu vào) → DINOv2 + đặc tính cùng ý chỉ tính **1 phiếu**; độc lập với GPT cấu hình A. Luật: GPT A = DINOv2 → coi như 2 phiếu · khác nhau → CONFLICT_REVIEW. Số 0,68 (macro-F1, 345 box Andy) và 54 % GPT (trùng Andy, pilot T11) khác thước, khác bộ box — **không so trực tiếp**.

### 3.5c Hồ sơ sợi vào GPT từ đầu (QĐ 320)
Hồ sơ cáp / miền → GPT Discovery (ô phóng theo bề rộng sợi + hướng sợi + mô tả vết theo sợi) và → prompt gọi tên ("sợi ở ảnh này rộng ~X px, hướng Y°"). Đây là thông tin **nền**, không phải đặc tính vết → không làm mất tính độc lập của cấu hình A. Cách đưa cụ thể đo trong EXP Discovery (D0 / D1 / D2).

### 3.6 Cổng = cửa chung đổi model (QĐ 318)
`configs/vlm_gateway.yaml`: `model_id` · `phien_ban` · `prompt_version` · `cau_hinh: A|B` · `temperature: 0` · `retry` · `ngan_sach_usd_anh` · `ngan_sach_usd_lo`. Một request / ảnh (không gọi từng box), giới hạn top-k + REVIEW; box không gửi vẫn ở Store. Log mỗi request: model · prompt · số box vào / gửi / bỏ + lý do · USD · giây · `schema_fail`. Vượt ngân sách → dừng, không tự gọi tiếp. Qwen / model khác = thêm adapter, cùng schema, chấm cùng thước.

## 4. Kiểm (dự kiến, khi code)
T1 tên ngoài enum bị từ chối · T2 bảng §3.4 đủ 6 ca · T3 cấu hình B không tính 2 phiếu · T4 Discovery + gọi tên cùng box = 1 nguồn · T5 lớp chưa qua cổng không PREFILL · T6 vượt ngân sách dừng · T7 đổi adapter không đổi đầu ra schema.

## 5. Kết luận
(DRAFT — chờ Andy duyệt. Code sau khi duyệt; chạy thử cần README riêng.)

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-15 | QĐ 320 / 321 / 324: tiêu đề "người L1" → "người xác nhận" (L1 chỉ cho mức tự động) · §3.5b bộ gọi lớp = logistic trên DINOv2 đóng băng, cold start chỉ khi K0 có bộ cùng miền · chuẩn tên lớp = cây lớp AutoLine (không phải Hydro) |
| v0.2 | 2026-11-15 | QĐ 320 (Tin #1663): §3.5 định nghĩa L1 / L2 / L3 đúng QĐ 119 (PREFILL = L2) · §3.5b DINOv2 phiếu thứ 3 Stage 1 · §3.5c hồ sơ sợi vào GPT từ đầu |
| v0.1 | 2026-11-15 | Tạo từ Andy Tin #1662 "ghi vào thiết kế và báo cáo": gom Tin #1653–#1661 (2 vai GPT · box · khoá tên · 2 lần đo · bảng phối hợp đặc tính ↔ GPT · PREFILL theo lớp · cổng đổi model) |
