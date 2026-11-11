# ALN-EXP-082 — Luật gộp GPT + RF mới cho nháp B0 (giảm box thừa)
ID: ALN-EXP-082 | Version: v0.1 | Status: DONE — chạy theo QĐ 240 (Andy "chạy ngay") 12/11 · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 240) / 161 / 201 / 238 · [EXP-078](../ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/README.md) · [ALN-RPT-038 §6](../../docs/records/reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) · ALN-252 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [gop_moi.py](gop_moi.py) | Kết quả: [ket_qua.json](ket_qua.json) (bản sao `runs/ALN-EXP-082/`)
Loại: hậu xử lý offline trên GPT + RF có sẵn | Train? KHÔNG · GPT gọi mới? KHÔNG · E3? KHÔNG · 0 USD · không đổi `stage1_nhap.yaml`
⚠️ Chạy trước, README sau (QĐ 240). 5 biến thể và K = 5 khai báo trong code **trước** khi chạy, không sửa sau khi xem số.

## 1. Mục đích
EXP-078 cho thấy box chỉ GPT chiếm phần lớn box phải xoá. Thử đổi cách gộp GPT + RF xem có giảm box thừa (FP) và công người sửa mà không mất vết.
**Gỡ lỗi nào trên B0:** FP do luật U2 lấy hợp GPT ∪ RF.

## 2. Biến thể
| Mã | Luật gộp | Ghi chú |
|---|---|---|
| a | U2 hiện tại: GPT ∪ RF, GPT ưu tiên khi chồng | = B0 |
| b | **Chỉ RF** (gate 0,3 · NMS IoMin 0,5 · top-7) | không dùng GPT |
| c | GPT có RF đồng ý + mọi RF; bỏ box chỉ GPT | "đồng ý" = có box RF IoMin ≥ 0,5 với box GPT đó |
| d | Xếp hạng: cả hai → chỉ RF (theo điểm) → chỉ GPT, giữ 5 box / ảnh | quét K 1–10 chỉ để chẩn đoán |
| g | Chỉ GPT | tham khảo |
Mọi biến thể đi qua cùng bước lọc dải cáp + gộp vết dài của B0. Chấm như EXP-078: IoU 0,3 (QĐ 161) là số chính, kèm 0,5; box trong vùng bất định bỏ qua; thao tác người = kéo sửa + xoá + vẽ thêm.

## 3. Dữ liệu
pilot T11 23 ảnh, 76 vết, RF OOF 2 seed · Q4 30 ảnh, 55 vết, RF 3 seed (cùng GPT v2.3 lượt 0 như EXP-078). Số = trung bình seed.

## 4. Kết quả (V0 — [ket_qua.json](ket_qua.json))
![so sánh](figs/so_sanh.png)

**IoU 0,3 (số chính)**
| Bộ | Biến thể | Box | TP | FP | FN | P | R | F1 | Thao tác / ảnh | Vết mất so với a* |
|---|---|---|---|---|---|---|---|---|---|---|
| pilot | a · B0 | 130,5 | 41,5 | 85,5 | 34,5 | 0,33 | 0,55 | 0,41 | 4,63 | — |
| pilot | **b · chỉ RF** | 98,5 | 37,0 | **58,5** | 39,0 | **0,39** | 0,49 | **0,43** | **3,80** | 10,5 |
| pilot | c · bỏ chỉ GPT | 96,0 | 34,0 | 59,0 | 42,0 | 0,37 | 0,45 | 0,40 | 3,85 | 8,0 |
| pilot | d · xếp hạng K 5 | 95,5 | 32,5 | 60,5 | 43,5 | 0,35 | 0,43 | 0,39 | 4,02 | 9,0 |
| pilot | g · chỉ GPT | 86,0 | 26,0 | 57,0 | 50,0 | 0,31 | 0,34 | 0,33 | 4,17 | 15,5 |
| Q4 | a · B0 | 136,0 | 21,3 | 112,7 | 33,7 | 0,16 | 0,39 | 0,23 | 4,19 | — |
| Q4 | **b · chỉ RF** | 96,3 | 21,0 | **74,7** | 34,0 | **0,22** | 0,38 | **0,28** | **3,10** | 6,3 |
| Q4 | c · bỏ chỉ GPT | 93,0 | 17,7 | 75,0 | 37,3 | 0,19 | 0,32 | 0,24 | 3,13 | 3,7 |
| Q4 | d · xếp hạng K 5 | 99,3 | 17,7 | 79,7 | 37,3 | 0,18 | 0,32 | 0,23 | 3,29 | 3,7 |
| Q4 | g · chỉ GPT | 93,0 | 11,0 | 80,0 | 44,0 | 0,12 | 0,20 | 0,15 | 3,53 | 10,3 |
\* Số vết B0 trúng mà biến thể không trúng. Biến thể cũng trúng vết mới mà B0 không trúng, nên FN tăng ít hơn: chỉ RF làm FN tăng 4,5 vết ở pilot, 0,3 vết ở Q4.

**IoU 0,5 (phụ) — F1:** pilot a 0,28 · b 0,27 · c 0,29 · d 0,25 · g 0,24 ‖ Q4 a 0,09 · **b 0,16** · c 0,09 · d 0,09 · g 0,06.

![quét K](figs/quet_K.png)

**Rủi ro `gop_u2` (RPT-038 §4.6):** không xảy ra ở đường vận hành. `scripts/stage1_lo.py` tạo `Gx` cho mọi ảnh, kể cả ảnh GPT lỗi (khi đó danh sách box rỗng), trước khi gọi `S0.gop_u2(Gx, Rx)` → không ảnh nào bị bỏ box RF (đọc code, V1).

## 5. Kết luận
**ĐẠT** — tìm được luật gộp giảm FP và thao tác trên cả 2 bộ: chỉ RF.
1. **Chỉ RF (b) tốt nhất trên cả 2 bộ:** FP giảm 27 box (pilot) và 38 box (Q4); F1 0,41 → 0,43 và 0,23 → 0,28; thao tác người giảm 0,8–1,1 / ảnh (−18 % · −26 %).
2. **Cái giá:** pilot mất R 0,55 → 0,49 (FN thêm 4,5 vết / lượt; GPT có tìm được vết riêng). Q4 R gần như không đổi.
3. **Giữ GPT "có RF đồng ý" (c) không hơn chỉ RF:** khi chồng, box GPT thay box RF nhưng hình box GPT lệch hơn, nên TP giảm. 51 / 99 (pilot) và 49 / 104 (Q4) box GPT có RF đồng ý.
4. **Cắt số box / ảnh (d) không giúp:** F1 tăng dần theo K tới 7–8 ở pilot và đỉnh 6 ở Q4; K = 5 khai báo trước thấp hơn B0 ở pilot.
5. Bỏ GPT khỏi nháp còn **bớt tiền gọi GPT mỗi lô** (QĐ 201).

**Đề xuất (Andy quyết):** đổi nháp B0 sang **chỉ RF** (b) cho lô tiếp theo, rồi nghiệm thu một lần trên E3 (ALN-030 / EXP-080). Việc này đổi thiết kế cold start ở bộ FINAL (CONS-040: GPT zero-shot + người chốt) → theo QĐ 107 cần QĐ mới của Andy.

**Giới hạn:** pilot đã dùng nhiều lần · Q4 đã dùng ở EXP-078 / 079 v2 · số lượng nhỏ (76 + 55 vết) · thao tác người là ước tính của máy · chưa có khoảng tin cậy.

## 6. Đánh giá, bài học
- **Đánh giá:** là kết quả đầu tiên từ phiên 33 tới nay làm F1 tăng **và** thao tác giảm trên cả pilot lẫn Q4 cùng lúc. Mức tăng F1 nhỏ (+0,02 / +0,05). Chưa có khoảng tin cậy, chưa kiểm trên bộ độc lập (E3).
- **Bài học:** đo theo nguồn box (EXP-078) chỉ ra chỗ hỏng nhanh hơn thêm luật pixel (EXP-079 / 081). Nên sửa ở bước gây lỗi lớn nhất trước.
- **Chưa biết:** E2 có GPT không (gọi GPT tốn tiền, Andy quyết); có biến thể nào lấy được vết riêng của GPT ở pilot mà không kéo theo box rác không (vd. GPT chỉ ở ảnh RF không có box).

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 240 — chạy trước, README + kết quả viết ngay sau |
