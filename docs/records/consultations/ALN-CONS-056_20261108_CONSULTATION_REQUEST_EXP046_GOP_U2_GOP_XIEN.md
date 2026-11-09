# ALN-CONS-056 — Phiếu yêu cầu tư vấn: luật gộp box nháp (U2 làm rơi box RF-DETR đúng + gộp vết xiên) sau kết quả audit F1 của Andy (ALN-EXP-046)
ID: ALN-CONS-056 | Version: v0.2 | Status: DRAFT | Date: 2026-11-08
Loại: PHIẾU YÊU CẦU
Liên quan: [ALN-EXP-046](../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) v0.1 DRAFT (kế hoạch được hỏi) · [ALN-EXP-045](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) (kết quả Andy gán — căn cứ) · [ALN-EXP-044](../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) (gộp 0,5 sợi) · [ALN-REF-016](../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) v1.1 · [ALN-CONS-055](ALN-CONS-055_20261107_CONSULTATION_REPORT_TONG_HOP_EXP045_F1_AUDIT.md) · QĐ 161 / 164 / 166 / 170 / 171 · backlog ALN-212
Nguồn được hỏi: GPT · Copilot · Grok — nguyên văn trả lời lưu ở `ALN-CONS-056/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 28 (08/11): "VIẾT TƯ VÀN REQUEST CÓ GHI KẾT QUẢ ANDY LÀM TRÊN TEST VÀ LÝ DO RA THỬ NGHIỆM NÀY. CẦN TƯ VẤN CHI TIẾT GÌ".
     Cách gửi: AI đã tư vấn CONS-055 (GPT / Copilot) → chỉ dán §1 phiếu này (tự đủ). AI mới / phiên mới → dán ALN-REF-013 v2.0 trước rồi §1.
     §2–§3 = ghi chú nội bộ, KHÔNG gửi. Hình đính kèm (tuỳ chọn) liệt kê ở §1.2g. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI)
Ai soạn: Claude AutoLine, theo yêu cầu chủ dự án (Andy): *"viết tư vấn request có ghi kết quả Andy làm trên test và lý do ra thử nghiệm này. cần tư vấn chi tiết gì"*.

### 1.1 Mục đích: chúng tôi muốn gì
Mục tiêu dự án là **giảm công người gán nhãn**. Máy vẽ sẵn box vết trên ảnh cáp điện, người chỉ xoá, kéo sửa hoặc vẽ thêm. Thước đo chính là **số thao tác người trên mỗi ảnh**, kèm precision (P) và recall (R) ở IoU 0,3.

Người gán vừa rà tay 147 ô ảnh để tìm vì sao máy sai (thử nghiệm audit F1, kết quả ở §1.2c–e). Kết quả cho thấy một phần lỗi **không do model mà do bước gộp box sau model**. Vì vậy chúng tôi soạn thí nghiệm kế tiếp ALN-EXP-046 để sửa bước gộp (§1.5). Chúng tôi cần bạn:
- (a) phản biện **lập luận** đi từ kết quả audit đến thí nghiệm này: có đúng chỗ chưa, có đáng làm lúc này không;
- (b) phản biện **thiết kế**: các biến thể, tham số, tiêu chí, cỡ mẫu, rủi ro chọn quá khớp;
- (c) cho **chi tiết kỹ thuật cụ thể**, xem câu hỏi ở §1.6.

### 1.2 Hiện trạng: đã có gì (số V0 = đọc / chạy thật trên máy)

**a) Bài toán.** Ảnh cáp trung / cao thế LineVue chụp gần. Trong ảnh, cáp chạy gần dọc, sợi nghiêng khoảng −12…−16°. Có 3 loại cáp, bề rộng 1 sợi đo theo video: A 69 px · B 56 px · C 44 px. Vết rất mảnh: rộng trung vị 25 px (≈ 0,3 sợi), dài trung vị 144 px. Box là box thẳng (x, y, w, h), một lớp "vết"; người gán lớp sau.

**b) Pipeline nháp hiện hành (cấu hình khoá `stage1_nhap.yaml`), theo thứ tự:**
1. Tìm dải cáp (Qwen + SAM 3, mask).
2. Hai nguồn box:
   - **G** = GPT v2.3 zero-shot, 1 lượt. Không có điểm tin cậy.
   - **R** = RF-DETR Small 1 lớp, khởi tạo từ dữ liệu Hydro-Québec rồi học 23 ảnh LineVue (pilot). Ngưỡng điểm 0,3, NMS, top 7.
3. **Gộp G ∪ R, luật "U2":** gán điểm GPT = 2,0, điểm RF = 1,0 − thứ hạng × 0,001, xếp giảm dần. Duyệt lần lượt; box nào có IoMin ≥ 0,5 với một box đã giữ thì bị bỏ. IoMin = diện tích giao / diện tích box **nhỏ hơn**. Hệ quả: GPT luôn thắng, và **box RF to chứa trọn một mảnh GPT nhỏ có IoMin = 1 nên bị bỏ**.
4. Lọc: giữ box có tâm nằm trong mask dải cáp giãn 8 px.
5. **Gộp vết dài** (thêm 07/11, luật người vẽ "khe < 0,5 sợi thì cùng 1 box"). Hai box được gộp thành box bao khi đủ 2 điều kiện, lặp tới khi ổn định:
   - **chồng theo trục ngang ≥ 50 % bề rộng box hẹp hơn**;
   - khe theo trục dọc cáp ≤ 0,5 × bề rộng sợi.

   Chuỗi A–B–C đều có khe nhỏ thì gộp hết thành 1 box.

**c) Số trên thước Q4.** Q4 = 30 ảnh LineVue, 55 vết người vẽ, 3 seed RF-DETR. Không dùng để chọn cấu hình.

| Nháp | P @ 0,3 | R @ 0,3 | P @ 0,5 | R @ 0,5 | R ghép tâm | Box / ảnh | Thao tác / ảnh (kéo · **xoá** · vẽ thêm) |
|---|---|---|---|---|---|---|---|
| chưa gộp vết dài | 0,113 | 0,388 | 0,049 | 0,170 | 0,818 | 6,38 | 5,91 (0,79 · **4,79** · 0,33) |
| + gộp 0,5 sợi (hiện hành) | **0,148** | **0,424** | 0,055 | 0,158 | 0,776 | 5,33 | **4,90** (0,64 · **3,84** · 0,41) |

Mức 0,5 sợi được chọn trên pilot (RF-DETR out-of-fold) trong lưới 0 / 0,5 / 1 / 1,5 / 2 sợi. Q4 chỉ chấm 1 lần, cho thao tác giảm −17 %.

**d) Audit F1 — Andy gán tay, 07–08/11 (ALN-EXP-045).**

*Thiết kế.* Trang gán mù nguồn, ảnh cắt quanh từng ô, 2 lượt:
- lượt 1: "vùng này có vết thật không", chưa thấy box;
- lượt 2: thấy box người (xanh lá) + máy (xanh dương), chọn nguyên nhân + ghi chú tự do.

Chọn ô theo video, seed 0. **147 ô:**

| Nhóm | Là gì | Ô |
|---|---|---|
| A | box máy không khớp nhãn pilot | 40 |
| B | box người duyệt đã xoá ở lô Stage 1 L01 | 10 |
| C | box máy bị tính "xoá" trên Q4 | 35 |
| E | FN: box người không có box máy khớp @ 0,3 | 25 |
| F+ | đối chứng dương: box máy đã khớp | 15 |
| F− | đối chứng âm: vùng dải cáp không có box người lẫn máy | 10 |
| G | vùng dải cáp ngẫu nhiên | 12 |

Tiêu chí T1–T7 và luật kết luận 3 trạng thái **chốt trước khi chạy**.

*Kết quả chính* (lần chạy cuối, sau khi người gán làm rõ 3 nhãn — ghi minh bạch ở dưới bảng):

| Mục | Kết quả |
|---|---|
| Box máy bị "xoá" (A + B + C, n = 85) | **rác thật 35 (41 %)** · **thước thiếu** (vết thật, người chưa vẽ) **19 (22 %)** · bất định 14 · **lỗi hình học** (vết thật nhưng box lệch / trùng / phủ nhiều vết / mảnh vỡ) **9 (11 %)** · vết đúng 8 |
| Thước thiếu theo nguồn | A 12 / 40 = **30 %** · B 1 / 10 · C 6 / 35 = 17 % · gộp 19 / 85 = 22 % (KTC 95 % theo video 0,13–0,33) → luật T3 kích hoạt |
| Rác thật lớn nhất | **bụi / bẩn / mốc đen 42,9 %** (đặc trưng LineVue, Hydro không có) |
| **FN (E, n = 25)** | **"máy lệch" 17 (68 %)** · vết mờ 4 · không phải vết 3 · bất định 1. Ghi chú trên ô FN: **thước vẽ rộng 9** · **vùng dày đặc 4** · **gộp xiên 3** |
| Đối chứng | F+ 15 / 15 có vết · F− 8 / 10 không vết (ngưỡng 80 %) · B: 2 / 10 người đã xoá nhưng thật ra có vết |
| Thẻ ghi chú (đếm ô) | thước rộng 17 · nhỏ dưới ngưỡng 16 · mốc 12 · mòn nhẹ 9 · vùng dày đặc 7 · vết dọc biên 6 · cáp oxy hoá 5 · gộp xiên 3 · … |
| **Kết luận theo luật khoá trước** | **GT AUDIT REQUIRED**: thước Q4 / E3 phải rà / vẽ lại theo protocol mới trước khi dùng làm thước so sánh chính |

*Đọc số này thế nào (điều chúng tôi rút ra, cần bạn kiểm).* Precision thấp hiện nay **không chủ yếu do detector sinh box rác**:
- Rác thật là **35 / 85 = 41 %**. Kể cả khi cả 14 box "bất định" cũng là rác, tỉ lệ chỉ lên **58 %**.
- **36 / 85 = 42 %** box bị "xoá" thật ra **có vết thật**.
- → Precision và số lần "xoá" đo trên thước hiện tại **bị thước kéo xuống**: thước thiếu vết, và vẽ rộng (thẻ `gt_rong` **17 ô**: 9 ô FN · 6 ô box máy).
- Đây là mẫu sơ bộ, 1 người gán. Chúng tôi **không** ngoại suy thành một con số precision "thật".

*Các trường hợp chưa có định nghĩa / ngưỡng* (ảnh có đánh số; nhận xét của người gán):
- **F118**: mòn sáng nhẹ · vệt sáng nhẹ · bề mặt thô → "cần ngưỡng, dưới ngưỡng thì không phải lỗi".
- **F147**: abrasion (mài mòn, mảng sáng). Khác scratch, khác crushed (bị ấn biến dạng).
- **F120**: 1 scratch thật nằm cạnh 4 chấm đen bụi / mốc. Máy bắt cả hai loại.
- **F141**: **scratch đứt quãng** nằm cạnh **vệt đen dọc biên cáp** (vệt đen không phải lỗi).

Thẻ ghi chú nhiều nhất trên box máy: "vết nhỏ dưới ngưỡng nhìn" 15 · "chấm mốc đen" 9 · "mòn sáng nhẹ" 7. Người gán nhận xét: máy bắt được vết rất nhỏ; cái thiếu là **luật nói vết nào là lỗi**. Chuẩn lớp có ngưỡng đang làm riêng, ngoài phạm vi phiếu này.

*Chưa biết (quan trọng cho luật gộp):* các box rác thật, nhất là bụi / mốc, do **GPT hay RF-DETR sinh ra**. Lượt audit không ghi nguồn box.

*Minh bạch.* Ở lần chạy đầu, F− chỉ đạt 7 / 10, kết luận là INCONCLUSIVE. Sau đó người gán xem lại và làm rõ 3 nhãn: 2 ô thành "bất định", 1 ô biến màu bề mặt thành "không phải lỗi". Kết quả thành GT AUDIT REQUIRED. **Việc sửa xảy ra sau khi đã thấy số.** Bản CSV gốc giữ nguyên.

Giới hạn khác:
- 49 / 147 ô bị sửa tầng 1 theo ghi chú: phần lớn vì hướng dẫn lượt 1 ban đầu của chúng tôi sai (người gán chấm cả ảnh cắt thay vì vùng giữa), cộng các ô làm rõ nhãn ở trên. Trước khi sửa, "rác thật" chỉ có 6 / 85.
- Bài đo gán lặp mù 25 ô (đo độ nhất quán người) chưa làm, sẽ làm sau ≥ 48 giờ.

**e) Bằng chứng riêng cho bước gộp (lý do ra EXP-046).**
1. **Ca F060 (1 ảnh Q4, đọc dự đoán đã lưu).** Thước là vết mảnh 29 × 145 px. RF-DETR thô có box **hạng 1 / 130, điểm 0,537, IoU 0,79 với thước**, tức máy đã tìm đúng cả vết. Đầu ra cuối chỉ còn 3 mảnh nhỏ (IoU tốt nhất 0,20), nên bị chấm FN.
   - Đọc code thì cơ chế khả dĩ là bước 3: mảnh GPT nằm trong box RF → IoMin = 1 → box RF bị bỏ.
   - **Chưa chạy từng bước để xác nhận; mới thấy 1 ca.**
2. **3 ô FN ghi chú "gộp xiên".** Người vẽ 1 box cho cả vết, vì các đoạn cách nhau < 0,5 sợi. Máy có các đoạn nhưng **không gộp vì vết chạy xiên theo sợi**: 2 đoạn lệch ngang nhau nên không đủ "chồng ngang ≥ 50 %".
3. **FN "máy lệch" 17 / 25.** Phần lớn gắn với thước vẽ rộng / gộp và vùng dày đặc, tức là lỗi quy ước hình học chứ không phải máy mù. Riêng 6 ô có box máy đúng vết nhưng nằm gọn trong 1 box thước dài.
4. **Protocol vẽ box v1.1 (duyệt 08/11)**, đã thêm các luật:
   - V6c: khe đo **theo hướng vết** (vết xiên đo dọc vết);
   - V6b: scratch đứt quãng thì nhiều box;
   - V3b: khác lớp trên cùng vết thì 2 box;
   - V8: vùng dày đặc li ti thì 1 box vùng, chấm kiểu `iscrowd`;
   - V9: box ôm sát vết.

   Bước gộp hiện hành chưa theo V6c.

**f) Đã thử / đã chọn trước đây (kế hoạch gốc).**
- **Cách nháp.** Cold start là GPT zero-shot + người chốt; RF-DETR Hydro là ứng viên, không phải nguồn chính bắt buộc. Luật U2 đã được chọn ở thí nghiệm trước (EXP-023 / 032) theo tiêu chí lúc đó: **khi chưa có gộp vết dài và còn chấm IoU 0,5**.
- **Không làm.** Chưa ai thử biến thể U2 cho RF thắng, và chưa thử gộp theo góc sợi.
- **Không dùng.** Nhãn LineVue phiên bản cũ của dự án trước bị khoá, không dùng làm thước / train.

**g) Hình đính kèm (nếu gửi được).**
- `bc1_ba_khoi.png`: 85 box "xoá" chia thành rác thật / vết thật (3 dạng) / bất định.
- `bc2_thuoc_thieu_theo_nguon.png`: thước thiếu theo nguồn A / B / C, có KTC.
- `bc3_pareto_rac.png`: nguyên nhân rác thật (bụi / mốc 43 %).
- `F118` · `F120` · `F141` · `F147`: các ca chưa có định nghĩa / ngưỡng (xem trên).
- `f1_tong_hop.png`: 3 khối box xoá · Pareto rác · thước thiếu theo nguồn.
- `F082_xuoc_day_dac_1box_6box.png`: 1 box thước chứa ≥ 6 box máy đúng vết.
- `F146_dai_dien_mix_day_dac_may_tach_tot.png`: vùng dày đặc, máy tách từng vết tốt hơn thước.
- `F142_dai_dien_day_dac_li_ti.png`: vết li ti dày đặc.

### 1.3 Vấn đề: đang phân vân gì
**Điều chưa chắc / rủi ro:**
- **R1.** Giả thuyết "U2 làm rơi box RF đúng" mới có **1 ca**. Có thể hiếm, khi đó sửa không đáng.
- **R2.** **Thước Q4 vừa bị audit kết luận cần rà lại**, vì 22 % box "xoá" thật ra là vết người chưa vẽ, và có thước vẽ rộng. Chấm luật gộp trên thước này có thể **thưởng nhầm** cho cách gộp giống thói quen vẽ rộng cũ. Điều đó đi ngược protocol v1.1 (box ôm sát, đứt quãng thì nhiều box).
- **R3.** Pilot chỉ 23 ảnh. Chọn 1 trong 4 biến thể trên pilot có thể chỉ là nhiễu. Ngưỡng "giảm ≥ 0,1 thao tác / ảnh" là chúng tôi đặt, chưa có cơ sở đo.
- **R4.** Tham số gộp xiên (góc sợi ± 20°, khe 0,5 sợi theo hướng nối tâm) do chúng tôi đặt, **chưa đo**:
  - có thể gộp nhầm 2 vết song song trên 2 sợi kề nhau;
  - có thể gộp nhầm 2 vết khác lớp (trái V3b);
  - có thể gộp nhầm các chấm trong vùng dày đặc thành box dài;
  - có thể nối scratch đứt quãng với vệt đen dọc biên hoặc chấm bụi bên cạnh (ca F141, F120). Detector chỉ có 1 lớp nên luật gộp **không biết lớp**.
- **R5.** GPT không có điểm tin cậy, nên mọi luật "ai thắng" giữa G và R đều phải dựa trên điểm RF + hình học. Ngưỡng RF 0,5 cho U2r là chọn tay.
- **R7.** **Tập dùng để chọn biến thể (pilot) lại có thước thiếu nhiều nhất (30 %).**
  - Biến thể nào bỏ nhiều box hơn sẽ trông như "ít phải xoá hơn", kể cả khi box bị bỏ là vết thật người chưa vẽ.
  - Thước vẽ rộng thì thưởng cho gộp mạnh.
  - Hai thiên lệch này ngược chiều nhau, chưa biết bên nào thắng.
- **R8.** Chưa biết rác thật (bụi / mốc 43 %) đến từ GPT hay RF. Vì vậy chưa biết U2 (GPT thắng) hay U2r (RF thắng) sẽ giữ lại nhiều rác hơn.
- **R6.** Thứ tự công việc: có nên làm EXP-046 **trước** khi rà / vẽ lại thước (việc đã có kế hoạch, cần ~1–2 giờ người), hay đợi thước mới?

**Cần tư vấn cụ thể:** §1.6.
**Ngoài phạm vi:** chọn model detector khác, prompt GPT mới, chuẩn lớp. Các việc này có thí nghiệm riêng.

### 1.4 Hướng chúng tôi đề xuất + chỗ cần chi tiết hơn (các hướng ngang nhau, chưa chọn)
| Phương án | Mô tả | Ưu | Nhược |
|---|---|---|---|
| A | Chạy EXP-046 đủ 3 bước ngay: chẩn đoán → chọn biến thể trên pilot → Q4 1 lượt (chỉ mô tả hướng) | nhanh, 0 USD, không GPU, chỉ dùng dự đoán đã lưu | Q4 đang nghi; chọn trên 23 ảnh |
| B | Chỉ chạy **bước chẩn đoán** (đếm box RF ≥ 0,5 bị U2 bỏ, bao nhiêu khớp thước) ngay; chọn biến thể **sau khi** có thước vẽ lại | không chọn trên thước nghi; vẫn biết cỡ vấn đề | chậm hơn vài ngày |
| C | Thay luật tay bằng **hợp nhất có điểm** (vd Weighted Boxes Fusion, hoặc gán GPT một điểm hiệu chỉnh từ dữ liệu thay 2,0 cố định) | có cơ sở hơn "GPT luôn thắng" | thêm tham số; GPT không có điểm |
| D | Bỏ gộp U2, đưa **GPT thành bộ xác minh** box RF (có / không vết) thay vì nguồn box song song | giải quyết tận gốc xung đột | đổi kiến trúc nháp; tốn tiền GPT; cần thí nghiệm riêng |

Cần bạn làm rõ: phương án nào hợp lý với số liệu trên, và **vì sao** (hay kết hợp).

### 1.5 Kế hoạch thử nghiệm đang soạn (ALN-EXP-046 v0.2 DRAFT): nhờ phản biện
- **Câu hỏi cần số:**
  - (1) U2 bỏ bao nhiêu box RF điểm ≥ 0,5, bao nhiêu trong đó khớp thước @ 0,3?
  - (2) Gộp xiên có giảm thao tác / ảnh mà không giảm R không?
- **Bước chẩn đoán** (chỉ đếm, không chọn), thêm sau audit:
  - (b) **truy nguồn** 85 box đã audit: khớp toạ độ với dự đoán thô GPT / RF, box sinh ra do gộp ghi là "gộp" → bảng nhãn audit × nguồn;
  - (c) với từng biến thể: bao nhiêu box audit "vết thật" bị bỏ, bao nhiêu box audit "rác thật" bị gộp vào box vết.
- **Biến thể.** Tất cả đều sau lọc dải cáp và gộp vết dài 0,5 sợi.

  | Mã | Gộp G ∪ R | Gộp vết dài |
  |---|---|---|
  | U2 (đường cơ sở) | như hiện hành | như hiện hành |
  | U2r | như U2, trừ: box RF điểm ≥ 0,5 chứa box GPT (IoMin ≥ 0,5) → **giữ box RF, bỏ mảnh GPT** | như U2 |
  | U2x | như U2 | hiện hành **+ gộp xiên**: 2 box có đường nối tâm lệch ≤ ± 20° so với góc sợi đo trên ảnh, khe theo hướng nối tâm ≤ 0,5 sợi → gộp; không đo được góc → không gộp xiên cho ảnh đó |
  | U2rx | U2r | U2x |
- **Dữ liệu:** chỉ dự đoán đã lưu; không train, không gọi GPT, 0 USD.
  - Pilot 23 ảnh, RF-DETR out-of-fold seed 0 / 1: chọn biến thể.
  - Q4 30 ảnh × 3 seed: đọc **1 lần**.
- **Đơn vị:** box (chẩn đoán) · ảnh (thao tác).
- **Chấm:** ghép 1–1 @ IoU 0,3 là số chính, kèm @ 0,5 và ghép tâm. Thao tác / ảnh = kéo sửa + xoá + vẽ thêm, luật đếm giống thí nghiệm gộp 0,5 sợi.
- **Tiêu chí (chốt trước):**
  - **G1:** ≥ 1 ca ngoài F060 → giả thuyết xác nhận.
  - **G2 (pilot):** đạt khi đủ cả ba điều kiện:
    - thao tác / ảnh giảm ≥ 0,1 so U2;
    - R @ 0,3 giảm ≤ 0,02;
    - **(G2c)** số box audit "vết thật" bị bỏ **không tăng** so U2.

    Nhiều biến thể đạt thì chọn ít thao tác nhất. Chênh < 0,1 thì chọn biến thể ít thay đổi hơn. Không biến thể nào đạt thì giữ U2.
  - **G3 (Q4):** báo P / R / thao tác, KTC 95 % bootstrap theo video.
  - **G3b (mô tả):** chấm hiệu chỉnh theo audit.
    - Box máy trùng box audit "vết thật" thì không tính là xoá / FP.
    - Box "bất định" tính theo 2 cách → báo **khoảng** cho P và thao tác / ảnh.
    - Chỉ ~85 box có nhãn audit, nên ghi kèm số box được hiệu chỉnh.
  - **Kết luận:** ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE (KTC Q4 chồng 0).
- **Test trước code:**
  - U2r giữ box RF ≥ 0,5;
  - U2 cũ không đổi khi không có RF ≥ 0,5;
  - gộp xiên gộp 2 đoạn chéo theo góc sợi, **không** gộp 2 vết song song khác sợi.
- **Chi phí:** CPU vài phút; người 0 giờ.

### 1.6 Câu hỏi + khuôn trả lời
**Về lập luận từ kết quả audit:**
- **Q1.** Từ số §1.2d–e, việc ưu tiên sửa **bước gộp** có hợp lý không, khi rác thật (41 %) và thước thiếu (22 %) lớn hơn nhiều lỗi hình học (11 %)? Hay nên dồn sức vào mẫu âm khó bụi / mốc và vẽ lại thước trước?
- **Q2.** FN "máy lệch" 17 / 25 phần lớn gắn với thước vẽ rộng. Cách tách "lỗi do luật gộp của máy" khỏi "lỗi do thước vẽ rộng" mà **không cần vẽ lại thước** là gì? Có chỉ số nào không phụ thuộc quy ước vẽ: ghép tâm, tỉ lệ phủ vết, IoU trên mask vết?
- **Q3.** Với kết luận GT AUDIT REQUIRED, có nên chấm EXP-046 trên Q4 hiện tại không? Nếu có, nên báo thế nào để không bị hiểu là kết quả chính?

**Về luật U2 / U2r:**
- **Q4.** "Box to chứa mảnh nhỏ": giữ box to hay giữ các mảnh? Nên quyết theo **điểm**, theo **độ phủ** (mảnh phủ bao nhiêu % box to), hay theo **mật độ vết** (vùng dày đặc → box vùng, theo V8)? Có tài liệu / thực hành chuẩn cho hợp nhất 2 detector khi 1 nguồn **không có điểm tin cậy** không?
- **Q5.** Ngưỡng điểm RF 0,5 cho U2r nên chọn thế nào cho có cơ sở, với chỉ 23 ảnh pilot: quét lưới, hiệu chỉnh điểm, hay cố định?
- **Q6.** So với Weighted Boxes Fusion / Soft-NMS / gộp theo cụm: phương án nào hợp với box vết mảnh, dài, nghiêng? Có lý do kỹ thuật để **không** dùng chúng ở đây không?

**Về gộp xiên:**
- **Q7.** Đo "khe theo hướng vết" cho box thẳng (không xoay) thế nào cho đúng: khoảng cách giữa 2 box theo trục góc sợi, khe giữa 2 đoạn thẳng nối tâm, hay chuyển sang box xoay (OBB) trước rồi mới gộp?
- **Q8.** Dung sai góc ± 20° và khe 0,5 sợi có hợp lý không? Nên **đo phân bố** (góc giữa các đoạn cùng vết người vẽ, khe giữa các đoạn) trên box người để đặt tham số không? Đo trên bộ nào để không rò?
- **Q9.** Làm sao chặn gộp nhầm 2 vết song song trên 2 sợi kề, 2 vết khác lớp, và các chấm trong vùng dày đặc? Có nên thêm điều kiện bề rộng tương đương, hay giới hạn số đoạn trong 1 chuỗi?

**Về thiết kế thí nghiệm:**
- **Q10.** Chọn 1 trong 4 biến thể trên 23 ảnh (2 seed): rủi ro chọn quá khớp bao nhiêu? Có nên giảm còn 2 biến thể, hay chạy **từng luật riêng** (U2r, rồi U2x) thay vì lưới 2 × 2?
- **Q11.** Ngưỡng G2 "giảm ≥ 0,1 thao tác / ảnh" và "R giảm ≤ 0,02": nên đặt theo nhiễu đo được (bootstrap seed / ảnh trên pilot) thay vì số cố định không? Cách làm cụ thể?
- **Q12.** Chỉ số thao tác / ảnh đếm "kéo sửa · xoá · vẽ thêm" như nhau. Có nên gán trọng số theo thời gian thao tác (vd vẽ thêm tốn hơn xoá) không? Nếu có thì nguồn số nào?
**Về hệ quả của audit lên thí nghiệm này (thêm ở v0.2):**
- **Q14.** Chúng tôi đọc kết quả audit là "precision thấp **không chủ yếu** do detector sinh rác; thước kéo P xuống" (rác thật 41–58 %, vết thật 42 %). Cách đọc này có đúng với mẫu 85 box, 1 người gán không? Cần thêm bằng chứng gì trước khi dùng nó để quyết thứ tự việc (vẽ lại thước → âm khó → luật gộp)?
- **Q15.** Tập chọn biến thể (pilot) có thước thiếu 30 %. Chấm hiệu chỉnh theo audit (G3b) và điều kiện G2c có đủ để bù không? Hay **không nên chọn biến thể nào** trước khi có thước vẽ lại? Có cách chấm nào ít phụ thuộc thước thiếu / vẽ rộng hơn (ví dụ chỉ chấm trên box đã audit, hoặc chỉ số "box vết thật bị bỏ")?
- **Q16.** Nếu truy nguồn (b) cho thấy rác bụi / mốc chủ yếu do một nguồn (GPT hoặc RF), luật gộp nên đổi thế nào: ưu tiên nguồn còn lại, phạt nguồn đó theo vùng (biên cáp, khe sợi), hay để việc này cho bước lọc sau detect / mẫu âm khó?
- **Q17.** Luật gộp có nên **chờ** chuẩn lớp có ngưỡng (vết nào là lỗi: F118, F120, F141, F147), vì gộp phụ thuộc vào cái gì được tính là vết? Hay gộp hình học độc lập được với định nghĩa lớp?

- **Q13.** Chọn A / B / C / D ở §1.4 (hoặc kết hợp). Kế hoạch §1.5 còn thiếu / sai gì? Bạn sẽ làm khác thế nào?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp).

**Bắt buộc:**
- Chỉ ra chỗ chúng tôi có thể đang sai: lập luận audit → EXP-046, tham số, thứ tự việc.
- Không chắc thì nói không chắc; không bịa nguồn.
- Có đề xuất tham số thì nói rõ là **số đo được** hay **số chọn tay**.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| Claude AutoLine (ý kiến độc lập, viết trước khi đọc tư vấn ngoài — sha256 `30406a1c…77`) | 2026-11-08 | [ALN-CONS-056/claude_doc_lap_truoc_tu_van_20261108.md](ALN-CONS-056/claude_doc_lap_truoc_tu_van_20261108.md) |
| Copilot | 2026-11-08 | nguyên văn [copilot_cons056_20261108.md](ALN-CONS-056/copilot_cons056_20261108.md) → [ALN-CONS-057](ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) v0.1 |
| Grok | 2026-11-08 | nguyên văn [grok_cons056_20261108.md](ALN-CONS-056/grok_cons056_20261108.md) → [ALN-CONS-057](ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) v0.2 |
| GPT | 2026-11-08 | nguyên văn [gpt_cons056_20261108.md](ALN-CONS-056/gpt_cons056_20261108.md) → [ALN-CONS-057](ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) v0.3 |

Ghi chú nội bộ: hình §1.2g ở `experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/`. Số §1.2d lấy từ `ket_qua.json` run `20261108t141015z-b6c6d5`; số §1.2c từ EXP-044 `q4_ket_qua.json` (đã trích ở CONS-053 §1.2). F060 từ EXP-045 §4.1. EXP-046 vẫn **DRAFT**; trả lời tư vấn có thể dẫn tới v0.2 trước khi Andy duyệt (QĐ 109).

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-08 | Rà theo báo cáo EXP-045 v1.0 (Andy nêu 9 điểm, "cập nhật rà lại kỹ"): §1.2d cách đọc số (rác thật 41–58 % · vết thật 42 % · `gt_rong` 17 · thước kéo P xuống) · ca chưa có định nghĩa F118 / F147 / F120 / F141 · chưa biết nguồn rác · 49 ô sửa (trước sửa rác thật 6) · R4 thêm F141 · R7 pilot thiếu 30 % · R8 nguồn rác · §1.5 theo EXP-046 v0.2 (chẩn đoán b / c · G2c · G3b) · Q14–Q17 |
| v0.1 | 2026-11-08 | Soạn phiếu (Andy phiên 28) — kết quả audit EXP-045 + lý do EXP-046 + Q1–Q13 |
