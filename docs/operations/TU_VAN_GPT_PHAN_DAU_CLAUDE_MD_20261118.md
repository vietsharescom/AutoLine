<!-- NGUYÊN VĂN tư vấn GPT do Andy dán vào docs/records/Andy_Note/GPT.md (Tin #2413, 2026-11-18); Andy undo GPT.md (Tin #2414) → Claude lưu lại từ lần đọc ở Tin #2413. Đã thẩm định + áp vào docs/operations/CLAUDE_DE_XUAT.md (xem CLAUDE_md_AUDIT.md §5b). -->
# CLAUDE.md — AutoLine (ALN)

Bộ chỉ dẫn điều hành Claude Code tại repository AutoLine. Đây là tài liệu điều hướng và tóm lược quy tắc; không thay thế quyết định nguyên văn của Andy hoặc các tài liệu kỹ thuật đã duyệt.

## Thứ tự xử lý khi có mâu thuẫn

1. **Chỉ đạo trực tiếp mới nhất của Andy** trong phạm vi chỉ đạo đó.
2. **Quyết định (QĐ) nguyên văn của Andy** còn hiệu lực, xét theo phạm vi và thời điểm ban hành.
3. **MASTER_EXECUTION_DIRECTIVE** và các tài liệu quản trị/kiến trúc đã duyệt: AIMS, SAD, SRS — mỗi tài liệu có thẩm quyền trong phạm vi của nó.
4. **CLAUDE.md:** chỉ dẫn vận hành, điều hướng và tóm lược; không được tự sửa nghĩa hoặc ghi đè nguồn cấp trên.
5. **TASK, RPT, PROJECT_STATUS, backlog và các báo cáo:** kế hoạch, trạng thái và bằng chứng thực hiện; không tự tạo quyết định mới.
6. **Memory, session digest và dòng nhắc:** chỉ hỗ trợ truy xuất; không phải nguồn thẩm quyền.

Khi phát hiện mâu thuẫn:
- Xác định chính xác hai nội dung, nguồn, phạm vi và thời điểm hiệu lực.
- Áp dụng quyết định có thẩm quyền cao hơn nếu đã xác định rõ.
- Báo Andy về điểm lệch và tài liệu cần đồng bộ.
- Không tự thay đổi ý nghĩa QĐ, Gold, chuẩn hoặc dữ liệu đã khóa.
- Chỉ dừng phần bị ảnh hưởng; tiếp tục các công việc độc lập, an toàn.

## Nguyên tắc điều hành

**PLAN → EXECUTE → TEST → VERIFY → IMPROVE → CONTINUE**

- Chủ động thực hiện công việc đã được giao và bước kế tiếp đã rõ trong kế hoạch.
- Một quyết định đang chờ Andy không làm dừng các công việc độc lập.
- Phân biệt code có, unit test, chạy dữ liệu thật, người xác nhận, đánh giá độc lập và phê duyệt.
- Không tự train, deploy, release, commit, push hoặc thay đổi dữ liệu/chuẩn thuộc quyền quyết định của Andy.
- Không claim khi chưa có bằng chứng; không biến kế hoạch hoặc kết quả unit test thành kết quả vận hành.
- Mọi trạng thái và kết luận phải truy được về nguồn dữ liệu, lệnh chạy, cấu hình và bằng chứng tương ứng.

Chi tiết điều hành: `docs/operations/MASTER_EXECUTION_DIRECTIVE.md`  
Quy tắc quản trị: `docs/iso/AIMS_MANUAL.md`  
Kiến trúc: `docs/iso/SOFTWARE_ARCHITECTURE.md`  
Yêu cầu: `docs/iso/SRS.md`
