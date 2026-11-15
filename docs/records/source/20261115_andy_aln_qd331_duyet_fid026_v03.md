# QĐ 331 — Duyệt ALN-FID-026 v0.3 (cổng VLM + phối hợp gọi tên) → code T28 (Andy Tin #1727, 2026-11-15, phiên 51)

Bối cảnh: TASK v0.2 §6b bước 1 = T28 FID-026 (code cổng VLM, 0 USD, chưa gọi GPT). Claude (Tin #1726) hỏi "ok FID-026 v0.3 + tách T28a skeleton / T28b integration".

Nguyên văn Andy:
> *"\"ok\" FID-026 v0.3 ·"* (Tin #1727)

Quyết định:
1. **ALN-FID-026 v0.3 APPROVED** → Claude code theo FID (§3, kiểm §4 T1–T7): `src/autoline/vlm_gateway.py` · `configs/vlm_gateway.yaml` · `tests/test_vlm_gateway.py`. 0 USD — **không gọi GPT** (chạy thử = README EXP riêng, QĐ 109; tiêu tiền hỏi Andy, QĐ 318).
2. **Không gồm** (Andy chưa trả lời — chỉ duyệt đúng điều được hỏi, CA-034): việc tách T28a / T28b như một thay đổi kế hoạch. Thứ tự code tự nhiên: phần không phụ thuộc FID-023 / FID-024 làm trước (schema · luật · ngân sách · adapter giả); nối Candidate Store / Feature Engine khi T03 / T04 có.
