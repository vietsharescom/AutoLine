Cross-check ALN-FID-000 v1.0 (§3.16)
Kết luận: Sửa trước khi duyệt
Tôi đồng ý với hướng kiến trúc của §3.16, nhưng chưa khuyến nghị duyệt nguyên trạng để code. Có ba vấn đề P0:
1. Phạm vi mask mới ở M7 chưa được nối nhất quán với hợp đồng cũ vốn chỉ chấm box.
2. NOT EVALUABLE chưa được tách rõ theo từng cổng; trang_thai_cong() hiện có thể nhập nhằng với INCONCLUSIVE.
3. Phiếu yêu cầu M1–M11, C41–C49 và câu 22b, nhưng tệp thực tế chỉ có M1–M10, C41–C48, câu 22 và 23. Không thể cross-check nội dung chưa có trong tệp.
Tôi đã mở đúng tệp ALN-FID-000_20261029_THUOC_DO.md được đính kèm trong lượt này. Phần §3.16 trong tệp ghi rõ v1.0 là DRAFT, v0.9 vẫn hiệu lực cho tới khi Andy duyệt theo QĐ 109. Các nhận xét dưới đây phân biệt điều tệp đang quy định với đề xuất kỹ thuật của tôi.
1. Mâu thuẫn nội bộ M1–M11 với §3.0–§3.15
Sửa. Phần mở đầu §3.16 nói §3.0–§3.15 vẫn hiệu lực, trừ hai chỗ đã gạch. Nhưng có những chỗ M7 và M9 tác động đến luật cũ nhiều hơn mức “bổ sung”.
Vị trí	Vấn đề	Nhận xét
§2 ↔ M7	§2 nói đầu ra mask nằm ngoài phạm vi v0.4; M7 lại đưa mask coverage, mask quality và RP vào hợp đồng	Mâu thuẫn phạm vi thực sự. Phải sửa §2 và nói rõ M7 mở rộng phạm vi chấm mask từ phiên bản nào
§3.3 ↔ M7	§3.3 xác định tầng 1 chỉ số kỹ thuật trên box; M7 bổ sung chất lượng mask	Cần quy định mask là chỉ số tầng 1 riêng, không được âm thầm đưa vào mẫu số hay điều kiện cổng box
§3.15 N12 ↔ M7	N12 có mask_fill, mask_tran, số mảnh, Đ/S/H và mask IoU; M7 đổi sang mask_coverage, RP và mask metrics có điều kiện	“Sửa N12” chưa đủ rõ: N12 bị thay toàn bộ, hay chỉ thay một phần? Cần ghi bảng đối chiếu
§3.7 ↔ M9	§3.7 yêu cầu khai báo phạm vi lớp trước khi chấm, lớp ít dữ liệu là INCONCLUSIVE; M9 ghi lớp không có mẫu = NOT_AVAILABLE	Phải phân biệt lớp không thuộc phạm vi hỗ trợ với lớp thuộc phạm vi nhưng tập chấm tình cờ không có mẫu
§3.8 ↔ M2/M3	§3.8 có ba trạng thái YES/NO/INCONCLUSIVE; M3 thêm NOT EVALUABLE	Có thể tương thích, nhưng phải quy định thứ tự ưu tiên và trạng thái riêng của từng cổng
§3.10 ↔ M10	VA dùng so phiên bản/chọn model; M10 nói rõ không gọi là nghiệm thu	Không mâu thuẫn; đây là làm rõ vai trò tập
§3.11 ↔ M9	Báo theo miền/lớp/cáp/video; M9 thêm mã tập và bảng nguồn × cáp × lớp	Bổ sung hợp lý, nhưng phải giữ nguyên phân tầng video của LineVue và cụm của Hydro
§3.1 ↔ M4	Dòng “chỉ do người · 7 lớp Hydro” đã gạch, M4 thay bằng người verify trên đề xuất máy từ nguồn khác	Hướng mới có thể nhất quán; cần thêm điều kiện chống thiên vị neo ở câu 3 bên dưới

P0 đề xuất: thêm một bảng “Mục cũ / Mục mới / Phần bị thay / Phần vẫn hiệu lực” cho N12, §2, §3.3 và §3.7. Đừng để code phải tự suy ra luật mới từ cụm từ “sửa N12”.
2. M3 + M5: NOT EVALUABLE và INCONCLUSIVE
Sửa. Ranh giới hiện tại chưa đủ chặt để viết một hàm duy nhất trả về một trạng thái tổng hợp.

Tôi đề nghị phân biệt:
- NOT EVALUABLE: không đủ điều kiện để thực hiện phép chấm có ý nghĩa. Ví dụ không có TG hợp lệ, vi phạm tổ hợp cờ nghiệm thu, hoặc không có EF hợp lệ cho cổng 2.
- INCONCLUSIVE: phép chấm đã thực hiện trên tập hợp lệ, nhưng bằng chứng thống kê chưa đủ để kết luận YES hay NO. Ví dụ số vết độc lập quá ít hoặc KTC cắt qua ngưỡng.
- NO: tập hợp lệ, đủ dữ liệu, và cận trên KTC của ít nhất một chỉ số chính thấp hơn ngưỡng.
- YES: tập hợp lệ, đủ dữ liệu, và tất cả điều kiện cổng đều đạt.
Điểm cần sửa quan trọng: không được để lỗi của cổng 2 làm mất kết quả cổng 1.

Ví dụ:
Cổng 1 — TG	Cổng 2 — EF	Kết quả tổng
YES	YES	YES, nếu ngưỡng và chính sách có hiệu lực
NO	YES	NO
YES	NO	NO
INCONCLUSIVE	YES	INCONCLUSIVE
YES	INCONCLUSIVE	INCONCLUSIVE
NOT EVALUABLE	YES	NOT EVALUABLE
YES	NOT EVALUABLE	NOT EVALUABLE
NOT EVALUABLE	NOT EVALUABLE	NOT EVALUABLE

Nếu cổng 1 và cổng 2 đều không đánh giá được thì tổng cũng NOT EVALUABLE. Nếu một cổng NO và cổng còn lại NOT EVALUABLE, kết quả tổng nên là NO về điều kiện giao hàng, đồng thời ghi cổng kia NOT EVALUABLE; không được che khuất trạng thái từng cổng.

Đề xuất API:
{    "gate1_quality": "YES | NO | INCONCLUSIVE | NOT_EVALUABLE",    "gate2_effort": "YES | NO | INCONCLUSIVE | NOT_EVALUABLE",    "overall": "YES | NO | INCONCLUSIVE | NOT_EVALUABLE",    "threshold_status": "APPROVED | PROVISIONAL",    "reasons": [...]}



Không nên chỉ trả về một enum duy nhất từ trang_thai_cong().

Một điểm nữa: §3.8/A5 đã nói ngưỡng còn TẠM thì trạng thái mang PROVISIONAL, không phải nghiệm thu chính thức. M2 phải ghi rõ điều này. Hai cổng cùng YES với ngưỡng TẠM không được tự chuyển thành nghiệm thu chính thức.
3. M4: Máy đề xuất trước Gold có đủ chống thiên vị neo?
Sửa. Điều kiện hiện có — nguồn đóng băng, khác bản đang chấm, hash trong manifest — là điều kiện cần, nhưng chưa đủ để chặn thiên vị neo.

Vấn đề: hai bản có hash khác nhau vẫn có thể dùng cùng họ model, cùng dữ liệu huấn luyện, cùng pipeline hoặc cùng các đề xuất cũ. Hash chỉ chứng minh khác cấu hình/bản, không chứng minh độc lập về nguồn gốc tri thức.

Tôi đề nghị M4/M5 ghi thêm:
1. Nguồn đề xuất: model, phiên bản, checkpoint, code, prompt, policy, preprocessing, thời điểm sinh đề xuất.
2. Nguồn dữ liệu: danh sách tập train/development mà model đề xuất đã dùng; kiểm tra quan hệ với video, đoạn cáp và dữ liệu Gold.
3. Tiếp xúc trước đó: người gán nhãn đã xem box/mask, ảnh overlay hoặc kết quả model nào trước khi xác nhận.
4. Quan hệ model: khác phiên bản không đồng nghĩa khác họ model; phải ghi model_family và nguồn checkpoint.
5. Quyền sửa đáp án: người verify có thể bỏ, thêm, vẽ lại hoặc đánh dấu UNCERTAIN; không được chỉ xác nhận hoặc sửa nhẹ những gì máy đưa ra.
6. Lưu bản trước và sau verify: giữ nguyên đề xuất máy, kết quả người sửa, lý do và provenance.
Tôi không đề nghị bắt buộc mọi Gold phải được gán nhãn mù. Nhưng cần phân biệt annotation_blind với machine_assisted, và không được gọi một bộ nhãn đã xem đề xuất là blind.

Một điều kiện mạnh hơn: Gold chỉ được dùng làm đáp án nếu người verify đã xác nhận pixel/geometry theo Pixel GT Spec, và toàn bộ lịch sử đề xuất có thể truy vết. Nếu model đề xuất từng được huấn luyện trên cùng video hoặc cùng đoạn cáp, cờ model_unseen phải phản ánh điều đó, không chỉ dựa vào tên model hay phiên bản.

Đây là đề xuất kỹ thuật, chưa phải số liệu thực nghiệm chứng minh một mức độc lập cụ thể.
4. M6 — R_nguoi_them và ngưỡng 0,20 / 10 box
Sửa. Tôi đồng ý cần đo riêng phần người thêm, nhưng không đồng ý dùng hiệu R_tổng − R_nguoi_them như một chỉ báo rò rỉ đủ mạnh.

Lý do: hai recall này có thể khác nhau do độ khó của hai nhóm box, không nhất thiết do rò rỉ. Box người thêm thường là các vết khó, nhỏ hoặc bị máy bỏ sót; do đó recall thấp trên nhóm này có thể phản ánh phân phối độ khó chứ không chỉ phản ánh rò rỉ.

Ngược lại, nếu người verify chỉ thêm những vết dễ nhìn thấy, nhóm nguoi_them có thể vẫn bị thiên lệch chọn mẫu.

Tôi đề nghị báo cáo:
Chỉ số	Ý nghĩa
R_all	Recall trên toàn bộ Gold
R_may_de_xuat	Recall trên box Gold có nguồn máy đề xuất
R_nguoi_them	Recall trên box Gold do người thêm
n_may_de_xuat, n_nguoi_them	Số box theo nguồn
R_nguoi_them_by_class	Recall phần người thêm theo lớp
R_nguoi_them_by_video	Recall phần người thêm theo video
R_nguoi_them_by_size	Recall phần người thêm theo kích thước/vùng vết

Cần thêm một audit độc lập trên ảnh/video được chọn trước khi xem đề xuất máy, hoặc một mẫu được người kiểm tra thứ hai tìm vết từ ảnh gốc.

Về 0,20 và 10 box: giữ làm cờ cảnh báo tạm thời thì được, nhưng không được coi là ngưỡng thống kê đã chứng minh. Đặc biệt, <10 box người thêm nên là INSUFFICIENT_AUDIT_SAMPLE, không phải một kết luận rằng đã có rò rỉ. R_all − R_nguoi_them > 0,20 cũng chỉ là tín hiệu cần điều tra.

Tôi khuyến nghị thay câu M6 bằng: “Báo recall theo provenance; cờ cảnh báo khi chênh lệch lớn hoặc mẫu người thêm nhỏ; kết luận rò rỉ cần audit độc lập.”
5. M7 — Mask coverage và mask quality, đặc biệt SCRATCH 1–3 px
Sửa. Cấu trúc “độ phủ trước, chất lượng sau” là đúng. Việc giữ NO_VALID_MASK trong mẫu số là điểm quan trọng và cần bảo vệ.

Nhưng với SCRATCH chỉ rộng 1–3 px, Dice/IoU mask không ổn định: lệch một pixel có thể làm điểm số thay đổi rất lớn. Khoảng cách đường tâm là cần thiết nhưng chưa đủ, vì một đường tâm gần đúng vẫn có thể bỏ sót các mảnh vết hoặc nối nhầm hai vết khác nhau.

Tôi đề nghị M7 quy định các phép đo riêng:
Chỉ số	Đo điều gì	Vai trò
skeleton_precision	Tỉ lệ đường tâm dự đoán nằm gần đường tâm GT	Chính cho vết mảnh
skeleton_recall	Tỉ lệ đường tâm GT được dự đoán bắt được	Chính cho vết mảnh
clDice	Độ tương hợp cấu trúc đường tâm	Chẩn đoán bổ sung
centerline_distance_p50/p95	Khoảng cách đường tâm đối xứng, theo pixel	Chính/chẩn đoán
boundary_f1_tolerance_1px	F1 biên trong dung sai 1 px	Chẩn đoán
fragment_recall	Tỉ lệ mảnh GT được bắt trúng	Chính cho vết đứt đoạn
false_connection_rate	Tỉ lệ nối nhầm các vết riêng biệt	Chẩn đoán lỗi gộp

Điều kiện bắt buộc: phải định nghĩa cách tạo skeleton, cách xử lý nhánh, khoảng cách đối xứng và quy tắc ghép mảnh. Nếu không, cùng một mask có thể cho kết quả khác nhau theo implementation.

Tôi cũng đề nghị tách các nhóm SCRATCH theo bề rộng pixel (1 px, 2 px, 3 px, lớn hơn 3 px). Không nên gộp mọi scratch vào một điểm tổng.

mask_coverage vẫn phải báo trên toàn bộ vết thật, bao gồm NO_VALID_MASK; các chỉ số chất lượng mask chỉ tính trên phần có mask hợp lệ. Đây là hai câu hỏi khác nhau: có mask cho vết không và mask đã tạo có đúng không.
6. M11 — 30 vết độc lập có quá cao với lớp hiếm?
Sửa về cách báo cáo; chưa đủ cơ sở để giảm ngưỡng 30.

Lưu ý: tệp hiện tại không có M11. Quy tắc 30 nhóm đã có ở §3.7 và N6 của §3.15: lớp dưới 30 vết giữ trạng thái INCONCLUSIVE cho kết luận theo lớp/L2/L3.

Với LineVue chỉ có 1–9 vết ở lớp hiếm, đòi 30 vết để PASS có thể khiến nhiều lớp không được nghiệm thu trong giai đoạn đầu. Nhưng giảm xuống 5 hoặc 10 mà không có căn cứ về độ rộng KTC và số video độc lập sẽ tạo ra cảm giác chắc chắn giả.

Tôi đề xuất ba mức:
Mức	Điều kiện	Trạng thái được phép
Thăm dò	1–9 vết	EXPLORATORY; chỉ mô tả, không PASS
Bằng chứng sơ bộ	10–29 vết	PRELIMINARY; báo KTC, số video và cảnh báo thiếu dữ liệu
Đủ ngưỡng hiện hành	≥30 vết	Có thể xét YES/NO nếu các điều kiện độc lập và KTC khác cũng đạt

Đây là phân tầng báo cáo, không phải thay ngưỡng 30 bằng các ngưỡng PASS mới.

Đặc biệt, “30 vết độc lập” không thể chỉ là 30 box. Phải đếm theo mã vết và cụm/video vật lý theo giao thức; 30 vết trong cùng một đoạn cáp không tương đương 30 quan sát độc lập. Nếu một lớp chỉ xuất hiện trong một video, quy tắc LineVue B3 hiện hành vẫn cần được áp dụng.
7. M10 + M2 — Có khiến dự án không bao giờ kết luận trước video mới?
Đồng ý về nguyên tắc hai cổng; sửa cách mô tả lộ trình.

Với tình trạng được nêu trong phiếu:
- TG-LV-v1 (_14) có hạn chế và development_unseen không đạt.
- EF-LV-p09 là pilot, chưa phải EF sạch.
- Hydro không có TG hợp lệ cho cổng.
Do đó, hiện tại chưa thể đưa ra kết luận good enough chính thức theo hai cổng. Đây là kết quả đúng của thiết kế, không phải lỗi của hàm chấm.

Nhưng dự án vẫn có thể tiếp tục mà không chờ Gold mới cho mọi việc:
Công việc	Tập có thể dùng	Kết luận được phép
Kiểm tra code, tính đúng chỉ số, regression	dữ liệu dựng tay và tập phát triển	Kết luận về implementation
So phiên bản/model	VA	Kết luận DEV/Validation, không nghiệm thu
Phân tích chất lượng tham khảo	TG-LV-v1	Kết quả tham khảo, không PASS
Thử quy trình và đo thao tác sơ bộ	EF-LV-p09	Pilot, không PASS cổng 2
Nghiệm thu chất lượng	TG LineVue mới đạt cờ	Có thể xét cổng 1
Nghiệm thu công người	EF sạch, đúng vai trò	Có thể xét cổng 2

Lối đi hợp lệ: thu thập video LineVue mới, xác định physical segment và lineage trước khi mở dữ liệu; phân vai TG và EF trước khi chạy hệ thống. Tập TG dùng chấm chất lượng; tập EF dùng đo thời gian và thao tác. Không lấy cùng một kết quả vận hành để vừa chọn cấu hình vừa tự nghiệm thu.

Cần tránh một hiểu nhầm: “video mới” chưa tự chứng minh physical_segment_independent. Phải có xác nhận đoạn cáp vật lý khác và lịch sử tiếp xúc với model/development.

Một khi có TG hợp lệ nhưng chưa có EF hợp lệ, cổng 1 vẫn có thể được báo YES/NO/INCONCLUSIVE; tổng thể vẫn NOT EVALUABLE hoặc chưa thể giao hàng. Không được xóa kết quả cổng 1 chỉ vì thiếu cổng 2.
8. Canary C41–C49: còn thiếu phản chứng nào?
Sửa. C41–C48 hiện tại có ích, nhưng bao phủ chưa đủ các lỗi có thể làm sai kết luận.
Canary đề xuất	Đầu vào / tình huống	Kết quả bắt buộc
C49 — Mất độc lập vật lý	model_unseen=true, development_unseen=true, nhưng physical_segment_independent=false hoặc UNKNOWN	NOT EVALUABLE; không được PASS
C50 — Hai cổng độc lập	TG hợp lệ, EF thiếu	Gate 1 vẫn có trạng thái riêng; Gate 2 NOT EVALUABLE; overall không YES
C51 — EF pilot không hợp lệ	Có EF nhưng dataset_role hoặc điều kiện độc lập không đạt	Gate 2 NOT EVALUABLE, không coi “có file EF” là “có EF hợp lệ”
C52 — Khác hash nhưng cùng lineage	Nguồn đề xuất khác hash nhưng cùng checkpoint/dữ liệu train hoặc đã xem Gold	Không được tự coi là độc lập; đánh dấu tham khảo/NOT EVALUABLE theo policy
C53 — Zero human-added	Gold không có box nguoi_them	R_nguoi_them=NOT_AVAILABLE; không tính recall bằng 0 và không tính chênh lệch như một số hợp lệ
C54 — Mất provenance	Box Gold không có nguồn may_de_xuat hoặc nguoi_them	Từ chối chỉ số M6 hoặc báo số không phân loại; không tự gán nguồn
C55 — Class absent vs class unsupported	Một lớp không thuộc phạm vi hỗ trợ; một lớp thuộc phạm vi nhưng không có mẫu	Trạng thái khác nhau; không gom cả hai thành NOT_AVAILABLE
C56 — Mask coverage bằng 0	Có vết thật nhưng tất cả là NO_VALID_MASK	Coverage = 0; mask quality = NOT EVALUABLE; không có IoU giả
C57 — SCRATCH 1 px lệch một pixel	Hai mask có đường tâm lệch 1 px	Báo skeleton/centerline/boundary metrics theo dung sai; không để Dice đơn độc quyết định
C58 — Hai mảnh bị nối nhầm	Mask dự đoán nối hai vết tách biệt	Fragment/false-connection metric phải phát hiện; không chỉ báo IoU tổng
C59 — Ngưỡng PROVISIONAL	Hai cổng đều YES nhưng threshold policy còn PROVISIONAL	Không được gọi là nghiệm thu chính thức
C60 — Mẫu hiếm	Lớp có 1–9 hoặc 10–29 vết	Báo EXPLORATORY/PRELIMINARY; không PASS theo lớp
C61 — Gộp nguồn che lỗi	Hydro tốt, LineVue kém; số gộp vẫn cao	Không được đưa số gộp thành kết luận cổng
C62 — Nguồn không hợp lệ nhưng số đẹp	Tập có recall cao nhưng M5 không đạt	Kết quả vẫn tham khảo/NOT EVALUABLE

C49 là ca quan trọng nhất để bổ sung ngay, vì nó trực tiếp kiểm tra cờ độc lập vật lý. Các C50–C62 là đề xuất của tôi; chưa phải các canary đã được duyệt.

Bảng ưu tiên sửa
Mức	Việc cần làm	Vị trí
P0	Thêm M11/C49 hoặc sửa phiếu gửi để khớp chính xác với tệp M1–M10/C41–C48	§3.16, lịch sử, câu hỏi Andy
P0	Tách trạng thái từng cổng và trạng thái tổng; quy định ưu tiên NO / NOT EVALUABLE / INCONCLUSIVE	M2–M3, đầu ra code
P0	Ghi rõ M7 thay N12 phần nào; sửa phạm vi mask tại §2 và §3.3	§2, §3.3, §3.15, M7
P0	Định nghĩa đầy đủ bốn điều kiện B4 được viện dẫn và cách kiểm tra cờ prior_proposal_exposure	M5
P0	Bổ sung phân biệt lớp không hỗ trợ với lớp thuộc phạm vi nhưng không có mẫu	§3.7, M9
P1	Mở rộng M4 để ghi model family, checkpoint, dữ liệu train, lịch sử exposure và provenance	M4–M5
P1	Thay chênh lệch recall đơn thuần bằng báo cáo theo provenance/lớp/video và audit độc lập	M6
P1	Bổ sung skeleton precision/recall, clDice, centerline distance, fragment recall và false connection	M7
P1	Bổ sung các mức báo cáo thăm dò cho lớp hiếm, nhưng không hạ ngưỡng PASS 30	§3.7, N6, M11 nếu có
P1	Thêm C50–C56, C59–C62	§3.16
P2	Thêm C57–C58 cho SCRATCH siêu mảnh và lỗi nối mảnh	M7, canary
P2	Bổ sung báo cáo so sánh theo kích thước vết và độ rộng SCRATCH	§3.11, M7
P2	Tách audit thống kê M6 thành một báo cáo leakage riêng	M6

Kết luận duyệt
Tôi đồng ý duyệt hướng kiến trúc, nhưng chưa khuyến nghị duyệt nguyên trạng §3.16 để code hoàn tất.

Có thể chuẩn bị cấu trúc code và viết test đỏ cho các phần đã rõ: version/hash, phân vai tập, trạng thái không-âm, mask coverage và phân tầng báo cáo. Nhưng cần xử lý P0 trước khi chốt implementation.

Ba lưu ý về thẩm quyền:
- Đây là cross-check kỹ thuật, không phải quyết định của Andy.
- M5–M7 vẫn là mức 2 theo chính tài liệu, chờ README EXP-113 v1.1/T47 được duyệt.
- Không thể suy ra LineVue đã có TG sạch hoặc EF sạch từ thiết kế này; dữ liệu hiện tại chỉ đủ để báo cáo tham khảo/pilot theo những điều kiện bạn nêu.
Chốt quan trọng nhất: sửa M3 thành trạng thái theo từng cổng, sửa phạm vi M7/N12, và làm rõ B4/M5. Sau đó mới nên dùng §3.16 làm hợp đồng code.