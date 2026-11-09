# Andy 2026-11-08 — QĐ 193: ưu tiên ALN-209 (lọc rác) trên B3 không gộp; chưa đổi cấu hình; ALN-199 chỉ chuẩn bị, đánh giá tách riêng

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #24. Andy gửi `D:\AutoLine\docs\records\Andy_Note\GPT.md` — 58 dòng (Andy soạn cùng GPT), sha256 `015112fde76c10790b60f24240f650442347af0471c8978da90280aaaf8c3c7e`.

Trích nguyên văn (ý chính):
> Đây là kết quả có giá trị. Tôi đồng ý với hướng tiếp theo: ưu tiên ALN-209 trước, sau đó đánh giá lại trên B3 không gộp. Chưa đổi cấu hình hiện hành và chưa đưa B3 vào production.
> […] vấn đề chính không còn đơn thuần là NMS hay U2. Nó là sự đánh đổi giữa giữ đủ defect và loại bỏ false positives.
> 2. ALN-209 […] cần bảo vệ ba điều: không để bộ lọc học nhầm rằng mọi vùng tối hoặc có kết cấu đều là rác · không dùng Q4 để vừa huấn luyện bộ lọc vừa tuyên bố hiệu quả độc lập · không chỉ báo số box bị loại; phải kiểm tra bộ lọc có loại nhầm defect thật. Phân biệt: True trash · False removal (defect thật bị loại) · Uncertain.
> 3. Bảng đánh giá bắt buộc sau ALN-209 (cùng ảnh, seed, ground truth): thao tác / ảnh · xoá rác / ảnh · recall IoU 0,3 · recall theo tâm · defect thật bị lọc mất · precision · số ảnh xấu đi — B0 · B3 không gộp · B3 không gộp + ALN-209; báo theo video; ba seed không phải ba tập độc lập. Tiêu chí quan trọng nhất: ALN-209 phải giảm thao tác so với B3 không gộp mà không làm mất một lượng defect thật không chấp nhận được.
> 4. ALN-199: chưa nên chạy song song […] Thứ tự: 1 chốt baseline B3 không gộp · 2 chạy ALN-209 trên output B3 không gộp · 3 đánh giá false removal, recall, thao tác · 4 sau đó ALN-199 và đánh giá lại bộ lọc trên detector mới. Nếu cần chạy ALN-199 ngay, lưu riêng checkpoint / config / output; không trộn kết quả trước và sau retrain.
> 5. Quyết định của Andy: Đồng ý ALN-209 · Chưa duyệt production — ưu tiên ALN-209 · B3 không gộp là baseline ứng viên, chưa phải cấu hình mới · chưa thay B0 · ALN-199 được phép chuẩn bị dữ liệu và cấu hình, nhưng kết quả phải được đánh giá độc lập với ALN-209 · không kết luận thành công chỉ từ việc giảm thao tác; phải bảo vệ recall và kiểm tra defect bị lọc nhầm.
> Câu hỏi xuyên suốt: Máy có giúp human tìm và xác nhận được nhiều defect thật hơn với ít thao tác hơn không?

**Nội dung QĐ 193:** như mục 5 nguyên văn. Bộ lọc rác ALN-209 học trên nhãn Andy dev (không Q4), đánh giá trên Q4 với bảng bắt buộc (gồm **defect thật bị lọc mất** + số ảnh xấu đi + theo video); B0 giữ nguyên; ALN-199 chỉ chuẩn bị.
