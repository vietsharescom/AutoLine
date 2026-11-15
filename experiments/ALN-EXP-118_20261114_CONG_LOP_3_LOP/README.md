# ALN-EXP-118 — Cổng lớp trước khi gom: scratch / deposit / abrasion (DINOv2 + đặc tính đo)
ID: ALN-EXP-118 | Version: v1.1 | Status: **DONE — KHÔNG ĐẠT** (README APPROVED QĐ 303, Andy Tin #1534) | Date: 2026-11-14
Truy vết: [QĐ 302](../../docs/records/source/20261114_andy_aln_qd302_cay_gom_4_buoc.md) (cây gom 4 bước) · [BANG_40_O §6](../ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/BANG_40_O_ANDY_SO_DO.md) (kiểm mù: luật vùng li ti bắt nhầm deposit / abrasion 0 / 4) · nối [EXP-029](../ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) (DINOv2 kNN LineVue 0,31 / 0,51 — nhãn crushed cũ + deposit 8 mẫu) · kế hoạch chuẩn ALN-RPT-046 V7 (gọi tên DINOv2-kNN) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-118/` (ngoài git) | Dự án: AutoLine | Train: KHÔNG train detector (chỉ kNN / logistic trên embedding) | Chi phí: 0 USD, GPU RTX 2060 / CPU máy Andy (QĐ 201)

---

## 0. Vì sao
Kiểm mù tấm mở rộng (Andy Tin #1531): cây gom QĐ 302 viết cho scratch, gặp **deposit / abrasion** mảng rộng thì gọi nhầm "vùng li ti" (0 / 4). → **phải biết lớp trước**, rồi mới gom 1 vết / vùng / nhô. Andy Tin #1532 *"cổng lớp chạy trước (scratch / deposit / abrasion). dùng thuật toán nào"* → Claude đề xuất DINOv2 + đặc tính → Tin #1533 *"ok"* cho viết README.

## 1. Câu hỏi
Máy gán đúng **3 lớp** (scratch gồm gouge — QĐ 213 / 214 · deposit · abrasion) cho box LineVue có sẵn đến đâu, **trên video chưa học**?

## 2. Dữ liệu (nhãn Andy, không đo mới nhãn)
| Lớp | Nguồn nhãn | Box | Video |
|---|---|---|---|
| scratch | nhóm Andy v5 `long_scratch` + `gouge_nick` | 335 | 11 |
| deposit | nhóm Andy v5 `deposit` (định nghĩa v5 — QĐ 283 / 284) | 60 | 15 |
| abrasion | nhóm Andy v5 `abrasion` | 47 | 10 |
| bổ sung | 74 ô Andy chấm 14/11 (EXP-072 40 ô + tấm mở rộng 34 ô) — chỉ ô Andy ghi rõ scratch / deposit / abrasion | ~55 | |
**Loại:** gold E3 · Q4 · video nghiệm thu `inspection_09` / `inspection_14` (QĐ 153 / 295 — scratch `_09` 24 box bỏ) · nhãn LineVue v1.5 (QĐ 92) · lọc box trùng (cùng ảnh, chồng nhau → 1). Lớp nhô / OTHER **không** vào 3 lớp (báo riêng điểm tin cậy).

## 3. Cách làm (khoá trước)
1. Cắt box + lề 0,5 sợi, đưa về **thang người** 35 px / sợi (QĐ 300), cạnh dài 224 px.
2. Embedding **DINOv2-small** (`models/dinov2_small`, trung bình patch — như EXP-029 / 040).
3. Ba bộ phân loại (chọn trước, so cùng lúc):
   - **C1** kNN k = 5 cosine trên embedding;
   - **C2** logistic (cân lớp, C = 1) trên embedding;
   - **C3** logistic trên embedding **+ đặc tính đo** (rộng / dài theo sợi · B2 · S · vết tối / sáng · tương phản — đã có trong REF-018 V3 / EXP-114 / 116).
   - Đối chứng: **K0** chỉ hình học box · **R7k** lớp RF-DETR (nếu box khớp) · luôn đoán scratch.
4. **Chia bỏ-1-video** (mỗi lần giữ 1 video làm thử, học trên video còn lại) — không chia ngẫu nhiên theo box.
5. Độ tin = xác suất / tỉ lệ phiếu top-1; ngưỡng tin chọn trên phần học (không trên phần thử).

## 4. Đánh giá · tiêu chí (ghi trước)
- macro-F1 3 lớp · recall / precision từng lớp · ma trận nhầm · KTC 95 % bootstrap theo video.
- **ĐẠT:** bộ tốt nhất **macro-F1 ≥ 0,80** và **recall mỗi lớp ≥ 0,70**, hơn đối chứng K0 ≥ 0,10.
- **ĐẠT có cờ:** macro-F1 ≥ 0,70 → dùng làm cổng **có ngưỡng tin**: box tin cao → đi cây gom; box tin thấp → người xem.
- **KHÔNG ĐẠT:** < 0,70 → cổng lớp = người chọn lớp (máy chỉ xếp hạng), ghi rõ cặp nhầm.
- Báo thêm: % box được tự gán ở ngưỡng tin cho P lớp ≥ 0,90 (= số box người khỏi phải chọn lớp).

## 5. Đầu ra
`runs/ALN-EXP-118/ket_qua.json` · `figs/f1_theo_bo.png` · `figs/nham_3_lop.png` · `figs/vi_du_nham.png` (8 box nhầm điển hình) · bảng theo video.
Đạt → đề xuất ghi vào REF-018 V3 Phần D (cổng lớp, quyền **gợi lớp** khi THRESHOLD_VALIDATED) + chạy lại cây gom QĐ 302 sau cổng trên tấm mở rộng.

## 6. Rủi ro
- scratch dồn ở `inspection_29` (153 / 335) → bỏ-1-video có thể lệch; báo riêng fold `_29`.
- deposit / abrasion ít (60 / 47) → KTC rộng.
- Nhãn nhóm v5 do 1 người (Andy) — không có đồng thuận người 2.
- Lớp nhô / OTHER lẫn trong box → điểm tin thấp là mong muốn; báo riêng.

## 7. Kết quả (14/11 — [cong_lop.py](cong_lop.py), tham số khoá)
Sau lọc (E3 / Q4 / `_09` `_14` / box trùng chồng nhau / ô Andy nói không thuộc 3 lớp): **scratch 170 · deposit 26 · abrasion 27 · 17 video** (ít hơn số thô 335 / 60 / 47 vì box deposit / abrasion chồng nhau trong cùng ảnh). Lệch so README: **không chạy đối chứng R7k** (cần chạy RF-DETR — để sau). Số: `runs/ALN-EXP-118/ket_qua.json`.

| Bộ (bỏ-1-video) | macro-F1 [KTC 95 % theo video] | recall scratch · deposit · abrasion | phủ ở P ≥ 0,90 |
|---|---|---|---|
| C1 DINOv2 kNN | 0,49 [0,36–0,59] | 0,96 · 0,31 · 0,11 | — |
| C2 DINOv2 logistic | 0,55 [0,46–0,65] | 0,88 · 0,50 · 0,22 | 58 % box |
| **C3 DINOv2 + đặc tính** | **0,57** [0,48–0,65] | 0,89 · **0,54** · **0,22** | **55 % box (P 0,90)** |
| K0 chỉ hình học box | 0,52 [0,42–0,57] | 0,83 · 0,54 · 0,15 | — |
| luôn đoán scratch | 0,29 | 1 · 0 · 0 | — |

Ma trận nhầm C3 (hàng Andy · cột máy): scratch 151 / 3 / 16 · deposit 9 / **14** / 3 · abrasion **17** / 4 / **6**.
Theo video: `_15` 97 % · `_29` 90 % (scratch nhiều) ↔ `_04` 40 % · `_22` 25 % · `_47` 45 % (deposit / abrasion nhiều).

![macro-F1 + nhầm](figs/f1_theo_bo.png)

## 8. Kết luận — KHÔNG ĐẠT
1. **macro-F1 tốt nhất 0,57** (< 0,70 mức có cờ); DINOv2 + đặc tính chỉ hơn hình học box **+0,05** (< 0,10).
2. **Abrasion gần như không nhận được** (recall 0,22; 17 / 27 bị gọi scratch). Deposit một nửa (0,54). Scratch tốt (0,89).
3. **Dùng được một phần:** ở ngưỡng tin 0,97, máy gán lớp cho **55 % box với P 0,90** — gần như toàn là scratch → có thể **tự cho qua scratch tin cao**, phần còn lại người chọn lớp.
4. Vì sao (V3, chưa kiểm): deposit / abrasion ít (26 / 27, nhiều video chỉ 1–4 box) · embedding DINOv2 cả ô (vết + nền) — abrasion sáng / mài trông như xước sáng; EXP-029 cùng hiện tượng (đặc trưng tốt ở Hydro 0,69, kém ở LineVue).
5. **Hướng tiếp (đề xuất, README mới):** (a) cổng 2 bước: **scratch tin cao → cây gom; còn lại → người chọn lớp** (dùng ngay, đo công) · (b) thêm mẫu deposit / abrasion (Andy chấm thêm) rồi học lại · (c) đặc tính riêng abrasion (sáng nổi · phá vân · bóng mịn — REF-018 T2-S1) đo **trên vết**, không cả ô.


## 9. Cổng 2 bước (QĐ 304, Andy Tin #1535 "1 trước") — tính trên dự đoán bỏ-1-video có sẵn ([cong_2_buoc.py](cong_2_buoc.py))
| Bước | Box (/ 223) | Kết quả |
|---|---|---|
| 1 · máy cho qua **scratch tin ≥ 0,966** | **106 (47,5 %)** | đúng scratch **100 / 106 (P 0,94)** · lọt 5 abrasion + 1 deposit |
| 2 · **người chọn lớp** | 117 (52,5 %) | Andy: scratch 70 · deposit 25 · abrasion 22 — **mọi deposit / abrasion trừ 6 đều tới người** |
| Sau cây gom (106 box qua bước 1) | | **1 vết tự gán 27 (đều scratch)** · ngắn → người xem 61 (57 scratch + 4 abrasion) · nghi nhô → người xem 17 · vùng li ti 1 (abrasion — sai; bước này tạm người xem) |
→ **Máy làm trọn (lớp + gom) 27 / 223 = 12 % box, 27 / 27 đúng lớp**; người **khỏi chọn lớp** cho 106 box (48 %). 6 box lớp khác lọt bước 1: 4 + 1 vẫn tới người ở cây gom (ngắn / vùng), **1 lọt hẳn = 0 trong 27 tự gán**.


## 10. Hướng 2 — thêm mẫu deposit / abrasion (Andy chấm 50 box nháp RF, Tin #1544) — [hoc_lai.py](hoc_lai.py) · [figs/tam_dep_abr_ket_qua.csv](figs/tam_dep_abr_ket_qua.csv)
**Andy chấm:** deposit 18 · abrasion 14 · scratch 8 · crushed 3 · abrasion nhẹ không lỗi 3 · khác 4 (nền đất · khung đỡ · khe / lá cây · chấm đen dây cũ).
**Ứng viên máy đúng bao nhiêu:** nghi deposit → **deposit 13 / 20 (65 %)** (abrasion 4 · scratch 1 · khác 2) · nghi abrasion → **abrasion 9 / 20** (+ 2 abrasion không lỗi; deposit 3 · **crushed 3** · scratch 2) · không chắc → scratch 5 / 10.
**Học lại (thêm 40 mẫu: deposit 18 · abrasion 14 · scratch 8), bỏ-1-video, chỉ embedding:**
| Bộ | macro-F1 trước → sau | recall deposit | recall abrasion |
|---|---|---|---|
| C1 kNN | 0,49 → **0,59** | 0,31 → 0,48 | 0,11 → 0,24 |
| C2 logistic | 0,55 → **0,63** | 0,50 → 0,57 | **0,22 → 0,44** |
→ **thêm mẫu có tác dụng** (+0,07–0,10 macro-F1 với 40 mẫu; abrasion recall gấp đôi) nhưng **chưa tới 0,70**.
**Mô tả Andy (ghi lại cho định nghĩa lớp LineVue):**
- Deposit: *"overheat mảng lớn hướng xoắn dây — dạng này rất nhiều, chiếm đa số trong LineVue"* · *"bụi deposit giữa 2 dây, có xu hướng overheat như inspection_22"* · *"bụi bẩn đen cặn bám theo sợi — khá nhiều"*.
- Abrasion: *"bị mòn xoắn theo dây cạ tạo vết đen"* · *"sáng mặt dây giống ngấn crush nhẹ — nhiều dọc thân cáp, có thể gọi vùng đám kiểu khác scratch"* · *"sáng cạnh biên cáp"* · *"bóng mòn nhẹ"*.
- Crushed xuất hiện (3 ô: *"mài mòn hoặc dập crush, khả năng cao dập crush"*) — ngoài 3 lớp cổng.
- Ô 31: *"chấm trắng trên nền deposit … nếu tính chấm là abrasion, tính hết là deposit"* — ca trộn lớp.
**Đề xuất:** thêm 1–2 vòng chấm như vậy (máy chọn ứng viên → Andy chấm ~50) để kéo macro-F1 lên ≥ 0,70; cân nhắc **crushed** thành lớp thứ 4 của cổng (đã gặp 3 / 50).


## 11. Vòng 2 (Andy chấm xong Tin #1547) — [hoc_lai_vong2.py](hoc_lai_vong2.py) · [figs/tam_vong2_ket_qua.csv](figs/tam_vong2_ket_qua.csv)
**Andy chấm:** deposit 20 · abrasion 15 · scratch 8 · crushed 2 (ô 26 "đốm nhỏ nhiều" · ô 48 "ngấn") · không lỗi 2 · khác 2 (chụp dưới đất) · trùng 1.
**Ứng viên máy:** nghi deposit → **deposit 11 / 14** (bỏ 1 trùng; 79 %, vòng 1: 65 %) · nghi abrasion → **abrasion 11 / 20** (vòng 1: 9 / 20) · không chắc → deposit 6 · scratch 5 · abrasion 3.
**Học lại (bỏ-1-video, embedding DINOv2):**
| Tập học | n | macro-F1 kNN · logistic | recall scratch · deposit · abrasion (logistic) |
|---|---|---|---|
| gốc | 223 | 0,49 · 0,55 | 0,88 · 0,50 · 0,22 |
| + vòng 1 (40) | 263 | 0,59 · 0,63 | 0,87 · 0,57 · 0,44 |
| **+ vòng 2 (43)** | **306** | 0,62 · **0,68** | 0,85 · **0,69** · **0,52** |
→ mỗi vòng ~40 mẫu: **+0,05–0,08**; logistic **0,68 — sát mức có cờ 0,70**; abrasion 0,22 → 0,52, deposit 0,50 → 0,69.
**Ghi nhận Andy (ca trùng lớp):** *"abrasion trên khu vực deposit nhóm A"* (ô 10) · *"scratch trên khu vực deposit nhóm A"* (ô 19 · 27) · *"chấm trắng trên nền deposit … nếu tính chấm là abrasion, tính hết là deposit"* (ô 11 · 37 · 49) · *"bụi đen giữa dây không phải lỗi"* (ô 5) · *"d do vết dán keo cũ"* (ô 25). Sổ mẫu crushed: 5 ([figs/mau_crushed_linevue.csv](figs/mau_crushed_linevue.csv)).
**Đề xuất:** vòng 3 (~50) để vượt 0,70 → dùng cổng 3 lớp **có cờ** (tin thấp → người).

## 12. Vòng 3 (ALN-312, Andy Tin #1550) — [tam_cham_vong3.py](tam_cham_vong3.py) · [figs/tam_cham_vong3.png](figs/tam_cham_vong3.png) · [figs/tam_cham_vong3_ANDY.xlsx](figs/tam_cham_vong3_ANDY.xlsx)
**Sinh tấm:** logistic học 306 box (scratch 186 · deposit 64 · abrasion 56) → chấm 365 box nháp RF hợp lệ (2048 ứng viên, trừ ảnh tập học / vòng 1 / vòng 2 / E3 / Q4) → tấm mù 50: nghi abrasion 20 · nghi deposit 15 · không chắc 15 · 19 video. ~7 ô box nằm ngoài cáp (nền / khung) — chấm K.
**Andy chấm xong (Tin #1551)** — [hoc_lai_vong3.py](hoc_lai_vong3.py) · [figs/tam_vong3_ket_qua.csv](figs/tam_vong3_ket_qua.csv): deposit 21 · scratch 11 · abrasion 7 · crushed 2 (ô 4 · 17 "ngấn") · khác 9 (nền đất 8 · ô 43 "vết phồng gồ ghề").
**Ứng viên máy:** nghi deposit → **deposit 10 / 15** (5 còn lại là nền đất) · nghi abrasion → **abrasion 5 / 20** (scratch 7 · deposit 5 — vòng 2: 11 / 20) · không chắc → deposit 6 · scratch 4 · abrasion 2.
| Tập học | n | macro-F1 kNN · logistic | recall scratch · deposit · abrasion (logistic) |
|---|---|---|---|
| + vòng 2 | 306 | 0,62 · **0,68** | 0,85 · 0,69 · 0,52 |
| **+ vòng 3 (39)** | **345** | 0,58 · **0,68** (0,677) | 0,83 · 0,69 · 0,52 |
**Kết luận vòng 3 — KHÔNG ĐẠT 0,70; đã bão hoà:** thêm 39 mẫu không tăng (0,681 → 0,677). Nghẽn = **abrasion** (recall 0,52; máy tìm abrasion chỉ trúng 5 / 20): embedding DINOv2 không tách được "sáng mòn bề mặt / mòn dọc 2 mép cáp" khỏi scratch / deposit. Thêm vòng chấm cùng cách **không còn hiệu quả**.
**QĐ 306 (Andy Tin #1552 "đồng ý"):** dừng vòng chấm · cổng lớp 0,68 dùng dạng 2 bước có cờ (QĐ 304): tin cao → máy gán · abrasion + tin thấp → người.
**Mô tả Andy mới:** abrasion = *"sáng mòn bề mặt — khá đặc trưng mòn dọc hai mép cáp"* · deposit = *"overheat mảng lớn hướng xoắn dây — chiếm đa số LineVue"* · *"deposit giữa hai sợi cáp"* · *"deposit nhưng sợi sủi có lỗ — quá nhiệt tạo bọt"* (ô 31 · 41) · ô 9 *"deposit cháy đỏ, có thể do rubber cháy"* · ô 10 *"vùng li ti gom được 1"*.

## 13. Bảng nhầm lẫn cổng lớp 345 box (Andy Tin #1567) — [bang_nham_vong3.py](bang_nham_vong3.py) · `runs/ALN-EXP-118/bang_nham_vong3.json`
Logistic, bỏ-1-video. **Accuracy 0,739 · macro-F1 0,677.**
| Lớp (Andy) | n | P | R | F1 | máy gọi scratch · deposit · abrasion |
|---|---|---|---|---|---|
| scratch | 197 | 0,86 | 0,83 | 0,85 | 163 · 12 · 22 |
| deposit | 85 | 0,70 | 0,69 | 0,70 | 9 · 59 · 17 |
| abrasion | 63 | 0,46 | 0,52 | 0,49 | 17 · 13 · 33 |
Box ngắn (cạnh dài box < 1,5 sợi): n 20 (scratch 2 · deposit 9 · abrasion 9) — accuracy 0,75 · macro-F1 0,72; n quá nhỏ để kết luận.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.6 | 2026-11-14 | §13 bảng nhầm lẫn 345 box: accuracy 0,739 · F1 scratch 0,85 · deposit 0,70 · abrasion 0,49 |
| v1.5 | 2026-11-14 | §12 vòng 3 (ALN-312): 345 box, macro-F1 0,677 — không đạt 0,70, bão hoà; nghẽn abrasion 0,52 |
| v1.4 | 2026-11-14 | §11 vòng 2: macro-F1 0,68 (abrasion 0,52 · deposit 0,69); ứng viên deposit 79 % |
| v1.3 | 2026-11-14 | §10 hướng 2: Andy chấm 50 → ứng viên deposit đúng 65 %; học lại macro-F1 0,55 → 0,63, abrasion recall 0,22 → 0,44 |
| v1.2 | 2026-11-14 | §9 cổng 2 bước (QĐ 304): qua 106 / 223 P 0,94; tự gán trọn 27 (12 %) đúng 27 / 27 |
| v1.1 DONE | 2026-11-14 | chạy · §7 / §8 KHÔNG ĐẠT (macro-F1 0,57; abrasion recall 0,22; phủ 55 % ở P 0,90) |
| v1.0 APPROVED | 2026-11-14 | **QĐ 303** Andy Tin #1534 "ok" |
| v0.1 DRAFT | 2026-11-14 | Andy Tin #1533 "ok" (sau Tin #1532 hỏi thuật toán cổng lớp) |
