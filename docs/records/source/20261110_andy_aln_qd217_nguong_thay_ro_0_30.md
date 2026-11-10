# Andy 2026-11-10 — QĐ 217: chốt ngưỡng "thấy rõ" đo pixel = tỉ lệ tương phản 0,30 (vết tối), không làm tấm kiểm lượt 2

Nguồn: chat phiên AutoLine 33 (giờ Andy UTC−5, 10/11), hàng đợi phiên 33 #24–#35. Andy chấm tấm kiểm ALN-223 35 ô (phiếu `tam_kiem_223_phieu.csv`), rồi xác nhận lại 5 ô lệch (K07 · K20 · K27 · K35 · K27 / K28) sau khi Claude ghép số đo → 35 / 35 khớp ngưỡng 0,30. Claude nêu: 35 / 35 có được sau đối chiếu (phiếu gốc 31 / 35), đề xuất lượt 2 mù ~20 vết. Andy trả lời nguyên văn:

> *"không phải andy không thấy. nhưng vì andy không so sánh các vết với nhau. và không biết ngưỡng nào là min. sau khi có số đo andy đã xác nhận lại. không cần test nữa"*

**Nội dung QĐ 217:**
- Ngưỡng **"thấy rõ"** (bất thường đủ rõ để máy đưa người xem) của đo pixel v3 = **tỉ lệ tương phản (nền − vết) / nền ≥ 0,30** cho **vết tối** (tấm kiểm: rõ ≥ 0,30 · mờ ≤ 0,27 · AUC 1,00 sau Andy xác nhận). Thay z 2,5 làm ngưỡng "thấy"; z chỉ dùng lấy ứng viên.
- **Không làm tấm kiểm lượt 2.** Lý do (Andy): lượt chấm đầu lệch vì chấm từng ô riêng, không so các vết với nhau và chưa biết mức tối thiểu — không phải do không thấy.
- Phạm vi: chỉ ngưỡng "thấy" cho vết tối. **Không** chốt "lỗi / không lỗi" (thấy ≠ lỗi), không chốt ngưỡng vết sáng (abrasion — ALN-228). Không đổi vận hành B0.

Hồ sơ: [EXP-065 §8.12c](../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) · `runs/ALN-EXP-065/tam_kiem_223/ghep.json` · `tam_kiem_223_sua.json`.
