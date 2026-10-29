# ALN-RPT-001 — Bản đồ pipeline + kế hoạch AutoLine (tự sinh)
ID: ALN-RPT-001 | Version: v1.0 | Status: APPROVED | Date: 2026-10-28
Truy vết: SRS-P1-001, SRS-P1-002, SRS-P1-003
Owner: Andy Phan | Author: Claude (khối tự động: `scripts/progress.py`) | Dự án: AutoLine (`project_id: autoline`)

Trang **sống**: khối giữa hai dấu AUTO do `python scripts/progress.py` sinh từ [configs/pipeline_map.yaml](../../../../configs/pipeline_map.yaml) + header README của từng ALN-EXP / ALN-FID — **không sửa tay**. Cùng thư mục: `pipeline.html` (bản trang web, đăng artifact khi Andy yêu cầu). `test_progress` đỏ khi khối này cũ.

<!-- AUTO:BEGIN — sinh bởi scripts/progress.py, không sửa tay -->

### Tổng (tự đếm từ README — đến )
FID: **0 / 0 APPROVED** · EXP: **0 DONE** · 0 APPROVED (đang chạy) · 0 DRAFT · 0 SUPERSEDED (tổng 0)

### Kế hoạch — việc tiếp (configs/pipeline_map.yaml `ke_hoach`, cập nhật 2026-10-29)
| # | Việc | | Ai | Bước tiếp theo / điều kiện | Liên quan |
|---|---|---|---|---|---|
| A1 | Dựng repo AutoLine từ ISO_lean_template + bổ sung chọn lọc từ LVL | ▶ đang làm | Claude | cổng: check_docs 0 + toàn bộ test xanh → báo Andy → commit đầu (Andy quyết) | — |
| A2 | Kiểm kê + quyền + nhập kho dữ liệu (LVL-RPT-041 §4) | … sau | Claude, Andy duyệt từng nguồn | sau A1; thẻ ALN-DS mới có Dự án + vai trò; manifest sha256 có usage; nguồn + quyền theo bảng dataset + bảng quyền theo tài sản SRS-DATA-010 / 015 (gồm Wire Rope — không có trên máy, tải lại nếu Andy duyệt) | a_data |
| A3 | Chép code 3a (geometry masks score data manifest prep fuse provenance monitor) → 3b (project store gold split split_audit score_mask decide) | … sau | Claude | sau A2; mỗi đợt danh sách kiểm 5 mục (AIMS §13.4) + SO_KE_THUA | a_good |
| A4 | Bộ lớp Hydro → autoline.project.yaml + bảng đối chiếu cấu hình 3 nhóm | … sau | Claude | sau A3; 2 điểm QĐ 164 đã chốt (QĐ 2): 7 nhãn gốc chuyên gia Hydro, other không tính chỉ số chính | a_class |
| A5 | Stage 0 / 1 + nguồn model SAM 3 | … sau | Claude | sau A4; Andy chốt OPN-04 | a_vlm · a_sam3 · a_stage1 |
| A6 | Stage 2 + pipeline + chạy thử thật so với LVL | … sau | Claude | sau A5 | a_stage2 · a_pipeline |
| A7 | GitHub private vietsharescom/AutoLine | … sau | Andy confirm | sau A6 | — |
| N1 | Thu gọn khung video (làm lại LVL-EXP-063 ở AutoLine) | … sau | Claude | sau A3–A4; README EXP Andy duyệt | a_frames |
| N2 | Vẽ MỚI bộ kiểm LineVue theo chuẩn Hydro (ảnh chọn sau N1) + chia lại gold Hydro theo vết (CT-005) → khoá sha256 (SRS-DATA-012, QĐ 10) | … sau | Andy | sau N1; luật gán = bảng S1 Hydro + bảng mẫu, không luật quá nhẹ riêng (QĐ 9, OPN-06 đóng) | a_gold |
| N3 | QĐ 5: đo lại A (RF-DETR v1.5 — train trên nhãn chuẩn Andy, chỉ baseline tham chiếu) + zero-shot Qwen / GPT trên bộ kiểm LineVue vẽ mới (QĐ 10) → thí nghiệm phân xử vẽ tay / A / C → P7 | … sau | Claude | sau N2 + A5; README EXP phân xử (luật thắng ghi trước, Andy duyệt) — thiết kế ALN-REF-002 | a_vlm · a_stage1 |

### AutoLine — vòng tự gán nhãn (slide James 09/10) · project_id autoline (LineVue, chuẩn Hydro)
✅ 0 · ⚠️ 0 · ❌ 10 bước

| Bước | | FID | Thí nghiệm — số chính (tự lấy từ README) | Còn thiếu / ghi chú |
|---|---|---|---|---|
| 0. Kho dữ liệu + manifest (nhập từng nguồn) | ❌ | — | — | A2 — SRS-DATA-008; gộp train có điều kiện (SRS-DATA-013, QĐ 4) |
| 1. Define class (7 lớp Hydro + other) | ❌ | — | — | A4 — SRS-CS-001 / DATA-001; class_id = nhãn gốc chuyên gia Hydro (QĐ 2) |
| 2. Gold set + split theo vết | ❌ | — | — | N2 vẽ mới bộ kiểm LineVue theo Hydro + chia lại gold Hydro (QĐ 10); split theo vết sau thu gọn khung — SRS-CS-002 / 003 / 009, DATA-004 / 005 / 012 |
| Thu gọn khung video | ❌ | — | — | N1 (thay LVL-EXP-063 DRAFT) — SRS-DATA-005 |
| 3. VLM tìm vật (Qwen local / GPT khi được phép) | ❌ | — | — | A5 — SRS-CS-004 |
| 4. SAM 3 mask → OBB | ❌ | — | — | A5 — SRS-CS-005; nguồn model chờ OPN-04 |
| 5. Good enough? (chấm trên gold) | ❌ | — | — | A3 chép score / decide — SRS-CS-006 |
| Stage 1 nháp → người sửa CVAT | ❌ | — | — | A5 — SRS-S1-001 / 002 |
| Stage 2 model pre-label + retrain | ❌ | — | — | A6 — SRS-S2-001…004 |
| Pipeline một người dùng (Phase 1) | ❌ | — | — | A6 — SRS-P1-001…003; chạy thử thật so với LVL |

<!-- AUTO:END -->

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-10-28 | Tạo ở A1 (LVL-RPT-041 §7.1 bước 4) — cách làm chép từ LVL-RPT-018 (LVL QĐ 57), nội dung viết mới; kế hoạch A1–A7 + N1 / N2 |
