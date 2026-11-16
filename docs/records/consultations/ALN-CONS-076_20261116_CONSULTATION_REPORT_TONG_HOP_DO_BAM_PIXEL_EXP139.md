# ALN-CONS-076 — Báo cáo tổng hợp tư vấn: thiết kế EXP-139 đo "máy bám pixel" theo lớp (Grok + GPT) + thẩm định Claude
ID: ALN-CONS-076 REPORT | Version: v0.2 (câu 1 "chốt" §1 thay bằng §4 mục 2 — Andy Tin #1948) | Status: **APPROVED — QĐ 356** (Andy Tin #1949 "đồng ý" phương án §4 bản v0.2) → đã áp vào README EXP-139 v0.3 (README còn DRAFT, duyệt chạy cùng gói GT) · Copilot chưa trả lời | Date: 2026-11-16
Phiếu: [ALN-CONS-076 REQUEST](ALN-CONS-076_20261116_CONSULTATION_REQUEST_DO_BAM_PIXEL_EXP139.md) · README được kiểm: [EXP-139 v0.2](../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/README.md)
Nguyên văn: [Grok](ALN-CONS-076/grok_20261116.md) · [GPT](ALN-CONS-076/gpt_20261116.md) (GPT xác nhận đọc đúng README v0.2)
Yêu cầu: Andy Tin #1945 *"phân tích đánh giá Chỉnh các điểm P0 → duyệt README → chạy Hydro trước (tận dụng mask có sẵn) → xem số thực tế rồi mới quyết có làm đầy đủ LineVue hay không"* · Tin #1946 *"ok viết báo cáo phần grok và ý kiến phân tích đề xuất grok. còn thêm gpt"*
Hai bảng: dữ liệu = [DATASET_TABLE](../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (sheet A v0.4 — không đổi trong báo cáo này)

Ký hiệu: **V0** đã kiểm trên tệp / số dự án · **V1** suy từ số đo · **V3** ý kiến. ✅ nhận · ✗ bác · ◐ nhận một phần.

---

## 0. Kết luận 5 dòng
1. **Cả hai AI đồng ý hướng** (phủ vết trước, chất lượng có điều kiện sau; Hydro trước; `NO_VALID_MASK` không là âm) và **cùng phản đối** dùng ngưỡng V3 của Claude để cấp quyền tự điền mask (PREFILL) từ mẫu ≤ 15 vết / lớp.
2. **GPT sâu hơn rõ rệt** — bắt 3 lỗi thật Grok không thấy: (a) điều kiện **OR** ở mức TẠM là sai logic · (b) §3a chưa đủ để hai người code ra cùng số (thư viện skeleton · connectivity · mask rỗng · ghép fragment) · (c) Claude suy "LineVue không có vết 1–3 px" từ **trung vị** là chưa chứng minh (trung vị không nói đuôi phân phối).
3. **Grok có 1 lỗi nguyên tắc:** lọc thành phần nhỏ theo **diện tích vết Reference** → đáp án lọt vào bước xử lý dự đoán. Bác.
4. **Lộ trình Andy (Tin #1945) đứng vững** và được GPT củng cố: sửa P0 → duyệt → **Hydro trước** → **cổng xem số** → quyết LineVue. Thêm: Hydro chỉ là kiểm khả năng tương thích mask cũ với Spec mới, **không** suy ra LineVue (EXP-095).
5. **Phương án (§4):** README EXP-139 lên **v0.3** — 14 chỗ sửa; thời gian Andy giữ ≈ 150 phút, phần nào thiếu giờ bỏ trước đã ghi sẵn.

## 1. Đối chiếu từng câu — Grok ↔ GPT ↔ thẩm định Claude
| Câu | Grok | GPT | Thẩm định Claude (chứng cứ) | Chốt |
|---|---|---|---|---|
| **1** Reference Hydro: Andy xem mask chuyên gia → neo? | Có neo (P0) · khoanh mù **30–40 %** mỗi lớp rồi so | Có neo · tách **H-verify** (xem mask cũ) + **H-blind-audit** (tập con nhỏ, trải lớp / cáp) · thêm trường `reference_method` (LEGACY_VERIFIED · BLIND_REDRAW · HUMAN_CORRECTED · UNCERTAIN) · thiếu giờ thì bỏ blind trước, ghi `HUMAN_VERIFIED_LEGACY` | 30–40 % **mỗi lớp** = 4–6 vết / lớp → so theo lớp vô nghĩa (V1). GPT đúng hơn: tập con nhỏ, **so gộp**; 1 vết / 15 = 6,7 điểm % (GPT, V1) | ✅ GPT: H-blind ≈ 10 vết trải lớp + cáp, so gộp · `reference_method` · thiếu giờ bỏ trước |
| **2** Reference LineVue: Andy đã thấy EXP-099 / 138 | Chấp nhận · chỉ khoanh ROI · xáo thứ tự · ghi giới hạn | Chấp nhận · khoá Reference **trước** khi mở output máy · ẩn tên model / điểm · ghi `prior_exposure` + `current_run_blind = true`; `current_run_blind` ≠ `development_unseen` / `model_unseen` | Hai AI khớp; GPT thêm trường cụ thể, khớp FID-000 M5 | ✅ gộp cả hai |
| **3** §3a định nghĩa có tái lập không | Lọc thành phần < max(3 px², **5 % diện tích Reference**) · bề rộng sợi lấy đâu? · fragment cần điều kiện τ · τ ok | **Không xoá khỏi Reference**; lọc chỉ trong nhánh metric, báo phần bị loại · chốt **thư viện + phiên bản skeletonizer, connectivity 8, ảnh đầu vào** · nhánh = endpoint → junction, đo **geodesic** · mask / skeleton **rỗng** = quy ước rõ · fragment theo `instance_id + fragment_id`, báo cả tỉ lệ chiều dài tổng và tỉ lệ fragment · false_connection chỉ khi nối instance Reference độc lập · boundary F phải có công thức (hoặc NSD) · **phụ lục metric protocol + ví dụ kiểm thử nhỏ** | Grok lọc theo diện tích Reference = **GT lọt vào xử lý dự đoán** → ✗. "Fragment cần τ" của Grok **đã có** trong v0.2 ("bắt ≤ τ"). "Bề rộng sợi lấy đâu" đúng là thiếu → trung vị theo video (LineVue EXP-044 V0: cáp A 69 · B 56 · C 44 px). GPT đúng mọi điểm, cụ thể đến mức code được | ✅ GPT toàn bộ + bề rộng sợi theo video · ✗ Grok lọc theo Reference |
| **3b** τ | max(2 px, 0,1 sợi) hợp lý | Một τ có thể quá rộng (4,4–6,9 px ở sợi 44–69 px) → **báo độ nhạy nhiều τ** | GPT đúng: một τ duy nhất che sai số biên của vết mảnh | ✅ τ chính khoá trước + báo τ ∈ {2 px · 0,05 · 0,1 · 0,2 sợi} |
| **4** Nhóm bề rộng theo sợi | Đồng ý Claude | Đồng ý hướng **nhưng**: trung vị 0,35 sợi **không** chứng minh không có vết 1–3 px → báo **cả** `width_px` + `width_strand_ratio` + `sampling_scale`; cờ `ultra_thin_px` (1–3 px) báo riêng; khoá cách đo width (2 × distance transform trên skeleton, lõi, median + p10 / p90 / vết) | **Claude sai một nửa (V0):** phiếu câu 4 đặt giả thuyết từ trung vị — GPT đúng, chưa có histogram bề rộng LineVue. Grok đồng ý mà không kiểm | ✅ GPT · ghi Claude sai (§3) |
| **5** Ngưỡng BÁM ĐƯỢC / TẠM / KHÔNG | Không gán cứng khi ≤ 15 vết · nhãn mềm Khả quan / Trung bình / Yếu · ngưỡng cứng khi ≥ 30 vết | **Phản đối** dùng làm cổng PREFILL · báo n · median · p25 / p75 / p95 · KTC bootstrap theo video / cáp · nhãn **PROMISING / REVIEW_REQUIRED / NOT_RECOMMENDED** · **lỗi logic: TẠM dùng OR** (phủ ≥ 0,50 **hoặc** IoU ≥ 0,30) → engine phủ thấp mà IoU cao, hoặc phủ cao mà mask sai, đều thành TẠM | **OR là lỗi thật của Claude (V0, README §4).** Hai AI cùng hướng; nhãn GPT rõ nghĩa hơn ("dùng làm gì") | ✅ GPT · sửa OR → **báo 2 trục riêng**, nhãn chỉ để định hướng · quyền PREFILL do Andy quyết bằng QĐ sau khi xem số, có kiểm chứng độc lập trên video chưa dùng |
| **6** SPACED / BENT | Thêm: SPACED sai số rộng khe + tỉ lệ dài khe bắt · BENT góc lệch trục + dịch tâm sợi | Gọi là **RELATIONAL_GEOMETRY** (khác AREA_MASK) · Reference: 2 trục sợi + đường tâm khe / trục sợi + đoạn cong · metric: sai số khoảng cách trục · rộng khe p50 / p95 · tỉ lệ dài khe · khe giả / sai số đường tâm · góc tiếp tuyến **modulo 180°** · vị trí bắt đầu cong · đưa backlog, chưa bắt buộc | Hai AI cùng ý; GPT đủ để viết code sau. Hydro BENT chỉ 15 vết (V0) | ✅ phân loại RELATIONAL_GEOMETRY ngay · Q2 = **NOT_EVALUABLE** cho 2 lớp trong v0.3 · metric hình học vào backlog |
| **7** Q3 ổn định | Đủ mức tối thiểu · thêm gamma + khung kề | Tách **Q3a** độ nhạy tham số (một tham số mỗi lần, cố định box / input) và **Q3b** nhiễu đầu vào (sáng · gamma · resize · khung kề — báo riêng ảnh tổng hợp vs khung thật) · không đổi box cùng lúc · thiếu giờ làm Q3a trước, không tuyên bố ổn định theo ảnh | GPT đúng: ± 10 % chỉ là độ nhạy tham số | ✅ GPT · v0.3 làm Q3a; Q3b = P2 |
| **8** Q4 công sửa mask | Giữ 4 mức (giây tốn công, nhiễu) | Giữ 4 mức **+** giây thao tác thật (`active_seconds`) + đếm thao tác + `final_action` · Reference khoá trước khi xem mask máy | Trang vẽ EXP-113 v1.1 §4 đã có log giây / thao tác (V0) → **không tốn công Andy thêm** | ✅ GPT (máy tự ghi) |
| **9** Bỏ gì cho gọn | Hydro 10–12 vết ở lớp IoU thấp · Q3 chỉ 2–3 lớp · Q4 chỉ LineVue | Bảo vệ câu hỏi chính · bảng 150 phút: Hydro xác minh 55' · blind 15' · LineVue 55' · kiểm Reference 15' · Q4 10' · để sau: blind toàn diện · Q3b · metric hình học · clDice · lớp thiếu mẫu = NOT_AVAILABLE · **không** bỏ kiểm Reference | Q4 chỉ LineVue **đã có** trong v0.2 Bước 5 (V0). Gộp được hai bên | ✅ gộp: Hydro 10–12 vết lớp IoU thấp (BENT giữ 15) · Q3a 2–3 lớp · bảng 150' GPT |

## 2. Đánh giá chất lượng từng AI
| | Grok | GPT |
|---|---|---|
| Trả lời đủ câu | 9 / 9 | 9 / 9, xác nhận đọc đúng v0.2 |
| Bắt lỗi thật của Claude | 0 (đồng ý câu 4 khi Claude sai một nửa) | **3** (OR · §3a không tái lập · suy từ trung vị) |
| Sai nguyên tắc | 1 (lọc theo diện tích Reference) | 0 |
| Ý đã có sẵn trong README | 2 (fragment trong τ · Q4 chỉ LineVue) | 0 |
| Căn cứ ngoài | không | Metrics Reloaded · clDice (Shit et al. CVPR 2021) — chỉ hướng chọn metric, ghi rõ không chứng minh ngưỡng |
| Điểm mạnh riêng | lộ trình gọn (Andy trích), giảm mẫu lớp IoU thấp | đủ chi tiết để viết code + test; bảng phân bổ 150 phút |

## 3. Claude tự sửa
- **Phiếu câu 4 / README §3a:** lập luận "nhóm 1 / 2 / 3 px sai vì scratch LineVue trung vị 0,35 sợi" — đúng cho **phân tầng chính**, nhưng **không** chứng minh LineVue không có vết 1–3 px. Sửa: báo cả px và sợi + cờ `ultra_thin_px`; đo histogram trước khi kết luận.
- **README §4:** mức TẠM dùng OR — lỗi logic. Sửa: hai trục báo riêng.
- **README §4:** "BÁM ĐƯỢC (cho phép tự điền mask)" — gắn quyền vào ngưỡng V3 trên mẫu nhỏ, trái chính FID-000 M11 (≤ 29 vết = PRELIMINARY). Sửa: bỏ quyền khỏi tiêu chí.

## 4. Phương án đề xuất — README EXP-139 v0.3 (14 chỗ)
1. **§7 cổng sau Hydro** (lộ trình Andy Tin #1945): chạy Hydro → báo số → **Andy quyết** có làm LineVue và cỡ nào.
2. **§3 Bước 1 Hydro (sửa theo Andy Tin #1948 — RPT-038 T48):** **chỉ H-verify** — Andy verify mask chuyên gia theo Sổ v0.4 (đúng kiến trúc máy / người khác đề xuất → người verify); **bỏ khoanh mù** (đo neo của quy trình verify đã nằm ở EXP-113 B2 + đối chứng B1r, không lặp); trường `reference_method = LEGACY_VERIFIED`.
3. **§3 Bước 1 LineVue (sửa theo Tin #1948):** Reference = Andy **verify đề xuất từ nguồn KHÁC engine đang chấm** (chấm SAM 3 → Reference từ khối pixel đã verify; chấm khối pixel → Reference từ SAM 3 đã verify; giống FID-000 M4 "mask của bản đang chấm không làm đáp án") · ghi `machine_assisted` + nguồn đề xuất + hash · khoá Reference trước khi mở output engine đang chấm · `prior_exposure` (EXP-099 / 138). Giới hạn ghi rõ: Reference thiên về hình dạng của nguồn đề xuất kia.
4. **§3a phụ lục metric protocol:** thư viện + phiên bản skeletonizer · connectivity 8 · nhánh endpoint → junction, chiều dài geodesic · quy ước mask / skeleton rỗng · không xoá gì khỏi Reference; lọc nhiễu dự đoán < (0,1 sợi)² **chỉ trong nhánh metric**, báo phần bị loại · fragment theo `instance_id + fragment_id` · false_connection chỉ khi nối instance Reference độc lập · boundary F có công thức (dung sai τ) · **ví dụ kiểm thử nhỏ** (canary) cho từng chỉ số.
5. **§3a bề rộng sợi** = trung vị theo video (LineVue EXP-044; Hydro đo cùng cách).
6. **§3a τ:** τ chính khoá trước + báo độ nhạy τ ∈ {2 px · 0,05 · 0,1 · 0,2 sợi}.
7. **§3a bề rộng vết:** `width_px` + `width_strand_ratio` + `sampling_scale` + cờ `ultra_thin_px`; cách đo khoá (2 × distance transform trên skeleton lõi, median + p10 / p90 / vết).
8. **§4 bỏ quyền PREFILL khỏi tiêu chí:** báo n · median · p25 / p75 / p95 · KTC bootstrap theo video / cáp · biểu đồ từng vết; **hai trục** (phủ vết · chất lượng) báo riêng — bỏ OR; nhãn định hướng PROMISING / REVIEW_REQUIRED / NOT_RECOMMENDED; quyền tự điền mask = QĐ Andy + kiểm chứng trên video chưa dùng.
9. **SPACED_STRAND / BENT_STRAND = RELATIONAL_GEOMETRY:** Q2 = NOT_EVALUABLE trong v0.3; metric hình học (GPT bảng Q6) vào backlog.
10. **Q3 → Q3a** (độ nhạy tham số, một tham số mỗi lần, cố định box) trên 2–3 lớp đại diện (một mảng + LONG_SCRATCH); **Q3b** (sáng / gamma / khung kề) = P2.
11. **Q4:** giữ 4 mức + `active_seconds` + đếm thao tác + `final_action` (trang vẽ tự ghi).
12. **Mẫu Hydro:** 10–12 vết ở LONG_SCRATCH / SPACED (IoU thấp đã rõ, EXP-099); BENT giữ 15 (hết vết); lớp thiếu mẫu = NOT_AVAILABLE.
13. **Bảng thời gian 150 phút** (GPT) vào §3, thứ tự bỏ khi thiếu giờ: H-blind → Q4 → (không bỏ kiểm Reference).
14. Lịch sử + QĐ mới + sổ cái; báo cáo này lên v1.0 sau khi Copilot trả lời (nếu có).

**Không theo:** lọc thành phần theo diện tích Reference (Grok) · khoanh mù Hydro — cả 30–40 % (Grok) lẫn tập con ≈ 10 vết (GPT / Claude v0.1) — bỏ theo Andy Tin #1948 · nhãn "Khả quan / Trung bình / Yếu" (thay bằng nhãn GPT nói rõ dùng làm gì).

## 5. Câu hỏi cho Andy
1. Duyệt phương án §4 (14 chỗ) để Claude sửa README EXP-139 lên v0.3? **Khuyến nghị: duyệt.**
2. Chờ Copilot trả lời CONS-076 trước khi sửa? **Khuyến nghị: không chờ** — Grok + GPT đã phủ đủ 9 câu, GPT bắt các lỗi chính; Copilot (nếu có) kiểm bản v0.3.

## 6. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 APPROVED | 2026-11-16 | **QĐ 356** (Andy Tin #1949 "đồng ý") — ghi trạng thái theo Andy Tin #1952 |
| v0.2 DRAFT | 2026-11-16 | Andy Tin #1948 phản biện "vì sao phải vẽ mù" → §4 mục 2–3 sửa: bỏ khoanh mù Hydro (Andy verify mask chuyên gia) · LineVue verify chéo nguồn (khối ↔ SAM 3). RPT-038 T48 |
| v0.1 DRAFT | 2026-11-16 | Tổng hợp Grok + GPT + thẩm định Claude (Andy Tin #1945–#1946). Copilot chưa trả lời |
