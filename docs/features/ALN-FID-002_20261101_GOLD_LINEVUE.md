# ALN-FID-002 — Chia LineVue theo video + nghiệm thu: train 15 video · thước E3 + Q4 · `_09` chấm điểm ~10 ảnh · test `_14` (mở một lần)
ID: ALN-FID-002 | Version: v0.6 | Status: APPROVED | Date: 2026-11-06
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-009, SRS-CS-010, SRS-DATA-004, SRS-DATA-005, SRS-DATA-012 · **QĐ 154** (nghiệm thu E3 + Q4 + chấm điểm `_09`) · **QĐ 153** mục 1–2 (chia theo video) · QĐ 57 mục 2 (nghiệm thu chấm điểm) · QĐ 30 (cách ly `_09` / `_14`) · QĐ 112–115 (gold E3, khoá cụm) · QĐ 148 / 149 (box nháp thô A) · QĐ 152 · CA-033 · CA-034 | Bước pipeline: 5 · J02
Duyệt: **QĐ 155** (Andy "duyệt", 06/11 phiên 24) — 3 câu §6 theo khuyến nghị. [Nguồn](../records/source/20261106_andy_aln_qd155_duyet_fid002_v06.md)
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/split/linevue.py` (mới) · `configs/gold_registry.yaml` · `tests/test_split_linevue.py` · đầu ra `projects/autoline/split/linevue/`
Dự án: AutoLine (project_id: autoline)

<!-- v0.6 theo QĐ 154 (Andy "B", 06/11 phiên 24): bỏ vẽ gold `_09` 40–60 khung (v0.5 §3.2 — Claude tự thêm vào QĐ 153, CA-034).
     Thước nghiệm thu = bộ đã có đáp án (E3 + Q4); `_09` = chấm điểm mù ~10 ảnh (QĐ 57). Chia theo video v0.5 §3.1 giữ. -->

## 1. Mục tiêu
1. Một phép chia LineVue **duy nhất, theo trọn video**, khoá bằng sha — mọi thí nghiệm LineVue biết ảnh nào được học, ảnh nào chỉ để chấm.
2. **Nghiệm thu một lần, không vẽ thêm** (QĐ 154): cấu hình khoá chạy trên bộ **đã có đáp án** (E3 + Q4) + một điểm đo trên **video mới** `_09` bằng chấm điểm ~10 ảnh.

## 2. Phạm vi — làm / không làm
**Làm:** gán vai mọi ảnh LineVue theo video · chọn ~10 khung `_09` cho chấm điểm · quy trình Andy chấm điểm mù · khoá + chặn rò + sổ đọc · chạy nghiệm thu một lần + báo cáo.
**Không làm:** vẽ gold `_09` (box / lớp) · chia Hydro (FID-001) · chọn lô Stage 1 (FID-009 §3.1 — chỉ rút trong phần train) · dùng nhãn v1.5 (QĐ 92) · mở `_14` trước bàn giao · chỉnh cấu hình sau khi thấy số nghiệm thu.

## 3. Cách làm
### 3.1 Vai theo video (QĐ 153 — giữ từ v0.5)
| Vai | Video | Ảnh | % (2.202) | Dùng |
|---|---|---|---|---|
| **Train** | 15 video: new_inspection_04 · 05 · 15 · 19 · 20 · 22 · 29 · 40 · 46 · 47 · 49 · old_old_video_1–4 | 1.782 | 81 % | học (pilot 23 · E2 10 · L01 10 · lô Stage 1 · 36 ảnh QĐ 152) · **thước nghiệm thu** E3 20 + Q4 30 (chưa train, cùng video — §3.2) |
| **Nghiệm thu video mới** | `new_inspection_09` | 194 | 8,7 % | ~10 ảnh Andy chấm điểm mù (§3.3); **không bao giờ train / anchor / prompt** |
| **Test** | `new_inspection_14` | 226 | 10,1 % | mở **một lần** lúc bàn giao (SRS-CS-009); sổ đọc từ chối lần hai |
`old_old_defect_folder` (36 ảnh, QĐ 152): phía train, chỉ học. Ảnh bị loại khỏi kho chưa xem lúc chọn E2 / E3 (238 — pilot · gold LVL v1 50 · khung sát, ALN-135): ảnh nào thuộc 15 video train → **trả về kho train** (lý do loại cũ là che gold LVL v1, không còn dùng — QĐ 92); chưa kiểm video của 50 ảnh gold LVL v1 — kiểm ở bước code.
Không cần vùng đệm giữa vai: cả video đi một vai (đo 05/11: gần trùng chỉ còn ≤ 5 % khi cách > 120 khung **trong** video; khác video chưa đo — §6 R2).

### 3.2 Thước nghiệm thu — bộ đã có đáp án (QĐ 154 mục 2)
| Bộ | Ảnh | Vai nghiệm thu | Lý do |
|---|---|---|---|
| Gold **E3** | 20 | **thước chính** | vẽ mù, chưa bao giờ train (QĐ 112–115) |
| **Q4** | 30 | **thước phụ, cờ lạc quan** | chưa train; đã dùng chọn cấu hình (EXP-032 / 030) |
| Pilot | 25 | không | RF-DETR đã học 23 ảnh (EXP-022 / 027) |
| E2 | 10 | không | kế hoạch học ở ô 11 (ALN-165) |
| L01 | 10 | không | lô Stage 1 để học |
Thước đo theo FID-000 (số chính IoU 0,5 — QĐ 94 / CA-029; ghép tâm chỉ chẩn đoán); nhãn E3 / Q4 dùng bản hiện hành đã khoá sha (E3 + Q4 theo ALN-176 / QĐ 138 nếu có bản mới). Giới hạn: **cùng video với ảnh train** → số = "đoạn khác cùng video".

### 3.3 `_09` — chấm điểm mù ~10 ảnh (QĐ 57 mục 2 · QĐ 154 mục 3)
- **Chọn khung:** gom khung `_09` (cả `anomaly` lẫn `good`) theo số khung, cách ≤ 30 khung = cùng cụm; mỗi cụm lấy **khung giữa** (mờ / che → khung kề đạt). Rút **~10 khung** có seed cố định, ưu tiên mỗi cụm `anomaly` một khung (11 cụm theo EXP-000 — nếu > 10, rút có seed), thêm 1–2 khung cụm `good`. Chạy lại ra cùng danh sách (sha).
- **Andy chấm điểm mù:** trên trang xem / CVAT, Andy đặt **một điểm** vào mỗi chỗ thấy có lỗi theo chuẩn Hydro (FID-014), **không box, không lớp**; ảnh không lỗi → thẻ `khong_loi`; chỗ không chắc → điểm `bat_dinh`. Làm **trước** khi xem bất cứ kết quả máy nào trên `_09`.
- **Khoá:** `projects/autoline/split/linevue/cham_diem_09_v1.json` (ảnh + sha256 + cụm + điểm + sha tệp). Mỗi lần đọc ghi `so_doc_09.jsonl`.
- **So:** điểm nằm trong box máy = **trúng**; điểm không box nào chứa = **sót**; box máy không chứa điểm nào = **box thừa** (ứng viên FP — không có lớp chuẩn nên không chấm lớp). Báo: số điểm trúng / tổng · số box thừa / ảnh · ảnh `khong_loi` có box. Số thô ~10 ảnh — báo kèm số điểm, không kết luận mạnh.

### 3.4 Chạy nghiệm thu (QĐ 154 mục 4)
Cấu hình = nháp hiện hành (box nháp thô A — QĐ 148 / 149), khoá sha (`khoa_nghiem_thu.json`: config · code · model · prompt) **trước** khi chạy; chạy **một lần** qua `scripts/run_exp.py` trên E3 + Q4 + ~10 ảnh `_09`; không chỉnh sau khi thấy số. Kết quả → báo cáo nghiệm thu ALN-RPT + sổ cái cùng lượt.

### 3.5 Chặn rò
`configs/gold_registry.yaml`: `_09` + `_14` giữ `gold_videos` (QĐ 30) — chặn train / anchor / prompt / nhãn giả theo video. Gold E3: giữ chặn train (QĐ 114 / 115); sửa `gold_images.nhan` trỏ đúng bản nhãn E3 hiện hành (đang trỏ sha `86e6344f` cũ). Q4: thêm chặn train cho tới khi Andy quyết lại vai.

## 4. Tiêu chí đạt (chốt trước)
1. Mọi ảnh LineVue có đúng một vai; 0 ảnh `_09` / `_14` / E3 / Q4 trong mọi manifest học (test `leak_guard`).
2. Danh sách ~10 khung `_09`: chạy lại ra cùng danh sách (sha); có khung từ cụm `anomaly`.
3. Điểm `_09` khoá sha **trước** lần chạy máy đầu tiên trên `_09`; 0 nhãn v1.5.
4. Cấu hình nghiệm thu khoá sha trước khi chạy; chạy đúng một lần; báo cáo ghi giới hạn §3.2 / §3.3.
5. Sổ đọc `_09` ghi mọi lần; `_14` chưa đọc lần nào.
→ Đạt 1–5 = FID-002 DONE.

## 5. Test / phép đo (đỏ trước)
`test_split_linevue.py`: gán vai theo video (15 / 1 / 1) · 0 ảnh `_09` / `_14` / E3 / Q4 lọt train · chọn ~10 khung `_09` lặp ra cùng kết quả · chấm điểm: điểm trong box = trúng, ngoài = sót, box không điểm = thừa (ca nhỏ tay) · đọc `_14` lần 2 bị từ chối · sổ đọc ghi đủ.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
- **R1** E3 + Q4 cùng video với ảnh train → số lạc quan hơn video mới; `_09` ~10 ảnh chỉ là số thô.
- **R2** chưa đo gần trùng **giữa** các video LineVue (Andy: mỗi inspection quay một lần) → đo trước khi khoá (dHash, 0 USD).
- **R3** Andy từng xem `_09` / `_14` ở LVL; 3 ảnh `_09` có trong train baseline A LVL (RPT-007 R23) → model LVL không dùng (QĐ 92); chấm điểm mù không mở nhãn cũ.
- **R4** Q4 đã dùng chọn cấu hình → thước phụ, cờ lạc quan.
- **R5** lớp LineVue = Andy vẽ theo chuẩn Hydro, không phải chuyên gia → "operational reference labels".
**Câu hỏi:**
1. Số khung `_09`: **khuyến nghị 10** (≤ 8 cụm `anomaly` + 2 `good`).
2. Q4 sau nghiệm thu: **khuyến nghị giữ chặn train** tới khi Andy quyết lại.
3. Đo gần trùng giữa 17 video (R2) trước khi khoá: **khuyến nghị có**.

## 7. Bài học áp dụng
ALN-REF-008 (LVL: gold dựng từ ứng viên máy có lợi cho nguồn đó — vì vậy chấm mù trước) · CA-033 (chia trước khi train / chấm) · **CA-034** (không tự thêm nội dung vào lời Andy khi ghi QĐ) · CA-016.

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.6 APPROVED | 2026-11-06 | **QĐ 155** Andy "duyệt". Tiến độ: test `test_split_linevue.py` 13 xanh · `split/linevue.py` · đo gần trùng giữa 17 video (0 % ≤ 30 bit / 256) · khoá `split_linevue_v1.json` sha `309b8c31…` · `chon_09_v1.json` sha `8ade79f9…` · `gold_registry` chặn vai trò gold + thuoc_quyet_dinh, nhãn E3 trỏ bản QĐ 138 |
| v0.6 DRAFT | 2026-11-06 | **QĐ 154** (Andy "B"): bỏ vẽ gold `_09` 40–60 khung (CA-034 — Claude tự thêm vào QĐ 153) · thước nghiệm thu = E3 20 + Q4 30 (đáp án đã có) · `_09` = Andy chấm điểm mù ~10 ảnh (QĐ 57) · chạy cấu hình khoá một lần. **Chờ Andy duyệt** (QĐ 109) |
| v0.5 | 2026-11-06 | QĐ 153: chia theo video — train 15 video · gold `_09` vẽ mù 40–60 khung (phần này bỏ ở v0.6) · test `_14` một lần; E3 / Q4 → kiểm nội bộ; 238 ảnh loại cũ trả về train. DRAFT, không duyệt |
| v0.4 | 2026-11-02 | QĐ 87: §6 ghi yêu cầu bộ vùng `not_defect`. DRAFT, chưa duyệt — lỗi thời từ QĐ 112 (gold E3 vẽ mù) |
| v0.3 | 2026-11-01 | Theo CONS-028 v0.5: độ phủ thay recall; đánh giá vận hành, không gold |
| v0.2 | 2026-11-01 | Theo QĐ 57: nghiệm thu một lần chấm điểm mù ~10 ảnh `_09` + kiểm đề xuất; `_14` một lần; cổng lô sửa đầu |
| v0.1 | 2026-11-01 | Bản đầu theo QĐ 56 (vẽ mù gold G1–G6) |
