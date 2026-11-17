# QĐ 369 — Spec v0.2 TẠM: đưa ngưỡng chấp nhận đã có vào quy chuẩn + tiếp tục đường găng (Andy Tin #2102, 2026-11-17, phiên 58)

Bối cảnh: G5 (TASK v0.2 §6b0) — Claude đề xuất chờ EXP-140 v0.5 (917 ảnh, đang chạy) rồi mới viết spec v0.2 có số; Andy chọn mốc theo lớp Tin #2087–#2099.

Nguyên văn Andy:
> *"claude lại quần vào trong detect defect này. phần máy đang chạy detect cứ để chạy lấy kết quả chính xác sau này. bây giờ, lấy những thông số ngưỡng đã có tạm cho vào task và găng tiếp tục công việc"* (Tin #2102)

## Quyết định
1. **Spec v0.2 TẠM** = `configs/ref018_v3/annotation_spec.yaml` v0.8 mục `chung.spec_v0_2_qd369`: 3 bước (là lỗi? → lớp gì? → box tới đâu) với ngưỡng tạm từ mốc Andy (EXP-140 §2c, số v0.4) + bất đồng lô 1 (EXP-113 §6C):
   - SCRATCH chấp nhận khi rộng p90 < 0,33 sợi · ABRASION rộng p90 ≤ 0,43 sợi và tổng ≤ ~4 sợi² · DEPOSIT theo cỡ (diện tích ≤ ~0,4 sợi²), độ tối chỉ nhận lớp.
   - Ánh sáng nhận lớp, cỡ quyết mức; gọi lớp theo từng vết; box ôm trọn một vết liên tục.
2. G5 coi là xong ở mức TẠM → đi tiếp G7 (Gold `_14`). EXP-140 v0.5 chạy nền; khi xong chỉ **thay số**, không mở lại tranh luận.
3. Claude không mở thêm phân tích defect ngoài đường găng khi Andy chưa yêu cầu (bài học Tin #2102).
