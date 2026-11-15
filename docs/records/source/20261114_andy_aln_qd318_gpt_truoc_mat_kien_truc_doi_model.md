# QĐ 318 — VLM trước mắt = GPT; Qwen / model miễn phí nghiên cứu sau; kiến trúc phải thay được model (Andy Tin #1640, 2026-11-14, phiên 49)

Bối cảnh: Andy hỏi (Tin #1639) đặc tính kỹ thuật pixel của vết có giúp GPT tìm và gọi tên tốt hơn không, ví dụ nhận ra vết xước cắt ngang / chạy chéo so với sợi. Claude phản biện sơ đồ `mermaid-diagram 4.png`: đặc tính vết chỉ đo sau Candidate Store, không đưa cho bộ gọi tên. Claude đề xuất cho VLM nhận overlay + thẻ đặc tính, thử 3 nhánh (chỉ ảnh / + overlay / + overlay + số), rồi hỏi chạy bằng Qwen local hay GPT. Căn cứ: E1 GPT tìm trên LineVue R 0,10–0,26 (EXP-019) · Hydro 140 / 140 scratch lệch sợi > 10° (REF-018 V3 §4 mục 9).

Nguyên văn Andy:
> *"qwen rất muốn nhưng hiện nay rất yếu. trước mắt gpt và thiết kế autoline. sau này nghiên cứu free ví dụ qwen hay model khác. do vậy kiến trúc phải lưu ý"* (Tin #1640)

Quyết định:
1. **Trước mắt, VLM của AutoLine = GPT** (API trả tiền). QĐ 201 ("không tốn tiền, không gọi GPT") không còn áp cho phần VLM. Mỗi lượt chạy vẫn ghi chi phí ước tính trong README EXP; tiêu tiền vẫn hỏi Andy (CLAUDE.md).
2. **Qwen / model miễn phí = hướng nghiên cứu sau**, không phải đường chính hiện tại. Vai trò Qwen theo QĐ 317 giữ nguyên khi được đo.
3. **Kiến trúc phải thay được model:** GPT không được gắn chết vào pipeline. Sau này Qwen hay model khác phải thay vào được và so trên cùng thước.

Claude cụ thể hoá mục 3 (đề xuất, sẽ đưa vào FID / README cho Andy duyệt, chưa là QĐ):
- Một cổng VLM chung (adapter). Mọi model nhận **cùng gói đầu vào**: crop + overlay (hướng sợi, vùng đánh số) + thẻ đặc tính + class card có phiên bản.
- Mọi model trả **cùng JSON**: lớp · độ tin · lý do · đặc tính đã dựa vào.
- Log model / phiên bản / prompt / chi phí / giây mỗi box.
- Bộ thước benchmark cố định, để model miễn phí thay vào là so được ngay.
- Hiện trạng: lời gọi GPT nằm thẳng trong `scripts/t11_m1.py` (`from openai import OpenAI`), chưa có cổng chung.
