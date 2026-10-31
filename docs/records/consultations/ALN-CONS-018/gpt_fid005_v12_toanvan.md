Cross-check cuối ALN-FID-005 v1.2
Văn bản được Andy phê duyệt — QĐ 44, 45, 46
 Chưa chứng minh code đã triển khai và vượt kiểm thử


Kết luận của tôi: APPROVE THE SPECIFICATION, WITH IMPLEMENTATION BLOCKERS.

Tôi đồng ý giữ FID-005 v1.2 làm hợp đồng được duyệt để bắt đầu triển khai. Ba câu 6–8 đã được đưa vào đúng hướng; Q1–Q3 vẫn là trạng thái chờ riêng, không bị quyết định thay Andy.

Nhưng có một số điểm kỹ thuật cần sửa hoặc làm rõ trước khi Claude tuyên bố 3a hoàn tất. Tôi phân biệt rõ:
- Lỗi hợp đồng: nội dung hiện tại có mâu thuẫn hoặc chưa xác định đủ.
- Điều kiện triển khai: văn bản có thể giữ nguyên, nhưng code/test phải chứng minh.
- Không phải blocker: vấn đề cần ghi nhận nhưng không buộc sửa luật đo hiện tại.

1. Những phần đã khóa đúng — không nên mở lại
Phần	Kết luận
Q1–Q3 FID-000	Đúng khi tách BLOCKED_PENDING_Q1/Q2/Q3; code không tự chọn
4 định danh	Đúng khi tách source_group_id, physical_unit_id, independence_cluster_id, image_content_id
MF8	Đúng khi ảnh cùng SHA có cùng image_content_id nhưng không gộp physical_unit_id
Ghép box	Đúng hướng: tối đa số cặp trước, tối đa tổng IoU sau
Bootstrap	Đúng khi resample theo cụm, paired giữa hai model, không rút bù
Ảnh trùng	Đúng khi vẫn tính từng frame và báo cáo trùng riêng
Ngưỡng 5%	Đúng khi để PROVISIONAL, không biến thành tiêu chuẩn đã có căn cứ
Provenance	Đúng khi phân biệt SCHEMA_VALID và LINEAGE_VERIFIED
run_exp	Đúng khi tạo lượt nguyên tử, không ghi đè, không tiếp tục lượt dở
FID-005 / Gold	Đúng khi nói rõ FID-005 không cấp quyền chạy trên Gold

Đặc biệt, QĐ 45 không đồng nghĩa Q1–Q3 đã được duyệt. FID-005 v1.2 vẫn phải giữ nguyên các trạng thái chờ đó.

2. Các điểm cần xử lý trước khi Claude code
P0-1
 Định danh ảnh chưa bảo đảm duy nhất
§3.1 định nghĩa:

frame_id = {domain}:{tên tệp không đuôi}

Quy tắc này có thể va chạm nếu hai video trong cùng một domain có cùng tên ảnh, ví dụ frame_001.jpg. D9 hiện chỉ kiểm tra trường hợp trùng tên giữa hai domain/cáp, chưa kiểm tra hai đường dẫn khác nhau trong cùng domain.

gt_id = {cáp}:{id} cũng cần chứng minh ID annotation gốc duy nhất trong phạm vi đó.

Yêu cầu sửa:
- frame_id phải dựa trên khóa nguồn duy nhất, tốt nhất là domain + relative_path_without_extension, hoặc ID ổn định tương đương.
- gt_id phải có namespace đủ để duy nhất toàn Dataset; nếu ID nguồn chỉ duy nhất trong một frame thì phải kèm frame_id.
- Thêm canary hai ảnh cùng tên, cùng domain, khác video/đường dẫn; không được ghi đè hoặc nhập nhầm.
- Thêm kiểm tra trùng gt_id trên toàn Dataset.
Không nên để lỗi định danh đến tận bước nối tệp chia mới phát hiện.
P0-2
 Bootstrap: cần khóa thêm quan hệ giữa cụm, tầng và ảnh trùng
Hợp đồng bootstrap hiện tại đã tốt hơn nhiều. Tuy nhiên, còn thiếu một điều kiện quan trọng:

Một independence_cluster_id phải có quy tắc rõ ràng khi liên quan đến nhiều tầng (strata).

Ví dụ: nếu một cụm có ảnh thuộc hai video khác nhau, không thể vừa giữ nguyên cụm, vừa rút độc lập trong từng tầng mà không định nghĩa cách xử lý. Cần một trong hai:
- Xác nhận mỗi cụm chỉ thuộc đúng một tầng; nếu vi phạm thì lỗi.
- Hoặc định nghĩa rõ thuật toán lấy mẫu cho cụm xuyên tầng.
Ngoài ra, 11 ảnh trùng nội dung của LineVue vẫn được tính từng frame trong metric chính là đúng. Nhưng cần kiểm tra chúng không bị bootstrap coi như các quan sát độc lập nếu quan hệ trùng nằm giữa nhiều cụm.

Đề nghị bổ sung:
1. Ảnh có cùng image_content_id phải được kiểm tra quan hệ với independence_cluster_id.
2. Nếu hai ảnh trùng nằm ở hai cụm khác nhau, phải báo lỗi hoặc có quy tắc xử lý được duyệt; không âm thầm xem chúng độc lập.
3. Việc này không đồng nghĩa gộp physical_unit_id, cũng không thay đổi cách đếm metric chính.
4. Với so sánh hai model, cùng một bộ chỉ số cụm được rút cho cả hai; nếu một model thiếu dự đoán ở cụm nào thì cụm đó vẫn phải được tính theo quy tắc tương ứng, không được bỏ riêng cho model đó.
P0-3
 MetricResult chưa thể hiện đầy đủ trạng thái KTC
§3.2 định nghĩa trạng thái metric là DEFINED / UNDEFINED, nhưng §3.2 phần bootstrap còn có INCONCLUSIVE khi KTC không tính được hoặc tỷ lệ lần lặp bị bỏ vượt ngưỡng.

Đây là hai loại trạng thái khác nhau:
- Điểm ước lượng có thể DEFINED.
- KTC của điểm đó có thể INCONCLUSIVE.
Nếu chỉ lưu DEFINED / UNDEFINED, người đọc report có thể nhầm rằng metric đã có KTC hợp lệ.

Cần bổ sung vào MetricResult:
Trường	Ý nghĩa
value_status	DEFINED / UNDEFINED
ci_status	DEFINED / INCONCLUSIVE / UNDEFINED
ci_reason	Lý do KTC không tính được
bootstrap_n_attempted	Số lần thử
bootstrap_n_valid	Số lần hợp lệ
bootstrap_n_invalid	Số lần bỏ
bootstrap_invalid_rate	Tỷ lệ bỏ

Không nhất thiết phải đổi tên các trường cũ nếu code đã có cấu trúc tương thích. Nhưng report và object phải phân biệt được điểm ước lượng với trạng thái KTC.

Về ngưỡng 5%: tôi đồng ý giữ đúng như v1.2: hơn 100/2.000 lần bỏ thì INCONCLUSIVE; đúng 100 lần chưa vượt ngưỡng. Không rút bù. Ngưỡng vẫn PROVISIONAL, không được diễn giải là chuẩn thống kê đã được chứng minh.
P0-4
 Chưa thống nhất tên và nghĩa của hash giữa FID-005 và FID-003
FID-005 dùng các tên:
- file_sha256: hash byte tệp.
- image_content_id: hash nội dung pixel.
- source_sha256: trong PR6, chưa thể hiện ngay tên trường này là hash byte hay hash pixel.
Trong khi FID-003 có manifest dẫn xuất với source_sha256, mask_sha256, output_sha256.

Đây là điểm dễ gây lỗi nghiêm trọng: một module kiểm tra hash byte, module khác lại hiểu là hash pixel.

Yêu cầu:
- Trong FID-005, định nghĩa rõ source_sha256 nếu phải giữ tên tương thích: đó là hash byte hay hash pixel.
- Trong FID-003, khi phiên bản sửa được duyệt, nên tách rõ source_file_sha256, source_pixel_sha256, output_file_sha256, output_pixel_sha256 nếu cần cả hai loại.
- mask_sha256 phải xác định hash trên bytes nào của mask.
- image_content_id phải sử dụng đúng một hàm canonical pixel hash đã khóa: quy định cách xử lý orientation, màu, alpha, bit depth, metadata và phiên bản decoder.
MF8 hiện kiểm tra hai tệp cùng SHA khác tên. Cần thêm hai đối chứng:
- Hai tệp khác byte nhưng giải mã ra pixel giống hệt → cùng image_content_id, khác file_sha256.
- Chỉ thay một pixel → image_content_id khác.
Thêm một kiểm tra nữa: file ảnh bị sửa sau khi manifest đã tạo nhưng manifest không đổi thì khi data hoặc prep nạp ảnh phải phát hiện hash lệch. MF12 chỉ kiểm manifest bị thay, chưa đủ để chứng minh nội dung ảnh vẫn đúng.
P0-5
 Chưa đủ căn cứ tái lập môi trường thư viện
§3 nói scipy, pycocotools được ghim theo tên gói vì không có __version__.

Tên gói không phải phiên bản được ghim.

Để tái lập kết quả ghép Hungarian và giải mã RLE, cần khóa phiên bản cài đặt thực tế, không phụ thuộc việc module có expose thuộc tính __version__ hay không.

Đề nghị:
- Ghim phiên bản chính xác trong lockfile.
- Lưu hash wheel/artifact hoặc bằng chứng môi trường cài đặt.
- Đưa phiên bản Python, NumPy, SciPy và pycocotools vào môi trường/config provenance.
- Kiểm tra cùng fixture trên hai tiến trình độc lập.
Điều này đặc biệt quan trọng vì §3.2 đang dựa vào hành vi của scipy.optimize.linear_sum_assignment để xử lý trường hợp hòa.

3. Các điểm cần làm rõ, nhưng không cần mở lại quyết định đã duyệt
P1-1. Q3 đang chờ: không được tính nhầm metric khung sạch
Tôi đồng ý giữ nguyên clean_status từ tệp chia và chưa tự quyết định cách dùng nó.

Nhưng cần viết rõ hơn: trước khi Q3 được Andy duyệt, các metric có mẫu số phụ thuộc vào cách phân loại CONFIRMED_CLEAN / UNKNOWN phải được đánh dấu chờ hoặc không tính.

Không được dùng một mẫu số tạm rồi phát hành như kết quả hợp lệ.

Điều này không cản các metric khác không phụ thuộc Q3.
P1-2. Thuật toán ghép box: đúng, nhưng phải khóa môi trường tie-break
Phần chứng minh:
\[
W_{ij} =
\begin{cases}
N + IoU_{ij}, & IoU_{ij} \ge 0.5 - 10^{-9}\\
0, & \text{ngược lại}
\end{cases}
\]

với \(N=\min(P,G)+1\), là hợp lý để ưu tiên số cặp hợp lệ rồi mới ưu tiên tổng IoU.

Tôi đồng ý với việc không hứa tie-break từ điển. Tuy nhiên:
- Phải ghim chính xác phiên bản SciPy.
- Phải kiểm tra cùng đầu vào và cùng phiên bản cho kết quả giống nhau qua nhiều tiến trình.
- S7 nên kiểm tra cả đảo thứ tự đầu vào lẫn chạy lại độc lập.
- S16 nên tiếp tục đối chiếu số cặp với thuật toán matching cực đại và tổng IoU với vét cạn trên ma trận nhỏ.
Một lưu ý: match(..., iou=0.5) có tham số IoU, nên đường chấm chính thức phải bảo đảm không thể âm thầm truyền iou=0.3. Có thể giữ tham số cho diagnostic, nhưng official scoring phải khóa theo FID-000 và từ chối cấu hình khác.
P1-3. Phân loại 82 canary đang hơi rộng
§5 nói tất cả mã đều là canary âm, trừ đối chứng hoặc PASS. Nhưng có một số ca là kiểm tra bất biến hoặc hành vi hợp lệ, không phải dữ liệu sai:
- D1: nhóm lỗi không bị tách theo mặt.
- D6: ID không đổi khi đảo thứ tự đọc.
- MF7: build lại cùng dữ liệu cho cùng kết quả.
- S7: kết quả ổn định khi đảo thứ tự đầu vào.
Đề nghị phân loại từng ca thành:
1. NEGATIVE: đầu vào hoặc thao tác cố ý sai, phải bị từ chối.
2. POSITIVE: đầu vào đúng, phải được chấp nhận.
3. INVARIANT: thay đổi thứ tự hoặc môi trường không được làm thay đổi kết quả.
4. MUTATION: cố ý sửa code, test phải phát hiện đúng lỗi.
T3 mutation vẫn là một cổng riêng. Không nên gọi tất cả 82 ca là canary âm nếu nội dung thực tế không phải vậy.
P1-4. T2 đang có một câu hơi quá rộng
Cụm “đợt 3a-1 đủ cho mọi con số” chưa chính xác vì Q1–Q3 vẫn đang chờ.

Nên đổi thành:
Đợt 3a-1 cung cấp đủ nền tảng cho các phép đo không phụ thuộc quyết định Q1–Q3. Những metric phụ thuộc Q1–Q3 phải giữ trạng thái BLOCKED_PENDING_Q cho đến khi Andy duyệt và hợp đồng FID-000 được cập nhật.

Đồng thời, §2 đang ghi “Làm ngay (sau khi duyệt v1.1)”, trong khi văn bản hiện tại là v1.2 đã được QĐ46 duyệt. Nên cập nhật thành “theo FID-005 v1.2 đã duyệt” để tránh người triển khai đọc nhầm phiên bản.

4. Cross-check với FID-003 và FID-006
Đây là phần tôi muốn Claude đặc biệt cẩn thận.
Quan hệ	Yêu cầu
FID-005 → FID-003	prep chỉ nhận mask có trạng thái hợp lệ, đúng ảnh nguồn, đúng hash; không tự tạo mask
FID-003 → FID-005	Manifest dẫn xuất phải dùng đúng schema provenance và hash, không tự định nghĩa một hệ manifest riêng
FID-005 → FID-006	preflight phải dùng giao diện đã có; không xây một cơ chế guard song song
FID-006 → FID-005	H1–H3 phải kiểm tra ancestry, nội dung thực và fold; LINEAGE_VERIFIED không tự động đồng nghĩa an toàn Gold
FID-005 → EXP-004	FID-005 không cấp quyền Gold; mọi quyền đọc/chấm Gold vẫn theo campaign và guard riêng

Có hai điểm tôi không cho phép Claude tự tuyên bố đã xong:

Thứ nhất — LINEAGE_VERIFIED. Nó chỉ có nghĩa các kiểm tra lineage mà hợp đồng yêu cầu đã qua. Không được suy ra rằng mọi đường dẫn dữ liệu, cache, resume, import, notebook đều không thể đưa Gold vào train.

Thứ hai — preflight. FID-005 ghi đúng rằng giao diện có sẵn không chứng minh H1–H3 đã được vá. Do đó, không được dùng việc gọi preflight() thành công làm bằng chứng R20 đã ENFORCED nếu chưa chứng minh các entry point thực tế đều được bảo vệ.

Tôi chỉ có nội dung FID-005 v1.2 và các điều kiện FID-003/FID-006 được dẫn chiếu trong hồ sơ hiện có; không có toàn văn FID-006 v0.4 và toàn bộ code hiện tại để xác nhận các bản vá đã thực sự tồn tại. Vì vậy, đây là cross-check hợp đồng và tính nhất quán, không phải chứng nhận code.

5. Quyết định cuối cùng đề xuất cho Claude
ALN-FID-005 v1.2
Văn bản
APPROVED — QĐ46

Hướng triển khai
ĐỒNG Ý

Bắt đầu code
Sau khi xử lý P0


Không sửa lại các quyết định đã được Andy duyệt. Các điểm P0 ở trên là yêu cầu làm rõ hợp đồng kỹ thuật và bổ sung kiểm thử, không phải lý do đảo ngược QĐ44–46.

Thứ tự tôi đề nghị Claude thực hiện:
1. Chốt khóa frame_id, gt_id và canonical pixel hash.
2. Chốt schema MetricResult để phân biệt trạng thái điểm và KTC.
3. Chốt quan hệ independence_cluster_id với strata và ảnh trùng.
4. Chốt tên hash và cách kiểm tra lại ảnh khi nạp.
5. Ghim chính xác môi trường thư viện.
6. Phân loại lại 82 canary; bổ sung các ca còn thiếu.
7. Viết test đỏ trước, rồi mới triển khai từng module.
8. Chạy T1–T7; thiếu dữ liệu Hydro thì SKIPPED_NO_DATA, không được ghi DONE.
Kết luận: FID-005 v1.2 đã đủ tốt để làm hợp đồng nền được duyệt. Nhưng Claude không nên lấy trạng thái APPROVED của tài liệu làm lý do bỏ qua các P0 trên, cũng không được ghi FID-005 IMPLEMENTED/VERIFIED chỉ vì code đã được tạo và test thông thường chạy xanh.

Bước tiếp theo hữu ích nhất là tôi có thể chuyển các P0/P1 này thành một patch list có mã yêu cầu, vị trí sửa trong FID-005, canary cần thêm và điều kiện nghiệm thu để Claude thực hiện mà không phải viết lại toàn bộ FID.