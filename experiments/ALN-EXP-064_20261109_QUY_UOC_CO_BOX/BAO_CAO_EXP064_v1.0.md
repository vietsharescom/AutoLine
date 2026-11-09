# Báo cáo ALN-EXP-064 — Đ8: vì sao máy đặt đúng chỗ mà vẫn trượt IoU 0,3
Phiên bản báo cáo: v1.0 · Ngày: 2026-11-09 · Trạng thái EXP: **DONE — ĐẠT (chẩn đoán)** (QĐ 211 APPROVED) · Người viết: Claude · Người duyệt: Andy Phan
Hồ sơ đầy đủ: [README EXP-064](README.md) · `ket_qua.json` · CPU máy Andy, 0 USD, không GPT, dùng dự đoán đã lưu.

## 1. Tóm tắt một trang
- **So với mẫu nào:** đầu ra **B0** đang vận hành (`p23_hydro1`), cùng ảnh, cùng cách chấm như EXP-062 / 063. Thí nghiệm **chỉ đo**, không đổi cấu hình.
- **Phát hiện chính:** máy không vẽ box "nhỏ đều", mà **cắt một vết dài thành nhiều đoạn**. Trên Q4, **62 %** vết đúng chỗ mà trượt là do **vỡ mảnh** — trung bình **3,75 box máy cho một vết người vẽ**. Lý do thứ hai: box máy ngắn hơn ½ (29 %). Lỗi do người vẽ box quá to chỉ **1,5 %** → **thước không có vấn đề**.
- **Lợi ích nếu sửa được (mức trần):**

| | B0 hiện tại | Nếu gộp đúng các mảnh (trần) | Chênh |
|---|---|---|---|
| Pilot — thao tác / ảnh | 4,63 | 4,07 | **−0,57 (−12 %)** |
| Q4 — thao tác / ảnh | 4,19 | **2,83** | **−1,36 (−32 %)** |
| Q4 — P@0,3 | 0,159 | **0,318** | **gấp đôi** |
Cả hai đều vượt ngưỡng phân biệt thống kê (pilot 0,28 · Q4 0,18), khoảng tin cậy < 0 ở mọi seed.
- **Cách dễ — phóng to box đều — KHÔNG có lợi:** Q4 chỉ −0,07, R tâm giảm nhẹ → bỏ.
- **Đề xuất:** EXP tiếp theo **gộp mảnh không dùng đáp án** — nối các box máy thẳng hàng dọc một vết dài (khe lớn hơn luật gộp hiện tại 0,5 sợi). Cần README + Andy duyệt.

## 2. Vì sao làm
EXP-062 thấy trên Q4 máy bắt **đúng tâm 77 %** vết nhưng chỉ **39 %** khớp IoU 0,3; trung vị box người 58 × 292 px, box máy 27 × 137 px. EXP-063 (train lại) không đạt. Đ8 trong kế hoạch RPT-035 §5 hỏi: lệch cỡ do đâu, và sửa được thì lợi bao nhiêu?

## 3. Làm gì
- **Phần A — phân loại:** mỗi vết máy đặt đúng chỗ nhưng trượt IoU 0,3 được gán **một** lý do theo thứ tự khoá trước: L1 máy vỡ mảnh · L2 người gom vùng · L3 box máy ngắn < ½ · L4 box máy mảnh < ½ · L5 khác.
- **Phần B — trần lợi ích:** T0 = B0 · **T1** thay box máy bằng box người (dùng đáp án — chỉ là trần) · **T2** gộp các mảnh của một vết thành một box (dùng đáp án — trần) · **T3** phóng cạnh dài box máy × k (làm được thật; k chọn trên pilot, Q4 chấm một lần).
- Dữ liệu: pilot 23 ảnh / 76 vết (OOF, 2 seed) · Q4 30 ảnh / 55 vết (3 seed).

## 4. Kết quả
### 4.1 Vì sao máy đúng chỗ mà trượt
![lý do](figs/exp064_ly_do.png)
*Hình 1 — Đỏ = vỡ mảnh, cam = box ngắn; tím (lỗi người vẽ) rất nhỏ.*

| Lý do | Pilot (34 vết × seed) | Q4 (65) |
|---|---|---|
| **L1 máy vỡ mảnh** | **41 %** (2,6 box / vết) | **62 %** (3,75 box / vết, có vết 6–9 mảnh) |
| L2 người gom vùng | 6 % | 1,5 % |
| **L3 box máy ngắn** | **38 %** | **29 %** |
| L4 box máy mảnh | 6 % | 3 % |
| L5 khác | 9 % | 5 % |
Gần như toàn bộ là vết **long scratch**. Box máy tốt nhất trên mỗi vết chỉ dài **⅓ (Q4) – 0,4 (pilot)** vết người vẽ.

### 4.2 Trần lợi ích
![biến đổi](figs/exp064_bien_doi.png)
*Hình 2 — T1 / T2 dùng đáp án = mức trần; T3 làm được thật nhưng gần như không đổi.*

| Biến đổi | Pilot: thao tác · P@0,3 · R tâm | Q4 |
|---|---|---|
| T0 B0 | 4,63 · 0,328 · 0,737 | 4,19 · 0,159 · 0,770 |
| T1 trần đúng cỡ | 4,04 · 0,434 · 0,724 | 3,51 · 0,311 · 0,764 |
| **T2 trần gộp mảnh** | 4,07 · 0,392 · 0,704 | **2,83 · 0,318 · 0,733** |
| T3 phóng × 1,25 | 4,63 · 0,328 · 0,737 | 4,12 · 0,174 · 0,752 |

| Chênh thao tác so B0 (KTC 95 % theo video) | Pilot | Q4 |
|---|---|---|
| T1 | −0,61 [−1,00; −0,24] · −0,57 [−0,88; −0,26] | −0,70 · −0,67 · −0,67 (KTC đều < 0) |
| T2 | −0,52 [−1,00; −0,10] · −0,61 [−1,19; −0,10] | **−1,43 · −1,30 · −1,33** (KTC đều < 0) |
| T3 | −0,04 · +0,04 (KTC chứa 0) | −0,07 · 0,00 · −0,13 (KTC chứa 0) |
Thêm: ảnh **không có vết** vẫn nhận 2,3–2,6 box rác / ảnh ở B0.

## 5. Kết luận
**ĐẠT** (chẩn đoán). Lệch cỡ box là **đòn bẩy thật và lớn** — lớn nhất từ đầu đợt cải tiến (trần Q4 −32 % thao tác, P@0,3 gấp đôi) — nhưng phải sửa bằng **gộp mảnh**, không phải phóng box. Không đổi cấu hình vận hành.

## 6. Bài học
1. "Box máy nhỏ hơn" đúng hiện tượng, **sai cơ chế** — đo theo từng vết trước khi chọn cách sửa đã tránh được một EXP phóng box vô ích.
2. Luật gộp vết dài hiện tại (khe ≤ 0,5 sợi, QĐ 164) chỉ bắt được một phần mảnh → cần đo khe giữa các mảnh.
3. Số T1 / T2 là **trần** (dùng đáp án) — bước gộp làm được thật sẽ thấp hơn; phải đo.

## 7. Đặt vào cả chặng (thao tác / ảnh, thấp = tốt)
| Mốc | Pilot | Q4 | Bớt so điểm xuất phát |
|---|---|---|---|
| ① Điểm xuất phát | 6,93 | 5,91 | — |
| ③ B0 (vận hành) | 4,63 | 4,19 | −33 % · −29 % |
| ④ S3 (tốt nhất đã có) | 4,46 | 3,99 | −36 % · −32 % |
| *Trần nếu gộp đúng mảnh trên B0 (chưa làm được)* | *4,07* | *2,83* | *−41 % · −52 %* |

## 8. Việc tiếp + Andy quyết
| # | Việc | Ai | Trạng thái |
|---|---|---|---|
| 1 | README EXP gộp mảnh không đáp án (khe giữa mảnh, ngưỡng chọn trên pilot, theo dõi gộp nhầm) | Claude viết → Andy duyệt | chờ Andy nói "viết" |
| 2 | QĐ luật kết luận A / B / C / D (QĐ 209: điều kiện mở lại rule mới) | Andy | chờ |
| 3 | Chốt `p23_hydro1_s0` + B0 làm mốc đo | Andy | chờ |

## 9. Giới hạn
- Pilot 23 ảnh / Q4 30 ảnh, ~15 video; Q4 đã xem nhiều lần → chẩn đoán.
- Box trục thẳng (không xoay).
- Gold E3 không chấm (QĐ 154 / 192); nhãn LineVue v1.5 LVL không dùng (QĐ 92).
