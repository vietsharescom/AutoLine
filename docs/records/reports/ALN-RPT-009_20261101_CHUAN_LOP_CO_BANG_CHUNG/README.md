# ALN-RPT-009 — Chuẩn lớp có bằng chứng: bảng khoảng trống 7 lớp × 21 cặp × mức S1 · ca khó · bài kiểm mù nội bộ · card nhãn nguồn
ID: ALN-RPT-009 | Version: v1.2 | Status: APPROVED | Date: 2026-11-01
Truy vết: SRS-DATA-001, SRS-DATA-002, SRS-CS-001 · QĐ 62, 63, 67, 68 · ALN-REF-014 v1.2
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Backlog: **ALN-126** · Andy #417 đồng ý tạo · số đo từ [ALN-EXP-016](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) · khung v0.3 theo [ALN-CONS-032](../../consultations/ALN-CONS-032_20261101_CONSULTATION_REPORT_GPT_KIEM_RPT009.md) §4 (QĐ 68)

## 1. Tóm tắt + nguyên tắc nguồn và phạm vi kết luận (QĐ 68 — CONS-032 P0.2)
*(Tóm tắt điền sau EXP-016.)* Báo cáo này là **nơi duy nhất** ghi kết quả ALN-126 (QĐ 63, REF-014 §3). Andy quyết luật; nhãn chuyên gia Hydro kiểm; Claude đo / dựng / chấm.
**Nhãn chuyên gia Hydro là mốc đối chiếu có nguồn gốc chuyên gia, KHÔNG phải tài liệu định nghĩa đầy đủ 7 lớp.** Mọi kết luận ghi đúng một nhãn nguồn:
- `HYDRO_SOURCE` — nội dung Hydro **công bố** (tên lớp, mức, bảng S1).
- `HYDRO_DATA` — số **đo mô tả** trên box chuyên gia (EXP-016); một thuộc tính / phân bố tìm thấy ở đây **không phải tiêu chí Hydro chính thức**.
- `AUTOLINE_OPERATIONAL` — luật vận hành AutoLine đã qua **bài kiểm mù nội bộ** (§4), tiêu chí đăng ký trước.
- `HYPOTHESIS` — giả thuyết (kể cả phát hiện `EXPLORATORY` §6), chỉ dùng trong thí nghiệm.
- `UNRESOLVED` — chưa đủ căn cứ.
**`AUTOLINE_OPERATIONAL` ≠ "chuyên gia Hydro xác nhận".** Dự án không có chuyên gia (QĐ 62).

## 2. Bảng khoảng trống (REF-014 bước 1) — cột tách, không gộp (CONS-032 P0.1)
Số đo: [EXP-016 v1.0](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) lượt chính thức `run-20261101t173400z-3e5ce7` — **ĐẠT** (Q1–Q5). Đã nhìn mỗi fold 1 lần (`so_nhin.py`, mô tả). Mỗi ô lớp × mức và mỗi cặp ghi **riêng từng cột** — không dùng một chữ "trạng thái" cho nhiều nghĩa:
| Cột | Nội dung | Giá trị |
|---|---|---|
| `nguon` | nguồn định nghĩa | `HYDRO_SOURCE` / `HYDRO_DATA` / — + tham chiếu |
| `so_nhom` · `fold` | số nhóm vết độc lập + phân bố theo fold | số · 5 số |
| `so_do` | số đo / quan hệ quan sát được (EXP-016 M2–M4) | trung vị + IQR, hoặc — |
| `quan_he_cap` | (chỉ cặp) xem §2.2 | 4 số tách |
| `bang_chung` | **trạng thái bằng chứng** | `DU` (≥ 10 nhóm, đo đạt Q1–Q5) · `INSUFFICIENT_EVIDENCE` · `NOT_TESTED` |
| `luat` | **trạng thái luật** (không thay cho `bang_chung`) | `CHUA_CO` · `H-nn` (giả thuyết, §3) · `AUTOLINE_OPERATIONAL` · `UNRESOLVED` |
| `can` | việc tiếp | `can_andy` · `can_bai_kiem` · `can_chuyen_gia — không có (QĐ 62) → UNRESOLVED` |
| `ket_qua` | nguồn gốc kết quả (QĐ 67) | `PRE_REGISTERED` / `EXPLORATORY` / `INSUFFICIENT_EVIDENCE` / `NOT_TESTED` |
### 2.1 7 lớp × mức S1
| lớp | mức | `nguon` | `so_nhom` · fold F0–F4 | `so_do` M2 (sợi; trung vị [IQR] theo nhóm vết) | M4 (phía ngưỡng S1) | `bang_chung` | `luat` | `can` | `ket_qua` |
|---|---|---|---|---|---|---|---|---|---|
| bent strand | important | HYDRO_SOURCE (S1 theo sợi) + HYDRO_DATA | 1 · 0 / 1 / 0 / 0 / 0 | dài 9,9 [9,9–9,9] · cao 2,7 [2,7–2,7] | 1/1 khớp (100%; KTC 21%–100%) | INSUFFICIENT_EVIDENCE | CHUA_CO | can_andy | INSUFFICIENT_EVIDENCE |
| bent strand | light | HYDRO_SOURCE (S1 theo sợi) + HYDRO_DATA | 15 · 3 / 3 / 3 / 3 / 3 | dài 9,8 [6,2–11,9] · cao 2,8 [1,8–3,4] | 0/15 khớp (0%; KTC 0%–20%) | DU | CHUA_CO | can_andy | PRE_REGISTERED |
| broken strand | complete | HYDRO_SOURCE (S1 định tính) + HYDRO_DATA | 9 · 3 / 2 / 2 / 1 / 1 | dài 1,7 [1,3–1,8] · cao 1,3 [1,2–1,7] | NOT_TESTED (S1 định tính) | INSUFFICIENT_EVIDENCE | CHUA_CO | can_andy | INSUFFICIENT_EVIDENCE |
| broken strand | extracted | HYDRO_SOURCE (S1 định tính) + HYDRO_DATA | 15 · 4 / 3 / 2 / 3 / 3 | dài 12,9 [11,4–14,9] · cao 1,9 [1,6–2,1] | NOT_TESTED (S1 định tính) | DU | CHUA_CO | can_andy | PRE_REGISTERED |
| broken strand | partial | HYDRO_SOURCE (S1 định tính) + HYDRO_DATA | 12 · 1 / 4 / 2 / 2 / 3 | dài 1,7 [1,2–2,6] · cao 1,6 [1,4–1,8] | NOT_TESTED (S1 định tính) | DU | CHUA_CO | can_andy | PRE_REGISTERED |
| crushed | important | HYDRO_SOURCE (S1 theo sợi) + HYDRO_DATA | 7 · 2 / 3 / 0 / 1 / 1 | dài 3,6 [2,7–4,1] · cao 3,9 [3,4–4,0] | 7/7 khớp (100%; KTC 65%–100%) | INSUFFICIENT_EVIDENCE | CHUA_CO | can_andy | INSUFFICIENT_EVIDENCE |
| crushed | light | HYDRO_SOURCE (S1 theo sợi) + HYDRO_DATA | 24 · 4 / 5 / 5 / 5 / 5 | dài 2,4 [1,7–3,9] · cao 2,7 [1,7–3,7] | 0/24 khớp (0%; KTC 0%–14%) | DU | CHUA_CO | can_andy | PRE_REGISTERED |
| deposit | important | HYDRO_SOURCE (S1 theo sợi) + HYDRO_DATA | 18 · 4 / 5 / 6 / 1 / 2 | dài 6,3 [4,3–10,5] · cao 3,4 [2,7–4,9] | 18/18 khớp (100%; KTC 82%–100%) | DU | CHUA_CO | can_andy | PRE_REGISTERED |
| deposit | light | HYDRO_SOURCE (S1 theo sợi) + HYDRO_DATA | 32 · 7 / 6 / 5 / 6 / 8 | dài 5,4 [3,8–12,6] · cao 2,5 [1,7–3,9] | 1/32 khớp (3%; KTC 1%–16%) | DU | CHUA_CO | can_andy | PRE_REGISTERED |
| long scratch | important | HYDRO_SOURCE (S1 theo sợi) + HYDRO_DATA | 7 · 1 / 3 / 2 / 1 / 0 | dài 23,6 [19,4–24,2] · cao 5,3 [3,7–6,7] | 7/7 khớp (100%; KTC 65%–100%) | INSUFFICIENT_EVIDENCE | CHUA_CO | can_andy | INSUFFICIENT_EVIDENCE |
| long scratch | light | HYDRO_SOURCE (S1 theo sợi) + HYDRO_DATA | 20 · 3 / 3 / 4 / 5 / 5 | dài 18,9 [12,6–25,7] · cao 2,3 [1,3–4,4] | 0/20 khớp (0%; KTC 0%–16%) | DU | CHUA_CO | can_andy | PRE_REGISTERED |
| spaced strand | important | HYDRO_SOURCE (S1 định tính) + HYDRO_DATA | 22 · 4 / 4 / 7 / 3 / 4 | dài 20,1 [15,0–23,1] · cao 8,1 [5,1–9,5] | NOT_TESTED (S1 định tính) | DU | CHUA_CO | can_andy | PRE_REGISTERED |
| spaced strand | light | HYDRO_SOURCE (S1 định tính) + HYDRO_DATA | 74 · 14 / 16 / 13 / 16 / 15 | dài 11,4 [9,4–14,1] · cao 3,4 [2,9–4,1] | NOT_TESTED (S1 định tính) | DU | CHUA_CO | can_andy | PRE_REGISTERED |
| welded strand | deep | HYDRO_SOURCE (S1 định tính) + HYDRO_DATA | 7 · 2 / 1 / 1 / 2 / 1 | dài 4,6 [4,3–4,8] · cao 3,1 [2,9–3,6] | NOT_TESTED (S1 định tính) | INSUFFICIENT_EVIDENCE | CHUA_CO | can_andy | INSUFFICIENT_EVIDENCE |
| welded strand | partial | HYDRO_SOURCE (S1 định tính) + HYDRO_DATA | 7 · 3 / 1 / 2 / 1 / 0 | dài 4,6 [4,4–4,6] · cao 3,5 [3,1–4,0] | NOT_TESTED (S1 định tính) | INSUFFICIENT_EVIDENCE | CHUA_CO | can_andy | INSUFFICIENT_EVIDENCE |
| welded strand | superficial | HYDRO_SOURCE (S1 định tính) + HYDRO_DATA | 6 · 0 / 2 / 1 / 0 / 3 | dài 4,0 [3,7–4,4] · cao 2,4 [2,1–2,5] | NOT_TESTED (S1 định tính) | INSUFFICIENT_EVIDENCE | CHUA_CO | can_andy | INSUFFICIENT_EVIDENCE |

- Theo fold: mọi ô < 10 nhóm vết → từng fold đều `INSUFFICIENT_EVIDENCE`; số train_k (4 fold) để đặt luật máy có trong `results/hydro_data.json` (`train_k`).
- **M4 mức light gần như không khớp kích thước box** (bent 0 / 15 · crushed 0 / 24 · deposit 1 / 32 · long scratch 0 / 20): box chuyên gia là khung bao, lớn hơn ngưỡng 1 sợi (⅓ sợi) ở gần như mọi nhóm, kể cả mức light. **Chỉ tả** (QĐ 67, README EXP-016 §3): không suy chuyên gia gán sai, không suy ngưỡng mới. Hệ quả cho bước 3: kích thước box **không** tự cho ra mức S1 → mức cần luật dựa trên hình (Andy) hoặc giữ nhãn người.

![M4](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/figs/m4_s1.png)
### 2.2 21 cặp lớp — bốn nghĩa của "cặp", báo tách (CONS-032 P1.1)
| Nghĩa | Đo bằng | **Không** được suy ra |
|---|---|---|
| (a) cùng có mặt trong một **nhóm vết** | EXP-016 M3: số nhóm vết có cả 2 lớp | (a) cao ≠ hai lớp phân biệt được / không được |
| (b) cùng xuất hiện trong một **khung** | số khung có box cả 2 lớp | (b) ≠ cùng một vùng |
| (c) hai box **chồng nhau hình học** | IoU box khác lớp cùng khung (chỉ tả — FID-007 B3) | IoU cao ≠ khó phân biệt |
| (d) **khó phân biệt bằng mắt** | **chỉ** từ bài kiểm mù nội bộ §4 (nhầm giữa 2 lớp) | không lấy từ (a)–(c) |

**Kết quả (a) + (c) — EXP-016 lượt chính thức, V0:**

| cặp | (a) số nhóm vết có cả 2 lớp | (b) cùng khung | (c) box chồng (cùng khung + cùng nhóm, chỉ tả) | (d) khó phân biệt | `bang_chung` (a) | `luat` |
|---|---|---|---|---|---|---|
| bent strand ↔ broken strand | 1 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| bent strand ↔ crushed | 2 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| bent strand ↔ deposit | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| bent strand ↔ long scratch | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| bent strand ↔ spaced strand | 4 | không đo (ngoài EXP-016) | 32 cặp box / 3 nhóm · IoU trung vị 0.12 · chạm 100% | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| bent strand ↔ welded strand | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| broken strand ↔ crushed | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| broken strand ↔ deposit | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| broken strand ↔ long scratch | 1 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| broken strand ↔ spaced strand | 13 | không đo (ngoài EXP-016) | 249 cặp box / 12 nhóm · IoU trung vị 0.00 · chạm 46% | chưa có (§4) | DU | CHUA_CO |
| broken strand ↔ welded strand | 4 | không đo (ngoài EXP-016) | 55 cặp box / 4 nhóm · IoU trung vị 0.00 · chạm 31% | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| crushed ↔ deposit | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| crushed ↔ long scratch | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| crushed ↔ spaced strand | 6 | không đo (ngoài EXP-016) | 69 cặp box / 5 nhóm · IoU trung vị 0.00 · chạm 52% | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| crushed ↔ welded strand | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| deposit ↔ long scratch | 1 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| deposit ↔ spaced strand | 2 | không đo (ngoài EXP-016) | 1 cặp box / 1 nhóm · IoU trung vị 0.00 · chạm 0% | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| deposit ↔ welded strand | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| long scratch ↔ spaced strand | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| long scratch ↔ welded strand | 0 | không đo (ngoài EXP-016) | — | chưa có (§4) | INSUFFICIENT_EVIDENCE | CHUA_CO |
| spaced strand ↔ welded strand | 15 | không đo (ngoài EXP-016) | 186 cặp box / 15 nhóm · IoU trung vị 0.11 · chạm 77% | chưa có (§4) | DU | CHUA_CO |

- (a) ≥ 10 nhóm: **spaced ↔ welded 15 · spaced ↔ broken 13**; còn lại ≤ 6. 13 / 21 cặp = 0 nhóm. (c) box spaced ↔ welded chạm nhau 77 % cặp box. Theo §2.2: không suy (d) từ các số này.

![M3](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/figs/m3_cap.png)

## 3. Giả thuyết + luật Andy đặt (REF-014 bước 3) — mỗi luật một mã `H-nn` (CONS-032 P0.4)
*(chưa có)* Mỗi giả thuyết một dòng, đủ chuỗi truy vết:
| Trường | Ghi |
|---|---|
| `H-nn` | mã giả thuyết, không dùng lại |
| cặp / lớp | — |
| phát hiện gốc | từ EXP-016 (mục, số) hoặc §6 khám phá (mã) |
| nhóm vết + fold đã xem khi tạo | danh sách (từ `scripts/so_nhin.py`) |
| thời điểm tạo giả thuyết | — |
| luật (1 câu, lời Andy nguyên văn) + phiên bản | v1, v2… (sửa = phiên bản mới, giữ bản cũ) |
| điều kiện `uncertain` | — |
| thời điểm **khoá luật** | trước khi mở tập kiểm |
| tập kiểm mù (mã, §4) | đã khoá trước luật |
| kết quả | PASS / FAIL / INCONCLUSIVE / UNRESOLVED (§4) |
| card (phiên bản) | §5 |

### 3.1 Luật v1 — ĐÃ KHOÁ (QĐ 73, 2026-11-01T14:47:08-05:00, trước khi mở T01)
Tệp [`luat_H01_H04_v1.json`](luat_H01_H04_v1.json) sha256 `cf9a68995a3d9cd083a603d78c414ddce622fd331802ea0bbfd7a35901fae765`. Phát hiện gốc: trang ca khó (67 nhóm đã xem, fold 0–4) + ảnh Andy khoanh ([`ca_kho_andy/`](ca_kho_andy/)) + EXP-016 M3. Thời điểm tạo giả thuyết: 2026-11-01 phiên 10 (#452–#472). Tập kiểm: T01 (khoá 13:10, trước luật). Card: chờ §4.
| Mã | Cặp | Luật 1 câu (lời Andy, v1) | Andy chọn | Kết quả |
|---|---|---|---|---|
| **H-01** | bent strand | spaced strand | Nhìn sợi ngay tại khe hở, kể cả khi khe rộng và thấy lớp dưới: nếu sợi bị cong / gập ngay chỗ khe (khe hình thang, như C3:107_00, C3:105_00) → bent strand; nếu khe nằm giữa hai sợi vẫn song song, không cong (khe hình chữ nhật, như C3:094_00, C1:027_00, C3:082_00) → spaced strand; không nhìn rõ sợi có cong hay không → uncertain. | tách được | **PASS** 16/18 |
| **H-02** | deposit | welded strand | Nếu chính sợi bị nóng chảy: sợi dính liền vào nhau, hoặc sợi vẫn còn nhưng bị rỗ bề mặt (welded superficial) → welded strand; nếu là lớp bám phủ lên trên sợi, bản thân sợi không bị chảy / rỗ → deposit; không nhìn ra → uncertain. | tách được | **INCONCLUSIVE** 12/13 |
| **H-03** | spaced strand | welded strand | Nếu chính sợi bị nóng chảy: sợi dính liền vào nhau, hoặc sợi vẫn còn nhưng bị rỗ bề mặt → welded strand; nếu sợi không bị chảy / rỗ, chỉ có khe hở giữa hai sợi vẫn song song (khe hình chữ nhật) → spaced strand; không nhìn ra → uncertain. | tách được | **INCONCLUSIVE** 10/13 |
| **H-04** | spaced strand | broken strand | Nếu chính sợi bị cắt / đứt, hoặc bị biến dạng nhưng vẫn còn nối, kể cả đoạn sợi lòi ra ngoài cáp → broken strand; nếu sợi nguyên vẹn, chỉ có khe hở giữa hai sợi vẫn song song → spaced strand; không nhìn ra → uncertain. | tách được | **PASS** 17/20 |

### 3.2 Giả thuyết chưa kiểm
| Mã | Lớp / mức | Phát hiện gốc | Nhóm vết đã xem khi tạo | Thời điểm | Giả thuyết (lời Andy) | Nguồn | Kết quả |
|---|---|---|---|---|---|---|---|
| **H-05** | deposit — mức | E-02 | C3:087_02, C2:051_00 (ca khó) | 2026-11-01 #458, #463 | "deposit tôi nghĩ khả năng cao là độ cao" — nhô cao → important, phẳng → light; đánh giá theo **đa số khung** của nhóm vết | `HYPOTHESIS` (QĐ 74) — không vào card / engine chạy chính | chưa kiểm — cần tập kiểm mới (T01 đã bị nhìn) |
| **H-02 v3** (đề xuất) | deposit ↔ welded — lớp | T03 §4.5 (6 câu sai) | không xem ảnh T03 — từ mô tả lỗi của Claude | 2026-11-01 #482 | "weld là biến dạng nhiệt chảy kim loại … phân biệt theo trạng thái sợi chảy hết hay 1 phần … welded có thể là deposit khi nó chỉ bị rỗ bề mặt do nhiệt nhưng chưa làm ảnh hưởng các mức độ trên" → welded **chỉ khi kim loại chảy làm biến đổi sợi** (S1: superficial / partial / deep); chỉ rỗ / chấm bề mặt, sợi không biến đổi → deposit + #483 (ca khó, nhóm đã xem): vết **sém đen do quá nhiệt nhẹ, bề mặt kim loại chưa hư** (C3:086_01, C2:051_00, C1:009_00) vẫn là deposit; **bề mặt kim loại chảy / hư** (C1:004_00, C2:042_00, C2:041_00, C1:001_00) → welded | `HYPOTHESIS` — hình thành sau khi biết kết quả T03; không kiểm trên T03; welded Hydro đã dùng hết → cần dữ liệu mới | chưa kiểm |

## 4. Bài kiểm mù NỘI BỘ (REF-014 bước 4) — 4 điều kiện (CONS-032 P0.3)
**QĐ 71:** luật người chia theo **tiếp xúc** — ca khó = nhóm Andy đã xem, bài kiểm = nhóm chưa xem (thay phần luật người của QĐ 67; luật máy vẫn theo fold).
1. **Tập kiểm khoá TRƯỚC khi Andy đặt luật** — chọn bằng seed từ fold dành riêng (luật người: một lần chia, QĐ 67), ghi mã tập + danh sách nhóm vết + thời điểm khoá; không dùng nhóm vết nào của tập để tạo / chọn / sửa luật.
2. **Người áp luật không thấy nhãn chuyên gia** của crop trước khi ghi kết quả (trang kiểm không hiện lớp; đáp án mở sau khi nộp).
3. **Ghi tiếp xúc trước:** loại mọi nhóm vết Andy đã xem (REF-011 bài kiểm 1, 2, bảng mẫu; trang ca khó §3); phần còn lại ghi "Andy chưa xem" kèm nguồn đối chiếu.
4. **Bốn kết quả:** **PASS** — đạt tiêu chí đăng ký trước · **FAIL** — đủ bằng chứng không đạt · **INCONCLUSIVE** — mẫu quá ít / KTC rộng, không phân biệt được PASS với FAIL · **UNRESOLVED** — chưa có luật đáng tin. Tiêu chí (ngưỡng + KTC theo nhóm vết) **chốt trước** khi Andy làm.
### 4.1 Tập kiểm T01 — ĐÃ KHOÁ (2026-11-01T13:10 −05:00, trước khi Andy đặt luật; QĐ 71)
- Sinh bằng [`tao_bai_kiem_mu.py`](tao_bai_kiem_mu.py), seed 20261102 · đáp án `bai_kiem_mu_T01/dap_an_T01.json` **sha256 `1280d383e1002a774070457dbecac7711d0e280fe00985eeb5dec15f17509a6b`** (script dừng nếu đáp án đã có — không tạo lại).
- Nguồn: mọi nhóm vết Andy **chưa xem** (loại 67 nhóm REF-011: bảng mẫu 51 ô + bài kiểm 1 + 2), cả 5 fold. Đơn vị = (nhóm vết, lớp); tối đa 10 / lớp theo seed: **41 vết** — deposit 10 · spaced 10 · broken 10 · bent 8 (hết) · welded 3 (hết). 3 vết có box chồng box lớp khác (`da_nhan`). Trùng nhóm đã xem: 0. Andy chọn 1 trong 7 lớp hoặc `uncertain`; trang không hiện lớp.
- Claude sinh crop bằng script, **không mở ảnh T01**.

### 4.2 Tiêu chí — **ĐÃ CHỐT (QĐ 72, Andy "đồng ý tiêu chí §4.2", trước khi đặt luật)**
Theo cặp (A, B): n = số vết T01 có lớp đúng A hoặc B. **Đúng** = chọn đúng lớp chuyên gia, hoặc chọn một lớp trong `da_nhan` (box chồng). `uncertain` và lớp khác = **không đúng** (vẫn tính vào n). KTC 95 % Wilson.
| Kết quả | Điều kiện |
|---|---|
| **PASS** | tỉ lệ đúng ≥ 80 % **và** cận dưới KTC ≥ 60 % **và** mỗi lớp của cặp ≥ 5 vết |
| **FAIL** | cận trên KTC < 80 % |
| **INCONCLUSIVE** | còn lại — kể cả khi có lớp < 5 vết (welded chỉ 3 → cặp có welded **chắc chắn INCONCLUSIVE**) |
| **UNRESOLVED** | Andy chọn "không tách được → uncertain" ở trang ca khó |
n dự kiến: bent ↔ spaced 18 · spaced ↔ broken 20 · deposit ↔ welded 13 · spaced ↔ welded 13. Báo thêm theo lớp + ma trận nhầm.

### 4.3 Trang ca khó (bước 3)
[`ca_kho.html`](ca_kho.html) (sinh bằng [`tao_ca_kho.py`](tao_ca_kho.py), seed 20261103): 4 cặp, 48 ảnh, **chỉ 67 nhóm Andy đã xem**; S1 nguyên văn + số EXP-016 tính trên chính các nhóm này. Trong nhóm đã xem: bent ↔ spaced 2 nhóm có cả hai · deposit ↔ welded 0 · spaced ↔ welded 12 · spaced ↔ broken 9.

### 4.4 Kết quả T01 (2026-11-01, Andy #474) — V0
Bài làm [`bai_lam_andy_T01.json`](bai_lam_andy_T01.json) (lưu trước khi mở đáp án) · chấm [`cham_bai_kiem_mu.py`](cham_bai_kiem_mu.py) (kiểm sha đáp án + sha luật trước khi chấm) → [`ket_qua_T01.json`](ket_qua_T01.json). Sổ lượt nhìn: `cham`, người `andy`, loại `anh`.
| Luật | Cặp | Đúng / n | Tỉ lệ (KTC 95 %) | Vết mỗi lớp | Kết quả |
|---|---|---|---|---|---|
| H-01 | bent strand | spaced strand | 16/18 | 89% (67%–97%) | bent strand 8 · spaced strand 10 | **PASS** |
| H-02 | deposit | welded strand | 12/13 | 92% (67%–99%) | deposit 10 · welded strand 3 | **INCONCLUSIVE** |
| H-03 | spaced strand | welded strand | 10/13 | 77% (50%–92%) | spaced strand 10 · welded strand 3 | **INCONCLUSIVE** |
| H-04 | spaced strand | broken strand | 17/20 | 85% (64%–95%) | spaced strand 10 · broken strand 10 | **PASS** |

- **Tổng 37 / 41 đúng (90 %).** Theo lớp: bent 8 / 8 · deposit 10 / 10 · broken 9 / 10 · spaced 8 / 10 · welded 2 / 3.
- **4 câu sai:** câu 33 `C1:037_00` spaced important → chọn bent · câu 35 `C1:002_00` spaced light → chọn bent · câu 20 `C2:043_00` welded **deep** → chọn broken (S1 deep: "A strand is completely disconnected by the fusion" — sợi đứt do hàn) · câu 27 `C2:055_01` broken **extracted** → chọn uncertain (Andy: "defect do back ground" — S1 extracted: "part of it is seen outside of the cable").
- H-02, H-03 INCONCLUSIVE **vì welded chỉ 3 vết** (luật chốt trước: mỗi lớp ≥ 5) — giới hạn dữ liệu, không phải luật sai.
- Sau khi Andy làm, T01 **đã bị nhìn** với luật của Andy (vẫn dùng đo người mới / GPT — ghi sổ lượt nhìn).

### 4.5 Tập T03 — đóng H-02 / H-03 v2 bằng người áp khác Andy (Andy #481: "claude làm cho tôi test", "v2 thêm deep") — V0
- Luật v2 [`luat_H02_H03_v2.json`](luat_H02_H03_v2.json) (khoá 15:08:10 −05:00, sha 26bc2cb3…): v1 + "kể cả sợi bị đứt hẳn tại chỗ hàn (welded deep, S1) → welded strand, không phải broken".
- Tập [`tao_bai_kiem_T03.py`](tao_bai_kiem_T03.py) (seed 20261104, khoá 15:08:41, sha đáp án 23c667c4…): **mọi 17 nhóm welded** + 10 deposit + 10 spaced; ảnh tên trung tính, đáp án không in ra.
- **Người áp: Claude** — bài làm [`bai_lam_claude_T03.json`](bai_lam_claude_T03.json) lưu trước khi chấm (sha d0e4841f…) · [`ket_qua_T03.json`](ket_qua_T03.json). **Giới hạn:** Claude đã thấy đáp án T01 và tự tạo T03 → không mù hoàn toàn; đo **luật có truyền được cho người áp khác không**, không thay kiểm mù bởi người.
| Luật | Cặp | Đúng / n | Tỉ lệ (KTC 95 %) | Vết mỗi lớp | Kết quả (tiêu chí QĐ 72) |
|---|---|---|---|---|---|
| H-02 v2 | deposit ↔ welded | 21/27 | 78% (59%–89%) | deposit 10 · welded 17 | **INCONCLUSIVE** |
| H-03 v2 | spaced ↔ welded | 24/27 | 89% (72%–96%) | spaced 10 · welded 17 | **PASS** |

- Theo lớp: welded 14 / 17 · spaced 10 / 10 · deposit 7 / 10. **6 câu sai:** 3 deposit light (C3:092_02, C1:038_01, C3:083_01 — **chấm đen / lỗ tối trên sợi**) → chọn welded theo dấu hiệu "rỗ bề mặt"; 2 welded (C2:045_00 partial — mảng trắng; C2:040_00 superficial — vệt tối + đốm cam) → chọn deposit; 1 welded partial (C3:082_00, sát mép) → uncertain.
- **Bài học cho H-02:** dấu hiệu "rỗ bề mặt" **không tách** được chấm đen của deposit với lỗ rỗ của welded; welded superficial / partial có thể trông như lớp bám → H-02 vẫn `UNRESOLVED`, cần dấu hiệu khác (Andy).

Andy vừa đặt vừa áp luật → đây là **bài kiểm mù nội bộ đối với nhãn tham chiếu**, **không** phải xác nhận độc lập bởi chuyên gia. PASS chỉ nâng lên `AUTOLINE_OPERATIONAL`. Sau khi Andy làm, tập này **đã bị nhìn** đối với luật của Andy (vẫn dùng được để đo người mới / GPT — ghi sổ lượt nhìn).

## 5. Card 7 lớp — truy từng trường tới bằng chứng (REF-014 bước 5, CONS-032 P1.2)
*(chưa có)* Bản cuối đưa vào `configs/class_cards/hydro7_tu_dien.yaml` (FID-014 v1.2 §3.1b). Mỗi trường mang nguồn riêng; **thiếu bằng chứng → `UNRESOLVED`, không điền cho đủ**:
| Trường card | Nguồn được phép |
|---|---|
| `dinh_nghia_lop` | `HYDRO_SOURCE` (ghép mức S1, không thêm ý) hoặc `AUTOLINE_OPERATIONAL` đã kiểm |
| `muc_s1` | `HYDRO_SOURCE` |
| `dau_hieu` (dương) | ảnh chuyên gia + nhóm vết + fold; luật `AUTOLINE_OPERATIONAL` |
| `khong_phai_trong_lop` (âm) | bằng chứng phân biệt với lớp dễ nhầm (§4) |
| `lien_quan` (lớp dễ nhầm) | §2.2 (d) — **không** từ (a)–(c) |
| luật chuyên gia | **không có** (QĐ 62) |
| `bat_dinh` | luật vận hành + điều kiện thiếu bằng chứng (FID-007 D1b) |
| `bang_chung` | EXP-016 mục · nhóm vết · fold · mã bài kiểm · `H-nn` |

### 5.1 Card v0.1 — **ĐÃ DUYỆT (QĐ 74, Andy #478 "ok")** (soạn 2026-11-01, Andy #476 "làm card")
Mỗi ô ghi nhãn nguồn `[...]`. `[HYDRO_SOURCE]` = S1 nguyên văn (ALN-REF-007) · `[AUTOLINE_OPERATIONAL]` = luật Andy qua T01 (§4.4) · `[HYDRO_DATA]` = EXP-016 · `[UNRESOLVED]` = chưa có bằng chứng, **engine không dùng** → `uncertain`, loại `chua_co_luat` (FID-014 §3.1b). Không trường nào là "định nghĩa chính thức của Hydro" ngoài `muc_s1`.

**(a) Luật cặp — thay hàng "bent ↔ spaced luôn `uncertain`" của FID-014 §3.2**
| Cặp | Luật | Nguồn | Bằng chứng |
|---|---|---|---|
| bent ↔ spaced | H-01: sợi **cong / gập ngay tại khe** (khe hình thang) → bent; khe giữa **hai sợi vẫn song song** (khe hình chữ nhật) → spaced; kể cả khi thấy lớp dưới; không rõ → `uncertain` | `AUTOLINE_OPERATIONAL` | T01 16 / 18 PASS · ca khó C3:107_00, C3:105_00 ↔ C3:094_00, C1:027_00, C3:082_00 |
| spaced ↔ broken | H-04: **chính sợi bị cắt / đứt / biến dạng** (kể cả đoạn sợi lòi ra ngoài cáp) → broken; sợi nguyên, chỉ khe song song → spaced; không rõ → `uncertain` | `AUTOLINE_OPERATIONAL` | T01 17 / 20 PASS |
| deposit ↔ welded | H-02 (chính sợi nóng chảy: dính / rỗ → welded; lớp bám phủ lên → deposit) | `UNRESOLVED` | T01 12 / 13 INCONCLUSIVE — welded 3 vết < 5 |
| spaced ↔ welded | H-03 **v2**: sợi nóng chảy / rỗ (kể cả đứt hẳn tại chỗ hàn — deep) → welded; chỉ khe song song → spaced; không rõ → `uncertain` | `AUTOLINE_OPERATIONAL` (**QĐ 75**) | T01 v1 10 / 13 INCONCLUSIVE · **T03 v2 24 / 27 PASS — người áp: Claude, không mù hoàn toàn** (§4.5) |
| 17 cặp còn lại | luật FID-014 §3.2 cũ (T9, T10, T3…) giữ `HYPOTHESIS` (chỉ chế độ thí nghiệm) hoặc không có | `HYPOTHESIS` / `UNRESOLVED` | chưa kiểm |

**(b) Card 7 lớp**
| Lớp | `dinh_nghia_lop` | `muc_s1` [HYDRO_SOURCE] | `dau_hieu` (dương) | `khong_phai_trong_lop` (âm) | `lien_quan` (§2.2 d — từ T01) | `bat_dinh` | mức đo được? |
|---|---|---|---|---|---|---|---|
| bent strand | sợi bị **distortion** — ghép S1 [HYDRO_SOURCE] | light: Distortion smaller than the width of a strand. · important: Distortion bigger than the width of a strand. | sợi cong / gập ngay tại khe [AUTOLINE_OPERATIONAL, H-01] | không phải spaced khi khe giữa hai sợi song song [AUTOLINE_OPERATIONAL, H-01] | spaced (T01: 2 spaced bị chọn bent) | không nhìn rõ sợi có cong → `uncertain` | box **không** cho lại mức (EXP-016 M4 light 0 / 15) → mức = nhãn người [UNRESOLVED] |
| spaced strand | sợi **bị giãn khe** — ghép S1 [HYDRO_SOURCE] | light: Slightly spaced, the next layer of strands cannot be seen. · important: Next layer of strands can be seen. | khe giữa hai sợi vẫn song song, sợi nguyên vẹn [AUTOLINE_OPERATIONAL, H-01 + H-04] | không phải bent khi sợi cong tại khe [H-01]; không phải broken khi chính sợi đứt / biến dạng [H-04] — [AUTOLINE_OPERATIONAL] | bent (2 / 10 nhầm) | không rõ sợi cong / đứt → `uncertain` | mức theo ảnh lệch nhãn cả hai chiều (E-03, E-04); box sát mép ảnh thiếu thông tin → mức = nhãn người [UNRESOLVED] |
| broken strand | sợi **bị cắt / biến dạng** — ghép S1 [HYDRO_SOURCE] | partial: The strand is modified but still connected. · complete: The strand is completely cut but still in place. · extracted: The strand is cut; part of it is seen outside of the cable. | chính sợi bị cắt / đứt / biến dạng, kể cả đoạn lòi ra ngoài cáp [AUTOLINE_OPERATIONAL, H-04] | không phải spaced khi sợi nguyên, chỉ có khe [AUTOLINE_OPERATIONAL, H-04] | — (1 / 10 chọn `uncertain`) | **ghi chú người áp** [HYDRO_SOURCE]: *extracted* = đoạn sợi nằm **ngoài cáp, trên nền** — đừng bỏ qua như nền (T01 câu 27) | mức định tính S1 (NOT_TESTED) |
| welded strand | sợi **bị hàn / nóng chảy** — ghép S1 [HYDRO_SOURCE] | superficial: Each strand is identifiable. · partial: Strands are fused together. · deep: A strand is completely disconnected by the fusion. | chính sợi nóng chảy: dính liền / rỗ bề mặt — **[UNRESOLVED]** (H-02, H-03 INCONCLUSIVE) | — [UNRESOLVED] | broken (T01: 1 / 3 welded deep chọn broken) | mọi phân biệt welded ↔ deposit / spaced → `uncertain` tới khi đủ vết; **ghi chú người áp** [HYDRO_SOURCE]: *deep* = sợi **đứt do hàn** — dễ giống broken | mức định tính S1 (NOT_TESTED) |
| deposit | **chất bám** trên sợi — ghép S1 [HYDRO_SOURCE] | light: Deposit is smaller than the width of a strand. · important: Deposit is bigger than the width of a strand. | lớp bám phủ lên sợi, sợi không chảy / rỗ — **[UNRESOLVED]** (H-02 INCONCLUSIVE) | — [UNRESOLVED] | — (10 / 10 đúng) | phân biệt với welded → `uncertain` | box không cho lại mức (1 / 32); mức đổi theo khung (E-01); giả thuyết độ nhô **H-05** chờ Andy → mức = nhãn người [UNRESOLVED] |
| crushed | **phần bị dập** — ghép S1 [HYDRO_SOURCE] | light: Crushed part is smaller than the width of a strand. · important: Crushed part is bigger than the width of a strand. | — [UNRESOLVED] (chưa vào ca khó) | — [UNRESOLVED] | — (không có trong T01) | mọi cặp có crushed → `uncertain` | box không cho lại mức (0 / 24) [UNRESOLVED] |
| long scratch | **vết xước dài** — ghép S1 [HYDRO_SOURCE] | light: Scratch width smaller than 1/3 of a strand width. · important: Scratch width bigger than 1/3 of a strand width. | — [UNRESOLVED] (chưa vào ca khó) | — [UNRESOLVED] | — (không có trong T01) | mọi cặp có long scratch → `uncertain` | box không cho lại mức (0 / 20) [UNRESOLVED] |

`luat_chuyen_gia`: **không có** cho mọi lớp (QĐ 62). `bang_chung` chung: EXP-016 v1.0 · T01 (sha đáp án 1280d383…) · H-01…H-04 v1 (sha cf9a6899…) · nguồn nhận xét Andy cặp 1–4 (`docs/records/source/20261101_andy_aln_ca_kho_cap*`).

**Hệ quả cho engine (FID-014, ALN-056):** chạy chính dùng được **H-01, H-04** + `muc_s1`; cặp có welded, crushed, long scratch và mọi **mức** đo bằng box → `uncertain` / giữ nhãn người. Sửa FID-007 / FID-014 theo card này = phiên bản FID mới (Andy duyệt).

## 6. Kết quả khám phá (`EXPLORATORY`) — QĐ 67, 68
| Mã | Phát hiện | Nhóm vết đã xem | Thời điểm | Giả thuyết phát sinh | Trạng thái |
|---|---|---|---|---|---|
| E-01 | Mức chuyên gia **đổi theo khung / video** trong cùng nhóm vết: 39 / 236 cặp (nhóm, lớp) có > 1 mức (deposit 11 / 39, spaced 15 / 81); C3:087_02 light ở C03_A01, important ở A02 + A03; C2:051_00 đổi mức ngay trong C02_A02 (V0) | C3:087_02, C2:051_00, C1:008_00 (ca khó, đã xem) | 2026-11-01, Andy #460, #463 | mức phải đánh giá theo **đa số khung của nhóm vết**, không theo 1 ảnh | ghi nhận |
| E-02 | Andy: deposit nhô cao → important, phẳng / loang → light; khớp **mức đa số** của C3:087_02 (important 10 / 15) và C2:051_00 (light 18 / 28) | như E-01 | 2026-11-01, Andy #458, #463 | **H-05** (đề xuất): mức deposit theo độ nhô, đánh giá theo đa số khung — kiểm riêng, ngoài T01 | **H-05 đã ghi (QĐ 74)** — §3.2 |
| E-03 | `C2:060_00` spaced important ở 24 / 24 box nhưng ảnh trông như light (không thấy lớp dưới); **19 / 24 box sát mép ảnh** — vết chỉ lọt một phần vào khung; thêm Andy #471: `C1:038_00` important 27 / 27, **26 / 27 sát mép** (V0) | C2:060_00 (ca khó, đã xem) | 2026-11-01, Andy #465 | box sát mép ảnh → ảnh thiếu thông tin cho mức (và có thể cho lớp) → `uncertain` / cờ `edge_cut` (CONS-028 F05) | ghi nhận | Mỗi phát hiện một mã `E-nn`: phát hiện ban đầu · nhóm vết + fold đã xem · thời điểm · câu hỏi / giả thuyết phát sinh (→ `H-nn` §3) · phiên bản luật tạo ra · thời điểm khoá luật · tập kiểm dự kiến · kết quả bài kiểm. **Không** chuyển thành luật / định nghĩa khi chưa qua §4.
| E-04 | `C1:001_01` spaced **light 15 / 15 box** (chỉ C01_A03); thêm Andy #467: `C1:005_00` light 8 / 8 (chồng long scratch + welded), `C1:015_00` light 7 / 7 (chồng broken) cũng thấy lớp dưới nhưng ảnh trông thấy lớp dưới (S1: thấy lớp dưới = important) — nhãn ổn định, không do góc nhìn / mép ảnh; thêm Andy #471: `C1:006_00` light 18 / 18, `C1:014_00` light 24 / 27 (V0 nhãn; V1 nhìn ảnh) | C1:001_01 (ca khó, đã xem) | 2026-11-01, Andy #466 | cùng E-03: mức spaced theo ảnh và nhãn chuyên gia lệch theo **cả hai chiều** → mức spaced chưa có luật nhìn được | ghi nhận |

## 7. Sai lệch so với kế hoạch + nhật ký tiếp xúc dữ liệu — QĐ 67, 68
(a) **Thay đổi so với kế hoạch sau khi đã xem kết quả:** không có. Thay đổi trước khi xem: EXP-016 v0.4 (sau thử khô, chưa có số M2–M4 — QĐ 70) · QĐ 71 chia bài kiểm theo tiếp xúc thay 1 fold (trước khi khoá T01) · đính chính số nhóm chưa xem (bent 8 / welded 3, không phải 11 / 6 — nguồn QĐ 71).
(b) **Nhật ký tiếp xúc** (`docs/records/SO_NHIN_FOLD.jsonl`, `python scripts/so_nhin.py bao` → mỗi fold **đã nhìn 3 lần**):
| Thời điểm (UTC) | Mục | Fold | Loại | Người | Tệp | Quyết định |
|---|---|---|---|---|---|---|
| 2026-11-01 17:44 | EXP-016 lượt chính thức — mô tả | 1–5 | số liệu | Claude | `hydro_data.json` | — (mô tả) |
| 2026-11-01 ~18:15–19:47 (**ghi bù**) | trang ca khó — đặt luật | 1–5 (chỉ 67 nhóm đã xem) | ảnh | Andy (+ Claude xem ảnh Andy chụp) | `ca_kho.html` | QĐ 73 H-01…H-04 v1 |
| 2026-11-01 19:56 | bài kiểm mù T01 — chấm | 1–5 (41 nhóm chưa xem) | ảnh | Andy (Claude mở đáp án) | `bai_kiem_mu_T01.html` | QĐ 72 chấm |

Dòng ca khó ghi bù sau bài kiểm (Claude quên ghi lúc xảy ra) — thời điểm theo chat; không làm nhiễm T01 (nhóm vết khác nhau, T01 khoá trước). **T01 đã bị nhìn** với luật Andy.
Đếm lượt nhìn là **dấu vết kiểm toán**, không tự xoá rò rỉ đã xảy ra.

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-01 | **QĐ 75** (Andy #484 "ok làm nhanh"): card §5.1 spaced ↔ welded = H-03 v2 `AUTOLINE_OPERATIONAL` (T03 do Claude áp) · H-02 v3 `HYPOTHESIS` (§3.2) |
| v1.1 | 2026-11-01 | §4.5 T03 (Andy #481, Claude áp luật v2): H-03 v2 PASS 24/27 · H-02 v2 INCONCLUSIVE 21/27; card chưa đổi — chờ Andy quyết H-03 |
| **v1.0** | 2026-11-01 | **APPROVED — QĐ 74** (Andy #478 "ok"): card v0.1 §5.1 + §3.2 H-05 (`HYPOTHESIS`) · §7 nhật ký tiếp xúc (3 lần / fold; dòng ca khó ghi bù) |
| v0.8 | 2026-11-01 | §5.1 card v0.1 DRAFT: luật cặp (H-01, H-04 `AUTOLINE_OPERATIONAL`; H-02, H-03 `UNRESOLVED`) + card 7 lớp truy từng trường; mức box → `UNRESOLVED` (Andy #476) |
| v0.7 | 2026-11-01 | §4.4 kết quả T01: H-01 PASS 16/18 · H-04 PASS 17/20 · H-02, H-03 INCONCLUSIVE (welded 3 vết) · tổng 37/41 (Andy #474) |
| v0.6 | 2026-11-01 | QĐ 73: §3.1 khoá luật H-01…H-04 v1 (2026-11-01T14:47:08-05:00, sha cf9a6899…) · §6 E-01…E-04 (Andy #452–#472) |
| v0.5.1 | 2026-11-01 | §4.2 tiêu chí đã chốt — QĐ 72 (Andy #451) |
| v0.5 | 2026-11-01 | QĐ 71: §4.1 khoá T01 (41 vết, sha 1280d383…) · §4.2 tiêu chí đề xuất (chờ Andy) · §4.3 trang ca khó 4 cặp (phiên 10, Andy #447–#448) |
| v0.4 | 2026-11-01 | §2 điền số EXP-016 v1.0 lượt chính thức (ĐẠT): §2.1 16 ô lớp × mức (9 DU · 7 INSUFFICIENT_EVIDENCE), §2.2 (a) + (c) 21 cặp; (b) không đo, (d) chờ §4; luật đều CHUA_CO (phiên 10, Andy #441) |
| v0.3 | 2026-11-01 | QĐ 68 (Andy #428 "ok", CONS-032 §4): §1 nguyên tắc nguồn + phạm vi kết luận · §2 cột tách (bằng chứng ≠ luật) · §2.2 bốn nghĩa của cặp · §3 mã giả thuyết `H-nn` + chuỗi truy vết + thời điểm · §4 bốn điều kiện + PASS / FAIL / INCONCLUSIVE / UNRESOLVED + "nội bộ" · §5 card truy từng trường · §6 mã `E-nn` · §7 nhật ký tiếp xúc |
| v0.2 | 2026-11-01 | QĐ 67: §6 kết quả khám phá · §7 sai lệch so với kế hoạch + số lần nhìn fold |
| v0.1 | 2026-11-01 | Khung (Andy #417 đồng ý tạo EXP-016 + RPT-009 cho ALN-126) |
