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
| A1 | Nhận bàn giao LVL (QĐ 174): kiểm chỉ đọc → sửa lệch → commit đầu (PA-002, xong 0fd34f0) → kéo kế hoạch (Y-04) → Andy duyệt SRS / AIMS / kiến trúc (PA-001 — QĐ 16: SRS v2.0 · AIMS v2.0 · kiến trúc v1.0 APPROVED) | ✅ xong | Claude ALN, Andy quyết | ALN-REF-008 §2; XONG 2026-10-29: commit 0fd34f0 + kế hoạch 8fe18e7 + PA-001 APPROVED (QĐ 16) | — |
| A2 | Nhập dữ liệu từng nguồn: Hydro → LineVue ảnh → DS-005 / 006 → OVERHEAT_CERT (H) → DS-003 / 004 tải lại → Wire Rope → DS-007 | ▶ đang làm | Claude, Andy duyệt từng nguồn | 29/10 XONG: ALN-DS-002…006 + SAM 3 + baseline A (sha256 đủ, configs/data_sources.yaml); còn: DS-003 / 004 / Wire Rope tải mạng (Andy duyệt) · DS-007 (OPN-05) · N6 data_store_stale | a_data |
| F0 | Viết + duyệt 6 FID trước code: (a) chia gold Hydro · (b) bộ kiểm LineVue vẽ mới · (c) chuẩn hoá S1–S5 + dải xanh · (d) kho gộp · (f) phân xử + mốc giờ · (e) model nền 2 mức | ⏭ làm tiếp | Claude → Andy duyệt | PA-001 xong (QĐ 16) → viết FID (a) trước (CT-008, CT-010); (a) theo QĐ 15: tách holdout trước + k-fold theo vết nguyên khối; (c) theo QĐ 14: sợi ≈ 75 px tạm + EXP 48 vs 75, luật cứng cùng tỉ lệ; ngưỡng số OPN-07 chốt trong FID | a_gold · a_frames · a_pipeline |
| A3 | Chép code theo PL-A (SO_KE_THUA §A3): 3a (geometry masks score data manifest prep fuse provenance monitor) → 3b (project store gold split split_audit score_mask decide); 3c ở A5, 3d ở A6; 10 module không chép | … sau | Claude | 3a song song F0; 3b sau FID (a); mỗi tệp danh sách kiểm 5 mục + cột CT-004 + SO_KE_THUA; N7 run_exp không ghi đè | a_good |
| A4 | autoline.project.yaml: 7 nhãn gốc Hydro + other, mô tả / mức theo bảng S1 (ALN-REF-007) | … sau | Claude | sau A3; QĐ 2 / 7 / 9, SRS-DATA-001 / 002, S1-005 | a_class |
| N1 | Thu gọn khung video (làm lại LVL-EXP-063): Hydro + LineVue, gom 3 video / mặt cáp | … sau | Claude | sau A3–A4 + FID (c); README EXP Andy duyệt; luật thắng: phủ vết ≥ 99 % Hydro / 100 % clip LineVue, giảm khung ≥ 50 % | a_frames |
| N2 | Gold: chia gold Hydro (QĐ 15 holdout + k-fold, FID a) + Andy vẽ MỚI bộ kiểm LineVue theo S1 (FID b), đo giờ vẽ cùng lúc (S1-007) → khoá sha256 | … sau | Claude (chia), Andy (vẽ) | sau N1 + FID (a)(b); QĐ 10 / 11 / 15; không dùng nhãn v1.5; CVAT riêng AutoLine (QĐ 13, PA-010) | a_gold |
| A5 | Stage 0 / 1 + chép đợt 3c: VLM (Qwen / GPT) + model nền qua cổng → SAM 3 → OBB → CVAT; xếp hạng nháp; benchmark Qwen (box + giây / ảnh + VRAM) | … sau | Claude | sau A4 + N2; ALN-REF-008 §11b (prompt trung tính, 7 luật giữ; detector: EXP so cả ảnh vs ô dải cáp — không mặc định, SRS-S1-008); SAM 3 = models/sam3 (OPN-04 đóng); Andy chốt OPN-09 (RT-DETR) + Y-08 (khoá GPT) | a_vlm · a_sam3 · a_stage1 |
| N3 | Phân xử nguồn nháp: đo lại baseline A (chỉ tham chiếu — QĐ 12) + zero-shot trên bộ kiểm mới → vẽ tay / A / C (FID f) | … sau | Claude, Andy sửa nháp | sau A5; README luật thắng ghi trước (giờ −20 % so mốc, không giảm recall) — Andy duyệt | a_vlm · a_stage1 |
| A6 | Stage 2 + pipeline một người dùng + chép đợt 3d: train trên nhãn đã kiểm → giữ nếu tốt hơn trên phần chấm k-fold → vòng lặp; holdout chạy một lần khi bàn giao | … sau | Claude | sau N3 + FID (e); CS-009 / ACC-05; QĐ 15; hỏi James gộp train trước (PA-004) | a_stage2 · a_pipeline |
| A7 | GitHub private vietsharescom/AutoLine | … sau | Andy confirm | sau A6; Andy confirm từng lần push | — |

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
