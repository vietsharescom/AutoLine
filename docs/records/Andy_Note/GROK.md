Phản biện ALN-REF-016 v0.1 — Protocol vẽ box và chấm LineVue
Kết luận ngắn: Phương án hiện tại đúng hướng và có thể dùng làm bản M0 để khóa quy ước, nhưng tôi chưa khuyến nghị duyệt nguyên trạng. Có ba điểm cần sửa trước khi triển khai chính thức: cách xử lý bat_dinh trong phép chấm, quy tắc gộp vết đứt đoạn, và cách áp dụng box cho vết giao nhau. Ngoài ra, cần bổ sung một số quy tắc để hai người vẽ độc lập không diễn giải khác nhau.

Tài liệu đã làm tốt việc tách quy ước vẽ, ảnh âm, thước chấm, chia tập và FN audit. Việc giữ baseline V0 cùng thước đo cũng rất quan trọng: P@0,3 = 0,148; R@0,3 = 0,424; R tâm = 0,776; 4,90 thao tác/ảnh. Đây là mốc để đánh giá cải tiến, không nên thay đổi quy tắc chấm giữa các vòng rồi so trực tiếp kết quả. ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md

1. Đánh giá tổng thể
Phần	Đánh giá	Nhận xét
3.1 Quy tắc vẽ box	Khá tốt	Có quy tắc một vùng vết, gộp đoạn, broken/welded và phụ kiện
3.2 Vết / không phải vết	Cần bổ sung	N01–N05 hữu ích nhưng chưa đủ cho các trường hợp ranh giới
3.3 Ảnh âm	Đúng hướng	Điều kiện rà hết cáp và không có bat_dinh giúp tránh âm giả
3.4 Chấm điểm	Cần sửa	Chưa định nghĩa đầy đủ cách loại box bất định khỏi phép ghép và mẫu số
3.5 Chia tập	Tốt	Chia theo video và giữ E3/Q4 cho nghiệm thu là hợp lý
3.6 Baseline	Tốt	Có số liệu và thước cố định
3.7 FN audit	Cần làm rõ	Có ý tưởng đúng nhưng cần tránh sửa thước dựa trên kết quả máy một cách thiên lệch
3.8 Andy quyết	Nên duyệt có điều kiện	Cả ba đề xuất đều hợp lý, nhưng câu 1 và 2 cần thêm điều kiện kỹ thuật

Tôi đánh giá tài liệu này là protocol vận hành được sau khi bổ sung, chưa phải protocol đủ chặt để nhiều người cùng gán nhãn và tạo ra dữ liệu có thể so sánh dài hạn.
2. Những điểm cần sửa trước khi Andy duyệt
P0 — Phải bổ sung trước khi tạo lô nhãn mới
P0.1 — Định nghĩa phép chấm bat_dinh chính xác hơn

Hiện tài liệu nói box máy chồng bat_dinh với IoU ≥ 0,3 thì bỏ khỏi đếm; box bat_dinh không tính FN. Nhưng chưa rõ các trường hợp:
- Một box máy chồng cả một box vết thật và một box bat_dinh.
- Một box máy chỉ chạm một phần nhỏ vùng bat_dinh.
- Hai box máy cùng chồng một vùng bat_dinh.
- Box máy có phần lớn diện tích nằm ngoài vùng bất định nhưng vẫn đạt IoU 0,3 với vùng đó.
Nếu chỉ dùng IoU ≥ 0,3 với bat_dinh, kết quả có thể phụ thuộc mạnh vào kích thước box. Một box máy lớn có thể chồng vùng bất định nhưng vẫn chứa một phần đáng kể nền hoặc vết khác.

Đề xuất sửa:
1. Ghép box máy với box vết rõ ràng trước.
2. Box máy đã ghép TP không được loại chỉ vì đồng thời chồng bat_dinh.
3. Với box máy chưa ghép TP, chỉ loại khỏi FP nếu thỏa điều kiện overlap với bat_dinh đã khóa.
4. Mọi box bị loại theo quy tắc này phải được thống kê riêng: ignored_uncertain.
5. Báo cáo số lượng box bat_dinh, số box máy bị ignore và tỷ lệ ảnh có bất định.
Tôi đề nghị thử quy tắc IoA — tỷ lệ diện tích box máy nằm trong vùng bất định — bên cạnh IoU. Ví dụ, chỉ ignore khi ít nhất 50% diện tích box máy nằm trong vùng bat_dinh. 50% là ngưỡng thử nghiệm đề xuất, chưa phải ngưỡng đã được xác nhận bằng dữ liệu.

Không nên để bat_dinh trở thành cách làm giảm FP một cách vô tình.

P0.2 — V2 cần định nghĩa cách đo khoảng cách

V2 hiện có điều kiện chồng ngang ít nhất 50% và khe dọc trục không quá 0,5 bề rộng sợi. Đây là quy tắc tốt, nhưng cần nói rõ:
- Trục nào được dùng để xác định “dọc trục”?
- Đo khoảng cách giữa hai đầu box hay giữa hai vùng vết thực tế?
- Nếu cáp cong hoặc vết xiên thì đo theo trục cáp hay trục ảnh?
- Nếu chuỗi vết có ba đoạn A–B–C, mỗi cặp liền kề đều cách nhau dưới ngưỡng nhưng A và C cách xa nhau thì gộp cả ba hay chỉ gộp từng cặp?
Điểm cuối rất quan trọng. Quy tắc gộp theo cặp có thể tạo ra hiện tượng chaining: một chuỗi nhiều đoạn nhỏ được gộp thành một box rất dài dù hai đầu chuỗi không còn gần nhau.

Đề xuất: xác định trục cáp tại vùng vết; đo khe theo phương dọc trục cáp và độ chồng theo phương vuông góc. Với chuỗi từ ba đoạn trở lên, cho phép gộp liên tiếp nhưng phải kiểm tra chiều dài tổng thể và tính liên tục của vùng vết. Nếu không có bằng chứng hình ảnh đủ rõ, giữ hai box và ghi nhận để bàn quy ước.

Đồng thời ghi rõ bề rộng sợi 69/56/44 px được đo trên ảnh gốc, không phải ảnh resize. Nếu ảnh có thay đổi tỷ lệ hoặc phối cảnh, phải xác định lại bề rộng cục bộ thay vì dùng một con số cố định.

P0.3 — V5 vết giao nhau cần quy tắc ghép và chấm

Tôi đồng ý về nguyên tắc: hai vết giao nhau thực sự thì mỗi vết là một box, cho phép hai box chồng nhau. Tuy nhiên, khi hai box chồng nhau, cần quy định:
- Một box máy lớn bao cả hai vết chỉ được ghép với tối đa một box GT.
- Không được tính một box máy thành hai TP.
- Nếu máy chỉ phát hiện một trong hai vết, vết còn lại vẫn phải tính FN.
- Nếu người gán nhãn không thể xác định hai vết riêng biệt, không tự ép thành hai box.
Đây là hệ quả trực tiếp của quy tắc ghép 1–1 trong §3.4. Nên ghi rõ để tránh việc V5 làm thay đổi ngầm cách tính P/R.
P1 — Nên bổ sung trong cùng phiên bản
P1.1 — Thêm mã nguyên nhân cho các trường hợp không chắc

N01–N05 đang phân loại các loại không phải vết, nhưng chưa bao quát hết tình huống thực tế. Có thể thêm:
Mã	Ý nghĩa đề xuất
N06	Vết thật chưa được vẽ trong GT — dùng cho FN audit, không phải một loại ảnh âm
N07	Không phân biệt được vết với hư hỏng bề mặt do chất lượng ảnh
N08	Vùng vết bị che khuất, không đủ bằng chứng để vẽ
N09	Vết nằm sát ranh giới dải cáp, không xác định được thuộc cáp hay phụ kiện

Không nhất thiết phải đưa tất cả thành nhãn huấn luyện. Mục đích là để người kiểm tra biết vì sao một trường hợp bị bỏ qua.

P1.2 — Quy định thao tác và thời gian của bat_dinh

Nếu một ảnh có nhiều box bat_dinh, thao tác của người duyệt có thể tăng nhưng P/R lại không tính chúng. Vì mục tiêu AutoLine cuối cùng là giảm công người, cần đo riêng:
- Số box bat_dinh/ảnh.
- Thời gian xử lý bất định.
- Số trường hợp phải chuyển cho người thứ hai.
- Tỷ lệ bat_dinh cuối cùng được xác nhận là vết thật hoặc không phải vết.
Không nên chỉ đo số thao tác giữ/kéo/xóa/vẽ thêm mà bỏ qua phần công xử lý bất định.

P1.3 — Làm rõ V7: mask máy không phải chân lý nhãn

Tài liệu ghi chỉ vẽ vết trên dải cáp, đồng thời đề cập mask Qwen3-VL + SAM3 và lọc k=8. Cần phân biệt:
- Người gán nhãn xác định vùng cáp theo ảnh.
- Mask máy chỉ hỗ trợ lọc đề xuất, không được tự động quyết định một vết thật là ngoài cáp.
- Nếu mask bỏ sót một vùng cáp hoặc vết ở biên, người duyệt vẫn có quyền giữ box và ghi nhận lỗi mask.
Nếu không, một lỗi của bước xác định dải cáp sẽ biến thành FN mà không ai nhận ra.

P1.4 — Khóa quy tắc vẽ và quy tắc chấm thành phiên bản

Tài liệu đang là v0.1 DRAFT, nhưng §2 đã quy định ghi REF016_v1 trong data_sources.yaml. Tôi đề nghị chỉ dùng REF016_v1 sau khi Andy duyệt và protocol được đóng băng. Nếu chưa duyệt, dữ liệu thử nghiệm phải mang nhãn phiên bản draft riêng.

Khi thay đổi quy tắc sau này, không sửa đè nhãn cũ mà phải ghi rõ phiên bản quy tắc, đúng như tinh thần §3.7.
3. Tối ưu thứ tự triển khai
Tôi không đề xuất mở rộng protocol quá nhiều ngay từ đầu. Mục tiêu là đủ chặt để tạo dữ liệu D1, đo F1/FN audit và đánh giá công người mà không làm chậm tiến độ.
Ưu tiên	Việc cần làm	Đầu ra
P0	Khóa bat_dinh, V2, V5 và quy tắc ghép 1–1	Protocol được duyệt
P0	Thử vẽ độc lập 10–15 ảnh có vết giao nhau, vết đứt đoạn, phụ kiện và vùng mờ	Danh sách tình huống chưa thống nhất
P0	Hai người chấm cùng một tập nhỏ hoặc một người chấm lặp sau 7–14 ngày	Độ ổn định của quy tắc
P1	Bổ sung mã nguyên nhân N06–N09 và thời gian xử lý bất định	Dữ liệu phục vụ F1/M1
P1	Kiểm tra lại mask dải cáp ở vùng biên	Tránh FN do lọc vùng
P1	Khóa version, checksum cấu hình và quy tắc split	Tái lập được kết quả
P2	Mở rộng mã nguyên nhân hoặc quy tắc riêng cho từng loại vết	Chỉ làm khi audit cho thấy cần thiết

Một điều tôi muốn nhấn mạnh: đừng dùng cả lô 79 ảnh để thử nghiệm quy tắc vẽ. Hãy dùng 10–15 ảnh có tình huống khó để phát hiện điểm mơ hồ, sửa protocol, rồi mới tạo nhãn theo bản đã khóa. Nếu vừa gán nhãn vừa thay quy tắc, dữ liệu 79 ảnh sẽ không còn cùng một tiêu chuẩn.
4. Ba điểm bổ sung đáng làm rõ
Ngoài các mục P0/P1 ở trên, tôi thấy còn ba vấn đề có thể ảnh hưởng trực tiếp đến tính tin cậy của kết quả.

4.1. Ngưỡng bat_dinh ≤ 10% chưa có mẫu số rõ ràng

Tài liệu ghi ≤10% số box mỗi lô, nhưng chưa rõ mẫu số là:
- Tổng box vết rõ ràng cộng box bất định;
- Tổng box do người vẽ;
- Hay tổng số box do máy đề xuất và người duyệt.
Tôi đề nghị định nghĩa:
\[
R_{uncertain} =
\frac{N_{bat\_dinh}}{N_{vết\ rõ}+N_{bat\_dinh}}
\]

Tính trên toàn lô và báo thêm theo từng ảnh. Ngưỡng 10% là ngưỡng cảnh báo chất lượng gán nhãn, không phải tiêu chí để ép người vẽ phải phân loại một trường hợp chưa đủ bằng chứng. Nếu vượt 10%, cần rà soát quy tắc hoặc chất lượng ảnh.

4.2. §3.7 cần tách hai loại audit

Hiện tài liệu có nguy cơ trộn lẫn hai vấn đề:
- GT omission audit: Người gán nhãn đã bỏ sót một vết thật, tức ground truth thiếu box.
- Detector FN audit: Có box GT nhưng máy không phát hiện được.
Hai vấn đề này khác nhau. Tôi đề nghị báo cáo thành hai chỉ số riêng. Khi phát hiện GT omission, phải sửa ground truth theo phiên bản mới và chấm lại cả máy lẫn baseline trên cùng phiên bản GT. Không được chỉ sửa GT của mô hình mới.

Ngoài ra, kiểm tra box máy bị xóa có điểm tin cao chỉ giúp tìm một phần GT omission. Nó không phát hiện được vết mà cả máy lẫn người đều chưa đánh dấu. Nên lấy mẫu ngẫu nhiên một số đoạn cáp để rà soát độc lập.

4.3. Cần có kiểm tra độ nhất quán giữa người vẽ

Đây là điểm quan trọng vì AutoLine đang dùng con người làm chuẩn. Nếu hai người không thống nhất về việc một vùng là một vết hay hai vết, hoặc box nên bao đến đâu, thì detector có thể bị đánh giá sai dù thực tế đã phát hiện đúng.

Tối thiểu nên kiểm tra:
- Số lượng vết trên cùng ảnh.
- Tỷ lệ ghép 1–1 giữa hai lượt vẽ.
- Sai khác kích thước box.
- Tỷ lệ bất đồng về vết / không phải vết.
- Thời gian hoàn thành mỗi ảnh.
Không nên chỉ dùng IoU để đánh giá sự đồng thuận, vì chính quy tắc IoU 0,3 đang được chọn cho bài toán máy, chưa chắc là thước đo tốt nhất cho độ nhất quán giữa người.

5. Trả lời trực tiếp §3.8 — Andy cần quyết (3 câu)
Đây là phương án tôi khuyến nghị đưa thẳng vào tài liệu:
1. Dùng nhãn bat_dinh, loại khỏi đếm P/R?
Khuyến nghị: CÓ, kèm điều kiện
Chấp nhận bat_dinh để người vẽ không phải đoán. Box bất định không tính TP/FN; box máy chỉ được loại khỏi FP khi thỏa quy tắc overlap đã khóa. Ưu tiên ghép TP với vết rõ trước, sau đó mới xét ignore. Báo riêng số box bất định và số box máy bị ignore. Nếu vượt 10% số box người vẽ trong một lô, cảnh báo và rà soát chất lượng nhãn, không tự động loại lô.

2. V5 — Hai vết giao nhau: mỗi vết một box, cho phép chồng?
Khuyến nghị: CÓ, kèm điều kiện
Nếu nhìn thấy rõ hai vết độc lập giao nhau, vẽ hai box riêng và cho phép chồng. Ghép máy–GT vẫn theo nguyên tắc 1–1; một box máy không thể nhận hai TP. Nếu không đủ bằng chứng để tách hai vết, dùng bat_dinh hoặc chuyển rà soát, không ép thành hai box.

3. Đặt đích bat_dinh ≤ 10% mỗi lô?
Khuyến nghị: CÓ, nhưng là ngưỡng cảnh báo
Định nghĩa tỷ lệ bằng số box bat_dinh chia tổng số box vết rõ và bất định do người vẽ tạo ra. Vượt 10% thì dừng để xem lại quy tắc, chất lượng ảnh và mức độ thống nhất giữa người vẽ; không ép người vẽ giảm tỷ lệ bằng cách đoán nhãn.

6. Kết luận và đề xuất quyết định
Tôi đề nghị Andy duyệt có điều kiện ALN-REF-016, không cần viết lại toàn bộ tài liệu.
Quyết định	Nội dung
Chấp nhận	Một vùng vết liền mạch một box; gộp theo ngưỡng 0,5 bề rộng sợi; ảnh âm phải được rà hết; chia theo video; giữ baseline
Chấp nhận có điều kiện	bat_dinh, V5 vết giao nhau, ngưỡng 10%
Phải sửa trước khi khóa v1	Quy tắc ignore bat_dinh; cách đo V2; quy tắc ghép 1–1 với V5; phân biệt GT omission và detector FN
Nên bổ sung	Mã nguyên nhân; đo thời gian xử lý bất định; kiểm tra độ nhất quán giữa người vẽ; vai trò không tuyệt đối của mask

Kế hoạch ngắn nhất tôi khuyến nghị:
1. Sửa tài liệu theo các mục P0 và ba quyết định §3.8.
2. Chọn 10–15 ảnh có đủ tình huống dễ và khó để hai lượt vẽ kiểm tra protocol.
3. Nếu các trường hợp mơ hồ đã được giải quyết, Andy khóa REF016_v1.
4. Sau đó mới dùng protocol để tạo lô nhãn D1 và chấm baseline/các thử nghiệm tiếp theo.
Ba rủi ro lớn nhất nếu duyệt ngay bản hiện tại: bat_dinh làm sai mẫu số precision; quy tắc gộp và giao nhau khiến người vẽ không thống nhất; mask dải cáp vô tình che mất vết thật. Đây là các rủi ro cần xử lý trước khi mở rộng gán nhãn, không phải những việc nên để đến khi đánh giá mô hình mới phát hiện.

Kết luận cuối: Tôi đồng ý với cả ba lựa chọn mà Claude đề xuất ở §3.8, nhưng không đồng ý triển khai chúng mà thiếu các điều kiện kỹ thuật nêu trên. Bản v0.1 đủ tốt làm nền, nhưng cần một vòng chỉnh sửa nhỏ và kiểm tra liên-người trước khi đóng băng thành v1.