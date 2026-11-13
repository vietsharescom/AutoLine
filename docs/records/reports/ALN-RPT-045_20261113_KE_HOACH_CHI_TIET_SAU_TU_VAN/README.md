# ALN-RPT-045 — Kế hoạch chi tiết thực hiện sau tư vấn CONS-065: thứ tự trước–sau · FID · thử nghiệm · dữ liệu · model / thuật toán · thời gian
ID: ALN-RPT-045 | Version: v0.1 | Status: DRAFT — chờ Andy duyệt (chưa phải QĐ; mỗi việc vẫn cần README / FID APPROVED trước khi chạy — QĐ 109) | Date: 2026-11-13
Truy vết: SRS-S1-004 · SRS-CS-004 · SRS-DATA-001 / 002 · [CONS-065 REPORT v0.8 §0A](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md) (hướng cuối cùng W1–W10) · [ALN-RPT-044](../ALN-RPT-044_20261113_TONG_KET_SAU_B3/README.md) · [ALN-RPT-043](../ALN-RPT-043_20261112_KE_HOACH_TONG_THE_PHIEN39/README.md) · [ALN-RPT-042](../ALN-RPT-042_20261112_MEETING_Y_CHINH/README.md) · [ALN-RPT-039](../ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md) · QĐ 89 / 92 / 107 / 109 / 119 / 161 / 164 / 191 / 192 / 201 / 217 / 262 / 265 / 266
Owner: Andy Phan | Author: Claude AutoLine | Backlog: ALN-291 (kế hoạch) · ALN-289 (hướng) · ALN-268 · ALN-030 · ALN-282 · ALN-290
Yêu cầu: Andy phiên 43, Tin #1289 *"lập tôi kế hoạch chi tiết làm việc trước sau. list các fid có cột nội dung làm gì, tên, thời gian bao lâu, nguồn, model gì thuật toán nào. phần nào cần thử nghiệm chạy thử. nguồn data và phương pháp thế nào ghi rất rõ càng chi tiết càng dễ thực hiện. review lại toàn bộ trước khi phát hành. ví dụ rag, gabor, elongated, precision cải thiện accuracy, đặc tính kỹ thuật"*

## 0. Đọc nhanh (1 phút)
- **Mục tiêu:** giảm công người gán nhãn LineVue (QĐ 107 / 119). Đường cơ sở hiện tại = **B3** (Q4: P 0,27 · R 0,38 · F1 0,32 @IoU 0,3; 2,59 thao tác / ảnh; vẽ tay 1,83).
- **Hướng (3 / 3 tư vấn đồng thuận, CONS-065 §0A):** "**B3 + sửa theo bằng chứng**" — truy vết vết mất → thước LineVue 2 nhánh → sửa luật + vùng dày đặc + nối mảnh (Gabor) → lọc rác / gọi lớp sau RF (bảng đặc tính + DINOv2-kNN = RAG đặc tả nội bộ) → người duyệt.
- **4 giai đoạn:** **G0** đo cho đúng (W1 · W2 · W3 · W4) → **G1** sửa phần mất vết + vùng (W5 · W6 · W7) → **G2** lọc rác + định nghĩa + gọi lớp (W8 · W9) → **G3** bảng đặc tính v3 + đóng gói (W10).
- **6 FID mới** (FID-016 … FID-021) + sửa **FID-000 / FID-009**; **8 thử nghiệm** (EXP-102 … EXP-107 mới + EXP-047, EXP-101 có sẵn) + nghiệm thu **EXP-080**.
- **Nguyên tắc:** 0 USD, chỉ máy Andy (QĐ 201) · không gọi GPT · gold không train · không dùng nhãn / số LineVue v1.5 (QĐ 92) · không giao CVAT cho Andy (QĐ 192) · mỗi thử nghiệm README APPROVED trước khi chạy (QĐ 109) · báo cáo ngay sau khi chạy.

## 1. Đường cơ sở và cổng chỉ số (đo lại được, không phải dự báo)
| Chỉ số | Đường cơ sở B3 (Q4, 3 seed) | Ai cải thiện | Cổng tối thiểu để giữ thay đổi |
|---|---|---|---|
| **Proposal recall** (RF có box gần vết) | chưa đo trên B3 (B0: 54 / 55 vết @0,3, EXP-053) | đo ở W1 | — (để biết trần) |
| **Recall box cuối** @0,3 / @0,5 | 0,38 / 0,20 | W5 (luật) · W7 (nối mảnh, hình box) | ↑ mà xoá / ảnh không tăng > 0,2 |
| **Precision** @0,3 / @0,5 | 0,27 / 0,14 | W8 (định nghĩa) · W9 (lọc rác) · W6 (vùng dày đặc) | ↑ mà số vết thật bị loại nhầm ≤ 2 % |
| **F1** @0,3 / @0,5 | 0,32 / 0,17 | tổng hợp | ↑ so B3 trên cùng thước |
| **Thao tác / ảnh** (chỉnh · xoá · vẽ) | 2,59 (0,41 · 1,44 · 0,73) | mọi W | ↓; mục tiêu < 1,83 (vẽ tay) |
| **Thời gian / ảnh** | chưa đo (thử 10 ảnh: 1,97 phút / ảnh, RPT-042) | W2 đo | so vẽ tay cùng lô |
| **Gọi lớp đúng** (accuracy / P / R theo lớp, mức L1) | LineVue chưa đo; Hydro scratch P 0,61 · R + báo 0,65 (EXP-097) | W9 · W10 | mỗi lớp P ≥ 0,60 · R ≥ 0,60 (QĐ 265) |
| **Mask nháp** (lớp mảng) | Hydro IoU 0,47–0,59 (EXP-099) | đã ĐẠT L1 (QĐ 266) | — |
| **Góc trục scratch** (% vết lệch sợi > 10°) | LineVue 30 box: pixel 69 % · SAM 50 % · M2F 48 % (EXP-100) | W7 | ≥ 80 % |
Mọi số mới báo **cả 3 loại Recall** (proposal · box cuối · sau người sửa), **cả @0,3 và @0,5**, và so **cả 4/11 · B3 · vẽ tay** (CONS-065 checklist).

## 2. Thứ tự trước – sau
```
G0  ĐO CHO ĐÚNG ─────────────────────────────────────────────────────────────
    W1 EXP-102 truy vết mất vết B3 (FID-016)      ── máy, chạy ngay khi duyệt
    W3 FID-017 trang review v3 (thước 2 nhánh)    ── Claude sửa trang → người review
    W4 QĐ KH-1 → EXP-080 chấm E3 một lần          ── chờ Andy quyết KH-1
    W2 EXP-103 đo thời gian thao tác (FID-009 log) ── khi có lô Stage 1 + người gán
G1  SỬA PHẦN MẤT VẾT + HÌNH BOX ─────────────────────────────────────────────
    W5 EXP-104 sửa luật giữ / bỏ (theo W1 + nhãn W3)
    W7 EXP-101 Gabor + nối mảnh (FID-019)          ── chạy được song song từ G0 nếu Andy duyệt
    W6 EXP-105 vùng dày đặc = ROI review (FID-018) ── cần QĐ + 40 ảnh đánh dấu
G2  LỌC RÁC + ĐỊNH NGHĨA + GỌI LỚP ─────────────────────────────────────────
    W8 EXP-047 v0.9 định nghĩa "là lỗi" (ảnh neo)
    W9 EXP-106 RAG đặc tả nội bộ (FID-020)          ── cần kho dương / âm từ W3
G3  ĐÓNG GÓI ──────────────────────────────────────────────────────────────────
    W10 FID-021 bảng đặc tính v3
    EXP-107 chạy toàn pipeline đã sửa trên LÔ STAGE 1 MỚI (không dùng lại E3 — đã chấm ở W4)
```
**Phụ thuộc cứng:** W5 cần W1 + W3 · W9 cần W3 · W8 cần ảnh neo Andy chốt + âm có nhãn W3 · W6 cần QĐ sửa cách chấm + 40 ảnh đánh dấu · W4 cần QĐ KH-1. **Chạy ngay được (chỉ cần duyệt README):** W1, W7.

## 3. Danh sách FID (tính năng code) — cũ dùng lại + mới đề xuất
Số FID mới lấy từ 016 (FID-004 / 008 / 010 / 011 / 012 / 015 đã giữ tên trong `pipeline_map.yaml`).
| FID | Tên | Nội dung làm gì | Thuật toán / model | Dữ liệu | Đầu ra / nghiệm thu | Thời gian ước (Claude) | Nguồn ý | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| **FID-000** (sửa v0.x) | Thước đo — thêm **3 loại Recall** + chấm **`review_region`** | thêm proposal recall · final recall · human-assisted recall; vùng `review_region` không tính TP / FP / FN; báo tỉ lệ `bat_dinh` riêng | ghép 1–1 Hungarian (đã có) · IoU 0,3 / 0,5 · ghép tâm | đáp án pilot / Q4 / E3 | test mới cho 3 loại Recall + region | 0,5 phiên | GPT dòng 34–39 · 135–151 · 347 | APPROVED → cần bản sửa + Andy duyệt |
| **FID-009** (dùng lại) | Stage 1 CVAT — log thao tác + thời gian | đã ghi giữ / kéo sửa / xoá / vẽ + thời gian (thử 10 ảnh: 1,97 phút / ảnh, log ↔ CVAT −5,7 %) | — | lô Stage 1 | dùng cho W2 | 0 (có sẵn); kiểm log có ghi `bat_dinh` + xác nhận | RPT-042 §2 | APPROVED |
| **FID-016** (mới) | **Truy vết theo vết qua từng bước pipeline** | chạy lại B3 từ dự đoán RF thô đã lưu, giữ **mọi bước trung gian** (thô → ngưỡng → NMS → top-7 → dải cáp → nối mảnh → cuối); với mỗi vết GT ghi **bước đầu tiên** không còn box ghép được | ghép 1–1 Hungarian từng bước · IoU 0,3 / 0,5 / tâm · khoá sha cấu hình | dự đoán RF đã lưu: pilot 23 ảnh / 76 vết (OOF 2 seed) · Q4 30 ảnh / 55 vết (3 seed) | bảng theo vết + biểu đồ thác nước + test | 1 phiên | GPT việc 1 | **mới — viết FID** |
| **FID-017** (mới) | **Trang review v3 — thước LineVue 2 nhánh** | sửa `trang_review_lv.py` (ALN-282): (A) chọn **300–500 box** phân tầng, lưu **xác suất chọn π**; nhãn: lỗi + lớp / không lỗi + **lý do** (bụi · mốc · bóng · loá · mép cáp · khe sợi · phụ kiện · nền khác) / `bat_dinh`; (B) **30–50 đoạn dải cáp ngẫu nhiên** (không phụ thuộc RF): người đánh dấu mọi vết + vùng dễ nhầm; xuất JSON | lấy mẫu phân tầng (điểm RF 3 tầng × cáp × video × vị trí giữa / mép), ước lượng **Horvitz–Thompson** | 10.249 box RF / 1.408 ảnh LineVue (Andy1011, ngoài git); đoạn dải cáp từ mask SAM 3 có sẵn | `review_v3_ket_qua.json` · kho dương · **kho âm khó** · tập FN độc lập RF; kiểm trang phủ ảnh pilot / Q4 hay không | 1 phiên sửa trang; **người review 2–4 giờ** (ước) | GPT Q10 · Grok Q10 | **mới — viết FID** |
| **FID-018** (mới) | **ROI review vùng dày đặc** | gom box máy trong vùng dày đặc thành **1 ROI** cho người xem (giao diện) nhưng **giữ box vết riêng** cho thước; ROI có danh sách lớp nghi | luật K vết sát nhau (khe < X sợi) · bao lồi / box bao · không tính TP / FP / FN | 40 ảnh cắt vùng dày đặc (EXP-072) + B3 | luật ROI + xuất CVAT + chấm theo FID-000 sửa | 1 phiên | GPT Q4 · Grok Q4 · Copilot Q4 | **mới — cần QĐ sửa cách chấm REF-016 V8** |
| **FID-019** (mới) | **Bộ lọc hướng scratch + nối mảnh** | ước hướng sợi cục bộ → lọc đường mảnh lệch sợi (Gabor thực kéo dài / log-Gabor / Hessian) → NMS vuông góc + ngưỡng trễ → skeleton → nối theo hướng → box ôm vết + góc trục + 3 trạng thái | structure tensor · `cv2.getGaborKernel` (theta = φ + 90°) · log-Gabor FFT tự dựng · Frangi tự viết · NMS · hysteresis · skeleton (OpenCV) | Hydro mask 142 + âm · LineVue 30 + 171 box | module `src/autoline/loc_huong.py` + test ảnh tổng hợp (góc biết trước) | 1–2 phiên (sau EXP-101 ĐẠT) | Grok · GPT · Copilot Q2 | **mới — chỉ viết khi EXP-101 ≥ MỘT PHẦN** |
| **FID-020** (mới) | **RAG đặc tả nội bộ** (bảng + DINOv2-kNN) | box → đo đặc trưng trên vùng vết → tra BANG_CHINH (lớp × cáp: đạt / không / sát / thiếu dữ liệu) → DINOv2-kNN với kho dương / kho âm khó / unknown → **giữ + gợi lớp / loại / báo người** + lý do; **cờ ngoài phân phối** | DINOv2-small CLS (`models/dinov2_small`, crop box +25 %, 224 px, chuẩn hoá ImageNet — như EXP-048) · kNN cos K ∈ {1, 3, 5, 10}, trọng số 1 / khoảng cách · logistic / Random Forest (sklearn 1.9) | kho từ FID-017; số đo FID-019 / bảng | module + kho có phiên bản + test chống rò (kho ≠ video kiểm) | 2 phiên | GPT Q14 d · Grok Q14 d · Copilot Q14 | **mới — sau W3** |
| **FID-021** (mới) | **Bảng đặc tính v3** | luật quyết định sang **code có version**; Excel chỉ giữ dữ liệu; thêm cột 8 nhóm (định nghĩa · đo lường · nền · phân phối · bằng chứng · hiệu chỉnh · quyết định · truy xuất); trạng thái 4 mức (đủ · sơ bộ · chỉ mô tả · chưa đủ — báo người); ghi rõ vùng đo (box người / mask / box RF / ROI) | — | REF-018 V2 (64 dòng / 9 lớp) | BANG_CHINH v3 + `tieu_chuan.py` đọc v3 + test | 1–2 phiên | GPT Q11 · Grok Q11 · Copilot Q11 | **mới — sửa QĐ 262 (cần QĐ)** |
| FID-002 (dùng lại) | Gold LineVue E3 + Q4 | E3 20 ảnh / 60 vết (sha `7c8fbdf640b8`) chỉ chấm **một lần** ở W4; Q4 chỉ chẩn đoán | — | — | — | — | GPT dòng 40–44 | APPROVED |
| FID-014 (dùng lại) | Class card | ảnh neo 4 nhóm cho W8 gắn vào class card | — | — | — | — | GPT Q5 | DONE → bổ sung ảnh neo |

## 4. Danh sách thử nghiệm phải chạy (README riêng, Andy duyệt trước)
| EXP | W | Câu hỏi | Phương pháp (tóm tắt) | Dữ liệu | Model / thuật toán | Chỉ số + cổng | Thời gian ước | Cần người? |
|---|---|---|---|---|---|---|---|---|
| **EXP-102** | W1 | Vết mất ở bước nào của B3? "96–98 %" có đúng trên B3? | FID-016 trên dự đoán đã lưu; đếm theo vết duy nhất; 3 ngưỡng ghép | pilot 23 ảnh / 76 vết (OOF 2 seed) · Q4 30 / 55 (3 seed) | RF-DETR `p23_hydro1` (dự đoán đã lưu, không chạy lại model) · luật B3 (EXP-092) | proposal recall; % vết mất theo bước; **ứng viên sửa = bước làm mất ≥ 20 % vết** (Claude đặt) | 0,5–1 phiên · CPU < 10 phút | không |
| **EXP-103** | W2 | Vẽ 1 box tốn gấp mấy lần xoá / chỉnh? | lô Stage 1 cố định 10–20 ảnh: người làm trên nháp B3; log FID-009 theo giây từng thao tác; so 1 lượt vẽ tay cùng ảnh khác (cân bằng) | lô Stage 1 kế tiếp (ảnh chưa dùng) | — | d = t(vẽ) / t(xoá); thời gian / ảnh nháp ↔ vẽ tay | người gán 1–2 giờ (ước) | **có** (Kinectrics / nội bộ — không giao Andy) |
| **EXP-080** | W4 | Số chính thức B3 trên gold mù | chấm **một lần** sau khi khoá cấu hình; ghi giới hạn "cùng video train" | E3 20 ảnh / 60 vết | B3 khoá sha | P / R / F1 @0,3 / 0,5 + thao tác / ảnh + 3 loại Recall | 0,5 phiên | không (cần QĐ KH-1) |
| **EXP-104** | W5 | Sửa luật giữ / bỏ có lấy lại Recall mà không thêm rác? | chỉ sửa bước W1 chỉ ra; chọn tham số trên **validation theo video** (pilot + nhãn W3), kiểm Q4 chẩn đoán; không nới top-7 trước khi biết box bị loại là gì | pilot · nhãn W3 · Q4 | B3 · biến thể luật | R box cuối ↑, xoá / ảnh tăng ≤ 0,2 | 1 phiên | không (cần nhãn W3) |
| **EXP-101** v0.2 | W7 | Gabor theo hướng sợi lấy vùng scratch tốt hơn pixel lệch nền? | §3.0 kiểm quy ước góc → 5 nhánh (G tương đối · GA tuyệt đối · LG log-Gabor · G-FFT · Frangi) + đối chứng pixel / SAM; chọn tham số bằng hàm mục tiêu J trên Hydro **bỏ-1-cáp**; LineVue chạy **một lần** | Hydro 142 mask scratch + âm (bent / spaced / sợi lành / giao / loá / kết cấu mạnh / nền) · LineVue 30 box + 171 box | OpenCV Gabor · log-Gabor · Hessian · NMS vuông góc · hysteresis · skeleton | IoU ≥ 0,30 · góc > 10° ≥ 80 % · bent / spaced bật ≤ 15 % · nền ≤ 10 %; % phân mảnh; số vết "RF bỏ sót – Gabor thấy" | 1 phiên · CPU ≤ 30 phút | không |
| **EXP-105** | W6 | ROI vùng dày đặc giảm thao tác mà không làm Recall theo vết giả? | đo K / X trên 40 ảnh đã đánh dấu; áp FID-018 trên B3; chấm theo FID-000 sửa | 40 ảnh cắt (EXP-072) · Q4 / pilot | B3 + FID-018 | thao tác / ảnh trên ảnh dày đặc ↓; R theo vết không giảm | 1 phiên | **có** — Andy đánh dấu 40 ảnh (≈ 20–30 phút, ước) |
| **EXP-047** v0.9 | W8 | Ngưỡng "là lỗi" cho chấm đen / mốc · abrasion nhẹ / loá · scratch nhỏ | ảnh neo 4 nhóm (dương rõ · âm rõ · sát biên · bat_dinh) **Andy chốt trước**; đo dài theo sợi · tương phản · coh · bóng mịn · C*; so **luật đơn giản · logistic · Random Forest**, giữ-1-video | ảnh neo + âm có nhãn W3 · pilot · L01 | sklearn | BA / P / R theo loại; xoá / ảnh ↓ trên phần chấm / mốc mà không mất vết | 1 phiên | **có** — Andy chốt ảnh neo (≈ 30 phút, ước) |
| **EXP-106** | W9 | RAG đặc tả nội bộ có lọc rác / gọi lớp tốt hơn B3 không? | FID-020; so 3 cách: luật bảng · logistic / RF trên 17 chỉ tiêu · DINOv2-kNN (K 1 / 3 / 5 / 10) · kết hợp; **kho và box kiểm khác video**; kho âm khó dev không dùng báo P test | kho từ W3 (300–500 box + đoạn ngẫu nhiên) | DINOv2-small · kNN · sklearn | P ↑ · vết thật bị loại nhầm ≤ 2 % · gọi lớp L1 P / R ≥ 0,60 theo lớp · tỉ lệ báo người | 1–2 phiên · GPU < 5 phút | không (cần nhãn W3) |
| **EXP-107** | G3 | Toàn pipeline đã sửa có giảm thời gian thật trên lô mới? | chạy B3 + W5 + W6 + W7 + W9 trên **lô Stage 1 mới chưa dùng**; người làm; log thời gian | lô Stage 1 mới | toàn bộ | thời gian / ảnh ↔ vẽ tay; 3 loại Recall; P | 1 phiên + người 1–2 giờ | **có** |

## 5. Sổ tay thực hiện — chi tiết từng hạng mục
### 5.1 W1 · EXP-102 · FID-016 — Truy vết mất vết B3
1. Khoá cấu hình B3 (EXP-092, "Hạng 1"): ghi sha `stage1_nhap.yaml` + tham số Hạng 1 (ngưỡng điểm · NMS IoU · top-7 · dải cáp giãn · nối mảnh khe 0,5 sợi).
2. Đọc dự đoán RF thô đã lưu (không chạy lại model) cho pilot (OOF 2 seed) và Q4 (3 seed).
3. Áp từng bước, lưu tập box sau mỗi bước.
4. Với từng vết GT (đơn vị = vết, không phải box): tìm box ghép tốt nhất ở mỗi bước (Hungarian, IoU 0,3 · 0,5 · tâm) → ghi bước đầu tiên mất.
5. Bảng: vết · ảnh · video · lớp người vẽ (nếu có) · bước mất · IoU tốt nhất mỗi bước. Biểu đồ thác nước.
6. Kết luận theo cổng §4; **nếu proposal recall B3 < 85 % (Claude đặt)** → mở lại câu hỏi train / model.

### 5.2 W2 · EXP-103 — Đo thời gian
- Lô cố định 10–20 ảnh chưa dùng; nửa ảnh làm trên nháp B3, nửa vẽ tay (đổi chéo người / thứ tự nếu có 2 người).
- Log FID-009: thời điểm từng thao tác → thời gian mỗi loại (xoá · kéo sửa · vẽ · xác nhận · bat_dinh).
- Kết quả: d = t(vẽ) / t(xoá); nếu **d < 1,2** (Claude đặt) → ưu tiên giảm xoá (W8 / W9) trước W5.

### 5.3 W3 · FID-017 — Thước LineVue 2 nhánh (precision và recall đo được)
- **Nhánh A — mẫu xác suất:** chia 10.249 box thành tầng = điểm RF (thấp / vừa / cao) × cáp (A / B / C) × vị trí (giữa / mép dải). Chọn n_h box mỗi tầng, ghi π_i = n_h / N_h. **Precision ước lượng** theo trọng số nghịch xác suất chọn (ước lượng tỉ số Hájek, họ Horvitz–Thompson): P̂ = Σ (y_i / π_i) / Σ (1 / π_i), y_i = 1 nếu box là lỗi thật; KTC bootstrap **theo video**.
- **Nhánh B — đoạn ngẫu nhiên:** chọn 30–50 đoạn dải cáp (dài ~10 sợi) ngẫu nhiên trên ảnh, **không nhìn RF**; người đánh dấu mọi vết + vùng dễ nhầm → **recall thật** = vết RF có box / vết người thấy trong đoạn.
- Nhãn mỗi box: lỗi (+ lớp) · không lỗi (+ lý do) · `bat_dinh`. Vùng chưa xem **không** coi là âm.
- Cỡ mẫu: ±0,1 quanh P 0,5 cần ≈ 96 box **độc lập** (GPT, Claude kiểm lại); box cùng video không độc lập → 300–500 box.
- Đầu ra cho W5 (validation), W8 (âm có nhãn), W9 (kho dương / âm).

### 5.4 W4 · EXP-080 — Nghiệm thu E3 một lần
- Điều kiện: Andy QĐ KH-1 (ALN-268) · cấu hình khoá sha · README EXP-080 cập nhật cho B3.
- Một lần chấm; không chỉnh sau khi xem. Ghi rõ: E3, Q4, pilot cùng ~15 video train → **không phải bằng chứng tổng quát hoá sang video mới**.

### 5.5 W5 · EXP-104 — Sửa luật giữ / bỏ
- Chỉ đụng bước EXP-102 chỉ ra (vd top-7 / NMS / ngưỡng). Chọn trên pilot + nhãn W3 theo video; Q4 chỉ chẩn đoán.
- Cổng: R box cuối ↑, xoá / ảnh tăng ≤ 0,2 (Claude đặt).

### 5.6 W6 · FID-018 · EXP-105 — Vùng dày đặc
- QĐ trước: `review_region` không tính TP / FP / FN; box vết riêng vẫn là thước.
- Andy đánh dấu 40 ảnh cắt (vùng / vết đơn) → đo khoảng cách gần nhất · số vết · % phủ → chọn K (số vết) và X (khe, theo sợi) trên tập phát triển.

### 5.7 W7 · EXP-101 · FID-019 — Gabor / elongated real Gabor / log-Gabor
| Hạng mục | Chi tiết |
|---|---|
| Hướng sợi | tensor cấu trúc cục bộ (Sobel → Gauss σ ≈ 1,5 px), cửa sổ ~2 sợi |
| **Elongated real Gabor** | `cv2.getGaborKernel(ksize = 6σ, sigma = 0,56 λ, theta = φ + 90°, lambd = λ, gamma ∈ {0,3 · 0,5 · 0,7}, psi = 0)`; φ = φ_sợi ± {10 … 40°}; λ ∈ {0,2 · 0,35 · 0,5 · 0,75} × w; **không dùng λ ≥ w** (trùng chu kỳ sợi); |đáp ứng| cho 2 cực tính; thêm cặp vuông pha (psi = π / 2) → năng lượng |
| **log-Gabor** | dựng trong miền tần số: G(f, θ) = exp(−(ln(f / f₀))² / (2 ln(σ_f / f₀)²)) · exp(−(θ − θ₀)² / (2 σ_θ²)); f₀ = 1 / λ; σ_f / f₀ ∈ {0,55 · 0,65}; σ_θ ≈ 10–15° |
| Frangi (đối chứng) | Hessian đa tỉ lệ σ ∈ {0,05 · 0,1 · 0,2} × w, vesselness; giữ hướng lệch sợi |
| Trừ vân sợi | α · R_sợi (α ∈ {0, 0,5, 1}); nhánh G-FFT notch chu kỳ 1 / w (chỉ đối chứng) |
| Hậu xử lý | NMS **vuông góc** với đường vết · hysteresis (cao p95 / thấp p85 nền cùng video) · skeleton · nối theo tiếp tuyến (|Δθ| ≤ 10°, khe ≤ 0,5 sợi — QĐ 164) · bỏ mảnh < 0,05 sợi² |
| Chọn tham số | lưới; hàm J = 1 · tách + 1 · recall vết − 1 · bật nhầm sợi lành / bent / spaced − 0,5 · bất ổn giữa cáp; Hydro bỏ-1-cáp; **PSO chỉ khi lưới đạt MỘT PHẦN, không trên E3** |
| Đầu ra | vùng vết · góc trục · chiều dài · box ôm vết · trạng thái (scratch / nền / chưa chắc) |
| Hiệu quả kỳ vọng (định tính) | nhắm **vết dài vỡ mảnh** (Q4: vỡ mảnh dài = 31 % thao tác; 62 % vết "đúng chỗ, sai hình" do vỡ mảnh) và **IoU 0,5**; **không** giải box rác chấm / mốc, **không** tách crushed / broken |

### 5.8 W8 · EXP-047 v0.9 — Định nghĩa "là lỗi"
- Andy chốt ảnh neo trước (mỗi loại: 5–10 dương rõ · 5–10 âm rõ · sát biên · bat_dinh).
- Đặc trưng: dài theo sợi · tương phản (nền − vết) / nền · coh · bóng mịn · C* · diện tích theo sợi².
- So 3 mô hình (luật dài × tương phản · logistic `class_weight=balanced` · Random Forest 100 cây), giữ-1-video; báo BA, P, R theo loại + KTC.
- Ngưỡng **định nghĩa** (cái gì là lỗi) tách khỏi ngưỡng **model** (tự tin đến đâu).

### 5.9 W9 · EXP-106 · FID-020 — RAG đặc tả nội bộ
```
box RF (sau W5 / W7) → crop +25 % → DINOv2-small CLS → kNN (cos) trên kho
                    → số đo vùng vết (FID-019) → tra BANG_CHINH lớp × cáp
→ hợp nhất: giữ + gợi lớp | loại (chỉ khi cả K mẫu gần đều là âm khó và khoảng cách < p50 kho — luật Claude đặt, chọn lại trên dev) | báo người
→ cờ ngoài phân phối: khoảng cách hàng xóm gần nhất > p95 khoảng cách trong kho
```
- Kho: **dương** (vết đạt định nghĩa) · **âm khó** (box xoá có lý do) · **unknown** (bat_dinh — không làm âm). Không lấy âm từ vùng không có box người.
- Lớp chưa định nghĩa / ít mẫu (abrasion, corrosion, bent < 20–25 vết) không vào kho → báo người.
- Chống rò: kho ≠ video kiểm; kho âm khó dùng phát triển không dùng báo P test.

### 5.10 W10 · FID-021 — Bảng đặc tính v3 (đặc tính kỹ thuật)
- Excel = dữ liệu + bằng chứng; code = luật có version; mỗi lần chạy ghi version bảng + extractor + ngưỡng.
- Khảo sát tiếp **chỉ scratch + deposit** theo quy trình 8 bước (chia video trước · gom giữ ID · review 3 trạng thái · lớp–nền và lớp–lớp · review lặp mù · dev / val / test theo video · báo theo vết + video · đạt mới ghi bảng). 7 lớp khác giữ trạng thái "sơ bộ / chỉ mô tả".

## 6. Danh mục dữ liệu
| Bộ | Vị trí | Cỡ | Dùng cho | Hạn chế |
|---|---|---|---|---|
| Pilot T11 | data/raw/linevue (ALN-DS-003) | 23 ảnh / 76 vết (bỏ P17 / P19) | W1 · W5 (dev) · W8 | đã dùng nhiều lần; đáp án thiếu vết (≈ 22 % box bị xoá là vết thật, EXP-045) |
| Q4 | như trên | 30 ảnh / 55 vết | W1 · chẩn đoán | đã xem nhiều lần → **chỉ chẩn đoán** (GPT) |
| E3 (gold mù) | FID-002, sha `7c8fbdf640b8` | 20 ảnh / 60 vết | **W4 một lần** | cùng ~15 video train; không chỉnh sau khi xem |
| L01 (lô Stage 1 đầu) | CVAT task 54 | 10 ảnh | W8 (dev) | — |
| LineVue không trùng + RF nháp | Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM (ngoài git) | 1.408 ảnh · 10.249 box RF | W3 · W9 | chưa có nhãn; ngoài git |
| Scratch LineVue người vẽ | EXP-098 | 171 box (210 / 218 đo được, 55 ảnh) | W7 | chỉ box, không mask |
| thu_mask_30 | Andy1011/…/01_scratch/LINEVUE/thu_mask_30 | 30 box | W7 (góc) | thước thay thế |
| 40 ảnh cắt vùng dày đặc | EXP-072 / RPT-042 | 40 ảnh | W6 | chưa đánh dấu |
| Hydro CableInspect-AD | data/raw/cableinspect_ad (ALN-DS-002) | 4.806 tệp · 12,98 GB; 959 mask 7 lớp + 12.791 cửa sổ nền (EXP-097); 142 mask scratch | W7 (đặt tham số) · W10 | khác nguồn LineVue (EXP-095); licence CC BY-NC-SA (ALN-140 chưa rà) |
| ⛔ Không dùng | nhãn / số LineVue v1.5 GT1 / GT2 / GT3 / VALID / train_fit (QĐ 92) · LineVue cũ deposit (QĐ 261) | | | |

## 7. Danh mục model / thuật toán
| Thành phần | Model / thuật toán | Vị trí | Chi phí | Ghi chú |
|---|---|---|---|---|
| Dải cáp | SAM 3 (mask dải) | `models/sam3` | GPU máy | có sẵn |
| Tìm vùng | RF-DETR Small `p23_hydro1` (khởi tạo Hydro + 23 ảnh LineVue) | runs / dự đoán đã lưu | GPU máy | **không train thêm** (CONS-065) |
| Luật B3 | ngưỡng điểm · NMS IoU · top-7 · dải cáp · nối mảnh 0,5 sợi | EXP-092 / `scripts/stage1_lo.py` | CPU | sửa ở W5 |
| Lọc hướng | Gabor thực kéo dài · log-Gabor · Hessian / Frangi · tensor cấu trúc · NMS · hysteresis · skeleton | OpenCV 4 / numpy (không scikit-image) | CPU | W7 |
| Đặc trưng ảnh | DINOv2-small CLS | `models/dinov2_small` | GPU máy | W9 |
| Phân loại nhẹ | kNN cos · logistic · Random Forest | scikit-learn 1.9 | CPU | W8 · W9 |
| Thước | Hungarian 1–1 · IoU 0,3 / 0,5 · tâm · Horvitz–Thompson · bootstrap theo video | FID-000 / FID-016 / FID-017 | CPU | — |
| ⛔ Không dùng vận hành | GPT / API trả tiền (QĐ 201) · RAG ảnh qua GPT · Mask2Former / SAM cho scratch (EXP-099 / 100) · train lại RF-DETR (EXP-049–051 / 063) | | | |

## 8. Lộ trình cải thiện chỉ số — mỗi việc nhắm chỉ số nào
| Việc | Precision | Recall | Accuracy gọi lớp | Thao tác / thời gian | Ghi chú |
|---|---|---|---|---|---|
| W1 | — | **biết trần** (proposal) | — | — | chẩn đoán |
| W3 | **đo được thật** | **đo được thật** | thước gọi lớp | — | thước, không tăng số |
| W5 | ± | **↑** | — | ↓ vẽ thêm | sửa đúng bước mất |
| W6 | ↑ (bớt box dư) | giữ | — | ↓ xoá trên ảnh dày đặc | cần QĐ |
| W7 | ± | ↑ @0,5 (hình box) | scratch ↔ bent / spaced | ↓ (nối mảnh) | không giải rác chấm |
| W8 | **↑** (chấm / mốc) | giữ | định nghĩa rõ | ↓ xoá | cần ảnh neo |
| W9 | **↑** | giữ (chỉ loại khi đủ mạnh) | **↑** | ↓ đổi lớp | cần kho W3 |
| W10 | gián tiếp | — | gián tiếp | — | chuẩn hoá |
Không ước số tăng (chưa có căn cứ đo — GPT V3); cổng giữ thay đổi ở §1 / §4.

## 9. Quy tắc dừng · checklist tự lừa (bắt buộc trong mọi README)
- **Dừng (Claude đặt, chờ duyệt):** W1 proposal recall < 85 % → mở lại câu hỏi model · W2 d < 1,2 → ưu tiên giảm xoá · W7 KHÔNG ĐẠT → giữ pixel lệch nền · W9 loại nhầm > 2 % vết thật → chỉ báo người.
- **Checklist:** chia theo video / vết · khoá thước + ngưỡng trước khi kiểm · không chọn mẫu theo nhãn · đếm vết, không đếm box · lớp–lớp, không chỉ lớp–nền · ghi rõ vùng đo (box / mask / ROI) · báo riêng tỉ lệ bat_dinh · 3 seed ≠ nhiều video · tập đã xem không còn là test · so cả 4/11 · B3 · vẽ tay.

## 10. Phụ thuộc người · rủi ro
| Việc cần người | Ai | Ước |
|---|---|---|
| QĐ KH-1 · QĐ ROI vùng dày đặc · QĐ bảng v3 · duyệt từng README | Andy | — |
| Review trang v3 (300–500 box + 30–50 đoạn) | Andy / người gán (trang web, không CVAT) | 2–4 giờ (ước) |
| Đánh dấu 40 ảnh vùng dày đặc | Andy | 20–30 phút (ước) |
| Chốt ảnh neo 3 loại | Andy | ≈ 30 phút (ước) |
| Lô đo thời gian (W2) · lô cuối (EXP-107) | người gán Kinectrics / nội bộ | 1–2 giờ mỗi lô (ước) |
**Rủi ro:** nhãn W3 chậm → W5 / W8 / W9 chờ (W1, W7 vẫn chạy được) · đáp án thiếu vết làm P thấp giả → W3 nhánh B sửa · Hydro ↔ LineVue khác nguồn → tham số W7 có thể không chuyển (LineVue kiểm 1 lần, báo riêng).

## 11. Review trước phát hành (Claude tự kiểm 13/11)
| Kiểm | Kết quả |
|---|---|
| Mọi số đường cơ sở đối chiếu nguồn | B3 P / R / F1, thao tác (RPT-042 §4) · EXP-053 (REF-013 §8.2) · EXP-097 / 099 / 100 (README §5) · 10.249 / 1.408 (ALN-282) · 171 / 30 box · 142 / 959 mask · E3 sha (RPT-043) — khớp |
| Số đã đính chính không còn dạng sai | "62 % vết" / "đáp án thiếu 22 % vết" — dùng dạng đã sửa (CONS-065 §0A.6) |
| Ngưỡng do Claude đặt ghi rõ | 85 % · 1,2 · 2 % · 20 % · 0,2 · luật loại kNN (p50) — có ghi "Claude đặt" |
| Công thức | tỉ số Hájek (không gọi nhầm là Horvitz–Thompson thuần) · n ≈ 96 (1,96² × 0,25 / 0,1²) |
| Thời gian | ghi "ước", tính theo phiên Claude và giờ người, chưa đo |
| Không trái QĐ | không GPT (201) · không v1.5 (92) · không CVAT cho Andy (192) · gold một lần · README trước khi chạy (109) |
| FID / EXP số mới không trùng | FID-016 … 021 (sau 015 dự kiến) · EXP-102 … 107 (sau 101) |
| Chưa kiểm | trang ALN-282 có phủ ảnh pilot / Q4 không · log FID-009 có ghi bat_dinh không · tên tệp dự đoán RF đã lưu cho W1 (sẽ chỉ rõ trong README EXP-102) |

## 12. Cần Andy quyết
1. Duyệt kế hoạch này (thứ tự G0 → G3)?
2. KH-1: B3 làm nháp Stage 1 (mở W4)?
3. Cho viết **FID-016 + README EXP-102** (W1, máy, 0 USD) ngay?
4. Duyệt README EXP-101 v0.2 (W7) để chạy song song?
5. QĐ vùng dày đặc = `review_region` (W6) và QĐ bảng v3 (W10)?

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-13 | DRAFT theo Andy Tin #1289 — kế hoạch G0 → G3, 6 FID mới + 2 FID sửa, 8 thử nghiệm + nghiệm thu E3, dữ liệu, model / thuật toán, sổ tay từng việc, lộ trình chỉ số, quy tắc dừng, review trước phát hành |
