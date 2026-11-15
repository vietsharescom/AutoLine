# Bảng 40 ô EXP-072 — mô tả Andy · số đo · đề xuất (Andy Tin #1525, 14/11/2026)

Nguồn số: EXP-072 (vết tối / sáng tương phản ≥ 0,30) · EXP-114 (vạch mảnh, giao cắt) · EXP-116 (S, B2 — hàm khoá QĐ 301) · cỡ box chia bề rộng sợi từng video. Dùng lại số đã đo; S / B2 tính thêm cho đủ 40 ô cùng hàm. Script: [bang_40_o.py](bang_40_o.py) · bảng máy: [figs/bang_40_o.csv](figs/bang_40_o.csv).
Nhóm Andy: [andy_nhom_scratch_20261114.csv](figs/andy_nhom_scratch_20261114.csv) (Tin #1522–#1524) · nhô 9 · 20 · 29 · 36 (Tin #1519, OTHER QĐ 300 / 301) · gouge → scratch giữ QĐ 213 / 214 (Andy Tin #1525).

## 1. Thống kê theo nhóm (trung vị)
| Nhóm Andy | n | dài (sợi) | rộng (sợi) | diện tích (sợi²) | vết tối | k/c vết tối gần nhất (sợi) | vạch sáng | giao cắt sáng / sợi² | S (> 0 nhô) | B2 (< 0 hai biên tối) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 vùng li ti vân mây | 2 | 1.68 | 0.9 | 1.52 | 0.0 | None | 3.0 | 3.04 | None | None |
| 2 xước dài li ti | 14 | 3.46 | 0.29 | 0.83 | 2.5 | 0.33 | 1.0 | 1.19 | 0.04 | -0.62 |
| 3 hõm / khoét / ngấn (gouge → scratch, QĐ 213 / 214) | 6 | 0.55 | 0.25 | 0.15 | 1.0 | 0.23 | 0.0 | 0.0 | 0.03 | -0.11 |
| 4 khá nhỏ — chưa gọi xước | 11 | 1.23 | 0.37 | 0.3 | 1.0 | 0.34 | 0.0 | 0.0 | 0.36 | 0.17 |
| nhô (OTHER) | 4 | 2.59 | 0.54 | 1.58 | 11.0 | 0.16 | 1.0 | 2.1 | 0.32 | -0.85 |
| 3b ngấn nhẹ giữa scratch – gouge | 2 | 2.17 | 0.57 | 1.53 | 1.0 | 0.1 | 1.0 | 2.52 | 1.0 | None |
| rộp nhô nhẹ (vật liệu đổi theo thời gian) | 1 | 5.6 | 1.59 | 8.88 | 3.0 | 1.25 | 5.0 | 1.58 | 0.11 | 1.4 |

## 2. Từng ô
| Ô | id | Nhóm Andy | Mô tả Andy (tin) | dài × rộng (sợi) | vết tối · k/c | vạch sáng · giao cắt | S · B2 | Đề xuất |
|---|---|---|---|---|---|---|---|---|
| 1 | A2-001 | 1 vân mây | V rõ (#1498) · đúng mắt Andy (#1500) · nhóm 1 vân mây (#1522) | 1.68 × 0.8 | 0.0 · None | 3 · 3.7 | None · None | khớp số: rộng ≥ 0,8 sợi · 0 vết tối · ≥ 3 vạch sáng · giao cắt sáng ≥ 2,4 → DENSE_REGION scratch |
| 2 | A1-157 | 4 nhỏ, chưa xước | — | 1.34 × 0.22 | 1.0 · None | 1 · 0.0 | -0.39 · -0.25 | ngắn 1.34 × 0.22 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 3 | A3-019 | 3 khoét / ngấn | cùng vết với 23, 31 (#1498) · nhóm 3 khoét / ngấn | 0.64 × 0.25 | 1.0 · None | 0 · 0.0 | None · None | ngắn 0.64 × 0.25 sợi — khoét / ngấn (scratch, QĐ 213 / 214); số cỡ CHỒNG nhóm 4 → cần chỉ số độ sâu / tương phản |
| 4 | A1-136 | 4 nhỏ, chưa xước | — | 0.58 × 0.1 | 0.0 · None | 0 · 0.0 | None · None | ngắn 0.58 × 0.1 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 5 | A2-017 | 2 xước dài | — | 4.11 × 0.32 | 7.0 · 0.38 | 3 · 1.5 | 0.02 · -0.62 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R); li ti vi mô (giao cắt sáng > 0) → chỉ cờ, không gọi vùng (QĐ 300) |
| 6 | A3-046 | 2 xước dài | xước dọc LineVue thường, phóng to thấy li ti, mắt gom lại (#1509) · nhóm 2 | 3.57 × 0.33 | 5.0 · 0.5 | 3 · 1.72 | 0.09 · -1.36 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R); li ti vi mô (giao cắt sáng > 0) → chỉ cờ, không gọi vùng (QĐ 300) |
| 7 | A1-102 | 4 nhỏ, chưa xước | — | 2.38 × 0.59 | 2.0 · 0.17 | 0 · 0.0 | None · None | ngắn 2.38 × 0.59 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 8 | A1-142 | 4 nhỏ, chưa xước | — | 0.52 × 0.17 | 0.0 · None | 1 · 0.0 | None · 0.96 | ngắn 0.52 × 0.17 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 9 | A1-089 | nhô (OTHER) | nhô lên (#1519) | 1.78 × 0.39 | 5.0 · 0.15 | 1 · 1.45 | 0.29 · -1.86 | OTHER (nhô) — S > 0 + B2 < 0 khớp; chờ khảo sát loại nhô |
| 10 | A3-048 | 3b ngấn nhẹ | ngấn nhẹ giữa scratch và gouge (#1526) | 0.8 × 0.35 | 2.0 · 0.1 | 0 · 0.0 | 1.0 · None | ngấn nhẹ 0.8 × 0.35 sợi — số GIỐNG vân mây (rộng ≥ 0,57 · giao cắt sáng > 2) → luật K1 sẽ gọi nhầm vùng; cần thêm chỉ số độ sâu / hình ngấn |
| 11 | A3-061 | 4 nhỏ, chưa xước | giống 2, 4 — nhỏ, chưa gọi xước (#1526) | 1.23 × 0.64 | 1.0 · None | 0 · 0.0 | None · None | ngắn 1.23 × 0.64 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 12 | A3-040 | 4 nhỏ, chưa xước | nhiều chấm chân li ti nhưng hội tụ 1 vết → R (#1507) · xước dọc đặc trưng = 1 vết (QĐ 300) · nhóm 4 khá nhỏ (#1523) | 0.69 × 0.3 | 1.0 · None | 0 · 4.93 | 0.87 · -0.35 | ngắn 0.69 × 0.3 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 13 | A3-043 | 4 nhỏ, chưa xước | — | 1.29 × 0.3 | 1.0 · None | 1 · 0.0 | -0.4 · -0.07 | ngắn 1.29 × 0.3 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 14 | A3-021 | 3 khoét / ngấn | giống 3, 23 — khoét / ngấn (#1526) | 0.48 × 0.28 | 1.0 · None | 0 · 0.0 | None · None | ngắn 0.48 × 0.28 sợi — khoét / ngấn (scratch, QĐ 213 / 214); số cỡ CHỒNG nhóm 4 → cần chỉ số độ sâu / tương phản |
| 15 | A1-022 | 2 xước dài | — | 2.42 × 0.19 | 2.0 · 1.29 | 0 · 0.0 | 0.16 · -0.57 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R) |
| 16 | A2-020 | 2 xước dài | — | 1.77 × 0.36 | 1.0 · None | 0 · 0.0 | 0.5 · -0.57 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R) |
| 17 | A1-154 | 2 xước dài | máy không sai khi nhìn kỹ, mắt người gom 1 vết (#1507) · xước dọc LineVue thường (#1509) · nhóm 2 | 3.56 × 0.22 | 1.0 · None | 1 · 2.57 | -0.01 · -0.87 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R); li ti vi mô (giao cắt sáng > 0) → chỉ cờ, không gọi vùng (QĐ 300) |
| 18 | A1-150 | 4 nhỏ, chưa xước | — | 1.47 × 0.66 | 1.0 · None | 1 · 1.03 | 0.43 · None | ngắn 1.47 × 0.66 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 19 | A1-101 | 4 nhỏ, chưa xước | giống 2, 4 — nhỏ, chưa gọi xước (#1526) | 1.35 × 0.58 | 5.0 · 0.31 | 0 · 0.0 | None · None | ngắn 1.35 × 0.58 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 20 | A1-092 | nhô (OTHER) | không phải scratch: vật liệu dư nhô / rỗ, chấm nhô dọc cạnh cáp (#1508) → OTHER (#1513) · nhô (#1519) | 2.37 × 0.46 | 11.0 · 0.14 | 1 · 1.83 | 0.81 · -0.69 | OTHER (nhô) — S > 0 + B2 < 0 khớp; chờ khảo sát loại nhô |
| 21 | A3-049 | 4 nhỏ, chưa xước | giống 2, 4 — nhỏ, chưa gọi xước (#1526) | 0.52 × 0.37 | 3.0 · 0.37 | 0 · 0.0 | 0.36 · 0.42 | ngắn 0.52 × 0.37 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 22 | A2-038 | 1 vân mây | V rõ (#1498) · đúng mắt Andy (#1500) · nhóm 1 vân mây (#1522) · cùng ảnh ô 1 | 1.68 × 1.0 | 0.0 · None | 3 · 2.38 | None · None | khớp số: rộng ≥ 0,8 sợi · 0 vết tối · ≥ 3 vạch sáng · giao cắt sáng ≥ 2,4 → DENSE_REGION scratch |
| 23 | A3-014 | 3 khoét / ngấn | cùng vết với 3, 31 · nhóm 3 | 0.58 × 0.23 | 1.0 · None | 0 · 0.0 | None · None | ngắn 0.58 × 0.23 sợi — khoét / ngấn (scratch, QĐ 213 / 214); số cỡ CHỒNG nhóm 4 → cần chỉ số độ sâu / tương phản |
| 24 | A1-114 | 3b ngấn nhẹ | V — nhóm > 6 vết li ti (#1498) · đúng mắt Andy (#1500) → ngấn nhẹ giữa scratch và gouge (#1526) | 3.54 × 0.79 | 0.0 · None | 2 · 5.04 | None · None | ngấn nhẹ 3.54 × 0.79 sợi — số GIỐNG vân mây (rộng ≥ 0,57 · giao cắt sáng > 2) → luật K1 sẽ gọi nhầm vùng; cần thêm chỉ số độ sâu / hình ngấn |
| 25 | A1-078 | 2 xước dài | xước dọc đặc trưng = 1 vết (QĐ 300) · nhóm 2 | 4.16 × 0.35 | 7.0 · 0.38 | 3 · 1.37 | 0.04 · -0.55 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R); li ti vi mô (giao cắt sáng > 0) → chỉ cờ, không gọi vùng (QĐ 300) |
| 26 | A1-164 | 2 xước dài | — | 3.65 × 0.27 | 1.0 · None | 2 · 1.0 | 0.01 · -0.86 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R); li ti vi mô (giao cắt sáng > 0) → chỉ cờ, không gọi vùng (QĐ 300) |
| 27 | A1-130 | rộp nhô nhẹ | V; bản chất deposit overheating / bỏng rộp, hiện scratch (#1498, #1504) → rộp NHÔ lên, không phải lõm, do vật liệu thay đổi theo thời gian, rất nhẹ (#1526) | 5.6 × 1.59 | 3.0 · 1.25 | 5 · 1.58 | 0.11 · 1.4 | rộp nhô rất nhẹ: S 0,11 (≈ 0) · B2 +1,4 (biên SÁNG — ngược luật nhô của B2) → S / B2 không bắt được nhô rất nhẹ; vùng rộng 8,9 sợi² |
| 28 | A1-098 | 2 xước dài | lõm (#1518) · nhóm 2 (#1522) | 4.65 × 0.52 | 12.0 · 0.24 | 2 · 0.42 | None · None | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R); li ti vi mô (giao cắt sáng > 0) → chỉ cờ, không gọi vùng (QĐ 300) |
| 29 | A1-105 | nhô (OTHER) | V (#1498) → nhô lên, nhiều chấm li ti nhô (#1518) → OTHER tới khi khảo sát loại nhô (#1521, QĐ 301) | 3.46 × 0.61 | 22.0 · 0.18 | 1 · 2.37 | None · None | OTHER (nhô) — S > 0 khớp; chờ khảo sát loại nhô |
| 30 | A3-056 | 4 nhỏ, chưa xước | — | 0.49 × 0.49 | 4.0 · 0.41 | 0 · 0.0 | None · 1.02 | ngắn 0.49 × 0.49 sợi — chưa gọi xước; cỡ chồng nhóm 3 → cần chỉ số độ sâu / tương phản để tách |
| 31 | A3-036 | 3 khoét / ngấn | cùng vết với 3, 23 · nhóm 3 | 0.64 × 0.25 | 1.0 · None | 0 · 0.0 | None · None | ngắn 0.64 × 0.25 sợi — khoét / ngấn (scratch, QĐ 213 / 214); số cỡ CHỒNG nhóm 4 → cần chỉ số độ sâu / tương phản |
| 32 | A1-009 | 2 xước dài | — | 2.88 × 0.14 | 0.0 · None | 0 · 0.0 | None · None | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R) |
| 33 | A1-162 | 2 xước dài | máy không sai khi nhìn kỹ, mắt người gom 1 vết (#1507) · xước dọc LineVue thường (#1509) · nhóm 2 | 3.65 × 0.29 | 5.0 · 0.14 | 1 · 3.81 | 0.92 · -0.88 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R); li ti vi mô (giao cắt sáng > 0) → chỉ cờ, không gọi vùng (QĐ 300) |
| 34 | A3-039 | 2 xước dài | xước dọc đặc trưng = 1 vết (QĐ 300) · nhóm 2 | 2.3 × 0.27 | 3.0 · 0.17 | 1 · 1.6 | 0.04 · -2.16 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R); li ti vi mô (giao cắt sáng > 0) → chỉ cờ, không gọi vùng (QĐ 300) |
| 35 | A4-001 | 2 xước dài | lõm xuống — scratch (#1517) · nhóm 2 (#1522) | 3.36 × 0.27 | 11.0 · 0.24 | 0 · 0.0 | 0.06 · -0.19 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R) |
| 36 | A1-116 | nhô (OTHER) | nhô lên — 2 biên có bóng (#1517, #1519) | 2.81 × 0.74 | 11.0 · 0.46 | 2 · 2.89 | 0.32 · -0.85 | OTHER (nhô) — S > 0 + B2 < 0 khớp; chờ khảo sát loại nhô |
| 37 | A3-057 | 3 khoét / ngấn | — | 0.52 × 0.51 | 3.0 · 0.37 | 0 · 0.0 | 0.27 · 0.51 | ngắn 0.52 × 0.51 sợi — khoét / ngấn (scratch, QĐ 213 / 214); số cỡ CHỒNG nhóm 4 → cần chỉ số độ sâu / tương phản |
| 38 | A3-011 | 3 khoét / ngấn | — | 0.31 × 0.22 | 2.0 · 0.1 | 0 · 0.0 | -0.21 · -0.73 | ngắn 0.31 × 0.22 sợi — khoét / ngấn (scratch, QĐ 213 / 214); số cỡ CHỒNG nhóm 4 → cần chỉ số độ sâu / tương phản |
| 39 | A1-055 | 2 xước dài | — | 2.33 × 0.28 | 0.0 · None | 0 · 0.0 | None · None | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R) |
| 40 | A1-167 | 2 xước dài | — | 1.54 × 0.42 | 2.0 · 0.33 | 1 · 3.08 | -0.98 · 0.16 | khớp: dài ≥ 1,5 sợi · rộng ≤ 0,45 → 1 box xước dài (R); li ti vi mô (giao cắt sáng > 0) → chỉ cờ, không gọi vùng (QĐ 300) |

## 3. Kết luận — nên thế nào (cập nhật Andy Tin #1526)
| # | Kết luận | Căn cứ số | Đề xuất |
|---|---|---|---|
| K1 | **Vùng vân mây (1 · 22): 0 vết tối + nhiều vạch sáng + box rộng** — nhưng **ngấn nhẹ 10 · 24 có số gần giống** (rộng 0,57–0,79 · giao cắt sáng 2,5–5,0) | Andy Tin #1526: 24 = ngấn nhẹ (không phải vân mây) — số rộng / vạch sáng **không đủ** tách | Luật 3 số K1 **chưa dùng được**; cần thêm chỉ số hình (ngấn = 1 rãnh có đáy ↔ vân mây = mạng vạch rải) — thử với số 'hội tụ một đường' (EXP-115) + độ sâu |
| K2 | **Xước dài li ti (nhóm 2) = 1 vết, không gọi vùng** | dài 3,5 · rộng 0,29 sợi (thon ~12 lần) · giao cắt sáng > 0 ở 9 / 14 ô | **Dài ≥ 1,5 sợi và rộng ≤ 0,45 sợi → R (1 box)**; giao cắt chỉ là cờ 'li ti vi mô' (QĐ 300) — sửa lỗi EXP-114 |
| K3 | ~~Ô 24 vào nhóm 1~~ → **Andy: 24 = ngấn nhẹ** | đề xuất cũ của Claude dựa số giống nhóm 1 → **sai** | bài học: 3 số đơn giản nhầm ngấn nhẹ thành vân mây |
| K4 | **Ô 27 = rộp NHÔ rất nhẹ** (vật liệu đổi theo thời gian) — **S 0,11 · B2 +1,4 không bắt được** (B2 biên sáng ngược luật nhô) | n = 1 | Nhô **rất nhẹ / rộng** khác nhô dạng vạch (9 · 20 · 36): S / B2 chỉ hợp vạch hẹp; rộp diện rộng cần chỉ số khác (độ cong bề mặt theo vùng) |
| K5 | **Nhô dạng vạch / chấm (9 · 20 · 29 · 36) tách bằng S + vết tối dày sát** | S 0,29–0,81 ↔ nhóm 2 trung vị 0,04 · vết tối 11 · k/c 0,16 sợi ↔ 2,5 · 0,33 | Cờ 'nghi nhô': S > 0,25 **và** k/c vết tối < 0,2 sợi; B2 không tách nhô ↔ xước dài |
| K6 | **Nhóm 3 (khoét / ngấn, 6 ô) ↔ nhóm 4 (nhỏ chưa gọi xước, 11 ô): cỡ chồng nhau** | nhóm 3: 0,55 × 0,25 sợi · diện tích 0,15 · S 0,03 · B2 −0,11; nhóm 4: 1,23 × 0,37 · 0,30 · S 0,36 · B2 +0,17 — nhóm 4 **to hơn**; S / B2 khác nhẹ (n nhỏ) | **Không bỏ vết theo cỡ** (EXP-113 §2.4 đúng); đo **độ sâu / tương phản hõm** — README mới |

**Tóm lại:** số hiện có **đủ** cho 2 việc: (K2) giữ xước dài li ti là 1 vết · (K5) cờ nghi nhô dạng vạch / chấm. **Chưa đủ** cho: vân mây ↔ ngấn nhẹ (K1 / K3), rộp nhô rất nhẹ (K4), khoét / ngấn ↔ vết nhỏ chưa gọi xước (K6) — cả ba cần **chỉ số hình khối / độ sâu**, không phải độ sáng hay cỡ. Luật hiệu chỉnh trên chính 40 ô → phải kiểm tập mới trước khi ghi REF-018.

## 4. Gom thô theo quyết định người — ngưỡng máy ↔ mắt thường (Andy Tin #1527)
Andy (nguyên văn): *"tôi mô tả chi tiết là để so thông số máy và mắt người … con người không cần phải quá chi tiết nhìn qua kính hiển vi, vì auto label và review bằng mắt thường. vấn đề cần xác định là ngưỡng của máy và ngưỡng nhìn thấy người … có ngưỡng gom nó như thế nào là 1 vết, hay là ngưỡng giữa gouge và scratch … không cần phải chia ra quá chi tiết"*.
Gom 33 ô (bỏ trùng 23 · 31): **A 1 vết scratch** (nhóm 2 + khoét / ngấn + ngấn nhẹ) 20 · **B vùng li ti** 2 · **C chưa gọi lỗi (nhỏ)** 11 · **D nhô / OTHER** 5. Ngưỡng 1 số tốt nhất ([nguong_gom.py](nguong_gom.py), số có sẵn + tương phản vết EXP-067):

| Quyết định người | Số tách tốt nhất | Ngưỡng | Đúng |
|---|---|---|---|
| Q2 **1 vết hay vùng** (A ↔ B) | bề rộng box (sợi) | **rộng < 0,8 sợi → 1 vết** | 22 / 22 (B chỉ 2) |
| Q3 **xước (lõm) hay nhô** (A ↔ D) | bề rộng · tương phản vết tối max | rộng ≤ 0,52 sợi · tương phản ≤ 0,67 → xước | 22–23 / 25 |
| Q1 **có gọi lỗi không** (A + B ↔ C) | chiều dài (sợi) | dài ≥ 1,5 sợi → lỗi | 27 / 33 — **khoét ngắn (3 · 10 · 14 · 37 · 38) bị trượt** |

**Cây quyết định gom (đề xuất, thang người QĐ 300):**
1. rộng ≥ 0,8 sợi **và** ≤ 1 vết tối → **vùng li ti** (DENSE_REGION) — 2 / 2.
2. rộng ≤ 0,52 sợi **và** dài ≥ 1,5 sợi **và** tương phản tối ≤ 0,67 → **1 vết scratch, tự gán** — **12 / 12 đúng, 0 nhầm** (mọi chi tiết li ti bên trong = cờ vi mô, không tách).
3. dài < 1,5 sợi → **người xem**: khoét / ngấn (lỗi) hay nhỏ chưa gọi xước — 12 ô (5 A + 7 C); số hiện có không tách được → cần độ sâu.
4. còn lại (rộng 0,52–0,8 · tương phản cao) → **người xem, nghi nhô** — 12 ô (5 D + 4 C + 3 A: 24 · 28 · 35).
→ **Tự gán chắc 14 / 33 ô, 0 nhầm**; 19 ô vào hàng người xem (không ô nào bị gán sai lớp). Ngưỡng gom "1 vết": **mọi mảnh nằm trong dải rộng ≤ 0,5 sợi, dài ≥ 1,5 sợi = 1 vết** — không cần đếm mảnh li ti. Gouge ↔ scratch **không cần ngưỡng** (đã gộp, QĐ 213 / 214); ranh giới cần là **dài 1,5 sợi** (ngắn → người xem).
⚠️ Ngưỡng hiệu chỉnh trên chính 33 ô (B chỉ 2) → kiểm tập mới (≈ 10 mẫu vân mây LineVue + V4 pilot) trước khi ghi REF-018 (Phần D chỉ gắn cờ / xếp hàng người xem).

## 5. Máy đã tách được ngưỡng chưa? — trả lời bằng số (Andy Tin #1528; Andy đồng ý cây gom → QĐ 302)
| Quyết định | Số đo | Kết quả | Máy tách được chưa? | Cần gì |
|---|---|---|---|---|
| **Bước 2 — 1 vết scratch tự gán** (xước dài, thon) | rộng ≤ 0,52 · dài ≥ 1,5 · tương phản ≤ 0,67 | **12 / 12 đúng, 0 nhầm**; P cận dưới KTC 95 % = **0,74** (n = 12) | **ĐƯỢC — có tín hiệu chắc nhất** | kiểm tập mới để KTC hẹp lại (≥ 30 ô) |
| **Q2 — vùng hay 1 vết** | bề rộng box | 22 / 22, nhưng **B chỉ 2 ô** (rộng 0,80 · 1,00) và ô 24 (A) rộng **0,79** → **khoảng cách ngưỡng 0,01 sợi** | **CHƯA** — đúng nhưng không có biên an toàn | **thêm mẫu**: ~10 vùng vân mây LineVue (Andy nói có) |
| **Q3 — xước hay nhô** | bề rộng · tương phản tối | AUC **0,91** (rộng) · 22–23 / 25 sai 24 · 28 · 35; D chỉ 5 ô | **TÍN HIỆU, chưa chắc** | **thêm mẫu nhô** (~15–20) |
| **Q1 — có gọi lỗi không** (khoét ngắn ↔ nhỏ chưa gọi xước) | dài · rộng · tương phản · px vết | trong nhóm ngắn < 1,5 sợi: khoét (3 · 10 · 14 · 37 · 38) ↔ nhỏ (10 ô) — **không số nào tách**: tương phản 0,25–0,55 ↔ 0–0,84 · rộng 0,22–0,51 ↔ 0,10–0,66 | **KHÔNG** | **chỉ tiêu mới**: độ sâu hõm (đáy tối + viền sáng trên lát cắt ngang, cho vết ngắn) — README mới |
**Tóm lại:** máy **đã tách được 1 việc** (tự gán xước dài thon, 12 / 12) · **2 việc cần thêm mẫu** (vùng li ti, nhô) · **1 việc cần chỉ tiêu mới** (khoét ngắn ↔ vết nhỏ chưa gọi lỗi).

## 6. Kiểm mù cây gom QĐ 302 trên tấm mở rộng 34 ô (Andy chấm, Tin #1531)
Tấm: [tam_cham_mo_rong_ANDY.xlsx](figs/tam_cham_mo_rong_ANDY.xlsx) · so: [so_tam_mo_rong.py](so_tam_mo_rong.py) → [figs/tam_mo_rong_ket_qua.csv](figs/tam_mo_rong_ket_qua.csv). Nhãn Andy (gom): V vùng li ti 8 · R 1 vết 4 · **R_gop "v nhưng mắt người gộp 1 vết" 4** · deposit / dộp overheat 8 · abrasion 5 · nhô 2 · khác 3.

| Nhóm máy (cây QĐ 302) | n | Andy chấm | Đúng? |
|---|---|---|---|
| B1 **vùng li ti** (rộng ≥ 0,8 · ≤ 1 vết tối) | 4 | deposit 1 · abrasion 2 · khác 1 | **0 / 4 — SAI** (bắt mảng abrasion / deposit rộng) |
| B2 **1 vết scratch tự gán** | 3 | R_gop 2 · V 1 | 2 / 3 (cộng 40 ô: **14 / 15**) |
| B3 ngắn → người xem | 7 | R 3 · R_gop 2 · V 2 | (người xem) — toàn scratch |
| B4 nghi nhô → người xem | 20 | deposit 7 · **V 5** · abrasion 3 · nhô 2 · khác 2 · R 1 | (người xem) — 14 / 20 không phải scratch thường |
**Andy V (8 ô) máy KHÔNG ô nào gọi V** (vào B4 5 · B3 2 · B2 1).

**Đọc số:**
1. **Luật vùng li ti B1 SAI khi gặp mọi lớp:** 40 ô chỉ có scratch → "rộng + 0 vết tối" đúng 2 / 2; tấm mở rộng có deposit / abrasion → mảng rộng sáng bị gọi vùng (0 / 4). → **phải biết lớp trước** (scratch ↔ deposit ↔ abrasion) rồi mới gom.
2. **Vùng li ti Andy ở tấm mới KHÁC ô 1 / 22:** rộng 0,23–1,13 sợi (trung vị ≈ 0,5), **vết tối nhiều** (2–23), tương phản 0,42–0,77 — ô 1 / 22 có 0 vết tối. → "0 vết tối" **không phải** dấu hiệu chung của vùng li ti; số rộng chồng với xước dài (40 ô: rộng 0,32–0,52). → **Q2 vùng ↔ 1 vết: máy CHƯA tách được — xác nhận bằng kiểm mù.**
3. **R_gop** (4 ô: 11 · 12 · 13 · 16): Andy thấy li ti nhưng gộp 1 vết — đúng QĐ 300; máy gọi 1 vết 2 / 4, còn lại vào "ngắn".
4. **B2 tự gán 1 vết vẫn giữ:** 14 / 15 tổng (sai: ô 8 Andy V) → P ≈ 0,93, cận dưới KTC 95 % ≈ 0,68.
5. Nay có **10 mẫu vùng li ti** (1 · 22 + 8 ô tấm mới) — đủ để chạy EXP-115 (thang người · hội tụ một đường) **sau cổng lớp**.

## 7. Nhóm C "nhỏ chưa gọi lỗi" — Andy quyết từng ô (ALN-313 a · QĐ 307, Tin #1557)
| Ô | id | dài × rộng (sợi) | vết tối · vết sáng | Andy |
|---|---|---|---|---|
| 2 | A1-157 | 1.34 × 0.22 | 1.0 · 1.0 | **1 vẽ scratch** |
| 4 | A1-136 | 0.58 × 0.1 | 0.0 · 0.0 | 3 không vẽ |
| 7 | A1-102 | 2.38 × 0.59 | 2.0 · 0.0 | 3 không vẽ |
| 8 | A1-142 | 0.52 × 0.17 | 0.0 · 0.0 | **1 vẽ scratch** |
| 11 | A3-061 | 1.23 × 0.64 | 1.0 · 1.0 | 3 không vẽ |
| 12 | A3-040 | 0.69 × 0.3 | 1.0 · 1.0 | **1 vẽ scratch** |
| 13 | A3-043 | 1.29 × 0.3 | 1.0 · 1.0 | **1 vẽ scratch** |
| 18 | A1-150 | 1.47 × 0.66 | 1.0 · 0.0 | 3 không vẽ |
| 19 | A1-101 | 1.35 × 0.58 | 5.0 · 6.0 | **1 vẽ scratch** |
| 21 | A3-049 | 0.52 × 0.37 | 3.0 · 3.0 | **1 vẽ scratch** |
| 30 | A3-056 | 0.49 × 0.49 | 4.0 · 2.0 | **1 vẽ scratch** |

**Kết quả:** vẽ scratch 7 · không vẽ 4 · OTHER 0. Nhóm C không còn là nhãn riêng — b3 (dài < 1,5 sợi) người chọn vẽ / không vẽ.
**Giả thuyết số (n = 11, chưa kiểm tập mới):** rộng 0,17–0,58 sợi → 7 / 7 vẽ; rộng 0,10 hoặc ≥ 0,59 → 4 / 4 không vẽ. Hình: [SC-20261114-19](../../docs/records/Andy_Note/Main%20reports/figs/SC-20261114-19_QD307/nhom_c_andy.png).

## 8. Vết ngắn < 1,5 sợi — vẽ sẵn + cờ (QĐ 309, Andy Tin #1563–#1565)
16 vết ngắn (ô 23 = 31 tính 1): Andy vẽ 13 (rộng 0,17–0,58) · không vẽ 3 (ô 4 · 11 · 18: rộng 0,10 · 0,64 · 0,66).
| Cách | Đúng | Accuracy | Công người |
|---|---|---|---|
| vẽ hết | 13 / 16 | 0,81 | xoá 3 |
| vẽ hết + cờ "nghi không vẽ" (rộng ngoài 0,15–0,58) | cờ 3 / 3 đúng | 1,00 (trong mẫu) | 13 xác nhận · 3 xoá có cờ |
Ngưỡng tạm, chọn trên chính mẫu — kiểm V4 pilot. Hình: [SC-20261114-21](../../docs/records/Andy_Note/Main%20reports/figs/SC-20261114-21_QD309/qd309_vet_ngan.png).

