# Andy 2026-11-08 — QĐ 185: chiến lược lấy mẫu bổ sung EXP-047 (bước trang)

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #15. Andy: **"Quyết định của Andy D:\AutoLine\docs\records\Andy_Note\GPT.md"** — tệp 37 dòng (Andy soạn cùng GPT), sha256 `3217f8d307681d1bffe1d9928a45d2b721b4fe8c9f7771136ddabbacaac8d5d1`; số QĐ 185 do Andy đặt trong tệp.

Bối cảnh: [ALN-EXP-047](../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md) §4.1 — N1 thiếu ở cả 3 nhóm; Claude khuyến nghị lấy thêm từ RPT-030 + thước pilot vẽ lại (ALN-197), chọn không nhìn nhãn, ngoài 23 ảnh pilot.

Nguyên văn (đủ):
> Quyết định của Andy: chọn khuyến nghị, nhưng lấy mẫu có phân tầng và gán mù; không lấy ngẫu nhiên 60 ô từ một nguồn trộn chung.
>
> Tôi chốt hướng cho ALN-215 như sau:
> QĐ 185 — Chiến lược lấy mẫu bổ sung EXP-047
> 1. Phân bổ mẫu
> Ưu tiên hai nhóm có thể tiếp tục nghiên cứu ngay. Nhóm scratch nhỏ tiếp tục INCONCLUSIVE cho đến khi có pilot vẽ lại từ ALN-197.
> | Nhóm | Dev hiện tại | Thiếu đến 20/20 | Quyết định lấy thêm |
> | (a) Chấm đen / mốc | 6 lỗi / 9 không lỗi | 14 / 11 | Tối đa 25 ô |
> | (b) Abrasion nhẹ | 2 lỗi / 5 không lỗi | 18 / 15 | Tối đa 33 ô |
> | (c) Scratch nhỏ | 0 lỗi / 9 không lỗi | Chưa có mẫu dương | Chờ ALN-197 |
>
> Tổng cộng tối đa 58 ô cho hai nhóm (a) và (b). Hai ô còn lại không cần lấy chỉ để đủ hạn mức 60.
> Lưu ý: đây là hạn mức bổ sung, không phải cam kết rằng 58 ô sẽ tạo đủ số mẫu dương và âm.
> 2. Nguồn lấy mẫu
> - RPT-030: dùng các ứng viên abrasion và deposit trong 702 box Andy đã gán, sau khi kiểm tra leak_guard.
> - ALN-197: dùng pilot đã vẽ lại khi kết quả sẵn sàng, đặc biệt để bổ sung những trường hợp chưa được đại diện trong dữ liệu hiện tại.
> - Negative candidates: lấy từ ảnh thuộc video được phép dùng trong dev, không lấy đơn thuần những box máy không phát hiện.
> - Không lấy Q4, E3, _09, _14 vào dev. Q4 vẫn chỉ phục vụ kiểm tra như kế hoạch.
> Không mặc định deposit đồng nghĩa với chấm đen/mốc, hoặc mọi abrasion trong RPT-030 đều thuộc nhóm abrasion nhẹ. Phải xác nhận lại bằng annotation.
> 3. Cách chọn và gán
> 1. Tạo danh sách ứng viên theo nhóm và nguồn dữ liệu.
> 2. Chọn ngẫu nhiên trong từng nhóm, phân bố qua nhiều video; không để một video chiếm phần lớn mẫu.
> 3. Người gán không được nhìn nhãn cũ, nhãn GPT/RF hoặc kết quả đo đặc trưng.
> 4. Gán ba trạng thái theo QĐ 173: lỗi, không lỗi, bat_dinh.
> 5. Sau khi gán mới nối nhãn với số đo hình ảnh.
> 6. Báo cáo số lượng theo video, nguồn, trạng thái và điều kiện bề mặt.
> Không dùng nhãn cũ để quyết định mẫu nào là lỗi hay không lỗi. Nhãn cũ chỉ phục vụ tạo sampling frame, không phải ground truth của lượt gán mới.
> 4. Điều kiện kết thúc
> - Nếu nhóm (a) hoặc (b) vẫn thiếu 20 lỗi hoặc 20 không lỗi, báo cáo số thực tế và tiếp tục để INCONCLUSIVE hoặc USE WITH FLAG theo tiêu chí đã duyệt.
> - Không biến các trường hợp bat_dinh thành negative để đạt quota.
> - Không hạ tiêu chuẩn chỉ để đạt đủ 20/20.
> - Nhóm (c) chỉ được mở lại khi có mẫu dương hợp lệ từ ALN-197.
> 5. Hai điểm phải giữ trong báo cáo
> - Đặc trưng do_lien_tuc = 1.0 hiện không có giá trị phân biệt vì đang đo trên một đốm liền. Giữ nguyên định nghĩa đã duyệt, ghi rõ chưa có khả năng phân biệt; không tự sửa công thức trong ALN-215.
> - do_may trên L01 vẫn là kết quả mô tả vì L01 dùng chung bốn video với pilot. Không gọi đó là đánh giá độc lập theo video.
> Kết luận: triển khai bước trang theo phân bổ 25 ô cho nhóm (a), 33 ô cho nhóm (b), tối đa 58 ô; nhóm (c) chờ ALN-197. Giữ nguyên code ng.py, không thay threshold, không train và không dùng GPU trong bước lấy mẫu này.

**Nội dung QĐ 185:** như nguyên văn — (a) ≤ 25 ô · (b) ≤ 33 ô · (c) chờ ALN-197 · nguồn RPT-030 (deposit / abrasion, qua leak_guard) + ALN-197 (khi có) + ứng viên âm từ ảnh video dev (không chỉ box máy) · không Q4 / E3 / _09 / _14 · chọn ngẫu nhiên phân tầng theo nhóm × nguồn, rải video · gán mù 3 trạng thái, nối số đo sau · thiếu → báo số thật, không ép · `do_lien_tuc` và `do_may` L01 ghi như §4.1 · không đổi phép đo / ngưỡng, không train, không GPU.
