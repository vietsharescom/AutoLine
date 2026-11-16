ôi đã đối chiếu trực tiếp §3.16, M1–M10 và các canary C41–C48 trong ALN-FID-000 v0.9 / v1.0 DRAFT.

Kết luận: APPROVE HƯỚNG CODE — CÓ ĐIỀU KIỆN, chưa duyệt merge hoặc nghiệm thu.

10 mục M1–M10 có cấu trúc hợp lý và nhất quán với mục tiêu tách chất lượng kỹ thuật khỏi hiệu quả công người. Tuy nhiên, trước khi code hoàn tất, cần khóa một số hành vi để tránh code chạy đúng test mẫu nhưng sai ở các trường hợp thực tế.
1. Cross-check M1–M10
Mục	Kết quả	Nhận xét
M1 — Đóng băng phiên bản	Đạt hướng	Cần hash đủ toàn bộ cấu hình suy luận và tiền xử lý, không chỉ model/code/prompt/policy/cây lớp.
M2 — Hai cổng 33/34	Đạt hướng	TG chỉ chấm chất lượng; EF chỉ chấm công người. Không được dùng một tập thay cho tập kia.
M3 — NOT EVALUABLE	Cần khóa logic	Phải tách trạng thái từng cổng khỏi trạng thái tổng. Thiếu EF không được xóa kết quả cổng 1 đã chấm được.
M4 — Nguồn đáp án	Đạt hướng	Đáp án do người verify; nguồn đề xuất phải đóng băng và khác bản đang chấm. Cấm dùng output của chính bản đang chấm làm GT.
M5 — Cờ độc lập	Cần kiểm tra schema	Phải kiểm đủ tổ hợp, không chỉ kiểm một cờ thiếu như C42. Bốn điều kiện B4 phải có bằng chứng trong manifest.
M6 — Recall phần người thêm	Cần khóa định nghĩa	Cần định nghĩa rõ phép ghép và mẫu số; trường hợp không có box người thêm phải xử lý riêng.
M7 — Mask coverage trước	Đạt hướng	Đúng khi NO_VALID_MASK vẫn nằm trong mẫu số coverage; IoU chỉ tính trên vùng có mask hợp lệ và có RP đối chiếu.
M8 — Trạng thái không phải âm	Đạt	Không biến NO_VALID_MASK, UNREVIEWED, UNCERTAIN thành TN hoặc confirmed clean.
M9 — Báo nguồn × cáp × lớp	Cần khóa đầu ra	Báo đủ phân tầng và mã tập; không suy ra quyền PREFILL chỉ từ bảng báo cáo.
M10 — Tập nào chấm gì	Cần khóa ranh giới	VA không được biến thành tập nghiệm thu; cần phân biệt chọn ứng viên, đánh giá phát triển và cổng cuối.

2. Các điểm cần sửa trước khi hoàn tất code
P0 — M1: hash phải đại diện đúng hệ thống được chấm.

Ngoài các trường đã liệt kê, cần bao gồm cấu hình preprocessing, resize/tiling, NMS, confidence threshold, inference parameters và các feature/rule version thực sự tham gia quyết định. Nếu một thành phần có thể làm thay đổi output mà không đổi hash, M1 chưa bảo đảm đóng băng.

P0 — M3: không gộp trạng thái hai cổng.

Nên có kết quả độc lập:
- gate_1_status: kết quả chất lượng trên TG.
- gate_2_status: kết quả công người trên EF.
- overall_status: chỉ YES khi cả hai YES.
Ví dụ: TG hợp lệ và cổng 1 đạt, nhưng không có EF → cổng 1 vẫn có thể là YES; cổng 2 và tổng là NOT_EVALUABLE. Không được biến cổng 1 thành NOT_EVALUABLE chỉ vì thiếu EF.

P0 — M5: kiểm tra tổ hợp, không chỉ kiểm từng cờ.

C42 hiện chỉ kiểm trường hợp thiếu development_unseen. Cần thêm test thiếu lần lượt model_unseen, physical_segment_independent, từng điều kiện B4 và trường hợp manifest khai TRUE nhưng thiếu bằng chứng lineage.

annotation_blind không bắt buộc theo quyết định thiết kế; nhưng prior_proposal_exposure phải được lưu và không được bỏ qua. Nếu không xác minh được điều kiện độc lập, phải là NOT_EVALUABLE, không tự mặc định TRUE.

P0 — M6: tránh recall không có mẫu số hoặc so sánh lệch tập.
- R_nguoi_them chỉ tính trên các GT có provenance nguoi_them.
- Phải dùng cùng quy tắc ghép, IoU, lớp và cấu hình chấm như R tổng.
- Nếu không có box nguoi_them, trả NOT_AVAILABLE/NOT_EVALUABLE, không chia cho 0.
- Báo số lượng box người thêm và phân tầng theo nguồn × cáp × lớp để thấy khi hai nhóm có phân bố khác nhau.
Ngưỡng chênh 0,20 và số lượng 10 vẫn là TẠM, không hard-code thành luật nghiệm thu chính thức.

P0 — M7: tách coverage khỏi chất lượng mask.
- mask_coverage = số vết thật có mask hợp lệ / tổng số vết thật.
- NO_VALID_MASK vẫn thuộc mẫu số.
- Mask IoU/boundary chỉ tính trên vết có mask hợp lệ và có Reference Pixel GT tương ứng.
- Không có RP thì chất lượng mask phải NOT_EVALUABLE, không lấy mask legacy Hydro chưa xác minh làm chuẩn.
Đối với SCRATCH, cần giữ metric đường tâm và bắt mảnh như hướng đã nêu; ngưỡng khoảng cách/độ phủ phải có phiên bản riêng, không tự thêm vào FID-000.

P1 — M9/M10: giữ ranh giới quyền sử dụng tập.
- M9 chỉ báo cáo phân tầng; PREFILL vẫn cần cổng theo nguồn × lớp và cổng công người theo quy định.
- M10 cần bảo đảm VA không được dùng làm Test Gold hoặc báo cáo nghiệm thu. CA dùng chỉnh ngưỡng; TG dùng cổng 1; EF dùng cổng 2; RP dùng đối chiếu mask; TR/LG không chấm cổng.
- Nếu dùng VA để chọn model, báo cáo phải ghi rõ đó là lựa chọn/phát triển, không phải kết quả nghiệm thu độc lập.
3. Đánh giá canary C41–C48
Canary	Kết quả cross-check	Bổ sung cần thiết
C41 — Thiếu hash	Đúng: từ chối chấm	Thêm thiếu fid000_version, mã/phiên bản tập và hash từng thành phần bắt buộc.
C42 — Thiếu development_unseen	Đúng: NOT_EVALUABLE	Mở rộng thành ma trận thiếu từng cờ M5 và trường hợp thiếu bằng chứng.
C43 — Không có EF	Đúng: cổng 2 NOT_EVALUABLE	Kiểm tra cổng 1 vẫn giữ kết quả độc lập.
C44 — Dùng box của bản đang chấm làm đáp án	Đúng: từ chối	Kiểm cả mask, không chỉ box; kiểm hash nguồn đề xuất.
C45 — 5 box người thêm	Đúng: bật cờ không đủ mẫu	Thêm trường hợp 0 box và đúng 10 box; 10 là ngưỡng TẠM.
C46 — 10 vết, 4 NO_VALID_MASK	Đúng: coverage = 0,6; IoU trên 6 vết	Thêm trường hợp 0 mask hợp lệ và thiếu RP.
C47 — UNREVIEWED	Đúng: không vào khung sạch	Thêm UNCERTAIN và NO_VALID_MASK.
C48 — VA bị gọi là nghiệm thu	Đúng: test phải thất bại	Kiểm cả báo cáo tổng hợp và API xuất trạng thái cổng.

Các kết quả bắt buộc này khớp với thiết kế M1–M10 trong §3.16. ALN-FID-000_20261029_THUOC_DO.md

4. Phạm vi cho phép code
Có thể bắt đầu code
Tôi chấp thuận triển khai theo phạm vi sau:
1. Code M1–M10 theo thiết kế hiện tại.
2. Sửa các điểm P0 nêu trên trước khi coi implementation hoàn tất.
3. Viết test đỏ trước cho C41–C48 và các ca bổ sung.
4. Chạy regression toàn bộ canary C01–C40, không làm thay đổi hành vi v0.9 đã duyệt.
5. Giữ FID-000 v1.0 ở trạng thái DRAFT cho tới khi Andy duyệt QĐ109; v0.9 tiếp tục có hiệu lực.
Chưa được suy ra từ việc duyệt code: ngưỡng M6 đã chính thức, Gold mới đã hợp lệ, mask Hydro legacy đã thành RP, hoặc hệ thống đã đạt good enough.
5. Checklist trước khi báo hoàn tất
- [ ] M1 hash đầy đủ và từ chối khi thiếu.
- [ ] M2/M3 có trạng thái riêng cho hai cổng và trạng thái tổng.
- [ ] M4 chặn cả box và mask của bản đang chấm.
- [ ] M5 kiểm đủ tổ hợp độc lập và lineage.
- [ ] M6 xử lý mẫu số bằng 0, số lượng nhỏ và provenance.
- [ ] M7 tách mask coverage khỏi mask quality.
- [ ] M8 không biến trạng thái chưa đánh giá thành âm.
- [ ] M9 báo đúng source × cable × class và mã tập.
- [ ] M10 chặn VA/TR/LG khỏi cổng nghiệm thu.
- [ ] C41–C48 cùng regression C01–C40 pass.
Phán quyết cuối: duyệt hướng và cho phép code M1–M10, với các điều kiện P0 là tiêu chí hoàn tất bắt buộc. Khi có diff score.py, stats.py và tests/test_score.py, cần review code thực tế trước khi duyệt merge; hiện tại tôi mới cross-check đặc tả, chưa kiểm tra implementation.