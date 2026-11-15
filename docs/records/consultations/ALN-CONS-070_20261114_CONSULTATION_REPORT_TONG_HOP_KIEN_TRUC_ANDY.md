# ALN-CONS-070 — Tổng hợp tư vấn: kiến trúc "tiêu chuẩn pixel dẫn đường + train học tiếp" (sau V2) + Claude đối chiếu số liệu
ID: ALN-CONS-070 | Version: v1.1 | Status: **DONE — QĐ 313** (Andy Tin #1605 duyệt có điều kiện theo Grok) · lộ trình đã vào ALN-RPT-046 §4b | Date: 2026-11-14
Loại: TỔNG HỢP TƯ VẤN
Phiếu: [ALN-CONS-070 REQUEST v0.1](ALN-CONS-070_20261114_CONSULTATION_REQUEST_KIEN_TRUC_ANDY_SAU_V2.md) · Andy Tin #1601 *"phân tích kèm với những data dữ liệu thử nghiệm đối chiếu lại và đề xuất giải pháp tốt nhất"*
Nguyên văn Copilot: `docs/records/Andy_Note/COPILOT.md` (524 dòng, sha256 `c5e0c5e1daf0798b…`) — bản lưu: [ALN-CONS-070/copilot_20261114.md](ALN-CONS-070/copilot_20261114.md) · kết luận Copilot: **đồng ý kiến trúc Andy; 3 nguyên tắc: tiêu chuẩn phải được xác nhận bằng dữ liệu + chuyên gia · nhãn sinh từ tiêu chuẩn qua kiểm soát chất lượng trước khi train · model mới kiểm độc lập, không dùng chính tiêu chuẩn làm thước duy nhất**.
Nguyên văn GPT (Andy Tin #1603): `GPT.md` (114 dòng, sha256 `d8fe2d9e2127fac4…`) — bản lưu: [ALN-CONS-070/gpt_20261114.md](ALN-CONS-070/gpt_20261114.md) · kết luận GPT: **đồng ý; nguyên lý "tiêu chuẩn là thông số dẫn đường + thước, không phải giới hạn học của model"; không khoá box cũ làm giới hạn tìm kiếm / hình học / GT; chỉ nhãn người xác nhận mới vào train**.
Ký hiệu: **V0** kiểm trên tệp · **V1** suy từ số đo · **V3** ý kiến.

## 0. Tóm tắt điều hành
**Cả hai AI (Copilot, GPT) đồng ý kiến trúc Andy**: tiêu chuẩn pixel dẫn đường + làm thước → sinh nhãn theo tiêu chuẩn → người xác nhận → train detector học tiếp → gold độc lập kiểm. Đối chiếu số liệu dự án **ủng hộ** hướng này (GT tay thiếu 22 % vết; train lại trên GT tay thua 3 lần; tiêu chuẩn pixel đạt 0,74–0,93 trên box đã là vết) nhưng cho thấy **3 chỗ hở chưa có số**: (1) **chưa có định nghĩa âm bằng số** (~94 / 97 box RF mỗi ảnh là rác) · (2) **ngưỡng không chuyển giữa cáp / nguồn** (EXP-095: 0 / 8 lớp) · (3) giả thuyết "nhãn tốt hơn → detector tốt hơn" **chưa được đối chứng**. Giải pháp: 8 bước §6, trong đó 3 việc làm ngay được: **V4 Bước 0 ∥ ALN-317 đo đặc tính ∥ đối chứng train p23 + 19 vết audit**.

![bằng chứng](ALN-CONS-070/figs/bang_chung.png)
*Cách đọc: trái — tỉ lệ vết tìm được (pilot): RF giữ hết box thấy 95 %, cấu hình B hiện 7 box đầu còn 53 %, xếp hạng A (EXP-120) không hơn, 4,6 % vết RF không có box; phải — độ đúng các luật tiêu chuẩn pixel trên box đã là vết (xanh = tốt, đỏ = yếu / chưa có); "ngưỡng chung 2 nguồn" 0 / 8 lớp (EXP-095).*

## 1. Copilot — đối chiếu từng ý với số liệu dự án
| Q | Copilot | Đối chiếu số liệu | Claude |
|---|---|---|---|
| Q1 | Đồng ý kiến trúc; tiêu chuẩn 2 cấp: **định nghĩa vật lý** (lỗi là gì) + **đặc tính đo được** (máy phân biệt thế nào) | V0: REF-018 V3 đã đúng 2 cấp — Phần A defect_spec (định nghĩa) + Phần C machine_spec (70 đặc tính). EXP-045: 85 box bị xoá → 35 rác thật · 19 vết thật chưa vẽ (22 %) · 14 bất định · 9 sai hình học · 8 có vết (số Copilot trích, khớp tỉ lệ 22 % dự án dùng) | **Đồng ý**; không cần sửa cấu trúc sổ |
| Q2 | Xây **kho mẫu âm khó** có lý do: N1 nền vật liệu (vân / khe / mép sợi) · N2 hiện tượng ảnh (bụi, bóng, chói, đổi màu) · N3 vùng dễ nhầm; mỗi nhóm 100–150 mẫu + 200–300 dương; box bị xoá ≠ âm chắc | **Nguồn âm đang có (V0):** EXP-045 35 rác thật (mã N01–N10) · L01 người duyệt xoá 10 box (dirt 8 · nền 1 · texture 1) · `Andy1011/Shadow` 389 ảnh — **225 là `inspection_14` (test niêm phong) → KHÔNG được dùng**; còn 164 · `Discloration` 40 (2 ảnh `_14`) → **thiếu xa 300–450 mẫu âm** | **Đồng ý, đây là việc thiếu lớn nhất.** Bổ sung: loại `_14` / `_09` khỏi kho âm; mẫu âm lấy từ box RF điểm cao trên video phát triển, Andy chấm mù theo 3 nhóm |
| Q3 | V4 và ALN-317 **song song**; ALN-317 đo + ghi ngay, **chưa được tự loại box** | Phần D (QĐ 297): loại box cần OPERATIONAL_VALIDATED, hiện 0 / 70 | **Đồng ý.** Lưu ý: thang trạng thái Copilot (MEASURED / REPLICATED / VALIDATED / APPROVED / FINAL) khác thang dự án 8 bậc (CANDIDATE … FINAL, CONS-066 P68) — giữ thang dự án |
| Q4 | Train **1 lớp DEFECT trước**, multi-class sau; nhãn lưu lớp · box · thuộc tính · mức · nguồn · độ tin · phiên bản tiêu chuẩn; thứ tự: nhãn mới → đầu phụ thuộc tính → cuối cùng mới kênh ảnh phụ | V0: detector hiện đã 1 lớp (`p23_hydro1`); Hydro 1 lớp 83,05 > 7 lớp 78,5 (CONS-039); train lại trên nhãn box tay thua `p23` 3 lần (EXP-049 / 050 / 063) | **Đồng ý** — đúng điều T34 giải thích: đổi **nguồn nhãn**, không đổi model trước |
| Q5 | Định nghĩa đo chung, **ngưỡng theo cáp**; khách mới: 1 ảnh sạch nhận cáp · 3 ảnh hiệu chỉnh · 5 ảnh kiểm | V0: EXP-095 **0 / 8 lớp giữ được ngưỡng chung**, 8 / 8 đạt riêng nguồn · bề rộng sợi A 69 · B 56 · C 44 px (EXP-044) · coh / L_tb đổi chiều theo cáp (QĐ 298). Con số 1 / 3 / 5 ảnh: **V3, chưa có bằng chứng** | Đồng ý hướng; số ảnh hiệu chỉnh phải đo (đề xuất đo bằng cách bỏ dần video trên 15 video pilot) |
| Q6 | Không top-K cứng; RF → lọc trùng → kho ứng viên → tiêu chuẩn → KEEP / REVIEW / REJECT, mỗi box bị loại có `drop_reason` | V0: lọc trùng + dải cáp mất 0 / 317 vết (EXP-102); QĐ 311 đã lưu box ngoài top-7 | **Đồng ý**; REJECT chỉ = chuyển tầng "xem thêm" có lý do (Phần D), không xoá |
| Q7 | **Duyệt EXP-121**: D · Q4z · Q4f · Q2z + nhánh "DINO tin thấp → Qwen ý kiến thứ 2"; Qwen không làm detector, không tự làm GT | V0: EXP-121 README DRAFT có đúng 4 nhánh + nhánh kết hợp; abrasion F1 0,49 là chỗ cần cứu | **Đồng ý** — chờ Andy duyệt EXP-121 |
| Q8 | **3 thước độc lập**: chuyên gia / người xác nhận · tiêu chuẩn pixel · giờ người; cần video mới chưa dùng | V0: `inspection_14` niêm phong (V19) — Andy đã xem 225 ảnh làm Shadow (rò nhẹ, V3 README); `_09` sạch trừ f72 | Đồng ý; thước giờ người = V4 pilot |
| Q9 | 3 rủi ro: tiêu chuẩn đo trên box cũ rồi kiểm bằng box cũ · model học luật nhưng không học lỗi thật · gộp ngưỡng mọi nguồn | **Rủi ro 1 đang có thật (V0):** các ngưỡng hôm nay (vùng li ti, vết ngắn, cổng lớp) đều chọn trên box / ô Andy đã chọn — vết ngắn 3 mẫu "không vẽ", vùng li ti bỏ-1-video tụt 0,89 → 0,56 | **Đồng ý**; kiểm ngưỡng trên video mới (V4 pilot) trước khi dùng sinh nhãn |

**Copilot sai / thiếu:**
- Không nhắc **video test `_14` đã bị Andy xem 225 ảnh** khi xếp Shadow → nếu lấy Shadow làm kho âm sẽ rò vào test cuối.
- "Train lại tốt hơn `p23` trên gold độc lập" — **gold LineVue hiện có (E3 20 ảnh) cũng là box Andy vẽ chưa chuẩn** (CA-048) → cần gold vẽ theo quy chuẩn V4 mới so được.
- Kế hoạch 7 việc không nêu **ai gán mẫu âm**: QĐ 192 không giao Andy CVAT → phải là tấm chấm mù kiểu 40 ô (Andy đã làm được ~50 box / vòng).

## 2. Giải pháp tốt nhất (Claude, sau đối chiếu)
| Bước | Việc | Đầu ra | Tiêu chí | Căn cứ |
|---|---|---|---|---|
| 1 (song song) | **V4 Bước 0** quy chuẩn vẽ box | trang vẽ 3 tầng + thẻ mẫu + khoá hash | 2 lần vẽ nhất quán | EXP-113 APPROVED |
| 1 (song song) | **ALN-317 máy đo đặc tính** trên mọi box RF (pilot + Q4, không `_09` / `_14`) | bảng box × 70 đặc tính, có phiên bản | 100 % box có số đo | REF-018 C |
| 2 | **Kho mẫu âm có lý do** N1 / N2 / N3 — chọn box RF điểm cao trên video phát triển, Andy chấm mù theo tấm (50 / vòng) | ≥ 300 âm + 200 dương có lý do | không dùng `_14` / `_09` | §1 Q2 |
| 3 | Đặc tính tách **dương ↔ âm theo cáp** (bỏ-1-video) → ngưỡng âm | bảng AUC + ngưỡng theo cáp | giữ R ≥ 0,90 mà bớt ≥ 50 % box | EXP-095, QĐ 298 |
| 4 | **EXP-121** Qwen + class card | gọi lớp so DINOv2 | macro-F1 + 0,05 hoặc abrasion ≥ 0,60 | chờ duyệt |
| 5 | **Sinh nhãn theo tiêu chuẩn** trên lô mới → người xác nhận L1 | bộ nhãn chuẩn + phiên bản tiêu chuẩn | người sửa ≤ x % (đặt khi có số bước 3) | T34 |
| 6 | **Train RF-DETR 1 lớp** trên nhãn chuẩn | model mới | thắng `p23` trên gold vẽ theo V4 + `_09` sạch; giờ người / ảnh giảm | Copilot Q4 |
| 7 | Vòng lặp | — | — | — |
**Không làm:** train thêm trên box tay cũ · ngưỡng chung Hydro + LineVue · Qwen tự làm GT · tự xoá box chưa đủ bằng chứng · dùng ảnh `_14` (kể cả Shadow) làm mẫu.

## 3. GPT — đối chiếu với số liệu dự án (Andy Tin #1603)
GPT không trả lời từng Q1–Q9; tập trung **nguyên lý kiến trúc** + **nguyên tắc box**.
| # | GPT | Đối chiếu số liệu | Claude |
|---|---|---|---|
| G1 | Khác biệt cốt lõi: truyền thống = model học tái tạo nhãn người vẽ; Andy = tiêu chuẩn sinh nhãn, người xác nhận, model học thêm đặc trưng vượt luật | khớp T34 · CA-048 | **Đồng ý** — dùng câu nguyên lý GPT làm bản nháp QĐ kiến trúc |
| G2 | **RF-DETR hiện là 1 lớp** → train trên nhãn mới chỉ học **phát hiện + định vị**; muốn RF tự phân lớp phải đổi đầu ra; phân lớp nên là model riêng | V0: `p23_hydro1` 1 lớp; cổng lớp hiện = DINOv2 logistic riêng (acc 0,74); Hydro 1 lớp 83,05 > 7 lớp 78,5 | **Đồng ý** — điểm Copilot cũng nêu (train 1 lớp trước). Kiến trúc = **2 model**: detector 1 lớp + bộ gọi lớp (DINOv2 / Qwen EXP-121 / đặc tính) |
| G3 | "Train lại thua vì học lại nhãn thiếu" là **giả thuyết**, cần thí nghiệm đối chứng | V0: EXP-049 / 050 / 063 thua `p23`, nhưng chưa từng train trên nhãn đã sửa (thêm 19 vết thiếu EXP-045) để so | **Đồng ý** — hạ T34 từ "giải thích" xuống "giả thuyết"; đối chứng rẻ nhất: train lại `p23` trên pilot + vết `vet_chua_ve` audit (QĐ 192), cùng seed, so trên `_09` sạch |
| G4 | **Không khoá box:** RF box chỉ là điểm khởi đầu; đo pixel trên **toàn dải cáp**, tìm cả vết ngoài proposal; được giữ / dịch / chỉnh / tách / hợp / tạo box mới — nhưng có tiêu chuẩn + provenance + người xác nhận | V0: RF không có box cho **3–5 %** vết (EXP-119 §7); đã có thuật toán **vết pixel quét cả ảnh** (EXP-066 pixel v3) — tách box trúng / rác P1 AUC 0,72 > RF 0,60 | **Đồng ý**; rủi ro: quét pixel toàn dải sẽ **thêm ứng viên rác** (đã ~97 box / ảnh) → chỉ thêm vùng pixel ngoài box RF khi qua ngưỡng âm (bước 3 §2) |
| G5 | **Tách 5 đối tượng hình học:** `rf_proposal_box` (giữ nguyên truy vết) · `pixel_candidate_region` · `tight_box` · `review_roi` · `training_box` (chỉ từ nhãn đã xác nhận) | V0: annotation_spec v0.7 đã có `defect_instance · tight_box · review_roi · DENSE_REGION · uncertain_box` + liên kết `defect_id / fragment_id / parent_region_id` | **Đồng ý, bổ sung 2 loại** `rf_proposal_box` + `pixel_candidate_region` + cờ `training_box` (đã xác nhận) vào annotation_spec |
| G6 | Không đánh giá thành công bằng việc model tái tạo nhãn cũ hay khớp ngưỡng pixel; phải chứng minh tìm tốt hơn **vết thật**, kể cả vết GT cũ bỏ sót, trên dữ liệu độc lập, không tăng công người | khớp Copilot Q8 + CA-048 | **Đồng ý** — thước cuối: `_09` sạch + gold vẽ theo V4 + giờ người V4 pilot |
| G7 | Model được học vượt luật nhưng **không tự định nghĩa lại lỗi** — định nghĩa do tiêu chuẩn + chuyên gia | khớp T33 (Claude giữ: định nghĩa là của chuyên gia / Andy) | **Đồng ý** |

**GPT thiếu:** không trả lời Q2 (kho mẫu âm), Q5 (ngưỡng theo cáp), Q7 (EXP-121), Q3 (thứ tự V4 ↔ ALN-317) — các câu này hiện chỉ có Copilot.

## 4. Điểm chung Copilot + GPT → bổ sung giải pháp §2
| # | Bổ sung | Vào bước |
|---|---|---|
| a | Kiến trúc **2 model**: detector RF-DETR 1 lớp (học từ nhãn chuẩn) + bộ gọi lớp riêng | bước 4 · 6 |
| b | annotation_spec thêm `rf_proposal_box` · `pixel_candidate_region` · `training_box` (provenance) | bước 1 (V4) |
| c | **Thí nghiệm đối chứng giả thuyết T34:** `p23` train lại trên pilot + 19 vết audit ↔ `p23` gốc, cùng seed, chấm `_09` sạch — trước khi đầu tư sinh nhãn hàng loạt | thêm **bước 5a** (rẻ, dữ liệu có sẵn) |
| d | Quét pixel toàn dải cáp chỉ thêm ứng viên khi qua ngưỡng âm | sau bước 3 |
| e | Nguyên lý kiến trúc (câu GPT G1 / G7) → **QĐ kiến trúc** khi Andy duyệt | — |

## 5. Đánh giá đề xuất của chính Claude (tự phản biện)
Claude là người soạn phiếu + đề xuất giải pháp §2 → dễ thiên về ý mình. Chỗ có thể sai:
| # | Đề xuất Claude | Điểm yếu / có thể sai | Mức chắc |
|---|---|---|---|
| E1 | Kho âm ≥ 300 mẫu, Andy chấm mù theo tấm 50 box / vòng | ~6 vòng chấm của Andy (≈ 3–4 giờ); số 300 lấy từ Copilot, **chưa có bằng chứng là đủ** — có thể cần ít hơn nếu 1–2 đặc tính tách mạnh | thấp (cỡ mẫu) |
| E2 | Tiêu chí bước 3: giữ R ≥ 0,90 mà bớt ≥ 50 % box | Chưa có số nào cho thấy đạt được; EXP-106 / 108 / 120 với 7–17 đặc tính đều không bớt box → **rủi ro cao bước 3 không đạt** | thấp |
| E3 | Hiệu chỉnh ngưỡng theo cáp | Pilot chỉ 15 video / 3 loại cáp → mỗi cáp ít mẫu; khách mới có thể không đủ ảnh hiệu chỉnh | vừa |
| E4 | Đối chứng p23 + 19 vết audit | 19 vết thêm vào ~76 vết pilot là thay đổi nhỏ → có thể **không thấy khác biệt dù giả thuyết đúng** (thiếu lực thống kê); kết quả âm không bác được giả thuyết | vừa |
| E5 | Kiến trúc 2 model (detector 1 lớp + bộ gọi lớp) | Gọi lớp hiện 0,74, abrasion 0,49 — **tầng gọi lớp là nghẽn thứ hai** sau định nghĩa âm; EXP-121 có thể không cứu được | vừa |
| E6 | Làm V4 ∥ ALN-317 song song | Nếu V4 đổi quy chuẩn hình học box, số đo ALN-317 trên box RF vẫn dùng được (đo trên box máy, không trên box người) → song song **an toàn** | cao |
| E7 | Thước cuối `_09` sạch + gold V4 + giờ người | `_09` chỉ 193 ảnh / 1 video; gold V4 chưa có → thước cuối **chưa sẵn**, phải xây trong V4 | cao |
**Đánh giá chung:** hướng đúng (2 AI + số liệu đồng ý); **chỗ yếu nhất của đề xuất Claude là bước 3 (ngưỡng âm)** — chưa có bằng chứng tích cực nào; nếu bước 3 không đạt, kiến trúc vẫn chạy được ở chế độ "giữ hết + người xác nhận + giao diện xoá một lần", chỉ chưa bớt được công xoá.

## 6. Kế hoạch đề xuất cuối (Claude, sau Copilot + GPT)
| Bước | Việc | Đầu ra | Tiêu chí | Cần Andy | Chắc |
|---|---|---|---|---|---|
| **1a** | **V4 Bước 0** quy chuẩn vẽ + annotation_spec thêm `rf_proposal_box` · `pixel_candidate_region` · `training_box` | trang vẽ 3 tầng + thẻ mẫu + khoá hash | 2 lần vẽ nhất quán | "làm V4" (README đã duyệt QĐ 296) | cao |
| **1b** | **ALN-317 máy đo đặc tính** trên mọi box RF pilot + Q4 (không `_09` / `_14`) — chỉ đo + ghi, không loại | bảng box × đặc tính, phiên bản | 100 % box có số | README (viết tiếp) | cao |
| **1c** | **Đối chứng giả thuyết T34:** train `p23` lại trên pilot + 19 vết audit ↔ `p23` gốc, cùng seed, chấm `_09` sạch | 1 bảng R / P / box | báo kết quả, không quyết kiến trúc | README | vừa |
| 2 | **Kho mẫu âm N1 / N2 / N3** (box RF điểm cao, video phát triển, Andy chấm mù theo tấm) — **loại Shadow `_14`** | ≥ 300 âm + 200 dương có lý do | không ảnh `_14` / `_09` | Andy chấm ~6 tấm | thấp (cỡ) |
| 3 | Ngưỡng âm **theo cáp** (bỏ-1-video) | bảng AUC + ngưỡng | R ≥ 0,90, bớt ≥ 50 % box | README | thấp |
| 4 | **EXP-121** Qwen + class card | gọi lớp so DINOv2 | +0,05 macro-F1 / abrasion ≥ 0,60 | "duyệt EXP-121" | vừa |
| 5 | Sinh nhãn theo tiêu chuẩn trên lô mới → người xác nhận L1 | nhãn chuẩn + phiên bản | tỉ lệ người sửa (đặt sau bước 3) | — | vừa |
| 6 | **Train RF-DETR 1 lớp** trên nhãn chuẩn | model mới | thắng `p23` trên gold V4 + `_09`, giờ người giảm | README | vừa |
| — | **QĐ nguyên lý kiến trúc** (câu GPT G1 / G7 + 3 bước Andy T34) | QĐ | — | Andy duyệt | — |
**Không làm:** train thêm trên box tay cũ · ngưỡng chung Hydro + LineVue · Qwen tự làm GT · máy tự xoá box chưa đủ bằng chứng · dùng ảnh `_14` (kể cả Shadow) / `_09` làm mẫu · thêm xếp hạng bằng nhóm A (EXP-120).

## 7. Grok duyệt có điều kiện → QĐ 313 (Andy Tin #1605)
Grok (sha256 `49c20ad95adefae4…`, [bản lưu](ALN-CONS-070/grok_duyet_20261114.md)) đồng ý nguyên lý + cấu trúc; duyệt §6 theo bảng: 1a / 1b **duyệt** · 1c **duyệt thử nghiệm** · 2 / 4 duyệt hướng · 3 duyệt nghiên cứu · 5 duyệt có điều kiện · **6 chưa duyệt chạy** · 7 duyệt nguyên lý; 5 điều kiện P0 / P1; điều chỉnh: **EXP-121 chuẩn bị song song**. Andy duyệt có điều kiện + lưu vào kế hoạch → **QĐ 313** · [ALN-RPT-046 §4b](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md) · backlog ALN-318…322.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-14 | §7 Grok duyệt có điều kiện → QĐ 313, lộ trình vào RPT-046 §4b |
| **v1.0** | 2026-11-14 | Andy Tin #1604 "không chờ Grok, viết báo cáo tổng hợp và đánh giá đề xuất Claude": §0 tóm tắt + hình · §5 tự phản biện đề xuất Claude (E1–E7) · §6 kế hoạch 8 bước + QĐ nguyên lý chờ Andy |
| v0.2 | 2026-11-14 | GPT (Tin #1603) §3 + điểm chung §4 (2 model · 5 đối tượng hình học · đối chứng giả thuyết T34 · quét pixel có ngưỡng âm) |
| v0.1 | 2026-11-14 | Copilot (Tin #1601) — đối chiếu số liệu + giải pháp 7 bước; chờ GPT / Grok |
