# QĐ 262 — Bảng đặc tính kỹ thuật: 1 file chính, sheet BANG_CHINH (Hydro · LineVue · Chuẩn chung · Tầng); đo LineVue cùng thước (Andy Tin #1195–#1197, 2026-11-12, phiên 41)

Nguyên văn Andy:
> *"bảng này … ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx đã cập nhật chỉnh sửa mới nhất thông tin và thiết kế đúng chưa? ví dụ bảng chính là gì? có cột tên lớp và các cột chỉ tiêu cho từng hydro, cột linevue, và cột kết hợp chuẩn chung … khi nhìn chỉ nhìn file tổng này là hiểu. và code cũng link tới file này. khi nào cần chỉnh hay làm gì cũng chỉ file chính này"* (Tin #1195)
> *"đồng ý thiết kế bảng và còn LineVue đo trên box GPT, nên chưa cùng thước. làm luôn"* (Tin #1197)

Quyết định:
1. `docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx` = **file chính duy nhất** của đặc tính kỹ thuật. Sheet đầu **`BANG_CHINH`**: mỗi dòng = lớp × chỉ tiêu; cột Lớp · Tầng · Chỉ tiêu · Đơn vị · Chiều · HYDRO (ngưỡng · dải · AUC · n) · LINEVUE (ngưỡng · dải · AUC · n) · CHUẨN CHUNG (ngưỡng dùng · hành động) · Trạng thái · Nguồn · Cập nhật. Mỗi chỉ tiêu 1 dòng (số mới nhất); số cũ sang sheet `LICH_SU`; sheet khác = phụ lục.
2. **Code đọc BANG_CHINH** (src/autoline/tieu_chuan.py, có test kiểm cấu trúc); sinh lại xlsx từ yaml phải GIỮ NGUYÊN BANG_CHINH (Andy sửa thẳng trong Excel).
3. **Đo LineVue cùng thước với Hydro:** vùng vết = mask pixel lệch nền trong box (thay box GPT thô); kiểm trước trên Hydro bằng IoU với mask chuyên gia; cùng chỉ tiêu, cùng chuẩn hoá z theo nền cùng video, cùng góc trục.
