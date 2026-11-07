# ALN-RPT-026 — GPT zero-shot tự thấy gì trên ảnh LineVue: vết dày / mảnh / ngắn và khả năng đặt tên
ID: ALN-RPT-026 | Version: v2.0 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-004 (VLM tìm vùng) · SRS-CS-001 (khai báo lớp / prompt) · CONS-040 A1 / A5 · QĐ 92 (không dùng nhãn LineVue v1.5) · QĐ 128 (đọc LVL chỉ đọc) · bước pipeline 6 · J03
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)

Yêu cầu Andy (phiên 25, nguyên văn): *"khảo sát toàn bộ kết quả detect của gpt trên data linvue … khả năng nhận dạng defect thực tế zeroshot là gì? dài, mỏng, ngắn to dày, có kích thước và detect tên gọi là gì … vết dài mảnh thì gpt gọi là gì? gọi bao nhiêu tên list chi tiết"* · *"mục đích báo cáo: khả năng detect của chính gpt zeroshot trên linevue có thể thấy gì. không cần so trên andy."* · *"có thể hiểu detect vết nào dày mỏng và khả năng đặt tên của gpt trên linevue"* · *"cho tôi hình đại diện cho kết quả trên theo quy tắc 80/20 … hình image thật mà gpt detect"*.

**Cách làm:** gom **mọi box GPT đã trả** trên ảnh LineVue ở AutoLine + LVL (chỉ đọc log, 0 USD, không gọi API) — script [khao_sat.py](khao_sat.py) → [ket_qua.json](ket_qua.json) · [dai_dien.json](dai_dien.json). **Không so với nhãn người.** Model mọi lượt: **`gpt-6.1-sol`** gốc OpenAI, **zero-shot** (không train, không ảnh mẫu). Kích thước đo trên ảnh gốc 1920 × 1080: **bề rộng = cạnh ngắn box GPT**, **chiều dài = cạnh dài**.

**Hình dạng box GPT** (ngưỡng Claude đặt để mô tả, không phải chuẩn lớp): **dài mảnh** = dài ≥ 4 × rộng và rộng < 40 px · **ngắn nhỏ** = dài < 60 px · **to dày** = rộng ≥ 60 px · còn lại **gọn / vừa**.

## 0. Hình đại diện (80/20) — ảnh LineVue thật, box GPT vẽ
![Đại diện 80/20](figs/h5_dai_dien_80_20.png)

Cách chọn: 4 ảnh có **tỉ lệ 4 hình box gần nhất với toàn bộ 1.509 box** (≥ 4 box / ảnh) — 2 ảnh prompt tự do có tên (LVL-EXP-038) + 2 ảnh prompt v2.3 (AutoLine), mỗi cặp 1 thư mục `anomaly` + 1 `good`. Màu = hình box: **cam dài mảnh** · tím ngắn nhỏ · xanh gọn / vừa · **hồng to dày**; chữ = tên GPT tự đặt. Ba hình **dài mảnh + gọn / vừa + ngắn nhỏ = 84 % mọi box**; tên họ **"xước" = 92 % mọi tên** → hình này là phần lớn những gì GPT làm trên LineVue:
- **vệt dài mảnh dọc sợi → "surface scratch / longitudinal scratch"** (cam);
- **vùng xước rộng → "surface gouge / strand gouging"** (hồng);
- **ảnh thư mục `good` cũng bị khoanh y như ảnh `anomaly`** (cột 2, 4).

## 1. Trả lời ngắn
1. **GPT thấy nhiều nhất là vết dài mảnh dọc sợi:** 1.509 box → **dài mảnh 43 %** · gọn / vừa 23 % · ngắn nhỏ 18 % · to dày 17 %. Box trung vị **rộng 24 px × dài 128 px** (dài gấp 4,4 lần rộng).
2. **GPT thấy được vết rất mảnh** (rộng ~10–20 px) khi được cắt dải cáp và prompt đòi *"even when narrow"*; hỏi **cả ảnh** thì GPT chỉ khoanh **vùng to** (rộng trung vị 42–56 px). Phóng ×2 → box mảnh hơn nữa (rộng 16 px, 63 % dài mảnh).
3. **Prompt quyết định GPT thấy bao nhiêu:** 0,8 box / lượt (v2.2 nhiều câu loại trừ) → 4,3 (v2.3) → 9,1 (prompt liệt kê ví dụ lỗi, cắt 4 đoạn).
4. **GPT khoanh gần như ngang nhau trên ảnh thư mục `good` và `anomaly`** (v2.3: 3,9 vs 4,5 box / ảnh) — trên ảnh `good` cũng là vệt dọc sợi.
5. **Lặp lại:** cùng ảnh gọi 3 lần, **56–65 % box xuất hiện lại cả 3 lần**, 12–18 % chỉ 1 lần. Vết **to dày** và **ngắn nhỏ** lặp ổn định nhất.
6. **Đặt tên: 438 box có tên · 38 tên khác nhau · 92 % họ "xước / mài / khoét"** (*abrasion / gouge / scratch / scraping*); tên khác (corrosion, oxidation, tape wrapping, dent, broken / cracked strand) **hiếm**, chủ yếu ở box **to dày**.
7. **Tên theo hình (prompt tự do):** **dài mảnh → *surface scratch* / *surface abrasion* / *surface gouge*** · **ngắn nhỏ → *surface gouge* / *gouge* / *strand damage*** · **to dày → *surface abrasion* / *strand abrasion* / *corrosion***. Prompt có gợi tên lớp → dài mảnh gần như toàn **long scratch** (84 / 105).

## 2. Mọi lượt GPT trên ảnh LineVue (549 lượt gọi · 178 ảnh · 1.509 box · 438 box có tên)
| Lượt | Prompt | Lượt gọi | Ảnh | Box | Box / lượt | Ảnh có box: anomaly · good | Box / lượt: anomaly · good |
|---|---|---|---|---|---|---|---|
| LVL-EXP-037 (19/10) | mở + tên, **cả ảnh** (A-box) | 50 | 50 | 39 | 0,78 | 16 / 25 · 7 / 25 | 0,96 · 0,60 |
| LVL-EXP-037 | mở + tên, cả ảnh (R, lặp) | 50 | 50 | 41 | 0,82 | 17 / 25 · 8 / 25 | 1,08 · 0,56 |
| LVL-EXP-038 | mở + tên, dải cáp ×2 | 50 | 50 | 75 | 1,50 | 22 / 25 · 9 / 25 | 1,64 · 1,36 |
| LVL-EXP-053 N1-P0 (25/10) | mở trơn + tên | 24 | 24 | 43 | 1,79 | 9 / 14 · 5 / 10 | 1,71 · 1,90 |
| LVL-EXP-053 N1-P1 | thẻ lớp + tên | 24 | 24 | 51 | 2,12 | 10 / 14 · 6 / 10 | 2,43 · 1,70 |
| LVL-EXP-054 (25/10) | biến thể 1 + tên, 4 đoạn | 15 | 15 | 136 | **9,07** | 3 / 3 · 12 / 12 | 9,00 · 9,08 |
| LVL-EXP-054 | biến thể 2 + tên, 4 đoạn | 15 | 15 | 53 | 3,53 | 3 / 3 · 10 / 12 | 3,33 · 3,58 |
| ALN-EXP-019 E1 (02/11) | v2.2 ×1 (không hỏi tên) | 25 | 25 | 20 | **0,80** | 8 / 15 · 6 / 10 | 0,80 · 0,80 |
| ALN-EXP-019 E1 | v2.2 ×2 | 35 | 25 | 33 | 0,94 | 15 / 21 · 6 / 14 | 1,19 · 0,57 |
| ALN-EXP-019 E1 (03/11) | mở (QĐ 98) ×1 | 25 | 25 | 39 | 1,56 | 13 / 15 · 9 / 10 | 1,80 · 1,20 |
| ALN-EXP-019 E1 | **v2.3 ×1** | 25 | 25 | 107 | 4,28 | 15 / 15 · 10 / 10 | 4,53 · 3,90 |
| ALN-EXP-019 E1 | v2.3 ×2 | 35 | 25 | 201 | 5,74 | 19 / 21 · 14 / 14 | 5,71 · 5,79 |
| ALN-EXP-027 E3 (03/11) | v2.3 ×1 | 20 | 20 | 74 | 3,70 | 8 / 8 · 12 / 12 | 3,75 · 3,67 |
| ALN-EXP-032 pilot (04/11) | v2.3 ×1, lượt 2–3 | 46 | 23 | 185 | 4,02 | 24 / 26 · 20 / 20 | 4,27 · 3,70 |
| ALN-EXP-032 Q4 (04/11) | v2.3 ×1, 3 lượt | 90 | 30 | 327 | 3,63 | 36 / 36 · 53 / 54 | 4,83 · 2,83 |
| Stage 1 L01 (05/11) | v2.3 ×1 | 10 | 10 | 47 | 4,70 | 3 / 3 · 7 / 7 | 6,67 · 3,86 |
| ALN-030 `_09` (06/11) | v2.3 ×1 | 10 | 10 | 38 | 3,80 | 8 / 8 · 2 / 2 | 4,25 · 2,00 |

Ngoài bảng: LVL-EXP-037 A-point (điểm + tên, không có hình box) · LVL-EXP-041 ct050 (tên cố định "defect") · LVL-EXP-046 / 048–050 (log không ở dạng đọc được ở đây) · ALN-044 M1 (GPT chọn tên trên box người vẽ — không phải GPT tự detect). `anomaly` / `good` = **thư mục gốc của LineVue**, chưa kiểm.

## 3. GPT thấy vết dày hay mảnh
![Mọi box GPT](figs/h1_hinh_box_gpt.png)

**3.1 Phân bố hình dạng — 1.509 box:** dài mảnh **644 (43 %)** · gọn / vừa 342 (23 %) · ngắn nhỏ 269 (18 %) · to dày 254 (17 %).

**3.2 Prompt / cách cắt ảnh đổi hình GPT thấy:**
| Prompt | Box | Rộng TV (px) | Dài TV (px) | dài mảnh / ngắn nhỏ / gọn / to dày |
|---|---|---|---|---|
| mở + tên, **cả ảnh** (037 A-box) | 39 | **56** | **266** | 5 / 8 / 9 / **17** |
| mở + tên, dải cáp ×2 (038) | 75 | 23 | 162 | 25 / 18 / 16 / 16 |
| v2.2 ×1 | 20 | 36 | 137 | 4 / 2 / 8 / 6 |
| **v2.3 ×1** (dải cáp) | 778 | 25 | 129 | **335** / 133 / 185 / 125 |
| **v2.3 ×2** | 201 | **16** | 106 | **126** / 39 / 20 / 16 |
| biến thể 1, 4 đoạn (054) | 136 | 20 | 90 | 65 / 31 / 32 / 8 |

→ Hỏi cả ảnh: GPT khoanh **vùng to**. Cắt dải cáp + đòi vết hẹp: GPT xuống tới **vết mảnh ~10–20 px**. Phóng ×2 / cắt đoạn: box **mảnh và ngắn hơn**, nhiều hơn.

**3.3 Thư mục `good` vs `anomaly`** (mọi lượt): anomaly 808 box (rộng TV 26 px; to dày 162) · good 701 box (rộng TV 23 px; to dày 92). GPT khoanh trên ảnh `good` **gần bằng** ảnh `anomaly`, chủ yếu vệt **dài mảnh** (319 / 701); vùng **to dày** ít hơn rõ trên ảnh `good`.

**3.4 Lặp lại giữa các lượt** (v2.3 ×1, cùng ảnh gọi 3 lần; box lượt 1 gặp lại ở lượt 2 / 3 khi IoU ≥ 0,3):
| Bộ | Box lượt 1 | Gặp lại cả 2 lượt | 1 lượt | Không gặp lại |
|---|---|---|---|---|
| Q4 30 ảnh | 104 | **68 (65 %)** | 24 | 12 (12 %) |
| pilot 23 ảnh | 96 | **54 (56 %)** | 25 | 17 (18 %) |

Theo hình (Q4 · pilot, gặp lại cả 2 lượt): to dày 14 / 18 · 9 / 16 — ngắn nhỏ 15 / 22 · 9 / 13 — dài mảnh 24 / 40 · 26 / 43 — gọn / vừa 15 / 24 · 10 / 24.

## 4. Ảnh cắt — GPT khoanh gì (8 box ngẫu nhiên mỗi hình, seed cố định; khung cam = box GPT)
**4.1 Prompt v2.3 (AutoLine, không hỏi tên):**

![v2.3](figs/h4_anh_cat_v23.png)

**4.2 Prompt tự do có hỏi tên (LVL):**

![tên tự do](figs/h3_anh_cat_ten_tu_do.png)

Claude nhìn 64 ảnh cắt + 4 ảnh đại diện (V1 — mẫu nhỏ, không thay số): **dài mảnh** = vệt sáng / tối mảnh chạy dọc một sợi (vài box nằm ở khe giữa hai sợi / mép cáp) · **ngắn nhỏ** = vết cục bộ rõ: lõm, khoét, chấm đen, vảy · **gọn / vừa** = đoạn xước ngắn hoặc vùng mờ · **to dày** = cả đoạn cáp nhiều vệt; có box trùm khung đỡ / bu lông không thấy vết rõ; một ca **băng quấn** (*tape wrapping*).

## 5. Khả năng đặt tên
**438 box có tên · 38 tên khác nhau.** Họ tên (Claude gom bằng từ khoá — luật `HO` trong [khao_sat.py](khao_sat.py)): **xước / mài / khoét 402 (92 %)** · hư sợi / đứt / tưa 15 · bẩn / ố / ăn mòn / bám 11 · dập / lõm 5 · khác 3 · chung chung 2.

![Tên theo hình](figs/h2_ten_theo_hinh.png)

**5.1 Prompt tự do** (037 A-box / R · 038 · 053 N1-P0): 198 box · **25 tên**.
| Hình box | Box | Tên GPT đặt (số box) |
|---|---|---|
| **dài mảnh** | 51 | **surface scratch 17** · surface abrasion 11 · surface gouge 8 · strand gouging 2 · strand gouge 2 · longitudinal scratch 2 · surface gouging 2 · strand abrasion 2 · cracked strand 1 · strand damage 1 |
| **ngắn nhỏ** | 35 | **surface gouge 13** · gouge 11 · strand damage 3 · strand gouge 3 · surface abrasion 2 · surface nick 1 · scratch 1 · scraped strand 1 |
| gọn / vừa | 52 | surface gouge 12 · surface gouging 12 · surface abrasion 10 · strand damage 4 · strand gouging 3 · strand abrasion 3 · surface scratch 2 |
| **to dày** | 60 | **surface abrasion 32** · strand abrasion 6 · surface gouge 5 · **corrosion 4** · strand damage 3 · longitudinal scratch 2 · surface damage 2 · foreign material 1 · tape wrapping 1 |

**5.2 Prompt có gợi tên lớp** (053 N1-P1 thẻ lớp · 054 liệt kê ví dụ): 240 box · 19 tên — dài mảnh: **long scratch 84** · scraping 13 · long scrape 2 · ngắn nhỏ: scraping 15 · scratch 8 · long scratch 7 · gouge 5 · **strand dent 3** · gọn: scraping 23 · long scratch 23 · to dày: long scratch 13 · scraping 9 · **oxidation 3** · black stain 1 · crushed strand 1. → Tên **đi theo chữ trong prompt**.

**5.3 Tên trên ảnh `good` vs `anomaly`** (prompt tự do): anomaly — surface abrasion 43 · surface gouge 27 · surface scratch 17 · strand abrasion 6 · good — surface abrasion 12 · surface gouge 11 · gouge 11 · surface gouging 10 · strand damage 6 → **cùng một bộ tên** trên hai thư mục.

**5.4 Danh sách đủ 38 tên** (số box, mọi prompt): long scratch 128 · scraping 60 · surface abrasion 55 · surface gouge 38 · surface scratch 19 · surface gouging 16 · gouge 16 · scratch 15 · strand abrasion 11 · strand damage 11 · strand gouge 9 · strand gouging 6 · scraped strand 6 · scrape 5 · longitudinal scratch 4 · corrosion 4 · strand dent 4 · deep scratch 3 · oxidation 3 · long scrape 3 · surface damage 2 · peeling coating 2 · strand scraping 2 · surface scraping 2 · foreign material 1 · abrasion 1 · tape wrapping 1 · surface scoring 1 · cracked strand 1 · surface pitting 1 · broken strand 1 · surface nick 1 · longitudinal abrasion 1 · crushed strand 1 · black stain 1 · weathering dirt 1 · separated strand 1 · strand scrape 1.

## 6. Đánh giá — GPT zero-shot trên LineVue thấy được gì
- **Thấy được:** vệt **dài mảnh dọc sợi** (nhiều nhất) · vết **cục bộ rõ** (lõm / khoét / chấm đen — lặp ổn định) · vùng **to dày** nhiều vệt · vật lạ to (băng quấn).
- **Mảnh tới đâu:** xuống ~10–20 px **chỉ khi** cắt dải cáp + prompt đòi vết hẹp (+ phóng ×2); hỏi cả ảnh → chỉ vùng to.
- **Không phân biệt ảnh `good` / `anomaly`:** khoanh vệt dọc sợi trên cả hai.
- **Đặt tên:** nhất quán nhưng **nghèo** — 92 % một họ "xước"; phân biệt thô theo hình: **dài mảnh → scratch**, **ngắn nhỏ → gouge**, **to dày → abrasion**; hiếm khi gọi dập / đứt / ăn mòn. Có chữ gợi ý trong prompt thì lặp lại đúng chữ đó.
- **Không ổn định hoàn toàn:** ~1 / 3 box đổi giữa các lần gọi cùng ảnh.

## Phụ lục A — thống kê từng tên + ảnh cắt đủ 438 box để Andy kiểm
[PHU_LUC_A_TEN_GPT.md](PHU_LUC_A_TEN_GPT.md): 8 nhóm tên · cỡ rộng × dài + hình theo từng tên · 14 trang ảnh cắt ([figs/ten/](figs/ten/), mỗi ô có ID) · bảng kiểm [kiem_tra_ten_gpt.xlsx](kiem_tra_ten_gpt.xlsx) (Andy điền đúng / sai / không phải lỗi / không rõ + loại đúng).

## 7. Giới hạn
- Không so với nhãn người (theo yêu cầu) → báo cáo nói GPT **thấy / gọi** gì, không nói **đúng** hay không. Số đúng / sai theo nhãn chuẩn Hydro: EXP-019 / 027 / 032 và v1.0 của báo cáo này.
- Ngưỡng hình dạng và họ tên do Claude đặt để mô tả; ảnh cắt 8 box / hình, ảnh đại diện 4 ảnh.
- `good` / `anomaly` = thư mục LineVue, chưa kiểm (LVL-EXP-046: thư mục `good` có lỗi).
- Các lượt khác nhau về ngày / prompt / zoom / cách cắt → so hướng, không trừ trực tiếp. LVL-EXP-037 quy đổi theo ảnh gốc 1920 × 1080; EXP-054 theo khung đoạn cắt.

## Lịch sử phiên bản
| Version | Ngày | Thay đổi |
|---|---|---|
| v2.0 | 2026-11-06 | Andy *"không cần so trên andy"* · *"detect vết nào dày mỏng và khả năng đặt tên"* · *"hình đại diện … 80/20 … image thật"*: bỏ phần so nhãn Andy; gom mọi 1.509 box GPT; hình dạng theo prompt · good vs anomaly · lặp lượt · ảnh cắt · **hình đại diện 80/20** |
| v1.0 | 2026-11-06 | Bản đầu: tìm thấy theo lưới bề rộng × chiều dài so nhãn Andy chuẩn Hydro (v2.3: 0,54 · khít 0,22) · tên tự đặt · ALN-044 chọn lớp trên box Andy |
