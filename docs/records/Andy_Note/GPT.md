Tôi đã đọc toàn bộ ALN-FID-007 v1.3. Kết luận sơ bộ: chưa nên approve v1.3 nếu mục tiêu là chốt bộ lớp làm nền cho toàn bộ vòng đời model AutoLine.

Điểm quan trọng: tài liệu đang làm khá tốt việc khóa 7 tên lớp Hydro, 16 cặp lớp–mức S1, luật vẽ, manifest và kiểm tra dữ liệu. Nhưng “taxonomy đúng” chưa đồng nghĩa “model đã có đủ định nghĩa để phân biệt 7 lớp”. Tôi thấy một khoảng trống cần xử lý trước khi lấy bộ lớp này làm chuẩn cho class card, prompt, anchor, train và evaluation.
ALN-FID-007_20261030_BO_LOP_HYDRO.md
1. Các điểm đúng và nên giữ
Hạng mục	Nhận xét
7 lớp chuẩn	Đúng tên gốc Hydro, không thêm other, mold hay lớp tự đặt.
ID	class_id và hydro_class_id dùng chung số 1–7 có chủ đích; CVAT ID được ánh xạ theo tên, không dùng làm ID chuẩn.
Mức S1	Đúng 16 cặp lớp–mức; mức thuộc từng lớp, không dùng lẫn giữa các lớp.
Target model	Loại muc khỏi target nhưng giữ trong annotation, dữ liệu chuẩn và báo cáo là quyết định hợp lý.
Manifest	Một nguồn chuẩn duy nhất, có version/hash; thay đổi taxonomy phải truy vết được.
Luật vẽ	Tách taxonomy, luật vẽ và luật chấm là rất quan trọng. Không nên gộp chúng thành một bộ quy tắc.
Bất định	Không ép người hoặc model đoán một trong bảy lớp khi không đủ bằng chứng.
Anchor	Có quy tắc provenance, tránh dùng gold hoặc ảnh dẫn xuất từ gold; không mặc định quyền dùng ảnh cho model.

Các phần này có nền tảng tốt và không thấy lý do phải thay đổi hướng thiết kế. ALN-FID-007_20261030_BO_LOP_HYDRO.md
 ALN-FID-007_20261030_BO_LOP_HYDRO.md

2. Các vấn đề cần giải quyết trước khi approve
P0 — cần xử lý trước khi chốt làm chuẩn model
P0.1 — Có taxonomy, nhưng chưa có đủ định nghĩa nhận diện 7 lớp cho model.

§3.1 hiện xác định:
- ID và tên bảy lớp.
- Mức S1 của từng lớp.
- Định nghĩa mức theo S1.
Nhưng định nghĩa mức không phải định nghĩa bản chất của lớp. Ví dụ, bảng S1 nói bent strand có mức light hoặc important, nhưng không mô tả đầy đủ dấu hiệu hình ảnh nào phân biệt bent strand với spaced strand.

Đây là khoảng trống quan trọng vì model cần biết dấu hiệu nào ủng hộ lớp, dấu hiệu nào loại trừ lớp và khi nào phải abstain. FID-014/J01 — class card, prompt, anchor — phải cung cấp phần đó. FID-007 cần tham chiếu chính xác phiên bản FID-014 được dùng, thay vì chỉ nhắc tới engine G5.

Đề nghị bổ sung vào §3.4 một dependency rõ ràng:
- FID-007 là nguồn chuẩn cho taxonomy, class ID và mức S1.
- FID-014 là nguồn chuẩn cho định nghĩa nhận diện bằng hình ảnh, thuộc tính, luật phân biệt lớp và hành vi bất định của engine.
- Mọi class card, prompt và anchor phải tham chiếu taxonomy_version tương thích với manifest FID-007.
- Không được dùng prompt hoặc class card để tự ý thay đổi định nghĩa taxonomy.
ALN-FID-007_20261030_BO_LOP_HYDRO.md
 ALN-FID-007_20261030_BO_LOP_HYDRO.md


P0.2 — Cần có ma trận phân biệt cặp lớp, không chỉ nêu một cặp chưa có luật.

D1b hiện nêu bent ↔ spaced là cặp chưa có luật chuyên gia. Nhưng với model bảy lớp, vấn đề không chỉ nằm ở cặp này. Các cặp dễ nhầm khác cũng cần được ghi nhận, ví dụ:
- broken strand ↔ welded strand
- welded strand ↔ spaced strand
- deposit ↔ welded strand
- long scratch ↔ crushed
Đây là các cặp cần kiểm tra, không phải kết luận rằng chúng chắc chắn không phân biệt được.

Đề nghị có ma trận 7 × 7 (21 cặp không tính đường chéo), với trạng thái cho từng cặp:
- Có dấu hiệu chuyên gia phân biệt được.
- Có thể cùng xuất hiện nhưng vùng biểu hiện tách được.
- Chưa có luật chuyên gia.
- Không đủ bằng chứng để kết luận.
Chỉ các cặp đã có căn cứ mới được đưa vào luật phân loại tự động. Các cặp chưa có luật phải có đường abstain rõ ràng. Không tự tạo thứ tự ưu tiên lớp chỉ dựa trên tên lớp.

P0.3 — unclear không nên tự động bị coi là “không có dấu hiệu”.

Phụ lục V13.2 định nghĩa khong_dau_hieu là không lớp nào thỏa luật bắt buộc, trong đó unclear được coi là không thỏa. ALN-FID-007_20261030_BO_LOP_HYDRO.md


Điều này có thể tạo ra hai tình huống khác nhau nhưng cùng một kết quả:
1. Model đã quan sát đủ thuộc tính, nhưng không thuộc lớp nào.
2. Model không đủ thông tin để biết thuộc tính đó có hay không.
Hai tình huống không tương đương. Trường hợp thứ hai nên là bất định do thiếu thông tin, không phải kết luận rằng không có dấu hiệu.

Đề nghị:
- Chỉ dùng khong_dau_hieu khi các thuộc tính cần thiết đã được quan sát đủ và không có lớp nào thỏa điều kiện.
- Nếu thuộc tính thiết yếu là unclear, cần abstain với lý do riêng, hoặc dùng mã bất định phù hợp đã được thống nhất trong FID-014/FID-002.
- Không tự thêm mã vào danh sách đóng trước khi thống nhất schema.
P0.4 — ngoai_pham_vi đang gom hai trạng thái khác bản chất.

D1b gom:
- ngoai_7_lop: có hiện tượng thật nhưng nằm ngoài bảy lớp.
- khong_phai_loi: bóng, phản xạ, cây cỏ, phụ kiện, thước.
Hai loại này đều không phải một trong bảy lớp, nhưng ý nghĩa khác nhau:
- Loại thứ nhất là lỗi hoặc hiện tượng thật ngoài phạm vi taxonomy.
- Loại thứ hai là đối tượng không phải lỗi.
Tài liệu đã ghi rõ chúng không mặc định là vùng sạch hay FP. Đây là điểm tốt. Tuy nhiên, cần bảo đảm schema FID-002 và luật chấm FID-000 giữ được sự khác biệt đó, không để hai loại bị nhập thành một loại negative hoặc clean khi train và đánh giá.

Tôi không nhất thiết yêu cầu đổi bốn uncertainty_type hiện tại. Có thể giữ cấu trúc bao ngoài, nhưng phải định nghĩa rõ trạng thái và cách xử lý riêng cho hai reason này.
ALN-FID-007_20261030_BO_LOP_HYDRO.md
3. Các điểm P1 — không nhất thiết chặn hướng duyệt, nhưng phải ghi thành việc cụ thể
Mục	Vấn đề	Đề nghị
D1b — provenance	Khi người duyệt giữ bất định, nguồn máy ban đầu bị thay bằng nguoi_duyet.	Lưu cả đề xuất máy ban đầu và quyết định cuối của người; không ghi đè mất lịch sử.
B3	Luật hai lớp cùng một vùng không tách được vẫn là luật tạm.	Ghi rõ kết quả pilot và hành động nếu gặp ca thật; không tự xem là luật chuyên gia đã xác nhận.
C4–C5	Đo bề rộng sợi và xác định đúng ngưỡng S1 có thể không ổn định trên ảnh LineVue.	Ghi nhận vị trí đo, ca sát ngưỡng và trường hợp không đo được; không tự sửa ngưỡng S1.
T9	bent strand / important chỉ có một nhóm vết trong Hydro.	Giữ INSUFFICIENT; không dùng ba ảnh cùng nhóm làm bằng chứng đa dạng hoặc anchor đại diện.
T11	Andy kiểm đề xuất máy, không vẽ độc lập từ đầu.	Chỉ kết luận tính khả dụng và nhất quán nội tại của quy trình; không tuyên bố đã xác nhận độ đúng chuyên gia hay recall.

ALN-FID-007_20261030_BO_LOP_HYDRO.md
 ALN-FID-007_20261030_BO_LOP_HYDRO.md
 ALN-FID-007_20261030_BO_LOP_HYDRO.md
 ALN-FID-007_20261030_BO_LOP_HYDRO.md

4. Kiểm tra riêng phần mới v1.3 — D1b
Tôi đồng ý với hướng bổ sung bốn loại bất định và danh sách mã đóng. Nó giải quyết một vấn đề quan trọng: bất định do người, do máy, do chưa có luật và do ngoài phạm vi không nên bị đếm lẫn nhau.

Tuy nhiên, cần chỉnh ba điểm trước khi xem D1b là hợp đồng hoàn chỉnh:
1. Không để unclear biến thành khong_dau_hieu như P0.3.
2. Giữ provenance của đề xuất máy kể cả khi người duyệt đưa ra quyết định cuối.
3. Làm rõ cách ngoai_pham_vi được biểu diễn và đánh giá trong FID-002/FID-000.
Canary (a)–(f) hiện tại kiểm được một số lỗi schema quan trọng, nhưng chưa kiểm đủ ba điểm trên. Nên thêm test cho chúng. ALN-FID-007_20261030_BO_LOP_HYDRO.md

5. Quyết định đề nghị
Phạm vi	Đề nghị
7 lớp, tên và ID Hydro	Giữ
16 cặp mức S1	Giữ
Manifest và version/hash	Giữ
Luật vẽ A/B/C/D	Giữ, có điều kiện pilot đối với B3 và các điểm đang ghi rõ là tạm
D1b bốn loại bất định	Giữ hướng, sửa các điểm P0.3–P0.4
Class definition cho model	Phải liên kết chặt với FID-014
Ma trận phân biệt 21 cặp lớp	Cần bổ sung
Anchor và quyền sử dụng	Giữ nguyên nguyên tắc provenance và kiểm tra quyền

Kết luận: CHƯA SẴN SÀNG APPROVE v1.3.

Lý do chính không phải bảy lớp Hydro sai. Lý do là tài liệu chưa khóa đủ cách model nhận diện và phân biệt bảy lớp. Đây là rủi ro xuyên suốt: nếu định nghĩa lớp không rõ, prompt, anchor, dữ liệu train, nhãn người duyệt và kết quả evaluation có thể cùng dùng một tên lớp nhưng lại hiểu khác nhau.

Tôi đề nghị sửa đúng các P0 trên, không thiết kế lại taxonomy, không thêm lớp thứ tám và không tự sáng tạo định nghĩa chuyên gia. Sau đó cross-check lại với FID-014 để bảo đảm hai tài liệu khớp nhau trước khi anh approve.

---------
Tôi đồng ý với nhận định của anh. Đây không còn là vấn đề sửa vài câu trong FID-007. P0 thực sự là chưa có một hệ thống định nghĩa lớp đủ rõ để người mới và AI cùng nhìn một vùng ảnh, áp dụng cùng tiêu chí, rồi đưa ra quyết định nhất quán.

Ví dụ bent strand và spaced strand: tài liệu hiện có tên lớp và mức S1, nhưng chưa trả lời đủ những câu hỏi quan trọng:
- Dấu hiệu hình ảnh nào xác nhận bent strand?
- Dấu hiệu nào xác nhận spaced strand?
- Khi nào một vùng vừa có dấu hiệu cong vừa có dấu hiệu hở?
- Khi nào hai lớp tạo thành hai vùng riêng để vẽ hai box?
- Khi nào phải ghi bất định thay vì đoán?
- light được xác định thế nào trên ảnh LineVue, không phải bằng một ngưỡng pixel lấy từ Hydro?
Nếu không giải quyết tầng định nghĩa này trước, class card, prompt và anchor có thể chỉ làm cho một định nghĩa chưa rõ được lặp lại nhất quán — chứ không làm nó đúng hơn.

Khuyến nghị của tôi: đừng cố nhồi tất cả vào FID-007. Hãy tách “chuẩn lớp chuyên gia”, “chuẩn vận hành gán nhãn LineVue” và “cách model học/đề xuất lớp” thành các tầng có quan hệ và thứ tự phê duyệt rõ ràng.
1. Gốc rễ: đang thiếu “chuẩn diễn giải lớp”, không phải thiếu prompt
Tôi đối chiếu FID-007 với bối cảnh AutoLine và thiết kế FID-014/J01. Có một dữ kiện quyết định:

Hydro cung cấp nhãn 7 lớp và bảng S1 về mức độ, nhưng không công bố đầy đủ định nghĩa nhận diện hình ảnh cho 7 lớp. Hồ sơ dự án cũng ghi nhận chuyên gia Hydro cần ít nhất 4 người và 5 vòng lặp mới thống nhất được quy tắc gán lớp. Andy hiện không phải chuyên gia cáp và bài kiểm 20 box Hydro trước đây chỉ khớp 11/20 box về lớp. Pasted markdown(1).md


Vì vậy, không thể giải quyết bằng cách để GPT viết bảy đoạn mô tả nghe có vẻ chuyên môn. Làm vậy sẽ tạo ra định nghĩa do AI suy diễn, rồi vô tình biến nó thành “chuẩn Hydro”.

Tôi đề nghị phân biệt ba loại tri thức:
Loại tri thức	Ví dụ	Ai/cái gì có quyền xác lập?
Định nghĩa chuẩn	Bản chất của bent strand, khác gì spaced strand	Nguồn Hydro hoặc chuyên gia cáp có thẩm quyền xác nhận
Quy tắc vận hành	Trên ảnh LineVue này đo ở đâu, khi nào ghi uncertain	Quy trình AutoLine, phải kiểm chứng bằng pilot
Giả thuyết máy	12 thuộc tính có đủ để suy ra 7 lớp không	Thí nghiệm N1/F07, không được coi là sự thật trước khi đo

Đây là ranh giới quan trọng nhất. Nếu không tách ba loại này, chúng ta sẽ trộn định nghĩa chuyên gia, quy ước do dự án tự đặt và suy luận của GPT vào cùng một class card.
2. Giải pháp tốt nhất: xây một “chuẩn lớp có bằng chứng” trước khi hoàn thiện J01
Tôi đề nghị triển khai thành 6 tầng, theo đúng thứ tự phụ thuộc.
Tầng 1 — đã có nền tảng
FID-007: Taxonomy contract

Khóa 7 class ID, tên Hydro, 16 cặp mức S1, version/hash và luật vẽ. Không tự ý đổi taxonomy.


Tầng 2 — còn thiếu, quan trọng nhất
Class Definition Standard — định nghĩa nhận diện lớp

Mỗi lớp có dấu hiệu xác nhận, dấu hiệu loại trừ, trường hợp dễ nhầm, điều kiện không đủ bằng chứng và ví dụ đã được phân xử. Các cặp lớp phải có quy tắc hoặc được đánh dấu chưa có quy tắc.


Tầng 3 — kiểm tra khả năng áp dụng
Hydro reference set + bài kiểm người

Tập ví dụ có nguồn, nhóm vết, lớp/mức, lý do phân xử; kiểm tra người mới có áp dụng được định nghĩa hay không.


Tầng 4 — J01 / FID-014
Class card + prompt + anchor

Chuyển định nghĩa đã có căn cứ thành cấu hình cho người và model. Anchor lấy theo fold, có provenance; không dùng ảnh gold.


Tầng 5 — F07 / G5 / N1
Kiểm chứng cách máy gọi tên

So GPT chọn lớp trực tiếp (M1) với GPT trả thuộc tính rồi luật gán lớp (M2). Chỉ giữ G5 nếu thí nghiệm chứng minh có lợi ích.


Tầng 6 — LineVue
Gold LineVue và kiểm chứng chuyển miền

Kiểm tra người và model trên ảnh hiện trường, có nhãn độc lập, giữ riêng khỏi train, prompt và anchor.


Tôi không khuyến nghị tạo sáu FID độc lập. Có thể giữ FID-007 làm hợp đồng taxonomy, FID-014 làm nơi khai báo J01, nhưng cần một phần định nghĩa lớp có thẩm quyền và một bộ hồ sơ bằng chứng dùng chung. Các tài liệu phải tham chiếu cùng version, không sao chép định nghĩa ra nhiều nơi.
3. Xử lý ví dụ khó: bent strand vs spaced strand, và mức light
Đây là ví dụ cho thấy tại sao không thể chỉ viết class card bằng cảm tính.
3.1 Phải tách hai câu hỏi
Câu A — Đây là lớp nào?
- bent strand: có dấu hiệu cong/lệch của sợi?
- spaced strand: có dấu hiệu khe hở giữa các sợi hoặc thấy lớp sợi bên dưới?
Đây mới là phần định nghĩa nhận diện lớp. Nhưng FID-007 hiện chưa cung cấp đủ tiêu chí chuyên gia để phân xử khi cả hai dấu hiệu cùng xuất hiện. Tài liệu cũng đã ghi nhận cặp này chưa có luật chuyên gia. ALN-FID-007_20261030_BO_LOP_HYDRO.md


Câu B — Nếu đã xác định lớp, mức là gì?

Theo bảng S1 hiện có:
Lớp	Mức nhẹ (light)	Mức nặng (important)
bent strand	Độ cong/lệch nhỏ hơn bề rộng một sợi	Độ cong/lệch lớn hơn bề rộng một sợi
spaced strand	Hở nhẹ, chưa thấy lớp sợi bên dưới	Thấy lớp sợi bên dưới

ALN-FID-007_20261030_BO_LOP_HYDRO.md
Điểm cần chú ý: light không phải một định nghĩa chung cho cả bảy lớp. Nó là giá trị theo từng lớp, với tiêu chí khác nhau. broken strand và welded strand cũng không dùng hai mức light/important như các lớp trên.
3.2 Điều chưa được phép tự kết luận
Đối với bent strand, câu “độ lệch nhỏ hơn bề rộng một sợi” vẫn chưa giải thích đầy đủ:
- Đo độ lệch từ đường tâm nào?
- Nếu sợi vốn cong theo hình học bình thường của cáp thì có tính là bent không?
- Nếu vừa cong vừa hở thì chọn lớp nào?
- Nếu ảnh chỉ cho thấy khe hở mà không đủ bằng chứng về sự cong thì sao?
- Nếu không xác định được sợi tham chiếu thì mức nào?
FID-007 C4 đề xuất cách đo bề rộng sợi tham chiếu, nhưng chính tài liệu cũng đánh dấu đó là đề xuất AutoLine, chưa phải định nghĩa chuyên gia. ALN-FID-007_20261030_BO_LOP_HYDRO.md


Giải pháp: không để GPT tự giải những câu hỏi này. Tạo một hồ sơ ca khó cho cặp bent ↔ spaced, đưa ảnh Hydro gốc, nhãn chuyên gia, các khung liên quan và lý do bất đồng cho người có chuyên môn phân xử. Nếu không có người đủ thẩm quyền xác nhận, giữ trạng thái chua_co_luat; model không được tự tạo luật.
4. Gold LineVue: không thể dùng một người không chuyên để tạo “gold chuyên gia”
Đây là phần tôi muốn đặc biệt nhấn mạnh.

Gold LineVue phải trả lời được: model có nhận diện đúng theo chuẩn Hydro trên ảnh hiện trường không? Nếu Andy tự vẽ, rồi dùng chính nhãn Andy để chấm model, chúng ta chỉ đo model khớp với Andy đến đâu, không chứng minh model khớp chuẩn chuyên gia.

Hồ sơ hiện tại cũng xác nhận gold LineVue chưa được tạo. Hai video _09 và _14 được giữ cho đánh giá, nhưng Andy đã từng xem hai video này nên không thể gọi chúng là hoàn toàn độc lập với người phát triển. _09 trong CONS-028 là kiểm tra vận hành một lần, không phải gold có ground truth chuyên gia. Pasted markdown(1).md
 Pasted markdown(3).md

Tôi đề nghị gold LineVue có hai tầng
Tầng	Ai thực hiện	Mục đích
Gold vận hành	Andy theo FID đã khóa	Đo quy trình thực tế: bỏ sót, thêm nhầm, sửa box, thời gian, bất định
Gold tham chiếu chuyên môn	Chuyên gia cáp độc lập, hoặc hội đồng phân xử có năng lực	Xác định lớp và mức theo chuẩn có căn cứ; giải quyết ca bất đồng

Quy trình tạo gold tham chiếu:
1. Chọn video/nhóm vết giữ riêng, không dùng để train, làm anchor hay viết prompt.
2. Người gán nhãn không xem đề xuất của model và không xem nhãn cũ LineVue.
3. Mỗi vùng được ghi box, lớp, mức, trạng thái bất định và lý do.
4. Ca bất đồng được chuyển phân xử; giữ lại nhãn ban đầu và quyết định cuối.
5. Báo cáo đồng thuận giữa người gán nhãn, tỷ lệ bất định và số ca chưa thể phân xử.
Nếu chưa tìm được chuyên gia, vẫn có thể tạo operational reference set do người không chuyên thực hiện, nhưng phải ghi rõ giới hạn. Không gọi nó là expert gold và không dùng nó để tuyên bố độ đúng theo Hydro.

Cũng không cần ép cả bảy lớp đều có đủ số lượng để chấm ngay. Lớp thiếu mẫu độc lập phải báo insufficient evidence, như nguyên tắc dự án đã chốt.
5. Anchor, class card và prompt: làm sau khi có định nghĩa, không làm thay định nghĩa
Class card nên có hai phần riêng
Phần A — định nghĩa có thẩm quyền
- class_id, canonical_name
- concept_definition
- positive_features
- negative_features
- confusable_classes
- expert_decision_rules
- known_ambiguities
- uncertainty_rule
- severity_definition
- source_authority và evidence_refs
Mỗi nội dung phải đánh dấu nguồn:
- HYDRO_SOURCE: có căn cứ trực tiếp từ tài liệu/nhãn Hydro.
- EXPERT_ADJUDICATED: được chuyên gia phân xử.
- AUTOLINE_OPERATIONAL: quy ước vận hành do dự án đề xuất và đã pilot.
- UNRESOLVED: chưa có căn cứ, không được dùng như luật bắt buộc của model.
Phần B — biểu diễn cho AI
- Câu mô tả ngắn.
- Dấu hiệu cần kiểm tra.
- Dấu hiệu loại trừ.
- Cặp lớp dễ nhầm và câu hỏi phân biệt.
- Khi nào trả uncertain.
- JSON schema đầu ra.
Không nên viết prompt trước rồi lấy nội dung prompt làm định nghĩa lớp. Prompt là cách truyền đạt chuẩn, không phải nơi tạo chuẩn.
Anchor phải có vai trò giới hạn
Tôi đề nghị thử ba cấu hình:
- Không dùng anchor.
- Một anchor/lớp.
- Ba anchor/lớp; năm anchor/lớp chỉ thử nếu có đủ ví dụ độc lập và có lý do.
Chọn anchor theo nhóm vết, đa dạng góc nhìn và tình huống; không lấy ảnh từ gold hoặc fold đang được chấm. FID-007 đã có nguyên tắc fold-specific và provenance; cần giữ nguyên. ALN-FID-007_20261030_BO_LOP_HYDRO.md


Anchor không được dùng để “bỏ phiếu” thay cho định nghĩa. Nếu anchor của bent chỉ lấy từ một nhóm vết, như hạn chế đã ghi ở FID-007, thì nó không đại diện được sự đa dạng của lớp.
6. F07/G5: không để giả thuyết trở thành điều kiện nền của cả hệ thống
G5 có ý tưởng hợp lý: GPT trả lời các thuộc tính nhìn thấy được, sau đó luật xác định lớp. Nhưng giả thuyết “12 thuộc tính đủ để suy ra 7 lớp” chưa được chứng minh.

Tôi đề nghị giữ đúng cấu trúc kiểm chứng:
Nhánh	Cách làm	Vai trò
M0	Baseline tham chiếu	Biết mức đoán cơ bản
M1	GPT chọn trực tiếp 7 lớp + uncertain	Đối chứng chính
M2	GPT trả 12 thuộc tính + luật chuyên gia + uncertain	Kiểm G5
M3	Từ điển/biến thể tên	Nhánh phụ, không thay định nghĩa

N1 cần chạy trên cùng các vùng Hydro có nhãn chuyên gia, chia theo nhóm vết, dùng cùng điều kiện đầu vào và không lấy anchor từ fold đang chấm.

Các tiêu chí phải được đăng ký trước:
- Macro top-1 theo lớp.
- Ma trận nhầm, đặc biệt các cặp khó.
- Coverage và selective accuracy.
- Tỷ lệ uncertain.
- Độ nhất quán qua các lần chạy.
- Độ đúng của từng thuộc tính.
- Mức cải thiện thực tế tối thiểu so với M1.
Quyết định sau N1:
- PASS: M2 đạt tiêu chí thống kê, hiệu quả thực tế và coverage đã đăng ký.
- FAIL: bằng chứng đủ mạnh cho thấy M2 không có lợi ích cần thiết hoặc kém hơn tiêu chí đã đăng ký; bỏ luật thuộc tính → lớp khỏi nhánh chính.
- INCONCLUSIVE: chưa đủ bằng chứng; không triển khai G5 làm bộ phân loại mặc định.
Một lưu ý quan trọng: nếu M2 không tốt hơn M1, vẫn có thể giữ việc trích xuất thuộc tính nếu nó hữu ích cho người duyệt. Không cần giữ phần suy ra lớp bằng luật chỉ vì đã đầu tư xây dựng nó.

Ngay cả khi N1 PASS trên Hydro, điều đó cũng không chứng minh G5 hoạt động tốt trên LineVue. Phải đánh giá chuyển miền riêng.
7. Thứ tự công việc tôi khuyên chọn
Tôi không muốn anh phải đồng thời giải quyết FID-007, FID-014, F07, gold và anchor như năm dự án riêng. Hãy biến chúng thành một chuỗi phụ thuộc:
1. Khóa phạm vi FID-007
   
   Giữ nguyên bảy lớp và S1. Chưa tuyên bố rằng đã có đủ định nghĩa nhận diện lớp cho model.
2. Lập hồ sơ 7 lớp và 21 cặp phân biệt
   
   Thu thập ví dụ Hydro, đánh dấu cặp đã có căn cứ, cặp chưa có luật và cặp cần chuyên gia phân xử. Không tự điền định nghĩa còn thiếu.
3. Giải quyết các ca khó bằng người có chuyên môn
   
   Ưu tiên bent ↔ spaced, deposit ↔ welded, long scratch ↔ crushed. Đặc biệt xác định cách hiểu và đo mức S1 trên ảnh thực tế.
4. Pilot khả năng áp dụng của định nghĩa
   
   Cho Andy và người thử nghiệm khác áp dụng độc lập trên bộ ảnh không phải anchor/gold. Ghi nhầm lớp, nhầm mức, bất định và nguyên nhân.
5. Hoàn thiện FID-014/J01
   
   Chuyển những gì đã được xác nhận thành class card, prompt và anchor có provenance. Những gì chưa được xác nhận vẫn phải hiển thị là unresolved.
6. Chạy N1/F07
   
   Đo M1 so với M2. Kết quả quyết định G5 có được đưa vào nhánh chính hay không.
7. Tạo gold LineVue độc lập
   
   Tạo reference set chuyên môn và bộ kiểm vận hành tách biệt; sau đó mới đánh giá model Hydro → LineVue và chọn nguồn nháp.
8. Đề xuất quyết định quản lý tài liệu
Tôi đề nghị không approve FID-007 v1.3 với ý nghĩa “đã hoàn tất chuẩn lớp cho model”.

Có thể phê duyệt riêng phần taxonomy contract nếu các P0 còn lại của v1.3 được giải quyết, nhưng phải ghi trạng thái rõ:
- FID-007: chuẩn tên lớp, ID, mức S1 và luật annotation.
- FID-014: khai báo lớp cho J01, phụ thuộc vào class definition có căn cứ; không được tự tạo định nghĩa chuyên gia.
- F07/G5: giả thuyết đang kiểm chứng, không phải kiến trúc bắt buộc.
- LineVue gold: chưa có expert gold cho tới khi có quy trình độc lập và phân xử đủ thẩm quyền.
Một nguyên tắc tôi muốn giữ xuyên suốt AutoLine:
Không dùng model để định nghĩa lớp; không dùng anchor để thay định nghĩa; không dùng nhãn của một người không chuyên để chứng minh chuẩn chuyên gia; không dùng kết quả trên Hydro để mặc định rằng đã chuyển được sang LineVue.

Đây là cách ít rủi ro nhất để xây một bộ lớp có thể dùng lâu dài cho model, thay vì chỉ làm cho một lần chạy GPT trả về bảy tên lớp đúng định dạng.

Bước tiếp theo hợp lý nhất: lập một tài liệu gap analysis cho 7 lớp × 21 cặp phân biệt × mức S1, ghi rõ từng nội dung đã có nguồn, cần chuyên gia xác nhận, cần pilot và chưa thể kết luận. Tài liệu đó sẽ là đầu vào chung cho việc sửa FID-007, FID-014 và F07, tránh ba tài liệu tự phát triển ba bộ định nghĩa khác nhau.