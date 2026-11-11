# ALN-EXP-093 — Cùng một bộ luật cho chỉ GPT · chỉ RF · GPT + RF: Claude duyệt từng box độc lập (lô Q4 mới)
ID: ALN-EXP-093 | Version: v0.1 | Status: DONE — chạy theo QĐ 251 (Andy "thử nghiệm khi gộp gpt-rf thì dùng giống bộ luật đã thử nghiệm khi gpt 1 mình và khi rf 1 mình. làm lại") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 251) / 161 / 201 · [EXP-088](../ALN-EXP-088_20261112_CLAUDE_DUYET_BOX_GPT/README.md) · [EXP-089](../ALN-EXP-089_20261112_CLAUDE_DUYET_BOX_RF/README.md) · [EXP-090](../ALN-EXP-090_20261112_GPT_RF_CLAUDE_CUNG_LUC/README.md) · bộ luật [EXP-086 luat_ap_dung.md](../ALN-EXP-086_20261112_CLAUDE_NHIN_ANH_AP_DAC_TINH/luat_ap_dung.md) · ALN-267 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [chuan_bi.py](chuan_bi.py) · [cham.py](cham.py) | Quyết định: [quyet_dinh_claude.json](quyet_dinh_claude.json) (sha256 `24dd85dc…a9eb`) | Kết quả: [ket_qua.json](ket_qua.json)
Loại: Claude nhìn bằng Read trong phiên | API? KHÔNG · train? KHÔNG · E3? KHÔNG · 0 USD
⚠️ Chạy trước, README sau (QĐ 251).

## 1. Mục đích
Andy chỉ ra EXP-090 / 091 dùng bộ luật khác EXP-088 / 089 (Claude tự thêm 8*, bỏ luật 9) → không so được. Làm lại: **một bộ luật, một bộ quyết định** cho cả 3 nguồn trên cùng ảnh.

## 2. Cách làm
1. Bộ luật = 10 luật EXP-086 bản gốc, áp như EXP-088 / 089: không 8*, không gạch theo luật 9, không sửa luật.
2. [chuan_bi.py](chuan_bi.py): 5 ảnh Q4 Claude chưa thấy nhãn (Q17–Q21; Q16 < 2 ứng viên). Ứng viên = hợp box cuối 3 nháp B0 (chỉ GPT · chỉ RF seed 0 · GPT ∪ RF), bỏ trùng toạ độ. **Ảnh chỉ ghi số C#, không ghi nguồn.**
3. Claude xét **từng box độc lập** (không gạch vì trùng), ghi vào [quyet_dinh_claude.json](quyet_dinh_claude.json) trước khi chấm.
4. [cham.py](cham.py): cùng quyết định → 6 cách (3 nháp × có / không duyệt). IoU 0,3 chính + 0,5.

## 3. Dữ liệu
Q4: Q17–Q21 — 53 ứng viên · 11 vết người vẽ (Q17 không có vết).

## 4. Kết quả (V0)
![so sánh](figs/so_sanh.png)
Xanh = giữ · đỏ = gạch · trắng = người vẽ.

**IoU 0,3:**
| Nháp | Box | TP | FP | FN | P | R | F1 | Thao tác / ảnh |
|---|---|---|---|---|---|---|---|---|
| Chỉ GPT | 27 | 1 | 26 | 10 | 0,04 | 0,09 | 0,05 | 6,0 |
| Chỉ GPT + Claude | 19 | 1 | 18 | 10 | 0,05 | 0,09 | 0,07 | 4,4 |
| **Chỉ RF** | 26 | **5** | 21 | **6** | **0,19** | **0,45** | **0,27** | 4,2 |
| Chỉ RF + Claude | 15 | 1 | 14 | 10 | 0,07 | 0,09 | 0,08 | **3,8** |
| GPT ∪ RF (B0) | 37 | 5 | 32 | 6 | 0,14 | 0,45 | 0,21 | 6,4 |
| GPT ∪ RF + Claude | 20 | 1 | 19 | 10 | 0,05 | 0,09 | 0,07 | 4,6 |

**Quyết định theo luật (53 box):** luật 8 gạch 12 → **4 trúng vết** · 4 đúng chỗ · 4 rác; luật 1 gạch 7 → 1 rác · 6 đúng chỗ; luật 2 giữ 34 → 2 trúng · **32 đúng chỗ nhưng lệch hình**.

## 5. Kết luận
**KHÔNG ĐẠT** — cùng bộ luật, Claude duyệt làm **giảm** F1 ở cả 3 nguồn trên lô này (chỉ RF 0,27 → 0,08).
1. **Luật 8 gạch nhầm 4 / 5 box trúng vết:** người vẽ đánh dấu lỗi trên **vùng sợi tối** (Q20, Q21 bên trái); Claude coi đó là "sợi tối, vân thường". Ở EXP-088 / 089 luật 8 gạch 11 / 11 rác — nay sai trên kiểu ảnh khác → luật 8 **không ổn định**.
2. **32 box giữ "đúng chỗ nhưng lệch hình":** người vẽ box dài theo cả đoạn (Q18, Q19); box máy ngắn nằm trong → IoU < 0,3. Claude duyệt không sửa được hình box.
3. Trên lô này **chỉ RF không duyệt tốt nhất** (F1 0,27); GPT rất kém (0,05).
4. Mẫu nhỏ (11 vết), nhưng là lần thứ 4 Claude duyệt cho kết quả trái chiều (EXP-088 / 089 tốt · EXP-090 / 093 xấu).

## 6. Đánh giá, bài học
- **Đánh giá:** khi cùng bộ luật, kết quả Claude duyệt phụ thuộc mạnh vào kiểu ảnh (sợi tối, cháy sáng, cách người vẽ box). Không đủ ổn định để đưa vào quy trình.
- **Bài học:** luật 8 "vân thường" chưa có tiêu chí đo — bằng mắt Claude không phân biệt được vết trên sợi tối với bóng / vân. Luật cần định nghĩa đo được (pixel) trước khi dùng.
- **Hướng đề xuất:** dừng hướng "Claude nhìn duyệt box"; dùng B3 chỉ RF (EXP-092) làm nháp, nghiệm thu E3 một lần.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 251 — chạy trước, README sau |
