# Andy 2026-11-08 — QĐ 176: Q1-A · Q2-A · Q3-A vùng dày đặc nhiều loại (đầu vào REF-016 v1.3 DRAFT)

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #4. Andy: **"từ dòng 370 D:\AutoLine\docs\records\Andy_Note\GPT.md"** — trỏ phần trả lời Andy soạn (cùng GPT) ở dòng 370–414 của tệp; bản chép nguyên văn: `docs/records/consultations/ALN-CONS-060/andy_tra_loi_q1_q3_20261108.md` (sha256 `3e63778936bb93ff2b2ab4f72368d943d9078e8734a148ed93e5c961688d8702`).

Bối cảnh: [ALN-CONS-060](../consultations/ALN-CONS-060_20261108_CONSULTATION_REPORT_GPT_NGUONG_VUNG_DAY_DAC_V8B.md) v0.1 §4 hỏi Andy 3 câu trước khi viết REF-016 v1.3.

Lời Andy (nguyên văn, dòng 370 và 399–406, 412–414):
> Tôi chọn cả 3 phương án được khuyến nghị: Q1-A, Q2-A, Q3-A. Đây là các quyết định về nguyên tắc annotation và mục tiêu tối ưu; chưa phải các ngưỡng số đã được kiểm chứng.
>
> Q1 — Mixed region: Chọn A. Khi một vùng có hai loại defect đã xác định rõ và một phần chưa xác định được loại, vẽ hai region box theo hai lớp đã biết và một bat_dinh box riêng cho phần chưa rõ. Không gán bat_dinh cho toàn vùng. Cho phép các region box chồng lấn khi hình thái thực tế đan xen.
>
> Q2 — Instance nằm trong region cùng lớp: Chọn A. Giữ box instance riêng cho vết lớn, rõ và thêm parent_region_id liên kết với region box chứa nó. Sửa luật V3: không loại instance box chỉ vì nó nằm trong hoặc chồng lấn với region box cùng lớp. Instance và region là hai cấp annotation khác nhau, cùng có thể cần được giữ.
>
> Q3 — Mục tiêu chọn K trong ALN-210: Chọn A. Ưu tiên giảm công người nhưng không làm giảm recall của các defect đã xác nhận. Không chọn K chỉ nhằm giảm số box tối đa. K phải được đo và đánh giá trên dữ liệu; không tự đặt một giá trị cố định khi chưa có kết quả.
>
> Phạm vi: Đây là quyết định nguyên tắc cho REF-016 v1.3 DRAFT. Không yêu cầu chờ REF-016 v1.3 mới được vẽ lại pilot theo ALN-197. Việc vẽ lại pilot tiếp tục theo quy tắc đã được phê duyệt hiện hành; các điểm mới trong v1.3 chỉ được áp dụng sau khi được duyệt, trừ khi Andy chỉ định rõ áp dụng sớm.
>
> […] K không phải ngưỡng xác định một vùng có phải defect hay không. K chỉ phục vụ quyết định gom các dấu vết nhỏ thành region annotation. Trước khi gom vẫn phải xác định dấu vết có phải defect theo tiêu chí human GT; mật độ cao tự nó không chứng minh đó là defect.
>
> ALN-197 không bị chặn: tiếp tục vẽ lại pilot. Không cần đợi kết quả ALN-210 để bắt đầu, nhưng nên ghi nhận những trường hợp mixed region và instance-within-region để có dữ liệu kiểm tra lại luật mới.

**Nội dung QĐ 176:** (1) Q1-A: vùng lẫn 2 loại rõ + phần chưa rõ → box vùng theo từng lớp rõ + box `bat_dinh` riêng phần chưa rõ; không `bat_dinh` cả vùng; box vùng chồng được · (2) Q2-A: vết lớn rõ trong vùng cùng lớp → giữ `instance_box` + `parent_region_id`; sửa V3 (không loại instance vì nằm trong / chồng region cùng lớp) · (3) Q3-A: K của ALN-210 chọn theo giảm thao tác người **không giảm recall vết đã xác nhận**; K đo trên dữ liệu, không đặt sẵn · (4) K không phải ngưỡng defect; mật độ không chứng minh defect · (5) Claude viết **REF-016 v1.3 DRAFT** — điểm mới chỉ áp dụng khi Andy duyệt · (6) ALN-197 không chờ; khi vẽ lại pilot ghi nhận ca vùng hỗn hợp và instance-trong-region.
