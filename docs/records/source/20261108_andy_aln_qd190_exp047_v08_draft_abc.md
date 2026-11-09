# Andy 2026-11-08 — QĐ 190: cho viết EXP-047 v0.8 DRAFT — so sánh 3 hướng tách vùng vết A (SAM 3) / B (làm mượt + ngưỡng) / C (box chỉnh sát); chưa code, chưa GPU

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #20. Andy gửi `D:\AutoLine\docs\records\Andy_Note\GPT.md` — tệp 56 dòng (Andy soạn cùng GPT), sha256 `c52e5b8783494fd53c5aea1742502e4b5d300b8069e42145f78ccc5324656176`.

Trích nguyên văn (ý chính):
> Tôi xác nhận kết luận: N5 FAIL → dừng M0–M4 là quyết định đúng theo tiêu chí §2.6b đã khóa trước. Không nên cố cứu kết quả bằng cách dùng số v0.6 thay thế.
> […] v0.7 đã giải quyết được sự phụ thuộc vào kích thước box, nhưng chưa giải quyết được việc xác định đúng vùng đốm. […] tương quan thấp với cạnh box không chứng minh phép đo đã đáng tin.
> 2. Tôi không chọn ngay SAM 3 làm giải pháp duy nhất — SAM 3 có thể giúp tìm biên vùng vết · không tự chứng minh rằng vùng mask đó chính là defect cần đo · nhiều đốm gần nhau vẫn có thể tách / gộp nhầm · mask tốt không đồng nghĩa phân loại đúng.
> 3. Quyết định của Andy: thiết kế thử nghiệm so sánh ba hướng — A SAM 3 prompt theo box/điểm (ứng viên chính) · B làm mượt + ngưỡng cao hơn (baseline đơn giản) · C đo trên box đã chỉnh sát (baseline thực dụng human-in-the-loop). Tôi chọn A làm hướng nghiên cứu chính, nhưng C là baseline bắt buộc phải giữ. […] Nếu human chỉ cần kéo box cho sát vết, máy có thể đo và trình bày bằng chứng sau đó, thì đó vẫn là một workflow có giá trị — miễn là tổng thao tác của human giảm.
> 4. Đánh giá từng nhánh: 1. Đúng vùng · 2. Ổn định · 3. Độ phủ · 4. Human effort · 5. An toàn (máy đo nhầm đốm bên cạnh nhưng vẫn báo độ tin cậy cao). Không được thưởng cho thuật toán chỉ vì nó ổn định khi đo nhầm một đốm khác.
> 5. Chưa được phép: không chạy M0–M4 trên số đo v0.7 · không dùng số v0.6 thay thế · không tự thay đổi luật 50% ở cham_bien · không nối nhãn và phân tích đặc trưng trước khi xử lý xong các nhánh thử nghiệm · không chạy GPU/SAM 3 cho đến khi thiết kế và phạm vi thử nghiệm được Andy duyệt.
> Chỉ thị đề xuất: Cho phép viết EXP-047 v0.8 DRAFT, tập trung vào so sánh A/B/C; giữ v0.7 làm baseline thất bại có giá trị chẩn đoán, không xóa lịch sử.
> Nguyên tắc: Máy nên tự tìm vùng nghi ngờ, tự đo và trình bày bằng chứng. Human chỉ cần sửa khi máy không chắc chắn và đưa ra quyết định cuối cùng. Không biến human thành công cụ segmentation thủ công.

**Nội dung QĐ 190:** Claude viết **EXP-047 v0.8 DRAFT** (§2c) so sánh A / B / C với 5 tiêu chí (đúng vùng · ổn định chỉ tính trên ô đúng vùng · độ phủ · công người · an toàn); v0.7 giữ làm baseline thất bại có giá trị chẩn đoán; **không** code, không GPU / SAM 3, không M0–M4, không nối nhãn tới khi Andy duyệt.
