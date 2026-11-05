Kết luận phê duyệt ALN-EXP-029 v0.6
Chưa phê duyệt để chạy code nguyên trạng. Tôi đề nghị trạng thái REVISE — APPROVE AFTER FIXES. Hướng thiết kế đã tốt hơn v0.5: tách phân loại crop khỏi detector-assisted, chia theo lượt quay, giữ L01 làm ablation, thêm K5 đối chứng hình học và không gọi lại GPT M1. Tuy nhiên, README v0.6 còn một số điểm có thể làm sai kết luận nếu chạy ngay. README(5).md

Các lỗi cần sửa trước khi chạy
1. Chia 5 nhóm theo lượt quay chưa chứng minh đủ độc lập. §2.2 nói loại toàn bộ dữ liệu học thuộc lượt quay của nhóm đang chấm, nhưng §2.1 ghi E3/Q4 và pilot có cùng lượt quay, chỉ khác cụm khung. Cần xác nhận bằng manifest rằng mọi frame/cụm liên quan cùng một lượt được gom vào đúng một fold; đồng thời loại trùng theo hash ảnh và cluster. Nếu không, đây chỉ là grouped CV nội bộ, không phải kiểm định trên video mới. README(5).md


2. K5 có nguy cơ làm đối chứng quá mạnh hoặc bị rò thông tin hình học. Các đặc trưng gồm cạnh ngắn/dài px và diện tích; chúng phụ thuộc độ phân giải, crop và cách Andy vẽ box. Cần chuẩn hoá theo kích thước ảnh/crop, ghi rõ kích thước đầu vào và kiểm tra K5 chỉ học hình dạng box, không dùng pixel/nhãn ngoài fold. Đặc biệt, kết quả K5 65–71% trong bộ học là dấu hiệu cần kiểm tra leakage, không phải bằng chứng K5 đã có năng lực tổng quát. README(5).md
 README(5).md


3. Quy tắc chọn engine §2.5 chưa đủ chặt. “Macro-F1 cao nhất trên E3 và Q4, cùng chiều” không định nghĩa cùng chiều là gì; cũng chưa xử lý trường hợp thứ hạng đảo giữa hai thước hoặc chênh lệch rất nhỏ. Ngưỡng hơn mốc và K5 ≥0,10 là một ngưỡng quyết định mới, cần được ghi rõ là quy ước vận hành đã chốt trước, không phải ngưỡng khoa học đã được chứng minh. Tôi khuyên thêm quy tắc: nếu E3 và Q4 chọn hai engine khác nhau, hoặc engine thắng không vượt đối chứng ở cả hai thước, kết luận INCONCLUSIVE, không chọn theo gộp. README(5).md


4. Ngưỡng cờ “độ đúng phần không cờ ≥0,80” có thể overfit pilot. Cần định nghĩa chính xác cách chọn ngưỡng: chọn trên dự đoán out-of-fold của pilot, không dùng dự đoán in-sample; xử lý trường hợp không có ngưỡng nào đạt 0,80; và khóa ngưỡng trước khi mở E3/Q4. Báo thêm số lượng mẫu không cờ và KTC; nếu số lượng quá ít thì không tuyên bố đạt độ tin cậy. README(5).md


5. K3/R7k không thể được xếp hạng ngang A1/A2/A3. README đã tách bảng, nhưng quy tắc §2.5 vẫn nói “engine tầng A hoặc B” cùng một tiêu chí thắng. Tầng B còn có bước phát hiện box trong crop và chỉ chấm lớp khi có box IoU ≥0,3. Vì vậy phải báo riêng: tỷ lệ crop có box khớp, không có box, nhiều box; classification precision/recall chỉ trên box khớp; và end-to-end đúng cả vị trí lẫn lớp trên toàn bộ box thước. Không được để các crop detector không tìm thấy box biến mất khỏi mẫu số phân loại. README(5).md
 README(5).md


6. Mốc “lớp đông nhất” cần xác định theo fold. §2.5 cho dùng mốc lớp đông nhất nếu không engine vượt K5. Mốc phải tính từ phần train của từng fold, không tính trên toàn bộ pilot hay thước; nếu không, có thể rò nhãn. README(5).md
 README(5).md


7. Chỉ số và quyết định theo lớp cần giữ đúng mẫu số. E3 + Q4 có crushed 52, long scratch 46, deposit 14, welded 3; hai lớp đầu mới đạt mốc 30 theo tổng thô, nhưng cùng 14 lượt quay và cùng người vẽ. Không coi 52/46 là 52/46 quan sát độc lập. Deposit/welded chỉ mô tả; broken/bent/spaced không có thước LineVue để kết luận. Cần thêm số lượt quay có chứa từng lớp, số fold có lớp đó, và kết quả từng fold. README(5).md
 README(5).md

Sửa thêm để khóa khả năng tái lập
8. Cần khóa cấu hình trước khi mở thước. §2.3 cho chọn cỡ crop trên pilot, nhưng chưa nói rõ chọn riêng trong từng fold hay chọn một cấu hình chung. Đề nghị chọn cỡ crop và ngưỡng cờ bằng CV nội bộ trên phần train của từng fold; tuyệt đối không dùng E3/Q4 để chọn. Nếu muốn một cấu hình triển khai duy nhất, phải có quy tắc tổng hợp cấu hình từ các fold được ghi trước. README(5).md
 README(5).md


9. Thử khô 2 vết/engine chưa đủ để xác nhận toàn pipeline. Giữ thử khô như kiểm tra kỹ thuật, nhưng bổ sung kiểm tra tự động: số box đầu vào/đầu ra, mapping class ID, crop tọa độ, xử lý crop rỗng, NaN/embedding lỗi, model không trả dự đoán, và kiểm tra không có dữ liệu thước đi vào train. Không dùng kết quả thử khô để chọn engine. README(5).md


10. Ngày và trạng thái tài liệu cần đồng bộ. README ghi ngày 05/11/2026 và nói Andy đã “ok” các QĐ 136–138, trong khi ngày hiện tại là 04/11/2026. Hãy xác minh ngày phiên quyết định và ngày ban hành; không để lịch sử tài liệu ghi quyết định tương lai như đã xảy ra. Đồng thời, đầu tài liệu ghi DRAFT, nên không thể dùng câu “Andy ok” trong lịch sử như bằng chứng tự động rằng bản README này đã được phê duyệt. README(5).md
 README(5).md

Điều kiện phê duyệt sau sửa
Hạng mục	Điều kiện
029A — lineage/fold	Manifest đầy đủ, fold khóa và hash trước khi train/chấm; không có ảnh/cluster/lượt quay bị rò
029B — tầng A	KNN, linear probe, prototype, K5 và mốc dùng cùng dữ liệu học trong từng fold; chọn crop/ngưỡng chỉ từ train
029C — tầng B	Train lại K3/R7k theo từng fold; báo riêng detection, classification-on-matched-box và end-to-end
029D — crushed/scratch	Báo nhầm hai chiều, kích thước box và phân bố theo lượt quay; không diễn giải thành kết luận định nghĩa lớp
029E — quyết định	E3/Q4 riêng; không gộp để che thứ hạng đảo chiều; không đủ bằng chứng thì INCONCLUSIVE
Bảo toàn thước	E3 đúng một lượt đọc theo sổ; Q4 có log; không dùng E3/Q4 để chọn cấu hình hoặc sửa prompt/model

Phán quyết cuối
Chưa duyệt chạy chính thức
- Duyệt về hướng nghiên cứu: có. Thiết kế v0.6 đã có cấu trúc hợp lý để kiểm tra engine điền lớp.
- Duyệt code chạy trên dữ liệu pilot để kiểm tra kỹ thuật: có điều kiện, miễn không mở E3/Q4, không dùng kết quả đó để chọn cấu hình cuối.
- Duyệt chạy toàn bộ 029A → E và đọc thước: chưa. Cần sửa các điểm 1–10, đặc biệt là quy tắc fold, chọn ngưỡng, K5 và cách đánh giá tầng B.
Tôi không khuyên bỏ EXP-029 hoặc thêm model mới lúc này. Việc cần làm là làm cho phép so sánh hiện tại công bằng và kết luận được bảo vệ trước phản biện. Sau khi Claude sửa README, gửi lại bản mới; tôi sẽ kiểm tra lần cuối theo các điều kiện trên và đưa ra quyết định APPROVED hoặc NOT APPROVED rõ ràng.