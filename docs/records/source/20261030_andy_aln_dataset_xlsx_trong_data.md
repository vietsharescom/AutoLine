# Andy 2026-10-30 — một tệp Excel dataset trong `data/`, tự cập nhật khi dữ liệu biến động

Nguồn: chat phiên ALN 2026-10-30, Tin #159, lời Andy nguyên văn (giữ lỗi gõ):
- "tôi kiềm tra chéo. cho tôi 1 file dataset lưu tại D:\AutoLine\data và cập nhật dataset khi thay đổi. trong file linevue phiên trước có làm rồi. chỉ copy ra và kết nối vào quy định cập nhật dataset mỗi khi biến động"
- (gửi tiếp, chỉ tệp cần chép) "D:\AutoLine\docs\records\reports\ALN-RPT-003_20261029_DANH_MUC_DATASET_KE_HOACH_SU_DUNG\ALN-RPT-003_CHIA_DU_LIEU_THEO_MUC_DICH_v0.3.xlsx"

Cách hiểu của Claude (không phải lời Andy):
1. Tệp cần chép = bảng Excel chia dữ liệu theo mục đích của ALN-RPT-003 v0.3 (Tin #156). Bản trong `data/` = **`data/DATASET_TABLE.xlsx`** (ngoài git), đi cặp với `data/DATASET_TABLE.md`.
2. Cách làm của LVL (AIMS LVL §13.2: `LINEVUE_DATA_TABLE.xlsx` là bảng Excel duy nhất, tự sinh, check báo đỏ khi bảng cũ) được áp vào cơ chế D5 đã có: `python scripts/data_table.py` sinh **cả hai** bảng trong cùng lượt. `--check` (lệnh `start` 5c / `end` 4c) báo "bảng cũ" khi Excel lệch kho.
3. Số tệp / GB / trạng thái kho trong Excel đọc trực tiếp từ manifest, không ghi cứng.
