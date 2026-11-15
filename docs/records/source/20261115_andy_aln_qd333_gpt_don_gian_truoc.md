# QĐ 333 — GPT zero-shot đơn giản trước, hạ tầng sau: dừng T28b + hoãn FID-023; thêm T28c adapter GPT + prompt 2 chế độ; README EXP-134 (Stage 1) trước EXP-133 (Discovery) (Andy Tin #1730–#1732, 2026-11-15, phiên 51)

Bối cảnh: FID-026 v0.3 (Decision Policy, L1/L2/L3, phiếu DINOv2…) + FID-023 (Candidate Store) thiết kế theo kiến trúc đích; hiện 0 đặc tính VALIDATED → mọi nhánh luật đều ra REVIEW. Andy Tin #1730 (kèm ý tư vấn): *"VLM Gateway đơn giản là một hàm trung gian: có thể làm Zero-shot đơn giản hơn không? Mục tiêu A: GPT Discovery · Mục tiêu B: GPT vận hành Stage 1"* · *"Đừng xây hạ tầng phức tạp trước khi chứng minh thuật toán và quy trình mang lại lợi ích."* Tin #1731: *"…có nên tiếp tục cho xong hay chuyển sang thiết kế đơn giản mà không làm ảnh hưởng thiết kế đã làm"*.

Nguyên văn Andy:
> *"OK"* (Tin #1732 — đồng ý đề xuất Claude Tin #1731)

Quyết định:
1. **Giữ** T28a (`vlm_gateway.py`, 18 test) làm lõi — không sửa, không xoá.
2. **T28c (mới):** adapter OpenAI thật + ghép prompt 2 chế độ `goi_ten` (7 box nháp B, mục tiêu B) và `discovery` (mục tiêu A) — cắm vào `tao_adapter`; code 0 USD, chỉ tốn tiền khi chạy EXP đã duyệt.
3. **T28b (Decision Policy + L1/L2/L3 + DINOv2) tạm dừng** — chỉ làm khi EXP-134 / EXP-133 chứng minh GPT có giá trị. Code `quyet_dinh` giữ, ghi "chưa dùng".
4. **FID-023 giữ v0.1 DRAFT, hoãn duyệt / code.** Mục tiêu B dùng thẳng đầu ra nháp B; mục tiêu A ghi box Discovery ra JSON **dùng đúng tên trường FID-023** (`candidate_id` · `anh_sha256` · `nguon` · `nguon_sha` · `box` · `diem`) để Store nhập sau, không làm lại. FID-024 / 025 lùi theo T28b.
5. **Thứ tự:** README **EXP-134** (B — GPT gọi tên 7 box nháp B ở Stage 1, có ước USD) → Andy duyệt → code T28c → chạy; sau đó README **EXP-133** (A — Discovery).
