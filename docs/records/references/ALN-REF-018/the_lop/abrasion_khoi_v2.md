# Thẻ lớp AutoLine — abrasion

Nguồn số mới: `runs\ALN-EXP-067_khoiv2\abrasion\ket_qua.json` · vết: Hydro 0 · LineVue 16 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

## A. Số CŨ (cách đo cũ — chỉ đối chiếu, không phải chuẩn)

| Dòng | Tên | Thông số cũ |
|---|---|---|
| T2-08 | abrasion — mài mòn (lớp Andy thêm) | GPT 'abrasion' LineVue trung vị 84 × 357 px ≈ 1,2 × 5,2 sợi (cáp A) |
| T2-S12 | ABRASION — đặc trưng (thước riêng, đo lại sau CA-041), so crushed Hydro | DỮ LIỆU — LineVue abrasion nhóm Andy 47 box (experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv) ‖ Hydro (không có lớp abrasion) 7 lớp data/raw/cableinspect_ad/cable_1|2|3.json. Thước 0,76 × 2,81 sợi, cửa sổ trong box tại chỗ SÁNG nhất, cùng cỡ 33 px / sợi. LV trung vị (p10–p90): sáng hơn vành +16,9 (−1,5 … +28,2) · sáng nổi 2,41 (0,98–4,91) · bóng mịn 0,12 (0–0, |

## B. Số MỚI — vết pixel, cùng thước 2 bộ

| Đặc tính | Hydro trung vị [p10–p90] | LineVue trung vị [p10–p90] | AUC vết ↔ nền Hydro | AUC LineVue | Kết luận EXP | **Kết luận AutoLine** |
|---|---|---|---|---|---|---|
| diện tích tối (sợi²) | — | 0.33 [0.103–1.61] | — | — | — | chỉ mô tả |
| rộng (sợi) | — | 0.959 [0.461–2.491] | — | — | — | chỉ mô tả |
| dài (sợi) | — | 2.231 [0.889–8.23] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | — | 0.471 [0.38–0.556] | — | — | — | chỉ mô tả |
| vết / box | — | 0.133 [0.048–0.501] | — | — | — | chỉ mô tả |
| ΔL* (âm = tối) | — | -22.353 [-41.177–-11.177] | — | 0.436 [0.209–0.717] | THIẾU | chỉ mô tả |
| C* độ màu | — | 8.944 [5.991–14.357] | — | 0.441 [0.237–0.648] | THIẾU | chỉ mô tả |
| Δa* | — | 0.0 [-2.0–1.0] | — | 0.423 [0.168–0.707] | THIẾU | chỉ mô tả |
| Δb* | — | -0.5 [-6.5–2.0] | — | 0.561 [0.365–0.77] | THIẾU | chỉ mô tả |
| coh (≤ 1 = phá vân) | — | 1.008 [0.97–1.04] | — | 0.344 [0.128–0.587] | THIẾU | chỉ mô tả |
| cạnh | — | 1.36 [1.028–2.007] | — | 0.786 [0.592–0.929] | THIẾU | chỉ mô tả |
| nhám | — | 1.276 [0.952–1.432] | — | 0.709 [0.495–0.898] | THIẾU | chỉ mô tả |
| khối tối | — | 0.006 [0.0–0.037] | — | 0.508 [0.357–0.668] | THIẾU | chỉ mô tả |
| chênh sáng | — | 10.874 [-7.487–27.046] | — | 0.561 [0.321–0.806] | THIẾU | chỉ mô tả |
| tối lõm | — | 1.729 [0.804–2.929] | — | 0.526 [0.306–0.709] | THIẾU | chỉ mô tả |
| sáng nổi | — | 2.048 [1.482–4.194] | — | 0.776 [0.561–0.929] | THIẾU | chỉ mô tả |
| bão hoà | — | -8.821 [-20.933–1.546] | — | 0.418 [0.148–0.694] | THIẾU | chỉ mô tả |
| bóng mịn | — | 0.096 [0.013–0.252] | — | 0.556 [0.306–0.791] | THIẾU | chỉ mô tả |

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
  "a_vet_tren_box_trung_vi": 0.1363,
  "c_vet_toi_ro_ngoai_box_trung_vi": 22.0,
  "c_vet_ngoai_box_to_trung_vi": 9.0,
  "d_box_khong_vet_ro": 0.095,
  "khung_co_bong": 15
 }
}
```
