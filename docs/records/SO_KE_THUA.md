# SO_KE_THUA — sổ kế thừa từ LineVue_Label (LVL): code / công cụ đã chép + kết quả được dùng lại
Quy tắc: docs/iso/AIMS_MANUAL.md §13.4 (QĐ 170 câu 1). LVL chỉ đọc, đóng băng 2026-10-28 (tag `lvl-v1.5-final` = `3c4bd57`; HEAD lúc chép `624e6c7`). Hồ sơ LVL chỉ **trỏ link** `LVL-…@lvl-v1.5-final`, không chép.
**Phạm vi đóng băng LVL (đính chính 2026-10-29, LVL #2264):** bất biến = **dữ liệu + checkpoint** trong manifest đóng băng (11.940 tệp: `data/raw/LineVue data` · `data/clean` · `projects/linevue` · 2 checkpoint baseline R0-full / R1-tile; sha256 tổng `b83a6d90…`, LVL-RPT-041) + **code ở tag** `lvl-v1.5-final` (`3c4bd57`). **Tài liệu LVL vẫn đổi sau đóng băng** — phiên Claude LVL ghi hồ sơ bàn giao theo QĐ 172 / 173 (commit `e255d77` + nguồn mới 29/10 chưa commit); không làm việc mới cho LVL. Khi trích hồ sơ LVL: ghi commit / sha256 của bản đã đọc, không chỉ "LVL đóng băng".
**Mốc test LVL lúc bàn giao (V0 2026-10-29, `python -m pytest tests -q` ở `D:\LineVue_Label`):** **625 passed + 2 skipped** — 2 skip vì không còn dữ liệu Hydro tại chỗ sau dọn ổ 28/10 (`tests/test_lvl_gold.py:178` G-579 · `tests/test_lvl_split.py:308` LVL-DS-001). Hồ sơ LVL cũ ghi "626 test" — không dùng con số gộp này; ghi rõ passed / skipped + lý do skip. Test LVL xanh **không** chứng minh AutoLine tương đương — phải chạy test + chạy thật ở AutoLine (A3 / A6).
**Danh sách kiểm 5 mục** (mỗi tệp code chép): (1) import đủ · (2) grep `linevue` / `projects/linevue` / `LineVue_v1` / `mold` / `parents[2]` / `lvl` = 0 (trừ dòng ghi nguồn) · (3) mặc định đúng AutoLine · (4) test xanh · (5) dòng ở đây (+ COPY_MANIFEST nếu là nguồn đầu vào).

**Ghi theo phiên:** phiên 16 (2026-11-03) — **1 tệp chép có chọn lọc từ LVL**: `src/autoline/dai_cap.py` (dòng bảng A). Phiên 9 (2026-11-01) — **0 tệp chép từ LVL** (V0: `normalize.py`, `so_nhin.py`, `so_cai_thieu`, `build_so_cai_md` viết mới; số LVL-DEC-001 chỉ **trích dẫn** ở REF-014 / EXP-016, ghi V2, chưa dùng làm kết quả).

## A. Code / công cụ đã chép
| Tệp AutoLine | Nguồn LVL (commit cuối chạm tệp) | sha256 nguồn | Sửa khi chép | 5 mục | Ngày · đợt |
|---|---|---|---|---|---|
| `scripts/progress.py` | `D:\LineVue_Label\scripts\progress.py` @ `f60aaee` | `25314ac037de659e3c942e6a23f1de3428306f0fa4bab0f532752dfe7de0543e` | `LVL-` → `ALN-` (glob EXP / FID), RPT-018 → ALN-RPT-001, tiêu đề HTML, bỏ câu riêng Hydro / LineVue; logic giữ nguyên | (1) ✅ (2) ✅ còn 2 chữ "LVL" ở docstring ghi nguồn (3) ✅ (4) ✅ `test_progress` (5) ✅ | 2026-10-28 · A1 |
| `tests/test_progress.py` | `D:\LineVue_Label\tests\test_progress.py` @ `f60aaee` | `707b21331b75a6d60f775508511db0afd89a912aa2c5b675b55279a156eb42c6` | `LVL-EXP-099` → `ALN-EXP-099`, RPT-018 → RPT-001 | ✅ | 2026-10-28 · A1 |
| `src/autoline/geometry.py` | `D:\LineVue_Label\src\lvl\geometry.py` (bản làm việc; tag `lvl-v1.5-final` chưa đối chiếu — hook chặn git ở LVL, FID-005 §6 câu 10) | `6d2b3bc7eec6d746683ab21d0d6164dcf27cfad2f4c233c4295fdf4ba4932f5f` | chép nguyên mọi hàm (RLE, AABB, OBB, `box_checks`, `point_checks`, `reference_point`, `prompt_type`, `normalize_box` / `_point`); `GEOMETRY_VERSION` → `autoline.geometry 1.0`; docstring quy ước toạ độ FID-005 §3.1; bỏ trích FID LVL. **Tương thích: giữ nghĩa** | T1 ✅ · test hợp đồng mới `test_geometry.py` (G1, G2, 14 test) · T3 phá thử 2 / 2 đỏ | 2026-10-30 · 3a-1 |
| `src/autoline/masks.py` | `D:\LineVue_Label\src\lvl\masks.py` (như trên) | `601d50b9741f99c5bcb622d1e40c1d77a480f95818124797bc0c744145b55edb` | chép `decode`, `crop_union`, `skeleton`, OBB, `angle_diff`, `obb_iou`; `canonical_rle` / `bbox_from_mask` gọi `geometry` (một nơi); **đổi nghĩa:** `mask_iou`, `dice`, `cldice` rỗng–rỗng → `UNDEFINED` (LVL: 0), rỗng–có → 0 | T1 ✅ · `test_masks.py` (M1–M4, 11 test) · T3 phá thử 3 / 3 đỏ | 2026-10-30 · 3a-1 |
| `src/autoline/score.py` | `D:\LineVue_Label\src\lvl\score.py` (như trên) | `16eb3afdd8e6b9a7c0c715316236d446f4624eea9a3b8fca45d17515b93f081e` | **viết mới theo FID-000 v0.6**; chỉ giữ công thức `iou` và ý trọng số N + IoU của `match`. **Bỏ:** IoU 0,3 mặc định · quét ngưỡng · NMS không theo lớp trước ghép · dự đoán điểm = TP (`_hit`) · `evaluate`, `crossfit_f1`, `auroc`. **Không tương thích số cũ LVL** | T1 ✅ · `test_score.py` · T3 phá thử bước 2–5 đỏ đúng nguyên nhân | 2026-10-30 · 3a-1 |
| `src/autoline/data.py` | `D:\LineVue_Label\src\lvl\data.py` (như trên) | `a896c80496d8fec5d7856aaf90f1fc7532f4a274bf8a608029e98b0b6cfb6c64` | chép `_clip_polygon`, `rotated_aabb`, `Dataset.subset`; **viết mới** schema `Frame` / `Gt` (4 định danh), `load_hydro` nối toàn phần tệp chia, băm lại ảnh. **Bỏ** khoá `C01:…` (lệch tệp chia, giao 0 / 193), `read_ids`, nhánh `gt="old"` → `raw_bbox`. **Không tương thích** `Frame` / `Gt` LVL | T1 ✅ · `test_data.py` (D1–D15), `test_data_hydro.py` (T5a–g) · T3 phá thử 23 / 23 đỏ | 2026-10-30 · 3a-1 |
| `src/autoline/manifest.py` | `D:\LineVue_Label\src\lvl\manifest.py` (như trên) | `1116ed6edc7ae5c71937a693c8ebf1f37022e2840e9f2c53e9bd99398a077d56` | chép `parse_name`, `dhash` (nhận ảnh đã mở), `near_duplicates`, `summary`, `build`; `assign_groups` → `assign_linevue_clusters` (`group_id` → `linevue_cluster_id`, giao thức LineVue). **Bỏ:** `splitter_images`, `train_roles`, `ad_fit_images`, `good_pool_of` (FID-002), `physical_units` (không gộp theo trùng nội dung), `group_unknown`. **Viết mới:** đọc một lần, kiểm `usage` + `role`, đối chiếu sổ gold, `image_content_id`, ghi nguyên tử, `load`, `compare_disk`. Tên không nhận dạng: cụm `None` (LVL: một nhóm riêng). **Không tương thích** manifest LVL | T1 ✅ · `test_manifest.py` (MF1–MF14) · T3 phá thử đỏ · V0 LineVue thật: 2.241 ảnh, 0 lệch so inventory ALN-047 | 2026-10-31 · 3a-2 |
| `src/autoline/provenance.py` | `D:\LineVue_Label\src\lvl\provenance.py` (như trên) | `e8aa3c82477a8fb0fc51c3be0106b5a3020bb9e8d03520ab511d41cdfe6ecd99` | chép `REQUIRED`, `validate` (sửa: `kind` không băm được làm `TypeError`), `build`, `load`, `git_sha`, `sha256_file`; `ontology_version` → `taxonomy_version` + `annotation_policy_version`; bỏ `ontology16_status`; thêm `licence` có cấu trúc; **viết mới** tầng `LINEAGE_VERIFIED`, `read_verified`, `check_licence`, `artifact_provenance`; `write` đổi tên tạm theo tiến trình. **Không tương thích:** artefact LVL cũ bị từ chối, là chủ ý | T1 ✅ · `test_provenance.py` (P1–P12) · T3 phá thử đỏ | 2026-10-31 · 3a-2 |
| `src/autoline/prep.py` | `D:\LineVue_Label\src\lvl\prep.py` (như trên) | `8a12c7f6d0d010678769e8a78def3b5ce56d4fb3267262fc2199588829e8631a` | chép `prep_hash`, `smart_resize`, `strip_from_mask_bbox`, `plan_tiles`, `design_size`, `tile_to_image`, `image_to_tile` nguyên hàm; **đổi nghĩa:** `check_k5` trả cạnh dài / ngắn thay số lệch, `plan` thêm `purpose`, `gate_eligible`; **viết mới** `mask_from_manifest`, `count_plans`. Giữ công thức, đổi giao diện | T1 ✅ · `test_prep.py` (PR1–PR6) · T3 phá thử đỏ | 2026-10-31 · 3a-2 |
| `src/autoline/dai_cap.py` | `D:\LineVue_Label\scripts\linevue_cable_mask.py` · `src\lvl\vlm_run.py` · `src\lvl\sam3_run.py` (bản làm việc, đọc 2026-11-03) | `470aea4e2fd02460618aefbb29b2374e9a8c919e44c01521c37ebef4736078a3` · `909dd9ebcb2a392ed78d8930b56b7786265b0706a8af2b9d861a328edf476c22` · `b737964fb23e64517d7c91a0b6401f62a9e04a88665641e86321fe8c6b611349` | chép **có chọn lọc** cho ALN-EXP-019 (D4-b): PROMPT Qwen "the cable" nguyên văn · nới 12 px · lề 16 px · 3 cờ · `parse` rel1000 (chỉ box) · `box_cap` (box cao nhất) · SAM 3 tracker nhánh box + luật iou_scores cao nhất + POSTPROCESS. **Sửa:** nạp model từ `models/qwen3vl_2b`, `models/sam3` (không tải mạng); bỏ point / combo / RoleGuard / ghi crop · bgfill. **Thêm:** `crop_edge_risk` (README §3.2; phần box ngoài ảnh không tính) | (1) ✅ (2) ✅ chỉ docstring ghi nguồn (3) ✅ (4) ✅ `test_dai_cap.py` 7 test (5) ✅ | 2026-11-03 · E1 |
| `configs/pipeline_map.yaml` | cấu trúc của `D:\LineVue_Label\configs\pipeline_map.yaml` | — (viết mới, chỉ giữ khoá `tang` / `buoc` / `ke_hoach`) | nội dung mới: 10 bước slide James + kế hoạch A1–A7, N1 / N2 | ✅ | 2026-10-28 · A1 |

**Model chép (không phải code):** `models/qwen3vl_2b`, `models/qwen3vl_4b` từ `D:\LineVue_Label\models\hf`, sha256 từng tệp khớp nguồn, manifest trong thư mục model, Apache-2.0 (QĐ 39, 2026-10-30). `models/dinov2_small` (config.json `1809f83e…` · model.safetensors `ae1e99fc…`, 84 MB) từ `D:\LineVue_Label\models\hf\models--facebook--dinov2-small\snapshots\ed25f3a3…`, sha256 khớp nguồn, `manifest.json` trong thư mục, Apache-2.0 (QĐ 124, 2026-11-04, ALN-EXP-032 bước 3).

Khung ISO (CLAUDE.md, AIMS_MANUAL, check_docs, hook_guard, session_digest, run_exp, start / note / end, 5 mẫu) **không chép từ LVL** mà tạo từ `D:\ISO\ISO_lean_template` (`sync_template.py new … --code ALN --name AutoLine`, 2026-10-28) rồi bổ sung — thay đổi ghi ở CHANGELOG.

## C. Hồ sơ LVL chép làm căn cứ (không phải code, không phải kết quả)
Chép nguyên byte 2026-10-29 theo `DANH_SACH_CHUYEN_SANG_AUTOLINE_20261029.md` (ALN-REF-003); LVL HEAD `624e6c7` + sửa chưa commit — sha256 từng tệp ghi trong thẻ REF, khớp nguồn (V0).
| Thẻ | Nội dung | Trạng thái gốc |
|---|---|---|
| [ALN-REF-001](references/ALN-REF-001_20261029_CHUAN_NHAN_HYDRO_LVL_REF_007.md) | LVL-REF-007 — định nghĩa 7 lớp + mức Hydro (căn cứ QĐ 166) | v0.3 |
| [ALN-REF-002](references/ALN-REF-002_20261029_PIPELINE_C_CO_DIEU_KIEN_LVL_CONS_051.md) | LVL-CONS-051 DANH_GIA_PHAN_2 + LVL-DAY-20261028 (§7–§8 thiết kế phân xử) — căn cứ QĐ 5 | Andy duyệt #2238 |
| [ALN-REF-003](references/ALN-REF-003_20261029_KE_HOACH_BAN_GIAO_GOP_Y_LVL_RPT_040_041.md) | LVL-RPT-040 v0.8 · RPT-041 · 2 góp ý · danh sách chuyển | APPROVED / bàn giao |
| [ALN-REF-004](references/ALN-REF-004_20261029_DATASET_GROUND_TRUTH_LVL_RPT_036_037.md) | LVL-RPT-037 · RPT-036 · thẻ DS-001…007 · bằng chứng kiểm kê | **DRAFT** (RPT-036 / 037) |
| [ALN-REF-005](references/ALN-REF-005_20261029_THU_GON_KHUNG_VIDEO_LVL_EXP_063.md) | README LVL-EXP-063 | **DRAFT**, chưa chạy |
| [ALN-REF-006](references/ALN-REF-006_20261029_BANG_LICENCE_PIPELINE_LVL_REF_006.md) | LVL-REF-006 bảng licence | **DRAFT** |
| [ALN-REF-008](references/ALN-REF-008_20261029_BAN_GIAO_VA_BAI_HOC_LVL.md) | BAN_GIAO_DAY_DU_AUTOLINE **v1.3** (+ docx) — kế hoạch A1 → A7 + F0, §11b gỡ ràng buộc (đính chính CA-075), §11c bài học mã BH-… | **DRAFT** (v1.3) — chép 2026-10-29 |
| [ALN-REF-009](references/ALN-REF-009_20261029_BANG_CHUNG_BAI_HOC_LVL_DEC_001.md) | README LVL-RPT-031 / 032, LVL-EXP-054 / 056 (bằng chứng §11b) + **LVL-DEC-001** bảng mẫu luật gán | RPT-031 APPROVED · EXP-054 / 056 APPROVED · DEC-001 — chép 2026-10-29 |
| `configs/loai_gold_lvl_v1_50_anh.json` (phiên 17, 2026-11-03, ALN-135) | **Chỉ tên + sha256 50 ảnh** Gold LineVue v1 LVL, trích khoá `images` của `D:\LineVue_Label\projects\linevue\gold\crushed\v1\gold_manifest.json` (sha `01c3db61…`) — **không nhãn** (QĐ 92); dùng duy nhất để **loại** 50 ảnh này khỏi E2 / E3 (QĐ 91 D10) | Gold LVL v1 (nhãn v1.5 KHOÁ) |
**Chưa lấy (chờ):** ~~`runs/OVERHEAT_CERT/`~~ → **đã nhập 2026-10-29 = ALN-DS-006** (chỉ phần H dùng — QĐ 10) · `source/20260916_james_scope/` → Andy quyết (OPN-08). **Chỉ trỏ link, không chép:** LVL-RPT-038 / 039, CONS-050 / 052 / 053, RPT-035, nguyên văn CONS-051, REF-004 / 005, EXP / RPT / FID v1.5 (DANH_SACH §4).

## A3. Kế hoạch chép code (theo [ALN-RPT-002](reports/ALN-RPT-002_20261029_TU_KIEM_SAN_SANG_AUTOLINE/README.md) Phụ lục LVL **PL-A** — phiên Claude LVL, V0 phân tích import `ast` @`b6a3b8c`; đợt = đề xuất, Andy duyệt Y-04)
Nguồn đọc: `D:\LineVue_Label\src\lvl\` (48 module, chỉ đọc). Mỗi tệp khi chép: danh sách kiểm 5 mục (trên) + cột CT-004 + một dòng ở mục A. Chi tiết phụ thuộc / test / chuỗi cứng từng module: **PL-A** (không chép lại ở đây).
| Đợt | Giai đoạn | Module | Lưu ý bắt buộc khi chép (PL-A) |
|---|---|---|---|
| **3a** | A3 (song song F0) | `geometry` `masks` `score` `data` `manifest` `prep` `fuse` `provenance` `monitor` | `score`: IoU thành **tham số**, mặc định 0,5 theo E10 (ALN-REF-008 BH-M3) · `data`: khoá nhóm (cáp, mã vết) gộp 2 mặt (CT-005) · `provenance`: thêm trường `licence` (SRS-DATA-015) |
| **3b** | A3 (sau FID a) | `project` `store` `gold` `split` `split_audit` `score_mask` `decide` | `split`: khoá (cáp, mã vết) + vùng đệm theo FID (a) · 2 test LVL skip khi thiếu Hydro (`test_lvl_gold.py:178`, `test_lvl_split.py:308`) — nay Hydro đã nhập (ALN-DS-002) |
| **3c** | A5 | `anchors` `class_card` `cvat_client` `stage1` `vlm_run` `sam3_run` `sam3_mode` `qwen_verify` `region` `rfdetr_tiles` `gpt_region` `stage0` `region_score` (nếu cần) + phần lấy từ `stage0_e2e` | `cvat_client`: chỉ đọc `ALN_CVAT_*` — **không** dự phòng `LVL_CVAT_*` (QĐ 13, CVAT riêng) + viết test · `stage1`: `lvl_checklist` → `aln_checklist` · `vlm_run`: bỏ `parents[2]` · `sam3_run`: đường dẫn model `models/sam3` (ALN data_sources) · **`stage0_e2e` không chép nguyên** — chỉ `rank_by_score` + `score_at_k` **bỏ mặc định `exclude_class="mold"`** (dòng 313); `rfdetr_tiles` import `stage0_e2e` → tách hàm trước |
| **3d** | A6 | `stage2` `stage2_rfdetr` `stage2_rfdetr_tile` `stage2_models` (phần RF-DETR) `batch_select` `data_roles` `promotion` · `pipeline` **viết lại** theo FID (e)(f) | `promotion`: giữ / bỏ trên **test** + sổ lượt đọc · `batch_select`: test đơn vị đếm (BH-D6) |
| **không chép** | — | `linevue_models` `linevue_source` `hydro_gold` `hydro_sim` `bench` `figs` `stored` `label_audit` `audit` `anomaly_region` | gắn v1.5 / LVL / công cụ cũ — viết mới khi cần (FID) |
Test (PL-A H-02): giữ test module chép (`test_lvl_X.py` → `test_X.py`); viết lại test dùng v1.5 (`test_lvl_pipeline_linevue`, `test_lvl_linevue_*`, `test_lvl_round2`, `test_lvl_score033`, `test_lvl_label_audit`, `linevue_cable_mask_scope`); bỏ test module không chép; test có đọc `projects/linevue/…` không → **chưa kiểm**, grep khi chép.

## B. Kết quả LVL được dùng lại (chưa có)
Kết quả thí nghiệm LVL chỉ được dùng ở AutoLine khi ghi một dòng ở đây: mã `LVL-EXP-…@lvl-v1.5-final` · kết luận dùng · điều kiện (dữ liệu / nhãn / split có còn hợp lệ theo chuẩn Hydro không) · có phải đo lại ở AutoLine không.
| Mã LVL | Kết luận được dùng | Điều kiện / giới hạn | Đo lại ở AutoLine? |
|---|---|---|---|
| LVL-EXP-056@lvl-v1.5-final (checkpoint R1-tile / R0-full `last.ckpt`, manifest đóng băng) + LVL-RPT-034 | **Baseline A** — RF-DETR Small LineVue: R@10 **0,52** · P **0,59** trên VALID v1.5; ~4 nháp sai / ảnh | train + chấm trên **nhãn v1.5 chuẩn Andy (sai — QĐ 10)** → số chỉ tham chiếu; quyền dùng checkpoint: QĐ 8 · **2026-10-30: cả 5 nhánh đã train trên `new_inspection_09` (video gold dự kiến) — ALN-RPT-007 §3e R23, V0** | ~~**Có** — N3, trên bộ kiểm LineVue vẽ mới (SRS-S1-004)~~ → **QĐ 29: không còn là baseline**; baseline chính = zero-shot (ALN-050). Nếu chấm, chỉ trên `ni_14`, ghi "lịch sử, nhãn v1.5, nhiễm `ni_09`" |
| LVL-CONS-051 Phần 1 (tóm SRS §1) | Zero-shot Qwen F1 **0,07–0,09** → FAIL cổng "Good enough?" | thước v1.5 | **Có** — SRS-P1-006 (zero-shot vẫn chạy thật ở cold start) |
| LVL-EXP-052@lvl-v1.5-final | Gọi tên bằng ảnh mẫu: top-1 **0,427** ≈ RF-DETR → dừng đầu tư (LVL QĐ 157) | nhãn v1.5 | **Không** — SRS-S1-005 dùng danh sách tên cố định |
| LVL-RPT-034 | Xếp hạng nháp: 88 % ảnh có nháp, chỉ 31 % vết trong top-10 | nhãn v1.5 | **Có** — SRS-S1-006 (luật thắng ghi trước) |
| LVL-RPT-037 §2.3 luật 6 | Model train trên Hydro chạy LineVue → **125 / 137 box ngoài cáp** (lệch miền) | V0 trên ảnh LineVue | lý do cần bộ kiểm LineVue riêng (QĐ 10) + cổng LineVue (S1-003); đo lại khi có model nền |
| LVL-RPT-037 §7.1 | LineVue **75 %** cặp khung liền kề gần trùng (dhash ≤ 6 cả khung, V2 — có thể đếm dư do khung robot); Hydro 12–17 khung / vết | ảnh, không phụ thuộc nhãn | **Có** — N1 / SRS-DATA-005 (EXP thu gọn khung) |
| LVL-DAY-20261028 (bản thử chuẩn hoá 18 / 20 ảnh) | Sợi Hydro **36–38 px** · LineVue **72–78 px** | mẫu nhỏ | **Có** — khi dựng chuẩn hoá S1–S5 (SRS-DATA-006 / 007) |
| LVL-DEC-001 §3 | Bảng mẫu cách chuyên gia Hydro vẽ (box theo lớp × mức, đơn vị sợi) | V0 trên nhãn Hydro (40 khung / cáp, seed 0) | dùng làm **bảng mẫu** luật gán (QĐ 9, SRS-DATA-002); đo lại nếu đổi phiên bản dữ liệu Hydro |
| LVL-EXP-056@lvl lượt **chính thức** §4g (85 ảnh / 566 vết; ALN-REF-009) | RF-DETR **cả ảnh = ô dải cáp** (R@10 0,52 = 0,52 VALID; GT3 0,52 > 0,45); thêm nhãn 45 → 85 ảnh là đòn bẩy (cả ảnh 0,08 → 0,52) — **không** dùng §4a bản thử làm kết luận | nhãn v1.5 (QĐ 10 / 12); GT3 rò 9 / 13 video | **Có** — SRS-S1-008 (EXP cả ảnh vs ô trên bộ kiểm mới) |
| LVL-EXP-054@lvl (APPROVED, có §4–§5; ALN-REF-009) | prompt trung tính; GPT chia đoạn R 0,24 → 0,38 nhưng FP × 4 → INCONCLUSIVE; Qwen kiểm lần hai dừng nhánh | thước v1.5 (VALID / GT3) | **Có** — SRS-CS-004 prompt (luật), số phải đo lại |
| LVL-RPT-031 §4.1 / §4.2 (APPROVED; ALN-REF-009) | 7 luật đo lường giữ · 6 "không phải giới hạn thật" (khung cắt dải 0 / 254 vết ngoài · NMS · Qwen NF4 −0,03 · trần token) | V0 trên GT3 v1.3 | **Không** cho luật (→ AIMS E11) · số phải đo lại nếu dùng |
| LVL-EXP-037 / 038 / 053 / 054 (P1-004) · EXP-002 (P1-005) | GPT ~50 ảnh LineVue + gold dev50; Qwen 4B ~51 s / lượt, đỉnh 5.776 MB (CA-012) — **chưa có benchmark tốc độ / VRAM chuẩn** (EXP-061 DRAFT) | thước v1.5 | **Có** — SRS-P1-004 / 005 (M4) |
| LVL D9 chạy thử (LVL-RPT-034) | Pipeline LVL: ~4,5 giây / ảnh, VRAM ~1,3 GB (RF-DETR + SAM 3, 5 ảnh) | máy desktop LVL; không gồm Qwen | tham chiếu cho NFR tốc độ; Qwen đo riêng (SRS-P1-005) |

## D. Bài học sai sót LVL áp cho AutoLine (rà soát G, LVL #2281)
| CA LVL | Chuyện gì | Luật ở AutoLine |
|---|---|---|
| CA-035 | Báo "pipeline nối toàn bộ hệ thống — ĐẠT" khi pipeline **chưa từng gọi model thật** (đọc dự đoán đã lưu) | Không claim "chạy được / nối thông" nếu chưa có **V0 từ lệnh chạy thật** (log, số ảnh, model đã nạp); suy luận chạy ngoài pipeline phải ghi rõ "ngoài pipeline" |
| CA-067 | Đổi danh sách lớp **sau khi** đã cho vẽ → bắt vẽ lại; ước "30–45 phút" thực tế ~4 giờ | **Chốt ontology (QĐ 9 + ALN-REF-007) trước mọi task vẽ**; không ước ngày / giờ cho việc của Andy, nếu buộc ước thì nhân ×3 và ghi V3 |
| CA-074 | Dọn ổ trước khi nhập dữ liệu → DS-003 / 004 mất khỏi máy | **"Nhập trước, xoá sau"** (SRS R-P05, AIMS §13.2 D1); `D:\Auto_Label` cấm ghi / xoá |
| (QĐ 10) | Nhãn LineVue v1.5 theo chuẩn riêng (mold / shadow) làm sai mọi số đo | **Chỉ Hydro làm chuẩn**; không dùng nhãn v1.5 làm đáp án / train / điểm xuất phát |


- phiên 10 (2026-11-01): 0 tệp chép từ LVL (EXP-016, declare, g5, prompt viết mới tại AutoLine).
- phiên 11 (2026-11-01 → 02): 0 tệp chép từ LVL (n1.py, cvat_t11, t11_m1, taxonomy.py viết mới tại AutoLine; LVL chỉ đọc khoá OpenAI lúc chạy).

- **Phiên 17: 1 tệp chép từ LVL** (checkpoint dưới đây) + code ô / NMS / coco của ALN-EXP-021 `a.py` **viết lại theo** LVL-EXP-056 `exp056.py` + `lvl.stage2_rfdetr.coco_dataset` (không chép tệp).
- Phiên 17 (2026-11-03, Andy #820–#831 "phần này trước kia đã train … tập trung vào thử model"): **1 tệp chép từ LVL** — `models/rfdetr_hydro_lvl_exp010/box_s0/checkpoint_best_total.pth` (từ `D:\LineVue_Label\runs\LVL-EXP-010\full\box_s0\`, sha256 `1465e0c22717ffb9ff272dbfb98b47b5bb267811ee4c89e1d4dacd90848cdd06` khớp nguồn, 127 MB, ngoài git). RF-DETR Small **7 lớp Hydro** (`class_names` kiểm trực tiếp), khởi tạo COCO, train Hydro TRAIN v3 3.296 khung (LVL-EXP-010 v1.2 DONE: F1 có lớp 0,655 seed 0 @ IoU 0,3 gold LVL 289 khung). **Nhãn Hydro → không thuộc khoá QĐ 92.** Licence Hydro CC BY-NC-SA → chỉ thử nghiệm (X7). Dùng cho Gate 3 (ALN-139) — **không** chấm trên gold Hydro 5-fold AutoLine (phép chia LVL khác).
- Phiên 18 (2026-11-03, Andy #871–#873, QĐ 108 "thử từng phần ưu tiên"): **1 tệp chép từ Auto_Label (CAL)** — `models/rfdetr_hydro_cal_production/checkpoint_best_total.pth` (từ `D:\Auto_Label\models\production
fdetr-small-hydro\`, sha256 `df4ef674b27e2801f89c0d14dca30fac625ef7a2e33375d660f736baa4e8dccc` khớp nguồn, 127 MB, ngoài git). RF-DETR Small **1 lớp** Hydro (production CAL, khoá `48b1c0d`, CLM-308). Dùng: **khởi tạo** cho nhánh H-a1 (ALN-157, EXP-022) — chỉ khởi tạo, không dùng số CAL làm thước.
- Phiên 12 (2026-11-02): **1 tệp chép từ LVL** — `models/pretrain/rf-detr-small.pth` (từ `D:\LineVue_Label\projects\linevue\models\pretrain\`, sha256 d81979a9…, Apache-2.0; ngoài git) cho S1 / EXP-018.
- Phiên 13 (2026-11-02): 0 tệp chép từ LVL.
- Phiên 14 (2026-11-02): 0 tệp chép từ LVL (chỉ đọc LVL + Auto_Label để tổng hợp kết quả).
- Phiên 15 (2026-11-02): 0 tệp chép từ LVL (chỉ đọc README LVL / CAL để lấy cấu hình train cho bảng kết quả §I.5).
- Phiên 27 (2026-11-07): 0 tệp chép từ LVL.
- Phiên 26 (2026-11-07): 0 tệp chép từ LVL.
- Phiên 25 (2026-11-06): 0 tệp chép từ LVL (chỉ đọc log LVL-EXP-037 / 038 / 053 / 054 cho RPT-026 / 028).
- Phiên 24 (2026-11-06): 0 tệp chép từ LVL.
- Phiên 23 (2026-11-05 → 06): 0 tệp chép từ LVL.
- Phiên 22 (2026-11-04 → 05): 0 tệp chép từ LVL (chỉ ĐỌC `categories` của LVL-EXP-010 `_annotations.coco.json` để xác nhận thứ tự lớp Hydro 7 cho R7k — không chép).
- Phiên 21 (2026-11-04): 0 tệp chép từ LVL (dùng lại code / số AutoLine; Hydro ảnh mẫu REF-015 đã có).
- Phiên 20 (2026-11-03 → 04): 2 tệp model chép từ LVL (`models/dinov2_small` config + safetensors, QĐ 124) + 5 hình EN chép chỉ đọc từ LVL-RPT-030 vào ALN-RPT-019/figs (QĐ 128).
- Phiên 19 (2026-11-03 → 04): 0 tệp chép từ LVL (chỉ đọc cache DINOv2 / CLIP để kiểm có sẵn; chưa chép — chờ Andy duyệt EXP-029 / 032).
- Phiên 28 (2026-11-07 → 08): 0 tệp chép từ LVL.
- Phiên 29 (2026-11-08): 0 tệp chép từ LVL.
- Phiên 30 (2026-11-09): 0 tệp chép từ LVL.
- Phiên 31 (2026-11-09): 0 tệp chép từ LVL.
- Phiên 32 (2026-11-09): 0 tệp chép từ LVL.
- Phiên 33 (2026-11-10): 0 tệp chép từ LVL.
- Phiên 34 (2026-11-10): 0 tệp chép từ LVL.
- Phiên 35 (2026-11-10 → 11): 0 tệp chép từ LVL.
- Phiên 36 (2026-11-11): 0 tệp chép từ LVL.
- Phiên 37 (2026-11-12): 0 tệp chép từ LVL.
- Phiên 32 (2026-11-09): 0 tệp chép từ LVL.
- Phiên 38 (2026-11-12): 0 tệp chép từ LVL.
- phiên 39 (2026-11-12): 0 tệp chép từ LVL
- phiên 40 (2026-11-12): 0 tệp chép từ LVL
- phiên 41 (2026-11-12): 0 tệp chép từ LVL
- phiên 42 (2026-11-12 → 13): 0 tệp chép từ LVL
- phiên 43 (2026-11-13): 0 tệp chép từ LVL (EXP-100 đọc checkpoint Mask2Former `D:/Auto_Label/experiments/exp073/m2f7_s0..s2` tại chỗ, không chép — QĐ 267)
- phiên 44 (2026-11-13): 0 tệp chép từ LVL
- phiên 45 (2026-11-13): 0 tệp chép từ LVL
- phiên 46 (2026-11-13): 0 tệp chép từ LVL
- phiên 47 (14/11/2026): 0 tệp chép từ LVL.
- phiên 48 (14/11/2026): 0 tệp chép từ LVL.
- phiên 49 (15/11/2026): 0 tệp chép từ LVL.
- phiên 50 (15/11/2026): 0 tệp chép từ LVL.
- phiên 51 (15/11/2026): 0 tệp chép từ LVL.
- phiên 52 (15/11/2026): 0 tệp chép từ LVL (chỉ đọc log LVL-EXP-037 / 038 / 053 / 054 qua RPT-026 để truy nguồn tên GPT).
- phiên 53 (15–16/11/2026): 0 tệp chép từ LVL (tra RPT-026 / cam_dung.yaml để truy nguồn 219 box gốc, chỉ đọc).
- phiên 54 (16/11/2026): 0 tệp chép từ LVL.
- phiên 55 (16/11/2026): 0 tệp chép từ LVL.
- phiên 56 (16/11/2026): 0 tệp chép từ LVL.
- phiên 57 (17/11/2026): 0 tệp chép từ LVL.
- phiên 58 (17/11/2026): 0 tệp chép từ LVL.
- phiên 59 (17/11/2026): 0 tệp chép từ LVL.
- phiên 60 (17/11/2026): 0 tệp chép từ LVL.
- phiên 61 (17/11/2026): 0 tệp chép từ LVL.
- phiên 62 (17–18/11/2026): 0 tệp chép từ LVL.
- phiên 63 (2026-11-18): 0 tệp chép từ LVL.
- phiên 64 (2026-11-18): 0 tệp chép từ LVL.
- phiên 65 (2026-11-19): 0 tệp chép từ LVL.
- phiên 66 (2026-11-19 / 20): 0 tệp chép từ LVL (luật chỉ-đọc gọi `hook_guard.readonly_violation` có sẵn trong AutoLine, không chép mới).
- phiên 67 (2026-11-20): 0 tệp chép từ LVL.
- phiên 68 (2026-11-20): 0 tệp chép từ LVL.
- phiên 69 (2026-11-20 / 21): 0 tệp chép từ LVL.
- phiên 70 (2026-11-21): 0 tệp chép từ LVL.
- phiên 71 (2026-11-21): 0 tệp chép từ LVL.
