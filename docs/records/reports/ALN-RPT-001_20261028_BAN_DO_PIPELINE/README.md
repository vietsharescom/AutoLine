# ALN-RPT-001 — Bản đồ pipeline + kế hoạch AutoLine (tự sinh)
ID: ALN-RPT-001 | Version: v1.0 | Status: APPROVED | Date: 2026-10-28
Truy vết: SRS-P1-001, SRS-P1-002, SRS-P1-003
Owner: Andy Phan | Author: Claude (khối tự động: `scripts/progress.py`) | Dự án: AutoLine (`project_id: autoline`)

Trang **sống**: khối giữa hai dấu AUTO do `python scripts/progress.py` sinh từ [configs/pipeline_map.yaml](../../../../configs/pipeline_map.yaml) + header README của từng ALN-EXP / ALN-FID — **không sửa tay**. Bản trang web: `docs/records/Andy_Note/Main reports/pipeline.html` — từ 2026-10-30 nằm cạnh sổ cái ở `Andy_Note/Main reports/` (Andy Tin #165). `test_progress` đỏ khi khối này cũ.

<!-- AUTO:BEGIN — sinh bởi scripts/progress.py, không sửa tay -->

### Tổng (tự đếm từ README — đến 2026-11-01)
Hồ sơ tìm thấy: **9 FID** (`docs/features/ALN-FID-*.md`) · **9 EXP** (`experiments/ALN-EXP-*/README.md`). FID: **6 / 9 APPROVED** · EXP: **7 DONE** · 1 APPROVED (đang chạy) · 1 DRAFT · 0 SUPERSEDED. **APPROVED = được bắt đầu; nghiệm thu = DONE** (cổng epic chỉ tính DONE).

### Tiến độ Phase → Epic → Cổng (configs/pipeline_map.yaml `phases` / `epics`; cổng tự đánh giá từ repo)
Epic XONG khi mọi cổng ✅ · Phase QUA khi mọi epic trong phase XONG · làm song song được, nhưng chưa qua cổng thì không tính sang phase sau.

| Phase | Epic | Cổng đạt | Trạng thái | Cổng còn thiếu |
|---|---|---|---|---|
| **P0** Chuẩn bị — nền ISO + kho dữ liệu — ✅ QUA | **E0** Nền ISO + nhận bàn giao | 4 / 4 | ✅ XONG | — |
|  | **E1** Dữ liệu + EDA (bước 0–1, thêm) | 6 / 6 | ✅ XONG | — |
| **P1** Cold start — thước đo + gold + code nền + Stage 0 (nháp đầu, cổng Good enough?, lớp mới) — ⏳ chưa qua | **E2** Define class — type · anchors · prompts (bước 2 · slide 1 bước 1) | 1 / 2 | ▶ một phần | ❌ FID-007 bộ lớp 7 lớp Hydro DONE (chốt TRƯỚC khi Andy vẽ — CA-067) (FID-007 v1.5 APPROVED) |
|  | **E3** Chuẩn bị ảnh — chuẩn hoá + thu gọn khung (bước 3–4, thêm) | 0 / 3 | … chưa | ❌ FID-003 chuẩn hoá ảnh DONE (tách vùng cáp + bỏ thước, dải xanh, không mất lỗi) (FID-003 v1.2 APPROVED)<br>❌ EXP-015 dải cáp LineVue DONE (mask Qwen → SAM 3, QĐ 53) (EXP-015 v0.1 DRAFT)<br>❌ EXP-001 thu gọn khung LineVue DONE (phủ 100 % clip anomaly, giảm khung ≥ 50 % — QĐ 22 B1) (EXP-001 chưa có tệp) |
|  | **E4** Gold + thước đo (bước 5 · slide 1 bước 2) | 1 / 9 | ▶ một phần | ❌ FID-000 thước đo DONE (ghép · IoU · đơn vị đếm · Good enough · INCONCLUSIVE) (FID-000 v0.6 APPROVED)<br>❌ FID-001 chia gold Hydro DONE (5-fold theo cụm, không holdout Hydro — QĐ 25) (FID-001 v1.3 DRAFT)<br>❌ FID-002 bộ kiểm LineVue DONE (cỡ mẫu theo KTC + vẽ 2 lượt) (FID-002 v0.3 DRAFT)<br>❌ holdout + bộ kiểm LineVue khoá (tệp khoá sha256) (projects/autoline/gold/holdout_linevue_lock.json)<br>❌ mốc giờ vẽ tay có số (S1-007, lượt 1 vẽ mù) (projects/autoline/reports/moc_gio_ve_tay.json)<br>❌ FID-005 code chấm + manifest DONE (đã nối) (FID-005 v1.3 APPROVED)<br>❌ FID-006 khoá gold + cổng train DONE (FID-006 v1.0 APPROVED)<br>❌ FID-013 bộ chặn rò DONE (nối điểm vào) (FID-013 v1.1 APPROVED) |
|  | **E5** Stage 0 — VLM → SAM 3 → Good enough? (bước 6–8 · slide 1 bước 3–5 · slide 3 mục 1–2) | 0 / 6 | … chưa | ❌ EXP-003 benchmark Qwen DONE (slide 3 mục 2) (EXP-003 v1.0 APPROVED)<br>❌ EXP-014 thử Stage 0 sớm ~50 ảnh, xem bằng mắt DONE (slide 3 mục 1) (EXP-014 chưa có tệp)<br>❌ FID-008 Stage 0 DONE (VLM → SAM 3 → OBB chạy thật V0) (FID-008 chưa có tệp)<br>❌ EXP-004 lát mỏng: zero-shot + model chỉ Hydro + cổng Good enough? trên gold LineVue DONE (EXP-004 chưa có tệp)<br>❌ EXP-009 lớp mới (giấu 1 lớp) DONE — slide 1 (EXP-009 chưa có tệp)<br>❌ ACC-04 (a) cổng đúng nhánh + (b) báo chất lượng nháp theo lớp — Andy đọc kết luận (chờ người xác nhận) |
| **P2** Stage 1 — lô ảnh, nháp, người sửa CVAT, phân xử nguồn nháp — ⏳ chưa qua | **E6** Stage 1 — lô + CVAT + phân xử nguồn nháp (bước 9 · slide 2 trên) | 0 / 5 | … chưa | ❌ FID-009 Stage 1 DONE (CVAT riêng QĐ 13) (FID-009 chưa có tệp)<br>❌ EXP-005 cả ảnh vs ô dải cáp DONE (S1-008) (EXP-005 chưa có tệp)<br>❌ ≥ 1 lô chạy thật, nhãn đã sửa lưu (S1-001) (projects/autoline/state/stage1_lo_001.json)<br>❌ FID-010 phân xử + mốc giờ DONE (FID-010 chưa có tệp)<br>❌ EXP-006 vẽ tay / A / C DONE (giờ −20 %, không giảm recall — S1-004) (EXP-006 chưa có tệp) |
| **P3** Stage 2 — kho gộp + model nền + model dự án, retrain, giữ khi tốt hơn trên gold — ⏳ chưa qua | **E7** Stage 2 + kho gộp + model nền (bước 10 · slide 2 dưới) | 0 / 5 | … chưa | ❌ FID-004 kho gộp có phiên bản DONE (QĐ 4 / 19) (FID-004 chưa có tệp)<br>❌ EXP-002 cỡ ảnh 48 vs 75 px DONE (cần model đã train) (EXP-002 chưa có tệp)<br>❌ FID-011 Stage 2 + model nền DONE (FID-011 chưa có tệp)<br>❌ EXP-007 giữ / bỏ trên phần chấm k-fold DONE (EXP-007 chưa có tệp)<br>❌ gold không vào train — test split_audit có (pytest chặn commit khi đỏ) (tests/test_split_audit.py) |
| **P4** Pipeline một người dùng + bàn giao (holdout một lần) + GitHub — ⏳ chưa qua | **E8** Pipeline một người dùng + bàn giao + GitHub (bước 11 · slide 3 mục 3) | 0 / 3 | … chưa | ❌ FID-012 pipeline một lệnh DONE (chạy thật đầu → cuối — BO-03) (FID-012 chưa có tệp)<br>❌ EXP-008 holdout chạy một lần DONE (ACC-05) (EXP-008 chưa có tệp)<br>❌ A7 GitHub xong (Andy confirm push) (ke_hoach A7: sau) |

### Kế hoạch — việc tiếp (configs/pipeline_map.yaml `ke_hoach`, cập nhật 2026-10-31)
| # | Việc | | Ai | Bước tiếp theo / điều kiện | Liên quan |
|---|---|---|---|---|---|
| A1 | Nhận bàn giao LVL (QĐ 174): kiểm chỉ đọc → sửa lệch → commit đầu (PA-002, xong 0fd34f0) → kéo kế hoạch (Y-04) → Andy duyệt SRS / AIMS / kiến trúc (PA-001 — QĐ 16: SRS v2.0 · AIMS v2.0 · kiến trúc v1.0 APPROVED) | ✅ xong | Claude ALN, Andy quyết | XONG 2026-10-29: commit 0fd34f0 + kế hoạch 8fe18e7 + PA-001 APPROVED (QĐ 16) | — |
| A2 | Nhập dữ liệu bắt buộc: Hydro · LineVue ảnh · DS-005 / 006 · OVERHEAT_CERT (H) · SAM 3 · baseline A | ✅ xong | Claude, Andy duyệt | XONG 29/10 (ALN-DS-001…006, sha256 đủ, data_table 0 biến động). Nguồn ngoài DS-003 / 004 / Wire Rope / DS-007 = TUỲ CHỌN — chỉ tải khi FID-011 (e) cần (Andy duyệt tải) | a_data |
| S0 | Hồ sơ sống cho Andy: bảng dataset Excel tự cập nhật (data/DATASET_TABLE.xlsx — AIMS §13.2 D5) + sổ cái duy nhất toàn dự án (Andy_Note/Main reports/SO_CAI_AUTOLINE.md + Daily Reports.docx + pipeline.html — AIMS §11d) | ✅ xong | Claude, Andy yêu cầu | XONG 2026-10-30 (Tin #159 / #161–#165): Excel 9 sheet tự sinh cùng data_table.py; sổ cái mỗi mục ≥ 1 biểu đồ; cuối phiên hỏi Andy, không thì Claude tự ghi (§11d L7) | — |
| CV | Dựng CVAT riêng AutoLine (QĐ 13): org AUTOLINE + biến ALN_CVAT_* (PA-010) | ✅ xong | Andy | XONG 2026-10-29: org AUTOLINE (tách org linevue), đăng nhập ĐẠT — Claude kiểm V0 | — |
| F0 | Viết + duyệt FID đặc tả trước code: FID-000 thước đo → FID-001 chia gold Hydro → FID-003 chuẩn hoá + thu gọn khung → FID-002 bộ kiểm LineVue → FID-007 bộ lớp; FID-004 / 011 (P3) | ▶ đang làm | Claude → Andy duyệt | XONG: EXP-000 · EXP-010 · FID-000 APPROVED · CONS-010 DONE (QĐ 25 bỏ holdout Hydro) · FID-013 APPROVED. ĐANG — EXP-012 lượt 1 KHÔNG ĐẠT; EXP-013 DONE KHÔNG ĐẠT (N1 1,83 %), R08 bỏ qua (QĐ 35) (ALN-027 Done). FID-001 v1.0 APPROVED (QĐ 34), code chia + 12 test xong, tái lập đúng ứng viên, 6 kiểm 0 vi phạm (ALN-025). Tệp khoá đã commit (ALN-028 Done). TIẾP: FID-007 v0.5 → FID-002 → FID-003 · FID-005 song song. Sau đó FID-007 bộ lớp → FID-002 bộ kiểm LineVue → FID-003 | a_gold · a_frames · a_pipeline |
| A3 | Chép code theo NHU CẦU của FID / EXP kế tiếp (danh mục PL-A — SO_KE_THUA §A3): 3a hình học / chấm điểm / manifest trước, 3b khi chạy chia gold | ▶ đang làm | Claude | song song F0 + Andy vẽ; mỗi tệp danh sách kiểm 5 mục + cột CT-004 + SO_KE_THUA; N7 run_exp không ghi đè | a_good |
| A4 | autoline.project.yaml: 7 nhãn gốc Hydro (không other — QĐ 18), mô tả / mức theo bảng S1 (ALN-REF-007) | … sau | Claude | đặc tả FID-007 chốt TRƯỚC khi Andy vẽ (CA-067); code sau; QĐ 2 / 7 / 9 | a_class |
| N1 | Thu gọn khung video (làm lại LVL-EXP-063): Hydro + LineVue, gom 3 video / mặt cáp — CPU | … sau | Claude | ngay sau FID-003 + phần hình học tối thiểu của 3a (không cần bộ lớp); README EXP-001 Andy duyệt; luật thắng: phủ vết ≥ 99 % Hydro / 100 % clip LineVue, giảm khung ≥ 50 % | a_frames |
| N2 | Gold: chia Hydro (FID-001, không holdout Hydro — QĐ 25) + Andy vẽ bộ kiểm LineVue 2 lượt (lượt 1 mù = mốc giờ S1-007; lượt 2 rà vết sót) → khoá sha256 | … sau | Claude (chia), Andy (vẽ) | sau N1 + FID-002 + CVAT (CV) + bộ lớp chốt; SONG SONG A3 / A4 + EXP-003 Qwen benchmark lúc GPU rảnh; QĐ 10 / 11 / 15 | a_gold |
| A5 | Stage 0 / 1: FID-014 khai báo lớp → EXP-014 thử sớm → lát mỏng EXP-004 (zero-shot trên 30–50 ảnh bộ kiểm đầu) → EXP-009 lớp mới → FID-008 / 009 (VLM → SAM 3 → OBB → CVAT, xếp hạng nháp) | … sau | Claude | lát mỏng ngay khi có 30–50 ảnh bộ kiểm; ALN-REF-008 §11b (prompt trung tính, 7 luật giữ; cả ảnh vs ô = EXP-005); SAM 3 = models/sam3; Andy chốt OPN-09 + Y-08 (khoá GPT) | a_vlm · a_sam3 · a_stage1 |
| N3 | Phân xử nguồn nháp: vẽ tay / A (chỉ tham chiếu — QĐ 12) / C trên bộ kiểm mới (FID-010, EXP-006) | … sau | Claude, Andy sửa nháp | sau A5 + mốc giờ; README luật thắng ghi trước (giờ −20 % so mốc, không giảm recall; thêm box xoá / vẽ thêm, % ảnh không nháp hữu ích) — Andy duyệt | a_vlm · a_stage1 |
| A6 | P3 + P4: kho gộp (FID-004) + EXP-002 cỡ ảnh + Stage 2 / model nền (FID-011) → giữ nếu tốt hơn trên phần chấm k-fold → pipeline (FID-012) → holdout một lần | … sau | Claude | sau N3; CS-009 / ACC-05; QĐ 15 / 19 | a_stage2 · a_pipeline |
| A7 | GitHub private vietsharescom/AutoLine (+ .gitattributes giữ nguyên byte source/ references/) | … sau | Andy confirm | sau A6; Andy confirm từng lần push | — |

### AutoLine — vòng tự gán nhãn (slide James 09/10) · project_id autoline (LineVue, chuẩn Hydro)
✅ 1 · ⚠️ 1 · ❌ 8 bước

| Bước | | FID | Thí nghiệm — số chính (tự lấy từ README) | Còn thiếu / ghi chú |
|---|---|---|---|---|
| 0. Kho dữ liệu + manifest (nhập từng nguồn) | ✅ | — | — | A2 xong 29/10: ALN-DS-001…006 + SAM 3 + baseline A, sha256 đủ, data/DATASET_TABLE.md (data_table.py); nguồn ngoài tải mạng = tuỳ chọn, chỉ nhập khi FID-011 (e) cần |
| 1. Define class (7 lớp Hydro — QĐ 18 không other) | ⚠️ | FID-007 v1.5 APPROVED · FID-014 v1.4 DONE | **EXP-016** v1.0 DONE: ĐẠT (Q1–Q5 đạt) → số M2–M4 dùng được làm HYDRO_DATA cho RPT-009 §2 — vẫn phải qua bài kiểm mù trước khi thành luật (QĐ 63). Không phê duyệt luật nào.<br>**EXP-017** v1.2 DONE: KHÔNG ĐẠT (FAIL) — so sánh chính đăng ký trước (QĐ 78): M2 không hơn M1; cả KTC của Δ nằm dưới 0. | Type có FID-007; anchors + prompts + class card chưa có (ALN-055 FID-014, ALN-056) — SRS-CS-001 / DATA-001; class_id = nhãn gốc chuyên gia Hydro (QĐ 2) |
| Thu gọn khung video | ❌ | — | **EXP-011** v1.0 DONE: KHÔNG ĐẠT (luật §2: T1 không đạt → phương pháp hỏng). Che phần đứng yên + tương quan pha trên cả ảnh không đo được độ dịch dọc cáp tin được, kể cả trên Hydro. Không dùng để thu gọn khung LineVue. Hệ quả: thu gọn khung (ALN-117 / EXP-001) cần dải cáp tìm trước…<br>**EXP-015** v0.1 DRAFT: _(chưa chạy)_ | N1 (thay LVL-EXP-063 DRAFT) — SRS-DATA-005; FID riêng chưa có mã (tách khỏi FID-003, QĐ 41); EXP-011 KHÔNG ĐẠT → dải cáp EXP-015 trước (QĐ 53) |
| 2. Gold set + split theo vết | ❌ | FID-001 v1.3 DRAFT · FID-002 v0.3 DRAFT · FID-006 v1.0 APPROVED · FID-013 v1.1 APPROVED | **EXP-000** v1.0 DONE: ĐẠT (theo luật cả lượt README §2): T1 khớp 12 / 12 · T2 ĐẠT — ngưỡng 30 khung, 107 cụm · T3 có số · T4 / T7 có số · T6 có số (LineVue V3, có lý do) · T5 INCONCLUSIVE có lý do → FID-003 tự đo cỡ sợi + dải cáp.<br>**EXP-010** v1.3 DONE: ĐẠT (theo luật cả lượt §2): T1 khớp 9 / 9 · kiểm tổng T3 đúng · T2, T4–T6, T8 có số và có tệp · T9 S8 phủ 100 % · T7 áp xong luật.<br>**EXP-012** v1.1 DONE: Lượt 1: KHÔNG ĐẠT (T9 FAIL; T7, T8 INCONCLUSIVE). Không nới ngưỡng T9 sau khi thấy số. T7, T8, T9, Phần D, E, G thay bằng ALN-EXP-013; T1–T6 và phép chia ứng viên dùng cho FID-001.<br>**EXP-013** v1.1 DONE: KHÔNG ĐẠT (N1). Không nới ngưỡng. N2 và độ nét INCONCLUSIVE theo luật cả lượt, R08 vẫn CHƯA KIỂM, ALN-028 chưa khoá được. CA-007 giữ mở. | N2 vẽ mới bộ kiểm LineVue theo Hydro + chia lại gold Hydro (QĐ 10); split theo vết sau thu gọn khung — SRS-CS-002 / 003 / 009, DATA-004 / 005 / 012 |
| 3. VLM tìm vật (Qwen local / GPT khi được phép) | ❌ | FID-003 v1.2 APPROVED | **EXP-003** v1.0 APPROVED: Chưa ĐẠT: B1 đạt (2B chạy đủ cả 3 mức), B2 chưa đạt vì 4B INVALID RUN chưa giải thích. Status giữ APPROVED. | A5 — SRS-CS-004; đầu vào VLM chính thức = ảnh đã chuẩn hoá PASS (FID-003 §3.5, QĐ 41) |
| 4. SAM 3 mask → OBB | ❌ | — | — | A5 — SRS-CS-005; SAM 3 = models/sam3 (OPN-04 đóng) |
| 5. Good enough? (chấm trên gold) | ❌ | FID-000 v0.6 APPROVED · FID-005 v1.3 APPROVED | — | A3 chép score / decide — SRS-CS-006 |
| Stage 1 nháp → người sửa CVAT | ❌ | — | — | A5 — SRS-S1-001 / 002 |
| Stage 2 model pre-label + retrain | ❌ | — | — | A6 — SRS-S2-001…004 |
| Pipeline một người dùng (Phase 1) | ❌ | — | — | A6 — SRS-P1-001…003; chạy thử thật so với LVL |

<!-- AUTO:END -->

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-10-28 | Tạo ở A1 (LVL-RPT-041 §7.1 bước 4) — cách làm chép từ LVL-RPT-018 (LVL QĐ 57), nội dung viết mới; kế hoạch A1–A7 + N1 / N2 |
