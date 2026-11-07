# ALN-RPT-027 — GPT zero-shot đặt tên vết trên LineVue: Pareto tên · số lượng · % · nhóm kích thước · đối chiếu 7 lớp Hydro
ID: ALN-RPT-027 | Version: v1.2 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-004 (VLM tìm vùng) · SRS-CS-001 (khai báo lớp / prompt) · [ALN-RPT-026](../ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/README.md) v2.0 + Phụ lục A · [ALN-REF-015](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) (chuẩn 7 lớp Hydro) · QĐ 92 · QĐ 128 · bước pipeline 6 · J03
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)

Yêu cầu Andy (phiên 25, nguyên văn): *"báo cáo list gpt đã detect được 1. tên các lỗi 2. số lượng đếm được tương ứng, 3. tỉ lệ phần trăm từng lỗi 4. từng loại lỗi phân loại nhóm kích thước mà khả năng model nhận dạng được. (claude tự đề xuất: có thể <20px từ 20-40px, >40 px...) mục đích nhìn được bản chất các lỗi mà gpt tìm được, cách đặt tên có đúng như hydro? khả năng kích thước đọc được thế nào và tỉ lệ phần trăm chiếm tổng số để biết nên tập trung vào 80/20"*

**Dữ liệu:** 438 box GPT **có tên** trên ảnh LineVue · 38 tên (gộp số nhiều) · model `gpt-6.1-sol` zero-shot · lượt LVL-EXP-037 A-box / R · 038 · 053 N1-P0 / N1-P1 · 054 (các lượt AutoLine không hỏi tên). **198 box prompt tự do** (không gợi tên) · **240 box prompt có gợi tên** (thẻ lớp / ví dụ lỗi). Chỉ đọc log, 0 USD, không so nhãn người. Script [pareto.py](pareto.py) → [ket_qua.json](ket_qua.json); ảnh cắt từng box có ID: [RPT-026 Phụ lục A](../ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/PHU_LUC_A_TEN_GPT.md).

**Nhóm kích thước** (Andy đề xuất): theo **bề rộng box GPT** = cạnh ngắn, px trên ảnh gốc 1920 × 1080: **< 20 px** · **20–40 px** · **> 40 px**. Phụ: chiều dài = cạnh dài: < 60 · 60–200 · > 200 px.

## 0. Trả lời ngắn
1. **80/20:** **9 / 38 tên (24 % số tên) chiếm 82 % số box** — long scratch, scraping, surface abrasion, surface gouge, surface scratch, surface gouging, gouge, scratch, strand abrasion. Tập trung kiểm / thiết kế quanh 9 tên này.
2. **Bản chất — gom theo nhận xét Andy (v1.2):** *"Scratch / Abrasion chính là long scratch hydro"* · *"Gouge / Gouging thì nặng hơn nhưng nó cũng là dạng scratch"* · *"Crushed thì biến dạng cục bộ dập bẹp"* → **long scratch 403 box (92.0 %)** · **crushed 5 box (1.1 %)** · còn lại 30 box. **bent strand và welded strand: 0 box.** → GPT zero-shot trên LineVue **gần như chỉ thấy và gọi tên một loại: vết xước bề mặt (long scratch)**; biến dạng dập bẹp (crushed) hầu như không được gọi tên. **Kiểm trên Hydro (§5b): ủng hộ** scratch / abrasion / scrape → long scratch; gouge **nhập nhằng** (Hydro thật: long scratch 33 % · crushed 35 %).
3. **Tên có đúng như Hydro?** Đúng chữ lớp Hydro: **130 box (29.7 %)** — nhưng **128 / 130 đến từ prompt có gợi tên**; prompt tự do chỉ **2 / 198 box** dùng đúng tên Hydro. Gom theo nhận xét Andy 45.2 % · Claude thêm / đối chiếu 25.1 %. → **Zero-shot tự do, GPT không dùng từ vựng Hydro**; nó tả bề mặt (*surface abrasion / gouge / scratch*).
4. **Kích thước GPT đọc được:** chia đều 3 nhóm bề rộng — < 20 px **150 (34 %)** · 20–40 px **136 (31 %)** · > 40 px **152 (35 %)**. **Tên đi theo cỡ:** < 20 px → *gouge / scratch / surface scratch / long scratch* (vết nhỏ thật) · > 40 px → *surface abrasion / strand abrasion / surface gouging / corrosion* (vùng rộng, thường trùm cả đoạn cáp).

## 1. Bảng đủ: tên · số lượng · % · % cộng dồn · nhóm bề rộng · đối chiếu Hydro
Cam đậm = nhóm 80 %. "Tự do" = số box từ prompt không gợi tên. Đối chiếu Hydro **theo nhận xét Andy (v1.2)**: *scratch / abrasion / gouge (gouging)* → **long scratch**; *dent / crush* (biến dạng cục bộ, dập bẹp) → **crushed**; Claude thêm cùng nghĩa: *scrape / scraping* (Hydro: 57 % là long scratch — §5b), *scoring*, *nick* → long scratch; phần còn lại Claude đối chiếu theo [REF-015 §3](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) ("?" = đoán). Cột Khớp: *khớp tên* = đúng chữ lớp Hydro · *theo Andy* · *Claude đối chiếu*.

| # | Tên GPT | Số box | % | % cộng dồn | rộng < 20 | rộng 20–40 | rộng > 40 | Cỡ TV rộng × dài | Tự do | Lớp Hydro gần nhất | Khớp |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **long scratch** | 128 | 29.2 | 29.2 | 60 (47 %) | 39 (30 %) | 29 (23 %) | 21 × 128 | 1 | long scratch | khớp tên |
| 2 | **scraping** | 60 | 13.7 | 42.9 | 19 (32 %) | 22 (37 %) | 19 (32 %) | 29 × 97 | 0 | long scratch | Claude đối chiếu |
| 3 | **surface abrasion** | 55 | 12.6 | 55.5 | 1 (2 %) | 14 (25 %) | 40 (73 %) | 98 × 359 | 55 | long scratch | theo Andy |
| 4 | **surface gouge** | 38 | 8.7 | 64.2 | 8 (21 %) | 21 (55 %) | 9 (24 %) | 27 × 86 | 38 | long scratch | theo Andy |
| 5 | **surface scratch** | 19 | 4.3 | 68.5 | 14 (74 %) | 4 (21 %) | 1 (5 %) | 18 × 226 | 19 | long scratch | theo Andy |
| 6 | **surface gouging** | 16 | 3.7 | 72.1 | 0 (0 %) | 5 (31 %) | 11 (69 %) | 44 × 210 | 16 | long scratch | theo Andy |
| 7 | **gouge** | 16 | 3.7 | 75.8 | 16 (100 %) | 0 (0 %) | 0 (0 %) | 15 × 29 | 11 | long scratch | theo Andy |
| 8 | **scratch** | 15 | 3.4 | 79.2 | 12 (80 %) | 2 (13 %) | 1 (7 %) | 14 × 46 | 2 | long scratch | theo Andy |
| 9 | **strand abrasion** | 11 | 2.5 | 81.7 | 1 (9 %) | 3 (27 %) | 7 (64 %) | 86 × 213 | 11 | long scratch | theo Andy |
| 10 | strand damage | 11 | 2.5 | 84.2 | 1 (9 %) | 4 (36 %) | 6 (55 %) | 40 × 130 | 11 | broken strand ? | Claude đối chiếu |
| 11 | strand gouge | 9 | 2.1 | 86.3 | 5 (56 %) | 2 (22 %) | 2 (22 %) | 19 × 45 | 6 | long scratch | theo Andy |
| 12 | strand gouging | 6 | 1.4 | 87.7 | 0 (0 %) | 2 (33 %) | 4 (67 %) | 45 × 226 | 6 | long scratch | theo Andy |
| 13 | scraped strand | 6 | 1.4 | 89.0 | 2 (33 %) | 2 (33 %) | 2 (33 %) | 30 × 90 | 1 | long scratch | Claude đối chiếu |
| 14 | scrape | 5 | 1.1 | 90.2 | 1 (20 %) | 3 (60 %) | 1 (20 %) | 27 × 84 | 0 | long scratch | Claude đối chiếu |
| 15 | longitudinal scratch | 4 | 0.9 | 91.1 | 2 (50 %) | 0 (0 %) | 2 (50 %) | 52 × 289 | 4 | long scratch | theo Andy |
| 16 | corrosion | 4 | 0.9 | 92.0 | 0 (0 %) | 0 (0 %) | 4 (100 %) | 97 × 480 | 4 | ngoài 7 lớp (deposit ?) | Claude đối chiếu |
| 17 | strand dent | 4 | 0.9 | 92.9 | 2 (50 %) | 2 (50 %) | 0 (0 %) | 19 × 44 | 0 | crushed | theo Andy |
| 18 | deep scratch | 3 | 0.7 | 93.6 | 2 (67 %) | 1 (33 %) | 0 (0 %) | 13 × 79 | 2 | long scratch | theo Andy |
| 19 | oxidation | 3 | 0.7 | 94.3 | 0 (0 %) | 0 (0 %) | 3 (100 %) | 80 × 341 | 0 | ngoài 7 lớp (deposit ?) | Claude đối chiếu |
| 20 | long scrape | 3 | 0.7 | 95.0 | 1 (33 %) | 2 (67 %) | 0 (0 %) | 28 × 201 | 0 | long scratch | Claude đối chiếu |
| 21 | surface damage | 2 | 0.5 | 95.4 | 0 (0 %) | 0 (0 %) | 2 (100 %) | 179 × 240 | 2 | không rõ | Claude đối chiếu |
| 22 | peeling coating | 2 | 0.5 | 95.9 | 0 (0 %) | 2 (100 %) | 0 (0 %) | 32 × 112 | 0 | ngoài 7 lớp | Claude đối chiếu |
| 23 | strand scraping | 2 | 0.5 | 96.3 | 0 (0 %) | 1 (50 %) | 1 (50 %) | 32 × 64 | 0 | long scratch | Claude đối chiếu |
| 24 | surface scraping | 2 | 0.5 | 96.8 | 0 (0 %) | 2 (100 %) | 0 (0 %) | 32 × 144 | 0 | long scratch | Claude đối chiếu |
| 25 | foreign material | 1 | 0.2 | 97.0 | 0 (0 %) | 0 (0 %) | 1 (100 %) | 292 × 405 | 1 | deposit | Claude đối chiếu |
| 26 | abrasion | 1 | 0.2 | 97.3 | 0 (0 %) | 0 (0 %) | 1 (100 %) | 56 × 117 | 1 | long scratch | theo Andy |
| 27 | tape wrapping | 1 | 0.2 | 97.5 | 0 (0 %) | 0 (0 %) | 1 (100 %) | 292 × 408 | 1 | ngoài 7 lớp (vật lạ) | Claude đối chiếu |
| 28 | surface scoring | 1 | 0.2 | 97.7 | 0 (0 %) | 1 (100 %) | 0 (0 %) | 25 × 89 | 1 | long scratch | Claude đối chiếu |
| 29 | cracked strand | 1 | 0.2 | 97.9 | 1 (100 %) | 0 (0 %) | 0 (0 %) | 20 × 194 | 1 | broken strand | Claude đối chiếu |
| 30 | surface pitting | 1 | 0.2 | 98.2 | 0 (0 %) | 0 (0 %) | 1 (100 %) | 248 × 877 | 1 | ngoài 7 lớp | Claude đối chiếu |
| 31 | broken strand | 1 | 0.2 | 98.4 | 0 (0 %) | 0 (0 %) | 1 (100 %) | 50 × 131 | 1 | broken strand | khớp tên |
| 32 | surface nick | 1 | 0.2 | 98.6 | 1 (100 %) | 0 (0 %) | 0 (0 %) | 13 × 27 | 1 | long scratch | Claude đối chiếu |
| 33 | longitudinal abrasion | 1 | 0.2 | 98.9 | 0 (0 %) | 1 (100 %) | 0 (0 %) | 39 × 1080 | 1 | long scratch | theo Andy |
| 34 | crushed strand | 1 | 0.2 | 99.1 | 0 (0 %) | 0 (0 %) | 1 (100 %) | 105 × 264 | 0 | crushed | khớp tên |
| 35 | black stain | 1 | 0.2 | 99.3 | 0 (0 %) | 0 (0 %) | 1 (100 %) | 80 × 131 | 0 | deposit ? | Claude đối chiếu |
| 36 | weathering dirt | 1 | 0.2 | 99.5 | 0 (0 %) | 0 (0 %) | 1 (100 %) | 40 × 63 | 0 | deposit ? | Claude đối chiếu |
| 37 | separated strand | 1 | 0.2 | 99.8 | 0 (0 %) | 1 (100 %) | 0 (0 %) | 20 × 269 | 0 | spaced strand | Claude đối chiếu |
| 38 | strand scrape | 1 | 0.2 | 100.0 | 1 (100 %) | 0 (0 %) | 0 (0 %) | 11 × 36 | 0 | long scratch | Claude đối chiếu |
| | **Tổng** | **438** | 100 | | 150 (34 %) | 136 (31 %) | 152 (35 %) | | 198 | | |

![Pareto](figs/p1_pareto.png)

## 2. Kích thước: GPT đọc được vết cỡ nào
**2.1 Bề rộng × chiều dài** (438 box):
| Bề rộng \ Chiều dài | < 60 px | 60–200 px | > 200 px | Tổng |
|---|---|---|---|---|
| **< 20 px** | 70 | 67 | 13 | 150 (34 %) |
| **20–40 px** | 19 | 92 | 25 | 136 (31 %) |
| **> 40 px** | 0 | 41 | 111 | 152 (35 %) |
| Tổng | 89 | 200 | 149 | 438 |

→ 3 ô lớn nhất: **rộng > 40 + dài > 200** (111 — vùng to dài) · **20–40 × 60–200** (92 — vết vừa) · **< 20 × < 60** (70 — vết nhỏ ngắn). Không có box rộng > 40 mà ngắn < 60.

**2.2 Tên × bề rộng** (tên ≥ 3 box):

![Tên × bề rộng](figs/p2_ten_x_be_rong.png)

Đọc: **gouge 16 / 16 < 20 px** · **scratch 12 / 15** · **surface scratch 14 / 19** → tên cho vết **mảnh / nhỏ**. **surface abrasion 40 / 55 > 40 px** · **surface gouging 11 / 16** · **strand abrasion 7 / 11** · **corrosion / oxidation 7 / 7** → tên cho **vùng rộng**. **long scratch / scraping / surface gouge** trải cả 3 nhóm (tên chung cho mọi cỡ).

**2.3 So mức Hydro (giả thuyết, chưa đo):** Hydro chia long scratch theo **bề rộng vết so với 1/3 bề rộng sợi** (REF-015 §3.7). Bề rộng sợi LineVue trên ảnh **chưa đo** — nếu sợi ~45–60 px thì 1/3 ≈ 15–20 px, tức nhóm **< 20 px ≈ mức light**, nhóm lớn hơn ≈ important. Cần đo bề rộng sợi trước khi dùng.

## 3. Gom về lớp Hydro — nhận xét Andy v1.2: scratch / abrasion / gouge → long scratch · dent / crush (dập bẹp cục bộ) → crushed
| Lớp Hydro gần nhất | Box | % | rộng < 20 | 20–40 | > 40 | Tên GPT trong nhóm |
|---|---|---|---|---|---|---|
| long scratch | 403 | 92.0 | 146 | 127 | 130 | long scratch 128 · scraping 60 · surface abrasion 55 · surface gouge 38 · surface scratch 19 · surface gouging 16 · gouge 16 · scratch 15 · strand abrasion 11 · strand gouge 9 · strand gouging 6 · scraped strand 6 · scrape 5 · longitudinal scratch 4 · deep scratch 3 · long scrape 3 · strand scraping 2 · surface scraping 2 · abrasion 1 · surface scoring 1 · surface nick 1 · longitudinal abrasion 1 · strand scrape 1 |
| broken strand ? | 11 | 2.5 | 1 | 4 | 6 | strand damage 11 |
| ngoài 7 lớp (deposit ?) | 7 | 1.6 | 0 | 0 | 7 | corrosion 4 · oxidation 3 |
| crushed | 5 | 1.1 | 2 | 2 | 1 | strand dent 4 · crushed strand 1 |
| ngoài 7 lớp | 3 | 0.7 | 0 | 2 | 1 | peeling coating 2 · surface pitting 1 |
| broken strand | 2 | 0.5 | 1 | 0 | 1 | cracked strand 1 · broken strand 1 |
| không rõ | 2 | 0.5 | 0 | 0 | 2 | surface damage 2 |
| deposit ? | 2 | 0.5 | 0 | 0 | 2 | black stain 1 · weathering dirt 1 |
| deposit | 1 | 0.2 | 0 | 0 | 1 | foreign material 1 |
| ngoài 7 lớp (vật lạ) | 1 | 0.2 | 0 | 0 | 1 | tape wrapping 1 |
| spaced strand | 1 | 0.2 | 0 | 1 | 0 | separated strand 1 |
| bent strand · welded strand | **0** | 0 | | | | GPT không gọi tên nào gần nghĩa |

![Lớp Hydro](figs/p3_lop_hydro.png)

**Tên có đúng như Hydro không** (theo chữ dùng, không phải đúng / sai trên ảnh):
| Mức khớp | Box | % | Prompt tự do | Prompt có gợi tên |
|---|---|---|---|---|
| khớp tên | 130 | 29.7 | 2 | 128 |
| theo Andy | 198 | 45.2 | 172 | 26 |
| Claude đối chiếu | 110 | 25.1 | 24 | 86 |

## 4. Ảnh đại diện 80 % — mỗi tên × 3 nhóm bề rộng (4 box ngẫu nhiên, seed cố định; khung cam = box GPT; số = rộng × dài px)

![Đại diện 80 %](figs/p4_dai_dien_80.png)

Claude nhìn ảnh (V1 — mẫu nhỏ, Andy kiểm đúng / sai ở [Phụ lục A RPT-026](../ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/PHU_LUC_A_TEN_GPT.md) + `kiem_tra_ten_gpt.xlsx`):
- **< 20 px:** vết **nhỏ có thật trên mặt sợi** — vệt sáng mảnh, rãnh / khoét nhỏ, vảy. Đây là chỗ GPT "đọc" chi tiết rõ nhất; tên *gouge* (ngắn) / *scratch* / *surface scratch* (dài).
- **20–40 px:** vệt dài dọc sợi hoặc đoạn xước — phần lớn vẫn bám một sợi.
- **> 40 px:** thường là **vùng rộng / cả đoạn cáp**, có box trùm cả khung đỡ / bu lông, không thấy vết cụ thể (*surface abrasion*, *strand abrasion* > 100 px) — tên chung chung, khó gán lớp Hydro.

## 5. Đánh giá — nên tập trung vào đâu (80/20)
1. **9 tên = 82 % box**, tất cả thuộc **họ xước / mài / khoét** → khả năng thật của GPT zero-shot trên LineVue = **tìm vết bề mặt dạng xước**; dập / đứt / tách / hàn / bám bẩn gần như không có (< 8 %), bent / welded = 0.
2. **Tên GPT ≠ từ vựng Hydro** khi không gợi ý (2 / 198 box tự do dùng đúng chữ Hydro). Muốn tên theo Hydro thì **phải đưa tên lớp vào prompt** (khi có, 128 / 240 box gọi đúng "long scratch") — nhưng khi đó GPT **lặp lại chữ được gợi**, chưa chắc là phân loại thật (RPT-026 §5.2).
3. **Kích thước quyết định độ tin:** nhóm **< 20 px** = vết nhỏ có thật, tên cụ thể · nhóm **> 40 px** = vùng rộng, tên chung, nhiều box trùm cả đoạn cáp → nên **ưu tiên kiểm / dùng box ≤ 40 px**; box > 40 px coi là "vùng nghi" cần người xem.
4. **Theo nhận xét Andy v1.2: long scratch 92.0 % · crushed 1.1 %.** Long scratch trải đủ 3 cỡ (146 / 127 / 130 box: < 20 / 20–40 / > 40 px) — từ vệt mảnh tới vùng mài rộng. Crushed chỉ 5 box (*strand dent*, *crushed strand*) → **GPT zero-shot không thay được người ở lớp crushed**; khớp QĐ 138 (LineVue chủ yếu là scratch). Không đổi QĐ / nhãn nào.

## 5b. Phụ lục B — kiểm nhận xét Andy trên ảnh HYDRO (có lớp chuyên gia)
Andy (phiên 25): *"tôi muốn khảo sát có đúng không"*. **Nguồn:** [ALN-EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) nhánh **M1** — `gpt-6.1-sol` xem **236 vết Hydro** (box chuyên gia, lớp biết trước) × 3 lượt = 708 lượt, chọn 1 trong 7 lớp **và viết câu mô tả** (*evidence*). Đếm chữ GPT dùng trong câu mô tả → lớp Hydro thật của vết. Script [kiem_hydro.py](kiem_hydro.py) → [kiem_hydro.json](kiem_hydro.json). 0 USD.

![Kiểm trên Hydro](figs/p5_kiem_hydro.png)

| GPT dùng chữ | Lượt | Lớp Hydro thật nhiều nhất | Kết luận cho nhận xét Andy |
|---|---|---|---|
| *abrasion* | 23 | **long scratch 13 (57 %)** · crushed 4 · bent 4 | **Ủng hộ** "Abrasion = long scratch" |
| *scrape* | 40 | **long scratch 23 (58 %)** · spaced 8 · crushed 5 | **Ủng hộ** scrape → long scratch (v1.1 xếp scraping vào crushed là **không đúng** với Hydro) |
| *gouge* | 60 | long scratch 20 (33 %) · **crushed 21 (35 %)** · deposit 12 (20 %) | **Nhập nhằng** — đúng ý Andy "nặng hơn": một nửa là xước, một nửa là dập. GPT tự xếp 53 / 60 lượt vào long scratch |
| *dent / crush / flatten* | 66 | **crushed 29 (44 %)** · deposit 15 · welded 7 | **Ủng hộ** "crushed = biến dạng cục bộ dập bẹp" |
| *scratch* | 3 | — | GPT gần như không dùng chữ scratch trên Hydro |

**Chiều ngược** (lớp Hydro thật → chữ GPT dùng): long scratch thật (72 lượt) → *scrape* 32 % · *gouge* 28 % · *abrasion* 18 % · *dent* 4 % · crushed thật (87) → *dent / flatten* 33 % · *gouge* 24 % · *scrape* 6 %.

**Kết luận:** nhận xét Andy **đúng hướng**: scratch / abrasion / scrape là long scratch; dập bẹp (dent / flatten) là crushed. **Gouge là vùng chồng lấn** giữa hai lớp — gom vào long scratch (v1.2) đúng với cách GPT tự xếp, nhưng ~1 / 3 gouge trên Hydro thật là crushed → khi kiểm ảnh LineVue (Phụ lục A RPT-026, nhóm A3) nên xem riêng gouge.

**Giới hạn:** câu mô tả M1 viết **sau khi** GPT chọn lớp → chữ có thể bị neo vào lớp đã chọn (vd crushed thật nhưng GPT chọn long scratch thì tả bằng *gouge* 18 lần). Nhánh M2 (không chọn lớp) gần như không dùng các chữ này và hay viết phủ định (*"not flattened"*) → không dùng được cho phép đếm chữ. Đây là ảnh **Hydro**, không phải LineVue.

## 6. Giới hạn
- Không có đáp án → bảng nói GPT **gọi** gì / **cỡ** bao nhiêu, không nói đúng hay sai. Đúng / sai = Andy kiểm (Phụ lục A RPT-026).
- Gom về Hydro = **nhận xét Andy theo tên** (v1.2), kiểm gián tiếp trên Hydro ở §5b (chữ GPT dùng trong câu mô tả, không phải tên tự do); phần Claude thêm / đối chiếu ghi rõ ở §1. Hydro không công bố luật nhận diện bằng hình (REF-015 §1).
- Kích thước = box GPT (GPT có thể vẽ box rộng hơn vết). Bề rộng sợi LineVue chưa đo → §2.3 là giả thuyết.
- 240 / 438 box từ prompt có gợi tên (chủ yếu EXP-054) → "long scratch" / "scraping" phản ánh prompt nhiều hơn khả năng tự gọi tên.
- Cùng ảnh có thể được tính ở nhiều lượt (037 A-box + R; 053 P0 + P1; 054 hai biến thể).

## Lịch sử phiên bản
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-06 | Andy *"Scratch / Abrasion chính là long scratch hydro"* · *"tôi muốn khảo sát có đúng không"* · *"Gouge / Gouging thì nặng hơn nhưng nó cũng là dạng scratch"* · *"Crushed thì biến dạng cục bộ dập bẹp"*: gom lại → long scratch 92 % · crushed 1 %; thêm **§5b kiểm trên Hydro** (ALN-EXP-017 M1) |
| v1.1 | 2026-11-06 | Andy *"long scratch: gom các loại scratch chung, crush: gouge + abrasion + scraping"* · *"viết bổ sung vào báo cáo"*: đối chiếu Hydro theo luật Andy → crushed 54 % · long scratch 39 % · khác 7 % (§0, §1, §3, §5) |
| v1.0 | 2026-11-06 | Bản đầu: Pareto 38 tên · 3 nhóm bề rộng · đối chiếu Hydro theo nghĩa (Claude, V3): long scratch 57 % · gouge 20 % · abrasion 15 % |
