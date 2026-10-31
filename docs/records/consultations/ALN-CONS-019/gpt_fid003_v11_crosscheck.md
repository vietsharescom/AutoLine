Cross-check ALN-FID-003 v1.1 với FID-005 v1.0 và FID-006 v0.4 — trước khi code
FID-003 v1.1: DRAFT — chưa thay thế v1.0
 Chưa nên bắt đầu code nguyên trạng


Kết luận chuyên môn: hướng thiết kế đúng, nhưng FID-003 v1.1 hiện chưa đủ chặt để bảo đảm mục tiêu quan trọng nhất: loại nền mà không làm mất lỗi. Tôi thấy có các điểm phải sửa trước khi giao code, đặc biệt ở ba lớp:
1. Chất lượng mask: cách tạo mask có thể bỏ sót sợi chìa, lỗi sát biên hoặc lỗi có màu gần màu nền.
2. Đánh giá bảo toàn lỗi: T2a–T2c chưa đủ chứng minh vùng lỗi được giữ nguyên; việc loại REVIEW/FAIL còn có nguy cơ tạo thiên lệch dữ liệu.
3. Dòng dõi và kiểm soát Gold: §3.5b đi đúng hướng FID-006, nhưng chưa khóa đủ điều kiện để FID-006 xác minh được mọi phép biến đổi và ngăn Gold lọt vào train.
Tôi sẽ không đề xuất viết lại toàn bộ FID. Cần giữ những quyết định đã được Andy duyệt ở QĐ 41, đồng thời sửa phần v1.1 đang DRAFT và bổ sung các điều kiện giao tiếp giữa ba FID.
1. P0 — Những vấn đề có thể làm mất lỗi hoặc làm sai kết luận
P0-1. Thuật toán tạo M_core có nguy cơ loại nhầm lỗi nằm ngoài thành phần lớn nhất
§3.2 Hydro:
1. Tạo mặt nạ không xanh trên phần ảnh phía trên dải.
2. Khép dọc để lấp rãnh sợi.
3. Chọn thành phần lớn nhất làm M_core.
Điểm nguy hiểm nằm ở bước 3.

Thành phần lớn nhất không đồng nghĩa với toàn bộ thân cáp. Một lỗi có thể làm sợi đứt, tách, chìa hoặc biến dạng khiến vùng đó không còn kết nối với thành phần chính. Nếu thuật toán chỉ giữ thành phần lớn nhất, chính phần hình ảnh cần nhận diện có thể bị phân loại thành nền.

Đây là vấn đề trực tiếp với mục tiêu Andy đã chốt: giữ sợi chìa, kể cả khi còn sót một ít nền.

N1 và N2 mới kiểm tra hai tình huống sợi chìa đơn giản. Chúng chưa đủ để chứng minh thuật toán không loại bỏ:
- Sợi đứt khỏi thân cáp.
- Sợi chìa cách thân cáp một khoảng lớn hơn dự kiến.
- Sợi bị che khuất một phần.
- Sợi mảnh có màu gần nền xanh.
- Sợi nằm gần thước.
- Sợi xuất hiện ở vùng cáp phình hoặc đường biên cong.
Đề nghị sửa §3.2:

Không định nghĩa M_core là toàn bộ vùng được giữ. Thành phần lớn nhất chỉ được dùng để tạo một ứng viên M_core_candidate.

Sau đó cần có bước phân loại những thành phần còn lại:
- Thành phần được xác nhận thuộc cáp → M_ext.
- Thành phần có khả năng là sợi lỗi nhưng chưa đủ bằng chứng → U.
- Chỉ thành phần được xác nhận là nền hoặc thước mới được đưa vào BG.
Không được chuyển thành phần nhỏ sang BG chỉ vì nó không thuộc thành phần lớn nhất.

Cần thêm canary cho sợi đứt/tách hẳn khỏi thân cáp, không chỉ sợi chìa tách rời nhẹ.

P0
 Không được để phép chọn thành phần lớn nhất trở thành quy tắc loại bỏ phần còn lại.
P0-2. Quy tắc màu xanh có thể xóa thông tin lỗi thật trên cáp
§3.3 quy định điểm ảnh xanh sát mép mask có thể chuyển thành BG, nhưng không áp dụng luật màu trong thân cáp.

N6 kiểm tra một điểm xanh nằm trong thân cáp không đổi. Đây là canary cần thiết, nhưng chưa đủ.

Có một trường hợp quan trọng: lỗi hoặc dấu hiệu lỗi nằm sát biên cáp, nơi thuật toán đang dùng màu để phân biệt nền.

Khi đó, một điểm ảnh xanh có thể là:
- Nền hoặc dải xanh.
- Ánh xanh hắt lên bề mặt cáp.
- Màu thật của cáp.
- Vùng ảnh lỗi cần giữ.
Nếu chỉ dùng màu và khoảng cách đến mép mask, hệ thống có thể tô nhầm thông tin thị giác thật.

Điều này còn liên quan đến R14 trong RPT-007: màu xanh/marker trên Hydro có thể chứa thông tin liên quan đến lỗi. FID-003 đã quyết định không khảo sát thêm R14 theo QĐ 36; vì vậy không được diễn giải luật màu của FID-003 thành bằng chứng rằng mọi điểm xanh ngoài thân cáp đều vô hại.

Đề nghị:
- Luật màu chỉ tạo ứng viên BG, không tự động chứng minh đó là nền.
- Nếu vùng màu xanh nằm sát vùng có khả năng là sợi, lỗi hoặc annotation box, chuyển sang U hoặc REVIEW.
- Bổ sung canary cho điểm xanh ở biên cáp, điểm xanh nằm trong vùng lỗi và ánh xanh hắt lên cáp.
- Không thay đổi pixel thuộc M_core, M_ext, U — yêu cầu T3b vẫn giữ nguyên.
Tôi không đề nghị mở lại khảo sát R14. Tôi đề nghị giữ giới hạn của bằng chứng hiện có: chưa khảo sát thêm thì không được dùng màu xanh làm căn cứ xóa không điều kiện.
P0-3. T2a–T2c chưa chứng minh được lỗi thực sự được bảo toàn
Đây là điểm quan trọng nhất trong phần nghiệm thu.

FID-003 đã đúng khi bỏ cổng tỷ lệ tâm box 99,5%/98%. Tài liệu cũng đã nhận ra tâm box không đủ chứng minh giữ lỗi.

Nhưng T2a–T2c hiện vẫn có khoảng trống:
Tiêu chí	Đo được gì	Chưa chứng minh được gì
T2a — tâm box trong vùng giữ	Tâm box có nằm trong vùng giữ không	Phần lỗi thật có còn nguyên không
T2b — diện tích box được giữ	Bao nhiêu diện tích hình chữ nhật box còn lại	Pixel lỗi nằm ở đâu trong box
T2c — xem box dưới 50% và mẫu 50–90%	Một số trường hợp mask làm mất nhiều diện tích box	Trường hợp box giữ 90–100% nhưng phần lỗi thật bị tô

Ví dụ: box có diện tích 100 px². Mask giữ 95 px², nhưng 5 px² bị tô chính là sợi đứt cần phát hiện. T2a và T2b có thể vẫn cho kết quả tốt, trong khi lỗi quan trọng đã mất.

Đề nghị bổ sung T2d — kiểm tra vùng lỗi thực tế bị tô:
- Xác định các box giao với BG.
- Ghi tỷ lệ box nằm trong vùng giữ, tỷ lệ box nằm trong BG và phần giao với U.
- Kiểm tra bằng mắt mọi trường hợp có giao với BG, không chỉ box giữ dưới 50%.
- Ưu tiên xem các lớp broken strand, lỗi sát biên, sợi chìa và lỗi có diện tích nhỏ.
- Ghi riêng số trường hợp không thể kết luận vì annotation chỉ có box, không có pixel-level GT.
Không được biến T2d thành một tỷ lệ phần trăm chấp nhận mất lỗi. Với mục tiêu hiện tại, một trường hợp nhìn thấy lỗi bị tô cũng phải sửa mask, theo nguyên tắc T2c đã chốt.

Cần giữ phân biệt: box giao với BG là tín hiệu cần kiểm tra, không tự động chứng minh lỗi đã mất; nhưng box không giao với BG cũng không tự động chứng minh lỗi được giữ.
P0-4. Loại REVIEW/FAIL khỏi train có thể làm dữ liệu train bị thiên lệch
§3.4 quy định:
- PASS: được sử dụng.
- REVIEW/FAIL: không vào train và VLM chính thức.
- Không dùng ảnh gốc thay thế.
Tôi đồng ý với việc không đưa ảnh mask hỏng vào train. Nhưng cần xem một rủi ro khác.

Nếu các ảnh REVIEW/FAIL tập trung ở:
- broken strand;
- lỗi sát biên;
- sợi chìa;
- cáp phình;
- thước gần cáp;
thì tập train PASS sẽ thiếu chính những tình huống khó mà model cần học.

Ví dụ, nếu mask thường xuyên FAIL ở các ảnh có broken strand, model được train trên PASS có thể đạt chỉ số đẹp nhưng khả năng nhận diện broken strand trong thực tế lại giảm.

Đề nghị bổ sung báo cáo loại trừ dữ liệu:
Trường cần báo	Đơn vị
Số ảnh PASS / REVIEW / FAIL	Ảnh
Số GT bị ảnh hưởng bởi REVIEW / FAIL	Box / nhóm / lớp
Tỷ lệ ảnh bị loại theo lớp	Ảnh
Tỷ lệ group-class bị loại hoàn toàn	Group-class
Phân bố theo cable / pass	Ảnh và group
Lý do REVIEW / FAIL	Mã lỗi

Không tự chuyển REVIEW thành PASS để tăng dữ liệu. Không dùng ảnh RAW thay thế trong nhánh chính thức. Nhưng phải biết những loại lỗi nào đang bị loại khỏi dữ liệu huấn luyện.

Nếu một group-class bị loại hoàn toàn, phải báo để Andy quyết định, không âm thầm coi tập còn lại là đại diện.

2. P0 — Dòng dõi FID-003 phải khớp chính xác FID-006
§3.5b là phần cải thiện quan trọng nhất của v1.1. Nó đã xử lý đúng các vấn đề từng nêu trong phản biện FID-006: một parent, dựng lại, mask gắn với ảnh gốc, kế thừa vai trò và đăng ký điểm tạo dẫn xuất.

Tuy nhiên, có một số chỗ cần khóa thêm để FID-006 không phải đoán ý nghĩa dữ liệu.
P0-5. parent_image_id duy nhất nhưng mask cũng là đầu vào của phép biến đổi
§3.5b yêu cầu đúng một parent cho mỗi ảnh dẫn xuất. Đồng thời, phép dựng lại sử dụng:

parent image + mask + transformation → output

Vậy mask là gì trong đồ thị lineage?

Nếu mask là một artefact được tạo từ parent, nó có hash và phương pháp tạo riêng. Nó phải được xác minh là mask của đúng parent. Nhưng hiện tại FID-003 chỉ có mask_id, mask_sha256, source_sha256 và thông tin phương pháp.

Đề nghị phân biệt rõ:
- parent_image_id: đúng một ảnh nguồn trực tiếp.
- mask_id: artefact đầu vào của phép biến đổi, không phải ảnh parent thứ hai.
- mask_source_image_id: ảnh mà mask được tạo từ đó; phải bằng parent_image_id.
- mask_source_sha256: hash ảnh nguồn mà mask tham chiếu.
- mask_sha256: hash nội dung mask thực tế.
- transformation_id và transformation_config_hash: định nghĩa phép biến đổi và cấu hình chính xác.
Nếu mask được tạo từ ảnh dẫn xuất trước đó, quan hệ này phải truy ngược được đến ảnh gốc. Không được chỉ kiểm tra mask_source_sha256 có định dạng hợp lệ.

Điều này giữ nguyên nguyên tắc một ảnh parent, nhưng không bỏ qua nguồn gốc của artefact mask.
P0-6. “Dựng lại cùng từng byte” chưa đủ cụ thể để hai môi trường cho cùng kết quả
§3.5b yêu cầu:
Cùng parent + mask + transformation → cùng từng byte output_sha256.

Đây là tiêu chuẩn tốt. Nhưng chỉ ghi phiên bản thư viện trong processor_config_hash chưa đủ để tái lập byte-level một cách chắc chắn.

Cần khóa các yếu tố tạo file đầu ra:
- Phiên bản decoder và encoder.
- Color mode, bit depth và channel order.
- Thứ tự xử lý pixel.
- Tham số PNG compression.
- Metadata có được giữ hay loại bỏ.
- Quy tắc ghi chunk và metadata.
- Phiên bản thuật toán, tham số và quy tắc xử lý ảnh lỗi.
- Quy tắc chuẩn hóa dữ liệu đầu vào trước khi xử lý.
Nếu cùng ảnh pixel nhưng PNG encoder ghi metadata khác nhau, file SHA có thể khác. Nếu encoder không được khóa, T7 có thể thất bại dù thuật toán mask giống nhau.

Đề nghị thêm serialization_contract:

Một cấu hình bất biến, có hash, quy định cách mã hóa output. Output được kiểm tra sau khi ghi file; không được lấy hash trước khi hoàn tất ghi và kiểm tra lại.

T7 nên chạy:
1. Hai tiến trình độc lập.
2. Cùng parent, mask, transformation và serialization contract.
3. So sánh output SHA-256.
4. Đọc lại output và xác nhận pixel đúng với kết quả mong đợi.
5. Kiểm tra metadata/chunk theo contract.
Hai tiến trình trên cùng máy là kiểm tra cần thiết, nhưng không chứng minh khả năng tái lập trên mọi hệ điều hành hoặc phiên bản môi trường. FID nên giới hạn tuyên bố ở môi trường đã khóa.
P0-7. transformation hiện là tên ghép, chưa đủ để tái dựng một phép biến đổi
§3.5 ghi:

transformation = normalize_version + processor_config_hash

Nhưng phép biến đổi cần một danh mục được khai báo. Nếu chỉ lưu tên phiên bản và hash cấu hình, FID-006 phải có cách tra ra nội dung cấu hình thực tế.

Đề nghị danh mục transformation phải có:
- transformation_id bất biến.
- normalize_version.
- Cấu hình đầy đủ hoặc tham chiếu đến cấu hình bất biến.
- processor_config_hash.
- serialization_contract_hash.
- Phiên bản code thực thi.
- Thư viện phụ thuộc và phiên bản.
- Quy tắc đầu vào/đầu ra.
- Trạng thái được phép sử dụng.
Một transformation_id đã được dùng để tạo dữ liệu không được sửa nội dung tại chỗ. Thay đổi cấu hình phải tạo ID/version mới.

Quan trọng: FID-006 phải xác minh transformation thuộc danh mục được phép và dựng lại theo chính nội dung cấu hình đó, không chỉ kiểm tra tên có tồn tại trong YAML.
P0-8. Kế thừa usage và fold phải được FID-006 tính lại, không tin trường ghi sẵn
§3.5b viết:
usage / vai trò kế thừa từ ảnh gốc, không khai lại.

Đây là quyết định đúng. Nhưng câu tiếp theo cần rõ hơn: ai là cơ quan quyết định vai trò của ảnh dẫn xuất?

FID-006 phải truy lineage về parent/root và xác định:
- Gold → mọi dẫn xuất vẫn là Gold.
- Ảnh thuộc fold chấm → mọi dẫn xuất vẫn thuộc fold chấm.
- Ảnh thuộc fold train → dẫn xuất không thể tự đổi thành calibration hoặc development.
- Parent có lineage không xác minh được → dẫn xuất không được nhận vai trò sạch.
- Parent có nhiều nguồn hoặc có ancestry không rõ → INCONCLUSIVE/từ chối.
Trường role/usage có thể được materialize trong manifest để tra cứu nhanh, nhưng phải được FID-006 đối chiếu với parent và split lock. Không được tin giá trị đó chỉ vì manifest được ký hoặc hash đúng.

Điểm này nối trực tiếp với H1–H3 của FID-006: phải kiểm tra toàn bộ ancestry, hash thật và fold thực tế, không chỉ parent trực tiếp.
P0-9. Gold được tạo mask để chấm: phải tách quyền tạo dẫn xuất khỏi quyền dùng dữ liệu
§3.2 có một câu đặc biệt quan trọng:
Video gold LineVue: tạo mask cho chấm, không dùng để chỉnh thuật toán.

Tôi đồng ý với ý định: mask là bước tiền xử lý để chuẩn bị ảnh cho scoring, không phải dùng Gold để tune thuật toán.

Nhưng cần phân biệt ba quyền:
Hoạt động	Gold LineVue
Tạo mask bằng cấu hình đã khóa trước	Có thể cho phép theo campaign
Xem kết quả mask rồi sửa thuật toán, prompt, màu, ngưỡng	Cấm
Đưa ảnh dẫn xuất Gold vào train	Cấm

Vấn đề là FID-003 hiện nói “tạo mask cho chấm” nhưng chưa ràng buộc chặt với read_for_scoring() và campaign lock của FID-006.

Đề nghị thêm điều kiện:
- Gold chỉ được xử lý theo một scoring_campaign_id đã được FID-006 cấp quyền.
- Trước khi đọc ảnh Gold, phải khóa normalize_version, transformation config, mask model revision, prompt hash, màu nền, serialization contract và scoring config.
- Không được xem ảnh Gold rồi sửa mask hoặc cấu hình trong cùng campaign.
- Nếu phát hiện lỗi mask cần sửa, tạo một version/campaign mới theo quy trình được FID-006 cho phép; không âm thầm chạy lại Gold để tìm cấu hình tốt hơn.
- Output vẫn mang Gold ancestry và không được vào train, calibration, prompt/anchor generation hay model selection.
Một điểm nữa: FID-003 v1.1 nói LineVue làm sau, trong khi §3.2 lại cho phép tạo mask trên Gold LineVue để chấm. Hai điều này cần được tách rõ:
- LineVue preprocessing cho train: chưa triển khai trong giai đoạn Hydro.
- Gold preprocessing phục vụ scoring: chỉ là đường xử lý riêng, được campaign khóa và FID-006 quản lý.
Nếu không tách, người triển khai có thể hiểu nhầm rằng LineVue chưa đến giai đoạn chuẩn hóa nhưng Gold vẫn được xử lý tự do.

3. P1 — Cross-check trực tiếp với FID-005 v1.0
FID-005 đã APPROVED theo QĐ 44. FID-003 không nên tạo một hệ thống manifest, hash hay provenance riêng khác hợp đồng FID-005.
Hợp đồng FID-005	FID-003 v1.1	Việc cần khóa
Frame.source_sha256	source_sha256	Xác định rõ đây là SHA-256 của file gốc, không phải pixel hash
manifest	write_manifest(kind="derived")	Dùng cùng schema và API; không tự tạo một format manifest riêng
provenance hai tầng	parent_image_id, mask, transformation	Tạo đủ dữ liệu để FID-005/006 kiểm tra hash và lineage
prep chỉ nhận mask hợp lệ	PASS/REVIEW/FAIL	Dùng đúng status trong manifest, không tự suy diễn
PR6 — mask đúng ảnh nguồn	mask_source_sha256	Kiểm tra hash thật của ảnh parent và mask, không chỉ so trường khai báo
run_exp bất biến	transformation/config hash	Run phải lưu hash phiên bản normalize và các đầu vào thực tế
MetricResult và scoring config	box giữ nguyên tọa độ	box_transform=identity phải được kiểm tra bằng dữ liệu, không chỉ ghi metadata

3.1. Cần thống nhất loại hash
Tôi đề nghị FID-003 và FID-005 dùng quy ước sau:
Trường	Nội dung
source_file_sha256	Hash byte của ảnh gốc
source_pixel_sha256	Hash pixel sau decode theo một quy ước chuẩn hóa được khóa
mask_sha256	Hash byte của file mask
output_file_sha256	Hash byte của ảnh dẫn xuất
output_pixel_sha256	Hash pixel của ảnh dẫn xuất
processor_config_hash	Hash cấu hình xử lý
transformation_config_hash	Hash đầy đủ định nghĩa phép biến đổi

Không dùng source_sha256 cho cả hash file và hash pixel.

Lý do: FID-006 cần phát hiện ảnh bị re-encode, crop, resize, đổi màu hoặc thay đổi pixel. Hash file và hash pixel có ý nghĩa khác nhau. Hash trùng cũng không thay thế việc xác minh lineage.
3.2. Không sao chép nhãn là đúng, nhưng phải bảo toàn liên kết annotation
§3.5 ghi “Nhãn không sao chép”.

Tôi đồng ý: không tạo một bản nhãn độc lập không truy được nguồn. Tuy nhiên, train và scoring vẫn phải biết ảnh dẫn xuất sử dụng annotation nào.

Cần quy định:
- Annotation giữ gt_id nguồn.
- Dẫn xuất có liên kết tới annotation manifest/version nguồn.
- box_transform=identity được kiểm tra thực tế.
- taxonomy_version, annotation_policy_version, muc, box_method được giữ nguyên qua quan hệ tham chiếu.
- Nếu annotation nguồn thay đổi, dẫn xuất cũ không tự nhận là đang dùng annotation mới.
Điều này đặc biệt quan trọng vì FID-005 có gold_version chứa phương pháp box, hash nhãn và hash split. Không thể chỉ bảo toàn pixel mà bỏ mất ngữ nghĩa annotation.
3.3. prep không được bỏ qua status hoặc tạo ảnh fallback
FID-005 PR2/PR5 yêu cầu allow_degraded chỉ dùng cho diagnostic_only và từ chối mask REVIEW/FAIL.

FID-003 §3.4 tương thích với điều này. Nhưng nên khóa hành vi cụ thể:
- PASS: có thể tiếp tục nếu tất cả kiểm tra hash, lineage và usage đều hợp lệ.
- REVIEW: từ chối train/VLM official; có thể đưa vào audit riêng.
- FAIL: từ chối train/VLM official.
- Thiếu status: từ chối.
- Không tìm được mask: từ chối.
- Mask có hash không khớp: từ chối.
- Ảnh gốc thay thế ảnh dẫn xuất: từ chối.
Không được có nhánh “mask lỗi thì dùng ảnh gốc” trong prep, cache hoặc data loader.

4. Cross-check với FID-006 — những chỗ FID-003 phải cung cấp bằng chứng
FID-006 là lớp kiểm soát quyền sử dụng dữ liệu, không chỉ là nơi kiểm tra manifest. FID-003 tạo dẫn xuất nên phải cung cấp đủ bằng chứng để FID-006 xác minh.
FID-006 cần kiểm	FID-003 phải cung cấp	Đánh giá
H1 — full ancestry	Parent duy nhất, lineage của parent, mask source, transformation	Cần khóa thêm truy toàn bộ ancestry
H2 — hash và nội dung thật	File SHA, pixel SHA, mask SHA, output SHA	Cần phân biệt hash và kiểm tra file thật
H3 — fold/drop IDs	Vai trò kế thừa từ parent/split lock	Đúng hướng, phải để FID-006 tính lại
L3/R20 — Gold ancestry	Gold ancestry không mất khi dẫn xuất	Đã ghi đúng nguyên tắc, cần campaign lock
F7 — kế thừa vai trò	Fold/role/usage kế thừa	Không tin trường khai báo
L18 — status manifest	PASS/REVIEW/FAIL	Đúng hướng, thiếu status phải fail closed
guard_points.yaml	Điểm tạo dẫn xuất đăng ký	Phải có API/CLI thực tế và mutation test
GatePass	Không liên quan trực tiếp đến tạo mask, nhưng liên quan train	FID-003 không tự cấp quyền train

4.1. guard_points.yaml không thể chỉ là danh sách tên
§3.5b yêu cầu ghi manifest qua điểm vào tạo dẫn xuất đã đăng ký. Điều này tốt, nhưng cần kiểm tra điểm vào thực tế.

Tối thiểu phải liệt kê:
- Hàm Python tạo ảnh dẫn xuất.
- CLI tạo ảnh dẫn xuất.
- Batch processing.
- Notebook hoặc script vận hành nếu được phép chạy.
- Cơ chế retry/resume.
- Cơ chế cache/load lại output.
- Đường tạo lại manifest.
Nếu một script khác có thể ghi trực tiếp vào data/derived mà không qua guard, quy tắc này chưa được enforce.

Canary N23 chỉ kiểm tra hai tiến trình ghi cùng manifest; nó không chứng minh mọi đường tạo dẫn xuất đều qua guard.
4.2. Chưa đủ để tuyên bố R20 được ENFORCED
N15 nói dẫn xuất Gold vào train phải bị FID-006 chặn. Đúng.

Nhưng cần tránh một cách hiểu nguy hiểm: N15 PASS không có nghĩa toàn bộ R20 đã được bảo vệ.

Để bảo vệ R20, FID-006 còn phải:
- Truy ancestry tới root.
- Không tin source_video do record tự khai.
- Không tin usage do record tự khai.
- Kiểm tra nội dung file thực tế.
- Kiểm tra các đường train, cache, resume, import và prep.
- Kiểm tra GatePass ở điểm thực sự gọi training.
- Không cho phép một đường code khác bỏ qua GatePass.
Đây chính là những điểm còn lại từ phản biện FID-006 trước đó. FID-003 v1.1 giúp tạo lineage, nhưng không tự chứng minh enforcement.
4.3. Cần phân biệt ba trạng thái của Gold-derived output
Đề nghị FID-003/FID-006 thống nhất:
1. DERIVED_GOLD: ảnh dẫn xuất có Gold ancestor.
2. SCORING_AUTHORIZED: ảnh được phép sử dụng trong một campaign chấm cụ thể.
3. TRAIN_BLOCKED: ảnh không được dùng để train, kể cả khi output PASS và dựng lại đúng.
Không được suy từ PASS thành SCORING_AUTHORIZED hoặc TRAIN_ALLOWED.

PASS chỉ nói chất lượng mask đạt điều kiện của FID-003; nó không cấp quyền sử dụng dữ liệu.

5. Cross-check T1–T8 và N1–N23: còn thiếu canary nào?
Bộ test hiện tại đã tốt hơn v1.0, nhưng có một số canary đang kiểm tra kết quả quá đơn giản so với rủi ro thực tế.
Mã	Đánh giá	Bổ sung cần thiết
N1–N2	Chưa đủ	Sợi đứt hoàn toàn, sợi mảnh, sợi cách thân cáp xa
N3–N4	Đúng hướng	Thước giao với vùng sợi lỗi; thước sát biên nhưng không phải nền
N5–N6	Chưa đủ	Màu xanh ở biên cáp, màu xanh thuộc lỗi, ánh xanh hắt lên cáp
N7	Chưa đủ	Mask nhỏ nhưng chứa lỗi thật; mask lớn nhưng vẫn che mất lỗi
N8	Đúng	Thêm kiểm tra cache và resume
N9	Đúng	Kiểm tra mọi ảnh đều qua cùng một policy, không chỉ nhánh có thước
N10–N12	Đúng hướng	Kiểm tra hash file thật, manifest thật và đường ghi trực tiếp
N13	Chưa đủ	Thay box annotation nguồn, kiểm tra annotation lineage
N14	Đúng hướng	Kiểm tra cả nhãn giả từ cache hoặc intermediate artifact
N15	Chưa đủ	Gold qua nhiều tầng dẫn xuất; Gold bị đổi tên/đổi source_video; Gold qua cache/resume
N16	Đúng	Bổ sung ảnh thường có lỗi nhỏ sát biên
N17	Chưa đủ	Cùng môi trường đã khóa; kiểm cả pixel và file SHA
N18	Chưa đủ	Parent khác nhưng trùng pixel; parent đúng nhưng mask sai
N19	Đúng	Kiểm cả hai parent giả khai trong metadata
N20	Đúng hướng	Kiểm role inheritance nhiều tầng, fold và drop IDs
N21	Đúng	Sửa mask sau khi tạo; mask hash đúng format nhưng sai nội dung
N22	Đúng	Transformation ID tồn tại nhưng config hash không khớp
N23	Chưa đủ	Hai tiến trình cùng tạo cùng ảnh; một tiến trình crash giữa ghi; manifest bị thay giữa lúc ghi và commit

Các canary nên bổ sung
Tôi đề nghị bổ sung N24–N34. Không cần đánh số lại N1–N23.
Mã	Phá thử	Kết quả bắt buộc
N24	Sợi lỗi tách hoàn toàn khỏi thân cáp	Không tự chuyển sang BG; giữ U hoặc M_ext theo quy tắc đã xác nhận
N25	Điểm màu xanh thuộc vùng lỗi sát biên	Không tự tô; chuyển U/REVIEW nếu chưa phân loại chắc chắn
N26	Box giữ 95% nhưng phần lỗi nhìn thấy bị tô	T2d phát hiện và từ chối nghiệm thu
N27	Mask đúng kích thước nhưng mask source là ảnh khác	Từ chối
N28	Đổi PNG encoder/serialization config	Hash transformation khác; không nhận là cùng phép biến đổi
N29	Cùng pixel nhưng metadata output khác	File hash khác; pixel hash được báo riêng
N30	Gold dẫn xuất qua 2–3 tầng	Root vẫn xác định là Gold; train bị chặn
N31	Gold được gán usage=development trong manifest con	FID-006 từ chối dựa trên ancestry
N32	Đổi fold/drop ID của ảnh dẫn xuất	FID-006 từ chối
N33	Ghi trực tiếp vào thư mục derived không qua điểm vào đăng ký	Bị chặn hoặc phát hiện và không được chấp nhận vào manifest chính thức
N34	Crash giữa ghi ảnh và ghi manifest	Không có record COMPLETED/PASS hợp lệ; lần retry tạo transaction/run mới

Một lưu ý về N18: hiện tại N18 quy định khai parent là một ảnh sạch khác thì dựng lại lệch output và FID-006 trả INCONCLUSIVE R20. Đây là một test tốt nhưng chưa đủ. Nếu hai ảnh nguồn có pixel giống hệt nhau thì output dựng lại có thể vẫn trùng. Vì vậy, phải xác minh parent bằng ID và lineage, không thể dựa vào việc output hash có khớp hay không.
6. Các điểm trong FID-003 cần chỉnh ngay trong văn bản
Tôi đề nghị không viết lại FID-003. Chỉ sửa các mục dưới đây để tránh mâu thuẫn.
Vị trí	Sửa đổi đề nghị	Mức
§3.2 Hydro	Thành phần lớn nhất chỉ là M_core_candidate; không loại bỏ thành phần khác tự động	P0
§3.2 màu xanh	Luật màu chỉ tạo ứng viên BG; vùng nghi ngờ chuyển U/REVIEW	P0
§3.2 Gold	Tách preprocessing cho Gold scoring khỏi LineVue preprocessing cho train	P0
§3.4	Báo cáo phân bố PASS/REVIEW/FAIL theo lớp, group, cable, pass	P0
§3.5	Thống nhất file SHA và pixel SHA với FID-005	P0
§3.5b	Phân biệt parent image với mask artefact	P0
§3.5b	Bổ sung serialization contract và transformation catalog bất biến	P0
§3.5b	Role inheritance do FID-006 tính lại từ ancestry	P0
§3.5b	Gold scoring phải có campaign authorization	P0
§4 T2	Bổ sung T2d: kiểm tra box giao BG và phần lỗi thực sự bị tô	P0
§4 T7	Bổ sung pixel hash, serialization và điều kiện môi trường	P1
§5	Thêm N24–N34	P1
§5	N15 không được dùng làm bằng chứng duy nhất R20 ENFORCED	P1
§6	Câu 8 chỉ duyệt bổ sung kỹ thuật khi các điều kiện trên được phản ánh	P1

Một vấn đề nữa ở §3.6 — EXP chọn cách xử lý nền
Thiết kế RAW / tô đáy / Masked × 3 màu là hợp lý để trả lời câu hỏi nền có giúp hay không.

Nhưng phải bảo đảm phép so sánh công bằng:
- Cùng split lock và fold.
- Cùng nguồn annotation.
- Cùng detector và training configuration.
- Cùng confidence calibration policy.
- Không chọn checkpoint hoặc threshold trên fold chấm.
- Không dùng Gold LineVue để chọn màu, prompt, mask hoặc phương pháp xử lý.
- Không trộn ảnh RAW với ảnh Masked trong cùng một nhánh train nếu không có thiết kế thử nghiệm riêng.
Cần làm rõ câu “RAW đối chứng; model đó không dùng”. Theo cách viết hiện tại, chưa rõ RAW model chỉ là đối chứng trong EXP hay bị cấm dùng làm model chính thức sau EXP.

Tôi đề nghị ghi rõ: RAW là một nhánh đối chứng của EXP; không được trộn dữ liệu RAW và Masked trong cùng một experiment arm. Việc lựa chọn arm phải theo tiêu chí đã khóa trước khi xem kết quả fold chấm.

Ngoài ra, tiêu chí “cận dưới KTC 95% của hiệu ≥ −0,03” phải dùng paired comparison theo cùng cluster. Không bootstrap hai nhánh độc lập, vì hai nhánh được đánh giá trên cùng dữ liệu. Điều này phải đồng bộ với stats.bootstrap_ci của FID-005.
7. Quyết định triển khai đề xuất
Có thể triển khai sau khi khóa các hợp đồng nền
GO WITH CONDITIONS
- Schema bốn vùng M_core, M_ext, U, BG.
- Lưu mask và hash.
- Đọc ảnh nguồn chỉ đọc.
- Tạo output PNG với serialization contract.
- Lưu parent, mask, transformation và output lineage.
- Kiểm tra box_transform=identity.
- Manifest PASS/REVIEW/FAIL.
- Các test cấu trúc và hash không phụ thuộc Q1–Q3.

Chưa được dùng để train chính thức
BLOCKED
- Thuật toán mask Hydro chưa qua T1–T7.
- T2d chưa chứng minh được bảo toàn lỗi.
- Chưa kiểm tra thiên lệch do REVIEW/FAIL.
- Chưa hoàn tất kiểm tra deterministic rebuild.
- FID-006 chưa xác minh các đường tạo dẫn xuất và lineage.
- Gold scoring chưa được khóa bằng campaign authorization.
  
  Không được tuyên bố
NOT VERIFIED
- PASS đồng nghĩa với ảnh không mất lỗi.
- Mask đúng kích thước đồng nghĩa với mask đúng ảnh.
- Dựng lại ra cùng output hash đồng nghĩa parent đã đúng.
- Gold-derived PASS có thể dùng để train.
- N15 PASS đồng nghĩa R20 ENFORCED.
- T1 phát hiện được thước đồng nghĩa mọi lỗi nền đã được loại.

8. Trình tự triển khai nên dùng
Tôi khuyến nghị thứ tự này để tránh viết xong normalize.py rồi phải sửa cả FID-005 và FID-006:
1. Chốt hợp đồng dữ liệu giữa ba FID
   
   Thống nhất file SHA/pixel SHA, parent, mask source, transformation, output hash, annotation reference và role inheritance.
2. Viết test đỏ cho bảo toàn lỗi trước
   
   Ưu tiên N1, N2, N4, N6, N24–N26. Dùng fixture có sợi đứt, lỗi sát biên, cáp phình và vùng màu xanh thật.
3. Code mask Hydro
   
   Chỉ sau khi chốt M_core_candidate, M_ext, U, BG; không tự động loại thành phần nhỏ.
4. Code normalization và deterministic serialization
   
   Tách thuật toán tạo mask khỏi thuật toán tô nền. Không gộp hai bước thành một hàm khó audit.
5. Code manifest và lineage
   
   Dùng schema tương thích FID-005; đăng ký điểm vào tạo dẫn xuất cho FID-006.
6. Chạy T1–T8 và N1–N34
   
   Dữ liệu thiếu phải SKIPPED, không PASS. Ghi kết quả theo từng tiêu chí.
7. Chỉ sau đó mới cho EXP-004/EXP §3.6 dùng dữ liệu
   
   FID-006 phải kiểm tra quyền sử dụng và lineage tại đúng điểm train/scoring; FID-003 không tự cấp quyền.
9. Verdict cuối cùng
REVISE BEFORE IMPLEMENTATION
FID-003 v1.1: APPROVE THE DIRECTION, NOT THE IMPLEMENTATION CONTRACT AS WRITTEN.

Tôi đồng ý giữ các quyết định đã được Andy duyệt theo QĐ 41. Không cần mở lại 7 câu cũ. Nhưng câu 8 của v1.1 chưa nên được duyệt nguyên trạng vì các bổ sung lineage hiện tại vẫn còn những điểm có thể khiến FID-006 xác minh sai.

Bốn việc tôi xem là điều kiện bắt buộc trước code:
1. Không dùng thành phần lớn nhất để loại bỏ các vùng sợi khác. Đây là rủi ro trực tiếp làm mất lỗi.
2. Bổ sung T2d. Tâm box và diện tích box không đủ chứng minh vùng lỗi được giữ.
3. Khóa lineage và deterministic rebuild thực sự. Một parent, mask source, transformation catalog, serialization contract, file/pixel hashes và role inheritance phải rõ ràng.
4. Khóa đường Gold scoring. Gold-derived vẫn là Gold, chỉ được dùng theo campaign đã khóa, không train, không tuning.
Một nguyên tắc tôi muốn nhấn mạnh xuyên suốt FID-003, FID-005 và FID-006:
Mask PASS là bằng chứng rằng phép xử lý đã qua kiểm tra chất lượng mask; không phải bằng chứng rằng ảnh không mất lỗi, không phải bằng chứng dữ liệu sạch, và không phải quyền sử dụng dữ liệu.

Đặc biệt, nếu mask loại mất một lỗi nhỏ nhưng quan trọng, hệ thống có thể đạt T1 rất tốt, T3b 100%, hash hoàn hảo và T7 hoàn toàn tái lập — nhưng vẫn thất bại mục tiêu sản phẩm. Vì vậy, bảo toàn thông tin lỗi phải là cổng độc lập với chất lượng mask, tính tất định và lineage.

Đó là điều tôi sẽ yêu cầu giữ làm nguyên tắc nghiệm thu trước khi cho phép FID-003 đi vào code chính thức.