# ALN-EXP-113 — EXP-A: Quy chuẩn vẽ box (Annotation Specification v0.1 → v0.2) + kiểm tra đồng thuận
ID: ALN-EXP-113 | Version: v1.3 | Status: APPROVED — **QĐ 362** (v1.3 thu gọn Stage 0, Andy Tin #2007 "ok") · v1.2 **QĐ 361** (§3.0, Andy Tin #2000 "duyệt") · v1.1 APPROVED — **QĐ 359** (v1.1, Andy Tin #1956 "duyệt và commit"; §5 câu 5–8 theo khuyến nghị) · v1.0 APPROVED — QĐ 296 (Andy Tin #1465 "đồng ý claude ghi vào báo cáo chuyển approve": spec v0.1 · kế hoạch · K1–K9 · trang HTML cục bộ) | Date: 2026-11-13 · **bản sửa v1.1 DRAFT (16/11, gói GT — §2.13 Pixel GT Specification · §3.1 Bước B2 lượt máy-đề-xuất + đo neo · §5 câu 5–7) **→ APPROVED QĐ 359**; chưa chạy**
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (ROI từ **TR-LV** — mã tập QĐ 352) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) · gói GT cùng [FID-002 v0.7](../../docs/features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · [FID-000 §3.16](../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · QĐ [351](../../docs/records/source/20261116_andy_aln_qd351_duyet_cons075_gt_pixel_first.md) / [352](../../docs/records/source/20261116_andy_aln_qd352_bo_ma_tap_du_lieu.md)
Truy vết: SRS-S1-004 · SRS-DATA-001 · kế hoạch chuẩn [ALN-RPT-046 v1.5](../../docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md) **V4** (việc thứ 4 trong V1–V19) · backlog ALN-303 · QĐ 277 (E1–E9) · tư vấn [CONS-067](../../docs/records/consultations/ALN-CONS-067_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_QUY_CHUAN_VE_BOX.md) · thẩm định GPT [CONS-068](../../docs/records/consultations/ALN-CONS-068_20261113_CONSULTATION_REPORT_GPT_THAM_DINH_EXP113.md) (2 lần) | Bước pipeline: 8 (Gate 2 → Stage 1)
Ý kiến: [CONS-068](../../docs/records/consultations/ALN-CONS-068_20261113_CONSULTATION_REPORT_GPT_THAM_DINH_EXP113.md) (GPT 2 lần · Copilot V4 — §3c)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-113/` (ngoài git) | Dự án: AutoLine | Train: KHÔNG | Stage: 1 | Chi phí: 0 USD, CPU

---

## 0. Đối chiếu đủ — kế hoạch chuẩn V4 + Copilot (Andy Tin #1460)
**A. Từng ý của kế hoạch RPT-046 v1.5 V4 → nằm ở đâu trong README**
| Ý kế hoạch V4 | README |
|---|---|
| chuẩn hình học + ngữ nghĩa **trước** khi đánh giá máy | §1 |
| CONFIRMED_DEFECT · UNCERTAIN_CANDIDATE · NON_DEFECT | §2.2 |
| tight_box · review_roi · defect_instance | §2.3 |
| toạ độ: số nguyên / thực + làm tròn · biên inclusive / exclusive · clipping · mask cùng cỡ ảnh gốc · định dạng lưu | §2.9 |
| vết sát nhau / khác lớp / vết dài / đứt đoạn / vùng dày / bị che · `fragment_ids` | §2.6 · §2.7 |
| mức **riêng theo lớp** (`severity_label` người + `severity_features` máy) | §2.2 · §2.1 |
| số phiên bản quy chuẩn | §2.9 `spec_version` |
| 30–50 thẻ: dương · âm · khó · không vẽ · vẽ liền · vẽ tách · vùng trộn | §2.10 |
| tương phản 0,30 chỉ hỗ trợ · không dùng dài 1 sợi phủ nhận lỗi nhỏ | §2.4 |
| pilot 30 ROI phân tầng (≥ 10 vùng dày nếu có · thưa · dài · mảnh · bóng / loá · không chắc) | §3.2 |
| 2 người độc lập, không xem nhau → v0.2 → ~100 ROI video khác; thiếu → "xác nhận nội bộ" | §3.1 · §3.3 |
| không có người 2 → intra-rater, không thay inter-rater | §3.3 |
| đánh giá (1) có / không lỗi · (2) instance · (3) lớp + mức (kappa · weighted) · (4) IoU sau ghép 1–1 + box không ghép · (5) lệch diện tích / biên mask · thời gian | §3.4 · §3.5 |
| mốc nội bộ 85 % · 0,70 · 0,60 · 0,70; không đạt → sửa định nghĩa / thẻ trước khi mở rộng | §3.5 · §3.6 |
| đầu ra: Spec v0.1 → v0.2 · **Class Cards** · báo cáo bất đồng | §3.8 |
| công 2–3 phiên · Andy ~4 giờ · người 2 ~4 giờ | §4 |

**B. Từng ý Copilot (`Andy_Note/COPILOT.md`, 462 dòng, sha256 `63d8ed1819b65cba…`) → xử lý**
| # | Ý Copilot | Xử lý | README |
|---|---|---|---|
| C1 | 4 mục tiêu M1 phát hiện · M2 instance · M3 lớp · M4 hình học, không gộp 1 điểm | ✅ trùng | §1 |
| C2 | `defect_instance` nhiều fragment; không mặc định mỗi box = 1 lỗi | ✅ trùng | §2.3 · §2.6 |
| C3 | tight_box là box chuẩn chính (định vị · đo · train · hình học) | ✅ trùng | §2.3 |
| C4 | review_roi không phải instance, không dùng tính IoU / đo cỡ | ✅ trùng | §2.3 |
| C5 | **`parent_region_id`** nối instance ↔ review_roi | ✅ **thêm** | §2.2 |
| C6 | toạ độ: gốc 0 hay 1 · inclusive / exclusive · số thực · làm tròn · clipping · box cỡ 0 — CVAT / Python / RF-DETR hiểu giống nhau | ✅ **thêm chi tiết** | §2.9 |
| C7 | tight_box theo lớp, không lề chung | ✅ trùng | §2.4 · §2.8 |
| C8 | lưu `defect_id` + `fragment_ids` + `class_id` (JSON) | ✅ **thêm ví dụ JSON** | §2.9 |
| C9 | thẻ vùng dày 5 ca: nhiều scratch cùng loại · scratch + abrasion trộn · deposit cạnh scratch · vết giao nhau · vết rõ riêng trong vùng dày; không bắt tách khi ảnh không đủ | ✅ **thêm** | §2.10 |
| C10 | 2 vòng: 30 ROI pilot (không dùng tuyên bố v0.2 độc lập) · 100 ROI xác nhận (không sửa quy chuẩn giữa chừng, không sửa kết quả) | ✅ trùng + **thêm câu** | §3.1 |
| C11 | **quota pilot 6 nhóm × 5** | ✎ **gộp với kế hoạch** (≥ 10 vùng dày): 4 · 4 · **10** · 4 · 4 · 4; "gouge" → scratch (QĐ 278) | §3.2 |
| C12 | lỗi quy chuẩn nghiêm trọng ở vòng 2 → **v0.3 + tập xác nhận mới** | ✅ **thêm** | §3.6 |
| C13 | nhóm A: kappa + positive / negative agreement + confusion matrix | ✅ trùng | §3.5 |
| C14 | **nhóm B: số lỗi mỗi ROI** (so từng ROI) | ✅ **thêm** | §3.5 |
| C15 | nhóm C: **macro-F1 giữa 2 người** + kappa + weighted kappa + confusion; báo riêng cặp dễ nhầm | ✅ **thêm** — cặp: scratch ↔ abrasion · crushed ↔ scratch (gouge đã gộp) · deposit ↔ bụi / mốc / chấm đen | §3.5 |
| C16 | nhóm D: median · **P10 / P90** IoU · box không ghép · **lệch diện tích · lệch tâm · lệch dài / rộng theo sợi**; ghép 1–1 | ✅ **thêm** | §3.4 |
| C17 | báo **riêng theo lớp** · vùng dày · số bất định; kappa chung cao mà 1 lớp thấp → chưa ổn định lớp đó | ✅ **thêm luật** | §3.6 |
| C18 | **hai người cùng sai** → người thứ 3 phân xử ca khó; không có → "đồng thuận nội bộ, không phải GT chuyên gia" | ✅ **thêm** | §3.3 · §3.6 |
| C19 | **4 tệp đầu ra** + **danh mục bất đồng D1–D7** | ✅ **thêm** | §3.8 |
| C20 | không train lại RF trước khi xong V4; model không thay việc giải quyết bất đồng định nghĩa | ✅ trùng kế hoạch (V17 sau V4) | §1 |

## 0b. Quan điểm tư vấn của Claude (Andy Tin #1463 — sau khi nghe GPT 2 lần + Copilot)
**Một câu:** V4 là **bài kiểm tra độ rõ của quy chuẩn**, không phải bài chứng minh độ tin cậy của nhãn — nên làm **gọn, nhanh, đo đúng 3 thứ quyết định**, phần còn lại chỉ để tìm chỗ sửa.

| # | Claude khuyên | Vì sao |
|---|---|---|
| K1 | **3 chỉ số quyết định PASS:** (1) đồng thuận **có lỗi** (positive agreement ≥ 0,80) · (2) **số instance** khớp ≥ 85 % · (3) **kappa lớp ≥ 0,70** — chỉ cho lớp có **≥ 10 vết ghép được** | đây là 3 điều gây nhiễu nhãn train nhiều nhất (thấy / tách / gọi tên); các lớp hiếm ở LineVue (bent · spaced · broken · welded ≈ 0 vết) không thể đo bằng 30 ROI → ghi "không đủ mẫu", không đạt cũng không trượt |
| K2 | **Mức (severity) chỉ báo kèm** ở vòng pilot (weighted kappa) | mức người chọn theo chữ S1 · abrasion chưa có số · đã có 6 ngưỡng máy tạm (QĐ 290) để kiểm chéo sau — không để mức chặn việc chốt quy chuẩn lớp / hình học |
| K3 | **Hình học đo bằng Andy ↔ Andy** (vẽ lại **cùng 30 ROI pilot sau ≥ 48 giờ**, ~1 giờ), **không** bằng Andy ↔ Claude | Claude ước toạ độ kém → so với Claude chỉ đo sai số của Claude; Andy vẽ lại cho số **ổn định hình học thật** của quy chuẩn (intra-rater, ghi rõ) — rẻ nhất, có ích nhất |
| K4 | **Claude là người 2 cho ngữ nghĩa** (thấy lỗi · số instance · lớp · trạng thái) — `HUMAN_AI_PILOT` | Andy chọn (Tin #1456); hợp với phần ngữ nghĩa; nhãn Claude không thành GT (E8) |
| K5 | **Vòng 2 (~100 ROI) nên có người 2 thật** nếu tìm được (người gán nhãn bên khách / bất kỳ ai đọc quy chuẩn); không có → giữ Andy + Claude và ghi "đồng thuận nội bộ" | chỉ người thật mới cho câu trả lời "người khác áp dụng được quy chuẩn không" — là điều James / Kinectrics cần khi bàn giao |
| K6 | **Vùng dày là trọng tâm:** 10 / 30 ROI + chấm riêng | vùng dày = nơi LineVue mất công nhất (chấm vùng bớt 0,44 xoá / ảnh Q4) và chưa có quy ước đã kiểm (QĐ 291) |
| K7 | Báo kèm (để sửa quy chuẩn, **không** quyết định): negative agreement · macro-F1 · P10 / P90 IoU · lệch diện tích / tâm / dài / rộng · bảng số lỗi mỗi ROI · danh mục bất đồng D1–D8 | nhiều số với n nhỏ dễ dao động; dùng để **tìm ca xấu**, không để chấm đỗ / trượt |
| K8 | **Không chờ hoàn hảo:** Bước 0 trong 1 phiên → pilot ngay; sửa v0.2 theo bất đồng thật | thêm quy tắc trên giấy không thay được 30 ROI vẽ thật |
| K9 | Không train lại RF cho tới khi PASS (ít nhất lớp scratch + vùng dày) | nhãn chưa nhất quán thì train chỉ học cách vẽ của một người |

**Công dự kiến theo khuyên này:** Bước 0 ~1 phiên Claude · Andy: 3 ca thử + 30 ROI (~1,5 giờ) + vẽ lại 30 ROI sau ≥ 48 giờ (~1 giờ) + duyệt bất đồng (~0,5 giờ) · vòng 2: ~100 ROI (~2,5 giờ) · 0 USD.

## 1. Mục tiêu
Chốt **cách người vẽ box** (hình học + ngữ nghĩa) **trước** khi dùng nhãn để đánh giá máy — mọi số đo sau (V5–V19) phụ thuộc vào đây.
Đo **riêng 4 thứ**, không gộp vào một chỉ số (CONS-068):
| | Câu hỏi |
|---|---|
| (a) | Hai lần vẽ có cùng **thấy lỗi** ở cùng chỗ không? |
| (b) | Có cùng **số instance** (cùng tách / gộp) không? |
| (c) | Có cùng **lớp + mức** không? |
| (d) | Khi đã cùng một lỗi, **box** có giống nhau không? |
Kết quả: Annotation Specification **v0.1 → v0.2** (định nghĩa + thẻ ảnh mẫu) + **Class Cards** + báo cáo bất đồng. Không train, không đổi pipeline. **Không train lại RF trước khi V4 xong** (kế hoạch V17) — model không thay việc giải quyết bất đồng định nghĩa (Copilot C20).

---

## 2. Annotation Specification v0.1

### 2.1. Nền tảng (đã có quyết định)
| Nền | Nội dung | Nguồn |
|---|---|---|
| Lớp | **8 lớp lỗi** cây v1.1: LONG_SCRATCH (gồm gouge) · ABRASION · CRUSHED · BENT_STRAND · SPACED_STRAND · BROKEN_STRAND · WELDED_STRAND · DEPOSIT | QĐ 278 / 289 |
| Định nghĩa | lớp Hydro theo **S1** · abrasion = "mài mòn làm sáng bề mặt" (LineVue) · welded = kim loại **chảy**; sém / dộp / chảy tràn chưa đứt = deposit · crushed **phải thấy biến dạng** | QĐ 279 / 283 / 138 |
| Không lỗi | **OTHER** (bụi / mốc · chấm đen · loá · bóng · đổi màu · khe · vân · phụ kiện · ngoài cáp · oxy hoá / sủi bọt · corrosion) — **không box lỗi** | QĐ 280 / 282 / 286 |
| Mức | chữ S1 Hydro (light / important · superficial / partial / deep · partial / complete / extracted) · abrasion nhẹ / rõ / nặng | QĐ 212 / 288 / 290 |
| Nguyên tắc tư vấn | E1 không dùng box cũ làm đáp án hình học · E3 tách tight_box / review_roi / instance · E4 không dùng 0,5 sợi làm luật · E7 cho phép lớp cha + chưa chắc · E8 VLM không tạo GT · E9 người 2 | QĐ 277 |

### 2.2. Đối tượng gán nhãn và trạng thái (gắn cho **từng candidate**, không cho cả ROI)
| Cấp | Trường | Giá trị |
|---|---|---|
| ROI | `roi_review_status` | DA_XEM_HET · BO_QUA (lý do) |
| Candidate (mỗi vùng nghi) | `candidate_status` | **CONFIRMED_DEFECT** (chắc là lỗi, có lớp) · **UNCERTAIN_CANDIDATE** (nghi — **vẫn vẽ vùng** `uncertain_box`, không ép lớp) · **NON_DEFECT** (không box lỗi; chỉ ghi `hard_negative` khi là âm khó cần ghi nhận) |
| Instance | `class_id` · `class_confidence_status` | lớp v1.1 · CHAC_LOP · CHI_CHAC_NHOM_L1 · CHUA_RO |
| Instance | `severity_label` | theo lớp (§2.1); abrasion báo riêng |
| Box | `geometry_status` · `boundary_uncertain` | XAC_NHAN · BAT_DINH · true / false |
| Fragment | `fragment_id` · `instance_id` · `instance_link_status` | CONFIRMED · UNCERTAIN · NOT_LINKED |
| Liên kết vùng | `parent_region_id` | instance / fragment thuộc review_roi hoặc DENSE_REGION nào (Copilot C5) |
| Vùng dày | `DENSE_REGION` + `class_id` (+ cờ `mixed`) | annotation **cấp vùng**, không phải instance |
| Cờ | `chong_lan` · `bi_che` · `can_tach` · `dau_hieu_ghi_nhan` | |

### 2.3. Ba loại hình học
| Loại | Định nghĩa | Ai tạo | Dùng làm |
|---|---|---|---|
| **tight_box** | bao **phần pixel có bằng chứng hình ảnh trực tiếp** về lỗi | người | GT hình học, đo đặc tính |
| **review_roi** | tight_box + 1–2 sợi mỗi bên (ngữ cảnh) | máy tự sinh | xem; **không** làm GT hình học / detector |
| **defect_instance** | một đơn vị lỗi theo định nghĩa lớp + bằng chứng ảnh; **không suy chỉ từ khoảng cách box** | người | đếm instance |
| **DENSE_REGION** | vùng ≥ 3 vết cùng lớp không tách được tin cậy | người | chấm riêng vùng dày |

### 2.4. Cỡ box
1. Box **bao hết** phần lỗi nhìn thấy, **sát** nhất có thể — **không padding** (px hay sợi).
2. Không bao cả đoạn cáp dài chỉ vì lỗi nằm trên đó; **không** lấy bóng đổ, phản chiếu, nền.
3. Biên không rõ → vẽ phần xác nhận được + `boundary_uncertain = true`; **không** mở rộng để bao vùng nghi.
4. **Không có cỡ tối thiểu** (không "dài ≥ 1 sợi", không số px chung): lỗi nhỏ có bằng chứng vẫn vẽ; chưa chắc là lỗi → UNCERTAIN_CANDIDATE; dấu hiệu dưới ngưỡng nhìn thấy → không vẽ, ghi `dau_hieu_ghi_nhan` (QĐ 284).
5. Tương phản 0,30 (QĐ 217) chỉ là **dấu hiệu hỗ trợ** cho vết tối, không phải luật.
Căn cứ: CONS-067 R7 / P21 (lề 0,2 sợi ≈ 9–14 px làm IoU vết mảnh tụt mạnh) · CONS-068 G2 · kế hoạch V4.

### 2.5. Box thẳng (không xoay)
- **Chỉ box thẳng** (4 cạnh song song cạnh ảnh). Vết xiên 30° vẫn vẽ box thẳng bao trọn — box rộng hơn ở hai đầu là bình thường.
- **Không** box xoay, **không** đường trục. Hướng / góc vết + bề rộng thật do **máy đo** pixel trong box (`LONG_SCRATCH.goc_truc`, mask SAM khi cần).
- Lý do: thông lệ object detection (COCO · Pascal VOC · RF-DETR / YOLO); Hydro **95,2 %** box thẳng (2,2 % xoay ≥ 5°); hai người khó chọn cùng góc; QĐ 149 (số chính box thẳng). Box xoay chỉ phổ biến ở ảnh vệ tinh / chữ.

### 2.6. Một box hay nhiều box (gộp box ≠ gộp instance)
| Tình huống | Vẽ |
|---|---|
| Một lỗi liền, không đứt | **1 box**, 1 instance |
| Một lỗi đứt đoạn / bị che giữa, **có bằng chứng** cùng lỗi | **nhiều box** (mỗi mảnh 1), chung `instance_id`, `instance_link_status = CONFIRMED` — **không** vẽ 1 box to trùm khe |
| Không chắc hai mảnh cùng lỗi | nhiều box, `instance_link_status = UNCERTAIN`, **không tự gộp** |
| Hai lỗi cùng lớp **gần / chạm** nhau nhưng phân biệt được | **2 box**, 2 instance |
| Nhiều dấu nhỏ dày đặc **không tách được** | **1 DENSE_REGION** — không coi là 1 instance |
| Không chắc nên tách hay gộp | cờ `can_tach` |
- **Không dùng khe 0,5 sợi** (hay khoảng cách nào) để quyết định gộp (E4) — khoảng cách gần chỉ là dấu hiệu, không chứng minh cùng lỗi. Ghi khoảng khe **đo theo trục vết** để V11 tìm số.

### 2.7. Khác lớp trùng / gần nhau
| Tình huống | Vẽ |
|---|---|
| Hai lớp chắc chắn cùng vùng (vd CRUSHED + ABRASION · DEPOSIT đè BROKEN) | **2 box, 2 lớp**, cờ `chong_lan` — box chồng nhau **không** phải lỗi nhãn |
| Hai hiện tượng riêng gần nhau (vd BENT gần SPACED) | 2 box |
| **Chưa chắc lớp** (vd crushed hay abrasion) | **1 candidate**, `class_confidence_status` = CHI_CHAC_NHOM_L1 / CHUA_RO — **không** tạo 2 nhãn "cho chắc" |
| Hai lớp trong vùng dày không tách được | vẽ riêng nếu phân biệt được; không → DENSE_REGION / uncertain |
Căn cứ: Hydro **441 / 3.290** (ảnh, vết) có ≥ 2 lớp, mỗi lớp 1 box (vd 005_00 spaced + welded) · cây lớp D4.

### 2.8. Vùng box bao theo từng lớp
| Lớp | tight_box bao | Lưu ý |
|---|---|---|
| LONG_SCRATCH | toàn bộ phần vết xước nhìn thấy; đứt đoạn có bằng chứng → nhiều fragment box | vết xiên: box thẳng rộng ở hai đầu |
| ABRASION | vùng mài mòn làm sáng / phá vân | sáng mà vân còn nguyên = loá → không box |
| CRUSHED | vùng sợi **biến dạng** nhìn thấy | không thấy biến dạng → không phải crushed |
| BENT_STRAND | đoạn sợi cong / lệch **kèm phần sợi để nhận ra độ cong** | thẻ mẫu riêng |
| SPACED_STRAND | khe hở bất thường **kèm phần 2 sợi kề** | khe bụi đều = không lỗi (N03) — thẻ mẫu riêng |
| BROKEN_STRAND | vùng đứt / gãy (đầu sợi, phần lòi ra) | |
| WELDED_STRAND | vùng **kim loại chảy** | LineVue hiện 0 box (QĐ 283) |
| DEPOSIT | phần vật chất bám | chấm bụi rời → không box (OTHER) |

### 2.9. Toạ độ + định dạng lưu (chuẩn CVAT → COCO 1.0, như Hydro)
| Mục | Quy định |
|---|---|
| Gốc toạ độ | **(0, 0) = góc trên-trái** ảnh gốc; trục x sang phải, y xuống dưới |
| Kiểu số | **số thực** (pixel ảnh gốc), lưu **2 chữ số thập phân** |
| Box | `bbox = [x, y, w, h]` (COCO) — biên phải / dưới **không gồm** (exclusive): box phủ pixel từ `x` tới `x + w` |
| Đổi sang `[x_min, y_min, x_max, y_max]` (RF-DETR / Python) | `x_max = x + w` · `y_max = y + h` (cùng quy ước exclusive); khi cần pixel nguyên: `floor(x_min)`, `ceil(x_max)` |
| Clipping | box vượt ảnh → cắt về `[0, W] × [0, H]`; ghi `clipped = true` |
| Box cỡ 0 | `w ≤ 0` hoặc `h ≤ 0` sau clip → **không hợp lệ**, công cụ không cho lưu |
| Màn hình → ảnh gốc | mọi resize / zoom / pan đổi ngược về toạ độ ảnh gốc trước khi lưu; **không** lưu toạ độ màn hình |
| Vùng dày | `iscrowd = 1` |
| Mask | cùng cỡ ảnh gốc, PNG nhị phân |
| Tệp | 1 JSON / người / ROI: `spec_version` · người vẽ · `roi_id` · ảnh gốc + sha256 · thời gian bắt đầu / kết thúc · danh sách annotation |
| Kiểm 1 lần | 1 hàm chuyển đổi dùng chung cho trang vẽ, chấm điểm, xuất RF-DETR — unit test §4 |

Ví dụ 1 instance scratch đứt 2 mảnh (Copilot C8):
```json
{"spec_version": "0.1", "roi_id": "R017", "nguoi_ve": "andy", "anh_goc": "data/raw/linevue/anomaly/...jpg",
 "annotations": [
  {"id": "F001", "loai": "fragment", "instance_id": "D001", "class_id": "LONG_SCRATCH", "bbox": [812.0, 140.5, 18.0, 96.0],
   "attributes": {"candidate_status": "CONFIRMED_DEFECT", "class_confidence_status": "CHAC_LOP", "severity_label": "light",
                  "instance_link_status": "CONFIRMED", "boundary_uncertain": false, "parent_region_id": "R017"}},
  {"id": "F002", "loai": "fragment", "instance_id": "D001", "class_id": "LONG_SCRATCH", "bbox": [826.0, 260.0, 16.5, 80.0],
   "attributes": {"candidate_status": "CONFIRMED_DEFECT", "instance_link_status": "CONFIRMED", "bi_che": true, "parent_region_id": "R017"}}]}
```

### 2.10. Thẻ ảnh mẫu (khoá trước pilot)
- **30–50 thẻ**, mỗi thẻ dạy **1 quy tắc**: dương rõ · dương biên mờ · vết nhỏ có thật · vết dài + đứt đoạn · hai vết gần nhau · vùng dày · khác lớp chồng · bị che · âm khó (bóng · loá · bụi · khe sợi · phụ kiện) · chưa chắc · mức từng lớp · bent / spaced (bao phần sợi).
- Mỗi thẻ: ID · ảnh gốc + sha256 · ROI · lớp / trạng thái · **box tham chiếu do người duyệt** · quy tắc minh hoạ · lý do không vẽ cách khác. **Không box máy** (tránh neo).
- **Thẻ vùng dày bắt buộc 5 ca** (Copilot C9): nhiều scratch cùng loại · scratch + abrasion trộn · deposit cạnh scratch · vết giao nhau · vết rõ riêng nằm trong vùng dày — **không bắt tách** khi ảnh không đủ thông tin.
- Nguồn: ảnh đã xác nhận (ảnh âm REF-018 V3 phần A · 9 box M6 QĐ 284 · ảnh đại diện REF-017 / REF-018), trỏ **ảnh gốc + box** (QĐ 293).
- Ảnh thẻ (+ cụm khung ± 30) **không trùng** ảnh pilot / xác nhận — loại theo **ảnh + cụm khung** (thẻ nằm trong 15 video phát triển).

### 2.11. Không làm
không cỡ tối thiểu · không padding · không box xoay · không luật khe 0,5 sợi · không box cũ / box máy làm đáp án (E1) · VLM không tạo GT (E8) · không 2 nhãn "cho chắc" · không tính DENSE_REGION như instance.

### 2.12. Tham chiếu: Hydro vẽ box thế nào (số đo 3.864 box + bài báo ALN-REF-007)
| Mục | Hydro | Áp cho LineVue |
|---|---|---|
| Định dạng | CVAT → COCO `bbox [x, y, w, h]` + `attributes {gradation · rotation · anomaly_id}` | cùng định dạng |
| Thẳng / xoay | 95,2 % thẳng · 2,5 % xoay < 5° · 2,2 % xoay ≥ 5° (trung vị 14°) | chỉ box thẳng |
| Cỡ box | trùm rộng (scratch trung vị 1,8 × 22 sợi); *"bounding boxes lack precision"* | không dùng làm chuẩn hình học; LineVue ôm sát |
| Vùng dày | 0 box iscrowd · khe gần nhất trung vị 5,57 sợi | vùng dày là quy ước LineVue (kiểm ở đây — QĐ 291) |
| Khác lớp cùng vết | 441 / 3.290 có ≥ 2 lớp | box riêng |
| Cùng vết nhiều khung | `anomaly_id` | `instance_id` |
| Vết rất nhẹ | có thể sót; vừa / nặng vẽ đủ | vết nhỏ thấy rõ vẫn vẽ |
| Đồng thuận | ≥ 4 chuyên gia, 5 vòng rà, không đo số | đo bằng số (§3) |

---

### 2.13. Pixel GT Specification — bổ sung v1.1 (QĐ 351 / 352 / 355, [CONS-075 v1.0](../../docs/records/consultations/ALN-CONS-075_20261116_CONSULTATION_REPORT_TONG_HOP_XAY_DUNG_GT_PIXEL_FIRST.md) §4)
§2.1–§2.12 giữ. Mục này đưa **mức 1** (hiệu lực) và **mức 2** (chỉ hiệu lực khi Andy duyệt README này) vào quy chuẩn. **Định nghĩa chuẩn tắc** (pixel nào thuộc lỗi theo lớp) nằm ở **[Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) sheet `A_defect_spec` v0.4** (`configs/ref018_v3/defect_spec.yaml`: `pixel_bang_chung` · `pixel_ngu_canh` · `pixel_chong_lan` · `dinh_nghia_am`) — README này **chỉ trỏ phiên bản**, không chép (QĐ 355, GPT câu 7). Đo / ngưỡng chỉ số mask (skeleton · centerline · fragment) ở README T47 (EXP-139). EXP-113 **không** kiểm chất lượng mask; PASS (1)–(4) §3.5 chỉ là PASS quy chuẩn **box**.

**(a) Nguyên tắc (B1, mức 1):** GT = **pixel measurements + Technical Specification + Human Verification**. Pixel / thuật toán **đề xuất và đo**; người **xác nhận** có lỗi không, lớp, mức, biên. Nhãn chưa người xác nhận = `UNREVIEWED`, không phải GT. **Pixel nằm trong box ≠ pixel thuộc lỗi** (Copilot P0): box chỉ là khung bao; pixel lỗi theo định nghĩa Sổ.

**(a2) Ba vùng — không trộn (GPT P0):**
| Vùng | Nghĩa | Nguồn định nghĩa |
|---|---|---|
| `vung_bang_chung` | pixel **trực tiếp mang bằng chứng lỗi** (vd LONG_SCRATCH: chính đường vết; SPACED_STRAND: chỉ phần khe) | Sổ `pixel_bang_chung` |
| `vung_ngu_canh` | vùng rộng hơn cần nhìn để **đo** (nền cùng sợi, sợi kề, mép sợi) — **không** thuộc lỗi | Sổ `pixel_ngu_canh` |
| `mask_de_xuat` | vùng **máy tạo được** (khối pixel / SAM 3) — chỉ là đề xuất, **không** định nghĩa GT | bảng năng lực (d2) |
Pixel GT = `vung_bang_chung` người đã xác nhận; không lấy "mask máy làm được" làm GT.

**(a3) Biên + chồng lấn:** biên không rõ → `AMBIGUOUS_BOUNDARY` + lưu **vùng lõi chắc chắn**; hai hiện tượng thật trên cùng vùng (vd LONG_SCRATCH trong ABRASION) → **2 annotation**, mỗi instance mask riêng, cho phép chồng pixel, không ép một lớp thắng; cặp dễ nhầm theo `pixel_chong_lan` của Sổ (CRUSHED cần biến dạng, tối không đủ · BENT_STRAND ↔ SPACED_STRAND không tự động đổi lớp · WELDED_STRAND ↔ DEPOSIT theo QĐ 220); không phân xử được → `UNCERTAIN`.

**(b) Máy đề xuất trước (B2, mức 2) — luồng NHÃN VẬN HÀNH:** (1) **vị trí** — RF 1 lớp (nháp B) và / hoặc pixel discovery · (2) **vùng / mask** — chỉ ở lớp có bằng chứng (bảng (d2)) · (3) **box suy từ mask / vùng pixel khi có; không có mask hợp lệ → giữ box đề xuất, chuyển người** · (4) người **luôn được sửa**: chỉnh biên · thêm / bỏ vết · tách / gộp · UNCERTAIN · đổi lớp — không vẽ tay từ đầu. Nhãn vận hành đã người verify **được train** (TR). **Luồng Gold** khác — xem (e).

**(c) Trạng thái của pixel engine (B10, mức 1):** `MASK_PROPOSED` · `NO_VALID_MASK` · `MULTI_FRAGMENT` · `AMBIGUOUS_BOUNDARY` · `NEEDS_HUMAN_DRAW`. **`NO_VALID_MASK` / `UNREVIEWED` / `UNCERTAIN` không bao giờ thành `NON_DEFECT`** — ở giao diện, tệp xuất và thống kê.

**(d) Cột theo lớp → Sổ đặc tính.** Định nghĩa 3 vùng + "không tính là lỗi" của 8 lớp + OTHER: đọc Sổ v0.4 sheet A (tên lớp chuẩn `LONG_SCRATCH · ABRASION · DEPOSIT · CRUSHED · SPACED_STRAND · BENT_STRAND · BROKEN_STRAND · WELDED_STRAND · OTHER`).

**(d2) Bảng năng lực công cụ — benchmark, KHÔNG phải định nghĩa GT (GPT P1 · Copilot P0):** mọi số **EXPLORATORY**; "ra khối" ≠ recall mask; SAM IoU trên mẫu chọn sẵn ≠ mask coverage của Gold (FID-000 M7).
| Lớp | Đề xuất vùng / mask | Số (nguồn · bộ · đơn vị) | Gọi lớp (ứng viên) | Số gọi lớp (nguồn) |
|---|---|---|---|---|
| LONG_SCRATCH | **chưa có cách tốt** → box chặt RF, `NO_VALID_MASK` khi không ra | SAM 3 IoU 0,22 (EXP-099 · **Hydro** mask chuyên gia) · ra khối 58 % (EXP-138 · **LineVue** box Andy) | DINOv2 + GPT tên tự do (cần duyệt USD) | CONS-075 §4b |
| ABRASION | **khối pixel** (`nen_theo_soi_v3`) | ra khối 86 % (EXP-138 · LineVue) — Hydro không có lớp này | khối + 17 chỉ tiêu (C2), **không DINOv2** | C2 khối 0,651 (343 box, CONS-075 §3b) |
| DEPOSIT | khối pixel · SAM 3 | ra khối 85 % (EXP-138 · LineVue) · SAM 3 IoU 0,51 (EXP-099 · Hydro) | DINOv2 + đặc tính | CONS-075 §4b |
| CRUSHED | SAM 3 | IoU 0,47 (EXP-099 · Hydro) | DINOv2 + chỉ tiêu; **người chọn lớp** tới khi kiểm chuyển nguồn | CONS-075 §4b |
| SPACED_STRAND | SAM 3 ✗ → box khe, `NEEDS_HUMAN_DRAW` | IoU 0,17 (EXP-099 · Hydro) | DINOv2 | 0,94 (Hydro, CONS-075 §4b) |
| BENT_STRAND | SAM 3 ✗ → `NEEDS_HUMAN_DRAW` | IoU 0,31 (EXP-099 · Hydro) | **không tự động gọi tên** — người chọn (T32e) | — |
| BROKEN_STRAND | SAM 3 | IoU 0,53 (EXP-099 · Hydro) | DINOv2 | 0,84 (Hydro, CONS-075 §4b) |
| WELDED_STRAND | SAM 3 | IoU 0,59 (EXP-099 · Hydro) | DINOv2 | 0,88 (Hydro, CONS-075 §4b) |
| OTHER / NON_DEFECT | — | — | không box lỗi; `hard_negative` khi cần | — |
Profile Hydro và profile LineVue của cùng một bộ (vd DINOv2) là **hai profile khác nhau** (Copilot) — ghi rõ khi dùng.

**(e) Luồng GOLD (ô 28a) — Gold protocol (B4, mức 2; làm ở T35, không làm trong pilot này):** máy **vẫn đề xuất trước** (QĐ 351 B4, Andy #1897 — **không** theo đề xuất Copilot "Gold không xem máy lượt đầu") nhưng: nguồn đề xuất **đóng băng, khác bản đang chấm** (hash trong manifest TG) · **trộn, ẩn nguồn** = ẩn **tên** nguồn khỏi người verify, **không xoá provenance**; người vẫn thấy vị trí / hình đề xuất → bộ nhãn ghi **`machine_assisted`**, **không** gọi `annotation_blind` (FID-000 M4) · người **xem toàn ảnh**, ghi `nguon_box` · lưu **G1 / G2 / bản cuối không ghi đè** + exposure · 4 cờ độc lập + `prior_proposal_exposure` · tổ hợp nghiệm thu theo [FID-002 v0.7 §3.4](../../docs/features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · chấm theo [FID-000 §3.16 M4–M6](../../docs/features/ALN-FID-000_20261029_THUOC_DO.md). Gold **không train**. Kết quả B2 **không** thay điều kiện độc lập của Gold. Thay G1 cũ ("người khoanh trước, máy không chỉ chỗ" — QĐ 325) **khi README này được duyệt**.

**(f) Mã tập (QĐ 352 / 353):** ROI pilot + xác nhận lấy từ video **TR-LV** + **CA-LV-old** (`old_old_video_1–4` — vai chính CA theo FID-002 v0.7 §3.2; nhãn pilot không vào train nên không trái vai CA); **không** từ tập con VA-LV-e3 · VA-LV-q4 (+ cụm khung ± 30) · video EF-LV-p09 · TG-LV-v1 / v2 · TR-LV-c39. Kiểm bằng manifest theo **video + cụm khung** (`chon_roi.py`), không chỉ theo tên tập. Nhãn pilot + xác nhận = **dữ liệu đo quy chuẩn**, mã **`CA-LV-x113`** (QĐ 358, FID-002 v0.7 §3.2; `chan_train`), không thành TG.

**(g) Provenance từng box ↔ FID-000 M6 (QĐ 354 / 355):**
| Thao tác người | `nguon_box` | Nhóm M6 | Lineage bắt buộc |
|---|---|---|---|
| giữ nguyên đề xuất | `may_de_xuat` | máy đề xuất | `proposal_id` |
| sửa biên / mask / lớp (một hoặc nhiều) | `nguoi_sua` | máy đề xuất | `proposal_id` + loại sửa (`hinh_hoc` / `lop` / `mask`) |
| **tách** 1 đề xuất thành nhiều box / fragment | `nguoi_sua` | máy đề xuất | mỗi box con giữ `proposal_id` cha — **không** ghi `nguoi_them` |
| **gộp** nhiều đề xuất | `nguoi_sua` | máy đề xuất | danh sách `parent_proposal_ids` |
| bỏ đề xuất | (không box) | — | log thao tác bỏ + lý do; proposal không bị xoá |
| vẽ vết không có đề xuất | `nguoi_them` | người thêm | không tạo proposal giả |
| thiếu `nguon_box` / `proposal_id` | `UNCLASSIFIED_PROVENANCE` | không phân loại — **không tự gán**; đếm riêng trong báo cáo | — |
`proposal_source` ghi **từng thành phần**: vị trí (RF / pixel discovery) · vùng (khối pixel) · mask (SAM 3) · lớp gợi ý (bộ gọi lớp) — mỗi thành phần: tên · phiên bản / checkpoint · hash cấu hình · profile (Hydro / LineVue) · phạm vi dữ liệu train (GPT câu 4 · Copilot điểm 4).

## 3. Kế hoạch chạy (chốt TRƯỚC khi chạy — không sửa sau)

### 3.0. v1.2 APPROVED — bỏ vẽ mù, đo neo bằng đề xuất bẫy (QĐ 360 · **QĐ 361** Andy Tin #2000 "duyệt")
> **v1.3 — QĐ 362 (Andy Tin #2007 "ok"): THU GỌN "vừa đủ chạy Stage 0"** — **20 ROI** (thay 30; ≈ 60 đề xuất, ≈ 12 bẫy) · **bỏ V1r** → tiêu chí (4) hình học NOT_EVALUABLE · **bỏ Bước D** (~100 ROI) → spec v0.2 "chưa xác nhận trên video khác"; Gold `_14` (T35) = lượt thử quy trình · giữ V1c, bẫy ≈ 20 %, cờ < 0,70. Chỗ nào dưới mâu thuẫn, dòng này thắng.

Bảng này **thay** các lượt B / B1r / B2 ở §3.1 và chỉ số neo A_* + đối chứng B1r ở §3.4; các phần khác (Bước 0 / A / C / D / E, chọn ROI §3.2, tiêu chí (1)–(4) QĐ 296, §2.13 Pixel GT Spec) giữ nguyên.

| Bước | Việc | Ai |
|---|---|---|
| **0b** | Tạo bộ đề xuất **khoá hash**: nguồn như B2 v1.1 (nháp B RF 1 lớp `p23_hydro1` + khối pixel / SAM 3 + bộ gọi lớp EXP-137 / 138) trên 30 ROI. **Cài bẫy** (seed 113, danh sách bẫy khoá + ẩn tới khi chấm): **≈ 20 %** số đề xuất, chia 4 loại — **T1 vị trí**: dời box / mask ra khỏi vết ≥ 1 bề rộng sợi · **T2 lớp**: đổi lớp sang cặp dễ nhầm của Sổ (`khong_nham_voi`) · **T3 âm khó**: đề xuất trên vùng không lỗi (bóng · loá · khe sợi · bụi — `anh_am` / `dinh_nghia_am` Sổ v0.4) · **T4 hình dạng**: mask phình ≥ 2 × hoặc hụt ≤ 0,5 × vết. Bẫy trông như đề xuất thường (cùng giao diện, cùng trạng thái) | Claude |
| **V1** | **Andy verify** 30 ROI (trang FID-022 chế độ verify, thứ tự xáo): giữ / sửa / đổi lớp / tách / gộp / thêm / bỏ / UNCERTAIN · log `active_seconds` + thao tác | Andy |
| **V1c** | **Claude verify độc lập** cùng bộ đề xuất (không xem kết quả Andy) — nhãn Claude chỉ đo độ rõ quy chuẩn (E8), không thành GT | Claude |
| **V1r** | **Andy verify lặp** cùng 30 ROI sau **≥ 48 giờ**, thứ tự xáo seed khác, **bộ bẫy khác** (cùng tỉ lệ / loại) — cho tiêu chí (4) hình học + độ ổn định bắt bẫy | Andy |

**Chỉ số (thay A_* + B1r):**
- **Tỉ lệ bắt bẫy** = bẫy bị bỏ / sửa đúng / đổi lớp đúng / UNCERTAIN ÷ số bẫy — báo **theo loại T1–T4** · theo lớp · V1 và V1r riêng, kèm tử số / mẫu số (n bẫy nhỏ → báo số đếm, không chỉ %).
- **Cờ neo cao** khi tỉ lệ bắt bẫy **< 0,70** ở bất kỳ loại nào → siết Gold protocol trước T35. **0,70 = ngưỡng vận hành Claude đề xuất, chưa hiệu chuẩn** — không PASS / FAIL.
- **Độ rõ quy chuẩn:** tiêu chí (1)–(3) QĐ 296 trên kết quả verify **Andy V1 ↔ Claude V1c** (đề xuất thật, bẫy loại ra) · (4) hình học **Andy V1 ↔ V1r** (box đã sửa).
- **Vết người thêm** (đề xuất máy sót) đếm riêng — chốt 2 của RPT-038 T51 (recall theo nguồn, FID-000).
- 4 chỉ số Copilot giữ: adoption · correction (= bắt bẫy + sửa đề xuất thật sai) · new defect (= vết người thêm) · time.

**Đầu ra:** bẫy mang `bay = true` + loại + đề xuất gốc; **lọc khỏi** mọi nhãn / CA-LV-x113 / GT / train (test chặn khi code FID-022). **Giới hạn:** bẫy là lỗi nhân tạo — có thể dễ / khó bắt hơn lỗi thật của máy; Andy **biết có bẫy** (không biết chỗ) → có thể cảnh giác hơn bình thường; ghi rõ, so với tỉ lệ sửa đề xuất thật sai. **Không còn** lượt vẽ mù nên không đo được "Andy tự vẽ khác máy bao nhiêu" — chấp nhận theo QĐ 360 (kiến trúc mới: GT = máy đề xuất + người verify).

### 3.1. Các bước
| Bước | Việc | Ai |
|---|---|---|
| **0** | Khoá (hash) spec v0.1 + thẻ mẫu + code công cụ · viết + **kiểm thử** trang HTML (§4) · chốt ngưỡng ghép (§3.4) trên box mảnh / dài / sát nhau · **3 ca chạy thử** A / B / C (không thuộc ROI pilot, không tính điểm): **A** hai vết xước cùng lớp cách ~0,3 sợi nhìn thấy riêng → 2 box · **B** vết dài bị che giữa → 2 box, chung `instance_id` chỉ khi có bằng chứng · **C** deposit chồng broken → 2 box khác lớp | Claude · Andy xem |
| **A** | Máy chọn **30 ROI pilot** (§3.2) — mẫu **thử thách**, không ước tỉ lệ lỗi; **không** dùng 30 ROI này để tuyên bố v0.2 đã kiểm định (chính chúng sửa quy chuẩn) | Claude |
| **B** | **Vẽ độc lập** 30 ROI: người 1 = **Andy** (trang HTML) · người 2 = **Claude** (vẽ mù) | Andy · Claude |
| **B1r** *(K3, đã có ở §3.3 — v1.1 dùng thêm làm đối chứng)* | **Vẽ lại mù** cùng 30 ROI sau **≥ 48 giờ** kể từ B (đo hình học Andy ↔ Andy, tiêu chí (4)). v1.1: B1r còn là **đối chứng thay đổi tự phát** — Andy tự đổi ý (học lại quy chuẩn, mệt) **không có máy**; thứ tự ROI **xáo ngẫu nhiên** (seed ghi) | Andy |
| **B2** *(v1.1, QĐ 351 B2 / B12 · QĐ 355)* | **Lượt máy-đề-xuất (đo neo + tốc độ):** **≥ 48 giờ sau B1r**, Andy làm lại **cùng 30 ROI** ở **chế độ verify**, thứ tự ROI **xáo ngẫu nhiên** (seed khác B1r): trang hiện đề xuất máy (vị trí + vùng / mask + lớp gợi ý theo §2.13 (d2)) từ **nguồn khoá hash ở Bước 0** (nháp B RF 1 lớp `p23_hydro1` + khối pixel / SAM 3 + bộ gọi lớp EXP-137 / 138 C2 / C3), Andy giữ / sửa / tách / gộp / thêm / bỏ / UNCERTAIN. Thứ tự **cố định B → B1r → B2** (lượt mù không bị máy làm nhiễm). **Vai:** `B2_ROLE = WORKFLOW_ANCHOR_AND_TIME_PILOT` · **`NOT_GOLD` · `NOT_MODEL_UNSEEN`** (nguồn đề xuất đã học trên ảnh LineVue phát triển) · **pilot lặp cùng ROI** (within-subject repeated-ROI) — 48 giờ là khoảng nghỉ vận hành, **không** bảo đảm hết nhớ; số B2 chỉ đúng cho **đúng cấu hình nguồn đã khoá** + dữ liệu phát triển, không dùng tuyên bố hiệu quả trên video mới / nghiệm thu. **Lưu 3 tệp riêng:** `B.json` (mù) · `machine.json` (đề xuất, hash) · `B2.json` (bản đầu người thấy + bản cuối, không ghi đè) + log giây / thao tác. Đo theo §3.5 "Báo kèm v1.1". **Không** dùng B2 / B1r-đối-chứng để tính tiêu chí PASS (1)–(4) | Andy · Claude chạy máy |
| **C** | **Phân tích bất đồng** theo 7 loại: phát hiện · trạng thái · instance · lớp · mức · hình học · vùng dày → **sửa v0.2** (mỗi thay đổi có lý do + ví dụ trước / sau + thẻ); **không sửa cách chấm** sau khi xem số | Claude soạn · **Andy duyệt** |
| **D** | Khoá v0.2 · **xác nhận ~100 ROI** từ **video khác** bước A (cùng tầng, không cần cùng số mỗi tầng; thiếu vùng dày → ghi thiếu, không thay bằng vùng thưa) · vẽ lại 2 người như bước B · **không sửa quy chuẩn giữa chừng**, bất đồng chỉ ghi nhận, **không sửa kết quả** cho đẹp số | Andy · Claude |
| **E** | Báo cáo PASS / FAIL / INCONCLUSIVE + sổ cái | Claude |

### 3.2. Chọn ROI
- **Nguồn:** chỉ **video phát triển** (QĐ 295): 11 inspection (04 · 05 · 15 · 19 · 20 · 22 · 29 · 40 · 46 · 47 · 49) + old_old_video 1–4. **Loại:** `new_inspection_09` · `new_inspection_14` · 20 ảnh E3 + cụm khung ± 30 · **30 ảnh Q4 + cụm khung ± 30** (v1.1, QĐ 353) · ảnh thẻ mẫu + cụm khung · old_old_defect_folder (nguồn chưa rõ).
- **Quota 30 ROI (seed 113)** — gộp kế hoạch (≥ 10 vùng dày) + Copilot C11; thiếu mẫu → **không ép**, ghi thiếu:
| Nhóm | ROI |
|---|---|
| scratch thưa (gồm vết mảnh, vết nhỏ) | 4 |
| scratch đứt đoạn / vết dài | 4 |
| **vùng dày** (scratch dày · trộn lớp) | **10** |
| deposit / chấm đen (âm khó bụi / mốc) | 4 |
| abrasion / loá / bóng | 4 |
| crushed / vùng hỗn hợp / ca không chắc | 4 |
| **Tổng** | **30** |
- **Ứng viên lấy từ:** manifest V3 + nhóm Andy v5 + khảo sát REF-018 (chỉ để **chọn chỗ**; **không** hiện box nào trên ROI).
- **Pilot ∩ xác nhận theo video = 0.** Mỗi ROI = review_roi cắt từ ảnh gốc, mã ROI ẩn nguồn.

### 3.3. Người vẽ
- **Người 1 = Andy** · **người 2 = Claude** (Andy Tin #1456 "claude làm tôi duyệt"): cùng spec + thẻ đã khoá; không xem nhãn nhau; không trao đổi từng ROI; không xem box máy / box cũ.
- Kết quả gọi **`HUMAN_AI_PILOT`** — **không** tuyên bố đồng thuận giữa 2 người.
- **Ba loại đồng thuận — không gộp (v1.1, QĐ 355):** **Andy ↔ Andy** (B ↔ B1r) = *intra-rater* · **Andy ↔ Claude** = *human–AI agreement* (độ áp dụng quy chuẩn giữa người và AI) · **Andy ↔ người thứ hai thật** (vd Kinectrics, khi có) = *inter-annotator*. Vòng ~100 ROI nếu vẫn chỉ Andy + Claude = *internal reproducibility*, không phải kiểm định độc lập. Tiêu chí PASS (1)–(4) **giữ nguyên QĐ 296** (không nhập mức FID-000 M11); PASS ghi rõ lớp / loại vùng nào đủ dữ liệu + số mẫu · số video · KTC bootstrap theo video.
- **Giới hạn khi người 2 là Claude:** (i) E8 → nhãn Claude **chỉ để đo độ rõ quy chuẩn**, không thành GT / thước / dữ liệu train · (ii) Claude ước toạ độ kém chính xác (vết mảnh có thể lệch hàng chục px) → **hình học (d) báo riêng, không tính vào PASS** · (iii) đã thấy nhiều ảnh LineVue trong phiên, mù với ROI cụ thể.
- **Hình học (K3):** Andy **vẽ lại cùng 30 ROI pilot sau ≥ 48 giờ** → đo hình học Andy ↔ Andy (intra-rater, ghi rõ); vòng 2 có người 2 thật thì đo thêm người ↔ người.
- **Hai người cùng sai** (Copilot C18): đồng thuận ≠ đúng vật lý (vd cả hai gọi chấm bụi là deposit). Ca khó / bất đồng quan trọng → **người thứ 3 phân xử** nếu có; **hiện chưa có** chuyên gia thứ 3 → mọi kết quả ghi **"đồng thuận nội bộ, không phải GT chuyên gia"**; ca thiếu bằng chứng giữ UNCERTAIN; Andy chốt định nghĩa dựa định nghĩa Hydro S1 + QĐ.

### 3.4. Cách ghép + đo (3 tầng — không một ngưỡng IoU cho cả ba)
- **Tầng A — ghép instance:** cặp ứng viên theo IoU **và** khoảng cách tâm **chuẩn hoá theo bề rộng sợi** của video (EXP-044: cáp A 69 · B 56 · C 44 px); **không** ghép khác loại (DENSE_REGION ↔ instance); ghép 1–1 tối đa số cặp hợp lệ; ngưỡng chốt ở Bước 0 (không mặc định 0,1); báo số không ghép mỗi phía.
- **Tầng B — hình học:** chỉ trên cặp đã ghép (1–1 — **không** ghép 1 box với nhiều box): median · IQR · **P10 / P90** IoU · IoU theo lớp / cỡ box · **lệch diện tích · lệch tâm** · lệch biên 4 phía · **lệch dài / rộng theo sợi** (Copilot C16).
- **Tầng C — ngữ nghĩa:** lớp · mức · nhóm L1 · confusion matrix · **macro-F1 giữa 2 người** · số mẫu từng lớp · **báo riêng cặp dễ nhầm**: scratch ↔ abrasion · crushed ↔ scratch · deposit ↔ bụi / mốc / chấm đen (Copilot C15). Báo riêng: cùng vùng–cùng instance–cùng lớp · cùng vùng–khác lớp · một bên thấy / bên kia không · cùng lớp khác số instance.
- **Vùng dày:** đồng thuận có vùng dày · lớp · IoU vùng · % ROI bất đồng "tách được hay không" · % không phân xử được — **không** vào IoU tight_box.

### 3.5. Tiêu chí — tách **quyết định** và **báo kèm** (K1 / K2 / K7; mốc nội bộ, không phải chuẩn quốc tế)
**Quyết định PASS:**
| Tiêu chí | Ngưỡng | Đơn vị | Giữa |
|---|---|---|---|
| (1) Thấy lỗi | **positive agreement ≥ 0,80** | candidate | Andy ↔ Claude |
| (2) Số instance | **≥ 85 %** instance ghép được (vùng dày chấm riêng §3.4) | instance | Andy ↔ Claude |
| (3) Lớp | **kappa ≥ 0,70** — chỉ lớp **≥ 10 vết ghép được**; lớp ít hơn → "không đủ mẫu" | instance đã ghép | Andy ↔ Claude |
| (4) Hình học | **median IoU tight_box ≥ 0,70** | cặp box | **Andy ↔ Andy (≥ 48 giờ)** |

**Báo kèm v1.1 (Bước B2 — không chấm đỗ / trượt, chỉ báo + cờ; QĐ 355):**
- **Đơn vị = proposal máy** (`proposal_id`). Ghép **proposal ↔ B ↔ B1r ↔ B2** bằng luật ghép instance Tầng A §3.4 (ngưỡng chốt Bước 0, cùng cho mọi cặp); với mỗi proposal ghi: có / không đối tượng ở B · trạng thái B (cùng vị trí–cùng lớp · cùng vị trí–khác lớp · lệch biên · không thấy) · thao tác B2 (giữ · sửa hình học · đổi lớp · tách · gộp · bỏ · UNCERTAIN).
- **Ba loại neo, báo riêng, kèm tử số / mẫu số** (không gộp một tỉ lệ): **`A_phat_hien`** = proposal B không thấy mà B2 xác nhận / proposal bất đồng phát hiện · **`A_lop`** = B cùng vùng khác lớp máy, B2 đổi theo lớp máy / số ca đó · **`A_hinh_hoc`** = B lệch biên so máy, B2 chuyển biên về gần máy / số ca đó.
- **Đối chứng B1r:** tính cùng 3 tỉ lệ cho **B → B1r** (đổi về phía đề xuất máy khi **không** thấy máy) → báo **hiệu số B2 − B1r** = phần thay đổi gắn được với đề xuất máy. Chiều lệch do nhớ / tự đổi ý **không khẳng định trước**.
- 4 chỉ số Copilot: **adoption** (= 3 loại neo) · **correction** (% đề xuất sai được sửa / bỏ) · **new defect** (vết B2 xác nhận mà B không vẽ) · **time** (giây / ROI **thao tác người**, tách khỏi thời gian máy chạy) B ↔ B1r ↔ B2.
- Phân tầng theo **lớp · cỡ vết · trạng thái mask** (`NO_VALID_MASK` …) · % UNCERTAIN · số `UNCLASSIFIED_PROVENANCE`.
- **Cờ 0,30** trên `A_lop` hoặc `A_phat_hien` (sau trừ B1r) → **cờ neo cao**: siết Gold protocol trước T35. **0,30 = ngưỡng vận hành nhóm chọn, chưa hiệu chuẩn** — không PASS / FAIL.
- B2 đo máy làm **thay đổi** quyết định của Andy thế nào, **không** đo quyết định đúng hơn hay sai hơn (cần đáp án độc lập).

**Báo kèm** (tìm chỗ sửa, không chấm đỗ / trượt): negative agreement · kappa có / không lỗi · weighted kappa **mức** (abrasion riêng) · macro-F1 · bảng nhầm lớp + 3 cặp dễ nhầm · bảng số lỗi mỗi ROI · IQR · P10 / P90 IoU · lệch diện tích / tâm / biên / dài / rộng theo sợi · hình học Andy ↔ Claude · thời gian giây / ROI · danh mục bất đồng D1–D8.

### 3.6. Luật kết luận
- **PASS:** đạt (1)–(4) + không có lỗi hệ thống nghiêm trọng → dùng v0.2 làm chuẩn nhãn **trong phạm vi đã kiểm** (các lớp đủ mẫu + vùng dày).
- **FAIL:** một tiêu chí quyết định không đạt hoặc spec gây sai nhãn → sửa định nghĩa / thẻ, **không** mở rộng.
- **INCONCLUSIVE:** mẫu ít, thiếu vùng dày, KTC quá rộng — **không** thành PASS bằng cách bỏ lớp khó.
- **Theo lớp:** PASS ghi rõ lớp nào đạt; lớp đủ mẫu mà dưới mốc → "chưa ổn định", sửa định nghĩa lớp đó; lớp < 10 vết → "không đủ mẫu".
- **Vòng 2 phát hiện lỗi quy chuẩn nghiêm trọng** → tạo **v0.3** + **tập xác nhận mới** (video chưa dùng), không vá trên tập cũ (Copilot C12).
- Mọi kết quả: "đồng thuận nội bộ" (§3.3). KTC: **bootstrap theo video**; chỉ 15 video phát triển → mỗi bên ~7–8 video → KTC rộng — báo kèm.

### 3.7. Kiểm theo bài học LVL (AIMS E11)
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | candidate / instance vật lý; vết nhỏ có thật vẫn vẽ |
| Cách ghép (BH-M2) | 3 tầng §3.4 |
| IoU + lý do theo cỡ (BH-M3) | median IoU ≥ 0,70 người ↔ người; box mảnh báo lệch biên theo sợi |
| Nguồn gốc thước (BH-M4) | 2 người vẽ mù; không box máy / box cũ |
| Luật kết luận (BH-M5) | §3.6 |
| Chọn trên tập nào (BH-M7 / M8) | không chọn model; v0.2 sửa trên pilot, xác nhận trên video khác (đọc 1 lần) |
| Giao nhau theo video (BH-D3 / M9) | pilot ∩ xác nhận = 0; ∩ `_09` / `_14` / E3 = 0 — script kiểm theo manifest V3 |
| GPU (BH-P3) | không dùng |
| Số trích EXP khác (BH-R8) | DENSE: REF-018 khao_sat_toan_bo.json (không E3: 16 vùng / 63 vết) |

### 3.8. Đầu ra bắt buộc (Copilot C19 + kế hoạch V4)
| Tệp | Nội dung |
|---|---|
| `instance_agreement.csv` | ghép instance · số lỗi mỗi ROI · quan hệ fragment |
| `class_agreement.csv` | lớp · mức · confusion · kappa · macro-F1 theo lớp |
| `geometry_agreement.csv` | IoU · lệch diện tích / tâm / biên / dài / rộng theo sợi |
| `disagreement_catalog.csv` | **từng** bất đồng + mã nguyên nhân: **D1** có lỗi hay không · **D2** số lỗi · **D3** lớp · **D4** mức · **D5** hình học box · **D6** tách / gộp fragment · **D7** không đủ thông tin (+ D8 vùng dày) |
| Annotation Specification v0.2 | mỗi thay đổi có lý do + ví dụ trước / sau |
| **Class Cards** | thẻ lớp cập nhật (REF-017 kiểu mới) cho 8 lớp + OTHER |
| Báo cáo | PASS / FAIL / INCONCLUSIVE theo lớp + sổ cái |

---

## 4. Công cụ + tệp
- **Trang vẽ HTML cục bộ** (không CVAT — QĐ 192), xuất CVAT → COCO. **12 yêu cầu:** ảnh gốc + review_roi đúng tỉ lệ · zoom / pan không đổi toạ độ gốc · lưu đúng quy ước · undo / redo · chọn trạng thái / lớp / mức / cờ / instance · nhiều fragment cùng instance · tạo DENSE_REGION · không hiện box máy / nhãn người khác · không sửa ảnh gốc · JSON theo người + ROI + `spec_version` · nhật ký thao tác · không ghi đè kết quả người kia.
- **Unit test bắt buộc trước khi dùng:** không resize · resize theo rộng · theo cao · zoom · pan · box sát biên · box 1 px · clip · box kéo ngược · lưu → tải lại đúng vị trí.
- Tệp (sẽ viết sau duyệt): `chon_roi.py` (seed 113, danh sách khoá sha) · `trang_ve/` (HTML + test) · `cham_dong_thuan.py` (3 tầng ghép · agreement · kappa · IoU · bootstrap theo video) · `the_mau/` (thẻ khoá hash).
- **v1.1 — chế độ verify (Bước B2):** trang có công tắc **mù / máy-đề-xuất**; chế độ máy hiện box + mask + lớp gợi ý + trạng thái `MASK_PROPOSED` / `NO_VALID_MASK` / … ; mỗi box lưu `nguon_box` + `proposal_source` (hash); lưu **bản đầu người thấy** và **bản cuối** không ghi đè; nhật ký giây / thao tác. Unit test thêm (QĐ 355, GPT câu 8) — chế độ mù kiểm ở **tầng dữ liệu** (tệp proposal không nạp vào phiên mù, không có đường dẫn truy được từ giao diện, không vào JSON xuất), không chỉ ẩn giao diện:
**V1** mù → đổi sang verify: không rò proposal ngược vào bản mù đã lưu · **V2** verify → đổi về mù: proposal bị ẩn, bản mù không chứa thông tin proposal · **V3** sửa box / mask / lớp: lưu proposal gốc + bản cuối, có lineage · **V4** tách 1 proposal → nhiều fragment: mỗi fragment giữ `proposal_id` cha, không thành `nguoi_them` · **V5** gộp nhiều proposal: lưu `parent_proposal_ids` · **V6** `NO_VALID_MASK` + người xác nhận lỗi: vẫn là lỗi, trạng thái mask vẫn không hợp lệ · **V7** `NO_VALID_MASK` + UNCERTAIN: không thành NON_DEFECT · **V8** thiếu `nguon_box` / `proposal_source`: báo `UNCLASSIFIED_PROVENANCE`, không gán mặc định · **V9** hash proposal đổi giữa Bước 0 và B2: từ chối / đánh dấu phiên B2 không hợp lệ · **V10** bản đầu không sửa đè được, audit log đủ · **V11** bỏ proposal: lưu thao tác + lý do, không xoá proposal · **V12** vết không có proposal: `nguoi_them`, không tạo proposal giả · **V13** chỉ sửa lớp: vẫn nhóm máy đề xuất (M6) · **V14** refresh / mất kết nối / mở lại ROI: khôi phục đúng phiên, không nhân đôi annotation, không mất log · **V15** UNCERTAIN + NO_VALID_MASK + UNREVIEWED cùng lúc: không trạng thái nào thành NON_DEFECT.
- **Công:** Andy ~4 giờ (3 ca thử + 30 + ~100 ROI) **+ ~1 giờ Bước B2** · Claude ~2–3 phiên (+ vẽ người 2 + chạy đề xuất máy) · 0 USD.

---

## 5. Andy duyệt
| # | Câu | Trạng thái |
|---|---|---|
| 1 | Duyệt spec v0.1 (§2) + kế hoạch (§3) + K1–K9 (§0b) | ✅ **QĐ 296** (Tin #1465) |
| 2 | Người thứ 2 | ✅ Claude, Andy duyệt (Tin #1456) |
| 3 | Công cụ vẽ: trang HTML cục bộ | ✅ **QĐ 296** (Tin #1465) |
| 4 | Box xoay / đường trục | ✅ không — chỉ box thẳng (Tin #1457) |
| 5 | **v1.1:** thêm §2.13 Pixel GT Specification (mức 1 + mức 2 QĐ 351) — **khuyến nghị: duyệt** | ✅ **QĐ 359** (Tin #1956) |
| 6 | **v1.1:** thêm Bước B2 lượt máy-đề-xuất trên cùng 30 ROI (đo neo + tốc độ, ~1 giờ Andy), thứ tự cố định B → B2 — **khuyến nghị: duyệt** | ✅ **QĐ 359** (Tin #1956) |
| 7 | **v1.1:** nguồn đề xuất máy cho B2 = nháp B (RF 1 lớp) + khối pixel / SAM 3 + bộ gọi lớp C2 / C3, khoá hash Bước 0; B2 = `NOT_GOLD · NOT_MODEL_UNSEEN` — **khuyến nghị: duyệt** | ✅ **QĐ 359** (Tin #1956) |
| 8 | **v1.1 (QĐ 355):** dùng lượt vẽ lại mù K3 (B1r) làm **đối chứng** thay đổi tự phát; thứ tự B → B1r → B2, xáo ROI — **khuyến nghị: duyệt** (0 công thêm) | ✅ **QĐ 359** (Tin #1956) |
| 9 | **P2 để sau (ghi chờ):** B3 trên nhóm ROI phát triển **chưa xem** có đề xuất (đối chứng nhớ, GPT) · phân tầng B2 thêm theo nguồn đề xuất — làm khi Andy có thời gian | ghi chờ |

## 6. Kết quả · 7. Kết luận · 8. Đánh giá
(điền sau khi chạy)

### 6C. Bước C — danh mục bất đồng máy ↔ Andy (TASK §6b0 G5, phiên 58, Andy Tin #2080 "quay lại kế hoạch chính")
run-20261117t015335z-88fe8e · [`bat_dong_c.py`](bat_dong_c.py) → `runs/ALN-EXP-113/buoc_c/disagreement_catalog.csv` + `tom_tat.json` · 0 USD.

| | Lô 1 (chuẩn vết, Andy v1) | Lô 2 (chuẩn thư mục khách, Tin #2059) |
|---|---|---|
| box Andy xét | 115 (good 95 · anomaly 20) | 118 (good 90 · anomaly 28) |
| đồng ý | 55 | 15 |
| **D1 bỏ** (có lỗi hay không) | 20 — **19 / 20 trong ảnh good** · máy gọi scratch 12 · abrasion 7 · deposit 1 | 86 — good 79 / anomaly 7 |
| **D3 đổi lớp** | **28**: LONG_SCRATCH → ABRASION 13 · → DEPOSIT 10 · ABRASION → DEPOSIT 3 · → SCRATCH 2 | 5 |
| **D5 sửa box** | 16 · IoU máy ↔ Andy p50 0,45 · dài Andy ÷ máy p50 **1,38** · rộng 0,94 | 16 · IoU p50 0,28 · dài 1,54 · rộng 1,88 |

Cỡ box Andy giữ (lô 1, theo sợi 69,3 px): DEPOSIT dài p50 **0,57** (p90 2,05) · rộng 0,33 — ABRASION dài 1,68 (p10 0,54 · p90 6,7) · rộng 0,42 — LONG_SCRATCH dài 1,46 (p10 0,67 · p90 3,4) · rộng 0,37. Máy gọi scratch, vết dài < 1,5 sợi: Andy đổi lớp 16 / 44 · ≥ 1,5 sợi: Andy giữ scratch 28 / 35 → **cỡ một mình không tách lớp** (scratch ngắn vẫn nhiều).
Tấm ảnh: [D1](figs/buoc_c/tam_lo1_D1.jpg) · [D3](figs/buoc_c/tam_lo1_D3.jpg) · [D5](figs/buoc_c/tam_lo1_D5.jpg) (đỏ = máy · xanh = Andy sửa)

![D3](figs/buoc_c/tam_lo1_D3.jpg)

**Đề xuất spec v0.2 (chờ Andy duyệt — G5):**
1. **D1 → luật "không vẽ" theo ngưỡng good:** vết dưới ngưỡng chấp nhận theo lớp (EXP-140 v0.5, QĐ 368) = không vẽ / ẩn; số ngưỡng điền khi v0.5 xong.
2. **D3 → Class Card 3 lớp bằng 28 ca thật:** dấu **tối, ngắn, gọn** (dài ~0,3–2 sợi) = DEPOSIT · dấu **sáng / xơ, phá vân** (thường thành cụm, dài) = ABRASION · LONG_SCRATCH = vạch mảnh liên tục dọc / chéo sợi. Đặc tính sáng / tối / nhám (v0.5) bổ sung số cho card sau.
3. **D5 → luật box:** box = trọn **một vết vật lý liên tục** — nối các mảnh cùng vết dọc sợi (máy cắt ngắn → Andy kéo dài ×1,4), không kéo qua đoạn nền sạch giữa hai vết (ca Andy thu ngắn).
Giới hạn: 1 người, 20 ảnh / lô, lô 1 ↔ lô 2 khác chuẩn; spec v0.2 = "chưa xác nhận trên video khác" (QĐ 362).

## 9. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.3 — Bước C | 2026-11-17 | §6C danh mục bất đồng lô 1 + 2 (D1 20 / 86 · D3 28 / 5 · D5 16 / 16) + 3 đề xuất spec v0.2 chờ Andy duyệt (G5) |
| v1.3 — lô 2 giải thích | 2026-11-17 | **Giải thích lô 2 = 27 % (Andy Tin #2058):** Andy chấm theo **chuẩn khách good / anomaly** — tách theo thư mục: ảnh **good** (16) box Đúng **11 / 90 (12 %)**, Sai 79; ảnh **anomaly** (4) box Đúng **21 / 28 (75 %)**, Sai 7, chưa xét 7. Lô 1 (cùng 16 good / 4 anomaly) chấm theo "có vết thật không" → 83 %. → 27 % là do **đổi chuẩn + 4 / 5 ảnh là good**, không phải nháp B kém đi. Hệ quả: theo chuẩn khách, nháp B đặt ~6 box / ảnh good mà gần như tất cả "đạt" → cần **cổng mức ảnh good / anomaly** trước khi đề xuất box. 11 box Đúng trong ảnh good (X113V2-01 · 05 · 06 · 15) — chờ Andy xác nhận giữ hay đổi Sai |
| v1.3 — Stage 0 lô 2 kết quả | 2026-11-17 | **Stage 0 lô 2 — Andy duyệt** (Tin #2054, `verify_ket_qua.json` 00:10 UTC 17/11) → [`phan_tich_v2.py`](phan_tich_v2.py) (run-20261117t001044z-7cb039, 0 USD) → `runs/ALN-EXP-113/verify_v2/phan_tich_v2.json`: xét 118 / 125 · **Đúng 32 (27 %)** · Sai 86 · đổi lớp 5 · sửa box 16 · **34,9 s / ảnh** (lô 1: Đúng 83 % · 47,2 s / ảnh). Cờ NGHI NẶNG: box có cờ Đúng **6 / 15 (40 %)** · box không cờ 26 / 103 (25 %); ảnh có cờ 21 / 68 box Đúng (31 %) · ảnh không cờ 11 / 50 (22 %) → cờ nâng tỉ lệ đúng ít (+15 điểm %), **chưa đủ dùng lọc**. Tỉ lệ Đúng giảm mạnh so lô 1 nhiều khả năng do **Andy đổi chuẩn** sau tranh luận Tin #2033–#2044 (vết nhỏ khách chấp nhận → Sai) — hai lô không so trực tiếp được về độ đúng |
| v1.3 — **Stage 0 lô 2 dựng xong (QĐ 366)** (Andy Tin #2049 "ok") | 2026-11-16 | `stage1_lo.py chon --lo X113V2 --seed 1132` (run-20261116t235023z-1b19ad) → nháp B **125 box** → [`dung_goi_v2.py`](dung_goi_v2.py) (run-20261116t235152z-75901e, 0 USD): SAM 3 đo vết trong box; cờ **box nghi nặng 15 / 125** · **ảnh nghi nặng 11 / 20** (tổng ≥ 3,6 sợi² hoặc có box rộng ≥ 0,35 sợi) → `runs/ALN-EXP-113/verify_v2/duyet.html` (ảnh nghi nặng xếp đầu, nhãn đỏ "NGHI NẶNG"). Lưu ý: 11 / 20 ảnh bị cờ (ngưỡng tổng diện tích không chọn lọc lắm); ảnh chụp xa (vd X113V2-13, cáp nhỏ, nhiều nền / giá kẹp) có thể cờ sai — Andy xét sẽ cho số |
| v1.3 — Stage 0 lượt 1 kết quả | 2026-11-16 | **Stage 0 lượt 1 — Andy duyệt nhanh** (Andy Tin #2031, `verify_ket_qua.json` 21:50 UTC, chép từ Downloads) → [`phan_tich_v1.py`](phan_tich_v1.py) (run-20261116t215050z-6ba521, 0 USD) → `runs/ALN-EXP-113/verify_v1/phan_tich_v1.json` · [figs/stage0_v1_diem_be_rong.png](figs/stage0_v1_diem_be_rong.png): xét **115 / 136** (21 chưa xét, ảnh 01–05 · 08) · **Đúng 95 (83 %)** · Sai 20 · đổi lớp 28 / 95 (SCR → ABR 13 · SCR → DEP 10 · ABR → DEP 3 · ABR → SCR 2) · sửa box 16 · ảnh còn sót 0 · **47 giây / ảnh** (944 s). **Cờ EXP-081 trên lô này SAI:** 22 box bị cờ → Andy Đúng 19 · Sai 3 → không dùng cờ cho LineVue lô này. **Ngưỡng (Andy Tin #2024):** điểm RF Đúng p50 0,25 · Sai p50 0,09 (AUC 0,70) — nâng ngưỡng mất box Đúng nhanh (≥ 0,1: giữ 72 / 95 Đúng, bỏ 11 / 20 Sai; ≥ 0,3: giữ 35 / 95); **bề rộng box tách tốt hơn**: Sai rộng hơn (p50 0,81 vs 0,36 sợi) — rộng ≤ 0,8 sợi giữ 90 / 95 Đúng, bỏ 10 / 20 Sai. Điểm RF thấp do model train Hydro (khác miền) |
| v1.3 — **bỏ bẫy, QĐ 363** (Andy Tin #2016 *"không cần thử mù nữa. máy đề xuất luôn"*) | 2026-11-16 | Gói dựng lại tỉ lệ bẫy 0 (run-20261116t211904z-da0e10): **20 ảnh · 136 đề xuất nháp B thật** + lớp gợi ý; tên gói "Stage0 V1" (localStorage mới). Lượt verify = **lượt chạy Stage 0**, không đo bắt bẫy. Trang sửa theo Andy Tin #2012–#2015: lớp box căn đúng ảnh (lỗi trượt dọc) · bấm = chọn · thanh chọn lớp cạnh box · kéo mép / góc giãn ngay · khung phóng to · nhãn viết tắt |
| v1.3 — **Bước 0b xong (G2)** (Andy Tin #2010 "làm") | 2026-11-16 | Dùng lại code hệ thống: `stage1_lo.py chon --lo X113V1 --n 20 --seed 113` (run-20261116t205850z-8b1744; loại gold / cách ly / E3 / Q4 / ảnh đã dùng / gần trùng — 20 ảnh, 12 lượt quay, anomaly 4 · good 16) → `nhap` = **nháp B** (QĐ 311, cấu hình sha `a74619b8…`; run-20261116t205901z-e7e48d, 0 USD) **136 box** → [`dung_goi_v1.py`](dung_goi_v1.py) (run-20261116t210034z-22c1ff): lớp gợi ý = logistic DINOv2-small học 345 box Andy gán lớp (registry `exp118_cong_lop`) → SCRATCH 101 · ABRASION 35 · DEPOSIT 7; **bẫy 27 / 143 đề xuất (19 %)**: T1 7 · T2 7 · T3 7 · T4 6 → `runs/ALN-EXP-113/verify_v1/` (`goi_verify.json` · `bay.json` · `khoa.json` · `verify.html`). **LỆCH ghi thật:** bộ gọi lớp chỉ nhúng (không đặc tính đo) và chỉ 3 lớp LineVue có nhãn; ROI = cả ảnh 1920 × 1080 (không cắt ROI theo quota §3.2) — "vừa đủ" QĐ 362. Kiểm: trang không chứa bẫy · JS hợp lệ · ảnh đọc qua manifest kiểm sha. Chờ Andy V1 |
| **v1.3 APPROVED** | 2026-11-16 | **QĐ 362** (Andy Tin #2006 *"số lượng vừa đủ, vì tôi đang tập trung chạy stage 0"* → #2007 "ok"): 20 ROI · bỏ V1r · bỏ Bước D · giữ V1c + bẫy. Đường găng G1–G9 (TASK v0.2 §6b0) |
| v1.2 APPROVED | 2026-11-16 | **QĐ 361** (Andy Tin #2000 "duyệt") — duyệt §3.0. Việc tiếp: T01 trang verify chế độ bẫy + test lọc bẫy → Bước 0 / 0b |
| v1.2 DRAFT | 2026-11-16 | **QĐ 360** (Andy Tin #1999 "ok" — ALN-343): §3.0 bỏ vẽ mù B / B1r · verify đề xuất máy + **đề xuất bẫy** T1–T4 (≈ 20 %, seed 113) đo neo · Andy V1 ↔ Claude V1c đo độ rõ · V1r ≥ 48 giờ cho hình học · cờ bắt bẫy < 0,70 · bẫy lọc khỏi mọi nhãn. **Chờ Andy duyệt README v1.2 trước khi chạy (QĐ 109)** |
| **v1.1 APPROVED** | 2026-11-16 | **QĐ 359** (Andy Tin #1956 "duyệt và commit") — §5 câu 5–8 duyệt theo khuyến nghị; câu 9 (P2) ghi chờ. Việc tiếp: T01 FID-022 trang vẽ (chế độ mù / verify + test V1–V15) |
| v1.1 DRAFT (sửa sau cross-check, QĐ 355) | 2026-11-16 | Andy Tin #1942 "đồng ý" — theo [Copilot](../../docs/records/consultations/ALN-CONS-075/copilot_crosscheck_exp113_20261116.md) + [GPT](../../docs/records/consultations/ALN-CONS-075/gpt_crosscheck_exp113_20261116.md): §2.13 viết lại — định nghĩa pixel chuyển sang **Sổ đặc tính v0.4** (`pixel_bang_chung` / `pixel_ngu_canh` / `pixel_chong_lan`) · (a2) 3 vùng · (a3) biên + chồng lấn · (b) / (e) hai luồng vận hành / Gold (Gold vẫn máy-trước, `machine_assisted`) · (d2) bảng năng lực tách khỏi định nghĩa, mỗi số có nguồn EXP-099 (Hydro) / EXP-138 (LineVue) · tên lớp `*_STRAND` · (g) provenance tách / gộp / `UNCLASSIFIED_PROVENANCE` + lineage từng thành phần nguồn; §3.1 B1r đối chứng + B2 `NOT_GOLD · NOT_MODEL_UNSEEN`, 3 tệp riêng; §3.5 neo theo proposal, 3 loại + tử / mẫu + hiệu B2 − B1r, cờ 0,30 chưa hiệu chuẩn; §3.3 ba loại đồng thuận, PASS giữ QĐ 296; §4 test V1–V15; §5 câu 8–9. Không theo: Gold "không xem máy lượt đầu" (Copilot, trái QĐ 351) · schema 11 trường (→ Sổ) · B2 sau v0.2 · nhập M11 vào PASS |
| v1.1 DRAFT (đồng bộ QĐ 353 / 354) | 2026-11-16 | §2.13 (f) nguồn ROI = TR-LV + CA-LV-old (vai FID-002 v0.7) · §2.13 (g) `nguoi_sua` thuộc nhóm máy đề xuất cho M6 · §3.2 loại thêm Q4 + cụm ± 30. Gửi tư vấn: [phiếu](../../docs/records/consultations/ALN-CONS-075/GUI_AI_CROSSCHECK_EXP113_v11.md) (Andy Tin #1938) |
| v1.1 DRAFT | 2026-11-16 | **Gói GT** (Andy Tin #1927; QĐ 351 / 352): §2.13 Pixel GT Specification (nguyên tắc · máy đề xuất trước · trạng thái mask · "pixel thuộc lỗi" + nguồn đề xuất + gọi lớp theo lớp · Gold protocol cho T35 · mã tập) · Bước B2 lượt máy-đề-xuất đo neo + tốc độ (không vào PASS) · báo kèm neo (cờ > 0,30 TẠM) · trang vẽ chế độ verify · §5 câu 5–7. Chờ Andy duyệt (QĐ 109) |
| **v1.0 APPROVED** | 2026-11-13 | **QĐ 296** (Andy Tin #1465): duyệt nội dung v0.10 — trạng thái + bảng §5; việc kế Bước 0 |
| v0.10 | 2026-11-13 | Andy Tin #1463 "quan điểm Claude tư vấn tốt nhất": **§0b K1–K9** · tiêu chí tách **quyết định** (thấy lỗi · số instance · kappa lớp ≥ 10 vết · hình học **Andy ↔ Andy sau ≥ 48 giờ**) và **báo kèm** (mức · macro-F1 · P10 / P90 · lệch · Andy ↔ Claude hình học) · vòng 2 nên có người 2 thật |
| v0.9 | 2026-11-13 | Andy Tin #1460 rà kế hoạch V4 + Copilot: **§0 bảng đối chiếu** (16 ý kế hoạch · 20 ý Copilot C1–C20); thêm `parent_region_id` · toạ độ chi tiết (gốc 0, exclusive, làm tròn, clip, box 0, đổi xyxy, 1 hàm chung) + JSON mẫu · 5 thẻ vùng dày · quota 30 ROI (dày 10) · hai người cùng sai → "đồng thuận nội bộ" · số lỗi / ROI · macro-F1 + cặp dễ nhầm · P10 / P90, lệch diện tích / tâm · PASS theo lớp · v0.3 + tập mới · 4 tệp đầu ra + D1–D7 · Class Cards |
| v0.8 | 2026-11-13 | Andy Tin #1459 "bổ sung vào trình tôi xem lại, không để thiếu chi tiết": **viết lại gộp** toàn bộ v0.1–v0.7 thành 1 bản có thứ tự (nền · trạng thái · hình học · cỡ · thẳng · gộp · khác lớp · theo lớp · toạ độ · thẻ · không làm · Hydro · bước 0–E · chọn ROI · người vẽ · ghép · tiêu chí · kết luận · công cụ); bỏ chữ cũ mâu thuẫn ("cờ region", "đường trục") |
| v0.7 | 2026-11-13 | Tin #1458: vùng bao theo lớp · chưa chắc lớp = 1 candidate · 3 ca chạy thử |
| v0.6 | 2026-11-13 | Tin #1457: chỉ box thẳng, bỏ đường trục |
| v0.5 | 2026-11-13 | Tin #1456: người 2 = Claude, Andy duyệt · `HUMAN_AI_PILOT` |
| v0.4 | 2026-11-13 | Tin #1455: 12 ý GPT + 4 điểm sửa (CONS-068) |
| v0.3 | 2026-11-13 | Tin #1452 / #1453: cách Hydro vẽ box · toạ độ CVAT → COCO |
| v0.2 | 2026-11-13 | Tin #1451: cách vẽ box (cỡ · thẳng / xiên · gộp · khác lớp) |
| v0.1 | 2026-11-13 | Kế hoạch DRAFT (ALN-303, Tin #1450) |
