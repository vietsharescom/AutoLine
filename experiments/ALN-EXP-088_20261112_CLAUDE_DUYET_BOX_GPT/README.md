# ALN-EXP-088 — Claude dùng bộ luật đặc tính duyệt từng box GPT: giữ / gạch (lô nhỏ Q4)
ID: ALN-EXP-088 | Version: v0.1 | Status: DONE — chạy theo QĐ 246 (Andy "Dùng chính rule đã đang áp dụng lên cho gpt đánh giá kết quả …") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 246) / 161 / 201 · [EXP-083](../ALN-EXP-083_20261112_GACH_CO_BOX_GPT/README.md) (gạch bằng code) · [EXP-086 luật](../ALN-EXP-086_20261112_CLAUDE_NHIN_ANH_AP_DAC_TINH/luat_ap_dung.md) · ALN-262 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [chuan_bi.py](chuan_bi.py) · [cham.py](cham.py) | Quyết định: [quyet_dinh_claude.json](quyet_dinh_claude.json) (sha256 `aae62055…cc70`) | Kết quả: [ket_qua.json](ket_qua.json)
Loại: Claude nhìn bằng Read trong phiên, trên box GPT có sẵn | API mới? KHÔNG · train? KHÔNG · E3? KHÔNG · 0 USD
⚠️ Chạy trước, README sau (QĐ 246).

## 1. Mục đích
Andy: dùng chính bộ luật Claude đang áp lên kết quả GPT — có giảm box rác / hiệu chỉnh GPT không. Khác EXP-083 (gạch bằng code 2 cờ T2-S15 / S16, KHÔNG ĐẠT): ở đây Claude **nhìn** từng box GPT và áp 10 luật EXP-086 (bản gốc).

## 2. Cách làm
1. [chuan_bi.py](chuan_bi.py): 5 ảnh Q4 đầu có ≥ 2 box GPT (Q01–Q04, Q06), ảnh lưới + thước 1 sợi + box GPT v2.3 lượt 0 đánh số. **Không vẽ nhãn.**
2. Claude quyết từng box: GIỮ / GẠCH (không có box nào SỬA), ghi luật dùng + mức tin vào [quyet_dinh_claude.json](quyet_dinh_claude.json) trước khi chấm.
3. [cham.py](cham.py): box GPT đúng / rác (IoU ≥ 0,3, hoặc tâm trong vết); GPT trước ↔ sau; nháp B0 (GPT ∪ RF) trước ↔ sau; chỉ RF (3 seed Q4). IoU 0,3.

## 3. Dữ liệu
Q4: Q01, Q02, Q03, Q04, Q06 — 12 box GPT · 8 vết người vẽ.

## 4. Kết quả (V0)
![so sánh](figs/so_sanh.png)
Xanh = Claude giữ · đỏ = Claude gạch · trắng = người vẽ.

**Quyết định trên 12 box GPT:**
| | Box rác | Tâm trong vết (lệch hình) | Trúng @0,3 |
|---|---|---|---|
| Claude GẠCH (6) | **5** | 1 | **0** |
| Claude GIỮ (6) | 4 | 1 | 1 |
→ Gạch đúng rác 5 / 6 (83 %), **không gạch box trúng nào**; nhưng còn giữ 4 box rác.

**Chấm @IoU 0,3 (B0 / chỉ RF = trung bình 3 seed):**
| Cách | Box | TP | FP | FN | P | R | F1 | Thao tác / ảnh |
|---|---|---|---|---|---|---|---|---|
| GPT trước duyệt | 12 | 1 | 11 | 7 | 0,08 | 0,13 | 0,10 | 3,2 |
| **GPT sau Claude duyệt** | 6 | 1 | 5 | 7 | **0,17** | 0,13 | **0,14** | **2,2** |
| B0 trước (GPT ∪ RF) | 20,7 | 2,7 | 18,0 | 5,3 | 0,13 | 0,33 | 0,19 | 4,13 |
| **B0 sau Claude duyệt GPT** | 16,0 | 2,7 | 13,3 | 5,3 | **0,17** | 0,33 | **0,22** | **3,40** |
| Chỉ RF | 13,3 | 2,0 | 11,3 | 6,0 | 0,15 | 0,25 | 0,19 | 3,20 |

## 5. Kết luận
**ĐẠT (tín hiệu, mẫu rất nhỏ)** — Claude dùng bộ luật duyệt GPT **giảm box rác mà không mất vết**:
1. Box GPT giảm một nửa (12 → 6), P GPT gấp đôi (0,08 → 0,17), R giữ nguyên; thao tác −1 / ảnh.
2. Nháp B0 sau duyệt: F1 0,19 → 0,22, thao tác 4,13 → 3,40; **trên 5 ảnh này cao hơn chỉ RF (0,19)** — box GPT được giữ đóng góp vết RF không thấy (Q04 G0 vạch dài cắt ngang sợi).
3. Luật làm việc: luật 8 (phản xạ mép khe) và luật 1 (đốm < 0,25 sợi) gạch đúng 5 / 6.
4. **Không hiệu chỉnh được hình box:** Claude không SỬA box nào; box GPT giữ lại vẫn lệch quy ước vẽ (4 rác + 1 lệch).
5. Mẫu chỉ 5 ảnh / 12 box / 8 vết → cần lô lớn hơn trước khi kết luận chắc.

## 6. Đánh giá, bài học
- **Đánh giá:** khác Claude tự detect (EXP-085…087, kém), vai **"người kiểm box GPT"** cho kết quả tốt: Claude giỏi loại box rõ ràng sai (phản xạ, đốm nhỏ) hơn là tự tìm vết. Khớp ý Andy ở EXP-083 (gạch phần GPT sai) — ở đây người kiểm là Claude nhìn, mạnh hơn 2 cờ code.
- **Hạn chế:** cách này cần Claude nhìn từng ảnh trong phiên — chậm, không tự chạy trong pipeline; chạy tự động cần API (tốn tiền, QĐ 201).
- **Việc kế (đề xuất):** lô lớn hơn (vd. 15–20 ảnh Q4 còn lại) để có số chắc; so với chỉ RF trên cùng ảnh.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 246 — chạy trước, README sau |
