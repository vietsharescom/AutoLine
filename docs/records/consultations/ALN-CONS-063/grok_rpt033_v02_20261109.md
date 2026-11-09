báo cáo bổ sung ALN-RPT-033 v0.2 — Kiểm GO/NO-GO trước khi train lại RF-DETR (ALN-199). Báo cáo này làm rõ một điểm quan trọng trong phân tích trước: ALN-199 đã được Andy duyệt có điều kiện các quyết định Q1–Q5 theo QĐ196, nhưng vẫn chưa được phép GO train; Q6 còn chờ và còn các điều kiện bắt buộc trước khi chạy.

Vì vậy, cần điều chỉnh kế hoạch đề xuất trước đó: không nên xem ba nhánh A/B/C là việc có thể tự triển khai ngay. Chúng phải được đối chiếu với quyết định QĐ194, QĐ195, QĐ196 và README ALN-199 cuối cùng trước khi thực hiện. README(8).md

1. Báo cáo này bổ sung điều gì?
RPT-033 không phải báo cáo đánh giá chất lượng detector. Nó là báo cáo kiểm tra điều kiện kỹ thuật, dữ liệu và quy trình trước khi train ALN-199. Giá trị lớn nhất của nó là chỉ ra chính xác những gì đã sẵn sàng, những gì còn thiếu và những quyết định Andy đã khóa.
Trạng thái ALN-199
READY PENDING QĐ

- Máy và môi trường: PASS.
- Smoke test: PASS.
- Cấu hình train: đã đọc và xác định được.
- score.py: PASS, nhưng còn bổ sung test.
- Dữ liệu train: PASS có điều kiện.
- GT đầy đủ: UNKNOWN.
- Test độc lập: chưa có nhãn, chưa khóa.
- Q6: đang chờ Andy.
- GO train chính thức: chưa được phép.
  
  Theo ALN-RPT-033 v0.2, trạng thái ngày 08/11/2026.

README(8).md
Đây là một phân biệt rất quan trọng: máy chạy được và cấu hình tái lập được không có nghĩa là phép thử đã đủ điều kiện để đưa ra kết luận về chất lượng model.
2. Những phát hiện mới làm thay đổi đánh giá trước đó
2.1. Dữ liệu train thực tế nhỏ hơn nhiều so với số ảnh trong kho
RPT-033 kiểm kê cụ thể:
Nguồn	Ảnh	Box	Quyết định
Pilot T11	23	76	Train
L01	10	60	Train
E2	10	27	Không train
Task 56	36	0	Chưa gán nhãn
13 box vet_chua_ve	9 ảnh pilot + 1 ảnh L01	13	Andy đã duyệt đưa vào GT

Có một điểm cần làm rõ khi chuẩn bị manifest: 33 ảnh/136 box là số liệu trước khi cộng 13 box được Andy duyệt. Nếu 13 box đều là box bổ sung riêng biệt và không trùng box hiện có, số box sau cập nhật sẽ là 149. Không nên ghi cứng 149 cho đến khi kiểm tra việc bổ sung và chống trùng trong tệp nhãn.
README(8).md
Ý nghĩa đối với EXP-049 và EXP-050

Tôi điều chỉnh nhận định trước đó ở một điểm: không thể chỉ nói EXP-049/050 thất bại vì thêm L01 hoặc âm khó. RPT-033 cho thấy còn một vấn đề nền tảng hơn:
- 10/10 video của L01 đều đã có trong pilot.
- 5 ảnh pilot không có box đang được dùng làm ô âm.
- 8 ảnh pilot có bat_dinh.
- Audit EXP-045 chỉ kiểm tra một mẫu, chưa đo được toàn bộ số vết chưa vẽ.
- Task 56 có 36 ảnh nhưng chưa có box nào.
Như vậy, số lượng ảnh có nhãn không đồng nghĩa với số lượng ảnh có GT đủ tin cậy. Đặc biệt, vùng chưa vẽ không thể mặc nhiên coi là nền.

Đề xuất bổ sung: trước khi tạo dataset train mới, phải có một báo cáo kiểm tra từng ảnh không box và từng vùng bat_dinh, ghi rõ ảnh nào được phép tạo negative tile, ảnh nào phải bỏ khỏi negative training.
2.2. Không có test độc lập là một thiếu sót nghiêm trọng hơn tôi đã nhấn mạnh trước đó
RPT-033 xác nhận:
- 15 video train có 1.821 ảnh.
- Pilot, E2, E3, Q4 và L01 đều nằm trong 15 video này.
- Q4 có 13 video nằm trong tập pilot.
- E3 khác cụm khung với pilot nhưng vẫn cùng lượt quay/video.
- _09 có 194 ảnh, nhưng chỉ có 10 điểm chấm mù, không có box GT.
- _14 có 226 ảnh, chưa nhãn, đang ở trạng thái ung_vien.
README(8).md
Điều này xác nhận rằng các kết quả Q4 và E3 không thể được dùng để chứng minh khả năng tổng quát hóa sang video chưa thấy.
Tôi đề xuất coi _14 là một cổng nghiệm thu bắt buộc
Quy trình trong RPT-033 khá hợp lý:
1. Andy đổi trạng thái inspection_14 từ ung_vien thành test_doc_lap.
2. Chọn 30 ảnh phân tầng theo độ sáng, độ nét và sự hiện diện của dải cáp.
3. Khóa seed chọn ảnh và SHA danh sách.
4. Máy điền sẵn box bằng model hiện tại.
5. Andy xem ảnh gốc, sửa, xóa, thêm box và đánh dấu bat_dinh.
6. Khóa GT và SHA.
7. Chỉ sử dụng một lần ở cuối để so sánh model cũ với model mới.
Tôi đồng ý với cách này, nhưng có một giới hạn phải ghi rõ: 30 ảnh từ một video chỉ cho biết khả năng trên inspection_14, chưa đủ để khẳng định tổng quát hóa trên toàn bộ LineVue.
2.3. Cấu hình thật của model đã được xác minh — cần sửa cách ghi trong tài liệu
Đây là một phát hiện quan trọng.

RPT-033 đọc trực tiếp training_config.json và xác nhận:
Thành phần	Cấu hình thực tế
Model	RF-DETR Small
Backbone	dinov2_windowed_small
Khởi tạo	Hydro checkpoint 1 lớp
Đầu ra LineVue	4 lớp
Batch	2
Gradient accumulation	8
Batch hiệu dụng	16
Epoch	15
LR	1e-4
Encoder LR	1,5e-4
Weight decay	1e-4
EMA	0,993
Checkpoint sử dụng	last.ckpt
Seed	0, 1, 2

README(8).md
Điều này giải quyết mâu thuẫn trước đó giữa RPT-032 D2 ghi 1 lớp và công thức p23_hydro1 thực tế dùng 4 lớp.

Khuyến nghị: giữ 4 lớp như baseline trong ALN-199. Không chuyển sang 1 lớp trong cùng phép thử, vì như vậy sẽ đồng thời thay đổi cả dữ liệu và cách học nhãn, làm mất khả năng so sánh công bằng.

Cũng cần ghi rõ trong tài liệu: Hydro chỉ là checkpoint khởi tạo, không phải dữ liệu được train chung trong lượt đầu. Andy đã duyệt lựa chọn này ở Q1 và Q2.
3. Phát hiện mới về chất lượng dữ liệu: nguy cơ bỏ sót vết mảnh
RPT-033 ghi nhận:
- Ô ảnh đưa vào model: 512 × 512.
- Model resolution: 512.
- Patch size: 16.
- Box có cạnh ngắn nhỏ nhất: khoảng 10–11 px.
- P10 cạnh ngắn: khoảng 14–17 px.
Như vậy, một số vết nhỏ hơn một patch 16 px. Báo cáo đánh dấu đây là nguy cơ bỏ sót, nhưng chưa đo được mức độ ảnh hưởng. README(8).md


Đây là một vấn đề cần được bổ sung vào phân tích model:

Model có thể không nhìn thấy đủ đặc trưng của vết nhỏ khi chúng bị biểu diễn trong vùng rất ít pixel.

Tuy nhiên, chưa thể kết luận patch size 16 là nguyên nhân gây FN. Phải có phép thử riêng.

Tôi đề xuất:
- Không đổi resolution ngay trong ALN-199.
- Giữ 512 làm baseline.
- Sau khi có GT ổn định, tạo một nhánh riêng thử ô 384 được phóng lên 512.
- Đo riêng recall của nhóm vết có cạnh ngắn dưới 16 px.
- Đo thao tác/ảnh và precision để tránh cải thiện recall bằng cách tạo quá nhiều box rác.
Đây là một thử nghiệm tiếp theo, không nên trộn vào ba nhánh A/B/C vì sẽ làm tăng số biến cần kiểm soát.
4. Kiểm tra score.py: đạt nhưng còn một việc cần hoàn thiện
RPT-033 xác nhận:
- Ghép IoU bằng Hungarian.
- Ghép tâm cũng bằng Hungarian.
- Một GT chỉ được ghép với một prediction.
- Prediction dư được tính FP.
- unknown không được đưa vào precision.
Đây là cách tính phù hợp để tránh một prediction ghép với nhiều GT hoặc ngược lại. README(8).md


Nhưng báo cáo cũng ghi rõ còn thiếu kiểm tra riêng:
1. Box đúng tâm nhưng IoU thấp.
2. Box lệch tâm.
Tôi đề nghị bổ sung hai test này trước ALN-199.

Lý do: dự án đang có những trường hợp box đúng vị trí nhưng sai kích thước. Nếu chỉ nhìn IoU, có thể đánh đồng lỗi định vị với lỗi hình học. Hai lỗi này cần được tách ra vì cách sửa khác nhau:
- Đúng tâm, IoU thấp: ưu tiên sửa kích thước box.
- Lệch tâm: ưu tiên sửa vị trí hoặc cải thiện detector.
- Không có đại diện: mới thực sự là FN.
Đây là phần nhỏ về code nhưng có giá trị lớn đối với việc phân tích kết quả.
5. Điều kiện máy tính: không phải nút thắt hiện tại
RPT-033 xác nhận RTX 2060 6GB chạy được:
- Smoke test 1 epoch: 23,9 giây.
- VRAM cao nhất: 2.756 MB.
- EXP-027 15 epoch: 354 giây.
- VRAM cao nhất: 4.580 MB.
- Mỗi lượt dự kiến khoảng 850 MB cho checkpoint và các file model.
README(8).md
Với LineVue-only, 3 seed dự kiến khoảng 25–30 phút theo ước tính của báo cáo. Đây là thời gian ước tính, không phải số đo thực tế của ALN-199.

Do đó, không cần thay GPU hoặc tối ưu hạ tầng trước khi giải quyết GT và test độc lập.

Một điểm chưa được kiểm tra là khả năng resume sau khi bị gián đoạn. Có thể bổ sung vào checklist vận hành, nhưng không phải điều kiện ưu tiên hơn việc khóa dữ liệu và GT.
6. Điều chỉnh kế hoạch cải thiện trước đây
Sau khi thêm RPT-033, tôi điều chỉnh kế hoạch như sau.
Thứ tự	Công việc	Lý do
1	Hoàn thành Class Card và chuẩn box	EXP-045 phát hiện GT thiếu và sai hình học
2	Xác nhận 13 box vet_chua_ve trong dataset	QĐ196 đã duyệt đưa vào
3	Kiểm tra negative tile và vùng bat_dinh	Tránh học nhầm vùng chưa vẽ thành nền
4	Hoàn thành EXP-048 vòng 2 theo QĐ194	Điều kiện trước ALN-199
5	Đổi _14 thành test độc lập, gán nhãn và khóa 30 ảnh	Tạo chuẩn nghiệm thu
6	Hoàn thiện README ALN-199 và kiểm tra score.py	Chốt phép thử
7	Andy duyệt README cuối	Cổng GO
8	Chạy 3 seed ALN-199	Thực hiện phép thử chính
9	So sánh trên _14 một lần	Nghiệm thu model mới

Đây là thứ tự phù hợp với các điều kiện trong §13b của RPT-033 và QĐ196. README(8).md


Điểm cần sửa so với đề xuất trước: ba nhánh A/B/C tôi đề xuất là một thiết kế chẩn đoán bổ sung, không phải thay thế ALN-199 đã được Andy duyệt có điều kiện. Chỉ nên đưa chúng vào kế hoạch nếu Andy chấp thuận phạm vi và nếu không làm thay đổi trình tự QĐ194.
7. Những quyết định đã có và những gì còn chờ
Đã được Andy duyệt theo QĐ196
- Q1: Hydro chỉ dùng khởi tạo.
- Q2: Giữ 4 lớp như p23_hydro1.
- Q3: Đưa 13 box vet_chua_ve Andy xác nhận vào GT, ghi nguồn may_andy_xac_nhan.
- Q4: Dùng _14 làm test độc lập, 30 ảnh được máy điền box rồi Andy xác minh.
- Q5: Không đưa E2 vào train.

Còn chờ
Q6
Andy duyệt nội dung EXP-048 §2b.

Điều kiện trước khi GO train:
- EXP-048 vòng 2 hoàn tất.
- _14 được đổi trạng thái và khóa 30 ảnh đã xác minh.
- Audit vùng chưa vẽ, không tự coi vùng không box là negative.
- README ALN-199 ghi rõ 4 lớp, Hydro chỉ khởi tạo, 13 box và phương pháp đánh giá.
- Andy duyệt README cuối trước khi chạy 3 seed.
  
  Nguồn: RPT-033 §13b.

8. Kết luận cập nhật
Báo cáo RPT-033 làm tôi tin tưởng hơn rằng hướng đi đúng không phải là thêm model phức tạp hơn, mà là làm cho phép thử ALN-199 có thể trả lời đúng câu hỏi: dữ liệu LineVue tốt hơn có giúp giảm công người duyệt trên video mới không?

Ba điều quan trọng nhất:
1. Không train ngay: vì chưa có test độc lập và chưa khóa hết các điều kiện.
2. Không coi vùng chưa vẽ là negative: đây là nguy cơ làm model học sai nghiêm trọng.
3. Không dùng Q4/E3 để tuyên bố tổng quát hóa: chúng đã nằm trong các video train.
Về kỹ thuật, tôi giữ nguyên khuyến nghị dùng RF-DETR Small, 4 lớp, Hydro chỉ khởi tạo, ba seed. Về dữ liệu, tôi bổ sung việc xác minh 13 box và negative tiles thành cổng kiểm tra bắt buộc. Về nghiệm thu, _14 là phần quan trọng nhất còn thiếu.

Tài liệu tiếp theo nên hoàn thiện: README ALN-199 bản cuối, có checklist GO/NO-GO và manifest dữ liệu sau QĐ196. Tôi có thể giúp rà soát các điều kiện này khi EXP-048 vòng 2 và nhãn _14 hoàn tất.