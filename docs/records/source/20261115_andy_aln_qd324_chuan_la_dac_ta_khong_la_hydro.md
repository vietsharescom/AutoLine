# QĐ 324 — Chuẩn AutoLine = cây lớp AutoLine + bảng đặc tả có đo (không phải Hydro) · Hydro GT phục vụ mục đích khác · đồng bộ toàn bộ tài liệu theo kiến trúc mới (Andy Tin #1685–#1687, 2026-11-15, phiên 50)

Bối cảnh: rà chéo ALN-RPT-047 (tài liệu cấp trên còn kiến trúc cũ; mâu thuẫn M1–M5). M1 đã quyết ở QĐ 322. Andy tranh luận (T39, RPT-038 §9b) rằng Hydro GT không còn là chuẩn.

Nguyên văn Andy:
> *"hiện nay ground truth của hydro cũng không có giá trị"* (Tin #1685)
> *"tranh luận: thiết kế mới kiến trúc đi từ pixel và bất chấp clasess nào. hydro có 7 classse và linevue thì classe khác hyrdo một số linvue có mà hydro không có. nếu lấy chuẩn hydro thì linvue không áp dụng được. do vậy clasee được thiết kế nhiều tầng và hiện tại xem là 8 + others do ít data. trong tương lai nếu new client new data thì sau khảo sát có thể điều chỉnh tăng hoặc giảm classes. ví dụ crossion defect...NHƯ VẬY Ground truth của hydro phục vụ mục đích khác."* (Tin #1686)
> *"đúng phải sửa theo kiến trúc mới bám vào đặc tính kỹ thuật rà lại tài liệu hệ thống còn thiếu gì sửa hết lại cho phù hợp."* (Tin #1687 — trả lời câu "Andy duyệt QĐ 324 này không?")

Quyết định:
1. **Chuẩn của AutoLine = cây lớp AutoLine** (nhiều tầng; hiện 8 lớp lỗi + OTHER: LONG_SCRATCH · ABRASION · CRUSHED · BENT · SPACED · BROKEN · WELDED · DEPOSIT; UNCERTAIN là trạng thái) **+ bảng đặc tả có đo** (REF-018 V3, Phần A–D). Chuẩn chung cho **máy và người**. Khách mới: sau khảo sát được **tăng / giảm lớp** theo quy tắc mở lớp QĐ 285 (vd corrosion — nay trong OTHER, QĐ 280). **Thay** phần "chuẩn định nghĩa = Hydro" của QĐ 279 · QĐ 18 (7 lớp, không other) · QĐ 10 / 164 / 166 phần "chuẩn = Hydro".
2. **Hydro GT dùng để:** (a) nguồn ảnh + vị trí vết dạy tìm chỗ **không lớp** (RF 1 lớp, K0 → ô 10) · (b) **mẫu để đo đặc tả** — đo lại bằng pixel, không lấy box Hydro làm chuẩn cỡ (QĐ 222) · (c) định nghĩa **tham chiếu ban đầu** khi mở lớp. **Không dùng làm:** chuẩn lớp · Gold của LineVue / khách khác · chuẩn vị trí / cỡ box. Nhãn Hydro giữ nguyên, không sửa (là dữ liệu).
3. **Đồng bộ tài liệu theo kiến trúc mới** (lệnh "sửa hết lại cho phù hợp"): các điều cũ mâu thuẫn với QĐ 304 / 306 / 313 / 316–323 **hết hiệu lực** ở: SRS (CS-001 / 004 / 005 / 006 / 009 / 010 · S1-001 / 003 / 004 / 005 / 007 · S2-001 / 004 · P1-006 · DATA-001 / 002 · BO-02 · ACC-04 / 05) · CONS-040 A1 / A3 / A4 / A5 / A6 (M2–M5 của RPT-047) · CLAUDE.md · SOFTWARE_ARCHITECTURE · lưu đồ. Việc **chưa** duyệt vẫn chờ: G1–G3 Gold có trợ giúp (RPT-047 §3b) · ô 54 bàn giao · ô RAG.

Áp vào: SRS v3.9 (nhóm yêu cầu mới KT) · SOFTWARE_ARCHITECTURE v1.5 · lưu đồ v1.4 · bộ FINAL (RPT-012 v1.4, CONS-040 v1.6) · CLAUDE.md · AIMS v2.23 · `canonical_classes` · FID-026 v0.3 · pipeline_map · REF-013 · RPT-008.
