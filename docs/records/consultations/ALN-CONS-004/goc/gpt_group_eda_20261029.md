Đề xuất khảo sát tiếp theo: Hydro Group-Level EDA trước khi FID-001 split
Tôi đồng ý với hướng phân tích mới. Sau khi hiểu đúng cấu trúc anomaly_id, cần thay đổi đơn vị khảo sát Hydro từ frame-level sang anomaly-group-level.

Tôi đề xuất không vội chạy FID-001 hoặc EXP-001 ngay. Nên có một bước khảo sát trung gian, tạm đặt tên:
Đề xuất EXP mới
ALN-EXP-000A — Hydro Group-Level Structure & Redundancy Analysis

Mục tiêu: hiểu cấu trúc 193 anomaly groups, độ phức tạp nhãn, phân bố box, số frame/pass, sự khác biệt giữa các pass và mức dư thừa frame trước khi quyết định split hoặc frame thinning.

Không train model · Không thay đổi dữ liệu gốc · CPU trước

1. Trước hết, chốt lại cách hiểu dữ liệu
Từ ví dụ C3:083_00, cách hiểu đúng là:
- anomaly_id đại diện một damage site/anomaly group được chuyên gia theo dõi qua nhiều frame và nhiều lượt quét.
- Một group có thể có nhiều box, nhiều frame, nhiều pass và nhiều class.
- Một pass có thể ghi nhận hình thái hoặc mức độ nhìn thấy khác với pass khác.
Vì vậy, cần phân biệt bốn đơn vị:
Đơn vị	Ý nghĩa	Vai trò
Frame	Một ảnh tại một thời điểm	Đơn vị dữ liệu hình ảnh
Box	Một annotation vùng vết trong frame	Đơn vị định vị
Anomaly group	Một damage site được theo dõi xuyên frame/pass	Đơn vị nhóm độc lập chính
Group-class pair	Một group được gán một class	Đơn vị thống kê phân lớp

Với số liệu hiện có:
- 4.798 frames
- 3.864 boxes
- 193 anomaly groups
- 236 group-class pairs
- 7 classes
43 = 236 − 193 là số lượt gán class vượt quá một class đầu tiên trên mỗi group. Không được diễn giải rằng có đúng 43 groups đa nhãn; muốn biết số group đa nhãn thực tế phải thống kê trực tiếp.

Và một lưu ý quan trọng: 193 anomaly groups là đơn vị nhóm độc lập theo anomaly_id trong bộ dữ liệu hiện tại, chưa tự động chứng minh 193 group hoàn toàn độc lập về mặt vật lý hoặc điều kiện thu thập.

2. Phạm vi khảo sát đề xuất
Tôi đề xuất 7 khảo sát. Năm khảo sát S1–S5 là những mục bạn đã nêu; tôi bổ sung S6 và S7 vì chúng ảnh hưởng trực tiếp đến quyết định chia tập và chọn frame.
S1 — Group complexity: một group có bao nhiêu class?
Câu hỏi: Một damage site thường có một class hay nhiều class?

Cần xuất:
Chỉ số	Ý nghĩa
Groups có 1 class	Group đơn nhãn
Groups có 2 classes	Group hai nhãn
Groups có 3+ classes	Group đa nhãn phức tạp
Classes/group: mean, median, P90, max	Độ phức tạp phân lớp
Class co-occurrence matrix	Những class thường xuất hiện cùng nhau

Ví dụ cần có bảng:
Group	Classes	Số class
C3:083_00	spaced strand, welded strand	2
C2:040_00	Lấy trực tiếp từ dữ liệu	?

Đầu ra quan trọng nhất là class co-occurrence matrix. Nếu hai class thường cùng xuất hiện trên một group, không thể giả định chúng là hai loại mẫu độc lập.
S2 — Boxes per anomaly group
Câu hỏi: Một damage site thường cần bao nhiêu box để mô tả?

Thống kê:
- Min
- Median
- Mean
- P75
- P90
- Max
- Histogram boxes/group
- Boxes/group theo từng class
- Boxes/group theo từng cable
Đặc biệt cần phân biệt:
- Nhiều box vì một vết được annotation thành nhiều phần.
- Nhiều box vì nhiều class cùng xuất hiện.
- Nhiều box vì cùng một vết được đánh dấu trên nhiều frame/pass.
Nếu không tách được ba nguyên nhân này, tổng box sẽ không phản ánh đúng độ phức tạp của annotation.
S3 — Frames per pass
Câu hỏi: Mỗi anomaly group được ghi nhận bao nhiêu frame ở từng pass?

Với từng group, tạo một dòng:
Group	A01 frames	A02 frames	A03 frames	Total
C3:083_00	?	?	?	?
C2:040_00	?	?	?	?

Sau đó tính phân phối frame/pass:
- Min, median, P90, max.
- Tỷ lệ group có đủ 3 pass.
- Tỷ lệ group chỉ có 1 hoặc 2 pass.
- Số frame không có box nhưng thuộc khoảng theo dõi group, nếu dữ liệu thể hiện được.
- Class nào thường xuất hiện ở pass nào.
Đây là cơ sở để biết 1 frame/pass có đủ hay không.
S4 — Within-pass vs Cross-pass similarity
Câu hỏi: Frame trong cùng pass có thực sự lặp hơn frame giữa các pass không?

Tôi đề xuất đo hai loại so sánh riêng:
A. Within-pass

Ví dụ: A01 frame 77 ↔ frame 80 ↔ frame 83 ↔ frame 86







mdpi.com


Mục tiêu: đo mức thay đổi hình ảnh khi camera di chuyển qua cùng một damage site trong cùng pass.

B. Cross-pass

Ví dụ: A01 ↔ A02 ↔ A03 của cùng một anomaly group







mdpi.com


Mục tiêu: đo mức thay đổi góc nhìn, hình dạng, độ rõ và khả năng nhìn thấy vết giữa các lượt quét.

Nên dùng kết hợp:
- Perceptual similarity: pHash hoặc dHash.
- SSIM sau khi căn chỉnh vùng cáp.
- Feature similarity nếu có phương pháp phù hợp.
- So sánh box visibility, box size và vị trí tương đối trong vùng cáp.
Không dùng một ngưỡng similarity duy nhất để kết luận hai frame là duplicate. Một frame có thể giống về nền nhưng chứa thông tin vết khác nhau.
S5 — Independent groups per class
Đây là khảo sát quan trọng nhất để đánh giá độ mạnh thực sự của từng class.

Hiện số liệu 232 frames của một class (nếu xuất hiện trong thống kê cũ) không thể được dùng để kết luận class có 232 mẫu độc lập.

Cần xuất:
Class	Frames	Boxes	Unique groups	Group có class ở 1 pass	Group có class ở nhiều pass
spaced strand	—	—	—	—	—
deposit	—	—	—	—	—
broken strand	—	—	—	—	—
crushed	—	—	—	—	—
long scratch	—	—	—	—	—
welded strand	—	—	—	—	—
bent strand	—	—	—	—	—

Đơn vị Unique groups phải là số group có class đó, không phải số frame hoặc số box.

Cần thêm class count theo cable, vì tổng group toàn dataset có thể che giấu việc một class chỉ tập trung ở một cable.
S6 — Pass contribution and defect visibility
Tôi bổ sung mục này vì ví dụ C2:040_00 cho thấy ba pass không phải ba bản sao của nhau.

Câu hỏi: Mỗi pass đóng góp thông tin gì mà pass khác không có?

Với từng anomaly group, thống kê:
- Group có xuất hiện ở A01/A02/A03 không?
- Class nào được nhìn thấy ở từng pass?
- Box có xuất hiện ở cả ba pass không?
- Box size thay đổi bao nhiêu giữa các pass?
- Có pass nào nhìn thấy vết rõ, trong khi pass khác chỉ thấy một phần hoặc không thấy không?
- Có class nào chỉ được phát hiện ở một pass?
Đặc biệt cần tạo bảng dạng:
Group	Class	A01	A02	A03	Nhận xét
C2:040_00	Class X	Rõ	Một phần	Rất nhỏ	A01 có thông tin tốt hơn
C3:083_00	Class Y	Có	Có	Có	Đánh giá trực tiếp từ annotation

Điều này sẽ giúp xác định có thể giảm frame trong cùng pass hay không, nhưng không loại bỏ một pass có thông tin hình học khác biệt.
S7 — Split sensitivity và group independence
Đây là bước kiểm tra trước khi chốt FID-001.

Câu hỏi: Chia theo anomaly_id đã đủ chưa, hay cần thêm ràng buộc ở cấp cable/pass/session?

Tôi đề xuất khảo sát ba tầng:
1. Group-level split: toàn bộ frame, box và pass của một anomaly_id phải nằm cùng một tập.
2. Cable-level analysis: kiểm tra các group cùng cable có chung điều kiện hình ảnh hoặc đặc điểm thu thập quá giống nhau không.
3. Pass/session-level analysis: kiểm tra có phụ thuộc giữa các group do cùng lượt quay, cùng thiết lập camera hoặc cùng điều kiện thu thập không.
Không nhất thiết phải chia toàn bộ theo cable. Nếu chỉ có ba cable thì cable-level holdout có thể khiến tập kiểm quá nhỏ và mất cân bằng lớp. Nhưng cần báo cáo mức phụ thuộc này trước khi quyết định.

3. Khảo sát frame thinning: chưa nên quyết định 1 hay 2 frame/pass
Tôi đồng ý với ý tưởng giữ frame đại diện, nhưng chưa đồng ý chốt ngay con số 1–2.

Lý do: một frame đại diện tốt về hình ảnh chưa chắc đại diện tốt cho annotation. Ví dụ frame có hình ảnh rõ nhưng box của một class nhỏ lại không còn nhìn thấy.

Nên tạo ba phương án để so sánh:
F0 — Full frames
Baseline dữ liệu
Giữ toàn bộ frame có liên quan đến group. Không thinning.


F1 — 1 representative frame/pass

Chọn frame đại diện tốt nhất mỗi pass, có tiêu chí chọn rõ ràng: độ rõ, box visibility, kích thước vết và mức độ bao phủ thông tin.


F2 — 2 representative frames/pass

Chọn hai frame có thông tin bổ sung cho nhau, không đơn thuần chọn hai frame có similarity thấp nhất.


Cần đánh giá:
Tiêu chí	Câu hỏi
Group coverage	Có giữ được tất cả anomaly groups không?
Class coverage	Có làm mất class hiếm không?
Box coverage	Bao nhiêu box gốc còn được đại diện?
Pass coverage	Có giữ được thông tin khác biệt giữa các pass không?
Visual diversity	Hai frame được chọn có thực sự bổ sung thông tin không?
Data reduction	Giảm được bao nhiêu frame?

Quy tắc quan trọng: frame thinning là tạo một tập con phục vụ thí nghiệm, không xóa frame khỏi dữ liệu gốc. Phải giữ mapping từ frame đại diện về toàn bộ frame, box, group và pass ban đầu.
4. Kết quả cần có sau EXP-000A
Tôi muốn EXP-000A tạo ra ít nhất 8 sản phẩm:
Artifact	Nội dung
group_summary.csv	Một dòng cho mỗi anomaly group
group_class_matrix.csv	Group × class, hỗ trợ đa nhãn
group_complexity.json	Phân phối số class/group
boxes_per_group.json	Thống kê box/group và theo class
frames_per_pass.csv	Frame count từng group/pass
pass_visibility.csv	Mức hiện diện class/box theo từng pass
similarity_analysis.json	Within-pass và cross-pass similarity
thinning_candidates.csv	Frame đại diện F1/F2 và mapping về dữ liệu gốc

Ngoài ra nên có:
- Histogram classes/group.
- Histogram boxes/group.
- Histogram frames/pass.
- Biểu đồ similarity within-pass so với cross-pass.
- Bảng unique groups/class.
- Bảng so sánh F0/F1/F2 về group, class và box coverage.
Tất cả số liệu phải truy ngược được về dữ liệu gốc và có RUN_INFO.json, config, seed, version code. Không sửa nhãn hoặc dữ liệu gốc trong bước này.
5. Sau EXP-000A mới chốt FID-001 và EXP-001
Luồng thực hiện đề xuất
1. EXP-000 — EDA cấp dataset
   
   Đã hoàn thành: cấu trúc tổng thể, số frame, số group, số box, số lớp.
   DONE
2. EXP-000A — Group-Level EDA
   
   Phân tích cấu trúc group, đa nhãn, box, pass, similarity và redundancy.
   Đề xuất tiếp theo
3. FID-000 — Measurement Standard
   
   Chốt đơn vị thống kê, metric, cách tính theo group và quy tắc đánh giá.
4. FID-001 — Hydro Split
   
   Chia theo anomaly group; kiểm tra thêm sự phụ thuộc cable/pass/session.
5. EXP-001 — Frame Thinning Experiment
   
   So sánh F0/F1/F2, xác định số frame cần giữ và đánh giá ảnh hưởng đến chất lượng.

6. Các quyết định chưa được phép chốt
Sau khảo sát hiện tại, tôi sẽ giữ các quyết định sau ở trạng thái chưa chốt:
- Chưa chốt 1 frame/pass hay 2 frame/pass.
- Chưa chốt tỷ lệ frame thinning.
- Chưa chốt tỷ lệ train/validation/test cho Hydro.
- Chưa kết luận 193 group đủ mạnh để train một model 7 class.
- Chưa gộp nhiều group thành một mẫu chỉ vì similarity cao.
- Chưa loại bỏ pass A02/A03 vì hình ảnh trông giống A01.
- Chưa coi 236 group-class pairs là 236 mẫu độc lập.
Khuyến nghị cuối cùng: làm EXP-000A trước. Đây là bước có giá trị cao vì nó giải quyết ba câu hỏi cốt lõi cùng lúc: một anomaly group thực sự chứa bao nhiêu thông tin, thông tin đó được phân bố ra sao giữa các pass, và phần nào của dataset thực sự dư thừa.

Nếu kết quả cho thấy trong cùng pass có nhiều frame lặp nhưng giữa các pass có thông tin bổ sung, phương án hợp lý có thể là giảm frame trong từng pass nhưng giữ các pass khác nhau của cùng anomaly group. Tuy nhiên, chỉ nên đưa ra kết luận đó sau khi có S1–S7, không dựa trên quan sát một vài ảnh.

Tôi có thể viết tiếp README/experiment specification ALN-EXP-000A theo cấu trúc của EXP-000, gồm mục tiêu, câu hỏi, phương pháp, tiêu chí ĐẠT/INCONCLUSIVE, artifacts và điều kiện chuyển sang FID-001.