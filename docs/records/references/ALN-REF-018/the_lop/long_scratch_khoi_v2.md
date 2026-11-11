# Thẻ lớp AutoLine — long scratch

Nguồn số mới: `runs\ALN-EXP-067_khoiv2\long_scratch\ket_qua.json` · vết: Hydro 24 · LineVue 42 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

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
| diện tích tối (sợi²) | 1.3 [0.711–4.631] | 0.156 [0.033–0.77] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| rộng (sợi) | 2.546 [1.524–6.461] | 0.592 [0.162–1.016] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| dài (sợi) | 17.409 [7.958–39.388] | 1.763 [0.635–3.758] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| tỉ lệ tương phản | 0.282 [0.216–0.344] | 0.475 [0.373–0.628] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| vết / box | 0.027 [0.011–0.107] | 0.195 [0.063–1.118] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| ΔL* (âm = tối) | -20.98 [-29.51–-7.843] | -25.392 [-36.078–-14.862] | 0.558 [0.405–0.707] | 0.296 [0.199–0.402] | YẾU | YẾU |
| C* độ màu | 2.828 [1.0–4.243] | 8.588 [4.472–11.343] | 0.571 [0.402–0.737] | 0.42 [0.296–0.544] | KHÔNG DÙNG | KHÔNG DÙNG |
| Δa* | 1.0 [-0.7–6.0] | 0.0 [-1.0–1.95] | 0.615 [0.509–0.732] | 0.484 [0.367–0.6] | YẾU | YẾU |
| Δb* | -2.0 [-6.7–1.0] | -1.0 [-3.45–1.5] | 0.371 [0.265–0.468] | 0.481 [0.355–0.607] | YẾU | YẾU |
| coh (≤ 1 = phá vân) | 1.012 [0.949–1.099] | 0.995 [0.95–1.028] | 0.577 [0.42–0.736] | 0.204 [0.102–0.325] | RIÊNG LineVue | RIÊNG LineVue |
| cạnh | 1.293 [1.11–1.775] | 1.426 [1.036–1.843] | 0.796 [0.68–0.898] | 0.879 [0.792–0.948] | CHUẨN CHUNG | CHUNG — 1 chuẩn |
| nhám | 1.227 [1.065–1.487] | 1.176 [0.894–1.382] | 0.765 [0.643–0.883] | 0.766 [0.659–0.865] | CHUẨN CHUNG | CHUNG — 1 chuẩn |
| khối tối | 0.007 [0.0–0.037] | 0.0 [0.0–0.059] | 0.464 [0.347–0.584] | 0.422 [0.33–0.522] | KHÔNG DÙNG | KHÔNG DÙNG |
| chênh sáng | 7.764 [-0.507–30.068] | 1.342 [-9.497–13.022] | 0.611 [0.505–0.73] | 0.454 [0.316–0.598] | YẾU | YẾU |
| tối lõm | 2.636 [0.596–4.591] | 1.387 [0.884–4.227] | 0.502 [0.38–0.615] | 0.404 [0.282–0.527] | KHÔNG DÙNG | KHÔNG DÙNG |
| sáng nổi | 2.433 [1.592–3.592] | 1.454 [0.976–2.166] | 0.726 [0.62–0.841] | 0.715 [0.617–0.811] | CHUẨN CHUNG | CHUNG — 1 chuẩn |
| bão hoà | -18.908 [-38.709–1.015] | -3.468 [-13.488–3.127] | 0.403 [0.24–0.573] | 0.611 [0.481–0.746] | YẾU | YẾU |
| bóng mịn | 0.107 [0.035–0.167] | 0.026 [0.001–0.185] | 0.329 [0.207–0.459] | 0.39 [0.272–0.506] | YẾU | YẾU |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|
| diện tích tối (sợi²) | 0.811 | 5 / 19 |
| rộng (sợi) | 0.821 | 5 / 19 |
| dài (sợi) | 0.526 | 5 / 19 |
| tỉ lệ tương phản | 0.521 | 5 / 19 |
| vết / box | 0.405 | 5 / 19 |
| ΔL* (âm = tối) | 0.547 | 5 / 19 |
| C* độ màu | 0.537 | 5 / 19 |
| Δa* | 0.6 | 5 / 19 |
| Δb* | 0.358 | 5 / 19 |
| coh (≤ 1 = phá vân) | 0.484 | 5 / 19 |
| cạnh | 0.674 | 5 / 19 |
| nhám | 0.626 | 5 / 19 |
| khối tối | 0.489 | 5 / 19 |
| chênh sáng | 0.537 | 5 / 19 |
| tối lõm | 0.537 | 5 / 19 |
| sáng nổi | 0.542 | 5 / 19 |
| bão hoà | 0.347 | 5 / 19 |
| bóng mịn | 0.432 | 5 / 19 |

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 72,
  "box": 74,
  "a_vet_tren_box_trung_vi": 0.0344,
  "c_vet_toi_ro_ngoai_box_trung_vi": 82.0,
  "c_vet_ngoai_box_to_trung_vi": 34.5,
  "d_box_khong_vet_ro": 0.014,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 326,
  "box": 326,
  "a_vet_tren_box_trung_vi": 0.2096,
  "c_vet_toi_ro_ngoai_box_trung_vi": 27.0,
  "c_vet_ngoai_box_to_trung_vi": 7.0,
  "d_box_khong_vet_ro": 0.095,
  "khung_co_bong": 21
 }
}
```
