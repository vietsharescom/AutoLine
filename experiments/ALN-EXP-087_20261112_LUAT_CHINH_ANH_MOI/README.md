# ALN-EXP-087 — Luật v2 (Claude nhìn ảnh + bảng, ngưỡng đã chỉnh) trên 5 ảnh pilot mới
ID: ALN-EXP-087 | Version: v0.1 | Status: DONE — chạy theo QĐ 245 (Andy "đồng ý làm") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 245) / 94 / 161 / 201 · [EXP-086 §4b–4c](../ALN-EXP-086_20261112_CLAUDE_NHIN_ANH_AP_DAC_TINH/README.md) · ALN-261 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Luật: [luat_ap_dung_v2.md](luat_ap_dung_v2.md) (ghi trước khi nhìn) | Code: [chuan_bi.py](chuan_bi.py) · [cham.py](cham.py) | Box: [box_claude.json](box_claude.json) (sha256 `845fe2bf…5bb2`) | Kết quả: [ket_qua.json](ket_qua.json)
Loại: Claude nhìn bằng Read trong phiên | API? KHÔNG · train? KHÔNG · E3? KHÔNG · 0 USD
⚠️ Chạy trước, README sau (QĐ 245).

## 1. Mục đích
EXP-086 §4c: chỉnh luật trên chính lô cũ cho F1 0,13 → 0,24 (lạc quan). Kiểm trên 5 ảnh Claude chưa thấy nhãn xem luật chỉnh có thật sự giúp không.

## 2. Cách làm
Luật v2 ([luat_ap_dung_v2.md](luat_ap_dung_v2.md)): bỏ ngưỡng 0,25 sợi cho bề ngang vạch · box scratch rộng ≥ 0,34 sợi · box crushed dài ≥ 2,3 × rộng ~0,6 sợi · còn lại như EXP-086. Ảnh lưới + thước 1 sợi; box khoá sha trước khi chấm; chấm như EXP-085 / 086.

## 3. Dữ liệu
pilot P18, P20, P21, P22, P23 (đã kiểm thuộc 23 ảnh có chấm): 7 vết (crushed 4 · scratch 3). P18, P20 không có vết.

## 4. Kết quả (V0)
![so sánh](figs/so_sanh.png)
Đỏ = Claude · trắng = người vẽ · xanh = chỉ RF (seed 0).

| Cách (5 ảnh, 7 vết) | Box | TP | FP | FN | P | R | F1 @0,3 | Thao tác / ảnh | Box tâm trong vết |
|---|---|---|---|---|---|---|---|---|---|
| **Claude + luật v2** | 17 | **0** | 17 | 7 | 0 | 0 | **0** | 4,6 | 1 / 17 |
| B0 | 25,5 | 4 | 21,5 | 3 | 0,16 | 0,57 | 0,25 | 4,6 | — |
| Chỉ RF | 20 | 5 | 15 | 2 | 0,25 | 0,71 | **0,37** | **3,3** | — |

## 5. Kết luận
**KHÔNG ĐẠT** — 0 / 17 box trúng.
1. **Bỏ ngưỡng 0,25 sợi làm Claude vẽ vân thường thành vết:** P18 và P20 không có vết nào nhưng Claude vẽ 7 box (vạch sáng phản xạ, gạch tối nhỏ). Luật 1 cũ chặn được loại này — chỉ là chặn quá tay ở EXP-086.
2. **Vết thật bị sót:** người vẽ ở P21 / P22 là box dài theo mép khe sợi (trắng, gần hết chiều cao), Claude không nhận ra đó là lỗi.
3. Phần tăng ở EXP-086 §4c (0,13 → 0,24) là **lạc quan do chỉnh trên chính lô** — trên ảnh mới không giữ được.

## 6. Đánh giá, bài học
- **Đánh giá:** Claude nhìn ảnh (có hay không có bảng, ngưỡng nào) đều không bằng RF-DETR trên LineVue: EXP-085 F1 0,26 · EXP-086 0,13 · EXP-087 0. Ngưỡng chặt → sót vết; ngưỡng lỏng → vẽ vân thường. Điểm khó thật là **phân biệt vết với vân / phản xạ của cáp** và **quy ước vẽ box của LineVue** — hai thứ RF học được từ nhãn.
- **Bài học:** chỉnh luật theo kết quả của chính lô cho số lạc quan; phải luôn kiểm trên ảnh mới (đã làm ở đây).
- Dừng hướng "Claude nhìn ảnh để detect". Vai Claude: code, kiểm hình, hồ sơ.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 245 — chạy trước, README sau |
