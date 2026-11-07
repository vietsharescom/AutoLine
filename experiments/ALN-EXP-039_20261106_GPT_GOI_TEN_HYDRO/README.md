# ALN-EXP-039 — GPT zero-shot tự gọi tên vết trên 258 khung Hydro E1 (prompt mở + tên): thấy gì · gọi tên gì · tên rơi vào lớp chuyên gia nào
ID: ALN-EXP-039 | Version: v1.0 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-001 (khai báo lớp) · SRS-CS-004 (VLM tìm vùng) · [ALN-RPT-028](../../docs/records/reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA/README.md) [Phụ lục H](../../docs/records/reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA/PHU_LUC_H_HYDRO.md) §5 · [ALN-RPT-027](../../docs/records/reports/ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/README.md) · [ALN-EXP-019](../ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) (tập 258 khung + code gọi GPT) · QĐ 107 · QĐ 109 | Bước pipeline: 2 / 6 · J01 / J03
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-039 -- python experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/ten_hy.py --buoc <thu|goi|cham>` | Phần nặng: `runs/ALN-EXP-039/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-190** | Train? **KHÔNG** (chỉ hỏi GPT + đếm; nhãn chuyên gia Hydro chỉ dùng để đối chiếu) | Chỉ số chính: bảng **tên GPT × số box × cỡ × lớp chuyên gia trúng**
Stage: 0

## 1. Mục tiêu
Andy phiên 25 (nguyên văn): *"bảng thông kê so sánh: 1. cột tên list tất cả tên sắp xếp theo nhóm gần nhau, 2. cột của hydro số lượng defect của hydro và 3. số lượng defect linvue và 4. cột là kết quả từ chuyên gia của hydro thống kê"* → *"tại sao khg có số liệu hydro"* → *"thử Tập E1 đã dùng 258 (226 có vết + 32 sạch) ~1,7 USD"* · *"gọi tên"*.
Bảng so sánh ở RPT-028 Phụ lục H §5 chỉ có **29 box Hydro có tên** (LVL-EXP-037, 20 khung) so với **438 box LineVue**. Các lần chạy GPT khác trên Hydro (E1 · CAL-EXP-016 / 052 / 053 · gói James 579) **chỉ trả box, không có tên** (Claude đã quét log, phiên 25).
- **Q1:** trên Hydro, GPT tự gọi vết là gì — bao nhiêu tên, tên nào chiếm 80 %, theo nhóm (xước · mài mòn · khoét · cạo · dập · hư sợi · ăn mòn · khác — cùng nhóm RPT-026)?
- **Q2:** mỗi tên GPT rơi vào **lớp chuyên gia Hydro** nào (vd *broken strand* có trúng broken thật không; họ xước có rơi vào long scratch như 8 / 11 ở mẫu 29 box)?
- **Q3:** cỡ box (bề rộng < 20 · 20–40 · > 40 px) và hình (dài mảnh · ngắn nhỏ · gọn · to dày) theo từng tên — so LineVue (RPT-027).

## 2. Kết quả trước đây (đọc lại)
| Nguồn | Số | Ghi chú |
|---|---|---|
| LVL-EXP-037 A-box + A-point, Hydro 20 khung | 29 box · 11 tên · *broken strand* 8 (0 trúng broken thật) · họ xước → long scratch 8 / 11 · corrosion → deposit 4 / 4 | ít mẫu — chỉ hướng |
| ALN-EXP-019 E1 Hydro v2.2 ×1 (258 khung) | 291 box, không tên · box > 40 px trúng vết chuyên gia 85 % · 3,65 USD cho 516 lượt (×1 + ×2) | cùng tập khung dùng ở đây |
| LineVue (RPT-026 / 027) | 438 box có tên · 38 tên · họ xước + cạo 92 % | prompt mở, nhiều lần chạy |
| Hỏi từng lớp (LVL-EXP-037 J / Jd) | GPT nói "có" cả khi lớp không có (welded 16 / 18 · crushed kèm định nghĩa 17 / 18) | lý do dùng prompt mở, không liệt kê lớp |

## 3. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
### 3.1 Dữ liệu
| Vai trò | Bộ | Số | Ghi chú |
|---|---|---|---|
| Ảnh gửi GPT | Hydro E1 (`E1.nap_hy()`, cùng danh sách khung ALN-EXP-019) | **258 khung** (226 có vết chuyên gia + 32 sạch) | ảnh **cả khung** 1920 × 1080, không crop dải cáp (giống LVL-EXP-037 để so được) |
| Đối chiếu | box + lớp chuyên gia Hydro (`x16.nap`) | 7 lớp | **chỉ đếm, không train** |

### 3.2 Cấu hình (khoá trước khi chạy — ghi sha vào `runs/ALN-EXP-039/khoa.json`)
- Model `gpt-6.1-sol` · 1 lượt / khung (×1) · nhiệt độ mặc định (như LVL-EXP-037).
- **Prompt = nguyên văn LVL-EXP-037 A-box** (không sửa chữ nào, để so được với 29 box cũ + LineVue):
  > This is an inspection image of an overhead power-line cable (stranded conductor). Only consider the cable itself; ignore the background, clamps, bolts and support hardware. Find every defect on the cable that may need repair. For each defect give one tight bounding box and a short name (1-3 words) describing the defect. Coordinates are integers on a 0-1000 scale relative to the image width and height. Output only a JSON list: [{"bbox_2d": [x1, y1, x2, y2], "label": "<name>"}]. If there is no defect, output [].
- Code gọi: dùng lại lớp gọi + trần chi phí + chạy song song của `e1.py` (ALN-EXP-019) — không viết lại; quy toạ độ 0–1000 → px gốc.
- Key: `D:\AutoLine\.env` (như mọi lần chạy AutoLine). Không in key.

### 3.3 Các bước
1. `--buoc thu`: **3 khung** (1 sạch · 2 có vết) → kiểm JSON + toạ độ + chi phí / lượt; ước lại chi phí cả 258 — ước > trần → dừng, hỏi Andy.
2. `--buoc goi`: 255 khung còn lại (lượt đã có không gọi lại).
3. `--buoc cham` (0 USD): chuẩn hoá tên (số nhiều → số ít, chữ thường — như `khao_sat._chuan`) → nhóm A1–A8 (RPT-026 `ten_gpt.NHOM`) → **trúng lớp chuyên gia** theo luật ghép tâm E1 (`tim_vung.tam_trong`, nới max(5 px, 0,25 × cạnh ngắn)) → cỡ / hình (luật `hydro_gpt.hinh`) → bảng + hình.

### 3.4 Đầu ra
- Bảng 1: tên GPT · số box · % · % cộng dồn · cỡ (< 20 / 20–40 / > 40) · **lớp chuyên gia trúng** (đếm từng lớp + "không trúng vết nào").
- Bảng 2: theo nhóm A1–A8 — Hydro (mới) · LineVue (RPT-027) · lớp chuyên gia trúng → **thay bảng so sánh 29 box** ở RPT-028 Phụ lục H.
- Bảng 3: ngược lại — mỗi lớp chuyên gia, GPT gọi bằng những tên nào (bao nhiêu vết chuyên gia GPT không vẽ).
- Hình: lưới crop mỗi tên (≤ 12 crop / tên, như RPT-026 Phụ lục A) để Andy tự kiểm.

### 3.5 Kỳ vọng (ghi trước, để so sau khi chạy)
- ~1,1 box / khung (như E1 ×1) → **~250–330 box có tên**.
- Nhóm "hư sợi" (*broken strand / strand damage*) nhiều nhất trên Hydro (mẫu 29 box: 48 %); trúng broken thật **thấp** (mẫu: 0 / 8).
- Họ xước (scratch / abrasion / gouge) → **long scratch ≥ 60 %**; corrosion → deposit.
- spaced / bent / welded: GPT **ít khi gọi đúng tên** (mẫu: 0 lần).
- Trái kỳ vọng thì ghi đúng như số ra, không chỉnh.

### 3.6 Chi phí
- Ước (V2, từ số thật): LVL-EXP-037 A-box ~2.526 token vào + ~150 ra / lượt ≈ **0,0066 USD / lượt** (giá 2 / 10 USD mỗi triệu token vào / ra — bên thứ ba, chưa đối chiếu hoá đơn) → 258 lượt ≈ **1,7 USD**.
- **Trần 2,0 USD** — code dừng khi vượt, hỏi Andy.
- Đã gọi thử key LineVue phiên 25 (1 lượt chữ, < 0,001 USD) — không tính vào EXP này.

## 4. Rủi ro / giới hạn
- Tập 258 khung là **tập chuyên gia đã tuyển chọn** (như E1) — không phải mẫu ngẫu nhiên toàn Hydro (4.798 ảnh).
- Chuyên gia có thể **không vẽ** vết nhỏ GPT thấy → "không trúng vết nào" ≠ chắc chắn sai (Phụ lục H §3 đã thấy box nhỏ khoanh khe tối giữa sợi).
- 1 lượt / khung — không đo độ lặp tên (LineVue RPT-026 có đo lặp).

### Giới hạn gold E3
Không dùng gold E3 (chỉ ảnh + nhãn chuyên gia Hydro) → cờ `CUNG_VIDEO_KHAC_KHUNG` (FID-013 v1.2 §3.3b-5) **không áp dụng**.

## 5. Kết quả
Chạy 2026-11-06 (V0): `run-thu` (3 khung, 0,019 USD, ước 1,61 USD → dưới trần) → `run-goi` (255 khung) → `run-cham` / `run-cham2` (0 USD; `cham2` chỉ sửa chữ trên hình). Log gọi `runs/ALN-EXP-039/goi_ten_hy.jsonl` (ngoài git) · số [ket_qua.json](ket_qua.json) · khoá `runs/ALN-EXP-039/khoa.json` (prompt sha `7c3c5b43…`, nguyên văn [prompt_mo.txt](prompt_mo.txt)). Code [ten_hy.py](ten_hy.py).
Lệch so README §3.2 (ghi rõ): gọi **không** `response_format` (prompt đòi "JSON list" — giữ như LVL-EXP-037; `e1.Goi.mot` dùng schema `boxes` nên lớp con `Goi` viết lại hàm `mot`, phần còn lại dùng lại `e1.py`). 258 / 258 lượt đọc được JSON, 0 lỗi.
"Trúng" = tâm box GPT nằm trong box chuyên gia nới max(5 px, 0,25 × cạnh ngắn) (luật E1); nhóm tên = `ten_gpt.NHOM` (RPT-026) — *loose strand / birdcaging / damaged strand* rơi vào nhóm "khác" theo luật cũ.

**Kết luận (§13.1): ĐẠT** — thí nghiệm khảo sát, mục tiêu = có đủ số trả lời Q1–Q3: 258 / 258 lượt, 0 lỗi, 1,70 USD < trần 2. Kỳ vọng §3.5 đúng 3 / 5; họ xước → long scratch trái kỳ vọng (§6).

### 5.1 Tổng
| Mục | Số |
|---|---|
| Khung gọi / lỗi | 258 / 0 |
| Khung có ≥ 1 box | 192 / 258 |
| Khung sạch có box | 4 / 32 |
| Box có tên | **264** (1,02 / khung) |
| Số tên khác nhau | **29** |
| Bề rộng < 20 / 20–40 / > 40 px | 6 / 49 / 209 (2 / 19 / 79 %) |
| Hình dài mảnh / ngắn nhỏ / gọn / to dày | 11 / 33 / 45 / 175 |
| Box không trúng vết chuyên gia nào | 58 (22 %) |
| Token vào / ra · USD | 665,640 / 36,942 · **1.7007 USD** (giá V2 chưa đối chiếu hoá đơn) |

### 5.2 Bảng 1 — mỗi tên GPT: số · % · cỡ · lớp chuyên gia trúng (xếp theo số box)
| # | Tên GPT | Nhóm | Số | % | % cộng dồn | Rộng TV (px) | < 20 / 20–40 / > 40 | Trúng lớp chuyên gia |
|---|---|---|---|---|---|---|---|---|
| 1 | broken strand | hư sợi | 68 | 25.8 | 25.8 | 75 | 0 / 12 / 56 | broken strand 27 · welded strand 10 · spaced strand 9 · bent strand 8 · không trúng vết nào 7 |
| 2 | strand damage | hư sợi | 37 | 14.0 | 39.8 | 75 | 0 / 8 / 29 | welded strand 12 · crushed 9 · deposit 5 · không trúng vết nào 5 · broken strand 4 |
| 3 | surface abrasion | abrasion | 32 | 12.1 | 51.9 | 189 | 0 / 0 / 32 | deposit 14 · không trúng vết nào 9 · long scratch 7 · spaced strand 2 |
| 4 | strand abrasion | abrasion | 17 | 6.4 | 58.3 | 95 | 0 / 0 / 17 | crushed 4 · deposit 3 · long scratch 3 · welded strand 2 · spaced strand 2 |
| 5 | loose strand | khác | 16 | 6.1 | 64.4 | 185 | 0 / 0 / 16 | spaced strand 7 · broken strand 5 · không trúng vết nào 3 · bent strand 1 |
| 6 | surface gouge | gouge | 14 | 5.3 | 69.7 | 30 | 0 / 9 / 5 | không trúng vết nào 8 · deposit 3 · spaced strand 2 · welded strand 1 |
| 7 | surface damage | khác | 11 | 4.2 | 73.9 | 110 | 0 / 0 / 11 | deposit 9 · broken strand 1 · không trúng vết nào 1 |
| 8 | strand gouge | gouge | 10 | 3.8 | 77.7 | 44 | 0 / 5 / 5 | crushed 3 · không trúng vết nào 2 · deposit 2 · bent strand 2 · broken strand 1 |
| 9 | strand gouging | gouge | 10 | 3.8 | 81.4 | 42 | 0 / 5 / 5 | không trúng vết nào 4 · crushed 4 · deposit 1 · spaced strand 1 |
| 10 | strand nick | hư sợi | 6 | 2.3 | 83.7 | 26 | 2 / 4 / 0 | không trúng vết nào 5 · spaced strand 1 |
| 11 | strand separation | hư sợi | 6 | 2.3 | 86.0 | 206 | 0 / 0 / 6 | spaced strand 6 |
| 12 | corrosion | ăn mòn / bẩn / vật lạ | 5 | 1.9 | 87.9 | 150 | 0 / 1 / 4 | deposit 5 |
| 13 | gouged strand | gouge | 4 | 1.5 | 89.4 | 89 | 0 / 0 / 4 | crushed 2 · không trúng vết nào 2 |
| 14 | surface gouging | gouge | 4 | 1.5 | 90.9 | 69 | 0 / 0 / 4 | không trúng vết nào 2 · bent strand 1 · long scratch 1 |
| 15 | burn damage | khác | 3 | 1.1 | 92.0 | 99 | 0 / 0 / 3 | deposit 2 · welded strand 1 |
| 16 | abrasion | abrasion | 3 | 1.1 | 93.2 | 108 | 0 / 0 / 3 | deposit 3 |
| 17 | raised burr | khác | 2 | 0.8 | 93.9 | 21 | 1 / 1 / 0 | không trúng vết nào 2 |
| 18 | birdcaging | khác | 2 | 0.8 | 94.7 | 433 | 0 / 0 / 2 | spaced strand 2 |
| 19 | separated strand | hư sợi | 2 | 0.8 | 95.5 | 178 | 0 / 0 / 2 | spaced strand 1 · bent strand 1 |
| 20 | damaged strand | khác | 2 | 0.8 | 96.2 | 108 | 0 / 1 / 1 | welded strand 1 · broken strand 1 |
| 21 | surface nick | hư sợi | 2 | 0.8 | 97.0 | 19 | 2 / 0 / 0 | không trúng vết nào 2 |
| 22 | surface corrosion | ăn mòn / bẩn / vật lạ | 1 | 0.4 | 97.3 | 123 | 0 / 0 / 1 | deposit 1 |
| 23 | surface pit | khác | 1 | 0.4 | 97.7 | 17 | 1 / 0 / 0 | deposit 1 |
| 24 | deep scratch | scratch | 1 | 0.4 | 98.1 | 312 | 0 / 0 / 1 | long scratch 1 |
| 25 | cracked strand | hư sợi | 1 | 0.4 | 98.5 | 21 | 0 / 1 / 0 | không trúng vết nào 1 |
| 26 | strand dent | dent / crush | 1 | 0.4 | 98.9 | 54 | 0 / 0 / 1 | crushed 1 |
| 27 | surface scratch | scratch | 1 | 0.4 | 99.2 | 35 | 0 / 1 / 0 | không trúng vết nào 1 |
| 28 | protruding strand | khác | 1 | 0.4 | 99.6 | 58 | 0 / 0 / 1 | không trúng vết nào 1 |
| 29 | surface pitting | ăn mòn / bẩn / vật lạ | 1 | 0.4 | 100.0 | 30 | 0 / 1 / 0 | không trúng vết nào 1 |

### 5.3 Bảng 2 — so sánh tên Hydro ↔ LineVue, xếp theo nhóm (yêu cầu Andy: tên · Hydro · LineVue · kết quả chuyên gia Hydro)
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

### 5.4 Bảng 3 — gộp theo nhóm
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

### 5.5 Bảng 4 — ngược lại: mỗi lớp chuyên gia, GPT có vẽ không + gọi bằng tên gì
| Lớp chuyên gia | Vết | GPT vẽ trúng | % | GPT gọi là (số box) |
|---|---|---|---|---|
| spaced strand | 122 | 40 | 33 % | broken strand 16 · loose strand 7 · strand separation 6 · surface abrasion 3 · birdcaging 2 |
| broken strand | 71 | 39 | 55 % | broken strand 27 · loose strand 5 · strand damage 4 · damaged strand 1 · strand gouge 1 |
| deposit | 57 | 50 | 88 % | surface abrasion 14 · surface damage 9 · strand damage 5 · corrosion 5 · strand abrasion 3 |
| crushed | 44 | 29 | 66 % | strand damage 9 · broken strand 6 · strand abrasion 4 · strand gouging 4 · strand gouge 3 |
| long scratch | 38 | 13 | 34 % | surface abrasion 7 · strand abrasion 3 · surface gouging 2 · deep scratch 1 |
| welded strand | 33 | 28 | 85 % | strand damage 12 · broken strand 11 · strand abrasion 2 · damaged strand 1 · burn damage 1 |
| bent strand | 24 | 16 | 67 % | broken strand 8 · strand damage 2 · strand gouge 2 · strand abrasion 1 · loose strand 1 |

### 5.6 Hình — crop từng tên (≤ 12 / tên; khung đỏ = box GPT; chữ xanh = lớp chuyên gia trúng · bề rộng)
[Trang 1](figs/ten_01.png) (broken strand · strand damage · surface abrasion · strand abrasion · loose strand · surface gouge) · [Trang 2](figs/ten_02.png) · [Trang 3](figs/ten_03.png) · [Trang 4](figs/ten_04.png) · [Trang 5](figs/ten_05.png)

![Trang 1](figs/ten_01.png)

### 5.7 Hình dáng vết theo nhóm tên — LineVue ↔ Hydro (Andy phiên 25: *"cho hình tên các loại lỗi defect phát hiện trong hydro giống thống kê này … so sánh hình dáng"*)
Script [hinh_ten.py](hinh_ten.py) (0 USD). **Ảnh mọi box Hydro, cùng kiểu RPT-026 Phụ lục A** (ID `HA*-nnn`, khung xanh, dòng 3 = lớp chuyên gia tại box; ID → khung / toạ độ ở [hinh_ten.json](hinh_ten.json)):
[H_A1_01](figs/ten/H_A1_01.png) scratch · [H_A2_01](figs/ten/H_A2_01.png) [H_A2_02](figs/ten/H_A2_02.png) abrasion · [H_A3_01](figs/ten/H_A3_01.png) gouge · [H_A5_01](figs/ten/H_A5_01.png) dent · [H_A6_01](figs/ten/H_A6_01.png) [H_A6_02](figs/ten/H_A6_02.png) [H_A6_03](figs/ten/H_A6_03.png) hư sợi · [H_A7_01](figs/ten/H_A7_01.png) ăn mòn · [H_A8_01](figs/ten/H_A8_01.png) khác. (scrape: Hydro 0 box.) LineVue tương ứng: [RPT-026 figs/ten](../../docs/records/reports/ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/figs/ten/) (ID `A*-nnn`, khung cam).

**Trang so sánh** (mỗi nhóm: hàng trên LineVue khung cam, hàng dưới Hydro khung xanh, 8 box rải đều theo bề rộng nhỏ → to): [A1](figs/so_sanh/A1.png) · [A2](figs/so_sanh/A2.png) · [A3](figs/so_sanh/A3.png) · [A4](figs/so_sanh/A4.png) · [A5](figs/so_sanh/A5.png) · [A6](figs/so_sanh/A6.png) · [A7](figs/so_sanh/A7.png) · [A8](figs/so_sanh/A8.png)

| Nhóm tên | LineVue: box · rộng × dài TV · hình nhiều nhất | Hydro: box · rộng × dài TV · hình nhiều nhất | Khác nhau nhìn thấy (V1, đọc hình) |
|---|---|---|---|
| scratch | 169 · 19 × 128 px · dài mảnh 64 % | 2 · 173 × 443 · to dày | LineVue: vạch sáng mảnh dọc sợi; Hydro gần như không gọi "scratch" |
| abrasion | 68 · 84 × 357 · to dày 56 % | 52 · 121 × 439 · **to dày 98 %** | LineVue: box dài ôm đoạn sợi trầy; Hydro: box to ôm cả đoạn cáp — mảng bẩn tối, vùng mờ (trúng deposit nhiều nhất) |
| gouge | 85 · **28 × 90** · ngắn nhỏ 40 % | 42 · 43 × 147 · to dày 38 % | LineVue: rãnh / vết khía mảnh; Hydro: **lỗ / đốm tối** trên sợi, mảnh sợi bị khoét |
| scrape | 79 · 28 × 91 · gọn 39 % | 0 | chỉ LineVue |
| dent / crush | 5 · 25 × 48 | 1 · 54 × 105 | ít mẫu cả 2 |
| hư sợi | 15 · 38 × 131 · gọn 33 % | **122** · 74 × 156 · to dày 60 % | LineVue: vết khía nhỏ; Hydro: **sợi đứt / bung / xoắn lệch** — biến dạng 3D rõ |
| ăn mòn / bẩn | 11 · 96 × 445 · to dày 91 % | 7 · 133 × 419 · to dày 71 % | giống nhau: mảng màu / bẩn rộng |
| khác | 6 · 58 × 150 | 38 · 114 × 430 · to dày 76 % | Hydro: *loose strand / birdcaging* = sợi bung khỏi bó (gần spaced) |

**Đọc nhanh:** cùng một nhóm tên, box Hydro **rộng hơn ~1,4–2 lần** (bề rộng TV; bỏ scratch Hydro chỉ 2 box) và tả vết **biến dạng / bẩn rõ**; LineVue tả **vạch mảnh trên mặt sợi**. Tên GPT bám theo hình nhìn thấy, nên cùng tên ở 2 bộ là 2 loại vết khác nhau.

![So sánh gouge](figs/so_sanh/A3.png)

## 6. Đánh giá
**So kỳ vọng ghi trước (§3.5):**
| Kỳ vọng | Kết quả | Đạt? |
|---|---|---|
| ~250–330 box có tên | 264 box · 29 tên | ✅ |
| Nhóm "hư sợi" nhiều nhất; trúng broken thật thấp | hư sợi 122 (46 %) ✅ · nhưng tên *broken strand* trúng **broken thật 27 / 68 (40 %)** — cao hơn mẫu 29 box (0 / 8) | một phần |
| Họ xước (scratch / abrasion / gouge) → long scratch ≥ 60 % | 96 box → **long scratch 12 (13 %)** · deposit 26 · crushed 13 · không trúng 30 | ❌ **sai** — mẫu 8 / 11 cũ là may |
| corrosion → deposit | 6 / 7 | ✅ |
| Không gọi đúng tên spaced / bent / welded | 0 lần "spaced" / "bent" / "welded"; nhưng *loose strand · strand separation · birdcaging · separated strand* trúng **spaced 16 / 26** | ✅ (tên khác, nghĩa gần spaced) |

**Nhận xét (V1 — đọc từ bảng + trang hình 1):**
1. **Trên Hydro GPT thấy vết to và gọi theo "hư hỏng sợi":** 79 % box rộng > 40 px; 3 tên đầu (*broken strand · strand damage · surface abrasion*) = 52 % box. Khác hẳn LineVue (họ xước + cạo 74 % + 18 %).
2. **Tên GPT không khớp lớp chuyên gia, trừ broken + deposit một phần:** *broken strand* → broken 40 % · *corrosion* → deposit 6 / 7 · *strand separation* → spaced 6 / 6. Còn lại tên rải nhiều lớp: *strand damage* → welded 12 · crushed 9 · deposit 5; *surface abrasion* → deposit 14 · long scratch 7.
3. **welded / crushed / bent không có tên riêng:** GPT gọi welded là *strand damage* / *broken strand* (23 / 27 box trúng welded); bent → *broken strand* 8 / 16; crushed → *strand damage* 9, họ khoét 9.
4. **GPT bỏ sót nhiều spaced + long scratch:** chỉ vẽ trúng 33 % vết spaced (40 / 122) và 34 % long scratch (13 / 38); vẽ trúng nhiều deposit (88 %) và welded (85 %) — vết to, tương phản mạnh.
5. **Box "không trúng" (22 %) không hẳn sai:** trang 1, *surface gouge* không trúng thường là lỗ / đốm tối nhỏ (20–36 px) trên sợi — có thể chuyên gia không vẽ; chưa kiểm từng box.
6. **Luật gom tên LineVue (RPT-027 v1.2: họ xước → long scratch) KHÔNG dùng được cho Hydro:** cùng tên *abrasion / gouge* trên Hydro rơi vào deposit / crushed nhiều hơn long scratch. Tên GPT tả **hình thấy**, không theo bộ lớp; nghĩa của tên đổi theo bộ dữ liệu.

**Kiểm lại theo Andy (phiên 25, hình H_A2_01: "hình này thể hiện deposit nhưng tên abrasion … gpt detect sai hay claude lộn"):** đọc lại log thô `goi_ten_hy.jsonl` (V0). Khung `C03_A03_frame_000336`: GPT trả 3 box, **cả 3 ghi `"label":"Abrasion"`**; box GPT sau quy toạ độ trùng 3 box deposit chuyên gia, lệch ≤ 8 px (HA2-001 / 002 / 003). Khung `C01_A03_frame_000302`: GPT ghi `"Strand abrasion"`, trùng box deposit chuyên gia (HA2-006). → **Claude không ghép lộn; GPT tìm đúng chỗ deposit nhưng gọi sai tên.** Nhóm abrasion: 20 / 52 box là deposit. Lưu ý thêm: nhiều box là **cùng vết ở khung liền nhau** (vd HA2-036 / 037 / 038) → số box đếm cả lặp, không phải số vết khác nhau.

**Kết luận:** GPT zero-shot gọi tên được vết Hydro theo kiểu mô tả chung (hư sợi, mài mòn, khoét); **không dùng tên GPT để điền lớp Hydro** (chỉ *broken strand* ~40 % và *corrosion* → deposit có tín hiệu). Phù hợp hướng hiện hành: GPT tìm vùng, lớp do bộ điền lớp riêng / người chốt (CONS-040 A6, EXP-038).

## 7. Việc tiếp
- Cập nhật [RPT-028 Phụ lục H](../../docs/records/reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA/PHU_LUC_H_HYDRO.md) §5: thay bảng 29 box bằng bảng 264 box (đã làm cùng lượt).
- (Đề xuất, chưa trong kế hoạch — Andy quyết) Andy xem 5 trang hình, đánh dấu box "không trúng" nào là vết thật → biết GPT thấy vết chuyên gia bỏ qua bao nhiêu.

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-06 | DRAFT — Andy phiên 25 "thử Tập E1 đã dùng 258 … ~1,7 USD" · "gọi tên"; chờ Andy duyệt README (QĐ 109) |
| v0.1 APPROVED | 2026-11-06 | Andy "duyêt" (phiên 25) → **QĐ 157** ([nguồn](../../docs/records/source/20261106_andy_aln_qd157_duyet_exp039_gpt_goi_ten_hydro.md)) |
| v1.0 DONE | 2026-11-06 | Chạy 258 khung · 264 box · 29 tên · 1,70 USD · §5–7 + 5 trang hình |
