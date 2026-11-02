# Andy 2026-11-02 — QĐ 84: duyệt bảng chốt B01–B18 (bộ lớp linh động) · commit

Nguồn: chat phiên AutoLine 2026-11-02 (phiên 11, hàng đợi #589). Nguyên văn Andy: **"Andy duyệt B01–B18 · commit"** — sau khi đọc [ALN-CONS-034 v0.4](../consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) (§4 bảng chốt, §7 bảng tranh luận Andy ↔ 4 AI).

Cách hiểu của Claude (không phải lời Andy): B01–B18 của CONS-034 v0.4 → APPROVED, CONS-034 → v1.0 APPROVED. Hệ quả:
- **SRS-DATA-001 đổi** — bỏ khoá "đúng 7 lớp, không thêm lớp nào"; **QĐ 18 sửa phần lớp** ("bỏ `other`") → `other` có lại dưới dạng mục giao diện dẫn tới trạng thái `uncertain` / `out_of_scope` / `other_defect` (B05), **không phải lớp train** (B06). 7 lớp Hydro giữ nguyên làm bộ lớp chuẩn đầu tiên (hồ sơ `hydro7`); gold, fold, nhãn đã vẽ không đổi.
- Thiết kế: gói tài sản → danh mục lớp → hồ sơ + khuôn nhãn (B02–B05) · 5 trạng thái ngoài lớp · nhãn bất biến · `not_assessed` khi thêm lớp · thước đo phân tầng (B18).
- Làm theo **2 đợt** (B12): đợt 1 trong bước 2 (danh mục / hồ sơ / validator / migration + test / CVAT + prompt theo hồ sơ / chạy lại GPT pilot ≤ 1 USD trong trần QĐ 83); đợt 2 khi tới Stage 2.
- Không làm: lớp mới, gói ngành khác, ontology engine, "193" làm mục tiêu (B14).
- "commit" = commit toàn bộ thay đổi chưa commit của phiên 11 (Andy nói cùng câu).
