# ALN-EXP-139 — T47: Đo độ đúng "bám pixel" theo lớp (Reference Pixel GT nhỏ — Hydro trước, LineVue sau): phủ vết trước, chất lượng mask sau
ID: ALN-EXP-139 | Version: v0.3 | Status: APPROVED — **QĐ 359** (Andy Tin #1956 "duyệt và commit" — duyệt chính README v0.3 trong gói GT; chạy theo §7: Hydro trước → cổng Andy) | Date: 2026-11-16
Truy vết: SRS-KT-005 · QĐ 351 B10 / B11 / B13 · QĐ 352 (mã tập RP / LG) · QĐ 354 (FID-000 M7 / M11) · QĐ 355 (Sổ v0.4 3 vùng pixel) · **QĐ 356** · QĐ 222 · QĐ 92 · QĐ 201 · TASK v0.2 **T47** · backlog ALN-336 | Bước pipeline: 8 · lưu đồ ô 14 / 14r (v1.7) · 28a
Yêu cầu: Andy Tin #1890 *"cho tôi giải pháp xây dựng GT theo kiến trúc mới đi từ pixel sau đó người verify"* · Tin #1915 (QĐ 351 B11 "đo bám pixel trước khi dùng") · Tin #1927 gói GT · Tin #1945 lộ trình *"chạy Hydro trước (tận dụng mask có sẵn) → xem số thực tế rồi mới quyết có làm đầy đủ LineVue hay không"* · Tin #1948 *"vì sao phải vẽ mù?"* · Tin #1949 "đồng ý"
Tư vấn: [ALN-CONS-076](../../docs/records/consultations/ALN-CONS-076_20261116_CONSULTATION_REPORT_TONG_HOP_DO_BAM_PIXEL_EXP139.md) (Grok + GPT + thẩm định Claude, v0.2)
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (`LG-HY` ALN-DS-002 · `TR-LV` ALN-DS-003 — đọc qua registry, kiểm sha) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (sheet A **v0.4**: `pixel_bang_chung` · `pixel_ngu_canh` · `pixel_chong_lan`)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-139/` | Train: KHÔNG (chỉ chạy pixel engine có sẵn) | Chi phí: **0 USD** · GPU RTX 2060 (SAM 3) · gói GT cùng [FID-002 v0.7](../../docs/features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · [FID-000 §3.16 M7](../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · [EXP-113 v1.1](../ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md)

---

## 0. Vì sao
Máy đề xuất trước (QĐ 351 B2) chỉ có ích nếu **vùng / mask máy đề xuất đúng**. Bằng chứng hiện có là **gọi lớp** (EXP-137 / 138), chưa có bằng chứng **bám pixel**: SAM 3 trên Hydro scratch IoU 0,22 · spaced 0,17 · bent 0,31 (EXP-099); khối pixel 42 % scratch không ra khối (EXP-138). Luồng "đặc tả pixel → máy đề xuất mask → người verify" **chưa chạy lần nào** (EXP-030 bỏ chấm Đ / S / H — QĐ 148; tra 16/11, RPT-038 T48).
**Phạm vi kết luận:** EXP-139 chỉ đo **khả năng tạo mask và mức bám Reference** trên mẫu nhỏ → **chọn hướng** (lớp / nguồn nào đáng thử làm mask gợi ý). **Không** cấp quyền tự điền mask (PREFILL), **không** thay cổng độc lập FID-000; Hydro (vết nhân tạo, 3 cáp) **không** suy ra LineVue (EXP-095).

## 1. Câu hỏi
- **Q1 (phủ vết):** với mỗi lớp, bao nhiêu % vết Reference máy tạo được mask hợp lệ (`MASK_PROPOSED`) — `NO_VALID_MASK` **trong** mẫu số?
- **Q2 (chất lượng có điều kiện):** trên vết có mask hợp lệ **và** có Reference, mask bám đến đâu (lớp dạng mảng: IoU + boundary F; vết mảnh: nhóm skeleton §3a)?
- **Q3a (độ nhạy tham số):** đổi **một tham số mỗi lần** (± 10 % ngưỡng · ± 1 bậc thang đo), cố định box / ảnh / phiên bản → Q1 / Q2 đổi bao nhiêu, bao nhiêu vết đổi trạng thái? *(Q3b nhiễu đầu vào — sáng / gamma / resize / khung kề — = P2, không làm v0.3; không tuyên bố "ổn định theo ảnh".)*
- **Q4 (công):** người sửa mask bao nhiêu (nhận nguyên · sửa nhẹ · sửa nặng · vẽ lại) + **giây thao tác thật** + đếm thao tác — thước phụ.
→ Kết quả: bảng **lớp × nguồn** (phủ vết · chất lượng · độ nhạy) + nhãn **định hướng** (§4) → **Andy quyết** bằng QĐ lớp / nguồn nào thử làm mask gợi ý ở bước sau.

## 1a. Kết quả cũ đã tra (AIMS E0, QĐ 339)
| Đã có | Trả lời được gì | Thiếu gì |
|---|---|---|
| EXP-099 (SAM 3 từ box, Hydro, 7 lớp, so 976 mask chuyên gia) | IoU trung vị theo lớp (0,17–0,59) | chỉ đo trên vết có mask (không có Q1); mask chuyên gia **chưa xác minh theo Sổ v0.4** |
| EXP-138 (khối `nen_theo_soi_v3`, LineVue 343 box) | % ra khối theo lớp (scratch 58 · deposit 85 · abrasion 86) | không có mask tham chiếu → không đo biên; "ra khối" ≠ recall mask |
| EXP-100 (Mask2Former) | KHÔNG ĐẠT | — |
| EXP-030 (SAM 3 mask LineVue) | Andy chấm Đ / S / H **bỏ** (QĐ 148) | không có verify mask |
| EXP-044 | bề rộng sợi LineVue theo cáp: A 69 · B 56 · C 44 px | Hydro đo cùng cách ở Bước 0 |
→ **Dùng lại:** mask SAM 3 EXP-099 + khối EXP-138 (cùng box + cùng phiên bản thì không chạy lại). **Chạy mới:** Q1 · Q3a · xác minh Reference · chỉ số §3a.

## 2. Dữ liệu (đọc qua registry, kiểm sha — CA-052)
| Phần | Mã tập (QĐ 352) | Nội dung | Vai |
|---|---|---|---|
| **H — Hydro trước** | `LG-HY` → mẫu thành **`RP-HY-v1`** | seed 139, trải 3 cáp: **10–12 vết** ở LONG_SCRATCH / SPACED_STRAND (IoU thấp đã rõ ở EXP-099) · **15 vết** ở CRUSHED / DEPOSIT / BROKEN_STRAND / WELDED_STRAND · BENT_STRAND **15 = toàn bộ**; ABRASION = NOT_AVAILABLE (Hydro không có) | Reference sau khi người xác minh |
| **L — LineVue sau (chỉ khi qua cổng §7)** | `TR-LV` → **`RP-LV-v1`** | **30–50 ROI** (thăm dò) theo lớp có ở LineVue (LONG_SCRATCH · ABRASION · DEPOSIT · CRUSHED nếu có) + âm khó (bóng · loá · khe sợi); lớp không có mẫu = NOT_AVAILABLE, không cố lấy cho đủ bảng | Reference sau khi người xác minh |
| Loại trừ | VA-LV-e3 · VA-LV-q4 (+ cụm ± 30) · EF-LV-p09 · **TG-LV-v1 / v2** · LG-LV-v15 | không đọc | QĐ 92 / 351 / 352 / 353 |
Báo **số mẫu thực tế lớp × nguồn** ngay khi chọn xong (không để bảng trông như mọi lớp đã kiểm).

## 3. Cách làm (khoá trước)
**Bước 0 — khoá:** danh sách mẫu (seed 139, sha) · phiên bản pixel engine (SAM 3 `crop_zoom` EXP-099 · khối `nen_theo_soi_v3` EXP-065 / 138) + **hash cấu hình đã resolve** (FID-000 M1) · Spec = **Sổ đặc tính `defect_spec.yaml` v0.4** · **bề rộng sợi = trung vị theo video** (LineVue EXP-044; Hydro đo cùng cách, ghi vào manifest) · thư viện + phiên bản skeletonizer · τ chính · canary §3b chạy xanh.
**Reference vẽ gì (QĐ 355):** chỉ **`vung_bang_chung`** là mask Reference; `vung_ngu_canh` không vào mask; biên không rõ → `AMBIGUOUS_BOUNDARY` + vùng lõi; hai hiện tượng chồng → 2 mask, cho phép chồng pixel. Mỗi Reference ghi **`reference_method`** ∈ {`LEGACY_VERIFIED` · `HUMAN_CORRECTED` · `MACHINE_ASSISTED_CROSS` · `UNCERTAIN`} — báo **phân tầng theo `reference_method`**, không gộp.

**Bước 1H — xác minh Reference Hydro (người verify, QĐ 356 — bỏ khoanh mù, Andy Tin #1948):** mask chuyên gia hiện cùng ảnh gốc + định nghĩa Sổ; Andy đánh dấu **Đạt theo Sổ / sửa / sai chỗ / không đủ bằng chứng** → "Đạt" = `LEGACY_VERIFIED`, "sửa" = `HUMAN_CORRECTED` → `RP-HY-v1` (`verified`); còn lại `legacy_reference` (không làm mốc). Đây là kiểm **mask chuyên gia cũ có khớp Spec mới không** + xây Reference; Reference Hydro mang cách vẽ chuyên gia (giới hạn ghi rõ). Đo neo của quy trình verify **không** làm ở đây — đã có ở EXP-113 B2 (đối chứng B1r).

**Bước 2H — chạy máy Hydro:** pixel engine từng lớp từ box Reference → trạng thái `MASK_PROPOSED` / `NO_VALID_MASK` / `MULTI_FRAGMENT` / `AMBIGUOUS_BOUNDARY` / `NEEDS_HUMAN_DRAW`. Tái dùng mask EXP-099 / khối EXP-138 khi cùng box + cùng phiên bản (ghi rõ).
**Bước 3H — Q3a** trên **2–3 lớp đại diện** (một lớp dạng mảng · LONG_SCRATCH): một tham số mỗi lần, cố định box / ảnh / phiên bản / seed; báo Δ phủ vết · Δ chỉ số · số vết đổi trạng thái; **không** chọn tham số tốt nhất trên cùng tập rồi gọi là ổn định.
**Bước 4H — chấm Hydro** theo FID-000 M7 / M8 + §3a; KTC bootstrap theo **cụm FID-001** (chỉ 3 cáp → không tổng quát theo cáp). → **Báo cáo Hydro + CỔNG §7.**

**Bước 1L — Reference LineVue (người verify chéo nguồn, QĐ 356):** Andy **verify đề xuất từ nguồn KHÁC engine đang chấm** — chấm SAM 3 thì Reference là khối pixel đã Andy verify; chấm khối pixel thì Reference là SAM 3 đã Andy verify (giống FID-000 M4: mask của bản đang chấm không làm đáp án) · `reference_method = MACHINE_ASSISTED_CROSS` + nguồn + hash · **khoá Reference trước khi mở output engine đang chấm** · ẩn tên model / điểm · xáo thứ tự ROI · ghi `prior_exposure` = EXP-099 / 138 (≠ `development_unseen` / `model_unseen`). Giới hạn: Reference thiên về hình dạng của nguồn kia; vết cả hai nguồn đều không ra → Andy vẽ (`HUMAN_CORRECTED`).
**Bước 2L / 4L** như 2H / 4H; KTC bootstrap theo **video**.
**Bước 5 (Q4, chỉ LineVue):** sau khi khoá Reference, Andy xem mask engine đang chấm → 4 mức `accept_as_is` / `minor_edit` / `major_edit` / `redraw` + **`active_seconds`** (trừ chờ máy / rời màn hình) + đếm thao tác (thêm / xoá pixel · sửa vùng · tách / ghép · vẽ lại · UNCERTAIN) + `final_action` — trang vẽ EXP-113 tự ghi; riêng thời gian `NO_VALID_MASK` / `AMBIGUOUS_BOUNDARY`. Thước phụ (Andy vừa vẽ Reference → không phải công của người chưa thấy ảnh).

**Thời gian Andy (≈ 150 phút, ước — GPT CONS-076):** Hydro xác minh ≈ 55' · LineVue verify chéo ≈ 55' · kiểm Reference / UNCERTAIN / log ≈ 15' · Q4 ≈ 10' · dự phòng ≈ 15'. Thiếu giờ → bỏ **Q4 trước**; **không** bỏ kiểm Reference.

### 3a. Chỉ số mask — giao thức (FID-000 M7 giao cho README này; QĐ 356 theo GPT CONS-076 Q3 / Q4)
**Nhóm lớp:** **AREA_MASK** = ABRASION · DEPOSIT · CRUSHED · WELDED_STRAND · BROKEN_STRAND · **THIN_STRUCTURE** = LONG_SCRATCH (BROKEN_STRAND thêm `fragment_recall`) · **RELATIONAL_GEOMETRY** = SPACED_STRAND · BENT_STRAND (khe / trục sợi — không phải mảng pixel).
| Chỉ số | Định nghĩa (khoá) | Nhóm |
|---|---|---|
| `mask_coverage` | vết Reference có mask máy hợp lệ ghép được (Tầng A EXP-113 §3.4) / **mọi** vết Reference; `NO_VALID_MASK` trong mẫu số | mọi nhóm (Q1) |
| IoU | trên vết có mask hợp lệ **và** Reference `verified`; thiếu Reference → **NOT_EVALUABLE** | AREA_MASK |
| `boundary_f_tau` | F1 giữa pixel biên máy và biên Reference, khớp khi khoảng cách ≤ τ (biên = pixel mask có ≥ 1 lân cận 4 ngoài mask) | AREA_MASK |
| skeleton | thinning **Zhang–Suen 2D** (cùng thuật toán `skimage.morphology.skeletonize` 2D — máy không có scikit-image, cài đặt tại [`src/autoline/bam_pixel.py`](../../src/autoline/bam_pixel.py), có canary), ảnh nhị phân **gốc** (không resize), connectivity **8**; **không** xoá gì khỏi Reference; với mask máy, nhánh metric lọc thành phần < (0,1 sợi)² và **báo diện tích / chiều dài bị loại**; tỉa nhánh cụt (endpoint → junction) có chiều dài **geodesic** < 0,25 sợi rồi **làm mỏng lại** (bỏ pixel tiếp giáp còn sót), giữ kết quả trước / sau tỉa | THIN |
| `skeleton_recall` / `skeleton_precision` | % pixel skeleton Reference có pixel skeleton máy trong ≤ τ (nearest-neighbor) / ngược lại; báo **riêng hai chiều** | THIN |
| `centerline_distance_p50 / p95` | khoảng cách nearest-neighbor đối xứng (gộp hai chiều), báo **px và sợi** | THIN |
| `fragment_recall` | fragment theo `instance_id + fragment_id` của Reference; fragment "bắt" khi ≥ 50 % chiều dài skeleton của nó có skeleton máy trong ≤ τ; báo **cả** tỉ lệ fragment **và** tỉ lệ chiều dài tổng | THIN · BROKEN_STRAND |
| `false_connection_rate` | % thành phần liên thông của mask máy chạm ≥ 2 instance Reference **độc lập** (instance khoá trước khi tính) | THIN · vùng dày |
| `clDice` | chuẩn (Shit et al. CVPR 2021) — **chẩn đoán**, không quyết | THIN |
| τ | **τ chính = max(2 px, 0,1 sợi)** khoá Bước 0 + báo **độ nhạy τ ∈ {2 px · 0,05 · 0,1 · 0,2 sợi}** | THIN · boundary |
| bề rộng vết | **2 × distance transform − 1** (quy ước tâm pixel: vết 3 px → 3) tại skeleton Reference (bỏ điểm đầu mút / giao nhánh / khoảng cách 0) → median + p10 / p90 mỗi vết; báo **`width_px` + `width_strand_ratio` + `sampling_scale`**; phân tầng chính theo sợi (< 0,1 · 0,1–0,3 · > 0,3) + cờ **`ultra_thin_px`** (1–3 px) báo riêng. **Chưa** kết luận tần suất vết 1–3 px trước khi có histogram (Claude sai ở phiếu CONS-076 — suy từ trung vị) | THIN |
| Quy ước rỗng | Reference rỗng → loại khỏi mẫu (ghi lý do) · máy rỗng / `NO_VALID_MASK` → tính trong `mask_coverage`, chỉ số chất lượng = NOT_EVALUABLE cho vết đó · skeleton rỗng sau lọc → recall 0, precision NOT_EVALUABLE | mọi nhóm |
| RELATIONAL_GEOMETRY | v0.3: chỉ `mask_coverage` + tỉ lệ `NEEDS_HUMAN_DRAW`; **Q2 = NOT_EVALUABLE** (thiếu chỉ số đặc thù — ghi rõ). Backlog: SPACED sai số khoảng cách 2 trục · rộng khe p50 / p95 · tỉ lệ dài khe bắt · khe giả; BENT sai số đường tâm · góc tiếp tuyến **mod 180°** · vị trí bắt đầu cong · tỉ lệ dài đoạn cong (GPT CONS-076 Q6) | RELATIONAL |

### 3b. Canary đỏ trước (chạy ở Bước 0, trước mọi số thật)
**K1** hai đường thẳng 1 px lệch 1 px, τ = 2 → skeleton P = R = 1 · **K2** máy rỗng → `mask_coverage` giảm, chất lượng NOT_EVALUABLE · **K3** Reference 2 fragment, máy bắt 1 → `fragment_recall` 0,5 · **K4** mask máy nối 2 instance → `false_connection_rate` > 0 · **K5** thành phần nhiễu nhỏ trong mask máy → bị lọc + được báo, Reference không đổi · **K6** vết 3 px trên sợi 50 px → `ultra_thin_px` = true, `width_strand_ratio` 0,06 · **K7** BENT_STRAND → Q2 NOT_EVALUABLE · **K8** đổi τ → bảng độ nhạy đủ 4 mức.

## 4. Báo cáo kết quả (ghi trước) — KHÔNG cấp quyền PREFILL
Mỗi lớp × nguồn × `reference_method`: **n_reference · n_mask_proposed · n_no_valid_mask** · `mask_coverage` · median + p25 / p75 / p95 các chỉ số §3a · KTC 95 % bootstrap (Hydro theo cụm · LineVue theo video; không bootstrap pixel) · biểu đồ từng vết · ảnh minh hoạ tốt / kém · Δ Q3a · mức bằng chứng FID-000 M11 (1–9 EXPLORATORY · 10–29 PRELIMINARY — mẫu ≤ 15 vết nên **mọi lớp ≤ PRELIMINARY**).
**Hai trục báo riêng** — **phủ vết** và **chất lượng có điều kiện** — **không** gộp bằng OR / AND thành một mức (lỗi v0.2, GPT CONS-076 Q5).
**Nhãn định hướng** (chỉ gợi ý bước sau, không phải PASS / quyền): **PROMISING** = đáng thử làm mask gợi ý ở bước kiểm chứng tiếp · **REVIEW_REQUIRED** = chỉ dùng khi người sửa · **NOT_RECOMMENDED** = box chặt + `NEEDS_HUMAN_DRAW`. Vạch tham khảo (V3, chưa hiệu chuẩn): PROMISING khi phủ vết ≥ 0,80 **và** (AREA: IoU p50 ≥ 0,50 · THIN: centerline p50 ≤ 0,5 sợi **và** skeleton_recall ≥ 0,70) **và** |Δ Q3a| ≤ 0,10. n < 10 → INCONCLUSIVE · thiếu Reference → NOT_EVALUABLE · lớp không có mẫu → NOT_AVAILABLE.
**Quyền tự điền mask** = **QĐ của Andy** sau khi xem số **và** kiểm chứng trên video LineVue chưa dùng phát triển — không suy từ bảng này.
**Không** báo IoU chỉ trên vùng thành công; **không** dùng `legacy_reference` làm mốc.

## 5. Đầu ra
`runs/ALN-EXP-139/` · `rp_hy_v1.json` / `rp_lv_v1.json` (Reference + `reference_method` + `verified` / `legacy_reference` + lineage nguồn đề xuất, sha) · `bam_pixel_theo_lop.csv` · `do_nhay_tau.csv` · `q3a.csv` · `q4_cong.csv` (`active_seconds`, thao tác, `final_action`) · báo cáo + Word · đề xuất cập nhật EXP-113 v1.1 §2.13 (d2) + Sổ đặc tính (cột trạng thái) · sổ cái · DATASET_TABLE (đăng ký `RP-HY-v1` / `RP-LV-v1`).

## 6. Rủi ro / giới hạn
- Người xác minh = Andy (một người, không chuyên gia) → Reference là **"đồng thuận nội bộ"**; ca khó để UNCERTAIN, không ép.
- Reference Hydro mang cách vẽ chuyên gia (verify mask đang thấy); Reference LineVue mang hình dạng nguồn đề xuất kia (verify chéo) — ghi theo `reference_method`.
- Mẫu ≤ 15 vết / lớp (1 vết ≈ 6,7 điểm %) · LineVue 30–50 ROI → **chọn hướng**, không tuyên bố chất lượng.
- Hydro vết nhân tạo, 3 cáp → không suy ra LineVue (EXP-095 riêng nguồn 8 / 8).
- Andy đã thấy EXP-099 / 138 → `current_run_blind` chỉ với output lần này.

## 7. Thứ tự + CỔNG sau Hydro (Andy Tin #1945)
Andy duyệt README → Bước 0 (canary §3b xanh) → 1H → 2H → 3H → 4H → **báo cáo Hydro** → **CỔNG: Andy quyết** (a) làm phần LineVue như §2 · (b) thu hẹp (lớp / ROI) · (c) dừng — kèm lý do từ số Hydro → (nếu làm) 1L → 2L → 4L → 5 → báo cáo cuối. Kết quả quyết bước sau: EXP-113 v1.1 §2.13 (d2) · T48 (Hydro Pixel GT mẫu) · T34 (pixel full-strip).
**Để sau (P2, ghi chờ):** Q3b nhiễu đầu vào · metric RELATIONAL_GEOMETRY đầy đủ · khoanh mù Hydro (đã bỏ theo Andy Tin #1948).

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 APPROVED — 2H v2 chuẩn hoá hướng cáp (Andy Tin #1962) | 2026-11-16 | Andy: *"trước đây đã từng xoay ảnh. sao không lấy lại dữ liệu cũ"* — đúng, Claude bỏ sót: EXP-020 `g3.py` đã xoay 90° (PIL ROTATE_90 + đổi toạ độ) · EXP-016 có `goc_truc_cap`. → hàm chung [`src/autoline/huong_cap.py`](../../src/autoline/huong_cap.py) (PCA mask cáp, \|góc\| < 45° → rot90 ngược kim **theo quy ước EXP-020**) + `tests/test_huong_cap.py` (4) · `chay_may.py` v2: khối chạy trên ảnh đã xoay, mask đưa về hệ gốc (SAM không đổi). Run-20261116t181522z-3baa21 (234 s, 0 USD) → `may_hydro_v2.json` sha `4cf492ee…`: **xoay 92 / 92 (trục cáp PCA −0,6° … −2,8°)** · khối ra mask **87 / 92** (MULTI_FRAGMENT 86 · MASK_PROPOSED 1 · NO_VALID_MASK 5: BROKEN 3 · CRUSHED 1 · WELDED 1) — v1 16 / 92. Đối chiếu EXP-016: `m1_khung.goc_deg` là **góc vân sợi** (FFT), không phải trục cáp → không so được (trường đổi tên `goc_soi_xoan_exp016`). **Vẫn chưa chấm** (chờ 1H). Nhận xét: khối gần như luôn ra nhiều mảnh (86 / 92) — chất lượng biết ở 4H |
| v0.3 APPROVED — kiểm khối (Andy Tin #1961) | 2026-11-16 | **Nguyên nhân NO_VALID_MASK 76 / 92 = HƯỚNG ẢNH:** `nen_theo_soi_v2.tim_khe` quét **từng hàng ngang** tìm khe sợi (chu kỳ ≈ 1,05 sợi) — giả định cáp **dọc** như LineVue; cáp Hydro nằm **ngang** nên hàng không cắt khe → "không tìm được khe". Thử (scratchpad, không chấm): **chuyển vị 90°** ảnh + mask cáp + box → khối ra mask **89 / 92** (không xoay 25 / 92 cùng script) — mọi lớp ≥ 12 / 15 trừ BROKEN 13 / 15. "Ra mask" chưa phải mask đúng (chấm ở 4H). **Đề xuất:** thêm bước chuẩn hoá hướng cáp (trục cáp về dọc, theo PCA mask cáp — QĐ 14 / FID-003) trước khối, chạy lại 2H thành `may_hydro_v2.json`; giữ v1 làm lịch sử — chờ Andy |
| v0.3 APPROVED — Bước 2H chạy máy | 2026-11-16 | [`chay_may.py`](chay_may.py) qua `run_exp` (run-20261116t180246z-ccfa09, nối lượt chọn mẫu; 102 s GPU, 0 USD) → `runs/ALN-EXP-139/may_hydro_v1.json` sha `083cfcc9…` (mask RLE + trạng thái, hash cấu hình gồm sha trọng số SAM 3). **CHƯA chấm** (chờ Andy verify 1H). **Trạng thái (không phải điểm):** SAM 3 ra mask 92 / 92 (MASK_PROPOSED 26 · MULTI_FRAGMENT 66) · khối `nen_theo_soi_v3` **NO_VALID_MASK 76 / 92** (đa số "không tìm được khe") · MASK_PROPOSED 7 · MULTI_FRAGMENT 9. ⚠️ Khối được thiết kế và chỉnh trên LineVue (EXP-065 / 138); tỉ lệ không ra trên Hydro có thể do engine không chuyển miền **hoặc** do cách nối mask cáp Hydro (`mask_hydro`) — cần kiểm trước khi đọc như kết luận |
| v0.3 APPROVED — Bước 0 mẫu Hydro | 2026-11-16 | [`chon_mau.py`](chon_mau.py) qua `run_exp` (run-20261116t175517z-a34d0b, 0 USD, không model) đọc ALN-DS-002 qua registry, kiểm sha 6 tệp nhãn → `runs/ALN-EXP-139/mau_hydro_v1.json` sha `a0e01eec…`. **Mẫu thật (vết có mask chuyên gia, seed 139, xoay vòng 3 cáp):** LONG_SCRATCH 12 / 22 · SPACED_STRAND 12 / 55 · CRUSHED 15 / 22 · DEPOSIT 15 / 36 · BROKEN_STRAND 15 / 20 · WELDED_STRAND **14 / 14** (hết) · BENT_STRAND **9 / 9** (hết — README ước 15 theo box, chỉ 9 vết có mask → n < 10 = INCONCLUSIVE theo §4) · ABRASION NOT_AVAILABLE · **tổng 92 vết**. Bề rộng sợi: trung vị theo video từ EXP-016 `m1_khung.csv` (dùng lại, QĐ 227) — 92 / 92 có. Status đầu tệp bỏ dấu `**` quanh chữ APPROVED để `run_exp.py` đọc được |
| v0.3 APPROVED — Bước 0 code (ALN-340) | 2026-11-16 | `src/autoline/bam_pixel.py` + `tests/test_bam_pixel.py` (canary **K1–K8 xanh** + 4 test thuật toán). Chi tiết thực thi khoá (không đổi thiết kế): skeleton = Zhang–Suen tự cài (không có scikit-image) · bề rộng = 2·d − 1 · tỉa nhánh rồi làm mỏng lại — 2 chỗ này do canary K6 / test tỉa nhánh bắt lỗi bản đầu của Claude. Còn Bước 0: chọn mẫu Hydro seed 139 + bề rộng sợi Hydro + manifest |
| **v0.3 APPROVED** | 2026-11-16 | **QĐ 359** (Andy Tin #1956) — duyệt README; việc tiếp ALN-340 Bước 0 (canary K1–K8) |
| v0.3 DRAFT | 2026-11-16 | **QĐ 356** (Andy Tin #1949 "đồng ý" phương án [CONS-076 REPORT v0.2](../../docs/records/consultations/ALN-CONS-076_20261116_CONSULTATION_REPORT_TONG_HOP_DO_BAM_PIXEL_EXP139.md) §4, 14 chỗ): §7 **cổng sau Hydro** · 1H Andy verify mask chuyên gia, **bỏ khoanh mù** (Tin #1948) · 1L **verify chéo nguồn** (khối ↔ SAM 3, M4) · `reference_method` · §3a giao thức đầy đủ (skimage, connectivity 8, geodesic, quy ước rỗng, fragment theo id, false_connection) · bề rộng sợi theo video · τ + độ nhạy · `width_px` + sợi + `ultra_thin_px` · §3b canary K1–K8 · §4 bỏ quyền PREFILL, **hai trục riêng (bỏ OR)**, nhãn PROMISING / REVIEW_REQUIRED / NOT_RECOMMENDED · RELATIONAL_GEOMETRY Q2 = NOT_EVALUABLE · Q3a 2–3 lớp (Q3b P2) · Q4 + `active_seconds` · mẫu Hydro 10–12 vết lớp IoU thấp · bảng 150 phút |
| v0.2 DRAFT | 2026-11-16 | Đồng bộ QĐ 353–355: Spec = Sổ đặc tính v0.4 (3 vùng pixel; Reference chỉ vẽ `vung_bang_chung`) · §3a định nghĩa chỉ số mask (nháp) · nhóm bề rộng theo sợi · M11 PRELIMINARY · NOT_EVALUABLE khi thiếu Reference. Gửi tư vấn [ALN-CONS-076](../../docs/records/consultations/ALN-CONS-076_20261116_CONSULTATION_REQUEST_DO_BAM_PIXEL_EXP139.md) (Andy Tin #1944) |
| v0.1 DRAFT | 2026-11-16 | Tạo trong gói GT (Andy Tin #1927; QĐ 351 B11 / QĐ 352). Chờ Andy duyệt (QĐ 109) |
