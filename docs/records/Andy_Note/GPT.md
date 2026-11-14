kích thước vẽ box thế nào? box thẳng hay xiên? như thế nào là gộp box? mỗi loại defect khác nhau cho dù trùng hay gần nhau phải vẽ hai box? 















Với EXP-113, tôi đề xuất chốt một nguyên tắc thống nhất:

Vẽ box bao sát vùng có bằng chứng defect nhìn thấy được; không vẽ theo kích thước cố định, không tự động gộp vì box gần nhau, và không gộp hai defect khác loại thành một box.
1. Kích thước box thế nào?
Không nên quy định kiểu “box tối thiểu rộng 1 strand” hay “dài tối thiểu X pixel”. Những quy định đó có thể loại bỏ defect thật nhưng nhỏ.

Quy tắc đề xuất:
- Box phải bao hết phần defect nhìn thấy được.
- Box càng sát vùng defect càng tốt, không thêm padding tùy ý.
- Không bao cả đoạn dây cáp dài chỉ vì defect nằm trên đoạn đó.
- Không lấy bóng đổ, vùng phản chiếu hoặc nền xung quanh làm defect.
- Nếu ranh giới không rõ, vẫn vẽ theo phần có bằng chứng nhìn thấy được và đánh dấu boundary_uncertain; không tự mở rộng box để bao hết vùng nghi ngờ.
- Defect quá nhỏ vẫn được vẽ nếu có đủ bằng chứng. Nếu chưa chắc đó là defect, dùng UNCERTAIN_CANDIDATE, không ép thành defect đã xác nhận.
Không có một kích thước pixel tối thiểu chung cho tất cả class. Kích thước box phải phản ánh kích thước vùng hư hỏng thực tế trong ảnh gốc.
2. Box thẳng hay box xiên?
Đề xuất chốt: box thẳng
Dùng axis-aligned bounding box: bốn cạnh song song với cạnh ảnh, tức box luôn nằm ngang/dọc theo hệ tọa độ ảnh.










Box thẳng — dùng

Bốn cạnh song song với cạnh ảnh. Box có thể rộng hơn một chút ở hai đầu khi defect chạy xiên.











Box xiên — không dùng trong v0.1

Box xoay theo hướng defect. Khó thống nhất góc, khó đánh giá IoU và khó đối chiếu với pipeline box hiện tại.


Ví dụ: một vết xước chạy chéo 30° trên strand thì vẫn vẽ box thẳng bao trọn vết xước, không xoay box 30°.

Lý do: EXP-113 đang cần chuẩn hóa annotation để hai người vẽ độc lập có thể so sánh được. Nếu cho phép tự xoay box, hai người có thể chọn góc khác nhau dù nhìn cùng một defect.
3. Khi nào gộp box?
Cần phân biệt hai việc:
- Gộp box: nhiều vùng vẽ thành một box.
- Gộp instance: nhiều mảnh được xác định là cùng một defect vật lý.
Không phải lúc nào hai việc này cũng đi cùng nhau.
Tình huống	Cách vẽ
Một defect liên tục, không bị đứt đoạn	Một box
Một defect bị che khuất hoặc đứt đoạn nhưng có bằng chứng rõ là cùng một defect	Nhiều box, cùng instance_id, khác fragment_id
Hai defect cùng class, gần nhau nhưng phân biệt được	Hai box, hai instance_id
Hai defect cùng class chạm nhau nhưng vẫn nhận ra hai vùng riêng	Hai box
Nhiều dấu nhỏ dày đặc, không thể phân biệt từng instance	Một region box, đánh dấu DENSE_MIXED_REGION; không giả định đó là một defect
Hai defect khác class chồng lấn	Hai box riêng, có cờ chong_lan

Không dùng khoảng cách 0.5 strand để quyết định gộp box. Khoảng cách gần chỉ là một dấu hiệu hình học, không chứng minh hai vùng là cùng một defect.

Ví dụ minh họa:






















7











4. Hai defect khác loại nhưng trùng hoặc gần nhau: vẽ một hay hai box?
Quy tắc: hai class khác nhau thì hai box
Ví dụ:
Quan sát trong ảnh	Annotation
Một vùng vừa có CRUSHED vừa có ABRASION	Hai box, hai class
DEPOSIT nằm đè lên vùng BROKEN_STRAND	Hai box, hai class, đánh dấu overlap
BENT_STRAND gần SPACED_STRAND nhưng là hai hiện tượng riêng	Hai box
Một vùng không thể xác định rõ là CRUSHED hay ABRASION	Một candidate, đánh dấu chưa chắc class; không tạo hai nhãn để “cho chắc”
Hai defect khác class nhưng cùng nằm trong một vùng dày đặc	Vẽ riêng nếu phân biệt được; nếu không, dùng region/uncertain theo quy tắc dense, không tự gán hai instance

Điểm quan trọng: không gộp hai class thành một box chỉ vì chúng chạm nhau hoặc cùng xuất hiện trên một đoạn cáp. Khi overlap, box có thể chồng lên nhau; điều đó không phải lỗi annotation.
5. Cách áp dụng theo từng class
Đây là hướng dẫn hình học ban đầu, không phải tuyên bố rằng mọi ranh giới class đã được xác nhận:
Class	Vùng cần bao trong box
LONG_SCRATCH	Toàn bộ phần vết xước nhìn thấy; nếu đứt thành các đoạn nhưng có bằng chứng cùng instance thì nhiều fragment box
ABRASION	Vùng bề mặt bị mài mòn/biến đổi texture có thể quan sát được
CRUSHED	Toàn bộ vùng strand bị biến dạng do crush nhìn thấy được
BENT_STRAND	Đoạn strand có biểu hiện cong/lệch bất thường
SPACED_STRAND	Vùng khe hở bất thường và phần strand liên quan trực tiếp để nhận diện hiện tượng
BROKEN_STRAND	Vùng đứt/gãy nhìn thấy được
WELDED_STRAND	Vùng mối hàn nhìn thấy được
DEPOSIT	Phần vật chất bám trên bề mặt nhìn thấy được

Riêng SPACED_STRAND và BENT_STRAND, box có thể bao gồm một phần hình học của strand/khe hở chứ không chỉ pixel có màu khác. Cần quy định rõ trong annotation card để hai annotator không tự chọn vùng khác nhau.
6. Tôi đề nghị thêm các quy tắc này vào EXP-113 v0.1
Quy tắc hình học đề xuất để khóa trước pilot
1. Tất cả tight_box là box thẳng, tọa độ theo ảnh gốc.
2. Không padding tùy ý; bao sát toàn bộ bằng chứng defect nhìn thấy được.
3. Không có ngưỡng pixel hoặc strand-width tối thiểu chung.
4. Khác class: box riêng, kể cả khi overlap.
5. Cùng class, gần nhau: vẫn box riêng nếu phân biệt được hai instance.
6. Cùng một instance nhưng có nhiều fragment: nhiều box, chung instance_id.
7. Không chắc hai fragment có cùng instance: instance_link_status=UNCERTAIN; không tự gộp.
8. Dense không phân biệt được instance: DENSE_MIXED_REGION, không đánh tráo thành một defect instance.
9. review_roi là vùng ngữ cảnh, không dùng làm ground-truth box.

7. Ba ví dụ cần đưa vào annotation card
Tôi đặc biệt muốn hai annotator cùng làm thử ba trường hợp sau trước khi chạy đủ 30 ROI:
- Case A: Hai vết xước cùng class, cách nhau 0.3 strand-width. Có gộp không? Không, nếu nhìn thấy hai vết riêng.
- Case B: Một vết xước dài bị che khuất ở giữa. Có gộp không? Không gộp box; chỉ chung instance_id khi có bằng chứng chúng là cùng một vết.
- Case C: Một vùng DEPOSIT chồng lên BROKEN_STRAND. Có gộp không? Không; hai box khác class, có overlap.
Một lưu ý quan trọng: đây là đề xuất quy tắc để đưa vào v0.1, chưa phải kết luận đã được kiểm chứng bằng inter-annotator agreement. Pilot 30 ROI sẽ cho biết quy tắc nào còn gây bất đồng; sau đó mới khóa v0.2 và kiểm chứng trên video khác.

Bước tiếp theo hợp lý là tôi soạn nguyên văn phần “Box Geometry, Orientation, Instance Linking & Overlap Rules” để đưa vào EXP-113 README và dùng làm tiêu chuẩn cho cả hai annotator.