# ALN-EXP-108 — W5b: lớp xếp hạng lại box RF (ranking layer) thay thứ tự điểm RF trước top-7 của Hạng 1
ID: ALN-EXP-108 | Version: v1.0 | Status: DONE — APPROVED QĐ 271 (Andy "ok", Tin #1317); kết quả §5 / §7 | Date: 2026-11-13
Truy vết: SRS-S1-004 · QĐ 92 / 107 / 109 / 161 / 201 / 216 / 227 / 268 / 269 / 270 · [EXP-102](../ALN-EXP-102_20261113_TRUY_VET_MAT_VET_B3/README.md) · [EXP-104](../ALN-EXP-104_20261113_SUA_TOP7_GATE_HANG1/README.md) · [EXP-066](../ALN-EXP-066_20261110_DIEM_PIXEL_CHAM_LAI_RF/README.md) · [EXP-062](../ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) · [ALN-RPT-045](../../docs/records/reports/ALN-RPT-045_20261113_KE_HOACH_CHI_TIET_SAU_TU_VAN/README.md) (W9 gần nhất)
Owner: Andy Phan | Author: Claude | Backlog: ALN-294 · ALN-291 | Yêu cầu: Andy Tin #1315 "vì sao không Ranking layer" · #1316 "ok" (viết README)
Loại: **thử nghiệm học nhẹ** — train mô hình xếp hạng nhỏ (logistic / gradient boosting) trên box RF pilot, **không train lại RF**, không GPT, CPU máy Andy, 0 USD · bước pipeline 8 (Gate 2 → Stage 1)
Số EXP: **108** (EXP-105 / 106 / 107 đã giữ chỗ trong RPT-045 cho W6 / W9 / G3).

## 1. Mục tiêu
Lỗi gốc của nháp Hạng 1 là **điểm RF xếp sai thứ tự**: 7 box được giữ có 61–77 % không trúng vết, còn box đúng vết đứng hạng trung vị 23–34 (EXP-102 / EXP-104). Nới top-k thì rác + gộp dài nối chuỗi (EXP-104 KHÔNG ĐẠT).
**Câu hỏi:** chấm lại mỗi box RF bằng một điểm mới (pixel + hình học + điểm RF) rồi giữ **vẫn 7 box** theo điểm mới — có lấy lại vết mà **không tăng công người**?

Trần lý thuyết (EXP-102, IoU 0,3): xếp hạng hoàn hảo + giữ gate 0,3 → R ≈ 0,87 pilot / 0,79 Q4; + bỏ gate → ≈ 0,95 / 0,97 (hiện 0,42 / 0,38). Tín hiệu đã thấy: EXP-066 điểm pixel P1 tách box trúng / rác AUC 0,72 > RF 0,60 (cả 2 seed; KTC theo video chạm 0 — CHƯA RÕ).

## 2. Dữ liệu
| Bộ | Ảnh / vết | Box RF | Vai trò |
|---|---|---|---|
| Pilot T11 | 23 ảnh / 76 vết / 15 video | RF out-of-fold p23_hydro1, 2 seed (`T.rf_cv`) | **học + chọn** (bỏ-1-video) |
| Q4 | 30 ảnh / 55 vết / 10 video | `runs/ALN-EXP-032/q4/preds/p23_hydro1_s{0,1,2}.json` | **chỉ chẩn đoán, 1 lần**, mô hình học trên cả pilot |
- Đo pixel v3 (`nen_theo_soi_v3.do`, tham số như EXP-066: K 2,5 · dài ≥ 0,15 sợi): **pilot dùng lại** `runs/ALN-EXP-066/pixel/` (23 tệp, kiểm sha); **Q4 đo mới** cùng code / tham số (CPU).
- ⛔ Không E3 (W4) · không nhãn / số LineVue v1.5 (QĐ 92) · gold không train (Q4 không dùng để học).
- Giới hạn: đáp án thiếu vết (≈ 22 % box bị xoá trong mẫu EXP-045 là vết thật chưa vẽ) → nhãn "rác" có nhiễu.

## 3. Cách làm
### 3.1 Nhãn box (như EXP-066)
`trung` = IoU ≥ 0,3 với một vết **hoặc** tâm box trong vết (`tam_trong` + nới như chấm R tâm) · box chỉ nằm trong vùng `bat_dinh` → bỏ khỏi học · còn lại = `rac`. Box xét: **mọi box RF thô** (kể cả dưới gate).

### 3.2 Đặc trưng mỗi box (7, khoá trước)
điểm RF · **P1** tương phản lớn nhất của vết pixel có tâm trong box (0 nếu không có) · P2 \|z\| lớn nhất · P3 số vết pixel trong box · dài / sợi · rộng / sợi · tỉ lệ cạnh. (Sợi: bảng EXP-044 theo video.) DINOv2 **không** dùng ở v0.1 (để W9 nếu cần).

### 3.3 Bộ xếp hạng (từ đơn giản lên)
| Mã | Điểm mới | Học? |
|---|---|---|
| X0 | điểm RF (= Hạng 1, đường cơ sở) | không |
| X1 | P1 (pixel một mình; hoà → điểm RF) | không |
| X2 | hồi quy logistic 7 đặc trưng (chuẩn hoá, C = 1) | có |
| X3 | gradient boosting (`HistGradientBoostingClassifier`, mặc định, max_iter 100) | có |
X2 / X3 học **bỏ-1-video** trên pilot: box của video giữ lại chỉ được chấm bởi mô hình học trên 14 video kia (gộp 2 seed RF khi học, mỗi seed chấm riêng).

### 3.4 Áp vào chuỗi Hạng 1
Thay **điểm dùng để sắp** ở NMS IoU 0,5 + top-k bằng điểm mới (box giữ nguyên toạ độ); dải cáp 8 px + gộp dài 0,5 sợi giữ nguyên. Hai biến thể gate: **G1** gate cả ảnh theo điểm RF 0,3 (như nay) · **G0** không gate. k = **7** (giữ số box như nay); báo phụ k = 5 / 10.
→ 4 bộ × 2 gate = **8 cấu hình chính** (k 7). Cấu hình (X0, G1, 7) = Hạng 1 (phải khớp R 0,421 · thao tác 3,39).

### 3.5 Chọn + chấm (chống lạc quan)
**Bỏ-1-video lồng nhau** trên pilot: với mỗi video giữ lại, chọn cấu hình tốt nhất trong 8 trên 14 video kia (luật EXP-104: thao tác / ảnh thấp nhất trong các cấu hình có R ≥ Hạng 1; ± 0,05 → R cao hơn), dùng điểm X2 / X3 out-of-fold của chính 14 video đó; rồi chấm video giữ lại → **số pilot ngoài mẫu**. Q4: cấu hình chọn trên cả pilot, mô hình học trên cả pilot, chấm 1 lần.
Chấm như EXP-092 / EXP-104 (`cham` EXP-082, IoU 0,3 chính + 0,5): R · P · F1 · thao tác / ảnh (kéo + xoá + vẽ thêm) · thao tác w = 2 · AUC xếp hạng trúng / rác mỗi bộ.

## 4. Tiêu chí (khoá trước — Claude đặt, Andy duyệt; giống EXP-104)
So Hạng 1, pilot **ngoài mẫu**, IoU 0,3:
| Kết luận | Điều kiện |
|---|---|
| **ĐẠT** | R tăng ≥ 0,05 **và** thao tác / ảnh tăng ≤ 0,1 — và Q4 cùng hướng (R không giảm, thao tác ≤ +0,2) |
| **MỘT PHẦN** | R tăng ≥ 0,05, thao tác tăng 0,1 … 0,8 |
| **KHÔNG ĐẠT** | còn lại → giữ Hạng 1; hướng kế: thêm DINOv2-kNN / nhãn W3 (W9) |
ĐẠT → đề xuất QĐ thêm lớp xếp hạng vào `scripts/stage1_lo.py` + `stage1_nhap.yaml` (sha mới) + bộ FINAL; **không tự đổi**.

## 5. Kết luận
**KHÔNG ĐẠT** (§4). 15 / 15 lượt bỏ-1-video chọn lại chính Hạng 1 (X0 · gate 0,3 · 7) → số ngoài mẫu = Hạng 1 (R 0,421 · thao tác 3,39). Không bộ xếp hạng nào có R ≥ Hạng 1 trên video học.

**Vì sao AUC cao hơn mà R không lên:** AUC trúng / rác pilot X1 0,707 · X2 0,703 · X3 0,684 > RF 0,632, nhưng phần tách tốt hơn nằm ở **vùng điểm thấp**; trong **7 box đầu** tỉ lệ trúng ngang RF (0,45–0,49). X1 (pixel) thiên **box to** (top-7 dài trung vị 4,6 sợi so RF 1,9) → gộp dài nối chuỗi, R 0,09. X2 / X3 không thiên to nhưng nhãn học (`trúng` = tâm trong vết **hoặc** IoU ≥ 0,3) lỏng hơn thước chấm (ghép 1–1 IoU ≥ 0,3) → box "trúng tâm" lên top nhưng không ôm sát vết.
X2 gate 0,3 k 7: P 0,52 (> 0,44) · thao tác 3,02 (< 3,39) nhưng R 0,37 (−0,05) — **đổi R lấy ít rác**, không đạt mục tiêu.

## 5b. Đầu ra
`ket_qua.json` (8 cấu hình chính + k phụ × seed × bộ · lượt bỏ-1-video · AUC) · `dac_trung_box.csv` (box × đặc trưng × nhãn × điểm X1–X3) · `RUN_INFO.json` (sha cấu hình, dự đoán RF, đáp án, pixel, code) · Hình: R ↔ thao tác (8 cấu hình, pilot ngoài mẫu + Q4) · ROC trúng / rác X0–X3 · hệ số logistic · thác nước EXP-102 chạy lại cho cấu hình chọn · 4 ảnh mẫu trước / sau.

## 5c. Test trước khi chạy
`tests/test_exp108.py`: (X0, G1, 7) cho đúng box như `stage1_lo` Hạng 1 · đổi điểm sắp không đổi toạ độ box · học bỏ-1-video không thấy box của video giữ lại · đặc trưng tính đúng trên ảnh tổng hợp (P1 = 0 khi không có vết pixel) · chạy lại → cùng kết quả (seed cố định).

## 6. Đánh giá, bài học
- **Lỗi code lượt 1** (`run-20261113t205811z-977956`, LOẠI): ID box trùng giữa ảnh (4.847 box / 317 ID) → điểm lấy nhầm, AUC ~0,50. Sửa ID + assert; lượt chính `run-20261113t210320z-8fb876`. Bài học: test §5c không bắt được vì ảnh tổng hợp chỉ 1 ảnh — thêm assert duy nhất trong code.
- **AUC toàn bộ không phải thước đúng cho top-k:** cần đo tách **ở đầu bảng xếp hạng** (precision@7 / ảnh).
- **Nhãn học phải trùng thước chấm:** học trên `IoU ≥ 0,3 với vết` (không dùng tâm), và chuẩn hoá đặc trưng pixel theo cỡ box (P1 thiên box to).
- Bài học cho EXP-106 (QĐ 272): (1) nhãn = IoU ≥ 0,3 · (2) đặc trưng không thiên cỡ (mật độ / tỉ lệ thay cho max) · (3) chấm precision@7 trước, rồi R / thao tác · (4) DINOv2 + số đo BANG_CHINH là thông tin mới — chưa thử.

## 6a. Rủi ro đã biết
- **Ít dữ liệu:** 76 vết / 15 video; X3 dễ học thuộc → dùng mặc định, không dò siêu tham số; X2 là bộ chính dễ tin hơn.
- **Nhãn rác nhiễu** (đáp án thiếu vết) → mô hình có thể học "không giống vết đã vẽ" thay vì "không phải vết".
- **Pilot ↔ Q4 khác nguồn video**; pixel K 2,5 chưa hiệu chỉnh theo mắt Andy (ALN-223) — EXP-095 cho thấy ngưỡng không chuyển nguồn tốt.
- Đây là **học trên nhãn pilot** — nhãn vận hành, không phải gold (gold E3 không đụng).
- 8 cấu hình × pilot nhỏ → chọn lạc quan; bỏ-1-video lồng nhau giảm rủi ro này.

## 6b. Nguồn lực
CPU: đo pixel Q4 ~20–30 phút + học / chấm ~10 phút · 0 USD · không cần người · ~1 phiên Claude.

## 7. Kết quả (V2 — lượt chính `run-20261113t210320z-8fb876`, RUN_INFO COMPLETED; lượt 1 loại — §6)
Kiểm: 5 test §5c xanh · (X0, gate 0,3, 7) khớp EXP-092 (R 0,4211 · thao tác 3,391).

![kết quả](figs/ket_qua.png)
*Cách đọc: trái / giữa = mỗi chấm 1 cấu hình giữ 7 box (tròn = gate 0,3, tam giác = không gate); ĐẠT phải ở góc trên-trái 2 vạch xám — trống. Phải: AUC trúng / rác (xám) của X1–X3 cao hơn RF, nhưng box top-7 của X1 dài gấp ~2,4 lần (cột đỏ).*

| Cấu hình (k 7) | R pilot | P pilot | Thao tác / ảnh pilot | R Q4 | Thao tác / ảnh Q4 | AUC pilot / Q4 |
|---|---|---|---|---|---|---|
| **X0 RF · gate 0,3 (Hạng 1)** | 0,421 | 0,438 | 3,39 | 0,376 | 2,59 | 0,632 / 0,712 |
| X0 RF · không gate | 0,434 | 0,346 | 4,20 | 0,467 | 3,64 | |
| X1 pixel · gate 0,3 | 0,086 | 0,317 | 3,50 | 0,127 | 1,96 | 0,707 / 0,697 |
| X2 logistic · gate 0,3 | 0,368 | **0,519** | **3,02** | 0,327 | 2,32 | 0,703 / 0,731 |
| X2 logistic · không gate | 0,382 | 0,397 | 3,67 | 0,406 | 3,28 | |
| X3 GBoost · gate 0,3 | 0,178 | 0,333 | 3,65 | 0,242 | 2,26 | 0,684 / 0,733 |

Hệ số logistic (chuẩn hoá, học trên cả pilot): P1 +0,97 · RF +0,36 · P3 +0,31 · dài / sợi −0,51 · rộng / sợi −0,23. Tệp: `ket_qua.json` · `dac_trung_box.csv` · `xh108.py` · `ve.py`.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-13 | DONE — KHÔNG ĐẠT; lượt 1 loại do lỗi ID; bài học nhãn = thước chấm, đo precision@7 |
| v0.1 | 2026-11-13 | DRAFT (Andy Tin #1315 / #1316); APPROVED QĐ 271 |
