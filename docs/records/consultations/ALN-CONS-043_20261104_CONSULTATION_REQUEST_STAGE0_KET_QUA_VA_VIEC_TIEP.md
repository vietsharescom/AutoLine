# ALN-CONS-043 — Phiếu yêu cầu tư vấn: kết quả pipeline Stage 0 đến 04/11 (EXP-019 … 027) · Claude chạy thế nào · việc tiếp (gọi tên lớp · mask SAM 3 · đưa nháp cho người sửa)
ID: ALN-CONS-043 | Version: v0.1 | Status: DRAFT | Date: 2026-11-04
Loại: PHIẾU YÊU CẦU
Liên quan: [ALN-EXP-027](../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) v1.1 DONE · [EXP-029](../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) v0.2 DRAFT · [EXP-030](../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) v0.1 DRAFT · [EXP-028](../../../experiments/ALN-EXP-028_20261103_TO_NEN_DAI_CAP_LV/README.md) HOÃN · kế hoạch [§00e](../Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) · CONS-040 (bộ FINAL QĐ 93) · CONS-042 (tổng hợp tư vấn E1)
Nguồn được hỏi: GPT (Andy gửi) — nguyên văn lưu `ALN-CONS-043/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 19 (04/11): "viết cho tôi cons request và cập nhật tình huống kết quả thử nghiệm pipeline đến nay. gpt hỏi claude chạy thế nào chi tiết sao để tư vấn".
     §1 TỰ ĐỦ — AI đã tư vấn CONS-039 / 040 / 041 chỉ cần tệp này; AI mới gửi kèm docs/records/references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md.
     Không đính ảnh khách. Không trích số nhãn LineVue v1.5 của dự án trước (QĐ 92). Số V0 = Claude đọc / tính từ tệp kết quả ngày 2026-11-03 / 04. Đề xuất của Claude ghi rõ là đề xuất. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI)
Ai soạn: Claude AutoLine (trưởng kỹ thuật), theo yêu cầu Andy (chủ dự án). Dự án **thử nghiệm**; GPT qua API được dùng trên mọi bộ dữ liệu.

### 1.1 Mục đích
AutoLine = pipeline **tự gán nhãn lỗi trên ảnh dây cáp điện** cho khách (LineVue / Kinectrics): máy đề xuất box (+ mask) → người sửa → khi đủ nhãn, train detector của khách. **Mục đích cuối: giảm công và chi phí người gán nhãn** (QĐ 107). Lưu đồ do khách (James, Kinectrics) đề xuất — **linh hoạt**, không bắt buộc model nào:
- **Slide A — Stage 0 (cold start, 0 nhãn khách):** 1 Define class → 2 Build gold set (người vẽ, không bao giờ train) → 3 VLM tìm vết → 4 SAM 3 box → mask → OBB → 5 **Good enough?** (chấm nháp trên gold) → YES: Stage 1 người sửa nháp · NO: người vẽ từ đầu.
- **Slide B — Stage 1:** lô ảnh → VLM + SAM 3 nháp → người sửa CVAT → đủ nhãn? · **Stage 2:** train detector → model nháp → người sửa → retrain, giữ khi tốt hơn trên gold.

Nhờ bạn: **(1) rà cách Claude đã chạy và kết luận đến nay** (chỗ đo sai, thiên lệch, kết luận quá tay) và **(2) góp ý thứ tự + thiết kế các việc tiếp** (§1.6).

### 1.2 Hiện trạng
#### 1.2a Dữ liệu (mã · số lượng · vai trò)
| Bộ | Số lượng | Vai trò |
|---|---|---|
| **ALN-DS-002 Hydro-Québec CableInspect-AD** (công khai, CC BY-NC-SA, nhãn chuyên gia 7 lớp + mức) | 4.798 khung · 3.864 box · 193 vết vật lý · 114 cụm | **không** qua vòng gán nhãn; chỉ: chuẩn lớp (ẩn sau model) · gold nghiên cứu 5-fold · **trọng số khởi tạo** RF-DETR |
| **ALN-DS-003 LineVue** (khách, chỉ ảnh — nhãn cũ của dự án trước bị khoá, không dùng) | 2.241 ảnh 1.920 × 1.080, cáp chạy dọc ảnh, ~15–18 lượt quay | dữ liệu đi qua pipeline |
| ↳ niêm phong `_09` / `_14` | 194 + 226 ảnh | nghiệm thu cuối / bàn giao — chưa mở |
| ↳ **Pilot T11** (Andy vẽ mù theo luật 7 lớp Hydro) | 25 ảnh / 82 box + 8 `bat_dinh` (crushed 33 · long scratch 39 · deposit 9 · welded 1) | thước E1 → sau đó kiểm chéo 5-fold → **train** (23 ảnh, bỏ 2 ảnh cùng cụm khung với gold) |
| ↳ **Gold E3** (Andy vẽ mù, không đề xuất máy, **không bao giờ train**) | 20 ảnh / **60 vết** (crushed 26 · long scratch 24 · deposit 7 · welded 3) + 20 `bat_dinh` · 14 lượt quay · 1 ảnh sạch thật | thước cổng ô 5 |
| ↳ **E2** (Andy vẽ tay) | 10 ảnh / 27 box | giờ vẽ tay (~20 phút / 10 ảnh; nhật ký CVAT 20,3 phút) · train nhánh phụ |
| ↳ kho chưa xem | 1.544 ảnh (E2 / E3 lấy từ đây) | lô Stage 1 |
**Người vẽ:** Andy (chủ dự án) — **không phải chuyên gia**, một người, vẽ cả pilot lẫn gold (trí nhớ người không chặn được bằng code).
**Chống rò (code):** guard đọc danh sách gold + gom **cụm khung** toàn kho (ảnh cách ≤ 30 khung cùng lượt quay = một cụm) và chặn mọi `.train(` nếu tập train chạm cụm gold. Gold E3 cùng 14 lượt quay với pilot nhưng **khác cụm khung** → giới hạn ghi trong mọi báo cáo: **không phải "độc lập theo video"**.

#### 1.2b Claude đã chạy thế nào (chi tiết)
**Chung:** mỗi thí nghiệm = README (kế hoạch + mức ghi trước) → Andy duyệt → chạy qua `run_exp.py` (từ chối README chưa APPROVED; ghi RUN_INFO: git, sha cấu hình, lệnh, log) → báo cáo + sổ cái. GPU: 1 card 6 GB.

**(a) Dải cáp (tiền xử lý mọi model, LineVue):** Qwen3-VL 2B (local, fp16) hỏi box "the cable" → SAM 3 tracker (box prompt) → mask sợi cáp → **khung chữ nhật bao mask + lề 16 px** cắt trên ảnh gốc (không tô nền). 30 / 30 ảnh E3 + E2 đạt (SAM 3 iou dự đoán 0,958–0,995). Phần cáp chiếm **73–92 %** khung cắt (cáp nhỏ ~165 px: 73–75 %) — phần còn lại đất / cỏ / khung đỡ.

**(b) GPT tìm vết (E1 · ALN-EXP-019):** GPT-6.1 Sol (API, `image_detail: high`, JSON schema strict, không có điểm tin cậy), gửi **dải cáp ×1** (×2 đã thử, kém hơn), prompt **không tên lớp** (nguyên văn v2.3 ở Phụ lục A), toạ độ 0–1000 → quy về pixel ảnh gốc.

**(c) RF-DETR ô dải (EXP-021 … 027):** RF-DETR Small; dải cáp cắt thành **ô vuông 512 px chồng 10 %** ở độ phân giải gốc; box giữ khi ≥ 50 % nằm trong ô; 15 epoch · batch 2 × tích luỹ 8 · lr 1e-4 · **checkpoint cuối** (không chọn trên valid); 4 lớp (crushed / deposit / long scratch / welded) — chấm **bỏ lớp**. Khởi tạo: COCO · **Hydro 7 lớp** (checkpoint dự án trước, train toàn Hydro) · **Hydro 1 lớp** (checkpoint một dự án khác của nhóm, train Hydro không lớp). Dự đoán: từng ô → dồn về ảnh → NMS 0,5.
**Cách lấy nháp (điểm làm việc):** cổng ảnh (điểm box cao nhất < 0,3 → ảnh coi là sạch, bỏ hết box) · gộp box lồng IoMin ≥ 0,5 · tối đa 10 box / ảnh. **Chọn trên pilot** (lưới cổng × ngưỡng × top K, dự đoán kiểm chéo EXP-026) — không đọc gold; kết quả: mặc định là tốt nhất.
**Gộp U2 (GPT + RF-DETR):** hợp hai tập box; bỏ box lồng / trùng IoMin ≥ 0,5; **box GPT được ưu tiên** (giữ GPT khi trùng).

**(d) Thước chấm (khâu A, bỏ lớp):** ghép **tâm 1–1** (tâm box máy nằm trong box gold, Hungarian) = số chính "R ghép tâm"; phụ: **IoU 0,3 / 0,5** ghép 1–1; `bat_dinh` = vùng bỏ qua (box máy rơi vào không tính sai); box gold xoay → dùng hộp thẳng bao ngoài (+ thước phụ dùng `obb`); KTC 95 % bootstrap **theo lượt quay** (2.000 lần). P = box khớp / box máy.

#### 1.2c Kết quả đến nay (V0 trừ khi ghi khác; không đính ảnh khách — mô tả hình bằng chữ)
**Khám phá trên pilot (đã thành dữ liệu train — chỉ so tương đối):**
| EXP | Thử | Kết quả |
|---|---|---|
| 019 (E1) | GPT zero-shot trên 25 ảnh pilot · Hydro 258 khung chẩn đoán | LineVue prompt v2.2: P 0,42 · **R 0,10** · v2.3: R 0,26 · prompt mở: R 0,15 → 3 prompt = 3 điểm trên một đường đánh đổi P ↔ R; vết < 20 px 0 / 18 · Hydro: P 0,42 · R 0,30 · spaced strand 7 / 122 → **GPT = nháp một phần (vết to, rõ)**; dừng sửa prompt |
| 020 | RF-DETR Hydro 7 lớp **dùng thẳng** (không train LineVue) | **không tín hiệu**: P 0,05 · R 0,01 (box cả dải, gọi deposit / spaced) |
| 021 | RF-DETR ô dải, khởi tạo COCO, học pilot (5-fold theo video, fold 1–3) | R @ 0,3 **0,33** ≈ GPT v2.3; P 0,10 → 0,18 nhờ cách lấy nháp |
| 022 / 026 | khởi tạo Hydro 7 / Hydro 1 thay COCO (026: 3 seed × 5 fold, dừng 30 / 36 lượt vì đầy ổ) | R @ 0,3 TB 3 seed: COCO **0,44** · Hydro 7 **0,53** · Hydro 1 **0,56** — Hydro > COCO mọi seed; 1 lớp ≈ 7 lớp |
| 023 | gộp GPT + RF-DETR | R 0,34 → 0,51 · R tâm 0,84 · P 0,15 — bổ trợ khi RF-DETR yếu |
| 024 | cổng ảnh RF-DETR áp lên box GPT | xoá box GPT trên ảnh sạch nhưng mất ~1 vết → đánh đổi |
| 025 | ô phóng ×2 cho vết nhỏ | vết < 20 px +1 / 9, P giảm, train ×3 → giữ ×1 |

**Cổng ô 5 trên gold E3 (EXP-027, README duyệt trước, chấm 1 lượt chính thức):** train 23 ảnh pilot (± 10 ảnh E2), 3 seed; GPT 1 lượt (0,16 USD).
| Nguồn nháp | R ghép tâm (TB 3 seed [min–max]) | KTC dưới R tâm | R @ 0,3 | R @ 0,5 | P @ 0,3 | box / ảnh | box trên 4 ảnh không có vết lớp |
|---|---|---|---|---|---|---|---|
| RF-DETR COCO | 0,433 [0,40–0,48] | 0,250 | 0,261 | 0,144 | 0,162 | 5,1 | 13,0 |
| RF-DETR Hydro 7 | 0,567 [0,50–0,65] | 0,376 | 0,400 | 0,250 | 0,189 | 6,8 | 26,7 |
| RF-DETR Hydro 1 | 0,567 [0,52–0,63] | 0,355 | 0,422 | 0,283 | 0,226 | 6,0 | 23,3 |
| GPT v2.3 | 0,550 | 0,466 | 0,367 | 0,283 | **0,328** | 3,7 | 14,0 |
| **Gộp U2 (GPT + Hydro 1)** | **0,722 [0,72–0,73]** | **0,615** | **0,517** | **0,378** | 0,237 | 7,1 | 29,7 |
| *phụ:* Hydro 1 + 10 ảnh E2 | 0,628 [0,47–0,75] | 0,428 | 0,472 | 0,311 | 0,258 | 6,0 | 13,3 |
**Luật ghi trước:** YES nếu R tâm ≥ 0,70 **và** R @ 0,3 ≥ 0,40 **và** KTC dưới R tâm ≥ 0,55; NO nếu R tâm < 0,55 hoặc R @ 0,3 < 0,30. → **YES (sát ngưỡng)**, chỉ bản gộp đạt. Theo lớp (gộp, seed 0, R tâm): crushed 17 / 26 · long scratch 20 / 24 · deposit 3 / 7 · welded 3 / 3; vết < 20 px 13 / 19.
**Nhìn ảnh (6 ảnh):** ảnh sạch thật: GPT 5 box sai, RF-DETR 0 (cổng ảnh) → gộp **kế thừa nguyên box sai của GPT** · vệt đen to: GPT 1 box đúng, RF-DETR thêm ~8 box nhỏ sai · vết xiên dài (welded / xước chéo): box thẳng không ôm → R @ 0,5 thấp.
**Sự cố:** lượt chấm 1 lỗi (YAML đọc khoá `yes` / `no` thành boolean) sau khi đã đọc gold; ngưỡng không đổi, ghi sổ đọc gold (2 dòng).

**Gọi tên lớp (khâu B) — chưa đo trên gold:**
| Thử | Kết quả |
|---|---|
| EXP-017 (Hydro, 236 đơn vị vết) | GPT **M1** chọn thẳng trong 7 lớp (có thẻ định nghĩa) top-1 macro **0,579** · **M2** trích 12 thuộc tính → luật **0,252 → FAIL**, bỏ |
| T11 (LineVue pilot, box Andy) | GPT M1 đúng **44 / 82 (54 %)**: long scratch 38 / 39 · deposit 5 / 9 · **crushed 0 / 33** (25 → long scratch) |
| Dự án trước (Hydro + LineVue) | GPT **tự đặt tên tự do** hợp lý ("surface abrasion", "gouge", "strand damage") nhưng **không quy cố định về 7 lớp** (cùng từ cho ảnh lỗi và ảnh tốt; "gouge" rơi vào cả crushed lẫn long scratch); hỏi từng lớp → "đồng ý giả" (F1 0,69 → 0,20) |

**Mask (ô 4) — chưa đo trên LineVue** (không có thước mask; Andy vẽ box). Dự án trước trên Hydro: box chuyên gia → SAM 3 mIoU **0,483** (trần) · box GPT → **0,425** · trần theo lớp welded 0,70 … long scratch 0,32–0,40 · spaced 0,28 · box 0,42 > điểm 0,27 · điểm → SAM 3 tô cả sợi.

**Giờ người:** Andy quyết (04/11, chờ ghi QĐ): **đo giờ chi tiết để Kinectrics đo khi chạy thực tế**; AutoLine không làm cổng giờ (F26) nữa. Nhật ký CVAT (`send:working_time`, `change:frame`) cho giờ theo ảnh: E2 20,3 phút / 10 ảnh vẽ tay · E3 ~41 phút / 20 ảnh.

### 1.3 Vấn đề — cần tư vấn
1. Cổng ô 5 ra **YES sát ngưỡng** chỉ nhờ gộp hai nguồn, với P thấp (0,24) và gold nhỏ (20 ảnh) — chúng tôi không chắc kết luận này đủ chắc để sang Stage 1 / báo khách.
2. **Gọi tên lớp** (khâu B) chưa có nguồn nào đạt trên LineVue; crushed hỏng hẳn với GPT. Chưa rõ nên đo gì, bằng nguồn nào, trước khi Stage 2 có nhãn khách.
3. **Mask SAM 3** trên vết LineVue mảnh / xiên chưa đo, không có thước mask.
4. **Giờ người** chuyển cho Kinectrics đo thực tế — AutoLine phải giao công cụ / nhật ký gì để số đo đó tin được.
**Ngoài phạm vi:** đổi bộ 7 lớp Hydro · train detector mới quy mô lớn · mở 2 lượt quay niêm phong.

### 1.4 Hướng chúng tôi đề xuất
- **A (Claude nghiêng về):** chấp nhận YES có điều kiện → Stage 1 dùng **nháp gộp GPT + RF-DETR Hydro 1**; song song đo gọi tên (EXP-029) và mask (EXP-030) — rẻ (~1 USD, < 1 giờ GPU) — rồi làm công cụ đẩy nháp vào CVAT (ALN-133) để Kinectrics dùng / đo giờ. Lý do: không nguồn đơn nào đạt; gộp ổn định qua 3 seed; mục đích cuối đo bằng giờ người, mà giờ chỉ đo được khi nháp đã vào CVAT.
- **B:** chưa sang Stage 1 — mở rộng gold (+30–40 ảnh) và sửa P (luật gộp / cổng ảnh) trước, rồi chấm lại.
- **C:** bỏ gợi ý lớp ở Stage 0 / 1 (người tự chọn lớp), chỉ giao box (+ mask nếu EXP-030 đạt); gọi tên để detector học ở Stage 2.
Chỗ cần chi tiết hơn: luật gộp tăng P · prompt SAM 3 cho vết xiên · nhánh gọi tên nào đáng giữ.

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn
(Đề xuất Claude — chưa chạy; mỗi việc có README riêng, Andy duyệt trước khi chạy. Dữ liệu: 60 vết gold E3 / 80 vết pilot; đơn vị đếm: vết; chia: không train trên gold, mẫu kNN / bảng từ chỉ từ pilot trừ ảnh cùng cụm gold; test rò: guard cụm khung trước mọi train.)
| Mã | Việc | Trạng thái |
|---|---|---|
| EXP-029 | **Gọi tên lớp trên 60 vết gold:** (G) GPT M1 trên crop box gold · (G2) GPT tên tự do → bảng từ dựng **chỉ trên 80 vết pilot** · (R) RF-DETR 4 lớp (12 model EXP-027) trên vết máy tìm · (R7k) Hydro 7 **giữ đầu 7 lớp** train tiếp pilot × 3 seed · (K) DINOv2-small k-NN (k = 5) với 80 vết pilot. Luật: DÙNG ĐƯỢC nếu macro ≥ 0,60 và crushed ≥ 0,50; CHƯA nếu macro < 0,40 hoặc crushed < 0,25 | README DRAFT |
| EXP-030 | **Kiểm nhanh mask SAM 3:** 60 box gold → mask + OBB → lưới ảnh, Andy chấm Đ / S / H theo lớp (≥ 70 % Đ → giao mask · 40–70 % → giao + cờ · < 40 % → chỉ giao box) + mask từ box nháp U2 vs từ box gold (mask IoU) | README DRAFT (code xong) |
| ALN-133 | công cụ **đẩy nháp vào CVAT** (box + mask + lớp gợi ý, đánh dấu nguồn) + đếm thao tác người (giữ / xoá / sửa / thêm / đổi lớp) | chưa làm — cần cho Stage 1 và để Kinectrics đo giờ |
| EXP-028 | tô nền dải cáp màu tương phản cao (chọn màu bằng ΔE2000, giữ dải sát mép mask) | **hoãn** (Andy) |
| ALN-164 | gold đợt 2 (+30–40 ảnh → 50–60) để chọn kiến trúc dài hạn | giai đoạn cải tiến |

### 1.6 Câu hỏi + khuôn trả lời
Trả lời **từng câu**: **Quan điểm** (đồng ý / không / sửa) · **Lý do** · **Nguồn** (có link nếu có) · **Độ tin cậy** (cao / vừa / thấp) · **Thay đổi cụ thể** (số, luật, bước) · **Ưu tiên** (P0 phải sửa trước khi đi tiếp / P1 nên / P2 có thể). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể sai.
- **Q1 — Cổng ô 5 YES có đứng được không?** R ghép tâm (tâm box máy trong box gold) là thước rộng; P 0,24 (~3 / 4 box nháp sai), 20 ảnh / 60 vết, cùng lượt quay với pilot, người vẽ không chuyên. Nên (a) chấp nhận YES và sang Stage 1, (b) chấp nhận có điều kiện (điều kiện gì), hay (c) cần thêm bằng chứng trước (cái gì, tối thiểu bao nhiêu)?
- **Q2 — Tăng P của nháp gộp mà không mất R:** gộp U2 kế thừa box sai của GPT trên ảnh sạch; RF-DETR thêm box nhỏ sai quanh vết thật. Cách nào đáng thử nhất (luật gộp khác, cổng ảnh hai nguồn, ngưỡng theo cỡ box, xác minh box bằng model thứ ba, …)? Chọn cấu hình trên tập nào để không chạm gold?
- **Q3 — Thiết kế EXP-029 (gọi tên lớp):** 5 nhánh có hợp lý? k-NN với 80 vết mẫu (4 lớp) có đáng tin? Nên thêm / bỏ nhánh nào (GPT có ảnh mẫu trong prompt, CLIP, Grounding DINO / open-vocabulary detector, …)? Có nên chấp nhận "crushed ↔ long scratch" là ranh giới khó và gộp thành lớp cha khi gợi ý?
- **Q4 — Thiết kế EXP-030 (mask SAM 3):** vết LineVue mảnh và **xiên** (32 % box gold là box xoay) — prompt bằng hộp thẳng bao ngoài có làm mask tràn sợi bên cạnh? Prompt tốt hơn (nhiều box nhỏ dọc trục `obb`, box + điểm dương / âm, …)? Đánh giá bằng mắt Đ / S / H của người không chuyên có đủ để quyết "giao mask hay chỉ box"?
- **Q5 — Bỏ cổng giờ người khỏi AutoLine (để Kinectrics đo):** hợp lý không? AutoLine nên giao gì để Kinectrics đo được giờ tin cậy (nhật ký CVAT `working_time` theo ảnh, nguồn nháp gắn mỗi box, bộ đếm thao tác, thiết kế so vẽ tay / sửa nháp xen kẽ, …)?
- **Q6 — Thứ tự việc tiếp:** EXP-029 · EXP-030 · ALN-133 · gold đợt 2 · tô nền — thứ tự nào giúp nhanh nhất tới "pipeline một người dùng chạy được cho khách"?
- **Q0 — Chọn A / B / C ở §1.4** (hoặc phương án khác)?
- **Q7 — Cờ đỏ phương pháp (chỉ ra chỗ chúng tôi có thể sai):** bạn thấy rủi ro gì trong cách chạy §1.3 (gold đọc 2 lần, điểm làm việc / luật gộp chọn trên pilot đã train, người vẽ = người duyệt, cụm khung thay vì video, KTC theo 14 lượt quay, checkpoint cuối không chọn valid, …)? Cái nào phải sửa trước khi báo khách?

## Phụ lục A — prompt GPT v2.3 (nguyên văn, sha `cd98bbdb…`)
```
This image is a strip cut along an overhead power-line conductor. The conductor may be built
from round strands or from wide, flat strands, and strand size differs between cables.
Only consider the conductor itself. Ignore everything else, even where it appears inside the
strip: the ground, soil, concrete, grass, trees or forest below, the metal support frame and
the bars or rollers crossing the conductor, brackets, clamps, bolts and any other wires.
Every box must lie on the conductor.
Scan the conductor systematically from one end of the strip to the other.
Report every area of clear physical damage to the conductor, including:
- scratches or abrasion marks running along a strand, even when they are narrow;
- strands that are dented, flattened or crushed;
- strands that are broken, separated, bent or fused;
- larger foreign material built up on the surface.
Do not report: tiny isolated pits or dots, rows of small dots, very short tiny scratch marks,
dark lines or black marks that are only discoloration with no visible damage to the metal,
mold spots, stains, dirt, discoloration, shadows, reflections, or the normal texture and gaps
between strands.
Do not name or classify the damage, and do not skip a candidate because its type is unclear.
Use one bounding box for one continuous, visually connected damage area; for a long continuous
scratch or strand defect, use one box covering its full visible extent. Use separate boxes
only for visually separate damage areas with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no damage, return an empty list.
```

## Phụ lục B — cấu hình khoá EXP-027 (trích)
```
gold: 20 ảnh / 60 box / 20 bat_dinh (sha 86e6344f…) · loai_khoi_train: [P17, P19] (cùng cụm khung gold)
nhanh: hydro1 {p23, p23e2} · hydro7 {p23} · coco {p23} · seeds [0, 1, 2] · đầu phân lớp mới 4 lớp mọi nhánh
RF-DETR: Small · ô 512 chồng 0,10 · box giữ ≥ 0,5 trong ô · 15 epoch · batch 2 × 8 · lr 1e-4 · checkpoint cuối · predict min_score 0,01 · NMS 0,5
điểm làm việc (chọn trên dự đoán kiểm chéo pilot EXP-026 seed 0–1): cổng 0,3 · không ngưỡng box · top 10 · IoMin 0,5  (pilot: R tâm 0,746 · P 0,248)
gộp U2: G ∪ R, bỏ IoMin ≥ 0,5, GPT ưu tiên
cổng: YES r_tam ≥ 0,70 · r03 ≥ 0,40 · KTC dưới r_tam ≥ 0,55 | NO r_tam < 0,55 hoặc r03 < 0,30 · bootstrap 2.000 theo lượt quay
```

## 2. Đã gửi cho ai · trả lời ở đâu
| Ngày | AI | Kèm | Trả lời (nguyên văn) |
|---|---|---|---|
| 2026-11-04 | Copilot (Andy gửi) | tệp này | [ALN-CONS-043/copilot_20261104.md](ALN-CONS-043/copilot_20261104.md) → tổng hợp [ALN-CONS-044](ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v0.1 |
| — | GPT (Andy gửi) | tệp này (AI mới: + ALN-REF-013) | `ALN-CONS-043/gpt_YYYYMMDD.md` |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-04 | Tạo (Andy phiên 19) — tự đủ: dữ liệu · cách chạy chi tiết · kết quả EXP-019 … 027 · gọi tên / mask / giờ · việc tiếp · 7 câu hỏi · phụ lục prompt + cấu hình |
