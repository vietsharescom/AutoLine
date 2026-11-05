# ALN-CONS-048 — Phiếu yêu cầu tư vấn: mask SAM 3 cho vết trên cáp LineVue — có nên điền sẵn mask, mask để làm gì, đo thế nào (ALN-EXP-030 v0.3)
ID: ALN-CONS-048 | Version: v0.1 | Status: DRAFT | Date: 2026-11-04
Loại: PHIẾU YÊU CẦU
Liên quan: [ALN-EXP-030](../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) v0.3 DRAFT · ALN-168 · QĐ 119 · QĐ 133 · QĐ 134 · FID-000 N6 / N12 · FID-009 · FID-014 §3.14 · CONS-040 X8 · slide 1 James ô 4
Nguồn được hỏi: GPT · Copilot (đã tư vấn các vòng trước — CONS-043 / 044 / 046) — nguyên văn trả lời lưu ở `ALN-CONS-048/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 22 (04/11, giờ UTC−5): "box rồi thì chưa chắc có mask!. long scratch của linevue thin ngắn nhiều thì tô theo từng sợi hay box,
     hay phủ hết. rồi các chấm đen hay deposit hay rỗ bề mặt mà detect bỏ qua liệu có bị sam 3 tô màu? pre-fill mask tự động có hỗ trợ human
     tiết kiệm công không? EXP-030 v0.3 (mask SAM 3) viết tôi phân tích và đề xuất tốt nhất." → Claude trả lời phân tích trong chat
     → Andy: "viết tôi cons request phân tích rất sâu cho vấn đề này. …/ALN-EXP-030…/README.md".
     Phiếu tự đủ (CLAUDE.md: AI đã tư vấn → chỉ gửi tệp cần kiểm, tệp phải tự đủ). §1 = phần dán cho AI. §2 = ghi chú nội bộ, KHÔNG gửi. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine — theo yêu cầu Andy (chủ dự án): *"viết tôi cons request phân tích rất sâu cho vấn đề này"*.

### 1.1 Mục đích — chúng tôi muốn gì
Dự án tự gán nhãn lỗi dây cáp điện cao thế. **Mục tiêu duy nhất là giảm công người gán nhãn** (QĐ 119): máy điền sẵn box + lớp + (có thể) mask, người chỉ xác nhận / sửa / kiểm mẫu. **Thước đo = công người / ảnh** (% ảnh chấp nhận nguyên · thao tác / ảnh · phút / ảnh · lỗi lọt).

Thí nghiệm **ALN-EXP-030** định đo xem **SAM 3** (Meta, segmentation theo prompt) cho **mask vết lỗi** đủ tốt để máy điền sẵn hay không, theo từng lớp. Chủ dự án đặt 4 nghi ngờ nền tảng (§1.3) cho thấy kế hoạch hiện tại (§1.2d) có thể **đo sai thứ cần đo**. Chúng tôi cần bạn phân tích **sâu**, phản biện cả nghi ngờ của chủ dự án lẫn phân tích sơ bộ của Claude (§1.4), và đề xuất **thiết kế thí nghiệm tốt nhất** trước khi chạy. Chưa chạy gì; mọi phương án còn mở.

### 1.2 Hiện trạng
#### 1.2a Bối cảnh (tự đủ)
**Dữ liệu khách — LineVue.**
- Ảnh camera 1.920 × 1.080, cáp chạy **dọc** ảnh, quay theo **lượt quay** (video, 14–15 lượt). Không công khai.
- Cáp LineVue **sợi bản rộng**. Vết hay gặp: **long scratch** (vệt xước dài, mảnh, thường song song sợi, hay đứt đoạn, nhiều vệt sát nhau) · **crushed** (theo chuyên gia: sợi bị dập / ép dẹp / lõm cục bộ; nhãn LineVue hiện có phần lớn thực chất là lỗ nhỏ / vệt xước — đang chỉnh, QĐ 138) · **deposit** (bám bẩn / cặn) · **welded strand** (rất hiếm).
- Bề mặt có nhiều thứ **không phải lỗi** nhưng nhìn giống: bóng phản xạ, kết cấu sợi, khe giữa sợi, đường tối mảnh, bụi / chấm đen, rỗ nhẹ. Ở lô Stage 1 đầu tiên (L01, §1.3), người duyệt loại 10 / 69 box nháp, 8 trong đó vì *dirt* (bẩn).

**Chuẩn lớp — chuyên gia Hydro-Québec** (bài CableInspect-AD, NeurIPS 2024; bộ công khai 4.798 ảnh, 3 cáp, cáp chạy ngang): 7 lớp — broken · welded · bent strand · long scratch · crushed · spaced strand · deposit.
- **Nhãn chuyên gia chỉ có box (+ góc xoay), KHÔNG có mask nào**: đếm trực tiếp 3 tệp nhãn — 1.780 + 1.094 + 990 = **3.864 nhãn, trường `segmentation` rỗng ở cả 3.864**; 260 nhãn có góc xoay ≠ 0.
- Bài báo **không có luật chữ** về cách vẽ box (tự nhận *"bounding boxes lack precision"*).
- → **Không có chuẩn chuyên gia cho mask.** Mọi định nghĩa mask sẽ là quy ước do dự án tự đặt.

**Đề bài khách (3 slide của James, Kinectrics — người đề xuất mô hình, không bắt buộc công cụ).** Slide 1 "Cold start", luồng 6 ô:
1 Define class → 2 Build gold set (người gán nhãn một tập nhỏ, **không bao giờ train**) → 3 **VLM finds items** (box hoặc điểm) → **4 "SAM 3 makes masks: Box prompt → mask → OBB"** → 5 Good enough? (chấm nháp trên gold) → YES: "VLM + SAM 3 draft — In Stage 1, people check and adjust" / NO: người gán nhãn từ đầu trên CVAT.
- Lưu ý chữ ô 4: **box → mask → OBB**. Có thể đọc: mask là **bước trung gian để ra OBB** (box xoay ôm sát vết), không nhất thiết là nhãn giao. Khách chưa nói rõ đầu ra cuối cùng có cần mask pixel không. James nói luồng **linh động**, không bắt buộc công cụ.

**Quy trình đang có.** Stage 0 = nháp tự động (GPT zero-shot + RF-DETR, gộp "U2") → Stage 1 = người kiểm nháp trên **CVAT** (đã có hạ tầng: nạp nháp, nhật ký thao tác, bấm giờ active). Trường duyệt riêng `box_approved` / `mask_approved` (thiết kế CONS-040 X8). Câu mở D13.g: mask chạy **sau** khi người duyệt box (khác thứ tự slide James) — chủ dự án chưa chốt.

**Quy ước vẽ box (QĐ 133, áp từ lô nhãn mới, suy từ nhãn Hydro vì không có luật chữ):**
| # | Luật | Căn cứ |
|---|---|---|
| Q1 | Long scratch / crushed kéo dài: **1 box cho 1 vùng vết liền mạch**; đoạn cách nhau ≤ 1 bề rộng sợi → gộp 1 box | Hydro long scratch chỉ 2 % (khung, vết) có > 1 box |
| Q2 | **Chỉ xoay box khi vết xiên rõ** (box thẳng chứa > ~2 lần diện tích vết) | Hydro: 94 % long scratch lệch ≤ 5° (trung vị 1,4°); chủ dự án trước đây xoay 22–48 % box |
| Q3 | Không 2 box cho 1 vết cùng lớp | Hydro: 62 / 71 cặp lồng là cùng vết khác lớp |
| Q4 | Broken / welded nhiều phần rời → mỗi phần 1 box | |
| Q5 | crushed chỉ khi dập / ép dẹp / lõm rõ; lỗ nhỏ / vệt xước → long scratch | |
→ Theo Q1, **một box long scratch có thể chứa nhiều vệt mảnh rời** cách nhau ≤ 1 bề rộng sợi. Đây chính là chỗ "mask phải tô gì" trở nên mơ hồ.

#### 1.2b Số đã đo phía box (V0 — chạy thật, có tệp kết quả)
**Thước (đáp án) LineVue, đều do 1 người (chủ dự án, không chuyên) vẽ "mù":**
| Thước | Vết | Box xoay | Ghi chú |
|---|---|---|---|
| Gold E3 | 60: crushed 26 · long scratch 24 · deposit 7 · welded 3 | 19 | 20 ảnh; không bao giờ train; số lần đọc được ghi sổ (đã 6 lần, EXP-030 sẽ là lần 7 hoặc 8) |
| Q4 | 55: crushed 26 · long scratch 22 · deposit 7 | 12 | 30 ảnh; cùng lượt quay, khác cụm khung với E3; box vẽ dài hơn E3 (cạnh dài trung vị ~292 px vs ~145 px) |
Luật dự án (FID-000 N6): **lớp < 30 vết trên thước → không được bật tự động (L2)** cho lớp đó. E3 + Q4 gộp: crushed 52 · long scratch 46 (≥ 30) · deposit 14 · welded 3 (< 30).

**Nháp box tìm đúng chỗ nhưng sai hình (EXP-032 / EXP-034, lô Q4):**
| Nháp | R ghép tâm | R @ IoU 0,5 | R @ 0,5 vết dài / ngắn | Box "kéo sửa" (đúng chỗ, sai hình) nằm trên vết dài |
|---|---|---|---|---|
| U2 (GPT + RF-DETR gộp) | 0,82 | 0,17 | 0,13 / 0,27 | **82 %** (88 box) |
| RF-DETR Hydro 1 lớp | 0,82 (ngắn) | 0,27 | 0,23 / 0,38 | 78 % |
- Q4 có **40 / 55 vết dài** (tỉ lệ cạnh OBB > 4, trung vị 8,0).
- Máy hay vẽ **2–3 box ngắn hẹp nằm trong 1 vết dài** người vẽ; cả vết ngắn cũng lệch hình (R @ 0,5 chỉ 0,27 dù ghép tâm 0,84).
- → **Nút thắt hiện tại của công người là sửa hình box (kéo / xoay / gộp), không phải tìm vết.**

**Stage 1 lô L01 (10 ảnh, 69 box nháp, CVAT, bấm giờ active):** người gán lớp 58 / 69 box · sửa hình 16 · loại 10 (dirt 8) · thêm 3 · **19,7 phút active / 10 ảnh** (~2 phút / ảnh) — **chỉ box + lớp, chưa có mask**.

#### 1.2c Số mask cũ (dự án trước, trên Hydro — CHỈ HƯỚNG, chưa kiểm lại nguồn đáp án mask)
| Thử | Kết quả |
|---|---|
| Box chuyên gia → SAM 3 | mIoU **0,483** (gọi là "trần") |
| Box GPT → SAM 3 | 0,425 |
| Trần theo lớp | welded 0,70 … **long scratch 0,32–0,40** · spaced 0,28 |
| Prompt box vs prompt điểm | box 0,420 > điểm 0,271 |
| Điểm đơn (từ VLM) → SAM 3 | "tô cả sợi" |
| Mask từ RF-DETR seg | 0,35 (box cùng model 0,64) |
| GPT tự vẽ polygon | 0,346 |
| SAM 3 tô **dải cáp** LineVue (vật to) | IoU dự đoán 0,96–0,99, 30 / 30 đúng |
⚠️ Vì nhãn chuyên gia Hydro **không có mask**, "mIoU 0,483" ở trên phải được so với mask do dự án trước tự tạo — **chưa xác minh** đáp án mask đó do ai vẽ, theo quy ước nào. Đừng coi là số chuẩn.

#### 1.2d Kế hoạch hiện tại — ALN-EXP-030 v0.3 (DRAFT, chưa duyệt)
- **Đầu vào:** box thước E3 + Q4 (115 box, coi là "box tốt nhất") → SAM 3 local (prompt box).
- **2 kiểu prompt:** **P1** hộp thẳng bao box (baseline) · **P2** hộp + 3 điểm dương chia đều trục dài box / OBB. (P3 = P2 + 2 điểm âm ngoài cạnh dài — chỉ thêm nếu cần.) Quy tắc điểm cố định trước.
- **Đo:** chủ dự án xem lưới 230 ô (115 × 2), xáo thứ tự, ẩn kiểu prompt, chấm **Đ** dùng được / **S** sửa ít / **H** hỏng; máy đo `mat_vet` (mask phủ < 5 % box) · `to_ca_hop` (> 90 %) · `tran` (> 20 % mask ngoài box) · % mask trong OBB · mask từ box nháp so với mask từ box thước (IoU).
- **Luật (PROVISIONAL):** lớp ≥ 30 vết **và** Đ ≥ 70 % **và** `tran` ≤ 15 % → **giao mask** (máy điền, người kiểm) · 40–70 % → giao + cờ "kiểm kỹ mask" · < 40 % → **chỉ box**.
- **Không có mask đáp án do người vẽ** (đã để "tuỳ chọn, để sau"). Chi phí: 0 USD · GPU ~10 phút · chủ dự án ~25–30 phút.

### 1.3 Vấn đề — bốn nghi ngờ của chủ dự án (nguyên văn, rồi diễn giải)
> *"box rồi thì chưa chắc có mask!. long scratch của linevue thin ngắn nhiều thì tô theo từng sợi hay box, hay phủ hết. rồi các chấm đen hay deposit hay rỗ bề mặt mà detect bỏ qua liệu có bị sam 3 tô màu? pre-fill mask tự động có hỗ trợ human tiết kiệm công không?"*

| # | Nghi ngờ | Diễn giải |
|---|---|---|
| N1 | Có box chưa chắc có mask | Box tốt không bảo đảm SAM 3 tô đúng vết (trần cũ 0,48; long scratch 0,32–0,40) |
| N2 | Long scratch mảnh, ngắn, nhiều: tô từng vệt? cả sợi? cả box? | **Chưa có định nghĩa mask** → không có chuẩn để chấm Đ / S / H; mỗi lần chấm có thể ngầm theo một chuẩn khác |
| N3 | Chấm đen / deposit / rỗ mà detector bỏ qua có bị SAM 3 tô? | (a) **ngoài box**: prompt box chỉ tô trong box → vết bị bỏ sót vẫn bị bỏ sót; (b) **trong box**: SAM 3 có thể chọn **vật nổi nhất** (chấm đen đậm) thay vì vệt xước mờ — lỗi "tô nhầm vật" |
| N4 | Pre-fill mask có tiết kiệm công không? | Đ / S / H **không phải phút công**. Sửa mask hỏng có thể lâu hơn vẽ mới; nếu khách không cần mask, mọi giây xem mask là công thừa |
| N5 | *(chủ dự án, tin sau)* **"với dạng sợi mảnh dài như linevue thì mask cho loang màu thì sẽ giúp chính xác detect"** | Giả thuyết **mới, chưa đo**: với vết mảnh dài, box là đích học mơ hồ (lệch vài px là IoU tụt — §1.2b), còn **mask, kể cả tô loang (dải rộng hơn vết, không sát mép)**, cho tín hiệu đặc hơn → model tìm vết **chính xác hơn**. Đây là mục đích thứ 3 của mask (U3, §1.4) — mask **phục vụ detect**, không phải nhãn giao |

### 1.4 Hướng chúng tôi đề xuất — phân tích sơ bộ của Claude (hãy phản biện)
1. **Kế hoạch v0.3 trả lời câu "mask đẹp không", không trả lời câu "mask có giảm công không".** Thước đo dự án là công người / ảnh.
2. **Đầu ra cuối cùng chưa rõ** — cần chốt trước mọi đo:
   - (U1) mask chỉ là **bước trung gian ra OBB** (đọc theo chữ ô 4 slide James; nhãn chuyên gia Hydro cũng chỉ là box + góc) → người duyệt **không nhìn mask**, chỉ nhận OBB tốt hơn;
   - (U2) mask là **nhãn giao cho khách** (để đo diện tích / mức độ, train model segmentation sau) → cần quy ước mask + đo công vẽ / sửa mask;
   - (U3, ý chủ dự án N5) mask là **tín hiệu học để detect tốt hơn** — model học trên mask (hoặc dải loang quanh trục vết) thay vì / cùng với box, rồi suy ra box / OBB khi xuất. Claude (V3, chưa đo): hợp lý về nguyên lý — với vật mảnh, đích box mơ hồ, đích pixel / dải có dung sai là cách hay dùng cho vết nứt; **rủi ro** là dải loang lấn sang kết cấu sợi / khe sợi → model học bắn vào kết cấu → precision giảm (đang là điểm yếu: P @ 0,5 nháp chỉ 0,05–0,09 trên Q4). Mask loang tự sinh từ SAM 3 có thể mang sẵn lỗi "tô cả sợi". U3 cần **train** → là thí nghiệm riêng sau EXP-030, nhưng EXP-030 nên đo sẵn chất lượng mask cho U3 (độ phủ trục vết, độ lấn ngoài vết).
3. **U1 đo được ngay, 0 phút người:** có 31 box thước do người vẽ **xoay** (E3 19 + Q4 12) → so OBB suy từ mask SAM 3 với OBB người vẽ (IoU đa giác, lệch góc). Và đúng nút thắt §1.2b: cho **box nháp** (U2) qua SAM 3 → OBB → R @ IoU 0,5 với thước **có tăng không**, số box "kéo sửa" có giảm không. Nếu có → SAM 3 là **bộ tinh chỉnh box**, lợi trực tiếp.
4. **N2 — đề xuất quy ước mask (nếu U2):** chỉ tô **pixel vết nhìn thấy**; mỗi vệt rời là **một mảnh** (một đối tượng mask có thể nhiều mảnh, ứng với một box theo Q1); **không** tô cả sợi; **không** tô cả box; chấm đen / bụi trong box **không** tô. Hydro không có mẫu → quy ước của dự án, ghi rõ.
5. **N3:** thêm chỉ số **"tô nhầm vật"** (người đánh dấu) tách khỏi H. Proxy máy (chưa kiểm): mask tập trung ở vùng tối đặc, nhỏ, gần tròn trong box long scratch. Phần "detector bỏ qua" là **bài toán recall** → SAM 3 prompt chữ / concept có thể tìm vết bị bỏ sót, nhưng cũng tô cả bẩn / bóng → để đề xuất riêng, không gộp vào EXP-030.
6. **N4 — đo công thật (chỉ khi U2):** khoảng 10 vết, cùng người, đối trọng thứ tự (A/B): vẽ mask từ đầu vs sửa mask máy điền sẵn, bấm giờ active CVAT (hạ tầng đã có). CVAT có công cụ AI tương tác kiểu click (SAM) — có thể **rẻ hơn** điền sẵn mask (người click 1–2 điểm khi cần) — chưa kiểm bản CVAT local có bật được không.
7. **Đề xuất v0.4:** xem §1.5a. Pha 0 chốt U1 / U2 + quy ước mask → Pha 1 máy đo (box → mask → OBB, 0 phút người) → Pha 2 chỉ khi Pha 1 đạt: người chấm ~40 mask chọn đều theo lớp, có nhãn "tô nhầm vật" (~10 phút thay vì 25–30) → Pha 3 chỉ khi U2: đo thời gian vẽ vs sửa ~10 vết. Bỏ / để sau: P3 điểm âm · chấm mù 230 ô · prompt chữ tìm vết sót.

### 1.5 Kế hoạch thử nghiệm
#### 1.5a Đề xuất v0.4 (Claude — chưa duyệt; so với v0.3 ở §1.2d)
| Pha | Làm gì | Công người | Điều kiện chạy |
|---|---|---|---|
| **0** | Chủ dự án chốt: mask là (U1) trung gian ra OBB, (U2) nhãn giao hay (U3) tín hiệu học để detect; nếu U2 → chốt quy ước mask (§1.4 ý 4) | vài phút | — |
| **1** | Máy: SAM 3 (P1 / P2) trên 115 box thước → mask → OBB. Đo: OBB máy vs **31 box người vẽ xoay** (IoU đa giác, lệch góc) · box nháp U2 → SAM 3 → OBB: R @ IoU 0,5 với thước, số box "kéo sửa" · cờ máy: mất vết, tràn, nhiều mảnh · **cho U3:** độ phủ trục vết, độ lấn ngoài vết (px), tỉ lệ "tô cả sợi" | **0 phút** | luôn |
| **2** | Người chấm ~40 mask chọn đều theo lớp: Đ / S / H + nhãn riêng **"tô nhầm vật"** (chấm đen / deposit / bóng) | ~10 phút | Pha 1 đạt |
| **3** | Bấm giờ ~10 vết: vẽ mask từ đầu vs sửa mask điền sẵn (đối trọng thứ tự) | ~15 phút | chỉ khi U2 |
Bỏ / để sau: P3 điểm âm · chấm mù 230 ô · SAM 3 prompt chữ tìm vết bị bỏ sót (đề xuất riêng). **U3 (train trên mask)** = thí nghiệm riêng sau EXP-030, nếu Q14–Q15 ủng hộ.
#### 1.5b Ràng buộc (không đổi được trong thí nghiệm này)
- 0 USD API cho EXP-030 (SAM 3 chạy local, GPU RTX 2060 6 GB, ~4 GB VRAM).
- **Gold E3 không bao giờ train**; đọc một lượt, ghi sổ. Q4 là thước, không train.
- **Một người** vẽ thước và chấm mask (chủ dự án, không chuyên) — không có chuyên gia LineVue.
- Không có mask đáp án nào hiện có cho vết LineVue; vẽ mask tốn công người — mỗi phút người phải có lý do.
- Một bộ nhãn LineVue của dự án trước bị khoá, không được dùng (không liên quan mask).
- Luật N6: lớp < 30 vết trên thước → không bật tự động.

### 1.6 Câu hỏi
**A. Mục đích mask**
- **Q1.** Đọc chữ ô 4 ("Box prompt → mask → OBB") cùng việc nhãn chuyên gia chỉ có box + góc: bạn đánh giá mask trong bài toán này nên là (U1) trung gian ra OBB, (U2) nhãn giao, hay cả hai? Nêu lý do kỹ thuật và hệ quả cho thiết kế Stage 1. Nếu cần hỏi khách, nên hỏi **câu gì cụ thể** (một câu, đóng)?
- **Q2.** Với U1: "mask → OBB" (min-area rectangle của mask, hoặc PCA trục chính, hoặc fit trên mảnh lớn nhất) — cách nào ổn định nhất với vết **mảnh, đứt đoạn, nhiều mảnh**? Có rủi ro OBB từ mask **tệ hơn** box gốc (mask tô cả sợi → OBB phình) không, và nên có luật "giữ box gốc nếu …" thế nào?

**B. Định nghĩa mask (nếu U2)**
- **Q3.** Quy ước mask cho long scratch mảnh, nhiều vệt sát nhau trong 1 box (theo Q1 vẽ box): tô từng vệt / tô dải bao các vệt / tô cả box / tô cả sợi bị xước? Quy ước nào **nhất quán giữa người chấm**, **dùng được cho đo diện tích / mức độ**, và **SAM 3 có khả năng đạt**? Có tiền lệ trong bộ dữ liệu vết nứt / xước công khai (crack segmentation, surface defect) nên theo không?
- **Q4.** Với vết mảnh 2–10 px: mask IoU phạt rất nặng lệch 1–2 px. Chỉ số nào phù hợp hơn (boundary IoU, clDice / skeleton recall, tolerance-band IoU, độ phủ trục vết)? Nên chốt chỉ số chính nào cho long scratch, chỉ số nào cho crushed / deposit (vết dạng mảng)?

**C. Rủi ro SAM 3 trên bề mặt cáp**
- **Q5.** Prompt box trên vết mảnh mờ: khả năng SAM 3 chọn **vật nổi nhất** trong box (chấm đen, bóng phản xạ, khe sợi, cả sợi) thay vì vết? Cách giảm: P2 (điểm dương dọc trục), P3 (điểm âm ngoài cạnh dài), crop + phóng trước khi tô, chọn mask theo "đầu ra nhiều mask" của SAM (multimask) bằng luật hình học (dài, mảnh, dọc trục box)? Luật chọn mask có cần **chốt trước** để không chọn sau khi xem?
- **Q6.** "Tô nhầm vật" có đo bằng máy được không (không có mask đáp án)? Đề xuất proxy cụ thể + cách kiểm proxy đó trên một mẫu nhỏ người đánh dấu.
- **Q7.** Dùng SAM 3 **prompt chữ / concept** ("scratch", "crack", "dent") để tìm vết detector bỏ sót: đáng thử không, trên cáp nhiều kết cấu lặp? Nếu đáng: thiết kế đo recall thêm vs box rác thêm thế nào cho công bằng (đơn vị đếm, ghép với thước)? Nên tách thí nghiệm riêng không?

**D. Đo công người (cốt lõi)**
- **Q8.** Thiết kế đo "pre-fill mask có tiết kiệm công không" với **một người**, ~10–20 vết: đối trọng thứ tự (vẽ trước / sửa trước), khoảng cách thời gian để không nhớ vết, đơn vị đo (giây active / vết, số thao tác), cỡ mẫu tối thiểu để thấy chênh ≥ 30 %? Có cần ngưỡng **"mask điền sẵn tệ quá thì xoá vẽ mới"** và tính thời gian quyết định đó?
- **Q9.** So 3 cách làm mask trong Stage 1: (i) máy điền sẵn mask, người sửa; (ii) người dùng công cụ click tương tác (SAM trong CVAT) khi cần; (iii) không mask (chỉ box / OBB). Theo bạn cách nào tối ưu công người cho từng lớp (long scratch mảnh · crushed · deposit)? Có nên đo cả (ii)?
- **Q10.** Thứ tự trong Stage 1: mask chạy **trước** khi người duyệt box (slide James: nháp VLM + SAM 3 cùng lúc) hay **sau** (mask từ box đã duyệt, tránh tô theo box sai)? Ảnh hưởng đến công người và đến cách đo của EXP-030?

**E. Thiết kế thí nghiệm**
- **Q11.** Bản v0.3 (230 ô, Đ / S / H mù kiểu prompt) vs đề xuất v0.4 4 pha (§1.5a): bạn chọn gì, sửa gì? Luật 70 % / 40 % / `tran` 15 % có hợp lý cho quyết định "giao mask / + cờ / chỉ box" không, khi người chấm cũng là người vẽ box?
- **Q12.** Pha 1 (U1, 0 phút người): tiêu chí ghi trước để nói "SAM 3 làm OBB tốt hơn box gốc" — trên 31 box xoay người vẽ (IoU đa giác, lệch góc) và trên box nháp (R @ 0,5, số box "kéo sửa"). Đề xuất mức ngưỡng + cách tránh rò (box thước dùng làm prompt **và** làm đáp án cho chính nó)?
**F. Mask để detect tốt hơn (U3 — giả thuyết chủ dự án N5)**
- **Q14.** Với vết mảnh dài (tỉ lệ cạnh trung vị 8, rộng vài px), học trên **mask / dải loang** có giúp detect chính xác hơn học trên box không? Nêu bằng chứng (bài / bộ dữ liệu crack, scratch, thin-structure) và điều kiện nó **không** giúp. "Loang" bao nhiêu là vừa (dải cố định vài px quanh trục vết, phóng mask SAM 3, hay heatmap mềm)?
- **Q15.** Cách thử U3 rẻ nhất với dữ liệu hiện có (pilot 76 vết + L01 60 vết, không có mask người vẽ; mask phải tự sinh bằng SAM 3 từ box người): so model học box (RF-DETR detect, đang có) với model học mask (RF-DETR seg hoặc tương đương) trên **cùng** ảnh, chấm bằng box suy ra từ mask trên thước E3 / Q4 (R / P @ IoU 0,5, ghép tâm)? Cần kiểm gì để không lẫn hiệu ứng "mask SAM 3 sai" với "đích mask không giúp"?
- **Q16.** Nếu U3 đúng: EXP-030 phải đo thêm gì **ngay bây giờ** (để khỏi chạy lại) — vd độ phủ trục vết, độ lấn ngoài vết theo px, tỉ lệ mask "tô cả sợi" — để biết mask SAM 3 có đủ dùng làm đích học?
**G. Vùng thay vì từng vết (N6 — hình ảnh "nước đổ chỗ trũng" của chủ dự án)**
> *"thử tưởng tượng nhiều con rạch nhỏ suối nhỏ không thể detect được. thì dùng nước đổ, nơi nào trũng thì sẽ có vùng màu trũng"*
Diễn giải: nhiều vệt xước li ti, từng vệt quá nhỏ / mờ để detect riêng. Thay vì tìm từng vệt, "đổ nước" lên bề mặt — chỗ nào bất thường (trũng) thì đọng thành **một vùng màu** → máy khoanh **vùng hư** (bản đồ nhiệt), không khoanh từng vệt. Claude (V3): gần với (a) **bản đồ bất thường** kiểu anomaly detection không giám sát (học bề mặt cáp lành, tô vùng lệch — chính bài CableInspect-AD của Hydro là benchmark anomaly detection); (b) **watershed** (thuật toán tách vùng mô phỏng đúng việc "đổ nước"); (c) gộp hình thái học (dilate / close) các vệt gần nhau thành vùng — đã có tinh thần ở luật vẽ Q1 (gộp đoạn cách ≤ 1 bề rộng sợi). Rủi ro: bóng, khe sợi, bẩn cũng "trũng" → vùng giả.
Chủ dự án nói thêm: *"người làm NDT (non-destructive testing), inspection và image analysis hay nghĩ"* (như vậy). Claude: tương ứng NDT rõ nhất là **thẩm thấu chất chỉ thị (dye penetrant testing, PT)** — chất lỏng ngấm vào vết nứt li ti nhờ mao dẫn, lau bề mặt, chất hiện màu kéo ra thành **chỉ thị** to hơn vết thật nhiều lần; người kiểm đánh giá **chỉ thị** (vùng), không đo từng vết. Bản "số" của PT = tăng cường / khuếch đại vùng bất thường rồi khoanh vùng.
- **Q18.** Nhìn từ góc người làm NDT / inspection: (a) quy trình đánh giá chỉ thị của PT (ngưỡng kích thước chỉ thị, chỉ thị dạng đường vs dạng tròn, gộp chỉ thị gần nhau) có áp được thành **luật nhãn vùng** cho vết li ti trên cáp không? (b) tiêu chuẩn chấp nhận theo vùng / mật độ vết (thay vì từng vết) có phù hợp cách khách dùng nhãn (đánh giá mức hư cáp) không? Có tiêu chuẩn NDT nào nên tham chiếu cấu trúc (chỉ cấu trúc, không cần áp số)?
- **Q17.** Với vết li ti không detect được từng cái, hướng "vùng" (anomaly map / watershed / gộp hình thái) có khả thi trên cáp LineVue không? Nên thử cái nào trước, đầu vào gì (ảnh lành để học nền?), đo thế nào trên thước box hiện có (vùng ↔ box: độ phủ, ghép tâm)? Nhãn vùng như vậy có còn đúng chuẩn lớp chuyên gia (long scratch = 1 box / vùng liền mạch) không, và người duyệt sửa vùng có nhanh hơn sửa nhiều box nhỏ không?
- **Q13.** Có điều gì quan trọng chúng tôi **chưa hỏi** mà sẽ làm thí nghiệm này vô ích hoặc gây quyết định sai?

#### 1.6b Cách trả lời mong muốn
- Trả lời **từng Q1–Q18**, mỗi câu: **kết luận 1–2 câu trước**, rồi lý do; ghi rõ chỗ nào là kinh nghiệm chung / có nguồn (tên bài, bộ dữ liệu) / suy đoán.
- Phản biện thẳng §1.3 và §1.4 — chỗ nào sai, thiếu, thừa.
- Cuối cùng: **một thiết kế EXP-030 bạn khuyến nghị** (các pha, đầu vào, chỉ số chính, luật quyết ghi trước, công người dự kiến, cái gì bỏ), và **3 rủi ro lớn nhất** kèm cách giảm.
- Không cần viết code.

## 2. Ghi chú nội bộ (KHÔNG gửi AI)
| Số trong phiếu | Nguồn (mức bằng chứng) |
|---|---|
| Hydro 3.864 nhãn, `segmentation` rỗng cả 3.864, 260 có góc ≠ 0 | đếm `data/raw/cableinspect_ad/cable_{1,2,3}.json` phiên 22 (V0) |
| Slide 1 ô 4 "Box prompt → mask → OBB" | `docs/records/source/20261009_james_slides/1.jpg` (V0) |
| QĐ 133 Q1–Q5 + số Hydro 2 % / 94 % / 62 / 71 | [FID-014 §3.14](../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) · EXP-034 §4.4 (V0) |
| R tâm 0,82 · R @ 0,5 0,17 · 40 / 55 vết dài · 82 % / 78 % kéo sửa · R @ 0,5 dài / ngắn | [EXP-034](../../../experiments/ALN-EXP-034_20261104_VET_DAI_Q4/README.md) §4.1 (V0) |
| Q4 cạnh dài trung vị 292 vs E3 145 px | EXP-030 README §9.3 trích EXP-032 (V1 — trích lại, chưa đo lại phiên này) |
| L01: 58 gán lớp · 16 sửa hình · 10 loại (dirt 8) · 3 thêm · 19,7 phút | ALN-RPT-020 / SES-20261104-21 tin 14 (V1) |
| Số mask LVL (0,483 · 0,425 · 0,32–0,40 · 0,420 / 0,271 · 0,35 · 0,346) | EXP-030 README §2 (V1 — số dự án trước trên Hydro; **đáp án mask của LVL chưa xác minh**, vì Hydro không có mask) |
| 19 / 12 box xoay E3 / Q4 | EXP-030 README §3 (V1) |
| CVAT có công cụ AI tương tác (SAM) | kiến thức chung (V3) — **chưa kiểm** bản CVAT local |
Gửi: GPT + Copilot (đã có ngữ cảnh dự án qua CONS-043 / 044 / 046 → không kèm REF-013; phiếu tự đủ). Trả lời → chép nguyên văn `ALN-CONS-048/<nguon>_<ngay>.md` → Claude tổng hợp ALN-CONS-049 (REPORT) → Andy quyết → EXP-030 v0.4.

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-04 | Andy phiên 22: "viết tôi cons request phân tích rất sâu cho vấn đề này" — phiếu tự đủ: bối cảnh · số box (EXP-034) · số mask cũ (cảnh báo nguồn) · kế hoạch v0.3 · 4 nghi ngờ Andy · phân tích Claude (U1 / U2, 4 pha) · 13 câu hỏi. Cùng phiên: thêm **N5 / U3** (Andy: "với dạng sợi mảnh dài như linevue thì mask cho loang màu thì sẽ giúp chính xác detect") + Q14–Q16 · thêm **N6** ("nước đổ chỗ trũng" — vùng thay vì từng vết) + Q17 · góc nhìn NDT (dye penetrant) + Q18 |
