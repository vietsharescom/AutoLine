# ALN-CONS-065 — Tổng hợp tư vấn phiếu "bảng đặc tính kỹ thuật": GPT · Grok · Copilot — hướng cuối cùng "B3 + sửa theo bằng chứng"
ID: ALN-CONS-065 | Version: v0.8 | Status: DRAFT — Copilot + Grok + GPT xong; chờ Andy quyết (§0A.5) | Date: 2026-11-13
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [phiếu yêu cầu CONS-065 v0.7](ALN-CONS-065_20261113_CONSULTATION_REQUEST_BANG_DAC_TINH_KY_THUAT.md) · [ALN-RPT-044](../reports/ALN-RPT-044_20261113_TONG_KET_SAU_B3/README.md) · [ALN-RPT-043](../reports/ALN-RPT-043_20261112_KE_HOACH_TONG_THE_PHIEN39/README.md) (KH-1…6) · [ALN-RPT-042](../reports/ALN-RPT-042_20261112_MEETING_Y_CHINH/README.md) · [ALN-REF-013 v2.2](../references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md) · EXP-045 / 047 / 048 / 049–051 / 053 / 083 / 095 / 097 / 099 / 100 · QĐ 119 / 191 / 192 / 201 / 259
Nguồn tư vấn: Andy gửi gói `ALN-CONS-065/GUI_AI_MOI.md` (REF-013 + §1) — nguyên văn ở `ALN-CONS-065/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 0A. TỔNG HỢP TOÀN BỘ TƯ VẤN — bảng so sánh · phân tích · HƯỚNG CUỐI CÙNG Claude đề xuất (Andy Tin #1287; **chưa phải QĐ**)
Nguồn: Copilot · Grok (+ tổng quan Gabor) · GPT (+ chuyên sâu Gabor) · kết quả RAG ảnh nhóm Hydro (phiếu §1.2 f). Chi tiết theo dòng: §2a–§2d.

### 0A.1 Bảng so sánh theo chủ đề
| Chủ đề | Copilot | Grok | GPT | Bằng chứng dự án | Claude chốt |
|---|---|---|---|---|---|
| **Thứ tự đầu tư** | sửa pipeline trước, đặc tính sau | KH-1…6 + 7 việc RPT-042 trước | **truy vết mất vết B3 trước**, rồi thước + hard negatives, rồi vùng | sau B3 không chạy lại pipeline; KH-1…6 chưa làm (RPT-044) | **Pipeline trước (3 / 3)**; bước đầu = truy vết B3 (GPT) |
| **"RF thô chạm 96–98 %"** | tiền đề | tiền đề | **chỉ là proposal coverage — kiểm lại** | đo trên **B0** (EXP-053, IoU 0,3: 55 vết → thô 54 → gate + IoMin + top-7 27 → U2 19 → cuối 21); 96–98 % ghi ở RPT-040 §2 | kiểm lại trên B3 (W1) |
| **Vai trò bảng đặc tính** | gọi lớp · lọc rác (ROI cao nhất) · chuẩn định nghĩa | gọi lớp · định nghĩa; **lọc rác yếu** | chuẩn giải thích + "feature contract" + model nhẹ kết hợp | nền gán lỗi 29 % (EXP-097); ngưỡng box chuyên gia áp box máy hỏng (EXP-079 / 081 / 083) | **chuẩn giải thích + gọi lớp sau RF**; lọc rác chỉ khi có kho âm thật |
| **Khách mới (V3)** | chưa hứa | few-shot k 3–5 | ngưỡng riêng nguồn / cáp + hiệu chỉnh few-shot, ảnh phủ điều kiện khác nhau | 0 / 8 chéo nguồn (EXP-095); bỏ-1-cáp P 0,25 | giữ làm nghiên cứu (ALN-277), không hứa |
| **Box rác (precision)** | hard negatives → verifier → bảng | hậu xử lý sau RF trước; train lại kém hiệu quả | lọc **học từ box máy đã review**, giữ / loại / báo người | train lại có âm khó không thắng (EXP-049–051); rác chính = chấm / mảng chưa định nghĩa (≈ 1 xoá / ảnh — đo trên **B0**, EXP-078); bụi / bẩn / mốc = 43 % rác thật (EXP-045) | lọc sau RF từ kho âm có nhãn (W9) + định nghĩa (W8) |
| **Ngưỡng "là lỗi"** | logistic 5 đặc trưng | luật đơn giản | **định nghĩa + ảnh neo trước**, so luật · logistic · RF | QĐ 217 "thấy rõ" = tương phản ≥ 0,30 (tấm kiểm 35 ô, Andy xác nhận 5 ô lệch) — đúng kiểu ảnh neo | ảnh neo Andy chốt → so 3 mô hình (W8) |
| **Vùng dày đặc** | box vùng + đa nhãn | box vùng + đa nhãn, iscrowd | **ROI review riêng, không tính như defect box** | REF-016 V8 đang chấm kiểu iscrowd | theo GPT — cần QĐ (W6) |
| **Thước LineVue** | ≥ 30 vết độc lập / lớp | 40–60 box / lớp, phân tầng | **2 nhánh: mẫu xác suất có trọng số + audit vùng ngẫu nhiên tìm FN**; 300–500 box | trang ALN-282: 10.249 box RF / 1.408 ảnh, chỉ box RF → không đo được Recall | theo GPT (W3) |
| **Recall** | — | — | **3 loại**: proposal · box cuối · sau người sửa | dự án dùng "tự nhận + báo" lẫn lộn | báo cả 3 |
| **Scratch mảnh** | Frangi + skeleton + nối mảnh | Gabor / ridge + **trừ vân FFT** | Gabor / ridge / Hessian, **FFT chỉ đối chứng**, góc là đặc trưng | SAM 3 scratch IoU 0,22 (Hydro, EXP-099) · góc > 10° trên 30 box LineVue: SAM 50 % · Mask2Former 48 % · pixel 69 % (EXP-100) · Hydro chuyên gia 93 % | EXP-101 v0.2 (W7) |
| **Gabor chi tiết** | — | log-Gabor · γ 0,3–0,7 · PSO / GA · NMS + hysteresis | **ước hướng sợi cục bộ** (ưu tiên cao nhất) · quy ước góc OpenCV · hàm mục tiêu nhiều thành phần · NMS **vuông góc** · PSO sau lưới · λ 1–4 w | đã kiểm 13/11: OpenCV theta = pháp tuyến, γ < 1 kéo dài dọc vân; vết ≈ 0,4 sợi (mask 8,3 sợi² ÷ dài 21 sợi) | theo GPT, **trừ λ ≥ w** (trùng chu kỳ sợi) |
| **RAG ảnh qua GPT** | không | chưa đủ tin; kiểm rò theo vết | chưa đủ tin; **thiết kế kiểm rò 8 bước** | nhóm Hydro (L4): không RAG F1@0,3 0,52 · @0,5 0,41 ↔ RAG tốt nhất 0,50 · 0,33; P@0,3 0,530 → 0,586, R@0,3 0,512 → 0,443 | **không dùng vận hành** (QĐ 201) |
| **RAG đặc tả** | chọn: RF → đo → tra chuẩn → luật → lớp | chọn khi có vùng đo; kho rác + cửa sổ nền, K 3–5 | đồng ý một phần (không cứu Recall); kho 3 nhóm, không âm giả, K 5 + ngoài phân phối | DINOv2-kNN gọi lớp 0,70 trên 2.452 vùng Hydro (bảng kết quả BỘ FINAL; REF-013: 0,687); LineVue 0,27–0,51 ≈ đối chứng hình học; chưa dùng lọc rác | **bảng + DINOv2-kNN nội bộ** (W9) |
| **Đo thời gian** | KPI xoá / ảnh 1,44 → 0,70 | đo sớm xoá / vẽ / chỉnh | đo sớm, nội bộ được; nháp 3,091 ↔ vẽ tay 3,111 | B3 Q4: 2,59 thao tác / ảnh (chỉnh 0,41 · xoá 1,44 · vẽ 0,73) ↔ vẽ tay 1,83; hoà vốn d ≈ 1,7 chưa đo; thử 10 ảnh CVAT 1,97 phút / ảnh | làm sớm (W2) |
| **Tự lừa** | — | 5 điểm | **10 điểm + bat_dinh** | đã mắc ≥ 3 (EXP-096 một lớp · QĐ 265 / 266 sửa sau · kết luận trên box loãng) | checklist bắt buộc trong README |
| **Chưa nên** | — | — | train RF thêm · khảo sát 9 lớp · bảng lọc trước Recall · RAG GPT · số box làm mục tiêu | EXP-049–051 / 063 train lại không thắng `p23` (Q4 4,71–4,89 ↔ 4,19 thao tác, thước cũ) | nhận cả 5 |
| **Chất lượng tư vấn** | 13 / 14, thiếu rủi ro / cách kiểm | 14 / 14, số ước không căn cứ | 14 / 14 + chưa nên + đang sai + thiếu gì; ước V3 trung thực | — | GPT > Grok > Copilot |

### 0A.2 Phân tích — vì sao hướng cuối cùng là "sửa pipeline B3 theo bằng chứng"
1. **Mục đích dự án = giảm công người** (QĐ 107 / 119). Sau B3 chưa có cải tiến pipeline nào được đo; B3 trên Q4: P 0,27 · R 0,38 · F1 0,32 @0,3 (0,14 · 0,20 · 0,17 @0,5) · 2,59 thao tác / ảnh > vẽ tay 1,83; tính theo thời gian giả định (vẽ = 1,7 × xoá, chỉnh = xoá) thì gần hoà (3,091 ↔ 3,111).
2. **Vết mất ở bước giữ / bỏ box, không ở bước thấy** (nếu "96–98 %" đúng) → bảng đặc tính / RAG / Gabor **không cứu được vết đã bị luật bỏ**. Phải truy vết trước để biết sửa luật nào.
3. **Precision vướng ở định nghĩa + thước**: rác chính là chấm / mảng chưa có định nghĩa; thước thiếu vết thật và chỉ gồm box RF → mọi bộ lọc học trên thước này đều lệch.
4. **Bảng đặc tính có giá trị nhưng đúng vị trí là sau RF**: đặc tính riêng nguồn, cần vùng đo đúng hình vết, lọc nền yếu.
5. **3 nguồn độc lập đồng thuận** thứ tự này; khác nhau chỉ ở chi tiết, và chi tiết của GPT có bằng chứng tốt nhất.

### 0A.3 HƯỚNG CUỐI CÙNG Claude đề xuất
> **"B3 + sửa theo bằng chứng":** giữ RF-DETR B3 làm nguồn ứng viên; **truy vết vết mất → sửa thước LineVue (2 nhánh) → sửa luật giữ / bỏ + vùng dày đặc + nối mảnh theo hướng → lọc rác + gọi lớp bằng bảng đặc tính và DINOv2-kNN (RAG đặc tả nội bộ) sau RF → người duyệt**. Thước cuối = **thời gian / thao tác người mỗi ảnh**, kèm 3 loại Recall và Precision. Không train RF thêm, không RAG GPT, không khảo sát đồng loạt 9 lớp cho tới khi các bước trên có số.

**Kiến trúc đích (Stage 1, mức L1):**
```
Ảnh LineVue
 → dải cáp (SAM 3 mask) ─────────────────────────────── có sẵn
 → RF-DETR p23 thô (ngưỡng thấp)  [proposal recall] ─── có sẵn
 → luật B3 đã sửa theo W1 (ngưỡng / NMS / top-K)  ───── W1 → W5
 → scratch: Gabor theo hướng sợi + nối mảnh → box ôm vết + góc ─ W7
 → vùng dày đặc → ROI review riêng (không là defect box) ─ W6
 → đo đặc trưng trên vùng vết → tra BANG_CHINH (lớp × cáp) ─ W10
 → DINOv2-kNN (kho dương · kho âm khó · unknown; cờ ngoài phân phối) ─ W9
 → quyết định: giữ + gợi lớp  |  loại (đủ mạnh)  |  báo người (+ lý do)
 → người duyệt trong CVAT (log thời gian từng thao tác) ─ W2
```

### 0A.4 Giải pháp chi tiết — 10 việc (mỗi việc README riêng, Andy duyệt — QĐ 109)
| Mã | Việc | Đầu vào | Cách làm | Đầu ra bắt buộc | Chỉ số / cổng | Ai · chi phí | Phụ thuộc |
|---|---|---|---|---|---|---|---|
| **W1 (P0)** | **Truy vết mất vết B3** | dự đoán RF thô + B3 đã lưu (pilot OOF 2 seed · Q4 3 seed), đáp án pilot / Q4 | khoá sha cấu hình B3; với từng vết GT ghi bước **đầu tiên** làm mất: không có box thô · ngưỡng · NMS · top-7 · dải cáp · nối mảnh sai · box cuối sai hình; tính **proposal recall** ở IoU 0,3 / 0,5 / ghép tâm, theo **vết duy nhất** | bảng theo vết + biểu đồ thác nước 55 vết Q4 / 76 vết pilot | xác nhận / bác "96–98 %"; bước nào mất ≥ 20 % vết → ứng viên sửa ở W5 | Claude · CPU · 0 USD · không cần người | — |
| **W2 (P0)** | **Đo thời gian thao tác** | lô Stage 1 kế tiếp (10–20 ảnh) | CVAT log đã có: giây cho xoá · kéo sửa · vẽ · xác nhận · bat_dinh | tỉ lệ vẽ / xoá / chỉnh thật | d thật so 1,7: d < 1,7 → ưu tiên giảm xoá (precision); d > 1,7 → nháp đã lợi, ưu tiên Recall | người gán (Kinectrics hoặc nội bộ) — **không giao Andy** (QĐ 192) | lô Stage 1 |
| **W3 (P0)** | **Thước LineVue 2 nhánh** | 10.249 box RF / 1.408 ảnh (ALN-282) | sửa trang: (A) chọn **300–500 box phân tầng** (điểm RF · cáp · video · vị trí) và **lưu xác suất chọn**; trạng thái lỗi / không lỗi + **lý do xoá** (bụi · mốc · bóng · loá · mép · khe · phụ kiện) / bat_dinh · (B) **30–50 đoạn dải cáp ngẫu nhiên** rà toàn bộ, đánh dấu vết RF bỏ sót + nền dễ nhầm; kiểm trang có phủ ảnh pilot / Q4 | tập có nhãn · **kho âm khó** · tập FN độc lập RF | n ≥ 30 vết độc lập / lớp chính trước khi khoá L1 lớp đó | Andy / người gán review trên trang (không CVAT) · Claude sửa trang | — |
| **W4 (P0)** | **QĐ KH-1 + chấm E3 một lần** | B3 đã khoá (sau W1 nếu W1 đổi luật thì khoá bản mới) | ALN-030: README nghiệm thu → chấm 1 lần | P / R / F1 @0,3 / 0,5 + thao tác / ảnh; ghi giới hạn "cùng video train" | số chính thức L1 | Claude · CPU · 0 USD | Andy QĐ KH-1 |
| **W5 (P1)** | **Sửa luật giữ / bỏ** theo W1 | bảng W1 + nhãn W3 | chỉ sửa bước mất nhiều vết nhất; chọn trên validation **theo video**; không nới top-7 trước khi biết box bị loại là gì | B3′ | Recall box cuối ↑ mà xoá / ảnh không tăng quá 0,2 | Claude · CPU | W1 · W3 |
| **W6 (P1)** | **Vùng dày đặc = ROI review** | 40 ảnh cắt (người đánh dấu vùng / vết đơn) | K vết, X % phủ từ 40 ảnh; ROI lưu kiểu `review_region`, không tính TP / FP / FN | luật ROI + giao diện | thao tác / ảnh trên ảnh dày đặc ↓; Recall theo vết không giảm | Andy đánh dấu 40 ảnh · Claude | QĐ sửa cách chấm REF-016 V8 |
| **W7 (P1)** | **Scratch: Gabor + nối mảnh** (EXP-101 v0.2) | mask Hydro 142 + âm · 30 + 171 box LineVue | §3.0 kiểm quy ước góc → Gabor tương đối / tuyệt đối / log-Gabor / Frangi / pixel → NMS vuông góc + hysteresis + nối theo hướng | vùng vết + góc trục + box ôm vết | IoU ≥ 0,30 · góc > 10° ≥ 80 % · bent / spaced bật ≤ 15 %; tỉ lệ phân mảnh ↓; số vết "RF bỏ sót – Gabor thấy" | Claude · CPU · 0 USD | — (chạy được ngay khi duyệt) |
| **W8 (P1)** | **Định nghĩa "là lỗi"** (EXP-047) | ảnh neo 4 nhóm do Andy chốt (dương rõ · âm rõ · sát biên · bat_dinh) cho chấm đen / mốc · abrasion nhẹ / loá · scratch nhỏ | so luật đơn giản · logistic · Random Forest, giữ-1-video | ngưỡng định nghĩa (≠ ngưỡng model) | xoá / ảnh ↓ trên phần chấm / mốc mà không mất vết | Andy chốt ảnh neo · Claude | W3 (âm có nhãn) |
| **W9 (P1)** | **RAG đặc tả nội bộ** = bảng + DINOv2-kNN | kho dương / âm khó / unknown từ W3; số đo W7 / W10 | crop box + vành 0,5 sợi → DINOv2 → kNN K ∈ {1, 3, 5, 10} (bắt đầu 5, trọng số khoảng cách) + tra BANG_CHINH (đạt / không / sát / thiếu dữ liệu) → giữ + gợi lớp / loại / báo người; **cờ ngoài phân phối** (khoảng cách > p95 kho); abrasion · corrosion · bent ít mẫu không vào kho; **kho và box kiểm khác video**; kho âm khó dev không dùng báo P test | bộ lọc + gợi lớp | P ↑, số box thật bị loại nhầm ≈ 0, gọi lớp L1 P ≥ 0,60 · R ≥ 0,60 theo lớp | Claude · GPU / CPU máy · 0 USD | W3 · W1 |
| **W10 (P2)** | **Bảng đặc tính đúng vị trí** | REF-018 V2 | luật sang code có version; Excel giữ dữ liệu; cột 8 nhóm (định nghĩa · đo lường · nền · phân phối · bằng chứng · hiệu chỉnh · quyết định · truy xuất); trạng thái 4 mức (đủ · sơ bộ · chỉ mô tả · chưa đủ — báo người); ghi rõ đo trên box người / mask / box RF / ROI; khảo sát tiếp **chỉ scratch + deposit** theo quy trình 8 bước (chia video trước · review lặp mù · lớp–lớp) | BANG_CHINH v3 | — | Claude | — |

**Không làm (đến khi có số W1–W3):** train RF-DETR thêm · khảo sát đồng loạt 9 lớp · bảng lọc box trước khi biết Recall thô · RAG ảnh qua GPT · lấy số box / ảnh làm mục tiêu riêng · hứa chuẩn chung Hydro + LineVue.

**Thứ tự chạy:** W1 (ngay, máy tự làm) ∥ sửa trang W3 → Andy QĐ KH-1 → W4 → (khi có nhãn W3) W5 · W8 · W9 · (khi Andy duyệt) W7 · (khi có lô) W2 · W6 → W10.

**Quy tắc dừng** (ngưỡng 85 % · 1,2 · 2 % · 20 % ở W1 là **Claude đặt**, chờ Andy duyệt cùng README — không do tư vấn đề xuất):
- W1 cho proposal recall B3 < 85 % → câu hỏi "train lại / RF khác" mở lại (bằng chứng mới), các bước sau giữ nguyên.
- W2 cho d < 1,2 → nháp khó lợi về thời gian: ưu tiên giảm xoá (W8 / W9) trước W5.
- W7 KHÔNG ĐẠT → giữ pixel lệch nền, không tinh chỉnh mask thêm (GPT).
- W9 loại nhầm > 2 % box thật → chỉ dùng "báo người", không loại.

**Checklist tự lừa (bắt buộc mọi README W*):** chia theo video / vết · khoá thước + ngưỡng trước khi kiểm · không chọn mẫu theo nhãn · đếm vết, không đếm box · lớp–lớp, không chỉ lớp–nền · box / mask / ROI ghi rõ vùng đo · báo riêng tỉ lệ bat_dinh · 3 seed ≠ nhiều video · tập đã xem không còn là test · so cả 4/11 · B3 · vẽ tay.

### 0A.5 Cần Andy quyết (thay §4b)
1. **Duyệt hướng cuối cùng 0A.3** ("B3 + sửa theo bằng chứng")?
2. **KH-1:** B3 làm nháp Stage 1 (mở W4)?
3. **Cho viết README W1** (truy vết mất vết B3 — máy, 0 USD)?
4. **QĐ vùng dày đặc = ROI review riêng** (W6, sửa cách chấm REF-016 V8)?
5. Duyệt README EXP-101 v0.2 (W7) ngay, hay sau W1?

### 0A.6 Rà soát số (Andy Tin #1288 "rà chi tiết kỹ, không bỏ số") — đã sửa trong báo cáo này + nguồn gửi đi
| # | Chỗ | Sai / thiếu | Sửa thành | Nguồn kiểm |
|---|---|---|---|---|
| R1 | Phiếu §1.1 A · K5; báo cáo §2b Q2 · C5 | "Q4: **62 % vết** bị vỡ mảnh" | **62 % số vết "đúng chỗ, sai hình"** ở Q4 là do vỡ mảnh | RPT-042 §2 · CONS-064 |
| R2 | Phiếu §1.1 ghi chú · §1.2 d (4); REF-013 §8.3; RPT-044 §1; báo cáo P0-2 | "đáp án thiếu **≈ 22 % vết thật** → P thật cao hơn" | **≈ 22 % box bị xoá (19 / 85, mẫu chọn vì bị xoá) là vết thật chưa vẽ**; không suy ra P thật | EXP-045 · GPT dòng 46 |
| R3 | §0A.1 · REF-013 §8.3 | "≈ 1 xoá / ảnh" không ghi đo trên pipeline nào | đo trên **B0** (EXP-078), chưa đo lại trên B3 | RPT-042 Key point 2 |
| R4 | §2b Q3 | "EXP-083 / Claude xem box F1 0–0,26" (gán nhầm thí nghiệm) | EXP-083 "người xem" sai 82–95 %; **F1 0–0,26 là EXP-084…087** (Claude tự tìm vết) | RPT-038 T3 · §9 |
| R5 | §2a | "B3 không RAG tốt nhất (nhóm Hydro)" | nhóm Hydro: **L4** không RAG tốt nhất (B3 là pipeline AutoLine) | bảng nhóm Hydro |
| R6 | §4c G5 | "7 EXP liên tiếp KHÔNG ĐẠT" | EXP-094 → 100: 4 KHÔNG ĐẠT · 2 MỘT PHẦN · 1 riêng nguồn | README EXP §5 |
| R7 | §0A.1 các ô bằng chứng | số rút gọn, thiếu đơn vị / tập | ghi đủ: EXP-053 (B0) 55 → 54 → 27 → 19 → 21 · DINOv2 0,70 / 2.452 vùng (REF-013 0,687; LineVue 0,27–0,51) · QĐ 217 (35 ô, 5 ô lệch) · RAG nhóm Hydro đủ P / R / F1 @0,3 / 0,5 · B3 Q4 chỉnh 0,41 · xoá 1,44 · vẽ 0,73 · thử CVAT 1,97 phút / ảnh · train lại 4,71–4,89 ↔ 4,19 | REF-013 · RPT-042 · bảng kết quả |
| R8 | §0A.4 quy tắc dừng · W1 | ngưỡng 85 % · 1,2 · 2 % · 20 % không ghi ai đặt | ghi rõ **Claude đặt**, chờ duyệt cùng README | — |
| R9 | §4c G3 | "box RF điểm cao thiên về vết dễ" ghi như sự thật | ghi **giả thuyết (chưa đo)** | — |
| R10 | §4a C1 | "RF thô chạm 96–98 %" ghi như sự thật | ghi **proposal coverage, chưa kiểm trên B3** | GPT dòng 12 |
| R11 | §1 nguồn | 2 tệp Gabor thiếu cỡ / sha | grok_gabor 6.572 B `3d67df0a6fae` · gpt_gabor 18.014 B `554913bb204d` | máy đo |
| R12 | tiêu đề · trạng thái · §4b · §6 | còn ghi "Copilot đợt 1", "§4b", "gửi GPT / Grok" | cập nhật 3 nguồn · §0A.5 · việc tiếp mới | — |
**Đã kiểm đúng, giữ nguyên:** 3,091 ↔ 3,111 · F1(0,5 ; 0,6) = 0,545 · n = 96 (máy tính lại) · số dòng GPT trích ở §2d (đối chiếu từng khoảng) · P / R / F1 B3 · RAG nhóm Hydro (F1 Claude tính lại) · EXP-099 / 100 / 097 / 098 / 095 / 096 (README §5) · 10.249 box / 1.408 ảnh · 142 mask · 171 box · 30 box · 55 / 76 vết.
**Phiếu đã gửi cho 3 AI là v0.7 (còn R1, R2)** — phiếu sửa thành v0.8 + sinh lại gói gửi; các AI không dựa kết luận chính vào 2 số này (GPT chính là người chỉ ra R2).

## 0. TƯ VẤN TỐT NHẤT — bản lưu (Andy Tin #1283; đọc trước; **chưa phải QĐ**)
Lọc từ 3 nguồn (GPT · Grok · Copilot), chỉ giữ ý **có bằng chứng dự án đỡ** hoặc **sửa đúng một sai sót đo**; chi tiết từng dòng ở §2b–§2d.

**A. Hướng chính (3 / 3 đồng thuận)**
> **Dừng khảo sát đặc tính làm việc chính. Quay về pipeline sau B3:** vết đang mất ở bước giữ / bỏ box, rác chủ yếu là chấm / mảng chưa định nghĩa và vùng dày đặc, thước LineVue còn thiếu. Bảng đặc tính giữ vai trò **chuẩn giải thích + hỗ trợ gọi lớp SAU RF**, không tìm vết, không lọc box trước khi kiểm Recall, chưa hứa chuẩn chung cho khách mới.

**B. 12 ý tốt nhất**
| # | Ý | Nguồn | Vì sao tốt nhất |
|---|---|---|---|
| 1 | **Khoá B3 + truy vết từng vết qua từng bước** (RF thô → ngưỡng → NMS / top-7 → dải cáp → nối mảnh → box cuối), ghi bước đầu tiên làm mất | GPT | trả lời thẳng "sửa bước nào để lấy lại Recall"; máy tự làm, 0 USD, dùng dự đoán đã lưu |
| 2 | **"96–98 %" chỉ là proposal coverage** — phải kiểm lại trên B3 (IoU, vết duy nhất, trùng khung) | GPT | tiền đề cả 3 tư vấn dựa vào; mới đo trên B0 (EXP-053: 54 / 55 vết có box thô @IoU 0,3) |
| 3 | **Đo thời gian thật** xoá / chỉnh / vẽ / xác nhận / bat_dinh trên một lô cố định — làm sớm, không chờ pipeline hoàn hảo | GPT · Grok | nháp 3,091 ↔ vẽ tay 3,111 đơn vị: hoà vốn mong manh, giả định 1,7 chưa đo |
| 4 | **Thước LineVue 2 nhánh:** mẫu xác suất phân tầng (lưu trọng số) + **audit đoạn dải cáp ngẫu nhiên tìm vết RF bỏ sót**; 300–500 box khởi đầu | GPT (+ Grok phân tầng) | chỉ review box RF thì không bao giờ đo được Recall |
| 5 | **3 loại Recall:** proposal · box cuối · sau người sửa; box "báo người" chỉ tính proposal | GPT | tách "máy thấy" khỏi "máy làm xong" |
| 6 | **Vùng dày đặc = ROI review riêng, không tính như defect box** (không iscrowd) | GPT | tránh Recall tăng giả, giữ ý nghĩa IoU |
| 7 | **Định nghĩa lỗi trước, ngưỡng pixel sau:** ảnh neo 4 nhóm (dương rõ · âm rõ · sát biên · bat_dinh); ngưỡng định nghĩa ≠ ngưỡng model | GPT | giải vấn đề D mà không biến AUC thành định nghĩa |
| 8 | **Lọc rác học từ box máy đã review**, đầu ra giữ / loại / báo người, chỉ loại khi đủ mạnh; ưu tiên hậu xử lý sau RF hơn train lại | GPT · Grok | EXP-079 / 081 / 083 hỏng vì ngưỡng box chuyên gia áp box máy; EXP-049–051 train lại không thắng |
| 9 | **Kho mẫu kNN 3 nhóm:** dương · hard negative · unknown; **không lấy âm từ vùng không có box người**; cờ "ngoài phân phối" | GPT | tránh âm giả; RAG đặc tả nội bộ 0 USD |
| 10 | **Scratch: Gabor / ridge / Hessian theo hướng + skeleton + nối mảnh**; góc lệch là đặc trưng, FFT chỉ đối chứng; mục tiêu trục / góc / dài, không mask đẹp | GPT · Copilot · Grok | SAM / Mask2Former đã hỏng (EXP-099 / 100); pixel 69 % là mốc |
| 11 | **Danh sách kiểm tự lừa** (10 điểm + bat_dinh): chia theo video / vết · khoá thước trước · không chọn mẫu theo nhãn · đếm vết không đếm box · lớp–lớp không chỉ lớp–nền · 3 seed ≠ nhiều video · tập đã xem không còn là test | GPT · Grok | dự án đã mắc ≥ 3 điểm (EXP-096, QĐ 265 / 266, box loãng) |
| 12 | **Bảng: luật ở code có version, Excel giữ dữ liệu**; ghi rõ số đo trên box người / mask / box RF / ROI; trạng thái 4 mức bằng chứng; lớp < 20–25 vết → "chưa đủ, báo người" | GPT · Grok · Copilot | ngưỡng mask áp box RF là lỗi đã xảy ra |

**C. Chưa nên làm (đồng thuận)**
Train RF-DETR thêm · khảo sát đồng loạt 9 lớp · bảng lọc box trước khi kiểm Recall · RAG ảnh qua GPT trong vận hành · lấy số box / ảnh làm mục tiêu riêng · hứa chuẩn chung Hydro + LineVue cho khách mới.

**D. Ba việc làm ngay (thứ tự)**
1. **P0-1 truy vết mất vết B3** (Claude, máy, 0 USD) → biết sửa luật nào.
2. **P0-2 đo thời gian thao tác** trên lô Stage 1 + **P0-3 thước 2 nhánh** qua trang ALN-282 (người review).
3. **P0-4 chấm E3 một lần** sau khi khoá B3 (ghi giới hạn cùng video train).

**E. Claude nhận sai (do GPT chỉ ra):** dùng "96–98 %" như đã chứng minh · suy "P thật cao hơn" từ 22 % box bị xoá · coi box vùng dày đặc tính được như defect box.

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho | Ngày |
|---|---|---|---|
| **Copilot** | [copilot_20261113.md](ALN-CONS-065/copilot_20261113.md) (8.014 B, `198ede01f056…`; Andy dán vào `Andy_Note/COPILOT.md` 08:46) | phiếu CONS-065 v0.7, Q1–Q14 | 2026-11-13 |
| **GPT** | [gpt_20261113.md](ALN-CONS-065/gpt_20261113.md) (48.436 B, `405a12d7286e…`; Andy dán vào `Andy_Note/GPT.md` 08:58; 477 dòng) | phiếu CONS-065 v0.7, Q1–Q14 + 3 việc ngay + "chưa nên làm" + "kế hoạch đang sai" + thông tin còn thiếu | 2026-11-13 |
| **GPT (Gabor chuyên sâu)** | [gpt_gabor_20261113.md](ALN-CONS-065/gpt_gabor_20261113.md) (18.014 B, `554913bb204d…`; dòng 479–786 `GPT.md`, Andy thêm 09:02) | GPT phản biện tổng quan Gabor của Grok → EXP-101 v0.2 | 2026-11-13 |
| **Grok (Gabor)** | [grok_gabor_20261113.md](ALN-CONS-065/grok_gabor_20261113.md) (6.572 B, `3d67df0a6fae…`; dòng 131–238 `GROK.md`, Andy thêm 08:54) | tổng quan tối ưu Gabor → dùng ở EXP-101 §3.2b | 2026-11-13 |
| **Grok** | [grok_20261113.md](ALN-CONS-065/grok_20261113.md) (12.547 B, `ccad5e602566…`; Andy dán vào `Andy_Note/GROK.md` 08:48) | phiếu CONS-065 v0.7, Q1–Q14 + điểm thiếu + 3 việc ngay | 2026-11-13 |

## 2. Phân tích từng báo cáo
### 2a. Copilot đã rõ yêu cầu chưa? — **Rõ ý chính, trả lời thiếu định dạng**
| Tiêu chí (theo phiếu §1.6 + REF-013 §11) | Kết quả |
|---|---|
| Hiểu mục đích (4 vấn đề A–D LineVue, tăng chỉ số) | ✅ Rõ — tự tách thành 2 bài toán: **Detect** (R, R tâm, FN) và **Define + Classify** (P, xoá / ảnh, P lớp, công người) |
| Dùng số liệu của phiếu | ✅ Dùng đúng phần lớn: RF thô chạm 96–98 % · R cuối 0,38–0,42 · bụi / mốc 43 % rác thật · EXP-095 0 / 8 · EXP-099 / 100 · RPT-044 · nhóm Hydro: L4 không RAG tốt nhất |
| Trả lời đủ câu | ⚠️ **13 / 14**: Q1–Q12, Q14. **Thiếu Q13 (điểm mù / tự lừa)**. Q14 chỉ trả (b)(c); **bỏ (a) kiểm rò RAG nhóm Hydro** và **(d) kho mẫu rác / TOP_K** |
| Định dạng (mỗi câu: phương án · lý do · rủi ro · chỉ số tăng ước tính · cách kiểm; P0 / P1 / P2) | ❌ Không làm bảng; **không ước chỉ số tăng** cho câu nào; rủi ro / cách kiểm gần như không có; P0 / P1 / P2 chỉ ở kế hoạch tổng |
| Tách số đã có ↔ suy đoán | ⚠️ Lẫn: "k = 5 sẽ là điểm cân bằng tốt nhất", "V2 ROI cao nhất" là suy đoán, không ghi |
| Đọc đúng hồ sơ cũ (REF-013 §8.2) | ❌ Không nhắc hard negatives / verifier **đã thử và chưa thắng** (EXP-048 / 049–051 / 083) — xem §3 |

### 2b. Copilot — phân tích từng ý, đối chiếu số đo
| Q | Copilot nói | Đối chiếu bằng chứng dự án | Đánh giá |
|---|---|---|---|
| Tổng | Bài toán chính không còn là "không thấy" mà là **giữ / bỏ · bụi mốc · gom · gọi tên** → B (define) không giúp được A (detect) | RF thô chạm 96–98 % vết (RPT-040 §2) · EXP-053: 55 vết → thô 54 → gate + IoMin + top-7 27 → U2 19 → cuối 21 · B3 R 0,38 | ✅ **Đúng, có số đỡ.** Trùng kết luận RPT-044 §6 |
| Q1 | Bảng = V1 gọi lớp · V2 lọc rác (ROI cao nhất) · V4 chuẩn định nghĩa; **không hứa V3** (khách mới) | EXP-095 0 / 8 chéo nguồn · EXP-097 bỏ-1-cáp P 0,25 | ✅ Nhận. Lưu ý: V3 là chủ trương QĐ 259 — "chưa hứa" ≠ bỏ; giữ làm hướng nghiên cứu |
| Q2 | Scratch: pixel lệch nền + **Frangi** + lọc hướng → skeleton → nối mảnh; mục tiêu = trục / góc / dài, không phải mask đẹp; không SAM 3 / Mask2Former | EXP-099 (SAM scratch 0,22) · EXP-100 (M2F 48 %, pixel 69 %) | ✅ Nhận — trùng P2; thêm ý hay: **skeleton + nối mảnh** giải luôn K5 (62 % số vết "đúng chỗ, sai hình" ở Q4 là do vỡ mảnh — EXP-064) |
| Q3 | Ưu tiên rác: **hard negatives → verifier → bảng**; bảng đứng sau RF + verifier; "43 % bụi / mốc mới là vấn đề số 1, không phải 29 % nền" | 43 % = audit LineVue (EXP-045); 29 % = cửa sổ nền Hydro trong EXP-097 — **hai phép đo khác nhau, không cạnh tranh**. **Hard negatives đã thử:** EXP-049 / 050 / 051 train lại có âm khó → Q4 4,71–4,89 thao tác, không thắng `p23` (4,19). **Verifier đã thử:** EXP-048 vòng 2 DINOv2 "chưa đủ" · EXP-083 trạng thái "người xem" sai 82–95 % (RPT-038 T3) · Claude tự tìm vết EXP-084…087 F1 0–0,26 (RPT-038 §9) | ⚠️ **Nhận có điều kiện.** Hướng đúng cho precision LineVue, nhưng Copilot không biết 2 lần thất bại. Lần thử trước bị chấm qua B0 (nguyên nhân 4, QĐ 209) → nếu làm lại phải: chấm qua **B3**, so đúng cách, mẫu âm = bụi / mốc có nhãn (từ review ALN-282) |
| Q4 | Vùng dày đặc: box vùng + danh sách lớp (P5); đo riêng R vùng · R vết · thao tác | REF-016 V8 box vùng · KH-2 | ✅ Nhận |
| Q5 | Ngưỡng "là lỗi": **logistic** trên 5 đặc trưng (dài / sợi · diện tích / sợi² · tương phản · độ sắc cạnh · phương sai kết cấu), không luật X AND Y; 20 / 20 mẫu khởi động; tiny scratch 0 dương → INCONCLUSIVE đúng | EXP-047 v0.8 DRAFT (luật dài × tương phản, BA giữ-1-video) | ✅ Nhận ý logistic. Rủi ro: 20 / 20 dễ quá khớp → bắt buộc giữ-1-video, báo KTC |
| Q6 | z-score không cứu; **hiệu chỉnh few-shot k = 1 / 3 / 5**, đo ΔP / ΔR; "k = 5 tốt nhất" | EXP-095 (sơ bộ) + EXP-097 bỏ-1-cáp | ✅ Nhận hướng (= ALN-277). "k = 5" là **suy đoán** |
| Q7 | Không lấy P ≥ 0,50 · R ≥ 0,60 làm KPI chính; KPI = **thời gian / ảnh · xoá / ảnh · vết sót**; mục tiêu thực tế xoá 1,44 → 0,70 quan trọng hơn P 0,27 → 0,35 | QĐ 119 thước = công người · thời gian thật chưa đo (Kinectrics) | ✅ Nhận — hợp QĐ 119 hơn mục tiêu Claude đặt ở phiếu. Thời gian / ảnh chưa đo được → tạm dùng thao tác / ảnh |
| Q8 | Cần nhóm 5: lõm mép · liên tục sợi · tách sợi · biến dạng biên; thống kê box không đủ | K12 · T2-G14 | ✅ Nhận (chưa nói cách đo cụ thể) |
| Q9 | Lớp ít mẫu (corrosion 2) → "chỉ mô tả", không sinh ngưỡng | — | ✅ Nhận |
| Q10 | Khoá L1 cần **≥ 30 vết độc lập / lớp**; abrasion · bent · welded chưa đạt | Hydro bent 15 vết · LineVue ít box người | ✅ Nhận — con số cụ thể dùng được làm tiêu chí |
| Q11 | BANG_CHINH thêm cột: độ tin · số nguồn dữ liệu · áp được mask / box · trạng thái chuyển (Hydro / LineVue / chung) | QĐ 262 cấu trúc bảng | ✅ Nhận |
| Q12 | **Nhóm đang sai nhất:** đầu tư mạnh vào đặc tính lớp trong khi KH-1…6 chưa xong; P0 = KH-1…6 (vùng dày đặc · **GT completion** · E3) · P1 = EXP-047 + hard negatives + verifier · P2 = bảng → gọi lớp + RAG đặc tả | RPT-044 §5–6 (KH-1…6 chưa làm; công sức sang ALN-278) | ✅ **Ý mạnh nhất.** Sai chi tiết: "các tháng vừa rồi" — thực tế 2 ngày (12–13/11, phiên 39–43); "KH-4 = GT completion" — sai, KH-4 là trạng thái "xám"; GT completion là việc 4 của RPT-042. **GT completion vướng QĐ 191 / 192** (bỏ vẽ mù, không giao CVAT cho Andy) → đường khả thi = trang review ALN-282 |
| Q13 | — **không trả lời** | | ❌ thiếu |
| Q14 | Chọn **RAG đặc tả**: RF box → trích đặc trưng → tra chuẩn → luật → lớp; không "RF → GPT → đoán" | trùng P10 + nhận xét phiếu §1.2 f (GPT không áp được ngưỡng pixel) | ✅ Nhận (b)(c). (a) kiểm rò, (d) kho mẫu rác / TOP_K: **không trả lời** |

### 2c. Grok — rõ yêu cầu, **đủ định dạng** (14 / 14 câu, mỗi câu: phương án · lý do · rủi ro · chỉ số ước · cách kiểm)
| Tiêu chí | Kết quả |
|---|---|
| Đủ câu | ✅ Q1–Q14 + "điểm tranh luận còn thiếu" (3) + "3 việc nên làm ngay" + "chỗ đang sai" |
| Định dạng | ✅ đúng phiếu; ⚠️ **chỉ số ước tính không có căn cứ đo** (vd "R@0,5 +0,08–0,15", "P@0,3 +0,08–0,15") → coi là **suy đoán**, không dùng làm kỳ vọng |
| Dùng hồ sơ | ✅ đúng: EXP-079 / 081 / 083 (bảng trên box kém) · 40 ảnh cắt vùng dày đặc đã có · R 0,45 → 0,38 · tách kho theo vết |

| Q | Grok nói | Đối chiếu / đánh giá |
|---|---|---|
| Q1 | Bảng mạnh ở V1 + V4; yếu ở V2 (lọc rác) và V3; "chuẩn giải thích + bộ quyết định có điều kiện" | ✅ Nhận. **Khác Copilot ở V2**: Copilot cho V2 "ROI cao nhất"; Grok cho V2 yếu vì nền gán lỗi 29 % — bằng chứng nghiêng về Grok (EXP-097, EXP-079 / 081 / 083) |
| Q2 | Pixel lệch nền + **Gabor / ridge theo hướng (lệch sợi > 10°)** + nối mảnh cùng hướng; rủi ro **vân sợi tạo ridge giả** → trừ vân (FFT / mẫu lặp chu kỳ sợi) | ✅ Nhận — cơ sở cho EXP-101 (Gabor) |
| Q3 | Rác = chấm / mảng chưa định nghĩa + vùng dày đặc + mép / khe; lọc tốt nhất = hậu xử lý sau RF (hình học + mép + ngưỡng định nghĩa); train lại có hard negatives **hiệu quả thấp hơn** sửa luật; audit 100–150 box B3 bị xoá | ✅ Nhận — khớp EXP-049–051 (train lại không thắng) hơn Copilot |
| Q4 | 1 box vùng + đa nhãn gợi ý; K, X % từ 40 ảnh cắt; thao tác −0,3–0,6 / ảnh dày đặc | ✅ Nhận (số giảm = suy đoán) |
| Q5 | **Luật đơn giản** dài × tương phản × (phá vân hoặc bóng mịn); 30–40 lỗi + 30–40 không lỗi / loại; logistic nhiều biến dễ quá khớp | ⚠️ **Ngược Copilot** (logistic). Với 20–40 mẫu, Grok thận trọng hơn → so cả hai trong EXP-047 giữ-1-video |
| Q6 | Riêng nguồn + few-shot k = 3–5 + nhận dạng cáp; giả lập bằng bỏ-1-cáp / bỏ-1-nguồn | ✅ Nhận (= ALN-277) |
| Q7 | Mục tiêu §1.1 đúng hướng nhưng cao ngắn hạn; báo theo mức (đạt một phần / tín hiệu / chưa đủ); chuyển sang giờ thật khi Kinectrics đo | ✅ Nhận |
| Q8 | Nhóm 5: profile vuông góc sợi + lệch đường viền; thử trên mask Hydro trước | ✅ Nhận — cách đo cụ thể hơn Copilot |
| Q9 | Dải + KTC + định tính + ảnh biên; n < 20–25 vết → "chưa đủ, báo người" | ✅ Nhận |
| Q10 | 40–60 box / lớp chính; lấy mẫu 10.249 box RF **theo tầng điểm + đa video + vùng nghi**, không chỉ top điểm | ✅ Nhận (Copilot: ≥ 30 vết độc lập — dùng cả hai: ≥ 30 vết, 40–60 box) |
| Q11 | Thêm phiên bản thước · vùng đo · KTC · ngưỡng theo cáp · công thức hiệu chỉnh · độ tin; **luật ở code**, bảng chỉ dữ liệu + tầng | ✅ Nhận |
| Q12 | **Khuyến nghị mạnh: quay lại KH-1…6 + 7 việc RPT-042 trước**; khảo sát song song nhưng phục vụ trực tiếp luật (scratch mảnh, chấm tối, vùng dày đặc); thứ tự P5 → P4 → P2 / P3 → P7 → P6 | ✅ **Trùng Copilot** |
| Q13 | 5 điểm tự lừa: ngưỡng + kiểm cùng video / vết · chữ ký 1 lớp không có nền / lớp cạnh tranh · sửa tiêu chí sau khi thấy số (QĐ 265 / 266) · dùng box loãng kết luận "không rõ" · chỉ so cấu hình liền trước | ✅ Nhận — Copilot bỏ câu này |
| Q14 | (a) RAG ảnh nhóm Hydro chưa đủ tin; kiểm rò = chia theo **vết**, không theo khung · (b) RAG đặc tả chỉ khi có vùng đo; code đo → tra bảng chính, mô tả cho VLM phụ · (c) abrasion → luôn báo người · (d) kho rác = box người đã xoá + cửa sổ nền sạch, TOP_K 3–5, kiểm rò theo video | ✅ Nhận đủ 4 ý |
| Thêm | 3 điểm thiếu: vùng vết mảnh có nên là **bước bắt buộc** trước mọi khảo sát LineVue · tạm chấp nhận đa nhãn / báo người cho vùng lẫn loại · **đo sớm tỉ lệ thời gian xoá / vẽ / chỉnh** | ✅ Nhận |
| 3 việc ngay | (1) vùng dày đặc + gộp mảnh trên B3, chấm lại Q4 · (2) ngưỡng "là lỗi" chấm đen / mốc + scratch nhỏ rồi lọc sau RF · (3) bổ sung đáp án qua trang review 10.249 box rồi nới ngưỡng điểm / top-k có kiểm soát | ✅ Nhận. Lưu ý (3): trang ALN-282 gồm 1.408 ảnh LineVue cắt — **chưa kiểm** có phủ đủ ảnh pilot / Q4 không |

### 2d. GPT — chi tiết nhất, phản biện sâu nhất (14 / 14 câu + 4 phần thêm); phân tích theo từng dòng
**Đánh giá chung:** GPT đọc phiếu kỹ nhất, **tự kiểm số** (V3 ghi rõ cho mọi ước lượng, nhiều chỗ "chưa thể ước lượng"), phản biện **chính cách đo** của dự án chứ không chỉ chọn phương án. Claude kiểm lại 3 phép tính của GPT bằng máy: thời gian nháp 3,091 ↔ vẽ tay 3,111 ✅ · F1(0,5 ; 0,6) = 0,545 ✅ · cỡ mẫu ±0,1 @ P 0,5 = 96 ✅.

| Dòng GPT | Ý | Đối chiếu bằng chứng dự án | Đánh giá |
|---|---|---|---|
| 3–6 | Hai bài toán bị trộn: **chọn / tổ chức box** (nút Recall) ↔ **hiểu / phân loại vùng** (bảng, kNN, RAG) | trùng Copilot (Detect ↔ Define) | ✅ |
| 12 | **"RF thô chạm 96–98 %" chưa đủ kết luận** — phải xác nhận cách ghép, đơn vị đếm, IoU, số vết duy nhất, trùng khung; nếu chỉ đếm "có box gần vết" thì đó là **proposal coverage**, không phải chất lượng box | Số 96–98 % lấy từ RPT-040 §2; EXP-053 (trên **B0**): 55 vết → thô 54 → cuối 21 @IoU 0,3. **Chưa có truy vết trên B3.** Claude đã dùng số này làm tiền đề trong phiếu mà chưa kiểm lại | ✅ **Nhận — sửa cách nói:** từ nay ghi "proposal coverage" và kiểm lại trên B3 |
| 19–28 | Thời gian minh hoạ: nháp 3,091 ↔ vẽ tay 3,111 (đơn vị xoá) nếu vẽ = 1,7 × xoá, chỉnh = xoá → **gần ngang**; chỉ cần chỉnh tốn hơn xoá một chút là mất lợi | khớp điểm hoà vốn d ≈ 1,7 (RPT-042) | ✅ — củng cố G9: đo thời gian là việc gấp |
| 30–33 | Mọi thử nghiệm báo **2 lớp kết quả**: chất lượng máy + công người (giữ · kéo sửa · xoá · vẽ · thời gian) | QĐ 119 | ✅ |
| 34–39 | **3 loại Recall:** proposal · final box · human-assisted; box "báo người" chỉ tính proposal | phiếu đang dùng "R tự nhận + báo" — gần với proposal recall nhưng chưa gọi tên | ✅ Nhận — chuẩn hoá tên trong báo cáo / README |
| 40–44 | **E3 mù ≠ độc lập theo video** (E3, Q4, pilot cùng ~15 video train); Q4 đã xem nhiều lần → chỉ chẩn đoán | REF-013 có cảnh báo cùng 15 video | ✅ — chấm E3 vẫn làm nhưng ghi giới hạn |
| 46 | **Không tự cộng 22 % vào precision**: 19 / 85 là mẫu **box bị xoá**, không đại diện | Phiếu §1.1 ghi "thước pilot thiếu ≈ 22 % vết thật → P thật có thể cao hơn" — **diễn đạt quá tay** (22 % là tỉ lệ trong box bị xoá) | ✅ **Nhận — Claude sai cách nói** (giống T4 RPT-038) |
| 48–52 | Review **3 trạng thái**: lỗi thật · không phải lỗi · chưa chắc (`bat_dinh`); vùng chưa vẽ ≠ âm | REF-016 có `bat_dinh` | ✅ — đưa vào trang ALN-282 |
| 57–70 | Bảng quyết định Q1–Q14 với P0 / P1, mọi ước lượng ghi V3 hoặc "chưa thể ước lượng" | — | ✅ trung thực hơn Grok (Grok cho số không căn cứ) |
| 75–95 | Q1: bảng = chuẩn giải thích + **"feature contract"** + hỗ trợ quyết định sau RF; một model nhẹ (**logistic và Random Forest**) học kết hợp đặc trưng; kiểm 3 phương án (luật · logistic / cây · DINOv2-kNN) trên box RF đã review, chia theo video | — | ✅ Nhận (giải hoà Copilot "logistic" ↔ Grok "luật đơn giản": so cả 3) |
| 101–106 | Q2 scratch 5 bước: chuẩn hoá theo trục / bề rộng sợi → lệch nền cục bộ → **Gabor / ridge / Hessian đa tỉ lệ** → nối mảnh (giữ khe 0,5 sợi, chỉ mở khi có bằng chứng) → sinh box, giữ đường tâm nội bộ | trùng EXP-101 | ✅ |
| 104 | **Góc lệch 10° là đặc trưng, không nên là điều kiện loại cứng** | EXP-101 §3.2 bỏ hẳn hướng ±8° quanh sợi | ⚠️ Nhận một phần → EXP-101 v0.2: giữ đáp ứng hướng sợi làm **đặc trưng xuất ra**, không chỉ loại |
| 107 | **Không bắt đầu bằng FFT trừ vân sợi** (vân không tuần hoàn ổn định → tạo vết giả); FFT chỉ là nhánh đối chứng | Grok ngược lại (trừ vân) | ✅ EXP-101 đã để G-FFT là biến thể, không phải nhánh chính |
| 109–115 | Thử rẻ: người đánh dấu **đường tâm + 2 đầu vết** trên 40 ảnh cắt (không vẽ mask); đo độ phủ vết, đúng vết, góc, số đoạn, vết giả / ảnh; **không tăng độ phủ LineVue → dừng tinh chỉnh mask** | 40 ảnh cắt hiện là bộ **vùng dày đặc ↔ vết đơn** (RPT-042), **chưa ai đánh dấu**; cần người (không phải CVAT — QĐ 192) | ⚠️ Nhận ý thước "đường tâm + 2 đầu" (rẻ hơn mask); cần Andy / người gán |
| 117–133 | Q3: RF ứng viên rộng; bộ lọc **học từ box máy đã review**, không từ box chuyên gia; 4 nguồn FP khác nhau (bụi / mốc · mép / khe / bóng / loá · dư box vùng dày đặc · GT thiếu); **3 đầu ra giữ / loại / báo người**, chỉ loại khi đủ mạnh; mục tiêu giảm thao tác **mà không rơi vết** | EXP-079 / 081 / 083 (ngưỡng box chuyên gia áp box máy hỏng) | ✅ Nhận — giải thích đúng vì sao lần trước hỏng |
| 135–151 | Q4: **tách "ROI review" (giao diện) khỏi "defect box" (thước)**; box vùng tính như defect → Recall tăng giả, IoU mất nghĩa; `iscrowd` không được "lén đổi nghĩa" defect box → lưu kiểu riêng `review_region`, không tính TP / FP / FN | **Phản bác P5 và REF-016 V8** (box vùng `day_dac` chấm kiểu iscrowd) | ✅ **Nhận — điểm mới quan trọng**; cần QĐ sửa cách chấm vùng dày đặc (RPT-042 kế hoạch 1–2, KH-2) |
| 153–167 | Q5: **định nghĩa nghiệp vụ trước, ngưỡng pixel sau**; phân biệt **ngưỡng định nghĩa** ↔ **ngưỡng model**; ảnh neo 4 nhóm (dương rõ · âm rõ · sát biên · `bat_dinh`); không lấy AUC tối đa rồi gọi là định nghĩa; 20–30 / 20–30 chỉ là sơ bộ, cần nhiều video | QĐ 217 "thấy rõ 0,30" chọn có Andy xác nhận ô lệch — đúng tinh thần này; EXP-047 dự định chọn ngưỡng theo BA (gần "tối đa AUC") | ✅ Nhận — EXP-047 phải có ảnh neo do Andy chốt trước |
| 169–187 | Q6: liệt kê 5 lý do z không chuyển nguồn (phổ sáng · góc / nét / nén · nền cáp · bề rộng sợi · loá phi tuyến); few-shot k ảnh **phải phủ điều kiện khác nhau**, không 5 khung liên tiếp; k nhỏ chỉ chỉnh độ lệch, có tập kiểm riêng | EXP-095 / 097 | ✅ Nhận — thiết kế ALN-277 |
| 189–202 | Q7: mục tiêu là đích phát triển, không cam kết; **L1 ưu tiên Recall**, L2 Precision + tỉ lệ sửa thấp, L3 chưa đặt; báo **theo lớp**; **mask IoU 0,45 chưa đủ cho scratch** — thêm giữ trục, tràn sợi bên, độ phủ chiều dài; đo thời gian **nội bộ** được, không chờ Kinectrics | QĐ 266 L1 mask **đã loại scratch** (chỉ 4 lớp mảng) → phê bình mask chủ yếu áp scratch | ✅ Nhận; ghi chú QĐ 266 không áp scratch |
| 204–221 | Q8: bảng giả thuyết scratch / crushed / broken (hướng · liên tục sợi · biên dạng · hình học); đo liên tục đường sợi, độ lõm biên, số sợi đứt; ít mẫu → `bat_dinh` / đa lớp | K12 | ✅ Nhận — cụ thể hơn Copilot / Grok |
| 223–229 | Q9: 4 trạng thái **đủ bằng chứng · sơ bộ · chỉ mô tả · chưa đủ — báo người**; 2 trạng thái cuối không vào kho mẫu tự động | cột Trạng thái BANG_CHINH (CHỜ REVIEW / TAM / REVIEW / CHUA) chưa theo nghĩa bằng chứng | ✅ Nhận — chuẩn hoá cột Trạng thái |
| 231–262 | Q10: **chỉ review box RF không đo được Recall** (vết RF không đề xuất không bao giờ xuất hiện) → 2 tập: **A** mẫu xác suất phân tầng (điểm · cáp · video · vị trí · ánh sáng) **có lưu xác suất chọn để tính trọng số** · **B** audit **ảnh / đoạn dải cáp ngẫu nhiên** độc lập RF để tìm FN + nền dễ nhầm; 96 mẫu cho ±0,1 (không độc lập → nhiều hơn); khởi đầu **300–500 box + mẫu vùng ngẫu nhiên**; góc / thuôn là feature, không thay nhãn | Trang ALN-282 chỉ có box RF → **thiếu nhánh B**; EXP-100 dùng góc làm thước thay thế | ✅ **Nhận — điểm mới quan trọng nhất** (Copilot / Grok không nêu nhánh B). Lưu ý công người: cần người rà soát (không CVAT — QĐ 192) |
| 264–279 | Q11: lược đồ cột BANG_CHINH 8 nhóm (định nghĩa · đo lường · nền · phân phối · bằng chứng · hiệu chỉnh · quyết định · truy xuất); **phân biệt số đo trên box người / mask / box RF / ROI / nền**; logic ở code có version, mỗi lần chạy ghi version bảng + extractor + ngưỡng | EXP-079 / 081 / 083 | ✅ Nhận — đầy đủ hơn Copilot / Grok |
| 283–299 | Q12: chuyển trọng tâm về KH-1…6 + 1–7; khảo sát thu hẹp; **quy trình khảo sát 8 bước** (chia video **trước** · gom giữ ID · review 3 trạng thái · lớp–nền **và** lớp–lớp · **review lặp mù** đo ổn định · dev / val / test theo video · báo theo vết + video · đạt mới ghi bảng) | ALN-278 quy trình 6 bước thiếu chia video trước, review lặp, lớp–lớp ngay | ✅ Nhận — thay quy trình 6 bước |
| 301–328 | Thứ tự: **P0** khoá B3 + **truy vết mất vết theo từng vết** (ghi bước đầu tiên làm mất: không sinh box · ngưỡng · NMS · top-K · dải cáp · gộp sai · sai hình) + kiểm lại 96–98 % → vùng dày đặc sau khi người đánh dấu, tách ROI → bổ sung đáp án + hard negatives từ ALN-282, **không nới top-7 trước khi biết box bị loại là gì** · **P1** khảo sát scratch + deposit trước · E3 một lần (ghi giới hạn) · **đo thời gian CVAT sớm** | EXP-046A / 053 đã truy vết trên B0 (NMS IoMin mất nhiều nhất) | ✅ Nhận — việc 1 (truy vết B3) **máy tự làm được, dùng dự đoán đã lưu, không cần người** |
| 336–349 | Q13: **10 nguy cơ** (rò video · rò kho RAG · rò ngưỡng · chọn mẫu theo nhãn · đếm box thay vết · 1 lớp ↔ nền · box / mask khác vùng · GT thiếu · sửa tiêu chí sau kết quả · **3 seed ≠ nhiều video**) + **`bat_dinh` làm đẹp số** → báo riêng tỉ lệ; "tập test đã xem để sửa luật không còn là test" | trùng G1 Grok, thêm 5 | ✅ Nhận — danh sách kiểm tự lừa đầy đủ nhất |
| 351–374 | Q14 (a): bảng so RAG đúng số (F1 giảm, @0,5 cả P và R giảm); "báo nhầm khung lành = 0" chưa đủ nếu không biết số khung; **thiết kế kiểm RAG 8 bước** (gom theo video + defect · chia theo video · loại cả video test khỏi kho · 2 bài toán biết / không biết lớp · TOP_K 1 / 3 / 5) | — | ✅ Nhận — dùng nếu nhóm Hydro muốn kiểm lại |
| 376–400 | Q14 (b)(c): RAG đặc tả không cứu Recall; luồng 5 bước (code đo → tra bảng → đạt / không / sát / thiếu dữ liệu → DINOv2-kNN → đề xuất + lý do / báo người); thứ tự 9 bước (định nghĩa + ảnh neo → quy ước → chia video → đo → lớp–nền / lớp–lớp → ngưỡng dev / val → khoá → kho mẫu + hard negatives → test một lần); abrasion chỉ ảnh neo + báo người | trùng P10 | ✅ Nhận |
| 402–414 | Q14 (d): kho 3 nhóm **dương · hard negative · unknown** (unknown không làm âm); **không lấy âm từ "vùng không có box người"**; TOP_K 1 / 3 / 5 / 10, bắt đầu K = 5 có trọng số khoảng cách + **cờ "ngoài phân phối"** khi hàng xóm quá xa; hard negatives dev không dùng báo P test; **chưa thể ước tăng P** | Grok đề xuất kho rác gồm "cửa sổ nền sạch" — GPT cảnh báo nguồn âm giả | ✅ Nhận — sửa G4: cửa sổ nền chỉ dùng khi đã được review |
| 418–446 | **3 việc ngay:** (1) truy vết RF + khoá B3 (đầu ra: bảng theo vết, vết mất ở bước nào) · (2) sửa thước LineVue + kho hard negatives (review phân tầng + audit FN ngẫu nhiên + phân loại FP + `bat_dinh`) · (3) sinh vùng từ RF + vùng dày đặc (40 ảnh đánh dấu · Gabor / ridge + nối mảnh · ROI riêng · so B3) | — | ✅ Nhận |
| 449–453 | **Chưa nên:** train RF-DETR thêm · khảo sát đồng loạt 9 lớp · bảng lọc box trước khi kiểm Recall thô · RAG ảnh GPT vận hành · số box / ảnh làm mục tiêu riêng | EXP-049–051 / 063 (train không thắng) | ✅ Nhận cả 5 |
| 456–462 | **7 điểm kế hoạch đang sai** (khảo sát toàn bộ trước pipeline · chuẩn chung Hydro + LineVue · bảng lọc rác · 10.249 box làm thước · 1 box vùng làm defect · mask IoU 0,45 · RAG ảnh làm bằng chứng) | — | ✅ 6 / 7 nhận; "mask IoU 0,45" chỉ đúng với scratch (QĐ 266 đã loại scratch) |
| 468–472 | Thông tin còn thiếu: REF-018 xlsx thật · kết quả ALN-282 · truy vết RF từng bước · protocol + Class Card mới · thời gian CVAT | có sẵn: REF-018 V2 xlsx · REF-016 / REF-017; **chưa có:** ALN-282 (Andy chưa review) · truy vết B3 · thời gian | ✅ có thể gửi đợt 2 |
| 477 | Đề nghị rà tiến độ hằng tuần | ngoài phạm vi | — |

**GPT sửa Claude ở 3 chỗ:** (1) "96–98 %" là proposal coverage chưa kiểm trên B3 · (2) "đáp án thiếu 22 %" không được suy ra P thật cao hơn · (3) box vùng dày đặc không được tính như defect box (iscrowd).

## 3. So sánh các báo cáo (Copilot ↔ Grok ↔ GPT)
| Điểm | Copilot | Grok | **GPT** | Kết luận |
|---|---|---|---|---|
| Thứ tự đầu tư | pipeline trước | KH-1…6 + 1–7 trước | **P0 truy vết mất vết B3** → thước + hard negatives → vùng | **Đồng thuận 3 / 3**; GPT cho bước đầu cụ thể nhất |
| 96–98 % RF thô | dùng làm tiền đề | dùng làm tiền đề | **phải kiểm lại** (proposal coverage) | theo GPT |
| Vai trò bảng | V1 · V2 · V4 | V1 · V4; V2 yếu | chuẩn giải thích + feature contract; model nhẹ kết hợp | theo GPT / Grok |
| Ngưỡng "là lỗi" | logistic | luật đơn giản | **định nghĩa + ảnh neo trước**; so luật · logistic · RF | theo GPT |
| Vùng dày đặc | box vùng + đa nhãn | box vùng + đa nhãn, iscrowd | **ROI review tách defect box**, không iscrowd | theo GPT (cần QĐ) |
| Thước LineVue | ≥ 30 vết / lớp | 40–60 box, phân tầng | **2 nhánh: mẫu xác suất có trọng số + audit vùng ngẫu nhiên tìm FN**; 300–500 box | theo GPT |
| Scratch | Frangi + skeleton | Gabor + **trừ vân FFT** | Gabor / ridge / Hessian; **FFT chỉ đối chứng**; góc là đặc trưng | EXP-101 theo GPT (FFT phụ) |
| Kho mẫu kNN | — | rác + cửa sổ nền sạch, K 3–5 | dương · hard neg · **unknown**; không âm từ vùng không box; K 5 + cờ ngoài phân phối | theo GPT |
| Tự lừa | — (bỏ Q13) | 5 điểm | **10 điểm + bat_dinh** | theo GPT |
| Ước lượng chỉ số | không | có, không căn cứ | **V3 / "chưa thể ước lượng"** | GPT trung thực nhất |
| Độ đủ / định dạng | 13 / 14 | 14 / 14 | 14 / 14 + chưa nên + đang sai + thiếu gì | GPT > Grok > Copilot |

**So sánh cũ (Copilot ↔ Grok, giữ để tra):**
| Điểm | Copilot | Grok | Kết luận |
|---|---|---|---|
| Thứ tự đầu tư | KH-1…6 / pipeline trước | KH-1…6 + 7 việc RPT-042 trước | **Đồng thuận 2 / 2** |
| Vai trò bảng | V1 · **V2 (ROI cao nhất)** · V4; không V3 | V1 · V4; **V2 yếu**; không V3 | V2: theo Grok (bằng chứng 29 % nền) |
| Rác | hard negatives → verifier → bảng | hậu xử lý sau RF trước; train lại hiệu quả thấp hơn | theo Grok (EXP-049–051) |
| Ngưỡng "là lỗi" | logistic 5 đặc trưng, 20 / 20 | luật đơn giản, 30–40 / 30–40 | thử cả hai, chọn bằng giữ-1-video |
| Scratch | Frangi + skeleton + nối mảnh | Gabor / ridge + trừ vân sợi + nối mảnh | cùng họ lọc theo hướng → EXP-101 so cả hai |
| Cỡ mẫu L1 | ≥ 30 vết độc lập / lớp | 40–60 box / lớp, lấy theo tầng | dùng cả hai |
| RAG | đặc tả (code đo + luật) | đặc tả khi có vùng đo; kho rác TOP_K 3–5 | đồng thuận |
| Định dạng / độ đủ | 13 / 14, thiếu rủi ro / cách kiểm | 14 / 14, đủ định dạng (số ước là suy đoán) | Grok đầy đủ hơn |

**Copilot ↔ phiếu (giữ lại):**
- **Đồng ý với phiếu:** P2 (lọc theo hướng), P5 (box vùng), P6 (few-shot), P10 (RAG đặc tả nội bộ), thứ tự "định nghĩa → đo → tra chuẩn".
- **Bổ sung đáng giá:** skeleton + nối mảnh cho scratch · logistic thay luật cứng · ≥ 30 vết độc lập / lớp để khoá L1 · 4 cột mới cho BANG_CHINH · KPI xoá / ảnh 1,44 → 0,70.
- **Phản bác chính (đúng hướng):** thứ tự đầu tư — **sửa nguyên nhân đã chứng minh trong pipeline (giữ / bỏ box, rác bụi / mốc, vùng dày đặc, đáp án thiếu) trước, khảo sát đặc tính lớp sau.** Trùng câu hỏi Q12 phiếu đặt ra và đánh giá RPT-044 §6.
- **Điểm yếu:** không biết / không dùng bằng chứng hard negatives + verifier đã thất bại; trộn hai phép đo 29 % và 43 %; đọc nhầm KH-4; bỏ Q13 và Q14 (a)(d); không ước chỉ số.

## 4. Phương án tốt nhất + kế hoạch (Claude đề xuất sau Copilot + Grok + **GPT**)
**Sau GPT — kế hoạch tổng hợp 3 / 3 nguồn (thay bản §4 cũ bên dưới khi Andy duyệt):**
| Ưu tiên | Việc | Ai / nguồn lực | Đầu ra bắt buộc | Nguồn ý |
|---|---|---|---|---|
| **P0-1** | **Khoá B3 (sha cấu hình) + truy vết mất vết theo từng vết** trên pilot OOF + Q4: RF thô → ngưỡng → NMS / top-7 → dải cáp → nối mảnh → box cuối; ghi bước đầu tiên làm mất mỗi vết; **kiểm lại "96–98 %"** (proposal coverage, IoU, vết duy nhất) | Claude · CPU · 0 USD · dự đoán đã lưu — **không cần người** | bảng theo vết | GPT việc 1 (EXP-046A / 053 làm trên B0) |
| **P0-2** | **Đo thời gian thao tác** (xoá · chỉnh · vẽ · xác nhận · bat_dinh) trên một lô Stage 1 cố định | người gán (Kinectrics hoặc nội bộ) + log CVAT đã có | tỉ lệ vẽ / xoá thật (thay giả định 1,7) | GPT / Grok |
| **P0-3** | **Thước LineVue 2 nhánh:** (A) review 300–500 box RF lấy mẫu phân tầng có lưu xác suất chọn, 3 trạng thái · (B) **audit đoạn dải cáp ngẫu nhiên** tìm vết RF bỏ sót + nền dễ nhầm; tách kho hard negative khỏi tập đo | Andy / người gán trên trang ALN-282 (không CVAT); Claude sửa trang thêm nhánh B + trạng thái `bat_dinh` | tập có nhãn · kho hard negative · tập FN độc lập | GPT Q10 · Grok G3 |
| **P0-4** | **Chấm E3 một lần** với B3 đã khoá — ghi giới hạn "cùng video train" | Claude sau KH-1 | số nghiệm thu L1 | cả 3 |
| P1-1 | Vùng dày đặc: **ROI review tách defect box** (cần QĐ sửa cách chấm REF-016 V8); K / X từ 40 ảnh cắt sau khi người đánh dấu | Andy đánh dấu 40 ảnh · Claude | so B3: R theo vết · thao tác | GPT Q4 |
| P1-2 | EXP-101 Gabor (v0.2: góc là đặc trưng, FFT phụ) — thước đường tâm + 2 đầu vết nếu có người đánh dấu | Claude · CPU | độ phủ vết · số đoạn · vết giả | GPT Q2 · Grok · Copilot |
| P1-3 | Định nghĩa "là lỗi" (EXP-047): **ảnh neo 4 nhóm do Andy chốt trước** → so luật · logistic · Random Forest, chia theo video | Andy chốt ảnh neo · Claude | ngưỡng định nghĩa ≠ ngưỡng model | GPT Q5 |
| P2 | Bảng: lược đồ cột 8 nhóm + trạng thái 4 mức bằng chứng; khảo sát theo **quy trình 8 bước** chỉ scratch + deposit; DINOv2-kNN kho 3 nhóm + cờ ngoài phân phối | Claude | — | GPT Q9 / Q11 / Q12 / Q14d |
| **Chưa làm** | train RF-DETR thêm · khảo sát đồng loạt 9 lớp · bảng lọc box trước khi kiểm Recall · RAG ảnh GPT vận hành · lấy số box / ảnh làm mục tiêu riêng | — | — | GPT §4 |

**Bản §4 sau Copilot + Grok (giữ để tra):**
**Sau Grok:** giữ nguyên thứ tự P0 (2 / 2 tư vấn đồng thuận); sửa P1: lọc rác **ưu tiên hậu xử lý sau RF + ngưỡng định nghĩa** trước train lại có hard negatives; EXP-047 so **luật đơn giản ↔ logistic**; scratch: **EXP-101 điều tra Gabor (+ Frangi đối chứng)** theo yêu cầu Andy Tin #1279 — README DRAFT. Thêm việc: đo sớm tỉ lệ thời gian xoá / vẽ / chỉnh; kiểm trang ALN-282 có phủ pilot / Q4.
Thứ tự (mỗi bước README riêng, Andy duyệt — QĐ 109):
1. **P0 — KH-1 → KH-6:** Andy quyết B3 làm nháp Stage 1 (ALN-268) → chấm **một lần** B3 trên E3 (ALN-030) = số chính thức.
2. **P0 — Nhãn LineVue thật từ trang review ALN-282** (thay "GT completion" mà không giao CVAT): cho cả (a) bổ sung vết đáp án thiếu, (b) mẫu âm bụi / mốc có nhãn, (c) thước gọi lớp.
3. **P0 — KH-2 vùng dày đặc** (tìm K theo luật V8 có sẵn) trên dự đoán B3 đã lưu.
4. **P1 — Lọc rác B3:** hard negatives / verifier **chấm qua B3** (không qua B0), so B3 cùng thước — rút kinh nghiệm EXP-048 / 049–051.
5. **P1 — EXP-047 hoàn chỉnh** (chấm đen · abrasion · scratch nhỏ) bằng logistic giữ-1-video.
6. **P2 — Bảng đặc tính:** thêm 4 cột Q11; dùng cho gọi lớp + RAG đặc tả sau RF; khảo sát ALN-278 **tiếp ở nhịp thấp** (scratch LineVue theo Frangi + skeleton khi có nhãn ALN-282).

### 4a. BẢN LƯU — tư vấn tốt nhất của Copilot + Claude đề xuất (Andy Tin #1278 "lưu lại"; **đã lưu, CHƯA phải QĐ** — chờ §4b)
**Tư vấn tốt nhất của Copilot (đã đối chiếu số đo, nhận):**
| # | Ý | Vì sao nhận (bằng chứng) |
|---|---|---|
| C1 | **Sửa nguyên nhân đã chứng minh trong pipeline trước, khảo sát đặc tính lớp sau** | RF thô chạm 96–98 % vết (proposal coverage, **chưa kiểm trên B3** — GPT); EXP-053 (B0): 55 vết → thô 54 → sau luật 21; KH-1…6 chưa làm (RPT-044) |
| C2 | Tách 2 bài toán: **Detect** (R, R tâm, vết sót) ↔ **Define + Classify** (P, xoá / ảnh, P lớp, công người); bảng đặc tính không giúp được Detect | B3 R 0,38; bảng chỉ có tác dụng sau khi box đã có |
| C3 | Bảng đặc tính = **gọi lớp (V1) + lọc rác (V2) + chuẩn định nghĩa (V4)**; **chưa hứa khách mới (V3)** | EXP-095 0 / 8 chéo nguồn · EXP-097 bỏ-1-cáp P 0,25 |
| C4 | Rác số 1 LineVue = **bụi / mốc** → mẫu âm + verifier, bảng đứng sau RF + verifier | bụi / mốc 43 % rác thật (EXP-045) |
| C5 | Scratch: pixel lệch nền + **Frangi + lọc hướng → skeleton → nối mảnh**; mục tiêu trục / góc / dài, không mask đẹp | EXP-099 / 100 (SAM / M2F hỏng; pixel 69 %) · 62 % số vết "đúng chỗ, sai hình" ở Q4 do vỡ mảnh (EXP-064) |
| C6 | Ngưỡng "là lỗi": **logistic** (dài / sợi · diện tích · tương phản · độ sắc cạnh · phương sai kết cấu), 20 / 20 mẫu khởi động, giữ-1-video | EXP-047 DRAFT |
| C7 | KPI chính = **xoá / ảnh 1,44 → 0,70** + vết sót + (sau này) thời gian / ảnh — hơn là P / R tuyệt đối | QĐ 119 thước = công người |
| C8 | Khoá L1 một lớp cần **≥ 30 vết độc lập** | Hydro bent 15 vết; LineVue ít |
| C9 | BANG_CHINH thêm 4 cột: **độ tin · số nguồn · áp mask / box · trạng thái chuyển (Hydro / LineVue / chung)** | QĐ 262 |
| C10 | **RAG đặc tả** (RF box → đo đặc trưng → tra chuẩn → luật → lớp), không RF → GPT → đoán | nhóm Hydro: tốt nhất = không RAG; GPT không áp được ngưỡng pixel |

**Claude đề xuất (kế hoạch sau Copilot — mỗi bước README riêng, Andy duyệt):**
| Ưu tiên | Việc | Backlog | Chỉ số nhắm |
|---|---|---|---|
| P0-1 | Quyết **B3 làm nháp Stage 1** → chấm **một lần** B3 trên gold E3 | ALN-268 → ALN-030 | số chính thức P / R / F1 + thao tác / ảnh |
| P0-2 | **Nhãn LineVue từ trang review ALN-282** (thay "vẽ lại đáp án" — QĐ 191 / 192): bổ sung vết đáp án thiếu · mẫu âm bụi / mốc · thước gọi lớp | ALN-282 | thước đúng hơn (≈ 22 % box bị xoá — 19 / 85 — là vết thật chưa vẽ) |
| P0-3 | **KH-2 vùng dày đặc** — tìm K theo luật V8 trên dự đoán B3 đã lưu | ALN-243 / 210 | thao tác −≥ 0,18 / ảnh Q4 |
| P1-1 | **Lọc rác B3** (mẫu âm bụi / mốc có nhãn + verifier) — **chấm qua B3**, không qua B0 (rút kinh nghiệm EXP-048 / 049–051 / 083) | ALN-199 / mới | xoá / ảnh 1,44 → 0,70 |
| P1-2 | **EXP-047 hoàn chỉnh**: chấm đen · abrasion · scratch nhỏ bằng logistic giữ-1-video | ALN (EXP-047) | precision · xoá / ảnh |
| P2-1 | Scratch LineVue: Frangi + skeleton + nối mảnh (khi có nhãn ALN-282) | mới | recall @0,5 · góc trục ≥ 80 % |
| P2-2 | BANG_CHINH thêm 4 cột C9; dùng cho gọi lớp + RAG đặc tả sau RF; khảo sát ALN-278 tiếp ở nhịp thấp | ALN-278 / 281 | P gọi lớp ≥ 0,60 (L1) |

### 4c. BẢN LƯU — ý hay của Grok đưa vào dự án (Andy Tin #1281; chưa phải QĐ)
| # | Ý Grok | Vì sao hay (bằng chứng dự án) | Đưa vào đâu |
|---|---|---|---|
| G1 | **5 điểm tự lừa** (Q13): ngưỡng + kiểm cùng video / vết · chữ ký 1 lớp không nền / lớp cạnh tranh · sửa tiêu chí sau khi thấy số · dùng box loãng kết luận "không rõ" · **chỉ so cấu hình liền trước** | Dự án đã mắc 3 / 5: EXP-096 (1 lớp), QĐ 265 / 266 (sửa sau), KHAO_SAT box 0,73 | Mục "Kiểm tự lừa" bắt buộc trong README EXP mới; mọi báo cáo so **cả** 4/11 · B3 · vẽ tay |
| G2 | **Audit 100–150 box B3 bị xoá**, phân loại nguyên nhân, thử **từng bộ lọc riêng** trên Q4 (Q3) | Audit cũ (EXP-045 / 078) làm trên **B0**, chưa trên B3 — rác B3 chưa biết cơ cấu | P1 lọc rác (ALN-289) — làm trước khi chọn bộ lọc |
| G3 | Lấy mẫu review 10.249 box **theo tầng điểm + đa video + vùng nghi**, không chỉ top điểm; 40–60 box / lớp chính (Q10) | giả thuyết (chưa đo): box RF điểm cao thiên về vết dễ → thước lệch | Thứ tự hiển thị / chọn mẫu trang ALN-282 |
| G4 | Kho rác RAG / kNN = **box người đã xoá + cửa sổ nền sạch**, TOP_K 3–5, **kiểm rò theo video**; abrasion luôn báo người (Q14 c / d) | Dùng lại dữ liệu sẵn có (audit + review) | P10 (bảng + DINOv2-kNN) |
| G5 | Báo cáo theo **mức** (đạt một phần / tín hiệu tích cực / chưa đủ) thay vì chỉ ĐẠT / KHÔNG ĐẠT (Q7) | EXP-094 → 100: 4 KHÔNG ĐẠT (096 · 097 · 098 · 100), 2 MỘT PHẦN (094 · 099), 1 "riêng nguồn" (095) — 097 / 099 sau đó ĐẠT L1 khi đổi tiêu chí (T22 / T23) | Khung tiêu chí P8 |
| G6 | **Luật ở code, bảng chỉ dữ liệu + tầng**; thêm phiên bản thước · vùng đo (box / mask / pixel) · KTC · ngưỡng theo cáp · công thức hiệu chỉnh · độ tin (Q11) | Dòng `QUYẾT` scratch trong BANG_CHINH khó test / version | ALN-281 sửa cấu trúc BANG_CHINH + `tieu_chuan.py` |
| G7 | Nhóm 5 hình dạng sợi: **profile vuông góc sợi + lệch đường viền**, thử trên mask Hydro trước (Q8) | K12; crushed `vien` "X, Y CHƯA" | EXP mới cho crushed ↔ broken ↔ scratch |
| G8 | n < 20–25 vết hoặc KTC quá rộng → ghi **"chưa đủ, báo người"**, không ép ngưỡng (Q9) | bent 15 vết → P 0 (EXP-097) | Cột trạng thái BANG_CHINH |
| G9 | **Đo sớm tỉ lệ thời gian xoá / vẽ / chỉnh** — nếu không, mục tiêu "thao tác < 1,83" có thể tối ưu sai hướng | Điểm hoà vốn d ≈ 1,7 (RPT-042) chưa đo; log CVAT Stage 1 đã ghi được thời gian (thử 10 ảnh: 1,97 phút / ảnh) | Thêm vào kế hoạch P0 — đo trên lô Stage 1 kế tiếp (người gán Kinectrics) |
| G10 | Khảo sát đặc tính **phục vụ trực tiếp luật sắp làm** (scratch mảnh · chấm tối · vùng dày đặc), không chạy tách rời (Q12) | RPT-044 §6: hai hướng chưa nối | Thu hẹp ALN-278 theo 3 lớp / vấn đề này |
| G11 | Vùng lẫn loại ở Stage 1: **chấp nhận đa nhãn / báo người**, không cố tách | Detector 1 lớp | KH-2 / P5 |
| G12 | Trừ vân sợi (FFT / mẫu lặp chu kỳ sợi) trước lọc hướng; log-Gabor; NMS + hysteresis; **không PSO khi ít dữ liệu** | rủi ro ridge giả | EXP-101 §3.2b / §3.3 (đã đưa) |
**Không lấy:** các con số "chỉ số tăng ước tính" (suy đoán, không căn cứ đo) · "bổ sung đáp án pilot / Q4 qua trang review" — **chưa kiểm** trang ALN-282 (1.408 ảnh) có phủ ảnh pilot / Q4.

### 4b. Cần Andy quyết — **ĐÃ THAY bằng §0A.5** (giữ để tra)
1. Có nhận hướng chính của Copilot — **ưu tiên P0 pipeline (KH-1 / KH-6 / ALN-282 / KH-2) trước khảo sát đặc tính** — không? (Claude đề xuất: nhận.)
2. KH-1 (ALN-268): B3 làm nháp Stage 1?
3. ~~Chờ GPT rồi mới quyết~~ — GPT đã có (13/11): 3 / 3 nguồn đồng thuận thứ tự. Duyệt bảng kế hoạch tổng hợp §4 (P0-1 … P2)?
5. QĐ sửa cách chấm vùng dày đặc: **ROI review riêng, không tính như defect box** (GPT Q4, phản bác REF-016 V8 iscrowd)?
6. Việc P0-1 (truy vết mất vết B3, máy tự làm, 0 USD) — cho viết README?
4. Duyệt README EXP-101 (Gabor) — ghi chú: cả 2 tư vấn xếp scratch / lọc theo hướng sau P0 (Copilot P2 · Grok bậc 3).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
| Ý | Lý do |
|---|---|
| "GT completion" làm bằng vẽ lại đáp án | QĐ 191 bỏ vẽ mù · QĐ 192 không giao CVAT cho Andy → chỉ qua trang review máy đề xuất (ALN-282) |
| Hard negatives / verifier làm lại y như cũ | Đã thử (EXP-048 / 049–051 / 083) chưa thắng; chỉ làm lại khi chấm qua B3 và có mẫu âm có nhãn |
| "k = 5 tốt nhất" làm căn cứ | suy đoán, cần EXP ALN-277 đo |

## 6. Việc tiếp theo
- ~~Andy gửi gói cho GPT / Grok~~ — xong 13/11 (§2c, §2d).
- Andy quyết 5 câu §0A.5 → Claude ghi QĐ + viết README W1 (và W4 nếu duyệt KH-1).
- Gửi GPT đợt 2 (GPT hỏi, dòng 468–472): REF-018 V2 xlsx · trạng thái ALN-282 · kết quả W1 (khi có) · REF-016 / REF-017.
- Hỏi lại Copilot (dán `GUI_AI_DA_TU_VAN.md` không cần): Q13 điểm mù · Q14 (a) kiểm rò RAG nhóm Hydro, (d) kho mẫu rác / TOP_K · ước chỉ số tăng cho 3 việc ngay.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.8 | 2026-11-13 | Andy Tin #1288 "rà chi tiết kỹ, không bỏ số": §0A.6 rà soát 12 chỗ (R1–R12) — sửa 62 % · 22 % · B0 / B3 · EXP-083 ↔ 084–087 · L4 ↔ B3 · "7 EXP" · ghi đủ số bằng chứng · ghi ai đặt ngưỡng · giả thuyết · sha 2 tệp Gabor · tiêu đề / trạng thái / §4b / §6; sửa cùng lượt phiếu (v0.8), REF-013 (v2.3), RPT-044 (v0.2) |
| v0.7 | 2026-11-13 | Andy Tin #1287 "ghi vào báo cáo tổng hợp toàn bộ tư vấn làm bảng so sánh phân tích và đề xuất claude theo hướng cuối cùng, giải pháp chi tiết": §0A — bảng so sánh 18 chủ đề × 3 nguồn + bằng chứng + Claude chốt · phân tích 5 lý do · hướng cuối cùng "B3 + sửa theo bằng chứng" + kiến trúc đích · 10 việc W1–W10 (đầu vào · cách làm · đầu ra · cổng · ai · phụ thuộc) · không làm · thứ tự · quy tắc dừng · checklist tự lừa · 5 câu Andy quyết (gồm RAG đặc tả chi tiết W9) |
| v0.6 | 2026-11-13 | Andy Tin #1283 "ghi vào báo cáo phần tư vấn tốt nhất": §0 bản lưu — hướng chính · 12 ý tốt nhất · chưa nên làm · 3 việc ngay · Claude nhận sai (chưa phải QĐ) |
| v0.5 | 2026-11-13 | Andy Tin #1282 "gpt chi tiết hơn từng dòng phân tích": lưu nguyên văn GPT (477 dòng) · §2d phân tích theo dòng (kiểm lại 3 phép tính) · GPT sửa Claude 3 chỗ · §3 so 3 nguồn · §4 kế hoạch tổng hợp P0-1…P2 + chưa làm · §4b câu 3 / 5 / 6 |
| v0.4 | 2026-11-13 | Andy Tin #1281 "grok có những ý hay nào đưa vào dự án": §4c bản lưu G1–G12 (nơi đưa vào) + không lấy |
| v0.3 | 2026-11-13 | Andy Tin #1279 "đây phân tích grok": lưu nguyên văn Grok · §2c đối chiếu Q1–Q14 + 3 điểm thiếu + 3 việc ngay · §3 so sánh Copilot ↔ Grok · §4 sửa P1 theo Grok · §4b thêm câu 4 (EXP-101 Gabor) |
| v0.2 | 2026-11-13 | Andy Tin #1278 "lưu lại tư vấn tốt nhất của (Co)pilot + Claude đề xuất": §4a bản lưu C1–C10 + kế hoạch P0 / P1 / P2 (chưa phải QĐ) |
| v0.1 | 2026-11-13 | Andy Tin #1275 "copilot đã rõ yêu cầu chưa? phân tích sâu đưa vào báo cáo tổng hợp tư vấn": lưu nguyên văn Copilot · đánh giá hiểu yêu cầu · đối chiếu Q1–Q14 với số đo · phương án sau Copilot · 3 câu chờ Andy |
