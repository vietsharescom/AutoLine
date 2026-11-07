# ALN-RPT-026 — Phụ lục A: thống kê mọi tên GPT tự đặt trên LineVue theo nhóm tên + ảnh cắt từng box (để Andy kiểm đúng loại)
ID: ALN-RPT-026-A | Version: v1.0 | Status: DONE — chờ Andy kiểm | Date: 2026-11-06
Truy vết: [ALN-RPT-026](README.md) v2.0 · SRS-CS-004 · SRS-CS-001 · QĐ 92 (không dùng nhãn LineVue v1.5) · QĐ 128
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)

Yêu cầu Andy (phiên 25, nguyên văn): *"báo cáo thống kê tên mà gpt nhận dạng vết và đặt tên được theo nhóm tên. và hình đính kèm. tôi sẽ tái kiểm tra là đúng loại hay không? ví dụ: surface scratch sẽ là loại nào lớn nhỏ bé to..."*

**Phạm vi:** 438 box GPT có tên · 38 tên (gộp số nhiều) · 8 nhóm tên — mọi lượt GPT trên LineVue có hỏi tên (LVL-EXP-037 A-box / R · 038 · 053 N1-P0 / N1-P1 · 054). Model `gpt-6.1-sol` zero-shot. Chỉ đọc log, 0 USD. Script [ten_gpt.py](ten_gpt.py) → [phu_luc_a.json](phu_luc_a.json).

**Cách Andy kiểm:** mở **[kiem_tra_ten_gpt.xlsx](kiem_tra_ten_gpt.xlsx)** (1 dòng / box, cột vàng: *đúng / sai / không phải lỗi / không rõ* + *loại đúng là*) cạnh **trang ảnh** của nhóm (§2) — mỗi ô ảnh ghi **ID** · tên GPT · **rộng × dài px** · hình · thư mục. Khung cam = box GPT.

**Đọc cỡ:** px trên ảnh gốc 1920 × 1080 · **rộng = cạnh ngắn box**, **dài = cạnh dài** · TV = trung vị · hình: **dài mảnh** (dài ≥ 4 × rộng, rộng < 40) / **ngắn nhỏ** (dài < 60) / **gọn / vừa** / **to dày** (rộng ≥ 60). Nhóm tên + hình do Claude đặt để gom — Andy sửa được. `good` = thư mục LineVue (chưa kiểm). "Tự do" = prompt không gợi tên; còn lại prompt có thẻ lớp / ví dụ lỗi.

## 1. Bảng thống kê theo nhóm tên
| Nhóm | Box | Cỡ TV rộng × dài (px) | Khoảng rộng × dài | dài mảnh / ngắn nhỏ / gọn / to dày | Trên ảnh `good` | ID |
|---|---|---|---|---|---|---|
| **A1 scratch (xước)** | 169 | 19 × 128 | 6–117 × 23–524 | 108 / 16 / 30 / 15 | 111 | A1-001 … A1-169 |
| **A2 abrasion (mài mòn)** | 68 | 84 × 357 | 18–294 × 43–1080 | 14 / 2 / 14 / 38 | 18 | A2-001 … A2-068 |
| **A3 gouge (khoét / rãnh)** | 85 | 28 × 90 | 8–127 × 19–403 | 14 / 34 / 29 / 8 | 51 | A3-001 … A3-085 |
| **A4 scrape (cạo)** | 79 | 28 × 91 | 9–153 × 20–522 | 16 / 21 / 31 / 11 | 55 | A4-001 … A4-079 |
| **A5 dent / crush (dập / lõm)** | 5 | 25 × 48 | 13–105 × 31–264 | 0 / 3 / 1 / 1 | 3 | A5-001 … A5-005 |
| **A6 hư sợi (đứt / nứt / tách / sứt)** | 15 | 38 × 131 | 13–104 × 27–1080 | 3 / 4 / 5 / 3 | 7 | A6-001 … A6-015 |
| **A7 ăn mòn / bẩn / vật lạ** | 11 | 96 × 445 | 40–292 × 63–877 | 0 / 0 / 1 / 10 | 5 | A7-001 … A7-011 |
| **A8 khác** | 6 | 58 × 150 | 25–292 × 68–408 | 1 / 0 / 2 / 3 | 1 | A8-001 … A8-006 |

## 2. Từng nhóm — từng tên (cỡ + hình) và trang ảnh
### A1 scratch (xước) — 169 box
| Tên GPT | Box | Cỡ TV rộng × dài | Khoảng rộng × dài | dài mảnh / ngắn nhỏ / gọn / to dày | `good` | Prompt tự do |
|---|---|---|---|---|---|---|
| long scratch | 128 | 21 × 128 | 7–117 × 30–458 | 85 / 7 / 23 / 13 | 95 | 1 |
| surface scratch | 19 | 18 × 226 | 12–54 × 93–322 | 17 / 0 / 2 / 0 | 2 | 19 |
| scratch | 15 | 14 × 46 | 6–45 × 23–99 | 2 / 9 / 4 / 0 | 10 | 2 |
| longitudinal scratch | 4 | 52 × 289 | 11–90 × 158–524 | 2 / 0 / 0 / 2 | 1 | 4 |
| deep scratch | 3 | 13 × 79 | 12–25 × 58–126 | 2 / 0 / 1 / 0 | 3 | 2 |

![A1 A1_01.png](figs/ten/A1_01.png)

![A1 A1_02.png](figs/ten/A1_02.png)

![A1 A1_03.png](figs/ten/A1_03.png)

![A1 A1_04.png](figs/ten/A1_04.png)

### A2 abrasion (mài mòn) — 68 box
| Tên GPT | Box | Cỡ TV rộng × dài | Khoảng rộng × dài | dài mảnh / ngắn nhỏ / gọn / to dày | `good` | Prompt tự do |
|---|---|---|---|---|---|---|
| surface abrasion | 55 | 98 × 359 | 19–294 × 43–1080 | 11 / 2 / 10 / 32 | 12 | 55 |
| strand abrasion | 11 | 86 × 213 | 18–211 × 63–1079 | 2 / 0 / 3 / 6 | 5 | 11 |
| abrasion | 1 | 56 × 117 | 56–56 × 117–117 | 0 / 0 / 1 / 0 | 0 | 1 |
| longitudinal abrasion | 1 | 39 × 1080 | 39–39 × 1080–1080 | 1 / 0 / 0 / 0 | 1 | 1 |

![A2 A2_01.png](figs/ten/A2_01.png)

![A2 A2_02.png](figs/ten/A2_02.png)

### A3 gouge (khoét / rãnh) — 85 box
| Tên GPT | Box | Cỡ TV rộng × dài | Khoảng rộng × dài | dài mảnh / ngắn nhỏ / gọn / to dày | `good` | Prompt tự do |
|---|---|---|---|---|---|---|
| surface gouge | 38 | 27 × 86 | 14–127 × 31–403 | 8 / 13 / 12 / 5 | 11 | 38 |
| gouge | 16 | 15 × 29 | 11–19 × 19–42 | 0 / 16 / 0 / 0 | 16 | 11 |
| surface gouging | 16 | 44 × 210 | 21–103 × 81–355 | 2 / 0 / 12 / 2 | 10 | 16 |
| strand gouge | 9 | 19 × 45 | 8–44 × 25–320 | 2 / 5 / 2 / 0 | 8 | 6 |
| strand gouging | 6 | 45 × 226 | 28–61 × 157–321 | 2 / 0 / 3 / 1 | 6 | 6 |

![A3 A3_01.png](figs/ten/A3_01.png)

![A3 A3_02.png](figs/ten/A3_02.png)

### A4 scrape (cạo) — 79 box
| Tên GPT | Box | Cỡ TV rộng × dài | Khoảng rộng × dài | dài mảnh / ngắn nhỏ / gọn / to dày | `good` | Prompt tự do |
|---|---|---|---|---|---|---|
| scraping | 60 | 29 × 97 | 9–153 × 20–505 | 13 / 15 / 23 / 9 | 43 | 0 |
| scraped strand | 6 | 30 × 90 | 14–83 × 36–522 | 0 / 3 / 2 / 1 | 4 | 1 |
| scrape | 5 | 27 × 84 | 18–83 × 42–91 | 0 / 1 / 3 / 1 | 3 | 0 |
| long scrape | 3 | 28 × 201 | 18–34 × 103–229 | 2 / 0 / 1 / 0 | 2 | 0 |
| strand scraping | 2 | 32 × 64 | 23–41 × 54–74 | 0 / 1 / 1 / 0 | 0 | 0 |
| surface scraping | 2 | 32 × 144 | 26–39 × 116–173 | 1 / 0 / 1 / 0 | 2 | 0 |
| strand scrape | 1 | 11 × 36 | 11–11 × 36–36 | 0 / 1 / 0 / 0 | 1 | 0 |

![A4 A4_01.png](figs/ten/A4_01.png)

![A4 A4_02.png](figs/ten/A4_02.png)

### A5 dent / crush (dập / lõm) — 5 box
| Tên GPT | Box | Cỡ TV rộng × dài | Khoảng rộng × dài | dài mảnh / ngắn nhỏ / gọn / to dày | `good` | Prompt tự do |
|---|---|---|---|---|---|---|
| strand dent | 4 | 19 × 44 | 13–28 × 31–72 | 0 / 3 / 1 / 0 | 3 | 0 |
| crushed strand | 1 | 105 × 264 | 105–105 × 264–264 | 0 / 0 / 0 / 1 | 0 | 0 |

![A5 A5_01.png](figs/ten/A5_01.png)

### A6 hư sợi (đứt / nứt / tách / sứt) — 15 box
| Tên GPT | Box | Cỡ TV rộng × dài | Khoảng rộng × dài | dài mảnh / ngắn nhỏ / gọn / to dày | `good` | Prompt tự do |
|---|---|---|---|---|---|---|
| strand damage | 11 | 40 × 130 | 13–104 × 31–1080 | 1 / 3 / 4 / 3 | 6 | 11 |
| broken strand | 1 | 50 × 131 | 50–50 × 131–131 | 0 / 0 / 1 / 0 | 0 | 1 |
| cracked strand | 1 | 20 × 194 | 20–20 × 194–194 | 1 / 0 / 0 / 0 | 0 | 1 |
| separated strand | 1 | 20 × 269 | 20–20 × 269–269 | 1 / 0 / 0 / 0 | 1 | 0 |
| surface nick | 1 | 13 × 27 | 13–13 × 27–27 | 0 / 1 / 0 / 0 | 0 | 1 |

![A6 A6_01.png](figs/ten/A6_01.png)

### A7 ăn mòn / bẩn / vật lạ — 11 box
| Tên GPT | Box | Cỡ TV rộng × dài | Khoảng rộng × dài | dài mảnh / ngắn nhỏ / gọn / to dày | `good` | Prompt tự do |
|---|---|---|---|---|---|---|
| corrosion | 4 | 97 × 480 | 75–102 × 445–578 | 0 / 0 / 0 / 4 | 4 | 4 |
| oxidation | 3 | 80 × 341 | 71–274 × 276–564 | 0 / 0 / 0 / 3 | 1 | 0 |
| black stain | 1 | 80 × 131 | 80–80 × 131–131 | 0 / 0 / 0 / 1 | 0 | 0 |
| foreign material | 1 | 292 × 405 | 292–292 × 405–405 | 0 / 0 / 0 / 1 | 0 | 1 |
| surface pitting | 1 | 248 × 877 | 248–248 × 877–877 | 0 / 0 / 0 / 1 | 0 | 1 |
| weathering dirt | 1 | 40 × 63 | 40–40 × 63–63 | 0 / 0 / 1 / 0 | 0 | 0 |

![A7 A7_01.png](figs/ten/A7_01.png)

### A8 khác — 6 box
| Tên GPT | Box | Cỡ TV rộng × dài | Khoảng rộng × dài | dài mảnh / ngắn nhỏ / gọn / to dày | `good` | Prompt tự do |
|---|---|---|---|---|---|---|
| peeling coating | 2 | 32 × 112 | 31–33 × 68–155 | 1 / 0 / 1 / 0 | 0 | 0 |
| surface damage | 2 | 179 × 240 | 83–275 × 146–335 | 0 / 0 / 0 / 2 | 0 | 2 |
| surface scoring | 1 | 25 × 89 | 25–25 × 89–89 | 0 / 0 / 1 / 0 | 1 | 1 |
| tape wrapping | 1 | 292 × 408 | 292–292 × 408–408 | 0 / 0 / 0 / 1 | 0 | 1 |

![A8 A8_01.png](figs/ten/A8_01.png)

## 3. Claude đọc nhanh (V1 — chỉ mô tả, Andy kiểm mới chốt)
- **scratch** (A1): *surface scratch* = vệt **dài mảnh** (TV 18 × 226 px, 17 / 19 dài mảnh) — tên tự do nhất quán nhất; *scratch* trơn = vết **ngắn nhỏ** (14 × 46); *long scratch* (128) đến từ prompt có gợi tên, cỡ trải rộng (rộng 7–117).
- **abrasion** (A2): *surface / strand abrasion* = vùng **to dày** (TV ~ 90 × 300 px, có box cao cả ảnh 1080 px) — GPT dùng cho cả đoạn cáp nhiều vệt.
- **gouge** (A3): *gouge* trơn = vết **ngắn nhỏ** cục bộ (15 × 29, 16 / 16 ngắn nhỏ, đều thư mục `good`); *surface gouge* lẫn ngắn nhỏ / gọn / dài; *surface / strand gouging* = đoạn **dài vừa** (~45 × 220).
- **scrape** (A4): gần như chỉ từ prompt có gợi tên (EXP-054); cỡ trải đều.
- **dent / hư sợi / ăn mòn / khác** (A5–A8): **37 box** — ăn mòn / bẩn đều **to dày** (corrosion ~ 97 × 480).
- 438 box chưa có đáp án → không nói đúng / sai; đó là việc Andy kiểm.

