# Báo cáo thử nghiệm ALN-EXP-065 (giữa kỳ, phiên 32) — Đặc tính kỹ thuật bề mặt từng lớp: đo lường + lượng hoá
Phiên bản: v0.1 · Ngày: 2026-11-09 · Người viết: Claude AutoLine · Người chia nhóm / duyệt: Andy Phan
Hồ sơ gốc: [README EXP-065](README.md) v0.3 APPROVED (QĐ 212) §8.0–8.13 · bảng chuẩn `configs/tieu_chuan_ky_thuat.yaml` → [Excel REF-018](../../docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx) (79 dòng) · tổng hợp + kế hoạch: [REF-018 v0.7 §8](../../docs/records/references/ALN-REF-018_20261109_DAC_TA_KY_THUAT_LOI_VA_TEN_LOP.md) · QĐ 212–215 · CA-040 / 041
Mức bằng chứng: **V0** = đo thật trên ảnh gốc (1 bộ / ít mẫu, chưa mẫu độc lập) · **V3** = giả thuyết. Chi phí 0 USD (CPU + GPU máy Andy).

## 1. Tóm tắt — đọc phần này là đủ
1. **Câu hỏi (Andy):** từng loại lỗi bề mặt LineVue (đối chiếu Hydro) có đặc tính gì **đo được bằng số**, phân biệt nhau đến đâu, ghi thành tiêu chuẩn kỹ thuật.
2. **Dữ liệu:** bộ ảnh cắt sạch 461 ảnh do **Andy chia lại nhóm** (50 ảnh chuyển, khoá `nhom_andy_v1_20261109.csv`) · Hydro chuyên gia 3 cáp (deposit 610 box · long scratch ~510 · crushed 399 · 7 lớp) · dải cáp Qwen + SAM 3 72 ảnh.
3. **Quyết định trong phiên:** QĐ 212 (định nghĩa abrasion: ma sát, càng to càng sáng càng nặng) · **QĐ 213** gộp gouge vào scratch (sâu / mất vật liệu / to không chênh, AUC 0,52–0,70) · **QĐ 214** tên xuất `scratch` · **QĐ 215** abrasion định nghĩa bằng số đo, sáng loá vân nguyên = không lỗi, không lớp crush LineVue.
4. **Kết quả chính (V0):**
   - **scratch:** vạch mảnh nhiều cạnh, không bóng — tách nền 0,88–0,90; LineVue ≈ Hydro trừ bóng mịn (0,92).
   - **abrasion:** sáng nổi + phá vân + bóng mịn — tách scratch / deposit / nền một phần (0,72–0,82); **không tách crush bằng bề mặt**; gần welded LV (chỉ khác cỡ); là **thang mức độ liên tục**.
   - **deposit:** tối, có màu, không bóng — tách nền 0,75–0,83; LV ≈ Hydro. **Mức deposit: chuẩn cỡ S1 Hydro không khớp nhãn (34,9 %), giả thuyết độ dày / che vân H-05 của Andy được ủng hộ (0,69–0,78).**
   - **welded LineVue ≠ welded Hydro** (phá vân 0,88); 39 % sát biên.
   - **GPT gọi "abrasion" đúng 15 %** (= "vùng rộng").
5. **Đo lường:** chuẩn hoá theo độ nhám (MAD × 1,4826), z = lệch ÷ độ nhám; **trừ nền theo sợi (v2, như chụp mạch xoá nền DSA)** — bám khe theo từng hàng, so cùng vị trí ngang trên sợi lành; thước + cách đặt cửa sổ riêng từng lớp ("mỗi lớp có đặc tính riêng").
6. **Sai sót tự phát hiện:** CA-040 (báo số pixel V0 trước khi xem hình) · **CA-041** (lặp: cửa sổ đo lòi ra ngoài box) → sửa, đo lại; **tấm kiểm từng ảnh thành bước bắt buộc**.
7. **Chưa làm (kế hoạch ALN-223…233):** vệt đen / mốc / bụi / thô (phần chính EXP-065) · bent ↔ crushed · spaced · broken · thang abrasion + loá ↔ mòn · deposit H-05 che vân · welded LV ↔ abrasion · fusion nhiều khung · chuẩn Hydro riêng · sửa nhãn.

## 2. Kết quả theo lớp (chi tiết README §8)
| Lớp | Thước (sợi) · đặt cửa sổ | Đặc trưng (trung vị) | Tách (AUC) | Không tách | Mục |
|---|---|---|---|---|---|
| scratch (+ gouge) | cả box | ngang 0,32 · cạnh 1,77 · bóng mịn 0,004 | nền 0,88–0,90 · deposit 0,88 · welded 0,96 | gouge | §8.2–8.4 |
| abrasion | 0,76 × 2,81 · sáng nhất | sáng nổi 2,41 · bóng mịn 0,12 · vân 0,96 | nền 0,72–0,75 · scratch 0,82 | crushed HY · welded LV | §8.9–8.10 |
| deposit | 1,17 × 3,07 · tối nhất | tối −25 · bão hoà +10 · không bóng | nền 0,75–0,83 · abrasion 0,78–0,81 · scratch 0,80–0,82 | deposit HY (cùng lớp) | §8.6, §8.9 |
| deposit — mức | cả box | light / important: tối −4 / −30 · cạnh 1,14 / 0,95 | H-05 0,69–0,78 | S1 cỡ 0,55–0,60 | §8.8 |
| welded LV | 2,86 × 7,95 · chi tiết | cạnh 1,42 · nhám 1,23 · trắng xám | nền 0,88 · welded HY phá vân 0,88 | abrasion LV | §8.9 |
| vị trí ngang | mask SAM 3 | d biên: abrasion 0,54 · scratch 0,77 · welded 0,57 (39 % sát biên) | abrasion vs scratch 0,64 | — | §8.13 |

![scratch](figs/dac_trung_scratch.png)
![gouge vs scratch](figs/gouge_vs_scratch.png)
![deposit Hydro light / important](figs/tam_kiem_deposit_hydro.png)
![abrasion — tấm kiểm sau sửa](figs/tam_kiem_abrasion.png)

## 3. Đo pixel v2 (trừ nền theo sợi)
v1 (một góc chung) thất bại — khe cong; **v2** bám khe từng hàng + nền theo vị trí ngang trên sợi: hết đường khe chéo trong bản đồ z; F082: đường mảnh Andy khoanh **giữ** ✅ · cụm xước trái **bắt** ✅ · "vết 1 = bóng khe" (giả thuyết Claude) **không chắc** — v2 đo nó tối hơn chính chỗ đó trên sợi lành (z −4,35) → **Andy nhìn quyết** (ALN-223).

![pixel v2 F082](figs/pixel/F082/v2_so_sanh.png)

## 4. Việc chờ Andy
1. Duyệt mắt đo pixel v2 (vết 1 F082 thật / bóng khe) — ALN-223.
2. Deposit: H-05 (độ dày / che vân) thay chuẩn cỡ S1? — ALN-229.
3. Welded LineVue: gộp abrasion hay giữ? F079 theo bên nào? — ALN-230 / 233.
4. Tên GPT "surface / strand abrasion" → abrasion hay scratch?
5. Sửa nhãn: 2 box băng dính (A7-006 / A8-006), box trùm kẹp / nền — ALN-233.

## 5. Giới hạn
Ít mẫu (deposit LV 29 · abrasion 47 · welded 36), 1 lượt chia nhóm của Andy, ngưỡng Youden chọn trên chính mẫu (lạc quan), box GPT lỏng cho đặc tính hình học, ảnh 2D không đo độ sâu / chiều cao thật (REF-018 §7.5), Hydro 33 px / sợi TẠM. Mọi ngưỡng TẠM — chỉ gắn cờ (QĐ 173 / 209).
