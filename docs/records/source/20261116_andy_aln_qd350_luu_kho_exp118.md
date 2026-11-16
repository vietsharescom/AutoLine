# QĐ 350 — ALN-331: lưu bộ nhãn exp118_cong_lop vào kho dataset (Andy Tin #1879, 2026-11-16, phiên 54)

Nguyên văn Andy:
> *"ALN-331: 219 là gì"* (Tin #1878) · *"lưu vào kho dataset"* (Tin #1879 — trả lời câu hỏi (a) giữ 219 box + (b) chép 122 ảnh cắt)

Quyết định:
1. **(a)** Giữ 219 box của bộ `exp118_cong_lop`: khung do GPT tìm trong các lượt chạy LVL cũ (RPT-026), lớp do Andy gán (v5). Không phải nhãn LineVue v1.5 (QĐ 92 không áp dụng). Ghi nguồn trong `configs/data_sources.yaml`.
2. **(b)** 122 mã ảnh cắt (vòng 1–3 RF-DETR), trước đây chỉ nằm trong `Andy1011/`, được chép vào kho thành **ALN-DS-010 `data/raw/linevue_anh_cat`**: 120 tệp, 16,6 MB, có manifest sha256. Hai cặp mã cùng byte: X068 = X084 và X080 = X087.
3. Trong danh sách `exp118_danh_sach_20261115.json`, mỗi ảnh có thêm trường `tep` trỏ tới tệp thật trong kho, sha khớp. `scripts/data_table.py --check` báo lỗi khi tệp thiếu hoặc sha lệch. Từ nay xoá `Andy1011/` không làm mất ảnh của bộ nhãn này (việc xoá vẫn phải hỏi Andy).
