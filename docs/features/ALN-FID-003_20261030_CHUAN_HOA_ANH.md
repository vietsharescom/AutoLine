# ALN-FID-003 — Chuẩn hoá ảnh: tách vùng cáp + loại artifact nền, không làm mất lỗi
ID: ALN-FID-003 | Version: v0.2 | Status: DRAFT | Date: 2026-10-30
Truy vết: SRS-DATA-006, SRS-DATA-007, SRS-DATA-013, SRS-CS-011
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/normalize.py` (mới) · `tests/test_normalize.py`
Dự án: AutoLine (project_id: autoline)
Căn cứ: QĐ 32, 33, 36 · [ALN-CONS-017 v0.3](../records/consultations/ALN-CONS-017_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID003.md) · EXP-013 · FID-005, FID-006 (DRAFT)

## 1. Mục tiêu (1–2 câu)
**Loại thông tin nền không liên quan mà không xoá thông tin thị giác cần thiết để nhận diện lỗi** ([Andy Tin #451](../records/source/20261030_andy_aln_muc_tieu_che_nen_khong_mat_loi.md)). Không phải xoá sạch mọi thứ ngoài thân cáp: phân vân giữa còn sót ít nền và mất đầu sợi chìa thì **giữ sợi chìa**.

## 2. Phạm vi — làm / không làm
**Làm (FID này quản lý):**
- **Hydro, bắt buộc trước train chính thức:** mask + bỏ thước, dải xanh + cổng chất lượng mask + dòng dõi.
- EXP chọn cách xử lý nền.
- **LineVue, đợt sau:** cùng hợp đồng, mask SAM 3. Ảnh chưa qua không vào train chung (R15, SRS-DATA-013).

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
1. Mặt nạ không xanh trên phần ảnh trên dải; khép dọc để lấp rãnh sợi; thành phần lớn nhất = `M_core`. Theo thân thật, không khớp đường thẳng (EXP-013 N1 fail ở cáp phình).
2. `M_ext`: thành phần không xanh mảnh, sát `M_core`, không chạm vùng thước.
3. Thành phần chạm mép dải, xa thân cáp: thước → `BG`. Thước chạm cáp → `U`, trạng thái REVIEW.
4. `U`: dải sát mép mask, chưa chắc.

**LineVue (đợt sau):** Qwen box "the cable" → SAM 3 → mask, chạy tuần tự, dọn VRAM giữa 2 model. Cờ chất lượng: `no_box` · `empty_mask` · `mask_lt_1pct` · `mask_gt_40pct` · `sam3_iou_lt_0.9` (theo script LVL-EXP-022, chép lại khi làm).

**Bootstrap có ghi:** Qwen nhìn ảnh gốc chỉ để tìm cáp là **ngoại lệ**: không phải bước VLM tìm lỗi, kết quả không thành nhãn giả, ghi model, revision, hash box. Video gold LineVue: tạo mask cho chấm, không dùng để chỉnh thuật toán.

### 3.3 Tô nền
- Chỉ tô `BG`. Giữ khung, giữ toạ độ box (`box_transform: identity`). Không đổi pixel trong `M_core`, `M_ext`, `U`.
- Viền xanh: điểm đạt luật màu EXP-013 trong dải sát mép → `BG`. Không áp luật màu vào trong thân cáp.
- Áp cho **mọi ảnh** của nguồn, không xử lý riêng ảnh có dấu.
- **Màu chưa chốt** (§3.6). Ứng viên: đen · xanh dương đậm · xám 128. Loại xanh lá.

### 3.4 Mask hỏng
Trạng thái mỗi ảnh: PASS · REVIEW · FAIL. **Ảnh REVIEW / FAIL không vào train, không vào VLM chính thức, đếm riêng.** Không dùng ảnh gốc thay thế, vì làm lọt thước và tạo khác biệt xử lý. Lưu `mask_area`, `mask_confidence` nếu có.

### 3.5 Chính sách đầu vào + dòng dõi
| Dùng cho | Đầu vào |
|---|---|
| Train chính thức | chỉ ảnh dẫn xuất PASS, cách xử lý thắng ở §3.6 |
| VLM chính thức, EXP-004 chấm | như trên |
| Zero-shot thử nghiệm Hydro | dự phòng §3.7, gắn nhãn tạm |
| Nhánh RAW của EXP §3.6 | đối chứng; model đó không dùng |

Lưu `data/derived/<nguon>_nen_v<n>/` ngoài git, lập bằng `write_manifest(kind="derived", parent=…)` (FID-006). Mỗi ảnh:
`image_id` · `parent_image_id` · `source_sha256` · `mask_id` · `mask_sha256` · `mask_method` · `mask_model_revision` · `mask_prompt_hash` · `normalize_version` · `background_color` · `processor_config_hash` · `output_sha256` · `box_transform` · `status`. **Lưu cả mask**, không chỉ hash. Nhãn không sao chép. Dẫn xuất của gold vẫn là gold (R20).

### 3.6 EXP so cách xử lý nền (mã khi lập, README riêng)
- **Câu hỏi:** che nền có giúp, hay làm model kém hơn?
- **Nhánh:** RAW · tô đáy · Masked × 3 màu, cùng detector, cấu hình, phép chia khoá.
- **Dữ liệu:** Hydro. Chọn trên fold chọn, giữ / bỏ trên fold chấm. **Không dùng gold LineVue.** LineVue chưa có nhãn dev hợp lệ (QĐ 10) nên kết quả ghi "chỉ Hydro, chưa xác nhận trên LineVue".
- **Chỉ số:** FID-000: Recall (nhóm, lớp) · Coverage · Precision, theo lớp, riêng `broken strand`. Thêm: FP gần biên mask, dự đoán ngoài mask để phát hiện **model học đường viền**.
- **"Không kém"** = cận dưới KTC 95 % của hiệu ≥ −0,03 so với RAW (cùng mức SRS-S1-004, §3.10 FID-000). Chung và `broken strand`; `broken strand` < 30 nhóm thì chỉ báo.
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
| T3a | nền | không còn nền xanh ngoài vùng giữ theo luật màu EXP-013 | toàn bộ Hydro |
| T3b | cáp nguyên vẹn | điểm ảnh trong vùng giữ **khớp 100 %** ảnh gốc | toàn bộ |
| T4 | không đụng gốc | `data_table --deep` 0 biến động trước + sau; không ghi vào `data/raw` | toàn bộ |
| T5 | chọn cách xử lý | theo §3.6 | EXP |
| T6 | chất lượng mask | audit phân tầng 60 ảnh: cáp phình · sợi chìa · lỗi sát biên · thước gần cáp · lóa · ảnh thường. Báo thiếu, thừa, sai biên. Không đại diện toàn bộ | mẫu |
| T7 | dòng dõi | mọi ảnh dẫn xuất đủ trường §3.5; dựng lại từ gốc + mask ra đúng `output_sha256` | toàn bộ |
| T8 | không lọt | 0 ảnh REVIEW / FAIL trong manifest train | manifest |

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

Kết quả ghi backlog ALN-036, EXP mới, RPT-007 R14.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Mục tiêu "không làm mất lỗi", vùng không chắc mặc định giữ?** **Khuyến nghị: duyệt.**
2. **Hydro bắt buộc trước train chính thức, LineVue làm sau, ảnh chưa qua không vào train chung?** **Khuyến nghị: duyệt.**
3. **Bỏ cổng 99,5 / 98 %, thay bằng T2a–c có xem tận mắt?** **Khuyến nghị: duyệt.**
4. **Tô toàn nền vẫn là ứng viên, quyết bằng EXP §3.6 3 nhánh, δ −0,03?** **Khuyến nghị: duyệt.** Thay phần tô đáy của QĐ 32.
5. **Tô đáy §3.7 chỉ để chạy thử, không train?** **Khuyến nghị: duyệt.**
6. **Mask hỏng loại khỏi train, không dùng ảnh gốc thay?** **Khuyến nghị: duyệt.**
7. **Tách S1–S5, thu gọn khung sang FID riêng?** **Khuyến nghị: duyệt**; sửa pipeline_map, backlog ALN-036.

Rủi ro còn lại: model học đường viền mask (đo ở EXP) · nền phẳng kém bền trên ảnh thật (EXP) · ánh xanh hắt lên cáp chưa đo, FID không xoá · mask LineVue chưa kiểm cho `broken strand` · EXP §3.6 phải chờ code train · số xem tay T2c chưa biết tới khi đo.

Bài học áp dụng: `ALN-REF-008 BH-D1` · CA-008, CA-010, CA-011 · FID-013 thiếu dòng dõi là dừng.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Bản đầu (Andy Tin #427 "viết ngay") |
| v0.2 | 2026-10-30 | Viết lại theo Copilot, Grok, GPT (CONS-017 v0.3, Andy Tin #457): mục tiêu không mất lỗi · 4 vùng · bootstrap · đo giữ lỗi · chính sách đầu vào · 16 canary · bỏ S1–S5 |
