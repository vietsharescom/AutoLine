Thực thi SESSION START cho AutoLine (ALN) theo `docs/iso/AIMS_MANUAL.md` §11. Coi mọi context summary là UNVERIFIED: đọc file thật.

1. Read `PROJECT_STATUS.md` — **WORKING_ON trước tiên**; khác `(none)` → ALERT, hỏi Andy làm tiếp hay bỏ.
2. Read ALN-SES mới nhất trong `docs/records/sessions/<tháng mới nhất>/` (phiên đầu ngày: thêm ALN-DAY hôm trước trong `docs/records/daily/<tháng>/`).
3. `git status --short` + `git log --oneline -5`; đối chiếu PROJECT_STATUS. Lệch → ALERT + CA trong PROJECT_STATUS.
4. `python -m pytest tests -q` (PowerShell, `$env:PYTHONIOENCODING='utf-8'`) — gồm check_docs; đỏ → ALERT.
5. Nhắc nguồn: mọi yêu cầu / thiết kế chỉ dựa vào `docs/records/source/`; `D:\LineVue_Label` + `D:\Auto_Label` chỉ đọc, không phải nguồn yêu cầu.
5a. **Đang ở bước nào (AIMS §14.0 L8):** đọc `dang_lam` trong `configs/pipeline_map.yaml` + bảng "Quy trình từng bước" đầu `pipeline.html` → báo: bước · ô James · FID / EXP · còn thiếu · sẽ làm. Việc Andy giao phải thuộc một bước.
5b. `python scripts/progress.py` (sinh lại tiến độ — hook SessionStart cũng tự chạy) rồi **`python scripts/backlog.py`** — BACKLOG chuẩn (`configs/backlog.yaml`, AIMS §6): **Waiting Andy · In Progress · To Do sẵn sàng** + lỗi backlog; "3 việc tiếp" = mã ALN-nnn từ đây (nói việc luôn kèm mã ALN). Trang xem: `docs/records/Andy_Note/Main reports/pipeline.html` (cạnh sổ cái).
5c. **HAI BẢNG BẮT BUỘC (QĐ 336):** `python scripts/data_table.py --check` — KHO DỮ LIỆU (AIMS §13.2 D5 / D6): biến động (thiếu / thừa / đổi cỡ so manifest) hoặc bảng `data/DATASET_TABLE.md` / `data/DATASET_TABLE.xlsx` cũ → ALERT; sinh lại bằng `python scripts/data_table.py` · **và** `python scripts/ref018_v3.py --check` — SỔ ĐẶC TÍNH (AIMS §13.2 D7): `ALN-REF-018_V3_SO_DAC_TINH.xlsx` cũ hơn `configs/ref018_v3/*.yaml` → ALERT; sinh lại bằng `python scripts/ref018_v3.py --excel` · **và** `python scripts/ban_do_dac_ta.py --check` — BẢNG TỔNG ĐẶC TẢ (Sổ sheet DT00b, Andy Tin #2283): báo số chỗ LỆCH / ẨN / CŨ / đọc V2 (ngưỡng viết cứng trong code ↔ YAML) + khối link RPT-053 §0b mới / cũ (cũ → chạy `python scripts/ban_do_dac_ta.py`). Báo cả ba trong khối SESSION START. Việc chạm đặc tả / ngưỡng → đọc [ALN-RPT-053](docs/records/reports/ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md) ĐỌC NHANH + §0b trước.
6. `_inbox/` có tệp → liệt kê, hỏi Andy để xử lý theo AIMS_MANUAL §13.3 (dataset → data/raw + thẻ DS; tài liệu → REF; trả lời AI → CONS; hình → figs của thí nghiệm / báo cáo).
7. Andy giao việc → ghi từng việc vào PROJECT_STATUS "HÀNG ĐỢI PHIÊN" trước khi làm (AIMS_MANUAL §11b).
8. Báo 1 khối: SESSION START ALN [ngày] · Trạng thái · WORKING_ON · HÀNG ĐỢI · INBOX · Tests · Git · KẾ HOẠCH · **KHO DỮ LIỆU** (`data/DATASET_TABLE.md`: số bộ · tổng tệp / GB · biến động từ 5c) · 3 việc tiếp · Việc mở · ⚠️ ALERTS. Hỏi Andy bắt đầu từ đâu.

KHÔNG: đọc .env / token · ghi ra ngoài `D:\AutoLine` · commit / push khi Andy chưa confirm. (QĐ 275: không chặn gì khác — test hồ sơ đỏ / thiếu sổ cái chỉ báo.)
