# ALN-EXP-115 — Vùng li ti ở THANG NGƯỜI: hiệu chỉnh ngưỡng nhận biết người ↔ máy (QĐ 300)
ID: ALN-EXP-115 | Version: v1.0 | Status: **DONE phần A — KHÔNG ĐẠT** (APPROVED QĐ 305, Andy Tin #1538; chạy Tin #1539) · phần B (V4 pilot) chưa có | Date: 2026-11-14
Truy vết: kế hoạch chuẩn [ALN-RPT-046 v1.5](../../docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md) **V11** (EXP-B vùng dày — phần A) · tiếp [EXP-114 §8–§9](../ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/README.md) · [QĐ 300](../../docs/records/source/20261114_andy_aln_qd300_nguong_mat_nguoi_vung_li_ti.md) · [annotation_spec v0.3](../../configs/ref018_v3/annotation_spec.yaml) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-115/` (ngoài git) | Dự án: AutoLine | Train: KHÔNG | Chi phí: 0 USD, CPU

---

## 0. Vì sao (lời Andy)
- EXP-114: máy đo ở thang chi tiết (vài px) thấy li ti ở cả xước dọc thường → gọi 12 ô V, 8 ô Andy chấm R.
- Andy Tin #1510: *"máy đang dùng thuật toán tốt. cần có ngưỡng nhận biết chấp nhận giữa người và máy. vì nếu người dùng kính hiển vi thì sẽ thấy vùng li ti."*
- Andy Tin #1511 (QĐ 300): *"ngưỡng mắt người ví dụ như bảng 40 hình này, và 6, 12, 17, 33, 34, 25 … nhóm này rất đặc trưng thì cho là 1 vết"* · Tin #1512 *"ok"* cho viết README này.

## 1. Câu hỏi
Đưa ảnh về **thang người** (thang bảng 40 hình: **≈ 35 px / sợi**) rồi đo — máy có chấm V / R **khớp mắt Andy** không, kể cả nhóm xước dọc (6 · 12 · 17 · 25 · 33 · 34 = R)?

## 2. Dữ liệu
| Tập | Dùng để | Nhãn |
|---|---|---|
| **A** — 40 ô EXP-072 (sau lọc trùng: V 4 · R 29 · 11 video) | **hiệu chỉnh** thang + ngưỡng | Andy (CSV 14/11) — đã thấy, nên chỉ hiệu chỉnh |
| **B** — ROI vùng dày + vết rời từ **V4 pilot EXP-113** (10 ROI vùng dày + ROI thưa / dài cùng pilot) | **kiểm mù** | Andy vẽ theo EXP-113 (`DENSE_REGION` = V, box vết = R) — Claude **không gợi ý** (CA-050) |
Tập B có sau V4 Bước 0 → pilot. Không dùng gold E3, video nghiệm thu `_14` (V19), nhãn LineVue v1.5 (QĐ 92). Ô 20 (chấm nhô / rỗ) = **OTHER** (Andy Tin #1513, QĐ 300 điểm 4) · **ô 29** (nhô lên, Andy Tin #1521, QĐ 301) = **OTHER** → cả hai loại khỏi V / R scratch, báo riêng (tập A còn V scratch 3: ô 1 · 24 · 27).

## 3. Cách đo (khoá trước)
1. Cắt box, **đổi cỡ để 1 sợi = T px**, T chính = **35** (QĐ 300); quét thêm T ∈ {20, 25, 35, 50, 70} để xem độ nhạy — **chọn T theo tập A, không đổi trên tập B**.
2. Lọc vạch mảnh sáng + tối như EXP-114 (Hessian) nhưng σ cố định **1,0 · 1,5 px ở thang T** (≈ cỡ mắt thấy trên bảng); ngưỡng = p95 nền cùng ảnh (6 cửa sổ).
3. **Bỏ mép / khe sợi:** đoạn song song trục sợi (±10°) **và** dài ≥ 1,5 sợi = mép / khe → bỏ (EXP-114: máy bắt chủ yếu mép sợi).
4. **Gom ở thang người:** nối đoạn cách nhau < 2 px (thang T) → **đám**. Mỗi box đo:
   - **N** số đường riêng (đoạn ≥ 0,3 sợi) sau gom;
   - **B** bề rộng đám đo **vuông góc trục chính** (sợi) — "hội tụ một đường" (hẹp) ↔ "rải một diện" (rộng) (Andy Tin #1507);
   - **H** tản hướng giữa các đường (0–1);
   - giữ số EXP-114 ở thang chi tiết làm **cờ "li ti vi mô"** (không quyết V / R — QĐ 300).
5. Luật ứng viên (dạng đơn giản, ít tham số): **V ⇔ N ≥ k và (B ≥ b hoặc H ≥ h)**; k, b, h chọn trên tập A bằng **bỏ-1-video** (11 lần) để xem ngưỡng có ổn định không.

## 4. Đánh giá · tiêu chí (ghi trước)
- Tập A: bảng khớp máy ↔ Andy theo T; liệt kê ô lệch; **nhóm xước dọc 6 · 12 · 17 · 25 · 33 · 34 phải ra R**.
- Tập B (mù): P / R của V, KTC 95 % bootstrap theo video.
- **ĐẠT:** tập B **P(V) ≥ 0,70 và R(V) ≥ 0,80**, nhóm xước dọc trên tập A ra R ≥ 5 / 6, tấm hình thang người cho thấy đường máy đếm trùng vết mắt thấy.
- **Đạt →** ghi T + k / b / h vào REF-018 V3 (`DENSE_REGION`, Phần D **chỉ gắn cờ**, trạng thái MEASURED → THRESHOLD_VALIDATED nếu tập B đạt). **Không đạt →** dừng hướng luật pixel cho vùng li ti, chuyển nhánh nhìn ảnh (DINOv2-kNN / VLM) — README riêng.

## 5. Đầu ra
`runs/ALN-EXP-115/ket_qua.json` · `figs/thang_nguoi_40_o.png` (ảnh thang T + đường máy đếm + N / B / H + V / R máy ↔ Andy) · `figs/do_nhay_T.png` · bảng tập B.

## 6. Rủi ro
- Tập A chỉ 4 V → k / b / h có thể không ổn định; dựa vào bỏ-1-video + tập B.
- Tập B phụ thuộc V4 pilot (chưa chạy) — phần A chạy được ngay, phần B chạy khi pilot xong.
- Bỏ mép sợi theo hướng có thể bỏ nhầm vết xước dọc thật dài (chính là R) — không hại cho V / R nhưng báo riêng.

## 6b. Sửa v0.2 (QĐ 305)
- **Cổng lớp trước** (QĐ 304): chỉ box scratch (nhãn Andy / cổng tin ≥ 0,966) vào phép đo.
- **Tập A mở rộng**: V = ô 1 · 22 (EXP-072) + 8 ô tấm mở rộng Andy chấm V (4 · 8 · 24 · 25 · 26 · 27 · 28 · 30); R = nhóm 2 / 3 / 3b EXP-072 + R / R_gop tấm mở rộng.
- **Bỏ luật "0 vết tối"** (V tấm mở rộng có 2–23 vết tối — BANG_40_O §6).

## 7. Kết quả phần A (14/11 — [thang_nguoi.py](thang_nguoi.py))
Tập A sau lọc trùng: **V 9 · R 25 · 8 video** (EXP-072 nhóm 1 / 2 / 3 / 3b + tấm mở rộng V / R / gộp). Luật V ⇔ N ≥ k và (B ≥ b hoặc H ≥ h), chọn bỏ-1-video. Số: `runs/ALN-EXP-115/ket_qua.json`.
| T (px / sợi) | AUC N · B · H | Bỏ-1-video: P(V) · R(V) · cân bằng | xước dọc ra R |
|---|---|---|---|
| 20 | 0,62 · 0,71 · 0,64 | 0,63 · 0,56 · 0,72 | 3 / 4 |
| 25 | 0,57 · 0,68 · 0,64 | 0,60 · 0,33 · 0,63 | 3 / 4 |
| **35 (QĐ 300)** | 0,57 · 0,65 · 0,63 | **0,50 · 0,56** · 0,68 | 3 / 4 |
| 50 | 0,76 · 0,78 · 0,77 | 0,50 · 0,44 · 0,64 | 4 / 4 |
| 70 | 0,62 · **0,83** · 0,71 | 0,56 · 0,56 · 0,70 | 3 / 4 |

![độ nhạy T](figs/do_nhay_T.png)

## 8. Kết luận — KHÔNG ĐẠT phần A
1. Ở thang người 35 px / sợi máy nhận vùng li ti **P 0,50 · R 0,56** (tiêu chí P ≥ 0,70 · R ≥ 0,80) — **không đạt**. Bỏ mép sợi + gom thang người giữ được **xước dọc ra 1 vết 3 / 4** (lỗi EXP-114 đã giảm), nhưng **không nhận được vùng li ti**.
2. Số tốt nhất: bề rộng đám **B** AUC 0,78–0,83 ở T 50–70 (chi tiết hơn thang người) — chưa thành luật ổn định (bỏ-1-video ≤ 0,56).
3. Theo §4 README: **dừng hướng luật pixel cho vùng li ti**; vùng li ti giữ **người xem** (cây gom QĐ 302 bước 1 → người xem, như QĐ 304). Hướng còn lại (README riêng nếu Andy muốn): nhánh nhìn ảnh (DINOv2 / VLM) — lưu ý cổng lớp DINOv2 (EXP-118) cũng yếu trên LineVue; mẫu V mới 9.


## 9. Chỉnh ngưỡng / thang thô hơn (Andy Tin #1540: *"xem chỉnh ngưỡng lại cho đạt thì thế nào? như tôi nói con người không quá zoom vào như máy"*) — [thang_tho.py](thang_tho.py)
**Thang thô hơn (ít zoom hơn 35):** T 8 · 10 · 12 · 15 · 20 px / sợi + 2 số "nhìn tổng thể" (phủ |z| ≥ 2 · độ lệch chuẩn z) — ngưỡng 1 số chọn bỏ-1-video:
| T | tốt nhất (AUC · P · R bỏ-1-video) |
|---|---|
| 8 | B 0,63 · 0,50 · 0,22 |
| 10 | **N 0,73 · 0,80 · 0,44** |
| 15 | B 0,71 · 0,67 · 0,44 |
| 20 | B 0,71 · 0,80 · 0,44 |
→ thô hơn **không tốt hơn**; "phủ" / "độ lệch chuẩn" ngược hoặc ≈ 0,5.
**Ép ngưỡng cho R ≥ 0,80 (chọn ngay trên 34 ô — lạc quan):** ở T 20–35 phải **gắn cờ cả 34 ô** (P 0,26 = tỉ lệ V); tốt nhất **T 70, B ≥ 0,19 sợi → cờ 13 ô, bắt 8 / 9 V, P 0,62** (bỏ-1-video còn 0,56 / 0,56).
**Kết luận:** chỉnh ngưỡng **không đạt** P ≥ 0,70 và R ≥ 0,80 ở bất kỳ thang nào — chỉnh chỉ **đổi P lấy R**. Lý do số: một số vùng li ti Andy thấy, máy **không bắt được vạch nào** ở mọi thang (N = 0) → không ngưỡng nào kéo về. Dùng được: **cờ "nghi vùng li ti" B ≥ 0,19 sợi (T 70)** — bắt ~8 / 9, mỗi 3 cờ có ~2 đúng — chỉ để **xếp người xem trước**, không tự gán.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-14 | §9 Andy Tin #1540: thang thô T 8–20 không tốt hơn; ép R ≥ 0,8 thì P ≤ 0,62 → cờ xếp hàng người xem |
| v1.1 DONE phần A | 2026-11-14 | chạy: KHÔNG ĐẠT (T 35: P 0,50 · R 0,56; B AUC 0,83 ở T 70); dừng hướng luật pixel, vùng li ti → người xem |
| v1.0 APPROVED | 2026-11-14 | **QĐ 305** + sửa v0.2 (§6b) |
| v0.1 DRAFT | 2026-11-14 | Andy Tin #1512 "ok" cho viết (sau QĐ 300) |
