# ALN-EXP-012 — Bộ kiểm rò + mô phỏng chia Hydro phương án B: ra đặc tả 8 phần để khoá phép chia (CPU, không model)
ID: ALN-EXP-012 | Version: v1.1 | Status: DONE | Date: 2026-10-30
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-010, SRS-CS-011, FID ALN-FID-001
Owner: Andy Phan | Author: Claude AutoLine | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-012 -- python experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/split_sim.py --config experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/config.yaml` | Phần nặng: `runs/ALN-EXP-012/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train) | Chỉ số chính theo E10: **không áp dụng** — mô phỏng trên nhãn, không có model, không có dự đoán
Backlog: **ALN-027** · Căn cứ: QĐ 25 · 26 · 27 · 28 · [ALN-CONS-010](../../docs/records/consultations/ALN-CONS-010_20261030_CONSULTATION_REPORT_CHIA_GOLD_HYDRO.md) · [ALN-RPT-007](../../docs/records/reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/README.md) §0 / §3f / §5

## 1. Mục tiêu
Trả lời các câu cần có **trước khi khoá phép chia Hydro** (ALN-028), không dùng model:
1. Thuật toán phân tầng nào cho phép chia 5-fold theo cụm (phương án B, QĐ 25) tốt hơn?
2. Khung sạch gán vai thế nào cho không kề vùng chấm và không ép khung "không xác định" thành sạch (R36, R37)?
3. Vùng đệm theo thời gian tốn bao nhiêu dữ liệu ở từng ngưỡng; chọn **cỡ tạm** nào (R05, QĐ 27)?
4. Có ảnh gần trùng nằm ở 2 vai không (R08)?
5. Dải xanh có che đủ băng dán không (R14)?
6. Phép chia ứng viên có qua hết kiểm toàn vẹn không (R01–R04)?

**Đầu ra:** bản **đặc tả 8 phần** cho FID-001 v0.2 + manifest ứng viên + hình cho RPT-007. **EXP này không khoá phép chia**; khoá ở ALN-028 sau khi Andy duyệt FID-001 v0.2.

**Không làm:** so phương án A / C (đã bỏ, QĐ 25) · chọn cỡ đệm cuối (cần Bước 2 có model, QĐ 26 (3)) · LineVue (FID-002) · sửa tự động dữ liệu.

**Số đã thấy trước khi viết kế hoạch (công khai, E11-5):** 114 cụm · 193 nhóm · 236 cặp · 2.159 khung sạch · 22,5 % ảnh chấm có khung kề (mô phỏng 30 %, REF-010) · box mất ±15 khung gốc 204–254 / fold (EXP-010 S7) · 6 / 494 cặp có khoảng hở. **Chưa đo:** gần trùng khác vai trong vùng cáp · dải xanh trên mọi ảnh · khoảng cách khung sạch → vết.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
**Tiền kiểm T3 (đã chạy, V0 — [kiem_kha_thi_t3.py](kiem_kha_thi_t3.py), [kết quả](results/kha_thi_t3.json)):** T3 **khả thi** dưới ràng buộc cụm: tồn tại phép gán mọi lớp ≥ 3 nhóm mỗi fold. Bent 15 nhóm → **đúng 3 / fold, không dư**; welded dư 2. Kết quả này chỉ chứng minh tồn tại, không phải phép chia ứng viên, không chọn gì.

**Phần A — toàn vẹn + phân tầng (seed chính `20261029`; 20 seed đo dao động `1001…1020`; 3 seed phụ `1, 2, 3`, không trùng — QĐ 26 (1)):**
- So **S1** tham lam best-of-N (cách EXP-010, N = 1.000) với **S2** iterative stratification trên cụm. **T3 là ràng buộc cứng của cả hai:** không đạt thì ghi không đạt, không đổi seed, không nới.
- Mục tiêu chính: cặp (nhóm, lớp); phụ: số nhóm; phụ nữa: cáp. Lượt + mức **chỉ báo cáo** (QĐ 26 (5)).
- **Điểm lệch D** (giữ để so với EXP-010): `D = Σ_lớp (max_fold − min_fold số cặp) + 0,5 × Σ_cáp (max_fold − min_fold số nhóm)`. Trọng số 0,5 là quy ước đặt trước: cáp là mục tiêu phụ, không có căn cứ đo. **D không thay bảng phân bố:** bắt buộc báo bảng fold × lớp, fold × cáp, tổng nhóm / fold, độ lệch so với 1 / 5.
- Báo S1 / S2: D trung bình, trung vị, lớn nhất · số seed S2 thắng · chênh theo từng seed. % chênh tính theo D của S1; D của S1 = 0 → giữ S1.
- **Không chọn seed đẹp nhất**: phép chia ứng viên luôn dùng seed chính.
- Báo riêng max-min 3 lớp hiếm nhất (bent, welded, long scratch) qua 20 seed.

**Phần B — khung sạch (R36, R37):**
- **3 trạng thái, không định nghĩa bằng phép phủ định:**
  - `DEFECT_PRESENT`: có ≥ 1 box;
  - `UNKNOWN_OR_UNOBSERVABLE`: trong khoảng theo dõi của một vết mà không có box, hoặc không đủ căn cứ;
  - `CONFIRMED_CLEAN`: không box, ngoài các khoảng trên, **và có căn cứ**: `clean_basis = dataset_nominal` (2.159 ảnh nominal của bộ dữ liệu, bài báo tr. 4, V1). Giới hạn: xác nhận ở mức đồng thuận tác giả; lỗi rất nhẹ có thể sót (bài báo tr. 15, R39). Không có căn cứ → UNKNOWN.
- **`CLEAN_TO_SCORED_EXPOSURE`** (định nghĩa trước): với mỗi khung sạch vai f, khoảng thời gian nhỏ nhất tới **khung có box của nhóm thuộc vai khác**, cùng video. Khung cùng cụm, cùng vai không tính. Báo: số khung có exposure · số cặp · min / trung vị / p95 · theo video, fold, lớp.
- **So 2 cách (bỏ K3 — xem §7 v0.3):**
  - **K1** vết gần nhất: khoảng cách theo số khung gốc; bằng nhau → fold nhỏ hơn; hai vết gần nhất khác vai vẫn gán rồi tính exposure.
  - **K2** đoạn sạch liền nhau: đoạn gán theo fold của hai đầu; hai đầu cùng fold → fold đó; khác fold → chia tại giữa đoạn theo thời gian, khung tie → fold nhỏ hơn. Đoạn ở đầu / cuối video → fold của đầu còn lại; không có vết → loại, ghi lý do.
- Xuất bảng cấp ảnh: `image_id, video, số khung, nhóm nguồn, fold, clean_status, clean_basis, assignment_reason`.

**Phần C — chi phí vùng đệm (R05), trên phép chia ứng viên:**
- Đơn vị thời gian (QĐ 26 (3)): 0 · ±0,1 · ±0,3 · ±0,5 s (số khung gốc / 30). Đối chiếu đơn vị ảnh: ±1 · ±3 · ±5 ảnh (chỉ để so, không chọn).
- Thời gian = số khung gốc / 30 (bài báo tr. 4: quay 30 fps, V1). **Không có timestamp:** `date_captured = 0` ở mọi ảnh (V0). Áp cả hai phía vùng chấm; biên video cắt tại biên; hai vùng chấm gần nhau gộp phần đệm.
- Báo 2 trục mỗi ngưỡng: **rò còn lại** (% ảnh chấm còn khung kề ở train · số cặp · phân bố khoảng cách) ↔ **chi phí** (ảnh · box · nhóm · cặp (nhóm, lớp) mất · nhóm còn lại theo lớp × fold · video / fold bị ảnh hưởng · ổn định giữa seed). Chi phí chính tính theo cặp (nhóm, lớp), không theo box.

**Phần D — gần trùng khác vai (R08), toàn bộ 4.798 ảnh:**
- **Vùng cáp:** không dùng `cable_band` của EXP-000 / EXP-010 (sai ở cáp 2 — CA-007). Dùng mặt nạ **điểm ảnh không xanh** (nền Hydro xanh đồng màu), lấy thành phần lớn nhất, bỏ dải xanh đáy. Kiểm bằng T9 trước khi dùng.
- Hash cảm nhận **trong vùng cáp** (không toàn khung — bài học RPT-007 §3e). Ảnh không dò được vùng cáp: ghi riêng, không tính PASS.
- Mọi cặp khác vai, khoảng cách ≤ 6 (ngưỡng T4 EXP-000) → ứng viên → SSIM căn chỉnh → phân loại: `NEAR_DUPLICATE_CONFIRMED` · `SAME_VIDEO_ADJACENT` · `SIMILAR_BUT_NOT_DUPLICATE` · `UNRESOLVED`. Báo số ứng viên ở ≤ 2 / 4 / 6 / 8. Hash chỉ là bộ sinh ứng viên: **không chứng minh không bỏ sót**, ghi vào giới hạn.
- Lưu ROI + `ROI_UNRELIABLE` từng ảnh; ảnh ROI hỏng **không tính là đã kiểm**.
- **Xem tay toàn bộ** cặp không thuộc `SAME_VIDEO_ADJACENT`. Mẫu chỉ để minh hoạ, không làm bằng chứng cho T7.

**Phần E — dải xanh (R14):**
- Dò dải màu cố định ở đáy trên **mọi** ảnh: có / không · chiều cao · ảnh lệch.
- Đếm box chồng dải (mất lỗi nếu cắt).
- Xem tay **60 ảnh** (phân tầng theo cáp × mặt × lượt, ưu tiên box **gần đáy**, ảnh dải lệch; seed cố định; lưu danh sách + lý do chọn). Claude xem trước, **Andy xác nhận cuối** — hai bước ghi riêng. Kết luận chỉ là "không phát hiện trong mẫu đã xem".
- Tách 4 câu: dải có mặt · dải che băng · dải che box · phần trên dải còn đủ thông tin lỗi.

**Phần G — đo lại điều kiện ảnh (CA-007):** độ nét + độ sáng + bề rộng trong **vùng cáp đã qua T9**, theo cáp × lượt. Xem lại số "lệch vị trí 0,31 / 0,04" của R02 (EXP-010 dùng `local_band` dò theo độ sáng). Chỉ báo cáo, không có ngưỡng.

**Phần F — kiểm toàn vẹn + nguồn gốc, trên **mọi** phép chia đã tạo (1 + 20 + 3 seed):**
| Rủi ro | Phải chứng minh | Kiểm |
|---|---|---|
| R01 | một vết không ở nhiều vai | K1: mọi nhóm đúng một fold |
| R02 | các lượt của một vết không bị tách | K1 theo `anomaly_id` qua lượt |
| R03 | hai mặt của một vết không bị tách | nhóm = (cáp, `anomaly_id`) qua mặt A / B |
| R04 | ảnh chung không thuộc nhiều vai | K2 + K3: mỗi cụm đúng một fold |
Thêm: mỗi ảnh đúng một `source_video` và một vai · L06 · L07 (sha tệp + pixel) · L12 · L13 · mỗi ảnh sạch có trạng thái + lý do · không ảnh thiếu nguồn bị bỏ khỏi kiểm. R07 = `NOT_AVAILABLE`, **không làm giảm mẫu số**, không phải PASS.

| Tiêu chí | Ngưỡng | Đơn vị đếm |
|---|---|---|
| T1 đối chiếu số đã biết (inventory: manifest ALN-DS-002, 4.806 tệp = 4.798 PNG + 6 JSON + 2 TXT, V0) | 4.798 khung · 2.639 có box · 3.864 box · 193 nhóm · 236 cặp · 114 cụm khớp 6 / 6 | khung, box, nhóm, cụm |
| T2 toàn vẹn | bảng Phần F = **0 vi phạm** trên mọi phép chia đã tạo (24 phép) | nhóm, ảnh, cụm |
| T3 đủ lớp mỗi fold | mỗi lớp ≥ 3 nhóm ở **mỗi** fold của phép chia ứng viên (đã kiểm khả thi; bent đúng 3 / fold) | nhóm |
| T4 chọn thuật toán | chọn cách có `D` trung bình 20 seed thấp hơn; hơn nhau < 5 % → giữ S1 (đơn giản hơn) | điểm lệch D |
| T5a tập âm sạch | **0** khung `UNKNOWN_OR_UNOBSERVABLE` trong tập âm; mọi khung sạch có `clean_basis` | khung |
| T5b chọn K | không phải cổng đạt: chọn K có ít khung exposure ≤ cỡ tạm nhất; hơn nhau < 5 % → giữ nhiều khung hơn. Giữ < 90 % `CONFIRMED_CLEAN` → cảnh báo, Andy quyết | khung |
| T6 vùng đệm (chỉ chốt cỡ **tạm**) | cỡ tạm = ±0,5 s (= ±15 khung gốc, mức đã đo ở EXP-010). Lớp mất > 25 % cặp train ở một fold → **cảnh báo, Andy quyết**, không tự giảm. Báo rò còn lại: cỡ tạm **không** được gọi là đủ chặn rò | cặp theo lớp × fold |
| T7 gần trùng | 0 cặp `NEAR_DUPLICATE_CONFIRMED` · 0 `UNRESOLVED` · xem tay hết ứng viên; quá nhiều không xem hết → INCONCLUSIVE; ROI hỏng ghi riêng | cặp ảnh |
| T8 dải xanh | 100 % ảnh có dải · 0 / 60 ảnh lộ băng ("không phát hiện trong mẫu đã xem", không phải 0 / 4.798). Box chồng dải: **báo số**, đưa vào FID-003 | ảnh |
| T9 vùng cáp đúng vật (tiền điều kiện Phần D, G) | dò được ≥ 99 % ảnh **và** ≥ 98 % tâm box chuyên gia nằm trong vùng cáp, xét **riêng từng cáp** (kiểm độc lập bằng nhãn, CA-007) | ảnh, box |

**Luật cả lượt:** ĐẠT khi T1–T3, T4, T5a, T7, T9 đạt; T5b, T6 ra được lựa chọn. PASS · FAIL · INCONCLUSIVE · NOT_AVAILABLE · NOT_APPLICABLE là các trạng thái khác nhau. Còn cặp `UNRESOLVED`, ảnh thiếu nguồn, hay khung sạch thiếu căn cứ → không tuyên bố cả lượt PASS. T9 không đạt → Phần D, G INCONCLUSIVE, không dùng số. **T8 không chặn phép gán** (cổng C), nhưng bất kỳ ảnh lộ băng nào = T8 FAIL, **bắt buộc xử lý ở FID-003 trước lần train đầu**. Có tiêu chí INCONCLUSIVE → cả lượt INCONCLUSIVE, **không tính là ĐẠT**. **Không tự sửa dữ liệu rồi tuyên PASS:** lưu manifest trước · báo vi phạm · quyết định · manifest sau · kiểm lại.

**Đầu ra mỗi kiểm (khuôn RPT-007 §5):** `status` PASS / FAIL / INCONCLUSIVE / NOT_APPLICABLE · `checked_count` · `violation_count` · `evidence_path` · `input_manifest_sha256` · `config_sha256` · `code_version` · `timestamp` · `limitations`. `limitations` luôn ghi: *không kiểm được tương quan vật lý dọc cáp (R07) và mức độc lập thật của 114 cụm (R10)*. **Không có kết luận `LEAK_FREE`.** Kết luận theo nhóm: rò cấu trúc · rò trùng · phơi nhiễm thời gian · khung sạch · nguồn gốc · phơi nhiễm pretrain (NOT_VERIFIABLE).

**Hình bắt buộc (QĐ 28), truy được về ID trong manifest:** sơ đồ ảnh → video → vết → cặp → cụm → fold · bản đồ thời gian khung sạch + vùng đệm · đường đánh đổi đệm theo từng lớp · lưới kiểm gần trùng (gốc, ROI, căn chỉnh, khoảng cách, SSIM, kết luận) · dải xanh theo video / lượt ·  bảng nhiệt fold × lớp / cáp / mức · đường "rò còn lại ↔ box mất" · dải thời gian mỗi video (vết / sạch / hở) · phân bố khoảng cách khung sạch · phân bố hash cùng vai vs khác vai + lưới cặp nghi ngờ · phân bố chiều cao dải xanh + ảnh lạ.

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | nhóm, cặp (nhóm, lớp), cụm; không theo ảnh / box. Không có chấm vết |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | không áp dụng: không có dự đoán |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | không áp dụng |
| Nguồn gốc thước (người / model nào vẽ; không do ứng viên sinh) (BH-M4) | nhãn chuyên gia Hydro `cable_{1,2,3}.json`; xem tay do Claude + Andy xác nhận |
| Luật kết luận 3 trạng thái ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE + KTC (BH-M5) | §2 luật cả lượt; KTC không áp dụng (đếm, không ước lượng) |
| Chọn cấu hình / checkpoint trên tập nào; test / holdout đọc mấy lần (BH-M7 / M8) | không có model; không đụng gold LineVue |
| Giao nhau train ↔ tập kiểm theo video + vết = 0 (lệnh kiểm) (BH-D3 / M9) | Phần F (T2) |
| GPU dài: đã thử khô trên vài ảnh đúng bản code? ghi kết quả dần? (BH-P3) | CPU; thử khô `--limit-groups 20` trước lượt chính thức, ghi kết quả theo phần |
| Số trích từ EXP khác ghi mã + lượt (thử / chính thức) + dòng (BH-R8, AIMS E14) | EXP-000 v1.0, EXP-010 v1.2 lượt chính thức; REF-010 H4 |

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
- Dữ liệu: `data/raw/cableinspect_ad` (ALN-DS-002), chỉ đọc. Không model, không GPU.
- Tham số: [config.yaml](config.yaml). Sửa sau APPROVED = mã mới (AIMS E4).
- Code `split_sim.py` viết **sau khi** README APPROVED. Dùng lại `autoline.leak_guard` cho hash + khuôn report.
- Ước công (V3, chưa đo): phần nặng là hash cảm nhận + dò dải trên 4.798 ảnh, cỡ vài phút CPU; xem tay 60 ảnh + cặp nghi ngờ cần Andy xác nhận.

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
**Lượt chính thức 1** (V0, 2026-10-30 16:00–16:12, `RUN_INFO.json`: commit `91e2b74`, `git_dirty: true`, code chưa commit; `code_sha256` trong [ket_qua_exp012.json](results/ket_qua_exp012.json)):
| Tiêu chí | Kết quả | Số |
|---|---|---|
| T1 | PASS | 4.798 khung · 2.639 có box · 3.864 box · 193 nhóm · 236 cặp · 114 cụm, 6 / 6 khớp |
| T2 | PASS | 44 phép chia, 0 vi phạm R01–R04, L06, L07, L12, L13 |
| T3 | PASS | mọi lớp ≥ 3 nhóm mỗi fold ở seed chính; S1, S2 đạt 20 / 20 seed; bent 3 / fold, welded 3–4 |
| T4 | Chọn **S1** | D trung bình S1 7,67 / S2 8,60 (trước `repair` 12,00 / 20,98); S2 thắng 3 / 20 seed |
| T5a | PASS | 2.127 `CONFIRMED_CLEAN`, 0 UNKNOWN trong tập âm (32 UNKNOWN không gán) |
| T5b | Chọn **K1** | K1 740 / K2 742 khung exposure ≤ 0,5 s; chỉ khác 2 khung; giữ 100 % |
| T6 | Không cảnh báo | ±0,5 s phạm vi toàn bộ: mất 3.102 ảnh · 2.190 box · 41 cặp · lớp mất nhiều nhất 13 % ở seed chính, 21,7 % ở seed xấu nhất (20 seed); chỉ box: 1.742 ảnh · 1.338 box · 18 cặp |
| T7 | INCONCLUSIVE | 95 cặp khác vai Hamming ≤ 6: 6 kề + **89 `UNRESOLVED`**, chưa xem tay; SSIM cao nhất 0,83 |
| T8 | INCONCLUSIVE | 4.798 / 4.798 ảnh có dải cao 180 px; 0 box chạm dải; 60 ảnh chưa xem |
| **T9** | **FAIL** | tâm box trong vùng cáp: cáp 1 95,3 % · cáp 2 84,5 % · cáp 3 89,8 % (cần ≥ 98 %); dò được 100 % |

Giới hạn số T6: "khung kề" = cách ≤ 3 khung gốc, nên đệm từ ±0,1 s trở lên cho 0 % theo định nghĩa, không phải bằng chứng hết rò. Phần G (gồm R02 0,187 / 0,043) **không dùng** vì T9 không đạt.

**Chẩn đoán T9 (ngoài kế hoạch, không đổi kết quả):** xem [12 box ngoài vùng](figs/t9_box_ngoai_vung_cap_12_mau.jpg): vùng dò đúng thân cáp; box ngoài vùng là sợi đứt chìa khỏi thân. 83 % box ngoài vùng là `broken strand` (294 / 355). Bỏ lớp này: 99,5 / 95,9 / 97,8 %, vẫn dưới 98 % ở cáp 2, 3, nên **chưa giải thích hết**. Box chạm vùng: 97,2 / 94,8 / 96,2 %.

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
**Lượt 1: KHÔNG ĐẠT** (T9 FAIL; T7, T8 INCONCLUSIVE). Không nới ngưỡng T9 sau khi thấy số. T7, T8, T9, Phần D, E, G thay bằng [ALN-EXP-013](../ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO/README.md); T1–T6 và phép chia ứng viên dùng cho FID-001.

**Đầu ra cho FID-001 v0.2 / ALN-028, theo 8 phần (GPT, CONS-014):** (1) phạm vi + inventory · (2) đơn vị độc lập + cấu trúc nhóm · (3) phân tầng S1 / S2 · (4) khung sạch + gán vai · (5) vùng đệm R05 · (6) gần trùng R08 + dải xanh R14 · (7) toàn vẹn + nguồn gốc · (8) kết luận, giới hạn, điều kiện ALN-028. 8 mục đặc tả cũ (RPT-007 §5) nằm trọn trong các phần này.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
**Sai khác so với kế hoạch §2, Andy chấp nhận (Tin #280 "ok"):**
1. Bước `repair` (đạt T3 rồi giảm D) áp như nhau cho S1 và S2; T4 chọn theo D sau sửa, báo kèm D trước sửa.
2. T6 đo 2 phạm vi vùng chấm: "toàn bộ khung vai chấm" là số chính, "chỉ khung có box" để so.
3. Không có ngưỡng SSIM (§2 không đặt): mọi cặp không kề là `UNRESOLVED` tới khi xem tay; SSIM chỉ sắp thứ tự xem.
4. Phần F kiểm 44 phép chia (S1 + S2 × 20 seed + 4 seed của thuật toán được chọn), rộng hơn 24 phép của T2.

**Đính chính (2026-10-30, Tin #329, CA-010):** sai khác thứ 5 chưa ghi: §2 Phần D ghi "thành phần lớn nhất", code `part_img` dùng dải hàng ngang. Cáp nghiêng nên dải cắt thân cáp; câu "vùng dò đúng thân cáp" ở §4 không đúng hết, T9 FAIL có phần do code. Hash T7 và số Phần G tính trên dải này. Xử lý ở [ALN-EXP-013](../ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO/README.md). Số §4 giữ nguyên.



## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Kế hoạch (ALN-027; Andy Tin #258): phần A–F, T1–T8, chỉ số lệch D, cỡ tạm vùng đệm, xem tay 60 ảnh; thu hẹp theo QĐ 25 (bỏ so A / C) + QĐ 28 |
| v0.2 | 2026-10-30 | Phản biện Grok ([ALN-CONS-014](../../docs/records/consultations/ALN-CONS-014_20261030_CONSULTATION_REPORT_PHAN_BIEN_EXP012.md), Andy Tin #260): **T9 kiểm vùng cáp + Phần G đo lại** (CA-007: `cable_band` sai ở cáp 2) · T5 0 kề là cứng, giữ 90 % thành cảnh báo · báo lớp hiếm, khoảng cách theo giây · ưu tiên ảnh box gần đáy · T8 FAIL bắt buộc FID-003 · giới hạn R07 / R10. Không nhận: nới T5 "< 2–3 %", chọn T6 sau khi nhìn số |
| v0.3 | 2026-10-30 | Phản biện GPT (CONS-014 v0.2, Andy Tin #263): `CONFIRMED_CLEAN` có `clean_basis` · `CLEAN_TO_SCORED_EXPOSURE` · T5 tách a / b · T6 2 trục, 25 % thành cảnh báo · T7 xem tay hết ứng viên · bảng R01–R04 · 24 phép chia · tiền kiểm T3 khả thi. **Bỏ K3** (mọi video đều có vùng chấm ở một fold nên kho âm dùng chung không tách được khỏi phần chấm) |
| v1.0 APPROVED | 2026-10-30 | **Andy duyệt** (QĐ 31, Tin #267 "đồng ý"): T3 · T5a / b · T6 · T9 · bỏ K3 |
| v1.1 DONE | 2026-10-30 | Kết thúc: lượt 1 KHÔNG ĐẠT, phần còn lại chuyển EXP-013 |
