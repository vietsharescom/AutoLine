# ALN-FID-000 — Thước đo AutoLine: ghép · IoU · đơn vị đếm · R@K · KTC · Good enough · 3 trạng thái
ID: ALN-FID-000 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Truy vết: SRS-CS-006, SRS-CS-009, SRS-CS-010, SRS-S1-004, SRS-S1-006, SRS-S1-007, SRS-S2-004, BO-04, ACC-03, ACC-04, ACC-05, OPN-07
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: đặc tả (văn bản này) → code `src/autoline/score/` khi chép đợt 3a (FID-005, module `score` LVL) + test canary
Dự án: AutoLine (project_id: autoline)

## 1. Mục tiêu (1–2 câu)
Khoá **một thước duy nhất** cho mọi FID / EXP sau này, trước khi có model nào chạy: cách ghép dự đoán với gold, IoU, đơn vị đếm, cách tính KTC, ngưỡng "Good enough?" và luật kết luận 3 trạng thái. Không FID / EXP nào được tự chọn ngưỡng cho vừa kết quả (BH-TOP1: LVL đổi thước giữa chừng nên số trước / sau không so được).

## 2. Phạm vi — làm / không làm
**Làm:** định nghĩa §3.1–§3.8 · ngưỡng đề xuất cho Andy duyệt (§3.6, §6) · test canary cho code chấm (§5).
**Không làm:** chia gold (FID-001) · bộ kiểm LineVue (FID-002) · số vòng lặp Stage 0 / nhánh "người gán hết" (FID-008) · ngưỡng "đủ nhãn để train" và N retrain (FID-009 / 011 — OPN-07 phần còn lại). Không chạy model.

## 3. Cách làm (đầu vào → xử lý → đầu ra; lệnh / model / cấu hình)
### 3.1 Nguồn thước (BH-M4)
Gold **chỉ do người**: Hydro = nhãn chuyên gia Hydro-Québec (`cable_*.json`, ALN-DS-002); LineVue = bộ kiểm Andy vẽ mới theo chuẩn Hydro (FID-002, QĐ 10). Không dùng nhãn v1.5 (QĐ 12), không dùng box do chính model đang được chấm sinh ra, kể cả "gợi ý" lượt rà (BH-M4). Chỉ **7 lớp Hydro**, không `other` (QĐ 18); vết ngoài 7 lớp không vẽ, không tính.

### 3.2 Đơn vị đếm (BH-M1; số từ ALN-EXP-000 v1.0, V0)
| Bộ | Đơn vị chính | Đơn vị độc lập (cho KTC + k-fold) | Số hiện có |
|---|---|---|---|
| Hydro | **vết** = (cáp, `anomaly_id`), gộp mặt A / B; báo thêm **cặp (vết, lớp)** | vết | 193 vết · 236 cặp · 3.864 box |
| LineVue | **vết** do Andy vẽ (FID-002 đặt mã vết qua các khung) | **cụm @ 30 khung** trong video (EXP-000 T2); ảnh good tính theo video | 107 cụm (cờ khách — số vết thật chờ FID-002) |
| Mọi bộ | box (số phụ) · ảnh (cấp ảnh) | như trên | — |
**Vết được tìm thấy** = có **≥ 1 khung** chứa vết đó mà dự đoán ghép trúng (§3.3) một box gold của vết. **Luật vết nhỏ:** box gold có cạnh ngắn < 16 px (Hydro: 3 / 3.864) vẫn tính, báo riêng số lượng; không bỏ.

### 3.3 Ghép (BH-M2 · AIMS E11-3)
- **Ghép 1–1 Hungarian từng ảnh**, chi phí = 1 − IoU; cặp có IoU < ngưỡng bị bỏ. Không ghép "nhiều dự đoán ↔ một gold" (BH-M2: ghép một–nhiều phóng đại precision).
- **Luôn báo kèm "ghép tâm 1–1"** (tâm box dự đoán nằm trong box gold, Hungarian theo khoảng cách tâm), vì AIMS E11-3 / BH-M2 ghi "ghép tâm 1–1 + E10" và box mảnh 13–22 px làm IoU 0,5 rất thấp (BH-M3). **Cách nào là số chính → câu hỏi 6 §6**; trong lúc chờ, cổng tính theo IoU 0,5 (E10).
- **Có phân lớp:** chỉ ghép cùng lớp. **Không phân lớp** (nguồn nháp 1 lớp như A, hoặc vị trí chấm của C — SRS-S1-004): ghép bỏ qua lớp, báo riêng là "chỉ vị trí".
- Cách ghép khác (tâm trong box, IoU thấp hơn) = **số phụ**, ghi rõ "phụ".

### 3.4 IoU (BH-M3 · E10 · BO-04)
- **Chính: IoU 0,5** cho box thẳng; **IoU đa giác 0,5** cho OBB (DOTA); mask từ prompt dùng **mIoU / Dice** (E10).
- Lý do theo cỡ box: cạnh ngắn box Hydro trung vị **56–130 px** theo lớp, chỉ 3 box < 16 px (EXP-000 T3) → 0,5 không bị vết nhỏ chi phối (V3). **Phụ: IoU 0,3** (so được với số cũ LVL).
- Chỉ số chính theo loại đầu ra = **bảng AIMS E10** (box có điểm → mAP@[.5:.95] + AP50; VLM không điểm → P / R / F1 @ 0,5; …).

### 3.5 R@K cho xếp hạng nháp (SRS-S1-006 · E11-4)
**R@10** = tỉ lệ vết được tìm thấy khi mỗi ảnh chỉ giữ **10 box điểm cao nhất**, **sau khi gộp trùng** (NMS cùng lớp, IoU 0,5). K = 10 khoá, không chọn lại theo kết quả. Nguồn không có điểm → không tính R@K, ghi lý do.

### 3.6 Good enough? (SRS-CS-006 · ACC-04 a · OPN-07) — **ngưỡng đề xuất V3, Andy duyệt**
Chấm trên **validation / phần chấm k-fold** (không holdout), chỉ số chung **7 lớp** (lớp < 30 vết không làm cổng — §3.7):
| Điều kiện | Đề xuất | Vì sao (V3) |
|---|---|---|
| Recall vết @ IoU 0,5 (có R@10 khi có điểm) | **≥ 0,50** | nháp có ích khi ít nhất nửa số vết đã có box để sửa; mốc cũ LVL RF-DETR R@10 0,52 (thước v1.5, chỉ tham chiếu) |
| Precision box @ IoU 0,5 | **≥ 0,30** | không quá ~2 box sai cho 1 box đúng → xoá nhanh hơn vẽ (V3, đo lại ở S1-004) |
| Báo nhầm trên ảnh good | báo, **không** làm cổng | ảnh good chưa xác nhận đủ (SRS-DATA-014) |
**Quyết:** **YES** khi **cận dưới KTC 95 %** của cả hai ≥ ngưỡng · **NO** khi cận trên của một trong hai < ngưỡng · còn lại **INCONCLUSIVE** → thêm gold / thêm vòng (QĐ 19), không gọi YES. Kèm báo (b) theo lớp (ACC-04 b).

### 3.7 KTC + lớp ít vết (SRS-CS-010 · QĐ 11 · E10 a)
- **KTC 95 % bootstrap theo nhóm** (đơn vị độc lập §3.2), **2.000 lần, seed cố định** ghi trong config; tỉ lệ đơn trên đơn vị độc lập → Wilson.
- Lớp có **< 30 vết độc lập** trong tập đang chấm → **"chưa đủ để kết luận"**, vẫn báo số, không làm cổng. Hydro hiện: bent 15 · welded 17 · long scratch 24 · crushed 29 (EXP-000).

### 3.8 So sánh hai ứng viên — 3 trạng thái (BH-M5 · SRS-S2-004 · S1-004)
- **Hiệu ghép cặp** (paired bootstrap theo nhóm, cùng tập, cùng thước): ứng viên mới − mốc.
- **ĐẠT** = cận dưới KTC 95 % của hiệu **> 0** và hiệu ≥ **δ = 0,03** (V3) trên chỉ số chính · **KHÔNG ĐẠT** = cận trên ≤ 0 · còn lại **INCONCLUSIVE**.
- S1-004 dùng thêm **giờ người** (phút / ảnh, phút / vết — S1-007): ĐẠT khi giờ **−20 %** so mốc vẽ tay **và** recall vết lớp đủ vết **không giảm** (cận dưới hiệu ≥ −0,03).
- **Tập dùng:** chọn cấu hình / checkpoint / ngưỡng trên **validation trong phần train**; giữ / bỏ trên **trung bình phần chấm k-fold** (QĐ 15); **holdout một lần** khi bàn giao (CS-009, ACC-05), có **sổ lượt đọc** (BH-M7 / M8).
- Mọi thay đổi đo trên **cùng thước** với mốc (E11-5); đổi thước → FID-000 phiên bản mới + chấm lại mốc.

**Đầu ra code (khi làm FID-005):** hàm `match(pred, gold, iou, by_class)` · `recall_vet()` · `r_at_k(k=10)` · `bootstrap_ci(groups, n=2000, seed)` · `good_enough()` · `compare()` → JSON có ghi phiên bản FID-000 dùng để chấm.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy; số + đơn vị đếm)
FID này DONE khi: (1) Andy duyệt §3.6 ngưỡng (hoặc sửa) + δ §3.8 · (2) code `score` (FID-005) qua **toàn bộ test canary §5** · (3) mọi README EXP sau trích "thước FID-000 vX.Y" trong khối E11.

## 5. Test / phép đo (test nào, phá thử nào, ghi kết quả vào ALN-RECORD nào)
Test canary (`tests/test_score.py`, viết cùng FID-005), số tính tay:
- Ghép: 2 gold · 3 pred → Hungarian chọn đúng cặp (không tham lam) · IoU 0,49 không ghép, 0,5 ghép · khác lớp không ghép khi `by_class`.
- Vết tìm thấy: vết 3 khung, trúng 1 khung → tìm thấy; trúng 0 → không.
- R@10: 12 box, vết đúng ở hạng 11 → không tính; sau NMS lên hạng 9 → tính.
- Bootstrap: cùng seed ra cùng KTC; nhóm 1 phần tử → Wilson.
- Good enough: 3 ca YES / NO / INCONCLUSIVE dựng sẵn; lớp 29 vết → "chưa đủ" và không ảnh hưởng cổng.
- So sánh: hiệu +0,05 KTC [0,01; 0,09] → ĐẠT · [−0,02; 0,06] → INCONCLUSIVE · [−0,08; −0,01] → KHÔNG ĐẠT.
- Holdout: `compare()` trên tập có cờ holdout đã đọc → từ chối (CS-009).

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Good enough: recall vết ≥ 0,50 và precision ≥ 0,30, quyết theo cận KTC — đồng ý?** (**khuyến nghị: đồng ý, chạy EXP-004 lát mỏng xong xem lại một lần**, đổi = FID-000 v0.2 trước khi chấm chính thức.)
2. **δ = 0,03 cho "tốt hơn"** khi giữ / bỏ model — **khuyến nghị đồng ý**.
3. **LineVue đếm KTC theo cụm @ 30** cho tới khi FID-002 có mã vết thật — **khuyến nghị đồng ý**.
4. Rủi ro: 4 / 7 lớp Hydro < 30 vết → cổng chủ yếu dựa vào spaced / deposit / broken; holdout ~15 % còn rất ít vết lớp hiếm (FID-001 phải phân tầng).
5. Rủi ro: ngưỡng 0,50 / 0,30 chưa có số đo AutoLine (V3) → INCONCLUSIVE nhiều ở vòng đầu là bình thường.
6. **Số chính dùng ghép nào: IoU 0,5 (bảng E10, chuẩn VOC) hay ghép tâm 1–1 (AIMS E11-3 / BH-M2)?** Hai câu trong AIMS đang nói khác nhau. **Khuyến nghị: IoU 0,5 là số chính** (chuẩn công khai, so được với bên ngoài; box Hydro chỉ 3 / 3.864 cạnh < 16 px), **ghép tâm 1–1 báo kèm bắt buộc**. Sửa câu E11-3 trong AIMS cho khớp sau khi Andy chọn.
Bài học áp dụng: `ALN-REF-008 BH-TOP1` (thước cố định) · `BH-M1` (đơn vị đếm + vết nhỏ) · `BH-M2` (ghép 1–1) · `BH-M3` (IoU theo cỡ box) · `BH-M4` (nguồn thước) · `BH-M5` (3 trạng thái + KTC) · `BH-M6` (code chấm khớp đặc tả, test ca biên — §5) · `BH-M7 / M8` (chọn trên validation, holdout một lần) · `BH-M9` (giao nhau theo video = 0 — FID-001 / 002 kiểm) · AIMS E10 / E11. Mã BH ở `docs/records/references/ALN-REF-008/BAN_GIAO_DAY_DU_AUTOLINE_v1.3.md`.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Bản đầu (Andy tin #87 "ALN-FID-000"; đầu vào ALN-EXP-000 v1.0 — đơn vị đếm, cỡ box, lớp ít vết) |
