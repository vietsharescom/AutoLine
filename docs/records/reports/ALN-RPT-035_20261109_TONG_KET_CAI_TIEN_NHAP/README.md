# ALN-RPT-035 — Báo cáo tổng kết cải tiến nháp AutoLine đến 09/11: tiến độ cộng dồn · cải tiến đến từ đâu · bài học · việc tiếp · chốt checkpoint
ID: ALN-RPT-035 | Version: v1.3 | Status: DRAFT (Andy đọc / quyết §6) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 131 / 164 / 209 · [EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) · [EXP-044](../../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) · [EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) · [EXP-046](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) · [EXP-048](../../../../experiments/ALN-EXP-048_20261108_LOC_RAC/README.md) · [EXP-049](../../../../experiments/ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) · [EXP-053](../../../../experiments/ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/README.md) · [EXP-059](../../../../experiments/ALN-EXP-059_20261109_GOP_SUA_AN_TOAN/README.md) · [EXP-060](../../../../experiments/ALN-EXP-060_20261109_VET_CHI_GPT_BAT/README.md) · [EXP-061](../../../../experiments/ALN-EXP-061_20261109_KHOI_PHUC_RF_YEU/README.md) · [EXP-062](../../../../experiments/ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) · [RPT-034](../ALN-RPT-034_20261109_BAO_CAO_THU_NGHIEM_PHIEN30/README.md) · bước pipeline 8
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 0

Yêu cầu Andy (09/11, nguyên văn): *"30% là rất nhiều. báo cáo tổng kết toàn bộ cho tới thời điểm này. chi tiết lý do phân tích. cải tiến đến từ thử nghiệm nào? rút ra bài học gì? cần làm gì cải tiến tiếp theo. trước mắt chốt checkpoint nào"*. Số **V0** = chép từ README / `ket_qua*.json` của EXP đã chạy; **V1** = suy từ code / số, chưa chạy lại tách riêng. 0 USD.

## 1. Tóm tắt
- **Có cải tiến lớn, cộng dồn:** từ nháp U2 thô (07/11) đến cấu hình hiện hành B0, thao tác người / ảnh giảm **−33 % pilot · −29 % Q4**; tới ứng viên S3 **−36 % · −32 %**. Precision @0,3 **+52 % · +50 %**. R@0,3 giữ nguyên.
- **Cái giá:** recall theo tâm pilot **0,829 → 0,730** (−0,10, ≈ 7–8 / 76 vết không còn box nào chạm tâm). Q4 ổn định 0,77.
- **Cải tiến đến từ 2 nhóm "hình học / cấu trúc"** (≈ 90 %): **gộp vết dài 0,5 sợi** (EXP-044) và **top-7 + lọc dải cáp** (EXP-032 → QĐ 131). Chuỗi 11 thử nghiệm 08–09/11 chỉ thêm **≈ 4–5 %** (S3, chưa áp dụng); **3 lượt train lại không thắng** model cũ.
- **Vì sao báo cáo trước "thấp":** mỗi EXP chỉ so với cấu hình liền trước bằng luật chặt → phần cộng dồn bị khuất; hai EXP đo trên hai điểm làm việc khác nhau (§3.2).
- **Còn xa đích bàn giao** (đề xuất P ≥ 0,60 · R tâm ≥ 0,90): P 0,17–0,34 · R tâm 0,73–0,77; thao tác / ảnh (4,0–4,5) vẫn **lớn hơn số vết / ảnh** (pilot ≈ 3,3 · Q4 ≈ 1,8) — tính theo số thao tác, nháp chưa rẻ hơn vẽ tay; tính theo **giờ** chưa đo.
- **Đề xuất chốt (Andy quyết §6):** model **`p23_hydro1_s0`** + cấu hình **B0 (`stage1_nhap.yaml` hiện hành)** làm mốc đo chính thức; S3 = ứng viên.

## 2. Tiến độ cộng dồn (thước cũ = GT gốc, IoU 0,3; pilot 23 ảnh OOF 2 seed · Q4 30 ảnh 3 seed)
![tiến độ cộng dồn](figs/tien_do_cong_don.png)
*Hình 1 — Trái: đường đi xuống là tốt (ít thao tác); giữa: đi lên là tốt; phải: R tâm pilot giảm là cái giá phải theo dõi.*

| Bước | Thay đổi | Nguồn | Pilot: thao tác · P@0,3 · R@0,3 · R tâm | Q4: thao tác · P@0,3 · R@0,3 · R tâm | Trạng thái |
|---|---|---|---|---|---|
| ① | U2 = GPT ∪ RF, top-10, chưa lọc dải cáp, chưa gộp | EXP-044 mức 0 (điểm làm việc EXP-027) | 6,93 · 0,221 · 0,539 · 0,829 | 5,91 · 0,113 · 0,388 · — | điểm xuất phát |
| ② | + **gộp vết dài** khe ≤ 0,5 bề rộng sợi | EXP-044 → QĐ 164 (07/11) | 5,72 · 0,276 · 0,566 · 0,770 | 4,90 · 0,148 · 0,424 · 0,776 | **đã áp dụng** |
| ③ | + **top-7** + **lọc tâm trong dải cáp** (giãn 8 px) = **B0** | EXP-032 → QĐ 131 (05/11, có trong `stage1_nhap.yaml`) · đo đúng B0 lần đầu ở EXP-046 (08/11) | 4,63 · 0,328 · 0,546 · 0,737 | 4,19 · 0,159 · 0,388 · 0,770 | **đang vận hành** |
| ④ | + RF ≥ 0,10 + U2 giữ RF = **S3** | EXP-054 / 056 → EXP-059 (09/11) | 4,46 · 0,337 · 0,540 · 0,730 | 3,99 · 0,169 · 0,394 · 0,770 | ứng viên, chưa áp |

**Đóng góp vào tổng giảm thao tác (① → ④):**
| Bước | Pilot (tổng −2,47) | Q4 (tổng −1,92) |
|---|---|---|
| ② gộp vết dài | −1,21 (**49 %**) | −1,01 (**53 %**) |
| ③ top-7 + lọc dải cáp | −1,09 (**44 %**) — V1 | −0,71 (**37 %**) — V1 |
| ④ S3 | −0,17 (7 %) | −0,20 (10 %) |
![đóng góp từng bước](figs/dong_gop_tung_buoc.png)
*Hình 2 — Mỗi cột xanh là phần thao tác bớt được nhờ một bước; ② gộp vết dài và ③ top-7 + lọc dải cáp chiếm ≈ 90 %.*

Thứ tự áp dụng thật: ③ có từ 05/11, ② thêm 07/11; tách theo thứ tự khác sẽ cho phần trăm khác chút. Bước ③ là **V1**: suy từ code (EXP-044 dùng `top_k 10` và không lọc dải cáp — `tp.py DIEM`, `gv.py danh_gia`; B0 dùng `top_k 7` + lọc 8 px — `stage1_nhap.yaml`), chưa chạy lại tách riêng top-7 với lọc dải cáp.

## 3. Phân tích chi tiết
### 3.1 Vì sao ② và ③ hiệu quả
- **② Gộp vết dài:** người vẽ một vết dài thành **1 box**, máy lại cắt thành nhiều mảnh (box máy ngắn ~3 lần box người — EXP-053 B). Mỗi mảnh thừa = 1 lần xoá. Gộp theo **bề rộng sợi** (không px cố định) bỏ được phần lớn mảnh thừa → xoá / ảnh pilot 5,41 → 4,28. Đánh đổi: box gộp đôi khi phủ ≥ 2 vết → R tâm giảm (0,829 → 0,770).
- **③ Top-7 + lọc dải cáp:** bỏ box ngoài cáp (nền, bu-lông, kẹp) và giới hạn số box RF điểm thấp mỗi ảnh. Đây là rác "dễ" — nằm sai chỗ hoặc quá nhiều.
- Điểm chung: cả hai dựa trên **hiểu cách người vẽ + hình học cáp**, đo trên dữ liệu, rồi khoá thành luật đơn giản.

![gộp vết dài theo mức](../../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/figs/gop_theo_muc.png)
*Hình 3 — EXP-044: khe gộp 0,5 sợi (vạch đứt) giảm thao tác mạnh nhất mà vẫn giữ recall @0,3; gộp rộng hơn làm recall pilot sụt.*

### 3.2 Vì sao báo cáo trước trông "thấp"
1. **So với cấu hình liền trước, không so điểm xuất phát.** EXP-048 → 061 đều so với B0 (4,19), nên −30 % đã nằm sẵn trong B0 không xuất hiện.
2. **Hai EXP đo trên hai điểm làm việc khác nhau mà không ghi chú.** EXP-044 (07/11) đo nháp top-10, chưa lọc dải cáp; EXP-046 (08/11) đo đúng B0. Số Q4 nhảy 4,90 → 4,19 và P pilot 0,276 → 0,328 giữa hai EXP **không phải sửa mới ngày 08/11** mà là đo lại đúng cấu hình đã có từ 05/11. (Trong chat phiên 31, Claude đã nói "chưa kiểm" nguyên nhân bước này — nay đã truy được ở mức V1.)
3. **Luật kết luận quá chặt** (KTC < 0 mọi seed · R giảm ≤ 0,02): S3 tốt cùng chiều ở cả 2 tập, Q4 0 vết mất, KTC cận trên = 0,00 → vẫn ghi "CHƯA ĐỦ". Tiêu đề báo cáo vì vậy toàn "không đạt".
4. **Đổi thước IoU 0,5 → 0,3 (QĐ 161, 07/11)** làm so sánh với số trước 07/11 (vd EXP-032 P 0,18 @0,5) dễ lẫn. Cùng IoU 0,5: pilot P 0,165 (①) → 0,222 (B0).

### 3.3 Vì sao chuỗi 08–09/11 chỉ thêm ~5 %
| Hướng | EXP | Kết quả | Lý do (V0 số / V1 giải thích) |
|---|---|---|---|
| Sửa NMS / U2 | 046B · 056 | B3 −20 % thao tác nhưng mất vết theo tâm; Ur an toàn, lợi rất nhỏ | box lồng giữ lại bị gộp dài nối thành box lớn phủ nhiều vết |
| Lọc rác hình học / DINOv2 | 048 | không thắng B0 | rác còn lại giống vết về hình học / nội dung; nhãn rác ít (22 box) |
| Train lại RF-DETR | 049 · 050 · 051 | Q4 4,71 – 4,89 vs 4,19 (kém) | model mới tự tin hơn → nhiều **ảnh** qua gate theo ảnh → mỗi ảnh tới 7 box (EXP-053); ở ngưỡng theo box 4 model gần trùng nhau → dữ liệu thêm (10–13 ảnh / vết) quá ít để đổi detector |
| Ngưỡng RF theo box | 053 · 054 | box ≥ 0,10 tốt nhẹ | lợi chủ yếu ở ảnh "good" |
| Bỏ box GPT không có RF đỡ | 055 · 061 | −14…−21 % thao tác nhưng mất vết; thay bằng RF yếu cứu 9 / 15 vết ở pilot, Q4 không đổi | **15 / 18 vết "chỉ GPT bắt" có box RF ôm vết nhưng điểm < 0,10**, 11 / 18 là crushed (EXP-060) |
| Gộp 2 sửa an toàn | 059 | S3: −4,8 % Q4, 0 vết mất | đây là gần hết dư địa của hậu xử lý an toàn |
![phiên 30](figs/p30_thao_tac_q4.png)
*Hình 4 — Chuỗi 08–09/11 trên Q4: train lại (đỏ) đều kém B0 (đường xám 4,19); hậu xử lý (xanh) chỉ giảm 0,15–0,20.*

![đường đánh đổi](../../../../experiments/ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/figs/exp053_danh_doi.png)
*Hình 5 — EXP-053: trái — qua gate theo ảnh, model cũ p23 (xanh) có vẻ tốt nhất; phải — lọc theo box, 4 model gần trùng nhau → train lại không làm detector kém đi, chính gate theo ảnh làm chúng trông kém.*

![vết chỉ GPT bắt](../../../../experiments/ALN-EXP-060_20261109_VET_CHI_GPT_BAT/figs/exp060_vet_gpt.png)
*Hình 6 — EXP-060: vết chỉ GPT bắt phần lớn RF **thấy** (box ôm vết IoU 0,3–0,8) nhưng chấm điểm < 0,10 (vàng); chủ yếu crushed.*

![tổn thất từng bước](figs/ton_that_tung_buoc.png)
*Hình 7 — EXP-053: đại diện vết theo IoU 0,3 (đỏ) giảm mạnh ở gate + IoMin + top-7; theo tâm (xanh) chỉ giảm 55 → 45 — phần lớn là lệch hình, không phải mất hẳn.*

→ **Nút thắt đã dời từ "box ở đâu / bao nhiêu" sang "điểm tin cậy của RF"**: RF thấy nhiều vết nhưng chấm điểm thấp; và nhãn (crushed đổi định nghĩa QĐ 138, GT thiếu ~22 % — EXP-045).

### 3.4 Hỏi đáp phân tích (Andy hỏi trong phiên 31, 09/11)
**H1. Precision tăng từ 0,21 lên 0,33 — là thật hay do đổi thước?** Cả hai. Thước chỉ đổi **một điểm**: IoU 0,5 → 0,3 (QĐ 161, 07/11) — vết LineVue mảnh ~25 px, box lệch nửa sợi đã trượt IoU 0,5 dù đúng chỗ. Số EXP-061 dùng **GT gốc** (thước cũ), không thêm vết audit. Gộp vết dài là **đổi hệ thống** (cải tiến thật), không phải đổi thước. So cùng IoU 0,5 trên pilot: 0,165 (nháp thô 07/11) → **0,222** (B0) — tăng thật ≈ +35 %. (Số 0,18 của EXP-032 ngày 04/11 là đếm audit bằng mắt, cách đếm hơi khác.)

**H2. Dòng thời gian precision pilot (IoU 0,3, cùng GT):** 0,221 (① nháp thô, EXP-044) → 0,276 (② gộp vết dài, 07/11) → 0,328 (③ B0 = top-7 + lọc dải cáp, có từ QĐ 131 nhưng EXP-044 đo trên top-10 chưa lọc) → 0,337 (④ S3, ứng viên). Số 0,394 là nhánh thử B1G1 (bỏ mọi box chỉ GPT thấy) — **mất ~6 vết pilot, không dùng**.

**H3. Vì sao Q4 thấp hơn pilot — dữ liệu khác gì?** Đếm từ tệp nhãn khoá QĐ 138 (V0):
| | Pilot | Q4 |
|---|---|---|
| Ảnh / vết | 25 / 82 | 30 / 55 |
| Vết / ảnh | **3,3** | **1,8** |
| Ảnh không có vết | 5 (20 %) | **10 (33 %)** |
| Lớp | long scratch 60 · crushed 12 · deposit 9 · welded 1 | long scratch 48 · deposit 7 · **không crushed** |
| Cỡ box người vẽ (trung vị cạnh ngắn × dài) | 31 × 180 px | **58 × 292 px** (to hơn ~1,6–1,9×) |
| Vết rất mảnh (< 16 px) | 7 | 2 |
| Video | 15 | 13 |
- **Precision Q4 thấp (0,16 vs 0,33)** chủ yếu do **mẫu số**: box rác / ảnh hai tập tương đương, nhưng Q4 ít vết thật / ảnh và 1 / 3 ảnh trống → mọi box trên ảnh trống đều là FP.
- **R@0,3 và P@0,5 Q4 thấp (0,39 vs 0,55 · 0,06 vs 0,22)** do **box người Q4 to** trong khi box máy ngắn (~3× ngắn hơn box người — EXP-053): máy đặt đúng chỗ nhưng IoU không đủ.
- **Máy không kém ở Q4:** R tâm Q4 0,77 > pilot 0,74; thao tác Q4 4,19 < pilot 4,63.
- Luật hậu xử lý (gộp 0,5 sợi, top-7, ngưỡng) chọn trên pilot → số pilot hơi lạc quan.
→ So hai tập bằng **thao tác / ảnh + R tâm**, hoặc tách **ảnh có vết / ảnh trống**; khác biệt cỡ box là **vấn đề quy ước vẽ của thước** (REF-016 / ALN-197 vẽ lại thước), không phải của máy. Q4 không có crushed → giả thuyết "RF chấm thấp crushed" (EXP-060) chủ yếu kiểm được trên pilot.

**H4. Gold E3 đã chấm với cấu hình hiện hành chưa?** **Chưa.** Lần cuối EXP-027 / 032 / 033 (03–04/11) trên nháp cũ (U2 top-10, chưa lọc, chưa gộp): 142 box — 23 khớp · 47 kéo sửa · 59 xoá · 11 bất định (IoU 0,5). Gộp vết dài, top-7 + lọc, S3 **chưa kiểm trên E3**. Từ EXP-048, E3 giữ cho **nghiệm thu cuối 1 lần** (QĐ 154 / 192; mỗi lần đọc ghi `so_doc_gold.jsonl`). E3 (bảng kho dữ liệu): 20 ảnh / 60 vết · **3,0 vết / ảnh** (gần pilot) · long scratch 48 · deposit 7 · welded 3 · crushed 2 · 14 video (cùng lượt quay pilot, khác cụm khung). Cỡ box E3 không đo ở đây (mở tệp gold = 1 lần đọc). **Đề xuất:** giữ E3 tới khi chốt cấu hình sau EXP-062; chấm sớm rồi đổi cấu hình là phí lần đọc. Muốn số E3 cho mốc CKP-20261109 = đổi QĐ 154 / 192, Andy quyết.

### 3.5 Đòn bẩy cải tiến precision / recall — phân tích
| Đòn bẩy | Tác động P | Tác động R | Bằng chứng | Trạng thái |
|---|---|---|---|---|
| Gộp vết dài theo sợi | ↑↑ | R@0,3 ↑ · R tâm ↓ | EXP-044 | đã áp dụng; Đ4 giữ R tâm |
| Top-7 + lọc dải cáp | ↑↑ | ≈ (R tâm ↓ nhẹ) | EXP-032 → QĐ 131 | đã áp dụng; tách số ở Đ1 |
| Ngưỡng RF theo box (thay gate theo ảnh) | ↑ | ≈ / ↓ nhẹ | EXP-053 · 054 · 059 | Đ3 (sau Đ1) |
| Sửa U2 (giữ RF) | ≈ | ↑ nhẹ | EXP-056 | trong S3 |
| Bỏ box GPT không có RF đỡ | ↑↑ | ↓↓ (mất vết) | EXP-055 · 061 | **không dùng** trừ khi RF chấm đúng vết yếu (Đ2) |
| **Nâng điểm RF cho vết thật yếu** (nhãn sửa + train lại, chấm ở detector) | ↑↑ (cho bỏ được box GPT rác) | ↑↑ | EXP-060: 15 / 18 vết RF thấy nhưng < 0,10 | **Đ2 — đòn bẩy lớn nhất còn lại** |
| Box máy dài / to hơn theo quy ước người (thước thống nhất) | ↑ @IoU | ↑ @IoU | H3: box Q4 to 1,6–1,9×; box máy ngắn ~3× | **Đ8** (mới) |
| Lọc rác hình học / DINOv2 | ≈ | ≈ | EXP-048 | không làm tiếp |
| Train thêm vài ảnh không sửa nhãn | ↓ qua B0 | ≈ | EXP-049 – 051 | không làm tiếp |
**Kết luận phân tích:** precision và recall đang bị cùng một gốc khoá — **RF chấm điểm không tách vết thật yếu khỏi rác**. Đòn bẩy hậu xử lý đã gần hết (S3 ~−5 %). Phần còn lại phải đến từ **nhãn sạch + detector chấm đúng** (Đ2) và **thước thống nhất quy ước vẽ** (Đ8), xác nhận trên video mới (Đ5).

## 4. Bài học
1. **Cải tiến lớn đến từ hiểu cách người vẽ + hình học cáp** (gộp theo sợi, lọc dải cáp), không đến từ thêm bộ lọc tinh hay train lại với vài ảnh.
2. **Mọi báo cáo phải có dòng tiến độ cộng dồn** so với điểm xuất phát cố định + đích bàn giao, cạnh phần so với cấu hình liền trước.
3. **Đo luôn qua cấu hình khoá (`stage1_nhap.yaml` + sha)**; EXP dùng điểm làm việc khác phải ghi rõ ngay đầu bảng — tránh nhảy số không giải thích (EXP-044 ↔ 046).
4. **Theo dõi R tâm cộng dồn**, không chỉ "không giảm > 0,02 so bước trước": từng bước nhỏ cộng lại thành −0,10.
5. **Luật kết luận phải hợp cỡ mẫu** (~15 video, 55 vết): báo số vết mất bằng số đếm, KTC ghép cặp cụm video, mức "tín hiệu tích cực, chưa đủ bằng chứng" (EXP-062 §2.6).
6. **Thêm rule chồng rule có lợi giảm dần** (046 → 061): sau 2 EXP cùng hướng không qua được thì dừng, quay lại tìm lỗi gốc (QĐ 209).
7. **Train lại phải được chấm cả ở đầu ra detector**, không chỉ qua pipeline đã chỉnh theo model cũ.
8. **Không nói quá:** "mất ~½ vết" chỉ đúng theo IoU; theo tâm là 10 / 55 (GPT cross-check EXP-062).

## 5. Khoảng cách tới đích + đề xuất cải tiến tiếp
![khoảng cách tới đích](figs/khoang_cach_dich.png)
*Hình 8 — Precision còn ~½ đích (pilot) / ~¼ đích (Q4); R tâm thiếu 0,13–0,17; số thao tác sửa nháp vẫn cao hơn số vết phải vẽ tay (chưa quy ra giờ — xoá nhanh hơn vẽ).*

**Đích còn thiếu (đề xuất, chưa chốt):** P@0,3 0,33 → 0,60 (pilot) · R tâm 0,74 → 0,90 · thao tác sửa nháp ≤ số vết vẽ tay (hiện 1,4× pilot · 2,3× Q4). Theo Hình 6, phần lớn **thiếu recall và dư rác cùng một gốc**: RF chấm điểm không phân biệt được vết thật yếu với rác → nâng ngưỡng thì mất vết, hạ ngưỡng thì thêm rác.

**Các đề xuất, theo thứ tự (mỗi cái cần README Andy duyệt — QĐ 109; 0 USD, máy Andy — QĐ 201):**
| # | Đề xuất | Giả thuyết | Đo thế nào | Phụ thuộc | Chi phí (V3) | Kỳ vọng (V3) |
|---|---|---|---|---|---|---|
| **Đ1** | **EXP-062 RESET** (DRAFT v0.2, ALN-216) + thêm dòng cộng dồn ① → ④, tham chiếu "vẽ tay = số vết / ảnh", tách top-7 vs lọc dải cáp (③ V1 → V0) | nút thắt nằm ở detector / hậu xử lý / nhãn — chưa biết tỉ lệ | đường cong RF trước rule · sổ thay đổi đại diện 4 trạng thái · độ bất định | GPT kiểm v0.2 → Andy duyệt | CPU vài phút + GPU suy luận ~15 phút | không cải tiến trực tiếp — **chọn đúng hướng** cho Đ2–Đ4 |
| **Đ2** | **Train lại `p23` trên nhãn đã sửa** (crushed theo QĐ 138 + 12–13 vết chưa vẽ), chấm ở **đầu ra detector (C0b)** cạnh B0 | RF chấm thấp vết thật vì học nhãn cũ / thiếu (Hình 6) | điểm RF trên 18 vết EXP-060 · đường cong C0b · thao tác qua B0 · 3 seed | Đ1 xác nhận "detector thấy nhưng điểm thấp" | GPU ~500 s × 3 seed | nếu đúng: lên được phần lợi B2 (−0,33 / ảnh pilot) mà không cần rule thêm |
| **Đ3** | **Thay gate theo ảnh bằng ngưỡng theo box** (một thay đổi duy nhất) | gate theo ảnh bỏ cả ảnh RF tốt; ngưỡng theo box cho đánh đổi tốt hơn ở mọi model (Hình 5 phải) | chọn ngưỡng trên OOF pilot, Q4 một lần; luật A / B / C / D (EXP-062 §2.6) | Đ1 xác nhận gate là bước thay đổi đại diện nhiều nhất | CPU vài phút | Q4 p23 box ≥ 0,2: 3,80 vs 4,19 thao tác, R tâm 0,75 vs 0,77 (EXP-053, chỉ chẩn đoán) |
| **Đ4** | **Gộp vết dài giữ R tâm** — không gộp khi box gộp chứa tâm ≥ 2 vết đã tách xa | ② làm R tâm −0,06 pilot vì gộp nhầm | gộp nhầm / tập · R tâm · thao tác | Đ1 sổ thay đổi cho thấy "bị gộp" là nguồn mất chính | CPU | lấy lại một phần R tâm, giữ phần lớn −17 % thao tác |
| **Đ5** | **Tập xác nhận theo video mới** (`inspection_14` hoặc video chưa dùng), GT vẽ **không nhìn box máy**; máy chọn + khoá mẫu trước | mọi số hiện nay nằm trong ~15 video cũ | kiểm kê EXP-062 (E) → README tập xác nhận | Đ1 (E) | Andy vẽ ~30 ảnh (máy chuẩn bị sẵn) | biết số có đứng vững trên video mới không — **cổng trước khi chốt vận hành** |
| **Đ6** | **Đo giờ thật**: bấm giờ sửa nháp B0 vs vẽ tay trên cùng lô nhỏ | xoá nhanh hơn vẽ → thao tác đánh giá thấp lợi của nháp | phút / ảnh, 2 cách, cùng ảnh | — (song song) | Andy ~30–40 phút, hoặc Kinectrics | quy "thao tác" ra "giờ" — thước đúng của mục tiêu dự án |
| **Đ7** | **Quyết dùng S3 tạm** cho lô Stage 1 kế | S3 cùng chiều tốt, Q4 0 vết mất | theo dõi trên lô thật | Andy quyết (§6) | 0 | −4…−5 % thao tác ngay |
| **Đ8** | **Thống nhất quy ước cỡ box** giữa thước và máy: vẽ lại thước theo REF-016 (ALN-197, máy điền sẵn) và / hoặc báo P / R tách **ảnh có vết / ảnh trống** | box người Q4 to 1,6–1,9× pilot, box máy ngắn ~3× → IoU thấp dù đúng chỗ (§3.4 H3) | cỡ box người theo tập · P / R @IoU theo nhóm ảnh · R tâm | Đ1 (tách nhóm ảnh làm ngay trong EXP-062) | CPU; vẽ lại thước do máy điền sẵn | số P / R @IoU phản ánh đúng chất lượng; so pilot ↔ Q4 công bằng |
### 5.1 Kế hoạch thử nghiệm Đ2 (ghi theo Andy 09/11 — làm ngay sau khi tổng hợp báo cáo; ALN-217 · CT-026)
**Vì sao Đ2 chưa được làm:** EXP-049 / 050 / 051 đã thêm 12–13 vết chưa vẽ nhưng **vẫn dùng lớp pilot bản cũ** như `p23` (9 ảnh crushed khác định nghĩa QĐ 138) và **chỉ chấm qua pipeline B0**. Đ2 khác ở 2 điểm: lớp theo QĐ 138 · chấm ở **đầu ra detector (C0b)** cạnh B0.
| Mục | Nội dung |
|---|---|
| Giả thuyết (một) | RF chấm thấp vết thật (nhất là crushed — EXP-060: 11 / 18) vì học nhãn lớp cũ; sửa lớp theo QĐ 138 → điểm RF của vết thật tăng, tách khỏi rác tốt hơn |
| Dữ liệu train | pilot 23 ảnh (bỏ P17 / P19 — QĐ 114) nhãn khoá `pilot_t11_khoa_20261105_qd138.json` + 12–13 vết chưa vẽ (`may_andy_xac_nhan`); không L01 (EXP-051: L01 không phải nguyên nhân chính); không E2 · E3 · Q4 · `_09` · `_14` |
| Công thức | y hệt `p23_hydro1` (RFDETRSmall · khởi tạo Hydro 1 lớp · đầu 4 lớp · ô 512 / 10 % · 15 epoch · checkpoint cuối) — chỉ đổi nhãn, không đổi gì khác |
| Chạy | **OOF pilot 5 fold × 3 seed** (bắt buộc — Q4 không có crushed) + **Q4: train cả pilot × 3 seed** |
| Chấm | C0b đường cong theo ngưỡng (đầu ra detector) · B0 · S3; điểm RF trên 18 vết EXP-060; R tâm / R@0,3 / P@0,3 theo lớp; tách ảnh có vết / ảnh trống (Đ8); so `p23` cùng cách chấm |
| Kết luận | luật A / B / C / D (EXP-062 §2.6 đề xuất); Δ ghép cặp, cụm theo video; seed báo riêng |
| Thời gian máy (V1, từ EXP-051 ~500 s / lượt · EXP-061 suy luận ~15 phút) | train Q4 ~25 phút · OOF pilot ~1,5–2 giờ · suy luận + chấm ~20 phút → **~2–2,5 giờ**, chạy qua đêm được |
| Thời gian tới kết quả | README ~30 phút → Andy duyệt → test + code ~1 giờ → máy ~2–2,5 giờ → báo cáo + sổ cái ~30 phút ≈ **1 ngày làm việc** |
| Chi phí | 0 USD, GPU máy Andy (QĐ 201) |
| Cách chạy — **Andy chọn** | (a) sau EXP-062 (đúng thứ tự "tìm lỗi gốc trước", chậm ~½ ngày) · **(b) song song EXP-062** (Claude đề xuất: Đ2 một giả thuyết, không thêm rule — không trái QĐ 209; EXP-062 vẫn dùng để đọc kết quả Đ2) |

Không đề xuất: thêm bộ lọc rác mới · train thêm với vài ảnh không sửa nhãn · tối ưu prompt GPT (QĐ 201 không gọi GPT) — đã thử, lợi nhỏ hoặc âm (§3.3).

## 6. Chốt checkpoint (đề xuất — Andy quyết)
| Hạng mục | Đề xuất | Lý do |
|---|---|---|
| **Model** | **`p23_hydro1_s0`** (`runs/ALN-EXP-027/models/p23_hydro1_s0`, đang trong `stage1_nhap.yaml`) | 3 lượt train lại (p33 · p33ak · p23ak) không thắng qua B0; ở ngưỡng theo box ngang nhau → không có lý do đổi |
| **Cấu hình mốc đo** | **B0 = `stage1_nhap.yaml` hiện hành** (U2 · gate 0,3 · IoMin 0,5 · top-7 · lọc dải cáp 8 px · gộp 0,5 sợi) | là cấu hình đã khoá (QĐ 131 + 164), mọi số so sánh 08–09/11 dùng nó |
| **Ứng viên** | **S3** (RF ≥ 0,10 + U2 giữ RF) | cùng chiều tốt ở 2 tập, Q4 0 vết mất, nhưng KTC chạm 0 → mức "tín hiệu tích cực, chưa đủ bằng chứng"; dùng tạm = quyết định riêng của Andy (rủi ro thấp) |
| **Mốc tiến độ** | ghi **CKP-20261109**: pilot 4,63 / Q4 4,19 thao tác · P@0,3 0,328 / 0,159 · R tâm 0,737 / 0,770 | mọi EXP sau so với mốc này + điểm xuất phát ① |

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Báo cáo này **không** dùng số chấm trên E3; pilot và Q4 cùng ~15 video → mọi số chỉ có giá trị chẩn đoán, chưa phải xác nhận trên video mới.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.3 | 2026-11-09 | Andy "ghi vào note và kế hoạch thử nghiệm trong báo cáo. sẽ làm ngay sau khi tổng hợp báo cáo": §5.1 kế hoạch thử nghiệm Đ2 (giả thuyết · dữ liệu · công thức · chấm · thời gian · cách chạy a / b chờ Andy) · ALN-217 · CT-026 · Word v1.3 |
| v1.2 | 2026-11-09 | Andy "trả lời các câu hỏi phân tích tìm phương án cải tiến precision recall… ghi ngay phần trên vào báo cáo": §3.4 hỏi đáp H1–H4 (thước đổi gì · dòng thời gian precision · pilot vs Q4 khác gì — đếm V0 từ tệp khoá · E3 chưa chấm với B0) · §3.5 bảng đòn bẩy P / R · Đ8 thống nhất quy ước cỡ box · Word v1.2 |
| v1.1 | 2026-11-09 | Andy "báo cáo file word có đủ hình ảnh biểu đồ minh hoạ và đề xuất cải tiến tiếp": thêm 7 hình (đóng góp từng bước · gộp theo mức · phiên 30 · đường đánh đổi · vết chỉ GPT · tổn thất từng bước · khoảng cách tới đích) · §5 viết lại thành bảng 7 đề xuất Đ1–Đ7 (giả thuyết · cách đo · phụ thuộc · chi phí · kỳ vọng) · bản Word `ALN-RPT-035_TONG_KET_CAI_TIEN_v1.1.docx` |
| v1.0 | 2026-11-09 | Bản đầu theo yêu cầu Andy phiên 31 |
