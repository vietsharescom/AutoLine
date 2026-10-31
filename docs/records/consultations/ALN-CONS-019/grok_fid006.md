Tư vấn cẩn thận FID-006 — Cảnh sát bắt mọi người tuân luậtĐây là FID mang tính “cảnh sát” đúng nghĩa: nếu làm tốt, gần như không còn đường đi vòng để đưa ảnh gold hoặc dữ liệu bẩn vào train. Nếu làm hời hợt, toàn bộ nỗ lực chống rò trước đó trở thành hình thức. Bản v0.2 đã tiến bộ rõ (phát hiện được 3 lỗ hổng thật trong leak_guard, đưa GatePass vào, ma trận canary dày). Dưới đây là đánh giá thẳng.1. Đánh giá tổng thểĐiểm rất tốt:
Phát hiện và vá 3 lỗ hổng H1–H3 là điểm sáng lớn nhất của bản v0.2. Đặc biệt H1 (dẫn xuất bỏ trống parent) và H2 (chỉ tin manifest, không kiểm nội dung) là lỗ thật, nguy hiểm.
Thiết kế train_gate + GatePass là cách đúng: code train không được nhận đường dẫn tự do.
Không có cờ bỏ qua.
Phân biệt rõ trạng thái IMPLEMENTED_WIRED_GATE vs ENFORCED là trung thực (vì code train thật chưa có).
Ma trận canary R20 (L1–L16) rất mạnh, đặc biệt các case dẫn xuất nhiều tầng và case “khai video sạch nhưng parent là gold”.
Điểm cần thận trọng:
Phạm vi vẫn nặng (6 module + vá leak_guard + train_gate + nhiều canary).
Một số canary phụ thuộc dữ liệu gold LineVue chưa có → phải dựa vào dữ liệu dựng.
Băm lại toàn bộ tệp mỗi lần train có chi phí, dù hiện tại chấp nhận được.
Rủi ro “canary xanh khi phá” vẫn cao nếu người viết test và người viết code là một.
2. Phản biện các quyết định cốt lõiQuyết định 1: train_gate + chỉ nhận GatePass
Đây là quyết định đúng và mạnh nhất trong FID.
Nếu code train vẫn nhận manifest hoặc đường dẫn trực tiếp thì mọi guard phía trước đều có thể bị đi vòng.
Khuyến nghị: Duyệt tuyệt đối. Đây là cơ chế enforcement thực sự, không chỉ là kiểm tra.
Quyết định 2: Vá 3 lỗ hổng H1–H3
H1 (parent bắt buộc với derived): đúng và cần thiết.
H2 (so sha/pixel với gold_protected + băm lại lúc train): đúng hướng. Chỉ tin manifest là không đủ.
H3 (kiểm fold đang chấm): rất quan trọng với Hydro, vì không có “video gold” riêng.
Khuyến nghị: Duyệt. Không được nới.
Quyết định 3: Không chép split, chỉ chép một phần split_audit
Đúng. Logic split đã có ở chỗ khác; mang theo dHash toàn khung là sai (đã bị cấm).
Quyết định 4: Gold chỉ đọc qua read_for_scoring
Đúng và cần giữ vững. Mọi đường đọc khác phải bị chặn.
3. Đánh giá ma trận canaryPhần mạnh:
L1–L16 (dòng dõi dẫn xuất) là bộ canary tốt nhất trong các FID từ trước đến nay. Đặc biệt L3 (3 tầng), L4 (khai video sạch), L5 (bỏ trống parent), L14 (chép đổi tên cùng pixel).
F1–F6 và W1–W5 cover khá tốt phần fold và wiring.
ST1–ST4 (store isolation) và G1–G6 (gold) cũng đúng chỗ đau.
Phần còn yếu hoặc dễ sót:
L14 chỉ bắt cùng pixel → ảnh gold bị resize/nén nhẹ có thể lọt (đã được ghi nhận là hạn chế, thuộc họ R08). Chấp nhận được ở giai này, nhưng cần ghi rõ limitation.
Chưa thấy canary rõ ràng cho trường hợp “ảnh dẫn xuất của dẫn xuất của gold” bị khai sai transformation hoặc mất chuỗi parent giữa chừng.
Một số canary module (PJ1, SM1, SM2, D1, D2) mang tính kiểm tra cơ bản; cần đảm bảo chúng thực sự gọi đúng đường guard.
Khuyến nghị:

Ưu tiên viết và làm đỏ được nhóm L1–L16 + F1 + W1–W3 trước. Đây là trái tim của FID.4. Rủi ro thực tế xếp theo mức độ







































Rủi roMứcGhi chúCode train vẫn nhận được đường dẫn/manifest trực tiếpRất caoPhá hủy toàn bộ giá trị của GatePassH1/H2 không được vá triệt đểCaoDẫn xuất gold vẫn lọtCanary viết xong nhưng không đủ mạnh / không đỏ khi pháCaoTạo cảm giác an toàn giảBăm lại toàn bộ tệp quá chậm khi dữ liệu lớnTrung bìnhHiện tại chấp nhận đượcPhụ thuộc dữ liệu gold chưa có → test yếuTrung bìnhDùng dữ liệu dựng phải rất cẩn thậnNgười viết code và test là một → thiên vịTrung bình–CaoCần review chéo nếu có thể5. Trả lời câu hỏi cho Andy
Không chép split, chép một phần split_audit, thêm train_gate?
→ Duyệt. Đây là phạm vi đúng.
Vá 3 lỗ hổng H1–H3?
→ Duyệt mạnh. Đây là việc bắt buộc, không phải tùy chọn.
Code train chỉ nhận GatePass?
→ Duyệt tuyệt đối. Nếu không làm được điều này thì FID-006 mất đi ý nghĩa “cảnh sát”.
Chi phí băm lại tệp: chấp nhận ở quy mô hiện tại. Sau này nếu chậm có thể tối ưu bằng cache sha + kiểm tra mtime/size trước, nhưng không được bỏ bước kiểm tra nội dung.
Hạn chế L14 (chỉ bắt cùng pixel): ghi nhận rõ là limitation, thuộc họ gần trùng (R08). Không nên trì hoãn FID vì điều này.
6. Khuyến nghị triển khaiThứ tự ưu tiên trong FID-006:
Vá H1, H2, H3 trong leak_guard trước.
Viết train_gate + GatePass + các canary L1–L16, F1, W1–W3.
Làm chắc store isolation và gold.read_for_scoring.
Các module còn lại (project, score_mask, decide, split_audit).
Nguyên tắc cứng:
Không có đường train nào được nhận dữ liệu nếu chưa qua GatePass.
Mọi dẫn xuất bắt buộc có chuỗi parent đầy đủ; thiếu → INCONCLUSIVE (không phải PASS).
Report phải được ghi cả khi bị chặn.
7. Kết luậnFID-006 v0.2 là một bản thiết kế đáng tin cậy và đủ cứng để đóng vai trò cảnh sát. Điểm then chốt quyết định thành bại nằm ở hai chỗ:
GatePass có thực sự là cánh cổng duy nhất hay không.
Ba lỗ hổng H1–H3 có được vá triệt để và có canary đỏ thật sự hay không.
Nếu hai điều trên làm chắc, thì đây sẽ là một trong những lớp bảo vệ chống rò mạnh nhất của dự án. Nếu làm hời hợt, mọi thứ phía trước chỉ là trang trí.Khuyến nghị cuối: Duyệt hướng đi của v0.2, nhưng yêu cầu ưu tiên tuyệt đối nhóm canary dòng dõi dẫn xuất (L1–L16) và cơ chế GatePass. Đây không phải chỗ để cắt góc.