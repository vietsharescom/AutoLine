# ALN-REF-013 — Bối cảnh dự án AutoLine cho người / AI tư vấn
ID: ALN-REF-013 | Version: v2.5 | Status: DONE | Date: 2026-11-15
Nguồn: Claude soạn từ hồ sơ AutoLine (PROJECT_STATUS, bộ FINAL ALN-RPT-012, `configs/pipeline_map.yaml`, README EXP / RPT) — phiên 31 | Độ tin cậy: V0 cho số AutoLine · V2 cho số dự án trước (LVL) | Thẻ: tư vấn, bối cảnh
Dự án: AutoLine (project_id: autoline)

<!-- v2.5 (2026-11-15): sửa §2 máy / GPT (QĐ 318) · bảng tập E3 (QĐ 295) · §9 thêm khối QĐ 311–325 đứng trên lịch sử · §10 · §11 bỏ ràng buộc 0 USD, thêm không xoá box · thuật ngữ nháp B (Andy Tin #1698). -->
<!-- v2.4 (2026-11-15): QĐ 319–324 — chuẩn = cây lớp + đặc tả (không Hydro), kiến trúc đích §1. -->
<!-- Cập nhật khi số liệu / quyết định lớn đổi: tăng version + ghi lịch sử. Tệp này CHỈ chứa dữ kiện — không ghi hướng nội bộ đang nghiêng (tránh dẫn dắt AI, ALN-CONS-026 §3a). -->

> **Cách dùng (Andy):** mở phiên mới với một AI (hoặc phiên GPT mới) → dán **toàn bộ tệp này một lần** → rồi mới dán phiếu hỏi / tệp cần kiểm (vd README EXP-062). Trong cùng phiên chỉ dán phần mới.
> **Gửi người tư vấn:** bạn không đọc được kho mã. Mọi thông tin cần thiết nằm dưới đây; mã EXP / QĐ / FID / RPT để chúng tôi truy lại, bạn không cần mở. Mức chắc chắn: **V0** = đã đo / đã kiểm trên tệp thật · **V1** = suy từ số đã đo · **V2** = số dự án trước, chưa đo lại · **V3** = ước lượng.

## 1. Dự án là gì
**AutoLine** = pipeline **tự gán nhãn ảnh lỗi dây cáp điện cao thế** có AI hỗ trợ, theo đề bài 3 slide của James (Kinectrics — người đề xuất mô hình, **không bắt buộc công cụ**; "rất linh động khi tìm giải pháp phù hợp").
- **Mục đích duy nhất: giảm công + chi phí người gán nhãn.** Máy điền sẵn box (+ lớp + mask khi đủ tin); người chỉ xác nhận / sửa / kiểm mẫu. **Thước đo = công người / ảnh** (số thao tác, phút).
- Khách đầu tiên: **LineVue** (ảnh camera kiểm tra cáp trên không). **Chuẩn (từ 15/11, QĐ 324) = cây lớp AutoLine (8 lớp lỗi + OTHER, tăng / giảm theo khách) + bảng đặc tả có đo** (REF-018 V3), chung cho máy và người. Bộ chuyên gia Hydro-Québec (CableInspect-AD, 7 lớp) **không còn là chuẩn**: dùng làm nguồn ảnh / vết cho tìm chỗ không lớp, mẫu đo đặc tả, định nghĩa tham chiếu.
- **Kiến trúc đích (QĐ 319–324, 15/11):** đi từ pixel, lớp gọi sau. Nhận ảnh → EDA lọc trùng → chuẩn hoá / cắt dải cáp → gán vai trò theo video (DEV · CALIBRATION · tập đo công · giữ chỗ video Gold) → hồ sơ cáp / miền (so thư viện đã biết) → **mọi nguồn candidate cùng chạy** (RF-DETR 1 lớp + pixel + GPT Discovery) → Candidate Store (lineage, không xoá) → đo đặc tính trong box (chuẩn hoá theo sợi) → **cổng VLM** (GPT nay, đổi model được; tên khoá theo cây lớp) → **Decision Policy** (GPT · bộ gọi lớp logistic trên DINOv2 đóng băng + đặc tính · đặc tính VALIDATED) → **mức tự động theo lớp** L1 REVIEW / L2 PREFILL / L3 tự chấp nhận (hiện mọi lớp L1) → người xác nhận. **Good enough = 2 cổng** (chất lượng trên Gold độc lập + công người trên tập đo công); chưa có Gold → NOT EVALUABLE. Gold là cổng chấm, không là điều kiện bắt đầu. Stage 2 (duyệt riêng): kiểm nhãn bằng đặc tả → train RF 1 lớp + bộ gọi lớp trên nhãn người đã xác nhận, học vượt luật nhưng không tự định nghĩa lại lỗi. **Đang vận hành thật** = nháp B (RF 1 lớp + top-7, GPT tắt, không gọi lớp).
- Mục tiêu dài hạn (chủ dự án): một **chuẩn lỗi chung** cho Hydro + LineVue, đại diện cho các khách cáp điện sau này.
- AutoLine làm mới thay dự án trước **LineVue_Label (LVL, đóng băng 28/10)**; nhãn LineVue cũ của LVL (v1.5, có `mold` / `other`) **khoá, không dùng**.

## 2. Đề bài — 3 slide James (nguyên văn ô, J01–J21)
**Slide 1 — Cold start:** J01 *Define class* (type, anchors, prompts) → J02 *Build gold set* (people label a small set; **never trained on**) → J03 *VLM finds items* (boxes or points) → J04 *SAM 3 makes masks* (box → mask → OBB) → J05 **Good enough?** (score drafts on gold) → J06 YES: VLM + SAM 3 draft, people check / adjust · J07 NO: people label from scratch in CVAT → J08 labeling loop.
**Slide 2 — Labeling loop:** Stage 1 (chưa có model): J09 lô kế → J10 VLM tìm → J11 SAM 3 mask → J12 người duyệt CVAT → J13 đủ nhãn để train? Stage 2: J14 train model v1 → J15 model làm nháp → J16 người duyệt → J17 đến lúc train lại? → J18 train lại, **giữ khi tốt hơn trên gold**.
**Slide 3 — Phase 1:** J19 GPT thử ~50 ảnh LineVue · J20 Qwen tại chỗ, so với model độc quyền · J21 pipeline một người dùng.
Slide **không** cho ngưỡng "good enough", số ảnh, N retrain → dự án tự đặt, ghi trước.

## 3. Ràng buộc
- **Một người** (chủ dự án, không phải chuyên gia cáp) vừa vẽ vừa duyệt. **Không có chuyên gia Hydro / khách** trong dự án; chủ dự án + AI tư vấn tự quyết, không chờ khách.
- **Máy hỗ trợ tối đa, người chỉ xem / xác minh / quyết định** (QĐ 173 / 188 / 192): ưu tiên đường chỉ máy; không giao chủ dự án vẽ CVAT nếu máy làm được; khi cần người thì máy điền sẵn trước.
- Máy: Windows 11 + **GPU 6 GB** (RTX 2060). RF-DETR Small train được (~500 s / lượt, VRAM đỉnh ~4,6 GB); SAM 3, Qwen3-VL-4B (NF4) chạy được.
- **Máy:** chỉ CPU / GPU máy chủ dự án, không GPU thuê (QĐ 201). **GPT được dùng** (QĐ 318, 14/11 — thay phần "không gọi GPT" của QĐ 201): qua cổng VLM, mỗi lượt có kế hoạch + ước chi phí USD, chủ dự án duyệt tiền trước khi chạy. Qwen / model miễn phí = nghiên cứu sau, đổi model không sửa pipeline.
- Gold **không bao giờ train**; mọi thí nghiệm phải có README được chủ dự án duyệt trước khi chạy; cấu hình / ngưỡng khoá trước khi chấm, không chọn trên thước.

## 4. Dữ liệu
| Bộ | Nội dung (V0) | Dùng làm |
|---|---|---|
| **Hydro CableInspect-AD** | 3 cáp · 4.798 khung · **3.864 box** chuyên gia (chỉ box + góc, **không mask**, không luật chữ về cách vẽ) · cáp **ngang**, nền xanh, chụp gần · 1 sợi ≈ **33 px** | chuẩn lớp tham chiếu + khởi tạo model |
| **LineVue** (khách) | 2.241 ảnh 1920 × 1080 trích từ ~17 video · cáp **dọc**, nền đất / cỏ / giá kim loại, có bu-lông / kẹp · **3 loại cáp**: A 4 sợi dẹt (1 sợi ≈ 64–74 px, TV 69) · B ~8 sợi tròn (≈ 56 px) · C cáp nhỏ (≈ 44 px); sợi xoắn ~12–16° | khách thật; nhãn do chủ dự án vẽ / duyệt |
- Vết LineVue **rất mảnh**: long scratch rộng trung vị **25 px** (≈ 0,3 sợi), dài 144 px (≈ 1,9 sợi); Hydro long scratch ≈ 3,3 × 24 sợi → cùng tên lớp nhưng quy mô khác ~10 lần.
- Cờ "good / anomaly" của khách không đáng tin (nhiều ảnh "good" có vết).

**Nhãn LineVue hiện có (chủ dự án vẽ / duyệt):**
| Tập | Ảnh / vết | Vai trò |
|---|---|---|
| pilot T11 | 25 ảnh / 82 vết (vẽ mù); 23 ảnh dùng train / dự đoán out-of-fold | **học** + phát triển rule |
| gold **E3** | 20 ảnh / 60 vết (crushed 26 · long scratch 24 · deposit 7 · welded 3) | **tập so sánh có ghi sổ** (QĐ 295) — không train, không tuyên bố kết quả cuối. **Nghiệm thu cuối = video `new_inspection_14`** vẽ theo quy chuẩn V4, chấm một lần |
| **Q4** | 30 ảnh / 55 vết (vẽ mù) | thước thứ 2 — không train; **đã xem nhiều lần** ở 08–09/11 → nay chỉ còn giá trị chẩn đoán |
| lô Stage 1 **L01** | 10 ảnh, nháp máy → người sửa | học (dùng ở 1 lượt train) |
| `_09` | 10 khung, chủ dự án chấm điểm mù | nghiệm thu một lần (chỉ chấm theo điểm, không P / R IoU — QĐ 205) |
| `inspection_14` | 30 ảnh | dự kiến test độc lập (chưa có GT) |
| 702 box GPT (438 LineVue + 264 Hydro) | chủ dự án gán **lớp** | khảo sát lớp |
| 147 nhãn audit (EXP-045) | chủ dự án phân loại lại box nháp bị xoá: rác thật · vết chưa vẽ … | rác → âm khó / lọc rác; vết chưa vẽ (12–13 box pilot) → GT train + thước |
- **Mọi tập nhãn LineVue (pilot · E3 · Q4 · L01) cùng ~15 video** — chia theo video ở mức khung, nhưng không có tập xác nhận ở **video mới**. E3 / Q4 cùng lượt quay với pilot, khác cụm khung.
- **GT chưa hoàn chỉnh (V0, EXP-045):** trong mẫu box người đã xoá, 19 / 85 thực ra là vết chưa vẽ → precision đo được thấp hơn thật.

## 5. Bộ lớp + quy ước vẽ
- **7 lớp chuyên gia Hydro:** broken · welded · bent strand · long scratch · crushed · spaced strand · deposit. Hydro **không công bố định nghĩa lớp** (chỉ bảng S1 định nghĩa **mức** theo bề rộng sợi).
- Bộ lớp **linh động**. Ứng viên thêm từ khảo sát 702 box: **gouge-nick** · **abrasion (mòn bề mặt)**.
- **Class Card LineVue v0.2** (REF-017, APPROVED 08/11): định nghĩa từng lớp cho người vẽ; ngưỡng ghi nhận = ngưỡng mắt người; vết nhỏ / mờ không chắc → `bat_dinh` (không tính khi chấm).
- **Protocol vẽ box LineVue v1.4** (REF-016, APPROVED 08/11): vết đứt quãng có khe ≤ 0,5 sợi → 1 box (máy + người); khác loại → 2 box; vùng dày đặc nhiều loại → box vùng mỗi lớp + `bat_dinh` riêng; box ôm sát.
- Định nghĩa **crushed** đã đổi (QĐ 138) sau khi checkpoint RF-DETR hiện hành đã học nhãn cũ.

## 6. Thước đo (hiện hành)
- **LineVue: số chính = P / R / F1 @ IoU 0,3**; kèm IoU 0,5 + **ghép tâm** (R tâm). **Hydro: IoU 0,5**. (QĐ 161.)
- Ghép 1–1 (Hungarian); vùng `bat_dinh` không tính.
- **Thao tác / ảnh** (ước công người) = box phải **xoá** (sai) + vết phải **vẽ thêm** (sót) (+ kéo sửa khi báo riêng). Giờ thật do Kinectrics đo.
- KTC 95 % = bootstrap theo video (~15 video → khoảng rộng).
- Tiêu chí bàn giao **đề xuất** (chưa chốt): R tâm ≥ 0,90 · precision thật ≥ 0,60 · công người ≤ 50 % vẽ tay · lớp nhóm đúng ≥ 0,85.

## 7. Pipeline nháp hiện hành ("B0", `stage1_nhap.yaml`)
1. **Dải cáp:** Qwen3-VL tìm vùng cáp → SAM 3 tô mask.
2. **GPT v2.3** (zero-shot, 1 lượt, box đã lưu) tìm box vết.
3. **RF-DETR Small** (`p23_hydro1`): khởi tạo Hydro, học 23 ảnh pilot LineVue, ô 512 px độ phân giải gốc dọc dải cáp; box ≥ 0,01.
4. **Gate theo ảnh:** nếu điểm RF cao nhất của ảnh < 0,3 → bỏ **mọi** box RF của ảnh.
5. **IoMin NMS** → **top-7** box RF / ảnh.
6. **Gộp U2:** GPT ∪ RF; RF bị GPT bao chứa (IoMin ≥ 0,5) thì bỏ (GPT ưu tiên).
7. Giữ box có tâm trong dải cáp (giãn 8 px) → **gộp vết dài** (khe ≤ 0,5 bề rộng sợi, QĐ 164 / 166).
8. Người duyệt (giữ · kéo sửa · xoá · thêm); lớp do người gán.
- Mask SAM 3 cho vết: **không đạt** (EXP-030) → chỉ box. Gán lớp tự động: **chưa kết luận** (EXP-029; lớp RF-DETR không tách được crushed — EXP-061).
- Cổng "Good enough?" (J05): **YES có giới hạn** → Stage 1.
- **Bản nháp tốt nhất từ 12/11: "Hạng 1" (B3)** = RF-DETR cùng `p23` + luật sau model: ngưỡng điểm + tối đa 7 box / ảnh · chỉ box trên dải cáp · nối mảnh vết dài khe ≤ 0,5 sợi · bỏ trùng bằng **IoU** (thay IoMin) · **tắt GPT**. Chưa thay B0 trong cấu hình (chờ quyết định); chưa chấm trên gold E3.

## 8. Kết quả chính đã đo (V0)
### 8.1 Đến 07/11
| Mảng | Kết quả |
|---|---|
| GPT tìm vùng (E1, IoU 0,5) | LineVue 25 ảnh: P 0,42 · R 0,10 (v2.2) / P 0,20 · R 0,26 (v2.3) · vết < 20 px gần như không thấy → dừng tối ưu prompt; GPT = máy đề xuất, không phải detector chính |
| RF-DETR Hydro chạy thẳng LineVue | **hỏng**: 125 / 137 box ngoài cáp |
| RF-DETR khởi tạo Hydro + ~20 ảnh LineVue (OOF, 1 lớp) | **R @ 0,3 0,56 · P 0,28** (COCO-init R 0,35) |
| Nháp U2 trên Q4 (IoU 0,3, 3 seed) | chưa gộp P 0,113 · R 0,388 · 5,91 thao tác / ảnh (xoá 4,79) → + gộp 0,5 sợi: P 0,148 · R 0,424 · **4,90** (−17 %) |
| Lô Stage 1 L01 (10 ảnh) | người: kéo sửa 16 · loại 10 (dirt 8) · vẽ thêm 3 · 19,7 phút |
| GPT gọi tên lớp | Hydro top-1 7 lớp 0,579; LineVue tên GPT lẫn (gouge / scrape / abrasion) |
| DINOv2 gán lớp | Hydro 0,687; LineVue 0,27–0,51 ≈ đối chứng hình học |

### 8.2 Chuỗi cải tiến 08–09/11 (EXP-045 → 061) — B0 = **4,19 thao tác / ảnh trên Q4** (thước cũ), 4,63 trên OOF pilot
| EXP | Làm gì | Kết quả |
|---|---|---|
| 045 | Audit FP / FN | **GT AUDIT REQUIRED**: rác thật ~41 % · GT thiếu ~22 % |
| 046A | Truy vết box đúng bị mất | NMS IoMin mất nhiều nhất, U2 thứ hai (ca RF đúng bị U2 bỏ) |
| 047 | Ngưỡng nhìn 3 loại dễ lẫn (đen / mòn / scratch nhỏ) | phép đo phụ thuộc box → cổng ổn định trượt; v0.8 DRAFT |
| 048 | Lọc rác: vòng 1 hình học + điểm · vòng 2 DINOv2 | cải thiện so biến thể không gộp nhưng **không thắng B0** · DINOv2 chưa đủ |
| 049 / 050 / 051 | Train lại RF-DETR (thêm L01 · âm khó · bỏ L01), 3 seed | **không thắng `p23`** qua B0: Q4 4,71 – 4,89 |
| 053 | Chẩn đoán gate | ở **ngưỡng theo box**, 4 checkpoint có đường đánh đổi gần trùng nhau; model mới "kém" vì nhiều **ảnh** qua gate hơn → mỗi ảnh nhận tới 7 box RF. Vết còn đại diện qua từng bước (p23, IoU 0,3 / 55): thô 54 → gate + IoMin + top-7 **27** → U2 **19** → cuối 21 |
| 054 | Ngưỡng RF theo box | box ≥ 0,10 chưa đủ bằng chứng; tìm 2 nguồn rác lớn (GPT độc quyền · RF điểm thấp) |
| 055 | Bỏ box GPT không có RF đỡ | giảm thao tác mạnh nhưng **mất recall**; biến thể chọn trên pilot không tác dụng trên Q4 |
| 056 | Sửa U2 (giữ RF) | an toàn (không mất vết) nhưng lợi rất nhỏ |
| 059 | **S3** = RF ≥ 0,10 + U2 giữ RF | pilot 4,63 → 4,46 · Q4 4,19 → **3,99**, Q4 0 vết mất; KTC Δ Q4 cận trên **= 0,00** → "chưa đủ bằng chứng" |
| 060 | 18 vết chỉ GPT bắt | **15 / 18 RF có box ôm vết nhưng điểm < 0,10**; 11 / 18 là crushed |
| 061 | Thay box GPT độc quyền bằng box RF yếu cùng chỗ | pilot 4,46 → 4,13, cứu 9 / 15 vết nhưng thêm gộp nhầm; Q4 không đổi; lớp RF không tách crushed |
**Tóm tắt:** thí nghiệm chẩn đoán đều đạt; thí nghiệm cải tiến đều không đạt / chưa đủ. Phân tích 09/11 (QĐ 209) nêu 4 nguyên nhân: (1) pipeline B0 chặn box đúng; (2) nhãn chưa ổn (GT thiếu, crushed đổi định nghĩa); (3) luật kết luận (KTC < 0 mọi seed · R giảm ≤ 0,02 ≈ 1 vết / 55) gần như không đạt được với cỡ mẫu hiện có; (4) train lại bị chấm qua pipeline B0 đã chỉnh theo `p23`.

### 8.3 Từ 10/11 đến 13/11 — B3 và khảo sát đặc tính lỗi
| Mảng | Kết quả (V0) |
|---|---|
| RF thô trước luật (EXP-062 · RPT-040 §2) | RF thấy vết nhưng xếp hạng kém; box thô đã chạm 96–98 % vết; vết mất ở bước luật giữ / bỏ box |
| Train lại RF-DETR lần 4 (EXP-063) | không thắng `p23` |
| Vết dài vỡ mảnh (EXP-064) | Q4: 62 % lỗi "đúng chỗ sai hình" là mảnh vỡ |
| **B3 / Hạng 1 trên Q4** (3 seed, IoU 0,3) | **P 0,27 · R 0,38 · F1 0,32** (4/11: 0,16 · 0,45 · 0,23) · @0,5: 0,14 · 0,20 · 0,17 · box 2,6 / ảnh (vết 1,8) · **thao tác 2,59 / ảnh** (chỉnh 0,41 · xoá 1,44 · vẽ 0,73) · vẽ tay toàn bộ 1,83 · pilot P 0,44 |
| Box rác (đo trên **B0**, EXP-045 / 078 — chưa đo lại trên B3) | lớn nhất: chấm / mảng chưa có định nghĩa (đen, bụi, mốc) ≈ 1 xoá / ảnh · vùng scratch dày đặc = 31 % thao tác Q4 · mép cáp / khe sợi 0,2–0,7 xoá / ảnh · đáp án thiếu vết: ≈ 22 % box bị xoá (19 / 85, mẫu chọn vì bị xoá) là vết thật chưa vẽ |
| Khảo sát đủ scratch Hydro (515 box · 142 mask) | trên mask: nhám · cạnh AUC 0,89 · góc trục vết 10–32° (100 % > 10°); trên box AUC ≤ 0,73 |
| Đặc trưng 8 lớp × 2 nguồn (EXP-095) | trong nguồn AUC 0,85–1,00; chéo nguồn 0 / 8 lớp giữ ngưỡng (riêng nguồn) |
| Luật / chữ ký scratch (EXP-096 / 097 / 098) | Hydro 7 lớp: P 0,58–0,71; chữ ký 7 lớp P 0,61 (trong vết 0,84), nền gán lỗi 29 %, sang cáp khác P 0,25; LineVue luật trên box P 0,84 · R + báo 0,38 |
| Mask vết (EXP-099 / 100) | SAM 3 từ box (Hydro): welded / broken / deposit / crushed IoU 0,47–0,59 · scratch 0,22; LineVue scratch 30 box: góc mask > 10° SAM 50 % · Mask2Former 48 % · pixel lệch nền 69 % (Hydro chuyên gia 93 %) |

## 9. Quyết định lớn còn hiệu lực
**[Cập nhật 15/11 — QĐ 311–325; thay các điểm cũ trong đoạn lịch sử dưới khi mâu thuẫn]**
- **Kiến trúc đích** (QĐ 319 / 320 / 323 / 325): xem §1 dòng "Kiến trúc đích"; Gold là **cổng chấm**, không là điều kiện bắt đầu — giữ chỗ video Gold ngay lúc nhận ảnh, vẽ Gold khi cần chấm, có thước đo trợ giúp người vẽ nhưng không lấy gợi ý từ hệ đang chấm (QĐ 322 / 325); chưa có Gold → NOT EVALUABLE.
- **Chuẩn = cây lớp AutoLine + bảng đặc tả có đo** (REF-018 V3, thay V2 `BANG_CHINH` — QĐ 292); Hydro chỉ là nguồn ảnh / vết, mẫu đo, định nghĩa tham chiếu (QĐ 324).
- **Không xoá box tự động** (QĐ 311); gộp vết dài **đã tắt**; gate cả ảnh **đã bỏ**. **Máy không tự** (QĐ 316): chọn Qwen 2B / 4B · lên Stage 1 vì vài chục mẫu · lấy gold 20–30 ảnh làm nghiệm thu cuối · áp toàn bộ ngưỡng hồ sơ cũ cho data mới · tự khai lớp mới · tự loại box theo hồ sơ · train RF mới khi chưa có kế hoạch duyệt.
- **Nguyên lý** (QĐ 313): tiêu chuẩn kỹ thuật dẫn đường + làm thước, không giới hạn model; model học vượt luật nhưng không tự định nghĩa lại lỗi; nhãn máy chưa người xác nhận không vào train.
- **VLM** (QĐ 317 / 318): GPT trước mắt (có duyệt tiền); Qwen không tìm vết, chỉ gọi lớp trên box khi đo đạt.
- **Mức tự động theo lớp** (QĐ 119 / 320): L1 REVIEW · L2 PREFILL · L3 tự chấp nhận — hiện mọi lớp L1. Chữ "L1" trong QĐ 265 / 266 / 313 cũ = "đã qua người xác nhận".
- RAG: chưa dạng nào chạy vận hành; thử tiếp RAG ví dụ cho vết dài mảnh (EXP-123, chờ duyệt).

*Lịch sử (đến 13/11 — các điểm "cold start = GPT zero-shot", "0 USD không gọi GPT", "gộp vết dài 0,5 sợi", "RESET tạm dừng rule", "BANG_CHINH V2" đã được thay ở trên):*
Chủ trương linh động — lưu đồ James là kế hoạch, không phải luật cấm; luật do AI đặt không phải "cấm" (QĐ 107) · mục tiêu tự động hoá cao nhất, thước = công người (QĐ 119) · cold start = GPT zero-shot + người chốt; model Hydro chỉ là điểm khởi tạo (QĐ 93) · nhãn LineVue v1.5 cũ khoá (QĐ 92) · gold không train; được gộp Hydro + LineVue để train, ghi nguồn (QĐ 89) · chia LineVue theo video (QĐ 153) · Stage 1 chỉ box (QĐ 148) · LineVue IoU 0,3 chính (QĐ 161) · ngưỡng hình học theo **bề rộng sợi** (QĐ 163) · gộp vết dài 0,5 sợi (QĐ 164 / 166) · protocol vẽ REF-016 v1.4 + Class Card REF-017 v0.2 (QĐ 175 / 180) · máy hỗ trợ hết, người xác minh; không giao CVAT nếu máy làm được (QĐ 188 / 191 / 192) · chỉ máy chủ dự án, 0 USD, không gọi GPT (QĐ 201) · `_09` chỉ chấm theo điểm (QĐ 205) · **RESET: tạm dừng mở rule hậu xử lý mới; đo lại nền trước (QĐ 209)** · RF "thấy" đủ vết → chọn vùng thay chọn điểm (QĐ 252 / 253) · **khảo sát lại toàn bộ đặc tính mọi lớp, dạng tương đối so nền, để khách mới ít ảnh vẫn nhận dạng được (QĐ 259)** · bảng đặc tính chính = REF-018 V2 sheet `BANG_CHINH`, code đọc bảng (QĐ 262) · tiêu chí mức L1 (máy gợi ý, người xác nhận): gợi lớp P ≥ 0,60 · R ≥ 0,60; mask nháp IoU ≥ 0,45 · precision ≥ 0,65 (QĐ 265 / 266).

## 10. Đang làm (2026-11-15)
- Đồng bộ tài liệu theo kiến trúc đích xong (QĐ 321–325). Việc tiếp: kế hoạch triển khai RPT-046 v1.6 + task v0.2 · thiết kế cổng VLM (FID-026) · EXP-121 / EXP-123 chờ duyệt · Gold `_14` chưa vẽ.

## 10b. Đang làm (2026-11-13) — lịch sử
- Khảo sát đặc tính từng lớp theo quy trình gom đủ → review → đo đủ → thống kê → tầng → bảng (scratch Hydro xong; lớp khác đang gom; LineVue chờ nhãn từ trang review 10.249 box RF).
- Kế hoạch pipeline sau B3 (đổi nháp sang B3 · vùng dày đặc · đo khe mảnh vỡ · trạng thái "xám" · tô nền · chấm E3 một lần): chưa triển khai, chờ quyết định.
- Phiếu tư vấn đang mở: ALN-CONS-065 (bảng đặc tính kỹ thuật).

## 10a. Đang làm (2026-11-09) — lịch sử
- **ALN-EXP-062 v0.2 DRAFT (QĐ 209; đã qua GPT cross-check lần 1, chờ lần 2 + duyệt):** đóng băng rule · đường cong RF trước rule AutoLine (C0a không NMS / C0b đã lưu) cạnh B0 / S3 · sổ thay đổi đại diện từng bước (mất hẳn · lệch hình · đại diện IoU · bị gộp) · danh sách audit do máy lập · độ bất định ghép cặp cụm video + MDE dự kiến · kiểm kê video độc lập → đề xuất luật kết luận A / B / C / D cho các thí nghiệm sau.
- Chờ chủ dự án: có dùng S3 làm cấu hình tạm không · có train lại trên nhãn crushed mới (QĐ 138) không.
- Treo: EXP-052 (hoãn) · EXP-057 / 058 (điều tra) · EXP-047 v0.8 DRAFT.

## 11. Cách trả lời mong muốn
- Trả lời theo **số câu** của phiếu; mỗi ý ghi **P0** (chặn) / **P1** (nên) / **P2** (tuỳ chọn) + **cách kiểm** (đo gì, trên tập nào).
- Tách rõ **số đã có** và **suy đoán**; nêu độ tin cậy; có nguồn (bài / bộ dữ liệu) thì ghi tên.
- Không lấy số của bộ này làm kỳ vọng cho bộ khác (Hydro ↔ LineVue) nếu không nêu lý do.
- Không đề xuất đổi luật / thước sau khi đã xem kết quả mà không nêu cách chống thiên lệch.
- Ưu tiên đề xuất **làm được với 1 người + GPU 6 GB**; GPT dùng được nếu nêu **ước chi phí USD** (chủ dự án duyệt tiền); cho giá trị cụ thể (số ảnh, ngưỡng, cỡ).
- Tôn trọng kiến trúc đích (§1): **không đề xuất xoá / loại box tự động** (chỉ giữ, xếp hạng, gắn cờ, chuyển người); không lấy Hydro làm chuẩn lớp.
- **Tránh thêm rule chồng rule**: mỗi đề xuất một giả thuyết, chỉ ra lỗi gốc (bước nào, bao nhiêu vết, loại nào) trước khi đề xuất sửa.

## Thuật ngữ
**Gold / thước** ảnh người vẽ chỉ để chấm, không train · **pilot** 25 ảnh LineVue đầu tiên (đã dùng học) · **E3 / Q4** hai thước LineVue · **nháp** box máy đưa người duyệt · **B0** pipeline nháp cũ (§7) · **nháp B** pipeline nháp **đang vận hành** từ 14/11 (QĐ 311: RF-DETR 1 lớp + NMS IoU + 7 box hiện trước, box còn lại lưu "xem thêm", không xoá; GPT tắt; không gọi lớp) · **S3** B0 + RF ≥ 0,10 + U2 giữ RF · **U2** gộp GPT ∪ RF-DETR · **GPT độc quyền** box GPT không có box RF chồng · **gate** cổng theo ảnh (điểm RF cao nhất < 0,3 → bỏ hết RF ảnh đó) · **kéo sửa** box đúng chỗ nhưng sai hình · **ghép tâm** box tính đúng khi tâm nằm trong vết · **dải cáp** vùng cáp trong ảnh · **sợi** dây con của cáp; "0,5 sợi" = nửa bề rộng một sợi · **OOF** (out-of-fold) dự đoán trên ảnh không nằm trong phần train của lượt đó · **`bat_dinh`** vùng không chắc, không tính khi chấm · **`vet_chua_ve`** vết thật GT chưa vẽ · **MDE** cỡ hiệu ứng nhỏ nhất đo được.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v2.3 | 2026-11-13 | Andy Tin #1288: đính chính §8.3 — 22 % là box bị xoá (19 / 85) là vết thật, không phải "đáp án thiếu 22 % vết"; dòng box rác ghi đo trên B0 |
| v2.2 | 2026-11-13 | Andy phiên 43 (Tin #1272 "lấy lại phiếu tư vấn phiên mới lần đầu gửi"): §7 thêm B3 / Hạng 1 · §8.3 kết quả 10–13/11 (EXP-062…100, B3) · §9 QĐ 252–266 · §10 đang làm 13/11 (bản 09/11 giữ ở §10a) |
| v2.1 | 2026-11-09 | Andy phiên 31 ("tôi cần file tổng quan dự án và cập nhật đến hiện nay … gpt phiên mới cần hiểu context"): thêm QĐ 165–209 — máy hỗ trợ / người xác minh · chỉ máy, 0 USD, không gọi GPT (QĐ 201) · REF-016 v1.4 + REF-017 v0.2 · pipeline B0 đủ bước (gate theo ảnh, top-7) · §8.2 chuỗi EXP-045 → 061 + 4 nguyên nhân · RESET (QĐ 209, EXP-062 DRAFT) · cảnh báo cùng 15 video, Q4 đã xem nhiều lần, GT thiếu |
| v2.0 | 2026-11-07 | Andy phiên 27: viết lại theo hiện trạng 07/11 — mục đích giảm công người (QĐ 119) · nhãn LineVue hiện có · 3 loại cáp + bề rộng sợi · pipeline v0 · kết quả đo AutoLine · thước IoU 0,3 (QĐ 161) · QĐ hiệu lực tới 164 |
| v1.1 | 2026-11-01 | QĐ 57 (§5, §6, §7, §9, §10) |
| v1.0 | 2026-11-01 | Bản đầu (Andy #324): thay `CONS_CONTEXT_LINEVUE.md` v1.2 của LVL |
