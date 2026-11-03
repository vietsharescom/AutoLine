# Andy 2026-11-03 — QĐ 98: E1 lượt khám phá prompt MỞ kiểu LVL-EXP-037 trên 25 ảnh LineVue pilot, dải ×1

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 17, hàng đợi #795–#797). Lời Andy nguyên văn:

> **#795:** "prompt mở kiểu EXP-037  làm gì"
> **#796:** "trên data nào"
> **#797:** "ok"

Bối cảnh: Phụ lục A RPT-013 (Andy #794) — Hydro cùng 31 khung: prompt cũ R 0,43 vs v2.2 R 0,36 (câu cấm ít ảnh hưởng); LineVue v2.2 → v2.3 R 0,10 → 0,26 (câu cấm ảnh hưởng mạnh). Prompt mở chưa từng chấm theo vết trên pilot T11. Claude đề xuất 3 phương án: (a) dải ×1, 25 lượt (~0,25 USD) · (b) thêm ảnh nguyên khung · (c) không chạy; Claude khuyên (a). Andy trả lời "ok".

Cách hiểu của Claude (không phải lời Andy):
- "ok" = phương án **(a)** (phương án Claude khuyên): chỉ LineVue, 25 ảnh pilot T11, dải cáp ×1 (cùng dải E1), 25 lượt, không lượt ổn định, không ảnh nguyên khung, không Hydro.
- Prompt `experiments/ALN-EXP-019_…/prompt_mo.txt` (sha `a1f3be07755016333a1ec890015961979edbdfeaeb1409107b871af205418a0c`): câu ngữ cảnh + câu tìm lỗi **nguyên văn** LVL-EXP-037 `A_box`; bỏ "and a short name (1-3 words) describing the defect" + câu định dạng JSON có `label` (schema E1 strict không có `label`); thêm câu toạ độ 0–1000 như v2.2.
- Ghi `runs/ALN-EXP-019/goi_lv_mo.jsonl`, chấm cùng luật README v1.1 → `ket_qua_lv_mo.json`.
- **Nhãn bắt buộc:** "KHÁM PHÁ trên 25 ảnh đã xem — không phải phép đo độc lập / không phải kết quả xác nhận" (như QĐ 97). Không thay D6 lượt chính.
