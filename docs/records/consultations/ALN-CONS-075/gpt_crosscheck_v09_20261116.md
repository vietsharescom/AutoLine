Kết quả cross-check ALN-CONS-075
Chưa duyệt nguyên trạng
 Duyệt hướng kiến trúc có điều kiện


Tôi đã đọc phần còn thiếu của tài liệu, gồm bảng chốt B1–B15, bảng thuật toán theo lớp §4b, phần thẩm định §4c và kế hoạch sau duyệt §5.

Kết luận: tài liệu đã tổng hợp tốt các ý kiến và có một số điều chỉnh đúng, đáng giữ. Tuy nhiên, có vài điểm kỹ thuật chưa nhất quán hoặc đang nâng bằng chứng thử nghiệm thành quyết định vận hành quá sớm. Tôi đề nghị duyệt nguyên tắc và hướng thiết kế, nhưng chưa duyệt B2, B4, B8, B9, B11, B13 để đưa thẳng vào quy trình chạy.
1. Các mục có thể duyệt
Mục	Kết luận	Lý do
B1 – GT = pixel measurement + Spec + Human Verification	Duyệt	Đúng nguyên tắc: pixel không tự tạo ra sự thật; người xác nhận theo đặc tả.
B3 – phân biệt Train, DEV, Calibration, Effort, Test Gold, Reference Pixel GT	Duyệt	Giải quyết nhầm lẫn giữa tập phát triển và Gold nghiệm thu.
B5 – chia video, gold_lock, lineage	Duyệt	Giữ các kiểm soát đã có; không coi chia theo video là đủ nếu chưa kiểm tra đoạn cáp vật lý và ảnh dẫn xuất.
B7 – coverage theo nguồn × cáp × lớp	Duyệt	Không ép Hydro và LineVue phải có đủ 8 lớp; thiếu bằng chứng phải ghi rõ.
B10 – trạng thái mask và UNREVIEWED	Duyệt	NO_VALID_MASK và UNREVIEWED không được suy thành NON_DEFECT.
B14 – góc scratch là đặc tính, không phải điều kiện bắt buộc	Duyệt nguyên tắc	Quyết định cuối về scratch dọc/chéo để T29 xử lý riêng.
B15 – kho dữ liệu chung, giữ metadata nguồn	Duyệt hướng	Có thể dùng chung kho và trộn dữ liệu huấn luyện, nhưng vẫn phải giữ nguồn để chia tập, hiệu chuẩn và báo cáo.

Các điểm này có căn cứ rõ trong tổng hợp và không cần chờ các thử nghiệm mới để chấp nhận về mặt nguyên tắc. Pasted markdown(5).md

2. Các điểm phải sửa trước khi duyệt thực thi
P0 — B4: máy chạy trước trong Gold chưa chứng minh được tính độc lập
Đây là điểm quan trọng nhất.

B4 đưa ra bốn biện pháp: dùng nguồn đề xuất đã đóng băng khác phiên bản hệ đang chấm, trộn và ẩn nguồn, người xem toàn ảnh, rồi báo recall riêng trên phần người thêm. Thiết kế này có thể giảm rò thuật toán, nhưng không tự động làm cho Gold trở thành annotation-blind.

Ví dụ: người gán vẫn nhìn thấy vị trí mà một phiên bản máy cũ đã đề xuất. Dù không biết nguồn, vị trí đó vẫn có thể neo quyết định của người gán. Vì vậy:
- annotation-blind chỉ được đánh dấu đạt khi người gán không thấy các đề xuất có thể ảnh hưởng đến quyết định ban đầu.
- Nếu người gán thấy đề xuất từ bản máy cũ, phải ghi prior_proposal_exposure; không được gọi là annotation-blind.
- model-unseen, development-unseen và physical-segment-independent phải là các cờ riêng, không gộp thành một chữ “independent”.
- Phải xác định rõ tổ hợp điều kiện nào mới đủ cho Test Gold dùng nghiệm thu good enough.
Đề nghị: duyệt B4 như một thiết kế chống rò cần thử nghiệm, chưa duyệt tuyên bố rằng Test Gold tạo theo B4 mặc nhiên độc lập. Đặc biệt, _14 chỉ nên dùng kiểm tra quy trình Gold giới hạn, không dùng làm bằng chứng nghiệm thu cuối. Pasted markdown(5).md

P0 — B6: không được gọi _14 là Test Gold nghiệm thu sạch
Tài liệu đã ghi _14 là GOLD_V1_LIMITED, có lịch sử Andy từng xem ảnh theo nhóm và cần video mới cho đánh giá cuối. Đây là hướng đúng.

Nhưng cần thống nhất thuật ngữ ở toàn bộ tài liệu:
- _14 là Gold v1 có hạn chế, dùng thử quy trình và kiểm tra các bước tạo Gold.
- Không phải Test Gold độc lập cho kết luận good enough cuối.
- Video mới chưa có thì LineVue final acceptance phải là NOT EVALUABLE, không thay bằng E3 hoặc _14.
Đặc biệt, câu “vẽ ở 28a rồi mới biết số vết/lớp” không thay đổi lịch sử tiếp xúc dữ liệu đã có. Pasted markdown(5).md

P0 — B8/B9: bằng chứng gọi lớp chưa đủ để cấp quyền PREFILL trên LineVue
Bảng theo lớp có ích, nhưng cần phân biệt ba câu hỏi khác nhau:
1. Máy tìm đúng vị trí chưa?
2. Máy tạo được biên/mask đúng chưa?
3. Máy gọi đúng lớp trên dữ liệu của nguồn đang dùng chưa?
EXP-137/138 chủ yếu cung cấp bằng chứng gọi lớp trong các tập đã thử. Nó không tự chứng minh pixel discovery toàn dải, mask đúng, hoặc hiệu quả vận hành.

Các điểm cần giữ giới hạn:
- SPACED/BROKEN/WELDED: số tốt hiện chủ yếu từ Hydro. Không suy ra đã đủ điều kiện PREFILL LineVue.
- BENT: chưa tự động gọi lớp; giữ quyết định người chọn.
- CRUSHED: cần kiểm tra chuyển nguồn; không lấy kết quả Hydro làm bằng chứng LineVue.
- LONG_SCRATCH: GPT và DINOv2 có thể là hai tín hiệu nghiên cứu, nhưng GPT không phải nguồn độc lập nếu cùng dùng một candidate. GPT cũng không được mặc nhiên đưa vào pipeline chạy khi chưa có phê duyệt chi phí/phương thức.
- ABRASION: điều chỉnh bỏ DINOv2 là hợp lý theo số trong §3b: C2 0,651 cao hơn C3 0,571 trên bộ 343 box. Nhưng kết quả 0,75 chỉ ở tập con 216 box, trong đó có 24 box abrasion; không nên trình bày như kết quả đại diện toàn bộ lớp.
Đề nghị: B8 duyệt như bảng giả thuyết/ứng viên thuật toán theo lớp. B9 chỉ duyệt nguyên tắc mở cổng theo lớp; chưa cấp quyền PREFILL trên LineVue cho lớp chưa có đủ xác nhận độc lập. Pasted markdown(5).md

P1 — B11: Hydro 976 mask chuyên gia chưa phải Pixel GT chuẩn
Đây là chỗ dễ gây hiểu nhầm nhất khi triển khai.

Mask chuyên gia Hydro có thể là nguồn tham chiếu có giá trị, nhưng không tự động là biên pixel chuẩn theo Technical Specification mới. Tài liệu đã ghi “mốc có cờ, người xác minh mẫu”, nhưng cần chốt rõ hơn:
- Giữ nguyên mask Hydro gốc dưới tên Hydro Legacy.
- Chọn mẫu kiểm tra độ phù hợp với Spec mới, theo lớp và trường hợp biên.
- Ghi rõ mask nào được xác minh, mask nào chỉ là legacy reference.
- Không dùng IoU so với toàn bộ mask cũ để tuyên bố độ chính xác pixel engine theo Spec mới.
Cỡ 30–50 ROI/domain chỉ là kế hoạch thăm dò, không phải cỡ mẫu đã chứng minh đủ lực thống kê. Pasted markdown(5).md

P1 — B13: thứ tự đúng nhưng cần tách rõ phê duyệt và thực thi
Có thể làm song song việc viết V4 v1.1 và chuẩn bị README đo bám pixel. Nhưng phải có hai cổng riêng:
- Andy duyệt README và Spec theo QĐ109.
- Sau đó mới thực hiện thử nghiệm tương ứng; kết quả thử nghiệm mới quyết định bước tiếp theo.
Không được hiểu việc “V4 ∥ đo bám pixel” là đã cho phép chạy trước khi README được duyệt. Đồng thời, _14 chỉ là thử quy trình Gold giới hạn như B6, không phải đánh giá good enough cuối. Pasted markdown(5).md

3. Hai điểm cần làm rõ thêm
B2 — “Máy đề xuất trước ở mọi tầng” không có nghĩa là mọi box đều sinh từ mask
B2 đang viết box sinh từ mask/vùng pixel. Nhưng B8 cũng thừa nhận có lớp chưa tạo được mask tốt, phải dùng box RF chặt rồi để người sửa. Hai câu này cần thống nhất.

Tôi đề nghị sửa thành:
- Máy đề xuất vị trí bằng RF và/hoặc pixel discovery.
- Pixel engine đề xuất vùng/mask khi phương pháp của lớp đó có bằng chứng phù hợp.
- Box có thể được suy ra từ mask hoặc vùng pixel; khi không có mask hợp lệ, giữ box proposal và chuyển người review.
- Người luôn được sửa biên, thêm/bỏ vết, tách/gộp instance và chọn UNCERTAIN.
Như vậy vẫn giữ chủ trương máy chạy trước, nhưng không biến mask thành điều kiện bắt buộc cho mọi lớp. Pasted markdown(5).md

B15 — Duyệt kho chung, chưa duyệt tuyên bố mô hình trộn sẽ tốt hơn
Tôi đồng ý với một kho dữ liệu chung và model có thể học trên dữ liệu trộn. Nhưng phải ghi rõ:
- Metadata nguồn, cáp, video và physical segment luôn được giữ.
- Metadata này không nhất thiết là input của model, nhưng phải có trong manifest và báo cáo.
- Ngưỡng/decision profile vẫn có thể khác theo nguồn và cáp.
- Chưa có kết quả so sánh chứng minh mô hình trộn tốt hơn mô hình riêng nguồn; cần README thử nghiệm riêng, không biến B15 thành quyết định đã được kiểm chứng.
EXP-095 và EXP-134 được chính tài liệu viện dẫn để cảnh báo khác biệt nguồn, nên không thể vừa giữ cảnh báo đó vừa ngầm hiểu rằng một model trộn sẽ tự xử lý được khác biệt. Pasted markdown(5).md

4. Các lỗi biên tập và tính nhất quán cần sửa
1. §0 còn ghi tóm tắt cũ: “ABRASION = khối pixel + DINOv2” trong khi §3b và B8 đã sửa thành C2, không DINOv2. Phải cập nhật để người đọc không lấy nhầm kết luận cũ.
2. B8 và §4b: ghi rõ các số gọi lớp là kết quả exploratory, phần lớn từ Hydro; không được diễn giải thành hiệu năng LineVue đã xác nhận.
3. B9: nêu rõ PREFILL là thử nghiệm có điều kiện theo từng nguồn, không chỉ theo tên lớp.
4. B13: đổi cách diễn đạt “Gold LineVue _14” thành “thử quy trình Gold v1 có hạn chế trên _14” để tránh hiểu nhầm.
5. §5: khi cập nhật README V4 v1.1, cần ghi cả các cờ độc lập và quy tắc không được gọi Gold là annotation-blind nếu người gán đã thấy đề xuất.
6. B15: ghi rõ thử nghiệm model trộn và kiểm tra khả năng đoán nguồn là nghiên cứu riêng, chưa được phép chạy chỉ vì đã duyệt kiến trúc.
5. Quyết định đề nghị
Phạm vi	Đề nghị
B1, B3, B5, B7, B10, B14	Duyệt
B6	Duyệt có giới hạn: _14 chỉ Gold v1 limited
B2, B4	Duyệt hướng, cần sửa quy tắc trước khi đóng Spec
B8, B9	Duyệt làm giả thuyết/thiết kế; chưa cấp quyền PREFILL sản xuất
B11	Duyệt hướng đo; chưa công nhận toàn bộ mask Hydro là Pixel GT
B12	Duyệt thiết kế đo anchoring; chỉ chạy trên mẫu A/B riêng
B13	Duyệt thứ tự công việc, không thay thế cổng QĐ109
B15	Duyệt hướng kho chung; chưa duyệt kết luận mô hình trộn tốt hơn

Quyết định cuối: APPROVE DIRECTION — REVISION REQUIRED BEFORE EXECUTION
Tôi chưa đề nghị ghi QĐ chính thức cho toàn bộ B1–B15 theo nguyên văn hiện tại. Có thể ghi nhận duyệt hướng kiến trúc và các nguyên tắc ở trên; sau đó sửa tài liệu thành v0.2 để trình duyệt các thay đổi có ảnh hưởng đến quy trình.
Điều kiện để chuyển sang duyệt thực thi
- [ ] Sửa B2, B4 để định nghĩa chính xác Gold independence và cách ghi prior exposure.
- [ ] Sửa B6 để _14 không bị dùng làm final acceptance.
- [ ] Sửa B8/B9 để tách bằng chứng Hydro và LineVue, tách discovery, mask và class calling.
- [ ] Sửa B11 về tư cách của Hydro legacy masks.
- [ ] Sửa B13 và §5 để tuân thủ QĐ109.
- [ ] Sửa tóm tắt §0 và B15 cho nhất quán.
- [ ] Tạo README riêng cho từng EXP; Andy duyệt README trước khi chạy.
Lưu ý: đây là kết luận thẩm định kỹ thuật của tôi dựa trên tài liệu được gửi, không phải xác nhận rằng Andy đã ban hành các QĐ mới. Khi có bản v0.2, tôi có thể cross-check lần cuối theo từng dòng B1–B15 trước khi trình duyệt.