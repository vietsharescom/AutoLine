# Phép chia gold Hydro (ALN-FID-001)
Sinh bằng `python -m autoline.split.hydro --config configs/projects/autoline.project.yaml --khoa`. Không sửa tay; đổi tham số → `hydro_split_v2` + phiên bản FID mới.

- [split_hydro_lock.json](split_hydro_lock.json): cụm → fold, sha256 `774c59f3387467c5fd3ab50018c53d3b18401014145b48ee542d35fc26176388` (chỉ tính phần gán cụm).
- [hydro_split_v1.csv](hydro_split_v1.csv): 4.798 khung, fold, trạng thái khung, cờ `drop_f0…f4`.
- S1 + K1, seed `20261029`, vùng đệm ±0,5 s (QĐ 36). Kiểm toàn vẹn 6 / 6, 0 vi phạm. R08 `ACCEPTED_RISK` (QĐ 35).

| Lớp (số nhóm) | F0 | F1 | F2 | F3 | F4 |
|---|---|---|---|---|---|
| bent strand | 3 | 3 | 3 | 3 | 3 |
| broken strand | 7 | 6 | 6 | 6 | 6 |
| crushed | 6 | 6 | 5 | 6 | 6 |
| deposit | 8 | 8 | 8 | 7 | 8 |
| long scratch | 4 | 5 | 5 | 5 | 5 |
| spaced strand | 16 | 17 | 16 | 16 | 16 |
| welded strand | 4 | 3 | 3 | 3 | 4 |

Khung `drop` theo fold chấm F0…F4: 522 · 668 · 560 · 676 · 676 (tổng 3.102). Box mất do đệm: 2.190 (EXP-012 lượt chính thức 1).
