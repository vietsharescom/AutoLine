# ALN-CONS-066 — Phiếu xin tư vấn: xây đặc tính kỹ thuật lỗi cáp để hệ thống tra cứu khi detect — tách riêng hay gộp chung Hydro / LineVue / từng loại cáp?
ID: ALN-CONS-066 | Version: v0.6 | Status: DONE — đã gửi v0.5 (GPT · Grok · Copilot, 3 / 3 trả lời) — §2 rà sau tư vấn (v0.6) | Date: 2026-11-13
Loại: PHIẾU YÊU CẦU
Gửi: GPT · Grok · Copilot (đã tư vấn CONS-065 — chỉ cần tệp này, tệp tự đủ; AI mới gửi kèm ALN-REF-013)
Liên quan: ALN-CONS-065 (tư vấn trước — khung sai, xem 1.3) · CA-048 · tranh luận T24–T28 (ALN-RPT-038 §9b) · BANG_CHINH (ALN-REF-018 V2) · EXP-095 / 096 / 097 / 098 / 102–109 · QĐ 62 / 107 / 119 / 217 / 259 / 262

## 1. Phiếu yêu cầu tư vấn
Ai soạn: Claude (AutoLine), theo yêu cầu chủ dự án Andy Phan (Tin #1334–#1341)

**Đọc trước — một đoạn.** Chúng tôi muốn xây **đặc tính kỹ thuật** cho từng loại lỗi trên từng loại cáp (hình dạng, độ sâu, texture, dài / ngắn, đậm / nhạt, nhám, khoảng cách giữa các lỗi…) để **khi máy phát hiện một vùng, hệ thống tra ngay tiêu chuẩn, biết ngưỡng để phân loại, đặt tên lỗi hoặc cảnh báo rõ ràng**, và để vẽ box rõ ràng, giúp người gán nhãn tự động hoá. Câu hỏi chính: hai bộ dữ liệu Hydro và LineVue có **lỗi khác nhau** và **cáp sáng / tối khác nhau** — gộp lại thì mẫu đa dạng hơn nhưng **ngưỡng khó gộp**. Nên **tách riêng từ đầu** (đặc tính riêng, model riêng, train riêng) hay **đặc tính riêng + phần chung gộp chung**, với một model detect chung cho nhiều dạng cáp? Lần tư vấn trước (CONS-065) chúng tôi đặt sai khung — chấm theo box vẽ tay như đáp án chuẩn và đi chỉnh luật giữ / bỏ box; lần này **không hỏi việc đó**.

### 1.1 Mục đích
- Dự án (QĐ 107 / 119): giảm công + chi phí người gán nhãn lỗi cáp điện cao thế — máy điền sẵn box + lớp + mask, người chỉ xác nhận / sửa. Thước cuối = **công người / ảnh**.
- Phiếu này — chủ dự án yêu cầu (nguyên văn, Tin #1338): *"VIỆC KHẢO SÁT TÍNH CHẤT CỦA TỪNG LOẠI DEFECT Ở TỪNG LOẠI MATERIAL CÁP HAY HÌNH DẠNG ĐỌ SÂU TEXTURE, DÀI NGẮN ĐÂM ĐEN NHÁM, khoảng cách các defect ...là cần thiết để tăng nhận dạng loại lỗi cũng nhưng vẽ box rõ ràng giúp con người tự động gắn nhãn. ANDY YÊU CẦU XÂY DỰNG DẶC TÍNH KỸ THUẬ CHO CÁC TÍNH CHẤT NÀY. ĐỀ HỆ THỐNG KHI DETECT SẼ TRA CHIẾU NGAY TIÊU CHUẨN BIẾT NGƯỠNG ĐỂ PHÂN LOẠI ĐỂ PHÁT HIỆN ĐỂ ĐẶC TÊN HAY CẢNH BÁO RÕ RÀNG HƠN."*
- Dùng cho: (a) đặt tên lớp + cảnh báo khi detect · (b) quyết hình học box rõ ràng (tách / liền, cỡ) · (c) làm chuẩn thay ground truth vẽ tay · (d) khách mới ít ảnh (QĐ 259) · **(e) khi đặc tính kỹ thuật đã FINAL: tích hợp vào code của RF-DETR rồi train, để model ngày càng học giỏi hơn, chính xác hơn** — chủ dự án (nguyên văn, Tin #1339): *"ĐỂ MÔ HÌNH NGÀY CÀNG HỌC GIỎ HƠN NÂNG CAO ĐỘ CHÍNH XÁC THÌ SỬ DỤNG DẶ C TÍNH KỸ THUẬT FINAL CHO RF TÍCH HỢP VÀO CODE SAU ĐÓ TRAIN."*

### 1.2 Hiện trạng
**Hai bộ dữ liệu — tính chất khác nhau**
| | Hydro CableInspect-AD (công khai) | LineVue (khách, Kinectrics) |
|---|---|---|
| Ảnh | 4.798 khung · 3 cáp (màu / độ sáng khác nhau; cáp C2 vết trắng kiểu sơn) | 2.241 ảnh / 18 video drone; sợi rộng ~43–69 px theo loại cáp |
| Lớp | **có định nghĩa chuẩn hình ảnh + tên lớp**: 7 lớp (deposit · long scratch · crushed · welded strand · spaced · bent · broken) + mức độ | lỗi chính **scratch · deposit · crush (nghiêng về abrasion)**; lỗi phụ: **chấm đen · bóng (shadow) · đổi màu (discoloration)…** |
| Nhãn | box (+ một phần mask) do chuyên gia vẽ **theo kinh nghiệm, cảm tính mắt, tự định nghĩa** → chính xác pixel **tương đối**; ngưỡng phân loại bằng mắt cũng tương đối | **không có nhãn chuyên gia** (QĐ 62); box chủ dự án vẽ **theo cảm tính, chưa đo lường** (pilot 23 ảnh / 76 vết · Q4 30 / 55 · E3 20 / 60) |
| Khó riêng | — | **vùng scratch dày đặc, nhiều loại lỗi trộn lẫn** → người vẽ khó phân biệt đâu là một box, đâu là một lỗi |

**Đặc tính kỹ thuật đã có (BANG_CHINH, ALN-REF-018 V2)**
- 61 dòng / 9 lớp; REVIEW 27 · TẠM 21 · CHỜ REVIEW 12 · CHƯA 1 · **duyệt 0**. Cột: Hydro ngưỡng · LineVue ngưỡng · Chung (z) · Tầng · Trạng thái.
- Đo trên lõi box (70 %) ∩ dải cáp, so 6 cửa sổ nền **cùng ảnh** (z); chỉ tiêu: góc trục vết lệch hướng sợi · độ thuôn · độ nhám |Laplace| · năng lượng cạnh · L* p10 / p90 · b* · C* · tỉ lệ pixel sáng / tối · hướng vân · độ đồng hướng vân (coh) · cỡ box theo sợi · lệch viền cáp.
- Chỉ **scratch** có số LineVue (12 dòng): nhám, cạnh AUC 0,88 (box); b* 0,70; độ sáng 0,41–0,61, có chỉ tiêu **ngược chiều** giữa 2 nguồn. Ngưỡng "thấy rõ" chung (QĐ 217): tương phản (nền − vết) / nền ≥ 0,30 — chủ dự án xác nhận trên tấm kiểm 35 ô.

**Bằng chứng đã đo về gộp / tách**
| Thử nghiệm | Kết quả |
|---|---|
| EXP-095 (8 lớp, Hydro + LineVue, 665 vết) | chữ ký mỗi lớp tách tốt **trong cùng nguồn** (AUC 0,85–1,00) · **0 / 8 lớp có ngưỡng z dùng chung** được giữa 2 nguồn |
| EXP-096 (scratch, 7 lớp Hydro) | luật scratch bỏ-1-cáp P 0,58–0,71 · **nhận dạng cáp 9 / 9** · **ngưỡng riêng theo cáp P 0,78** |
| EXP-097 (chữ ký 7 lớp theo cáp) | scratch P 0,61 · bỏ-1-cáp P 0,25 → chuyển cáp kém |
| EXP-098 (luật scratch đặt trên box Hydro → box LineVue) | P 0,84 · R + báo 0,38 |
| EXP-106 (thêm số đo bảng vào bộ xếp hạng box, LineVue) | không thêm thông tin cho việc trúng / rác **không phân lớp** |
| Detector RF-DETR | train trên 23 ảnh LineVue; train lại / gộp Hydro chưa thắng (EXP-049–051 / 063) |

### 1.3 Vấn đề
1. **Gộp ngưỡng giữa nguồn / cáp thất bại** (EXP-095 / 096 / 097): cùng một lớp nhưng độ sáng, màu, texture nền khác theo cáp → ngưỡng tuyệt đối hoặc z theo nền vẫn không chuyển được.
2. **Hai nguồn có bộ lớp khác nhau** (Hydro 7 lớp chuẩn; LineVue nghiêng scratch / deposit / abrasion + lỗi phụ chấm đen, bóng, đổi màu) → một bảng chung dễ lẫn định nghĩa.
3. **Nhãn của cả hai nguồn đều vẽ bằng mắt** (Hydro chuyên gia nhưng cảm tính; LineVue chưa đo lường) → không có thước pixel chuẩn để đặt ngưỡng; LineVue thêm vùng dày đặc + lỗi trộn.
4. **CONS-065 dựng sai khung** (chấm theo box vẽ tay, chỉnh luật box) → đặc tính kỹ thuật — việc chủ dự án giao — bị gác lại (CA-048).

### 1.4 Hướng chúng tôi đề xuất (xin phản biện — chọn hoặc đề xuất khác)
| Phương án | Đặc tính kỹ thuật | Model detect | Ưu / nhược (ý kiến của chúng tôi) |
|---|---|---|---|
| **A — Tách riêng từ đầu** | bảng riêng cho mỗi nguồn / loại cáp | model riêng, train riêng | ngưỡng sạch, dễ kiểm; nhưng ít mẫu mỗi nhánh, khách mới phải làm lại từ đầu |
| **B — Đặc tính riêng + phần chung gộp chung** | tầng **chung** (định nghĩa lớp, đại lượng đo theo sợi / theo nền cùng ảnh, luật hình học) + tầng **riêng theo cáp / nguồn** (ngưỡng, hiệu chỉnh vài ảnh) | **một detector chung** (tìm vùng nghi lỗi, không chốt lớp) cho mọi cáp; **đặt tên + cảnh báo** bằng tra bảng theo cáp | dùng được mẫu đa dạng cho detector; ngưỡng vẫn đúng từng cáp; cần bước nhận dạng loại cáp (EXP-096: 9 / 9) |
| C — Gộp hết | một bảng, một model | một model | đã đo: ngưỡng không chuyển nguồn (0 / 8) |
| **D — LineVue trước, Hydro sau** (chủ dự án đề xuất, Tin #1340) | **ban đầu chỉ xây đặc tính cho LineVue** (dữ liệu khách — đích thật), tích hợp vào RF-DETR, train | model LineVue; **khi ổn định mới cho Hydro vào** (thêm mẫu / thêm lớp) | tập trung đúng khách, ngưỡng không bị lẫn nguồn; cần định nghĩa "ổn định" và cách thêm Hydro không làm hỏng LineVue |
| **E — Hydro trước, LineVue sau** (chủ dự án đề xuất, Tin #1341) | **ban đầu xây đặc tính cho Hydro** (7 lớp có định nghĩa chuẩn hình ảnh + tên lớp, nhiều nhãn chuyên gia), tích hợp vào RF-DETR, train | model Hydro; **khi ổn định mới cho data LineVue vào** | nền lớp chuẩn + nhiều mẫu. Đã đo: model Hydro **chạy thẳng** trên LineVue R tâm 0,07 (EXP-020, "không tín hiệu") · nhưng **khởi tạo từ Hydro rồi train tiếp trên 23 ảnh LineVue tốt hơn khởi tạo COCO** (EXP-027 trên E3: R tâm 0,567 vs 0,433 — model hiện hành `p23_hydro1` chính là cách này) · ngưỡng đặc tính không chuyển nguồn (EXP-095 0 / 8) |
> Chủ dự án (nguyên văn, Tin #1340): *"MỘT HƯỚNG NỮA LÀ BAN ĐẦU CHỈ XÂY DỰNG ĐẶC TÍNH CHO LINVUE VÀ TÍCH HỢP VÀO CHO RF ĐỀ TRAIN, VÀ KHI MODEL ỔN ĐỊNH THÌ CHO HYDRO VÀO."* · (Tin #1341): *"HOẶC CÓ THỂ DÙNG HYDRO TRƯỚC, SAU KHI ỔN ĐỊNH THÌ CHO DATA LINVUE VÀO"*
Chúng tôi nghiêng về **B**: *detector chung* (tìm vị trí, ít phụ thuộc ngưỡng) + *bảng đặc tính 2 tầng* (chung / theo cáp) để tra cứu khi đặt tên lớp, cảnh báo và quyết hình học box (tách / liền theo khe sợi, cỡ tối thiểu). Người quyết **vị trí + lớp** khi xây chuẩn; **luật pixel** của bảng quyết **hình học**.

### 1.5 Kế hoạch thử nghiệm
1. **Khảo sát đủ từng lớp × từng loại cáp × từng nguồn** theo quy trình chủ dự án (gom toàn bộ ảnh → người review → đo đủ → thống kê → tầng → bảng): hình dạng, dài / rộng theo sợi, độ sâu (độ tối / bóng), texture (nhám, hướng vân), đậm / nhạt, khoảng cách giữa các lỗi; bắt đầu scratch → deposit → crush / abrasion → lỗi phụ LineVue (chấm đen, bóng, đổi màu).
2. Tách mỗi chỉ tiêu thành **chung** hay **theo cáp** bằng số: chỉ tiêu giữ chiều + ngưỡng gần nhau qua các cáp → chung; ngược lại → theo cáp (bỏ-1-cáp, bỏ-1-nguồn).
3. **Nhận dạng loại cáp** tự động (đã có 9 / 9 trên Hydro) → chọn tầng ngưỡng.
4. **Hiệu chỉnh nhanh cho cáp / khách mới** bằng vài ảnh (k = 1 / 3 / 5) cho tầng theo cáp.
5. Gắn bảng vào hệ thống: detector chung → đo chỉ tiêu trên vùng → tra bảng (chung + theo cáp) → **đặt tên lớp / cảnh báo / báo người** + quyết box. Chấm bằng **công người** trên lô mới và **đoạn cáp có / không lỗi** (không chấm IoU box vẽ tay).
6. **Khi đặc tính FINAL: tích hợp vào RF-DETR rồi train lại** — vd nhãn train chuẩn hoá theo đặc tính (lớp + hình học box theo luật pixel), thêm đầu ra phụ (mức độ / thuộc tính), chọn mẫu âm khó và trọng số mẫu theo đặc tính; so model mới với model hiện hành bằng thước bước 5. Gold không bao giờ train.

### 1.6 Câu hỏi
Trả lời theo mã Q1 … Q10. Mỗi câu: **trả lời ngắn (1–3 dòng)** → lý do / bằng chứng → việc cụ thể (đo gì, bao nhiêu mẫu, ngưỡng gợi ý) → rủi ro. Ghi rõ chỗ nào là **ý kiến**, chỗ nào là **chuẩn / tài liệu có thật** (nêu tên). Không cần viết lại bối cảnh.

**Q1. Câu chính:** A (tách riêng từ đầu), B (đặc tính riêng + phần chung gộp, detector chung), C (gộp hết), **D (LineVue trước, Hydro sau)** hay **E (Hydro trước, LineVue sau)** — chọn phương án nào cho bài toán nhiều nguồn / nhiều loại cáp? Có phương án tốt hơn? Tiền lệ ngành (kiểm tra bề mặt công nghiệp, NDT, multi-domain defect detection)?
**Q2.** Tiêu chí bằng số để quyết một chỉ tiêu là **chung** hay **theo cáp / nguồn** (độ ổn định chiều, chênh ngưỡng, AUC bỏ-1-cáp…)? Ngưỡng gợi ý?
**Q3.** **Chuẩn hoá** để giảm khác biệt sáng / tối / màu giữa các cáp trước khi đo (z theo nền cùng ảnh, theo sợi, theo vùng cáp lành cục bộ, chuẩn hoá màu…): cách nào tốt nhất cho cáp kim loại sợi xoắn?
**Q4.** Danh mục đặc tính tối thiểu cho mỗi lớp (hình dạng, độ sâu, texture, dài / ngắn, đậm / nhạt, nhám, khoảng cách giữa lỗi…) — mỗi mục **đo bằng gì, đơn vị gì**; chỉ tiêu nào đo được **độ sâu** từ ảnh 2D?
**Q5.** Khi nhãn hai nguồn đều vẽ bằng mắt (độ chính xác tương đối), đặt ngưỡng thế nào cho đáng tin (vùng đo nào: box, mask, vùng pixel lệch nền; dùng người xác nhận vị trí + lớp, máy đo hình)?
**Q6.** **Bộ lớp khác nhau** giữa nguồn (Hydro 7 lớp; LineVue scratch / deposit / abrasion + chấm đen, bóng, đổi màu): gộp định nghĩa thế nào — lớp chung, lớp riêng nguồn, lớp "cảnh báo / không phải lỗi"?
**Q7.** **Vùng scratch dày đặc, lỗi trộn lẫn** (LineVue): đặc tính / luật nào để tách hay gộp thành một vùng, và đặt tên vùng trộn thế nào?
**Q8.** Hệ thống **tra cứu khi detect**: thiết kế bảng (tầng chung → tầng cáp → quyết định đặt tên / cảnh báo / báo người) và cách xử lý khi chỉ tiêu mâu thuẫn hoặc ngoài phân phối.
**Q9.** **Khách / cáp mới** ít ảnh: cần tối thiểu bao nhiêu ảnh / vết mỗi lớp để hiệu chỉnh tầng theo cáp? Hiệu chỉnh kiểu gì (dịch ngưỡng theo nền, few-shot)?
**Q11. Tích hợp đặc tính kỹ thuật FINAL vào RF-DETR rồi train** (yêu cầu chủ dự án, Tin #1339): cách nào hiệu quả nhất và an toàn nhất — (a) chuẩn hoá lại nhãn train theo đặc tính (lớp + box theo luật pixel) · (b) thêm đầu ra phụ / multi-task (mức độ, thuộc tính đo được) · (c) đặc tính làm đầu vào phụ (kênh ảnh / embedding) · (d) chọn mẫu âm khó + trọng số mẫu / loss theo đặc tính · (e) giữ RF nguyên, đặc tính chỉ ở bước tra cứu sau detect? Rủi ro **vòng lặp tự xác nhận** (model học đúng luật dùng để chấm nó) — tránh thế nào, chấm bằng gì? Cần tối thiểu bao nhiêu vết / lớp đã chuẩn hoá để train lại có lợi (RF-DETR Small, GPU 6 GB)?
**Q12. Nếu chọn D (LineVue trước, Hydro sau) hoặc E (Hydro trước, LineVue sau):** với E, đã có tín hiệu "Hydro làm nền rồi tinh chỉnh LineVue" tốt hơn COCO (EXP-027) nhưng Hydro chạy thẳng thì không (EXP-020) — đặc tính kỹ thuật chuẩn hoá nhãn có giúp bước chuyển này không? ·  tiêu chí bằng số để nói model LineVue đã **"ổn định"** (vd qua mấy lô Stage 1, chênh chỉ số giữa lô, công người / ảnh không giảm thêm)? Khi đó **thêm Hydro thế nào** để không làm hỏng LineVue (thêm mẫu cùng lớp · thêm lớp mới · fine-tune tiếp vs train lại · trộn tỉ lệ · giữ tập kiểm LineVue cố định để phát hiện tụt)? Đặc tính Hydro xây lúc nào (song song nhưng chưa dùng, hay sau)?
**Q10.** Thứ tự việc cho 2–3 tuần (máy: RTX 2060, không chi tiền GPU, không gọi GPT API cho việc chính; người: chủ dự án ít thời gian) — việc nào trước, việc nào **không nên** làm; chỗ nào chúng tôi đang hiểu sai?

## 2. Rà phiếu sau tư vấn (v0.6, Andy Tin #1373) — phiếu có bị ràng buộc / thiếu ý Andy không?
§1 giữ **nguyên văn bản v0.5 đã gửi** (không sửa). Mục này chỉ ghi kết quả rà. Kết luận: **có — 5 chỗ phiếu bị ràng buộc / khung do Claude đặt làm hẹp câu trả lời, 4 ý Andy nói chưa thành câu hỏi.**

### 2.1 Chỗ phiếu bị ràng buộc / khung Claude đặt → ảnh hưởng câu trả lời
| # | Trong phiếu | Ràng buộc / khung | Ảnh hưởng thấy được trong 3 câu trả lời |
|---|---|---|---|
| S1 | §1.5 bước 1: "bắt đầu **scratch → deposit → crush / abrasion → lỗi phụ**" | **Claude tự đặt thứ tự** ngay trong phiếu (không phải lời Andy) | GPT D5 lặp lại đúng thứ tự này; sau đó thành D5 → làm mất ý khảo sát song song (CONS-066 REPORT §2.1c M6 / M7 / M12 · §2.3c K3) |
| S2 | §1.4 dòng cuối: "Chúng tôi **nghiêng về B**" + mô tả B chi tiết hơn A / C / D / E | **câu dẫn** (cùng lỗi phiếu CONS-009 Q3) | 3 / 3 chọn B — đồng thuận có thể một phần do mồi; không AI nào thử bảo vệ A hay E nghiêm túc |
| S3 | §1.2 bảng bằng chứng: EXP-098 (P 0,84 · R 0,38) · EXP-106 ("không thêm thông tin") · pilot / Q4 / E3 — **không ghi** là đo trên box Andy vẽ tay | trình bày số trên thước CA-048 như bằng chứng thật | AI nhận EXP-106 như căn cứ → bộ lọc DINOv2 bị xem nhẹ (REPORT §2.1c M13); Copilot dẫn EXP-098 sai mã |
| S4 | Không nhắc **QĐ 164** (khe gộp 0,5 sợi) dù hỏi tách / liền ở Q7 | Claude coi QĐ 164 là đã chốt, không đưa ra phản biện | Grok trả lời đúng con số 0,5 sợi (G18); GPT không cho số (P42) → câu Andy cần nhất ("khe bao nhiêu sợi thì tách / liền") **vẫn chưa có số** |
| S5 | Q10: "không gọi GPT API cho việc chính; người: chủ dự án ít thời gian" | QĐ 201 (Andy) đúng, nhưng phiếu **không nói** còn VLM chạy máy (Qwen) và người gán nhãn Kinectrics | không AI nào bàn VLM cục bộ cho đặt tên lỗi phụ (chấm đen / bóng / đổi màu); người thứ 2 chỉ GPT nêu, Copilot / Grok dồn hết vào Andy |

### 2.2 Ý Andy đã nói nhưng phiếu chưa hỏi thành câu
| # | Andy nói (nguyên văn) | Phiếu v0.5 | Thiếu |
|---|---|---|---|
| A1 | Tin #1334: *"chưa định nghĩa **vết size nào**, **mức độ thế nào**? **khoản cách bao nhiêu sợi vẽ tách box hay liền box**"* | chỉ có ở §1.1 (b) mục đích + Q7 (vùng dày đặc) | **không có câu hỏi riêng xin quy chuẩn vẽ box có số**: cỡ tối thiểu (sợi) · thang mức độ (nhẹ / rõ / nặng) cho LineVue · khe tách / liền (sợi) → 3 AI không cho số (đúng chỗ Andy cần) |
| A2 | Tin #1330: *"bản chất RF là thuật toán **patch thành tile** và tìm **regional proposal** … ảnh **vùng dày đặc scratch**"* | không hỏi | không hỏi RF có tìm vùng tốt ở **vùng dày đặc** không / cách thử (tile nhỏ hơn, độ phân giải) |
| A3 | Tin #1335: *"gt của hydro **cũng vẽ theo mắt**, không theo phân tích pixel"* | có ở §1.2 bảng | không hỏi **cách dùng lại 4.798 khung Hydro** khi nhãn cảm tính (vẽ lại bằng luật pixel? chỉ dùng vị trí?) |
| A4 | Tin #1338: LineVue **crush "nghiêng về abrasion"** + **gouge / nick** (Copilot nhắc là ý Andy) | có ở §1.2 | không hỏi riêng **ranh giới crush ↔ abrasion ↔ gouge** bằng đặc tính nào |

### 2.3 Lỗi hình thức
- Dòng 67 ghi "Trả lời theo mã Q1 … Q10" nhưng phiếu có Q11, Q12, và Q10 đặt cuối → cả 3 AI vẫn trả lời đủ.
- Dòng 2 ghi DRAFT dù đã gửi → sửa DONE (đã gửi) ở v0.6.

### 2.4 Đề xuất
Gửi **phiếu bổ sung ngắn** → đã soạn [ALN-CONS-067 v0.1](ALN-CONS-067_20261113_CONSULTATION_REQUEST_QUY_CHUAN_VE_BOX_VA_CAU_BO_SUNG.md) (Andy Tin #1374) chỉ gồm A1–A4 + S4 (QĐ 164 khe 0,5 sợi có đúng không) + S5 (VLM cục bộ cho lỗi phụ), **không nghiêng phương án**, ghi rõ số nào đo trên box vẽ tay — chờ Andy quyết gửi hay không.

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.6 | 2026-11-13 | §2 rà sau tư vấn: 5 chỗ ràng buộc / khung (S1–S5) · 4 ý Andy chưa thành câu hỏi (A1–A4) · lỗi hình thức · đề xuất phiếu bổ sung; Status → DONE (đã gửi); §1 giữ nguyên v0.5 (Andy Tin #1373) |
| v0.5 | 2026-11-13 | bản gửi 3 AI (Andy Tin #1341) |