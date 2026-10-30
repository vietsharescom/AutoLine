Tư vấn chuyên sâu về khóa split cho Hydro (CableInspect-AD)Tôi đã đọc kỹ toàn bộ phiếu (mục đích, hiện trạng, mô phỏng, 4 option, 10 câu hỏi). Đây là quyết định quan trọng nhất của dự án, và số liệu các bạn đã đo khá đầy đủ. Dưới đây là câu trả lời từng câu theo đúng khuôn bạn yêu cầu.Q1. Holdout or not (A / B / C)? Holdout fraction? Cách bảo vệ “use once”?Position: Khuyến nghị Option B (không holdout Hydro, 5-fold theo cluster trên toàn bộ 193 groups, mỗi group được chấm đúng 1 lần). Nếu bắt buộc phải có holdout thì chọn C nhỏ (~10–12%) thay vì A 20%.Reasons:
Với 15–81 groups/class, holdout 20% khiến 6/7 lớp chỉ còn 3–7 groups → gần như vô dụng cho per-class (đúng R2/R3 của các bạn).
Acceptance gate đã nằm ở customer test set riêng → giá trị chính của holdout Hydro chỉ là “bắt overfitting đến k-fold”. Chi phí mất 20% dữ liệu (đặc biệt rare class) quá cao so với lợi ích đó.
5-fold pooled (mỗi group chấm 1 lần) + bootstrap theo cluster đã cho CI khá ổn định hơn một holdout nhỏ.
Nếu vẫn muốn “số cuối cùng không đụng”, giữ một holdout rất nhỏ (~10–12%, tối thiểu ≥2 groups/class) chỉ để report total cuối cùng, còn development dùng 5-fold trên phần còn lại.
Cách bảo vệ “use once”:
File split được commit + hash + chỉ đọc.
Mọi script training/evaluation phải nhận --split_file và kiểm tra hash.
Chỉ cho phép 1 lần chạy chính thức trên holdout (hoặc log rõ “holdout run #1”).
Sources: Không có paper cụ thể nào khớp đúng dataset này. Nguyên tắc lấy từ thực hành ML công nghiệp với rare events + separate acceptance set (tương tự medical imaging / industrial inspection khi có external test).Confidence: High cho “không nên A 20%”. Medium cho “B tốt hơn C”.Điểm có thể sai: Nếu team sẽ chạy hàng trăm thí nghiệm và dễ overfit mạnh đến 5-fold, thì một holdout nhỏ vẫn có giá trị kỷ luật. Nhưng với rare class hiện tại, cái giá quá đắt.Q2. Shared-frame cluster có đủ độc lập không? Phụ thuộc nào khác cần ràng buộc?Position: Shared-frame cluster là đơn vị tối thiểu bắt buộc, nhưng chưa đủ. Cần thêm ràng buộc theo cable (và cân nhắc vị trí vật lý dọc cáp nếu đo được).Reasons:
Cluster đã xử lý tốt trường hợp 2 defects cùng xuất hiện trong 1 frame.
Cable 2 khác biệt rõ về độ nét (524 vs 6k–12k) → đây là domain shift thật, không phải noise.
Defects gần nhau vật lý trên cùng cáp có thể tương quan (cùng nguyên nhân chế tạo / vận hành).
Pass và side đã được xử lý tốt vì group không bao giờ bị tách.
Khuyến nghị thực tế:
Đơn vị gán = cluster.
Khi stratified, ưu tiên cân bằng cable (đặc biệt không để cable 2 bị dồn vào một vài fold).
Không cần force stratified theo pass (đã khá đều).
Sources: Không có nguồn ngoài. Dựa trên số liệu các bạn đã đo (sharpness cable 2, multi-pass visibility).Confidence: High.Điểm có thể sai: Nếu anomaly_id của chuyên gia đã đảm bảo độc lập vật lý khá tốt thì cluster + cable có thể đủ. Nhưng không có bằng chứng mạnh để tin điều đó.Q3. Buffer: giữ hay bỏ? Đơn vị nào?Position: Nên bỏ buffer (hoặc chỉ giữ buffer rất nhỏ theo số ảnh đã extract, không theo original frame index).Reasons:
Cluster đã đảm bảo không còn shared frame giữa train và eval.
Buffer ±15 original frames đang không nhất quán (5 ảnh vs 15 ảnh tùy video) và tốn 200–250 training boxes / fold — quá đắt với rare class.
Within-pass gần trùng đã được xử lý bằng việc không tách group + (sau này) frame thinning.
Chi phí > lợi ích rõ ràng.
Nếu vẫn muốn giữ thì dùng ±3 đến ±5 extracted images (không dùng original frame index).Sources: Logic thuần túy từ số liệu redundancy và chi phí các bạn đã đo.Confidence: High.Q4. Clean frames: quy tắc “nearest group” có ổn không?Position: Quy tắc nearest group tạm chấp nhận được, nhưng không tối ưu. Nên chuyển sang contiguous clean segments theo video.Reasons:
Nearest group có thể gán một đoạn clean dài thành “train” chỉ vì gần một group train, trong khi đoạn đó thực chất là negative độc lập.
Clean frames là nguồn negative quan trọng để đo false alarm rate.
Cách tốt hơn: chia mỗi video thành các đoạn clean liên tục (contiguous runs of sach), rồi gán cả đoạn theo quy tắc majority / random có trọng số theo độ dài, hoặc tách riêng một negative pool theo video.
Confidence: Medium-High.Điểm có thể sai: Nếu hầu hết clean frames nằm xen kẽ rất gần defect thì nearest group không sai nhiều. Cần đo thêm phân bố khoảng cách.Q5. Calibration set: “next fold” có ổn không?Position: “Next fold” (train 3 / cal 1 / eval 1) chấp nhận được nhưng không lý tưởng. Ưu tiên hơn là pooled out-of-fold predictions để chọn threshold.Reasons:
Với rare class, cắt thêm 1 fold cho calibration làm training set còn ~60% → mất sức mạnh.
Nested CV đầy đủ quá đắt và phức tạp.
Cách thực tế tốt: chạy 5-fold, lấy prediction OOF của tất cả folds để chọn confidence threshold (hoặc temperature), rồi report điểm chính trên từng fold (hoặc pooled).
Confidence: Medium.Q6. Stratification target nào?Position: Ưu tiên cân bằng (group, class) pairs + cable. Không chỉ groups/class.Reasons:
Welded strand gần như luôn multi-label → cân bằng theo group đơn thuần sẽ làm lệch.
Cable 2 khác biệt → phải cân bằng cable.
Phương pháp “best of N random / greedy + penalty” của các bạn là hợp lý với N nhỏ. Iterative stratification cho multi-label cũng tốt nhưng không bắt buộc.
Confidence: High.Q7. Một split khóa hay repeated k-fold nhiều seed?Position: Khóa một split chính (seed cố định, đã chọn kỹ), đồng thời chạy thêm 2–3 seed khác chỉ để báo cáo độ ổn định (không dùng để chọn model).Reasons:
Một split duy nhất giúp mọi so sánh model công bằng và dễ tái lập.
Với ~30–40 groups/fold, variance theo seed là thật → cần đo, nhưng không nên để nhiều seed trở thành cách chọn model (dễ data snooping).
Confidence: High.Q8. 5 leak checks đã đủ chưa?Position: Gần đủ, nhưng còn thiếu 2 kiểm tra quan trọng.Thiếu:
Kiểm tra phân bố cable giữa train/eval (không được lệch mạnh).
Kiểm tra khoảng cách vật lý gần nhất giữa group train và group eval trên cùng video (nếu có metadata vị trí). Nếu không có thì ít nhất kiểm tra xem có group train và eval nằm rất gần nhau về frame index trên cùng video hay không.
Confidence: High.Q9. Điểm nào dễ làm score lạc quan hoặc không ổn định?Các rủi ro chính:
Rare class (bent, welded, long scratch) có variance cực cao → dễ chọn model “may mắn” trên 1–2 groups.
Cable 2 khác biệt → model có thể học được đặc trưng của cable thay vì defect.
Nếu không thin frame trong pass, model sẽ bị bias bởi near-duplicate.
Calibration threshold chọn trên tập quá nhỏ sẽ không ổn định.
Multi-label groups làm cho stratified không hoàn hảo.
Q10. Kế hoạch 1.5 thiếu / sai gì? Tôi sẽ làm khác gì?Thiếu / cần sửa:
Bước 1 (label-only) nên thêm đo cable balance và seed-to-seed spread của CI half-width, không chỉ số group.
Bước 2 (leakage-size check bằng model) rất tốt, nên giữ.
Nên đo thêm phân bố khoảng cách clean frames trước khi chốt quy tắc gán negative.
Tôi sẽ làm khác:
Chạy ngay mô phỏng B (5-fold full) + C (holdout ~10–12%) với nhiều seed.
Bỏ buffer hoặc chỉ thử ±3–5 extracted images.
Ưu tiên khóa một split tốt theo B hoặc C nhỏ.
Thêm kiểm tra cable balance vào leak checks.
Quyết định cuối dựa trên: (a) số group rare class còn lại cho development, (b) độ ổn định theo seed, (c) chi phí mất dữ liệu.
Tóm tắt khuyến nghị cuối cùng
Chính: Option B (5-fold theo cluster, không holdout Hydro).
Nếu team vẫn muốn giữ “số cuối cùng sạch” → C nhỏ (~10–12%) + 5-fold trên phần còn lại, holdout chỉ report total.
Bỏ buffer (hoặc rất nhỏ theo extracted image).
Đơn vị = shared-frame cluster + cân bằng cable.
Khóa một split chính + đo thêm 2–3 seed để biết độ ổn định.
Clean frames nên chuyển sang contiguous segment nếu có thể.
Bạn muốn tôi viết luôn phiên bản quy tắc split chính thức (pseudo-code / checklist) theo hướng B hoặc C không?