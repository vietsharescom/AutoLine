# ALN-FID-005 — Code nền đợt 3a: hình học, mask, dữ liệu, thước đo FID-000, manifest, provenance, run_exp không ghi đè
ID: ALN-FID-005 | Version: v1.3 | Status: APPROVED | Date: 2026-10-30
Truy vết: SRS-P1-003, SRS-CS-006, SRS-CS-010, SRS-CS-011, SRS-DATA-015 | Bước pipeline: 5 · J02 (code chấm dùng ở bước 8 · J05)
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/{geometry,masks,data,score,stats,manifest,provenance,prep}.py` · `scripts/run_exp.py` · `tests/`
Dự án: AutoLine (project_id: autoline)
Căn cứ: FID-000 v0.6 (QĐ 50: Q1–Q3 đã duyệt → mở khoá D5, S9, S12, T5e — xem §3.1 "Q1–Q3") · FID-001 (tệp chia khoá `projects/autoline/split/`) · FID-003 v1.0 · FID-013 · [ALN-CONS-018 v1.2](../records/consultations/ALN-CONS-018_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID005.md) · QĐ 42, 44, 45, 46

## 1. Mục tiêu (1–2 câu)
Có code nền để **mọi con số chấm đúng hợp đồng FID-000 và truy được** (đơn vị, mẫu số, dữ liệu, cấu hình), và **từ chối dữ liệu, artefact, lượt chạy không truy được nguồn**. Một thước đo sai mà test xanh nguy hiểm hơn chưa có thước: mỗi luật có canary, không có canary đỏ khi phá thì chưa tính là xong.

**FID-005 không cấp quyền chạy trên gold.** Nó cung cấp code cho EXP-004; kiểm trước khi chạy (gold khoá, checkpoint sạch, prompt / ngưỡng / tiền xử lý khoá trước khi xem kết quả, `leak_guard` đúng mục đích, lượt mới bất biến) thuộc README EXP-004.

## 2. Phạm vi — làm / không làm
**Làm, 2 đợt trong một FID (QĐ 44):**
- **Đợt 3a-1 — đo** (cổng A schema + cổng B đo): `geometry` · `masks` · `data` · `score` · `stats`. Đủ nền cho các phép đo **không phụ thuộc Q1–Q3**; phép đo phụ thuộc Q1–Q3 giữ `BLOCKED_PENDING_Q*` tới khi Andy duyệt và FID-000 được cập nhật.
- **Đợt 3a-2 — bảo vệ** (cổng C): `manifest` · `provenance` (2 tầng) · `prep` · `run_exp`.

**Làm ngay được / chờ / không được tuyên bố (CONS-018 v1.1, GPT kiểm chéo v1.0):**
| Làm ngay (khi Andy cho bắt đầu code) | Chờ Andy — code không tự quyết | Không được tuyên bố |
|---|---|---|
| `geometry`, `masks` · `data`: schema, khoá nhóm, nối tệp chia, hash, toàn phần · `score`: `match`, `MetricResult` theo FID-000 v0.5 · `stats` theo hợp đồng bootstrap · `manifest`, `provenance` (schema + hash thật), `run_exp` | Q1 box chuẩn gold · Q2 NMS trước ghép số chính · Q3 ngữ nghĩa `clean_status` / mẫu số · D5, S9, S12, T5e phần ngữ nghĩa | FID-005 IMPLEMENTED chỉ vì FID APPROVED · canary ENFORCED chỉ vì đã viết test · `LINEAGE_VERIFIED` = không thể rò gold · T5 PASS khi thiếu dữ liệu · số `PROVISIONAL` là kết luận cổng |

**Không làm:** đợt 3b (FID-006, gồm chặn dẫn xuất gold vào train) · 3c, 3d · sửa FID-000 · tạo mask (FID-003) · `monitor` (hoãn 3d) · `fuse` (hoãn 3c) · đường migrate artefact LVL cũ · `release_gate`, `compare` trả kết luận chính thức khi ngưỡng / δ còn TẠM.

**Đổi so với SO_KE_THUA §A3 (đọc code LVL `D:\LineVue_Label\src\lvl\`, bản làm việc; hook chặn lệnh git ở LVL nên chưa đối chiếu tag `lvl-v1.5-final` — làm ở T1):**
| Module | Sổ ghi | Thực tế code (V0) | Quyết định |
|---|---|---|---|
| `monitor` | 3a | safety + drift người–máy Stage 1 / 2 | hoãn 3d |
| `fuse` | 3a | gộp box bản đồ vào nguồn Qwen | hoãn 3c |
| `score` | 3a, "IoU thành tham số" | IoU 0,3 mặc định · quét ngưỡng confidence chọn F1 trên chính tập chấm · NMS không theo lớp trước ghép · điểm (w = h = 0) tính TP · bootstrap theo chuỗi đơn vị trên khung | **viết mới**; dùng lại `iou`, `match` (Hungarian, trọng số N + IoU, đúng FID-000 §3.4 mục 3) |
| `data` | 3a, "gộp 2 mặt" | khoá nhóm `C01:000_01` (đã gộp 2 mặt: 5 / 193 nhóm); `Frame.group` chỉ là cáp; không lượt, cụm, fold, `clean_status`, `muc` | chép `rotated_aabb`, `load_cableinspect`; **mở rộng schema** |
| `provenance` | 3a, "nguyên tệp" | `validate()` chỉ kiểm thiếu trường, **không đối chiếu hash với tệp thật** | chép `validate`; **viết mới tầng lineage** |
| `manifest` | 3a | `assign_groups` gom cụm theo khoảng cách khung 30 cho ảnh LineVue không có mã vết; `physical_units` gộp theo dHash | chép một phần; 30 khung = giao thức LineVue, không phải luật vật lý |

## 3. Cách làm (đầu vào → xử lý → đầu ra; lệnh / model / cấu hình)
Nguồn: `D:\LineVue_Label\src\lvl\`, chỉ đọc; không đường dẫn sang LVL lúc chạy. **Môi trường ghim chính xác** (v1.3, GPT P0-5; V0: `pyproject.toml` / `requirements.txt` hiện **chưa ghim** các gói này): tệp khoá `requirements.lock` với phiên bản đang cài — Python 3.11.9 · numpy 2.4.4 · scipy 1.17.1 · pillow 12.2.0 · pycocotools 2.0.11 (đọc qua `importlib.metadata`, không dựa `__version__`) + hash gói cài; phiên bản các gói này ghi vào `RUN_INFO.json` và `scoring_config_sha256`; đổi phiên bản = cấu hình chấm khác. **Mỗi cổng: test đỏ viết trước, expected tính tay từ fixture + FID-000, không sửa expected để test xanh (QĐ 42).**

### 3.1 Cổng A — schema (trước mọi code đo)
**Quy ước toạ độ (một bản duy nhất, trong docstring `geometry` + test):** box `xywh`, pixel ảnh gốc, số thực; toạ độ là biên pixel (0 … W); góc độ, chiều kim đồng hồ trong toạ độ ảnh (y xuống); box ngoài ảnh cắt theo ảnh; diện tích 0 là "không phải box".

**Schema `data`:**
| Đối tượng | Trường bắt buộc |
|---|---|
| `Frame` | `frame_id` (= `{domain}:{đường dẫn tương đối trong nguồn, không đuôi}`, vd `hydro:Cable_1/images/01/C01_A01_frame_000000`; **kiểm duy nhất toàn bộ Dataset khi nạp**, trùng → lỗi ngay, không đợi tới lúc nối tệp chia) · `filename` · `domain` · `path` · `width`, `height` · `cable` · `video` · `side` (A / B) · `pass` · `frame_no` · `clean_status` (**lưu nguyên giá trị tệp chia**, xem chờ Q3) · `fold` (kế thừa từ cụm) · `independence_cluster_id` · `file_sha256` (sha **byte tệp**) · `image_content_id` (sha **pixel chuẩn hoá**, định nghĩa dưới) |
| `Gt` | `gt_id` (= `{domain}:{tệp nhãn nguồn}:{id annotation}`, vd `hydro:cable_1:123`; **kiểm duy nhất toàn Dataset**) · `frame_id` · `label` · `box` · `box_method` (**lưu phương pháp đã dùng; giá trị chuẩn chờ Q1**) · `source_group_id` · `physical_unit_id` · `muc` · `rotation` |
| `Dataset` | khung · gold · nhóm · cụm · `gold_version` (gồm `box_method`, sha nhãn nguồn, sha tệp chia) · `taxonomy_version` · `annotation_policy_version` · khung bị loại + lý do · danh sách ảnh trùng nội dung |

**4 định danh, đọc từ dữ liệu / tệp chia, không tự suy** (CONS-018 v1.1, GPT P0-2):
| Định danh | Nghĩa | Nguồn |
|---|---|---|
| `source_group_id` | nhóm lỗi theo dữ liệu nguồn | (cáp, `anomaly_id`); `anomaly_id` chỉ duy nhất **trong một cáp** |
| `physical_unit_id` | đơn vị lỗi vật lý | Hydro: = `source_group_id`. Chỉ gộp khác đi khi có bằng chứng + quy tắc được duyệt; **không gộp vì trùng sha** |
| `independence_cluster_id` | đơn vị không được tách khi chia / bootstrap | tệp chia khoá (114 cụm Hydro) |
| `image_content_id` | nội dung ảnh trùng | sha pixel; trùng → ghi quan hệ trùng; khi chấm vẫn đếm mỗi khung + báo số trùng (QĐ 45 câu 6) |
**Tên hash — một nghĩa duy nhất (v1.3, GPT P0-4):**
| Tên | Băm trên gì |
|---|---|
| `file_sha256` | toàn bộ byte tệp ảnh trên đĩa |
| `image_content_id` | `leak_guard.canonical_pixels`: Pillow ghim, **không** áp xoay EXIF, chuyển RGB 8 bit (bỏ alpha), sha256 của `"{(rộng, cao)}"` + byte pixel; metadata không vào hash |
| `source_sha256` (FID-003 / PR6) | = `file_sha256` của **ảnh parent** (byte tệp) |
| `mask_sha256` (FID-003) | byte tệp mask PNG đã lưu |
| `output_sha256` (FID-003) | byte tệp ảnh dẫn xuất PNG |
`file_sha256` và `image_content_id` không dùng thay nhau. `data` / `prep` **băm lại tệp ảnh khi nạp** và so `file_sha256` trong manifest; lệch → lỗi (ảnh bị sửa sau khi lập manifest).

**Cụm, tầng, ảnh trùng (v1.3, GPT P0-2):** mỗi `independence_cluster_id` thuộc **đúng 1 tầng** (`strata`); cụm xuyên tầng → lỗi. Ảnh cùng `image_content_id` nằm ở **2 cụm khác nhau** → **gộp các cụm đó thành một cụm khi lấy mẫu bootstrap** (hợp theo `image_content_id`; QĐ 47), báo số cụm trước / sau gộp; không đổi `physical_unit_id`, tệp chia, cách đếm số chính.

**Hàm khoá nhóm duy nhất**, `data` và `split` cùng gọi (hiện lệch: `C01:000_01` ↔ `C1:000_01`, giao 0 / 193): chuẩn hoá cáp thành số nguyên trước khi dựng khoá · giá trị lỗi (thiếu `anomaly_id`, cáp lạ) → lỗi, không tự sửa thành khoá hợp lệ.

**Nối với tệp chia khoá:** kiểm sha tệp khoá trước (`hydro.kiem_sha`) → nối **toàn phần**: mọi khung có đúng 1 dòng; mọi nhóm gold có fold; **không mất nhóm, không nhân bản nhóm** khi nối; mọi khung trong một cụm cùng fold; thiếu / thừa / lệch → lỗi, không bỏ qua. Strict mặc định.

**Q1–Q3 — ĐÃ DUYỆT (QĐ 50, FID-000 v0.6 §3.14), áp từ nay:** box gold Hydro = `rotation_correct` (ép làm chuẩn, `gold_version` ghi) · số chính không NMS trước ghép · khung UNKNOWN ngoài mọi mẫu số, FP 3 nhóm, khung sạch Hydro chỉ báo. D5, S9, S12, T5e **hết `BLOCKED`, tính vào T2 / T5**. Đoạn dưới là ghi chép trạng thái trước QĐ 50:
~~**Chờ Q1–Q3 (FID-000, §6 câu 5) — code KHÔNG tự quyết:**~~ (Q1) `box_method` được lưu, nhưng chưa ép `rotation_correct` làm chuẩn gold; code nạp được cả hai cách, `gold_version` ghi cách đã dùng · (Q2) số chính hiện theo FID-000 v0.5 (không nói NMS trước ghép) → `match` không tự NMS; quyết định NMS trước ghép ở đầu ra model **chưa có** · (Q3) `clean_status` lưu nguyên, **chưa** dùng làm luật mẫu số chính thức. Canary D5, S9, S12 và T5e ở trạng thái `BLOCKED_PENDING_Q1/Q2/Q3`: viết test, đánh dấu chờ, **không** tính vào T2.

### 3.2 Cổng B — đo
| Module | Việc | Nguồn |
|---|---|---|
| `geometry` | RLE, AABB, OBB, kiểm mask, chuẩn hoá prompt | chép hàm thuần, đổi `GEOMETRY_VERSION` → `autoline.geometry 1.0`; fixture biên trước khi chép |
| `masks` | decode COCO, IoU, Dice, clDice, OBB | chép; chính sách rỗng: rỗng–rỗng → `UNDEFINED`, rỗng–có → 0; mask hỏng → `MaskError` |
| `data` | nạp Hydro theo schema 3.1 | chép `rotated_aabb`, `load_cableinspect` (đổi đầu ra theo schema) |
| `score` | hợp đồng FID-000 §3 | **viết mới**, dùng lại `iou`, `match` |
| `stats` | `bootstrap_ci`, Wilson | **viết mới** |

**Hợp đồng `score`** (mọi hàm công khai `score`, `data`, `stats` có docstring nêu đơn vị đếm + điều kiện trước):
- `match(pred, gold, iou=0.5, by_class=True)`: trong khung, theo lớp, 1–1; cực đại số cặp rồi tổng IoU (FID-000 §3.4); so ngưỡng `iou >= 0.5 - 1e-9` (box số thực); **không** tự NMS, top-K, gộp box; dự đoán không phải box → không ghép. **Hợp đồng thuật toán (CONS-018 v1.1, GPT P0-3):**
  1. Kiểm đầu vào: `pred_id` / `gt_id` thiếu hoặc trùng → lỗi · box có NaN / Inf / cạnh âm → lỗi · IoU không hữu hạn → lỗi.
  2. Sắp đầu vào theo (`pred_id`), (`gt_id`) tăng dần **trước** khi dựng ma trận → kết quả không phụ thuộc thứ tự đầu vào.
  3. Ma trận trọng số `W[i,j] = N + IoU[i,j]` nếu `IoU[i,j] ≥ 0,5 − 1e-9`, ngược lại `0`; `N = min(P, G) + 1`. `scipy.optimize.linear_sum_assignment(W, maximize=True)` (ma trận chữ nhật, không cần nút giả); cặp có `W = 0` bị loại khỏi kết quả.
  4. **Chứng minh thứ tự:** k cặp hợp lệ cho tổng ∈ (k·N, k·(N + 1)]; k + 1 cặp ≥ (k + 1)·N > k·(N + 1) vì N > k (k ≤ min(P, G) < N) → mọi lời giải nhiều cặp hơn luôn thắng; trong cùng số cặp, tổng IoU lớn hơn thắng. Không thêm epsilon vào IoU.
  5. Hoà tuyệt đối (cùng số cặp, cùng tổng IoU): lấy kết quả của bước 3 trên đầu vào đã sắp ở bước 2, phiên bản `scipy` ghim → tất định. Không hứa "nhỏ nhất theo thứ tự từ điển".
- Ngưỡng confidence: **một** giá trị, đọc từ cấu hình có nguồn; không có đường quét ngưỡng trên tập chấm. **Provenance của ngưỡng bắt buộc:** sha manifest tập hiệu chỉnh · phần / fold dùng hiệu chỉnh · tiêu chí chọn · ai / chương trình nào chọn · phiên bản + sha cấu hình · thời điểm khoá. Tập hiệu chỉnh giao tập chấm → `leak_guard` từ chối (R26).
- Mỗi chỉ số trả `MetricResult`: tên · miền · `role` (`primary` / `secondary` / `diagnostic`) · tử số · mẫu số · giá trị · **`value_status`** (`DEFINED` / `UNDEFINED`) · **`ci_status`** (`DEFINED` / `INCONCLUSIVE` / `UNDEFINED`) · `ci_reason` · cận dưới / trên · đơn vị · đơn vị lấy mẫu · số cụm · `bootstrap_n_attempted` · `bootstrap_n_valid` · `bootstrap_n_invalid` · `bootstrap_invalid_rate` · `threshold_status` · `fid000_version` · `scoring_config_sha256`. Mẫu số 0 → `value_status = UNDEFINED`. Điểm ước lượng `DEFINED` mà KTC `INCONCLUSIVE` là trạng thái hợp lệ, report phải in cả hai. Coverage (trung bình theo nhóm) giữ cả tỉ lệ thành phần.
- **Chấm chính thức khoá `iou = 0.5`** (FID-000 §3.5): cấu hình chính thức có `iou` khác → từ chối; IoU 0,75 / 0,3 / ghép tâm chỉ ở `role = diagnostic`.
- Phép đo phụ thuộc Q3 (v1.3, GPT P1-1): **Precision box** tính theo FID-000 v0.5 (mọi khung chấm, không loại khung nào), ghi chú "Q3 có thể đổi mẫu số"; **báo nhầm khung sạch Hydro**: FID-000 v0.5 ghi "—" → **không tính** tới khi Q3 duyệt; số khung từng `clean_status` chỉ báo. Không dùng mẫu số tạm rồi phát hành như kết quả hợp lệ.
- `r_at_k(k=10)`: NMS cùng lớp IoU 0,5 trước top-10 (FID-000 §3.6), **số phụ**, `MetricResult` gắn `role: secondary`; NMS của R@10 chạy trên bản sao dự đoán riêng, không dùng lại cho `match` số chính; tham số NMS, top-K nằm trong `scoring_config_sha256`.
- `domain_status`, `release_gate(policy="A"|"D")`, `compare()`: đủ logic FID-000 §3.8, §3.10; mẫu số 0 · KTC không tính được · miền bắt buộc thiếu · lớp < 30 nhóm → INCONCLUSIVE; ngưỡng / δ có cờ `tam: true` → kết quả mang `threshold_status: PROVISIONAL`, **không bao giờ** trạng thái cổng chính thức.
- `report_block()`: 9 phần FID-000 §3.11 + hash dữ liệu / tệp chia / cấu hình chấm · **ảnh trùng nội dung (QĐ 45 câu 6): số khung trùng · số nhóm chứa ảnh trùng · danh sách `frame_id`; trùng y hệt (`image_content_id`) tách khỏi gần giống (`near_duplicates`, không gộp); không xoá ảnh, không gộp gold ở số chính** · số khung theo `clean_status` · chính sách ngưỡng / NMS · seed + số lần lấy mẫu · trạng thái `leak_guard`, provenance. Thiếu một trường → `INCOMPLETE`.
- **Giao diện `leak_guard` đã có (FID-013 A1, V0 `leak_guard.py` dòng 435):** `preflight(entry, *, manifest, model, split, eval_fold, selection, config_sha, …)` với `entry ∈ {"score_eval", "score_gold"}`; **nhận đường dẫn tới bằng chứng, không nhận danh sách tự khai**; không đạt → ném `LeakGuardError` / `LeakGuardInconclusive` và vẫn ghi report. `score` gọi đúng hàm này, không viết giao diện mới; FID-006 vá H1–H3 **bên trong** `preflight`, chữ ký giữ nguyên. Gọi `preflight` thành công **không** chứng minh dòng dõi gold / fold đã đủ khi H1–H3 chưa vá (FID-006).

**`stats` — hợp đồng bootstrap (CONS-018 v1.1, GPT P0-4):**
| Mục | Khoá |
|---|---|
| Phương pháp | bootstrap **phân vị** (percentile), KTC 95 % = phân vị 2,5 % và 97,5 % |
| Lấy mẫu | theo `independence_cluster_id`, **có hoàn lại**, mỗi lần rút đúng số cụm như tập gốc; gold + dự đoán của cụm đi cùng |
| Phân tầng | có `strata` (vd video LineVue) → rút **trong từng tầng**, giữ số cụm mỗi tầng; Hydro: không phân tầng (FID-000 §3.9), độ nhạy theo cáp báo riêng |
| Lần lặp, seed | `n = 2000`, `seed` bắt buộc, dùng `numpy.random.default_rng(seed)` |
| Lần lặp mẫu số 0 | bỏ lần đó, **đếm và báo** số lần bỏ; KTC tính trên các lần còn lại. **Số lần thử cố định = `n`; không rút bù** cho đủ `n` lần hợp lệ |
| Không đủ | 0 cụm → `UNDEFINED`; KTC không tính được (mọi nguyên nhân) hoặc số lần bỏ / `n` > 5 % → `INCONCLUSIVE`, không công bố KTC. Ngưỡng 5 % (QĐ 45) mang cờ `tam: true` → `PROVISIONAL` tới khi có phân tích độ nhạy; không dùng để tuyên bố model tốt hơn |
| So hai model | **cùng chỉ số cụm rút** cho cả hai model ở mỗi lần lặp (paired, FID-000 §3.10); model thiếu dự đoán ở một cụm → cụm đó vẫn tính (gold thành FN), không bỏ riêng cho model đó |
| Ngưỡng 5 % | > 100 / 2.000 lần bỏ → INCONCLUSIVE; đúng 100 lần chưa vượt |
| Wilson | chỉ dùng **ước lượng độ rộng dự kiến khi lập kế hoạch** (FID-000 §3.9), không báo làm KTC kết quả |
| Đầu ra | điểm ước lượng · cận dưới · cận trên · số cụm · **số lần thử · số lần hợp lệ · số lần bỏ · tỉ lệ bỏ** · seed · phương pháp |

### 3.3 Cổng C — bảo vệ
| Module | Việc | Nguồn |
|---|---|---|
| `manifest` | manifest ảnh khách | chép `parse_name`, `sha256_file`, `assign_groups`, `summary`, `build`; **không chép** `splitter_images`, `train_roles`, `ad_fit_images` (FID-002); `assign_groups` đổi tên ý nghĩa thành **giao thức gom cụm LineVue** (không đổi `physical_unit_id`); ảnh cùng sha → cùng `image_content_id` + ghi quan hệ trùng (**không** gộp `physical_unit_id`); `near_duplicates` chỉ ghi, không chặn; **băm đúng bytes đã đọc** (một lần đọc → vừa băm vừa ghi), tệp biến mất / đổi giữa quét và băm → lỗi; kiểm `usage` theo AIMS §13.2 D2, tách **vai trò** với **quyền dùng**; lịch sử đọc gold thuộc `leak_guard`, không làm lại |
| `provenance` | `provenance.json` | chép `validate` (tầng `SCHEMA_VALID`); **viết mới** tầng `LINEAGE_VERIFIED`: hash khai ↔ tệp thật (weights, manifest, cấu hình, tệp chia) · **cha trực tiếp** tồn tại + hash cha khớp tệp thật · cache không có provenance → từ chối. Dòng dõi sâu tới gốc (nhiều tầng, vòng, cha thuộc gold) dùng **cùng hợp đồng FID-006** (`_root` đã vá), không xây cơ chế thứ hai. `LINEAGE_VERIFIED` ≠ "không thể rò gold". `ontology_version` → `taxonomy_version` + `annotation_policy_version`; bỏ `ontology16_status`; `licence` = mã thẻ DS + dòng bảng SRS-DATA-015, không chuỗi tự khai. Chấm chính thức cần `LINEAGE_VERIFIED` |
| `prep` | dải từ mask, chia ô, cổng cỡ K5 (Qwen) | chép; mask + `status` đọc từ manifest dẫn xuất FID-003, không tự tạo; mask REVIEW / FAIL → `PrepError`; `allow_degraded` chỉ với mục đích `diagnostic_only`, đếm riêng, không vào kết luận cổng; K5 ghi rõ đại lượng: cạnh dài, cạnh ngắn ảnh sau resize so với thiết kế, lệch > 5 % |
| `run_exp` | chạy thí nghiệm | tạo thư mục lượt **nguyên tử** (`mkdir` không cho tồn tại) · ghi tạm rồi đổi tên · `RUN_INFO.json` trạng thái RUNNING → COMPLETED / FAILED · thư mục lượt **không có** `RUN_INFO.json` COMPLETED = `INCOMPLETE` (kể cả chưa kịp ghi RUNNING) · không tự tiếp tục, không dùng lại thư mục cũ · **không có cờ ghi đè**; chạy lại = lượt mới, ghi `parent_run_id` |

**Mỗi tệp chép:** bảng T1 (§4) + một dòng mục A SO_KE_THUA. Test LVL chép thành `test_X.py`, viết lại phần dùng v1.5. Test LVL xanh không chứng minh tương đương.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy; số + đơn vị đếm)
| # | Đợt | Phục vụ | Tiêu chí | Đo |
|---|---|---|---|---|
| T1 | cả hai | truy nguồn code | mỗi module: `source_path` · tag / commit · sha256 nguồn · hàm chép / sửa / bỏ · test hợp đồng mới · tương thích (giữ / đổi nghĩa / không tương thích) | SO_KE_THUA |
| T2 | 3a-1 | thước đúng | C01–C18 + mọi ca §5 FID-000 v0.5 + canary §5 dưới: **100 % xanh, expected tính tay**. Ca `BLOCKED_PENDING_Q*` viết sẵn nhưng **không tính** vào T2 tới khi Andy duyệt | `test_score.py`, `test_stats.py`, `test_data.py` |
| T3 | cả hai | canary có tác dụng | **100 % canary đỏ đúng nguyên nhân** khi phá (mutation), không phải lỗi dựng test; canary phá mà xanh = chưa đạt | mutation như FID-013 |
| T4 | cả hai | không dính LVL | (a) quét nguồn `LineVue_Label`, `projects/linevue`, `lvl.` có danh sách ngoại lệ ghi nguồn · (b) quét import bằng AST, kể cả `importlib`, `__import__`, `subprocess` · (c) chạy test khi thư mục LVL không đọc được · (d) cấu hình, CLI, biến môi trường không trỏ LVL | `test_no_runtime_lvl.py` |
| T5 | 3a-1 | dữ liệu thật | so **từng phần tử** với `hydro.py` + tệp chia khoá: **T5a** 4.798 khung theo `frame_id` · **T5b** 3.864 gold theo `gt_id`: lớp, box, `muc`, `rotation` · **T5c** 193 nhóm, 236 cặp, 114 cụm, 5 nhóm 2 mặt · **T5d** fold từng nhóm / cụm khớp tệp khoá + sha · **T5e** `clean_status` từng khung = giá trị tệp chia (chỉ kiểm cấu trúc; ngữ nghĩa chờ Q3) · **T5f** không thiếu, không thừa, không nhân đôi phần tử · **T5g** ghi sha manifest, sha tệp chia, phiên bản nguồn. **Thiếu `data/raw` → `SKIPPED_NO_DATA`, FID-005 không được ghi DONE** | `test_data_hydro.py` |
| T6 | 3a-2 | không ghi đè | lần 2 từ chối · 2 tiến trình cùng mã lượt → đúng 1 thành công · crash **trước** ghi RUNNING / **trong** khi RUNNING / **lúc** hoàn tất → `INCOMPLETE` hoặc FAILED, không COMPLETED · tệp cũ không đổi (sha) | `test_run_exp.py` |
| T7 | cả hai | không thể làm ngầm | EXP không đổi ngầm được: IoU số chính · cách ghép · đơn vị nhóm · ngưỡng confidence · provenance · ghi đè. Mỗi việc ≥ 1 canary đỏ | bảng §5 cột "T7" |

**Việc tiếp theo kết quả:** T2 đỏ → sửa code theo FID-000, không sửa canary (QĐ 42); hợp đồng mơ hồ → hỏi Andy · T3 canary xanh khi phá → thêm kiểm · code LVL lệch FID-000 → theo FID-000 · T5 lệch → dừng, tìm nguyên nhân, không nới.

## 5. Test / phép đo (test nào, phá thử nào, ghi kết quả vào ALN-RECORD nào)
Dữ liệu dựng tay, kết quả tính tay. Cột "Đỏ nhờ" = code làm canary đỏ (luật CA-011); "mới" = phải viết. **Loại test (v1.3, GPT P1-3):** **NEGATIVE** = đầu vào / thao tác cố ý sai, phải bị từ chối — mặc định cho mọi mã dưới, trừ hai nhóm sau · **POSITIVE** = đầu vào đúng phải cho kết quả đúng: D1, D12, S5, S6, S11, S16, MF6, MF8, MF13, C01–C18 + ca FID-000 §5 · **INVARIANT** = đổi thứ tự / chạy lại / môi trường không đổi kết quả: D6, M4, MF7, PR4, S7, ST3 · **MUTATION** = T3 (phá code, test phải đỏ đúng nguyên nhân), cổng riêng. **Mã canary có tiền tố FID khi dùng ngoài tài liệu này** (`005.G1`, `006.G1`…), vì FID-006 dùng lại chữ cái G, D, P, ST với nghĩa khác; tên hàm test mang tiền tố `t005_`.

| Mã | Module | Phá gì | Kết quả bắt buộc | Đỏ nhờ | T7 |
|---|---|---|---|---|---|
| G1 | geometry | mask rỗng / nhiều mảnh | `n_parts`, `box_checks` đúng, không OBB giả | LVL `n_parts`, `mask_obb` | |
| G2 | geometry | đổi quy ước biên pixel ↔ tâm pixel | test fixture biên đỏ | fixture mới (chạm mép, rộng 1 px, ngoài ảnh, 0°, gần 90°) | |
| M1 | masks | polygon < 3 đỉnh | `MaskError` | LVL `decode` | |
| M2 | masks | RLE sai kích thước | `MaskError` | LVL `decode` | |
| M3 | masks | rỗng–rỗng / rỗng–có | `UNDEFINED` / 0, không chia 0 | mới (chính sách) | |
| M4 | masks | encode → decode | khớp từng pixel | LVL `canonical_rle` + test mới | |
| D1 | data | nhóm tách theo mặt A / B | 5 nhóm 2 mặt vẫn 1 nhóm | LVL khoá `C{cáp}:{anomaly_id}` | ✓ đơn vị |
| D2 | data | khung không có trong dữ liệu | `KeyError` | LVL `Dataset.subset` | |
| D3 | data | mất `muc` | test đỏ | mới | |
| D4 | data | khoá nhóm lệch định dạng với tệp chia | lỗi, không bỏ qua | mới (hàm khoá chung + nối toàn phần) | ✓ đơn vị |
| D5 | data | đổi `rotation_correct` ↔ bbox thô | `gold_version` khác → `compare` từ chối — **`BLOCKED_PENDING_Q1`** cho phần "chuẩn gold"; phần "khác cách lấy box → khác `gold_version`" chạy ngay | mới | ✓ |
| D6 | data | `gt_id` theo thứ tự đọc tệp | đảo thứ tự đọc → `gt_id` không đổi | mới | |
| D7 | data | khung / nhóm thiếu trong tệp chia khoá, hoặc sha tệp khoá lệch | lỗi | mới + `hydro.kiem_sha` | ✓ đơn vị |
| D8 | data | khung không box bị gán `CONFIRMED_CLEAN` | test đỏ: `clean_status` chỉ đọc từ tệp chia (kiểm cấu trúc, chạy ngay) | mới | |
| D9 | data | 2 khung cùng tên tệp ở 2 miền / cáp | `frame_id` khác nhau (có tiền tố miền); trùng thật → lỗi | mới | ✓ đơn vị |
| D10 | data | nối tệp chia làm nhân đôi nhóm hoặc khung có 2 dòng | lỗi | mới | ✓ đơn vị |
| D11 | data | 2 khung cùng cụm khác fold | lỗi | mới | ✓ đơn vị |
| D12 | data | khoá nhóm từ cáp "1" / "01" / 1 | cùng một khoá; cáp lạ / thiếu `anomaly_id` → lỗi | mới | ✓ đơn vị |
| D13 | data | 2 ảnh **cùng tên, cùng miền, khác video / đường dẫn** | 2 `frame_id` khác nhau, không ghi đè, không nhập nhầm | mới | ✓ đơn vị |
| D14 | data | 2 gold cùng `gt_id` trong Dataset | lỗi khi nạp | mới | ✓ đơn vị |
| D15 | data | ảnh bị sửa sau khi lập manifest, manifest không đổi | băm lại khi nạp lệch `file_sha256` → lỗi | mới | ✓ provenance |
| D16 | data | 1 cụm có khung ở 2 tầng | lỗi | mới | ✓ đơn vị |
| S1 | score | đổi IoU mặc định sang 0,3 | C07, C08 đỏ | mới | ✓ IoU |
| S2 | score | bật tự gộp box | C18 đỏ | mới | ✓ ghép |
| S3 | score | NMS sau top-K trong `r_at_k` | C17 đỏ | mới | |
| S4 | score | `report_block` có số chính tính với IoU ≠ 0,5 · cấu hình chính thức truyền `iou=0.3` | lỗi / từ chối | mới | ✓ IoU |
| S5 | score | ghép tham lam theo IoU cao nhất (fixture GPT: P1–A 0,80, P1–B 0,70, P2–A 0,75) | phải 2 TP, tham lam ra 1 | LVL `match` + fixture mới | ✓ ghép |
| S6 | score | 2 lời giải bằng số cặp, khác tổng IoU | chọn tổng IoU lớn | LVL `match` | ✓ ghép |
| S7 | score | 2 lời giải bằng cả hai; **đảo thứ tự đầu vào**; **chạy lại ở 2 tiến trình độc lập** | cùng kết quả | mới (sắp đầu vào, `scipy` ghim) | ✓ ghép |
| S8 | score | dự đoán điểm (w = h = 0) ở tâm gold | 0 TP ở số chính | mới (LVL `_hit` cho 1 TP — không chép) | ✓ ghép |
| S9 | score | NMS trước ghép số chính | **`BLOCKED_PENDING_Q2`**. Phần chạy ngay: `match` không tự gọi NMS; NMS của `r_at_k` không chạm dự đoán số chính | mới | ✓ ghép |
| S10 | score | quét ngưỡng confidence trên tập chấm | không có API; truyền danh sách ngưỡng → lỗi | mới | ✓ ngưỡng |
| S11 | score | IoU = 0,5000000000000001 / 0,4999999999 từ box số thực | ghép / ghép (sai số 1e-9) | mới (C07b) | |
| S12 | score | khung UNKNOWN vào mẫu số khung sạch hoặc Precision | **`BLOCKED_PENDING_Q3`** | mới | |
| S13 | score | mẫu số 0 | `UNDEFINED`, không 0 / 1 | mới | |
| S15 | score | `pred_id` / `gt_id` thiếu hoặc trùng · box NaN / Inf / cạnh âm | lỗi | mới | ✓ ghép |
| S16 | score | ma trận lớn ngẫu nhiên (vd 30 × 30, seed cố định) | số cặp = `scipy.sparse.csgraph.maximum_bipartite_matching` trên cạnh hợp lệ; với ma trận nhỏ (≤ 7 × 7) tổng IoU = kết quả duyệt vét cạn mọi cách ghép | mới | ✓ ghép |
| S17 | score | ngưỡng confidence không có provenance tập hiệu chỉnh, hoặc tập hiệu chỉnh giao tập chấm | từ chối / R26 | mới + `leak_guard` | ✓ ngưỡng |
| S18 | score | NMS `r_at_k` làm đổi dự đoán của `match` số chính | test đỏ | mới | ✓ ghép |
| S14 | score | gọi `leak_guard` bị bỏ | C11, C12 đỏ | mới + `autoline.leak_guard` | |
| ST1 | stats | lấy mẫu theo khung thay vì cụm | test đỏ: fixture phụ thuộc trong cụm cho KTC khác | mới | ✓ đơn vị |
| ST2 | stats | lấy gold và dự đoán tách nhau | test đỏ | mới | |
| ST3 | stats | cùng seed | cùng KTC | mới | |
| ST4 | stats | phân tầng: rút gộp mọi tầng | test đỏ: số cụm mỗi tầng phải giữ | mới | |
| ST5 | stats | lần lặp mẫu số 0 tính thành 0 · hoặc rút bù cho đủ `n` lần hợp lệ | test đỏ: phải bỏ + đếm, số lần thử = `n` | mới | |
| ST6 | stats | so 2 model dùng 2 bộ chỉ số cụm khác nhau | test đỏ: paired | mới | |
| ST7 | stats | 0 cụm / KTC không tính được | `UNDEFINED` / `INCONCLUSIVE` | mới | |
| ST8 | stats | điểm `DEFINED`, KTC không tính được | `value_status = DEFINED`, `ci_status = INCONCLUSIVE`, report in cả hai | mới | |
| ST9 | stats | đúng 100 / 2.000 lần bỏ · 101 / 2.000 | chưa vượt / INCONCLUSIVE | mới | |
| ST10 | stats | so 2 model, model B thiếu dự đoán ở 1 cụm | cụm vẫn tính cho B (FN), không bỏ | mới | |
| ST11 | stats | 2 ảnh cùng `image_content_id` ở 2 cụm | 2 cụm gộp làm 1 khi lấy mẫu (QĐ 47); số cụm sau gộp được báo; `physical_unit_id`, tệp chia không đổi | mới | ✓ đơn vị |
| GA1 | gate | ngưỡng `tam: true` mà trả trạng thái cổng chính thức | test đỏ: phải `PROVISIONAL` | mới | |
| GA2 | gate | miền bắt buộc thiếu (policy D) | INCONCLUSIVE, không bỏ miền | mới | |
| GA3 | gate | một miền cận trên < ngưỡng, số gộp cao | NO | mới | |
| GA4 | gate | KTC không tính được | INCONCLUSIVE | mới | |
| GA5 | report | thiếu một trường bắt buộc | `INCOMPLETE` | mới | |
| MF1 | manifest | tên tệp không nhận dạng | ghi rõ, không gán nhóm im lặng | LVL `parse_name` | |
| MF2 | manifest | sửa 1 byte ảnh | sha lệch → từ chối | LVL `sha256_file` + kiểm mới | |
| MF3 | manifest | tệp thừa / thiếu | báo đúng số | LVL `summary` | |
| MF4 | manifest | `usage` gold vào `train_candidate` | từ chối | mới | |
| MF5 | manifest | `usage` ngoài danh sách | từ chối | mới | |
| MF6 | manifest | giao thức gom cụm LineVue: cách 31 → 2 cụm, 30 → 1 cụm | đúng, **và `physical_unit_id` không đổi** | LVL `assign_groups` + kiểm mới | |
| MF7 | manifest | build lại cùng dữ liệu | cùng kết quả | LVL `build` | |
| MF8 | manifest | 2 tệp cùng sha, khác tên | cùng `image_content_id`, ghi quan hệ trùng; **`physical_unit_id` không đổi** | mới | |
| MF11 | manifest | tệp đổi nội dung / biến mất giữa lúc quét và lúc băm | lỗi, không ghi manifest | mới | |
| MF12 | manifest | manifest bị thay giữa lúc build và lúc dùng | sha manifest lệch → từ chối | mới | |
| MF13 | manifest | 2 tệp **khác byte**, giải mã ra pixel giống hệt (PNG nén khác mức) | cùng `image_content_id`, khác `file_sha256` | mới + `leak_guard.canonical_pixels` | |
| MF14 | manifest | đổi đúng 1 pixel | `image_content_id` khác | mới | |
| MF9 | manifest | ghi `usage: development` nhưng ảnh thuộc video gold | từ chối (đối chiếu sổ gold `leak_guard`) | mới + `autoline.leak_guard` | ✓ provenance |
| MF10 | manifest | 2 tiến trình build cùng manifest | không tệp ghi dở / lệch nhau (ghi tạm rồi đổi tên) | mới | |
| P1 | provenance | thiếu từng trường `COMMON` | `ProvenanceError` cho **mỗi** trường (liệt kê trong test) | LVL `validate` | ✓ provenance |
| P2 | provenance | thiếu `licence` / `licence` không trỏ thẻ DS | `ProvenanceError` | mới | |
| P3 | provenance | thiếu `taxonomy_version` / `annotation_policy_version` | `ProvenanceError` | LVL `validate` + trường mới | |
| P4 | provenance | `kind` lạ | `ProvenanceError` | LVL `validate` | |
| P5 | provenance | `load(kind=…)` sai loại | `ProvenanceError` | LVL `load` | |
| P6 | provenance | `weights_sha256` khai đúng định dạng nhưng sai tệp thật | không đạt `LINEAGE_VERIFIED` | **mới** (LVL không có) | ✓ provenance |
| P7 | provenance | artefact không có `provenance.json` | từ chối, không dùng cache | mới | ✓ provenance |
| P8 | provenance | cha không tồn tại | từ chối | mới | |
| P9 | provenance | hash cha khai đúng định dạng nhưng lệch tệp cha thật | không `LINEAGE_VERIFIED` | mới | ✓ provenance |
| P10 | provenance | tệp cha đổi sau khi tạo provenance con | không `LINEAGE_VERIFIED` | mới | ✓ provenance |
| P11 | provenance | tệp cấu hình đúng hash lúc kiểm, bị thay trước khi dùng | dùng bytes đã băm, hoặc kiểm lại lúc nạp → từ chối | mới | |
| P12 | provenance | `licence` có mã DS không có trong `configs/data_sources.yaml` / bảng SRS-DATA-015 | `ProvenanceError` | mới | |
| PR1 | prep | mask cáp hỏng, không cờ | `PrepError` | LVL `plan` | |
| PR2 | prep | `allow_degraded` với mục đích `official` | từ chối; chỉ `diagnostic_only`, đếm riêng | mới | |
| PR3 | prep | lệch thiết kế > 5 % (cạnh dài / ngắn) | `PrepError` K5 | LVL `check_k5` | |
| PR4 | prep | ô → ảnh → ô | quay về đúng toạ độ | LVL `tile_to_image`, `image_to_tile` | |
| PR5 | prep | mask `status` REVIEW / FAIL (FID-003 §3.4) | `PrepError` | mới | |
| PR6 | prep | mask đúng cỡ nhưng `source_sha256` khác ảnh đang xử lý | `PrepError` | mới | |
| R1 | run_exp | chạy lại khi đã có kết quả | từ chối, tệp cũ không đổi | mới | ✓ ghi đè |
| R2 | run_exp | 2 tiến trình cùng mã lượt | đúng 1 thành công | mới (`mkdir` nguyên tử) | ✓ ghi đè |
| R3 | run_exp | crash **trước** ghi RUNNING · **trong** RUNNING · **lúc** hoàn tất | `INCOMPLETE` / FAILED, không COMPLETED, thư mục không dùng lại | mới | |
| R4 | run_exp | thử tiếp tục vào thư mục `INCOMPLETE` | từ chối; lượt mới có `parent_run_id` | mới | ✓ ghi đè |
| R5 | run_exp | phiên bản numpy / scipy / pillow / pycocotools khác tệp khoá | `RUN_INFO` ghi phiên bản thật; lệch tệp khoá → lượt chính thức từ chối | mới | |

Canary chứng minh **phát hiện được lỗi**, không chỉ ném exception: exception đúng mã mà dữ liệu đã ghi dở hoặc lọt qua nhánh khác vẫn là thất bại. Dẫn xuất gold vào train: FID-006 `train_gate`.

Kết quả ghi backlog ALN-040, SO_KE_THUA.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
**Ý kiến tốt đã đưa vào v0.3 (CONS-018 v0.3; Andy Tin #481 "tổng hợp toàn bộ ý kiến tốt đồng thuận về fid 05 vào"):**
| Ý | Copilot | Grok | GPT | Claude kiểm (V0) | Vào đâu |
|---|---|---|---|---|---|
| Viết mới `score` theo FID-000, không mang mặc định LVL | ✓ | ✓ | ✓ | LVL: IoU 0,3, quét ngưỡng, điểm = TP | §2, §3.2 |
| Hoãn `monitor`, `fuse`; chép một phần `manifest` | ✓ | ✓ | ✓ | | §2 |
| `release_gate` / `compare` không ra kết luận chính thức khi ngưỡng TẠM | stub | không hard-code | `PROVISIONAL` | logic FID-000 đã khoá | §3.2, GA1 |
| Tách `bootstrap_ci` khỏi lõi đo | ✓ | | ✓ (đơn vị lấy mẫu) | | `stats`, ST1–ST3 |
| Test đỏ viết trước, expected tính tay, không sửa expected cho xanh | | ✓ | ✓ | QĐ 42 | §3, T2 |
| "Không thể làm ngầm" IoU / ghép / đơn vị / provenance / ghi đè | ✓ | | ✓ | S1 cũ chỉ bắt đổi mặc định | T7 |
| Ghép: cực đại số cặp rồi tổng IoU + tie-break | | hỏi | ✓ | FID-000 §3.4 đã khoá; tie-break mới | S5–S7 |
| Khung không box ≠ khung sạch; UNKNOWN ngoài mẫu số | | ✓ | ✓ | tệp chia: 2.127 / 32 | D8, S12 |
| `data` gộp 2 mặt + schema đủ + **4** định danh | | ✓ | ✓ | 5 / 193 nhóm 2 mặt; **khoá lệch tệp chia 0 / 193** | §3.1, D1, D4, D7, D9–D12 |
| Kết quả có tử / mẫu số, mẫu số 0 → `UNDEFINED` | | | ✓ | | §3.2, S13 |
| Provenance đối chiếu hash với tệp thật | | | ✓ | **LVL chỉ kiểm schema** | P6–P8 |
| `run_exp` nguyên tử, chịu crash, không ghi đè | ✓ | ✓ | ✓ | | R1–R3 |
| Cùng sha khác tên → cùng **nội dung** (`image_content_id`), **không** gộp đơn vị vật lý | ✓ | | ✓ (v1.0 sai: gộp `physical_unit_id`) | trùng sha trong video (R21) | §3.1, MF8 |
| **(kiểm chéo v1.0)** Q1–Q3 chưa duyệt nhưng v1.0 viết như luật | | | ✓ | đúng; S9 còn trích "FID-000 §3.4 mục 9" — mục chỉ có ở v0.6 đã hoàn tác (lỗi Claude) | §2, §3.1, D5, S9, S12, T2, T5e |
| **(kiểm chéo v1.0)** Hợp đồng thuật toán ghép: đầu vào lỗi, ma trận, chứng minh thứ tự, hoà | | | ✓ | chứng minh N > k (Claude) | §3.2, S7, S15, S16 |
| **(kiểm chéo v1.0)** Hợp đồng bootstrap: phân vị 95 %, có hoàn lại, theo tầng, lần lặp mẫu số 0, paired, Wilson chỉ lập kế hoạch | | | ✓ | | §3.2, ST4–ST7 |
| **(kiểm chéo v1.0)** Tên `cluster_id` → `independence_cluster_id`; fold gán ở cụm; `frame_id` có tiền tố miền; nối không mất / không nhân bản | | | ✓ | | §3.1, D9–D12 |
| **(kiểm chéo v1.0)** Provenance ngưỡng confidence · R@10 tách khỏi số chính | | | ✓ | | §3.2, S17, S18 |
| **(kiểm chéo v1.0)** Giao diện `leak_guard` | | | ✓ (đòi khoá) | **đã có** `preflight(entry, *, manifest, model, split, eval_fold, …)` (A1) — chỉ trỏ tới | §3.2 |
| **(kiểm chéo v1.0)** Provenance: hash cha, cha đổi sau, cấu hình bị thay, `licence` tra được · manifest đổi giữa quét / băm / dùng · `run_exp` 3 điểm crash, `INCOMPLETE` | | | ✓ | | P9–P12, MF11, MF12, R3, R4 |
| **(Claude)** Mã canary trùng chữ với FID-006 (G, D, P, ST) | | | | đặt tiền tố `005.` / `006.` | §5 |
| 30 / 31 khung là giao thức LineVue, không phải luật vật lý | | | ✓ | `GAP_FRAMES = 30` LVL | MF6 |
| T5 so từng phần tử; thiếu dữ liệu không được DONE | | | ✓ | kiểm của Claude chỉ so tổng | T5 |
| `prep` không nhận mask REVIEW / FAIL | | | ✓ | khớp FID-003 §3.4 | PR2, PR5 |
| FID-005 không cấp quyền chạy gold | | | ✓ | | §1 |
| Box gold từ box xoay · không NMS trước ghép | | | | 108 box đổi · LVL NMS không theo lớp | **chờ Andy Q1–Q3** (sửa FID-000), D5, S9 |
| Mọi hàm công khai `score`, `data` có docstring nêu đơn vị đếm + điều kiện trước | | ✓ | ✓ (đơn vị trong kết quả) | | §3.2, T2 |
| Manifest ghi `development` nhưng ảnh thuộc gold → từ chối · 2 tiến trình build manifest không ghi dở · mask đúng cỡ nhưng sai ảnh nguồn → từ chối | | | ✓ | | MF9, MF10, PR6 |

**Không nhận** (lý do ở CONS-018 §5): điểm 10 / 9 / 10 (Copilot) · "LVL tự gộp box, NMS sau top-K" (Grok) · bảng chỉ số khác FID-000, `r_at_k` LVL, số R@10 0,52 (GPT) · migrate artefact LVL.

1. **Duyệt 8 module, 2 đợt (3a-1 đo, 3a-2 bảo vệ), hoãn `monitor`, `fuse`?** **Khuyến nghị: duyệt**; sửa SO_KE_THUA §A3 theo.
2. **`score`, `stats` viết mới theo FID-000; `data` mở rộng schema, nối toàn phần tệp chia khoá?** **Khuyến nghị: duyệt**; số mới không so thẳng với số LVL cũ.
3. **`provenance` 2 tầng, chấm chính thức cần `LINEAGE_VERIFIED`?** **Khuyến nghị: duyệt**; artefact LVL cũ bị từ chối, là chủ ý.
4. **Duyệt ma trận canary §5 (82 mã) + T1–T7, T5 thiếu dữ liệu không được DONE?** **Khuyến nghị: duyệt.**
5. **3 câu thuộc FID-000 (đã APPROVED, sửa phải Andy duyệt riêng):** Q1 box gold Hydro = `rotation_correct` · Q2 số chính không NMS trước ghép · Q3 khung sạch Hydro (2.127) chỉ báo, 32 khung UNKNOWN ngoài mọi mẫu số. **Khuyến nghị: duyệt**; chưa duyệt thì D5, S9, S12, T5e để chờ (`BLOCKED_PENDING_Q*`).
6. **(v1.1) Ảnh trùng nội dung khi chấm:** đếm mỗi khung (như FID-000 hiện tại), chỉ **báo** số khung trùng? **Khuyến nghị: đếm mỗi khung + báo số trùng**; không gộp tới khi có lý do (Hydro chưa thấy trùng; LineVue 11 bản trùng / 9 nhóm cùng video, R21).
7. **(v1.1) Bootstrap: > 5 % lần lặp bị bỏ vì mẫu số 0 → INCONCLUSIVE?** **Khuyến nghị: duyệt** (đề xuất Claude, chưa có căn cứ số).
8. **(v1.1) Duyệt bản sửa v1.1** (kiểm chéo GPT: §2 làm ngay / chờ / không tuyên bố · 4 định danh · hợp đồng ghép · hợp đồng bootstrap · provenance ngưỡng · 19 canary mới · T2 / T4 / T5 / T6 chi tiết)? **Khuyến nghị: duyệt**; v1.0 vẫn hiệu lực tới khi duyệt.
9. Rủi ro: ngưỡng §3.8 + δ FID-000 còn TẠM → mọi kết quả cổng là `PROVISIONAL` tới khi chốt.
10. Rủi ro: chưa đối chiếu tag `lvl-v1.5-final` (hook chặn git ở LVL) → T1 làm bằng sha tệp; tag đối chiếu khi Andy cho phép.
11. Rủi ro: khối lượng lớn hơn v0.2 gần gấp đôi; đợt 3a-1 phải xong trước EXP-004.

12. **(v1.2) Duyệt 3 chỗ làm rõ theo GPT** (bootstrap không rút bù + báo thử / hợp lệ / bỏ, 5 % `PROVISIONAL` · báo ảnh trùng · loại test)? **Khuyến nghị: duyệt**; không đổi luật QĐ 45.

13. **(v1.3) Ảnh trùng nội dung nằm ở 2 cụm khác nhau, xử lý thế nào trong bootstrap?** (GPT P0-2; V0 hiện biết: LineVue 11 bản trùng / 9 nhóm, cùng video; cụm LineVue chưa lập nên chưa biết có xuyên cụm không; Hydro chưa kiểm). **Khuyến nghị: gộp các cụm có ảnh trùng thành một cụm khi lấy mẫu bootstrap** (hợp theo `image_content_id`), ghi số cụm trước / sau gộp; **không** đổi `physical_unit_id`, **không** đổi tệp chia, **không** đổi cách đếm số chính. Cách khác: báo lỗi và dừng.
14. **(v1.3) Duyệt bản sửa v1.3** theo GPT kiểm toàn văn: `frame_id` theo đường dẫn tương đối, `gt_id` có namespace, kiểm trùng khi nạp · bảng tên hash một nghĩa + băm lại ảnh khi nạp · `MetricResult` tách `value_status` / `ci_status` + 4 trường bootstrap · cụm thuộc đúng 1 tầng · chấm chính thức khoá `iou = 0.5` · Precision / báo nhầm khung sạch khi Q3 chưa duyệt · ghim môi trường bằng tệp khoá · phân loại NEGATIVE / POSITIVE / INVARIANT / MUTATION · 11 canary mới (D13–D16, ST8–ST11, MF13, MF14, R5) → 93. **Khuyến nghị: duyệt**; không đảo QĐ 44–46.

**Câu mở phát sinh khi code đợt 3a-1 (phiên 6) — chưa duyệt; code hiện chọn bảo thủ, không tự đặt số:**
15. **"Đoạn video sạch" Hydro (FID-000 §3.9) chưa có định nghĩa.** Code tạm: các khung `CONFIRMED_CLEAN` liền nhau trong cùng video, xếp theo `frame_no` trên tập chấm; khung trạng thái khác cắt đoạn; lấy mẫu chung với cụm, không phân tầng (`score._clean_segments`). **Khuyến nghị: duyệt cách hiểu này.**
16. **Luật "đủ dữ liệu" cấp miền chưa có số (FID-000 §3.7, B3).** `domain_status` chỉ YES khi nhận luật có `rule_id` + `min_units` + `source`; chưa có luật → **không bao giờ YES** (tối đa INCONCLUSIVE, NO vẫn ra được). **Khuyến nghị: giữ nguyên tới khi có căn cứ số**, chốt cùng ngưỡng sau EXP-004 / EXP-006.
17. **OpenCV:** `geometry`, `masks` chép từ LVL cần `cv2` nhưng §3 chỉ ghim 4 gói. Đã ghim thêm trong `requirements.lock`; máy cài song song `opencv-python` 5.0.0.93 + `opencv-python-headless` 4.10.0.84, `cv2` nạp thực 4.10.0, nên `RECORD` không chứng minh được bản nào sở hữu tệp. **Khuyến nghị: gỡ một bản khi Andy cho phép.**
18. **`annotation_policy_version` chưa có giá trị** (ALN-043 chưa làm): `data` ghi rõ `CHUA_KHOA`; `taxonomy_version` tạm = sha khối `categories`. Thay khi có manifest FID-007.
19. **Trường `pass` trong schema §3.1 đặt tên `pass_id`** vì `pass` là từ khoá Python. Không đổi nghĩa.

**Câu mở phát sinh khi code đợt 3a-2 (2026-10-31) — chưa duyệt; code hiện chọn bảo thủ:**
20. **`role` là khái niệm thêm.** MF9 ghi "`usage: development`", nhưng `development` không thuộc 5 giá trị AIMS §13.2 D2 nên MF5 đã chặn trước. Để MF9 có nghĩa và tách "vai trò với quyền dùng" (§3.3): `usage` giữ 5 giá trị, thêm trường `role` (`development` · `evaluation` · `gold` · `reference`). **Khuyến nghị: duyệt.**
21. **`physical_unit_id` LineVue để `None` ở manifest**, chờ FID-002 có quy tắc được duyệt. Ảnh không nhận dạng được video mà xin `development` / `train_candidate` → từ chối (không chứng minh được ngoài gold). **Khuyến nghị: duyệt.**
22. **"Chấm chính thức cần `LINEAGE_VERIFIED`" mới có hàm `provenance.require_lineage`, chưa nối vào đường chấm** vì chưa có điểm vào chấm chính thức; `report_block` vẫn nhận `provenance_status` tuỳ ý. Nối ở FID-013 đợt B / EXP-004. Trạng thái: `IMPLEMENTED_UNWIRED`, chưa ENFORCED. Tương tự `manifest.build`, `prep.mask_from_manifest` chưa có nơi gọi. **Khuyến nghị: giữ, nối khi có điểm vào.**
23. **`leak_guard.write_manifest` chưa ghi nguyên tử** (FID-013 A1); `manifest.write` đã nguyên tử nhưng manifest dẫn xuất FID-003 đi qua `leak_guard.write_manifest`. Không sửa trong đợt này (ngoài §2). **Khuyến nghị: sửa khi code FID-003 / FID-006.**
24. **`prep.check_k5` dùng trục cạnh dài của thiết kế**: đảo rộng / cao là lỗi K5, dù tập cạnh giống nhau. **Khuyến nghị: duyệt.**
25. **`RUN_INFO` nhiều lượt:** lượt đầu ghi `RUN_INFO.json`, lượt sau `RUN_INFO_<run_id>.json` cạnh đó, để không ghi đè tệp trong git. Lượt cũ (trước 2026-10-31) giữ nguyên; thư mục cũ không có `run-*` không tính là "đã có lượt". **Khuyến nghị: duyệt.**

**Kết quả (QĐ 47, Andy Tin #507 "ĐỒNG Ý CLAUDE"):** câu 13 (gộp cụm có ảnh trùng khi bootstrap) + câu 14 duyệt → v1.3 APPROVED. Q1–Q3 vẫn chờ. [Nguồn](../records/source/20261030_andy_aln_qd47_duyet_fid005_v13.md)

**Kết quả (QĐ 46, Andy Tin #501 "duyệt FID-005 v1.2"):** câu 12 duyệt → v1.2 APPROVED. [Nguồn](../records/source/20261030_andy_aln_qd46_duyet_fid005_v12.md)

**Kết quả (QĐ 45, Andy Tin #495 "VẬY TÔI DUYỆT FID 05"):** câu 6, 7, 8 duyệt theo khuyến nghị → v1.1 APPROVED. Câu 5 vẫn chờ (CA-014). [Nguồn](../records/source/20261030_andy_aln_qd45_duyet_fid005_v11.md)

**Kết quả (QĐ 44, Andy Tin #485 "đồng ý duyệt fid 05"):** câu 1–4 duyệt. Câu 5 chưa: cần Andy duyệt riêng FID-000 (CA-014); tới lúc đó D5, S9, S12 và phần mẫu số theo `clean_status` để chờ, code không tự chọn. [Nguồn](../records/source/20261030_andy_aln_qd44_duyet_fid005.md)

Bài học áp dụng: `ALN-REF-008 BH-M2 / M3` · `BH-D3` · FID-013 luật 6 điều ENFORCED · CA-010, CA-011 (mỗi canary chỉ ra code làm nó đỏ) · QĐ 42.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Bản đầu (Andy Tin #427 "viết ngay") |
| v0.2 | 2026-10-30 | Viết lại sau khi đọc code LVL + FID-000 (Andy Tin #433, CA-011): thêm C01–C18, ma trận 32 canary; sửa mô tả sai `manifest`, `monitor`, `score`; 7 module; thêm tiêu chí T3, T5 |
| v0.3 | 2026-10-30 | Theo CONS-018 v0.3 (Copilot, Grok, GPT + kiểm sâu `score`, `data` trên dữ liệu thật) (Andy Tin #481 "tổng hợp toàn bộ ý kiến tốt đồng thuận về fid 05 vào"; rà lại Tin #483: thêm docstring, MF9, MF10, PR6; Q1–Q3 FID-000 về chờ duyệt): 2 đợt · thêm `stats` · schema `data` + 3 định danh + nối toàn phần tệp chia (khoá lệch 0 / 193) · `score` trả tử / mẫu số, tie-break, không NMS / quét ngưỡng / điểm = TP · gate `PROVISIONAL` · provenance 2 tầng (LVL chỉ schema) · `run_exp` nguyên tử · T1 bảng, T4a–d, T5 so từng phần tử + `SKIPPED_NO_DATA`, T7 "không thể làm ngầm" · 63 canary đánh số lại, mỗi mã ghi code làm đỏ · FID-005 không cấp quyền chạy gold |
| v1.0 | 2026-10-30 | APPROVED — QĐ 44 (Andy Tin #485 "đồng ý duyệt fid 05"), câu 1–4 §6. Câu 5 (Q1–Q3 FID-000) chờ duyệt riêng. Nội dung không đổi so với v0.3 |
| v1.1 | 2026-10-30 | DRAFT — kiểm chéo GPT trước code (CONS-018 v1.1, Andy Tin #493 "thật cẩn thận cross check trước code fid 05"): Q1–Q3 tách thành `BLOCKED_PENDING_Q*` (v1.0 viết như luật; S9 trích nhầm mục FID-000 v0.6 đã hoàn tác — lỗi Claude) · 4 định danh, `image_content_id`, MF8 không gộp đơn vị vật lý · hợp đồng thuật toán ghép + chứng minh · hợp đồng bootstrap · provenance ngưỡng · R@10 tách · giao diện `leak_guard` trỏ `preflight` có sẵn · schema: `independence_cluster_id`, `frame_id` tiền tố miền, `gt_id` kèm cáp · 19 canary mới (D9–D12, S15–S18, ST4–ST7, MF11–12, P9–P12, R4) → 82 · T2, T4, T5a–g, T6 chi tiết · tiền tố mã canary `005.` · câu 6–8. v1.0 vẫn hiệu lực tới khi duyệt. **APPROVED — QĐ 45** (Andy Tin #495 "VẬY TÔI DUYỆT FID 05"), câu 6, 7, 8 theo khuyến nghị; câu 5 chờ |
| v1.2 | 2026-10-30 | DRAFT — làm rõ theo GPT trả lời câu 6–8 (CONS-018 v1.2, Andy Tin #499 "trả lời từ dòng 330"): bootstrap số lần thử cố định, **không rút bù**, báo thử / hợp lệ / bỏ; ngưỡng 5 % mang `tam: true` → `PROVISIONAL` · `report_block` báo ảnh trùng (số khung, số nhóm, danh sách), tách trùng y hệt / gần giống · ghi rõ loại test (canary âm / ca dương / mutation). Không đổi luật đã duyệt. **APPROVED — QĐ 46** (Andy Tin #501 "duyệt FID-005 v1.2"). Biên tập sau duyệt (Tin #503, trước khi gửi GPT kiểm toàn văn): sửa trích dẫn cũ — "CONS-018 v0.3, QĐ 43 (đã huỷ)" → "CONS-018 v1.2, QĐ 44–46" · "2 đợt (đề xuất, chờ duyệt)" → "(QĐ 44)" · ảnh trùng không còn "chờ" (đã QĐ 45 câu 6). Không đổi nội dung |
| v1.3 | 2026-10-30 | DRAFT — theo GPT kiểm **toàn văn** v1.2 (CONS-018 v1.3 §2.8, Andy Tin #505): P0-1 `frame_id` = miền + đường dẫn tương đối, `gt_id` namespace, kiểm trùng khi nạp (D13, D14) · P0-2 cụm thuộc 1 tầng (D16), ảnh trùng xuyên cụm → câu 13 (ST11), model thiếu dự đoán vẫn tính cụm (ST10) · P0-3 `MetricResult` tách `value_status` / `ci_status` + trường bootstrap (ST8, ST9) · P0-4 bảng tên hash, `canonical_pixels` định nghĩa rõ, băm lại ảnh khi nạp (D15, MF13, MF14) · P0-5 ghim môi trường bằng tệp khoá, V0 chưa ghim (R5) · P1 khoá `iou = 0.5` chính thức (S4), Precision / khung sạch khi Q3 chờ, S7 2 tiến trình, phân loại 4 loại test, câu "đủ cho mọi con số" sửa. 93 canary. **APPROVED — QĐ 47** (Andy Tin #507 "ĐỒNG Ý CLAUDE"), câu 13 + 14 |
| v1.3 (cập nhật) | 2026-10-30 | Hệ quả QĐ 50 (FID-000 v0.6 duyệt Q1–Q3, Andy Tin #527): câu 5 §6 xong; D5, S9, S12, T5e hết `BLOCKED_PENDING`; căn cứ FID-000 v0.6. Không đổi luật khác của FID-005 |
| ghi chú | 2026-10-31 | Sửa chữ theo QĐ 55 (Andy "ok hết"), không đổi nội dung đã duyệt: dòng "Bước pipeline" (AIMS §14.0 L3) |
