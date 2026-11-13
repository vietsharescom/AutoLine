# Báo cáo thử nghiệm ALN-EXP-108 — Lớp xếp hạng lại box RF: có đưa box đúng vết vào 7 box giữ không?
ID: ALN-EXP-108 | Version: v1.0 báo cáo | Date: 2026-11-13 | QĐ 271 | Người viết: Claude · Người đọc: Andy · Word: [ALN-EXP-108_BAO_CAO_THU_NGHIEM_v1.0.docx](ALN-EXP-108_BAO_CAO_THU_NGHIEM_v1.0.docx)
Dữ liệu: pilot T11 **23 ảnh / 76 vết / 15 video** (RF out-of-fold 2 seed) — học + chọn · Q4 **30 ảnh / 55 vết** (3 seed) — chỉ chẩn đoán · nháp gốc = **Hạng 1** (B3 chỉ RF, QĐ 268) · thước IoU 0,3 (QĐ 161) · không E3 · CPU, 0 USD · số = trung bình seed (V2). README: [README.md](README.md).

## 1. Kết luận
**KHÔNG ĐẠT.** Xếp hạng lại box bằng điểm pixel / logistic / gradient boosting **không** lấy lại được vết mà giữ nguyên công người. Thử chọn bỏ-1-video: **15 / 15 lượt chọn lại chính Hạng 1**. Giữ nguyên `stage1_nhap.yaml`.

## 2. Vì sao thử
EXP-102 / EXP-104: RF thô phủ 95–97 % vết, nhưng nháp chỉ còn R 0,42 vì **top-7** giữ 7 box điểm RF cao nhất — 7 box đó có 61–77 % không trúng vết, box đúng vết đứng hạng trung vị 23–34. Nới top-7 thì rác + gộp dài nối chuỗi. → Thử **đổi thứ tự**, giữ nguyên **7 box**.

![trước](../ALN-EXP-102_20261113_TRUY_VET_MAT_VET_B3/figs/mau_vet_mat.png)
*Cách đọc: trắng = người vẽ · xanh = box cuối Hạng 1 · đỏ nét đứt = box RF đúng vết bị loại vì điểm thấp (0,01–0,11). Lớp xếp hạng cần đưa các box đỏ lên.*

## 3. Cách làm (tóm tắt)
| Mã | Điểm dùng để xếp | Học? |
|---|---|---|
| X0 | điểm RF (Hạng 1) | không |
| X1 | điểm pixel P1 (tương phản vết lớn nhất trong box, EXP-066) | không |
| X2 | logistic trên 7 đặc trưng (RF · P1 · \|z\| · số vết pixel · dài / rộng theo sợi · tỉ lệ cạnh) | có, bỏ-1-video |
| X3 | gradient boosting cùng 7 đặc trưng | có, bỏ-1-video |
Mỗi bộ × gate {0,3 theo RF, không gate} · giữ 7 box · NMS IoU + dải cáp + gộp dài như Hạng 1. ĐẠT = R +0,05 và thao tác / ảnh ≤ +0,1 (pilot ngoài mẫu), Q4 cùng hướng.

## 4. Kết quả
![kết quả](figs/ket_qua.png)
*Cách đọc: trái / giữa — mỗi chấm 1 cấu hình giữ 7 box (tròn = gate 0,3, tam giác = không gate); ĐẠT phải ở góc trên-trái 2 vạch xám — trống. Phải — AUC trúng / rác (xám) của X1–X3 cao hơn RF, nhưng box top-7 của X1 dài gấp ~2,4 lần (cột đỏ).*

**IoU 0,3, giữ 7 box, gate 0,3:**
| Bộ xếp hạng | AUC trúng / rác (pilot · Q4) | Precision | **Recall** | F1 | Box / ảnh | **Thao tác / ảnh** |
|---|---|---|---|---|---|---|
| **X0 RF = Hạng 1** | 0,63 · 0,71 | 0,438 | **0,421** | 0,430 | 3,28 | **3,39** |
| X1 pixel P1 | 0,71 · 0,70 | 0,317 | 0,086 | 0,135 | 0,89 | 3,50 |
| X2 logistic | 0,70 · 0,73 | **0,519** | 0,368 | 0,431 | 2,48 | **3,02** |
| X3 gradient boosting | 0,68 · 0,73 | 0,333 | 0,178 | 0,232 | 1,76 | 3,65 |
| *Q4 — X0 / X2* | | 0,271 / 0,289 | 0,376 / 0,327 | 0,315 / 0,307 | 2,57 / 2,09 | 2,59 / 2,32 |
Pilot ngoài mẫu (bỏ-1-video): cấu hình chọn = Hạng 1 ở 15 / 15 lượt → R 0,421 · thao tác 3,39 (không đổi).

## 5. Phân tích — vì sao AUC cao hơn mà Recall không lên
1. **AUC đo cả bảng, top-7 chỉ xét đầu bảng:** X1–X3 tách tốt hơn RF ở **vùng điểm thấp**; trong **7 box đầu** tỉ lệ trúng chỉ 0,45–0,49 — ngang RF (0,49).
2. **Pixel P1 thiên box to:** box to chứa nhiều vết pixel nên dễ có tương phản cao → 7 box đầu dài trung vị **4,6 sợi** (RF 1,9) → gộp dài nối thành box khổng lồ → R 0,09.
3. **Nhãn học lỏng hơn thước chấm:** học "trúng" = tâm box trong vết **hoặc** IoU ≥ 0,3; chấm = ghép 1–1 IoU ≥ 0,3 → box trúng tâm nhưng không ôm sát được đưa lên.
4. **X2 bớt rác thật** (P 0,44 → 0,52, thao tác 3,39 → 3,02) nhưng **mất 0,05 R** — đổi vết lấy ít rác, không phải mục tiêu.
5. Lỗi code lượt 1 (ID box trùng giữa ảnh) đã phát hiện, loại lượt đó, chạy lại; số trên là lượt đúng.

## 6. Việc tiếp (đã duyệt — QĐ 272 / 273)
**EXP-106** = cả chuỗi RF → đặc trưng → **số đo BANG_CHINH** → **DINOv2-kNN** → xếp hạng, sửa 3 lỗi trên: nhãn = IoU ≥ 0,3 · đặc trưng pixel theo mật độ (không thiên cỡ) · chỉ số chính **precision@7**. Đang chạy.

## 7. Giới hạn
Pilot nhỏ (76 vết / 15 video) · đáp án thiếu vết (≈ 22 % "rác" có thể là vết chưa vẽ) · Q4 đã xem nhiều lần (chỉ chẩn đoán) · số chính thức chỉ có sau nghiệm thu E3 (W4).
