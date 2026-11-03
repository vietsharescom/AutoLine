# ALN-FID-013 — Bộ chặn rò: kiểm bằng code, từ chối chạy khi vi phạm hoặc thiếu bằng chứng
ID: ALN-FID-013 | Version: v1.2 | Status: APPROVED (QĐ 115) | Date: 2026-11-03
Truy vết: SRS-CS-011, SRS-CS-001, SRS-CS-003, SRS-CS-004, SRS-CS-009, SRS-NFR-006 | Bước pipeline: 5 · J02 (nối thêm ở bước 6 · J03, bước 10 · J14)
Owner: Andy Phan | Author: Claude | Làm ở: `src/autoline/leak_guard.py` · `configs/gold_registry.yaml` · `configs/guard_points.yaml` · `tests/test_leak_guard.py` · `tests/test_guard_wiring.py`
Dự án: AutoLine (project_id: autoline) · Backlog: **ALN-047** (ưu tiên 1) · Căn cứ: [ALN-RPT-007](../records/reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/README.md) §3f · QĐ 26–29 · [nguyên tắc Andy Tin #252](../records/source/20261030_andy_aln_nguyen_tac_lop_bao_ve_ro.md) · phản biện [ALN-CONS-013](../records/consultations/ALN-CONS-013_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID013.md)

## 1. Mục tiêu (1–2 câu)
Biến những luật chống rò có thể gây **hỏng kết quả nghiêm trọng** thành **điều kiện từ chối chạy**, và lưu bằng chứng cho từng lần thực thi.

**Nguyên tắc (Andy Tin #252):** không cần giải quyết mọi nguy cơ bằng code. Bảy bộ chặn là **lớp bảo vệ tối thiểu bắt buộc**; EXP-012 và các quy trình kiểm tay là **lớp bảo đảm bổ sung**. **Không lớp nào thay thế lớp nào.** Qua bộ chặn không có nghĩa là hết rò.

## 2. Phạm vi — làm / không làm
**Làm — 16 mục RPT-007 §3f, gom thành 7 bộ chặn (không thêm bộ thứ 8):**
| Bộ chặn | Mục | Chặn gì |
|---|---|---|
| **LG-1** đầu vào sạch | R16, R17 | nhãn, tên tệp, nguồn ảnh không lọt vào request gửi mô hình |
| **LG-2** sổ video gold | R20, R31, R23 | ảnh gold + dẫn xuất không vào train / nhãn giả; model phải truy được nguồn mới chấm gold |
| **LG-3** cổng dữ liệu | R18, R21, R25 | nhãn v1.5 bị từ chối; 39 ảnh `old_defect_folder` cách ly; ảnh trùng cắt ngang vai khi nhập mới |
| **LG-4** chọn + so | R26, R35 | không chọn trên phần chấm; số chẩn đoán không vào so sánh chính thức |
| **LG-5** sổ đọc gold | R27 | ghi đủ mọi lần đọc; holdout chấm một lần |
| **LG-6** sổ anchor | R30, R40 | anchor có dòng dõi; không từ gold, không từ fold đang chấm |
| **LG-7** fit + gold trắng | R29, R32, R33 | fit / augment chỉ từ train; task gold không có nhãn sẵn |

**Không làm:**
- **Không viết trùng** cơ chế đã có ở LVL (§3.0).
- Tạo phép chia, K1–K4, vùng đệm R05 → FID-001 / ALN-028 · che dải xanh R14 / R15 → FID-003 · khảo sát R08, R36, R37 → EXP-012 · R28, R34, R38 → quy trình.
- **Không chứng minh được** (ghi là giới hạn, không giả vờ đã giải quyết): R24 pretrain · trí nhớ người · mô hình suy ra lỗi từ chính pixel (đó là việc của đánh giá, không phải bộ chặn).

## 3. Cách làm
### 3.0 Đã có sẵn ở LVL — dùng lại gì, thêm gì (đọc code V0 2026-10-30)
| Cơ chế LVL | Làm được gì | Còn thiếu → FID này thêm |
|---|---|---|
| `store.GOLD_KEY`, `IsolationError` | khoá thư mục gold; chỉ `gold.py` mở được | giữ nguyên (FID-006) |
| `gold.read_for_scoring` + `usage.jsonl` | đường đọc gold duy nhất; ghi `at`, `purpose`, `by`, `reader` | hành động + sha + người nhận kết quả (LG-5) |
| `split_audit.check` | giao nhau theo `run`, `group_id`, dHash ≤ 6 **toàn khung** | **dHash toàn khung không dùng được cho LineVue** (RPT-007 §3e) → chỉ tin `run` / `group_id` / sha; gần trùng so trong vùng cáp (EXP-012) |
| `provenance` | ghi nguồn gốc model | cấu trúc §3.3 |
| `anchors.check_disjoint` | anchor ∩ gold theo sha, đơn vị | dòng dõi + fold (LG-6) |
| `vlm_run.ask`, `gpt_region` | local `Image.open(...).convert("RGB")`, không đưa đường dẫn vào prompt; API luôn gửi `image/jpeg` (V0) | chưa có gì bảo đảm điều này ở code mới (LG-1) |

### 3.1 Điểm chung: một cửa kiểm, đọc bằng chứng, không đọc lời khai
- Mọi bộ chặn là hàm trong `leak_guard.py`, ném `LeakGuardError` (kèm mã R + bản ghi vi phạm), không cảnh báo rồi chạy tiếp.
- **Cửa kiểm:** `preflight(entry, manifest_id=…, model_id=…)`. **Không nhận danh sách do caller tự khai.** Guard tự mở manifest / artifact theo ID, kiểm sha + `schema_version`, tự tính mọi tập cần so (phản biện GPT P0-1).
- **Thao tác nhạy cảm đi sau API có kiểm soát:** `guarded_train`, `guarded_vlm_call`, `guarded_score_gold`… Code khác không gọi thẳng hàm train / chấm gold / gửi request.
- **Thiếu bằng chứng = dừng:** không truy được dòng dõi → `INCONCLUSIVE`, dừng, không coi là PASS.
- Mỗi lần qua cửa ghi `runs/<exp>/guard_report.json`: `status`, `checked_count`, `violation_count`, `input_manifest_sha256`, `config_sha256`, `code_version`, `timestamp`, `limitations`.
- **Bằng chứng lúc chạy:** kết quả không kèm report PASS có `input_manifest_sha256` khớp → bước so chính thức và ghi báo cáo **từ chối**.
- `limitations` luôn có câu cố định: *"Leak Guard chỉ chặn các luật đã code. Không phủ R24 (pretrain), R28 (thử nhiều lần trên k-fold), và trí nhớ người."*

**Ma trận điểm vào × bộ chặn** (khung; khi nối dây liệt kê đường gọi thật vào `configs/guard_points.yaml`):
| Điểm vào | Bộ chặn bắt buộc |
|---|---|
| `vlm_call` | LG-1, LG-6 |
| `train` | LG-2, LG-3, LG-7 |
| `pseudo_label` | LG-2 |
| `score_eval` | LG-4 |
| `score_gold` | LG-2, LG-5 |
| `official_compare` | LG-4 + report khớp sha |
| `diagnostic_analysis` | LG-4 (chỉ kết quả chẩn đoán, ghi trong `runs/diagnostic/`) |
| `import_data` | LG-3 |
| `gold_task` | LG-3, LG-7 |

**Bốn manifest tách riêng:** `raw_inventory` (toàn bộ ảnh) · `training_eligible` · `gold_protected` · `quarantined`. V0 hiện tại: LineVue 2.241 = 420 gold (194 + 226) + 39 cách ly + 1.782 còn lại.

**Schema manifest:** đợt A1 định nghĩa bản tối thiểu của bộ chặn; khớp lại với `manifest` khi chép đợt 3a (ALN-040), không tạo hai chuẩn.

### 3.2 LG-1 đầu vào sạch (R16, R17)
- **Hai hash:** `source_file_sha256` (tệp nguồn) · `canonical_pixel_sha256` (pixel sau giải mã + chuẩn hoá cố định: RGB, không alpha, không metadata).
- **Mã mờ:** `opaque_image_id` tạo từ `canonical_pixel_sha256`. Hai tệp cùng pixel → cùng mã là hợp lệ. **Hai pixel khác → cùng mã = va chạm, dừng.**
- Bảng nối mã → đường dẫn / nhãn / video chỉ bộ chấm đọc. **Không xoá metadata nguồn** (cần để chặn rò).
- **Hàm thuần `build_request(template_sha, opaque_id, pixels) → request`:** toàn bộ thứ gửi đi đi qua hàm này: system prompt, user prompt, MIME, tên tệp, trường API. Local giữ `convert("RGB")`, API luôn `image/jpeg` như LVL; ảnh mã hoá lại nên không mang EXIF / comment.
- **Bất biến (mở rộng từ prompt sang cả request):** với cùng cấu hình, hai ảnh **chỉ được khác nhau ở pixel và mã mờ**. Mọi trường khác giống hệt, không phụ thuộc nhãn hay nguồn. Tên lớp được phép trong mẫu cố định (class card bắt buộc nêu lớp).
- Lớp phụ: quét request + log + cache key không có đường dẫn, `val_`, `new_inspection`, `old_`, `C0\d_[AB]\d`, `_frame_`. Log và dự đoán chỉ khoá theo mã mờ.

### 3.3 LG-2 sổ video gold (R20, R31, R23)
- `configs/gold_registry.yaml` (có sha, đổi phải Andy duyệt): `new_inspection_09` (194 ảnh), `new_inspection_14` (226 ảnh). Chưa chốt (FID-002) → **cách ly theo video từ bây giờ**.
- **Chặn theo video.** Mọi ảnh dẫn xuất (crop, resize, augment, nhãn giả, cache, gói dữ liệu) có dòng dõi về ảnh gốc. Thiếu dòng dõi → dừng.
- `train` / `pseudo_label`: manifest có ảnh hoặc dẫn xuất thuộc video gold → dừng.
- **Provenance model — tính từ manifest, không tự khai:**
| Trường | Ý nghĩa |
|---|---|
| `model_id` · `training_code_version` | định danh |
| `parent_model_ids` · `pretrained_source` | model khởi tạo / fine-tune; kiểm **đệ quy** |
| `training_manifest_sha256` · `training_image_count` | manifest train thật |
| `source_video_set` · `source_lineage_complete` | **guard tự tính** từ manifest |
| `provenance_status` | xem dưới |
- `score_gold` theo `provenance_status`:
  - `CLEAN_PROVEN` → chạy;
  - `CONTAMINATED` → dừng;
  - `UNKNOWN_PROVENANCE` → dừng;
  - `EXTERNAL_PRETRAIN_UNVERIFIED` (zero-shot, QĐ 29) → chạy theo chính sách riêng, **bắt buộc** gắn giới hạn R24. **Không bao giờ thành `CLEAN_PROVEN`.**
- LVL-EXP-056 ghi sẵn `CONTAMINATED` (RPT-007 §3e, V0).

### 3.3b LG-2b khoá gold **theo từng ảnh** — gold LineVue E3 (v1.2 DRAFT · ALN-163 · Andy phiên 19 "bất cứ thử nghiệm nào cũng phải có kế hoạch và báo cáo. viết kế hoạch")
**Vì sao cần (V0, đọc tệp 2026-11-03):** gold E3 = 20 ảnh / 14 video (`runs/ALN-135/e2_e3_danh_sach.json` sha `8489faa9…`; nhãn khoá `runs/ALN-135/cvat/e3_khoa_20261103.json` sha `86e6344f…`). **Cả 14 video E3 đều có ảnh pilot T11** (`runs/ALN-044/pilot/danh_sach.json`, 25 ảnh / 15 video) — pilot đang là dữ liệu train RF-DETR (EXP-021 … 026, bước 2a QĐ 112). Khoá theo video (§3.3) sẽ chặn luôn pilot → **phải khoá theo ảnh + vùng khung lân cận**. Thêm nữa: script train EXP-021 … 026 (`a.py` / `dv.py`) **không gọi `leak_guard`** (grep V0) → hiện không có gì bằng code ngăn ảnh E3 lọt vào train.

**Làm:**
**Thuật ngữ (Andy phiên 19 hỏi "video là đoạn phim hay video?"):** ở §3.3b "video" = **lượt quay** LineVue (`new_inspection_NN` / `old_old_video_N`) suy từ tên tệp ảnh; chưa có tệp video gốc, không biết một lượt là 1 hay nhiều đoạn, fps chưa biết → "khung" = số khung đọc từ tên tệp (`_f<số>_`), chưa đổi ra giây.

**Kết quả kiểm 20 ảnh E3 thật (Andy phiên 19 "Kiểm luôn", chỉ đọc, 2026-11-03 — CA-027):** sha danh sách = `8489faa9…` ✔ · sha 20 / 20 ảnh khớp tệp thật ✔ · 26 tập train / valid đã dựng (EXP-021 `dataset_T0/T1_f1–5`, EXP-025 `dataset_f1–3`; EXP-022 / 026 dùng lại dataset EXP-021) chỉ chứa ô từ 25 ảnh pilot, **0 ô từ ảnh E3** ✔ · 0 ảnh trùng pixel ✔ · **gom cụm trên toàn kho: 2 ảnh vi phạm** — **E3-02** cùng cụm `inspection_05:a005` với **P19** (cách 45 khung) · **E3-07** cùng cụm `inspection_47:a001` với **P17** (cách 84 khung); P17 / P19 nằm trong tập train của gần hết dataset. 18 ảnh còn lại cách pilot gần nhất ≥ 450 khung. Nguyên nhân: `chon_e2_e3.py` gom cụm trên kho đã bỏ ảnh gần pilot → chuỗi khung bị đứt. → Andy chọn cách xử lý (câu 10 §6).

1. `configs/gold_registry.yaml` thêm khối `gold_images` (Andy duyệt sha tệp như §3.3): mỗi ảnh E3 `{ma, video, frame, sha256, path, cum}` chép từ danh sách khoá + `nguon: {danh_sach_sha: 8489faa9…, nhan_sha: 86e6344f…}` + `gap_khung: 30`.
2. **Khoá theo cụm khung** (Andy phiên 19, thiếu 1) — `leak_guard.check_no_gold` (R20, cùng mã — không thêm bộ chặn thứ 8): guard **tự gom cụm trên toàn kho LineVue** (`manifest.assign_linevue_clusters`, gap 30, **gộp cả thư mục `anomaly` / `good` của cùng lượt quay** — không tin trường `cum` đã ghi); cụm chứa ảnh gold = **cụm khoá**. Bản ghi train (dò dòng dõi về ảnh gốc) bị **dừng R20** khi (a) `sha256` hoặc `canonical_pixel_sha256` trùng ảnh gold, hoặc (b) thuộc cụm khoá, hoặc (c) cùng lượt quay và cách **mép cụm khoá** ≤ `gap_khung`. Bản ghi cùng lượt quay với ảnh gold mà **không có `frame`** → `INCONCLUSIVE` + dừng (T15). Nhãn giả trên ảnh gold → R31 như cũ.
3. **Nối dây — mọi script dựng / train dữ liệu LineVue, không chỉ `a.py`** (Andy phiên 19, điểm 4): V0 grep 2026-11-03 tìm thấy 4 tệp gọi `.train(` / dựng tập COCO trên LineVue: `ALN-EXP-021/a.py` (`buoc_du_lieu`, `buoc_train`) · `ALN-EXP-022/h.py` · `ALN-EXP-025/lc.py` · `ALN-EXP-026/dv.py`; `scripts/s1_stage0.py` chỉ dữ liệu Hydro → ngoài §3.3b (ghi trong bảng hồi tố). Cách nối: hàm mới `leak_guard.check_train_dir(dataset_dir)` — đọc tệp COCO của thư mục train, dò từng ô về ảnh gốc qua bảng dòng dõi (`du_lieu.json`), gọi `check_no_gold`; **mỗi lời gọi `.train(` phải đi sau `check_train_dir`** và mỗi chỗ dựng tập COCO gọi `check_no_gold` trước khi ghi. Khai cả 4 điểm vào `configs/guard_points.yaml`. **T5i** (kiểu T14): quét `experiments/**/*.py` + `scripts/*.py`, tệp nào có `.train(` / `coco_dataset(` mà không gọi guard trong cùng hàm → đỏ (script mới sau này cũng bị bắt). Thời điểm sửa: xem câu 9 §6.
4. **Hồi tố:** chạy `check_no_gold` trên dữ liệu train đã dựng của EXP-021 … 026 → bảng số ảnh / ô dính E3. Kỳ vọng 0 (E3 chọn sau pilot, đã loại ảnh ≤ 30 khung). > 0 → ghi CA + đánh dấu kết quả liên quan.
5. **Bắt buộc ghi giới hạn vào MỌI báo cáo Stage 0** (Andy phiên 19, thiếu 3): (a) hàm chấm E3 ghi `limitations: [CUNG_VIDEO_KHAC_KHUNG, …]` (+ số ảnh cụm khoá đã xử lý theo câu 10) vào tệp kết quả, thiếu → `check_run_evidence` từ chối (T16); (b) mọi README EXP / báo cáo RPT **thuộc Stage 0** — nhận bằng dòng đầu `Stage: 0` (bắt buộc khai ở mẫu EXP / RPT từ v1.2) **hoặc** `config.yaml` có `cham_tren: gold_e3` — phải có mục **"Giới hạn gold E3"** chứa chữ `CUNG_VIDEO_KHAC_KHUNG` + tình trạng CA-027; thiếu → `scripts/check_docs.py` báo vi phạm, test đỏ, hook chặn commit (**T5j**). Áp cho tệp tạo / sửa từ ngày v1.2 APPROVED; báo cáo Stage 0 cũ (EXP-019 … 026, RPT-013 … 017) chưa chấm trên E3 → thêm dòng giới hạn khi sửa lần sau. Không bao giờ gọi kết quả E3 là "độc lập theo video".
6. **Báo cáo khung gần nhất** (Andy phiên 19, điểm 1): `scripts/e3_khung_gan.py` → với **từng ảnh E3** và **từng tập train** (EXP-021 … 026 + mọi lần train sau đi qua `check_train_dir`): ảnh train cùng lượt quay gần nhất (mã, số khung, `|Δ khung|`) + số ảnh train trong ±100 / ±300 / ±1.000 khung. Ra `runs/ALN-163/khung_gan.json` + bảng 20 dòng trong báo cáo nghiệm thu; `check_train_dir` ghi luôn `min_delta_khung` vào `guard_report.json`. Mục đích: thấy E3 "gần" train tới đâu, không chỉ đạt / không đạt ngưỡng 30.
7. **Canary bằng chính 20 ảnh E3 thật** (Andy phiên 19, điểm 2) — **T5g**: đọc `runs/ALN-135/e2_e3_danh_sach.json`, kiểm sha tệp = `8489faa9…` (lệch → test đỏ), đưa **từng** ảnh E3 thật (đường dẫn + sha thật) vào một manifest train giả → **20 / 20** dừng R20; thêm 1 ô cắt từ ảnh E3 thật → R20 (**T5h**). Không dùng ảnh tổng hợp cho phép thử này. **T5k:** ảnh thật P19 / P17 (cùng cụm E3-02 / E3-07) đưa vào train → R20 (nếu câu 10 chọn giữ 2 ảnh trong gold).
8. **Khoá gold E3 ở MỌI pipeline, không chỉ train** (Andy phiên 19, thiếu 4) — `gold_images` + cụm khoá được **mọi** bộ chặn đọc, không riêng `check_no_gold`:
| Điểm vào | Chặn gì với ảnh / cụm E3 | Bộ chặn |
|---|---|---|
| `train` (RF-DETR, mọi script) | ảnh / ô / dẫn xuất thuộc cụm khoá | LG-2 R20 |
| `pseudo_label` · chọn lô Stage 1 / active learning · tạo task CVAT duyệt (lô không phải gold) | ảnh cụm khoá vào lô sẽ thành nhãn train | LG-2 R20 / R31 (điểm vào mới `chon_lo`) |
| `vlm_call` (GPT / Qwen few-shot, anchor, ví dụ trong prompt) | anchor / ví dụ từ ảnh cụm khoá | LG-6 R30 |
| `fit` · `augment` · chọn ngưỡng / hiệu chỉnh / chọn checkpoint | fit / chọn ngưỡng trên E3 (E3 chỉ để chấm) | LG-7 R32 / R33 · LG-4 R26 |
| `import_data` | ảnh mới trùng pixel ảnh E3 ở vai khác | LG-3 R21 |
| `score_gold` | đọc E3 ghi sổ (LG-5), kèm giới hạn mục 5 | LG-5 R27 |
Mỗi điểm vào khai ở `configs/guard_points.yaml`; **T5i** mở rộng: quét `experiments/**/*.py` + `scripts/*.py` + `src/autoline/*.py`, chỗ nào có `.train(` / `coco_dataset(` / gọi VLM có ảnh ví dụ / tạo task CVAT / chọn lô mà không qua guard → đỏ. **T5l:** mỗi điểm vào trong bảng có 1 canary dùng ảnh E3 thật → đỏ đúng mã.

**Không làm:** khoá E2 (10 ảnh đo giờ vẽ tay, chưa phải gold — câu 7 §6) · chặn ảnh gần trùng theo pixel trong vùng cáp (EXP-012 lo) · nối các điểm vào khác của đợt B–D.

**Chi phí:** 0 USD · 0 GPU · ước ~1–2 giờ Claude (V3). **Báo cáo sau khi làm:** [ALN-RPT-018] nghiệm thu — bảng tiêu chí 8–11 §4 (đạt / không, bằng chứng: output test + bảng hồi tố) + sổ cái SC-… cùng lượt; FID-013 v1.2 → DONE phần §3.3b khi đạt.

### 3.4 LG-3 cổng dữ liệu (R18, R21, R25)
- Mọi nhãn có `label_source`; nguồn v1.5 → dừng (QĐ 10, SRS-NFR-006).
- **`old_defect_folder`: trạng thái `QUARANTINED`** — không vào gold; chỉ ra khỏi cách ly cho một mục đích cụ thể sau khi xác minh nguồn, trùng ảnh, nguồn nhãn. Chuẩn hoá cỡ / định dạng là điều kiện cần, **không phải giấy phép** (QĐ 30 thu chặt QĐ 29 (5)).
- `import_data`: kiểm trùng sha + `canonical_pixel_sha256` cắt ngang video.

### 3.5 LG-4 chọn + so (R26, R35)
- Chọn checkpoint / ngưỡng ghi `selection.json` (`fold_chon`, `fold_cham`, `config_sha256`). `score_eval`: fold chấm nằm trong tập chọn, hoặc chưa có `selection.json` → dừng (QĐ 26 (2)).
- **Hai đường:** `official_compare` chỉ nhận kết quả hợp lệ; `diagnostic_analysis` so được các thử nghiệm chẩn đoán với nhau, nhưng kết quả không vào bảng so, chọn mô hình, cổng khách. Thiếu trường `diagnostic_only` → dừng.

### 3.6 LG-5 sổ đọc gold (R27)
| Hành động | Chính sách |
|---|---|
| `score_holdout` | **một lần** (SRS-CS-009) |
| `view_existing_report` | được xem lại báo cáo đã có; không đọc ảnh, không tính lại |
| `rescore_holdout` | **từ chối**. SRS-CS-009: đọc lần hai = bộ đã lộ → **dựng bộ mới**, không mở lại bộ cũ |
| `score_decision` | gold quyết định chấm nhiều lần được; cấu hình đổi sau khi đọc → cờ `changed_after_read`, **hiện trong báo cáo**, không chỉ nằm trong log |
- Log thêm: `action`, `evaluation_campaign_id`, `model_sha256`, `config_sha256`, `manifest_sha256`, `result_artifact_sha256`, `result_recipients`.
- LG-5 là kiểm soát truy cập + lưu dấu; không xoá được điều người đã xem.

### 3.7 LG-6 sổ anchor (R30, R40)
- Mỗi anchor: `anchor_id → source_image_id → source_video → source_group → transformation → sha256`. Sổ do AutoLine tạo lúc chọn anchor.
- `vlm_call` có anchor: không rõ nguồn · ảnh nguồn thuộc video gold · chấm Hydro fold k mà ảnh nguồn thuộc fold k · ô `audience: human` (bảng FID-007 §3.5) → dừng (QĐ 27 (4)). **Guard tra video + fold từ inventory + tệp split (ALN-028), không tin trường anchor tự ghi** (đúng nguyên tắc §3.1; bỏ so `source_group`).
- **Hoãn** hash cảm nhận trên crop anchor tới sau EXP-012 (giới hạn: anchor do người ngoài dán vào sổ với nguồn sai thì sha không bắt được).

### 3.8 LG-7 fit + gold trắng (R29, R32, R33)
- **Ba loại, không gộp:**
  - **biến đổi cố định** (fix trước): tham số nằm trong cấu hình đã khoá sha trước khi chạy, không phải cờ `fixed: true` tự khai;
  - **fit từ dữ liệu:** có `fit_image_ids` + manifest nguồn; giao phần chấm → dừng;
  - **augment:** dòng dõi về ảnh train; ảnh gốc thuộc phần chấm → dừng.
- **Gold trắng:** task CVAT gold lưu **snapshot lúc tạo**: `annotation_count = 0`, task ID, image manifest sha, timestamp. Khác 0 → dừng.
- Code chỉ xác minh được phần này. Việc **người gán không xem nháp** là quy trình, có **xác nhận riêng** trong biên bản gold (FID-002). Không có trường tự khai `human_blank` làm bằng chứng.

### 3.9 Không có đường vòng trong luồng chính thức
- Không có `--skip-guard`, `--force`.
- Canary chạy trong test. Thí nghiệm chẩn đoán chạy ở môi trường riêng `runs/diagnostic/`, **không có quyền ghi** vào kết quả chính thức.
- Muốn đổi luật → sửa FID, Andy duyệt.

### 3.10 Thứ tự làm + trạng thái được phép ghi
**Một luật chỉ được ghi ENFORCED khi đủ 6 điều:** có code · có canary · có integration test · được gọi ở mọi điểm vào trong phạm vi · đã chạy trên manifest thật · có bằng chứng kết quả. Thêm trạng thái **`IMPLEMENTED_UNWIRED`** vào RPT-007.
| Đợt | Làm | Phụ thuộc | Trạng thái RPT-007 sau đợt |
|---|---|---|---|
| **A1** | schema + `preflight` + report · 4 manifest · LG-2 · LG-3 · R29 · LG-1 (`build_request`, bất biến) · hàm thuần LG-5 · T14 tĩnh · T15 · T16 | không (chỉ cần FID APPROVED) | `IMPLEMENTED_UNWIRED` |
| **A2** | LG-4 · LG-6 | không | `IMPLEMENTED_UNWIRED` |
| **B** | nối `store` / `gold` / `split_audit` / `provenance` | ALN-042 (đợt 3b) | R20, R23, R25, R27 → ENFORCED khi đủ 6 điều. **Xong trước khi chấm gold bằng model / đưa dữ liệu vào train chính thức** |
| **C** | nối VLM + anchor + CVAT | đợt 3c (FID-008); **chỗ nối VLM đầu tiên = `dai_cap.py` của ALN-EXP-015 (bước 3, QĐ 53 / 55), trước FID-008** | R16, R17, R29, R30, R40. **R29 trước khi tạo task gold (ALN-031); R16 / R30 trước lần gọi VLM zero-shot đầu tiên** |
| **D** | nối train + chọn + so; R32 / R33 | FID-011 / FID train | R26, R31–R33, R35 |

R29 xếp đợt đầu vì không sửa lại được: ALN-031 Andy vẽ đứng trước code nền, gold đã vẽ từ nháp thì phải vẽ lại. Nếu task gold tạo trước đợt C, chạy hàm kiểm R29 bằng tay trên export CVAT.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy)
1. **Ma trận canary §5:** 100 % dòng đỏ **đúng mã R của dòng đó**. Lỗi mã khác không tính.
2. **Không chặn nhầm:** `preflight(train)` trên `training_eligible` → 0 vi phạm. Không dùng `raw_inventory` để tuyên bố điều này.
3. **Nhận đúng vùng bảo vệ:** đếm đúng 420 ảnh gold + 39 ảnh cách ly từ `raw_inventory` (2.241 + 4.798 = 7.039 ảnh).
4. **Mã mờ:** 0 va chạm (pixel khác, cùng mã) trên 7.039 ảnh. Các nhóm trùng y hệt (V0: 9 nhóm) có cùng mã là đúng.
5. **Bất biến request:** 100 % cặp ảnh khác nhãn chỉ khác pixel + mã mờ.
6. **Nối dây:** T14 + T16 xanh.
7. Thiếu bằng chứng → dừng, ở mọi bộ chặn (T15).
8. *(v1.2 §3.3b)* **Canary T5b–T5f** đỏ / xanh đúng như bảng §5.
9. *(v1.2)* **Nhận đúng:** đọc registry ra đủ **20 / 20** ảnh E3, sha khớp danh sách khoá `8489faa9…`.
10. *(v1.2)* **Không chặn nhầm pilot:** 25 / 25 ảnh pilot (+ toàn bộ ô dẫn xuất) qua `check_no_gold` → 0 vi phạm.
11. *(v1.2)* **Hồi tố:** bảng EXP-021 … 026 có số ảnh dính E3 cho từng tập train.
12. *(v1.2)* **Nối dây đủ:** 4 / 4 script (`a.py` · `h.py` · `lc.py` · `dv.py`) gọi guard trước `.train(` / trước ghi tập COCO; T5i xanh trên repo thật và đỏ khi thêm 1 script giả không gọi guard.
13. *(v1.2)* **Canary E3 thật:** T5g 20 / 20 + T5h đỏ R20; sha danh sách = `8489faa9…`.
14. *(v1.2)* **Khung gần nhất:** `khung_gan.json` có đủ 20 ảnh × mọi tập train, mỗi dòng có `|Δ khung|` nhỏ nhất.
15. *(v1.2)* **Giới hạn bắt buộc:** T5j đỏ với 1 README giả `Stage: 0` thiếu mục "Giới hạn gold E3"; `check_docs` 0 vi phạm trên repo thật.
16. *(v1.2)* **Khoá cụm:** guard tự gom cụm toàn kho cho ra đúng 2 cụm khoá dính pilot (E3-02 ↔ P19, E3-07 ↔ P17) như kiểm chỉ-đọc; T5k đỏ (nếu giữ 2 ảnh).
17. *(v1.2)* **Mọi pipeline:** T5l — mỗi điểm vào ở bảng mục 8 đỏ đúng mã với ảnh E3 thật; T5i xanh trên repo thật.

## 5. Test / phép đo
Tệp: `tests/test_leak_guard.py`, `tests/test_guard_wiring.py`. Dùng fixture chung; mỗi luật **một tình huống vi phạm riêng**, kiểm đúng mã lỗi.
| Luật | Test | Cố ý làm sai | Điểm vào | Phải đỏ |
|---|---|---|---|---|
| R16 | T1 · T2 · T3 | tên `val_anomaly_x.jpg` trong request · 2 ảnh khác nhãn khác trường ngoài pixel / mã · MIME theo tệp gốc | VLM local, API | R16 |
| R17 | T4 | `C02_B01_frame_000376` trong request / log / cache key | VLM, log, cache | R17 |
| R20 | T5 · T6 | ảnh `new_inspection_09` trong train · crop gốc `_14`; bản ghi thiếu dòng dõi | train | R20 |
| R20 *(v1.2)* | T5b · T5c · T5e | ảnh E3 trong train · ảnh cùng video cách ảnh E3 ≤ 30 khung · crop / ô dẫn xuất từ ảnh E3 | train | R20 |
| R20 *(v1.2)* | T5d | ảnh pilot cùng video E3, cách > 30 khung | train | **xanh** (không chặn nhầm) |
| R20 *(v1.2)* | T5f | bản ghi cùng video ảnh E3, không có `frame` | train | `INCONCLUSIVE` + dừng |
| R20 *(v1.2)* | T5g · T5h | **20 ảnh E3 thật** (danh sách sha `8489faa9…`) đưa vào manifest train · 1 ô cắt từ ảnh E3 thật | train | R20 (20 / 20 + 1) |
| — *(v1.2)* | T5i | script có `.train(` / `coco_dataset(` không gọi guard | CI | đỏ |
| — *(v1.2)* | T5j | README / RPT nhắc gold E3 thiếu `CUNG_VIDEO_KHAC_KHUNG` · tệp kết quả chấm E3 thiếu `limitations` | check_docs · official_compare | đỏ · từ chối |
| R31 | T7 | nhãn giả trên ảnh gold vào train | pseudo_label, train | R31 |
| R23 | T8a · T8b · T8c | model `CONTAMINATED` · không có provenance · model cha nhiễm (đệ quy) | score_gold | R23 |
| R25 | T9a | nhãn nguồn v1.5 | import, train | R25 |
| R18 | T9b | `old_defect_folder` vào gold; ra khỏi cách ly chỉ với `normalized` | import, gold_task, train | R18 |
| R21 | T9c | ảnh trùng cắt ngang video gold | import_data | R21 |
| R26 | T10a | chấm fold đã dùng để chọn | score_eval | R26 |
| R35 | T10b | kết quả `diagnostic_only` vào `official_compare` | official_compare | R35 |
| R27 | T11a · T11b | `score_holdout` lần 2 · `rescore_holdout` | score_gold | R27 |
| R30 | T12a | anchor không rõ nguồn · từ video gold | vlm_call | R30 |
| R40 | T12b | anchor từ fold đang chấm · ô `audience: human` | vlm_call | R40 |
| R32 | T13a | fit trên phần chấm; tham số "cố định" không có trong cấu hình đã khoá | fit | R32 |
| R33 | T13b | augment từ ảnh chấm | augment | R33 |
| R29 | T13c | task gold snapshot có annotation | gold_task | R29 |
| — | T14 | điểm vào mới chưa khai · điểm vào đã khai bị bỏ `preflight` | CI | đỏ. Từ đợt B: mỗi điểm vào có integration test: guard chạy **trước** hành động; guard lỗi thì hành động **không** chạy |
| — | T15 | thiếu dữ liệu để kết luận | mọi điểm vào | `INCONCLUSIVE` + dừng |
| — | T16 | kết quả không có report · report sai sha | official_compare, báo cáo | từ chối |

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
**Rủi ro:**
- **An toàn giả:** đợt A chưa bảo vệ pipeline; chỉ là nền. → trạng thái `IMPLEMENTED_UNWIRED`, 6 điều cho ENFORCED.
- **Có hàm mà không được gọi** → API có kiểm soát + T14 + T16.
- **Chặn nhầm làm chậm việc** → tiêu chí 2 trên `training_eligible`.
- **Khối lượng đợt A1 lớn hơn sau phản biện** (schema, 4 manifest, provenance đệ quy). Chưa ước công chắc; nếu quá dài thì cắt về LG-2 + LG-3 + R29 trước.
- **Schema manifest có thể lệch** `manifest` đợt 3a → khớp lại ở ALN-040.

**Câu hỏi — Andy đã quyết cả 5, QĐ 30 (Tin #254 "ok"), theo đề xuất:**
1. **Thêm SRS-CS-011?** **Đề xuất có, phạm vi đúng LG-1…LG-7:** "SHALL bắt buộc áp các luật chống rò đã duyệt bằng bộ chặn phần mềm tại mọi điểm vào đã đăng ký (LG-1…LG-7). SHALL từ chối chạy khi kiểm tra không đạt **hoặc thiếu bằng chứng**. SHALL lưu báo cáo kiểm tra (manifest, sha cấu hình, phiên bản code, vi phạm, giới hạn). SHALL ngăn kết quả chẩn đoán đi vào chọn mô hình, so sánh chính thức, nghiệm thu khách. Một bộ chặn chỉ được coi là ENFORCED khi có code, canary, test nối dây và đã kiểm trên manifest thật. **Qua bộ chặn KHÔNG được hiểu là đã loại hết rò, phơi nhiễm pretrain hay phơi nhiễm người.**"
2. **Cách ly `ni_09` + `ni_14` theo video ngay?** **Đề xuất có;** FID-002 chốt chính thức.
3. **Không có cờ bỏ qua trong luồng chính thức?** **Đề xuất không có;** canary + chẩn đoán chạy môi trường riêng.
4. **Làm A1 rồi A2 ngay sau khi duyệt, B–D theo phụ thuộc, EXP-012 song song?** **Đề xuất có.**
5. **`old_defect_folder` = QUARANTINED** (chặt hơn QĐ 29 (5): chuẩn hoá xong vẫn chưa được train, phải xác minh nguồn + nguồn nhãn cho từng mục đích)? **Đề xuất có.**

**Câu hỏi v1.2 (§3.3b) — Andy duyệt cả 6–9 theo đề xuất (QĐ 115, Andy #927 "approve"); 10 = QĐ 114:**
6. **E3 cùng video với pilot (14 / 14):** chấm trên E3 = "cùng video, khác khung > 30", không độc lập theo video. LineVue không còn video nào ngoài pilot trừ `_09` / `_14` (đang là gold ứng viên LVL, nhãn v1.5 khoá — QĐ 92). **Đề xuất: chấp nhận E3 làm gold với giới hạn `CUNG_VIDEO_KHAC_KHUNG` ghi bắt buộc trong mọi báo cáo chấm E3.**
7. **E2 (10 ảnh) có khoá không?** **Đề xuất không** — E2 dùng đo giờ vẽ tay, sau có thể vào train.
8. **`gap_khung = 30` tính từ mép cụm khoá** (cụm gom trên toàn kho, gộp `anomaly` / `good`)? **Đề xuất có.**
10. ✅ **Đã quyết — QĐ 114 (Andy #924):** đơn vị khoá = **toàn bộ cụm khung** chứa ảnh E3, không theo mã ảnh riêng lẻ; mọi ảnh trong cụm khoá bị loại khỏi train (→ (b) theo cụm). Kiểm (V0): 20 cụm gold / 97 ảnh kho; ảnh bộ khác trong cụm gold chỉ có **P19** (cụm E3-02) và **P17** (cụm E3-07); P18 không thuộc cụm khoá nào. **Kế hoạch chống rò đối chiếu ở bảng dataset:** `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + `DATASET_TABLE.xlsx` sheet 9 (tự sinh; `--check` đỏ khi ảnh train / đo giờ cùng cụm gold chưa ghi `loai_khoi_train` trong `configs/data_sources.yaml`) — guard §3.3b-2 dùng **cùng hàm gom cụm** với bảng, không hai luật. *(Câu gốc:)* E3-02 / E3-07 cùng cụm với P19 / P17 (CA-027) — xử lý thế nào? (a) **bỏ 2 ảnh khỏi gold E3 → 18 ảnh / 14 lượt quay / 54 box** (đếm lại khi làm) · (b) giữ 20 ảnh gold, **loại P17 / P19 khỏi mọi tập train** mà kết quả chấm trên E3 · (c) giữ cả hai, báo số chấm có / không 2 ảnh. **Đề xuất (b)** nếu bước 2a train lại từ đầu (chỉ mất 2 / 25 ảnh train, gold giữ đủ 20 ảnh Andy đã vẽ); model đã train (EXP-021 … 026) chấm trên E3 thì báo kiểu (c). Kèm: sửa `chon_e2_e3.py` gom cụm trên toàn kho + test.
9. **Thời điểm nối dây.** Bản đầu ghi "sau khi EXP-026 train xong" — Claude kiểm lại: `dv.py --buoc train` dùng tập dữ liệu dựng sẵn của EXP-021, không gọi `buoc_du_lieu`; `--buoc cham` chỉ dùng `nap` / `_cham_tap` / `_tong` / `nms_keep`. **Đề xuất: sửa được ngay, nhưng `dv.py` chỉ thêm lời gọi guard trước `.train(` (lượt chạy lại sau đó dừng nếu dính E3 — kỳ vọng không); commit trước khi chạy `--buoc cham` để RUN_INFO không ghi `git_dirty`.**

Bài học áp dụng: `ALN-REF-008 BH-M9` (rò qua video) · `ALN-REF-008 BH-D3` (rủi ro rò dữ liệu) · CA-006 (chỉ ghi "đã chặn" khi có code + kiểm thật) · RPT-007 §3e (dHash toàn khung LineVue báo nhầm).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Bản đầu (ALN-047; Andy Tin #248): 7 bộ chặn / 16 mục; dùng lại code LVL; một cửa `preflight`; 4 đợt nối dây; T1–T15; 4 câu hỏi |
| v0.2 | 2026-10-30 | Phản biện Grok (CONS-013, Andy Tin #250): đợt A1 / A2 · R29 lên A1 · bằng chứng lúc chạy + T16 · hoãn phash anchor · câu giới hạn cố định |
| v0.3 | 2026-10-30 | Phản biện GPT (CONS-013 v0.2, Andy Tin #252) + nguyên tắc lớp bảo vệ Andy: guard đọc bằng chứng, không đọc lời khai · provenance tính từ manifest, đệ quy model cha, `EXTERNAL_PRETRAIN_UNVERIFIED` · 2 hash + `build_request`, bất biến cả request · LG-5 tách hành động (`rescore_holdout` từ chối theo SRS-CS-009, **không** mở campaign mới trên bộ cũ) · LG-7 bỏ bằng chứng tự khai, snapshot task gold · 4 manifest · `official_compare` / `diagnostic_analysis` · ma trận canary từng luật + ma trận điểm vào · `IMPLEMENTED_UNWIRED` + 6 điều cho ENFORCED · câu 5 cách ly `old_defect_folder` |
| v1.0 | 2026-10-30 | **APPROVED** (QĐ 30, Andy Tin #254 "ok"): đủ 5 câu §6; thêm SRS-CS-011 (SRS v3.3); `old_defect_folder` QUARANTINED thu chặt QĐ 29 (5) |
| v1.1 | 2026-10-30 | Sửa nhỏ khi code đợt A2: LG-6 tra fold theo ảnh nguồn từ tệp split (không so `source_group` tự ghi) · khai điểm vào `diagnostic_analysis`. Không đổi quyết định |
| v1.1 · ghi chú | 2026-10-31 | Sửa chữ theo QĐ 55 (Andy "ok hết"), không đổi nội dung đã duyệt: §… đợt C ghi EXP-015 là chỗ nối VLM đầu (QĐ 53) · dòng "Bước pipeline: 5" |
| v1.2 DRAFT | 2026-11-03 | §3.3b LG-2b khoá gold theo từng ảnh (E3 20 ảnh, cùng 14 video với pilot) + nối dây `a.py` + hồi tố EXP-021 … 026 + giới hạn `CUNG_VIDEO_KHAC_KHUNG` · T5b–T5f · tiêu chí 8–11 · câu 6–9 (ALN-163, Andy phiên 19). Bổ sung 4 điểm Andy (phiên 19): khung gần nhất (§3.3b-6, tiêu chí 14) · canary 20 ảnh E3 thật T5g / T5h · ép `CUNG_VIDEO_KHAC_KHUNG` qua `check_docs` + `limitations` (T5j) · nối dây cả 4 script `a.py` / `h.py` / `lc.py` / `dv.py` + quét T5i; câu 9 sửa (không cần chờ EXP-026). Lần 2 (Andy "Thiếu 1–4"): khoá theo **cụm khung toàn kho** · kiểm 20 ảnh E3 thật ngay → **CA-027** (E3-02 / E3-07 cùng cụm P19 / P17) · giới hạn bắt buộc mọi báo cáo `Stage: 0` · khoá E3 ở mọi điểm vào (bảng mục 8, T5k / T5l) · câu 10. |
| v1.2 | 2026-11-03 | **APPROVED** (QĐ 115, Andy #927 "approve"): câu 6–9 theo đề xuất · câu 10 = QĐ 114 (khoá toàn cụm) |
| v1.2 · nghiệm thu §3.3b | 2026-11-03 | ALN-163 code xong — [ALN-RPT-018](../records/reports/ALN-RPT-018_20261103_NGHIEM_THU_KHOA_GOLD_E3/README.md): tiêu chí 8–14, 16 ĐẠT (10 theo QĐ 114: 23 / 25 pilot qua, P17 / P19 chặn) · 15 / 17 một phần (kết quả chấm E3 `limitations` + điểm vào chọn lô / CVAT / fit / import: làm khi có code) · hồi tố 13 / 13 thư mục train cũ FAIL R20 (P17 / P19). Chưa ENFORCED (thiếu integration test động) |
