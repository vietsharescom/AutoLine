# ALN-RPT-022 — Mask / OBB cho vết LineVue: báo cáo cuối — số đã tính, khảo sát còn thiếu, FID cần viết, thứ tự code
ID: ALN-RPT-022 | Version: v1.0 | Status: APPROVED | Date: 2026-11-04
Truy vết: SRS-S1-004 · QĐ 119 (máy điền sẵn box + lớp + mask) · slide 1 James ô 4 ("Box prompt → mask → OBB") · ALN-053 / FID-008 (chưa viết) · ALN-168 (EXP-030) · ALN-178 · ALN-179 · [ALN-CONS-048](../../consultations/ALN-CONS-048_20261104_CONSULTATION_REQUEST_EXP030_MASK_SAM3.md) · [ALN-CONS-049](../../consultations/ALN-CONS-049_20261104_CONSULTATION_REPORT_TONG_HOP_EXP030_MASK_SAM3.md) v0.2 · GPT vòng 2 [`gpt_v2_20261104.md`](../../consultations/ALN-CONS-048/gpt_v2_20261104.md) · EXP-034 · ALN-RPT-020 (lô L01)
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 0
Yêu cầu: Andy phiên 22 — *"phần này mask cực kỳ quan trọng. tôi cần claude phân tích và báo cáo đề xuất chi tiết sẽ làm gì có giải pháp cụ thể, phần nào cần khảo sát thì fid nào, phần nào đã có số liệu thì tính toán có cơ sở ngay. cho tôi bản báo cáo cuối cùng để đi tiếp code. đọc những phân tích chi tiết gpt …/GPT.md"*

Mức bằng chứng: **V0** đo / kiểm trên tệp, code trong phiên này · **V1** suy từ số đo (có heuristic) · **V3** ý kiến. Cột "AI đồng ý" **không** phải bằng chứng (GPT vòng 2 §6) — bảng dưới tách riêng.

## 0. Tóm tắt — đọc phần này là đủ để quyết
1. **Mask ở AutoLine có 3 việc, làm theo thứ tự:** **U1** (mask trung gian → OBB / box gọn hơn, người không phải xem mask) → **U2** (mask pixel giao khách — chỉ khi James trả lời "cần") → **U3 / vùng bất thường** (2 thí nghiệm riêng ALN-178 / ALN-179).
2. **Số mới tính trong phiên (V0 / V1) đổi cách làm SAM 3:** processor SAM 3 **ép méo** ảnh 1.920 × 1.080 thành **1.008 × 1.008**; mask thô ra **288 × 288** → một ô mask = **6,67 px ngang** ảnh gốc. Vết long scratch đo trên pilot rộng trung vị **2,5 px** (V1) — **28 / 32 vết hẹp hơn 1 ô mask**. Chạy SAM 3 trên cả ảnh như hiện tại gần như **không thể** cho mask đúng bề rộng vết mảnh; crop 256 px → ô mask 0,89 px. Đây là **giả thuyết mạnh phải đo** (nhánh A / B / C ở §3), không phải kết luận.
3. **Giới hạn lợi ích về giờ người (V1, lô L01 thật):** người sửa hình **16 / 69** box nháp (23 %) nhưng **gán lớp 58 / 69** — trung bình ~13 s / thao tác → sửa hình tối đa ~**21 s / ảnh** trên ~118 s / ảnh active (~18 %). → U1 **không** phải đòn bẩy giờ lớn nhất (gán lớp — EXP-029 — lớn hơn ~3,6 ×); giá trị chính của U1 là **chất lượng hình học nhãn** (R @ 0,5 Q4 0,17, trần nếu gộp + sửa hình đúng ≈ **0,51**).
4. **Thiết kế: thăm dò trước, xác nhận sau (GPT vòng 2):** EXP-030 v0.4 = **thăm dò** trên **pilot (OOF) + Q4**, **không đọc gold E3**; báo hiệu ứng + KTC theo lượt quay, cấu hình chính ghi trước. Chỉ khi có triển vọng mới **xác nhận** một lần trên E3 + lô Stage 1 mới (đo giờ người).
5. **Code tiếp theo:** viết **FID-008** (module `mask_obb`: crop / phóng, OBB 3 trạng thái, gộp box cùng trục, lưu metadata) → test viết trước → code → **EXP-030 v0.4** chạy. Song song: FID-000 bổ sung thước OBB / vết mảnh. U2 (FID-014 §3.15 quy ước mask + FID-009 phần B đo giờ) **chờ James**.
6. **Andy cần quyết (§7):** (1) duyệt hướng này + cho viết FID-008 · (2) gửi James câu A / B · (3) EXP-030 v0.4 thăm dò trên pilot + Q4 (không đọc E3).

## 1. Số đã có — tính ngay (không chạy thí nghiệm mới)
| # | Đại lượng | Giá trị | Mức · nguồn |
|---|---|---|---|
| S1 | Resize SAM 3 | 1.920 × 1.080 → **1.008 × 1.008, ép méo** (không pad): ngang × 0,525 · dọc × 0,933 | V0 — `Sam3TrackerProcessor` trên ảnh pilot P01 + `models/sam3/processor_config.json` |
| S2 | Mask thô SAM 3 | `low_res_mask_size` **288** → 1 ô = **6,67 px ngang · 3,75 px dọc** ảnh gốc; cáp chạy dọc → bề rộng vết chịu ô 6,67 px | V0 — `models/sam3/config.json` |
| S3 | Nếu crop vuông rồi đưa vào 1.008 | crop 256 px → ô 0,89 px · crop 512 px → 1,78 px | V0 tính |
| S4 | Bề ngang box (AABB) trung vị, pilot + L01 | long scratch **26 px** (61 box) · crushed 31 px (65) · deposit 44 px (9); sau resize SAM 3: 13,7 / 16,4 / 23,0 px | V0 — nhãn khoá b3 + L01 (không đọc gold) |
| S5 | **Bề rộng vết thật** long scratch (mặt cắt độ sáng ngang box, FWHM, 32 box thẳng pilot) | trung vị **2,5 px** (p25 2,0 · p75 5,0) · **12 %** bề ngang box · **28 / 32 < 1 ô mask** | **V1** heuristic, chưa kiểm bằng mắt |
| S6 | Lô L01 thật (10 ảnh, 69 box nháp) | sửa hình **16** · gán lớp **58** · xoá 10 · thêm 3 · giữ 1 · **1.182 s active** (~118 s / ảnh) · ~13 s / thao tác (trộn) | V0 số đếm (`runs/STAGE1/lo_L01/thao_tac.json` · `thoi_gian.json`) · V1 chia trung bình |
| S7 | Trần U1 trên Q4 (nháp U2) | R @ 0,5 **0,17**; 19 / 35 vết dài bị trượt nhưng nháp **phủ ≥ 50 %** → nếu gộp + sửa hình đúng hết: R ≈ (9 + 19) / 55 ≈ **0,51** | V1 — EXP-034 §4.1 |
| S8 | Hydro chuyên gia | **0 mask / 3.864 nhãn**; 260 nhãn có góc ≠ 0 (6,7 %) | V0 — `cable_{1,2,3}.json` |
| S9 | Thư mục `good` LineVue có sạch không | pilot: **7 / 10 ảnh `good` có vết** Andy vẽ | V0 — `runs/ALN-044/pilot/danh_sach.json` + nhãn b3 |
| S10 | Code đã có | `score.mask_metrics` · `mask_iou` · `boundary_iou` · `masks.cldice` · `s0._iou_poly` (IoU đa giác) · `m3.py` (P1 + `minAreaRect`) · `stage1.py` (sự kiện CVAT, `reject_reason`) | V0 |
| S11 | Gold E3 đã đọc | 6 lần (sổ `runs/ALN-EXP-027/so_doc_gold.jsonl`); EXP-029 chấm = lần 7 | V0 |

![Bề rộng vết vs ô mask SAM 3](figs/f1_be_rong_vet_vs_o_mask.png)
*Hình 1 — bề rộng vết long scratch (xanh đậm, FWHM, 32 vết pilot) so với bề ngang box (xanh nhạt) và ô mask SAM 3: cả ảnh 6,67 px (cam) · crop 256 / 512 px (đứt). Script: [make_fig.py](make_fig.py) — chỉ đọc nhãn pilot b3.*

**Hệ quả tính được:**
- (S2 + S5) vết mảnh < 1 ô mask ⇒ **mask SAM 3 từ cả ảnh không thể đúng bề rộng**; nó chỉ có thể "đúng hướng" (trục) hoặc tô cả vùng ô → giải thích được "tô cả sợi" của dự án trước mà không cần đổ lỗi cho mô hình. Phải đo (§3 nhánh A / B / C).
- (S6) lợi ích giờ người của U1 bị chặn trên ~18 % thời gian active; đòn bẩy lớn hơn là **gán lớp** (EXP-029 đang chạy) → mask / OBB không thay được ưu tiên EXP-029.
- (S6 vs EXP-034) người **giữ phần lớn hình nháp** (sửa 23 %) dù nháp lệch hình nhiều so với box người tự vẽ mù → có **hiệu ứng neo**: hình box sai được chấp nhận → U1 có giá trị **chất lượng nhãn** (Stage 2 học box gọn) hơn là giờ.
- (S7) ngưỡng thăm dò "+0,10 tuyệt đối" = sửa được ~6 / 19 vết sửa-được (~⅓) — có cơ sở số, nhưng là **mức hiệu ứng mong muốn**, không phải cổng (GPT vòng 2 §C) — xem §3.4.

## 2. Ba hướng, giải pháp cụ thể
| Hướng | Câu hỏi | Giải pháp | Trạng thái |
|---|---|---|---|
| **U1** mask → OBB / box gọn | OBB từ SAM 3 có tốt hơn **gộp hình học đơn giản** không? | module `mask_obb` (FID-008): crop / phóng · SAM 3 P1 / P2 · OBB robust 3 trạng thái · gộp box cùng trục · so 4 nhánh (§3) | **làm ngay** (sau Andy duyệt FID-008 + README) |
| **U2** mask pixel giao khách | khách có cần? sửa mask máy có nhanh hơn vẽ / click? | quy ước mask (FID-014 §3.15) · A / B / C đo giờ + chất lượng cuối (FID-009 phần B) | **chờ James** (câu A / B) |
| **U3** mask làm đích học | học trên mask / dải có detect vết mảnh tốt hơn box? | 3 nhánh cùng fold: box · mask SAM 3 (crop) · dải tolerance từ trục box | ALN-178 — sau U1 |
| **Vùng bất thường** ("đổ nước") | vết li ti detector bỏ qua có nổi lên trên bản đồ bất thường? | học nền ảnh lành → anomaly map → gom vùng → `anomaly_region` (tách `defect_instance`) | ALN-179 — cần khảo sát K6 trước |

## 3. EXP-030 v0.4 — thiết kế đề xuất (thăm dò)
### 3.1 Dữ liệu
- **Thăm dò:** pilot **76 vết** (nháp = dự đoán OOF 5 fold EXP-026, không dùng nháp train-on-all) + **Q4 55 vết** (nháp = cấu hình khoá QĐ 125, EXP-032; Q4 đọc ghi sổ). **Không đọc gold E3.**
- **Xác nhận (sau, nếu thăm dò có triển vọng):** gold E3 **một lượt** (lần 8) + lô Stage 1 mới (đo giờ người, FID-009).

### 3.2 Bước 1 — kiểm kỹ thuật độ phân giải (trả lời S2 / S5 bằng đo, không suy)
Cùng một tập box (pilot), 3 cấu hình đầu vào SAM 3: **A** cả ảnh (hiện tại) · **B** crop quanh box giữ cỡ gốc (pad tới vuông) · **C** crop + phóng tới 1.008. Ghi: cỡ crop · hệ số · tensor thực · cỡ mask trước / sau hậu xử lý · ánh xạ toạ độ về ảnh gốc. Đo: bề rộng mask theo trục so với S5 · số mảnh · tỉ lệ mask ngoài box · tỉ lệ "tô cả sợi". Luật đọc (GPT vòng 2): C ≈ B ⇒ lợi ích do crop; C ≫ B ⇒ mới nghiên cứu tỉ lệ phóng. Tỉ lệ crop chọn **trên pilot**.

### 3.3 Bước 2 — 4 nhánh trên box nháp
| Nhánh | Cách | Câu hỏi |
|---|---|---|
| **A** | box nháp thô | baseline |
| **B** | **gộp hình học**: box cùng trục (lệch góc ≤ 10°, khoảng hở dọc trục ≤ 1 bề rộng sợi ~ QĐ 133 Q1) gộp thành 1; co bề ngang theo mặt cắt độ sáng (như S5) | hình học tự nó cải thiện bao nhiêu |
| **C** | SAM 3 cả ảnh → OBB (+ gộp B) | SAM góp thêm bao nhiêu |
| **D** | SAM 3 crop / phóng (cấu hình chọn ở bước 1 trên pilot) → OBB (+ gộp B) | crop / phóng góp thêm bao nhiêu |
**OBB robust (GPT):** tách mảnh → bỏ mảnh nhỏ **xa trục** (ngưỡng ghi trước) → trục chính robust → đầu mút theo percentile (2 / 98) → bề rộng robust; 3 trạng thái `obb_generated` · `obb_uncertain` · `fallback_original_box` (giữ box gốc khi: mask rỗng / < 5 % box · > 3 mảnh rời xa trục · trục lệch trục box > 15° khi box thẳng · OBB > 1,5 × diện tích box). Test tổng hợp bắt buộc: vết cong · đứt đoạn · 2 vết sát nhau · chấm đen xa trục · bề rộng không đều.

### 3.4 Chỉ số + cách đọc (ghi trước)
- **Chính:** R @ IoU 0,5 (IoU đa giác nếu OBB) + P @ 0,5, **từng thước riêng** (pilot OOF · Q4), KTC bootstrap **theo lượt quay**; báo theo nhóm độ dài / tỉ lệ cạnh / số đoạn. Phụ: R ghép tâm · số box / ảnh · tỉ lệ `fallback`.
- **Cấu hình chính ghi trước:** so **D vs B** (nhánh "SAM tốt nhất có thể" vs "không SAM"); C, A chỉ mô tả. Không chọn nhánh đẹp nhất sau khi xem.
- **Đọc thăm dò (không phải cổng):** "có triển vọng" khi D − B ≥ **+0,10 tuyệt đối** R @ 0,5 trên **cả** pilot và Q4, cận dưới KTC > 0, P không giảm. Cơ sở số của 0,10: ≈ ⅓ trong 19 vết Q4 sửa-được (S7). Không đạt ⇒ dùng **B** (không SAM) cho Stage 1, ghi "SAM không cần cho OBB".
- **Kiểm lỗi mask có mục tiêu (~15 phút Andy):** 30–40 mask = **⅓ ngẫu nhiên · ⅓ OBB đổi nhiều nhất · ⅓ theo kiểu vết** (mảnh / mảng / nhiều mảnh); người thấy box gốc + OBB; 7 nhãn lỗi (`correct_target` · `wrong_object` · `over_segment_strand` · `missed_scratch` · `fragmented` · `empty` · `uncertain`) + mức nghiêm trọng (nhẹ / nặng). Báo số trong mẫu — **không** suy tỉ lệ lỗi toàn hệ thống.
- **Lưu đủ cho ALN-178:** mask gốc · prompt · crop / scale · skeleton · dài / rộng · số mảnh · độ lấn 1 / 2 / 3 px · checkpoint · thời gian.

### 3.5 Chi phí
0 USD · GPU ~20–30 phút (SAM 3 ~4 GB, chạy **sau** khi EXP-029 train xong) · Andy ~15 phút (kiểm lỗi mask) · không đọc gold E3.

## 4. Khảo sát còn thiếu — ai làm, thuộc FID / EXP nào
| # | Khảo sát | Vì sao cần | Ai | Thuộc |
|---|---|---|---|---|
| K1 | Khách có cần mask pixel? (câu A / B tiếng Anh dưới) | quyết U2 | Andy → James | FID-009 phần B · FID-014 §3.15 |
| K2 | SAM 3 thật: tensor / mask trước-sau hậu xử lý trên crop | S1–S3 mới là config + tính | Claude | **FID-008** (thử khô) / EXP-030 bước 1 |
| K3 | Bề rộng vết thật — kiểm S5 bằng mắt ~20 vết | S5 là heuristic | Claude vẽ hình · Andy xem 5 phút | EXP-030 bước 1 |
| K4 | CVAT local có công cụ SAM tương tác (click) không | nhánh C của U2 | Claude | FID-009 phần B |
| K5 | Thời gian **theo loại thao tác** (sửa hình vs gán lớp vs xoá) | S6 chỉ có trung bình trộn | Claude (tách sự kiện CVAT) | FID-009 phần B (nhật ký) |
| K6 | Tập ảnh **lành thật** cho anomaly (S9: `good` không sạch) | nền học ALN-179 | Andy duyệt danh sách · Claude chọn | ALN-179 |
| K7 | Thước vùng: người khoanh vùng hư ~20 ảnh | đo anomaly / vết li ti | Andy | ALN-179 |

Câu gửi James (tiếng Anh, sửa từ GPT): *"For Stage 1 deliverables, do you require (A) boxes / oriented boxes with class only, or (B) boxes / oriented boxes with class plus a pixel mask for each defect?"*

## 5. FID cần viết / sửa
| FID | Nội dung | Khi nào | Code |
|---|---|---|---|
| **FID-008 (mới)** — box → mask → OBB | crop / phóng (A / B / C) có ánh xạ toạ độ · SAM 3 P1 / P2 (điểm dương dọc trục) · OBB robust 3 trạng thái · gộp box cùng trục (nhánh B) · lưu metadata · luật multimask ghi trước | **ngay** (DRAFT → Andy duyệt) | `src/autoline/mask_obb.py` + `tests/test_mask_obb.py` (test tổng hợp 5 ca §3.3, viết trước) |
| **FID-000 v1.0** (bổ sung N12) | IoU đa giác OBB (chuyển `_iou_poly` từ s0 vào `score`) · centerline P / R dung sai δ = 1 / 2 / 3 px · bootstrap theo lượt quay cho R / P box | cùng FID-008 | `score.py` + canary |
| FID-014 §3.15 | quy ước mask (GPT Q3): `defect_group_id` = 1 box · mask nhiều mảnh · chỉ vết nhìn thấy · không nối khoảng đứt · không tô khe / bóng / chấm đen · `mask_uncertain` | **chỉ khi K1 = B** | không code |
| FID-009 phần B | OBB đề xuất hiển thị trên CVAT · `box_approved` / `mask_approved` tách · mask **sau** duyệt box (U2), OBB U1 **trước** · nhật ký thời gian theo loại thao tác (K5) · công cụ click (K4) | sau EXP-030 / K1 | `stage1.py` |
| EXP-030 **v0.4** README | §3 trên | sau FID-008 duyệt | `m3.py` v0.2 gọi `mask_obb` |
| ALN-178 · ALN-179 | README riêng | sau U1 · sau K6 / K7 | — |

## 6. Thứ tự làm (đường găng để "đi tiếp code")
1. Andy duyệt báo cáo này + cho viết **FID-008** · gửi James câu K1.
2. Claude: FID-008 DRAFT (+ FID-000 bổ sung N12) → Andy duyệt.
3. Claude: `tests/test_mask_obb.py` (đỏ trước) → `mask_obb.py` → test xanh · K2 thử khô trên 4 box pilot.
4. Claude: README EXP-030 v0.4 DRAFT → Andy duyệt (QĐ 109) → chạy bước 1 → bước 2 (sau EXP-029 xong GPU) → kiểm lỗi mask (Andy ~15 phút) → báo cáo + sổ cái.
5. Nếu "có triển vọng" → xác nhận E3 (lần 8) + lô Stage 1 kế (giờ người, K5). Không → Stage 1 dùng nhánh B (gộp hình học).
6. K1 = B → FID-014 §3.15 + FID-009 phần B (A / B / C). ALN-178 / 179 theo kế hoạch riêng.

## 7. Andy cần quyết
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | Duyệt hướng U1 trước (thăm dò pilot + Q4, không đọc E3) và cho Claude viết FID-008 | **Duyệt** |
| 2 | Gửi James câu A / B (K1) | **Gửi** — quyết U2 |
| 3 | 4 nhánh A / B / C / D, cấu hình chính D vs B, +0,10 là **mức triển vọng**, không là cổng | **Đồng ý** |
| 4 | Thứ tự GPU: EXP-030 chạy **sau** EXP-029 (đang train R7k) | **Đồng ý** |

## 8. Bảng "AI đồng ý" ≠ "bằng chứng" (GPT vòng 2 §6)
| Nhận định | AI đồng ý | Bằng chứng thực nghiệm |
|---|---|---|
| U1 trước | 3 / 3 | S6 · S7 (V1) — giá trị chất lượng hình học, giờ ≤ ~18 % |
| SAM 3 cả ảnh không đủ cho vết mảnh | Claude (GPT: cần đo) | S1 · S2 V0 · S5 V1 — **chưa đo mask thật** |
| Gộp hình học có thể đủ | GPT · Claude | chưa — nhánh B |
| Mask pixel cần cho khách | 0 / 3 khẳng định | chưa — K1 |
| Anomaly giảm bỏ sót | GPT: tin cậy thấp | chưa — ALN-179; S9 cho thấy nền `good` không sạch |

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 và Q4 cùng các lượt quay với pilot (khác cụm khung). Báo cáo này **không đọc gold E3**; EXP-030 v0.4 thăm dò cũng không đọc — chỉ bước xác nhận sau (lần 8). Q4 cũng do Andy vẽ, cùng lượt quay — không phải bộ kiểm độc lập theo video.

## 9. Đính chính hồ sơ trước
- [ALN-CONS-049](../../consultations/ALN-CONS-049_20261104_CONSULTATION_REPORT_TONG_HOP_EXP030_MASK_SAM3.md) §0.1 ý 3: "vết 2–5 px" ở v0.2 là **giả định**, nay có số đo **V1** (S5: 2,5 px trung vị); "ô mask ≈ 7–8 px" (V3, giả ¼) → số thật **6,67 px ngang** (S2, V0, mask 288). Kết luận "phải crop + phóng" hạ thành **giả thuyết mạnh phải đo** (GPT vòng 2 §A).

## 10. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 **APPROVED** | 2026-11-04 | **QĐ 140** (Andy "duyệt …/ALN-RPT-022…/README.md") — [nguồn](../../source/20261104_andy_aln_qd140_duyet_rpt022_mask_obb.md) |
| v1.0 DRAFT | 2026-11-04 | Viết theo yêu cầu Andy phiên 22 sau GPT vòng 2 (`gpt_v2_20261104.md`): số S1–S11 tính trong phiên · 4 hướng · EXP-030 v0.4 thăm dò (pilot + Q4, 4 nhánh, không đọc E3) · khảo sát K1–K7 · FID-008 mới + FID-000 N12 · thứ tự code |
