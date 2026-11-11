# Thẻ lớp AutoLine — deposit

Nguồn số mới: `runs\ALN-EXP-067_khoiv3\deposit\ket_qua.json` · vết: Hydro 39 · LineVue 20 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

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
| diện tích tối (sợi²) | 10.332 [1.163–30.255] | 6.301 [0.43–16.688] | — | — | — | chỉ mô tả |
| rộng (sợi) | 3.061 [1.091–5.182] | 1.973 [0.59–4.115] | — | — | — | chỉ mô tả |
| dài (sợi) | 6.061 [2.255–15.728] | 5.924 [1.048–13.713] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | 0.183 [0.13–0.294] | 0.275 [0.199–0.523] | — | — | — | chỉ mô tả |
| vết / box | 0.507 [0.256–0.701] | 0.459 [0.162–0.811] | — | — | — | chỉ mô tả |
| ΔL* (âm = tối) | -29.02 [-49.569–-10.432] | -22.941 [-41.451–-12.02] | 0.403 [0.27–0.534] | 0.231 [0.099–0.347] | RIÊNG LineVue | RIÊNG LineVue |
| C* độ màu | 2.828 [1.248–13.522] | 8.273 [4.347–11.193] | 0.617 [0.5–0.73] | 0.393 [0.198–0.603] | YẾU | YẾU |
| Δa* | 2.0 [0.0–6.0] | 0.0 [-2.0–3.1] | 0.679 [0.575–0.773] | 0.649 [0.483–0.818] | YẾU | YẾU |
| Δb* | -2.0 [-5.7–9.4] | -2.25 [-8.2–2.0] | 0.411 [0.302–0.515] | 0.463 [0.248–0.682] | KHÔNG DÙNG | KHÔNG DÙNG |
| coh (≤ 1 = phá vân) | 0.935 [0.738–1.061] | 1.009 [0.836–1.644] | 0.2 [0.09–0.326] | 0.256 [0.025–0.521] | RIÊNG Hydro | RIÊNG Hydro |
| cạnh | 1.107 [0.863–1.591] | 1.434 [0.962–2.062] | 0.529 [0.396–0.673] | 0.719 [0.512–0.926] | YẾU | YẾU |
| nhám | 1.094 [0.869–1.524] | 1.18 [0.796–1.509] | 0.514 [0.36–0.664] | 0.587 [0.331–0.818] | KHÔNG DÙNG | KHÔNG DÙNG |
| khối tối | 0.009 [0.0–0.265] | 0.0 [0.0–0.074] | 0.396 [0.259–0.518] | 0.525 [0.467–0.628] | YẾU | YẾU |
| chênh sáng | -10.389 [-42.879–20.898] | 4.401 [-34.722–47.649] | 0.308 [0.175–0.458] | 0.264 [0.091–0.413] | YẾU | YẾU |
| tối lõm | 2.636 [1.007–5.432] | 1.506 [0.822–5.338] | 0.485 [0.352–0.619] | 0.669 [0.537–0.826] | YẾU | YẾU |
| sáng nổi | 1.667 [0.873–4.114] | 1.905 [0.867–5.39] | 0.479 [0.354–0.609] | 0.669 [0.438–0.893] | YẾU | YẾU |
| bão hoà | 0.981 [-30.832–22.565] | -12.017 [-29.814–23.364] | 0.56 [0.409–0.704] | 0.702 [0.471–0.926] | YẾU | YẾU |
| bóng mịn | 0.055 [0.015–0.249] | 0.048 [0.003–0.231] | 0.233 [0.124–0.358] | 0.463 [0.322–0.57] | RIÊNG Hydro | RIÊNG Hydro |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|
| diện tích tối (sợi²) | 0.697 | 15 / 24 |
| rộng (sợi) | 0.653 | 15 / 24 |
| dài (sợi) | 0.578 | 15 / 24 |
| tỉ lệ tương phản | 0.787 | 15 / 24 |
| vết / box | 0.842 | 15 / 24 |
| ΔL* (âm = tối) | 0.375 | 13 / 24 |
| C* độ màu | 0.635 | 13 / 24 |
| Δa* | 0.667 | 13 / 24 |
| Δb* | 0.535 | 13 / 24 |
| coh (≤ 1 = phá vân) | 0.45 | 15 / 24 |
| cạnh | 0.293 | 15 / 24 |
| nhám | 0.353 | 15 / 24 |
| khối tối | 0.569 | 15 / 24 |
| chênh sáng | 0.208 | 15 / 24 |
| tối lõm | 0.633 | 15 / 24 |
| sáng nổi | 0.308 | 15 / 24 |
| bão hoà | 0.667 | 15 / 24 |
| bóng mịn | 0.375 | 15 / 24 |

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 117,
  "box": 120,
  "a_vet_tren_box_trung_vi": 0.4969,
  "c_vet_toi_ro_ngoai_box_trung_vi": 67.0,
  "c_vet_ngoai_box_to_trung_vi": 29.0,
  "d_box_khong_vet_ro": 0.008,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 52,
  "box": 52,
  "a_vet_tren_box_trung_vi": 0.4653,
  "c_vet_toi_ro_ngoai_box_trung_vi": 19.0,
  "c_vet_ngoai_box_to_trung_vi": 4.0,
  "d_box_khong_vet_ro": 0.019,
  "khung_co_bong": 11
 }
}
```
