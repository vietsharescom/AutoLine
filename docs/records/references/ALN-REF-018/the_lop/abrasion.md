# Thẻ lớp AutoLine — abrasion

Nguồn số mới: `runs\ALN-EXP-067_khoiv3\abrasion\ket_qua.json` · vết: Hydro 0 · LineVue 16 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

## A. Số CŨ (cách đo cũ — chỉ đối chiếu, không phải chuẩn)

| Dòng | Tên | Thông số cũ |
|---|---|---|
| T2-08 | abrasion — mài mòn (lớp Andy thêm) | GPT 'abrasion' LineVue trung vị 84 × 357 px ≈ 1,2 × 5,2 sợi (cáp A) |
| T2-S12 | ABRASION — đặc trưng (thước riêng, đo lại sau CA-041), so crushed Hydro | DỮ LIỆU — LineVue abrasion nhóm Andy 47 box (experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv) ‖ Hydro (không có lớp abrasion) 7 lớp data/raw/cableinspect_ad/cable_1|2|3.json. Thước 0,76 × 2,81 sợi, cửa sổ trong box tại chỗ SÁNG nhất, cùng cỡ 33 px / sợi. LV trung vị (p10–p90): sáng hơn vành +16,9 (−1,5 … +28,2) · sáng nổi 2,41 (0,98–4,91) · bóng mịn 0,12 (0–0, |

## B. Số MỚI — vết pixel, cùng thước 2 bộ

| Đặc tính | Hydro trung vị [p10–p90] | LineVue trung vị [p10–p90] | AUC vết ↔ nền Hydro | AUC LineVue | Kết luận EXP | **Kết luận AutoLine** |
|---|---|---|---|---|---|---|
| diện tích tối (sợi²) | — | 0.707 [0.266–5.307] | — | — | — | chỉ mô tả |
| rộng (sợi) | — | 0.859 [0.386–2.381] | — | — | — | chỉ mô tả |
| dài (sợi) | — | 2.034 [0.86–8.044] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | — | 0.279 [0.213–0.373] | — | — | — | chỉ mô tả |
| vết / box | — | 0.365 [0.174–0.653] | — | — | — | chỉ mô tả |
| ΔL* (âm = tối) | — | -24.412 [-40.0–-13.529] | — | 0.38 [0.171–0.638] | THIẾU | chỉ mô tả |
| C* độ màu | — | 9.404 [6.486–12.784] | — | 0.431 [0.252–0.61] | THIẾU | chỉ mô tả |
| Δa* | — | 0.0 [-1.5–1.75] | — | 0.388 [0.189–0.648] | THIẾU | chỉ mô tả |
| Δb* | — | 0.0 [-6.5–1.5] | — | 0.449 [0.235–0.651] | THIẾU | chỉ mô tả |
| coh (≤ 1 = phá vân) | — | 0.992 [0.95–1.025] | — | 0.199 [0.036–0.439] | THIẾU | chỉ mô tả |
| cạnh | — | 1.345 [0.952–1.947] | — | 0.594 [0.337–0.816] | THIẾU | chỉ mô tả |
| nhám | — | 1.209 [0.91–1.359] | — | 0.673 [0.418–0.898] | THIẾU | chỉ mô tả |
| khối tối | — | 0.013 [0.0–0.05] | — | 0.605 [0.487–0.724] | THIẾU | chỉ mô tả |
| chênh sáng | — | 12.85 [-9.703–25.261] | — | 0.551 [0.316–0.786] | THIẾU | chỉ mô tả |
| tối lõm | — | 1.991 [1.07–3.121] | — | 0.673 [0.5–0.837] | THIẾU | chỉ mô tả |
| sáng nổi | — | 2.011 [1.286–4.117] | — | 0.714 [0.505–0.903] | THIẾU | chỉ mô tả |
| bão hoà | — | -5.705 [-17.294–4.292] | — | 0.541 [0.311–0.776] | THIẾU | chỉ mô tả |
| bóng mịn | — | 0.134 [0.024–0.26] | — | 0.51 [0.25–0.755] | THIẾU | chỉ mô tả |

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
  "a_vet_tren_box_trung_vi": 0.3704,
  "c_vet_toi_ro_ngoai_box_trung_vi": 22.0,
  "c_vet_ngoai_box_to_trung_vi": 9.0,
  "d_box_khong_vet_ro": 0.143,
  "khung_co_bong": 15
 }
}
```
