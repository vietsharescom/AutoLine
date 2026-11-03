# Andy 2026-11-03 — QĐ 107: nhắc lại chủ trương dự án + sửa sai (lưu đồ không cố định, linh động tìm giải pháp)

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 18, hàng đợi #869). Lời Andy nguyên văn (giữ lỗi gõ):

> **#869:** "tôi nhắc lại chủ trương và sửa sai ghi lại . "Mục đích dự án là tìm model tốt nhất hỗ trợ cho người gán nhãn tiết kiệm công và chi phí nhân công. jame từ kinetric chỉ là người đề xuất mô hình và họ mong đợi là zeroshot hay few shot dùng vlm không bắt buộc gpt hay qwen hay sam 3... lần đầu họ đưa chúnh tôi tự đề xuất và tự chọn data. Chúng tôi đã chọn hydro dataset vì có đủ chuyên gia và gold. lần 2 họ đề xuất chúng tôi lưu đồ theo jame gửi. nhưng cũng không phải vì thế mà fix. rất linh động khi tìm giải pháp phù hợp."

Bối cảnh: ngay trước đó (#867–#868) Andy phản đối câu Claude viết "Lưu đồ FINAL hiện cấm ghép" — Claude truy ra luật "không union / cascade ở cold start" (CONS-040 A6) do **chính Claude đặt** trong phiếu CONS-039, GPT đồng ý theo phiếu, vào bộ FINAL qua QĐ 93; ALN-EXP-023 (QĐ 106) vừa cho thấy GPT + RF-DETR bổ trợ (R @ 0,3 0,34 → 0,51).

Cách hiểu của Claude (không phải lời Andy):
1. **Mục đích dự án** = tìm **model / cách làm tốt nhất** giúp người gán nhãn **tiết kiệm công và chi phí nhân công**. Mọi lựa chọn đo bằng mục đích này.
2. **James (Kinectrics)** chỉ **đề xuất mô hình**; kỳ vọng là zero-shot hoặc few-shot dùng VLM — **không bắt buộc** GPT, Qwen hay SAM 3.
3. **Lần 1** khách giao để nhóm tự đề xuất, tự chọn dữ liệu → chọn **Hydro** vì có chuyên gia + gold. **Lần 2** khách đề xuất làm theo **lưu đồ James** (3 slide).
4. **Lưu đồ James không cố định** ("không phải vì thế mà fix") — **linh động** đổi khi có giải pháp phù hợp hơn có bằng chứng.
5. Hệ quả (Claude áp): bộ FINAL (QĐ 93, CONS-040) là **kế hoạch đang dùng, không phải luật cấm**. Các mục do AI tư vấn đặt ra (vd A6 "không union / cascade ở cold start") **không chặn** thử nghiệm hay áp dụng khi số đo cho thấy cách khác tốt hơn — ghi nguồn + bằng chứng, đổi bằng QĐ. Không dùng chữ "cấm" cho luật do AI tự đặt.
