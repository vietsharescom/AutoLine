Duyệt sơ đồ kiến trúc AutoLine — bản v1.7 nháp
Đồng ý kiến trúc tổng thể
 Duyệt có điều kiện — chưa duyệt phát hành v1.7


Tôi đã đọc sơ đồ Mermaid đính kèm, gồm luồng Cold Start, Good Enough, Stage 1, Stage 2 và các cập nhật v1.7. Đây là bản v1.7 NHÁP, chưa thay thế bản hiện hành; chính phần chú thích đầu sơ đồ cũng ghi đang chờ Andy duyệt. Pasted text.txt


Kết luận: Tôi đồng ý hướng kiến trúc mới. Những thay đổi quan trọng đã được thể hiện đúng: RF-DETR + pixel tạo candidate; GPT là VLM Gateway chứ không còn là detector chính; GPT Discovery vẫn có vai trò phụ trợ; Gold được giữ riêng và chấm sau khi đóng băng; hai cổng chất lượng và công người tách biệt; Stage 2 được duyệt riêng.

Tuy nhiên, tôi chưa đề nghị chốt bản v1.7 trước khi sửa 6 điểm P0 dưới đây.
1. Những phần tôi đồng ý duyệt
Thành phần	Đánh giá
Phân vai dữ liệu DEV / CALIBRATION / EF / TEST GOLD	Đồng ý
 Phân vai trước khi xem nháp, không ép đủ bốn tập nếu chưa có video độc lập
K0 — tri thức nền	Đồng ý
 Chuẩn là cây lớp AutoLine + REF-018; Hydro không được nâng thành Gold hoặc chuẩn hình học
RF-DETR + Pixel + GPT Discovery	Đồng ý
 Các nguồn cùng tạo candidate, giữ lineage và không loại proposal chỉ vì điểm thấp
GPT Classification + Decision Policy	Đồng ý
 GPT gọi lớp; máy đo đặc tính; chính sách quyết định trạng thái, không bỏ phiếu ngầm
Feature Card	Đồng ý
 Mặc định DESCRIPTIVE_ONLY; chỉ VALIDATED theo lớp × miền × cáp
PREFILL L1/L2/L3	Đồng ý
 L1 REVIEW, L2 điền sẵn có người xác nhận; L3 chưa lớp nào được bật
SAM 3 sau xác nhận	Đồng ý
 Không biến mask SAM thô thành GT
Gold sau đóng băng	Đồng ý
 Không dùng Gold để train hoặc điều chỉnh trong lúc chấm
Hai cổng Good Enough	Đồng ý
 Gate 1 chỉ lấy Gold; Gate 2 chỉ lấy tập đo công
Stage 2	Đồng ý
 Tách Validation Stage 2, kiểm nhãn trước train và chỉ chọn model trên Validation

Đặc biệt, tôi đánh giá cao việc giữ nguyên các mã James [J1-n] và [J2-n]: sơ đồ đã giữ được mạch Cold Start → Stage 1 → Stage 2 thay vì biến thành một pipeline rời rạc.
2. Sáu điểm P0 phải sửa trước khi chốt v1.7
P0-1 — RP Pixel GT đang có mũi tên vào ô đo đặc tính
Hiện sơ đồ có:

14r REFERENCE PIXEL GT → 14 Đo đặc tính từng candidate

Đây là điểm cần sửa quan trọng nhất.

RP-HY-v1 và RP-LV-v1 của EXP-139 là tập Reference để đo và kiểm chứng khả năng bám pixel. Không được để mũi tên khiến người đọc hiểu rằng Reference Pixel GT được đưa vào luồng inference, hoặc dùng để hiệu chỉnh chính kết quả đang được chấm.

Sửa đề xuất:
- Bỏ mũi tên 14r → 14.
- Thêm một nút riêng: 14s · Pixel Engine Evaluation.
- Nối 14r → 14s.
- Nối output pixel engine đã đóng băng từ ô 11/27 hoặc cấu hình đo tương ứng vào 14s.
- 14s báo coverage, mask quality, skeleton và các metric theo lớp × nguồn.
- Không nối output đánh giá ngược vào quyết định sản xuất cho đến khi có EXP và phê duyệt riêng.
Như vậy, RP là Reference độc lập, không phải đầu vào của chính hệ thống đang được đánh giá.
P0-2 — Ô 28 cần đóng băng đầy đủ cấu hình có thể làm thay đổi kết quả
Ô 28 hiện ghi model, prompt, profile, feature code, ngưỡng, policy và cấu hình. Tôi đồng ý nhưng danh sách chưa đủ rõ để tái lập một lần chấm.

Bổ sung vào cấu hình đóng băng:
- Model/checkpoint và hash.
- Class tree, taxonomy và annotation specification.
- Preprocessing, resize, crop/tiling và chuẩn hóa ảnh.
- RF-DETR inference parameters, NMS/dedup và candidate filtering.
- Pixel engine, SAM 3, phiên bản thuật toán và tham số.
- DINOv2 checkpoint, logistic model và feature code.
- Prompt, Class Card, RAG snapshot nếu bật.
- Cable profile, decision policy, threshold và runtime configuration.
- Dataset manifest và hash dữ liệu đầu vào.
Điều kiện: thay đổi bất kỳ thành phần nào ảnh hưởng kết quả thì phải sinh fid000_version hoặc system_version mới. Không được dùng tên phiên bản giống nhau cho hai cấu hình khác nhau.
P0-3 — Ô 28a phải thể hiện rõ các điều kiện chấp nhận Test Gold
Ô 28a đã có “4 cờ độc lập + prior_proposal_exposure”. Đây là đúng hướng, nhưng chữ “4 cờ” chưa đủ để người triển khai biết chính xác điều kiện nào bắt buộc.

Theo hướng đã thảo luận ở FID-002, cần ghi cụ thể:
- model_unseen
- development_unseen
- physical_segment_independent
- Bốn điều kiện B4 theo đúng định nghĩa FID-002.
- annotation_blind và prior_proposal_exposure phải được ghi nhận riêng; không đánh đồng chúng với tính độc lập của dữ liệu.
Không suy ra physical_segment_independent chỉ từ việc khác video. Cần xác định quan hệ giữa các video và đoạn cáp vật lý.

Nếu một cờ bắt buộc thiếu hoặc không xác minh được, không được coi Gold đó là hợp lệ để PASS.
P0-4 — Ô 35a NOT EVALUABLE cần phân biệt thiếu Gold với thiếu tập đo công
Hiện ô 35a ghi chưa có Gold độc lập hợp lệ. Nhưng theo FID-000 §3.16 M3, Gate 1 và Gate 2 có thể thiếu điều kiện độc lập với nhau.

Tôi đề nghị:
- Thiếu TG hợp lệ → Gate 1 NOT_EVALUABLE.
- Thiếu EF hợp lệ → Gate 2 NOT_EVALUABLE.
- Không xóa kết quả Gate 1 chỉ vì Gate 2 chưa có dữ liệu.
- Overall GOOD_ENOUGH = NOT_EVALUABLE nếu thiếu một trong hai cổng bắt buộc.
- Phân biệt nguyên nhân và hành động khắc phục.
Đường khắc phục cũng phải tách:
- Thiếu Gold → bổ sung video/segment độc lập và tạo Gold mới.
- Thiếu EF → bổ sung tập đo công hợp lệ.
- Không được mặc định mọi trường hợp NOT EVALUABLE đều giải quyết bằng ô 37–38 Gold v2.
P0-5 — GPT Classification và GPT Verification không được tính thành hai nguồn độc lập
Ô 16 GPT Classification và ô 17 GPT Verification đều có GPT tham gia. Điều này hợp lý nếu chức năng khác nhau:
- Classification: đề xuất lớp.
- Verification: kiểm tra đề xuất có mâu thuẫn với Class Card/spec hay không.
Nhưng nếu cùng model, cùng prompt lineage hoặc cùng nguồn dữ liệu, đây không phải hai phiếu độc lập.

Bổ sung vào ô 17:

GPT Verification là consistency check, không phải một nguồn xác nhận độc lập với GPT Classification. Cùng lineage = một nguồn bằng chứng.

Tương tự, GPT Discovery và GPT Classification cùng dùng một model không được tính thành hai phiếu xác nhận cho cùng một vùng.
P0-6 — Ô 35 PASS không được tự động mở quyền Stage 1 nếu điều kiện theo lớp chưa đạt
Ô 35 hiện nối PASS tới ô 39 Stage 1. Điều này dễ khiến người đọc hiểu PASS toàn hệ thống đồng nghĩa mọi lớp được vận hành ở cùng mức tự động.

Trong khi kiến trúc của bạn là tự động hóa theo lớp × miền × cáp.

Sửa đề xuất:
- PASS cho phép chuyển sang Stage 1 trong phạm vi lớp, miền, cáp và cấu hình đã đạt.
- Lớp chưa đạt L2 tiếp tục L1 REVIEW.
- Lớp chưa có dữ liệu đủ tin cậy không được hưởng quyền PREFILL chỉ vì lớp khác đã đạt.
- L3 vẫn cần phê duyệt riêng và chưa được bật mặc định.
Đây là điểm cần thiết để giữ đúng chính sách QĐ 119.
3. P1 — Nên chỉnh để sơ đồ dễ vận hành hơn
Ô	Đề xuất
03–07	Ghi rõ vai trò tập được gán trước khi mở nháp; thêm physical_segment_group và lineage để kiểm tra độc lập
12–17	Bổ sung trường provenance/lineage cho từng nguồn và trạng thái NO_OPINION, CONFLICT_REVIEW, UNCERTAIN_REVIEW
14	Phân biệt đặc tính mô tả với đặc tính đã VALIDATED; đặc tính chưa xác thực không được tự động bác box
18–24	Nêu rõ mức L2 là theo lớp × miền × cáp, không chỉ theo tên lớp
25–27	Phân biệt người sửa nhãn/box với người xác nhận mask; mask SAM sau xác nhận vẫn cần lưu nguồn và lịch sử sửa
28a–30	Ghi đầy đủ provenance cho box may_de_xuat và nguoi_them; box người thêm phải được tính riêng trong recall
31–35	Hiển thị Gate 1, Gate 2 và overall status độc lập; thêm trạng thái NOT_EVALUABLE cho từng cổng
40–44	Đo công và chất lượng theo đúng lớp đang vận hành; không lấy kết quả Q4 hoặc Gold làm threshold tuning
45–53	Thêm version/hash cho model Stage 2, validation split và mỗi lần chọn model
53–54	Bàn giao phải ghi phiên bản Gold, số lần sử dụng, phạm vi lớp được phép và giới hạn bằng chứng

Một điểm nữa: ô 27 và 43 đều là SAM sau người xác nhận. Nên dùng cùng một mô tả chuẩn và cùng quy tắc provenance, để không vô tình có hai cách xử lý mask khác nhau giữa Cold Start và Stage 1.
4. P2 — Có thể để sau
- Thêm một sơ đồ con riêng mô tả chi tiết Candidate Store và lifecycle KEEP / REVIEW / REJECT.
- Mô tả riêng luồng cập nhật Cable Profile khi gặp NEAR, OOD, COLD_START.
- Thêm nhánh quản lý model registry và rollback.
- Tách sơ đồ giao diện người dùng khỏi sơ đồ kiến trúc logic để tránh quá tải.
- Bổ sung chi tiết metric EXP-139 vào sơ đồ con, không nên đưa toàn bộ skeleton/IoU/boundary vào lưu đồ tổng.
5. Bảng quyết định duyệt
Hạng mục	Quyết định
Kiến trúc tổng thể	Đồng ý
Cold Start / J1	Đồng ý
Stage 1 / J2	Đồng ý
Stage 2	Đồng ý về hướng
Gold độc lập và Good Enough	Đồng ý sau P0
Pixel Reference EXP-139	Tách khỏi inference trước khi chốt
PREFILL theo lớp	Đồng ý, phải giới hạn phạm vi
L3 tự chấp nhận	Chưa bật
Train/retrain Stage 2	README và quyết định chạy riêng
Phát hành sơ đồ v1.7	Chờ sửa P0 và Andy duyệt

Phán quyết của tôi: duyệt kiến trúc tổng thể và hướng chỉnh sửa mới nhất. Chưa duyệt bản v1.7 để thay thế sơ đồ hiện hành, chưa duyệt chạy Stage 2, chưa duyệt mở L3 và chưa duyệt quyền PREFILL hàng loạt.

Sau khi sửa 6 điểm P0, có thể đưa sơ đồ v1.7 cho Andy duyệt theo QĐ 109. Đây là ý kiến tư vấn kiến trúc, không phải quyết định phê duyệt chính thức thay Andy. Pasted text.txt


Nếu bạn gửi bản Mermaid đã sửa, tôi có thể cross-check lần cuối theo từng mũi tên và điều kiện chuyển trạng thái để xác nhận không còn luồng rò rỉ Gold hoặc dùng Reference sai vai trò.