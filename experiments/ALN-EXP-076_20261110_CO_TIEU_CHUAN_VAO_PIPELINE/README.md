# ALN-EXP-076 — Tổng hợp tiêu chuẩn kỹ thuật → CỜ hậu xử lý trên pipeline nháp B0: đo recall / precision / F1 + đề xuất lớp mở rộng
ID: ALN-EXP-076 | Version: v0.1 | Status: DRAFT — chờ Andy duyệt (QĐ 109) | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 222 / 225 · QĐ 161 (LineVue IoU 0,3 · Hydro 0,5) · QĐ 173 (chỉ gắn cờ, không tự xoá box) · QĐ 209 (luật kết luận A / B / C / D) · [EXP-067 §0](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) (danh mục EXP-067…075) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-076/`
Loại: **thử hậu xử lý offline trên đầu ra B0** — không đổi `configs/stage1_nhap.yaml` tới khi Andy quyết | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **CÓ, nếu cần chạy lại B0** — suy luận RF-DETR trên máy Andy (RTX 2060); nếu dùng đầu ra B0 đã lưu thì CPU · 0 USD (QĐ 201)
Backlog: **ALN-246**
Phụ thuộc: EXP-067…075 xong · **QĐ luật kết luận A / B / C / D (QĐ 209) có trước khi chạy**

## 1. Mục tiêu
QĐ 225 điểm 2–4: bám đề bài Kinectrics (auto-label zero-shot) và pipeline đang chạy; tiêu chuẩn kỹ thuật phải **làm tăng recall / precision / F1** của nháp máy, không chỉ là bảng mô tả.
**Câu hỏi:** các đặc trưng / cặp dễ nhầm đạt mức **CHUẨN CHUNG** (EXP-067…075) khi biến thành cờ hậu xử lý trên nháp B0 có tăng F1 và giảm thao tác người / ảnh không? Theo số khảo sát, có nên đề xuất thêm lớp (abrasion / other)?

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu**
- Pilot T11 25 ảnh LineVue (thước E1, nhãn QĐ 138), RF `p23_hydro1` **out-of-fold** (như EXP-054 / 062 / 066) — chọn / chỉnh cờ CHỈ trên đây.
- **Q4 chấm MỘT lần cuối** với cấu hình đã khoá (không chỉnh sau khi xem Q4) · E3 giữ cho nghiệm thu B0 (ALN-030).
- Hydro: phần không gold sau khi chia (ALN-025) — chưa chia thì chỉ báo LineVue.
- Không nhãn / số LineVue v1.5 (QĐ 92).

**Cách làm**
1. Danh sách cờ từ thẻ lớp + bảng cặp dễ nhầm: chỉ đặc trưng đạt CHUẨN CHUNG (hoặc RIÊNG đúng bộ đang chấm). Ví dụ dự kiến (tuỳ kết quả EXP-067…075): **loại box** nằm trọn trong vùng bóng / mốc mảnh / khe sợi (precision) · **gợi ý vết sót** = khối vết pixel rõ ngoài mọi box máy (recall) · cờ lớp cho cặp dễ nhầm (welded ↔ deposit, spaced ↔ bent).
2. Áp từng cờ riêng rồi gộp lên đầu ra B0 (cờ chỉ gắn / đề xuất — QĐ 173; "loại" = đưa xuống cuối danh sách người xem, không xoá).
3. Đo: recall / precision / F1 (IoU 0,3 LineVue · 0,5 Hydro, QĐ 161; kèm ghép tâm) · thao tác người / ảnh (như EXP-054) · KTC 95 % bootstrap theo video.
4. Kết luận theo luật A / B / C / D (QĐ 209 — Andy chốt trước khi chạy).
5. Bảng đề xuất lớp mở rộng (abrasion / other): số vết, đặc trưng tách khỏi 7 lớp, ca không xếp được — chỉ đề xuất, Andy quyết.

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **CÓ ÍCH** | F1 pilot OOF tăng, cận dưới KTC > 0, thao tác / ảnh không tăng, **và** Q4 (một lần) cùng chiều → đề xuất đưa cờ vào `stage1_nhap.yaml` (Andy quyết) |
| **CHƯA RÕ** | tăng trên pilot nhưng KTC chạm 0 hoặc Q4 ngược chiều → giữ cờ ở chế độ báo, không đổi B0 |
| **KHÔNG** | F1 không tăng hoặc thao tác tăng → cờ chỉ còn giá trị mô tả trong tiêu chuẩn |
(luật A / B / C / D của QĐ 209 thay bảng này nếu khác)

**Giới hạn biết trước:** pilot 25 ảnh / ~10 video, đã dùng chọn ngưỡng nhiều lần (EXP-054 …) → KTC rộng · lớp hình dạng LineVue gần như không có mẫu · Hydro chưa chia gold → chưa có số Hydro · cờ phụ thuộc EXP-068 (pixel v4) và EXP-074 (bóng v2) đã khoá chưa.

### 2b. Đề xuất LUẬT KẾT LUẬN A / B / C / D cho EXP-076 (Claude, phiên 34 — CHỜ Andy ra QĐ; lấy từ [EXP-062 §2.6](../ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md), thêm con số)
| Mức | Điều kiện (pilot OOF 25 ảnh + Q4 30 ảnh, KTC 95 % bootstrap cụm theo VIDEO, ghép cặp B0 ↔ B0 + cờ) | Hành động |
|---|---|---|
| **A — cải thiện có bằng chứng** | thao tác / ảnh giảm, cận trên KTC Δ < 0 **và** recall (R tâm) không thua kém: Δ ≥ −0,03 (≈ mất ≤ 2 / 55 vết Q4) ở cận dưới KTC **và** không mất vết mức important **và** Q4 cùng chiều | đề xuất đưa cờ vào `stage1_nhap.yaml` (Andy quyết) |
| **B — tín hiệu tốt, chưa đủ** | cùng chiều A nhưng KTC chứa 0, hoặc chỉ pilot đạt | giữ cờ chế độ BÁO (hiện cho người xem, không lọc) |
| **C — gây hại** | recall giảm quá −0,03 ở cận dưới, hoặc mất vết important, hoặc thao tác tăng | bỏ cờ / thiết kế lại |
| **D — không kết luận được** | thiếu dự đoán thô, lỗi truy vết, GT không tin được | không dùng quyết định |
Không nâng B → A bằng "0 vết mất" (0 / 55 vẫn cho cận trên tỉ lệ mất ≈ 5,5 %). Seed báo riêng, không coi là đơn vị độc lập.

## 3. Cách chạy
Code viết SAU khi Andy duyệt (và sau QĐ luật kết luận): `experiments/ALN-EXP-076_20261110_CO_TIEU_CHUAN_VAO_PIPELINE/co_hau_xu_ly.py` → `runs/ALN-EXP-076/ket_qua.json` + `figs/`. GPU máy Andy chỉ khi chạy lại B0; 0 USD.

## 4. Kết quả
*(chưa chạy)*

## 5. Kết luận
*(chưa chạy)*

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — theo QĐ 225 điểm 2–4 (tiêu chuẩn → cờ trên pipeline B0) |
