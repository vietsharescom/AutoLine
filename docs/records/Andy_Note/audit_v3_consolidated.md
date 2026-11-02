# AUTOLINE — CONSOLIDATED EXPERIMENT REVIEW & NEXT-STEP DECISION

| Mục | Giá trị |
|---|---|
| Trả lời | ALN-REVIEW-RECOVERY-001 ([gpt_audit.md](gpt_audit.md) dòng 1222–1323) |
| Báo cáo nền | [audit.md](audit.md) v0.2 DRAFT (02/11/2026 14:25) — giữ làm nền, không viết lại |
| Bản trung gian | [audit_v2.md](audit_v2.md) v1.0 (14:40) — bổ sung bằng chứng LVL. Phần còn đúng được gộp vào đây; phần sai được đính chính ở §2.3 |
| Phiên bản | **v1.0 — gửi GPT đánh giá độc lập.** Chưa được GPT duyệt |
| Ngày | 2026-11-02 (phiên 14) |
| Phạm vi đã làm | Chỉ đọc. Không chạy EXP nào, không sửa code / dữ liệu / tài liệu khác. Tệp duy nhất được ghi trong lượt này là tệp này |

**Quy ước:**
- **Nhãn:** `FACT` có nguồn · `INFERENCE` suy luận · `UNKNOWN` chưa biết.
- **"LVL-EXP-…":** thí nghiệm của dự án LineVue_Label trước AutoLine (09–28/10). Số lấy từ README §5 tại `D:\LineVue_Label\experiments\`, không chạy lại.
- **Tập dữ liệu:**
  - **H-gold:** nhãn chuyên gia Hydro, 3.864 box, 193 nhóm vết, 7 lớp. 5-fold theo cụm, **không có holdout** (QĐ 25).
  - **LV-op:** nhãn vận hành LineVue do Andy vẽ / xác minh. Không phải chuyên gia (QĐ 62).

---

## 1. Executive conclusion

1. **Không có thí nghiệm nào chạy sau audit.md.**
   - Tệp kết quả mới nhất là `runs/S1/dataset_v2` lúc 13:30. audit.md viết lúc 14:25. Commit cuối là `2fac27b` lúc 13:41.
   - Phần "cập nhật" của báo cáo này đến từ việc **rà lại kết quả đã có**: đọc kết quả thật của 10 EXP AutoLine và khoảng 30 EXP LVL, mà audit.md chưa dùng.
   - `FACT` (thời điểm tệp, `git log`).
2. **Bộ lớp đủ ổn định để vẽ và chấm, nhưng ranh giới 3–4 cặp lớp chưa có căn cứ chuyên gia.**
   - Đã ổn định: 7 lớp Hydro đã khoá (FID-007 v2.0 DONE, FID-014 DONE); pilot LineVue 0 / 25 ảnh vướng cờ.
   - Chưa giải quyết: crushed ↔ long scratch, bent ↔ spaced (`UNRESOLVED`).
   - `FACT` · `INFERENCE`.
3. **GPT là nguồn zero-shot tốt nhất đã đo, nhưng chưa đủ làm detector.**
   - Tìm vùng: LineVue F1 0,44 (cắt dải cáp ×2, R 0,31). Hydro F1 0,69, nhưng chỉ trên 20 khung.
   - Gọi tên trên box chuyên gia Hydro: top-1 macro 0,579; trên các đơn vị chưa từng xem khi đặt luật: 0,577.
   - `FACT`.
4. **Qwen 2B / 4B không dùng được để tìm vết** (LineVue F1 0,07, gần đoán mò; Hydro 0,30–0,49 tuỳ cách hỏi) **và cũng không giúp khi làm bước xác minh** (LVL-EXP-054: F1 giảm 0,56 → 0,36–0,43). `FACT`
5. **RF-DETR chỉ mạnh trong miền nó được học.**
   - Hydro, nhãn chuyên gia: box F1 có lớp 0,641–0,655.
   - LineVue, nhãn v1.5 (sai chuẩn, nhiễm `_09`): R ~0,52.
   - **Model học trên Hydro dùng thẳng trên LineVue: 125 / 137 box ngoài cáp, 0 ứng viên giữ** (LVL-EXP-038).
   - `FACT`.
6. **Hydro → LineVue: chưa có phép thử chuyển giao hợp lệ nào.**
   - Phép đo duy nhất (LVL-EXP-038) là dùng thẳng, không chuẩn hoá, và cho kết quả âm.
   - EXP-018 là phép thử định làm lại, nhưng **không hợp lệ** (§4.6) và đã bị Andy bác.
   - `FACT`.
7. **Chưa đủ cơ sở để chọn kiến trúc cuối hay model cuối.** Đã đủ cơ sở để:
   - (a) loại Qwen khỏi vai trò tìm vết (đã có trong CONS-028 F06);
   - (b) lấy GPT cắt dải ×2 làm mốc zero-shot cho LineVue (QĐ 29);
   - (c) dùng RF-DETR làm model Stage 2 học trên nhãn LineVue đã duyệt, đúng slide 2 James.
   - Chưa có cơ sở để giữ "model RF-DETR học trên Hydro làm nguồn nháp chính cho LineVue" (CONS-028 F03).
   - `INFERENCE`.
8. **Chưa có bất kỳ số đo giờ người nào**, mà đây là thước của mục tiêu sản phẩm. `FACT`
9. **Đề xuất bước tiếp (§9):**
   - Đóng các việc đã xong.
   - Sửa hồ sơ / code không cần thí nghiệm.
   - Chỉ thêm **3 bằng chứng bắt buộc**, cả 3 đã có trong kế hoạch đã duyệt (CONS-028 F05 / F25 / F28):
     - E1: GPT tìm vùng trên 25 ảnh pilot LineVue (đã có nhãn khoá) và trên Hydro;
     - E2: mốc giờ vẽ tay ~10 ảnh;
     - E3: lô sửa đầu với nguồn nháp tốt nhất.
   - Phép thử chuyển giao Hydro → LineVue **chỉ làm khi Andy giữ detector Hydro làm ứng viên**, và phải viết lại kế hoạch theo §6.3.

---

## 2. Baseline audit cũ (audit.md v0.2) và thay đổi kể từ đó

### 2.1 Kết luận chính của audit.md

| Mục audit.md | Nội dung | Trạng thái hiện nay |
|---|---|---|
| §0.1 | Chưa ô nào của lưu đồ James chạy end-to-end trên LineVue | **Đúng cho AutoLine.** Toàn dự án: LVL-EXP-040 đã chạy ô 1–10 một lần (F1 0,010–0,013), Andy dừng |
| §0.2 / §2.5 | Quản trị lấn sản phẩm (90 QĐ, 37 CONS, 357 tệp .md / 5 ngày; ≈ 2.475 dòng code quản trị so với ≈ 900 dòng chạy model) | **Giữ** (đếm V0) |
| §0.3 / D1 | Detector-first lệch slide 1 | **Giữ, làm rõ:** còn mâu thuẫn với QĐ 5 của chính Andy (§8 P0-1) |
| §0.3 / E5 | "Hydro → LineVue chưa đo" | **Sai** → đã đo kiểu dùng thẳng (LVL-EXP-038), kết quả âm |
| D2 / §5 | Thiếu gold LineVue; đề xuất Andy vẽ ~50 ảnh trên `_09` / `_14` | **Rút lại:** trái QĐ 57, 62 và F22 |
| D5 | Gold Hydro ngoài phạm vi slide | **Rút lại:** QĐ 10 chọn Hydro làm chuẩn duy nhất |
| D4 | Chưa đo giờ người | **Giữ** |
| E9 | SAM 3 chưa có số | **Sửa:** LVL có số SAM 3 trên Hydro (§4.5); trên LineVue chưa có thước độc lập |
| §6 roadmap | gold-first → thi nguồn nháp → pipeline → Stage 1 / 2 | **Thay** bằng §9 |
| §7 (6 câu hỏi Andy) | — | **Rút** câu 2 (vẽ gold) và câu 4 (ngưỡng 0,5 / 0,5). Giữ câu 1 (hướng) và câu 5 (giảm hồ sơ) |

**EXP theo audit.md:**
- AutoLine có 10 EXP: 6 DONE, 2 KHÔNG ĐẠT / FAIL (011, 013; 017 FAIL nhánh M2), 2 chưa chạy (015, 018).
- 0 EXP cho số chất lượng nháp trên LineVue; 0 EXP đo giờ người.
- **Không đổi.**

### 2.2 Thêm từ lần rà soát này
- Đọc kết quả thật của 10 EXP AutoLine, RPT-010 (pilot T11), RPT-011 (nghiệm thu chuẩn hoá) và các tệp INFO của EXP-018 B1 / B2.
- Đọc §5 của khoảng 30 EXP LVL liên quan (danh sách ở §10).
- Đếm mức tiếp xúc `_09` / `_14` (§8 P0-3).

### 2.3 Đính chính audit_v2.md (bản trung gian)

| Câu trong audit_v2 | Sửa |
|---|---|
| "Số zero-shot Hydro bị nhiễm vì card / luật viết sau khi xem 67 nhóm" (C3, §4.4-2) | **Quá mức.** EXP-017 đã tách sẵn: đơn vị **chưa xem** (141) M1 0,577 · **đã xem** (95) M1 0,598 → thiên lệch tiếp xúc không đổi kết luận (README §4.1). Số chưa xem dùng được làm số chính cho khâu B |
| "Tách H-seen / H-unseen là việc phải làm mới" | Phân loại đã xem / chưa xem **đã có** (sổ REF-014, dùng trong EXP-017). Chỉ cần dùng lại, không cần dựng mới |
| audit_v2 đề xuất 13 quyết định Andy | Rút gọn còn **4** (§9.5). Không hỏi lại những gì đã duyệt (F21 / F22 / F25 / F26 / F28) |

---

## 3. Bảng tổng hợp toàn bộ EXP và trạng thái hiện tại

### 3.1 AutoLine

| EXP (ver) | Câu hỏi | Dataset / split | Model / cấu hình | Kết quả thực tế | Hợp lệ? | Được kết luận | Không được kết luận | Tệp kiểm |
|---|---|---|---|---|---|---|---|---|
| 000 (v1.0 DONE) | Mô tả dữ liệu | Hydro + LineVue | thống kê | cỡ sợi Hydro 36–38 px, LineVue 72–78 px (ước LVL); cụm theo video | Có (mô tả) | đặc tính dữ liệu | chất lượng model | `experiments/ALN-EXP-000…/` · `runs/ALN-EXP-000/` |
| 003 (v1.1 APPROVED) | Qwen chạy local được không | 40 ảnh (Hydro + LineVue) | Qwen3-VL 2B fp16 × 3 mức pixel; 4B nf4 × 3 | 2B: 40 / 40 parse ở 589k và 1,016M; 1,327M cắt 2 ảnh. VRAM free thấp nhất 107–219 MiB. 2,0–2,6 s / ảnh. **4B: INVALID RUN** (crash mã 139 lúc nạp, không phải OOM) | 2B có · 4B không | 2B chạy được sát trần VRAM | độ đúng; bất cứ gì về 4B | `results/tong_hop.csv` · `tien_kiem/` |
| 010 (v1.3 DONE) | Gom nhóm vết Hydro | H-gold | thống kê + hash | 193 nhóm, 114 cụm | Có | nền chia fold | — | `results/group_summary.csv` |
| 011 (v1.1 DONE) | Thu gọn khung LineVue bằng che phần tĩnh + tương quan pha | LineVue (gồm 18 ảnh `_09` / `_14`) + đối chứng Hydro | — | **KHÔNG ĐẠT:** T1 347 px ngoài 380–480; T3 18,6 % | Có | phương pháp không đo được dịch dọc cáp | — | `runs/ALN-EXP-011/run-20261031t185116z-1aaae1/` |
| 012 (v1.1 DONE) | Chia Hydro phương án B | H-gold | 5-fold theo cụm, đệm ±15 khung | khoá (FID-001 v1.2) | Có | phép chia dùng được | Hydro có test độc lập (không có) | FID-001 · tệp chia khoá |
| 013 (v1.1 DONE) | Vùng cáp / gần trùng / thước | H-gold | — | **KHÔNG ĐẠT** (N1 1,83 % > 1 %); thước lộ 26,7 % ảnh | Có | thước phải che (→ FID-003) | R08 gần trùng (chưa kiểm, QĐ 35 bỏ qua) | `experiments/ALN-EXP-013…/` |
| 015 (v0.1 DRAFT) | Dải cáp LineVue bằng SAM 3 | — | — | **chưa chạy** | — | — | — | — |
| 016 (v1.0 DONE) | Đo chuẩn lớp từ box chuyên gia | H-gold | đo theo nhóm vết | 1 sợi ≈ 12,1–12,6 % bề ngang cáp (≈ 35–37 px, CV ≤ 3,5 %); cỡ box không suy ra được mức S1 (light 1 / 91); chỉ 2 cặp lớp có ≥ 10 nhóm đi cùng | Có | đơn vị sợi tin được; mức S1 không suy từ box | luật phân lớp | `runs/ALN-EXP-016/run-*` |
| **017 (v1.3 DONE)** | B: GPT gọi tên lớp trên box chuyên gia — M2 (12 thuộc tính + luật) vs M1 (chọn thẳng) | H-gold 236 đơn vị / 193 nhóm / 226 ảnh, 3 lượt | `gpt-6.1-sol`; 1.416 lượt; config sha `7776b56c…`; ~8,07 USD | M1 macro **0,579** (phủ 98,7 %) · M2 **0,252** (phủ 50,8 %) · **Δ −0,327 [−0,394; −0,260] → FAIL** cho M2. M1 theo lớp: spaced 68 / 81 · long scratch 22 / 24 · welded 11 / 17 · deposit 23 / 39 · broken 18 / 31 · crushed 10 / 29 · **bent 2 / 15**. Chưa xem 0,577 / đã xem 0,598. Nhất quán 3 lượt 87 %. M0 = 0,143 | Có (đăng ký trước, bootstrap theo cụm) | GPT gọi tên **có định nghĩa** hơn mức đoán nhiều; phương pháp thuộc tính thua; yếu ở bent / crushed / deposit | khâu A (tìm vùng); LineVue; "zero-shot thuần" (có card định nghĩa); anchor (không chạy); M3 (chưa tính) | `runs/ALN-EXP-017/chinh/ket_qua.json` · `goi_ten.jsonl` (sha `eef800b2…`) · `run-20261102t020746z-18f035/` |
| 018 (v0.2 DRAFT) | Stage 0: RF-DETR học Hydro → LineVue | Hydro ô 512 RAW (fold 0 valid) | RF-DETR Small, batch 2 × accum 8, lr 1e-4 | **chỉ chạy thử:** B1 dataset V0 (5.834 ô, rơi 394 / 3.560 box) → v2 (9.552 ô, rơi 1); B2 1 epoch = 1.108 s, VRAM đỉnh 4.578 MB (trên V0). **B3 / B4 chưa chạy. Andy bác kế hoạch** | **Không hợp lệ** (§4.6) | chỉ số liệu tốc độ / VRAM | bất cứ điều gì về chuyển giao | `runs/S1/dataset*/INFO.json` · `runs/S1/models/thu_do_toc_do/INFO.json` |
| T11 / RPT-010 (v1.0) | Luật vẽ 7 lớp áp được trên LineVue không | 25 ảnh LineVue (không `_09` / `_14`); Andy vẽ mù 82 box + 8 bất định | GPT M1 gọi tên box Andy, 2 lần, 2,19 USD | Andy: long scratch 39 · crushed 33 · deposit 9 · welded 1; **không có** broken / bent / spaced; 0 / 25 ảnh vướng cờ. GPT trùng Andy 44 / 82 và 42 / 82; **crushed 0 / 33**. 7 / 10 ảnh "good" của khách có lỗi | Có (kiểm vận hành) | luật vẽ dùng được bởi 1 người; nhãn thư mục khách không dùng được | độ chính xác GPT; tỉ lệ lớp trên LineVue (25 ảnh) | `runs/ALN-044/cvat/vong1_khoa_20261102_b2.json` (sha `1354d48b…`) · `runs/ALN-044/m1*/ket_qua.json` |
| RPT-011 (v0.2 DRAFT) | Nghiệm thu chuẩn hoá ảnh Hydro (FID-003) | 4.798 ảnh Hydro | tách vùng cáp + tô nền xám | T3a / T3b / T7 / T8 / T9 **ĐẠT** 4.798 / 4.798; T2c 62 box ĐẠT (Andy xác nhận); **T2d (1.367 box), T6 (60 ảnh), T5 (cần train), T4 deep: CHƯA** | Có (phần đã chạy) | ảnh chuẩn hoá đúng kỹ thuật | chuẩn hoá giúp model (T5) | `docs/records/reports/ALN-RPT-011…/ket_qua.json` |

### 3.2 LVL (trước AutoLine) — kết quả dùng làm bằng chứng

| EXP | Câu hỏi | Dataset | Kết quả | Hợp lệ / giới hạn |
|---|---|---|---|---|
| 001 | A + lớp: Qwen zero-shot box theo lớp | Hydro G-579 | Qwen3-VL-2B F1 30,6; "GPT-6" 74,4 | Số GPT **cũ, khác cách hỏi, ngưỡng chọn trên gold** → không so công bằng |
| 002 | như 001, 2B vs 4B | hydro_sim gold v1 | gộp 33,3 / 30,5; lỗi dài / mảnh ~0–2 | ≤ 5 nhóm / lớp |
| 003 / 006 | G: SAM 3 từ box chuyên gia | Hydro TRAIN, 644 mask | IoU welded 0,70 · deposit 0,62 · broken 0,61 · crushed 0,49 · long scratch 0,40 · bent 0,36 · spaced 0,28 | box oracle; 32 % mask chuyên gia không khớp box |
| 004 / 014 | A: Qwen trả điểm; không lớp | hydro_sim gold v1 | điểm R 0,62–0,69 nhưng F1 0,21–0,26; không lớp 2B điểm P 0,66 · R 0,38 · F1 0,49 | — |
| 005 | T: thao tác sửa nháp Qwen | Hydro DEV 20 khung | **~6–8 lần thao tác** so với vẽ mới; 0 nháp đạt | đếm tự động; 20 khung đã dùng chọn tham số |
| 010 | RF-DETR giám sát Hydro | TRAIN v3 → gold | box F1 có lớp **0,641–0,655** (3 seed); không lớp 0,70 | trong miền |
| 011 | C: Qwen → SAM 3 | Hydro gold | F1 ≤ 0,25 ở 6 / 7 lớp | ít đơn vị |
| 012 / 013 | Đường học RF-DETR | Hydro | 200 ảnh / lớp → 0,66–0,68; 10 lỗi / lớp → 0,60–0,63; crushed ~0,35 | Hydro |
| 017 / 018 / 021 / 036 | A: Qwen zero-shot trên LineVue | LineVue | gần đoán mò (AUROC 0,48; Youden 0,05–0,27) | nhãn cấp ảnh của khách (sai) |
| **037** | J-9 #1: GPT test | L50 LineVue + **H20 Hydro** | Hydro H20: **P 0,92 · R 0,55 · F1 0,69**; mask từ box GPT 0,425 vs trần 0,483. LineVue: 16 / 25 ảnh lỗi, FPR 0,28 | **H20 chỉ 20 khung, 20 lỗi** |
| **038** | Thước LineVue + chấm ngược | LineVue 50 ảnh / 188 vết (LV-op) | GPT ×2 **F1 0,44** (P 0,77 · R 0,31) · nguyên khung 0,26 · Qwen 4B 0,07 · **RF-DETR Hydro: 125 / 137 ngoài cáp, 0 giữ** | nhãn 1 người; 5 ảnh Good |
| 040 | C: cả chuỗi LineVue ô 1–10 | LineVue | F1 0,010–0,013; 65–96 % nháp là box cả ảnh; Andy dừng | không ghi phút |
| 042 | G: SAM 3 trên LineVue | gold v1 | **CHƯA KẾT LUẬN** — mask gold do chính SAM 3 sinh (thước vòng tròn) | mọi số mask LineVue cũ vô hiệu |
| 054 | GPT chia đoạn; Qwen kiểm lần hai | LineVue VALID | chia đoạn R 0,24 → 0,38, FP × 4 (INCONCLUSIVE); Qwen kiểm làm F1 giảm → dừng | nhãn v1.5 |
| 056 | RF-DETR học trên LineVue | v1.5 `train_fit` | R ~0,52 vs N3 0,29; 45 → 85 ảnh: 0,08 → 0,52 | **nhãn v1.5 sai chuẩn (QĐ 10); 3 ảnh `_09` trong train** |
| 053, 057–063 | Stage 0 trọn vòng, lô tính giờ, vòng Stage 1 / 2, bàn giao | — | **chưa chạy / DRAFT** | — |

---

## 4. Bằng chứng theo từng câu hỏi kỹ thuật

### 4.1 Define class và taxonomy đã ổn định đến đâu?

| Mặt | Bằng chứng | Mức |
|---|---|---|
| Khoá danh mục | 7 lớp Hydro, không `other` (QĐ 2 / 18); FID-007 v2.0 DONE (QĐ 90); FID-014 DONE; `taxonomy.py` `ALN-HYDRO-7` 1.0.0 | **Ổn định** (FACT) |
| Người vẽ áp dụng được | Pilot 25 ảnh LineVue: 0 / 25 vướng cờ (RPT-010) | Vận hành được, **1 người** |
| Ranh giới cặp lớp | crushed ↔ long scratch, bent ↔ spaced `UNRESOLVED` (REF-015); kiểm mù ALN-129 chưa làm. GPT nhầm đúng các cặp này (bent → spaced 6 / 15; crushed → long scratch 8 / 29; LineVue crushed 0 / 33) | **Chưa ổn định** |
| Có chuyên gia xác nhận trên LineVue | Không (QĐ 62) | — |
| Phủ lớp trên LineVue | 4 / 7 lớp xuất hiện trong 25 ảnh | UNKNOWN với mẫu lớn |

**Kết luận:** taxonomy **đủ ổn định để đóng bước 2** (đã đóng bằng QĐ 90), **không đủ** để làm luật tự động gán lớp. Lớp cuối vẫn do người chốt (SRS-S1-005).

### 4.2 GPT, Qwen, RF-DETR thực sự chứng minh điều gì?

| Model | Đã chứng minh | Chưa chứng minh |
|---|---|---|
| GPT | Tìm vùng zero-shot tốt nhất trên LineVue (F1 0,44 ×2) · gọi tên trên box chuyên gia Hydro 0,58 · box GPT → SAM 3 gần trần (20 khung) | Tìm vùng trên Hydro với mẫu đủ · tìm vùng trên 25 ảnh pilot đã khoá · giúp giảm giờ người |
| Qwen 2B / 4B | Chạy local được (2B) · **không** tìm được vết LineVue · **không** giúp làm bước xác minh | 4B (nạp lỗi trong AutoLine) |
| RF-DETR | Giám sát trong miền Hydro F1 0,64–0,66 · học trên LineVue cho R ~0,52 (nhãn lỗi) · **dùng thẳng Hydro → LineVue thất bại** | Chuyển giao có chuẩn hoá · học trên nhãn LineVue đúng chuẩn |

### 4.3 Zero-shot Hydro đã kiểm đến đâu?

| Khâu | Đã có | Mức tin | Thiếu |
|---|---|---|---|
| A tìm vùng | Qwen F1 0,30–0,49 (LVL 001 / 002 / 014) · GPT F1 0,69 / 20 khung (LVL 037) | Qwen Vừa · GPT **Yếu** | GPT với mẫu đủ (đã có trong kế hoạch: N2, CONS-028 F05 / F28 đợt 1) |
| B gọi tên | GPT M1 0,577 trên 141 đơn vị chưa xem (ALN-017) | **Vừa–Mạnh** (đăng ký trước, KTC) | anchor 0 vs 3 (không chạy) |
| G hình học | SAM 3 từ box chuyên gia (LVL 003 / 006) · từ box GPT (LVL 037, 20 khung) | Vừa / Yếu | FID-000 v0.7 chưa khoá |
| C cả chuỗi | Qwen → SAM 3 F1 ≤ 0,25 (LVL 011) | Vừa | Chuỗi với GPT |

### 4.4 Hydro → LineVue — xem §6.

### 4.5 SAM 3, geometry, pipeline: phần nào chạy thật?

| Thành phần | Chạy thật | Chỉ có code / kế hoạch |
|---|---|---|
| SAM 3 box → mask | **LVL:** Hydro (003 / 006 / 025 / 037), LineVue (040 / 042) | AutoLine: model trên đĩa, chưa gọi lần nào (EXP-015 DRAFT) |
| mask → OBB | LVL (010 / 011: OBB 348 / 349 nháp) | AutoLine: `geometry.py`, `masks.py` (chép LVL, có test đơn vị) |
| Chấm A / B / G / C | `score.py` (FID-000 v0.6, có test); dùng trong EXP-017 | Chỉ số mask / OBB (v0.7) chưa có |
| CVAT | AutoLine: T8 / T11 pilot đẩy / lấy thật (`cvat_t8.py`, `cvat_t11.py`) | Đẩy nháp model → CVAT: chưa |
| Train / retrain / keep | LVL-EXP-010 (Hydro), 040 (ô 1–10) | AutoLine: `s1_stage0.py` chỉ có `dataset` + `train`, **không có `predict` / `so`** (§4.6) |
| Pipeline một người dùng | LVL: ô 1–10 một lần (040) | AutoLine: **không có** |

### 4.6 EXP-018: vấn đề cụ thể

| # | Vấn đề | Bằng chứng | Xử lý |
|---|---|---|---|
| 1 | **Không chuẩn hoá cỡ:** train ảnh Hydro RAW (sợi ~36 px), chạy LineVue (sợi ~72–78 px). QĐ 14: "luật cứng: train và chạy thật cùng tỉ lệ", tạm ~75 px | `s1_stage0.py` không có bước đổi cỡ (grep: không có `resize` / `scale`); README §3 | Bỏ thiết kế |
| 2 | **Lệch tiền xử lý train / chạy:** ô train căn giữa thân cáp nhờ mask M_CORE; LineVue suy luận lưới ô phủ cả ảnh vì không có mask dải cáp (EXP-015 chưa chạy). Đúng kiểu lỗi đã thấy ở LVL-EXP-038 (box rơi vào thanh đỡ / bu-lông) | README §3 dòng 35 | Bỏ thiết kế |
| 3 | **Code suy luận và chấm chưa có:** lệnh ghi `predict \| so` nhưng script chỉ có `dataset`, `train` | `scripts/s1_stage0.py` (các hàm: `_y_center`, `_clip`, `_cham`, `dataset`, `_sha_ann`, `train`) | — |
| 4 | **Thước LineVue yếu:** S1-c chấm trên 25 ảnh LV-op (1 người, 4 / 7 lớp) — chỉ mô tả được | README §2 | Giữ thước này nhưng gọi đúng tên "mô tả" |
| 5 | **Vai trò sai so với QĐ 5:** đặt là "Stage 0 model nền" làm nguồn nháp, trong khi QĐ 5 đòi model nền phải qua cổng LineVue | README §1 | Cần QĐ hoà giải (§8 P0-1) |
| 6 | Lỗi `--dataset` bị bỏ qua (đã sửa ở phiên 13); B2 đo trên dataset V0 | SES-13 | Số tốc độ vẫn dùng được để ước giờ |

**Giữ được:**
- luật cắt ô v2 (rơi 1 / 3.560 box, có `doi_soat.csv`);
- số tốc độ / VRAM;
- code dựng dataset.

**Bỏ:**
- kế hoạch S1-a … S1-d như đang viết;
- mọi diễn giải "chuyển giao".

### 4.7 Đã đủ cơ sở chọn model / kiến trúc chưa? — xem §5.

---

## 5. Đánh giá chọn model: GPT / Qwen / RF-DETR / Hybrid

| Vai trò | GPT | Qwen | RF-DETR (Hydro) | RF-DETR (LineVue) | Hybrid |
|---|---|---|---|---|---|
| Nguồn nháp cold start LineVue (0 nhãn) | **Mốc tốt nhất đã đo** (F1 0,44) — chưa đủ làm detector | **Loại** | **Không có bằng chứng thuận; có bằng chứng ngược** | không áp dụng (cần nhãn) | chưa có bằng chứng: LVL-054 hợp nguồn tăng R nhưng FP × 4 |
| Gọi tên lớp | gợi ý (0,58 Hydro), người chốt | loại | có sẵn đầu lớp | có sẵn đầu lớp | — |
| Model Stage 2 (sau khi có nhãn đã duyệt) | — | — | ứng viên pretrain (+1,4 F1 ở Hydro few-shot, nguồn CAL chưa kiểm) | **Đúng slide 2**; có tín hiệu (R 0,52 trên nhãn lỗi) | — |

**Quyết định được phép bây giờ** (`INFERENCE`, dựa trên số ở §3):
1. **Loại Qwen khỏi vai trò tìm vết** (đã có trong CONS-028 F06). Không cần thêm bằng chứng.
2. **GPT cắt dải ×2 là mốc zero-shot cho LineVue** (đúng QĐ 29). Cần đo lại trên 25 ảnh pilot đã khoá để có số trên thước hiện hành (E1, §9.3).
3. **RF-DETR là model Stage 2 học trên nhãn LineVue đã duyệt** (slide 2). Không cần thí nghiệm mới để quyết vai trò này; số của nó sẽ có khi đủ nhãn (F32).
4. **Chưa quyết** giữ hay bỏ RF-DETR học trên Hydro làm nguồn cold start: cần QĐ hoà giải với QĐ 5 (P0-1), và nếu giữ thì cần phép thử hợp lệ (§6.3).
5. **Hybrid** chỉ là khung tích hợp, chưa phải lựa chọn có bằng chứng.

---

## 6. Hydro → LineVue transferability

### 6.1 Đã có gì

| Phép đo | Kết quả | Hợp lệ? |
|---|---|---|
| LVL-EXP-038 S6: RF-DETR 7 lớp học trên Hydro TRAIN v3, chạy thẳng lên 50 ảnh LineVue | **125 / 137 box ngoài cáp, 12 ôm cả cáp → 0 ứng viên giữ.** S7 Mask2Former: 208 / 250 ngoài cáp | **Hợp lệ cho câu "dùng thẳng có được không" → KHÔNG.** Không trả lời được cho bản có chuẩn hoá |
| LVL-EXP-046: kho bất thường Hydro làm F1 giảm ~60 % (trích LVL-RPT-036) | âm | chưa đọc README gốc |
| CAL CLM-264: pretrain dataset ngoài → fine-tune Hydro +1,4 F1 | dương nhỏ | khác hướng (ngoài → Hydro); nguồn chưa kiểm |
| ALN-EXP-018 | không chạy, không hợp lệ (§4.6) | — |

### 6.2 Khác biệt miền đã đo

| Mặt | Hydro | LineVue | Nguồn |
|---|---|---|---|
| Cỡ sợi | 36–38 px (35–37 px) | 72–78 px | EXP-000 / EXP-016 |
| Cỡ vết (cạnh ngắn box) | 56–130 px | trung vị **27,8 px** | FID-000 §3.5 · RPT-010 |
| Bối cảnh | trong phòng, nền xanh | ngoài trời, robot / thanh đỡ trong khung | LVL-RPT-036 |
| Dạng cáp | sợi tròn | ≥ 3 dạng, nhiều dây bản rộng | Andy 02/11 |
| Lớp | 7 | 4 / 7 trong 25 ảnh | RPT-010 |

### 6.3 Còn thiếu bằng chứng gì để có phép thử chuyển giao hợp lệ
Chỉ làm nếu Andy giữ detector Hydro làm ứng viên (P0-1). Không phải đề xuất thêm EXP.
1. **Cùng tỉ lệ** train / chạy (QĐ 14).
2. **Cùng tiền xử lý vùng cáp** ở cả hai phía: cần mask dải cáp LineVue (EXP-015 hoặc box dải từ GPT / SAM 3) **trước**.
3. **Thước:** 25 ảnh pilot LV-op đã khoá, cùng thước với mốc GPT (E1), báo cả **tỉ lệ box ngoài cáp** (chỉ số đã thất bại ở LVL-038).
4. **Luật dừng đăng ký trước:**
   - box ngoài cáp > 50 %, **hoặc**
   - recall trên 25 ảnh thấp hơn GPT ×2 ở cận trên KTC
   - → **bỏ** detector Hydro khỏi vai trò cold start; chỉ giữ làm ứng viên pretrain cho Stage 2.

---

## 7. Các phần đã hoàn thành và có thể đóng (không làm lại)

| Việc | Căn cứ đóng |
|---|---|
| EXP-000, 010, 012, 016 | DONE, kết luận mô tả, đã dùng |
| EXP-011, 013 | DONE — KHÔNG ĐẠT, đã có hệ quả (bỏ phương pháp; thước → FID-003) |
| EXP-017 | DONE — FAIL cho M2; M1 = cách gọi tên chính. **Đóng nhánh thuộc tính G5** (QĐ 88 đã tạm dừng nhánh cải thiện GPT) |
| FID-007 / FID-014 (bộ lớp, khai báo lớp) | DONE (QĐ 77, 90) |
| T11 / RPT-010 | APPROVED; T11c đã bỏ (QĐ 90) |
| FID-003 phần máy (T3a / T3b / T7 / T8 / T9, T2c) | ĐẠT trên 4.798 ảnh |
| Phép chia Hydro 5-fold (FID-001 v1.2) | khoá |
| Loại Qwen làm bộ tìm vết | LVL 017 / 018 / 021 / 036 / 038 / 054 + CONS-028 F06 |
| EXP-003 phần 2B | đủ để biết 2B chạy được |

---

## 8. Vấn đề còn mở

| Mức | # | Vấn đề | Loại xử lý |
|---|---|---|---|
| **P0** | 1 | QĐ 5 (model nền chỉ khi qua cổng LineVue, zero-shot chạy thật) **mâu thuẫn** CONS-028 F03 / F28 + QĐ 88 (detector Hydro làm nháp ngay) | Andy quyết — không cần thí nghiệm |
| **P0** | 2 | Chưa có số giờ người (thước mục tiêu) | Cần bằng chứng (E2, E3) |
| **P0** | 3 | `_09` / `_14` độc lập một phần, hồ sơ chưa ghi đủ:<br>• Andy đã xem cả 2 video (K22).<br>• ≥ 25 ảnh (24 `_09`, 1 `_14`) đã qua model trong 17 EXP LVL.<br>• 3 ảnh `_09` từng trong train baseline A.<br>• AutoLine EXP-011 dùng 18 ảnh, 8 ảnh trong bộ kiểm mắt.<br>Vai trò F21 / F22 giữ nguyên. | Sửa hồ sơ (sổ tiếp xúc) |
| P1 | 4 | EXP-018 không hợp lệ (§4.6) | Sửa hồ sơ: đánh dấu REJECTED; giữ code dataset làm tham khảo |
| P1 | 5 | "Keep if better on gold" (slide 2) chưa có tập LineVue dùng lặp; `_14` chỉ được mở một lần | Andy quyết khi tới Stage 2 — không chặn bước gần |
| P1 | 6 | GPT tìm vùng chưa đo trên thước hiện hành (25 ảnh pilot) và chưa đo trên Hydro với mẫu đủ | Cần bằng chứng (E1) |
| P1 | 7 | EXP-003 4B INVALID; harness không ghi dòng cho tiến trình crash | Sửa code harness; 4B không cần cho bước gần (Qwen đã loại khỏi vai trò tìm) |
| P1 | 8 | FID-000 v0.7 (mask / OBB) chưa khoá | Sửa hồ sơ trước khi đo khâu G |
| P1 | 9 | RPT-011 còn T2d / T6 / T4 deep (xem tay); T5 cần train | Chỉ cần nếu dùng ảnh tô nền để train; với LineVue zero-shot không chặn |
| P1 | 10 | Licence: LVL ghi model học trên Hydro "CC BY-NC-SA, chỉ nội bộ" vs QĐ 164 "giao Kinectrics" | Andy xác nhận văn bản |
| P2 | 11 | audit.md có 9 kết luận sai; audit_v2 có 2 chỗ quá mức (§2.3) | Sửa hồ sơ: đánh dấu SUPERSEDED |
| P2 | 12 | Quản trị lấn sản phẩm | Giảm hồ sơ (§9.4) |
| P2 | 13 | gpt_audit.md dòng 95–99: số và nguồn khác hồ sơ (§1.4 audit_v2) | GPT tự xem |

---

## 9. Đề xuất bước tiếp theo

### 9.1 Đóng lại, không làm lại
Toàn bộ §7.

### 9.2 Sửa hồ sơ / code, không cần thí nghiệm
Làm khi Andy cho phép sửa tài liệu:
1. EXP-018 → REJECTED (lý do §4.6); giữ `runs/S1/dataset_v2` + code `dataset` làm tham khảo.
2. Ghi sổ tiếp xúc `_09` / `_14` (P0-3).
3. Harness `run_exp` / EXP-003: ghi dòng INVALID khi tiến trình crash.
4. audit.md, audit_v2.md → SUPERSEDED bởi tệp này.
5. FID-000 v0.7: chỉ khi tới khâu G.

### 9.3 Bằng chứng thật sự cần thêm (3 mục, đều nằm trong kế hoạch đã duyệt)

| Mã | Câu hỏi chưa trả lời | Vì sao bắt buộc | Kết quả sẽ quyết định gì | Đã có trong kế hoạch duyệt |
|---|---|---|---|---|
| **E1** | GPT tìm vùng (×1, ×2) trên **25 ảnh pilot LineVue đã khoá**, và trên **Hydro với mẫu đủ** (các nhóm chưa xem) đạt R / P bao nhiêu? | Mốc zero-shot (QĐ 29) chưa có số trên thước hiện hành. Số Hydro hiện chỉ có 20 khung | Chọn nguồn nháp cho lô sửa đầu; trả lời câu hỏi nghiên cứu "VLM cold start" | CONS-028 F05 (N2) · F28 đợt 1 · ~2–8 USD theo đơn giá đã ghi |
| **E2** | Vẽ tay mất bao nhiêu phút / ảnh trên LineVue? | Không có mốc thì không thể nói "−20 %" | Mẫu số của mọi tuyên bố giờ | CONS-028 F25 tập 1 (~10 ảnh) · QĐ 57 / 58 |
| **E3** | Sửa nháp nguồn tốt nhất (từ E1) có nhanh hơn vẽ tay không, và giữ được chỉ số vận hành không? | Đây là câu hỏi sản phẩm; LVL-EXP-005 cho thấy nháp xấu làm **tăng** công 6–8 lần | Bật / không bật "sửa nháp" (F26 / F27) | CONS-028 F25 tập 2 · F26 |

**Phép thử chuyển giao Hydro → LineVue (§6.3)** chỉ thêm nếu Andy chọn giữ detector Hydro ở P0-1.

### 9.4 Thứ tự và điều kiện dừng

| Bước | Việc | Điều kiện dừng / đi tiếp |
|---|---|---|
| 0 | GPT đánh giá báo cáo này; Andy quyết P0-1 | GPT "ĐẠT" + QĐ P0-1 |
| 1 | Sửa hồ sơ §9.2 (mục 1–4) | xong trong 1 phiên; không mở tư vấn mới |
| 2 | E1 (25 ảnh pilot trước, Hydro sau) + E2, chạy song song | **Dừng nhánh GPT nếu:** recall GPT ×2 trên 25 ảnh < 0,2 **và** precision < 0,5 → lô sửa đầu dùng "người vẽ từ đầu" (nhánh NO của slide 1). Mức 0,2 / 0,5 là `PROPOSED`, Andy chốt trước khi chạy. Nếu không thì đi tiếp |
| 3 | Pipeline v0 tối thiểu: đẩy nháp → CVAT → lấy nhãn → log thời gian (chép chọn lọc LVL `cvat_client` theo QĐ 170) | 1 lô giả chạy thông |
| 4 | E3 lô sửa đầu → cổng tạm F26 | **PASS:** cận trên KTC R < −0,20 → bật sửa nháp. **FAIL:** cận dưới R ≥ 0 → Stage 1 vẽ từ đầu, tích nhãn cho Stage 2. Còn lại: INCONCLUSIVE, thêm lô |
| 5 | Stage 1 tích nhãn → khi đủ (F32) train RF-DETR trên nhãn LineVue → Stage 2 | theo F32 / slide 2; `_09` một lần sau khi khoá pipeline v0 (F21 / F22) |

**Hồ sơ cho mỗi bước:** 1 README EXP + 1 mục sổ cái. Không mở phiếu tư vấn cho việc đã nằm trong bảng này.

### 9.5 Quyết định Andy (chỉ những việc chưa được duyệt)
1. **P0-1:** hoà giải QĐ 5 vs QĐ 59 / 88. Giữ hay bỏ detector Hydro làm nguồn cold start?
2. Ngưỡng dừng nhánh GPT ở bước 2 (đề xuất 0,2 / 0,5, `PROPOSED`).
3. Cho sửa hồ sơ §9.2.
4. Licence model học trên Hydro (chỉ cần nếu P0-1 giữ detector Hydro).

---

## 10. Nguồn bằng chứng có thể kiểm tra

**Yêu cầu:**
- `docs/records/source/20261009_james_slides/{1,2,3}.jpg`
- `docs/records/source/20261029_andy_pipeline_autoline_c_co_dieu_kien.md` (QĐ 5)
- `…qd10_chi_hydro_lam_chuan_gold.md` · `…qd29_zero_shot_baseline_chinh.md` · `…qd57_khach_moi_khong_ve_lai.md` · `…qd62_khong_tim_chuyen_gia.md` · `…qd88_tam_dung_gpt_di_tiep_model_nen.md` · `…qd90_bo_t11c_fid007_done.md`
- `docs/records/consultations/ALN-CONS-028_…_ANDY_DUYET.md` (bảng F, dòng 102–190)

**AutoLine:**
- `experiments/ALN-EXP-{000,003,010,011,012,013,015,016,017,018}_*/README.md`
- `runs/ALN-EXP-017/chinh/ket_qua.json` · `runs/ALN-EXP-017/run-20261102t020746z-18f035/RUN_INFO.json`
- `runs/ALN-EXP-011/run-20261031t185116z-1aaae1/` · `runs/ALN-EXP-011/kiem_mat/_nguon.json`
- `runs/ALN-EXP-016/run-20261101t17*/`
- `experiments/ALN-EXP-003_*/results/tong_hop.csv`
- `runs/S1/dataset/INFO.json` · `runs/S1/dataset_v2/{INFO.json,doi_soat.csv}` · `runs/S1/models/thu_do_toc_do/INFO.json` · `scripts/s1_stage0.py`
- `docs/records/reports/ALN-RPT-010_*/README.md` · `runs/ALN-044/cvat/vong1_khoa_20261102_b2.json` · `runs/ALN-044/m1*/ket_qua.json`
- `docs/records/reports/ALN-RPT-011_*/{README.md,ket_qua.json}`
- `docs/records/SO_KE_THUA.md` (dòng 56, 60) · `data/DATASET_TABLE.md` · `configs/gold_registry.yaml`

**LVL (chỉ đọc):**
- `D:\LineVue_Label\experiments\LVL-EXP-{001,002,003,004,005,006,010,011,012,013,014,017,018,021,036,037,038,040,042,054,056}_*/README.md` (§5)

**Báo cáo:**
- [audit.md](audit.md) (nền) · [audit_v2.md](audit_v2.md) (trung gian) · tệp này.

**Đếm tiếp xúc `_09` / `_14`:** regex `new_inspection_(09|14)_unspecified_f\d+_\d+` trên `D:\LineVue_Label\experiments\**\*.{json,jsonl,txt,csv,md}` và `runs/ALN-EXP-011/**` (phiên 14). Đây là cận dưới.

**TRẠNG THÁI: GỬI GPT ĐÁNH GIÁ — KHÔNG TỰ CHUYỂN SANG BƯỚC TIẾP — KHÔNG CHẠY EXP MỚI.**
