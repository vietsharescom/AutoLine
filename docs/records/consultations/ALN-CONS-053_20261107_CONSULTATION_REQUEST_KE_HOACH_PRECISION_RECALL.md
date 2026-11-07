# ALN-CONS-053 — Phiếu yêu cầu tư vấn: kế hoạch tăng precision + recall nháp tự gán nhãn vết cáp LineVue (ALN-RPT-032)
ID: ALN-CONS-053 | Version: v0.1 | Status: DRAFT | Date: 2026-11-07
Loại: PHIẾU YÊU CẦU
Liên quan: [ALN-RPT-032](../reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) v0.1 DRAFT · [ALN-REF-013](../references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md) v2.0 (bối cảnh — gửi kèm) · [ALN-EXP-044](../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) · [ALN-RPT-029](../reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) · QĐ 119 · QĐ 161 · QĐ 164
Nguồn được hỏi: GPT · Copilot — nguyên văn trả lời lưu ở `ALN-CONS-053/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 27 (07/11): "mỗi lần cần tư vấn ngoài hoặc đổi phiên của gpt thì dùng 1 link tổng quan nói về dự án và cập nhật đến hiện nay kết quả thế nào … sau đó dán phần tư vấn vào cho tôi link consultation request cho vấn đề này …ALN-RPT-032…/README.md".
     Cách gửi: phiên AI mới → dán toàn bộ ALN-REF-013 v2.0 trước → rồi dán §1 phiếu này. §2 = ghi chú nội bộ, KHÔNG gửi. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI — SAU KHI đã dán tệp bối cảnh ALN-REF-013)
Ai soạn: Claude AutoLine, theo yêu cầu chủ dự án: *"báo cáo dự kiến toàn bộ kế hoạch cải tiến precision và tăng recall"* → nhờ tư vấn ngoài phản biện kế hoạch.

### 1.1 Mục đích: chúng tôi muốn gì
Nháp máy (box vết trên cáp LineVue) hiện **precision rất thấp**, recall trung bình, nên người duyệt phải xoá rất nhiều box sai. Chúng tôi có một kế hoạch 4 luồng để tăng precision + recall (§1.4). Chúng tôi cần bạn:
- (a) phản biện **thứ tự ưu tiên** và **cái gì thiếu**;
- (b) cho **chi tiết kỹ thuật cụ thể** cho từng bước (số ảnh, mẫu âm, cỡ đầu vào, ngưỡng, cách đo);
- (c) nói **mức kỳ vọng thực tế** với dữ liệu và phần cứng này.

Đích đề xuất (chưa chốt): precision thật ≥ 0,60 · R tâm ≥ 0,90 · công người ≤ 50 % so với vẽ tay.

### 1.2 Hiện trạng (số V0 — bối cảnh đầy đủ ở tệp ALN-REF-013 đã dán)
**Nháp hiện tại (pipeline v0):**
- dải cáp (Qwen + SAM 3) → GPT v2.3 zero-shot ∪ RF-DETR Small **1 lớp** (khởi tạo Hydro, học 23 ảnh LineVue) → gộp, top 7, lọc dải cáp → **gộp vết dài 0,5 sợi** (mới, 07/11).
- Lớp do người gán; chưa có mask.

**Số trên thước Q4** (30 ảnh, 55 vết, 3 seed; IoU 0,3 là số chính cho LineVue):

| Nháp | P @ 0,3 | R @ 0,3 | P @ 0,5 | R @ 0,5 | R ghép tâm | Box / ảnh | Thao tác người / ảnh (kéo sửa · **xoá** · vẽ thêm) |
|---|---|---|---|---|---|---|---|
| chưa gộp | 0,113 | 0,388 | 0,049 | 0,170 | 0,818 | 6,38 | 5,91 (0,79 · **4,79** · 0,33) |
| + gộp 0,5 sợi | **0,148** | **0,424** | 0,055 | 0,158 | 0,776 | 5,33 | **4,90** (0,64 · **3,84** · 0,41) |

**Các số khác:**
- RF-DETR 1 lớp khởi tạo Hydro, học ~20 ảnh LineVue (out-of-fold, pilot): R @ 0,3 0,56 · P 0,28. Khởi tạo COCO chỉ R 0,35.
- Gold E3 (IoU 0,5): 142 box nháp = 23 khớp · 47 đúng chỗ sai hình · **59 box sai thật** · 11 bất định.
- Lô Stage 1 L01 (10 ảnh): người loại 10 box nháp, lý do **dirt 8** · background 1 · texture 1.
- Model RF-DETR học **chỉ Hydro** chạy trên **cả ảnh** LineVue: bắn bu-lông / kẹp (444 box deposit, 442 không trúng vết). Pipeline v0 có lọc dải cáp nên trường hợp này ít gặp hơn, nhưng **chưa đo bao nhiêu box sai nằm trên phụ kiện trong dải**.

**Dữ liệu học LineVue:** pilot 25 ảnh + L01 10 ảnh + 36 ảnh cách ly được phép học + E2 ~10 ảnh → **79 ảnh** dự kiến cho bộ train v1. Có ~2.000 ảnh LineVue chưa nhãn.

### 1.3 Vấn đề: 4 nguyên nhân chúng tôi thấy (hãy phản biện)
| # | Nguyên nhân | Bằng chứng |
|---|---|---|
| N1 | **Box sai thật** (bụi / bẩn, bóng, khe giữa sợi, kết cấu bề mặt, phụ kiện) | sau gộp vẫn còn **3,84 xoá / ảnh ≈ 78 % thao tác**; L01 dirt 8 / 10 |
| N2 | **Đúng chỗ, sai hình** (cắt / gộp vết dài khác người vẽ) | E3 47 / 142; đã giảm phần nào nhờ gộp 0,5 sợi + IoU 0,3 |
| N3 | **Model học quá ít ảnh LineVue** (~20) | khởi tạo Hydro thay COCO (cùng ~20 ảnh LineVue): R @ 0,3 0,35 → 0,56 — **không phải** tác dụng của số ảnh; model Hydro chạy thẳng (0 ảnh LineVue) hỏng (R tâm 0,07–0,09) **[sửa 07/11: bản v0.1 ghi nhầm "thêm 20 ảnh: R 0,35 → 0,56"]** |
| N4 | **Thước chưa nhất quán** | có vết thật chưa vẽ (chưa đo tỉ lệ) · 20–29 % cặp box người vẽ vi phạm luật gộp · hai thước vẽ box dài khác nhau ~2 lần (cùng 1 người) |

Vết LineVue rất mảnh: rộng trung vị 25 px (≈ 0,3 sợi), dài 144 px. Vết ngắn kiểu khía / khoét 19 × 48 px.

### 1.4 Hướng chúng tôi đề xuất: kế hoạch 4 luồng (ALN-RPT-032 v0.1, chưa duyệt)

| Luồng | Bước | Nội dung |
|---|---|---|
| **F — giảm box sai** | F1 | Gom box "cần xoá / nền" từ pilot + L01 (E3 / Q4 chỉ để phân tích) → trang cho người gán **nguyên nhân**: bu-lông · kẹp · bóng · khe sợi · bụi / bẩn · **vết thật chưa vẽ** (~20–30 phút) → biết nguyên nhân lớn nhất |
| | F2 | Đưa **mẫu âm khó** đúng loại đó vào train (crop + ảnh cáp sạch) |
| | F3 | Chọn ngưỡng / top-k / luật gộp trên phần học, báo đường P–R |
| **T — box đúng hình** | — | Gộp 0,5 sợi + IoU 0,3: **đã làm** |
| | — | Luật **tách** box phủ 2 vết (cần mask vết): để sau |
| **D — thêm dữ liệu + train lại** | D1 | Người duyệt **box** 79 ảnh theo luật gộp 0,5 sợi, chưa gán lớp (1–2 giờ) |
| | D2 | Train lại RF-DETR **1 lớp** (khởi tạo Hydro) + mẫu âm F2 + lọc dải cáp, 3 seed |
| | D3 | Kiểm **độ phân giải đầu vào** cho vết mảnh (hiện ô 512 px độ phân giải gốc) |
| | D4 | Các lô Stage 1 tiếp theo dùng nháp mới |
| | D5 | Thử pretrain tự học backbone trên ~2.000 ảnh chưa nhãn |
| **M — thước công bằng** | M1 | Vẽ lại **mù** E3 + Q4 theo luật mới (cùng 1 người) |
| | M2 | Mọi báo cáo kèm IoU 0,3 / 0,5 / ghép tâm + thao tác người / ảnh |

Song song (không chặn): **chuẩn lớp chung** (DINOv2 trên 702 box nhãn người + đo lặp người → chuẩn lớp v1).

Đường găng dự kiến: F1 + D1 → D2 → M1 → chấm ≈ 4 ngày (người làm 1–2 giờ / ngày).

### 1.5 Kế hoạch thử nghiệm: chỗ chúng tôi chưa chắc (hãy phản biện)
- **U1. Mẫu âm với RF-DETR.** DETR-family học "không phải vết" từ ảnh không có box ra sao? Nên đưa crop nền âm như ảnh rỗng (không box), hay ảnh có vùng âm xen với vết, hay thêm lớp "not_defect"?
- **U2. 79 ảnh có đủ không**, khi khởi tạo Hydro? Hay cần lô Stage 1 thêm trước khi train?
- **U3. Bộ lọc thứ 2 để cắt box sai:** sau detector, thêm một **bộ phân loại box "vết / không vết"** (crop nhỏ + DINOv2 / CNN nhẹ, học từ box người giữ / loại ở các lô Stage 1). Hay dùng **GPT làm bộ xác minh** từng box (có / không vết)? Chúng tôi chưa đưa vào kế hoạch.
- **U4. Recall vết nhỏ:** ô 512 px gốc có đủ không? Có nên phóng ×2 riêng dải cáp, hay dùng suy luận cắt lát (kiểu SAHI)?
- **U5. Thước vẽ lại bởi cùng 1 người:** đo độ tin thế nào (lặp lại mù)?
- **U6. Đích precision ≥ 0,60** có thực tế với một detector 1 lớp trên vết mảnh như vậy không? Hay nên đổi sang đích **thao tác người / ảnh**?

### 1.6 Câu hỏi
**A. Ưu tiên**
- **Q1.** Với số ở §1.2–1.3, bạn xếp thứ tự ưu tiên 4 luồng F / T / D / M thế nào? Có gì nên làm trước F1 không?
- **Q2.** Có hướng quan trọng nào **thiếu** trong kế hoạch? Ví dụ: bộ lọc thứ 2, xác minh bằng GPT, hard-negative mining tự động, tự huấn luyện (pseudo-label) trên 2.000 ảnh chưa nhãn, ensemble.

**B. Giảm box sai (precision)**
- **Q3.** F1 (người gán nguyên nhân box sai): thiết kế có ổn không? Cần bao nhiêu box để có Pareto tin được? Có nên thêm nhãn khác (vd "trùng box", "box quá to")?
- **Q4.** Mẫu âm cho RF-DETR (U1): cách đưa vào cụ thể, tỉ lệ âm / dương, cỡ crop.
- **Q5.** Bộ lọc thứ 2 "vết / không vết" (U3): đáng làm không, học từ bao nhiêu box, đặc trưng gì, đặt ngưỡng ra sao để không mất recall?

**C. Tăng recall**
- **Q6.** Vết rộng ~25 px, khía 19 × 48 px (U4): cỡ ô / độ phân giải / phóng đại đầu vào bạn khuyến nghị cho RF-DETR Small trên GPU 6 GB?
- **Q7.** 79 ảnh + khởi tạo Hydro (U2): kỳ vọng recall ra sao? Có nên thêm Hydro vào train (cùng lúc) hay chỉ khởi tạo? Pretrain tự học (D5) có đáng với GPU 6 GB không?

**D. Thước và đích**
- **Q8.** Vẽ lại thước bởi cùng 1 người (M1, U5): làm sao giảm thiên lệch? Có cần thêm thước mới từ video chưa dùng không?
- **Q9.** Đích precision ≥ 0,60 (U6): thực tế không? Nếu không, đích nên là gì (vd thao tác / ảnh ≤ X, % ảnh người không phải sửa)?

**E. Khác**
- **Q10.** Có điều gì quan trọng chúng tôi **chưa hỏi** mà sẽ làm kế hoạch này vô ích hoặc dẫn tới quyết định sai?

#### 1.6b Cách trả lời mong muốn
- Trả lời **từng Q1–Q10**. Mỗi câu: **kết luận 1–2 câu trước**, rồi lý do. Ghi **P0 / P1 / P2** và cách kiểm.
- Cho **giá trị cụ thể** (số ảnh, tỉ lệ, cỡ, ngưỡng), không chỉ "tuỳ".
- Phân biệt kinh nghiệm chung / có nguồn (tên bài, bộ dữ liệu) / suy đoán.
- Cuối cùng:
  - **kế hoạch bạn khuyến nghị** theo thứ tự, mỗi bước có đầu vào, đầu ra, công người;
  - **3 rủi ro lớn nhất** kèm cách giảm.
- Không cần viết code.

## 2. Ghi chú nội bộ (KHÔNG gửi AI)
| Số trong phiếu | Nguồn (mức bằng chứng) |
|---|---|
| Q4 P / R / thao tác trước / sau gộp | [EXP-044](../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) §5.3 (V0) |
| R 0,56 · P 0,28 · COCO 0,35 | [RPT-017](../reports/ALN-RPT-017_20261103_KHOI_TAO_HYDRO_VAI_TRO_GPT/README.md) (V0) |
| E3 142 / 23 / 47 / 59 / 11 | [EXP-033](../../../experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/README.md) f2 (V0) |
| L01 loại 10 (dirt 8) | [RPT-020](../reports/ALN-RPT-020_20261104_NGHIEM_THU_FID009_PHAN_A/README.md) · `runs/STAGE1/lo_L01/mau_am.json` (V0) |
| 444 / 442 bu-lông | [EXP-041](../../../experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/README.md) §5 (V0) |
| 79 ảnh = pilot · E2 · L01 · QĐ 152 | [RPT-029](../reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) (V1 — số ghép từ kế hoạch) |
| ~2.000 ảnh chưa nhãn | RPT-029 §5 (V3 — ước) |
| 20–29 % vi phạm luật gộp | EXP-044 §5.2–5.3 (V0) |
| Vết 25 × 144 px · 19 × 48 px | nhãn Andy v3 (RPT-030) × `runs/ALN-EXP-040/do.json`, phiên 27 (V0) |
Gửi: **phiên AI mới** → dán [ALN-REF-013 v2.0](../references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md) trước → rồi §1 phiếu này. Trả lời → `ALN-CONS-053/<nguon>_<ngay>.md` → Claude tổng hợp ALN-CONS-054 → Andy quyết → RPT-032 v0.2.

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 + sửa | 2026-11-07 | §1.3 N3 ghi nhầm "thêm 20 ảnh LineVue: R 0,35 → 0,56" — đúng là tác dụng **khởi tạo Hydro vs COCO** cùng ~20 ảnh (RPT-017). Grok (phiên đầu) đã hiểu theo câu sai. Bản gửi AI sau dùng câu đã sửa |
| v0.1 DRAFT | 2026-11-07 | Andy phiên 27: phiếu tư vấn cho RPT-032 + dùng 1 link tổng quan (REF-013 v2.0) mỗi lần đổi phiên / tư vấn ngoài — 6 chỗ chưa chắc (U1–U6) · 10 câu hỏi |
