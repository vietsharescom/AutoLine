# ALN-EXP-083 — Kiểm box GPT bằng RF + 2 cờ bảng đặc tính: giữ / gạch bỏ / gắn cờ người xem
ID: ALN-EXP-083 | Version: v0.1 | Status: DONE — chạy theo QĐ 241 (Andy "chạy ngay") 12/11 · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 241) / 161 / 201 / 240 · [EXP-081](../ALN-EXP-081_20261111_AP_BANG_TIEU_CHUAN_VAO_B0/README.md) · [EXP-082](../ALN-EXP-082_20261112_LUAT_GOP_GPT_RF/README.md) · ALN-257 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [gach_co.py](gach_co.py) | Kết quả: [ket_qua.json](ket_qua.json) · `runs/ALN-EXP-083/hang_box_gpt.json`
Loại: hậu xử lý offline trên GPT + RF có sẵn | Train? KHÔNG · gọi GPT / Claude API? KHÔNG · E3? KHÔNG · 0 USD · không đổi `stage1_nhap.yaml`
⚠️ Chạy trước, README sau (QĐ 241). Luồng và biến thể khai báo trong code **trước** khi chạy, không sửa sau khi xem số.

## 1. Mục đích
Andy: *"gpt xuất 10 boxes, claude … áp theo rule sau đó so sánh với gpt. phần nào gpt sai thì gạch bỏ, phần nào cần label cho human review lại thì gắn cờ"*. "Người kiểm" ở đây là RF-DETR và 2 cờ trong bảng đặc tính, chạy trên máy, 0 USD.
**Gỡ lỗi nào trên B0:** box chỉ GPT tìm ra, thường là box thừa (EXP-078 / 082).

## 2. Luồng
| Box GPT | Điều kiện | Quyết định |
|---|---|---|
| RF đồng ý | có box RF IoMin ≥ 0,5 với box GPT đó | **GIỮ** |
| RF không thấy + cờ bảng | cờ `khong_thay_vet` (T2-S15) hoặc `moc_bui` (T2-S16), đo bằng đúng code EXP-081 | **GẠCH BỎ** |
| RF không thấy + không cờ | — | **GIỮ trong nháp + GẮN CỜ "người xem"** |
Box RF giữ hết. So 4 biến thể: a B0 · b chỉ RF · **e luồng trên** (box gắn cờ vẫn nằm trong nháp) · f = e nhưng ẩn luôn box gắn cờ (cho cùng kết quả EXP-082 c).
Chấm như EXP-082: IoU 0,3 số chính; thao tác người = kéo sửa + xoá + vẽ thêm. Cột "trúng vết / rác" của box GPT dùng tiêu chí rộng: IoU ≥ 0,3 **hoặc** tâm box nằm trong vết.

## 3. Dữ liệu
pilot T11 23 ảnh, 76 vết, RF OOF 2 seed · Q4 30 ảnh, 55 vết, RF 3 seed. Cùng GPT v2.3 lượt 0. Số = trung bình seed.

## 4. Kết quả (V0 — [ket_qua.json](ket_qua.json))
![so sánh](figs/so_sanh.png)

**Box GPT chia 3 nhóm** (trung bình mỗi lượt):
| Bộ | GIỮ: trúng / rác | GẠCH: trúng / rác | GẮN CỜ: trúng / rác |
|---|---|---|---|
| pilot (99 box GPT) | 35 / 14 (rác 29 %) | 1,5 / 4 (rác 73 %) | 20,5 / 21 (rác 51 %) |
| Q4 (104 box GPT) | 35,3 / 13,3 (rác 27 %) | 3 / 2,3 (rác 43 %) | 27,7 / 20,3 (rác 42 %) |

**Nháp sau cùng — IoU 0,3:**
| Bộ | Biến thể | Box | TP | FP | FN | P | R | F1 | Thao tác / ảnh |
|---|---|---|---|---|---|---|---|---|---|
| pilot | a · B0 | 130,5 | 41,5 | 85,5 | 34,5 | 0,33 | 0,55 | 0,41 | 4,63 |
| pilot | b · chỉ RF | 98,5 | 37,0 | 58,5 | 39,0 | **0,39** | 0,49 | **0,43** | **3,80** |
| pilot | **e · gạch + gắn cờ** | 127,0 | 40,5 | 83,0 | 35,5 | 0,33 | 0,53 | 0,41 | 4,52 |
| pilot | f · gạch + ẩn box cờ | 96,0 | 34,0 | 59,0 | 42,0 | 0,37 | 0,45 | 0,40 | 3,85 |
| Q4 | a · B0 | 136,0 | 21,3 | 112,7 | 33,7 | 0,16 | 0,39 | 0,23 | 4,19 |
| Q4 | b · chỉ RF | 96,3 | 21,0 | 74,7 | 34,0 | **0,22** | 0,38 | **0,28** | **3,10** |
| Q4 | **e · gạch + gắn cờ** | 131,7 | 21,3 | 108,3 | 33,7 | 0,17 | 0,39 | 0,23 | 4,04 |
| Q4 | f · gạch + ẩn box cờ | 93,0 | 17,7 | 75,0 | 37,3 | 0,19 | 0,32 | 0,24 | 3,13 |

**Box mang cờ "người xem" trong nháp e** (IoU 0,3): pilot 31,5 box (1,4 / ảnh): TP 5,5 · FP 25,5 → **82 % sai** · Q4 39,7 box (1,3 / ảnh): TP 2 · FP 36 → **95 % sai**.

![ảnh](figs/anh.png)
Xanh = giữ · đỏ = gạch · vàng = gắn cờ; chữ V = trúng vết (tiêu chí rộng), R = rác. Box vàng thường nằm đúng chỗ có vết nhưng lệch hình, nên ở IoU 0,3 vẫn tính là sai.

## 5. Kết luận
**KHÔNG ĐẠT** — luồng gạch + gắn cờ gần như không đổi so với B0 (F1 0,41 → 0,41 · 0,23 → 0,23) và kém chỉ RF.
1. **Gạch được quá ít và gạch nhầm:** chỉ khoảng 5 box GPT / lượt bị gạch, trong đó 27–57 % là vết thật. Trên box GPT gốc, 2 cờ kém hơn khi đo trên box cuối B0 ở EXP-081 (P 0,97).
2. **Nhóm gắn cờ là nhóm lớn nhất** (42–50 box GPT) và 82–95 % box mang cờ sai ở IoU 0,3. Người vẫn phải xem / xoá / kéo sửa từng box, nên công giảm ít (−0,1 thao tác / ảnh).
3. **Box GPT mà RF không thấy phần lớn là box rác hoặc box lệch.** Bỏ hẳn chúng (f) giảm thao tác ngang chỉ RF, nhưng mất thêm vết (pilot R 0,45 so với 0,49).
4. → Kết quả EXP-082 giữ nguyên: **chỉ RF** vẫn tốt nhất trên cả 2 bộ.

## 6. Đánh giá, bài học
- **Đánh giá:** luồng Andy đúng về logic (người kiểm độc lập gạch / gắn cờ), nhưng "người kiểm" hiện có (RF + 2 cờ) chưa đủ mạnh để phân biệt box GPT đúng với box sai. Cờ đặc tính đo trong box chuyên gia (vết ↔ nền), nên trên box GPT lệch hình thì bắt rác kém.
- **Bài học:** cờ phải đo lại trên đúng loại box sẽ áp (box GPT gốc), không lấy số từ box khác (EXP-081 đo trên box cuối B0).
- **Chưa biết:** người kiểm mạnh hơn (vd. RF ngưỡng điểm thấp hơn để "đồng ý", hoặc model nhìn ảnh khác) có cứu được vết riêng của GPT không — chưa đo.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 241 — chạy trước, README + kết quả viết ngay sau |
