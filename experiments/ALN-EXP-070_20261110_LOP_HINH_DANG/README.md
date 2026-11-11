# ALN-EXP-070 — Đợt 3 lớp HÌNH DẠNG: bent · crushed · spaced · broken — đặc trưng hình học đường khe / sợi
ID: ALN-EXP-070 | Version: v0.2 | Status: APPROVED (QĐ 228 — Andy "duyệt", phiên 34) | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 218 / 222 / 225 · [EXP-067 §0](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) · EXP-044 (bề rộng sợi) · tiêu chuẩn T2-02 / T2-05 / T2-06 / T2-07 | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-070/`
Loại: **đo + thống kê offline (code đo hình học mới)** — không đổi vận hành | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **phương án A: KHÔNG** (khe từ cường độ, `V2.tim_khe`) · **phương án B (tuỳ chọn): CÓ** — SAM 3 tách từng sợi trong box, chạy song song được · 0 USD (QĐ 201)
Backlog: **ALN-241** · Phụ thuộc: không (code mới) — chạy song song với EXP-069 được

## 1. Mục tiêu
Lời Andy (QĐ 225): *"tương tự cho tất cả các defect"* · *"bộ đặc trưng khác biệt mà kể cả chuyên gia hydro cũng lần misunderstood là space strand và bent strand"*.
**Vì sao riêng:** 4 lớp này là sợi **biến dạng** (cong, dập, hở, đứt) — thường không có vết tối / sáng rõ → đo pixel bề mặt (EXP-067 / 069) gần như không thấy. Cần đặc trưng **hình học** của đường khe giữa sợi và bề rộng sợi.
**Câu hỏi:** mỗi lớp khác sợi lành và khác nhau bằng đặc trưng hình học nào, ở mức nào.

### 1.1 Kết quả cũ về cặp khó — dùng lại (QĐ 227, Andy phiên 34: "còn nhớ các cặp khó … spaced với bent, crushed và abrasion")
| Cặp | Đã có | Nguồn | EXP-070 / 071 dùng thế nào |
|---|---|---|---|
| bent ↔ spaced | luật H-01 "sợi cong tại khe → bent; khe song song → spaced" — AUTOLINE_OPERATIONAL, bài kiểm T01 16 / 18 | [REF-015](../../docs/records/references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) | G1 / G2 (khe lệch / cong) vs G3 / G5 (khe rộng đều) = đo bằng số đúng luật H-01 → kiểm luật bằng số |
| spaced ↔ broken · spaced ↔ welded | H-04 (T01 17 / 20) · H-03 v2 (T03 24 / 27) | REF-015 | G7 (khe đứt) cho broken |
| crushed ↔ abrasion | bề mặt 2D **không tách** (AUC TB 0,61, không đặc tính ≥ 0,70) → cần hình dạng sợi | tiêu chuẩn T2-S12 · REF-018 | G6 (khoảng khe tại vết) · G7b (phình bề rộng) = hình dạng sợi; abrasion chỉ LineVue (47), crushed LineVue 1 → so khác bộ, chỉ mô tả |
| crushed ↔ long scratch | dáng **box** tách mạnh (dài / rộng AUC 0,15 Hydro = 0,85 đảo chiều) nhưng là cỡ box (QĐ 222: chỉ tham khảo) | REF-018 `tach_crushed_scratch.json` | so lại bằng hình dạng vết pixel ở EXP-069 |
| crushed ↔ broken | UNRESOLVED | REF-015 · REF-018 N3 | G6 / G7 / G7b — cặp phụ trong 6 cặp lớp ↔ lớp |
| đồng hướng vân (coh) | tách crushed LV 0,72 · HY 0,84 (bề mặt) | REF-018 | đối chiếu với G2 / G1 |

### 1.2 Định nghĩa GỐC Hydro-Québec (CableInspect-AD, arXiv 2409.20353, Phụ lục C, Bảng S1 — hướng dẫn gán lớp + mức; Claude trích phiên 34)
| Lớp | Mức → định nghĩa (nguyên văn, dịch) |
|---|---|
| **broken strand** | Partial "sợi bị biến đổi nhưng **còn nối**" · Complete "sợi **bị cắt hẳn** nhưng còn tại chỗ" · Extracted "sợi bị cắt, **một phần nằm ngoài cáp**" |
| **bent strand** | Light "**biến dạng (lệch) nhỏ hơn bề rộng 1 sợi**" · Important "biến dạng lớn hơn bề rộng 1 sợi" |
| **crushed** | Light "**phần bị dập** nhỏ hơn bề rộng 1 sợi" · Important "lớn hơn bề rộng 1 sợi" |
| **spaced strand** | Light "hở nhẹ, **không thấy lớp sợi bên dưới**" · Important "**thấy lớp sợi bên dưới**" |
| welded strand | Superficial "từng sợi còn nhận ra" · Partial "các sợi **dính vào nhau**" · Deep "một sợi bị **tách rời hẳn** do chảy" |
| long scratch | Light "rộng vết < 1/3 bề rộng sợi" · Important "> 1/3" |
| deposit | Light "nhỏ hơn bề rộng 1 sợi" · Important "lớn hơn" |
→ Hydro tách theo **trạng thái sợi**: **broken = có CẮT** (kể cả "biến đổi còn nối" ở mức partial) · **bent = sợi còn liền nhưng LỆCH** khỏi vị trí · **crushed = bị DẬP** (bẹt) · **spaced = khe mở** giữa các sợi. Mức bent / crushed / deposit = so **1 bề rộng sợi**; scratch = 1/3 sợi — đo trực tiếp được bằng pixel (đơn vị sợi). Nguồn: [arXiv HTML](https://arxiv.org/html/2409.20353v1).

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu** (EXP-067 §0): Hydro **bent 163 / 15 vết · crushed 399 / 29 · spaced 1.309 / 81 · broken 580 / 31** (box / vết); ≤ 3 khung / anomaly_id, seed 20261110 · LineVue gần như không có mẫu (crushed 1, spaced Andy1011 2 ảnh không box) → **thẻ dựng từ Hydro**, LineVue chỉ mô tả ca có. Gold Hydro chưa chia (ALN-025) → **chỉ mô tả + AUC, không chốt ngưỡng**. Ảnh Hydro xoay cáp dọc + mask màu như EXP-067.

**Cách làm (phương án A — từ cường độ):**
1. Dò khe theo từng hàng (`nen_theo_soi_v2.tim_khe`) trong vùng box nới 1 sợi + đoạn **sợi lành** cùng khung ngoài mọi box (đối chứng).
2. Nối điểm khe giữa các hàng thành **đường khe**; khớp đường thẳng theo hướng xoắn chuẩn của khung (trung vị góc khe ngoài box).
3. Đặc trưng mỗi box (đơn vị sợi / độ):
| Mã | Đặc trưng | Kỳ vọng |
|---|---|---|
| G1 | góc lệch khe so hướng xoắn chuẩn (độ, max trong box) | bent ↑ |
| G2 | độ cong khe = lệch tối đa khỏi đường thẳng / dài khe (sợi) | bent ↑ |
| G3 | khoảng cách khe kề nhau / bề rộng sợi chuẩn (lần) | spaced ↑ (khe rộng) · crushed ↑ cục bộ |
| G4 | độ tối đáy khe (tỉ lệ tương phản đáy khe so khe lành) | spaced ↑ (lộ lõi tối) |
| G5 | độ đều của khe rộng dọc đoạn (CV khoảng cách khe) | spaced: rộng ĐỀU · crushed: rộng CỤC BỘ |
| G6 | bề rộng sợi tại vết / sợi lành (lần) | crushed ↑ (dập bẹp) |
| G7 | tỉ lệ khe bị đứt (hàng mất khe) + pixel sợi lòi ra ngoài mask dải (sợi² ) | broken ↑ |
| G8 | số khe trên 1 sợi chiều dài so đối chứng | broken / crushed thay đổi |
4. AUC **mỗi lớp ↔ sợi lành** và **lớp ↔ lớp** (6 cặp; trọng tâm spaced ↔ bent → EXP-071 dùng lại), bootstrap theo vết 2.000 lần.
**Phương án B (tuỳ chọn, GPU):** SAM 3 với điểm nhắc trên từng sợi trong box → mask từng sợi → G1 / G2 / G6 / G7 đo trên mask sợi thay đường khe. Chỉ chạy nếu A cho G-đặc trưng yếu (AUC < 0,70 cả 4 lớp ↔ lành).

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **ĐẶC TRƯNG LỚP** | AUC lớp ↔ sợi lành ≥ 0,70, cận dưới KTC 95 % > 0,60 |
| **TÁCH CẶP** | AUC lớp ↔ lớp ≥ 0,75, cận dưới > 0,65 |
| **CHƯA TÁCH** | không đặc trưng nào đạt → ghi ca nhầm (tấm kiểm) + đề xuất phương án B |
| **KHÔNG ĐO ĐƯỢC** | > 30 % box của lớp không dò được khe → ghi giới hạn |
Đầu ra: thẻ 4 lớp (G1–G8 min / p10 / trung vị / p90 / max) vào tiêu chuẩn + tấm kiểm 20 box / lớp (đường khe vẽ chồng).

**Giới hạn biết trước:** Hydro 33 px / sợi TẠM → khe hẹp vài px · ảnh Hydro là phòng thí nghiệm nền xanh, LineVue ngoài trời → chuyển sang LineVue chưa kiểm · box spaced / bent của chuyên gia có thể chồng nhau (chuyên gia cũng nhầm — Andy) → AUC trần thấp · broken sợi lòi có thể bị mask cắt mất.

## 3. Cách chạy
`python experiments/ALN-EXP-070_20261110_LOP_HINH_DANG/hinh_hoc_khe.py --lop "bent strand" | crushed | "spaced strand" | "broken strand"` → `runs/ALN-EXP-070/` · `figs/`. Phương án B: `sam3_soi.py` (GPU máy). **Code viết SAU khi Andy duyệt.**

## 4. Kết quả (phiên 34, 10/11)
Code agent viết, Claude chính QC (thêm **G1_p90** làm số phụ vì G1 = max nhiễu ở sợi lành; test `tests/test_exp070_hinh_hoc.py` 3 xanh). Chạy `hinh_hoc_khe.py --tat_ca --tien_trinh 4`: 461 việc / 427 khung, **0 lỗi, 0 % box không dò được khe**. Số: `runs/ALN-EXP-070/ket_qua.json`.
**EDA (QĐ 227):** bent 15 vết / 44 khung · crushed 29 / 87 · spaced 81 / 237 · broken 31 / 93; 201 khung có box nhiều lớp. Vết có số đo: bent 12 · crushed 25 · spaced 64 · broken 31.

**AUC lớp ↔ sợi lành (cùng khung, 3 cửa sổ / box)** — [auc.png](figs/auc.png):
| Lớp | Đặc trưng mạnh (AUC [cận dưới]) | Kết luận |
|---|---|---|
| **spaced** | G3 khe rộng **0,96 [0,93]** · G6 khe trung vị **0,94 [0,90]** · G7 0,77 · G4 đáy tối 0,74 | ĐẶC TRƯNG LỚP — đúng định nghĩa "khe giữa sợi mở rộng" |
| **bent** | G3 **1,00** · G5 khe không đều **1,00** · G7 0,92 · G1_p90 lệch góc **0,90 [0,75]** · G1 max chỉ 0,76 | ĐẶC TRƯNG LỚP — ⚠️ 12 vết, AUC 1,00 đáng ngờ (xem giới hạn) |
| **broken** | G5 **0,94 [0,89]** · G1_p90 **0,91 [0,83]** · G1 0,84 · G2 cong 0,82 · G7 khe đứt 0,81 | ĐẶC TRƯNG LỚP |
| **crushed** | G3 0,79 [0,67] · G5 0,72 [0,60] | ĐẶC TRƯNG LỚP (yếu nhất) |

**Cặp lớp ↔ lớp** (tiêu chí AUC ≥ 0,75, cận dưới > 0,65):
| Cặp | Kết luận | Đặc trưng tách |
|---|---|---|
| **bent ↔ spaced** | **TÁCH CẶP** | G5 khe không đều 0,86 (bent > spaced) · G4 đáy khe tối 0,17 (= 0,83: spaced tối hơn — lộ lõi) |
| bent ↔ crushed | TÁCH CẶP | G5 0,88 · G1 0,86 · G3 0,84 · G8 0,13 (= 0,87) |
| crushed ↔ spaced | TÁCH CẶP | G6 0,19 (= 0,81) · G4 0,18 (= 0,82) · G8 0,78 |
| crushed ↔ broken | TÁCH CẶP | G1_p90 0,14 (= 0,86) · G5 0,18 · G8 0,79 |
| spaced ↔ broken | TÁCH CẶP | G6 0,85 · G4 0,84 · G1_p90 0,19 (= 0,81) |
| **bent ↔ broken** | **CHƯA TÁCH** | không đặc trưng đạt — cả hai đều lệch góc + khe không đều |

**Tấm kiểm (Claude nhìn, V3):** [bent](figs/tam_kiem_bent_strand.png) · [crushed](figs/tam_kiem_crushed.png) · [spaced](figs/tam_kiem_spaced_strand.png) · [broken](figs/tam_kiem_broken_strand.png) — điểm khe máy dò bám đúng đường khe ở đa số ô; ô bề mặt nhám / sơn (C2:059_01) dò khe kém.

![AUC](figs/auc.png)
![bent](figs/tam_kiem_bent_strand.png)

**Sửa sau QC (phiên 34, cùng lượt):** bản đầu gộp theo anomaly_id → trộn lớp khi một vết mang cả spaced + bent (37 / 193 anomaly_id Hydro nhiều lớp; phát hiện ở EXP-071) → khoá (vết, lớp), tổng hợp lại từ cache (không đo lại; bản cũ `ket_qua_gop_theo_vet_cu.json`). Số mới: vết bent **15** · crushed **29** · spaced **81** · broken **31**; bent ↔ lành G3 **0,99** · G5 **0,97** · G1_p90 0,90 (hết mức 1,00) · spaced G3 0,95 · G6 0,91 · broken G5 0,96 · G1_p90 0,95 · crushed G3 0,82. Cặp: kết luận KHÔNG đổi (5 / 6 tách; bent ↔ spaced G5 0,82 · G4 0,16 = 0,84; bent ↔ broken chưa tách).

### 4b. bent ↔ broken — đặc trưng thêm G9–G11 (phiên 34, V0 — fork viết + chạy, chờ Claude chính QC)
Code [bent_broken.py](bent_broken.py) (dùng lại cache `runs/ALN-EXP-070/khung/`, khoá (vết, lớp); dò lại khe cả khung để có đầu mút + đối chứng) · test [tests/test_exp070_bent_broken.py](../../tests/test_exp070_bent_broken.py) 3 xanh. 133 việc · bent **15** vết · broken **31** vết · 0 lỗi. Số: `runs/ALN-EXP-070/bent_broken.json`.
Đặc trưng mới: **G9** đầu mút đường khe trong vùng / sợi dài · **G9b** khe hội tụ · **G10** lòi mép mask (sợi) · **G11** RMS dư khớp bậc 2 đường khe (gãy khúc) · **G11b** bước nhảy lớn nhất.

| Đặc trưng | AUC bent ↔ broken [KTC 95 %] | Chiều | Tách? |
|---|---|---|---|
| G4 đáy khe tối | 0,74 [0,58–0,87] | bent > broken | không (sát) |
| G1_p90 lệch góc | 0,28 (= 0,72) [0,13–0,45] | broken > bent | không |
| G3 / G6 | 0,69 / 0,66 | bent > broken | không |
| **G9 đầu khe** | 0,34 (= 0,66) [0,19–0,51] | broken > bent | không |
| G10 lòi mép | 0,61 | bent > broken | không |
| G11 / G11b gãy khúc | 0,54 / 0,51 | — | không |
| G9b hội tụ | 0,50 (hằng — **suy biến**, không dùng) | — | — |
→ **CHƯA TÁCH** (không đặc trưng nào đạt AUC ≥ 0,75 và cận dưới > 0,65).

**So sợi lành (cùng khung):** G9 đầu khe broken **0,94** · bent 0,77; G11 gãy khúc broken **0,85** · bent 0,79; G11b broken 0,78. → G9 / G11 là **đặc trưng LỚP tốt cho broken (và bent)** so nền, nhưng cả hai lớp đều cao nên không tách nhau.
**Tấm kiểm (fork nhìn, V3):** [bent_broken.png](figs/bent_broken.png) — đầu mút (vòng vàng) tụ quanh chỗ đứt ở broken (C1:001_03, C3:090_00, C1:016_00) đúng ý; nhưng ở bent nhiều đầu mút giả do dò khe đứt đoạn trên sợi bóng / cáp sợi nhỏ (C1:036_00) → G9 nhiễu.

![bent ↔ broken](figs/bent_broken.png)

**Kết luận §4b:** bent ↔ broken vẫn CHƯA TÁCH bằng hình học 2D từ đường khe. Hai lớp chung dấu hiệu (lệch góc, khe đứt, gãy khúc so nền). Hướng tiếp (đề xuất, chưa làm): đo đầu mút trên mask TỪNG SỢI (SAM 3, phương án B) thay vì đường khe; dùng nhiều khung liên tiếp cùng anomaly_id (sợi đứt có 2 đầu tách rời ổn định, sợi cong thì liền).

### 4c. bent ↔ broken — đổi thuật toán: đo HÌNH DẠNG KHE HỞ TỐI (Andy phiên 34: "xem lại thuật toán, vẫn chưa ổn")
**Vì sao §4b sai:** G9 đếm đầu mút đường khe, nhưng dò khe đứt đoạn trên sợi bóng / nhỏ → đầu mút giả rải khắp các khe BÌNH THƯỜNG (vòng vàng trên tấm Andy xem) — không chỉ chỗ sợi đứt. Lỗi thật là một **khe hở tối rộng**: bent = khe NÊM chạy DỌC sợi; broken = chỗ hở CẮT NGANG / xiên sợi.
**Cách mới** ([khe_ho_toi.py](khe_ho_toi.py)): pixel tối hơn nền cục bộ ≥ 15 % → mở hình thái 0,15 sợi (xoá khe mảnh) → thành phần lớn nhất trong box = khe hở → góc lệch so hướng sợi (H1) · thon (H2) · số làn cắt (H3) · bề rộng (H4) · dài / rộng (H5) · đầu sáng (H6) · diện tích.
| Đặc trưng (13 bent ↔ 20 broken vết) | AUC [KTC 95 %] | Trung vị bent / broken |
|---|---|---|
| **H1 góc lệch so hướng sợi** | 0,05 (= **0,95**) [0,85–1,00] | **3,2° / 13,7°** (broken cắt xiên / ngang) |
| diện tích khe hở | **0,92** [0,82–0,99] | 2,31 / 0,24 sợi² |
| **H5 dài / rộng** | **0,90** [0,78–0,98] | 6,6 / 1,6 (bent dài mảnh) |
| H4 bề rộng | 0,87 [0,73–0,97] | 0,70 / 0,39 sợi |
| H3 làn cắt · H2 thon · H6 đầu sáng | 0,74 · 0,65 · 0,37 | — |
→ **TÁCH CẶP** (≥ 0,75, cận dưới > 0,65) — trên 33 / 46 vết có khe hở.
Hình: [khe_ho_toi.png](figs/khe_ho_toi.png) — tím = khe hở máy tìm: bent là vệt dài dọc sợi; broken là đốm ngắn cắt ngang (lệch 75–90°).
**Giới hạn:** ⚠️ **63 / 136 box (46 %) không thấy khe hở** → broken dạng sợi bung SÁNG (C2:043, C2:058) chưa đo được (cần nhánh khe hở / đầu sợi sáng) · ngưỡng 0,15 / 0,15 chọn sau khi thử 2 mức trên cùng mẫu (0,25 / 0,20 chỉ phủ 14 vết) → **lạc quan**, kiểm lại sau chia gold · mẫu nhỏ (13 / 20).

![khe hở tối](figs/khe_ho_toi.png)

**Sửa tiếp (Andy: "khoảng hở vẫn còn trên hình … chủ đích hay code chưa tốt?") — code chưa tốt, 3 lỗi:** (1) mở hình thái xoá luôn ĐUÔI HẸP của khe nêm · (2) chỉ trong box → cắt phần chạy ra ngoài · (3) chỉ 1 mảnh. **v2:** hạt giống (phần dày) rồi LAN theo pixel tối liền mạch trong box nới 1 sợi → bent phủ đủ đuôi + phần ngoài box, nhưng broken lan sang khe thường bên cạnh (hình chữ H) → **v3 (bản hiện tại của hình trên):** chỉ lan trong DẢI quanh trục hạt giống (nửa bề ngang hạt + 0,3 sợi).
| Bản | H1 góc lệch AUC [KTC] | dài / rộng | diện tích | Nhận xét (Claude nhìn, V3) |
|---|---|---|---|---|
| v1 (cắt đuôi) | 0,95 [0,85–1,00] | 0,90 | 0,92 | đuôi nêm + phần ngoài box bị cắt → số "đẹp" một phần do cắt |
| v2 (lan tự do) | 0,74 | 0,76 | 0,82 | broken lan sang khe thường — sai |
| **v3 (lan theo trục)** | **0,83 [0,69–0,96]** | 0,76 | 0,84 | bent phủ đủ; broken C3:090 / C1:001 đúng chỗ cắt ngang; C1:016 / C3:108_01 còn lan dọc khe (hạt giống nhỏ nằm trên khe) |
→ v3 vẫn **TÁCH CẶP** theo tiêu chí (≥ 0,75, cận dưới > 0,65) nhưng sát; còn 46 % box không thấy khe hở (broken sợi bung sáng).

### 4d. bent ↔ broken v4 — khe hở kiểu lan viền như deposit + nhánh SÁNG + tách ngang (phiên 35, Andy: "LÀM CHO XONG BENT")
**Code:** [khe_ho_toi_v4.py](khe_ho_toi_v4.py) — dữ liệu ra `runs/ALN-EXP-070/khe_ho_toi_v4.json`. Tham số Claude đặt trước khi chạy, không dò trên mẫu. CPU, 0 USD.
- **Khe hở (tím):** lõi = tối ≥ 30 % + mở 0,15 sợi; giữ **mọi** lõi ≥ 0,05 sợi², **trừ** lõi chỉ rộng như khe thường (< 1,5 × bề rộng khe thường đo ở vành ngoài box của chính khung). Lõi lan sang viền tối ≥ 15 % liền kề, theo dải trục lõi, **cắt đúng box** (như khối v3, QĐ 231).
- **Nhánh SÁNG (vàng)**, dành cho đầu sợi đứt: đốm sáng ≥ 25 % lớn nhất trong box → H7 góc lệch so hướng sợi · H8 diện tích.
- **H9 tách ngang** (ALN-242, Hydro Bảng S1 "lệch < / > 1 sợi"): bề rộng khe hở max − bề rộng khe thường (đơn vị: sợi).
- Lượt 1 có giới hạn lan 0,5 sợi quanh lõi → cắt mất đuôi nêm của bent (C1:032, C3:108_00), nên đã bỏ (dải trục vẫn chặn ngang). Số dưới đây là lượt 2.

| Đặc trưng (vết bent / broken có đo được) | AUC theo hướng tách [KTC 95 %] | Trung vị bent / broken |
|---|---|---|
| **H1 góc lệch khe hở so hướng sợi** (13 / 9) | **0,92 [0,76–1,00]** (v3: 0,83 [0,69–0,96]) | 3,1° / 13,4° |
| diện tích khe hở (13 / 9) | 0,76 [0,52–0,94] | 3,48 / 1,04 sợi² |
| H5 dài / rộng (13 / 9) | 0,70 [0,39–0,96] | 12,4 / 3,7 |
| H7 góc lệch đốm sáng (14 / 25) | 0,65 [0,45–0,85] | 2,8° / 6,9° |
| H8 diện tích đốm sáng (14 / 25) | 0,63 [0,43–0,81] | 0,45 / 0,20 sợi² |
| H9 tách ngang (13 / 9) | 0,51 [0,25–0,78] | 0,57 / 0,55 sợi · ≥ 1 sợi: bent 0 / 13 · broken 1 / 9 |

- **Độ phủ:** 136 box. Có khe hở: 51 (v3: 73). Có đốm sáng: 92. Có ít nhất một trong hai: **98 / 136 = 72 %** (v3: 54 %).
- **bent:** 13 / 15 vết có khe hở dọc sợi (lệch ~3°). Phần tô **nằm trong box**, phủ thân nêm (hình hàng 2). Đây là dấu hiệu bent ổn định.
- **broken:** chỉ 9 / 31 vết có khe hở tối, đa số broken là sợi bung **sáng**. Nhánh sáng đã bắt được các ca này (C2:043, C2:058, C1:001_03) nhưng **không tách** được với bent (0,65), vì cạnh khe bent cũng có vệt sáng dọc sợi.
- **H9 không dùng được:** bent có 0 / 13 vết tách ≥ 1 sợi, không tách được với broken. "Lệch 1 sợi" của Hydro là độ **lệch của chính sợi** chứ không phải bề rộng khe → cần mask từng sợi để đo (SAM 3 / nhiều khung).
- **Sai sót phát hiện khi vẽ:** hình §4c được vẽ với cỡ sợi **cố định 33 px**, không phải cỡ sợi thật của khung. Vì vậy hình cũ ≠ số đo trong json; 2 ca "lan dọc khe thường" (C1:016, C3:108_01) chỉ có trên hình. Vẽ lại với cỡ sợi thật thì v3 không thấy khe ở 2 ca này (hàng 3), và v4 cũng vậy, không tô sai.
- **Còn hở:** C3:090 broken vẫn lan sang khe thường cạnh chỗ cắt (hình chữ H) · C1:016, C3:108_01 không tô gì (vết mờ) · mẫu nhỏ (13 / 9), chỉ Hydro, chưa chia gold → **không chốt ngưỡng**.

![v3 ↔ v4](figs/khe_ho_toi_v4.png)

**22 vết broken không có khe hở tối** ([tam_broken_khong_khe.py](tam_broken_khong_khe.py)). Claude nhìn (V3, chưa Andy xác nhận). Câu "sợi bung sáng" ở trên **quá rộng**, thực tế có 4 nhóm:
- **A. Sợi lòi ra MÉP cáp, in trên nền xanh** (ô 2, 4, 6, 7, 8, 9, 11, 14, 16, 17 — khoảng 10 vết). Nằm ở biên dạng cáp nên phép đo khe trong mask không thấy → cần đo **biên dạng mép** (sợi nhô khỏi đường viền cáp). G10 "lòi mép" ở §4b đo theo cách khác, phải kiểm lại.
- **B. Đầu sợi đứt sáng nằm cắt ngang trên mặt cáp** (ô 3, 5, 10, 12, 13, 15 — khoảng 6). Đốm vàng bắt được một phần; ô 10 và 15 là mảnh trắng mảnh nên chưa bắt được.
- **C. Lỗ tối nhỏ** (ô 1, 18, 19, 21 — khoảng 4). Nhỏ hơn mức tối thiểu 0,05 sợi² hoặc không đủ tối 30 %.
- **D. Mờ, Claude không thấy rõ lỗi** (ô 20, 22).

![22 vết broken không khe](figs/broken_khong_khe_22.png)

Phiếu không bắt buộc: [broken_khong_khe_22_ANDY.xlsx](figs/broken_khong_khe_22_ANDY.xlsx). Andy chỉ điền những ô Claude xếp sai nhóm; để trống nghĩa là đồng ý.

## 5. Kết luận — **ĐẠT: 4 lớp hình dạng có đặc trưng hình học; 5 / 6 cặp tách** (V0, chỉ Hydro, không chốt ngưỡng)
1. **spaced ↔ bent (cặp chuyên gia hay nhầm, QĐ 225):** tách bằng **độ ĐỀU của khe (G5)** + **đáy khe tối (G4)** — đúng luật H-01 (REF-015, bài kiểm mắt 16 / 18) nay đo được bằng số. EXP-071 làm sâu (ca chồng lấn).
2. **crushed ↔ abrasion:** crushed có đặc trưng hình dạng (G3 / G5) nhưng yếu (0,72–0,79); abrasion chỉ LineVue, crushed chỉ Hydro → so khác bộ ở EXP-069.
3. **bent ↔ broken TÁCH khi có khe hở tối** (§4d v4: góc lệch khe hở H1 **0,92 [0,76–1,00]** — bent khe dọc sợi ~3°, broken cắt xiên ~13°). Đặc trưng §4b (G9–G11) không tách. **Chưa đủ cho broken sợi bung SÁNG** (22 / 31 vết broken không có khe tối; nhánh sáng H7 chỉ 0,65) và độ lệch "1 sợi" theo Hydro chưa đo được (H9 0,51) → cần mask từng sợi.
4. **Giới hạn:** bent chỉ 12 vết, AUC 1,00 (G3 / G5) có thể do mẫu nhỏ + box bent nằm ở đoạn cáp nhiều lỗi khác (201 khung nhiều lớp) → cần kiểm trên khung chỉ có bent · LineVue không có mẫu → thẻ "chỉ Hydro" · sợi 33 px TẠM · gold chưa chia → không chốt ngưỡng.

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — QĐ 225, danh mục EXP-067 §0 |
| v0.2 | 2026-11-10 | Phiên 35 — §4d bent ↔ broken v4 (khe hở lan viền cắt đúng box + nhánh sáng + H9) · sửa §5 mục 3 cho khớp §4c / §4d · ghi sai sót hình §4c (sợi 33 px cố định) |
