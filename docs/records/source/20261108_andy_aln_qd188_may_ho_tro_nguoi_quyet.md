# Andy 2026-11-08 — QĐ 188: EXP-047 — máy đo + đưa bằng chứng, người chỉ xác minh và quyết định

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #18. Andy: **"không được máy phải hỗ trợ. tôi chỉ verify và quyết định . D:\AutoLine\docs\records\Andy_Note\GPT.md"** — tệp 67 dòng (Andy soạn cùng GPT), sha256 `10fd356b4bb8f6115d720cd5327bad434a148435db15c4b5e1e6cb8346a7d29b`.

Trích nguyên văn tệp (ý chính):
> […] không được biến EXP-047 thành một quy trình bắt con người tự tìm, đo và phân loại từng đốm. Như vậy đi ngược mục tiêu AutoLine.
> […] máy phải làm phần việc có thể tự động hóa, rồi cung cấp bằng chứng để con người quyết định nhanh hơn. Human-in-the-loop không có nghĩa là human làm toàn bộ công việc.
> 1. Phân chia trách nhiệm máy – người: Phát hiện vị trí nghi ngờ (máy: candidate box · human: xem lại) · Xác định vùng đo (máy tự tìm vùng đốm trong cửa sổ cố định · human chỉnh tâm nếu máy tìm sai) · Đo chiều dài, diện tích, tương phản (máy tự đo + báo độ tin cậy · human không đo thủ công) · So sánh đặc trưng (máy hiển thị với mẫu lỗi / không lỗi đã xác nhận · human đánh giá bằng chứng) · Đề xuất trạng thái (máy đề xuất defect / not defect / uncertain · human xác nhận hoặc sửa) · Học từ quyết định (máy lưu feedback · human không phải gán lại dữ liệu cũ).
> […] Nếu máy không thể xác định vùng đốm đáng tin cậy, nó phải nói rõ không chắc, chứ không âm thầm chọn một đốm khác.
> 3. N5 vẫn cần, nhưng mục đích là kiểm chứng máy — máy tự chạy perturbation […] Nếu N5 thất bại, sửa thuật toán đo; không yêu cầu human đo thủ công thay thế.
> 4. Human cần nhìn thấy: bằng chứng máy (chiều dài · diện tích · tương phản · độ ổn định · chất lượng đo) → human quyết định Defect / Not defect / bat_dinh / chỉnh vị trí.
> 5. […] Measurement engine tự động hoàn toàn · N5 máy tự kiểm · M0–M4 máy phân tích; human chỉ xem các trường hợp tiêu biểu và xác nhận nhãn khi cần.
> Nguyên tắc ghi vào README: "The machine measures and presents evidence; the human makes the final defect decision. Human annotation is not a substitute for unreliable machine measurement."
> […] đừng tối ưu chỉ để tìm ra ngưỡng phân loại. Nếu các đặc trưng chưa đủ phân biệt, máy vẫn có thể hỗ trợ human bằng cách xếp hạng candidate, hiển thị bằng chứng và đánh dấu mức độ không chắc chắn.
> Kết luận: […] vẫn ủng hộ viết v0.7 DRAFT, nhưng phải đổi cách diễn đạt và thiết kế theo hướng trên. Không có bước nào yêu cầu Andy hoặc người gán nhãn đo thủ công 58 ô.

**Nội dung QĐ 188:** (1) nguyên tắc ghi vào README EXP-047: **máy đo + đưa bằng chứng, người quyết định cuối; nhãn người không thay cho phép đo máy không tin được** (đúng QĐ 119 / 173) · (2) bảng phân chia máy – người như trên · (3) máy không chắc → nói rõ (cờ), không thay đốm im lặng · (4) N5 do máy tự chạy; trượt → sửa thuật toán · (5) đầu ra không bắt buộc là ngưỡng: đặc trưng chưa đủ tách → máy vẫn **xếp hạng + hiển thị bằng chứng + mức không chắc** · (6) không bước nào bắt người đo thủ công.
