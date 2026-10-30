# ALN-FID-006 — Code đợt 3b: kho, gold, cổng train có dòng dõi + nối bộ chặn rò đợt B
ID: ALN-FID-006 | Version: v0.2 | Status: DRAFT | Date: 2026-10-30
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-006, SRS-CS-009, SRS-CS-011, SRS-P1-003
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/{project,store,gold,split_audit,score_mask,decide,train_gate}.py` · `src/autoline/leak_guard.py` · `configs/guard_points.yaml` · `tests/`
Dự án: AutoLine (project_id: autoline)

## 1. Mục tiêu (1–2 câu)
Dựng kho dự án, đường đọc gold duy nhất và **cổng train duy nhất**: không có bằng chứng dòng dõi thì không có ảnh nào vào train. Ảnh gold và mọi dẫn xuất của gold, qua bao nhiêu tầng xử lý, đều bị chặn theo video gốc.

## 2. Phạm vi — làm / không làm
**Làm:** 6 module đợt 3b · `train_gate.py` mới · vá 3 lỗ hổng `leak_guard` · nối `train`, `score_gold`, `import_data`, `gold_task` · ma trận canary §5.

**Không làm:** chép `split` LVL (đã có `autoline.split.hydro`; LineVue thuộc FID-002) · code train (đợt 3d) · đợt 3c · sửa FID-001.

**Phụ thuộc:** FID-005 xong trước (`score`, `masks`, `manifest`, `provenance`).

## 3. Cách làm (đầu vào → xử lý → đầu ra; lệnh / model / cấu hình)
Nguồn: `D:\LineVue_Label\src\lvl\` @ tag `lvl-v1.5-final`, chỉ đọc.

### 3.1 Module chép (đọc code 2026-10-30)
| Module | Việc thật | Chép | Sửa bắt buộc |
|---|---|---|---|
| `project` | validator khai báo dự án | `validate_project` + bản dựng tay | bỏ `_validate_bench` (đề bài cũ); khớp `autoline.project.yaml`, FID-007 |
| `store` | `ProjectStore`, cô lập dự án, `StateLog` chuỗi hash | nguyên tệp | gold chỉ qua `autoline.gold` |
| `gold` | `import_coco`, `freeze`, `check_provenance`, `read_for_scoring` | theo QĐ 25: bỏ phần holdout Hydro | gọi `preflight("score_gold")`, `usage.jsonl`; thêm taxonomy version + hash (FID-007 T12a) |
| `split_audit` | 3 tầng vai ảnh bình thường, dHash toàn khung | **chỉ** `assign`, `roles_hash`, `permission` | **không chép** phần dHash, `SPLIT_UNVERIFIED` (FID-013 cấm dựa vào dHash toàn khung) |
| `score_mask` | chấm mask | nguyên tệp | LVL mặc định IoU 0,3 → hợp đồng FID-000; dùng `score` mới |
| `decide` | ghi quyết định người, không tự quyết | nguyên tệp | `StateLog`, lớp < ~30 vết "chưa đủ kết luận" |

### 3.2 Lỗ hổng `leak_guard` hiện có (đọc `src/autoline/leak_guard.py`, V0)
| # | Lỗ hổng | Hậu quả | Vá |
|---|---|---|---|
| H1 | `_root` dừng ở bản ghi không có `parent_image_id` rồi tin `source_video` của nó | Dẫn xuất gold **bỏ trống parent, khai video sạch** là qua | Manifest `derived`: mọi bản ghi bắt buộc có parent, thiếu → INCONCLUSIVE R20 |
| H2 | Guard chỉ đọc manifest, không so nội dung | Chép ảnh gold đổi tên, hoặc đổi tệp sau khi lập manifest, là qua | So sha / pixel với `gold_protected`; cổng băm lại tệp thật lúc train |
| H3 | `preflight("train")` không biết fold | Hydro không có video gold riêng: ảnh **fold đang chấm** lọt train là qua | Thêm `check_fold`: đối chiếu `split_hydro_lock.json` + cờ `drop` |

Ghi chú: R20 cũng cần sổ `gold_protected`. Ảnh gốc Hydro không ở `gold_videos`; bảo vệ Hydro là theo fold (H3).

### 3.3 Cổng train `src/autoline/train_gate.py` (mới)
`guarded_train(manifest, fold, lock, out_dir) → GatePass`, khai ở `guard_points.yaml`:
1. `kiem_sha(lock)`, sai → dừng.
2. `preflight("train", manifest=…, split=lock, eval_fold=fold)`: R20, R31, R25, R18, fold.
3. Băm lại toàn bộ tệp trong manifest, lệch → dừng.
4. Trả `GatePass` chứa danh sách ảnh + sha manifest. **Code train chỉ nhận `GatePass`**, không nhận đường dẫn tự do.
5. Không có cờ bỏ qua (QĐ 30). Report ghi cả khi dừng.

Ảnh dẫn xuất FID-003 (tô nền) lập bằng `write_manifest(kind="derived", parent=…)`, mỗi ảnh có `parent_image_id`, `transformation`, `sha256`.

### 3.4 Trạng thái sau FID này
**Sửa so với v0.1:** FID-006 **chưa làm R20 thành ENFORCED**, vì FID-013 đòi "gọi ở mọi điểm vào" mà code train chưa có. Sau FID-006: R20, R31, R25, R18 ở trạng thái `IMPLEMENTED_WIRED_GATE`; thành ENFORCED khi đợt 3d train đi qua `GatePass`. R23, R27 có thể ENFORCED nếu đủ 6 điều ở `score_gold`.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy; số + đơn vị đếm)
| # | Phục vụ | Tiêu chí | Đo |
|---|---|---|---|
| T1 | truy nguồn | 6 / 6 module qua 5 mục SO_KE_THUA | sổ |
| T2 | chặn đúng | **100 % canary §5 đỏ đúng mã R**; lỗi mã khác không tính | ma trận |
| T3 | không chặn nhầm | đối chứng L16, F6 PASS | test |
| T4 | canary có tác dụng | mutation: bỏ từng lệnh gọi / từng check → test đỏ | như FID-013 |
| T5 | dữ liệu thật | 7.039 ảnh LineVue: 420 gold + 39 cách ly bị chặn, train PASS (số EXP đợt A, chạy lại); Hydro: 5 fold, mỗi fold 0 ảnh chấm + 0 `drop` trong train | `leak_guard_inventory` |
| T6 | gold | đọc gold ghi đủ `usage.jsonl`; holdout khách đọc lần 2 → từ chối | test |

**Việc tiếp theo kết quả:** canary xanh khi phá → thêm check, không bỏ canary · T5 lệch số → dừng, tra manifest · chặn nhầm ảnh sạch → sửa, không thêm cờ bỏ qua.

## 5. Test / phép đo (test nào, phá thử nào, ghi kết quả vào ALN-RECORD nào)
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
| L8 | manifest cha bị sửa | EVID |
| L9 | sửa bản ghi manifest | EVID |
| L10 | ảnh gốc không có `source_video` | INCONCLUSIVE R20 |
| L11 | nhãn giả trên dẫn xuất gold | R31 |
| L12 | dẫn xuất từ `old_old_defect_folder` | R18 |
| L13 | nhãn nguồn bị cấm trên dẫn xuất | R25 |
| L14 | ảnh gold chép đổi tên, cùng pixel (H2) | R20 |
| L15 | đổi tệp sau khi lập manifest (H2) | dừng ở bước 3 |
| L16 | đối chứng: dẫn xuất tô nền của ảnh train sạch | **PASS** |

**Fold + nối dây:**
| Mã | Phá gì | Kết quả bắt buộc |
|---|---|---|
| F1 | ảnh fold chấm trong train (H3) | R01 |
| F2 | khung `drop_f<k>` trong train | R05 |
| F3 | khung `UNKNOWN_OR_UNOBSERVABLE` vào tập âm | R36 |
| F4 | sửa 1 dòng tệp khoá | dừng, sha lệch |
| F5 | train Hydro không có tệp khoá | INCONCLUSIVE |
| F6 | đối chứng: train đúng fold | **PASS** |
| W1 | bỏ `preflight` khỏi `guarded_train` | `test_guard_wiring` đỏ |
| W2 | guard lỗi | hàm train giả **không chạy** |
| W3 | gọi train không có `GatePass` | từ chối |
| W4 | tìm cờ bỏ qua trong code | 0 |
| W5 | guard dừng | report vẫn ghi |

**Module:**
| Mã | Module | Phá gì | Kết quả bắt buộc |
|---|---|---|---|
| ST1 | `store` | ghi / đọc thẳng `gold/` | `IsolationError` |
| ST2 | `store` | đường dẫn ngoài dự án | `IsolationError` |
| ST3 | `store` | tệp của dự án khác | `IsolationError` |
| ST4 | `store` | sửa 1 dòng sổ trạng thái | chuỗi hash gãy, dừng |
| G1 | `gold` | `freeze` đè phiên bản đã có | từ chối |
| G2 | `gold` | thiếu provenance | không đóng băng |
| G3 | `gold` | vẽ từ nháp, không khai `gold_assisted` (R29) | không đóng băng |
| G4 | `gold` | đọc gold không qua `read_for_scoring` | từ chối |
| G5 | `gold` | model nhiễm chấm gold (R23) | R23 |
| G6 | `gold` | sửa sổ `usage.jsonl` | từ chối (R27) |
| PJ1 | `project` | lớp ngoài 7 lớp, `class_id` trùng | `ProjectError` |
| SM1 | `score_mask` | mask gold rỗng | `ScoreError` |
| SM2 | `score_mask` | chọn ngưỡng trên gold | `ScoreError` |
| D1 | `decide` | thiếu người / lý do | `DecisionError` |
| D2 | `decide` | gold hash không khớp | `DecisionError` |

Kết quả ghi backlog ALN-042, ALN-047, RPT-007 §3f.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Không chép `split`, chép `split_audit` một phần, thêm `train_gate`?** **Khuyến nghị: duyệt**; khác SO_KE_THUA §A3, sẽ sửa sổ.
2. **Vá 3 lỗ hổng H1–H3 trong `leak_guard` (FID-013 đã APPROVED)?** **Khuyến nghị: duyệt**; thêm chặn, không nới luật.
3. **Code train chỉ nhận `GatePass`?** **Khuyến nghị: duyệt**; cách chắc nhất để không đi vòng.
4. Rủi ro: băm lại toàn bộ tệp mỗi lần train chậm, chấp nhận được với cỡ dữ liệu hiện tại (chưa đo).
5. Rủi ro: L14 chỉ bắt cùng pixel, ảnh gold đã nén lại không bắt được: giới hạn đã biết, cùng họ R08.
6. Rủi ro: gold LineVue chưa có (FID-002), phần đó test bằng dữ liệu dựng.

Bài học áp dụng: `ALN-REF-008 BH-D3 / M9` · `BH-M7 / M8` · FID-013 6 điều ENFORCED · CA-011.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Bản đầu (Andy Tin #427 "viết ngay") |
| v0.2 | 2026-10-30 | Viết lại sau khi đọc `leak_guard` + code LVL (Andy Tin #435, CA-011): 16 canary R20 dòng dõi · 3 lỗ hổng H1–H3 · `train_gate` + `GatePass` · 11 canary fold + nối dây · 15 canary module · đính chính "ENFORCED" |
