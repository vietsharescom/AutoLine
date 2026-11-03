# Andy 2026-11-03 — QĐ 97: E1 lượt khám phá prompt v2.3 trên 25 ảnh đã xem (không phải phép đo độc lập)

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 16, hàng đợi #776–#777). Lời Andy nguyên văn:

> **#776:** "(b) Sửa prompt v2.3:"
> **#777:** "Tôi chọn (b) – sửa prompt thành v2.3 và chạy lại 60 lượt, nhưng phải khóa đây là thí nghiệm khám phá trên tập 25 ảnh đã xem, không phải phép đo độc lập hay kết quả xác nhận."

Bối cảnh: E1-LV lượt chính (prompt v2.2, README v1.1 QĐ 96) — ×1 P 0,421 R 0,098 D6 INCONCLUSIVE · ×2 D6 DỪNG; GPT bỏ gần hết long scratch mảnh (3 / 39). Claude nghi câu "Do not report … small or thin scratches, thin dark lines" chặn đúng lớp đang chấm. QĐ 94: INCONCLUSIVE → Andy quyết; Andy chọn (b).

Cách hiểu của Claude (không phải lời Andy):
- Prompt **v2.3** (`experiments/ALN-EXP-019_…/prompt_v23.txt`, sha `cd98bbdb6405ff6661aec30987ec583a9dc33423a8f26ea0289d578292b80c87`): giữ v2.2, thay đoạn Report / Do not report — xước / mài mòn dọc sợi **kể cả hẹp** phải báo; liệt kê dạng hư hại (lõm / bẹp, đứt / tách / cong / dính, vật lạ bám lớn); chỉ bỏ xước rất ngắn li ti, chấm, vạch đen chỉ là đổi màu, mốc, bẩn, bóng, phản chiếu, khe sợi. Không gọi tên lớp.
- Chạy 60 lượt LV (25 × ×1 / ×2 + 10 lượt ổn định) ghi `runs/ALN-EXP-019/goi_lv_v23.jsonl`, chấm cùng luật README v1.1 → `ket_qua_lv_v23.json`.
- **Nhãn bắt buộc mọi nơi trích số:** "KHÁM PHÁ trên 25 ảnh đã xem — không phải phép đo độc lập / không phải kết quả xác nhận". Số v2.3 **không** thay D6 lượt chính, **không** làm căn cứ một mình để mở E3; muốn xác nhận cần ảnh mới chưa xem.
- Lượt chính v2.2 (LV + Hydro đang chạy) giữ nguyên.
