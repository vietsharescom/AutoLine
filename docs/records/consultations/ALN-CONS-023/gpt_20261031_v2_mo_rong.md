Tôi sẽ ghép phần tư vấn mở rộng vào chính ALN-CONS-023, không viết thành một tư vấn rời. Tôi cũng cần đính chính một điểm quan trọng trong bản trước: lưu đồ hiện tại không phải chỉ có VLM tìm một lớp defect rồi bỏ qua việc gọi tên. Theo tài liệu gốc, Stage 0 đang có RF-DETR trên ô dải cáp → gợi ý tên từ ảnh mẫu → SAM 3 tạo mask → OBB → người sửa trong CVAT. Vì vậy, tư vấn đúng phải đánh giá từng mắt xích đang có, xác định phần nào giữ, phần nào phải đổi cách sử dụng, và phần nào cần thí nghiệm trước khi loại bỏ.

Một điểm nữa: hồ sơ ALN-CONS-023 ghi rõ yêu cầu là khách mới chỉ khai báo lớp bằng Type/Prompt/Anchor, nhưng kết quả R1–R13 cho thấy không thể đồng nhất “khai báo được lớp” với “model đã học được cách nhận diện lớp”. Tôi sẽ giữ nguyên yêu cầu sản phẩm, nhưng phân định rõ mức tự động hóa có thể cam kết ở zero-shot, few-shot và sau Stage 2; không dùng kết quả Hydro để suy rộng sang LineVue.

Dưới đây là bản ALN-CONS-023 đã ghép và mở rộng, thay thế bản tư vấn ngắn trước đó. Tôi đã đưa các kết quả R1–R13, lưu đồ 9 bước, giới hạn GPU 6 GB, các ràng buộc dữ liệu Gold và câu hỏi Q1–Q7 vào cùng một tài liệu. Quan trọng nhất, tôi không coi các thử nghiệm cũ là bằng chứng rằng phương pháp đã hoạt động tốt; tôi dùng chúng để xác định giả thuyết, giới hạn và thí nghiệm cần làm tiếp.
ALN-CONS-023 — TƯ VẤN KỸ THUẬT PHƯƠNG ÁN 1
Khai báo lớp bằng Type + Class Card + Prompt + Anchor để Zero-shot / Few-shot tìm và gọi đúng loại lỗi cáp
Vai trò: Tư vấn kiến trúc Computer Vision và quy trình gán nhãn AutoLine
Phạm vi chính: Phương án 1 — giữ lưu đồ hiện nay, đánh giá và hoàn thiện từng bước
Phạm vi bổ sung: Các hướng thử nghiệm song song chỉ để đối chứng, không tự ý thay thế kiến trúc chính
Đối tượng quyết định: Andy / chủ dự án
Tài liệu liên quan: ALN-CONS-023, FID-000, FID-001, FID-003, FID-005, FID-006, FID-007 và FID-014.

PHẦN I — KẾT LUẬN VÀ QUYẾT ĐỊNH KIẾN TRÚC
1. Kết luận điều hành
1.1. Vấn đề thực sự của đề bài
Đề bài của khách không đơn thuần là yêu cầu tạo một công cụ vẽ box.

Yêu cầu thực sự là:
Với một khách hàng mới, khi chưa có dữ liệu huấn luyện riêng hoặc chỉ có rất ít dữ liệu có nhãn, người dùng khai báo loại lỗi bằng Type, Prompt và Anchor; hệ thống phải tìm được vùng lỗi trên ảnh và gợi ý đúng loại lỗi để tạo bản nháp cho người xác nhận.

Đây là một bài toán kết hợp nhiều năng lực:
1. Hiểu loại lỗi được khai báo.
2. Nhận biết dấu hiệu hình ảnh của loại lỗi.
3. Xác định vị trí lỗi trên ảnh.
4. Không bỏ sót lỗi nhỏ.
5. Không nhầm nền, kết cấu cáp hoặc chi tiết cơ khí thành lỗi.
6. Phân biệt những lớp có hình ảnh gần giống nhau.
7. Đưa ra box hoặc mask đủ chính xác để người dùng sửa.
8. Biết từ chối kết luận khi ảnh không đủ bằng chứng.
Đặc biệt, hệ thống phải giải quyết đồng thời hai bài toán:
- Localization: lỗi nằm ở đâu?
- Classification: vùng đó thuộc loại lỗi nào?
Đây là hai bài toán khác nhau. Một model có thể tìm được vùng bất thường nhưng không biết đó là broken strand, bent strand hay spaced strand. Ngược lại, một bộ phân loại có thể gọi tên tốt trên một box do chuyên gia vẽ, nhưng không thể tự tìm ra box trên ảnh gốc.

Vì vậy, không được lấy kết quả của một trong hai bài toán để tuyên bố rằng hệ thống đã giải quyết toàn bộ yêu cầu.
1.2. Kết luận chính
<badge color="success">Đề xuất giữ Phương án 1</badge>

Tôi đề nghị giữ Phương án 1 theo lưu đồ hiện nay, nhưng phải xác định lại chính xác trách nhiệm của từng thành phần.
Thành phần	Vai trò cần giữ
Type	Khóa danh sách lớp hợp lệ, có phiên bản
Class Card	Chuẩn hóa định nghĩa và dấu hiệu nhận biết của từng lớp
Prompt	Hướng dẫn tìm kiếm vùng lỗi, quy định phạm vi và hành vi không được đoán
Anchor	Ví dụ hình ảnh đại diện cho lớp, dùng cho tham chiếu và thử nghiệm nhận dạng
RF-DETR hiện có	Nguồn đề xuất box theo các lớp mà model đã được train
VLM	Hỗ trợ hiểu ảnh, tìm ứng viên hoặc xử lý trường hợp chưa được model chuyên biệt giải quyết
SAM 3	Tạo mask từ concept prompt hoặc box/point/exemplar phù hợp
OBB	Chuẩn hóa hình học vùng lỗi theo quy tắc của dự án
CVAT + người	Xác nhận box, lớp, mức độ và trạng thái không chắc chắn
Stage 2	Học từ nhãn đã được người xác nhận để tạo detector riêng cho kháchĐiểm thay đổi quan trọng nhất:

Không yêu cầu VLM phải tự giải quyết hoàn chỉnh cả tìm lỗi và gọi đúng 7 lớp ngay từ lần đầu. Nhưng cũng không loại bỏ vai trò của Anchor và bước gợi ý tên trong lưu đồ hiện nay.

Thay vào đó, phải dùng chúng đúng vai trò:
- Anchor là nguồn tham chiếu hình ảnh.
- Prompt là cách yêu cầu model tìm kiếm.
- Class Card là chuẩn diễn giải.
- Model gợi ý tên là một bộ xếp hạng ứng viên, không phải người phán quyết cuối cùng.
- Người xác nhận là nguồn nhãn có thẩm quyền trong Stage 1.
1.3. Mức cam kết có thể đưa ra
Mức	Khả năng hợp lý	Điều chưa được phép cam kết
Zero-shot	Tạo ứng viên vùng lỗi và gợi ý lớp để người xem xét	Tự động phát hiện và phân loại chính xác mọi lỗi trên khách mới
Few-shot	Dùng vài ví dụ để hỗ trợ retrieval, xếp hạng hoặc thích nghi	5 ảnh có nhãn đủ để học chắc chắn 7 lớp
Human-in-the-loop	Tạo bản nháp, người sửa và xác nhận	Không cần người kiểm tra
Stage 2	Train detector riêng trên dữ liệu đã duyệt	Tự động đạt chất lượng nếu chưa đủ dữ liệu độc lập
Model đã nghiệm thu	Tạo bản nháp đa lớp với chất lượng được đo trên tập độc lập	Tổng quát sang mọi khách hàng hoặc mọi điều kiện ảnhTôi không đề nghị hạ thấp yêu cầu sản phẩm. Tôi đề nghị phân chia yêu cầu thành các cấp năng lực có thể kiểm chứng, để dự án không tuyên bố quá mức so với bằng chứng.

2. Đọc lại lưu đồ hiện nay
Tài liệu gốc mô tả lưu đồ hiện nay gồm 9 bước:
1. Define class.
2. Dựng Gold bằng người, vẽ mù.
3. Stage 0 tạo nháp: RF-DETR trên ô dải cáp → gợi ý tên từ ảnh mẫu → SAM 3 tạo mask → OBB.
4. Người sửa trong CVAT.
5. Stage 1 chọn lô ảnh, phân tầng theo video và có ảnh canary vẽ mù.
6. Stage 2 train RF-DETR trên nhãn đã duyệt.
7. Tạo sổ ứng viên model.
8. Giữ hoặc bỏ model trên bộ kiểm khóa.
9. Rollback, giám sát và luật dừng.
Tôi đánh giá cấu trúc tổng thể này đúng hướng. Không cần thiết kế lại toàn bộ.

Tuy nhiên, cần phân biệt ba luồng khác nhau trong Stage 0:
- Luồng tìm vùng.
- Luồng gợi ý lớp.
- Luồng tạo hình học mask/OBB.
Không được để kết quả của một luồng tự động trở thành bằng chứng xác nhận cho luồng khác.

Ví dụ:
- RF-DETR tạo được box không có nghĩa box đó là một lỗi thật.
- SAM 3 tạo được mask không có nghĩa mask bao đúng defect.
- Anchor trả về broken strand không có nghĩa vùng đó chắc chắn là broken strand.
- Confidence cao của một model không tự động chứng minh nhãn đúng.
2.1. Lưu đồ nên được diễn giải lại
Bước 1 — Define class

Type → Class Card → Prompt → Anchor Set → khóa phiên bản.

Bước 2 — Gold độc lập

Người gán nhãn tạo Gold theo taxonomy và annotation policy đã khóa. Không cho người gán nhãn nhìn bản nháp của model.

Bước 3 — Stage 0 tìm ứng viên

Các nguồn ứng viên được ghi rõ:
- RF-DETR đã train.
- Prompt-based VLM.
- Anchor-based retrieval hoặc promptable segmentation nếu được bật trong thí nghiệm.
Mỗi nguồn có ID riêng để biết box đến từ đâu.

Bước 4 — Gợi ý loại lỗi

Class Card và Anchor hỗ trợ gợi ý top-k lớp. Đây là nhãn đề xuất, không phải nhãn đã xác nhận.

Bước 5 — SAM 3 tạo mask

SAM 3 nhận box, point, exemplar hoặc concept prompt theo cấu hình đã khóa. Không được giả định mọi kiểu đầu vào đều tương đương nhau.

Bước 6 — OBB và kiểm tra hình học

Kiểm tra mask, box, tọa độ và vùng cáp. Box sai không được giữ chỉ vì mask có hình đẹp.

Bước 7 — Good enough?

Đánh giá trên Gold độc lập, với chỉ số riêng cho localization, classification và end-to-end.

Bước 8 — CVAT / Stage 1

Người sửa box, xác nhận lớp, mức độ và uncertainty.

Bước 9 — Stage 2

Train RF-DETR đa lớp, so sánh ứng viên theo cùng dữ liệu và thước đo; chỉ promote khi vượt qua cổng đã định trước.

PHẦN II — PHÂN TÍCH BẰNG CHỨNG R1–R13
3. Đánh giá từng thử nghiệm
Tất cả các số dưới đây là số được ghi trong hồ sơ ALN-CONS-023, chưa được chạy lại hoặc kiểm chứng độc lập trong lần tư vấn này.

Đây là bằng chứng V0 theo báo cáo nội bộ. Không được trình bày như benchmark công bố hoặc kết quả đã tái lập.
3.1. Nhóm thử nghiệm zero-shot tìm vùng
Mã	Thử nghiệm	Kết quả báo cáo	Nhận định
R1	GPT-6 Astra, 1 prompt, 1 lớp defect, Hydro 579 frames	F1 72,1%; P 84%; R 63%; AUROC ảnh 0,92	Có tín hiệu tốt trên Hydro, nhưng chỉ là tìm defect tổng quát
R2	Qwen3-VL 2B zero-shot trên Hydro	F1 30,6%	Không đủ tốt so với GPT trong cấu hình đã thử
R3	Qwen 2B/4B trên LineVue	Point 2B P 0,67/R 0,61; báo nhầm 33% ảnh tốt; box báo lỗi trên 99% ảnh tốt	Vấn đề false positive nghiêm trọng
R5	GPT-6.1 Sol trên LineVue Gold 50 ảnh/188 vết	Crop ×2 F1 0,44; P 0,77/R 0,31; nguyên khung F1 0,26	Cắt ảnh cải thiện nhưng recall còn thấp
R7	GPT trên LineVue	Khoảng 2 box/ảnh; chia 4 đoạn tăng recall 0,24→0,38 nhưng FP ×4	Model không tìm đủ mọi lỗi; tăng vùng tìm kiếm gây nhiều FPKết luận: GPT Astra có thể tạo kết quả tốt trên Hydro nhưng không được suy rộng sang LineVue. GPT Sol có cải thiện khi crop nhưng vẫn bỏ sót nhiều vết. Qwen local có lợi thế riêng tư và chi phí, nhưng kết quả hiện tại chưa đạt yêu cầu làm nguồn nháp đáng tin cậy trên LineVue.

Không nên chỉ dựa vào câu lệnh “list every defect” để giải quyết giới hạn số box. R7 cho thấy việc yêu cầu nhiều hơn hoặc chia ảnh nhỏ hơn có thể tăng recall nhưng đồng thời làm FP tăng mạnh.
3.2. Nhóm thử nghiệm gọi tên lớp
Mã	Thử nghiệm	Kết quả báo cáo	Nhận định
R4	Qwen tự đặt tên lỗi theo prompt khách	Youden 0,05–0,12, thấp hơn prompt chung 0,27	Tên lớp tự do không giúp phân biệt tốt
R6	GPT hỏi riêng từng lớp, có/không có định nghĩa chữ	Box F1 từ 0,69 xuống 0,20; trả box cho cả lớp vắng trong 50% lượt hỏi lớp vắng	Cách hỏi từng lớp có false positive nghiêm trọng
R9	DINOv2 + kNN/logistic, box chuyên gia Hydro	Top-1 0,53 với 5 ảnh/lớp; 0,70 với mọi ảnh; top-3 0,82–0,90	Anchor có tín hiệu khi vùng đã đúng
R10	Anchor trên box nháp LineVue	Top-1 0,427; top-3 0,83, thấp hơn baseline gợi ý 3 lớp phổ biến 0,97	Chưa chứng minh anchor giúp gọi tên trên LineVueHai điểm cần đặc biệt lưu ý:

Thứ nhất, R9 không phải end-to-end. Vùng đầu vào đã được chuyên gia vẽ đúng. Kết quả chỉ cho biết bộ phân loại có thể gọi tên trên crop đã xác định, không cho biết nó tìm được defect từ ảnh gốc.

Thứ hai, R10 cho thấy top-3 có thể gây ảo giác về chất lượng. Top-3 0,83 nghe có vẻ tốt, nhưng nếu baseline luôn gợi ý ba lớp phổ biến nhất đạt 0,97 thì phương pháp anchor chưa chứng minh được giá trị bổ sung.

Không được chỉ báo cáo top-3 mà bỏ qua baseline.
3.3. Nhóm few-shot
R8:
- Qwen few-shot với 1 ví dụ dương và 1 ví dụ âm trong prompt.
- LineVue 404 vùng đề xuất.
- AUROC từ 0,682 xuống 0,670.
- Chênh lệch −0,013, KTC chứa 0.
Kết quả này chưa chứng minh few-shot có lợi. Nó cũng chưa chứng minh mọi cách few-shot đều vô ích, vì mới thử một cách đưa ví dụ vào prompt.

Cần phân biệt:
- Few-shot bằng ví dụ trong văn bản.
- Few-shot bằng ảnh exemplar.
- Few-shot bằng embedding retrieval.
- Few-shot bằng hiệu chỉnh classifier.
- Few-shot bằng fine-tuning nhẹ.
Đây là các phương pháp khác nhau, không nên gộp thành một khái niệm duy nhất.
3.4. Nhóm anomaly detection
R11:
- DINOv2 toàn ảnh AUROC 0,845.
- PatchCore 0,78.
- AnomalyCLIP 0,76.
- Qwen + kNN 0,61.
Nhưng R11 chỉ đánh giá bất thường ở cấp ảnh, không chứng minh khả năng tìm đúng vị trí defect và gọi đúng 7 lớp.

Đây là hướng có thể nghiên cứu để tìm ứng viên vùng, nhưng chưa thể đưa thẳng vào pipeline chính.
3.5. Nhóm detector có nhãn
R12:
- RF-DETR trên 85 ảnh LineVue.
- R@10 0,52, Precision 0,60 theo cách đo được ghi trong hồ sơ.
- 45 → 85 ảnh làm Recall tăng 0,08 → 0,52.
- Tuy nhiên nhãn cũ có mold, và tập đánh giá có rò video: 9/13 video xuất hiện trong train.
R13:
- RF-DETR train trên Hydro 7 lớp.
- Box F1 có lớp 0,64–0,66.
- Theo lớp: welded 0,89; spaced 0,83; broken 0,75; deposit 0,62; crushed 0,55; long scratch 0,18; bent 0,00.
R12 và R13 cho thấy detector được huấn luyện có tiềm năng, nhưng không chứng minh khả năng chuyển miền tự động.

Cảnh báo về R12: Trong các hồ sơ LineVue trước đây, số R@10 0,52 cũng từng được mô tả là kết quả một lớp generic defect, trên dữ liệu nhãn cũ v1.5. Có sự khác biệt về mô tả tập VALID và cách tính giữa các bản ghi. Trước khi đưa số 0,52 vào báo cáo chính thức, phải truy lại experiment manifest, model checkpoint, danh sách ảnh, nhãn, split và metric implementation. Không được coi nó là kết quả đa lớp theo taxonomy Hydro.
3.6. Tổng hợp bằng chứng
Nhận định	Mức tin cậy	Căn cứ
VLM có thể tìm defect tổng quát trên ảnh tương đối thuận lợi	Cao trong phạm vi R1	R1
Kết quả đó không tự chuyển sang LineVue	Cao trong phạm vi thử nghiệm đã báo cáo	R3, R5, R7
Hỏi từng lớp bằng prompt có nguy cơ false positive	Cao trong phạm vi R6	R6
Class card bằng chữ chưa chứng minh cải thiện phân loại	Vừa	R6, mẫu thử nhỏ
Few-shot văn bản đã thử chưa tạo cải thiện	Vừa	R8
Anchor có thể hỗ trợ phân loại vùng đã biết	Vừa	R9
Anchor đã giúp phân loại trên LineVue	Chưa có bằng chứng	R10
Nhãn người và detector train là hướng có tín hiệu tốt	Vừa đến cao	R12, R13, có hạn chế rò dữ liệu
PHẦN III — TRẢ LỜI CÁC CÂU HỎI CHÍNH
4. Q1 — Zero-shot Prompt + Anchor có khả thi không?
Quan điểm
Có thể khả thi như một cơ chế khởi tạo và tạo bản nháp; chưa có bằng chứng để cam kết tự động tìm và phân loại đúng 7 lớp trên LineVue chỉ bằng prompt + anchor.

Không nên trả lời khách theo kiểu “không thể zero-shot”. Cũng không nên hứa “chỉ cần vài ảnh mẫu là hệ thống hiểu hết”.

Câu trả lời kỹ thuật đúng là: khả năng phụ thuộc vào loại model, nhiệm vụ được giao, độ phân biệt hình ảnh của lớp và miền ảnh khách hàng.
Vì sao?
Có bốn giới hạn chính.

1. Lỗi nhỏ và chi tiết cục bộ

Nhiều vết trên LineVue có bề rộng rất nhỏ so với ảnh 1920 px. VLM nhìn ảnh toàn khung có thể không giữ đủ chi tiết để nhận diện. R5 cho thấy crop ×2 cải thiện so với nguyên khung nhưng recall vẫn thấp.

2. Các lớp có dấu hiệu hình ảnh gần nhau

Broken strand, bent strand, spaced strand và welded strand có thể cùng xuất hiện trên một vùng cáp. Model cần phân biệt cấu trúc vật lý, không chỉ nhận ra “ảnh trông khác thường”.

3. Prompt không tạo ra kiến thức hình ảnh mới

Prompt giúp model biết cần tìm gì, nhưng không đảm bảo model có biểu diễn hình ảnh phù hợp để phân biệt defect hiếm hoặc đặc thù ngành.

4. Anchor không tự động giải quyết domain shift

Một anchor Hydro có nền xanh, cáp ngang và ánh sáng phòng thí nghiệm có thể khác xa một vùng lỗi trên LineVue ngoài trời. Khi embedding thay đổi theo nền, góc, độ nét hoặc kích thước, kNN có thể chọn sai lớp.
Phân biệt các cấp zero-shot/few-shot
Cấu hình	Có thể làm gì	Chưa đủ căn cứ cho điều gì
Prompt chữ	Hướng dẫn tìm kiếm và loại trừ vùng	Phân biệt chắc chắn 7 lớp
Prompt + Class Card	Chuẩn hóa định nghĩa và cách gọi	Bảo đảm model hiểu chính xác định nghĩa chuyên gia
Prompt + Anchor ảnh	Đưa ví dụ trực quan cho model	Tự động tìm mọi vết và gọi đúng tên
Anchor + embedding	Xếp hạng vùng theo độ tương đồng hình ảnh	Phân loại đáng tin cậy khi domain shift
Few-shot có nhãn	Hiệu chỉnh hoặc huấn luyện bộ phân loại	Bảo đảm đủ dữ liệu cho mọi lớpKết luận Q1: Giữ yêu cầu zero-shot/few-shot trong thiết kế sản phẩm, nhưng cổng “Good enough?” phải quyết định dựa trên kết quả đo. Khi không đạt, hệ thống chuyển đúng nhánh người làm từ đầu hoặc người sửa bản nháp.

Độ tin cậy: Cao đối với giới hạn được phản ánh trong R1–R10; vừa đối với dự báo hiệu quả của phương pháp chưa thử.

5. Q2 — Phương án 1 hiện nay đúng hay sai? Có nên bỏ VLM gọi tên?
Quan điểm
Phương án 1 đúng về cấu trúc, nhưng chưa đủ chặt ở bước gợi ý tên và sử dụng Anchor.

Tôi không đề nghị xóa bước gợi ý tên khỏi hệ thống. Tôi đề nghị hạ trạng thái của nó từ “model quyết định loại lỗi” thành “model xếp hạng ứng viên lớp”.

Đây là thay đổi nhỏ về kiến trúc nhưng rất quan trọng về độ tin cậy.
5.1. Những gì nên giữ
- Type 7 lớp cố định theo taxonomy đã phê duyệt.
- Class Card có bản cho người và bản cho model.
- Prompt được khóa phiên bản.
- Anchor có provenance và được phân tách theo fold.
- RF-DETR tiếp tục là nguồn box nếu đã có model phù hợp.
- SAM 3 tiếp tục là bước tạo mask nếu qua kiểm tra chất lượng và điều kiện license.
- CVAT vẫn là nơi người xác nhận.
- Stage 2 tiếp tục train model riêng cho khách.
- Gold độc lập vẫn là cổng đánh giá.
5.2. Những gì phải sửa
A. Không để VLM hỏi từng lớp độc lập rồi cộng box.

R6 cho thấy đây là cách dễ tạo false positive. Nếu cần phân lớp, hãy dùng một bộ phân loại chọn trong danh sách 7 lớp cố định và có khả năng trả về uncertain.

B. Không để tên lớp từ anchor trở thành ground truth.

Tên lớp do anchor gợi ý phải có trường suggested_class, không được ghi trực tiếp thành approved_class.

C. Không để SAM 3 chịu trách nhiệm phân loại.

SAM 3 có thể nhận text hoặc visual exemplar để tìm đối tượng phù hợp và tạo mask. Nhưng dự án vẫn phải đánh giá liệu concept prompt có phân biệt được những loại defect cáp nhỏ hay không. Khả năng promptable segmentation nói chung không phải bằng chứng rằng model hiểu đúng taxonomy Hydro.

D. Không bỏ qua nguồn tạo box.

Mỗi box phải ghi proposal_source hoặc trường tương đương:
- rfdetr
- vlm
- sam3_text
- sam3_exemplar
- anomaly_candidate
- human
Điều này giúp biết nguồn nào thực sự tạo ra giá trị.
5.3. Bản sửa đề xuất cho Stage 0
Thành phần	Trạng thái
RF-DETR box proposal	Giữ
VLM defect proposal	Giữ như một nguồn thử nghiệm / bổ sung
Anchor-based class ranking	Giữ, nhưng không tự duyệt
SAM 3 mask	Giữ nếu box/point/exemplar đầu vào hợp lệ
OBB	Giữ
Human confirmation	Bắt buộc cho dữ liệu nhãn chính thứcKết luận Q2: Không phá lưu đồ hiện nay. Sửa hợp đồng đầu vào/đầu ra của các module và thêm đánh giá riêng cho từng nguồn proposal.

Độ tin cậy: Cao về sự cần thiết tách đề xuất và xác nhận; vừa về lợi ích thực tế của từng module cho đến khi có thí nghiệm.

6. Q3 — Anchor nên đặt ở đâu? Bao nhiêu ảnh mỗi lớp?
Quan điểm
Anchor nên được dùng ở ba vị trí theo thứ tự ưu tiên:
1. Tham chiếu và phân loại vùng đã có box.
2. Exemplar prompt cho SAM 3 để thử khả năng tìm vùng tương tự.
3. Bộ tham chiếu retrieval cho detector hoặc bộ phân loại embedding.
Không nên mặc định đưa toàn bộ ảnh anchor vào prompt GPT/Qwen.
6.1. Anchor cho VLM
Có thể thử, nhưng không đặt làm đường chính.

R8 cho thấy ví dụ dương/âm trong prompt chưa giúp Qwen trên LineVue. Điều này không loại trừ mọi cách dùng anchor, nhưng không có cơ sở để tin rằng thêm nhiều ảnh mẫu sẽ tự động giải quyết.
6.2. Anchor cho SAM 3
Đây là hướng phù hợp với yêu cầu “prompt + anchor” nhất để thử nghiệm.

SAM 3 được công bố là có thể nhận text concept và image exemplar prompts để tìm các đối tượng phù hợp, trả về box/mask. Vì vậy, dự án có thể thử:
- Một anchor cho một loại defect.
- Một exemplar box quanh vùng lỗi.
- Yêu cầu tìm các vùng tương tự trên ảnh khác.
- Đo xem model có tìm đúng các vết cùng loại hay chỉ tìm vùng có kết cấu gần giống.
Tuy nhiên, defect cáp không phải đối tượng phổ thông. Một exemplar có thể khiến model tìm những vùng có texture giống nhau nhưng khác bản chất lỗi. Cần hard negative và ảnh sạch để kiểm tra. Tài liệu Meta SAM 3 · Paper SAM 3
6.3. Anchor cho DINOv2 + kNN
Đây là hướng có kết quả nội bộ để tiếp tục kiểm tra.

R9 đã có tín hiệu trên Hydro, nhưng R10 chưa chứng minh hiệu quả trên LineVue. Do đó:
- Dùng crop quanh box đã xác định.
- Trích embedding.
- So sánh với anchor theo lớp.
- Trả top-3 và khoảng cách giữa lớp tốt nhất với lớp thứ hai.
- Nếu khoảng cách không đủ tách biệt, trả uncertain.
DINOv2 được thiết kế để tạo đặc trưng hình ảnh có thể dùng trực tiếp với classifier đơn giản, nhưng chất lượng embedding trên defect cáp LineVue vẫn phải được đo. DINOv2 official repository
6.4. Bao nhiêu anchor?
Đề xuất bắt đầu:
- 3–5 anchor/lớp cho bộ thử nghiệm đầu.
- 5–10 anchor/lớp cho bộ tham chiếu mở rộng nếu có đủ vết độc lập.
Đây là đề xuất V3, không phải ngưỡng khoa học đã được chứng minh.

Không nên chọn 10 ảnh liền nhau từ cùng một vết. Anchor phải ưu tiên đa dạng:
- Khác nhóm/vết.
- Khác video hoặc pass.
- Khác góc chụp.
- Khác điều kiện sáng.
- Có trường hợp điển hình và trường hợp dễ nhầm.
- Có negative gần giống nhưng không thuộc lớp.
Với Hydro, anchor phải lấy từ phía train của fold tương ứng. Không được lấy anchor từ fold đang chấm. Với LineVue Gold, tuyệt đối không lấy Gold làm anchor.
6.5. Cấu trúc Anchor Set
Mỗi anchor nên lưu:
Trường	Ý nghĩa
anchor_id	ID duy nhất
class_id	Lớp chuẩn
source_image_id	Ảnh nguồn
source_group_id	Nhóm/vết độc lập
source_video	Video nguồn
box	Vùng tham chiếu
crop_transform	Cách crop
source_sha256	Hash file nguồn
anchor_sha256	Hash artifact anchor
taxonomy_version	Phiên bản taxonomy
annotation_policy_version	Quy tắc gán nhãn
fold	Fold được phép sử dụng
permitted_use	Human reference / model anchor / training / internal documentation
quality_status	ADEQUATE / LIMITED / INSUFFICIENTKhông dùng anchor có nhãn chưa được xác nhận.

Kết luận Q3: Anchor có ích nhất khi được coi là dữ liệu tham chiếu có kiểm soát, không phải một câu thần chú giúp model học ngay. Thử SAM 3 exemplar và DINOv2 retrieval trước khi đưa vào pipeline chính.

Độ tin cậy: Vừa đối với hướng kỹ thuật; thấp đối với số anchor tối ưu.

7. Q4 — Tối đa ba hướng thử nghiệm bổ sung trên GPU 6 GB
Các hướng dưới đây không thay thế Phương án 1. Chúng là những thí nghiệm nhỏ để xác định nơi Anchor và Prompt tạo được giá trị thực.
Hướng A — SAM 3 exemplar-based search
Mục tiêu: Dùng ảnh mẫu và box exemplar để tìm các vùng tương tự trên ảnh khách.

Luồng:
1. Chọn anchor đã được xác nhận.
2. Đưa exemplar vào SAM 3.
3. Chạy trên ảnh LineVue.
4. Thu box và mask.
5. So sánh với Gold.
Ưu điểm:
- Phù hợp trực tiếp với ý tưởng “prompt + anchor”.
- Có thể vừa tìm vùng vừa tạo mask.
- Không cần VLM tự sinh tọa độ bằng văn bản.
Rủi ro:
- Exemplar có thể kéo theo vùng có texture tương tự nhưng không phải defect.
- Những lớp hiếm hoặc dấu hiệu quá nhỏ có thể không nhận diện tốt.
- SAM 3 có thể tốn VRAM; phải đo batch size, độ phân giải, thời gian và mức dùng bộ nhớ trên RTX 2060 6 GB.
Điều kiện: chỉ giữ nếu có cải thiện thực sự trên Gold và không tăng FP quá mức.
Hướng B — DINOv2 patch/region retrieval + kNN
Mục tiêu: Dùng embedding để xếp hạng vùng đề xuất theo Anchor.

Luồng:
1. Tạo crop các vùng ứng viên.
2. Trích embedding từ DINOv2.
3. Tính similarity với anchor từng lớp.
4. Trả top-3 và khoảng cách.
5. Đưa vùng không chắc chắn cho người.
Ưu điểm:
- Nhẹ hơn việc gọi một VLM lớn cho từng box.
- Có thể chạy local.
- Dễ kiểm tra ảnh nào gần anchor nào.
- Có kết quả nội bộ R9/R10 để đối chiếu.
Rủi ro:
- DINOv2 có thể phản ánh nền và kết cấu tổng thể, không chỉ đặc điểm defect.
- Crop quá nhỏ có thể mất ngữ cảnh.
- Crop quá lớn có thể làm embedding bị nền chi phối.
- Top-1 cao không có nghĩa classifier đủ tốt nếu baseline lớp phổ biến cũng cao.
Điều kiện: so với baseline luôn đoán lớp phổ biến nhất, đồng thời đo theo từng lớp.
Hướng C — Anomaly proposal + classifier theo Anchor
Mục tiêu: Tìm vùng khác thường trước, sau đó mới gọi tên bằng Anchor.

Luồng:
1. Xác định vùng cáp.
2. Dùng anomaly localization để đề xuất patch bất thường.
3. Xếp hạng patch theo Anchor.
4. Đưa top-k cho người xác nhận.
Ưu điểm:
- Không buộc anomaly model phải biết 7 lớp ngay từ đầu.
- Có thể tìm ra vùng chưa được mô tả tốt bằng prompt.
- Tách việc tìm bất thường khỏi việc gọi tên.
Rủi ro:
- Kết cấu cáp bình thường cũng rất phức tạp.
- Vùng sáng, bóng, phản xạ hoặc nền có thể bị coi là bất thường.
- R11 chỉ đo AUROC cấp ảnh, chưa chứng minh localization.
- Có thể tạo nhiều ứng viên cần người lọc.
Điều kiện: phải đánh giá pixel/box localization, không dùng AUROC ảnh làm bằng chứng tìm đúng vết.
Thứ tự ưu tiên
Ưu tiên	Hướng	Lý do
1	DINOv2 retrieval	Có kết quả R9/R10, dễ cô lập bài toán gọi tên
2	SAM 3 exemplar	Khớp yêu cầu prompt + anchor, thử được tìm và mask
3	Anomaly localization	Bổ sung nguồn tìm ứng viên, nhưng cần chứng minh localizationKhông triển khai cả ba cùng lúc. Mỗi lần chỉ thay một thành phần để biết yếu tố nào tạo ra cải thiện.

8. Q5 — Class Card nên viết như thế nào?
Quan điểm
Class Card cần hai bản:
1. Bản đầy đủ cho người và làm chuẩn taxonomy.
2. Bản ngắn cho model.
Không đưa toàn bộ tài liệu chuyên gia vào prompt mỗi lần chạy.
8.1. Bản đầy đủ
Bao gồm:
- Tên lớp.
- Định nghĩa.
- Dấu hiệu quan sát được.
- Các mức độ.
- Lớp dễ nhầm.
- Ví dụ dương.
- Ví dụ âm.
- Quy tắc uncertainty.
- Nguồn chuyên gia.
- Phiên bản taxonomy và annotation policy.
8.2. Bản dành cho model
Mỗi lớp nên có:
- Tên lớp.
- Một câu định nghĩa.
- 2–4 dấu hiệu hình ảnh quan sát được.
- Một câu phân biệt với lớp gần nhất.
- Một câu không được suy diễn.
Ví dụ cấu trúc:

Broken strand
- Definition: A visible strand that is physically broken or separated from its continuous cable structure.
- Visual cues: visible discontinuity, broken end, separated strand segment.
- Distinguish from: bent strand, where the strand remains continuous.
- Do not infer: a break from shadow, reflection, or an unclear edge alone.
- If uncertain: return uncertain, do not force a class.
Đây chỉ là ví dụ cấu trúc, không thay thế định nghĩa chuyên gia đã được phê duyệt.
8.3. Có nên đưa số đo kích thước vào Class Card?
Không đưa ngưỡng pixel cố định làm quy tắc phân lớp.

Lý do:
- Kích thước lỗi thay đổi theo độ phân giải, góc camera và khoảng cách.
- Hydro và LineVue khác nhau về kích thước biểu kiến.
- Bề rộng một sợi có thể dùng làm thước tham chiếu nếu đo được, nhưng không được chuyển thành một ngưỡng pixel chung cho mọi khách.
Giữ quy tắc mức độ theo FID-007. Nếu không đo được strand width hoặc nằm đúng ranh giới, phải trả uncertainty.
8.4. Class Card có chắc chắn cải thiện VLM không?
Chưa có bằng chứng nội bộ đủ mạnh.

R6 cho thấy định nghĩa bằng chữ không sửa được lỗi khi GPT hỏi riêng từng lớp. Vì vậy, class card phải được xem là công cụ chuẩn hóa đầu vào và hỗ trợ người, không phải phương pháp nâng accuracy đã được chứng minh.

Kết luận Q5: Viết class card ngắn, có dấu hiệu phân biệt và hard negative. Không kỳ vọng độ dài văn bản sẽ tự tạo ra năng lực thị giác.

Độ tin cậy: Cao về cách tổ chức thông tin; thấp đến vừa về mức cải thiện model.

9. Q6 — Dùng 5–20 ảnh có nhãn của khách thế nào?
Quan điểm
Không nên đưa 5–20 ảnh vào prompt theo cách mặc định.

Nên dùng theo thứ tự:
1. Làm anchor đã xác nhận.
2. Làm tập hiệu chỉnh/retrieval riêng.
3. Nếu đủ vết độc lập, thử linear classifier hoặc kNN.
4. Chỉ fine-tune detector khi có đủ nhóm/vết và kiểm tra độc lập.
9.1. Khi có 5 ảnh
Mục tiêu không phải train 7 lớp.

Dùng 5 ảnh để:
- Hiểu điều kiện ảnh khách.
- Xác nhận class card có phù hợp không.
- Tạo anchor ban đầu nếu có box người xác nhận.
- Kiểm tra embedding retrieval.
- Xác định lớp nào có thể nhận diện, lớp nào chưa đủ dữ liệu.
Không nên kết luận accuracy 7 lớp từ 5 ảnh.
9.2. Khi có 20 ảnh
Có thể thử:
- DINOv2 embedding + kNN.
- Linear classifier trên embedding.
- So sánh với zero-shot.
- Kiểm tra từng lớp có bao nhiêu vết độc lập.
Nhưng phải nhớ: 20 ảnh không đồng nghĩa 20 mẫu độc lập. Nếu 15 ảnh là các frame liền nhau của cùng một vết, số thông tin độc lập thấp hơn nhiều.
9.3. Khi có nhiều ảnh hơn
Khi đã có nhãn đủ tin cậy, dùng RF-DETR để train detector đa lớp riêng cho khách.

Đây là hướng có bằng chứng nội bộ mạnh hơn trong R12/R13, nhưng phải sửa các vấn đề cũ:
- Chuẩn nhãn phải theo taxonomy hiện hành.
- Không dùng nhãn LVL v1.5 chưa chuẩn hóa như ground truth mới.
- Không để cùng video xuất hiện trong train và tập đánh giá.
- Không lấy Gold để chọn model, prompt, preprocessing hoặc threshold.
- Không trộn dữ liệu khách hàng khác nhau nếu chính sách yêu cầu tách dự án.
9.4. Quy tắc theo số lượng
Dữ liệu	Cách dùng đề xuất	Kết luận được phép
0 ảnh nhãn	Zero-shot prompt / exemplar	Khả năng tạo ứng viên
5 ảnh	Anchor, kiểm tra retrieval	Tín hiệu ban đầu
20 ảnh	kNN / linear probe / hiệu chỉnh	So sánh phương pháp, chưa khẳng định tổng quát
Vài chục nhóm/vết độc lập	Thử detector riêng	Đánh giá theo từng lớp, lớp hiếm có thể inconclusive
Nhiều video và nhóm độc lập	Train + đánh giá theo split	Có thể tiến tới nghiệm thuCác mốc trên là kế hoạch thử nghiệm V3, không phải ngưỡng thống kê phổ quát.

Kết luận Q6: 5–20 ảnh nên được dùng để tạo tham chiếu và hiệu chỉnh nhẹ trước, không nên mặc định fine-tune model. Chỉ tăng mức học khi có đủ nhóm/vết độc lập và Gold riêng.

10. Q7 — Kế hoạch thử nghiệm 1.5 còn thiếu gì?
Kế hoạch 1.5 đúng ở nguyên tắc “thước đo trước, model sau”, nhưng cần bổ sung các kiểm soát sau.
10.1. Phải tách ba metric
Metric A — Localization

Model có tìm đúng vết không?

Metric B — Classification

Trên vùng đã xác định đúng, model có gọi đúng lớp không?

Metric C — End-to-end

Từ ảnh gốc, model có tìm đúng vùng và gọi đúng lớp không?

Không được dùng top-1 trên box chuyên gia để tuyên bố end-to-end.
10.2. Phải có baseline lớp phổ biến
R10 cho thấy top-3 anchor thấp hơn baseline gợi ý ba lớp phổ biến nhất.

Do đó mọi phương pháp classification phải so với:
- Majority-class baseline.
- Fixed top-3 baseline.
- Classifier hiện tại.
- Human reference.
10.3. Phải khóa dữ liệu và chống leakage
- Anchor không lấy từ Gold.
- Anchor không lấy từ fold đang chấm.
- Ảnh Gold không được dùng để tinh chỉnh prompt.
- Tên file và tên video không được đưa vào prompt.
- Không chọn threshold trên Gold.
- Không dùng box nháp của model làm nhãn Gold.
- Không để ảnh cùng video hoặc cùng vết rò giữa train và evaluation.
10.4. Phải đo chi phí người
Một hệ thống tạo nhiều box nhưng người phải xóa phần lớn thì không có giá trị.

Cần đo:
- Thời gian vẽ từ đầu.
- Thời gian sửa bản nháp.
- Số box phải xóa.
- Số box phải di chuyển/chỉnh.
- Số box phải thêm.
- Số box sai lớp.
- Số vết bị bỏ sót.
- Tỷ lệ ảnh mà bản nháp không có ích.
Điều này phải được nối với Tier 2 của FID-000, không chỉ báo cáo tốc độ model.
10.5. Phải phân tích theo lớp và video
Không chỉ báo một F1 tổng.

Báo:
- Recall từng lớp.
- Precision từng lớp.
- Confusion matrix.
- Số nhóm/vết độc lập.
- Số video.
- Điều kiện ảnh.
- KTC 95%.
- Trạng thái INCONCLUSIVE khi dữ liệu không đủ.

PHẦN IV — THIẾT KẾ THÍ NGHIỆM ĐỂ QUYẾT ĐỊNH ANCHOR CÓ GIÁ TRỊ HAY KHÔNG
11. Bộ thử nghiệm đề xuất
Không nên chạy thử ngẫu nhiên nhiều prompt. Cần một thiết kế có đối chứng.
11.1. Các cấu hình
Mã	Cấu hình	Mục tiêu
T0	RF-DETR hiện tại	Baseline detector
T1	VLM prompt defect tổng quát	Đo nguồn VLM
T2	T1 + Class Card	Đo tác động của mô tả lớp
T3	T1 + Anchor trong prompt	Đo few-shot bằng ảnh
T4	SAM 3 exemplar	Đo tìm vùng bằng ảnh mẫu
T5	DINOv2 + kNN trên box đã có	Đo gọi tên
T6	Anomaly localization + Anchor	Đo phương án tách tìm và gọi tênT0–T6 không nhất thiết chạy tất cả trên cùng một máy trong cùng thời điểm. Nhưng phải dùng cùng Gold, cùng cách tính và cùng điều kiện dữ liệu khi so sánh các kết quả có thể so sánh.
11.2. Hai bài kiểm tra riêng
Bài kiểm tra 1 — Classification trên vùng đúng

Đầu vào là box do người vẽ.

Mục tiêu: đo anchor/class card có giúp gọi tên không.

Bài kiểm tra 2 — End-to-end

Đầu vào là ảnh gốc.

Mục tiêu: model tự tìm vùng rồi gọi tên.

Nếu T5 tốt ở bài kiểm tra 1 nhưng T6 hoặc T4 yếu ở bài kiểm tra 2, kết luận phải là classifier có ích sau localization, không phải hệ thống tự động đã đạt.
11.3. Ma trận dữ liệu 0 / 5 / 20
Số ảnh nhãn khách	Anchor	Classifier	Detector
0	Anchor từ nguồn được phép, không lấy Gold	Zero-shot / pretrained embedding	Detector nền
5	Thêm 5 ảnh được xác nhận	kNN thử nghiệm	Chưa kết luận fine-tune
20	Anchor mở rộng	kNN/linear probe	Thử nghiệm nhỏ nếu đủ nhóm độc lậpKhông lấy Gold đánh giá làm nguồn cho 5 hoặc 20 ảnh few-shot.

Nếu khách chỉ cung cấp 20 ảnh không nhãn, đó là dữ liệu đầu vào zero-shot, không phải 20 ảnh few-shot.
11.4. Chỉ số
Localization
- Recall.
- Precision.
- F1.
- R@10.
- Số FP trên ảnh confirmed-clean.
- Số vết bỏ sót.
- Ghép box 1–1.
Classification
- Top-1.
- Top-3.
- Macro-F1.
- Per-class recall.
- Confusion matrix.
- So sánh với majority baseline.
End-to-end
- Tỷ lệ vết được tìm và gọi đúng.
- Tỷ lệ tìm đúng nhưng gọi sai.
- Tỷ lệ gọi đúng trên vùng sai.
- Tỷ lệ không tìm được vết.
- Tỷ lệ uncertainty.
11.5. Thước đo và ngưỡng
Hồ sơ ALN-CONS-023 đề xuất IoU 0,3 cho các thử nghiệm hiện tại. Có thể giữ để tái hiện R1–R10, nhưng không được thay thế định nghĩa nghiệm thu chính thức trong FID-000.

Báo cáo nên có:
- Kết quả theo thước thử nghiệm cũ để so sánh lịch sử.
- Kết quả theo hợp đồng đo FID-000 để phục vụ quyết định release.
Không tự chọn threshold sau khi nhìn Gold.

Dùng KTC 95% bootstrap theo đơn vị độc lập phù hợp; không bootstrap từng frame nếu nhiều frame thuộc cùng một vết và có tương quan mạnh.

Lớp có ít hơn khoảng 30 nhóm/vết độc lập phải được đánh dấu chưa đủ bằng chứng theo quy tắc dự án; không tuyên bố đạt chỉ từ một con số tổng.

PHẦN V — RÀ SOÁT CÁC ĐIỂM DỄ SAI TRONG HỒ SƠ HIỆN TẠI
12. Các điểm phải xử lý trước khi khóa FID-014
P0-1. Mâu thuẫn giữa yêu cầu zero-shot và lưu đồ đã code
Tài liệu mô tả yêu cầu khách là Type + Anchor + Prompt, nhưng lưu đồ hiện tại đã có RF-DETR và bước gợi ý tên từ ảnh mẫu.

Phải làm rõ:
- Zero-shot là chế độ cold-start khi chưa có detector riêng?
- Hay RF-DETR pretrained Hydro đã được phép làm model nền?
- Anchor được dùng trong SAM 3, trong embedding classifier, hay chỉ dùng gợi ý tên?
Nếu không làm rõ, đội phát triển có thể gọi một detector đã train trên Hydro là zero-shot đối với LineVue nhưng người đọc hiểu là zero-shot hoàn toàn.

Đề xuất: định nghĩa ba chế độ:
- ZERO_SHOT_PROMPT: không có nhãn dự án, chỉ prompt.
- ZERO_SHOT_PRETRAINED: sử dụng model nền đã train trên nguồn khác nhưng chưa train khách.
- FEW_SHOT_ADAPTED: có dữ liệu khách được xác nhận và dùng để hiệu chỉnh.
P0-2. Taxonomy phải theo phiên bản hiện hành
Một số hồ sơ lịch sử có nhắc other hoặc mold. FID-007 hiện hành quy định taxonomy Hydro 7 lớp, không có other và không được tự tạo lớp mới.

Không được để các thử nghiệm cũ sử dụng mold rồi so trực tiếp với kết quả taxonomy 7 lớp hiện hành.
P0-3. R12 chưa đủ điều kiện làm bằng chứng nghiệm thu
R12 có cảnh báo nhãn cũ và rò video. Phải truy lại experiment manifest và xác định chính xác:
- Dataset version.
- Label version.
- Model checkpoint.
- Train/VALID video list.
- Metric implementation.
- Top-k và cách ghép.
- Đơn vị đánh giá.
Nếu không truy được, chỉ giữ R12 như kết quả lịch sử có cảnh báo, không làm baseline release.
P0-4. Gold v1 của R5 có nguy cơ thiên lệch
Hồ sơ ghi Gold 50 ảnh/188 vết, phần lớn ứng viên ban đầu đến từ máy và có vòng tròn. Điều này có thể làm tập Gold không đại diện đầy đủ các vết mà người thực tế phải tìm.

Gold chính thức phải được vẽ độc lập, không nhìn nháp máy và không dùng lại kết quả máy làm gợi ý.
P0-5. Anchor không được rò vào Gold
Cần có guard theo lineage, không chỉ kiểm tra tên ảnh.

Một ảnh crop, resize, đổi tên hoặc biến đổi từ Gold vẫn là hậu duệ của Gold và không được sử dụng làm anchor.
P0-6. Phân biệt uncertain với lớp lỗi
Model phải được phép không kết luận.

Không được ép một vùng có dấu hiệu mờ thành một trong 7 lớp. Uncertainty phải có lý do và được xử lý theo FID-007/FID-002.
P0-7. SAM 3 không đồng nghĩa quyền thương mại
Tài liệu dự án hiện có ghi SAM 3 chỉ dùng nội bộ do điều kiện license. Phải giữ chặn này cho đến khi pháp lý xác nhận. Kết quả kỹ thuật tốt không tự động cho phép giao khách.
P1-1. Class Card phải có hard negative
Không chỉ đưa ví dụ dương. Cần ví dụ dễ nhầm:
- Bóng/ánh sáng.
- Phản xạ kim loại.
- Kết cấu sợi bình thường.
- Vết bẩn nền.
- Clamp/bolt.
- Vùng bị che.
- Các lớp có hình thái gần nhau.
P1-2. Anchor phải đa dạng theo vết, không theo số frame
10 frame cùng một vết không tương đương 10 anchor độc lập.
P1-3. Không dùng top-3 làm kết quả chính
Top-3 phải so với baseline. Nếu baseline top-3 cao hơn, anchor chưa tạo ra giá trị bổ sung.
P1-4. Cần kiểm tra chất lượng crop
Crop quá nhỏ có thể mất ngữ cảnh; crop quá lớn có thể bị nền chi phối. Phải khóa crop policy và đo riêng.
P1-5. Đo thời gian người sửa
Nếu bản nháp tạo nhiều FP, người dùng có thể mất thời gian hơn so với vẽ từ đầu.

PHẦN VI — ĐỀ XUẤT TỔ CHỨC CÔNG VIỆC
13. Thứ tự thực hiện
Tôi đề xuất không triển khai một lúc mọi phương án. Thứ tự sau ưu tiên việc tạo ra bằng chứng đáng tin cậy trước.
Thứ tự	Công việc	Tiêu chí hoàn thành
1	Khóa taxonomy, class card và annotation policy	7 lớp, 16 class-level pairs, version/hash rõ ràng
2	Khóa Gold LineVue độc lập	Danh sách ảnh, nhãn, video, provenance và hash
3	Tái lập R1–R13 quan trọng	Có manifest, code, checkpoint, kết quả tái lập hoặc ghi rõ không thể tái lập
4	Chạy baseline Stage 0 hiện tại	RF-DETR + anchor naming + SAM 3 + OBB
5	Thử DINOv2 retrieval	Top-1/top-3 so với majority baseline
6	Thử SAM 3 exemplar	Localization, mask quality, FP, VRAM
7	Thử anomaly proposal	Đo localization thực tế, không chỉ AUROC ảnh
8	Đo thời gian sửa nháp	So với vẽ từ đầu trên cùng ảnh
9	Chọn cấu hình	Chỉ giữ phương án có bằng chứng cải thiện
10	Stage 1 / Stage 2	Train, so sánh và promote theo FID-00014. Phân chia Epic
Đề xuất giữ 6 Epic như hồ sơ cũ nhưng làm rõ tiêu chí đóng.

EP1 — Taxonomy và Class Card
- Khóa taxonomy 7 lớp.
- Hoàn thiện card.
- Có hard negative.
- Có uncertainty.
- Tách bản người và bản model.
EP2 — Dataset và Anchor
- Anchor manifest.
- Provenance.
- Quy tắc chống leakage.
- Anchor theo fold.
- Quyền sử dụng từng artifact.
EP3 — Gold và Measurement
- Gold độc lập.
- FID-000 scoring.
- Split và bootstrap.
- Metric riêng localization/classification/end-to-end.
EP4 — Stage 0 Zero-shot
- Tái lập GPT/Qwen.
- RF-DETR baseline.
- SAM 3 exemplar.
- Prompt và class card.
- Chốt cổng Good enough.
EP5 — Stage 1 / Stage 2
- CVAT human confirmation.
- Nhãn chuẩn hóa.
- RF-DETR train đa lớp.
- Model registry.
- So sánh và rollback.
EP6 — Giá trị và bàn giao
- Thời gian sửa nháp.
- Tỷ lệ box xóa/sửa/thêm.
- License.
- Hướng dẫn người dùng.
- Tuyên bố giới hạn zero-shot/few-shot.

PHẦN VII — QUYẾT ĐỊNH ĐỀ NGHỊ ANDY PHÊ DUYỆT
15. Bảng quyết định
Mã	Quyết định	Đề xuất
D1	Giữ lưu đồ 9 bước hiện tại	APPROVE
D2	Giữ taxonomy 7 lớp theo FID-007 hiện hành	APPROVE
D3	Class Card có bản đầy đủ và bản model	APPROVE
D4	Prompt chính hướng dẫn tìm vùng lỗi và phạm vi ảnh	APPROVE
D5	Giữ bước gợi ý tên từ Anchor nhưng chỉ là đề xuất top-k	APPROVE
D6	Không để VLM tự duyệt nhãn cuối cùng ở bản đầu	APPROVE
D7	Thử SAM 3 exemplar như một cấu hình riêng	APPROVE FOR EXPERIMENT
D8	Thử DINOv2 + kNN để gọi tên vùng đã có box	APPROVE FOR EXPERIMENT
D9	Thử anomaly proposal như nguồn ứng viên bổ sung	APPROVE FOR EXPERIMENT
D10	Gold không dùng làm anchor/train/tuning	APPROVE
D11	Người xác nhận nhãn Stage 1	APPROVE
D12	Stage 2 dùng detector đa lớp riêng	APPROVE
D13	Chỉ tuyên bố tự động phân loại khi có kết quả Gold độc lập	APPROVE
D14	Không thay SAM 3 cho bản giao khách khi license chưa được xác nhận	APPROVE
PHẦN VIII — KẾT LUẬN CUỐI CÙNG
16. Tôi khuyến nghị gì?
Tôi không khuyến nghị bỏ yêu cầu Type + Prompt + Anchor.

Tôi cũng không khuyến nghị tiếp tục tin rằng chỉ cần viết prompt tốt hơn hoặc tăng số ảnh mẫu là GPT/Qwen sẽ tự động tìm và phân loại chính xác mọi lỗi cáp.

Kết quả R1–R13 cho thấy vấn đề nằm ở cả localization, classification và domain shift. R1 tốt trên Hydro nhưng R5 thấp trên LineVue. R6 cho thấy hỏi từng lớp không hiệu quả. R8 chưa chứng minh few-shot văn bản có ích. R9 có tín hiệu khi box đã đúng, nhưng R10 chưa chứng minh anchor cải thiện trên LineVue.

Vì vậy, Phương án 1 nên được hiểu như sau:
1. Type xác định hệ thống được phép gọi tên những lớp nào.
2. Class Card chuẩn hóa định nghĩa và dấu hiệu nhận biết.
3. Prompt hướng dẫn model tìm vùng và không được suy diễn.
4. Anchor cung cấp ví dụ hình ảnh và hỗ trợ retrieval/exemplar.
5. RF-DETR/VLM/SAM 3 tạo các đề xuất theo từng năng lực.
6. Người xác nhận vị trí và loại lỗi.
7. Stage 2 học từ dữ liệu đã được xác nhận để tiến tới tự động hóa thực sự.
Đây là cách giữ nguyên ý tưởng của khách nhưng không đánh đổi độ tin cậy của dữ liệu.

Thông điệp cần thống nhất trong dự án:
Zero-shot không phải là cam kết rằng model đã biết mọi loại lỗi. Zero-shot là chế độ khởi tạo để hệ thống sử dụng kiến thức nền, Type, Prompt và Anchor tạo đề xuất khi chưa có dữ liệu huấn luyện riêng. Few-shot là bước hỗ trợ thích nghi bằng một lượng nhỏ ví dụ đã xác nhận. Chất lượng cuối cùng phải được đo trên Gold độc lập. Khi chưa đạt, hệ thống chuyển sang human-in-the-loop và tiếp tục học ở Stage 2.

Verdict: APPROVE Phương án 1 về kiến trúc; REQUIRE EXPERIMENT trước khi tuyên bố Anchor cải thiện localization/classification; DO NOT CLAIM zero-shot 7-class readiness trên LineVue từ kết quả hiện tại.






Nhận xét chuyên môn bổ sung sau khi ghép
Có ba điểm tôi muốn nhấn mạnh để tránh tài liệu này bị hiểu sai khi chuyển sang FID-014:

1. Không được xóa bước “gợi ý tên từ ảnh mẫu” khỏi lưu đồ hiện tại. Cần đổi trạng thái đầu ra thành suggested_class/top_k, có uncertain, và đo riêng. Nếu bỏ hẳn thì chưa giải quyết được ý nghĩa của Anchor trong đề bài khách.

2. Không được dùng R12 = R@10 0,52 làm bằng chứng rằng zero-shot hoặc few-shot đã đạt. Đây là kết quả detector đã train, lại có cảnh báo về nhãn cũ và rò video. Cần truy lại manifest trước khi dùng làm baseline. Đây là một điểm tôi xem là P0.

3. SAM 3 là ứng viên đáng thử nhất để hiện thực hóa “prompt + anchor” theo nghĩa trực tiếp, vì tài liệu chính thức mô tả cả text prompt lẫn exemplar prompt. Nhưng khả năng nhận diện concept phổ thông không chứng minh khả năng phân biệt các defect nhỏ, gần giống nhau trên cáp. Phải đo trên LineVue Gold và giữ điều kiện license riêng. 
AI Meta+2
 DINOv2 phù hợp để thử retrieval/classifier trên vùng đã có box, nhưng cũng không thay thế benchmark LineVue. 
GitHub


Đề nghị bước tiếp theo: trước khi viết code mới cho FID-014, nên lập một bảng truy xuất R1–R13 gồm experiment_id → dataset/manifest → checkpoint → prompt/anchor → split → metric code → kết quả gốc. Việc này giúp phân biệt số liệu V0 đã đo thật với diễn giải V3, đồng thời tránh xây thiết kế mới trên một kết quả lịch sử chưa tái lậ