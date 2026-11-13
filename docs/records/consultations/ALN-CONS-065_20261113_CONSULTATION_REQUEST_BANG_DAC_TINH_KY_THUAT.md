# ALN-CONS-065 — Phiếu yêu cầu tư vấn: BẢNG ĐẶC TÍNH KỸ THUẬT lỗi cáp (REF-018 V2 · BANG_CHINH) — dùng để giải scratch mảnh nhỏ · precision thấp · vùng dày đặc lẫn lớp · định nghĩa lỗi chưa có ngưỡng trên LineVue
ID: ALN-CONS-065 | Version: v0.8 | Status: DRAFT — chờ Andy xem trước khi gửi | Date: 2026-11-13
Loại: PHIẾU YÊU CẦU
Liên quan: [ALN-REF-018 V2](../references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx) sheet `BANG_CHINH` · `configs/tieu_chuan_ky_thuat.yaml` · `src/autoline/tieu_chuan.py` · EXP-064 / 094 / 095 / 096 / 097 / 098 / 099 / 100 · [KHAO_SAT_SCRATCH_HYDRO](../Andy_Note/KHAO_SAT_SCRATCH_HYDRO/README.md) · [ALN-RPT-042](../reports/ALN-RPT-042_20261112_MEETING_Y_CHINH/README.md) (chỉ số hiện hành) · [ALN-RPT-038 §9b–9d](../reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) · QĐ 107 / 119 / 217 / 259 / 261 / 262 / 265 / 266 / 267 · ALN-278 / 282 / 287
Nguồn được hỏi: GPT · Copilot · Grok (đề xuất) — nguyên văn trả lời lưu ở `ALN-CONS-065/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 43 (13/11): Tin #1258 "viết consultation request cho bảng đặc tính kỹ thuật. ghi rõ mục đích ý nghĩa mong đợi, cập nhật báo cáo thử nghiệm và đã làm được những gì, phân tích những khó khăn trở ngại đang gặp phải, các đề xuất hiện nay và cần tranh luận tư vấn chi tiết gì?"
     · Tin #1259 "kế hoạch thử nghiệm tìm tất cả đặc tính nổi bật từng defect này đã có đính kèm vào"
     · Tin #1260 "mục đích của kế hoạch thử nghiệm là giải quyết mảnh nhỏ scratch khó của LineVue, precision thấp, mix vùng dày đặc, định nghĩa defect chưa có ngưỡng … tìm cách tăng các chỉ số phải ghi rõ"
     Cách gửi (CLAUDE.md, Andy Tin #386): AI MỚI → dán ALN-REF-013 (bối cảnh dự án) trước, rồi §1. AI đã tư vấn trước → chỉ dán §1 (tự đủ). §2–§3 nội bộ, KHÔNG gửi.
     QĐ 92: phiếu KHÔNG chứa số / nhãn LineVue v1.5 (GT1 / GT2 / GT3 / VALID / train_fit). -->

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

## 2. Ghi chú nội bộ (không gửi)
- Số §1 lấy từ README EXP §5 và ALN-RPT-042 (V0); không dùng nhãn / số LineVue v1.5 (QĐ 92). Mục tiêu chỉ số ở §1.1 là **đề xuất Claude** — Andy chốt bằng QĐ sau khi có tư vấn.
- Mục tư vấn do AI đặt ra **không tự thành luật** (QĐ 107) — trả lời về → tổng hợp CONS-065 REPORT, Andy quyết bằng QĐ.
- Không giao CVAT cho Andy (QĐ 192): Q10 phải ưu tiên cách máy / review nhanh trên trang ALN-282.

## 3. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-13 | DRAFT theo Andy Tin #1258 |
| v0.2 | 2026-11-13 | Andy Tin #1259: thêm kế hoạch thử nghiệm tìm toàn bộ đặc tính nổi bật từng lớp (ALN-278) + tiến độ từng lớp · Q12 |
| v0.3 | 2026-11-13 | Andy Tin #1260: mục đích = giải A scratch mảnh nhỏ · B precision thấp · C vùng dày đặc lẫn loại · D định nghĩa lỗi chưa có ngưỡng; bảng chỉ số hiện nay → mục tiêu; sắp lại theo khung phiếu AIMS §12 (1.1–1.6); K1–K12 · P1–P9 · Q1–Q13 |
| v0.4 | 2026-11-13 | Andy Tin #1262 "bổ sung vào": §1.2 d bản nháp tốt nhất Hạng 1 (B3 chỉ RF) + phân tích box rác + 7 việc kế hoạch RPT-042 và tình trạng (chưa triển khai) · Q12 hỏi thứ tự: khảo sát đặc tính hay triển khai kế hoạch RPT-042 trước |
| v0.8 | 2026-11-13 | Andy Tin #1288 (rà số, REPORT §0A.6): đính chính R1 — "62 % vết vỡ mảnh" → 62 % số vết "đúng chỗ, sai hình" ở Q4 · R2 — "đáp án thiếu 22 % vết thật" → 22 % box bị xoá (19 / 85) là vết thật, không suy ra P thật. 3 AI đã trả lời trên v0.7 |
| v0.7 | 2026-11-13 | Andy Tin #1267–#1271 "đưa toàn bộ vấn đề cần tư vấn vào file": §1.2 f kết quả nhóm VLM + RAG truy xuất ảnh trên Hydro (bảng 7 cấu hình + F1 tính lại · 5 nhận xét · 4 điểm chưa kiểm · RAG ảnh ↔ RAG đặc tả · thứ tự) · P10 · Q14; ảnh gốc lưu `ALN-CONS-065/` |
| v0.6 | 2026-11-13 | Andy Tin #1266: §1.2 e thêm "vì sao KH-1…6 chưa làm" |
| v0.5 | 2026-11-13 | Andy Tin #1265: bổ sung §1.2 e từ ALN-RPT-044 — KH-1…6 (RPT-043) + tình trạng · việc mới còn treo · 5 điều đã học · đánh giá; Q12 nhắc KH-1…6 |
