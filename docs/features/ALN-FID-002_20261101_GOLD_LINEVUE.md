# ALN-FID-002 — Chia LineVue theo video: train 15 video · gold `_09` (vẽ mù theo cụm) · test `_14` (mở một lần)
ID: ALN-FID-002 | Version: v0.5 | Status: DRAFT | Date: 2026-11-06
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-009, SRS-CS-010, SRS-DATA-004, SRS-DATA-005, SRS-DATA-012 · **QĐ 153** (chia theo video) · QĐ 30 (cách ly `_09` / `_14`) · QĐ 112–115 (gold E3, khoá cụm) · QĐ 152 (36 ảnh cách ly vào học) · CA-033 | Bước pipeline: 5 · J02
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/split/linevue.py` (mới) · `configs/gold_registry.yaml` · `tests/test_split_linevue.py` · đầu ra `projects/autoline/split/linevue/`
Dự án: AutoLine (project_id: autoline)

<!-- v0.5 viết lại theo QĐ 153 (Andy "A", 2026-11-06) sau CA-033: LineVue đã chạy thử nghiệm khi chưa có phép chia chính thức (v0.4 DRAFT chưa duyệt, lỗi thời từ QĐ 112).
     v0.4 (nghiệm thu `_09` một lần bằng chấm điểm mù ~10 ảnh, không vẽ gold — QĐ 57) giữ ở §8 lịch sử; §3.1 chọn khung theo cụm giữ lại. -->

## 1. Mục tiêu
Một phép chia LineVue **duy nhất, theo trọn video**, khoá bằng sha, để mọi thí nghiệm LineVue sau này biết ảnh nào được học, ảnh nào chỉ để chấm — và có **thước trên video model chưa từng thấy** (`_09`), thay cho E3 / Q4 cùng video với tập học.

## 2. Phạm vi — làm / không làm
**Làm:** gán vai mọi ảnh LineVue theo video · chọn khung gold `_09` theo cụm · quy trình Andy vẽ mù gold · khoá + chặn rò + sổ đọc · chuyển E3 / Q4 sang vai kiểm nội bộ.
**Không làm:** chia Hydro (FID-001) · chọn lô Stage 1 (FID-009 §3.1 — chỉ rút trong phần train) · dùng nhãn v1.5 (QĐ 92) · mở `_14` trước bàn giao.

## 3. Cách làm
### 3.1 Vai theo video (QĐ 153)
| Vai | Video | Ảnh | % (2.202) | Dùng |
|---|---|---|---|---|
| **Train** (+ kiểm nội bộ) | 15 video: new_inspection_04 · 05 · 15 · 19 · 20 · 22 · 29 · 40 · 46 · 47 · 49 · old_old_video_1–4 | 1.782 | 81 % | học (pilot 23 · E2 10 · L01 10 · lô Stage 1 · 36 ảnh QĐ 152) · **kiểm nội bộ** (E3 20 · Q4 30 — số dev, cùng video) |
| **Gold (val)** | `new_inspection_09` | 194 | 8,7 % | Andy vẽ mù §3.2 → chấm mọi model; **không bao giờ train / anchor / prompt** |
| **Test** | `new_inspection_14` | 226 | 10,1 % | mở **một lần** lúc bàn giao (SRS-CS-009); sổ đọc từ chối lần hai |
`old_old_defect_folder` (36 ảnh, QĐ 152): phía train, chỉ học. Ảnh bị loại khỏi kho chưa xem lúc chọn E2 / E3 (238 — pilot · gold LVL v1 50 · khung sát, ALN-135): ảnh nào thuộc 15 video train → **trả về kho train** (lý do loại cũ là che gold LVL v1, không còn dùng — QĐ 92); chưa kiểm video của 50 ảnh gold LVL v1 — kiểm ở bước code.
Không cần vùng đệm giữa vai: cả video đi một vai (đo 05/11: gần trùng chỉ còn ≤ 5 % khi cách > 120 khung **trong** video; khác video chưa đo — §6 R2).

### 3.2 Gold `_09` — chọn khung + vẽ mù (giữ luật chọn khung v0.4)
- **Chọn khung:** gom mọi khung `_09` (cả `anomaly` lẫn `good`) theo số khung, cách ≤ 30 khung = cùng cụm; mỗi cụm lấy **khung giữa** (mờ / che → khung kề đạt); cụm > 90 khung lấy 2 khung cách ≥ 300 khung (đo 05/11). Mục tiêu **40–60 khung**; mọi cụm `anomaly` (11 theo EXP-000) có mặt; phần còn lại rút có seed trong cụm `good`. Luật cố định, chạy lại ra cùng danh sách.
- **Vẽ mù:** Andy vẽ box + lớp theo FID-014 v1.6 (Q1–Q5) trên CVAT, **không nháp máy**, không mở nhãn LVL cũ; vùng không chắc → `bat_dinh` (FID-007 D1); ảnh không vết → thẻ `khong_loi`.
- **Khoá:** `projects/autoline/split/linevue/gold_09_v1.json` (ảnh + sha256 + cụm + sha nhãn + version FID-014). Sửa sau khoá → v2, không sửa đè. Mỗi lần đọc nhãn ghi sổ `so_doc_gold_09.jsonl`.

### 3.3 Chặn rò
`configs/gold_registry.yaml`: `_09` + `_14` giữ `gold_videos` (QĐ 30) — chặn train / anchor / prompt / nhãn giả theo video; thêm `gold_images` cho `gold_09_v1`. Gold E3 cũ: giữ chặn train (QĐ 114 / 115) tới khi Andy quyết lại vai.

## 4. Tiêu chí đạt (chốt trước)
1. Mọi ảnh LineVue có đúng một vai; 0 ảnh `_09` / `_14` trong mọi manifest học (test `leak_guard`).
2. Danh sách khung gold: 100 % cụm `anomaly` `_09` có khung; chạy lại ra cùng danh sách (sha).
3. Gold: mọi box có lớp ∈ 7 lớp + mức hợp lệ, hoặc `bat_dinh` có lý do; 0 nhãn v1.5; khoá sha xong trước lần chấm đầu.
4. Sổ đọc gold `_09` ghi mọi lần; `_14` chưa đọc lần nào.
→ Đạt 1–4 = FID-002 DONE.

## 5. Test / phép đo (đỏ trước)
`test_split_linevue.py`: gán vai theo video (15 / 1 / 1) · 0 ảnh gold / test lọt train · chọn khung theo cụm lặp ra cùng kết quả · cụm > 90 khung ra 2 khung cách ≥ 300 · đọc `_14` lần 2 bị từ chối · sổ đọc gold ghi đủ.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
- **R1** gold 40–60 khung / 11 cụm lỗi → số thô, KTC rộng; báo kèm số vết + số cụm.
- **R2** chưa đo gần trùng **giữa** các video LineVue (Andy: mỗi inspection quay một lần) → đo trước khi khoá (dHash, 0 USD).
- **R3** Andy từng xem `_09` / `_14` ở LVL; 3 ảnh `_09` có trong train baseline A LVL (RPT-007 R23) → model LVL không dùng (QĐ 92); vẽ mù không mở nhãn cũ.
- **R4** lớp LineVue = Andy vẽ theo chuẩn Hydro, không phải chuyên gia → "operational reference labels".
**Câu hỏi:**
1. Cỡ gold `_09`: **khuyến nghị 40–60 khung** (mọi cụm lỗi + mẫu `good`).
2. E3 / Q4 sau QĐ 153: **khuyến nghị giữ làm kiểm nội bộ (dev), không train** — đổi sang train cần QĐ riêng.
3. Đo gần trùng giữa 17 video (R2) trước khi khoá: **khuyến nghị có**.

## 7. Bài học áp dụng
ALN-REF-008 (LVL: gold dựng từ ứng viên máy có lợi cho nguồn đó — vì vậy vẽ mù) · CA-033 (chia trước khi train / chấm) · CA-016.

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.5 DRAFT | 2026-11-06 | **Viết lại theo QĐ 153** (Andy "A"): chia theo video — train 15 video · gold `_09` vẽ mù 40–60 khung theo cụm · test `_14` một lần; E3 / Q4 → kiểm nội bộ; 238 ảnh loại cũ trả về train; bỏ nghiệm thu chấm điểm ~10 ảnh (QĐ 57 phần `_09`). **Chờ Andy duyệt** (QĐ 109) |
| v0.4 | 2026-11-02 | QĐ 87: §6 ghi yêu cầu bộ vùng `not_defect`. DRAFT, chưa duyệt — lỗi thời từ QĐ 112 (gold E3 vẽ mù) |
| v0.3 | 2026-11-01 | Theo CONS-028 v0.5: độ phủ thay recall; đánh giá vận hành, không gold |
| v0.2 | 2026-11-01 | Theo QĐ 57: nghiệm thu một lần chấm điểm mù ~10 ảnh `_09` + kiểm đề xuất; `_14` một lần; cổng lô sửa đầu |
| v0.1 | 2026-11-01 | Bản đầu theo QĐ 56 (vẽ mù gold G1–G6) |
