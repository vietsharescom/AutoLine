# Andy 2026-11-02 — QĐ 88: tạm dừng nhánh cải thiện GPT, đi tiếp model nền · CONS-036 FINAL (câu 5–9 §4.4)

Nguồn: chat phiên AutoLine 2026-11-02 (phiên 12).
- Andy #641 (nguyên văn): **"tôi cũng thấy claude đang tập trung vào gpt nhiều quá. gpt hay qwen trước đây đã từng thử trên dataset cable nhưng khg cao, đó là lý do combine với rf detr. lần này autoline đã làm khác nhưng phải xem lại ngoài gpt qwen còn phương án khác không? còn nếu gpt không được thì đi tiếp chứ không dậm chân tại chồ. xem và đánh giá ý kiến gpt rất sâu rất dài."**
- Claude trình CONS-036 §4.4 câu 5–9 (mỗi câu có khuyến nghị) + phân tích `ALN-CONS-035/claude_phan_tich_gpt_v2_20261102.md` + CA-022.
- Andy #642 (nguyên văn): **"đồng ý . tổng hợp trình tôi cons 35 final và list công việc ưu tiên tiếp theo. cập nhật lại bản kế hoạc html"**

Duyệt (theo khuyến nghị):
- **Câu 9 — tạm dừng nhánh cải thiện GPT M1** (crop / prompt / anchor) → NOT_RUN có lý do; M1 giữ vai trò gợi ý (QĐ 81 / 85 / 87). Đi tiếp kế hoạch gốc detector-first: T11c → FID-007 DONE → ALN-036 → FID-011 / EXP-004 (model nền RF-DETR 7 lớp Hydro, báo theo lớp).
- **Câu 5** — chỉ còn **kiểm mù luật crushed ↔ long scratch / broken** (phục vụ người duyệt); chẩn đoán crop GPT → NOT_RUN theo câu 9.
- **Câu 6** — "chưa xem" = nhóm vết Andy chưa từng xem (sổ tiếp xúc REF-014 / T01–T03), chia theo nhóm vết + video; thiếu mẫu → INCONCLUSIVE / exploratory.
- **Câu 7** — T11c báo riêng crushed / long scratch · khoảng cách tâm chuẩn hoá · 10 ảnh cũ và ca khó báo tách · thử nghiệm sau dùng 4 trạng thái PASS / FAIL / INCONCLUSIVE / NOT_RUN.
- **Câu 8** — workflow benchmark (phút / ảnh, box giữ / xoá / thêm, lỗi bỏ sót, có / không gợi ý) → việc mở Stage 1.

Cách hiểu của Claude (không phải lời Andy): "cons 35 final" = báo cáo tổng hợp CONS-036 chốt bản cuối (v2.0) + phiếu CONS-035 DONE; kết quả áp dụng T11c ghi bổ sung sau 03/11 (CT-025). Không gồm commit / push.
