# ALN-FID-006 — Code đợt 3b: kho, gold, cổng train có dòng dõi + nối bộ chặn rò đợt B
ID: ALN-FID-006 | Version: v1.0 | Status: APPROVED | Date: 2026-10-30
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-006, SRS-CS-009, SRS-CS-011, SRS-P1-003 | Bước pipeline: 5 · J02 (cổng train dùng ở bước 10 · J14)
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/{project,store,gold,split_audit,decide,train_gate}.py` · `src/autoline/leak_guard.py` · `configs/guard_points.yaml` · `tests/`
Dự án: AutoLine (project_id: autoline)
Căn cứ: FID-003 v1.2 (QĐ 41, 48) · FID-005 v1.3 (QĐ 44–47) · FID-013 · [ALN-CONS-019 v0.4](../records/consultations/ALN-CONS-019_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID006.md) · QĐ 42
Mã canary dùng ngoài tài liệu này có tiền tố `006.` (FID-005 dùng lại chữ G, D, P, ST với nghĩa khác).

## 1. Mục tiêu (1–2 câu)
Dựng kho dự án, đường đọc gold duy nhất và **cổng train duy nhất**: không có bằng chứng dòng dõi thì không có ảnh nào vào train. Ảnh gold và mọi dẫn xuất của gold, qua bao nhiêu tầng xử lý, đều bị chặn theo **ảnh gốc** (video gốc LineVue, fold gốc Hydro). FID-003 tạo dòng dõi, FID-006 thực thi dòng dõi. Không đủ bằng chứng ảnh / checkpoint / quyền đọc là sạch → **dừng**, không suy đoán vô tội.

**Mô hình đe doạ (ghi thẳng, GPT P0-10):** FID-006 là lớp thực thi luật **trong ứng dụng**. Chống được: người phát triển gọi nhầm API, cấu hình sai, code AutoLine đi vòng. **Không** chống được: script khác cùng quyền hệ điều hành cố ý mở thẳng thư mục gold; người có quyền quản trị sửa tệp / sổ. Chặn ở mức hệ điều hành (ACL thư mục gold) là việc môi trường, §6 câu 5. `StateLog`, `usage.jsonl` là **phát hiện sửa** (tamper-evident), không phải chống sửa.

## 2. Phạm vi — làm / không làm
**Làm:** 5 module đợt 3b · `train_gate.py` mới · vá 3 lỗ hổng `leak_guard` · nối `train`, `score_gold`, `import_data`, `gold_task` · ma trận canary §5.

**Không làm:** chép `split` LVL (đã có `autoline.split.hydro`; LineVue thuộc FID-002) · `score_mask` (hoãn tới khi có đầu ra mask; FID-000 chỉ box) · code train (đợt 3d) · đợt 3c · sửa FID-001 · viết lại `provenance` / `manifest` (gọi FID-005).

**Phụ thuộc:** FID-005 **đợt 3a-2** xong trước (`manifest`, `provenance` tầng `LINEAGE_VERIFIED`); `gold.read_for_scoring` dùng `score` đợt 3a-1. FID-003 v1.2 đã APPROVED (QĐ 48) → schema dẫn xuất khoá; cổng train vẫn chưa bật thật tới khi code FID-003 + FID-005 3a-2 xong và có code train (3d).

**Ranh giới 3 FID (GPT §9):** FID-003 tạo dẫn xuất + khai dòng dõi · FID-005 xác minh schema, manifest, provenance, dữ liệu · FID-006 thực thi quyền dùng, chặn rò dòng dõi / fold, cấp + đổi vé train. Không module nào tuyên bố thay module khác.

**Thứ tự làm** (v0.6 theo GPT §7 — primitive trước, cổng sau): (1) chốt hợp đồng chung FID-003 / 005 / 006 · (2) `store` tối thiểu + `StateLog` (ghi nguyên tử, số thứ tự, chuỗi hash) · (3) vá H1–H3 + `lineage.resolve` · (4) `gold` (freeze, chiến dịch, log) · (5) `train_gate` + sổ vé + `redeem` + phiên + bộ nạp băm khi đọc · (6) nối điểm vào + mutation · (7) `project`, `decide`, `split_audit`. Test hợp đồng `GatePass` viết trước được; code chờ primitive. Test đỏ viết trước, expected tính tay (QĐ 42).

## 3. Cách làm (đầu vào → xử lý → đầu ra; lệnh / model / cấu hình)
Nguồn: `D:\LineVue_Label\src\lvl\` @ tag `lvl-v1.5-final`, chỉ đọc.

### 3.1 Module chép (đọc code 2026-10-30)
| Module | Việc thật | Chép | Sửa bắt buộc |
|---|---|---|---|
| `project` | validator khai báo dự án | `validate_project` + bản dựng tay | bỏ `_validate_bench` (đề bài cũ); khớp `autoline.project.yaml`, FID-007 |
| `store` | `ProjectStore`, cô lập dự án, `StateLog` chuỗi hash | chép, sửa | gold chỉ qua `autoline.gold` · đường dẫn **resolve trước khi kiểm**, chặn `..`, symlink, **junction / reparse point Windows**, hard link thoát vùng; kiểm **danh tính tệp trên handle đã mở** (volume serial + file ID), không chỉ chuỗi đường dẫn · `StateLog` mỗi sự kiện có số thứ tự tăng, hash sự kiện trước, actor, thời điểm, hash nội dung; ghi nguyên tử; phát hiện xoá / đảo / quay lui. **Giới hạn ghi rõ:** người có quyền sửa cả tệp có thể tính lại cả chuỗi; muốn phát hiện viết lại toàn bộ phải có mốc ngoài (chưa làm) |
| `gold` | `import_coco`, `freeze`, `check_provenance`, `read_for_scoring` | theo QĐ 25: bỏ phần holdout Hydro | tách `freeze` · `verify_frozen` · `preflight_score` · `read_for_scoring` · `record_access` · `close_campaign` · **`freeze` khoá cả**: ảnh + hash · nhãn + hash · taxonomy + chính sách vẽ (FID-007 T12a) · ánh xạ lớp · `muc` · khung UNKNOWN / loại + lý do · dòng dõi nhãn; đổi một thứ = phiên bản mới · nguồn nhãn 5 loại (`human_created` · `human_corrected_model_draft` · `model_draft` · `imported_external` · `unknown_origin`); gold độc lập chỉ nhận `human_created` **có bằng chứng tối thiểu**: mã task CVAT · lịch sử gán (actor, thời điểm) · phiên bản nhãn · snapshot task lúc tạo có 0 annotation (`check_gold_task`, R29) · hash ảnh lúc gán · taxonomy + chính sách vẽ. Thiếu bằng chứng → `unknown_origin`, **không tự nâng**. `freeze` chỉ khoá nội dung + ngữ nghĩa, **không cấp quyền đọc** (quyền đọc do chiến dịch) |
| `gold` — holdout khách | chiến dịch chấm | mới | đọc qua **chiến dịch đã đăng ký** (`scoring_campaign_id`) khoá checkpoint · prompt · cấu hình tiền xử lý (gồm **tiền xử lý gold của FID-003 v1.2**: `transformation_id`, mask model revision, prompt hash, màu nền, hợp đồng ghi tệp) · taxonomy · cấu hình chấm · gold hash; **ghi log trước khi trả dữ liệu**, ghi log hỏng → không trả; quy tắc đọc một lần: §6 câu 6. Hydro k-fold đọc nhiều lần là thiết kế (QĐ 15, 26), không áp. **Chiến dịch gắn (GPT P0-8):** `checkpoint_file_sha256` (băm **tệp checkpoint thật được nạp**, không lấy từ cấu hình) · dòng dõi checkpoint · sha manifest train · sha tệp chia fold train · sha bản ghi chọn model (R26) · prompt hash · sha cấu hình tiền xử lý · taxonomy · chính sách vẽ · sha cấu hình chấm · sha manifest gold · `campaign_id`. **Trạng thái chiến dịch:** OPEN → CLOSED / INTERRUPTED; INTERRUPTED không tự mở lại |
| `split_audit` | 3 tầng vai ảnh bình thường, dHash toàn khung | **chỉ** `assign`, `roles_hash`, `permission` | **không chép** phần dHash, `SPLIT_UNVERIFIED` (FID-013 cấm dựa vào dHash toàn khung) |
| `decide` | ghi quyết định người, không tự quyết | nguyên tệp | `StateLog`, lớp < ~30 vết "chưa đủ kết luận" |

### 3.2 Lỗ hổng `leak_guard` hiện có (đọc `src/autoline/leak_guard.py`, V0)
| # | Lỗ hổng | Hậu quả | Vá |
|---|---|---|---|
| H1 | `_root` dừng ở bản ghi không có `parent_image_id` rồi tin `source_video` của nó; chỉ kiểm parent **tồn tại** | Dẫn xuất gold **bỏ trống parent** hoặc **khai parent là ảnh sạch khác** là qua | Manifest `derived`: mọi bản ghi bắt buộc có **đúng 1** parent (khai nhiều → từ chối); parent xác minh bằng **ID + `source_sha256` khớp tệp parent thật**; `mask_source_image_id = parent_image_id`; **xác minh cạnh bằng dựng lại** theo **nội dung** mục `transformation_id` trong danh mục: phải ra đúng `output_sha256` (FID-003 v1.2 §3.5b, T7); cạnh không xác minh được → INCONCLUSIVE R20. Dựng lại khớp **không đủ** khi 2 ảnh gốc trùng pixel → ID + `source_sha256` quyết; trùng giữa 2 video đã bị R21 chặn |
| H2 | Guard chỉ đọc manifest, không so nội dung | Chép ảnh gold đổi tên, hoặc đổi tệp sau khi lập manifest, là qua | 3 tầng: sha tệp · sha pixel (`canonical_pixels`) · dòng dõi. So với `gold_protected`. Crop / resize / tô nền chỉ bắt bằng dòng dõi; **không trùng hash ≠ không phải dẫn xuất gold** |
| H3 | `preflight("train")` không biết fold | Hydro không có video gold riêng: ảnh **fold đang chấm** lọt train là qua | Thêm `check_fold`: đối chiếu `split_hydro_lock.json` + cờ `drop`, **trên ảnh gốc qua `_root`** — FID-003 bắt mọi ảnh Hydro train là dẫn xuất, đọc khung của bản ghi dẫn xuất thì mọi ảnh lọt |

Ghi chú: R20 cũng cần sổ `gold_protected`. Ảnh gốc Hydro không ở `gold_videos`; bảo vệ Hydro là theo fold (H3). Sổ gold = `configs/gold_registry.yaml` (đã có từ FID-013 A1, `schema_version: 1`, sha ghi vào mỗi `guard_report`; đổi phải Andy duyệt) — giữ làm nguồn duy nhất, thêm danh sách ảnh gốc gold + sha.

**Hàm dòng dõi duy nhất (v0.6, GPT P0-9, P0-10):**
- `verify_edge(parent, mask, transformation, output)` → `RECONSTRUCTION_VERIFIED` hoặc `RECONSTRUCTION_INCONCLUSIVE` + **mã nguyên nhân** (thiếu trường · thiếu mask · thiếu mục danh mục · `mask_source_image_id` ≠ parent · hash cha lệch · dựng lại lệch byte · dựng lại lệch pixel · môi trường khác tệp khoá). Kiểm **cùng lúc** ảnh parent, artefact mask, mục `transformation_id` (theo nội dung), ảnh ra.
- `lineage.resolve(record)` → `root_set` · `effective_role` · `effective_fold` · `effective_permission`, tính từ dòng dõi đã xác minh + sổ gold + tệp chia khoá. **Mọi module gọi hàm này**, không tự tính. Không truy được gốc / nhiều gốc → INCONCLUSIVE, không chọn gốc "có vẻ sạch". Gốc gold / fold chấm / `drop` / quyền hạn chế → con giữ nguyên, không tự nâng.
- Kết quả cạnh khác với trạng thái RPT-007; không dùng `LINEAGE_VERIFIED` (FID-005) để ngầm nói mọi cạnh đã dựng lại.
H1 đã kiểm V0: `leak_guard._root` (dòng 105–116) dừng ở bản ghi không có `parent_image_id` rồi tin `source_video` của nó.

### 3.3 Cổng train `src/autoline/train_gate.py` (mới)
`guarded_train(manifest, fold, lock, out_dir) → GatePass`, khai ở `guard_points.yaml`:
1. `kiem_sha(lock)`, sai → dừng. `fold` phải có trong tệp khoá; tệp khoá và manifest cùng sha dữ liệu nguồn.
2. `preflight("train", manifest=…, split=lock, eval_fold=fold)`: R20, R31, R25, R18, fold. Fold kiểm theo **gốc** của mọi bản ghi (qua `lineage.resolve`): gốc train ∩ gốc fold chấm = ∅ · gốc train ∩ gốc `drop` = ∅ · **`image_content_id` train ∩ `image_content_id` fold chấm / `drop` = ∅** (bắt ảnh fold chấm chép đổi tên) · `independence_cluster_id` lấy từ tệp chia khoá, không suy từ tên tệp / `source_video`. Không gộp `physical_unit_id` vì trùng pixel.
3. Mọi bản ghi dẫn xuất: đủ trường schema dẫn xuất (dưới) · `status == PASS`, thiếu `status` = FAIL (FID-003 §3.4, T8) · cạnh dòng dõi xác minh bằng dựng lại (H1) · `provenance.verify_lineage` FID-005 đạt `LINEAGE_VERIFIED` · vai trò / `usage` / fold **tính lại từ tổ tiên + tệp chia khoá**, trường ghi sẵn trong manifest không được tin. **PASS của FID-003 chỉ nói mask đạt chất lượng, không cấp quyền dùng**; dẫn xuất có tổ tiên gold luôn bị chặn train, kể cả PASS và dựng lại đúng.
4. Băm lại toàn bộ tệp trong manifest (**ảnh chụp lúc kiểm trước**), lệch → dừng (ghi thời gian, T7). Đường dẫn resolve, symlink / junction thoát vùng → dừng.
5. **Quyết định `TRAIN_ELIGIBLE`** (v0.6, GPT P0-3) — kết quả nội bộ của cổng, không phải trạng thái RPT-007: chỉ khi **mọi** điều kiện đạt: `LINEAGE_VERIFIED` (FID-005) **là điều kiện cần, không đủ** · `effective_role` không gold · không fold chấm / `drop` · `status == PASS` · quyền dùng cho train · chính sách nhãn khớp. Thiếu bằng chứng một điều → không eligible.
6. Phát hành `GatePass` (v0.6, GPT P0-4): mã vé · `project_id` · `dataset_id` + phiên bản · mục đích `train` · `entrypoint_id` · sha manifest · sha tệp khoá · fold · danh sách (ID, sha byte) · `taxonomy_version` · `annotation_policy_version` · phiên bản luật quyền dùng · phiên bản schema provenance · `guard_version` · sha tệp khoá môi trường (FID-005 v1.3) · `issued_by` · `issued_at`. **Ghi vé vào sổ `StateLog`** (cần `store` xong trước).
7. **Phạm vi vé (v0.6, GPT P0-5):** 1 vé = **1 lượt train**. `redeem` mở **1 phiên**; nhiều worker đọc trong cùng phiên được; **2 lượt / 2 tiến trình redeem cùng vé → chỉ 1 được** (ghi nguyên tử vào sổ). Crash sau `redeem` → phiên INTERRUPTED, vé **không tự cấp lại**. Worker đọc lại cùng batch trong cùng phiên: được, mỗi lần đọc vẫn băm. **Resume** = phiên mới + vé mới theo dòng dõi checkpoint, không dùng lại vé cũ.
8. **Code train không tin đối tượng `GatePass`**: gọi `train_gate.redeem(pass)` → đối chiếu sổ vé (vé tự tạo / bị sửa / sai mục đích / sai fold / sai dự án / manifest đã đổi / đã dùng → từ chối), rồi nhận bộ nạp dữ liệu **băm khi đọc**: mở tệp một lần, **kiểm danh tính tệp trên handle**, đọc bytes, băm **chính bytes đó**, so sha trong vé, **rồi giải mã chính bytes đó** (không mở lại đường dẫn lần hai — TOCTOU). Lệch → huỷ phiên, không phát hành kết quả train, log worker + batch đã giải phóng.
9. Không có cờ bỏ qua (QĐ 30). Report ghi cả khi dừng. Lỗi nội bộ (I/O, cấu hình) ghi `FAILED_INTERNAL`, **không** quy thành R20. Mỗi từ chối ghi **mã nguyên nhân riêng** (thiếu bằng chứng ≠ dựng lại lệch ≠ vi phạm R) — kết quả cuối giống nhau: không vào train.

**Danh mục điểm vào (`guard_points.yaml`, mỗi điểm một mutation test):**
| Điểm vào | Kiểm soát | Có code chưa |
|---|---|---|
| CLI train · API train Python | `redeem(GatePass)` + băm khi đọc | chưa (3d) |
| resume train | `redeem` lại + dòng dõi checkpoint | chưa (3d) |
| `import_data` | manifest + provenance + `usage` | có (`leak_guard` A1), nối ở FID này |
| tạo dẫn xuất (FID-003, `prep`): hàm Python · CLI · chạy lô · chạy lại sau crash · nạp lại đầu ra · dựng lại manifest | ghi dòng dõi, giữ `usage` của gốc; ghi thẳng vào `data/derived` không qua điểm này → manifest chính thức không nhận | chưa (FID-003) |
| nạp cache / artefact | provenance + dòng dõi + hash | chưa |
| `score_gold` · `gold_task` | chiến dịch + preflight + log trước | nối ở FID này |
| xuất / chép ảnh | không xoá dòng dõi, `usage` | chưa |
Điểm vào mới **bắt buộc đăng ký** trước khi dùng. Mỗi mục `guard_points.yaml` có schema: `id` · loại (CLI / API / lô / nạp lại) · hàm hoặc lệnh · người chịu trách nhiệm · hợp đồng guard · test mutation · trạng thái. `test_guard_wiring` đỏ khi có hàm đọc ảnh / nhãn không qua điểm đã đăng ký: **quét import AST + theo dõi lúc chạy** (vá tạm `open` / `PIL.Image.open` trong tiến trình test để bắt mọi lần đọc ảnh) + chạy thật từng điểm. **Giới hạn:** quét + theo dõi chỉ bắt đường đi qua tiến trình test; không chứng minh không tồn tại mọi đường khác. Notebook / script tay: không có quyền bỏ qua; ngoài mô hình đe doạ nếu cố ý (§1).

**Schema dẫn xuất = FID-003 v1.2 §3.5 + §3.5b** (một nguồn duy nhất, FID-006 **không** liệt kê lại trường để khỏi lệch; tên hash theo FID-005 v1.3 §3.1; lập bằng `write_manifest(kind="derived", parent=…)`). Thiếu trường → INCONCLUSIVE R20. FID-003 §3.5b bảo đảm phía tạo: 1 parent · mask là artefact gắn đúng parent · dựng lại tất định trong môi trường khoá · hợp đồng ghi tệp · danh mục phép biến đổi bất biến · vai trò kế thừa từ gốc.

### 3.4 Trạng thái sau FID này
FID-006 **chưa làm R20 thành ENFORCED**: FID-013 đòi "gọi ở mọi điểm vào" mà code train chưa có. Dùng thang RPT-007 đã duyệt (không đặt trạng thái mới): sau FID-006, R20, R31, R25, R18 vẫn `IMPLEMENTED_UNWIRED`, ghi chú "đã nối `train_gate`, chờ code train". Không tuyên bố ENFORCED / VERIFIED từ test dựng tay hay hàm train giả.

**Điều kiện ENFORCED riêng** (thêm vào 6 điều FID-013):
- **R20:** cạnh dòng dõi xác minh · mọi phép biến đổi giữ dòng dõi · mọi điểm vào train qua `redeem` · vé không giả / không dùng lại sai · băm khi đọc · mutation từng điểm vào đỏ.
- **R23** (chặn ở `score_gold`, không ở `GatePass`): dòng dõi checkpoint truy được (`model_status`) · không nhiễm do chọn model (R26 `check_selection`) · kiểm checkpoint thật được nạp, không trường khai trong cấu hình.
- **R27:** mọi lần đọc gold có log · log ghi trước khi trả dữ liệu · chiến dịch + `image_id` truy được · phát hiện xoá / quay lui log trong mô hình đe doạ đã nêu.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy; số + đơn vị đếm)
| # | Phục vụ | Tiêu chí | Đo |
|---|---|---|---|
| T1 | truy nguồn | 5 / 5 module: bảng nguồn · sha · hàm chép / sửa / bỏ (như FID-005 T1) | sổ |
| T2 | chặn đúng | **100 % canary loại ENFORCEMENT (§5) đỏ đúng mã + đúng mã nguyên nhân**; lỗi nội bộ phải ra `FAILED_INTERNAL`, không giả làm R20. Mỗi canary ghi guard · trạng thái · đối tượng · đích mutation. Ca **KNOWN_LIMITATION** (L17) **không thuộc mẫu số T2**, nhưng **in đỏ riêng trong report**; không dùng xfail để CI xanh im lặng | ma trận |
| T3 | không chặn nhầm | ca **POSITIVE** PASS: L16, F6, P1–P3 (ảnh train sạch, dòng dõi hợp lệ, quyền hợp lệ, đúng fold, bộ nạp đọc đúng bytes) | test |
| T4 | canary có tác dụng | mutation **mỗi điểm vào trong danh mục** + từng check → test đỏ | như FID-013 |
| T5 | dữ liệu thật | **T5a** LineVue 2.241 ảnh · **T5b** 420 ảnh gold (`ni_09`, `ni_14`) bị chặn · **T5c** 39 ảnh `old_defect_folder` cách ly (QĐ 30) bị chặn · **T5d** ảnh LineVue còn lại: báo **3 tập** `eligible` / `rejected` / `inconclusive`, mỗi ảnh ID + sha + lý do. 2.241 là kho đầu vào, **không** phải 2.241 ảnh được train; qua cổng ≠ tự vào train (nhãn, tệp chia, chất lượng vẫn phải đạt) · **T5e** Hydro 4.798 khung đối chiếu tệp khoá · **T5f** mỗi fold: 0 khung chấm, 0 `drop` trong train, **kể cả qua dẫn xuất** · **T5g** mọi số truy về sha manifest. Không chấp nhận chỉ tổng số. (v0.3 ghi "7.039 ảnh LineVue" là sai: 7.039 = 2.241 LineVue + 4.798 Hydro) | `leak_guard_inventory` |
| T6 | gold | đọc gold ghi đủ `usage.jsonl`; log ghi trước khi trả dữ liệu; ghi log hỏng → không trả; holdout khách theo quy tắc §6 câu 6 | test |
| T7 | chi phí | đo thời gian băm lại trên dữ liệu thật (LineVue 2.241 ảnh, Hydro 4.798 ảnh), ghi số. Chậm thì cache sha + mtime / cỡ trước, **không bỏ kiểm nội dung** | đo |

Thiếu dữ liệu thật → T5, T7 `SKIPPED_NO_DATA`, FID-006 không được ghi DONE (như FID-005).

**Việc tiếp theo kết quả:** canary xanh khi phá → thêm check, không bỏ canary · T5 lệch số → dừng, tra manifest · chặn nhầm ảnh sạch → sửa, không thêm cờ bỏ qua.

## 5. Test / phép đo (test nào, phá thử nào, ghi kết quả vào ALN-RECORD nào)
**Loại ca (v0.6, GPT §6 A):** **ENFORCEMENT** (cố ý vi phạm → phải đỏ đúng mã) — mặc định · **POSITIVE** (phải PASS): L16, F6, P1–P3 · **NEGATIVE quyền dùng** (phải từ chối): P4, P5 · **KNOWN_LIMITATION** (chưa chặn được, in đỏ riêng, ngoài mẫu số T2): L17 · **MUTATION**: W1, W13 + T4.

**R20 dòng dõi dẫn xuất (`tests/test_train_gate.py`):**
| Mã | Cố ý đưa vào train | Kết quả bắt buộc |
|---|---|---|
| L1 | ảnh gốc `new_inspection_09` | R20 |
| L2 | crop của ảnh `_14`, parent đúng | R20 |
| L3 | dẫn xuất 3 tầng: gold → crop → tô nền | R20 |
| L4 | dẫn xuất gold khai `source_video` sạch, parent đúng | R20: không tin khai |
| L5 | dẫn xuất gold **bỏ trống parent** (H1) | INCONCLUSIVE R20 |
| L6 | parent không có trong manifest cha | INCONCLUSIVE R20 |
| L7 | vòng parent A → B → A | INCONCLUSIVE R20 |
| L8 | manifest cha: (a) hash lệch · (b) bị thay bằng manifest khác hợp lệ · (c) nguyên nhưng **tệp ảnh cha** đã đổi · (d) artefact mask / mục phép biến đổi đổi · (e) manifest + artefact cùng đổi | mỗi ca một mã nguyên nhân; **không ca nào PASS** |
| L9 | sửa bản ghi manifest | EVID |
| L10 | ảnh gốc không có `source_video` | INCONCLUSIVE R20 |
| L11 | nhãn giả trên dẫn xuất gold | R31 |
| L12 | dẫn xuất từ `old_old_defect_folder` | R18 |
| L13 | nhãn nguồn bị cấm trên dẫn xuất | R25 |
| L14 | ảnh gold chép đổi tên, cùng pixel (H2) | R20 |
| L15 | đổi tệp sau khi lập manifest (H2) | dừng ở bước 3 |
| L16 | đối chứng: dẫn xuất tô nền của ảnh train sạch | **PASS** |
| L17 | ảnh gold lưu lại nén có mất (sha, pixel khác nhẹ) | **KNOWN_LIMITATION: hiện LỌT** — test chạy, kết quả in đỏ riêng trong report, ngoài mẫu số T2; không tuyên bố bộ chặn rò hoàn chỉnh; đổi thành ENFORCEMENT khi có cách chặn họ R08 |
| L18 | dẫn xuất sạch nhưng `status` REVIEW / FAIL / **thiếu** (FID-003 §3.4) | từ chối |
| L19 | dẫn xuất thiếu trường schema / thiếu mục `transformation_id` | INCONCLUSIVE R20, mã **thiếu bằng chứng** |
| L20 | dẫn xuất gold **khai parent là ảnh sạch khác** (GPT P0-1) | dựng lại không ra `output_sha256` → INCONCLUSIVE R20, mã **dựng lại lệch** |
| L21 | bản ghi khai 2 parent (1 sạch, 1 gold) | từ chối: schema chỉ 1 parent |
| L22 | vòng parent dài 3 nút A → B → C → A | INCONCLUSIVE R20 |
| L23 | gold lưu lại PNG mức nén khác / bỏ metadata (byte khác, **pixel giống hệt**) | R20 (sha pixel `canonical_pixels`) |
| L24 | dẫn xuất gold khai parent là ảnh sạch **trùng pixel** với ảnh gold | ID + `source_sha256` quyết; nếu 2 ảnh ở 2 video → R21 chặn trước |
| L25 | `transformation_id` có trong danh mục nhưng nội dung cấu hình đã sửa | INCONCLUSIVE R20 (dựng lại theo nội dung, hash lệch) |
| L26 | `mask_source_image_id` ≠ `parent_image_id` | INCONCLUSIVE R20 |
| L27 | đổi mask, giữ nguyên ảnh parent | `verify_edge` lệch → INCONCLUSIVE |
| L28 | đổi phiên bản bộ xử lý / cấu hình phép biến đổi mà giữ `transformation_id` | lệch nội dung mục → INCONCLUSIVE |
| L29 | thiếu tệp mask | `RECONSTRUCTION_INCONCLUSIVE` |
| L30 | ảnh fold chấm chép đổi tên (`frame_id` mới, `image_content_id` cũ) vào train | R01 (giao `image_content_id`) |
| L31 | dẫn xuất có 2 gốc / gốc không truy được | INCONCLUSIVE, không chọn gốc "sạch" |

**POSITIVE — phải PASS** (T3; ảnh sạch, dòng dõi hợp lệ, quyền hợp lệ, đúng fold, bộ nạp đọc đúng bytes):
| Mã | Đưa vào | Kết quả |
|---|---|---|
| P1 | ảnh train sạch gốc | PASS |
| P2 | ảnh train sạch đã tô nền | PASS |
| P3 | ảnh train sạch qua 2 tầng dẫn xuất | PASS |

**NEGATIVE quyền dùng — phải từ chối** (v0.4 xếp nhầm vào "đối chứng PASS"; "không phát hiện vi phạm ≠ được dùng"):
| Mã | Đưa vào | Kết quả |
|---|---|---|
| P4 | ảnh `diagnostic_only` | từ chối, không tự vào train |
| P5 | ảnh sạch nhưng provenance thiếu | từ chối, không PASS |

**Fold + nối dây:**
| Mã | Phá gì | Kết quả bắt buộc |
|---|---|---|
| F1 | ảnh fold chấm trong train (H3) | R01 |
| F2 | khung `drop_f<k>` trong train | R05 |
| F3 | khung `UNKNOWN_OR_UNOBSERVABLE` vào tập âm | R36 |
| F4 | sửa 1 dòng tệp khoá | dừng, sha lệch |
| F5 | train Hydro không có tệp khoá | INCONCLUSIVE |
| F6 | đối chứng: train đúng fold | **PASS** |
| F7 | dẫn xuất (tô nền) của khung fold chấm | R01 — fold đọc từ ảnh gốc |
| F8 | dẫn xuất của khung `drop_f<k>` | R05 |
| W1 | bỏ `preflight` khỏi `guarded_train` | `test_guard_wiring` đỏ |
| W2 | guard lỗi | hàm train giả **không chạy** |
| W3 | gọi train không có `GatePass` | từ chối |
| W4 | tìm cờ bỏ qua trong code | 0 |
| W5 | guard dừng | report vẫn ghi |
| W6 | sửa ảnh sau khi cấp vé, trước khi train đọc | băm khi đọc lệch → dừng |
| W7 | đổi symlink / junction sau preflight | dừng — kiểm **danh tính tệp trên handle đã mở**, không resolve đường dẫn lần hai |
| W8 | đổi manifest sau khi cấp vé | `redeem` từ chối |
| W9 | `GatePass` tự tạo (không có trong sổ vé) | `redeem` từ chối |
| W10 | `GatePass` bị sửa danh sách ảnh | từ chối |
| W11 | vé fold 1 dùng cho fold 2 · vé `train` dùng cho mục đích khác | từ chối |
| W12 | vé đã dùng, dùng lại | từ chối |
| W13 | mutation: bỏ guard ở **từng** điểm vào trong danh mục §3.3 | test điểm đó đỏ |
| W14 | lỗi I/O / cấu hình trong guard | `FAILED_INTERNAL`, không quy thành R20 |
| W15 | ảnh ghi thẳng vào `data/derived` không qua điểm vào đăng ký | manifest chính thức không nhận; cổng train từ chối |
| W16 | manifest ghi sẵn `usage: development` / fold khác cho dẫn xuất gold / fold chấm | cổng tính lại từ tổ tiên → từ chối |
| W17 | 2 tiến trình `redeem` cùng vé đồng thời | đúng 1 phiên được nhận |
| W18 | crash ngay sau `redeem` | phiên INTERRUPTED, vé không tự cấp lại |
| W19 | resume với checkpoint không có dòng dõi | từ chối |
| W20 | vé của dự án khác / `entrypoint_id` khác / phiên bản luật khác | từ chối |
| W21 | bộ nạp băm tệp rồi mở lại đường dẫn để giải mã (mutation) | test đỏ: phải giải mã chính bytes đã băm |
| F9 | `fold` không có trong tệp khoá · tệp khoá khác sha dữ liệu manifest | INCONCLUSIVE |

**Module:**
| Mã | Module | Phá gì | Kết quả bắt buộc |
|---|---|---|---|
| ST1 | `store` | ghi / đọc thẳng `gold/` | `IsolationError` |
| ST2 | `store` | đường dẫn ngoài dự án | `IsolationError` |
| ST3 | `store` | tệp của dự án khác | `IsolationError` |
| ST4 | `store` | sửa 1 dòng sổ trạng thái | chuỗi hash gãy, dừng |
| ST5 | `store` | `..` · symlink · **junction Windows** · hard link thoát vùng | `IsolationError` |
| ST6 | `store` | xoá sự kiện cuối / giữa · đảo thứ tự · quay về bản cũ | phát hiện, dừng |
| G1 | `gold` | `freeze` đè phiên bản đã có | từ chối |
| G2 | `gold` | thiếu provenance | không đóng băng |
| G3 | `gold` | nguồn nhãn không phải `human_created` có bằng chứng (R29) | không đóng băng như gold độc lập |
| G4 | `gold` | đọc gold không qua `read_for_scoring` | từ chối |
| G5a | `gold` | checkpoint nhiễm dữ liệu train gold | R23 |
| G5b | `gold` | checkpoint được chọn trên gold | R26 (mã riêng, không gộp R23) |
| G5c | `gold` | checkpoint dòng dõi không rõ | R23 `UNKNOWN_PROVENANCE` |
| G5d | `gold` | cấu hình khai checkpoint A, tệp nạp thật là B | từ chối: băm tệp thật được nạp |
| G6 | `gold` | sửa sổ `usage.jsonl` · xoá cả tệp · quay về bản cũ | từ chối (R27) |
| G7 | `gold` | sửa nhãn / ánh xạ lớp / taxonomy mà ảnh không đổi | `verify_frozen` lệch → phải phiên bản mới |
| G8 | `gold` | ghi log thất bại | không trả dữ liệu |
| G9 | `gold` | đổi cấu hình chiến dịch sau khi đọc | chiến dịch mất hiệu lực |
| G10 | `gold` | nhãn khai `human_created` nhưng thiếu bằng chứng (task, lịch sử, snapshot 0 annotation) | `unknown_origin`, không đóng băng như gold độc lập |
| G11 | `gold` | chiến dịch INTERRUPTED tự mở lại | từ chối |
| G12 | `gold` | `freeze` xong rồi đọc không qua chiến dịch | từ chối (`freeze` không cấp quyền đọc) |
| ST7 | `store` | hard link / junction trỏ cùng tệp, đường dẫn khác | danh tính tệp (volume + file ID) bắt được |
| PJ1 | `project` | lớp ngoài 7 lớp, `class_id` trùng | `ProjectError` |
| PJ2 | `project` | thiếu taxonomy / policy version · đường dẫn ngoài root | `ProjectError` |
| D1 | `decide` | thiếu người / lý do | `DecisionError` |
| D2 | `decide` | gold hash không khớp | `DecisionError` |
| D3 | `decide` | sửa quyết định cũ thay vì ghi quyết định thay thế | từ chối (chỉ thêm) |

Kết quả ghi backlog ALN-042, ALN-047, RPT-007 §3f.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
**Ý kiến đã đưa vào — vòng 1** (CONS-019 v0.2; Copilot, Grok, GPT phản biện v0.2):
| Ý | Copilot | Grok | GPT | Claude kiểm | Vào đâu |
|---|---|---|---|---|---|
| `GatePass` là đường duy nhất vào train | ✓ | ✓ | ✓ | | §3.3 |
| **`GatePass` có thể tự tạo → vé giả; sổ vé + `redeem`** | | | ✓ | đúng | §3.3 bước 5–6, W9–W12 |
| Vá H1–H3, không nới | ✓ | ✓ | ✓ | H1 V0 `_root` | §3.2 |
| **Parent khai giả là ảnh sạch → xác minh cạnh bằng dựng lại; 1 parent** | | | ✓ | `_root` chỉ kiểm tồn tại | H1, L20–L22 |
| **TOCTOU: đổi tệp sau khi cấp vé → băm khi đọc** | | | ✓ | v0.3 chưa xử lý | §3.3 bước 6, W6–W8 |
| **Danh mục mọi điểm vào + mutation từng điểm** | | | ✓ | nhiều điểm chưa có code | §3.3, W13, T4 |
| **Mô hình đe doạ ghi thẳng** | | | ✓ | đúng | §1, §6 câu 5 |
| Chiến dịch gold cho holdout khách, log ghi trước | | | ✓ | Hydro k-fold không áp | §3.1, G8, G9, §6 câu 6 |
| `freeze` khoá cả nhãn + ngữ nghĩa; nguồn nhãn 5 loại | | | ✓ | | §3.1, G3, G7 |
| `store` chống thoát vùng Windows; sổ = phát hiện sửa | | | ✓ | máy Windows | §3.1, ST5, ST6 |
| T2 `FAILED_INTERNAL`; T3 đối chứng; T5 tách a–g | | | ✓ | "7.039 ảnh LineVue" sai (lỗi Claude) | §4, W14, P1–P5 |
| Ảnh nén lại | L17 | giới hạn | 3 tầng hash | không chặn được khi chưa có cách R08 | L17, L23 |
| Khai sai `transformation` | phải có | canary | | FID-003 thiếu trường | schema chung, L19 |
| Thang trạng thái chuẩn | thang mới | | thang mới | thang RPT-007 có sẵn | §3.4 + điều kiện ENFORCED riêng |
| Thứ tự làm | | ✓ | cổng | | §2 |
| Băm lại: cache sau, không bỏ kiểm nội dung | | ✓ | | chưa đo | T7 |
| **Fold Hydro theo ảnh gốc qua dòng dõi** | — | — | ✓ | Claude thấy cùng lúc | H3, F7–F9 |
| **Dẫn xuất REVIEW / FAIL bị chặn** | — | — | — | Claude | L18 |
| Gọi `provenance` / `manifest` FID-005; hoãn `score_mask` | | phạm vi | ✓ (schema thống nhất) | | §2, §3.3 |

**Kết quả kiểm chéo GPT FID-006 v0.4 → đưa vào v0.6** (Andy Tin #517; chi tiết CONS-019 v0.4 §2.6; nguyên văn `ALN-CONS-019/gpt_fid006_v04_crosscheck.md`). GPT đọc v0.4, chưa thấy v0.5 (v0.5 đã sửa: L23, tên hash, `mask_source_image_id`, PASS ≠ quyền, vai trò tính lại):
| # | GPT nói | Claude kiểm | Quyết | Sửa ở đâu |
|---|---|---|---|---|
| P0-1 | Tên hash 3 FID chưa thống nhất; đề xuất bộ tên mới | Đã thống nhất ở FID-005 v1.3 §3.1 + FID-003 v1.2 (`source_sha256` = byte tệp parent, `output_image_content_id`…); giữ tên đó | Nhận ý, giữ tên FID-005 | §3.3 schema · L27, L28 |
| P0-2 | "Dựng lại cạnh" thiếu kết quả rõ | Đúng | Nhận | `verify_edge` → `RECONSTRUCTION_VERIFIED / INCONCLUSIVE` + mã nguyên nhân · L29 |
| P0-3 | `LINEAGE_VERIFIED` ≠ được train | Đúng | Nhận | §3.3 bước 5 `TRAIN_ELIGIBLE` (quyết định nội bộ, không phải trạng thái RPT-007) |
| P0-4 | Vé thiếu ngữ cảnh (dự án, dataset, taxonomy, luật, môi trường, điểm vào, người cấp) | Đúng | Nhận | §3.3 bước 6 · W20 |
| P0-5 | "Dùng một lần" chưa rõ phạm vi (worker, retry, crash, resume) | Đúng | Nhận | §3.3 bước 7 · W17–W19 |
| P0-6 | H3 so ID chưa đủ: ảnh fold chấm chép đổi tên | Đúng | Nhận | §3.3 bước 2 giao `image_content_id` · L30 |
| P0-7 | `human_created` cần bằng chứng tối thiểu; `freeze` không cấp quyền đọc | Đúng | Nhận | §3.1 `gold` · G10, G12 |
| P0-8 | Chiến dịch phải gắn checkpoint **thật được nạp**, bản ghi chọn model | Đúng | Nhận | §3.1 chiến dịch · G5d |
| P0-9 | Một parent ≠ một đầu vào; kiểm cả mask, mục biến đổi | Đúng | Nhận | `verify_edge` · L27–L29 |
| P0-10 | Một hàm duy nhất tính vai trò / fold / quyền / gốc | Đúng | Nhận | `lineage.resolve` · L31 |
| P0-11 | PASS ≠ quyền train | Đã có ở v0.5 | Giữ | §3.3 bước 3, 5 |
| P0-12 | FID-003 còn DRAFT → không code cứng schema | Đúng | Nhận | §2 phụ thuộc: chỉ adapter + test hợp đồng tới khi FID-003 v1.2 duyệt |
| P1-1…16 | 16 điểm chỉnh (danh tính tệp trên handle · schema `guard_points.yaml` · theo dõi lúc chạy + giới hạn quét · `StateLog` không chống viết lại toàn bộ · trạng thái chiến dịch · L17 không xfail · tách R23 / R26 · T5d 3 tập · thứ tự primitive trước) | Đúng cả; L23 (P1-13) đã sửa ở v0.5 | Nhận | §2, §3.1, §3.3, §4, L17, G5a–d, G11, ST7, W7, W21 |
| §6 A | L17 trong mẫu số T2 mâu thuẫn "100 %" | Đúng | Nhận | 5 loại ca; L17 = KNOWN_LIMITATION |
| §6 B | L19 / L20 gộp 2 loại lỗi | Đúng | Nhận | mã nguyên nhân riêng |
| §6 C | L8 chưa đủ cụ thể | Đúng | Nhận | L8 (a)–(e) |
| §6 D | P4, P5 không phải đối chứng PASS | **Đúng, lỗi Claude v0.4** | Nhận | tách NEGATIVE quyền dùng |
| §6 E | W7 phải kiểm danh tính trên handle | Đúng | Nhận | W7, W21 |

**Lỗi của Claude đã sửa qua các bản:** (a) v0.3 T5 ghi "7.039 ảnh LineVue" — thực tế 7.039 = 2.241 LineVue + 4.798 Hydro (v0.4) · (b) v0.4 L23 "PNG ↔ JPEG không mất" — không thực tế (v0.5) · (c) v0.4 xếp P4, P5 vào "đối chứng phải PASS" dù kết quả là từ chối (v0.6) · (d) v0.4 L17 vừa xfail vừa nằm trong T2 "100 %" (v0.6) · (e) v0.4 liệt kê lại 15 trường schema dẫn xuất → dễ lệch FID-003 (v0.5: chỉ trỏ FID-003).

**Không nhận** (lý do CONS-019 §5): điểm số (Copilot) · thang trạng thái mới (Copilot, GPT) · L17 là canary đỏ · sao chụp toàn bộ dữ liệu mỗi lần train (đắt; băm khi đọc đạt cùng mục đích) · đọc gold Hydro một lần (k-fold là thiết kế).

1. **Không chép `split`, chép `split_audit` một phần, thêm `train_gate`, hoãn `score_mask`?** **Khuyến nghị: duyệt**; khác SO_KE_THUA §A3, sẽ sửa sổ.
2. **Vá H1–H3 trong `leak_guard` (FID-013 đã APPROVED): xác minh cạnh dòng dõi bằng dựng lại, 1 parent, fold theo ảnh gốc?** **Khuyến nghị: duyệt**; thêm chặn, không nới luật.
3. **`GatePass` đủ ngữ cảnh + sổ vé + `redeem` + phạm vi lượt / phiên / worker / resume + bộ nạp giải mã chính bytes đã băm; `TRAIN_ELIGIBLE` cần đủ mọi điều kiện (`LINEAGE_VERIFIED` chỉ là điều kiện cần); `verify_edge` + `lineage.resolve` là nguồn duy nhất; thứ tự `store` / `StateLog` trước vé; FID-003 DRAFT → chỉ adapter?** **Khuyến nghị: duyệt.**
4. **Ma trận canary §5 theo 5 loại ca (L17 = KNOWN_LIMITATION ngoài mẫu số T2) + T1–T7 (T5 tách a–g, T5d 3 tập, thiếu dữ liệu không DONE)?** **Khuyến nghị: duyệt.**
5. **Mô hình đe doạ: FID-006 chống nhầm lẫn / cấu hình sai trong ứng dụng; ACL Windows cho thư mục gold làm chưa?** **Khuyến nghị: chưa làm, ghi giới hạn** (gold LineVue chưa có; làm khi FID-002 khoá gold).
6. **Quy tắc đọc một lần holdout khách (GPT P0-11):** **Khuyến nghị: 1 chiến dịch; mỗi ảnh giải phóng 1 lần; crash → INTERRUPTED, không tự mở lại; chiến dịch mới cần Andy quyết; worker đọc song song trong cùng chiến dịch chỉ nhận ảnh chưa giải phóng.**
7. Rủi ro: băm lại / băm khi đọc tốn thời gian — đo ở T7.
8. Rủi ro: ảnh gold nén lại lọt (L17), giới hạn đã biết, cùng họ R08.
9. Rủi ro: gold LineVue chưa có (FID-002), phần đó test bằng dữ liệu dựng.
10. Rủi ro: dựng lại để xác minh cạnh phụ thuộc FID-003 dựng lại được tất định (FID-003 v1.2 §3.5b); chưa tất định thì cạnh INCONCLUSIVE.

**Kết quả (QĐ 49, Andy Tin #523 "duyệt FID-006"):** câu 1–6 duyệt theo khuyến nghị (câu 5: ACL hoãn, ghi giới hạn · câu 6: 1 chiến dịch, mỗi ảnh giải phóng 1 lần) → v1.0 APPROVED. [Nguồn](../records/source/20261030_andy_aln_qd48_qd49_duyet_fid003_fid006.md)
11. Rủi ro: dựng lại toàn bộ cạnh mỗi lần cấp vé tốn thêm thời gian (tô nền 4.798 ảnh) — đo cùng T7.

Bài học áp dụng: `ALN-REF-008 BH-D3 / M9` · `BH-M7 / M8` · FID-013 6 điều ENFORCED · CA-011.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Bản đầu (Andy Tin #427 "viết ngay") |
| v0.2 | 2026-10-30 | Viết lại sau khi đọc `leak_guard` + code LVL (Andy Tin #435, CA-011): 16 canary R20 dòng dõi · 3 lỗ hổng H1–H3 · `train_gate` + `GatePass` · 11 canary fold + nối dây · 15 canary module · đính chính "ENFORCED" |
| v0.3 | 2026-10-30 | Theo CONS-019 (Copilot, Grok) + đối chiếu FID-003 v1.0, FID-005 v1.0 (Andy Tin #487 "phải trình fid 06 luôn. vì fid 06 liên quan 03"): fold theo ảnh gốc (F7, F8) · chặn dẫn xuất không PASS (L18) · schema dẫn xuất chung FID-003 + `transformation` (L19) · L17 ảnh nén lại = giới hạn ghi nhận · gọi `provenance` / `manifest` FID-005 · hoãn `score_mask` · thang trạng thái RPT-007 · T7 đo băm lại · phụ thuộc FID-005 đợt 3a-2 · thứ tự làm |
| v0.4 | 2026-10-30 | Thêm GPT (CONS-019 v0.2, Andy Tin #489 "phản biện gpt rất giá trị"): mô hình đe doạ · xác minh cạnh dòng dõi bằng dựng lại, 1 parent (L20–L22) · sổ vé + `redeem` (W9–W12) · băm khi đọc chống TOCTOU (W6–W8) · danh mục điểm vào + mutation từng điểm (W13) · `FAILED_INTERNAL` (W14) · chiến dịch gold holdout khách, log trước (G8, G9) · `freeze` khoá ngữ nghĩa, nguồn nhãn 5 loại (G3, G7) · `store` chống thoát vùng Windows, sổ phát hiện sửa (ST5, ST6) · đối chứng P1–P5 · T5 tách a–g (sửa "7.039 ảnh LineVue") · điều kiện ENFORCED riêng R20 / R23 / R27 · 2 câu hỏi mới §6 câu 5, 6 |
| v0.5 | 2026-10-30 | Khớp FID-003 v1.2 + FID-005 v1.3 (Claude rà, Andy Tin #511 "FID 03 và 06 double check lần nữa"; CONS-019 v0.3 §2.5): H1 parent xác minh bằng ID + `source_sha256`, `mask_source_image_id`, dựng lại theo nội dung danh mục phép biến đổi, ca parent trùng pixel · bước 3 tính lại vai trò từ tổ tiên, PASS không cấp quyền, thiếu `status` = FAIL · chiến dịch gold gồm tiền xử lý FID-003 · điểm vào tạo dẫn xuất chi tiết · schema dẫn xuất chỉ trỏ FID-003 (bỏ danh sách 15 trường để khỏi lệch) · L23 sửa (v0.4 ghi "JPEG không mất" — không thực tế) · L24–L26, W15, W16 · tiền tố mã `006.` · căn cứ FID-005 v1.3 |
| v0.6 | 2026-10-30 | Theo GPT kiểm chéo FID-006 v0.4 (CONS-019 v0.4 §2.6, Andy Tin #517 "FID 06 liên quan mật thiết FID 03. CROSS CHECK GPT"): 12 P0 + 16 P1 + 5 lỗi logic test, nhận hết (tên hash giữ theo FID-005) · ranh giới 3 FID · phụ thuộc FID-003 DRAFT → chỉ adapter · thứ tự primitive trước cổng · `verify_edge` + `lineage.resolve` · `TRAIN_ELIGIBLE` · vé đủ ngữ cảnh + phạm vi lượt / phiên / worker / resume · H3 giao `image_content_id` · bằng chứng `human_created` · chiến dịch gắn checkpoint thật + trạng thái · `store` danh tính tệp trên handle, giới hạn chuỗi hash · schema `guard_points.yaml` + theo dõi lúc chạy · 5 loại ca, L17 KNOWN_LIMITATION, P4 / P5 sang NEGATIVE (lỗi v0.4) · L8 (a)–(e), L19 / L20 mã riêng · L27–L31, W17–W21, G5a–d, G10–G12, ST7 · T5d 3 tập · bảng kiểm chéo §6 |
| v1.0 | 2026-10-30 | APPROVED — QĐ 49 (Andy Tin #523 "duyệt FID-006"), câu 1–6 theo khuyến nghị. Nội dung = v0.6; sửa căn cứ / phụ thuộc vì FID-003 v1.2 đã duyệt (QĐ 48) |
| ghi chú | 2026-10-31 | Sửa chữ theo QĐ 55 (Andy "ok hết"), không đổi nội dung đã duyệt: dòng "Bước pipeline" (AIMS §14.0 L3) |
