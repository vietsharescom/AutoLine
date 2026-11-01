Giải pháp tốt nhất là bổ sung một lớp chống HARKing vào EXP-016: khóa trước câu hỏi, phép đo, tiêu chí kết luận và cách sử dụng kết quả; sau khi chạy tuyệt đối không được biến những mẫu hình vừa quan sát thành luật đã có giả thuyết từ trước.

Tôi không đề xuất đổi hướng EXP-016. Thiết kế hiện tại đã có nền tảng tốt: đo trên box chuyên gia Hydro, tính theo nhóm vết, đặt Q1–Q5 trước khi chạy và không đặt luật trong thí nghiệm. Nhưng câu “không đặt luật” chưa đủ để ngăn việc diễn giải hậu nghiệm trong RPT-009, Class Card và F07. README.md

1. Rủi ro HARKing cụ thể trong EXP-016
Ví dụ, sau khi chạy, Andy nhìn thấy:
- bent strand thường có kích thước lớn hơn spaced strand.
- Một số cặp lớp thường cùng xuất hiện.
- Một nhóm long scratch có kích thước tập trung quanh một khoảng nhất định.
Sau đó, nếu chúng ta viết:
- “Bent strand có đặc điểm kích thước lớn hơn spaced strand.”
- “Hai lớp này có thể phân biệt bằng ngưỡng kích thước.”
- “Đây là thuộc tính nhận diện đã được xác nhận từ Hydro.”
thì có nguy cơ đã biến quan sát sau khi xem dữ liệu thành giả thuyết được cho là có trước khi xem dữ liệu.

Đây chính là điều cần ngăn.

Đặc biệt, 21 cặp lớp và nhiều ô lớp × mức S1 tạo ra nhiều cơ hội chọn ra những kết quả trông có vẻ thuyết phục sau khi đã xem toàn bộ số liệu.
2. Tôi đề xuất sửa EXP-016 theo 5 khóa
Khóa 1 · P0
Đăng ký trước câu hỏi và phạm vi đo

Giữ nguyên M1–M4. Ghi rõ đây là các phép đo mô tả đã xác định trước, không phải phép thử xác nhận luật phân lớp.


Khóa 2 · P0
Khóa phương pháp và tiêu chí trước khi xem kết quả

Khóa script, config, seed, cách chọn khung M1, cách đo box, cách nhóm vết, công thức thống kê và Q1–Q5. Ghi hash của các thành phần này vào RUN_INFO.


Khóa 3 · P0
Tách kết quả xác nhận phép đo khỏi kết quả khám phá

M1–M4 là kết quả mô tả theo kế hoạch. Những mẫu hình bất ngờ, cặp lớp đáng chú ý hoặc ngưỡng mới quan sát được phải gắn nhãn EXPLORATORY, không được trình bày như giả thuyết đã đăng ký trước.


Khóa 4 · P0
Cấm dùng số liệu của fold kiểm tra để đặt luật cho chính fold đó

Khi xây luật cho fold k, chỉ được dùng phần train của fold k. Phần kiểm tra không được xem để sửa ngưỡng, chọn thuộc tính, chọn cặp lớp hoặc sửa Class Card trước khi chấm.


Khóa 5 · P0
Mọi luật mới phải có thí nghiệm kiểm chứng riêng

Kết quả EXP-016 chỉ tạo giả thuyết. Muốn biến giả thuyết thành luật phân lớp, phải ghi lại giả thuyết, tiêu chí PASS/FAIL/INCONCLUSIVE trước khi chạy bài kiểm mù trên nhóm vết chưa được dùng để tạo luật.


3. Nội dung tôi đề xuất chèn trực tiếp vào README
Nên thêm một mục mới ngay sau §2, tên là §2.1 — Chống HARKing và khóa diễn giải kết quả.
2.1. Chống HARKing và khóa diễn giải kết quả
Mục đích
EXP-016 đo mô tả trên 3.864 box chuyên gia Hydro để tạo nguồn HYDRO_DATA. EXP-016 không phải thí nghiệm xác nhận định nghĩa lớp, thuộc tính nhận diện, ngưỡng phân loại hoặc luật phân biệt 7 lớp.

Mọi kết quả quan sát được sau khi chạy phải được phân biệt giữa:
- PRE_REGISTERED: câu hỏi, phép đo, chỉ số và tiêu chí đã khóa trước khi chạy.
- EXPLORATORY: mẫu hình, tương quan, ngưỡng hoặc giả thuyết mới phát hiện sau khi xem kết quả.
- INSUFFICIENT_EVIDENCE: không đủ nhóm vết độc lập để kết luận.
- NOT_TESTED: nội dung nằm ngoài phạm vi EXP-016.
Khóa trước khi chạy
Trước lần chạy chính thức, lưu và khóa:
1. Mã nguồn script, config, seed và hash SHA-256.
2. Danh sách khung dùng cho M1 và khung kiểm tay.
3. Cách đo bề rộng sợi, xử lý trường hợp không đo được và tiêu chí loại phép đo không hợp lệ.
4. Cách tính M2–M4 theo source_group_id, định nghĩa mẫu số và cách xử lý dữ liệu thiếu.
5. Danh sách 7 lớp, 21 cặp lớp, các ô lớp × mức S1 cần báo cáo.
6. Q1–Q5 và quy tắc kết luận ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE.
Không thay đổi các nội dung trên sau khi xem kết quả. Nếu phát hiện lỗi kỹ thuật bắt buộc phải sửa, phải ghi lý do, phiên bản mới và coi lần chạy sau là một lần chạy mới; không được âm thầm thay đổi cấu hình để có kết quả thuận lợi hơn.
Khóa diễn giải
- Kết quả M1–M4 chỉ mô tả dữ liệu Hydro và nhãn chuyên gia hiện có.
- Không tự động chuyển trung vị, phân vị, khoảng kích thước hoặc tương quan quan sát được thành ngưỡng phân loại.
- Không suy luận một thuộc tính là dấu hiệu phân biệt lớp chỉ vì hai lớp có phân bố khác nhau trong kết quả.
- Không chọn riêng các cặp lớp có kết quả thuận lợi để trình bày như kết luận chính.
- Mọi phân tích bổ sung sau khi xem kết quả phải được ghi EXPLORATORY, kèm câu hỏi phát sinh và lý do phân tích.
- Ô có dưới 10 nhóm vết độc lập phải ghi INSUFFICIENT_EVIDENCE; không được diễn giải thành không có khác biệt hoặc không có quan hệ.
Quy tắc fold và chống rò rỉ
Khi sử dụng HYDRO_DATA để xây luật hoặc Class Card phục vụ đánh giá theo fold:
- Chỉ sử dụng dữ liệu phía train của fold tương ứng để hình thành hoặc điều chỉnh luật.
- Không sử dụng dữ liệu phía kiểm tra để chọn thuộc tính, chọn cặp lớp, xác định ngưỡng, sửa prompt hoặc chọn anchor trước khi chấm fold đó.
- Lưu nguồn nhóm vết và fold của mọi bằng chứng được dùng để tạo luật, Class Card và anchor.
- Kết quả tổng hợp toàn bộ 5 fold chỉ được dùng cho mô tả dữ liệu; không được dùng làm căn cứ điều chỉnh luật rồi báo cáo kết quả trên chính các fold đó như đánh giá độc lập.
Chuyển kết quả thành luật
EXP-016 không phê duyệt bất kỳ luật phân lớp mới nào.

Mỗi luật mới hình thành từ kết quả EXP-016 phải được ghi thành giả thuyết riêng, gồm:
1. Cặp lớp hoặc lớp cần phân biệt.
2. Thuộc tính quan sát được và nguồn bằng chứng.
3. Quy tắc dự kiến và điều kiện uncertain.
4. Nhóm vết dùng để hình thành giả thuyết.
5. Nhóm vết độc lập dành cho kiểm chứng.
6. Tiêu chí PASS / FAIL / INCONCLUSIVE được đăng ký trước bài kiểm mù.
Chỉ sau khi qua kiểm chứng riêng mới được nâng trạng thái từ EXPLORATORY lên VALIDATED_OPERATIONAL_RULE. Không được gọi là định nghĩa Hydro chính thức nếu chưa có xác nhận từ chuyên gia Hydro.
Báo cáo sai lệch
RPT-009 phải tách rõ:
- Kết quả đo theo kế hoạch.
- Kết quả khám phá sau khi xem dữ liệu.
- Ô thiếu bằng chứng.
- Sai lệch so với kế hoạch hoặc thay đổi cấu hình.
- Các giả thuyết cần thí nghiệm kiểm chứng tiếp theo.




4. Một điểm rất quan trọng về 5 fold
Tôi muốn nhấn mạnh: báo cáo kết quả theo 5 fold không tự động ngăn HARKing.

Ví dụ, nếu Andy xem cả 5 fold, phát hiện một ngưỡng đẹp nhất rồi dùng ngưỡng đó để đánh giá lại cả 5 fold, thì vẫn là hậu nghiệm hóa và rò rỉ thông tin.

Cách đúng:
Hoạt động	Được phép
Mô tả phân bố kích thước trên toàn bộ Hydro	Có, nhưng ghi là mô tả
Xây luật cho fold 1 từ train fold 1	Có
Dùng luật đó đánh giá fold 1	Có, nếu fold 1 chưa bị dùng để điều chỉnh luật
Xem kết quả fold 1 rồi sửa luật và chấm lại fold 1	Không
Xem toàn bộ 5 fold rồi chọn ngưỡng tốt nhất, sau đó báo cáo CV như đánh giá độc lập	Không
Dùng kết quả khám phá để tạo giả thuyết và đăng ký một bài kiểm mù mới	Có

Do Hydro không có holdout độc lập theo thiết kế hiện tại, cần đặc biệt cẩn trọng khi diễn giải kết quả 5-fold. README.md

5. Quyết định tôi khuyên Andy áp dụng
Nội dung	Quyết định
Mục tiêu M1–M4	Giữ nguyên
Q1–Q5	Giữ nguyên, khóa trước khi chạy
P0 về M1	Bổ sung như đã nêu
Chống HARKing	Thêm §2.1
RPT-009	Bắt buộc phân biệt PRE_REGISTERED và EXPLORATORY
Class Card	Không tự động biến số đo thành định nghĩa lớp
Anchor / Prompt	Chỉ dùng bằng chứng hợp lệ từ phía train
Luật mới	Phải qua bài kiểm mù riêng

Kết luận: Tôi chọn giải pháp không thay đổi phép đo EXP-016, nhưng bổ sung khóa tiền đăng ký, khóa fold, khóa diễn giải và quy trình chuyển giả thuyết sang bài kiểm mù.

Đây là cách sửa ít ảnh hưởng nhất đến kế hoạch hiện tại nhưng xử lý đúng rủi ro lớn nhất của CONS-028: không để kết quả sau khi nhìn dữ liệu bị trình bày nhầm thành giả thuyết có từ trước.