# ALN-EXP-048 — Lọc rác cho nháp máy (ALN-209) trên B3 không gộp: giảm thao tác mà không lọc mất defect thật
ID: ALN-EXP-048 | Version: v0.1 | Status: APPROVED (QĐ 192 / 193 — Andy "làm" + "Đồng ý ALN-209"; chạy liền, Andy xem bảng kết quả) | Date: 2026-11-08
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 119 (thước công người / ảnh) · QĐ 173 (máy dưới ngưỡng gắn cờ, người xác minh) · QĐ 188 (máy hỗ trợ) · **QĐ 192 / 193** ([nguồn](../../docs/records/source/20261108_andy_aln_qd193_aln209_truoc_aln199_sau.md)) · [EXP-046](../ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) §4.2 (B3 không gộp: R@0,3 0,51 · R tâm 0,80 · xoá 4,91 / ảnh trên Q4) · [EXP-045](../ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) nhãn Andy | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-048 -- python experiments/ALN-EXP-048_20261108_LOC_RAC/lr.py --buoc chay` | Phần nặng: `runs/ALN-EXP-048/`
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG train detector — chỉ hồi quy logistic nhỏ trên đặc trưng box | Chỉ số chính: **thao tác người / ảnh** trên Q4 kèm **defect thật bị lọc mất**
Stage: 0
Backlog: **ALN-209** · 0 USD · không GPU · không gọi GPT

## 1. Mục tiêu
B3 không gộp (EXP-046 §4.2) bắt vết tốt nhất nhưng nhiều rác (xoá 4,91 / ảnh). Câu hỏi (QĐ 193): **bộ lọc có giảm thao tác so với B3 không gộp mà không lọc mất lượng defect thật không chấp nhận được?** Bộ lọc **không xoá** — box bị lọc = gắn cờ `canh_bao` (QĐ 173); số dưới đây tính như người không phải xem box bị lọc (cận trên lợi ích) + báo riêng defect thật nằm trong nhóm bị lọc.

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy)
- **Box:** đầu ra cuối B3 không gộp (`truy_vet_anh(nms="iou", u2="iou", khe_px=None)`, `stage1_nhap.yaml` còn lại giữ) trên dự đoán đã lưu.
- **Học (dev):** pilot 23 ảnh, seed 0 / 1 (RF out-of-fold). **Nhãn:** (1) **Andy ghi đè** — box trùng (IoU ≥ 0,5) ô EXP-045 nhóm A / B đã gán: `rac_that` → rác · `thuoc_thieu` / `vet_dung` / `hinh_hoc` → có vết · `bat_dinh` → bỏ khỏi học; (2) còn lại **nhãn yếu**: ghép được vết thước pilot + vết `vet_chua_ve` Andy (IoU 0,3 **hoặc** tâm) → có vết, không ghép → rác (yếu: thước thiếu vết → thiên về lọc nhầm, nên ngưỡng giữ chặt). **Không** dùng Q4 để học (QĐ 193).
- **Đặc trưng (không nhìn ảnh người):** nguồn GPT / RF · điểm RF · log rộng / sợi · log cao / sợi · log diện tích / sợi² · tỉ lệ dài / rộng · số box chồng · khoảng cách tâm tới mép dải cáp / sợi.
- **Mô hình:** logistic (chuẩn hoá, `class_weight=balanced`). **Ngưỡng khoá trước:** xác suất có vết out-of-fold (giữ-lại-1-video trên pilot) → `t` lớn nhất sao cho **≤ 5 %** box có vết dev bị lọc (chọn tay).
- **Đánh giá (Q4, 30 ảnh, seed 0 / 1 / 2, thước cũ và thước + audit; cùng ảnh / seed / thước):** bảng bắt buộc QĐ 193 — thao tác / ảnh · xoá / ảnh · R@0,3 · R tâm · **defect thật bị lọc mất** (vết thước ghép được ở B3 không gộp nhưng mất sau lọc) · P@0,3 · **số ảnh xấu đi** (thao tác tăng hoặc mất vết) · **theo video** · KTC 95 % bootstrap video cho chênh thao tác.
- **Kết luận (chọn tay):** **CẢI THIỆN** = thao tác / ảnh thấp hơn B3 không gộp (KTC < 0) **và** vết bị lọc mất ≤ 5 % số vết B3 không gộp đã bắt (cả IoU lẫn tâm) · **CÓ HẠI** = mất > 10 % · còn lại **CHƯA ĐỦ**. So thêm với B0 (đường cơ sở hiện hành). **Không** đổi `stage1_nhap.yaml` — Andy quyết khi xem bảng.
- **Giới hạn:** nhãn ít (dev Andy: 22 rác · 18 có vết · 10 bất định) → phần lớn là nhãn yếu; thước cũ → chỉ hướng; ALN-199 chưa chạy (QĐ 193: tách riêng).

## 3. Cách chạy
Test trước `tests/test_loc_rac.py`: (1) đặc trưng thuần, không đọc tệp · (2) nhãn: Andy ghi đè nhãn yếu · `bat_dinh` bị bỏ · (3) chọn ngưỡng: ≤ 5 % dương bị lọc · (4) lọc không đổi box giữ lại · (5) giữ-lại-1-video không dùng video bị giữ khi học.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung — **không** độc lập theo video. Thí nghiệm này **không** chấm E3 (để dành nghiệm thu cuối 1 lần, QĐ 154 / 192).

## 4. Kết quả — run `040011z-b26f55` (V0, `ket_qua.json`); code `lr.py` + `tests/test_loc_rac.py` (5, đỏ trước)
**Học (pilot, 2 seed):** 359 box (153 có vết · 206 rác; nhãn Andy ghi đè 46 · nhãn yếu 322; 15 video). Ngưỡng khoá `t = 0,309` → out-of-fold: lọc **4,6 %** box có vết · lọc **6,8 %** box rác. Hệ số (chuẩn hoá): điểm RF +0,77 · nguồn GPT +0,58 · cao / sợi +0,30 · rộng / sợi −0,26 · cách mép −0,20 · số box chồng −0,17.
**Bảng bắt buộc QĐ 193 — Q4 (30 ảnh / 55 vết, trung bình 3 seed, thước cũ; thước + audit cùng chiều):**
| Chỉ số | B0 hiện hành (EXP-046 §4.2) | B3 không gộp | **B3 không gộp + lọc** |
|---|---|---|---|
| Thao tác người / ảnh | **4,19** | 5,81 | 5,28 (Δ vs B3kg −0,53 / −0,80 / −0,27, KTC 95 % video < 0 cả 3 seed) |
| Xoá rác / ảnh | 3,07 | 4,91 | 4,37 |
| R@0,3 | 0,388 | **0,509** | 0,503 |
| R tâm | 0,770 | **0,800** | 0,794 |
| P@0,3 | **0,159** | 0,146 | 0,159 |
| Box / ảnh | 4,53 | 6,50 | 5,93 |
| Defect thật bị lọc mất | — | — | **1,2 % (IoU) · 0,8 % (tâm)** (~0,3 vết / seed) |
| Ảnh xấu đi | — | — | 0,3 / 30 ảnh / seed |
Theo video: `ket_qua.json` → `chi_tiet` (giảm thao tác ở đa số video).
## 5. Kết luận: **CẢI THIỆN so B3 không gộp** (theo tiêu chí §2: thao tác giảm, KTC < 0; mất ≤ 5 %) — **nhưng chưa thắng B0**
- So **B3 không gộp**: lọc bớt ~0,57 box rác / ảnh, giảm 0,53 thao tác / ảnh, mất ~1 % vết → đạt.
- So **B0 hiện hành**: B3 không gộp + lọc **bắt nhiều vết hơn** (R@0,3 0,39 → 0,50; tâm 0,77 → 0,79) nhưng **tốn thêm ~1,1 thao tác / ảnh** (4,19 → 5,28). Câu hỏi QĐ 193 ("nhiều defect thật hơn với ít thao tác hơn") — **chưa đạt cả hai cùng lúc**. **Không đổi `stage1_nhap.yaml`.**
## 6. Đánh giá, bài học
- Bộ lọc chỉ dùng **đặc trưng hình học + điểm** (không nhìn nội dung ảnh) → tách rác yếu: ở ngưỡng giữ ≤ 5 % vết, chỉ lọc được 6,8 % rác. Muốn giảm mạnh phần xoá (4,4 / ảnh) cần đặc trưng **nội dung ảnh** của box (vd DINOv2 crop — hạ tầng EXP-043) học trên nhãn rác / vết Andy + nhãn yếu — bước tiếp theo của ALN-209.
- Nhãn chủ yếu là **nhãn yếu từ thước cũ** (thước thiếu ~30 % vết → một phần "rác" thật ra là vết) → bộ lọc thiên về giữ lại; khi có thước pilot sửa (task 59, không bắt buộc) hoặc model mới (ALN-199) phải chạy lại.
- ALN-199 chưa chạy — đúng QĐ 193 (tách riêng).
## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE (vòng 1) | 2026-11-08 | Chạy `040011z-b26f55`: đạt so B3 không gộp (−0,53 thao tác / ảnh, mất ~1 % vết) · chưa thắng B0 (thao tác 5,28 vs 4,19; R@0,3 0,50 vs 0,39) · bước tiếp: đặc trưng nội dung ảnh (DINOv2) |
| v0.1 APPROVED | 2026-11-08 | Kế hoạch theo QĐ 192 / 193 (chạy liền; Andy xem bảng) |
