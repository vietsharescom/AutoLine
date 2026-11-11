# Thẻ lớp AutoLine — welded strand

Nguồn số mới: `runs\ALN-EXP-067\welded_strand\ket_qua.json` · vết: Hydro 17 · LineVue 2 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

## A. Số CŨ (cách đo cũ — chỉ đối chiếu, không phải chuẩn)

| Dòng | Tên | Thông số cũ |
|---|---|---|
| T2-04 | welded strand — chảy hàn | 1 mẫu LineVue: 1,29 × 4,35 sợi |
| T2-S11 | WELDED — đặc trưng (thước riêng, đo lại sau CA-041), LineVue vs Hydro | DỮ LIỆU — LineVue ALN-DS-003 welded_strand nhóm Andy 36 box (experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv) ‖ Hydro ALN-DS-002 data/raw/cableinspect_ad/cable_1|2|3.json welded strand 288 box. Thước 2,86 × 7,95 sợi, cửa sổ trong box tại chỗ chi tiết nhất, cùng cỡ 33 px / sợi. LV trung vị: cạnh 1,42 (1,12–1,81) · nhám 1,23 (1,02–1,61) · bão hoà −5,7 · vân 1,00 |
| T2-S17 | WELDED (kim loại CHẢY) ↔ DEPOSIT (kể cả overheat CHƯA chảy) — QĐ 220 | Trung vị coh: welded Hydro 0,71 · deposit Hydro 0,92 · welded LineVue (4) 0,75 · deposit LineVue gốc 0,97 · deposit LineVue overheat (32, từ welded v1) 1,03 ‖ cạnh 1,50 / 1,12 / 2,14 / 1,21 / 1,32 · nhám 1,34 / 1,08 / 1,61 / 1,06 / 1,20 ‖ deposit LV overheat: sáng hơn (ΔL* −22 vs gốc −35), dài 8,6 sợi |

## B. Số MỚI — vết pixel, cùng thước 2 bộ

| Đặc tính | Hydro trung vị [p10–p90] | LineVue trung vị [p10–p90] | AUC vết ↔ nền Hydro | AUC LineVue | Kết luận EXP | **Kết luận AutoLine** |
|---|---|---|---|---|---|---|
| diện tích tối (sợi²) | 0.47 [0.164–0.882] | 0.268 [0.151–0.385] | — | — | — | chỉ mô tả |
| rộng (sợi) | 1.394 [0.867–2.164] | 0.714 [0.645–0.783] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| dài (sợi) | 2.03 [1.248–3.333] | 2.675 [2.671–2.68] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | 0.406 [0.364–0.441] | 0.402 [0.354–0.45] | — | — | — | chỉ mô tả |
| vết / box | 0.025 [0.014–0.065] | 0.045 [0.034–0.057] | — | — | — | chỉ mô tả |
| ΔL* (âm = tối) | -40.196 [-56.471–-29.412] | -32.353 [-41.608–-23.098] | 0.035 [0.0–0.094] | — | THIẾU | chỉ mô tả |
| C* độ màu | 2.236 [1.664–7.063] | 9.232 [7.288–11.176] | 0.697 [0.475–0.875] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| Δa* | 1.0 [0.0–5.0] | -0.25 [-0.45–-0.05] | 0.838 [0.715–0.943] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| Δb* | -1.0 [-5.5–0.0] | 2.0 [-0.4–4.4] | 0.258 [0.131–0.387] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| coh (≤ 1 = phá vân) | 0.868 [0.566–1.153] | 0.68 [0.42–0.94] | 0.234 [0.059–0.412] | — | THIẾU | chỉ mô tả |
| cạnh | 1.235 [1.046–1.53] | 1.659 [1.287–2.03] | 0.858 [0.678–0.997] | — | THIẾU | chỉ mô tả |
| nhám | 1.224 [0.986–1.379] | 1.375 [1.272–1.479] | 0.82 [0.644–0.965] | — | THIẾU | chỉ mô tả |
| khối tối | 0.0 [0.0–0.091] | 0.005 [0.001–0.01] | 0.256 [0.097–0.445] | — | THIẾU | chỉ mô tả |
| chênh sáng | -15.759 [-34.45–4.696] | -9.862 [-11.868–-7.856] | 0.138 [0.01–0.315] | — | THIẾU | chỉ mô tả |
| tối lõm | 2.821 [1.761–3.649] | 2.331 [1.173–3.489] | 0.548 [0.358–0.739] | — | THIẾU | chỉ mô tả |
| sáng nổi | 1.878 [1.261–2.499] | 1.588 [1.473–1.704] | 0.557 [0.339–0.765] | — | THIẾU | chỉ mô tả |
| bão hoà | 3.234 [-7.576–14.085] | 0.026 [-6.616–6.668] | 0.785 [0.592–0.948] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| bóng mịn | 0.037 [0.01–0.088] | 0.006 [0.006–0.006] | 0.022 [0.0–0.062] | — | THIẾU | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 51,
  "box": 51,
  "a_vet_tren_box_trung_vi": 0.0259,
  "c_vet_toi_ro_ngoai_box_trung_vi": 64.0,
  "c_vet_ngoai_box_to_trung_vi": 26.0,
  "d_box_khong_vet_ro": 0.02,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 4,
  "box": 4,
  "a_vet_tren_box_trung_vi": 0.0502,
  "c_vet_toi_ro_ngoai_box_trung_vi": 19.5,
  "c_vet_ngoai_box_to_trung_vi": 6.0,
  "d_box_khong_vet_ro": 0.0,
  "khung_co_bong": 0
 }
}
```
