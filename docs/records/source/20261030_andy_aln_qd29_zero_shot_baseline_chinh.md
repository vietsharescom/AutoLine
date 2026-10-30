# Andy 2026-10-30 — QĐ 29: zero-shot làm baseline chính (thay Baseline A LVL bị nhiễm `new_inspection_09`)

Nguồn: chat phiên ALN 2026-10-30, lời Andy nguyên văn:
- Tin #235: "Train lại Baseline A thời gian bao lâu"
- Tin #237: "có phương án nào khác"
- **Tin #239 (quyết định): "Zero-shot làm baseline chính"**

Bối cảnh (lời Claude, Tin #234–#238): khảo sát R23 (ALN-RPT-007 §3e, V0) — cả 5 nhánh checkpoint LVL-EXP-056 (Baseline A) đã train trên `new_inspection_09` (3 ảnh), video gold dự kiến. Claude nêu (a) đổi video gold · (b) Baseline A chỉ chấm `ni_14` · (c) train lại Baseline A (~18 phút GPU nhưng ~nửa ngày công, số vẫn trên nhãn v1.5) · (d) bỏ Baseline A, dùng mốc zero-shot (ALN-050) · (e) xin video mới của khách · (f) tìm checkpoint LVL khác. Claude đề xuất (d) làm mốc chính + (b) làm ghi chú lịch sử.

Cách hiểu của Claude:
1. **Baseline chính = zero-shot** (mô hình chưa từng train trên LineVue, vd VLM Qwen — ALN-050). Mọi so sánh "pipeline AutoLine hơn điểm xuất phát bao nhiêu" dùng mốc này.
2. **Baseline A (LVL-EXP-056) không còn là baseline**; không dùng để ra quyết định. Phần "ghi chú lịch sử chấm trên `ni_14`" là đề xuất của Claude, Andy chưa nói riêng → làm chỉ khi rảnh, không chặn việc nào.
3. **Gold giữ ứng viên `ni_09` + `ni_14`** (chốt ở FID-002) — không phải đổi vì Baseline A.
4. ~~Câu 39 ảnh `old_defect_folder` (RPT-007 §3e câu 2) chưa có trả lời trong tin này.~~ → (5) dưới.

**Bổ sung (5) — Tin #240 → #241:**
- Claude Tin #240 (lời Claude): "Còn 1 câu chờ Andy: 39 ảnh `old_defect_folder`. Tôi đề xuất không đưa vào gold. Nếu dùng để train thì chỉ sau khi chuẩn hoá cỡ và định dạng, vì hiện cỡ và định dạng trùng khớp hoàn toàn với nhãn 'có lỗi'."
- **Tin #241 (quyết định): "ok claude"**
5. **39 ảnh `old_defect_folder`** (R18): **không đưa vào gold**; nếu dùng để train → chỉ sau chuẩn hoá cỡ / định dạng (FID-003), ghi rõ nguồn.
