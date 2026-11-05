# ALN-CONS-046 — Phiếu yêu cầu tư vấn: kế hoạch thử nghiệm gán lớp tự động cho vết trên cáp LineVue (ALN-EXP-029 v0.5)
ID: ALN-CONS-046 | Version: v0.1 | Status: DRAFT | Date: 2026-11-05
Loại: PHIẾU YÊU CẦU
Liên quan: [ALN-EXP-029](../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) v0.5 DRAFT · ALN-167 · QĐ 119 · QĐ 134 · QĐ 135 · FID-000 §3.15 N5 / N6 · SRS-S1-005
Nguồn được hỏi: GPT · Copilot (đã tư vấn các vòng trước — CONS-043 / 044) — nguyên văn trả lời ở `ALN-CONS-046/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 21 (05/11): "viết consutation request experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md".
     Phiếu tự đủ (CLAUDE.md: AI đã tư vấn trước → chỉ gửi tệp cần kiểm, tệp phải tự đủ). §1 = phần dán cho AI. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine — theo yêu cầu Andy: *"viết consultation request experiments/ALN-EXP-029…/README.md"*

### 1.1 Mục đích — chúng tôi muốn gì
Dự án tự gán nhãn lỗi dây cáp điện cao thế. Mục tiêu là **giảm công người gán nhãn**: máy tự tìm vết (box), **tự điền sẵn lớp lỗi**, người chỉ xác nhận / sửa. Thí nghiệm này chọn **kỹ thuật gán lớp tốt nhất cho từng lớp** trên vết đã biết vị trí, và xác định **lớp nào đủ tin để máy điền sẵn** (gọi là mức L2) thay vì để người chọn lớp (L1). Chúng tôi muốn bạn kiểm **kế hoạch thử nghiệm** trước khi chạy.

### 1.2 Hiện trạng — đã có gì
**Dữ liệu.**
- Ảnh khách hàng (gọi là **LineVue**): ảnh camera 1.920 × 1.080, cáp chạy **dọc** ảnh, quay theo các **lượt quay** (video). Không công khai.
- Chuẩn lớp theo chuyên gia Hydro-Québec (bài báo CableInspect-AD, NeurIPS 2024), **7 lớp**: broken strand · welded strand · bent strand · long scratch · crushed · spaced strand · deposit. Trên ảnh LineVue hiện chỉ gặp **4 lớp**: crushed · long scratch · deposit · welded (rất ít).
- Bộ Hydro công khai (CableInspect-AD, CC BY-NC-SA): 4.798 ảnh, 3 cáp, cáp chạy **ngang** ảnh, nhãn box + lớp do ≥ 4 chuyên gia; bộ chấm đã dùng = **236 đơn vị vết** (193 nhóm vết).

**Định nghĩa:**
- *Vết* = một box lỗi do người vẽ.
- *Box thước* = box người vẽ dùng làm đáp án. Thí nghiệm gán lớp **chấm trên crop quanh box thước**, tách hẳn khâu tìm vết.
- *Selective precision* = độ đúng trên phần máy không từ chối (`uncertain`).
- *Coverage* = tỉ lệ vết máy dám trả lớp.
- *Cận dưới KTC* = cận dưới khoảng tin cậy 95 % bootstrap theo lượt quay.

**Ba thước (đáp án) cho LineVue / Hydro:**
| Thước | Số vết theo lớp | Ai vẽ | Ghi chú |
|---|---|---|---|
| Gold E3 | 60: crushed 26 · long scratch 24 · deposit 7 · welded 3 | 1 người (Andy, chủ dự án), vẽ "mù" (không thấy máy) | 20 ảnh, 14 lượt quay; **không bao giờ train** |
| Q4 | 55: crushed 26 · long scratch 22 · deposit 7 | Andy, vẽ mù | 30 ảnh kho chưa dùng, khác cụm khung với E3 nhưng **cùng các lượt quay**; dùng làm thước, không train |
| **E3 + Q4 gộp** | crushed **52** · long scratch **46** · deposit 14 · welded 3 | | Luật dự án: **lớp < 30 vết → không được bật L2** (chỉ "ứng viên") |
| Hydro | 236 đơn vị vết, đủ 7 lớp | chuyên gia | thước mạnh, khác miền ảnh (cáp ngang, nền xanh) |

**Dữ liệu học có được (không phải thước):**
- Pilot: 25 ảnh LineVue, 82 box (crushed 33 · long scratch 39 · deposit 9 · welded 1), Andy vẽ. 2 ảnh bị loại vì cùng cụm khung với gold → còn 23 ảnh / 80 vết.
- Lô L01: 10 ảnh, 60 box (crushed 33 · long scratch 26 · deposit 1), Andy sửa từ nháp máy.

**Số đã đo (V0):**
| Kỹ thuật | Trên | Kết quả |
|---|---|---|
| GPT (model ngôn ngữ thị giác) zero-shot "M1": crop box + thẻ mô tả 7 lớp → 1 lớp hoặc `uncertain`, 3 lượt đa số | Hydro 236 vết | đúng **0,579**; theo lớp: spaced 68 / 81 · long scratch 22 / 24 · welded 11 / 17 · deposit 23 / 39 · broken 18 / 31 · **crushed 10 / 29** · **bent 2 / 15** |
| như trên | **Pilot LineVue 82 box** | đúng **44 / 82**; **crushed 0 / 33** (25 bị gọi "long scratch") · long scratch 38 / 39 nhưng GPT trả "long scratch" cho 65 box → **precision long scratch ≈ 0,58**; qua 3 lượt: 42 đúng ổn định · 29 **sai ổn định** · 11 đổi tên |
| GPT cách 2 ("M2"): hỏi thuộc tính hình học → luật suy lớp | Hydro | 0,252 — bỏ |
| RF-DETR Hydro 7 lớp dùng thẳng trên LineVue (không train lại) | LineVue | không có tín hiệu |
| DINOv2 + kNN (dự án trước, tập khác) | Hydro | ~0,70 — chỉ để định hướng |

→ Chúng tôi đã **quyết không gọi lại GPT M1** trên E3 + Q4: số pilot cho thấy không lớp nào đạt mức L2 (chủ dự án duyệt, tiết kiệm ~1,45 USD).

**Kế hoạch gốc hiện hành:** cold start = GPT zero-shot tìm vùng + người chốt; detector RF-DETR (khởi tạo từ checkpoint Hydro) là **ứng viên**, không phải nguồn chính bắt buộc. Thí nghiệm này là **khâu B (gán lớp)** của Stage 0 → kết quả quyết cấu hình lớp cho Stage 1 (người kiểm trên CVAT).

**Bối cảnh hình học (ảnh hưởng crop):** một quy ước vẽ mới vừa chốt (1 box / vùng vết liền mạch, chỉ xoay box khi vết xiên rõ — theo nhãn Hydro). Thước E3 / Q4 vẽ **trước** quy ước này: Andy xoay 22–48 % box và tách vết đứt thành nhiều box.

### 1.3 Vấn đề — đang phân vân gì
- **Lẫn crushed ↔ long scratch** là vấn đề chính trên LineVue: GPT gọi gần hết crushed là long scratch. Chưa biết kỹ thuật học từ ảnh LineVue (DINOv2-kNN, detector train trên pilot) có tách được hai lớp này không.
- Dữ liệu học rất ít (≈ 140 vết LineVue), do **một người** vẽ — cũng là người vẽ thước → nguy cơ học thói quen người vẽ, số đẹp giả.
- Thước E3 + Q4 cùng lượt quay với pilot (khác cụm khung) → không phải kiểm định độc lập theo video.
- Ngưỡng L2 (0,60 / 0,50) đặt trước khi biết phân bố lỗi → để `PROVISIONAL`.
- **Ngoài phạm vi:** khâu tìm vết (box) · mask · chọn model tìm vùng · train Stage 2.

### 1.4 Hướng chúng tôi đề xuất
| Mã | Kỹ thuật | Học từ | Lớp + độ tin cậy | Chi phí |
|---|---|---|---|---|
| K1 | GPT M1 | — | **không chạy lại** — dùng số pilot / Hydro ở 1.2 | 0 |
| **K2** | **DINOv2-small** embedding crop → **kNN k = 5** cosine, bỏ phiếu theo khoảng cách | ngân hàng mẫu: pilot 80 vết + L01 60 box (LineVue); Hydro: mẫu từ fold khác | tin cậy = tỉ lệ phiếu × độ gần; xa mọi mẫu (ngưỡng chọn trên pilot) → `uncertain` | 0 USD |
| **K3** | **RF-DETR đầu 4 lớp** (các model đã train trên 23 ảnh pilot, khởi tạo Hydro 1 lớp / Hydro 7 lớp / COCO) chạy trên crop quanh box thước (box + lề 50 %) → lớp của box điểm cao nhất có IoU ≥ 0,3 | pilot | tin cậy = điểm detector; không box → `uncertain` | 0 USD |
| **R7k** | RF-DETR khởi tạo Hydro 7 lớp **giữ nguyên đầu 7 lớp**, train tiếp pilot × 3 seed | Hydro + pilot | như K3 | 0 USD, ~18 phút GPU |
| Kết hợp | ≥ 2 kỹ thuật đồng ý → lớp đó, tin cậy cao; bất đồng → 2 ứng viên | — | | |
| K4 (để sau) | CLIP so crop với câu mô tả lớp | — | | cần tải 0,9 GB |
Đang nghiêng về: K2 (rẻ, học tăng dần khi có thêm nhãn Stage 1) — nhưng **chưa chọn**, chờ số.

### 1.5 Kế hoạch thử nghiệm — nhờ tư vấn kế hoạch này
- **Câu hỏi cần số:** (Q-a) theo từng lớp, kỹ thuật nào gán đúng nhất trên box thước; (Q-b) crushed ↔ long scratch nhầm bao nhiêu; từ chối có giảm lỗi không (đường độ đúng ↔ độ phủ); (Q-c) toàn chuỗi: vết máy tự tìm **và** đúng lớp bao nhiêu % (nháp tìm vùng có sẵn); (Q-d) cùng chiều trên Hydro không.
- **Chỉ số:** P / R / F1 theo lớp · macro-F1 · balanced accuracy · ma trận nhầm · coverage · selective accuracy · uncertain rate · ECE theo lớp · KTC bootstrap theo lượt quay · bỏ-một-lượt-quay (độ nhạy).
- **Mức ghi trước (theo lớp):**
  - **L2 (máy điền sẵn lớp):** trên E3 + Q4 gộp, lớp ≥ 30 vết **và** cận dưới KTC selective precision ≥ **0,60** **và** coverage ≥ **0,50** **và** cùng chiều trên Hydro.
  - **Kiểm kỹ:** hơn baseline (luôn đoán lớp đông nhất) nhưng chưa đạt L2 → điền sẵn kèm cờ + 2 ứng viên.
  - **Chưa dùng:** ≤ baseline → để trống.
  - L3 (tự chấp nhận) không xét ở đây.
- **Chọn siêu tham số:** k, ngưỡng `uncertain`, lề crop cố định trước hoặc chọn trên pilot (kiểm chéo theo lượt quay); thước E3 + Q4 **chấm một lượt**; gold E3 đã được đọc 6 lần trước (ghi sổ) → đây là lần 7.
- **Chống rò:** mẫu kNN / train chỉ từ pilot + L01, loại ảnh cùng cụm khung gold (máy chặn tự động); Hydro: mẫu / train từ fold khác.
- **Thử khô:** 2 vết mỗi kỹ thuật trên pilot.
- **Chi phí:** 0 USD API · ~30–50 phút GPU · người 0 phút.

### 1.6 Câu hỏi + khuôn trả lời
- **Q1 — Thiết kế so sánh:** chấm cả 3 kỹ thuật trên **crop box thước** (không qua khâu tìm vết) có công bằng không? Có thiên lệch nào cho K3 (detector chạy trên crop được cắt quanh box đúng) so với K2?
- **Q2 — Dữ liệu ít, cùng người vẽ:** ngân hàng kNN 140 vết do chính người vẽ thước tạo → rủi ro "học thói quen người vẽ". Có cách kiểm / giảm rủi ro này (vd chấm riêng phần Q4, so với cột Hydro, kiểm theo lượt quay) không? Có nên bỏ L01 khỏi ngân hàng vì L01 vẽ trên nền nháp máy (không mù)?
- **Q3 — crushed ↔ long scratch:** về hình ảnh, hai lớp này khác nhau chủ yếu ở bề rộng / độ sâu / hình dạng (theo bảng chuẩn Hydro). Embedding DINOv2 toàn cục trên crop có nhạy với khác biệt đó không, hay cần crop / chuẩn hoá khác (vd chuẩn hoá theo bề rộng sợi, crop dọc trục vết)? Có kỹ thuật 0 USD nào khác đáng thêm (vd linear probe trên DINOv2, prototype theo lớp, few-shot GPT có ảnh mẫu)?
- **Q4 — Mức L2:** luật "cận dưới KTC selective precision ≥ 0,60 và coverage ≥ 0,50, lớp ≥ 30 vết" có hợp lý để cho máy **điền sẵn** lớp (người vẫn xác nhận) không? Bạn sẽ đặt ngưỡng thế nào, theo chi phí sửa sai của người kiểm?
- **Q5 — Thước:** E3 + Q4 cùng lượt quay với dữ liệu học; ngoài ghi giới hạn, có cách thiết kế chấm nào tốt hơn trong khi chưa có video mới?
- **Q6 — Kết hợp kỹ thuật:** "≥ 2 đồng ý" có nên thay bằng cách hiệu chỉnh xác suất / stacking không, với cỡ mẫu này?
- **Q7 — Kế hoạch 1.5 còn thiếu / sai gì? Bạn sẽ làm khác thế nào?**

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| Claude (tư vấn thứ 3, không độc lập — cũng là người soạn README) + phản biện 5 ý Andy | 2026-11-05 | [ALN-CONS-046/claude_20261105_tu_van.md](ALN-CONS-046/claude_20261105_tu_van.md) · tổng hợp: chờ GPT / Copilot |
| Copilot | 2026-11-05 | nguyên văn [ALN-CONS-046/copilot_20261105.md](ALN-CONS-046/copilot_20261105.md) · tổng hợp [ALN-CONS-047](ALN-CONS-047_20261105_CONSULTATION_REPORT_TONG_HOP_EXP029_GAN_LOP.md) |
| GPT | 2026-11-05 | nguyên văn [ALN-CONS-046/gpt_20261105.md](ALN-CONS-046/gpt_20261105.md) · tổng hợp [ALN-CONS-047](ALN-CONS-047_20261105_CONSULTATION_REPORT_TONG_HOP_EXP029_GAN_LOP.md) |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-05 | Soạn phiếu theo README ALN-EXP-029 v0.5 (Andy phiên 21) |
