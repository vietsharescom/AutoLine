# QĐ 325 — Gold có trợ giúp không rò (G1–G3) · ô 54 Bàn giao khách · ô 15a RAG (chưa bật, chờ EXP-123) — lưu đồ v1.5 (Andy Tin #1693, 2026-11-15, phiên 50)

Bối cảnh: Claude liệt kê việc chờ Andy (Tin #1687 / #1688 / #1689): 1. G1–G3 trợ giúp người vẽ Gold không rò (RPT-047 §3b) · 2. ô 54 "Bàn giao khách" · 3. ô RAG. Andy hỏi thêm Specification RAG dùng thế nào, Image RAG GPT Hydro áp vào AutoLine thế nào (Claude trả lời, không phải quyết định).

Nguyên văn Andy:
> *"đồng ý 1.2.3 G1–G3: cách trợ giúp người vẽ Gold mà không làm rò. Ô 54 "Bàn giao khách". Ô RAG viết kế hoạch thử nghiệm và dự kiến sẽ ở ô nào? Specification RAG đang thiết kế dùng thế nào? Image RAG GPT trên Hydro sẽ áp vào autoline thế nào"* (Tin #1693)

Quyết định (đúng 3 mục):
1. **G1–G3 (ô 28a vẽ Gold):** G1 **thước đo theo yêu cầu** — người khoanh, máy đo (đơn vị sợi · sáng / tối so nền · dài) + hiện định nghĩa / ảnh mẫu / ảnh âm REF-018 V3 **phiên bản khoá**, máy **không chỉ chỗ** · G2 **hai lượt** — lượt 1 người tự vẽ → khoá → lượt 2 hiện gợi ý (trộn nguồn, ẩn nguồn và điểm) chỉ để bổ sung vết sót, box thêm gắn `them_sau_goi_y`, người vẽ lại theo V4; báo recall trên **cả 2 bản Gold** · G3 gợi ý lượt 2 lấy từ nguồn **không thuộc cấu hình đang chấm** (vd model đời trước, pixel đặc tả thuần); buộc dùng cấu hình đang chấm → gắn cờ "lạc quan". Ghi vào Annotation Spec V4 (EXP-113) khi làm V4 Bước 0.
2. **Ô 54 "Bàn giao khách"** sau ô 53: chỉ khi ô 53 đạt — gói bàn giao = cấu hình đóng băng (model · prompt · đặc tả · policy · cây lớp · `cong_lop.yaml`) + báo cáo kết quả Gold một lần (LineVue `_14`, QĐ 295) + mức tự động từng lớp + công người đo trên tập đo công + hướng dẫn dùng; tài liệu gửi khách bằng tiếng Anh.
3. **Ô 15a "RAG ví dụ"** giữa ô 15 và ô 16 (K0 ⇢ 15a → 16): **chưa bật** — chờ [ALN-EXP-123](../../../experiments/ALN-EXP-123_20261115_RAG_VET_DAI_MANH/README.md) (README v0.1 DRAFT, **chưa duyệt chạy** — QĐ 109). Nếu bật: RAG + bộ gọi lớp DINOv2 cùng kho K0 → Decision Policy tính 1 phiếu.

Không gồm: duyệt chạy EXP-123 / EXP-121.
Áp vào: lưu đồ v1.5 · SRS v3.10 (KT-012…014) · SOFTWARE_ARCHITECTURE v1.6 · RPT-047.
