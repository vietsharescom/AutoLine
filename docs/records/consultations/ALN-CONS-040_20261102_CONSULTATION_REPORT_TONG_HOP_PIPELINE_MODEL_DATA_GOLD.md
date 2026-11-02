# ALN-CONS-040 — Tổng hợp tư vấn CONS-039: pipeline theo đề bài — model ↔ dataset, zero-shot / few-shot, kết hợp model, gold, nhận dataset khách, bộ lớp 3 tầng
ID: ALN-CONS-040 | Version: v0.2 | Status: DRAFT | Date: 2026-11-02
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-039](ALN-CONS-039_20261102_CONSULTATION_REQUEST_LUU_DO_VA_DU_LIEU_THEO_STAGE.md) v0.3 · ALN-138 · QĐ 5 / 14 / 29 / 56–58 / 62 / 84 / 88 / 89 / 91 · ALN-CONS-028 F01–F32 · ALN-CONS-034 B01–B18 · ALN-RPT-012 v0.1 (câu hỏi treo T1–T4) · Andy_Note/bang_ket_qua_thi_nghiem.md v1.1
Nguồn tư vấn: Claude · Copilot · GPT — nguyên văn ở `ALN-CONS-039/` (không sửa). **Grok: chưa gửi.**
Dự án: AutoLine (project_id: autoline)

<!-- Andy #717 (phiên 15): "viết tổng hợp báo cáo trình andy duyệt. báo cáo phải đầy đủ chi tiết không bị sót. nếu có xung đột hay chưa thống nhất trình andy duyệt."
     Tệp này KHÔNG tạo quyết định. Mọi dòng "Andy chọn" ở §4.2 chỉ thành luật khi Andy duyệt → QĐ mới. QĐ 91 (E1–E3) giữ nguyên tới khi có QĐ mới. -->

> **TRÌNH ANDY DUYỆT — đọc theo thứ tự:**
> 1. §0 tóm tắt 1 phút.
> 2. **§4.1** các điểm đã thống nhất: Andy duyệt **cả khối** hoặc gạch dòng nào không đồng ý.
> 3. **§4.2** các điểm còn xung đột / chưa thống nhất: **Andy chọn từng dòng** (cột "Andy chọn").
> 4. §6 việc tiếp theo sau khi duyệt.

## 0. Tóm tắt 1 phút
1. **Ba nguồn cùng hướng chính:**
   - Cold start = **GPT zero-shot**.
   - SAM 3 chỉ làm hình học.
   - Stage 2 = **detector học trên nhãn khách đã duyệt**.
   - **Hydro = gold nghiên cứu duy nhất**; LineVue chỉ có nhãn vận hành.
   - **Giữ bộ lớp 3 tầng.**
   - **Model nền RF-DETR Hydro chưa đủ căn cứ làm nguồn nháp chính.**
   - Không few-shot VLM, không đầu tư thêm GPT gọi tên / Qwen / Grounding DINO.
2. **Nguồn tốt nhất: GPT** — 11 / 11 câu, đúng khuôn, phản biện thật, sửa đúng 4 chỗ trong đề xuất Claude. Copilot rõ 4 / 11 câu; lượt 1 dùng số sai chuẩn và đề xuất EXP-018 đã bị bác. Claude không độc lập (soạn phiếu).
3. **Không đổi QĐ 91.** E1–E3 vẫn là việc duy nhất đang chuẩn bị. Các QĐ sửa ở đây chủ yếu là **cách hiểu và luật cho các bước sau** (Stage 2, J18, khách mới).
4. **19 điểm đã thống nhất** (§4.1) — đề xuất duyệt cả khối.
5. **10 điểm còn xung đột / chưa thống nhất** (§4.2) — Andy chọn từng điểm. **2 điểm phải chốt trước khi chạy E1:** X1 (P1 `not_defect`) và X2 (ngưỡng dừng D6).

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| Claude (tự trả lời, **không độc lập** — soạn phiếu) | [claude_20261102_tu_van.md](ALN-CONS-039/claude_20261102_tu_van.md) (18.984 B, `b27ebf72`) | Phiếu CONS-039 §1, Q1–Q11 + phương án tổng thể (Andy #714) | 2026-11-02 |
| Copilot | [copilot_20261102.md](ALN-CONS-039/copilot_20261102.md) (204.449 B, `0ea02dce` — bản dán web lẫn HTML) | **Lượt 1:** bảng kết quả `bang_ket_qua_thi_nghiem.md` (không phải phiếu) · **Lượt 2:** phiếu CONS-039 §1 | 2026-11-02 |
| GPT | [gpt_20261102.md](ALN-CONS-039/gpt_20261102.md) (37.760 B, `45caf082`) | Phiếu CONS-039 §1, Q1–Q11 (đọc đề xuất Claude §1.4, **chưa đọc** bài trả lời riêng của Claude) | 2026-11-02 |
| Grok | — | **Chưa gửi** | — |

Phân tích chi tiết từng nguồn (cấp dòng): [claude_phan_tich_copilot_20261102.md](ALN-CONS-039/claude_phan_tich_copilot_20261102.md) · [claude_phan_tich_gpt_20261102.md](ALN-CONS-039/claude_phan_tich_gpt_20261102.md) (ý G01–G23).

## 2. Phân tích từng báo cáo
### 2.1 Claude (không độc lập)
- **Ý chính:** VLM-first ở cold start; model nền Hydro hạ xuống ứng viên, quyết bằng một phép đo rẻ có chuẩn hoá trên 25 ảnh pilot.
- **Đề xuất cụ thể — 6 chỗ tự đổi ý so với §1.4 của phiếu:**
  1. Cold start VLM-first.
  2. Tách "tìm" (detector 1 lớp) và "gọi tên" (theo hồ sơ); cổng Stage 2 theo tổng ~100 vết, ≥ 5 video (V3).
  3. 25 ảnh pilot = gold vận hành J02, dùng lặp.
  4. Chuyển giao: xen nguồn ngẫu nhiên theo ảnh.
  5. Ngưỡng dừng D6 xét cả ghép tâm.
  6. Stage 1 chỉ duyệt box, mask xem theo cờ.
  - Thêm: GPT chia cửa sổ dọc dải; bỏ "768 px cả ảnh" → ô dải cáp; P2 thêm chiều về số LineVue cũ (nay KHOÁ QĐ 92).
- **Điểm mạnh:** dùng số pilot thật (0 broken / bent / spaced → cổng theo lớp không bao giờ đạt). Phát hiện thiên vị neo khi "chấm ngầm".
- **Điểm yếu:**
  - Ngưỡng ~100 vết, 10–15 % niêm phong, 10 % xem lại = **V3**, không căn cứ.
  - Gọi pilot là "gold" — **SAI về tên** (GPT sửa).
  - Thiên lệch xác nhận vì là người soạn phiếu.

### 2.2 Copilot
- **Ý chính:** GPT cold start → người duyệt → RF-DETR Small Stage 2 → SAM 3 → người duyệt → train lại. Hydro = "source of truth", LineVue = "operational domain". Phép đo RF-DETR Hydro → LineVue chuẩn hoá = **"phép đo quan trọng nhất còn thiếu"**.
- **Đề xuất cụ thể:**
  - Dừng M2 thuộc tính, Qwen detect, Grounding DINO, mở rộng ontology / lớp mới.
  - Thứ tự tuần: E1 → RF-DETR Hydro → E2 → E3 → F26.
  - **Cảnh báo crushed** (Hydro 10 / 29, LineVue 0 / 33) → có thể lỗi ở định nghĩa, không ở model.
- **Điểm mạnh:**
  - Xác nhận độc lập hướng chính.
  - Ý crushed khớp ALN-129 (V0: ALN-129 có trong backlog).
  - Câu tách vai "Hydro = biết model đúng sai; LineVue = biết workflow dùng được không".
- **Điểm yếu / sai:**
  - Bỏ Q4, Q7, Q9, Q10; không theo khuôn; không nguồn.
  - Lượt 1 dùng số LineVue nhãn v1.5 làm bằng chứng — **SAI** (KHOÁ QĐ 92).
  - Đề xuất **EXP-018** làm ưu tiên 1 — **SAI** (Andy bác #689, trái QĐ 14).
  - "Gold LineVue độc lập hơn" không nói vẽ thế nào (dễ trái QĐ 57 / 62).
  - "N1-local" không có nghĩa trong hồ sơ.
  - Cổng F32 theo lớp, không thấy vấn đề lớp hiếm.

### 2.3 GPT
- **Ý chính:** đồng ý hướng chính; sửa A, C, D, E, F của §1.4. Giữ 12 bước, chỉ sửa cách gắn model, định nghĩa gold, cổng Stage 2, cách đánh giá model giữa các khách.
- **Đề xuất cụ thể (G01–G23):**
  - F03 hiểu lại.
  - RF-DETR Hydro đo **sau** E1–E3, là benchmark riêng.
  - Không gộp Hydro mặc định.
  - So COCO vs checkpoint Hydro.
  - **Licence CC BY-NC-SA** phải rà trước sản phẩm.
  - Cấu hình 15 epoch / 768 px chỉ là baseline; ≥ 3 seed.
  - Mask2Former không mặc định.
  - Pilot không gọi gold, chỉ dùng theo protocol E1.
  - **J18 hai cổng.**
  - 4 tầng gold.
  - Quy trình nhận khách 9 bước có đầu ra.
  - Không tự đặt tỉ lệ niêm phong.
  - Khách xác nhận hồ sơ lớp.
  - **Kiến trúc model 4 tầng** (định vị / phân loại / hình học / kiểm soát).
  - Model khai báo hồ sơ, không ép lớp.
  - P1 chỉ FP trên `not_defect` đã xác nhận.
  - Số cũ gắn nhãn `invalid_for_LineVue_Hydro7_quality_ranking`.
  - F16 thêm giờ người làm chỉ số chọn model.
- **Điểm mạnh:**
  - Đủ, đúng QĐ, không bịa nguồn (tự ghi "không có link").
  - Phản biện thật.
  - Ý J18 hai cổng giải câu hỏi treo T2.
  - Cách hiểu F03 giải mâu thuẫn F03 ↔ QĐ 5.
- **Điểm yếu:**
  - Hay chọn phương án hoãn / thận trọng, ít ngưỡng số. Luật dừng phép đo RF-DETR là "lỗi ngoài cáp nghiêm trọng" — không có số.
  - Đòi "người có thẩm quyền xác nhận `not_defect`" — dự án **không có** chuyên gia (QĐ 62).
  - Không xét lớp hiếm khi giữ F32 theo lớp.
  - Chưa xét D6 / ghép tâm, Stage 1 chỉ duyệt box (không đọc bài Claude).

## 3. So sánh các báo cáo — theo từng câu hỏi
| Q / chủ đề | Claude | Copilot | GPT | Claude kiểm chứng | Kết luận |
|---|---|---|---|---|---|
| Q1 cold start J03 | GPT zero-shot dải ×2 (+ chia cửa sổ) | GPT-6.1 Sol | GPT zero-shot là nguồn được thử chính | V1 (Hydro 72,1) | **Thống nhất** (A1) |
| Q1 SAM J04 / J11 | SAM 3 từ box; **Stage 1 chỉ duyệt box** | SAM 3 từ box | SAM 3 từ box; "mask đẹp không biến vùng sai thành đúng" | V2 (long scratch 0,36–0,40) | SAM từ box: **thống nhất** (A2) · chỉ duyệt box: **chưa xét** (X8) |
| Q1 Mask2Former J15 | khi đủ mask duyệt | — | không mặc định; SAM 3 baseline | V2 (chỉ số Hydro) | **Thống nhất** (A11) |
| Q2 model nền Hydro làm nguồn chính? | Không — ứng viên | Không — "giả thuyết lớn nhất chưa kiểm" | Không — ứng viên; F03 hiểu lại | V0 (125 / 137 ngoài cáp, chưa chuẩn hoá) | **Thống nhất** (A3) |
| Q2 đo RF-DETR chuẩn hoá 25 ảnh — khi nào | sau E1, song song | ưu tiên số 1 / sau E1 | **sau E1–E3**, benchmark riêng | — | **XUNG ĐỘT** (X3) |
| Q3 few-shot VLM | Không bây giờ | (Dừng M2) | Không; thí nghiệm riêng sau | QĐ 88 | **Thống nhất** (A5) |
| Q3 cổng Stage 2 (F32) | **tổng vết ~100 / ≥ 5 video** cho tầng định vị; theo lớp cho gọi tên | 30+ vết / lớp, ≥ 2 video | giữ F32 theo lớp, dải định hướng, không tự động; tên chế độ học khác nhau | V0: pilot 0 broken / bent / spaced | **XUNG ĐỘT** (X5) |
| Q4 kết hợp model | nối tiếp; xen ngẫu nhiên theo ảnh lúc chuyển giao | — | nối tiếp; song song chỉ trong benchmark; mỗi nhánh một nguồn | V1 (union FP × 4; nháp xấu 6–8 thao tác) | **Thống nhất** (A6) |
| Q5 gộp Hydro vào train | 3 nhánh thử | — | không mặc định; chỉ khi chứng minh có lợi | V2 (pretrain ngoài +1,4 không đạt) | **Thống nhất** (A7) |
| Q5 khởi tạo | COCO vs Hydro | Hydro → fine-tune | COCO vs Hydro, nếu lớp + licence cho phép | — | **Thống nhất** (A7) |
| Q5 cấu hình | ô dải cáp; bỏ 768 px cả ảnh; dừng sớm theo video | — | baseline; thử 768 px **cùng** cắt dải; ≥ 3 seed | V2 (A21 3,5 px; A22 ×1,8) | **Thống nhất** (A8) |
| Q5 licence Hydro | (T3 treo) | — | **phải rà trước sản phẩm** | V0: LVL ghi "chỉ nội bộ" | **Andy quyết** (X7) |
| Q6 Hydro gold | gold nghiên cứu duy nhất | source of truth | gold nghiên cứu chuyên gia hiện có | QĐ 10 | **Thống nhất** (A9) |
| Q6 pilot 25 ảnh | "gold vận hành J02", dùng lặp | — | **không gọi gold**; chỉ protocol E1 | QĐ 62, F24 | Tên: **thống nhất** (A10) · dùng lặp: **XUNG ĐỘT** (X4) |
| Q6 J18 | J02 + giờ người | — | **hai cổng** (Hydro + vận hành khách); thiếu bằng chứng → không giữ | — | **Thống nhất** (A12) — Claude nhận |
| Q6 tập đánh giá lặp từ Stage 1 | giữ 10–15 % theo video | "reference set độc lập hơn" | được, nếu tách trước, theo video, người duyệt không thấy dự đoán | Điều kiện "không thấy dự đoán" = phải vẽ mù | **Andy quyết** (X6) |
| Q7 nhận khách | 5 việc thêm (licence, lọc trùng, đo cỡ, seed, manifest hồ sơ) | — | 9 bước có đầu ra; không tự đặt tỉ lệ; khách xác nhận hồ sơ | — | Quy trình: **thống nhất** (A13, A14) · sửa lời QĐ 57: **Andy quyết** (X9) |
| Q8 bộ lớp 3 tầng | giữ; tách tìm / gọi tên | giữ — "phần tốt nhất" | giữ cho dữ liệu; **chưa đủ cho model** → 4 tầng | V0 (pilot thiếu lớp) | **Thống nhất** giữ 3 tầng (A15) · kiến trúc model 4 tầng: **Andy quyết** (X10) |
| Q9 P1 | đánh dấu theo luật trước E1; 2 số P | — | chỉ FP trên vùng **đã xác nhận + khoá**; chưa xác nhận → bỏ qua | — | **Andy quyết** (X1) — chặn E1 |
| Q9 P2 / P3 / P4 | đồng ý | — | đồng ý; P3 = hướng nghiên cứu | KHOÁ QĐ 92 thay P2 | **Thống nhất** (A16) |
| Q10 số cũ | bỏ số, giữ 6 bài học định tính | (lượt 1 vẫn dùng số v1.5 — KHOÁ QĐ 92) | giữ lịch sử, gắn nhãn `invalid_for_LineVue_Hydro7_quality_ranking` | — | **Thống nhất** theo GPT (A17) |
| Q11 dòng F cần sửa | F01 / F03 · D6 · F32 · F25 / F26 INCONCLUSIVE · J04 / J11 · J02 | Hydro → LineVue "lỗ hổng lớn nhất" | F01 · F03 · **F16 thêm giờ người** · F20 / F32 không tự động | — | F03 / F16: **thống nhất** (A4, A18) · D6: X2 · INCONCLUSIVE: X2 |
| Crushed 0 / 33 | (ALN-129 có sẵn) | **cảnh báo định nghĩa** | (rủi ro gọi tên) | V0 (T11) | **Thống nhất** nâng ALN-129 (A19) |

**Lưu ý:** ba nguồn cùng ý không có nghĩa là đúng (C4). Nhiều ý "thống nhất" ở đây vẫn dựa trên số **Hydro**, chưa có số LineVue đúng chuẩn.

## 4. Phương án tốt nhất — trình Andy duyệt

### 4.1 Đã thống nhất — đề xuất Andy duyệt cả khối (gạch dòng nào không đồng ý)
| Mã | Nội dung chốt | Nguồn đồng ý | Ghi vào đâu khi duyệt |
|---|---|---|---|
| A1 | **Cold start = GPT-6.1 Sol zero-shot** trên dải cáp (×2 là mốc, prompt trung tính — F05); là nguồn được đo trong E1–E3 | 3 / 3 | Giữ QĐ 91 |
| A2 | **SAM 3 (SAM 2 đối chứng) từ box** — chỉ tạo hình học, không xác nhận box / lớp | 3 / 3 | Giữ F15 |
| A3 | **Model nền RF-DETR 7 lớp Hydro = ứng viên**, không phải nguồn nháp chính mặc định cho LineVue / khách mới | 3 / 3 | Sửa F01 / F03 (cùng A4) |
| A4 | **Cách hiểu F03:** checkpoint Hydro *được chạy kỹ thuật trên ảnh khách để đánh giá chuyển miền khi có phạm vi duyệt; không tự động vào workflow người dùng trước khi qua cổng vận hành* — giải mâu thuẫn F03 ↔ QĐ 5 | GPT đề xuất · Claude · Copilot đồng ý | QĐ mới; RPT-012 §3.1 / §7 T1 |
| A5 | **Không few-shot VLM** ở cold start; xem lại sau khi có nhãn khách, như thí nghiệm riêng. Không đầu tư thêm GPT gọi tên M2 / Qwen tìm vết / Grounding DINO / GPT-4o | 3 / 3 | Giữ QĐ 88 |
| A6 | **Kết hợp model nối tiếp theo giai đoạn.** Không union / cascade ở cold start. Lúc chuyển giao GPT → detector: **benchmark song song, mỗi ảnh / nhánh chỉ một nguồn**, người duyệt không thấy nguồn kia; so giờ, `human_added`, `uncertain`, xoá / sửa / đổi lớp. Cascade chỉ khi có bằng chứng bỏ sót là nút thắt | Claude + GPT (Copilot không trả lời) | FID Stage 2 (FID-011) |
| A7 | **Stage 2 train chính trên nhãn khách đã duyệt theo hồ sơ.** Không gộp Hydro mặc định — chỉ là nhánh thử, giữ khi chứng minh có lợi trên khách. So khởi tạo **COCO** (mốc) vs **checkpoint Hydro** (khi lớp tương thích + licence cho phép) | Claude + GPT (+ Copilot khởi tạo Hydro) | FID-011 |
| A8 | **Cấu hình train Phụ lục A = baseline**, không phải tối ưu: thử ô dải cáp ở độ phân giải gốc / cỡ chuẩn QĐ 14 (768 px chỉ thử **cùng** cắt dải); kiểm cỡ vết sau tiền xử lý; chọn checkpoint bằng tập kiểm chia **theo video**; **≥ 3 seed** (hoặc ghi giới hạn) | Claude + GPT | FID-011 |
| A9 | **Hydro = gold nghiên cứu chuyên gia duy nhất** (5-fold theo cụm); không suy số Hydro sang LineVue | 3 / 3 | Giữ QĐ 10 / 25 |
| A10 | **Không gọi bất kỳ nhãn LineVue nào là "gold"** khi người duyệt không phải chuyên gia — dùng tên **"tập đánh giá vận hành" (operational evaluation set)**. Claude rút chữ "gold vận hành" | GPT sửa · Claude nhận | RPT-012 §4.4; mọi tài liệu |
| A11 | **Mask2Former không mặc định**; chỉ train khi có mask khách đã kiểm + benchmark mask riêng; SAM 3 là mask baseline. P3 sửa thành "hướng nghiên cứu dựa trên Hydro, chưa phải production" | 3 / 3 | bang_ket_qua §I.4; RPT-012 |
| A12 | **Luật J18 hai cổng:** (1) *nghiên cứu* — model mới không suy giảm bất hợp lý trên Hydro gold đã khoá (nếu model còn nhiệm vụ Hydro); (2) *vận hành khách* — không làm xấu chỉ số đăng ký trước trên tập đánh giá vận hành hợp lệ, **giờ người lô sau không tăng**, không suy giảm nghiêm trọng lớp trọng yếu. **Thiếu bằng chứng → "chưa đủ bằng chứng", không tự động giữ model mới** | GPT · Claude nhận | QĐ mới (giải T2 phần luật); FID-011 |
| A13 | **4 tầng đánh giá:** Hydro expert gold · tập đánh giá vận hành của khách · gold chuyên gia khách (chỉ khi khách có chuyên gia) · `_09` / `_14` một lần | GPT · Claude | RPT-012 §4.4 |
| A14 | **Quy trình nhận dataset khách 9 bước có đầu ra bắt buộc:** manifest + quyền dùng · báo cáo integrity (hỏng, trùng, metadata, thứ tự) · niêm phong (ID + hash + quy tắc mở) · EDA · phiên bản hồ sơ · phiên bản tiền xử lý · gom gần trùng + split manifest · evaluation plan · draft + log. Thêm: **lọc gần trùng trước khi chia** · **kiểm quyền gửi ảnh ra API**. **Không tự đặt tỉ lệ niêm phong cố định** — chọn theo video / cụm, ghi lý do. Không nhập nhãn cũ của khách khi chưa kiểm chuẩn | GPT + Claude | SRS bước 0–5 (khi tới khách 2) |
| A15 | **Giữ bộ lớp 3 tầng** (gói → danh mục → hồ sơ + khuôn nhãn, 5 trạng thái). Thêm lớp vào YAML ≠ model biết lớp đó; mỗi gói mới phải có **benchmark VLM riêng** | 3 / 3 | Giữ QĐ 84 + B17 |
| A16 | **P2 → thay bằng KHOÁ QĐ 92:** mọi nhãn + số LineVue nhãn v1.5 của LVL **khoá — cấm dùng** (không trích, không xếp hạng, không làm căn cứ); bỏ kết luận "GPT recall thấp trên LineVue". **P4:** tập đánh giá LineVue dài hạn là việc mở gấp | Claude + GPT | bang_ket_qua; RPT-012 §4.2 |
| A17 | **Số LineVue cũ:** không xoá khỏi lịch sử; gắn nhãn **`invalid_for_LineVue_Hydro7_quality_ranking`**; **KHOÁ QĐ 92: không trích trong tài liệu quyết định**, kể cả mô tả hành vi; chỉ còn trong hồ sơ lịch sử | GPT · Claude nhận | bang_ket_qua A2 / I.2 / I.3; RPT-012 §4.2 |
| A18 | **F16 bổ sung giờ người + thao tác sửa** làm chỉ số chọn model (cạnh A / B / G / C). **F20 / F32** là dải định hướng, **không tự động** train — phải xét phân bố video, lớp, chất lượng nhãn | GPT · Claude | QĐ sửa CONS-028 |
| A19 | **Nâng ưu tiên ALN-129** (kiểm mù luật crushed ↔ broken): crushed Hydro 10 / 29, LineVue 0 / 33 → nghi lỗi định nghĩa / luật, không chỉ model | Copilot · Claude | backlog ALN-129 |

### 4.2 Còn xung đột / chưa thống nhất — Andy chọn từng dòng
| Mã | Vấn đề | Phương án | Ai ủng hộ | Đề xuất tối ưu của Claude (vì sao) | Chặn gì | Andy chọn |
|---|---|---|---|---|---|---|
| **X1** | **P1 — chấm đen / mốc khi chấm E1.** Pilot 25 ảnh chưa đánh dấu `not_defect` | (a) chỉ FP trên vùng **đã xác nhận + khoá** trước E1; chưa xác nhận → bỏ qua (GPT) · (b) Andy đánh dấu `not_defect` **theo luật viết sẵn** (chấm đen / mốc / bóng / phản xạ trên dải, có hình mẫu), không chắc → `uncertain`; báo 2 số P (Claude) · (c) không đánh dấu, chấm như hiện tại | (a) GPT · (b) Claude | **(a) + (b) ghép:** Andy đánh dấu theo luật viết sẵn **trước E1** (thay cho "người có thẩm quyền" vì dự án không có chuyên gia — QĐ 62); chỉ vùng đã đánh dấu tính FP; còn lại bỏ qua; báo 2 số P. Công: ~25 ảnh, ước 30–60 phút (V3) | **Chặn E1** (vào README E1 — QĐ 91 D3) | |
| **X2** | **Ngưỡng dừng D6 của E1** (R < 0,2 và P < 0,5) tính bằng IoU 0,5 — box LineVue mảnh (cạnh ngắn trung vị ~28 px) | (a) giữ D6 như QĐ 91 · (b) D6 xét **cả ghép tâm**: IoU 0,5 chạm ngưỡng mà ghép tâm không → **chưa đủ bằng chứng**, không kết luận "không bật" · + luật INCONCLUSIVE của F26 (E2 ~10 / E3 ~20 ảnh → KTC rộng): INCONCLUSIVE = tiếp tục Stage 1 với nháp GPT **có theo dõi giờ** | (b) Claude · GPT / Copilot **chưa xét** | **(b)** — tránh loại GPT oan vì thước khắt khe với box mảnh (pilot T11: long scratch 39 / 82, cạnh ngắn trung vị 27,8 px — RPT-010). Thước chính vẫn IoU 0,5 | **Chặn E1** (sửa QĐ 91 D6) | |
| **X3** | **Phép đo RF-DETR Hydro chuẩn hoá trên 25 ảnh** — khi nào | (a) sau E1–E3, benchmark riêng (GPT) · (b) benchmark riêng, chạy **ngay sau khi E1 khoá cấu hình**, song song E2 / E3 (Claude) · (c) ưu tiên số 1, trước E2 (Copilot) | (a) GPT · (b) Claude · (c) Copilot | **(b):** chỉ chạy máy, không người xem, không vào E3 → không phá việc cô lập GPT; 0 USD, < 1 giờ GPU; trả lời sớm câu hỏi treo T1. README riêng, Andy duyệt; luật dừng **có số** (đề xuất: R ghép tâm < R GPT ×2 **và** P < 0,5 → không làm nguồn cold start, chỉ giữ làm khởi tạo). **Ngoài QĐ 91 → cần QĐ** | Không chặn E1 | |
| **X4** | **25 ảnh pilot: chỉ cho E1, hay dùng lặp** cho J05 / J18 | (a) chỉ theo protocol E1 (GPT) · (b) đổi tên `ops_eval_v1`, **dùng lặp theo protocol khoá** (không tune prompt / ngưỡng / checkpoint trên nó) + **loại khỏi train mọi khung cùng cụm / gần trùng** với 25 ảnh (Claude) | (a) GPT · (b) Claude | **(b):** pilot thoả các điều kiện GPT tự đặt cho tập đánh giá lặp (vẽ mù trước dự đoán, không train) trừ một điều kiện — tách cụm — và điều kiện đó sửa được bằng loại cụm khỏi train. Nếu chọn (a) thì J05 / J18 **không có tập nào** tới khi làm X6 | Không chặn E1; chặn Stage 2 | |
| **X5** | **Cổng mở Stage 2** (F32) | (a) giữ F32 theo lớp (≥ ~30 vết / lớp, ≥ 2 video), dải định hướng (GPT, Copilot) · (b) **hai cổng:** *định vị không lớp* mở theo **tổng vết độc lập** (Claude đề xuất ~100, ≥ 5 video — V3) · *phân loại theo lớp* giữ F32; lớp chưa đủ → GPT gợi ý + người chốt (Claude) | (a) GPT, Copilot · (b) Claude | **(b):** pilot LineVue có **0 broken / bent / spaced** (V0) → với (a) phần lớp hiếm không bao giờ mở; (b) khớp kiến trúc 4 tầng chính GPT đề xuất (X10). Con số 100 là V3 → ghi "dải định hướng", chốt bằng đường học LineVue thật | Chặn Stage 2 | |
| **X6** | **Tập đánh giá vận hành v2** (dài hạn, sau pilot) | (a) giữ một phần nhãn Stage 1 theo video, ghi "không độc lập" (Claude cũ) · (b) như (a) nhưng **người duyệt không được thấy dự đoán** → thực chất phải **vẽ mù ~10–15 ảnh / đợt** (GPT) · (c) chỉ dùng chỉ số vận hành của lô sau (không tập cố định) | (b) GPT | **(b)** nếu Andy chấp nhận công vẽ mù (~10–15 ảnh / đợt, V3); nếu không → (c) và ghi giới hạn. **Đụng QĐ 57 / 58** (vẽ tay chỉ để đo giờ) → cần QĐ | Chặn Stage 2 | |
| **X7** | **Licence Hydro CC BY-NC-SA** (NC = phi thương mại) cho dữ liệu / checkpoint dùng trong sản phẩm | (a) tách 2 phạm vi: **thử nghiệm** dùng được (QĐ 89) · **sản phẩm / bàn giao** chưa được tới khi rà quyền; mọi checkpoint ghi cờ `licence_scope` · (b) coi như dùng được mọi nơi | (a) GPT · Claude | **(a).** Claude không kết luận pháp lý được; cần Andy / bên pháp lý xác nhận (CLAUDE.md điều 4: licence hỏi Andy) | Chặn bàn giao (bước 11), không chặn E1 | |
| **X8** | **Stage 1: người duyệt mask?** | (a) người sửa cả box + mask (cách hiểu J12 / J16 hiện tại) · (b) **người chỉ duyệt box**; mask do SAM 3 từ box đã duyệt, người chỉ xem mask có cờ (Claude) | (b) Claude · GPT / Copilot **chưa xét** | **(b)** để giảm giờ người: long scratch ~½ vết LineVue và là lớp SAM kém nhất (0,36–0,40, V2). Mask chưa duyệt **không** dùng train model mask (A11) | Chặn thiết kế E3 / FID-009 | |
| **X9** | **Sửa lời QĐ 57** "khách mới chỉ đưa ảnh + prompt" | (a) giữ nguyên · (b) "khách **không vẽ**, nhưng cung cấp thông tin + **xác nhận hồ sơ lớp** (định nghĩa, ví dụ, mapping, ngoài phạm vi) trước cold start" (GPT) | (b) GPT · Claude | **(b)** — bài học v1.5: không có định nghĩa chuyên môn thì nhãn sai chuẩn. Không trái tinh thần QĐ 57 (khách vẫn không vẽ) | Không chặn E1; áp dụng khách 2 | |
| **X10** | **Kiến trúc model 4 tầng** cho khách khác lớp: *định vị* (không lớp / open-vocab) · *phân loại* theo hồ sơ · *hình học* · *kiểm soát* (5 trạng thái + người); model **khai báo** gói / hồ sơ / taxonomy / tiền xử lý / lớp hỗ trợ / nguồn train / metric; model Hydro7 gặp lớp ngoài → `out_of_scope`, không ép | (a) nhận làm **định hướng**, chưa code (đợt 2 B12, khi tới Stage 2) · (b) chưa nhận | (a) GPT · Claude (Copilot không thấy vấn đề) | **(a)** — giải mâu thuẫn "model nền 7 lớp" ↔ "bộ lớp linh động". Bổ sung QĐ 84 phần model | Không chặn E1 | |

### 4.3 Cần thử nghiệm?
| Việc | Loại | Kế hoạch tóm tắt | Khi nào |
|---|---|---|---|
| E1 (GPT tìm vùng) | EXP — **đã có QĐ 91** | Thêm vào README E1: kết quả X1 (luật `not_defect`) + X2 (D6 xét ghép tâm) + quy tắc `bat_dinh` | Bây giờ (ALN-132) |
| Phép đo RF-DETR Hydro chuẩn hoá (X3) | EXP mới — **cần QĐ** | 25 ảnh pilot · checkpoint Hydro · cắt dải + chuẩn hoá cỡ (QĐ 14) · không lớp · thước E1 (IoU 0,5 + ghép tâm) · đối chứng GPT cùng ảnh · không chỉnh sau khi xem · luật dừng có số (X3) · 0 USD | Theo X3 |
| Benchmark chuyển giao GPT ↔ detector (A6) | EXP — Stage 2 | Chia lô theo cụm video thành 2 nhánh; mỗi ảnh một nguồn; đo giờ + 6 thao tác | Khi qua cổng X5 |
| Stage 2 v1 (A7, A8) | FID-011 + EXP | Nhánh (a) COCO chỉ LineVue · (c) khởi tạo Hydro · (b) gộp Hydro (thử); ≥ 3 seed; chọn theo luật ghi trước, J18 hai cổng (A12) | Khi qua cổng X5 |
| ALN-129 crushed (A19) | EXP có sẵn | kiểm mù luật crushed ↔ broken | Nâng ưu tiên |

## 5. Không nhận — vì sao
| Ý | Nguồn | Vì sao không nhận |
|---|---|---|
| "Ưu tiên #1: EXP-018" | Copilot lượt 1 | EXP-018 đã bị Andy bác (#689): ảnh Hydro gốc chưa chuẩn hoá, trái QĐ 14. Ý định (đo chuyển miền sạch) chuyển thành X3 |
| Số LineVue nhãn v1.5 làm bằng chứng "GPT thắng" | Copilot lượt 1 | KHOÁ QĐ 92 — nhãn sai chuẩn. Kết luận "GPT cho cold start" vẫn đứng nhờ số Hydro + tính linh động lớp (A1) |
| "Gold LineVue — reference set độc lập hơn" (không nói cách làm) | Copilot lượt 1 | Vẽ gold mới trái QĐ 57 / 62; thay bằng X4 / X6 |
| "N1-local" | Copilot | Không có trong hồ sơ, không giải thích |
| Gọi 25 ảnh pilot là "gold vận hành" | Claude | Người không chuyên → không gọi gold (A10) |
| "Chấm ngầm nguồn kia trên nhãn đã duyệt" lúc chuyển giao | Claude §1.4 C | Thiên vị neo: nhãn duyệt sinh từ nguồn được hiện (A6) |
| Tỉ lệ niêm phong 10–15 % cố định | Claude | Không căn cứ (V3); chọn theo video / cụm (A14) |
| Cổng train Stage 2 tự động khi đạt số vết | (cách đọc F32 máy móc) | F32 là dải định hướng (A18) |
| Xoá số LineVue cũ khỏi lịch sử | (Claude "bỏ hết số") | Giữ lịch sử, gắn nhãn invalid (A17) |
| Gộp Hydro vào train LineVue mặc định | (§1.4 A dòng J14) | Không chứng minh có lợi; miền khác xa (A7) |
| "768 px" là cấu hình mặc định cho LineVue | (§1.4 A) | Chỉ là số Hydro; với LineVue phải đi cùng cắt dải (A8) |

## 6. Việc tiếp theo
1. **Andy duyệt §4.1** (cả khối hoặc gạch dòng) **và chọn X1–X10** ở §4.2.
2. Claude ghi **QĐ mới** (một QĐ gom A1–A19 + các X đã chọn) + nguồn nguyên văn trong `docs/records/source/` + sổ cái SC + PROJECT_STATUS.
3. Theo QĐ, Claude sửa:
   - **README E1** (ALN-132): X1, X2.
   - **ALN-RPT-012 v0.2**: A4, A10, A12, A13, A16, A17 + T1 / T2 / T3.
   - **bang_ket_qua v1.2**: A16, A17, P3.
   - **CONS-028**: ghi dòng F đã sửa — F01, F03, F16, F20, F32.
   - **backlog**: ALN-129 ưu tiên; việc mới cho X3 nếu chọn.
4. **(Tuỳ Andy) gửi Grok** phiếu CONS-039 §1. Hoặc gửi **GPT vòng 2** riêng X2 + X8 (hai điểm GPT chưa xét) + X4 / X5 (Claude phản biện lại GPT).
5. Sau QĐ: tiếp ALN-132 README E1 → Andy duyệt → chạy E1 (QĐ 91).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-02 | **KHOÁ QĐ 92** (Andy #719 / #720): bỏ mọi số LineVue nhãn v1.5 khỏi lập luận (§2, §3, A16, A17, X2, §5). Bảng sửa 18 chỗ theo GPT vòng 2 (claude_crosscheck_gpt_vong2) **chưa áp** — chờ Andy |
| v0.1 | 2026-11-02 | Tạo (Andy #717): tổng hợp 3 nguồn (Claude không độc lập · Copilot 2 lượt · GPT) cho phiếu CONS-039 v0.3; 19 điểm thống nhất (A1–A19) + 10 điểm xung đột / chưa thống nhất (X1–X10, 2 điểm chặn E1); Grok chưa gửi. **DRAFT chờ Andy duyệt** |
