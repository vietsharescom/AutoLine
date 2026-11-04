# Andy 2026-11-04 — QĐ 121: duyệt cập nhật EXP-032 theo đồng thuận tư vấn GPT / Copilot + 3 đề xuất cuối của Claude

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 20). Lời Andy nguyên văn: **"duyệt cập nhật vào đồng thuậ. ý kiến đề xuất cuối cùng cladue"** — trả lời bảng phân tích tư vấn GPT (`experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/tu_van/gpt_20261104.md`, 15.172 B, `f799bfc4…`) + Copilot (`…/tu_van/copilot_20261104.md`, 3.046 B, `6d537b0d…`) trên README ALN-EXP-032 v0.2.

**Nội dung QĐ 121:**
1. **Cập nhật README ALN-EXP-032 → v0.3 theo đồng thuận:** nhận 11 sửa của GPT §3 (box trùng tách khỏi `fp_keo` · `bat_dinh` không phải FP / âm · cờ `mask_clipped_defect` · chạy từng phép lọc riêng, khoá ≤ 2 cấu hình cuối · định nghĩa "gần đó" bằng phép ghép · dương người / máy báo riêng, kiểm chéo theo lượt quay / nhóm vết · khoá crop / context / prompt Qwen · 2 ngưỡng t_low / t_high, `uncertain` giữ box · lô video chưa dùng là số quyết định, E3 chỉ chẩn đoán · kiểm model train-on-23 trên dữ liệu chưa dùng · báo số box xoá / kéo / trùng / vết mất / box mỗi ảnh) + 2 ý Copilot (ảnh sạch xác nhận thêm — ALN-161 · KEEP / DELETE / ADD %; Δp ≥ 0,10 / Δr ≤ 0,03 là ứng viên giới hạn, khoá sau audit). Không nhận (Copilot): chỉnh top K trên gold E3 · IoMin 0,6 / 0,7 · GPT xác minh từng box · "top 5 R giảm ít".
2. **FID-000 N3 sửa → v0.8:** thêm loại **`fp_trung`** (box máy trùng trên vết đã được box khác khớp → người phải **xoá**), tách khỏi `fp_keo` (chỉ box lệch hình, vết chưa được khớp → **kéo sửa**).
3. **Lô quyết định bước 4:** Claude kiểm lượt quay còn lại trước rồi báo số (đã kiểm: 18 nguồn, 15 đã dùng; còn `_09` 194 · `_14` 226 niêm phong · `old_old_defect_folder` 39 ảnh không rõ lượt quay) — Andy chọn lô ở README v0.3 §7a.
4. **Phân xử nguyên nhân FP:** Claude gán sơ bộ mù nguồn; **Andy kiểm mẫu ~20 %** + **kiểm hết** các nhóm dùng làm mẫu âm cho bộ xác minh.

README v0.3 vẫn **DRAFT** — chạy bước 1 audit cần Andy duyệt chính README v0.3 (QĐ 109).
