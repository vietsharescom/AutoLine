# QĐ 298 — coh + L_tb scratch: "chưa dùng chung — chờ đo theo cáp", không phải "không dùng" (Andy Tin #1492, 2026-11-14, phiên 47)

Bối cảnh: Andy hỏi (Tin #1491) *"các chỉ tiêu đo chưa được trên mẫu này, có thể trên mẫu khác có không? việc giữ lại có làm rối hay ảnh hưởng các thuật toán khác hay hiển thị gì?"*. Claude đọc lại số theo cáp ([ket_luan_thong_ke.md](../Andy_Note/KHAO_SAT_SCRATCH_HYDRO/ket_luan_thong_ke.md) dòng 33): coh scratch Hydro C1 AUC 0,72 · C3 0,83 (vết thấp hơn nền) · C2 0,12 (= 0,88 ngược chiều); gộp 0,60 vì hai chiều triệt tiêu. L_tb: Hydro 0,85 (sáng hơn) · LineVue 0,41 (tối hơn, ngược chiều). Không thuật toán pipeline nào đọc sổ V2 / V3 (chỉ scripts/ref018_v3.py, tieu_chuan.py, cay_lop_sheet.py + test) → giữ lại không làm rối.

Nguyên văn Andy:
> *"đồng ý"* (Tin #1492) — với đề xuất: đổi coh + L_tb sang "chưa dùng chung — chờ đo theo cáp"; giữ hết, không xoá, không gắn "không dùng" vĩnh viễn.

Quyết định:
1. Thêm việc `cho_theo_cap` vào Phần D ([decision_spec.yaml](../../../configs/ref018_v3/decision_spec.yaml)): chưa được làm gì cho tới khi có hồ sơ cáp (P8) — ngưỡng + chiều riêng mỗi cáp, hoặc đo |lệch khỏi nền cáp| hai chiều, kiểm AUC theo video từng cáp.
2. `LONG_SCRATCH.coh` + `LONG_SCRATCH.L_tb`: `khong_dung` → `cho_theo_cap`. `khong_dung` chỉ còn cho đặc tính đo ở mọi cáp / nguồn đều không tách (hiện 0 dòng).
3. Nguyên tắc: không loại đặc tính chỉ vì AUC gộp thấp — xem số theo cáp / nguồn trước (luật "AUC chung < 0,70 → LOẠI" của khảo sát scratch thiếu bước này).
Ngoài phạm vi: không đo lại, không đổi số V2.
