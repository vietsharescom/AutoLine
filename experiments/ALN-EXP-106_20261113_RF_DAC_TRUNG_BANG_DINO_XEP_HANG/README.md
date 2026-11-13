# ALN-EXP-106 — W9 kéo sớm: RF box → đặc trưng → số đo BANG_CHINH → DINOv2-kNN → xếp hạng (trên nhãn pilot, giữ 7 box)
ID: ALN-EXP-106 | Version: v1.0 | Status: DONE — APPROVED QĐ 273 (Andy "duyệt", Tin #1324); kết quả §5 / §7 | Date: 2026-11-13
Truy vết: SRS-S1-004 · QĐ 92 / 107 / 109 / 161 / 201 / 227 / 262 / 268 / 271 / **272** · [EXP-108](../ALN-EXP-108_20261113_LOP_XEP_HANG_BOX_RF/README.md) · [EXP-102](../ALN-EXP-102_20261113_TRUY_VET_MAT_VET_B3/README.md) · [EXP-104](../ALN-EXP-104_20261113_SUA_TOP7_GATE_HANG1/README.md) · [EXP-095](../ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) · [EXP-098](../ALN-EXP-098_20261112_LUAT_SCRATCH_THUOC_BOX/README.md) · [EXP-048](../ALN-EXP-048_20261108_LOC_RAC/README.md) · [CONS-065 §0A.3](../../docs/records/consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md) · [ALN-RPT-045 §5 (W9)](../../docs/records/reports/ALN-RPT-045_20261113_KE_HOACH_CHI_TIET_SAU_TU_VAN/README.md)
Owner: Andy Phan | Author: Claude | Backlog: ALN-295 · ALN-291 | Yêu cầu: Andy Tin #1318 (chuỗi RF Box → Feature → BANG_CHINH → DINO-kNN → Ranking) · QĐ 272 (#1319 kéo sớm) · #1321 (chạy không chờ) · #1323 "v01 ok" (viết README)
Loại: **thử nghiệm học nhẹ** — logistic / gradient boosting + kNN trên box RF pilot; không train lại RF, không GPT; CPU + GPU máy Andy (DINOv2), 0 USD · bước pipeline 8 (Gate 2 → Stage 1)

## 1. Mục tiêu
Kiến trúc đích CONS-065 §0A.3: box RF → đo đặc trưng → tra BANG_CHINH → DINOv2-kNN → **giữ / loại / báo người**. EXP-108 (chỉ đặc trưng pixel + hình học) KHÔNG ĐẠT: AUC trúng / rác 0,70 > RF 0,63 nhưng **7 box đầu không tốt hơn**; pixel P1 thiên box to; nhãn học lỏng hơn thước chấm.
**Câu hỏi:** thêm **số đo đặc tính BANG_CHINH** và **DINOv2-kNN** (thông tin RF / pixel không có), sửa 3 lỗi của EXP-108 — có đưa được box đúng vết vào **7 box giữ** (R tăng, công người không tăng)?
Đồng thời đo riêng **phần đóng góp** của từng khâu (BANG_CHINH · DINO) để biết khâu nào đáng giữ.

## 2. Dữ liệu
Như EXP-108: **pilot** 23 ảnh / 76 vết / 15 video, RF out-of-fold 2 seed — **học + chọn** (bỏ-1-video) · **Q4** 30 ảnh / 55 vết / 10 video, 3 seed — **chỉ chẩn đoán, 1 lần**, mô hình + kho học trên cả pilot. Pixel v3: dùng lại `runs/ALN-EXP-066/pixel/` + `runs/ALN-EXP-108/pixel_q4/` (kiểm sha).
- ⛔ Không E3 (W4) · không nhãn LineVue v1.5 (QĐ 92) · gold không train · Q4 không vào kho kNN.
- **BANG_CHINH chưa duyệt** (61 dòng: REVIEW 27 · TẠM 21 · CHỜ ANDY REVIEW 12 · CHƯA 1 · APPROVED 0; chỉ scratch có số LineVue) → **chỉ lấy số đo, không dùng ngưỡng / luật** của bảng (Andy Tin #1321 / #1322). Luật chặn cứng từ bảng: chờ ALN-281 / 276.
- Giới hạn: đáp án thiếu vết (≈ 22 % box xoá trong mẫu EXP-045 là vết thật chưa vẽ) → nhãn âm có nhiễu; nhãn pilot **không có lớp** → EXP-106 v0.1 chỉ xếp hạng trúng / rác, **chưa gọi lớp**.

## 3. Cách làm
### 3.1 Box xét + nhãn (sửa bài học EXP-108 #1)
Box = box RF **sau NMS IoU 0,5** (EXP-102: NMS không làm mất vết nào) của mọi ảnh, **không gate** (gate là biến thể ở §3.5). Nhãn **y = 1 khi IoU ≥ 0,3 với một vết** (đúng thước chấm; **không** dùng "tâm trong vết") · box chỉ nằm trong vùng `bat_dinh` → bỏ khỏi học · còn lại y = 0.

### 3.2 Ba nhóm đặc trưng (khoá trước)
| Nhóm | Đặc trưng | Nguồn code |
|---|---|---|
| **A — RF + hình học + pixel (sửa thiên cỡ, bài học EXP-108 #2)** | điểm RF · dài / sợi · rộng / sợi · tỉ lệ cạnh · **P1** tương phản lớn nhất · **mật độ vết pixel** = số vết pixel / diện tích box (sợi²) · **tỉ lệ diện tích box có vết pixel** | `xh108.dac_trung` + bổ sung |
| **B — số đo BANG_CHINH (không ngưỡng)** | z so nền cùng ảnh của: độ nhám \|Laplace\| · năng lượng cạnh · b* · L* p10 · L* p90 · tỉ lệ pixel sáng · tỉ lệ pixel tối · hướng vân lệch sợi · coh · C* — đo trên **lõi box 70 % ∩ dải cáp**, nền = 6 cửa sổ cùng ảnh (thước EXP-095 / EXP-098) | `EXP-095 do_dac_trung.do_khung` |
| **C — DINOv2-kNN** | CLS DINOv2-small (`models/dinov2_small`, crop box +25 %, 224 px, chuẩn hoá ImageNet — như EXP-048) · điểm kNN = tỉ lệ có trọng số 1 / khoảng cách của box y = 1 trong **K = 5** láng giềng cos gần nhất, **kho = box của các video học** (không bao giờ cùng video với box được chấm) | `EXP-048 lr._nhung_dino` |

### 3.3 Bộ xếp hạng (từ đơn giản lên — đo đóng góp từng khâu)
| Mã | Đặc trưng | Mô hình |
|---|---|---|
| X0 | điểm RF (Hạng 1) | — |
| LA | A | logistic (chuẩn hoá, C = 1) |
| LAB | A + B | logistic |
| LAC | A + C | logistic |
| **LABC** | A + B + C (= chuỗi Andy) | logistic |
| GABC | A + B + C | HistGradientBoosting (mặc định, max_iter 100, random_state 0) |
Học **bỏ-1-video** (gộp 2 seed khi học, kho kNN cũng bỏ video đang chấm).

### 3.4 Chỉ số chính mới (bài học EXP-108 #3): **precision@7**
Tỉ lệ box trúng (IoU ≥ 0,3 với vết) trong **7 box điểm cao nhất mỗi ảnh** (trung bình ảnh có ≥ 1 vết) — đo đúng phần quyết định top-7, thay cho AUC toàn bộ. Báo kèm AUC, R@7 box (số vết có ≥ 1 box trúng trong 7 box đầu / số vết).

### 3.5 Áp vào chuỗi Hạng 1 + chọn
Như EXP-108 §3.4–3.5: điểm mới thay điểm sắp ở NMS + top-k; gate **G1** (theo RF 0,3) / **G0** (không gate); k = 7 (phụ 5 / 10); dải cáp + gộp dài giữ nguyên → 6 bộ × 2 gate = **12 cấu hình chính**; (X0, G1, 7) = Hạng 1 (khớp R 0,421 · thao tác 3,39). Chọn **bỏ-1-video lồng nhau** (luật EXP-104: thao tác / ảnh thấp nhất trong cấu hình có R ≥ Hạng 1; ± 0,05 → R cao hơn) → số pilot ngoài mẫu. Chấm `cham` EXP-082, IoU 0,3 chính + 0,5.

## 4. Tiêu chí (khoá trước — Claude đặt, Andy duyệt)
So Hạng 1, pilot **ngoài mẫu**, IoU 0,3 (như EXP-104 / 108):
| Kết luận | Điều kiện |
|---|---|
| **ĐẠT** | R tăng ≥ 0,05 **và** thao tác / ảnh tăng ≤ 0,1 — và Q4 cùng hướng (R không giảm, thao tác ≤ +0,2) |
| **MỘT PHẦN** | R tăng ≥ 0,05, thao tác tăng 0,1 … 0,8 |
| **KHÔNG ĐẠT** | còn lại |
Chẩn đoán kèm (không quyết): precision@7 của LABC − X0 (KTC 95 % bootstrap theo video) · đóng góp B = LAB − LA · đóng góp C = LAC − LA.
ĐẠT → đề xuất QĐ thêm lớp xếp hạng vào `stage1_lo` + `stage1_nhap.yaml` (sha mới) + bộ FINAL; **không tự đổi**.

## 5. Kết luận
**KHÔNG ĐẠT** (§4). 15 / 15 lượt bỏ-1-video chọn lại Hạng 1 → pilot ngoài mẫu R 0,421 · thao tác 3,39 (không đổi).

- **Chọn 7 box tốt hơn RF** (precision@7: pilot 0,373 → **0,417** với A · Q4 0,226 → **0,300–0,314**; KTC 95 % theo video A+B+C − RF: [−0,036; +0,071] — chưa chắc trên pilot).
- **B (số đo BANG_CHINH) và C (DINOv2-kNN) không thêm gì:** đóng góp precision@7 pilot B −0,032 · C −0,012 (Q4 +0,014 / +0,002).
- **Gộp vết dài làm hỏng lựa chọn mới:** box được chọn (dài hơn, nằm liền trục) bị gộp → box / ảnh 3,3 → ~2,1, R pilot 0,42 → 0,28–0,30. Chẩn đoán phụ (ngoài kế hoạch, §7): **tắt gộp dài** thì A pilot R 0,47 (≈ RF 0,49) · Q4 A+B+C 0,47 (> RF 0,43).
- Q4 (chẩn đoán): A+B+C gate 0,3 tốt hơn Hạng 1 trên cả 3 mặt — R 0,382 vs 0,376 · P 0,375 vs 0,271 · thao tác 2,04 vs 2,59 — nhưng pilot (bộ quyết định) ngược chiều.

## 5b. Đầu ra
`ket_qua.json` (12 cấu hình + k phụ × seed × bộ · lượt bỏ-1-video · precision@7 · AUC · đóng góp B / C) · `dac_trung_box.csv` (box × nhóm A / B / C × nhãn × điểm từng bộ) · `RUN_INFO.json` (sha cấu hình, dự đoán RF, đáp án, pixel, model DINOv2, code) · Hình: precision@7 theo bộ · R ↔ thao tác 12 cấu hình (pilot ngoài mẫu + Q4) · hệ số logistic LABC · 4 ảnh mẫu 7 box giữ trước / sau.

## 5c. Test trước khi chạy
`tests/test_exp106.py`: (X0, G1, 7) = Hạng 1 vận hành · ID box duy nhất trên cả bộ (lỗi EXP-108 lượt 1) · kho kNN không chứa box cùng video với box được chấm · nhãn y = IoU ≥ 0,3 (box trúng tâm nhưng IoU < 0,3 → y = 0) · mật độ vết pixel không tăng theo cỡ box trên ảnh tổng hợp đồng đều · chạy lại → cùng kết quả.

## 6. Đánh giá, bài học
- **Lệch kế hoạch:** (1) nền B = 40 cửa sổ chung / ảnh (cỡ trung vị box) thay 6 cửa sổ riêng / box — ảnh ~120 box dày, không tìm đủ nền riêng; (2) chẩn đoán phụ gộp dài bật / tắt (`chan_doan_gop_dai.json`) chạy thêm sau khi có kết quả, chỉ để hiểu — không dùng cho kết luận; (3) đo B nhanh hơn ước (~1,2 s / ảnh, không phải 1–2 giờ).
- **Gộp vết dài là nút chung** của EXP-104 (nới top-k → nối chuỗi) và EXP-106 (đổi thứ tự → gộp box được chọn). Sửa xếp hạng hay số box đều vướng luật gộp → việc kế nên là **sửa gộp dài trước** (giới hạn chiều dài / số box con / chỉ gộp box cùng đường mảnh), rồi chạy lại A (LA) trên chuỗi đã sửa.
- **BANG_CHINH + DINO chưa giúp** ở bài toán trúng / rác không lớp trên pilot nhỏ; giá trị của chúng (nếu có) có thể nằm ở **gọi lớp** — cần nhãn có lớp (W3) để thử.
- Pilot ↔ Q4 cho hướng khác nhau → pilot nhỏ (15 video) là giới hạn chính; số chính thức chỉ có ở E3.

## 6a. Rủi ro đã biết
- **Ít dữ liệu:** 76 vết / 15 video, 25+ đặc trưng → logistic C = 1 (có điều chuẩn) là bộ chính; GABC dễ học thuộc.
- **Nhãn âm nhiễu** (đáp án thiếu vết) → kNN có thể coi vết chưa vẽ là "rác".
- **Số đo BANG_CHINH** đặt cho từng lớp; 8 / 9 lớp chưa có số LineVue — có thể chỉ thêm nhiễu (đóng góp B sẽ cho biết).
- **Pilot ↔ Q4 khác video;** EXP-095: đặc trưng không chuyển nguồn tốt → Q4 có thể kém hơn pilot.
- Học trên nhãn pilot = nhãn vận hành, không phải gold; E3 không đụng.

## 6b. Nguồn lực
CPU: đo BANG_CHINH ~16 nghìn box (pilot 2 seed + Q4 3 seed, 6 tiến trình) **ước 1–2 giờ** · DINOv2 GPU RTX 2060 **< 10 phút** · học / chấm ~20 phút · 0 USD · không cần người · ~1 phiên Claude.

## 7. Kết quả (V2 — `runs/ALN-EXP-106/run-20261113t211235z-6d9a86`, RUN_INFO COMPLETED)
Kiểm: 5 test §5c xanh · (X0, gate 0,3, 7) khớp EXP-092 (R 0,4211 · thao tác 3,391) · ID box duy nhất (assert).

![kết quả](figs/ket_qua.png)
*Cách đọc: trái — precision@7 (tỉ lệ box trúng trong 7 box đầu) theo bộ xếp hạng; giữa — R ↔ thao tác của chuỗi Hạng 1 với từng bộ (tròn pilot, tam giác Q4); phải — chẩn đoán phụ: R khi gộp dài bật (trơn) / tắt (gạch).*

| Bộ (gate 0,3 · k 7) | AUC pilot · Q4 | prec@7 pilot · Q4 | R pilot | P pilot | Thao tác pilot | R Q4 | P Q4 | Thao tác Q4 |
|---|---|---|---|---|---|---|---|---|
| **X0 RF = Hạng 1** | 0,702 · 0,756 | 0,373 · 0,226 | **0,421** | 0,438 | 3,39 | 0,376 | 0,271 | 2,59 |
| A (logistic) | 0,743 · 0,827 | **0,417** · 0,300 | 0,289 | 0,473 | 3,20 | 0,376 | 0,348 | 2,11 |
| A + B | 0,737 · 0,847 | 0,385 · 0,314 | 0,276 | 0,424 | 3,35 | 0,382 | 0,375 | 2,04 |
| A + C | 0,743 · 0,832 | 0,405 · 0,302 | 0,283 | 0,448 | 3,22 | 0,376 | 0,354 | 2,09 |
| **A + B + C** (chuỗi Andy) | 0,736 · 0,847 | 0,389 · 0,312 | 0,283 | 0,430 | 3,33 | 0,382 | **0,375** | **2,04** |
| A + B + C (gradient boosting) | 0,707 · 0,839 | 0,321 · 0,257 | 0,191 | 0,345 | 3,63 | 0,285 | 0,326 | 2,12 |

Chẩn đoán phụ — R khi **tắt gộp dài** (gate 0,3 · k 7): pilot RF 0,493 · A 0,474 · A+B+C 0,434 · Q4 RF 0,430 · A 0,461 · A+B+C 0,473 (thao tác tăng ~+1,0 / ảnh vì không gộp).
Hệ số logistic A+B+C (chuẩn hoá): RF +0,61 · nhám +0,59 · dài / sợi +0,45 · cạnh −0,49 · lệch hướng −0,35 · P1 +0,33 · coh −0,30 · kNN +0,01. Tệp: `ket_qua.json` · `dac_trung_box.csv` · `chan_doan_gop_dai.json` · `xh106.py` · `ve.py`.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-13 | DONE — KHÔNG ĐẠT; precision@7 tăng nhưng gộp dài làm hỏng; B / C không thêm; chẩn đoán phụ gộp dài |
| v0.1 | 2026-11-13 | DRAFT (QĐ 272 · Andy Tin #1318–#1323); APPROVED QĐ 273 |
