# QĐ 338 — EXP-134: không gọi GPT lại; dùng kết quả cũ đã có người chấm (RPT-030 · EXP-118) · đăng ký "kết quả cũ" vào DATASET_TABLE (Andy Tin #1760 / #1761, 2026-11-15, phiên 52)

Bối cảnh: EXP-134 (QĐ 335) đã chạy Bước 0 + lượt thử 0,072 USD, đề xuất tiếp "chạy hết" ≈ 2 USD. Kiểm lại (0 USD) theo câu hỏi Andy: RPT-030 đã có **702 box tên GPT zero-shot + Andy đánh dấu đủ 702** (= câu A0 của EXP-134) · EXP-118 có **345 box Andy xếp lớp** + cổng lớp macro-F1 0,68 (= câu A1 phần đặc tính). Nguyên nhân bỏ sót: DATASET_TABLE chỉ liệt kê bộ nhãn vẽ box, không có dòng "dự đoán máy đã có người chấm" → kiểm registry không thấy.

Nguyên văn Andy:
> *"kiềm tra lại đề xuất hệ thống vì sao cứ thử 2 usd vì sao muốn thử nghiệm., tôi nói kiềm tra lại dataset hiện có trong bảng gốc tại sao không dùng"* (Tin #1760)
> *"đồng ý"* (Tin #1761 — đồng ý (a) dừng phần gọi GPT EXP-134, nếu cần số A1 thì ghép bảng RPT-030 với số đo đặc tính 0 USD · (b) thêm RPT-030 vào registry / DATASET_TABLE)

Quyết định:
1. **EXP-134 dừng phần gọi GPT** (không "chạy hết", không lượt thử mới). Tiền đã tiêu: 0,072 USD (lượt thử). Câu A0 trả lời bằng RPT-030; số theo lớp đọc ở DATASET_TABLE sheet 11.
2. Nếu cần câu A1 (số đo đặc tính có giúp gọi tên) → ghép bảng RPT-030 với số đo đặc tính theo `feature_id` của Sổ đặc tính trên **cùng box**, 0 USD (README riêng khi làm — QĐ 109).
3. `configs/data_sources.yaml` thêm mục **`ket_qua_cu`** (dự đoán máy + người chấm từng box, kiểm sha) → `scripts/data_table.py` in mục "Kết quả cũ" + DATASET_TABLE **sheet 11_Ket_qua_cu** (bảng chéo người × máy). Dòng đầu: RPT-030. Kết quả có người chấm mới → thêm dòng cùng lượt.
4. Trước khi đề xuất thử nghiệm / tiêu tiền: tra sheet 9 (bộ nhãn) **và** sheet 11 (kết quả cũ).
