Bạn là chuyên gia tư vấn (computer vision / gán nhãn tự động). Phần A là bối cảnh dự án (chỉ dữ kiện). Phần B là phiếu yêu cầu tư vấn ALN-CONS-065 — hãy trả lời theo đúng định dạng phiếu yêu cầu.

# PHẦN A — BỐI CẢNH DỰ ÁN

# ALN-REF-013 — Bối cảnh dự án AutoLine cho người / AI tư vấn
ID: ALN-REF-013 | Version: v2.3 | Status: DONE | Date: 2026-11-13
Nguồn: Claude soạn từ hồ sơ AutoLine (PROJECT_STATUS, bộ FINAL ALN-RPT-012, `configs/pipeline_map.yaml`, README EXP / RPT) — phiên 31 | Độ tin cậy: V0 cho số AutoLine · V2 cho số dự án trước (LVL) | Thẻ: tư vấn, bối cảnh
Dự án: AutoLine (project_id: autoline)

> **Cách dùng (Andy):** mở phiên mới với một AI (hoặc phiên GPT mới) → dán **toàn bộ tệp này một lần** → rồi mới dán phiếu hỏi / tệp cần kiểm (vd README EXP-062). Trong cùng phiên chỉ dán phần mới.
> **Gửi người tư vấn:** bạn không đọc được kho mã. Mọi thông tin cần thiết nằm dưới đây; mã EXP / QĐ / FID / RPT để chúng tôi truy lại, bạn không cần mở. Mức chắc chắn: **V0** = đã đo / đã kiểm trên tệp thật · **V1** = suy từ số đã đo · **V2** = số dự án trước, chưa đo lại · **V3** = ước lượng.

## 1. Dự án là gì
**AutoLine** = pipeline **tự gán nhãn ảnh lỗi dây cáp điện cao thế** có AI hỗ trợ, theo đề bài 3 slide của James (Kinectrics — người đề xuất mô hình, **không bắt buộc công cụ**; "rất linh động khi tìm giải pháp phù hợp").
- **Mục đích duy nhất: giảm công + chi phí người gán nhãn.** Máy điền sẵn box (+ lớp + mask khi đủ tin); người chỉ xác nhận / sửa / kiểm mẫu. **Thước đo = công người / ảnh** (số thao tác, phút).
- Khách đầu tiên: **LineVue** (ảnh camera kiểm tra cáp trên không). Chuẩn nhãn tham chiếu = **chuyên gia Hydro-Québec** (bộ công khai CableInspect-AD, 7 lớp).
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
- **Từ 09/11 (QĐ 201): chỉ CPU / GPU máy chủ dự án, không GPU thuê, không gọi GPT (0 USD).** Box GPT dùng lại từ tệp đã lưu.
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
| gold **E3** | 20 ảnh / 60 vết (crushed 26 · long scratch 24 · deposit 7 · welded 3) | **thước nghiệm thu cuối** — không train, chưa dùng ở chuỗi thí nghiệm 08–09/11 |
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
Chủ trương linh động — lưu đồ James là kế hoạch, không phải luật cấm; luật do AI đặt không phải "cấm" (QĐ 107) · mục tiêu tự động hoá cao nhất, thước = công người (QĐ 119) · cold start = GPT zero-shot + người chốt; model Hydro chỉ là điểm khởi tạo (QĐ 93) · nhãn LineVue v1.5 cũ khoá (QĐ 92) · gold không train; được gộp Hydro + LineVue để train, ghi nguồn (QĐ 89) · chia LineVue theo video (QĐ 153) · Stage 1 chỉ box (QĐ 148) · LineVue IoU 0,3 chính (QĐ 161) · ngưỡng hình học theo **bề rộng sợi** (QĐ 163) · gộp vết dài 0,5 sợi (QĐ 164 / 166) · protocol vẽ REF-016 v1.4 + Class Card REF-017 v0.2 (QĐ 175 / 180) · máy hỗ trợ hết, người xác minh; không giao CVAT nếu máy làm được (QĐ 188 / 191 / 192) · chỉ máy chủ dự án, 0 USD, không gọi GPT (QĐ 201) · `_09` chỉ chấm theo điểm (QĐ 205) · **RESET: tạm dừng mở rule hậu xử lý mới; đo lại nền trước (QĐ 209)** · RF "thấy" đủ vết → chọn vùng thay chọn điểm (QĐ 252 / 253) · **khảo sát lại toàn bộ đặc tính mọi lớp, dạng tương đối so nền, để khách mới ít ảnh vẫn nhận dạng được (QĐ 259)** · bảng đặc tính chính = REF-018 V2 sheet `BANG_CHINH`, code đọc bảng (QĐ 262) · tiêu chí mức L1 (máy gợi ý, người xác nhận): gợi lớp P ≥ 0,60 · R ≥ 0,60; mask nháp IoU ≥ 0,45 · precision ≥ 0,65 (QĐ 265 / 266).

## 10. Đang làm (2026-11-13)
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
- Ưu tiên đề xuất **làm được với 1 người + GPU 6 GB + 0 USD**; cho giá trị cụ thể (số ảnh, ngưỡng, cỡ).
- **Tránh thêm rule chồng rule**: mỗi đề xuất một giả thuyết, chỉ ra lỗi gốc (bước nào, bao nhiêu vết, loại nào) trước khi đề xuất sửa.

## Thuật ngữ
**Gold / thước** ảnh người vẽ chỉ để chấm, không train · **pilot** 25 ảnh LineVue đầu tiên (đã dùng học) · **E3 / Q4** hai thước LineVue · **nháp** box máy đưa người duyệt · **B0** pipeline nháp hiện hành (§7) · **S3** B0 + RF ≥ 0,10 + U2 giữ RF · **U2** gộp GPT ∪ RF-DETR · **GPT độc quyền** box GPT không có box RF chồng · **gate** cổng theo ảnh (điểm RF cao nhất < 0,3 → bỏ hết RF ảnh đó) · **kéo sửa** box đúng chỗ nhưng sai hình · **ghép tâm** box tính đúng khi tâm nằm trong vết · **dải cáp** vùng cáp trong ảnh · **sợi** dây con của cáp; "0,5 sợi" = nửa bề rộng một sợi · **OOF** (out-of-fold) dự đoán trên ảnh không nằm trong phần train của lượt đó · **`bat_dinh`** vùng không chắc, không tính khi chấm · **`vet_chua_ve`** vết thật GT chưa vẽ · **MDE** cỡ hiệu ứng nhỏ nhất đo được.

---

# PHẦN B — PHIẾU YÊU CẦU TƯ VẤN

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI)
Ai soạn: Claude AutoLine, theo yêu cầu chủ dự án (Andy Phan).

### 1.1 Mục đích: chúng tôi muốn gì
AutoLine là pipeline **tự gán nhãn lỗi trên ảnh / video kiểm tra cáp điện cao thế** (cáp xoắn nhiều sợi nhôm). Máy điền sẵn **box + lớp lỗi + mask**; người chỉ xác nhận / sửa. Mục đích dự án = **tiết kiệm công người gán nhãn**.

**Mục đích của bảng đặc tính kỹ thuật và kế hoạch thử nghiệm đi kèm (chủ dự án):** dùng đặc tính đo được trên pixel của từng lớp lỗi để **giải 4 vấn đề khó nhất của dữ liệu khách LineVue**, qua đó **tăng các chỉ số dưới đây**:
| # | Vấn đề LineVue | Biểu hiện hiện nay |
|---|---|---|
| A | **Scratch mảnh nhỏ, khó** | vết rất mảnh (rộng ~1–2 sợi), đứt quãng; máy vỡ thành nhiều mảnh (Q4: 62 % số vết "đúng chỗ, sai hình" là do vỡ mảnh — EXP-064) hoặc bỏ sót; đo trên box bị loãng |
| B | **Precision thấp** | nhiều box rác trên nền / bóng / loá / bụi; máy đưa 2,6 box / ảnh trong khi chỉ có 1,8 vết / ảnh |
| C | **Vùng dày đặc lẫn nhiều loại** | 1 khu vực có cả vệt tối (deposit), vệt sáng (abrasion), scratch; chưa có luật box cho vùng lẫn loại; detector 1 lớp không tách được loại |
| D | **Định nghĩa lỗi chưa có ngưỡng** | "dưới ngưỡng thì không phải lỗi" mới có số cho vết tối (tương phản ≥ 0,30 — QĐ 217); chấm đen / mốc, abrasion nhẹ / loá, scratch nhỏ **chưa có số**; người gán và máy hiểu khác nhau |

**Chỉ số phải tăng** (lô kiểm LineVue Q4, 30 ảnh, 55 vết, trung bình 3 seed — ALN-RPT-042; "mục tiêu" là **đề xuất của Claude, chưa chốt** — xin tư vấn ở Q7):
| Chỉ số | Hiện nay (bản nháp tốt nhất "Hạng 1") | Mục tiêu đề xuất | Vấn đề liên quan |
|---|---|---|---|
| Precision @IoU 0,3 | **0,27** | ≥ 0,50 | B · D |
| Recall @IoU 0,3 | **0,38** | ≥ 0,60 (kể cả box "báo người") | A · C |
| F1 @IoU 0,3 | **0,32** | ≥ 0,50 | A · B · C |
| Precision / Recall @IoU 0,5 | 0,14 / 0,20 | ≥ 0,35 / ≥ 0,40 | A (box đúng hình vết) |
| Box máy / ảnh | 2,6 (vết thật 1,8) | ≈ 1,8–2,2 | B |
| Thao tác người / ảnh (chỉnh · xoá · vẽ) | **2,59** (0,41 · 1,44 · 0,73) | **< 1,83** (= vẽ tay toàn bộ) | tất cả |
| Xoá / ảnh | 1,44 | ≤ 0,7 | B · D |
| Gọi đúng lớp (máy gợi ý, người xác nhận — mức L1) | chưa đo trên LineVue (Hydro scratch P 0,61) | mỗi lớp P ≥ 0,60 · R ≥ 0,60 | C · D |
| Mask nháp đúng hình vết | LineVue chưa có thước; Hydro scratch IoU 0,22 | scratch: ≥ 80 % mask giữ góc vết > 10° | A |
Ghi chú: vẽ tay toàn bộ = 1,83 thao tác / ảnh; nháp chỉ lợi về **thời gian** khi vẽ 1 box tốn hơn ≈ 1,7 lần xoá 1 box (chưa đo giờ thật). Audit box bị xoá (EXP-045): ≈ 22 % box bị xoá (19 / 85, mẫu chọn vì bị xoá) thực ra là vết thật chưa vẽ → đáp án còn thiếu vết; **không** suy ra được precision thật cao hơn bao nhiêu (đính chính v0.8 — GPT chỉ ra).

**Chúng tôi cần bạn:** (a) chọn phương án ở từng điểm Q1–Q12 (§1.6) **và nói vì sao**; (b) đánh giá bảng đặc tính có thật sự giúp tăng các chỉ số trên không, vai trò nào; (c) chỉ ra chỗ thiết kế / đo có thể **tự lừa**; (d) nói thẳng chỗ chúng tôi sai.

### 1.2 Hiện trạng (số V0 = máy đo / chạy thật, 0 USD)
**a) Dữ liệu · chuẩn nhãn · ràng buộc**
- Chuẩn nhãn = chuyên gia Hydro-Québec, 7 lớp: long scratch · deposit · crushed · welded strand · spaced strand · bent strand · broken strand (LineVue có thêm abrasion; không có lớp "other").
- **Hydro** (bộ công khai CableInspect-AD): 3 cáp C1 / C2 / C3, 9 video, box + **mask chuyên gia**. **LineVue** (khách): 2.241 ảnh (1.408 không trùng, đã cắt dải cáp), **không có mask**, box người vẽ ít (vd 171 box scratch).
- Pipeline nháp: RF-DETR Small 1 lớp (khởi tạo Hydro, học thêm 23 ảnh LineVue) tìm vùng nghi → luật "Hạng 1" chọn box → người sửa trong CVAT. RF "thấy" gần đủ vết nhưng kèm nhiều box rác; luật giữ / bỏ làm mất một phần vết thật.
- Ràng buộc: chỉ máy chủ dự án (GPU RTX 2060 6 GB / CPU), **0 USD**, không API trả tiền; hạn chế giờ vẽ nhãn tay của chủ dự án.

**b) Bảng đặc tính là gì.** File Excel chính (`REF-018 V2`, sheet `BANG_CHINH`), code đọc thẳng. Mỗi dòng = **lớp × chỉ tiêu đo pixel**; cột: Lớp · Tầng (1 chính · 2 xác nhận · LOẠI · QUYẾT = luật) · Chỉ tiêu · Đơn vị · Chiều · **HYDRO** (ngưỡng · dải p10–p90 · AUC · n) · **LINEVUE** (như trên) · **CHUẨN CHUNG** (ngưỡng z máy đọc · hành động) · Trạng thái · Nguồn. Hiện 64 dòng / 9 lớp; scratch khảo sát đủ, lớp khác phần lớn số tạm / sơ bộ.
Chỉ tiêu (5 nhóm), tính **tương đối so nền cáp cùng video** (z = (giá trị − trung vị nền) ÷ MAD nền; độ dài theo **bề rộng 1 sợi**): (1) độ sáng L* tb / p10 / p90, tỉ lệ pixel sáng / tối, tương phản · (2) kết cấu: đồng hướng vân coh, góc lệch hướng, cạnh, nhám |Laplace|, bóng mịn · (3) màu CIELAB C* a* b* · (4) hình học: dài, rộng, thuôn, diện tích, số mảnh, **góc trục vết so hướng sợi** · (5) hình dạng sợi / cáp (lõm viền, khe): **chưa có**.
Vai trò mong đợi: **V1** gọi tên lớp cho box máy · **V2** lọc box rác (nền, bóng, loá, bụi / mốc) · **V3** chuẩn chung cho khách mới ít ảnh (QĐ 259: *"khi có khách khác new data vào thì AutoLine phải hiểu đặc tính và nhận dạng label ngay cho dù họ chỉ có vài image"*) · **V4** định nghĩa lỗi có số (người và máy dùng chung).

**c) Đã làm được gì**
| Thử nghiệm | Làm gì | Kết quả chính | Kết luận |
|---|---|---|---|
| **Khảo sát ĐỦ scratch Hydro** (515 box · 24 vết · 142 mask) | đo mọi box, thống kê theo vết | trên **mask**: nhám · cạnh AUC 0,89 (100 % vết đúng chiều), tỉ lệ pixel sáng 0,92; **góc trục 10–32°, 100 % vết > 10°** (bent 1,9°); trên **box** chỉ AUC ≤ 0,73 | đặc tính scratch Hydro rõ — **chỉ khi có vùng đúng hình vết** |
| **EXP-094** deposit LineVue (431 điểm người chấm) | bản đồ đặc trưng | L* p10 AUC 0,76 · coh 0,74; màu nâu ≈ nền | MỘT PHẦN; khảo sát cũ sau đó bỏ, làm lại (QĐ 261) |
| **EXP-095** 8 lớp × Hydro + LineVue (665 vết) | chữ ký từng lớp, kiểm chéo nguồn | **trong cùng nguồn** mỗi lớp có chữ ký AUC 0,85–1,00; **chéo nguồn 0 / 8 lớp giữ ngưỡng** (vd deposit nhám: Hydro thấp hơn nền, LineVue cao hơn nền) | **8 / 8 RIÊNG NGUỒN** (sơ bộ — đo trước khi review ảnh) |
| **EXP-096** luật scratch trên 7 lớp Hydro, bỏ-1-cáp | góc ≥ 10° + (nhám HOẶC cạnh) + dấu hiệu tầng 2 | P tự nhận 0,58–0,71 · R ≤ 0,63; nhầm chính **crushed, broken**; nhận dạng cáp từ nền **9 / 9 video**; ngưỡng theo cáp P 0,78 | KHÔNG ĐẠT |
| **EXP-097** chữ ký 7 lớp theo cáp (17 chỉ tiêu), lớp gần nhất + "báo người" khi sát nhì | 959 mask + 12.791 cửa sổ nền | scratch **P 0,61** (cả nền) · **0,84** (chỉ trong vết) · R 0,43 · R + báo 0,65; spaced 0,97 · welded 0,75 · deposit / crushed / broken 0,13–0,25 · bent 0; **nền bị gán lỗi 29 %**; bỏ-1-cáp scratch P 0,25 | **scratch ĐẠT L1** (QĐ 265) |
| **EXP-098** luật scratch đo trên **box**, kiểm 171 box scratch LineVue | ngưỡng đặt trên box Hydro | **P 0,84** · R 0,12 · R + báo **0,38**; nền bị gọi scratch < 1 % | KHÔNG ĐẠT (đúng nhưng bỏ sót > 50 %) |
| **EXP-099** SAM 3 vẽ mask từ box (so mask chuyên gia Hydro) | IoU / góc | mảng: welded 0,59 · broken 0,53 · deposit 0,51 · crushed 0,47 (precision 0,68–0,98); **scratch 0,22 · spaced 0,17** (tràn sang sợi bên → 62 % scratch mất góc) | **4 lớp mảng ĐẠT L1 mask nháp** (QĐ 266); scratch không |
| **EXP-100** Mask2Former (học mask Hydro, 3 seed) trên 30 box scratch LineVue | % mask lệch sợi > 10° | M2F 33 / 43 / 68 % (TB 48 %) · SAM 3 50 % · **pixel lệch nền 69 %** · (Hydro chuyên gia 93 %); 0 / 30 box M2F gán long scratch | KHÔNG ĐẠT |
| Bảng trong pipeline (EXP-079 / 081 / 083) | áp sau RF để lọc / gợi lớp | chưa hiệu quả đo được (ngưỡng đặt trên box chuyên gia, áp trên box máy; box đúng đã bị cắt trước) | chưa hiệu quả |

**d) Bản nháp tốt nhất hiện nay và kế hoạch đã đề ra nhưng CHƯA triển khai** (báo cáo meeting 12/11 — ALN-RPT-042 / RPT-039)
Bản nháp tốt nhất = **"Hạng 1" (B3 — chỉ RF-DETR, cùng model ngày 4/11, thay luật sau model, tắt GPT)**: số ở bảng §1.1 (Q4: P 0,27 · R 0,38 · F1 0,32 @0,3 · 2,59 thao tác / ảnh; pilot P 0,44). Cái tăng đến từ **luật sau model** (ngưỡng điểm + tối đa 7 box / ảnh · chỉ giữ box trên dải cáp · nối mảnh vết dài khe ≤ 0,5 sợi · bỏ trùng bằng IoU thay IoMin · tắt GPT); train lại 4 lần không thắng. **RF thô đã chạm 96–98 % vết — vết mất ở bước luật giữ / bỏ box**, và recall giảm 0,45 → 0,38.
Phân tích box rác của báo cáo đó (≈ 3 / 4 box bị xoá): (1) **chấm / mảng chưa có định nghĩa** (chấm đen, bụi, mốc) ≈ 1 lần xoá / ảnh, bụi / bẩn / mốc = 43 % rác thật · (2) **vùng scratch dày đặc** = 31 % thao tác ở Q4 (người 1 box dài, máy nhiều box ngắn; vd 1 ảnh: 2 vết đáp án ↔ 10 box máy) · (3) mép cáp, khe sợi, chấm nhỏ 0,2–0,7 xoá / ảnh · (4) đáp án thiếu vết: ≈ 22 % box bị xoá (19 / 85) là vết thật chưa vẽ. Đo "dày đặc ↔ vết đơn" bằng mật độ / khoảng cách / hướng: chưa tách được (điểm ≈ 0,5).
Kế hoạch đề ra trong báo cáo và **tình trạng 13/11**:
| # | Kế hoạch (RPT-042) | Tình trạng |
|---|---|---|
| 1 | Viết luật box vùng dày đặc (scratch gần nhau < X sợi → 1 box vùng; X chốt từ 40 ảnh cắt mẫu người đánh dấu) | **chưa làm** (40 ảnh cắt sẵn, chưa đánh dấu) |
| 2 | Máy gộp box nhỏ trong vùng dày đặc theo cùng luật (mở rộng luật nối vết dài) | **chưa làm** (chờ 1) |
| 3 | Định nghĩa chấm tối (deposit ↔ bụi / mốc) bằng ngưỡng cỡ **theo từng bộ dữ liệu**, rồi lọc | **đang làm gián tiếp** qua khảo sát đặc tính (§1.5) — deposit LineVue phải làm lại (QĐ 261); chưa có bộ lọc |
| 4 | Bổ sung đáp án chỗ thiếu vết thật, rồi nới ngưỡng điểm / top-7 để lấy lại recall | **chưa làm**; đang chuẩn bị nhãn qua trang review 10.249 box RF (ALN-282) |
| 5 | Chấm **một lần** Hạng 1 trên bộ gold mù E3 (chưa từng dùng để chỉnh) | **chưa làm** (ALN-030 chờ) |
| 6 | Đo giờ từng loại thao tác trong CVAT (xoá / chỉnh / vẽ) — quyết định nháp có lợi không | **chưa có** (phía Kinectrics) |
| 7 | Bộ lọc rác rồi nới giới hạn để recall về 0,5–0,6 | **chưa làm** — bảng đặc tính dự kiến làm bộ lọc này (V2) nhưng chưa đạt |
Từ 12/11 công sức chuyển sang **khảo sát đặc tính từng lớp** (EXP-094 → 100) thay vì triển khai 1–7; chưa có đợt chạy pipeline nào mới trên Q4 / E3.

**e) Tổng kết sau B3 (báo cáo nội bộ ALN-RPT-044, 13/11)**
Kế hoạch tổng thể lập ngay sau B3 (6 việc KH) và tình trạng:
| KH | Việc | Mục đích / mong đợi lúc lập | Tình trạng 13/11 |
|---|---|---|---|
| 1 | Đổi bản nháp Stage 1 sang B3 | nền chung cho mọi thử nghiệm sau; Q4 thao tác 4,19 → 2,59 / ảnh (đã đo) | chờ chủ dự án quyết (chặn KH-6) |
| 2 | Vùng xước dày đặc — tìm K vết theo luật box vùng đã có (không đổi luật) | giảm xoá box nhỏ trong vùng; mong thao tác giảm ≥ 0,18 / ảnh trên Q4 (trần −1,36) | chưa làm (chờ / bị chặn) |
| 3 | Vết dài vỡ mảnh — đo khe thật giữa các mảnh trước (không nới khe > 0,5 sợi) | biết vì sao luật 0,5 sợi chưa gộp hết | chưa làm |
| 4 | Một trạng thái "xám" (không chữ) thay 6 chữ cờ cảnh báo | người nhìn ít, nhận nhanh; có thể không đạt (cờ không bật ở 2 lô) | đang làm, chưa có kết quả |
| 5 | Tô nền ngoài dải cáp LineVue | bớt box rác ngoài cáp — chỉ mở nếu ≥ 20 % box rác B3 ở ngoài / mép dải | chưa làm (hoãn sau KH-2) |
| 6 | Chấm **một lần** B3 trên bộ gold mù E3 (20 ảnh · 60 vết) | số chính thức cho bàn giao L1; mong F1 @0,3 ≈ 0,3 | chưa làm (sau KH-1) |
**Vì sao KH-1…6 chưa làm:** (1) kế hoạch lập 12/11 ở dạng nháp, cần chủ dự án quyết KH-1 và duyệt từng kế hoạch thử nghiệm trước khi chạy (quy tắc dự án) — chưa quyết / duyệt; KH-6 phụ thuộc KH-1 · (2) ngay sau đó chủ dự án đặt chủ trương mới **khảo sát toàn bộ đặc tính từng lớp cho khách mới ít ảnh** → mọi công sức chuyển sang §1.5 · (3) bên soạn (Claude) không nhắc lại KH-1…6 như việc chính ở các phiên sau, chỉ ghi "còn treo".
Việc mới phát sinh, còn treo: tạo box **từ vùng** (RF thô ngưỡng thấp → mask → hợp vùng trên dải cáp → box) thay chọn từng box theo điểm · người review 10.249 box RF trên 1.408 ảnh LineVue để có nhãn làm thước · hiệu chỉnh ngưỡng bằng k = 1 / 3 / 5 ảnh khách mới · ghép Hydro + LineVue khi đặt ngưỡng.
**5 điều đã học sau B3:** (1) đặc tính lỗi **riêng nguồn / riêng cáp** — chưa có "một số chung", khách mới cần nhận dạng cáp + hiệu chỉnh vài ảnh · (2) **đo đúng vùng vết quyết định tất cả** (mask AUC 0,89 ↔ box 0,73) — LineVue chưa có cách lấy vùng vết mảnh · (3) luật 1 lớp đánh giá quá cao khi chỉ đo trên chính lớp đó — phải kiểm trên đủ 7 lớp + nền cùng lúc · (4) bảng đặc tính hợp vai trò **gọi lớp sau RF** hơn tách lỗi ↔ nền · (5) tiêu chí ĐẠT phải **neo đường cơ sở + mức L1 / L2 / L3**.
**Đánh giá:** sau B3 chưa tăng được chỉ số pipeline; có thêm hiểu biết đo được về từng lớp. Hai hướng — kế hoạch pipeline (KH-1…6 + 7 việc ở d) và khảo sát đặc tính (§1.5) — đang chạy tách rời, chưa nối với nhau (xem Q12).

**f) Kết quả của nhóm khác trong dự án: VLM + RAG truy xuất ảnh trên Hydro** (bảng chép từ báo cáo nhóm, chủ dự án gửi 13/11; ảnh gốc `ALN-CONS-065/nhom_rag_hydro_1.png` · `_2.png`; chưa có chi tiết model / tập kiểm / cách chia)
Cách làm (RAG truy xuất ảnh): ảnh cần gán → embedding → tìm **1 vết mẫu giống nhất** trong kho (TOP_K = 1) → đưa ảnh mẫu (+ nhãn / box) vào prompt → **GPT quyết định** (có lỗi không, ở đâu, lớp gì). Prompt L3 / L4 = hai kiểu prompt của nhóm.
| Cấu hình | P@0,3 | R@0,3 | F1@0,3* | P@0,5 | R@0,5 | F1@0,5* | Báo nhầm khung lành | Báo nhầm lỗi lớp khác | giây / lần |
|---|---|---|---|---|---|---|---|---|---|
| L3, không RAG | 0,484 | 0,446 | 0,46 | 0,389 | 0,363 | 0,38 | 0,043 | 0,343 | 2,22 |
| L3 + RAG | 0,476 | 0,384 | 0,43 | 0,325 | 0,263 | 0,29 | 0,014 | 0,471 | 2,33 |
| **L4, không RAG** (nhóm kết luận tốt nhất chung) | 0,530 | 0,512 | **0,52** | 0,421 | 0,405 | **0,41** | 0,071 | 0,429 | 2,64 |
| L4 + RAG — mẫu = vết cắt, ngữ cảnh ảnh gọn (tốt nhất của RAG) | **0,586** | 0,443 | 0,50 | 0,386 | 0,293 | 0,33 | **0,000** | 0,371 | 2,46 |
| L4 + RAG — mẫu vết cắt, ảnh + box | 0,549 | 0,449 | 0,49 | 0,365 | 0,302 | 0,33 | 0,086 | 0,471 | 2,68 |
| L4 + RAG — mẫu vết cắt, **chỉ chữ** | 0,480 | **0,535** | 0,51 | 0,350 | 0,395 | 0,37 | 0,114 | 0,586 | 2,81 |
| L4 + RAG — mẫu = **cả ảnh** | 0,396 | 0,414 | 0,40 | 0,212 | 0,220 | 0,22 | 0,129 | 0,529 | 3,83 |
\* F1 do Claude tính từ P / R. *So sánh (khác tập, không so thẳng):* AutoLine tốt nhất trên Hydro = GPT zero-shot P 0,42 · R 0,30 · F1 0,35 @IoU 0,5.
**Nhận xét của nhóm soạn (đã trao đổi với chủ dự án):**
1. RAG ảnh **giảm báo nhầm** (khung lành 0,071 → 0,000) và tăng precision **chỉ ở IoU 0,3** (0,530 → 0,586); ở IoU 0,5 precision **giảm** (0,421 → 0,386) → tìm đúng chỗ hơn nhưng box lỏng; recall giảm (0,512 → 0,443). Tốt nhất của RAG ≠ tốt nhất chung.
2. Mẫu = vết cắt tốt hơn cả ảnh trên mọi chỉ số (embedding cả ảnh bị nền cáp chi phối). Đổi prompt L3 → L4 tăng nhiều hơn thêm RAG → RAG ảnh chưa phải đòn bẩy lớn nhất (1 model, TOP_K = 1 — chưa khái quát).
3. **RAG chỉ tốt bằng kho mẫu:** lớp chưa có định nghĩa (vd **abrasion** — Hydro không có lớp này; LineVue chỉ có thang tạm; ranh giới abrasion ↔ loá ↔ scratch nhẹ chưa có số) thì RAG **truyền sự mơ hồ vào GPT**; TOP_K = 1 khuếch đại một nhãn sai. Bản "chỉ chữ" recall cao nhất nhưng báo nhầm nhiều nhất → chữ mơ hồ làm GPT gán rộng tay.
4. **Chưa kiểm:** (a) kho mẫu có tách theo **video / vết** với ảnh kiểm không (Hydro 3.864 box = 193 vết thật — cùng vết quay nhiều khung → mẫu có thể chính là đáp án) · (b) mỗi lần gọi hỏi **một lớp biết trước** hay tìm mọi lớp (cột "báo nhầm lỗi lớp khác" gợi ý từng lớp — đề bài dễ hơn AutoLine) · (c) recall tính theo box / vết / khung, cỡ tập kiểm, số lần chạy · (d) model nào, chi phí (AutoLine chỉ chạy máy nội bộ, 0 USD — gọi GPT trả tiền không dùng được trong vận hành).
5. Hướng đánh giá: **"RAG đặc tả"** (tra chuẩn lỗi · ngưỡng · thẻ lớp) có tiềm năng hơn RAG ảnh vì vấn đề lớn nhất về precision là định nghĩa lỗi — **nhưng** ngưỡng trong bảng là số đo pixel (coh, z nhám, góc trục) GPT nhìn ảnh không áp được → phải **code đo trên vùng vết rồi tra chuẩn**; mà LineVue chưa có vùng vết (K1) và đặc tả còn riêng nguồn (EXP-095). Recall lại vướng ở luật giữ / bỏ box sau RF (RF thô chạm 96–98 % vết), định nghĩa không giải được.
Thứ tự đề xuất: **định nghĩa có số → code đo → tra chuẩn (RAG đặc tả) → kho ảnh mẫu đã lọc theo chuẩn (RAG ảnh)**; song song sửa luật giữ / bỏ box (KH-1…6). Bản chạy nội bộ không GPT: bảng đặc tính + **DINOv2-kNN** trên box RF (kho vết có nhãn + kho mẫu rác / nền) để gợi lớp và lọc rác — dự án đã có DINOv2-kNN gọi lớp 0,70 trên 2.452 vùng Hydro, **chưa dùng để lọc rác**.

### 1.3 Vấn đề (trở ngại đang gặp)
| # | Trở ngại | Chặn chỉ số / vấn đề | Bằng chứng |
|---|---|---|---|
| K1 | **Không có vùng đúng hình vết trên LineVue** (không mask). Box loãng; SAM 3 / Mask2Former phủ cả box thành khối; pixel lệch nền tốt nhất mới 69 % giữ góc | A · R · mask | KHAO_SAT box ≤ 0,73 vs mask 0,89 · EXP-098 / 099 / 100 |
| K2 | **Ngưỡng không chuyển nguồn / cáp** — z theo nền cùng video chưa đủ; có chỉ tiêu đổi chiều giữa nguồn / cáp | V3 · mọi chỉ số LineVue | EXP-095 0 / 8 · EXP-097 bỏ-1-cáp P 0,25 · coh đổi chiều C2 / C3 |
| K3 | **Tách lỗi ↔ nền bằng bề mặt yếu** — 29 % cửa sổ cáp lành bị gán lỗi | B · precision | EXP-097 |
| K4 | **Lớp chồng nhau**: scratch ↔ crushed ↔ broken (cắt chéo, nhám); deposit ↔ mốc / bụi; abrasion ↔ loá | C · D · gọi lớp | EXP-096 / 097 · RPT-038 §9d |
| K5 | **Vết mảnh vỡ mảnh**: 1 vết → nhiều box; luật gộp chỉ gộp khe ≤ 0,5 sợi | A · recall @0,5 · thao tác | EXP-064 (62 % số vết "đúng chỗ, sai hình" ở Q4) |
| K6 | **Vùng dày đặc lẫn loại chưa có luật** (cùng loại → 1 box vùng; khác loại → tách — máy 1 lớp không tách được loại; số K vết / X % phủ chưa có) | C · recall · precision | audit EXP-045 (box máy phủ 3 loại) |
| K7 | **Ngưỡng "là lỗi / không lỗi" chưa có số** cho chấm đen / mốc, abrasion nhẹ / loá, scratch nhỏ | D · precision · xoá / ảnh | QĐ 217 chỉ vết tối · BANG_CHINH "chờ khảo sát" |
| K8 | **Ít mẫu**: bent 15 vết (C1 chỉ 1), corrosion 2 chỗ, abrasion không có ở Hydro; LineVue ít box người cho hầu hết lớp | gọi lớp | EXP-097 · BANG_CHINH |
| K9 | **Thước LineVue thiếu**: không mask đáp án, box người ít; chờ người review 10.249 box RF nháp (trang ALN-282) | mọi đánh giá LineVue | ALN-282 |
| K10 | **Tiêu chí ĐẠT từng đặt sai tầng** (P ≥ 0,90 kiểu tự nhận không người, trong khi baseline P ≈ 0,3 và người xem mọi box ở L1) → đã sửa QĐ 265 / 266, cần khung chuẩn | đánh giá | tranh luận T22 / T23 |
| K11 | **Vai trò bảng trong pipeline chưa chốt**: lọc trước / sau RF, gợi lớp hay tự nhận; cấu hình nháp chưa đọc dòng nào của bảng | tất cả | RPT-038 §9c |
| K12 | **Nhóm chỉ tiêu 5 (hình dạng sợi / cáp) chưa có** — cần cho crushed (lõm viền), bent / broken / spaced | C · gọi lớp | BANG_CHINH crushed `vien` "X, Y CHƯA" |

### 1.4 Hướng chúng tôi đề xuất (Claude — chưa chốt)
| # | Đề xuất | Nhắm vấn đề / chỉ số |
|---|---|---|
| P1 | **Bảng = bộ gọi lớp + cờ SAU RF, không phải bộ tìm vết.** RF lo "có lỗi không"; bảng lo "lỗi gì" (V1) ở mức L1, theo từng lớp đã ĐẠT (scratch chữ ký QĐ 265; 4 lớp mảng mask SAM QĐ 266) | C · D · gọi lớp |
| P2 | **Vùng vết scratch LineVue = pixel lệch nền + lọc đường xước theo hướng** (ridge / Gabor, hướng lệch sợi > 10°) thay mask seg; dùng luôn để **nối mảnh cùng hướng** thành 1 vết | A · K1 · K5 · recall · IoU 0,5 |
| P3 | **Đo "phần lệch mạnh nhất trong box"** (p90 nhám theo cửa sổ con ~1 sợi) thay trung bình lõi box | A · recall EXP-098 |
| P4 | **Ngưỡng "là lỗi" có số cho D** (chấm / mốc · abrasion nhẹ / loá · scratch nhỏ): dài theo sợi × tương phản × kết cấu; chọn trên tập phát triển, kiểm 1 lần | D · precision · xoá / ảnh |
| P5 | **Luật vùng dày đặc**: cùng loại ≥ K vết → 1 box vùng (chấm kiểu `iscrowd`); lẫn loại → box vùng + **danh sách lớp gợi ý** từ bảng (không ép tách khi máy 1 lớp) | C · recall · thao tác |
| P6 | **Khách mới: nhận dạng cáp từ nền (9 / 9) + hiệu chỉnh ngưỡng theo cáp bằng k = 1 / 3 / 5 ảnh có nhãn**; bảng lưu "ngưỡng theo cáp + cách hiệu chỉnh", không một số chung | V3 · K2 |
| P7 | **Chấm lại chữ ký trên box RF có nhãn** (sau review ALN-282), bỏ lớp nền khỏi chữ ký → P thật ở chỗ dùng | B · gọi lớp |
| P8 | **Khung tiêu chí chuẩn mọi thí nghiệm:** so đường cơ sở + ghi mức L1 / L2 / L3; thước cuối = thao tác (sau này giờ) người / ảnh | K10 |
| P9 | Ghép Hydro + LineVue khi đặt ngưỡng (ALN-283) — đề xuất, chưa có bằng chứng | V3 |
| P10 | **RAG đặc tả + kho mẫu lọc theo chuẩn, chạy nội bộ:** code đo số trên vùng vết → tra BANG_CHINH → DINOv2-kNN với kho vết đạt định nghĩa + kho mẫu rác / nền → gợi lớp / bỏ box / báo người; lớp chưa định nghĩa (abrasion) không vào kho mẫu, chuyển báo người (§1.2 f) | B · D · gọi lớp |

### 1.5 Kế hoạch thử nghiệm: tìm TẤT CẢ đặc tính nổi bật của từng lớp (QĐ 259, việc ALN-278 — đang làm)
**Mục đích kế hoạch:** đặc tả từng lớp bằng số đo pixel đủ tin để giải A–D ở §1.1 và tăng các chỉ số ở bảng §1.1. Quy trình chủ dự án đặt (*"kết quả khảo sát phải ghi lại từng image từng defect từng box … phải dựa trên dữ liệu thống kê chứ không đoán kết quả bằng 1 vài dữ liệu rời rạc"*), áp **lần lượt từng lớp**, Hydro trước rồi LineVue:
1. **Gom TOÀN BỘ ảnh của lớp** (không lấy mẫu) theo nguồn: ảnh cắt quanh box + chỉ mục (ảnh · vết · box) + tấm ghép theo vết; lọc trùng khung / box trước khi đo.
2. **Người review từng hình** (đúng lớp không, vết nào lệch chuẩn).
3. **Đo đủ mọi box** — 5 nhóm chỉ tiêu, trên box và trên mask (nếu có); z so nền cùng video; ghi từng ảnh / vết / box ra bảng (xlsx / csv).
4. **Thống kê xu hướng**: μ / σ / p10–p50–p90, AUC vết ↔ nền và lớp ↔ lớp gần, % vết lệch đúng chiều; **theo từng cáp**; đơn vị = vết.
5. **Kết luận đặc tính RIÊNG Hydro và RIÊNG LineVue** → chỉ tiêu **CHUNG** 2 nguồn → **TẦNG 1** (chính) / **TẦNG 2** (xác nhận) / LOẠI; luật quyết định khoá trước khi kiểm.
6. **Ghi vào bảng** → code đọc bảng → **kiểm trên dữ liệu thật nhiều lớp** (bỏ-1-cáp + LineVue) bằng README thử nghiệm duyệt trước → **đo các chỉ số §1.1 trên lô LineVue** (P / R / F1 @0,3 và 0,5 · thao tác / ảnh).
Thứ tự lớp: deposit → long scratch → abrasion → crushed → welded → spaced → bent → broken. Thử nghiệm kế tiếp gắn đề xuất: P2 / P3 (scratch mảnh, A) · P4 (ngưỡng định nghĩa, D) · P5 (vùng dày đặc, C) · P6 (k ảnh, V3) · P7 (chấm trên box RF, B).

**Tiến độ (13/11):**
| Lớp | Hydro | LineVue |
|---|---|---|
| long scratch | ✅ bước 1–6 (515 box · 24 vết · 142 mask); luật tự nhận KHÔNG ĐẠT, chữ ký ĐẠT L1 | bước 1; đo chưa tin cậy (không mask — K1) |
| deposit | bước 1 (39 vết gom, chờ người chia nhóm keo / cháy / cạ) | **làm lại** (QĐ 261) |
| crushed · welded · spaced · bent · broken | bước 1 (đã gom); số hiện có = EXP-095 **sơ bộ** (đo trước review — lệch quy trình) | bước 1 chưa đủ (1.408 ảnh chờ phân nhóm qua trang ALN-282) |
| abrasion | — (Hydro không có lớp) | số tạm từ 47 box |

### 1.6 Câu hỏi cần tranh luận / tư vấn chi tiết
Mỗi điểm: chọn phương án + vì sao + rủi ro + **chỉ số §1.1 nào tăng, ước bao nhiêu** + cách kiểm rẻ nhất trên máy 6 GB, 0 USD.
- **Q1 — Vai trò bảng.** Trong V1–V4, vai trò nào bảng đặc tính thủ công **thật sự có lợi thế** so với (a) train detector nhiều lớp, (b) embedding (DINOv2 / CLIP + kNN), (c) model nhẹ (logistic / cây) học trên chính 17 chỉ tiêu? Bảng nên là "chuẩn giải thích" hay bộ quyết định?
- **Q2 — Scratch mảnh nhỏ (A).** Cách lấy vùng đúng hình vết mảnh (rộng ~1–2 sợi, dài ~20 sợi, cắt chéo sợi 10–30°) trên cáp xoắn có vân sợi mạnh, khi SAM 3 / Mask2Former phủ cả box? So: pixel lệch nền · ridge / Frangi / Gabor theo hướng · trừ vân sợi bằng FFT / mẫu sợi lặp · box + vài điểm trục · khác. Và cách **nối mảnh** thành 1 vết.
- **Q3 — Precision thấp (B).** Box rác chủ yếu do gì và lọc bằng gì: chỉ tiêu bề mặt (nền gán lỗi 29 %), hình học, ngữ cảnh mép cáp / bóng, hay train lại RF có mẫu âm? Bảng nên đứng trước hay sau bước chọn box?
- **Q4 — Vùng dày đặc lẫn loại (C).** Luật box và cách chấm: 1 box vùng + nhiều lớp gợi ý, hay tách theo loại? K vết và X % phủ chọn thế nào? Chấm kiểu `iscrowd` có hợp lệ cho thước LineVue?
- **Q5 — Ngưỡng định nghĩa lỗi (D).** Đặt ngưỡng "là lỗi / không lỗi" cho chấm đen / mốc, abrasion nhẹ / loá, scratch nhỏ thế nào khi nhãn "không lỗi" ít và người gán chưa thống nhất? Chỉ tiêu nào (dài theo sợi, tương phản, phá vân coh, bóng mịn, C*) và cỡ mẫu tối thiểu?
- **Q6 — Chuyển nguồn (V3).** Vì sao chuẩn hoá z theo nền cùng video vẫn không chuyển nguồn? Chuẩn hoá thêm gì (độ phân giải theo bề rộng sợi, bù bóng / chiếu sáng, cân bằng màu, tỉ lệ thay z)? Hay chấp nhận riêng nguồn + **hiệu chỉnh few-shot** — k ảnh nào đủ, đo thế nào cho trung thực?
- **Q7 — Mục tiêu chỉ số và tiêu chí ĐẠT.** Mục tiêu §1.1 (P ≥ 0,50 · R ≥ 0,60 · F1 ≥ 0,50 @0,3 · thao tác < 1,83 / ảnh) có hợp lý? Mức L1 = P ≥ 0,60 · R ≥ 0,60 (gợi lớp) và IoU ≥ 0,45 · precision ≥ 0,65 (mask nháp) có hợp lý so với công người? Chuyển sang **thao tác / giờ người** thế nào khi chưa đo được giờ thật?
- **Q8 — Cặp lớp chồng (K4) và nhóm chỉ tiêu 5.** Chỉ tiêu / cách đo nào tách scratch ↔ crushed ↔ broken? Đo hình dạng sợi (lõm viền, đứt mạch sợi, khe) bằng cách khả thi nào?
- **Q9 — Ít mẫu (K8).** Bent 15 vết, corrosion 2 chỗ, abrasion một nguồn: viết chuẩn kiểu gì (dải + KTC, mô tả định tính, mượn dữ liệu ngoài, tổng hợp)? Khi nào ghi "chưa đủ, báo người"?
- **Q10 — Thước LineVue (K9).** Cần bao nhiêu box có nhãn lớp / mỗi lớp? Lấy mẫu từ 10.249 box RF thế nào để không thiên lệch (RF chỉ đưa vùng nó đã thấy)? Thước thay thế (góc trục, thuôn) có đủ tin?
- **Q11 — Cấu trúc BANG_CHINH.** Đủ cho khách mới dùng chưa? Thiếu cột gì (cách đo / phiên bản thước, vùng box hay mask, KTC, ngưỡng theo cáp, công thức hiệu chỉnh, độ tin)? Luật quyết định nên ở bảng hay ở code?
- **Q12 — Kế hoạch khảo sát (§1.5) và thứ tự việc.** Quy trình 6 bước có đúng cách tìm **đặc tính nổi bật** từng lớp? Thiếu bước gì (đo lớp ↔ lớp ngay bước 4, độ lặp lại giữa người, cỡ mẫu tối thiểu, tách tập đặt ngưỡng / kiểm theo video)? Làm song song nhiều lớp thay vì lần lượt (chữ ký 1 lớp đứng riêng đánh giá quá cao — EXP-096)? Thứ tự P2–P7 nào tăng chỉ số §1.1 sớm nhất? **Đặc biệt:** nên tiếp tục khảo sát đặc tính từng lớp, hay **quay lại triển khai KH-1…6 (§1.2 e) và kế hoạch 1–7 của §1.2 d** (luật vùng dày đặc + gộp · bổ sung đáp án rồi nới top-7 · chấm E3 một lần) trước — vì RF thô đã chạm 96–98 % vết và phần mất nằm ở luật giữ / bỏ box? Hai hướng kết hợp thế nào?
- **Q13 — Điểm mù.** Chỗ có thể **tự lừa**: rò (đặt ngưỡng và kiểm trên cùng vết / video), chọn mẫu theo nhãn, đơn vị thống kê (box / vết / video), sửa tiêu chí sau khi thấy kết quả (QĐ 265 / 266 đã làm vậy, có ghi rõ).

- **Q14 — RAG ảnh hay RAG đặc tả (§1.2 f).** (a) Kết quả RAG truy xuất ảnh của nhóm (P@0,3 0,586 · P@0,5 0,386 · R 0,443 / 0,293, báo nhầm khung lành 0) có đáng tin / đáng theo không, khi chưa kiểm 4 điểm (tách kho theo video / vết · hỏi từng lớp hay mọi lớp · cách đếm · model / chi phí)? Thiết kế kiểm rò thế nào cho đúng trên Hydro? (b) Đồng ý hay phản bác: "vấn đề lớn nhất là định nghĩa lỗi → RAG đặc tả có tiềm năng hơn RAG ảnh"? Nếu ngưỡng là số đo pixel GPT không áp được, RAG đặc tả nên hiện thực thế nào (code đo + tra bảng · mô tả trực quan cho VLM · cả hai)? (c) Thứ tự "định nghĩa → đo → tra chuẩn → kho mẫu lọc theo chuẩn" có hợp lý? Lớp chưa định nghĩa (abrasion) xử lý thế nào trong RAG? (d) Bản nội bộ không GPT (P10: bảng + DINOv2-kNN lọc rác / gợi lớp sau RF) — kho mẫu rác / nền nên lấy thế nào, TOP_K bao nhiêu, kiểm rò ra sao; ước tăng precision LineVue bao nhiêu?

**Định dạng trả lời mong muốn:** bảng Q1–Q14 (phương án · lý do · rủi ro · chỉ số tăng ước tính · cách kiểm) + điểm tranh luận còn thiếu + **3 việc nên làm ngay để tăng precision / recall LineVue**. Nói thẳng chỗ chúng tôi sai.
