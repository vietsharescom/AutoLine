# Khảo sát ĐỦ lớp long scratch — Hydro (ALN-278, Andy Tin #1156)

Andy: *"kết quả khảo sát phải ghi lại từng image từng defect từng box khi test và thống kê lại. phải dựa trên dữ liệu thống kê chứ không đoán kết quả bằng 1 vài dữ liệu rời rạc. do vậy phải khảo sát all trong nhóm scratch của hydro mới ra được thông số đặc tính chung."*

**Phạm vi:** TẤT CẢ 515 box · 419 ảnh · 24 vết · 6 video · 142 box có mask chuyên gia. Không lấy mẫu. Không train, không gold, 0 USD.
**Tệp:** [scratch_hydro.xlsx](scratch_hydro.xlsx) (sheet `thong_ke` · `tung_vet` · `tung_box` · `cach_doc`) · [tung_box.csv](scratch_tung_box.csv) · [tung_vet.csv](scratch_tung_vet.csv) · [thong_ke.csv](scratch_thong_ke.csv).
**Sinh lại:** `python scripts/do_lop_day_du.py "long scratch"` → `python scripts/goc_truc_vet.py` → `python scripts/bang_khao_sat_lop.py "long scratch" SCRATCH`.
**Ảnh để tra:** `Andy1011/KHAO_SAT_DAC_TINH/01_scratch/HYDRO/anh_cat/` (tên = mã khung gốc + mã vết; Tin #1186 thay `cABLEhYDRO/SCRATCH_HYDRO_CAT`) · ảnh gốc `data/raw/cableinspect_ad/` (đường dẫn trong chi_muc.csv).

## Cách đo
- z = (giá trị − trung vị nền cùng video) ÷ MAD nền cùng video; nền = 2.213 cửa sổ cáp lành cùng cỡ box (6 / box, cách box > 2 sợi).
- **box** = lõi box co 15 % ∩ dải cáp · **mask** = mask chuyên gia Hydro (đúng hình vết).
- AUC vết ↔ nền (0,5 = không tách · 1 = tách hẳn) · "% vượt nền" = % box ngoài p90 (hoặc p10) của nền · "% vết đúng chiều" = % vết (trung vị các box) lệch đúng chiều so nền.

## Thống kê (V0, số máy — `scratch_thong_ke.csv`)
| Chỉ tiêu | Chiều | AUC box | **AUC mask** | mask p10 / p50 / p90 (z) | % box mask vượt nền | **% vết đúng chiều** |
|---|---|---|---|---|---|---|
| tỉ lệ pixel sáng | ↑ | 0,67 | **0,92** | 0,4 / 6,9 / 16,6 | 86 % | **95 %** |
| L* p90 (chỗ sáng nhất) | ↑ | 0,60 | **0,90** | −0,2 / 3,0 / 7,9 | 80 % | 91 % |
| độ nhám | ↑ | 0,73 | **0,89** | 0,2 / 3,2 / 6,9 | 71 % | **100 %** |
| năng lượng cạnh | ↑ | 0,71 | **0,89** | 0,2 / 3,1 / 6,4 | 72 % | **100 %** |
| L* tb | ↑ | 0,54 | 0,85 | −0,4 / 2,7 / 10,4 | 72 % | 86 % |
| hướng vân lệch sợi | ↑ | 0,51 | 0,80 | −1,5 / 4,6 / 15,0 | 68 % | 82 % |
| b* (vàng) | ↓ | 0,62 | 0,76 | −3,8 / −1,5 / 0,7 | 49 % | 86 % |
| L* p10 | ↑ | 0,42 | 0,72 | −1,2 / 1,4 / 2,9 | 42 % | 77 % |
| dải tối dọc sợi | ↓ | 0,42 | 0,69 | −2,5 / −0,8 / 0,8 | 30 % | 77 % |
| tỉ lệ pixel tối | ↓ | 0,41 | 0,65 | −2,3 / −1,0 / 1,2 | 20 % | 73 % |
| coh | ↓ | 0,49 | 0,60 | −4,9 / −1,2 / 4,3 | 40 % | 55 % |
| C* · bề rộng dải tối · chấm tối | — | ≤ 0,66 | ≤ 0,60 | | ≤ 21 % | 50–64 % |
| **góc trục vết lệch sợi (độ)** | ↑ | — | — | **10,4° / 16,3° / 32,0°** (140 mask) | 93 % > 10° | **100 % vết > 10°** |
| cỡ box (sợi) | | rộng 1,0 / 1,7 / 6,4 · dài 6,6 / 21,4 / 52,6 | | diện tích mask 1,9 / 8,3 / 24,8 sợi² | | |

## Đặc tính chung scratch Hydro (rút từ toàn bộ, chưa Andy duyệt)
1. **Sáng hơn nền** (kim loại bị cạo): tỉ lệ pixel sáng · L* p90 — 91–95 % vết.
2. **Nhám + nhiều cạnh**: 100 % vết.
3. **Cắt chéo sợi**: góc trục 10–32°, 100 % vết > 10° (bent Hydro 1,9°, 0 %).
4. **Ít vàng hơn nền** (b* ↓) 86 % vết · **không tối** (tỉ lệ tối, dải tối ↓).
5. **Mảnh + dài**: rộng ~1,7 sợi, dài ~21 sợi (trung vị box).
6. **Đo trên box gần như không tách được** (AUC ≤ 0,73) — box dài chứa chủ yếu cáp lành → **phải đo trên vùng đúng hình vết** (mask).

## Báo cáo cho Andy review từng hình (Tin #1159) — `python scripts/bao_cao_lop_hydro.py "long scratch" SCRATCH`
Sheet mới trong [scratch_hydro.xlsx](scratch_hydro.xlsx): **ket_luan** (+ hình phân bố) · **theo_cap** (C1 / C2 / C3, AUC C2 ↔ C1+C3, C1 ↔ C3) · **phan_tich_vet** (24 vết: đọc hết box, 3 chỉ tiêu nổi nhất, kiểu vết, ảnh mẫu có link, cột Andy_review) · **data** (515 dòng, cột 1 = mã ảnh cắt trong `KHAO_SAT_DAC_TINH/01_scratch/HYDRO/anh_cat` có link mở hình, mã vết, box, lượt quay, khung, mức, nền cáp, cỡ, mask, góc, z 14 chỉ tiêu mask + box, cột Andy_review). Hình: [figs/phan_bo_theo_cap.png](figs/phan_bo_theo_cap.png).
Kiểu vết (luật Claude từ số, chờ Andy): CẠO nhám 9 vết · TRẮNG kiểu sơn 11 vết · trung gian 4 vết. C2 khác C1+C3 rõ (AUC): L* tb 0,98 · L* p90 0,96 · coh 0,96 (vết C2 vân ĐỀU hơn nền sần) · tỉ lệ sáng 0,83 · b* 0,23 (ít vàng hơn) · tỉ lệ tối 0,24. Giống nhau: nhám (0,62), cạnh (0,60), góc trục (0,50).

## Theo cáp (Andy Tin #1158: Cable 2 là cáp khác, scratch trắng kiểu sơn)
| Cáp | Nền: L* · C* · coh toàn dải (EXP-095) | Vết có mask | tỉ lệ sáng z (trung vị vết) | L* tb z | nhám z | góc trục |
|---|---|---|---|---|---|---|
| C1 | 68,6 · 2,2–2,8 · 0,84–0,85 (sạch, vân đều) | 6 | 4,1 | 1,5 | **5,8** | 10–32° |
| **C2** | **60,8 · 3,6–4,5 · 0,59–0,61** (tối, sần, vân rối) | 7 | **13,3** | **8,7** | 4,3 | 11–33° |
| C3 | 70,2–72,8 · 2,8–3,0 · 0,82–0,86 | 9 | 10,5 | 2,6 | 2,5 | 13–29° |
→ Cỡ + góc giống nhau (đều cắt chéo sợi); **khác ở màu**: C2 trắng rất sáng (kiểu sơn) trên nền tối, C1 nổi bằng nhám (cạo). Mask chuyên gia chỉ có ở video 01 mỗi cáp (video 02 / 03 chỉ box). C1_004_03 · C1_005_01: mask gần 0 mọi chỉ tiêu (vết rất mờ — cần Andy xem).

Giới hạn: chỉ 24 vết / 6 video (Cable 1–3); mask chuyên gia chỉ 142 / 515 box; "chiều" chọn theo dữ liệu mask; chưa so lớp khác cùng cách đo đủ (bent / crushed … sẽ làm cùng quy trình ALN-278); chưa có LineVue.

## Xác suất (Andy Tin #1172) — `python scripts/xac_suat_scratch.py`
Ngưỡng mỗi chỉ tiêu = p95 (hoặc p5) của 2.213 cửa sổ cáp lành → P(báo nhầm trên cáp lành) = 5 % / chỉ tiêu. P(vết vượt) tính trên 142 box có mask chuyên gia.

| Chỉ tiêu | Ngưỡng z | P(vết vượt) mask | box | C1 | C2 | C3 |
|---|---|---|---|---|---|---|
| tỉ lệ pixel sáng ↑ | +3,15 | **78 %** | 17 % | 49 % | 88 % | 93 % |
| L* p90 ↑ | +1,86 | 77 % | 21 % | 53 % | 100 % | 78 % |
| nhám ↑ | +2,37 | 67 % | 29 % | 63 % | 80 % | 61 % |
| hướng vân lệch ↑ | +3,27 | 59 % | 16 % | 44 % | 57 % | 71 % |
| b* ↓ | −2,01 | 37 % | 14 % | 19 % | 65 % | 31 % |

| Luật kết hợp | P(bắt vết, mask) | vết đạt (≥ ½ box) | **P(báo nhầm cáp lành)** | C1 | C2 | C3 |
|---|---|---|---|---|---|---|
| sáng HOẶC nhám | 87 % | 91 % | 9,0 % | 63 % | 92 % | 100 % |
| **≥ 2 trong {sáng, nhám, L* p90, b* ↓, hướng vân}** | **84 %** | **91 %** | **4,9 %** | 60 % | 98 % | 92 % |
| ≥ 3 trong 5 | 77 % | 86 % | 1,2 % | 56 % | 90 % | 83 % |
| sáng VÀ nhám | 58 % | 68 % | 1,0 % | 49 % | 75 % | 54 % |
| + góc trục ≥ 10° (riêng, mask) | 93 % mask · 100 % vết | | (bent 0 %) | | | |

Giới hạn: cửa sổ nền cùng cỡ BOX (lớn hơn mask) → P báo nhầm cho vùng nhỏ cỡ mask có thể cao hơn số trên; đo trên mask chuyên gia (chưa có thuật toán pixel); C1 thấp do 2 vết mờ (004_03 / 005_01).