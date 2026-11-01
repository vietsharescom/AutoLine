Thực thi SESSION END cho AutoLine (ALN) theo `docs/iso/AIMS_MANUAL.md` §11. Trạng thái trên đĩa phải khớp sự thật của phiên.

1. `python -m pytest tests -q` (gồm check_docs) — đỏ thì sửa hoặc ghi rõ vào WORKING_ON.
2. HÀNG ĐỢI PHIÊN: việc chưa XONG → thành việc **`ALN-nnn` trong `configs/backlog.yaml`** (ghi `CHUYỂN → ALN-nnn`; không tạo mã CT- / PA- mới — AIMS §6), báo Andy danh sách; rồi `PROJECT_STATUS.md`: WORKING_ON (`(none)` nếu xong; còn dở → bước kế tiếp cụ thể), TRẠNG THÁI, 3 việc tiếp, VIỆC MỞ (đóng việc xong + bằng chứng), thêm 1 dòng LỊCH SỬ.
3. Viết `docs/records/sessions/YYYY-MM/ALN-SES-YYYYMMDD-NN.md` (Tóm tắt · Đã làm · Quyết định · Việc tiếp · Rủi ro / mang sang). Phiên cuối ngày → `docs/records/daily/YYYY-MM/ALN-DAY-YYYYMMDD.md`.
4. `_inbox/` còn tệp → báo Andy (§13.3). CHANGELOG; đổi tên tệp → NAME_MAP; `python scripts/check_docs.py --index`.
4a. **Bám pipeline.html (AIMS §14.0 L8):** cập nhật `dang_lam` (`configs/pipeline_map.yaml`) → `python scripts/progress.py`; đổi bước / có FID, EXP đổi trạng thái → cập nhật ALN-RPT-008 §5–§6.
4b. Backlog (AIMS §6): cập nhật `configs/backlog.yaml` — trạng thái việc đã đổi, việc mới (mã kế tiếp trong dải epic, có cha / DoD / blocked_by), EXP / FID mới gắn vào việc; `python scripts/backlog.py` 0 lỗi. Tiến độ + kế hoạch tổng: EXP / FID mới → thêm vào `configs/pipeline_map.yaml` (+ `trang_thai` / `thieu` bước, `ke_hoach`, `thu_tu`) → `python scripts/progress.py` (sinh lại **ALN-RPT-001 + `pipeline.html` + khối §0c ALN-RPT-004**) → `--check` 0 vi phạm · `python scripts/data_table.py` (sinh lại bảng kho; `--check` 0 biến động). Không viết tiến độ tay ở nơi khác.
4c. Kho dữ liệu: phiên có thêm / đổi dữ liệu → cập nhật `configs/data_sources.yaml` + `manifest_sha256.json` + thẻ ALN-DS → `python scripts/data_table.py` (sinh lại `data/DATASET_TABLE.md` + `data/DATASET_TABLE.xlsx`; 0 biến động, Excel không cũ) — AIMS §13.2 D5.
4d. Sổ cái dự án (AIMS §11d L7) — `docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md`:
   - **QĐ 66:** sổ phải đủ **từ trong phiên** (cập nhật cùng lượt mỗi khi có thay đổi). Ở đây chỉ rà + hỏi bổ sung:
   - **Hỏi Andy:** "Phiên này cần cập nhật chi tiết gì vào sổ cái?" + liệt kê sự kiện chính của phiên Claude định ghi (QĐ · FID APPROVED · EXP DONE · RPT · tư vấn có trả lời · CA · đổi kế hoạch / dữ liệu lớn).
   - Andy nêu → ghi theo ý Andy. Andy không nêu / "không" → **Claude tự ghi**: mỗi sự kiện một mục `SC-YYYYMMDD-NN` (điểm nổi bật + ≥ 1 biểu đồ / hình trong `figs/<mã mục>_<TÊN>/` + chú thích "Cách đọc" + link báo cáo nguồn) + dòng thời gian / bảng tổng / biểu đồ hành trình Phần A.
   - **Không** sinh Word `Daily Reports.docx` trừ khi Andy yêu cầu (QĐ 66). Rà: `python scripts/progress.py` (khối việc ALN Phần A) + `check_docs` 0 vi phạm (gồm `so_cai_thieu`).
5. Báo Andy: đã làm gì, tệp đổi, việc mở; hỏi commit / push (không tự làm).
