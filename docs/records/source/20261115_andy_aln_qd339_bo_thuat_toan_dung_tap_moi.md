# QĐ 339 — Bỏ "thuật toán" hướng Claude dựng tập / chạy thử nghiệm mới thay vì tra kết quả GPT + nhãn Andy đã có (Andy Tin #1762, 2026-11-15, phiên 52)

Bối cảnh: QĐ 338 — EXP-134 dựng 53 ảnh nháp B, định gọi GPT ≈ 2 USD trong khi RPT-030 đã có 702 box tên GPT + Andy chấm. Andy yêu cầu tìm và bỏ cơ chế dẫn tới việc đó.

Nguyên văn Andy:
> *"#1760.2 — Vì sao hệ thống cứ đề xuất thử 2 USD — Claude dựng tập mới thay vì tra kết quả GPT và nhãn Andy đã có.. xem lại thuật toán có hướng claude làm điều này hãy bỏ thuật toán đó."* (Tin #1762)

Cơ chế tìm thấy (Claude rà 15/11):
1. **TASK v0.2 + QĐ 333 / 334 (đề xuất của Claude, Andy "OK")**: mở khoá việc sau bằng **EXP mới tốn USD** — T03 FID-023 / T28b "hoãn / dừng tới khi EXP-134 / 133 đạt"; T31 / T32 cột "duyệt README + USD"; §6b bước 1b "README EXP-134 → chạy → EXP-133". Không bước nào bảo tra RPT-026 (1.509 box GPT zero-shot LineVue = Discovery D0 có sẵn) / RPT-030 / EXP-118.
2. **AIMS §13.1 E4 + E10(e)**: "chạy lại / đổi số / chấm lại → mã EXP mới" — phân tích lại tệp đã lưu cũng bị coi như EXP mới (README + duyệt + chạy) → dùng dữ liệu cũ tốn thủ tục hơn dựng EXP mới.
3. **Không có luật / máy bắt "tra kết quả cũ trước"**: CLAUDE.md có một câu, DATASET_TABLE không có dòng "dự đoán máy đã có người chấm" (đã thêm sheet 11, QĐ 338); README EXP không có mục bắt buộc ghi đã tra gì.

Quyết định (bỏ / thay):
1. **AIMS E0 (mới):** tra DATASET_TABLE sheet 9 + 11 + RPT / EXP cùng câu hỏi trước khi đề xuất EXP / tiêu tiền; dữ liệu cũ trả lời được → dùng, không dựng tập mới. README EXP ≥ 136 phải có mục **"Kết quả cũ đã tra"** — `check_docs.hai_bang_thieu` cảnh báo mỗi tin + test.
2. **AIMS E4 / E10(e) sửa:** phân tích lại tệp kết quả đã lưu (không model / API mới, không nhãn mới, 0 USD) **không phải chạy lại** → báo cáo RPT, không EXP mới, không cần README APPROVED. Chạy model / API mới vẫn cần README Andy duyệt (QĐ 109 giữ).
3. **TASK v0.2:** bỏ điều kiện "chờ EXP-134 / 133 đạt" ở T03 / T28b → mở bằng kết quả cũ + phân tích lại 0 USD; T31 EXP-133 tra RPT-026 trước, USD chỉ cho phần dữ liệu cũ không trả lời; T32 EXP-134 dừng gọi GPT (QĐ 338). QĐ 333 mục 3 / 5 và QĐ 334 mục 4 phần "chỉ làm khi EXP-134 / EXP-133 chứng minh" **hết hiệu lực**, phần còn lại giữ.
