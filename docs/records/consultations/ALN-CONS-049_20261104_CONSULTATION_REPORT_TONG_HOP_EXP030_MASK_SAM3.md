# ALN-CONS-049 — Tổng hợp tư vấn: mask SAM 3 cho vết LineVue — mask để làm gì, đo thế nào (ALN-EXP-030 v0.3 → v0.4)
ID: ALN-CONS-049 | Version: v0.3 | Status: DRAFT | Date: 2026-11-04
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-048](ALN-CONS-048_20261104_CONSULTATION_REQUEST_EXP030_MASK_SAM3.md) v0.1 · [ALN-EXP-030](../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) v0.3 DRAFT · ALN-168 · QĐ 119 / 133 / 134 · FID-009 (D13.g) · slide 1 James ô 4
Nguồn tư vấn: Claude (phân tích riêng, §0) · Copilot · GPT — nguyên văn ở `ALN-CONS-048/` (không sửa); phân tích từng ý: `claude_phan_tich_copilot_20261104.md` · `claude_phan_tich_gpt_20261104.md`
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 22 (04/11, UTC−5): "viết ý tưởng phân tích của riêng claude ở phần đầu và cả phần pilot mới ở trên vào báo cáo phân tích tổng hợp trước."
     (đọc: "pilot mới" = kế hoạch pha mới Claude đề xuất sau khi đọc Copilot — claude_phan_tich_copilot_20261104.md §4). GPT trả lời đã có trong
     Andy_Note/GPT.md → chép nguyên văn gpt_20261104.md; tổng hợp GPT ở v0.2. -->

## 0. Phân tích riêng của Claude (viết trước khi tổng hợp GPT)
⚠️ Claude soạn phiếu → dễ bênh mình. Mức: **V0** đã kiểm trên tệp / code · **V1** suy từ số đo · **V3** ý kiến.

> **Đính chính v0.3 (sau GPT vòng 2 + đo trong phiên — [ALN-RPT-022](../reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/README.md) §1):** ý 3 dưới — "2–5 px" là giả định lúc viết, nay đo V1: trung vị 2,5 px (32 vết pilot); "ô mask ≈ 7–8 px" (V3) → thật **6,67 px ngang** (V0: processor ép méo về 1.008 × 1.008, mask thô 288). "Crop + phóng bắt buộc" hạ thành **giả thuyết mạnh phải đo** (nhánh A / B / C). Kế hoạch cuối: RPT-022.

### 0.1 Bảy ý chính
1. **Mask không phải đích — công người mới là đích (QĐ 119).** Kế hoạch v0.3 hỏi "mask có đẹp không" (Đ / S / H), không hỏi "mask có bớt giây / thao tác của người duyệt không". Mọi pha phải trả lời câu sau.
2. **Theo chữ ô 4 slide James ("Box prompt → mask → OBB") và nhãn chuyên gia Hydro (3.864 box, 0 mask — V0), mask trước hết là bước trung gian ra OBB (U1).** Mask pixel giao khách (U2) chưa có yêu cầu nào trong nguồn; cần hỏi khách một câu đóng: *"Do you need pixel masks of each defect as a deliverable, or are (oriented) boxes with class sufficient?"*
3. **SAM 3 đang "nhìn" vết ở độ phân giải quá thấp (V0 — phát hiện mới, phiếu và Copilot chưa nêu).** `autoline.dai_cap.Sam3Box` đưa **cả ảnh 1.920 × 1.080** vào processor, `models/sam3/processor_config.json` `target_size: 1008` → ảnh co ×0,525. Vết long scratch rộng 2–5 px còn **~1–2,6 px** trước khi tô; bộ giải mask của họ SAM thường ra ở ¼ độ phân giải đầu vào (V3 — chưa kiểm riêng SAM 3) → một ô mask ≈ 7–8 px ảnh gốc, **rộng hơn cả vết**. Hệ quả: (a) "tô cả sợi" / mất vết của dự án trước có thể một phần do **cỡ đầu vào**, không chỉ do SAM 3 kém với vật mảnh; (b) **SAM 3 phải chạy trên crop quanh box, phóng to**, trước khi kết luận gì về chất lượng mask. Dải cáp (vật to) không bị ảnh hưởng — vì vậy số 0,96–0,99 cũ không mâu thuẫn.
4. **U1 có giới hạn cơ chế (V1):** máy hay vẽ 2–3 box ngắn trong 1 vết dài (EXP-034 Hình 2). SAM 3 tô **theo từng box nháp** chỉ sửa bề rộng / góc, không sửa **độ dài / gộp** → cần bước gộp box cùng trục và **đối chứng không-SAM** (chỉ gộp + co hình học) để tách công của SAM khỏi công của bước gộp.
5. **QĐ 133 làm giảm giá trị "xoay" của OBB (V1):** quy ước mới chỉ xoay khi vết xiên rõ (Hydro 94 % long scratch lệch ≤ 5°). Vậy lợi ích chính của U1 trên nhãn mới là **co bề rộng + đúng độ dài**, không phải góc. Thước E3 / Q4 vẽ theo quy ước cũ (xoay 22–48 %) → so khớp OBB với 31 box xoay cũ = khớp quy ước đã bỏ.
6. **N3 của Andy (SAM 3 tô nhầm chấm đen / deposit / rỗ) ảnh hưởng cả U1:** mask lệch về chấm đen → OBB lệch theo. Không đo được bằng máy khi không có mask đáp án → cần proxy máy (độ tròn cao trong box long scratch, tâm mask lệch trục box, cường độ tối hơn trung vị box rõ rệt) **+ kiểm nhanh có mục tiêu** (box OBB đổi nhiều nhất), không cần Đ / S / H diện rộng.
7. **N5 / N6 của Andy (mask loang · "nước đổ chỗ trũng") nhắm vào vùng mù của thước hiện tại:** vết li ti người không vẽ thì E3 / Q4 không có → recall của chúng không đo được, nên "localization ổn" (R tâm 0,82) chỉ đúng với vết đã vẽ. Hướng vùng (bản đồ bất thường, watershed, gộp hình thái) giống cách **NDT thẩm thấu chất chỉ thị (PT)** đánh giá *chỉ thị* thay vì từng vết. Cần **thước vùng** riêng — không làm trong EXP-030.

### 0.2 Claude trả lời ngắn Q1–Q18 của phiếu
| Q | Trả lời (Claude) | Mức |
|---|---|---|
| Q1 | U1 trước; U2 chờ khách trả lời câu đóng ở §0.1 ý 2; U3 → EXP-030B | V3 |
| Q2 | OBB = `minAreaRect` trên hợp các mảnh mask sau khi bỏ mảnh < 1 % diện tích box; **giữ box gốc** nếu: mask phủ < 5 % box · OBB > 1,5 × diện tích box · trục OBB lệch trục box > 15° khi box không xoay — ghi trước | V3 |
| Q3 | (nếu U2) chỉ pixel vết nhìn thấy, mỗi vệt rời một mảnh, không tô sợi / box / chấm đen trong box — quy ước của dự án (Hydro không có mẫu); tiền lệ: các bộ vết nứt mặt đường (vd CrackForest, DeepCrack) vẽ pixel đường nứt | V3 |
| Q4 | Vết mảnh: **F1 có dung sai 2 px** hoặc clDice (code `masks.cldice` đã có — V0); vết mảng (crushed / deposit): IoU + boundary IoU (`score.boundary_iou` — V0) | V3 |
| Q5 | Rủi ro cao với vệt mờ; giảm bằng **crop + phóng** (ý 3) trước tiên, rồi P2 điểm dương; nếu bật multimask thì luật chọn (dài, mảnh, dọc trục box) **chốt trước** | V3 |
| Q6 | Proxy "tô nhầm vật": độ tròn mask, độ lệch tâm khỏi trục box, độ tối tương đối; kiểm proxy trên ~20 box người đánh dấu | V3 |
| Q7 | Prompt chữ / concept tìm vết sót: thí nghiệm riêng, chấm trên ảnh người **rà toàn ảnh** (không dùng E3 / Q4 vì thiếu vết li ti) | V3 |
| Q8 | ~10–12 vết × 2 điều kiện, đối trọng AB / BA, cách ≥ 1 ngày, giây active CVAT + thao tác, "xoá vẽ lại" tính cả thời gian quyết định; một người → chỉ thấy chênh lớn (≥ ~30 %) | V3 |
| Q9 | long scratch: **không mask** (chỉ box / OBB) cho tới khi U2 được yêu cầu · crushed / deposit (mảng): công cụ click tương tác có thể rẻ nhất · điền sẵn (i) chỉ khi tỉ lệ nhận nguyên cao | V3 |
| Q10 | Hai vai khác nhau: **U1 chạy trước người** (tinh chỉnh nháp box) · **U2 chạy sau khi duyệt box** (tránh tô theo box sai) | V3 |
| Q11 | v0.4 theo §4 (đã sửa theo Copilot) | — |
| Q12 | Pha 1a box gold = kiểm tính thuần (rò: box vừa prompt vừa đáp án); quyết ở Pha 1b trên **box nháp**: +0,10 tuyệt đối R @ 0,5 trên cả E3 và Q4, P không giảm, hơn đối chứng hình học | V3 |
| Q13 | Chưa hỏi: (a) **độ phân giải đầu vào SAM 3** (ý 3); (b) QĐ 133 đổi quy ước → thước cũ lệch nhãn mới (ý 5); (c) gộp box ngắn (ý 4) | V0 / V1 |
| Q14 | Hợp lý về nguyên lý (đích dày hơn cho vật mảnh) nhưng cần dữ liệu mask tốt; rủi ro học kết cấu sợi | V3 |
| Q15 | So 3 đích trên cùng ảnh pilot: box · **dải tổng hợp từ trục box người vẽ** (không cần SAM) · mask SAM 3 (crop + phóng); chấm bằng box suy ra trên E3 / Q4 — EXP-030B | V3 |
| Q16 | EXP-030 ghi sẵn: độ lấn ngoài vết (px), tỉ lệ "tô cả sợi", số mảnh — rẻ, dùng lại cho 030B | V3 |
| Q17 | Khả thi để thử: bản đồ bất thường học trên ảnh LineVue **lành** (kho có thư mục good / anomaly — V0 qua `leak_guard.lv_clusters`) → vùng; cần **thước vùng** (người khoanh vùng hư trên ~20 ảnh) | V3 |
| Q18 | Cấu trúc đánh giá chỉ thị PT (dạng đường / dạng tròn, gộp chỉ thị gần nhau, ngưỡng kích thước) khớp tinh thần QĐ 133 Q1; tham chiếu cấu trúc: ISO 3452 (PT), ISO 23277 (mức chấp nhận chỉ thị PT) — chỉ cấu trúc, không áp số | V3 |

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn | Trạng thái |
|---|---|---|
| Claude | §0 tệp này | viết trước tổng hợp GPT |
| Copilot | [copilot_20261104.md](ALN-CONS-048/copilot_20261104.md) · phân tích từng ý: [claude_phan_tich_copilot_20261104.md](ALN-CONS-048/claude_phan_tich_copilot_20261104.md) | đã tổng hợp (§2.2) |
| GPT | [gpt_20261104.md](ALN-CONS-048/gpt_20261104.md) · phân tích từng ý: [claude_phan_tich_gpt_20261104.md](ALN-CONS-048/claude_phan_tich_gpt_20261104.md) | đã tổng hợp (§2.3, v0.2) |

## 2. Phân tích từng báo cáo
### 2.1 Claude
Xem §0. Điểm riêng chưa nguồn nào nêu: **độ phân giải đầu vào SAM 3** (V0) · giới hạn gộp của U1 · QĐ 133 làm giảm giá trị xoay · thước vùng cho vết li ti.

### 2.2 Copilot (chi tiết: claude_phan_tich_copilot_20261104.md)
- **Đúng:** tách U1 / U2 / U3 theo người dùng cuối · **U1 mục tiêu chính** · Đ / S / H không phải thước · không dùng mask SAM 3 trực tiếp làm đích học · U3 → **EXP-030B** · thứ tự U1 >> U2 >> U3.
- **Thiếu / sai:** bỏ trống 11 / 18 câu (đúng các nghi ngờ N2, N3, N6 của Andy) · không thấy vấn đề gộp box ngắn · Pha 1 box gold → OBB bị rò, không nêu · luật "> 10 %" mơ hồ (tương đối hay tuyệt đối) · "localization khá ổn" chỉ đúng với vết đã có trong thước · trích các bài crack / vessel không tên.

### 2.3 GPT (chi tiết: claude_phan_tich_gpt_20261104.md — 31 ý)
- **Đầy đủ nhất:** trả lời 18 / 18 câu, có nguồn ngoài (SAM 3 · clDice · Boundary IoU · MVTec AD · PatchCore · ISO 3452-1 — Claude chưa mở, V3), có mức tin cậy theo kết luận.
- **Lấy:** OBB = trục chính robust + đầu mút theo percentile (thay `minAreaRect` đang dùng ở `m3.py` — V0) · quy ước mask `defect_group_id` + nhiều mảnh + `mask_uncertain` · clDice + tolerance-band δ = 1 / 2 / 3 px · 7 nhãn lỗi mask (Pha 2) · đo công bằng hai nhóm vết tương đương, pilot ước phương sai trước · 70 / 40 / 15 chỉ là số mô tả · danh sách metadata lưu (Q16) · tách lỗi **trong ROI** (tô nhầm) với **ngoài ROI** (bỏ sót).
- **"Đổ nước" (Q17): khả thi, giữ riêng — là *anomaly localization*** (ảnh lành → học nền → bản đồ bất thường → gom vùng → người xác nhận), không phải SAM 3; nhãn `anomaly_region` tách khỏi `defect_instance`; không thay chuẩn long scratch Hydro. Mức tin cậy GPT tự ghi: **thấp** cho "giảm công" → cần thí nghiệm. Andy: *"ý tưởng này được ủng hộ nhưng cần phải có thử nghiệm riêng"* → backlog **ALN-179** (Backlog, chỉ kế hoạch).
- **Không đồng ý / thiếu:** (a) Q12 đòi vẽ OBB tham chiếu mới + không đặt ngưỡng trước baseline — ta đã có đề xuất độc lập (nháp U2-gộp), đáp án vẽ mù (E3 / Q4 không làm prompt) và baseline (E3 0,378 · Q4 0,17) → ghi trước ngưỡng được; (b) coi crop phóng là tuỳ chọn — chưa biết số V0 đầu vào 1008 px; (c) không có đối chứng gộp hình học; (d) câu đóng gửi James dính chữ Hebrew "בלבד" → viết lại tiếng Anh; (e) quy lỗi "Claude gắn 'đổ nước' với SAM 3" — phiếu N6 không gắn SAM 3; PT là ý Andy.

## 3. So sánh
| Chủ đề | Claude | Copilot | GPT | Chốt đề xuất |
|---|---|---|---|---|
| Mục tiêu EXP-030 | U1 | U1 | U1 | **U1** (3 / 3) |
| Đ / S / H 230 ô · cổng 70 / 40 / 15 | bỏ | bỏ | bỏ; số mô tả | **bỏ** (3 / 3) |
| U3 (mask làm đích học) | EXP-030B | EXP-030B | EXP riêng, 3 nhánh cùng fold | **ALN-178** (3 / 3) |
| "Đổ nước" / vết li ti | thước vùng riêng | không trả lời | khả thi, anomaly localization, EXP riêng | **ALN-179** (Andy ủng hộ, cần thử riêng) |
| Mask → OBB | `minAreaRect` + luật giữ box | — | trục robust + percentile | **GPT** |
| Độ phân giải SAM 3 | crop phóng **bắt buộc** (V0: 1008 px) | — | crop phóng tuỳ chọn, ghi ánh xạ | **Claude** + điều kiện GPT (chọn tỉ lệ trên pilot) |
| Gộp box ngắn + đối chứng hình học | có | — | — | **Claude** |
| Luật quyết U1 | +0,10 tuyệt đối E3 và Q4, P không giảm, hơn đối chứng | "> 10 %" | chưa đặt; cổng = không giảm R + giảm thao tác | **Claude** cho EXP-030; cổng vận hành (thời gian) ở lô Stage 1 sau |
| Kiểm lỗi mask | ≤ 10 phút có mục tiêu | bỏ | 30–40 mask, 7 nhãn | **GPT** (~15 phút, mô tả) |
| Đo công (nếu U2) | cùng vết, cách ngày | time-to-fix | hai nhóm vết tương đương, A / B / C | **GPT** |
| Mask trước / sau duyệt box | U1 trước · U2 sau | — | U2 sau · U1 nội bộ trước | **U1 trước · U2 sau** (2 / 3) → trả lời D13.g |
## 4. Phương án tốt nhất (đề xuất v0.4 — gộp Claude + Copilot + GPT; chưa sửa README)
| Pha | Làm gì | Người | Luật ghi trước |
|---|---|---|---|
| 0 | Andy chọn mục đích mask (3 / 3 nguồn khuyên **U1 chính**); gửi James câu đóng A / B (bản tiếng Anh ở `claude_phan_tich_gpt_20261104.md` §1 ý 4) | vài phút | — |
| 1a | Box gold → SAM 3 **trên crop phóng to** (so với cả ảnh 1008) × P1 / P2 → OBB (**trục robust + percentile**, GPT): **kiểm tính thuần** (mất vết, tràn, tô cả sợi, nhiều mảnh, proxy tô nhầm vật) + lưu đủ metadata Q16 (GPT) | 0 | không quyết gì |
| 1b | **Nháp U2-gộp** (E3: EXP-027 seed 0 · Q4: cấu hình khoá QĐ 125) → 3 nhánh: (i) thô · (ii) **đối chứng hình học** (gộp box cùng trục + co bề rộng) · (iii) **SAM 3 → OBB** (+ gộp) → R / P @ 0,5 (IoU đa giác), số box | 0 | (iii) thắng khi R @ 0,5 **+0,10 tuyệt đối trên cả E3 và Q4**, P không giảm, **và hơn (ii)** |
| 2 | 30–40 mask phân tầng, 7 nhãn lỗi GPT (`correct_target` · `wrong_object` · `over_segment_strand` · `missed_scratch` · `fragmented` · `empty` · `uncertain`), ưu tiên box OBB đổi nhiều (N3) | ~15 phút | mô tả, không cổng; chỉ khi 1b đạt |
| 3 | Chỉ khi khách chọn B: A vẽ từ đầu / B sửa pre-fill / C click tương tác (kiểm CVAT local trước) — hai nhóm vết tương đương | ~20–30 phút | không kết luận từ Đ / S / H |
| ALN-178 | Mask làm đích học (U3): box · dải tolerance từ trục box người vẽ · mask SAM 3 (crop) — cùng fold | sau | README riêng |
| ALN-179 | "Đổ nước" — anomaly localization: ảnh lành → bản đồ bất thường → gom vùng (morphology; watershed sau) → `anomaly_region`; kiểm nguồn ảnh lành theo QĐ 92 | sau | README riêng |
Chi phí: 0 USD · GPU ~10–20 phút · Andy ~15 phút (Pha 2, chỉ khi 1b đạt) + Pha 3 chỉ khi khách cần mask. Gold E3 đọc **một lượt** (lần 8, sau EXP-029 lần 7).

## 5. Không nhận
- **Đ / S / H 230 ô** (v0.3) — đo sở thích, không đo công người (3 / 3 nguồn).
- **So OBB máy với 31 box xoay làm bằng chứng U1** — rò + quy ước cũ; chỉ kiểm tính thuần.
- **Luật "R @ 0,5 tăng > 10 %"** (Copilot) — mơ hồ; thay bằng +0,10 tuyệt đối.
- **Dùng mask SAM 3 trực tiếp làm đích học** — tô cả sợi → model học sợi (Claude + Copilot).
- **P3 điểm âm** lần này — chưa có lý do trước khi biết crop + phóng giải được tràn sợi hay không (GPT: chỉ khi P2 thất bại trong nhóm định trước).
- **`minAreaRect` trên mọi pixel mask** (đang ở `m3.py`) — dễ phình vì một chấm đen xa trục (GPT).
- **Vẽ thêm OBB tham chiếu mới cho lượt đầu** (GPT Q12) — đề xuất độc lập + đáp án vẽ mù đã có.
- **Dùng vùng bất thường thay nhãn lớp** — giữ `anomaly_region` tách `defect_instance` (GPT).

## 6. Việc tiếp theo
1. ~~Claude: tổng hợp GPT → v0.2~~ XONG.
2. **Andy:** chọn mục đích mask (Pha 0) · có hỏi khách câu U2 không.
3. **Claude:** sau Andy quyết → README **EXP-030 v0.4** DRAFT (§4) → Andy duyệt (QĐ 109) → chạy.
4. Đã ghi backlog (Backlog, chỉ kế hoạch, chờ Andy "làm"): **ALN-178** EXP-030B (U3) · **ALN-179** "đổ nước" (anomaly localization).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 DRAFT | 2026-11-04 | Đính chính §0 ý 3 theo số đo trong phiên (RPT-022 S1–S5) + GPT vòng 2 (`ALN-CONS-048/gpt_v2_20261104.md`); kế hoạch cuối chuyển sang ALN-RPT-022 |
| v0.2 DRAFT | 2026-11-04 | Andy: "ý tưởng này được ủng hộ nhưng cần phải có thử nghiệm riêng. Hướng 'đổ nước' có khả thi không? … đọc phân tích chi tiết từng dòng gpt. cho tôi báo cáo." → §2.3 GPT (31 ý, tệp phân tích riêng) · §3 bảng 3 nguồn + chốt đề xuất · §4 gộp (OBB robust, 7 nhãn lỗi, Pha 3 A / B / C) · §5 thêm 3 dòng · backlog ALN-178 / 179 |
| v0.1 DRAFT | 2026-11-04 | Andy: "viết ý tưởng phân tích của riêng claude ở phần đầu và cả phần pilot mới ở trên vào báo cáo phân tích tổng hợp trước" — §0 phân tích riêng Claude (7 ý + Q1–Q18; **phát hiện V0: SAM 3 nhận cả ảnh co về 1008 px**) · Copilot tổng hợp · §4 kế hoạch pha mới · GPT chép nguyên văn, tổng hợp ở v0.2 |
