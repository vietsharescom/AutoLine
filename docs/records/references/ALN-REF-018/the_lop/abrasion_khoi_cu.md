# Thẻ lớp AutoLine — abrasion

Nguồn số mới: `runs\ALN-EXP-067\abrasion\ket_qua.json` · vết: Hydro 0 · LineVue 16 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

## A. Số CŨ (cách đo cũ — chỉ đối chiếu, không phải chuẩn)

| Dòng | Tên | Thông số cũ |
|---|---|---|
| T2-08 | abrasion — mài mòn (lớp Andy thêm) | GPT 'abrasion' LineVue trung vị 84 × 357 px ≈ 1,2 × 5,2 sợi (cáp A) |
| T2-S12 | ABRASION — đặc trưng (thước riêng, đo lại sau CA-041), so crushed Hydro | DỮ LIỆU — LineVue abrasion nhóm Andy 47 box (experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv) ‖ Hydro (không có lớp abrasion) 7 lớp data/raw/cableinspect_ad/cable_1|2|3.json. Thước 0,76 × 2,81 sợi, cửa sổ trong box tại chỗ SÁNG nhất, cùng cỡ 33 px / sợi. LV trung vị (p10–p90): sáng hơn vành +16,9 (−1,5 … +28,2) · sáng nổi 2,41 (0,98–4,91) · bóng mịn 0,12 (0–0, |

## B. Số MỚI — vết pixel, cùng thước 2 bộ

| Đặc tính | Hydro trung vị [p10–p90] | LineVue trung vị [p10–p90] | AUC vết ↔ nền Hydro | AUC LineVue | Kết luận EXP | **Kết luận AutoLine** |
|---|---|---|---|---|---|---|
| diện tích tối (sợi²) | — | 0.062 [0.013–0.415] | — | — | — | chỉ mô tả |
| rộng (sợi) | — | 0.551 [0.11–1.161] | — | — | — | chỉ mô tả |
| dài (sợi) | — | 1.504 [0.447–3.945] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | — | 0.374 [0.339–0.491] | — | — | — | chỉ mô tả |
| vết / box | — | 0.021 [0.008–0.097] | — | — | — | chỉ mô tả |
| ΔL* (âm = tối) | — | -25.49 [-41.568–-18.431] | — | 0.25 [0.105–0.399] | THIẾU | chỉ mô tả |
| C* độ màu | — | 9.504 [5.542–15.989] | — | 0.494 [0.322–0.684] | THIẾU | chỉ mô tả |
| Δa* | — | 0.0 [-1.5–1.75] | — | 0.447 [0.238–0.662] | THIẾU | chỉ mô tả |
| Δb* | — | 0.0 [-5.5–1.5] | — | 0.49 [0.31–0.664] | THIẾU | chỉ mô tả |
| coh (≤ 1 = phá vân) | — | 0.996 [0.972–1.018] | — | 0.139 [0.031–0.307] | THIẾU | chỉ mô tả |
| cạnh | — | 1.529 [1.12–1.986] | — | 0.82 [0.664–0.938] | THIẾU | chỉ mô tả |
| nhám | — | 1.212 [1.002–1.442] | — | 0.717 [0.555–0.867] | THIẾU | chỉ mô tả |
| khối tối | — | 0.017 [0.0–0.081] | — | 0.475 [0.303–0.648] | THIẾU | chỉ mô tả |
| chênh sáng | — | 6.391 [-11.225–17.688] | — | 0.445 [0.238–0.672] | THIẾU | chỉ mô tả |
| tối lõm | — | 2.75 [0.997–4.26] | — | 0.629 [0.438–0.809] | THIẾU | chỉ mô tả |
| sáng nổi | — | 1.918 [1.391–3.592] | — | 0.812 [0.613–0.957] | THIẾU | chỉ mô tả |
| bão hoà | — | -2.923 [-13.268–10.927] | — | 0.637 [0.43–0.809] | THIẾU | chỉ mô tả |
| bóng mịn | — | 0.099 [0.021–0.177] | — | 0.428 [0.227–0.639] | THIẾU | chỉ mô tả |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 0,
  "box": 0,
  "a_vet_tren_box_trung_vi": null,
  "c_vet_toi_ro_ngoai_box_trung_vi": null,
  "c_vet_ngoai_box_to_trung_vi": null,
  "d_box_khong_vet_ro": null,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 42,
  "box": 42,
  "a_vet_tren_box_trung_vi": 0.0209,
  "c_vet_toi_ro_ngoai_box_trung_vi": 22.0,
  "c_vet_ngoai_box_to_trung_vi": 9.0,
  "d_box_khong_vet_ro": 0.167,
  "khung_co_bong": 15
 }
}
```
