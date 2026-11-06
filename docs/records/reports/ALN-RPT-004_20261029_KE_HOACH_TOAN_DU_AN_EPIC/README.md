# ALN-RPT-004 — Kế hoạch toàn dự án AutoLine theo epic: làm gì · Stage 0 / 1 / 2 · chi tiết từng epic · thứ tự · FID / EXP theo ISO
ID: ALN-RPT-004 | Version: v0.3 | Status: DRAFT | Date: 2026-10-29
Truy vết: SRS-CS-001, SRS-CS-002, SRS-S1-001, SRS-S2-001, SRS-P1-001, SRS-DATA-011
Owner: Andy Phan | Author: Claude AutoLine | Dự án: AutoLine (`project_id: autoline`)
Đọc cho: Andy (duyệt kế hoạch — CT-010, Andy tin #20). Căn cứ: **SRS v2.0 · AIMS v2.0 · kiến trúc v1.0 APPROVED** (QĐ 16) · kế hoạch `configs/pipeline_map.yaml` (ALN-REF-008 §6–§8) · [ALN-RPT-003](../ALN-RPT-003_20261029_DANH_MUC_DATASET_KE_HOACH_SU_DUNG/README.md) dữ liệu · SO_KE_THUA §A3 (PL-A). Chỉ chuẩn Hydro (QĐ 10 / 12).
Số mã FID / EXP dưới đây là **đề xuất** (V3) — cấp số thật khi tạo tệp (INDEX). Không ước giờ việc của Andy (CA-067).

---

## 0. Dự án làm gì (1 đoạn)
Dựng **pipeline tự gán nhãn lỗi dây cáp điện cao thế** theo 3 slide James: với mỗi lớp lỗi của mỗi dự án khách, máy tự tạo **nháp** (box + mask) → người chỉ **sửa** trong CVAT thay vì vẽ từ đầu → nhãn đã sửa dùng train model → model nháp tốt dần, công người giảm. Dự án đầu: dữ liệu **LineVue**, chuẩn lỗi **7 lớp chuyên gia Hydro-Québec**. **Thành công** = quy trình chạy đúng cổng (ACC-04 a) **và** nháp giúp người **giảm ≥ 20 % giờ vẽ, không giảm recall** (SRS-S1-004, ACC-04 b), đo trên gold không bao giờ train, số báo khách từ **holdout chạy một lần** (ACC-05).

## 0b. v0.2 — tối ưu theo phản biện (quyết định kỹ thuật QĐ 17)
Căn cứ: phản biện kế hoạch (linevue) + đánh giá GPT — nguyên văn + bảng đối chiếu ở [ALN-CONS-001](../../consultations/ALN-CONS-001_20261029_CONSULTATION_REPORT_PHAN_BIEN_KE_HOACH_LINEVUE_GPT.md) (trước ở `Andy_Note/`, tạm thời) — Claude AutoLine kiểm từng ý (Tin #49–#50, V0 trên repo). Nguyên tắc: **có số thật sớm nhất cho câu hỏi "nháp có giảm giờ người không"**, không chờ hết hạ tầng.
| Đổi | Vì sao (bằng chứng) |
|---|---|
| **+ FID-000 thước đo** trước mọi FID: ghép (tâm 1–1), IoU chính 0,5 theo E10 + số phụ, R@K, đơn vị đếm (vết / cặp vết-lớp), ngưỡng Good enough + INCONCLUSIVE + KTC — **Andy duyệt ngưỡng** | thước đổi giữa chừng ở LVL làm số trước / sau không so được (BH-TOP1); không để mỗi FID tự chốt ngưỡng cho vừa kết quả |
| **+ EXP-009 lớp mới** (giấu 1 lớp khỏi nguồn nháp, mô phỏng người gán bằng nhãn Hydro → không tốn giờ Andy) | slide 1 là cold start **cho lớp mới**; 7 lớp Hydro đều đã có dữ liệu |
| FID-002 bộ kiểm LineVue: **cỡ mẫu tính ngược từ KTC** theo lớp / video; **vẽ 2 lượt** (lượt 1 mù = mốc giờ; lượt 2 rà vết sót — gợi ý **không** từ model đang được đánh giá, BH-M4) | VALID 15 / GT3 24 ảnh ở LVL → nhiều INCONCLUSIVE; LineVue chỉ 18 nhóm video; task 44 LVL lộ vết sót |
| **Đường găng mới:** N1 ngay sau FID-003 + hình học 3a (không cần bộ lớp) · **Andy vẽ song song A3 / A4** · benchmark Qwen lúc GPU rảnh | V0 kế hoạch cũ: N1 "sau A3–A4", N2 "sau N1" → khoá sai chỗ. Điều kiện giữ: bộ lớp **chốt đặc tả** trước khi vẽ (CA-067) |
| **Lát mỏng sớm:** EXP-004 baseline A + zero-shot trên 30–50 ảnh bộ kiểm đầu → biết nhánh YES / NO | LVL: zero-shot FAIL, RF-DETR R@10 0,52 → nhiều khả năng NO; biết sớm để đầu tư đúng nhánh |
| **Chép code theo nhu cầu** của FID / EXP kế tiếp (PL-A = danh mục) | tránh hạ tầng trước tín hiệu |
| FID-004 kho gộp + EXP-002 cỡ ảnh → **P3 (E8)** | cả hai cần model đã train; để ở P1 làm P1 treo vô lý |
| **+ CV** dựng CVAT riêng (Andy, PA-010) vào kế hoạch · **PA-004 hỏi James** trước FID-004 / 011 | việc chặn đường găng chưa ai được giao; gộp train ảnh hưởng thiết kế P3 |
| A2 **xong**: nguồn ngoài (DS-003 / 004 / Wire Rope / DS-007) = **tuỳ chọn**, chỉ tải khi FID-011 cần | không để dataset tuỳ chọn làm tắc E1 |
| Cổng kiểm **bằng code** thay `tay` (tệp khoá holdout sha256, mốc giờ, lô Stage 1, test split_audit) · **+ G7** test 0 đường dẫn chạy sang dự án chỉ đọc | ACC-02 "kiểm bằng code"; GPT R5 |
| Trang tiến độ: hết "dữ liệu đến ." (C1), bước kho dữ liệu / SAM 3 khớp thật (C2 / C3), cột Liên quan HTML (C4), ghi "APPROVED = được bắt đầu, DONE = nghiệm thu" | lỗi Claude trên trang tự sinh |
| **Không áp:** quyền chỉ đọc mức OS cho LVL (Andy tin #51 "a"); số "626 test / 295 tệp" của GPT (cũ — LVL 625 + 2 skip) | — |
**Kết quả V0 lúc viết v0.2 (ảnh chụp, không cập nhật):** P0 **QUA** (E0 4 / 4 · E1 4 / 4) · P1 0 / 17 cổng · P2 0 / 5 · P3 0 / 5 · P4 0 / 3. **Hiện trạng sống: §0c** (tự sinh) · `docs/records/Andy_Note/Main reports/pipeline.html`.

## 0c. Hiện trạng + thứ tự FID / EXP — TỰ SINH (CT-015, không sửa tay)
Phần viết tay của báo cáo này (§0–§7) chỉ giữ **lý do + thiết kế**; trạng thái / cổng / thứ tự nằm dưới đây, sinh từ `configs/pipeline_map.yaml` mỗi lần mở phiên + `start` / `end`. `pytest` (test_progress) đỏ khi khối này cũ.
<!-- AUTO:BEGIN — sinh bởi scripts/progress.py, không sửa tay -->

Tự sinh từ `configs/pipeline_map.yaml` (`phases` / `epics` / `ke_hoach` / `thu_tu`) + README FID / EXP — chạy `python scripts/progress.py` (hook SessionStart · `start` 5b · `end` 4b). Sửa YAML, không sửa khối này.

### Phase → Epic → Cổng (hiện trạng)
| Phase | Epic | Cổng | | Bằng chứng |
|---|---|---|---|---|
| **P0** Chuẩn bị — nền ISO + kho dữ liệu — ✅ QUA | **E0** Nền ISO + nhận bàn giao (4 / 4 ✅) | SRS APPROVED (PA-001) | ✅ | docs/iso/SRS.md |
|  |  | AIMS_MANUAL APPROVED | ✅ | docs/iso/AIMS_MANUAL.md |
|  |  | SOFTWARE_ARCHITECTURE APPROVED | ✅ | docs/iso/SOFTWARE_ARCHITECTURE.md |
|  |  | A1 xong (commit đầu + kế hoạch YAML) | ✅ | ke_hoach A1: xong |
|  | **E1** Dữ liệu + EDA (bước 0–1, thêm) (6 / 6 ✅) | Hydro + LineVue nhập, có thẻ + manifest (data_sources.yaml) | ✅ | configs/data_sources.yaml |
|  |  | bảng kho tự cập nhật (data_table.py) có test canary | ✅ | tests/test_data_table.py |
|  |  | G7: 0 đường dẫn chạy sang dự án chỉ đọc (test, kiến trúc luật 4) | ✅ | tests/test_no_runtime_lvl.py |
|  |  | A2 xong (nguồn bắt buộc đã nhập; nguồn ngoài = tuỳ chọn) | ✅ | ke_hoach A2: xong |
|  |  | EXP-000 EDA-0 DONE (Hydro + LineVue) | ✅ | EXP-000 v1.0 DONE |
|  |  | EXP-010 EDA theo nhóm vết Hydro + cụm / đoạn good LineVue DONE | ✅ | EXP-010 v1.3 DONE |
| **P1** Cold start — thước đo + gold + code nền + Stage 0 (nháp đầu, cổng Good enough?, lớp mới) — ⏳ chưa qua | **E2** Define class — type · anchors · prompts (bước 2 · slide 1 bước 1) (2 / 2 ✅) | FID-007 bộ lớp 7 lớp Hydro DONE (chốt TRƯỚC khi Andy vẽ — CA-067) | ✅ | FID-007 v2.0 DONE |
|  |  | FID-014 khai báo lớp: class card + anchor + prompt DONE | ✅ | FID-014 v1.6 DONE |
|  | **E3** Chuẩn bị ảnh — chuẩn hoá + thu gọn khung (bước 3–4, thêm) (0 / 3) | FID-003 chuẩn hoá ảnh DONE (tách vùng cáp + bỏ thước, dải xanh, không mất lỗi) | ❌ | FID-003 v1.2 APPROVED |
|  |  | EXP-015 dải cáp LineVue DONE (mask Qwen → SAM 3, QĐ 53) | ❌ | EXP-015 v0.1 DRAFT |
|  |  | EXP-001 thu gọn khung LineVue DONE (phủ 100 % clip anomaly, giảm khung ≥ 50 % — QĐ 22 B1) | ❌ | EXP-001 chưa có tệp |
|  | **E4** Gold + thước đo (bước 5 · slide 1 bước 2) (1 / 9) | FID-000 thước đo DONE (ghép · IoU · đơn vị đếm · Good enough · INCONCLUSIVE) | ❌ | FID-000 v0.9 APPROVED |
|  |  | FID-001 chia gold Hydro DONE (5-fold theo cụm, không holdout Hydro — QĐ 25) | ❌ | FID-001 v1.3 DRAFT |
|  |  | phép chia 5-fold Hydro khoá (tệp khoá sha256) | ✅ | projects/autoline/split/split_hydro_lock.json |
|  |  | FID-002 bộ kiểm LineVue DONE (cỡ mẫu theo KTC + vẽ 2 lượt) | ❌ | FID-002 v0.4 DRAFT |
|  |  | holdout + bộ kiểm LineVue khoá (tệp khoá sha256) | ❌ | projects/autoline/gold/holdout_linevue_lock.json |
|  |  | mốc giờ vẽ tay có số (S1-007, lượt 1 vẽ mù) | ❌ | projects/autoline/reports/moc_gio_ve_tay.json |
|  |  | FID-005 code chấm + manifest DONE (đã nối) | ❌ | FID-005 v1.3 APPROVED |
|  |  | FID-006 khoá gold + cổng train DONE | ❌ | FID-006 v1.0 APPROVED |
|  |  | FID-013 bộ chặn rò DONE (nối điểm vào) | ❌ | FID-013 v1.2 APPROVED |
|  | **E5** Stage 0 — VLM → SAM 3 → Good enough? (bước 6–8 · slide 1 bước 3–5 · slide 3 mục 1–2) (0 / 6) | EXP-003 benchmark Qwen DONE (slide 3 mục 2) | ❌ | EXP-003 v1.0 APPROVED |
|  |  | EXP-014 thử Stage 0 sớm ~50 ảnh, xem bằng mắt DONE (slide 3 mục 1) | ❌ | EXP-014 chưa có tệp |
|  |  | FID-008 Stage 0 DONE (VLM → SAM 3 → OBB chạy thật V0) | ❌ | FID-008 v0.4 APPROVED |
|  |  | EXP-004 lát mỏng: zero-shot + model chỉ Hydro + cổng Good enough? trên gold LineVue DONE | ❌ | EXP-004 chưa có tệp |
|  |  | EXP-009 lớp mới (giấu 1 lớp) DONE — slide 1 | ❌ | EXP-009 chưa có tệp |
|  |  | ACC-04 (a) cổng đúng nhánh + (b) báo chất lượng nháp theo lớp — Andy đọc kết luận | ❌ | chờ người xác nhận |
| **P2** Stage 1 — lô ảnh, nháp, người sửa CVAT, phân xử nguồn nháp — ⏳ chưa qua | **E6** Stage 1 — lô + CVAT + phân xử nguồn nháp (bước 9 · slide 2 trên) (0 / 5) | FID-009 Stage 1 DONE (CVAT riêng QĐ 13) | ❌ | FID-009 v0.2 APPROVED |
|  |  | EXP-005 cả ảnh vs ô dải cáp DONE (S1-008) | ❌ | EXP-005 chưa có tệp |
|  |  | ≥ 1 lô chạy thật, nhãn đã sửa lưu (S1-001) | ❌ | projects/autoline/state/stage1_lo_001.json |
|  |  | FID-010 phân xử + mốc giờ DONE | ❌ | FID-010 chưa có tệp |
|  |  | EXP-006 vẽ tay / A / C DONE (giờ −20 %, không giảm recall — S1-004) | ❌ | EXP-006 chưa có tệp |
| **P3** Stage 2 — kho gộp + model nền + model dự án, retrain, giữ khi tốt hơn trên gold — ⏳ chưa qua | **E7** Stage 2 + kho gộp + model nền (bước 10 · slide 2 dưới) (0 / 5) | FID-004 kho gộp có phiên bản DONE (QĐ 4 / 19) | ❌ | FID-004 chưa có tệp |
|  |  | EXP-002 cỡ ảnh 48 vs 75 px DONE (cần model đã train) | ❌ | EXP-002 chưa có tệp |
|  |  | FID-011 Stage 2 + model nền DONE | ❌ | FID-011 chưa có tệp |
|  |  | EXP-007 giữ / bỏ trên phần chấm k-fold DONE | ❌ | EXP-007 chưa có tệp |
|  |  | gold không vào train — test split_audit có (pytest chặn commit khi đỏ) | ❌ | tests/test_split_audit.py |
| **P4** Pipeline một người dùng + bàn giao (holdout một lần) + GitHub — ⏳ chưa qua | **E8** Pipeline một người dùng + bàn giao + GitHub (bước 11 · slide 3 mục 3) (0 / 3) | FID-012 pipeline một lệnh DONE (chạy thật đầu → cuối — BO-03) | ❌ | FID-012 chưa có tệp |
|  |  | EXP-008 holdout chạy một lần DONE (ACC-05) | ❌ | EXP-008 chưa có tệp |
|  |  | A7 GitHub xong (Andy confirm push) | ❌ | ke_hoach A7: sau |

### Kế hoạch — việc tiếp (configs/pipeline_map.yaml `ke_hoach`, cập nhật 2026-11-02)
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
| S1 | CHẠY THỬ STAGE 0 (QĐ 89, Andy #648–#649 — kế hoạch trước, làm khi Andy nói “làm”): model nền RF-DETR Small 7 lớp train trên Hydro đã chuẩn hoá → đề xuất box + lớp trên 25–50 ảnh LineVue → đẩy lên CVAT → Andy sửa → đo box giữ / xoá / thêm, đổi lớp, phút / ảnh. **Cách A (Andy #661): train trên ảnh Hydro GỐC (RAW), chạy trên ảnh LineVue gốc — không chờ EXP-015; cho số đầu tiên cho T5 FID-003 (RAW vs tô nền).** B1 chép trọng số pretrain RF-DETR Small (LVL, 386 MB) + script dựng dữ liệu từ ảnh Hydro RAW (dải cáp → ô 512, ~4 ô / ảnh, train fold 1–4, valid fold 0) ~1 giờ · B2 chạy thử ngắn đo giây / bước + VRAM ~30 phút → ra thời gian train · B3 train checkpoint toàn Hydro (một model, chưa 5-fold) — máy, ước nửa ngày – 1 đêm · B4 script suy luận LineVue + đẩy CVAT ~1–2 giờ (song song B3) · B5 Andy sửa trên CVAT ~1 giờ. Mốc: sớm nhất 03/11, muộn nhất 04/11. EXP-004 5-fold theo lớp chạy sau, không chặn | … sau | Claude (B1–B4), Andy (B5) | DỪNG — PHIÊN 14 (Andy #689): kế hoạch EXP-018 viết sai, bỏ qua → KHÔNG chạy B3 (lỗi: Andy_Note/audit_v3_consolidated.md §4.6). Chờ Andy cho đổi Status README REJECTED (D12, ALN-134); giữ dataset_v2 + code dataset làm tham khảo. Thay bằng kế hoạch EV (E1–E3). QĐ 91 (D1 = i): S1 / model nền không nằm trong E1–E3; EXP-018 → REJECTED ở ALN-136. — Ghi cũ: B1 ĐANG CHẠY (2026-11-02): trọng số pretrain đã chép (sha d81979a9…) · scripts/s1_stage0.py dataset (thử 60 khung đạt) → B1 XONG: 5.834 ô 512 (train 4.690 · valid 1.144; 3.362 / 3.864 box vào ô — 502 box rơi ngoài ô / cắt < 50 %) → CHỜ README ALN-EXP-018 được duyệt rồi mới B2 / B3 train (luật 2). Song song: ALN-036 nghiệm thu đang chạy. ALN-038 hoãn sau S1 · ALN-124 hạ ưu tiên. Song song không chặn: T11c (Andy vẽ 10 ảnh) · báo cáo ALN-036 | a_vlm |
| EV | BẰNG CHỨNG E1–E3 (ALN-NEXT-EXECUTION-001, Andy #695 phiên 14 — CONS-028 F05 / F25 / F26 / F28): trả lời một câu — có bật GPT vẽ nháp trong gán nhãn LineVue không. ALN-134 Andy quyết D1–D12 → ALN-132 E1 GPT tìm vùng ×1 / ×2 (25 ảnh pilot LineVue nhãn Andy khoá + Hydro tách đã xem / chưa xem) ∥ ALN-031 E2 vẽ tay ~10 ảnh bấm giờ → ALN-133 pipeline v0 tối thiểu (nháp → CVAT → sửa → lấy → đếm thao tác + giờ) → ALN-071 lô sửa nháp ~20 ảnh MỚI (tên cũ E3) → cổng F26 (R = (T_assisted − T_manual) / T_manual, PASS khi cận trên KTC < −0,20) | ▶ đang làm | Claude (README E1, chuẩn bị E2 / E3, pipeline v0) · Andy (duyệt README, E2, E3) | QĐ 91 (Andy #697): kế hoạch v0.2 duyệt để CHUẨN BỊ, chưa duyệt chạy. Đang: ALN-132 README E1 + ALN-135 khoá tập E2 / E3 → Andy duyệt → chạy. D9 chờ số E2, D11 chờ số E1–E3. **THỐNG NHẤT phiên 19 (QĐ 112):** 20 ảnh E3 khoá = GOLD E3 (đã vẽ mù, không bấm giờ); đo giờ = bước 2b — E2 (T_manual) + lô sửa nháp ảnh MỚI (T_assisted), chỉ khi 2a gần ngang; nguồn: kế hoạch §00e. Ngoài phạm vi: retrain · auto-accept · active learning · model nền Hydro (trừ khi D1 khác) · nghiệm thu `_09` · EXP mới ngoài E1–E3 | a_vlm · a_good · a_stage1 |
| A5 | Stage 0 / 1: FID-014 khai báo lớp → EXP-014 thử sớm → lát mỏng EXP-004 (zero-shot trên 30–50 ảnh bộ kiểm đầu) → EXP-009 lớp mới → FID-008 / 009 (VLM → SAM 3 → OBB → CVAT, xếp hạng nháp) | … sau | Claude | lát mỏng ngay khi có 30–50 ảnh bộ kiểm; ALN-REF-008 §11b (prompt trung tính, 7 luật giữ; cả ảnh vs ô = EXP-005); SAM 3 = models/sam3; Andy chốt OPN-09 + Y-08 (khoá GPT) | a_vlm · a_sam3 · a_stage1 |
| N3 | Phân xử nguồn nháp: vẽ tay / A (chỉ tham chiếu — QĐ 12) / C trên bộ kiểm mới (FID-010, EXP-006) | … sau | Claude, Andy sửa nháp | sau A5 + mốc giờ; README luật thắng ghi trước (giờ −20 % so mốc, không giảm recall; thêm box xoá / vẽ thêm, % ảnh không nháp hữu ích) — Andy duyệt | a_vlm · a_stage1 |
| A6 | P3 + P4: kho gộp (FID-004) + EXP-002 cỡ ảnh + Stage 2 / model nền (FID-011) → giữ nếu tốt hơn trên phần chấm k-fold → pipeline (FID-012) → holdout một lần | … sau | Claude | sau N3; CS-009 / ACC-05; QĐ 15 / 19 | a_stage2 · a_pipeline |
| A7 | GitHub private vietsharescom/AutoLine (+ .gitattributes giữ nguyên byte source/ references/) | … sau | Andy confirm | sau A6; Andy confirm từng lần push | — |

### Thứ tự viết FID / EXP (`thu_tu` — cùng số = song song)
| # | Mã | Nội dung | Epic | Cần trước | Hiện trạng |
|---|---|---|---|---|---|
| 0 | ALN-EXP-000 | EDA-0 (CPU): video / khung / cụm anomaly / good, trùng, định dạng, cỡ sợi — Hydro + LineVue | E1 | — (cổng đầu E2, CT-013) | v1.0 DONE |
| 1 | ALN-EXP-010 | EDA theo nhóm vết Hydro S1–S7 (lớp / nhóm, box / nhóm, khung / lượt, trong lượt vs giữa lượt, độ nhạy split) + cụm / đoạn good LineVue | E1 | EXP-000 · Andy duyệt README + vùng đệm / holdout / k | v1.3 DONE |
| 1 | ALN-EXP-011 | LineVue: đo dịch chuyển dọc cáp (che phần đứng yên + tương quan pha, đối chứng Hydro) → khung trùng nội dung — tiền xử lý cho khách mới | E3 | Andy duyệt README; song song EXP-010 | v1.1 DONE |
| 1 | ALN-FID-000 | thước đo: ghép, IoU, R@K, đơn vị đếm, Good enough, INCONCLUSIVE, KTC | E4 | EXP-000 · Andy duyệt ngưỡng | v0.9 APPROVED |
| 2 | ALN-FID-001 | chia gold Hydro (5-fold theo cụm trên cả 193 nhóm, không holdout — QĐ 25) | E4 | FID-000 · EXP-010 | v1.3 DRAFT |
| 2 | ALN-EXP-012 | bộ kiểm rò + mô phỏng chia phương án B (CPU) → đặc tả 8 phần cho FID-001 v0.2 / ALN-028 | E4 | ALN-RPT-007 · QĐ 25–28 | v1.1 DONE |
| 2 | ALN-EXP-013 | vùng cáp theo thân nghiêng · gần trùng khác vai · thước lộ (thay T7–T9 EXP-012) | E3 | EXP-012 | v1.1 DONE |
| 3 | ALN-FID-003 | chuẩn hoá ảnh: tách vùng cáp + bỏ thước, dải xanh (S1–S5 + thu gọn khung cách (d) sang FID riêng — QĐ 41) | E3 | FID-000 · CT-014 | v1.2 APPROVED |
| 4 | ALN-FID-007 | bộ lớp — đặc tả 7 lớp Hydro (QĐ 18), chốt trước khi Andy vẽ | E2 | — | v2.0 DONE |
| 5 | ALN-EXP-015 | LineVue: dải cáp Qwen box → SAM 3 → mask + cờ (FID-003 v1.2 §3.2) trên ảnh không gold; nối bộ chặn R16 / R17 lần đầu — đầu vào thu gọn khung (QĐ 53) | E3 | Andy duyệt README · EXP-011 | v0.1 DRAFT |
| 5 | ALN-EXP-001 | thu gọn khung LineVue (CPU) — giảm công vẽ, 100 % clip anomaly; Hydro không thu gọn (QĐ 22 B1) | E3 | FID-003 · EXP-011 | chưa có tệp |
| 5 | ALN-FID-002 | bộ kiểm LineVue (video holdout, cỡ mẫu KTC, vẽ 2 lượt, mã vết xuyên khung, 3 trạng thái nhãn, tập sạch đã xác nhận CT-019) — song song, không chờ EXP-011 (QĐ 22 B3) | E4 | FID-000 · CV | v0.4 DRAFT |
| 7 | ALN-FID-005 | chép code đợt 3a theo nhu cầu + run_exp không ghi đè (N7) | E4 | song song | v1.3 APPROVED |
| 7 | ALN-FID-006 | chép code đợt 3b (store / gold / split / split_audit) | E4 | FID-001 · FID-005 | v1.0 APPROVED |
| 7 | ALN-FID-013 | bộ chặn rò (ALN-047): đợt A hàm + test; nối dây theo 3b / 3c / train | E4 | ALN-RPT-007 | v1.2 APPROVED |
| 8 | ALN-EXP-003 | benchmark Qwen (giây / ảnh, VRAM) | E5 | GPU rảnh | v1.0 APPROVED |
| 8 | ALN-EXP-004 | lát mỏng: zero-shot (baseline chính, QĐ 29) + model chỉ train Hydro (QĐ 22 B4) + cổng Good enough? trên gold LineVue | E5 | 30–50 ảnh bộ kiểm · FID-005 / 006 · FID-014 | chưa có tệp |
| 8 | ALN-FID-014 | khai báo lớp: class card + anchor + prompt (slide 1 bước 1) | E2 | Andy cho viết | v1.6 DONE |
| 8 | ALN-EXP-014 | thử Stage 0 sớm ~50 ảnh, Qwen + GPT, xem bằng mắt (slide 3 mục 1) | E5 | FID-014 | chưa có tệp |
| 9 | ALN-EXP-009 | lớp mới (giấu 1 lớp, mô phỏng người gán bằng nhãn Hydro) | E5 | EXP-004 | chưa có tệp |
| 9 | ALN-FID-008 | Stage 0 (VLM → SAM 3 → OBB) | E5 | EXP-004 | v0.4 APPROVED |
| 10 | ALN-FID-009 | Stage 1 (lô + CVAT riêng) | E6 | FID-008 | v0.2 APPROVED |
| 10 | ALN-EXP-005 | cả ảnh vs ô dải cáp (S1-008) | E6 | FID-008 | chưa có tệp |
| 11 | ALN-FID-010 | phân xử + mốc giờ (+ box xoá / thêm, % ảnh không nháp hữu ích, VRAM, chi phí API) | E6 | mốc giờ | chưa có tệp |
| 11 | ALN-EXP-006 | vẽ tay / A / C (giờ −20 %, không giảm recall) | E6 | FID-010 | chưa có tệp |
| 12 | ALN-FID-004 | kho gộp có phiên bản (QĐ 4 / 19) | E7 | nhãn LineVue vẽ mới | chưa có tệp |
| 12 | ALN-EXP-002 | cỡ ảnh 48 vs 75 px | E7 | model đã train | chưa có tệp |
| 13 | ALN-FID-011 | Stage 2 + model nền | E7 | FID-004 | chưa có tệp |
| 13 | ALN-EXP-007 | giữ / bỏ trên phần chấm k-fold | E7 | FID-011 | chưa có tệp |
| 14 | ALN-FID-012 | pipeline một lệnh | E8 | E7 | chưa có tệp |
| 14 | ALN-EXP-008 | holdout chạy một lần | E8 | FID-012 | chưa có tệp |

<!-- AUTO:END -->

## 1. Cold start · Stage 0 · Stage 1 · Stage 2 là gì
```
                ┌──────────────── COLD START (một lần cho mỗi lớp, mỗi dự án — SL1) ────────────────┐
 Khai báo lớp ─▶│ Gold (người gán, KHÔNG BAO GIỜ train) ─▶ STAGE 0: nguồn nháp tìm vật → SAM 3 mask   │
 (7 lớp Hydro)  │                                          ─▶ "Good enough?" chấm nháp trên gold        │
                └──────────── YES: nháp dùng được ──────────────── NO: người gán từ đầu ───────────────┘
                                    ▼                                         ▼
 STAGE 1 (chưa có model pre-label — SL2): lô ảnh → nháp → người sửa CVAT → lưu nhãn → "đủ nhãn để train?" ──(chưa)──┐
                                    │ (đủ)                                                                      └─ lô tiếp
                                    ▼
 STAGE 2 (có model — SL2): train model v1 trên nhãn đã kiểm (trừ gold) → model nháp → người sửa → N nhãn mới → retrain
                           → **giữ model chỉ khi tốt hơn trên gold** (phần chấm k-fold — QĐ 15) → lặp
 BÀN GIAO: pipeline khoá → chạy **holdout một lần** → số báo khách (CS-009, ACC-05)
```
| Bước | Là gì | Nguồn nháp | Người làm gì | SRS |
|---|---|---|---|---|
| **Cold start** | lần đầu một lớp vào dự án: khai lớp + gold + thử nháp | — | gán gold (Hydro có sẵn; LineVue Andy vẽ) | CS-001…010 |
| **Stage 0** | **bước nháp của cold start** (không phải giai đoạn riêng): tìm vật → mask → chấm "Good enough?" | **zero-shot Qwen / GPT luôn chạy** (cổng + lớp mới hoàn toàn) · **model nền** chỉ khi qua cổng LineVue | không — máy chấm trên gold | CS-004…006 · P1-006 · S1-003 |
| **Stage 1** | chưa có model riêng dự án: xử lý **theo lô**, người sửa nháp | nguồn thắng ở Stage 0 (hoặc người gán từ đầu nếu NO); xếp hạng nháp (R@10) | sửa nháp trong CVAT (riêng AutoLine — QĐ 13) | S1-001…008 |
| **Stage 2** | có model riêng dự án: model nháp → sửa → retrain khi đủ N nhãn mới | **model dự án** (khởi từ model nền) | sửa nháp | S2-001…004 |
| **Model nền** | model train trên **kho gộp** (Hydro + LineVue vẽ mới + ngoài) — dùng cho mọi dự án sau | — | — | DATA-011 / 013 · S1-003 |
Nhánh dự phòng khi không nguồn nào qua cổng = **người tự gán** (QĐ 12).

## 1b. Epic thuộc phase nào + cổng qua phase (Andy tin #48 — hệ thống tự đánh giá)
**Nguồn sống:** `configs/pipeline_map.yaml` (`phases` / `epics` / `cong`) → `scripts/progress.py` tự đánh giá cổng từ repo → HTML `docs/records/Andy_Note/Main reports/pipeline.html` + khối tự động [ALN-RPT-001](../ALN-RPT-001_20261028_BAN_DO_PIPELINE/README.md). Tự chạy mỗi lần mở phiên (hook SessionStart) + `start` / `end`; commit bị chặn nếu bản sinh cũ.
| Phase | Slide | Epic | Qua phase khi |
|---|---|---|---|
| **P0** Chuẩn bị | — | E0 nền tảng · E1 kho dữ liệu | SRS / AIMS / kiến trúc APPROVED · A1 xong · dữ liệu có thẻ + manifest · A2 xong |
| **P1** Cold start (gồm **Stage 0** + lớp mới) | SL1 | E2 thước + gold · E3 chuẩn hoá + thu gọn khung · E4 code nền + bộ lớp · **E5 Stage 0 + lớp mới** | **FID-000** / 001 / 002 / 003 / 005 / 006 / 007 / 008 DONE · EXP-001 / 003 / 004 / **009** DONE · tệp khoá holdout Hydro + LineVue · mốc giờ có số · ACC-04 (a)(b) |
| **P2** Stage 1 | SL2 | E6 lô + CVAT · E7 phân xử | FID-009 / 010 DONE · EXP-005 / 006 DONE (giờ −20 %, không giảm recall) · tệp lô Stage 1 đầu |
| **P3** Stage 2 | SL2 | E8 kho gộp + Stage 2 + model nền | **FID-004** / 011 DONE · **EXP-002** / 007 DONE · test split_audit có |
| **P4** Bàn giao | SL3 | E9 pipeline + holdout + GitHub | FID-012 DONE · EXP-008 holdout một lần DONE · A7 |
**Luật:** epic XONG khi **mọi** cổng ✅; phase QUA khi **mọi** epic trong phase XONG. Làm song song được (vd E4 3a cùng E2), nhưng **không báo "qua"** khi cổng chưa đạt. Cổng `tay` chỉ đổi khi có người xác nhận (ghi `xac_nhan` + tin #). FID "đạt" = **DONE** (đã làm + kiểm), không phải mới APPROVED. Hiện trạng: **§0c** (tự sinh).

## 2. Danh sách epic
Trạng thái từng epic: **§0c** (tự sinh).
| Epic | Tên | Giai đoạn (`pipeline_map`) |
|---|---|---|
| **E0** | Nền tảng + nhận bàn giao | A1 |
| **E1** | Kho dữ liệu | A2 |
| **E2** | Gold + thước đo | F0 (a)(b) · N1 · N2 |
| **E3** | Chuẩn hoá ảnh + thu gọn khung | F0 (c) |
| **E4** | Code nền + bộ lớp | A3 (3a / 3b) · A4 |
| **E5** | Cold start / Stage 0 + lớp mới | A5 (3c) |
| **E6** | Stage 1 — lô + CVAT | A5 (3c) |
| **E7** | Phân xử nguồn nháp | N3 · F0 (f) |
| **E8** | Stage 2 + kho gộp + model nền | A6 (3d) · F0 (d)(e) |
| **E9** | Pipeline một người dùng + bàn giao + GitHub | A6 · A7 |

## 3. Chi tiết từng epic
Mỗi việc **code** có FID APPROVED trước (AIMS §3 ③); mỗi **phép đo** có README EXP APPROVED trước, chạy bằng `run_exp.py` (E2). Bài học áp dụng ghi `ALN-REF-008 BH-…`.

### E0 — Nền tảng + nhận bàn giao
Đã có: khung ISO · SRS / AIMS / kiến trúc APPROVED · hook nhắc / chặn · 28 test · kế hoạch YAML · ALN-REF-001…009 · ALN-RPT-001…004.

### E1 — Kho dữ liệu
| Việc | Đầu ra | Cổng xong | FID / EXP | Ai |
|---|---|---|---|---|
| ✅ nhập Hydro · LineVue · DS-005 / 006 · OVERHEAT_CERT · SAM 3 · baseline A | `data/raw/*` + manifest + ALN-DS-001…006 | sha256 đủ (V0 29/10) | — (nhập, AIMS D1) | Claude |
| ✅ bảng kho tự cập nhật | `data/DATASET_TABLE.md` · `data_table.py` | 0 biến động | — (công cụ D5) | Claude |
| lọc ảnh trùng LineVue (LVL ghi 11 ảnh) | danh sách trùng + ghi thẻ ALN-DS-003 | kiểm lại V0 | trong FID (c) | Claude |
| tải lại DS-003 / 004 (Wire Rope · araz · kinectrics **đã nhập 29/10** — ALN-DS-007…009, CA-002) | thẻ DS mới | sha256 so bằng chứng | — | Claude, **Andy duyệt tải** |
| Andy | — | — | — | duyệt tải mạng · PA-010 CVAT riêng |

### E2 — Gold + thước đo (đường găng)
| # | Việc | Đầu ra | Cổng xong | FID / EXP | Ai |
|---|---|---|---|---|---|
| 1 | **Chia gold Hydro**: tách **holdout ~15 % vết** trước, phân tầng đa nhãn, khoá sha256; còn lại k-fold theo vết nguyên khối; sổ lượt đọc | `projects/autoline/gold/hydro_split_v1.json` + sha256 · test giao nhau = 0 | Andy duyệt FID · test xanh · holdout khoá | **ALN-FID-001** (a) · cần code 3b `split` / `split_audit` (E4) | Claude |
| 2 | **Thu gọn khung video** (Hydro + LineVue) | khung đại diện + bảng phủ vết | phủ vết ≥ 99 % Hydro / 100 % clip LineVue, giảm khung ≥ 50 % (luật thắng ghi trước) | **ALN-EXP-001** (N1) + code trong FID (c) | Claude, Andy duyệt README |
| 3 | **Bộ kiểm LineVue vẽ mới**: chọn ảnh sau N1 · holdout LineVue (đề xuất trọn video `new_inspection_14`) · task CVAT riêng · luật gán S1 + DEC-001 | nhãn bộ kiểm + sha256 · sổ giờ vẽ (phút / ảnh, phút / vết) | khoá trước mọi so sánh nguồn nháp | **ALN-FID-002** (b) | Claude chuẩn bị, **Andy vẽ mù** |
| 4 | Mốc giờ vẽ tay (S1-007) | số phút / vết theo lớp | đo cùng lúc với #3 | trong FID-002 | Andy vẽ, Claude ghi |
Cổng E2: holdout Hydro + LineVue khoá · bộ kiểm LineVue khoá · mốc giờ có số. **Rủi ro:** bent / welded / long scratch < 30 vết → "chưa đủ kết luận" (QĐ 11).

### E3 — Chuẩn hoá ảnh + kho gộp
| # | Việc | Đầu ra | Cổng xong | FID / EXP |
|---|---|---|---|---|
| 1 | Chuẩn hoá S1–S5: xoay dọc · cắt dải cáp + lề · **sợi ≈ 75 px** (đo sợi từng ảnh) · che dải xanh Hydro · gom 3 video / mặt cáp | module chuẩn hoá + test | test tỉ lệ / toạ độ (BH-P2) | **ALN-FID-003** (c) |
| 2 | Thí nghiệm cỡ ảnh 48 vs ~75 px (QĐ 14) | bảng recall vết nhỏ + R@10 | luật thắng ghi trước | **ALN-EXP-002** (sau E2 #3) |
| 3 | Kho gộp có phiên bản v1 → v4 | `projects/autoline/kho/vN/` manifest + `usage` | chỉ `train_candidate`, 0 gold (test) | **ALN-FID-004** (d) |

### E4 — Code nền + bộ lớp (chép LVL theo PL-A)
| # | Việc | Module | Cổng xong | FID |
|---|---|---|---|---|
| 1 | Đợt **3a** hạ tầng | geometry masks score data manifest prep fuse provenance monitor | 5 mục / tệp · test xanh · grep tên cũ = 0 · `score` IoU tham số mặc định 0,5 | **ALN-FID-005** |
| 2 | Đợt **3b** dự án + gold | project store gold split split_audit score_mask decide | như trên + khoá gold `IsolationError` + `split_audit` (CS-003) | **ALN-FID-006** (trước E2 #1 chạy thật) |
| 3 | Bộ lớp | `configs/projects/autoline.project.yaml`: 7 lớp Hydro (không `other` — QĐ 18) | diff = ALN-REF-007 §3.1 | **ALN-FID-007** (A4) |
| 4 | `run_exp.py` không ghi đè + chặn code bẩn (N7, BH-P4) | `scripts/run_exp.py` | test | trong FID-005 |

### E5 — Cold start / Stage 0
| # | Việc | Đầu ra | Cổng xong | FID / EXP |
|---|---|---|---|---|
| 1 | Chép đợt 3c phần Stage 0: `anchors` `class_card` `vlm_run` `sam3_run` `sam3_mode` `qwen_verify` `region` `stage0` (+ hàm lấy từ `stage0_e2e`, bỏ `mold`) | module + test (prompt snapshot BH-P5) | chạy thật V0 (log, model nạp, số ảnh — BH-P1) | **ALN-FID-008** |
| 2 | Benchmark Qwen (2B / 4B, fp16 / NF4, giây / ảnh, VRAM — GPU 6 GB) | bảng tốc độ + độ chính xác box | thử khô trước (BH-P3) | **ALN-EXP-003** (P1-005) |
| 3 | Zero-shot Qwen (+ GPT nếu Andy duyệt Y-08) trên bộ kiểm LineVue + cổng "Good enough?" | P / R / F1 @ IoU 0,5 theo lớp + quyết YES / NO | ngưỡng ghi trước (OPN-07) · ACC-04 (a)(b) | **ALN-EXP-004** (P1-004 / 006, CS-006) |

### E6 — Stage 1 — lô + CVAT
| # | Việc | Đầu ra | Cổng xong | FID / EXP |
|---|---|---|---|---|
| 1 | Chép 3c phần Stage 1: `cvat_client` (`ALN_CVAT_*`), `stage1` (`aln_checklist`), `fuse`, `rfdetr_tiles` | đẩy / kéo lô CVAT riêng; lưu nhãn đã sửa | chạy thật 1 lô nhỏ | **ALN-FID-009** |
| 2 | Xếp hạng nháp R@10 + "đủ nhãn để train?" (đếm **vết độc lập** theo lớp — BH-D8) | báo cáo lô | ngưỡng ghi trước | trong FID-009 · OPN-07 |
| 3 | Cả ảnh vs ô dải cáp (S1-008) | bảng R@10 | luật thắng ghi trước; không mặc định | **ALN-EXP-005** |
| Andy | sửa nháp từng lô trong CVAT (ghi giờ) | | | |

### E7 — Phân xử nguồn nháp
| # | Việc | Cổng xong | FID / EXP |
|---|---|---|---|
| 1 | So **vẽ tay (mốc E2 #4) / A (baseline, chỉ tham chiếu — QĐ 12) / C (model nền / zero-shot)** trên bộ kiểm LineVue | luật thắng ghi trước: **giờ người −20 %, không giảm recall lớp trọng yếu**; chênh nhỏ → INCONCLUSIVE | **ALN-FID-010** (f) thiết kế đo giờ · **ALN-EXP-006** |
Kết quả quyết **nguồn nháp mặc định** của Stage 1 (S1-004) và đánh giá ACC-04 (b).

### E8 — Stage 2 + model nền
| # | Việc | Đầu ra | Cổng xong | FID / EXP |
|---|---|---|---|---|
| 1 | Chép 3d: `stage2` `stage2_rfdetr` `stage2_rfdetr_tile` `stage2_models` (RF-DETR) `batch_select` `data_roles` `promotion` | train / retrain / promotion | test đơn vị đếm (BH-D6) | **ALN-FID-011** (e) |
| 2 | Model nền trên kho gộp vN + model dự án; cổng LineVue | checkpoint + `provenance` (nguồn, licence, bản kho) | gold không vào train (code) · gộp train do Andy + Claude quyết (QĐ 19 — PA-004 đóng) | trong FID-011 |
| 3 | Giữ / bỏ model: trung bình phần chấm **k-fold** + sổ lượt đọc (QĐ 15) | sổ giữ / bỏ | không chọn trên phần chấm | **ALN-EXP-007** |

### E9 — Pipeline một người dùng + bàn giao + GitHub
| # | Việc | Cổng xong | FID / EXP |
|---|---|---|---|
| 1 | **Viết lại** `pipeline` một lệnh nối E1–E8 (không chép nguyên LVL) | chạy thật đầu → cuối trên ảnh LineVue (BO-03, model gọi thật) | **ALN-FID-012** (P1-001…003) |
| 2 | Chạy **holdout một lần** (Hydro chỉ số chung 7 lớp + LineVue) → báo cáo khách | sổ lượt đọc holdout = 0 trước đó (K5) | **ALN-EXP-008** (CS-009, ACC-05) |
| 3 | GitHub private `vietsharescom/AutoLine` (+ `.gitattributes` giữ nguyên byte `source/` `references/` trước khi clone máy khác) | Andy confirm từng push | — (A7) |

## 4. Thứ tự + phụ thuộc — **v0.2 (thay sơ đồ cũ dưới)**
```
E0 · E1 (P0)
 ├─▶ EXP-000 EDA-0 (CPU) ─▶ FID-000 thước đo ─▶ FID-001 chia gold Hydro ─▶ (cần 3b) chạy chia + khoá holdout Hydro
 ├─▶ FID-003 chuẩn hoá + thu gọn khung ─▶ EXP-001 N1 (CPU) ─▶ FID-002 bộ kiểm LineVue ─┐
 ├─▶ FID-007 bộ lớp (đặc tả, 7 lớp — QĐ 18) ────────────────────────────────────────────┤
 ├─▶ CV CVAT riêng (Andy) ──────────────────────────────────────────────────────────────┤
 │                                                     Andy vẽ lượt 1 mù (= mốc giờ) ◀──┘   ∥ Claude: chép code theo nhu cầu (3a / 3b) + EXP-003 Qwen benchmark
 │                                                     ─▶ 30–50 ảnh đầu: EXP-004 lát mỏng (baseline A + zero-shot) → biết YES / NO
 │                                                     ─▶ Andy lượt 2 rà vết sót → khoá bộ kiểm + holdout LineVue
 ├─▶ EXP-009 lớp mới · FID-008 Stage 0 ─▶ FID-009 Stage 1 + EXP-005 ─▶ FID-010 + EXP-006 phân xử     (P1 → P2)
 └─▶ (QĐ 19 Andy + Claude quyết gộp train) ─▶ FID-004 kho gộp · EXP-002 cỡ ảnh · FID-011 Stage 2 / model nền · EXP-007 ─▶ FID-012 pipeline ─▶ EXP-008 holdout một lần ─▶ A7
```
**Đường găng v0.2:** EXP-000 → FID-000 → FID-003 → EXP-001 → FID-002 → **Andy vẽ lượt 1** → EXP-004 lát mỏng. A3 / A4 **không** còn trên đường găng.

### 4-cũ. Thứ tự v0.1 (giữ để truy vết)
```
E0 ✅ ─▶ E1 ▶ ─┬─▶ FID-001 (chia gold, đặc tả) ─┐
              ├─▶ FID-005 3a ─▶ FID-006 3b ─────┴─▶ chạy chia Hydro + khoá holdout (E2 #1)
              ├─▶ FID-003 (c) ─▶ EXP-001 thu gọn khung (E2 #2) ─▶ FID-002 bộ kiểm LineVue ─▶ Andy vẽ + đo giờ (E2 #3–4)
              └─▶ FID-007 bộ lớp (A4)
   E2 xong ─▶ FID-008 Stage 0 ─▶ EXP-003 benchmark Qwen ─▶ EXP-004 zero-shot + cổng
           ─▶ FID-009 Stage 1 (CVAT riêng) ─▶ EXP-005 cả ảnh vs ô · EXP-002 cỡ ảnh
           ─▶ FID-010 + EXP-006 phân xử (cần mốc giờ E2 #4)
           ─▶ FID-004 kho gộp ─▶ FID-011 Stage 2 + model nền ─▶ EXP-007 giữ / bỏ k-fold
           ─▶ FID-012 pipeline ─▶ EXP-008 holdout một lần ─▶ A7 GitHub
```
**Đường găng:** FID-001 / 005 / 006 → chia gold → FID-003 + EXP-001 → **Andy vẽ bộ kiểm LineVue** → EXP-004 / 006. **Làm song song được:** FID-001 ∥ FID-005 (3a) ∥ FID-003 ∥ FID-007.

## 5. Danh sách FID / EXP theo thứ tự viết
Từ v0.3: danh sách sống = `configs/pipeline_map.yaml` `thu_tu` → bảng **§0c** (kèm hiện trạng từng mã). Bảng v0.2 chuyển nguyên vào YAML, cộng **EXP-000 EDA-0** ở vị trí 0 (CT-013) và "cần trước" của FID-004 đổi từ PA-004 sang QĐ 19. Mọi mã ở cổng epic phải có trong `thu_tu` (`progress.py --check` đỏ nếu thiếu).

### 5-cũ. Danh sách v0.1 (giữ để truy vết)
| Thứ tự | Mã (đề xuất) | Nội dung | Epic | Cần trước |
|---|---|---|---|---|
| 1 | ALN-FID-001 | chia gold Hydro — holdout trước + k-fold (QĐ 15) | E2 | SRS v2.0 ✅ |
| 2 | ALN-FID-005 | chép code đợt 3a + `run_exp` N7 | E4 | — |
| 3 | ALN-FID-006 | chép code đợt 3b (store / gold / split) | E4 | FID-001 · FID-005 |
| 4 | ALN-FID-003 | chuẩn hoá S1–S5 + thu gọn khung + dải xanh (c) | E3 | FID-005 |
| 5 | ALN-FID-007 | bộ lớp `autoline.project.yaml` (A4) | E4 | câu `other` |
| 6 | ALN-EXP-001 | thu gọn khung (N1) | E2 | FID-003 |
| 7 | ALN-FID-002 | bộ kiểm LineVue vẽ mới + đo giờ (b) | E2 | EXP-001 · PA-010 CVAT |
| 8 | ALN-FID-008 / EXP-003 / EXP-004 | Stage 0 + benchmark Qwen + zero-shot cổng | E5 | E2 |
| 9 | ALN-FID-009 / EXP-005 / EXP-002 | Stage 1 + cả ảnh vs ô + cỡ ảnh | E6 / E3 | FID-008 |
| 10 | ALN-FID-010 / EXP-006 | phân xử + mốc giờ (f) | E7 | E2 #4 · E6 |
| 11 | ALN-FID-004 | kho gộp có phiên bản (d) | E3 | FID-003 · nhãn LineVue vẽ mới |
| 12 | ALN-FID-011 / EXP-007 | Stage 2 + model nền (e) | E8 | FID-004 · PA-004 |
| 13 | ALN-FID-012 / EXP-008 | pipeline + holdout một lần | E9 | E8 |
Ghi chú: 6 FID (a)–(f) của bàn giao = FID-001 (a) · 002 (b) · 003 (c) · 004 (d) · 011 (e) · 010 (f); thêm 005 / 006 / 007 / 008 / 009 / 012 vì **mọi đợt code** cần FID (AIMS §3).

## 6. Andy cần làm / quyết theo epic
| Epic | Andy |
|---|---|
| E1 | duyệt tải DS-003 / 004 (khi cần) · ~~PA-010 tạo CVAT riêng~~ — xong 29/10 (org `AUTOLINE`) |
| E2 | duyệt FID-001 / 002 · README EXP-001 · **vẽ mù bộ kiểm LineVue** · holdout LineVue = `new_inspection_14`? |
| E4 | ~~câu `other`~~ — **đã chốt QĐ 18: bỏ, chỉ 7 lớp Hydro** |
| E5 | Y-08 khoá GPT (tiêu tiền) · OPN-09 RT-DETR · ngưỡng "Good enough?" (OPN-07) |
| E6 | sửa nháp từng lô · ngưỡng "đủ nhãn" (OPN-07) |
| E7 | duyệt README phân xử (luật thắng) |
| E8 | ~~PA-004 hỏi James gộp train~~ — QĐ 19: Andy + Claude quyết · N retrain (OPN-07) |
| E9 | confirm chạy holdout · confirm push GitHub |

## 7. Đề xuất cập nhật hệ thống (khi Andy duyệt kế hoạch này)
- ~~`configs/pipeline_map.yaml`: thêm danh sách FID / EXP dự kiến theo epic~~ — **xong v0.3** (`thu_tu` + khối §0c, CT-015). Còn: trường `epic` cho từng mục `ke_hoach` (epic đã trỏ `ke_hoach` — chưa cần).
- PROJECT_STATUS "VIỆC CẦN LÀM TIẾP" bám thứ tự §5.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.3 | 2026-10-29 | **Tự cập nhật** (CT-015, Andy tin #80): + §0c khối AUTO do `progress.py` sinh (Phase → Epic → từng cổng · `ke_hoach` · `thu_tu` FID / EXP kèm hiện trạng); bảng §5 v0.2 → `pipeline_map.yaml` `thu_tu` (+ EXP-000); bỏ trạng thái viết tay (§1b, §2, dấu ở E0–E2, §4); QĐ 19 thay PA-004 (E8, §4, §6); CVAT xong (§6) |
| v0.2 | 2026-10-29 | Tối ưu theo phản biện linevue.md + GPT.md (QĐ 17 — Claude quyết kỹ thuật; Andy tin #49–#51): §0b · + FID-000 · + EXP-009 lớp mới · đường găng mới (§4) · FID-004 / EXP-002 → P3 · lát mỏng · CV · A2 xong · cổng code + G7 · danh sách §5 v0.2 |
| v0.1 | 2026-10-29 | Tạo (CT-010 — Andy tin #20 "kế hoạch toàn bộ dự án làm gì? epic nào? stage 0, 1, 2 là gì chi tiết trong từng epic là gì trước khi là gì phải có fid theo iso" · tin #47 "commit xong CT-010") |
