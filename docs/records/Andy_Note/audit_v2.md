# AUTOLINE — BÁO CÁO LÀM RÕ VÀ KIỂM TOÁN LẠI (trả lời ALN-CLARIFY-001)

| Mục | Giá trị |
|---|---|
| Mã | ALN-AUDIT-002 — trả lời lệnh ALN-CLARIFY-001 ([gpt_audit.md](gpt_audit.md) dòng 907–1219) |
| Phiên bản | **v1.0 — NỘP ĐỂ GPT ĐÁNH GIÁ VÒNG 1.** Chưa được GPT duyệt; chưa được chủ dự án duyệt |
| Ngày | 2026-11-02 (phiên 14) |
| Người lập | Claude (AutoLine) |
| Thay thế | [audit.md](audit.md) v0.2 (giữ nguyên tệp để đối chiếu; các kết luận bị rút lại liệt kê ở §1.3) |
| Phạm vi đã làm | Chỉ đọc, đối chiếu, phân tích. **Không** chạy thí nghiệm, không sửa code / dữ liệu / model / prompt / taxonomy / kiến trúc / trạng thái gold. Tệp duy nhất được ghi trong lượt này là tệp này |

**Nhãn dùng trong báo cáo:**

| Nhãn | Nghĩa |
|---|---|
| `FACT` | Sự kiện có nguồn (tệp, mã, dòng) |
| `INFERENCE` | Suy luận từ bằng chứng |
| `HYPOTHESIS` | Giả thuyết cần thử |
| `RECOMMENDATION` | Đề xuất |
| `OWNER DECISION` | Cần chủ dự án duyệt |
| `UNKNOWN` | Chưa đủ thông tin |

**Mức tin của bằng chứng:**
- **Mạnh:** đúng miền, đúng nhãn chuyên gia, cỡ mẫu đủ, có KTC.
- **Vừa:** đúng hướng nhưng nhãn hoặc mẫu có hạn chế.
- **Yếu:** mẫu rất nhỏ, đo vòng tròn hoặc gián tiếp.
- **Không có.**

**Quy ước LVL:** số liệu mang tiền tố LVL lấy từ README ở `D:\LineVue_Label\experiments\…` (chỉ đọc, mục §5 Kết luận). Tôi **không chạy lại** các thí nghiệm đó.

---

## 1. REVISED EXECUTIVE AUDIT

### 1.1 Kết luận chính

| # | Kết luận | Nhãn | Nguồn chính |
|---|---|---|---|
| 1 | **Zero-shot là yêu cầu cốt lõi do chủ dự án quyết định, không phải tuỳ chọn.**<br>• QĐ 5: "zero-shot chạy thật ở cold start", model nền chỉ dùng khi qua cổng LineVue.<br>• QĐ 29: "zero-shot làm baseline chính".<br>• QĐ 57 (Andy #343): khách mới chỉ viết prompt, không phải vẽ lại.<br>Slide James không dùng chữ "zero-shot" nhưng ô cold start dùng VLM chưa train. | FACT (QĐ) · INFERENCE (slide) | [QĐ 5](../source/20261029_andy_pipeline_autoline_c_co_dieu_kien.md) · [QĐ 29](../source/20261030_andy_aln_qd29_zero_shot_baseline_chinh.md) · [QĐ 57](../source/20261101_andy_aln_qd57_khach_moi_khong_ve_lai.md) · slide 1 |
| 2 | **Kiến trúc hiện hành đang mâu thuẫn với chính các QĐ trước nó.**<br>• CONS-028 (QĐ 59) và QĐ 88 đặt model RF-DETR học trên Hydro làm nguồn nháp chính ("detector-first"), được làm nguồn nháp ngay.<br>• QĐ 5 yêu cầu ngược lại: model nền chỉ dùng khi qua cổng LineVue.<br>• Các phiên sau không ghi lại việc hoà giải hai QĐ này. | FACT | CONS-028 F03 / F28; QĐ 5; QĐ 88 |
| 3 | **Nhánh nghiên cứu zero-shot trên Hydro đã có nhiều số liệu ở LVL (09–28/10), nhưng không số nào đủ sạch để kết luận.** AutoLine mới chạy 1 thí nghiệm zero-shot là EXP-017 (gọi tên vùng đã biết, FAIL cho phương pháp thuộc tính). AutoLine chưa chạy lại khâu tìm vùng (A), hình học (G) hay cả chuỗi (C) trên Hydro. | FACT | §3, §4 |
| 4 | **Ba số liệu Hydro zero-shot đáng tin nhất hiện có:**<br>• Qwen3-VL tìm box theo lớp: F1 ~0,30–0,33 gộp; lỗi dài / mảnh ~0 (LVL-EXP-001 / 002).<br>• GPT tìm vùng hỏi mở: F1 0,69 trên **chỉ 20 khung** (LVL-EXP-037).<br>• GPT gọi tên vùng chuyên gia: top-1 macro 0,58, có thiên lệch lạc quan (ALN-EXP-017).<br>Không số nào là phép đo sạch trên tập Hydro chưa từng xem. | FACT · INFERENCE | §3 |
| 5 | **Dùng thẳng model học trên Hydro cho LineVue đã thất bại một lần:** 125 / 137 box rơi ngoài cáp, 0 ứng viên giữ lại (LVL-EXP-038 nguồn S6, không chuẩn hoá ảnh). Biến thể có chuẩn hoá ảnh hoặc fine-tune **chưa ai đo**. EXP-018 định đo nhưng chủ dự án đã bác kế hoạch. | FACT | LVL-EXP-038 dòng 65; Andy phiên 14 |
| 6 | **Trên LineVue, chưa nguồn nháp zero-shot nào đủ dùng.** Mọi số LineVue đo trên nhãn vận hành của Andy (không phải nhãn chuyên gia), cỡ 25–50 ảnh.<br>• GPT cắt dải cáp ×2: F1 0,44 (R 0,31, P 0,77).<br>• GPT nguyên khung: F1 0,26.<br>• Qwen 4B: F1 0,07.<br>• Chạy cả chuỗi LVL-EXP-040 (Qwen + SAM 3): F1 0,010–0,013. | FACT | LVL-EXP-038, LVL-EXP-040 |
| 7 | **Tín hiệu về hướng giám sát: mạnh trong miền Hydro, chưa sạch trên LineVue.**<br>• Hydro: RF-DETR học trên nhãn chuyên gia đạt box F1 có lớp 0,641–0,655 (LVL-EXP-010, 3 seed). Mức đó cao gấp ~9 lần Qwen zero-shot cùng cách chấm (0,07–0,09).<br>• LineVue: RF-DETR học trên nhãn v1.5 đạt R ~0,5. Nhãn v1.5 đã bị xác định sai chuẩn (QĐ 10), và có 3 ảnh `_09` lẫn vào tập train. | FACT · INFERENCE | LVL-EXP-010, LVL-EXP-056, SO_KE_THUA dòng 56 |
| 8 | **Chưa có bằng chứng về giờ người**, tức thước đo mục tiêu sản phẩm. Bằng chứng duy nhất là số thao tác: sửa nháp Qwen tốn ~6–8 lần thao tác so với vẽ mới (LVL-EXP-005, 20 khung Hydro). LVL-EXP-058 (đo giờ) chưa chạy; ALN-031 vẫn To Do; LVL-EXP-040 bị dừng mà không ghi phút. | FACT | LVL-EXP-005, LVL-EXP-040 §5 |
| 9 | **AutoLine chưa có pipeline chạy thông** (slide 3 #3). LVL đã chạy ô 1–10 một lần trên LineVue (LVL-EXP-040) nhưng dừng lại ("tốn thời gian quá") và chưa chạy Stage 2 trên LineVue. | FACT | LVL-EXP-040 §5; §2.4 audit.md |
| 10 | **Không có expert gold LineVue và theo QĐ hiện hành cũng sẽ không có** (QĐ 57, QĐ 62: không chuyên gia, không vẽ lại). Hệ quả: câu "keep if better on gold" của slide 2 **chưa có tập LineVue nào dùng lặp lại được**. `_14` chỉ được mở một lần (F22). | FACT · INFERENCE | QĐ 57, 62; CONS-028 F22 |
| 11 | **Hai video `_09` / `_14` không còn độc lập hoàn toàn** (chi tiết §4.2): Andy đã xem / vẽ ở LVL; ≥ 25 ảnh đã qua model ở 17 thí nghiệm LVL; 3 ảnh `_09` từng nằm trong tập train baseline A; AutoLine EXP-011 đưa 18 ảnh vào phép đo, 8 ảnh trong bộ kiểm mắt. | FACT | §4.2 |
| 12 | **Nỗ lực dồn vào thủ tục nhiều hơn sản phẩm** (đếm ở audit.md §2.5): 90 QĐ, 37 mã tư vấn, 357 tệp .md trong 5 ngày; ≈ 2.475 dòng code quản trị hồ sơ so với ≈ 900 dòng chạy model / CVAT. | FACT | audit.md §2.4–2.5 |

### 1.2 Phương án khuyến nghị (tóm tắt — chi tiết §7–§9)
`RECOMMENDATION`, chưa được duyệt:
1. **Tách hai nhánh và không dùng số của nhánh này thay cho nhánh kia:**
   - **Nhánh A — nghiên cứu zero-shot trên Hydro:** VLM có làm nháp cold start được không, theo từng khâu A / B / G / C.
   - **Nhánh B — kiểm chứng sản phẩm trên LineVue:** quy trình có giảm giờ người mà vẫn giữ chất lượng nhãn vận hành không.
2. **Kiến trúc khung = Hybrid (phương án B ở §7).** Mỗi nguồn đề xuất vùng (VLM, detector) là một module thay được. SAM 3 chỉ lo hình học. Người duyệt trên CVAT. Có vòng học.
   - Lý do chọn Hybrid: bằng chứng hiện có không cho nguồn nào thắng ở cả hai miền (§7). Hybrid chứa VLM-first và detector-first như hai trường hợp riêng, nên cho phép chọn bằng số **sau** nhánh A và lô sửa đầu của nhánh B, thay vì chọn trước.
3. **Thứ tự ưu tiên:**
   - Bước 0: chủ dự án quyết các mục ở §11.
   - Bước 1: nhánh A, khâu A và B trên Hydro, chia sạch "nhóm vết đã xem / chưa xem".
   - Bước 2 (song song): dựng pipeline v0 tối thiểu cho nhánh B và đo giờ vẽ tay.
   - Bước 3: lô sửa đầu trên LineVue với nguồn nháp chọn từ bước 1.
   - Bước 4: nghiệm thu `_09` một lần, theo F21 / F22 đã duyệt.

### 1.3 Kết luận của báo cáo cũ (audit.md v0.2) phải rút lại

| # | Câu cũ | Vì sao sai | Thay bằng |
|---|---|---|---|
| R1 | "SAM 3 chưa chạy lần nào; ô 4 hoàn toàn chưa kiểm" (E9 "Không có") | Chỉ đúng trong AutoLine. LVL đã đo SAM 3 nhiều lần: EXP-003 / 006 / 025 / 037 / 042 | §3: SAM 3 từ box chuyên gia, IoU theo lớp 0,28–0,70; trên LineVue **chưa có thước độc lập** (LVL-EXP-042: đo vòng tròn) |
| R2 | "Hydro → LineVue chưa đo lần nào" (E5) | LVL-EXP-038 S6 đã đo cách dùng thẳng: 125 / 137 box ngoài cáp | Đã đo, kết quả âm cho cách dùng thẳng; biến thể chuẩn hoá / fine-tune chưa đo |
| R3 | "Gold Hydro nằm ngoài slide; gold của slide là LineVue" (D5) | Trái QĐ 10: chủ dự án chọn "Hydro chính + LineVue vẽ mới" | Gold chuyên gia duy nhất là Hydro (QĐ 10, 62); LineVue chỉ có nhãn vận hành |
| R4 | Roadmap "Andy vẽ ~50 ảnh gold từ `_09` / `_14`" | Trái QĐ 57 (không vẽ lại gold), QĐ 62 (Andy không phải chuyên gia), CONS-028 F22 (`_09` / `_14` niêm phong, mở một lần) | Rút hoàn toàn. Không đổi trạng thái `_09` / `_14` |
| R5 | Ngưỡng mặc định R ≥ 0,5 và P ≥ 0,5 | Không có căn cứ | Rút. Thay bằng phương pháp dựng ngưỡng ở §5.4, mọi ngưỡng là `PROPOSED` |
| R6 | "Chưa có ô nào của lưu đồ chạy trên LineVue" | LVL-EXP-040 đã chạy ô 1–10 một lần | Đúng cho AutoLine; toàn dự án thì đã chạy một lần ở LVL, kết quả kém và bị dừng |
| R7 | "Slide 3 #2: chưa so độ đúng Qwen với model thương mại" | LVL-EXP-001 / 038 đã so (Qwen 0,06–0,33 vs GPT 0,69–0,74 trên Hydro, có giới hạn) | Đúng cho AutoLine; toàn dự án thì đã so, nhưng phép so có giới hạn (§3) |
| R8 | "VLM được thử ở sai chỗ (gọi tên vùng có sẵn)" (D7) | Gọi tên trên vùng đã biết là khâu B hợp lệ (CONS-028 F16) | Đúng là AutoLine chưa chạy lại khâu A (GPT N2 tìm vùng trên Hydro, F28 đợt 1) |
| R9 | Kiến trúc đề xuất "gold-first" kèm gold LineVue mới | Dựa trên R3 và R4 | Thay bằng §8 |

### 1.4 Chỗ tài liệu GPT (gpt_audit.md) khác nguồn gốc
Ghi lại để GPT tự kiểm. Không sửa tệp của GPT.

| Dòng gpt_audit | Câu GPT | Nguồn nói gì | Nhãn |
|---|---|---|---|
| 95 | "RF-DETR Hydro recall khoảng 80 %" | LVL-EXP-010: box F1 có lớp 0,641–0,655 (không phải recall). Số 80,6–83 là **F1** của dự án CAL / Auto_Label (CAL-RES-030, trích trong ALN-REF-004 / LVL-RPT-036), tôi chưa kiểm | FACT |
| 96 | "GPT và Qwen trên LineVue recall khoảng 0,4 %" | F1 0,44 (GPT cắt dải ×2; R 0,31), Qwen 4B F1 0,07. Là **tỉ lệ 0–1**, không phải % | FACT |
| 97 | "Kết hợp thêm RF-DETR khoảng 0,55 %" | RF-DETR **học trên nhãn LineVue v1.5** đạt R@10 0,52 / P 0,59 (F1 ≈ 0,56). Không phải "kết hợp" với GPT | FACT |
| 99 | "Theo yêu cầu của James, dự án quay lại Hydro" | Không tìm thấy nguồn James. Quyết định là của **Andy** (QĐ 10, LVL #2273: "chỉ có hydro làm chuẩn") | FACT |
| 98 | "nhãn `mold` và `elongated`" | Nguồn QĐ 10 ghi "mold và shadow". Không tìm thấy chữ "elongated" trong `source/` | FACT |

---

## 2. ORIGINAL REQUIREMENT TRACEABILITY

### 2.1 Nguồn có thẩm quyền (thứ bậc tôi dùng)
1. 3 slide James ([1.jpg](../source/20261009_james_slides/1.jpg), [2.jpg](../source/20261009_james_slides/2.jpg), [3.jpg](../source/20261009_james_slides/3.jpg)). Không tìm thấy văn bản James nào khác trong repo.
2. Lời Andy nguyên văn trong `docs/records/source/` (116 tệp).
3. CONS-028 FINAL (QĐ 59): biên bản kỹ thuật đã duyệt. Không phải yêu cầu gốc.

### 2.2 Yêu cầu James

| ID | Nguyên văn slide | Nhãn |
|---|---|---|
| J-1 | "1 · Define class — Type, anchors, prompts" | FACT |
| J-2 | "2 · Build gold set — People label a small set; it is never trained on" | FACT |
| J-3 | "3 · VLM finds items — Boxes or points. Qwen locally; GPT only if data is public" | FACT |
| J-4 | "4 · SAM 3 makes masks — Box prompt → mask → OBB" | FACT |
| J-5 | "5 · Good enough? — Score the drafts on the gold set" → YES: VLM + SAM 3 draft, people check · NO: people label from scratch in CVAT | FACT |
| J-6 | "Runs once per class, per project. Client data is never pooled" · "Gold set scores every model, now and later. It is never used for training" | FACT |
| J-7 | Stage 1: Next batch → VLM → SAM 3 → People verify in CVAT → "Enough labels to train? e.g. [ ] images" → Train model v1 "on all verified labels" | FACT |
| J-8 | Stage 2: Model drafts → People verify → "Retrain due? N new labels since last train" → "Retrain — Kept if better on the gold set" | FACT |
| J-9 | Slide 3: (1) LineVue GPT Test ~50 ảnh, xem bằng mắt · (2) Qwen local, đo tốc độ, "compare bounding box accuracy against proprietary models" · (3) Pipeline Build một người dùng, vòng auto-label | FACT |

### 2.3 Quyết định của Andy làm rõ hoặc đổi yêu cầu James

| QĐ | Nội dung (nguồn) | Quan hệ với James | Nhãn |
|---|---|---|---|
| QĐ 2 / 164 | 7 lớp theo định nghĩa chuyên gia Hydro, không `other` | Cụ thể hoá J-1 | FACT |
| QĐ 4 / 164 | Được gộp Hydro + LineVue + dataset ngoài để train model nền — "**lệch có chủ đích**" so với J-6 "never pooled" | **Lệch J-6, có chủ đích, đã ghi** | FACT |
| **QĐ 5** | Pipeline "C có điều kiện": giữ khung James; **zero-shot chạy thật ở cold start**; model nền chỉ là nguồn nháp khi **qua cổng LineVue** | Giữ J-3, thêm nguồn phụ có điều kiện | FACT |
| **QĐ 10** | "chỉ có hydro làm chuẩn"; gold chính = gold chuyên gia Hydro; LineVue bỏ hết nhãn v1.5 (lẫn mold, shadow), vẽ mới theo chuẩn Hydro | Diễn giải J-2: gold chuẩn là Hydro | FACT |
| QĐ 19 | Khách đưa vài chục đến vài trăm ảnh + mô tả + prompt; Stage 0 lặp đến khi "good enough"; Andy và Claude quyết kỹ thuật, không hỏi James | Làm rõ ngữ cảnh J-5 | FACT |
| QĐ 25 | Bỏ holdout Hydro; 193 nhóm vào 5-fold theo cụm; holdout khách = LineVue | Ảnh hưởng tính độc lập phía Hydro | FACT |
| **QĐ 29** | "Zero-shot làm baseline chính" | Cụ thể hoá J-3 / J-5 | FACT |
| QĐ 56 | Luật thắng: −20 % giờ, recall giảm ≤ 0,05; lớp trọng yếu ≥ ~30 vết | Mục tiêu sản phẩm | FACT |
| **QĐ 57** | Khách mới không vẽ lại; model Hydro đề xuất, người kiểm / sửa; cổng Good enough đo trên **lô sửa đầu**; nghiệm thu = Andy chấm điểm ~10 ảnh | **Đổi J-2 / J-5 cho LineVue**: không có gold vẽ; cổng chuyển sang chỉ số vận hành | FACT |
| QĐ 59 | CONS-028 FINAL: F03 detector-first, F21 / F22 nghiệm thu `_09` một lần + `_14` niêm phong | Đổi J-3 (nguồn chính = detector) | FACT |
| QĐ 62 | Không tìm chuyên gia; LineVue chỉ có "operational reference set" | Hệ quả cho J-2 | FACT |
| QĐ 88 | Tạm dừng nhánh cải thiện GPT, đi tiếp detector-first. Andy: "gpt hay qwen trước đây đã từng thử trên dataset cable nhưng khg cao, đó là lý do combine với rf detr" | Củng cố QĐ 59 | FACT |
| QĐ 89 | Đây là thử nghiệm; GPT / API dùng được trên mọi bộ dữ liệu | Nới J-3 "GPT only if public" cho LineVue | FACT |

**Mâu thuẫn chưa giải quyết** (`OWNER DECISION`):
- **QĐ 5 vs QĐ 59 / 88:** model nền là nguồn phụ chỉ khi qua cổng LineVue, hay là nguồn chính được làm nháp ngay?
- **J-8 "kept if better on the gold set" vs QĐ 57 / 62 / F22:** LineVue không có gold dùng lặp lại.
- **J-6 vs QĐ 4:** gộp dữ liệu, đã có lý do.

---

## 3. COMPLETE EXPERIMENT REGISTER

**Tên các tập:**
- **H-gold:** gold chuyên gia Hydro. LVL dùng các bản `hydro_sim` v1 / v2 và G-579; AutoLine dùng 3.864 box / 193 nhóm, 5-fold.
- **LV-op:** nhãn vận hành LineVue do Andy vẽ / xác minh, không phải chuyên gia.
- **Khâu:** A tìm vùng · B gọi tên trên vùng đã biết · G hình học / mask / OBB · C cả chuỗi · T giờ / thao tác.

### 3.1 AutoLine (ALN)

| ID | Mục tiêu | Dataset | Phương pháp | Kết quả thực tế | Giới hạn | Kết luận được phép |
|---|---|---|---|---|---|---|
| EXP-000 | EDA | Hydro + LineVue | thống kê | DONE | mô tả | chỉ mô tả dữ liệu |
| EXP-003 | Qwen chạy local (J-9 #2) | 40 ảnh | 2B / 4B × mức pixel | 2B 40 / 40 parse, VRAM còn 167 MiB; **4B INVALID RUN** (crash 139) | chỉ đo tốc độ / VRAM; 4B chưa chạy | 2B chạy được sát trần; **4B: UNKNOWN** |
| EXP-010 | Nhóm vết Hydro | H-gold | gom nhóm | DONE | — | dùng chia fold |
| EXP-011 | Thu gọn khung LineVue | LineVue (gồm 18 ảnh `_09` / `_14`) | che phần tĩnh + tương quan pha | **KHÔNG ĐẠT** (T1 347 px ngoài 380–480) | — | phương pháp hỏng |
| EXP-012 | Chia Hydro phương án B | H-gold | 5-fold theo cụm | DONE | không có holdout (QĐ 25) | Hydro chỉ có CV, **không có test độc lập** |
| EXP-013 | Vùng cáp / gần trùng / thước lộ | H-gold | đo | **KHÔNG ĐẠT** (N1 1,83 % > 1 %) | — | R08 chưa kiểm |
| EXP-015 | Dải cáp LineVue bằng SAM 3 | LineVue | — | **DRAFT, chưa chạy** | — | UNKNOWN |
| EXP-016 | Đo chuẩn lớp từ box Hydro | H-gold | đo cỡ box / sợi | ĐẠT; cỡ box không suy ra được mức S1 (light 1 / 91) | không đặt luật | chỉ dữ liệu mô tả |
| EXP-017 | **B: gọi tên trên box chuyên gia (GPT)** | H-gold, 236 đơn vị / 193 nhóm | M1 GPT chọn 1 / 7 + card định nghĩa; M2 thuộc tính + luật; 3 lượt | **FAIL** cho M2 (Δ cận trên −0,26). M1 top-1 macro **0,58**; bent 2 / 15, crushed 10 / 29, deposit 23 / 39 | card / luật do Andy đặt sau khi xem 67 nhóm → **lạc quan** (README dòng 26); anchor 3 / lớp **không chạy**; không có holdout | M1 hơn mức đoán (0,14); chưa đủ làm nhãn tự động; **không phải phép đo zero-shot sạch** |
| EXP-018 | RF-DETR Hydro → LineVue | — | — | **DRAFT; Andy bác kế hoạch (phiên 14)** | — | không dùng |
| T11 / RPT-010 | Kiểm vận hành luật vẽ trên LineVue | 25 ảnh LineVue (không `_09` / `_14`), LV-op 82 box | GPT M1 gọi tên box của Andy | trùng Andy 44 / 82 và 42 / 82; **crushed 0 / 33** | một người vẽ, không chuyên gia | chỉ kiểm vận hành, **không phải độ chính xác** |

### 3.2 LineVue_Label (LVL) — các thí nghiệm liên quan

| ID | Mục tiêu | Dataset | Phương pháp | Kết quả thực tế | Giới hạn | Kết luận được phép |
|---|---|---|---|---|---|---|
| 001 | A+lớp: Qwen zero-shot box theo lớp | Hydro G-579 | 7 lượt / lớp | Qwen3-VL-2B F1 **30,6** vs Qwen2.5-VL-3B 23,1; "GPT-6" **74,4** | số GPT là **số cũ của dự án khác**: khác cách hỏi, ngưỡng chọn trên gold (EXP-014 §5 ghi "chỉ tham khảo") | Qwen 2B zero-shot yếu; **so với GPT không công bằng** |
| 002 | như 001, 2B / 4B | hydro_sim gold v1 | box theo lớp | gộp 2B 33,3 / 4B 30,5; broken / deposit ~14–19; lỗi dài / mảnh ~0–2 | mỗi lớp ≤ 5 nhóm đơn vị | yếu; theo lớp không kết luận |
| 003 / 006 | G: SAM 3 box chuyên gia → mask | Hydro TRAIN (644 mask) | so mask chuyên gia | IoU welded 0,70 · deposit 0,62 · broken 0,61 · crushed 0,49 · long scratch 0,40 · bent 0,36 · spaced 0,28 | box chuyên gia (oracle); 32 % mask chuyên gia không khớp box | SAM 3 tốt với lỗi gọn, kém với lỗi dài / mảnh |
| 004 | A: Qwen trả điểm | hydro_sim gold v1 | điểm theo lớp | R điểm 61,5 / 69,4 %, F1 26,0 / 21,4; 2B lỗi định dạng 18,2 % | thừa nhiều | điểm tìm nhiều nhưng thừa |
| 005 | T: thao tác sửa nháp | Hydro DEV 20 khung | Qwen → SAM 3, đếm thao tác tự động | sửa nháp tốn **~6–8 lần thao tác** vẽ mới; 0 nháp đạt | 20 khung đã dùng chọn tham số; không có thời gian thật | nháp Qwen làm tăng công |
| 008 / 011 | C: Qwen điểm → SAM 3 | Hydro gold | — | F1 ≤ 0,25 ở 6 / 7 lớp; chỉ welded (4B điểm) dùng được | ít đơn vị | Stage 1 zero-shot Qwen yếu |
| 010 | Giám sát: RF-DETR Hydro | Hydro TRAIN v3 → gold | 3 seed | box F1 có lớp **0,641–0,655**; không lớp 0,70 | đúng miền Hydro | giám sát mạnh trong miền |
| 012 / 013 | Đường học | Hydro | 10–200 ảnh / lớp | 200 ảnh / lớp → 0,66–0,68; 10 lỗi / lớp → 0,60–0,63; crushed ~0,35, bent không đo được | Hydro | số nhãn cần cho Stage 2 (Hydro) |
| 014 | A không lớp: Qwen | hydro_sim gold v1 | box / điểm | tốt nhất 2B điểm **P 0,66 · R 0,38 · F1 0,49** | không lớp | VLM nhỏ tìm vùng không lớp tốt hơn hỏi theo lớp |
| 017 / 018 / 021 / 036 | A: Qwen zero-shot LineVue | LineVue train_dev / sample50 | nhiều prompt | gần đoán mò (AUROC 0,48; Youden 0,05–0,27; 4B báo lỗi mọi ảnh) | nhãn cấp ảnh của khách (sai) | Qwen nhỏ không dùng được để tìm trên LineVue |
| 022–024, 030–032 | Cắt cáp / tô nền / kNN / anomaly | LineVue | Qwen, DINOv2, PatchCore, AnomalyCLIP | DINOv2 trong mask cáp AUROC 0,845 (trích trong EXP-036) | cấp ảnh, nhãn khách | **chưa đọc chi tiết từng README** — UNKNOWN cho giá trị cụ thể |
| 025 | G: điểm → prompt SAM 3 | Hydro | 42.504 prompt | box > điểm; gold 9 unit | KTC rộng | dùng box cho SAM 3 |
| **037** | J-9 #1 GPT test | LineVue L50 + **Hydro H20** | GPT-6.1 box / điểm | LineVue: 16 / 25 ảnh lỗi, FPR 0,28. **Hydro H20 (20 khung, 20 lỗi): P 0,92 · R 0,55 · F1 0,69**; mask GPT box 0,425 vs trần 0,483. Tên GPT không phân biệt | **H20 chỉ 20 khung** và đã dùng ở EXP-005 / 008 | GPT tìm vùng Hydro có triển vọng, **bằng chứng Yếu** |
| **038** | Gold LineVue v1 + chấm ngược | LineVue 50 ảnh / 188 vết (LV-op, Andy xác minh) | GPT, Qwen, DINOv2…, **S6 RF-DETR Hydro** | GPT cắt dải ×2 F1 **0,44** (R 0,31 · P 0,77) · nguyên khung 0,26 · Qwen 4B 0,07 · **S6: 125 / 137 box ngoài cáp, 0 giữ** | nhãn Andy; sau đóng băng chỉ 5 ảnh Good | GPT là nguồn nháp tốt nhất zero-shot trên LineVue nhưng **không đủ làm detector**; model Hydro dùng thẳng thất bại |
| 040 | C: cả chuỗi LineVue ô 1–10 | LineVue | Qwen 4B + SAM 3 + CVAT | F1@0,5 **0,010–0,013**; 65–96 % nháp là box cả ảnh; Andy dừng | không ghi phút | đường chạy thông ô 1–10; chất lượng không dùng được |
| 042 | G: SAM 3 trên LineVue | gold v1 | M0–M4 | **CHƯA KẾT LUẬN**: mask gold do chính SAM 3 sinh (186 / 188) → thước vòng tròn | — | mọi số mask SAM 3 trên LineVue cũ **không dùng được** |
| 052 | B: gọi tên bằng ảnh mẫu | LineVue | anchors | 0,427 = 0,427 (bằng RF-DETR) | nhãn v1.5 | anchor không cải thiện ở cách đó |
| 054 | A: GPT chia đoạn, Qwen kiểm lần hai | LineVue VALID | — | chia đoạn R 0,24 → 0,38 nhưng FP × 4 (INCONCLUSIVE); Qwen kiểm lần hai làm F1 giảm (0,56 → 0,36–0,43) → dừng | nhãn v1.5 | Qwen làm bước xác minh không giúp |
| 056 | Giám sát LineVue | LineVue v1.5 `train_fit` | RF-DETR 2 × 2 | R ~0,5 vs N3 0,29 (PROVISIONAL_WINNER); 45 → 85 ảnh: 0,08 → 0,52 | **nhãn v1.5 sai chuẩn**; **3 ảnh `_09` trong train** | hướng giám sát trên dữ liệu khách có tín hiệu, **chưa sạch** |
| 039, 043–051, 053, 055, 057–063 | Nhiều mục | — | — | APPROVED / DRAFT; nhiều mục **chưa chạy** (053, 054 một phần, 057–063) | — | **chưa đọc chi tiết** — UNKNOWN |

### 3.3 Nguồn thứ cấp chưa kiểm
- CAL / Auto_Label (CAL-RES-030: RF-DETR Hydro F1 80,6–83; GPT-6 72,1): chỉ đọc qua trích dẫn trong ALN-REF-004. `UNKNOWN`: chưa mở nguồn gốc.

---

## 4. EVIDENCE & VALIDITY AUDIT

### 4.1 Theo khâu (P0-5)

| Khâu | Hydro (nhãn chuyên gia) | LineVue (nhãn vận hành) | Mức tin | Còn thiếu |
|---|---|---|---|---|
| **A — tìm vùng** | Qwen: F1 0,30–0,49 tuỳ cách hỏi (LVL 001 / 002 / 014). GPT: F1 0,69 trên 20 khung (LVL 037). AutoLine: **chưa chạy** (N2, F28 đợt 1) | GPT ×2: 0,44 · Qwen 0,07 · cả chuỗi Qwen 0,01 | Hydro: Yếu–Vừa · LineVue: Vừa (nhãn Andy, 50 ảnh) | **GPT tìm vùng trên Hydro với mẫu đủ, chia sạch** |
| **B — gọi tên trên vùng đã biết** | GPT M1 top-1 macro 0,58 (ALN-017, lạc quan); Qwen tự đặt tên vô dụng (LVL 018 / 036) | GPT trùng Andy 51–54 %, crushed 0 / 33 (RPT-010) | Vừa (Hydro, lạc quan) · Yếu (LineVue) | Gọi tên trên **nhóm vết chưa xem**; điều kiện có / không anchor |
| **G — mask / OBB** | SAM 3 từ box chuyên gia: IoU 0,28–0,70 theo lớp (LVL 003 / 006); từ box GPT 0,425 vs trần 0,483 (LVL 037, 20 khung) | **Không có thước** (LVL 042 vòng tròn) | Vừa (Hydro, oracle box) · Không có (LineVue) | FID-000 v0.7 (chỉ số mask / OBB) chưa khoá |
| **C — cả chuỗi** | Qwen → SAM 3: F1 ≤ 0,25 ở 6 / 7 lớp (LVL 011) | Qwen 4B + SAM 3: F1 0,010–0,013 (LVL 040) | Vừa | Chuỗi với GPT trên Hydro; chuỗi với nguồn nháp tốt nhất trên LineVue |
| **T — giờ / thao tác** | ~6–8 lần thao tác khi sửa nháp Qwen (LVL 005, 20 khung) | **Không có** | Yếu | Mốc vẽ tay (F25 tập 1) và lô sửa đầu (F25 tập 2) |
| Giám sát (không phải zero-shot) | RF-DETR F1 0,64–0,66 (LVL 010) | RF-DETR v1.5 R ~0,5 (LVL 056, nhiễm); Hydro-model dùng thẳng 125 / 137 ngoài cáp (LVL 038) | Mạnh (Hydro) · Yếu (LineVue) | Không thay thế được kết luận zero-shot |

`INFERENCE`: **lỗi chính nằm ở khâu A (tìm vùng) trên LineVue.** Khâu G chỉ đánh giá được trên Hydro. Khâu B yếu ở crushed / bent / deposit, nhưng đó không phải nút thắt đầu tiên.

### 4.2 `_09` và `_14` (P0-2)

| Câu hỏi | Trả lời | Nhãn |
|---|---|---|
| Tập là gì | `new_inspection_09`: 194 ảnh (103 anomaly + 91 good, 11 cụm) · `new_inspection_14`: 226 ảnh (120 + 106, 8 cụm) | FACT (CONS-027 K22; FID-013 dòng 75) |
| Vai trò đã duyệt | `_09` = nghiệm thu vận hành **một lần**, sau khi khoá pipeline v0 · `_14` = **holdout vận hành niêm phong**, mở một lần lúc bàn giao. **Không gọi là gold độc lập** | FACT (CONS-028 F21, F22; QĐ 59) |
| Ai đã xem | Andy đã xem / vẽ ảnh cả 2 video ở LVL (nhãn cũ không dùng) | FACT (K22) |
| Model đã chạy trên đó | LVL: **≥ 25 ảnh khác nhau** (24 `_09`, 1 `_14`) xuất hiện trong tệp kết quả của 17 thí nghiệm LVL (017, 018, 021–024, 030–032, 036, 040, 041, 043, 046, 048, 051, 055). Đếm bằng regex tên tệp → **cận dưới** | FACT (đếm V0 phiên 14) |
| Đã dùng để train | Baseline A LVL-EXP-056: cả 5 nhánh train có `new_inspection_09` (3 ảnh) | FACT (SO_KE_THUA dòng 56; ALN-RPT-007 §3e R23) |
| Trong AutoLine | EXP-000: thống kê tự động trên đủ 420 ảnh (`group_keys.csv`) · **EXP-011: 18 ảnh `_09` / `_14` vào phép đo, 8 ảnh nằm trong bộ kiểm mắt** (`runs/ALN-EXP-011/kiem_mat/_nguon.json`) · T11 pilot đã loại 2 video | FACT |
| Có ai đã xem 8 ảnh kiểm mắt của EXP-011 không | **CHƯA XÁC ĐỊNH** | UNKNOWN |
| Còn độc lập ở mức nào | **Một phần.** Không độc lập với người duyệt (trí nhớ ảnh), không độc lập hoàn toàn với các lượt chạy model LVL. Chưa thấy bằng chứng `_14` từng vào train | INFERENCE |
| Dùng được cho đánh giá nào | Đánh giá **vận hành** một lần theo F21 / F22, ghi giới hạn "người duyệt đã từng xem". **Không** dùng làm gold chuyên gia, **không** dùng lặp cho "keep if better" | INFERENCE · theo QĐ 59 |
| Cần gì để có đánh giá độc lập | Video LineVue **mới** chưa ai xem, hoặc người duyệt thứ hai chưa xem 2 video này | RECOMMENDATION · OWNER DECISION |

**Đề xuất (không tự làm):** ghi các số trên vào sổ tiếp xúc (REF-014 hoặc FID-002) khi chủ dự án cho phép sửa tài liệu.

### 4.3 Ba loại nhãn (P0-3)

| Loại | Có trong dự án | Ví dụ | Được dùng cho |
|---|---|---|---|
| **Expert gold** | **Chỉ Hydro**: 3.864 box, ≥ 4 chuyên gia Hydro-Québec, 7 lớp | H-gold | Đánh giá nghiên cứu (khâu A / B / G / C trên Hydro). Train model nền chỉ khi theo đúng fold, không dùng phần chấm |
| **Operational labels** | LineVue: 25 ảnh T11 (82 box) · Gold LineVue v1 LVL (50 ảnh / 188 vết) · nhãn v1.5 (**đã loại**, QĐ 10) · nhãn sửa nháp sau này | LV-op | Kiểm vận hành, train Stage 1 / 2 sau khi duyệt. **Không gọi là expert gold** (QĐ 62, F24) |
| **Time-benchmark labels** | **Chưa có** (F25 tập 1 ~10 ảnh vẽ tay, chưa làm) | — | Chỉ để đo giờ; **không vào train, không làm thước** (QĐ 57 / 58) |

`FACT`: Andy không phải chuyên gia cáp (QĐ 57 #341, QĐ 62). Báo cáo cũ gọi các ảnh Andy định vẽ là "gold LineVue", đó là sai (R3, R4).

### 4.4 Rủi ro hợp lệ toàn cục
1. **Hydro không có test độc lập** (QĐ 25: 5-fold là CV). Mọi số Hydro là ước lượng phát triển. `FACT`
2. **Rò định nghĩa:** card lớp và luật cặp được viết sau khi Andy xem 67 nhóm vết Hydro, mà EXP-017 chấm trên cả các nhóm đó. Muốn có số zero-shot sạch phải tách nhóm đã xem / chưa xem. `FACT` (EXP-017 dòng 26)
3. **So GPT vs Qwen trên Hydro chưa công bằng:** số GPT 74,4 là số cũ với cách hỏi và ngưỡng khác; số 0,69 chỉ trên 20 khung. `FACT`
4. **Thước LineVue là nhãn một người không chuyên gia**, cỡ nhỏ (25–50 ảnh), chỉ 5 ảnh Good ở gold v1 LVL. `FACT`
5. **Licence:** LVL ghi model train trên Hydro là CC BY-NC-SA, "chỉ nội bộ" (LVL-EXP-038 dòng 34), trong khi QĐ 164 nói dùng Hydro train model giao Kinectrics; văn bản giấy phép không có trong dự án. `UNKNOWN` · `OWNER DECISION`

---

## 5. ZERO-SHOT RESEARCH PLAN — NHÁNH A (Hydro)

`RECOMMENDATION`. Chưa duyệt, chưa chạy.

### 5.1 Câu hỏi khoa học
- **QA1:** VLM zero-shot **tìm được vùng lỗi** trên ảnh cáp Hydro đến mức nào (khâu A, không lớp và có lớp)?
- **QA2:** VLM **gọi đúng lớp** trên vùng đã biết đến mức nào, khi chỉ có prompt / có định nghĩa / có ảnh mẫu (khâu B)?
- **QA3:** Box VLM → SAM 3 cho mask / OBB tốt đến đâu so với box chuyên gia (khâu G)?
- **QA4:** Cả chuỗi (C) và số thao tác ước tính khi người sửa (T, mô phỏng trên nhãn chuyên gia)?

### 5.2 Dữ liệu và quy tắc không dùng gold
- **H-gold, 193 nhóm vết, 5-fold theo cụm đã khoá** (FID-001 v1.2).
- **Chia thêm một trục bắt buộc** (`OWNER DECISION`): **H-seen** = các nhóm Andy đã xem khi viết card / luật (67 nhóm, theo sổ tiếp xúc REF-014) · **H-unseen** = các nhóm còn lại.
  - Prompt, định nghĩa, anchor và ngưỡng chỉ được tạo / chỉnh trên H-seen hoặc phần train của fold.
  - **Số chính chỉ báo trên H-unseen.**
  - Số trên H-seen báo riêng, ghi "lạc quan".
- Anchor lấy từ ≥ 3 nhóm khác nhau ở phần train của fold (F13), không lấy từ nhóm chấm.
- Không chọn checkpoint / ngưỡng / model trên phần chấm. Đăng ký trước mọi cấu hình.
- `UNKNOWN`: số nhóm H-unseen theo từng lớp. Nếu một lớp có < 10 nhóm, kết luận lớp đó là INCONCLUSIVE (QĐ 11).

### 5.3 Điều kiện thử

| Mã | Điều kiện | Có phải zero-shot thuần | Ghi chú |
|---|---|---|---|
| P0 | Prompt-only, không tên lớp (khâu A không lớp) | Có | Mốc |
| P1 | Prompt + tên 7 lớp | Có | |
| P2 | Prompt + định nghĩa lớp (card) | Có, nếu card chỉ dùng văn bản công khai / H-seen | Phải ghi nguồn card |
| P3 | Prompt + ảnh mẫu (anchor) có nhãn | **Không: anchor-assisted / in-context few-shot** | Báo tách riêng, không gọi là zero-shot |

**Ứng viên model** (`OWNER DECISION` về danh sách và ngân sách):
- GPT: được dùng vì Hydro công khai.
- Qwen3-VL 2B; 4B phải sửa lỗi nạp trước (EXP-003).
- Tuỳ chọn: một open-vocabulary detector local (Grounding DINO / OWLv2 / YOLO-World — đã có trong F05 N8). Đây là **detector zero-shot**, không phải VLM, phải báo tách riêng.
- SAM 3 chỉ ở khâu G, **không** coi là bộ tìm và phân loại.

### 5.4 Metric và luật kết luận

| Khâu | Metric chính | Phụ |
|---|---|---|
| A | Recall và precision ghép **1–1** (tâm, FID-000 v0.6) **theo lớp và không lớp**; KTC 95 % bootstrap theo nhóm vết | IoU 0,3 / 0,5; FP / ảnh; theo cỡ vết |
| B | Top-1 macro 7 lớp + độ phủ + ma trận nhầm | Độ đúng trên phần không `uncertain`; 3 lượt nhất quán |
| G | Mask mIoU và OBB IoU / sai góc **so mask chuyên gia** (cần khoá FID-000 v0.7 trước) | Theo lớp gọn / dài |
| C | F1 có lớp ghép 1–1 | Ước số thao tác (xoá / thêm / sửa / đổi lớp) so nhãn chuyên gia |

**Luật** (đăng ký trước; mọi mức là `PROPOSED`):
- **PASS** cho một (model × điều kiện × lớp) khi cận dưới KTC của metric chính ≥ ngưỡng owner duyệt.
- **FAIL** khi cận trên < ngưỡng.
- **INCONCLUSIVE** khi KTC cắt ngưỡng, hoặc lớp có < 10 nhóm H-unseen.
- **NOT_RUN** khi có lý do ghi rõ.

### 5.5 Điều kiện bắt đầu / kết thúc

| | Nội dung |
|---|---|
| Bắt đầu | Owner duyệt §5 · sổ H-seen / H-unseen khoá sha · FID-000 v0.7 khoá (chỉ cần cho G) · ngân sách GPT |
| Kết thúc | Bảng A / B / G / C theo model × điều kiện × lớp, có KTC, báo cáo + sổ cái |
| Kết luận được phép | "VLM X ở điều kiện Y đủ / chưa đủ làm nguồn nháp cold start cho lớp Z **trên Hydro**". **Không** suy sang LineVue |

---

## 6. LINEVUE PRODUCT VALIDATION PLAN — NHÁNH B

`RECOMMENDATION`. Phần lớn đã có thiết kế đã duyệt trong CONS-028 F21–F27 và F32. Ở đây chỉ gom lại và chỉ chỗ thiếu.

### 6.1 Câu hỏi
- **QB1:** Có nguồn nháp nào (VLM / detector / hợp nhiều nguồn) làm **giảm giờ người / ảnh** so với vẽ tay trên LineVue không?
- **QB2:** Chất lượng nhãn sau sửa có giữ được không? Đo bằng chỉ số vận hành, không phải recall chuyên gia (F26 (2)).
- **QB3:** Vòng Stage 1 → Stage 2 có chạy được với người dùng duy nhất không (J-9 #3)?

### 6.2 Dữ liệu
- **Ảnh LineVue ngoài `_09` / `_14`:** 2.241 − 420 = 1.821 ảnh. Đây là phép trừ; chưa trừ ảnh `old_defect_folder` (39 ảnh, QĐ 29).
- **Tập 1 — mốc vẽ tay ~10 ảnh** (F25, ngoại lệ QĐ 58): chỉ để đo giờ.
- **Tập 2 — lô sửa đầu** (F25): cân bằng theo video / cụm, khác tập 1.
- **`_09`:** nghiệm thu một lần sau khi khoá pipeline v0 (F21 / F22).
- **`_14`:** niêm phong đến khi bàn giao.

### 6.3 Metric
- T_manual, T_assisted (gồm cả thời gian máy / API) → R = (T_assisted − T_manual) / T_manual. Tuyên bố "−20 %" chỉ khi cận trên KTC < −0,20 (F26).
- % box giữ / xoá / sửa hình / đổi lớp, `human_added` / ảnh, `uncertain` theo lớp (F25, F27).
- Trên `_09`: độ phủ so với premarks (N-1, F21), **không gọi là recall**.

### 6.4 Phần thiếu để chạy được
1. **Pipeline v0 một người dùng** (J-9 #3): nguồn nháp → SAM 3 → CVAT đẩy / lấy → đếm nhãn → train / retrain → chấm. AutoLine chưa có. LVL có `cvat_client`, `stage2.py` và adapter (LVL-EXP-040 / 059). **Chép chọn lọc theo QĐ 170** là phương án rẻ nhất (`RECOMMENDATION`).
2. **Tập đánh giá dùng lặp cho "keep if better"** (J-8) trên LineVue: **chưa có**. Lựa chọn (`OWNER DECISION`):
   - (a) dùng Hydro gold cho quyết định giữ / bỏ model nền;
   - (b) dựng tập vận hành LineVue dùng lặp, gắn nhãn rõ "không độc lập";
   - (c) chấp nhận giữ / bỏ theo chỉ số vận hành của lô sau.
3. **Nguồn nháp cho lô sửa đầu:** chọn từ kết quả nhánh A cộng LVL-EXP-038. Ứng viên hiện có số tốt nhất trên LineVue là **GPT cắt dải ×2** (F1 0,44). Model Hydro chỉ vào nếu có kế hoạch mới đo trước cách dùng đã chuẩn hoá (`OWNER DECISION`).

### 6.5 Luật
- **PASS:** cận trên KTC R < −0,20 **và** `human_added` / ảnh ≤ ngưỡng owner đặt.
- **FAIL:** cận dưới R ≥ 0.
- **INCONCLUSIVE:** còn lại, hoặc quá ít video.
- Ngưỡng `human_added`: `PROPOSED`, dựng theo §6.6.

### 6.6 Cách dựng ngưỡng "Good enough" (P0-4)
`RECOMMENDATION`. Mọi ngưỡng là `PROPOSED` cho đến khi owner duyệt.
1. **Đo giá từng thao tác** trong tập 1 và lô sửa đầu: giây / thêm box, xoá, sửa hình, đổi lớp, sửa mask.
2. **Điểm hoà vốn:** nháp có lợi khi Σ(thao tác × giá) + thời gian máy < T_manual. Từ đó suy ra precision / recall tối thiểu theo lớp. LVL-EXP-005 cho thấy precision thấp làm số xoá bùng nổ.
3. **Trọng số rủi ro bỏ sót theo lớp:** owner chỉ định lớp nào bỏ sót nguy hiểm hơn, ví dụ broken. Lớp nguy hiểm cần biên an toàn recall lớn hơn.
4. **Số nhóm vết độc lập:** lớp có < ~30 vết độc lập (QĐ 11, 56) thì không đặt cổng riêng, chỉ báo.
5. **Cỡ / độ khó vết:** báo theo cỡ, vì vết LineVue nhỏ (cạnh ngắn trung vị 27,8 px, RPT-010).
6. **Chất lượng hình học:** ngưỡng mask / OBB chỉ đặt sau khi khoá FID-000 v0.7.
7. **Mục tiêu kinh doanh:** −20 % giờ (QĐ 56). Owner xác nhận còn đúng không.

---

## 7. ARCHITECTURE COMPARISON

| Tiêu chí | **A. VLM-first** | **B. Hybrid** | **C. Detector-first** |
|---|---|---|---|
| Mô tả | VLM tìm vùng + gọi tên; SAM 3 lo hình học; người duyệt; train Stage 2 khi đủ nhãn | Nhiều nguồn đề xuất vùng (VLM, detector Hydro, open-vocab, sau này model dự án) hợp lại hoặc chọn theo lớp; SAM 3 lo hình học; người duyệt; vòng học | Detector giám sát (RF-DETR Hydro) là nguồn chính; VLM hỗ trợ gọi tên / kiểm; người duyệt |
| Khớp James | **Cao nhất** (J-3, J-4 nguyên văn) | Cao: ô 3 thêm nguồn; khớp QĐ 5 nếu model nền có cổng | **Thấp ở cold start** (đổi J-3); khớp Stage 2 (J-8) |
| Đáp ứng zero-shot | Có | Có, nếu nhánh VLM chạy thật và báo riêng | **Không** ở cold start: detector là giám sát trên Hydro. Chỉ "zero-shot" theo nghĩa 0 nhãn LineVue (`ZERO_SHOT_PRETRAINED`, F03) |
| Bằng chứng ủng hộ | GPT LineVue F1 0,44 (tốt nhất trong các nguồn zero-shot đã đo); GPT Hydro F1 0,69 (20 khung) | Không nguồn nào thắng cả hai miền (§4.1); LVL-EXP-054 cho thấy hợp nguồn tăng R nhưng tăng FP | Hydro giám sát F1 0,64–0,66 (trong miền) |
| Bằng chứng chống | Qwen LineVue ~đoán mò; GPT R chỉ 0,31; cả chuỗi Qwen F1 0,01; sửa nháp Qwen ~6–8 lần thao tác | Phức tạp hơn; cần luật hợp đăng ký trước | **Model Hydro dùng thẳng: 125 / 137 box ngoài cáp** (LVL-038); vết LineVue nhỏ hơn; 3 / 7 lớp chưa thấy ở pilot |
| Giả định chưa kiểm | GPT tìm vùng tốt trên Hydro với mẫu đủ; GPT không gian lận do ảnh công khai | Có cách hợp nguồn giảm giờ người | Chuẩn hoá ảnh / fine-tune khắc phục lệch miền |
| Rủi ro | Phụ thuộc API (chi phí, đổi model); recall thấp | Tốn công đo, dễ sa vào tối ưu | Lệch miền; licence model Hydro (§4.4-5); lệch QĐ 5 |
| Chi phí | Thấp (GPT ~5 USD / 50 ảnh ở LVL-037) | Trung bình | GPU nhiều giờ / lượt; công dựng dữ liệu |
| Điều kiện để chọn | Nhánh A PASS khâu A cho các lớp chính **và** lô sửa đầu nhánh B PASS | Mặc định làm **khung**; chọn nguồn bên trong bằng số | Có kế hoạch mới (không phải EXP-018) chứng minh vượt lệch miền trên LineVue, và licence rõ |

`INFERENCE`: không có phương án nào đủ bằng chứng để chọn dứt khoát lúc này. Nếu chọn C bây giờ, ta dựa vào giả định đang có bằng chứng ngược. Nếu chọn A bây giờ, ta dựa vào số GPT Hydro chỉ có 20 khung.

---

## 8. RECOMMENDED ARCHITECTURE

`RECOMMENDATION`. Cần `OWNER DECISION`.

**Khung Hybrid, các nguồn đề xuất là module có giao diện chung:**
```
ảnh → [module đề xuất vùng: list(box, điểm tin, lớp?, nguồn)]
        ├─ VLM: GPT (cắt dải ×k), Qwen
        ├─ open-vocab detector (tuỳ chọn)
        ├─ model nền Hydro (chỉ khi có kế hoạch mới và qua cổng LineVue — QĐ 5)
        └─ model dự án (Stage 2, train trên nhãn LineVue đã duyệt)
     → [luật chọn / hợp nguồn, đăng ký trước, theo lớp]
     → [SAM 3: box → mask → OBB]  (chỉ hình học)
     → [CVAT: người sửa; log provenance + thao tác + thời gian]
     → [đếm nhãn đã duyệt → train / retrain (F32)]
     → [giữ / bỏ model theo tập đánh giá owner chọn (§6.4-2)]
```

**Điều kiện và giả định:**
1. Nguồn nào đi vào lô sửa đầu do số nhánh A cộng LVL-038 quyết, theo luật đăng ký trước. Không chọn theo cảm tính.
2. Nhánh VLM zero-shot phải chạy thật và báo riêng (QĐ 5, 29).
3. Model nền Hydro chỉ vào khi qua cổng LineVue (QĐ 5). Muốn bỏ điều kiện này phải có QĐ mới thay QĐ 5 / 59.
4. Gold Hydro không bao giờ vào train (J-2 / J-6); fold chấm không vào train.
5. Nhãn LineVue luôn ghi `operational`, không gọi là expert gold.

---

## 9. REVISED ROADMAP

| # | Việc | Nhánh | Phụ thuộc | Bắt đầu khi | Kết thúc khi | Metric | Dữ liệu | Cần owner |
|---|---|---|---|---|---|---|---|---|
| 0 | GPT đánh giá báo cáo này → sửa → owner quyết §11 | — | — | nay | GPT "ĐẠT" + owner duyệt | — | — | Có |
| 1 | Sổ H-seen / H-unseen + khoá sha | A | 0 | owner duyệt 5.2 | sổ khoá, số nhóm / lớp | — | H-gold | Có |
| 2 | Khâu A Hydro: GPT, Qwen 2B (+4B sau khi sửa nạp), tuỳ chọn open-vocab; P0 / P1 / P2 / P3 | A | 1 | README EXP mới APPROVED | bảng A theo lớp, có KTC | §5.4 A | H-unseen | Có (ngân sách) |
| 3 | Khâu B trên H-unseen (M1 ± anchor) | A | 1 | như 2 | bảng B | §5.4 B | H-unseen | Có |
| 4 | Khoá FID-000 v0.7 → khâu G (SAM 3 từ box GPT / chuyên gia) | A | 2 | FID-000 v0.7 APPROVED | bảng G | §5.4 G | H-unseen có mask | Có |
| 5 | Pipeline v0 một người dùng (chép chọn lọc LVL) + test tích hợp | B | 0 | FID pipeline APPROVED | 1 lô giả chạy thông, không tay ngoài CVAT | thông / không | ảnh LineVue ngoài `_09` / `_14` | Có |
| 6 | Mốc vẽ tay ~10 ảnh (F25 tập 1) + đo giá thao tác | B | 5 | — | T_manual có KTC | phút / ảnh | tập 1 | Có |
| 7 | Chọn nguồn nháp cho lô sửa đầu (luật đăng ký trước) | A → B | 2, 6 | — | QĐ chọn nguồn | — | — | Có |
| 8 | Lô sửa đầu (F25 tập 2) → cổng tạm F26 | B | 5, 6, 7 | ngưỡng §6.6 duyệt | PASS / FAIL / INCONCLUSIVE | R, `human_added` | tập 2 | Có |
| 9 | Khoá pipeline v0 → nghiệm thu `_09` một lần (F21 / F22) | B | 8 PASS | — | báo cáo nghiệm thu | độ phủ premarks | `_09` | Có |
| 10 | Stage 1 → train v1 khi đủ (F32) → Stage 2 → retrain / keep | B | 9 | — | đường học + giờ theo lô | giờ, chỉ số vận hành | ảnh train LineVue | Có (§6.4-2) |
| 11 | Bàn giao: `_14` một lần | B | 10 | — | báo cáo bàn giao | như 9 | `_14` | Có |

**Không mở thí nghiệm nào ngoài bảng trên** khi chưa chỉ ra câu hỏi QA / QB mà nó trả lời. **EXP-018 B3 không chạy.**

---

## 10. CORRECTION BACKLOG

Không tự sửa. P0 = chặn hướng đi · P1 = sai lệch quan trọng · P2 = dọn dẹp.

| # | Mức | Vấn đề | File / ID | Đề xuất sửa |
|---|---|---|---|---|
| C1 | P0 | QĐ 5 (model nền chỉ khi qua cổng) mâu thuẫn CONS-028 F03 / F28 + QĐ 88 (nháp ngay) | CONS-028 §4; QĐ 5, 59, 88 | Owner chọn và ghi QĐ hoà giải |
| C2 | P0 | Không có tập LineVue dùng lặp cho "keep if better" (J-8) | FID-002 DRAFT; F22 | Owner chọn (a) / (b) / (c) ở §6.4 |
| C3 | P0 | Số zero-shot Hydro bị nhiễm do card / luật viết sau khi xem 67 nhóm | ALN-EXP-017 dòng 26; REF-014 | Tách H-seen / H-unseen trước mọi số zero-shot mới |
| C4 | P0 | `_09` / `_14` đã tiếp xúc nhiều hơn mức hồ sơ ghi | §4.2; FID-002; REF-014 | Ghi sổ tiếp xúc; nhãn "độc lập một phần" |
| C5 | P1 | EXP-018 kế hoạch sai, vẫn DRAFT; `scripts/s1_stage0.py` chưa commit | experiments/ALN-EXP-018; scripts/s1_stage0.py | Owner cho đánh dấu REJECTED; giữ code làm tham khảo hay bỏ |
| C6 | P1 | Qwen 4B INVALID RUN chưa giải thích | ALN-EXP-003 §5 | Sửa nạp ở môi trường riêng nếu nhánh A cần 4B |
| C7 | P1 | FID-000 v0.7 (mask / OBB) chưa khoá → khâu G không có thước chính thức | FID-000; CONS-028 F16 | Viết v0.7 trước bước 4 |
| C8 | P1 | Licence model train trên Hydro: CC BY-NC-SA "chỉ nội bộ" (LVL) vs QĐ 164 "giao Kinectrics" | LVL-EXP-038 dòng 34; QĐ 164 | Owner xác nhận văn bản giấy phép |
| C9 | P1 | Báo cáo audit.md v0.2 có 9 kết luận sai (R1–R9) | docs/records/Andy_Note/audit.md | Đánh dấu SUPERSEDED bởi tệp này |
| C10 | P1 | gpt_audit.md có 5 chỗ khác nguồn (§1.4) | gpt_audit.md dòng 95–99 | GPT tự xem xét |
| C11 | P1 | EXP-015 (dải cáp LineVue SAM 3) DRAFT không chạy | ALN-EXP-015 | Owner quyết còn cần không (GPT cắt dải cần mask dải) |
| C12 | P2 | Quản trị lấn sản phẩm (90 QĐ, 37 CONS, ~2.475 dòng code quản trị / 5 ngày) | §1.1-12 | Owner quyết mức hồ sơ tối thiểu |
| C13 | P2 | Hydro không có test độc lập (QĐ 25) — số Hydro chỉ là CV | FID-001 | Ghi rõ trong mọi báo cáo; owner xét có cần niêm phong lại một phần H-unseen không |
| C14 | P2 | 7 lớp cố định vs pilot LineVue chỉ thấy 4 / 7 lớp (25 ảnh) | RPT-010 §3; FID-007 | Báo theo lớp có mặt; không kết luận sự vắng mặt với 25 ảnh |

---

## 11. OWNER DECISION REGISTER

| # | Quyết định cần Andy | Lựa chọn | Đề xuất Claude |
|---|---|---|---|
| OD1 | Chấp nhận cấu trúc 2 nhánh A / B và thứ tự §9 | có / sửa | có |
| OD2 | Hoà giải QĐ 5 vs QĐ 59 / 88 (C1) | (i) giữ QĐ 5: model nền chỉ khi qua cổng · (ii) giữ QĐ 59: nháp ngay · (iii) quyết sau nhánh A | (iii) |
| OD3 | Chấp nhận khung Hybrid (§8), chọn nguồn bằng số | có / A / C | Hybrid |
| OD4 | Tách H-seen / H-unseen làm luật cho nhánh A | có / không | có |
| OD5 | Danh sách model ứng viên + ngân sách GPT nhánh A | GPT, Qwen 2B / 4B, open-vocab? | GPT + Qwen 2B bắt buộc; 4B và open-vocab tuỳ chọn |
| OD6 | Anchor tính là "anchor-assisted / few-shot", báo tách | có / không | có |
| OD7 | Phương pháp dựng ngưỡng Good enough (§6.6); mọi ngưỡng `PROPOSED` đến khi duyệt | có / sửa | có |
| OD8 | Tập đánh giá cho "keep if better" trên LineVue (§6.4-2) | (a) / (b) / (c) | chưa đề xuất — cần ý owner |
| OD9 | Xác nhận trạng thái `_09` / `_14` = "độc lập một phần", giữ vai trò F21 / F22 | có / khác | có; cân nhắc xin video mới cho đánh giá độc lập |
| OD10 | EXP-018: đánh dấu REJECTED; có cần viết kế hoạch mới cho model nền Hydro không | có / không | REJECTED; chỉ viết lại nếu OD2 = (i) hoặc (ii) |
| OD11 | Licence model train trên Hydro dùng cho khách (C8) | — | cần văn bản |
| OD12 | Mức hồ sơ tối thiểu (C12) | — | 1 README / EXP + 1 báo cáo / giai đoạn + sổ cái |
| OD13 | Chép chọn lọc code pipeline LVL (CVAT, stage2) cho bước 5 | có / không | có |

---

## 12. AUDIT COVERAGE & UNKNOWNS

### 12.1 Đã kiểm tra
- 3 slide James (ảnh) · 116 tệp `docs/records/source/`, đọc kỹ: QĐ 5, 10, 19, 25, 29, 56, 57, 59, 62, 88, 89 và nguồn RPT-037, QĐ 170 · CONS-028 bảng F01–F32 (dòng 56–190).
- README §5 (kết luận) của 10 EXP AutoLine · RPT-010 · FID list và trạng thái · SO_KE_THUA · DATASET_TABLE.
- README §5 của LVL-EXP 001–006, 008, 010–014, 017, 018, 021, 025, 036–038, 040–042, 053, 054, 056, 059, 060; tiêu đề và trạng thái của mọi LVL-EXP (001–063).
- Đếm `_09` / `_14` trong tệp kết quả LVL và AutoLine (regex tên tệp).
- [gpt_audit.md](gpt_audit.md) dòng 34–117 và 907–1219.

### 12.2 Chưa kiểm tra / không truy cập được
- Nội dung chi tiết LVL-EXP 022–024, 030–035, 039, 043–052, 055, 057–063.
- Dự án CAL / Auto_Label: số RF-DETR 80,6–83, GPT-6 72,1 chỉ có qua trích dẫn.
- Văn bản giấy phép Hydro / Kinectrics (không có trong dự án).
- Sổ tiếp xúc REF-014: chưa mở để xác minh con số 67 nhóm (con số lấy từ README EXP-017).
- Toàn văn CONS-028 ngoài bảng F; 36 CONS khác; SRS / SOFTWARE_ARCHITECTURE bản hiện hành.
- [gpt_audit.md](gpt_audit.md) dòng 118–906: đọc tiêu đề, chưa đọc toàn văn.
- Không chạy lại bất kỳ số nào (V0 chỉ ở mức đếm tệp).

### 12.3 Chưa biết (`UNKNOWN`)
- Số nhóm H-unseen theo lớp.
- Có mask chuyên gia Hydro cho bao nhiêu box trong kho AutoLine (LVL có 644 mask TRAIN v3).
- Ai đã xem 8 ảnh `_09` / `_14` trong bộ kiểm mắt EXP-011.
- Hiệu quả GPT tìm vùng trên Hydro với mẫu đủ.
- Lệch miền Hydro → LineVue khi đã chuẩn hoá ảnh / fine-tune.
- Giờ người thật cho vẽ tay và cho sửa nháp trên LineVue.
- James có chấp nhận các thay đổi QĐ 4 / 57 so với slide không (chưa hỏi, theo QĐ 19).

---

## 13. TRẢ LỜI §XI CỦA ALN-CLARIFY-001

1. **Đã kiểm tra:** §12.1.
2. **Không tìm thấy / chưa truy cập:** §12.2. Không tìm thấy văn bản James nào ngoài 3 slide; không có văn bản giấy phép Hydro.
3. **Kết luận cũ phải rút lại:** R1–R9 (§1.3).
4. **Đã sửa:**
   - Khôi phục nhánh zero-shot Hydro (§5).
   - Mô tả `_09` / `_14` có số liệu tiếp xúc (§4.2).
   - Tách 3 loại nhãn (§4.3).
   - Bỏ ngưỡng mặc định, thay bằng phương pháp dựng ngưỡng (§6.6).
   - Tách đánh giá A / B / G / C / T (§4.1).
   - So sánh 3 kiến trúc (§7).
   - Roadmap 2 nhánh (§9).
5. **Chưa thể kết luận:** §12.3. Riêng việc chọn VLM-first hay detector-first: chưa đủ bằng chứng (§7).
6. **Bộ báo cáo mới:** [audit_v2.md](audit_v2.md), **v1.0**, nộp GPT vòng 1. Chưa được GPT duyệt.
7. **Hành động ngoài phạm vi:** **không có.**
   - Chỉ đọc tệp trong `D:\AutoLine` và `D:\LineVue_Label`, đếm bằng lệnh chỉ đọc.
   - Tệp duy nhất được ghi trong lượt này là `audit_v2.md`.
   - Trước lệnh này (cùng phiên 14), tôi đã ghi `audit.md` v0.1–v0.2 theo yêu cầu trước đó của Andy.
   - Không chạy thí nghiệm, không sửa code / dữ liệu / model / prompt / taxonomy / gold, không commit.
   - Chưa ghi PROJECT_STATUS / sổ cái, vì lệnh khoá phạm vi.
8. **Quyết định cần chủ dự án:** OD1–OD13 (§11).

**TRẠNG THÁI: CHỜ GPT ĐÁNH GIÁ VÒNG 1 — CHƯA ĐƯỢC TRIỂN KHAI.**
