Đề xuất: kết hợp cả hai, không chọn một. Tách holdout ngay từ đầu, phần còn lại dùng k-fold. Cụ thể:

Bước	Làm gì	Vì sao
1. Tách holdout ngay bây giờ	Lấy ~15 % vết (khoảng 29 vết / ~35 cặp vết-lớp), phân tầng đa nhãn, khoá sha256, không ai đụng tới cho tới lúc bàn giao (CS-009)	Phải tách trước khi ai nhìn vào dữ liệu để chọn gì. Nếu để sau, holdout không còn "sạch"
2. Phần còn lại (~164 vết) dùng k-fold theo vết (ví dụ 5 phần)	Mỗi lượt train trên 4 phần, chấm trên phần thứ 5. Xoay đủ 5 lượt thì mỗi vết đều được chấm đúng một lần	Gom kết quả 5 lượt mới đủ số vết để đo theo lớp. Bài báo Hydro cũng chia k-fold theo vết
3. Chọn cấu hình	Ghi cấu hình trước, hoặc chọn bằng một phần validation nhỏ bên trong mỗi lượt. Không chọn trên phần chấm	Giữ luật không dò cấu hình trên tập kiểm
4. Giữ / bỏ model (Stage 2)	So bằng trung bình trên các phần chấm của k-fold, có sổ lượt đọc	Thay cho một bộ "test" nhỏ cố định
5. Bàn giao	Chạy holdout một lần, chỉ báo chỉ số chung 7 lớp	~35 cặp thì không đủ để báo theo từng lớp
Vì sao không chia cố định validation / test / holdout: mỗi phần chỉ còn 2–12 vết cho một lớp, nên mọi lớp đều rơi vào "chưa đủ kết luận" (QĐ 11), lại lãng phí dữ liệu vốn ít.

Vì sao không "để sau" hoàn toàn: riêng việc tách holdout phải làm sớm, trước mọi thí nghiệm. Phần k-fold thì chi tiết có thể chốt sau, khi tới giai đoạn train (A6, model nền).

Phải nói rõ: k-fold cũng không cứu hết lớp hiếm. Sau khi tách holdout, số vết đo được qua k-fold ước khoảng (V3, từ bảng 7 lớp):

Lớp	Đếm qua k-fold (~85 %)	Đủ ~30 vết?
spaced strand	~69	✅
deposit	~33	✅ (sát ngưỡng)
broken strand	~26	⚠️ gần
crushed	~25	⚠️ gần
long scratch	~20	❌
welded strand	~14	❌
bent strand	~13	❌
→ bent, welded, long scratch vẫn "chưa đủ kết luận" trên Hydro. Muốn đo được các lớp này thì phải thêm vết thật: LineVue vẽ mới, hoặc dataset ngoài.

Giá phải trả: train 5 lần, nên GPU tốn khoảng 5 lần. Nên làm sau khi thu gọn khung video (N1), vì Hydro có 4.798 khung nhưng chỉ 193 vết.

Andy chọn:

(1) Đề xuất trên: tách holdout ngay, phần còn lại k-fold;
(2) Chia cố định validation / test / holdout;
(3) Chỉ tách holdout bây giờ, cách chia phần còn lại để AutoLine quyết trong FID (a).