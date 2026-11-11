# Andy 2026-11-10 — QĐ 225: khung CHUẨN HOÁ LẠI định nghĩa + tiêu chuẩn kỹ thuật AutoLine (7 điểm) → chương trình thử nghiệm EXP-067…076

Nguồn: chat phiên AutoLine 34 (giờ Andy UTC−5, 10/11), hàng đợi phiên 34 #17–#19. Nguyên văn Andy:

> "Tôi andy yêu cầu: từ hôm qua đến sau thử nghiệm này chúng ta đang làm chuẩn hoá lại định nghĩa, tiêu chuẩn kỹ thuật cho dự án Autoline. 1. sector là cable điện và hydro và linvue là đại diện 2. vẫn bám theo đề bài kynetric cần autolable zero shot 3. vẫn đạng theo quy trình model pipeline đang chạy thực hiện 4. cải tiến lại nhận dạng và tăng các chỉ số độ chính xác recall precision f1 . xem phần tiếp theo"

> ". 5. việc xây dựng chuẩn này là khảo sát toàn bộ dataset của cà hydro và linvue từ bề mặt cáp từ các pixel defect thực tế từ các lỗi hiện đang có. 6. phải tìm ra sự khác biệt của từng đặc tính lỗi classes loại gì là deposit, kích thước độ lớn màu sắc, nhận dạng, ngưỡng ...và tương tự cho tất cả các defect hay classes trong dataset này. Hieện nay xem như là 7 mở rộng, có thể có abrassion hay other sau khi khảo sát sẽ đề xuất. 7. đặc biệt pải có bộ đặc trưng khác biệt mà kề cả chuyên gia hydro cũng lần misssunder stood là space strand và bent strand...hay là vùng dày đặc long scratch của linvue...hay là molde vết đen, hay là bóng râm...tất cả đặc tính tốt xấu đặc trưng của tập dataset này được đưa vào tiệu chuẩn kỹ thuật cho thiết kế và hỗ trợ model tặng heiệu suát."

> (sau khi Claude trình khung thẻ lớp + bảng cặp dễ nhầm) "cập nhật toàn bộ vào kế hoạch thử nghiệm lần này và lên các kế hoạch thử nghiệm chi tiết. cho listkèm theo"

**Nội dung QĐ 225:**
1. Phạm vi: ngành cáp điện; Hydro (CableInspect-AD) + LineVue là 2 bộ đại diện.
2. Bám đề bài Kinectrics: auto-label zero-shot; gold không train.
3. Bám pipeline model đang chạy (nháp B0) — tiêu chuẩn mới vào pipeline dạng cờ / hậu xử lý chỉ khi đo được F1 tăng (luật kết luận QĐ 209).
4. Mục tiêu: nhận dạng tốt hơn — recall / precision / F1.
5. Chuẩn xây từ khảo sát toàn bộ vết của 2 bộ, đo trên PIXEL vết thật (QĐ 222), thống kê theo vết.
6. Mỗi lớp một THẺ: định nghĩa · kích thước · màu / độ tối · nhận dạng · ngưỡng · mức. 7 lớp Hydro; abrasion / other chỉ đề xuất sau khảo sát.
7. BẢNG CẶP DỄ NHẦM là phần trọng tâm: spaced ↔ bent · vùng long scratch dày đặc LineVue · mốc / bụi đen ↔ deposit · bóng râm ↔ lỗi · welded ↔ deposit overheat / khối thô · abrasion ↔ crushed ↔ loá · khe sợi / mép ↔ vết thật.
8. Chương trình thử nghiệm: EXP-067 v0.2 (khung + danh mục) + README DRAFT EXP-068…076 — mỗi README chờ Andy duyệt riêng (QĐ 109) trước khi chạy.
