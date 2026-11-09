# Báo cáo ALN-EXP-062 — RESET: đo lại nền để tìm lỗi gốc
Phiên bản báo cáo: v1.1 · Ngày: 2026-11-09 · Trạng thái EXP: **DONE — ĐẠT** (QĐ 210 APPROVED) · Người viết: Claude · Người duyệt: Andy Phan
Hồ sơ đầy đủ: [README EXP-062](README.md) · số liệu `ket_qua.json` · 0 USD, không GPT, GPU máy Andy chỉ để suy luận lại.

## 1. Tóm tắt một trang
- **Đây là thí nghiệm chẩn đoán, không phải cải tiến.** "ĐẠT" nghĩa là trả lời được cả 4 câu hỏi đặt trước bằng số đo — **không** làm giảm thao tác. Cấu hình vận hành giữ nguyên (`p23_hydro1_s0` + B0).
- **Câu trả lời chính:** RF **thấy** vết (ở ngưỡng 0,10 bắt tâm 84 % vết pilot · 95 % Q4) nhưng **chấm điểm kém** — vết thật lẫn trong rác. Muốn giữ recall đó người phải xoá 8,7 / 13,3 box mỗi ảnh. Các rule hậu xử lý (gate, IoMin, top-7, GPT ∪ RF) **không chặn** detector: bỏ hết rule đi cũng không được đánh đổi tốt hơn B0.
- **Phần mất còn lại ở B0:** ~22–24 % vết **mất hẳn** (chủ yếu do top-7 và gate theo ảnh) + nhiều vết **đúng chỗ nhưng sai cỡ box** — máy vẽ box ngắn khoảng ½ box người trên Q4, nên trượt IoU 0,3 dù đặt đúng.
- **Cỡ mẫu:** với ~15 video, chênh nhỏ hơn **0,28 thao tác / ảnh (pilot) · 0,18 (Q4)** không phân biệt được với may rủi → các tinh chỉnh rule nhỏ kiểu S3 (−0,1 … −0,3) **không chứng minh được**.
- **Hệ quả cho kế hoạch:** thử Đ2 (EXP-063, train lại trên nhãn QĐ 138) → **KHÔNG ĐẠT**; việc kế là **Đ8 — cỡ box** (EXP-064, README chờ Andy duyệt).

## 2. Vì sao làm
Sau nhiều thử nghiệm hậu xử lý liên tiếp "chưa đủ" (EXP-054 … 061), QĐ 209 tạm dừng thêm rule mới và yêu cầu **đo lại nền**: lỗi nằm ở detector, ở rule, hay ở cách chấm? EXP-062 được GPT thẩm định chéo trước khi chạy và Andy duyệt (QĐ 210).

## 3. Làm gì
| Cấu hình | Nội dung |
|---|---|
| **C0a** | RF thô, **không NMS** (suy luận lại trên GPU) |
| **C0b** | RF thô + NMS 0,5 giữa các ô cắt (bản đã lưu), quét ngưỡng 0,01 … 0,50 |
| C1 | RF + rule, **không GPT** |
| **C2 = B0** | cấu hình đang vận hành (GPT ∪ RF + gate + IoMin + top-7 + lọc dải cáp + gộp vết dài) |
| C3 = S3 | ứng viên (RF ≥ 0,10 + U2 giữ RF) |
Dữ liệu: pilot 23 ảnh / 76 vết (OOF, 2 seed) · Q4 30 ảnh / 55 vết (3 seed, chỉ chẩn đoán). Chỉ số: **thao tác người / ảnh** (xoá box sai + vẽ thêm vết thiếu), P / R ở IoU 0,3, **R tâm** (box máy chứa tâm vết).

## 4. Bốn câu hỏi và câu trả lời
### Câu 1 — RF trước rule có tốt hơn B0 ở cùng mức thao tác không? → **Không.**
![đường cong](figs/exp062_duong_cong.png)
*Hình 1 — Đường xanh = RF thô theo ngưỡng; sao đỏ = B0. Pilot: B0 nằm **trên** đường (GPT bù recall). Q4: B0 nằm **trên đường** — rule không lợi không hại.*

| Cấu hình | Pilot: thao tác · P@0,3 · R@0,3 · R tâm | Q4 |
|---|---|---|
| RF thô ngưỡng 0,10 | 8,74 · 0,22 · 0,72 · **0,84** | 13,30 · 0,10 · 0,80 · **0,95** |
| RF thô ngưỡng 0,20 | 3,80 · 0,39 · 0,47 · 0,60 | 4,39 · 0,20 · 0,55 · 0,81 |
| C1 không GPT | 3,80 · 0,39 · 0,49 · 0,62 | 3,10 · 0,22 · 0,38 · 0,67 |
| **B0 (vận hành)** | **4,63 · 0,33 · 0,55 · 0,74** | **4,19 · 0,16 · 0,39 · 0,77** |
| S3 (ứng viên) | 4,46 · 0,34 · 0,54 · 0,73 | 3,99 · 0,17 · 0,39 · 0,77 |
| *vẽ tay (= số vết / ảnh)* | *3,30* | *1,83* |

**Kiểm C0a (bổ sung v1.1):** bỏ cả NMS giữa ô thì ở cùng ngưỡng R tâm gần như không đổi (chênh ≤ 0,007) nhưng số box gấp ~3 → NMS 0,5 chỉ bỏ box trùng do ô chồng, **không làm mất vết**. Áp lại NMS lên C0a khớp bản đã lưu ở mọi ảnh (tái lập đạt).
![C0a](figs/exp062_c0a_c0b.png)
*Hình 2 — Tím (không NMS) nằm hẳn bên phải xanh (có NMS) ở cùng R tâm.*

### Câu 2 — Vết bị mất / lệch ở bước nào?
![sổ thay đổi](figs/exp062_so_thay_doi.png)
*Hình 3 — Xanh = khớp IoU 0,3 · vàng = đúng chỗ nhưng lệch hình · đỏ = mất hẳn.*

| Bước | Pilot (76 vết): khớp · lệch hình · **mất hẳn** | Q4 (55 vết) |
|---|---|---|
| thô | 73 · 3 · 0 | 54 · 1 · 0 |
| gate theo ảnh | 68 · 6 · 2 | 46 · 4 · **6** |
| IoMin | 54 · **18** · 4 | 30 · **19** · 6 |
| top-7 | 48 · 16 · **12** | 27 · 18 · **10** |
| GPT ∪ RF | 39 · **23** · 14 | 19 · **24** · 12 |
| gộp vết dài | 42 · 17 · **18** | 21 · 22 · 12 |
- **Mất hẳn:** top-7 (pilot +8) và gate theo ảnh (Q4 +6). Cuối B0: pilot 18 / 76 (24 %) · Q4 12 / 55 (22 %).
- **Lệch hình:** sinh ở IoMin và khi box GPT thay box RF. Nguyên nhân chính là **cỡ box**:

![cỡ box](figs/exp062_co_box.png)
*Hình 4 — Trung vị cỡ box: người Q4 58 × 292 px, máy 27 × 137 px. Máy đặt đúng tâm nhưng box ngắn ~½ → IoU < 0,3.*

### Câu 3 — Đổi checkpoint có khác không? → **Không đáng kể.**
4 checkpoint (`p23`, p33, p33ak, p23ak) cho đường RF thô **gần trùng** trên Q4 → các lần train lại trước (EXP-049 … 051) không đổi năng lực detector. EXP-063 (train lại trên nhãn QĐ 138) xác nhận thêm: điểm vết thật tăng nhưng rác cũng tăng — **KHÔNG ĐẠT**.

### Câu 4 — Cỡ mẫu hiện có phân biệt được chênh bao nhiêu?
| Số video | 5 | 10 | **15 (hiện có)** | 20 | 30 |
|---|---|---|---|---|---|
| Pilot (thao tác / ảnh) | 0,46 | 0,34 | **0,28** | 0,26 | 0,22 |
| Q4 | 0,24 | 0,22 | **0,18** | 0,16 | 0,14 |
S3 so B0: pilot −0,22 [−0,52; 0,06] · −0,13 [−0,41; 0,09] · Q4 cận trên 0,00 → **dưới ngưỡng phân biệt**. Bỏ GPT (C1) giảm 0,65–1,20 (vượt ngưỡng) nhưng mất R tâm 0,10–0,12.

## 5. Phát hiện kèm
- **Bước ③ của RPT-035 (top-7 + lọc dải cáp) đo lại cùng code:** gần như toàn bộ lợi là **top-7** (pilot −1,05 · Q4 −0,61 thao tác / ảnh); lọc dải cáp chỉ thêm −0,04 / −0,10.
- **Vùng dày đặc (≥ 3 vết cùng lớp sát nhau):** đáng kể ở Q4 — chấm theo vùng kiểu COCO iscrowd làm P@0,3 0,157 → 0,174 và bớt 0,44 lần xoá / ảnh; nhỏ ở pilot.
- **Video chưa dùng:** chỉ còn `inspection_09` (194 ảnh, chưa có box GT) và `inspection_14` (226 ảnh, chưa GT) — tập xác nhận độc lập sau này phải lấy từ đây.

## 6. Bài học
1. Giả thuyết "rule hậu xử lý chặn detector" **chỉ đúng một phần** — nút thắt là **điểm tin cậy RF** và **cỡ box máy**.
2. Tinh chỉnh rule nhỏ trên ~15 video **không chứng minh được** → cần luật kết luận A / B / C / D (đề xuất §2.6 README, chờ QĐ) và ưu tiên đòn bẩy lớn.
3. Kiểm kê dữ liệu phải dùng đúng hàm khoá video (lần đầu so chuỗi sai — đã sửa).

## 7. Việc tiếp + Andy quyết
| # | Việc | Ai | Trạng thái |
|---|---|---|---|
| 1 | **Đ8 — EXP-064** đo vì sao máy đúng chỗ mà trượt IoU + trần lợi ích khi khớp cỡ box (CPU, vài phút) | Claude | README v0.1 DRAFT — **chờ Andy duyệt** |
| 2 | QĐ luật kết luận A / B / C / D (điều kiện để mở lại rule mới — QĐ 209) | Andy | chờ |
| 3 | Chốt checkpoint `p23_hydro1_s0` + B0 làm mốc đo; S3 có dùng tạm không | Andy | chờ (RPT-035 §6) |
| 4 | Cập nhật RPT-035 theo số V0 của EXP-062 / 063 | Claude | làm cùng báo cáo sau |

## 8. Giới hạn
- Q4 đã xem nhiều lần → chỉ chẩn đoán; pilot là tập chính (OOF).
- Gold E3 **không chấm** (giữ nghiệm thu cuối — QĐ 154 / 192); nhãn LineVue v1.5 LVL không dùng (QĐ 92).
- MDE là ước lượng sơ bộ từ phân bố chênh trên ~15 video cũ.
