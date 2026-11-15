# QĐ 317 — Vai trò Qwen: chỉ gọi lớp trên vùng RF, không tìm vết; đo rồi quyết (ALN-CONS-071 §4 mục 3) (Andy Tin #1623, 2026-11-14, phiên 48)

Bối cảnh: Claude giải thích (Tin #1619): Qwen tìm vết đã thất bại · dùng tìm dải cáp được · gọi lớp trên box chưa thử; giữ để làm zero-shot cold start cho khách chưa có nhãn (DINOv2 cần mẫu đã gán; Qwen đọc class card bằng chữ). Grok + GPT: không dùng VLM làm detector; benchmark trước khi chọn 2B / 4B. Tin #1622: phiếu CONS-071 sót "Qwen tìm vết thất bại" — không đổi kết luận.

Nguyên văn Andy:
> *"thử duyệt 3 (giữ Qwen ở vai trò đã giới hạn, đo rồi quyết)"* (Tin #1623)

Quyết định:
1. Qwen **không** dùng tìm vết.
2. Qwen **chỉ gọi lớp / mô tả trên box RF** — và chỉ được dùng trong pipeline **khi đo thấy đạt**; đo bằng EXP-121 (local, 0 USD).
3. Chưa chọn 2B hay 4B — đo (chất lượng · VRAM 6 GB · giây / box · lỗi JSON) rồi chọn; không đạt → bỏ Qwen, cold start dùng RF + pixel + DINOv2 (người gán vài chục mẫu trước).
4. **README EXP-121 chưa duyệt** — QĐ này duyệt vai trò, không duyệt chạy (QĐ 109).
