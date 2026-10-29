# Andy 2026-10-29 — phiên AutoLine: khách không rành dataset; Andy + Claude quyết thiết kế (gộp dữ liệu, train); Stage 0 lặp tới khi đạt (→ QĐ 19)

Nguồn: chat phiên AutoLine 2026-10-29 (viết tại dự án, không chép), lời Andy nguyên văn (giữ lỗi gõ).

## Bối cảnh
Claude ALN (tin #54) giải thích PA-004 "hỏi James về gộp train" và soạn câu hỏi gửi James.

## Lời Andy
- Tin #55: "tôi giải thích: jame không phải là chuyên gia. claude và tôi phân tích và đề xuất. 1. andy đạng thei61t kế model linevue auto label giảm labe cost và chính xác. 2. khách hàng của kinetric hay jame họ không rành về dataset là gì 3. họ chỉ đưa vài dataset có thể vài chụ vài trăm và data gì họ không rõ. 4. họ chỉ mô tả công ty ngành lĩnh vực của data yêu cầu cho prompt là gì " hãy tìm cho tôi defect loại cáp điệm/...ví dụ" hãy tham khảo lại linevue promt có nghiên cứu. 5. và model linevue qua stage 0 trả lởi được hay không? good enough, nếu thiếu thì phải thêm data hiệu chỉnh cho đến khi đạt mới qua stage 1...và như vậy để model chạy phải dựa trên gì train retrain dataa set của hydro hay gold hyro và có mix pooled data khách hay không đều do andy và claude tư vấn."

## Cách hiểu của Claude (không phải lời Andy)
- **Ai quyết thiết kế:** Andy (chủ dự án) + Claude AutoLine (trưởng kỹ thuật, QĐ 17) phân tích và quyết các câu kỹ thuật — gồm **gộp dữ liệu train model nền** (QĐ 4), train / retrain trên Hydro hay gold Hydro, có trộn dữ liệu khách không. James / khách **không** phải người quyết kỹ thuật → **không cần hỏi James** (PA-004 đóng); R-P02 xử lý bằng thiết kế (gold riêng, holdout riêng, ảnh khách không chép sang dự án khách khác).
- **Đầu vào thật của khách:** vài chục → vài trăm ảnh, không rõ là dữ liệu gì, không nhãn; kèm **mô tả công ty / ngành / loại dữ liệu** và **câu yêu cầu kiểu prompt** ("hãy tìm cho tôi defect loại cáp điện …"). → Pipeline phải đi từ **mô tả + prompt của khách** → khai báo lớp (class card, SRS-CS-001) → nguồn nháp; tham khảo nghiên cứu prompt LVL (ALN-REF-008 §11b, ALN-REF-009 RPT-031 §7 / §12, EXP-054).
- **Stage 0 lặp:** chấm "Good enough?" trên gold; **chưa đạt → thêm dữ liệu / hiệu chỉnh** (người gán thêm, train / hiệu chỉnh nguồn nháp) → chấm lại → lặp **đến khi đạt** mới sang Stage 1. Vì khách có ít dữ liệu, **model nền** (Hydro + dữ liệu đã chuẩn hoá) là chỗ dựa chính.
