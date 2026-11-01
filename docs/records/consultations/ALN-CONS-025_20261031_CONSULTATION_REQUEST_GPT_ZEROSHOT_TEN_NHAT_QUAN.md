# ALN-CONS-025 — Phiếu yêu cầu tư vấn vòng 2: vì sao GPT zero-shot tìm được lỗi và đặt được tên nhưng tên không nhất quán — biến điều đó thành nhãn 7 lớp đúng thế nào
ID: ALN-CONS-025 | Version: v0.7 | Status: DRAFT | Date: 2026-10-31
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-CONS-023 (vòng 1) · ALN-CONS-024 v0.4 (tổng hợp vòng 1) · ALN-FID-014 (bước 2 · J01) · bước 6 (J03, J19) · SRS-CS-001, CS-004, S1-005
Nguồn được hỏi: GPT · Grok · Copilot (Andy gửi) — nguyên văn ở `ALN-CONS-025/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy 2026-10-31: "tôi đã thử trên linevue vài chục thử nghiệm và đã có kết quả. ví dụ 1. prompt khác close hay open sẽ ảnh hưởng khá lớn, định nghĩa class card thế nào tối ưu,
     cắt ảnh viền, thay back ground., zoom ảnh...đọc hết những file chắt lọc tinh tuý cung cấp thêm cho ai nắm rõ và tư vấn lần nữa. tôi cũng đã thử sau đó dùng combine rfdetr
     nhưng đây là phần sau. tôi muốn ai tư vấn vì sao gpt họ zeroshot thì đạt được ngay thậm chí họ đặt được tên gọi nhưng đúng là tên không thống nhất cùng là space strand
     nhưng lúc thì space này kia. đọc lại kết quả thử nghiệm, D:\LineVue_Label\experiments D:\LineVue_Label\docs\records\reports"
     Số đọc CHỈ ĐỌC từ README thí nghiệm + báo cáo LVL (V2 với AutoLine, chưa đo lại) — nguồn từng dòng ở §2. Chỉ dán §1. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine, theo yêu cầu của Andy (chủ dự án). Đây là **vòng 2** — vòng 1 các bạn đã trả lời; lần này chúng tôi đưa **toàn bộ kết quả đã thử** (chắt lọc) và hỏi **một câu chính**.

### 1.1 Mục đích — chúng tôi muốn gì
Đề bài: khách mới chỉ đưa ảnh không nhãn + mô tả; hệ thống **khai báo lớp bằng prompt + ảnh mẫu (anchor)** rồi **tìm lỗi và gán đúng 1 trong 7 loại** (bộ lớp chuyên gia Hydro-Québec: broken strand · welded strand · bent strand · long scratch · crushed · spaced strand · deposit).

Chủ dự án đã tự thử GPT nhiều lần và thấy: **GPT zero-shot tìm được lỗi ngay, thậm chí tự đặt được tên hợp lý**, nhưng **tên không thống nhất** — cùng một kiểu lỗi lúc gọi "spaced…", lúc gọi khác; cùng "scratch" lúc là "abrasion", "gouge", "scraping". Chúng tôi muốn hiểu **vì sao**, và thiết kế cách biến khả năng đó thành **nhãn 7 lớp nhất quán, đo được**.

**Phiếu chia 2 phần — xin trả lời cả hai:**
- **PHẦN 1 — theo lưu đồ hiện nay của khách** (cold start: khai báo lớp → gold → VLM tìm → SAM 3 mask → "Good enough?" → vòng người sửa → train model). Trong khung này, cách dùng GPT / Qwen + SAM 3 tốt nhất là gì. Nếu thấy cách tốt hơn **trong cùng lưu đồ**, cứ đề xuất.
- **PHẦN 2 — tự do:** được **đổi lưu đồ, đổi model**, miễn giữ tinh thần đề bài: **zero-shot hoặc few-shot, khai báo bằng prompt + ít ảnh mẫu**. Được phép đề xuất: **train trước một model nền trên một dataset chuẩn** (ví dụ Hydro, nhãn chuyên gia) để khi đã có hệ thống model, **khách mới chỉ cần ít mẫu**. Nói rõ: dataset nào trước, model gì, khách mới cần bao nhiêu mẫu, đo thế nào.
- Cả hai phần: **chuẩn đánh giá / gold / ground truth là vấn đề thật** (§1.2 F) — xin góp ý cách đặt chuẩn.
- **Trước hết, xin trả lời câu gốc (Q0):** dự án đã chọn **gold Hydro chuyên gia, đã chia + khoá**, và định **đưa LineVue vào dần** (§1.2 G). Với kết quả A–F: **tiếp tục** hướng đó hay **đổi toàn bộ pipeline**?

### 1.2 Hiện trạng — kết quả đã thử (chắt lọc; dự án trước của chúng tôi, cùng dữ liệu)
**Dữ liệu:** Hydro (công khai, phông xanh, cáp ngang to, 7 lớp chuyên gia) · LineVue (ảnh hiện trường của khách, cáp dọc / nghiêng, nền rừng / đất / giá kim loại, vết rất mảnh — trung vị rộng 13–19 px trên ảnh 1920 × 1080). Phân bố lớp LineVue khác Hydro: **crushed ~39 %, long scratch ~30 %, spaced ~19 %, deposit ~6 %, broken / welded / bent ~2 %** (Hydro: spaced 35 %, deposit 18 %…).
**Thước:** "gold" = ảnh người vẽ, chỉ để chấm. GT3 = 24 ảnh vẽ mù, 254 vết (thước độc lập nhất). "Ghép tâm 1–1" = mỗi box ghép tối đa 1 vết, tâm rơi trong vết. Model GPT dùng: GPT-6 Astra (Hydro), GPT-6.1 Sol (LineVue).

**A. Tìm vùng lỗi (localization)**
| # | Thử | Kết quả |
|---|---|---|
| A1 | GPT-6 Astra, 1 prompt cố định, 1 lớp "defect", Hydro 579 khung | **F1 72,1 %** (P 84 / R 63), AUROC ảnh 0,92 — **ngang detector RF-DETR train 44 box / lớp**; detector train đủ 2.418 box: 80,6 % |
| A2 | GPT-6.1 Sol, LineVue gold 50 ảnh, **nguyên khung** | F1 0,26 (P 0,74 / **R 0,15**) |
| A3 | Cùng, **cắt dải cáp + phóng to ×2** | **F1 0,44** (P 0,77 / R 0,31) — cắt / zoom gần gấp đôi recall |
| A4 | GPT trên GT3 (vẽ mù) | **ghép tâm 1–1: P 0,80–0,84 / R 0,14–0,16** · mọi box GPT đều chạm vết (không báo nhầm) |
| A5 | GPT "trần mềm" | trung bình **~2 box / ảnh** dù ảnh có ~10 vết; số box **không theo số vết** (tương quan 0,23–0,30); **1/3 ảnh GPT trả 0 box** dù có 7–10 vết; vết nặng tìm 36 % vs vết nhẹ 17 %. Không do cắt token, không do bộ lọc sau |
| A6 | Prompt có câu tự hạn chế "defect that **may need repair**" / "Natural wear … are **NOT** defects" | gần như **mất hẳn** lớp nhẹ / bề mặt (deposit, vết bẩn, mold: 1 / 82) |
| A7 | Chia dải cáp thành ~4 đoạn, mỗi đoạn một lượt | R 0,24 → 0,38 nhưng FP × 4 |
| A8 | Box vs point | point kém box ở mọi model (GPT Hydro F1 0,32 vs 0,69); SAM 3 từ box mask mIoU 0,42 vs từ point 0,27 → **dùng box** |
| A9 | Qwen3-VL 2B / 4B (local) tự tìm | F1 0,01–0,19 (box gần như cả sợi cáp); Qwen hợp **xác minh vùng có sẵn** (AUROC 0,78), không hợp **tìm** |

**B. Prompt mở / đóng và class card (gọi tên)**
| # | Thử | Kết quả |
|---|---|---|
| B1 | **Prompt mở** (tìm mọi lỗi, tự mô tả) | box sạch nhất (Hydro F1 0,69); tên tự do |
| B2 | **Prompt đóng, hỏi 1 lớp / lượt** ("có spaced strand không?") | F1 **0,20**: GPT trả "có" ở **50 % lượt hỏi lớp vắng**; một vết bị gán **2–7 lớp** ("đồng ý giả"); box to hơn |
| B3 | Prompt đóng **+ định nghĩa lớp bằng chữ** (class card nguyên văn chuyên gia) | không sửa được (F1 0,20; tỉ lệ sai lớp 0,31 vs 0,36) |
| B4 | Prompt mở **+ class card** (một lượt, mô tả lớp LineVue + loại trừ bóng) vs câu mở | ghép tâm R 0,14 → 0,16; trả nhiều box hơn chút (1,83 → 2,17 / ảnh) |
| B5 | Tên GPT tự đặt (prompt mở) — LineVue 50 ảnh | ảnh lỗi: surface abrasion 12 · surface scratch 4 · longitudinal scratches 2 · strand abrasion 2 · surface gouge 2 · foreign material 1; **ảnh tốt**: surface gouge 4 · strand damage 3 · surface gouges 3 · strand gouging 3 → **cùng bộ từ cho ảnh lỗi và ảnh tốt** |
| B6 | Quy tên tự do về 7 lớp bằng **bảng từ đồng nghĩa** (khớp chính xác) | câu mở: khớp **4 / 43** (28 mơ hồ: "surface abrasion", "gouge") · có class card: khớp **28 / 51** (20 không có trong bảng: "scraping", "scrape", "surface gouging") · **"gouge" = 17 vết crushed + 10 vết long scratch** → không ánh xạ tất định |
| B7 | Tự kiểm lặp: cùng ảnh, cùng prompt, chạy lại | box lặp lại gần như y hệt (lệch vài px), tên lặp lại cùng nhóm từ ("Surface scratch" ↔ "Surface abrasion") |
| B8 | Qwen tự đặt tên theo prompt kiểu khách | lặp từ trong prompt ("dirt" cho cả ảnh tốt) — không dùng được |

**C. Xử lý ảnh trước khi đưa model**
| # | Thử | Kết quả |
|---|---|---|
| C1 | GPT: nguyên khung vs **cắt dải cáp ×2** | 0,26 → 0,44 F1 (A2, A3) |
| C2 | Bộ dò bất thường (Qwen-kNN): nguyên khung / **cắt dải (crop)** / **thay nền xám ngoài cáp (bgfill)** | AUROC ảnh 0,48 / 0,61 / **0,71** — thay nền tốt nhất, crop kém hơn thay nền |
| C3 | Crop + tô mép nền: xám / **xanh lá tương phản** / xanh lá + **CLAHE** (cân sáng) | 0,65 / 0,63 / 0,61 — **màu tương phản không giúp; CLAHE không giúp**, thêm "ô nóng ở viền" |
| C4 | Detector RF-DETR: cả ảnh 512 px vs **ô 512 px độ phân giải gốc dọc dải cáp** | ít nhãn (45 ảnh): R@10 0,08 → 0,49; nhiều hơn (85 ảnh): ngang nhau 0,52 = 0,52 — zoom quan trọng khi vết quá nhỏ so với ảnh đưa vào |

**D. Gọi tên bằng ảnh mẫu (anchor) — khi vùng đã đúng**
| # | Thử | Kết quả |
|---|---|---|
| D1 | Hydro, DINOv2 + kNN, 5 ảnh / lớp · mọi ảnh | top-1 0,53 · 0,70; top-3 0,82 · 0,90 (đoán 0,14) |
| D2 | LineVue, box người, anchor 112 ảnh dự án | logistic top-1 **0,48** / top-3 0,80 · kNN top-3 0,83 · (xáo nhãn 0,19 · đoán lớp đông 0,32) → **hơn đoán rõ** |
| D3 | LineVue tập tách video (VALID) | top-1 0,40–0,43 / top-3 0,83–0,84 **thấp hơn** mốc "luôn gợi 3 lớp đông nhất" 0,94–0,97 (LineVue gần như chỉ 4 lớp) |
| D4 | Cùng một vết qua nhiều khung (Hydro) | chỉ **38 %** vết ra cùng 1 lớp; trung bình 2,27 lớp / vết; bỏ phiếu qua khung ngưỡng 0,6 → đúng 0,89 trên 83 % vết |
| D5 | **Đúng chỗ + đúng tên** cả chuỗi (GPT ∪ bản đồ → anchor) trên GT3 | **8 %** (20 / 254) — 77 % vết mất ở bước **tìm vùng** |

**E. Ba lần thử lớn của chủ dự án (theo thứ tự thời gian)**
| Lần | Thử | Kết quả | Vì sao chưa thành |
|---|---|---|---|
| E1 | Detector **train có giám sát trên nhãn chuyên gia Hydro** (RF-DETR Small 1 lớp `defect` + Mask2Former cho mask), không cần vẽ thêm | Hydro (cùng miền): box **F1 80,6 → 83 %**; đọc tập test một lần F1 68,2 %; trên một tập gold sạch khác 44 khung: F1 0,64 (P 0,72 / R 0,58) | chỉ chứng minh **trong cùng miền Hydro**; chưa đo chuyển sang LineVue |
| E2 | **VLM zero-shot** (Qwen / GPT) + SAM 3 trên LineVue | Qwen F1 0,01–0,19; GPT tốt nhất **F1 0,44** (P 0,77 / **R 0,31**) khi cắt dải ×2; GPT tự đặt tên nhưng không nhất quán (B5, B6) | recall thấp; tên không quy được về 7 lớp |
| E3 | **Kết hợp**: RF-DETR train trên ~45–85 ảnh LineVue người vẽ (ô dải cáp) + Qwen / bản đồ + SAM 3 | R@10 **0,52** (P 0,60); bỏ lớp `mold` → R 0,62 — lần đầu gần mục tiêu ~0,55 | nhãn LineVue lúc đó **vẽ sai chuẩn**: box mảnh bám sợi theo cách riêng, có lớp **`mold`** không có trong bộ lớp chuyên gia → phải làm lại theo chuẩn Hydro |
**Hiện nay:** xây lại theo **chuẩn chuyên gia Hydro** (7 lớp, mức, luật vẽ) và chấm LineVue theo chuẩn Hydro → kết quả **không cao** (xem F).

**F. Vấn đề chuẩn / gold / ground truth**
| # | Quan sát | Số |
|---|---|---|
| F1 | Chính chuyên gia Hydro: "ít nhất 4 chuyên gia, **lặp 5 lần** mới thống nhất được luật gán nhãn" (bài báo CableInspect-AD) | tài liệu gốc |
| F2 | **Chủ dự án (người sẽ vẽ gold LineVue) làm bài kiểm 20 box Hydro** (giấu lớp, đoán lớp + mức) | khớp lớp với chuyên gia **11 / 20** cả 2 lần; khớp mức 4 / 11 → 8 / 11 sau khi đọc bảng hướng dẫn phân biệt |
| F3 | Cùng một vết vật lý qua nhiều khung → bộ gọi tên ra cùng 1 lớp | chỉ 38 % (D4) |
| F4 | Cờ good / anomaly của khách | 20 / 25 ảnh "good" có vết thật — không dùng làm nhãn |
| F5 | Gold LineVue cũ dựng từ ứng viên máy | có lợi cho nguồn đã góp ứng viên (vòng tròn) |
| F6 | Phân bố lớp LineVue ≠ Hydro (§1.2 đầu) | lớp nhiều ở LineVue (crushed, long scratch) lại là lớp khó với model Hydro (F1 0,55 / 0,18) |
→ Câu hỏi thật: khi **người vẽ gold chỉ đồng ý ~55 % với chuyên gia** về lớp, thì "đúng 7 lớp" đo bằng gì, trần của model là bao nhiêu, và nên đặt chuẩn gold thế nào?

**G. Chiến lược dữ liệu + pipeline ĐANG LÀM ở dự án hiện tại (đọc trước khi tư vấn — hỏi: tiếp tục hay đổi toàn bộ?)**
Sau E3 (nhãn LineVue sai chuẩn), dự án hiện tại làm lại từ đầu với **một chuẩn duy nhất = chuyên gia Hydro**:
| Bước | Đã làm / đang làm | Trạng thái |
|---|---|---|
| S1 Chuẩn nhãn | 7 lớp + mức + luật vẽ theo chuyên gia Hydro; bỏ `mold`, không lớp `other`; bộ lớp có phiên bản, máy kiểm | **xong** (code + test) |
| S2 Gold Hydro | toàn bộ nhãn chuyên gia Hydro (~4.800 khung, 3.864 box, 193 nhóm vết) **chia 5-fold theo cụm vết**, không cắt nhóm, có vùng đệm khung kề; **không giữ holdout Hydro** (mọi phần đều được chấm theo kiểu k-fold); phép chia khoá bằng hash | **xong** |
| S3 Chặn rò | code chặn: video gold không vào train, tên tệp không vào prompt, ảnh mẫu không từ fold đang chấm / video gold | **có code**, chưa nối hết |
| S4 Chuẩn hoá ảnh | Hydro: tách vùng cáp, bỏ thước, tô nền phông xanh · LineVue: tìm dải cáp (VLM → SAM 3 mask) | thiết kế xong, chưa code |
| S5 Thu gọn khung LineVue | bỏ khung trùng nội dung (video quay liên tục) trước khi vẽ | chưa (thử đo dịch chuyển trên cả ảnh **thất bại**, đang làm lại dựa trên dải cáp) |
| S6 Gold LineVue | **vẽ mới theo chuẩn Hydro**, vẽ mù, từ 2 video giữ riêng (không bao giờ train); chủ dự án vẽ sau khi khoá bộ lớp + pilot luật vẽ | chưa |
| S7 Đưa LineVue vào **dần dần** | LineVue chỉ vào train khi **vẽ mới theo Hydro** + qua chuẩn hoá ảnh; nguồn nháp (VLM / model) → người sửa → nhãn duyệt tích luỹ | chưa |
| S8 Model nền | **gộp Hydro + LineVue (+ dataset ngoài khi có)** để train model nền dùng được cho khách mới ít dữ liệu — **lệch có chủ đích** với câu "Client data is never pooled" của đề bài; điều kiện mỗi lượt: ghi nguồn, licence, nhãn vẽ mới theo chuẩn, gold không bao giờ vào | chưa |
Lưu đồ dự án hiện tại: 12 bước = 3 slide khách (khai báo lớp → gold → VLM → SAM 3 → Good enough? → Stage 1 → Stage 2 → pipeline một người dùng) **+ 4 bước thêm** (kho dữ liệu, EDA, chuẩn hoá ảnh, thu gọn khung). Đang ở bước "khai báo lớp".
**Câu hỏi gốc của chủ dự án:** với toàn bộ kết quả A–F, **có nên đổi toàn bộ pipeline** (ví dụ chuyển hẳn sang model nền train trước, VLM chỉ phụ) **hay tiếp tục như đang làm** (S1–S8)? Nếu tiếp tục: sửa / thêm gì? Nếu đổi: đổi phần nào, giữ phần nào (S1–S3 đã xong)?

**H. Kết quả chi tiết bổ sung (để tư vấn đủ dữ kiện, kể cả khi đề xuất thiết kế lại từ đầu)**
*H-a. Dữ liệu*
| # | Mục | Số |
|---|---|---|
| Ha1 | Hydro | 3 cáp · 4.798 khung (2.639 khung có box) · **3.864 box** · 193 nhóm vết (một vết vật lý qua nhiều khung) · 114 cụm khung chung · box theo lớp: broken 580 · welded 288 · bent 163 · long scratch 515 · crushed 399 · spaced 1.309 · deposit 610 · mọi box có mức |
| Ha2 | Hydro: cùng một vết qua nhiều khung | 53 / 193 nhóm có ≥ 2 mức khác nhau giữa các khung (mức thay đổi theo góc nhìn) |
| Ha3 | LineVue | 2.241 ảnh (thư mục khách: 1.250 "anomaly" · 991 "good") · trích từ video, nhiều khung gần trùng: 70,7 % cặp khung liền kề gần như giống hệt (dHash ≤ 6); cặp "anomaly" liền nhau cách trung vị 6 khung |
| Ha4 | LineVue "good" | 82–88 % ảnh "good" có vết thật khi người xem kỹ |
| Ha5 | LineVue vết | trung vị rộng 13–19 px (ảnh 1920 × 1080); box người vẽ cạnh ngắn ~22 px |

*H-b. Model train có giám sát trên Hydro (cùng miền)*
| # | Thử | Kết quả |
|---|---|---|
| Hb1 | RF-DETR 7 lớp, train đủ, gold Hydro 289 khung | box F1 có lớp **0,64–0,66** (P 0,73–0,81 / R 0,54–0,57); không xét lớp 0,70 · **theo lớp:** welded 0,89 · spaced 0,83 · broken 0,75 · deposit 0,62 · crushed 0,55 · **long scratch 0,18 · bent 0,00** |
| Hb2 | Đường học theo **số ảnh / lớp** | gộp 7 lớp đạt 0,9 × mức train đủ ở **~200 ảnh / lớp** (~1.600 khung), đường còn đi lên; spaced đủ ~100 ảnh |
| Hb3 | Đường học theo **số vết độc lập / lớp** | **10 vết / lớp → F1 0,60–0,63** (chưa tới 0,65); long scratch / welded / deposit ≥ 0,7 từ ~5 vết; bent = 0 |
| Hb4 | Checkpoint dự án trước, 44 khung gold sạch (không rò) | box F1 0,64 (P 0,72 / R 0,58); 8 khung không lỗi: 0 nháp sai |
| Hb5 | Tài nguyên | RF-DETR train được trên GPU 6 GB (VRAM 2,6–3,5 GB); ~5 phút / lần (pilot) |

*H-c. VLM chi tiết thêm*
| # | Thử | Kết quả |
|---|---|---|
| Hc1 | Qwen Hydro, hỏi theo lớp: point vs box | recall point 61,5 / 69,4 % (2B / 4B) > box 42,7 / 36,2 %, nhưng F1 point thấp hơn (nhiều điểm thừa) |
| Hc2 | Qwen Hydro, **không hỏi lớp** | 2B point P 0,66 / R 0,38 / F1 0,49 · **hỏi 1 lần: precision 0,60–0,66 vs hỏi 7 lần (mỗi lớp): 0,13–0,17** — cùng hiện tượng "đồng ý giả" B2 ở model nhỏ |
| Hc3 | Qwen chạy cả chuỗi LineVue (VLM → SAM 3) | nháp: **65–96 % là box cả ảnh đầu vào** · F1 @ IoU 0,5 ~0,01 |
| Hc4 | Bản đồ bất thường + Qwen xếp hạng, GT3 vẽ mù | đúng chỗ P 0,54–0,76 nhưng **chỉ tìm ra 21–28 % vết** · bản đồ không phân biệt được vết bám / mốc với cáp lành (AUROC 0,48–0,60) |
| Hc5 | Chi phí | GPT ~5 USD / 750 lượt · Qwen 4B ~3 s / ảnh, 3,6 GB · Qwen 2B ~2,3 s / ảnh · SAM 3 0,38 s / ảnh |

*H-d. SAM 3 (mask từ box)*
| # | Thử | Kết quả |
|---|---|---|
| Hd1 | Hydro: box GPT → mask | mIoU **0,425**, gần trần (box chuyên gia → mask) 0,483 |
| Hd2 | Theo lớp (box chuyên gia) | spaced 0,28 → welded 0,70 — lớp mảnh / dài khó mask nhất |
| Hd3 | Point → mask | 0,27 (box 0,42) → dùng box |
| Hd4 | LineVue | **chưa có thước mask độc lập** (mask gold cũ chính là SAM 3 → vòng tròn) |

*H-e. Cả chuỗi + công người*
| # | Thử | Kết quả |
|---|---|---|
| He1 | Lô Stage 1 thật: 20 ảnh, nháp Qwen → người sửa CVAT | 45 phút, 57 nhãn; **sửa nháp chậm hơn vẽ tay** → dừng |
| He2 | Stage 0 trọn vòng trên GT3 | **đúng chỗ + đúng tên 8 %** (20 / 254 vết) |
| He3 | RF-DETR pilot 41 ảnh LineVue (cả ảnh 512 px) | P 0,84 / **R 0,09** — vết 13 px còn ~3,5 px khi thu ảnh |
| He4 | RF-DETR ô dải cáp 45 ảnh | R@10 0,52 / P 0,60 / F1 0,56 · vết ≤ 13 px R 0,53 · **11–15 % box rộng gần cả dải** (bỏ chúng R 0,44) |

*H-f. Dự án hiện tại (đã đo lại)*
| # | Thử | Kết quả |
|---|---|---|
| Hf1 | Chia gold Hydro (mô phỏng phương án, kiểm rò) | lượt 1 KHÔNG ĐẠT một tiêu chí → sửa → phép chia 5-fold theo cụm đã khoá |
| Hf2 | Tìm vùng cáp Hydro bằng luật màu (theo thân nghiêng) | KHÔNG ĐẠT ở cáp phình → dùng "thành phần lớn nhất = ứng viên", phần còn lại giữ là "không chắc" |
| Hf3 | Đo dịch chuyển dọc cáp LineVue trên cả ảnh (để bỏ khung trùng) | KHÔNG ĐẠT (đối chứng Hydro 347 px, ngoài 380–480; tự nhất quán 18,6 %) → làm lại sau khi có dải cáp |
| Hf4 | Qwen3-VL 2B fp16 trên GPU 6 GB | chạy được, ~2,3 s / ảnh, sát trần VRAM; 4B nf4 lỗi khi nạp |

**I. Tranh luận nội bộ tới nay (để các bạn phản biện cả cách chúng tôi đang nghĩ)**
| # | Ý | Ai nêu | Trạng thái |
|---|---|---|---|
| I1 | Vòng 1 (3 AI): prompt + anchor **không đủ** để tìm + gọi đúng 7 lớp; VLM chỉ tìm "defect"; nhãn người + train là đòn bẩy chính; "prompt + anchor = công cụ khởi động, detector đã train = sản xuất" | GPT · Grok · Copilot vòng 1 | đồng thuận |
| I2 | Vòng 1 có chỗ sai đã kiểm: "model nền Hydro đã có bằng chứng chuyển sang LineVue" — **chưa có số**; "5–20 ảnh fine-tune chắc tốt" — trái Hb3 / He3; dùng AUROC cấp ảnh (Hc4) làm căn cứ tìm vị trí | kiểm của dự án | đã ghi |
| I3 | Không vẽ lại từng khách; **model Hydro tự vẽ nháp, người chỉ sửa**, train lại, lặp (H6) — vì "người không thay được chuyên gia" (F1, F2) | chủ dự án | đưa vào Q11 |
| I4 | Điều kiện của I3: nháp phải đủ tốt để sửa nhanh hơn vẽ (He1 là phản ví dụ) · mỗi khách vẫn cần gold nhỏ vẽ mù · chống tự học sai · tự nhận nháp chỉ khi đo được precision trên gold | phản biện của dự án | đưa vào Q11 |
| I5 | GPT giỏi ngữ nghĩa nhưng trôi từ → **từ điển kỹ thuật + GPT trả thuộc tính + luật** (G5) | chủ dự án | đưa vào Q12 |
| I6 | Từ điển sửa được đồng nghĩa nhưng không sửa được từ mơ hồ ("gouge") → cần thuộc tính đo được; bent ↔ spaced chưa có luật chuyên gia | phản biện của dự án | đưa vào Q12 |
| I7 | Tiếp tục chiến lược S1–S8 (không đổi toàn bộ), đổi trọng tâm sang model nền + đo sớm Hydro → LineVue trên gold nhỏ | ý nội bộ, **chưa chốt** | chờ tư vấn |

**Chưa từng thử (ý tưởng, chưa có số):** (1) **một lượt** tìm vùng **và** chọn lớp trong **danh sách đóng 7 lớp + "uncertain"**, ép đầu ra JSON có enum · (2) **hai lượt**: GPT tìm box (prompt mở) → cắt từng box → GPT **chọn 1 lớp** trong danh sách đóng, kèm class card **và ảnh mẫu từng lớp** · (3) chuẩn hoá tên tự do bằng **LLM theo nghĩa** (không phải bảng từ khớp chính xác) · (4) **bỏ phiếu nhiều lượt** (cùng ảnh, nhiều lần / nhiều đoạn) để tên ổn định · (5) prompt mở bỏ câu tự hạn chế + "list every visible defect, including small or light ones; images usually contain several defects".

**Giới hạn số liệu:** gold v1 LineVue dựng từ ứng viên máy (có lợi cho GPT); nhãn cũ có lớp `mold` (nay bỏ); GT3 chỉ 24 ảnh; nhiều số là pilot nhỏ. Chưa đo lại ở dự án hiện tại.

### 1.3 Vấn đề — đang phân vân gì, cần tư vấn gì
- **Câu chính:** vì sao GPT zero-shot **tìm được** (chính xác cao, nhưng dè dặt) và **gọi được tên hợp lý** (mở) nhưng **không nhất quán**; khi ép vào danh sách đóng thì **"đồng ý giả"**? Cơ chế nào ở model gây ra từng hiện tượng (A5, B2, B5, B6)?
- **Cần thiết kế:** cách dùng GPT để ra **nhãn 7 lớp nhất quán**: prompt (mở / đóng / hai lượt), class card (viết gì, dài bao nhiêu, có ảnh không), anchor (đưa vào đâu), xử lý ảnh (cắt / zoom / thay nền), chuẩn hoá tên, đầu ra có cấu trúc, xử lý "không chắc".
- **Ràng buộc:** 7 lớp cố định, không thêm lớp · gửi ảnh khách ra ngoài phải được chủ dự án cho phép · gold không bao giờ train / chọn cấu hình · mọi thay đổi đo trên cùng thước, chốt tiêu chí trước · chi phí GPT nhỏ (vài USD / lượt thử 50 ảnh là chấp nhận được).
- **Ngoài phạm vi:** train detector riêng (bước sau) · đổi bộ lớp.

### 1.4 Hướng chúng tôi đề xuất + chỗ cần chi tiết hơn
**PHẦN 1 — trong lưu đồ hiện nay:**
| Phương án | Mô tả | Ưu | Nhược |
|---|---|---|---|
| G1 — mở + chuẩn hoá sau | GPT prompt mở (bỏ câu tự hạn chế), cắt dải ×2; tên tự do → chuẩn hoá theo nghĩa (LLM) về 7 lớp + `uncertain` | giữ được độ chính xác vùng của prompt mở | "gouge" mơ hồ; chuẩn hoá có thể sai |
| G2 — một lượt danh sách đóng | GPT tìm vùng + chọn 1 trong 7 lớp + `uncertain` (JSON enum), class card ngắn | tên nhất quán theo cấu trúc | có thể quay lại "đồng ý giả" (B2) / mất recall |
| G3 — hai lượt | lượt 1 prompt mở tìm box · lượt 2 trên **từng crop** chọn lớp trong danh sách đóng, có class card + ảnh mẫu | tách tìm / gọi tên; ảnh mẫu đi đúng chỗ | gấp đôi lượt; crop nhỏ mất ngữ cảnh |
| G4 — GPT tìm, anchor gọi tên | lượt 1 GPT tìm box → DINOv2 / logistic trên anchor gợi top-3 → người chọn | không phụ thuộc chữ GPT | D3: chưa hơn mốc trên LineVue |
| **G5 — từ điển kỹ thuật + suy luận theo thuộc tính** (ý chủ dự án) | Mỗi lớp có **specification kỹ thuật** như từ điển công nghiệp: tên chuẩn · **từ đồng nghĩa** (gom từ chính câu trả lời GPT: abrasion, scraping… → long scratch) · **từ mơ hồ** + câu hỏi phân xử ("gouge" → hỏi tiếp độ dài) · **thuộc tính nhìn thấy được** có số đo. GPT **không đặt tên**, mà trả **thuộc tính** (bên dưới) + mô tả tự do; **luật cố định** suy ra lớp; từ điển ánh xạ từ tự do → ứng viên; hai đường lệch nhau → `uncertain`. Ngoài 7 lớp (mốc, gỉ, sơn, bóng…) → cờ "ngoài phạm vi", không thành lớp | sửa đúng chỗ GPT giỏi (ngữ nghĩa) và chỗ yếu (từ trôi); luật lấy từ chuyên gia | thuộc tính GPT ước sai (kích thước); cặp chưa có luật phân xử |
Thuộc tính đề xuất (lấy từ bảng phân biệt chuyên gia đã đo trên Hydro, đơn vị = bề rộng 1 sợi): **độ dài dọc cáp** (crushed 2,4–3,6 sợi · long scratch 18,8–23,1 · spaced 13,2–22,3 · deposit ~5,7) · **gói trong 1 sợi hay rộng hơn** (broken partial / complete ~1,7 × 1,5 gói trong 1 sợi · crushed rộng hơn) · **có khe giữa 2 sợi / thấy lớp dưới** (spaced) · **sợi tự cong lệch khỏi đường đi** (bent) · **có đầu đứt / sợi thò ra** (broken extracted) · **vật chất phủ lên, sợi dưới nguyên** (deposit) · **sợi dính nhau / dấu nóng chảy** (welded) · **bị dập bẹp, biến dạng** (crushed). Cặp **bent ↔ spaced chưa có luật phân xử** (chuyên gia ghi bent ở một vết có khe thấy lớp dưới) → `uncertain`.
**Chủ dự án tự thử phân lớp** (bài kiểm 20 box Hydro, F2) và nhầm nhiều ở đúng các cặp: **bent ↔ spaced · deposit ↔ welded · long scratch ↔ crushed** — người cũng nhầm, nên cách "đoán chữ" phải dựa vào thuộc tính đo được, không chỉ tên.
Đang nghiêng về: **G3 làm chính, G1 làm mốc, G4 so song song** — nhưng chưa có số. Sau ý chủ dự án: **G5 là ứng viên mạnh cho bước gọi tên** (có thể ghép vào lượt 2 của G3).
Cần làm rõ: G2 có thực sự tái tạo "đồng ý giả" không (B2 hỏi **từng lớp**, G2 hỏi **một lần chọn một**)?

**PHẦN 2 — tự do (có thể khác lưu đồ / khác model, vẫn zero-shot hoặc few-shot):** chúng tôi chỉ gợi ý, mong các bạn đề xuất thẳng:
| Mã | Ý | Ghi chú |
|---|---|---|
| H1 | **Model nền** train trên dataset chuẩn có nhãn chuyên gia (Hydro, 7 lớp) → khách mới cùng loại (cáp điện): dùng thẳng / tinh chỉnh với ít mẫu | E1 cho thấy trong miền Hydro rất tốt; **chưa đo** chuyển sang LineVue |
| H2 | Model nền + **gọi tên bằng ảnh mẫu** (prototype / kNN) — khách chỉ cần vài ảnh mẫu / lớp | D1–D3 |
| H3 | Detector **open-vocabulary** (text và / hoặc ảnh mẫu làm prompt) — Grounding DINO, OWLv2, YOLO-World… | chưa thử |
| H4 | GPT làm **người gán nhãn nháp** cho vài chục ảnh đầu → người sửa → train model nhỏ | E2 + vòng James |
| **H6** | **Ý chủ dự án — model tự vẽ, người chỉ sửa (không vẽ lại từ đầu):** train model nền trên Hydro tới một ngưỡng → đưa ảnh LineVue (và mọi khách cáp điện sau) vào, **model tự vẽ nháp** → người duyệt chỉ sửa / xoá / thêm → nhãn đã sửa vào train → train lại → lặp; mỗi khách mới cùng ngành bắt đầu từ model mới nhất, số vòng giảm dần, tới khi "chỉ cần cho vào là nhận đúng" như GPT trên Hydro (A1). Có thể tốn thêm thời gian train | Lý do: vẽ tay từng khách (như LineVue) tốn và dễ sai chuẩn (E3); box do model vẽ sẵn **theo kiểu chuyên gia Hydro** nên chuẩn đồng nhất hơn. **Lý do cốt lõi của chủ dự án: "Andy hay ai đó không thể thay chuyên gia"** — người vẽ gold chỉ khớp lớp với chuyên gia 11 / 20 (F2), chuyên gia Hydro cần ≥ 4 người, 5 vòng mới thống nhất (F1). Model học từ **nhãn chuyên gia** mang **chuẩn chuyên gia** sang dữ liệu mới; người duyệt chỉ sửa lỗi rõ (bỏ sót, báo nhầm), **không thay phán đoán chuyên gia bằng phán đoán của mình** → nhãn mới vẫn theo chuẩn chuyên gia. Vẽ tay từ đầu thì nhãn mới mang chuẩn của **người vẽ**, không phải chuyên gia. Câu hỏi: ngưỡng nào thì sửa nháp **nhanh hơn** vẽ tay (dự án trước: nháp Qwen làm sửa **chậm hơn** vẽ tay)? Có nên tự nhận nháp độ tin cậy cao không cần duyệt? Rủi ro tự học sai (lặp lại lỗi của chính model)? |
**Khách mới khác miền** (không phải cáp — ví dụ **lỗi lò hơi, thiết bị công nghiệp**): bộ lớp khác, không có dataset chuẩn có sẵn → phương án nào còn dùng được, cần gì từ khách, cần bao nhiêu mẫu?

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn
- **Câu hỏi cần số:** trên cùng ảnh, G1 / G2 / G3 / G4 cho (i) recall + precision tìm vùng, (ii) **tên đúng trên vùng đúng** theo lớp, (iii) **độ nhất quán tên** (cùng vết, lặp 3 lần / qua khung kề → cùng lớp?), (iv) chi phí / ảnh.
- **Dữ liệu:** Hydro theo fold (anchor chỉ từ phía train) · gold LineVue mới vẽ mù (khi có) · ~50 ảnh / nhánh.
- **Chỉ số:** theo hợp đồng đo của dự án (ghép 1–1, IoU 0,5; báo phụ ghép tâm và IoU 0,3 để so số cũ) · tên: top-1 theo lớp + ma trận nhầm, mốc "lớp đông nhất" · nhất quán: % vết ra 1 lớp qua 3 lần lặp.
- **Tiêu chí:** chốt trước; thắng khi KTC chênh so mốc không chứa 0.
- **Chi phí:** GPT ~5 USD / 750 lượt (đã đo) → mỗi nhánh 50 ảnh × 3 lặp vài USD.

### 1.6 Câu hỏi + khuôn trả lời
- **Q0 (câu gốc, trả lời trước).** Với chiến lược đang làm (§1.2 G, bảng S1–S8: chuẩn duy nhất Hydro · gold Hydro chia 5-fold đã khoá · gold LineVue vẽ mới theo Hydro · đưa LineVue vào train dần · model nền gộp có điều kiện) và kết quả A–F: **tiếp tục hay đổi toàn bộ pipeline?** Nêu rõ: giữ gì (S1–S8), bỏ gì, thêm gì, thứ tự; rủi ro nếu tiếp tục và nếu đổi.
- **Q13 (thiết kế lại từ đầu — trả lời ngay sau Q0).** Giả sử **không có gì làm sẵn**, chỉ có: dữ liệu §1.2 (Hydro nhãn chuyên gia, LineVue không nhãn), GPU 6 GB, GPT qua API (có giới hạn gửi ảnh), một người duyệt **không phải chuyên gia**, và đề bài (khai báo lớp bằng prompt + ít ảnh mẫu, zero / few-shot, ra box + mask + tên lớp). Bạn sẽ thiết kế hệ thống **từ đầu** thế nào (lưu đồ, model, dữ liệu, thước đo, vai trò người)? Sau đó **so với chiến lược đang làm** (S1–S8): giống ở đâu, khác ở đâu, và có đáng đổi không.
- Q1. **Vì sao** (cơ chế) GPT: (a) tìm vùng chính xác nhưng dè dặt, ~2 box / ảnh, 1/3 ảnh trả 0 (A5); (b) tên tự do hợp lý nhưng trôi từ (B5, B6); (c) hỏi từng lớp thì "đồng ý giả" (B2); (d) thêm định nghĩa chữ không sửa được (B3)?
- Q2. Nên chọn G1 / G2 / G3 / G4 hay tổ hợp nào? Prompt cụ thể (gửi nguyên văn câu đề xuất) cho lượt tìm vùng và lượt gọi tên.
- Q3. **Class card tối ưu** cho GPT: trường nào, bao dài, chữ hay chữ + ảnh, có số đo kích thước ("rộng hơn 1 sợi") không, có "không phải lớp này" không?
- Q4. **Chuẩn hoá tên** để nhất quán: danh sách đóng + enum · LLM chuẩn hoá theo nghĩa · bỏ phiếu nhiều lượt · khác? Xử lý từ mơ hồ ("gouge") và `uncertain` thế nào?
- Q5. **Xử lý ảnh** cho GPT: cắt dải + zoom bao nhiêu, chia đoạn có nên không (A7 FP × 4), thay nền có nên áp cho GPT không (C2 chỉ đo với bộ dò khác)?
- Q6. Ảnh mẫu (anchor) đưa vào GPT ở lượt gọi tên có lợi không, bao nhiêu ảnh / lớp, chọn thế nào để không "chép" ảnh mẫu?
- Q7. Kế hoạch 1.5 thiếu / sai gì? Bạn sẽ làm khác thế nào?
- **Q8 (PHẦN 2 — tự do).** Nếu được đổi lưu đồ / model, giữ zero-shot hoặc few-shot + prompt ít mẫu: bạn sẽ thiết kế hệ thống thế nào? Nên **train trước trên dataset nào** (Hydro hay khác), model gì, chạy được trên GPU 6 GB không; khi hệ thống đã có model nền thì **khách mới cần bao nhiêu mẫu** (đếm theo **vết độc lập**, không theo ảnh)? Xếp hạng H1–H5 (hoặc hướng của bạn).
- **Q9 (chuẩn / gold).** Với F1–F6 (người vẽ gold khớp chuyên gia ~55 % về lớp; chuyên gia cần 5 vòng; lớp phân bố khác), chúng tôi đang **chấm LineVue theo chuẩn Hydro** và kết quả không cao: cần lưu ý gì? Nên đặt gold / ground truth thế nào (bao nhiêu người vẽ, đo đồng thuận, lớp "không chắc", luật vẽ)? Trần thực tế của "đúng 7 lớp" là bao nhiêu? Có nên chấm 2 tầng (có phải lỗi / đúng lớp) không?
- **Q12 (ý chủ dự án — G5, từ điển kỹ thuật).** GPT giỏi ngữ nghĩa nhưng dùng từ khác nhau; công nghiệp không chấp nhận nhiều từ cho một lỗi. Đánh giá thiết kế "specification + từ điển (tên chuẩn · đồng nghĩa · từ mơ hồ) + GPT trả **thuộc tính** + luật suy ra lớp": (a) có đúng hướng không, chuẩn công nghiệp nào làm vậy (từ vựng có kiểm soát, ontology)? (b) thuộc tính nào GPT ước **tin được** từ ảnh (có / không, hình dạng) và thuộc tính nào **không** (kích thước theo bề rộng sợi)? (c) đầu ra nên thế nào (JSON thuộc tính + bằng chứng), luật kết hợp thuộc tính + từ điển, khi nào ra `uncertain`? (d) có nên thêm lớp `other` để chứa "ngoài 7 lớp" hay chỉ để cờ (dự án hiện **không** có `other`)? (e) cách cải thiện cho đúng các cặp người và máy đều nhầm: bent ↔ spaced, deposit ↔ welded, long scratch ↔ crushed?
- **Q11 (ý chủ dự án — H6).** Đánh giá H6 "model nền Hydro tự vẽ nháp, người chỉ sửa, train lại, lặp cho mọi khách cùng ngành": có khả thi và đơn giản hơn vẽ lại từng khách không? Ngưỡng để bắt đầu (model phải đạt gì trên ảnh khách trước khi nháp đáng sửa), cách chống tự học sai, có được tự nhận nháp độ tin cậy cao không và đo thế nào, khách mới vẫn cần gold nhỏ vẽ mù không? **Và về chuẩn chuyên gia:** (a) lập luận "model học từ nhãn chuyên gia giữ chuẩn chuyên gia tốt hơn người không chuyên vẽ tay" có đúng không, giới hạn ở đâu (model chỉ mang chuẩn chuyên gia **trong phạm vi đã thấy** — ảnh khác miền thì sao)? (b) khi người duyệt không phải chuyên gia, luật duyệt nên thế nào để **không làm trôi chuẩn** (ví dụ: chỉ được xoá / thêm / sửa hình box; đổi lớp chỉ khi rõ ràng, còn lại ghi `uncertain`; ghi lại mọi lần đổi lớp để kiểm)? (c) gold của khách mới do người không chuyên vẽ thì đo "đúng chuẩn chuyên gia" thế nào — chấm tầng "có phải lỗi" bằng gold người, tầng "đúng lớp" cần gì thêm (chuyên gia rà một mẫu nhỏ)?
- **Q10 (khách mới).** (a) Khách mới **cùng miền** (cáp điện, ảnh mới khác nền / khác góc) — làm gì để dễ: dùng lại model nền, ảnh mẫu, chuẩn hoá ảnh? (b) Khách mới **khác miền** (lò hơi, thiết bị) — phần nào của hệ thống còn dùng được, phần nào phải làm lại, khách phải cung cấp gì?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai; tách rõ điều **đã có số** và điều **suy đoán**. Không bịa nguồn, không bịa số.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời |
|---|---|---|
| Claude AutoLine (nội bộ, không độc lập — trả lời trước khi gửi) | 2026-10-31 | `ALN-CONS-025/claude_20261031.md` — dùng làm đối chiếu khi tổng hợp |
| Copilot (Andy gửi) | 2026-10-31 | `ALN-CONS-025/copilot_20261031.md` → [ALN-CONS-026](ALN-CONS-026_20261031_CONSULTATION_REPORT_GPT_ZEROSHOT_TEN_NHAT_QUAN.md) |
| Grok (Andy gửi) | 2026-10-31 | `ALN-CONS-025/grok_20261031.md` → [ALN-CONS-026](ALN-CONS-026_20261031_CONSULTATION_REPORT_GPT_ZEROSHOT_TEN_NHAT_QUAN.md) |
| GPT (Andy gửi, nguyên phiếu v0.7) | 2026-11-01 | `ALN-CONS-025/gpt_20261101.md` → [ALN-CONS-026](ALN-CONS-026_20261031_CONSULTATION_REPORT_GPT_ZEROSHOT_TEN_NHAT_QUAN.md) v0.20 §2.5 |

**Nguồn số §1.2 (dự án trước LVL, chỉ đọc, V2 — đọc 2026-10-31):** A1 LVL-RPT-022 `TEAM_REPO_README_EN.md` dòng 88–97 · A2, A3 LVL-EXP-038 v1.2 §4 bảng chấm ngược dòng 87–93 · A4 LVL-RPT-032 §4 · A5 LVL-RPT-031 §1, LVL-RPT-032 §5.1 · A6 LVL-RPT-031 §1, §3 R2 · A7 ALN-REF-008 §11b (1) R4 · A8 LVL-RPT-028 §9.1–9.2 · A9 LVL-RPT-028 §3, LVL-EXP-044 · B1–B3 LVL-EXP-037 v1.3 §5 câu 3, LVL-RPT-028 §9.2, LVL-RPT-022 thử Colab 4–6 · B4 LVL-RPT-031 §1, LVL-RPT-032 §4 · B5 LVL-EXP-037 dòng 137 · B6 LVL-EXP-053 dòng 147, LVL-RPT-029 §2.4 · B7 LVL-RPT-022 thử Colab 3 · B8 LVL-EXP-018 · C1 = A2 / A3 · C2 LVL-EXP-022 · C3 LVL-EXP-023 · C4 LVL-RPT-032 §0, ALN-REF-008 §11b · D1 LVL-EXP-034 · D2, D5 LVL-RPT-032 §4 · D3 LVL-EXP-052 §5 · D4 LVL-EXP-035 · phân bố lớp LVL-RPT-028 §5. · **G5 thuộc tính / số đo** ALN-REF-011 `huong_dan_phan_biet.html` §2 (7 cặp dễ lẫn, số đo trên Hydro). · **H-a** `configs/projects/autoline.project.yaml` doi_chieu + ALN-FID-007 §3.1 (box theo lớp, tổng 3.864) + FID-007 §3.2 C1 (53 / 193) + ALN-EXP-011 §1 (70,7 %, 6 khung) + ALN-RPT-007 §3b R16 (1.250 / 991) + LVL-RPT-028 §3 (82–88 %) + LVL-RPT-028 §4 (~22 px) · **H-b** LVL-EXP-010 §0 · LVL-EXP-012 §0 / §5 · LVL-EXP-013 §0 · LVL-EXP-009 §0 · LVL-EXP-007 §0 · LVL-RPT-028 §9.1 · **H-c** LVL-EXP-004 §0 · LVL-EXP-014 §0 · LVL-EXP-040 §0 · LVL-RPT-028 §4 · LVL-RPT-032 §5.2 · LVL-RPT-028 §9.1 + ALN-EXP-003 §4 · **H-d** LVL-RPT-028 §9.1–9.2 · **H-e** LVL-RPT-028 §9.1 (s1b002) · LVL-RPT-032 §4 · LVL-RPT-032 §5.3 · LVL-RPT-032 §0 · **H-f** ALN-EXP-012, 013, 011, 003 README §5 · **I** ALN-CONS-024 v0.4 + hàng đợi #284–#287. · **E1** LVL-REF-003 dòng 11, 27 (Auto_Label RF-DETR expA F1 80,6 → 83,05; test một lần 68,2) + LVL-EXP-009 §0 (44 khung sạch F1 0,64) · E2 = A2, A3, A9 · **E3** LVL-RPT-032 §0, §6 (EXP-056 R@10 0,52 / P 0,60; bỏ mold 0,62) + ALN-REF-008 §11b · **F1** ALN-REF-007 §3.2 (bài báo tr. 4) · **F2** AutoLine backlog ALN-041 (bài kiểm 20 box, V0) · F3 = D4 · F4 LVL-EXP-038 §4 · F5 LVL-EXP-038 dòng 94 · F6 LVL-RPT-028 §5.

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.7 | 2026-10-31 | Andy #288 "rà lại phản biện ở trên và các kết quả thử nghiệm của LineVue Hydro … bổ sung vào tư vấn càng chi tiết càng tốt, kể cả phải làm lại thiết kế từ đầu": §1.2 **H** kết quả chi tiết (H-a dữ liệu · H-b đường học Hydro theo lớp / số vết · H-c VLM thêm · H-d SAM 3 · H-e cả chuỗi + công người · H-f thí nghiệm dự án hiện tại) · **I** tranh luận nội bộ I1–I7 · §1.6 **Q13** thiết kế lại từ đầu rồi so với S1–S8 |
| v0.6 | 2026-10-31 | Andy #287 "GPT rất giỏi về ngữ nghĩa … chỉ khác từ viết … công nghiệp không thể nói khác quá nhiều từ … định nghĩa chi tiết rõ về kỹ thuật như specification và hàng loạt từ kỹ thuật như từ điển … ngữ nghĩa predict lọt vào corpus thì biết ngay từ gì … Andy test bent / spaced, deposit / welded, long scratch / crush sai nhiều … suy luận thế nào để cải thiện đoán chữ": §1.4 thêm **G5** (từ điển kỹ thuật + thuộc tính đo được từ bảng phân biệt chuyên gia + luật) · §1.6 **Q12** (a)–(e) |
| v0.5 | 2026-10-31 | Andy #286 "theo cách này sẽ theo đúng chuyên gia. vì Andy hay ai đó không thể thay chuyên gia. bổ sung ý này vào cho tư vấn": H6 thêm lý do cốt lõi (model học nhãn chuyên gia mang chuẩn chuyên gia; người duyệt chỉ sửa lỗi rõ) · Q11 thêm (a) giới hạn lập luận, (b) luật duyệt không trôi chuẩn, (c) đo đúng chuẩn khi gold do người không chuyên vẽ |
| v0.4 | 2026-10-31 | Andy #284 phản biện "cùng miền phải vẽ lại như LineVue … có cách nào đơn giản hơn … train Hydro tới ngưỡng, data mới cho vào là tự nhận dạng … dùng chính model Hydro AutoLine detect vẽ trước, reviewer chỉnh sửa, cho vào train … lần tới làm được như GPT Astra": §1.4 thêm **H6** + §1.6 **Q11** |
| v0.3 · sửa mã | 2026-10-31 | Bảng §1.2 G đổi mã G1–G8 → **S1–S8** (trùng mã phương án G1–G4 ở §1.4); bản đã chép trước đó dùng G1–G8 |
| v0.3 | 2026-10-31 | Andy #280 "phần dataset đã chọn Hydro gold, đã split, sau đó đưa LineVue vào từ từ … nên đề cập cho AI hiểu ngay từ đầu liệu có nên đổi toàn bộ pipeline hay tiếp tục": §1.2 **G** chiến lược dữ liệu + pipeline đang làm (G1–G8, trạng thái từng bước) · §1.1 + §1.6 **Q0** câu gốc "tiếp tục hay đổi toàn bộ", trả lời trước |
| v0.2 | 2026-10-31 | Andy #279 "đã nêu tư vấn 2 phần chưa? …": §1.1 chia **PHẦN 1** (lưu đồ James, tự do cải tiến trong khung) / **PHẦN 2** (tự do đổi lưu đồ / model, giữ zero / few-shot; được train model nền trên dataset chuẩn trước) · §1.2 **E** 3 lần thử lớn của Andy (RF-DETR + Mask2Former Hydro F1 80,6–83 % · VLM + SAM 3 LineVue GPT F1 0,44 / R 0,31 · kết hợp RF-DETR + Qwen + SAM 3 R@10 0,52, bỏ `mold` 0,62, hỏng vì box / `mold` sai chuẩn) · **F** vấn đề chuẩn / gold (chuyên gia 5 vòng · Andy khớp lớp chuyên gia 11 / 20) · §1.4 Phần 2 H1–H5 + khách khác miền · Q8–Q10 |
| v0.1 | 2026-10-31 | Soạn phiếu vòng 2 (Andy hàng đợi #278): đọc báo cáo LVL RPT-022, 028, 029, 031, 032 + EXP-022, 023, 034, 035, 037, 038, 044, 052, 053 → 25 kết quả chắt lọc A1–A9 · B1–B8 · C1–C4 · D1–D5 + 5 ý chưa thử · 4 phương án G1–G4 · 7 câu hỏi (câu chính: vì sao GPT tìm được, đặt tên được nhưng không nhất quán) |
