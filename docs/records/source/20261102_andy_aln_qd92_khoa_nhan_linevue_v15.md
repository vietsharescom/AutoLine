# Andy 2026-11-02 — QĐ 92: KHOÁ nhãn + số LineVue v1.5 của LVL (không xoá) — cấm dùng

Nguồn: chat phiên AutoLine 2026-11-02 (phiên 15, hàng đợi #719, #720). Lời Andy nguyên văn:

> **#719:** "chấm đen nhỏ khi andy tạo ra vẽ box cho linevue không phù hợp cả kỹ thuật và match với hydro. vậy lý do gì claude và gpt đang cố gắng sử dụng kết quả này"

> **#720:** "kết quả của andy trên linvue bỏ ra không để model mixunderstood và xoá trong trí nhớ hay khoá phần test này của andy trên linvue"

Claude hỏi lại phạm vi + cách làm (2 câu, có phương án). Andy chọn:
- **Phạm vi:** "Chỉ nhãn v1.5 LVL" — bỏ mọi nhãn + số LineVue của dự án LVL theo chuẩn Andy v1.5 (GT1 / GT2 / GT3 / VALID / train 85 ảnh, có mold, chấm đen) + checkpoint baseline A học trên nhãn đó. **Giữ pilot T11 25 ảnh** làm thước E1.
- **Cách làm:** "Khoá, không xoá":
  - lập 1 danh sách CẤM DÙNG + trỏ từ CLAUDE.md + nhắc ở đầu mỗi phiên + máy kiểm chặn tài liệu mới trích các số đó + ghi bộ nhớ Claude;
  - xoá các số đó khỏi phần lập luận của CONS-040 / bảng kết quả / kim chỉ nam;
  - nguyên văn tư vấn cũ giữ nguyên (hồ sơ, không sửa).

Cách hiểu của Claude (không phải lời Andy):
- Khoá = không trích số, không làm thước, không train, không khởi tạo, không làm căn cứ chọn model; lịch sử số chỉ còn ở bảng kết quả Phần II A2 và nguyên văn hồ sơ cũ.
- Danh sách máy đọc: `configs/cam_dung.yaml`; máy kiểm: `scripts/check_docs.py` `cam_dung_vi_pham()` + `tests/test_cam_dung.py`.
- Hệ quả: trên LineVue **chưa có số tìm vết hợp lệ nào**; E1 (QĐ 91) là phép đo đầu tiên. Đề xuất P1 / X1 (đánh dấu chấm đen làm `not_defect` trước E1) lệch QĐ 83 ("mẫu âm … quyết ở bước train") → Claude đề xuất bỏ X1 (chờ Andy duyệt trong CONS-040).
