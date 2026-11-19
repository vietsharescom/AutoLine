# QĐ 388 — Quy trình phân tích mọi yêu cầu theo IPO × 5M (Andy Tin #2536 / #2537, 2026-11-19, phiên 65)

Bối cảnh: khảo sát chỉ tiêu xước (Tin #2504–#2535) — Claude nhảy thẳng vào tính toán, chỉ dùng ~8 / 200+ nguồn liên quan (73 EXP · 49 RPT · 80 QĐ · 22 config nhắc xước), đọc tệp không kiểm sha, bỏ sót tập vẽ mù GE20, dùng lớp máy gọi làm GT. Andy hỏi Claude phải thiết kế thế nào để làm được như con người.

Nguyên văn Andy:
> *"REQUEST: khảo sát toàn bộ scratch hiện nay trong autoline và đánh giá chỉ số nào quan trọng. Con người sẽ làm thế này . A. Input cho request này list hết ra 1. Báo cáo thử nghiệm có gì liên quan scratch, chỉ số defect...2. trong toàn bộ dataset có gì liên quan đến scratch 3. các quy định rule có gì liên quan scractch...B.Process: 1. rà lại đang sử dụng prosess pipeline nào? stage 0 hay stage 1, model nào rf hay gpt đang dùng...2. tiêu chuẩn đánh giá cho quá trình đã có technical spec chưa như thế nào? có gold set chưa? modle nào tự detect scratch...vị trí thử nghiệm sẽ trước hay sau model nào...C. Output là kết quả đầu ra của request " chỉ số đánh giá tốt nhất để đưa vào model autoline" vậy chỉ số này phải được tính toán thế nào? có dữ liệu thống kê tính toán thế nào accuracy là gì....và hiển thị chỉ số nào thống kê đề dễ hiểu"* (Tin #2536)
>
> *"mô tả andy trên # 2536 là thông thường khi mà con người làm việc gì cũng phãi phân tích theo lưu đồ vậy. phải có đầu vào input A thì mới chọn proccess B tương ứng mới đạt kết quả C output. Nhưng ở mỗi A, B ,C đều phải phân tích yếu tố nào ảnh hưởng hay liên quan A, B, C. Và thường phải nhớ theo 5M như sau: ở input A, tôi phải rà Material là gì số lượng bao nhiều gồm những gì, Method phương pháp dùng evaluation là gì accuracy à gì, Machine LÀ GÌ model tools gì? Money bao nhiêu tiền chi phí có chạy GPU hay CPU. Man là gì? ai chạy ai làm ảnh hưởng ngường lục nào....Yêu cầu claude xây dựng quy trình theo chuẩn mực nguyên tắc để hạn chế sai sót. Vì khi có nguiyên tắc thì phải rà quết cho đủ. Vì dụ ở input của request trên: andy phải tìm Material là data gì, material đã thử nghiệm chưa? kết quả là gì? Method thử nghiệm là gì? andy hay machine làm ..."* (Tin #2537)

## Quyết định
1. Mọi yêu cầu phân tích / khảo sát / đánh giá / thử nghiệm phân tích theo lưu đồ **A Input → B Process → C Output**; mỗi A, B, C rà đủ **5M: Material · Method · Machine · Money · Man** (ma trận 15 ô). Ô chưa biết ghi "chưa rõ + vì sao", không bỏ trống.
2. Claude xây quy trình chuẩn + máy ép (lệnh, công cụ kiểm kê, mẫu notebook, test) để rà cho đủ, hạn chế sai sót.

## Thực thi (Claude, cùng lượt)
AIMS §16 (quy trình + ma trận 15 ô + nơi tra từng ô) · `.claude/commands/khao_sat.md` · `scripts/kiem_ke.py` · `notebooks/_mau_ipo_5m.ipynb` · `tests/test_ipo_5m.py` · CLAUDE.md §3 trỏ tới.
