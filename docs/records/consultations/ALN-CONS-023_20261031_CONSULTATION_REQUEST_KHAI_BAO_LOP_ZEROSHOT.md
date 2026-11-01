# ALN-CONS-023 — Phiếu yêu cầu tư vấn: khai báo lớp bằng prompt + anchor để zero-shot / ít dữ liệu vẫn tìm và gọi đúng loại lỗi
ID: ALN-CONS-023 | Version: v0.1 | Status: DRAFT | Date: 2026-10-31
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-FID-014 v0.1 DRAFT (bước 2 · ô James J01) · SRS-CS-001, CS-004, S1-005 · QĐ 19, 29 · ALN-055, ALN-057 · ALN-REF-008 §11b
Nguồn được hỏi: GPT · Grok · Copilot (Andy gửi) — nguyên văn ở `ALN-CONS-023/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy 2026-10-31: "chủ đề này khá phức tạp. theo yêu cầu đề bài là zeroshot và few data mà hệ thống phải detect được defect và phải gán nhãn đúng loại.
     và chỉ cần khai báo bằng prompt và anchor. trong khi đó với gpt aspha và gpt sol đã từng thử đều rất thấp kết quả. vậy giải pháp là gì? claude phải đính kèm
     các kết quả đã từng làm cho vấn đề này. cần thì qua linevue lấy kết quả thử nghiệm. viết tư vấn phương án 1. theo lưu đồ hiện nay 2. phương án khác cho ai tự do
     đề xuất và sẽ đưa vào thử nghiệm thêm ngoài phương án chính. viết cons request cho docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md"
     Chỉ dán §1. §1 không có ảnh / tên tệp / số riêng của khách ngoài số tổng hợp; số đọc từ README thí nghiệm dự án trước (LVL, chỉ đọc, V2 — chưa đo lại ở AutoLine).
     "GPT aspha" = GPT-6 Astra (dự án trước, Hydro); "GPT sol" = GPT-6.1 Sol (LVL-EXP-037, LineVue). -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine, theo yêu cầu của Andy (chủ dự án): "viết tư vấn phương án 1. theo lưu đồ hiện nay 2. phương án khác cho ai tự do đề xuất và sẽ đưa vào thử nghiệm thêm ngoài phương án chính"

### 1.1 Mục đích — chúng tôi muốn gì
Chúng tôi xây **AutoLine**: pipeline tự gán nhãn lỗi trên ảnh dây cáp điện cao thế (ảnh robot quay dọc cáp). Đề bài của khách (James, 3 slide) đi theo lưu đồ:
**(1) Define class — "type, anchors, prompts"** → (2) người vẽ một bộ gold nhỏ, không bao giờ train → (3) VLM tìm vật (box / point; Qwen chạy local, GPT chỉ khi dữ liệu công khai) → (4) SAM 3 tạo mask → OBB → (5) "Good enough?" chấm nháp trên gold → YES: nháp vào vòng gán nhãn có người sửa (Stage 1) · NO: người vẽ từ đầu trong CVAT → Stage 2: train model, model làm nháp, retrain khi tốt hơn trên gold.

Khách mới thường chỉ đưa **vài chục đến vài trăm ảnh không nhãn** + mô tả công ty / ngành + một câu yêu cầu kiểu "tìm defect loại cáp điện". Đề bài muốn: **chỉ khai báo lớp bằng prompt + anchor (ảnh mẫu)**, hệ thống **tìm được lỗi và gán đúng loại** ngay từ đầu (zero-shot / few-shot).

Chúng tôi cần một **thiết kế khai báo lớp (bước 1) thực tế**, biết rõ cái gì làm được bằng prompt + anchor, cái gì không — vì các lần thử trước cho kết quả thấp (§1.2).

### 1.2 Hiện trạng — đã có gì
**Dữ liệu:**
- **Hydro** (CableInspect-AD, công khai, CC BY-NC-SA 4.0): 3 cáp, ~4.800 khung 1920 × 1080, phông xanh, cáp nằm ngang, **3.864 box** chuyên gia Hydro-Québec, **7 lớp** có mức: broken strand (partial / complete / extracted) · welded strand (superficial / partial / deep) · bent strand · long scratch · crushed · spaced strand · deposit (light / important — ngưỡng theo bề rộng 1 sợi). Đã chia 5-fold theo cụm vết, khoá.
- **LineVue** (dữ liệu khách, chỉ mô tả): 2.241 ảnh hiện trường, cáp dọc / nghiêng, nền thay đổi (rừng, đất, giá kim loại), vết nhỏ (nhiều vết rộng ≤ 13 px trên ảnh 1920 px). **Chưa có nhãn hợp lệ** theo chuẩn Hydro (sẽ vẽ gold ~vài chục ảnh). Thư mục khách chỉ có cờ good / anomaly ở cấp ảnh, và cờ này không sạch (20 / 25 ảnh "good" trong một mẫu có vết thật).
- **Máy:** 1 GPU RTX 2060 6 GB. Qwen3-VL 2B fp16 chạy được (~2,3 s / ảnh); 4B nf4 hiện lỗi khi nạp. SAM 3 chạy local. GPT qua API được, nhưng gửi ảnh khách ra ngoài phải được chủ dự án cho phép từng lần.

**Kết quả đã đo ở dự án trước của chúng tôi (cùng đề bài, dữ liệu trên; số đọc từ báo cáo thí nghiệm, chưa đo lại):**
| # | Thử gì | Dữ liệu / thước | Kết quả | Hạn chế phải đọc kèm |
|---|---|---|---|---|
| R1 | **GPT-6 Astra zero-shot**, 1 prompt cố định, 1 lớp "defect" | Hydro 579 khung, box F1 @ IoU 0,3 ghép 1–1 | **F1 72,1 %** (KTC 65–78), P 84 / R 63, AUROC ảnh 0,92 — **ngang RF-DETR train 44 box / lớp (72,1)**, thua RF-DETR train đủ 2.418 box (80,6) | Hydro dễ: phông xanh, cáp to, ngang |
| R2 | Qwen3-VL 2B zero-shot, cùng thước | Hydro | box F1 **30,6 %** | model nhỏ |
| R3 | Qwen 2B / 4B zero-shot "defect on the cable" | LineVue 296 ảnh, cấp ảnh | point 2B P 0,67 / R 0,61 nhưng **báo nhầm 33 % ảnh tốt**; box 2B báo lỗi trên **99 % ảnh tốt** → gần đoán mò (mốc "tất cả có lỗi" F1 0,69) | nhãn cấp ảnh của khách không sạch |
| R4 | Qwen tự **đặt tên** lỗi theo prompt kiểu khách | LineVue 296 ảnh | phân biệt ảnh lỗi kém hơn prompt chung (Youden 0,05–0,12 vs 0,27); tên chỉ lặp từ trong prompt ("dirt" cho cả ảnh tốt) | — |
| R5 | **GPT-6.1 Sol** zero-shot | LineVue gold 50 ảnh / 188 vết (người xác minh), F1 mức vết | **cắt dải cáp phóng to ×2: F1 0,44** (P 0,77 / R 0,31) · nguyên khung **0,26** (R 0,15) · Qwen 4B **0,07** | gold v1 phần lớn từ ứng viên máy (vòng tròn, có lợi cho GPT) |
| R6 | GPT hỏi **1 lớp / lượt** (đúng kiểu "runs once per class") ± **định nghĩa lớp bằng chữ** | Hydro 20 khung | hỏi mở box F1 0,69 → hỏi 1 lớp / lượt **0,20**: GPT trả "có" cho **mọi** lớp được hỏi (50 % lượt hỏi lớp vắng vẫn trả box); **định nghĩa chữ không sửa được** | mẫu nhỏ |
| R7 | GPT trần mềm | LineVue | ~**2 box / ảnh** bất kể ảnh có ~10 vết; ép "list every defect" chỉ tăng nhẹ; chia ảnh 4 đoạn: R 0,24 → 0,38 nhưng FP × 4 | — |
| R8 | Qwen **few-shot** (1 ví dụ dương + 1 âm trong prompt) xếp hạng vùng đề xuất | LineVue 404 vùng | AUROC 0,682 → **0,670** (Δ −0,013, KTC chứa 0) — **không giúp** | — |
| R9 | **Anchor ảnh mẫu → gọi tên** (vector DINOv2 + kNN / logistic) khi **vùng đã đúng** (box chuyên gia) | Hydro 7 lớp | top-1 **0,53 (5 ảnh / lớp)** · 0,70 (mọi ảnh) · top-3 0,82–0,90 · mốc đoán 0,14 | vùng là box người, không phải nháp |
| R10 | Anchor → gọi tên trên LineVue (box nháp RF-DETR) | LineVue VALID | top-1 **0,427** = đúng bằng RF-DETR tự gọi tên; top-3 0,83 **thấp hơn** mốc "luôn gợi ý 3 lớp đông nhất" 0,97 | LineVue gần như chỉ 4 lớp; nhãn cũ có lớp `mold` (đã bỏ) |
| R11 | Phát hiện bất thường cấp ảnh (không lớp, so với ảnh bình thường) | LineVue 296 ảnh | DINOv2 cả khung AUROC **0,845** · PatchCore 0,78 · AnomalyCLIP 0,76 · Qwen + kNN 0,61 | cấp ảnh, không phải vị trí vết; nhãn khách bẩn |
| R12 | **Detector train ít nhãn** (RF-DETR, 85 ảnh LineVue) | LineVue VALID, R@10 ghép tâm | R **0,52** / P 0,60 (cả ảnh = ô dải cáp) — **số nhãn quyết định**: 45 → 85 ảnh nâng R 0,08 → 0,52 | nhãn cũ có `mold`; tập chấm có rò (9 / 13 video có ảnh trong train) |
| R13 | RF-DETR train trên Hydro 7 lớp (có lớp) | gold Hydro 289 khung | box F1 có lớp **0,64–0,66** · theo lớp: welded 0,89 · spaced 0,83 · broken 0,75 · deposit 0,62 · crushed 0,55 · long scratch 0,18 · bent 0,00 | lớp hiếm (bent, long scratch) quá ít vết |

**Tóm lại (cách chúng tôi đọc, có thể sai):** (a) VLM zero-shot **tìm vùng** được ở mức nháp trên ảnh dễ (Hydro) nhưng yếu trên ảnh hiện trường (LineVue); (b) VLM **gọi tên 7 lớp** bằng chữ / định nghĩa **gần như không được**; (c) few-shot trong prompt không giúp; (d) anchor ảnh mẫu gọi tên được trên Hydro khi vùng đúng, nhưng không hơn mốc trên LineVue; (e) **nhãn người + train** là thứ duy nhất tăng mạnh.

**Thuật ngữ:** *anchor* = ảnh mẫu của một lớp, dùng làm ví dụ cho model · *class card* = mô tả chữ một lớp (định nghĩa, mức, dễ lẫn với lớp nào) · *zero-shot* = model chưa từng train trên dữ liệu dự án · *gold* = bộ nhãn người chỉ để chấm, không bao giờ train · *R@10* = tỉ lệ vết được tìm thấy trong 10 đề xuất đầu · *ghép 1–1* = mỗi vết ghép tối đa một box.

### 1.3 Vấn đề — đang phân vân gì, cần tư vấn gì
- **Điều chưa chắc:** đề bài nói "chỉ khai báo bằng prompt + anchor" là đủ để hệ thống tìm và gọi đúng loại lỗi. Số của chúng tôi cho thấy điều đó **chưa đúng** với VLM chúng tôi có (Qwen 2B local, GPT qua API) trên ảnh hiện trường. Chúng tôi không biết đó là giới hạn của **cách dùng** (prompt, cắt ảnh, cách đưa anchor) hay giới hạn **thật** của zero-shot với lỗi nhỏ, nhiều loại gần giống nhau.
- **Cần tư vấn:** (1) với đề bài này, **bước "Define class" nên khai báo gì** (prompt, anchor, class card, thứ khác) để có ích thật; (2) **phương án chính** theo lưu đồ hiện nay có hợp lý không; (3) **phương án khác** đáng thử song song (tự do đề xuất), kể cả ngoài VLM.
- **Ràng buộc:** GPU 6 GB · không gửi ảnh khách ra ngoài nếu chủ dự án không cho · gold không bao giờ train · bộ lớp cố định 7 lớp Hydro (không thêm lớp) · mỗi phương án phải đo trên **cùng thước** (gold, ghép 1–1, IoU 0,3) trước khi chọn.
- **Ngoài phạm vi:** mua GPU · đổi bộ lớp · cách chia dữ liệu (đã khoá).

### 1.4 Hướng chúng tôi đề xuất + chỗ cần chi tiết hơn
**Phương án 1 — theo lưu đồ hiện nay (đang viết trong thiết kế FID-014):**
| Phần | Làm gì |
|---|---|
| Type | 7 lớp Hydro cố định, có phiên bản, máy kiểm |
| Class card | ghép từ định nghĩa chuyên gia + cặp lớp dễ lẫn + "không phải lớp này"; bản cho người (VN + EN), bản cho model (EN ngắn) |
| Prompt | **chỉ tìm vùng "defect"** (một lớp), câu trung tính "list every visible defect on the cable, including small or light ones" + "only consider the cable itself; ignore background, clamps, bolts"; khoá bằng hash |
| Gọi tên | **không để VLM gọi tên** ở bản đầu (R6); người chọn lớp trong CVAT, hoặc model đa lớp sau khi train (Stage 2) |
| Anchor | mặc định **không dùng** (mốc zero-shot thuần); anchor là biến thể đo bằng thí nghiệm; lấy từ Hydro theo fold (không rò) |
| Chữ của khách | chỉ lưu hồ sơ, **không** đưa vào prompt |
| Sau đó | SAM 3 → mask → OBB → "Good enough?" trên gold. Theo số R3–R7 dự kiến **NO** trên LineVue → người vẽ / sửa → Stage 1 → train detector (R12, R13) |
Ưu: đúng lưu đồ, ít giả định, đo được. Nhược: thừa nhận zero-shot **không gọi được tên**; bước 1 "anchors" gần như không được dùng → **lệch ý đề bài** "chỉ khai báo bằng prompt + anchor".

**Phương án 2 — tự do đề xuất (thử song song, ngoài phương án chính).** Các ứng viên chúng tôi nghĩ tới, **chưa thử ở dự án này** (mô tả theo hiểu biết, độ tin cậy thấp — nhờ người tư vấn sửa / bổ sung / loại):
| Mã | Ý tưởng | Vì sao có thể giúp |
|---|---|---|
| 2a | **SAM 3 nhận prompt khái niệm** (chữ + ảnh mẫu) để tìm mọi vùng giống anchor | đúng chữ "prompt + anchor" của đề bài; không cần VLM gọi tên |
| 2b | **Detector open-vocabulary** nhận chữ và / hoặc ảnh mẫu (họ Grounding DINO, OWLv2, YOLO-World) | sinh box theo lớp từ prompt / ảnh mẫu, chạy local |
| 2c | **Phát hiện bất thường** (so với ảnh cáp bình thường, R11) để tìm vùng → anchor / kNN gọi tên (R9) | không cần nhãn lỗi để tìm vùng |
| 2d | **Model nền** train trên Hydro 7 lớp (R13) → áp cho khách mới, tinh chỉnh bằng vài chục ảnh khách | "khai báo lớp" = chọn lớp có sẵn trong model nền; dùng nhãn người sớm (R12) |
| 2e | Tinh chỉnh nhẹ VLM (LoRA) trên Hydro | VLM học "lỗi cáp" là gì |
| 2f | Kết hợp: VLM / bất thường tìm vùng → anchor gợi ý top-3 tên → người chọn trong CVAT | tách "tìm" và "gọi tên" (luật dự án trước) |
Đang nghiêng về: **Phương án 1 làm mốc + 2–3 ứng viên của Phương án 2 thử song song**, vì số cũ cho thấy tách "tìm vùng" và "gọi tên" là đúng, và nhãn người là đòn bẩy lớn nhất.
Cần người tư vấn làm rõ: ứng viên nào đáng thử nhất trên **GPU 6 GB**, và **anchor** nên đi vào đâu (VLM, SAM 3, detector, bộ gọi tên) để có ích thật.

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn kế hoạch này
- **Câu hỏi cần số:** với cùng khai báo lớp (card + prompt ± anchor), phương án nào cho (i) **tìm vết** tốt nhất và (ii) **gọi đúng lớp** tốt nhất, ở 0 / 5 / 20 ảnh có nhãn của khách?
- **Phương án đem so:** P1 (VLM tìm "defect", không anchor) · P1 + anchor · 2–3 ứng viên Phương án 2 (chọn sau tư vấn).
- **Dữ liệu:** Hydro theo fold đã khoá (anchor chỉ lấy từ phía train của fold) · gold LineVue khi có (người vẽ, không bao giờ train). Đơn vị: vết vật lý. Không chọn cấu hình trên tập chấm.
- **Chỉ số:** tìm vết — recall / precision / F1 ghép 1–1 **theo hợp đồng đo FID-000 (IoU 0,5)**, IoU 0,3 chỉ báo phụ để so số cũ (sửa 31/10, ALN-CONS-024 §2.4) + R@10; gọi tên — top-1 / top-3 theo lớp trên vết tìm đúng, **so mốc "đoán lớp đông nhất"**; KTC 95 % bootstrap theo vết. Báo theo lớp; lớp < ~30 vết ghi "chưa đủ để kết luận".
- **Tiêu chí:** chốt trước khi chạy — một phương án "thắng" khi KTC của chênh lệch so mốc không chứa 0; ngược lại INCONCLUSIVE.
- **Kiểm rò:** anchor không từ gold / fold đang chấm (đã có code chặn); tên tệp không vào prompt.
- **Chi phí:** GPU local 6 GB; GPT chỉ khi chủ dự án cho; người: vẽ gold LineVue + vài chục ảnh nhãn cho phần "few".

### 1.6 Câu hỏi + khuôn trả lời
- Q1. Đọc bảng R1–R13: **zero-shot "prompt + anchor" tìm và gọi đúng 7 loại lỗi cáp** có khả thi với công nghệ hiện nay (2025–2026) không, hay nên nói thẳng với khách rằng cần một ít nhãn người? Giới hạn thật nằm ở đâu?
- Q2. Phương án 1 (§1.4) có sai / thiếu gì? Bỏ VLM gọi tên ở bản đầu có đúng không?
- Q3. **Anchor nên dùng ở đâu** để có ích nhất: trong prompt VLM · làm prompt cho SAM 3 · cho detector open-vocabulary · cho bộ gọi tên kNN · nơi khác? Bao nhiêu ảnh / lớp? Chọn anchor thế nào?
- Q4. **Phương án 2 tự do:** đề xuất tối đa 3 hướng đáng thử nhất trên GPU 6 GB (có thể ngoài danh sách 2a–2f), mỗi hướng: tên model / phương pháp cụ thể, vì sao hợp với lỗi nhỏ trên cáp, rủi ro, cách đo.
- Q5. Class card cho model nên viết thế nào (độ dài, ngôn ngữ, có số đo kích thước không)? Có bằng chứng card chữ giúp VLM phân lớp không (R6 nói không)?
- Q6. Cách dùng 5–20 ảnh có nhãn của khách hiệu quả nhất (few-shot prompt · tinh chỉnh · kNN · train detector)?
- Q7. Kế hoạch 1.5 còn thiếu / sai gì? Bạn sẽ làm khác thế nào?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn, không bịa số benchmark.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| Copilot | 2026-10-31 | [ALN-CONS-024](ALN-CONS-024_20261031_CONSULTATION_REPORT_KHAI_BAO_LOP_ZEROSHOT.md) v0.1 (nguyên văn `ALN-CONS-023/copilot_20261031.md`) |
| Grok | 2026-10-31 | ALN-CONS-024 v0.2 (nguyên văn `ALN-CONS-023/grok_20261031.md`) |
| GPT | 2026-10-31 | ALN-CONS-024 v0.4 (nguyên văn `ALN-CONS-023/gpt_20261031.md`) — chỉ Phương án 1 |

**Nguồn số trong §1.2 (dự án trước LVL, chỉ đọc, V2 — đọc README 2026-10-31):** R1 LVL-RPT-022 `TEAM_REPO_README_EN.md` dòng 88–97 (EXP-001 Hydro 579) · R2 LVL-RPT-015 §5a.4 · R3 LVL-EXP-017 v1.8 §0 · R4 LVL-EXP-018 v1.2 §0 / §5 · R5 LVL-EXP-038 v1.2 §0 "Kết quả" · R6 LVL-EXP-037 v1.3 §5 câu 3 · R7 ALN-REF-008 §11b (1) R2 / R4 (LVL-RPT-031 / 032, EXP-054) · R8 LVL-EXP-049 v1.1 §0 · R9 LVL-EXP-034 v0.3 §5 · R10 LVL-EXP-052 v1.2 §0 / §5 · R11 LVL-EXP-031 v1.1 §0 · R12 ALN-REF-008 §11b (1) R6 (LVL-EXP-056 §4g) · R13 LVL-EXP-010 v1.2 §0.

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 · đính chính | 2026-10-31 | §1.5 ghép IoU theo FID-000 (0,5), 0,3 chỉ báo phụ — lỗi Claude, GPT gợi ý đối chiếu FID-000 (CONS-024 §2.4). Bản đã gửi 3 AI là bản trước đính chính |
| v0.1 | 2026-10-31 | Soạn phiếu (Andy, hàng đợi #273): 13 kết quả cũ R1–R13 kèm hạn chế · Phương án 1 theo lưu đồ (FID-014 v0.1) · Phương án 2 tự do (6 ứng viên gợi ý) · kế hoạch thử nghiệm · 7 câu hỏi |
