# ALN-CONS-050 — Phiếu yêu cầu tư vấn: DINOv2 trích đặc trưng trên nhãn người (702 box GPT) để tách lớp lỗi cáp — thiết kế thí nghiệm ALN-EXP-043 có đúng không, cần chi tiết gì
ID: ALN-CONS-050 | Version: v0.2 | Status: DRAFT | Date: 2026-11-07
Loại: PHIẾU YÊU CẦU
Liên quan: [ALN-EXP-043](../../../experiments/ALN-EXP-043_20261107_DINOV2_TREN_NHAN_ANDY/README.md) v0.1 DRAFT · ALN-200 · ALN-195 (B1) · [ALN-RPT-029](../reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) · [ALN-RPT-030](../reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/README.md) · [ALN-RPT-031](../reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/README.md) · [ALN-EXP-042](../../../experiments/ALN-EXP-042_20261106_LOC_NHAN_GPT_NGHI_LAN/README.md) · CA-035 · QĐ 119 · QĐ 109
Nguồn được hỏi: GPT · Copilot (đã tư vấn các vòng trước) — nguyên văn trả lời lưu ở `ALN-CONS-050/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 27 (07/11, giờ UTC−5), sau khi đọc EXP-043 v0.1 DRAFT: "VIẾT CONSUT REQUEST, CÓ GHI BỐI CẢNH VÌ SAO PHẢI LÀM VẬY. VÀ ĐỀ XUẤT CẦN CHI TIẾT GÌ".
     Phiếu tự đủ (CLAUDE.md: AI đã tư vấn → chỉ gửi tệp cần kiểm, tệp phải tự đủ). §1 = phần dán cho AI. §2 = ghi chú nội bộ, KHÔNG gửi. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine, theo yêu cầu của Andy (chủ dự án): *"viết consult request, có ghi bối cảnh vì sao phải làm vậy, và đề xuất cần chi tiết gì"*.

### 1.1 Mục đích: chúng tôi muốn gì
Dự án tự gán nhãn lỗi dây cáp điện cao thế. **Mục tiêu duy nhất là giảm công người gán nhãn**: máy điền sẵn box + **lớp**, người chỉ xác nhận / sửa. Thước đo là công người / ảnh.

Phần **tìm vết** (box) đã có nháp dùng được. Phần **gán lớp** thì chưa: máy chưa đoán được lớp đủ tin, nên người vẫn phải chọn lớp cho từng box.

Thí nghiệm **ALN-EXP-043** (chưa chạy) muốn trả lời: lấy **nhãn lớp do người đặt** làm mốc, crop sát vết, thì đặc trưng **DINOv2** (đóng băng, không train) có tách được các lớp không?
- **Có** → dùng kNN DINOv2 để **gợi ý lớp** cho box mới, và có **bản đồ đặc trưng từng lớp** (ảnh điển hình, ảnh biên, cặp hay lẫn) làm tư liệu cho chuẩn lớp v1.
- **Không** → chuẩn lớp v1 dựa vào **định nghĩa người + số đo hình học**, và xét gộp các lớp không tách được.

Chúng tôi cần bạn **phản biện thiết kế** và **nói rõ các chi tiết kỹ thuật cần chốt** trước khi chạy (§1.6). Thí nghiệm này rẻ (0 USD, GPU cục bộ). Cái đắt là **kết luận sai** dẫn tới chuẩn lớp sai cho cả bộ train sau đó.

### 1.2 Hiện trạng: vì sao phải làm thí nghiệm này (chuỗi sự việc dẫn tới đây)
**(a) Dữ liệu và chuẩn lớp.**
- **LineVue** là dữ liệu khách: ảnh camera 1.920 × 1.080, cáp chạy dọc ảnh, quay theo video (lượt quay), không công khai. Cáp sợi bản rộng; vết thường mảnh, dài, song song sợi. Bề mặt có nhiều thứ trông giống lỗi: bóng phản xạ, khe sợi, bụi / chấm đen, rỗ nhẹ. Quanh cáp có phụ kiện (kẹp, bu-lông) và nền (đất, trời).
- **Chuẩn lớp** là của chuyên gia Hydro-Québec (bộ công khai CableInspect-AD, NeurIPS 2024; cáp chạy ngang, chụp gần hơn), gồm 7 lớp: broken · welded · bent strand · long scratch · crushed · spaced strand · deposit. Nhãn chuyên gia chỉ có box, **không có luật chữ** về cách vẽ hay định nghĩa lớp.

**(b) Gán lớp tự động chưa được.** Thí nghiệm trước (EXP-029, gán lớp bằng DINOv2 + kNN / linear probe trên nhãn người cũ) kết luận **không đủ bằng chứng**: lẫn nhiều nhất là cặp crushed ↔ long scratch. Người gán nhãn của dự án lúc đó còn dùng "crushed" cho cả lỗ nhỏ / vệt xước, nên nhãn mốc cũng lẫn.

**(c) Thử dùng GPT gọi tên vết.**
- Cho GPT (zero-shot, prompt mở) tự đặt tên vết trên box nó tìm được: 438 box LineVue và 264 box Hydro.
- GPT dùng 49 tên khác nhau (scratch, gouge, scrape, abrasion …). Claude gom các tên thành nhóm.
- **Tên GPT không ổn định**:
  - Trên LineVue, tâm DINOv2 của các nhóm scratch / gouge / scrape / abrasion giống nhau cos **0,97–0,99**.
  - Một cây quyết định đoán tên GPT từ số đo chỉ đạt 0,36, thấp hơn đoán bừa (0,40).

**(d) Lần thử lọc nhãn GPT bằng DINOv2 thất bại (EXP-042).**
- Cách làm: lấy **tên GPT làm mốc**, tính tâm từng nhóm, đánh dấu box "gần tâm nhóm khác hơn".
- Kết quả: **72 %** box bị đánh dấu, nên danh sách không thu hẹp được việc cho người.
- Chủ dự án xem ảnh và nói *"detect này sai trầm trọng"*. Phân tích lỗi (ghi là sai sót CA-035, do Claude dựng):
  1. không lọc theo dải cáp nên box rơi vào kẹp / bu-lông;
  2. **mốc là tên GPT** trong khi đã biết tên GPT lẫn nhau;
  3. **crop vuông rộng**: cạnh = 1,35 × cạnh dài box + 30 px. Vết mảnh 12 × 126 px nằm trong crop ~200 × 200 px gần như toàn nền, rồi lấy trung bình **mọi patch** của crop;
  4. luật số đo đặt sai thứ tự;
  5. không xem ảnh trước khi lập bảng.
- **Quy tắc mới** cho mọi bước lọc / bản đồ hình: lọc dải cáp trước · crop sát / che ngoài vết · **mốc = nhãn người** · xem ảnh mẫu trước · kiểm thứ tự luật.

**(e) Người gán lại lớp cho toàn bộ 702 box.** Chủ dự án (không phải chuyên gia Hydro, đã đối chiếu nhiều với nhãn chuyên gia) xem từng crop và chọn lớp, gồm 7 lớp Hydro cộng 4 nhãn thêm:
- **gouge-nick**: vết khoét / khía ngắn, có lõm. Ứng viên lớp mới.
- **abrasion (mòn bề mặt)**: vùng mòn / cào bề mặt. Lớp mới, chủ dự án tự đặt.
- **khác (corrosion / bóc lớp)**: 5 box.
- **không lỗi**: GPT báo sai, không thấy vết hoặc box lệch ra nền. 5 box.

Kết quả so với GPT (V0):

| Nhóm tên GPT (LineVue) | → lớp người gán |
|---|---|
| scratch (165) | long scratch 151 · gouge-nick 9 · deposit 3 · không lỗi 2 |
| gouge (68) | long scratch 43 · gouge-nick 16 · abrasion 6 · welded 2 · deposit 1 |
| scrape (78) | long scratch 40 · gouge-nick 24 · abrasion 5 · welded 5 · deposit 4 |
| abrasion (68) | long scratch 21 · welded 19 · abrasion 16 · deposit 5 · không lỗi 3 · gouge-nick 4 |

Trên Hydro (264 box), lớp người gán trùng lớp chuyên gia ở **189 / 264**. Trong 75 box khác lớp chuyên gia, có 58 box mà box GPT **không trùng box chuyên gia nào**, nên không có lớp chuyên gia để so.

**(f) Vì sao bây giờ cần DINOv2.**
- Nhãn người nay đã sạch hơn tên GPT. Câu hỏi còn lại: **hình ảnh có mang thông tin lớp không**, hay lớp chỉ đến từ ngữ cảnh / phán đoán người?
- Câu trả lời quyết định 3 việc:
  1. Chuẩn lớp v1 có nhận **gouge-nick** và **abrasion** thành lớp riêng hay gộp vào long scratch.
  2. Stage 1 có thể **điền sẵn lớp** (giảm công) hay người vẫn phải chọn.
  3. Bộ train chuẩn v1 có cần người gán thêm mẫu cho lớp nào.

**(g) Kết quả gần nhất của detector: spaced strand có độ chính xác thấp. Chủ dự án định hướng nâng bằng train lại trên bộ chuẩn làm lại.**
Thí nghiệm EXP-041 (06/11) chạy RF-DETR Small **7 lớp đã train trên Hydro** (không train thêm) trên khung Hydro và ảnh LineVue. Đếm theo **box model gọi lớp X có trùng vết người vẽ không**. Đây là "độ chính xác theo vị trí", chưa phải P @ IoU 0,5.

| Lớp model gọi | Hydro: box · trúng vết cùng lớp | LineVue: box · trúng |
|---|---|---|
| **spaced strand** | 258 · **202 (0,78)**; không trúng 27 | 48 · **0 spaced** (long scratch 6, **không trúng 42**) → **~0,13 trúng vết bất kỳ** |
| broken strand | 159 · 87 (0,55); bent 18 | 109 · 0 |
| bent strand | 18 · 8 (0,44); **spaced 7** | — |
| deposit | 118 · 90 (0,76) | 444 · 2 trúng, **442 không trúng** (bắn vào bu-lông) |

- Trên LineVue, model gọi "spaced" cho **đoạn cáp to** (box trung vị 259 × 493 px) và gọi deposit / welded / broken / crushed cho **bu-lông, tấm kẹp**. Lý do: model chỉ học Hydro (cáp trên nền trơn, không phụ kiện).
- Trên Hydro, spaced ↔ bent lẫn nhau (bent: 7 / 18 box là spaced).
- Kết quả cũ cùng hướng:
  - SAM 3 tô mask từ box chuyên gia: spaced kém nhất (IoU **0,28–0,29**).
  - Mọi VLM zero-shot tìm spaced ≤ **0,15** @ IoU 0,5, trong khi RF-DETR train trên Hydro đạt 0,63.
  - GPT chỉ vẽ trúng **40 / 122** vết spaced Hydro.
- Thêm một quan sát: model RF-DETR **1 lớp** học thêm **23 ảnh LineVue** đã chuyển sang bắn đúng vạch mảnh trên cáp. 38 / 76 box trúng long scratch người vẽ.
- **Định hướng của chủ dự án (nguyên văn): *"tìm cách tăng lên bằng train là làm lại chuẩn"*.** Nghĩa là không chỉnh prompt / ngưỡng mà **làm lại bộ chuẩn**: định nghĩa lớp v1 rõ (spaced vs bent vs broken) → người duyệt nhãn theo chuẩn → **train lại** có ảnh LineVue và **phụ kiện làm nền âm**, crop / lọc theo dải cáp. Kế hoạch này đã có (bộ train chuẩn v1: B1 chuẩn lớp → B2 duyệt nhãn → B4 train). EXP-043 là đầu vào cho B1.
- LineVue **không có vết spaced / broken / bent** trong nhãn người hiện có, nên ba lớp này chỉ học được từ Hydro.

**(h) Ý kiến GPT vòng trước (07/11) và phần chúng tôi đồng thuận.** Cùng ngày, chủ dự án hỏi GPT về kế hoạch tổng thể: *xây lại một chuẩn lỗi chung cho Hydro + LineVue (đại diện khách cáp điện sau này) → train lại RF-DETR → cải thiện gọi tên lớp*. Lúc đó GPT chỉ có báo cáo 03/11, chưa biết các kết quả (c)–(g) ở trên. Tóm tắt GPT và phần chúng tôi nhận:
- **Đã kiểm số GPT:**
  - "recall 56 % / precision 25 %" chủ dự án nêu là của RF-DETR khởi tạo Hydro 1 lớp, học ~20 ảnh LineVue. Số đúng là **R 0,56 · P 0,28 @ IoU 0,3**.
  - "RF-DETR từng đạt 80 %" là **tìm lỗi trên Hydro trong miền** (78,5). GPT cảnh báo không suy ra được cho LineVue là **đúng**.
- **Đồng thuận** (sẽ đưa vào kế hoạch):
  - thứ tự chuẩn lớp → nhãn đã phân xử → train;
  - chuẩn hai tầng family / subtype;
  - trạng thái uncertain / out_of_scope / not_defect không phải lớp;
  - **Class Card có ảnh âm** + dấu hiệu phân biệt với lớp gần nhất;
  - không ghi đè nhãn gốc Hydro (bảng ánh xạ);
  - chọn ảnh phân xử có chủ đích, kể cả ảnh âm (bóng, khe sợi, phụ kiện);
  - cổng chấp nhận chuẩn lớp báo đồng thuận theo lớp / cặp;
  - **RF-DETR 3 nhánh H / L / H+L**;
  - đo 3 tầng: tìm vùng · định vị · **gọi tên trên box đã khớp** (micro + macro);
  - chia theo video;
  - catalog lớp ID bất biến + mỗi khách bật lớp riêng;
  - nhãn chủ dự án không phải expert gold.
- **Không nhận nguyên dạng:**
  - (1) **Chuyên gia gán mù + phân xử + đồng thuận liên chuyên gia.** Dự án **không có chuyên gia** để gán; chủ dự án + Claude (+ AI tư vấn) tự quyết. Phương án thay: mốc = **nhãn chuyên gia Hydro** (3.864 box); **chủ dự án gán lại mù** ~60–100 box cách ≥ 2 ngày để đo **đồng thuận lặp**; chủ dự án gán mù ~50 box Hydro để so với chuyên gia; GPT + DINOv2 chỉ là "người thứ ba" phát hiện mâu thuẫn.
  - (2) **GPT gọi tên làm cổng trước khi train.** Trần GPT gọi tên trên Hydro đã đo là 0,579 (top-1 macro 7 lớp). Chạy song song, mẫu nhỏ, không chặn train.
  - (3) **"spaced ↔ crushed" làm cặp ưu tiên.** Chưa có số. Cặp có số là spaced ↔ bent và crushed ↔ long scratch.
- **Chỗ trùng với EXP-043 (thí nghiệm của phiếu này):**
  - đồng thuận lặp của người = **trần** cho kNN (kNN "sai" có thể là nhãn khó — W6 ở §1.5);
  - box biên / bị kNN đoán sai = nguồn **ảnh âm** cho Class Card;
  - gọi tên tách khỏi tìm vùng (EXP-043 dùng box cố định, đã đúng ý này).

  → Hỏi thêm ở **Q18–Q21**.

### 1.3 Vấn đề: dữ liệu cho thí nghiệm và chỗ khó (V0: đã đếm khi viết phiếu)
- 702 box GPT có lớp người. Có toạ độ: **678 box**. 24 box thiếu toạ độ đều thuộc video dùng nghiệm thu (`_09`), loại luôn.
- Bỏ "không lỗi" (5) và "khác" (5) → **668 box tính**.
- Không dùng tập gold, không dùng nhãn khách cũ bị khoá.

| Lớp người | LineVue n | rộng × dài (trung vị px) · dài / rộng | Hydro n | rộng × dài · dài / rộng |
|---|---|---|---|---|
| long scratch | 260 | 25 × 144 · 5,1 | 19 | 108 × 787 · 4,6 |
| gouge-nick | 59 | 19 × 48 · 2,8 | 0 | — |
| abrasion (mòn bề mặt) | 29 | 50 × 148 · 3,2 | 2 | — |
| welded strand | 30 | 139 × 449 · 3,2 | 25 | 105 × 169 · 1,6 |
| deposit | 26 | 91 × 217 · 3,0 | 82 | 69 × 180 · 2,5 |
| broken strand | 0 | — | 47 | 66 × 171 · 2,7 |
| crushed | 0 | — | 39 | 54 × 114 · 1,8 |
| spaced strand | 0 | — | 33 | 184 × 991 · 4,7 |
| bent strand | 0 | — | 17 | 72 × 227 · 3,6 |
| **Tổng** | **404** (63 ảnh, 9 video) | | **264** (192 ảnh, 3 cáp C01–C03) | |

**Ba đặc điểm khó của dữ liệu này:**
1. **Lớp trùng với bộ.** gouge-nick chỉ có ở LineVue; broken / crushed / spaced / bent chỉ có ở Hydro. Gộp 2 bộ thì kNN có thể "đúng" chỉ vì nhận ra bộ (màu, cỡ sợi, nền).
2. **Cỡ khác nhau giữa 2 bộ.** Long scratch Hydro dài trung vị 787 px, LineVue 144 px, vì Hydro chụp gần hơn.
3. **Vết rất mảnh.** Long scratch LineVue rộng trung vị 25 px; gouge-nick chỉ 19 × 48 px. Patch DINOv2 là 14 px ở ảnh vào 224: vết mảnh chiếm 1–3 patch theo bề rộng. Riêng gouge-nick phải **phóng ~4–5 lần** mới lên tới 224.

Thêm: box là **box GPT** (người chỉ xác nhận lớp, không vẽ lại), nên box có thể rộng / lệch hơn vết. Khung trong cùng video gần trùng nhau. Nhãn người là của **1 người, gán 1 lần**, chưa đo đồng thuận.

### 1.4 Hướng chúng tôi đề xuất: kế hoạch ALN-EXP-043 v0.1 (DRAFT, chưa duyệt)
1. **Lọc dải cáp:** mask dải cáp bằng Qwen (tìm vùng) + SAM 3 (tô mask) cho 63 ảnh LineVue + 192 ảnh Hydro. Box có tâm ngoài mask giãn 8 px thì ghi ra (không âm thầm bỏ). Mask dải cáp đã dùng ổn trên LineVue, **chưa chạy trên Hydro**.
2. **Crop sát:** box + lề 8 px, điểm ảnh ngoài dải cáp tô xám trung bình, giữ tỉ lệ (cạnh dài → 224, đệm xám). DINOv2-small, **chỉ lấy trung bình các patch nằm trong box**.
3. **Xem ảnh trước:** 6 crop ngẫu nhiên / lớp / bộ (đúng đầu vào DINOv2). Sai thì sửa crop trước khi tính số.
4. **Mốc = nhãn người.**
5. **Đo:**
   - kNN k = 5 (cos), **bỏ láng giềng cùng video** (LineVue) / **cùng lượt quay** (Hydro).
   - Chỉ số chính là **độ chính xác cân bằng trong từng bộ**, kèm ma trận lẫn.
   - 3 đường so: (a) crop vuông cũ; (b) kNN chỉ trên số đo rộng / dài / tỉ lệ; (c) đoán bừa.
   - Cos tâm lớp.
   - Láng giềng khác bộ của 3 lớp có ở cả hai bộ (long scratch · welded · deposit).
   - Khoảng số đo từng lớp.
6. **Kỳ vọng ghi trước:**

   | # | Nội dung | Ngưỡng |
   |---|---|---|
   | K1 | Độ chính xác cân bằng, LineVue 5 lớp | ≥ 0,50 |
   | K2 | Độ chính xác cân bằng, Hydro 7 lớp | ≥ 0,50 |
   | K3 | Crop sát hơn crop cũ | +0,05 |
   | K4 | DINOv2 hơn số đo | +0,05 ở ≥ 1 bộ |
   | K5 | gouge-nick recall | ≥ 0,40 |
   | K6 | Cos tâm long scratch ↔ gouge-nick | < 0,97 |

7. **Đầu ra:** Excel từng box (box người gán khác kNN xếp trước) · hình điển hình / biên từng lớp · ma trận lẫn · khoảng số đo.

### 1.5 Kế hoạch thử nghiệm: chỗ yếu Claude tự thấy trong §1.4 (hãy phản biện, bổ sung)
- **W1. Bề rộng vết so với patch.** Lấy trung bình patch trong box cho vết 1–3 patch rộng thì có thể vẫn lẫn bề mặt sợi lành. Có nên dùng **patch nhỏ hơn / ảnh vào lớn hơn** (vd 448), **token CLS**, **GeM**, hay **chỉ patch trên trục vết**?
- **W2. Phóng to vết nhỏ.** gouge-nick 19 × 48 px phải phóng ~4,7 lần, nên đặc trưng có thể phản ánh **độ mờ do phóng** hơn là hình vết. Có nên chuẩn hoá theo **cỡ sợi** (px / bề rộng sợi) thay vì theo cạnh box?
- **W3. Chọn backbone.** DINOv2-small được chọn vì có sẵn và các lần trước dùng nó. Chưa so với DINOv2-base / large, DINOv3, CLIP / SigLIP, hay đặc trưng tầng giữa (texture) thay vì tầng cuối.
- **W4. kNN là thước hẹp.** kNN k = 5 với lớp 17–260 mẫu thì lớp nhỏ bị lớp lớn lấn. Linear probe (logistic, CV theo video) có công bằng hơn không? Có nên thêm **prototype / tâm lớp**?
- **W5. Rò trong bộ.** LineVue chỉ 9 video và long scratch chiếm 64 %. Bỏ láng giềng cùng video có đủ không, hay cần để-một-video-ra hẳn?
- **W6. Nhãn 1 người.** Không có đồng thuận lặp, nên kNN "sai" có thể là nhãn khó. Có nên chạy thêm phần **người gán lại mù ~60 box** để đo trần đồng thuận trước khi đọc số kNN?
- **W7. Ngưỡng ghi trước.** 0,50 chọn theo cảm tính (gấp ~2,5 đoán bừa). Chưa có căn cứ "bao nhiêu thì gợi ý lớp giảm được công người".
- **W8. Hydro và gộp bộ.** Có nên bỏ hẳn phần Hydro khỏi thí nghiệm này, vì câu hỏi chính nằm ở LineVue (long scratch ↔ gouge-nick ↔ abrasion)?

### 1.6 Câu hỏi (đề xuất: cần chốt chi tiết gì)
**A. Có nên làm, làm theo hướng nào**
- **Q1.** Với mục tiêu "biết hình có mang thông tin lớp không, để chốt chuẩn lớp và để gợi ý lớp ở Stage 1", đặc trưng đóng băng + kNN có phải cách đúng không? Hay nên làm **linear probe / fine-tune nhẹ** ngay?
- **Q2.** Câu hỏi này có thể trả lời rẻ hơn mà không cần DINOv2 không (chỉ số đo, hoặc nhờ người gán lại mù)?

**B. Chi tiết đầu vào (crop · chuẩn hoá · che nền)**
- **Q3.** Crop cho vết mảnh dài và vết nhỏ: lề bao nhiêu, giữ tỉ lệ hay xoay theo trục vết, che nền thế nào (xám · mờ · cắt), cỡ ảnh vào bao nhiêu? Nêu **giá trị cụ thể** bạn sẽ dùng.
- **Q4.** Có nên **chuẩn hoá theo cỡ sợi** để 2 bộ cùng thang đo? Nếu có thì đo cỡ sợi bằng gì (bề rộng mask dải cáp / số sợi)?
- **Q5.** Lọc dải cáp: box GPT đã được người xác nhận nằm trên cáp. Bước lọc còn cần không, hay chỉ dùng mask để **che nền trong crop**?

**C. Chi tiết đặc trưng (backbone · tầng · gộp)**
- **Q6.** Backbone nào và tầng nào cho **texture vết nhỏ trên kim loại**: DINOv2-S / B / L, DINOv3, SigLIP, hay đặc trưng tầng giữa? Có bằng chứng (bài, bộ dữ liệu khuyết tật bề mặt / anomaly) không?
- **Q7.** Gộp patch: trung bình patch trong box, CLS, GeM, hay patch dọc trục vết? Với vết rộng 1–3 patch thì nên chọn gì?

**D. Chi tiết đo (giao thức · chỉ số · ngưỡng)**
- **Q8.** Giao thức chống rò với 9 video / 3 cáp: bỏ láng giềng cùng video, để-một-video-ra, hay chia theo video cố định? Báo khoảng tin cậy thế nào khi lớp chỉ 17–59 mẫu (bootstrap theo video?)?
- **Q9.** Chỉ số chính: độ chính xác cân bằng, macro-F1, hay **"top-2 đúng"**? Top-2 sát với cách dùng Stage 1 hơn: máy gợi 2 lớp, người bấm 1.
- **Q10.** Ngưỡng K1–K6 ở §1.4 có hợp lý không? Đề xuất ngưỡng có căn cứ, gắn với **công người**, vd "gợi ý đúng ≥ X % thì người chỉ cần xác nhận".
- **Q11.** Làm sao tách được **hiệu ứng bộ** (domain) khỏi **hiệu ứng lớp** khi lớp trùng với bộ? Có thiết kế kiểm nào gọn (vd chỉ 3 lớp có ở cả hai bộ)?

**E. Đầu ra cho chuẩn lớp v1**
- **Q12.** "Bản đồ đặc trưng từng lớp" nên gồm gì để **người định nghĩa lớp dùng được**: ảnh điển hình / biên, UMAP, khoảng số đo, cặp lẫn? Cái gì thừa?
- **Q13.** Với số liệu nào thì nên **gộp gouge-nick vào long scratch**, hoặc **abrasion vào lớp khác**? Đề xuất luật quyết ghi trước.

**F. Khác**
- **Q14.** Kết quả nhãn người ở §1.2e (GPT "gouge" / "scrape" phần lớn là long scratch) có gợi ý gì về cách dùng VLM gán lớp không, vd hỏi theo **định nghĩa + số đo** thay vì để VLM tự gọi tên?
**G. Spaced strand thấp: tăng bằng train lại trên bộ chuẩn làm lại (§1.2g)**
- **Q16.** Để nâng độ chính xác spaced strand (và cặp spaced ↔ bent ↔ broken), định hướng "**làm lại chuẩn rồi train lại**" cần những gì cụ thể?
  - (a) Định nghĩa spaced nên viết theo **hình học** nào (khe giữa sợi rộng bao nhiêu × bề rộng sợi, dài bao nhiêu) để người vẽ đồng thuận?
  - (b) Box spaced nên vẽ thế nào: ôm cả đoạn sợi tách hay chỉ khe? Hydro spaced trung vị 184 × 991 px.
  - (c) Bộ train cần **bao nhiêu ảnh spaced** và **bao nhiêu ảnh nền âm** (đoạn cáp lành to, bu-lông, kẹp)? Kết quả cũ: spaced đủ ở ~100 ảnh / lớp với RF-DETR trên Hydro.
  - (d) Có nên **train riêng / đầu riêng** cho nhóm lỗi biến dạng sợi (spaced · bent · broken) không?
  - (e) Đo thế nào cho công bằng khi LineVue **chưa có vết spaced nào** do người vẽ?
- **Q17.** EXP-043 (DINOv2 đóng băng) có giúp gì cho việc làm lại chuẩn spaced không, vd ảnh điển hình / biên của spaced vs bent trên Hydro? Hay nên tách hẳn sang thí nghiệm train?
**H. Phần trùng với ý kiến GPT vòng trước (§1.2h)**
- **Q18.** Đồng thuận khi **không có chuyên gia**: phương án ở §1.2h (mốc Hydro + chủ dự án gán lại mù + so Hydro) có đủ để quyết giữ / gộp lớp (gouge-nick · abrasion · spaced vs bent) không? Cho **số cụ thể**:
  - cỡ mẫu gán lại;
  - khoảng cách ngày;
  - chỉ số (κ hay % trùng theo lớp);
  - ngưỡng giữ lớp;
  - chọn mẫu thế nào để không thiên theo box GPT.
- **Q19.** Nên đo đồng thuận lặp **trước** EXP-043 (để có trần cho kNN) hay **sau** (dùng kNN chọn box khó cho người gán lại)? Nếu sau, làm sao tránh người bị gợi ý?
- **Q20.** Ảnh âm cho Class Card từ EXP-043: lấy box nào (gần tâm lớp khác nhất · bị kNN đoán sai · bóng / khe sợi / phụ kiện ngoài 702 box)? Mỗi lớp bao nhiêu ảnh dương / âm là đủ cho người và cho GPT dùng?
- **Q21.** RF-DETR 3 nhánh H / L / H+L: với LineVue hiện **ít nhãn người** (pilot ~23 ảnh + vài lô nhỏ) và **không có** spaced / broken / bent, thiết kế nhánh L và H+L thế nào cho so sánh có nghĩa? Cần tối thiểu bao nhiêu ảnh LineVue / lớp? Có nên dùng 404 box LineVue trong phiếu này (box GPT, lớp người, **chưa vẽ lại**) làm nhãn train không?
- **Q15.** Có điều gì quan trọng chúng tôi **chưa hỏi** mà sẽ làm thí nghiệm này vô ích hoặc dẫn tới quyết định sai?

#### 1.6b Cách trả lời mong muốn
- Trả lời **từng Q1–Q21**. Nếu bạn là GPT đã trả lời câu hỏi "chuẩn lỗi chung" hôm nay: nói rõ **chỗ nào bạn đổi ý** sau khi thấy các kết quả mới ở §1.2c–g. Mỗi câu: **kết luận 1–2 câu trước**, rồi lý do. Ghi rõ chỗ nào là kinh nghiệm chung, chỗ nào có nguồn (tên bài / bộ dữ liệu), chỗ nào là suy đoán.
- Với câu ở mục B, C, D: **cho giá trị cụ thể** (số px, cỡ ảnh, tên model, k, ngưỡng), không chỉ "tuỳ".
- Phản biện thẳng §1.4 và §1.5: chỗ nào sai, thiếu, thừa.
- Cuối cùng:
  - **Một thiết kế EXP-043 bạn khuyến nghị**: đầu vào, đặc trưng, giao thức, chỉ số chính, luật quyết ghi trước, cái gì bỏ.
  - **3 rủi ro lớn nhất** kèm cách giảm.
- Không cần viết code.

## 2. Ghi chú nội bộ (KHÔNG gửi AI)
| Số trong phiếu | Nguồn (mức bằng chứng) |
|---|---|
| 702 / 678 / 24 `_09` / 0 `_14`; bảng lớp × bộ; trung vị rộng × dài; 63 ảnh · 9 video · 192 ảnh · C01–C03 | ghép `danh_dau_andy_v3_20261107.csv` + `runs/ALN-EXP-040/do.json`, phiên 27 (V0) |
| Bảng nhóm GPT → lớp người (LineVue) · Hydro 189 / 264 · 58 "không trúng" | cùng phép ghép, phiên 27 (V0). Ghi chú: phiên 26 ghi "Hydro 189 / 206" (bỏ box không trúng) và "gouge 85 → 33 / 43" (đếm trên 438 box gồm `_09`) — khác mẫu số, không mâu thuẫn |
| cos 0,97–0,99 · cây quyết định 0,36 vs 0,40 | [RPT-031](../reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/README.md) · EXP-040 (V1: trích từ README EXP-042 §2) |
| 72 % · crop 1,35 × + 30 · trung bình mọi patch | [EXP-042](../../../experiments/ALN-EXP-042_20261106_LOC_NHAN_GPT_NGHI_LAN/README.md) §5 · `dt.py` dòng 86–92 (V0) |
| CA-035 5 lỗi | sổ cái `docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md` mục SC-20261106-13 (V0) |
| EXP-029 INCONCLUSIVE crushed ↔ long scratch | PROJECT_STATUS / pipeline_map `dang_lam` (V1) |
| Patch 14 px ở 224 | kiến thức chung DINOv2 (V3) |
| §1.2g spaced 258 / 202 / 27 · LineVue 48 / 6 / 42 · broken 159 / 87 · bent 18 / 8 / 7 · deposit LV 444 / 442 · 1 lớp 38 / 76 | [EXP-041](../../../experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/README.md) §5–6 (V0 đọc README) |
| SAM 3 spaced 0,28–0,29 · VLM spaced ≤ 0,15 vs RF-DETR 0,63 · spaced đủ ~100 ảnh / lớp | [bảng kết quả BO_CHOT](../BO_CHOT/bang_ket_qua_thi_nghiem.md) dòng H6 / 74 / H12 (V1 — số LVL trên Hydro, không thuộc khoá QĐ 92) |
| GPT trúng spaced 40 / 122 | [EXP-039](../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/README.md) §6 (V0) |
| Andy *"ghi sơ bộ kết quả lần cuối bị precisi thấp space strand … tìm cách tăng lên bằng train là làm lại chuẩn"* | tin Andy phiên 27, 07/11 (nguyên văn). "Lần cuối" Claude hiểu là EXP-041 — **chờ Andy xác nhận** |
Gửi: GPT + Copilot (đã có ngữ cảnh qua CONS-043 / 044 / 046 / 048 → không kèm REF-013; phiếu tự đủ). AI mới → kèm REF-013. Trả lời → chép nguyên văn `ALN-CONS-050/<nguon>_<ngay>.md` → Claude tổng hợp **ALN-CONS-052** (REPORT, gộp [ALN-CONS-051](ALN-CONS-051_20261107_CONSULTATION_REPORT_DANH_GIA_GPT_CHUAN_LOI_CHUNG.md)) → Andy quyết → EXP-043 v0.2 + RPT-029 B1 / B4 → Andy duyệt (QĐ 109) → chạy.
§1.2h tóm từ [ALN-CONS-051](ALN-CONS-051_20261107_CONSULTATION_REPORT_DANH_GIA_GPT_CHUAN_LOI_CHUNG.md) (nguyên văn GPT vòng 0: `ALN-CONS-050/gpt_vong0_chuan_loi_chung_20261107.md`). Gửi lại **cùng phiên chat GPT** đã trả lời vòng 0.

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-07 | Andy phiên 27: "viết consult request, có ghi bối cảnh vì sao phải làm vậy, và đề xuất cần chi tiết gì" — phiếu tự đủ: chuỗi lý do (EXP-029 → tên GPT → EXP-042 / CA-035 → người gán 702 box) · dữ liệu + 3 đặc điểm khó · kế hoạch EXP-043 v0.1 · 8 chỗ yếu tự thấy · 15 câu hỏi theo nhóm chi tiết cần chốt. Cùng phiên, Andy: "ghi sơ bộ kết quả lần cuối bị precision thấp spaced strand … tăng lên bằng train là làm lại chuẩn" → thêm §1.2g (EXP-041 + số cũ) + Q16–Q17 |
| v0.2 DRAFT | 2026-11-07 | Andy: "claude lưu ý đồng thuận và phương án vào báo cáo. trùng kế hoạch thử nghiệm này … thì bổ sung và gửi lại cho gpt" → §1.2h (ý GPT vòng 0 · phần đồng thuận / không nhận · chỗ trùng EXP-043, theo CONS-051) + Q18–Q21 (đồng thuận không chuyên gia · trước / sau kNN · ảnh âm · RF-DETR 3 nhánh) |
