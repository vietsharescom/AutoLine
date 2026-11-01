# ALN-FID-013 — Bộ chặn rò: kiểm bằng code, từ chối chạy khi vi phạm hoặc thiếu bằng chứng
ID: ALN-FID-013 | Version: v1.1 | Status: APPROVED | Date: 2026-10-30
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

## 5. Test / phép đo
Tệp: `tests/test_leak_guard.py`, `tests/test_guard_wiring.py`. Dùng fixture chung; mỗi luật **một tình huống vi phạm riêng**, kiểm đúng mã lỗi.
| Luật | Test | Cố ý làm sai | Điểm vào | Phải đỏ |
|---|---|---|---|---|
| R16 | T1 · T2 · T3 | tên `val_anomaly_x.jpg` trong request · 2 ảnh khác nhãn khác trường ngoài pixel / mã · MIME theo tệp gốc | VLM local, API | R16 |
| R17 | T4 | `C02_B01_frame_000376` trong request / log / cache key | VLM, log, cache | R17 |
| R20 | T5 · T6 | ảnh `new_inspection_09` trong train · crop gốc `_14`; bản ghi thiếu dòng dõi | train | R20 |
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
