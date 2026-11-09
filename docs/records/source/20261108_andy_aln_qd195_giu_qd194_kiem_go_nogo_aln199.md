# Andy 2026-11-08 — QĐ 195: giữ QĐ 194 (EXP-048 vòng 2 trước ALN-199); Claude kiểm GO / NO-GO + chuẩn bị ALN-199, chưa train chính thức

Nguồn: chat phiên AutoLine 30 (giờ Andy UTC−5, 08/11), hàng đợi phiên 30 #3. Trước đó Claude đề xuất sửa QĐ 194 cho ALN-199 chạy song song. Andy gửi `D:\AutoLine\docs\records\Andy_Note\GPT.md` — 344 dòng (Andy soạn cùng GPT), sha256 `bbb9a92cb2c7aa5f7e921479e76214c762264a33c00858f4191f7f6476f99323`.

Trích nguyên văn (ý chính):
> Tôi giữ QĐ 194 làm quyết định hiện hành: ALN-199 chưa được tự ý chuyển sang chạy song song với EXP-048 vòng 2. Muốn thay đổi thứ tự phải có Andy phê duyệt sửa quyết định. Trong lúc chờ, vẫn có thể kiểm tra GO/NO-GO và chuẩn bị dữ liệu ALN-199.
> Trạng thái: Chưa cho phép train chính thức. Mục tiêu: Chuẩn bị đầy đủ để khi các điều kiện được phê duyệt, có thể triển khai train mà không phải kiểm tra hoặc thiết kế lại từ đầu.
> Nguyên tắc bắt buộc: Không sửa GT gốc khi chưa có phê duyệt · Không tự chuyển E2 từ đo giờ sang train · Không đưa E3, Q4 hoặc _09 vào train · Không tự thay đổi 6 chỉ thị của QĐ 194 · Không thay đổi U2, NMS hoặc các ngưỡng trong lượt train ALN-199 · Không dùng dữ liệu đánh giá độc lập để train, chọn checkpoint hoặc điều chỉnh ngưỡng · Không commit nếu Andy chưa yêu cầu · Mọi kết luận phải có đường dẫn file, số liệu và cách kiểm tra.
> II–XIII: kiểm dữ liệu thực tế (Pilot · L01 · E2 · 36 ảnh task 56 · Hydro) · tập đánh giá độc lập (`_14`: 20–30 ảnh, máy điền sẵn, Andy xác minh nhìn ảnh gốc) · thước + audit (`vet_chua_ve`, chỉ bổ sung GT sau khi người có thẩm quyền xác nhận) · cỡ ảnh · cấu hình train thật · GPU + smoke test · score.py (Hungarian 1–1) · EXP-048 vòng 2 chỉ chuẩn bị khi chưa duyệt · 11 đầu ra · ước thời gian (phân biệt đo / ước).
> XIV: trả lời 7 câu — ảnh / box đủ điều kiện · ảnh thiếu nhãn · `_14` · score.py · RTX 2060 · EXP-048 vòng 2 · ALN-199 GO / NO-GO / READY PENDING QĐ.
> Ba quyết định nhấn mạnh: 1. Không lấy E3/Q4 làm bằng chứng độc lập · 2. Không tự đưa E2 hoặc 36 ảnh isolated vào train · 3. Không tự sửa QĐ 194.

**Nội dung QĐ 195:** QĐ 194 giữ nguyên (đề xuất song song của Claude không được duyệt). Claude làm kiểm GO / NO-GO + chuẩn bị (đọc, kiểm, smoke test ngắn, báo cáo, manifest / config DRAFT); **không train chính thức**, không sửa cấu hình vận hành, không sửa GT gốc, không commit. Kết quả: [ALN-RPT-033](../reports/ALN-RPT-033_20261108_KIEM_GO_NOGO_ALN199/README.md).
