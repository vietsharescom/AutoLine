# ALN-EXP-089 — Claude dùng bộ luật đặc tính duyệt từng box nháp CHỈ RF: giữ / gạch (lô nhỏ Q4)
ID: ALN-EXP-089 | Version: v0.1 | Status: DONE — chạy theo QĐ 247 (Andy "tương tự thử trên rf only với claude") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 247) / 161 / 201 / 240 · [EXP-088](../ALN-EXP-088_20261112_CLAUDE_DUYET_BOX_GPT/README.md) · [EXP-082](../ALN-EXP-082_20261112_LUAT_GOP_GPT_RF/README.md) · ALN-263 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [chuan_bi.py](chuan_bi.py) · [cham.py](cham.py) | Quyết định: [quyet_dinh_claude.json](quyet_dinh_claude.json) (sha256 `f5f92116…4afa`) | Kết quả: [ket_qua.json](ket_qua.json)
Loại: Claude nhìn bằng Read trong phiên, trên box RF có sẵn | API? KHÔNG · train? KHÔNG · E3? KHÔNG · 0 USD
⚠️ Chạy trước, README sau (QĐ 247).

## 1. Mục đích
Như EXP-088 (Claude duyệt box GPT) nhưng trên nháp **chỉ RF** — cách tốt nhất hiện có (EXP-082). Xem Claude + bộ luật có bớt box rác của RF không.

## 2. Cách làm
1. [chuan_bi.py](chuan_bi.py): 5 ảnh Q4 Claude chưa thấy nhãn (bỏ Q01–Q04, Q06 đã thấy ở EXP-088): Q05, Q08, Q09, Q10, Q11. Box cuối nháp chỉ RF **seed 0** (gate · NMS · top-7 · dải cáp · gộp vết dài), đánh số R0…; không vẽ nhãn.
2. Claude quyết GIỮ / GẠCH từng box theo 10 luật EXP-086 (bản gốc), ghi luật + mức tin vào [quyet_dinh_claude.json](quyet_dinh_claude.json) trước khi chấm.
3. [cham.py](cham.py): chấm như EXP-088. Chỉ seed 0 (Claude duyệt một bộ box).

## 3. Dữ liệu
Q4: Q05, Q08, Q09, Q10, Q11 — 32 box RF · 20 vết người vẽ (Q11 không có vết).

## 4. Kết quả (V0)
![so sánh](figs/so_sanh.png)
Xanh = Claude giữ · đỏ = Claude gạch · trắng = người vẽ.

**Quyết định trên 32 box RF:**
| | Box rác | Tâm trong vết (lệch hình) | Trúng @0,3 |
|---|---|---|---|
| Claude GẠCH (11) | **9** | 1 | 1 |
| Claude GIỮ (21) | 5 | 7 | 9 |
→ Gạch đúng rác 9 / 11 (82 %), mất 1 box trúng. **5 box rác còn giữ đều là mức tin "thấp"** (4 khía lặp đều ở Q11 — ảnh không có vết — là phản xạ chỗ sợi bắt chéo).

**Chấm @IoU 0,3 (seed 0):**
| Cách | Box | TP | FP | FN | P | R | F1 | Thao tác / ảnh |
|---|---|---|---|---|---|---|---|---|
| B0 (GPT ∪ RF) | 39 | 8 | 31 | 12 | 0,21 | 0,40 | 0,27 | 7,0 |
| Chỉ RF | 32 | 10 | 22 | 10 | 0,31 | **0,50** | 0,39 | 5,4 |
| **Chỉ RF + Claude duyệt** | 21 | 9 | 12 | 11 | **0,43** | 0,45 | **0,44** | **3,6** |

## 5. Kết luận
**ĐẠT (tín hiệu, mẫu nhỏ)** — Claude duyệt box RF bằng bộ luật: FP 22 → 12 (−45 %), P 0,31 → 0,43, F1 0,39 → 0,44, thao tác 5,4 → 3,6 / ảnh (−33 %); giá: mất 1 / 10 vết trúng (R 0,50 → 0,45).
1. Luật 8 (rãnh / mép khe / mép cáp thường) gạch đúng nhiều nhất; luật 2 (1 vết = 1 box) bỏ box trùng.
2. Box Claude tin "cao" đều trúng hoặc đúng chỗ vết (6 TP + 2 tâm); box tin "thấp" là nơi sai — nếu gạch luôn box giữ mức "thấp" thì bớt thêm 5 rác nhưng mất 1 TP (chẩn đoán, không áp).
3. So với EXP-088 (duyệt GPT): cùng xu hướng — Claude làm **người kiểm** tốt, nhất là loại vân / phản xạ.

## 6. Đánh giá, bài học
- **Đánh giá:** chỉ RF + Claude duyệt là tổ hợp tốt nhất trên 5 ảnh này. Đúng vai Claude: kiểm box có sẵn, không tự tìm vết.
- **Giới hạn:** 5 ảnh / 32 box / 20 vết, 1 seed · Claude nhìn trong phiên (chậm; chạy tự động cần API — tốn tiền, QĐ 201) · Q4 đã dùng ở EXP-078 / 079 / 082 / 088.
- **Việc kế (đề xuất):** lô lớn hơn (Q4 còn lại / L01) để có số chắc trước khi đưa "Claude duyệt" vào quy trình.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 247 — chạy trước, README sau |
