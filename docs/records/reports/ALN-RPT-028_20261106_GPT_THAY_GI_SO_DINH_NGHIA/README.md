# ALN-RPT-028 — GPT zero-shot nhìn thấy gì so với định nghĩa chuyên gia: A. Hydro · B. LineVue
ID: ALN-RPT-028 | Version: v1.0 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-001 (khai báo lớp) · SRS-CS-004 (VLM tìm vùng) · [ALN-REF-015](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) (chuẩn 7 lớp Hydro) · ALN-EXP-017 · ALN-EXP-019 · ALN-044 · [ALN-RPT-027](../ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/README.md) §5b · QĐ 138 · bước pipeline 2 / 6 · J01 / J03
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)

Yêu cầu Andy (phiên 25, nguyên văn): *"gpt nhìn thấy gì ở hydro? và có giống những gì chuyên gia định nghĩa"* · *"báo cáo tương tự cho linevue"* · *"báo cáo gpt nhìn thấy gì ở hydro? và có giống những gì chuyên gia định nghĩa"*.

**Cách làm:** chỉ đọc log đã chạy (0 USD, không gọi API) — script [so_dinh_nghia.py](so_dinh_nghia.py) → [ket_qua.json](ket_qua.json). Model mọi lượt `gpt-6.1-sol` zero-shot. Đáp án: **A** lớp chuyên gia Hydro · **B** nhãn Andy vẽ theo chuẩn Hydro (pilot / E3 / Q4). Định nghĩa lớp: [REF-015 §3](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md).

Ba câu hỏi, cùng cho Hydro và LineVue:
1. **GPT tìm được vết lớp nào** (không nói tên lớp)?
2. **Đưa box chuyên gia, GPT gọi đúng lớp không**, nhầm sang lớp nào?
3. **GPT tả vết bằng dấu hiệu gì** — có trùng dấu hiệu trong định nghĩa chuyên gia không?

## 0. Trả lời ngắn
| Lớp (định nghĩa Hydro) | Hydro: tìm vết | Hydro: gọi đúng lớp | Hydro: thấy đúng dấu hiệu định nghĩa | LineVue: tìm vết | LineVue: gọi đúng lớp |
|---|---|---|---|---|---|
| **long scratch** — rãnh mảnh dài dọc sợi | 8 / 38 (21 %) | **65 / 72 (90 %)** | rãnh dọc sợi **21 %** ✗ (nói "ép bẹp" 67 %) | **55 / 85 (65 %)** | **114 / 117 (97 %)** |
| **crushed** — ép bẹp / lõm cục bộ | 16 / 44 (36 %) | 29 / 87 (33 %) → long scratch 25 · broken 15 | ép bẹp **90 %** ✓ (nhưng 4 lớp khác cũng 34–80 %) | 38 / 85 (45 %) | **0 / 99** → long scratch 81 |
| **broken strand** — sợi đứt | 18 / 71 (25 %) | 57 / 93 (61 %) → bent 19 | đầu sợi đứt **60 %** ✓ | — (Andy không vẽ) | — |
| **deposit** — vật bám phủ lên | 34 / 57 (60 %) | 69 / 117 (59 %) | vật bám phủ **33 %** ~ | 10 / 23 (43 %) | 10 / 27 (37 %) |
| **welded strand** — kim loại chảy dính | **28 / 33 (85 %)** | 32 / 51 (63 %) | chảy dính **29 %** ~ (nói "đầu sợi đứt" 57 %) | 4 / 4 | 3 / 3 |
| **spaced strand** — khe giữa sợi | 7 / 122 (**6 %**) | **201 / 243 (83 %)** | khe **65 %** ✓ · thấy lớp dưới 33 % | — | — |
| **bent strand** — sợi cong / lệch | 7 / 24 (29 %) | **5 / 45 (11 %)** → spaced 19 · broken 13 | lệch đường **13 %** ✗ (nói "khe" 49 %) | — | — |

**Kết luận chung:**
1. **Hydro:** khi **được đưa box chuyên gia**, GPT gọi đúng lớp tốt ở **long scratch (90 %) · spaced (83 %)**, vừa ở welded / broken / deposit (59–63 %), **kém ở crushed (33 %) và bent (11 %)**. Khi **tự tìm vết**, GPT bắt tốt **welded (85 %) · deposit (60 %)** (vết to, rõ), bỏ gần hết **spaced (6 %)** và long scratch (21 %) — vết mảnh / khe hẹp.
2. **Dấu hiệu GPT thấy chỉ trùng định nghĩa ở spaced (khe), broken (đầu sợi đứt), crushed (ép bẹp)**; **không trùng** ở long scratch (không nhận "rãnh dọc sợi"), bent (thấy "khe" chứ không thấy "sợi lệch"), yếu ở deposit / welded. Thuộc tính "ép bẹp" GPT trả "có" cho hầu hết mọi lớp → **không phân biệt được**.
3. **LineVue:** GPT gọi **long scratch đúng 97 %**, nhưng **không bao giờ gọi crushed** trên box crushed của Andy (0 / 99, 81 lần gọi long scratch) và câu mô tả **không có chữ dập / ép bẹp nào** (§B.3) → trên LineVue GPT thấy vết Andy gắn crushed là **xước**, khớp **QĐ 138** (crushed LineVue thực chất gần long scratch) và [RPT-027](../ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/README.md) (tên tự do 92 % họ xước).
4. **Giống chuyên gia ở mức tên lớp hơn là ở mức dấu hiệu:** GPT gọi đúng "long scratch" dù không trả lời đúng "rãnh dọc sợi" → GPT **nhận dạng theo hình tổng thể**, không suy luận theo luật định nghĩa.

## A. HYDRO (lớp chuyên gia, ALN-EXP-017 + ALN-EXP-019)
### A.1 GPT tìm vết theo lớp (E1 Hydro, prompt v2.2, khung cắt dải cáp ×1, IoU 0,5)
Xem cột "Hydro: tìm vết" ở §0 và hình §C. Nguồn: [ket_qua_hy.json](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/ket_qua_hy.json) — 226 khung, 389 vết.

### A.2 Đưa box chuyên gia — GPT chọn lớp (M1, 236 vết × 3 lượt = 708, có hồ sơ lớp)
![Hydro gọi tên](figs/h2_hydro_goi_ten.png)

Nhầm chính: **crushed → long scratch 25 / broken 15** · **bent → spaced 19 / broken 13** · broken → bent 19 · deposit → crushed 15 / long scratch 14 · spaced → long scratch 15 / broken 14.

### A.3 GPT thấy dấu hiệu gì (M2: trả lời 8 thuộc tính, không chọn lớp)
![Hydro thuộc tính](figs/h1_hydro_thuoc_tinh.png)

Ô đỏ = dấu hiệu nằm trong định nghĩa lớp đó ([REF-015 §3](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md)). Đọc:
- **Trùng định nghĩa:** spaced → khe 65 % · broken → đầu sợi đứt 60 % · crushed → ép bẹp 90 %.
- **Không trùng:** long scratch → rãnh dọc sợi chỉ 21 %, lại nói ép bẹp 67 % · bent → sợi lệch 13 %, lại nói khe 49 % / đầu đứt 38 % · welded → chảy dính 29 %, lại nói đầu đứt 57 % / ép bẹp 80 % · deposit → vật bám 33 %.
- **"Ép bẹp" (T7) không phân biệt:** "có" ở 6 / 7 lớp (34–90 %), chỉ spaced thấp (11 %).

**Chữ GPT dùng trong câu mô tả (M1)** — trích lớp chính: long scratch → *bright / shiny* 49 · *scrape* 23 · *gouge* 20 · *abrasion* 13 · crushed → *dent / flatten / crush* 29 · *gouge* 21 · spaced → *gap / separate* 201 · *dark* 132 · welded → *fused / melt / weld* 30 · deposit → *deposit / coating / residue* 55 · *dark* 45. (Đếm theo từ khoá, có lẫn câu phủ định — chỉ xem hướng; chi tiết [ket_qua.json](ket_qua.json) `A_hydro.chu`.)

## B. LINEVUE (nhãn Andy chuẩn Hydro)
LineVue chỉ có 4 lớp trong nhãn Andy: long scratch · crushed · deposit · welded (**không** có spaced / broken / bent).

### B.1 GPT tìm vết theo lớp (prompt v2.3 ×1, pilot + E3 + Q4, ghép tâm như E1)
long scratch **55 / 85 (65 %)** · crushed 38 / 85 (45 %) · deposit 10 / 23 (43 %) · welded 4 / 4.

### B.2 Đưa box Andy — GPT chọn lớp (ALN-044 M1, pilot 25 ảnh, 90 box × 3 lượt)
![LineVue gọi tên](figs/h3_linevue_goi_ten.png)

Bản có hồ sơ lớp (hình trên): long scratch → long scratch **114 / 117** · crushed → **long scratch 81 / 99**, crushed **0** · deposit → deposit 10 / 27 (long scratch 5, broken 4) · welded 3 / 3 · `bat_dinh` không phải lỗi → not_defect 11 / 21. Bản không hồ sơ: crushed → long scratch 74 / 99, spaced 14.

### B.3 GPT tả vết bằng chữ gì (câu mô tả M1 có hồ sơ)
| Andy vẽ | Chữ GPT dùng nhiều nhất | Dấu hiệu định nghĩa Hydro |
|---|---|---|
| long scratch (117) | *groove* 66 · *gouge* 29 · *bright* 23 · *scrape* 11 | rãnh dọc sợi → **trùng** |
| crushed (99) | *bright* 52 · *gouge* 43 · *dark* 25 · *scrape* 14 · *groove* 13 · ***dent / flatten*: 0** | ép bẹp / lõm → **không thấy** |
| deposit (27) | *dark* 22 · *deposit / coating* 10 | vật bám phủ → trùng một phần |
| welded (3) | *fused / melt* 3 | chảy dính → trùng |

→ Trên LineVue GPT **thấy long scratch đúng dấu hiệu "rãnh dọc sợi"** (khác Hydro), **không thấy dập bẹp** ở box crushed.

## C. So Hydro ↔ LineVue: tìm vết theo lớp
![Tìm vết theo lớp](figs/h4_tim_vet_theo_lop.png)

Thước khác nhau (Hydro IoU 0,5 · LineVue ghép tâm; prompt v2.2 vs v2.3) → chỉ so hướng: GPT tìm **welded / deposit** tốt ở cả hai; **long scratch** LineVue cao hơn Hydro (prompt v2.3 đòi vết hẹp + thước ghép tâm lỏng hơn).

## D. Ý nghĩa cho AutoLine
- **Đặt tên lớp bằng GPT zero-shot:** tin được cho **long scratch / spaced** (Hydro) và **long scratch / welded** (LineVue); **không tin** cho **crushed** và **bent** → cần người hoặc model học (khớp CONS-040 A5 / EXP-029 nhầm crushed ↔ long scratch).
- **Prompt theo dấu hiệu định nghĩa** (hỏi "có khe không", "có ép bẹp không") **không giúp**: GPT trả lời thuộc tính sai ở long scratch / bent và "ép bẹp" có ở hầu hết lớp (khớp EXP-017: M2 thuộc tính 0,252 < M1 chọn thẳng 0,579 — FAIL).
- **LineVue crushed:** GPT thấy là xước (0 / 99 gọi crushed, 0 chữ dập) → thêm bằng chứng cho QĐ 138 / ALN-176 (Andy xem lại box crushed). Không đổi QĐ / nhãn nào.

## Phụ lục H — mọi box GPT trên ảnh Hydro (cùng kiểu RPT-026 / 027 LineVue)
[PHU_LUC_H_HYDRO.md](PHU_LUC_H_HYDRO.md): 810 box · hình / bề rộng < 20 / 20–40 / > 40 px · box trúng vết lớp nào · 29 tên tự đặt (Pareto + lớp thật) · hỏi từng lớp · gọi tên theo cỡ · so Hydro ↔ LineVue. Hình: [h5](figs/h5_hy_rong_x_lop.png) · [h6](figs/h6_hy_hoi_tung_lop.png) · [h7](figs/h7_hy_goi_ten_theo_co.png) · [h8](figs/h8_hy_anh_cat.png).

## E. Giới hạn
- **Không phải tên tự do:** M1 chọn trong 7 lớp (có hồ sơ lớp / định nghĩa GPT); câu mô tả viết sau khi chọn lớp → chữ có thể bị neo. M2 trả lời thuộc tính theo câu hỏi có sẵn.
- Đếm chữ theo từ khoá có lẫn câu phủ định (*"no cut end"*) → bảng chữ chỉ xem hướng.
- Hydro: 236 vết / 7 lớp; bent 45 lượt, welded 51 → tỉ lệ từng lớp có KTC rộng. LineVue: welded 4 vết, deposit 23.
- Nhãn crushed LineVue của Andy đang chờ xem lại (QĐ 138, ALN-176).
- Tìm vết Hydro (prompt v2.2, IoU 0,5) và LineVue (v2.3, ghép tâm) khác thước — không trừ trực tiếp.
