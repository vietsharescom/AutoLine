# Phiếu xin tư vấn — Thử nghiệm: "đặc tính kỹ thuật" có giúp máy tìm + gọi tên lỗi cáp và giảm công người gán nhãn không? (LineVue, Stage 0)
Bản gửi rút gọn của ALN-CONS-077 v0.3 (2026-11-17) — giữ đủ nội dung chính, bỏ phần lặp. **Đây là bản DÁN cho AI tư vấn** (thay cho dán §1 phiếu đầy đủ); nội dung đồng bộ với phiếu đầy đủ. Đính kèm: **sơ đồ thử nghiệm** `so_do_thu_nghiem.png` · **README thiết kế hiện có** (EXP-141 v0.1).
Ký hiệu: **V0** đã đo / kiểm trên dữ liệu dự án · **V3** ước lượng của chúng tôi.

---

## 0. Bối cảnh + mục đích
**Dự án AutoLine:** hệ thống **gán nhãn trước** cho ảnh lỗi dây cáp điện cao thế (robot quay video dọc cáp). Máy vẽ sẵn box + tên lỗi, người chỉ xác nhận / sửa. **Thước đo cuối = công người giảm bao nhiêu** (giây / ảnh, thao tác). Một người làm (không phải chuyên gia lỗi cáp) + trợ lý AI; GPU cục bộ RTX 2060, không GPU đám mây.

**Trước đây** đã thử hai nguồn: Hydro (CableInspect-AD, công khai, có box / mask chuyên gia) và LineVue (khách). Ngưỡng lấy từ LineVue không dùng được cho Hydro (7 / 70 box vượt); pipeline chung 2 nguồn quá nhạy (69 / 70 box gọi là lỗi — do nền lấy trong cùng ảnh và mốc p90, không phải do chuẩn hoá z); vết hai nguồn khác cỡ (scratch trung vị 2,11 sợi vs 0,35 sợi). → **Giai đoạn hiện tại chỉ làm LineVue.** Câu hỏi dưới đây chỉ về LineVue.

**Thử nghiệm này muốn trả lời:** bộ **Technical Specification** (đặc tính kỹ thuật) đã khảo sát từ đặc tính lỗi + đặc tính dữ liệu **có giúp máy** (RF-DETR · SAM 3 · bộ gọi lớp · GPT) **tìm lỗi, gọi tên lỗi, nhắc người xem kỹ** — và tổng lại **người tiết kiệm công** không. Việc nào "không giúp" thì bỏ đặc tính ở việc đó.

**Lớp lỗi LineVue (giai đoạn này):** LONG_SCRATCH (xước dài) · ABRASION (mài mòn sáng, phá vân, thành cụm) · DEPOSIT (bám bẩn / đốm tối) + OTHER ("khác → người xem").

---

## ① Dataset đầu vào + điểm đặc biệt (V0 — đếm trên kho)
| Mục | Giá trị |
|---|---|
| Nguồn | khách LineVue (riêng); ảnh JPG trích từ video robot |
| Số ảnh · cỡ | **2.241 ảnh** · 1,05 GB · đa số **1920 × 1080** |
| Nhãn khách | chỉ **thư mục cả ảnh**: `anomaly` 1.250 · `good` 991 — **không box, không mask, không tên lớp** |
| Nguồn ảnh | 13 video `new_inspection_*` · 4 video `old_old_video_1–4` · 1 thư mục ảnh lỗi cũ (39 ảnh) |
| Loại cáp | A / B / C — bề rộng 1 sợi 69 / 56 / 44 px; phần lớn là cáp A |

**Ảnh theo video × thư mục:**
| Video | anomaly | good | Ghi chú |
|---|---|---|---|
| new_inspection_04 · 05 · 15 · 19 · 29 · 40 | 79 · 38 · 9 · 198 · 138 · 61 | 94 · 110 · 110 · 86 · 117 · 77 | có cả hai |
| new_inspection_20 · 22 · 46 · 47 · 49 | 252 · 107 · 11 · 73 · 22 | 0 | **chỉ anomaly** |
| old_old_video_1 · 2 · 3 · 4 | 0 | 73 · 65 · 40 · 22 | **chỉ good** (gồm cáp B / C) |
| new_inspection_09 · 14 | 103 · 120 | 91 · 106 | **để riêng** (đo công / Gold) — loại khỏi thử nghiệm |

**Tập dùng trong thử nghiệm:**
| Tập | Vai trò | Số |
|---|---|---|
| `X140F` | **máy chạy cả bộ** — đã lọc khung gần trùng (dHash ≤ 20) + gom cụm khung, đã loại tập Gold / đo công / kiểm định | **917 ảnh** (good 590 · anomaly 327) · 6.166 box nháp |
| `X141` | **người chấm** — chọn từ X140F, seed cố định, 2 ảnh / video × 10 video (8 cáp A · 1 B · 1 C), ≈ 11 good · 9 anomaly, khoá sha trước khi ai xem | **20 ảnh** (~140 đề xuất) |
| Loại khỏi mẫu | ảnh lượt 1 / 2 cũ + cụm khung · 120 ảnh mốc đã xem · 185 ảnh đã học bộ gọi lớp | — |
| Nhãn ra | `CA-LV-x141` — hiệu chỉnh, **không train**, không phải Gold | — |

**Đặc biệt (ảnh hưởng thiết kế):**
1. **Không có nhãn vết** — mọi số đo vết lấy từ người chấm trong thử nghiệm.
2. **Thư mục trùng với video** (5 video chỉ anomaly, 4 video chỉ good) → so theo thư mục dễ học "video nào" → mọi so sánh **chia / bootstrap theo video**.
3. **Cáp B / C chỉ có trong video toàn good** → không tách được ảnh hưởng loại cáp với good / anomaly.
4. **Khung liền nhau gần trùng** → không chia ngẫu nhiên theo ảnh.
5. **Vết rất mảnh** (scratch trung vị 0,35 sợi ≈ 15–24 px) · nhiều **loá, bụi, mép cáp** dễ nhầm lỗi.
6. **Ảnh good vẫn có vết** to ngang ảnh anomaly — "có vết" ≠ "là lỗi"; thư mục chỉ tách được DEPOSIT (AUC 0,74), không tách SCRATCH (0,58) / ABRASION (0,49) ở mức vết → ranh giới lỗi phải lấy từ **người chấm từng box**.
7. 917 ảnh **đã được đo** ở thử nghiệm trước → mẫu không độc lập như video mới.

---

## ② Technical Specification là gì + đã thử gì
**Là gì** (Sổ đặc tính V3, máy sinh từ YAML — tên gọi trong hệ thống):
| Tên | Là gì |
|---|---|
| **A · Defect Specification** | định nghĩa lớp + dấu hiệu + không nhầm với |
| **B · Annotation Specification** | quy ước vẽ box |
| **C · Machine Specification** | 70 đặc tính máy đo theo `feature_id` (48 đã đo, 22 ứng viên) — "mắt của máy" |
| **D · Decision Specification** | đặc tính được dùng vào hành động nào: gắn cờ / xếp hạng / gợi lớp (mới là khung) |
| **E · Feature Dictionary** | công thức đo từng `feature_id` |
| **Feature Engine** | phần chạy đo (code) |
| **Class Card** · **Feature Card** | mô tả lớp (chung) · số đo của từng box — đưa GPT / người xem | Thêm: **hồ sơ cáp** (px / sợi → mọi số đo theo đơn vị sợi) · **Class Card** (mô tả lớp, cho GPT) · **Feature Card** (số đo của từng box, cho GPT / người xem).

**Chuỗi hiện dùng 17 số đo / vết** (vết so vành 1 sợi): ΔL* tb / p10 / p90 · tỉ lệ tối / sáng · a* b* C* · nhám · **năng lượng cạnh** · hướng vân (structure tensor: độ nhất quán + lệch hướng) · chấm · dải tối · rộng / dài / diện tích (sợi).

**Luật khoá tạm (QĐ 372):** (1) **là lỗi** nếu cạnh vết − vành ≥ 88 → chỉ gắn cờ / xếp hạng, không ẩn / xoá; (2) **gọi lớp** = logistic (DINOv2-small + 17 số đo) + chặn ABRASION (không sáng & ΔL* ≤ −8 → DEPOSIT, còn lại SCRATCH); (3) **ABRASION theo vùng sáng** (mật độ ≥ 0,13 / cửa sổ 3 × 3 sợi, vùng ≥ 2 sợi², bỏ loá chung > +5 L*, bỏ sát mép ≤ 0,15 sợi).

**Lệch đã biết giữa Sổ và máy đang chạy** (máy đối chiếu từng số YAML ↔ code, 17/11): 17 ngưỡng / tham số — **10 khớp nhưng viết cứng trong code** (L1: sửa Sổ, máy không đổi) · **3 tham số ẨN** có trong code đã ra kết quả "khoá" nhưng không có trong Sổ: **px / sợi cố định 69,3 (cáp A) cho mọi ảnh** ở luật ABRASION vùng → cáp B / C (56 / 44) bị đo sai thang · **ngưỡng phá vân coh = 1,0 → lọc theo vân thực tế TẮT** · co mask dải cáp 15 px · 3 số cũ · 1 cờ đọc bảng đặc tả cũ (L2) · L3 phần D chưa có số. → **Nhánh "có đặc tính" phải đọc ngưỡng từ Sổ**, nếu không thì không phải đang kiểm Sổ.

**Đặc tính tham gia ở đâu (để hiểu đúng "giúp detect"):** **sinh box** do RF-DETR + NMS IoU 0,5 + giữ box trong dải cáp + top 7 — ngưỡng nằm trong cấu hình nháp, **đặc tính KHÔNG tham gia**. Đặc tính chỉ (a) gắn cờ "là lỗi" / xếp hạng box đã có, (b) đổi lớp, (c) **tạo thêm box vùng ABRASION** (chỗ duy nhất đặc tính sinh box). **Structure tensor không là ngưỡng lọc** (đã thử, không tách abrasion đúng / sai) — chỉ là đầu vào bộ gọi lớp; trọng số bộ gọi lớp nằm trong tệp model, không nằm trong Sổ.

**Đã thử (V0):**
| Thử nghiệm | Kết quả | Giới hạn |
|---|---|---|
| **Gọi lớp có / không đặc tính** (bỏ-1-video) | macro-F1: chỉ DINOv2 **0,669** · DINOv2 + 17 chỉ tiêu 0,696 · **chỉ 17 chỉ tiêu 0,699** · GPT 0,46–0,47 | đặc tính ngang / hơn nhẹ DINOv2 (KTC chồng), hơn GPT rõ; 1 người chấm |
| GPT gọi tên: Class Card vs + Feature Card (222 box) | +0,084 (0,36 → 0,45; KTC [0,001–0,211]) · GPT gọi "không phải lỗi" **47–57 %** lỗi thật | GPT hiện tắt |
| Recall nháp RF-DETR so vết người vẽ | R@IoU 0,3 = **0,53 / 0,52** | sót gần nửa vết |
| Stage 0 lượt 1 (20 ảnh) | 83 % đề xuất là vết thật · 47 s / ảnh · đổi lớp 28 / 95 · **2 cờ đặc tả cũ sai 19 / 22** | chấm "có vết", chưa dùng đặc tả hiện hành |
| Stage 0 lượt 2 (20 ảnh) | 27 % là lỗi theo chuẩn khách · 34,9 s / ảnh · cờ "nghi nặng" (cỡ): có cờ đúng **40 %** vs không cờ **25 %** | không so thẳng lượt 1 |
| Luật cạnh ≥ 88 trên lượt 2 (118 box) | bắt 27 / 32 (84 %) · nhầm 23 / 86 (27 %) · AUC 0,85 · **mức đoán bừa 73 %** | chọn ngưỡng + chấm trên cùng lô → lạc quan |
| Luật cạnh ≥ 88 mức cả ảnh | không tách (AUC 0,54) | chỉ có nghĩa ở mức box |
| ABRASION theo vùng | 1 / 2 đúng · 0 / 6 sai | mẫu rất nhỏ |
| SAM 3 mask từ box (Hydro) | IoU trung vị 0,17–0,59 theo lớp (scratch 0,22) | LineVue không có mask chuẩn |
**Chưa có lần nào chạy đủ chuỗi đặc tả hiện hành trên ảnh mới.**

---

## ③ Pipeline thử nghiệm (xem sơ đồ đính kèm — số "ô" = ô trong lưu đồ kiến trúc của dự án)
**Làm sạch / EDA** (đã làm, dùng lại): lọc khung gần trùng · gom cụm · loại tập dành riêng · khoá sha.
**Chuẩn hoá: KHÔNG cắt / xoay / đổi cỡ cả ảnh** — RF-DETR chạy ảnh gốc. Chỉ tách **dải cáp** để giữ box trong cáp và đo bề rộng → loại cáp → đơn vị sợi. SAM 3 tự crop + zoom trong box.

| # | Công đoạn | Ô | Model / công cụ | Nhánh |
|---|---|---|---|---|
| B1 | tìm dải cáp | 02b | Qwen tìm box cáp → **SAM 3** mask | chung |
| B2 | hồ sơ cáp → px / sợi | 09 | đo bề rộng dải | chung |
| B3 | tìm box | 10 · 13 | **RF-DETR 1 lớp** (khởi tạo trọng số Hydro, train nhãn pilot LineVue) · NMS · giữ box trong dải · hiện top 7, không xoá box | chung |
| B4 | tách vết trong box | 14 | **SAM 3** crop + zoom | chung |
| B5 | đo 17 đặc tính | 14 | code pixel | **N1** |
| B6 | gọi lớp | 17 | N0: DINOv2 + logistic (chỉ ảnh) · **N1: + 17 đặc tính + chặn ABRASION** | cả hai |
| B7 | là lỗi? | 17 | **N1:** cạnh ≥ 88 → gắn cờ / xếp hạng · N0: không cờ, thứ tự theo điểm RF | N1 |
| B8 | ABRASION theo vùng (+ tìm chỗ RF sót) | 11 · 17 | luật pixel | **N1** |
| B9 | GPT tìm thêm / gọi tên | 12 · 16 | **TẮT** — chỉ bật nếu đổi cách đưa đặc tính (tốn tiền, cần duyệt) | — |
| B10 | người chấm | 25 | trang verify (dưới) | gộp N0 ∪ N1 |
Máy chạy cả 917 ảnh (chỉ báo phân bố); người chấm 20 ảnh.

**Quy trình ĐANG CHẠY THẬT hôm nay vs thiết kế đích** (ô = lưu đồ kiến trúc; để thấy thử nghiệm này nối gì):
| Ô | Việc | Phần đặc tả dùng | Đang chạy thật? |
|---|---|---|---|
| 01–03 | ảnh vào kho, kiểm sha, gán vai trò **theo video** (phát triển / hiệu chỉnh / đo công / Gold) | — | ✅ sổ đăng ký dữ liệu |
| 02a · 04–07 | chọn lô: loại ảnh dành riêng + cụm khung, lọc gần trùng, khoá sha | — | ✅ script chọn lô |
| 02b | chuẩn hoá: Qwen tìm cáp → SAM 3 mask dải cáp | DT02 chuẩn ảnh | ✅ |
| 09 | hồ sơ cáp | Machine Spec (hồ sơ cáp) | ⚠️ **bản đơn giản** — chỉ loại cáp theo bề rộng; chưa so hồ sơ nền (MATCH / NEAR / COLD_START) |
| 10 · 13 | RF-DETR tìm box, top 7, không xoá | — | ✅ |
| 11 | **pixel tìm chỗ lệch nền mà RF sót** | Machine Spec | ❌ **chưa chạy** (chỉ có bản riêng ABRASION vùng) |
| 12 | **GPT Discovery** (GPT tự khoanh box) | Class Card | ❌ tắt, chưa thử |
| 14 | SAM 3 tách vết + **đo đặc tính** | Machine Spec + Feature Dictionary (qua Feature Engine) | ⚠️ chạy bằng **script thử nghiệm, chạy tay**, chưa nối vào pipeline |
| 15 · 16 | Feature Card → **GPT gọi tên** | Feature Card + Class Card | ❌ tắt (đã thử, không đạt) |
| 17 | gọi lớp máy + gắn cờ "là lỗi" | Machine Spec + Defect Spec + Decision Spec + ngưỡng QĐ 372 | ⚠️ script tay; **phần gộp ý kiến GPT ↔ máy (Decision Policy) chưa code** |
| 18–24 | mức tự động L1 / L2 / L3 (điền sẵn lớp · review · tự chấp nhận) | Decision Spec | ❌ chưa |
| 25 | người xác nhận / sửa, đo giây | Defect Spec + Annotation Spec | ✅ trang verify |
Tóm lại: đặc tả hôm nay dùng ở ô **09 · 14 · 17 · 25**; ô **11 · 12 · 15 · 16 · 19** chưa dùng. **Thử nghiệm này (T52) nối ô 14 → 17 vào pipeline bằng module đọc ngưỡng từ Sổ**, và thêm nhánh đối chứng N0. Quy trình chuẩn đã duyệt cho cold start = **7 bước** (nhận data · so hồ sơ nền · thẻ lớp + prompt · chọn 3 tập trước khi xem · nháp RF + pixel · người xác nhận có log giờ · cổng good enough trên Gold) — bước so hồ sơ nền và pixel tìm vùng mới làm một phần, cổng Gold chưa chạy (chưa có Gold).

---

## ④ Đánh giá: công cụ · chỉ số · Gold
- **Công cụ / thước:** người chấm từng đề xuất trên trang verify — giữ (= lỗi theo chuẩn khách) / bỏ / đổi lớp / sửa box / vẽ thêm vết máy sót; trang **tự đếm giây hoạt động**. Người **không biết** box của nhánh nào, **không thấy cờ**.
- **Chỉ số:** box khớp vết người theo **IoU 0,3** (kèm 0,5) → recall · precision · số vết sót; gọi lớp: % đúng + ma trận nhầm; "là lỗi": bắt / nhầm **so mức đoán bừa**; nhắc review: tỉ lệ lỗi trong box có cờ vs không cờ; công: giây / ảnh + thao tác / ảnh. **KTC bootstrap theo video.**
- **Gold: KHÔNG có.** Gold sạch LineVue cần video mới khách chưa gửi → mọi kết luận **EXPLORATORY**, không tuyên bố nghiệm thu.
- **Tiêu chí (chốt trước, V3):** đặc tính **GIÚP** một việc nếu N1 hơn N0 ≥ 0,10 ở chỉ số chính **và** KTC theo video không chứa 0 · **KHÔNG GIÚP** nếu chênh ≤ 0 hoặc làm hỏng chỉ số kia > 0,10 · giữa → INCONCLUSIVE. Luật cạnh ≥ 88 giữ khi bắt ≥ 0,75 và nhầm ≤ 0,35 trên ảnh mới.
- **Kiểm rò:** khoá danh sách ảnh + sha trước khi chạy; ngưỡng đọc từ tệp khoá, không chỉnh sau khi thấy kết quả; nhãn chấm không train.
- **Chi phí:** máy 0 USD (~1–2 giờ GPU cho 917 ảnh); GPT (nếu bật) vài USD; người chấm ~1–1,5 giờ.

---

## ⑤ Chỉ số mong đợi (N1 so N0 — V3, chủ dự án đã đồng ý làm mức đề xuất)
| | Mục tiêu | Hiện nay | Mức mong đợi |
|---|---|---|---|
| a | **Giảm công** | 47 → 34,9 s / ảnh | N1 nhanh hơn N0 **≥ 20 %** |
| b | **Nhắc review** | cờ đúng 40 % vs 25 % | box có cờ chứa **≥ 75 % lỗi** trong khi cờ **≤ 50 % box** |
| c | **Detect** | recall ~0,52 | **≥ 0,65** (RF + nguồn tìm theo đặc tính), precision không giảm > 0,10 |
| d | **Đặt tên** | ~0,70 (ảnh cũ) | giữ **≥ 0,70** trên ảnh mới |
Đạt **a hoặc b** → giữ đặc tính trong chuỗi; c / d là phụ.

---

## 6. Vấn đề + phương án
**Đã biết:** đặc tính giúp **gọi lớp** ngang / hơn nhẹ DINOv2, hơn GPT; Feature Card giúp GPT ít. **Chưa biết:** đặc tính có giúp **quyết "là lỗi" / nhắc review** trên ảnh mới · **tìm thêm vết RF sót** · **SAM 3** trên LineVue · và **công người**.

Thiết kế hiện có (EXP-141 v0.1) chỉ chạy chuỗi có đặc tính trên 20 ảnh → **không trả lời được "có giúp không"**: không có nhánh đối chứng · GPT tắt · RF-DETR không nhận đặc tính (chỉ tác động sau nó) · SAM 3 không có mask chuẩn · chỉ 20 ảnh trong khi muốn chạy cả dataset · người chấm có thể bị neo vào box / lớp máy.

| PA | Mô tả | Ưu | Nhược |
|---|---|---|---|
| A | giữ EXP-141 như hiện tại | rẻ, có sẵn code | không trả lời "có giúp không" |
| B | N0 vs N1 trên cùng ảnh, người chấm **gộp đề xuất 2 nhánh** một lần, không biết nhánh | trả lời đúng từng việc; 1 lần chấm cho 2 nhánh | trang chấm phức tạp; nhiều đề xuất hơn |
| **C** | B + máy chạy cả 917 ảnh (báo phân bố theo video / cáp, so thư mục mức ảnh) | đáp ứng "cả dataset" | phần không chấm chỉ mô tả |
| D | nửa ảnh sửa nháp N0, nửa ảnh sửa nháp N1 (chia theo video), đo giây | đo đúng công người | mẫu nhỏ, phương sai lớn |
Đang nghiêng về **C**, có thể kèm D nhỏ (V3). Ngoài phạm vi: Hydro · train lại RF-DETR / fine-tune model lớn · GPU đám mây · Gold nghiệm thu.

---

## 7. Câu hỏi
- **Q1 — Đối chứng:** chấm một lần trên **hợp** đề xuất N0 ∪ N1 (ẩn nhánh) có đủ công bằng? Rủi ro thiên lệch (vd N1 nhiều đề xuất hơn nên người "thấy" nhiều hơn)? Cách tốt hơn?
- **Q2 — "Giúp RF-DETR"** nên định nghĩa thế nào khi detector không nhận đặc tính: chỉ đo lọc / xếp hạng sau detector, hay thêm nguồn đề xuất pixel theo đặc tính (bắt vết RF sót) làm nhánh riêng? Đo vết sót thế nào khi người chỉ chấm cái máy đưa?
- **Q3 — SAM 3:** không có mask chuẩn LineVue, cách đo hợp lý để biết đặc tính (vd prompt điểm theo vùng sáng / tối, giới hạn trong dải cáp) giúp hơn prompt box thô? Có đáng làm lượt này?
- **Q4 — GPT:** GPT gọi "không phải lỗi" 47–57 % lỗi thật; Feature Card chỉ +0,084 với KTC sát 0; gọi lớp có / không đặc tính đã đối chứng ở bộ gọi lớp máy. Có lý do bật lại GPT (tốn tiền)? Nếu có, đổi **cách** đưa đặc tính thế nào (chỉ đặc tính đã kiểm chứng · crop có tô vùng vết · hỏi GPT xác nhận / bác lớp máy thay vì gọi từ đầu)?
- **Q5 — "Cả dataset":** máy chạy 917 ảnh, người chấm 20–40 ảnh. Phần không chấm nên báo gì để có ích mà không bị đọc nhầm thành độ chính xác?
- **Q6 — Cỡ mẫu:** 20 ảnh / 10 video (~140 đề xuất) có đủ thấy chênh 0,10 giữa N0 và N1? Cần bao nhiêu?
- **Q7 — Tiêu chí:** "GIÚP = hơn ≥ 0,10 và KTC không chứa 0" có hợp lý? Chỉ số chính cho từng việc nên là gì?
- **Q8 — Công người:** đo công trực tiếp (PA D) có đáng với 20–40 ảnh, hay suy từ số thao tác?
- **Q9 — Neo người chấm:** trang hiện box + lớp máy, ẩn cờ. Có nên ẩn luôn lớp máy để đo gọi tên sạch hơn, dù tốn công?
- **Q10 — Kế hoạch còn thiếu / sai gì?** Bạn làm khác thế nào? Việc nào nên **bỏ** cho gọn (một người làm) mà không mất câu trả lời chính?
- **Q11 — Chỉ số mong đợi ⑤:** các mức a–d có hợp lý cho công cụ gán nhãn trước (pre-labeling)? Có thực hành / tài liệu về mức giảm công thường đạt? Chỉ số nào nên là chính?
- **Q12 — Dataset ①:** khung gần trùng · 8 / 10 video mẫu cùng cáp A · video cáp B / C trong mẫu chỉ có good · thư mục trùng video · 917 ảnh đã đo trước — cách chọn mẫu người chấm có đủ đại diện? Nên cân theo cáp / video / good–anomaly thế nào?

- **Q13 — Chạy luật "khoá" bản nào:** kết quả khoá (lô 2: bắt 27 / 32, nhầm 23 / 86) ra từ code có 3 tham số ẩn (px / sợi cố định cáp A · lọc vân tắt · co mask 15 px). Thử nghiệm mới nên chạy (i) **đúng như code đã khoá** (tái lập), (ii) **đúng như Sổ viết** (px / sợi theo từng cáp, tham số ẩn đưa vào Sổ), hay cả hai? Đề xuất của chúng tôi: trước khi chạy ảnh mới, **kiểm tương đương** — module mới đọc Sổ phải tái lập được bảng 27 / 5 / 23 / 63 trên lô 2 với tham số cũ; rồi mới đổi sang bản theo Sổ và báo chênh. Có hợp lý?
- **Q14 — Đặc tính trong bộ gọi lớp:** trọng số logistic (DINOv2 + 17 chỉ tiêu, gồm structure tensor) nằm trong tệp model, không nằm trong Sổ. Có nên ghi vào Sổ (danh sách chỉ tiêu, hệ số / độ quan trọng, sha model) để người kiểm được "đặc tính nào làm máy gọi lớp này"? Có cách đo đóng góp từng đặc tính (bỏ-một-đặc-tính) rẻ mà đủ tin không?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn. Cuối bài: bảng **P0** (sửa trước khi duyệt) / **P1** (nên sửa) / **P2** (để sau).
