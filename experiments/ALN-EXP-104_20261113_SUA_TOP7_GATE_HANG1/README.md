# ALN-EXP-104 — W5: sửa top-7 + gate cả ảnh của nháp Hạng 1 (B3 chỉ RF) — lấy lại vết bị mất mà không tăng công người
ID: ALN-EXP-104 | Version: v1.0 | Status: DONE — APPROVED QĐ 270 (Andy "duyệt", Tin #1314); kết quả §5 / §7 | Date: 2026-11-13
Truy vết: SRS-S1-004 · QĐ 107 / 109 / 161 / 201 / 227 / 250 / 268 / 269 · [EXP-102 v1.0 §7](../ALN-EXP-102_20261113_TRUY_VET_MAT_VET_B3/README.md) · [EXP-092](../ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/README.md) · [ALN-RPT-045 §4 / §5 (W5)](../../docs/records/reports/ALN-RPT-045_20261113_KE_HOACH_CHI_TIET_SAU_TU_VAN/README.md) · [CONS-065 §0A.4](../../docs/records/consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md)
Owner: Andy Phan | Author: Claude | Backlog: ALN-293 · ALN-291 | Yêu cầu: Andy Tin #1311 "Top-7 làm gì mà giết hết" · #1312 "Gate cả ảnh vì sao không chỉnh sửa" · #1313 "viết README W5 (EXP-104) theo hướng này"
Loại: **đo / chọn tham số** — không train, không GPT, không chạy lại model, CPU máy Andy, 0 USD · bước pipeline 8 (Gate 2 → Stage 1)

## 1. Mục tiêu
EXP-102 cho thấy RF thô phủ 95–97 % vết, nhưng nháp Hạng 1 chỉ còn R 0,42 (pilot) / 0,38 (Q4) vì 2 luật:
- **Top-7** (57–64 % vết mất): ~120 box / ảnh vào, giữ 7; box đúng vết đứng hạng trung vị 23–34; 7 box giữ chỉ 23–39 % trúng vết.
- **Gate cả ảnh 0,3** (13–28 % vết mất): bỏ trắng 7 / 23 ảnh pilot · 14 / 30 ảnh Q4; điểm cao nhất của các ảnh đó trung vị 0,12 / 0,21.

EXP-092 đã bỏ **cùng lúc** gate + gộp dài: R lên 0,53 / 0,52 nhưng thao tác / ảnh 3,39 → 6,04 / 2,59 → 5,86. Chưa thử **hạ** gate, **nới** top-k, hay **ngưỡng điểm từng box**, và chưa thử **kết hợp**.

Câu hỏi: **có tổ hợp gate × giới hạn box nào lấy lại vết (R tăng) mà thao tác người / ảnh không tăng (hoặc giảm)?**

## 2. Dữ liệu (dùng lại — QĐ 227)
Như EXP-102 §2: pilot 23 ảnh / 76 vết (11 video, RF out-of-fold 2 seed) — **chọn tham số** · Q4 30 ảnh / 55 vết (10 video, 3 seed) — **chỉ chẩn đoán, chạy 1 lần sau khi khoá tham số**. Dự đoán RF đã lưu, mask dải cáp + bảng sợi như EXP-092. ⛔ Không E3 (để W4) · không nhãn LineVue v1.5 (QĐ 92).

## 3. Cách làm
### 3.1 Lưới tổ hợp (ghi trước khi chạy, không thêm sau)
Chuỗi giữ nguyên Hạng 1 (NMS IoU 0,5 · U2 IoU · dải cáp 8 px · gộp vết dài 0,5 sợi), chỉ đổi 3 tham số:
| Tham số | Giá trị | Ghi chú |
|---|---|---|
| Gate cả ảnh | **không gate** · 0,10 · 0,20 · 0,30 (hiện hành) | điểm cao nhất ảnh < gate → bỏ trắng ảnh |
| Ngưỡng điểm từng box (trước NMS) | không · 0,05 · 0,10 · 0,15 · 0,20 | bỏ box điểm thấp, không bỏ cả ảnh |
| Giới hạn số box / ảnh (sau NMS) | 7 (hiện hành) · 10 · 15 · 20 · không giới hạn | top-k theo điểm |
= 4 × 5 × 5 = **100 tổ hợp**; tổ hợp (0,30 · không · 7) = Hạng 1 hiện hành (phải khớp EXP-092 / EXP-102: pilot R 0,421 · thao tác 3,39).

Không làm ở EXP-104 (để sau nếu không đạt): xếp hạng lại box bằng số đo pixel (EXP-066) · giới hạn theo chiều dài dải cáp · bộ lọc rác học (W9).

### 3.2 Chấm (như EXP-092 / EXP-082 — cùng hàm `cham`)
IoU 0,3 chính (QĐ 161) + IoU 0,5 · ghép 1–1 `score.match`. Mỗi tổ hợp × seed: TP · FP · R · P · F1 · **thao tác / ảnh = kéo + xoá + vẽ thêm** (EXP-078). Thêm **thao tác có trọng số** `xoá + kéo + w × vẽ thêm` với w = 2 (vẽ 1 box ≈ 2 lần xoá — giả định RPT-039; số thật chờ W2).

### 3.3 Chọn tổ hợp — chống chọn lạc quan trên pilot
**Bỏ-1-video trên pilot (11 video):** với mỗi video giữ lại, chọn tổ hợp tốt nhất trên 10 video còn lại theo luật dưới, rồi chấm trên video giữ lại; cộng số trên 11 lượt = **số pilot ngoài mẫu**. Tổ hợp vận hành đề xuất = tổ hợp được chọn nhiều nhất (hoặc chọn trên cả 11 video nếu các lượt đồng ý).

Luật chọn (Claude đặt): **thao tác / ảnh thấp nhất trong các tổ hợp có R ≥ R Hạng 1**; bằng nhau (± 0,05) → R cao hơn.

### 3.4 Đáp án thiếu vết
Box "rác" (FP) có thể là vết thật chưa vẽ (≈ 22 % box bị xoá trong mẫu EXP-045). Báo thêm **FP sau trừ ước 22 %** như cận dưới công xoá. Không đổi luật chọn vì số này (nhãn W3 chưa có — **lệch RPT-045 §4**: W5 đáng ra chờ nhãn W3; Claude đề xuất chạy trước vì EXP-102 đã chỉ đúng 2 luật, Andy quyết).

## 4. Tiêu chí (khoá trước — ngưỡng Claude đặt, Andy duyệt)
So **Hạng 1 hiện hành**, trên số **pilot ngoài mẫu** (§3.3), IoU 0,3:
| Kết luận | Điều kiện |
|---|---|
| **ĐẠT** | R tăng ≥ 0,05 **và** thao tác / ảnh không tăng (≤ +0,1) — và Q4 cùng hướng (R không giảm, thao tác ≤ +0,2) |
| **MỘT PHẦN** | R tăng ≥ 0,05 nhưng thao tác tăng +0,1 … +0,8 / ảnh (đổi R lấy công — Andy chọn) |
| **KHÔNG ĐẠT** | không tổ hợp nào tăng R ≥ 0,05 với thao tác ≤ +0,8 → giữ Hạng 1; bước kế = xếp hạng lại / lọc rác (W9) |
ĐẠT → đề xuất QĐ đổi `configs/stage1_nhap.yaml` (sha mới) + bộ FINAL; **không tự đổi**.

## 5. Kết luận
**KHÔNG ĐẠT** (§4). Pilot ngoài mẫu (bỏ-1-video): tổ hợp chọn R 0,408 · thao tác 3,52 / ảnh so Hạng 1 R 0,421 · 3,39 — **R giảm, công tăng**. Ngay cả trong mẫu, không tổ hợp nào có R ≥ 0,471 (+0,05) với thao tác ≤ 3,49 (+0,1). Giữ Hạng 1 (`stage1_nhap.yaml` không đổi).

**Phát hiện chính:** top-7 không chỉ cắt vết — nó còn **che lỗi của gộp vết dài**. Nới top-k (gate 0,3): R pilot 0,42 (k 7) → 0,44 (10) → 0,41 (15) → 0,34 (20) → **0,05 (không giới hạn)**; khi không giới hạn, ~140 box / ảnh bị gộp dài **nối chuỗi thành 1–2 box cao gần hết ảnh** (cao trung vị 901 px, TB 42 box con / box gộp — kiểm 12 ảnh pilot seed 0). → Muốn nới top-k phải **sửa gộp dài trước** (giới hạn chiều dài / số box con / chỉ gộp box cùng đường mảnh).

## 5b. Đầu ra
`ket_qua.json` (100 tổ hợp × seed × bộ) · `lovo_pilot.json` (tổ hợp chọn mỗi lượt + số ngoài mẫu) · `RUN_INFO.json` (sha cấu hình, dự đoán, đáp án, code) · Hình: mặt R ↔ thao tác / ảnh (mỗi chấm 1 tổ hợp, Hạng 1 và tổ hợp chọn đánh dấu) · bảng 10 tổ hợp đầu · thác nước EXP-102 chạy lại cho tổ hợp chọn (vết còn mất ở đâu) · 4 ảnh mẫu trước / sau.

## 5c. Test trước khi chạy
`tests/test_exp104.py`: tổ hợp (0,30 · không · 7) cho đúng box như `stage1_lo` Hạng 1 · gate None / ngưỡng / top-k = None chạy đúng trên ảnh tổng hợp · số box không tăng khi siết tham số · bỏ-1-video không dùng video giữ lại khi chọn.

## 6. Đánh giá, bài học
- EXP-102 quy 57–64 % vết mất cho top-7 là **đúng theo thứ tự chuỗi**, nhưng sửa riêng top-7 không lấy lại được vết — đúng rủi ro "bước tác động lẫn nhau" (GPT, EXP-102 §6a): top-7 đang chặn gộp dài nối chuỗi.
- Hạ gate / ngưỡng điểm chỉ dịch nhẹ trên đường đổi R ↔ công (R +0,01–0,04 đổi lấy +0,2–0,7 thao tác / ảnh) — không có "bữa trưa miễn phí" ở 3 tham số này.
- Bỏ-1-video có tác dụng: tổ hợp tốt nhất trong mẫu (R +0,007 · thao tác −0,17) **không giữ được** ngoài mẫu.
- Q4 cùng tổ hợp: R 0,376 → 0,436 · thao tác 2,59 → 2,72 (chỉ chẩn đoán — pilot ngoài mẫu quyết).
- Việc kế đề xuất (cần README riêng, Andy duyệt): **sửa gộp vết dài** rồi đo lại top-k; hoặc **xếp hạng lại box** (điểm pixel EXP-066) để vết hạng 23–34 lên trong top-k.

## 6a. Rủi ro đã biết
- Pilot nhỏ (76 vết, 11 video) → chênh vài vết đổi kết luận; báo số vết, không chỉ %.
- Thao tác / ảnh tính theo đáp án thiếu vết → công xoá bị đếm dư; w = 2 là giả định (W2 đo thật).
- Q4 đã xem nhiều lần → chỉ chẩn đoán; số chính thức là E3 (W4) sau khi khoá cấu hình mới.
- 100 tổ hợp trên pilot nhỏ → dễ chọn lạc quan; bỏ-1-video giảm nhưng không xoá rủi ro này.

## 6b. Nguồn lực
CPU ~15–30 phút (100 tổ hợp × 5 seed-bộ) · 0 USD · không cần người · ~1 phiên Claude.

## 7. Kết quả (V2 — chạy 2026-11-13, `runs/ALN-EXP-104/run-20261113t204705z-d7e827`, RUN_INFO COMPLETED)
Kiểm trước: 6 test §5c xanh · tổ hợp gốc khớp EXP-092 (R 0,4211 · thao tác 3,391).

![mặt R thao tác](figs/mat_r_thao_tac.png)
*Cách đọc: mỗi chấm xám = 1 tổ hợp; vuông xanh = Hạng 1; sao đỏ = tổ hợp chọn trên cả pilot; vạch xanh lá = ngưỡng ĐẠT (R +0,05 · thao tác +0,1) — ĐẠT phải nằm góc trên-trái của 2 vạch. Hình phải: nới top-k làm R tụt và số box cuối giảm (gộp dài nối chuỗi).*

| Tổ hợp (gate · ngưỡng điểm · top-k) | R pilot | P pilot | Thao tác / ảnh pilot | R Q4 | Thao tác / ảnh Q4 |
|---|---|---|---|---|---|
| **Hạng 1** (0,3 · không · 7) | 0,421 | 0,438 | 3,39 | 0,376 | 2,59 |
| Chọn trên cả pilot (0,1 · 0,15 · 7) — trong mẫu | 0,428 | 0,458 | 3,22 | 0,436 | 2,72 |
| ↳ cùng luật, **ngoài mẫu** (bỏ-1-video, 15 video) | **0,408** | 0,411 | **3,52** | — | — |
| Chỉ bỏ gate (không · không · 7) | 0,434 | 0,346 | 4,20 | 0,467 | 3,64 |
| Hạ gate 0,2 (0,2 · không · 7) | 0,434 | 0,413 | 3,54 | 0,449 | 3,09 |
| Nới top-10 (0,3 · không · 10) | 0,441 | 0,416 | 3,61 | 0,449 | 2,76 |
| R pilot cao nhất với thao tác ≤ +0,8 (không · 0,1 · 10) | 0,461 | 0,405 | 3,67 | 0,527 | 3,32 |
| Không giới hạn box (0,3 · không · ∞) | **0,046** | 0,096 | 4,37 | 0,097 | 2,22 |

Bỏ-1-video: 12 / 15 lượt chọn (0,1 · 0,15 · 7); 3 lượt chọn tổ hợp khác. Tệp: `ket_qua.json` (100 tổ hợp × IoU 0,3 / 0,5 · pilot · Q4 · lượt) · `tv104.py` · `ve.py`.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-13 | DONE — KHÔNG ĐẠT; phát hiện top-7 che lỗi gộp dài nối chuỗi |
| v0.1 | 2026-11-13 | DRAFT (Andy Tin #1311–#1313); APPROVED QĐ 270 |
