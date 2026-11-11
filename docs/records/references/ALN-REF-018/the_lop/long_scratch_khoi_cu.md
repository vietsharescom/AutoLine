# Thẻ lớp AutoLine — long scratch

Nguồn số mới: `runs\ALN-EXP-067\long_scratch\ket_qua.json` · vết: Hydro 24 · LineVue 42 · sinh bởi `the_lop.py` (QĐ 225 / 227). Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).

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
| diện tích tối (sợi²) | 0.065 [0.021–0.17] | 0.053 [0.014–0.257] | — | — | — | chỉ mô tả |
| rộng (sợi) | 0.318 [0.13–0.588] | 0.32 [0.079–0.868] | — | — | — | chỉ mô tả |
| dài (sợi) | 0.81 [0.287–1.775] | 1.252 [0.378–3.922] | — | — | — | chỉ mô tả |
| tỉ lệ tương phản | 0.341 [0.32–0.368] | 0.442 [0.358–0.532] | — | — | — | chỉ mô tả |
| vết / box | 0.001 [0.0–0.005] | 0.107 [0.018–0.205] | — | — | — | chỉ mô tả · lệch 2 bộ (xem cách vẽ / camera) |
| ΔL* (âm = tối) | -24.02 [-38.784–-14.716] | -29.216 [-40.255–-14.373] | 0.458 [0.312–0.6] | 0.291 [0.195–0.386] | RIÊNG LineVue | RIÊNG LineVue |
| C* độ màu | 3.384 [1.507–8.158] | 8.424 [5.86–12.207] | 0.674 [0.544–0.8] | 0.475 [0.355–0.595] | YẾU | YẾU |
| Δa* | 1.0 [-1.0–4.0] | 0.0 [-0.95–1.95] | 0.596 [0.487–0.704] | 0.525 [0.413–0.639] | KHÔNG DÙNG | KHÔNG DÙNG |
| Δb* | -1.5 [-3.0–1.0] | -1.0 [-4.0–1.0] | 0.407 [0.292–0.523] | 0.465 [0.338–0.591] | KHÔNG DÙNG | KHÔNG DÙNG |
| coh (≤ 1 = phá vân) | 1.0 [0.87–1.112] | 0.997 [0.95–1.034] | 0.457 [0.282–0.642] | 0.214 [0.112–0.33] | RIÊNG LineVue | RIÊNG LineVue |
| cạnh | 1.22 [1.091–1.504] | 1.46 [1.064–1.978] | 0.898 [0.818–0.969] | 0.881 [0.795–0.951] | CHUẨN CHUNG | CHUNG — 1 chuẩn |
| nhám | 1.181 [1.014–1.408] | 1.173 [0.889–1.399] | 0.806 [0.675–0.92] | 0.756 [0.634–0.867] | CHUẨN CHUNG | CHUNG — 1 chuẩn |
| khối tối | 0.017 [0.0–0.113] | 0.0 [0.0–0.082] | 0.464 [0.354–0.575] | 0.418 [0.316–0.513] | KHÔNG DÙNG | KHÔNG DÙNG |
| chênh sáng | 1.987 [-15.725–19.177] | -0.24 [-11.233–11.682] | 0.542 [0.359–0.717] | 0.407 [0.283–0.543] | KHÔNG DÙNG | KHÔNG DÙNG |
| tối lõm | 2.67 [1.265–4.675] | 1.536 [0.937–4.398] | 0.495 [0.365–0.634] | 0.455 [0.333–0.572] | KHÔNG DÙNG | KHÔNG DÙNG |
| sáng nổi | 1.884 [1.274–5.44] | 1.578 [0.99–2.228] | 0.688 [0.509–0.839] | 0.739 [0.623–0.838] | RIÊNG LineVue | RIÊNG LineVue |
| bão hoà | -2.506 [-12.674–5.926] | -1.484 [-10.24–5.519] | 0.325 [0.181–0.488] | 0.704 [0.591–0.809] | YẾU | YẾU |
| bóng mịn | 0.095 [0.036–0.164] | 0.03 [0.0–0.157] | 0.292 [0.163–0.425] | 0.424 [0.308–0.546] | YẾU | YẾU |

## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)

| Đặc tính | AUC | n (important / light) |
|---|---|---|
| diện tích tối (sợi²) | 0.621 | 5 / 19 |
| rộng (sợi) | 0.511 | 5 / 19 |
| dài (sợi) | 0.632 | 5 / 19 |
| tỉ lệ tương phản | 0.579 | 5 / 19 |
| vết / box | 0.426 | 5 / 19 |
| ΔL* (âm = tối) | 0.616 | 5 / 19 |
| C* độ màu | 0.589 | 5 / 19 |
| Δa* | 0.432 | 5 / 19 |
| Δb* | 0.495 | 5 / 19 |
| coh (≤ 1 = phá vân) | 0.537 | 5 / 19 |
| cạnh | 0.653 | 5 / 19 |
| nhám | 0.626 | 5 / 19 |
| khối tối | 0.453 | 5 / 19 |
| chênh sáng | 0.495 | 5 / 19 |
| tối lõm | 0.421 | 5 / 19 |
| sáng nổi | 0.737 | 5 / 19 |
| bão hoà | 0.505 | 5 / 19 |
| bóng mịn | 0.421 | 5 / 19 |

## D. 4 số box ↔ pixel

```
{
 "Hydro": {
  "khung": 72,
  "box": 74,
  "a_vet_tren_box_trung_vi": 0.0013,
  "c_vet_toi_ro_ngoai_box_trung_vi": 82.0,
  "c_vet_ngoai_box_to_trung_vi": 34.5,
  "d_box_khong_vet_ro": 0.135,
  "khung_co_bong": 0
 },
 "LineVue": {
  "khung": 332,
  "box": 332,
  "a_vet_tren_box_trung_vi": 0.1317,
  "c_vet_toi_ro_ngoai_box_trung_vi": 27.0,
  "c_vet_ngoai_box_to_trung_vi": 7.0,
  "d_box_khong_vet_ro": 0.142,
  "khung_co_bong": 21
 }
}
```
