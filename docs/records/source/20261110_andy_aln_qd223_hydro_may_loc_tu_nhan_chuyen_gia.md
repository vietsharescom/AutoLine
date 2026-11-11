# Andy 2026-11-10 — QĐ 223: deposit Hydro — máy lọc thẳng từ nhãn chuyên gia (Andy không gom), đo VẾT pixel trong box, bảng kê từng ảnh

Nguồn: chat phiên AutoLine 34 (giờ Andy UTC−5, 10/11), hàng đợi phiên 34 #11–#12.
- Andy: *"tôi muốn nghe phản biện claude, và cách phối hợp tận dụng chuẩn box đã vẽ của chuyên gia khi thống kê cần có thông tin này. ví dụ andy gom image deposit ãnh a thì claude ghi lưu ý mã code lại biết rằng trong hình có bao nhei6u box grounth truth và sau này so với px của claude làmm và sẽ kết hợp đặc trưn deposit của linvue so sánh tìm đặt trưng chuẩn chung"*
- Claude phản biện 5 điểm (Andy gom trùng việc chuyên gia · thống kê theo VẾT anomaly_id không theo box · box lớp khác trong cùng ảnh · camera khác → chỉ đặc trưng theo sợi + so nền gần · gold Hydro chưa chia) + bảng kê từng ảnh + 4 số so box ↔ px; hỏi dựng bảng kê ngay từ nhãn Hydro.
- Andy: **"tôi đồng ý claude. hydro chuyên gia họ đã kiềm tra kỹ tôi khg cần phâỉ kiềm tra lại họ. tuy nhiên, cách làm của claude là gom defect và detect rên defect thay vì box. có đúng ý vậy khg"** → Claude: đúng.

**Nội dung QĐ 223** (bổ sung QĐ 222, thay mục 4 của QĐ 222):
1. Andy **không gom** ảnh deposit Hydro, không kiểm lại chuyên gia — tin nhãn Hydro.
2. Máy lọc mọi khung có box deposit từ nhãn chuyên gia (`data/raw/cableinspect_ad/cable_1|2|3.json`) → **bảng kê từng ảnh**: tệp · cáp · frame · số box mọi lớp · anomaly_id + mức từng box deposit · cột gold (chờ ALN-025).
3. Máy **dò + đo VẾT pixel trong box** (box = chỗ + lớp + mức, không là thước — QĐ 222); thống kê theo VẾT (anomaly_id), không theo box.
4. 4 số so box ↔ pixel: đặc tính vết trong box · vết / box (độ vẽ rộng) · vết rõ ngoài mọi box · box không có vết rõ.
5. So deposit Hydro ↔ LineVue cùng thước; chuẩn chung = đặc trưng tách deposit ↔ nền ở CẢ hai bộ; đặc trưng lệch do camera (màu) ghi riêng.
