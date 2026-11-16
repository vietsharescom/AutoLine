# ALN-EXP-138 — Báo cáo: gọi lớp LineVue bằng khối pixel ↔ box · so với GPT
ID: ALN-EXP-138-BC | Version: v1.0 | Status: DONE (EXPLORATORY) | Date: 2026-11-16
Owner: Andy Phan | Author: Claude | Kế hoạch: [README](README.md) (QĐ 349, v1.1 Andy Tin #1869) · TASK v0.2 T32d
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) sheet 9 `exp118_cong_lop` · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
**0 USD · không gọi GPT** · máy: Qwen3-VL 2B + SAM 3 (mask dải cáp, cục bộ) · `nen_theo_soi_v3` (khối) · DINOv2 + 17 chỉ tiêu · logistic bỏ-1-video

## 1. Tóm tắt
| Câu hỏi | Kết quả |
|---|---|
| Đo trên khối pixel có hơn đo cả box? | **Ngang** (C3 -0.014, KTC chứa 0). Khối giúp ABRASION (C2 0.587 → 0.651); không dùng được cho SCRATCH mảnh (42 % không ra khối) |
| Máy so với GPT (216 box chung) | **Máy 0.687 ↔ GPT 0.47** macro-F1 · GPT chỉ hơn SCRATCH · DEPOSIT máy 0,65–0,74 ↔ GPT ≤ 0,22 |

## 2. Dữ liệu
345 box LineVue (registry `exp118_cong_lop`): **box do máy đặt** (219 GPT RPT-026 / 030 · 4 EXP-045 · 122 RF-DETR ALN-282), **lớp Andy gán** (nhóm v5 · tấm chấm 14/11). Đọc được 343 (2 lỗi đo). 122 ảnh là ảnh cắt trong `Andy1011/` (registry ghi tên gốc nhưng sha + box của ảnh cắt).

## 3. Kết quả
![tấm khối](figs/tam_khoi_30_box.jpg)
*Khối pixel (đỏ) trên 30 box — Claude tự kiểm: khối nằm trên vết.*

![máy ↔ GPT](figs/H1_may_vs_gpt.png)

![BOX ↔ KHỐI](figs/H2_box_vs_khoi.png)

Bảng số đầy đủ: [README §10](README.md).

## 4. Nhận định
1. Máy không GPT gọi lớp tốt hơn GPT trên chính dữ liệu khách (+0,2), cùng kết luận với Hydro (EXP-137).
2. Khối pixel đúng chỗ nhưng không làm số cao hơn — vùng đo không phải nút thắt chính ở bộ box này; nút thắt là ABRASION ↔ DEPOSIT ↔ SCRATCH chồng đặc trưng.
3. Đề xuất ô 17: SCRATCH tin GPT tên tự do hoặc máy (cả hai ~0,9) · DEPOSIT tin máy · ABRASION máy C2 khối (0,75 trên 24 box — ít mẫu).

## 5. Giới hạn
DEPOSIT / ABRASION chỉ ~24 box trong tập chung với GPT · nhãn 1 người · 1 khách · box nguồn LVL chờ Andy quyết (Tin #1872).

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-16 | Tạo |
