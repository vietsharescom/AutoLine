Phản biện kế hoạch AutoLine (ALN-RPT-001 v1.0 + bản đồ PDF)
Kết luận chung: Kế hoạch đã có gold, holdout chạy một lần, luật thắng ghi trước và cổng kiểm bằng code. Nhưng nó đang tối ưu cho thủ tục, chưa tối ưu cho câu trả lời mà dự án cần sớm nhất: vòng James có tiết kiệm giờ người gán trên LineVue không. Bên dưới có 6 chỗ thiếu, 4 chỗ trình tự chưa tối ưu và 4 lỗi trên chính trang tự sinh.

Phần đánh giá dựa trên: PDF và README Andy gửi, D:\AutoLine\docs\iso\SRS.md (Claude đã đọc tệp thật, chỉ đọc) và bài học LVL.

A. Thiếu (xếp theo mức ảnh hưởng)
A1. Chưa có FID "thước đo". Đây là chỗ thiếu nặng nhất.

E2 tên là "Gold + thước đo", nhưng không có cổng nào khoá thước. Ngưỡng OPN-07 được để "chốt trong từng FID".

Vì sao nguy hiểm: ở LVL, thước đổi giữa chừng (v1.5 → GT1/GT2 → VALID v2), nên số trước và số sau không so được với nhau (RPT-026, CA-067). Nếu mỗi FID tự chốt ngưỡng thì cổng "Good enough?" (ACC-04a) và luật −20 % (S1-004) có thể bị chỉnh cho vừa kết quả.

Đề xuất: thêm FID-000 thước đo trước FID (a). FID này khoá:

cách ghép box (IoU 0,3? OBB hay box thẳng?), R@10, P, chấm theo lớp, có tính other hay không;
đơn vị đếm (theo vết hay theo cặp vết–lớp);
ngưỡng Good enough và ngưỡng INCONCLUSIVE.
Mọi EXP sau đó chỉ trỏ về FID-000.

A2. Chưa có kịch bản "lớp mới". Đây là lõi của slide 1.

Slide James nói về cold start cho lớp mới. Kế hoạch lại xử lý cả 7 lớp Hydro như lớp đã có dữ liệu, và model nền (C) còn được train gộp.
Vì sao: khi đó "đạt slide 1" chỉ chứng minh được trường hợp lớp cũ, đúng loại "quy trình đạt ≠ mục tiêu dự án" mà ACC-04 vừa tách ra. James sẽ hỏi: khách mới có lớp chưa từng thấy thì sao?
Đề xuất: thêm EXP bỏ một lớp ra (ví dụ welded hoặc bent): giấu lớp đó khỏi model nền, chạy VLM → SAM 3 → cổng, rồi đo giờ người đến lúc có đủ nhãn. Không cần thêm dữ liệu.
A3. FID (b) chưa nói cỡ bộ kiểm LineVue.

Vì sao: S1-004 đòi "giờ −20 % và không giảm recall". Ở LVL, VALID chỉ có 15 ảnh và GT3 có 24 ảnh, nên nhiều kết quả bị INCONCLUSIVE. LineVue có 2.241 ảnh nhưng chụp từ ít video. Đơn vị độc lập thật là video hoặc mặt cáp, không phải ảnh, nên sau khi chia validation / test / holdout có thể mỗi phần còn rất ít.
Đề xuất: FID (b) phải ghi số vết tối thiểu cho mỗi lớp trọng yếu ở mỗi phần, tính ngược từ khoảng tin cậy mong muốn. Thiếu thì phải nói thẳng là "lớp X không chấm được" ngay từ đầu.
A4. Chưa có quy trình vẽ gold: vẽ mù và có lượt rà vết sót.

Vì sao: ở LVL, task 44 lộ ra 132 vết sót trên ảnh đã vẽ (CA-067), và thước P bị thấp giả. Gold do một người vẽ một lượt sẽ lặp lại lỗi đó.
Đề xuất: FID (b) ghi rõ hai lượt:
Lượt 1 vẽ mù, không có nháp. Lượt này dùng được luôn làm mốc S1-007, một lần công cho hai việc.
Lượt 2 rà vết sót bằng crop do model gợi ý (cách E3 ở LVL). Ghi số vết thêm ở lượt 2 làm chỉ số độ sót của gold.
A5. Chưa có việc dựng CVAT riêng cho AutoLine.

QĐ 13 / PA-010 yêu cầu CVAT riêng, và N2 (Andy vẽ) cần CVAT, nhưng không dòng nào trong ke_hoach làm việc này.
Vì sao: đây là việc chặn đường găng mà không ai được giao.
A6. Chưa có ngân sách giờ Andy, GPU và tiền.

Andy là nguồn chậm nhất: duyệt 6 FID, vẽ bộ kiểm mới, sửa nháp ở N3, trả lời K10. Kế hoạch không ghi số giờ cho việc nào.
Ở LVL, giờ thật bằng khoảng ×3 giờ ước (CA-067).
Còn thiếu thêm hai cổng chi tiền / tải lớn: tải Qwen trên 1 GB và khoá GPT (Y-08). Cả hai cần Andy duyệt nên phải có trong kế hoạch.
B. Trình tự chưa tối ưu
B1. Đường găng đang bị khoá sai chỗ.

Chuỗi hiện tại: A3 → A4 → N1 → N2 → A5 → N3 → A6. Andy chỉ bắt đầu vẽ sau khi Claude chép xong code và dựng xong bộ lớp.
Vì sao sai:
Thu gọn khung (N1) chỉ cần đọc video, sha256 và hình học. Nó không cần autoline.project.yaml (A4).
Vẽ mù cũng không cần model.
Đề xuất:
Chuyển N1 lên ngay sau FID (c) và phần hình học tối thiểu của 3a.
Cho Andy vẽ (N2) song song với A3 / A4.
Qwen benchmark (EXP-003) chạy lúc GPU rảnh trong khi Andy vẽ, đúng cách QĐ 154 ở LVL.
Làm vậy tiết kiệm được cả đoạn A3 + A4 trên đường găng.
B2. Cổng phase đang chặn bằng việc chưa cần.

P1 không qua được nếu thiếu FID-004 kho gộp và EXP-002 48 vs 75 px.
Kho gộp chỉ phục vụ model nền (P3). EXP-002 cần một model đã train, tức là cần gold và train. Để hai việc này trong P1 làm P1 bị treo vô lý.
Đề xuất:
Giữ FID-003 (cách chuẩn hoá) ở P1.
Chuyển FID-004 và EXP-002 sang P3 (E8).
B3. Quá nhiều hạ tầng trước tín hiệu đầu tiên.

Trước khi có bất kỳ số nào trên dữ liệu thật, kế hoạch đòi 6 FID, 2 đợt chép code và 7 nhánh nhập dữ liệu.
LVL đã biết zero-shot FAIL và nháp RF-DETR chỉ đạt R@10 0,52. Vì vậy nhiều khả năng cổng đi nhánh NO, và giá trị thật nằm ở vòng Stage 1 → Stage 2.
Đề xuất:
Ngay khi có khoảng 30–50 ảnh bộ kiểm mới, chạy một lát mỏng: baseline A + zero-shot (đã có code ở LVL; chép đúng phần cần).
Biết sớm nhánh nào thì mới biết nên đầu tư vào nhánh nào.
Chép code theo nhu cầu (EXP kế tiếp cần module nào thì chép module đó), không chép theo đợt.
B4. Hỏi James về gộp dữ liệu (R-P02 / PA-004) đang để tới A6.

Vì sao: gộp train lệch với slide 1 và ảnh hưởng thiết kế từ FID (d) / (e) trở đi. Hỏi chỉ tốn một câu trong buổi họp (K10). Nếu James nói không thì phải làm lại cả nhánh model nền.
Đề xuất: hỏi ngay, trước khi viết FID (d) / (e).
Thêm một ý nhỏ: A2 còn tải DS-003 / 004 / Wire Rope qua mạng. Nên đặt điều kiện "chỉ nhập khi FID (e) có dùng", nếu không thì bỏ, để A2 đóng sớm và E1 xong.

C. Lỗi trên chính trang tự sinh (đã thấy trong PDF và README)
#	Lỗi	Vì sao cần sửa
C1	"dữ liệu đến ." để trống ngày	Không biết trang cũ hay mới. test_progress nên đỏ khi ô này trống
C2	Bảng vòng James ghi "0. Kho dữ liệu ❌ chưa làm", trong khi E1 ghi 2/3 và A2 ghi đã nhập ALN-DS-002…006	Hai bảng trên cùng một trang mâu thuẫn nhau; trạng thái bước trong pipeline_map.yaml chưa cập nhật
C3	Bước 4 ghi "nguồn model chờ OPN-04", trong khi A5 và SRS v1.x ghi OPN-04 đã đóng	Câu cũ còn sót lại
C4	6 cổng ghi "chờ người xác nhận", ví dụ holdout khoá sha256 và split_audit xanh	Các cổng này kiểm được bằng code: so sha256 với manifest, đếm sổ lượt đọc, kết quả test split_audit. Để người xác nhận là đi ngược nguyên tắc "kiểm bằng code" của chính SRS (ACC-02)
Ngoài ra, cột "Liên quan" trong PDF toàn "—", trong khi README có a_data / a_gold…, tức là bản HTML không hiện cột này.

D. Trình tự đề xuất (tóm tắt)
FID-000 thước đo, FID (a) chia gold Hydro, FID (b) bộ kiểm LineVue (có cỡ mẫu và quy trình vẽ hai lượt). Song song: hỏi James về gộp dữ liệu và dựng CVAT AutoLine.
N1 thu gọn khung (chạy CPU), rồi Andy vẽ mù (đồng thời lấy mốc S1-007). Song song: Claude làm A3 / A4 và chạy Qwen benchmark lúc GPU rảnh.
Lát mỏng: baseline A + zero-shot trên bộ kiểm mới để biết nhánh YES / NO.
EXP lớp mới (bỏ một lớp ra), rồi N3 phân xử.
Kho gộp, EXP 48 vs 75 px, model nền (P3), cuối cùng là holdout chạy một lần (P4).
Theo QĐ 175, LVL chỉ được ghi vào ALN-RPT-002. Andy muốn Claude chép phần nào vào đó (A, B, C hay cả ba), hay để phiên AutoLine tự xử lý?