Andy giao một yêu cầu phân tích / khảo sát / đánh giá: $ARGUMENTS
Làm theo `docs/iso/AIMS_MANUAL.md` §16 (QĐ 388 — IPO × 5M). Không nhảy bước, không bỏ ô.

1. Ghi việc vào PROJECT_STATUS "HÀNG ĐỢI PHIÊN" (AIMS §11b).
2. **Từ khoá (Andy Tin #2538 — không đoán tay):** tách request thành (a) **đối tượng** = lớp / tập / model → tra mã trong cây lớp; (b) **chủ đề** = động từ + danh từ việc (ngưỡng, chỉ tiêu, good / anomaly, AUC …). Chạy `python scripts/kiem_ke.py --lop <LỚP> --phu <chủ đề…> --json runs/kiem_ke/<lop>.json`: từ khoá CHÍNH tự mở rộng từ `source_class_mapping` (mọi tên Hydro · LineVue · GPT · tiếng Việt) + `defect_spec`; từ khoá PHỤ = chỉ tiêu đo của lớp (`machine_spec`) + chủ đề. Không có lớp → tự liệt kê từ đồng nghĩa (Anh / Việt / mã) trong notebook trước khi quét.
3. **Đọc theo hạng:** bảng Method xếp theo số từ khoá phụ khớp rồi số lần nhắc → Read ít nhất mọi nguồn hạng đầu (điểm phụ cao nhất) + mọi nguồn DONE / APPROVED liên quan trực tiếp; nguồn không đọc ghi "chưa đọc" trong ô A · Method.
4. Tạo notebook `notebooks/<chu_de>.ipynb` từ `notebooks/_mau_ipo_5m.ipynb` (đặt `id` cố định cho mọi ô).
5. **A Input:** điền 5 ô Material · Method · Machine · Money · Man (nguồn + số + mức tin). Ô chưa biết = "chưa rõ + vì sao + ảnh hưởng".
6. **B Process:** điền 5 ô — pipeline / stage / vị trí ô lưu đồ (trước / sau RF) · technical spec + trạng thái · Gold có chưa · máy CPU / GPU · tiền (tiền → hỏi Andy) · ai làm.
7. **C Output — viết TRƯỚC khi tính:** thước đo + mức đạt · GT độc lập hay tự chứng · "accuracy" nghĩa là gì · nơi lưu · ai duyệt.
8. Ô kiểm đầu vào (sha registry) chạy trước mọi phép tính; lệch → dừng.
9. Tính + trình bày: bảng điều khiển → phân bố (trung vị, σ) → ma trận nhầm → ▸ Chi tiết. Chạy `python scripts/chay_notebook.py <nb> --hinh <scratchpad>`, xem từng hình.
10. Chạy `python -m pytest tests/test_ipo_5m.py -q` (ma trận đủ 15 ô) → báo Andy: kết luận 2–3 dòng + link notebook + mức trạng thái + giới hạn + việc chờ Andy. Việc chính → sổ cái.
