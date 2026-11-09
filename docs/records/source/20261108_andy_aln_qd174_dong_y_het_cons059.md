# Andy 2026-11-08 — QĐ 174: đồng ý hết 4 việc CONS-059 §4 (cổng vẽ lại = Class Card v0 · D13 = A · D1 = C · khung Class Card v0); viết lại từng bản cuối trước khi code, trình duyệt

Nguồn: chat phiên AutoLine 28 (giờ Andy UTC−5, 08/11), hàng đợi phiên 28 #46–47.

Bối cảnh: Claude hỏi (sau CONS-059 v0.6 §4): *"Andy cần quyết 5 việc (CONS-059 §4): 1. Cổng vẽ lại pilot là Class Card v0, thay cho ngưỡng số. 2. D13 = A cho vùng dày đặc nhiều loại. 3. D1 = C, kèm tiêu chí dừng. 4. Khung Class Card v0. 5. Q20 = A … Ngoài ra còn chờ duyệt README EXP-046 v0.4 và EXP-047 v0.3."* Việc 5 → QĐ 173.

Lời Andy (nguyên văn, 2 tin liên tiếp): **"đồng ý hếy triễn khái ngay approve"** · **"viết lai từng bản cuối cùng trước khi code trình"**

**Nội dung QĐ 174:**
1. **Cổng vẽ lại pilot (ALN-197) = Class Card v0** (định nghĩa + ảnh mẫu từng mục + vùng `bat_dinh`), **không** chờ ngưỡng số EXP-047; EXP-047 chạy song song, số ngưỡng vào REF-016 khi ĐẠT.
2. **D13 = A** — vùng dày đặc lẫn nhiều loại: vết nhìn rõ riêng → box riêng; li ti không tách ổn định → **1 box vùng mỗi loại** (`day_dac`), vùng khác loại được chồng; không rõ loại → vùng `bat_dinh`; `instance_box` / `region_box` lưu và chấm riêng.
3. **D1 = C** — 046B / 046C chọn luật trên dự đoán model hiện tại (out-of-fold), **khoá**, xác nhận 1 lần trên model RF-DETR train lại; **tiêu chí dừng**: model mới đổi kết luận → lấy model mới, chạy lại out-of-fold; nghiệm thu chỉ trên video mới có box.
4. **Khung Class Card v0** (GPT CONS-059 §2.5 #17): không vẽ (bụi / mốc · khe bụi) · tình trạng bề mặt — thẻ ảnh (bề mặt thô · discoloration · oxy hoá / rỗ) · lỗi có ngưỡng (scratch li ti · mòn nhẹ) · lớp lỗi (abrasion · crushed · scratch · deposit · welded, `welded_doc` là thuộc tính).
5. **Cách triển khai:** Claude **viết lại bản cuối từng tài liệu** (Class Card v0 · REF-016 v1.2 · README EXP-046 · README EXP-047) **và trình Andy trước khi code**. "approve" ở đây là duyệt **hướng** 4 việc trên; mỗi README / REF bản cuối vẫn được Andy duyệt riêng sau khi xem (QĐ 109 — Claude không tự ghi APPROVED).
