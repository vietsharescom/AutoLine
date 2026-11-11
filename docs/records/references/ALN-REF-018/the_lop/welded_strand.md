# Thẻ lớp AutoLine — welded strand

Nguồn số mới: `runs\ALN-EXP-067_khoiv3\welded_strand\ket_qua.json` · vết: Hydro 17 · LineVue 2 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

## A. Số CŨ (cách đo cũ — chỉ đối chiếu, không phải chuẩn)

| Dòng | Tên | Thông số cũ |
|---|---|---|
| T2-04 | welded strand — chảy hàn | 1 mẫu LineVue: 1,29 × 4,35 sợi |
| T2-S11 | WELDED — đặc trưng (thước riêng, đo lại sau CA-041), LineVue vs Hydro | DỮ LIỆU — LineVue ALN-DS-003 welded_strand nhóm Andy 36 box (experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv) ‖ Hydro ALN-DS-002 data/raw/cableinspect_ad/cable_1|2|3.json welded strand 288 box. Thước 2,86 × 7,95 sợi, cửa sổ trong box tại chỗ chi tiết nhất, cùng cỡ 33 px / sợi. LV trung vị: cạnh 1,42 (1,12–1,81) · nhám 1,23 (1,02–1,61) · bão hoà −5,7 · vân 1,00 |
| T2-S17 | WELDED (kim loại CHẢY) ↔ DEPOSIT (kể cả overheat CHƯA chảy) — QĐ 220 | Trung vị coh: welded Hydro 0,71 · deposit Hydro 0,92 · welded LineVue (4) 0,75 · deposit LineVue gốc 0,97 · deposit LineVue overheat (32, từ welded v1) 1,03 ‖ cạnh 1,50 / 1,12 / 2,14 / 1,21 / 1,32 · nhám 1,34 / 1,08 / 1,61 / 1,06 / 1,20 ‖ deposit LV overheat: sáng hơn (ΔL* −22 vs gốc −35), dài 8,6 sợi |

## B. Số MỚI — vết pixel, cùng thước 2 bộ

| Đặc tính | Hydro trung vị [p10–p90] | LineVue trung vị [p10–p90] | AUC vết ↔ nền Hydro | AUC LineVue | Kết luận EXP | **Kết luận AutoLine** |
|---|---|---|---|---|---|---|
| diện tích tối (sợi²) | 8.635 [5.337–14.345] | 2.466 [2.281–2.65] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| rộng (sợi) | 3.061 [2.055–3.812] | 1.166 [1.151–1.181] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| dài (sợi) | 4.939 [3.8–5.812] | 3.891 [3.133–4.648] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | 0.267 [0.221–0.312] | 0.333 [0.332–0.333] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| vết / box | 0.605 [0.473–0.74] | 0.411 [0.386–0.435] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| ΔL* (âm = tối) | -34.51 [-50.509–-29.49] | -28.823 [-39.176–-18.47] | 0.074 [0.0–0.197] | — | THIẾU | chỉ mô tả |
| C* độ màu | 2.828 [1.766–3.861] | 10.084 [8.286–11.882] | 0.666 [0.541–0.789] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| Δa* | 2.0 [1.0–4.0] | 0.25 [0.05–0.45] | 0.903 [0.854–0.958] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| Δb* | -2.0 [-5.0–-0.6] | 0.75 [-3.05–4.55] | 0.118 [0.024–0.23] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| coh (≤ 1 = phá vân) | 0.674 [0.549–0.782] | 0.711 [0.52–0.901] | 0.0 [0.0–0.0] | — | THIẾU | chỉ mô tả |
| cạnh | 1.627 [1.165–1.817] | 2.282 [1.606–2.958] | 0.955 [0.851–1.0] | — | THIẾU | chỉ mô tả |
| nhám | 1.394 [1.066–1.558] | 1.619 [1.386–1.851] | 0.905 [0.753–1.0] | — | THIẾU | chỉ mô tả |
| khối tối | 0.03 [0.0–0.171] | 0.056 [0.011–0.101] | 0.531 [0.337–0.737] | — | THIẾU | chỉ mô tả |
| chênh sáng | 1.958 [-13.155–17.809] | -0.555 [-15.1–13.99] | 0.484 [0.273–0.685] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| tối lõm | 3.391 [1.454–6.175] | 3.239 [1.329–5.148] | 0.592 [0.419–0.772] | — | THIẾU | chỉ mô tả |
| sáng nổi | 2.667 [1.667–5.637] | 1.256 [1.162–1.35] | 0.869 [0.74–0.983] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| bão hoà | -12.126 [-28.809–2.491] | -2.059 [-11.885–7.766] | 0.239 [0.073–0.422] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| bóng mịn | 0.064 [0.028–0.12] | 0.041 [0.019–0.063] | 0.052 [0.0–0.156] | — | THIẾU | chỉ mô tả |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 51,
  "box": 51,
  "a_vet_tren_box_trung_vi": 0.5978,
  "c_vet_toi_ro_ngoai_box_trung_vi": 64.0,
  "c_vet_ngoai_box_to_trung_vi": 26.0,
  "d_box_khong_vet_ro": 0.0,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 4,
  "box": 4,
  "a_vet_tren_box_trung_vi": 0.3801,
  "c_vet_toi_ro_ngoai_box_trung_vi": 19.5,
  "c_vet_ngoai_box_to_trung_vi": 6.0,
  "d_box_khong_vet_ro": 0.0,
  "khung_co_bong": 0
 }
}
```
