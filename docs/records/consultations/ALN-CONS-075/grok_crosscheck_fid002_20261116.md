Cross-check phê duyệt ALN-FID-002 v0.71. Đánh giá tổng thểTài liệu tốt, rõ ràng và đã chín.Đây là bản cập nhật cần thiết để thống nhất thuật ngữ và vai trò dữ liệu theo kiến trúc mới (pixel-first + Test Gold độc lập). Bộ mã tập (TR · VA · CA · EF · TG · RP · LG) giải quyết được tình trạng tên gọi rời rạc kéo dài từ trước đến nay.Kết luận: Duyệt có điều kiện nhẹ.2. Điểm mạnh
Bộ mã tập rõ ràng, dễ nhớ, bao phủ đủ mọi nhu cầu (Train / Validation / Calibration / Effort / Test Gold / Reference Pixel / Legacy).
Tách bạch nghiêm ngặt: chỉ TG mới được gọi là Gold.
Giữ nguyên phép chia V3.1 (không đụng vào 17 video) → rủi ro thấp.
Xử lý đúng thực tế hiện tại:
_14 = TG-LV-v1 có hạn chế (không đạt tổ hợp nghiệm thu).
_09 chuyển thành EF-LV-p09 (hợp lý).
Hydro không có TG (đúng với QĐ 351 B6).

Có cơ chế 4 cờ độc lập + tổ hợp điều kiện cho nghiệm thu cuối.
Metadata bắt buộc và chặn rò được thiết kế chặt.
Phạm vi “làm / không làm” rõ → tránh phạm vi creep.
3. Các điểm cần siết trước khi duyệt chính thức (P0)
Trạng thái của VA-LV-e3 và VA-LV-q4

Tài liệu hỏi Andy có giữ chặn train hay không.

Khuyến nghị mạnh: Phải giữ chặn train.

Hai tập này đã bị đụng nhiều lần (chọn cấu hình, so model). Cho phép train sẽ phá vỡ tính độc lập còn lại.
Tổ hợp cờ nghiệm thu cuối (mức 2)

Hiện đang để ở mức “hướng”.

Nên ghi rõ hơn trong FID-002:
Tổ hợp tối thiểu để được gọi là “nghiệm thu” phải có ít nhất: model_unseen + development_unseen + physical_segment_independent + tuân thủ 4 điều kiện chống rò B4.
annotation_blind là mong muốn nhưng không bắt buộc ở giai đoạn một người.

TG-LV-v1 (_14)

Đã ghi đúng là “có hạn chế”, nhưng cần nhấn mạnh thêm một câu:

Mọi số liệu chấm trên TG-LV-v1 chỉ được dùng để thử quy trình và tham khảo, tuyệt đối không dùng để tuyên bố “good enough” hoặc bàn giao.
Câu hỏi 2 về video mới (T45)

Đồng ý khuyến nghị của Claude: nếu chỉ có 1 video mới thì ưu tiên gán TG trước.
4. Các điểm nhỏ nên chỉnh (P1)
Trong bảng 3.2, dòng CA-LV-old: nên ghi chú rõ hơn “chỉ dùng hiệu chỉnh hồ sơ / ngưỡng, không dùng chọn model cuối”.
Nên thêm một dòng quy tắc: Khi một video được gán vai TG hoặc EF, toàn bộ ảnh dẫn xuất (crop, chuẩn hóa…) cũng kế thừa cùng ma_tap và bị chặn tương ứng.
Phần test (test_ma_tap.py) nên kiểm thêm trường hợp ảnh thuộc nhiều bộ nhãn cũ (E3 + Q4…) vẫn chỉ có đúng một ma_tap chính.
5. Rủi ro còn lại (chấp nhận được)





























Rủi roMức độCách xử lý trong tài liệuChưa có TG/EF sạchCaoĐã thừa nhận → NOT EVALUABLE đến khi có video mớidoan_cap chưa đo xongTrung bìnhGhi UNKNOWN, không tuyên bố physical-segment-independentĐổi tên gây vỡ code cũThấpChỉ thêm trường ma_tap, giữ id cũ → tốtNgười quên gán vai trước khi xem ảnhTrung bìnhCần kỷ luật quy trình + kiểm tra trong code nhận ảnh mới6. Kết luận phê duyệt
























Hạng mụcQuyết địnhDuyệt nội dungCóCho phép triển khai codeCó, sau khi chỉnh 4 điểm P0 ở mục 3Ưu tiênCao (chặn các FID/EXP liên quan đến Gold và đo công)Điểm then chốt cần Andy xác nhận1. Giữ chặn train cho VA-LV-e3 và VA-LV-q4
2. Đồng ý ưu tiên TG khi chỉ có 1 video mớiTóm tắt một câu:

FID-002 v0.7 đã sẵn sàng để trở thành nguồn sự thật duy nhất về vai trò dữ liệu. Chỉ cần siết thêm phần chặn train của các tập VA và làm rõ hơn tính chất “tham khảo” của TG-LV-v1 là có thể duyệt và code.