# QĐ 293 — Andy1011 / cat_chuan là ảnh dẫn xuất, xong nhiệm vụ sẽ xoá → hồ sơ chỉ trỏ ảnh gốc (Andy Tin #1430, 2026-11-13, phiên 46)

Nguyên văn Andy (trả lời Claude hỏi có đăng ký Andy1011 vào DATASET_TABLE):
> *"Andy1011/: 5.582 ảnh, trong đó 433 ảnh gốc LineVue (trùng sha), còn lại là ảnh dẫn xuất / ảnh cắt. cat_chuan/: 461 ảnh cắt. cũng là từ ãnh gốc và phục vụ mục đích phân loại. xong nhiêm vụ là xoá. nên cần thận"* (Tin #1430)

Quyết định:
1. `Andy1011/` và `runs/ALN-EXP-065/cat_chuan/` = **dữ liệu làm việc dẫn xuất** từ ảnh gốc, phục vụ phân loại; **không** đăng ký là data gốc trong DATASET_TABLE; **xong nhiệm vụ sẽ xoá** (xoá = Andy làm / Andy duyệt).
2. Hồ sơ / cấu hình / test **không được phụ thuộc** 2 thư mục này: trỏ **ảnh gốc** (`data/raw/...`, sha256) + box.

Claude làm cùng lượt:
- Khoá danh sách ảnh gốc trong Andy1011: [andy1011_anh_goc_20261113.csv](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/andy1011_anh_goc_20261113.csv) — 433 ảnh (Shadow 389 · Discloration 40 · space strand 2 · KHAO_SAT_DAC_TINH 2) → sha · ảnh gốc · video; 5.149 ảnh dẫn xuất còn lại (KHAO_SAT_DAC_TINH) không giữ. `kiem_ke_v3.py` đọc tệp khoá khi thư mục đã xoá.
- REF-018 V3 phần A: ảnh âm đổi sang **ảnh gốc + box** (nhóm Andy v5 giữ `anh_goc` + `box` cho mọi ảnh cắt cat_chuan); test kiểm ảnh gốc tồn tại.
- Nhóm Andy v1–v5 (CSV) giữ — đã có ảnh gốc + box từng ảnh cắt.

Rủi ro còn (chưa sửa, ghi để trước khi xoá xem lại): 10 script cũ đọc Andy1011 / cat_chuan: bao_cao_lop_hydro.py · cat_anh_lv_track.py · do_cung_thuoc_scratch.py · gom_khao_sat_8_lop.py · gom_lop_hydro.py · loc_anh_lv_khong_trung.py · luat_scratch_rf_lv.py · mask_scratch_lv.py · rf_nhap_lv_khao_sat.py · trang_review_lv.py; `configs/tieu_chuan_ky_thuat.yaml` + `pipeline_map.yaml` + `backlog.yaml` có đường dẫn tới 2 thư mục (tham khảo).
