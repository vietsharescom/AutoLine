# ALN-FID-005 — Code nền đợt 3a: hình học, mask, thước đo FID-000, dữ liệu, manifest, provenance + run_exp không ghi đè
ID: ALN-FID-005 | Version: v0.2 | Status: DRAFT | Date: 2026-10-30
Truy vết: SRS-P1-003, SRS-CS-006, SRS-CS-010, SRS-CS-011, SRS-DATA-015
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/{geometry,masks,score,data,manifest,provenance,prep}.py` · `scripts/run_exp.py` · `tests/`
Dự án: AutoLine (project_id: autoline)

## 1. Mục tiêu (1–2 câu)
Có code nền để **chấm đúng hợp đồng FID-000** và **từ chối dữ liệu, artefact không truy được nguồn**, đủ cho EXP-004 chấm zero-shot trên gold. Mỗi luật có canary; không có canary đỏ khi phá thì chưa tính là xong.

## 2. Phạm vi — làm / không làm
**Làm:** 7 module · `tests/test_score.py` C01–C18 · canary từng module · `run_exp` không ghi đè (N7).

**Không làm:** đợt 3b (FID-006) · 3c, 3d · sửa FID-000 · chuẩn hoá ảnh (FID-003) · `compare()`, `release_gate()` chạy thật khi chưa có ngưỡng chốt (có code + canary, ngưỡng để TẠM theo FID-000).

**Đổi so với SO_KE_THUA §A3 (đọc code LVL @ `src/lvl`, 2026-10-30):**
| Module | Sổ ghi | Thực tế code | Đề nghị |
|---|---|---|---|
| `monitor` | 3a "ghi lượt chạy" | Là safety + drift người–máy Stage 1 / 2, không ghi lượt chạy | **Hoãn sang 3d** |
| `fuse` | 3a | Gộp box bản đồ vào nguồn Qwen; EXP-004 chưa cần | **Hoãn sang 3c** |
| `manifest` | 3a | Gắn tên tệp LineVue + `lvl.split`; có dHash toàn khung (FID-013 cấm dựa vào) | **Chép một phần** |
| `score` | 3a, "IoU thành tham số" | Mặc định IoU 0,3, quét ngưỡng, không có API FID-000 §3 | **Viết API mới**, dùng lại phần lõi |

## 3. Cách làm (đầu vào → xử lý → đầu ra; lệnh / model / cấu hình)
Nguồn: `D:\LineVue_Label\src\lvl\` @ tag `lvl-v1.5-final`, chỉ đọc. Không đường dẫn cứng sang LVL. Thêm `pycocotools`, `scipy` vào danh sách phụ thuộc. Thứ tự: `geometry` → `masks` → `data` → `score` → `manifest` → `provenance` → `prep` → `run_exp`.

| Module | Việc thật | Chép | Sửa bắt buộc |
|---|---|---|---|
| `geometry` | RLE, AABB, OBB, kiểm mask, chuẩn hoá prompt | nguyên tệp | `GEOMETRY_VERSION` đổi `lvl.geometry 1.0` → `autoline.geometry 1.0`, ghi lý do |
| `masks` | decode COCO, IoU, Dice, clDice, OBB | nguyên tệp | import gói mới |
| `data` | `Frame`, `Gt`, `Dataset`, `load_cableinspect` | nguyên tệp | đơn vị = (cáp, `anomaly_id`) gộp 2 mặt; đọc được `hydro_split_v1.csv`, giữ `muc` |
| `score` | hợp đồng FID-000 §3 | `iou`, `nms`, ý ghép Hungarian | **viết mới** `match(iou=0.5)` · `recall_detect_pair/group` · `coverage` · `clean_fp` · `r_at_k` · `bootstrap_ci` · `domain_status` · `release_gate` · `compare` · `report_block`; `leak_guard(split)` gọi `autoline.leak_guard`, không viết lại |
| `manifest` | manifest khách cấp ảnh | `parse_name` · `sha256_file` · `assign_groups` · `physical_units` · `summary` · `build` | **Không chép** `splitter_images`, `train_roles`, `ad_fit_images` (thuộc FID-002); `near_duplicates` không dùng để chặn; thêm kiểm `usage` (AIMS §13.2 D2) |
| `provenance` | `provenance.json`, thiếu trường → từ chối artefact | nguyên tệp | `ontology_version` → `taxonomy_version` + `annotation_policy_version`; bỏ `ontology16_status`; **thêm `licence` vào `COMMON`** (SRS-DATA-015) |
| `prep` | dải từ mask, chia ô, cổng cỡ K5 | nguyên tệp | không đổi hành vi; `cable_mask` lấy theo FID-003 |

**`scripts/run_exp.py` (N7):** đã có `RUN_INFO.json` hoặc `results/` → từ chối, trừ cờ tạo lượt mới rõ ràng; lượt mới ghi riêng, không ghi đè. Giữ hành vi khác (E12).

**Mỗi tệp chép:** danh sách kiểm 5 mục SO_KE_THUA + một dòng mục A (commit, sha256 nguồn). Test LVL chép theo `test_lvl_X.py` → `test_X.py`, viết lại phần dùng v1.5. Test LVL xanh không chứng minh tương đương.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy; số + đơn vị đếm)
| # | Phục vụ | Tiêu chí | Đo |
|---|---|---|---|
| T1 | truy nguồn code | 7 / 7 module qua 5 mục | SO_KE_THUA |
| T2 | thước đúng | **C01–C18 + 5 ca thêm FID-000 §5: 100 % xanh** | `test_score.py` |
| T3 | canary có tác dụng | **100 % canary §5 đỏ đúng mã** khi phá; canary nào phá mà xanh = chưa đạt | mutation như FID-013 |
| T4 | không dính LVL | grep `LineVue_Label`, `projects/linevue`, `lvl`, `mold` trong `src/` + `configs/` = 0, trừ dòng ghi nguồn | `test_no_runtime_lvl.py` |
| T5 | dữ liệu thật | Hydro nạp 4.798 khung, 3.864 box, 193 nhóm; `data` khớp `hydro.py` 6 / 6 | test bỏ qua khi thiếu `data/raw` |
| T6 | không ghi đè | `run_exp` lần 2 → từ chối | test |

**Việc tiếp theo kết quả:** T2 đỏ → sửa `score` theo FID-000, không sửa canary · T3 có canary xanh khi phá → thêm kiểm, không bỏ canary · code LVL lệch FID-000 → theo FID-000.

## 5. Test / phép đo (test nào, phá thử nào, ghi kết quả vào ALN-RECORD nào)
Thước đo: `tests/test_score.py` C01–C18 + Coverage hai loại · lượt không quan sát · P ↔ FP / TP · ghép ưu tiên số cặp · bootstrap (FID-000 §5). Dữ liệu dựng tay, kết quả tính tay.

**Canary module (cố ý phá → phải lỗi đúng mã):**
| Mã | Module | Phá gì | Kết quả bắt buộc |
|---|---|---|---|
| G1 | `geometry` | mask rỗng / nhiều mảnh | `n_parts`, `box_checks` báo đúng, không ra OBB giả |
| G2 | `geometry` | đổi quy ước toạ độ pixel | test OBB đỏ |
| M1 | `masks` | polygon < 3 đỉnh | `MaskError` |
| M2 | `masks` | RLE sai kích thước ảnh | `MaskError` |
| M3 | `masks` | mask rỗng khi tính IoU / Dice | không chia cho 0 |
| D1 | `data` | nhóm tách theo mặt A / B | test đỏ: phải 1 nhóm |
| D2 | `data` | khung trong danh sách không có trong dữ liệu | `KeyError` |
| D3 | `data` | mất `muc` khi đọc | test đỏ |
| S1 | `score` | đổi mặc định IoU sang 0,3 | C07, C08 đỏ |
| S2 | `score` | bật tự gộp box | C18 đỏ |
| S3 | `score` | NMS sau top-K | C17 đỏ |
| S4 | `score` | bootstrap theo khung thay vì cụm | test bootstrap đỏ |
| S5 | `score` | gọi `leak_guard` bị bỏ | C11, C12 đỏ |
| MF1 | `manifest` | tên tệp không nhận dạng | ghi rõ, không gán nhóm im lặng |
| MF2 | `manifest` | sửa 1 byte ảnh | sha lệch manifest → từ chối |
| MF3 | `manifest` | tệp thừa / thiếu so manifest | báo đúng số tệp |
| MF4 | `manifest` | `usage` = `gold` lọt vào `train_candidate` | từ chối |
| MF5 | `manifest` | `usage` ngoài danh sách | từ chối |
| MF6 | `manifest` | 2 khung cách 31 khung | 2 cụm; cách 30 → 1 cụm; `independence_status` đúng |
| MF7 | `manifest` | build lại cùng dữ liệu | cùng kết quả |
| P1 | `provenance` | thiếu từng trường `COMMON` | `ProvenanceError` cho **mỗi** trường |
| P2 | `provenance` | thiếu `licence` | `ProvenanceError` |
| P3 | `provenance` | thiếu `taxonomy_version` / `annotation_policy_version` | `ProvenanceError` |
| P4 | `provenance` | `kind` lạ | `ProvenanceError` |
| P5 | `provenance` | `load(kind=…)` sai loại | `ProvenanceError` |
| P6 | `provenance` | sửa `weights_sha256` trong tệp artefact | sha lệch → từ chối dùng |
| P7 | `provenance` | artefact không có `provenance.json` | từ chối, không dùng cache |
| PR1 | `prep` | mask cáp hỏng, không cờ `allow_degraded` | `PrepError` |
| PR2 | `prep` | có cờ `allow_degraded` | chạy, đếm `degraded` riêng |
| PR3 | `prep` | cỡ thực nhận lệch thiết kế > 5 % | `PrepError` K5 |
| PR4 | `prep` | ô → ảnh → ô | quay về đúng toạ độ |
| R1 | `run_exp` | chạy lại khi đã có kết quả | từ chối, tệp cũ không đổi |

Kết quả ghi backlog ALN-040, SO_KE_THUA.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Duyệt 7 module, hoãn `monitor`, `fuse`, chép một phần `manifest`?** **Khuyến nghị: duyệt**; sửa SO_KE_THUA §A3 theo.
2. **`score` viết mới theo FID-000 thay vì chép?** **Khuyến nghị: duyệt**; số mới không so thẳng với số LVL cũ.
3. **Duyệt ma trận canary §5?** **Khuyến nghị: duyệt.**
4. Rủi ro: FID-000 §3.8 ngưỡng còn TẠM, `release_gate` chỉ chạy thử.
5. Rủi ro: `provenance` thêm trường bắt buộc nên artefact LVL cũ bị từ chối; đó là chủ ý.

Bài học áp dụng: `ALN-REF-008 BH-M2 / M3` · `BH-D3` · FID-013 luật 6 điều ENFORCED · CA-010, CA-011.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Bản đầu (Andy Tin #427 "viết ngay") |
| v0.2 | 2026-10-30 | Viết lại sau khi đọc code LVL + FID-000 (Andy Tin #433, CA-011): thêm C01–C18, ma trận 32 canary; sửa mô tả sai `manifest`, `monitor`, `score`; 7 module; thêm tiêu chí T3, T5 |
