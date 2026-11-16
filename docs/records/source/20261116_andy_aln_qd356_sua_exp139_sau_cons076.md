# QĐ 356 — Sửa README EXP-139 lên v0.3 theo CONS-076 (Grok + GPT) + phản biện Andy: cổng sau Hydro, bỏ khoanh mù, verify chéo nguồn LineVue, giao thức chỉ số mask, không cấp quyền PREFILL (Andy Tin #1945–#1949, 2026-11-16, phiên 55)

Bối cảnh: phiếu [ALN-CONS-076](../consultations/ALN-CONS-076_20261116_CONSULTATION_REQUEST_DO_BAM_PIXEL_EXP139.md) · [báo cáo tổng hợp v0.2](../consultations/ALN-CONS-076_20261116_CONSULTATION_REPORT_TONG_HOP_DO_BAM_PIXEL_EXP139.md) · nguyên văn [Grok](../consultations/ALN-CONS-076/grok_20261116.md) · [GPT](../consultations/ALN-CONS-076/gpt_20261116.md).
- Tin #1945: *"phân tích đánh giá Chỉnh các điểm P0 → duyệt README → chạy Hydro trước (tận dụng mask có sẵn) → xem số thực tế rồi mới quyết có làm đầy đủ LineVue hay không."*
- Tin #1946: *"ok viết báo cáo phần grok và ý kiến phân tích đề xuất grok. còn thêm gpt"*
- Tin #1948: *"có pixel đặc tính kỹ thuật thì máy đề xuất người verify chưa? Andy khoanh mù 30–40 % mẫu Hydro, vì sao phải vẽ mù?"* → Claude: chưa chạy luồng verify mask; Andy đúng — bỏ khoanh mù (RPT-038 T48).
- Tin #1949: **"đồng ý"** (phương án §4 báo cáo v0.2, 14 chỗ)

## Quyết định
1. **Cổng sau Hydro:** chạy Hydro → báo cáo → Andy quyết LineVue (làm / thu hẹp / dừng).
2. **Hydro:** Andy **verify** mask chuyên gia theo Sổ v0.4 (`LEGACY_VERIFIED` / `HUMAN_CORRECTED`); **bỏ khoanh mù** — đo neo của quy trình verify đã ở EXP-113 B2 (đối chứng B1r).
3. **LineVue:** Andy **verify đề xuất từ nguồn khác engine đang chấm** (khối ↔ SAM 3; như FID-000 M4) → `MACHINE_ASSISTED_CROSS`; khoá Reference trước khi mở output engine đang chấm.
4. Trường `reference_method`; báo phân tầng.
5. §3a giao thức chỉ số khoá đủ để hai người code ra cùng số (skeletonizer + phiên bản, connectivity 8, nhánh geodesic, quy ước rỗng, fragment theo id, false_connection theo instance độc lập, boundary F có công thức); không xoá gì khỏi Reference.
6. Bề rộng sợi = trung vị theo video.
7. τ chính khoá trước + báo độ nhạy 4 mức.
8. Bề rộng vết báo px + sợi + cờ `ultra_thin_px`; chưa kết luận tần suất vết 1–3 px (Claude sai — suy từ trung vị).
9. §4 **không cấp quyền PREFILL**; hai trục phủ vết / chất lượng báo riêng (bỏ OR); nhãn định hướng PROMISING / REVIEW_REQUIRED / NOT_RECOMMENDED; quyền tự điền mask = QĐ Andy + kiểm chứng trên video chưa dùng.
10. SPACED_STRAND / BENT_STRAND = RELATIONAL_GEOMETRY, Q2 = NOT_EVALUABLE; metric hình học vào backlog.
11. Q3 → Q3a (độ nhạy tham số, 2–3 lớp); Q3b = P2.
12. Q4 thêm `active_seconds` + đếm thao tác + `final_action`.
13. Mẫu Hydro 10–12 vết ở LONG_SCRATCH / SPACED_STRAND; BENT_STRAND giữ 15; bảng thời gian 150 phút, thiếu giờ bỏ Q4 trước, không bỏ kiểm Reference.
14. QĐ này + sổ cái + canary K1–K8.

**Không theo:** lọc thành phần theo diện tích Reference (Grok) · khoanh mù Hydro (Grok 30–40 % · GPT tập con — bỏ theo Andy Tin #1948).

README EXP-139 **v0.3 DRAFT** — chờ Andy duyệt README (QĐ 109) trước khi chạy.
