# ALN-EXP-090 — Cùng lúc: GPT + RF tìm box, Claude áp bộ luật duyệt tất cả (lô nhỏ Q4)
ID: ALN-EXP-090 | Version: v0.1 | Status: DONE — chạy theo QĐ 248 (Andy "thử nghiệm cùng lúc gpt claude rf áp dụng rule") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 248) / 161 / 201 · [EXP-088](../ALN-EXP-088_20261112_CLAUDE_DUYET_BOX_GPT/README.md) · [EXP-089](../ALN-EXP-089_20261112_CLAUDE_DUYET_BOX_RF/README.md) · ALN-264 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [chuan_bi.py](chuan_bi.py) · [cham.py](cham.py) | Quyết định: [quyet_dinh_claude.json](quyet_dinh_claude.json) (sha256 `60a01375…8dec`) | Kết quả: [ket_qua.json](ket_qua.json)
Loại: Claude nhìn bằng Read trong phiên | API mới? KHÔNG · train? KHÔNG · E3? KHÔNG · 0 USD
⚠️ Chạy trước, README sau (QĐ 248).

## 1. Mục đích
Gộp EXP-088 + 089: GPT và RF cùng đề xuất box, Claude dùng 10 luật EXP-086 duyệt tất cả một lần (giữ / gạch, bỏ trùng).

## 2. Cách làm
1. [chuan_bi.py](chuan_bi.py): ứng viên = hợp (bỏ trùng toạ độ) box cuối nháp B0 (GPT ∪ RF) + nháp chỉ RF, RF seed 0; nguồn g (chỉ B0, cha GPT) · r (chỉ nháp RF) · b (cả hai). 5 ảnh Q4 Claude chưa thấy nhãn: Q07 (0 ứng viên), Q12–Q15 (36 ứng viên).
2. Claude quyết giữ / gạch từng ứng viên, ghi vào [quyet_dinh_claude.json](quyet_dinh_claude.json) trước khi chấm. ⚠️ Q13: gạch 4 khía lặp đều dùng **bài học EXP-089** (khía lặp đều = phản xạ) — không có trong 10 luật gốc.
3. [cham.py](cham.py): số chính = **GPT + RF + Claude** (hợp, giữ theo Claude); so B0 và chỉ RF chưa duyệt. IoU 0,3.

## 3. Dữ liệu
Q4: Q07, Q12, Q13, Q14, Q15 — 8 vết người vẽ (Q13 không có vết; Q14 có 4).

## 4. Kết quả (V0)
![so sánh](figs/so_sanh.png)
Xanh = Claude giữ · đỏ = Claude gạch · trắng = người vẽ.

**Quyết định trên 36 ứng viên:** gạch 20 (14 rác · 4 lệch · **2 trúng**) · giữ 16 (11 rác · 3 lệch · 2 trúng).
| Cách (seed 0, 8 vết) | Box | TP | FP | FN | P | R | F1 @0,3 | Thao tác / ảnh |
|---|---|---|---|---|---|---|---|---|
| B0 (GPT ∪ RF) | 21 | 3 | 18 | 5 | **0,14** | **0,38** | **0,21** | 4,4 |
| Chỉ RF | 25 | 2 | 23 | 6 | 0,08 | 0,25 | 0,12 | 5,2 |
| **GPT + RF + Claude** | 16 | 2 | 14 | 6 | 0,13 | 0,25 | 0,17 | **3,8** |
| *B0 + Claude (tham khảo)* | 8 | 1 | 7 | 7 | 0,13 | 0,13 | 0,13 | 2,6 |
| *chỉ RF + Claude (tham khảo)* | 12 | 2 | 10 | 6 | 0,17 | 0,25 | 0,20 | 3,0 |
Tham khảo = tập con; Claude gạch "trùng" so với cả hợp nên trên tập con có thể mất box.

## 5. Kết luận
**KHÔNG ĐẠT** trên lô này — GPT + RF + Claude F1 0,17 < B0 0,21 (thao tác ít nhất 3,8 / ảnh).
1. **Claude gạch nhầm 2 box GPT to trúng vết:** Q12 C0g (luật 9 "box ôm sát" — người vẽ box to ở đây) và Q14 C2g (giữ C4r thay vì C2g khi trùng; người vẽ khớp C2g hơn). Luật 9 lại xung đột với quy ước vẽ box to của LineVue (như EXP-086 §4b).
2. **Phần đúng:** Q13 không có vết — Claude gạch 7 / 8 ứng viên (gồm 4 khía lặp đều), đều là rác; Q15 gạch box to C0g trùm 3 đốm nhỏ.
3. **Vẫn giữ 11 box rác** — cùng điểm yếu như EXP-088 / 089.
4. Lô này ngược EXP-089: chỉ RF rất kém (0,12), B0 tốt hơn — **3 lô 5 ảnh cho kết quả khác nhau** → mẫu quá nhỏ để chọn cách.

## 6. Đánh giá, bài học
- **Đánh giá:** gộp GPT + RF rồi Claude duyệt giảm thao tác (4,4 → 3,8) nhưng chưa tăng F1 trên lô này; nguyên nhân chính là luật 9 + chọn box khi trùng lệch quy ước vẽ box to.
- **Bài học:** khi 2 box trùng, giữ box **to hơn** (gần quy ước LineVue) thay vì box sát; bỏ luật 9 khi duyệt. Phải kiểm trên ảnh mới (không chỉnh trên lô này).
- **Cần làm:** một lô lớn (Q4 còn lại + L01) chấm chung 4 cách (B0 · chỉ RF · + Claude) để có số đủ tin, thay vì nhiều lô 5 ảnh.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 248 — chạy trước, README sau |
