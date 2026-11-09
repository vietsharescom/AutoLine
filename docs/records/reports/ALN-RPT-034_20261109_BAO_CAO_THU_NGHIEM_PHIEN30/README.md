# ALN-RPT-034 — Báo cáo các thử nghiệm phiên 30 (08–09/11): lọc rác vòng 1 / 2 · kiểm GO / NO-GO · train lại RF-DETR lượt 1 / 2
ID: ALN-RPT-034 | Version: v0.3 | Status: DRAFT (tổng hợp — Andy đọc) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 193–201 · [ALN-EXP-048](../../../../experiments/ALN-EXP-048_20261108_LOC_RAC/README.md) · [ALN-RPT-033](../ALN-RPT-033_20261108_KIEM_GO_NOGO_ALN199/README.md) · [ALN-EXP-049](../../../../experiments/ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) · [ALN-EXP-050](../../../../experiments/ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/README.md) · bước pipeline 8
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 0

Yêu cầu Andy (09/11, nguyên văn): *"và viết toàn bộ các báo cáo cho kế hoạch thử nghiệm hôm nay."* Mỗi thử nghiệm có README riêng (kế hoạch + kết quả + kết luận); báo cáo này gom lại để đọc một lượt. Mọi số là **V0** (đọc `ket_qua*.json` của từng run). Chi phí cả phiên: **0 USD** — chạy trên CPU / RTX 2060 máy Andy, không gọi GPT (QĐ 201).

## 1. Câu hỏi chung
Mục tiêu AutoLine (QĐ 119): người gán nhãn làm **ít thao tác hơn mà vẫn bắt được nhiều vết thật hơn**. Đường cơ sở hiện hành **B0** trên Q4 (30 ảnh): **4,19 thao tác / ảnh** · R@0,3 0,39 · R tâm 0,77. Phần lớn thao tác là **xoá box rác** (3,07 / 4,19).

## 2. Các thử nghiệm và kết luận
| # | Thử nghiệm | QĐ | Ý tưởng | Kết quả chính (Q4, 3 seed) | Kết luận |
|---|---|---|---|---|---|
| 1 | EXP-048 vòng 1 | 193 | Lọc rác sau detector bằng hình học + điểm | 5,28 thao tác / ảnh (từ B3 không gộp 5,81), mất ~1 % vết | Đạt so B3 không gộp, **chưa thắng B0** |
| 2 | ALN-RPT-033 | 195 / 196 | Kiểm GO / NO-GO trước khi train | Máy chạy được (1 epoch 24 s), score.py đúng; phát hiện **Q4 / E3 cùng 15 video với ảnh train**, model cũ thật là 4 lớp | READY → QĐ 198 train lượt 1 |
| 3 | EXP-048 vòng 2 | 197 | Lọc rác bằng nội dung ảnh (DINOv2), chia công bằng theo video | DINOv2 5,32 vs hình học 5,42 (KTC chứa 0), mất 3,6 % vết | **CHƯA ĐỦ** |
| 4 | EXP-049 (lượt 1) | 198 | Train lại detector: 23 → 33 ảnh + 13 vết Andy xác nhận | B0 4,89 vs 4,19 (KTC > 0 ở 2 / 3 seed); precision 0,13 vs 0,16; R tâm 0,78 vs 0,77 | **KHÔNG ĐẠT — kém hơn**, giữ model cũ |
| 5 | EXP-050 (lượt 2) | 199 / 200 | Như lượt 1 + học vùng rác Andy gán làm nền (22 box → 66 ô) | Chỉ detector: box 4,9 → 4,2 / ảnh, precision 0,13 → 0,17, R tâm 0,78; B0 4,71 (KTC vs lượt 1 chứa 0); vẫn > 4,19 | **KHÔNG ĐẠT — không khác lượt 1** (hướng đúng, chưa chắc) |
| 6 | EXP-051 (lượt 3, nhánh B) | 202 | Âm khó, **bỏ L01** (pilot 23 + 12 vết) — tách nguyên nhân | B0 4,82 vs p23 4,19 (KTC chứa 0 ở 2 / 3 seed, seed 2 kém rõ); so lượt 2 (có L01) lúc tốt lúc kém theo seed | **KHÔNG ĐẠT — ngang p23 theo tiêu chí, trung bình kém**; **L01 không phải nguyên nhân chính** |
| 7 | EXP-052 (nhánh A) | 203 | Pilot + 12 vết, không âm khó, bỏ 7 ô `bat_dinh` | **Hoãn** (QĐ 204 — chẩn đoán trước) | — |
| 8 | EXP-053 (chẩn đoán offline) | 204 | Quét gate theo ảnh / ngưỡng theo box trên dự đoán đã lưu · vết mất theo bước · audit 12 box | Lọc theo box: 4 model gần ngang nhau; gate theo ảnh cho model mới thêm ~20 % ảnh nhận 7 box; mất ½ vết (IoU) ở gate + top-7; 12 box máy ngắn ~3 lần box Andy | **ĐẠT (chẩn đoán)** — nghi phạm chính là **hậu xử lý**, không phải dữ liệu train |
| 9 | EXP-054 (precision theo nguồn) | 205 | Ngưỡng RF theo box chọn trên OOF pilot · phân tích GPT / RF · Q4 1 lần · `_09` theo điểm | Ngưỡng 0,10: pilot −0,13 · Q4 4,19 → 4,03 (P 0,159 → 0,166) · `_09` 17 / 23, −2 box thừa; KTC chạm 0. GPT độc quyền 71 % không trúng; U2 bỏ 52 box RF trúng vết | **KHÔNG ĐẠT — CHƯA ĐỦ BẰNG CHỨNG**; đòn bẩy tiếp: lọc GPT độc quyền · sửa U2 |
| 10 | EXP-055 (lọc GPT độc quyền) | 206 | G0–G2d chọn trên pilot · Q4 1 lần | G2c đạt trên pilot nhưng Q4 không bỏ box nào; G1 (bỏ hết) −0,70 / −0,33 thao tác (pilot / Q4) nhưng R tâm pilot −0,079 | **KHÔNG ĐẠT** — rác lớn nhưng chứa vết RF bỏ sót |
| 11 | EXP-056 (sửa U2) | 206 | Phân loại 52 ca · Ur / Ui ± G1 | 43 / 52 vẫn có GPT đại diện, 9 mất vết; Ur an toàn, −0,04 thao tác (cả 2 tập); +G1 không bù vết | **KHÔNG ĐẠT — CHƯA ĐỦ**; đòn bẩy lớn còn lại = **recall RF** |
| 12 | EXP-059 (gộp 2 sửa an toàn) | 207 | S3 = RF ≥ 0,10 + U2 giữ RF · thao tác theo loại ảnh · gộp nhầm | Pilot 4,63 → 4,46 · Q4 4,19 → 3,99 (P 0,159 → 0,169, 0 vết mất Q4); lợi ở ảnh good; KTC chạm 0 | **KHÔNG ĐẠT — CHƯA ĐỦ BẰNG CHỨNG**; ứng viên cấu hình an toàn (Andy quyết) |
| 13 | EXP-060 (vết chỉ GPT bắt) | 207 | Trích vết mất khi bỏ GPT độc quyền | 18 vết: 15 RF thấy nhưng điểm < 0,30; 11 crushed | **ĐẠT (chẩn đoán)** — lỗi xếp hạng / độ tự tin RF, không phải RF mù |
| 14 | EXP-061 (RF yếu thay GPT độc quyền · ngưỡng crushed) | 208 | Suy luận lại có lớp (khớp 100 %) · B0 / B1 / B1G1 / B2 (B3 / B4 bỏ — lớp RF không tách crushed) | B2 pilot −0,33 so S3, cứu 9 / 15 vết, gộp nhầm +1; Q4 3,99 → 4,02 | **KHÔNG ĐẠT** — hậu xử lý gần hết dư địa; S3 là cấu hình an toàn tốt nhất |

## 3. Bài học xuyên suốt
1. **Lọc sau detector có trần thấp:** cả hình học lẫn DINOv2 chỉ bỏ được ~8–10 % rác ở mức mất vết ≤ 5 %. Rác LineVue (bụi, mốc, kết cấu sợi) và vết mảnh trông giống nhau ở cỡ crop.
2. **Thêm ảnh chưa chắc giúp:** lượt 1 ra nhiều box hơn (3,2 → 4,9 / ảnh khi chỉ detector). Nghi do (a) kiểu nhãn L01 (đoạn ngắn, dày) khác pilot và (b) ngưỡng gate 0,3 chọn cho thang điểm model cũ. → Nhãn gộp phải **cùng quy ước vẽ** (REF-016); đổi model thì phải xét lại gate.
3. **Đánh giá chưa độc lập:** mọi bộ nhãn LineVue (pilot · E2 · E3 · Q4 · L01) cùng 15 video → số Q4 chỉ để chỉ hướng. Chấm độc lập cuối = 10 điểm Andy đã chấm mù ở video `_09` (QĐ 154, một lần) — chưa dùng.
4. **Quy trình:** không giao CVAT cho Andy (QĐ 192 / 198); chỉ máy Andy, không tốn tiền (QĐ 201).

![3 model](../../../../experiments/ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/figs/exp050_so_sanh.png)

![4 model](../../../../experiments/ALN-EXP-051_20261109_TRAIN_KHONG_L01/figs/exp051_so_sanh.png)

**Cập nhật sau EXP-051 (v0.3):** bỏ L01 không làm model tốt lên ổn định → nguyên nhân 3 lượt train lại đều kém `p23` nằm ở phần **chung**: 12–13 vết bổ sung (box máy) · gate 0,3 lệch thang điểm · dao động giữa seed lớn. Ý kiến tư vấn bổ sung GPT + GROK: [ALN-CONS-063](../../consultations/ALN-CONS-063_20261109_CONSULTATION_REPORT_GPT_GROK_SAU_EXP050.md) (QĐ 203).

## 4. Việc tiếp (đề xuất — cần Andy quyết)
Cả 2 lượt train đều **không thắng model cũ**; âm khó kéo lượt 1 về đúng hướng nhưng chưa đủ. Model đang dùng giữ nguyên `p23_hydro1`.
- **Đề xuất 1 (tách nguyên nhân, rẻ — ~30 phút máy Andy, 0 USD):** train **pilot 23 + 13 vết + âm khó, không L01** — nếu thắng / ngang p23 thì nguyên nhân là kiểu nhãn L01; README riêng → Andy duyệt.
- Sau đó: hướng B (cỡ ô / độ phân giải, QĐ 199) — README riêng.
- Chọn lại gate cho model mới: biến thể riêng, chỉ sau khi có kết quả đề xuất 1.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Không thử nghiệm nào trong phiên chấm E3.

## Lịch sử phiên bản
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 DRAFT | 2026-11-09 | Thêm EXP-051 (không L01: L01 không phải nguyên nhân chính) · EXP-052 chờ duyệt · CONS-063 |
| v0.2 DRAFT | 2026-11-09 | Thêm kết quả EXP-050 + đề xuất tách nguyên nhân (không L01) |
| v0.1 DRAFT | 2026-11-09 | Tổng hợp EXP-048 v1 / v2 · RPT-033 · EXP-049 (EXP-050 chờ kết quả) |
