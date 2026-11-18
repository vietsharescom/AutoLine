# QĐ 380 — Luật "là lỗi" theo 3 vùng: máy chắc thì tự quyết, không chắc thì gắn cờ cho người (Andy Tin #2375 / #2376, 2026-11-18, phiên 62)

Bối cảnh: EXP-141 (ALN-RPT-054 v1.2): một ngưỡng cạnh không đạt — cờ bắt lỗi Ngưỡng 1 54 % · Ngưỡng 2 15 %; độ sáng tách tốt hơn (AUC 0,74). Andy hỏi cờ bắt lỗi dùng làm gì (Tin #2374).

Nguyên văn Andy:
> *"cờ nghĩa là nghi ngờ ngưỡng. và máy không chắc. máy muốn để người quyết."* (Tin #2375)
> *"đơn giản vậy thôi nói gì khó hiểu quá. làm vậy đi"* + bảng 3 vùng (Tin #2376)

## Quyết định
1. Luật "là lỗi" có **3 vùng** cho mỗi box (theo lớp):
| Vùng | Máy làm | Người làm |
|---|---|---|
| Chắc chấp nhận (số đo rất thấp) | tự cho qua | không xem |
| Không chắc → cờ (số đo gần ngưỡng) | gắn cờ | quyết |
| Chắc lỗi (số đo rất cao) | tự gán lỗi | chỉ kiểm mẫu |
2. Mỗi lớp có **2 ngưỡng** (dưới / trên) thay 1 ngưỡng. Thước đo: phần máy tự quyết phải đúng cao · số box đưa người (cờ) càng ít càng tốt.
3. Việc kế: **T54 = EXP-142** chọn đặc tính + 2 ngưỡng theo lớp từ nhãn đã có (lô 2 + X141), kiểm bỏ-1-video — README DRAFT, Andy duyệt trước khi chạy (QĐ 109). Chưa đổi Sổ / YAML cho tới khi có số EXP-142.
3b. **[Andy Tin #2377 "không cần thử nữa đi tiếp. ghi vào báo cáo"]** EXP-142 **HOÃN** · số TẠM theo độ sáng `sang` (< 0,229 chắc chấp nhận · > 16,2 chắc lỗi; thử nhanh X141: máy tự quyết 50 % box đúng 91 %, cho qua nhầm 4) → `chuan_v02_khoa.yaml` mục `buoc_2_ba_vung_tam` + ALN-RPT-054 §0c. Kiểm thật ở lượt chấm video mới (T45).
4. Quyền máy (DT09): vùng "chắc chấp nhận" / "chắc lỗi" chỉ dùng thật khi đặc tính đạt bậc đủ (THRESHOLD_VALIDATED) — trước đó vẫn hiện cho người (chỉ xếp xuống / lên).
