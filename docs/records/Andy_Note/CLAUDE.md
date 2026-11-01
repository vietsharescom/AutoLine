# ALN-CONS-025 — Trả lời của Claude AutoLine (nội bộ, 2026-10-31)
Người trả lời: Claude AutoLine — **không phải nguồn độc lập** (Claude soạn phiếu và đọc hết hồ sơ). Viết theo yêu cầu Andy "TƯ VẤN TOÀN BỘ FILE NÀY …ALN-CONS-025…" (hàng đợi #282), **trước khi** gửi 3 AI; khi tổng hợp sẽ đặt cạnh GPT · Grok · Copilot.
Ký hiệu: **[số]** = có số đo trong phiếu §1.2 (mã A–F) · **[suy đoán]** = cách hiểu của Claude, chưa đo. Mã phương án G1–G4 / H1–H5 theo §1.4; bảng chiến lược S1–S8 theo §1.2 G.

## Q0 — Tiếp tục hay đổi toàn bộ pipeline?
**Quan điểm:** **Tiếp tục S1–S8, không đổi toàn bộ — nhưng đổi ưu tiên và vai trò.** Trục chính = **model nền train trên nhãn chuẩn Hydro rồi thêm dần LineVue** (S8, Stage 2 của lưu đồ); VLM (GPT / Qwen) = **nguồn nháp phụ** và là **phương án cho khách chưa có model nền**.
**Lý do:**
- S1–S3 là điều kiện cho **mọi** phương án (một chuẩn, gold khoá, chặn rò). E3 thất bại vì **thiếu chuẩn** (box sai, `mold`), không phải vì chọn sai model. [số: E3]
- Bằng chứng mạnh nhất nằm ở học có giám sát: E1 F1 80–83 % trong miền Hydro; E3 chỉ 85 ảnh LineVue (nhãn còn sai chuẩn) đã R@10 0,52. GPT tốt nhất chỉ R 0,31 trên LineVue. [số: E1, E3, A3]
- Lưu đồ khách đã có chỗ cho model train (Stage 2) — không cần đổi lưu đồ, chỉ đổi trọng tâm.
**Đổi ưu tiên cụ thể:**
1. **Gold LineVue nhỏ làm sớm** (30–50 ảnh vẽ mù, từ 2 video giữ riêng) ngay sau khi khoá bộ lớp — mọi câu hỏi về LineVue đều chờ thước này.
2. **Đo ngay câu chưa có số quan trọng nhất:** model Hydro (đã chuẩn hoá ảnh) chạy thẳng trên gold LineVue → rồi + 5 / 20 / 45 vết LineVue.
3. **Thử gọi tên bằng GPT trên Hydro trước** (có nhãn chuyên gia, không chờ gold LineVue) — xem Q2, Q7.
4. **Chấm 2 tầng** (Q9).
**Rủi ro nếu tiếp tục:** chậm — còn 4 bước trước khi có số LineVue đầu tiên. Giảm bằng mục 1–3. **Rủi ro nếu đổi toàn bộ:** đuổi theo model mới khi chưa có thước LineVue → lặp lại vòng "thử nhiều, không kết luận" của dự án trước.
**Chỗ có thể sai:** nếu Hydro → LineVue chuyển rất kém (cáp ngang / dọc, phông xanh / nền hiện trường) thì trục model nền yếu ở giai đoạn đầu và VLM quan trọng hơn — chính vì vậy phải đo mục 2 sớm.
**Nguồn:** phiếu §1.2 E1, E3, A3, S1–S8 · **Độ tin cậy:** cao (hướng), vừa (mức chuyển giao).

## Q1 — Cơ chế
**(a) Tìm chính xác nhưng dè dặt (~2 box / ảnh, 1/3 ảnh 0 box):**
- Câu tự hạn chế trong prompt nâng ngưỡng "là lỗi" → mất lỗi nhẹ. [số: A6]
- Vết 13–19 px trên ảnh 1920 px bị thu nhỏ khi model mã hoá ảnh → chi tiết dưới ngưỡng nhìn; cắt dải + phóng ×2 gần gấp đôi recall. [số: A2, A3]
- Model được tinh chỉnh để **tránh bịa**, ưu tiên câu trả lời ngắn, nêu vài vùng nổi bật; số box không theo số vết. [suy đoán, khớp A4–A5]
**(b) Tên hợp lý nhưng trôi từ:** GPT sinh **chữ tự do**, không có tập nhãn cố định; nó mô tả **bề ngoài** (abrasion, gouge, scratch), còn lớp Hydro định nghĩa theo **cơ chế + ngưỡng so với bề rộng sợi**. Hai hệ từ không khớp 1–1 → "gouge" rơi vào cả crushed lẫn long scratch. Lấy mẫu sinh chữ khiến từ đồng nghĩa đổi giữa các lần. [số: B5, B6; cơ chế: suy đoán]
**(c) Hỏi từng lớp → "đồng ý giả":** câu hỏi dẫn dắt ("có spaced strand không?") làm model thiên về "có"; mỗi lượt độc lập nên các lớp **không cạnh tranh nhau** → một vùng nhận 2–7 lớp. [số: B2; cơ chế: suy đoán]
**(d) Định nghĩa chữ không sửa được:** định nghĩa Hydro dựa trên **thước thị giác** ("hẹp hơn 1/3 bề rộng sợi") mà model không đo được từ chữ; chữ không thay được ví dụ nhìn thấy. [số: B3; cơ chế: suy đoán]
**Độ tin cậy:** cao cho phần có số; vừa cho cơ chế.

## Q2 — Chọn G1–G4 + prompt
**Quan điểm:** chạy **G1 làm mốc**, **G3 làm nhánh chính**, **G2 làm nhánh rẻ** (khác B2 vì buộc **chọn một trong danh sách** → các lớp cạnh tranh nhau; có thể bớt "đồng ý giả" — phải đo), **G4 song song**. Thêm **G3 + G4 lai**: DINOv2 / anchor đề xuất top-3 lớp → GPT chỉ chọn trong 3 lớp đó, kèm 1 ảnh mẫu mỗi lớp (ít ảnh hơn, bớt nhầm lớp hiếm).
**Đo gọi tên trên Hydro trước** (nhãn chuyên gia, box đúng có sẵn theo fold) — tách sạch câu "GPT gọi tên được không" khỏi câu "GPT tìm được không".
**Prompt lượt 1 (tìm vùng — trung tính, không câu tự hạn chế):**
> You are inspecting one image of an overhead power cable. Only consider the cable itself; ignore the background, clamps, bolts and support hardware. List every visible defect region on the cable, including small or light ones; images usually contain several defects. Return JSON only: {"regions": [{"box_2d": [x1, y1, x2, y2], "note": "<= 5 words"}]}.

**Prompt lượt 2 (gọi tên trên crop có lề ngữ cảnh, vùng ứng viên đóng khung đỏ):**
> The image is a crop of a power cable. The red rectangle marks one candidate defect. Choose exactly one label for the marked region from this list: broken strand, welded strand, bent strand, long scratch, crushed, spaced strand, deposit, uncertain. Use "uncertain" if the evidence is not sufficient to choose. Definitions: <class card, model version>. Return JSON only: {"label": "<one label>", "evidence": "<= 10 words"}.

Đổi câu = phiên bản mới; không đổi prompt và cách cắt ảnh cùng lúc.
**Nguồn:** B1–B6, D1–D3 · **Độ tin cậy:** vừa (chưa có số cho G2 / G3).

## Q3 — Class card cho GPT
**Quan điểm:** bản cho model **≤ 3 dòng / lớp, tiếng Anh**: (1) định nghĩa nhìn thấy được, lấy nguyên văn bảng S1 chuyên gia · (2) **dấu hiệu phân biệt** với lớp hay nhầm (lấy từ bảng phân biệt đã dùng cho người) · (3) "không phải lớp này khi …". Có ngưỡng "so với bề rộng 1 sợi" vì đó là cách chuyên gia phân biệt, nhưng **không kỳ vọng** model đo đúng. **Chữ + 1–2 ảnh mẫu / lớp chỉ ở lượt 2**, không ở lượt tìm vùng. Bản đầy đủ (mức, ví dụ, luật vẽ) chỉ cho người.
**Lý do:** B3 cho thấy chữ không cứu hỏi-từng-lớp; trong G2 / G3 (chọn một) chưa đo → card là biến thể đo, không phải giả định thắng.
**Độ tin cậy:** vừa.

## Q4 — Chuẩn hoá tên
**Quan điểm:** ưu tiên **ràng buộc cấu trúc** (danh sách đóng + enum + `uncertain`, G2 / G3) hơn sửa sau. Nếu dùng tên tự do (G1): chuẩn hoá theo nghĩa bằng LLM về 7 lớp + `uncertain`; từ mơ hồ ("gouge", "abrasion") → **không ép**, chuyển `needs_visual_classification` (lượt 2 / anchor / người). **Bỏ phiếu 3 lượt** (cùng crop) và qua **khung kề cùng vết**: đa số ≥ 2 / 3 thì nhận, không thì `uncertain`.
**Lý do:** bảng từ khớp chính xác chỉ 4 / 43 – 28 / 51 [số: B6]; bỏ phiếu qua khung ở bộ gọi tên ảnh mẫu nâng đúng 0,68 → 0,89 trên 83 % vết [số: D4 — bộ khác, cùng nguyên lý].
**Độ tin cậy:** cao (hướng), vừa (mức lợi với GPT).

## Q5 — Xử lý ảnh cho GPT
**Quan điểm:** **cắt dải cáp + phóng ×2 làm mặc định** [số: A3]. Chia đoạn chỉ khi có **lượt lọc sau** (lượt 2 GPT hoặc Qwen xác minh — Qwen hợp xác minh, AUROC 0,78 [số: A9]) để bù FP × 4 [số: A7]. **Thay nền**: chưa đo với GPT; rủi ro tô mất đầu sợi chìa / vết sát mép mask → chỉ thử như một nhánh khi có mask dải cáp đạt chất lượng (bước chuẩn hoá ảnh). Không màu nền tương phản, không CLAHE [số: C3].
**Độ tin cậy:** cao cho cắt dải; thấp cho thay nền với GPT.

## Q6 — Ảnh mẫu trong GPT
**Quan điểm:** có thể có lợi **ở lượt 2**, chưa có số. 1–2 ảnh / lớp, lấy từ **Hydro phía train của fold** (chấm Hydro) hoặc từ ảnh LineVue **không thuộc video gold**; chọn đa dạng (khác cáp, khác mức); ảnh mẫu đánh nhãn rõ "reference", vùng hỏi đóng khung riêng. Để bớt "chép": dùng biến thể lai G3 + G4 (chỉ đưa ảnh mẫu của 3 lớp ứng viên), đo **có / không ảnh mẫu** trên cùng vùng. Few-shot kiểu "nhét ví dụ vào prompt" ở bài toán khác đã không giúp [số: B-hồ sơ EXP-049, ΔAUROC −0,013] → kỳ vọng thấp.
**Độ tin cậy:** thấp–vừa.

## Q7 — Kế hoạch 1.5 thiếu gì
1. **Thiếu đo gọi tên trên Hydro trước** (có nhãn chuyên gia ngay) — tách lỗi gọi tên khỏi lỗi tìm vùng.
2. **Thiếu trần người:** độ tự nhất quán của người vẽ gold (vẽ lại sau ≥ 1 ngày) + mức khớp với chuyên gia (11 / 20 [số: F2]) — so model với trần này, không với 100 %.
3. Chấm theo hợp đồng đo dự án (IoU 0,5) làm số chính, ghép tâm + IoU 0,3 chỉ để so số cũ.
4. Báo **chi phí + giây / ảnh** và **% `uncertain`** (gọi tên nhiều `uncertain` thì người vẫn phải làm).
5. Gold LineVue phải **vẽ mới** (không dùng gold v1 / GT3 nhãn cũ).
**Độ tin cậy:** cao.

## Q8 — PHẦN 2 tự do
**Thiết kế đề xuất:**
1. **Model nền** (RF-DETR Small; 1 lớp `defect` + đầu 7 lớp) train trên Hydro **đã chuẩn hoá ảnh** (bỏ thước, bỏ phông xanh) — RF-DETR đã train được trên GPU 6 GB này (VRAM 2,6–3,5 GB [số: hồ sơ EXP-007]).
2. Đo **chuyển thẳng** sang gold LineVue → rồi **đường học** + 5 / 20 / 45 vết LineVue (đếm theo vết độc lập).
3. GPT / VLM: **nháp cho vài chục ảnh đầu** (H4) để người vẽ nhanh hơn — đúng vòng James.
4. Gọi tên: model nền đa lớp + anchor top-3 gợi ý → người chọn.
**Xếp hạng:** H1 > H4 > H2 > H3 (H3 làm đối chứng zero-shot rẻ).
**Khách mới cần bao nhiêu mẫu:** chưa biết cho LineVue. Trong miền Hydro: 10 vết / lớp → F1 0,60–0,63; đạt 0,9 × mức đầy đủ cần ~200 ảnh / lớp [số: hồ sơ EXP-012, EXP-013]. Khác miền chắc cần nhiều hơn [suy đoán].
**Độ tin cậy:** vừa.

## Q9 — Chuẩn / gold
**Quan điểm:**
- **Chấm 2 tầng:** tầng 1 "có phải lỗi không" (vị trí) = số chính, khách quan hơn · tầng 2 "đúng lớp" = báo riêng theo lớp, có `uncertain`, ma trận nhầm.
- **Trần thực tế tầng 2 ≈ mức đồng thuận người** — hiện Andy khớp chuyên gia ~55 % về lớp trên Hydro [số: F2]; sau pilot + bảng phân biệt có thể tăng. Không đặt mục tiêu model "đúng 7 lớp" cao hơn trần này.
- Gold LineVue: vẽ theo luật đã khoá, có lớp `uncertain` cho vùng không phân xử được; đo **tự nhất quán** (vẽ lại ~10 ảnh); nếu được, một người thứ hai vẽ một phần để đo đồng thuận.
- Lớp < ~30 vết độc lập: "chưa đủ để kết luận".
- Báo phụ theo **nhóm dễ nhầm** (ví dụ crushed ↔ long scratch) để thấy lỗi nằm ở ranh giới nào — không đổi bộ lớp.
**Lưu ý khi chấm LineVue theo chuẩn Hydro:** phân bố lớp khác hẳn (crushed + long scratch ~70 %) [số: F6] → số gộp bị 2 lớp này chi phối; long scratch là lớp model Hydro yếu nhất (F1 0,18) [số: F6].
**Độ tin cậy:** cao.

## Q10 — Khách mới
**(a) Cùng miền (cáp điện, ảnh mới):** model nền + chuẩn hoá ảnh (tìm dải cáp, zoom) + vài chục vết của khách để tinh chỉnh + vòng người sửa. Gold nhỏ của khách là bắt buộc trước khi hứa số.
**(b) Khác miền (lò hơi, thiết bị):** model Hydro gần như không dùng được. **Dùng lại:** khung quy trình (chuẩn nhãn có phiên bản, gold, chặn rò, thước đo 2 tầng), VLM làm nháp zero-shot, SAM 3 làm mask, vòng người sửa, pipeline. **Khách phải đưa:** định nghĩa lớp + 5–20 vết / lớp có ảnh mẫu + chấp nhận một gold nhỏ; lớp phải **nhìn thấy được** trên ảnh (ví dụ rò hơi không thấy trên ảnh tĩnh thì không đưa vào). Zero-shot ở miền mới = **bản nháp**, chưa phải nhãn đúng.
**Độ tin cậy:** vừa–cao.

## Chỗ Claude có thể đang sai
- Chuyển giao Hydro → LineVue có thể rất kém → trục model nền chậm cho kết quả.
- GPT phiên bản mới có thể gọi tên tốt hơn số cũ (B2–B6 đo trên một phiên bản).
- Trần 11 / 20 đo trước pilot, trên Hydro — trên LineVue sau khi khoá luật vẽ có thể khác.
- Claude soạn phiếu nên có thiên lệch theo cách đặt câu hỏi của chính mình.
