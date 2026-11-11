# Thẻ lớp AutoLine — deposit

Nguồn số mới: `runs\ALN-EXP-067_khoiv2\deposit\ket_qua.json` · vết: Hydro 39 · LineVue 22 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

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
| diện tích tối (sợi²) | 2.744 [0.319–10.934] | 1.667 [0.072–3.983] | — | — | — | chỉ mô tả |
| rộng (sợi) | 3.333 [0.994–5.461] | 2.179 [0.483–4.138] | — | — | — | chỉ mô tả |
| dài (sợi) | 6.121 [2.134–15.891] | 5.724 [0.752–13.514] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | 0.334 [0.173–0.487] | 0.474 [0.391–0.734] | — | — | — | chỉ mô tả |
| vết / box | 0.155 [0.036–0.326] | 0.112 [0.029–0.583] | — | — | — | chỉ mô tả |
| ΔL* (âm = tối) | -28.235 [-50.745–-11.451] | -23.529 [-44.784–-11.412] | 0.397 [0.273–0.524] | 0.272 [0.13–0.391] | RIÊNG LineVue | RIÊNG LineVue |
| C* độ màu | 2.828 [1.331–9.882] | 8.147 [3.725–10.798] | 0.631 [0.515–0.74] | 0.426 [0.213–0.624] | YẾU | YẾU |
| Δa* | 2.0 [0.0–4.4] | 0.0 [-1.9–2.9] | 0.711 [0.608–0.809] | 0.666 [0.464–0.864] | RIÊNG Hydro | RIÊNG Hydro |
| Δb* | -2.0 [-6.6–6.2] | -2.25 [-8.9–1.9] | 0.377 [0.273–0.485] | 0.456 [0.246–0.663] | YẾU | YẾU |
| coh (≤ 1 = phá vân) | 0.922 [0.768–1.018] | 1.01 [0.859–1.491] | 0.131 [0.046–0.231] | 0.302 [0.095–0.521] | RIÊNG Hydro | RIÊNG Hydro |
| cạnh | 1.18 [0.899–1.599] | 1.43 [0.986–2.138] | 0.632 [0.496–0.773] | 0.645 [0.426–0.864] | YẾU | YẾU |
| nhám | 1.151 [0.889–1.452] | 1.162 [0.821–1.547] | 0.584 [0.434–0.735] | 0.598 [0.314–0.834] | KHÔNG DÙNG | KHÔNG DÙNG |
| khối tối | 0.004 [0.0–0.293] | 0.0 [0.0–0.044] | 0.373 [0.24–0.497] | 0.488 [0.361–0.607] | YẾU | YẾU |
| chênh sáng | -10.259 [-34.262–18.934] | 7.043 [-28.434–46.558] | 0.31 [0.179–0.444] | 0.26 [0.107–0.414] | YẾU | YẾU |
| tối lõm | 2.318 [1.017–5.216] | 1.575 [0.851–5.662] | 0.468 [0.344–0.59] | 0.589 [0.438–0.757] | KHÔNG DÙNG | KHÔNG DÙNG |
| sáng nổi | 1.676 [1.0–5.404] | 2.317 [0.864–5.682] | 0.508 [0.384–0.639] | 0.692 [0.467–0.905] | YẾU | YẾU |
| bão hoà | -1.474 [-30.918–22.134] | -10.829 [-34.53–17.427] | 0.496 [0.346–0.642] | 0.698 [0.515–0.87] | YẾU | YẾU |
| bóng mịn | 0.06 [0.018–0.199] | 0.054 [0.014–0.249] | 0.179 [0.08–0.288] | 0.408 [0.207–0.586] | RIÊNG Hydro | RIÊNG Hydro |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|
| diện tích tối (sợi²) | 0.856 | 15 / 24 |
| rộng (sợi) | 0.66 | 15 / 24 |
| dài (sợi) | 0.579 | 15 / 24 |
| tỉ lệ tương phản | 0.704 | 15 / 24 |
| vết / box | 0.886 | 15 / 24 |
| ΔL* (âm = tối) | 0.303 | 15 / 24 |
| C* độ màu | 0.639 | 15 / 24 |
| Δa* | 0.64 | 15 / 24 |
| Δb* | 0.494 | 15 / 24 |
| coh (≤ 1 = phá vân) | 0.361 | 15 / 24 |
| cạnh | 0.286 | 15 / 24 |
| nhám | 0.375 | 15 / 24 |
| khối tối | 0.588 | 15 / 24 |
| chênh sáng | 0.222 | 15 / 24 |
| tối lõm | 0.653 | 15 / 24 |
| sáng nổi | 0.358 | 15 / 24 |
| bão hoà | 0.644 | 15 / 24 |
| bóng mịn | 0.389 | 15 / 24 |

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 117,
  "box": 120,
  "a_vet_tren_box_trung_vi": 0.1518,
  "c_vet_toi_ro_ngoai_box_trung_vi": 67.0,
  "c_vet_ngoai_box_to_trung_vi": 29.0,
  "d_box_khong_vet_ro": 0.0,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 56,
  "box": 56,
  "a_vet_tren_box_trung_vi": 0.1169,
  "c_vet_toi_ro_ngoai_box_trung_vi": 19.0,
  "c_vet_ngoai_box_to_trung_vi": 4.0,
  "d_box_khong_vet_ro": 0.0,
  "khung_co_bong": 11
 }
}
```
