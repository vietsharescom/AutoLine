# ALN-CONS-029 — Ý kiến GPT về FID-014 (khai báo lớp) — rà từng dòng so với FID-014 v1.0
ID: ALN-CONS-029 | Version: v1.0 | Status: DONE | Date: 2026-11-01
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-FID-014](../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) v1.0 APPROVED (QĐ 60) · ALN-CONS-028 F07, F13 · leak_guard `ANCHOR_KEYS`
Nguồn tư vấn: GPT (1 lượt) — nguyên văn `ALN-CONS-029/gpt_20261101_fid014.md` (3.806 B, sha `f3a80ffc…`), Andy dán vào `Andy_Note/GPT.md`, lưu theo Andy #388 "lưu lại ý kiến"
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
GPT, 1 lượt, nguyên văn `ALN-CONS-029/gpt_20261101_fid014.md` (sha `f3a80ffc…`). Không có Copilot / Grok ở lượt này.

## 2. Phân tích từng báo cáo
GPT **đồng ý phạm vi + hướng kỹ thuật** FID-014 (class card + prompt + anchor, đúng 7 lớp, `uncertain` không phải lớp thứ 8, anchor theo fold, đánh giá anchor bằng thí nghiệm, nghiệm thu 8 mục). **GPT tự ghi: "chưa xác nhận nghiệm thu nội dung một file FID-014 cụ thể vì chưa kiểm tra bản tài liệu đó"** → đây là ý kiến về phạm vi, **không phải** bài kiểm Phụ lục B (B1–B6 chưa có câu trả lời).

## 3. So sánh — rà từng dòng (Claude đọc FID-014 v1.0 + code `leak_guard` — V0)
| # | GPT đề nghị | FID-014 v1.0 đã có? | Claude | Quyết |
|---|---|---|---|---|
| 1 | 3 thành phần card + prompt + anchor | có (§1, §3.2–§3.8) | — | ĐÃ CÓ |
| 2 | 3 thành phần **liên kết bằng một `class_id` duy nhất** | card có `class_id`; prompt M1 dùng **tên** lớp; **sổ anchor không có `class_id`** (`ANCHOR_KEYS` = anchor_id, source_image_id, transformation, sha256, audience) | **Đúng — lỗ thật** | **SỬA (P1)**: thêm `class_id` vào bản ghi anchor + test "tên / class_id trong prompt M1, schema enum, card, anchor đều trùng manifest FID-007" |
| 3 | Đúng 7 lớp, không `other`, `uncertain` là trạng thái | có (§3.1, §3.4, QĐ 18) | — | ĐÃ CÓ |
| 4 | Card 9 trường (class_id, canonical_name, concept_definition, positive / negative_features, visual_attributes, confusable_classes, reference_images, uncertainty_rule) | có, tên khác: `class_id` · `pref_label` · `dinh_nghia_lop` · `dau_hieu` · `khong_phai_trong_lop` · `luat` (thuộc tính) · `lien_quan` · `vi_du_duong / am` · `bat_dinh` | trùng nghĩa 9 / 9 | ĐÃ CÓ — không đổi tên trường |
| 5 | Prompt "dùng đúng định nghĩa lớp" | M1 / M1b có định nghĩa; **M2 cố ý không có tên lớp** (CONS-028 F07, F08 — N1 đo) | GPT nói chung, không biết thiết kế M2 | KHÔNG đổi (F07 / F08 đã QĐ 59) |
| 6 | Anchor chỉ từ train fold, không gold / fold chấm, khác nhóm vết, lưu nguồn + group + class + lý do | có (§3.8) trừ `class_id` | trùng dòng 2 | gộp vào dòng 2 |
| 7 | So **0 / 1 / 3 / 5 anchor mỗi lớp** | F13 (QĐ 59) chốt **0 vs 3** | Thêm 1 và 5 = thêm nhánh, tăng chi phí N1, và đổi dòng F13 cần QĐ mới. Lợi chưa rõ khi 0 vs 3 chưa đo | **KHÔNG nhận bây giờ** — ghi làm nhánh khám phá **sau** N1 nếu 3 anchor có lợi |
| 8 | Bảng J01 ↔ FID-014 (Type · Anchors · Prompts · Consistency · Uncertainty) | có ý, chưa có bảng | tiện cho báo cáo | **SỬA (P2)**: thêm bảng 5 dòng vào §1 |
| 9 | Nghiệm thu 8 mục | T1–T12 phủ 7 / 8; mục "test ánh xạ nhất quán" phủ một phần (thiếu anchor) | trùng dòng 2 | gộp vào dòng 2 |
| 10 | Có kế hoạch N1, không mặc định G5 đúng | có (§1, F07, ALN-119) | — | ĐÃ CÓ |

## 4. Phương án tốt nhất
FID-014 **v1.1** (sửa nhỏ, không đổi kiến trúc / dòng F): (a) `class_id` bắt buộc trong bản ghi anchor + `check_anchors` kiểm `class_id` có trong manifest · (b) thêm tiêu chí **T13** "nhất quán class_id / tên giữa card, prompt M1, schema enum, anchor" + canary · (c) bảng J01 5 dòng ở §1. **Chờ Andy duyệt v1.1.**

## 5. Không nhận
- Dòng 5: thêm định nghĩa lớp vào prompt M2 — trái thiết kế M2 (F07, F08, QĐ 59), N1 đo M1 vs M2.
- Dòng 7: so 0 / 1 / 3 / 5 anchor — F13 (QĐ 59) chốt 0 vs 3; đổi cần QĐ mới; giữ làm nhánh khám phá sau N1 nếu 3 anchor có lợi.

## 6. Việc tiếp theo
Bài kiểm Phụ lục B (B1–B6) **vẫn chưa có** — nếu Andy muốn GPT kiểm nội dung, gửi lại đúng tệp FID-014 và nhắc "trả lời Phụ lục B".

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-01 | DONE — §4 áp vào FID-014 v1.1 (QĐ 61, Andy #389–#390) |
| v0.1 | 2026-11-01 | Lưu nguyên văn GPT + rà 10 dòng (Andy #388 "lưu lại ý kiến") |
