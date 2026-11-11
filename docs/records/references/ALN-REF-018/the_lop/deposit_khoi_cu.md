# Thẻ lớp AutoLine — deposit

Nguồn số mới: `runs\ALN-EXP-067\deposit\ket_qua.json` · vết: Hydro 39 · LineVue 22 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

## A. Số CŨ (cách đo cũ — chỉ đối chiếu, không phải chuẩn)

| Dòng | Tên | Thông số cũ |
|---|---|---|
| T2-03 | deposit — vật bám | ngang 1,13 (0,34–3,52) · dài 2,94 (0,8–10,2) · dài/rộng 2,3 |
| T2-S10 | DEPOSIT — đặc trưng nhận dạng (thước riêng, đo lại sau CA-041), PHỦ LineVue + Hydro | DỮ LIỆU — LineVue ALN-DS-003 deposit nhóm Andy 29 box (experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv) ‖ Hydro ALN-DS-002 data/raw/cableinspect_ad/cable_1|2|3.json deposit 610 box. Thước 1,17 × 3,07 sợi, cửa sổ trong box tại chỗ TỐI nhất, cùng cỡ 33 px / sợi. LV trung vị (p10–p90): tối hơn vành −25,4 (−38,8 … +9,2) · bão hoà màu +10,4 (−5,0 … +46,2) · sáng nổ |
| T2-S13 | DEPOSIT — chuẩn MỨC: cỡ (S1 Hydro) vs độ cao / dày (H-05 Andy) | DỮ LIỆU — Hydro ALN-DS-002 data/raw/cableinspect_ad/cable_1|2|3.json deposit: 610 box · 39 vết (anomaly_id; đa số khung 27 light · 12 important) · 10 % khung lệch mức vết ‖ LineVue ALN-DS-003 deposit nhóm Andy 29 box (experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv). Đo cả box. Cỡ: cạnh ngắn light 2,67 / important 3,48 sợi · cạnh dài 5,73 / 6,34 ‖ Chênh tối −4 |
| T2-S16 | DEPOSIT ↔ MỐC / BỤI ĐEN (cảnh báo, chưa có tên lớp) — QĐ 219 | Deposit LineVue (27): vết tối lớn nhất 0,074 sợi² · rộng 0,30 · dài 0,73 sợi · ΔL* −35 · C* 6,3 ‖ Mốc / bụi đen (18): 0,007 sợi² · rộng 0,05 (≈ 3 px) · dài 0,24 sợi · ΔL* −26 · C* 12,2 ‖ Deposit Hydro (111, kể cả cháy đen overheat): ΔL* −31 · C* 3,2 · Δa* +2 |
| T2-S17 | WELDED (kim loại CHẢY) ↔ DEPOSIT (kể cả overheat CHƯA chảy) — QĐ 220 | Trung vị coh: welded Hydro 0,71 · deposit Hydro 0,92 · welded LineVue (4) 0,75 · deposit LineVue gốc 0,97 · deposit LineVue overheat (32, từ welded v1) 1,03 ‖ cạnh 1,50 / 1,12 / 2,14 / 1,21 / 1,32 · nhám 1,34 / 1,08 / 1,61 / 1,06 / 1,20 ‖ deposit LV overheat: sáng hơn (ΔL* −22 vs gốc −35), dài 8,6 sợi |

## B. Số MỚI — vết pixel, cùng thước 2 bộ

| Đặc tính | Hydro trung vị [p10–p90] | LineVue trung vị [p10–p90] | AUC vết ↔ nền Hydro | AUC LineVue | Kết luận EXP | **Kết luận AutoLine** |
|---|---|---|---|---|---|---|
| diện tích tối (sợi²) | 0.197 [0.05–0.927] | 0.291 [0.034–0.686] | — | — | — | chỉ mô tả |
| rộng (sợi) | 0.667 [0.279–2.176] | 1.111 [0.188–2.294] | — | — | — | chỉ mô tả |
| dài (sợi) | 1.258 [0.594–3.521] | 2.433 [0.519–5.129] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | 0.368 [0.323–0.435] | 0.41 [0.363–0.624] | — | — | — | chỉ mô tả |
| vết / box | 0.014 [0.002–0.058] | 0.017 [0.004–0.124] | — | — | — | chỉ mô tả |
| ΔL* (âm = tối) | -27.647 [-49.804–-15.294] | -32.941 [-45.569–-16.0] | 0.401 [0.287–0.525] | 0.253 [0.069–0.431] | YẾU | YẾU |
| C* độ màu | 3.637 [1.707–14.047] | 8.602 [4.143–11.402] | 0.685 [0.558–0.804] | 0.403 [0.194–0.632] | YẾU | YẾU |
| Δa* | 2.0 [0.0–5.0] | 0.5 [-1.0–3.0] | 0.723 [0.616–0.83] | 0.625 [0.444–0.799] | RIÊNG Hydro | RIÊNG Hydro · lệch 2 bộ |
| Δb* | -1.0 [-4.5–9.5] | 0.0 [-5.2–2.4] | 0.406 [0.298–0.517] | 0.465 [0.26–0.656] | KHÔNG DÙNG | KHÔNG DÙNG |
| coh (≤ 1 = phá vân) | 0.875 [0.695–1.026] | 0.982 [0.855–1.028] | 0.17 [0.071–0.287] | 0.255 [0.051–0.49] | RIÊNG Hydro | RIÊNG Hydro |
| cạnh | 1.154 [0.923–1.393] | 1.102 [0.863–1.607] | 0.662 [0.538–0.785] | 0.551 [0.367–0.786] | YẾU | YẾU |
| nhám | 1.117 [0.936–1.368] | 1.016 [0.792–1.451] | 0.724 [0.592–0.854] | 0.449 [0.224–0.679] | YẾU | YẾU |
| khối tối | 0.004 [0.0–0.107] | 0.0 [0.0–0.097] | 0.357 [0.236–0.486] | 0.536 [0.403–0.686] | YẾU | YẾU |
| chênh sáng | -8.861 [-30.644–9.849] | -8.482 [-20.741–11.491] | 0.202 [0.083–0.335] | 0.24 [0.087–0.454] | RIÊNG Hydro | RIÊNG Hydro |
| tối lõm | 2.067 [1.259–3.897] | 1.911 [0.855–5.533] | 0.389 [0.246–0.519] | 0.571 [0.388–0.755] | YẾU | YẾU |
| sáng nổi | 1.314 [0.994–2.244] | 1.765 [0.871–2.295] | 0.279 [0.154–0.411] | 0.531 [0.281–0.781] | YẾU | YẾU |
| bão hoà | 3.904 [-8.163–21.46] | -1.689 [-11.562–17.465] | 0.73 [0.597–0.854] | 0.658 [0.49–0.827] | YẾU | YẾU |
| bóng mịn | 0.061 [0.01–0.127] | 0.071 [0.007–0.223] | 0.161 [0.067–0.27] | 0.429 [0.25–0.625] | RIÊNG Hydro | RIÊNG Hydro |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|
| diện tích tối (sợi²) | 0.818 | 15 / 22 |
| rộng (sợi) | 0.795 | 15 / 22 |
| dài (sợi) | 0.756 | 15 / 22 |
| tỉ lệ tương phản | 0.568 | 15 / 22 |
| vết / box | 0.712 | 15 / 22 |
| ΔL* (âm = tối) | 0.502 | 14 / 22 |
| C* độ màu | 0.654 | 14 / 22 |
| Δa* | 0.581 | 14 / 22 |
| Δb* | 0.614 | 14 / 22 |
| coh (≤ 1 = phá vân) | 0.288 | 15 / 22 |
| cạnh | 0.309 | 15 / 22 |
| nhám | 0.332 | 15 / 22 |
| khối tối | 0.315 | 15 / 22 |
| chênh sáng | 0.345 | 15 / 22 |
| tối lõm | 0.312 | 15 / 22 |
| sáng nổi | 0.418 | 15 / 22 |
| bão hoà | 0.591 | 15 / 22 |
| bóng mịn | 0.38 | 15 / 22 |

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 117,
  "box": 120,
  "a_vet_tren_box_trung_vi": 0.0102,
  "c_vet_toi_ro_ngoai_box_trung_vi": 67.0,
  "c_vet_ngoai_box_to_trung_vi": 29.0,
  "d_box_khong_vet_ro": 0.108,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 54,
  "box": 54,
  "a_vet_tren_box_trung_vi": 0.0173,
  "c_vet_toi_ro_ngoai_box_trung_vi": 19.0,
  "c_vet_ngoai_box_to_trung_vi": 4.0,
  "d_box_khong_vet_ro": 0.074,
  "khung_co_bong": 10
 }
}
```
