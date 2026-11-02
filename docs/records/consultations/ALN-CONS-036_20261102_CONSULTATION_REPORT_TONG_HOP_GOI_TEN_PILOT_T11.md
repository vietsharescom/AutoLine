# ALN-CONS-036 — Tổng hợp tư vấn: GPT gọi tên lớp · biên bản pilot T11 · nền tảng nhiều ngành (trả lời phiếu CONS-035)
ID: ALN-CONS-036 | Version: v2.1 | Status: DONE | Date: 2026-11-02
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-035](ALN-CONS-035_20261102_CONSULTATION_REQUEST_GOI_TEN_LOP_PILOT_T11_NEN_TANG.md) · ALN-RPT-010 · ALN-EXP-017 · ALN-FID-007 v1.8 · QĐ 84–86 · ALN-044 · ALN-119 · ALN-050
Nguồn tư vấn: Copilot · Grok · GPT (+ vòng 2 Grok · GPT) — nguyên văn ở `ALN-CONS-035/` (không sửa) · **FINAL** — §4.3 (QĐ 87) + §4.4 (QĐ 88) APPROVED
Dự án: AutoLine (project_id: autoline)

<!-- Andy #633 "ok cập nhật vào báo cáo tổng hợp" (v0.1, 2 nguồn) · #634 GPT (v0.2, đủ 3 nguồn). Andy chốt §4.3 → QĐ mới. Chưa đổi quyết định nào. -->

## 0. KẾT LUẬN CUỐI — FINAL (QĐ 87 + QĐ 88, Andy #635 · #642)
**Nguồn:** phiếu CONS-035 → 5 bài trả lời (Copilot · Grok · GPT vòng 1; Grok · GPT vòng 2), lưu byte `ALN-CONS-035/`. Độ tin dùng để quyết: **GPT > Grok ≈ Copilot**. Bài học: vòng 2 cả GPT và Grok đổi thứ tự theo phiếu (§2.4) · phiếu bỏ sót kế hoạch detector-first (CA-022).
| # | Chốt | QĐ | Áp vào |
|---|---|---|---|
| 1 | **GPT M1 chỉ là gợi ý, người chốt**; **tạm dừng nhánh cải thiện GPT** (crop / prompt / anchor → NOT_RUN); đi tiếp kế hoạch gốc **detector-first**: model nền RF-DETR 7 lớp Hydro là nguồn chính | 88 (thay câu 1 QĐ 87) | EXP-017 §6 · backlog ALN-051 / 082 |
| 2 | T11 = **pilot quy trình**: T11a "ĐẠT TẠM VỀ VẬN HÀNH" · T11b "ĐẠT VỀ XỬ LÝ" · T11d "ĐẠT MỘT PHẦN" | 87 | RPT-010 v0.3 |
| 3 | T11c: giữ 10 ảnh, nhãn `T11c_CONTAMINATED_BY_MODEL_FEEDBACK` + ≤ 5 ảnh ca khó; ghép 1–1; chỉ số tách, **báo riêng crushed / long scratch**, ảnh cũ / ca khó không gộp | 87 + 88 | RPT-010 v0.3 · FID-007 v1.9 |
| 4 | Người duyệt **chọn lớp trước, gợi ý GPT hiện sau** | 87 | FID-007 v1.9 §3.8, T13 |
| 5 | Bộ vùng `not_defect` 50–80 vùng đã xác nhận, cấp vùng — làm ở bước gold LineVue | 87 | FID-002 v0.4 |
| 6 | **Kiểm mù luật crushed ↔ long scratch / broken** — "chưa xem" = nhóm vết Andy chưa xem, chia theo nhóm vết + video; thiếu mẫu → INCONCLUSIVE | 88 | ALN-129 |
| 7 | Thử nghiệm từ nay: 4 trạng thái PASS / FAIL / INCONCLUSIVE / NOT_RUN; thử trên dữ liệu đã xem = chẩn đoán, không xác nhận | 88 | mẫu EXP (khi viết README mới) |
| 8 | Workflow benchmark (phút / ảnh, box giữ / xoá / thêm, lỗi bỏ sót, có / không gợi ý) → Stage 1 | 88 | ALN-008 |
| 9 | 5 trạng thái ngoài lớp đủ · manifest bắt buộc cho kết quả chấm · chưa tuyên bố nhiều ngành tới khi adapter ngành 2 chạy end-to-end | 84 (giữ) | đợt 2 B12 |
**Kết quả áp dụng (v2.1, QĐ 90):** T11c **bỏ** (Andy #655) → RPT-010 v1.0, FID-007 v2.0 DONE, bước 2 ✅. Việc còn mở từ báo cáo này: ALN-129 kiểm mù luật crushed (Andy, tuỳ ý) · workflow benchmark → Stage 1 (ALN-008) · bộ `not_defect` → bước gold (FID-002).

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| Copilot | [copilot_20261102.md](ALN-CONS-035/copilot_20261102.md) · `29399564c66f…` | phiếu CONS-035 §1 (bản thứ tự B cũ: luật → anchor → crop) — A–G + Q1–Q11 | 2026-11-02 11:06 |
| Grok | [grok_20261102.md](ALN-CONS-035/grok_20261102.md) · `1a6744686cb9…` | phiếu CONS-035 §1 (cùng bản) — Q1–Q11 | 2026-11-02 11:34 |
| GPT | [gpt_20261102.md](ALN-CONS-035/gpt_20261102.md) · `ed7337b746a3…` | phiếu CONS-035 §1 (cùng bản) — Q1–Q11 + 3 rủi ro + "không làm" + 7 nguồn ngoài | 2026-11-02 11:34 |
| Grok — **vòng 2** | [grok_20261102_v2.md](ALN-CONS-035/grok_20261102_v2.md) · `84b24f8adfd9…` | phiếu CONS-035 bản **v0.2–v0.3** (có "unclear nhất quán", độ tin theo nhãn, thứ tự B = **crop → luật → anchor** của QĐ 86) — Q1–Q11 | 2026-11-02 11:49 |
| GPT — **vòng 2** | [gpt_20261102_v2.md](ALN-CONS-035/gpt_20261102_v2.md) · `711483820c78…` | phiếu CONS-035 bản v0.2–v0.3 — Q1–Q11 + 8 đề nghị quyết định; **tệp chứa 2 bản trả lời liền nhau** (dòng 1–465 và 466–920, nội dung gần trùng) | 2026-11-02 11:51 |
Ghi chú: Andy gọi cả ba là "cons 33" (GPT tự đặt tiêu đề "Rà soát CONS-033"); nội dung khớp CONS-035 (N1, T11c, N1-local, Q8–Q11 — không có trong CONS-033), Andy #631 xác nhận. Phân tích từng ý Copilot: [claude_phan_tich_copilot_20261102.md](ALN-CONS-035/claude_phan_tich_copilot_20261102.md).

## 2. Phân tích từng báo cáo
### 2.1 Copilot
- **Ý chính:** đồng ý A, C, E, G (E, G mạnh); B, F có điều kiện; D sửa. T11 "ĐẠT" = **workflow đạt, không phải taxonomy đạt**.
- **Đề xuất cụ thể:** kiểm mù luật crushed **trước** khi sửa prompt (luật → crop → anchor) · lần đầu không hiện lớp GPT; vòng 2 mới hiện, cờ "LOW CONFIDENCE" cho bent / crushed / deposit · đo `not_defect` 50–100 vùng · thêm 5 ảnh ca khó chọn cố ý · T11c giữ 10 ảnh, không đổi · `experiment_id` + `profile_version` + Model / Evaluation Card · gói có split strategy · detector + VLM xác minh.
- **Điểm mạnh:** nhận ra T11a dựa trên "0 cờ" người không chuyên (V0).
- **Điểm yếu:** không trích nguồn · thứ tự B tự lệch giữa bảng và Q2 · "Cohen-like" không nói cách tính · "anchor là thứ duy nhất nâng đáng kể" — V3.

### 2.2 Grok
- **Ý chính:** nguyên nhân = (ii) định nghĩa chưa kiểm + (iii) crop + vết nhỏ; "ĐẠT" dễ dãi; VLM local 2B / 4B khó gần GPT với vết nhỏ.
- **Đề xuất cụ thể:** kiểm mù luật crushed trên 17 crushed Hydro chưa xem (0 USD) · crop theo bề rộng sợi + 2–3 tỷ lệ, trước anchor · không tự điền 3 lớp yếu · đo `not_defect` **ngay** ~50–80 vùng · bài kiểm mù 10–15 box Hydro cho người vẽ · T11c **đổi 5 / 10 ảnh** · `not_defect` mẫu âm cần ≥ 2 người · registry YAML · `DomainAdapter` · N1-local đăng ký ngưỡng, chạy sau luật mới.
- **Điểm mạnh:** mục "chỗ có thể sai" từng câu · "17 crushed chưa xem" đúng (V0 — REF-015 §3.6).
- **Điểm yếu:** nguồn chung chung · "≥ 2 người" không áp được · "đổi 5 / 10 ảnh" mất cặp đo lặp · đo `not_defect` trên vùng nền Hydro — SAI một phần (Hydro không gán nhãn `not_defect`; vùng không box ≠ đã xác nhận, B09).
- **Vòng 2 (v1.2, Andy #639–#640 — chi tiết từng câu: [claude_phan_tich_grok_20261102.md](ALN-CONS-035/claude_phan_tich_grok_20261102.md)):**
  | Q | Vòng 2 nói | So vòng 1 | Đánh giá |
  |---|---|---|---|
  | Q1 | (ii) + (iii) crop; `unclear` nhất quán nghiêng về (iii); luật và crop **song song**; thử crop trên 29 crushed + 15 bent Hydro | thêm "song song" | Song song: nhận · thử trên vết **đã xem** mà không nêu giới hạn → tự mâu thuẫn với Q2 |
  | Q2 | crop → luật → anchor "hợp lý hơn bản trước"; **crop đa tỷ lệ 1× / 1,5× / 2× bề rộng sợi**; không thêm câu "ép bẹp" vì thấy số đẹp | **đảo thứ tự theo phiếu** | Đa tỷ lệ: nhận · cảnh báo hậu nghiệm: đúng · ý thứ tự: không dùng làm căn cứ |
  | Q3 | bảng độ tin + 0,70 chấp nhận được; GPT 1 lớp + 2–3 ứng viên; **đăng ký lại ngưỡng sau luật + crop** | mới | Ngưỡng đăng ký lại: nhận · hiện GPT trước: khác QĐ 87 câu 4 → giữ QĐ 87 |
  | Q4 | `not_defect` từ vùng nền Hydro + **"vùng biên lỗi đã có box chuyên gia"** | thêm "vùng biên lỗi" | **SAI** — vùng có box là vùng lỗi |
  | Q5 | bài kiểm mù 12–15 box Hydro sau T11c | giữ | Gộp vào kiểm mù luật |
  | Q6 | đổi ≥ 5 / 10 ảnh, "hoặc vẽ lại trước khi xem số GPT" | giữ | Không áp được (Andy đã thấy số #561) |
  | Q7–Q9 | 5 trạng thái đủ, ≥ 2 người · registry YAML · `DomainAdapter` + hook | giữ | Như vòng 1 |
  | Q10 | N1-local "top-1 ≥ 0,45 hoặc Δ > −0,15"; RF-DETR + VLM xác minh | giữ | Ngưỡng **không căn cứ** (V3) · detector + VLM đã là F06 |
  | Q11 | "ưu tiên N1-local và T11c trước khi sửa gốc — ngược" | mới | **Đọc sai:** T11c là cổng FID-007 (bước 2), N1-local chưa quyết |

### 2.3 GPT
- **Ý chính:** giữ M1, không về M2; M1 chưa đủ tin để tự tạo nhãn nháp; **tách 3 loại kết luận**: có số đỡ / giả thuyết / chưa đủ căn cứ. 44 / 82 là trùng người vẽ, **không phải** độ chính xác GPT.
- **Đề xuất cụ thể:**
  - Q1–Q2, Q11: thứ tự **(1) khoá định nghĩa + kiểm mù luật crushed / long scratch / broken trên nhóm Hydro chưa xem → (2) kiểm prompt có hiểu sai luật → (3) crop / độ phân giải (mỗi lần đổi một yếu tố: crop hiện tại · crop lớn giữ phân giải gốc · tile chồng lấn) → (4) anchor 1–2 / lớp**, chia theo nhóm vết; **không đưa luật chưa kiểm vào prompt như định nghĩa chính thức**.
  - Q3: người duyệt **tự chọn lớp trước**, GPT hiện **sau**; đo tỷ lệ giữ / sửa / uncertain, box thiếu, lỗi người trước–sau xem GPT, thời gian.
  - Q4: bộ `not_defect` đã xác nhận nhiều video (hard negative + thường), đo trên vùng định trước; chỉ số FP / vùng · cảnh báo sai / ảnh · tỷ lệ lỗi thật bị gọi `not_defect` · coverage · selective accuracy; 8 vùng 0 lỗi → cận trên 95 % vẫn ~31 %.
  - Q5: đổi chữ — T11a "ĐẠT TẠM VỀ VẬN HÀNH" · T11b "ĐẠT VỀ XỬ LÝ, không phải đã giải quyết" · T11d "ĐẠT MỘT PHẦN".
  - Q6: giữ 10 ảnh, gắn nhãn **`T11c_CONTAMINATED_BY_MODEL_FEEDBACK`**; muốn đo độc lập → tập ảnh mới; xáo thứ tự không xoá được thông tin đã biết; chỉ số: box giữ / thêm / bớt · IoU · cùng lớp · cùng mức · lý do; ghép 1–1 theo IoU + tâm; báo theo ảnh và nhóm vết; **không gộp thành một con số đồng thuận**.
  - Q7: 5 trạng thái đủ, định nghĩa thống nhất từng trạng thái; `not_defect` mẫu âm chỉ ở **cấp vùng**, không suy cả ảnh âm; lưu người xác nhận.
  - Q8: `run_manifest.json` bắt buộc 10 nhóm trường (định danh · code · dữ liệu · nhãn · model · GPT / VLM · ảnh đầu vào · thước · kết quả · con người); giờ Git + JSON; MLflow / DVC khi lớn.
  - Q9: lõi / pack / profile + 6 interface tối thiểu (`DatasetAdapter` · `SplitStrategy` · `ProfileResolver` · `AnnotationAdapter` · `Evaluator` · `ModelAdapter`), Python Protocol + YAML; không plugin framework / ontology.
  - Q10: N1-local so công bằng (cùng 236 box, crop, định nghĩa, chấm; quantization, VRAM peak, OOM, latency); hướng 3 = proposer + VLM local phân loại crop + người; phải đo **detection recall** riêng.
- **Điểm mạnh:** chặt nhất về phương pháp (một yếu tố mỗi lần · tách tạo giả thuyết / xác nhận · không gộp đồng thuận) · có cận trên nhị thức 31 % (Claude kiểm: 1 − 0,05^(1/8) = 0,312 — V0) · có danh mục "không làm" và "chưa thể kết luận".
- **Điểm yếu:** 7 nguồn ngoài (ACL 2025, CHI 2021, HDSR 2026, NeurIPS 2024…) **Claude chưa kiểm** — V3, chỉ dùng làm lý do phương pháp, không trích số · Q2 trả lời thứ tự bản cũ ("luật → anchor → crop") rồi đề nghị lại, không biết QĐ 86 · danh sách 7 thử nghiệm Q11 dài hơn sức 1 người.

### 2.4 Vòng 2 — Grok + GPT trả lời phiếu bản mới (v1.1, Andy #638)
- **Phát hiện chính — tư vấn bị neo theo phiếu:** vòng 1 (phiếu ghi thứ tự cũ) cả 3 nguồn xếp **luật trước crop**; vòng 2 (phiếu v0.3 đã ghi QĐ 86 "crop trước") **Grok và GPT đều xếp crop trước** — Grok viết thẳng "thứ tự mới (crop → luật → anchor) hợp lý hơn bản trước", GPT đổi từ "luật → prompt → crop → anchor" sang "nhìn thấy / crop → luật → prompt A/B → anchor". Hai thứ tự đều có lý; nguồn tư vấn chọn theo cách phiếu trình bày → **không dùng số phiếu "3 / 3" làm căn cứ quyết thứ tự**; quyết theo lập luận (§4.4).
- **Lập luận mới đáng nhận (GPT v2):**
  - Thử crop / prompt trên N1 (236 vết đã xem) = **chẩn đoán hậu nghiệm**, không xác nhận, không chọn phiên bản thắng theo accuracy.
  - Bài kiểm luật cặp: phải định nghĩa **"chưa xem" là chưa xem theo ai** (Andy · Claude · model) và **chia theo nhóm vết / video**, không theo box — ảnh chưa xem nhưng cùng nhóm vết với ảnh đã xem thì không độc lập. Nếu dữ liệu đã xem → chỉ exploratory.
  - Crop quá sát có thể **mất chiều dài vết, hướng sợi, khe** — chính dấu hiệu phân biệt; dùng đa tỷ lệ / tile chồng lấn + giữ crop ngữ cảnh.
  - T11c: báo **riêng crushed và long scratch**; khoảng cách tâm chuẩn hoá theo cỡ box; ảnh cũ và ảnh mới **không gộp** một chỉ số.
  - Mỗi thử nghiệm 4 trạng thái **PASS / FAIL / INCONCLUSIVE / NOT_RUN**.
  - Thiếu **workflow benchmark** (phút / ảnh, box giữ / xoá / thêm, lỗi bỏ sót) — mục tiêu sản phẩm là giảm công người duyệt.
  - Chưa tuyên bố hỗ trợ nhiều ngành tới khi adapter ngành thứ hai chạy end-to-end không sửa core.
- **Grok v2 giữ ý cũ:** đổi ≥ 5 / 10 ảnh T11c · `not_defect` cần ≥ 2 người · đo `not_defect` trên vùng nền Hydro — vẫn không nhận (§5). Mới: crop đa tỷ lệ 1× / 1,5× / 2× bề rộng sợi; đo crop trên đúng 29 crushed + 15 bent Hydro; "đừng thêm 1 câu thuộc tính vì thấy số đẹp — đó là hậu nghiệm".
- **Khớp QĐ 87 (không đổi):** người chọn lớp trước, GPT hiện sau · hạ chữ ĐẠT · T11c giữ 10 ảnh có ghi thiên lệch · bộ `not_defect` riêng · 5 trạng thái đủ · manifest bắt buộc.

### 2.5 Đánh giá chất lượng 3 nguồn (Andy #637–#638)
| Nguồn | Mạnh | Yếu | Đóng góp vào QĐ 87 |
|---|---|---|---|
| **Copilot** | ngắn, thực dụng; ý gốc "T11 ĐẠT = workflow đạt, không phải taxonomy đạt" và "+5 ảnh ca khó" (FID-007 §3.7 đã yêu cầu nhưng RPT-010 v0.1 bỏ sót); chẩn đoán (ii) + (i) có số đỡ | không trích nguồn · thứ tự B tự lệch giữa bảng và Q2 · "Cohen-like" không nói cách tính · "anchor duy nhất nâng đáng kể" — V3 | luật trước ✅ · giữ 10 ảnh ✅ · hạ ĐẠT ✅ (ý gốc) · người trước GPT sau ✅ · ca khó ✅ (ý gốc) · kappa ❌ |
| **Grok** | có "chỗ có thể sai" từng câu; số trích đúng (17 crushed chưa xem) | nguồn chung chung · 3 ý không áp được (đổi ảnh, ≥ 2 người, nền Hydro) · **vòng 2 đảo thứ tự theo phiếu** | luật trước ✅ (v1) / ❌ (v2) · giữ 10 ảnh ❌ · hạ ĐẠT ✅ |
| **GPT** | chặt nhất về phương pháp (một yếu tố / lần · hậu nghiệm vs xác nhận · không gộp đồng thuận · 4 trạng thái · định nghĩa "chưa xem"); cận trên 31 % đúng (V0) | 7 nguồn ngoài Claude chưa kiểm (V3) · danh sách thử nghiệm dài hơn sức 1 người · **vòng 2 đổi thứ tự theo phiếu** · tệp v2 lặp 2 bản | nguồn chính cho cả 4 câu QĐ 87 |
Phân tích từng câu Grok 2 vòng (Andy #639): [claude_phan_tich_grok_20261102.md](ALN-CONS-035/claude_phan_tich_grok_20261102.md) — thêm 2 điểm yếu: Q1 đề xuất kiểm crop trên chính 29 + 15 vết đã xem (tự mâu thuẫn với cảnh báo hậu nghiệm Q2) · Q4 vòng 2 coi "vùng biên lỗi có box" là `not_defect` (sai) · Q11 đọc sai vai trò T11c; 2 ý dùng được: crop đa tỷ lệ 1× / 1,5× / 2× · đăng ký lại ngưỡng hiển thị sau luật / crop.
Xếp hạng độ tin cho quyết định: **GPT > Grok ≈ Copilot**. Bài học: phiếu không nên ghi sẵn thứ tự / phương án đã chọn khi muốn hỏi thứ tự — ghi các phương án ngang nhau (C4).

## 3. So sánh các báo cáo
| Chủ đề | Copilot | Grok | GPT | Claude kiểm chứng | Kết luận |
|---|---|---|---|---|---|
| Nguyên nhân crushed / bent nhầm | (ii) + (i) | (ii) + (iii) + vết nhỏ | chưa đủ bằng chứng; ưu tiên loại trừ (ii) trước | V0: Hydro crushed 10 / 29, bent 2 / 15; REF-015 crushed / long scratch `UNRESOLVED`; M2 `unclear` "flattened" 21 | (ii) là nghi vấn có bằng chứng mạnh nhất → kiểm trước |
| Thứ tự cải thiện M1 | luật → crop → anchor | luật → crop đa tỷ lệ → anchor | luật → kiểm prompt → crop (1 yếu tố / lần) → anchor 1–2 | QĐ 86 = crop → luật → anchor. Kiểm mù dùng vết **chưa xem** (sạch, 0 USD); crop phải chấm lại 236 vết **đã xem** | **3 / 3 ngược QĐ 86** → đề xuất đổi (§4.3 câu 1) |
| Luật chưa kiểm vào prompt | — | — | **không** | REF-015: dòng `UNRESOLVED` không dùng làm luật (QĐ 76) | Khớp quy định hiện có |
| Chữ "ĐẠT" của T11 | workflow đạt | dễ dãi | ĐẠT TẠM VỀ VẬN HÀNH · ĐẠT VỀ XỬ LÝ · ĐẠT MỘT PHẦN | V0: T11a dựa trên 0 cờ; 6 / 12 tình huống chưa xác nhận | Đổi chữ RPT-010 theo GPT (§4.3 câu 2) |
| Bổ sung kiểm sau T11 | +5 ảnh ca khó | +bài kiểm mù 10–15 box Hydro | lượt độc lập trên ảnh chưa xem, hỏi sau có nhận ra tình huống khó | FID-007 §3.7 đã yêu cầu bổ sung có chủ đích (RPT-010 bỏ sót) | +≤ 5 ảnh ca khó mới; bài kiểm Hydro gộp vào kiểm mù luật |
| T11c và neo | giữ 10, ghi rõ | đổi 5 / 10 | giữ 10, gắn nhãn CONTAMINATED; tập mới nếu muốn độc lập | đổi ảnh mất cặp đo lặp (QĐ 37) | **2 / 3 giữ 10** + nhãn CONTAMINATED; ảnh mới = nhóm ca khó riêng |
| Chỉ số T11c | % lớp / mức / box / IoU + Cohen-like | % lớp / mức / box / tâm / lý do | 6 chỉ số tách, ghép 1–1, báo theo ảnh + nhóm vết, **không gộp** | FID: không ngưỡng | Theo GPT; kappa bỏ (gộp) hoặc chỉ là số phụ |
| Hiển thị GPT cho người duyệt | lần đầu ẩn, sau hiện + cờ | không tự điền 3 lớp yếu | **người chọn trước, GPT hiện sau** | QĐ 85 hiện ngay (1 nhãn / danh sách ứng viên) | **2 / 3 muốn ẩn lớp GPT tới khi người chọn** → bổ sung QĐ 85 (§4.3 câu 4) |
| Đo `not_defect` | 50–100 vùng | ngay, 50–80 | bộ hard negative nhiều video + 5 chỉ số, xem cả lỗi bị từ chối | 8 vùng → cận trên 31 % (V0) | Cần bộ riêng — thời điểm Andy quyết (§4.3 câu 3) |
| 5 trạng thái | đủ | đủ | đủ + định nghĩa thống nhất | B05 | Giữ; thêm định nghĩa GPT vào hướng dẫn; mẫu âm chỉ cấp vùng đã duyệt |
| Số đo ↔ hồ sơ | `experiment_id`, `profile_version`, card | registry YAML | `run_manifest.json` 10 nhóm trường | Đã có RUN_INFO + INDEX + sổ lượt nhìn; thiếu một phần trường (prompt sha, crop, người duyệt) | Đợt 2: đối chiếu RUN_INFO với 10 nhóm, bổ sung trường thiếu |
| Ranh giới lõi / gói | đúng; gói có split | `DomainAdapter` | 6 interface tối thiểu, Protocol + YAML | Hydro viết cứng data / split / normalize (V0 #565) | Đợt 2 theo danh sách GPT; không framework |
| GPT hay local | local phải thắng; detector + VLM | 2B / 4B khó gần GPT | chưa chọn được; N1-local công bằng; đo detection recall | F06 đã là detector + VLM | Khớp kiến trúc; N1-local đăng ký trước đủ trường GPT liệt kê |
Hai nguồn cùng ý ≠ đúng (C4). Ý V3 không đưa vào SRS / FID.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
### 4.1 Phương án
1. **T11 (ngày 03/11):** giữ 10 ảnh vẽ lại, gắn nhãn `T11c_CONTAMINATED_BY_MODEL_FEEDBACK` · thêm **≤ 5 ảnh ca khó mới** (6 tình huống chưa xác nhận) vẽ mù cùng đợt, sau đó hỏi Andy có nhận ra tình huống khó không · báo 6 chỉ số tách (ghép 1–1 IoU + tâm; theo ảnh + nhóm vết), không gộp · RPT-010 đổi chữ: T11a ĐẠT TẠM VỀ VẬN HÀNH · T11b ĐẠT VỀ XỬ LÝ · T11d ĐẠT MỘT PHẦN.
2. **Cải thiện M1:** (a) khoá định nghĩa + **kiểm mù luật** crushed ↔ long scratch / broken trên nhóm Hydro chưa xem (17 crushed + 7 broken; thiếu mẫu → "chưa đủ căn cứ") → (b) crop / độ phân giải, một yếu tố mỗi lần (EXP mới, ghi giới hạn chấm trên 236 vết đã xem) → (c) anchor 1–2 / lớp. Luật chưa kiểm không vào prompt.
3. **Hiển thị cho người duyệt:** người chọn lớp (hoặc uncertain) **trước**, sau đó mới hiện gợi ý GPT + bảng độ tin QĐ 85; đo giữ / sửa / uncertain, box thiếu, thời gian.
4. **`not_defect`:** bộ hard negative đã xác nhận, nhiều video; 5 chỉ số GPT; mẫu âm chỉ cấp vùng đã duyệt.
5. **Nền tảng (đợt 2):** đối chiếu RUN_INFO với 10 nhóm trường `run_manifest`; 6 interface tối thiểu; không framework.
### 4.2 Thử nghiệm (thứ tự)
| # | Thử nghiệm | Mục tiêu | Dữ liệu / đơn vị | Tiêu chí (chốt trước) | Chi phí |
|---|---|---|---|---|---|
| 1 | T11c + ca khó | nhất quán nội tại (đã nhiễm) + tình huống chưa gặp | 10 ảnh lặp + ≤ 5 ảnh mới | không ngưỡng, 6 chỉ số tách | ~1 giờ Andy |
| 2 | Kiểm mù luật crushed (kiểu T01) | luật tách crushed ↔ long scratch / broken? | nhóm Hydro chưa xem | đăng ký như H-01; INCONCLUSIVE khi thiếu mẫu | ~1 giờ Andy, 0 USD |
| 3 | M1 crop / độ phân giải (EXP mới) | crop ảnh hưởng thế nào | 236 vết N1 (đã xem — giới hạn) | Δ macro + theo lớp, đăng ký trước | ~8 USD / nhánh |
| 4 | N1-local (ALN-050) | VLM local gọi tên? | 236 vết N1 | đăng ký Δ, theo lớp, VRAM / OOM / latency | GPU local |
| 5 | Bộ `not_defect` | FP + lỗi bị từ chối | hard negative nhiều video | 5 chỉ số GPT | giờ Andy |
### 4.3 Andy cần quyết (khuyến nghị in đậm)
1. **Đổi thứ tự cải thiện M1** (QĐ 86 crop trước) → **kiểm mù luật crushed trước, crop sau, anchor cuối** — **3 / 3 nguồn. Khuyến nghị: đổi.**
2. **T11 ngày mai:** giữ 10 ảnh + nhãn CONTAMINATED + ≤ 5 ảnh ca khó + đổi chữ ĐẠT theo GPT. **Khuyến nghị: có.**
3. **Bộ `not_defect`:** làm ngay hay ở bước gold LineVue? **Khuyến nghị: ở bước gold** (ghi yêu cầu vào FID-002); 3 / 3 nguồn đồng ý 8 vùng không kết luận được gì.
4. **Bổ sung QĐ 85:** người duyệt **chọn lớp trước**, gợi ý GPT hiện **sau** (2 / 3 nguồn). **Khuyến nghị: có** — đổi FID-007 §3.8 (T13 vẫn P1, code khi dựng giao diện duyệt).

**Andy chốt (QĐ 87, #635 "đồng ý cập nhật vào báo cáo duyệt cuối cùng"): cả 4 câu theo khuyến nghị.** [Nguồn](../source/20261102_andy_aln_qd87_duyet_cons036.md) · áp vào: [RPT-010](../reports/ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md) v0.2 (câu 2) · [FID-007](../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) v1.9 §3.7 / §3.8 (câu 2, 4) · [EXP-017](../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) §6 (câu 1) · [FID-002](../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) §6 (câu 3).

### 4.4 Vòng 2 — Andy cần quyết thêm (v1.1, khuyến nghị in đậm)
5. **Thứ tự kiểm mù luật ↔ crop:** vòng 1 nói luật trước, vòng 2 nói crop trước — đổi theo phiếu (§2.4). Lập luận chung đứng được: luật kiểm trên nhóm vết Andy chưa xem (0 USD, sạch hơn) · crop trên N1 chỉ là chẩn đoán hậu nghiệm. **Khuyến nghị: làm song song** (Grok v2 cũng nói "song song") — Andy kiểm mù luật (~1 giờ) ∥ Claude chạy chẩn đoán crop **đa tỷ lệ 1× / 1,5× / 2× bề rộng sợi + giữ crop ngữ cảnh** (Grok v2 + GPT v2) trên crushed / bent Hydro (ghi rõ "hậu nghiệm, không xác nhận"); xác nhận cải thiện chỉ trên tập mới đăng ký trước; sau đó **đăng ký lại ngưỡng hiển thị 0,70** của QĐ 85 (Grok v2). Sửa câu 1 QĐ 87 từ "tuần tự" sang "song song".
6. **Định nghĩa "chưa xem"** cho bài kiểm luật: **= nhóm vết Andy chưa từng xem (theo sổ tiếp xúc REF-014 / bài kiểm T01–T03), chia theo nhóm vết + video, không theo box**; thiếu mẫu → INCONCLUSIVE / exploratory. **Khuyến nghị: có.**
7. **T11c bổ sung:** báo riêng crushed và long scratch · khoảng cách tâm chuẩn hoá theo cỡ box · 10 ảnh cũ và ảnh ca khó báo tách · kết quả 4 trạng thái PASS / FAIL / INCONCLUSIVE / NOT_RUN cho các thử nghiệm sau. **Khuyến nghị: có** (bổ sung, không đổi QĐ 87).
8. **Workflow benchmark** (phút / ảnh, box giữ / xoá / thêm, lỗi bỏ sót, có / không GPT): **Khuyến nghị: ghi việc mở cho Stage 1** (khi có giao diện duyệt), không làm bây giờ.
9. **(v1.3, Andy #641, CA-022) Tạm dừng nhánh cải thiện GPT:** phiếu CONS-035 bỏ sót kế hoạch gốc **detector-first** (CONS-028 F03: model nền RF-DETR 7 lớp Hydro = nguồn chính; F28: bỏ GPT nếu không cải thiện) và kết quả LVL (Qwen zero-shot F1 0,07–0,09 FAIL). GPT v2: *"nút thắt có thể là định nghĩa và xác nhận lớp"* — đúng cho GPT / người duyệt; detector học thẳng ranh giới chuyên gia từ box Hydro nên không cần định nghĩa bằng chữ. **Khuyến nghị:** crop / prompt / anchor cho GPT → **NOT_RUN** (có lý do); M1 giữ vai trò gợi ý (QĐ 81 / 85 / 87); đi tiếp **T11c → FID-007 DONE → ALN-036 → FID-011 / EXP-004** (báo theo lớp crushed / bent / long scratch); giữ kiểm mù luật crushed (phục vụ người duyệt). Câu 5 khi đó chỉ còn phần "kiểm mù luật". Phân tích: [claude_phan_tich_gpt_v2_20261102.md](ALN-CONS-035/claude_phan_tich_gpt_v2_20261102.md).

**Andy chốt câu 5–9 (QĐ 88, #642 "đồng ý"): theo khuyến nghị; câu 5 chỉ còn kiểm mù luật (chẩn đoán crop → NOT_RUN theo câu 9).** [Nguồn](../source/20261102_andy_aln_qd88_tam_dung_gpt_di_tiep_model_nen.md)

## 5. Không nhận — vì sao
- **Đổi 5 / 10 ảnh vòng 2** (Grok): mất cặp đo lặp; ảnh mới đi vào nhóm ca khó riêng (GPT cùng ý giữ 10).
- **`not_defect` cần ≥ 2 người xác nhận** (Grok): một người vẽ → "chỉ vùng đã duyệt, cấp vùng, lưu người xác nhận" (GPT).
- **Đo `not_defect` trên vùng nền Hydro** (Grok): Hydro không gán nhãn `not_defect`; vùng không box ≠ đã xác nhận (B09).
- **"Anchor là thứ duy nhất nâng GPT đáng kể"** (Copilot): không có số (V3).
- **Kappa / "Cohen-like" làm chỉ số chính** (Copilot): GPT — không gộp thay đổi lớp / mức / hình học thành một số.
- **7 thử nghiệm Q11 cùng lúc** (GPT): quá sức 1 người → giữ 5 thử nghiệm theo thứ tự §4.2; "workflow benchmark" khi có giao diện duyệt.
- **Trích số từ 7 nguồn ngoài của GPT**: Claude chưa kiểm (V3) — chỉ dùng làm lý do phương pháp.
- **"Vùng biên lỗi đã có box chuyên gia" làm `not_defect`** (Grok v2 Q4): vùng có box là vùng lỗi — sai định nghĩa trạng thái.
- **Ngưỡng N1-local "top-1 ≥ 0,45 hoặc Δ > −0,15"** (Grok v1 + v2 Q10): không căn cứ (V3) — ngưỡng đặt kèm lý do khi viết README (như δ 0,10 của N1, QĐ 78).
- **"Kế hoạch ưu tiên T11c / N1-local trước sửa gốc — ngược"** (Grok v2 Q11): đọc sai — T11c là cổng FID-007 bước 2, không phải bước cải thiện GPT; N1-local chưa quyết.
- **Ý kiến về thứ tự của vòng 2** (Grok, GPT): đổi theo thứ tự phiếu ghi sẵn → không dùng làm căn cứ (§2.4).

## 6. Việc tiếp theo
- Andy chốt §4.3 → QĐ mới → sửa RPT-010 (chữ ĐẠT, T11c CONTAMINATED, ca khó) · FID-007 §3.7 / §3.8 · EXP-017 §6 + CONS-035 thứ tự.
- 03/11: sửa `cvat_t11.py` vòng 2 (10 ảnh + ≤ 5 ảnh ca khó) + test → Andy vẽ → so 6 chỉ số → RPT-010 v1.0 → QĐ FID-007 DONE.
- Viết README kiểm mù luật crushed (kiểu RPT-009 T01) sau khi Andy viết luật.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v2.1 DONE | 2026-11-02 | QĐ 90: T11c bỏ → khép vòng tư vấn; việc còn mở chuyển vào backlog (ALN-129, ALN-008, FID-002) |
| v2.0 FINAL | 2026-11-02 | **QĐ 88** (Andy #642 "đồng ý … cons 35 final"): §4.4 câu 5–9 theo khuyến nghị · thêm §0 kết luận cuối · còn ghi kết quả áp dụng T11c (CT-025) |
| v1.3 | 2026-11-02 | Andy #641: §4.4 câu 9 — tạm dừng nhánh cải thiện GPT, đi tiếp model nền (CA-022: phiếu bỏ sót kế hoạch detector-first) · phân tích sâu GPT v2 |
| v1.2 | 2026-11-02 | Andy #639–#640: §2.2 thêm bảng Grok vòng 2 từng câu (so vòng 1, đánh giá) · §4.4 câu 5 thêm crop đa tỷ lệ + đăng ký lại ngưỡng 0,70 · §5 thêm 4 mục không nhận (vùng biên lỗi, ngưỡng N1-local, Q11 đọc sai, thứ tự vòng 2) |
| v1.1 | 2026-11-02 | Andy #637–#638: thêm vòng 2 Grok + GPT (§1, §2.4 — tư vấn đổi thứ tự theo phiếu) · §2.5 đánh giá chất lượng 3 nguồn (gồm Copilot #637) · §4.4 câu 5–8 chờ Andy. Phần §4.3 (QĐ 87) giữ nguyên |
| v1.0 APPROVED | 2026-11-02 | **QĐ 87** (Andy #635): §4.3 câu 1–4 theo khuyến nghị; áp vào RPT-010 v0.2 · FID-007 v1.9 · EXP-017 §6 · FID-002 |
| v0.2 | 2026-11-02 | Andy #634: thêm GPT (nguồn 3) — §2.3, cột GPT §3, §4 viết lại (thứ tự 3 / 3, T11c CONTAMINATED, hiển thị người-trước-GPT-sau), §4.3 thêm câu 4, §5 thêm 3 mục |
| v0.1 | 2026-11-02 | Tạo (Andy #633): 2 nguồn Copilot + Grok |
