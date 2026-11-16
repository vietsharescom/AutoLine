# QĐ 343 — Mã sheet DTnn thống nhất cho Sổ đặc tính V3, ghi đúng ô lưu đồ · ô 16 GPT CLASSIFICATION · ô 17 VERIFICATION (Andy Tin #1795 / #1796, 2026-11-15, phiên 52)

Nguyên văn Andy:
> *"đặt tên sheet mã số...thống nhất dễ hiểu và thể hiện đúng mã sheet đó lên đúng ô của lưu đồ pipeline."* (Tin #1795)
> *"sửa chữ trên sơ đồ rõ ràng gpt Classification (ô 16) gpt verification (ô 17)"* (Tin #1796)

Đã làm:
1. **Một nguồn mã:** `configs/ref018_v3/ma_sheet.yaml` — DT00 mục lục · **DT01–DT14 bảng dùng** (thứ tự theo luồng lưu đồ: DT01 hồ sơ cáp · DT02 chuẩn ảnh · DT03 thẻ lớp · DT04 quy đổi tên GPT · DT05 ma trận chuẩn 17 chỉ tiêu · DT06 / 06b công thức · DT07 Spec Pack · DT08 cặp lớp khó · DT09 / 09b quyền dùng · DT10 quy định box · DT11 vùng li ti · DT12 OTHER / âm / cờ · DT13 đặc tính lớp · DT14 Feature Card chưa sinh) · **DT20–DT27 chi tiết / bằng chứng**. Mỗi mã ghi ô lưu đồ + cách dùng (CODE / TÍCH HỢP / SO SÁNH).
2. Sổ V3 Excel: đổi tên sheet theo mã + sheet **DT00_MUC_LUC** (link từng sheet); `cay_lop_sheet.py` link sang `DT20_CT_MACHINE_SPEC`.
3. Lưu đồ **v1.6** (`KIEN_TRUC_DICH_QD319.mmd` + `.png`, `scripts/gan_ma_sheet_luu_do.py`): 23 ô ghi "📗 Sổ đặc tính: DTnn …"; ô 12 **GPT DISCOVERY** (không số đo từng box) · ô 16 **GPT CLASSIFICATION** (ảnh + box + thẻ lớp + Feature Card + cặp lớp khó) · ô 17 **VERIFICATION** (4a máy · 4b GPT) + Decision Policy. Ảnh cũ v1.5 không ghi đè lịch sử git.
