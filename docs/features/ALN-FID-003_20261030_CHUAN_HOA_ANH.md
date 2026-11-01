# ALN-FID-003 — Chuẩn hoá ảnh: tách vùng cáp + loại artifact nền, không làm mất lỗi
ID: ALN-FID-003 | Version: v1.2 | Status: APPROVED | Date: 2026-10-30
Truy vết: SRS-DATA-006, SRS-DATA-007, SRS-DATA-013, SRS-CS-011 | Bước pipeline: 3 · THÊM
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/normalize.py` (mới) · `tests/test_normalize.py`
Dự án: AutoLine (project_id: autoline)
Căn cứ: QĐ 32, 33, 36, 41 · [ALN-CONS-017](../records/consultations/ALN-CONS-017_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID003.md) · [ALN-CONS-019 v0.4](../records/consultations/ALN-CONS-019_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID006.md) (phần FID-006 đòi ở phía tạo dẫn xuất; §2.5 GPT kiểm chéo FID-003 v1.1; §2.6 GPT kiểm chéo FID-006) · EXP-013 · FID-005 v1.3 · FID-006 v0.6

## 1. Mục tiêu (1–2 câu)
**Loại thông tin nền không liên quan mà không xoá thông tin thị giác cần thiết để nhận diện lỗi** ([Andy Tin #451](../records/source/20261030_andy_aln_muc_tieu_che_nen_khong_mat_loi.md)). Không phải xoá sạch mọi thứ ngoài thân cáp: phân vân giữa còn sót ít nền và mất đầu sợi chìa thì **giữ sợi chìa**.

## 2. Phạm vi — làm / không làm
**Làm (FID này quản lý):**
- **Hydro, bắt buộc trước train chính thức:** mask + bỏ thước, dải xanh + cổng chất lượng mask + dòng dõi.
- EXP chọn cách xử lý nền.
- **LineVue (QĐ 53: phần dải cáp làm ngay, trước thu gọn khung — ALN-038 / EXP-015):** cùng hợp đồng, mask SAM 3. Ảnh chưa qua không vào train chung (R15, SRS-DATA-013).

**Không làm:** sửa `data/raw` · S1 xoay, S2 cắt, S3 cỡ sợi, S5 metadata, thu gọn khung (FID riêng; pipeline_map sẽ sửa) · crop, resize trong bước này · dán nền ngẫu nhiên · khảo sát thêm R14 (QĐ 36) · xoá màu thật trên cáp.

**Ba việc tách riêng:** (1) tách vùng cáp · (2) tô nền · (3) chính sách đầu vào. Đạt (1) không có nghĩa (2), (3) đúng.

## 3. Cách làm (đầu vào → xử lý → đầu ra; lệnh / model / cấu hình)
### 3.1 Định nghĩa vùng
"Ngoài mask" **không đồng nghĩa** "nền": có thể là sợi bị phân đoạn thiếu.
| Vùng | Nghĩa | Xử lý |
|---|---|---|
| `M_core` | thân cáp | giữ |
| `M_ext` | sợi chìa xác nhận thuộc cáp | giữ |
| `U` | không chắc | **mặc định giữ**, đếm, audit mẫu |
| `BG` | chắc chắn nền | tô |

Không dùng dilation trơn để nối sợi: có thể kéo cả thước vào mask. Không coi "dính thân cáp" là thuộc cáp, cũng không coi "tách rời" là nền.

### 3.2 Tạo mask
**Hydro (màu, không model):**
1. Mặt nạ không xanh trên phần ảnh trên dải; khép dọc để lấp rãnh sợi; thành phần lớn nhất = **`M_core` ứng viên**. Theo thân thật, không khớp đường thẳng (EXP-013 N1 fail ở cáp phình).
2. `M_ext`: thành phần không xanh mảnh, sát `M_core`, không chạm vùng thước.
3. Thành phần chạm mép dải, xa thân cáp, **khớp luật nhận dạng thước** (EXP-013): → `BG`. Thước chạm cáp → `U`, trạng thái REVIEW.
4. **Mọi thành phần không xanh còn lại** (không thuộc `M_core`, `M_ext`, không được xác nhận là thước) → **`U`, giữ** — kể cả sợi đứt tách hẳn khỏi thân, sợi xa thân, sợi mảnh (v1.2, GPT P0-1). **Không được đưa sang `BG` chỉ vì không thuộc thành phần lớn nhất.** Chỉ thứ được xác nhận là nền / thước mới vào `BG`.
5. `U` còn gồm dải sát mép mask, chưa chắc.
6. **Không dùng box gold để tạo mask** (không giữ / tô theo vị trí box): xử lý khác nhau giữa ảnh có lỗi và không lỗi là tín hiệu rò nhãn (QĐ 32: cùng cách xử lý mọi ảnh). Box chỉ dùng để **kiểm** sau (T2).

**LineVue (QĐ 53: làm ngay — ALN-038 / EXP-015):** Qwen box "the cable" → SAM 3 → mask, chạy tuần tự, dọn VRAM giữa 2 model. Cờ chất lượng: `no_box` · `empty_mask` · `mask_lt_1pct` · `mask_gt_40pct` · `sam3_iou_lt_0.9` (theo script LVL-EXP-022, chép lại khi làm).

**Bootstrap có ghi:** Qwen nhìn ảnh gốc chỉ để tìm cáp là **ngoại lệ**: không phải bước VLM tìm lỗi, kết quả không thành nhãn giả, ghi model, revision, hash box.

**Hai đường tách riêng (v1.2, GPT P0-9):** (a) **tiền xử lý LineVue cho train**: đợt sau, chưa làm ở giai đoạn Hydro · (b) **tiền xử lý gold LineVue cho chấm**: chỉ chạy trong một **chiến dịch chấm** do FID-006 cấp (`scoring_campaign_id`), mọi cấu hình (`transformation`, mask model revision, prompt hash, màu nền, hợp đồng ghi tệp) **khoá trước khi đọc ảnh gold**; không xem kết quả gold rồi sửa mask / cấu hình trong cùng chiến dịch; sửa → phiên bản mới + chiến dịch mới theo FID-006. Đầu ra mang tổ tiên gold, không vào train, hiệu chỉnh, anchor / prompt, chọn model.

### 3.3 Tô nền
- Chỉ tô `BG`. Giữ khung, giữ toạ độ box (`box_transform: identity`). Không đổi pixel trong `M_core`, `M_ext`, `U`.
- Viền xanh: điểm đạt luật màu EXP-013 trong dải sát mép là **ứng viên `BG`** (v1.2, GPT P0-2). Ứng viên kề `M_ext` hoặc `U` → giữ là `U`. Không áp luật màu vào trong thân cáp. Luật màu không chứng minh mọi điểm xanh ngoài thân cáp là vô hại (R14 không khảo sát thêm, QĐ 36).
- Áp cho **mọi ảnh** của nguồn, không xử lý riêng ảnh có dấu.
- **Màu chưa chốt** (§3.6). Ứng viên: đen · xanh dương đậm · xám 128. Loại xanh lá.

### 3.4 Mask hỏng
Trạng thái mỗi ảnh: PASS · REVIEW · FAIL. **Ảnh REVIEW / FAIL không vào train, không vào VLM chính thức, đếm riêng.** Không dùng ảnh gốc thay thế, vì làm lọt thước và tạo khác biệt xử lý. Thiếu `status` / không tìm thấy mask / hash mask lệch → coi như FAIL. Lưu `mask_area`, `mask_confidence` nếu có. **PASS chỉ nói mask đạt chất lượng; không chứng minh không mất lỗi, không chứng minh dữ liệu sạch, không cấp quyền dùng.**

**Báo cáo loại trừ (v1.2, GPT P0-4)** — loại REVIEW / FAIL có thể bỏ đúng ca khó: báo số ảnh PASS / REVIEW / FAIL · số box / nhóm / lớp nằm trên ảnh bị loại · tỉ lệ ảnh bị loại theo lớp · **cặp (nhóm, lớp) bị loại hoàn toàn** · theo cáp / lượt · mã lý do. Có cặp (nhóm, lớp) bị loại hoàn toàn → **báo Andy quyết**, không coi tập còn lại là đại diện. Không chuyển REVIEW thành PASS để tăng dữ liệu.

### 3.5 Chính sách đầu vào + dòng dõi
| Dùng cho | Đầu vào |
|---|---|
| Train chính thức | chỉ ảnh dẫn xuất PASS, cách xử lý thắng ở §3.6 |
| VLM chính thức, EXP-004 chấm | như trên |
| Zero-shot thử nghiệm Hydro | dự phòng §3.7, gắn nhãn tạm |
| Nhánh RAW của EXP §3.6 | đối chứng; model đó không dùng |

Lưu `data/derived/<nguon>_nen_v<n>/` ngoài git, lập bằng `write_manifest(kind="derived", parent=…)` (FID-006). Mỗi ảnh:
`image_id` · `parent_image_id` · `source_sha256` · `mask_id` · `mask_source_image_id` · `mask_sha256` · `mask_method` · `mask_model_revision` · `mask_prompt_hash` · `normalize_version` · `background_color` · `processor_config_hash` · `transformation_id` · `serialization_contract_sha256` · `output_sha256` · `output_image_content_id` · `annotation_ref` · `box_transform` · `status` · `exclusion_reason`. **Lưu cả mask**, không chỉ hash. Nhãn không sao chép. Dẫn xuất của gold vẫn là gold (R20).

**Tên hash theo FID-005 v1.3 §3.1 (một nghĩa, v1.2, GPT §3.1):** `source_sha256` = byte tệp ảnh parent · `mask_sha256` = byte tệp mask PNG · `output_sha256` = byte tệp ảnh dẫn xuất PNG · `output_image_content_id` = hash pixel chuẩn hoá của ảnh dẫn xuất (`leak_guard.canonical_pixels`). Không dùng một tên cho cả byte lẫn pixel.

**Liên kết nhãn (`annotation_ref`, v1.2, GPT §3.2):** trỏ phiên bản nhãn nguồn (`gold_version` FID-005: sha nhãn, `box_method`, taxonomy, chính sách vẽ) + danh sách `gt_id` của ảnh parent. Nhãn nguồn đổi → dẫn xuất cũ **không** tự nhận nhãn mới. `box_transform: identity` được **kiểm bằng dữ liệu** (kích thước ảnh ra = ảnh vào), không chỉ ghi.

### 3.5b Dòng dõi kiểm chứng được (v1.1, sửa v1.2 — CONS-019 v0.2, v0.4)
FID-006 v0.6 kiểm các trường dưới bằng `verify_edge` (ảnh parent + mask + mục phép biến đổi + ảnh ra, cùng lúc) và tính vai trò bằng `lineage.resolve`; FID-003 chỉ **tạo + khai** dòng dõi, không tự cấp quyền dùng.
FID-006 xác minh từng cạnh dòng dõi bằng **dựng lại**; phía tạo dẫn xuất phải làm cho việc đó được:
- **Đúng 1 parent** mỗi ảnh dẫn xuất; parent là ảnh gốc trong `raw_inventory` hoặc ảnh dẫn xuất có dòng dõi đủ. Không ảnh ghép nhiều nguồn.
- **Mask là artefact đầu vào, không phải parent thứ hai** (v1.2, GPT P0-5): `mask_source_image_id` **phải bằng** `parent_image_id`; mask tạo từ ảnh dẫn xuất trước thì truy ngược được tới ảnh gốc; kiểm `mask_sha256` trên tệp thật.
- **Dựng lại tất định:** cùng parent + mask + `transformation_id` → **cùng từng byte** `output_sha256`, trong **môi trường đã khoá** (tệp khoá FID-005 v1.3; không tuyên bố tái lập trên hệ điều hành / phiên bản khác). Không tất định → cạnh INCONCLUSIVE ở FID-006, ảnh không vào train.
- **Hợp đồng ghi tệp (`serialization_contract`, v1.2, GPT P0-6)** — cấu hình bất biến có sha: Pillow (bản ghim) · RGB 8 bit, thứ tự kênh RGB · PNG `compress_level` cố định, `optimize=False` · **không ghi metadata / chunk phụ** (bỏ EXIF, ICC, text) · ghi tạm → đọc lại kiểm pixel → đổi tên; hash lấy **sau khi** ghi xong và đọc lại.
- **Danh mục phép biến đổi (`configs/transformations.yaml`, v1.2, GPT P0-7):** mỗi mục: `transformation_id` bất biến · `normalize_version` · cấu hình đầy đủ (hoặc trỏ tệp bất biến) + `processor_config_hash` · `serialization_contract_sha256` · commit code · phiên bản thư viện · trạng thái được dùng. Mục đã dùng tạo dữ liệu **không sửa tại chỗ**; đổi cấu hình = mã mới. FID-006 dựng lại theo **nội dung** mục đó, không chỉ kiểm tên.
- **Mask gắn đúng ảnh:** mask mang `source_sha256` của parent; mask của ảnh khác → từ chối (khớp FID-005 PR6).
- **`usage` / vai trò kế thừa từ ảnh gốc**, không khai lại: gốc là gold → dẫn xuất là gold; gốc thuộc fold chấm → dẫn xuất thuộc fold chấm (FID-006 F7). Bản ghi dẫn xuất không có trường `source_video` tự khai. Trường vai trò nếu có trong manifest chỉ để tra nhanh; **FID-006 tính lại** từ tổ tiên + tệp chia khoá, không tin trường ghi sẵn (v1.2, GPT P0-8).
- **Ảnh parent trùng pixel** (GPT N18): dựng lại khớp `output_sha256` không chứng minh đúng parent khi 2 ảnh gốc trùng pixel. Parent được xác minh bằng **ID + `source_sha256` của chính tệp đó**; trùng nội dung giữa 2 video bị `leak_guard` R21 (`check_cross_video`) chặn từ trước.
- **Ghi manifest nguyên tử** (ghi tạm rồi đổi tên; FID-005 MF10) qua điểm vào "tạo dẫn xuất" đã đăng ký ở `guard_points.yaml` (FID-006 danh mục điểm vào).
- **`status` nằm trong manifest dẫn xuất** (PASS · REVIEW · FAIL); cổng train FID-006 đọc trường này (L18).

### 3.6 EXP so cách xử lý nền (mã khi lập, README riêng)
- **Câu hỏi:** che nền có giúp, hay làm model kém hơn?
- **Nhánh:** RAW · tô đáy · Masked × 3 màu, cùng detector, cấu hình, phép chia khoá.
- **Dữ liệu:** Hydro. Chọn trên fold chọn, giữ / bỏ trên fold chấm. **Không dùng gold LineVue.** LineVue chưa có nhãn dev hợp lệ (QĐ 10) nên kết quả ghi "chỉ Hydro, chưa xác nhận trên LineVue".
- **Chỉ số:** FID-000: Recall (nhóm, lớp) · Coverage · Precision, theo lớp, riêng `broken strand`. Thêm: FP gần biên mask, dự đoán ngoài mask để phát hiện **model học đường viền**.
- **"Không kém"** = cận dưới KTC 95 % của hiệu ≥ −0,03 so với RAW (cùng mức SRS-S1-004, §3.10 FID-000), **bootstrap ghép cặp theo cùng cụm** (`stats` FID-005), không bootstrap hai nhánh độc lập. Chung và `broken strand`; `broken strand` < 30 nhóm thì chỉ báo.
- **So sánh công bằng (v1.2):** cùng tệp chia khoá, nhãn, detector, cấu hình train, chính sách ngưỡng confidence; không chọn checkpoint / ngưỡng trên fold chấm; tiêu chí chọn nhánh khoá trước khi xem fold chấm. **RAW là một nhánh đối chứng của EXP; không trộn ảnh RAW và ảnh đã xử lý trong cùng một nhánh.**
- **Chỉ chạy được sau** code train (đợt 3d) + cổng FID-006.
- **Việc tiếp:** Masked không kém → chốt Masked, màu tương phản cao nhất đạt · chỉ tô đáy không kém → chốt tô đáy · không nhánh nào không kém → Andy quyết.

### 3.7 Dự phòng tô đáy
Tô từ hàng 820 trên mọi ảnh Hydro, thư mục `hydro_bottom_strip_v0`. **Chỉ để chạy thử zero-shot.** Không train, không gộp với ảnh đã chuẩn hoá, không dùng kết luận chất lượng. EXP-013: chạm 29 ảnh thân cáp, 7 box.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy; số + đơn vị đếm)
| # | Phục vụ | Tiêu chí | Phạm vi |
|---|---|---|---|
| T1 | hết thước | không còn thước **trong vùng giữ**: tự động dò trên 1.280 ảnh có thước (EXP-013) + audit | Hydro |
| T2a | giữ lỗi | báo tỉ lệ tâm box trong vùng giữ, theo lớp × cáp; **chỉ số phụ** | toàn bộ 3.864 box |
| T2b | giữ lỗi | báo phân phối diện tích box được giữ, theo lớp | toàn bộ box |
| T2c | giữ lỗi | **xem tận mắt** mọi box giữ < 50 % + mẫu box 50–90 %: **0 trường hợp phần lỗi nhìn thấy bị tô**. Claude xem, Andy xác nhận | danh sách |
| T2d | giữ lỗi | (v1.2, GPT P0-3) **mọi box giao `BG`** (dù giữ 95 %): báo tỉ lệ box trong vùng giữ / trong `BG` / giao `U`; **xem tận mắt hết**, ưu tiên `broken strand`, lỗi sát biên, sợi chìa, box nhỏ. **0 trường hợp phần lỗi nhìn thấy bị tô** — không phải tỉ lệ chấp nhận. Đếm riêng ca không kết luận được (nhãn chỉ có box). Box giao `BG` là tín hiệu kiểm, box không giao `BG` không tự chứng minh giữ lỗi | danh sách |
| T3a | nền | không còn nền xanh ngoài vùng giữ theo luật màu EXP-013 | toàn bộ Hydro |
| T3b | cáp nguyên vẹn | điểm ảnh trong vùng giữ **khớp 100 %** ảnh gốc | toàn bộ |
| T4 | không đụng gốc | `data_table --deep` 0 biến động trước + sau; không ghi vào `data/raw` | toàn bộ |
| T5 | chọn cách xử lý | theo §3.6 | EXP |
| T6 | chất lượng mask | audit phân tầng 60 ảnh: cáp phình · sợi chìa · lỗi sát biên · thước gần cáp · lóa · ảnh thường. Báo thiếu, thừa, sai biên. Không đại diện toàn bộ | mẫu |
| T7 | dòng dõi | mọi ảnh dẫn xuất đủ trường §3.5; dựng lại từ gốc + mask + `transformation_id` ra đúng `output_sha256` **và** `output_image_content_id` **trên 100 % ảnh, 2 tiến trình độc lập, cùng môi trường khoá**; đọc lại ảnh ra kiểm pixel + không chunk ngoài hợp đồng ghi tệp | toàn bộ |
| T8 | không lọt | 0 ảnh REVIEW / FAIL / thiếu `status` trong manifest train | manifest |
| T9 | thiên lệch loại trừ | báo cáo loại trừ §3.4 đủ trường; cặp (nhóm, lớp) bị loại hoàn toàn → Andy quyết | báo cáo |

**Làm ngay / chưa train / không tuyên bố (v1.2, GPT §7):** code được phần cấu trúc (4 vùng, lưu mask + hash, đọc nguồn chỉ đọc, ghi PNG theo hợp đồng, dòng dõi, kiểm `box_transform`, manifest `status`) · **chưa dùng để train chính thức** tới khi T1–T9 qua, FID-006 xác minh đường tạo dẫn xuất, chiến dịch gold khoá · **không tuyên bố**: PASS = không mất lỗi · mask đúng cỡ = đúng ảnh · dựng lại khớp = đúng parent · dẫn xuất gold PASS dùng được để train · N15 PASS = R20 ENFORCED · T1 hết thước = hết mọi lỗi nền.

**Không có cổng % cho T2:** thử 180 ảnh Hydro (342 box, tâm box: 193 / 193 lớp khác · 140 / 149 `broken strand` = 93,96 %; 12 box giữ < 50 %) cho thấy tâm box không đủ chứng minh. T1, T6 có xem mẫu là **kiểm phương pháp**, không phải khảo sát R14 đã bỏ ở QĐ 36.

**Việc tiếp theo kết quả:** T2c có lỗi bị tô → sửa mask, không nới · T3b lệch → sửa code · T6 nhiều lỗi → sửa rồi đo lại, không đổi tiêu chí · REVIEW quá nhiều → Andy quyết.

## 5. Test / phép đo (test nào, phá thử nào, ghi kết quả vào ALN-RECORD nào)
Ảnh dựng tay, `tests/test_normalize.py`. **Canary (phá → phải lỗi đúng mã):**
| Mã | Đưa vào | Kết quả bắt buộc |
|---|---|---|
| N1 | sợi chìa dính thân cáp | giữ |
| N2 | sợi chìa tách rời nhẹ | `U`, giữ |
| N3 | thước xa cáp | tô |
| N4 | thước chạm cáp | REVIEW |
| N5 | viền xanh sát mép | tô |
| N6 | điểm xanh trong thân cáp | **không đổi** |
| N7 | mask rỗng / nhỏ bất thường | FAIL |
| N8 | ảnh REVIEW trong manifest train | từ chối |
| N9 | chỉ tô ảnh có thước | test đỏ: phải tô mọi ảnh |
| N10 | thiếu `mask_sha256` / `normalize_version` | từ chối |
| N11 | sửa 1 byte mask | `output_sha256` dựng lại lệch |
| N12 | ghi vào `data/raw` | từ chối |
| N13 | toạ độ box đổi | test đỏ |
| N14 | bootstrap thành nhãn | từ chối |
| N15 | dẫn xuất gold vào train | R20 (FID-006 L3) |
| N16 | đối chứng: ảnh thường | PASS, T3b khớp |
| N17 | dựng lại cùng ảnh 2 lần (2 tiến trình) | cùng `output_sha256` |
| N18 | khai `parent_image_id` là một ảnh sạch khác | dựng lại lệch `output_sha256` → FID-006 INCONCLUSIVE R20 |
| N19 | khai 2 parent | từ chối |
| N20 | gốc là gold / thuộc fold chấm | dẫn xuất mang đúng vai trò gốc, không khai lại được |
| N21 | mask có `source_sha256` của ảnh khác | từ chối |
| N22 | `transformation` không có trong danh mục | từ chối |
| N23 | 2 tiến trình ghi cùng manifest dẫn xuất | không tệp ghi dở / lệch nhau |
| N24 | sợi lỗi tách hoàn toàn khỏi thân cáp | không vào `BG`; `U` hoặc `M_ext` |
| N25 | điểm xanh kề sợi / vùng `U` sát biên | không tô; `U` |
| N26 | box giữ 95 % nhưng phần lỗi nhìn thấy bị tô | T2d phát hiện, không nghiệm thu |
| N27 | mask đúng cỡ nhưng `mask_source_image_id` ≠ parent | từ chối |
| N28 | đổi tham số ghi PNG / hợp đồng ghi tệp | `serialization_contract_sha256` khác → không là cùng phép biến đổi |
| N29 | cùng pixel, metadata ảnh ra khác | `output_sha256` khác, `output_image_content_id` giống; báo riêng |
| N30 | gold dẫn xuất qua 2–3 tầng | gốc vẫn gold; FID-006 chặn train |
| N31 | manifest con ghi `usage: development` cho dẫn xuất gold | FID-006 từ chối theo tổ tiên |
| N32 | sửa fold / `drop` của bản ghi dẫn xuất | FID-006 tính lại từ gốc, từ chối |
| N33 | ghi thẳng vào `data/derived` không qua điểm vào đăng ký | manifest chính thức không nhận |
| N34 | crash giữa ghi ảnh và ghi manifest | không có bản ghi PASS hợp lệ; lần sau là lượt mới |
| N35 | `transformation_id` có trong danh mục nhưng nội dung cấu hình bị sửa (hash lệch) | từ chối |
| N36 | dùng box gold để quyết vùng giữ | test đỏ: mask không được đọc nhãn |
| N37 | thiếu `status` / không tìm thấy mask | FAIL, không dùng ảnh gốc thay |

Kết quả ghi backlog ALN-036, EXP mới, RPT-007 R14.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
**Kết quả kiểm chéo đã đưa vào v1.2** (GPT kiểm chéo FID-003 v1.1 với FID-005 / FID-006, Andy Tin #511, #513, #515; chi tiết từng dòng: CONS-019 v0.3 §2.5; nguyên văn `ALN-CONS-019/gpt_fid003_v11_crosscheck.md`, sha `e9b1153e…`):
| # | GPT nói | Claude kiểm (đọc toàn văn v1.1) | Quyết | Sửa ở đâu |
|---|---|---|---|---|
| 1 | Thành phần lớn nhất = thân cáp → làm mất sợi đứt / tách xa | **Đúng, lỗ nặng nhất**: v1.1 chỉ nhận thành phần **sát** thân làm `M_ext`, thành phần xa không có chỗ → thực chất thành nền, trái mục tiêu Tin #451 | Nhận | §3.2 bước 1, 4 · N24 |
| 2 | Luật màu xanh có thể tô mất thông tin thật; vùng xanh sát sợi **hoặc sát box nhãn** → `U` / REVIEW | Phần sợi đúng. **Phần box nhãn sai**: dùng box gold để quyết vùng giữ = ảnh có lỗi xử lý khác ảnh không lỗi → rò nhãn, trái QĐ 32 | Nhận một phần | §3.2 bước 6 · §3.3 · N25, N36 |
| 3 | T2a–c không bắt box giữ 95 % mà phần lỗi bị tô | Đúng: T2c chỉ xem < 50 % + mẫu 50–90 % | Nhận | T2d · N26 |
| 4 | Loại REVIEW / FAIL có thể bỏ đúng ca khó | Đúng, v1.1 chưa có | Nhận | §3.4 báo cáo loại trừ · T9 |
| 5 | Mask là đầu vào nhưng không có trong dòng dõi | Đúng | Nhận | §3.5 `mask_source_image_id` · §3.5b · N27 |
| 6 | "Cùng từng byte" cần hợp đồng ghi tệp; chỉ hứa trong môi trường khoá | Đúng, khớp tệp khoá FID-005 v1.3 | Nhận | §3.5b · T7 · N28, N29 |
| 7 | `transformation` chỉ là tên ghép, cần danh mục bất biến | Đúng | Nhận | §3.5b `configs/transformations.yaml` · N35 |
| 8 | Vai trò dẫn xuất do FID-006 tính lại, không tin trường ghi sẵn | Đúng, khớp FID-006 H3 / F7 | Nhận | §3.5b · N31, N32 |
| 9 | Tạo mask gold LineVue chưa gắn chiến dịch chấm; lẫn với đường LineVue train | **Đúng**: v1.1 vừa nói LineVue làm sau, vừa cho tạo mask gold | Nhận | §3.2 "hai đường tách riêng" |
| 10 | Đặt tên hash mới (`source_file_sha256`…) | Ý đúng; tên đã khoá ở FID-005 v1.3 | Nhận ý, giữ tên FID-005 | §3.5 bảng tên hash · `output_image_content_id` |
| 11 | Liên kết nhãn qua dẫn xuất; `box_transform` kiểm bằng dữ liệu | Đúng | Nhận | §3.5 `annotation_ref` |
| 12 | Thiếu `status` / mask → từ chối, không dùng ảnh gốc | Đúng | Nhận | §3.4 · N37 |
| 13 | Ghi thẳng `data/derived` không qua điểm vào | Đúng | Nhận | N33 · FID-006 W15 |
| 14 | PASS ≠ quyền dùng; dẫn xuất gold luôn chặn train | Đúng | Nhận | §3.4 · FID-006 bước 3 |
| 15 | 2 ảnh gốc trùng pixel → dựng lại khớp không chứng minh đúng parent | **Đúng** | Nhận | §3.5b: ID + `source_sha256`; R21 chặn trùng giữa video |
| 16 | EXP §3.6: ghép cặp theo cụm, RAW không trộn | Đúng | Nhận | §3.6 |
| 17 | Gold dẫn xuất nhiều tầng; crash giữa ghi ảnh / manifest | Đúng | Nhận | N30, N34 |
| 18 | Làm ngay / chưa train / không tuyên bố | Đúng | Nhận | sau bảng §4 |

**Lỗi của Claude ở v1.1 (GPT bắt, đã sửa):** (a) §3.2 bỏ trống chỗ cho thành phần không xanh **không sát** thân cáp → thực chất tô thành nền, có thể mất sợi đứt (dòng 1) · (b) §3.2 vừa ghi "LineVue làm sau" vừa cho tạo mask gold LineVue không gắn chiến dịch (dòng 9) · (c) T2 không có kiểm cho box giữ ≥ 90 % mà phần lỗi bị tô (dòng 3) · (d) `transformation` chỉ là tên ghép, FID-006 không dựng lại được theo nội dung (dòng 7).

1. **Mục tiêu "không làm mất lỗi", vùng không chắc mặc định giữ?** **Khuyến nghị: duyệt.**
2. **Hydro bắt buộc trước train chính thức, LineVue làm sau, ảnh chưa qua không vào train chung?** **Khuyến nghị: duyệt.**
3. **Bỏ cổng 99,5 / 98 %, thay bằng T2a–c có xem tận mắt?** **Khuyến nghị: duyệt.**
4. **Tô toàn nền vẫn là ứng viên, quyết bằng EXP §3.6 3 nhánh, δ −0,03?** **Khuyến nghị: duyệt.** Thay phần tô đáy của QĐ 32.
5. **Tô đáy §3.7 chỉ để chạy thử, không train?** **Khuyến nghị: duyệt.**
6. **Mask hỏng loại khỏi train, không dùng ảnh gốc thay?** **Khuyến nghị: duyệt.**
7. **Tách S1–S5, thu gọn khung sang FID riêng?** **Khuyến nghị: duyệt**; sửa pipeline_map, backlog ALN-036.
8. ~~(v1.1, thay bởi câu 9)~~ **(v1.1) Bổ sung §3.5b dòng dõi kiểm chứng được** — 1 parent · dựng lại tất định từng byte · mask gắn đúng ảnh · vai trò kế thừa từ gốc · ghi manifest nguyên tử · `transformation` — + T7 chạy 2 tiến trình + canary N17–N23? **Khuyến nghị: duyệt**; không đổi 7 câu đã duyệt, chỉ thêm điều kiện để FID-006 xác minh được dòng dõi.

9. **(v1.2) Duyệt bản sửa theo GPT kiểm chéo** — thành phần lớn nhất chỉ là ứng viên, phần còn lại không xác nhận nền → `U` giữ · luật màu chỉ tạo ứng viên `BG` · **không dùng box gold để tạo mask** (Claude thêm: tránh xử lý khác nhau theo nhãn) · T2d xem mọi box giao `BG` · báo cáo loại trừ + T9 · mask là artefact, `mask_source_image_id = parent` · hợp đồng ghi tệp + danh mục phép biến đổi bất biến · tên hash theo FID-005 · `annotation_ref` · FID-006 tính lại vai trò · tách đường gold chấm (chiến dịch) khỏi đường LineVue train · EXP §3.6 ghép cặp, RAW không trộn · N24–N37? **Khuyến nghị: duyệt** (thay câu 8; không đổi 7 câu QĐ 41).

**Kết quả (QĐ 48, Andy Tin #523 "duyệt FID-003 v1.2"):** câu 9 duyệt → v1.2 APPROVED. [Nguồn](../records/source/20261030_andy_aln_qd48_qd49_duyet_fid003_fid006.md)

**Kết quả (QĐ 41, Andy Tin #469 "duyệt FID-003"):** 7 / 7 câu duyệt theo khuyến nghị. Câu 4 thay phần tô đáy của QĐ 32 (tô đáy còn là dự phòng §3.7). Câu 7: S1–S5 + thu gọn khung sang FID riêng, chưa có mã. [Nguồn](../records/source/20261030_andy_aln_qd41_duyet_fid003.md)

Rủi ro còn lại: model học đường viền mask (đo ở EXP) · nền phẳng kém bền trên ảnh thật (EXP) · ánh xanh hắt lên cáp chưa đo, FID không xoá · mask LineVue chưa kiểm cho `broken strand` · EXP §3.6 phải chờ code train · số xem tay T2c chưa biết tới khi đo.

Bài học áp dụng: `ALN-REF-008 BH-D1` · CA-008, CA-010, CA-011 · FID-013 thiếu dòng dõi là dừng.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Bản đầu (Andy Tin #427 "viết ngay") |
| v0.2 | 2026-10-30 | Viết lại theo Copilot, Grok, GPT (CONS-017 v0.3, Andy Tin #457): mục tiêu không mất lỗi · 4 vùng · bootstrap · đo giữ lỗi · chính sách đầu vào · 16 canary · bỏ S1–S5 |
| v1.0 | 2026-10-30 | APPROVED — QĐ 41 (Andy Tin #469 "duyệt FID-003"), 7 câu §6 theo khuyến nghị. Nội dung không đổi so với v0.2 |
| v1.1 | 2026-10-30 | DRAFT — bổ sung phía tạo dẫn xuất theo tư vấn FID-006 (CONS-019 v0.2; Andy Tin #491, chọn "FID-003 + FID-006"): §3.5 thêm `transformation` · §3.5b (1 parent, dựng lại tất định, mask gắn đúng ảnh, vai trò kế thừa, manifest nguyên tử, `status`) · T7 2 tiến trình · N17–N23 · câu 8 §6. Phần đã duyệt ở v1.0 giữ nguyên; v1.0 vẫn hiệu lực tới khi v1.1 được duyệt |
| v1.2 | 2026-10-30 | DRAFT — theo GPT kiểm chéo FID-003 v1.1 với FID-005 / FID-006 (CONS-019 v0.3 §2.5, Andy Tin #511 "FID 03 và 06 double check lần nữa"): 9 P0 + P1 nhận (trừ "box gold → `U`": không nhận, dùng nhãn để tạo mask là rò) · §3.2 thành phần lớn nhất = ứng viên, còn lại → `U`, không dùng box gold · luật màu = ứng viên `BG` · 2 đường gold chấm / LineVue train · báo cáo loại trừ · schema 20 trường + tên hash theo FID-005 v1.3 + `annotation_ref` · §3.5b mask artefact, hợp đồng ghi tệp, danh mục phép biến đổi, FID-006 tính lại vai trò, parent trùng pixel · EXP §3.6 ghép cặp + RAW không trộn · T2d, T7, T9 · N24–N37 · câu 9 thay câu 8. **APPROVED — QĐ 48** (Andy Tin #523 "duyệt FID-003 v1.2") |
| v1.2 · ghi chú | 2026-10-31 | Sửa chữ theo QĐ 55 (Andy "ok hết"), không đổi nội dung đã duyệt: §2 + §3.2 phần LineVue ghi QĐ 53 (làm ngay, trước thu gọn khung) thay "đợt sau"; đường (a) tiền xử lý LineVue cho train vẫn làm sau · dòng "Bước pipeline: 3" |
