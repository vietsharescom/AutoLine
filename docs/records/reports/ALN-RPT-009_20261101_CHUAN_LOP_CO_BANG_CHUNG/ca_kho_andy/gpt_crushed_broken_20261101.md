Hai class crushed và broken strand đều có thể liên quan đến hư hỏng cơ học của cáp, nhưng dấu hiệu cần quan sát khác nhau:
- crushed: cấu trúc cáp bị ép bẹp hoặc biến dạng do lực nén.
- broken strand: có sợi cáp bị đứt, tức tính liên tục của sợi bị phá vỡ.









crushed — biến dạng do bị ép

Tập trung quan sát hình dạng tiết diện, độ dẹt, biến dạng và sự thay đổi cấu trúc bó sợi.












broken strand — sợi bị đứt

Tập trung tìm điểm đứt, đầu sợi bị tách rời hoặc gián đoạn rõ ràng trên đường đi của sợi.



Phân biệt khi annotation
Câu hỏi kiểm tra	crushed	broken strand
Có biến dạng ép bẹp không?	Dấu hiệu chính	Không đủ để kết luận
Có sợi bị đứt, mất liên tục không?	Không phải dấu hiệu định danh chính	Dấu hiệu chính
Có thể cùng xuất hiện không?	Có	Có

Lưu ý về Hydro S1
Theo thông tin FID-007 đã xem:
- crushed có tiêu chí severity định lượng liên quan đến ngưỡng một bề rộng sợi.
- broken strand không dùng cùng quy tắc light/important theo ngưỡng đó.
Tuy nhiên, tài liệu hiện có chưa cung cấp đầy đủ định nghĩa nhận dạng hình ảnh cho hai class. Vì vậy, không nên tự đặt ngưỡng độ dẹt để phân loại crushed, hoặc coi mọi vùng biến dạng mạnh là broken strand.

Quy tắc vận hành tạm thời:
1. Thấy sợi bị đứt rõ → ứng viên broken strand.
2. Thấy cấu trúc cáp bị ép bẹp nhưng chưa xác nhận sợi đứt → ứng viên crushed.
3. Vừa bị ép vừa có sợi đứt → cần quy tắc xử lý đồng xuất hiện đã được xác nhận.
4. Không nhìn rõ điểm đứt hoặc cấu trúc biến dạng → uncertain.
Điểm cần đưa vào RPT-009: thu thập ba nhóm ảnh crushed-only, broken-only, crushed + broken; kiểm tra xem vùng đứt có thực sự phân biệt được với vùng bị ép biến dạng hay không. Không dùng box overlap đơn thuần để kết luận hai class bị nhầm lẫn.