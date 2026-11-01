# ALN-FID-001 — Chia gold Hydro: 5-fold theo cụm, khung sạch, vùng đệm tạm, tệp khoá
ID: ALN-FID-001 | Version: v1.3 | Status: DRAFT (v1.2 DONE vẫn hiệu lực tới khi duyệt; phép chia đã khoá không đổi) | Date: 2026-10-30
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-009, SRS-CS-010, SRS-CS-011 | Bước pipeline: 5 · J02
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/split/hydro.py` (mới) + `tests/test_split_hydro.py` · đầu ra `projects/autoline/split/`
Dự án: AutoLine (project_id: autoline)
Đầu vào: ALN-FID-000 v0.5 · [ALN-EXP-012](../../experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/README.md) lượt chính thức 1 · [ALN-EXP-013](../../experiments/ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO/README.md) · [ALN-RPT-007](../records/reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/README.md) · QĐ 25, 26, 29, 33, 35, 36

## 1. Mục tiêu (1–2 câu)
Tạo **một tệp phân chia Hydro duy nhất, khoá sha256**, cho cả 193 nhóm, trước khi có bất kỳ model nào. Mọi lệnh train và chấm chỉ đọc tệp này (SRS-CS-003). Hydro **không có holdout** (QĐ 25); holdout là gold khách.

## 2. Phạm vi — làm / không làm
**Làm:** đọc nhãn chuyên gia · dựng nhóm + cụm · gán 5 fold · gán khung sạch · xuất manifest + tệp khoá · ghi cỡ đệm tạm · kiểm toàn vẹn · test.

**Không làm:** chia LineVue (FID-002) · code `score` (FID-005) · tô nền, cắt thước (FID-003, QĐ 33) · thu gọn khung Hydro (QĐ 22 B1) · train.

## 3. Cách làm (đầu vào → xử lý → đầu ra; lệnh / model / cấu hình)
Số trong mục này: EXP-012 lượt chính thức 1, README §4, `results/ket_qua_exp012.json` (V0), trừ khi ghi khác.

### 3.1 Phạm vi + inventory
`data/raw/cableinspect_ad` (ALN-DS-002): 4.798 khung · 2.639 có box · 3.864 box · 193 nhóm · 236 cặp (nhóm, lớp) · 114 cụm. Chạy lại phải khớp 6 / 6, lệch thì không ghi tệp.

### 3.2 Đơn vị độc lập + cấu trúc nhóm
- **Nhóm** = (cáp, `anomaly_id`), gộp mặt A / B và mọi lượt; không bao giờ cắt.
- **Cụm** = thành phần liên thông của các nhóm có chung ≥ 1 khung; là **đơn vị gán**. Liên thông **bắc cầu** (A–B chung khung 1, B–C chung khung 2 → A, B, C một cụm); khung có ≥ 3 nhóm nối tất cả. V0 (CONS-021): dựng lại bằng BFS độc lập ra 114 cụm trùng từng phần tử tệp khoá.
- **Khoá nhóm** = `C{cáp số nguyên}:{anomaly_id}` — **một hàm chung** với FID-005 `data` (FID-005 §3.1); `anomaly_id` chỉ duy nhất trong một cáp. V0: join 2 chiều nhãn ↔ tệp khoá 0 thiếu / 0 thừa / 0 trùng.
- Mỗi nhóm được chấm đúng một lần qua 5 fold (QĐ 25).

### 3.3 Phân tầng
- **S1** tham lam best-of-N, N = 1.000, seed chính `20261029`, rồi bước `repair`. S1 thắng S2: D trung bình 7,67 / 8,60, S2 thắng 3 / 20 seed. **Không chọn seed đẹp nhất.**
- Ràng buộc mỗi lớp ≥ 3 nhóm mỗi fold: do Claude đề xuất (Tin #323), giữ vì có căn cứ khả thi; bent đúng 3 / fold.
- Mức lỗi chỉ báo cáo, không làm mục tiêu (QĐ 26 (5)).

Hàng lớp đếm **cặp (nhóm, lớp)** (cộng 236); dòng cuối đếm **nhóm** duy nhất (cộng 193) — một nhóm nhiều lớp có ở nhiều hàng nhưng chỉ một fold. ≥ 3 / lớp / fold là điều kiện **khả thi**, không phải đủ thống kê (lớp < 30 nhóm vẫn INCONCLUSIVE, FID-000 §3.7).

| Lớp (số cặp) | F0 | F1 | F2 | F3 | F4 |
|---|---|---|---|---|---|
| bent strand | 3 | 3 | 3 | 3 | 3 |
| broken strand | 7 | 6 | 6 | 6 | 6 |
| crushed | 6 | 6 | 5 | 6 | 6 |
| deposit | 8 | 8 | 8 | 7 | 8 |
| long scratch | 4 | 5 | 5 | 5 | 5 |
| spaced strand | 16 | 17 | 16 | 16 | 16 |
| welded strand | 4 | 3 | 3 | 3 | 4 |
| **Số nhóm duy nhất** | 39 | 38 | 38 | 39 | 39 |

**Vai trong mỗi fold (QĐ 26 (2)):** dò hướng dùng train 3 / chọn 1 / chấm 1 (chọn = fold kế tiếp, mod 5). Cấu hình cuối: chọn trong 4 fold train rồi train lại trên 4. Không chọn gì trên fold chấm.

### 3.3b Vai từng lượt — `fold_view` (v1.3, CONS-021 P0.3 / P0.8)
Tệp chia (`fold` + `drop_f0…f4`) là **gán bất biến**; vai là **kết quả theo lượt**. **Một hàm duy nhất** `autoline.split.hydro.fold_view(outer_fold, mode)` sinh vai từng khung; train, chọn, chấm đều gọi hàm này, không tự đọc cột `drop_f*`. Lý do (V0): 684 lượt-khung chấm nằm trong `drop_f{e+1}` — áp nhầm cột fold chọn là mất khung chấm.

Luật, lượt chấm e, fold chọn s = (e + 1) mod 5:
| Khung | `mode = "do_huong"` | `mode = "cuoi"` |
|---|---|---|
| `clean_status` UNKNOWN (không fold) | `UNKNOWN` — không vào vai nào | `UNKNOWN` |
| fold = e | `SCORE` (không bao giờ DROP) | `SCORE` |
| fold ≠ e, `drop_f{e}` = 1 | `DROP_NEAR_SCORE` | `DROP_NEAR_SCORE` |
| fold = s, còn lại | `SELECT` | `TRAIN` |
| fold ∉ {e, s}, `drop_f{s}` = 1 | `DROP_NEAR_SELECT` | `TRAIN` |
| fold ∉ {e, s}, còn lại | `TRAIN` | `TRAIN` |

Số khung từng lượt (V0, `do_huong`; trong ngoặc: khung có box):
| Lượt e | SCORE | SELECT | TRAIN | DROP_NEAR_SCORE | DROP_NEAR_SELECT | UNKNOWN |
|---|---|---|---|---|---|---|
| 0 | 874 (461) | 861 (517) | 1.970 (1.087) | 522 (242) | 539 (332) | 32 |
| 1 | 975 (572) | 1.002 (538) | 1.712 (947) | 668 (398) | 409 (184) | 32 |
| 2 | 1.121 (606) | 769 (430) | 1.829 (1.092) | 560 (279) | 487 (232) | 32 |
| 3 | 926 (513) | 752 (416) | 1.870 (1.084) | 676 (340) | 542 (286) | 32 |
| 4 | 870 (487) | 708 (373) | 2.170 (1.278) | 676 (364) | 342 (137) | 32 |
`cuoi`: TRAIN = 3.370 · 3.123 · 3.085 · 3.164 · 3.220 (lượt 0…4), SCORE / DROP_NEAR_SCORE như trên.

### 3.4 Khung sạch + gán vai
3 trạng thái: `DEFECT_PRESENT` 2.639 · `CONFIRMED_CLEAN` 2.127 · `UNKNOWN_OR_UNOBSERVABLE` 32. **32 khung UNKNOWN không vào tập âm.**

**K1:** khung sạch theo vết gần nhất cùng video, tính theo số khung gốc; bằng nhau → fold nhỏ hơn. K1 và K2 chỉ khác 2 khung, giữ 100 %. `clean_basis = dataset_nominal`; lỗi rất nhẹ có thể sót (R39). **Hoà giữ "fold nhỏ hơn" (QĐ 51):** 122 khung, lý do ghi trong CSV (`assignment_reason = gan_nhat_tie_fold_nho`), truy lại được. `dataset_nominal` ≠ "chắc chắn không lỗi"; UNKNOWN không thành khung âm ở bước nào.

### 3.5 Vùng đệm (R05)
- Vùng đệm là tham số riêng, sha gán cụm → fold không tính nó (QĐ 26 (3)).
- Đơn vị thời gian: |Δ số khung gốc| / 30 (`fps_goc`), **trong cùng video** (video = cáp + mặt + lượt, vd `C01_A01`); khác video không bao giờ tính gần. Hydro không có timestamp, giả định fps không đổi. `drop_f{e}` = khung **vai khác e** nằm trong ±0,5 s quanh **bất kỳ** khung fold e (kể cả khung sạch), không chỉ khung có box. **Cỡ cố định ±0,5 s (QĐ 36), không đo cỡ cuối, không gọi là đủ chặn rò.** Trường `vung_dem_tam_s` trong tệp khoá giữ tên cũ.
- Đệm chỉ đánh dấu `drop` theo fold, không xoá dữ liệu.
- Chi phí: toàn bộ khung vai chấm mất 3.102 **lượt-khung** (cộng 5 cột `drop_f0…f4` = 522 + 668 + 560 + 676 + 676; **2.851 khung duy nhất**, 250 khung drop ≥ 2 lượt) · 2.190 box · 41 cặp (đơn vị đếm của box / cặp theo EXP-012, chưa tách "bị ảnh hưởng" / "mất hẳn" — làm ở README tệp chia khi code `fold_view`), lớp mất nhiều nhất 13 % ở seed chính, 21,7 % ở seed xấu nhất. Chỉ khung có box: 1.742 ảnh · 1.338 box · 18 cặp. **Số chính là "toàn bộ khung vai chấm".**

### 3.6 Gần trùng R08 + thước R14
- **R08 không nghiên cứu (QĐ 35):** rủi ro được chấp nhận, không phải đã kiểm. Đã biết: 0 trùng sha trên kho; gần trùng chưa kết luận (EXP-013 N2 INCONCLUSIVE, 52 ứng viên chưa xem).
- **R14 không chặn khoá chia**, chặn lần train và VLM đầu (FID-003). Thước lộ đã thấy thật (16 / 60 ảnh thử khô, V0).

### 3.7 Toàn vẹn + nguồn gốc (R01–R04, chạy ngay sau khi chia, thất bại thì không ghi tệp)
1. **Nhóm:** mọi nhóm đúng một fold, mọi `anomaly_id` qua lượt và mặt cùng fold.
2. **Khung:** không khung nào mang box của 2 fold.
3. **Cụm:** không cụm nào bị tách.
4. **Đủ:** mỗi ảnh đúng một `source_video`, một vai hoặc `UNKNOWN`; không ảnh thiếu nguồn bị bỏ khỏi kiểm.
5. **Sha:** sha tệp + pixel không trùng khác vai. **V0 (CONS-021 P0.6): code v1.2 chỉ so `file_sha256`**; v1.3 thêm so `image_content_id` (pixel chuẩn hoá, định nghĩa FID-005 §3.1). "Khác vai" = khác fold. Trùng y hệt khác fold → FAIL, không ghi tệp; trùng trong cùng fold → báo số. Gần trùng = R08 `ACCEPTED_RISK` (QĐ 35), không phải PASS.
6. **Vùng đệm:** không khung train nào trong cỡ đệm của khung vai chấm / chọn.

R07 = `NOT_AVAILABLE`, không làm giảm mẫu số. Nối `leak_guard` (FID-013): tệp khoá là đầu vào của điểm chặn `train`; nối dây ở đợt B–D, FID này chỉ cung cấp tệp.

**Đầu ra:**
| Tệp | Nội dung |
|---|---|
| `projects/autoline/split/hydro_split_v1.csv` | mỗi khung 1 dòng (cột **thật**, V0): `tep` · `video` · `khung` · `nhom` · `fold` · `clean_status` · `clean_basis` · `assignment_reason` · `drop_f0…drop_f4`. Không có cột `cum` (v1.2 ghi nhầm); cụm tra từ tệp khoá |
| `projects/autoline/split/split_hydro_lock.json` | danh sách cụm → fold · **sha256** (chỉ tính `fold_cum`) · sha nhãn nguồn · seed · cỡ đệm tạm · phiên bản FID · kết quả kiểm · `r08: ACCEPTED_RISK`. **v1.3 thêm trường** (không đổi `fold_cum` / sha): sha `manifest_sha256.json` ảnh · sha `hydro.py` · sha `requirements.lock` · `group_key: "C{cap}:{anomaly_id}"` · `k1: "gan_nhat, hoa → fold nho"` · `vung_dem: "|Δkhung| / fps_goc, cung video"` · `r07: NOT_AVAILABLE` · kết quả kiểm pixel |

Lệnh: `python -m autoline.split.hydro --config configs/projects/autoline.project.yaml`. Code dùng đúng thuật toán `split_sim.py` EXP-012 và phải **tái lập đúng** `phep_chia_ung_vien.json`. Chạy lại cùng seed + nhãn ra cùng sha256. Đổi tham số → `v2` + phiên bản FID mới, không ghi đè.

### 3.8 Kết luận, giới hạn, điều kiện ALN-028
**Điều kiện khoá, đủ cả 4:** (1) Andy duyệt FID này · (2) test §5 xanh · (3) 6 kiểm §3.7 PASS trên dữ liệu thật · (4) tái lập đúng phép chia ứng viên.

**Giới hạn:** gần trùng khác vai R08 không kiểm (QĐ 35) · không kiểm được tương quan vật lý dọc cáp (R07) và độc lập thật của 114 cụm (R10) · lớp dưới ~30 vết "chưa đủ để kết luận" (SRS-CS-010): bent 15, welded 17, long scratch 24, crushed 29 · không có kết luận `LEAK_FREE`.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy; số + đơn vị đếm)
FID-001 DONE khi đủ 4 điều kiện §3.8, tệp khoá nằm trong git, và README ngắn trong `projects/autoline/split/` ghi số theo lớp × fold + số box `drop`.

## 5. Test / phép đo (test nào, phá thử nào, ghi kết quả vào ALN-RECORD nào)
`tests/test_split_hydro.py`, dữ liệu dựng tay + nhãn thật:
- **Cụm:** A và B chung 1 khung, C riêng → 2 cụm. **(v1.3)** A–B chung khung 1, B–C chung khung 2, A–C không chung → 1 cụm · khung có 3 nhóm → 1 cụm · `anomaly_id` giống nhau ở 2 cáp → 2 nhóm.
- **(v1.3) `fold_view`:** đủ 5 lượt × 2 chế độ: không khung nào vừa SCORE vừa TRAIN / SELECT; khung fold e không bao giờ DROP ở lượt e; UNKNOWN không có vai; số khung từng vai khớp bảng §3.3b; 2 khung gần nhau nhưng khác video → không drop.
- **(v1.3) Sha pixel:** 2 tệp khác byte, cùng pixel, khác fold → FAIL, không ghi tệp.
- **Không cắt nhóm:** nhóm ở 3 lượt, 2 mặt → cùng fold.
- **Phá thử:** cố ý đặt 1 khung vào 2 fold → báo lỗi, **không ghi** tệp; lặp lại cho mỗi kiểm §3.7.
- **Vùng đệm:** cách 15 khung gốc → `drop`; 16 → giữ.
- **Khung sạch:** cách X 5, Y 20 → theo X; bằng nhau → fold nhỏ hơn; UNKNOWN không vào tập âm.
- **Tái lập:** chạy 2 lần cùng seed → cùng sha256; đổi seed → khác; khớp `phep_chia_ung_vien.json`.
- **Khoá:** sửa 1 dòng → kiểm sha256 báo lệch.
- **Nhãn thật:** 6 / 6 số §3.1 · mỗi lớp ≥ 3 nhóm mỗi fold.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Duyệt S1, K1, seed `20261029`, ≥ 3 nhóm mỗi lớp mỗi fold?** (**khuyến nghị: duyệt**.)
2. **Cỡ tạm ±0,5 s, đo trên "toàn bộ khung vai chấm", khoá riêng khỏi gán cụm?** (**khuyến nghị: duyệt**; mất 3.102 ảnh, chốt lại sau Bước 2.)
3. **5 điều kiện khoá §3.8, gồm R08?** (**khuyến nghị: duyệt**, theo QĐ 33.)
4. Rủi ro: số T6 "khung kề" = cách ≤ 3 khung gốc, nên 0 % rò ở ±0,1 s trở lên là do định nghĩa, không phải bằng chứng hết rò.
5. Rủi ro: lớp hiếm chỉ 3 nhóm mỗi fold, số theo lớp sẽ INCONCLUSIVE.
6. Rủi ro: có ảnh gần trùng khác vai thì điểm chấm Hydro cao giả; Andy chấp nhận (QĐ 35).
7. **(v1.3) Duyệt bản sửa theo GPT kiểm chéo (CONS-021):** `fold_view` một hàm, 2 chế độ (§3.3b) · kiểm sha pixel khác fold (§3.7 mục 5) · sửa nhãn bảng / số 3.102 / cột CSV / định nghĩa vùng đệm · tệp khoá thêm trường (không đổi `fold_cum`, sha `774c59f3…`) · test bắc cầu, `fold_view`, sha pixel? (**khuyến nghị: duyệt**; phép chia đã khoá giữ nguyên; code làm cùng đợt `data` FID-005 3a-1.)
8. Rủi ro (v1.3): kiểm sha pixel phải giải mã 4.798 ảnh (~13 GB); nếu ra trùng y hệt khác fold thì phép chia v1 FAIL → `hydro_split_v2`, báo Andy trước.

**Kết quả QĐ 51 (phiên 6, "ĐỒNG Ý CLAUDE"):** K1 hoà giữ "fold nhỏ hơn"; cho viết v1.3 DRAFT. [Nguồn](../records/source/20261030_andy_aln_qd51_k1_giu_cons021_fid001_v13.md)

Bài học áp dụng: `ALN-REF-008 BH-D3 / BH-M9` (giao nhau = 0, kiểm bằng code) · `BH-M7 / M8` (chọn đúng tập) · `BH-TOP1` (khoá trước) · CA-008 (mỗi kiểm phục vụ câu hỏi nào, có việc tiếp) · CA-010 (đối chiếu từng câu kế hoạch với code).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Bản đầu (sau QĐ 23): holdout 20 % cụm · 5-fold theo cụm · tập hiệu chỉnh = fold kế tiếp · khung sạch theo nhóm gần nhất · vùng đệm ±15 · 5 kiểm rò |
| v0.2 | 2026-10-30 | Viết lại theo QĐ 25, 26, 33 + EXP-012 / 013, 8 phần trong §3: bỏ holdout Hydro · S1 + K1 · 3 trạng thái khung · vùng đệm theo thời gian, cỡ tạm · R08 là điều kiện khoá · R14 chuyển FID-003. Bản v0.1 đầy đủ trong git |
| v1.0 APPROVED | 2026-10-30 | **Andy duyệt** (QĐ 34, Tin #375 "ok"): 3 câu §6 |
| v1.1 APPROVED | 2026-10-30 | QĐ 35: bỏ R08 khỏi điều kiện khoá, còn 4 điều kiện |
| v1.2 DONE | 2026-10-30 | QĐ 36: giữ luôn ±0,5 s, không đo cỡ cuối. Đủ 4 điều kiện §3.8; tệp khoá sha `774c59f3…` + README trong `projects/autoline/split/` |
| v1.3 DRAFT | 2026-10-30 | Theo GPT kiểm chéo v1.2 ([CONS-021](../records/consultations/ALN-CONS-021_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID001.md), QĐ 51): V0 phép chia đúng (114 cụm bắc cầu, join 0 / 0 / 0, 0 khung lệch fold) · thêm §3.3b `fold_view` + số từng lượt · kiểm sha pixel (code v1.2 chỉ sha tệp) · sửa cột CSV (không có `cum`), nhãn bảng cặp / nhóm, số 3.102 = lượt-khung (2.851 khung) · định nghĩa vùng đệm · K1 hoà giữ (QĐ 51) · tệp khoá thêm trường · test mới · câu 7–8. Phép chia đã khoá không đổi |
| ghi chú | 2026-10-31 | Sửa chữ theo QĐ 55 (Andy "ok hết"), không đổi nội dung đã duyệt: dòng "Bước pipeline" (AIMS §14.0 L3) |
