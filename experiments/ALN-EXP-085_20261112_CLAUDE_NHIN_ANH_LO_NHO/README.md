# ALN-EXP-085 — Lô nhỏ: Claude tự nhìn ảnh trong phiên Claude Code, đặt box + gọi lớp (không API)
ID: ALN-EXP-085 | Version: v0.1 | Status: DONE — chạy theo QĐ 243 (Andy "thử cho tôi lô nhỏ thử nghiệm khả năng của claude …") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 243) / 161 / 201 · [EXP-082](../ALN-EXP-082_20261112_LUAT_GOP_GPT_RF/README.md) · ALN-259 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [chuan_bi.py](chuan_bi.py) (ảnh lưới) · [cham.py](cham.py) (chấm) | Box Claude: [box_claude.json](box_claude.json) (sha256 `a514ad4c…885b`) | Kết quả: [ket_qua.json](ket_qua.json)
Loại: Claude nhìn bằng công cụ Read trong phiên | API? KHÔNG (không GPT, không Anthropic API) · train? KHÔNG · E3? KHÔNG
⚠️ Chạy trước, README sau (QĐ 243).

## 1. Mục đích
Andy hỏi Claude nhìn ảnh có làm được việc của GPT / RF không. Đo trên 5 ảnh pilot bằng cùng thước với B0 và chỉ RF.

## 2. Cách làm
1. Chọn 5 ảnh pilot Claude **chưa thấy nhãn**: P07–P11. Đã bỏ P01–P06 (thấy nhãn ở hình EXP-084) và P13 (thấy box ở EXP-083).
2. [chuan_bi.py](chuan_bi.py) cắt dải cáp, kẻ lưới toạ độ gốc mỗi 50 px, chia nửa trên / dưới, phóng ×1,5 — **không vẽ nhãn**.
3. Claude mở 10 ảnh lưới bằng Read, ghi box `[x, y, w, h]` + lớp + mức tin (cao / vừa / thấp) vào [box_claude.json](box_claude.json) **trước khi chấm**.
4. [cham.py](cham.py) chấm @IoU 0,3 như EXP-082 (box trong vùng bất định bỏ qua); so B0 và chỉ RF trên cùng 5 ảnh (trung bình 2 seed OOF).

## 3. Dữ liệu
pilot P07–P11: 16 vết người vẽ (crushed 9 · scratch 5 · deposit 1 · welded 1). P07 không có vết.

## 4. Kết quả (V0)
![so sánh](figs/so_sanh.png)
Đỏ = Claude · trắng = người vẽ · xanh = chỉ RF (seed 0).

| Cách | Box | TP | FP | FN | P | R | F1 @0,3 | Thao tác / ảnh |
|---|---|---|---|---|---|---|---|---|
| **Claude nhìn** | 18 | 4 | 11 | 12 | 0,27 | 0,25 | **0,26** | 4,0 |
| B0 (GPT ∪ RF) | 28,5 | 10,5 | 15 | 5,5 | 0,41 | 0,66 | 0,51 | 3,7 |
| **Chỉ RF** | 19 | 10 | 6 | 6 | **0,63** | **0,63** | **0,63** | **2,4** |
3 box Claude nằm trong vùng bất định nên không tính. 7 / 18 box Claude có tâm trong vết (tiêu chí rộng).

**Lớp trên 4 box trúng:** đúng 1 / 4 (scratch → scratch). Sai: crushed → Claude gọi scratch · deposit → scratch · welded → Claude gọi deposit (P09, mảng sần mép cáp).
**Mức tin Claude tự đánh:** cao 1 / 1 trúng · vừa 1 / 3 · thấp 2 / 14.

## 5. Kết luận
**KHÔNG ĐẠT** — Claude nhìn ảnh kém chỉ RF rõ rệt (F1 0,26 so với 0,63) và kém B0 (0,51).
1. **Tìm vết:** Claude thấy vết to rõ (P09 mảng sần, đúng chỗ) nhưng bỏ sót hầu hết vết nhỏ / mờ, nhất là **crushed** (P10: 9 vết, Claude trúng 1). Ở ảnh sạch (P07) Claude vẫn đặt 2 box nhầm.
2. **Đặt box:** box Claude lệch so với cách người vẽ (P11: đúng vùng nhưng sai chỗ; P10: box quá nhỏ) — ước lượng toạ độ bằng mắt trên lưới không đủ chính xác.
3. **Gọi lớp:** 1 / 4 đúng; nhầm crushed ↔ scratch và welded ↔ deposit — đúng những cặp khó đã biết.
4. **Mức tin có ích:** box "cao" trúng, box "thấp" phần lớn sai → nếu dùng, chỉ nên lấy box Claude tin cao.

## 6. Đánh giá, bài học
- **Đánh giá:** với ảnh LineVue, Claude nhìn = cùng loại với GPT (VLM): thấy vết to rõ, yếu ở vết nhỏ và toạ độ. Không thay được RF-DETR đã train. Vai hợp với Claude vẫn là viết / chạy code, kiểm hình, gọi lớp khi đã có box.
- **Giới hạn:** chỉ 5 ảnh / 16 vết (rất nhỏ, không có khoảng tin cậy) · ảnh nén qua công cụ Read nên chi tiết nhỏ có thể mất · pilot đã dùng nhiều lần cho B0 / RF.
- **Chưa biết:** Claude gọi lớp khi đã có box đúng (box người hoặc box RF) có tốt hơn luật bảng (EXP-081) không — chưa đo.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 243 — chạy trước, README sau |
