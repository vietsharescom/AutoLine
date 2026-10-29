Thực thi SESSION END cho AutoLine (ALN) theo `docs/iso/AIMS_MANUAL.md` §11. Trạng thái trên đĩa phải khớp sự thật của phiên.

1. `python -m pytest tests -q` (gồm check_docs) — đỏ thì sửa hoặc ghi rõ vào WORKING_ON.
2. HÀNG ĐỢI PHIÊN: việc chưa XONG → chuyển thành PA / CT trong VIỆC MỞ (ghi `CHUYỂN → CT-NNN`), báo Andy danh sách; rồi `PROJECT_STATUS.md`: WORKING_ON (`(none)` nếu xong; còn dở → bước kế tiếp cụ thể), TRẠNG THÁI, 3 việc tiếp, VIỆC MỞ (đóng việc xong + bằng chứng), thêm 1 dòng LỊCH SỬ.
3. Viết `docs/records/sessions/YYYY-MM/ALN-SES-YYYYMMDD-NN.md` (Tóm tắt · Đã làm · Quyết định · Việc tiếp · Rủi ro / mang sang). Phiên cuối ngày → `docs/records/daily/YYYY-MM/ALN-DAY-YYYYMMDD.md`.
4. `_inbox/` còn tệp → báo Andy (§13.3). CHANGELOG; đổi tên tệp → NAME_MAP; `python scripts/check_docs.py --index`.
4b. Tiến độ + kế hoạch tổng: EXP / FID mới → thêm vào `configs/pipeline_map.yaml` (+ `trang_thai` / `thieu` bước, `ke_hoach`, `thu_tu`) → `python scripts/progress.py` (sinh lại **ALN-RPT-001 + `pipeline.html` + khối §0c ALN-RPT-004**) → `--check` 0 vi phạm · `python scripts/data_table.py` (sinh lại bảng kho; `--check` 0 biến động). Không viết tiến độ tay ở nơi khác.
4c. Kho dữ liệu: phiên có thêm / đổi dữ liệu → cập nhật `configs/data_sources.yaml` + `manifest_sha256.json` + thẻ ALN-DS → `python scripts/data_table.py` (0 biến động) — AIMS §13.2 D5.
5. Báo Andy: đã làm gì, tệp đổi, việc mở; hỏi commit / push (không tự làm).
