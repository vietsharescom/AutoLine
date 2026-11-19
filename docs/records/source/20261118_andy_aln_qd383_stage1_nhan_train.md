# QĐ 383 — Stage 1 tiếp: bỏ chạy lại Stage 0 · nhãn Y143 xác nhận vào kho train · tách hiệu chỉnh / đánh giá · điều kiện train RF-DETR (Andy Tin #2398, 2026-11-18, phiên 63)

Bối cảnh: Tin #2395 "lập kế hoạch chạy thử nghiệm stage 0" trái Tin #2394 → Claude hỏi lại (loại C) + hỏi nhãn Y143 có được train (registry ghi CHẶN TRAIN).

Nguyên văn Andy (Tin #2398, dán):
> *"Andy quyết định: 1. Bỏ kế hoạch chạy lại Stage 0. Stage 0 trên 917 ảnh đã hoàn thành. 2. Tiếp tục Stage 1. Không mở thêm EXP độc lập. 3. Y143: Cho phép lưu nhãn được Andy xác nhận vào kho dữ liệu huấn luyện có truy xuất nguồn gốc. Không đưa nhãn máy chưa xác nhận vào ground truth. Giữ riêng dữ liệu hiệu chỉnh threshold và dữ liệu đánh giá độc lập. 4. Tiếp tục tự động hóa xử lý các lô Stage 1. 5. Thu thập video mới để bổ sung anomaly, không chỉ sử dụng ảnh GOOD. 6. Hiệu chỉnh threshold theo từng loại cáp dựa trên dữ liệu người xác nhận. 7. Chỉ thực hiện train RF-DETR khi dữ liệu đáp ứng điều kiện chất lượng và phân bố lớp. Không chỉ dựa vào con số 200 ảnh. 8. Không yêu cầu Andy thực hiện thử nghiệm độc lập nếu có thể đo trong vận hành.*
> *Trước tiên hãy hoàn thiện những việc đang dang dở. Không sửa kiến trúc hoặc tạo EXP mới. Báo cáo và đề xuất commit, chưa tự commit."*

## Quyết định → áp dụng
1–2. Tin #2395 bỏ; Stage 0 xong; Stage 1 tiếp, không EXP độc lập.
3. Registry `CA-LV-y143` bỏ "CHẶN TRAIN": nhãn **Andy xác nhận** → `runs/STAGE1/nhan_tich_luy/Y143.json` (provenance: sha tệp chấm · sha danh sách · sha chuẩn). Nhãn máy chưa xác nhận không vào đâu. **Vai trò theo video** (`lifecycle.yaml` `tach_du_lieu`, 20 % video → `danh_gia`, ổn định qua mọi lô): `danh_gia` không train, không chỉnh ngưỡng (`coco_danh_gia.json`) · `train_hieu_chinh` → `coco_train.json` + chỉnh ngưỡng.
4. Bước ⑤ tự động `scripts/stage1_xu_ly_lo.py`.
5. Video mới anomaly = **T45** (Andy / khách cung cấp) — ưu tiên; lô sau không chỉ ảnh GOOD khi có video.
6. `--tong --ap`: ngưỡng 3 vùng theo cáp, chỉ từ nhãn người xác nhận, bỏ ảnh `danh_gia`.
7. `lifecycle.yaml` `dieu_kien_train_rf` (ảnh đủ · box lỗi mỗi lớp · ảnh có lỗi · số video · tỉ lệ ? · lớp chiếm · có tập đánh giá) → `san_sang_train` trong `chi_so.json`.
8. Đo trong vận hành (AIMS §15.4b).
