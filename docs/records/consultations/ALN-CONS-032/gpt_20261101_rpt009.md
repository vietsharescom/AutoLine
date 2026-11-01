Đánh giá chéo ALN-RPT-009 v0.2
CHƯA PHÊ DUYỆT v0.2
ĐỒNG Ý HƯỚNG THIẾT KẾ

Tôi đã đối chiếu RPT-009 với mục tiêu và phương pháp EXP-016, đặc biệt là yêu cầu chống HARKing đã trao đổi trước đó.

Nhận xét tổng thể: RPT-009 đi đúng hướng và đã có một cải tiến quan trọng ở v0.2: tách kết quả khám phá EXPLORATORY và ghi nhận sai lệch so với kế hoạch. Tuy nhiên, tài liệu vẫn có một số lỗ hổng có thể khiến kết quả đo bị diễn giải quá mức, hoặc bài kiểm mù không thực sự độc lập.

Tôi đề nghị sửa trước khi phê duyệt. Không cần đổi kiến trúc hay mục tiêu ALN-126.
1. Các điểm đạt
Nội dung	Đánh giá	Nhận xét
Vai trò của RPT-009	Đạt	Là nơi tổng hợp kết quả ALN-126, luật và card cuối
Bảng 7 lớp × 21 cặp × S1	Đạt về hướng	Phù hợp làm bảng khoảng trống
Ghi nguồn HYDRO_SOURCE, HYDRO_DATA	Đạt	Phân biệt nguồn định nghĩa mức và số liệu đo
Ghi PRE_REGISTERED / EXPLORATORY	Đạt	Giúp phân biệt kết quả theo kế hoạch và phát hiện hậu nghiệm
Lưu sai lệch và số lần xem fold	Đạt về hướng	Có ý thức kiểm soát việc nhìn dữ liệu nhiều lần
Card có nhãn nguồn	Đạt về hướng	Phù hợp với FID-014

Các nội dung này được thể hiện ở §2, §5, §6 và §7 của RPT-009. README.md

2. Các vấn đề P0 cần sửa
P0.1 — Bảng khoảng trống đang trộn ba loại trạng thái
Hiện §2 yêu cầu mỗi ô ghi:
- S1 nói gì.
- Số đo HYDRO_DATA.
- Trạng thái: có căn cứ / cùng xuất hiện nhưng tách được vùng / chưa có luật / không đủ bằng chứng.
- Cần Andy?
Vấn đề là những trạng thái này không cùng một chiều.

Ví dụ:
- “Có căn cứ” nói về nguồn bằng chứng.
- “Cùng xuất hiện nhưng tách được vùng” nói về quan hệ hình học.
- “Chưa có luật” nói về trạng thái phát triển quy tắc.
- “Không đủ bằng chứng” nói về độ đầy đủ dữ liệu.
Một ô có thể đồng thời có số liệu tốt, hai lớp cùng xuất hiện, vùng box không chồng nhau, nhưng chưa có luật phân biệt lớp.

Đề nghị: tách thành các cột độc lập:
Nhóm thông tin	Trường đề xuất
Nguồn	source_authority, source_ref
Số liệu	group_count, measurement, fold_distribution
Quan hệ cặp lớp	cooccurrence_groups, box_overlap_summary
Bằng chứng	evidence_status
Trạng thái luật	rule_status
Nhu cầu xử lý	requires_andy, requires_expert, requires_blind_test
Hậu nghiệm	result_origin

Đặc biệt, evidence_status không được thay thế bằng rule_status.
P0.2 — Phải phân biệt nhãn Hydro chuyên gia với định nghĩa lớp Hydro
Đây là điểm quan trọng nhất về mặt khoa học.

Hydro có 3.864 box chuyên gia và nhãn 7 lớp. Nhưng dữ liệu đó không đồng nghĩa chúng ta có toàn bộ quy tắc thị giác mà các chuyên gia Hydro đã sử dụng để phân biệt 7 lớp.

RPT-009 hiện ghi “S1 nói gì (HYDRO_SOURCE)”. Cần bổ sung cảnh báo:
- HYDRO_SOURCE: nguồn công bố về định nghĩa mức S1.
- HYDRO_DATA: đo đạc từ box, lớp và mức chuyên gia Hydro đã gán.
- Nhãn Hydro là mốc đối chiếu có nguồn gốc chuyên gia, không phải tài liệu định nghĩa đầy đủ các lớp.
- Không được gọi một thuộc tính mới tìm thấy trong HYDRO_DATA là tiêu chí Hydro chính thức.
Nếu không, người đọc có thể hiểu nhầm rằng một tương quan đo được từ box chuyên gia đã trở thành định nghĩa lớp chính thức.
P0.3 — Bài kiểm mù §4 chưa đủ điều kiện để gọi là kiểm chứng độc lập
RPT-009 hiện ghi:
Tập crop (nhóm vết không có ở §3) · điểm theo luật / lớp · luật đạt → AUTOLINE_OPERATIONAL, không đạt → UNRESOLVED.

Đây là hướng đúng nhưng thiếu bốn điều kiện:
1. Nhóm vết dùng kiểm tra phải được khóa trước khi Andy đặt luật.
2. Người áp dụng luật không được nhìn nhãn chuyên gia của các crop đó trước khi đưa ra kết quả.
3. Phải ghi nhận Andy đã từng nhìn thấy ảnh hoặc nhóm vết này trước đó hay chưa.
4. Phải có trạng thái INCONCLUSIVE khi mẫu quá ít hoặc kết quả không đủ để phân biệt PASS và FAIL.
Có một vấn đề thực tế: Andy là người đặt luật, đồng thời là người vận hành chính và không phải chuyên gia cáp. Vì vậy, nếu Andy vừa tạo luật vừa tự áp dụng luật, kết quả chỉ nên được gọi là bài kiểm mù nội bộ đối với nhãn tham chiếu, không nên gọi là xác nhận độc lập bởi chuyên gia.

Nhãn Hydro được giữ kín trong lúc áp dụng luật là điều kiện cần, nhưng chưa đủ để chứng minh tính độc lập của người đánh giá.

Đề nghị bổ sung:
Kết quả	Ý nghĩa
PASS	Luật đạt tiêu chí đã đăng ký trước trên nhóm vết kiểm tra
FAIL	Có đủ bằng chứng cho thấy luật không đạt tiêu chí
INCONCLUSIVE	Không đủ mẫu, độ bất định lớn hoặc không xác định được kết quả
UNRESOLVED	Chưa có luật phân biệt đáng tin cậy

PASS chỉ cho phép nâng thành AUTOLINE_OPERATIONAL, không phải HYDRO_EXPERT_CONFIRMED.
P0.4 — Cần làm rõ chống HARKing giữa §2, §4 và §6
RPT-009 đã có EXPLORATORY, nhưng chưa nói rõ một phát hiện khám phá được phép đi qua những bước nào.

Ví dụ:
1. EXP-016 phát hiện bent strand có phân bố kích thước khác spaced strand.
2. Andy xem ảnh và nghĩ rằng có thể dùng độ cong để phân biệt.
3. Andy đưa ra luật.
4. RPT-009 ghi luật vào §3.
5. Bài kiểm mù §4 sử dụng nhóm vết chưa có ở §3.
Nếu không ghi nhận lịch sử hình thành luật, người đọc không thể biết luật được đăng ký trước hay hình thành sau khi nhìn thấy kết quả.

Đề nghị: mỗi luật có một mã giả thuyết riêng và truy vết:

EXP-016 finding → hypothesis ID → rule version → blind-test set → result → card version

Phải ghi thời điểm tạo giả thuyết, thời điểm khóa luật và thời điểm mở tập kiểm tra.

Đây là khóa quan trọng nhất để RPT-009 không trở thành nơi hợp thức hóa các kết quả đã nhìn thấy.
3. P1 — Cần sửa để dữ liệu đầu ra dùng được cho FID-014
P1.1 — 21 cặp lớp cần quy định rõ cách tính
EXP-016 định nghĩa M3 theo số nhóm vết có cả hai lớp và IoU box khác lớp trong cùng khung hình. README.md


RPT-009 nên phân biệt rõ:
- Hai lớp cùng có mặt trong một nhóm vết.
- Hai lớp cùng xuất hiện trong một khung hình.
- Hai box chồng lấn hình học.
- Hai lớp thực sự khó phân biệt về mặt thị giác.
Bốn điều này không đồng nghĩa.

Không được dùng tỷ lệ chồng box cao để kết luận hai lớp khó phân biệt, hoặc dùng tỷ lệ cùng xuất hiện để kết luận hai lớp có thể phân biệt được.
P1.2 — Class Card cần truy vết đến bằng chứng cụ thể
§5 hiện chỉ ghi card cuối đưa vào configs/class_cards/hydro7_tu_dien.yaml.

Tôi đề nghị mỗi trường trong card phải có nguồn riêng:
Trường Class Card	Nguồn
concept_definition	Nguồn chính thức hoặc luật vận hành đã kiểm chứng
positive_features	Bằng chứng ảnh + nguồn nhóm vết
negative_features	Bằng chứng phân biệt với lớp dễ nhầm
confusable_classes	RPT-009 §2.2
expert_decision_rules	Chỉ ghi nếu có xác nhận chuyên gia
uncertainty_rule	Luật vận hành và điều kiện thiếu bằng chứng
severity_definition	HYDRO_SOURCE / S1
evidence_refs	EXP-016, nhóm vết, fold, bài kiểm mù

Các trường chưa có bằng chứng phải ghi UNRESOLVED, không được điền cho đủ card.
P1.3 — Số lần xem fold chưa đủ để chứng minh không rò rỉ
§7 yêu cầu số lần nhìn mỗi fold từ so_nhin.py bao. README.md


Tôi đề nghị log thêm:
- Fold nào được xem.
- Tệp hoặc hình nào được xem.
- Thời điểm xem.
- Xem số liệu hay xem ảnh.
- Có đưa ra quyết định về ngưỡng, thuộc tính, prompt, anchor hay không.
- Quyết định nào bị ảnh hưởng.
Đếm số lần xem chỉ là dấu vết kiểm toán. Nó không tự động loại bỏ rò rỉ đã xảy ra.
4. Nội dung sửa đề xuất cho RPT-009
Tôi đề nghị giữ nguyên bố cục 8 phần và bổ sung những câu khóa sau.
Bổ sung §1 — Nguyên tắc nguồn và phạm vi kết luận
RPT-009 tổng hợp bằng chứng từ nhãn chuyên gia Hydro đã tồn tại và số đo HYDRO_DATA. Nhãn chuyên gia là nguồn tham chiếu có nguồn gốc chuyên gia, nhưng không thay thế tài liệu định nghĩa thị giác đầy đủ của 7 lớp.

Mọi kết luận phải phân biệt:
- HYDRO_SOURCE: nội dung được nguồn Hydro công bố.
- HYDRO_DATA: số đo mô tả trên box chuyên gia Hydro.
- AUTOLINE_OPERATIONAL: quy tắc vận hành AutoLine đã qua bài kiểm mù nội bộ theo tiêu chí đăng ký trước.
- EXPLORATORY: phát hiện sau khi xem dữ liệu hoặc ảnh.
- UNRESOLVED: chưa có đủ căn cứ để xác định quy tắc.
Không kết luận AUTOLINE_OPERATIONAL đồng nghĩa với HYDRO_EXPERT_CONFIRMED.
Bổ sung §2 — Tách trạng thái bằng chứng và trạng thái luật
Mỗi ô lớp × mức S1 và mỗi cặp lớp phải ghi riêng:
1. Nguồn định nghĩa.
2. Số nhóm vết độc lập và phân bố theo fold.
3. Số đo hoặc quan hệ quan sát được.
4. Trạng thái bằng chứng.
5. Trạng thái luật.
6. Nhu cầu kiểm tra tiếp theo.
Không dùng một trạng thái duy nhất để đại diện đồng thời cho chất lượng bằng chứng, quan hệ hình học và tình trạng luật.
Bổ sung §4 — Điều kiện bài kiểm mù
Tập kiểm tra phải được khóa trước khi hình thành luật; nhóm vết trong tập kiểm tra không được dùng để tạo, chọn hoặc sửa luật.

Người áp dụng luật không được xem nhãn Hydro tham chiếu trước khi ghi kết quả. Lưu thời điểm khóa luật, thời điểm mở tập kiểm tra, lịch sử tiếp xúc trước đó với ảnh/nhóm vết và kết quả theo từng lớp.

Nếu người tạo luật đồng thời là người áp dụng luật, kết quả phải được ghi là bài kiểm mù nội bộ; không được tuyên bố là xác nhận độc lập bởi chuyên gia.

Kết quả gồm PASS / FAIL / INCONCLUSIVE / UNRESOLVED. PASS chỉ cho phép trạng thái AUTOLINE_OPERATIONAL, không xác nhận định nghĩa Hydro chính thức.
Bổ sung §6 — Truy vết giả thuyết khám phá
Mỗi phát hiện EXPLORATORY phải có mã riêng và ghi:
- Phát hiện ban đầu.
- Nhóm vết và fold đã xem.
- Thời điểm phát hiện.
- Giả thuyết phát sinh.
- Phiên bản luật được tạo.
- Thời điểm khóa luật.
- Tập kiểm tra độc lập dự kiến.
- Kết quả bài kiểm mù.
Không chuyển phát hiện EXPLORATORY thành luật hoặc định nghĩa lớp nếu chưa qua quy trình kiểm chứng riêng.
Bổ sung §7 — Nhật ký tiếp xúc dữ liệu
Ngoài số lần xem mỗi fold, ghi thời điểm, phạm vi dữ liệu, loại nội dung đã xem (số liệu/ảnh/nhãn), người xem và quyết định phát sinh từ lần xem đó.

Nếu đã xem tập kiểm tra trước khi khóa luật, phải ghi nhận nhiễm thông tin và không được tiếp tục gọi tập đó là tập kiểm tra mù độc lập.




5. Ma trận quyết định cuối cùng
Hạng mục	Mức	Hành động
§2: tách trạng thái bằng chứng và luật	P0	Sửa
§1: phân biệt Hydro source và Hydro labels	P0	Sửa
§4: điều kiện và mức độ độc lập của bài kiểm mù	P0	Sửa
§4 + §6: truy vết giả thuyết, luật, kiểm chứng	P0	Sửa
§7: nhật ký tiếp xúc dữ liệu	P1	Bổ sung
§2.2: định nghĩa cách tính 21 cặp	P1	Bổ sung
§5: truy vết từng trường Class Card	P1	Bổ sung
Tóm tắt kết quả	Chờ EXP-016	Không điền trước

6. Kết luận và thứ tự thực hiện
Tôi khuyên Andy không phê duyệt RPT-009 v0.2 nguyên trạng, nhưng cũng không cần viết lại toàn bộ.

Thứ tự đúng:
1. Sửa P0 của EXP-016 về phép đo M1 và khóa kế hoạch trước khi chạy.
2. Sửa P0 của RPT-009 về nguồn bằng chứng, trạng thái, bài kiểm mù và truy vết giả thuyết.
3. Khóa EXP-016 và RPT-009 trước khi mở kết quả.
4. Chạy EXP-016, xuất HYDRO_DATA.
5. Điền bảng khoảng trống RPT-009.
6. Chỉ sau đó mới xây Class Card, Anchor và Prompt theo bằng chứng hợp lệ.
Một nguyên tắc tôi muốn giữ xuyên suốt AutoLine:
Hydro cung cấp nhãn chuyên gia. EXP-016 đo đặc điểm của những nhãn đó. RPT-009 ghi nhận bằng chứng và khoảng trống. Andy đặt giả thuyết vận hành. Bài kiểm mù kiểm chứng giả thuyết. Class Card chỉ nhận những nội dung có nguồn và trạng thái bằng chứng rõ ràng.

Như vậy, AutoLine không biến tương quan thành định nghĩa, không biến giả thuyết thành sự thật, và không biến sự đồng ý với nhãn cũ thành bằng chứng rằng model hiểu đúng bản chất lỗi cáp.