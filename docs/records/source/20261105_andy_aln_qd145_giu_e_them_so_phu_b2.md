# Andy 2026-11-05 — QĐ 145: giữ nhánh E như đã ghi trước (QĐ 144) · thêm số phụ ghi trước cho EXP-030 bước 2 (README v0.6)

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 23, giờ Andy UTC−5). Sau b1e (E fallback 33 / 76 vì σₙ MAD bị vân sợi làm phồng), Andy đưa đánh giá GPT (`docs/records/Andy_Note/GPT.md`, chọn (1)) và hỏi "phân tích báo cáo hướng đi tốt nhất". Claude đề xuất (a): đồng ý (1) + thêm 4 mục số phụ vào README v0.6 (không đổi số chính) — Andy duyệt README rồi code / chạy b2; (b): chạy b2 đúng v0.5.
Lời Andy (nguyên văn): **"dong y a"**

**Nội dung QĐ 145:**
1. **Giữ nhánh E đúng FID-008 v0.4 §3.6** (QĐ 144) — không sửa σₙ / ngưỡng sau khi xem b1e. Sửa luật loang (nếu có) = phiên bản mới, thăm dò, có pilot + tập xác nhận riêng.
2. README EXP-030 → **v0.6**: thêm số phụ ghi trước (không đổi số chính D vs B, E vs B): (1) tỉ lệ box ra OBB + chất lượng khi `generated` cạnh số cả chuỗi · (2) cải thiện / làm xấu theo từng vết so với box gộp · (3) phân tầng E theo tương phản / σₙ / tỉ số · (4) khoá sha `mask_obb.py` + ngưỡng `lg_*` vào `khoa_b2.json`.
3. README v0.6 là **DRAFT** — chạy b2 sau khi Andy duyệt chính README v0.6 (QĐ 109).
