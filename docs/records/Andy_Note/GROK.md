Cross-check và phê duyệt tài liệu chốt GT Pixel-first (sau CONS-075)1. Đánh giá tổng thểTài liệu này là bản tổng hợp chất lượng cao, đã hấp thụ tốt ý kiến của 3 AI + phản biện của Andy, và đã sửa được nhiều điểm yếu trong phiếu CONS-075 ban đầu.Kết luận chung: Đồng ý duyệt phần lớn (B1–B15), với một số điều kiện và điểm cần siết thêm.Điểm mạnh lớn nhất:
Đã chuyển đúng sang nguyên tắc cốt lõi: GT = Pixel measurements + Technical Spec + Human Verification (không phải pixel tự tạo GT).
Máy đề xuất trước ở mọi tầng là hợp lý trong điều kiện một người làm.
Phân biệt rõ nhãn vận hành vs Test Gold.
Có cơ chế chống rò khá đầy đủ (B4).
Thuật toán và mức tự động được phân theo từng lớp dựa trên bằng chứng thật (EXP-137/138/099…).
2. Đánh giá từng nhóm quyết định quan trọng















































































NhómĐánh giáGhi chú / Điều kiệnB1 (GT = pixel + Spec + người)Duyệt mạnhĐúng bản chất, khớp thực tế box người sai nhiềuB2 (Máy đề xuất trước mọi tầng)Duyệt có điều kiệnĐồng ý hướng. Bắt buộc phải đo hiệu ứng neo (B12) sớmB3 (Chỉ Test Gold mới gọi là Gold)DuyệtRất cần thiết để hết nhầm lẫn thuật ngữB4 (Chống rò thuật toán cho Test Gold)Duyệt làm quy tắcThiết kế tốt, nhưng chưa được kiểm thực nghiệm → phải kiểm chứng ngay ở lần xây Gold _14B5 (Chống rò dữ liệu)DuyệtGiữ nguyên V3.1 là đúngB6 (Hydro không có Test Gold cho detector)DuyệtQuyết định đúng và quan trọng. Tránh ảo tưởng về Gold HydroB7 (Phủ lớp theo nguồn × cáp × lớp)DuyệtThực tế, tránh ép đủ 8 lớp giả tạoB8 + B9 (Thuật toán + mức PREFILL theo lớp)Duyệt có điều kiệnBảng §4b khá vững dựa trên số hiện có. PREFILL chỉ thử trên SPACED/BROKEN/WELDED và chỉ sau khi có bằng chứng LineVueB10 (NO_VALID_MASK ≠ NON_DEFECT)Duyệt mạnhRất quan trọng, tránh lặp lại lỗi GPT gạt hàng loạt lỗi thậtB11 (Đo bám pixel trước)DuyệtThứ tự đúng: phải đo trước khi tin dùngB12 (Đo neo)DuyệtBắt buộc phải làmB13 (Thứ tự thực hiện)DuyệtHợp lýB14 (Góc scratch là đặc tính)DuyệtĐể Andy quyết riêng ở T29B15 (Kho dataset chung + giữ cột nguồn)Duyệt có điều kiệnHướng đúng, nhưng lợi ích của việc trộn nguồn chưa được đo. Cần phân tích 0 USD trước khi triển khai rộng3. Các điểm còn rủi ro / cần siết
Hiệu ứng neo (B2 + B12)

Đây là rủi ro lớn nhất chưa có số. Máy đề xuất trước sẽ khiến người có xu hướng chấp nhận theo máy. Bắt buộc phải đo A/B sớm.
Bám pixel cho LONG_SCRATCH và BENT vẫn rất yếu

Tài liệu đã thừa nhận (SAM 0.22, khối chỉ 58%). Cần giữ thái độ khiêm tốn: các lớp này người vẫn phải sửa biên nhiều.
PREFILL trên LineVue

Hiện chỉ có bằng chứng mạnh trên Hydro. Không được PREFILL trên LineVue cho đến khi có mẫu LineVue đã xác nhận.
Gold _14 vẫn là Gold có hạn chế

Đã được thừa nhận, nhưng cần ghi rất rõ trong mọi báo cáo sau này: kết quả trên _14 chỉ mang tính tham khảo, không phải bằng chứng “good enough” cuối cùng.
B4 (chống rò) chưa được kiểm

Đây là thiết kế trên giấy. Lần xây Gold đầu tiên phải vừa làm vừa kiểm xem 4 điều kiện có đủ sức bảo vệ không.
4. Khuyến nghị phê duyệtPhê duyệt để triển khai với các điều kiện sau:
Được ghi thành QĐ các mục: B1, B2, B3, B4, B6, B8, B9, B10.
Trước khi xây Gold _14, phải hoàn thành:
README V4 EXP-113 v1.1 (Pixel GT Specification) — đưa toàn bộ B1–B12 vào.
Đo bám pixel (B11) ít nhất trên Hydro (dùng 976 mask có sẵn) + mẫu nhỏ LineVue.

PREFILL chỉ được phép thử trên SPACED / BROKEN / WELDED và phải có cổng đo công người.
Mọi báo cáo dùng _14 phải ghi chú “Gold v1 có hạn chế”.
5. Thứ tự việc ngay sau khi duyệt
Viết và trình duyệt README V4 EXP-113 v1.1 (Pixel GT Specification).
Viết README đo độ đúng bám pixel theo lớp (Hydro trước).
Sau khi có số bám pixel → mới bắt đầu xây Gold LineVue _14 theo đúng protocol B4.
Tóm tắt một câu cho Andy:

Tài liệu đã chín và đủ vững để chốt hướng. Phần lớn quyết định có chứng cứ V0/V1 tốt. Chỉ cần siết thêm việc đo neo + đo bám pixel trước khi tin dùng vào Gold và PREFILL.