# ALN-CONS-040 — FINAL — Tổng hợp rà soát CONS-039: pipeline theo đề bài — model ↔ dataset, zero-shot / few-shot, kết hợp model, gold, nhận dataset khách, bộ lớp 3 tầng (sửa ALN-CONS-028)
ID: ALN-CONS-040 | Version: v1.7 | Status: APPROVED | Date: 2026-11-17
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-039](../consultations/ALN-CONS-039_20261102_CONSULTATION_REQUEST_LUU_DO_VA_DU_LIEU_THEO_STAGE.md) v0.3 · **sửa [ALN-CONS-028](ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md) FINAL (bảng §4.3)** · ALN-138 · QĐ 5 / 14 / 29 / 56–58 / 62 / 83 / 84 / 88 / 89 / 91 / 92 / **93** · ALN-CONS-034 B01–B18 · [ALN-RPT-012](README.md) v1.0 (mục lục bộ FINAL) · [lưu đồ FINAL](luu_do_stage_0_1_2.html) · [bảng kết quả](bang_ket_qua_thi_nghiem.md)
Nguồn tư vấn: Claude · Copilot · GPT (vòng 1 + cross-check vòng 2) — nguyên văn ở `ALN-CONS-039/` (không sửa). Grok: không gửi.
Dự án: AutoLine (project_id: autoline)

> **[QĐ 374 — 2026-11-17, v1.7] PHẠM VI GIAI ĐOẠN 1 = CHỈ LINEVUE** ([nguồn](../source/20261117_andy_aln_qd374_pa2_linevue_truoc.md)): các dòng nói về Hydro **không áp dụng ở giai đoạn 1**, chuyển sang **giai đoạn 2** — **A3 / A4** (model nền Hydro chạy chuyển miền) · **A7** phần "gộp Hydro nhánh thử" · **A9** (Hydro gold nghiên cứu) · **A12** cổng (1) nghiên cứu Hydro · **A13** nguồn (1) Hydro expert gold. Model tìm box hiện hành `p23_hydro1_s0` (khởi tạo trọng số Hydro, train nhãn LineVue) **giữ nguyên** — ghi chú, không đổi. Nghiệm thu = Gold v2 video mới (SRS-CS-009 v3.11).
> **[QĐ 381 — 2026-11-18] VÒNG ĐỜI PILOT → BUILD → OPERATE → IMPROVE → RELEASE** ([nguồn](../source/20261118_andy_aln_qd381_vong_doi_phat_trien.md)): quy tắc [AIMS §15](../../iso/AIMS_MANUAL.md) · trạng thái từng thành phần `configs/lifecycle.yaml` · **Stage 1 = OPERATE** (lô theo AIMS §15.4, đo kèm) · luật "là lỗi" 3 vùng = IMPROVE · SAD v1.6b §4c · SRS-NFR-008. Không đổi kiến trúc / thuật toán.

> **[QĐ 324 — 2026-11-15, v1.6] HẾT HIỆU LỰC một phần — kiến trúc đích thắng** (lưu đồ `docs/records/Andy_Note/KIEN_TRUC_DICH_QD319.png` v1.4 · SOFTWARE_ARCHITECTURE v1.5 · SRS v3.9; Andy Tin #1687 "sửa hết lại cho phù hợp"):
> - **A1** "cold start = GPT zero-shot" → mọi nguồn candidate cùng chạy (RF 1 lớp + pixel + GPT Discovery) → Candidate Store (QĐ 319).
> - **A3 / A4** "model nền Hydro = ứng viên, không vào workflow" → RF-DETR 1 lớp = lưới vét **trong** workflow, checkpoint từ kho tri thức nền K0 (QĐ 313 / 319 / 323).
> - **A5** "tạm dừng GPT gọi tên M2" → GPT gọi tên qua cổng VLM (QĐ 318, FID-026).
> - **A6** "không union / cascade ở cold start" → hết (đã không chặn từ QĐ 107; nay thay hẳn bằng QĐ 319).
> - Mọi chỗ coi **Hydro là chuẩn lớp / chuẩn nhãn** → chuẩn = cây lớp AutoLine + bảng đặc tả có đo (QĐ 324). Gold khách: QĐ 322 (Gold là cổng chấm, giữ chỗ video).
> Các dòng khác (X1–X10, Gate, QĐ 92 khoá LineVue v1.5, gold không train …) giữ khi không mâu thuẫn tệp 0 của [RPT-012](README.md).

<!-- Andy #717: "viết tổng hợp báo cáo trình andy duyệt …" · #718: cross-check GPT vòng 2 · #719 / #720: QĐ 92 khoá nhãn LineVue v1.5 ·
     #724 / #725 (QĐ 93): "Duyệt toàn bộ theo đề xuất" + X8 "Có — người duyệt cả mask" + RPT-012 thành mục lục bộ FINAL · "TRÌNH LẠI BẢN CUỐI VÀ GHI VÀO ĐÚNG ISO".
     Nguồn QĐ: docs/records/source/20261102_andy_aln_qd93_duyet_bo_final.md -->

> **[QĐ 119 — 2026-11-04] SỬA (Andy "duyệt 0-B + 0-F" — [ALN-CONS-044](../consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) · [nguồn](../source/20261104_andy_aln_qd119_duyet_cons044_tu_dong_hoa.md)):** (1) **mục tiêu = tự động gán nhãn cao nhất**: máy điền sẵn box + lớp + mask, người xác nhận / sửa / kiểm mẫu; thước đo = công người / ảnh (+ ảnh gold cài ẩn); mức tự động L1 → L2 → L3 mở dần **theo lớp** — thay mọi câu "người chốt lớp" là thiết kế đích trong tệp này; (2) **cổng ô 5 = độ đúng nháp trên gold E3** (số chính **IoU 0,5** theo X2 / QĐ 94) — EXP-027: **YES có giới hạn**; **cổng giờ F26 (−20 %) không còn là điều kiện khép Stage 0 ở AutoLine — giờ người do Kinectrics đo** (EXP-031); (3) nguồn nháp Stage 0 / 1 = **gộp GPT v2.3 + RF-DETR Hydro 1** (không còn "chỉ GPT"), chưa khoá — so U2 / Hydro 1 / Hydro 7 / U5 ở vận hành; (4) tăng precision + gán lớp + mask theo CONS-044 D12 / D13 / D8.
> **[QĐ 268 — 2026-11-13] NHÁP STAGE 1 TỪ LÔ 2 = HẠNG 1 (B3 chỉ RF)** (Andy "đồng ý, duyệt" Tin #1304 — [nguồn](../source/20261113_andy_aln_qd268_duyet_huong_b3_kh1_w1.md)): cold start (lô 1) **giữ GPT zero-shot** (A1 không đổi); từ lô 2 nháp = RF-DETR p23 + lọc trùng **IoU ≥ 0,5** (NMS + gộp U2, thay IoMin) · GPT tắt · ngưỡng 0,3 · top-7 · dải cáp 8 px · gộp vết dài 0,5 sợi (`configs/stage1_nhap.yaml` `hang1_b3_qd268`). Căn cứ [ALN-RPT-039](../reports/ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md): Q4 @0,3 P 0,16 → 0,27 · F1 0,23 → 0,32 · thao tác 4,19 → 2,59 / ảnh; giá: R pilot 0,55 → 0,42 (Q4 0,39 → 0,38). Hướng tiếp "B3 + sửa theo bằng chứng" ([ALN-CONS-065](../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md) §0A.3), việc đầu W1 truy vết vết mất B3 (EXP-102). Đúng hướng lưu đồ "detector học nhãn duyệt thay dần GPT".
> **[QĐ 161 — 2026-11-07] SỬA X2 cho LineVue** (Andy "ok" — [nguồn](../source/20261107_andy_aln_qd161_iou_03_linevue.md)): **LineVue: ngưỡng IoU chính = 0,3** (P / R / F1 @ 0,3; AP30 khi có điểm), báo kèm IoU 0,5 + ghép tâm — vết LineVue mảnh (long scratch rộng TV 25 px: lệch 10 px → IoU 0,43). **Hydro giữ IoU 0,5**, kèm 0,3. Số cũ giữ nguyên; báo cáo mới ghi rõ thước theo bộ.
>
> **APPROVED — QĐ 93 (Andy, 2026-11-02).** Tệp này là **bản tổng hợp tư vấn hiện hành** của AutoLine và **sửa ALN-CONS-028** ở các dòng ghi trong §4.3. Dòng F nào của CONS-028 không có trong §4.3 thì **giữ nguyên**. Bộ FINAL đọc từ [ALN-RPT-012](README.md).
>
> **Giới hạn độc lập:** các nguồn có nhiều điểm cùng hướng nhưng **không phải 3 nguồn độc lập** — Claude soạn phiếu; GPT chưa đọc bài riêng của Claude; Copilot thiếu câu và lượt 1 dùng số đã khoá; Grok không tham gia. Đồng thuận không tự chứng minh đúng.

## 0. Tóm tắt 1 phút
1. **Hướng đã duyệt:**
   - Cold start = **GPT zero-shot** tìm vùng + gợi ý lớp, **người chốt**.
   - SAM 3 chỉ làm hình học (box → mask → OBB); **người duyệt cả box và mask** (X8).
   - Stage 2 = **detector học trên nhãn khách đã duyệt**.
   - **Hydro = gold nghiên cứu chuyên gia duy nhất**; LineVue chỉ có nhãn vận hành.
   - **Giữ bộ lớp 3 tầng**; kiến trúc model 4 tầng là định hướng.
   - **Model nền RF-DETR Hydro = ứng viên**, không phải nguồn nháp chính mặc định.
   - Tạm dừng đầu tư GPT gọi tên M2 / Qwen tìm vết / Grounding DINO trong phase này.
2. **Không đổi mục tiêu QĐ 91** (E1 → E2 → E3 → F26). QĐ 93 chỉ **bổ sung luật đo** cho E1 (X2) và **luật cho các bước sau** (Stage 2, J18, khách mới).
3. **Trên LineVue chưa có số tìm vết hợp lệ nào** (nhãn v1.5 — KHOÁ QĐ 92). E1 là phép đo đầu tiên.
4. **E1 chỉ chạy sau Gate 1** (§6): README E1 có luật ghép IoU 0,5 + ghép tâm, khoá model ID / prompt / tiền xử lý, Andy duyệt.

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| Claude (tự trả lời, **không độc lập** — soạn phiếu) | [claude_20261102_tu_van.md](../consultations/ALN-CONS-039/claude_20261102_tu_van.md) (18.984 B, `b27ebf72`) | Phiếu CONS-039 §1, Q1–Q11 + phương án tổng thể (Andy #714) | 2026-11-02 |
| Copilot | [copilot_20261102.md](../consultations/ALN-CONS-039/copilot_20261102.md) (204.449 B, `0ea02dce` — bản dán web lẫn HTML) | **Lượt 1:** bảng kết quả (không phải phiếu) · **Lượt 2:** phiếu CONS-039 §1 | 2026-11-02 |
| GPT vòng 1 | [gpt_20261102.md](../consultations/ALN-CONS-039/gpt_20261102.md) dòng 1–390 | Phiếu CONS-039 §1, Q1–Q11 (đọc §1.4, **chưa đọc** bài riêng của Claude) | 2026-11-02 |
| GPT vòng 2 (cross-check CONS-040 v0.1) | [gpt_20261102.md](../consultations/ALN-CONS-039/gpt_20261102.md) dòng 393–649 (cả tệp 69.502 B) | Rà A1–A19, X1–X10 + Gate 0–5 | 2026-11-02 |
| Grok | — | Không gửi | — |

Phân tích chi tiết (cấp dòng): [claude_phan_tich_copilot_20261102.md](../consultations/ALN-CONS-039/claude_phan_tich_copilot_20261102.md) · [claude_phan_tich_gpt_20261102.md](../consultations/ALN-CONS-039/claude_phan_tich_gpt_20261102.md) (G01–G23) · [claude_crosscheck_gpt_vong2_20261102.md](../consultations/ALN-CONS-039/claude_crosscheck_gpt_vong2_20261102.md).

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

### 2.4 GPT vòng 2 (cross-check CONS-040 v0.1)
- **Ý chính:** không đổi hướng; duyệt chủ trương A1–A19 **sau khi sửa câu chữ**; chốt X1 / X2 **trước E1**; giữ QĐ 91; thêm Gate 0–5.
- **Lỗi thật của v0.1 GPT bắt được:** (1) X1 "2 số P" không có định nghĩa toán học — đánh dấu vùng âm không tạo GT dương mới; (2) D6 chưa nói xét trên thước nào, "ghép tâm" chưa có công thức.
- **Sửa câu chữ nhận:** A1 khoá model ID · A4 4 ranh giới · A5 "tạm dừng đầu tư" · A6 / A8 chi tiết protocol · A12 ngưỡng đăng ký trước + chuẩn hoá giờ người · A13 "4 loại nguồn đánh giá" · A14 lưu trữ / xoá / truy cập · A16 "có nguy cơ" · A19 không so tỉ lệ trực tiếp · X10 tách `model_unsupported_class`.
- **Chỗ GPT ghi chưa chính xác về v0.1:** A13, A16 (v0.1 đã gần đúng ý). **Tự lệch giữa vòng 1 và vòng 2** ở X1 (vùng chấm đen chưa đánh dấu) → theo vòng 2.
- **Claude đổi ý:** X4 → (a). **Claude thêm:** X8 trái SRS-S1-001 / S2-002 nếu chỉ duyệt box → Andy chọn duyệt cả mask.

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

**Các dòng ghi "XUNG ĐỘT" / "Andy quyết" ở bảng trên đã được Andy chốt ở §4.2 (QĐ 93).** **Lưu ý:** ba nguồn cùng ý không có nghĩa là đúng (C4). Nhiều ý "thống nhất" ở đây vẫn dựa trên số **Hydro**, chưa có số LineVue đúng chuẩn.

## 4. Phương án tốt nhất — ĐÃ DUYỆT (QĐ 93)

### 4.1 Điểm chung A1–A19 (APPROVED, đã áp sửa câu chữ GPT vòng 2)
| Mã | Nội dung chốt | Ghi vào |
|---|---|---|
| A1 | **Cold start = GPT zero-shot** (không train / fine-tune trên dữ liệu khách; prompt + danh mục lớp từ hồ sơ là điều kiện của phép thử) trên dải cáp, ×2 là mốc, prompt trung tính (F05); là nguồn được đo trong E1–E3. **Manifest E1 khoá model ID thật** (không phải tên hiển thị), API version, ngày chạy, prompt hash, tiền xử lý | QĐ 91 · README E1 |
| A2 | **SAM 3 (SAM 2 đối chứng) từ box** — chỉ tạo hình học; mask đẹp không xác nhận box / lớp | F15 |
| A3 | **Model nền RF-DETR 7 lớp Hydro = ứng viên chuyển miền**, không phải nguồn nháp chính mặc định cho LineVue / khách mới | sửa F01 / F03 (§4.3) |
| A4 | **Cách hiểu F03:** checkpoint Hydro được **chạy kỹ thuật** trên ảnh khách để đo chuyển miền **khi có phạm vi dữ liệu + mục đích + protocol duyệt trước**; **không** tự vào workflow người dùng trước khi qua cổng vận hành; **không** chỉnh prompt / ngưỡng / checkpoint theo kết quả rồi gọi lần sau là độc lập; **không** chạy trên tập niêm phong; ghi `source_domain`, `target_domain`, checkpoint hash, tiền xử lý | sửa F03; giải T1 |
| A5 | **Tạm dừng đầu tư trong phase hiện tại** cho GPT gọi tên M2, Qwen tìm vết, Grounding DINO, GPT-4o; few-shot VLM chưa làm. Đây là **quyết định ưu tiên nguồn lực**, chưa phải kết luận các phương án đó kém; mở lại khi E1 không đạt hoặc có yêu cầu lớp / điều kiện mới | QĐ 88 |
| A6 | **[QĐ 107 — 2026-11-03] KHÔNG CÒN CHẶN:** câu "không union / cascade ở cold start" do **Claude đặt** trong phiếu CONS-039 §C (căn cứ cũ "union báo sai × 4" — hai nguồn cùng kiểu), GPT đồng ý theo phiếu; [ALN-EXP-023](../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/README.md) (QĐ 106) cho thấy GPT + RF-DETR **bổ trợ** (R @ 0,3 0,34 → 0,51) → gộp nguồn nháp được thử / áp dụng khi số đo ủng hộ. ~~**Kết hợp model nối tiếp theo giai đoạn**; không union / cascade ở cold start.~~ (phần benchmark chuyển giao bên dưới giữ làm cách đo, không bắt buộc) **Benchmark chuyển giao GPT ↔ detector:** chia nhánh theo **video / cụm** (cân bằng độ khó + lớp), mỗi ảnh chỉ một nguồn, người duyệt không thấy nhánh kia trước khi xong ảnh; nếu chạy cả hai model thì **lưu + khoá kết quả ẩn** trước khi mở đối chiếu; so giờ, `human_added`, `uncertain`, xoá / sửa / đổi lớp. Cascade chỉ khi có bằng chứng bỏ sót là nút thắt | FID Stage 2 (FID-011) |
| A7 | **Stage 2 train chính trên nhãn khách đã duyệt theo hồ sơ.** Không gộp Hydro mặc định — nhánh thử, chỉ giữ khi chứng minh có lợi trên khách + lớp tương thích + quyền sử dụng cho phép + đánh giá độc lập. So khởi tạo **COCO** (mốc) vs **checkpoint Hydro** | FID-011 |
| A8 | **Cấu hình train (Phụ lục A bảng kết quả) = baseline**, không phải tối ưu: 768 px chỉ là cấu hình thử, thử **cùng** cắt dải cáp; tiền xử lý cùng quy tắc ở train và inference, kiểm cỡ vết sau xử lý; chọn checkpoint bằng tập kiểm chia **theo video / cụm**, tập cuối không quay lại chọn; **≥ 3 seed = 3 lần train độc lập** (1 seed → ghi giới hạn, không trình bày như đã ổn định) | FID-011 |
| A9 | **Hydro = gold nghiên cứu chuyên gia duy nhất** (5-fold theo cụm); không suy số Hydro sang LineVue | QĐ 10 / 25 |
| A10 | **Không gọi nhãn LineVue nào là "gold"** khi người duyệt không phải chuyên gia → "tập đánh giá vận hành" | mọi tài liệu |
| A11 | **SAM 3 = mask baseline**; Mask2Former không mặc định, chỉ khi có mask khách đã kiểm + benchmark mask riêng. RF-DETR + Mask2Former cho Stage 2 = **hướng nghiên cứu dựa trên Hydro**, chưa phải production | bảng kết quả §I.4 |
| A12 | **Luật J18 (ô 15) hai cổng:** (1) *nghiên cứu* — chỉ áp dụng khi model còn được tuyên bố phục vụ nhiệm vụ Hydro: không suy giảm bất hợp lý trên Hydro gold đã khoá; (2) *vận hành khách* — đạt chỉ số vận hành **đăng ký trước** trên tập đánh giá vận hành hợp lệ, **giờ người không tăng** (chuẩn hoá theo ảnh / vết / độ khó hoặc lô tương đương), không suy giảm nghiêm trọng lớp trọng yếu (chỉ số + ngưỡng đăng ký trước). Thiếu bằng chứng → `insufficient_evidence`, **không tự động giữ** model mới | SRS-S2-004; FID-011 |
| A13 | **4 loại nguồn đánh giá** (không phải bậc thay thế nhau): (1) Hydro expert gold · (2) tập đánh giá vận hành của khách — không phải gold · (3) gold chuyên gia khách — chỉ khi khách có chuyên gia xác nhận · (4) tập mở một lần `_09` / `_14` — tài nguyên đánh giá có điều kiện riêng, không phải gold | RPT-012 |
| A14 | **Quy trình nhận dataset khách 9 bước có đầu ra bắt buộc:** manifest + **quyền sử dụng, điều khoản gửi ảnh qua API, lưu trữ / xoá dữ liệu, quyền truy cập, provenance** · báo cáo integrity · niêm phong (ID + hash + quy tắc mở, chọn trước khi xem dự đoán) · EDA · phiên bản hồ sơ · phiên bản tiền xử lý · **lọc gần trùng trước khi chia** + split manifest theo cụm / video · evaluation plan · draft + log. Không tự đặt tỉ lệ niêm phong cố định. Không nhập nhãn cũ của khách khi chưa kiểm chuẩn | SRS (khách 2) |
| A15 | **Giữ bộ lớp 3 tầng** (QĐ 84). Thêm lớp vào YAML ≠ model biết lớp đó; mỗi gói mới phải có benchmark VLM riêng | QĐ 84, B17 |
| A16 | **P2 → thay bằng QĐ 92:** mọi nhãn + số LineVue v1.5 của LVL khoá — cấm dùng (không trích, không xếp hạng, không làm căn cứ); bỏ kết luận "GPT recall thấp trên LineVue". **P4:** tập đánh giá LineVue dài hạn — giải bằng X6 | QĐ 92 |
| A17 | **Số LineVue cũ (nhãn v1.5): KHOÁ QĐ 92** — giữ trong hồ sơ lịch sử với nhãn `invalid_for_LineVue_Hydro7_quality_ranking`; không trích trong tài liệu quyết định | bảng kết quả Phần II |
| A18 | **F16 bổ sung giờ người + thao tác sửa** làm chỉ số chọn model. **F20 / F32** là dải định hướng, **không tự động** mở train — xét phân bố video, lớp, chất lượng nhãn | sửa F16 / F20 / F32 (§4.3) |
| A19 | **Nâng ưu tiên ALN-129** (kiểm mù luật crushed ↔ broken). Crushed Hydro (GPT gọi tên trên box chuyên gia) và crushed pilot T11 (GPT trùng nhãn Andy) là **hai phép đo khác nguồn, khác cách gán** → chỉ là tín hiệu cần kiểm, không so tỉ lệ trực tiếp, chưa xác định nguyên nhân | backlog ALN-129 |

### 4.2 Lựa chọn X1–X10 (Andy duyệt theo đề xuất — QĐ 93)
| Mã | Chốt | Ghi chú thi hành |
|---|---|---|
| **X1** | **BỎ** việc đánh dấu chấm đen / mốc làm vùng `not_defect` trước E1 | Lý do: lệch QĐ 83 (mẫu âm `khong_phai_loi` quyết ở bước train) + nhãn chấm đen không hợp kỹ thuật, không khớp Hydro (Andy #719). E1 chấm **chuẩn**: P / R / F1 với 82 box pilot; vùng `bat_dinh` bỏ qua; mọi box GPT không ghép được = FP (kể cả trên chấm đen — đúng chuẩn Hydro). Không có "2 số P" |
| **X2** | **(b)** IoU 0,5 = thước chính; **ghép tâm = thước chẩn đoán** | **⚠ Phần D6 dưới đây ĐÃ SỬA bởi [QĐ 94](../source/20261102_andy_aln_qd94_d6_bon_trang_thai_e1.md)** (CONS-041 / [CONS-042](../consultations/ALN-CONS-042_20261102_CONSULTATION_REPORT_TONG_HOP_E1_GPT_TIM_VUNG.md)): D6 = 4 trạng thái trên **IoU 0,5 + KTC 95 % theo video** — DỪNG (cận trên P < 0,5 **và** R < 0,2) · TIẾP (cận dưới P ≥ 0,5 **và** R ≥ 0,2) · TIẾP — CẢNH BÁO (một trong hai) · INCONCLUSIVE (còn lại, hoặc IoU DỪNG mà ghép tâm cận dưới R ≥ 0,2); ghép tâm không còn quyền ngang IoU. *Bản QĐ 93 (lịch sử):* Luật khoá trong README E1: tâm box GPT nằm trong box Andy nới mỗi cạnh max(5 px, 25 % cạnh ngắn) — ngưỡng V3, khoá trước khi chạy; ghép 1–1 Hungarian theo khoảng cách tâm. **D6 "dừng"** khi R < 0,2 **và** P < 0,5 trên IoU 0,5 **và** trên ghép tâm; chỉ một thước chạm → **INCONCLUSIVE**, không kết luận "không bật". Căn cứ: hình dạng box pilot T11 (long scratch 39 / 82, cạnh ngắn trung vị 27,8 px — RPT-010) |
| **X3** | **(b)** RF-DETR Hydro = **diagnostic** sau khi E1 khoá cấu hình | README / EXP riêng, Andy duyệt (Gate 3); không vào E3, không người xem trước khi khoá; chỉ báo mô tả (so GPT cùng ảnh, box ngoài dải cáp, đối chiếu box Andy); **không chọn model, không gọi accuracy / recall độc lập** từ 25 ảnh; chi phí ghi "ước tính" |
| **X4** | **(a)** 25 ảnh pilot **chỉ dùng cho E1** | J05 / J18 dùng chỉ số các lô vận hành sau theo protocol khoá (X6) |
| **X5** | **Hai cổng về kiến trúc, chưa chốt số** | Tầng định vị (không lớp) học theo **tổng vết độc lập**; tầng gọi tên xét **từng lớp** (F32). Ngưỡng chốt bằng đường học LineVue khi tới Stage 2; không tự động mở train |
| **X6** | **(c)** trước mắt | Tập đánh giá vận hành dài hạn = chỉ số các lô sau theo protocol khoá. Phương án vẽ mù ~10–15 ảnh / đợt **chưa mở** (đụng QĐ 57 / 58 — cần QĐ riêng) |
| **X7** | **(a)** tách phạm vi | **Thử nghiệm:** dùng được Hydro + checkpoint (QĐ 89). **Sản phẩm / bàn giao:** chưa được tới khi rà licence CC BY-NC-SA (người có thẩm quyền). Mọi checkpoint ghi cờ `licence_scope` |
| **X8** | **(i) Mask / OBB là đầu ra bàn giao** | Người duyệt **cả box và mask**; nhãn tách `box_approved` / `mask_approved`; E3 đo giờ cả hai phần; mask chưa duyệt không làm nhãn train / eval. Khớp SRS-S1-001 / S2-002 + slide James ô 4, 8, 12 |
| **X9** | **(b)** sửa lời QĐ 57 | Khách **không vẽ nhãn**, nhưng cung cấp thông tin + **xác nhận hồ sơ lớp** (định nghĩa, ví dụ, mapping, ngoài phạm vi) trước cold start; việc này không biến khách thành chuyên gia gán nhãn |
| **X10** | **(a)** kiến trúc model 4 tầng = định hướng, chưa code | Định vị (không lớp / open-vocab) · phân loại theo hồ sơ · hình học · kiểm soát. Model khai báo gói / hồ sơ / taxonomy / tiền xử lý / lớp hỗ trợ / nguồn train / metric. Model gặp lớp không hỗ trợ → cờ **`model_unsupported_class`** (phạm vi model), **không** dùng `out_of_scope` (trạng thái nhãn của QĐ 84) |

### 4.3 Dòng ALN-CONS-028 đã sửa bởi QĐ 93 (dòng khác giữ nguyên)
| Dòng | Nội dung cũ (rút gọn) | Hiện hành (QĐ 93) |
|---|---|---|
| F01 | Ô "VLM finds items" dùng model nền Hydro **và / hoặc** VLM | Cold start = **GPT zero-shot**; model nền Hydro = ứng viên chuyển miền (A3) |
| F03 | Model nền RF-DETR 7 lớp, "được làm nháp ngay" | Chạy kỹ thuật có phạm vi duyệt, **không tự vào workflow** trước cổng vận hành (A4); không vào E3 (QĐ 91 D1); diagnostic sau E1 (X3) |
| F06 | Qwen không tìm vết (QĐ 89 đã gỡ "chỉ local") | Giữ; Qwen chỉ tìm dải cáp cho SAM 3 + benchmark local (slide C mục 2) |
| F16 | Chấm A / B / G / C | + **giờ người và thao tác sửa** là chỉ số chọn model (A18); E1: IoU 0,5 chính + ghép tâm chẩn đoán (X2) |
| F20 / F32 | Lớp trọng yếu ≥ ~30 vết + ≥ 2 video · đếm vết độc lập / lớp | Dải định hướng, **không tự động**; hai cổng định vị / gọi tên (X5) |
| F21 / F22 | `_09` một lần · `_14` một lần | Giữ; không chạy model diagnostic trên tập niêm phong (A4) |
| F25 / F26 | Vẽ tay ~10 ảnh · cổng giờ người | Giữ; giờ người chuẩn hoá theo ảnh / vết / độ khó (A12) |
| F27 | Bật tạm / chính thức | Giữ; Gate 0–5 (§6) |
| F28 | Thứ tự đợt 0–3 | Phạm vi hiện tại: E1 → E2 → E3 → F26 (QĐ 91) + Gate 0–5 |
| F30 | Khách khác miền ngoài phạm vi | Giữ; khách 2 theo A14 + X9; kiến trúc 4 tầng định hướng (X10) |
| (mới) | — | J18 hai cổng (A12) · 4 loại nguồn đánh giá (A13) · licence tách phạm vi (X7) · người duyệt cả box + mask (X8) · khoá nhãn LineVue v1.5 (QĐ 92) |

### 4.4 Cần thử nghiệm
| Việc | Loại | Kế hoạch | Gate |
|---|---|---|---|
| E1 GPT tìm vùng | EXP — QĐ 91 | README E1: A1 manifest + X1 chấm chuẩn + X2 hai thước + quy tắc `bat_dinh` | Gate 1 |
| RF-DETR Hydro diagnostic | EXP riêng | 25 ảnh pilot · checkpoint Hydro · cắt dải + chuẩn hoá cỡ (QĐ 14) · không lớp · thước E1 · đối chứng GPT cùng ảnh · chỉ mô tả | Gate 3 |
| Benchmark chuyển giao GPT ↔ detector | EXP Stage 2 | A6 | Gate 4 |
| Stage 2 v1 | FID-011 + EXP | A7 / A8; J18 theo A12 | Gate 4 |
| ALN-129 crushed | EXP có sẵn | kiểm mù luật crushed ↔ broken | ưu tiên |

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
| Đánh dấu chấm đen / mốc làm `not_defect` trước E1 + "2 số P" | Claude (P1 / X1) | Lệch QĐ 83; "P thứ hai" không phải precision (GPT vòng 2); nhãn chấm đen không hợp kỹ thuật (Andy #719) → X1 bỏ |
| Chỉ duyệt box ở Stage 1 | Claude (X8 b) | Trái SRS-S1-001 / S2-002 + slide James ô 4, 8, 12 → X8 (i) |
| Pilot 25 ảnh dùng lặp cho J05 / J18 | Claude (X4 b) | Sau E1 đã xem đầu ra GPT trên pilot → thiên lệch chọn; 25 ảnh quá nhỏ → X4 (a) |
| Ngưỡng ~100 vết / 5 video, 10–15 % niêm phong | Claude | V3, không căn cứ → không vào quyết định (X5, A14) |

## 6. Việc tiếp theo — Gate 0–5 (duyệt chủ trương ≠ duyệt mọi thí nghiệm)
| Gate | Mở khi | Việc | Ai |
|---|---|---|---|
| **0 — khoá quyết định** | QĐ 93 (đã có) | Cập nhật bộ FINAL (RPT-012 v1.0 mục lục · lưu đồ · CONS-040 v1.0 · CONS-028 ghi dòng sửa · bảng kết quả) + SRS / kiến trúc / AIMS / CLAUDE.md + máy kiểm | Claude — **XONG trong lượt QĐ 93** |
| **1 — cho phép chạy E1** | README E1 APPROVED | README có: luật chấm chuẩn (X1) · IoU 0,5 + ghép tâm có ngưỡng + luật D6 (X2) · khoá model ID / version / prompt / crop / tiền xử lý / ngưỡng / manifest / schema (A1) · quy tắc `bat_dinh` · danh sách ảnh + sha · trần chi phí | Claude viết (ALN-132) → **Andy duyệt** |
| **2 — E2 / E3 + khoá Stage 1** | sau E1 không chạm D6 | E2 / E3 theo QĐ 91; SAM 3 chỉ hình học; tách `box_approved` / `mask_approved` (X8); chốt D9 trước E3 | Andy vẽ / sửa · Claude đo |
| **3 — RF-DETR diagnostic** | cấu hình E1 đã khoá + README / EXP riêng APPROVED | X3; không vào E3 / workflow; không tuyên bố thắng / thua | Claude |
| **4 — mở Stage 2** | nhãn khách đã QC + căn cứ theo F32 / X5 | A6 / A7 / A8; tách kết quả theo lớp / video; thiếu dữ liệu → tiếp GPT + người duyệt, không ép model đoán lớp thiếu bằng chứng | Claude (FID-011) → Andy duyệt |
| **5 — triển khai chính thức** | đánh giá vận hành + benchmark giờ người đã khoá trước | A12 + F26 + an toàn lớp trọng yếu; INCONCLUSIVE / INSUFFICIENT_EVIDENCE **không** mặc định PASS | Andy quyết |
Việc kèm: ALN-129 (A19) nâng ưu tiên · licence Hydro cho sản phẩm (X7) — Andy / người có thẩm quyền.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.4 | 2026-11-07 | **QĐ 161** (Andy "ok", phiên 27): X2 — LineVue ngưỡng IoU chính 0,3 (kèm 0,5 + ghép tâm); Hydro giữ 0,5 (kèm 0,3). Các dòng khác không đổi |
| v1.3 | 2026-11-04 | **QĐ 119** (Andy "duyệt 0-B + 0-F", CONS-044): mục tiêu tự động gán nhãn cao nhất (L1 → L2 → L3 theo lớp) · cổng ô 5 = độ đúng trên gold (IoU 0,5) → EXP-027 YES có giới hạn · giờ người → Kinectrics · nguồn nháp = gộp GPT + RF-DETR Hydro 1 |
| v1.2 | 2026-11-03 | **QĐ 107** (Andy #869 "lưu đồ … không phải vì thế mà fix. rất linh động"): A6 "không union / cascade ở cold start" **không còn chặn** — ghi rõ do Claude đặt, căn cứ đã bị EXP-023 phủ định; bộ FINAL = kế hoạch đang dùng, không phải luật cấm |
| v1.1 | 2026-11-02 | **QĐ 94** (Andy #741): X2 — D6 thành 4 trạng thái trên IoU 0,5 + KTC theo video, ghép tâm chỉ chẩn đoán (quyền đổi DỪNG → INCONCLUSIVE). Các dòng khác không đổi |
| v1.0 | 2026-11-02 | **APPROVED — QĐ 93** (Andy #724 / #725: "Duyệt toàn bộ theo đề xuất" · X8 duyệt cả mask · RPT-012 thành mục lục bộ FINAL): §0 / §1 viết lại (giới hạn độc lập, GPT vòng 2); §2.4 GPT vòng 2; §4.1 A1–A19 áp 18 chỗ sửa; §4.2 X1–X10 chốt (X1 bỏ · X4 a · X8 i); §4.3 dòng CONS-028 đã sửa; §6 Gate 0–5 |
| v0.2 | 2026-11-02 | **KHOÁ QĐ 92** (Andy #719 / #720): bỏ mọi số LineVue nhãn v1.5 khỏi lập luận (§2, §3, A16, A17, X2, §5). Bảng sửa 18 chỗ theo GPT vòng 2 (claude_crosscheck_gpt_vong2) **chưa áp** — chờ Andy |
| v0.1 | 2026-11-02 | Tạo (Andy #717): tổng hợp 3 nguồn (Claude không độc lập · Copilot 2 lượt · GPT) cho phiếu CONS-039 v0.3; 19 điểm thống nhất (A1–A19) + 10 điểm xung đột / chưa thống nhất (X1–X10, 2 điểm chặn E1); Grok chưa gửi. **DRAFT chờ Andy duyệt** |
