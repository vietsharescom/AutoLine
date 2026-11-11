# Andy 2026-11-10 — QĐ 222: chuẩn kỹ thuật = máy đo pixel VẾT; box người vẽ chỉ cho vị trí + lớp + mức · Andy gom deposit Hydro vào folder như Andy1011

Nguồn: chat phiên AutoLine 34 (giờ Andy UTC−5, 10/11), hàng đợi phiên 34 #8–#10. Chuỗi:
- ALN-235 (deposit Andy1011 353 ảnh) KHÔNG ĐẠT: ảnh không vị trí, "vết tối rõ lớn nhất" trúng deposit ~15 / 40; 354 ảnh ≈ 113 vết thật.
- Andy: *"có sự khác biệt, nếu chạy riêng hydro thì dùng box hydro. ngày trước hydro có thể họ chỉ làm box đó là khả nặnng của họ. còn nay: linevue phải tự detect từng defect. khi một bên là box một bên là defect liệu có choiã nhau về chuẫn kỹ thuật"*
- Claude: có chọi nếu so cỡ box với cỡ vết; đề xuất 3 tầng (định nghĩa chung · đặc tính đo vết pixel chung · cách vẽ box theo khách).
- Andy: *"đo box làm chuẩng là sao? hai tư duy và cách làm khác nhau và nói thẳng là khg cùng hệ quy chiếu. hydro thì dùng mắt người vẽ xung quanh defect, mà mắt người thì không ổn định, và khả năng nhìn có hạn. và khi vẽ cũng có giới hạn to nhỏ gom lại không theo kích thước được như máy."*
- Claude: đồng ý — box người không là thước; chuẩn = máy đo pixel vết; box Hydro chỉ = chỗ + lớp + mức; hỏi ghi QĐ.
- Andy: **"Tôi làm tiếp cách này, tôi sẽ xem toàn bộ deposit của hydro gom lại trong folder và làm theo quy trình trên. claude kiềm tra và so với deposit tiệu chuẩn linvue"**

**Nội dung QĐ 222:**
1. **Hệ quy chiếu của chuẩn kỹ thuật = máy đo pixel của VẾT** (cỡ theo sợi, độ tối / tương phản, màu, phá vân), cùng một cách đo cho Hydro và LineVue.
2. **Box do người vẽ (Hydro, LineVue) KHÔNG là thước đo** — chỉ cho: vị trí (chỗ có lỗi) · tên lớp · mức chuyên gia chấm. Số cỡ box trong `configs/tieu_chuan_ky_thuat.yaml` = tham khảo cách vẽ, không phải chuẩn.
3. **Quy trình (CT-029):** Andy lướt nhanh, gom ảnh theo lớp vào folder → máy gộp frame trùng → chuẩn hoá (dải cáp, bóng T1-15, đơn vị sợi) → máy tìm vết → tấm kiểm MẪU cố định (~50 ô / lớp) cho Andy xác nhận, không xem hết ảnh.
4. **Deposit Hydro:** Andy gom toàn bộ ảnh deposit Hydro vào folder; Claude kiểm theo quy trình trên và so với deposit LineVue (cùng thước pixel).

Không đổi nháp B0 / vận hành. Gold không train (đo / so không phải train; phần gold Hydro báo riêng, không chọn ngưỡng).
