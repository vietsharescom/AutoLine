# ALN-RPT-028 — Phụ lục H: mọi box GPT zero-shot đã vẽ trên ảnh HYDRO — thấy gì · cỡ · tên gọi · trúng lớp chuyên gia nào
ID: ALN-RPT-028-H | Version: v1.0 | Status: DONE | Date: 2026-11-06
Truy vết: [ALN-RPT-028](README.md) · cùng kiểu [ALN-RPT-026](../ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/README.md) / [ALN-RPT-027](../ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/README.md) (LineVue) · [ALN-REF-015](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) · ALN-EXP-017 · ALN-EXP-019 · LVL-EXP-037 (QĐ 128 đọc LVL chỉ đọc)
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)

Yêu cầu Andy (phiên 25, nguyên văn): *"báo cáo 028 khảo sát trên toàn bộ data hydro mà gpt đã detect đã thấy cụ thể những gì, tên gọi các lần, kích thước phân loại... làm tương tự báo cáo linvue ở trên"*.

**Cách làm:** gom mọi box / điểm GPT đã trả trên ảnh Hydro (chỉ đọc log, 0 USD, không gọi API) — script [hydro_gpt.py](hydro_gpt.py) → [hydro_gpt.json](hydro_gpt.json). Model `gpt-6.1-sol` zero-shot. Ảnh Hydro 1920 × 1080 (cùng cỡ LineVue) → dùng **cùng 3 nhóm bề rộng** box GPT: **< 20 · 20–40 · > 40 px** và cùng 4 hình (dài mảnh / ngắn nhỏ / gọn / to dày, như RPT-026). Khác LineVue: Hydro **có đáp án chuyên gia** → thêm "box GPT **trúng** vết lớp nào" (tâm box / điểm GPT trong box chuyên gia nới max(5 px, 0,25 × cạnh ngắn) — luật ghép tâm E1).

## 0. Trả lời ngắn
1. **GPT trên Hydro vẽ box TO:** 810 box · rộng trung vị **70 px** (LineVue 24 px) · **to dày 57 %** · chỉ **4 % rộng < 20 px** (LineVue 34 %). Vết chuyên gia Hydro cũng to: trong 226 khung E1, **0 vết rộng < 20 px**, 95 % > 40 px.
2. **Box to trúng vết thật, box nhỏ thì không:** box GPT prompt mở **> 40 px trúng vết chuyên gia 85 %** · 20–40 px **46 %** · **< 20 px: 1 / 15**. Tính chung **27 % box không trúng vết nào**.
3. **GPT tự tìm (prompt mở) trúng nhiều nhất:** deposit 105 · spaced 81 · broken 67 · welded 56 · crushed 55 · long scratch 51 · bent 29 box.
4. **Tên tự đặt (ít — 29 box / 11 tên):** *broken strand* 8 · *strand damage* 5 · *strand abrasion* 3 · *surface scratch / gouge / corrosion / abrasion* 2 mỗi tên. **Đúng nghĩa:** họ **xước** (abrasion / scratch / gouge) → **long scratch 8 / 11** (ủng hộ nhận xét Andy RPT-027) · **corrosion → deposit 4 / 4**. **Sai nghĩa:** *broken strand* **0 / 8** trúng broken thật (→ crushed 4, welded 2, deposit 2).
5. **Hỏi từng lớp một → GPT gần như luôn nói "có":** khung **không có** lớp được hỏi mà GPT vẫn báo có: welded **16 / 18**, crushed 8 / 18 (**17 / 18 khi kèm định nghĩa**), bent 8 / 20, broken 7 / 20 (khung không có broken nào). **Định nghĩa trong prompt không giúp** (crushed tệ hơn).
6. **Gọi tên trên box chuyên gia theo cỡ (EXP-017):** long scratch đúng cả 2 cỡ (6 / 6 · 59 / 66) · crushed kém ở cả 2 cỡ (4 / 18 · 25 / 69) · bent > 40 px 3 / 42 → **cỡ box không cứu được crushed / bent**.

## 1. Mọi lượt GPT trên ảnh Hydro
| Lượt | Prompt | Lượt gọi | Khung | Box / điểm | Box / lượt | Lượt có box | Khung sạch: lượt · có box |
|---|---|---|---|---|---|---|---|
| ALN-EXP-019 E1 Hydro (02/11) | v2.2 ×1, dải cáp (không hỏi tên) | 258 | 258 | 291 | 1,13 | 184 | 32 · 4 |
| ALN-EXP-019 E1 Hydro | v2.2 ×2 | 258 | 258 | 308 | 1,19 | 185 | 32 · 6 |
| LVL-EXP-037 H20 (19/10) | mở + tên tự đặt (box, cả ảnh) | 20 | 20 | 12 | 0,60 | 11 | 5 · 0 |
| LVL-EXP-037 H20 | mở + tên tự đặt (điểm) | 20 | 20 | 17 | 0,85 | 13 | 5 · 2 |
| LVL-EXP-037 H20 | hỏi từng lớp (box) — 7 lớp × 20 khung | 140 | 20 | 88 | 0,63 | 77 | 35 · 14 |
| LVL-EXP-037 H20 | hỏi từng lớp (điểm) | 140 | 20 | 112 | 0,80 | 84 | 35 · 15 |
| LVL-EXP-037 H20 | hỏi từng lớp + định nghĩa (box) | 140 | 20 | 111 | 0,79 | 86 | 35 · 15 |
| LVL-EXP-037 H20 | hỏi từng lớp + định nghĩa (điểm) | 140 | 20 | 137 | 0,98 | 86 | 35 · 19 |

Ngoài bảng: ALN-EXP-017 (gọi tên trên 236 box chuyên gia — §6, đã ở RPT-028 §A) · Auto_Label CAL (*GPT-6 Astra*, model khác — không gộp). "Khung sạch" = khung không có vết chuyên gia.

## 2. GPT thấy vết dày hay mảnh (810 box)
| Hình box GPT | Hydro | LineVue (RPT-026) |
|---|---|---|
| dài mảnh | 40 (5 %) | 644 (43 %) |
| ngắn nhỏ | 103 (13 %) | 269 (18 %) |
| gọn / vừa | 206 (25 %) | 342 (23 %) |
| **to dày** | **461 (57 %)** | 254 (17 %) |
| Bề rộng < 20 / 20–40 / > 40 px | **33 / 200 / 577** (4 / 25 / 71 %) | 34 / 31 / 35 % (box có tên) |
| Rộng × dài trung vị | **70 × 177 px** | 24 × 128 px |

Theo prompt: E1 v2.2 ×1 rộng TV 72 px · ×2 65 px · hỏi từng lớp 93 px · kèm định nghĩa 61 px · mở + tên (cả ảnh) **99 × 420 px** (11 / 12 to dày).

**Cỡ vết chuyên gia trong 226 khung E1** (đáp án): long scratch 0 / 7 / 31 · crushed 0 / 7 / 37 · broken 0 / 13 / 58 · deposit 0 / 4 / 53 · welded 0 / 0 / 33 · spaced 0 / 0 / 122 · bent 0 / 2 / 22 (< 20 / 20–40 / > 40 px) → **Hydro không có vết < 20 px** — khác hẳn LineVue.

## 3. Box GPT (prompt mở) trúng vết lớp nào — theo bề rộng và hình
![Hydro rộng × lớp](figs/h5_hy_rong_x_lop.png)

| Bề rộng box GPT | Box | Trúng vết chuyên gia | Không trúng | Lớp trúng nhiều nhất |
|---|---|---|---|---|
| < 20 px | 15 | **1 (7 %)** | 14 | crushed 1 |
| 20–40 px | 159 | 73 (46 %) | 86 | deposit 22 · broken 13 · long scratch 12 · spaced 11 · crushed 11 |
| **> 40 px** | 437 | **370 (85 %)** | 67 | deposit 83 · spaced 70 · welded 56 · broken 54 · crushed 43 · long scratch 39 · bent 25 |
| **Tổng** | 611 | 444 (73 %) | 167 (27 %) | deposit 105 · spaced 81 · broken 67 · welded 56 · crushed 55 · long scratch 51 · bent 29 |

Theo hình: **to dày** trúng 309 / 347 (**89 %** — deposit 75 · spaced 65 · welded 54) · gọn / vừa 96 / 171 (56 %) · ngắn nhỏ 24 / 64 (38 %) · dài mảnh 15 / 29 (52 % — crushed 6 · deposit 4 · broken 4).

## 4. Ảnh cắt
![Hydro ảnh cắt](figs/h8_hy_anh_cat.png)

Claude nhìn (V1, 24 ảnh): nhiều box **< 20 px "không trúng"** lại khoanh **khe tối / lỗ giữa sợi trông như vết thật** — có thể chuyên gia không vẽ chỗ đó, hoặc vết nằm ở mép box chuyên gia (luật tâm không bắt) → **chưa kiểm**, không kết luận là GPT báo sai. Box > 40 px: khoanh đúng vùng deposit / spaced / welded rõ, có box dài cả khung (long scratch 63 × 1866).

## 5. Tên GPT tự đặt trên Hydro (prompt mở + tên, LVL-EXP-037 A-box + A-point, 20 khung)
| # | Tên GPT | Số | % | % cộng dồn | Trúng vết chuyên gia lớp |
|---|---|---|---|---|---|
| 1 | broken strand | 8 | 27,6 | 27,6 | crushed 4 · welded 2 · deposit 2 — **0 broken thật** |
| 2 | strand damage | 5 | 17,2 | 44,8 | deposit 2 · welded 2 · không trúng 1 |
| 3 | strand abrasion | 3 | 10,3 | 55,2 | **long scratch 2** · deposit 1 |
| 4 | surface scratch | 2 | 6,9 | 62,1 | **long scratch 2** |
| 5 | surface gouge | 2 | 6,9 | 69,0 | long scratch 1 · không trúng 1 |
| 6 | surface corrosion | 2 | 6,9 | 75,9 | **deposit 2** |
| 7 | surface abrasion | 2 | 6,9 | 82,8 | long scratch 1 · không trúng 1 |
| 8 | corrosion | 2 | 6,9 | 89,7 | **deposit 2** |
| 9 | surface gouging | 1 | 3,4 | 93,1 | long scratch 1 |
| 10 | abrasion | 1 | 3,4 | 96,6 | long scratch 1 |
| 11 | strand nick | 1 | 3,4 | 100 | không trúng 1 |

→ Họ **xước (abrasion / scratch / gouge / gouging)**: 11 tên-lượt, **long scratch 8**, deposit 1, không trúng 2 → **trên Hydro, tên họ xước rơi vào long scratch** — ủng hộ nhận xét Andy ở RPT-027 v1.2. **corrosion → deposit 4 / 4** (vật bám). **broken strand / strand damage** = tên cho vết **to, biến dạng** nhưng lớp thật là crushed / welded / deposit — GPT dùng "broken" như "hư hỏng chung". Ít mẫu (29) → chỉ hướng.

## 5b. CẬP NHẬT — chạy mới 258 khung Hydro E1, prompt mở + tên ([ALN-EXP-039](../../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/README.md) v1.0, QĐ 157, 1,70 USD)
**264 box · 29 tên** (thay mẫu 29 box ở §5). Kết luận §5 **sửa**: họ xước (scratch / abrasion / gouge, 96 box) → **long scratch chỉ 12 (13 %)** (deposit 26 · crushed 13 · không trúng 30) — mẫu 8 / 11 cũ là may; *broken strand* trúng **broken thật 27 / 68 (40 %)** (mẫu cũ 0 / 8); *corrosion* → deposit 6 / 7 (giữ). welded / crushed / bent không có tên riêng (welded → *strand damage* / *broken strand*). → **Luật gom LineVue (RPT-027 v1.2) không dùng được cho Hydro.** Chi tiết + 5 trang hình: ALN-EXP-039 §5–6.

#### Bảng 5b-1 — so sánh tên Hydro ↔ LineVue, xếp theo nhóm (yêu cầu Andy: tên · Hydro · LineVue · kết quả chuyên gia Hydro)
| Nhóm | Tên GPT | Hydro (box) | LineVue (box) | Hydro: box GPT trúng vết chuyên gia lớp |
|---|---|---|---|---|
| **scratch (xước)** | long scratch | — | 128 | — |
|  | surface scratch | 1 | 19 | không trúng vết nào 1 |
|  | scratch | — | 15 | — |
|  | deep scratch | 1 | 3 | long scratch 1 |
|  | longitudinal scratch | — | 4 | — |
| **abrasion (mài mòn)** | surface abrasion | 32 | 55 | deposit 14 · không trúng vết nào 9 · long scratch 7 · spaced strand 2 |
|  | strand abrasion | 17 | 11 | crushed 4 · deposit 3 · long scratch 3 · welded strand 2 · spaced strand 2 |
|  | abrasion | 3 | 1 | deposit 3 |
|  | longitudinal abrasion | — | 1 | — |
| **gouge (khoét / rãnh)** | surface gouge | 14 | 38 | không trúng vết nào 8 · deposit 3 · spaced strand 2 · welded strand 1 |
|  | surface gouging | 4 | 16 | không trúng vết nào 2 · bent strand 1 · long scratch 1 |
|  | strand gouge | 10 | 9 | crushed 3 · không trúng vết nào 2 · deposit 2 · bent strand 2 · broken strand 1 |
|  | gouge | — | 16 | — |
|  | strand gouging | 10 | 6 | không trúng vết nào 4 · crushed 4 · deposit 1 · spaced strand 1 |
|  | gouged strand | 4 | — | crushed 2 · không trúng vết nào 2 |
| **scrape (cạo)** | scraping | — | 60 | — |
|  | scraped strand | — | 6 | — |
|  | scrape | — | 5 | — |
|  | long scrape | — | 3 | — |
|  | strand scraping | — | 2 | — |
|  | surface scraping | — | 2 | — |
|  | strand scrape | — | 1 | — |
| **dent / crush (dập / lõm)** | strand dent | 1 | 4 | crushed 1 |
|  | crushed strand | — | 1 | — |
| **hư sợi (đứt / nứt / tách / sứt)** | broken strand | 68 | 1 | broken strand 27 · welded strand 10 · spaced strand 9 · bent strand 8 · không trúng vết nào 7 |
|  | strand damage | 37 | 11 | welded strand 12 · crushed 9 · deposit 5 · không trúng vết nào 5 · broken strand 4 |
|  | strand nick | 6 | — | không trúng vết nào 5 · spaced strand 1 |
|  | strand separation | 6 | — | spaced strand 6 |
|  | separated strand | 2 | 1 | spaced strand 1 · bent strand 1 |
|  | surface nick | 2 | 1 | không trúng vết nào 2 |
|  | cracked strand | 1 | 1 | không trúng vết nào 1 |
| **ăn mòn / bẩn / vật lạ** | corrosion | 5 | 4 | deposit 5 |
|  | oxidation | — | 3 | — |
|  | surface pitting | 1 | 1 | không trúng vết nào 1 |
|  | black stain | — | 1 | — |
|  | foreign material | — | 1 | — |
|  | surface corrosion | 1 | — | deposit 1 |
|  | weathering dirt | — | 1 | — |
| **khác** | loose strand | 16 | — | spaced strand 7 · broken strand 5 · không trúng vết nào 3 · bent strand 1 |
|  | surface damage | 11 | 2 | deposit 9 · broken strand 1 · không trúng vết nào 1 |
|  | burn damage | 3 | — | deposit 2 · welded strand 1 |
|  | birdcaging | 2 | — | spaced strand 2 |
|  | damaged strand | 2 | — | welded strand 1 · broken strand 1 |
|  | peeling coating | — | 2 | — |
|  | raised burr | 2 | — | không trúng vết nào 2 |
|  | protruding strand | 1 | — | không trúng vết nào 1 |
|  | surface pit | 1 | — | deposit 1 |
|  | surface scoring | — | 1 | — |
|  | tape wrapping | — | 1 | — |
| **Tổng** | 49 tên | **264** (29 tên) | **438** (38 tên) | |

#### Bảng 5b-2 — gộp theo nhóm
| Nhóm | Hydro | LineVue | Hydro: trúng lớp chuyên gia |
|---|---|---|---|
| scratch (xước) | 2 (1 %) | 169 (39 %) | long scratch 1 · không trúng vết nào 1 |
| abrasion (mài mòn) | 52 (20 %) | 68 (16 %) | deposit 20 · không trúng vết nào 11 · long scratch 10 · crushed 4 · spaced strand 4 |
| gouge (khoét / rãnh) | 42 (16 %) | 85 (19 %) | không trúng vết nào 18 · crushed 9 · deposit 6 · spaced strand 3 · bent strand 3 |
| scrape (cạo) | 0 (0 %) | 79 (18 %) | — |
| dent / crush (dập / lõm) | 1 (0 %) | 5 (1 %) | crushed 1 |
| hư sợi (đứt / nứt / tách / sứt) | 122 (46 %) | 15 (3 %) | broken strand 31 · welded strand 22 · không trúng vết nào 20 · spaced strand 17 · crushed 15 |
| ăn mòn / bẩn / vật lạ | 7 (3 %) | 11 (2 %) | deposit 6 · không trúng vết nào 1 |
| khác | 38 (14 %) | 6 (1 %) | deposit 12 · spaced strand 9 · không trúng vết nào 7 · broken strand 7 · welded strand 2 |

## 6. Hỏi GPT từng lớp một (J = chỉ tên lớp · Jd = tên lớp + định nghĩa; 20 khung × 7 lớp)
![Hỏi từng lớp](figs/h6_hy_hoi_tung_lop.png)

| Lớp được hỏi | Khung có lớp → GPT báo có (J · Jd) | Khung **không** có lớp → GPT **vẫn báo có** (J · Jd) | Box J trúng đúng lớp / lớp khác / không trúng |
|---|---|---|---|
| long scratch | 5 / 5 · 5 / 5 | 9 / 15 · 9 / 15 | 4 / 3 / 9 |
| crushed | 2 / 2 · 2 / 2 | 8 / 18 · **17 / 18** | 1 / 6 / 3 |
| broken strand | — (0 khung có) | 7 / 20 · 10 / 20 | 0 / 8 / 1 |
| deposit | 4 / 6 · 5 / 6 | 6 / 14 · 8 / 14 | 6 / 2 / 5 |
| welded strand | 2 / 2 · 2 / 2 | **16 / 18** · 9 / 18 | 2 / 11 / 6 |
| spaced strand | 3 / 4 · 3 / 4 | 7 / 16 · 9 / 16 | 3 / 3 / 5 |
| bent strand | — (0 khung có) | 8 / 20 · 7 / 20 | 0 / 9 / 1 |

→ Khi được hỏi "có lớp X không", GPT **báo có cả khi khung không có X** (35–89 %), box thường trúng **vết lớp khác** → GPT **thấy vết, nhưng gán theo lớp được hỏi**. Thêm định nghĩa: crushed tệ hơn (17 / 18), welded đỡ hơn (9 / 18) → không ổn định. Khớp LVL-EXP-037 (F1 0,20; "định nghĩa không sửa được").

## 7. Gọi tên trên box chuyên gia theo cỡ (ALN-EXP-017 M1, 708 lượt)
![Gọi tên theo cỡ](figs/h7_hy_goi_ten_theo_co.png)

| Lớp | Rộng 20–40 px: đúng / lượt | Rộng > 40 px: đúng / lượt |
|---|---|---|
| long scratch | **6 / 6** | **59 / 66 (89 %)** |
| spaced strand | — | **201 / 243 (83 %)** |
| welded strand | — | 32 / 51 (63 %) |
| deposit | 6 / 12 | 63 / 105 (60 %) |
| broken strand | 13 / 21 (62 %) | 44 / 72 (61 %) |
| crushed | **4 / 18 (22 %)** | 25 / 69 (36 %) |
| bent strand | 2 / 3 | **3 / 42 (7 %)** |

(Không có vết chuyên gia < 20 px.) → Cỡ không phải lý do crushed / bent bị gọi sai.

## 8. So Hydro ↔ LineVue (cùng cách đo box GPT)
| | Hydro | LineVue |
|---|---|---|
| Box GPT rộng TV | 70 px | 24 px |
| Hình chủ đạo | **to dày 57 %** | **dài mảnh 43 %** |
| Box < 20 px | 4 % · trúng vết thật 1 / 15 | 34 % (chưa có đáp án) |
| Tên tự đặt chủ đạo | *broken strand / strand damage* (45 %) | *surface abrasion / gouge / scratch* (họ xước 92 %) |
| Họ xước rơi vào | **long scratch** (8 / 11) | (gom theo Andy → long scratch) |
| Hỏi từng lớp | báo có cả khi không có lớp | (chưa chạy trên LineVue) |

→ Cùng model, cùng cỡ ảnh: **Hydro vết to → GPT vẽ to, gọi "broken / damage"**; **LineVue vết mảnh → GPT vẽ mảnh, gọi "scratch / abrasion"**. GPT tả **hình dạng nhìn thấy**, không theo bộ lớp Hydro.

## 9. Giới hạn
- Tên tự đặt Hydro chỉ **29** (20 khung) → bảng §5 chỉ là hướng.
- "Trúng" theo luật tâm; box < 20 px "không trúng" có thể là vết chuyên gia không vẽ (§4) — chưa kiểm.
- E1 ×1 và ×2 cùng khung → một vết có thể đếm 2 lần (box của 2 lượt).
- LVL-EXP-037 toạ độ theo cả ảnh 1920 × 1080; E1 theo dải cáp quy về ảnh gốc.
- Đáp án Hydro = nhãn chuyên gia trong dữ liệu Hydro AutoLine (`x16.nap`), không phải nhãn LineVue v1.5 (QĐ 92 không áp).
