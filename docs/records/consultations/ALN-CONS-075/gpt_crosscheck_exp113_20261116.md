Cross-check ALN-EXP-113 v1.1 — Pixel GT Specification và Bước B2
Kết luận: Đồng ý hướng, cần sửa trước khi duyệt v1.1
Lần này tôi đã đọc được cả phiếu cross-check và README ALN-EXP-113 bản v1.1 DRAFT trong lượt gửi. Phạm vi đánh giá gồm §2.13, B2, §3.5, §4 và câu 5–7; không xem đây là phê duyệt chạy EXP.

Kết luận điều hành: §2.13 có nền tảng đúng: pixel engine đề xuất/đo, người xác nhận; NO_VALID_MASK không bị biến thành âm; Gold lưu provenance; B2 tách khỏi tiêu chí PASS. Tuy nhiên, có bốn vấn đề cần xử lý trước khi Andy duyệt:
1. Bảng “pixel thuộc lỗi” đang trộn pixel mang bằng chứng lỗi, vùng ngữ cảnh để đo, và vùng máy có thể tạo mask. Ba thứ này không đồng nhất.
2. B2 dùng cùng người, cùng ROI, thứ tự B rồi B2; 48 giờ không loại được hiệu ứng nhớ. Chỉ số neo hiện chưa đủ định nghĩa để code nhất quán.
3. B2 dùng nguồn đã học trên LineVue phát triển. Điều này chấp nhận được để đo một quy trình hỗ trợ người dùng, nhưng không thể dùng kết quả đó làm bằng chứng độc lập hoặc dự báo hiệu quả trên video mới.
4. EXP-113 vốn là quy chuẩn box. Đưa cả Pixel GT và mask vào cùng README khiến phạm vi nghiệm thu bị mở rộng mà chưa có giao thức mask hoàn chỉnh.
Tôi đi từng câu hỏi dưới đây. Các nhận xét về cấu trúc tài liệu và tính nhất quán là kiểm tra trực tiếp; các ngưỡng mới hoặc thiết kế bổ sung được ghi rõ là ý kiến kỹ thuật, không phải kết quả thực nghiệm.
1. Nhất quán §2.13 với FID-000 §3.16 và FID-002 v0.7
Sửa.
Vị trí README	Đánh giá	Vấn đề cần giải quyết
§2.13(a)	Đồng ý	GT gồm pixel measurements + Technical Specification + Human Verification; UNREVIEWED không phải GT.
§2.13(b) ↔ FID-000 M4	Sửa	Cho máy đề xuất trước Gold phù hợp hướng mới, nhưng cần phân biệt rõ B2 là lượt đo quy trình, còn Gold T35 là quy trình tạo tập chấm. Không dùng B2 để xác nhận tính hợp lệ của Gold.
§2.13(b), (g) ↔ FID-000 M6	Sửa	may_de_xuat và nguoi_sua thuộc nhóm máy đề xuất là hợp lý. Nhưng phải có quy tắc cho box được người sửa cả hình học lẫn lớp, và box được tách/gộp từ đề xuất máy.
§2.13(c) ↔ FID-000 M8	Đồng ý	NO_VALID_MASK và UNREVIEWED không được xem là NON_DEFECT. Cần giữ luật này cả ở giao diện, export và thống kê.
§2.13(d) ↔ FID-000 M7	Sửa	Bảng có kết quả SAM/khối pixel nhưng chưa định nghĩa đầy đủ cách xác định mask đúng. M7 yêu cầu coverage và chất lượng mask trên RP; không thể lấy tỷ lệ “ra khối” hoặc SAM IoU trên các mẫu chọn sẵn làm mask coverage/quality của Gold.
§2.13(e) ↔ FID-000 M4–M5	Sửa	“Trộn, ẩn nguồn” phải hiểu là ẩn nhãn nguồn đề xuất khỏi người verify, không được xóa provenance. Phải lưu nguồn gốc, exposure và lịch sử G1/G2/bản cuối.
§2.13(f) ↔ FID-002 v0.7	Đồng ý có điều kiện	Vai tập TR-LV/CA-LV-old và loại VA/TG/EF được nêu nhất quán theo nội dung README. Nhưng phải kiểm manifest theo video, cụm khung và physical segment; chỉ tên tập không chứng minh độc lập.
§2.13(g) ↔ M6	Sửa	Thiếu nguon_box phải là UNCLASSIFIED_PROVENANCE, không được tự gán vào nhóm máy hoặc người. Cần giữ số lượng chưa phân loại trong báo cáo.

Có ba chỗ cụ thể nên sửa:

A. §2.13(b): “người luôn được sửa” là đúng, nhưng cần quy định cách ghi provenance sau chỉnh sửa. Ví dụ máy tạo một box, người tách thành hai box: hai box mới vẫn phải truy ngược được về proposal gốc; không thể chỉ ghi nguoi_them.

B. §2.13(e): ẩn nguồn không có nghĩa là làm mù tuyệt đối nếu hình dạng đề xuất vẫn hiện ra. Tên model có thể ẩn, nhưng người vẫn nhìn thấy vị trí và hình dạng mà máy gợi ý. Vì vậy phải ghi machine_assisted, không gọi là annotation_blind.

C. §2.13(d): SPACED và BENT cần dùng tên canonical SPACED_STRAND và BENT_STRAND, thống nhất với cây 8 lớp. Tránh để code có hai tên cho cùng một lớp.
2. B2 trên cùng người, cùng 30 ROI: hiệu ứng nhớ và thời gian 48 giờ
Sửa.

B2 có giá trị thực tế: đo Andy làm việc thế nào khi thấy đề xuất máy sau khi đã tự vẽ. Nhưng thiết kế này có hai loại hiệu ứng nhớ:
- Nhớ vị trí, hình dạng và lớp mà Andy đã vẽ ở lượt B.
- Nhớ quyết định của chính mình: ở B2, Andy có thể giữ lại lựa chọn cũ vì thấy quen thuộc, không hẳn vì bị máy neo.
Vì vậy, nếu B2 trùng với B, không thể kết luận đó là máy đã giúp đúng. Nếu B2 theo máy khi B khác máy, cũng không thể kết luận toàn bộ thay đổi là do máy gây ra; hiệu ứng nhớ, mệt mỏi và học lại quy chuẩn đều có thể ảnh hưởng.

48 giờ là khoảng nghỉ vận hành, không phải bảo đảm hết hiệu ứng nhớ. Tôi không thấy cơ sở thực nghiệm trong README để coi 48 giờ là ngưỡng loại bỏ trí nhớ.

Thiết kế đề xuất trong giới hạn một người:
Thành phần	Thiết kế	Vai trò
B	Andy vẽ mù 30 ROI	Mốc quyết định ban đầu
B2	Andy verify cùng 30 ROI, có đề xuất	Đo hiệu ứng hỗ trợ/neo trên cùng ROI
B3 — nếu có thể	Andy làm trên một nhóm ROI phát triển chưa từng xem, có đề xuất	Đo vận hành khi không nhớ quyết định cũ
Thứ tự	Random thứ tự ROI trong B2; không cố định thứ tự như danh sách ở B	Giảm ảnh hưởng thứ tự và mệt mỏi
Phân tích	Báo riêng B2 trên ROI cũ và B3 trên ROI chưa xem	Không trộn hiệu ứng nhớ với hiệu ứng đề xuất

Nếu không đủ ROI cho B3, vẫn chạy B2 được, nhưng báo rõ đây là within-subject repeated-ROI pilot, không phải đo neo độc lập.

Một cách cải thiện ít tốn công: chia 30 ROI thành nhóm A/B theo strata. Nếu quy trình cho phép, thêm một nhóm ROI chưa từng được Andy xem trước đó làm đối chứng mô tả. Tuy nhiên, không thể vừa giữ thiết kế cùng 30 ROI, vừa loại hoàn toàn hiệu ứng nhớ trong điều kiện chỉ có một người.

Không thay thứ tự B → B2. Đây là điều đúng: nếu cho xem đề xuất trước lượt B, lượt mù sẽ bị nhiễm và không còn là baseline.
3. Chỉ số neo: định nghĩa hiện tại chưa đủ để code
Sửa.

Câu hiện tại:
Trên candidate mà lượt B khác máy, % lượt B2 theo máy.

Có ý nghĩa trực quan nhưng chưa đủ quy tắc ghép. Cần xác định rõ “candidate” là vùng máy đề xuất, vùng người vẽ, hay một defect instance sau ghép.

Tôi đề nghị lấy proposal của máy làm đơn vị phân tích, không lấy box cuối làm đơn vị duy nhất.

Với mỗi proposal máy, ghi:
- proposal_id, vị trí, lớp gợi ý, mask/box, nguồn và hash.
- Có hay không có đối tượng tương ứng trong lượt B.
- Nếu có, trạng thái B: cùng vị trí/cùng lớp, cùng vị trí/khác lớp, box lệch, hoặc không thấy.
- B2: giữ, sửa hình học, đổi lớp, bỏ, thêm, UNCERTAIN.
- Kết quả ghép proposal ↔ annotation B ↔ annotation B2 theo quy tắc không gian và lớp.
Nên báo riêng ít nhất ba loại bất đồng:
1. Phát hiện: B không có vết tương ứng nhưng B2 xác nhận proposal máy.
2. Lớp: B thấy cùng vùng nhưng gọi lớp khác máy; B2 chuyển theo lớp máy.
3. Hình học: B thấy cùng vết nhưng biên khác máy; B2 chuyển biên về gần mask/box máy.
Không gộp cả ba thành một tỷ lệ neo. Một người có thể bị neo về vị trí nhưng không bị neo về lớp; hoặc ngược lại.

Công thức báo cáo đề xuất:
\[
A_{\text{adopt}} =
\frac{\text{số proposal bất đồng ở B mà B2 chấp nhận theo máy}}
{\text{số proposal bất đồng ở B có kết quả B2 đánh giá được}}
\]

Báo thêm riêng:
\[
A_{\text{class}},\quad A_{\text{geometry}},\quad A_{\text{detection}}
\]

Đây là tỷ lệ chấp nhận đề xuất sau bất đồng, không phải xác suất bị thiên vị và cũng không chứng minh đề xuất đúng hay sai. Cần báo cả số tử và mẫu, không chỉ phần trăm.

Ngưỡng 0,30: giữ là cờ TẠM để yêu cầu xem lại quy trình, không dùng làm PASS/FAIL. Tôi không có dữ liệu để khẳng định 0,30 là ngưỡng thống kê hợp lý. Nên ghi rõ đây là ngưỡng vận hành do nhóm chọn, chưa được hiệu chuẩn.
4. Nguồn đề xuất B2 đã học trên LineVue phát triển
Đồng ý có điều kiện.

Theo README, B2 dùng:
- RF-DETR một lớp p23_hydro1;
- khối pixel/SAM 3;
- bộ gọi lớp EXP-137/138;
- các ROI lấy từ video phát triển LineVue.
Với mục đích đo thời gian thao tác và phản ứng của người khi thấy đề xuất, đây là lựa chọn chấp nhận được. B2 không phải Gold, không tính PASS và không dùng để chứng minh model-unseen. Vì vậy, không cần ép nguồn đề xuất B2 phải unseen với ROI.

Nhưng có thể có các thiên lệch:
Nguồn	Rủi ro đối với kết quả B2
RF-DETR đã fine-tune trên LineVue phát triển	Proposal có thể quen với phân phối ảnh phát triển, nên tốc độ và tỷ lệ giữ proposal tốt hơn khi sang video mới
Pixel rules phát triển trên các ảnh LineVue	Vùng đề xuất có thể phản ánh các lựa chọn/ngưỡng đã điều chỉnh từ dữ liệu phát triển
Bộ gọi lớp EXP-137/138 đã học trên ảnh LineVue phát triển	Tỷ lệ chấp nhận lớp có thể lạc quan hơn khi gặp nguồn/cáp mới
SAM 3 và mask quality khác nhau theo lớp	Người có thể mất thời gian sửa mask kém, khiến tốc độ B2 phụ thuộc lớp và trạng thái mask

Điểm quan trọng: nguồn đề xuất không unseen không làm phép đo neo mất giá trị, nhưng làm kết quả chỉ có ý nghĩa cho đúng cấu hình và tập phát triển đã thử.

Tôi đề nghị ghi rõ trong README:
- B2_ROLE = WORKFLOW_ANCHOR_AND_TIME_PILOT
- NOT_GOLD
- NOT_MODEL_UNSEEN
- model/code/prompt/policy/preprocessing/hash phải đóng băng ở Bước 0;
- báo theo lớp và trạng thái mask;
- không dùng số B2 để tuyên bố hiệu quả trên video mới hoặc nghiệm thu hệ thống.
Cũng phải ghi rõ nếu một proposal được tạo bởi nhiều thành phần: RF tạo vị trí, pixel tạo vùng, SAM tạo mask, model khác gợi ý lớp. Một proposal_source đơn giản chỉ có một tên model sẽ không đủ lineage.
5. Bảng “pixel thuộc lỗi” theo 8 lớp
Sửa.

Tôi đồng ý bảng là cần thiết, nhưng hiện bảng đang trộn ba đối tượng:
1. Defect evidence pixels: pixel trực tiếp mang bằng chứng lỗi.
2. Measurement/context region: vùng rộng hơn cần nhìn để đo hình học hoặc quan hệ với sợi.
3. Proposal mask: vùng máy dự đoán có thể tạo ra.
Nếu không tách ba loại này, pixel GT có thể vô tình bị biến thành “mask của vùng máy làm được”, thay vì mask của phần lỗi theo định nghĩa.
Nhận xét theo lớp
Lớp	Nhận xét	Sửa cần thiết
LONG_SCRATCH	“Đường vết tương phản so nền chuẩn hoá theo sợi” còn mơ hồ; vết mảnh có thể không liên tục, hoặc tương phản thấp	Định nghĩa vùng pixel vết nhìn thấy; lưu riêng centerline/fragment và vùng ngữ cảnh. Không để hướng so với sợi trở thành điều kiện bắt buộc
ABRASION	“Sáng/mờ, phá vân” có thể chồng với glare và scratch; biên trở lại của vân có thể không rõ	Cần quy tắc phân biệt bề mặt sáng nhưng vân còn nguyên với bề mặt mài mòn phá vân. Cho phép AMBIGUOUS_BOUNDARY
DEPOSIT	“Vật chất bám, lệch màu/tương phản” chưa tách rõ deposit nhẹ với bụi/mốc	Cần thẻ âm và quy tắc bằng chứng bám dính; không dùng màu đơn độc để kết luận
CRUSHED	Đúng khi yêu cầu biến dạng, nhưng vùng tối có thể bị nhầm là lõm/dẹt	Định nghĩa dấu hiệu hình học quan sát được; nếu không thấy biến dạng thì không gọi crushed chỉ vì tối
SPACED_STRAND	Khe là bằng chứng quan hệ hình học, nhưng mask “pixel thuộc lỗi” không rõ có gồm hai mép sợi hay chỉ phần khe	Tách defect_evidence_region (khe) khỏi measurement_context (hai mép sợi và các sợi kề)
BENT_STRAND	Đây là lỗi hình học của sợi, không nhất thiết là một mảng pixel liền	Định nghĩa đoạn sợi cần đo và vùng ngữ cảnh; không coi mask SAM là GT mặc định
BROKEN_STRAND	“Chỗ đứt + đầu sợi lòi” khá rõ, nhưng có thể có mảnh bị che hoặc mất đầu sợi trong ảnh	Quy định cách ghi fragment và vùng bị che; không ép mask liên tục khi bằng chứng không liên tục
WELDED_STRAND	“Kim loại chảy nối sợi” là dấu hiệu có ý nghĩa; nhưng có thể chồng DEPOSIT hoặc vùng sém/dộp	Cần phân biệt có kim loại chảy/nối sợi với vật chất bám chưa chảy; lưu UNCERTAIN khi ảnh không phân xử được

Các chồng lấn đặc biệt
- LONG_SCRATCH ↔ ABRASION: scratch là vết tuyến tính; abrasion là vùng bề mặt bị mài mòn/phá vân. Có thể cùng tồn tại trên một ROI. Nếu cùng một vùng có hai hiện tượng thật, phải ghi hai annotation theo quy tắc overlap; không ép một lớp thắng.
- CRUSHED ↔ vùng tối: tối không đủ chứng minh biến dạng. Phải có dấu hiệu hình học của sợi.
- BENT ↔ SPACED: BENT cần bằng chứng sợi lệch khỏi cấu trúc xoắn; SPACED cần khe bất thường giữa hai sợi. Khe không đều có thể là dấu hiệu hỗ trợ BENT nhưng không đủ để tự động đổi lớp.
Hydro và các số trong bảng
Nên ghi rõ hơn rằng các số là exploratory, không phải độ chính xác đã xác nhận trên LineVue. README đã ghi “phần lớn Hydro” và một số kết quả SAM/khối pixel, nhưng người đọc vẫn có thể hiểu các tỷ lệ “86% ra khối”, “SAM 0,51” là năng lực đã sẵn sàng.

Đề nghị thêm cho từng kết quả:
- nguồn và cable type;
- số ảnh/ROI/vết;
- cách chọn mẫu;
- định nghĩa GT dùng để so sánh;
- metric và mẫu số;
- trạng thái EXPLORATORY / VALIDATED;
- phiên bản code/model.
Đặc biệt, tỷ lệ “ra khối” không đồng nghĩa với recall mask. SAM IoU trên những mẫu đã có mask cũng không đồng nghĩa với mask coverage toàn bộ defect.

Ý kiến kỹ thuật: §2.13(d) nên là bảng định nghĩa ngữ nghĩa pixel và các vùng đo; bảng năng lực từng engine nên là bảng riêng. Không nên gộp định nghĩa GT với bảng benchmark công cụ.
6. Tiêu chí PASS v1.0 khi người 2 là Claude
Sửa cách diễn giải; không đề nghị đổi ngưỡng PASS đã duyệt.

README đã nói rõ người 2 là Claude, kết quả HUMAN_AI_PILOT, hình học Claude không vào PASS, và kết luận là “đồng thuận nội bộ, không phải GT chuyên gia”. Đây là giới hạn đúng.

Tuy nhiên, phải giữ một ranh giới:
- positive agreement, instance agreement và kappa giữa Andy ↔ Claude đo mức áp dụng quy chuẩn giữa người và AI;
- median IoU Andy ↔ Andy đo độ ổn định vẽ lặp lại của Andy;
- không chỉ số nào chứng minh một annotator độc lập thứ hai ngoài đời sẽ áp dụng giống Andy.
30 ROI pilot dùng để sửa quy chuẩn, không phải mẫu xác nhận độc lập. Khoảng 100 ROI ở video khác mới là vòng xác nhận, nhưng nếu vẫn chỉ có Andy và Claude thì kết quả vẫn là internal reproducibility, không phải inter-annotator validation độc lập.
Có nên đổi theo M11 FID-000?
Không. M11 chưa phải một phần được xác nhận trong README này, và tiêu chí V4 hiện tại là bộ tiêu chí riêng đã được QĐ 296 duyệt. Không nên tự động nhập các mức EXPLORATORY/PRELIMINARY của FID-000 vào đây như thể đã có quyết định thay thế.

Tôi đề nghị:
- Giữ nguyên bốn tiêu chí PASS (1)–(4) đã duyệt.
- Giữ ≥10 vết ghép được là điều kiện báo kappa theo lớp, không đủ mẫu thì ghi “không đủ mẫu”.
- Báo số mẫu, số video, KTC bootstrap theo video; không chỉ ghi đạt/không đạt.
- PASS phải ghi phạm vi lớp nào và loại vùng nào thực sự đủ dữ liệu.
- Kết quả của Claude không được gọi là GT độc lập hoặc chuyên gia.
Một rủi ro cần ghi rõ: chỉ có 15 video phát triển, bootstrap theo video có thể cho KTC rộng và độ bất định lớn. Đây không phải lý do tự hạ tiêu chí; là lý do báo rõ giới hạn suy luận.
7. Giữ Pixel GT Specification trong README EXP-113 hay tách tài liệu?
Sửa: nên tách phần đặc tả chuẩn tắc, nhưng giữ quy trình thử nghiệm và tham chiếu trong EXP-113.

EXP-113 là thí nghiệm quy chuẩn vẽ box, có bốn tiêu chí PASS về thấy lỗi, instance, lớp và hình học box. §2.13 mở rộng sang pixel/mask/Gold protocol, trong khi README cũng ghi Gold sẽ thực hiện ở T35, không phải pilot này.

Nếu để toàn bộ §2.13 trong README EXP-113, rủi ro là:
- EXP-113 bị hiểu là đã kiểm chứng chất lượng mask dù chưa làm T35;
- tiêu chí PASS box bị hiểu nhầm là PASS Pixel GT;
- thay đổi mask spec về sau làm thay đổi lịch sử và phạm vi EXP-113;
- quy trình Gold bị gắn với một pilot box chưa có dữ liệu mask độc lập.
Cách tổ chức đề xuất:
Tài liệu	Nội dung nên giữ
EXP-113 README	Mục tiêu, B2, quy trình pilot box, liên kết tới Pixel GT Specification, các giới hạn và trạng thái
Pixel GT Specification riêng (T47/EXP-139 hoặc tài liệu đặc tả chuẩn)	Định nghĩa pixel theo lớp, mask, centerline/fragment, valid mask, measurement region, trạng thái và provenance
FID-000	Chỉ số chấm coverage/quality, quy tắc mẫu số và trạng thái kết luận
FID-002	Vai trò tập TG/EF và cờ độc lập, lineage, điều kiện Gold

Không cần tạo một EXP mới chỉ để chép nguyên văn §2.13. Nhưng cần có một tài liệu chuẩn tắc có version riêng, và EXP-113 chỉ tham chiếu phiên bản đó.

B2 vẫn ở EXP-113 vì nó là một phép đo quy trình gán nhãn và hiệu ứng đề xuất, không phải tiêu chuẩn pixel.
8. Trang verify và unit test
Sửa. Ba test hiện có trong README là đúng nhưng chưa đủ:
- chế độ mù không tải proposal;
- NO_VALID_MASK không lưu thành NON_DEFECT;
- bản đầu không bị ghi đè.
Cần bổ sung các test phản chứng sau:
Test	Tình huống	Kết quả bắt buộc
V1	Mở chế độ mù, sau đó đổi sang verify	Không rò proposal ngược vào bản mù đã lưu
V2	Mở verify, sau đó đổi lại mù	Proposal bị ẩn; bản mù không chứa thông tin proposal
V3	Người sửa box/mask/lớp	Lưu cả proposal gốc và bản cuối, có lineage
V4	Người tách một proposal thành nhiều fragment	Mỗi fragment truy về proposal gốc; không gán nhầm thành người thêm
V5	Người gộp nhiều proposal	Lưu nhiều parent proposal IDs, không mất provenance
V6	NO_VALID_MASK nhưng người xác nhận defect	Candidate vẫn là defect; mask status vẫn không hợp lệ
V7	NO_VALID_MASK và người đánh dấu UNCERTAIN	Không tự chuyển thành NON_DEFECT
V8	Thiếu nguon_box hoặc proposal_source	Báo lỗi provenance/không phân loại; không tự gán mặc định
V9	Proposal hash thay đổi giữa Bước 0 và B2	Từ chối chạy hoặc đánh dấu phiên B2 không hợp lệ
V10	Ghi lại bản đầu / bản cuối	Không thể sửa đè bản đầu; audit log ghi được thao tác
V11	Người bỏ proposal máy	Lưu thao tác bỏ và lý do; không xoá lịch sử proposal
V12	Người thêm vết không có proposal	Ghi nguon_box=nguoi_them, không tự tạo proposal giả
V13	Người chỉ sửa lớp, không sửa box	Provenance vẫn thuộc nhóm máy đề xuất theo M6
V14	Refresh trang / mất kết nối / mở lại ROI	Khôi phục đúng phiên, không nhân đôi annotation hoặc mất log
V15	Đồng thời có UNCERTAIN, NO_VALID_MASK, UNREVIEWED	Không trạng thái nào tự động biến thành NON_DEFECT

Một điểm rất quan trọng: chế độ mù không chỉ là ẩn lớp giao diện. Phải kiểm tra ở tầng dữ liệu và API nội bộ của trang: file proposal không được nạp vào session mù, không có đường dẫn có thể truy cập từ giao diện, và không bị đưa vào JSON xuất ra.

Bảng ưu tiên sửa
Mức	Việc cần làm	Vị trí
P0	Tách defect_evidence_region, measurement_context và proposal_mask; định nghĩa rõ “pixel thuộc lỗi” theo từng lớp	§2.13(d)
P0	Định nghĩa cách ghép proposal máy ↔ lượt B ↔ B2; tách neo phát hiện, lớp và hình học; ghi tử số/mẫu số	§3.1 B2, §3.5
P0	Ghi rõ B2 là repeated-ROI workflow pilot, có hiệu ứng nhớ; 48 giờ không phải bảo đảm hết nhớ	§3.1 B2, §3.5
P0	Bổ sung provenance cho tách/gộp/sửa box và mask; không để nguoi_sua hoặc box thiếu nguồn bị phân loại sai	§2.13(b), (g), §4
P0	Phân biệt “ẩn nguồn” với annotation_blind; lưu exposure và proposal lineage trong Gold protocol	§2.13(e)
P1	Tách bảng định nghĩa pixel GT khỏi bảng năng lực engine và benchmark SAM/khối pixel	§2.13(d)
P1	Chuẩn hoá tên lớp SPACED_STRAND, BENT_STRAND, BROKEN_STRAND, WELDED_STRAND và trạng thái provenance	§2.13(d), (g)
P1	Bổ sung V1–V15 cho chế độ verify, nhất là mù/verify, tách/gộp, bản đầu/bản cuối và provenance	§4
P1	Ghi rõ B2 không model-unseen, không Gold, không PASS; kết quả chỉ áp dụng cho đúng nguồn đề xuất và dữ liệu phát triển	§3.1, §3.5
P1	Giữ tiêu chí PASS v1.0 nhưng báo rõ HUMAN_AI_PILOT, số mẫu, số video, KTC và phạm vi lớp đạt	§3.5–§3.6
P2	Bổ sung B3 trên ROI chưa từng xem để có đối chứng mô tả về hiệu ứng nhớ	§3.1
P2	Phân tầng B2 theo lớp, kích thước, trạng thái mask và nguồn đề xuất	§3.5
P2	Tách Pixel GT Specification thành tài liệu chuẩn tắc có version riêng; EXP-113 chỉ tham chiếu	§2.13

Kết luận duyệt
Tôi đồng ý duyệt hướng kiến trúc của v1.1, nhưng chưa khuyến nghị Andy duyệt nguyên trạng cả gói §2.13 + B2.

Có thể chuẩn bị code/test cho phần đã rõ, nhưng cần giữ đúng ranh giới:
- EXP-113 v1.0: vẫn là bản APPROVED theo QĐ 296.
- v1.1: vẫn DRAFT; §2.13 và B2 chưa được thực thi trước khi Andy duyệt theo QĐ 109.
- B2: có thể đo hiệu ứng hỗ trợ/neo và tốc độ trong quy trình nội bộ; không phải Gold, không phải bằng chứng độc lập, không vào PASS.
- Pixel GT: hướng đúng nhưng cần đặc tả ranh giới pixel và mask riêng trước khi dùng làm chuẩn chấm.
- Gold T35: vẫn phải tuân thủ FID-002 và FID-000; không lấy kết quả B2 thay cho điều kiện độc lập của Gold.
Một điểm tôi muốn nhấn mạnh: B2 có thể cho biết máy làm thay đổi quyết định của Andy như thế nào, nhưng không tự cho biết máy làm quyết định của Andy đúng hơn hay sai hơn. Muốn đo độ đúng, phải có đáp án tham chiếu độc lập; muốn đo neo, phải có baseline bất đồng được ghép đúng; muốn đo tốc độ, phải tách thời gian thao tác khỏi thời gian máy chạy.

Vì vậy, nếu phải chọn ba việc cần sửa ngay trước khi gửi Andy duyệt, tôi chọn: (1) định nghĩa pixel theo ba vùng riêng; (2) chốt thuật toán ghép và công thức neo B2; (3) hoàn thiện provenance và test chế độ mù/verify.

Nguồn đã kiểm: README EXP-113 v1.1 DRAFT và phiếu cross-check được đính kèm trong lượt này. README(20261116-163724).md
 GUI_AI_CROSSCHECK_EXP113_v11.md