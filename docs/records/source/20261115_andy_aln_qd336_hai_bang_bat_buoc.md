# QĐ 336 — HAI BẢNG BẮT BUỘC trong hệ thống: Sổ đặc tính REF-018 V3 + DATASET_TABLE — CLAUDE.md phải có, luôn cập nhật (Andy Tin #1748, 2026-11-15, phiên 51)

Bối cảnh: CA-052 (EXP-134 đọc nhãn cũ, không qua DATASET_TABLE) · Andy Tin #1746 / #1747: EXP-134 link tới đặc tính nào, có cập nhật thường xuyên không; *"sổ đặc tính kỹ thuật này chưa được nhắc tới …ALN-REF-018_V3_SO_DAC_TINH.xlsx"*. Claude tra: sổ đặc tính chỉ nhắc ở RPT-046 / V2 README / QĐ 292, không ở CLAUDE.md · AIMS · TASK · FID-026 · EXP-134 · start / end; Excel cũ hơn `annotation_spec.yaml`.

Nguyên văn Andy:
> *"yêu cầu phải đưa vào hệ thống luôn nhớ và cập nhật bảng "D:\AutoLine\docs\records\references\ALN-REF-018\ALN-REF-018_V3_SO_DAC_TINH.xlsx" và "D:\AutoLine\data\DATASET_TABLE.xlsx" bắt buộc claude.md phải có"* (Tin #1748)

Quyết định (BẮT BUỘC — thuộc nhóm "luôn giữ"):
1. **Hai bảng = một nguồn:** DỮ LIỆU = `data/DATASET_TABLE.xlsx` ← `configs/data_sources.yaml` · ĐẶC TẢ = `docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx` ← `configs/ref018_v3/*.yaml`.
2. **Đọc:** mọi FID / EXP lấy dữ liệu qua registry (kiểm sha, AIMS §13.2 D6) và đặc tính theo `feature_id` / họ công thức của sổ (sheet C / E), định nghĩa lớp sheet A.
3. **Ghi — cùng lượt:** đổi dữ liệu / vai trò → `python scripts/data_table.py`; đổi / thêm số đo đặc tính, trạng thái, định nghĩa → sửa YAML + `python scripts/ref018_v3.py --excel`.
4. **Máy nhắc:** CLAUDE.md mục đầu · dòng nhắc mỗi tin (AIMS §8.1) · `start` 5c / `end` 4c chạy `data_table.py --check` + `ref018_v3.py --check` (bảng cũ → ALERT).
