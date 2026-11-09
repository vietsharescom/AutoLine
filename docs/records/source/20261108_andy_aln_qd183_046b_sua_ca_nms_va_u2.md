# Andy 2026-11-08 — QĐ 183: 046B thêm biến thể sửa cả NMS và U2 theo cùng nguyên tắc (ablation) · vẫn lùi 046B / C sau ALN-199

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #12. Andy: **"đọc làm tiếp D:\AutoLine\docs\records\Andy_Note\GPT.md"** — tệp được thay bằng quyết định Andy (soạn cùng GPT), 32 dòng, sha256 `11364fc0c20e6b94448e1bf6a70b374802f8c9a31cec692b82cf6401a66bdcbf`. Trả lời câu "tầng 2" ở [EXP-046](../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) §5 (046A DONE).

Nguyên văn (đủ):
> Quyết định của Andy: chọn thêm biến thể sửa cả NMS và U2 theo cùng nguyên tắc. Không giữ nguyên kế hoạch 046B hiện tại như thể U2 là điểm cần sửa duy nhất.
>
> Lý do: 046A cho thấy NMS IoMin cũng có cơ chế làm mất box ôm sát vết, thậm chí số lượng mất theo IoU 0,3 lớn hơn U2 trong các lượt đã chạy. Nếu chỉ sửa U2 thì vẫn để nguyên một điểm có thể gây ra cùng loại lỗi.
>
> Tuy nhiên, cần kiểm soát thiết kế để không quy kết sai hiệu quả cho từng bước.
> Andy quyết định thêm biến thể sửa cả NMS và U2 theo cùng nguyên tắc, nhưng yêu cầu cập nhật README và trình duyệt trước khi triển khai.
>
> Các yêu cầu:
> 1. Giữ baseline hiện tại (X0) để đối chiếu.
> 2. Bổ sung các nhánh ablation:
>    - NMS-only: chỉ sửa cơ chế NMS.
>    - U2-only: chỉ sửa cơ chế U2 theo hướng đã dự kiến trong 046B.
>    - NMS + U2: sửa cả hai theo cùng nguyên tắc, bảo toàn box ôm sát vết khi box bị chứa không đồng nghĩa với box đó không có giá trị.
> 3. Không thay đổi các tham số hoặc thành phần khác giữa các nhánh. Phải ghi rõ box nào được giữ, box nào bị loại và lý do.
> 4. Đánh giá riêng:
>    - Số vết được giữ theo IoU 0,3.
>    - Số vết được giữ theo center match.
>    - Precision, recall và F1.
>    - Số box rác được giữ thêm.
>    - Các trường hợp box lớn được giữ nhưng box nhỏ ôm sát vết bị loại.
>    - Human operations/image nếu có dữ liệu phù hợp.
> 5. Theo dõi riêng F060 và các lỗi mới đã phát hiện trong 046A. Không chỉ kiểm tra F060 rồi kết luận toàn bộ cơ chế đã được sửa.
> 6. Không dùng số liệu pilot/Q4 hiện tại làm kết luận cuối cùng vì thước cũ còn thiếu khoảng 30% vết. Khi có thước vẽ lại từ ALN-197, phải tính lại.
> 7. Không tự chọn threshold mới chỉ để cải thiện kết quả trên các lỗi đã biết. Nếu cần thay đổi threshold hoặc logic containment, phải ghi thành biến thể riêng và giải thích.
> Về thứ tự: vẫn lùi 046B/C đến sau ALN-199 như kế hoạch. Trước mắt cập nhật README, thiết kế ma trận thí nghiệm và tiêu chí đánh giá; chưa chạy GPU, chưa train, chưa thay đổi pipeline production.
>
> Mục tiêu không phải giữ tất cả box nhỏ. Mục tiêu là tránh xóa box có giá trị chỉ vì nó nằm trong một box lớn hơn, đồng thời không làm tăng đáng kể box rác và thao tác sửa của con người.
>
> Lưu ý về cách diễn giải: kết quả 046A hiện chứng minh có vấn đề về biểu diễn hình học của box theo IoU; việc center match gần như không mất ở NMS cho thấy chưa thể gọi toàn bộ các trường hợp đó là detector bỏ sót khuyết tật. Phải giữ hai cách đo riêng trong 046B/C.

**Nội dung QĐ 183:** (1) 046B đổi thành **ma trận ablation** NMS × U2 có đường cơ sở hiện hành, U2-only = U2r-0.5 như đã dự kiến, NMS + U2 = cùng nguyên tắc "chứa ≠ trùng" · (2) mọi thứ khác giữ nguyên giữa các nhánh; ghi box giữ / bỏ + lý do · (3) 6 nhóm chỉ số Andy nêu + theo dõi riêng F060 và các lỗi mới 046A · (4) số trên thước cũ chỉ mô tả, kết luận trên thước ALN-197 · (5) đổi ngưỡng / logic chứa = biến thể riêng có giải thích · (6) **046B / C vẫn sau ALN-199**; bây giờ chỉ cập nhật README (EXP-046 v0.7 DRAFT) trình Andy duyệt — **không** chạy, không GPU, không train, không đổi pipeline production.
