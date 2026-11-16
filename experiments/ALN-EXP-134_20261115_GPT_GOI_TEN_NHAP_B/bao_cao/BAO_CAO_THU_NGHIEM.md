# ALN-EXP-134 v1.1 — Báo cáo thử nghiệm: GPT gọi tên lớp, có / không kèm thẻ số đo đặc tính (Feature Card)
ID: ALN-EXP-134-BC | Version: v1.0 | Status: DRAFT — chờ Andy đọc | Date: 2026-11-15 (chạy 16/11 UTC)
Owner: Andy Phan | Author: Claude | Kế hoạch: [README EXP-134 v1.1 APPROVED (QĐ 346)](../README.md) · TASK v0.2 **T32 / ALN-325** · Bước pipeline 9 (Stage 1)
Hai bảng: dữ liệu = [DATASET_TABLE](../../../data/DATASET_TABLE.xlsx) (sheet 9 bộ nhãn `exp118_cong_lop` · sheet 11 `ket_qua_cu`) · đặc tả = [Sổ đặc tính REF-018 V3](../../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT03 Class Card · DT14 Feature Card)
Kết luận gắn nhãn **EXPLORATORY** (3 lớp · 1 khách LineVue · nhãn 1 người). Báo cáo chỉ phân tích lại tệp đã lưu (0 USD).

---

## 1. Tóm tắt
| Câu hỏi | Kết quả | Nhận định |
|---|---|---|
| **Q1** — Feature Card có giúp GPT gọi đúng lớp không? | macro-F1 **A 0,362 → B 0,446**, chênh **+0,084**, KTC 95 % theo video **[0,001 – 0,211]** | **Có tín hiệu giúp**, đạt tiêu chí ghi trước (≥ +0,05, cận dưới > 0) nhưng sát ngưỡng |
| **Q2** — prompt lớp đóng v2 có hơn GPT cũ (A0_cũ) không? | scratch: A 28 % · B 36 % so với A0_cũ **92 %** | **Kém hơn nhiều** — GPT gạt lỗi thật thành NON_DEFECT |
| **Q3** — cờ kiểm chéo mô tả (4b) có bắt được box sai không? | CONFLICT: **46 / 55 (A) · 43 / 52 (B) sai thật ≈ 84 %** | **Có ích** — cờ CONFLICT đáng giữ cho người xem lại |
| Phát hiện mới (báo cáo này) | 93 / 126 câu lý do NON_DEFECT (A) nhắc **ngưỡng cỡ** ("hẹp hơn 0,25 sợi") | Nguyên nhân chính nằm ở **dòng Severity trong prompt**, không phải ở GPT |

**Quyết định theo tiêu chí ghi trước (README §10.4d):** A và B đều yếu → **GPT chưa làm bộ gọi lớp chính, không PREFILL**. Giữ Feature Card trong luồng GPT và giữ cờ CONFLICT 4b.

## 2. Mục đích
Theo kiến trúc pilot (QĐ 334), luồng là `nháp B → số đo đặc tính → GPT + Class Card → người duyệt`. Thử nghiệm đo xem GPT có giúp người gán lớp ở Stage 1 không, và thẻ số đo đặc tính (Feature Card) có làm GPT gọi đúng hơn không. Mục tiêu cuối là giảm công người gán nhãn (QĐ 107).

## 3. Dữ liệu và cách làm
| Mục | Giá trị |
|---|---|
| Box | **222 box**, 62 ảnh, **16 video** LineVue — đều là lỗi thật Andy đã xếp lớp |
| Đáp án | nhãn Andy **v5** (registry `exp118_cong_lop`, kiểm sha): LONG_SCRATCH 170 · ABRASION 27 · DEPOSIT 25 |
| Model | `gpt-6.1-sol`, nhiệt độ 0, schema chặt 11 nhãn, ≤ 7 box / request |
| **Nhánh A** | ảnh toàn cảnh + ô phóng từng box + **Class Card v2** (prompt `goi_ten_v2` `system_A`) |
| **Nhánh B** | A + **Feature Card v2** từng box (số đo có `feature_id` + trạng thái; chữ ký lớp tính **bỏ-1-video**, rò rỉ 0 / 222) |
| Tham khảo (không chạy lại) | **A0_cũ** = tên GPT cũ 218 box (5 lượt LVL, prompt mở / thẻ cũ) · **Máy EXP-118** = DINOv2, không GPT |
| Chạy | 140 / 140 request (70 / nhánh) · 0 lỗi schema · 31 phút |
| Chi phí | A 0,93 + B 1,03 = **1,96 USD** trong `ket.jsonl` (gồm 4 request lượt thử 0,044 USD dùng lại; phần "chạy hết" = 1,91 USD) · ≈ **0,015 – 0,017 USD / ảnh** · trần 5 USD |
| Chấm | [cham_v11.py](../cham_v11.py) → `runs/ALN-EXP-134/v11/cham.json` · hình: [ve_hinh.py](ve_hinh.py) |

## 4. Kết quả

### 4.1 Recall theo lớp — 4 nguồn
![Hình 1 — recall theo lớp: A0_cũ · A · B · máy EXP-118](figs/H1_recall_theo_lop.png)
*Hình 1. Tỉ lệ box gọi đúng lớp Andy v5. A0_cũ và máy EXP-118 là số tham khảo trên 218 box chung.*

| Lớp (n) | A recall · P · F1 | B recall · P · F1 | A0_cũ | Máy EXP-118 |
|---|---|---|---|---|
| LONG_SCRATCH (170) | 0,28 · 0,71 · 0,40 | **0,36** · 0,81 · 0,50 | 156 / 169 (92 %) | 151 / 169 (89 %) |
| DEPOSIT (25) | 0,12 · 1,00 · 0,21 | **0,20** · 0,42 · 0,27 | 1 / 25 (4 %) | 13 / 25 (52 %) |
| ABRASION (27) | 0,41 · 0,55 · 0,47 | **0,59** · 0,55 · 0,57 | 11 / 24 (46 %) | 6 / 24 (25 %) |
| **macro-F1** | **0,362** | **0,446** | | |

### 4.2 macro-F1 và khoảng tin cậy
![Hình 2 — macro-F1 A, B và B − A với KTC 95 % theo video](figs/H2_macro_f1_ktc.png)
*Hình 2. KTC tính bằng bootstrap 2.000 lần, lấy mẫu lại theo video (ghép cặp cùng box). Đường đỏ = ngưỡng +0,05 ghi trước khi chạy.*

B hơn A ở cả 3 lớp. Chênh +0,084 có cận dưới KTC 0,001 — **dương nhưng chỉ vừa qua 0**. Một video lớn (inspection_29, 96 / 222 box) chi phối nhiều, nên đây là tín hiệu, chưa phải kết luận chắc.

### 4.3 Ma trận nhầm
![Hình 3 — ma trận nhầm nhánh A và B](figs/H3_ma_tran_nham.png)
*Hình 3. Hàng = nhãn Andy, cột = GPT gọi. Ô ghi số box và % theo hàng.*

- Lỗi lớn nhất: **LONG_SCRATCH → NON_DEFECT 117 (A) / 97 (B)**.
- DEPOSIT phần lớn bị gọi **LONG_SCRATCH** (12 A / 10 B), không phải NON_DEFECT.
- B kéo được ABRASION về đúng (11 → 16), nhưng sinh thêm nhầm SCRATCH → DEPOSIT (0 → 6).

### 4.4 Lỗi thật bị gọi NON_DEFECT
![Hình 4 — % lỗi thật bị gọi NON_DEFECT theo lớp](figs/H4_non_defect_theo_lop.png)
*Hình 4. Tập này toàn lỗi thật, nên mọi NON_DEFECT đều là gạt nhầm.*

| Lớp | A | B |
|---|---|---|
| LONG_SCRATCH | 117 / 170 (69 %) | 97 / 170 (57 %) |
| DEPOSIT | 2 / 25 | 2 / 25 |
| ABRASION | 7 / 27 | 5 / 27 |
| **Tổng** | **57 %** | **47 %** |

![Hình 7 — NON_DEFECT theo video](figs/H7_non_defect_theo_video.png)
*Hình 7. Tỉ lệ gọi NON_DEFECT theo video (số dưới tên = số box). Lỗi gạt nhầm có mặt ở nhiều video, không riêng một video.*

### 4.5 Nguyên nhân NON_DEFECT — phát hiện của báo cáo này
Đọc câu `ly_do` GPT trả về cho các box gọi NON_DEFECT:

| | A | B |
|---|---|---|
| Box gọi NON_DEFECT | 126 | 104 |
| Lý do nhắc **ngưỡng cỡ** (hẹp hơn / ngắn hơn / dưới ngưỡng / 0,2x sợi) | **93 (74 %)** | **60 (58 %)** |

Ví dụ nguyên văn (box A1-001, Andy = LONG_SCRATCH): *"The isolated mark is narrower than the stated 0.25-strand scratch threshold."*

Nguồn: prompt [goi_ten_v2.yaml](../../../configs/prompts/goi_ten_v2.yaml) có dòng Severity lấy từ Sổ đặc tính: *"no-defect … rộng < 0,25 / dài < 1 sợi (cờ sát ngưỡng)"*. Dòng này vốn là **mức nặng / cờ sát ngưỡng** (theo thang Hydro), nhưng GPT đọc nó thành **luật "không phải lỗi"**. Phần lớn vết scratch LineVue mảnh dưới 0,25 sợi nên bị gạt.

→ README §11 trước đây chỉ *nghi* do "định nghĩa âm quá mạnh + scratch chạy dọc sợi". Số đếm ở đây cho thấy **dòng ngưỡng Severity là nguyên nhân chính**, định nghĩa âm đứng sau. Feature Card ghi rõ "không số nào là luật", nên B gạt nhầm ít hơn A (58 % so với 74 % lý do nhắc ngưỡng).

### 4.6 Kiểm chéo mô tả (Verification 4b)
![Hình 5 — trạng thái kiểm chéo và % sai thật](figs/H5_kiem_cheo_4b.png)
*Hình 5. Máy so mô tả GPT viết (`mo_ta`) với lớp GPT chọn. Đỏ = GPT sai lớp.*

| Trạng thái | A: sai / tổng | B: sai / tổng |
|---|---|---|
| KHỚP | 23 / 67 (34 %) | 16 / 73 (22 %) |
| KHÔNG RÕ | 91 / 100 (91 %) | 81 / 97 (84 %) |
| **CONFLICT** | **46 / 55 (84 %)** | **43 / 52 (83 %)** |

Cờ CONFLICT bắt sai tốt. Nhưng nhóm KHÔNG RÕ cũng sai 84–91 %, và đây là nhóm lớn nhất. Vì vậy chỉ có nhóm KHỚP là đáng tin tương đối (B: 78 % đúng). Muốn dùng làm bộ lọc thì phải xem KHÔNG RÕ như CONFLICT.

### 4.7 GPT có bị "neo" theo gợi ý sai của thẻ không
![Hình 6 — độ đúng khi thẻ gợi đúng và gợi sai](figs/H6_bi_neo.png)
*Hình 6. "Thẻ gợi" = lớp khớp chữ ký đặc tính nhiều nhất trên Feature Card.*

- Thẻ gợi **đúng** (135 box): A 44 → B **65** đúng (+21).
- Thẻ gợi **sai** (84 box): A 17 = B 17 đúng. Thẻ sai **không kéo độ đúng xuống**, dù có 23 box B đi theo gợi ý sai.

→ Phần tăng của B đến từ những box thẻ gợi đúng. Thẻ càng đúng thì GPT càng được lợi. Hiện thẻ chỉ gợi đúng 135 / 219 box.

### 4.8 Ví dụ ô cắt
![Hình 8 — ví dụ box: đúng / sai theo nhánh](figs/H8_vi_du_o_cat.png)
*Hình 8. Khung cam = box. Hàng 1: vết scratch mảnh, cả A và B gọi NON_DEFECT (lý do "hẹp hơn 0,25 sợi"). Hàng 2: ABRASION, A gọi scratch còn B đúng. Hàng 3: DEPOSIT, cả hai gọi scratch. Hàng 4: scratch, A gạt còn B đúng.*

## 5. Nhận định
1. **Feature Card có ích, nhưng không cứu được prompt.** B hơn A ở cả 3 lớp (abrasion +0,18 recall) và không bị kéo xuống khi thẻ gợi sai. Hướng *Spec → VLM* có cơ sở. Tuy vậy, mức tuyệt đối (macro-F1 0,45) còn xa mức dùng được.
2. **Prompt v2 là điểm hỏng lớn nhất.** Chuyển từ prompt mở (A0_cũ, scratch 92 %) sang lớp đóng + Severity làm scratch tụt về 28–36 %. Nguyên nhân đo được là GPT dùng ngưỡng "< 0,25 sợi = no-defect" làm luật. Sửa dòng này có thể lấy lại phần lớn scratch mà không tốn thêm gì để biết nguyên nhân.
3. **Mỗi nguồn mạnh một lớp.** Scratch: GPT cũ / máy EXP-118 (~90 %). Deposit: máy EXP-118 (52 %), GPT gần như không gọi được (4–20 %). Abrasion: B (59 %) và chữ ký đặc tính. → Khi gộp nguồn (Decision Policy) nên chọn theo lớp, không lấy một nguồn cho tất cả.
4. **DEPOSIT là điểm mù của GPT** ở mọi phiên bản prompt: GPT thấy vệt sáng-tối dọc sợi nên gọi scratch (Hình 8 hàng 3). Lớp này nên dựa vào máy / số đo, không dựa vào GPT.
5. **Cờ 4b dùng được như bộ lọc người xem lại**, với điều kiện xem cả KHÔNG RÕ. Chỉ nhóm KHỚP mới nên được coi là "gợi ý mạnh".
6. **Chi phí thấp** (~0,016 USD / ảnh). Chi phí không phải rào cản. Rào cản là độ đúng.

## 6. Giới hạn
- n nhỏ: DEPOSIT 25, ABRASION 27. Một video chiếm 43 % box. KTC rộng.
- Tập toàn lỗi thật → **không đo được** precision của NON_DEFECT trên vùng không lỗi (box rác). Cặp Deposit ↔ bụi / mốc cũng chưa chấm được.
- A0_cũ khác A ở prompt, thẻ lớp và cách hỏi (GPT cũ tự tìm box). Đây chỉ là số tham khảo, không phải so sánh sạch.
- Phần 4 prompt (cặp lớp khó, AUC EXP-095) dùng chung cho A và B, nên không làm lệch B − A.
- Đếm "lý do nhắc ngưỡng" ở §4.5 dùng từ khoá trên câu tiếng Anh: chỉ là chỉ báo, chưa chấm tay.

## 7. Kết luận và đề xuất (chờ Andy)
**Kết luận (EXPLORATORY):** Feature Card **có tín hiệu giúp** (+0,08 macro-F1). GPT với prompt v2 **chưa làm bộ gọi lớp chính** và không PREFILL. Stage 1 giữ nháp B + người chọn lớp.

**Đề xuất, theo thứ tự rẻ trước. Mỗi việc là README mới, Andy duyệt (QĐ 109):**
1. **Sửa prompt v2 (0 USD):** bỏ dòng Severity "no-defect < 0,25 sợi" khỏi phần gọi lớp, hoặc ghi rõ "Severity chỉ chấm mức nặng, không dùng để loại lỗi". Định nghĩa scratch dọc / chéo làm sau khi Andy quyết T29.
2. **Chạy lại nhỏ A / B** với prompt đã sửa (≈ 2 USD, cùng 222 box, cùng khoá) để đo scratch có quay lại ~90 % không. Chỉ chạy khi Andy duyệt tiền.
3. **Học lại bộ gọi lớp DINOv2 + 17 chỉ tiêu** (máy, 0 USD) → dùng làm nguồn chính cho DEPOSIT.
4. Giữ trong thiết kế: Feature Card trong luồng GPT · cờ CONFLICT + KHÔNG RÕ → người xem lại.

Việc tiếp trên đường găng (§6b) không đổi: T36 FID-000 v1.0 → T01 / T02 V4 Bước 0.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 DRAFT | 2026-11-15 | Tạo (Andy Tin #1824): 8 hình · phân tích lại `ket.jsonl` 0 USD · phát hiện dòng Severity "< 0,25 sợi" là nguyên nhân chính NON_DEFECT · 4b theo trạng thái · bị neo |
