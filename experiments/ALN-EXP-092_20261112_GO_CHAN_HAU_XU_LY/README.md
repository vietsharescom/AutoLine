# ALN-EXP-092 — Gỡ chặn hậu xử lý nháp B0: NMS / U2 IoU · bỏ gate cả ảnh · bỏ top-7 · bỏ gộp vết dài
ID: ALN-EXP-092 | Version: v0.1 | Status: DONE — chạy theo QĐ 250 (Andy "cập nhật vào báo cáo phân tích và cập nhật rule, chạy thử nghiệm lại ngay") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 250) / 161 / 201 · [EXP-046](../ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) §4.1–4.2 · [EXP-082](../ALN-EXP-082_20261112_LUAT_GOP_GPT_RF/README.md) · [ALN-RPT-038 §9](../../docs/records/reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) · ALN-266 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Luật: [luat_hau_xu_ly.yaml](luat_hau_xu_ly.yaml) (ghi trước khi chạy) | Code: [go_chan.py](go_chan.py) | Kết quả: [ket_qua.json](ket_qua.json)
Loại: hậu xử lý offline trên dự đoán đã lưu | Train? KHÔNG · GPT gọi mới? KHÔNG · E3? KHÔNG · 0 USD · KHÔNG sửa `stage1_nhap.yaml`
⚠️ Chạy trước, README sau (QĐ 250).

## 1. Mục đích
Andy: GPT + RF nhiều box thì phải giảm FN — vì sao kết quả không tốt, có chặn ở đâu? EXP-046A cho thấy hậu xử lý B0 làm mất 43 % (pilot) – 60 % (Q4) số vết RF đã thấy. Thử gỡ từng chặn, đo FN giảm bao nhiêu và FP tăng bao nhiêu.

## 2. Biến thể ([luat_hau_xu_ly.yaml](luat_hau_xu_ly.yaml))
| Mã | GPT | NMS / U2 | Gate cả ảnh 0,3 | Top-7 | Gộp vết dài |
|---|---|---|---|---|---|
| a B0 | có | IoMin | có | có | có |
| b chỉ RF | không | IoMin | có | có | có |
| c B3 | có | **IoU** | có | có | có |
| d | có | IoU | có | có | **tắt** |
| e gỡ 3 chặn | có | IoU | **bỏ** | có | tắt |
| f gỡ 4 chặn | có | IoU | bỏ | **bỏ** | tắt |
| g = e chỉ RF | không | IoU | bỏ | có | tắt |
| h = c chỉ RF | không | IoU | có | có | có |

## 3. Dữ liệu
pilot T11 23 ảnh / 76 vết (RF OOF 2 seed) · Q4 30 ảnh / 55 vết (RF 3 seed) · GPT v2.3 lượt 0. Số = trung bình seed.

## 4. Kết quả (V0 — [ket_qua.json](ket_qua.json))
![so sánh](figs/so_sanh.png)

**IoU 0,3:**
| Bộ | Biến thể | Box / ảnh | TP | FP | FN | P | R | F1 | R tâm | Thao tác / ảnh |
|---|---|---|---|---|---|---|---|---|---|---|
| pilot | a B0 | 5,7 | 41,5 | 85,5 | 34,5 | 0,33 | 0,55 | 0,41 | 0,77 | 4,63 |
| pilot | b chỉ RF | 4,3 | 37,0 | 58,5 | 39,0 | 0,39 | 0,49 | 0,43 | 0,65 | 3,80 |
| pilot | **c B3** | 4,7 | 39,5 | 65,5 | 36,5 | 0,38 | 0,52 | **0,44** | 0,66 | 4,04 |
| pilot | d | 8,0 | 47,5 | 133,0 | 28,5 | 0,26 | 0,63 | 0,37 | 0,80 | 6,52 |
| pilot | e gỡ 3 chặn | 9,8 | 49,0 | 172,5 | 27,0 | 0,22 | **0,65** | 0,33 | 0,82 | 8,15 |
| pilot | f gỡ 4 chặn | 97,7 | 73,0 | 2097,5 | **3,0** | 0,03 | **0,96** | 0,07 | 1,00 | 91,2 |
| pilot | g | 6,8 | 40,0 | 113,5 | 36,0 | 0,26 | 0,53 | 0,35 | 0,68 | 6,04 |
| pilot | **h B3 chỉ RF** | 3,3 | 32,0 | **41,0** | 44,0 | **0,44** | 0,42 | 0,43 | 0,51 | **3,39** |
| Q4 | a B0 | 4,5 | 21,3 | 112,7 | 33,7 | 0,16 | 0,39 | 0,23 | 0,78 | 4,19 |
| Q4 | b chỉ RF | 3,2 | 21,0 | 74,7 | 34,0 | 0,22 | 0,38 | 0,28 | 0,68 | 3,10 |
| Q4 | c B3 | 3,7 | 24,7 | 83,0 | 30,3 | 0,23 | 0,45 | 0,30 | 0,70 | 3,34 |
| Q4 | d | 6,5 | 28,0 | 163,3 | 27,0 | 0,15 | 0,51 | 0,23 | 0,80 | 5,81 |
| Q4 | e gỡ 3 chặn | 9,3 | 31,3 | 238,3 | 23,7 | 0,12 | **0,57** | 0,19 | 0,87 | 8,19 |
| Q4 | f gỡ 4 chặn | 109,1 | 54,0 | 3094,0 | **1,0** | 0,02 | **0,98** | 0,03 | 1,00 | 103,1 |
| Q4 | g | 6,8 | 28,3 | 166,0 | 26,7 | 0,15 | 0,52 | 0,23 | 0,83 | 5,86 |
| Q4 | **h B3 chỉ RF** | 2,6 | 20,7 | **55,7** | 34,3 | **0,27** | 0,38 | **0,32** | 0,62 | **2,59** |

## 5. Kết luận
**ĐẠT** — xác định được chặn nào làm mất vết và đổi lại bao nhiêu rác; tìm được luật tốt hơn B0 trên cả 2 bộ (c, h).
1. **Logic Andy đúng: RF đã thấy gần hết vết.** Gỡ hết chặn (f): R 0,96 (pilot) / 0,98 (Q4), FN chỉ 3 / 1 vết. Nhưng 98–109 box / ảnh, 2.000–3.000 FP → người không thể sửa.
2. **Mỗi chặn gỡ ra: FN giảm nhưng FP tăng nhanh hơn.** Gỡ 3 chặn (e): FN 34,5 → 27 (pilot), 33,7 → 23,7 (Q4); FP gấp đôi; thao tác 4,6 → 8,2 / ảnh.
3. **Chặn đáng gỡ là "chứa = trùng" (IoMin → IoU, c / h):** không thêm rác, còn bớt.
   - c B3 (GPT + RF): F1 cao nhất pilot 0,44 · Q4 0,30 (B0 0,41 · 0,23), R tăng ở Q4.
   - h B3 chỉ RF: **thao tác thấp nhất** pilot 3,39 · Q4 2,59 / ảnh (B0 4,63 · 4,19 → −27 % / −38 %), P cao nhất; R thấp hơn B0 (0,42 / 0,38).
4. **Gate cả ảnh, top-7, gộp vết dài đang đóng vai bộ lọc rác thô:** gỡ ra thì bắt thêm vết nhưng rác tăng gấp nhiều lần. Chỉ nên gỡ khi có **bộ lọc rác tốt** đặt sau (Claude duyệt — EXP-089 bớt 45 % FP; hoặc lọc học từ nhãn rác — ALN-209).

## 6. Đánh giá, bài học
- **Đánh giá:** vấn đề cốt lõi không phải "máy không thấy vết" mà là **xếp hạng / lọc**: RF thô bắt 96–98 % vết; pipeline phải chọn đúng box giữa hàng trăm box. Luật cứng hiện tại chọn sai một phần (IoMin bỏ box ôm sát).
- **Đề xuất vận hành (Andy quyết, cần QĐ riêng — đổi `stage1_nhap.yaml`):** đổi NMS + U2 sang IoU (c) ngay; chọn có / không GPT theo mục tiêu (F1 → c, thao tác → h). Gỡ gate / top-7 / gộp dài chỉ sau khi có bộ lọc rác.
- **Giới hạn:** pilot / Q4 đã dùng nhiều lần · thước pilot thiếu vết ~22–30 % (EXP-045) → FP thật thấp hơn số trên · chưa kiểm E3.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 250 — chạy trước, README sau |
