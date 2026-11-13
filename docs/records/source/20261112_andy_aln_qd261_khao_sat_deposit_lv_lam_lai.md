# QĐ 261 — Khảo sát deposit LineVue cũ không dùng, làm lại từ bộ ảnh cắt; xoá Andy1011/Deposit (Andy Tin #1191 / #1192, 2026-11-12, phiên 41)

Nguyên văn Andy:
> *"D:\AutoLine\Andy1011\Deposit tôi chọn từ gốc. và hiển nhiên không thể chính xác 100% có thể lẫn defect khác deposit. câu hỏi là hôm qua đã trích xuất đặc trưng có cắt hình không? và trích xuất hiện nay thế nào trong bản tiêu chuẩn kỹ thuật"* (Tin #1191)
> *"nghĩa là khảo sát deposit hôm qua không chính xác không ý nghĩa cần làm lại. và xoá bộ này đi. bộ mới andy sẽ tự chọn từ bộ cắt sẵn"* (Tin #1192)

Quyết định:
1. Kết quả khảo sát deposit LineVue trên bộ `Andy1011/Deposit` — phiên 34 (`deposit_andy1011.py`, cả ảnh) và ALN-EXP-094 v0.2–v0.4 (điểm / cửa sổ quanh 431 điểm Andy, CVAT task 61) — **KHÔNG DÙNG** làm thông số đặc tính (bộ lẫn lỗi khác; vùng đo không cắt đúng vết; v0.4 nhiễu rãnh chưa loại).
2. **Xoá** `Andy1011/Deposit` (354 tệp — bản chép y hệt data/raw/linevue, trùng sha 354 / 354). Danh sách đã giữ: [20261112_andy_aln_qd261_danh_sach_deposit_andy1011_da_xoa.csv](20261112_andy_aln_qd261_danh_sach_deposit_andy1011_da_xoa.csv).
3. **Bộ mới:** Andy tự chọn deposit từ bộ ảnh cắt sẵn `Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM/` → khảo sát lại theo quy trình ALN-278 (đo đủ từng box → thống kê → tầng 1 / 2 → bảng đặc tính).
4. Bảng tiêu chuẩn: số EXP-094 trong `bang_loi deposit` (dL · dien_tich_toi) ghi "KHÔNG DÙNG (QĐ 261)", giữ để truy vết; mức theo giai đoạn QĐ 256 / 258 (mô tả bằng lời) giữ nguyên.

Ảnh hưởng: script EXP-065 (`do_andy1011.py`, `deposit_andy1011.py`, `deposit_khoi.py`, `kiem_bong.py` phần Deposit) và EXP-094 không chạy lại được trên đường dẫn cũ (kết quả đã khoá trong README / json). CVAT task 61 không bị ảnh hưởng (ảnh đã tải lên CVAT).
