# ALN-EXP-071 — Cặp dễ nhầm SPACED strand ↔ BENT strand: đặc trưng hình học phân biệt (QĐ 225 điểm 7)
ID: ALN-EXP-071 | Version: v0.2 | Status: APPROVED (QĐ 229 — Andy "ok", phiên 34) · ĐÃ CHẠY 10/11 — TÁCH ĐƯỢC (V0) | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 222 / 223 / 225 · [EXP-067 §0 danh mục](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) · [EXP-070](../ALN-EXP-070_20261110_LOP_HINH_DANG/README.md) (đặc trưng hình học) · tiêu chuẩn `configs/tieu_chuan_ky_thuat.yaml` T2-06 / T2-07 | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-071/`
Loại: **đo + thống kê offline** — không đổi vận hành, không sửa nhãn | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **KHÔNG** (mask dải cáp Hydro bằng màu nền xanh, như EXP-067) · 0 USD (QĐ 201)
Backlog: **ALN-242** · Phụ thuộc: **EXP-070** (code đặc trưng hình học đường khe / sợi)

## 1. Mục tiêu
Lời Andy (QĐ 225 điểm 7, phiên 34): *"đặc biệt phải có bộ đặc trưng khác biệt mà kể cả chuyên gia hydro cũng lần misunderstood là space strand và bent strand…"*.

**Câu hỏi:** đặc trưng hình học nào tách **spaced strand** (khe giữa 2 sợi mở rộng, sợi vẫn thẳng theo đường xoắn) với **bent strand** (sợi cong khỏi đường xoắn) — mạnh tới đâu, và vết nào nằm ở **vùng chồng lấn** (đặc trưng ở giữa hai lớp)?
**Đầu ra:** dòng "spaced ↔ bent" trong BẢNG CẶP DỄ NHẦM của tiêu chuẩn (đặc trưng tách · AUC · ngưỡng mô tả · ca chồng lấn) + tấm kiểm ca chồng lấn cho Andy xem.

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu**
- **Hydro** ALN-DS-002 `cable_1|2|3.json`: spaced strand 1.309 box / **81 vết** (943 light · 366 important) · bent strand 163 box / **15 vết** (147 light · 16 important). ≤ 3 khung / anomaly_id (seed 20261110), thống kê theo VẾT. Tin nhãn chuyên gia (QĐ 223).
- **LineVue:** không có box spaced / bent (Andy1011 spaced 2 ảnh, không box) → chỉ mô tả 2 ảnh nếu EXP-070 tìm được vị trí; không dùng chọn ngưỡng.
- Bỏ E3 / Q4 · không nhãn / số LineVue v1.5 (QĐ 92). **Gold Hydro chưa chia (ALN-025) → chỉ mô tả + AUC, KHÔNG chốt ngưỡng.**

**Cách làm**
1. Chuẩn bị khung như EXP-067 (mask dải màu nền xanh → chuyển vị cho cáp dọc → bóng T1-15 bản hiện hành, ghi phiên bản). Sợi 33 px (TẠM).
2. Trong box (nới 0,5 sợi): đặc trưng hình học **từ EXP-070** (đường khe theo từng hàng, bề rộng khe, bề rộng sợi, độ cong đường khe, sợi lòi ngoài mask).
3. Thêm 3 đặc trưng riêng cặp này:
   - **Hướng lệch:** góc đường khe trong box so với góc xoắn nền của cùng khung (spaced kỳ vọng ≈ song song; bent kỳ vọng lệch).
   - **Khe hai bên đổi ngược nhau:** tương quan giữa thay đổi bề rộng khe trái và khe phải của cùng sợi dọc theo sợi (bent: một bên hẹp lại khi bên kia rộng ra → tương quan âm; spaced: một khe rộng, khe kế không đổi).
   - **Độ dài vùng biến dạng:** chiều dài (sợi) đoạn có khe / độ cong lệch nền vượt 2 × MAD nền.
4. Gộp theo vết (trung vị các khung). AUC spaced ↔ bent cho từng đặc trưng, KTC 95 % bootstrap theo vết (2.000 lần); ngưỡng Youden **chỉ để mô tả**.
5. **Ca chồng lấn:** vết có điểm tổng hợp (hồi quy logistic 2–3 đặc trưng mạnh nhất, leave-one-vết-out) nằm trong [0,35; 0,65] **hoặc** bị xếp ngược lớp → danh sách + tấm kiểm (box chuyên gia xanh, đường khe máy đo đỏ). Ghi rõ: **chỉ là "mô tả chồng lấn"** — KHÔNG sửa nhãn chuyên gia (QĐ 223 tin chuyên gia).
6. Phụ: AUC theo mức (light / important) trong từng lớp — mô tả.

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **TÁCH ĐƯỢC** | ≥ 1 đặc trưng AUC ≥ 0,80, cận dưới KTC 95 % > 0,70 |
| **TÁCH MỘT PHẦN** | AUC tốt nhất 0,65–0,80 hoặc KTC cận dưới ≤ 0,70 → ghi đặc trưng + tỉ lệ chồng lấn, ca chồng lấn đưa người xem |
| **KHÔNG TÁCH** | mọi đặc trưng AUC < 0,65 → ghi "cần thông tin khác" (nhiều khung liên tiếp / 3D), không đưa ngưỡng |

**Giới hạn biết trước:** bent chỉ 15 vết (16 khung important) → KTC rộng · sợi Hydro 33 px TẠM · đặc trưng hình học phụ thuộc chất lượng dò khe EXP-070 · 2D không thấy chiều sâu (sợi bật ra ngoài mặt phẳng) · không có mẫu LineVue → thẻ dựng từ Hydro.

## 3. Cách chạy
Code viết SAU khi Andy duyệt (và sau EXP-070). Dự kiến: `python experiments/ALN-EXP-071_20261110_CAP_SPACED_BENT/cap_spaced_bent.py` → `runs/ALN-EXP-071/ket_qua.json` + `figs/tam_kiem_chong_lan.png`. Ảnh ALN-DS-002; seed 20261110; CPU, 0 USD.

## 4. Kết quả (phiên 34, 10/11 — ĐÃ CHẠY, V0)
Code: [cap_spaced_bent.py](cap_spaced_bent.py) (test `tests/test_exp071.py` 3 xanh). **Dùng lại số đo EXP-070** (G1–G8 + đối chứng, QĐ 227); chỉ dò lại khe trên crop vùng box để có nhãn đường khe cho 3 đặc trưng mới (H1 hướng lệch · H2 tương quan khoảng khe trái ↔ phải · H3 dài vùng biến dạng — công thức ở docstring). 2 tiến trình CPU, 0 USD. Số: `runs/ALN-EXP-071/ket_qua.json`.

**EDA (QĐ 227):** 275 khung · spaced **81 vết** / 234 box (31 vết chỉ nằm ở khung một lớp) · bent **15 vết** / 44 box (5 vết khung một lớp). **4 anomaly_id chuyên gia gán CẢ spaced lẫn bent** cho cùng vết: C1:032_00 (bent 22 / spaced 23 box) · C2:057_00 · C3:105_00 · C3:106_00 → thống kê theo khoá (vết, lớp). (Toàn Hydro: 37 / 193 anomaly_id mang ≥ 2 lớp — đa số spaced + welded / broken / crushed.)

**AUC spaced ↔ bent theo vết (15 bent / 81 spaced; > 0,5 = bent cao hơn)** — [auc_cap.png](figs/auc_cap.png):
| Đặc trưng | AUC [KTC 95 %] | Mạnh (quy đổi) · cận dưới | Ý nghĩa |
|---|---|---|---|
| **G4 đáy khe tối** | **0,16 [0,07–0,28]** | **0,84 · 0,72** | spaced lộ lõi tối giữa sợi; bent không |
| **G5 khe không đều** | **0,80 [0,69–0,90]** | 0,80 · 0,69 | bent: khoảng khe đổi dọc sợi |
| G6 khoảng khe trung vị | 0,20 [0,05–0,37] | 0,80 · 0,63 | spaced khe rộng hơn |
| G1_p90 lệch góc | 0,74 [0,62–0,85] | 0,74 · 0,62 | bent lệch hướng xoắn |
| H1 hướng lệch (mới) | 0,70 [0,56–0,83] | 0,70 · 0,56 | — |
| G2 · G7 · G1 · G3 | 0,67 · 0,64 · 0,62 · 0,61 | < 0,70 | yếu |
| H2 tương quan trái ↔ phải (mới) | 0,59 [0,40–0,76] | yếu | kỳ vọng "bent âm" không rõ trên ảnh thật |
| H3 dài biến dạng (mới) · G7b · G8 | 0,57 · 0,53 · 0,45 | — | không tách |
**Điểm tổng hợp** logistic G4 + G5 + G6, leave-one-vết-out: **AUC 0,87** (15 / 81).
**Chỉ khung MỘT lớp** (5 bent / 31 spaced, chỉ tham khảo): G4 0,08 (= 0,92) · G5 0,84 · G3 0,78 · H2 0,79 — cùng chiều.
**Kiểm nghi ngờ AUC 1,00 của bent ↔ sợi lành (EXP-070):** trên khung một lớp (10 vết) G3 0,90 · G5 0,87 · G1_p90 0,80 (mọi khung: 0,99 · 0,96 · 0,85) → **giảm nhưng vẫn mạnh**: tín hiệu bent là thật, AUC 1,00 phần do mẫu nhỏ + khung nhiều lớp.

**Ca chồng lấn / xếp ngược:** **27 / 96 vết (28 %)** có điểm ∈ [0,35; 0,65] hoặc bị xếp ngược lớp — 22 spaced (nhiều nhất C2:057_00 0,99 · C3:084_00 0,87 · C1:021_00 0,80) + 5 bent (C1:036_00 0,12 · C2:077_00 0,28). **3 / 4 anomaly_id chuyên gia gán cả 2 lớp nằm trong danh sách này** (C1:032_00 · C3:105_00 · C3:106_00) → vùng chồng lấn máy thấy trùng chỗ chuyên gia phân vân. Tấm kiểm: [tam_kiem_chong_lan.png](figs/tam_kiem_chong_lan.png) — **chỉ mô tả, KHÔNG sửa nhãn chuyên gia** (QĐ 223).

![AUC cặp](figs/auc_cap.png)
![chồng lấn](figs/tam_kiem_chong_lan.png)

## 5. Kết luận — **TÁCH ĐƯỢC** (theo tiêu chí §2: G4 AUC 0,84, cận dưới 0,72 > 0,70) · V0, chỉ Hydro, KHÔNG chốt ngưỡng
1. **spaced ↔ bent tách bằng ĐÁY KHE TỐI (G4)** + **độ ĐỀU khoảng khe (G5)** + khoảng khe (G6) — điểm tổng hợp 0,87. Khớp luật H-01 (REF-015): spaced = khe mở song song (lộ lõi tối, khe rộng đều); bent = sợi cong (khe đổi dọc sợi).
2. **28 % vết vẫn chồng lấn** — trùng 3 / 4 vết chuyên gia gán cả 2 lớp → đây là vùng "người cũng nhầm"; đề xuất: ca chồng lấn → gắn cờ "spaced / bent — người xem" thay vì máy tự chọn lớp.
3. 3 đặc trưng mới (H1–H3) **không thêm được** gì đáng kể so G4 / G5 (H2 tương quan trái ↔ phải yếu trên ảnh thật).
4. Giới hạn: bent 15 vết (KTC rộng) · sợi Hydro 33 px TẠM — ô cáp sợi nhỏ (C2:061 · C3:109 · C3:094) dò khe dày đặc sai chu kỳ → G3 / G5 / G6 lệch · gold chưa chia (ALN-025) → ngưỡng chỉ mô tả · LineVue không có mẫu.

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — QĐ 225 điểm 7, danh mục EXP-067 §0 |
| v0.2 | 2026-11-10 | APPROVED QĐ 229 → chạy (dùng lại EXP-070): §4 kết quả + §5 TÁCH ĐƯỢC (G4 0,84) · 28 % chồng lấn · 4 anomaly_id 2 lớp |
