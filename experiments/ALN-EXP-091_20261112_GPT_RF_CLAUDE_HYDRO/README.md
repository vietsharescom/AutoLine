# ALN-EXP-091 — Hydro: cùng lúc GPT + RF tìm box, Claude áp bộ luật duyệt (lô nhỏ 5 khung E1)
ID: ALN-EXP-091 | Version: v0.1 | Status: DONE — chạy theo QĐ 249 (Andy "thử nghiệm cùng lúc gpt claude rf áp dụng rule cho data hydro") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 249) / 161 / 201 · [EXP-090](../ALN-EXP-090_20261112_GPT_RF_CLAUDE_CUNG_LUC/README.md) · [EXP-019](../ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) (GPT Hydro đã lưu) · ALN-265 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [chuan_bi.py](chuan_bi.py) · [cham.py](cham.py) | Quyết định: [quyet_dinh_claude.json](quyet_dinh_claude.json) (sha256 `4f63c283…7f2e`) | Kết quả: [ket_qua.json](ket_qua.json)
Loại: Claude nhìn bằng Read trong phiên | GPT gọi mới? KHÔNG (dùng goi_hy.jsonl EXP-019) · RF GPU máy · train? KHÔNG · E3? KHÔNG · 0 USD
⚠️ Chạy trước, README sau (QĐ 249). ⚠️ RF p23_hydro1 khởi tạo từ model Auto_Label đã train trên Hydro — có thể đã học các khung này.

## 1. Mục đích
Như EXP-090 nhưng trên dữ liệu Hydro (chuẩn chuyên gia): GPT + RF đề xuất box, Claude duyệt bằng bộ luật đã sửa (bỏ luật 9, khi trùng giữ box to hơn).

## 2. Cách làm
1. [chuan_bi.py](chuan_bi.py): 5 khung Hydro E1 nhóm "chua_xem" có ≥ 1 box GPT, chọn bằng seed 20261112. GPT = v2.2 zoom ×1 đã lưu (EXP-019). RF p23_hydro1_s0 chạy theo ô trên dải cáp (mask nền xanh), NMS → gate 0,3 · IoMin 0,5 · top-7 → dải cáp giãn 8 px → gộp vết dài khe 0,5 × 33 px. Ứng viên = hợp box cuối B0 (GPT ∪ RF) + chỉ RF, nguồn g / r / b. Không vẽ nhãn.
2. Claude quyết giữ / gạch, ghi vào [quyet_dinh_claude.json](quyet_dinh_claude.json) trước khi chấm.
3. [cham.py](cham.py): IoU 0,5 số chính (Hydro, QĐ 161) + 0,3.

## 3. Dữ liệu
5 khung Hydro E1 (cáp 1–3): 6 vết chuyên gia (crushed 2 · broken 2 · deposit 1 · spaced 1). RF thô 141–235 box / khung nhưng sau gate 0,3 chỉ còn 4 box ở 1 khung. 12 ứng viên (g 8 · r 3 · b 1).

## 4. Kết quả (V0)
![so sánh](figs/so_sanh.png)
Xanh = Claude giữ · đỏ = Claude gạch · trắng = chuyên gia (kèm lớp).

**Quyết định trên 12 ứng viên:** gạch 3 (2 rác · 1 đúng chỗ vết) · giữ 9 (1 trúng @0,5 · 1 trúng @0,3 · 3 đúng chỗ · **4 rác**).
| Cách (6 vết) | Box | TP | FP | FN | P | R | F1 @0,5 | F1 @0,3 | Thao tác / khung @0,5 |
|---|---|---|---|---|---|---|---|---|---|
| B0 (GPT ∪ RF) | 9 | 1 | 8 | 5 | 0,11 | 0,17 | **0,13** | 0,13 | 2,2 |
| Chỉ RF ⚠️ | 4 | 0 | 4 | 6 | 0 | 0 | 0 | 0,20 | 1,6 |
| **GPT + RF + Claude** | 9 | 1 | 8 | 5 | 0,11 | 0,17 | **0,13** | **0,27** | 2,0 |

## 5. Kết luận
**KHÔNG ĐẠT** — trên Hydro, Claude duyệt không cải thiện số chính (F1 @0,5 0,13 = B0).
1. **Ở IoU 0,3 có lợi** (0,13 → 0,27) — do giữ thêm box RF C2r trúng crushed (C02_B02) mà B0 bỏ khi gộp U2.
2. **Claude nhầm trên Hydro:** C03_A02 cáp mòn nặng toàn bộ — 3 box GPT Claude giữ (1 "cao") đều rác; vết chuyên gia (broken) nằm chỗ khác. Mặt cáp Hydro trầy khắp nơi nên "thấy vết rõ" không đủ để biết đâu là vết chuyên gia ghi.
3. **Box lệch quy ước:** crushed C01_B03 và spaced C02_A01 — box giữ có tâm đúng vết nhưng IoU < 0,5 (box GPT hẹp hơn / to hơn box chuyên gia).
4. **RF gần như không ra box trên Hydro** sau gate 0,3 (model đã tinh chỉnh trên pilot LineVue) — cảnh báo "đã học Hydro" không làm số RF đẹp lên.
5. Mẫu rất nhỏ (6 vết).

## 6. Đánh giá, bài học
- **Đánh giá:** vai người kiểm của Claude có ích trên LineVue (EXP-088 / 089) nhưng chưa thấy trên Hydro: bề mặt Hydro nhiều vết thật mà chuyên gia không ghi (chỉ ghi vết chính), nên luật "vết thấy rõ → giữ" không đủ.
- **Bài học:** Hydro cần IoU 0,5 và quy ước box chuyên gia (box rất to theo vết chính) — luật duyệt phải theo quy ước đó.
- Qua EXP-088…091 (4 lô 5 ảnh): kết quả dao động mạnh theo lô; cần một lô lớn trước khi đưa "Claude duyệt" vào quy trình.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 249 — chạy trước, README sau |
