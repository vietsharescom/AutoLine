# ALN-EXP-137 — Bộ gọi lớp MÁY (DINOv2 + 17 chỉ tiêu đo) cho đủ 8 lớp: thêm 7 lớp Hydro, so với GPT M1 cùng vết
ID: ALN-EXP-137 | Version: v1.2 | Status: DONE v1.2 ([QĐ 348](../../docs/records/source/20261115_andy_aln_qd348_duyet_exp137_v12.md)) — cáp lạ CHUYỂN MỘT PHẦN (C3 0,607) · khe BENT MỘT PHẦN · luật ô 17 chưa được chọn (đạt LineVue, không Hydro) · v1.1 DONE — ĐẠT (EXPLORATORY): C3 macro-F1 0,744 vs GPT M1 0,567 · README v1.0 [QĐ 347](../../docs/records/source/20261115_andy_aln_qd347_duyet_exp137_bo_goi_lop_may.md) (Andy Tin #1842 "ok") | Date: 2026-11-15
Truy vết: SRS-KT-005 · QĐ 89 (Hydro dùng được, gộp ghi nguồn) · QĐ 201 (máy Andy, không cloud) · QĐ 320 / 324 (bộ gọi lớp DINOv2 = logistic trên DINOv2 đóng băng + đặc tính; Hydro GT = mẫu tham chiếu, **không** là Gold AutoLine) · TASK v0.2 T32 (nhánh máy) | Bước pipeline: 9 · lưu đồ v1.6 **ô 17** (bộ gọi lớp trong Decision Policy) · ô 41 / 47
Yêu cầu: Andy Tin #1839 → #1841 "ok" (hướng 1: bộ gọi lớp máy, 0 USD, trước GPT) · nối việc chờ từ phiên 52 "học lại bộ gọi lớp DINOv2 + 17 chỉ tiêu"
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (Hydro ALN-DS-002 · sheet 9 `exp118_cong_lop`) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT05 / DT06 công thức đo · DT03 lớp)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-137/` | Train: logistic trên đặc trưng đóng băng (không train detector) | Chi phí: **0 USD** · GPU RTX 2060 / CPU máy Andy

---

## 0. Vì sao
Bảng GPT cũ 8 lớp ([EXP-136 §3b](../ALN-EXP-136_20261115_GPT_GOI_TEN_8_LOP_HY_LV/README.md)): GPT yếu ở **BENT 13 % · CRUSHED 34 % · DEPOSIT LineVue 0–20 %** với mọi kiểu prompt. Trong khi đó số đo pixel tách các lớp này rất mạnh trên Hydro (EXP-095: welded / bent bề rộng dải tối AUC 1,00 · broken lệch hướng 0,96 · crushed tỉ lệ sáng 0,92). Câu hỏi: máy (không GPT) gọi đúng lớp tới đâu, và ở lớp nào máy hơn GPT.

## 1. Câu hỏi
- **Q1:** trên 236 vết Hydro (7 lớp), bộ gọi lớp máy gọi đúng từng lớp bao nhiêu khi **chia theo cụm** (vết chưa học)?
- **Q2:** ở lớp nào máy hơn **GPT M1** (EXP-017, cùng 236 vết)? Đặc biệt BENT · CRUSHED.
- **Q3:** DINOv2, 17 chỉ tiêu, hay cả hai — cái nào gánh phần lớn?

## 1a. Kết quả cũ đã tra (AIMS E0, QĐ 339)
| Đã có | Dùng thế nào |
|---|---|
| **EXP-118** (LineVue 345 box, 3 lớp, bỏ-1-video): logistic DINOv2 + đặc tính macro-F1 **0,677** (scratch 0,85 · deposit 0,70 · abrasion 0,49) | **phần LineVue đã xong → không chạy lại**, đặt cạnh trong báo cáo 8 lớp |
| EXP-095 `runs/ALN-EXP-095/do.json`: 17 chỉ tiêu cho 236 vết Hydro (≤ 4 khung / vết, mask seg khi có) | **đặc tính đầu vào, không đo lại** |
| EXP-017 `runs/ALN-EXP-017/chinh/don_vi.jsonl`: GPT M1 / M2 từng vết + `fold` / `cum` khoá + cờ `da_xem` | so sánh ghép cặp + dùng **đúng fold khoá** |
| `projects/autoline/split/split_hydro_lock.json` (114 cụm) | chia học / thử |
| Bộ gọi lớp DINOv2 trên Hydro 7 lớp | **chưa tìm thấy trong hồ sơ** → phần mới duy nhất |

## 2. Dữ liệu
- **Hydro 236 vết chuyên gia** (= đơn vị EXP-017 = EXP-095, đã khớp ID 236 / 236): SPACED 81 · DEPOSIT 39 · BROKEN 31 · CRUSHED 29 · LONG_SCRATCH 24 · WELDED 17 · BENT 15.
- Ảnh: `data/raw/cableinspect_ad` (registry, kiểm sha). Khung = các khung EXP-095 đã đo (≤ 4 / vết).
- **LineVue:** không chạy — lấy số EXP-118.
- Không dùng: gold E3 LineVue · nhãn LineVue v1.5 (QĐ 92). Hydro GT được dùng làm nhãn học **trong kiểm chéo** — hợp QĐ 89 / 324 (Hydro không là Gold AutoLine); ghi rõ nguồn.

## 3. Cách làm (khoá trước)
1. Cắt box + lề 0,5 sợi, đưa về 35 px / sợi, cạnh dài 224 px (như EXP-118) → embedding **DINOv2-small** (`models/dinov2_small`, trung bình patch). Vết nhiều khung → **trung bình embedding** và **trung vị chỉ tiêu** theo vết (đơn vị = vết, QĐ 227).
2. Ba bộ (như EXP-118): **C1** logistic chỉ DINOv2 · **C2** logistic chỉ 17 chỉ tiêu z · **C3** logistic DINOv2 + 17 chỉ tiêu (cân lớp, C = 1, chuẩn hoá trong fold). Đối chứng: luôn đoán SPACED (lớp đông nhất).
3. **Chia theo `fold` khoá EXP-017** (cụm khung liền nhau không tách học / thử). Mọi chuẩn hoá / chọn tham số **trong fold học**.
4. **Khám phá (không quyết định):** **C3-gộp** = học trên Hydro + LineVue 345 box (lớp chung DEPOSIT / SCRATCH), thử từng nguồn — đo xem gộp nguồn có giúp hay kéo xuống (trả lời câu Andy Tin #1829 ở phía máy).

## 4. Đánh giá · tiêu chí (ghi trước)
- Theo lớp: recall · precision · F1 · ma trận nhầm 7 × 7 · macro-F1 · KTC 95 % bootstrap theo cụm (2.000 lần).
- **Lớp X máy dùng làm gợi ý mạnh:** n ≥ 15, recall ≥ 0,80, cận dưới Wilson ≥ 0,65.
- **Máy hơn GPT ở lớp X:** recall máy − GPT M1 ≥ 0,10 và McNemar cặp p < 0,05 (cùng vết).
- **EXP ĐẠT:** macro-F1 C3 ≥ 0,70 **hoặc** máy hơn GPT M1 ở ≥ 1 trong BENT / CRUSHED → đề xuất Decision Policy (ô 17) chọn nguồn **theo lớp** (máy cho lớp máy mạnh, GPT cho lớp GPT mạnh).
- Báo riêng vết `da_xem` (95 vết đã xem khi đặt luật EXP-017) ↔ chưa xem. Kết luận gắn nhãn **EXPLORATORY** (1 nguồn Hydro, vết nhân tạo, 3 cáp).

## 5. Đầu ra
**Kết luận (§8): ĐẠT** — C3 macro-F1 0,744 ≥ 0,70 và máy hơn GPT M1 ở CRUSHED (p 0,02). EXPLORATORY.
`runs/ALN-EXP-137/` (embedding · dự đoán từng vết) · `ket_qua.json` · hình: F1 theo lớp C1 / C2 / C3 / GPT M1 · ma trận nhầm · bảng 8 lớp (Hydro 7 + LineVue EXP-118) · báo cáo Word · sổ cái · DATASET_TABLE sheet 11 dòng mới.

## 6. Rủi ro
- BENT 15 · WELDED 17 vết → KTC rộng; chỉ đạt được nếu gần như đúng hết (14 / 15).
- 3 cáp Hydro, vết nhân tạo → không suy ra LineVue (EXP-095: đặc tính riêng nguồn 8 / 8).
- 17 chỉ tiêu EXP-095 đo trên mask seg khi có → hơi lợi hơn trường hợp chỉ có box; báo riêng vết có / không mask.

## 7. Thứ tự
Andy duyệt README → script `goi_lop_may.py` (đọc registry, kiểm sha) → embedding (GPU, ước < 10 phút) → C1 / C2 / C3 + C3-gộp → chấm + so GPT M1 → báo cáo Word cùng lượt + sổ cái.

## 8. Kết quả (16/11 UTC · lượt `20261116t034222z-3d33d3` · 0 USD) — [BÁO CÁO](BAO_CAO_THU_NGHIEM.md) · Word `ALN-EXP-137_BAO_CAO_THU_NGHIEM_v1.0.docx`
![recall theo lớp](figs/H1_recall_theo_lop.png)
| Bộ | macro-F1 [KTC cụm] | SPACED · DEPOSIT · BROKEN · CRUSHED · SCRATCH · WELDED · BENT (recall) |
|---|---|---|
| GPT M1 (EXP-017) | 0,567 [0,48–0,63] | 0,84 · 0,59 · 0,58 · 0,34 · 0,92 · 0,65 · 0,13 |
| C1 DINOv2 | 0,738 [0,66–0,80] | 0,94 · 0,85 · 0,87 · 0,52 · 0,71 · 0,88 · 0,40 |
| C2 17 chỉ tiêu | 0,579 [0,50–0,64] | 0,80 · 0,41 · 0,74 · 0,59 · 0,58 · 0,71 · 0,33 |
| **C3 cả hai** | **0,744 [0,67–0,81]** | 0,94 · 0,80 · 0,84 · 0,62 · 0,79 · 0,88 · 0,33 |
- **ĐẠT** (macro-F1 ≥ 0,70 · máy hơn GPT M1 ở CRUSHED p = 0,02). C3 − M1 +0,18 [0,09–0,27]. Lớp gợi ý mạnh: SPACED · BROKEN · WELDED. BENT 5 / 15 (7 → SPACED) — yếu chung với GPT.
- Vết chưa xem khi đặt luật EXP-017: C3 0,68 · M1 0,55. Lệch README: không chạy C3-gộp (nhãn LineVue trong do.json là v2 cũ — CA-052).
![macro-F1 KTC](figs/H2_macro_f1_ktc.png)
![ma trận nhầm](figs/H3_ma_tran_nham.png)
![BENT ↔ SPACED](figs/H4_bent_vs_spaced.png)
- Ghi: DATASET_TABLE sheet 11 `exp137_may_c3_hydro` ([du_doan_c3_hydro.csv](du_doan_c3_hydro.csv)) · sổ cái.

## 9. Áp thử luật ô 17 "chọn nguồn theo lớp" (Andy Tin #1844 · phân tích lại tệp đã lưu, 0 USD · [luat_o17.py](luat_o17.py) → `runs/ALN-EXP-137/luat_o17.json`)
| Cách điền sẵn (236 vết Hydro) | Điền sẵn | Đúng (chỉ bấm xác nhận) | Sai (phải sửa) | Để người chọn |
|---|---|---|---|---|
| Không điền | 0 | 0 | 0 | 236 |
| Theo GPT M1 | 233 | 154 (65 %) | 79 | 3 |
| Theo máy C3 | 236 | **190 (80 %)** | 46 | 0 |
| Chỉ khi máy = GPT | 145 | 136 (58 %) | **9** | 91 |
| **Luật ô 17** | 218 | 185 (78 %) | 33 | 18 |
- Luật ô 17 bớt 13 box sai so với chỉ máy (46 → 33), đổi lại 5 box đúng ít hơn và 18 box để người chọn.
- **BENT không được "để người chọn" như ý định:** 10 / 15 BENT vẫn bị điền sai, vì máy gọi chúng là SPACED (không ai nói BENT) → luật theo lớp chỉ chặn được khi có nguồn gọi đúng tên lớp yếu.
- Luật đặt **sau khi xem** chính số này → lạc quan. Cách nào ít công nhất phụ thuộc giây sửa 1 box sai ↔ giây tự chọn 1 box — chưa đo (T20 EXP-112).

## 10. Kế hoạch v1.2 — bỏ-1-cáp: máy gọi lớp trên CÁP LẠ — **APPROVED [QĐ 348](../../docs/records/source/20261115_andy_aln_qd348_duyet_exp137_v12.md)** (Andy Tin #1848)
Andy Tin #1845 / #1846. Loại: phân tích lại tệp đã lưu (embedding `runs/ALN-EXP-137/nhung.npy` + số đo EXP-095), **0 USD**, < 1 phút, không gọi GPT.

**10.1 Vì sao.** Số §8 (0,744) chia theo cụm khung → vết thử **cùng cáp** với vết học ("vết mới trên cáp quen"). Khách mới = **cáp lạ**. Cần biết máy học "lỗi" hay học "vẻ ngoài của cáp".

**10.2 Câu hỏi.**
- **Q4:** học trên 2 cáp, thử trên cáp thứ 3 → macro-F1 còn bao nhiêu (gộp 3 lượt)?
- **Q5:** trên cáp lạ máy còn hơn GPT M1 (cùng vết) không? GPT không học từ Hydro nên không bị ảnh hưởng bởi cách chia.
- **Q6:** DINOv2 (C1) hay 17 chỉ tiêu z (C2) giữ tốt hơn khi đổi cáp? Kỳ vọng: chỉ tiêu z so với nền **cùng video** nên ít phụ thuộc cáp hơn.

**10.3 Dữ liệu.** Đúng 236 vết §8 · 3 cáp Hydro, đủ 7 lớp mỗi cáp:
| Lớp | Cáp 1 | Cáp 2 | Cáp 3 |
|---|---|---|---|
| SPACED | 42 | 28 | 11 |
| DEPOSIT | 14 | 9 | 16 |
| BROKEN | 12 | 11 | 8 |
| CRUSHED | 12 | 6 | 11 |
| SCRATCH | 7 | 8 | 9 |
| WELDED | 6 | 7 | 4 |
| BENT | 3 | 8 | 4 |

**10.4 Cách làm (khoá trước).**
1. 3 lượt: học {2, 3} → thử 1 · học {1, 3} → thử 2 · học {1, 2} → thử 3. Nhãn cáp lấy từ trường `cap` của `runs/ALN-EXP-017/chinh/don_vi.jsonl`.
2. C1 / C2 / C3 **y hệt §3** (logistic cân lớp, C = 1, StandardScaler học trong phần học). Không chỉnh tham số theo kết quả.
3. Ghép dự đoán 3 lượt → 236 vết → chấm như §4.
4. Thêm cột so sánh: số §8 (chia cụm) cùng bộ → **mức tụt** = cụm − cáp.

**10.5 Đánh giá (ghi trước).**
- Theo lớp: recall · precision · F1 · ma trận nhầm; macro-F1 gộp; KTC 95 % bootstrap theo cụm (2.000 lần, seed 20261115).
- Từng cáp: chỉ **báo** macro-F1 (lớp nhỏ 3–8 vết / cáp → không kết luận theo cáp).
- So GPT M1 cùng vết: chênh macro-F1 + KTC; McNemar theo lớp.

**10.6 Tiêu chí (ghi trước).**
| Kết luận | Điều kiện |
|---|---|
| **CHUYỂN ĐƯỢC** | C3 bỏ-1-cáp macro-F1 ≥ 0,65 **và** C3 − GPT M1 có cận dưới KTC > 0 |
| **CHUYỂN MỘT PHẦN** | C3 ≥ 0,55 hoặc còn hơn GPT M1 ở ≥ 3 lớp → máy dùng được cho lớp còn giữ; lớp tụt → GPT / người |
| **KHÔNG CHUYỂN** | C3 < 0,55 **hoặc** ≤ GPT M1 → khách mới phải có nhãn của chính khách trước khi máy gọi lớp (Stage 1 học lại) |
Kết luận gắn **EXPLORATORY** (3 cáp cùng nguồn Hydro — "cáp lạ" ở đây vẫn cùng nhà cung cấp, cùng camera; khách thật khác hơn).

**10.7 Đầu ra.** `runs/ALN-EXP-137/bo1cap.json` · hình recall theo lớp (cụm ↔ cáp ↔ GPT M1) · bảng mức tụt C1 / C2 / C3 · cập nhật báo cáo Word v1.1 + §11 README · sổ cái · DATASET_TABLE sheet 11 (cột dự đoán bỏ-1-cáp).

**10.8 Rủi ro.** Cáp 3 chỉ 11 SPACED · BENT 3 vết ở cáp 1 → một lượt có thể thiếu mẫu học cho lớp nhỏ; đã biết trước, chỉ đọc số gộp.

## 11. Kế hoạch v1.2 — thêm chỉ tiêu HÌNH DẠNG KHE để tách BENT ↔ SPACED — **APPROVED [QĐ 348](../../docs/records/source/20261115_andy_aln_qd348_duyet_exp137_v12.md)** (Andy Tin #1848)
Andy Tin #1847. 0 USD, máy Andy.

**11.1 Vì sao.** §8: BENT 5 / 15 đúng, **7 / 15 bị gọi SPACED** (GPT M1 cũng nhầm 6 / 15). 17 chỉ tiêu EXP-095 đo **màu / sáng / nhám** của vùng box, không đo **hình dạng khe** — mà đó đúng là chỗ khác nhau: SPACED = khe mở **song song**, lộ lõi tối; BENT = sợi **cong / lệch tại khe**, khe hình thang, bề rộng khe đổi dọc sợi (luật H-01, REF-015 · Sổ đặc tính BENT `dinh_nghia_am`).

**11.2 Kết quả cũ đã tra (AIMS E0).**
| Đã có | Số |
|---|---|
| EXP-071 (APPROVED QĐ 229, DONE "TÁCH ĐƯỢC") — cặp SPACED ↔ BENT, 81 / 15 vết | **G4 đáy khe tối** AUC 0,84 [cận dưới 0,72] · **G5 khe không đều** 0,80 · logistic G4 + G5 + G6 bỏ-1-vết **AUC 0,87** |
| EXP-070 `runs/ALN-EXP-070/ket_qua.json` — G1–G8 theo vết | **156 / 236 vết** (SPACED 81 · BROKEN 31 · CRUSHED 29 · BENT 15) — **trùng ID** vết EXP-137 |
| EXP-070 bent ↔ broken (khe_ho_toi v4) | góc lệch khe: bent ≈ 3° · broken ≈ 13°, AUC 0,92 |
| Còn thiếu | G1–G8 cho 80 vết DEPOSIT / SCRATCH / WELDED (chưa đo) |

**11.3 Câu hỏi.** **Q7:** thêm G1–G8 vào bộ gọi lớp thì BENT lên bao nhiêu, có làm SPACED / lớp khác tụt không?

**11.4 Cách làm (khoá trước).**
1. **Đo bù 80 vết** còn thiếu bằng **đúng script EXP-070** (`hinh_hoc_khe.py`, cùng tham số, cùng khung EXP-095) → đủ G1–G8 cho 236 vết. Không sửa công thức.
2. **C4 = C3 + G1–G8** (logistic, cân lớp, C = 1, chuẩn hoá trong phần học) — 1 mô hình cho cả 7 lớp.
3. **C5 hai tầng** (đối chứng): C3 trước; vết C3 gọi SPACED / BENT / BROKEN → tầng 2 logistic **chỉ G1–G8** học trên 3 lớp này trong phần học. Tầng 2 không đổi các lớp khác.
4. Chạy **cả hai cách chia**: cụm (như §8) và bỏ-1-cáp (§10).

**11.5 Tiêu chí (ghi trước).**
| Kết luận | Điều kiện (trên cách chia cụm; bỏ-1-cáp báo kèm) |
|---|---|
| **CẢI THIỆN BENT** | recall BENT ≥ 0,60 (từ 0,33) **và** recall SPACED giảm ≤ 0,05 **và** macro-F1 không giảm |
| MỘT PHẦN | BENT tăng ≥ 0,15 nhưng < 0,60, hoặc SPACED giảm 0,05–0,10 |
| KHÔNG | BENT tăng < 0,15 → BENT giữ "người chọn" ở ô 17; cần thêm mẫu / nhiều khung liên tiếp |
BENT chỉ 15 vết → mỗi vết = 6,7 điểm %; báo kèm Wilson. EXPLORATORY.

**11.6 Đầu ra.** `runs/ALN-EXP-070/` bổ sung 80 vết (đánh dấu nguồn đo bù) · `runs/ALN-EXP-137/bent_khe.json` · hình BENT / SPACED recall C3 ↔ C4 ↔ C5 · ma trận nhầm · cập nhật Sổ đặc tính nếu Andy duyệt (G4 / G5 lên MEASURED cho bent ↔ spaced).

**11.7 Rủi ro.** EXP-071 ghi: ô cáp sợi nhỏ (C2:061 · C3:109 · C3:094) dò khe sai chu kỳ → G3 / G5 / G6 lệch; sợi Hydro 33 px TẠM. Báo riêng các vết này.

## 12. Kế hoạch v1.2 — luật ô 17 "chọn nguồn theo lớp" (Decision Policy) — **APPROVED [QĐ 348](../../docs/records/source/20261115_andy_aln_qd348_duyet_exp137_v12.md)** (Andy Tin #1848)
Andy Tin #1843 / #1847. 0 USD — chỉ áp luật lên dự đoán đã lưu, không gọi GPT, không học thêm.

**12.1 Vì sao.** Máy và GPT mạnh ở lớp khác nhau (§8 · EXP-134 §10.4c). Ô 17 (lưu đồ v1.6) = BẢNG LUẬT GỘP Ý KIẾN: mỗi box, **điền sẵn lớp của nguồn nào**, hay **để người chọn**. §9 đã thử một lần nhưng **hậu nghiệm** (luật đặt sau khi xem số, dự đoán chia cụm) → lạc quan.

**12.2 Luật đề xuất (khoá trước, phiên bản `o17_v1`).**
| Thứ tự | Điều kiện | Điền sẵn |
|---|---|---|
| 1 | máy gọi SPACED / BROKEN / WELDED / CRUSHED / DEPOSIT | lớp máy |
| 2 | GPT gọi SCRATCH | SCRATCH |
| 3 | máy hoặc GPT gọi BENT / ABRASION · hoặc không khớp điều kiện trên | **để trống**, gắn cờ 2 ý kiến cho người |
Nếu §11 ĐẠT (BENT ≥ 0,60), thêm `o17_v2`: BENT lên nhóm "tin máy". Luật **không** sửa sau khi xem kết quả §12; muốn đổi → `o17_v3` + chấm lại trên dữ liệu khác.

**12.3 Đối chứng (cùng lúc).** không điền · chỉ GPT · chỉ máy · chỉ khi máy = GPT · `o17_v1` (· `o17_v2`).

**12.4 Dữ liệu.**
| Nguồn | Dự đoán máy | Dự đoán GPT | Lớp |
|---|---|---|---|
| Hydro 236 vết | C3 (và C4 nếu §11 đạt) — **bỏ-1-cáp từ §10** (giảm lạc quan) | GPT M1 EXP-017 | 7 lớp |
| LineVue 218 box | EXP-118 C3 bỏ-1-video (`runs/ALN-EXP-118/ket_qua.json`) | A0_cũ RPT-030 (+ EXP-134 v2 B, tham khảo) | SCRATCH · DEPOSIT · ABRASION |

**12.5 Đánh giá (ghi trước).** Mỗi luật, mỗi nguồn: % điền sẵn · % điền đúng (người chỉ bấm xác nhận) · % điền sai (người phải sửa) · % để trống (người tự chọn) · theo lớp. **Công ước tính** (đơn vị tương đối, KHÔNG phải giây thật) = sai × r + trống × 1 + đúng × c, với r = công sửa / công tự chọn ∈ {1, 2, 3}, c = công bấm xác nhận / công tự chọn = 0,2 (giả định, ghi rõ) — chỉ để xếp hạng luật; giây thật đo ở T20 EXP-112.

**12.6 Tiêu chí (ghi trước).** `o17` **ĐƯỢC CHỌN làm luật đầu vào T20** nếu ở cả 2 nguồn: công ước tính ≤ luật tốt nhất khác ở r = 2, **và** % điền sai ≤ 15 %. Không đạt → T20 thử luật đối chứng tốt nhất. Kết luận EXPLORATORY; đề xuất ghi vào Sổ đặc tính DT (Decision Policy) + RPT-046 khi Andy duyệt.

**12.7 Đầu ra.** `runs/ALN-EXP-137/o17.json` · bảng 5–6 luật × 2 nguồn · hình cột chồng (đúng / sai / trống) · báo cáo Word v1.1.

## 13. Thứ tự đề xuất (cả 3 kế hoạch, 0 USD)
§10 bỏ-1-cáp → §11 hình dạng khe (đo bù 80 vết, rồi C4 / C5 trên 2 cách chia) → §12 luật ô 17 (dùng dự đoán bỏ-1-cáp của §10 / §11) → 1 báo cáo Word v1.1 chung + sổ cái. Ước tổng < 30 phút máy.

## 14. Kết quả v1.2 (16/11 UTC · lượt `20261116t040424z-8e39df` đo bù khe + `20261116t040849z-2b4f47` [v12.py](v12.py) · 0 USD) — [báo cáo §8](BAO_CAO_THU_NGHIEM.md) · Word `ALN-EXP-137_BAO_CAO_THU_NGHIEM_v1.1.docx`
![cáp quen ↔ cáp lạ](figs/H5_cap_quen_cap_la.png)
![BENT khe](figs/H6_bent_khe.png)
![luật ô 17](figs/H7_luat_o17.png)
| Kế hoạch | Số chính | Kết luận (tiêu chí ghi trước) |
|---|---|---|
| §10 bỏ-1-cáp | C3 cáp lạ **0,607** [0,53–0,67] (cáp quen 0,744) · C3 − GPT M1 [−0,05; 0,14] · hơn GPT 5 / 7 lớp · WELDED 0,88 → 0,53 | **CHUYỂN MỘT PHẦN** |
| §11 khe BENT | C4 BENT 0,40 (KHÔNG) · C5 hai tầng BENT **0,47** nhưng SPACED −0,09 · cáp lạ C5 0,40 | **MỘT PHẦN** (< 0,60) |
| §12 luật ô 17 `o17_v1` | LineVue: sai 9,6 %, công 106 — tốt nhất ✅ · Hydro cáp lạ: sai 24 %, công 166 > "chỉ khi máy = GPT" 157 ❌ | **chưa được chọn** (cần cả 2 nguồn) |
- Đo bù G1–G8: 240 việc, 0 lỗi → đủ 236 / 236 vết. Lệch nhỏ README §11.4: khung đo bù chọn theo EXP-070 (≤ 3 / vết) để cùng cách đo với 156 vết cũ.
- Đề xuất (chờ Andy): luật đầu vào T20 = "chỉ điền khi máy = GPT" (sai 5 % / 7 %) hoặc luật lai `o17_v3` chấm trên dữ liệu khác · Stage 1 học lại với nhãn khách trước khi máy điền một mình · BENT người chọn.

## 15. Kế hoạch v1.3 — đo BENT theo DẤU HIỆU ANDY QUAN SÁT — DRAFT, CHỜ ANDY DUYỆT (QĐ 109)
Andy Tin #1851 – #1854 ([nguồn + 2 ảnh vẽ tay](../../docs/records/source/20261115_andy_aln_quan_sat_bent.md)). 0 USD.
**[16/11, Andy Tin #1882] HÀNG ĐỢI CẢI TIẾN** — ghi vào kế hoạch [TASK v0.2 T32e](../../docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) (ALN-332); chưa chạy, mở khi vào vòng cải tiến bộ gọi lớp.

**15.1 Vì sao.** §11 thêm 10 chỉ tiêu khe vào chung 404 chiều → tín hiệu BENT bị chìm; chỉ tiêu đo gộp cả box. Andy xem 15 vết và chỉ ra 3 dấu hiệu cụ thể.

**15.2 Dấu hiệu Andy → số đo · số đã có (EXP-070, theo vết, p25 / trung vị / p75)**
| Dấu hiệu Andy | Số đã có | BENT | SPACED | Còn thiếu |
|---|---|---|---|---|
| 1. Khe bung theo xoắn **không đều** (hẹp / to), SPACED gần song song | G5 độ đều khe | 0,16 / **0,19** / 0,25 | 0,04 / **0,08** / 0,16 | G5 lấy "khe lớn nhất mỗi hàng" cả box → đo lại **theo đúng 1 khe** dọc sợi: tỉ số rộng max / min, vị trí chỗ rộng nhất (giữa ↔ đều) |
| 1b. Sợi gấp khúc lệch khỏi xoắn | G1_p90 góc lệch | **9,0°** | **4,1°** | — |
| 2. Mép bung **tạo dốc** trên đường viền cáp | G7b phình (trung vị bề rộng mask) | 1,00 | 1,00 | **chưa đo đúng**: cần độ lệch / độ dốc **cục bộ** của đường viền cáp tại box (so đường thẳng khớp ngoài box), đơn vị sợi |
| 3. **Thấy sợi lớp trong** qua khe | G4 đáy khe tối | **1,08** (ít tối) | **1,34** | thêm: vân sọc trong đáy khe (có sợi ↔ tối phẳng). Lưu ý: Class Card SPACED "clear = thấy lớp sợi dưới" → dấu hiệu 3 có thể chung 2 lớp, kiểm bằng số |
| 4. Sợi tách lên, **nằm chồng lên sợi kia** → **khe hở xéo** (Tin #1854) | G1 / G1_p90 góc lệch (một phần) | 9,0° | 4,1° | thêm **D4**: trong box có **2 hướng vân / khe cắt nhau** (khe xéo cắt chéo khe thường) — tỉ lệ hướng phụ trong histogram hướng, số chỗ khe cắt khe |
| 5. Khe BENT có **sợi gãy khúc** — đo góc khe thấy đổi hướng (Tin #1858) | G2 độ cong khe (lệch khỏi đường thẳng) | — | — | thêm **D5 góc gãy**: trên 1 khe, góc giữa 2 đoạn liền nhau (độ), max |

**15.3 Cách làm (khoá trước).**
1. Đo mới 3 số trên **mọi khung đã chọn** của 15 vết BENT + 81 vết SPACED + 31 BROKEN (cùng khung EXP-070): **D1** biên dạng bề rộng khe dọc sợi trên khe rộng nhất trong box (max / min, độ nhô giữa) · **D2** độ lệch đường viền cáp tại box (chỉ khi box cách mép ≤ 1 sợi; còn lại = không áp dụng) · **D3** độ sọc trong đáy khe (năng lượng gradient vuông góc sợi trong đáy khe ÷ nền) · **D5** góc gãy dọc 1 khe (góc lớn nhất giữa 2 đoạn liền nhau của cùng đường khe) · **D4** hai hướng vân trong box (tỉ lệ hướng lệch > 5° so xoắn chuẩn trong histogram hướng; số giao điểm khe cắt khe).
2. Thống kê theo vết: AUC BENT ↔ SPACED, BENT ↔ BROKEN, KTC bootstrap theo vết.
3. **Bộ BENT nhỏ:** logistic chỉ trên {G5, G1_p90, G4, D1, D2, D3, D4, D5} cho tầng 2 của C5 (thay 10 chỉ tiêu G) → chấm lại như §11 trên **cả 2 cách chia** (cụm · bỏ-1-cáp).

**15.3b Cụm nhiều lỗi (Andy Tin #1855, C2:057_01).** Khung có BENT thường có cả SPACED / BROKEN cùng anomaly gần đó → báo riêng vết BENT nằm trong khung **nhiều lớp** ↔ **một lớp**; ô đo D1–D4 cắt sát box (không lề) để không dính lỗi bên cạnh.

**15.3c Box chuyên gia lệch chỗ (Andy Tin #1858).** C3:108_00: box trùm ngấn kiểu crushed (chưa đứt), BENT thật là khe bên cạnh → vùng đo D1–D5 = **box + khe chạy qua / sát box, nới dọc khe 1 chiều dài box** (không chỉ lõi box). Andy đánh dấu vết nào box lệch → báo kết quả **có / không** các vết đó; không sửa nhãn Hydro (giữ nguyên, ghi cờ `box_lech_Andy`).

**15.3d Pixel trước, box người sau (Andy Tin #1860).** Với mỗi vết BENT: máy **tự dò khe bằng pixel** trong vùng box nới 1 chiều dài box (khe có G5 / D1 / D5 cao nhất) → báo **khe máy tìm có nằm trong box chuyên gia không** (IoU / khoảng cách tâm, đơn vị sợi). Đây là số đo độ lệch nhãn người trên cả 15 vết (không chỉ 2 vết Andy đã chỉ); D1–D5 đo trên **khe máy tìm**, không trên box.

**15.4 Tiêu chí (ghi trước).** Như §11.5: BENT recall ≥ 0,60 và SPACED giảm ≤ 0,05 và macro-F1 không giảm → **CẢI THIỆN BENT**; báo AUC từng dấu hiệu. **Rủi ro lạc quan:** dấu hiệu rút ra từ chính 15 vết này → kết quả là **tín hiệu**, kiểm thật cần vết BENT mới (Stage 1 khách / video khác).

**15.5 Đầu ra.** `runs/ALN-EXP-137/bent_dau_hieu.json` · tấm kiểm vẽ D1 / D2 / D3 lên từng vết BENT + 15 SPACED ngẫu nhiên (để Andy đối chiếu mắt) · báo cáo Word v1.2 · đề xuất dòng Sổ đặc tính BENT (CANDIDATE).

## 6. Đánh giá, bài học (kết quả §8)
1. Máy (DINOv2 + chỉ tiêu) gọi lớp Hydro tốt hơn GPT M1 +0,18 macro-F1, 0 USD → với lớp hư sợi, đường chính là máy; GPT giữ cho SCRATCH.
2. DINOv2 gánh chính; 17 chỉ tiêu một mình ≈ GPT (0,58) — giá trị chính của chỉ tiêu là giải thích cho người + CRUSHED.
3. BENT ↔ SPACED là điểm mù chung → cần chỉ tiêu hình dạng khe / góc lệch tại khe và thêm mẫu.
4. Tra kết quả cũ trước (EXP-136 §3b) đã tránh chạy GPT ≈ 3–4,5 USD; câu hỏi chính trả lời bằng máy 0 USD.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.3 DRAFT (§15) | 2026-11-15 | Andy Tin #1853: đo BENT theo 3 dấu hiệu Andy (khe không đều · dốc viền cáp · thấy sợi trong) — chờ duyệt |
| **v1.2 DONE** | 2026-11-15 | §14: cáp lạ 0,607 (MỘT PHẦN) · khe BENT C5 0,47 (MỘT PHẦN) · ô 17 đạt LV / không Hydro |
| v1.2 APPROVED (§10–§13) | 2026-11-15 | QĐ 348 (Andy Tin #1848 "README.md ok") |
| v1.2 DRAFT (§10–§13) | 2026-11-15 | Andy Tin #1846 / #1847: kế hoạch bỏ-1-cáp · hình dạng khe BENT (G1–G8 EXP-070, đo bù 80 vết) · luật ô 17 `o17_v1` khoá trước — chờ Andy duyệt |
| **v1.1 DONE** | 2026-11-15 | §8 kết quả: C3 0,744 vs GPT M1 0,567 · ĐẠT · báo cáo Word |
| v1.0 APPROVED | 2026-11-15 | QĐ 347 (Andy Tin #1842) |
| v0.1 DRAFT | 2026-11-15 | Tạo (Andy Tin #1841 "ok" cho viết README): Hydro 236 vết 7 lớp · LineVue dùng lại EXP-118 · so GPT M1 cùng vết · 0 USD |
