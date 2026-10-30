Tôi đánh giá báo cáo này đã đạt mức một risk register có thể dùng để thiết kế kiểm soát rò rỉ cho AutoLine, không còn chỉ là danh sách các khả năng chung chung. Điểm mạnh nhất là bạn đã phân biệt được ba vấn đề thường bị trộn lẫn:
1. Leakage thực sự: phần chấm có thông tin hoặc vật thể đã xuất hiện trong train.
2. Optimism / instability: điểm cao hoặc biến động do điều kiện thu thập, mất cân bằng, hoặc cách lấy mẫu.
3. Label uncertainty: dữ liệu chấm không đủ chắc để kết luận mô hình đúng hay sai.
Tuy nhiên, tôi chưa khuyến nghị khóa ALN-028 ngay dựa trên báo cáo hiện tại. Có một số điểm cần chỉnh, trong đó có hai vấn đề về trạng thái kiểm soát và thứ tự ưu tiên.
1. Kết luận tổng thể
Đạt về phạm vi phân tích
 Chưa đủ điều kiện khóa split

Hạng mục	Đánh giá
Bao phủ nguồn rò	Tốt, 39 cơ chế đã được nhận diện
Bằng chứng thực nghiệm	Mạnh nhất ở R01–R08, đặc biệt H4
Phân biệt leak và optimism	Đúng hướng
Phân biệt luật và code	Đã nhận ra, nhưng trạng thái còn một số chỗ chưa nhất quán
Kiểm soát Hydro split	Chưa hoàn tất do R05, R07, R08, R14, R36, R37
Kiểm soát LineVue gold	Chưa đủ để chạy Baseline A
Kiểm soát pipeline	Chưa đủ vì R29–R34 chưa được chuyển thành yêu cầu có thể kiểm tra

Điểm tôi muốn nhấn mạnh:

Chia theo cụm chung khung là điều kiện cần, không phải điều kiện đủ để tuyên bố dữ liệu đã sạch rò rỉ.

H4 chứng minh được một điều rất quan trọng: chia ngẫu nhiên theo ảnh là không hợp lệ trong dữ liệu này. Nhưng H4 chưa chứng minh được rằng phương án chia theo cụm đã loại bỏ mọi dạng phụ thuộc giữa train và phần chấm.

2. Những điểm cần sửa trước khi đưa báo cáo thành căn cứ quyết định
P0. Ranh giới giữa CHẶN và LUẬT chưa nhất quán
Đây là vấn đề quản trị bằng chứng quan trọng nhất.

Bạn định nghĩa:
- CHẶN = luật đã chốt và đã kiểm.
- LUẬT = đã chốt, chưa có code.
Nhưng R25 được ghi:
CHẶN (luật)

Trong khi bằng chứng của R25 là QĐ 10 / SRS-CS-002 cấm dùng nhãn LineVue v1.5. Điều này chứng minh đã có quyết định chính sách, không tự động chứng minh code đã ngăn được việc sử dụng nhãn đó.

Tương tự, R01–R04 cần tách rõ ba tầng:
Tầng	Điều có thể kết luận
Quy tắc thiết kế	Không chia cùng vết / cụm sang nhiều fold
Mô phỏng	9 mô phỏng không vi phạm theo các kiểm tra đã chạy
Enforcement	Code thực tế từ chối split sai và kiểm tra lại trên manifest chính thức

Nếu chưa có enforcement ở tầng thứ ba, không nên để người đọc hiểu rằng pipeline đã chặn rò.

Đề nghị đổi hệ thống trạng thái thành bốn trạng thái rõ hơn:
- DECIDED: đã có quyết định.
- SIMULATED: đã kiểm bằng mô phỏng.
- ENFORCED: đã có code ngăn vi phạm.
- VERIFIED_ON_MANIFEST: đã chạy kiểm trên manifest chính thức.
Có thể giữ các từ CHẶN / LUẬT / MỞ trong tài liệu tiếng Việt, nhưng cần thêm trường implementation_status để không nhầm chính sách với năng lực thực tế của code.

R25 nên là DECIDED, chỉ chuyển ENFORCED khi pipeline thực sự từ chối nhãn bị cấm.
P0. R05 phải là điều kiện khóa split, không chỉ là một mục sẽ làm sau
H4 cho thấy:
- Chia theo cụm: 0% ảnh chấm có vết đã thấy trong train.
- Nhưng 22,5% ảnh chấm vẫn có khung kề trong train.
R05 là phần còn lại cần xử lý.

Báo cáo viết:
Vùng đệm theo thời gian (QĐ 26 (3)); cỡ chốt sau Bước 2.

Đây là cách tiếp cận đúng. Nhưng nếu cỡ vùng đệm chưa được chốt thì chưa thể khóa phép chia cuối cùng.

Tôi đề nghị ALN-028 phải nhận một split specification có đủ:
1. Đơn vị chia: shared-frame cluster.
2. Quy tắc gom các anomaly cùng ảnh và hai mặt A/B.
3. Quy tắc vùng đệm.
4. Quy tắc gán khung sạch.
5. Quy tắc xử lý ảnh trùng và gần trùng.
6. Seed và thuật toán tạo fold.
7. Manifest đầu ra có hash.
8. Bộ kiểm tra xác nhận không có vi phạm.
Một điểm kỹ thuật quan trọng: vùng đệm phải tính theo thời gian hoặc khoảng cách khung hình đã chuẩn hóa trong từng video, không lấy một số thứ tự frame chung rồi áp dụng tùy tiện cho tất cả video.

Hai video 30 fps và các video có tốc độ lấy mẫu khác nhau không thể dùng cùng một ngưỡng số frame mà mặc nhiên xem là cùng một khoảng thời gian.

Đồng thời, 22,5% là tỷ lệ ảnh chấm có ảnh kề trong train theo định nghĩa H4. Nó không chứng minh rằng 22,5% ảnh đó chắc chắn bị leak. EXP-012 cần đo riêng:
- Bao nhiêu cặp nằm trong buffer theo từng ngưỡng.
- Bao nhiêu ảnh train bị loại.
- Bao nhiêu ảnh chấm bị ảnh hưởng.
- Bao nhiêu group / class / pass bị mất đại diện.
- Kết quả có ổn định khi thay đổi ngưỡng hay không.
Không nên chọn buffer chỉ vì nó làm tỷ lệ rò giảm mạnh nhất. Phải nhìn cả chi phí mất dữ liệu.
P0. R06: đếm theo nhóm không giải quyết được mật độ mẫu train
Bạn đã phát hiện hai video 30 fps (C01_A03, C01_B03) có mật độ khung cao hơn các video khác.

Câu:
Đếm / chấm theo nhóm, không theo box.

là đúng cho một phần của vấn đề, nhưng chưa giải quyết hết.

Có hai vấn đề riêng:

Vấn đề A — metric bị chi phối bởi nhóm lớn

Được giảm thiểu bằng cách chấm ở cấp group, hoặc macro-average theo group.

Vấn đề B — model training bị chi phối bởi nhóm có nhiều frame gần trùng

Chấm theo group không làm mất ảnh hưởng này. Một group có nhiều frame vẫn có thể đóng góp nhiều gradient hơn, khiến mô hình học quá nhiều từ một vùng vật lý.

Vì vậy, R06 nên có thêm kiểm tra:
- Số ảnh / group / pass.
- Số box / group / pass.
- Tỷ lệ đóng góp của từng group vào tổng số ảnh train.
- Tỷ lệ đóng góp của từng group vào tổng số box.
- Kết quả giữa full-frame và các tập lấy thưa.
Tôi không đề nghị quyết định ngay rằng phải giảm về 10 fps. Bài báo dùng 10 fps không có nghĩa AutoLine bắt buộc phải dùng 10 fps.

Nên giữ ba nhánh thí nghiệm:
Nhánh	Cách lấy dữ liệu	Mục đích
F0	Giữ toàn bộ frame	Baseline dữ liệu đầy đủ
F1	Một frame / pass / group theo quy tắc cố định	Đo ảnh hưởng giảm mật độ
F2	Hai frame bổ sung thông tin / pass / group	Đo cân bằng giữa thông tin và trùng lặp

Các nhánh chỉ tạo subset thí nghiệm, tuyệt đối không xóa ảnh nguồn.

3. Phản biện theo từng nhóm rủi ro
3.1. Hydro: R01–R08
Hướng xử lý tốt
R01–R04 là phần vững nhất của báo cáo. Đặc biệt, R04 giải thích vì sao chia theo anomaly_id đơn thuần không đủ.

Tôi đồng ý với quyết định dùng shared-frame cluster làm đơn vị tối thiểu để chia.

Nhưng cần bổ sung hai điều:

R07 — Vết gần nhau dọc cáp

Đây là một giả thuyết đáng kiểm tra, nhưng cần cẩn thận khi diễn giải.

Hai anomaly khác ID, khác cluster, nằm gần nhau về vật lý chưa chắc là cùng một đối tượng hay cùng một mẫu độc lập. Tuy nhiên, nếu chúng cùng nằm trong một đoạn cáp / cùng vùng thu nhận và có điều kiện nền gần như giống nhau, việc chia sang hai fold có thể làm đánh giá lạc quan.

EXP-012 nên kiểm tra:
- Metadata có tọa độ dọc cáp hay không.
- Có định danh đoạn cáp / vị trí vật lý hay không.
- Hai anomaly có giao nhau về vùng ảnh hay không.
- Khoảng cách vật lý giữa các anomaly có thể tính được không.
Nếu không có metadata vị trí, ghi rõ NOT_AVAILABLE, không suy ra vị trí từ anomaly_id.

R08 — Gần trùng khác vai

Tôi không muốn chỉ lấy một mẫu ngẫu nhiên nhỏ rồi kết luận không có near-duplicate leakage.

Nên chia kiểm tra thành:
- Exact hash: toàn bộ dataset.
- Perceptual hash: toàn bộ dataset nếu khả thi.
- Similarity sau alignment: lấy các cặp ứng viên vượt ngưỡng.
- Kiểm tra thủ công: mẫu đại diện từ các cặp nghi ngờ.
Kết quả phải phân biệt:
- Trùng ảnh.
- Cùng khung được resize / encode lại.
- Cùng khung có crop khác nhau.
- Khung liền kề của cùng đoạn video.
Bốn trường hợp này có mức độ rủi ro khác nhau.
3.2. R09–R13: điều kiện thu thập và mất cân bằng
Tôi đồng ý với cách tiếp cận: không nhất thiết biến mọi yếu tố này thành hard gate, nhưng phải báo cáo.

Có một bổ sung quan trọng cho R09:

Báo cáo theo cáp không chỉ là bảng điểm từng cáp. Phải cho biết từng fold có bao nhiêu group / class / pass của từng cáp. Nếu một fold chủ yếu chứa cáp 1 và một fold chủ yếu chứa cáp 2, chênh lệch điểm có thể do cả dữ liệu lẫn điều kiện thu.

Với R10, tôi đồng ý ghi rõ 114 cụm không đồng nghĩa 114 mẫu độc lập. Bootstrap theo cluster là phù hợp với đơn vị lấy mẫu hiện tại, nhưng vẫn có nguy cơ phụ thuộc ở cấp cao hơn như cáp / buổi quay.

Vì chỉ có ba cáp, không nên diễn giải bootstrap theo 114 cụm như thể đã có một mẫu lớn độc lập đại diện cho mọi cáp.

R11 và R12 cần giữ nguyên:
- bent: 15 group.
- welded: 17 group.
- welded: 15/17 group đồng xuất hiện với lớp khác.
Không được để một lớp hiếm bị loại khỏi báo cáo chỉ vì chưa đủ số group để làm gate. Phải báo cáo số lượng, khoảng tin cậy và trạng thái thiếu bằng chứng.
3.3. R14–R19: shortcut
Đây là nhóm tôi muốn EXP-012 xử lý nghiêm túc hơn.

R14 / R15 — Dải xanh và băng dán

Hai rủi ro này có liên quan nhưng không nên gộp.
- R14: dải xanh có che đủ băng đánh dấu lỗi trong tất cả ảnh Hydro hay không?
- R15: dải xanh có trở thành dấu hiệu nhận diện domain Hydro hay không?
Cần kiểm tra cả hai.

Ngoài ra, nếu che hoặc crop dải xanh, cần xác minh không làm mất phần cáp / defect ở vùng sát biên. Không thể chỉ kiểm tra rằng dải xanh đã biến mất; phải kiểm tra phần thông tin lỗi vẫn còn.

R16 — Tên file và thư mục LineVue

Tôi đánh giá đây là P0 trước khi đưa ảnh vào bất kỳ pipeline VLM nào.

Cần phân biệt:
- Tên file.
- Đường dẫn đầy đủ.
- Tên thư mục cha.
- Metadata trong manifest.
- Prompt / log gửi đến VLM.
- Tên ảnh hoặc ID hiển thị trong giao diện.
Chỉ đổi tên file sang SHA không đủ nếu prompt vẫn chứa đường dẫn anomaly/ hoặc good/.

Kiến trúc nên tách:
- opaque_image_id: ID không mang nhãn, dùng cho model / prompt.
- label_metadata: nhãn và provenance, chỉ evaluator hoặc data governance được truy cập.
- source_metadata: video, frame, pass, domain; chỉ dùng cho các bước cần thiết.
Đặc biệt, không được xóa metadata nguồn trước bước split. Metadata cần thiết để chặn leakage vẫn phải được bảo tồn, nhưng không được truyền thành feature đầu vào cho mô hình.

R18 — 39 ảnh và old_defect_folder

Tôi đồng ý với việc so ba danh sách.

Nhưng chưa nên ghi quyết định “loại hoặc tách” trước khi biết 39 ảnh đó thực sự là tập nào.

Thứ tự đúng:
1. So hash ảnh.
2. So perceptual hash.
3. So tên / provenance.
4. Kiểm tra xem old_defect_folder có phải bản sao của tập khác không.
5. Xác định nguồn nhãn và mục đích ban đầu.
6. Sau đó mới quyết định đưa vào train, giữ làm reference, hay loại khỏi phạm vi.
Không nên loại ảnh chỉ vì tên thư mục đáng ngờ.

R19 — Giá kim loại / nền cố định

Tôi chưa thấy bằng chứng đủ mạnh để kết luận cần che nền này.

EXP-000 T6 của LineVue đã được xác định là không hợp lệ để suy luận về overlap vì phép ghép bị hút vào rack đứng yên. Kết quả đó không chứng minh mô hình chắc chắn học rack.

Đề nghị giữ R19 là giả thuyết và kiểm bằng ablation:
- Ảnh gốc.
- Ảnh che vùng nền cố định.
- Crop ROI cáp.
- So sánh hiệu quả trên cùng split và cùng nhóm.
Không được biến một phép đo alignment thất bại thành căn cứ mặc định để crop dữ liệu.
3.4. R20–R25: rò giữa dự án và mô hình kế thừa
Đây là nhóm có nguy cơ làm hỏng toàn bộ kết luận về LineVue gold.

R20 — Cấm video gold đi vào train

Tôi đồng ý phải chặn theo video, không theo ảnh.

Nhưng cần mở rộng kiểm tra tới mọi dạng dữ liệu dẫn xuất:
- Ảnh gốc.
- Ảnh crop.
- Ảnh resize / augment.
- Pseudo-label.
- Cache.
- Dataset đóng gói.
- Checkpoint được train từ dữ liệu đó.
Một lệnh train chỉ kiểm manifest ảnh gốc hiện tại chưa đủ nếu checkpoint đã học từ ảnh gold ở một giai đoạn trước.

R23 — Checkpoint LVL Baseline A

Đây là điểm chặn bắt buộc trước khi chạy Baseline A.

Nếu không có manifest train của LVL-EXP-056, không thể xác nhận checkpoint đó chưa thấy new_inspection_09 / _14.

Tôi đề nghị chia kết quả kiểm tra thành ba trạng thái:
- CLEAN_PROVEN: có manifest đầy đủ và không chứa gold.
- CONTAMINATED: xác định có gold hoặc dữ liệu dẫn xuất từ gold.
- UNKNOWN_PROVENANCE: không đủ manifest để xác minh.
UNKNOWN_PROVENANCE không được xem là sạch.

Trong trường hợp đó, checkpoint chỉ có thể được ghi nhận như một thử nghiệm tham khảo không đủ điều kiện làm baseline hợp lệ trên gold.

R24 — Mô hình pretrained đã thấy CableInspect-AD

Bạn xử lý đúng khi không dùng Hydro làm cổng khách hàng. Tuy nhiên, cần ghi rõ giới hạn:

Việc không dùng Hydro làm gate giúp tránh kết luận sai về khả năng triển khai trên LineVue, nhưng không loại bỏ khả năng mô hình đã từng tiếp xúc dữ liệu Hydro trong quá trình pretraining.

Đây là giới hạn provenance, không phải vấn đề mà split Hydro có thể tự giải quyết.
3.5. R26–R35: rò qua con người và pipeline
Tôi đồng ý với hướng xử lý, nhưng cần bổ sung khả năng kiểm tra tự động.

R27 — Đọc gold nhiều lần

Hash khóa holdout là tốt, nhưng không nên chỉ khóa lệnh chấm.

Phải ghi lại:
- Ai / tiến trình nào đọc gold.
- Đọc lúc nào.
- Đọc file nào.
- Đọc ở chế độ nào.
- Kết quả nào được hiển thị.
- Có thay đổi threshold / model sau khi đọc hay không.
Hash đảm bảo dữ liệu không bị thay đổi; nó không đảm bảo con người không học được thông tin từ kết quả đã xem.

R29 — Gold vẽ mới từ đầu

Tôi đồng ý hoàn toàn.

Đây không chỉ là một chi tiết về annotation. Đây là điều kiện để gold độc lập với pipeline dự đoán.

Tôi đề nghị thêm các điều kiện:
- Người gán nhãn không thấy prediction / draft.
- Không lấy nhãn pseudo-label làm điểm khởi đầu.
- Ghi provenance của từng lần tạo annotation.
- Có quy trình adjudication riêng cho bất đồng.
- Chỉ mở prediction để đối chiếu sau khi bản gold độc lập đã được khóa.
R30 — Class card / prompt anchor

Kiểm SHA ảnh mẫu không nằm trong gold là cần thiết, nhưng chưa đủ.

Một ảnh crop hoặc ảnh resize từ gold có thể có hash khác ảnh gốc.

Nên kiểm thêm perceptual hash / similarity, và lưu lineage của mọi anchor:

anchor_id → source_image_id → source_video → transformation → hash

Nếu không xác định được nguồn của anchor thì không được dùng trong prompt của lần đánh giá gold.

R32 / R33 — Preprocessing và augmentation

Tôi đồng ý chuyển về FID train / FID-005.

Cần phân biệt:
- Tham số preprocessing cố định được quy định trước: có thể dùng chung.
- Tham số được fit từ dữ liệu: chỉ fit trên train của fold.
- Augmentation: chỉ tạo từ dữ liệu thuộc train của fold.
- Ảnh dẫn xuất: phải có lineage về ảnh gốc.
Không nên coi mọi thao tác preprocessing dùng chung là leakage. Rò xảy ra khi thông tin từ phần chấm được dùng để fit hoặc quyết định quá trình xử lý.
3.6. R36–R39: định nghĩa nhãn
Đây là nhóm rất quan trọng vì có thể tạo ra kết quả sai ngay cả khi split hoàn toàn sạch.

R36 — Khung sạch không đồng nghĩa khung không có box

Tôi đồng ý không dùng khung trong khoảng hở làm clean frame.

Nhưng cần có ít nhất ba trạng thái:
- CONFIRMED_CLEAN: đã xác nhận không có lỗi trong phạm vi quan sát.
- DEFECT_PRESENT: có lỗi được xác nhận.
- UNKNOWN_OR_UNOBSERVABLE: không đủ thông tin để xác nhận sạch.
Không được ép trạng thái thứ ba thành clean chỉ vì không có box.

R37 — Gán khung sạch theo nhóm gần nhất

Tôi cho rằng nên sửa quy tắc gốc: không gán role của clean frame chỉ bằng khoảng cách tới anomaly gần nhất.

Thay vào đó:
- Xác định segment / vùng thời gian của video.
- Xác định provenance của segment.
- Gán segment vào fold.
- Kiểm tra segment có chạm vùng buffer hoặc vùng theo dõi không.
- Chỉ dùng clean frame nếu có bằng chứng xác nhận trạng thái sạch.
Đây là cách ít phụ thuộc vào một thuật toán “nearest group” hơn.

R38 — Chấm theo lớp, không theo mức

Đồng ý đưa câu này vào FID-000.

Mức lỗi có thể được dùng để phân tích độ khó / phân bố annotation, nhưng không nên vô tình trở thành target class hoặc tiêu chí gate nếu FID-000 chưa quy định như vậy.

R39 — Bỏ sót lỗi nhẹ

Cần thận trọng với cách diễn giải FP.

Một prediction trên vùng không có annotation không nhất thiết là false positive nếu annotation có thể bỏ sót lỗi nhẹ.

Đề nghị có trạng thái ADJUDICATION_REQUIRED cho những FP nghi ngờ thuộc vùng lỗi nhẹ, kèm log quyết định cuối cùng. Không được tự động sửa ground truth chỉ vì model phát hiện thêm.

4. Tôi đề nghị chỉnh lại ưu tiên trước ALN-028
Danh sách hiện tại của bạn ưu tiên R07, R08, R14, R36, R37. Tôi đồng ý, nhưng còn thiếu R05.

Đề nghị chia thành ba cổng:
Gate A — Điều kiện để khóa split Hydro
Chặn ALN-028
Rủi ro	Việc phải hoàn thành
R05	Chốt phương pháp và ngưỡng temporal buffer
R07	Kiểm tra metadata vị trí vật lý
R08	Kiểm tra near-duplicate cross-role
R14	Xác minh dải xanh che đủ băng đánh dấu
R36	Đánh dấu các khoảng hở không được coi là clean
R37	Chốt cách gán clean frame / segment vào fold
R01–R04	Chạy kiểm integrity trên manifest cuối

Kết quả Gate A phải là một split manifest chính thức, không chỉ là báo cáo mô phỏng.
Gate B — Điều kiện trước LineVue gold và Baseline A
Chặn Baseline A
Rủi ro	Việc phải hoàn thành
R16	Ẩn danh đường dẫn / tên file trước pipeline
R18	Xác minh 39 ảnh và old_defect_folder
R21	Kiểm tra trùng ảnh cắt ngang video gold
R23	Xác minh manifest train của checkpoint LVL
R29	Gold được vẽ độc lập, không xem draft
R30	Anchor / class card không dùng ảnh gold hoặc ảnh dẫn xuất từ gold
R20–R31	Có enforcement loại gold khỏi toàn bộ train / pseudo-label

Tôi muốn nhấn mạnh: R23 là điều kiện bắt buộc nếu vẫn muốn sử dụng checkpoint LVL-EXP-056 làm Baseline A hợp lệ trên LineVue gold.
Gate C — Điều kiện trước khi đánh giá hiệu quả pipeline
Rủi ro	Việc phải hoàn thành
R06	Thử nghiệm mật độ frame
R09–R13	Báo cáo theo cáp / group / class / mức
R19	Kiểm tra shortcut nền bằng ablation
R32–R33	Fit preprocessing theo fold, quản lý lineage augmentation
R34	Chốt quy tắc chọn frame độc lập với kết quả
R38–R39	Chốt quy trình đánh giá nhãn và adjudication

Gate C có thể tiếp tục được triển khai sau khi split đã khóa, nhưng không được dùng kết quả chưa kiểm soát để đưa ra kết luận hiệu quả mô hình.

5. Thiết kế EXP-012 nên bổ sung gì?
Tôi đề nghị EXP-012 không chỉ là một script chạy K1–K4. Nó nên là một Leakage Verification Suite, chia thành bốn nhóm kiểm tra.
Nhóm	Nội dung	Kết quả bắt buộc
A. Split integrity	K1–K4, shared-frame, fold, buffer	Không có vi phạm quy tắc split
B. Content contamination	Exact / near duplicate, marker tape, vị trí vật lý	Danh sách cặp nghi ngờ và quyết định xử lý
C. Clean-frame validity	Khoảng hở, segment, clean-frame provenance	Không có frame không xác định bị ép thành clean
D. Provenance	Source video, image lineage, annotation lineage	Truy được nguồn của mọi ảnh trong fold

Đầu ra không nên chỉ là PASS/FAIL.

Tôi đề nghị mỗi kiểm tra có:
- status: PASS / FAIL / INCONCLUSIVE / NOT_APPLICABLE.
- checked_count.
- violation_count.
- evidence_path.
- input_manifest_sha256.
- config_sha256.
- code_version.
- timestamp.
- limitations.
Đặc biệt, INCONCLUSIVE không được tự động chuyển thành PASS.

Ví dụ: R07 không có metadata vị trí vật lý thì kết quả là INCONCLUSIVE hoặc NOT_AVAILABLE, không phải PASS.
Một nguyên tắc cần bổ sung
Không được để EXP-012 vừa phát hiện lỗi, vừa tự động sửa dữ liệu rồi tuyên bố PASS mà không lưu trạng thái trước và sau sửa.

Nên lưu:
1. Manifest đầu vào.
2. Báo cáo vi phạm.
3. Quyết định xử lý.
4. Manifest sau xử lý.
5. Báo cáo kiểm tra lại.
Như vậy, có thể chứng minh được chính xác tại sao một split được chấp nhận.

6. Một điểm còn thiếu: báo cáo phải phân biệt “không có leakage” với “không phát hiện leakage”
Hai kết luận này không giống nhau.

Ví dụ:
- Exact hash toàn bộ Hydro: không tìm thấy trùng.
- Near-duplicate khác vai: chưa đo.
- Vị trí vật lý: chưa có metadata.
- Pretrained model đã thấy Hydro: không thể xác minh đầy đủ.
Do đó, không nên có một kết luận tổng thể kiểu LEAK_FREE = TRUE.

Tôi đề nghị kết quả cuối cùng của EXP-012 có dạng:
Nhóm	Kết luận
Structural leakage	PASS / FAIL
Duplicate leakage	PASS / FAIL / INCONCLUSIVE
Temporal exposure	PASS / FAIL / INCONCLUSIVE
Clean-frame validity	PASS / FAIL / INCONCLUSIVE
Provenance	PASS / FAIL / INCONCLUSIVE
External pretraining exposure	KNOWN / UNKNOWN / NOT_VERIFIABLE

Chỉ cần một điều kiện bắt buộc là INCONCLUSIVE thì không được tuyên bố toàn bộ split đã được chứng minh sạch rò rỉ.

Điều này không có nghĩa phải dừng mọi nghiên cứu. Nó chỉ có nghĩa phải ghi rõ giới hạn của kết luận.

7. Kết luận quyết định
Tôi đề xuất Andy duyệt báo cáo này theo hướng APPROVE AS RISK REGISTER — NOT YET APPROVED AS SPLIT RELEASE.

Nghĩa là:
- Chấp nhận 39 mục R01–R39 làm danh mục rủi ro chính thức để triển khai kiểm soát.
- Chưa tuyên bố toàn bộ rủi ro đã được chặn.
- Chưa khóa ALN-028 cho đến khi hoàn thành Gate A.
- Chưa chạy Baseline A trên LineVue gold cho đến khi hoàn thành Gate B.
- Giữ R06, R19 và các vấn đề pipeline ở Gate C để tiếp tục kiểm tra.
Ba thay đổi tôi coi là bắt buộc trước khi Andy ký duyệt:
1. Sửa trạng thái CHẶN / LUẬT để không nhầm luật đã ban hành với code đã enforcement và manifest đã kiểm.
2. Đưa R05 vào điều kiện khóa split, không để nó chỉ là việc sẽ hoàn thành sau.
3. Thêm INCONCLUSIVE và provenance vào đầu ra EXP-012, tránh kết luận PASS khi chưa đủ dữ liệu kiểm.
Điểm cốt lõi: báo cáo đã xác định khá tốt AutoLine có thể rò ở đâu. Bước kế tiếp phải chứng minh mỗi cơ chế rò đã được ngăn bằng cách nào, kiểm bằng dữ liệu nào, và còn giới hạn gì chưa thể chứng minh. Đó mới là căn cứ đủ chặt để khóa split và bảo vệ độ tin cậy của kết quả sau này.