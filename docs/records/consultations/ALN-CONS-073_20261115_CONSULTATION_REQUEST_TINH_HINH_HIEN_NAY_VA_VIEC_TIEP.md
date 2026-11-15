# ALN-CONS-073 — Phiếu xin tư vấn phiên mới: tình hình AutoLine mới nhất (15/11) + các quyết định còn mở + thứ tự việc tiếp
ID: ALN-CONS-073 | Version: v0.1 | Status: DRAFT — Andy gửi AI tư vấn | Date: 2026-11-15
Loại: PHIẾU YÊU CẦU
Gửi: GPT · Grok · Copilot — **phiên mới; tệp này tự đủ** (không cần đọc kho mã, không cần REF-013)
Ai soạn: Claude (AutoLine), theo Andy Tin #1703 (*"bảng yêu cầu tư vấn cho phiên mới, cập nhật tình hình hiện nay mới nhất vào 1 file"*)
Liên quan: ALN-RPT-046 KE_HOACH_CHUAN v1.6 + TASK v0.2 · ALN-RPT-047 (rà chéo kiến trúc ↔ ISO) · QĐ 311–325 · ALN-CONS-074 (rà chéo V3, phiếu riêng)

---

## 0. Cách dùng (cho Andy)
Mở phiên mới với AI → dán **toàn bộ tệp này** → đề nghị trả lời theo §1.6 (Q1–Q10). Mức chắc chắn trong tệp: **V0** = đã đo / kiểm trên tệp thật · **V1** = đọc từ tài liệu dự án · **V3** = suy luận của Claude.

## 1. Phiếu yêu cầu tư vấn

### 1.1 Mục đích
Nhờ phản biện **thứ tự việc tiếp theo** và **4 quyết định còn mở** sau khi AutoLine vừa chốt kiến trúc đích (QĐ 319–325) và đồng bộ toàn bộ tài liệu (15/11). Chúng tôi muốn biết: kế hoạch 43 task có đúng trọng tâm "giảm công người gán nhãn" không, chỗ nào thừa / thiếu / sai thứ tự, và cách xử lý các xung đột còn lại.

### 1.2 Hiện trạng

**a. Dự án.** AutoLine = pipeline **tự gán nhãn ảnh lỗi cáp điện cao thế**, đề bài 3 slide của James (Kinectrics): cold start → Stage 1 (máy nháp, người xác nhận) → Stage 2 (train model nháp, retrain). Mục đích duy nhất: **giảm công + chi phí người gán nhãn**; thước đo = công người / ảnh + chất lượng trên Gold. Khách đầu: **LineVue** (camera robot chạy dọc cáp). Một người làm (chủ dự án) + AI; máy RTX 2060 6 GB; GPT dùng được nếu chủ dự án duyệt tiền.

**b. Dữ liệu (V0).**
| Bộ | Cỡ | Vai trò |
|---|---|---|
| LineVue | 2.241 ảnh, 17 video + 39 ảnh không mã video | dữ liệu khách |
| Hydro-Québec CableInspect-AD | 4.806 tệp, 3 cáp, ~3.820 box chuyên gia 7 lớp | **không còn là chuẩn** (QĐ 324): dùng làm nguồn ảnh / vết cho tìm chỗ không lớp, mẫu đo đặc tả, định nghĩa tham chiếu |
| Nhãn LineVue người vẽ | pilot 25 ảnh / 82 vết (đã dùng train RF) · E2 10 / 27 · E3 20 / 60 · Q4 30 / 55 · L01 10 | tất cả nằm trên **15 video phát triển** — không độc lập theo video |
| Chia tập (QĐ 295) | phát triển 15 video (1.782 ảnh) · nghiệm thu `inspection_09` bỏ frame 72 (193) · **test cuối `inspection_14` (226)** · E3 = tập so sánh có ghi sổ | chi tiết + câu hỏi riêng ở CONS-074 |

**c. Kiến trúc đích đã duyệt (QĐ 319–325; lưu đồ 54 ô).** Đi **từ pixel, lớp gọi sau**:
1. Nhận ảnh → EDA lọc trùng khung → chuẩn hoá / cắt dải cáp → **gán vai trò theo video** (DEV · CALIBRATION · tập đo công · **giữ chỗ video Gold** trước khi ai xem nháp).
2. **Hồ sơ cáp / miền** (bề rộng sợi, hướng sợi, màu, nhám) so thư viện đã biết → MATCH / NEAR / OOD / COLD_START; chỉ chỉnh ngưỡng / cờ, không tắt nguồn.
3. **Mọi nguồn candidate cùng chạy**: RF-DETR 1 lớp (lưới vét) + pixel lệch nền + **GPT Discovery** (cold start luôn; Stage 1 chỉ OOD / audit) → **Candidate Store** (id, nguồn, lineage, **không xoá**).
4. **Đo đặc tính** trong từng box, chuẩn hoá theo sợi → Feature Card; mỗi đặc tính có trạng thái (mặc định DESCRIPTIVE_ONLY; chỉ VALIDATED mới được thành phiếu).
5. **Cổng VLM** (GPT nay, đổi model được): tên lớp khoá theo cây lớp; 1 request / ảnh; log + ngân sách USD.
6. **Decision Policy** gộp GPT · bộ gọi lớp (logistic trên DINOv2 đóng băng + đặc tính) · đặc tính VALIDATED → trạng thái PREFILL / REVIEW / CONFLICT_REVIEW / UNCERTAIN_REVIEW / NO_OPINION. **Mức tự động theo lớp**: L1 REVIEW · L2 PREFILL · L3 tự chấp nhận — hiện **mọi lớp L1**.
7. **Người xác nhận** (log thao tác + giây). Nhãn này = dữ liệu phát triển, **không phải Gold**.
8. **Good enough = 2 cổng**: chất lượng trên **Gold độc lập** + công người trên **tập đo công**; chưa có Gold → **NOT EVALUABLE**. Gold vẽ ở bước chấm, có trợ giúp không rò: G1 thước đo (người khoanh, máy đo), G2 hai lượt (tự vẽ → khoá → gợi ý chỉ bổ sung, gắn cờ), G3 gợi ý từ nguồn ngoài hệ đang chấm.
9. Stage 2 (duyệt riêng): kiểm nhãn bằng đặc tả → train RF 1 lớp + bộ gọi lớp trên nhãn người đã xác nhận; chọn model trên Validation Stage 2; Gold chỉ đánh giá cuối → **bàn giao khách**.
10. **Ô RAG** (lấy 3 ví dụ đã xác nhận giống nhất đưa vào prompt) — **chưa bật**, chờ thử nghiệm.
**Chuẩn = cây lớp AutoLine** (8 lớp lỗi: LONG_SCRATCH · ABRASION · CRUSHED · BENT · SPACED · BROKEN · WELDED · DEPOSIT + OTHER gom ngoài-lỗi; tăng / giảm theo khách) **+ bảng đặc tả có đo** (REF-018 V3: định nghĩa · quy chuẩn vẽ · máy đo · quyền dùng).

**d. Đang vận hành thật (V0) = "nháp B"** (QĐ 311): RF-DETR 1 lớp (khởi tạo Hydro, train trên pilot 23 ảnh) + NMS IoU 0,5 + 7 box hiện trước, box còn lại lưu "xem thêm" (không xoá); GPT tắt; không gọi lớp. Đã bỏ hết luật xoá gây mất vết (gate cả ảnh, gộp vết dài, top-7 xoá).

**e. Số liệu chính (V0).**
| Mục | Số | Nguồn |
|---|---|---|
| Nháp B so nháp cũ | recall pilot 0,42 → **0,53** · Q4 0,38 → **0,52**; 0 ảnh bỏ trắng; thao tác / ảnh 3,4 → **6,0** | EXP-119 |
| Vết mất theo luật (nháp cũ) | top-7 57–64 % · gate 13–28 % · gộp dài 10–14 % · NMS / dải cáp **0 vết** | EXP-102 |
| RF giữ mọi box | R 0,95, ~100 box / ảnh | EXP-119 |
| GPT tìm vùng (E1) | R 0,10–0,26; vết < 20 px gần như không thấy | EXP-019 |
| GPT gọi tên lớp | trùng Andy 54 % (pilot T11), crushed 0 / 33 | phiên 49 |
| Bộ gọi lớp DINOv2 + đặc tính (logistic) | macro-F1 bỏ-1-video **0,68**, accuracy 0,74 trên 345 box (scratch / abrasion / deposit); kNN 0,59 | EXP-118 |
| Đặc tả REF-018 V3 | 70 dòng: 21 MEASURED · **0 VALIDATED** · 17 dòng được gắn cờ · 0 dòng được loại box | V2 |
| Scratch Hydro góc trục vết so sợi | **140 / 140 vết lệch > 10°** (p50 16,3°), AUC 0,97; trên LineVue phép đo góc **chưa tin cậy** | EXP-096 / V2 |
| RAG ảnh qua GPT (nhóm khác, Hydro, TOP_K = 1) | F1@0,3 0,52 → 0,50; precision 0,530 → 0,586; báo nhầm khung lành 0,071 → 0; recall 0,512 → 0,443 | CONS-065 |
| RAG đặc tả nội bộ (bảng + DINOv2-kNN xếp hạng) | KHÔNG ĐẠT, recall không đổi (0,421) | EXP-106 |

**f. Kế hoạch (RPT-046 v1.6 + TASK v0.2, 43 task).** V1 cây lớp ✅ · V2 sổ đặc tả ✅ (v1.2) · V3 kiểm kê + chia tập ✅ (v1.1, chỉ tự rà) · **V4 quy chuẩn vẽ box (EXP-113) README APPROVED, chưa làm Bước 0** · V5–V19 chưa. FID cần viết: 000 v1.0 (2 cổng) · 002 v0.7 (vai trò data) · 022 (trang vẽ + log công + G1–G3) · 023 (Candidate Store) · 024 (máy đo đặc tính) · 025 (hồ sơ cáp) · 026 cổng VLM (**v0.3 DRAFT**) · 027 (sinh nhãn) · 028 (pixel candidate) · 029 (bàn giao). EXP chờ duyệt: 121 (Qwen gọi lớp) · 122 (gán hồ sơ nền) · **123 (RAG vết dài mảnh)** · mới cần viết: 124 đối chứng train lại · 133 GPT Discovery D0 / D1 / D2 · 134 cổng VLM A/B.

### 1.3 Vấn đề
1. **Định nghĩa scratch:** đặc tả đang ghi scratch "chạy **dọc** hướng sợi", nhưng số đo Hydro cho 100 % vết lệch > 10°. Thẻ mẫu, prompt GPT, luật đặc tả đều phụ thuộc định nghĩa này.
2. **Xung đột trong sổ đặc tả (Phần D):** có hành động "loại box — người không thấy" khi đặc tính đạt OPERATIONAL_VALIDATED, trái quy tắc kiến trúc "không xoá candidate" (QĐ 311 / 319) và "máy không tự loại box theo hồ sơ" (QĐ 316).
3. **Vai trò dữ liệu chưa khớp kiến trúc:** kiến trúc cần DEV · CALIBRATION · tập đo công · Gold; chia tập hiện có phát triển / nghiệm thu `_09` / test `_14` / E3 so sánh. Không còn video nào "chưa ai xem" (chủ dự án đã xếp 225 / 226 ảnh `_14` vào nhóm "bóng"). Tập đo công và CALIBRATION lấy từ đâu khi chỉ có 17 video?
4. **Thứ tự việc:** nhiều việc 0 USD làm song song được (code cổng VLM, Candidate Store, 2 cổng good enough, trang vẽ), nhưng chủ dự án chỉ một người; V4 (quy chuẩn vẽ) phụ thuộc quyết định scratch. Nháp B hiện tăng công (6,0 thao tác / ảnh) dù tăng recall.
5. **Gold độc lập:** người vẽ mù sót ~30 % vết máy thấy (EXP-045) — G1–G3 có đủ để Gold vừa đúng vừa không rò?

### 1.4 Hướng chúng tôi đề xuất (Claude, V3)
- Scratch: **bỏ điều kiện "dọc"**, định nghĩa theo bề rộng (Hydro S1) + hình dạng dài; góc lệch sợi là **thuộc tính** đo được, không phải điều kiện lớp — chờ chủ dự án quyết.
- Phần D: đổi "loại box" thành **"ẩn khỏi tầng hiện trước, vẫn lưu, chủ dự án duyệt từng đặc tính"**.
- Vai trò data: `_14` = Gold nghiệm thu (vẽ theo V4 + G1–G3); `_09` sạch = **tập đo công** (người đo khác hoặc Kinectrics); CALIBRATION = 2–3 video phát triển giữ riêng theo cáp; xin khách **video mới** cho Gold v2.
- Thứ tự: (1) quyết 3 điểm trên → (2) song song 0 USD: code cổng VLM (chưa gọi GPT) · Candidate Store · FID 2 cổng · trang vẽ G1–G3 → (3) V4 Bước 0 → (4) EXP-123 RAG (local) → (5) GPT Discovery / A/B (có USD).

### 1.5 Kế hoạch thử nghiệm (đã lên, chưa chạy)
| EXP | Hỏi gì | Tiêu chí ghi trước | Tiền |
|---|---|---|---|
| EXP-113 (V4) | 2 lượt vẽ cùng người cách ≥ 48 giờ có nhất quán theo quy chuẩn không | instance ≥ 85 % · kappa lớp ≥ 0,70 · median IoU ≥ 0,70 (mốc nội bộ) | 0 |
| EXP-123 | RAG 3 ví dụ (video khác) có giúp gọi lớp vết **dài mảnh** (33 box trong 223, 11 video) | macro-F1 ≥ chỉ-card + 0,10 trên nhóm dài mảnh, recall scratch không giảm, nhóm khác không tụt > 0,02 | 0 (Qwen local) → USD nếu GPT |
| EXP-133 | GPT Discovery D0 (chỉ ảnh) / D1 (+ hồ sơ sợi, ô phóng) / D2 (+ box RF, tìm vết còn thiếu) | tăng recall + số vết người phải vẽ thêm giảm | USD (ước trước) |
| EXP-134 | cổng VLM A (ảnh sạch) ↔ B (+ Feature Card) | đúng lớp + nhầm cặp khó | USD |
| EXP-112 (V14) | A/B công người: nháp B ↔ nháp B + tầng đặc tính / gọi lớp | giây / ảnh giảm mà không tăng bỏ sót | 0 / USD |

### 1.6 Câu hỏi
- **Q1** Định nghĩa scratch: bỏ "dọc sợi" và coi góc lệch là thuộc tính — đúng hay sai? Nếu giữ một điều kiện hướng, nên là gì?
- **Q2** Phần D "loại box": đề xuất "ẩn, vẫn lưu, duyệt từng đặc tính" có đủ an toàn không? Điều kiện bằng chứng tối thiểu để được ẩn?
- **Q3** Với 17 video và không còn video "chưa ai xem": phân vai DEV / CALIBRATION / tập đo công / Gold thế nào là hợp lý nhất? `_14` (đã được xếp nhóm "bóng") còn dùng làm Gold được không?
- **Q4** Thứ tự 43 task (§1.4): chỗ nào sai, việc nào bỏ được để rút ngắn đường tới "good enough" đầu tiên?
- **Q5** G1–G3 cho Gold: thiếu gì? Có rò kiểu nào chúng tôi chưa thấy (vd thước đo dùng cùng đặc tả với hệ đang chấm)?
- **Q6** Nháp B tăng recall nhưng tăng công (3,4 → 6,0 thao tác / ảnh). Nên ưu tiên sửa xếp hạng box (7 box đầu) hay bật gọi lớp (GPT / bộ gọi lớp) trước để giảm công?
- **Q7** EXP-123 RAG vết dài mảnh: thiết kế (K = 3, ví dụ từ video khác, cân lớp, so với bộ gọi lớp hiện hành) có lỗ nào? n = 33 box có đáng chạy không?
- **Q8** GPT Discovery D0 / D1 / D2: nên chạy nhánh nào trước, cỡ mẫu bao nhiêu để ra quyết định với chi phí thấp?
- **Q9** Decision Policy: GPT (cấu hình A) và bộ gọi lớp DINOv2 + đặc tính có đủ độc lập để tính 2 phiếu không? RAG + bộ gọi lớp cùng kho ví dụ thì tính 1 phiếu — đúng chưa?
- **Q10** Rủi ro lớn nhất bạn thấy trong toàn bộ kế hoạch hiện nay là gì (1–3 điểm), và kiểm thế nào?

**Cách trả lời mong muốn:** theo số câu; mỗi ý ghi **P0** (chặn) / **P1** (nên) / **P2** (tuỳ chọn) + **cách kiểm** (đo gì, trên tập nào); tách rõ số đã có và suy đoán; không đề xuất xoá box tự động; không lấy Hydro làm chuẩn lớp; ưu tiên làm được với 1 người + GPU 6 GB, GPT nêu ước USD.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-15 | Tạo (Andy Tin #1703) |
