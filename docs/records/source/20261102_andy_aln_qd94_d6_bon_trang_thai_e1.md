# Andy 2026-11-02 — QĐ 94: cổng dừng D6 của E1 = 4 trạng thái trên IoU 0,5 với KTC theo video; ghép tâm chỉ chẩn đoán (sửa D6 QĐ 91 + X2 QĐ 93)

Nguồn: chat phiên AutoLine 2026-11-02 (phiên 16, hàng đợi #735–#741). Lời Andy nguyên văn:

> **#741:** "ok"

Trả lời cho tin Claude ngay trước (#740), gồm 5 câu:
1. "Có ghi **QĐ 94** theo bảng trên không (gồm cả ngưỡng 'tìm đúng vùng' = cận dưới R thước tâm ≥ 0,2)?"
2. "Chọn ×1 / ×2 cho E3: … không phân biệt → **×1 (rẻ)** hay **×2 (mốc F05)**?"
3. "Toạ độ: giữ **0–1000** (Claude) hay pixel (GPT)?"
4. "`defect_id`: Andy xem 7 cặp box P01 / P02 / P03 / P05 / P10 …"
5. "Cho Claude ghi QĐ 94 + tổng hợp **CONS-042** + sửa README E1 **v0.2**?"

Bối cảnh: tư vấn [ALN-CONS-041](../consultations/ALN-CONS-041_20261102_CONSULTATION_REQUEST_E1_GPT_TIM_VUNG.md) — GPT (nguyên văn `ALN-CONS-041/gpt_20261102.md`, dòng 286–552) tranh luận với Claude về D6; GPT rút đề xuất AND, chọn bảng 4 trạng thái của Claude (dòng 536–552).

**Bảng D6 được duyệt** (IoU 0,5 ghép 1–1 bỏ lớp; KTC 95 % bootstrap theo video; áp cho **đúng cấu hình sẽ vào E3**):

| Trạng thái | Điều kiện | Ý nghĩa |
|---|---|---|
| DỪNG | cận trên P < 0,5 **và** cận trên R < 0,2 | không sang E3 (Hydro diagnostic vẫn chạy) |
| TIẾP | cận dưới P ≥ 0,5 **và** cận dưới R ≥ 0,2 | sang E3 |
| TIẾP — CẢNH BÁO | một trong hai cận dưới đạt, không đủ cả hai | quyền sang E3 để đo thao tác người sửa; **không** là kết luận localization đạt, không gọi PASS; ghi rõ chỉ số yếu |
| INCONCLUSIVE | còn lại, **hoặc** IoU ra DỪNG mà thước ghép tâm có cận dưới R ≥ 0,2 ("bất đồng ghép") | Andy quyết |

Kèm: P, R điểm ước lượng · số video có lỗi · leave-one-video-out. Đổi ×1 / ×2, prompt, model hoặc cách cắt sau D6 → không dùng kết quả D6 cũ. Ghép tâm không bao giờ tạo TIẾP.

Cách hiểu của Claude (không phải lời Andy):
- "ok" = đồng ý câu 1 (QĐ 94) và câu 5 (ghi QĐ + CONS-042 + README v0.2), và chấp nhận đề xuất Claude ở câu 3 (giữ toạ độ 0–1000, giữ toạ độ thô, quy đổi theo đúng ảnh gửi, không làm tròn sớm).
- **Bổ sung #742 (Andy, nguyên văn):** "1. Nếu E1 chứng minh ×1 và ×2 thực sự ngang nhau, tôi nghiêng về giữ ×2 làm mặc định cho E3, vì bài toán hiện tại đang bị giới hạn bởi việc nhìn thấy các vết rất nhỏ hơn là bởi chi phí token." → câu 2 chốt: hoà (KTC hiệu `defect_hit_rate` và `FP / ảnh` theo cặp ảnh đều chứa 0) → **×2** cho E3.
- **Bổ sung #744 — THAY #742:** Andy dán văn bản chọn ×1 ("1. Khi ×1 và ×2 không phân biệt được: chọn ×1 … ×1 ít tốn token / API hơn, độ trễ thấp hơn và đơn giản hơn khi triển khai … F05 là mốc tham chiếu, không phải lý do bắt buộc phải chọn ×2 …"); Claude hỏi lại vì trái #742 → Andy: **"theo trả lời sau cùng"**. Câu ghi vào quyết định (nguyên văn): *"Khi kết quả so sánh ×1 và ×2 trên tập pilot không cho thấy khác biệt đủ rõ về khả năng tìm vùng và gánh nặng sửa, chọn ×1 làm cấu hình E3 vì chi phí và độ trễ thấp hơn. Đây là quyết định chọn cấu hình vận hành, không phải kết luận ×1 có chất lượng tương đương ×2 trên toàn bộ dữ liệu."* Điều kiện: ×2 phát hiện thêm vùng quan trọng (vết nhỏ / mảnh) hoặc giảm đáng kể công sửa → xem lại.
- `defect_id` (#744): ảnh chỉ box Andy · 3 kết quả cùng / khác / chưa xác định (không ép gán) · không gộp / sửa box · chỉ để định danh vết + thống kê nhóm độc lập, **không** phải bằng chứng GPT phát hiện đúng.
- Câu 2 (×1 hay ×2 khi hoà — chốt ×1 ở #744) và câu 4 (Andy xác nhận `defect_id`) **chưa có câu trả lời** — "ok" không chọn được giữa hai phương án và không thay việc Andy xem box (CA-012: "ok" chỉ áp câu có đề xuất). Ghi là mở trong README E1 v0.2 §8.
- Sửa: QĐ 91 D6 (điểm ước lượng, hai thước) · QĐ 93 X2 (ghép tâm cùng quyền với IoU trong D6) → ghép tâm chỉ chẩn đoán + quyền chuyển DỪNG thành INCONCLUSIVE. Bộ FINAL cập nhật cùng lượt: CONS-040 v1.1 (X2) · lưu đồ FINAL (dòng D6) · bảng kết quả (dòng D6).
