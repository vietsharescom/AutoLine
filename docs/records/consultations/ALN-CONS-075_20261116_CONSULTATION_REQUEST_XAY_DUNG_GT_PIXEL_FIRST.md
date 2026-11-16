# ALN-CONS-075 — Phiếu xin tư vấn: xây dựng ground truth theo kiến trúc mới, đi từ pixel rồi người xác nhận (nhãn vận hành + Gold, đủ LineVue + Hydro, 8 lớp)
ID: ALN-CONS-075 | Version: v0.1 | Status: ĐÃ GỬI Copilot (trả lời 16/11, nguyên văn `ALN-CONS-075/copilot_20261116.md`; [báo cáo tổng hợp](ALN-CONS-075_20261116_CONSULTATION_REPORT_TONG_HOP_XAY_DUNG_GT_PIXEL_FIRST.md)) · ĐÃ GỬI Grok (trả lời 16/11, `ALN-CONS-075/grok_20261116.md`) · ĐÃ GỬI GPT (trả lời 16/11, `ALN-CONS-075/gpt_20261116.md`) — đủ 3 AI | Date: 2026-11-16
Loại: PHIẾU YÊU CẦU
Gửi: GPT · Grok · Copilot — **tệp tự đủ** (không cần đọc kho mã)
Ai soạn: Claude (AutoLine), theo Andy Tin #1890 / #1892 (*"cho tôi giải pháp xây dựng GT theo kiến trúc mới đi từ pixel sau đó người verify"* · *"viết cho tôi consultation request việc này, có mô tả đã và đang làm gì rồi trên kiến trúc mới và ngày hôm qua đã đạt được gì từ kiến trúc mới"*)
Liên quan: QĐ 222 · 313 · 319 · 322 · 324 · 325 · 327 · 347 · 348 · 349 · CONS-066 / 067 / 068 / 070 / 071 / 074 · ALN-RPT-046 (kế hoạch) · ALN-RPT-048 (báo cáo 15–16/11) · EXP-113 (V4 quy chuẩn vẽ) · EXP-134 / 137 / 138
Hai bảng: dữ liệu = DATASET_TABLE (`data/DATASET_TABLE.xlsx`) · đặc tả = Sổ đặc tính REF-018 V3 (`ALN-REF-018_V3_SO_DAC_TINH.xlsx`)

Ký hiệu độ chắc trong phiếu: **V0** đã kiểm trên tệp / số đo trong dự án · **V1** suy ra từ số đo · **V2** số cũ, chưa đo lại · **V3** ý kiến / ước lượng.

---

## 0. Bối cảnh ngắn (đọc trước)
**AutoLine** là pipeline **tự gán nhãn lỗi trên ảnh cáp điện cao thế**. Mục đích là **giảm công người gán nhãn**: máy điền sẵn vị trí, lớp và mask; người chỉ xác nhận hoặc sửa. Một người làm (Andy, không phải chuyên gia lỗi cáp) cùng AI. Train trên máy local (RTX 2060). GPT được dùng nhưng tính tiền theo lượt và phải hỏi trước khi chi.

**Hai nguồn dữ liệu:**
| Nguồn | Mô tả | Nhãn có sẵn |
|---|---|---|
| **LineVue** (khách) | 2.241 ảnh, 17 video quay robot chạy dọc cáp; ảnh là khung trích từ video | Không có nhãn chuyên gia dùng được. Nhãn cũ v1.5 **bị khoá, không dùng** vì vẽ sai chuẩn. Có các bộ nhỏ do Andy vẽ / xếp lớp: pilot 25 ảnh · E3 20 ảnh · Q4 30 ảnh · bộ xếp lớp 345 box |
| **Hydro** (CableInspect-AD, công khai) | 4.798 khung, 18 video = 3 cáp × 2 mặt × 3 lượt; 193 vết, 3.864 box | Box chuyên gia, 7 lớp, có mức độ |

**Cây lớp AutoLine (chuẩn chung cho máy và người, QĐ 324):** 8 lớp + OTHER = LONG_SCRATCH · ABRASION · CRUSHED · BENT · SPACED · BROKEN · WELDED · DEPOSIT. UNCERTAIN là trạng thái, không phải lớp. **Không nguồn nào có đủ 8 lớp:** LineVue gần như không có BROKEN / BENT / SPACED (pilot: 0 vết); Hydro không có ABRASION.

## 1. Kiến trúc mới (từ 14–15/11) — khác kiến trúc cũ ở đâu
| | Kiến trúc cũ | Kiến trúc mới (QĐ 313 / 319 / 322 / 324) |
|---|---|---|
| Chuẩn | 7 lớp Hydro + box chuyên gia | **Cây lớp AutoLine + Sổ đặc tính có đo** (mỗi lớp có định nghĩa và số đo pixel theo đơn vị sợi) |
| Đi từ | box người vẽ | **pixel**: máy đo vết bằng pixel; box người chỉ cho **vị trí + tên lớp + mức** (QĐ 222) |
| Nhãn train | model học tái tạo nhãn người vẽ | **tiêu chuẩn sinh nhãn → người xác nhận** → model học thêm (CONS-070 G1) |
| Gold | Hydro GT là gold chính | **Gold riêng từng nguồn**, vẽ theo một quy chuẩn chung (V4). Gold là **cổng chấm**, không phải điều kiện để bắt đầu; chưa có Gold → kết quả "NOT EVALUABLE" (QĐ 322) |
| Hydro GT | gold | chỉ là nguồn ảnh + vị trí vết + mẫu đo đặc tả (QĐ 324) |

**Luồng chính (rút gọn):** tiếp nhận + gán vai trò video (DEV · CALIBRATION · tập đo công · giữ chỗ Gold) → tìm ứng viên (RF-DETR 1 lớp + vùng pixel lệch nền + GPT Discovery tuỳ chọn) → kho ứng viên → **máy đo đặc tính theo sổ** → gọi lớp (máy DINOv2 + chỉ tiêu, GPT là một phiếu) → chính sách quyết định (PREFILL / người xem / mâu thuẫn / không chắc) → **người xác nhận** → nhãn đã xác nhận → train → **Good enough**: chấm trên Gold (cổng chất lượng) + đo công người (cổng công) → PASS / FAIL / INCONCLUSIVE / NOT EVALUABLE.

## 2. Đã làm gì trên kiến trúc mới (13–16/11)
| Bước | Nội dung | Trạng thái |
|---|---|---|
| V1 | Cây lớp 8 lớp + OTHER, bảng ánh xạ lớp các nguồn | ✅ |
| V2 | Sổ đặc tính REF-018 V3: định nghĩa lớp · đặc tính theo `feature_id` · trạng thái 7 bậc · công thức đo | ✅ (đang bổ sung số) |
| V3 | Kiểm kê + chia tập theo video. Kết quả rà chéo (CONS-074): **không còn tập LineVue nào độc lập sạch hoàn toàn**. `_14` = Gold v1 có hạn chế (Andy đã xem ảnh theo nhóm); `_09` = pilot đo công; E3 = DEV | ✅ |
| V4 | **Quy chuẩn vẽ** (Annotation Spec, EXP-113): 5 loại hình học (box RF · vùng pixel · `tight_box` · vùng cho người xem · box train), luật nối / tách mảnh, G1–G3 hỗ trợ vẽ Gold | ⏳ README v1.0 đã duyệt; **chưa chạy Bước 0** |
| Nháp vận hành | RF-DETR 1 lớp (train trên Hydro) làm nháp, GPT tắt (QĐ 311) | đang dùng |
| Cổng VLM | Lớp code chung cho GPT / Qwen gọi tên (FID-026) | ✅ phần lõi, 18 test |
| Gold hỗ trợ không rò (QĐ 325) | **G1** người khoanh, máy đo (đơn vị sợi, độ tối so nền, dài) và hiện định nghĩa / ảnh mẫu; máy **không chỉ chỗ** · **G2** vẽ 2 lượt: lượt 1 tự vẽ → khoá → lượt 2 hiện gợi ý (trộn, ẩn nguồn) để bổ sung vết sót · **G3** gợi ý lấy từ nguồn **không thuộc cấu hình đang chấm** | quyết định, chưa làm |

## 3. Kết quả ngày 15–16/11 (0 USD, không gọi GPT mới)
| Thử nghiệm | Câu hỏi | Kết quả (V0) |
|---|---|---|
| **EXP-137** | Máy gọi đúng 7 lớp Hydro tới đâu (vết chưa học, chia theo cụm vết) | **Máy (DINOv2 + 17 chỉ tiêu pixel) macro-F1 0,744** [KTC 0,67–0,81] ↔ **GPT zero-shot 0,567**. Máy hơn 6 / 7 lớp; GPT chỉ hơn ở SCRATCH (0,92). **Trên cáp chưa học: 0,607.** Lớp yếu nhất BENT 5 / 15, hay nhầm sang SPACED |
| | F1 theo lớp (máy) | SPACED 0,94 · WELDED 0,88 · BROKEN 0,84 · DEPOSIT 0,80 · SCRATCH 0,79 · CRUSHED 0,62 · BENT 0,33 |
| **EXP-138** | LineVue 3 lớp: đo trên **khối pixel máy tự gom** (theo nền chuẩn hoá dọc sợi) thay vì cả box có tốt hơn không | Khối ≈ box (chênh −0,014, KTC chứa 0). Khối giúp ABRASION (0,59 → 0,65). **42 % vết SCRATCH mảnh không ra khối.** Máy 0,69 ↔ GPT 0,47 trên 216 box chung; DEPOSIT máy 0,65–0,74 ↔ GPT ≤ 0,22 |
| **EXP-134** (chạy 15/11, 1,91 USD) | GPT gọi tên 3 lớp LineVue: ảnh trần (A) ↔ ảnh + **thẻ số đo pixel** (B) | A 0,362 → B 0,446 (+0,084, KTC theo video [0,001–0,211]: mới là tín hiệu). GPT gạt 47–57 % lỗi thật thành "không lỗi", do câu ngưỡng mức độ trong prompt |
| Khảo sát BENT | Andy xem 15 vết BENT Hydro | Andy chỉ ra 5 dấu hiệu nhìn được, và **2 / 15 box chuyên gia đặt lệch chỗ** (box trùm vết khác, BENT thật là khe bên cạnh) |

**Rút ra:** (1) **gọi tên lớp bằng pixel (DINOv2 + chỉ tiêu) đã có bằng chứng** tốt hơn GPT zero-shot ở cả hai nguồn. (2) **Tìm chỗ lỗi bằng pixel chưa được chứng minh.** Box trong EXP-138 do RF / GPT đặt sẵn, khối pixel chỉ gom bên trong box. Lần duy nhất máy tự tìm deposit bằng "vết tối rõ nhất" (không có box) trúng ≈ 15 / 40 (V0, ALN-235). (3) **Box người không ổn định:** BENT 2 / 15 lệch chỗ; Andy xem lại và đổi 21–27 box crushed → long scratch mỗi bộ (QĐ 138); mắt người vẽ to / nhỏ không đều (QĐ 222).

## 4. Vấn đề cần tư vấn
Chúng tôi cần **một quy trình xây GT** đúng kiến trúc mới: **máy đi từ pixel, người xác nhận**, dùng được cho cả LineVue và Hydro, đủ 8 lớp. Các mảnh đã có, nhưng **chưa ghép thành một quy trình**, và có 3 lỗ hổng chưa ai trả lời:
1. **Máy "bám pixel" đúng tới đâu.** Từ một box hoặc một điểm người chỉ, máy gom ra mask / box vết. Độ đúng theo từng lớp **chưa đo**. Đã biết: SCRATCH mảnh 42 % không ra khối; mask SAM cho vết dài mảnh chỉ đạt khoảng 0,36–0,40 (V2, số cũ). *[Sửa sau khi gửi, 16/11: số V0 EXP-099 — SAM 3 từ box Hydro, IoU trung vị: scratch 0,22 · spaced 0,17 · bent 0,31 · lớp mảng / khối 0,47–0,59.]*
2. **Gold Hydro theo 8 lớp.** QĐ 324 bỏ vai trò gold của Hydro GT nhưng chưa đặt gì thay vào.
3. **Gold có bị "máy tự chấm bài mình" không** khi chính công cụ bám pixel / đo đặc tính cũng là một phần của hệ thống đang được chấm.

## 5. Phương án nháp của Claude (để các bạn phản biện, chưa quyết)
**Tầng A — nhãn vận hành (DEV / train):**
1. **Tìm chỗ:** RF-DETR 1 lớp **cộng** dò vùng lệch nền / phá vân trên **cả dải cáp**. Với Hydro, box chuyên gia chỉ là gợi ý vị trí: máy dò vết / khe trong vùng box nới thêm 1 chiều dài box.
2. **Bám pixel:** máy gom khối / mask vết (nền chuẩn hoá theo sợi, SAM 3). **Box sinh ra từ mask**, người không vẽ tay.
3. **Đo:** đo đặc tính theo sổ (`feature_id`).
4. **Gợi lớp:** máy DINOv2 + chỉ tiêu; GPT là một phiếu cho SCRATCH.
5. **Người xác nhận** trên tấm kiểm: giữ · sửa lớp · xoá · thêm điểm. Không vẽ lại.

**Tầng B — Gold (chấm):**
1. **Lượt 1 (G1):** người **chấm điểm hoặc khoanh thô** chỗ lỗi. Máy **bám pixel** thành mask / box và hiện số đo. Máy không chỉ chỗ, không gợi lớp.
2. **Lượt 2 (G2 / G3):** hiện gợi ý chỗ sót, lấy từ nguồn **không thuộc cấu hình đang chấm**.
3. **Gold riêng từng nguồn:** LineVue `_14` (+ video mới khi khách gửi); Hydro: giữ chỗ **1 cáp** không train, làm lại theo cách trên cho 8 lớp. Lớp nào một nguồn không có thì ghi INCONCLUSIVE theo lớp, không gộp để báo PASS.

**Bước đo trước khi chốt (0 USD, trên dữ liệu đã có):** độ đúng của bám pixel theo lớp (từ điểm / box ra vết) và số vết pixel candidate tìm thêm được ngoài RF.

## 6. Câu hỏi (trả lời theo số; nêu độ chắc V0–V3 cho mỗi ý)
**Q1. Hai tầng có đúng không?** Tách "nhãn vận hành do máy sinh, người xác nhận" với "Gold do người dẫn, máy bám pixel" có hợp lý không? Có cách nào tốt hơn cho một người, ít công?

**Q2. Gold và tính độc lập.** Ở lượt 1, công cụ bám pixel + đo đặc tính cũng nằm trong hệ thống đang chấm. Gold có bị thiên lệch về phía hệ thống không? Cần giữ / tách / đóng băng phần nào (vd khoá phiên bản công cụ bám pixel riêng cho Gold) để số chấm không bị lạc quan?

**Q3. Cách bám pixel theo lớp.** Từ điểm / box ra mask cho: vết dài mảnh (SCRATCH), vùng mài mòn (ABRASION), vết bẩn bám (DEPOSIT), lõm / dập (CRUSHED), khe sợi (SPACED / BENT), sợi đứt (BROKEN). Phương pháp nào nên thử (SAM click, region growing trên nền chuẩn hoá theo sợi, active contour, phân đoạn theo hướng vân…)? **Đo độ đúng của bám pixel thế nào** khi chưa có GT pixel đáng tin: thước gì, cỡ mẫu bao nhiêu, người chấm thế nào?

**Q4. Tìm chỗ.** Máy dò vùng pixel trên cả dải cáp bổ sung cho RF 1 lớp. Đo lợi ích (vết thật tìm thêm ↔ báo sai thêm ↔ công người) thế nào khi Gold chưa sẵn sàng? Ngưỡng nào thì đáng đưa vào luồng?

**Q5. Làm lại GT Hydro theo 8 lớp.** Dùng box chuyên gia làm gợi ý vị trí, máy tìm vết pixel gần đó, Andy xác nhận. (a) Có nên làm không, hay giữ Hydro GT như nguồn tham khảo? (b) Giữ chỗ cáp nào làm Gold Hydro, vì chỉ có 3 cáp? (c) Box chuyên gia lệch: khi máy và chuyên gia khác nhau, ai thắng, và ghi lại thế nào?

**Q6. Người xác nhận.** Andy là người duy nhất và không phải chuyên gia. Quy trình xác nhận nên gồm những thao tác nào? Xem hết hay xem mẫu? Đo độ ổn định của chính người xác nhận thế nào (vd xem lại mù sau ≥ 1 tuần)? Khi nào cần người thứ hai?

**Q7. Gợi lớp và hiệu ứng neo.** Máy gợi lớp tốt (0,74 trên Hydro), nhưng người dễ bị neo vào gợi ý. Ở tầng A có nên hiện gợi ý lớp không? Ở Gold có nên chỉ hiện số đo mà không hiện lớp không? Đo mức neo thế nào?

**Q8. Thứ tự làm.** Với 0 USD và dữ liệu đã có, nên làm gì trước, theo thứ tự nào, và tiêu chí dừng / đi tiếp của mỗi bước là gì?

**Q9. Chúng tôi đang hiểu sai ở đâu?** Có điểm nào trong kiến trúc pixel-first hoặc phương án §5 mà các bạn thấy sai hoặc rủi ro lớn chưa được nêu?

## 7. Ràng buộc (không đổi)
- **Gold không bao giờ được train**, không dùng để chỉnh ngưỡng / prompt / RAG.
- Nhãn LineVue v1.5 cũ bị khoá, không dùng làm thước / train / căn cứ.
- Chạy local (RTX 2060); GPT dùng được nhưng phải hỏi trước khi chi tiền.
- Một người gán nhãn (Andy). Khách chỉ đề xuất mô hình, không ép dùng GPT / Qwen / SAM; mục tiêu là **giảm công người**.

## 8. Cách trả lời mong muốn
- Trả lời Q1–Q9 theo số, mỗi ý có độ chắc (V0–V3) và lý do.
- Phần nào đồng ý với §5 thì nói ngắn; phần nào phản đối thì nêu phương án thay và cách kiểm.
- Cuối bài: **3 việc đầu tiên nên làm**, mỗi việc có đầu vào, phép đo và tiêu chí đạt.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-16 | Tạo theo Andy Tin #1892 — DRAFT, chờ Andy xem rồi gửi |
