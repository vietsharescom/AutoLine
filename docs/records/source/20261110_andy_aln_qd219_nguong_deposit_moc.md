# Andy 2026-11-10 — QĐ 219: ghi ngưỡng phân biệt DEPOSIT ↔ MỐC / BỤI ĐEN (cảnh báo) vào tiêu chuẩn kỹ thuật

Nguồn: chat phiên AutoLine 33 (giờ Andy UTC−5, 10/11), hàng đợi phiên 33 #53–#56. Chuỗi trao đổi:
- Andy: *"Deposit: lưu ý trong hydro định nghĩa rõ và ngưỡng này làm được kể cả ở linevue. phần đang nghiên cứu nhiều vết đốm đen là bụi bẩn mốc,… chưa thống nhất tên gọi là deposit."*
- Andy: *"vậy khi nào là nhận biết deposit và khi nào là cảnh báo. ngưỡng phân biệt sự nhận biết rõ ràng giữa hai loại này"* → Claude đo (`deposit_vs_moc.py`): cỡ phân biệt (diện tích AUC 0,92), độ đậm không.
- Andy: *"theo hydro thì hình ảnh deposit khá lớn rộng và thậm chí có cao độ … deposit của hydro định nghĩa có cả vết cháy đen nhưng độ đen này do overheat chứ không phải mold hay bụi bẩn. phân biệt màu thế nào đo lại"* (+ ví dụ A8-003, A3-024) → Claude đo màu (`deposit_mau.py`): deposit đen trung tính tối sâu, mốc nhạt có màu; màu yếu hơn cỡ.
- Claude đề xuất quy tắc. Andy: **"vậy thì chọn ngưỡng phân biệt ghi vào tiêu chuẩn"**.

**Nội dung QĐ 219** (ghi vào `configs/tieu_chuan_ky_thuat.yaml` dòng **T2-S16**, trạng thái TẠM):
- Áp cho vết TỐI thấy rõ (tỉ lệ tương phản ≥ 0,30, QĐ 217 — dòng T2-S15):
  1. diện tích vết ≥ **0,014 sợi²** → **deposit**;
  2. vùng chồng lấn **0,01–0,03 sợi²**: ΔL* ≤ −35 và C* ≤ 6 → nghiêng deposit · C* ≥ 10 → nghiêng mốc / bụi · còn lại → người xem;
  3. < 0,01 sợi² hoặc rộng < 0,07 sợi → **cảnh báo mốc / bụi** (không lỗi, chưa có tên lớp — ALN-209).
- Mức deposit nặng / nhẹ vẫn theo độ dày / che vân H-05 (T2-S13).
- TẠM: chỉ gắn cờ, không tự xoá box (QĐ 173); không đổi nháp B0. Cần kiểm trên mẫu mới (2 nguồn hiện khác nhau, ngưỡng chọn trên chính mẫu).

Hồ sơ: [EXP-065 §8.12e](../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) · `runs/ALN-EXP-065/deposit_vs_moc.json` · `runs/ALN-EXP-065/deposit_mau.json`.
