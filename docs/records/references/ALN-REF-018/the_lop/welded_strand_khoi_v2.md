# Thẻ lớp AutoLine — welded strand

Nguồn số mới: `runs\ALN-EXP-067_khoiv2\welded_strand\ket_qua.json` · vết: Hydro 17 · LineVue 2 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

## A. Số CŨ (cách đo cũ — chỉ đối chiếu, không phải chuẩn)

| Dòng | Tên | Thông số cũ |
|---|---|---|
| T2-04 | welded strand — chảy hàn | 1 mẫu LineVue: 1,29 × 4,35 sợi |
| T2-S11 | WELDED — đặc trưng (thước riêng, đo lại sau CA-041), LineVue vs Hydro | DỮ LIỆU — LineVue ALN-DS-003 welded_strand nhóm Andy 36 box (experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv) ‖ Hydro ALN-DS-002 data/raw/cableinspect_ad/cable_1|2|3.json welded strand 288 box. Thước 2,86 × 7,95 sợi, cửa sổ trong box tại chỗ chi tiết nhất, cùng cỡ 33 px / sợi. LV trung vị: cạnh 1,42 (1,12–1,81) · nhám 1,23 (1,02–1,61) · bão hoà −5,7 · vân 1,00 |
| T2-S17 | WELDED (kim loại CHẢY) ↔ DEPOSIT (kể cả overheat CHƯA chảy) — QĐ 220 | Trung vị coh: welded Hydro 0,71 · deposit Hydro 0,92 · welded LineVue (4) 0,75 · deposit LineVue gốc 0,97 · deposit LineVue overheat (32, từ welded v1) 1,03 ‖ cạnh 1,50 / 1,12 / 2,14 / 1,21 / 1,32 · nhám 1,34 / 1,08 / 1,61 / 1,06 / 1,20 ‖ deposit LV overheat: sáng hơn (ΔL* −22 vs gốc −35), dài 8,6 sợi |

## B. Số MỚI — vết pixel, cùng thước 2 bộ

| Đặc tính | Hydro trung vị [p10–p90] | LineVue trung vị [p10–p90] | AUC vết ↔ nền Hydro | AUC LineVue | Kết luận EXP | **Kết luận AutoLine** |
|---|---|---|---|---|---|---|
| diện tích tối (sợi²) | 3.412 [1.638–5.792] | 0.979 [0.787–1.171] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| rộng (sợi) | 3.242 [2.315–4.103] | 1.226 [1.122–1.33] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| dài (sợi) | 5.303 [3.982–6.073] | 4.231 [4.147–4.315] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | 0.419 [0.364–0.557] | 0.491 [0.47–0.512] | — | — | — | chỉ mô tả |
| vết / box | 0.249 [0.143–0.317] | 0.171 [0.119–0.223] | — | — | — | chỉ mô tả |
| ΔL* (âm = tối) | -33.333 [-52.706–-28.549] | -31.667 [-40.373–-22.961] | 0.078 [0.0–0.204] | — | THIẾU | chỉ mô tả |
| C* độ màu | 2.828 [1.414–4.335] | 8.81 [6.332–11.289] | 0.631 [0.505–0.765] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| Δa* | 2.0 [1.0–3.4] | 0.75 [0.55–0.95] | 0.891 [0.844–0.945] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| Δb* | -3.0 [-4.4–-1.0] | 0.5 [-3.1–4.1] | 0.123 [0.035–0.232] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| coh (≤ 1 = phá vân) | 0.679 [0.546–0.818] | 0.684 [0.476–0.892] | 0.0 [0.0–0.0] | — | THIẾU | chỉ mô tả |
| cạnh | 1.599 [1.2–1.962] | 2.089 [1.537–2.641] | 0.993 [0.972–1.0] | — | THIẾU | chỉ mô tả |
| nhám | 1.443 [1.093–1.531] | 1.572 [1.412–1.733] | 0.945 [0.851–0.997] | — | THIẾU | chỉ mô tả |
| khối tối | 0.043 [0.0–0.185] | 0.031 [0.006–0.056] | 0.595 [0.374–0.815] | — | THIẾU | chỉ mô tả |
| chênh sáng | 1.635 [-13.134–14.373] | -2.7 [-14.332–8.932] | 0.429 [0.218–0.637] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| tối lõm | 4.05 [1.401–6.496] | 3.0 [1.269–4.732] | 0.626 [0.436–0.824] | — | THIẾU | chỉ mô tả |
| sáng nổi | 2.375 [1.635–5.4] | 1.204 [1.146–1.263] | 0.872 [0.758–0.972] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| bão hoà | -21.041 [-27.419–3.213] | -2.148 [-12.136–7.84] | 0.256 [0.059–0.45] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| bóng mịn | 0.047 [0.018–0.107] | 0.036 [0.016–0.056] | 0.059 [0.0–0.18] | — | THIẾU | chỉ mô tả |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 51,
  "box": 51,
  "a_vet_tren_box_trung_vi": 0.2322,
  "c_vet_toi_ro_ngoai_box_trung_vi": 64.0,
  "c_vet_ngoai_box_to_trung_vi": 26.0,
  "d_box_khong_vet_ro": 0.0,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 4,
  "box": 4,
  "a_vet_tren_box_trung_vi": 0.1227,
  "c_vet_toi_ro_ngoai_box_trung_vi": 19.5,
  "c_vet_ngoai_box_to_trung_vi": 6.0,
  "d_box_khong_vet_ro": 0.0,
  "khung_co_bong": 0
 }
}
```
