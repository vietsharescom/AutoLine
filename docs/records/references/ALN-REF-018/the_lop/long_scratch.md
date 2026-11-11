# Thẻ lớp AutoLine — long scratch

Nguồn số mới: `runs\ALN-EXP-067_khoiv3\long_scratch\ket_qua.json` · vết: Hydro 24 · LineVue 42 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

## A. Số CŨ (cách đo cũ — chỉ đối chiếu, không phải chuẩn)

| Dòng | Tên | Thông số cũ |
|---|---|---|
| T2-01 | scratch — vết xước (Hydro: long scratch; gồm gouge, QĐ 213 / 214) | ngang 0,53 (p10–p90 0,24–1,16) · dài 2,95 (1,1–10,1) · dài/rộng 5,6 |
| T2-S7 | Vết dài trên nền nhám — scratch hay dơ / bụi: ĐO PIXEL từng vết | Cách đo (ảnh GỐC, pixel_vet.py): lệch sáng ÷ độ nhám nền (MAD vùng) → vết tối ≤ −2,5 → bỏ khe giữa sợi (dài ≥ 3 · rộng ≥ 0,3 sợi · nghiêng 8–25°) → mỗi vết: độ tối tương phản z (độ sâu ảnh — KHÔNG phải mm, REF-018 §7.5) · dài · rộng · góc so trục cáp · sắc mép · VIỀN SÁNG (tỉ lệ pixel sáng ≥ +2,5 sát mép) · mức nặng = sâu × diện tích. Thử 2 ảnh (V0): F023 (Andy: chưa rõ dơ hay scratch) 30 vết — sâ |
| T2-S15 | Ngưỡng VẾT THẤY RÕ (bất thường đủ rõ để đưa người xem) — QĐ 217 | Đo pixel v3 (nen_theo_soi_v3.py): khe theo từng hàng + nền = cùng vị trí ngang trên sợi lành ±2,5 sợi; ứng viên z ≤ −2,0 (z = lệch ÷ độ nhám MAD vùng), dài ≥ 0,15 sợi; vùng đo = mask dải cáp SAM 3. Tấm kiểm Andy 35 vết: rõ 0,30–0,77 · mờ 0,12–0,27; tấm kiểm lỗi khó vẽ 40 vết: 39 rõ (V25 0,32 mờ) |
| T2-S14 | VỊ TRÍ NGANG trong dải cáp (biên ↔ giữa) theo lớp — QĐ 215 | DỮ LIỆU — LineVue ALN-DS-003 72 ảnh (nhóm Andy, experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv), mép dải = mask Qwen3-VL 2B + SAM 3 (cấu hình EXP-019, runs/ALN-EXP-065/dai_cap/, 0 cờ). d = 2·min(pos, 1 − pos) của tâm box. Trung vị (% sát biên d < 0,3): abrasion 0,54 (13 %) · scratch 0,77 (9 %) · deposit 0,55 (3 %) · WELDED LV 0,57 (39 %). Ảnh Andy f00082426 ( |

## B. Số MỚI — vết pixel, cùng thước 2 bộ

| Đặc tính | Hydro trung vị [p10–p90] | LineVue trung vị [p10–p90] | AUC vết ↔ nền Hydro | AUC LineVue | Kết luận EXP | **Kết luận AutoLine** |
|---|---|---|---|---|---|---|
| diện tích tối (sợi²) | 10.408 [4.627–35.077] | 0.333 [0.112–1.244] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| rộng (sợi) | 2.107 [1.144–6.07] | 0.354 [0.229–0.75] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| dài (sợi) | 17.409 [7.676–39.027] | 1.635 [0.679–3.604] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| tỉ lệ tương phản | 0.142 [0.11–0.195] | 0.318 [0.213–0.497] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| vết / box | 0.194 [0.133–0.39] | 0.593 [0.312–0.792] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| ΔL* (âm = tối) | -23.137 [-30.079–-11.098] | -26.961 [-36.941–-15.569] | 0.54 [0.377–0.707] | 0.284 [0.192–0.382] | RIÊNG LineVue | RIÊNG LineVue |
| C* độ màu | 2.828 [1.124–4.243] | 8.573 [5.466–10.809] | 0.568 [0.403–0.743] | 0.434 [0.307–0.564] | KHÔNG DÙNG | KHÔNG DÙNG |
| Δa* | 1.5 [-0.7–5.4] | 0.0 [-1.0–1.0] | 0.641 [0.537–0.751] | 0.459 [0.345–0.569] | YẾU | YẾU |
| Δb* | -2.0 [-5.4–1.0] | -1.0 [-3.5–1.95] | 0.384 [0.266–0.488] | 0.478 [0.353–0.599] | YẾU | YẾU |
| coh (≤ 1 = phá vân) | 1.016 [0.964–1.135] | 0.994 [0.945–1.023] | 0.569 [0.396–0.743] | 0.213 [0.109–0.335] | RIÊNG LineVue | RIÊNG LineVue |
| cạnh | 1.288 [1.099–1.68] | 1.461 [0.995–1.972] | 0.774 [0.629–0.896] | 0.875 [0.789–0.942] | CHUẨN CHUNG | CHUNG — 1 chuẩn |
| nhám | 1.219 [1.074–1.366] | 1.143 [0.838–1.44] | 0.782 [0.652–0.89] | 0.774 [0.669–0.873] | CHUẨN CHUNG | CHUNG — 1 chuẩn |
| khối tối | 0.013 [0.0–0.035] | 0.0 [0.0–0.056] | 0.481 [0.377–0.595] | 0.419 [0.322–0.521] | KHÔNG DÙNG | KHÔNG DÙNG |
| chênh sáng | 7.62 [0.995–24.543] | 1.5 [-10.738–13.522] | 0.641 [0.526–0.766] | 0.458 [0.32–0.587] | YẾU | YẾU |
| tối lõm | 2.504 [0.829–4.534] | 1.542 [0.927–4.194] | 0.514 [0.408–0.633] | 0.423 [0.3–0.544] | KHÔNG DÙNG | KHÔNG DÙNG |
| sáng nổi | 2.353 [1.537–3.166] | 1.379 [0.961–2.094] | 0.719 [0.581–0.859] | 0.687 [0.58–0.786] | YẾU | YẾU |
| bão hoà | -5.758 [-35.479–1.021] | -2.198 [-8.028–4.08] | 0.439 [0.274–0.607] | 0.668 [0.546–0.781] | YẾU | YẾU |
| bóng mịn | 0.118 [0.042–0.166] | 0.024 [0.002–0.179] | 0.393 [0.265–0.526] | 0.377 [0.263–0.496] | YẾU | YẾU |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|
| diện tích tối (sợi²) | 0.811 | 5 / 19 |
| rộng (sợi) | 0.826 | 5 / 19 |
| dài (sợi) | 0.516 | 5 / 19 |
| tỉ lệ tương phản | 0.411 | 5 / 19 |
| vết / box | 0.463 | 5 / 19 |
| ΔL* (âm = tối) | 0.532 | 5 / 19 |
| C* độ màu | 0.532 | 5 / 19 |
| Δa* | 0.647 | 5 / 19 |
| Δb* | 0.305 | 5 / 19 |
| coh (≤ 1 = phá vân) | 0.505 | 5 / 19 |
| cạnh | 0.737 | 5 / 19 |
| nhám | 0.674 | 5 / 19 |
| khối tối | 0.474 | 5 / 19 |
| chênh sáng | 0.579 | 5 / 19 |
| tối lõm | 0.516 | 5 / 19 |
| sáng nổi | 0.537 | 5 / 19 |
| bão hoà | 0.368 | 5 / 19 |
| bóng mịn | 0.458 | 5 / 19 |

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 72,
  "box": 74,
  "a_vet_tren_box_trung_vi": 0.2506,
  "c_vet_toi_ro_ngoai_box_trung_vi": 82.0,
  "c_vet_ngoai_box_to_trung_vi": 34.5,
  "d_box_khong_vet_ro": 0.014,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 332,
  "box": 332,
  "a_vet_tren_box_trung_vi": 0.6076,
  "c_vet_toi_ro_ngoai_box_trung_vi": 27.0,
  "c_vet_ngoai_box_to_trung_vi": 7.0,
  "d_box_khong_vet_ro": 0.123,
  "khung_co_bong": 21
 }
}
```
