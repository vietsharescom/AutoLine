# ALN-EXP-084 — Claude tự dò bề mặt cáp bằng pixel + bảng đặc tính (không GPT, không RF) — lô mẫu pilot
ID: ALN-EXP-084 | Version: v0.1 | Status: DONE — chạy theo QĐ 242 (Andy "claude tự làm cho tôi lô mẫu trên pilot tôi xem") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 242) / 161 / 201 / 238 · CA-044 · [EXP-081](../ALN-EXP-081_20261111_AP_BANG_TIEU_CHUAN_VAO_B0/README.md) · bảng [tieu_chuan_ky_thuat.yaml](../../configs/tieu_chuan_ky_thuat.yaml) · ALN-258 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [do_pixel.py](do_pixel.py) | Kết quả: [ket_qua_v1.json](ket_qua_v1.json) · [ket_qua_v2.json](ket_qua_v2.json) · `runs/ALN-EXP-084/`
Loại: bộ dò luật pixel, chạy offline | Train? KHÔNG · GPT / RF / API? KHÔNG · E3? KHÔNG · 0 USD
⚠️ Chạy trước, README sau (QĐ 242). v2 được thêm **sau khi xem hình v1** (thấy rãnh giữa sợi bị bắt nhầm), không chỉnh theo số chấm.

## 1. Mục đích
Andy: *"claude tự detect bề mặt cáp biết được pixel trên cáp từng đốm nhỏ là gì? mold hay scratch … claude tự làm cho tôi lô mẫu trên pilot tôi xem"*. Kiểm xem chỉ với pixel ảnh + số trong bảng đặc tính, máy có tự tìm và gọi đúng tên đốm (scratch · deposit · crushed · mốc / bụi) không.

## 2. Cách làm
1. Dải cáp = mask có sẵn (EXP-019), co vào 0,25 sợi để bỏ mép (Claude chọn).
2. Nền: **v1** trung vị cửa sổ vuông 1 sợi · **v2** trung vị dọc hướng sợi (dài 2 sợi; hướng đo bằng tensor cấu trúc).
3. Đốm = vùng lệch so với nền ≥ 0,30 (T2-S15), nối mảnh cách ≤ 0,1 sợi (Claude chọn), cạnh dài ≥ 0,15 sợi (T2-S15).
4. Mỗi đốm → box → gắn lớp theo đúng cây quyết định EXP-081 (T2-S15 · T2-G12 · T2-01 · T2-B1 · T2-03 · T2-S16). Đốm "không thấy vết" / "sát ngưỡng" bỏ.
5. Chấm với nhãn pilot chỉ để báo số: box @IoU 0,3 không xét lớp; lớp của box trúng.

## 3. Dữ liệu
pilot T11 23 ảnh có mask, 76 vết người vẽ (scratch 35 · crushed 32 · deposit 8 · welded 1).

## 4. Kết quả (V0)
| Bản | Box máy / ảnh | TP | FP | FN | P | R | F1 @0,3 | Lớp đúng / TP |
|---|---|---|---|---|---|---|---|---|
| v1 nền vuông | 25,9 | 12 | 584 | 64 | 0,02 | 0,16 | 0,04 | 10 / 12 |
| v2 nền dọc sợi | 42,3 | 13 | 959 | 63 | 0,01 | 0,17 | 0,03 | 9 / 13 |
| *so: B0 (GPT ∪ RF)* | *5,7* | *41,5* | *85,5* | *34,5* | *0,33* | *0,55* | *0,41* | — |
| *so: chỉ RF (EXP-082)* | *4,3* | *37* | *58,5* | *39* | *0,39* | *0,49* | *0,43* | — |
Máy gọi tên (v1): scratch 222 · crushed 273 · mốc / bụi 90 · deposit 11 box.

![lô mẫu v1 trang 1](figs/lo_mau_v1_1.png)
![lô mẫu v2 trang 1](figs/lo_mau_v2_1.png)
Màu: xanh dương = scratch · cam = deposit · tím = crushed · xanh lá = mốc / bụi · trắng = người vẽ. Trang khác: v1 [2](figs/lo_mau_v1_2.png) · [3](figs/lo_mau_v1_3.png) · [4](figs/lo_mau_v1_4.png) ‖ v2 [2](figs/lo_mau_v2_2.png) · [3](figs/lo_mau_v2_3.png) · [4](figs/lo_mau_v2_4.png).

## 5. Kết luận
**KHÔNG ĐẠT** — bộ dò pixel theo bảng không dùng được: F1 0,03–0,04, kém B0 10 lần; 26–42 box / ảnh, gần như toàn box sai.
1. **Vân cáp bình thường bị bắt nhầm thành vết:** rãnh tối giữa các sợi và vệt sáng phản xạ đều lệch so với nền ≥ 0,30, nối liền thành box "scratch" dài cả cáp. Lấy nền dọc hướng sợi (v2) không chữa được, còn tăng thêm đốm nhỏ.
2. **Gọi tên đúng khi đã trúng vết:** 10 / 12 (v1) — nhưng chỉ trúng 12–13 / 76 vết, nên con số này không có ý nghĩa thống kê.
3. **Vì sao:** các ngưỡng trong bảng được đo **bên trong box chuyên gia** (vết ↔ vành nền quanh vết). Quét cả dải cáp thì gặp mọi loại vân, bóng, mép sợi — bảng không có ngưỡng nào tách được chúng với vết. Cùng nguyên nhân như EXP-079 / 081 (QĐ 238).

## 6. Đánh giá, bài học
- **Đánh giá:** chưa thể "chỉ bằng pixel + bảng" tìm và gọi tên từng đốm trên cáp. Bảng dùng được để **mô tả / kiểm** vết đã có box (cờ trên box), không dùng được làm **bộ dò** quét cả ảnh.
- **Bài học:** muốn máy tự tìm đốm cần mô hình học vân cáp (vd. RF-DETR đã train, hoặc phát hiện bất thường học từ ảnh cáp sạch), không phải ngưỡng lệch sáng.
- Dừng hướng này, không chỉnh ngưỡng tiếp (tránh lặp CA-044).

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 242 — v1 + v2 chạy trước, README sau |
