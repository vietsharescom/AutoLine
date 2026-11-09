# ALN-EXP-048 — Lọc rác cho nháp máy (ALN-209) trên B3 không gộp: giảm thao tác mà không lọc mất defect thật
ID: ALN-EXP-048 | Version: v1.2 | Status: DONE (vòng 1 v1.0 · **vòng 2 §2b v1.1 APPROVED QĐ 197 → chạy `044738z-2daade`: CHƯA ĐỦ**, §4b / §5b) | Date: 2026-11-08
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

## 2b. Vòng 2 — lọc theo nội dung ảnh (DINOv2) · v1.1 APPROVED (QĐ 197 · QĐ 194, [nguồn](../../docs/records/source/20261108_andy_aln_qd194_exp048_vong2_dinov2_va_aln199_sau.md))
**Câu hỏi:** thêm đặc trưng nội dung crop box có loại được nhiều rác hơn vòng 1 mà vẫn giữ vết thật không, và đủ để thắng B0 không?

**Mức cần đạt để thắng B0 (tính trước):** B3 không gộp + lọc vòng 1 = 5,28 thao tác / ảnh; B0 = 4,19 → cần giảm thêm **≥ 1,1 thao tác / ảnh**, tức bỏ được khoảng **¼ trong 4,37 lần xoá rác / ảnh** còn lại, với mất vết ≤ 5 %. Vòng 1 ở ngưỡng tương đương chỉ lọc được 6,8 % rác (out-of-fold).

**Phát hiện trước khi chạy (V1, đã kiểm):** pilot 15 video · Q4 13 video · **cả 13 video Q4 đều có trong pilot**. Vòng 1 không học trên ảnh Q4 nhưng **cùng video** → số vòng 1 có thể lạc quan (xem §6). Vòng 2 sửa bằng cách chia ở dưới.

- **Đầu vào cố định:** box B3 không gộp như §2 (cùng dự đoán đã lưu, cùng seed 0 / 1 / 2 trên Q4, seed 0 / 1 trên pilot). Không đổi U2 / NMS / `stage1_nhap.yaml`.
- **Nhãn học (chỉ pilot, như §2):** Andy ghi đè (EXP-045 nhóm A / B; `bat_dinh` bỏ) + nhãn yếu từ thước. Chống "vùng tối = rác" (QĐ 193 §2): (a) báo riêng kết quả khi chỉ học trên **46 nhãn Andy** và khi học **Andy + nhãn yếu**; (b) nhãn yếu "rác" có box chồng (IoU ≥ 0,1) với vết thước hoặc `vet_chua_ve` → **bỏ khỏi học** (dễ là vết thước thiếu).
- **Đặc trưng:** DINOv2-small CLS trên crop box (mở rộng 25 % mỗi cạnh, resize 224, chuẩn hoá ImageNet — như EXP-032 `tp.py` dòng 376–387, `models/dinov2_small`, GPU máy, 0 USD) ± 8 đặc trưng vòng 1.
- **3 nhánh so (QĐ 194 điều kiện 2):** N0 không lọc · N1 hình học + điểm (vòng 1, học lại theo cách chia mới) · N2 DINOv2 (+ hình học). Mô hình: logistic `class_weight=balanced` (như vòng 1) và kNN k = 5 (cos) — 2 biến thể N2, chọn trước theo out-of-fold pilot, không chọn trên Q4.
- **Chia theo video (QĐ 194, khoá trước):** giữ-lại-1-video trên **13 video chung**: với mỗi video v → học trên box pilot các video ≠ v, chọn ngưỡng out-of-fold trong phần học (≤ 5 % box có vết bị lọc), chấm ảnh Q4 của video v. 2 video pilot không có trong Q4 luôn ở phía học. Không có ảnh / video nào ở cả hai phía trong một lượt.
- **Đánh giá (Q4 30 ảnh, thước cũ + thước + audit):** bảng QĐ 193 (thao tác / ảnh · xoá / ảnh · R@0,3 · R tâm · P@0,3 · box / ảnh · vết thật bị lọc mất · ảnh xấu đi · theo video · KTC 95 % bootstrap video) **thêm P@0,5 / R@0,5** (điều kiện 4) · **tách 2 khả năng** (điều kiện 3): % box rác bị lọc / % box có vết bị lọc · **vết bị lọc mất theo lớp** (điều kiện 5) — báo **số đếm** (vòng 1 chỉ ~0,3 vết / seed, tỉ lệ theo lớp sẽ vô nghĩa) kèm hình crop từng vết bị lọc.
- **Kết luận (chọn tay, khoá trước):** so N1 → **CẢI THIỆN** = thao tác thấp hơn N1 (KTC < 0) và mất vết ≤ 5 % · **THẮNG B0** = thao tác ≤ 4,19 **và** R@0,3 ≥ 0,39 **và** R tâm ≥ 0,77 · mất > 10 % = **CÓ HẠI**. Dù THẮNG B0 cũng **không** đổi cấu hình / production — Andy quyết khi xem bảng.
- **Test trước (đỏ trước khi code):** (6) chia giữ-lại-1-video không để video v ở phía học · (7) bỏ nhãn yếu "rác" chồng vết · (8) crop mở rộng nằm trong ảnh · (9) ngưỡng chọn chỉ trên phần học.
- **Sau vòng 2:** lưu kết quả → ALN-199 (README riêng, QĐ 194 điều 2); bộ lọc chạy lại trên detector mới, đánh giá tách riêng.
- **Giới hạn:** thước cũ (thiếu ~22–30 % vết) → chỉ hướng; nhãn Andy ít (46 box); 13 video → KTC rộng.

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
## 4b. Kết quả vòng 2 — run `044738z-2daade` (V0, `ket_qua_v2.json`); code `lr.py --buoc v2` + `tests/test_loc_rac.py` (6)–(9) đỏ trước
**Học:** 368 box pilot (2 seed, 15 video) · Q4 585 box (3 seed, 13 video chung) · DINOv2-small 953 crop 14,2 s (GPU). Giữ-lại-1-video trên 13 video chung; ngưỡng chọn out-of-fold trong phần học (≤ 5 % box có vết bị lọc).
**Chọn biến thể N2 trước (out-of-fold pilot, không nhìn Q4):** bộ "Andy + yếu" → logistic (DINOv2 + hình học) lọc 5,9 % rác / 4,6 % vết; kNN lọc 0 % → **N2 = logistic**. Bộ "chỉ Andy" (37 box: 20 vết · 17 rác): cả hai lọc 0 % trong out-of-fold → quá ít nhãn.

**Bảng — Q4 30 ảnh, trung bình 3 seed, thước cũ (thước + audit cùng chiều):**
| Bộ nhãn · nhánh | Thao tác / ảnh | Xoá / ảnh | R@0,3 | R tâm | P@0,3 | P@0,5 / R@0,5 | Rác bị lọc | Vết bị lọc | Vết mất (IoU · tâm) | Ảnh xấu đi | Δ vs N1 (KTC 95 % video, 3 seed) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N0 không lọc (B3 không gộp) | 5,81 | 4,91 | 0,509 | 0,800 | 0,146 | 0,080 / 0,279 | — | — | — | — | — |
| Andy + yếu · N1 hình học + điểm | 5,42 | 4,51 | 0,503 | 0,794 | 0,155 | 0,086 / 0,279 | 8,0 % | 0,7 % | 1,2 % · 0,8 % (1 · 1 / 3 seed, crushed) | 0,3 | — |
| Andy + yếu · **N2 DINOv2 + hình học** | **5,32** | 4,39 | 0,491 | 0,782 | 0,155 | 0,082 / 0,261 | 9,6 % | 4,9 % | 3,6 % · 2,3 % (3 · 3 / 3 seed: crushed 3 IoU + 1 tâm · deposit 2 tâm) | 1,7 | −0,13 / 0,00 / −0,17 — KTC **chứa 0** cả 3 seed |
| Chỉ Andy · N1 | 4,50 | 3,36 | 0,376 | 0,715 | 0,149 | 0,074 / 0,188 | 25,8 % | 27,1 % | **26 % · 11 %** (22 · 14) | 4,7 | — |
| Chỉ Andy · N2 | 5,73 | 4,83 | 0,509 | 0,800 | 0,148 | 0,081 / 0,279 | 1,6 % | 0 % | 0 | 0 | +1,23 / +1,73 / +0,73 |
| *B0 hiện hành (EXP-046 §4.2)* | *4,19* | *3,07* | *0,388* | *0,770* | *0,159* | | | | | | |
Vết bị lọc mất (N2, Andy + yếu): [figs/v2_vet_bi_loc_N2.png](figs/v2_vet_bi_loc_N2.png) — 2 vết crushed ảnh Q12 (lặp qua seed) + 1 deposit ảnh Q14.
**N1 theo cách chia mới (5,42) kém vòng 1 (5,28)** → xác nhận vòng 1 lạc quan nhẹ do Q4 cùng video pilot.

## 5b. Kết luận vòng 2 (theo tiêu chí khoá §2b): **CHƯA ĐỦ** — DINOv2 không cải thiện rõ so N1; không thắng B0
- So **N1**: N2 giảm 0,10 thao tác / ảnh (5,42 → 5,32) nhưng KTC chứa 0 ở cả 3 seed → **không đạt CẢI THIỆN**; mất vết 3,6 % (≤ 5 %, không CÓ HẠI) nhưng cao hơn N1 (1,2 %).
- So **B0**: 5,32 vs 4,19 thao tác / ảnh → **không THẮNG B0**. Không đổi `stage1_nhap.yaml`, không triển khai bộ lọc.
- **Chỉ 46 / 37 nhãn Andy là quá ít** để học bộ lọc: N1 chỉ-Andy lọc mạnh nhưng mất 26 % vết (CÓ HẠI); N2 chỉ-Andy gần như không lọc.
- Ý nghĩa: nhìn crop box (DINOv2 CLS) **không tách được rác khỏi vết** tốt hơn hình học + điểm trên dữ liệu này — rác LineVue (bụi, mốc, kết cấu sợi) và vết mảnh trông giống nhau ở cỡ crop. Lọc sau detector có trần thấp; đòn bẩy còn lại là **detector tốt hơn** (ALN-199, QĐ 194 / 196) và **nhãn đủ vết** (thước thiếu ~22–30 %).
- Giới hạn: thước cũ · Q4 30 ảnh / 13 video (1–4 ảnh / video) → KTC rộng · nhãn yếu.

## 6. Đánh giá, bài học
- Bộ lọc chỉ dùng **đặc trưng hình học + điểm** (không nhìn nội dung ảnh) → tách rác yếu: ở ngưỡng giữ ≤ 5 % vết, chỉ lọc được 6,8 % rác. Muốn giảm mạnh phần xoá (4,4 / ảnh) cần đặc trưng **nội dung ảnh** của box (vd DINOv2 crop — hạ tầng EXP-043) học trên nhãn rác / vết Andy + nhãn yếu — bước tiếp theo của ALN-209.
- Nhãn chủ yếu là **nhãn yếu từ thước cũ** (thước thiếu ~30 % vết → một phần "rác" thật ra là vết) → bộ lọc thiên về giữ lại; khi có thước pilot sửa (task 59, không bắt buộc) hoặc model mới (ALN-199) phải chạy lại.
- ALN-199 chưa chạy — đúng QĐ 193 (tách riêng).
- **Giới hạn phát hiện sau (phiên 30, V1):** cả 13 video Q4 đều có trong pilot → vòng 1 học pilot / chấm Q4 **không độc lập theo video** (ngưỡng chọn giữ-lại-1-video trên pilot, nhưng mô hình cuối học trên mọi video pilot rồi chấm Q4 cùng video). Số vòng 1 có thể lạc quan; vòng 2 (§2b) chấm lại N1 theo cách chia giữ-lại-1-video.
## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.2 DONE (vòng 2) | 2026-11-08 | QĐ 197 → test (6)–(9) → `lr.py --buoc v2` run `044738z-2daade`: N2 DINOv2 + hình học 5,32 thao tác / ảnh vs N1 5,42 (KTC chứa 0) · mất vết 3,6 % · không thắng B0 4,19 → CHƯA ĐỦ; nhãn chỉ-Andy quá ít |
| v1.1 §2b DRAFT | 2026-11-08 | QĐ 194: vòng 2 DINOv2 (3 nhánh N0 / N1 / N2 · giữ-lại-1-video trên 13 video chung · P / R @0,5 · mất vết theo lớp) · ghi giới hạn vòng 1 (Q4 cùng video pilot) · chờ Andy duyệt |
| v1.0 DONE (vòng 1) | 2026-11-08 | Chạy `040011z-b26f55`: đạt so B3 không gộp (−0,53 thao tác / ảnh, mất ~1 % vết) · chưa thắng B0 (thao tác 5,28 vs 4,19; R@0,3 0,50 vs 0,39) · bước tiếp: đặc trưng nội dung ảnh (DINOv2) |
| v0.1 APPROVED | 2026-11-08 | Kế hoạch theo QĐ 192 / 193 (chạy liền; Andy xem bảng) |
