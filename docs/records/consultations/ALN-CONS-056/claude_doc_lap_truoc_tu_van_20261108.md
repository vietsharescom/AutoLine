# ALN-CONS-056 — Ý kiến độc lập của Claude AutoLine (viết TRƯỚC khi đọc tư vấn ngoài)
Ngày: 2026-11-08 17:04 −05:00 · Người viết: Claude AutoLine · Phiếu được trả lời: [ALN-CONS-056 v0.2](../ALN-CONS-056_20261108_CONSULTATION_REQUEST_EXP046_GOP_U2_GOP_XIEN.md) §1
Andy (08/11): *"claude báo cáo tôi phương án tốt nhất tư vấn cho đúng consultation request 056 này. lưu vào trước khi mở các tư vấn khác độc lập."*

**Cam kết độc lập:** khi viết tệp này, Claude **chưa đọc** câu trả lời của GPT / Copilot / Grok cho CONS-056 (không mở `Andy_Note/GPT.md`, `COPILOT.md`, `GROK.md` từ khi soạn phiếu). sha256 tệp này ghi ở PROJECT_STATUS hàng đợi phiên 28 dòng 20 → khi tổng hợp sau, không được sửa tệp này; khác biệt với tư vấn ngoài ghi ở báo cáo tổng hợp.
Mức bằng chứng: **V0** số đếm thật · **V1** suy / tính lại từ số · **V3** ý kiến.

## 1. Phương án Claude chọn — tóm tắt
**Chọn B có sửa (B′): chạy ngay phần chẩn đoán (0 USD, vài phút CPU), KHÔNG chọn biến thể gộp cho tới khi thước pilot + Q4 được vẽ lại theo REF-016 v1.1 (ALN-197); thay "gộp xiên ± 20°" bằng luật gộp trên trục xoay theo góc sợi; bỏ lưới 2 × 2.**
1. **Thứ tự việc:** ALN-197 vẽ lại thước (**pilot trước, rồi Q4**) → ALN-199 âm khó bụi / mốc (dùng kết quả truy nguồn) → luật gộp (EXP-046 phần chọn). Lý do chính: thước pilot vừa là **tập chọn** vừa là **nhãn train RF-DETR**, và thiếu 30 %.
2. **EXP-046 ngay bây giờ chỉ làm `chan_doan`** (a) F060 + đếm box RF ≥ 0,5 bị U2 bỏ · (b) truy nguồn 85 box audit · (c) box audit bị bỏ / gộp theo biến thể. Kết quả (b) phục vụ **cả** ALN-199 lẫn luật gộp.
3. **Luật gộp đề xuất cho bước chọn (sau thước mới):** thử **2 thay đổi riêng rẽ**, không gộp lưới:
   - **U2r** — box RF điểm ≥ 0,5 chứa mảnh GPT → giữ box RF (τ = 0,5 cố định trước, báo nhạy 0,4 / 0,6 chỉ để mô tả);
   - **Gθ** — `gop_vet_dai` tính trên **trục xoay theo góc sợi θ** thay cho trục ảnh (chồng ≥ 50 % theo trục vuông góc sợi + khe ≤ 0,5 sợi theo trục sợi). θ = 0 → đúng luật hiện hành. Không cần tham số "± 20°".
   - Kết hợp chỉ khi cả hai đạt riêng.
4. **Không dùng WBF / Soft-NMS / GPT xác minh ở bước này** (lý do Q6 / §1.4 D).
5. **Tiêu chí chọn** đổi sang **chênh cặp theo ảnh** (paired, bootstrap theo video) + G2c; chấp nhận kết quả INCONCLUSIVE nếu 23 ảnh không đủ — không hạ ngưỡng.

## 2. Trả lời từng câu (Quan điểm · Lý do · Nguồn · Độ tin cậy)

**Q1 — Ưu tiên sửa bước gộp?** **Không phải ưu tiên 1.** Thứ tự: vẽ lại thước → âm khó N01 → luật gộp.
Lý do: (1) lỗi hình học chỉ 9 / 85 (11 %) trong box xoá; FN "máy lệch" 17 / 25 lớn nhưng phần lớn gắn với thước vẽ rộng (`gt_rong` 9 / 25 ô FN) → sửa thước sẽ tự giảm một phần FN này mà không cần đổi luật gộp; (2) **thước pilot thiếu 30 %** và đó là **nhãn train RF-DETR**: vết thật không vẽ = mẫu âm sai → model học **bỏ qua vết thật**. Vẽ lại pilot sửa cả train lẫn thước đo; (3) rác N01 lớn nhất (43 % rác) → âm khó có đòn bẩy lớn hơn gộp. Luật gộp vẫn làm, vì rẻ, nhưng sau.
Nguồn: EXP-045 `ket_qua.json` (V0). Độ tin cậy: **vừa–cao**.

**Q2 — Tách lỗi luật gộp khỏi lỗi thước rộng mà không vẽ lại?** Dùng chỉ số **không phụ thuộc kích thước box thước**:
- **R tâm** (đã có) + **độ phủ dọc vết**: phần trăm chiều dài box thước (chiếu lên trục sợi) được hợp các box máy phủ. Thước rộng không làm giảm độ phủ; máy cắt vụn không làm giảm độ phủ nhưng làm tăng "số box / vết thước" → hai số này tách được "đúng chỗ – sai hình" khỏi "không thấy".
- **Số box máy / vết thước** (khử vụn): > 1 = máy cắt vụn hoặc thước gộp; kết hợp thẻ audit `gt_rong` để phân xử trên ô đã audit.
IoU trên mask vết là tốt nhất nhưng chưa có mask vết LineVue → không chặn việc chờ nó.
Nguồn: suy luận (V3); tương tự chấm "hit-rate / coverage" dùng cho vật mảnh dài. Độ tin cậy: **vừa**.

**Q3 — Chấm EXP-046 trên Q4 hiện tại?** **Không chấm để quyết.** Nếu chạy, chỉ in kèm nhãn **"thước cũ — không dùng chọn"**, cạnh số G3b hiệu chỉnh theo audit. Chọn và đọc Q4 một lần **sau khi** Q4 vẽ lại (ALN-197). Độ tin cậy: **cao**.

**Q4 — Box to chứa mảnh nhỏ: giữ cái nào?** Quyết theo **điểm RF + độ phủ**, không theo nguồn cố định:
- RF ≥ τ chứa mảnh GPT và các mảnh nằm **cùng làn** (theo trục sợi) → giữ box RF (mảnh là vụn của cùng vết) = U2r.
- Mảnh nằm **khác làn** trong box RF (box RF trùm nhiều vết song song) → giữ các mảnh, bỏ box RF (theo V8 / V9: box ôm sát; vùng dày đặc xử lý riêng ALN-210).
Không có chuẩn công bố cho "hợp nhất 2 detector khi 1 nguồn không có điểm"; cách thông dụng là gán **điểm giả** cho nguồn không điểm rồi WBF / NMS — chính là cái U2 đang làm với 2,0 cố định, và F060 cho thấy nó sai ở ca chứa.
Nguồn: Solovyev et al. 2021, *Weighted Boxes Fusion* (Image and Vision Computing 107) — cần điểm hiệu chỉnh mỗi nguồn. Độ tin cậy: **vừa**.

**Q5 — Ngưỡng τ cho U2r?** **Cố định τ = 0,5 trước khi chạy**, báo 0,4 / 0,6 chỉ để mô tả. Lý do: 23 ảnh không đủ để quét lưới mà không quá khớp; 0,5 là mức đã dùng (`iom 0,5`, RF gate 0,3 → 0,5 là "chắc hơn gate rõ ràng"). Hiệu chỉnh điểm RF (reliability curve) cần ≥ vài trăm box có nhãn — để sau Stage 1. Độ tin cậy: **vừa**.

**Q6 — WBF / Soft-NMS / gộp cụm?** **Không dùng lúc này.** WBF **trung bình toạ độ** — với box mảnh dài, trung bình 1 box dài + 1 mảnh ngắn cho box không khớp cái nào; WBF cần điểm cả 2 nguồn (GPT không có). Soft-NMS chỉ hạ điểm, không giải quyết "box chứa"; GPT không có điểm để hạ. Gộp cụm (DBSCAN theo tâm) là luật vùng dày đặc → để ALN-210. Độ tin cậy: **vừa–cao**.

**Q7 — Đo khe theo hướng vết cho box thẳng?** **Xoay hệ trục theo góc sợi θ** (đã đo `goc_soi`, −12…−16°): chiếu 4 góc mỗi box lên trục u (dọc sợi) và v (vuông góc sợi) → mỗi box thành 2 khoảng [u0,u1] × [v0,v1]. Gộp khi **chồng theo v ≥ 50 % khoảng hẹp hơn** (cùng làn) và **khe theo u ≤ 0,5 sợi**. Đây là `gop_vet_dai` hiện hành tổng quát hoá (θ = 0 → y hệt) — test được bằng đúng test cũ. Không cần chuyển sang OBB trước; box thẳng chiếu lên trục xoay hơi phình nhưng vết mảnh nên sai lệch nhỏ. Độ tin cậy: **vừa–cao** (V3, cần test).

**Q8 — ± 20° và 0,5 sợi?** **Bỏ ± 20°** (luật Gθ không cần). Giữ **0,5 sợi** — đã chọn ở EXP-044 và Andy giữ (QĐ 164 / 166), không mở lại. Nếu muốn có cơ sở, **đo phân bố khe giữa các đoạn cùng vết trên box người vẽ theo REF-016 v1.1** — chỉ trên thước **mới** (thước cũ vẽ rộng sẽ làm lệch). Độ tin cậy: **vừa**.

**Q9 — Chặn gộp nhầm?** (1) 2 vết song song khác sợi: điều kiện chồng theo trục v (vuông góc sợi) chặn tự nhiên (lệch ~1 sợi → không chồng); (2) khác lớp / dính vệt đen dọc biên (F141): detector 1 lớp **không chặn được bằng luật** → **không gộp box có tâm trong dải biên cáp** (~0,5 sợi từ mép mask) với box ngoài dải biên — rẻ, nhắm đúng ca F141 / vết dọc biên; (3) vùng dày đặc: **giới hạn chuỗi** — không gộp khi cụm > 4 box trong 1 sợi × 2 sợi → giao cho luật vùng (ALN-210). Cả (2) (3) là tham số mới → chỉ thêm nếu `chan_doan` (c) cho thấy gộp dính rác ≥ vài ca. Độ tin cậy: **vừa**.

**Q10 — Rủi ro chọn quá khớp?** **Cao** với 4 biến thể × 23 ảnh × 2 seed. → **2 thay đổi riêng rẽ** (U2r, Gθ), mỗi cái so U2; kết hợp chỉ khi cả hai đạt. Số so sánh 2 thay vì 3, mỗi kết luận gắn 1 cơ chế. Độ tin cậy: **cao**.

**Q11 — Ngưỡng theo nhiễu?** **Có.** Dùng **chênh cặp theo ảnh** (cùng ảnh, cùng seed, biến thể − U2) → trung bình + KTC 95 % bootstrap **theo video**. Chọn khi: KTC trên của Δ thao tác < 0 **và** trung bình ≤ −0,1 **và** Δ R @ 0,3 ≥ −0,02 **và** G2c. 23 ảnh thường cho KTC rộng → nhiều khả năng **INCONCLUSIVE** — đó là câu trả lời trung thực, không hạ ngưỡng. Độ tin cậy: **vừa–cao**.

**Q12 — Trọng số thời gian thao tác?** **Chưa.** Không có số đo thời gian tin được (EXP-045 cột giây không dùng được). Bịa trọng số = số giả. Giữ đếm không trọng số làm chính; **đo giờ thật** ở lô Stage 1 kế (Kinectrics đo giờ người — QĐ 119) rồi mới có trọng số. Độ tin cậy: **cao**.

**Q13 — A / B / C / D?** **B′** (§1 trên): B + luật Gθ + 2 thay đổi riêng + tiêu chí cặp. C (WBF) và D (GPT xác minh) không ở bước này; D đáng là 1 thí nghiệm riêng **sau** khi biết (b) rác từ nguồn nào. Độ tin cậy: **vừa–cao**.

**Q14 — "Precision thấp không chủ yếu do detector sinh rác" có đúng?** **Đúng hướng, nhưng cần nói chặt hơn.**
- Tính lại theo nhóm (V1): rác thật A **42,5 %** (17 / 40) · C **37,1 %** (13 / 35) · B 50 % (5 / 10). **Gia trọng theo số box có sẵn** (A 71 · C 122) → rác thật **≈ 39 %**, có vết **≈ 47 %**, bất định ≈ 14 %. Riêng **Q4 (C): 51 % box "xoá" có vết thật** (18 / 35).
- B (box người xoá ở L01) **không cùng loại** với "box máy xoá theo thước" → không nên gộp vào cùng mẫu số khi nói về precision trên thước; con số 41 % gộp A + B + C nên thay bằng **số theo nhóm + số gia trọng A + C**.
- Giới hạn: 1 người gán, T5 chưa có, 49 ô sửa tầng 1 sau ghi chú (trước sửa rác thật chỉ 6). Bằng chứng còn thiếu trước khi dùng để quyết thứ tự: **T5 đồng thuận tầng 1 ≥ 70 %** (10/11). Nhưng thứ tự "vẽ lại thước trước" **đúng cả khi** tỉ lệ thật thấp hơn (vì pilot là nhãn train).
Độ tin cậy: **vừa**.

**Q15 — Chọn biến thể trên pilot thiếu 30 %?** **Không chọn trước khi vẽ lại pilot.** G2c + G3b chỉ phủ ~40 box audit trong pilot (A) → bù **một phần**; phần còn lại của pilot chưa audit. Chỉ số ít phụ thuộc thước nhất hiện có: **"số box audit vết thật bị bỏ"** (G2c) + **R tâm** + **độ phủ dọc vết** (Q2) — báo mô tả trong `chan_doan`. Độ tin cậy: **cao**.

**Q16 — Rác chủ yếu do 1 nguồn thì đổi luật gộp?** **Không đổi luật gộp theo nguyên nhân rác.** Gộp nên chỉ là hình học + điểm. Rác xử lý ở chỗ sinh ra: do RF → âm khó N01 (ALN-199); do GPT → lọc sau detect / câu hỏi xác minh (ALN-209 hoặc thí nghiệm D). Ngoại lệ duy nhất: nếu (b) cho thấy U2r **giữ lại nhiều rác RF hơn** U2 trên box audit → U2r trượt G2c / thêm điều kiện "không ở dải biên". Độ tin cậy: **vừa–cao**.

**Q17 — Gộp chờ chuẩn lớp?** **Không chờ để viết + test luật; chờ để chấm.** Hình học gộp (Gθ, U2r) độc lập với định nghĩa lớp → viết code + test ngay. Nhưng **chấm** phụ thuộc cái gì được vẽ là vết → chấm trên thước vẽ lại theo REF-016 v1.1 (đã có bảng "không vẽ") là đủ; không cần chờ số ngưỡng ALN-195. Độ tin cậy: **vừa–cao**.

## 3. Nếu Andy chọn phương án này — EXP-046 v0.3 sẽ đổi gì (chưa sửa, chờ tổng hợp tư vấn)
| Mục v0.2 | Đổi thành |
|---|---|
| 4 biến thể U2 / U2r / U2x / U2rx | U2 · U2r · **Gθ** (gộp trên trục xoay theo góc sợi, bỏ ± 20°) · kết hợp chỉ khi cả hai đạt |
| Bước `hoc` / `q4` chạy ngay | **chặn** tới khi ALN-197 vẽ lại thước pilot + Q4; `chan_doan` (a)(b)(c) chạy ngay |
| G2 ngưỡng cố định 0,1 | chênh cặp theo ảnh + KTC bootstrap theo video + trung bình ≤ −0,1 + G2c |
| Báo cáo | thêm **độ phủ dọc vết** + **số box máy / vết thước**; số audit theo nhóm + gia trọng A + C |
| Test | thêm: Gθ với θ = 0 cho kết quả **y hệt** `gop_vet_dai` cũ; 2 vết song song lệch 1 sợi không gộp |

## 4. Chỗ Claude có thể đang sai
- Đánh giá thấp luật gộp: nếu (a) cho thấy U2 rơi box RF đúng ở **nhiều** ảnh (không chỉ F060), gộp có thể là đòn bẩy lớn hơn âm khó → đổi thứ tự.
- "Vẽ lại thước trước" tốn giờ Andy (~1–2 giờ) và có thể **đổi chuẩn giữa chừng**: các số cũ (EXP-044, 032) không còn so được — phải chấm lại đường cơ sở.
- Gθ giả định 1 góc sợi / ảnh; ảnh có cáp cong / 2 lớp sợi khác góc sẽ sai.
- Số gia trọng A + C dùng "có sẵn" ước lúc gom (A 71 · C 122), không phải toàn bộ box xoá của mọi ảnh.
