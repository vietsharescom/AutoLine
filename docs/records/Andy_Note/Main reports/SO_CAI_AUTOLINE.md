# SỔ CÁI AUTOLINE — sổ cái chính toàn dự án (LVL 09/10 → AutoLine 28/10 → nay)
Chủ sổ: Andy Phan | Người ghi: Claude AutoLine | Mở sổ: 2026-10-30 (Andy Tin #161; gộp sổ LVL Tin #164) | Luật ghi: [AIMS_MANUAL §11d](../../../iso/AIMS_MANUAL.md)
**Đây là sổ cái DUY NHẤT của dự án** (Andy Tin #164 "gom chung 1 sổ"). **Sổ này cập nhật liên tục, cùng lượt khi có thay đổi (QĐ 66); máy chặn khi thiếu.** Bản Word [Daily Reports.docx](Daily%20Reports.docx) chỉ sinh khi Andy yêu cầu (`python scripts/md_to_docx.py SO_CAI_AUTOLINE.md "Daily Reports.docx"`). Không sửa tay bản Word. Trang tiến độ Phase → Epic → Cổng (tự sinh mỗi lần mở phiên): [pipeline.html](pipeline.html).
**Cấu trúc:** Phần A = toàn dự án (bảng tổng + hành trình) · Phần B = sự kiện AutoLine, mã **`SC-YYYYMMDD-NN`**, mới nhất trên cùng · Phần B2 = giai đoạn LVL 09/10 → 29/10 (ghi bù từ sổ LVL, V1) · Phần C = danh mục thư mục hình. **Mỗi mục có ít nhất 1 hình / biểu đồ** trong thư mục `figs/<mã mục>_<TÊN>/`, chú thích **"Cách đọc"** + link báo cáo nguồn. Không sửa mục cũ; sai thì ghi đính chính ở mục mới. Số liệu ghi mức **V0** (đo trực tiếp) · **V1** (đọc hồ sơ / lời người) · **V2** (suy ra) · **V3** (đề xuất / ước).
**Nguồn ghi bù:** [PROJECT_STATUS](../../../../PROJECT_STATUS.md) · biên bản [ALN-SES-20261029-01](../../sessions/2026-10/ALN-SES-20261029-01.md) / [-02](../../sessions/2026-10/ALN-SES-20261029-02.md) · [ALN-DAY-20261029](../../daily/2026-10/ALN-DAY-20261029.md) · `git log` · README EXP / RPT · sổ LVL `Daily Reports.md` (Claude LVL, 2026-10-30). Hình chép **nguyên byte** từ hồ sơ gốc (sha khớp, V0); bản gốc giữ nguyên.
**Nguồn ảnh:** CableInspect-AD © Hydro-Québec (CC BY-NC-SA 4.0). Ảnh LineVue là dữ liệu khách — chỉ dùng nội bộ.
---

## Phần A — Tổng dự án (cập nhật: 2026-11-15 — ★ MỐC phiên 50: [SC-20261115-10](#sc-20261115-10))
| Mục | Trạng thái | Nguồn |
|---|---|---|
| Đề bài | 3 slide James 09/10: cold start lớp mới (VLM + SAM 3 + gold, gold không bao giờ train) → vòng gán nhãn 2 stage với model pre-label riêng dự án → Phase 1 | [source/20261009_james_slides/](../../source/20261009_james_slides/) |
| ★ **Mốc 15/11 (phiên 50)** | **Chốt kiến trúc đích + đồng bộ toàn bộ hệ tài liệu ISO + một kế hoạch duy nhất** (QĐ 319–326): đi từ pixel, lớp gọi sau · chuẩn = cây lớp AutoLine + bảng đặc tả có đo (Hydro không còn là chuẩn) · Gold là cổng chấm · TASK v0.2 = kế hoạch duy nhất | [SC-20261115-10](#sc-20261115-10) · [lưu đồ v1.5](../KIEN_TRUC_DICH_QD319.png) · [TASK v0.2](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) |
| Dự án | AutoLine = pipeline tự gán nhãn lỗi dây cáp cao thế; dự án đầu `autoline` = dữ liệu khách LineVue; **[QĐ 324, 15/11] chuẩn = cây lớp AutoLine (8 lớp + OTHER, tăng / giảm theo khách) + bảng đặc tả có đo** — *bản trước: chuẩn nhãn = chuyên gia Hydro-Québec*; từ **QĐ 84** bộ lớp **linh động** (gói → danh mục → hồ sơ, luôn có "other"), 7 lớp Hydro = hồ sơ chuẩn đầu tiên `hydro7` | [CLAUDE.md](../../../../CLAUDE.md) |
| Tài liệu hệ thống | **[15/11] SRS v3.10 (nhóm KT) · SOFTWARE_ARCHITECTURE v1.6 · AIMS v2.23 · bộ FINAL RPT-012 v1.4 (tệp 0 = kiến trúc đích) · CONS-040 v1.6 · REF-013 v2.5 · bản đồ tài liệu [BAN_DO_TAI_LIEU_HE_THONG](../BAN_DO_TAI_LIEU_HE_THONG.md)** · *bản 04/11:* SRS v3.5 · AIMS · kiến trúc APPROVED · **bộ FINAL QĐ 93** (RPT-012 **v1.1** · CONS-040 **v1.3** · lưu đồ · bảng kết quả) · FID: 000 v0.6 (+ §3.15 v0.7 DRAFT) · 003 v1.2 · 005 v1.3 · 006 v1.0 · 007 v1.7 · **013 v1.2 APPROVED** (khoá gold E3 theo cụm) · 014 v1.4 (+ §3.13 v1.5 DRAFT) · **009 v0.1 DRAFT** (Stage 1 CVAT) · tư vấn **CONS-044 v1.1 APPROVED** (GPT + Copilot 3 vòng) | [RPT-012](../../BO_CHOT/README.md) · [CONS-044](../../consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) |
| Kế hoạch | **[QĐ 326, 15/11] kế hoạch duy nhất = RPT-046 TASK v0.2** (43 task · 10 FID · EXP-110…134) + KE_HOACH_CHUAN v1.6; vận hành thật = nháp B (QĐ 311) · *bản 04/11:* **QĐ 119 (04/11): AutoLine = tự động gán nhãn cao nhất** — máy điền sẵn box + lớp + mask, người kiểm; L1 → L2 → L3 theo lớp; thước đo công người / ảnh; giờ người do Kinectrics đo · **bước 8 Gate 2**: cổng ô 5 (EXP-027) **YES có giới hạn** · việc kế: 6 tài liệu DRAFT chờ duyệt (FID-000 §3.15 · EXP-032 · EXP-029 · EXP-030 · FID-009 · FID-014 §3.13) | [pipeline.html](pipeline.html) · [kế hoạch](../ke_hoach_thu_nghiem_sau_LVL.md) |
| Dữ liệu | 9 bộ **32.617 tệp / 15,61 GB** + SAM 3 + 2 checkpoint baseline A; 0 biến động (V0 2026-10-30) | [data/DATASET_TABLE.xlsx](../../../../data/DATASET_TABLE.xlsx) · `.md` |
| Hydro | 4.798 khung · 193 nhóm vết · 236 cặp (nhóm, lớp) · 3.864 box · **114 cụm chung khung** · 4 / 7 lớp < 30 nhóm | EXP-000 / EXP-010 (V0) |
| LineVue | 2.241 ảnh · 18 lượt quay · niêm phong `_09` / `_14` 420 ảnh · **pilot T11** 25 ảnh / 82 box (train 23, bỏ P17 / P19) · **gold E3** 20 ảnh / 60 vết (Andy vẽ mù, khoá cả cụm khung) · **E2** 10 ảnh / 27 box · kho chưa xem 1.544 · nháp tốt nhất **gộp GPT v2.3 + RF-DETR Hydro 1**: R tâm 0,722 · IoU 0,5 0,378 · P 0,237 (EXP-027) | [DATASET_TABLE](../../../../data/DATASET_TABLE.md) · EXP-027 (V0) |
| Đang chờ quyết | xem cột "Trạng thái" / "Ghi chú" (Waiting Andy, CHỜ ANDY) ở **khối Việc ALN tự sinh** ngay dưới bảng này | khối tự sinh (`progress.py`) |
| Git | **không ghi tay** (ghi tay luôn cũ — CA-019): xem `git log --oneline -5` · `git log origin/master..master` | `git` |

<!-- AUTO:BEGIN — sinh bởi scripts/progress.py, không sửa tay -->

### Kế hoạch theo lưu đồ James (tự sinh — cùng nguồn với pipeline.html)

**(1a) Lưu đồ gốc James — từng ô J01… gắn với bước dự án** (✅ xong · ▶ một phần · … chưa)

| Slide | Ô | Nội dung ô (James) | → Bước | Trạng thái |
|---|---|---|---|---|
| Slide 1 | J01 | **1 · Define class** — Type, anchors, prompts | 2 | ▶ một phần |
| Slide 1 | J02 | **2 · Build gold set** — People label a small set; it is never trained on | 5 | ▶ một phần |
| Slide 1 | J03 | **3 · VLM finds items** — Boxes or points. Qwen locally; GPT only if data is public | 6 | ▶ một phần |
| Slide 1 | J04 | **4 · SAM 3 makes masks** — Box prompt → mask → OBB | 7 | ✅ XONG |
| Slide 1 | J05 | **5 · Good enough?** — Score the drafts on the gold set | 8 | ▶ một phần |
| Slide 1 | J06 | **YES · VLM + SAM 3 draft** — In Stage 1: people check and adjust | 8 | ▶ một phần |
| Slide 1 | J07 | **NO · People label** — Stage 1 starts from scratch in CVAT | 8 | ▶ một phần |
| Slide 1 | J08 | **Go to labeling loop** — Stage 1, next slide | 8 | ▶ một phần |
| Slide 2 | J09 | **Next batch** — Of client images | 9 | ▶ một phần |
| Slide 2 | J10 | **VLM finds items** — Qwen local; GPT if public | 9 | ▶ một phần |
| Slide 2 | J11 | **SAM 3 masks** — Box → mask → OBB | 9 | ▶ một phần |
| Slide 2 | J12 | **People verify** — Fix drafts in CVAT; labels saved | 9 | ▶ một phần |
| Slide 2 | J13 | **Enough labels to train?** — e.g. [ ] images · NO → next batch, repeat Stage 1 | 9 | ▶ một phần |
| Slide 2 | J14 | **Train model v1** — On all verified labels | 10 | ▶ một phần |
| Slide 2 | J15 | **Model drafts** — Pre-label model: boxes and masks | 10 | ▶ một phần |
| Slide 2 | J16 | **People verify** — Fix drafts in CVAT, labels saved | 10 | ▶ một phần |
| Slide 2 | J17 | **Retrain due?** — N new labels since last train · NO → next batch, repeat Stage 2 | 10 | ▶ một phần |
| Slide 2 | J18 | **YES · Retrain** — Kept if better on the gold set | 10 | ▶ một phần |
| Slide 3 | J19 | **1 · LineVue GPT Test** — LineVue data · small sample (~50 images) · visual inspection of output | 6 | ▶ một phần |
| Slide 3 | J20 | **2 · Open Source Models** — Qwen family · benchmark local execution · compare box accuracy vs proprietary | 6 | ▶ một phần |
| Slide 3 | J21 | **3 · Pipeline Build** — Single-user pipeline · auto-labeling loop integration · base infrastructure for Phase 1 | 11 | … chưa |

**(1b) Đang làm:** Bước 9 · `Stage 1 OPERATE (T53 · QĐ 381 / 382 / 383): nháp B → đo pixel → luật 3 vùng → người xác nhận theo lô → nhãn có provenance → Stage 2 (T23, Andy quyết train)` · Phiên 71 (21/11): T55 CHỐT — vai spec QĐ 406 (gọi tên chính · cờ phụ, không lọc) · gọi tên 17 chỉ tiêu trên box GPT + RF 23 / 34 · Deposit 2 băng keo / Deposit 3 sủi bọt / Welded / Bent · QĐ 407–409 (chảy tràn = WELDED · WELDED vào lớp v1 chưa train · định nghĩa BENT) · defect_spec v0.22 · tổng kết ALN-RPT-058 → sang Stage 1 OPERATE (ALN-375 · ALN-393 · ALN-356) — không đổi bước pipeline. Phiên 70 (21/11): T55 — chạy thử technical spec trên ảnh thật + Andy đánh giá 10 ảnh trước / sau → QĐ 402–405 (vai xước · tắt nổi / lõm cáp B / C · A2 → xước · NL deposit lấm chấm), defect_spec v0.17, RPT-053 v1.4 — không đổi bước pipeline. Phiên 69 (20–21/11): T55 — báo cáo từng defect (ALN-384) · chạy thử technical spec: xước pixel không giữ trên tập độc lập (ALN-387) · QĐ 401 k mài mòn theo video · z_canh / z_nham → machine_spec · CVAT 65 — không đổi bước pipeline. Phiên 68 (20/11): T55 / T53 — Andy review CVAT 12 ảnh Y143 + 7 nhóm mẫu good + 4 nhóm anomaly → ngưỡng theo nhóm lỗi vào technical spec (QĐ 396–400, defect_spec v0.12, RPT-053 §5b) · CVAT 63 / 64 OP02 / OP03 kết luận máy điền sẵn chờ Andy (ALN-375) — không đổi bước pipeline. Phiên 66 (19–20/11): quản trị AI — RPT-056 GĐ 2–4 (QĐ 393 / 394: Sổ quy tắc, nhật ký đọc, quan hệ code, hồ sơ đầu vào, kiểm trích dẫn, cổng Stop) · AIMS v2.28 / v2.29 · ISO_lean_template v1.1 (QĐ 395) — không đổi bước pipeline; kế: ALN-372 chạy lại khảo sát xước qua cổng mới. Phiên 65 (19/11): khảo sát chỉ tiêu xước T55 (RPT-055 — chiều dài / Hydro 1/3 sợi / góc trục không tách lỗi; đề xuất chuẩn bề rộng chờ Andy kiểm ALN-368) · QĐ 388 IPO × 5M · RPT-056 kiến trúc quản trị AI (QĐ 390) + GĐ 1 máy chặn K4 (QĐ 392). Phiên 64 (18/11): lô OP04 chấm = kho nhãn đầu tiên (54,7 s / ảnh · tên lớp 90 % · máy tự quyết 64 %) · Good enough lần đầu: GE20 vẽ mù R@0,3 0,46 → QĐ 384 PASS hiệu chỉnh · train thử RF-DETR 2 lần (QĐ 385 / 386, 168 vết / 34 ảnh) — chưa tốt hơn p23 trên Q4 · T51 DONE (QĐ 387) · trang Y143 · OP02 · OP03 dựng lại theo bản sửa

**Còn thiếu:** Andy chấm Y143 · OP02 · OP03 (1 / 3 lô có nhãn) · thêm nhãn anomaly + cáp B / C · video mới anomaly T45 (kho cạn; _14 = ống kim loại) · san_sang_train = false · James hiệu chỉnh ngưỡng · V14 (A/B riêng hay chỉ số lô) chờ Andy

**Sẽ làm:** (P62 END) QĐ 381 vòng đời — Stage 1 OPERATE lô 1 Y143 chờ Andy chấm (ALN-356) → IMPROVE 3 vùng theo cáp (ALN-355). (P62) EXP-141 DONE (PILOT) → ALN-RPT-054: tìm vết 0,96 · tên lớp 75 % · cờ 1 ngưỡng cạnh KHÔNG ĐẠT → QĐ 379 (ngưỡng good / anomaly) · QĐ 380 luật 3 vùng (số TẠM độ sáng) · EXP-142 HOÃN → KẾ: T54 / ALN-355 code ap_chuan 3 vùng + trang một câu → T45 video mới. (P61 END) QĐ 377 CONS-077 tư vấn duyệt · QĐ 378 EXP-141 v0.3 APPROVED · B0a / B0b ĐẠT / B0c xong (X141 20 ảnh, 7 anomaly / 13 good) → KẾ: B10 màn hình + chạy B1–B8 → Andy chấm (ALN-353) · bảng tổng đặc tả DT00b + hook tự sinh Sổ · ALN-354 sửa bộ sinh mất chuan_anh. (P60 END) QĐ 374 chỉ LineVue · QĐ 375 TASK §8 · QĐ 376 lớp v1 · việc tiếp T52 = EXP-141 (README chờ Andy) ∥ T45 video mới. (P60, QĐ 373) mã việc = T. T35 Gold _14 HOÃN — chưa cần (Andy Tin #2162 / #2193), không hỏi lại. (P59 END) ALN-RPT-050: khả thi 2 nguồn = có, chưa dùng được → ALN-350 (V1 bỏ — dùng số cũ, T56). Cũ: (P58 END) chuẩn LineVue v0.2 KHOÁ TẠM QĐ 372 (lỗi = cạnh ≥ 88 · abrasion theo vùng sáng) · EXP-140 v0.5 DONE · RPT-049 · mã tập vào lưu đồ (QĐ 371) · ALN-350 pipeline 2 nguồn (hồ sơ cáp 10 / 10, mốc z quá nhạy 69 / 70 → hiệu chỉnh nền theo video) · ALN-351 Gold _14 chờ Andy. Cũ: (P56 END) Stage 0 chạy thật: lô 1 Andy duyệt (Đúng 83 %, 47 s / ảnh) · EXP-140 v0.4 ngưỡng NẶNG (AUC 0,80) · lô 2 dựng xong (verify_v2, xếp hạng NGHI NẶNG) → ALN-347 Andy duyệt lô 2 → so lô 1 · ALN-346 EXP-140 bước 3 (~940 ảnh) · chờ Andy ALN-348 Hydro · FID-024 · ALN-341 · commit / push. Cũ: (P55 END → phiên mới) gói GT APPROVED (QĐ 359) + code xong (ma_tap · cong_gt C41–C63 · bam_pixel K1–K8 · huong_cap) · EXP-139 Bước 0 + 2H v2 xong → ALN-342 trang verify → Andy verify 92 vết Hydro (1H) → chấm 4H → báo cáo → cổng Andy · ALN-341 đồng bộ ISO + PNG v1.7 · chờ Andy ALN-343 (bỏ vẽ mù EXP-113). Cũ: (P55) Andy duyệt gói GT ALN-339 (FID-002 v0.7 · FID-000 v1.0 §3.16 · EXP-113 v1.1 · EXP-139 v0.3 · lưu đồ v1.7 nháp — QĐ 351–357, đã cross-check AI) → code ma_tap / tap_con / TR-HY + canary C41–C63 · V4 Bước 0 (T01 FID-022 trang vẽ) + EXP-139 Bước 0 (K1–K8) → Hydro → cổng Andy · song song chờ Andy ALN-335 · T29 · T45 video mới · EXP-136 hoãn (note chờ)

**(1c) Tiến độ từng bước — FID / thí nghiệm / việc backlog**

| Bước | Ô James | Trạng thái | FID (phiên bản · trạng thái · code · nghiệm thu) | Thí nghiệm (kết quả) | Việc backlog |
|---|---|---|---|---|---|
| **0. Kho dữ liệu + manifest** (E1) | THÊM | ✅ XONG | — | bằng chứng: 9 bộ · sha256 · data_table.py --check 0 biến động | ALN-014 Done · ALN-015 Done · ALN-016 Done |
| **1. EDA** (E1) | THÊM | ✅ XONG | — | EXP-000 v1.0 DONE — ĐẠT ¦ EXP-010 v1.3 DONE — ĐẠT | ALN-020 Done · ALN-021 Done · ALN-103 Backlog |
| **2. Define class: type · anchors · prompts** (E2) | J01 | ▶ một phần | FID-007 v2.0 DONE · code 4/4 · nghiệm thu ¦ FID-014 v1.7 DONE · code 10/10 · nghiệm thu ¦ FID-026 v0.3 APPROVED · code 4/4 · chưa nghiệm thu | EXP-016 v1.0 DONE — ĐẠT ¦ EXP-017 v1.3 DONE — KHÔNG ĐẠT ¦ EXP-121 v0.1 DRAFT ¦ EXP-122 ? ? ¦ EXP-123 v0.1 DRAFT | ALN-041 Done · ALN-044 Done · ALN-043 Done · ALN-055 Done · ALN-056 Done · ALN-126 Done · ALN-127 Done · ALN-119 Done · ALN-123 Done |
| **3. Chuẩn hoá ảnh: tách vùng cáp, bỏ thước, tô nền (Hydro luật màu · LineVue Qwen → SAM 3)** (E3) | THÊM | ▶ một phần | FID-003 v1.2 APPROVED · code 2/2 · chưa nghiệm thu | EXP-013 v1.1 DONE — KHÔNG ĐẠT ¦ EXP-015 v0.1 DRAFT | ALN-036 In Progress · ALN-038 To Do · ALN-124 To Do · ALN-149 Backlog · ALN-166 To Do |
| **4. Thu gọn khung LineVue** (E3) | THÊM | ▶ một phần | FID-015 chưa viết | EXP-011 v1.1 DONE — KHÔNG ĐẠT ¦ EXP-001  chưa viết | ALN-035 Done · ALN-117 Blocked · ALN-037 Blocked |
| **5. Build gold set — người vẽ, không bao giờ train (+ thước đo, chia, khoá, chặn rò)** (E4) | J02 | ▶ một phần | FID-000 v0.9 APPROVED · code 2/2 · chưa nghiệm thu ¦ FID-001 v1.3 DRAFT · code 2/2 · nghiệm thu ¦ FID-002 v0.7 APPROVED · code 7/7 · chưa nghiệm thu ¦ FID-006 v1.0 APPROVED · code 2/8 · chưa nghiệm thu ¦ FID-013 v1.2 APPROVED · code 5/5 · chưa nghiệm thu ¦ FID-022 v0.1 DRAFT · code 8/8 · chưa nghiệm thu | EXP-012 v1.1 DONE — KHÔNG ĐẠT | ALN-022 Done · ALN-023 Blocked · ALN-025 Backlog · ALN-028 Done · ALN-030 Backlog · ALN-031 In Progress · ALN-032 Blocked · ALN-042 Blocked · ALN-047 In Progress · ALN-163 Done · ALN-164 To Do · ALN-165 In Progress · ALN-122 Done · ALN-148 Waiting Andy |
| **6. Candidate: RF 1 lớp + pixel + GPT Discovery → Candidate Store → đặc tính → cổng VLM gọi tên (QĐ 318 / 319 / 324)** (E5) | J03 J19 J20 | ▶ một phần | FID-014 v1.7 DONE · code 10/10 · nghiệm thu ¦ FID-008 v1.0 DONE · code 3/3 · nghiệm thu ¦ FID-013 v1.2 APPROVED · code 5/5 · chưa nghiệm thu ¦ FID-011 chưa viết ¦ FID-023 v0.1 DRAFT · code 1/4 · chưa nghiệm thu ¦ FID-024 v0.1 DRAFT · code 0/0 · chưa nghiệm thu ¦ FID-025 v0.1 DRAFT · code 0/0 · chưa nghiệm thu | EXP-019 v1.2 DONE — KHÔNG ĐẠT ¦ EXP-020 v1.1 DONE — KHÔNG ĐẠT ¦ EXP-003 v1.0 APPROVED ¦ EXP-014  chưa viết ¦ EXP-018 v0.2 DRAFT ¦ EXP-004  chưa viết ¦ EXP-039 v1.0 DONE ¦ EXP-040 v1.0 DONE ¦ EXP-041 v1.0 DONE ¦ EXP-042 v1.0 DONE ¦ EXP-043 v0.1 DRAFT | ALN-142 Done · ALN-143 To Do · ALN-145 Backlog · ALN-146 Backlog · ALN-134 Done · ALN-132 Done · ALN-139 Done · ALN-136 To Do · ALN-137 Done · ALN-138 Done · ALN-050 To Do · ALN-057 Backlog · ALN-058 Blocked · ALN-053 Done · ALN-051 Blocked · ALN-082 To Do · ALN-120 Blocked · ALN-121 Blocked · ALN-150 Backlog · ALN-151 Backlog |
| **7. SAM 3 tuỳ chọn SAU người xác nhận: box đã duyệt → mask (QĐ 319)** (E5) | J04 | ✅ XONG | FID-008 v1.0 DONE · code 3/3 · nghiệm thu | EXP-030 v1.0 DONE | ALN-053 Done · ALN-059 Done · ALN-168 Done |
| **8. Good enough? — 2 cổng: chất lượng trên Gold (vẽ ô 28a) + công người trên tập đo công → PASS / FAIL / INCONCLUSIVE / NOT EVALUABLE (QĐ 319 / 322)** (E5) | J05 J06 J07 J08 | ▶ một phần | FID-000 v0.9 APPROVED · code 2/2 · chưa nghiệm thu ¦ FID-005 v1.3 APPROVED · code 9/9 · chưa nghiệm thu | EXP-009  chưa viết ¦ EXP-027 v1.2 DONE ¦ EXP-028 v0.1 DRAFT ¦ EXP-029 v1.0 DONE — INCONCLUSIVE ¦ EXP-032 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-033 v1.1 DONE ¦ EXP-034 v1.1 DONE ¦ EXP-035 v1.0 DONE ¦ EXP-036 v1.0 DONE ¦ EXP-044 v1.0 DONE ¦ EXP-045 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-046 v0.7 APPROVED ¦ EXP-047 v0.8 APPROVED ¦ EXP-048 v1.2 DONE ¦ EXP-049 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-050 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-051 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-052 v0.1 DRAFT ¦ EXP-053 v1.0 DONE — ĐẠT ¦ EXP-054 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-055 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-056 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-059 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-060 v1.0 DONE — ĐẠT ¦ EXP-061 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-062 v1.1 DONE — ĐẠT ¦ EXP-063 v0.2 DONE — KHÔNG ĐẠT ¦ EXP-064 v1.0 DONE — ĐẠT ¦ EXP-065 v0.4 APPROVED ¦ EXP-066 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-067 v0.2 APPROVED ¦ EXP-068 v0.1 APPROVED ¦ EXP-069 v0.1 APPROVED ¦ EXP-070 v0.2 APPROVED ¦ EXP-071 v0.2 APPROVED ¦ EXP-072 v0.1 APPROVED ¦ EXP-073 v0.4 APPROVED ¦ EXP-074 v0.1 APPROVED ¦ EXP-075 v0.3 APPROVED ¦ EXP-076 v0.1 DRAFT ¦ EXP-077 v0.2 APPROVED ¦ EXP-078 v0.3 APPROVED ¦ EXP-079 v0.3 APPROVED ¦ EXP-080 v0.1 DRAFT ¦ EXP-081 v0.1 APPROVED ¦ EXP-082 v0.1 DONE — ĐẠT ¦ EXP-083 v0.1 DONE — KHÔNG ĐẠT ¦ EXP-084 v0.1 DONE — KHÔNG ĐẠT ¦ EXP-085 v0.1 DONE — KHÔNG ĐẠT ¦ EXP-086 v0.1 DONE — KHÔNG ĐẠT ¦ EXP-087 v0.1 DONE — KHÔNG ĐẠT ¦ EXP-088 v0.1 DONE — ĐẠT ¦ EXP-089 v0.1 DONE — ĐẠT ¦ EXP-090 v0.1 DONE — KHÔNG ĐẠT ¦ EXP-091 v0.1 DONE — KHÔNG ĐẠT ¦ EXP-092 v0.1 DONE — ĐẠT ¦ EXP-093 v0.1 DONE — KHÔNG ĐẠT ¦ EXP-094 v1.1 DONE ¦ EXP-095 v1.0 DONE ¦ EXP-096 v1.0 DONE ¦ EXP-097 v1.0 DONE ¦ EXP-098 v1.0 DONE ¦ EXP-099 v1.0 DONE ¦ EXP-100 v1.0 DONE ¦ EXP-101 v0.2 DRAFT ¦ EXP-102 v1.0 DONE — ĐẠT ¦ EXP-104 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-108 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-106 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-109 v1.0 DONE — KHÔNG ĐẠT ¦ EXP-113 v1.3 APPROVED ¦ EXP-114 ? ? ¦ EXP-115 ? ? ¦ EXP-116 ? ? ¦ EXP-117 ? ? ¦ EXP-118 ? ? ¦ EXP-119 ? ? ¦ EXP-120 ? ? ¦ EXP-135 v1.0 DỪNG ¦ EXP-139 v0.3 APPROVED ¦ EXP-140 v0.5 APPROVED ¦ EXP-141 v0.3 DONE ¦ EXP-142 v0.1 DRAFT ¦ EXP-143 v0.1 DRAFT | ALN-040 In Progress · ALN-052 Blocked · ALN-054 Blocked · ALN-115 Done · ALN-116 Done · ALN-167 Done · ALN-169 Done · ALN-170 To Do |
| **9. Stage 1: lô → RF + pixel candidate · GPT gọi tên · bộ gọi lớp DINOv2 → Decision Policy → người xác nhận → đủ nhãn?** ◀ ĐANG LÀM (E6) | J09 J10 J11 J12 J13 | ▶ một phần | FID-009 v0.2 APPROVED · code 3/3 · chưa nghiệm thu ¦ FID-010 chưa viết | EXP-005  chưa viết ¦ EXP-006  chưa viết ¦ EXP-038 v0.1 DRAFT ¦ EXP-134 v1.2 DONE — KHÔNG ĐẠT ¦ EXP-136 v0.2 DRAFT ¦ EXP-137 v1.2 DONE — ĐẠT ¦ EXP-138 v1.2 DONE — KHÔNG ĐẠT | ALN-029 Done · ALN-060 To Do · ALN-061 To Do · ALN-062 Blocked · ALN-070 Blocked · ALN-135 Done · ALN-144 Backlog · ALN-156 Done · ALN-133 In Progress · ALN-071 Blocked · ALN-024 Backlog |
| **10. Stage 2 (duyệt riêng): kiểm nhãn bằng đặc tả → train RF 1 lớp + bộ gọi lớp → draft → người → retrain, chọn trên Validation Stage 2, Gold chỉ đánh giá cuối** (E7) | J14 J15 J16 J17 J18 | ▶ một phần | FID-004 chưa viết ¦ FID-011 chưa viết | EXP-002  chưa viết ¦ EXP-007  chưa viết ¦ EXP-021 v1.4 DONE ¦ EXP-022 v1.2 DONE — ĐẠT ¦ EXP-023 v1.1 DONE — ĐẠT ¦ EXP-024 v1.1 DONE — ĐẠT ¦ EXP-025 v1.1 DONE — ĐẠT ¦ EXP-026 v1.1 DONE — ĐẠT | ALN-141 To Do · ALN-080 Blocked · ALN-081 Blocked · ALN-083 Blocked · ALN-084 Blocked · ALN-147 Done · ALN-152 To Do · ALN-153 Done · ALN-154 Done · ALN-155 Done · ALN-157 Done · ALN-158 Done · ALN-159 Backlog · ALN-160 Backlog · ALN-162 Done |
| **11. Pipeline một người dùng + bàn giao** (E8) | J21 | … chưa | FID-012 chưa viết | EXP-008  chưa viết | ALN-140 Done · ALN-090 Blocked · ALN-091 Blocked · ALN-092 Backlog |

**(1d) Chi tiết từng việc ALN theo thứ tự pipeline (bước 0 → 11)** — mỗi việc: trạng thái · hồ sơ (FID / thí nghiệm / báo cáo) · mục sổ cái theo ngày (Phần B) · hình chứng minh. Việc không có mục sổ cái / hình = chưa có bằng chứng ghi sổ.

#### Bước 0. Kho dữ liệu + manifest — E1 · ô James THÊM · ✅ XONG

- **ALN-014 — Nhập dữ liệu bắt buộc (9 bộ, sha256)** · [Done] · Claude
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261105-05](#sc-20261105-05) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11) · [SC-20261029-02](#sc-20261029-02) (29/10)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [f3_cap_crushed_long_scratch](figs/SC-20261105-05_EXP029/f3_cap_crushed_long_scratch.png) · [f1_macro_engine](figs/SC-20261105-05_EXP029/f1_macro_engine.png) · [f1_be_rong_vet_vs_o_mask](figs/SC-20261104-21_MASK/f1_be_rong_vet_vs_o_mask.png) · [kho_du_lieu](figs/SC-20261029-02_NHAP_DU_LIEU_P0/kho_du_lieu.png)
  - Bằng chứng xong: DoD: data_sources.yaml có ALN-DS-003
- **ALN-015 — Bảng kho tự cập nhật (.md + Excel) + test canary** · [Done] · Claude
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: — chưa có mục nào nhắc việc này
  - Hình: — chưa có
  - Bằng chứng xong: DoD: test_bat_bien_dong + test_excel_cu_bi_bat
- **ALN-016 — Không đường dẫn chạy sang dự án chỉ đọc (G7)** · [Done] · Claude
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: — chưa có mục nào nhắc việc này
  - Hình: — chưa có
  - Bằng chứng xong: DoD: test_no_runtime_path_to_readonly_projects

#### Bước 1. EDA — E1 · ô James THÊM · ✅ XONG

**Hồ sơ của bước:** [EXP-000](../../../../experiments/ALN-EXP-000_20261029_EDA_0/README.md) · [EXP-010](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md)

**Sổ cái nhắc tới:** [SC-20261105-20](#sc-20261105-20) (05/11) · [SC-20261103-31](#sc-20261103-31) (03/11) · [SC-20261103-16](#sc-20261103-16) (03/11) · [SC-20261103-15](#sc-20261103-15) (03/11) · [SC-20261103-14](#sc-20261103-14) (03/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261030-05](#sc-20261030-05) (30/10) · [SC-20261030-02](#sc-20261030-02) (30/10) · [SC-20261030-01](#sc-20261030-01) (30/10) · [SC-20261029-04](#sc-20261029-04) (29/10) · [SC-20261029-03](#sc-20261029-03) (29/10)

**Hình thí nghiệm:** [co_soi](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/co_soi.png) · [hydro_khung_moi_vet](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/hydro_khung_moi_vet.png) · [linevue_cum_theo_video](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/linevue_cum_theo_video.png) · [lv_cum_va_khoang](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/lv_cum_va_khoang.png) · [s1_lop_moi_nhom](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s1_lop_moi_nhom.png) · [s2_box_moi_nhom](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s2_box_moi_nhom.png)

- **ALN-020 — EDA-0 Hydro + LineVue** · [Done] · Claude
  - Hồ sơ: [EXP-000](../../../../experiments/ALN-EXP-000_20261029_EDA_0/README.md)
  - Sổ cái: [SC-20261105-20](#sc-20261105-20) (05/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261029-03](#sc-20261029-03) (29/10)
  - Hình: [co_soi](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/co_soi.png) · [hydro_khung_moi_vet](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/hydro_khung_moi_vet.png) · [gan_trung_theo_khoang_khung](figs/SC-20261105-20_CA033/gan_trung_theo_khoang_khung.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png) · [phan_bo_hydro_linevue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png) · [linevue_cum_theo_video](figs/SC-20261029-03_EXP000_EDA0/linevue_cum_theo_video.png)
  - Bằng chứng xong: DoD: EXP-000 DONE
- **ALN-021 — EDA theo nhóm vết** · [Done] · Claude
  - Hồ sơ: [EXP-010](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md)
  - Sổ cái: [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261030-05](#sc-20261030-05) (30/10) · [SC-20261030-02](#sc-20261030-02) (30/10) · [SC-20261030-01](#sc-20261030-01) (30/10) · [SC-20261029-04](#sc-20261029-04) (29/10)
  - Hình: [lv_cum_va_khoang](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/lv_cum_va_khoang.png) · [s1_lop_moi_nhom](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s1_lop_moi_nhom.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png) · [phan_bo_hydro_linevue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png) · [holdout_vs_kfold_theo_lop](figs/SC-20261030-05_BO_HOLDOUT_HYDRO/holdout_vs_kfold_theo_lop.png) · [H4_ro_theo_cach_chia](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/H4_ro_theo_cach_chia.png)
  - Bằng chứng xong: DoD: EXP-010 DONE
- **ALN-103 — README EXP-000 v1.1 trỏ EXP-010 + bảng Excel** · [Backlog] · Claude
  - Hồ sơ: [EXP-000](../../../../experiments/ALN-EXP-000_20261029_EDA_0/README.md) · [EXP-010](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md)
  - Sổ cái: [SC-20261105-20](#sc-20261105-20) (05/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261030-05](#sc-20261030-05) (30/10) · [SC-20261030-02](#sc-20261030-02) (30/10) · [SC-20261030-01](#sc-20261030-01) (30/10) · [SC-20261029-04](#sc-20261029-04) (29/10) · [SC-20261029-03](#sc-20261029-03) (29/10)
  - Hình: [co_soi](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/co_soi.png) · [hydro_khung_moi_vet](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/hydro_khung_moi_vet.png) · [lv_cum_va_khoang](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/lv_cum_va_khoang.png) · [s1_lop_moi_nhom](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s1_lop_moi_nhom.png) · [gan_trung_theo_khoang_khung](figs/SC-20261105-20_CA033/gan_trung_theo_khoang_khung.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png)
  - Bằng chứng xong: DoD: README v1.1

#### Bước 2. Define class: type · anchors · prompts — E2 · ô James J01 · ▶ một phần

**Hồ sơ của bước:** [FID-007](../../../../docs/features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · [FID-014](../../../../docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) · [FID-026](../../../../docs/features/ALN-FID-026_20261115_CONG_VLM_GOI_TEN.md) · [EXP-016](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) · [EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) · [EXP-121](../../../../experiments/ALN-EXP-121_20261114_GOI_LOP_ZERO_SHOT_CLASS_CARD/README.md) · [EXP-122](../../../../experiments/ALN-EXP-122_20261114_GAN_HO_SO_NEN_BO_1_VIDEO/README.md) · [EXP-123](../../../../experiments/ALN-EXP-123_20261115_RAG_VET_DAI_MANH/README.md)

**Sổ cái nhắc tới:** [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-29](#sc-20261115-29) (15/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-21](#sc-20261115-21) (15/11) · [SC-20261115-16](#sc-20261115-16) (15/11) · [SC-20261115-15](#sc-20261115-15) (15/11) · [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261115-07](#sc-20261115-07) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261115-02](#sc-20261115-02) (15/11) · [SC-20261115-01](#sc-20261115-01) (15/11)

**Hình thí nghiệm:** [m3_cap](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/figs/m3_cap.png) · [m4_s1](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/figs/m4_s1.png) · [m2_ly_do_uncertain](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/m2_ly_do_uncertain.png) · [ma_tran_nham_m1](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/ma_tran_nham_m1.png) · [n1_theo_lop](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/n1_theo_lop.png)

- **ALN-041 — Bộ lớp 7 lớp Hydro (chốt trước khi Andy vẽ)** · [Done] · Claude → Andy
  - Hồ sơ: [FID-007](../../../../docs/features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · [RPT-009](../../../../docs/records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md)
  - Sổ cái: [SC-20261102-17](#sc-20261102-17) (02/11) · [SC-20261102-14](#sc-20261102-14) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-10](#sc-20261102-10) (02/11) · [SC-20261102-07](#sc-20261102-07) (02/11) · [SC-20261102-05](#sc-20261102-05) (02/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261102-03](#sc-20261102-03) (02/11)
  - Hình: [uu_tien](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [dong_thuan_3_nguon](figs/SC-20261102-10_QD87_CONS036/dong_thuan_3_nguon.png) · [do_tin_theo_nhan](figs/SC-20261102-07_QD85_DO_TIN/do_tin_theo_nhan.png) · [tong_ket](figs/SC-20261102-05_TONG_KET_PHIEN_11/tong_ket.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png)
  - Bằng chứng xong: QĐ 90 (2026-11-02): FID-007 v2.0 DONE — bước 2 XONG
- **ALN-044 — Pilot T11 = Andy kiểm / sửa đề xuất máy (QĐ 57, FID-007 v1.2) + 9 câu nhầm T10 + bài kiểm box Hydro** · [Done] · Andy (vẽ) + Claude (rà)
  - Hồ sơ: [FID-007](../../../../docs/features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · [RPT-010](../../../../docs/records/reports/ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md) · [CONS-035](../../../../docs/records/consultations/ALN-CONS-035_20261102_CONSULTATION_REQUEST_GOI_TEN_LOP_PILOT_T11_NEN_TANG.md) · [CONS-036](../../../../docs/records/consultations/ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md)
  - Sổ cái: [SC-20261106-09](#sc-20261106-09) (06/11) · [SC-20261103-01](#sc-20261103-01) (03/11) · [SC-20261102-17](#sc-20261102-17) (02/11) · [SC-20261102-14](#sc-20261102-14) (02/11) · [SC-20261102-12](#sc-20261102-12) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-10](#sc-20261102-10) (02/11) · [SC-20261102-09](#sc-20261102-09) (02/11)
  - Hình: [h1_hydro_thuoc_tinh](figs/SC-20261106-09_RPT028/h1_hydro_thuoc_tinh.png) · [box_ngang_6](figs/SC-20261103-01_CA024_BOX_XOAY/box_ngang_6.png) · [uu_tien](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [dong_thuan_3_nguon](figs/SC-20261102-10_QD87_CONS036/dong_thuan_3_nguon.png) · [copilot_a_g](figs/SC-20261102-09_CONS035_COPILOT/copilot_a_g.png)
  - Bằng chứng xong: QĐ 90 (2026-11-02): T11c bỏ; RPT-010 v1.0; FID-007 v2.0 DONE
- **ALN-043 — Code bộ lớp FID-007 — hydro7_manifest.yaml + classes.py + test (T1–T7, T12a; T8 round-trip CVAT sau)** · [Done] · Claude
  - Hồ sơ: [FID-007](../../../../docs/features/ALN-FID-007_20261030_BO_LOP_HYDRO.md)
  - Sổ cái: [SC-20261102-17](#sc-20261102-17) (02/11) · [SC-20261102-14](#sc-20261102-14) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-10](#sc-20261102-10) (02/11) · [SC-20261102-07](#sc-20261102-07) (02/11) · [SC-20261102-05](#sc-20261102-05) (02/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261102-03](#sc-20261102-03) (02/11)
  - Hình: [uu_tien](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [dong_thuan_3_nguon](figs/SC-20261102-10_QD87_CONS036/dong_thuan_3_nguon.png) · [do_tin_theo_nhan](figs/SC-20261102-07_QD85_DO_TIN/do_tin_theo_nhan.png) · [tong_ket](figs/SC-20261102-05_TONG_KET_PHIEN_11/tong_ket.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png)
  - Bằng chứng xong: DoD đạt 2026-11-02 (Andy #607 rà bước 2): hydro7_manifest.yaml + classes.py + test (T1–T7, T12a, D1b 14 mã) + T8 CVAT ĐẠT (#523) + QĐ 84 đợt 1 taxonomy.py N1–N12 (848 test). Phần T11 thuộc ALN-044
- **ALN-055 — FID-014 v0.2 khai báo lớp G5 — 12 trường thuộc tính, luật, 7 luật cặp, từ điển, JSON Schema (CONS-028 F07–F14)** · [Done] · Claude → Andy
  - Hồ sơ: [FID-014](../../../../docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) · CONS-028 · [CONS-026](../../../../docs/records/consultations/ALN-CONS-026_20261031_CONSULTATION_REPORT_GPT_ZEROSHOT_TEN_NHAT_QUAN.md)
  - Sổ cái: [SC-20261107-07](#sc-20261107-07) (07/11) · [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261105-09](#sc-20261105-09) (05/11) · [SC-20261105-04](#sc-20261105-04) (05/11) · [SC-20261105-03](#sc-20261105-03) (05/11) · [SC-20261104-18](#sc-20261104-18) (04/11) · [SC-20261104-17](#sc-20261104-17) (04/11) · [SC-20261104-13](#sc-20261104-13) (04/11)
  - Hình: [gop_theo_muc](figs/SC-20261107-07_QD164/gop_theo_muc.png) · [luu_do_en_stage1](figs/SC-20261105-16_QD149/luu_do_en_stage1.png) · [ty_le_box_xoay](figs/SC-20261105-09_QD142/ty_le_box_xoay.png) · [linevue_crushed_vs_long_scratch](figs/SC-20261105-04_RPT021/linevue_crushed_vs_long_scratch.jpg) · [hydro_crushed](figs/SC-20261105-04_RPT021/hydro_crushed.png) · [l01_ket_qua](figs/SC-20261105-03_QD136/l01_ket_qua.png)
  - Bằng chứng xong: DoD: FID-014 APPROVED
- **ALN-056 — Code khai báo lớp theo FID-014 + sửa 3 chỗ vướng (check_anchors đọc tệp khoá thật · build_request chỗ cho anchor · nguồn anchor_set_version, prompt_ve** · [Done] · Claude
  - Hồ sơ: [FID-014](../../../../docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) · CONS-028
  - Sổ cái: [SC-20261107-07](#sc-20261107-07) (07/11) · [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261105-09](#sc-20261105-09) (05/11) · [SC-20261105-04](#sc-20261105-04) (05/11) · [SC-20261105-03](#sc-20261105-03) (05/11) · [SC-20261104-18](#sc-20261104-18) (04/11) · [SC-20261104-17](#sc-20261104-17) (04/11) · [SC-20261104-13](#sc-20261104-13) (04/11)
  - Hình: [gop_theo_muc](figs/SC-20261107-07_QD164/gop_theo_muc.png) · [luu_do_en_stage1](figs/SC-20261105-16_QD149/luu_do_en_stage1.png) · [ty_le_box_xoay](figs/SC-20261105-09_QD142/ty_le_box_xoay.png) · [linevue_crushed_vs_long_scratch](figs/SC-20261105-04_RPT021/linevue_crushed_vs_long_scratch.jpg) · [hydro_crushed](figs/SC-20261105-04_RPT021/hydro_crushed.png) · [l01_ket_qua](figs/SC-20261105-03_QD136/l01_ket_qua.png)
  - Bằng chứng xong: DoD: FID-014 DONE, test trên tệp khoá Hydro thật
- **ALN-126 — Chuẩn lớp có bằng chứng (QĐ 63, REF-014): gap analysis 7 lớp × 21 cặp × mức S1 · đo HYDRO_DATA trên 3.864 box chuyên gia · trang ca khó (Andy viết luậ** · [Done] · Claude (đo, dựng, chấm); Andy (phân xử vận hành, bài kiểm)
  - Hồ sơ: [REF-014](../../../../docs/records/references/ALN-REF-014_20261101_HUONG_DAN_CHUAN_LOP_CO_BANG_CHUNG.md) · [CONS-030](../../../../docs/records/consultations/ALN-CONS-030_20261101_CONSULTATION_REPORT_GPT_FID007_CHUAN_LOP.md) · [EXP-016](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) · [RPT-009](../../../../docs/records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md)
  - Sổ cái: [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261101-28](#sc-20261101-28) (01/11) · [SC-20261101-27](#sc-20261101-27) (01/11) · [SC-20261101-22](#sc-20261101-22) (01/11) · [SC-20261101-19](#sc-20261101-19) (01/11) · [SC-20261101-18](#sc-20261101-18) (01/11) · [SC-20261101-17](#sc-20261101-17) (01/11) · [SC-20261101-16](#sc-20261101-16) (01/11)
  - Hình: [m3_cap](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/figs/m3_cap.png) · [m4_s1](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/figs/m4_s1.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png) · [phan_bo_hydro_linevue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png) · [cong_buoc2](figs/SC-20261101-28_REF015_DUYET/cong_buoc2.png) · [cong_buoc2](figs/SC-20261101-27_BUOC2_CONG/cong_buoc2.png)
  - Bằng chứng xong: DoD: card 7 lớp có nhãn nguồn từng dòng; mọi luật AUTOLINE_OPERATIONAL / HYDRO_DATA qua bài kiểm mù; ô chưa căn cứ = UNRESOLVED
- **ALN-127 — FID-014 v1.2 — engine tách thieu_thong_tin (khớp FID-007 v1.4) · YAML 5 nhãn nguồn (REF-014) · dòng UNRESOLVED không dùng làm luật** · [Done] · Claude → Andy duyệt
  - Hồ sơ: [FID-014](../../../../docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) · [FID-007](../../../../docs/features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · [REF-014](../../../../docs/records/references/ALN-REF-014_20261101_HUONG_DAN_CHUAN_LOP_CO_BANG_CHUNG.md)
  - Sổ cái: [SC-20261107-07](#sc-20261107-07) (07/11) · [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261105-09](#sc-20261105-09) (05/11) · [SC-20261105-04](#sc-20261105-04) (05/11) · [SC-20261105-03](#sc-20261105-03) (05/11) · [SC-20261104-18](#sc-20261104-18) (04/11) · [SC-20261104-17](#sc-20261104-17) (04/11) · [SC-20261104-13](#sc-20261104-13) (04/11)
  - Hình: [gop_theo_muc](figs/SC-20261107-07_QD164/gop_theo_muc.png) · [luu_do_en_stage1](figs/SC-20261105-16_QD149/luu_do_en_stage1.png) · [ty_le_box_xoay](figs/SC-20261105-09_QD142/ty_le_box_xoay.png) · [linevue_crushed_vs_long_scratch](figs/SC-20261105-04_RPT021/linevue_crushed_vs_long_scratch.jpg) · [hydro_crushed](figs/SC-20261105-04_RPT021/hydro_crushed.png) · [l01_ket_qua](figs/SC-20261105-03_QD136/l01_ket_qua.png)
  - Bằng chứng xong: DoD: FID-014 v1.2 APPROVED
- **ALN-119 — N1 gọi tên trên box chuyên gia Hydro — so sánh chính M2 vs M1 (CONS-028 F29): README chốt tiêu chí trước + chạy** · [Done] · Claude
  - Hồ sơ: CONS-028 · [EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) · [CONS-035](../../../../docs/records/consultations/ALN-CONS-035_20261102_CONSULTATION_REQUEST_GOI_TEN_LOP_PILOT_T11_NEN_TANG.md) · [CONS-036](../../../../docs/records/consultations/ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md) · [FID-014](../../../../docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-29](#sc-20261115-29) (15/11) · [SC-20261107-07](#sc-20261107-07) (07/11) · [SC-20261106-09](#sc-20261106-09) (06/11) · [SC-20261106-08](#sc-20261106-08) (06/11) · [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261105-09](#sc-20261105-09) (05/11) · [SC-20261105-04](#sc-20261105-04) (05/11)
  - Hình: [m2_ly_do_uncertain](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/m2_ly_do_uncertain.png) · [ma_tran_nham_m1](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/ma_tran_nham_m1.png) · [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [gop_theo_muc](figs/SC-20261107-07_QD164/gop_theo_muc.png) · [h1_hydro_thuoc_tinh](figs/SC-20261106-09_RPT028/h1_hydro_thuoc_tinh.png) · [p1_pareto](figs/SC-20261106-08_RPT027/p1_pareto.png)
  - Bằng chứng xong: ALN-EXP-017 v1.2 DONE — FAIL (run_exp COMPLETED run-20261102t020746z-18f035; ket_qua.json)
- **ALN-123 — FID-007 v1.3 — D1 thêm 4 loại bất định (model / người duyệt / chưa có luật chuyên gia / ngoài phạm vi) (CONS-028 F17)** · [Done] · Claude; Andy duyệt
  - Hồ sơ: [FID-007](../../../../docs/features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · CONS-028 · [CONS-030](../../../../docs/records/consultations/ALN-CONS-030_20261101_CONSULTATION_REPORT_GPT_FID007_CHUAN_LOP.md)
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-17](#sc-20261102-17) (02/11) · [SC-20261102-14](#sc-20261102-14) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-10](#sc-20261102-10) (02/11) · [SC-20261102-07](#sc-20261102-07) (02/11) · [SC-20261102-05](#sc-20261102-05) (02/11)
  - Hình: [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [uu_tien](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [dong_thuan_3_nguon](figs/SC-20261102-10_QD87_CONS036/dong_thuan_3_nguon.png) · [do_tin_theo_nhan](figs/SC-20261102-07_QD85_DO_TIN/do_tin_theo_nhan.png) · [tong_ket](figs/SC-20261102-05_TONG_KET_PHIEN_11/tong_ket.png)
  - Bằng chứng xong: DoD: FID-007 v1.3 APPROVED

#### Bước 3. Chuẩn hoá ảnh: tách vùng cáp, bỏ thước, tô nền (Hydro luật màu · LineVue Qwen → SAM 3) — E3 · ô James THÊM · ▶ một phần

**Hồ sơ của bước:** [FID-003](../../../../docs/features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) · [EXP-013](../../../../experiments/ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO/README.md) · [EXP-015](../../../../experiments/ALN-EXP-015_20261031_LV_DAI_CAP_SAM3/README.md)

**Sổ cái nhắc tới:** [SC-20261102-15](#sc-20261102-15) (02/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261101-04](#sc-20261101-04) (01/11) · [SC-20261101-02](#sc-20261101-02) (01/11) · [SC-20261031-01](#sc-20261031-01) (31/10) · [SC-20261029-03](#sc-20261029-03) (29/10)

**Hình thí nghiệm:** —

- **ALN-036 — Chuẩn hoá ảnh — tách vùng cáp + bỏ thước, dải xanh, không mất lỗi (FID-003)** · [In Progress] · Claude
  - Hồ sơ: [FID-003](../../../../docs/features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) · CONS-028 · [RPT-011](../../../../docs/records/reports/ALN-RPT-011_20261102_NGHIEM_THU_FID003_CHUAN_HOA_HYDRO/README.md)
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-17](#sc-20261102-17) (02/11) · [SC-20261102-15](#sc-20261102-15) (02/11) · [SC-20261102-14](#sc-20261102-14) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-05](#sc-20261102-05) (02/11) · [SC-20261102-04](#sc-20261102-04) (02/11)
  - Hình: [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [uu_tien](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png) · [box_giu_theo_lop](figs/SC-20261102-15_RPT011_NGHIEM_THU_FID003/box_giu_theo_lop.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [tong_ket](figs/SC-20261102-05_TONG_KET_PHIEN_11/tong_ket.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png)
  - Bằng chứng xong: DoD: FID-003 DONE
- **ALN-038 — Dải cáp LineVue — EXP-015 README v0.2 (3 tầng A mask / B crop / C so B0 vs B1–B2; CONS-028 §4 J) → Andy duyệt → chạy** · [To Do] · Claude → Andy
  - Hồ sơ: [EXP-015](../../../../experiments/ALN-EXP-015_20261031_LV_DAI_CAP_SAM3/README.md) · CONS-028 · [FID-003](../../../../docs/features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) · [EXP-011](../../../../experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/README.md)
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-15](#sc-20261102-15) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-08](#sc-20261102-08) (02/11) · [SC-20261102-06](#sc-20261102-06) (02/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11)
  - Hình: [t1_t4_va_t3](../../../../experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/figs/t1_t4_va_t3.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [box_giu_theo_lop](figs/SC-20261102-15_RPT011_NGHIEM_THU_FID003/box_giu_theo_lop.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [exp_done_chuan](figs/SC-20261102-08_QD86_E4/exp_done_chuan.png) · [exp_done_chuan](figs/SC-20261102-06_CA021_EXP_CHUAN/exp_done_chuan.png)
  - Bằng chứng xong: DoD: mask LineVue có cờ PASS / REVIEW / FAIL, đo chất lượng trên mẫu, Andy duyệt
- **ALN-124 — FID-003 v1.3 — §3.5 ảnh tô nền cho VLM = nhánh đối chứng; cấp bề rộng sợi cho máy đo cỡ (CONS-028 F05, F10)** · [To Do] · Claude; Andy duyệt
  - Hồ sơ: [FID-003](../../../../docs/features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) · CONS-028
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-15](#sc-20261102-15) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11) · [SC-20261101-04](#sc-20261101-04) (01/11) · [SC-20261101-02](#sc-20261101-02) (01/11)
  - Hình: [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [box_giu_theo_lop](figs/SC-20261102-15_RPT011_NGHIEM_THU_FID003/box_giu_theo_lop.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png) · [phan_bo_hydro_linevue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png) · [duoc_khong_duoc](figs/SC-20261101-07_CHONG_HARKING/duoc_khong_duoc.png)
  - Bằng chứng xong: DoD: FID-003 v1.3 APPROVED
- **ALN-149 — Ghi metadata cỡ sợi `soi_px` + hệ số chuẩn hoá vào dải cáp mọi ảnh (Hydro + LineVue) — chuẩn bị chuẩn hoá chung S1–S5** · [Backlog] · Claude
  - Hồ sơ: [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) · [RPT-036](../../../../docs/records/reports/ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/README.md)
  - Sổ cái: [SC-20261103-23](#sc-20261103-23) (03/11) · [SC-20261103-18](#sc-20261103-18) (03/11) · [SC-20261103-17](#sc-20261103-17) (03/11) · [SC-20261103-16](#sc-20261103-16) (03/11)
  - Hình: [F118_nguong_sang_cham_den_be_mat_tho](../../../../docs/records/reports/ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/figs/F118_nguong_sang_cham_den_be_mat_tho.png) · [F120_scratch_vs_cham_den_bui](../../../../docs/records/reports/ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/figs/F120_scratch_vs_cham_den_bui.png) · [exp020_g3](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp020_g3.png) · [exp021_lb](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp021_lb.png) · [moc_gpt_va_rfdetr_hydro](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/moc_gpt_va_rfdetr_hydro.png) · [exp020_ly_do_can_train_linevue](figs/SC-20261103-17_KE_HOACH_SAU_LVL/exp020_ly_do_can_train_linevue.jpg)
  - Bằng chứng xong: DoD: metadata có cho dải cáp pilot / E2 / E3 + test
- **ALN-166 — EXP-028 — tô nền dải cáp LineVue màu tương phản cao (chọn màu bằng số đo màu cáp / bóng trên mask 55 ảnh, giữ dải sát mép mask như vùng U FID-003, lề ** · [To Do] · Claude soạn README · Andy duyệt (QĐ 109)
  - Hồ sơ: [EXP-028](../../../../experiments/ALN-EXP-028_20261103_TO_NEN_DAI_CAP_LV/README.md) · [FID-003](../../../../docs/features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) · [EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) · [EXP-046](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261111-07](#sc-20261111-07) (11/11) · [SC-20261108-44](#sc-20261108-44) (08/11) · [SC-20261108-42](#sc-20261108-42) (08/11) · [SC-20261108-31](#sc-20261108-31) (08/11) · [SC-20261108-30](#sc-20261108-30) (08/11) · [SC-20261108-29](#sc-20261108-29) (08/11) · [SC-20261108-25](#sc-20261108-25) (08/11)
  - Hình: [exp027_ket_qua](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/figs/exp027_ket_qua.png) · [046a_diem_rf](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/figs/046a_diem_rf.png) · [046a_ls_theo_buoc](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/figs/046a_ls_theo_buoc.png) · [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [t2l1_qua_cac_bo](figs/SC-20261111-07_QD238/t2l1_qua_cac_bo.png) · [046a_ls_theo_buoc](figs/SC-20261108-44_TONG_KET_29/046a_ls_theo_buoc.png)
  - Bằng chứng xong: DoD: README DRAFT → Andy APPROVE → chạy → báo cáo + sổ cái

#### Bước 4. Thu gọn khung LineVue — E3 · ô James THÊM · ▶ một phần

**Hồ sơ của bước:** FID-015 (chưa viết) · [EXP-011](../../../../experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/README.md) · EXP-001 (chưa viết)

**Sổ cái nhắc tới:** [SC-20261103-09](#sc-20261103-09) (03/11) · [SC-20261102-08](#sc-20261102-08) (02/11) · [SC-20261102-06](#sc-20261102-06) (02/11) · [SC-20261031-01](#sc-20261031-01) (31/10) · [SC-20261029-05](#sc-20261029-05) (29/10)

**Hình thí nghiệm:** [t1_t4_va_t3](../../../../experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/figs/t1_t4_va_t3.png)

- **ALN-035 — Khung trùng nội dung LineVue** · [Done] · Claude + Andy
  - Hồ sơ: [EXP-011](../../../../experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/README.md) · CONS-028
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-08](#sc-20261102-08) (02/11) · [SC-20261102-06](#sc-20261102-06) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11) · [SC-20261101-04](#sc-20261101-04) (01/11) · [SC-20261101-01](#sc-20261101-01) (01/11)
  - Hình: [t1_t4_va_t3](../../../../experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/figs/t1_t4_va_t3.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [exp_done_chuan](figs/SC-20261102-08_QD86_E4/exp_done_chuan.png) · [exp_done_chuan](figs/SC-20261102-06_CA021_EXP_CHUAN/exp_done_chuan.png) · [ma_tran_nham_m1](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/ma_tran_nham_m1.png)
  - Bằng chứng xong: DoD: EXP-011 DONE
- **ALN-117 — Viết FID thu gọn khung + README EXP-001 (tách khỏi FID-003 theo QĐ 41, hiện chưa có tệp)** · [Blocked] · Claude → Andy
  - Hồ sơ: EXP-001 · [FID-003](../../../../docs/features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) · CONS-028
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-15](#sc-20261102-15) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11) · [SC-20261101-04](#sc-20261101-04) (01/11) · [SC-20261101-02](#sc-20261101-02) (01/11)
  - Hình: [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [box_giu_theo_lop](figs/SC-20261102-15_RPT011_NGHIEM_THU_FID003/box_giu_theo_lop.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png) · [phan_bo_hydro_linevue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png) · [duoc_khong_duoc](figs/SC-20261101-07_CHONG_HARKING/duoc_khong_duoc.png)
  - Bằng chứng xong: DoD: FID + README EXP-001 APPROVED
- **ALN-037 — Thu gọn khung LineVue (giảm công vẽ)** · [Blocked] · Claude
  - Hồ sơ: EXP-001 · CONS-028
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-12](#sc-20261115-12) (15/11) · [SC-20261108-32](#sc-20261108-32) (08/11) · [SC-20261104-21](#sc-20261104-21) (04/11) · [SC-20261104-03](#sc-20261104-03) (04/11) · [SC-20261103-18](#sc-20261103-18) (03/11) · [SC-20261103-17](#sc-20261103-17) (03/11) · [SC-20261103-16](#sc-20261103-16) (03/11)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [F120_scratch_vs_cham_den_bui](figs/SC-20261108-32_EXP047/F120_scratch_vs_cham_den_bui.png) · [f1_be_rong_vet_vs_o_mask](figs/SC-20261104-21_MASK/f1_be_rong_vet_vs_o_mask.png) · [fid000_v06_v07](figs/SC-20261104-03_FID000_V07/fid000_v06_v07.png) · [moc_gpt_va_rfdetr_hydro](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/moc_gpt_va_rfdetr_hydro.png) · [exp020_ly_do_can_train_linevue](figs/SC-20261103-17_KE_HOACH_SAU_LVL/exp020_ly_do_can_train_linevue.jpg)
  - Bằng chứng xong: DoD: EXP-001 DONE (phủ 100 % clip, giảm ≥ 50 %)

#### Bước 5. Build gold set — người vẽ, không bao giờ train (+ thước đo, chia, khoá, chặn rò) — E4 · ô James J02 · ▶ một phần

**Hồ sơ của bước:** [FID-000](../../../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · [FID-001](../../../../docs/features/ALN-FID-001_20261029_CHIA_GOLD_HYDRO.md) · [FID-002](../../../../docs/features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · [FID-006](../../../../docs/features/ALN-FID-006_20261030_CHEP_CODE_DOT_3B.md) · [FID-013](../../../../docs/features/ALN-FID-013_20261030_BO_CHAN_RO.md) · [FID-022](../../../../docs/features/ALN-FID-022_20261117_TRANG_VERIFY_NGUOI.md) · [EXP-012](../../../../experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/README.md)

**Sổ cái nhắc tới:** [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-17](#sc-20261115-17) (15/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261114-34](#sc-20261114-34) (14/11) · [SC-20261106-06](#sc-20261106-06) (06/11) · [SC-20261106-05](#sc-20261106-05) (06/11) · [SC-20261106-04](#sc-20261106-04) (06/11) · [SC-20261106-03](#sc-20261106-03) (06/11) · [SC-20261106-02](#sc-20261106-02) (06/11) · [SC-20261106-01](#sc-20261106-01) (06/11) · [SC-20261105-20](#sc-20261105-20) (05/11)

**Hình thí nghiệm:** —

- **ALN-022 — Thước đo — đặc tả (hợp đồng chỉ số)** · [Done] · Claude → Andy
  - Hồ sơ: [FID-000](../../../../docs/features/ALN-FID-000_20261029_THUOC_DO.md)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-17](#sc-20261115-17) (15/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11) · [SC-20261104-20](#sc-20261104-20) (04/11) · [SC-20261104-12](#sc-20261104-12) (04/11)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [phan_bo_mau](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/figs/phan_bo_mau.png) · [kien_truc_v15](figs/SC-20261115-07_QD325_V15/kien_truc_v15.png) · [nghiem_thu_fid008](figs/SC-20261105-17_QD150/nghiem_thu_fid008.png) · [f1_be_rong_vet_vs_o_mask](figs/SC-20261104-21_MASK/f1_be_rong_vet_vs_o_mask.png) · [exp035](figs/SC-20261104-20_PHIEN21/exp035.png)
  - Bằng chứng xong: DoD: FID-000 APPROVED
- **ALN-023 — Thước đo — code + test (ghép, IoU, R@K, đơn vị, KTC, INCONCLUSIVE)** · [Blocked] · Claude
  - Hồ sơ: [FID-000](../../../../docs/features/ALN-FID-000_20261029_THUOC_DO.md)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-17](#sc-20261115-17) (15/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261112-25](#sc-20261112-25) (12/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [phan_bo_mau](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/figs/phan_bo_mau.png) · [kien_truc_v15](figs/SC-20261115-07_QD325_V15/kien_truc_v15.png) · [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [lv_cat_san_mau](figs/SC-20261112-25_QD261/lv_cat_san_mau.png) · [nghiem_thu_fid008](figs/SC-20261105-17_QD150/nghiem_thu_fid008.png)
  - Bằng chứng xong: DoD: module score + test canary xanh
- **ALN-025 — Chia gold Hydro** · [Backlog] · Claude → Andy
  - Hồ sơ: [FID-001](../../../../docs/features/ALN-FID-001_20261029_CHIA_GOLD_HYDRO.md) · [CONS-009](../../../../docs/records/consultations/ALN-CONS-009_20261030_CONSULTATION_REQUEST_CHIA_GOLD_HYDRO.md) · [CONS-021](../../../../docs/records/consultations/ALN-CONS-021_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID001.md)
  - Sổ cái: [SC-20261105-20](#sc-20261105-20) (05/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261030-07](#sc-20261030-07) (30/10) · [SC-20261030-05](#sc-20261030-05) (30/10) · [SC-20261030-01](#sc-20261030-01) (30/10) · [SC-20261029-05](#sc-20261029-05) (29/10) · [SC-20261029-04](#sc-20261029-04) (29/10)
  - Hình: [gan_trung_theo_khoang_khung](figs/SC-20261105-20_CA033/gan_trung_theo_khoang_khung.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png) · [phan_bo_hydro_linevue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png) · [test_va_pha_thu](figs/SC-20261030-07_CODE_DO_DOT_3A1/test_va_pha_thu.png) · [holdout_vs_kfold_theo_lop](figs/SC-20261030-05_BO_HOLDOUT_HYDRO/holdout_vs_kfold_theo_lop.png) · [holdout_vs_kfold_theo_lop](figs/SC-20261030-01_CHIA_GOLD_TU_VAN/holdout_vs_kfold_theo_lop.png)
  - Bằng chứng xong: DoD: FID-001 DONE + test chia + 2 kiểm rò
- **ALN-028 — Khoá phép chia 5-fold Hydro (sha256) — không holdout Hydro (QĐ 25)** · [Done] · Claude
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: [SC-20261030-05](#sc-20261030-05) (30/10)
  - Hình: [holdout_vs_kfold_theo_lop](figs/SC-20261030-05_BO_HOLDOUT_HYDRO/holdout_vs_kfold_theo_lop.png)
  - Bằng chứng xong: DoD: split_hydro_lock.json (danh sách cụm → fold + sha256)
- **ALN-030 — QĐ 238: README nghiệm thu B0 trên gold E3 = ALN-EXP-080 v0.1 DRAFT (chờ Andy duyệt) · Nghiệm thu vận hành LineVue `_09` một lần (ALN-FID-002 v0.3; CON** · [Backlog] · Claude → Andy · NOTE CHỜ (Andy Tin #1919, QĐ 351 B3): "gold E3" là cách gọi cũ — E3 = Validation (DEV_REGRESSION, QĐ 327), số B0 trên E3 là số DEV, không phải nghiệm thu; đổi tên / mục đích khi tới T36 / T07
  - Hồ sơ: [EXP-080](../../../../experiments/ALN-EXP-080_20261111_NGHIEM_THU_B0_E3/README.md) · [FID-002](../../../../docs/features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · CONS-028 · [RPT-025](../../../../docs/records/reports/ALN-RPT-025_20261106_NGHIEM_THU_09/README.md)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261113-14](#sc-20261113-14) (13/11) · [SC-20261113-13](#sc-20261113-13) (13/11) · [SC-20261113-12](#sc-20261113-12) (13/11) · [SC-20261113-10](#sc-20261113-10) (13/11) · [SC-20261113-09](#sc-20261113-09) (13/11) · [SC-20261111-10](#sc-20261111-10) (11/11)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [kien_truc_v15](figs/SC-20261115-07_QD325_V15/kien_truc_v15.png) · [f1_pipeline_b3](figs/SC-20261113-09_RPT044/f1_pipeline_b3.png) · [tong_quan](figs/SC-20261111-10_PHIEN36/tong_quan.png) · [t2l1_qua_cac_bo](figs/SC-20261111-07_QD238/t2l1_qua_cac_bo.png) · [ses25_tong_ket](figs/SC-20261106-14_SES25/ses25_tong_ket.png)
  - Bằng chứng xong: DoD: FID-002 DONE
- **ALN-031 — E2 — vẽ tay 10 ảnh LineVue khoá (8489faa9…) bấm giờ → T_manual (bước 2b, QĐ 112) · mốc giờ S1-007 — chỉ đo giờ, nhãn không vào train** · [In Progress] · Andy
  - Hồ sơ: CONS-028
  - Sổ cái: [SC-20261115-12](#sc-20261115-12) (15/11) · [SC-20261103-42](#sc-20261103-42) (03/11) · [SC-20261103-18](#sc-20261103-18) (03/11) · [SC-20261103-17](#sc-20261103-17) (03/11) · [SC-20261103-16](#sc-20261103-16) (03/11) · [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-20](#sc-20261102-20) (02/11) · [SC-20261102-19](#sc-20261102-19) (02/11)
  - Hình: [luot_train](figs/SC-20261103-42_QD116_EXP026_DUNG/luot_train.png) · [moc_gpt_va_rfdetr_hydro](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/moc_gpt_va_rfdetr_hydro.png) · [exp020_ly_do_can_train_linevue](figs/SC-20261103-17_KE_HOACH_SAU_LVL/exp020_ly_do_can_train_linevue.jpg) · [bay_b2_luat_cham_vs_iou_KHOA_QD92](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/bay_b2_luat_cham_vs_iou_KHOA_QD92.png) · [lvl010_hydro_train_vs_zeroshot](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/lvl010_hydro_train_vs_zeroshot.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png)
  - Bằng chứng xong: DoD: moc_gio_ve_tay.json
- **ALN-032 — Khoá nghiệm thu `_09` + niêm phong `_14` (sha256, sổ lượt đọc)** · [Blocked] · Claude
  - Hồ sơ: CONS-028
  - Sổ cái: [SC-20261115-12](#sc-20261115-12) (15/11) · [SC-20261103-18](#sc-20261103-18) (03/11) · [SC-20261103-17](#sc-20261103-17) (03/11) · [SC-20261103-16](#sc-20261103-16) (03/11) · [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-03](#sc-20261102-03) (02/11)
  - Hình: [moc_gpt_va_rfdetr_hydro](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/moc_gpt_va_rfdetr_hydro.png) · [exp020_ly_do_can_train_linevue](figs/SC-20261103-17_KE_HOACH_SAU_LVL/exp020_ly_do_can_train_linevue.jpg) · [bay_b2_luat_cham_vs_iou_KHOA_QD92](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/bay_b2_luat_cham_vs_iou_KHOA_QD92.png) · [lvl010_hydro_train_vs_zeroshot](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/lvl010_hydro_train_vs_zeroshot.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png)
  - Bằng chứng xong: DoD: holdout_linevue_lock.json
- **ALN-042 — Chép code đợt 3b (store / gold / split_audit / train_gate + vá leak_guard H1–H3)** · [Blocked] · Claude
  - Hồ sơ: [FID-006](../../../../docs/features/ALN-FID-006_20261030_CHEP_CODE_DOT_3B.md) · [FID-005](../../../../docs/features/ALN-FID-005_20261030_CHEP_CODE_DOT_3A.md)
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261112-25](#sc-20261112-25) (12/11) · [SC-20261103-28](#sc-20261103-28) (03/11) · [SC-20261031-01](#sc-20261031-01) (31/10) · [SC-20261030-07](#sc-20261030-07) (30/10)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [lv_cat_san_mau](figs/SC-20261112-25_QD261/lv_cat_san_mau.png) · [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png) · [so_test_theo_phien](figs/SC-20261031-01_LUU_DO_JAMES_BO_LOP/so_test_theo_phien.png) · [test_va_pha_thu](figs/SC-20261030-07_CODE_DO_DOT_3A1/test_va_pha_thu.png)
  - Bằng chứng xong: DoD: FID-006 DONE
- **ALN-047 — Bộ chặn rò (governance code) — 13 mục 🛡️ ALN-RPT-007 §3f (R16 / R17 mã ảnh mờ · R20 / R31 / R23 bộ chặn gold + nguồn gốc checkpoint · R25 · R26 / R27 ** · [In Progress] · Claude
  - Hồ sơ: [RPT-007](../../../../docs/records/reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/README.md) · [FID-013](../../../../docs/features/ALN-FID-013_20261030_BO_CHAN_RO.md)
  - Sổ cái: [SC-20261105-19](#sc-20261105-19) (05/11) · [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261103-41](#sc-20261103-41) (03/11) · [SC-20261103-40](#sc-20261103-40) (03/11) · [SC-20261103-39](#sc-20261103-39) (03/11) · [SC-20261103-37](#sc-20261103-37) (03/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261101-05](#sc-20261101-05) (01/11)
  - Hình: [r01_khung_lien_nhau](../../../../docs/records/reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/figs/r01_khung_lien_nhau.png) · [r03_hai_mat](../../../../docs/records/reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/figs/r03_hai_mat.png) · [welded_bent_hien_co](figs/SC-20261105-19_QD152/welded_bent_hien_co.png) · [exp027_ket_qua](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png) · [hoi_to](figs/SC-20261103-41_ALN163_RPT018/hoi_to.png) · [khung_gan_nhat](figs/SC-20261103-41_ALN163_RPT018/khung_gan_nhat.png)
  - Bằng chứng xong: DoD: FID bộ chặn rò APPROVED + code + test canary đỏ khi vi phạm (vd ảnh ni_09 trong manifest train · tên val_anomaly_ trong prompt) + RPT-007 cập nhật ENFORCED
- **ALN-163 — Khoá gold E3 theo TOÀN cụm khung ở mọi pipeline (FID-013 v1.2 §3.3b, QĐ 114 / 115): gold_registry gold_images 20 ảnh + R20 theo sha / cụm toàn kho (ga** · [Done] · Claude
  - Hồ sơ: [FID-013](../../../../docs/features/ALN-FID-013_20261030_BO_CHAN_RO.md) · [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) · [RPT-018](../../../../docs/records/reports/ALN-RPT-018_20261103_NGHIEM_THU_KHOA_GOLD_E3/README.md) · [EXP-026](../../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/README.md)
  - Sổ cái: [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261103-46](#sc-20261103-46) (03/11) · [SC-20261103-45](#sc-20261103-45) (03/11) · [SC-20261103-44](#sc-20261103-44) (03/11) · [SC-20261103-43](#sc-20261103-43) (03/11) · [SC-20261103-42](#sc-20261103-42) (03/11) · [SC-20261103-41](#sc-20261103-41) (03/11) · [SC-20261103-40](#sc-20261103-40) (03/11)
  - Hình: [a_so_gpt](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png) · [fp_phan_tich](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/fp_phan_tich.png) · [hoi_to](../../../../docs/records/reports/ALN-RPT-018_20261103_NGHIEM_THU_KHOA_GOLD_E3/figs/hoi_to.png) · [khung_gan_nhat](../../../../docs/records/reports/ALN-RPT-018_20261103_NGHIEM_THU_KHOA_GOLD_E3/figs/khung_gan_nhat.png) · [dv_seed](../../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/figs/dv_seed.png) · [exp027_ket_qua](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png)
  - Bằng chứng xong: DoD: test đỏ trước T5b–T5l → code → tiêu chí 8–17 FID-013 §4 đạt → ALN-RPT-018 nghiệm thu (bảng tiêu chí + output test + hồi tố + khung gần nhất) + sổ cái
- **ALN-164 — Gold LineVue đợt 2 — mở rộng gold sau cổng Stage 0 (QĐ 117): A vẽ mù thêm ~30–40 ảnh từ 1.544 ảnh chưa xem · B dùng 2 lượt quay _09 / _14 (420 ảnh, độ** · [To Do] · Andy vẽ · Claude chọn + khoá danh sách
  - Hồ sơ: [EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261111-07](#sc-20261111-07) (11/11) · [SC-20261106-06](#sc-20261106-06) (06/11) · [SC-20261104-12](#sc-20261104-12) (04/11) · [SC-20261104-10](#sc-20261104-10) (04/11) · [SC-20261104-05](#sc-20261104-05) (04/11) · [SC-20261104-03](#sc-20261104-03) (04/11) · [SC-20261104-02](#sc-20261104-02) (04/11)
  - Hình: [exp027_ket_qua](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/figs/exp027_ket_qua.png) · [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [t2l1_qua_cac_bo](figs/SC-20261111-07_QD238/t2l1_qua_cac_bo.png) · [N09-04](figs/SC-20261106-06_QD156/N09-04.jpg) · [f1_ket_qua](figs/SC-20261104-12_EXP033/f1_ket_qua.png) · [f2_loai_box](figs/SC-20261104-12_EXP033/f2_loai_box.png)
  - Bằng chứng xong: DoD: Andy chọn A / B → kế hoạch chọn ảnh (cân bằng cụm, khoá sha, guard cụm) → Andy vẽ mù + bam_gio → khoá + đăng ký bo_nhan + gold_registry → chấm lại nhánh EXP-027
- **ALN-165 — Vẽ lại lưu đồ cho khách: bám đúng 15 ô slide James (A 1–6 · B 6–15), mỗi ô ghi dữ liệu vào (LineVue / Hydro · số ảnh / vết · vai trò TRAIN / GOLD / KI** · [In Progress] · Claude vẽ · Andy duyệt
  - Hồ sơ: RPT-012
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261107-04](#sc-20261107-04) (07/11) · [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261104-01](#sc-20261104-01) (04/11) · [SC-20261103-46](#sc-20261103-46) (03/11) · [SC-20261103-13](#sc-20261103-13) (03/11) · [SC-20261102-24](#sc-20261102-24) (02/11)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [chi_so_acc_p_r_f1](figs/SC-20261113-16_QD268/chi_so_acc_p_r_f1.png) · [iou_theo_lech](figs/SC-20261107-04_QD161/iou_theo_lech.png) · [exp027_ket_qua](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png) · [luu_do_buoc6_khep](figs/SC-20261103-13_QD100_KHEP_BUOC/luu_do_buoc6_khep.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png)
  - Bằng chứng xong: DoD: Bản nháp HTML mới cạnh bản FINAL (không ghi đè) → Andy review → Andy duyệt mới thay luu_do_stage_0_1_2(_en).html + PNG + RPT-012
- **ALN-122 — FID-000 v0.7 — Metric A / B / G / C, mask (IoU / Dice) + OBB riêng, độ phủ, báo động giả tập sạch vận hành (CONS-028 F16)** · [Done] · Claude; Andy duyệt
  - Hồ sơ: [FID-000](../../../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · CONS-028
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-17](#sc-20261115-17) (15/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11) · [SC-20261104-20](#sc-20261104-20) (04/11) · [SC-20261104-12](#sc-20261104-12) (04/11)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [phan_bo_mau](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/figs/phan_bo_mau.png) · [kien_truc_v15](figs/SC-20261115-07_QD325_V15/kien_truc_v15.png) · [nghiem_thu_fid008](figs/SC-20261105-17_QD150/nghiem_thu_fid008.png) · [f1_be_rong_vet_vs_o_mask](figs/SC-20261104-21_MASK/f1_be_rong_vet_vs_o_mask.png) · [exp035](figs/SC-20261104-20_PHIEN21/exp035.png)
  - Bằng chứng xong: DoD: FID-000 v0.7 APPROVED
- **ALN-148 — Thêm 3 luật đo vào mẫu EXP (AIMS §13.1 E11): tỉ lệ diện tích box / vết cạnh mọi R ghép tâm · cấp ảnh kèm chỉ số trong video · Stage 2 dùng checkpoint ** · [Waiting Andy] · Claude → Andy duyệt AIMS
  - Hồ sơ: [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) · [RPT-033](../../../../docs/records/reports/ALN-RPT-033_20261108_KIEM_GO_NOGO_ALN199/README.md) · [EXP-030](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md)
  - Sổ cái: [SC-20261109-16](#sc-20261109-16) (09/11) · [SC-20261108-47](#sc-20261108-47) (08/11) · [SC-20261108-46](#sc-20261108-46) (08/11) · [SC-20261108-38](#sc-20261108-38) (08/11) · [SC-20261106-02](#sc-20261106-02) (06/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261105-15](#sc-20261105-15) (05/11) · [SC-20261105-14](#sc-20261105-14) (05/11)
  - Hình: [b1_13_cau_hinh](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/figs/b1_13_cau_hinh.png) · [b2_R05_nhanh](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/figs/b2_R05_nhanh.png) · [p30_thao_tac_q4](figs/SC-20261109-16_TONG_KET_P30/p30_thao_tac_q4.png) · [nhan_audit_theo_nguon](figs/SC-20261108-47_QD196/nhan_audit_theo_nguon.png) · [nhan_audit_theo_nguon](figs/SC-20261108-46_QD195/nhan_audit_theo_nguon.png) · [thu_4box_ABC](figs/SC-20261108-38_QD190/thu_4box_ABC.jpg)
  - Bằng chứng xong: DoD: AIMS + EXP_TEMPLATE cập nhật, check_docs xanh

#### Bước 6. Candidate: RF 1 lớp + pixel + GPT Discovery → Candidate Store → đặc tính → cổng VLM gọi tên (QĐ 318 / 319 / 324) — E5 · ô James J03 J19 J20 · ▶ một phần

**Hồ sơ của bước:** [FID-014](../../../../docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) · [FID-008](../../../../docs/features/ALN-FID-008_20261104_MASK_OBB.md) · [FID-013](../../../../docs/features/ALN-FID-013_20261030_BO_CHAN_RO.md) · FID-011 (chưa viết) · [FID-023](../../../../docs/features/ALN-FID-023_20261115_CANDIDATE_STORE.md) · [FID-024](../../../../docs/features/ALN-FID-024_20261118_FEATURE_ENGINE.md) · [FID-025](../../../../docs/features/ALN-FID-025_20261118_HO_SO_CAP.md) · [EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) · [EXP-020](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/README.md) · [EXP-003](../../../../experiments/ALN-EXP-003_20261030_BENCHMARK_QWEN/README.md) · EXP-014 (chưa viết) · [EXP-018](../../../../experiments/ALN-EXP-018_20261102_S1_STAGE0_RFDETR_HYDRO_RAW/README.md) · EXP-004 (chưa viết) · [EXP-039](../../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/README.md) · [EXP-040](../../../../experiments/ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/README.md) · [EXP-041](../../../../experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/README.md) · [EXP-042](../../../../experiments/ALN-EXP-042_20261106_LOC_NHAN_GPT_NGHI_LAN/README.md) · [EXP-043](../../../../experiments/ALN-EXP-043_20261107_DINOV2_TREN_NHAN_ANDY/README.md)

**Sổ cái nhắc tới:** [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-21](#sc-20261115-21) (15/11) · [SC-20261115-16](#sc-20261115-16) (15/11) · [SC-20261115-15](#sc-20261115-15) (15/11) · [SC-20261112-10](#sc-20261112-10) (12/11) · [SC-20261108-37](#sc-20261108-37) (08/11) · [SC-20261107-10](#sc-20261107-10) (07/11) · [SC-20261107-07](#sc-20261107-07) (07/11) · [SC-20261107-03](#sc-20261107-03) (07/11) · [SC-20261107-02](#sc-20261107-02) (07/11) · [SC-20261106-14](#sc-20261106-14) (06/11) · [SC-20261106-13](#sc-20261106-13) (06/11)

**Hình thí nghiệm:** [hy_chan_doan](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/hy_chan_doan.png) · [lv_25_anh_x1](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/lv_25_anh_x1.png) · [lv_3_prompt](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/lv_3_prompt.png) · [g3_so_gpt](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/figs/g3_so_gpt.png) · [box_roi_theo_lop](../../../../experiments/ALN-EXP-018_20261102_S1_STAGE0_RFDETR_HYDRO_RAW/figs/box_roi_theo_lop.png) · [ten_01](../../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/figs/ten_01.png) · [ten_02](../../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/figs/ten_02.png) · [ten_03](../../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/figs/ten_03.png)

- **ALN-142 — E1 tiếp: prompt v2.4 "nới có kiểm soát" (bảng lớp ↔ dấu hiệu vật lý) → khám phá LV 25 ×1 (tuỳ Andy; Hydro chỉ mẫu nhỏ ~30 khung spaced strand — CA-025** · [Done] · Claude soạn / chạy · Andy duyệt prompt + vẽ lô mới
  - Hồ sơ: [EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) · [RPT-013](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md) · [CONS-041](../../../../docs/records/consultations/ALN-CONS-041_20261102_CONSULTATION_REQUEST_E1_GPT_TIM_VUNG.md) · EXP-037
  - Sổ cái: [SC-20261115-29](#sc-20261115-29) (15/11) · [SC-20261112-10](#sc-20261112-10) (12/11) · [SC-20261106-09](#sc-20261106-09) (06/11) · [SC-20261103-23](#sc-20261103-23) (03/11) · [SC-20261103-15](#sc-20261103-15) (03/11) · [SC-20261103-14](#sc-20261103-14) (03/11) · [SC-20261103-13](#sc-20261103-13) (03/11) · [SC-20261103-12](#sc-20261103-12) (03/11)
  - Hình: [hy_chan_doan](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/hy_chan_doan.png) · [lv_25_anh_x1](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/lv_25_anh_x1.png) · [ca024_box_mat_goc_xoay](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/ca024_box_mat_goc_xoay.png) · [dai_cap_25_anh_b3](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/dai_cap_25_anh_b3.png) · [so_sanh](figs/SC-20261112-10_EXP091/so_sanh.png) · [h1_hydro_thuoc_tinh](figs/SC-20261106-09_RPT028/h1_hydro_thuoc_tinh.png)
  - Bằng chứng xong: DoD: prompt v2.4 khoá sha (QĐ mới) · kết quả lô mới + D6 · báo cáo + sổ cái cùng lượt
- **ALN-143 — Hậu quả CA-024 (CVAT bỏ góc xoay): ghi ảnh hưởng lên RPT-010 (T11 M1 cắt từ box sai) · rà cvat_t8.py và mọi chỗ đọc `points` CVAT · đóng CA-024** · [To Do] · Claude
  - Hồ sơ: [RPT-010](../../../../docs/records/reports/ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md)
  - Sổ cái: [SC-20261103-07](#sc-20261103-07) (03/11) · [SC-20261103-01](#sc-20261103-01) (03/11) · [SC-20261102-17](#sc-20261102-17) (02/11) · [SC-20261102-14](#sc-20261102-14) (02/11) · [SC-20261102-12](#sc-20261102-12) (02/11) · [SC-20261102-10](#sc-20261102-10) (02/11) · [SC-20261102-07](#sc-20261102-07) (02/11)
  - Hình: [r_theo_lop_va_co](figs/SC-20261103-07_TONG_KET_PHIEN_16/r_theo_lop_va_co.png) · [box_ngang_6](figs/SC-20261103-01_CA024_BOX_XOAY/box_ngang_6.png) · [uu_tien](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png) · [dong_thuan_3_nguon](figs/SC-20261102-10_QD87_CONS036/dong_thuan_3_nguon.png) · [do_tin_theo_nhan](figs/SC-20261102-07_QD85_DO_TIN/do_tin_theo_nhan.png)
  - Bằng chứng xong: DoD: RPT-010 có mục đính chính · cvat_t8.py đọc rotation (test) hoặc ghi rõ không dùng box xoay · CA-024 ĐÓNG
- **ALN-145 — QĐ bố trí lớp sau bước 6: spaced strand + vết mảnh / nhỏ (< 20 px) → người vẽ + detector học nhãn đã duyệt (Stage 1 → 2), không giao GPT — giải quyết:** · [Backlog] · Andy quyết · Claude cập nhật bộ FINAL
  - Hồ sơ: [RPT-013](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md) · CONS-040 · RPT-012
  - Sổ cái: [SC-20261115-29](#sc-20261115-29) (15/11) · [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261107-04](#sc-20261107-04) (07/11) · [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261104-01](#sc-20261104-01) (04/11)
  - Hình: [ca024_box_mat_goc_xoay](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/ca024_box_mat_goc_xoay.png) · [dai_cap_25_anh_b3](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/dai_cap_25_anh_b3.png) · [qd_trong_tai_lieu_cuoi_phien50](figs/SC-20261115-09_PHIEN50/qd_trong_tai_lieu_cuoi_phien50.png) · [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [chi_so_acc_p_r_f1](figs/SC-20261113-16_QD268/chi_so_acc_p_r_f1.png) · [iou_theo_lech](figs/SC-20261107-04_QD161/iou_theo_lech.png)
  - Bằng chứng xong: DoD: QĐ + bộ FINAL (lưu đồ · CONS-040 · bảng kết quả) + ISO cập nhật cùng lượt (RPT-012 luật 8)
- **ALN-146 — QĐ đốm đen (điểm 6a RPT-013): thêm lớp / thuộc tính riêng hay giữ chuẩn Hydro coi là vùng âm — giải quyết: chuẩn Hydro ↔ LineVue lệch, cùng một vết lú** · [Backlog] · Andy quyết
  - Hồ sơ: [RPT-013](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md) · CONS-040
  - Sổ cái: [SC-20261115-29](#sc-20261115-29) (15/11) · [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261107-04](#sc-20261107-04) (07/11) · [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261104-01](#sc-20261104-01) (04/11)
  - Hình: [ca024_box_mat_goc_xoay](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/ca024_box_mat_goc_xoay.png) · [dai_cap_25_anh_b3](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/dai_cap_25_anh_b3.png) · [qd_trong_tai_lieu_cuoi_phien50](figs/SC-20261115-09_PHIEN50/qd_trong_tai_lieu_cuoi_phien50.png) · [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [chi_so_acc_p_r_f1](figs/SC-20261113-16_QD268/chi_so_acc_p_r_f1.png) · [iou_theo_lech](figs/SC-20261107-04_QD161/iou_theo_lech.png)
  - Bằng chứng xong: DoD: QĐ + hồ sơ lớp (QĐ 84) / luật vẽ cập nhật trước E2
- **ALN-134 — Andy quyết D1–D12 cho kế hoạch E1–E3 (Andy_Note/ke_hoach_E1_E3.md §2): D1 QĐ 5 vs QĐ 59 / 88 · D2 E1 có phạm QĐ 88 · D3 README / prompt E1 · D4 dải cá** · [Done] · Andy
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: [SC-20261102-20](#sc-20261102-20) (02/11) · [SC-20261102-19](#sc-20261102-19) (02/11)
  - Hình: [nguon_nhap_linevue](figs/SC-20261102-19_KE_HOACH_E1_E3/nguon_nhap_linevue.png)
  - Bằng chứng xong: QĐ 91 — Andy #697 "TRONG PHẦN NÀY DUYỆT KẾ HOẠCH VÀ GHI LƯU VÀO BÁO CÁO KẾ HOẠCH TỪ DÒNG 1466 gpt_audit.md" (2026-11-02): D1 (i) · D2 · D3 · D4 (b) · D5 10 USD · D6 · D7 (a) · D8 có · D10 · D12 chốt theo đề xuất GPT; D9 
- **ALN-132 — E1 — GPT tìm vùng (khâu A, bỏ lớp) cắt dải cáp ×1 / ×2: 25 ảnh pilot LineVue (nhãn Andy khoá, operational reference) + Hydro 226 khung EXP-017 (tách n** · [Done] · Claude; Andy duyệt README
  - Hồ sơ: [EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) · CONS-028 · [EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) · [FID-000](../../../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · [RPT-013](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md) · CONS-040 · [FID-003](../../../../docs/features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-29](#sc-20261115-29) (15/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-17](#sc-20261115-17) (15/11) · [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11)
  - Hình: [m2_ly_do_uncertain](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/m2_ly_do_uncertain.png) · [ma_tran_nham_m1](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/ma_tran_nham_m1.png) · [hy_chan_doan](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/hy_chan_doan.png) · [lv_25_anh_x1](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/lv_25_anh_x1.png) · [ca024_box_mat_goc_xoay](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/ca024_box_mat_goc_xoay.png) · [dai_cap_25_anh_b3](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/dai_cap_25_anh_b3.png)
  - Bằng chứng xong: DoD: README EXP E1 APPROVED (XONG — v1.1, QĐ 96) → chạy (XONG 03/11: LV v2.2 D6 ×1 INCONCLUSIVE · Hydro chẩn đoán · v2.3 khám phá; RPT-013) → khoá E1 chờ Andy · chạy → ket_qua.json + báo cáo §6 + sổ cái cùng lượt · READM
- **ALN-139 — Gate 3 — RF-DETR Hydro 7 lớp diagnostic trên 25 ảnh pilot (CONS-040 X3): checkpoint train toàn Hydro · cắt dải + chuẩn hoá cỡ sợi (QĐ 14) · không lớp ** · [Done] · Claude
  - Hồ sơ: CONS-040 · [EXP-020](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/README.md) · [EXP-010](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md) · [EXP-038](../../../../experiments/ALN-EXP-038_20261105_DIEN_LOP_DAU_CUOI_NHAN_MOI/README.md)
  - Sổ cái: [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261107-04](#sc-20261107-04) (07/11) · [SC-20261106-02](#sc-20261106-02) (06/11) · [SC-20261105-18](#sc-20261105-18) (05/11) · [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261104-02](#sc-20261104-02) (04/11)
  - Hình: [g3_so_gpt](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/figs/g3_so_gpt.png) · [lv_cum_va_khoang](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/lv_cum_va_khoang.png) · [s1_lop_moi_nhom](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s1_lop_moi_nhom.png) · [qd_trong_tai_lieu_cuoi_phien50](figs/SC-20261115-09_PHIEN50/qd_trong_tai_lieu_cuoi_phien50.png) · [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [chi_so_acc_p_r_f1](figs/SC-20261113-16_QD268/chi_so_acc_p_r_f1.png)
  - Bằng chứng xong: DoD: README / EXP riêng APPROVED (Andy) → chạy sau khi E1 khoá cấu hình → báo cáo mô tả + sổ cái; không vào E3 / workflow; không gọi accuracy / recall độc lập
- **ALN-136 — Chuẩn hoá hồ sơ D12 (giữ lịch sử + provenance, không chặn thí nghiệm): EXP-018 → REJECTED cho mục tiêu Hydro → LineVue (giữ dataset_v2 + code dataset)** · [To Do] · Claude
  - Hồ sơ: [EXP-018](../../../../experiments/ALN-EXP-018_20261102_S1_STAGE0_RFDETR_HYDRO_RAW/README.md) · [EXP-003](../../../../experiments/ALN-EXP-003_20261030_BENCHMARK_QWEN/README.md)
  - Sổ cái: [SC-20261102-20](#sc-20261102-20) (02/11) · [SC-20261102-19](#sc-20261102-19) (02/11) · [SC-20261102-18](#sc-20261102-18) (02/11) · [SC-20261102-17](#sc-20261102-17) (02/11) · [SC-20261102-16](#sc-20261102-16) (02/11)
  - Hình: [box_roi_theo_lop](../../../../experiments/ALN-EXP-018_20261102_S1_STAGE0_RFDETR_HYDRO_RAW/figs/box_roi_theo_lop.png) · [nguon_nhap_linevue](figs/SC-20261102-19_KE_HOACH_E1_E3/nguon_nhap_linevue.png) · [box_roi_theo_lop](figs/SC-20261102-18_PHIEN13/box_roi_theo_lop.png) · [uu_tien](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png) · [box_roi_theo_lop](figs/SC-20261102-16_S1_B1_B2/box_roi_theo_lop.png)
  - Bằng chứng xong: DoD: các README / tệp đổi trạng thái có dòng lịch sử ghi lý do + nguồn QĐ 91; không xoá kết quả cũ
- **ALN-137 — Đọc hết kết quả thử nghiệm cũ ở hai dự án trước CAL + LVL, và tổng hợp cùng kết quả AutoLine — mọi model (GPT, Qwen, DINO, Grounding DINO, RF-DETR, YO** · [Done] · Claude
  - Hồ sơ: RPT-012
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261107-04](#sc-20261107-04) (07/11) · [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261104-01](#sc-20261104-01) (04/11) · [SC-20261103-13](#sc-20261103-13) (03/11) · [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-23](#sc-20261102-23) (02/11)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [chi_so_acc_p_r_f1](figs/SC-20261113-16_QD268/chi_so_acc_p_r_f1.png) · [iou_theo_lech](figs/SC-20261107-04_QD161/iou_theo_lech.png) · [exp027_ket_qua](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png) · [luu_do_buoc6_khep](figs/SC-20261103-13_QD100_KHEP_BUOC/luu_do_buoc6_khep.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png)
  - Bằng chứng xong: Phiên 14 (Andy #703–#705): bang_ket_qua_thi_nghiem.md v1.0 Phần I chính thức (dữ liệu · ~25 model · theo khâu · khuyến nghị bố trí) + Phần II chi tiết A0 CAL 22 · A1 18 · A2 17 · A3 ALN 13 dòng; phần chưa đọc kỹ ghi rõ t
- **ALN-138 — Phiếu CONSULTATION REQUEST: bảng dữ liệu (Hydro chuyên gia · LineVue LVL nhãn chuẩn Andy v1.5 có mold / deposit / discoloration / shadow · T11 luật Hy** · [Done] · Claude → Andy gửi
  - Hồ sơ: RPT-012 · [CONS-039](../../../../docs/records/consultations/ALN-CONS-039_20261102_CLAUDE_TRA_LOI.md) · CONS-040
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261107-04](#sc-20261107-04) (07/11) · [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261104-01](#sc-20261104-01) (04/11)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [qd_trong_tai_lieu_cuoi_phien50](figs/SC-20261115-09_PHIEN50/qd_trong_tai_lieu_cuoi_phien50.png) · [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [chi_so_acc_p_r_f1](figs/SC-20261113-16_QD268/chi_so_acc_p_r_f1.png) · [iou_theo_lech](figs/SC-20261107-04_QD161/iou_theo_lech.png) · [luu_do_en_stage1](figs/SC-20261105-16_QD149/luu_do_en_stage1.png)
  - Bằng chứng xong: QĐ 93 (Andy #724 / #725): ALN-CONS-039 phiếu → trả lời Claude / Copilot / GPT → ALN-CONS-040 v1.0 APPROVED
- **ALN-050 — Benchmark Qwen (giây / ảnh, VRAM)** · [To Do] · Claude
  - Hồ sơ: [EXP-003](../../../../experiments/ALN-EXP-003_20261030_BENCHMARK_QWEN/README.md)
  - Sổ cái: — chưa có mục nào nhắc việc này
  - Hình: — chưa có
  - Bằng chứng xong: DoD: EXP-003 DONE
- **ALN-057 — Chạy thử Stage 0 — model nền RF-DETR 7 lớp Hydro đề xuất trên 25–50 ảnh LineVue → Andy sửa CVAT (kế hoạch S1, QĐ 89; thay Qwen 2B + GPT của bản cũ)** · [Backlog] · Claude + Andy
  - Hồ sơ: [EXP-018](../../../../experiments/ALN-EXP-018_20261102_S1_STAGE0_RFDETR_HYDRO_RAW/README.md) · [CONS-037](../../../../docs/records/consultations/ALN-CONS-037_20261102_CONSULTATION_REQUEST_EXP018_STAGE0_RFDETR.md) · [CONS-038](../../../../docs/records/consultations/ALN-CONS-038_20261102_CONSULTATION_REPORT_TONG_HOP_EXP018_STAGE0.md) · EXP-014
  - Sổ cái: [SC-20261102-19](#sc-20261102-19) (02/11) · [SC-20261102-18](#sc-20261102-18) (02/11) · [SC-20261102-17](#sc-20261102-17) (02/11) · [SC-20261102-16](#sc-20261102-16) (02/11)
  - Hình: [box_roi_theo_lop](../../../../experiments/ALN-EXP-018_20261102_S1_STAGE0_RFDETR_HYDRO_RAW/figs/box_roi_theo_lop.png) · [nguon_nhap_linevue](figs/SC-20261102-19_KE_HOACH_E1_E3/nguon_nhap_linevue.png) · [box_roi_theo_lop](figs/SC-20261102-18_PHIEN13/box_roi_theo_lop.png) · [uu_tien](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png) · [box_roi_theo_lop](figs/SC-20261102-16_S1_B1_B2/box_roi_theo_lop.png)
  - Bằng chứng xong: DoD: EXP-014 DONE
- **ALN-058 — So độ chính xác box Qwen với GPT (slide 3 mục 2)** · [Blocked] · Claude
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: — chưa có mục nào nhắc việc này
  - Hình: — chưa có
  - Bằng chứng xong: DoD: số P / R / F1 hai model trên cùng gold
- **ALN-053 — Stage 0 (VLM → SAM 3 → OBB)** · [Done] · Claude
  - Hồ sơ: [FID-008](../../../../docs/features/ALN-FID-008_20261104_MASK_OBB.md) · [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md)
  - Sổ cái: [SC-20261108-37](#sc-20261108-37) (08/11) · [SC-20261106-02](#sc-20261106-02) (06/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261105-15](#sc-20261105-15) (05/11) · [SC-20261105-09](#sc-20261105-09) (05/11) · [SC-20261105-08](#sc-20261105-08) (05/11) · [SC-20261105-06](#sc-20261105-06) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11)
  - Hình: [F146_dai_dien_mix_day_dac_may_tach_tot](figs/SC-20261108-37_QD189/F146_dai_dien_mix_day_dac_may_tach_tot.png) · [bo_anh_linevue](figs/SC-20261106-02_SES23/bo_anh_linevue.png) · [nghiem_thu_fid008](figs/SC-20261105-17_QD150/nghiem_thu_fid008.png) · [b2_R05_nhanh](figs/SC-20261105-15_QD148/b2_R05_nhanh.png) · [ty_le_box_xoay](figs/SC-20261105-09_QD142/ty_le_box_xoay.png) · [obb_robust_8_ca](figs/SC-20261105-08_FID008/obb_robust_8_ca.png)
  - Bằng chứng xong: DoD: FID-008 DONE
- **ALN-051 — EXP-004 model nền RF-DETR Small 7 lớp Hydro: 5-fold theo cụm (development CV) + checkpoint toàn Hydro (CONS-028 F03, F28 đợt 0)** · [Blocked] · Claude
  - Hồ sơ: EXP-004 · CONS-028 · [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md)
  - Sổ cái: [SC-20261103-23](#sc-20261103-23) (03/11) · [SC-20261103-18](#sc-20261103-18) (03/11) · [SC-20261103-17](#sc-20261103-17) (03/11) · [SC-20261103-16](#sc-20261103-16) (03/11) · [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-20](#sc-20261102-20) (02/11) · [SC-20261102-19](#sc-20261102-19) (02/11) · [SC-20261102-15](#sc-20261102-15) (02/11)
  - Hình: [exp020_g3](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp020_g3.png) · [exp021_lb](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp021_lb.png) · [moc_gpt_va_rfdetr_hydro](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/moc_gpt_va_rfdetr_hydro.png) · [exp020_ly_do_can_train_linevue](figs/SC-20261103-17_KE_HOACH_SAU_LVL/exp020_ly_do_can_train_linevue.jpg) · [bay_b2_luat_cham_vs_iou_KHOA_QD92](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/bay_b2_luat_cham_vs_iou_KHOA_QD92.png) · [lvl010_hydro_train_vs_zeroshot](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/lvl010_hydro_train_vs_zeroshot.png)
  - Bằng chứng xong: DoD: EXP-004 DONE
- **ALN-082 — FID-011 model nền Hydro — nguồn nháp Stage 0 ngay (QĐ 57) + model thích nghi khách + retrain theo F32** · [To Do] · Claude
  - Hồ sơ: FID-011 · CONS-028
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261103-27](#sc-20261103-27) (03/11) · [SC-20261103-26](#sc-20261103-26) (03/11) · [SC-20261103-16](#sc-20261103-16) (03/11) · [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [la_chong_lan](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png) · [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png) · [bay_b2_luat_cham_vs_iou_KHOA_QD92](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/bay_b2_luat_cham_vs_iou_KHOA_QD92.png) · [lvl010_hydro_train_vs_zeroshot](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/lvl010_hydro_train_vs_zeroshot.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png)
  - Bằng chứng xong: DoD: FID-011 DONE
- **ALN-120 — N2 GPT tìm vùng trên Hydro (cắt dải ×2 vs nguyên khung, cửa sổ chồng lấn WBF) + N8 open-vocab (CONS-028 F05)** · [Blocked] · Claude
  - Hồ sơ: CONS-028
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11) · [SC-20261101-04](#sc-20261101-04) (01/11) · [SC-20261101-01](#sc-20261101-01) (01/11)
  - Hình: [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [duoc_khong_duoc](figs/SC-20261101-07_CHONG_HARKING/duoc_khong_duoc.png) · [so_muc_theo_ngay](figs/SC-20261101-04_SAI_SOT_CA017_CA018/so_muc_theo_ngay.png) · [thu_tu_f28](figs/SC-20261101-01_CONS028_FINAL/thu_tu_f28.png)
  - Bằng chứng xong: DoD: README N2 DONE
- **ALN-121 — Khoá pipeline v0 (model nền + prompt + cấu hình + ngưỡng F21 / F26 + provenance) trước khi mở `_09` (CONS-028 F22, F28)** · [Blocked] · Claude; Andy duyệt
  - Hồ sơ: CONS-028
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-19](#sc-20261102-19) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11) · [SC-20261101-04](#sc-20261101-04) (01/11) · [SC-20261101-01](#sc-20261101-01) (01/11)
  - Hình: [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [nguon_nhap_linevue](figs/SC-20261102-19_KE_HOACH_E1_E3/nguon_nhap_linevue.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [duoc_khong_duoc](figs/SC-20261101-07_CHONG_HARKING/duoc_khong_duoc.png) · [so_muc_theo_ngay](figs/SC-20261101-04_SAI_SOT_CA017_CA018/so_muc_theo_ngay.png) · [thu_tu_f28](figs/SC-20261101-01_CONS028_FINAL/thu_tu_f28.png)
  - Bằng chứng xong: DoD: tệp khoá pipeline v0 + sha
- **ALN-150 — Nguồn phụ AnomalyCLIP (S5) cho lỗi cấu trúc (spaced) / khách chưa có nhãn — chỉ đo khi có ảnh spaced LineVue** · [Backlog] · Claude
  - Hồ sơ: [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) · EXP-031
  - Sổ cái: [SC-20261104-01](#sc-20261104-01) (04/11) · [SC-20261103-23](#sc-20261103-23) (03/11) · [SC-20261103-18](#sc-20261103-18) (03/11) · [SC-20261103-17](#sc-20261103-17) (03/11) · [SC-20261103-16](#sc-20261103-16) (03/11)
  - Hình: [exp027_ket_qua](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png) · [exp020_g3](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp020_g3.png) · [exp021_lb](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp021_lb.png) · [moc_gpt_va_rfdetr_hydro](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/moc_gpt_va_rfdetr_hydro.png) · [exp020_ly_do_can_train_linevue](figs/SC-20261103-17_KE_HOACH_SAU_LVL/exp020_ly_do_can_train_linevue.jpg) · [bay_b2_luat_cham_vs_iou_KHOA_QD92](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/bay_b2_luat_cham_vs_iou_KHOA_QD92.png)
  - Bằng chứng xong: DoD: QĐ + README EXP APPROVED
- **ALN-151 — Hydro: ô dải độ phân giải gốc vs cả khung cho lớp yếu (long scratch · bent · crushed) + chuẩn hoá chung (sợi 48 px) — trên phép chia 5-fold AutoLine** · [Backlog] · Claude
  - Hồ sơ: [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) · [EXP-010](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md) · [RPT-036](../../../../docs/records/reports/ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/README.md)
  - Sổ cái: [SC-20261103-23](#sc-20261103-23) (03/11) · [SC-20261103-18](#sc-20261103-18) (03/11) · [SC-20261103-17](#sc-20261103-17) (03/11) · [SC-20261103-16](#sc-20261103-16) (03/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261030-05](#sc-20261030-05) (30/10) · [SC-20261030-02](#sc-20261030-02) (30/10) · [SC-20261030-01](#sc-20261030-01) (30/10)
  - Hình: [lv_cum_va_khoang](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/lv_cum_va_khoang.png) · [s1_lop_moi_nhom](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s1_lop_moi_nhom.png) · [F118_nguong_sang_cham_den_be_mat_tho](../../../../docs/records/reports/ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/figs/F118_nguong_sang_cham_den_be_mat_tho.png) · [F120_scratch_vs_cham_den_bui](../../../../docs/records/reports/ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/figs/F120_scratch_vs_cham_den_bui.png) · [exp020_g3](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp020_g3.png) · [exp021_lb](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp021_lb.png)
  - Bằng chứng xong: DoD: README EXP APPROVED → chạy → báo cáo

#### Bước 7. SAM 3 tuỳ chọn SAU người xác nhận: box đã duyệt → mask (QĐ 319) — E5 · ô James J04 · ✅ XONG

**Hồ sơ của bước:** [FID-008](../../../../docs/features/ALN-FID-008_20261104_MASK_OBB.md) · [EXP-030](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md)

**Sổ cái nhắc tới:** [SC-20261108-38](#sc-20261108-38) (08/11) · [SC-20261108-37](#sc-20261108-37) (08/11) · [SC-20261106-02](#sc-20261106-02) (06/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261105-15](#sc-20261105-15) (05/11) · [SC-20261105-14](#sc-20261105-14) (05/11) · [SC-20261105-09](#sc-20261105-09) (05/11) · [SC-20261105-08](#sc-20261105-08) (05/11) · [SC-20261105-06](#sc-20261105-06) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11) · [SC-20261104-17](#sc-20261104-17) (04/11) · [SC-20261104-02](#sc-20261104-02) (04/11)

**Hình thí nghiệm:** [b1_13_cau_hinh](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/figs/b1_13_cau_hinh.png) · [b2_R05_nhanh](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/figs/b2_R05_nhanh.png)

- **ALN-053 — Stage 0 (VLM → SAM 3 → OBB)** · [Done] · Claude
  - Hồ sơ: [FID-008](../../../../docs/features/ALN-FID-008_20261104_MASK_OBB.md) · [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md)
  - Sổ cái: [SC-20261108-37](#sc-20261108-37) (08/11) · [SC-20261106-02](#sc-20261106-02) (06/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261105-15](#sc-20261105-15) (05/11) · [SC-20261105-09](#sc-20261105-09) (05/11) · [SC-20261105-08](#sc-20261105-08) (05/11) · [SC-20261105-06](#sc-20261105-06) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11)
  - Hình: [F146_dai_dien_mix_day_dac_may_tach_tot](figs/SC-20261108-37_QD189/F146_dai_dien_mix_day_dac_may_tach_tot.png) · [bo_anh_linevue](figs/SC-20261106-02_SES23/bo_anh_linevue.png) · [nghiem_thu_fid008](figs/SC-20261105-17_QD150/nghiem_thu_fid008.png) · [b2_R05_nhanh](figs/SC-20261105-15_QD148/b2_R05_nhanh.png) · [ty_le_box_xoay](figs/SC-20261105-09_QD142/ty_le_box_xoay.png) · [obb_robust_8_ca](figs/SC-20261105-08_FID008/obb_robust_8_ca.png)
  - Bằng chứng xong: DoD: FID-008 DONE
- **ALN-059 — Có chấm mask trên gold không — James có mask và "boxes and masks", FID-000 chỉ chấm box** · [Done] · Andy + Claude
  - Hồ sơ: [FID-000](../../../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · CONS-028
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-17](#sc-20261115-17) (15/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11) · [SC-20261104-20](#sc-20261104-20) (04/11) · [SC-20261104-12](#sc-20261104-12) (04/11)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [phan_bo_mau](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/figs/phan_bo_mau.png) · [kien_truc_v15](figs/SC-20261115-07_QD325_V15/kien_truc_v15.png) · [nghiem_thu_fid008](figs/SC-20261105-17_QD150/nghiem_thu_fid008.png) · [f1_be_rong_vet_vs_o_mask](figs/SC-20261104-21_MASK/f1_be_rong_vet_vs_o_mask.png) · [exp035](figs/SC-20261104-20_PHIEN21/exp035.png)
  - Bằng chứng xong: ALN-CONS-028 v1.1 APPROVED — QĐ 59 (Andy 2026-11-01)
- **ALN-168 — EXP-030 — kiểm nhanh mask SAM 3 trên vết LineVue: 60 box gold E3 + box nháp gộp U2 → mask + OBB → Andy xem lưới (Đ / S / H) → theo lớp GIAO MASK / + C** · [Done] · Claude soạn + chạy · Andy duyệt + xem lưới (~10 phút)
  - Hồ sơ: [EXP-030](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) · CONS-040 · [EXP-029](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) · [RPT-022](../../../../docs/records/reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/README.md) · [FID-008](../../../../docs/features/ALN-FID-008_20261104_MASK_OBB.md) · [EXP-036](../../../../experiments/ALN-EXP-036_20261105_BOX_NHAP_LECH_KIEU_NAO/README.md)
  - Sổ cái: [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261108-38](#sc-20261108-38) (08/11) · [SC-20261108-37](#sc-20261108-37) (08/11) · [SC-20261107-04](#sc-20261107-04) (07/11) · [SC-20261106-02](#sc-20261106-02) (06/11) · [SC-20261105-18](#sc-20261105-18) (05/11)
  - Hình: [b1_13_cau_hinh](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/figs/b1_13_cau_hinh.png) · [b2_R05_nhanh](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/figs/b2_R05_nhanh.png) · [f1_macro_engine](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/figs/f1_macro_engine.png) · [f2_nham_engine_thang](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/figs/f2_nham_engine_thang.png) · [f1_be_rong_vet_vs_o_mask](../../../../docs/records/reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/figs/f1_be_rong_vet_vs_o_mask.png) · [f1_nhom_L_W](../../../../experiments/ALN-EXP-036_20261105_BOX_NHAP_LECH_KIEU_NAO/figs/f1_nhom_L_W.png)
  - Bằng chứng xong: QĐ 148 (2026-11-05) — Andy khép bước 7; EXP-030 v1.0 DONE / EXP-036 v1.0 DONE · SC-20261105-15

#### Bước 8. Good enough? — 2 cổng: chất lượng trên Gold (vẽ ô 28a) + công người trên tập đo công → PASS / FAIL / INCONCLUSIVE / NOT EVALUABLE (QĐ 319 / 322) — E5 · ô James J05 J06 J07 J08 · ▶ một phần

**Hồ sơ của bước:** [FID-000](../../../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · [FID-005](../../../../docs/features/ALN-FID-005_20261030_CHEP_CODE_DOT_3A.md) · EXP-009 (chưa viết) · [EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) · [EXP-028](../../../../experiments/ALN-EXP-028_20261103_TO_NEN_DAI_CAP_LV/README.md) · [EXP-029](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) · [EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) · [EXP-033](../../../../experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/README.md) · [EXP-034](../../../../experiments/ALN-EXP-034_20261104_VET_DAI_Q4/README.md) · [EXP-035](../../../../experiments/ALN-EXP-035_20261105_LUAT_GOP_THEO_KIEU_LOI/README.md) · [EXP-036](../../../../experiments/ALN-EXP-036_20261105_BOX_NHAP_LECH_KIEU_NAO/README.md) · [EXP-044](../../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) · [EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) · [EXP-046](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) · [EXP-047](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md) · [EXP-048](../../../../experiments/ALN-EXP-048_20261108_LOC_RAC/README.md) · [EXP-049](../../../../experiments/ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) · [EXP-050](../../../../experiments/ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/README.md) · [EXP-051](../../../../experiments/ALN-EXP-051_20261109_TRAIN_KHONG_L01/README.md) · [EXP-052](../../../../experiments/ALN-EXP-052_20261109_NHANH_A_PILOT_13VET/README.md) · [EXP-053](../../../../experiments/ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/README.md) · [EXP-054](../../../../experiments/ALN-EXP-054_20261109_PRECISION_THEO_NGUON/README.md) · [EXP-055](../../../../experiments/ALN-EXP-055_20261109_LOC_GPT_DOC_QUYEN/README.md) · [EXP-056](../../../../experiments/ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/README.md) · [EXP-059](../../../../experiments/ALN-EXP-059_20261109_GOP_SUA_AN_TOAN/README.md) · [EXP-060](../../../../experiments/ALN-EXP-060_20261109_VET_CHI_GPT_BAT/README.md) · [EXP-061](../../../../experiments/ALN-EXP-061_20261109_KHOI_PHUC_RF_YEU/README.md) · [EXP-062](../../../../experiments/ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) · [EXP-063](../../../../experiments/ALN-EXP-063_20261109_TRAIN_LAI_NHAN_QD138/README.md) · [EXP-064](../../../../experiments/ALN-EXP-064_20261109_QUY_UOC_CO_BOX/README.md) · [EXP-065](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) · [EXP-066](../../../../experiments/ALN-EXP-066_20261110_DIEM_PIXEL_CHAM_LAI_RF/README.md) · [EXP-067](../../../../experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) · [EXP-068](../../../../experiments/ALN-EXP-068_20261110_DO_PIXEL_V4_MANG_TO/README.md) · [EXP-069](../../../../experiments/ALN-EXP-069_20261110_LOP_BE_MAT/README.md) · [EXP-070](../../../../experiments/ALN-EXP-070_20261110_LOP_HINH_DANG/README.md) · [EXP-071](../../../../experiments/ALN-EXP-071_20261110_CAP_SPACED_BENT/README.md) · [EXP-072](../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/README.md) · [EXP-073](../../../../experiments/ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/README.md) · [EXP-074](../../../../experiments/ALN-EXP-074_20261110_BONG_RAM_V2/README.md) · [EXP-075](../../../../experiments/ALN-EXP-075_20261110_WELDED_DEPOSIT_KHOI_THO/README.md) · [EXP-076](../../../../experiments/ALN-EXP-076_20261110_CO_TIEU_CHUAN_VAO_PIPELINE/README.md) · [EXP-077](../../../../experiments/ALN-EXP-077_20261110_BE_MAT_CHUAN_HYDRO/README.md) · [EXP-078](../../../../experiments/ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/README.md) · [EXP-079](../../../../experiments/ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/README.md) · [EXP-080](../../../../experiments/ALN-EXP-080_20261111_NGHIEM_THU_B0_E3/README.md) · [EXP-081](../../../../experiments/ALN-EXP-081_20261111_AP_BANG_TIEU_CHUAN_VAO_B0/README.md) · [EXP-082](../../../../experiments/ALN-EXP-082_20261112_LUAT_GOP_GPT_RF/README.md) · [EXP-083](../../../../experiments/ALN-EXP-083_20261112_GACH_CO_BOX_GPT/README.md) · [EXP-084](../../../../experiments/ALN-EXP-084_20261112_DO_PIXEL_BE_MAT_PILOT/README.md) · [EXP-085](../../../../experiments/ALN-EXP-085_20261112_CLAUDE_NHIN_ANH_LO_NHO/README.md) · [EXP-086](../../../../experiments/ALN-EXP-086_20261112_CLAUDE_NHIN_ANH_AP_DAC_TINH/README.md) · [EXP-087](../../../../experiments/ALN-EXP-087_20261112_LUAT_CHINH_ANH_MOI/README.md) · [EXP-088](../../../../experiments/ALN-EXP-088_20261112_CLAUDE_DUYET_BOX_GPT/README.md) · [EXP-089](../../../../experiments/ALN-EXP-089_20261112_CLAUDE_DUYET_BOX_RF/README.md) · [EXP-090](../../../../experiments/ALN-EXP-090_20261112_GPT_RF_CLAUDE_CUNG_LUC/README.md) · [EXP-091](../../../../experiments/ALN-EXP-091_20261112_GPT_RF_CLAUDE_HYDRO/README.md) · [EXP-092](../../../../experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/README.md) · [EXP-093](../../../../experiments/ALN-EXP-093_20261112_CUNG_BO_LUAT_GPT_RF/README.md) · [EXP-094](../../../../experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV/README.md) · [EXP-095](../../../../experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) · [EXP-096](../../../../experiments/ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/README.md) · [EXP-097](../../../../experiments/ALN-EXP-097_20261112_CHU_KY_7_LOP_THEO_CAP/README.md) · [EXP-098](../../../../experiments/ALN-EXP-098_20261112_LUAT_SCRATCH_THUOC_BOX/README.md) · [EXP-099](../../../../experiments/ALN-EXP-099_20261112_SAM3_MASK_TU_BOX/README.md) · [EXP-100](../../../../experiments/ALN-EXP-100_20261113_MASK2FORMER_THU_MASK_30/README.md) · [EXP-101](../../../../experiments/ALN-EXP-101_20261113_GABOR_LOC_XUOC_THEO_HUONG/README.md) · [EXP-102](../../../../experiments/ALN-EXP-102_20261113_TRUY_VET_MAT_VET_B3/README.md) · [EXP-104](../../../../experiments/ALN-EXP-104_20261113_SUA_TOP7_GATE_HANG1/README.md) · [EXP-108](../../../../experiments/ALN-EXP-108_20261113_LOP_XEP_HANG_BOX_RF/README.md) · [EXP-106](../../../../experiments/ALN-EXP-106_20261113_RF_DAC_TRUNG_BANG_DINO_XEP_HANG/README.md) · [EXP-109](../../../../experiments/ALN-EXP-109_20261113_SUA_LUAT_GOP_VET_DAI/README.md) · [EXP-113](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · [EXP-114](../../../../experiments/ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/README.md) · [EXP-115](../../../../experiments/ALN-EXP-115_20261114_VUNG_LI_TI_THANG_NGUOI/README.md) · [EXP-116](../../../../experiments/ALN-EXP-116_20261114_NHO_LEN_HAY_LOM_XUONG/README.md) · [EXP-117](../../../../experiments/ALN-EXP-117_20261114_DO_SAU_HOM/README.md) · [EXP-118](../../../../experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md) · [EXP-119](../../../../experiments/ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/README.md) · [EXP-120](../../../../experiments/ALN-EXP-120_20261114_XEP_HANG_A_TREN_B/README.md) · [EXP-135](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/README.md) · [EXP-139](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/README.md) · [EXP-140](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) · [EXP-141](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · [EXP-142](../../../../experiments/ALN-EXP-142_20261118_LUAT_BA_VUNG_LA_LOI/README.md) · [EXP-143](../../../../experiments/ALN-EXP-143_20261118_KIEM_CHUNG_TOAN_CHUOI_STAGE0/README.md)

**Sổ cái nhắc tới:** [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-30](#sc-20261115-30) (15/11) · [SC-20261115-28](#sc-20261115-28) (15/11) · [SC-20261115-27](#sc-20261115-27) (15/11) · [SC-20261115-23](#sc-20261115-23) (15/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-21](#sc-20261115-21) (15/11) · [SC-20261115-17](#sc-20261115-17) (15/11) · [SC-20261115-15](#sc-20261115-15) (15/11) · [SC-20261115-14](#sc-20261115-14) (15/11) · [SC-20261115-13](#sc-20261115-13) (15/11) · [SC-20261115-12](#sc-20261115-12) (15/11)

**Hình thí nghiệm:** [exp027_ket_qua](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/figs/exp027_ket_qua.png) · [f1_macro_engine](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/figs/f1_macro_engine.png) · [f2_nham_engine_thang](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/figs/f2_nham_engine_thang.png) · [f3_cap_crushed_long_scratch](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/figs/f3_cap_crushed_long_scratch.png) · [audit_luoi_1](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/figs/audit_luoi_1.png) · [audit_luoi_2](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/figs/audit_luoi_2.png) · [audit_luoi_3](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/figs/audit_luoi_3.png) · [f1_ket_qua](../../../../experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/figs/f1_ket_qua.png)

- **ALN-040 — Chép code đợt 3a (hình học / chấm điểm / manifest) + run_exp không ghi đè** · [In Progress] · Claude
  - Hồ sơ: [FID-005](../../../../docs/features/ALN-FID-005_20261030_CHEP_CODE_DOT_3A.md)
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261112-25](#sc-20261112-25) (12/11) · [SC-20261104-14](#sc-20261104-14) (04/11) · [SC-20261103-28](#sc-20261103-28) (03/11) · [SC-20261031-01](#sc-20261031-01) (31/10) · [SC-20261030-07](#sc-20261030-07) (30/10)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [lv_cat_san_mau](figs/SC-20261112-25_QD261/lv_cat_san_mau.png) · [phan_a_luong](figs/SC-20261104-14_FID009/phan_a_luong.png) · [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png) · [so_test_theo_phien](figs/SC-20261031-01_LUU_DO_JAMES_BO_LOP/so_test_theo_phien.png) · [test_va_pha_thu](figs/SC-20261030-07_CODE_DO_DOT_3A1/test_va_pha_thu.png)
  - Bằng chứng xong: DoD: FID-005 DONE
- **ALN-052 — Lớp mới (giấu 1 lớp)** · [Blocked] · Claude
  - Hồ sơ: EXP-009
  - Sổ cái: — chưa có mục nào nhắc việc này
  - Hình: — chưa có
  - Bằng chứng xong: DoD: EXP-009 DONE
- **ALN-054 — ACC-04: Andy đọc kết luận cổng + chất lượng nháp theo lớp** · [Blocked] · Andy
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: — chưa có mục nào nhắc việc này
  - Hình: — chưa có
  - Bằng chứng xong: DoD: Andy xác nhận (ghi Tin #)
- **ALN-115 — Chốt nhánh NO của Good enough? — ACC-04 ghi người gán từ đầu, SRS-CS-006 ghi lặp theo QĐ 19** · [Done] · Andy
  - Hồ sơ: CONS-028
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11) · [SC-20261101-04](#sc-20261101-04) (01/11) · [SC-20261101-01](#sc-20261101-01) (01/11)
  - Hình: [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [duoc_khong_duoc](figs/SC-20261101-07_CHONG_HARKING/duoc_khong_duoc.png) · [so_muc_theo_ngay](figs/SC-20261101-04_SAI_SOT_CA017_CA018/so_muc_theo_ngay.png) · [thu_tu_f28](figs/SC-20261101-01_CONS028_FINAL/thu_tu_f28.png)
  - Bằng chứng xong: ALN-CONS-028 v1.1 APPROVED — QĐ 59 (Andy 2026-11-01)
- **ALN-116 — Cổng Good enough? chưa thể ra YES chính thức — ngưỡng TẠM chốt sau EXP-006 (đứng sau Stage 0), domain_status chưa có luật đủ dữ liệu** · [Done] · Andy + Claude
  - Hồ sơ: EXP-006 · [FID-000](../../../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · CONS-028
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-17](#sc-20261115-17) (15/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11) · [SC-20261104-20](#sc-20261104-20) (04/11) · [SC-20261104-12](#sc-20261104-12) (04/11)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [phan_bo_mau](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/figs/phan_bo_mau.png) · [kien_truc_v15](figs/SC-20261115-07_QD325_V15/kien_truc_v15.png) · [nghiem_thu_fid008](figs/SC-20261105-17_QD150/nghiem_thu_fid008.png) · [f1_be_rong_vet_vs_o_mask](figs/SC-20261104-21_MASK/f1_be_rong_vet_vs_o_mask.png) · [exp035](figs/SC-20261104-20_PHIEN21/exp035.png)
  - Bằng chứng xong: ALN-CONS-028 v1.1 APPROVED — QĐ 59 (Andy 2026-11-01)
- **ALN-167 — EXP-029 — gọi tên lớp (khâu B) trên gold E3: RF-DETR 4 lớp (model EXP-027) · GPT M1 (prompt T11) · DINOv2-kNN (82 vết pilot trừ P17 / P19) → độ đúng t** · [Done] · Claude soạn + chạy · Andy duyệt (QĐ 109)
  - Hồ sơ: [EXP-029](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) · [EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) · [EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-29](#sc-20261115-29) (15/11) · [SC-20261111-07](#sc-20261111-07) (11/11) · [SC-20261106-09](#sc-20261106-09) (06/11) · [SC-20261106-08](#sc-20261106-08) (06/11) · [SC-20261106-06](#sc-20261106-06) (06/11) · [SC-20261105-18](#sc-20261105-18) (05/11) · [SC-20261105-07](#sc-20261105-07) (05/11)
  - Hình: [f1_macro_engine](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/figs/f1_macro_engine.png) · [f2_nham_engine_thang](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/figs/f2_nham_engine_thang.png) · [exp027_ket_qua](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/figs/exp027_ket_qua.png) · [m2_ly_do_uncertain](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/m2_ly_do_uncertain.png) · [ma_tran_nham_m1](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/ma_tran_nham_m1.png) · [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png)
  - Bằng chứng xong: DoD: README DRAFT → Andy APPROVE + §7 → chạy → báo cáo + sổ cái
- **ALN-169 — EXP-032 — tăng precision không mất recall: (1) audit toàn bộ box sai U2 trên pilot → ngưỡng đặt sau audit · (2) lọc vùng cáp · IoMin 0,3 / 0,4 (Andy: ** · [Done] · Claude soạn README + chạy · Andy duyệt (QĐ 109)
  - Hồ sơ: [EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) · [CONS-044](../../../../docs/records/consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) · [RPT-015](../../../../docs/records/reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md)
  - Sổ cái: [SC-20261104-11](#sc-20261104-11) (04/11) · [SC-20261104-10](#sc-20261104-10) (04/11) · [SC-20261104-09](#sc-20261104-09) (04/11) · [SC-20261104-08](#sc-20261104-08) (04/11) · [SC-20261104-07](#sc-20261104-07) (04/11) · [SC-20261104-06](#sc-20261104-06) (04/11) · [SC-20261104-05](#sc-20261104-05) (04/11) · [SC-20261104-04](#sc-20261104-04) (04/11)
  - Hình: [audit_luoi_1](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/figs/audit_luoi_1.png) · [audit_luoi_2](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/figs/audit_luoi_2.png) · [r_theo_so_nhap](../../../../docs/records/reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/figs/r_theo_so_nhap.png) · [f00_before_today](figs/SC-20261104-11_PHIEN20/f00_before_today.png) · [q4_vi_du](figs/SC-20261104-10_EXP032_DONE/q4_vi_du.png) · [kho_theo_nguon](figs/SC-20261104-04_EXP032_V03/kho_theo_nguon.png)
  - Bằng chứng xong: DoD: README DRAFT → Andy APPROVE → chạy → báo cáo + sổ cái
- **ALN-170 — EXP-031 — benchmark vận hành tại Kinectrics: A vẽ tay vs B sửa nháp (U2 / Hydro 1 / U5), ngẫu nhiên + đảo thứ tự, ảnh gold cài ẩn; phút / ảnh · thao t** · [To Do] · Claude viết giao thức · Kinectrics chạy · Andy duyệt
  - Hồ sơ: EXP-031 · [FID-009](../../../../docs/features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md)
  - Sổ cái: [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261105-15](#sc-20261105-15) (05/11) · [SC-20261104-20](#sc-20261104-20) (04/11) · [SC-20261105-03](#sc-20261105-03) (05/11) · [SC-20261104-17](#sc-20261104-17) (04/11) · [SC-20261104-16](#sc-20261104-16) (04/11) · [SC-20261104-15](#sc-20261104-15) (04/11) · [SC-20261104-14](#sc-20261104-14) (04/11)
  - Hình: [luu_do_en_stage1](figs/SC-20261105-16_QD149/luu_do_en_stage1.png) · [b2_R05_nhanh](figs/SC-20261105-15_QD148/b2_R05_nhanh.png) · [exp035](figs/SC-20261104-20_PHIEN21/exp035.png) · [l01](figs/SC-20261104-20_PHIEN21/l01.png) · [l01_ket_qua](figs/SC-20261105-03_QD136/l01_ket_qua.png) · [f1_ket_qua](figs/SC-20261104-17_EXP034/f1_ket_qua.png)
  - Bằng chứng xong: DoD: README giao thức APPROVED → FID-009 code xong → Kinectrics chạy → báo cáo

#### Bước 9. Stage 1: lô → RF + pixel candidate · GPT gọi tên · bộ gọi lớp DINOv2 → Decision Policy → người xác nhận → đủ nhãn? — E6 · ô James J09 J10 J11 J12 J13 · ▶ một phần

**Hồ sơ của bước:** [FID-009](../../../../docs/features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md) · FID-010 (chưa viết) · EXP-005 (chưa viết) · EXP-006 (chưa viết) · [EXP-038](../../../../experiments/ALN-EXP-038_20261105_DIEN_LOP_DAU_CUOI_NHAN_MOI/README.md) · [EXP-134](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/README.md) · [EXP-136](../../../../experiments/ALN-EXP-136_20261115_GPT_GOI_TEN_8_LOP_HY_LV/README.md) · [EXP-137](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/README.md) · [EXP-138](../../../../experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/README.md)

**Sổ cái nhắc tới:** [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-32](#sc-20261115-32) (15/11) · [SC-20261115-31](#sc-20261115-31) (15/11) · [SC-20261115-30](#sc-20261115-30) (15/11) · [SC-20261115-29](#sc-20261115-29) (15/11) · [SC-20261115-28](#sc-20261115-28) (15/11) · [SC-20261115-26](#sc-20261115-26) (15/11) · [SC-20261115-25](#sc-20261115-25) (15/11) · [SC-20261115-24](#sc-20261115-24) (15/11) · [SC-20261115-23](#sc-20261115-23) (15/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-21](#sc-20261115-21) (15/11)

**Hình thí nghiệm:** [v11_recall_theo_lop](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/figs/v11_recall_theo_lop.png) · [H1_recall_theo_lop](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/figs/H1_recall_theo_lop.png) · [H2_macro_f1_ktc](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/figs/H2_macro_f1_ktc.png) · [H3_ma_tran_nham](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/figs/H3_ma_tran_nham.png) · [H1_may_vs_gpt](../../../../experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/figs/H1_may_vs_gpt.png) · [H2_box_vs_khoi](../../../../experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/figs/H2_box_vs_khoi.png)

- **ALN-029 — CVAT riêng AutoLine** · [Done] · Andy
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: [SC-20261106-11](#sc-20261106-11) (06/11) · [SC-20261104-19](#sc-20261104-19) (04/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261101-13](#sc-20261101-13) (01/11) · [SC-20261101-12](#sc-20261101-12) (01/11)
  - Hình: [ban_do_tsne](figs/SC-20261106-11_EXP040/ban_do_tsne.png) · [ngay_utc](figs/SC-20261104-19_CA032/ngay_utc.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png) · [phan_bo_hydro_linevue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png) · [m4_s1](figs/SC-20261101-13_EXP016_KET_QUA/m4_s1.png) · [m3_cap](figs/SC-20261101-13_EXP016_KET_QUA/m3_cap.png)
  - Bằng chứng xong: PA-010 đóng 29/10 — Claude kiểm đăng nhập V0
- **ALN-060 — Stage 1 (lô + CVAT riêng)** · [To Do] · Claude
  - Hồ sơ: [FID-009](../../../../docs/features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md) · CONS-028
  - Sổ cái: [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261105-15](#sc-20261105-15) (05/11) · [SC-20261104-20](#sc-20261104-20) (04/11) · [SC-20261105-03](#sc-20261105-03) (05/11) · [SC-20261104-17](#sc-20261104-17) (04/11) · [SC-20261104-16](#sc-20261104-16) (04/11) · [SC-20261104-15](#sc-20261104-15) (04/11) · [SC-20261104-14](#sc-20261104-14) (04/11)
  - Hình: [luu_do_en_stage1](figs/SC-20261105-16_QD149/luu_do_en_stage1.png) · [b2_R05_nhanh](figs/SC-20261105-15_QD148/b2_R05_nhanh.png) · [exp035](figs/SC-20261104-20_PHIEN21/exp035.png) · [l01](figs/SC-20261104-20_PHIEN21/l01.png) · [l01_ket_qua](figs/SC-20261105-03_QD136/l01_ket_qua.png) · [f1_ket_qua](figs/SC-20261104-17_EXP034/f1_ket_qua.png)
  - Bằng chứng xong: DoD: FID-009 DONE
- **ALN-061 — Cả ảnh vs ô dải cáp** · [To Do] · Claude
  - Hồ sơ: EXP-005 · CONS-028
  - Sổ cái: [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11) · [SC-20261101-04](#sc-20261101-04) (01/11) · [SC-20261101-01](#sc-20261101-01) (01/11)
  - Hình: [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [duoc_khong_duoc](figs/SC-20261101-07_CHONG_HARKING/duoc_khong_duoc.png) · [so_muc_theo_ngay](figs/SC-20261101-04_SAI_SOT_CA017_CA018/so_muc_theo_ngay.png) · [thu_tu_f28](figs/SC-20261101-01_CONS028_FINAL/thu_tu_f28.png)
  - Bằng chứng xong: DoD: EXP-005 DONE
- **ALN-062 — Lô 1 chạy thật, nhãn đã sửa lưu** · [Blocked] · Claude + Andy
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: — chưa có mục nào nhắc việc này
  - Hình: — chưa có
  - Bằng chứng xong: DoD: stage1_lo_001.json
- **ALN-070 — Phân xử + mốc giờ** · [Blocked] · Claude
  - Hồ sơ: FID-010 · CONS-028
  - Sổ cái: [SC-20261104-04](#sc-20261104-04) (04/11) · [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11) · [SC-20261101-04](#sc-20261101-04) (01/11) · [SC-20261101-01](#sc-20261101-01) (01/11)
  - Hình: [kho_theo_nguon](figs/SC-20261104-04_EXP032_V03/kho_theo_nguon.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png) · [phan_bo_hydro_linevue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png) · [duoc_khong_duoc](figs/SC-20261101-07_CHONG_HARKING/duoc_khong_duoc.png)
  - Bằng chứng xong: DoD: FID-010 DONE
- **ALN-135 — Chuẩn bị E2 / E3: chọn + khoá 2 tập ảnh LineVue tách nhau (E2 ~10 ảnh · E3 ~20 ảnh ≥ 8 video; cân bằng video / cụm / độ khó; seed; sha) + script bấm g** · [Done] · Claude; Andy duyệt danh sách
  - Hồ sơ: CONS-028
  - Sổ cái: [SC-20261115-19](#sc-20261115-19) (15/11) · [SC-20261103-13](#sc-20261103-13) (03/11) · [SC-20261103-12](#sc-20261103-12) (03/11) · [SC-20261103-11](#sc-20261103-11) (03/11) · [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-21](#sc-20261102-21) (02/11) · [SC-20261102-20](#sc-20261102-20) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11)
  - Hình: [luu_do_buoc6_khep](figs/SC-20261103-13_QD100_KHEP_BUOC/luu_do_buoc6_khep.png) · [h20_spaced_4_khung](figs/SC-20261103-09_RA_SOAT_GPT_QWEN/h20_spaced_4_khung.jpg) · [lv_3_prompt](figs/SC-20261103-10_QD98_PROMPT_MO/lv_3_prompt.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [nguon_nhap_linevue](figs/SC-20261102-19_KE_HOACH_E1_E3/nguon_nhap_linevue.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png)
  - Bằng chứng xong: DoD: 2 danh sách khoá sha (không ảnh chung, không cùng cụm ≤ 30 khung) + script bấm giờ có test + Andy duyệt
- **ALN-144 — Chốt thước E2 / E3 TRƯỚC khi đo lô mới: IoU 0,5 chính + ghép tâm (center_hit_v0) thành thước phụ chính thức "nháp đặt đúng chỗ" — giải quyết: IoU 0,5 ** · [Backlog] · Claude soạn QĐ · Andy duyệt
  - Hồ sơ: [RPT-013](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md) · [EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) · CONS-040 · RPT-012
  - Sổ cái: [SC-20261115-29](#sc-20261115-29) (15/11) · [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261112-10](#sc-20261112-10) (12/11) · [SC-20261107-04](#sc-20261107-04) (07/11) · [SC-20261106-09](#sc-20261106-09) (06/11) · [SC-20261105-16](#sc-20261105-16) (05/11)
  - Hình: [ca024_box_mat_goc_xoay](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/ca024_box_mat_goc_xoay.png) · [dai_cap_25_anh_b3](../../../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/figs/dai_cap_25_anh_b3.png) · [hy_chan_doan](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/hy_chan_doan.png) · [lv_25_anh_x1](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/lv_25_anh_x1.png) · [qd_trong_tai_lieu_cuoi_phien50](figs/SC-20261115-09_PHIEN50/qd_trong_tai_lieu_cuoi_phien50.png) · [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png)
  - Bằng chứng xong: DoD: QĐ mới + CONS-040 X2 / configs/bo_chot.yaml cập nhật cùng lượt (RPT-012 luật 8) trước khi mở E2
- **ALN-156 — ALN-RPT-016 — Stage 0 chạy lại từ đầu: đối chiếu slide 1 · đánh giá dữ liệu / model / thuật toán tốt nhất · phương án A / B / C (đề xuất B: gold LineV** · [Done] · Claude viết · Andy chọn phương án
  - Hồ sơ: [RPT-016](../../../../docs/records/reports/ALN-RPT-016_20261103_STAGE0_CHAY_LAI_PHUONG_AN/README.md) · [EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md)
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261111-07](#sc-20261111-07) (11/11) · [SC-20261106-06](#sc-20261106-06) (06/11) · [SC-20261104-12](#sc-20261104-12) (04/11) · [SC-20261104-10](#sc-20261104-10) (04/11) · [SC-20261104-05](#sc-20261104-05) (04/11) · [SC-20261104-03](#sc-20261104-03) (04/11) · [SC-20261104-02](#sc-20261104-02) (04/11)
  - Hình: [exp027_ket_qua](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/figs/exp027_ket_qua.png) · [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [t2l1_qua_cac_bo](figs/SC-20261111-07_QD238/t2l1_qua_cac_bo.png) · [N09-04](figs/SC-20261106-06_QD156/N09-04.jpg) · [f1_ket_qua](figs/SC-20261104-12_EXP033/f1_ket_qua.png) · [f2_loai_box](figs/SC-20261104-12_EXP033/f2_loai_box.png)
  - Bằng chứng xong: DoD: RPT-016 v1.0 + Word · Andy chọn A / B / C → QĐ + cập nhật bộ FINAL cùng lượt
- **ALN-133 — Pipeline v0 tối thiểu cho E3: nháp (box E1 + lớp gợi ý M1) → đẩy CVAT (source=draft) → người sửa / xoá / thêm / đổi lớp → lấy kết quả → đếm thao tác (** · [In Progress] · Claude code (phần A, QĐ 131) · Andy lô thử ~10 ảnh
  - Hồ sơ: CONS-028 · [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) · [EXP-052](../../../../experiments/ALN-EXP-052_20261109_NHANH_A_PILOT_13VET/README.md) · [EXP-035](../../../../experiments/ALN-EXP-035_20261105_LUAT_GOP_THEO_KIEU_LOI/README.md)
  - Sổ cái: [SC-20261109-06](#sc-20261109-06) (09/11) · [SC-20261109-05](#sc-20261109-05) (09/11) · [SC-20261104-20](#sc-20261104-20) (04/11) · [SC-20261104-19](#sc-20261104-19) (04/11) · [SC-20261105-01](#sc-20261105-01) (05/11) · [SC-20261104-17](#sc-20261104-17) (04/11) · [SC-20261104-16](#sc-20261104-16) (04/11) · [SC-20261104-15](#sc-20261104-15) (04/11)
  - Hình: [f1_ket_qua](../../../../experiments/ALN-EXP-035_20261105_LUAT_GOP_THEO_KIEU_LOI/figs/f1_ket_qua.png) · [exp051_so_sanh](figs/SC-20261109-06_EXP051/exp051_so_sanh.png) · [exp050_so_sanh](figs/SC-20261109-05_QD203/exp050_so_sanh.png) · [exp035](figs/SC-20261104-20_PHIEN21/exp035.png) · [l01](figs/SC-20261104-20_PHIEN21/l01.png) · [ngay_utc](figs/SC-20261104-19_CA032/ngay_utc.png)
  - Bằng chứng xong: DoD: 1 lô giả chạy thông (đẩy → sửa → lấy → bảng 6 loại thao tác + giờ) + test
- **ALN-071 — Lô sửa nháp bước 2b (ảnh MỚI ~20, không phải gold E3; tên cũ E3 trước QĐ 112) — EXP-006 vs benchmark vẽ tay E2: R = (T_assisted − T_manual) / T_manual** · [Blocked] · Claude + Andy
  - Hồ sơ: EXP-006 · CONS-028
  - Sổ cái: [SC-20261104-04](#sc-20261104-04) (04/11) · [SC-20261102-24](#sc-20261102-24) (02/11) · [SC-20261102-20](#sc-20261102-20) (02/11) · [SC-20261102-19](#sc-20261102-19) (02/11) · [SC-20261102-13](#sc-20261102-13) (02/11) · [SC-20261102-11](#sc-20261102-11) (02/11) · [SC-20261102-04](#sc-20261102-04) (02/11) · [SC-20261101-07](#sc-20261101-07) (01/11)
  - Hình: [kho_theo_nguon](figs/SC-20261104-04_EXP032_V03/kho_theo_nguon.png) · [luu_do_chot](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png) · [nguon_nhap_linevue](figs/SC-20261102-19_KE_HOACH_E1_E3/nguon_nhap_linevue.png) · [nguon_de_xuat](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png) · [ma_tran_nham_hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png) · [phan_bo_hydro_linevue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png)
  - Bằng chứng xong: DoD: EXP-006 DONE
- **ALN-024 — Chốt ngưỡng nghiệm thu (0,50 / 0,50 / 0,30 + δ đang TẠM)** · [Backlog] · Andy + Claude
  - Hồ sơ: [FID-000](../../../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · CONS-028
  - Sổ cái: [SC-20261118-18](#sc-20261118-18) (18/11) · [SC-20261115-22](#sc-20261115-22) (15/11) · [SC-20261115-17](#sc-20261115-17) (15/11) · [SC-20261115-08](#sc-20261115-08) (15/11) · [SC-20261105-17](#sc-20261105-17) (05/11) · [SC-20261104-21](#sc-20261104-21) (04/11) · [SC-20261104-20](#sc-20261104-20) (04/11) · [SC-20261104-12](#sc-20261104-12) (04/11)
  - Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png) · [phan_bo_mau](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/figs/phan_bo_mau.png) · [kien_truc_v15](figs/SC-20261115-07_QD325_V15/kien_truc_v15.png) · [nghiem_thu_fid008](figs/SC-20261105-17_QD150/nghiem_thu_fid008.png) · [f1_be_rong_vet_vs_o_mask](figs/SC-20261104-21_MASK/f1_be_rong_vet_vs_o_mask.png) · [exp035](figs/SC-20261104-20_PHIEN21/exp035.png)
  - Bằng chứng xong: DoD: FID-000 phiên bản mới, ngưỡng chốt

#### Bước 10. Stage 2 (duyệt riêng): kiểm nhãn bằng đặc tả → train RF 1 lớp + bộ gọi lớp → draft → người → retrain, chọn trên Validation Stage 2, Gold chỉ đánh giá cuối — E7 · ô James J14 J15 J16 J17 J18 · ▶ một phần

**Hồ sơ của bước:** FID-004 (chưa viết) · FID-011 (chưa viết) · EXP-002 (chưa viết) · EXP-007 (chưa viết) · [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) · [EXP-022](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md) · [EXP-023](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/README.md) · [EXP-024](../../../../experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/README.md) · [EXP-025](../../../../experiments/ALN-EXP-025_20261103_LC_O_PHONG_X2/README.md) · [EXP-026](../../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/README.md)

**Sổ cái nhắc tới:** [SC-20261112-15](#sc-20261112-15) (12/11) · [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261103-46](#sc-20261103-46) (03/11) · [SC-20261103-45](#sc-20261103-45) (03/11) · [SC-20261103-44](#sc-20261103-44) (03/11) · [SC-20261103-43](#sc-20261103-43) (03/11) · [SC-20261103-42](#sc-20261103-42) (03/11) · [SC-20261103-41](#sc-20261103-41) (03/11) · [SC-20261103-37](#sc-20261103-37) (03/11) · [SC-20261103-36](#sc-20261103-36) (03/11) · [SC-20261103-35](#sc-20261103-35) (03/11) · [SC-20261103-34](#sc-20261103-34) (03/11)

**Hình thí nghiệm:** [a_so_gpt](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png) · [fp_phan_tich](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/fp_phan_tich.png) · [lb_luoi](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/lb_luoi.png) · [ha_so_sanh](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/figs/ha_so_sanh.png) · [la_chong_lan](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/figs/la_chong_lan.png) · [la_pr](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/figs/la_pr.png) · [u5](../../../../experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/figs/u5.png) · [lc_so_sanh](../../../../experiments/ALN-EXP-025_20261103_LC_O_PHONG_X2/figs/lc_so_sanh.png)

- **ALN-141 — Cập nhật FID-011 (Stage 2) theo CONS-040 v1.0: A6 benchmark chuyển giao mỗi ảnh một nguồn · A7 không gộp Hydro mặc định, COCO vs Hydro init · A8 cấu h** · [To Do] · Claude → Andy duyệt
  - Hồ sơ: FID-011 · CONS-040 · [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) · [EXP-056](../../../../experiments/ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/README.md) · [RPT-036](../../../../docs/records/reports/ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/README.md) · [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md)
  - Sổ cái: [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261109-12](#sc-20261109-12) (09/11) · [SC-20261109-11](#sc-20261109-11) (09/11) · [SC-20261109-10](#sc-20261109-10) (09/11) · [SC-20261109-09](#sc-20261109-09) (09/11) · [SC-20261107-04](#sc-20261107-04) (07/11)
  - Hình: [exp056_u2](../../../../experiments/ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/figs/exp056_u2.png) · [F118_nguong_sang_cham_den_be_mat_tho](../../../../docs/records/reports/ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/figs/F118_nguong_sang_cham_den_be_mat_tho.png) · [F120_scratch_vs_cham_den_bui](../../../../docs/records/reports/ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/figs/F120_scratch_vs_cham_den_bui.png) · [a_so_gpt](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png) · [fp_phan_tich](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/fp_phan_tich.png) · [qd_trong_tai_lieu_cuoi_phien50](figs/SC-20261115-09_PHIEN50/qd_trong_tai_lieu_cuoi_phien50.png)
  - Bằng chứng xong: DoD: FID-011 bản mới APPROVED trước khi mở Gate 4
- **ALN-080 — Kho gộp có phiên bản** · [Blocked] · Claude
  - Hồ sơ: FID-004
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261103-27](#sc-20261103-27) (03/11) · [SC-20261103-26](#sc-20261103-26) (03/11)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [la_chong_lan](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png) · [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)
  - Bằng chứng xong: DoD: FID-004 DONE
- **ALN-081 — Cỡ ảnh 48 vs 75 px** · [Blocked] · Claude
  - Hồ sơ: EXP-002
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261103-27](#sc-20261103-27) (03/11) · [SC-20261103-26](#sc-20261103-26) (03/11)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [la_chong_lan](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png) · [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)
  - Bằng chứng xong: DoD: EXP-002 DONE
- **ALN-083 — Giữ / bỏ trên phần chấm k-fold** · [Blocked] · Claude
  - Hồ sơ: EXP-007
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261103-27](#sc-20261103-27) (03/11) · [SC-20261103-26](#sc-20261103-26) (03/11)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [la_chong_lan](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png) · [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)
  - Bằng chứng xong: DoD: EXP-007 DONE
- **ALN-084 — Test chặn gold vào train (split_audit)** · [Blocked] · Claude
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: — chưa có mục nào nhắc việc này
  - Hình: — chưa có
  - Bằng chứng xong: DoD: tests/test_split_audit.py
- **ALN-147 — Thử nghiệm A: công thức LVL-EXP-056 R1-tile (RF-DETR Small, ô dải cáp độ phân giải gốc, COCO, checkpoint cuối) trên nhãn LineVue chuẩn Hydro — pilot T** · [Done] · Claude
  - Hồ sơ: [EXP-056](../../../../experiments/ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/README.md) · [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) · [RPT-014](../../../../docs/records/reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) · [EXP-051](../../../../experiments/ALN-EXP-051_20261109_TRAIN_KHONG_L01/README.md)
  - Sổ cái: [SC-20261109-12](#sc-20261109-12) (09/11) · [SC-20261109-11](#sc-20261109-11) (09/11) · [SC-20261109-10](#sc-20261109-10) (09/11) · [SC-20261109-09](#sc-20261109-09) (09/11) · [SC-20261109-06](#sc-20261109-06) (09/11) · [SC-20261109-04](#sc-20261109-04) (09/11) · [SC-20261103-45](#sc-20261103-45) (03/11) · [SC-20261103-44](#sc-20261103-44) (03/11)
  - Hình: [exp056_u2](../../../../experiments/ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/figs/exp056_u2.png) · [a_so_gpt](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png) · [fp_phan_tich](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/fp_phan_tich.png) · [exp051_so_sanh](../../../../experiments/ALN-EXP-051_20261109_TRAIN_KHONG_L01/figs/exp051_so_sanh.png) · [exp056_u2](figs/SC-20261109-12_QD207/exp056_u2.png) · [exp056_u2](figs/SC-20261109-11_EXP056/exp056_u2.png)
  - Bằng chứng xong: DoD: QĐ (pilot làm train thăm dò) → README EXP APPROVED → chạy → báo cáo + sổ cái (QĐ 100)
- **ALN-152 — QĐ 104 áp dụng RF-DETR ô dải (công thức EXP-021): train lại ở mốc ~50 / ~100 / ~170 ảnh nhãn chuẩn Hydro → đường học trên tập LineVue mới không chung ** · [To Do] · Claude (train / đo) · Andy (nhãn, xác nhận đổi bộ FINAL)
  - Hồ sơ: [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) · [RPT-015](../../../../docs/records/reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md)
  - Sổ cái: [SC-20261103-45](#sc-20261103-45) (03/11) · [SC-20261103-44](#sc-20261103-44) (03/11) · [SC-20261103-42](#sc-20261103-42) (03/11) · [SC-20261103-37](#sc-20261103-37) (03/11) · [SC-20261103-31](#sc-20261103-31) (03/11) · [SC-20261103-26](#sc-20261103-26) (03/11) · [SC-20261103-25](#sc-20261103-25) (03/11) · [SC-20261103-24](#sc-20261103-24) (03/11)
  - Hình: [a_so_gpt](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png) · [fp_phan_tich](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/fp_phan_tich.png) · [r_theo_so_nhap](../../../../docs/records/reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/figs/r_theo_so_nhap.png) · [exp027_nhanh](figs/SC-20261103-45_QD118_EXP027/exp027_nhanh.png) · [pheu_anh](figs/SC-20261103-44_QD117_STAGE0_20_ANH/pheu_anh.png) · [luot_train](figs/SC-20261103-42_QD116_EXP026_DUNG/luot_train.png)
  - Bằng chứng xong: DoD: mỗi mốc: README EXP + báo cáo + sổ cái; mốc ~50 ảnh: Andy xác nhận dùng nháp song song (đổi FINAL)
- **ALN-153 — H-a — RF-DETR ô dải khởi tạo từ checkpoint Hydro (LVL-EXP-010 box_s0, sha 1465e0c2…) thay COCO, công thức EXP-021 giữ nguyên, fold 1–3 pilot → so cùng** · [Done] · Claude · Andy duyệt README
  - Hồ sơ: [EXP-010](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md) · [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) · [EXP-022](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md) · [RPT-015](../../../../docs/records/reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md)
  - Sổ cái: [SC-20261103-45](#sc-20261103-45) (03/11) · [SC-20261103-44](#sc-20261103-44) (03/11) · [SC-20261103-42](#sc-20261103-42) (03/11) · [SC-20261103-37](#sc-20261103-37) (03/11) · [SC-20261103-33](#sc-20261103-33) (03/11) · [SC-20261103-32](#sc-20261103-32) (03/11) · [SC-20261103-31](#sc-20261103-31) (03/11) · [SC-20261103-29](#sc-20261103-29) (03/11)
  - Hình: [lv_cum_va_khoang](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/lv_cum_va_khoang.png) · [s1_lop_moi_nhom](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s1_lop_moi_nhom.png) · [a_so_gpt](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png) · [fp_phan_tich](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/fp_phan_tich.png) · [ha_so_sanh](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/figs/ha_so_sanh.png) · [r_theo_so_nhap](../../../../docs/records/reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/figs/r_theo_so_nhap.png)
  - Bằng chứng xong: DoD: README EXP (QĐ 102: chỉ cần xu hướng) → Andy duyệt → chạy → báo cáo + sổ cái cùng lượt
- **ALN-154 — L-a — gộp nháp GPT v2.3 (E1) + RF-DETR (EXP-021, cách lấy L-b) offline trên 15 ảnh kiểm: R hợp · vết chỉ GPT / chỉ RF-DETR / cả hai · P hợp — căn cứ m** · [Done] · Claude · Andy duyệt README
  - Hồ sơ: [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) · [EXP-023](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/README.md) · [RPT-033](../../../../docs/records/reports/ALN-RPT-033_20261108_KIEM_GO_NOGO_ALN199/README.md)
  - Sổ cái: [SC-20261109-16](#sc-20261109-16) (09/11) · [SC-20261108-47](#sc-20261108-47) (08/11) · [SC-20261108-46](#sc-20261108-46) (08/11) · [SC-20261103-45](#sc-20261103-45) (03/11) · [SC-20261103-44](#sc-20261103-44) (03/11) · [SC-20261103-42](#sc-20261103-42) (03/11) · [SC-20261103-37](#sc-20261103-37) (03/11) · [SC-20261103-31](#sc-20261103-31) (03/11)
  - Hình: [a_so_gpt](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png) · [fp_phan_tich](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/fp_phan_tich.png) · [la_chong_lan](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/figs/la_chong_lan.png) · [la_pr](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/figs/la_pr.png) · [p30_thao_tac_q4](figs/SC-20261109-16_TONG_KET_P30/p30_thao_tac_q4.png) · [nhan_audit_theo_nguon](figs/SC-20261108-47_QD196/nhan_audit_theo_nguon.png)
  - Bằng chứng xong: DoD: README EXP ngắn → Andy duyệt → chạy → báo cáo + sổ cái cùng lượt
- **ALN-155 — L-c — RF-DETR ô dải phóng ô ×2 cho vết nhỏ (bài học LVL-EXP-038), fold 1–3 pilot: vết < 20 px có lên không** · [Done] · Claude · Andy duyệt README
  - Hồ sơ: [EXP-038](../../../../experiments/ALN-EXP-038_20261105_DIEN_LOP_DAU_CUOI_NHAN_MOI/README.md) · [EXP-025](../../../../experiments/ALN-EXP-025_20261103_LC_O_PHONG_X2/README.md)
  - Sổ cái: [SC-20261112-15](#sc-20261112-15) (12/11) · [SC-20261106-02](#sc-20261106-02) (06/11) · [SC-20261105-18](#sc-20261105-18) (05/11) · [SC-20261103-36](#sc-20261103-36) (03/11) · [SC-20261103-35](#sc-20261103-35) (03/11) · [SC-20261103-34](#sc-20261103-34) (03/11) · [SC-20261103-24](#sc-20261103-24) (03/11) · [SC-20261103-12](#sc-20261103-12) (03/11)
  - Hình: [lc_so_sanh](../../../../experiments/ALN-EXP-025_20261103_LC_O_PHONG_X2/figs/lc_so_sanh.png) · [q23_gpt](figs/SC-20261112-15_Q23/q23_gpt.png) · [q04_so_3_nguon](figs/SC-20261112-15_Q23/q04_so_3_nguon.png) · [bo_anh_linevue](figs/SC-20261106-02_SES23/bo_anh_linevue.png) · [lop_truoc_sau_aln176](figs/SC-20261105-18_QD151/lop_truoc_sau_aln176.png) · [lc_so_sanh](figs/SC-20261103-36_EXP025_LC/lc_so_sanh.png)
  - Bằng chứng xong: DoD: README EXP → Andy duyệt → chạy → báo cáo + sổ cái cùng lượt
- **ALN-157 — H-a1 — RF-DETR ô dải khởi tạo từ checkpoint Hydro 1 lớp (CAL production rfdetr-small-hydro, chép + SO_KE_THUA), công thức EXP-021, fold 1–3 → so COCO ** · [Done] · Claude
  - Hồ sơ: [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) · [EXP-022](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md)
  - Sổ cái: [SC-20261103-45](#sc-20261103-45) (03/11) · [SC-20261103-44](#sc-20261103-44) (03/11) · [SC-20261103-42](#sc-20261103-42) (03/11) · [SC-20261103-37](#sc-20261103-37) (03/11) · [SC-20261103-33](#sc-20261103-33) (03/11) · [SC-20261103-32](#sc-20261103-32) (03/11) · [SC-20261103-31](#sc-20261103-31) (03/11) · [SC-20261103-29](#sc-20261103-29) (03/11)
  - Hình: [a_so_gpt](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png) · [fp_phan_tich](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/fp_phan_tich.png) · [ha_so_sanh](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/figs/ha_so_sanh.png) · [exp027_nhanh](figs/SC-20261103-45_QD118_EXP027/exp027_nhanh.png) · [pheu_anh](figs/SC-20261103-44_QD117_STAGE0_20_ANH/pheu_anh.png) · [luot_train](figs/SC-20261103-42_QD116_EXP026_DUNG/luot_train.png)
  - Bằng chứng xong: DoD: nhánh trong EXP-022 → báo cáo + sổ cái cùng lượt
- **ALN-158 — U5 offline — gộp nháp U2 + cổng ảnh RF-DETR áp cho cả box GPT (ảnh RF-DETR coi là sạch → bỏ box GPT); dùng model khởi tạo tốt nhất P1 / P2** · [Done] · Claude
  - Hồ sơ: [EXP-024](../../../../experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/README.md) · [EXP-023](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/README.md)
  - Sổ cái: [SC-20261103-32](#sc-20261103-32) (03/11) · [SC-20261103-29](#sc-20261103-29) (03/11) · [SC-20261103-27](#sc-20261103-27) (03/11) · [SC-20261103-26](#sc-20261103-26) (03/11)
  - Hình: [u5](../../../../experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/figs/u5.png) · [la_chong_lan](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/figs/la_chong_lan.png) · [la_pr](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/figs/la_pr.png) · [u5](figs/SC-20261103-32_QD111_EXP024_U5/u5.png) · [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png) · [la_chong_lan](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png)
  - Bằng chứng xong: DoD: README EXP ngắn → chạy → báo cáo + sổ cái cùng lượt
- **ALN-159 — H-c — RF-DETR ô dải khởi tạo từ RF-DETR LineVue baseline A (models/baseline_a_lvl_exp056/R1-tile, nhãn v1.5) — chỉ khởi tạo, số / nhãn v1.5 không dùng** · [Backlog] · Andy (nới QĐ 92 cho khởi tạo) · Claude chạy
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: [SC-20261103-28](#sc-20261103-28) (03/11)
  - Hình: [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)
  - Bằng chứng xong: DoD: QĐ nới QĐ 92 → nhánh EXP → báo cáo + sổ cái
- **ALN-160 — Tìm ảnh LineVue có lỗi cấu trúc (spaced / broken / bent): AnomalyCLIP chạy lại trên dải cáp 1.544 ảnh chưa xem → top 60 (≤ 4 / video) → Andy đánh dấu ** · [Backlog] · Claude chạy · Andy duyệt + xem 60 ảnh
  - Hồ sơ: EXP-031
  - Sổ cái: [SC-20261104-01](#sc-20261104-01) (04/11)
  - Hình: [exp027_ket_qua](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png)
  - Bằng chứng xong: DoD: kết luận ĐỦ / THIẾU / VẮNG theo lớp + báo cáo + sổ cái
- **ALN-162 — Độ vững khởi tạo Hydro (EXP-026): thêm fold 4–5 + 2 seed cho RF-DETR COCO / Hydro 7 lớp / Hydro 1 lớp trên đủ 25 ảnh / 82 vết → mức tăng có giữ không,** · [Done] · Claude · Andy duyệt README
  - Hồ sơ: [EXP-026](../../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/README.md)
  - Sổ cái: [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261103-46](#sc-20261103-46) (03/11) · [SC-20261103-43](#sc-20261103-43) (03/11) · [SC-20261103-42](#sc-20261103-42) (03/11) · [SC-20261103-41](#sc-20261103-41) (03/11) · [SC-20261103-36](#sc-20261103-36) (03/11) · [SC-20261103-35](#sc-20261103-35) (03/11) · [SC-20261103-34](#sc-20261103-34) (03/11)
  - Hình: [dv_seed](../../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/figs/dv_seed.png) · [exp027_ket_qua](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png) · [dv_seed](figs/SC-20261103-43_EXP026_DONE/dv_seed.png) · [luot_train](figs/SC-20261103-42_QD116_EXP026_DUNG/luot_train.png) · [hoi_to](figs/SC-20261103-41_ALN163_RPT018/hoi_to.png) · [khung_gan_nhat](figs/SC-20261103-41_ALN163_RPT018/khung_gan_nhat.png)
  - Bằng chứng xong: DoD: README EXP-026 APPROVED → chạy → báo cáo + sổ cái

#### Bước 11. Pipeline một người dùng + bàn giao — E8 · ô James J21 · … chưa

**Hồ sơ của bước:** FID-012 (chưa viết) · EXP-008 (chưa viết)

**Sổ cái nhắc tới:** —

**Hình thí nghiệm:** —

- **ALN-140 — Rà licence Hydro CC BY-NC-SA cho dữ liệu + checkpoint dùng trong sản phẩm / bàn giao (CONS-040 X7) + cờ licence_scope cho mọi checkpoint — HUỶ: QĐ 275** · [Done] · Andy / người có thẩm quyền → Claude ghi cờ
  - Hồ sơ: CONS-040 · RPT-012
  - Sổ cái: [SC-20261115-09](#sc-20261115-09) (15/11) · [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261113-16](#sc-20261113-16) (13/11) · [SC-20261107-04](#sc-20261107-04) (07/11) · [SC-20261105-16](#sc-20261105-16) (05/11) · [SC-20261104-02](#sc-20261104-02) (04/11) · [SC-20261104-01](#sc-20261104-01) (04/11) · [SC-20261103-28](#sc-20261103-28) (03/11)
  - Hình: [qd_trong_tai_lieu_cuoi_phien50](figs/SC-20261115-09_PHIEN50/qd_trong_tai_lieu_cuoi_phien50.png) · [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [chi_so_acc_p_r_f1](figs/SC-20261113-16_QD268/chi_so_acc_p_r_f1.png) · [iou_theo_lech](figs/SC-20261107-04_QD161/iou_theo_lech.png) · [luu_do_en_stage1](figs/SC-20261105-16_QD149/luu_do_en_stage1.png) · [exp027_ket_qua](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png)
  - Bằng chứng xong: QĐ 275 — docs/records/source/20261113_andy_aln_qd275_khong_chan.md
- **ALN-090 — Pipeline một lệnh** · [Blocked] · Claude
  - Hồ sơ: FID-012
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261103-27](#sc-20261103-27) (03/11) · [SC-20261103-26](#sc-20261103-26) (03/11)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [la_chong_lan](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png) · [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)
  - Bằng chứng xong: DoD: FID-012 DONE
- **ALN-091 — Holdout chạy một lần** · [Blocked] · Claude
  - Hồ sơ: EXP-008
  - Sổ cái: [SC-20261115-06](#sc-20261115-06) (15/11) · [SC-20261103-27](#sc-20261103-27) (03/11) · [SC-20261103-26](#sc-20261103-26) (03/11)
  - Hình: [qd_trong_tai_lieu_sau](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png) · [la_chong_lan](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png) · [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)
  - Bằng chứng xong: DoD: EXP-008 DONE
- **ALN-092 — GitHub private + .gitattributes** · [Backlog] · Andy confirm
  - Hồ sơ: — (không ghi mã FID / EXP / báo cáo)
  - Sổ cái: [SC-20261103-28](#sc-20261103-28) (03/11)
  - Hình: [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)
  - Bằng chứng xong: DoD: push đầu (Andy confirm)


### Việc ALN của bước đang làm — chi tiết (tự sinh từ `configs/backlog.yaml` + `pipeline_map.yaml`, không sửa tay)
**Bước 9 · Stage 1: lô → RF + pixel candidate · GPT gọi tên · bộ gọi lớp DINOv2 → Decision Policy → người xác nhận → đủ nhãn?** · ô James J09, J10, J11, J12, J13 · cổng: lô sửa đầu chạy thật, nhãn lưu, log thao tác + đổi lớp · EXP-006 theo F25–F26 (benchmark vẽ tay D-B)

**Đang làm:** Phiên 71 (21/11): T55 CHỐT — vai spec QĐ 406 (gọi tên chính · cờ phụ, không lọc) · gọi tên 17 chỉ tiêu trên box GPT + RF 23 / 34 · Deposit 2 băng keo / Deposit 3 sủi bọt / Welded / Bent · QĐ 407–409 (chảy tràn = WELDED · WELDED vào lớp v1 chưa train · định nghĩa BENT) · defect_spec v0.22 · tổng kết ALN-RPT-058 → sang Stage 1 OPERATE (ALN-375 · ALN-393 · ALN-356) — không đổi bước pipeline. Phiên 70 (21/11): T55 — chạy thử technical spec trên ảnh thật + Andy đánh giá 10 ảnh trước / sau → QĐ 402–405 (vai xước · tắt nổi / lõm cáp B / C · A2 → xước · NL deposit lấm chấm), defect_spec v0.17, RPT-053 v1.4 — không đổi bước pipeline. Phiên 69 (20–21/11): T55 — báo cáo từng defect (ALN-384) · chạy thử technical spec: xước pixel không giữ trên tập độc lập (ALN-387) · QĐ 401 k mài mòn theo video · z_canh / z_nham → machine_spec · CVAT 65 — không đổi bước pipeline. Phiên 68 (20/11): T55 / T53 — Andy review CVAT 12 ảnh Y143 + 7 nhóm mẫu good + 4 nhóm anomaly → ngưỡng theo nhóm lỗi vào technical spec (QĐ 396–400, defect_spec v0.12, RPT-053 §5b) · CVAT 63 / 64 OP02 / OP03 kết luận máy điền sẵn chờ Andy (ALN-375) — không đổi bước pipeline. Phiên 66 (19–20/11): quản trị AI — RPT-056 GĐ 2–4 (QĐ 393 / 394: Sổ quy tắc, nhật ký đọc, quan hệ code, hồ sơ đầu vào, kiểm trích dẫn, cổng Stop) · AIMS v2.28 / v2.29 · ISO_lean_template v1.1 (QĐ 395) — không đổi bước pipeline; kế: ALN-372 chạy lại khảo sát xước qua cổng mới. Phiên 65 (19/11): khảo sát chỉ tiêu xước T55 (RPT-055 — chiều dài / Hydro 1/3 sợi / góc trục không tách lỗi; đề xuất chuẩn bề rộng chờ Andy kiểm ALN-368) · QĐ 388 IPO × 5M · RPT-056 kiến trúc quản trị AI (QĐ 390) + GĐ 1 máy chặn K4 (QĐ 392). Phiên 64 (18/11): lô OP04 chấm = kho nhãn đầu tiên (54,7 s / ảnh · tên lớp 90 % · máy tự quyết 64 %) · Good enough lần đầu: GE20 vẽ mù R@0,3 0,46 → QĐ 384 PASS hiệu chỉnh · train thử RF-DETR 2 lần (QĐ 385 / 386, 168 vết / 34 ảnh) — chưa tốt hơn p23 trên Q4 · T51 DONE (QĐ 387) · trang Y143 · OP02 · OP03 dựng lại theo bản sửa

**Còn thiếu:** Andy chấm Y143 · OP02 · OP03 (1 / 3 lô có nhãn) · thêm nhãn anomaly + cáp B / C · video mới anomaly T45 (kho cạn; _14 = ống kim loại) · san_sang_train = false · James hiệu chỉnh ngưỡng · V14 (A/B riêng hay chỉ số lô) chờ Andy

| Mã | Nội dung | Trạng thái | Ai | Truy ở đâu | Ghi chú |
|---|---|---|---|---|---|
| ALN-029 | CVAT riêng AutoLine | Done | Andy | QĐ 13 | — |
| ALN-060 | Stage 1 (lô + CVAT riêng) | To Do | Claude | FID-009 | ALN-CONS-028 v1.1 FINAL (QĐ 59) F27, F31: luật duyệt + log đổi lớp + chọn ảnh chủ động (không lấy `_09`, `_14`) vào FID-009 |
| ALN-061 | Cả ảnh vs ô dải cáp | To Do | Claude | EXP-005 | ALN-CONS-028 v1.1 FINAL (QĐ 59) F21: cả ảnh vs dải cáp = so B0 vs B1 / B2 ở N-2a |
| ALN-062 | Lô 1 chạy thật, nhãn đã sửa lưu | Blocked | Claude + Andy | SRS-S1-001 | — |
| ALN-070 | Phân xử + mốc giờ | Blocked | Claude | FID-010 | ALN-CONS-028 v1.1 FINAL (QĐ 59) F25–F27: cổng tạm trên lô sửa đầu, xác nhận bằng `_09` |
| ALN-135 | Chuẩn bị E2 / E3: chọn + khoá 2 tập ảnh LineVue tách nhau (E2 ~10 ảnh · E3 ~20 ảnh ≥ 8 video; cân bằng video / cụm / độ khó; seed; sha) + script bấm giờ từng ảnh ghi JSON (D7) + test | Done | Claude; Andy duyệt danh sách | Andy_Note/ke_hoach_E1_E3.md v0.2 §1.2, §1.4 · QĐ 91 (D7, D10) · CONS-028 F25 | PHIÊN 14 (QĐ 91, Andy #697). Kho 15 video / 1.782 ảnh; loại 25 ảnh pilot + 50 ảnh Gold LineVue v1 LVL + khung cùng cụm ≤ 30 khung với chúng; không `_09` / `_14` / v1.5. Kiểm bằng code (leak_guard + gold_registry) trước k |
| ALN-144 | Chốt thước E2 / E3 TRƯỚC khi đo lô mới: IoU 0,5 chính + ghép tâm (center_hit_v0) thành thước phụ chính thức "nháp đặt đúng chỗ" — giải quyết: IoU 0,5 phạt nặng vết mảnh xiên (LV v2.3 R tâm 0,54 vs R IoU 0,26) | Backlog | Claude soạn QĐ · Andy duyệt | ALN-RPT-013 v1.2 §4b / §4d · EXP-019 §2.2 · QĐ 94 | QĐ 100 (phiên 17, #808 / #814). Không đổi thước sau khi thấy số (QĐ 94) → chỉ áp cho E2 / E3 lô mới. Quyết định cuối "GPT có đáng làm nháp" = giờ công E3 (F26), không phải thước này |
| ALN-156 | ALN-RPT-016 — Stage 0 chạy lại từ đầu: đối chiếu slide 1 · đánh giá dữ liệu / model / thuật toán tốt nhất · phương án A / B / C (đề xuất B: gold LineVue 20 ảnh E3 + ô 5 chấm nháp đúng slide → NO → Stage 1) | Done | Claude viết · Andy chọn phương án | docs/records/reports/ALN-RPT-016_20261103_STAGE0_CHAY_LAI_PHUONG_AN/README.md | Andy phiên 18 #861. Thay đề xuất QĐ 105 (#853 / #860) nếu chọn B. · **Phiên 19:** README bước 2a = experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md v0.1 DRAFT — chờ Andy duyệt (QĐ 109) + trả lời §7 |
| ALN-133 | Pipeline v0 tối thiểu cho E3: nháp (box E1 + lớp gợi ý M1) → đẩy CVAT (source=draft) → người sửa / xoá / thêm / đổi lớp → lấy kết quả → đếm thao tác (giữ / xoá / sửa hình / đổi lớp / human_added / uncertain) + ghi giờ người, chờ API, USD | In Progress | Claude code (phần A, QĐ 131) · Andy lô thử ~10 ảnh | Andy_Note/ke_hoach_E1_E3.md §1.3 · ALN-NEXT-EXECUTION-001 §6 · CONS-028 F25 | PHIÊN 14 (Andy #695). Dùng lại scripts/cvat_t11.py (tạo task, lấy kết quả) + t11_m1.py (GPT gọi lớp); phải thêm: đẩy annotation nháp, so nháp ↔ bản sửa, công cụ ghi giờ (D7 — hiện cvat_t8 / cvat_t11 không ghi giờ). KHÔNG |
| ALN-071 | Lô sửa nháp bước 2b (ảnh MỚI ~20, không phải gold E3; tên cũ E3 trước QĐ 112) — EXP-006 vs benchmark vẽ tay E2: R = (T_assisted − T_manual) / T_manual, cận trên KTC 95 % < −0,20 (CONS-028 F25–F26) | Blocked | Claude + Andy | EXP-006 | ALN-CONS-028 v1.1 FINAL (QĐ 59): không tuyên bố 'không giảm recall'; `human_added`, `uncertain` ≤ ngưỡng tối đa · PHIÊN 14 (Andy #695): = **E3** của kế hoạch E1–E3 (Andy_Note/ke_hoach_E1_E3.md §1.4); nháp = GPT cấu hình  |
| ALN-024 | Chốt ngưỡng nghiệm thu (0,50 / 0,50 / 0,30 + δ đang TẠM) | Backlog | Andy + Claude | QĐ 23 | ALN-CONS-028 v1.1 FINAL (QĐ 59) F21, F26: ngưỡng tầng 1 suy từ giờ người; 0,50 / 0,30 chỉ theo dõi; ngưỡng đăng ký trong README trước khi chạy |
| ALN-132 | E1 — GPT tìm vùng (khâu A, bỏ lớp) cắt dải cáp ×1 / ×2: 25 ảnh pilot LineVue (nhãn Andy khoá, operational reference) + Hydro 226 khung EXP-017 (tách nhóm đã xem / chưa xem) + ~40 khung sạch — N2 (CONS-028 F05, F28 đợt 1) | Done | Claude; Andy duyệt README | EXP-019 · Andy_Note/ke_hoach_E1_E3.md §1.1 · CONS-028 F05 / F16 / F28 · FID-000 v0.6 §3.4–§3.5 | PHIÊN 14 (Andy #695), ALN-NEXT-EXECUTION-001 §4. Ảnh LineVue: runs/ALN-044/pilot/danh_sach.json (seed 20261031, 15 video, không _09 / _14); nhãn runs/ALN-044/cvat/vong1_khoa_20261102_b2.json (sha 1354d48b…, 82 box + 8 ba |
| ALN-136 | Chuẩn hoá hồ sơ D12 (giữ lịch sử + provenance, không chặn thí nghiệm): EXP-018 → REJECTED cho mục tiêu Hydro → LineVue (giữ dataset_v2 + code dataset) · EXP-003 4B ghi INVALID RUN do crash · sổ tiếp xúc `_09` / `_14` · audit.md / audit_v2.md → SUPERSEDED · harness ghi dòng cho tiến trình crash | To Do | Claude | QĐ 91 (D12) · Andy_Note/audit_v3_consolidated.md §8–§9.2 · ALN-NEXT-EXECUTION-001 §9 | PHIÊN 14. Tách khỏi việc chạy thí nghiệm (GPT điểm 6). Không đổi lịch sử, không xoá kết quả; mỗi đổi trạng thái phải có căn cứ trong hồ sơ · **QĐ 93:** thêm dòng SUPERSEDED theo BO_CHOT/README.md §7 (audit.md · audit_v2. |
| ALN-031 | E2 — vẽ tay 10 ảnh LineVue khoá (8489faa9…) bấm giờ → T_manual (bước 2b, QĐ 112) · mốc giờ S1-007 — chỉ đo giờ, nhãn không vào train | In Progress | Andy | SRS-S1-007 | ALN-CONS-028 v1.1 FINAL (QĐ 59) F25 Tập 1; ngoại lệ thí nghiệm D-B; không phải gold, không chờ thu gọn khung (QĐ 57) · PHIÊN 14 (Andy #695): = **E2** của kế hoạch E1–E3 (ALN-NEXT-EXECUTION-001, Andy_Note/ke_hoach_E1_E3.m |

Bảng đầy đủ mọi việc: [pipeline.html](pipeline.html) · việc phát sinh theo phiên: ALN-RPT-008 §6.0.


<!-- AUTO:END -->

### Hành trình toàn dự án — hình Gantt tổng: các CHẶNG từ đề bài (09/10) tới nay (04/11)
| Chặng | Ngày | Điểm chính |
|---|---|---|
| 0. Đề bài | 09/10 | 3 slide James (cold start lớp mới → Stage 1 / Stage 2 → pipeline Phase 1) |
| 1. Dựng nền | 10–11/10 | repo + bộ ISO tinh gọn (SRS, kiến trúc, AIMS), hook + check_docs; 6 FID APPROVED; zero-shot Qwen 2B trên Hydro F1 0,31 vs GPT 0,74 |
| 2. Thử từng khâu trên Hydro | 12–17/10 | Qwen box / point → SAM 3; Stage 2 RF-DETR train lại F1 0,64–0,66 ≫ zero-shot Qwen 0,07–0,09; đường học 200 ảnh / lớp |
| 3. Chuyển sang LineVue | 17–20/10 | bộ sạch LineVue 2.230 ảnh; Gold LineVue v1 (50 ảnh); pipeline chạy thông suốt thật; **nháp Qwen zero-shot F1 ≈ 0,01 → Phase 1B KHÔNG ĐẠT** |
| 4. Dừng Qwen, tìm nguồn nháp | 21–24/10 | Qwen 13 cấu hình F1 ≤ 0,19 → dừng tối ưu Qwen (QĐ 94); GPT S2 0,44; gold v1 thiếu vết + thiên lệch → GT3 vẽ mù: nháp chỉ tìm 21–28 % vết |
| 5. RF-DETR thành nguồn nháp chính | 25–27/10 | RF-DETR ô dải cáp R@10 0,52 (PROVISIONAL_WINNER); pipeline FID-019 9 / 9 bước code; nháp vẫn chưa tốt (~4 FP / ảnh) |
| 6. Chuẩn Hydro + đóng băng | 28/10 | 7 lớp Hydro + `other` (QĐ 164); nhãn LineVue v1.5 tự vẽ "sai chuẩn" → **đóng băng LVL**, chuyển sang AutoLine (QĐ 170) |
| 7. AutoLine bước 0–1 (E1) + bước 5 chia gold | 29–30/10 | nhận bàn giao (QĐ 174) · kho 9 bộ sha256 (ALN-014–016) · EDA ĐẠT EXP-000 / 010 (ALN-020, 021) · thước đo FID-000 · chia gold Hydro 5-fold theo cụm, khoá hash (FID-001) |
| 8. AutoLine bước 2 Define class (E2) + bước 3 Hydro | 31/10–02/11 | chuẩn hoá 4.798 ảnh Hydro (ALN-036) · chuẩn lớp có bằng chứng EXP-016 / T01 / T03 (ALN-126) · N1 EXP-017 FAIL → M1 gọi tên chính (ALN-119) · T8 CVAT ĐẠT (ALN-043) · T11 vẽ mù (ALN-044) · **bộ lớp linh động QĐ 84** |
| 9. Khép E1 + thử nghiệm RF-DETR trên pilot LineVue | 02–03/11 | E1 khép (QĐ 99): GPT zero-shot = nháp một phần · RF-DETR ô dải học nhãn Andy (EXP-021…026): khởi tạo Hydro > COCO (R @ 0,3 0,44 → 0,53 / 0,56) · gộp GPT + RF-DETR bổ trợ |
| 10. Gold E3 + cổng ô 5 + QĐ 119 | 03–04/11 | gold E3 20 ảnh / 60 vết khoá theo cụm (QĐ 114 / 115) · **EXP-027 cổng ô 5 YES có giới hạn** (U2 R tâm 0,722 · IoU 0,5 0,378 · P 0,237) · tư vấn 3 AI → **QĐ 119 tự động gán nhãn cao nhất** · 6 tài liệu DRAFT |
| *(05–13/11)* | 05–13/11 | khảo sát đặc tính kỹ thuật · REF-018 · hậu xử lý nháp · kế hoạch chuẩn RPT-046 (QĐ 277) · V1–V3 — chi tiết ở Phần B |
| ★ **11. Chốt kiến trúc đích + hệ ISO** | 14–15/11 | nháp B bỏ luật xoá (QĐ 311) · kiến trúc Andy (QĐ 313) · **kiến trúc đích lưu đồ v1.0 → v1.5 (QĐ 319–325)** · rà chéo kiến trúc ↔ ISO (RPT-047) · **chuẩn = cây lớp + đặc tả (QĐ 324)** · Gold là cổng chấm (QĐ 322) · **TASK v0.2 kế hoạch duy nhất (QĐ 326)** — [SC-20261115-10](#sc-20261115-10) |


> **Hình — Hành trình toàn dự án 09/10 → 04/11** (V1, vẽ từ bảng trên — `scripts/hanh_trinh_du_an.py`). **Cách đọc:** trục ngang = ngày; mỗi thanh = một chặng (dài = số ngày), chữ bên phải = kết quả chính; vạch đứt = ngày chuyển LVL → AutoLine (28/10). Xanh lá = hướng hiệu quả (model train riêng) · đỏ = không đạt (nháp zero-shot) · cam = có tiến bộ nhưng chưa đủ tốt · xanh dương = chuyển sang AutoLine theo chuẩn Hydro.

![hanh_trinh](figs/NK-TONG_QUAN_DU_AN/hanh_trinh_du_an.png)

### Dòng thời gian AutoLine (chi tiết ở Phần B)
| Ngày | Mục | Điểm chính |
|---|---|---|
| 16/11 | [SC-20261116-06](#sc-20261116-06) | `[PHIÊN 53 END]` 53 tin · QĐ 347–349 · EXP-137 / 138 DONE · RPT-048 · 0 USD · chưa commit |
| 16/11 | [SC-20261116-05](#sc-20261116-05) | `[EXP-138 DONE]` Khối pixel ↔ box NGANG · máy (không GPT) 0,69 ↔ GPT 0,47 trên 216 box LineVue |
| 16/11 | [SC-20261116-04](#sc-20261116-04) | `[QĐ 347 / 348 / 349 · BENT · EXP-138]` Andy chỉ 5 dấu hiệu BENT + 2 box chuyên gia lệch → pixel-first · EXP-138 dừng ở tấm khối |
| 16/11 | [SC-20261116-03](#sc-20261116-03) | `[EXP-137 v1.2 · QĐ 348]` Cáp lạ: máy 0,744 → 0,607 (MỘT PHẦN) · khe BENT 0,47 · luật ô 17 chưa được chọn |
| 16/11 | [SC-20261116-02](#sc-20261116-02) | `[EXP-137 DONE · QĐ 347]` Máy DINOv2 + 17 chỉ tiêu gọi 7 lớp Hydro macro-F1 0,744 vs GPT M1 0,567 · 0 USD |
| 16/11 | [SC-20261116-01](#sc-20261116-01) | `[EXP-134 DONE]` Feature Card +0,08 macro-F1 (tín hiệu) · GPT gọi NON_DEFECT 47–57 % lỗi thật · 1,91 USD |
| 15/11 | [SC-20261115-32](#sc-20261115-32) | **Tổng kết phiên 52** — QĐ 338–346 · Sổ đặc tính V3 tổ chức lại · EXP-134 v1.1 APPROVED, đang chạy |
| 15/11 | [SC-20261115-31](#sc-20261115-31) | `[EXP-134]` **QĐ 346** duyệt v1.1 chạy mới A / B · thử 0,044 USD |
| 15/11 | [SC-20261115-30](#sc-20261115-30) | `[EXP-134]` **QĐ 345** A0 = kết quả GPT cũ (218 box) · chỉ chạy A1 · phản biện Copilot / Grok / GPT → Feature Card LOVO (rò 0 / 222) |
| 15/11 | [SC-20261115-29](#sc-20261115-29) | `[EXP-134 · ô 16]` **QĐ 344** prompt GPT CLASSIFICATION v2 máy sinh từ Sổ V3 · lớp đóng + kiểm chéo mô tả |
| 15/11 | [SC-20261115-28](#sc-20261115-28) | `[Đặc tả · Kiến trúc]` **QĐ 343** mã sheet DTnn + 6 bảng view + ma trận chuẩn 17 chỉ tiêu + Spec Pack · lưu đồ v1.6 ghi mã lên ô |
| 15/11 | [SC-20261115-27](#sc-20261115-27) | `[Đặc tả]` **QĐ 342** nhập 44 số đã đo vào Sổ V3 · 27 dòng → MEASURED · nhắc tra cứu mỗi tin |
| 15/11 | [SC-20261115-26](#sc-20261115-26) | `[Đặc tả]` **QĐ 341** 5 phần V2 → Sổ đặc tính V3 (quy đổi tên GPT + `ten_lop.py`) |
| 15/11 | [SC-20261115-25](#sc-20261115-25) | `[Đặc tả · EXP-134]` **QĐ 340** V3 chính thức · GPT dùng toàn bộ đặc tính tốt nhất mọi lớp (4 tầng) |
| 15/11 | [SC-20261115-24](#sc-20261115-24) | `[Quản trị]` **QĐ 339** bỏ cơ chế dựng tập / chạy mới — AIMS E0 tra kết quả cũ · E4 phân tích lại = RPT |
| 15/11 | [SC-20261115-23](#sc-20261115-23) | `[Dữ liệu · EXP-134]` **QĐ 338** không gọi GPT lại — dùng RPT-030 / EXP-118 · DATASET_TABLE sheet 11 kết quả cũ |
| 15/11 | [SC-20261115-22](#sc-20261115-22) | **Tổng kết phiên 51** — QĐ 327–337 · hai bảng bắt buộc · EXP-134 |
| 15/11 | [SC-20261115-21](#sc-20261115-21) | `[Quản trị · T46]` **QĐ 337** sửa 10 chỗ hai bảng + máy kiểm mỗi tin |
| 15/11 | [SC-20261115-20](#sc-20261115-20) | `[Dữ liệu · Đặc tả]` **QĐ 336** hai bảng bắt buộc: DATASET_TABLE + Sổ đặc tính REF-018 V3 |
| 15/11 | [SC-20261115-19](#sc-20261115-19) | `[Dữ liệu · CA-052]` EXP đọc dữ liệu qua registry · AIMS D6 + CLAUDE.md |
| 15/11 | [SC-20261115-18](#sc-20261115-18) | `[EXP-134]` **QĐ 335** README v0.2 APPROVED + trần 5 USD |
| 15/11 | [SC-20261115-17](#sc-20261115-17) | `[Kiến trúc · EXP-134]` **QĐ 334** kiến trúc vận hành pilot + Gold · thứ tự sau EXP-134 |
| 15/11 | [SC-20261115-16](#sc-20261115-16) | `[Kế hoạch · FID-026 · EXP-134]` **QĐ 333** GPT đơn giản trước: T28b dừng · FID-023 hoãn · EXP-134 → 133 |
| 15/11 | [SC-20261115-15](#sc-20261115-15) | `[Kế hoạch · ALN-325 · FID-026]` **QĐ 330** tập trung kế hoạch · **QĐ 331** FID-026 v0.3 APPROVED |
| 15/11 | [SC-20261115-14](#sc-20261115-14) | `[Dữ liệu · ALN-329]` **QĐ 329** M04a metadata: `_09` / `_14` không liên kết lượt quay · không đổi chia tập |
| 15/11 | [SC-20261115-13](#sc-20261115-13) | `[Dữ liệu · Gold · EXP-135]` M04 đã chạy: Q3 INCONCLUSIVE · `_14` / `_09` 0 ứng viên · chờ Andy 10 cặp |
| 15/11 | [SC-20261115-12](#sc-20261115-12) | `[Dữ liệu · Gold · ALN-329 · EXP-135]` **QĐ 328** M05–M07 xong · `_14` MEASURED · EXP-135 APPROVED |
| 15/11 | [SC-20261115-11](#sc-20261115-11) | `[Dữ liệu · Gold · ALN-329]` **QĐ 327** rà chéo V3 (GPT ×2 + Grok) → V3.1 · `_14` Gold v1 có hạn chế · T44 |
| ★ 15/11 | [SC-20261115-10](#sc-20261115-10) | **MỐC: chốt kiến trúc đích + đồng bộ hệ ISO + kế hoạch duy nhất (QĐ 319–326)** |
| 28/10 | [SC-20261028-01](#sc-20261028-01) | LVL đóng băng → khởi động AutoLine, dựng repo A1 |
| 29/10 | [SC-20261029-01](#sc-20261029-01) | nhận bàn giao (QĐ 174), chốt chuẩn Hydro, tài liệu hệ thống APPROVED |
| 29/10 | [SC-20261029-02](#sc-20261029-02) | nhập 9 bộ dữ liệu, kế hoạch epic, **P0 QUA** |
| 29/10 | [SC-20261029-03](#sc-20261029-03) | EXP-000 EDA-0 **ĐẠT** |
| 29/10 | [SC-20261029-04](#sc-20261029-04) | EXP-010 theo nhóm vết **ĐẠT**: 114 cụm, cáp 2 khác, 5-fold theo cụm |
| 29/10 | [SC-20261029-05](#sc-20261029-05) | thước đo FID-000 v0.4 **APPROVED**, RPT-005, FID-001 nháp |
| 30/10 | [SC-20261030-01](#sc-20261030-01) | phiếu tư vấn chia gold CONS-009 + 3 trả lời: 3 / 3 phản đối holdout 20 % |
| 30/10 | [SC-20261030-02](#sc-20261030-02) | rò dữ liệu: chia ngẫu nhiên rò 99,9 %, theo cụm 0 % (ALN-REF-010) |
| 30/10 | [SC-20261030-03](#sc-20261030-03) | bảng Excel dataset tự cập nhật + sổ cái này thành luật |
| 30/10 | [SC-20261030-04](#sc-20261030-04) | gộp 1 sổ toàn dự án + biểu đồ mỗi ngày + luật cập nhật cuối phiên (AIMS §11d L7) |
| 30/10 | [SC-20261030-05](#sc-20261030-05) | **QĐ 25** bỏ holdout Hydro (phương án B), giữ holdout khách |
| 30/10 | [SC-20261030-06](#sc-20261030-06) | backlog chuẩn ALN-nnn + AIMS §14 + QĐ 24 ưu tiên + FID-007 v0.3 |
| 30/10 | [SC-20261030-07](#sc-20261030-07) | code đo đợt 3a-1: 341 test, 104 đột biến, T5 Hydro thật 9 / 9 |
| 30/10 | [SC-20261030-08](#sc-20261030-08) | bài kiểm bộ lớp: khớp lớp 22 / 40, rủi ro gold theo lớp |
| 31/10 | [SC-20261031-01](#sc-20261031-01) | quản lý theo lưu đồ James (QĐ 54, 55) · code 3a-2 + bộ lớp · tư vấn vòng 1 *(ghi bù)* |
| 01/11 | [SC-20261101-01](#sc-20261101-01) | `[Kế hoạch tổng · CONS-028 FINAL (QĐ 56–59)]` **CONS-028 FINAL** (QĐ 56–59) · khách mới không vẽ lại *(ghi bù)* |
| 01/11 | [SC-20261101-02](#sc-20261101-02) | `[Bước 3 · ALN-036 · FID-003 v1.2]` ALN-036 chuẩn hoá ảnh Hydro: **4.798 / 4.798 PASS**, 144 ảnh cần audit |
| 01/11 | [SC-20261101-03](#sc-20261101-03) | `[Bước 2 · J01 · ALN-127, ALN-123 · FID-014 v1.2 · FID-007 v1.4]` **FID-014 v1.2 + FID-007 v1.4 APPROVED** · QĐ 62 không chuyên gia → QĐ 63 chuẩn lớp có bằng chứng |
| 01/11 | [SC-20261101-04](#sc-20261101-04) | `[Quản lý dự án · CA-017 / 018]` sai sót CA-017 (nhảy bước) · CA-018 (sổ cái + RPT-008 bỏ trống) |
| 02/11 | [SC-20261102-21](#sc-20261102-21) | `[Quản lý phiên 14 · bước 6 · EV]` Tổng kết phiên 14: QĐ 91 · kim chỉ nam ALN-RPT-012 DRAFT · bảng kết quả 3 dự án v1.0 · chưa chạy EXP |
| 02/11 | [SC-20261102-20](#sc-20261102-20) | `[Bước 6 · EV · ALN-134, 132, 135, 136, 071]` **QĐ 91** Andy duyệt kế hoạch E1–E3 v0.2 theo đánh giá GPT — D1 (i) E3 chỉ GPT draft · chuẩn bị README E1, chưa chạy |
| 02/11 | [SC-20261102-19](#sc-20261102-19) | `[Bước 6 · EV · ALN-134, 132, 031, 133, 071, 057]` Phiên 14: kiểm toán theo đề bài gốc (audit → audit_v2 → audit_v3) · **Andy bác kế hoạch EXP-018** · kế hoạch E1–E3 vào pipeline.html · D1 (QĐ 5 vs QĐ 59 / 88) chờ Andy |
| 02/11 | [SC-20261102-18](#sc-20261102-18) | `[Bước 6 · ALN-057 · EXP-018]` Phiên 13: EXP-018 v0.2 sửa lỗi train lấy nhầm dataset V0 · Andy không hài lòng, dừng *(ghi bù phiên 14)* |
| 02/11 | [SC-20261102-17](#sc-20261102-17) | `[Quản lý phiên 12 · bước 2 → 3 · S1]` Tổng kết phiên 12: QĐ 85–90 · bước 2 XONG *(ghi bù phiên 14)* |
| 02/11 | [SC-20261102-16](#sc-20261102-16) | `[Bước 6 · S1 · ALN-057 · EXP-018]` S1 thử khô: dựng dữ liệu + đo tốc độ · CONS-037 → CONS-038 *(ghi bù phiên 14)* |
| 02/11 | [SC-20261102-15](#sc-20261102-15) | `[Bước 3 · ALN-036 · FID-003 v1.2]` RPT-011 nghiệm thu chuẩn hoá ảnh Hydro: máy kiểm 4.798 ảnh đạt *(ghi bù phiên 14)* |
| 02/11 | [SC-20261102-14](#sc-20261102-14) | `[Bước 2 · J01 · ALN-044 · FID-007]` **QĐ 90** bỏ T11c → FID-007 DONE, đóng bước 2 *(ghi bù phiên 14)* |
| 02/11 | [SC-20261102-13](#sc-20261102-13) | `[Quản lý dự án — mọi bước]` **QĐ 89** gỡ ràng buộc tự đặt *(ghi bù phiên 14)* |
| 02/11 | [SC-20261102-12](#sc-20261102-12) | `[Bước 2 → 3 · ALN-044, 129, 036, 025, 082, 051 · CONS-035 / 036 · CA-022]` **QĐ 88** CONS-036 **FINAL**: tạm dừng cải thiện GPT, đi tiếp model nền RF-DETR · CONS-035 DONE · CA-022 đóng (mẫu phiếu) · 6 việc ưu tiên · pipeline.html cập nhật |
| 02/11 | [SC-20261102-11](#sc-20261102-11) | `[Bước 2 → 3 · ALN-119, FID-011 / EXP-004 · CONS-035 / 036 · CA-022]` **CA-022** phiếu tư vấn bỏ sót kế hoạch detector-first → quá tập trung GPT · đề xuất tạm dừng nhánh cải thiện GPT, đi tiếp model nền RF-DETR 7 lớp |
| 02/11 | [SC-20261102-10](#sc-20261102-10) | `[Bước 2 · J01 · ALN-044, ALN-119 · FID-007 v1.9 · CONS-036]` **QĐ 87** duyệt CONS-036 (3 nguồn): kiểm mù luật crushed trước crop · T11c giữ 10 ảnh + nhãn CONTAMINATED + ≤ 5 ca khó · chữ ĐẠT hạ mức · người chọn lớp trước, GPT hiện sau · FID-007 v1.9 · RPT-010 v0.2 |
| 02/11 | [SC-20261102-09](#sc-20261102-09) | `[Bước 2 · J01 · ALN-044, ALN-119 · CONS-033 / CONS-035]` CONS-033 đóng hồ sơ (4 nguồn → CONS-034, QĐ 84) · **Copilot trả lời CONS-035** (nguồn 1): T11 "ĐẠT" = workflow đạt, chưa phải taxonomy đạt · E, G đồng ý mạnh · chờ thêm nguồn → CONS-036 |
| 02/11 | [SC-20261102-08](#sc-20261102-08) | `[Quản lý dự án · AIMS §13.1 E4 · EXP-011 / EXP-017 · CA-021]` **QĐ 86** thu hẹp E4 (khoá số, cho bổ sung hình / §6 / Word) · crop sát trước luật · EXP-011 vẽ bù hình → **CA-021 ĐÓNG** · Word EXP-017 |
| 02/11 | [SC-20261102-07](#sc-20261102-07) | `[Bước 2 · J01 · ALN-044, ALN-119 · FID-007 v1.8 · EXP-017 · CONS-035]` **QĐ 85** hiển thị độ tin theo nhãn GPT gọi (bent 15 % → danh sách ứng viên) · FID-007 v1.8 §3.8 · EXP-017 §6 thiếu thông tin = GPT trả unclear · CONS-035 v0.2 · RPT-010 v0.1 biên bản T11 |
| 02/11 | [SC-20261102-06](#sc-20261102-06) | `[Bước 2 · J01 · ALN-119 · EXP-017 · CA-021]` **CA-021** EXP-017 DONE thiếu hình + §6 → EXP-017 v1.3 (3 hình, đánh giá) · check_docs chặn EXP DONE thiếu hình / §6 · EXP-011 chờ Andy |
| 02/11 | [SC-20261102-05](#sc-20261102-05) | `[Quản lý phiên 11 · bước 2]` **tổng kết phiên 11**: 116 tin · QĐ 78–84 · N1 FAIL → M1 · T11 vẽ mù · bộ lớp linh động · test 848 |
| 02/11 | [SC-20261102-04](#sc-20261102-04) | `[Bước 1–5 + 2 (tổng hợp) · ALN-041…056, 119, 126 · FID-007 / 014 · EXP-000 / 010 / 013 / 016 / 017]` **Tổng hợp bước 2 · J01 Define class** (type · class card · prompt · anchor) + **7 lớp Hydro dễ nhầm ở đâu** (người, GPT trên Hydro, GPT trên LineVue) + **Hydro khác LineVue** — ghi bù các ngày 31/10–02/11 |
| 02/11 | [SC-20261102-03](#sc-20261102-03) | `[Bước 2 · J01 · ALN-041, ALN-043 · FID-007 v1.7 · CONS-034]` **QĐ 84** duyệt B01–B18: bộ lớp linh động — Hydro 7 lớp giữ nguyên trong khung 3 tầng + khuôn nhãn, luôn có "other" (không train) · SRS v3.5 · FID-007 v1.7 · CA-020 |
| 02/11 | [SC-20261102-02](#sc-20261102-02) | `[Bước 2 · J01 · ALN-044, ALN-041 · FID-007 · CONS-033 / 034]` **Tư vấn bộ lớp linh động** (CONS-033 → CONS-034, 3 nguồn): bỏ khoá 7 lớp, Hydro thành bộ lớp chuẩn đầu tiên; danh mục + hồ sơ + 5 trạng thái ngoài lớp; bảng chốt B01–B14 chờ Andy · GPT M1 pilot: 44 / 82 trùng, crushed 0 / 33 |
| 02/11 | [SC-20261102-01](#sc-20261102-01) | `[Bước 2 · J01 · ALN-044 (T11) · FID-007 v1.6]` **QĐ 83** T11 vẽ mù trước (thay QĐ 57) · vòng 1 xong 25 / 25 trên CVAT local: 82 box (xước 39 · crushed 33 · deposit 9 · welded 1), không broken / bent / spaced · LineVue nhiều loại dây · trần GPT 3 USD |
| 01/11 | [SC-20261101-28](#sc-20261101-28) | `[Bước 2 · J01 · ALN-131 · FID-007 (REF-015)]` **QĐ 82** duyệt REF-015 chuẩn 7 lớp có hình — cổng bước 2 còn T11 pilot |
| 01/11 | [SC-20261101-27](#sc-20261101-27) | `[Bước 2 · J01 · ALN-041, ALN-043 · FID-007 v1.5 · FID-014 v1.4]` **QĐ 81** FID-007 v1.5 T8 / T9 / T10 đạt · FID-014 v1.4 DONE: M1 gọi tên chính, G5 thành khám phá — cổng bước 2 còn REF-015 + T11 |
| 01/11 | [SC-20261101-26](#sc-20261101-26) | `[Bước 2 · J01 · ALN-119 · EXP-017]` **EXP-017 N1 DONE — FAIL**: GPT chọn lớp thẳng (M1 0,58) hơn thuộc tính + luật G5 (M2 0,25); Δ −0,33 [−0,39; −0,26] → bỏ G5 khỏi phân lớp chính · ~8,07 USD |
| 01/11 | [SC-20261101-25](#sc-20261101-25) | `[Bước 2 · J01 · ALN-119 · EXP-017]` **QĐ 80** trần 11 USD → N1 chạy chính thức 1.416 lượt `gpt-6.1-sol` (đang chạy) |
| 01/11 | [SC-20261101-24](#sc-20261101-24) | `[Bước 2 · J01 · ALN-119 · EXP-017]` **QĐ 79** N1 dùng `gpt-6.1-sol` · code + 22 test · thử khô 10 / 10 hợp lệ, dự toán ≈ 2,84 M token vào + 0,25 M ra — chờ trần USD |
| 01/11 | [SC-20261101-23](#sc-20261101-23) | `[Bước 2 · J01 · ALN-119, ALN-043 · EXP-017 · FID-007]` **QĐ 78** chốt tiêu chí N1 trước khi chạy (δ 0,10 · độ phủ ≥ 60 % · 236 đơn vị) · ALN-043 D1b code xong |
| 01/11 | [SC-20261101-22](#sc-20261101-22) | `[Quản lý phiên 10 · bước 2]` **tổng kết phiên 10**: 58 tin · QĐ 70–77 · EXP-016 DONE · FID-014 DONE · RPT-009 APPROVED · test 746 |
| 01/11 | [SC-20261101-21](#sc-20261101-21) | `[Bước 2 · J01 · ALN-056 · FID-014 v1.3]` **QĐ 77** FID-014 v1.3 DONE — khai báo lớp + engine G5 + prompt / schema có test (50 test) |
| 01/11 | [SC-20261101-20](#sc-20261101-20) | `[Bước 2 · J01 · ALN-056 · FID-014 v1.3]` **QĐ 76** FID-014 v1.3 APPROVED — card có bằng chứng vào engine; ALN-REF-015 chuẩn 7 lớp có hình; bắt đầu code ALN-056 |
| 01/11 | [SC-20261101-19](#sc-20261101-19) | `[Bước 2 · J01 · ALN-126 · RPT-009]` **QĐ 75** H-03 spaced↔welded vào card (`AUTOLINE_OPERATIONAL`) — card có 3 luật cặp đã kiểm |
| 03/11 | [SC-20261103-38](#sc-20261103-38) | CA-028: bảng dataset không cập nhật khi có bộ nhãn mới (pilot · E2 · gold E3) — máy kiểm chỉ so ảnh thô |
| 03/11 | [SC-20261103-30](#sc-20261103-30) | "QĐ 110" ghi nhầm rồi gỡ: ý Andy "GPT chỉ khởi tạo Stage 0, đủ tốt mới qua RF-DETR" là trao đổi, chưa quyết — cần thử nghiệm |
| 03/11 | [SC-20261103-20](#sc-20261103-20) | QĐ 103 · ALN-EXP-021 DONE (thử nghiệm A): RF-DETR ô dải học ~20 ảnh nhãn LineVue chuẩn Hydro → CÓ TÍN HIỆU HỌC |
| 03/11 | [SC-20261103-19](#sc-20261103-19) | QĐ 102: thử nghiệm A (ALN-EXP-021) chỉ cần xu hướng, không luật cắt chỉ số, pilot được làm train → README v0.2 |
| 03/11 | [SC-20261103-08](#sc-20261103-08) | CA-025: chạy lại GPT trên Hydro (516 lượt, 3,65 USD) khi bộ FINAL đã có số GPT-6.1 Sol Hydro |
| 03/11 | [SC-20261103-06](#sc-20261103-06) | E1-HY xong (chẩn đoán, prompt v2.2): P 0,42 · R 0,30 · R tâm 0,51 — spaced strand 7 / 122 (prompt chặn "gaps between strands") |
| 03/11 | [SC-20261103-05](#sc-20261103-05) | E1 khám phá prompt v2.3 (25 ảnh đã xem): R 0,10 → 0,26, P 0,42 → 0,20; R tâm 0,54 · đổi key API |
| 03/11 | [SC-20261103-04](#sc-20261103-04) | QĐ 97: lượt khám phá prompt v2.3 (25 ảnh đã xem) · API OpenAI hết tiền giữa chừng — Hydro 192 / 516, v2.3 6 / 60 |
| 03/11 | [SC-20261103-03](#sc-20261103-03) | E1-LV xong: GPT tìm vùng P 0,42 · R 0,10 (×1) — D6 ×1 INCONCLUSIVE · ×2 DỪNG; nghi prompt chặn long scratch mảnh |
| 03/11 | [SC-20261103-02](#sc-20261103-02) | QĐ 96: README E1 v1.1 + prompt GPT v2.1 theo chuẩn vết Hydro (sau CA-024) · LineVue 3–5 loại dây |
| 02/11 | [SC-20261102-27](#sc-20261102-27) | QĐ 95: duyệt README E1 (ALN-EXP-019 v1.0) — Gate 1 mở · hoà ×1 / ×2 → ×1 · `defect_id` 7 / 7 riêng |
| 02/11 | [SC-20261102-22](#sc-20261102-22) | Tư vấn CONS-039 có trả lời (Claude · Copilot · GPT) → tổng hợp CONS-040 trình Andy: 19 điểm thống nhất · 10 điểm chờ chọn |
| 01/11 | [SC-20261101-18](#sc-20261101-18) | `[Bước 2 · J01 · ALN-126 · RPT-009 (T03)]` **T03 welded (Claude áp luật v2):** spaced↔welded PASS 24/27; deposit↔welded 21/27 INCONCLUSIVE — chấm đen deposit lẫn với rỗ welded |
| 01/11 | [SC-20261101-17](#sc-20261101-17) | `[Bước 2 · J01 · ALN-126 · RPT-009]` **QĐ 74** card 7 lớp v0.1 duyệt — RPT-009 v1.0 APPROVED; engine dùng H-01, H-04 + S1, phần còn lại `uncertain` |
| 01/11 | [SC-20261101-16](#sc-20261101-16) | `[Bước 2 · J01 · ALN-126 · RPT-009 (T01)]` **Bài kiểm mù T01**: 37 / 41 đúng · H-01 bent↔spaced PASS · H-04 spaced↔broken PASS · 2 cặp có welded INCONCLUSIVE (welded 3 vết) |
| 01/11 | [SC-20261101-15](#sc-20261101-15) | `[Bước 2 · J01 · ALN-126 · RPT-009]` **QĐ 73** Andy đặt 4 luật 1 câu H-01…H-04 (cả 4 cặp tách được) — khoá trước bài kiểm mù; mức spaced / deposit lệch nhãn (E-01…E-04) |
| 01/11 | [SC-20261101-14](#sc-20261101-14) | `[Bước 2 · J01 · ALN-126 · RPT-009]` **QĐ 71–72** bài kiểm mù chia theo "đã xem" · khoá T01 (41 vết) · chốt tiêu chí PASS / FAIL · trang ca khó 4 cặp chờ Andy đặt luật |
| 01/11 | [SC-20261101-13](#sc-20261101-13) | `[Bước 2 · J01 · ALN-126 · EXP-016]` **EXP-016 DONE — ĐẠT**: 1 sợi ≈ 12,3 % bề ngang cáp; box không cho lại mức S1 light (1 / 91); chỉ spaced↔welded, spaced↔broken đi cùng ≥ 10 nhóm |
| 01/11 | [SC-20261101-12](#sc-20261101-12) | `[Bước 2 · J01 · ALN-126 · EXP-016]` **QĐ 70** EXP-016 v1.0 APPROVED: đo bề rộng sợi (thử khô 18 / 18 video, 13 / 15 khung kiểm tay ≤ 6,2 %) → khoá sha, chạy chính thức |
| 01/11 | [SC-20261101-11](#sc-20261101-11) | `[Quản lý phiên 9]` **tổng kết phiên 9**: 9 QĐ · 5 duyệt · 4 tư vấn · CA-017…019 · test 654 |
| 01/11 | [SC-20261101-10](#sc-20261101-10) | `[Bước 2 · J01 · ALN-126 · RPT-009 / REF-014]` **QĐ 68** RPT-009 v0.3 + REF-014 v1.2: bài kiểm mù nội bộ, bằng chứng tách luật, nhật ký tiếp xúc |
| 01/11 | [SC-20261101-09](#sc-20261101-09) | `[Bước 2 · J01 · ALN-126 · RPT-009]` GPT kiểm chéo RPT-009: chưa duyệt, 4 P0 — khoá tập kiểm trước luật, truy vết giả thuyết |
| 01/11 | [SC-20261101-08](#sc-20261101-08) | `[Bước 2 · J01 · ALN-126 · EXP-016]` **QĐ 67** chống hậu nghiệm hoá: EXP-016 v0.3 · REF-014 · RPT-009 · sổ đếm lượt nhìn |
| 01/11 | [SC-20261101-07](#sc-20261101-07) | `[Bước 2 · J01 · ALN-126 · EXP-016]` chống hậu nghiệm hoá: 5 khoá GPT + một lần chia cho luật người + đếm lượt nhìn |
| 01/11 | [SC-20261101-06](#sc-20261101-06) | `[Bước 2 · J01 · ALN-126 · EXP-016]` GPT duyệt có điều kiện EXP-016 · đơn vị độc lập = nhóm vết (236 cặp nhóm × lớp) |
| 01/11 | [SC-20261101-05](#sc-20261101-05) | `[Quản lý dự án · sổ cái (QĐ 66)]` **QĐ 66** sổ cái tự kiểm (máy chặn + khối việc ALN tự sinh) · Word chỉ khi Andy cần |

---

## Phần B — Sự kiện (mới nhất ở trên)

*Chưa có mục riêng cho phiên 2–5 ngày 30/10 (rò dữ liệu, khoá phép chia, 4 FID nền): xem [ALN-DAY-20261030](../../daily/2026-10/ALN-DAY-20261030.md).*

### SC-20261121-24 — `[PHIÊN 71 END · SES-71 · Andy Tin #2860]` Tổng kết: ~75 tin (#2786–#2860) · **5 QĐ (406–410)** · 0 FID · 0 tư vấn · 0 CA mới · 0 USD · commit `da06c09` (đầu phiên), phần sau chưa · technical spec: vai QĐ 406 · gọi tên 23 / 34 · băng keo / sủi bọt / welded / bent → QĐ 407–409 · **RPT-058 T55 CHỐT** · **QĐ 410 + RPT-059 bộ chuẩn review APPROVED** · trang lô theo chuẩn · defect_spec v0.22 · Sổ 77 dòng · backlog ALN-393 In Progress · ALN-394 mới. Việc kế: Andy chấm Y143 / OP02 / OP03 · T45 video mới · ALN-394. [SES-71](../../sessions/2026-11/ALN-SES-20261121-71.md).

Hình: [4_WELDED.jpg](../../../../docs/records/reports/ALN-RPT-059_20261121_BO_CHUAN_REVIEW_LINEVUE_V1/figs/4_WELDED.jpg) — cách đọc: bộ chuẩn review phiên 71 — hàng trên GOOD (crush nhỏ, khách chấp nhận) · hàng dưới ANOMALY (welded chảy tràn, QĐ 407 / 408).

### SC-20261121-23 — `[Andy Tin #2858 · RPT-059 APPROVED · ALN-393]` **Bộ chuẩn review LineVue v1 được duyệt — trang lô Y143 / OP02 / OP03 dựng lại theo chuẩn, sẵn sàng Andy chấm** — Đầu trang: câu hỏi "giống hàng GOOD hay ANOMALY" + link 4 hình chuẩn · lớp chọn thêm WELDED_STRAND (QĐ 408) · gợi ý tầng 2 (nghi WELDED · băng keo đen / chảy đỏ — `scripts/goi_ten_tang2.py`, ngưỡng đọc defect_spec, không lọc box). Box giữ đủ (165 · 126 · 136 = nháp) · tự kiểm 0 lỗi · thử module trên ảnh thật: welded _49 → nghi WELDED · băng đen / chảy đỏ → đúng dạng · welded _19 giọt nhỏ sót (giới hạn đã biết).

Hình: [_kiem.png Y143](../../../../runs/STAGE1/lo_Y143/review/_kiem.png) — cách đọc: ảnh chụp trang lô Y143 do máy tự kiểm; khung đỏ đầu trang = câu hỏi chấm theo bộ chuẩn QĐ 410.

### SC-20261121-22 — `[QĐ 410 · Andy Tin #2857]` **Chuẩn review = ranh giới GOOD / ANOMALY của khách (James), không Hydro — bộ chuẩn review LineVue v1 (DRAFT)** — Người review sau Stage 0 / lô Stage 1 phải dựa vào chuẩn; lần trước chấm theo Hydro không đúng. Bộ chuẩn: 4 lớp + OTHER, mỗi lớp GOOD (khách chấp nhận, không vẽ: xước dọc / nổi lõm / li ti · mài biên · biến màu / chấm mốc · crush nhỏ) ↔ ANOMALY (vẽ: xước nặng · mài lan giữa · deposit / băng keo / sủi bọt · welded chảy tràn) + số đo hỗ trợ + quy trình 5 bước. Chờ Andy duyệt → dựng lại trang lô (ALN-393). [ALN-RPT-059](../../../../docs/records/reports/ALN-RPT-059_20261121_BO_CHUAN_REVIEW_LINEVUE_V1/README.md) · [nguyên văn](../../source/20261121_andy_aln_qd410_chuan_review_theo_good_anomaly_james.md).

Hình: [1_XUOC.jpg](../../../../docs/records/reports/ALN-RPT-059_20261121_BO_CHUAN_REVIEW_LINEVUE_V1/figs/1_XUOC.jpg) — cách đọc: hàng trên xanh = GOOD khách chấp nhận (không vẽ) · hàng dưới đỏ = ANOMALY không đạt (vẽ box + lớp).

### SC-20261121-21 — `[Andy Tin #2850 · CHỐT T55]` **Tổng kết thử nghiệm technical spec phiên 68–71 — CHỐT, sang bước Stage 1 OPERATE** — Spec có hiệu quả ở 3 vai (QĐ 406): GỌI TÊN chính (17 chỉ tiêu 0,699 · box GPT + RF 23 / 34, deposit 7 / 8; tầng 2 băng đen / chảy đỏ / WELDED) · CỜ phụ (đúng 0,33 ↔ 0,16, không lọc) · cờ NGHI LỖI so good cùng video. Bỏ: xếp hạng box (53 → 31 vết) · cờ vào bộ gọi tên · cờ theo box. Lớp v1 + WELDED (QĐ 408, chưa train, không gộp Hydro). Mọi ngưỡng TẠM / MEASURED — chỉ cờ / điền sẵn. Bước mới: ALN-375 (Andy) · ALN-393 · ALN-376 · ALN-391 · ALN-356. [ALN-RPT-058](../../../../docs/records/reports/ALN-RPT-058_20261121_TONG_KET_THU_NGHIEM_TECHNICAL_SPEC/README.md).

Hình: [hinh_10_mau_anomaly_ho_tro.jpg](../../../../runs/STAGE1/gpt_rf_spec/hinh_10_mau_anomaly_ho_tro.jpg) — cách đọc: luồng GPT → GPT + RF → + spec cờ → SAM 3 → thành phẩm trên ảnh anomaly; spec chỉ gắn cờ, không bỏ box.

### SC-20261121-20 — `[QĐ 409 · Andy Tin #2845 · 0 USD]` **Định nghĩa BENT LineVue: sợi bung chồng · hở sợi · khe XÉO (space thì song song) — đo được khe xéo 13,8° vượt khe cùng vị trí** — Thư mục Bent strand 4 ảnh, 3 inspection_14 (Gold) bỏ → 1 ảnh old_defect idx001194. Góc khe so hướng xoắn (−14,6°), trừ trung vị khe cùng khoảng cách tới viền (khử hiệu ứng chiếu sát viền): khe Andy kẻ vượt 13,8° ↔ 0,8°. Chưa ngưỡng; BENT vẫn giai đoạn 2. `scripts/do_bent.py` · defect_spec v0.22 · [nguyên văn](../../source/20261121_andy_aln_qd409_dinh_nghia_bent_strand_linevue.md).

Hình: [bent hinh](../../../../runs/STAGE1/khao_sat_mau_andy/bent/val_anomaly_old_old_defect_folder_unspecified_idx001194_001194_hinh.jpg) — cách đọc: đỏ = khe xéo vượt khe cùng ngăn ≥ 6° · cam = lệch hướng xoắn do chiếu sát viền · xanh = khe bình thường · xanh dương = viền cáp.

### SC-20261121-19 — `[QĐ 408 · Andy Tin #2840–#2842]` **WELDED vào danh sách lớp LineVue giai đoạn 1 — gọi tên bằng luật + người xác nhận, CHƯA train RF** — Lớp v1: LONG_SCRATCH · ABRASION · DEPOSIT · WELDED_STRAND + OTHER (sửa QĐ 376 riêng WELDED). Welded có tên ngay trong kết quả nhờ luật tầng 2 (nứt ngắn + ô sáng + chói, 3 / 4 · good 0 / 70); người xác nhận; box xác nhận tích luỹ làm nhãn — train khi ≥ 30 box / ≥ 3 video + Andy duyệt. Chưa quyết: gộp welded Hydro · 5 ảnh Deposit _29 bị bật luật. defect_spec v0.21 · backlog ALN-393 · [nguyên văn](../../source/20261121_andy_aln_qd408_welded_vao_lop_linevue_v1_chua_train.md).

Hình: [hinh.jpg](../../../../runs/STAGE1/khao_sat_mau_andy/welded_v2/hinh.jpg) — cách đọc: luật tầng 2 trên 4 ảnh welded (đỏ = bắt chặt) và ảnh lớp khác bị bật — đây là luật điền sẵn "nghi welded" theo QĐ 408.

### SC-20261121-18 — `[QĐ 407 · Andy Tin #2839]` **Kim loại CHẢY tràn bề mặt LineVue (sợi chưa đứt) = WELDED theo định nghĩa Hydro** — LineVue chảy tràn, Hydro chảy đứt: cùng lớp WELDED_STRAND, khác dạng. Thay "chảy tràn = DEPOSIT bậc nặng" (QĐ 258 d). Không xét lại 4 box QĐ 283; phạm vi giai đoạn (QĐ 376: WELDED giai đoạn 2) chưa đổi — hỏi Andy. defect_spec v0.20 · [nguyên văn](../../source/20261121_andy_aln_qd407_chay_tran_linevue_la_welded.md) · đặc tính SC-20261121-17.

Hình: [hinh.jpg](../../../../runs/STAGE1/khao_sat_mau_andy/welded_v2/hinh.jpg) — cách đọc: 4 cột đầu = 4 ảnh welded LineVue (chảy tràn, sợi liền) mà QĐ 407 xếp WELDED.

### SC-20261121-17 — `[Andy Tin #2837 · 0 USD · tạm]` **Welded LineVue (kim loại chảy tràn, sợi liền): vết nứt ngắn trên nền SÁNG CHÓI — 3 / 4, good 0 / 70, xước / mài mòn 0** — 4 ảnh (_19 giọt chảy nhỏ · _49 lớp chảy tràn rộng). Ô 1,5 sợi: nứt ngắn không theo sợi ≥ 10 % (welded 10,4–13,6) + L* ô nứt ≥ 60 (welded 72 ↔ deposit 50, scratch 48) + chói L* ≥ 95 ≥ 5 % (26,6 ↔ 0,18) → welded 3 / 4 · good 0 / 70 · abrasion 0 / 41 · scratch 0 / 9 · deposit 5 / 196 · băng keo 2 / 19 (nhầm ở ranh vật liệu tối trên kim loại sáng). Bỏ chói → 4 / 4 nhưng deposit 25 / 196. Đặc tính ánh sáng mức ảnh (trắng đục · mờ) không tách. `scripts/khao_sat_welded.py` · defect_spec WELDED.dac_tinh_linevue_v2 · ALN-RPT-057 dòng 22. Chờ Andy: lớp chảy tràn LineVue = WELDED hay DEPOSIT nặng (QĐ 258 d).

Hình: [hinh.jpg](../../../../runs/STAGE1/khao_sat_mau_andy/welded_v2/hinh.jpg) — cách đọc: 4 cột đầu = welded, sau = ảnh lớp khác bị bật; đỏ = ngưỡng chặt, vàng = lỏng.

### SC-20261121-16 — `[Andy Tin #2836 · 0 USD]` **Kiểm gọi tên ngưỡng băng keo / sủi bọt trên thư mục lỗi khác: "chảy đỏ" sạch, "băng đen" gần sạch; "vết keo" và "sủi bọt" chỉ là cờ lỗi chung** — Deposit 196 · Abrasion 41 · Scratch 9 · Welded 4 ảnh (bỏ _14 + vẽ mù 26, video không mask 43): cam_pct 0 nhầm · den_pct 0 ngoài deposit, 8 / 196 deposit tối inspection_29 (good _29 0 / 80) · vết keo Deposit 90 / 196, Abrasion 4 / 41, Scratch 1 / 9 · sủi bọt Scratch 6 / 9, Abrasion 11 / 41, Deposit 85 / 196. `scripts/kiem_nham_lop_keo_bot.py` · defect_spec kiem_goi_ten · ALN-RPT-057 dòng 21.

Hình: [deposit_den.jpg](../../../../runs/STAGE1/khao_sat_mau_andy/kiem_nham_lop/deposit_den.jpg) — cách đọc: 8 ảnh thư mục Deposit bị bật "băng đen", đều inspection_29 (deposit tối, không phải băng keo).

### SC-20261121-15 — `[Andy Tin #2834 · 0 USD · ứng viên]` **Deposit 3 = sủi bọt kim loại (overheat): 1 ảnh dùng được, ngưỡng chặt trúng tâm bọt, good 0 / 540 ô** — `anomaly/Deposit 3` 4 ảnh: 3 inspection_14 (Gold) bỏ (CA-061 / 062). Ảnh inspection_04: mảng trắng đục sần + lỗ tối nhỏ (bọt vỡ). Ô 1,5 sợi: % trắng ≥ 13 và % lỗ tối ≥ 20 → 2 ô tâm bọt, good cùng video 0 / 540 ô; ngưỡng lỏng (8 / 12) phủ cả 2 vết nhưng good 38 / 540. Thử "trắng dạng tròn" không đạt. `defect_spec` DEPOSIT.soi_bot_deposit3 (CANDIDATE, chưa vào Sổ) · `scripts/khao_sat_deposit3.py` · ALN-RPT-057 dòng 20. Cần thêm ảnh.

Hình: [hinh.jpg](../../../../runs/STAGE1/khao_sat_mau_andy/deposit3_soi_bot/hinh.jpg) — cách đọc: trái = ảnh sủi bọt, phải = ảnh good cùng video nhiều ô vàng nhất; đỏ = ngưỡng chặt, vàng = ngưỡng lỏng.

### SC-20261121-14 — `[Andy Tin #2828 · ALN-378 · 0 USD]` **Deposit 2 = vật bọc trên cáp: 2 chỉ tiêu mới tách đúng 10 / 10, good 0 / 111** — `anomaly/Deposit 2` 19 ảnh (inspection_04 / 05 / 40) ↔ 111 good cùng video. Đo theo ĐAI NGANG 1 sợi (vật bọc phủ hết bề rộng cáp): băng / cao su đen — % pixel rất tối 83–100 % (good ≤ 31 %) → 5 / 5 · sơn / cao su cam đỏ — % pixel cam 76–95 % (good 0 %) → 5 / 5 · màng xám mờ 9 ảnh — chưa có chỉ tiêu riêng (coh chồng lấn good). Bộ deposit v0 (k ≥ 4) bắt cả 19 / 19 (good 13 / 111) → phát hiện = deposit v0, gọi tên dạng = 2 chỉ tiêu mới. Dạng do Claude nhìn, chưa Andy xác nhận · mẫu nhỏ. `configs/deposit_v0.yaml` v0.2 · `scripts/khao_sat_deposit2.py` · ALN-RPT-057 dòng 19.

Hình: [runs/STAGE1/khao_sat_mau_andy/deposit2_dai/hinh.jpg](../../../../runs/STAGE1/khao_sat_mau_andy/deposit2_dai/hinh.jpg) — cách đọc: 19 ảnh, nhãn trên = dạng + số đo; khung đỏ = đai máy tìm (đúng chỗ ở đen / cam; ở xám rơi sai chỗ).

**Bổ sung (Andy Tin #2829–#2831):** 3 dạng là MỘT HỌ BĂNG KEO — (1) băng đen còn quấn · (2) băng quá nhiệt nóng chảy biến đỏ · (3) vết keo sau khi bóc băng (cáp đổi màu do keo). Thêm 2 chỉ tiêu cho (3): đai tối hơn phần cáp còn lại ≥ 7,5 L* (7 / 9) · bậc sáng MÉP NGANG ≥ 5 (mép băng cũ cắt sợi xoắn; 6 / 9) → gộp 9 / 9. Cả họ 19 / 19 · good 3 / 111. Hình mép: [vet_keo_mep.jpg](../../../../runs/STAGE1/khao_sat_mau_andy/deposit2_dai/vet_keo_mep.jpg) — cách đọc: dải cáp 9 ảnh vết keo, đường đỏ = mép máy tìm, số = độ bậc.

### SC-20261121-13 — `[QĐ 406 · RPT-053 §8 7c · Andy Tin #2822 · 0 USD]` **Gọi tên box GPT + RF bằng 17 chỉ tiêu spec: đúng 23 / 34 vết (0,68), trung bình theo lớp 0,75 — deposit 7 / 8 tốt, xước 16 / 26 còn nhầm sang mài mòn** (sửa Tin #2824: không so trực tiếp với macro-F1 0,699 EXP-138; "luôn gọi xước" = 0,76) — 25 ảnh anomaly LineVue, 267 box, học bỏ video đang gọi: vết Andy có box máy gọi đúng 23 / 34 (xước 16 / 26, nhầm sang mài mòn 8 · deposit 7 / 8) · crushed (ngoài 3 lớp) 18 vết máy gọi rải 3 lớp · nhãn Andy chuẩn Hydro không có mài mòn → chưa chấm lớp này. Script `scripts/goi_ten_box_gpt_rf.py`. **Thêm 4 cờ làm đầu vào phụ (Tin #2826): không cải thiện** — 343 box 0,699 → 0,684 · 34 vết +1 xước / +1 deposit (mẫu nhỏ) → giữ 17 chỉ tiêu (`scripts/goi_ten_them_co.py`). **Cờ đo theo box so vành (Tin #2827): không đạt** — k 1,5 không tách (0,24 ↔ 0,23), k ≥ 2,5 đảo chiều → giữ cờ cũ (`scripts/co_spec_theo_box.py`).

Hình: [runs/STAGE1/gpt_rf_spec/goi_ten_17ct.jpg](../../../../runs/STAGE1/gpt_rf_spec/goi_ten_17ct.jpg) — cách đọc: mỗi ảnh trái = Andy (lớp chuẩn Hydro), phải = box GPT + RF + tên máy gọi + độ tin (đỏ xước · tím deposit · cam mài mòn).

### SC-20261121-12 — `[QĐ 406 · Andy Tin #2820 / #2821 · T55]` **Vai technical spec giai đoạn 1: GỌI TÊN box là chính · gợi ý box (cờ) là phụ · A2 cho xước** — spec có hiệu quả: 17 chỉ tiêu Sổ V3 → bộ phân loại học từ nhãn Andy gọi tên 0,699 (EXP-138), hơn GPT ≈ +0,2 · 4 cờ `defect_spec` chỉ gắn cờ / thứ tự xem sau GPT + RF (box có cờ đúng 0,33 ↔ không cờ 0,16; không lọc — 22 / 53 vết chỉ có box không cờ) · A2 cờ chính xước (0,38). defect_spec v0.18 `vai_spec_qd406` · ALN-RPT-053 v1.5 §5d. Chưa quyết: nâng XN (0,54) · gộp Sổ V3 ↔ defect_spec.

Hình: [runs/STAGE1/gpt_rf_spec/hinh_10_mau_anomaly_ho_tro.jpg](../../../../runs/STAGE1/gpt_rf_spec/hinh_10_mau_anomaly_ho_tro.jpg) — cách đọc: cột (4) = box GPT + RF giữ nguyên, chữ đỏ = cờ spec; dòng cuối = tỉ lệ đúng box có cờ ↔ không cờ.

### SC-20261121-11 — `[Stage 0 thử GPT → RF → spec → SAM 3 · Andy Tin #2800–#2806 · 0 USD · chỉ LineVue]` **Luồng đầy đủ CHƯA ĐẠT — mắt xích hỏng là spec xếp hạng (bản thử).** 25 ảnh anomaly có nhãn Andy (13 pilot RF kiểm chéo + 12 Q4 warm start), 85 vết, IoU ≥ 0,3: chỉ GPT 23 · chỉ RF top-7 44 · **GPT + RF 53 (R 0,62)** · GPT + RF + spec 31 (spec cộng điểm box chạm ô sáng → chồng ở dải phản quang). 10 ảnh trong hình: thành phẩm cuối (mask SAM 3 từ box spec) bắt 13 / 43 vết so với GPT + RF 29 / 43. SAM 3 bám vết khi box chặt, tràn cả sợi khi box lỏng. Tốt nhất hiện tại: GPT + RF. Sửa: spec đo trên mask so vành nền của chính vết, chỉ cộng nhẹ / cờ, gộp box trùng. Script `scripts/hinh_gpt_rf_spec_10_mau.py`. **Cập nhật Tin #2807 (Andy: spec chỉ hỗ trợ, không phân loại):** chế độ `--ho-tro` giữ nguyên box GPT + RF, spec chỉ gắn cờ → 53 / 85 vết giữ nguyên · box có cờ spec đúng 38 / 115 (P 0,33) gấp đôi box không cờ 25 / 152 (0,16) → cờ spec hữu ích để người xem trước. Hình `hinh_10_mau_anomaly_ho_tro.jpg`.

Hình: [runs/STAGE1/gpt_rf_spec/hinh_10_mau_anomaly.jpg](../../../../runs/STAGE1/gpt_rf_spec/hinh_10_mau_anomaly.jpg) — cách đọc: mỗi ảnh 6 cột (Andy · GPT · GPT + RF · + spec · SAM 3 · thành phẩm); số dưới cột = vết Andy bắt / box đúng; bảng tổng cuối hình.

### SC-20261121-10 — `[Phiên 70 END · Andy Tin #2785]` **Tổng kết phiên 70** (Tin #2742–#2785, ~44): 4 QĐ (402–405) · 0 FID · 0 tư vấn · 0 CA mới (CA-062 mở) · 0 USD · chưa commit. CVAT 65 kéo về (Andy chấm 10 / 10 box) · spec xước phân vai + tắt nổi / lõm cáp B / C · 3 bộ thử 10 ảnh trước / sau Andy đánh giá (xước · mài mòn · deposit) · A2 → xước dài · NL → deposit lấm chấm · defect_spec v0.17 · RPT-053 v1.4 §5c. Backlog ALN-387 / 388 Done · ALN-390…392 mới. [SES-70](../../sessions/2026-11/ALN-SES-20261121-70.md).

Hình: [runs/STAGE1/ap_spec_xuoc/hinh_a2_toan_bo.jpg](../../../../runs/STAGE1/ap_spec_xuoc/hinh_a2_toan_bo.jpg) — cách đọc: 21 ảnh mẫu xước, trái gốc, phải box A2 (cam), viền cam = có vệt xước dài.

### SC-20261121-09 — `[QĐ 405 · Andy Tin #2783 / #2784 · T55]` **NL vào chẩn đoán vùng deposit lấm chấm + technical spec final v1.4** — Andy chấm hình NL 10 ảnh deposit: đúng deposit lấm chấm 6 / 10 · khối deposit NỔI to ở mép cáp (ảnh 3 / 8) NL không quét (mảng tối cũng không tách: 1,68–1,71 ↔ good p50 1,73) · ảnh 1 = overheat đang hình thành (giãn nở bề mặt) · ảnh 6 sót → **QĐ 405** defect_spec v0.17 `DEPOSIT.lam_cham_qd405` (vai phụ) · ALN-RPT-053 v1.4 §5c tổng hợp phiên 70 (QĐ 402–405 + kết quả chạy thử). Đề xuất chờ Andy: chỉ tiêu "phồng viền cáp" cho deposit khối nổi.

Hình: [runs/STAGE1/ap_spec_xuoc/hinh_deposit_nl_10.jpg](../../../../runs/STAGE1/ap_spec_xuoc/hinh_deposit_nl_10.jpg) — cách đọc: trái gốc, phải box NL xanh lá; đánh giá Andy ở cột `andy_danh_gia` của CSV cùng tên.

### SC-20261121-08 — `[QĐ 404 · Andy Tin #2765–#2782 · T55]` **Spec mài mòn / xước thử 10 ảnh → A2 vào tiêu chuẩn xước · NL / XN thử cho deposit quá nhiệt** — (a) mài mòn 10 ảnh thư mục lỗi (seed 2766, `hinh_mai_mon_10_mau.py`): đo được 8 / 10, k_v bắt 4 · sót 4 (k_v 1,1–3,8) · 2 ảnh _22 không có good → chưa đo; A1 / B tự động Andy đánh giá CHƯA CHÍNH XÁC, A4 (đếm ô B) bỏ khỏi kết luận. (b) A2 (`ABRASION.vet_mep_soi_bong`) — Andy xác nhận ô A2 ảnh 1 / 4 / 6 = xước dài; 21 ảnh mẫu xước (Srcatch + Y143 t62, chỉ A2): bắt 9 / 18 · đạt 0 / 2 → **QĐ 404** `LONG_SCRATCH.vet_sang_manh_lien` (phụ). (c) NL / XN → `DEPOSIT.thu_tu_xuoc_qd404` THỬ: deposit 59 / 230 (26 %) ↔ good cùng video 4 / 280 (NL cả ảnh ≥ 2,0) · XN 44 / 230 ↔ 3 / 280 · chỉ video có good: 5 / 65 (lệch miền — 165 ảnh deposit ở video không có good) · 10 ảnh Deposit box NL 9 / 10, box nằm trên chuỗi chấm tối dọc sợi / vệt tối deposit (mắt). Defect_spec v0.16 + Sổ V3 sinh lại.

Hình: [runs/STAGE1/ap_spec_xuoc/hinh_a2_toan_bo.jpg](../../../../runs/STAGE1/ap_spec_xuoc/hinh_a2_toan_bo.jpg) · [hinh_deposit_nl_10.jpg](../../../../runs/STAGE1/ap_spec_xuoc/hinh_deposit_nl_10.jpg) · [k_mai_mon_video/hinh_10_mau.jpg](../../../../runs/STAGE1/k_mai_mon_video/hinh_10_mau.jpg) — cách đọc: trái ảnh gốc, phải máy; viền cam = có cờ, xanh lá = không.

### SC-20261121-07 — `[Andy Tin #2758 / #2759 · T55 · QĐ 399 / 401]` **10 ảnh bất kỳ qua technical spec mài mòn (A đang dùng + B tìm vết)** — `scripts/hinh_mai_mon_10_mau.py` (seed 2758, 5 ảnh thư mục lỗi Abrassion / Abrasion 3 + 5 good mài mòn cùng video, không _14 / vẽ mù; ngưỡng đọc defect_spec + machine_spec): kết luận máy khớp **9 / 10** (lỗi 4 / 5 — sót 1 ảnh _19 vệt trắng k_v −1,7 · good báo nhầm 0 / 5), **toàn bộ do A5 k_v (QĐ 401)**. Các chỉ tiêu khác ở bản tự động: B tìm vết z_canh + z_nham ≥ 1,0 theo ô (nền 8 good cùng video) gộp thành 1 vùng lớn mỗi ảnh, phủ 12–93 % (good 26–55 %) — không định vị được vết · A1 biên (đoạn sạch = đoạn L p90 thấp nhất) cờ 4 / 5 lỗi ↔ 4 / 5 good — không tách · A2 vệt mép bóng 2 / 5 lỗi ↔ 0 / 5 good · A4 lốm đốm không kích hoạt (ô gộp). A1 / A4 / B ở dạng ô là XẤP XỈ của spec gốc (đo trên vùng / box người).

Hình: [runs/STAGE1/k_mai_mon_video/hinh_10_mau.jpg](../../../../runs/STAGE1/k_mai_mon_video/hinh_10_mau.jpg) — cách đọc: trái ảnh gốc, phải máy; xanh dương B tìm vết · vàng A1 biên · hồng A2 mép bóng; viền phải đỏ / cam / xanh lá = không đạt / người xem / cho qua.

### SC-20261121-06 — `[QĐ 403 · Andy Tin #2751 / #2752 · T55]` **10 mẫu bất kỳ qua spec xước → tắt box nổi / lõm cấp ô trên cáp B / C** — `scripts/hinh_spec_xuoc_10_mau.py` (seed 2751, 5 anomaly + 5 good độc lập, ảnh cắt sát cáp + box máy): trước QĐ anomaly 3 / 5 · good báo nhầm 5 / 5 (box ô nổi / lõm trên rãnh sợi tối cáp B old_video; số cả ảnh 0,32–0,65 thấp) → Andy "đạt yêu cầu. đưa vào chuẩn" → defect_spec v0.15 `o_tat_tren_cap: [B, C]` → anomaly 3 / 5 · good 1 / 5 (mẫu 10 `X140F-0757` old_video_1 cáp C — vạch sáng cả ảnh 4,00; **Andy xác nhận GOOD, Tin #2754** → báo nhầm thật do vệt loang ô-xi hoá trên cáp C). Anomaly sót 2 / 5 (mẫu 3 nghi deposit, không phải xước).

Hình: [runs/STAGE1/ap_spec_xuoc/hinh_10_mau.jpg](../../../../runs/STAGE1/ap_spec_xuoc/hinh_10_mau.jpg) — cách đọc: hàng trên khách anomaly, dưới good; trái ảnh gốc, phải box máy (xanh lá nổi / lõm · hồng xước nặng tham khảo); khung xanh = khớp khách, đỏ = sót / báo nhầm.

### SC-20261121-05 — `[QĐ 402 · Andy Tin #2750 · ALN-387 / ALN-388 · T55]` **Phân vai tiêu chí xước + chạy lại spec có chuẩn hoá theo video** — CVAT task 65 Andy chấm 10 / 10 box: NỔI / LÕM 3 đúng (Y143-02 · 04 · 06, ảnh không đạt) · 3 sai (Y143-20 · 22, ảnh đạt) · XƯỚC NẶNG 2 đúng (02 · 06) · 2 sai (18, số cao hơn 25,3 ↔ 16) · cấp ảnh bắt 3 / 9 không đạt. → **QĐ 402** defect_spec v0.14 `vai`: CHÍNH gom lại ≥ 7,8 + gộp box + rời < 3 sợi · PHỤ vùng dày đặc + nổi / lõm · THAM KHẢO xước nặng. `ap_spec_xuoc.py` chạy lại (số thô khớp lần trước) + z theo good cùng video: **phát hiện tập độc lập lệch miền** — 158 / 170 good độc lập từ old_video_1–4 (không anomaly, không nền), anomaly từ inspection_*; chiều 'ngược' của xước nặng / nổi lõm ở SC-20261120-42 do old_video (trung vị o_pxs 15,4 ↔ good inspection 9,1), không phải spec đảo chiều. Cùng video (147 ảnh có nền, chỉ 9 good): AUC z vạch sáng 0,87 · ô vạch sáng 0,87 · chấm tối 0,92 · % vạch sáng 0,75; z ≥ 2 bắt 15–35 % anomaly, good 0 / 9 (quá ít để đo báo nhầm). Test `tests/test_ap_spec_xuoc.py` (+2).

Hình: không — số trong `runs/STAGE1/ap_spec_xuoc/tom_tat.json` (`doc_lap_video` · `doc_lap_z_theo_video`) · `runs/STAGE1/ap_spec_xuoc/cvat_spec_xuoc.json`.

### SC-20261121-04 — `[Phiên 69 END · Andy Tin #2740]` **Tổng kết phiên 69** (Tin #2710–#2740, ~31 tin): 1 QĐ (401) · 0 FID · 0 tư vấn · CA-062 mở · 0 USD · chưa commit. Báo cáo từng defect (notebook ALN-384) · chạy thử spec xước (3 chỉ tiêu pixel không giữ trên 409 ảnh độc lập) + CVAT 65 · Abrasion 3 → QĐ 401 k mài mòn theo video (4 / 6) · z_canh / z_nham AUC 0,877 / 0,874 → machine_spec · chỉ 6 / 20 dạng có code ra quyết định. Test 1.662 xanh (đủ, gồm T4c). Việc mới ALN-386…389. [SES-69](../../sessions/2026-11/ALN-SES-20261121-69.md).

Hình: [figs/SC-20261121-02_QD401_K_MAI_MON/hinh_don_gian.jpg](figs/SC-20261121-02_QD401_K_MAI_MON/hinh_don_gian.jpg) — cách đọc: 4 hàng bắt đúng / người xem / bỏ sót / báo nhầm, mài mòn theo QĐ 401.

### SC-20261121-03 — `[CA-062 · Andy Tin #2737]` **Nền good cho Abrasion 3 + sai sót dùng video Gold vẽ mù _14** — `good/Abrassion` = 82 ảnh inspection_04 (đã là nền bộ Abrassion). Bổ sung nền (`scripts/bo_sung_nen_mai_mon.py`): _09 dải cáp dò màu lệch (309 ↔ 178 px) → loại · **_14 là video Gold vẽ mù (G14V1 / GE20) → KHÔNG được hiệu chỉnh → loại (CA-062)** · _20 / _22 không có ảnh good. `kiem_k_mai_mon_theo_video.py` thêm `anh_ve_mu()` lọc lô vẽ mù; 2 hình xuất lại 0 ảnh vẽ mù. Kết quả QĐ 401 giữ nguyên; Abrasion 3 còn 13 / 29 ảnh thiếu nền (5 ảnh thư mục thuộc lô vẽ mù, không tính).

Hình: [figs/SC-20261121-02_QD401_K_MAI_MON/](figs/SC-20261121-02_QD401_K_MAI_MON/) (bản không _14) · [figs/SC-20261120-43_ABRASION3/](figs/SC-20261120-43_ABRASION3/) (xuất lại).

### SC-20261121-02 — `[QĐ 401 · Andy Tin #2736 · T55]` **Mài mòn không đạt = k chuẩn hoá theo good cùng video, 2 mức 4 / 6** — defect_spec v0.13 ABRASION `nang_theo_video_qd401` (thay k ≥ 2,5 cố định, giữ lịch sử `thay_boi`) + Sổ V3 sinh lại · `scripts/kiem_k_mai_mon_theo_video.py` (ngưỡng đọc từ spec). Kết quả: Abrassion lỗi 17 → không đạt 6 · người xem 4 · cho qua 7 | good 82 → 3 · 5 · 74 · Abrasion 3 lỗi 34 → 8 · 1 · 7 + 18 thiếu good cùng video (người xem) | good 77 → 0 · 3 · 74. Mắt (tấm minh hoạ): bắt đúng = mòn xơ nhiều vạch tối vụn (inspection_04) · SÓT = mảng sáng trắng mài bóng (inspection_19, k âm — k không đo mảng sáng) · good bị cờ = mài mòn good inspection_04 cùng kiểu vạch vụn · vạch tối đo gồm cả rãnh giữa sợi (chuẩn hoá theo video bù phần này).

Hình: [figs/SC-20261121-02_QD401_K_MAI_MON/](figs/SC-20261121-02_QD401_K_MAI_MON/) — cách đọc: hàng 1 bắt đúng · 2 người xem · 3 sót · 4 good bị cờ; đỏ = vạch tối mảnh, vàng = ô vạch sáng dày nhất, viền = mức máy.

### SC-20261121-01 — `[Andy Tin #2731 / #2732 · T55 · ALN-278]` **Đo lại `ABRASION.z_canh` / `z_nham` (EXP-095) trên nhãn hiện hành + ghi ngưỡng z ≥ 1,0 vào machine_spec** — `scripts/do_lai_z_abrasion.py` (thước EXP-095 `do_khung`): 50 vết ABRASION Andy giữ (OP04 18 · X141 18 · X113V1 13; 12 video; không GE20 vẽ mù; X113V2 + 6 khung không mask). Vết ↔ nền cùng khung: **z_canh AUC 0,877 · z_nham 0,874** (EXP-095 cũ 0,929 / 0,90) · lỗi 0,91 / 0,90 · z ≥ 1,0 → bắt 74 % / 80 % · nền vượt 21 % / 20 %. **Lỗi ↔ chấp nhận KHÔNG tách (0,56)** → dùng TÌM VẾT / đề xuất box, không kết luận. machine_spec `nguong_z: 1.0` (TẠM, chi_gan_co) + Sổ V3 sinh lại. Sai sót ghi nhận: phiên 68 không tra machine_spec trước khi khảo sát mài mòn (CA-053). Test `tests/test_do_lai_z_abrasion.py` (4).

Hình: — chưa có · số: `runs/STAGE1/do_lai_z_abrasion/tom_tat.json`.

### SC-20261120-43 — `[Andy Tin #2733 · T55 · QĐ 399]` **Khảo sát `anomaly/Abrasion 3` (34 ảnh, 6 video) = kiểm độc lập đầu tiên ngưỡng mài mòn** — `CUNG_MASK=1 scripts/khao_sat_mau_andy.py "anomaly/Abrasion 3"` (good cùng video chỉ có ở inspection_04 / _19). **k ≥ 2,5 (hằng số cố định từ inspection_04, QĐ 399) KHÔNG chuyển video:** bắt 3 / 34 (chỉ 3 ảnh inspection_04; _19 / _22 / _14 k âm) · good 0 / 77. **k chuẩn hoá theo good CÙNG VIDEO** (như deposit; `scripts/kiem_k_mai_mon_theo_video.py`): AUC 0,898 · k_v ≥ 4 → 9 / 16 · good 3 / 77. Mắt: Abrasion 3 = mảng sáng trắng mài bóng (_19) · mòn nặng có rãnh tối (_22) — khác dạng `Abrassion` (vạch rối). → đề xuất đổi k mài mòn sang chuẩn hoá theo video.

Hình: [figs/SC-20261120-43_ABRASION3/](figs/SC-20261120-43_ABRASION3/) — cách đọc: 2 ảnh / video 04 · 19 · 22 · 14, cắt giữa cáp.

### SC-20261120-42 — `[Andy Tin #2721–#2723 · T55 · QĐ 400]` **Chạy thử technical spec xước** — `scripts/ap_spec_xuoc.py` (ngưỡng đọc từ defect_spec v0.12) trên 917 ảnh LineVue có mask SAM: tập ĐỘC LẬP (409 ảnh chưa dùng đặt ngưỡng) **không phân biệt good / anomaly khách** — dày đặc 29 / 239 anomaly ↔ 6 / 170 good · xước nặng 8 / 239 ↔ 16 / 170 · nổi / lõm 8 / 239 ↔ 13 / 170 (GT = thư mục khách, khác chuẩn). Y143 12 ảnh: cờ cả ảnh chỉ 1 / 10 ảnh Andy KHÔNG ĐẠT (Y143-02 dày đặc) — lỗi Y143 là xước dài (luật gom lại box 11 / 11). **CVAT task 65** (project 26, `scripts/cvat_spec_xuoc.py`): 12 ảnh = task 62 + box Andy + box vùng spec (dày đặc · xước nặng · nổi / lõm) → Andy đánh giá đúng / sai. Test `tests/test_ap_spec_xuoc.py` (3).

Hình: — chưa có (xem trực tiếp CVAT http://localhost:8080/tasks/65/jobs/65) · số: `runs/STAGE1/ap_spec_xuoc/tom_tat.json`.

### SC-20261120-41 — `[Andy Tin #2714 · ALN-384 · T55]` **Báo cáo TỪNG DEFECT** — notebook [bao_cao_nhom_loi_phien68.ipynb](../../../../notebooks/bao_cao_nhom_loi_phien68.ipynb) dựng lại theo lớp (Xước · Mài mòn · Deposit · Chảy tràn · Crush + cờ bề mặt — 20 dạng): mỗi dạng = mắt thấy (đã xem lại ảnh) · tiêu chí · ngưỡng · kết quả · **technical spec có chưa · code nào áp** (máy kiểm). Kết quả: 18 / 20 dạng có ngưỡng trong `defect_spec.yaml` v0.12 (crush không có · xước dọc trống) · **chỉ 6 / 20 có code ra quyết định** (`luat_anh.py` · `chan_doan_keo.py`) và đọc YAML lẻ, chưa đọc technical spec (ALN-377). Xem lại dữ liệu: mask 2 ảnh nổi / lõm nghi vấn đúng trên cáp · good inspection_29 có chuỗi chấm tối thật · good deposit có vệt dơ mờ (deposit nhẹ sót, ALN-380).

Hình: [figs/SC-20261120-41_ALN384_TUNG_DEFECT/](figs/SC-20261120-41_ALN384_TUNG_DEFECT/) — cách đọc: `lop_<LỚP>.csv` = bảng từng lớp (cột technical spec · code áp); PNG = phân bố mẫu Andy (cam) ↔ good (xanh), vạch đứt = ngưỡng.

### SC-20261120-40 — `[Andy Tin #2711 · ALN-384 · T55 / T53]` **Notebook báo cáo theo nhóm lỗi phiên 68** — [notebooks/bao_cao_nhom_loi_phien68.ipynb](../../../../notebooks/bao_cao_nhom_loi_phien68.ipynb) (IPO × 5M, 11 nhóm = 7 good + 4 anomaly + ô Y143 CVAT). Tính lại từ số đo đã lưu (0 USD, kiểm sha 778 ảnh DS-003 khớp): **khớp mọi số RPT-057** · tách tốt nổi / lõm (AUC 0,996) · vùng dày đặc (0,970) · xước anomaly (0,948) · deposit (0,92) · tách vừa mài mòn anomaly · chưa tách xước dọc · crush ↔ nổi / lõm. GT tự chứng → chưa kiểm độc lập (ALN-375). Andy đang thêm mẫu anomaly (`Abrasion 3` · `Deposit 2/3` · `Bent strand`) — chưa đo.

Hình: [figs/SC-20261120-40_ALN384_NOTEBOOK_NHOM_LOI/](figs/SC-20261120-40_ALN384_NOTEBOOK_NHOM_LOI/) — cách đọc: cam = mẫu Andy, xanh = good cùng video, vạch đứt = ngưỡng defect_spec v0.12; `bang_dieu_khien.csv` = bảng 11 nhóm.

### SC-20261120-39 — `[Andy Tin #2707 · báo cáo bàn giao]` **ALN-RPT-057 v1.0** — bàn giao phiên 68: 18 khảo sát (bảng) · QĐ 396–400 · code + test · CVAT 62 / 63 / 64 · kết quả ở đâu · **bảng chỉ tiêu → hàm → khoá technical spec (defect_spec v0.12) → ngưỡng → vai trò khi apply** · thử tiếp ALN-375 … 385 · quyết định chờ Andy · rủi ro. [Báo cáo](../../reports/ALN-RPT-057_20261120_BAN_GIAO_PHIEN68_DAC_TINH_KY_THUAT_THEO_NHOM_LOI/README.md).

Hình: [figs/SC-20261120-38_PHIEN68_END/](figs/SC-20261120-38_PHIEN68_END/) — cách đọc: AUC đặc tính tốt nhất theo nhóm lỗi (dùng chung với mục tổng kết).

![AUC theo nhóm lỗi](figs/SC-20261120-38_PHIEN68_END/auc_nhom_loi.png)

### SC-20261120-38 — `[PHIÊN 68 END · SES-68]` Tổng kết: 53 tin (#2649–#2701) · **5 QĐ (396–400)** · 0 FID · 0 tư vấn · 0 CA mới · 0 USD · review CVAT Y143 + 7 nhóm mẫu good + 4 nhóm anomaly → luật cấp ảnh v0.5 (khớp 11 / 11 box người) + ngưỡng theo nhóm lỗi vào technical spec (defect_spec v0.6 → v0.12 · ALN-RPT-053 v1.3 §5b · ALN-RPT-055 v2.15) · CVAT 63 / 64 OP02 / OP03 chờ Andy (ALN-375) · backlog ALN-374…384 · ~20 script + 10 YAML mới · test 1.654 xanh (đủ, gồm T4c) · chưa commit / push. Bias audit: check_docs mới + Waiting Andy tăng 2 lần liền. Chi tiết: [ALN-SES-20261120-68](../../sessions/2026-11/ALN-SES-20261120-68.md).

Hình: [figs/SC-20261120-38_PHIEN68_END/](figs/SC-20261120-38_PHIEN68_END/) — cách đọc: mỗi thanh = AUC đặc tính tách tốt nhất của một nhóm lỗi (mẫu Andy ↔ good cùng video); xanh ≥ 0,9 tách tốt · cam 0,8–0,9 · đỏ < 0,8 chưa dùng được; mọi số TẠM.

![AUC theo nhóm lỗi](figs/SC-20261120-38_PHIEN68_END/auc_nhom_loi.png)

### SC-20261120-37 — `[Andy Tin #2698 "ghi vào báo cáo technical spec ngay"]` ALN-RPT-053 v1.3 §5b: bảng ngưỡng theo lớp (LONG_SCRATCH QĐ 400 · ABRASION QĐ 399 · DEPOSIT · WELDED chảy tràn · cờ OTHER) + trạng thái chắc / tạm / chưa · §6 · §7 QĐ 396–400 · §8. defect_spec v0.12 thêm DEPOSIT `dac_tinh_khao_sat_phien68` · Sổ V3 sinh lại.

### SC-20261120-36 — `[T55 · Andy Tin #2697 · Welded LineVue — chảy tràn]` 2 ảnh `anomaly/Welded` (inspection_49): vùng kim loại chảy lan mặt cáp = nứt tối mảnh 24–27,5 % (×2,5–6) · nhám 6,1–6,8 (×2,5) · vân phá coh 0,91 · hướng nứt rối. Ngưỡng TẠM (ô 160 × 460) → 3 / 3 · good 6 / 390 · deposit nặng 0 / 108; ghi defect_spec v0.11 WELDED_STRAND `dac_tinh_linevue_chay_tran` + Sổ sinh lại. Lớp CHỜ ANDY: QĐ 220 / 258 d coi chảy tràn chưa đứt = deposit nặng. `scripts/vung_chay.py`.

### SC-20261120-35 — `[T55 · Andy Tin #2696 · deposit anomaly — 240 ảnh]` So trong video có good (65 ↔ 280), cùng mask: deposit = **tối hơn (L\* p10, AUC 0,874) + ô vạch sáng dày (0,866) + vân bị phá (0,842)**; điểm kết hợp chuẩn hoá theo good cùng video **AUC 0,920** — k ≥ 4: 49 / 65 · good 12 / 280. Deposit nhẹ (vệt dơ tối mờ nhỏ) điểm thấp → cần đặc tính mảng mờ cục bộ (ALN-380). 175 ảnh chưa có good cùng video. `configs/deposit_v0.yaml` · `khao_sat_mau_andy.py` thêm đặc tính deposit + CUNG_MASK + ảnh khác cỡ. RPT-055 v2.14.

### SC-20261120-34 — `[QĐ 400 · Andy Tin #2695 "scratch đã có ngưỡng rồi. bổ sung ngay vào technical spec"]` **QĐ 400: ngưỡng xước vào defect_spec v0.10 (LONG_SCRATCH `nguong_chot_qd400`, máy đọc) + Sổ đặc tính sinh lại** — gộp ≤ 0,5 sợi · rời < 3 sợi chấp nhận · gom lại ≥ 7,8 không đạt (box đã lọc) · dày đặc ≥ 3,85 / ô 7,5 · nổi / lõm chấm tối ≥ 2,0 · dọc trục chưa ngưỡng pixel · nặng ô vạch sáng ≥ 16 % → người xem. TẠM tới ALN-375. RPT-055 v2.13 §12.6. Nguồn `docs/records/source/20261120_andy_aln_qd400_chot_nguong_scratch.md`.

### SC-20261120-33 — `[T55 · Andy Tin #2694 · xước ANOMALY]` 10 ảnh `anomaly/Srcatch` ↔ mài mòn good cùng video (82) + mài mòn anomaly (17): xước anomaly = **búi vạch sáng mảnh rối tập trung** — % pixel vạch sáng ô dày nhất 18,7 ↔ 9,9 good / 12,3 mài mòn anomaly (AUC 0,95 / 0,90), vân bị phá (coh 0,923). Ngưỡng TẠM ≥ 16 % → 7 / 10 · mài mòn anomaly 2 / 17 · good 0 / 82 (`luat_anh_xuoc_v0.yaml` xuoc_anomaly). n = 10. RPT-055 v2.12 §12.4.

### SC-20261120-32 — `[QĐ 399 · Andy Tin #2693 "abrasion chốt lại ngưỡng ghi vào technical spec"]` **QĐ 399: ngưỡng mài mòn vào defect_spec v0.9 (ABRASION `nguong_chot_qd399`, máy đọc) + Sổ đặc tính sinh lại** — loại trừ biên sáng do ánh sáng · biên nhẹ (L\* p90 +5 · vạch ×1,1 so đoạn sạch) · vệt mài bóng nhẹ · vùng nhẹ coh ≥ 0,94 · lốm đốm ≥ 4 không đạt · nặng k ≥ 2,5 → người xem (AUC 0,82). TẠM tới ALN-375. RPT-055 v2.11 §12.5. Nguồn `docs/records/source/20261120_andy_aln_qd399_chot_nguong_abrasion.md`.

### SC-20261120-31 — `[T55 · Andy Tin #2691 · mài mòn ANOMALY ↔ GOOD]` 17 ảnh `anomaly/Abrassion` ↔ 82 `good/Abrassion` (cùng inspection_04, cùng mask): mài mòn không đạt = vạch tối mảnh nhiều hơn (5,2 ↔ 3,9, AUC 0,79) · ô vạch sáng dày (0,76) · vân bị phá (coh 0,937 ↔ 0,950) · mòn LAN VÀO GIỮA cáp (tỉ số biên ÷ giữa thấp hơn) · kết hợp AUC 0,82 (k ≥ 2,5: 11 / 17 · good 9 / 82). Tạm — tách vừa. RPT-055 v2.10 §12.4.

### SC-20261120-30 — `[T55 · Andy Tin #2687 · crush nhỏ hiếm + lưu danh sách mẫu]` 4 ảnh `Crush` (inspection_19 good): cùng họ đặc tính với xước nổi / lõm nhỏ (chấm tối 4,7 ↔ 0,6, cặp sáng–tối, vân bị phá) — 4 / 4 vượt ngưỡng chấm tối ≥ 2,0; KHÔNG tách được với xước nổi / lõm bằng số (crush vết ít / nhỏ hơn); mắt: lõm lưỡi liềm viền sáng → cần thước hình dạng. Các thư mục mẫu Andy không còn trong `data/raw/linevue/` → lưu danh sách 7 nhóm (366 ảnh, bản sao good/) `configs/mau_andy_v0.yaml` + `scripts/mau_andy.py`; 9 script khảo sát chuyển sang đọc danh sách — chạy lại ra đúng số cũ.

### SC-20261120-29 — `[T55 · Andy Tin #2686 · xước nổi / lõm nhỏ lấm chấm]` 34 ảnh `Suoc noi gan` ↔ 139 good cùng video: **tách gần tuyệt đối** — chấm tối nhỏ 6,8 ↔ 0,5 / sợi² (AUC 0,996), chấm sáng, cặp sáng–tối (bóng đổ gồ / lõm), vân sợi bị phá (coh 0,94 ↔ 0,98) đều ≥ 0,99, kể cả trong từng video và chỉ ảnh mask SAM. Ngưỡng TẠM chấm tối ≥ 2,0 / sợi² → 34 / 34 · R 2 / 139 (2 ảnh R nhìn cùng dạng). `configs/suoc_noi_gan_v0.yaml` · `scripts/khao_sat_mau_andy.py` (dùng chung cho thư mục mẫu). Nguồn `docs/records/source/20261120_andy_aln_suoc_noi_gan.md`.

### SC-20261120-28 — `[T55 · Andy Tin #2683–#2685 · mài mòn biên phải — so trong cùng ảnh]` Andy khoanh 4 ảnh `Abrassion` (7 vùng biên phải). So với đoạn biên không khoanh CÙNG ảnh (khử ánh sáng): nhất quán 4 / 4 = **vạch sáng mảnh ×1,1–2,3** + **L\* p90 +6…+12**; rãnh tối mảnh / vân mịn dọc trục / cường độ vân 3 / 4. Mắt: sọc xơ mảnh dọc trục cắt ngang sợi ở mép. `scripts/do_mai_mon_bien.py`. Chưa ngưỡng (4 ảnh, đối chứng ngắn).

### SC-20261120-27 — `[T55 · Andy Tin #2682 · mài mòn hai biên — 82 ảnh]` `Abrassion` (inspection_04 good): biên trái sáng +36 L\* nhưng good cùng video cũng +39 → do ánh sáng, không phải mài mòn. Tín hiệu: vạch / vảy sáng mảnh ở biên 3,1–4,0 / sợi² ↔ video khác 2,0–2,4 (AUC 0,79–0,81) nhưng ↔ cùng video chỉ 0,67–0,70 (9 ảnh) → lẫn đặc điểm video, CHƯA đặt ngưỡng; cần đối chứng trong cùng ảnh (box mài mòn ↔ biên không mài mòn) hoặc good sạch cùng video. Nguồn `docs/records/source/20261120_andy_aln_abrasion_hai_bien.md`.

### SC-20261120-26 — `[T55 · Andy Tin #2681 · xước dọc case 2 — 24 ảnh]` 3 lượt đo (pixel · Hough đoạn gần đứng · luật gom lại trên box RF): **không đặc tính nào tách** V ↔ good (AUC ≤ 0,72; sợi xoắn lệch đứng chỉ ~12° nên vạch dọc gần trùng rãnh). **Phát hiện chính:** luật gom lại ≥ 7,8 sợi trên box RF THÔ vượt ở 84 % ảnh good video khác + 100 % good inspection_40 → ngưỡng đúng trên box người sửa nhưng box máy thô gồm mép / rãnh sợi; chỉnh số không cứu → cần lọc box trước khi gom. Giữ 7,8 (ghi `luat_anh_xuoc_v0.yaml` kiem_tren_box_rf_tho). Nguồn `docs/records/source/20261120_andy_aln_suoc_doc_case2_toan_bo.md`.

### SC-20261120-25 — `[QĐ 398 · Andy Tin #2677 "lưu vào. làm tiếp phân tích"]` **QĐ 398: ngưỡng vùng dày đặc (vạch sáng mảnh ≥ 3,85 / sợi²) vào defect_spec v0.8** (ghi nhận `day_dac`, không phải luật không đạt). Phân tích tiếp: đủ 22 ảnh (5 mask dự phòng) AUC 0,970 · bắt 20 / 22 · R 4 / 73. Định vị theo cửa sổ (`scripts/dinh_vi_vung_day_dac.py`): T 7,5 chặt (R 5 / 73, sót OP03-04) · T 6,0 nhạy (V 22 / 22, R 23 / 73). Vùng không phân biệt: ảnh 3,6–3,9 · ô 6–7,5 / sợi² — OP03-04 nằm đúng đó. Nguồn `docs/records/source/20261120_andy_aln_qd398_luu_nguong_vung_day_dac.md`.

### SC-20261120-24 — `[T55 · Andy Tin #2676 · vùng xước li ti dày đặc]` 22 ảnh Andy chỉ (`Vung day dac`, inspection_05 good) ↔ 73 ảnh good cùng video: **đặc tính nổi bật nhất = mật độ VẠCH SÁNG MẢNH, AUC 0,968 (KTC 0,93–0,995)** — V 4,5 ↔ R 2,7 / sợi²; vạch tối 0,913; độ sáng / đồng hướng / chấm tròn KHÔNG tách. Ngưỡng TẠM ≥ 3,85 / sợi² (15 / 17 · R 4 / 73) `configs/vung_day_dac_v0.yaml`. Khép EXP-072 (14/11 không ra ngưỡng do đo vết tối). Giới hạn: 1 video, 5 ảnh thiếu mask SAM.

### SC-20261120-23 — `[QĐ 397 · Andy Tin #2675 "đồng ý và bổ sung #2674"]` **QĐ 397: gom box RF điểm thấp thành box vùng** (`scripts/gom_vung.py` · `configs/gom_vung_v0.yaml` v0.2 + 3 test): điểm ≥ 0,04 · chồng ≥ 3 box · không trùng box hiện → box vùng UNCERTAIN; giữ top-7 QĐ 311. Thử 40 ảnh OP02 / OP03: ngưỡng 0,05 → 61 vùng, sót vùng 6 OP03-04 · **0,04 → 74 vùng (1,9 / ảnh), lấy lại đủ vùng 2 / 6 / 7** · 0,03 → 84. Đã thêm 37 + 37 box vùng lên CVAT task 63 / 64. Bổ sung tiêu chuẩn #2674 vào defect_spec v0.7 (xước rời < 3 sợi chấp nhận · vùng dày đặc đo vạch sáng mảnh · mài mòn vùng vân còn = nhẹ). Nguồn `docs/records/source/20261120_andy_aln_qd397_gom_vung_bo_sung_2674.md`.

### SC-20261120-22 — `[T55 · Andy Tin #2674 · OP03-04 vùng dày đặc + mài mòn bị sót]` Xước nhẹ dạng đốm (box 1 + vùng 2) = vùng dày đặc: vạch sáng mảnh 5,0–6,4 / sợi² ↔ mặt cáp 2,3 (×2–3), nhám ×1,7–2,2. Vùng 6 / 7 mài mòn: L\* p90 80–85 ↔ 56, nhám ×2, coh 0,97–0,98 (nhẹ). **Máy sót vì top-7:** RF có box ở cả 3 vùng (điểm 0,05–0,12, hạng 10 / 11 / 33) nhưng `top_k: 7` (QĐ 311) chỉ hiện 7 box. EXP-072 (14/11) không ra ngưỡng vùng dày đặc vì đo vết TỐI — vạch li ti là vết SÁNG mảnh; thước vạch sáng mới tách được trên ảnh này (1 ảnh, chưa ngưỡng). Box 3 / 4 / 5 < 3 sợi chấp nhận.

### SC-20261120-21 — `[T55 · Andy Tin #2672 / #2673 · ngưỡng vệt mài bóng]` Box 1 Y143-24 = mép sợi mài BÓNG: vệt mảnh 5 px (½ ánh phản xạ thường), tương phản 36 (×2), liền 81 %, vảy sáng ×1,8. Khảo sát 98 ảnh cáp lớn (2.366 ô): box 1 hạng 100 % tương phản · 97 % liền · 1 % bề rộng → **ngưỡng TẠM tương phản ≥ 30 · liền ≥ 0,6 · rộng ≤ 8 px** → 5 / 98 ảnh, 9 / 9 ô đúng dạng bằng mắt. Mức nhẹ (Andy + James đạt) — cờ thông tin. `configs/be_mat_cap_v0.yaml` v0.2 · `scripts/vet_mai_bong.py`.

### SC-20261120-20 — `[T55 · Andy Tin #2671 · cáp lớn xu hướng]` 127 ảnh `Big cable` (good, old_video 2 / 3 / 4; James + Andy đạt): chấm tối ở **biên trái ×2,3** so giữa (5,9 ↔ 2,5 / sợi²) · biên phải ×1,3 · **50 % chấm tối nằm trong khe** (ngẫu nhiên 25 %) → khớp nhận xét Andy 'mốc ở biên / khe' · **biên trái sáng hơn giữa +23,6 L\* trên 84 % hàng, biên phải không** — cả 3 video, một phía → do hướng sáng / góc chụp, không phải lỗi. Box 1 Y143-24: vệt sáng mảnh tương phản 31,5 ↔ sợi thường 19–23 (×1,4–1,6) → mài mòn nhẹ. ⚠️ Lệch: CVAT Y143-24 `khong_dat` ↔ Andy nay ĐẠT → luật v0.5 sai Y143-24 (gom 8,4 sợi). Dò cáp sai 27 / 127 (nền xám). Nguồn `docs/records/source/20261120_andy_aln_cap_lon_cham_mai_mon_canh.md`.

### SC-20261120-19 — `[QĐ 396 · Andy Tin #2670 "đồng ý rà cập nhật tiêu chuẩn và đề xuất ở trên. rồi làm tiếp"]` **QĐ 396: tiêu chuẩn cấp ảnh v0.5 (TẠM) + cờ người xem** — gom lại ≥ 7,8 sợi · mài mòn ≥ 4 đốm · deposit ≥ 3 sợi² → không đạt; gộp box khe ≤ 0,5 sợi; keo + sợi biến màu / rỗ (cáp C) → người xem. Làm: `configs/ref018_v3/defect_spec.yaml` v0.6 (muc_anh LONG_SCRATCH / ABRASION / DEPOSIT + co_nguoi_xem; ghi keo cao su: tối đi, VÂN CÒN — khác dòng 'keo che vân' của băng keo 258 e (giữ nguyên dòng cũ)) · Sổ đặc tính sinh lại · `luat_anh.py` thêm cờ bề mặt (Y143-18 → người xem) · `cvat_luat_anh.py cap_nhat`: thẻ CVAT task 63 / 64 lên v0.5 (40 ảnh chưa xác nhận) — OP02 không đạt 15 · đạt 4 · người xem 1 · OP03 không đạt 16 · đạt 3 · người xem 1. Nguồn `docs/records/source/20261120_andy_aln_qd396_tieu_chuan_cap_anh_v05.md`.

### SC-20261120-18 — `[T55 · Andy Tin #2665–#2669 · cáp nhỏ bề mặt cũ]` Y143-18 (cáp nhỏ, old_video_1, James: good): Andy thấy rỗ hoá bề mặt cũ + 1 sợi biến màu. Khảo sát 73 ảnh Andy chỉ (`Little cable`, không quét toàn kho theo Andy Tin #2666): **sợi nâu Y143-18 hạng 97 %** (ΔE 27 so mặt cáp, a\* +3,8 / b\* +17,6) · rỗ Y143-18 chỉ trung vị; rỗ rõ 3 ảnh (13,6–17,7 / sợi² ↔ p90 5,3). Ngưỡng TẠM `configs/be_mat_cap_v0.yaml` (sợi biến màu ≥ 0,10 · rỗ ≥ 9) → cờ người xem. `scripts/khao_sat_mau_soi.py` sửa dò cáp (dải gần giữa ảnh). Giới hạn: nền bê tông dò cáp sai (2 ảnh). `Little cable` = 73 bản sao `good/` chưa đăng ký (data_table thừa 73). Nguồn `docs/records/source/20261120_andy_aln_cap_nho_soi_bien_mau_ro.md`.

### SC-20261120-17 — `[T55 · Andy Tin #2663 · case 6]` Andy: áp luật thì Y143-12 / 14 / 16 (cả 3 thư mục good) KHÔNG ĐẠT. v0.4 sai Y143-16 (gom lại 7,4 < 7,8 sợi) — xước nối tiếp deposit cùng sợi → **luật v0.5: chuỗi tính cả deposit cùng đường** → 9,2 sợi. **Khớp Andy 11 / 11 trên box Andy · 9 / 11 trên box máy** (lệch Y143-20 / 22 cáp B do box máy thừa). Rút từ chính 11 ảnh — chưa độc lập; OP02 / OP03 đề xuất v0.5: không đạt 31 / 40. Nguồn `docs/records/source/20261120_andy_aln_case6_y143_12_14_16.md` · RPT-055 v2.7.

### SC-20261120-16 — `[T55 · Andy Tin #2662 · case 5 mài mòn lốm đốm]` Y143-10 (thư mục good của khách) — Andy: không đạt — xước nhỏ 4 + mài mòn lốm đốm 4 (đốm 8 máy sót: sáng +8,1 L\*, nhám 5,06). Luật cấp ảnh v0.4: mài mòn ≥ 4 đốm → không đạt (+ test). Y143: 10 / 11 không đổi; OP02 / OP03 đề xuất đổi 1 ảnh (OP03-15 đạt → không đạt). Nguồn `docs/records/source/20261120_andy_aln_mai_mon_lom_dom_y143_10.md` · RPT-055 v2.6.

### SC-20261120-15 — `[T53 / T55 · Andy Tin #2661 · lô OP02 / OP03 kết luận máy điền sẵn]` `scripts/cvat_luat_anh.py`: CVAT task 63 (OP02) · 64 (OP03), 40 ảnh, box xước gộp 0,5 sợi (262 → 186), thẻ kết luận luật v0.3 điền sẵn + lý do. Đề xuất: không đạt 28 · đạt 10 · người xem 2 — trong khi 40 / 40 ảnh ở thư mục **good** của khách → chờ Andy xác nhận để tách 'box máy thừa' ↔ 'chuẩn Andy chặt hơn khách'. RPT-055 v2.5 §11.5.

### SC-20261120-14 — `[T55 · Andy Tin #2660 · luật cấp ảnh v0.3]` Gom 4 case Andy (keo · gộp 0,5 sợi · deposit theo xoắn · xước gom lại > 1/2 ảnh) thành luật cấp ảnh — `scripts/luat_anh.py` + `configs/luat_anh_xuoc_v0.yaml` v0.3 + 6 test. **Khớp Andy 10 / 11 trên box Andy đã sửa · 8 / 11 trên box máy gốc** (lệch: Y143-16 sát ngưỡng 7,4 / 7,8 sợi · cáp B 20 / 22 box máy thừa cộng dồn). Gộp 0,5 sợi áp đúng → Y143-04 trái 2 · phải 3 box (= ý Andy; T66 chốt Andy đúng). Rút từ chính 11 ảnh → chưa độc lập; kế: áp làm đề xuất trên lô OP02 / OP03. Báo cáo ALN-RPT-055 v2.4 §11.

### SC-20261120-13 — `[T55 · Andy Tin #2659 · luật xước cấp ảnh]` Y143-08: 1 đường xước thẳng 0,41 × 14,76 sợi (95 % chiều cao ảnh) → KHÔNG ĐẠT; chấm đen 0,61 × 1,63 sợi chấp nhận. Andy đặt luật: (a) box xước nhỏ rải rác chấp nhận, gom thành chuỗi > 1/2 chiều cao / ngang ảnh = lỗi · (b) khe > 0,5 sợi = 2 box. Tham số TẠM `configs/luat_anh_xuoc_v0.yaml`. Kiểm trên 12 ảnh (box Andy đã sửa): luật chuỗi giải thích 4 / 9 không đạt (04 · 08 · 12 · 14) + deposit 1 (06, 6,2 sợi²) + 2 / 2 đạt → **7 / 11 khớp**; chưa giải thích 02 (keo) · 10 / 16 (mài mòn) · 24 (cáp B chuỗi 44 %). Nguồn `docs/records/source/20261120_andy_aln_luat_xuoc_chuoi_y143_08.md`.

### SC-20261120-12 — `[T55 · Andy Tin #2658 · deposit theo xoắn]` Y143-06: deposit theo xoắn + overheat (Andy: 'loại này bị rất nhiều') — máy 3 box đỏ đúng vùng 1, thiếu vùng 2 → KHÔNG ĐẠT; xước 3 / 4 / 5 (≤ 0,6 × 2,7 sợi) + deposit nhỏ box 6 (0,37 sợi²) chấp nhận. Đo: vùng KHÔNG tối hơn (L\* 61 / 58 ↔ 60,5), khác ở chấm tối nhỏ ×2,3 / ×3,2 và nhám 3,45 / 4,10 ↔ 3,00; vùng 2 tín hiệu mạnh hơn vùng 1 mà máy bỏ sót. Nguồn `docs/records/source/20261120_andy_aln_deposit_theo_xoan_y143_06.md`.

### SC-20261120-11 — `[T55 · Andy Tin #2657 · luật gộp 0,5 sợi]` Y143-04 (cáp A, 69,3 px / sợi) hai đường xước dọc: trái 5 box, khe 0,03 / 0,11 / 0,43 / 2,64 sợi · phải 3 box (Andy vẽ), khe 2,28 / 1,08 sợi. Cạnh dọc trong khe 197–215 (nền 60) → vết liền qua khe, box cắt vụn. Andy: vẽ đúng chỉ 2–3 box / đường; luật 0,5 sợi 'chưa đúng'. Đề xuất đo khe trên pixel thay mép box (RPT-038 §9b T66) — chờ Andy.

### SC-20261120-10 — `[T55 · Andy Tin #2656 · keo cao su biến màu cáp]` Andy khoanh Y143-02: nửa dưới cáp biến màu do keo cao su khách dán (QĐ 258 D-e; nguồn `docs/records/source/20261120_andy_aln_keo_cao_su_bien_mau_cap.md`). Đo ảnh gốc: vùng keo **tối hơn mặt cáp 14,4 L\*** (53,7 → 39,3) · sắc a\* / b\* gần như không đổi (Δ < 1) · ΔE 14,4 · vân còn (cạnh ×1,34) · ranh ngang rộng ~30 px · bám cáp giữa 2 khung (+427 ↔ +438 px). Ngưỡng TẠM `configs/chan_doan_keo_v0.yaml` (v0.3) + `scripts/chan_doan_keo.py` + 3 test. Chẩn đoán lại kho: 44 / 2.241 ảnh 'nghi keo' (good 20 · anomaly 24) — mắt: ~4 đúng dạng keo · ~13 deposit cục · còn lại bóng / không cáp; thêm điều kiện 'đều bề ngang' làm mất chính mẫu → tắt. Kết luận: 1 mẫu chưa đủ; cần thêm mẫu keo Andy chỉ.

![Y143-02 keo](figs/SC-20261120-10_KEO_Y143_02/y143_02_keo.jpg)

### SC-20261120-09 — `[T55 · ALN-373 · Andy chấm CVAT task 62]` Phiên 68 (Tin #2650–#2654): bật Docker → CVAT · sửa `cvat_t8._client` slug org hoa / thường (404) · `cvat_xuoc_v0.py tao` project 23 / task 62: 12 ảnh Y143 (không vẽ mù) · 84 box máy. Andy sửa + Save → `kiem` (HUMAN CONFIRMED, 1 người, chưa đo IoU box đã dời): giữ 42 (đúng lớp 39 · đổi lớp 3) · xoá 42 (trùng 11 · Andy không tính là lỗi 31) · mới 4 (Andy thêm). **Khớp chuẩn Andy: 42 / 73 = 58 %** (bỏ 11 trùng) · **cùng lớp 39 / 42 = 93 %** · **phủ 42 / 46 = 91 %** — Andy Tin #2655: *"không phải máy nhầm. vấn đề là chuẩn của máy và andy chưa khớp nhau. và cả hai đang xây dựng"* → 31 box = chỗ hai chuẩn lệch, không phải lỗi máy (RPT-038 §9b T65). Cả ảnh: Andy 9 không đạt · 2 đạt (Y143-20 / 22 — xoá hết box) · 1 chưa chấm (Y143-18); Andy Tin #2653 'không thể kết luận chuẩn được'. Chỗ lệch chính theo cáp: Andy giữ cáp A 40 / 48 · B 1 / 19 · C 1 / 6 (khớp SC-20261120-07) · độ sáng box lệch trung vị 11,4 ↔ khớp 2,9; thử 'cáp B / C = không lỗi' → khớp 63 / 73 = 86 % (cùng 12 ảnh, chưa độc lập). Tệp: `runs/STAGE1/khao_sat_xuoc/cvat_xuoc_v0.json`.

### SC-20261120-08 — `[PHIÊN 67 END · SES-67]` Tổng kết: ~55 tin (#2593–#2647) · 0 QĐ mới đánh số (tiêu chí review xước Andy ghi nguồn, chờ QĐ) · CA-059 ĐÓNG · CA-060 / CA-061 MỞ · 0 EXP mới · ALN-372 XONG (RPT-055 v2.0–2.3) · AIMS v2.30 → v2.35 · template v1.2 / v1.2.1 · commit `e284226` · `2800f46` (chưa push; phần sau chưa commit) · ALN-373 mới (review cả ảnh trên CVAT — CVAT tắt, chờ Andy bật) · bias audit: CA mở tăng 2 lần liền (32 → 33 → 35). Chi tiết: [ALN-SES-20261120-67](../../sessions/2026-11/ALN-SES-20261120-67.md).

![Tiêu chuẩn xước v0](figs/SC-20261120-08_PHIEN67_END/09_tieu_chuan_v0.png)

*Cách đọc:* hình ⑨ notebook chi_tieu_xuoc — tiêu chuẩn xước v0 pilot tự đề xuất từ thống kê (RPT-055 §0d); Andy đang review theo cả ảnh để chỉnh thành v1.

### SC-20261120-07 — `[T55 · Andy review tiêu chuẩn xước v0 · CA-061]` Andy Tin #2635 chấm thử trang review v0 + 4 tiêu chí (nguyên văn `docs/records/source/20261120_andy_aln_tieu_chi_review_xuoc_v0.md`): xước 1 vết ~3 sợi đạt · vết dọc đứt nhiều đoạn không đạt · deposit cao su nhiều không đạt · cáp nhỏ sợi to / cáp to sợi nhỏ phần lớn đạt. Số (16 ảnh Andy có bấm, 90 box): **31 lỗi, 100 % ở cáp A, cáp B / C 0** · v0 cho qua 31 / 31 (quá lỏng ở cáp A) · luật thử "cáp A → người xem, B / C chấp nhận" cho qua 0 / 31, người xem 71 % · độ đo chuỗi đứt đoạn từ box: AUC 0,64 — chưa bắt đúng ý Andy (Y143-05 chuỗi 7 đoạn 0 lỗi). **CA-061:** tệp chấm có ảnh vẽ mù Y143-01 / 03 / 05 / 07 → vẽ mù Y143 đã lộ (trang cũ hiện box máy ảnh vẽ mù) · trang mới lọc `ve_mu` + bỏ nhãn good / anomaly.

### SC-20261120-06 — `[T55 · tiêu chuẩn xước v0 — AutoLine đề xuất, Andy review]` Andy Tin #2627 / #2628: James chưa có định nghĩa số, chỉ good / anomaly bằng mắt → pilot tự đề xuất từ thống kê, Andy review và chỉnh. Nguồn độc lập RF: **thư mục khách không tách theo năng lượng cạnh (AUC ảnh 0,47; p90 good gắn good 10 % ↔ anomaly 9 %)** · vẽ mù 177 / 182 light · Hydro bề rộng. **Luật v0:** xước mặc định chấp nhận · người xem khi rộng ≥ 1/3 sợi hoặc cạnh ≥ p95 good (378) → người xem 8–16 % box, nhưng box Andy-lỗi Stage 1 bị cho qua gần hết (nhãn Stage 1 chặt hơn khách). Andy chọn: theo khách (v0) hay siết hơn (cạnh ≥ ~60). Notebook ⑨ · RPT-055 §0d · `runs/STAGE1/khao_sat_xuoc/hinh/09_tieu_chuan_v0.png`.

![v0](../../../../runs/STAGE1/khao_sat_xuoc/hinh/09_tieu_chuan_v0.png)

### SC-20261120-05 — `[CA-060 · Technical Specification phải độc lập RF-DETR]` Andy Tin #2625 (sơ đồ 3 tầng: Technical Specification → phát triển RF-DETR → đánh giá tích hợp): khảo sát xước v2 phụ thuộc RF ở 4 chỗ (mẫu = box RF · vùng đo = mask trên box RF · nhãn = Andy xác nhận đề xuất RF · "90 % giữ lại" tính trên box RF) → vòng tròn model ↔ tiêu chuẩn. **CA-060 MỞ** · rút khuyến nghị ngưỡng cạnh ≥ 60 khỏi vai trò tiêu chuẩn · Tin #2626 "thử kết quả báo cáo" → thử 3 tầng trên vết người vẽ, 0 USD → **kết quả:** tầng 1: 182 vết xước vẽ mù / tay (pilot · E2 · E3 · Q4) = **177 light · 5 important** · tầng 2: RF-DETR p23 tìm **19 / 48 xước Q4 = 40 %** [27–54 %] · tầng 3: 29 / 48 RF bỏ sót, 0 important → vùng do chuẩn quyết · **mâu thuẫn chuẩn:** vẽ mù gần như toàn light ↔ Stage 1 gọi 40 % box xước là lỗi → Andy định nghĩa. Hình `runs/STAGE1/khao_sat_xuoc/hinh/08_ba_tang_doc_lap.png` · RPT-055 §0c.

### SC-20261120-04 — `[ALN-372 · RPT-055 v2 · khảo sát xước qua cổng mới + kiểm tuân thủ]` Andy Tin #2608. Chạy đủ `/khao-sat` (QĐ 388 / 394): kiểm kê máy → cổng G2 + Stop → `quan_he_code` → hồ sơ đầu vào → notebook IPO × 5M ([chi_tieu_xuoc](../../../../notebooks/chi_tieu_xuoc.ipynb)) → G3. **Kết quả:** thêm 2 kho v1 bỏ sót (X113V1 / V2) → 225 box; **năng lượng cạnh `d_canh` tách lỗi ↔ không ở mọi kho (0,71 / 0,88 / 0,90)**; **chuẩn bề rộng đề xuất KHÔNG ĐẠT mức an toàn chốt trước** (88–100 % box lỗi bị máy tự chấp nhận) → khuyến nghị dừng trang ALN-368, Andy chọn hướng chuẩn (khuyến nghị kết hợp bề rộng + cạnh). **Tuân thủ:** 11 / 11 bước đạt; quy trình lộ 4 điểm yếu — P1 `ho_so_dau_vao` gọi mọi ảnh lô khác là cáp C (**đã sửa** + test) · P2 G2 chỉ đo nguồn văn bản, không đo kho dữ liệu · P3 `kiem_ke` không đếm box bỏ · P4 registry thiếu trường chuẩn chấm → **P2–P4 làm cùng ngày (Andy Tin #2609):** G2b độ phủ kho dữ liệu vào cổng Stop (thử: RPT-055 v1 bị bắt, v2 đạt) · `kiem_ke` đếm box bỏ · registry `chuan_cham` · AIMS v2.33. G4 (GT độc lập) / G6 chưa. **Cập nhật Tin #2611:** notebook có ① TIÊU CHUẨN · quét ngưỡng · ④ xem ảnh (AIMS §16.5 N9) → thử số cho thấy khuyến nghị (c) với ngưỡng từ ảnh good **không an toàn**; không ngưỡng một chỉ tiêu nào vừa an toàn vừa giảm công (cạnh ≥ 60: lọt 0–19 %, người xem 70–81 %) · box bỏ rộng ở cáp B / C là khe sợi. 0 USD. [RPT-055 v2 §0b · §10](../../reports/ALN-RPT-055_20261119_PHAN_TICH_CHI_TIEU_XUOC_HYDRO_LINEVUE/README.md)

![v2](../../reports/ALN-RPT-055_20261119_PHAN_TICH_CHI_TIEU_XUOC_HYDRO_LINEVUE/figs/phan_bo_theo_kho_v2.png)

### SC-20261120-03 — `[PHIÊN 67 · start nhanh + CA-059 cờ duyệt theo phiên]` Andy Tin #2593 "ok start nhanh": `start` bước 4 bỏ riêng T4c (bộ đủ vẫn ở pre-commit + `end`) · 5b không chạy lại `progress.py` → lệnh máy `start` ≈ 166 s → **79 s** (bộ nhanh 73–74,5 s, 1623 xanh) · AIMS v2.30 · commit `e284226` + template v1.2 `5be94f1` (Tin #2601). **CA-059 (cơ chế):** Tin #2598 "cho phép ghi ngoài" bị hook K3 chặn vì tệp cờ chung `runs/_phien/duyet.json` bị phiên song song (Andy gõ "end") ghi đè → Andy Tin #2602: cờ theo `session_id` (`runs/_phien/duyet/<id>.json`) · 2 test hồi quy · thử thật 2 phiên qua đúng lệnh hook: A cho qua, B chặn. Chưa commit phần CA-059.

### SC-20261120-02 — `[PHIÊN 66 END · SES-66]` Tổng kết: ~26 tin (#2562–#2587) · **QĐ 393 · 394 · 395** · CA-058 (cơ chế quản trị — mở) · 0 EXP mới · RPT-056 v0.4 (GĐ 2–4 phần máy xong + §J đối chiếu hệ thống cũ ↔ mới) · AIMS v2.28 / v2.29 · ISO_lean_template v1.1 · commit AutoLine `113a7dc` · `dfadfdd` + template `fa09b99` · `0d66567` (chưa push) · test 1.624 xanh · bias audit hai chiều: check_docs mới 59 → 41 · Waiting Andy 21 → 18 · CA mở 32 → 33. Chờ Andy: push · C10 / C12 / C15 (ALN-371) · ALN-368. Claude tiếp: ALN-372 chạy lại khảo sát xước qua cổng mới. Chi tiết: [ALN-SES-20261120-66](../../sessions/2026-11/ALN-SES-20261120-66.md).

### SC-20261120-01 — `[QĐ 395 · chuẩn hoá vòng đời + IPO × 5M lên template mọi dự án]` Andy Tin #2582 "chuẩn hoá lên template mọi dự án — Vòng đời PILOT → BUILD → OPERATE → IMPROVE → RELEASE (AIMS §15) · Quy trình phân tích IPO × 5M (AIMS §16)". Kèm Tin #2579 / #2580: quy định notebook trước chỉ nằm trong memory → **AutoLine AIMS v2.29 §16.5** (N1–N8) · Sổ quy tắc M35 xếp lại thành luật trỏ A01 · AutoLine `requirements.txt` thêm `jupyter_client` / `ipykernel` (chay_notebook dùng mà chưa khai). Template: bản chung §15 (5 giai đoạn, 6 cổng + ai quyết, OPERATE theo lô + đo kèm, chống thiên về kiểm chứng) · §16 (A → B → C, 15 ô) · §16.5 notebook · khung `lifecycle.yaml` · mẫu notebook một khung (ô ma trận thay phiếu 6 phần) · `tests/test_vong_doi_ipo.py`. **Dựng + kiểm trên bản chép trong scratchpad:** template 6 / 6 · dự án mẫu 93 xanh (4 test mới). Chờ Andy "cho phép ghi ngoài" để chép về bản thật; commit template = Andy.

### SC-20261119-14 — `[ISO_lean_template v1.1 · đưa cải tiến AutoLine về khuôn chung]` Andy Tin #2576 "cập nhật tương tự lên D:\ISO\ISO_lean_template cho dự án sau này dùng" → Tin #2577 commit phần dở 31/10 của template (`fa09b99`) → Tin #2578 "cho phép ghi ngoài". Đưa **phần chung** của phiên 65–66: máy chặn K4 + cờ quyền mỗi tin + git pre-commit (dự án mới tự cài) · tầng G (Sổ quy tắc khung 14 quy tắc, ngân sách, xung đột, memory, bias audit) · nhật ký đọc + cổng Stop + kiểm trích dẫn + quan hệ code + hồ sơ đầu vào + `/khao-sat` · dòng nhắc đúng · AIMS template §8 đổi L1–L5 → K1–K5 + cột tầng + dòng G + §8.4 viết lại. Bỏ phần riêng AutoLine (10 tệp sync → own). **Nghiệm thu:** template 6 / 6 test · dự án mẫu 91 test xanh · thử thật trong dự án mẫu: commit chưa cờ → chặn; tin có thẻ IDE + "commit" → mở cờ → qua. Chưa đưa (Andy quyết): vòng đời §15 · IPO × 5M §16. Template **chưa commit** — chờ Andy.

### SC-20261119-13 — `[CA-058 · cơ chế quản trị · hook K4]` Andy Tin #2573 "commit" bị hook chặn: VS Code chèn thẻ `<ide_opened_file>` vào đầu tin → mẫu cờ `^commit` không khớp, quyền rỗng. Lỗi của **bộ kiểm soát** (RPT-056 §I nguồn 3) — test GĐ 1 chỉ thử tin thuần. Sửa `chan_hanh_dong.lam_sach_tin()` (bỏ thẻ IDE / system-reminder / nội dung dán) + test. Claude không tự ghi cờ quyền — chờ Andy gõ lại "commit".

### SC-20261119-12 — `[AIMS v2.28 · RPT-056 §J · hệ thống nhất quán · phiên 66]` Andy Tin #2571 "autoline phải luôn tồn tại 1 hệ thống nhất quán … cho tôi bản liệt kê hệ thống trước đây và phần cập nhật mới và cột xung đột" → bảng đối chiếu RPT-056 §J (16 dòng) → Tin #2572 "đồng ý làm ngay" → làm 10 / 11 mục Claude: **AIMS v2.28** §0 ghi máy chặn QĐ 391–394 (thay đúng 3 chỗ của "không chặn" QĐ 275) + QĐ 109 chỉ PILOT · §1 Sổ quy tắc · §6 đăng ký 25 tệp phiên 65–66 · §8.3 giữ K1–K5 làm tên chính + cột tầng RPT-056 + dòng G · §8.4 viết lại đúng hook đang chạy · §13.4 K1–K4 → KT1–KT4 · §16.4 chuỗi khảo sát 8 bước. **Code gộp trùng:** luật LVL / Auto_Label chỉ đọc (SRS-NFR-003) có từ 29/10 trong `hook_guard.py` nhưng **chưa từng chạy** → nối vào `chan_hanh_dong.py`, thử thật bị chặn · `check_docs` báo luôn lỗi tầng G (thiết kế N8) · `kiem_sha` dùng chung · `start` bước 5d · mẫu notebook ô Kết luận + bằng chứng ngược + 6 gate · `queue()` không còn đếm việc XONG là CHỜ. Chờ Andy: C10 CLAUDE.md §1.6 tự mâu thuẫn · C12 rút 11 nhóm luật trùng · C15 luật phân xử "điều tra". 0 USD.

### SC-20261119-11 — `[QĐ 394 · RPT-056 GĐ 2 + 3 · ALN-369 / 370 · phiên 66]` Andy Tin #2569 "duyệt" (sau Tin #2568 Claude nhận đã quá thận trọng khi xếp GĐ 2–3 vào Waiting Andy). **GĐ 2:** N4 `scripts/nhat_ky_doc.py` (hook PostToolUse Read / Grep / Glob → `runs/_phien/da_doc.jsonl` — thử thật ghi đúng) + gate G2 độ phủ · N5 `scripts/quan_he_code.py` (AST + khoá YAML + tên tệp dữ liệu; 1.262 nút, 2 giây) · N10 `scripts/ho_so_dau_vao.py`. **Nghiệm thu trên khảo sát xước — ra lại đúng:** N5 từ `LONG_SCRATCH / vung_ba / do_vet_v4` → `top_k` · `gop_vet_dai` · `soi_px` · `lop_sau_chan` (4 / 4) · N10 tự gắn cờ **anomaly 323 / 327 ở cáp A** · **GT tự chứng** · **GE20 chỉ tham khảo** · G2 liệt kê 15 nguồn hạng đầu gồm EXP-065 / EXP-113 / RPT-049 (đúng nguồn CA-057 từng sót). **GĐ 3:** N6 `scripts/kiem_trich_dan.py` (kết luận có nguồn · mục bằng chứng ngược · cờ GT · 6 dòng gate) — RPT-055 phiên 65 trượt cả 4 · N7 `scripts/cong_ket_thuc.py` hook Stop — thử: câu "XONG" khi G2 0 / 15 → **chặn**; không tuyên bố / ngoài khảo sát → không chặn; không chặn lần 2. `/khao-sat` thêm bước. 0 USD. Chưa làm: chạy lại khảo sát xước thật theo cổng mới (việc riêng — trước khi Andy chốt ALN-368).

### SC-20261119-10 — `[QĐ 393 · RPT-056 GĐ 4 · ALN-371 tầng G · phiên 66]` Andy Tin #2567 "đồng ý ALN-371 (GĐ 4, tầng G)". Làm: **Sổ quy tắc** `configs/quy_tac.yaml` v0.1 (83 quy tắc tự nạp: CLAUDE.md dự án 31 · toàn cục 9 · thẻ / dòng nhắc 7 · memory 36 — mỗi dòng có thứ bậc · phạm vi · chiều · nơi nạp · bộ kiểm) · `scripts/quy_tac.py` (trùng · xung đột chưa phân xử · quản trị memory · ngân sách ngữ cảnh · bias audit hai chiều) · `tests/test_quy_tac.py`. **Ngân sách:** digest đầu phiên 12.181 → 3.118 ký tự (chỉ nạp phiên hiện hành; bỏ "việc tiếp" cũ phiên 40–60) → tổng đầu phiên ~31.000 → 22.883 (mục tiêu 20.000 chưa đạt — phần còn lại là CLAUDE.md, Andy duyệt rút). **Máy nhắc sai đã sửa:** digest báo "CA mở 1" trong khi ~30 CA ghi "MỞ" · thẻ nhắc AIMS §8.1 còn "README chưa duyệt" không giới hạn PILOT (trái QĐ 389) và "bộ FINAL là hướng đang dùng" (CLAUDE.md §4: lịch sử). Phát hiện chờ Andy: 11 nhóm trùng · 4 chủ đề xung đột chưa phân xử (nặng nhất `dieu_tra`: 9 thận trọng ↔ 3 đi tiếp) · memory `autoline-final-set-qd93` hết hiệu lực vẫn nạp. Kèm (Tin #2565): hook K4 chặn nhầm `Test-Path .git/hooks/pre-commit` → sửa + test hồi quy · backlog ALN-369 / 370 / 371. 0 USD.

### SC-20261119-09 — `[PHIÊN 65 END · SES-65]` Tổng kết: ~58 tin (#2503–#2560) · **QĐ 388 · 389 · 390 · 391 · 392** · tư vấn CONS-078 (Copilot) · **CA-057** (kết luận sớm / đi tắt — mở) · 0 EXP mới (phân tích lại 0 USD: RPT-055) · RPT-056 v0.3 APPROVED kiến trúc · **lần đầu máy chặn thật quyền K4** (GĐ 1: commit / push / xoá / di chuyển / ghi ngoài bị chặn khi tin Andy chưa mở quyền — thử thật) · git pre-commit · dòng nhắc hàng đợi sửa · test toàn bộ xanh · **chưa commit** (QĐ 391: chờ lệnh Andy) · việc mang sang: ALN-368 (Andy kiểm chuẩn xước) · 51 vi phạm check_docs mới (Claude nợ) · RPT-056 GĐ 2–4.

### SC-20261119-08 — `[QĐ 392 · RPT-056 GĐ 1 XONG · ALN-367 Done]` Andy Tin #2558: luật phân xử hỏi ↔ làm (không chắc sự thật → tra / hỏi; rõ việc → làm) + làm GĐ 1. **Máy chặn K4 lần đầu có thật:** hook PreToolUse `scripts/chan_hanh_dong.py` + cờ duyệt mỗi tin (`session_digest.py --line` ghi `runs/_phien/duyet.json`; chỉ lệnh rõ ràng mở quyền — "khi nào cần commit…" KHÔNG mở) · `--no-verify` luôn chặn · `.git/hooks/pre-commit` → `scripts/git_pre_commit.py` (test đỏ → không commit; check_docs chỉ cảnh báo, QĐ 275) · dòng nhắc hàng đợi sửa (trước: "trống" sai mọi tin; nay 22 việc) · AIMS v2.27 K3 / K4 ghi đúng · CLAUDE.md §3. **Thử thật:** `git commit --dry-run` · `Remove-Item runs/_phien/thu_xoa.txt` · Write ra `C:\Users\PC\Documents` → đều BỊ CHẶN; pre-commit chặn đúng khi `test_ban_do_moi_nhat` đỏ. Giới hạn: không thấy bên trong script Python; nhận mẫu lệnh. Chưa thử chiều "qua khi Andy gõ commit". 0 USD.

### SC-20261119-07 — `[QĐ 391 · K4 commit]` Andy Tin #2557 "2. khi nào cần commit claude báo andy" (RPT-056 quyết định 2): Claude không tự commit; đến lúc nên commit thì chủ động báo Andy (tệp · nhóm · test · nội dung đề xuất), Andy gõ lệnh mới làm · giữ nguyên `~/.claude/settings.json` (Andy không yêu cầu sửa) · ép bằng máy = hook GĐ 1 (ALN-367, chờ quyết định 4). Áp ngay: báo đề xuất commit phiên 65 (38 mục ngoài `Andy1011/`).

### SC-20261119-06 — `[QĐ 390 · RPT-056 v0.3 APPROVED kiến trúc]` Andy Tin #2554 "1 ok" (sau Tin #2553 giải thích): duyệt kiến trúc quản trị AI — 6 tầng A–F + **tầng G cắt ngang** (chỉ dẫn & bias, tích hợp ALN-361) + **§I ba nguồn sai lệch tự phát hiện** (Claude · dữ liệu đầu vào · cơ chế quản trị; nguyên tắc Andy Tin #2550) + một Sổ quy tắc máy đọc. Hướng thiết kế, **chưa triển khai**; GĐ 1 → backlog **ALN-367** (Waiting Andy: S2 quyền commit · luật phân xử hỏi ↔ làm · làm GĐ 1). v0.3 cũng đính chính dòng phiên bản v0.2 (ghi sửa §D / §F / §G khi chưa sửa). 0 USD.

### SC-20261119-05 — `[QĐ 389 · ALN-361 Done · trị bias]` Andy Tin #2546 "ALN-361 duyệt": (1) 5 memory hướng "kiểm chứng trước" thu phạm vi CHỈ PILOT (`readme-exp…` · `trao-doi…` · `khep-buoc-qd100` · `cap-nhat-rpt046…` · `autoline-final-set-qd93` → lịch sử) + mục lục; (2) `check_docs` **mức nền** `configs/check_docs_nen.json` — 5.984 vi phạm cũ (không dính tệp đổi từ `8dddcfd`) đóng băng; trước: 6.018 lẫn lộn → nay **35 MỚI** hiện rõ (đa số do Claude tạo hôm nay: sổ cái thiếu hình, RPT-055 / 056 sai dòng tiêu đề, tệp mới chưa đăng ký); mã lỗi chỉ khi có vi phạm mới · `tests/test_check_docs_nen.py`; (3) hook sinh tài liệu: đo 0,05–0,13 s / hook, đã chỉ chạy khi nguồn đổi → không sửa (RPT-056 F9 "hook nặng" đính chính). 0 USD.

### SC-20261119-04 — `[CA-057 · RPT-056 · quản trị]` **CA-057** (ghi bổ sung — lỗi hôm nay chưa ghi CA cùng lượt): khảo sát xước kết luận sớm / đi tắt — ~8 / 200+ nguồn, sót X113V1 / V2 · GE20 · EXP-065 / 113 · RPT-049, không kiểm sha, GT tự chứng, từ khoá đoán tay, ghi đè nhầm ô notebook — bias ngược CA-056 (thiên kiểm chứng, 18/11), cùng gốc: điểm dừng / mức kiểm do AI phán đoán, quy tắc chữ không gắn bộ kiểm. **ALN-RPT-056 v0.1 DRAFT** tư vấn kiến trúc quản trị Claude (Andy Tin #2541 / #2542, chỉ tư vấn): phát hiện V0 — không git hook · không hook PreToolUse / Stop · `~/.claude/settings.json` cho phép sẵn `git commit*` · AIMS K3 ghi hook chặn không tồn tại; đề xuất 6 tầng A–F + Sổ quy tắc + 6 Quality Gate + lộ trình 4 GĐ 0 USD — chờ Andy duyệt.

### SC-20261119-03 — `[QĐ 388 · quản trị · IPO × 5M]` Andy Tin #2536 / #2537: mọi yêu cầu phân tích theo **A Input → B Process → C Output**, mỗi bước rà **5M (Material · Method · Machine · Money · Man)** — ma trận 15 ô. Lý do (bằng chứng phiên 65): khảo sát xước dùng ~8 / 200+ nguồn (73 EXP · 46 RPT · 81 QĐ · 22 config nhắc xước), sót kho X113V1 / V2 (79 vết lỗi) + GE20 vẽ mù, đọc không kiểm sha, GT tự chứng. Máy ép: **AIMS §16** (v2.26) · lệnh `/khao-sat` · `scripts/kiem_ke.py` (kiểm kê tự động) · `notebooks/_mau_ipo_5m.ipynb` · `tests/test_ipo_5m.py` (notebook thiếu ô → đỏ) · `khao_sat_xuoc.kiem_dau_vao` (sha) · notebook xước điền đủ 15 ô · CLAUDE.md §3 trỏ tới · 0 USD.

### SC-20261119-02 — `[T55 · ALN-RPT-055 · CONS-078 · RPT 0 USD]` Andy Tin #2505–#2510: báo cáo chỉ tiêu xước Hydro ↔ LineVue + kế hoạch T55. **Đề xuất chuẩn xước (căn cứ Hydro bề rộng 1/3 sợi + trần good p90, không dùng nhãn Andy):** < 1/3 chấp nhận · 1/3 → trần (A 0,42 · B 0,45 · C 1,19 sợi) người quyết · ≥ trần lỗi → Y143 người xem 83 → 15 box — **chờ Andy kiểm** `runs/STAGE1/khao_sat_xuoc/de_xuat_xuoc.html` (B3) rồi QĐ (khác QĐ 324). **B1 góc trục vết LineVue** (6.628 vết): xước gần song song sợi (trung vị A 8° · B / C 3°; Hydro 16°) → AUC 0,50–0,57, **không chuyển từ Hydro**; chỉ còn cờ "nghi khe sợi" cáp B / C. **B2 Sổ:** nhám ≡ cạnh (Spearman 0,99) · `sang` 56 % = 0. **CONS-078** thẩm định Copilot: đúng 4 ý · sai / thiếu 6 ý (tensor lệch hướng đã có · đa biến đã làm EXP-108 / 118 / 138 · khung rời) · không mở giai đoạn 2–6.

### SC-20261119-01 — `[T53 · ALN-355 · khảo sát xước · RPT 0 USD]` Andy Tin #2504: Y143 nhiều xước dài máy chỉ "nghi ngờ" (độ sáng 2,1 / 4,9) — vì sao không dùng chiều dài. **Nguyên nhân:** luật 3 vùng TẠM chỉ dùng 1 đặc tính `sang` (< 0,229 / > 16,2 — QĐ 380 §3b, Andy Tin #2377 hoãn EXP-142 nhiều đặc tính). **Khảo sát** (`scripts/khao_sat_xuoc.py` → `runs/STAGE1/khao_sat_xuoc/khao_sat_xuoc.xlsx`; 102 box xước có nhãn Andy OP04 + X141: 40 lỗi · 62 không lỗi; cohort X140F 917 ảnh): chiều dài **không tách** lỗi ↔ chấp nhận trong nhãn Andy (AUC 0,56; vết ≥ 10 sợi: 1 / 6 lỗi) · tốt nhất `d_canh` 0,71 · `sang` 0,66 · ảnh good (khách nhận) có xước dài như anomaly (cáp A: 5,9 vs 4,5 vết / ảnh; dài max trung vị 5,6 vs 4,6 sợi; cáp C good 30,9 sợi) → "dài = lỗi" mâu thuẫn nhãn đã chấm — **chờ Andy chọn**: đặt chuẩn dài là lỗi (đổi định nghĩa lớp) hay giữ chấm theo nhãn.

### SC-20261118-30 — `[PHIÊN 64 END · SES-64]` Tổng kết: ~79 tin (#2423–#2501) · **QĐ 384 · 385 · 386 · 387** · FID-024 / 025 v0.1 as-built · 0 EXP mới (vận hành) · 0 tư vấn · 0 CA (lỗi phiên ghi SES-64) · 0 USD · chưa commit · test toàn bộ xanh · **vòng vận hành đầu tiên trên nhãn người:** lô OP04 (54,7 s / ảnh, −48 %) → Good enough vẽ mù GE20 R 0,46 (PASS hiệu chỉnh) → train thử RF-DETR 2 lần (chưa tốt hơn p23 trên Q4 0,44 → 0,40) · T51 đóng · báo cáo họp + 10 hình
Hình: ![meeting_20261118_tom_tat](figs/meeting_20261118_tom_tat.png)
![Tóm tắt tuần](figs/meeting_20261118_tom_tat.png)
*Cách đọc: ① vòng máy đề xuất → người xác nhận → train lại đã chạy thông · ② công người 91–121 → 54,7 s / ảnh · ③ tìm vết (top-7, GT người vẽ tay) tuần trước 0,44 → tuần này 0,46, mục tiêu 0,65.*
**Nguồn:** [SES-64](../../sessions/2026-11/ALN-SES-20261118-64.md) · [BAO_CAO_HOP_20261118.md](BAO_CAO_HOP_20261118.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (GE20 / GE14 + vai trò train OP04 / X141 / X113) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT21 cập nhật)

### SC-20261118-29 — `[QĐ 387 · T51 DONE · ALN-357]` Andy "ok" (Tin #2497): định nghĩa lớp LineVue trong Technical Spec (`defect_spec.yaml` → Sổ V3 `DT21_A_DEFECT_SPEC`) là bản dùng · trước khi đóng, Claude sửa phần "là lỗi" lỗi thời (cạnh ≥ 88 QĐ 372 → luật 3 vùng QĐ 380, số TẠM; cam = máy đề nghị) · Sổ sinh lại khớp YAML · 43 test spec xanh
Hình: ![lop_linevue](figs/lop_linevue.png)
**Nguồn:** [QĐ 387](../../source/20261118_andy_aln_qd387_dong_t51_dinh_nghia_lop.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT21 cập nhật)

### SC-20261118-28 — `[T23 · Stage 2 · so cùng tập tuần trước]` Andy Tin #2478: model mới so p23 trên **đúng tập Q4 của EXP-119** (30 ảnh / 55 vết, GT vẽ tay), cùng thước chấm EXP-119 cấu hình B (top-7), seed 0: p23 tái tạo khớp dự đoán đã lưu (cùng R / P đến 4 số lẻ) · **p23 R@0,3 0,436 · P 0,123 · R@0,5 0,291 → model mới R@0,3 0,400 · P 0,110 · R@0,5 0,255 — KHÔNG cải thiện, kém 2 vết / 55** (trong sai số mẫu) · trái với GE20 (0,46 → 0,49) → **chưa có bằng chứng model mới tốt hơn** · ghi chú: EXP-119 báo Q4 0,52 là trung bình 3 seed; seed 0 riêng = 0,44 · pilot không so được (p23 đã train trên pilot)
Hình: ![meeting_20261118_so_sanh](figs/meeting_20261118_so_sanh.png)
**Nguồn:** `runs/GOOD_ENOUGH/q4_p23_vs_moi.json` · `runs/GOOD_ENOUGH/q4_pred_{p23,moi}.json` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-27 — `[T23 · Stage 2 · tập đánh giá theo video + sửa trang]` Model tập gộp (last.ckpt) trên **tập đánh giá theo video** (`stage2_train.py danh_gia`, 11 ảnh / 39 box, GT = đề xuất p23 được người xác nhận → nghiêng về p23): R@0,3 **0,436 → 0,538** nhưng P **0,68 → 0,41** (báo thừa nhiều hơn) · vẽ mù 5 ảnh GE20 đủ: R@0,3 0,75 → 1,0 · luật chọn model cố định `chon_checkpoint` = last.ckpt (không chọn theo tập đánh giá) · trang chấm: 🟠 cam không còn bị "Máy đúng cả ảnh" tính là lỗi · 🟡 → 🔵 khớp màu box · test cập nhật theo QĐ 386 (X141 / X113 mở chặn) · FID-024 / 025 gắn lưu đồ + backlog ALN-363 / 364 · TIEN_DO V17 cập nhật · test 1582 xanh, 2 đỏ = Word TASK v0.2 đang mở (không sinh lại được)
Hình: ![meeting_20261118](figs/meeting_20261118.png)
**Nguồn:** `runs/STAGE2/ds_43ed5c66d8/danh_gia.json` · `scripts/stage2_train.py` · `scripts/trang_duyet_b10.py` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-26 — `[QĐ 386 · T23 · Stage 2 tập gộp — KẾT QUẢ]` Train tập gộp (`ds_43ed5c66d8`, 168 vết người / 34 ảnh) dừng epoch 7, valid mAP50 0,37 → **0,43** · `checkpoint_best_ema` kẹt epoch 0 (≈ p23 — lỗi chọn checkpoint, giải thích lần train 1 ra y hệt p23) → chấm **model cuối epoch 7 (last.ckpt)** trên GE20 vẽ mù 37 vết: top-7 R@0,3 **0,459 → 0,486** · R@0,5 **0,135 → 0,216** · lọc điểm ≥ 0,3: R@0,3 **0,243 → 0,595** (P 0,18 → 0,195) · epoch 2 (best_regular) kém hơn (0,351) · ⚠ chọn checkpoint phải theo luật (model cuối / valid), không theo GE20; mẫu nhỏ, _14 ống kim loại · model chưa thay p23 · hình meeting `figs/meeting_20261118.png` ô ④ cập nhật
Hình: ![meeting_20261118](figs/meeting_20261118.png)
**Nguồn:** `runs/GOOD_ENOUGH/ge20_p23_vs_ds_43ed5c66d8.json` · `runs/STAGE2/ds_43ed5c66d8/model_thu_luong/metrics.csv` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-25 — `[QĐ 386 · T23 · Stage 2 tập gộp]` Andy chọn **train tập mới = gộp nhãn người đã có** (Tin #2463): OP04 + X141 + X113 lô 1 / 2 qua `stage1_xu_ly_lo` → `ds_43ed5c66d8` (34 ảnh · 168 vết người xác nhận — 84 ô train / 18 ô valid, đếm theo ô là 247 do ô chồng nhau · leak guard OK) · X141 + X113 ra khỏi chặn train (registry + `tap_con_khong_chan`) · video CA-LV-old vẫn chặn → loại 10 ảnh · sửa `stage2_train.py` (tra registry theo danh sách · `_video_chan`) · train đang chạy (ước 20–30 phút)
Hình: ![meeting_20261118_tom_tat](figs/meeting_20261118_tom_tat.png)
**Nguồn:** [QĐ 386](../../source/20261118_andy_aln_qd386_gop_nhan_nguoi_train.md) · `runs/STAGE2/ds_43ed5c66d8/MANIFEST.json` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (X141 / X113 vai trò train — sinh lại) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-24 — `[QĐ 385 · T23 · Stage 2 thử luồng — KẾT QUẢ]` **Luồng Stage 2 chạy đầu-cuối được** (nhãn người OP04 → leak guard OK → train → checkpoint → dự đoán → chấm GE20 vẽ mù): Andy "ok" (Tin #2462) cho OP04 ra khỏi chặn train (`gold_registry.yaml tap_con_khong_chan: CA-LV-op04` · `data_sources.yaml lo_op04 vai_tro: train`) · train dừng sớm epoch 5, **checkpoint tốt nhất = epoch 0** (valid 2 ảnh), trọng số lệch p23 tối đa 1,6e-4 → **model gần như = p23**: GE20 R@0,3 top-7 **0,459 = 0,459** (P 0,152 · R@0,5 0,135 cả hai) → **không cải thiện, đúng dự báo** (8 ảnh train, 47 / 49 box dương từ chính p23) · sửa 3 lỗi chạy thật đầu (`src` path · guard sai thư mục · tên ô `MÃ__oN`) · model chỉ kiểm luồng, không dùng vận hành
Hình: ![meeting_20261118](figs/meeting_20261118.png)
**Nguồn:** `runs/STAGE2/ds_cd6bde4e95/model_thu_luong/` (INFO.json · metrics.csv) · `runs/GOOD_ENOUGH/ge20_p23_vs_thu_luong.json` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (OP04 vai trò train — sinh lại) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-23 — `[QĐ 385 · T23 · Stage 2 thử luồng]` Andy "ok" (Tin #2461) **train thử RF-DETR một lần** để test luồng Stage 2: dataset `runs/STAGE2/ds_cd6bde4e95` (nhãn người OP04: train 8 ảnh / valid 2 ảnh theo video, 49 box dương, 47 từ đề xuất p23) · fine-tune `p23` · `stage2_train.py train --thu-luong` (cờ mới: Andy duyệt khi `san_sang_train` = false; model ra `model_thu_luong/`, không dùng vận hành) · registry thêm `CA-LV-ge20` / `CA-LV-ge14` (CHẶN TRAIN) · lỗi chạy thật đầu: thiếu `src` trong path → sửa, chạy lại · chấm: GE20 vẽ mù, p23 ↔ model mới cùng cách chạy (top-7 · điểm ≥ 0,3)
Hình: ![meeting_20261118](figs/meeting_20261118.png)
**Nguồn:** [QĐ 385](../../source/20261118_andy_aln_qd385_train_thu_luong_stage2.md) · `runs/STAGE2/ds_cd6bde4e95/MANIFEST.json` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (registry thêm GE20 / GE14 — sinh lại) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-22 — `[QĐ 384 · Good enough hiệu chỉnh]` **Andy chấp nhận GE20 PASS để đi tiếp** (Andy Tin #2460): test hiệu chỉnh, không nghiệm thu · số giữ nguyên (R@0,3 0,46 · công 54,7 s / ảnh) · mức 0,65 / 28 s TẠM, **James hiệu chỉnh sau** · `nghiem_thu_chinh_thuc = false` · RELEASE vẫn cần video cáp mới (T45) · Gold _14 (ống kim loại) chỉ thử quy trình
Hình: ![meeting_20261118](figs/meeting_20261118.png)
**Nguồn:** [QĐ 384](../../source/20261118_andy_aln_qd384_good_enough_hieu_chinh_pass.md) · `runs/GOOD_ENOUGH/ge20_cong1.json` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-21 — `[Good enough cổng 1 · GE20 · VẼ MÙ]` **Số chất lượng độc lập đầu tiên trên Gold _14** (Andy Tin #2458, vẽ mù 16 / 20 ảnh, 37 vết; box máy nháp B top-7 ẩn): **R@0,3 = 17 / 37 = 0,46 · P = 0,16** (anomaly R 0,48 · good R 0,43) · **R@0,5 = 0,14** → cổng 1 **NO (tham khảo)** (mức ≥ 0,65), khớp hướng số EXP-119 (0,52–0,53) · ⚠️ **Andy: video _14 là ỐNG KIM LOẠI, không phải cáp** → Gold _14 / TG-LV-v1 không đại diện cáp; số này chỉ là thử quy trình, không dùng nghiệm thu cáp — cần Andy quyết giữ / loại _14 khỏi vai Gold · nút "Xong ảnh này" sửa có phản hồi (Tin #2457)
Hình: ![meeting_20261118_anh](figs/meeting_20261118_anh.png)
**Nguồn:** `runs/GOOD_ENOUGH/ge20_cong1.json` · `runs/STAGE1/lo_GE20/review/verify_ket_qua.json` (từ Downloads `verify_ket_qua (4).json`) · `runs/STAGE1/lo_GE20/may.json` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-20 — `[Good enough ô 29–35 · FID-000 · T36]` **Chạy thước Good enough lần đầu** trên số đã có (Andy Tin #2454, không đủ thời gian vẽ Gold): cổng 1 chất lượng = R@0,3 **0,53 / 0,52** (GT vẽ tay pilot + Q4, nháp B EXP-119) < 0,65 → **NO (tham khảo)** · cổng 2 công = **54,7 s / ảnh** (lô OP04) > 28 → **NO (tham khảo)** · thước `cong_gt.trang_thai_cong` → **tổng NOT_EVALUABLE** (không phải Test Gold, thiếu cờ M5 / B4, không có tập đo công EF) · nghiệm thu chính thức: false · lô vẽ mù **GE20** (20 ảnh Gold _14) + GE14 (130) đã dựng chờ người vẽ · trang vẽ mù sửa tiêu đề / hướng dẫn (Tin #2450)
Hình: ![meeting_20261118](figs/meeting_20261118.png)
**Nguồn:** `runs/GOOD_ENOUGH/ge_20261118_so_da_co.json` · EXP-119 README §3 · `runs/STAGE1/lo_OP04/chi_so.json` · `src/autoline/cong_gt.py` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-19 — `[T53 · Stage 1 lô OP04 · HUMAN CONFIRMED]` **Lô Stage 1 đầu tiên có nhãn người** (Andy Tin #2443): 20 ảnh · Andy chấm từng box 100 / 129 · lỗi 31 · chấp nhận 65 · trùng 5 · chưa chấm 28 · công **54,7 s / ảnh** · máy tự quyết đúng **21 / 33 = 64 %** (< 90 %) · tên lớp chấp nhận 28 / 31 = 90 % · cáp A: ⚪ "chắc chấp nhận" sai **11 / 30** (lỗi bị máy cho qua) → ngưỡng `sang` < 0,229 không an toàn ở cáp A · kho nhãn được train: 10 ảnh · `san_sang_train` = false · `--ap`: đề xuất A chắc lỗi > 8,79 / B chắc chấp nhận < 14,90 nhưng **chưa ghi YAML** (script: chưa cáp nào đủ hai đầu) · Andy cũng hỏi màu trang (Tin #2439–#2442): lỗi trang ghi nhận — 🟡 thẻ ↔ 🔵 box · 🟠 vùng ABRASION bị "Máy đúng cả ảnh" tính như đỏ · tiêu đề / hướng dẫn trang vẽ mù chép nhầm lô thường · FID-024 / FID-025 v0.1 as-built (Tin #2436)
Hình: ![meeting_20261118_anh](figs/meeting_20261118_anh.png)
**Nguồn:** `runs/STAGE1/lo_OP04/chi_so.json` · tệp chấm `runs/STAGE1/lo_OP04/review/verify_ket_qua.json` (sha `c76da438…`) · `scripts/stage1_xu_ly_lo.py --lo OP04 --tong --ap` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

<a id="sc-20261116-01"></a>
### SC-20261118-18 — `[ALN-360 · hệ thống chỉ dẫn]` **CLAUDE.md mới có hiệu lực** (Andy Tin #2420: D2 · D3 · D5 · D1 · D4): 10 phần · thứ bậc thẩm quyền (CLAUDE.md dưới QĐ + MASTER / AIMS / SAD / SRS) · bảng nguồn sự thật · khối '5 điều' nguyên văn · 25.381 → 11.682 ký tự · `Andy_Note/CLAUDE.md` (CONS-039 cũ tự nạp làm chỉ dẫn) → `consultations/ALN-CONS-039_20261102_CLAUDE_TRA_LOI.md` · Bảng A nguồn duy nhất `docs/operations/TIEN_DO_V1_V19.md` · chưa commit
**Nguồn:** [CLAUDE_md_AUDIT](../../../operations/CLAUDE_md_AUDIT.md) · [CLAUDE_DE_XUAT](../../../operations/CLAUDE_DE_XUAT.md) · Andy Tin #2410 / #2415 / #2420 / #2421 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-17 — `[PHIÊN 63 END · SES-63]` Tổng kết: 22 tin (#2392–#2413) · **QĐ 382 · 383** · Stage 1 OPERATE tự động trọn lô + kênh GT vẽ mù · 5 lô dựng (Y143 · OP02 · OP03 · OP04 · OP04M — chưa chấm, nhãn xác nhận 0) · đường train Stage 2 `stage2_train.py` (CHƯA train, có chốt Andy + leak guard) · 10+ lỗi thật sửa qua chạy dữ liệu thật · CLAUDE.md 🚦 + đề xuất 10 phần (chưa áp, ALN-360) · backlog Waiting Andy 64 → 16 · 0 USD · chưa commit · test 1584
**Nguồn:** [ALN-SES-20261118-63](../../sessions/2026-11/ALN-SES-20261118-63.md) · [TIEN_DO_V1_V19](../../../operations/TIEN_DO_V1_V19.md) · [CLAUDE_md_AUDIT](../../../operations/CLAUDE_md_AUDIT.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-op02 / op03 / op04 / op04m · Y143 mở train) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Cách đọc: chuyển hẳn sang vận hành; nút cổ chai thật = Andy chấm lô + video anomaly mới (T45). Không hình (phiên quản trị + công cụ, chưa có số đo vận hành mới).

### SC-20261118-16 — `[T53 · V19 · GT độc lập]` Kênh GT VẼ MÙ trong vận hành (Andy Tin #2409, AIMS §15.4b): lô **OP04M** 4 ảnh — trang ẩn box máy (28 box nháp B lưu `hien: false`), người vẽ mọi vết thật → nhãn `BLIND_HUMAN` · vai trò `danh_gia_mu` (không train, không chỉnh ngưỡng) · đánh giá riêng R / P / bỏ sót · cờ 'video model đã thấy' từ registry. 4 lỗi thật sửa (trần video chặn vẽ mù · nút 'Máy đúng cả ảnh' trên ảnh vẽ mù · `danh_gia` văng TypeError · 2 bộ sinh COCO lệch định nghĩa dương) · lô OP04 (20 ảnh xác nhận) · release checklist 20 mục (chưa tới TECH) · 0 USD
**Nguồn:** [GPT.md](../GPT.md) dòng 952 + RELEASE CHECKLIST · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-op04 · CA-LV-op04m mới) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-15 — `[T23 · T53 · RAN ON REAL DATA]` Chạy đầu-cuối Stage 1 → Stage 2 trên nhãn Andy X141 (bản nháp scratchpad, X141 vẫn CHẶN TRAIN): 3 lỗi sửa (lô tự nháp mất dải cáp + p23 · box vượt mép 2,6 px chặn dựng dataset · so p23 theo điểm thô vô nghĩa → thêm đường cơ sở nháp B vận hành + R theo nguồn GT). Số: nháp B P 0,80 / R 0,97 @IoU 0,3 nhưng **R vòng tròn** (71 / 73 GT từ đề xuất p23; GT độc lập 0 / 2) → recall độc lập CHƯA đo được từ nhãn Stage 1. ⧉ trùng 21 % không tách được bằng độ chồng (bỏ 12 ⧉ thì oan 13 box) → không sửa nháp B · 0 USD
**Nguồn:** Andy Tin #2407 · [Andy_Note/CLAUDE.md](../CLAUDE.md) · `scripts/stage2_train.py` · `scripts/stage1_xu_ly_lo.py` · `scripts/stage1_trang.py` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-14 — `[T53 · T23 · lỗi]` Xác minh sau Tin #2405 (Andy Tin #2406): ⚪ được 'Máy đúng cả ảnh' gán ◐ khi mục ⚪ còn đóng đã bị tính là **xác nhận người** → thổi cao 'máy tự quyết đúng', thành nhãn chấp nhận chưa ai nhìn, và làm vòng tròn hiệu chỉnh ngưỡng 3 vùng. Sửa: `nguoi_da_xem()` + vùng `bo_qua` (không dương, không âm, không FP) · test 3 · chưa có lô chấm nên chưa ảnh hưởng số nào · 0 USD
**Nguồn:** [GPT.md](../GPT.md) dòng 882 · `scripts/stage1_xu_ly_lo.py` · `scripts/stage2_train.py` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-13 — `[QĐ 382 · T53 · T23]` Điều trị hành vi + tiếp OPERATE (Andy Tin #2405): CLAUDE.md 6 quy tắc (chủ động · chỉ chờ đúng quyết định · điều kiện ≠ quyền · bằng chứng trước trạng thái · tối giản test · 6 mức trạng thái) · đường train Stage 2 `stage2_train.py` (CHƯA train) · 5 điểm tài liệu · backlog Waiting Andy 64 → 13 · lô OP03 (20 ảnh good · 137 box) · 0 USD
**Nguồn:** [GPT.md](../GPT.md) dòng 449 + KIỂM KÊ A2 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-op03 mới) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)

### SC-20261118-12 — `[T53 · Stage 1 lô 2 · GPT.md]` Claude tự trả lời 3 câu kiểm toán (RESET chưa vào CLAUDE.md · tự bảo vệ bằng giấy tờ / điều kiện chờ · Andy bị dùng làm người kiểm UI) → tự sửa trong quyền: **lô OP02 dựng** (20 ảnh good / 10 video · cáp A 12 · B 6 · C 2 · 128 box: 🔴 2 · 🟡 51 · ⚪ 73 · vùng 2) · cổng train RF-DETR v1.2 · tự kiểm trang chấm (Edge headless) · 0 USD
**Nguồn:** [GPT.md](../GPT.md) phần TRẢ LỜI · Andy Tin #2399 · `scripts/stage1_chon_lo.py` · `scripts/kiem_trang_cham.py` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-op02 mới) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Cách đọc: OP02 có 🟡 2,6 box / ảnh (Y143 4,7) — ảnh good, máy cho chấp nhận nhiều; **kho anomaly đã cạn** → nhãn lỗi mới phụ thuộc video mới (T45).

### SC-20261118-11 — `[QĐ 383 · T53 · ALN-354]` Andy quyết Stage 1: bỏ chạy lại Stage 0 · **nhãn Y143 Andy xác nhận vào kho train** (registry CA-LV-y143) · tách vai trò theo video (Y143: `inspection_20` 3 ảnh anomaly → đánh giá độc lập · 21 ảnh train + hiệu chỉnh) · điều kiện train RF-DETR theo chất lượng + phân bố lớp · ALN-354 bộ sinh giữ `chuan_anh` · 0 USD
**Nguồn:** [QĐ 383](../../source/20261118_andy_aln_qd383_stage1_nhan_train.md) · Andy Tin #2398 · `configs/lifecycle.yaml` (`tach_du_lieu` · `dieu_kien_train_rf`) · `scripts/stage1_xu_ly_lo.py` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-y143 đổi ghi chú vai trò) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Cách đọc: Andy chấm Y143 → một lệnh tạo nhãn train + nhãn đánh giá + chỉ số + ngưỡng theo cáp; train RF-DETR chỉ mở khi `san_sang_train` = true. Anomaly mới phụ thuộc video mới (T45).

### SC-20261118-10 — `[QĐ 382 · T53 · BUILD ∥ OPERATE]` Reset chế độ làm việc: Claude = Technical Lead vận hành · PILOT DONE (Stage 0, 917 ảnh) · BUILD song song OPERATE · Claude được chỉnh ngưỡng YAML (áp + báo Andy) · bước ⑤ Stage 1 tự động `scripts/stage1_xu_ly_lo.py` · luật 3 vùng đọc ngưỡng theo cáp · Y143 chưa có kết quả chấm · 0 USD
**Nguồn:** [QĐ 382](../../source/20261118_andy_aln_qd382_reset_van_hanh.md) · Andy Tin #2393 / #2394 · [AIMS §15.2 / §15.7](../../../iso/AIMS_MANUAL.md) · `configs/lifecycle.yaml` v1.1 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (khoá `theo_cap` chưa ghi số — chờ nhãn)
- Code: `ap_chuan.nguong_ba_vung` / `vung_ba(cap=…)` · `stage1_trang.py` ghi `cap` + bản ngưỡng vào `may.json` · `stage1_xu_ly_lo.py` (chỉ số §15.4b + cảnh báo đọc `lifecycle.yaml` · nhãn đã xác nhận `runs/STAGE1/nhan_tich_luy/` · `coco_train.json` chỉ lô được train · `THEO_DOI_LO.md` · `--tong --ap` ngưỡng theo cáp) · test `test_stage1_xu_ly_lo.py` 5 + `test_ap_chuan` + `test_lifecycle`.
- Cách đọc: lô Y143 (24 ảnh · 169 box nháp: 🔴 24 · 🟡 112 · ⚪ 29 · vùng 4) chờ Andy chấm; registry ghi Y143 "CHẶN TRAIN" → nhãn tích luỹ nhưng chưa vào tập train cho tới khi Andy quyết.
### SC-20261118-09 — `[PHIÊN 62 END · SES-62]` Tổng kết: ~77 tin (#2314–#2390) · **QĐ 379 · 380 · 381** · EXP-141 DONE (PILOT) → ALN-RPT-054 · luật 3 vùng · cohort 917 ảnh · **vòng đời: Stage 1 = OPERATE** · CA-055 (đóng) · CA-056 · 0 USD · commit `6d52d38` (chưa push) · test 1554
**Nguồn:** [ALN-SES-20261118-62](../../sessions/2026-11/ALN-SES-20261118-62.md) · [ALN-DAY-20261118](../../daily/2026-11/ALN-DAY-20261118.md) · [ALN-RPT-054](../../reports/ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-x141 nhãn · CA-LV-y143 lô 1) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 Ngưỡng 1 / 2 · 3 vùng)
- Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png)
- ![cohort 917 ảnh — luật 3 vùng](figs/SC-20261118_EXP141/hinh_cohort.png)
- Cách đọc: máy tìm + đo + gọi lớp đạt trên lô pilot; quyết "là lỗi" chuyển sang luật 3 vùng (người chỉ quyết box không chắc ≈ 2,9 / ảnh) và chỉnh dần trong vận hành Stage 1 (QĐ 381). Việc kế: Andy chấm lô 1 Y143 (ALN-356).

### SC-20261118-08 — `[QĐ 381 · quản trị]` Vòng đời **PILOT → BUILD → OPERATE → IMPROVE → RELEASE** thành quy tắc lâu dài: AIMS §15 · SRS-NFR-008 · SAD §4c · PROJECT_STATUS khối VÒNG ĐỜI · CHANGELOG · `configs/lifecycle.yaml` + test · **Stage 1 = OPERATE** · không đổi thuật toán / dữ liệu / pipeline
**Nguồn:** [QĐ 381](../../source/20261118_andy_aln_qd381_vong_doi_phat_trien.md) · [AIMS §15](../../../iso/AIMS_MANUAL.md) · `configs/lifecycle.yaml` · Andy Tin #2388 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png)
- ![hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png)
- Cách đọc: trạng thái từng thành phần ở một nguồn (YAML, máy kiểm); lô vận hành không cần README EXP; đổi ngưỡng qua IMPROVE (QĐ ngắn); RELEASE chỉ khi Gold v2 video mới qua 2 cổng.

### SC-20261118-07 — `[CA-056 · T53]` Claude thiên về kiểm chứng (validation-first): 4 lần đề xuất thử nghiệm sau khi Andy bảo đi tiếp → chuyển sang **Stage 1 vận hành lô 1 (Y143)**, đo kèm trong vận hành · EXP-142 / 143 HOÃN
**Nguồn:** PROJECT_STATUS CA-056 · Andy Tin #2377 / #2381 / #2386 / #2387 · `scripts/stage1_trang.py` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-y143) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 `buoc_2_ba_vung_tam`)
- Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png)
- ![hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png)
- Cách đọc: sau pilot mặc định đi bước kế của lưu đồ; thử nghiệm riêng chỉ khi vận hành không đo được và sai thì tốn kém.

### SC-20261118-06 — `[T54 · Stage 0 toàn hệ thống · EXP-143 DRAFT]` Cohort 917 ảnh chạy đủ luật (3 vùng QĐ 380 · Ngưỡng 1 / 2 · vùng ABRASION): **box người xem 6,7 → ~2,9 / ảnh** (máy cho qua 57 % · cờ 40 % · chắc lỗi 3 %) · ⚠️ "chắc lỗi" cao ở ảnh good + cáp C → ngưỡng sáng theo cáp · kế hoạch 7 mắt xích (TASK §9) · lô Y143 24 ảnh (½ vẽ mù) + trang chấm + trang mask dựng sẵn · 0 USD
**Nguồn:** [ALN-RPT-054 §10](../../reports/ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) · [EXP-143 README](../../../../experiments/ALN-EXP-143_20261118_KIEM_CHUNG_TOAN_CHUOI_STAGE0/README.md) · TASK v0.2 §9 · Andy Tin #2381–#2384 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-c140f cohort · CA-LV-y143 mới) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 `buoc_2_ba_vung_tam`)
- Hình: [hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png)
- ![hinh_cohort](figs/SC-20261118_EXP141/hinh_cohort.png)
- Cách đọc: luật 3 vùng hứa giảm ~57 % box phải xem; độ đúng phần máy tự quyết chỉ biết sau Andy chấm Y143 (EXP-143, chờ duyệt README).

### SC-20261118-05 — `[QĐ 380 · T52 xong · T54]` Luật "là lỗi" **3 vùng**: chắc chấp nhận → máy cho qua · không chắc → cờ người quyết · chắc lỗi → máy gán, người kiểm mẫu · số TẠM theo độ sáng (< 0,229 / > 16,2 L*) vào YAML `buoc_2_ba_vung_tam` · không thử thêm (EXP-142 HOÃN) · 0 USD
**Nguồn:** [QĐ 380](../../source/20261118_andy_aln_qd380_luat_ba_vung.md) · [ALN-RPT-054 §0c](../../reports/ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) · Andy Tin #2375–#2377 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-x141) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 `buoc_2_ba_vung_tam`)
- Hình: [nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- ![nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- Cách đọc: máy tự quyết 50 % box (đúng 91 % trên X141, lạc quan), 50 % đưa người; chưa bật (DT09 + code) — kiểm thật ở video mới T45.

### SC-20261118-04 — `[T52 · EXP-141 · RPT-054 v1.2 · CA-055 ĐÓNG]` Hỏi lại 31 box ✓ (một câu LỖI / CHẤP NHẬN, không hiện cờ): 23 lỗi · 5 chấp nhận → số chính thức: **cờ bắt lỗi Ngưỡng 1 54 % · Ngưỡng 2 15 %** (KHÔNG ĐẠT) · tìm vết 0,96 · tên lớp 75 % · AUC cạnh 0,61 · **độ sáng 0,74** · mẫu không đại diện (65 % good; cờ sai trên good = DEPOSIT bụi / mốc) · 0 USD
**Nguồn:** [ALN-RPT-054 §0b · §6b](../../reports/ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) · `runs/ALN-EXP-141/review/hoi_lai_ket_qua.json` · Andy Tin #2364–#2373 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-x141) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 Ngưỡng 1 / 2)
- Hình: [nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- ![nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- Cách đọc: hỏi lại xác nhận kết luận — lỗi khách sáng hơn chứ không sắc cạnh hơn; trang một câu nhanh + dễ → mẫu chấm lượt sau.

### SC-20261118-03 — `[T52 · EXP-141 DONE (PILOT) · ALN-RPT-054]` Báo cáo thử nghiệm Stage 0 lượt 3: **tìm vết 0,97 ĐẠT** · tên lớp 72 % · **cờ "là lỗi" một chỉ tiêu `d_canh` KHÔNG ĐẠT ở cả 2 ngưỡng** (2 / 3 cờ đỏ QĐ 368 là vết chấp nhận) · lỗi nhãn box trắng không chủ đích (CA-055, Andy không hỏi lại) · đề xuất D1–D4 chờ Andy · 0 USD
**Nguồn:** [ALN-RPT-054](../../reports/ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) · [EXP-141](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · Andy Tin #2359 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-x141) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15)
- Hình: [nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- ![nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- Cách đọc: phần tìm + đo của đặc tả chạy tốt trên ảnh mới; phần quyết "là lỗi" cần nhiều đặc tính theo lớp (D1) + bỏ trùng IoMin (D2) + lượt chấm khoá trang trên video mới (D3).

### SC-20261118-02 — `[CA-055 · T52 · EXP-141]` Nhãn ✓ trên box trắng có thể sai nghĩa (Andy Tin #2357) → số cờ / ngưỡng / tên lớp B11 **CHỜ HỎI LẠI** · trang `hoi_lai.html` (31 box, LỖI / CHẤP NHẬN) · tìm vết giữ nguyên
**Nguồn:** PROJECT_STATUS CA-055 · [EXP-141 §8](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · `trang_hoi_lai.py` · Andy Tin #2357 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-x141) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15)
- Hình: [nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- ![nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- Cách đọc: gốc = Claude đổi trang / nghĩa nút trong lúc Andy chấm; luật mới: khoá trang + in câu hỏi chấm trước lượt chấm.

### SC-20261118-01 — `[T52 · EXP-141 B11]` Andy chấm X141 xong (138 box: lỗi 31 · chấp nhận 62 · sai 3 · trùng 29) — **tìm vết 0,97 ĐẠT** · **cờ "là lỗi" theo `d_canh` KHÔNG ĐẠT ở cả 2 ngưỡng** (QĐ 368 bắt 13 % · ≥ 88 bắt 52 %; AUC từ nhãn 0,57) · tên lớp 72 % · công 121 s / ảnh (trang sửa trong lúc chấm) · 0 USD
**Nguồn:** [EXP-141 §8 B11](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · `runs/ALN-EXP-141/ket_qua.json` · `dac_tinh_tach.json` · Andy Tin #2355 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-x141 + nhãn box) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 `buoc_2_la_loi` / `_qd368`)
- Hình: [nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- ![nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- Cách đọc: máy tìm đúng vết 97 %; vấn đề là phân "lỗi ↔ chấp nhận" — lỗi Andy giữ sáng hơn / dài hơn, không sắc cạnh hơn (đặc tính tốt nhất AUC ~0,70). Không đổi Sổ; đề xuất luật nhiều đặc tính + bỏ trùng IoMin chờ Andy.

### SC-20261117-25 — `[QĐ 379 · T52 · EXP-141]` Cờ X141 đổi sang ngưỡng good / anomaly QĐ 368 (theo lớp: SCR 331,55 · ABR 150,98 · DEP 84,03) — cờ đỏ **51 → 12** · ≥ 88 lưu song song để so · B1–B5 không đổi · 0 USD
**Nguồn:** [QĐ 379](../../source/20261117_andy_aln_qd379_exp141_nguong_qd368.md) · Andy Tin #2318 · [EXP-141 §8](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · `runs/ALN-EXP-140/ket_qua_v5.json` · lượt `run-20261118t000409z-e043c5` · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-x141) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 · `chuan_v02_khoa.yaml` mục `buoc_2_la_loi_qd368`)
- Hình: [nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- ![nguong_tu_nhan_andy](figs/SC-20261118_EXP141/nguong_tu_nhan_andy.png)
- Cách đọc: Andy thấy ≥ 88 gắn cờ nhiều scratch nhỏ; ngưỡng QĐ 368 = mức 90 % ảnh good không vượt → chỉ còn vết to (đa số DEPOSIT). Chuẩn khoá chưa đổi; Andy chấm X141 → so cả hai ngưỡng trên cùng nhãn.

### SC-20261117-24 — `[T52 · EXP-141 B10 + B1–B8]` Màn hình review B10 (gốc + mask + đặc tính + lớp máy, Andy Tin #2317) · GO 9 / 9 · chạy chuỗi X141: **138 đề xuất (RF 136 · vùng ABRASION 2) · cờ đỏ 51 (37 %) · 136 / 136 có mask** · hash không đổi · 0 USD · chờ Andy chấm
**Nguồn:** [EXP-141 v0.3 §8](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · `runs/ALN-EXP-141/go.json` · `may_X141.json` · `review/duyet.html` · lượt `run-20261117t233806z-cc40c4` · Andy Tin #2315–#2317 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-x141, 20 ảnh) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 ngưỡng `d_canh` 88 · DT09 quyền `gan_co` · DT21 định nghĩa)
- Hình: [o_goc_mask_X141-07](figs/SC-20261117-24_EXP141/o_goc_mask_X141-07.png)
- ![ô gốc + mask](figs/SC-20261117-24_EXP141/o_goc_mask_X141-07.png)
- Cách đọc: máy đã chạy đủ B1–B8 đọc ngưỡng từ Sổ; cờ đỏ theo thư mục: anomaly 29 / 50 box · good 22 / 88 box (cờ đỏ trên ảnh good chưa chắc sai — khách chấp nhận vết nhỏ). Lớp máy 3 bản: (i) SCR 97 · ABR 32 · DEP 7 → (iii) SCR 96 · ABR 23 · DEP 13 · UNC 4. Chưa có độ đúng — chờ Andy chấm.

### SC-20261117-23 — `[PHIÊN 61 END · SES-61]` Tổng kết: ~55 tin (#2258–#2312) · **QĐ 377 · 378** · tư vấn **CONS-077** (Grok + GPT + GPT cross-check, tổng hợp APPROVED) · EXP-141 v0.3 APPROVED · B0a · **B0b ĐẠT** · B0c (X141) · bảng tổng đặc tả DT00b + hook tự sinh Sổ · 0 CA · 0 USD · 1.542 test · commit `4f5caec` (chưa push)
**Nguồn:** [ALN-SES-20261117-61](../../sessions/2026-11/ALN-SES-20261117-61.md) · [ALN-DAY-20261117](../../daily/2026-11/ALN-DAY-20261117.md) · [EXP-141 v0.3](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (0 biến động; thêm CA-LV-c140f · CA-LV-x141) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT00b · DT15 · `d_canh`)
- Hình: [so_do_thu_nghiem](figs/SC-20261117-20_CONS077/so_do_thu_nghiem.png)
- ![sơ đồ thử nghiệm phiên 61](figs/SC-20261117-20_CONS077/so_do_thu_nghiem.png)
- Cách đọc: phiên dựng xong mọi bước chuẩn bị T52 — tư vấn duyệt (QĐ 377) → README duyệt (QĐ 378) → Sổ = nguồn máy chạy (B0a / B0b, lệch 0 box) → lô X141 khoá (B0c). Việc găng tiếp: màn hình B10 + chạy B1–B8 → Andy chấm ~1 giờ (ALN-353) ∥ T45 video mới. Mở: ALN-354 bộ sinh Sổ làm mất `chuan_anh`.

### SC-20261117-22 — `[QĐ 378 · T52 · EXP-141 B0a / B0b]` Andy duyệt README EXP-141 v0.3 · B0a sửa Sổ (`<LOP>.d_canh` họ vet_tru_vanh · tham số ẩn + bộ gọi lớp vào YAML) · **B0b ĐẠT**: module `ap_chuan` đọc ngưỡng từ Sổ tái lập lô 2 **27 / 5 / 23 / 63, lệch 0 box / lớp / vùng** · 0 USD
**Nguồn:** [QĐ 378](../../source/20261117_andy_aln_qd378_duyet_exp141_v03.md) · [EXP-141 v0.3 §8](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · `runs/ALN-EXP-141/tuong_duong.json` · Andy Tin #2307 / #2308 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (lô 2 X113V2) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 · DT20 `d_canh` · DT00b 16 / 20 khớp)
- Hình: [so_do_thu_nghiem](figs/SC-20261117-20_CONS077/so_do_thu_nghiem.png)
- ![sơ đồ thử nghiệm](figs/SC-20261117-20_CONS077/so_do_thu_nghiem.png)
- Cách đọc: B0b = kiểm "đổi máy, kết quả không đổi" — luật QĐ 372 giờ nằm thật trong Sổ (hết lệch L1 phần ngưỡng); sửa Sổ → máy đổi theo (test). Đạt ≠ luật tốt: độ tốt đo ở bước Andy chấm X141. Phát hiện: bộ gọi lớp dùng 16 chỉ tiêu + 3 hình học (không phải 17) · bộ sinh `ref018_tu_dien.py` làm mất `chuan_anh` (đã khôi phục). Kế: B0c.

### SC-20261117-21 — `[QĐ 377 · T52]` Andy duyệt tổng hợp tư vấn CONS-077 v0.3: thử nghiệm Stage 0 đặc tính kỹ thuật = thiết kế đơn giản (màn hình cờ màu + đồng hồ giây / ảnh · 6 chỉ tiêu + mức đạt · có / không đặc tính máy tự tính) · README EXP-141 v0.2 DRAFT chờ duyệt · PILOT, không nghiệm thu · 0 USD
**Nguồn:** [QĐ 377](../../source/20261117_andy_aln_qd377_duyet_cons077_tong_hop.md) · [CONS-077 tổng hợp v0.3](../../consultations/ALN-CONS-077_20261117_CONSULTATION_REPORT_TONG_HOP_DANH_GIA_DAC_TINH_STAGE0.md) · [EXP-141 v0.2](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · Andy Tin #2301 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (X140F · X141) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 · DT00b)
- Hình: [so_do_thu_nghiem](figs/SC-20261117-20_CONS077/so_do_thu_nghiem.png)
- ![sơ đồ thử nghiệm](figs/SC-20261117-20_CONS077/so_do_thu_nghiem.png)
- Cách đọc: D1 hiện cờ · D2 giây / ảnh đo thật (mốc lô 2 34,9 s → mức ≤ 28 s) · D3 mức đạt: cờ bắt ≥ 75 % · cờ gọn ≤ 50 % · tìm vết ≥ 0,65 · tên lớp ≥ 70 % · D4 20 ảnh pilot · D5 hiện lớp máy · D6 sửa Sổ trước (`d_canh` · 3 tham số ẩn) + kiểm tương đương lô 2 (27 / 5 / 23 / 63). Chạy khi Andy duyệt README v0.2.

### SC-20261117-20 — `[CONS-077 · T52 · tư vấn có trả lời]` Grok + GPT trả lời phiếu "đặc tính kỹ thuật có giúp máy + giảm công người không" · bảng tổng đặc tả Sổ sheet **DT00b** (máy đối chiếu YAML ↔ code: 10 viết cứng · **3 tham số ẩn** · 3 cũ · 1 đọc V2) · Sổ tự sinh lại theo nguồn · RF-DETR đã thấy cả 10 video X141 · 0 USD
**Nguồn:** [CONS-077 phiếu v0.3](../../consultations/ALN-CONS-077_20261117_CONSULTATION_REQUEST_DANH_GIA_DAC_TINH_STAGE0_LINEVUE.md) · [báo cáo tổng hợp v0.1](../../consultations/ALN-CONS-077_20261117_CONSULTATION_REPORT_TONG_HOP_DANH_GIA_DAC_TINH_STAGE0.md) · [ALN-RPT-053 v1.1](../../reports/ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md) · Andy Tin #2259–#2294 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 · X140F · X141) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 · **DT00b**)
- Hình: [so_do_thu_nghiem](figs/SC-20261117-20_CONS077/so_do_thu_nghiem.png)
- ![sơ đồ thử nghiệm CONS-077](figs/SC-20261117-20_CONS077/so_do_thu_nghiem.png)
- Cách đọc: thử nghiệm so nhánh N0 (không đặc tính) với N1 (có đặc tính) trên cùng ảnh. Tư vấn: **N1 phải tách N1a gọi lớp · N1b cờ · N1c nguồn pixel** (GPT) · Reference rà toàn ảnh (vết máy sót) · kết luận từng chức năng HELPS / HURTS / INCONCLUSIVE · GPT / SAM 3 không là câu hỏi lượt này. Claude chọn đo công bằng **công mô phỏng ghép cặp** (giải mâu thuẫn Grok ↔ GPT). V0 mới: RF-DETR `p23` train trên pilot phủ **cả 10 video X141** → ghi `model_video_exposed`. Dataset: thư mục good / anomaly trùng video; cáp B / C không có ảnh anomaly. Chờ Andy duyệt hướng → README EXP-141 v0.2.

### SC-20261117-19 — `[PHIÊN 60 END · SES-60]` Tổng kết: ~79 tin (#2178–#2256) · **QĐ 373–376** · FID-022 v0.1 DRAFT · RPT-051 · RPT-052 · RPT-049 §8 · EXP-141 README DRAFT · **CA-054** · 0 USD · 1.531 test · commit `669642c` · `4e64b39` · `8ae3d70` (chưa push)
**Nguồn:** [ALN-SES-20261117-60](../../sessions/2026-11/ALN-SES-20261117-60.md) · [ALN-DAY-20261117](../../daily/2026-11/ALN-DAY-20261117.md) · [TASK v0.2 §8](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) · [EXP-141](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (0 biến động) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (defect_spec v0.5 · DT15 + bằng chứng)
- Hình: [gantt_task](figs/SC-20261117-19_PHIEN60/gantt_task.png)
- ![gantt phiên 60](figs/SC-20261117-19_PHIEN60/gantt_task.png)
- Cách đọc: kế hoạch giai đoạn 1 LineVue đến nghiệm thu (mã T); việc găng tiếp = T52 / EXP-141 (chờ Andy duyệt README) ∥ T45 video mới. **CA-054:** Claude 4 lần làm / đề xuất việc đã có (V1 ô 09 · G1–G9 · T50 · T09) vì không đọc hết báo cáo cùng chủ đề → máy kiểm "Kết quả cũ đã tra" cho RPT ≥ 051. RPT-049 §8: luật QĐ 372 lô 2 bắt 84 % · nhầm 27 % (mức đoán bừa 73 %).

### SC-20261117-18 — `[T09 · ALN-RPT-052]` Chuẩn "cạnh ≥ 88" kiểm theo video: mức ảnh **không tách** good ↔ anomaly (nhầm good 91 %, AUC 0,54, mọi video) · mức box lô 2 AUC 0,85 (lạc quan) · **DEPOSIT diện tích giữ qua video** (AUC 0,56–0,80) · chuẩn v1.0 chưa chốt được từ số cũ · 0 USD
**Nguồn:** [ALN-RPT-052](../../reports/ALN-RPT-052_20261117_CHUAN_DO_V10_KIEM_THEO_VIDEO/README.md) · Andy Tin #2226 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 · CA-LV-x113) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (cột LineVue)
- Hình: [theo_video](../../reports/ALN-RPT-052_20261117_CHUAN_DO_V10_KIEM_THEO_VIDEO/figs/theo_video.png)
- Cách đọc: thư mục khách chỉ cho ranh giới deposit; scratch / abrasion cần nhãn từng box trải nhiều video (T52) → đề xuất v1.0 "có điều kiện", chờ Andy.
- **[Sửa, Andy Tin #2227]** số này **trùng ALN-RPT-049 §6–§7**; chuẩn **đã chốt = QĐ 372** (Andy chấm hình lô 2, khoá ở mức chấp nhận được) → giữ, không mở lại; đề xuất "v1.0 có điều kiện" BỎ · CA-054.

### SC-20261117-17 — `[QĐ 376 · T50 ✅ · T51]` Danh sách lớp LineVue v1 = LONG_SCRATCH · ABRASION · DEPOSIT + OTHER ("khác → người xem") · 5 lớp còn lại giai đoạn 2 · định nghĩa LineVue vào Sổ V3 (chờ Andy duyệt) · 0 USD
**Nguồn:** [QĐ 376](../../source/20261117_andy_aln_qd376_danh_sach_lop_linevue_v1.md) · Andy Tin #2224 / #2225 · [ALN-RPT-049](../../reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/README.md) · [ALN-RPT-051](../../reports/ALN-RPT-051_20261117_KHAO_SAT_LOP_LINEVUE/README.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003, không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (sheet A: `pham_vi_gd1` · `dinh_nghia_linevue`, defect_spec v0.5)
- Hình: [tong_quan](../../reports/ALN-RPT-051_20261117_KHAO_SAT_LOP_LINEVUE/figs/tong_quan.png)
- Cách đọc: T50 không đo lại (số EXP-140 v0.5); khảo sát lớp đã có ở RPT-049 — Claude lập T50 không tra (RPT-038 T59). Gom cụm cho thấy dữ liệu không tự tách lớp → lớp theo mốc Andy.

### SC-20261117-16 — `[QĐ 375 · Kế hoạch]` Andy duyệt **TASK v0.2 §8** — kế hoạch giai đoạn 1 LineVue đến nghiệm thu (P1–P5 · T50–T53) · ưu tiên T45 (Andy gửi khách) ∥ T50 khảo sát lớp LineVue (Claude, 0 USD) · 0 USD
**Nguồn:** [QĐ 375](../../source/20261117_andy_aln_qd375_duyet_ke_hoach_task_s8.md) · Andy Tin #2223 · [TASK v0.2 §8](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (cột LineVue)
- Hình: [gantt_task](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/figs/gantt_task.png)
- Cách đọc: duyệt §8 ≠ duyệt từng điểm §8.3 (danh sách lớp, chốt chuẩn, README EXP) — vẫn hỏi từng lần.

### SC-20261117-15 — `[QĐ 374 · KIẾN TRÚC — phạm vi]` Chọn **PA 2: giai đoạn 1 chỉ LineVue** (scratch · abrasion · deposit, theo good / anomaly khách) · giai đoạn 2 = Hydro · cáp khác · lớp hiếm · > 8 lớp · ghi SAD v1.6a + CHANGELOG · 0 USD
**Nguồn:** [QĐ 374](../../source/20261117_andy_aln_qd374_pa2_linevue_truoc.md) · Andy Tin #2200–#2205 · [SAD v1.6a](../../../iso/SOFTWARE_ARCHITECTURE.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (LineVue ALN-DS-003; Hydro giữ tham chiếu) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (giai đoạn 1 đọc cột LineVue)
- Hình: [gantt_task](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/figs/gantt_task.png)
- Cách đọc: PA 2 thắng vì có ranh giới good / anomaly (590 / 327 ảnh) + nghiệm thu là video LineVue; PA 1 thiếu "chấp nhận" Hydro, PA 3 lệch khách. Lẫn Hydro trong chuỗi LineVue chỉ 2 chỗ (định nghĩa deposit / welded · `p23` khởi tạo Hydro) — dọn ~1 phiên, chờ Andy nói thời điểm.

### SC-20261117-14 — `[QĐ 373 · Kế hoạch]` Một hệ mã việc duy nhất = T · đường găng TASK §6b0 viết bằng T (T01 ✅ → T02 ✅ → **T35** → T36 → T27) · Gantt sinh máy · G1–G9 / V1–V19 chỉ tham chiếu · FID-022 v0.1 DRAFT · 0 USD
**Nguồn:** [QĐ 373](../../source/20261117_andy_aln_qd373_mot_he_ma_t_gantt.md) · Andy Tin #2190–#2192 · [TASK v0.2 §6b0](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) · [FID-022 v0.1](../../../features/ALN-FID-022_20261117_TRANG_VERIFY_NGUOI.md) · RPT-038 §9b T56 / T57 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (0 biến động) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Hình: [gantt_task](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/figs/gantt_task.png)
- Cách đọc: G1–G9 do Claude tự đặt (phiên 56) khi Andy hỏi thứ tự + Gantt → thêm tên, không thêm việc; nay gỡ. Lỗi hệ thống cùng gốc: TASK §4 / TT sửa tay không máy đồng bộ (FID-000 / 002 APPROVED ghi "chưa viết"; `_14` 131 thay 130) · Word RPT-046 cũ hơn .md không ai nhắc. Việc tiếp = **T35** Gold `_14` (chờ Andy cho dùng `_14`).

### SC-20261117-13 — `[PHIÊN 59 END · SES-59]` Tổng kết: 4 tin (#2173–#2176) · ALN-352 Done → ALN-RPT-050 · 0 QĐ · 0 FID · 0 tư vấn · 0 CA · 0 USD · 1.529 test · chưa commit
**Nguồn:** [ALN-SES-20261117-59](../../sessions/2026-11/ALN-SES-20261117-59.md) · [ALN-DAY-20261117](../../daily/2026-11/ALN-DAY-20261117.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (0 biến động) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Hình: [may_detect_lo2_v5](../../reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/may_detect_lo2_v5.jpg)
- Cách đọc: chuẩn LineVue khoá tạm (QĐ 372) là nền của báo cáo khả thi; việc tiếp = G7 Gold `_14` (chờ Andy) · ALN-350 V1 + V2.

### SC-20261117-12 — `[ALN-RPT-050 · ALN-352]` Báo cáo thử nghiệm phiên 58 + khả thi chạy Hydro + LineVue trên đặc tính kỹ thuật: **có khả thi, chưa dùng được** — ô 09 + chuẩn hoá 10 / 10; luật "là lỗi" theo Sổ mới tách vết ↔ nền · 0 USD
**Nguồn:** [ALN-RPT-050](../../reports/ALN-RPT-050_20261117_BAO_CAO_THU_NGHIEM_PHIEN58_KHA_THI_2_NGUON/README.md) · Andy Tin #2171 / #2175 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-002 · ALN-DS-003) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (`ma_tran_chuan`)
- Hình: [pipeline_2_nguon](../../reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/pipeline_2_nguon.jpg)
- Cách đọc: 3 nguyên nhân gọi gần hết là lỗi (mốc = nền p90 · lỗi khi ≥ 1 lớp vượt, Hydro 7 lớp ≈ 52 % nền vượt theo ước tính · nền cùng ảnh); 5 cách sai + bài học (luật cỡ · vết sáng → abrasion · cạnh thô cho Hydro · box chuyên gia · z cùng ảnh); việc thêm V1–V6 → ALN-350; ưu tiên găng = G7 Gold `_14` (chờ Andy).

### SC-20261117-11 — `[PHIÊN 58 END · SES-58]` Tổng kết: ~110 tin (#2058–#2169) · **QĐ 367–372** · EXP-140 v0.5 DONE · ALN-RPT-049 · chuẩn LineVue v0.2 khoá tạm · mã tập vào lưu đồ · pipeline 2 nguồn (hồ sơ cáp 10 / 10) · 0 CA · 0 USD · chưa commit
**Nguồn:** [ALN-SES-20261117-58](../../sessions/2026-11/ALN-SES-20261117-58.md) · [ALN-DAY-20261117](../../daily/2026-11/ALN-DAY-20261117.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (thêm CA-LV-x113 / m140) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (annotation_spec v0.8)
- Hình: [pipeline_2_nguon](../../reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/pipeline_2_nguon.jpg)
- Cách đọc: 10 mẫu trộn; dòng dưới mỗi ảnh = hồ sơ cáp máy nhận (10 / 10 đúng); xanh = box máy gọi lỗi theo chuẩn riêng nguồn (Sổ V3, z so nền) — 69 / 70 box xanh → mốc z quá nhạy, cần nền theo video (ALN-350).

### SC-20261117-10 — `[QĐ 372 · G5 KHOÁ TẠM]` Chuẩn phân loại lỗi LineVue v0.2 (bản v5): lỗi = năng lượng cạnh ≥ 88 · lớp v0.5 + chặn abrasion · abrasion theo vùng sáng · Andy chấm hình lô 2 · 0 USD
**Nguồn:** [QĐ 372](../../source/20261117_andy_aln_qd372_khoa_chuan_v02.md) · [chuan_v02_khoa.yaml](../../../../configs/chuan_v02_khoa.yaml) · [ALN-RPT-049 §7](../../reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/README.md) · Andy Tin #2140–#2155 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (CA-LV-x113 lô 2) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (ABRASION: sáng + phá vân, cụm → 1 box)
- Hình: [may_detect_lo2_v5](../../reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/may_detect_lo2_v5.jpg)
- Cách đọc: cam = scratch, đỏ = deposit, xanh = abrasion (vùng). Andy: scratch ~70 % · deposit ~60 % · abrasion vùng 1 / 2 đúng, 0 vùng sai. Thử sai trong ngày: luật cỡ (16 % box Andy giữ) · "vết sáng → abrasion" (biến scratch thành abrasion) · structure tensor không tách — đã bỏ.

### SC-20261117-09 — `[ALN-RPT-049]` Báo cáo kiểm tra thư mục good ↔ anomaly LineVue: đúng ở mức ảnh (93 %), không đúng ở mức vết scratch / abrasion (AUC ≤ 0,58); deposit tách (0,74) · chuẩn v0.2 đề xuất · 0 USD
**Nguồn:** [ALN-RPT-049](../../reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/README.md) · Andy Tin #2121 / #2124 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Hình: [tong_hop](../../reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/tong_hop.png)
- Cách đọc: ① mức ảnh Andy khớp thư mục khách · ② chỉ deposit vượt 0,7 · ③ áp chuẩn v0.2 lên `_14`: 69 % ảnh anomaly vs 38 % ảnh good có vết cần vẽ.

### SC-20261117-08 — `[EXP-140 v0.5 DONE · ALN-346]` 917 ảnh · 6.166 box · đủ đặc tính Sổ theo vết: thư mục khách chỉ tách **DEPOSIT** (AUC 0,74 → ngưỡng diện tích ≤ 0,57 sợi², xếp hạng); scratch / abrasion KHÔNG tách (AUC ≤ 0,5) → giữ ngưỡng mốc Andy · spec v0.2 đổi số deposit · 0 USD
**Nguồn:** [EXP-140 §4 v0.5](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) · QĐ 367 / 368 / 369 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003, lô X140F) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (annotation_spec deposit 0,57 sợi², sinh lại)
- Hình: [nguong_theo_lop_v5](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/figs/nguong_theo_lop_v5.png)
- Cách đọc: mỗi hàng một lớp, mỗi cột một thông số; xanh = vết lớn nhất mỗi ảnh good, đỏ = mỗi ảnh anomaly, nét đứt = p90 good. Deposit: đỏ lệch phải rõ; scratch / abrasion: xanh và đỏ trùng nhau.

### SC-20261117-07 — `[QĐ 371 · dữ liệu · lưu đồ v1.7a]` Mã tập QĐ 352 vào code + bảng (E3 = validation, không còn "gold") + ghi mã tập lên đúng ô lưu đồ kiến trúc · 1.529 test xanh · 0 USD
**Nguồn:** [QĐ 371](../../source/20261117_andy_aln_qd371_dong_bo_ma_tap_luu_do.md) · Andy Tin #2107 / #2113 / #2114 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (sinh lại) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Hình: [lưu đồ v1.7a](../KIEN_TRUC_DICH_QD319.png) (v1.6 cũ: `KIEN_TRUC_DICH_QD319_v16.png`)
- Cách đọc: mỗi ô dữ liệu ghi mã tập trong ngoặc vuông — 04 EF (đo công) · 05 CA (hiệu chỉnh, chặn train) · 06 TR / VA (phát triển / validation) · 07 TG (chỉ TG là Gold: v2 = video mới nghiệm thu, v1 = `_14` thử quy trình) · 26 TR (nhãn đã verify) · K0 LG (legacy, v1.5 khoá).

### SC-20261117-06 — `[QĐ 370 · G7 · T35]` Cho máy chạy suy luận nháp B trên lô Gold `G14V1` (130 ảnh đại diện `_14`, TG-LV-v1) để Andy verify — ngoại lệ chặn niêm phong chỉ cho lô GOLD_TG + khong_train + toàn ảnh `_14` · bảng dữ liệu theo mã tập QĐ 352 / 358 · 0 USD
**Nguồn:** [QĐ 370](../../source/20261117_andy_aln_qd370_g7_suy_luan_nhap_b_gold_14.md) · TASK v0.2 §6b0 G7 · Andy Tin #2103–#2112 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (sheet 7 TG-LV-v1 · sheet 9 thêm CA-LV-x113 lô 1 / 2 + CA-LV-m140) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (annotation_spec v0.8)
- Sửa `e1.py` + `stage1_lo.py`: lô khác vẫn chặn `_09` / `_14`; lô GOLD_TG sai điều kiện → dừng (đã bắt 1 ảnh old_defect lẫn do Claude lọc `endswith("14")` → lô làm lại 130 ảnh: good 94 · anomaly 36).
- DATASET_TABLE: chữ vai trò cũ (GOLD_V1_LIMITED / EFFORT_PILOT) → mã TG-LV-v1 / EF-LV-p09; sheet 9 phần chia theo mã tập; 3 bộ nhãn mới mã CA (chặn train) — Claude gán nhầm TR lúc đầu, đã sửa.

### SC-20261117-05 — `[QĐ 369 · G5 TẠM · spec v0.2]` Ngưỡng chấp nhận theo lớp vào quy chuẩn (annotation_spec v0.8): scratch rộng < 0,33 · abrasion rộng ≤ 0,43 · deposit theo cỡ ≤ ~0,4 sợi² · ánh sáng nhận lớp, cỡ quyết mức · G7 lô `G14V1` 131 ảnh · 0 USD
**Nguồn:** [QĐ 369](../../source/20261117_andy_aln_qd369_spec_v02_nguong_tam.md) · [EXP-140 §2c](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) · [EXP-113 §6C](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · Andy Tin #2087–#2102 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (annotation_spec v0.8, sinh lại)
- Mốc Andy: scratch good 9 / anomaly 10 · abrasion good 14 / anomaly 8 · deposit good 6 (5 dùng) / anomaly 17 (`moc_lop_andy_20261117.json`). Số v0.4; v0.5 (917 ảnh, đủ đặc tính) chạy nền → thay số.
- G7: lô `G14V1` (131 ảnh đại diện `_14`, GOLD_TG) — `stage1_lo nhap` dừng do chặn video niêm phong → chờ Andy.

### SC-20261117-04 — `[EXP-113 Bước C · G5 · T02]` Danh mục bất đồng máy ↔ Andy (lô 1 + 2): lô 1 D1 bỏ 20 (19 trong good) · **D3 đổi lớp 28** (scratch → abrasion 13 / deposit 10) · D5 sửa box 16 (Andy dài ×1,38) → 3 đề xuất spec v0.2 chờ Andy · 0 USD
**Nguồn:** [EXP-113 §6C](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · TASK v0.2 §6b0 G5 · Andy Tin #2080 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003, lô X113V1 / V2) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (annotation_spec)
- Hình: [D3 lô 1](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/figs/buoc_c/tam_lo1_D3.jpg)
- Cách đọc: khung đỏ = box máy gọi lớp X, chữ dưới = lớp máy > lớp Andy. Dấu tối ngắn gọn Andy gọi DEPOSIT, dấu sáng / xơ gọi ABRASION — máy gọi cả hai là LONG_SCRATCH. Cỡ một mình không tách (scratch ngắn < 1,5 sợi Andy vẫn giữ 28 / 44).

### SC-20261117-03 — `[QĐ 368 · EXP-140 v0.5]` Ngưỡng = mức phù hợp đại đa số ảnh good (p90 vết lớn nhất / ảnh) · luôn ra ngưỡng · đo nhanh `_04` / `_05`: good ↔ anomaly AUC 0,57 / ≈ 0,5 · 0 USD
**Nguồn:** [QĐ 368](../../source/20261117_andy_aln_qd368_nguong_theo_dai_da_so_good.md) · [EXP-140](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) §2b · Andy Tin #2061–#2077 · [SO_DO_ANH_ANDY_DAN](../SO_DO_ANH_ANDY_DAN.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Andy gửi 7 mốc abrasion `_04` + 1 `_05`. Đo nhanh nửa cáp toàn video: `_04` 169 ảnh AUC 0,57 (ảnh good mốc hạng 92 % trong good → lẫn) · `_05` 140 ảnh AUC ≈ 0,5 (abrasion cục bộ bị pha loãng → đo nhanh không dùng được, chờ đo theo vết). 2 khung `_04` anomaly có sợi mảnh sáng lạ (nghi sợi bung).
- Andy: James chia cảm tính → ngưỡng = phù hợp đại đa số good. Code `phan_tich_v5` sửa theo QĐ 368 trước khi có số. Đo vết lô X140F đang chạy (nháp B 6.166 box / 915 ảnh).

### SC-20261117-02 — `[QĐ 367 · EXP-140 v0.5 APPROVED]` Ngưỡng vết chấp nhận THEO LỚP: đo từng vết ~940 ảnh (sàn good p95 · trần anomaly) · mốc Andy abrasion / scratch good · 0 USD
**Nguồn:** [QĐ 367](../../source/20261117_andy_aln_qd367_duyet_exp140_v05.md) · [EXP-140](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) §2b · Andy Tin #2060–#2065 · RPT-038 §9b T53 · [SO_DO_ANH_ANDY_DAN](../SO_DO_ANH_ANDY_DAN.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 qua manifest · ALN-DS-010 345 box lớp) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Andy: thư mục `good` của James chấp nhận nhiều vết mà ngưỡng hiện tại bắt → nâng ngưỡng theo từng lớp bằng số đo. Mốc đo nhanh: abrasion good `_04` không nổi hơn nền (cạnh 63 vs 71) · scratch good `_09` vạch 0,4–0,8 sợi, rộng ≤ 0,07 sợi (`_09` = EF, chỉ minh hoạ).
- Kế hoạch: lô X140F → nháp B → SAM 3 → từng vết + lớp (EXP-138 fit đủ 345 box) → sàn / trần / AUC theo lớp; luật ẩn ≥ 0,85 · xếp hạng 0,70–0,85. Kết quả: chờ chạy (ALN-346).

### SC-20261117-01 — `[Stage 0 lô 2 · ALN-347]` Andy duyệt 118 / 125: **Đúng 27 %** (lô 1: 83 %) · 34,9 s / ảnh (−26 %) · cờ NGHI NẶNG Đúng 40 % vs 25 % · 0 USD
**Nguồn:** [EXP-113](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · [QĐ 366](../../source/20261116_andy_aln_qd366_xep_hang_nghi_nang_lo2.md) · Andy Tin #2054 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 qua manifest) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Hình: [trang_lo2](figs/SC-20261116-31_LO2/trang_lo2.png) (trang Andy đã duyệt)
- ![lo2](figs/SC-20261116-31_LO2/trang_lo2.png)
- **Stage 0 lô 2 — Andy duyệt** (Tin #2054, `verify_ket_qua.json` 00:10 UTC 17/11) → `phan_tich_v2.py` (run-20261117t001044z-7cb039, 0 USD) → `runs/ALN-EXP-113/verify_v2/phan_tich_v2.json`: xét 118 / 125 · **Đúng 32 (27 %)** · Sai 86 · đổi lớp 5 · sửa box 16 · **34,9 s / ảnh** (lô 1: Đúng 83 % · 47,2 s / ảnh). Cờ NGHI NẶNG: box có cờ Đúng **6 / 15 (40 %)** · box không cờ 26 / 103 (25 %); ảnh có cờ 21 / 68 box Đúng (31 %) · ảnh không cờ 11 / 50 (22 %) → cờ nâng tỉ lệ đúng ít (+15 điểm %), **chưa đủ dùng lọc**. Tỉ lệ Đúng giảm mạnh so lô 1 nhiều khả năng do **Andy đổi chuẩn** sau tranh luận Tin #2033–#2044 (vết nhỏ khách chấp nhận → Sai) — hai lô không so trực tiếp được về độ đúng.

### SC-20261116-32 — `[PHIÊN 56 END · SES-56]` Tổng kết: 84 tin (#1970–#2053) · **QĐ 360–366** · Stage 0 chạy thật (lô 1 Đúng 83 %, 47 s / ảnh) · EXP-140 ngưỡng NẶNG AUC 0,80 · lô 2 dựng · 0 CA · 0 USD · 1.529 test xanh · commit `fd021f2` (+ phần sau chưa commit)
**Nguồn:** [ALN-SES-20261116-56](../../sessions/2026-11/ALN-SES-20261116-56.md) · [ALN-DAY-20261116](../../daily/2026-11/ALN-DAY-20261116.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (0 biến động) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (mới)
- Hình: [stage0_lo1](figs/SC-20261116-32_P56/stage0_lo1.png) · [nguong_v4](figs/SC-20261116-32_P56/nguong_v4.png)
- ![lo1](figs/SC-20261116-32_P56/stage0_lo1.png)
- ![v4](figs/SC-20261116-32_P56/nguong_v4.png)
- Cách đọc: trái — lô 1, box Andy Đúng / Sai theo điểm RF và bề rộng (box Sai rộng hơn); phải — 4 mức Andy xếp: NẶNG có vết rộng / tổng diện tích lớn hơn, NHẸ ≈ CHẤP NHẬN.
- Hành trình: verify 1H Hydro → chấm 4H → box GT Hydro 35 % trượt (T50) → GT = máy đề xuất + người verify (T51) → bỏ vẽ mù / bẫy (QĐ 360–363) → trang duyệt nhanh (Andy: "phức tạp quá") → lô 1 → good / anomaly + 4 mức Andy → EXP-140 v0.3 hỏng → v0.4 SAM 3 → lô 2 xếp hạng (QĐ 366).
- Andy phản biện đúng: T50 (thước box Hydro) · T52 phần CRUSHED · T53 ("trầy nhiều" không phải lỗi) · độ phức tạp trang (Tin #2011 / #2018).
- Việc kế: ALN-347 Andy duyệt lô 2 · ALN-346 EXP-140 bước 3 · commit / push · chờ Andy ALN-348 Hydro · FID-024.

### SC-20261116-31 — `[QĐ 366]` Stage 0 lô 2: 20 ảnh mới · nháp B 125 box · xếp hạng NGHI NẶNG (ngưỡng EXP-140 v0.4) — 15 box / 11 ảnh bị cờ · 0 USD
**Nguồn:** [QĐ 366](../../source/20261116_andy_aln_qd366_xep_hang_nghi_nang_lo2.md) (Andy Tin #2049) · [EXP-113](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · [EXP-140](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 qua manifest, kiểm sha) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Hình: [trang_lo2](figs/SC-20261116-31_LO2/trang_lo2.png)
- ![lo2](figs/SC-20261116-31_LO2/trang_lo2.png)
- `stage1_lo.py chon --lo X113V2 --seed 1132` (run-20261116t235023z-1b19ad) → nháp B **125 box** → `dung_goi_v2.py` (run-20261116t235152z-75901e, 0 USD): SAM 3 đo vết trong box; cờ **box nghi nặng 15 / 125** · **ảnh nghi nặng 11 / 20** (tổng ≥ 3,6 sợi² hoặc có box rộng ≥ 0,35 sợi) → `runs/ALN-EXP-113/verify_v2/duyet.html` (ảnh nghi nặng xếp đầu, nhãn đỏ "NGHI NẶNG"). Lưu ý: 11 / 20 ảnh bị cờ (ngưỡng tổng diện tích không chọn lọc lắm); ảnh chụp xa (vd X113V2-13, cáp nhỏ, nhiều nền / giá kẹp) có thể cờ sai — Andy xét sẽ cho số. Chờ Andy duyệt → so lô 1.

### SC-20261116-30 — `[QĐ 365 · EXP-140 v0.4]` Đo vết bằng SAM 3 trong box nháp B — NẶNG tách khỏi chấp nhận AUC 0,80 (tổng diện tích) / 0,79 (bề rộng) → xếp hạng, chưa lọc · NHẸ ≈ chấp nhận · 0 USD
**Nguồn:** [QĐ 365](../../source/20261116_andy_aln_qd365_exp140_v04_sam3.md) (Andy Tin #2043) · [EXP-140](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) · Andy Tin #2044–#2046 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 qua manifest, kiểm sha) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (`muc_do`)
- Hình: [nguong_theo_muc_v4](figs/SC-20261116-30_EXP140V4/nguong_theo_muc_v4.png)
- ![v4](figs/SC-20261116-30_EXP140V4/nguong_theo_muc_v4.png)
- **v0.4 (QĐ 365) — SAM 3 trong box nháp B không cổng** (lô X140M: 120 ảnh, 804 box, 0 USD; `ket_qua_v4.json`): phép đo **hợp lý** — A041 (deposit NẶNG) vết rộng p90 **0,98 sợi** · diện tích 3,2 sợi²; abrasion good rộng ~0,2 sợi. AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): **tổng diện tích 0,80** (ngưỡng 3,6 sợi²: bắt 22 / 29 NẶNG · nhầm 11 / 66 chấp nhận · NHẸ 5 / 25) · **rộng vết dày nhất p90 0,79** (≥ 0,35 sợi: 24 / 29 · nhầm 23 / 66) · diện tích max 0,75 · dài max 0,70 · tối max 0,62 · sáng max 0,43 · số vết 0,51 (vô nghĩa: top 7 / ảnh). **NHẸ ↔ chấp nhận ≈ 0,40** — NHẸ không khác CHẤP NHẬN theo mọi thông số. Ngoại lệ chấp nhận có số to: G114 (chuỗi chấm sáng) diện tích 5,1 · sáng 17. Nhóm Andy: good / abrasion (13) ↔ anomaly / abrasion giống good (3): như nhau về cỡ (rộng p90 0,28 / 0,33 · tổng 2,5 / 2,0), nhóm anomaly tối / sáng hơn chút (tối 6,3 / 9,1 · sáng 5,5 / 9,2) — n = 3, chỉ tín hiệu. **Theo luật đặt trước: AUC tốt nhất 0,80 ∈ [0,70; 0,85) → XẾP HẠNG, không lọc** (lọc ở 3,6 sợi² sẽ ẩn 7 / 29 NẶNG)

### SC-20261116-29 — `[QĐ 364 · EXP-140]` Ngưỡng vết theo mốc 4 nhóm Andy xếp (120 ảnh) — **phép đo khối pixel hỏng, chưa kết luận** · 0 USD
**Nguồn:** [QĐ 364](../../source/20261116_andy_aln_qd364_duyet_exp140.md) (Andy Tin #2042) · [EXP-140](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) · RPT-038 T53 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 qua manifest, kiểm sha) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (`muc_do` light / important)
- Hình: [nguong_theo_muc](figs/SC-20261116-29_EXP140/nguong_theo_muc.png)
- ![nguong](figs/SC-20261116-29_EXP140/nguong_theo_muc.png)
- Mốc Andy: NẶNG 29 · NHẸ 25 · CHẤP NHẬN 50 · SẠCH 16 (thư mục khách khớp ≈ 93 %). run-20261116t232011z-cf4a67 (0 USD; mask dải cáp bổ sung 67 ảnh bằng dai_cap_065) → `runs/ALN-EXP-140/ket_qua.json` · hình trên. AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): rộng vết max 0,81 · rộng p90 0,77 · diện tích max 0,71 · dài max 0,71 · tổng diện tích 0,77 · số vết 0,79; NHẸ ↔ chấp nhận 0,58–0,62. **PHÉP ĐO HỎNG — không dùng làm ngưỡng:** (1) bề rộng vết đo được chỉ 0,01–0,2 sợi (1–10 px) — khối `nen_theo_soi_v3` ra **viền / chấm mảnh**, không ra mảng vết (A041: mảng deposit ~1 sợi đo thành 1 vết 0,02 sợi², rộng 0,015 sợi); (2) **36 / 120 ảnh không có box RF** (G085, G107, G102 …) vì RF ALN-282 có cổng cả ảnh 0,3 → không đo được vết nào. Theo luật đặt trước: số rơi vùng 0,70–0,85 nhưng phép đo không phản ánh "vết dày" → **KHÔNG kết luận ngưỡng**. Đề xuất v0.4: box = nháp B không cổng (QĐ 311) chạy lại trên 120 ảnh · vết = mask SAM 3 trong box (4H Hydro: SAM bám hơn khối, IoU 0,50 / 0,09) → đo lại

### SC-20261116-28 — `[Stage 0 lượt 1]` Andy duyệt 115 / 136 đề xuất nháp B trên 20 ảnh LineVue: **Đúng 83 %** · đổi lớp 28 · 47 giây / ảnh · 0 USD
**Nguồn:** [EXP-113](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · Andy Tin #2016–#2031 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 qua manifest, kiểm sha) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Hình: [stage0_v1_diem_be_rong](figs/SC-20261116-28_STAGE0V1/stage0_v1_diem_be_rong.png)
- ![stage0](figs/SC-20261116-28_STAGE0V1/stage0_v1_diem_be_rong.png)
- **Stage 0 lượt 1 — Andy duyệt nhanh** (Andy Tin #2031, `verify_ket_qua.json` 21:50 UTC, chép từ Downloads) → `phan_tich_v1.py` (run-20261116t215050z-6ba521, 0 USD) → `runs/ALN-EXP-113/verify_v1/phan_tich_v1.json` · hình trên: xét **115 / 136** (21 chưa xét, ảnh 01–05 · 08) · **Đúng 95 (83 %)** · Sai 20 · đổi lớp 28 / 95 (SCR → ABR 13 · SCR → DEP 10 · ABR → DEP 3 · ABR → SCR 2) · sửa box 16 · ảnh còn sót 0 · **47 giây / ảnh** (944 s). **Cờ EXP-081 trên lô này SAI:** 22 box bị cờ → Andy Đúng 19 · Sai 3 → không dùng cờ cho LineVue lô này. **Ngưỡng (Andy Tin #2024):** điểm RF Đúng p50 0,25 · Sai p50 0,09 (AUC 0,70) — nâng ngưỡng mất box Đúng nhanh (≥ 0,1: giữ 72 / 95 Đúng, bỏ 11 / 20 Sai; ≥ 0,3: giữ 35 / 95); **bề rộng box tách tốt hơn**: Sai rộng hơn (p50 0,81 vs 0,36 sợi) — rộng ≤ 0,8 sợi giữ 90 / 95 Đúng, bỏ 10 / 20 Sai. Điểm RF thấp do model train Hydro (khác miền)
- Trang duyệt nhanh `scripts/trang_duyet_nhanh.py` (Andy Tin #2018–#2023). Còn: 21 đề xuất chưa xét · thêm Hydro (B15, chờ Andy).

### SC-20261116-27 — `[QĐ 363]` Bỏ đề xuất bẫy — trang verify = lượt chạy Stage 0 (20 ảnh LineVue · 136 đề xuất nháp B · 0 USD)
**Nguồn:** [QĐ 363](../../source/20261116_andy_aln_qd363_bo_bay_may_de_xuat.md) (Andy Tin #2016) · [EXP-113](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 qua manifest, kiểm sha) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Hình: [4h_tong_hop](figs/SC-20261116-23_EXP139/4h_tong_hop.png) (nền kết quả máy; trang verify chưa có kết quả)
- ![4H](figs/SC-20261116-23_EXP139/4h_tong_hop.png)
- Chuỗi: `stage1_lo.py chon` (seed 113, 20 ảnh, 12 lượt quay) → `nhap` nháp B (QĐ 311) 136 box → lớp gợi ý DINOv2 logistic (345 box Andy) → trang verify box + lớp (thanh lớp cạnh box, kéo mép giãn). Chờ Andy verify.

### SC-20261116-26 — `[QĐ 362]` EXP-113 v1.3 thu gọn "vừa đủ chạy Stage 0": 20 ROI · bỏ V1r · bỏ Bước D · đường găng G1–G9 · 0 USD
**Nguồn:** [QĐ 362](../../source/20261116_andy_aln_qd362_exp113_thu_gon_stage0.md) (Andy Tin #2006–#2007) · [EXP-113](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · [TASK v0.2 §6b0](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Hình: [4h_tong_hop](figs/SC-20261116-23_EXP139/4h_tong_hop.png) (kết quả máy hiện có — nền cho bước G7)
- ![4H](figs/SC-20261116-23_EXP139/4h_tong_hop.png)
- Bớt chờ 48 giờ + ~3 giờ công Andy. Đánh đổi: spec v0.2 chưa xác nhận trên video khác · không đo intra-rater hình học.

### SC-20261116-25 — `[QĐ 361 · ALN-344]` Andy duyệt README EXP-113 v1.2 (verify đề xuất máy + đề xuất bẫy) · 0 USD
**Nguồn:** [QĐ 361](../../source/20261116_andy_aln_qd361_duyet_exp113_v12.md) (Andy Tin #2000 "duyệt") · [EXP-113 §3.0](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ROI từ TR-LV, không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- Hình: [4h_minh_hoa](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/figs/4h_minh_hoa.png) (kiểu lỗi máy thật — tham chiếu khi dựng bẫy T1 / T4)
- ![4h_minh_hoa](figs/SC-20261116-23_EXP139/4h_minh_hoa.png)
- Việc tiếp: ALN-345 T01 trang verify chế độ bẫy + test lọc bẫy → Bước 0 / 0b → 30 ROI → Andy V1.

### SC-20261116-24 — `[QĐ 360 · ALN-343]` EXP-113 bỏ vẽ mù → verify đề xuất máy + đề xuất bẫy (v1.2 DRAFT) · thước box 3 câu vào code chấm EXP-139 · 0 USD
**Nguồn:** [QĐ 360](../../source/20261116_andy_aln_qd360_bo_ve_mu_exp113_de_xuat_bay.md) (Andy Tin #1999 "ok") · [EXP-113 §3.0](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · [EXP-139](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/README.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (bẫy T2 / T3 lấy `khong_nham_voi` / `anh_am`)
- Hình: [4h_tong_hop](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/figs/4h_tong_hop.png) (thước box 3 câu chạy trên cùng 29 vết)
- ![4H](figs/SC-20261116-23_EXP139/4h_tong_hop.png)
- QĐ 360: bỏ lượt B / B1r · bẫy T1 vị trí · T2 lớp · T3 âm khó · T4 hình dạng ≈ 20 % · cờ bắt bẫy < 0,70 · bẫy lọc khỏi mọi nhãn. README v1.2 DRAFT chờ Andy duyệt (ALN-344, QĐ 109).
- Thước box 3 câu (Andy Tin #1993 / #1999): `bam_pixel.box_3_cau` (chạm vết · phủ ≥ 0,9 · box ≤ 2 × box sát GT; ngưỡng đề xuất) + 4 test · 4H run-20261116t200858z-cb004c: ĐẠT SAM 3 20 / 29 (CRUSHED 10 / 15 · DEPOSIT 2 / 2 · SCRATCH 8 / 12) · khối 14 / 29.

### SC-20261116-23 — `[EXP-139 1H + 4H · kiểm code]` Andy verify 29 vết Hydro (26 Đạt · 3 Sửa, 9,5 phút) → chấm máy: SAM 3 IoU p50 0,36–0,51 · khối pixel 0,09–0,15 · 0 USD
**Nguồn:** [EXP-139 v0.3](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/README.md) · Andy Tin #1971–#1984 · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-002 `TR-HY` qua registry, kiểm sha) · đặc tả = [Sổ đặc tính REF-018 V3](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (sheet A v0.4 `pixel_bang_chung`)
- ALN-342: trang verify `trang_verify_1h.py` (gốc ↔ mask cạnh nhau, tắt lớp, link ảnh gốc) + `nhan_verify_1h.py` → `rp_hy_v1.json` (29 verified: SCRATCH 12 · CRUSHED 15 · DEPOSIT 2). Tiêu chí Đạt = theo Sổ (Andy Tin #1978); ~30 vết = kiểm code (Tin #1981).
- 4H `cham_4h.py` (run-20261116t193010z-8cc8a7): phủ vết SAM 3 29 / 29 · khối 28 / 29. IoU p50 SAM 3 / khối: CRUSHED 0,50 / 0,09 · DEPOSIT 0,51 / 0,13 (n = 2) · SCRATCH 0,36 / 0,15; SCRATCH skeleton recall 0,46 / 0,34. EXPLORATORY / PRELIMINARY — không dùng làm số cổng.
- Hình: [4h_tong_hop](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/figs/4h_tong_hop.png) · [4h_minh_hoa](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/figs/4h_minh_hoa.png)
- ![4H](figs/SC-20261116-23_EXP139/4h_tong_hop.png)
- Còn: 4 lớp chưa có Reference (BROKEN / WELDED / SPACED / BENT) · Q3a chưa chạy · lượt run-20261116t191933z-0b90fd bị dừng (quá chậm, đã sửa cắt vùng).
- Andy Tin #1987 (thước box Hydro): 976 cặp box + mask chuyên gia — box sát mask vs box GT Hydro IoU p50 0,60, **35 % < 0,5** → thước IoU box Hydro chấm trượt ~1 / 3 câu trả lời hoàn hảo; chấm định vị nên dùng mask đã verify (RPT-038 T50).
- Andy Tin #1986 (dung sai mép ±20 % bề rộng vết, `bam_pixel.iou_dung_sai`): IoU SAM 3 CRUSHED 0,50 → 0,54 · SCRATCH 0,36 → 0,38 — lỗi chủ yếu là tô DƯ xa / sai vùng, không phải lệch mép (run-20261116t194048z-f6795d).
- Andy Tin #1985 (mức box): box sát mask Reference dư 55 % (CRUSHED) · 69 % (DEPOSIT) · 84 % (SCRATCH); box IoU máy ↔ Reference p50 0,62–0,86 — nhưng máy chạy trong box chuyên gia → không đo khả năng tìm vết (run-20261116t193520z-6e3660).

### SC-20261116-22 — `[PHIÊN 55 END · SES-55]` Tổng kết: 39 tin (#1930–#1968) · **QĐ 353–359** · gói GT APPROVED · code gói GT (4 module, 81 test mới) · EXP-139 Bước 0 + 2H · CONS-076 · 0 CA · 0 USD · 1.486 test xanh · commit `c839c61` · `f12ad8a` (+ phần cuối chờ Andy)
**Nguồn:** [ALN-SES-20261116-55](../../sessions/2026-11/ALN-SES-20261116-55.md) · [ALN-DAY-20261116](../../daily/2026-11/ALN-DAY-20261116.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (mã tập từ registry, 0 biến động) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (sheet A v0.4)
- Hành trình: cross-check AI từng tài liệu → Claude thẩm định (bác ý AI sai / trùng) → QĐ 353–358 → rà đồng bộ → QĐ 359 duyệt → code (mã tập · thước · bám pixel · hướng cáp) → EXP-139 chạy máy Hydro (khối 16 → 87 / 92 sau chuẩn hoá hướng).
- Andy phản biện đúng 3 lần (RPT-038 T48 vẽ mù · T49 dùng lại code xoay cũ · nhảy việc khi gói chưa code xong).
- Việc kế: ALN-342 trang verify → Andy verify 1H → chấm 4H · ALN-341 · Waiting Andy ALN-343.

### SC-20261116-21 — `[ALN-340 · code gói GT]` mã tập + chặn rò theo mã · chỉ số bám pixel EXP-139 Bước 0 (canary K1–K8) · 0 USD · 1.428 test xanh
**Nguồn:** [FID-002 v0.7](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · [EXP-139 v0.3](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/README.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (sheet 2 / 7 đọc mã từ registry, 0 biến động) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- `src/autoline/ma_tap.py` + `tests/test_ma_tap.py` · `gold_registry.yaml` `video_ma_tap` (18 video) · `_09` ra khỏi `gold_videos` (vẫn chặn qua vai EF) · `leak_guard` luật mã tập — so 30 thư mục train cũ: 0 thay đổi sau khi thêm `e2` vào lịch sử CA (4 ảnh old đã train ở EXP-027 `dataset_p23e2`; FID-002 đếm sót).
- `src/autoline/bam_pixel.py` + `tests/test_bam_pixel.py`: K1–K8 xanh; skeleton Zhang–Suen tự cài (không có scikit-image).
- Còn: mẫu Hydro seed 139 · SAM 3 / khối trên mẫu · FID-022 trang verify.

### SC-20261116-20 — `[QĐ 359 · GÓI GT APPROVED]` Andy duyệt cả gói (FID-002 v0.7 · FID-000 v1.0 · EXP-113 v1.1 · EXP-139 v0.3 · lưu đồ v1.7) theo khuyến nghị + commit · 0 USD
**Nguồn:** [QĐ 359](../../source/20261116_andy_aln_qd359_duyet_goi_gt.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (mã tập mới đăng ký ở ALN-340) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (v0.4)
- Hành trình phiên 55: cross-check Copilot / Grok / GPT trên từng tài liệu → Claude thẩm định (bác 9 ý AI sai / trùng) → QĐ 353–358 → rà đồng bộ → QĐ 359.
- Việc tiếp: ALN-340 code `ma_tap` + canary + EXP-139 Bước 0 → Hydro · ALN-341 đồng bộ ISO / bộ FINAL + PNG v1.7.

### SC-20261116-19 — `[QĐ 358 · rà đồng bộ gói GT]` Rà gói GT (Tin #1953): sửa 6 lệch ghi chép (RPT-046 §0 · TASK · backlog · pipeline_map · SAD tên cũ · FID-000 đầu trang) + 2 thiếu sót Andy quyết: mã RP-LV-v1 / CA-LV-x113 · T48 dùng lại RP-HY-v1 · 0 USD
**Nguồn:** [QĐ 358](../../source/20261116_andy_aln_qd358_ma_tap_rp_lv_ca_x113_t48.md) · [FID-002 v0.7](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · [KE_HOACH v1.6](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (mã mới đăng ký khi code sau duyệt) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Word KE_HOACH v1.6 + TASK v0.2 sinh lại.
- Sau duyệt gói: thay lưu đồ v1.5 → v1.7 kéo theo SRS · SAD · bộ FINAL · CLAUDE.md · BAN_DO cùng lượt (QĐ 93); chưa có công cụ PNG.

### SC-20261116-18 — `[QĐ 357 · lưu đồ v1.7 NHÁP]` Sửa 10 chỗ theo GPT cross-check + 3 lỗi GPT sót — Reference tách khỏi luồng chạy (ô 14s) · cổng 1 / 2 / tổng riêng · PASS theo lớp × miền × cáp · 0 USD
**Nguồn:** [QĐ 357](../../source/20261116_andy_aln_qd357_sua_luu_do_v17.md) · [GPT](../../consultations/ALN-CONS-075/gpt_crosscheck_luu_do_v17_20261116.md) · [lưu đồ v1.7 nháp](../KIEN_TRUC_DICH_QD319_v17_DRAFT.mmd) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- GPT 6 P0 đúng; Claude thêm: ô 15 tên trạng thái cũ (QĐ 337) · ô 07 / 38 trùng mã TG-LV-v2 · ô 30 chưa theo M11.
- Chưa xuất PNG; bản hiện hành v1.5 giữ tới khi Andy duyệt v1.7.

### SC-20261116-17 — `[QĐ 356 · EXP-139 v0.3]` README đo bám pixel sửa 14 chỗ theo CONS-076 + phản biện Andy — cổng sau Hydro · bỏ khoanh mù · verify chéo nguồn · giao thức chỉ số + canary · không cấp quyền PREFILL · 0 USD
**Nguồn:** [QĐ 356](../../source/20261116_andy_aln_qd356_sua_exp139_sau_cons076.md) · [CONS-076 REPORT v0.2](../../consultations/ALN-CONS-076_20261116_CONSULTATION_REPORT_TONG_HOP_DO_BAM_PIXEL_EXP139.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi; `RP-HY-v1` / `RP-LV-v1` đăng ký khi chạy) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (v0.4, không đổi)
- [README EXP-139 v0.3](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/README.md): §3 1H verify Hydro · 1L verify chéo · §3a giao thức (AREA_MASK / THIN_STRUCTURE / RELATIONAL_GEOMETRY) · §3b canary K1–K8 · §4 hai trục, nhãn định hướng · §7 cổng sau Hydro.
- Andy phản biện đúng (RPT-038 T48): luồng verify mask chưa chạy lần nào; khoanh mù trùng EXP-113 B2.
- Kế: Andy duyệt README EXP-139 (cùng gói GT) → Bước 0 → Hydro.

### SC-20261116-16 — `[CONS-076 · tư vấn có trả lời · EXP-139]` Grok + GPT trả lời phiếu đo bám pixel — báo cáo tổng hợp v0.1, phương án README v0.3 (14 chỗ) chờ Andy · 0 USD
**Nguồn:** [phiếu](../../consultations/ALN-CONS-076_20261116_CONSULTATION_REQUEST_DO_BAM_PIXEL_EXP139.md) · [báo cáo](../../consultations/ALN-CONS-076_20261116_CONSULTATION_REPORT_TONG_HOP_DO_BAM_PIXEL_EXP139.md) · [Grok](../../consultations/ALN-CONS-076/grok_20261116.md) · [GPT](../../consultations/ALN-CONS-076/gpt_20261116.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Cả hai AI: đồng ý hướng, **không** cấp quyền PREFILL từ ngưỡng V3 trên ≤ 15 vết / lớp; lộ trình Andy "Hydro trước → xem số → quyết LineVue" giữ.
- GPT bắt 3 lỗi Claude (OR ở mức TẠM · §3a chưa tái lập · suy "không có vết 1–3 px" từ trung vị); Grok 1 lỗi nguyên tắc (lọc theo diện tích Reference) — bác.
- Kế: Andy duyệt §4 → README EXP-139 v0.3 → duyệt README → chạy Hydro.

### SC-20261116-15 — `[QĐ 355 · EXP-113 v1.1 · Sổ đặc tính v0.4]` Sửa 13 chỗ sau cross-check Copilot + GPT — định nghĩa pixel 3 vùng vào Sổ · neo B2 theo proposal + đối chứng B1r · provenance tách / gộp · test V1–V15 · 0 USD
**Nguồn:** [QĐ 355](../../source/20261116_andy_aln_qd355_sua_exp113_sau_crosscheck.md) · [Copilot](../../consultations/ALN-CONS-075/copilot_crosscheck_exp113_20261116.md) · [GPT](../../consultations/ALN-CONS-075/gpt_crosscheck_exp113_20261116.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (**sheet A v0.4: +3 cột pixel**, sinh lại, `--check` khớp)
- [README EXP-113 v1.1](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md): §2.13 viết lại (a2 ba vùng · a3 chồng lấn · d2 năng lực có nguồn · e Gold `machine_assisted` · g provenance) · §3.1 B1r + B2 vai · §3.5 neo 3 loại − B1r · §3.3 ba loại đồng thuận · §4 V1–V15 · §5 câu 8–9.
- Thẩm định: GPT trả lời đủ 8 câu, bắt 3 lỗi Copilot sót (trộn 3 vùng · luật ghép neo · provenance tách / gộp); Copilot đề xuất Gold không xem máy — bác (QĐ 351). Claude tự sửa nhận định "neo = cận dưới".
- Kế: Grok kiểm bản sửa (tuỳ) → Andy duyệt gói GT (FID-002 v0.7 · FID-000 v1.0 · EXP-113 v1.1).

### SC-20261116-14 — `[QĐ 354 · FID-000 v1.0 §3.16]` Sửa 14 chỗ sau cross-check GPT (2 bản) + Grok — trạng thái từng cổng + tổng · B4 chép nguyên · M6 theo nguồn box · N12 ↔ M7 · M11 mức bằng chứng · canary C41–C63 · 0 USD
**Nguồn:** [QĐ 354](../../source/20261116_andy_aln_qd354_sua_fid000_sau_crosscheck.md) · [GPT chính thức](../../consultations/ALN-CONS-075/gpt_crosscheck_fid000_chinh_thuc_20261116.md) · [Grok](../../consultations/ALN-CONS-075/grok_crosscheck_fid000_20261116.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (không đổi) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi; M11 đọc sheet A)
- [FID-000 §3.16](../../../features/ALN-FID-000_20261029_THUOC_DO.md): bảng 3.16a trạng thái tổng · 3.16b N12 ↔ M7 · 3.16c tập → kết luận; `trang_thai_cong()` trả object.
- Thẩm định: GPT bắt 3 lỗi thật (N12 ↔ M7 mơ hồ · B4 không chép · lớp không cam kết ≠ lớp vắng); GPT nhận bản cũ (thiếu M11). Grok: 4 chỗ bác (câu 1 sai — v0.9 §3.8 đã 2 tầng · cấm proposer · 15–20 % · "Pilot good enough").
- Kế: Copilot kiểm bản sửa → Andy duyệt gói GT (ALN-339).

### SC-20261116-13 — `[QĐ 353 · FID-002 v0.7 · FID-000 M11]` Sửa gói GT sau cross-check Copilot + Grok (9 chỗ) — FID-002 trình Andy duyệt · FID-000 chuyển tư vấn · 0 USD
**Nguồn:** [QĐ 353](../../source/20261116_andy_aln_qd353_sua_fid002_sau_crosscheck.md) · [Copilot](../../consultations/ALN-CONS-075/copilot_crosscheck_fid002_20261116.md) · [Grok](../../consultations/ALN-CONS-075/grok_crosscheck_fid002_20261116.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (chưa đổi — cột `tap_con` / `TR-HY` khi code sau duyệt) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- [FID-002 v0.7](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md): vai chính theo video + `tap_con` / `chan_train` · Hydro `TR-HY` (fold ra khỏi mã) · TG-LV-v1 cấm tuyên bố good enough · ảnh dẫn xuất kế thừa mã · 3 ca test · câu hỏi 3 CA-LV-old.
- Thẩm định: Copilot bắt 2 lỗi thật (video ↔ ảnh · fold) nhưng đề xuất "E3 primary TR" sai (mất chặn train); Grok 2 / 4 P0 đã có sẵn, bỏ sót 2 lỗi trên.
- Phát hiện V0: E3 / Q4 / pilot / L01 / E2 / x118 có ảnh trong video CA-LV-old.
- [FID-000 M11](../../../features/ALN-FID-000_20261029_THUOC_DO.md) trạng thái theo lớp + C49.

### SC-20261116-12 — `[PHIÊN 54 END · SES-54]` Tổng kết: 52 tin (#1877–#1928) · **QĐ 350 / 351 / 352** · CONS-075 (3 AI + 2 cross-check) APPROVED hai mức · gói GT DRAFT (FID-002 v0.7 · FID-000 §3.16 · EXP-113 v1.1 · EXP-139 · lưu đồ v1.7 nháp) · ALN-DS-010 · 0 USD · 1.405 test xanh · chưa commit
**Nguồn:** [ALN-SES-20261116-54](../../sessions/2026-11/ALN-SES-20261116-54.md) · [ALN-DAY-20261116](../../daily/2026-11/ALN-DAY-20261116.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-010 · mã tập) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Hành trình: QĐ 350 kho dữ liệu → câu hỏi Gold kiến trúc mới → phiếu CONS-075 → Copilot / Grok / GPT → tranh luận A1–A18 → thẩm định §4c → cross-check Grok / GPT → **QĐ 351** → bộ mã tập **QĐ 352** → gói GT DRAFT.
- Claude sai 6 chỗ, Andy đúng (RPT-038 §9b T42–T47); 2 bài học vào memory: thẩm định có chứng cứ (Tin #1903) · làm kèm việc liên quan (Tin #1920).
- Việc kế: **ALN-339** Andy duyệt gói GT → code `ma_tap` + canary → V4 Bước 0 + EXP-139.

### SC-20261116-11 — `[Gói GT DRAFT · T07 · T36 · T02 · T47 · QĐ 351 / 352]` Viết cùng lượt, chờ Andy duyệt một lần (Andy Tin #1920 / #1927) · 0 USD · chưa chạy gì
**Nguồn:** [QĐ 351](../../source/20261116_andy_aln_qd351_duyet_cons075_gt_pixel_first.md) · [QĐ 352](../../source/20261116_andy_aln_qd352_bo_ma_tap_du_lieu.md) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (mã tập trên sheet 7 / 9, 0 biến động) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- [FID-002 v0.7](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md): bộ mã tập + vai LineVue / Hydro theo mã · giữ chỗ / xây Test Gold (4 cờ + tổ hợp nghiệm thu) · EF · metadata B15 · chặn rò theo mã.
- [FID-000 §3.16 (v1.0)](../../../features/ALN-FID-000_20261029_THUOC_DO.md): M1 đóng băng · M2 hai cổng ô 33 / 34 · M3 NOT EVALUABLE · M4 nguồn đáp án (gạch "chỉ do người · 7 lớp Hydro") · M5 cờ · M6 recall người thêm · M7 phủ vết trước · M8 không-âm · M9 nguồn × cáp × lớp · M10 tập nào chấm gì · canary C41–C48.
- [EXP-113 v1.1](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md): §2.13 Pixel GT Specification (pixel thuộc lỗi theo 8 lớp · nguồn đề xuất · gọi lớp · Gold protocol) + **Bước B2** lượt máy-đề-xuất đo neo / tốc độ. [EXP-139](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/README.md) (T47) đo bám pixel theo lớp — Hydro trước.
- Registry `ma_tap` (6 bộ nhãn + `_09` / `_14` / gold_images E3) · [lưu đồ v1.7 NHÁP](../KIEN_TRUC_DICH_QD319_v17_DRAFT.mmd) (mã tập trên ô · 28a mới · ô 14r · K0 → 28a) — bản hiện hành chưa đổi.

### SC-20261116-10 — `[QĐ 352 · Dữ liệu]` **Bộ mã tập thống nhất** TR · VA · CA · EF · **TG (chỉ tập này là Gold)** · RP · LG — quy đổi 16 tên cũ ("Gold E3" → VA-LV-e3 · `_14` / Gold v1 → TG-LV-v1 có hạn chế · `_09` → EF-LV-p09 …)
**Nguồn:** [QĐ 352](../../source/20261116_andy_aln_qd352_bo_ma_tap_du_lieu.md) (Andy Tin #1923–#1925) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (cột `ma_tap` thêm trong gói GT) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Xây Gold vẫn ở ô 07 → 28a; ô 28a đổi nội dung theo QĐ 351 (máy đề xuất trước từ nguồn đóng băng, lưu G1 / G2 / cuối, 4 cờ) + ô mới 14r Reference Pixel GT → **lưu đồ v1.7** (trình duyệt).
- Ghi đồng bộ trong gói GT (Andy Tin #1920 làm kèm): FID-002 v0.7 · registry `ma_tap` · DATASET_TABLE · lưu đồ v1.7. 0 USD.

### SC-20261116-09 — `[QĐ 351 · CONS-075 APPROVED hai mức · GT kiến trúc mới]` GT = **pixel measurements + Technical Specification + Human Verification** · chỉ Test Gold là Gold · `_14` chỉ thử quy trình · kho dataset chung + metadata nguồn · mức 2 (máy đề xuất trước · Gold protocol · thuật toán theo lớp · PREFILL · đo bám pixel · đo neo · thứ tự) **chưa GO**
**Nguồn:** [QĐ 351](../../source/20261116_andy_aln_qd351_duyet_cons075_gt_pixel_first.md) (Andy Tin #1915) · [CONS-075 v1.0](../../consultations/ALN-CONS-075_20261116_CONSULTATION_REPORT_TONG_HOP_XAY_DUNG_GT_PIXEL_FIRST.md) (3 AI + tranh luận A1–A18 + cross-check Grok §6 / GPT §7) · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (tên vai trò B3 — sinh lại khi Andy đóng Excel) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- Mức 1 hiệu lực: B1 · B3 · B5 · B6 · B7 · B10 · B14 · B15. Mức 2 + tổ hợp cờ Test Gold (model-unseen + development-unseen + physical-segment-independent + B4; annotation-blind không bắt buộc, ghi `prior_proposal_exposure`) → README V4 EXP-113 v1.1 (T02) + **T47 đo bám pixel (mới)**, Andy duyệt README (QĐ 109).
- Gọi tên theo lớp (B8, ứng viên): SCRATCH GPT + DINOv2 · DEPOSIT DINOv2 + đặc tính · ABRASION khối + 17 chỉ tiêu, không DINO · SPACED / BROKEN / WELDED DINOv2 (Hydro) · CRUSHED kiểm chuyển nguồn · BENT chưa tự động.
- Claude nhận sai 6 chỗ trong phiên (Gold Hydro 1 cáp · "không vẽ lại" · số SAM · `_14` không lỗi thật · ABRASION + DINO đưa thẳng vào bảng · §0 / B2 / B6 không nhất quán) — RPT-038 §9b T42–T47. 0 USD.

### SC-20261116-08 — `[CONS-075 · Tư vấn · GT kiến trúc mới]` Copilot trả lời phiếu xây GT: **GT mới = pixel measurements + Technical Specification + Human Verification** (pixel không tự tạo GT) · 24 mục, 0 sai nguyên tắc · chờ Andy D1–D6
**Nguồn:** [phiếu CONS-075](../../consultations/ALN-CONS-075_20261116_CONSULTATION_REQUEST_XAY_DUNG_GT_PIXEL_FIRST.md) (Andy Tin #1892) · [báo cáo tổng hợp v0.1](../../consultations/ALN-CONS-075_20261116_CONSULTATION_REPORT_TONG_HOP_XAY_DUNG_GT_PIXEL_FIRST.md) (Andy Tin #1893) · nguyên văn [copilot_20261116.md](../../consultations/ALN-CONS-075/copilot_20261116.md)
- Nhận: hai luồng (nhãn vận hành ↔ Gold) dùng chung Spec, không dùng chung dự đoán · lưu 2 bản `human_first` / `final_adjudicated` · Hydro giữ nhãn gốc + Pixel GT mẫu + bảng bất đồng, **không Gold Hydro** (bỏ-1-cáp luân phiên; Claude rút đề xuất 1 cáp) · bám pixel theo nhóm vật lý.
- Sửa: sơ đồ Gold phải rẽ từ ảnh gốc · số ABRASION 0,67 → 0,75 chỉ trên tập con 24 box (đủ 345 box: 0,587 → 0,651) · Gouge đã gộp scratch (QĐ 213) · EXP-140 / 141 / ALN-317 là mã Copilot tự đặt.
- **[v0.2, Andy Tin #1894] Grok** trả lời ([grok_20261116.md](../../consultations/ALN-CONS-075/grok_20261116.md)): 16 mục, 0 sai · đồng thuận Copilot 8 / 9 chủ đề · thêm hash công cụ bám pixel trong manifest Gold (không áp ngược) · thước "tỉ lệ mask nhận không sửa" · A/B đo neo · **bất đồng Gold Hydro** (Grok giữ 1 cáp ↔ Copilot không; Claude nghiêng Copilot vì cả 3 cáp đã học ở EXP-137).
- **[v0.3, Andy Tin #1896] GPT** trả lời ([gpt_20261116.md](../../consultations/ALN-CONS-075/gpt_20261116.md)) — *"APPROVE DIRECTION — NOT APPROVED FOR EXECUTION"*: 24 mục, 0 sai · thêm **REFERENCE_PIXEL_GT** (đo bám pixel độc lập) · trạng thái **NO_VALID_MASK ≠ NON_DEFECT** · **phủ vết trước, mask sau** · **4 loại độc lập** · Gold G1 không dùng engine đang chấm quyết biên (bất đồng với Copilot / Grok → D7) · Gold Hydro 2 / 3 AI không. Claude sửa chữ phiếu "không vẽ lại" và số SAM (V0 EXP-099: scratch 0,22 · spaced 0,17 · bent 0,31).
- Đủ 3 AI. 0 USD.

### SC-20261116-07 — `[QĐ 350 · ALN-331 · Dữ liệu]` Bộ nhãn exp118_cong_lop **lưu vào kho**: giữ 219 box khung GPT lượt LVL · 122 mã ảnh cắt từ `Andy1011/` → **ALN-DS-010** (120 tệp, 16,6 MB) · 0 USD
**Nguồn:** [QĐ 350](../../source/20261116_andy_aln_qd350_luu_kho_exp118.md) (Andy Tin #1879 "lưu vào kho dataset") · Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (sinh lại, 0 biến động) · đặc tả = [Sổ đặc tính](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không đổi)
- 185 ảnh của bộ: 63 ảnh gốc ở ALN-DS-003 `data/raw/linevue` · 122 mã ảnh cắt chép sang `data/raw/linevue_anh_cat` (anomaly 87 · good 35 mã) + `manifest_sha256.json`. Box vòng 1 / 2 / 3 trên ảnh cắt: 40 / 43 / 39.
- Phát hiện: **2 cặp mã cùng byte** (X068 = X084 · X080 = X087), tên gốc khác nhau → 122 mã = 120 tệp. Cần lưu ý khi chia tập, vì cùng một ảnh có thể rơi vào cả hai tập.
- Danh sách `exp118_danh_sach_20261115.json` thêm trường `tep` (185 / 185 sha khớp) · `scripts/data_table.py --check` báo lỗi khi tệp thiếu hoặc sha lệch. `Andy1011/` chưa xoá (chờ Andy).

### SC-20261116-06 — `[PHIÊN 53 END · RPT-048]` Tổng kết: 53 tin (#1823–#1875) · QĐ 347 / 348 / 349 · EXP-137 + EXP-138 DONE · **máy gọi lớp hơn GPT ≈ +0,2 macro-F1 (Hydro + LineVue), 0 USD** · 1.405 test xanh · chưa commit
**Kế hoạch:** [ALN-RPT-048](../../reports/ALN-RPT-048_20261116_BAO_CAO_THU_NGHIEM_PHIEN53/README.md) (báo cáo toàn bộ thử nghiệm + đối chiếu V1–V4 / RPT-046 + việc phiên mới) · [SES-53](../../sessions/2026-11/ALN-SES-20261115-53.md)
- Thử nghiệm: EXP-134 báo cáo Word (Severity → NON_DEFECT) · EXP-136 DRAFT · EXP-137 (Hydro 0,744 ↔ GPT 0,567; cáp lạ 0,607) · khảo sát BENT (5 dấu hiệu Andy, 2 / 15 box chuyên gia lệch) · EXP-138 (LineVue khối ↔ box ngang; máy 0,69 ↔ GPT 0,47).
- Quy trình: V1–V3 ✅ · **V4 chưa bắt đầu** · đường găng P1 (T36 · T07 · T01 / T02) chưa tiến — phiên này đi nhánh T32 (gọi lớp).
- Tư vấn: 0 · CA: 0 (đề xuất ALN-335) · việc mở mới ALN-331 … 335 · ⚠️ 122 ảnh cắt có nhãn trong `Andy1011/` (ALN-331).
Hình: [figs/SC-20261116-06_PHIEN53/](figs/SC-20261116-06_PHIEN53/)

![Hydro máy ↔ GPT](figs/SC-20261116-06_PHIEN53/H1_hydro_may_vs_gpt.png)
*Cách đọc: cột = recall từng lớp Hydro (236 vết); xám = GPT M1, cam = máy C3.*
![LineVue máy ↔ GPT](figs/SC-20261116-06_PHIEN53/H2_linevue_may_vs_gpt.png)
*Cách đọc: 216 box LineVue chung; xanh = máy, xám / cam = GPT.*

### SC-20261116-05 — `[EXP-138 v1.2 DONE · QĐ 349 · T32d]` LineVue 3 lớp: đo trên **khối pixel** (`nen_theo_soi_v3`) **ngang** đo cả box (C3 0,682 ↔ 0,696) · **máy không GPT 0,69 ↔ GPT 0,47** macro-F1 trên 216 box chung · 0 USD
**Kế hoạch:** [README EXP-138 §9–§10](../../../../experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/README.md) (QĐ 349; v1.1 Andy Tin #1869 "a"; bỏ bước Andy xem — Tin #1870) · [báo cáo + Word](../../../../experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/BAO_CAO_THU_NGHIEM.md)
- Mask dải cáp Qwen3-VL 2B + SAM 3 cho 150 ảnh cắt (GPU, 0 USD). Khối v3 nằm đúng trên vết (Claude tự kiểm), nhưng gọi lớp không cao hơn box; khối giúp ABRASION ở C2 (0,59 → 0,65); SCRATCH 42 % không ra khối → không áp dụng.
- Máy ↔ GPT cùng 216 box (box GPT tìm, lớp Andy gán): máy C2 BOX 0,687 · C2 KHỐI 0,673 (ABRASION 0,75) ↔ GPT tên tự do 0,470 · EXP-134 B 0,462. GPT chỉ hơn SCRATCH (0,92). DEPOSIT máy 0,65–0,74 ↔ GPT ≤ 0,22.
- Chờ Andy: dùng tiếp 219 box gốc có nguồn từ các lượt GPT LVL cũ (Tin #1872) · 122 ảnh cắt nằm trong `Andy1011/` (thư mục chờ xoá).
Hình: [figs/SC-20261116-05_EXP138_KQ/](figs/SC-20261116-05_EXP138_KQ/)

![máy ↔ GPT](figs/SC-20261116-05_EXP138_KQ/H1_may_vs_gpt.png)
![box ↔ khối](figs/SC-20261116-05_EXP138_KQ/H2_box_vs_khoi.png)

### SC-20261116-04 — `[QĐ 349 · EXP-138 · BENT]` Andy: box người sai không đồng nhất → pixel-first · EXP-138 (khối pixel LineVue) **dừng ở tấm khối** — khối bắt khe sợi thường · lỗi registry 122 ảnh cắt trong Andy1011
**Kế hoạch:** [EXP-137 §15](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/README.md) (DRAFT) · [EXP-138](../../../../experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/README.md) (QĐ 349) · [nguồn quan sát BENT](../../../source/20261115_andy_aln_quan_sat_bent.md)
- Andy xem 15 vết BENT Hydro: 5 dấu hiệu (khe không đều · dốc viền cáp · thấy sợi trong · sợi chồng → khe xéo · khe gãy khúc) + **2 / 15 box chuyên gia đặt lệch** (C3:108_00 ngấn crushed · C3:105_00) → *"ground truth của người sẽ bị sai không đồng nhất. đó là lý do phải dùng phương pháp pixel"*.
- EXP-138 (QĐ 349): tấm khối 30 box → khối 2 MAD bắt cả khe sợi thường → dừng chấm; đề xuất dùng `nen_theo_soi_v3` (EXP-065, Andy đã duyệt mắt). Registry `exp118_cong_lop`: 122 / 185 ảnh có sha + box của ảnh cắt `Andy1011/…/anh_cat` (thư mục chờ xoá).
Hình: [figs/SC-20261116-04_EXP138/](figs/SC-20261116-04_EXP138/)

![tấm khối](figs/SC-20261116-04_EXP138/tam_khoi_30_box.jpg)

### SC-20261116-03 — `[EXP-137 v1.2 DONE · QĐ 348 · T32c]` Máy trên **CÁP LẠ** tụt 0,744 → **0,607** (CHUYỂN MỘT PHẦN) · khe G1–G8 kéo BENT tới 0,47 (MỘT PHẦN) · luật ô 17 đạt LineVue, **không đạt Hydro** → chưa chọn · 0 USD
**Kế hoạch:** [README EXP-137 §10–§14](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/README.md) (QĐ 348, Andy Tin #1848) · [báo cáo §8 + Word v1.1](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/BAO_CAO_THU_NGHIEM.md)
- Bỏ-1-cáp (học 2 cáp, thử cáp thứ 3): C3 0,607 [0,53–0,67] · C4 0,627 · GPT M1 0,567 không đổi · C3 − M1 [−0,05; 0,14] · WELDED 0,88 → 0,53 · DEPOSIT 0,80 → 0,62. → một phần số §8 là "quen cáp"; khách mới cần nhãn khách trước khi máy điền một mình.
- Đo bù G1–G8 80 vết (script EXP-070, 240 việc, 0 lỗi). C4 (khe chung mô hình) BENT 0,40 · C5 hai tầng BENT 0,47 nhưng SPACED −0,09.
- Luật ô 17 `o17_v1` (khoá trước): LineVue sai 9,6 %, công tốt nhất · Hydro cáp lạ sai 24 % → không đạt. Ít sai nhất cả 2 nguồn: "chỉ điền khi máy = GPT" (5 % / 7 %).
Hình: [figs/SC-20261116-03_EXP137_V12/](figs/SC-20261116-03_EXP137_V12/)

![cáp quen ↔ cáp lạ](figs/SC-20261116-03_EXP137_V12/H5_cap_quen_cap_la.png)
![luật ô 17](figs/SC-20261116-03_EXP137_V12/H7_luat_o17.png)

### SC-20261116-02 — `[EXP-137 DONE · QĐ 347 · T32c]` Bộ gọi lớp MÁY (DINOv2 + 17 chỉ tiêu) trên 7 lớp Hydro: **macro-F1 0,744** [0,67–0,81] vs **GPT M1 0,567** — máy hơn GPT 6 / 7 lớp · 0 USD
**Kế hoạch:** T32c · [README EXP-137](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/README.md) (QĐ 347, Andy Tin #1842) · [báo cáo + Word](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/BAO_CAO_THU_NGHIEM.md)
- Phiên 53: Andy hỏi vì sao EXP-134 chỉ 3 lớp → gom số GPT cũ 8 lớp (EXP-136 §3b, 0 USD): GPT yếu BENT 13 % · CRUSHED 34 % · DEPOSIT LV → Andy chọn "máy trước, GPT sau" (Tin #1839 / #1841).
- 236 vết Hydro (= vết EXP-017), fold khoá theo cụm, vùng = lõi box (không mask). C1 DINOv2 0,738 · C2 chỉ tiêu 0,579 · **C3 0,744**. Máy hơn M1 rõ ở CRUSHED 18 vs 10 / 29 (p 0,02); GPT chỉ hơn SCRATCH (22 vs 19 / 24). Gợi ý mạnh: SPACED · BROKEN · WELDED. BENT 5 / 15 (7 → SPACED).
- Vết chưa xem: C3 0,68 · M1 0,55. Đề xuất: ô 17 chọn nguồn theo lớp · thử bỏ-1-cáp · thêm chỉ tiêu hình dạng khe cho BENT (đều 0 USD).
- Cùng phiên: báo cáo Word EXP-134 · prompt v2.1 (bỏ Severity) + test chặn câu lọc ngầm (chưa gọi GPT) · README EXP-136 v0.2 DRAFT.
Hình: [figs/SC-20261116-02_EXP137/](figs/SC-20261116-02_EXP137/)

![recall theo lớp](figs/SC-20261116-02_EXP137/H1_recall_theo_lop.png)
![macro-F1 KTC](figs/SC-20261116-02_EXP137/H2_macro_f1_ktc.png)

### SC-20261116-01 — `[EXP-134 DONE · T32]` GPT + Specification: Feature Card **+0,084 macro-F1** (KTC video [0,001–0,211], tín hiệu, EXPLORATORY) · nhưng GPT A / B **gọi NON_DEFECT 57 / 47 %** lỗi thật · 1,91 USD
**Kế hoạch:** T32 · [README EXP-134 §11](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/README.md) (QĐ 346)
- 222 box nhãn v5 · A macro-F1 0,362 → B 0,446 · recall B scratch 0,36 · deposit 0,20 · abrasion 0,59 · thẻ gợi đúng: A 44 → B 65 / 135, thẻ gợi sai không kéo xuống.
- Prompt lớp đóng v2 gạt scratch thành NON_DEFECT 117 / 170 (A) — kém A0_cũ (156 / 169) · kiểm chéo mô tả 4b: CONFLICT sai thật ≈ 84 %.
- **Báo cáo Word (15/11, Andy Tin #1824, 0 USD):** [BAO_CAO_THU_NGHIEM](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/bao_cao/BAO_CAO_THU_NGHIEM.md) + `.docx` 8 hình — nguyên văn lý do GPT: **93 / 126 NON_DEFECT (A) nhắc ngưỡng "< 0,25 sợi"** của dòng Severity trong prompt v2 → nguyên nhân chính; đề xuất sửa prompt (0 USD) trước khi chạy lại.
Hình: [figs/SC-20261116-01_EXP134_BAO_CAO/](figs/SC-20261116-01_EXP134_BAO_CAO/)

![recall theo lớp](figs/SC-20261116-01_EXP134_BAO_CAO/H1_recall_theo_lop.png)
![NON_DEFECT theo lớp](figs/SC-20261116-01_EXP134_BAO_CAO/H4_non_defect_theo_lop.png)
- Kết luận: GPT chưa làm bộ gọi lớp chính; sửa định nghĩa âm / scratch (sau T29) trước khi thử thêm.

![recall theo lớp](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/figs/v11_recall_theo_lop.png)
*Cách đọc: recall theo lớp A / B (mới) cạnh A0_cũ và máy EXP-118 (tham khảo); phải: % lỗi thật bị gọi NON_DEFECT.*

<a id="sc-20261115-32"></a>
### SC-20261115-32 — **Tổng kết phiên 52:** 63 tin (#1758–#1820) · QĐ 338–346 (9) · CA-053 · tư vấn Copilot / Grok / GPT (EXP-134) · **chưa commit** · 1.403 test xanh
**Kế hoạch:** [ALN-SES-20261115-52](../../sessions/2026-11/ALN-SES-20261115-52.md) · TASK v0.2 T32 · T46
- EXP-134 về đúng hướng: dữ liệu cũ trước (QĐ 338 / 339 — AIMS E0, `tra_cuu.py`) · câu chưa từng thử = GPT + đặc tính.
- Sổ đặc tính V3: 5 phần V2 (QĐ 341) · 44 số đã đo vào cột (QĐ 342) · ma trận chuẩn 17 chỉ tiêu · 6 view · Spec Pack · DT00–DT27 trên lưu đồ v1.6 (QĐ 343) · cây lớp + ánh xạ nhãn nguồn.
- Prompt v2 (QĐ 344) · Feature Card v2 bỏ-1-video · README v1.1 APPROVED (QĐ 346) — **lượt A / B đang chạy nền lúc end** (`runs/ALN-EXP-134/v11/ket.jsonl`).

![lưu đồ v1.6 — mã sheet Sổ đặc tính trên ô](../KIEN_TRUC_DICH_QD319.png)
*Cách đọc: dòng 📗 trong mỗi ô = sheet Sổ đặc tính V3 ô đó dùng (DT00 mục lục trong Excel).*

<a id="sc-20261115-31"></a>
### SC-20261115-31 — `[EXP-134]` **QĐ 346**: duyệt README v1.1 — chạy MỚI đủ A (Class Card v2) và B (+ Feature Card v2 LOVO); kết quả cũ chỉ tham khảo
**Kế hoạch:** T32 · [nguồn QĐ 346](../../source/20261115_andy_aln_qd346_duyet_exp134_v11_chay_du.md) (Andy Tin #1817 / #1818)
- `chay_v11.py`: 222 box → 70 request / nhánh · chạy khô 0 lỗi · thử thật 4 request **0,044 USD** (≈ 0,011 / request → ước 1,55 USD, trần 5) · tài khoản `D:/LineVue_Label/docs/.env`.
- Chấm bằng `cham_v11.py` (tiêu chí ghi trước README §10.3 / §10.4d) — kết quả ở mục sau khi chạy xong.

<a id="sc-20261115-30"></a>
### SC-20261115-30 — `[EXP-134]` **QĐ 345**: A0 dùng kết quả GPT cũ (không chạy lại) · chỉ chạy A1 · rà chéo 3 AI → Feature Card bỏ-1-video
**Kế hoạch:** T32 EXP-134 · [nguồn QĐ 345](../../source/20261115_andy_aln_qd345_exp134_a0_dung_ket_qua_cu.md) (Andy Tin #1806 – #1813)
- DT14 Feature Card (`scripts/feature_card.py`): số đo EXP-095 từng box + khớp chữ ký lớp. **Copilot** bắt rò rỉ chữ ký → bản v2 **bỏ-1-video** (16 fold, box nằm trong chữ ký của chính nó 0 / 222; scratch khớp 113 → 87 / 170) · **Grok** đề xuất ghép dữ liệu cũ (`so_nguon_goi_lop.py`, 218 box): GPT cũ deposit 1 / 25 · máy EXP-118 13 / 25 · chữ ký abrasion 16 / 24 → 3 nguồn bổ sung nhau · **GPT** checklist P0 / P1 → `feature_id` + trạng thái + quyền trong thẻ.
- Andy: A0 không chạy lại → A0_cũ 218 box truy nguồn 5 lượt LVL; chỉ A1 ≈ 1,5 USD. README EXP-134 §10 r4 chờ Andy duyệt.

<a id="sc-20261115-29"></a>
### SC-20261115-29 — `[EXP-134 · ô 16]` **QĐ 344**: prompt GPT CLASSIFICATION v2 máy sinh từ Sổ đặc tính V3 — 6 phần · lớp đóng · kiểm chéo mô tả tự do
**Kế hoạch:** T32 EXP-134 · [nguồn QĐ 344](../../source/20261115_andy_aln_qd344_prompt_goi_ten_v2.md) (Andy Tin #1801 – #1805)
- Căn cứ kết quả cũ: tự do 2 / 198 box đúng tên lớp (RPT-027) · lớp đóng M1 tốt nhất · thuộc tính → luật FAIL 0,252 (EXP-017) · prompt không giúp tìm vết (RPT-013).
- [goi_ten_v2.yaml](../../../../configs/prompts/goi_ten_v2.yaml) + schema (enum 11 nhãn, `feature_ids`) · biến thể A / B · `ten_lop.kiem_cheo` → CONFLICT_REVIEW. Prompt cũ `vlm_*.yaml` (7 lớp Hydro) giữ truy vết.

<a id="sc-20261115-28"></a>
### SC-20261115-28 — `[Đặc tả · Kiến trúc]` **QĐ 343**: Sổ đặc tính V3 tổ chức lại cho người + máy — mã sheet DTnn ghi lên ô lưu đồ v1.6 · Spec Pack · ma trận chuẩn 17 chỉ tiêu · 6 bảng view
**Kế hoạch:** T46 / T32 EXP-134 · [nguồn QĐ 343](../../source/20261115_andy_aln_qd343_ma_sheet_dt_tren_luu_do.md) (Andy Tin #1782 – #1796)
- [Spec Pack](../../references/ALN-REF-018/spec_pack.json) (`src/autoline/spec_pack.py`, 57 đặc tính tầng 1–4 + 13 loại) · **ma trận chuẩn**: cùng 17 chỉ tiêu × 8 lớp × 2 nguồn từ EXP-095 (trước sổ chỉ giữ chỉ tiêu tách được của từng lớp → mỗi lớp một bộ) · **6 bảng view** (cáp · lớp · cặp khó · vùng li ti · quy định box · OTHER), 172 dòng có nguồn (`scripts/bang_view.py`).
- Thiết kế bảng → ô → ai dùng: [THIET_KE_BANG_DAC_TINH_THEO_O.md](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/THIET_KE_BANG_DAC_TINH_THEO_O.md). Kiểm code: bộ gọi lớp EXP-118 0,68 = chỉ DINOv2, "đặc tính" ≠ 17 chỉ tiêu sổ.
- Mã DTnn ([ma_sheet.yaml](../../../../configs/ref018_v3/ma_sheet.yaml)) → tên sheet + nhãn 23 ô [lưu đồ v1.6](../KIEN_TRUC_DICH_QD319.png) · ô 16 GPT CLASSIFICATION · ô 17 VERIFICATION.

![lưu đồ v1.6](../KIEN_TRUC_DICH_QD319.png)

<a id="sc-20261115-27"></a>
### SC-20261115-27 — `[Đặc tả · CA-053]` **QĐ 342**: nhập số ĐÃ ĐO vào Sổ đặc tính V3 (44 ô · 27 dòng → MEASURED) · nhắc "tra cứu trước khi phát biểu" mỗi tin
**Kế hoạch:** V2 / T46 · [nguồn QĐ 342](../../source/20261115_andy_aln_qd342_nhap_so_da_do_vao_so_v3.md) (Andy Tin #1776 – #1779)
- Số EXP-095 (8 lớp) · 069 · 070 · 075 nằm trong chữ → [scripts/nhap_so_cu_vao_so.py](../../../../scripts/nhap_so_cu_vao_so.py) chép lên cột `auc` / `n` / `chieu` / `vung_do` (không đo mới). Ví dụ: WELDED z_coh Hydro 0,99 (17 vết) · SPACED z_ti_toi 0,989 (81) · BENT z_rong_dai 0,996 (15) · BROKEN z_lech_huong 0,958 (31) · DEPOSIT z_coh LineVue 0,851 (28) · ABRASION z_canh LineVue 0,929 (36). LineVue EXP-095 đo trên nhóm Andy v2 (trước v5) → ghi `nhan_luc_do`.
- [scripts/tra_cuu.py](../../../../scripts/tra_cuu.py) + dòng nhắc mỗi tin (AIMS REMIND-LINE) — CA-053.

<a id="sc-20261115-26"></a>
### SC-20261115-26 — `[Đặc tả]` **QĐ 341**: chuyển 5 phần còn ở REF-018 V2 sang Sổ đặc tính V3
**Kế hoạch:** T46 / EXP-134 · [nguồn QĐ 341](../../source/20261115_andy_aln_qd341_chuyen_5_phan_v2_sang_v3.md) (Andy Tin #1772)
- [scripts/chuyen_v2_v3.py](../../../../scripts/chuyen_v2_v3.py) chỉ thêm khoá: `defect_spec` quy_doi_ten_gpt · thang_muc (9) · khong_loi_sat_nguong (13) · `annotation_spec` quy_uoc_box (16) + REF-016 (9) · `feature_dictionary` chuan_anh (14). Sổ V3 thêm 6 sheet; V2 giữ nguyên.
- [src/autoline/ten_lop.py](../../../../src/autoline/ten_lop.py) quy đổi tên GPT → node (đọc V3) + test. Chạy thử trên 702 tên RPT-030: LONG_SCRATCH 386 · ABRASION 120 · BROKEN 69 · KIEM (người xem) 98 ("strand damage" 48 · "loose strand" 16 · "surface damage" 13 …).

<a id="sc-20261115-25"></a>
### SC-20261115-25 — `[Đặc tả · EXP-134]` **QĐ 340**: Sổ đặc tính V3 chính thức · GPT dùng TOÀN BỘ đặc tính tốt nhất + mới nhất mọi lớp
**Kế hoạch:** T32 EXP-134 · T31 EXP-133 · [nguồn QĐ 340](../../source/20261115_andy_aln_qd340_gpt_dung_toan_bo_dac_tinh_v3.md) (Andy Tin #1769 / #1770)
- V2 vs V3: V3 chuyển 61 dòng bảng chính V2 → 70 `feature_id` + trạng thái / quyền + sheet A–F; **chưa chuyển** 6 phần V2 (T2-N2 quy đổi tên GPT · thang mức · không lỗi / sát ngưỡng · quy ước box · chuẩn ảnh · hồ sơ dữ liệu).
- Luật chọn 4 tầng cho GPT, 9 lớp: tầng 1 chỉ LONG_SCRATCH (nham / canh 0,88 · L_p10 0,71 · b 0,70); tầng 2 Hydro tách cặp (goc_truc 0,97 · welded coh 0,90 · bent / broken góc 0,92 · spaced 0,84 · deposit dL 0,77 · crushed coh 0,76); tầng 3 mức; tầng 4 ngưỡng tạm; loại số ngược chiều (scratch ti_sang / L_tb / coh trên LineVue · deposit z_canh / z_nham). Ghi ở [EXP-134 KIEN_TRUC §2](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/KIEN_TRUC_GPT_DAC_TINH.md).

<a id="sc-20261115-24"></a>
### SC-20261115-24 — `[Quản trị]` **QĐ 339**: bỏ cơ chế hướng Claude dựng tập / chạy thử nghiệm mới thay vì tra kết quả GPT + nhãn Andy đã có
**Kế hoạch:** T46 (máy kiểm) · [nguồn QĐ 339](../../source/20261115_andy_aln_qd339_bo_thuat_toan_dung_tap_moi.md) (Andy Tin #1762)
- **Cơ chế tìm thấy:** (1) TASK v0.2 / QĐ 333–334 mở khoá việc sau bằng EXP tốn USD ("chờ EXP-134 / 133 đạt") · (2) AIMS E4 / E10(e) coi phân tích lại tệp đã lưu như EXP mới · (3) không có luật / máy bắt tra kết quả cũ.
- **Đã sửa:** AIMS §13.1 thêm **E0** + sửa E4 / E10(e) · TASK v0.2 (T03 · T28b · T31 · T32 · EXP-133 / 134 · §6b 1b) · CLAUDE.md · `check_docs.hai_bang_thieu` cảnh báo README EXP ≥ 136 thiếu "Kết quả cũ đã tra" + `tests/test_hai_bang.py` · memory.
- EXP-133 (Discovery): RPT-026 đã có 1.509 box GPT zero-shot trên LineVue = D0 → tra trước.
- **CA-053 mở** (Andy Tin #1766 "claude làm việc hôm nay sao sao"): 3 lần trả lời không tra tài liệu đã có — chạy GPT khi RPT-030 có sẵn · dừng cả A1 · hỏi lại gouge-nick dù QĐ 213 / 214 đã gộp vào scratch (A0 LONG_SCRATCH đúng = 89 %, không phải 58 %).

<a id="sc-20261115-23"></a>
### SC-20261115-23 — `[Dữ liệu · EXP-134]` **QĐ 338**: EXP-134 dừng phần gọi GPT (không tiêu ≈ 2 USD) — dữ liệu cũ đã có người chấm trả lời; đăng ký "kết quả cũ" vào DATASET_TABLE
**Kế hoạch:** T28 / EXP-134 · [nguồn QĐ 338](../../source/20261115_andy_aln_qd338_dung_ket_qua_cu_khong_chay_gpt_exp134.md) (Andy Tin #1760 / #1761)
- **Kiểm lại (0 USD):** [RPT-030](../../reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/README.md) 702 box tên GPT + Andy đánh dấu đủ (LineVue, gộp QĐ 213 / 214: LONG_SCRATCH 343 → GPT đúng họ scratch 305 = 89 % · abrasion 16 / 29 · welded 30 → GPT 0 lần gọi welded · deposit 26 → nhóm bẩn 6 — sửa Tin #1766) · [EXP-118](../../../../experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md) 345 box Andy xếp lớp, cổng 0,68. EXP-134 Bước 0 tự dựng 53 ảnh → chỉ 1 lớp đủ n.
- **Vì sao bỏ sót:** DATASET_TABLE chỉ có bộ nhãn vẽ box, không có "dự đoán máy đã có người chấm" → `configs/data_sources.yaml` thêm `ket_qua_cu` · `data_table.py` + `dataset_xlsx.py` → [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) **sheet 11_Ket_qua_cu** (kiểm sha + bảng chéo người × máy) · CLAUDE.md dòng "tra kết quả cũ" trỏ sheet 11.
- Đã tiêu EXP-134: 0,072 USD (lượt thử). Phần A1 (đặc tính) chỉ làm nếu cần = ghép RPT-030 × số đo `feature_id`, 0 USD, README riêng.

<a id="sc-20261115-22"></a>
### SC-20261115-22 — **Tổng kết phiên 51:** 46 tin (#1710–#1755) · QĐ 327–337 (11) · FID-026 APPROVED · EXP-134 APPROVED (lượt thử 0,072 USD) · EXP-135 dừng · CA-052 · tư vấn GPT ×3 + Grok ×2 · **chưa commit** · 1.395 test xanh
**Kế hoạch:** [ALN-SES-20261115-51](../../sessions/2026-11/ALN-SES-20261115-51.md) · TASK v0.2 §6b
- Rà chéo V3 → V3.1 (QĐ 327 / 328 / 329) · quay lại kế hoạch chính (QĐ 330) · cổng VLM lõi + adapter (QĐ 331–333) · kiến trúc vận hành pilot (QĐ 334) · EXP-134 (QĐ 335) · **hai bảng bắt buộc + máy kiểm mỗi tin** (QĐ 336 / 337).
- Mang sang: EXP-134 README v1.1 (Feature Card theo `feature_id` sổ) · FID-000 v1.0 + V4 Bước 0 · T45 video mới.

![Phân bố mẫu EXP-135 (lượt 2)](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/figs/phan_bo_mau.png)
*Cách đọc: một kết quả máy của phiên — SIFT tách được âm (≤ 13 inlier) nhưng mẫu dương "khung kề" lẫn → Q3 INCONCLUSIVE; dẫn tới QĐ 329 (kiểm metadata trước).*

<a id="sc-20261115-21"></a>
### SC-20261115-21 — `[Quản trị · Dữ liệu · Đặc tả · T46]` **QĐ 337** không được sai: rà 10 chỗ từ kiến trúc mới → sửa hết + **máy kiểm "hai bảng" báo mỗi tin**
**Kế hoạch:** T46 · [nguồn QĐ 337](../../source/20261115_andy_aln_qd337_tai_lieu_link_dung_may_kiem.md) (Andy Tin #1749–#1751)
- **Sửa:** SRS (KT + KT-004) · SAD (T2c + code ở đâu) · RPT-046 v1.6 §0.1 / §0.5 · TASK v0.2 (đầu tệp + T46) · FID-023 · FID-026 §3.3 / §3.4 · EXP-134 (README + `chay.py`) · EXP-135 → link DATASET_TABLE + Sổ đặc tính; **một bộ trạng thái đặc tính = 7 bậc sổ** (`vlm_gateway.co_tham_quyen`: ≥ THRESHOLD_VALIDATED) · sổ thêm sheet **F_ket_qua_exp** (EXP-114…118, đều KHÔNG ĐẠT, trạng thái giữ) · **bộ nhãn EXP-118 vào registry** (`exp118_cong_lop`, 185 ảnh · 345 box) → registry bắt **7 ảnh cùng cụm khung gold E3-07 / E3-08** → `loai_khoi_train` (QĐ 114) · Word RPT-046 v1.6 + TASK v0.2 sinh lại (`md_to_docx.py` sửa lỗi link).
- **D2 ghi thật:** EXP-119 / 120 đọc nhãn `nhan_thay_the` qua loader cũ — hình học box trùng hệt bản QĐ 138 (pilot 25 / 25, Q4 30 / 30) → số R / thao tác (QĐ 311) không sai.
- **Máy:** `check_docs.hai_bang_thieu()` + `tests/test_hai_bang.py` + hook `session_digest --line` "[2 BẢNG LỆCH …]" — chạy lần đầu bắt thêm 2 chỗ FID-026 → đã sửa → 0 lệch.

<a id="sc-20261115-20"></a>
### SC-20261115-20 — `[Dữ liệu · Đặc tả · Quản trị]` **QĐ 336 HAI BẢNG BẮT BUỘC**: DATASET_TABLE (dữ liệu) + Sổ đặc tính REF-018 V3 (đặc tả) — CLAUDE.md · AIMS D6 / D7 · dòng nhắc · start / end `--check`
**Kế hoạch:** quản trị (mọi task) · [nguồn QĐ 336](../../source/20261115_andy_aln_qd336_hai_bang_bat_buoc.md) (Andy Tin #1748)
- Trước: sổ đặc tính chỉ nhắc ở RPT-046 / V2 README / QĐ 292; không ở CLAUDE.md · AIMS · TASK · EXP-134 · start / end; Excel **cũ** (annotation_spec.yaml + cây lớp mới hơn).
- Đã làm: CLAUDE.md mục 📊 (bảng 2 dòng: đọc / ghi) · AIMS §13.2 **D7** + REMIND-LINE · `ref018_v3.py --check` (mới) · `start` 5c + `end` 4c kiểm cả hai · **sinh lại sổ đặc tính** (70 đặc tính · MEASURED 21 · CANDIDATE 49 · 0 VALIDATED; bản cũ sao lưu `runs/REF018_sao_luu/`) · DATASET_TABLE đã cập nhật V3.1 (SC-20261115-19).

<a id="sc-20261115-19"></a>
### SC-20261115-19 — `[Dữ liệu · EXP-134 · CA-052]` **CA-052** EXP-134 Bước 0 đọc nhãn cũ (trước QĐ 138) qua loader EXP cũ → sửa đọc qua registry · thêm **AIMS §13.2 D6 "đọc qua registry"** + CLAUDE.md mục Dữ liệu
**Kế hoạch:** T32 · EXP-134 README §8 · PROJECT_STATUS CA-052 (Andy Tin #1742 / #1743)
- Lỗi: Q4 đọc `runs/ALN-135/cvat/q4_khoa_20261104.json` (12 crushed) thay bản khoá QĐ 138 `runs/ALN-176/cvat/q4_exp032_khoa_20261105_qd138.json` (0 crushed). Sửa `buoc0.py` đọc `data_sources.yaml` `bo_nhan` + kiểm sha → pilot MATCHED LONG_SCRATCH 32 · CRUSHED 7 · DEPOSIT 3 · WELDED 1 · Q4 LONG_SCRATCH 21 · DEPOSIT 3. Chưa chạy hết → 0 USD mất.
- Quy định cũ chỉ có chiều GHI (D5); thêm D6 chiều ĐỌC + CLAUDE.md "DỮ LIỆU — MỘT NGUỒN".
- **DATASET_TABLE.xlsx cập nhật V3.1** (Andy Tin #1744): `scripts/dataset_xlsx.py` sheet 7 đọc vai trò / tiếp xúc / bề rộng sợi / lượt quay từ `V3_KIEM_KE/V3_1/` (m06 · m07 · m04a) — DEV 15 video · Gold v1 _14 (MEASURED) · pilot đo công _09 · reference old_defect; sheet 8 thêm câu 12 / 13 · sheet 9 phần chia V3.1 · sheet 10 bốn biến động 15/11. `data_table.py`: 0 biến động.
- **Chống quên (Andy Tin #1745):** dòng nhắc mỗi tin (AIMS §8.1 REMIND-LINE) thêm "DỮ LIỆU = DATASET_TABLE ← data_sources.yaml: đọc qua registry (D6) · đổi → data_table.py (D5)" · `data_table.py --check` theo dõi thêm thư mục `V3_KIEM_KE/V3_1/` + `manifest_linevue_v3.csv` (đổi vai trò → báo Excel cũ ở start 5c / end 4c).

<a id="sc-20261115-18"></a>
### SC-20261115-18 — `[EXP-134 · ALN-325]` **QĐ 335** duyệt README EXP-134 v0.2 (GPT gọi tên 7 box nháp B, A0 / A1) + trần 5 USD
**Kế hoạch:** T32 · T28c · [README](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/README.md) · [nguồn QĐ 335](../../source/20261115_andy_aln_qd335_duyet_exp134_5usd.md) (Andy Tin #1737)
- GPT rà README: nhận ghép 1–1 (MATCHED / UNMATCHED_PROPOSAL / UNMATCHED_GT) · tách T11 / Q4 · khoá đầu vào · DESCRIPTIVE_ONLY cạnh số · NON_DEFECT báo nhầm là số chính; **không nhận** "chặn QĐ 201" (QĐ 318 đã bỏ cho VLM).
- Thứ tự: Bước 0 (0 USD) → adapter T28c → 2 ảnh đo token → báo USD → chạy hết.
- **Đã làm (V0):** T28c `AdapterOpenAI` trong `vlm_gateway.py` (20 test) · Bước 0: pilot 155 box (43 trúng vết Andy 1–1: LONG_SCRATCH 22 · CRUSHED 17) · Q4 202 box (24 trúng) · lượt thử 2 ảnh: 0 lỗi schema, 0,072 USD → ước cả lượt ≈ 1,9 USD.

<a id="sc-20261115-17"></a>
### SC-20261115-17 — `[Kiến trúc · Kế hoạch · EXP-134]` **QĐ 334** kiến trúc vận hành pilot (RF-DETR → Feature Engine → Spec → GPT + class card → Andy → Verified Spec Data → train → Gold) + thứ tự sau EXP-134
**Kế hoạch:** TASK v0.2 §6b ★ · KE_HOACH_CHUAN §0.5 · [nguồn QĐ 334](../../source/20261115_andy_aln_qd334_kien_truc_pilot.md) (Andy Tin #1733–#1735)
- So lưu đồ v1.5: pilot = bản rút gọn cùng hướng (chỉ RF tìm chỗ, không Candidate Store / Decision Policy; GPT thấy số đo), **thiếu ô Gold** → thêm "Independent Validation (Gold)".
- Thứ tự: EXP-134 ∥ FID-000 v1.0 + V4 Bước 0; sau EXP-134 rẽ T20 / T04 / giữ nháp B → EXP-133.

<a id="sc-20261115-16"></a>
### SC-20261115-16 — `[Kế hoạch · FID-026 · FID-023 · EXP-134]` **QĐ 333** GPT zero-shot đơn giản trước, hạ tầng sau: T28b dừng · FID-023 hoãn · T28c adapter GPT + prompt · EXP-134 trước EXP-133
**Kế hoạch:** TASK v0.2 §6b bước 1b · T28a–c · [nguồn QĐ 333](../../source/20261115_andy_aln_qd333_gpt_don_gian_truoc.md) (Andy Tin #1730–#1732)
- Andy: "đừng xây hạ tầng phức tạp trước khi chứng minh thuật toán và quy trình mang lại lợi ích" — mục tiêu A GPT Discovery · B GPT vận hành Stage 1.
- Claude nhận: FID-026 v0.3 thiết kế theo kiến trúc đích, 0 đặc tính VALIDATED nên Decision Policy chưa tạo giá trị. Giữ T28a làm lõi; thêm adapter + prompt; Decision Policy / FID-023 / 024 / 025 chờ EXP đạt; JSON Discovery dùng tên trường FID-023.

<a id="sc-20261115-15"></a>
### SC-20261115-15 — `[Kế hoạch · ALN-325 · FID-026]` **QĐ 330** quay lại kế hoạch chính (CLAUDE.md "tập trung kế hoạch, không lan man", T44 khép, EXP-135 dừng) · **QĐ 331** FID-026 v0.3 APPROVED → code T28
**Kế hoạch:** TASK v0.2 §6b bước 1 (T28) · §6d (6 vấn đề tư vấn → ghi chú task) · [nguồn QĐ 330](../../source/20261115_andy_aln_qd330_tap_trung_ke_hoach.md) (Andy Tin #1725 / #1726) · [nguồn QĐ 331](../../source/20261115_andy_aln_qd331_duyet_fid026_v03.md) (Tin #1727)
- QĐ 330: Andy "quay lại kế hoạch chính … phải ghi vào claude.md phải nhớ tập trung vào kế hoạch không đi lan man" → CLAUDE.md mục 🎯 · ALN-329 Done · EXP-135 dừng (tham khảo).
- QĐ 331: FID-026 v0.3 APPROVED → code `vlm_gateway` 0 USD, không gọi GPT. Tách T28a / T28b chưa duyệt như đổi kế hoạch.
- **T28 phần nền xong (V0):** `src/autoline/vlm_gateway.py` (tên lớp khoá từ cây lớp v1.1 · schema theo candidate_id · bảng luật §3.4 · top-k 7 · gọi lại 2 lần → UNCERTAIN + schema_fail · ngân sách 0 USD chặn gọi trả tiền · adapter giả) + `configs/vlm_gateway.yaml` + `configs/cong_lop.yaml` (mọi lớp L1) · `tests/test_vlm_gateway.py` 18 / 18 · toàn bộ 1.391 test xanh. Còn: nối FID-023 / 024 + adapter GPT (README + USD).
- **QĐ 332 (Andy Tin #1728, [nguồn](../../source/20261115_andy_aln_qd332_tach_t28a_t28b.md)):** T28 tách → **T28a Foundation ✅** · **T28b Decision Policy Integration ⏳** sau FID-023 / 024 / 025 có interface ổn định.

<a id="sc-20261115-14"></a>
### SC-20261115-14 — `[Dữ liệu · ALN-329]` **QĐ 329** M04 = metadata + trình tự khung trước · M04a xong: `_09` / `_14` không liên kết lượt quay với DEV · không đổi chia tập
**Kế hoạch:** ALN-329 (T44 M04a) · [nguồn QĐ 329](../../source/20261115_andy_aln_qd329_m04_metadata_truoc.md) (Andy Tin #1724) · [V3_KIEM_KE §7](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/README.md) · RPT-046 §0.5
- Andy: câu hỏi chỉ là "hai video có cùng lượt quay không" → kiểm metadata + trình tự khung trước; DINOv2 + SIFT chỉ khi chia tập cần → README v1.1 EXP-135 không làm.
- Kết quả (V0): không EXIF, cùng cỡ + bảng nén → metadata ảnh không phân lượt · 13 `new_inspection_*` bộ đếm khung riêng, tên không ngày · `old_video_2` → `3` cách ~28 giây (cùng máy, cùng ngày, cáp B) = một buổi, đều DEV · `_09` / `_14` không liên kết → chia tập giữ nguyên.

<a id="sc-20261115-13"></a>
### SC-20261115-13 — `[Dữ liệu · Gold · EXP-135]` EXP-135 M04 đã chạy: **Q3 INCONCLUSIVE** · 102 cặp video: `_14` / `_09` **0 ứng viên** · POSSIBLE 2 · UNKNOWN 100 · cổng M04 chưa mở
**Kế hoạch:** ALN-329 (T44) · [EXP-135 README §8 / §9](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/README.md) · RPT-046 §0.5 + TASK §6b 0c
- Lượt 1 hỏng do lỗi SIFT của Claude (khớp đổ về 1 điểm → inlier thổi phồng) → lưu `luot1_loi_sift/`, sửa (khớp 1–1 + loại biến đổi suy biến), khoá lại ngưỡng, chạy lượt 2.
- Lượt 2: âm (khác cáp + cùng video cách ≥ 5.000 khung, 1.020 cặp) không vượt 13 inlier; cặp chồng thật lên hàng trăm → SIFT đặc hiệu. Nhưng mẫu dương "khung cách ≤ 12" chỉ ~15 % chồng thật (lỗi thiết kế mẫu) → τ2_cao = 0 → Q3 INCONCLUSIVE theo luật khoá trước; tầng 1 bỏ sót ~58 %.
- 102 cặp thật: 0 cặp khung vượt vùng âm (max 9) · ứng viên chỉ do cosine: `inspection_19`↔`20`, `old_video_2`↔`3` → trang Andy 10 cặp. Đề xuất README v1.1 (P1 sạch · SIFT mọi khung cho `_14` / `_09`).

![Phân bố mẫu EXP-135](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/figs/phan_bo_mau.png)
*Cách đọc: phải — âm (xám / đỏ) không vượt ~13 inlier; dương có đuôi lên hàng trăm.*

<a id="sc-20261115-12"></a>
### SC-20261115-12 — `[Dữ liệu · Gold · ALN-329 · EXP-135]` **QĐ 328** T44 kiểm máy M05–M07 xong · `_14` = **MEASURED** · EXP-135 (M04 cùng đoạn cáp) APPROVED
**Kế hoạch:** ALN-329 (T44) · [KE_HOACH_CHUAN §0.5](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md) · [TASK v0.2 T44 / §6b 0c](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) · [nguồn QĐ 328](../../source/20261115_andy_aln_qd328_duyet_exp135_14_measured.md) (Andy Tin #1723)
- `scripts/v31_kiem_may.py` → [V3_1/](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/V3_1/): **M07** `_09` cáp A (sợi 71,2 px, mask SAM, 7 / 10) · `_14` cáp A PROVISIONAL (pixel 60 → ≈ 64 px, dải ≈ 240 px) · **M05** quét 42.044 ảnh + 7.896 tệp chữ → 533 ảnh dẫn xuất `_09` / `_14` · **M06** bảng lịch sử dùng 18 video.
- **Phát hiện (V0):** `_14` không chỉ bị xếp nhóm — EXP-065 đo đặc tính 94 ảnh bóng · luật bóng T1-15 (QĐ 221) thử trên 10 ảnh `_14` · 5 ảnh từng xếp Deposit → V3 đếm sót (ghi 0). T1-15 chưa vào code / nháp B. → **QĐ 328: `_14` MEASURED**, không dùng đánh giá luật bóng / deposit-trong-bóng.
- README EXP-135: Grok (duyệt có điều kiện nhẹ, 3 P0 → v0.2) · GPT (không duyệt v0.1: mẫu kiểm quá dễ · chỉnh ngưỡng trên chính mẫu · top-5 bỏ sót · thiếu cáp C → v0.3: P1 / P2 / N1 / N2, tách ngưỡng ↔ kiểm theo video, candidate_recall, Q3 PASS / PASS_PROXY / INCONCLUSIVE / FAIL) → **v1.0 APPROVED**.
- Sự cố: lệnh PowerShell ghi hỏng `configs/pipeline_map.yaml` → khôi phục từ HEAD (khớp 100 %), sửa lại bằng Edit.

<a id="sc-20261115-11"></a>
### SC-20261115-11 — `[Dữ liệu · Gold · ALN-329]` **QĐ 327** duyệt rà chéo V3 (CONS-074, GPT ×2 + Grok): V3 → **V3.1** · `_14` = Gold v1 có hạn chế · CALIB độc lập để trống · T44 kiểm máy
**Kế hoạch:** ALN-329 (T44) · T45 (Andy xin video mới) · [báo cáo tổng hợp CONS-074 v1.0](../../consultations/ALN-CONS-074_20261115_CONSULTATION_REPORT_TONG_HOP_RA_CHEO_V3.md) APPROVED (Andy Tin #1716) · [nguồn QĐ 327](../../source/20261115_andy_aln_qd327_duyet_cons074_v31_chia_tap.md)
- Rà chéo: GPT ×2 + Grok cùng kết luận — chia theo video đúng, **chưa đủ để vẽ Gold độc lập**: chưa kiểm **cùng đoạn cáp vật lý** + **ảnh dẫn xuất** (2 lỗ Claude tự rà V3 bỏ sót). 4 "lỗi số" GPT nêu đã đối chiếu manifest (V0): không lỗi, do phiếu ghi thiếu.
- Quyết (10 mục): V3 giữ + cột vai trò / tiếp xúc / đoạn cáp · `_14` Gold v1 có hạn chế (thay phần QĐ 295) · `_09` pilot đo công · E3 DEV_REGRESSION · old_old REFERENCE_ONLY · CALIB độc lập trống · T44 M04–M07 → GOLD_PREPARATION_GATE · lineage + `gold_lock` · lớp hiếm INCONCLUSIVE · lô mới gán vai trò trước khi mở ảnh.
- Cập nhật cùng lượt: V3 README v1.2 §7 · TASK v0.2 T44 / T45 + §6c · backlog ALN-329 → To Do · PROJECT_STATUS QĐ 327.
- Không nhận: CALIB = `inspection_20` + `old_video_2` (Grok, thiếu căn cứ) · cosine một ngưỡng làm kết luận cùng đoạn.

<a id="sc-20261115-10"></a>
### ★ SC-20261115-10 — **MỐC DỰ ÁN (Andy: "phiên này rất quan trọng"):** chốt **kiến trúc đích** AutoLine + **đồng bộ toàn bộ hệ tài liệu ISO** + **một kế hoạch duy nhất** (QĐ 319–326, phiên 49–50, 14–15/11)
**Kế hoạch:** ALN-324 Done · ALN-325 (FID-026) · ALN-328 (EXP-123) · ALN-329 (V3.1) · [ALN-SES-20261115-50](../../sessions/2026-11/ALN-SES-20261115-50.md) · commit `d664fcb` (Andy Tin #1707) · Andy Tin #1708 "ghi vào sổ cái, phiên này rất quan trọng"

**Vì sao là mốc:** trước phiên này dự án có **hai kiến trúc chạy song song trên giấy** — kiến trúc mới (QĐ 319) chỉ ở 3 tệp, còn SRS (dừng ở QĐ 175), bộ FINAL (CONS-040, đứng *trên* lưu đồ theo thứ bậc), CLAUDE.md, AIMS vẫn ghi kiến trúc cũ → theo luật, kiến trúc cũ vẫn "thắng". Sau phiên này: **một kiến trúc · một chuẩn · một kế hoạch**, máy tự giữ link luôn mới.

| | Trước (đầu phiên 50) | Sau (cuối phiên 50) |
|---|---|---|
| Kiến trúc | lưu đồ v1.1 (QĐ 320) chỉ ở SAD §1 + FID-026 + RPT-046 §4a; CONS-040 A1 / A3–A6 (GPT zero-shot một mình, không union) còn hiệu lực | **lưu đồ v1.5 = tệp 0 bộ FINAL**, thắng CONS-040 (A1 / A3–A6 hết hiệu lực) · 54 ô + 02a / 02b / 15a / 28a / 35a / K0 |
| Chuẩn lớp | "chuẩn = chuyên gia Hydro, 7 lớp, không other" (QĐ 18 / 279) còn ở SRS / CLAUDE.md / AIMS | **cây lớp AutoLine (8 lớp + OTHER, tăng / giảm theo khách) + bảng đặc tả có đo**, chung người + máy; Hydro = nguồn ảnh / vết · mẫu đo · định nghĩa tham chiếu (QĐ 324) |
| Gold | "không vẽ bộ kiểm riêng" (QĐ 57) mâu thuẫn "GOLD v1 ngay đầu" (QĐ 319) | **Gold là cổng chấm**, không là điều kiện bắt đầu: giữ chỗ video ngay lúc nhận ảnh · vẽ ở ô 28a với G1 thước đo / G2 hai lượt / G3 nguồn ngoài hệ · chưa có Gold → NOT EVALUABLE (QĐ 322 / 325) |
| Tên "L1" | 4 nghĩa (AIMS 5 lớp · mức tự động · tầng cây · người) | L1 / L2 / L3 **chỉ** cho mức tự động; AIMS = K1–K5 (QĐ 321) |
| Kế hoạch | RPT-046 v1.5 + TASK v0.1 (viết trước QĐ 318) | **TASK v0.2 = kế hoạch duy nhất** (QĐ 326): 43 task · 10 FID · EXP-110…134; kế hoạch duyệt khác → RPT-046 + FID |
| SRS / SAD / AIMS | v3.7 / v1.3–1.4 / v2.21 | **v3.10 (+ KT-001…014) / v1.6 / v2.23** |
| Theo dõi | đường dẫn rải rác | [BAN_DO_TAI_LIEU_HE_THONG](../BAN_DO_TAI_LIEU_HE_THONG.md) máy sinh, tự trỏ bản mới nhất (test giữ) |

**Quyết định của mốc:** QĐ 318 (GPT trước mắt) · 319 (kiến trúc đích) · 320 (lưu đồ v1.1) · **321** (K1–K5) · **322** (Gold là cổng chấm) · **323** (EDA, K0) · **324** (chuẩn = đặc tả) · **325** (G1–G3 · ô 54 · ô 15a RAG) · **326** (TASK v0.2 duy nhất).
**Bằng chứng giữ đúng đường:** `test_bo_chot` (tệp 0) · `test_ban_do_tai_lieu` · CLAUDE.md chuỗi đọc kiến trúc → kế hoạch → trạng thái · 1373 test xanh · `progress` 0 vi phạm.
**Còn mở sau mốc:** Andy rà chéo V3 (GPT CONS-074: `_14` không còn Gold sạch, kiểm cùng đoạn cáp) · "ok" FID-026 → code cổng VLM · scratch dọc / chéo · Phần D "loại box" → "ẩn, vẫn lưu" · lưu đồ FINAL cũ bản EN chưa vẽ lại.
Hình: [figs/SC-20261115-10_MOC_KIEN_TRUC/](figs/SC-20261115-10_MOC_KIEN_TRUC/).

![Kiến trúc đích v1.5](figs/SC-20261115-10_MOC_KIEN_TRUC/kien_truc_dich_v15.png)
*Cách đọc: lưu đồ kiến trúc đích v1.5 — khối 0 tiếp nhận + vai trò data (trên) · cold start: candidate mọi nguồn → đặc tính → cổng VLM → Decision Policy → mức tự động → người xác nhận · Good enough 2 cổng (Gold vẽ ô 28a) · Stage 1 · Stage 2 → ô 54 bàn giao; K0 (phải trên) = tri thức nền.*

![QĐ trong tài liệu — trước](figs/SC-20261115-10_MOC_KIEN_TRUC/qd_truoc_dong_bo.png)
![QĐ trong tài liệu — sau](figs/SC-20261115-10_MOC_KIEN_TRUC/qd_sau_dong_bo.png)
*Cách đọc: số QĐ gần đây (176 → 321 / 326) có mặt trong từng tài liệu điều khiển, trên = đầu phiên 50, dưới = cuối phiên 50. SRS 1 → 21 · CONS-040 1 → 6 · SOFTWARE_ARCHITECTURE 10 → 23 · kế hoạch RPT-046 33 → 40: hệ tài liệu đã theo kịp các quyết định.*

<a id="sc-20261115-09"></a>
### SC-20261115-09 — **Tổng kết phiên 50:** 25 dòng tin (#1668–#1706) · QĐ 321–326 (6) · rà chéo kiến trúc ↔ ISO + đồng bộ toàn bộ tài liệu · TASK v0.2 = kế hoạch duy nhất · tư vấn Copilot ×2 + GPT ×2 (CONS-074 có trả lời) · 0 CA · 0 USD · **chưa commit** · 1373 test xanh
**Kế hoạch:** ALN-324 Done · ALN-325 / 326 / 328 / 329 chờ Andy · [ALN-SES-20261115-50](../../sessions/2026-11/ALN-SES-20261115-50.md) · [TASK v0.2](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md)
- Kiến trúc đích lưu đồ v1.5 = tệp 0 bộ FINAL; chuẩn = cây lớp + đặc tả đo; Gold là cổng chấm (giữ chỗ video, G1–G3); ô 15a RAG chưa bật; ô 54 bàn giao.
- SRS v3.10 · SAD v1.6 · AIMS v2.23 · CONS-040 v1.6 · REF-013 v2.5 · CLAUDE.md · bản đồ tài liệu máy sinh.
- Phiên sau theo TASK v0.2 §6b: Andy rà chéo V3 + các quyết định bước 0 → code FID-026.
Hình: [figs/SC-20261115-09_PHIEN50/](figs/SC-20261115-09_PHIEN50/).

![QĐ trong tài liệu cuối phiên 50](figs/SC-20261115-09_PHIEN50/qd_trong_tai_lieu_cuoi_phien50.png)
*Cách đọc: số QĐ 176–326 có trong từng tài liệu điều khiển cuối phiên 50 — so với đầu phiên (SC-20261115-03): SRS 1 → 21, SOFTWARE_ARCHITECTURE 10 → 23, kế hoạch RPT-046 33 → 40.*

<a id="sc-20261115-08"></a>
### SC-20261115-08 — `[Kế hoạch · ALN-324]` **RPT-046 KE_HOACH_CHUAN v1.6 + TASK v0.2**: một danh sách duy nhất 43 task · 10 FID · EXP-110…134 theo QĐ 318–325
**Kế hoạch:** ALN-324 · [KE_HOACH_CHUAN v1.6](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md) §0 · [TASK v0.2](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) (Andy Tin #1699)
- §0 v1.6: bảng 11 điều v1.5 bị thay (ngân sách GPT · không REJECT · E3 so sánh · cold start mọi nguồn · GPT thay Qwen · nháp B · 2 cổng · G1–G3 · 15a / 54 / K0) + việc phiên 49 / 50 → task.
- TASK v0.2: T01–T43; EXP-123 = RAG nên dời mã giữ chỗ v0.1 (đối chứng T34 → EXP-124 … V19 → EXP-132); mới EXP-133 GPT Discovery · EXP-134 cổng VLM A/B · FID-000 v1.0 · FID-028 pixel candidate · FID-029 bàn giao.
- DRAFT chờ Andy duyệt; làm ngay được (0 USD): FID-000 v1.0 · FID-002 v0.7 · FID-022 / 023 / 028 · CONS-072 · lưu đồ EN · ánh xạ 54 ô.
Hình: [figs/SC-20261115-07_QD325_V15/](figs/SC-20261115-07_QD325_V15/) (lưu đồ v1.5 — kế hoạch bám ô lưu đồ).

![Lưu đồ v1.5 (kế hoạch v1.6 bám ô)](figs/SC-20261115-07_QD325_V15/kien_truc_v15.png)
*Cách đọc: mỗi task trong TASK v0.2 ghi cột "Ô lưu đồ" — tra số ô trên hình này.*

<a id="sc-20261115-07"></a>
### SC-20261115-07 — `[Kiến trúc · Gold · RAG · ALN-325 / 328]` **QĐ 325** Gold có trợ giúp không rò (G1–G3) · ô 54 Bàn giao khách · ô 15a RAG chưa bật · README **EXP-123** RAG vết dài mảnh (DRAFT) · lưu đồ **v1.5**
**Kế hoạch:** ALN-325 · ALN-328 · [nguồn QĐ 325](../../source/20261115_andy_aln_qd325_gold_tro_giup_ban_giao_o_rag.md) (Andy Tin #1693) · [EXP-123](../../../../experiments/ALN-EXP-123_20261115_RAG_VET_DAI_MANH/README.md) · [RPT-047 §3b–§3d](../../reports/ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md)
- Ô 28a: G1 thước đo (máy đo chỗ người khoanh, không chỉ chỗ) · G2 hai lượt (tự vẽ → khoá → gợi ý bổ sung, gắn cờ) · G3 gợi ý từ nguồn ngoài hệ đang chấm.
- Ô 54 bàn giao chỉ khi ô 53 đạt. Ô 15a RAG ví dụ: chưa bật, chờ EXP-123 (kiểm kê RAG: vận hành 0 RAG; số "Anchor Bank" Copilot = LVL v1.5 khoá → loại).
- SRS v3.10 (KT-012…014) · SOFTWARE_ARCHITECTURE v1.6.
Hình: [figs/SC-20261115-07_QD325_V15/](figs/SC-20261115-07_QD325_V15/).

![Lưu đồ v1.5](figs/SC-20261115-07_QD325_V15/kien_truc_v15.png)
*Cách đọc: ô 15a (vàng, giữa ô 15 và 16) nối nét đứt "chưa bật"; ô 28a trong khối Good enough ghi G1 / G2 / G3, có ô G3S cạnh bên; ô 54 cuối cùng dưới ô 53.*

<a id="sc-20261115-06"></a>
### SC-20261115-06 — `[Kiến trúc · ISO · ALN-325]` **QĐ 324** chuẩn = cây lớp AutoLine + bảng đặc tả có đo (không phải Hydro) · đồng bộ toàn bộ tài liệu theo kiến trúc đích
**Kế hoạch:** ALN-325 · [nguồn QĐ 324](../../source/20261115_andy_aln_qd324_chuan_la_dac_ta_khong_la_hydro.md) (Andy Tin #1685–#1687) · [RPT-047 §00](../../reports/ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md) · tranh luận T38 / T39 (RPT-038 §9b)
- Hydro GT: tìm chỗ không lớp · mẫu đo đặc tả · định nghĩa tham chiếu — không chuẩn lớp / Gold / cỡ box. Bộ lớp 8 + OTHER, tăng / giảm theo khách.
- Đã sửa: SRS v3.9 (16 dòng [QĐ 324] + KT-001…011) · SAD v1.5 · lưu đồ v1.4 · RPT-012 v1.4 (tệp 0 = kiến trúc đích) · CONS-040 v1.6 (A1 / A3–A6 hết hiệu lực) · AIMS v2.23 · CLAUDE.md · FID-026 v0.3 · taxonomy · pipeline_map · REF-013 v2.4 · RPT-008 v1.3.
- Còn: lưu đồ cũ `luu_do_stage_0_1_2` chưa vẽ lại · ánh xạ 53 ô ↔ 12 bước · chưa duyệt G1–G3 / ô 54 / ô RAG.
Hình: [figs/SC-20261115-06_QD324_DONG_BO/](figs/SC-20261115-06_QD324_DONG_BO/).

![QĐ trong tài liệu sau đồng bộ](figs/SC-20261115-06_QD324_DONG_BO/qd_trong_tai_lieu_sau.png)
*Cách đọc: so với hình SC-20261115-03 (trước khi đồng bộ), SRS 1 → 20 QĐ, CONS-040 1 → 6, SOFTWARE_ARCHITECTURE 10 → 22. Phần lớn QĐ còn lại chỉ là duyệt README / kết quả EXP, không cần vào SRS.*

<a id="sc-20261115-05"></a>
### SC-20261115-05 — `[Kiến trúc · ALN-325]` **QĐ 323** lưu đồ kiến trúc **v1.3**: EDA + chuẩn hoá ảnh · kho tri thức nền K0 · đường đặc tả → train (+ v1.2a ô 07 / 28a)
**Kế hoạch:** ALN-325 · [nguồn QĐ 323](../../source/20261115_andy_aln_qd323_luu_do_v13_eda_tri_thuc_nen.md) (Andy Tin #1681 / #1682)
- v1.2a: ô 07 = video giữ chỗ cho Gold, chưa vẽ · ô 28a = vẽ Gold sau khi đóng băng (07 → 28a → 29).
- v1.3: 02a EDA lọc trùng · 02b cắt dải cáp / che thước · K0 (Hydro · LineVue · hồ sơ · REF-018 · checkpoint RF) nối 08 / 09 / 10, nét đứt sang 47 · 05 → 09 · 15 ⇢ 46.
- Đặc tính kỹ thuật không pretrain RF; vào train gián tiếp qua nhãn + kiểm nhãn (ô 46) + bộ gọi lớp DINOv2 + đặc tính (ô 47).
Hình: [figs/SC-20261115-05_QD323_V13/](figs/SC-20261115-05_QD323_V13/).

![Lưu đồ v1.3](figs/SC-20261115-05_QD323_V13/kien_truc_v13.png)
*Cách đọc: K0 (hình trụ góc phải trên) là kho tri thức nền, nối vào ô 08 / 09 / 10 và nét đứt xuống ô 47; khối 0 có thêm 02a / 02b; ô 28a trong khối Good enough là nơi vẽ Gold.*

<a id="sc-20261115-04"></a>
### SC-20261115-04 — `[Kiến trúc · Gold · ALN-325]` **QĐ 322** (M1): Gold là cổng chấm, không là điều kiện bắt đầu · lưu đồ kiến trúc **v1.2**
**Kế hoạch:** ALN-325 · [nguồn QĐ 322](../../source/20261115_andy_aln_qd322_gold_la_cong_khong_la_dieu_kien_bat_dau.md) (Andy Tin #1679) · [RPT-047 §3a](../../reports/ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md) · tư vấn GPT (`Andy_Note/GPT.md`, sha `d52f84f7…`)
- Khách / cáp mới bắt đầu vận hành ngay, không cần Gold. Nhãn người sửa từ nháp = dữ liệu phát triển, không phải Gold.
- Ô 03 giữ chỗ video Gold trước khi ai xem nháp. Ô 07 vẽ Gold khi cần chấm cổng. Ô 35a NOT EVALUABLE: không tự PASS, không lên Stage 1.
- QĐ 57 giữ tinh thần, thay mục 1–2. SRS v3.8 (CS-002) · SOFTWARE_ARCHITECTURE v1.4a. M2–M5 chờ Andy.
Hình: [figs/SC-20261115-04_QD322_GOLD/](figs/SC-20261115-04_QD322_GOLD/).

![Lưu đồ v1.2](figs/SC-20261115-04_QD322_GOLD/kien_truc_v12.png)
*Cách đọc: khối 0 trên cùng: ô 06 DEV "bắt đầu vận hành ngay, không cần Gold"; ô 07 Gold "vẽ khi cần chấm cổng"; dưới khối Good enough có ô 35a NOT EVALUABLE. Đọc chi tiết ở bản gốc KIEN_TRUC_DICH_QD319.png.*

<a id="sc-20261115-03"></a>
### SC-20261115-03 — `[Kiến trúc · ISO · ALN-325]` Rà chéo kiến trúc đích ↔ hệ ISO (**ALN-RPT-047**) · SOFTWARE_ARCHITECTURE v1.4 · **QĐ 321** đổi tên 5 lớp kiểm soát AI thành K1–K5
**Kế hoạch:** ALN-325 (dừng để rà trước) · [ALN-RPT-047 v0.2](../../reports/ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md) · [nguồn QĐ 321](../../source/20261115_andy_aln_qd321_doi_ten_5_lop_k1_k5.md) (Andy Tin #1670–#1675)
- SOFTWARE_ARCHITECTURE v1.4 viết lại §1 / §2 / §5 + luật 6 theo lưu đồ v1.1 (QĐ 319 / 320).
- Rà 145 QĐ (176–321) × 7 tài liệu: SRS và bộ FINAL chỉ có 1 QĐ. Các QĐ đổi thiết kế (313 · 316 · 317 · 304 / 306 · 222 / 297 · 295) chưa vào SRS / FINAL. Có 5 mâu thuẫn M1–M5 chờ Andy quyết.
- QĐ 321: AIMS §8 đổi L1–L5 thành K1–K5 (5 lớp là thiết kế của khuôn ISO_lean_template, không phải điều khoản ISO). L1 / L2 / L3 chỉ dùng cho mức tự động.
Hình: [figs/SC-20261115-03_RA_CHEO_QD321/](figs/SC-20261115-03_RA_CHEO_QD321/).

![QĐ trong tài liệu](figs/SC-20261115-03_RA_CHEO_QD321/qd_trong_tai_lieu.png)
*Cách đọc: mỗi thanh = số QĐ (trong 145 QĐ từ 176 đến 321) được nhắc trong tệp. Thanh ngắn = tệp chưa cập nhật các QĐ gần đây; SRS và bộ FINAL gần như chưa có.*

<a id="sc-20261115-02"></a>
### SC-20261115-02 — **Tổng kết phiên 49:** 29 dòng tin (#1637–#1667) · QĐ 318–320 (3) · kiến trúc đích AutoLine + lưu đồ v1.1 APPROVED · FID-026 v0.2 DRAFT · GPT phản biện kiến trúc (chưa lưu CONS) · 0 CA · 0 USD · **đã commit** (chưa push) · 1371 test xanh
**Kế hoạch:** ALN-325 / 326 / 324 / 327 · [ALN-SES-20261115-49](../../sessions/2026-11/ALN-SES-20261115-49.md)
- VLM trước mắt = GPT, kiến trúc đổi được model (QĐ 318).
- Kiến trúc đích (QĐ 319) qua 5 vòng sơ đồ Claude ↔ GPT; lưu đồ v1.1 53 ô + mã James = quy trình hiện hành (QĐ 320).
- Cổng VLM FID-026: khoá tên enum · bảng phối hợp đặc tính ↔ GPT ↔ DINOv2 · PREFILL = L2 theo lớp.
Hình: [figs/SC-20261115-02_PHIEN49/](figs/SC-20261115-02_PHIEN49/).

![Tổng kết phiên 49](figs/SC-20261115-02_PHIEN49/tong_ket_phien49.png)
*Cách đọc: lưu đồ kiến trúc đích v1.1 thu nhỏ — kết quả chính của phiên; đọc chi tiết ở bản gốc KIEN_TRUC_DICH_QD319.png theo số ô 01 → 53.*

<a id="sc-20261115-01"></a>
### SC-20261115-01 — `[Kiến trúc · ALN-325]` **QĐ 320** lưu đồ kiến trúc đích v1.1: hồ sơ sợi vào GPT từ đầu · DINOv2 gọi lớp · mức L1 / L2 / L3 · đánh số ô
**Kế hoạch:** ALN-325 · FID-026 v0.2 DRAFT · [nguồn QĐ 320](../../source/20261115_andy_aln_qd320_luu_do_v11_ho_so_soi_gpt_dinov2.md) (Andy Tin #1663 / #1664)
- Hồ sơ sợi (bề rộng, hướng) → GPT Discovery (phóng ô) + prompt gọi tên. DINOv2 + đặc tính (EXP-118, 0,68) gọi lớp ở Stage 1, train lại Stage 2.
- L1 / L2 / L3 chỉ là mức tự động theo lớp (QĐ 119): L1 máy nháp · L2 điền sẵn (PREFILL) · L3 tự chấp nhận + kiểm mẫu. Ô người = "Người xác nhận".
- 53 ô đánh số 01–53, kèm mã ô James [J1-n] / [J2-n].
Hình: [figs/SC-20261115-01_QD320/](figs/SC-20261115-01_QD320/).

![Lưu đồ v1.1](figs/SC-20261115-01_QD320/kien_truc_dich_v11.png)
*Cách đọc: đọc theo số 01 → 53 từ trên xuống; mã [J1-n] / [J2-n] = ô tương ứng slide 1 / 2 James; đường đậm = hồ sơ sợi vào GPT.*

<a id="sc-20261114-36"></a>
### SC-20261114-36 — `[Kiến trúc · ALN-325]` **QĐ 319** duyệt kiến trúc đích AutoLine (lưu đồ v1.0) · GPT Discovery cold start luôn chạy
**Kế hoạch:** ALN-325 · [nguồn QĐ 319](../../source/20261114_andy_aln_qd319_duyet_kien_truc_dich.md) (Andy Tin #1648 / #1650) · phản biện Claude ↔ GPT qua sơ đồ 4 → 7 / final + 7 sửa (Tin #1638–#1649)
- Chia tập theo video ngay đầu: DEV · CALIB · GOLD v1 (độc lập) · TẬP ĐO CÔNG. Mọi nguồn candidate chạy; profile chỉ chỉnh mức tin.
- GPT: Discovery luôn chạy ở cold start, Stage 1 chỉ OOD / audit; gọi lớp qua cổng VLM, mặc định A. Đặc tính DESCRIPTIVE_ONLY tới khi VALIDATED; PREFILL theo lớp.
- Good enough = 2 cổng riêng (chất lượng Gold + công người). Stage 2 duyệt riêng. Duyệt kiến trúc ≠ duyệt chạy.
Hình: [figs/SC-20261114-36_QD319/](figs/SC-20261114-36_QD319/).

![Kiến trúc đích QĐ 319](figs/SC-20261114-36_QD319/kien_truc_dich_qd319.png)
*Cách đọc: từ trên xuống — chia data → cold start (slide 1 James) → cổng good enough 2 nhánh → Stage 1 → Stage 2. Màu: vàng GPT · xanh máy · cam người · tím đặc tính · lục train · viền đứt = cổng quyết định.*

<a id="sc-20261114-35"></a>
### SC-20261114-35 — `[Kiến trúc · ALN-325]` **QĐ 318** VLM trước mắt = GPT · Qwen / model miễn phí nghiên cứu sau · kiến trúc phải thay được model
**Kế hoạch:** ALN-325 (mới, README chưa viết) · ALN-316 hạ ưu tiên · [nguồn QĐ 318](../../source/20261114_andy_aln_qd318_gpt_truoc_mat_kien_truc_doi_model.md) (Andy Tin #1640)
- Lý do: Qwen hiện yếu; GPT là nguồn zero-shot mạnh nhất đã đo. QĐ 201 không còn áp cho phần VLM; tiêu tiền vẫn hỏi Andy.
- Việc kế: cổng VLM chung (cùng đầu vào: overlay + thẻ đặc tính pixel + class card · cùng JSON · cùng thước) + EXP 3 nhánh (chỉ ảnh / + overlay / + số) trên pilot T11.
Hình: [figs/SC-20261114-35_QD318/](figs/SC-20261114-35_QD318/).

![QĐ 318](figs/SC-20261114-35_QD318/qd318.png)
*Cách đọc: vai trò VLM theo thời gian — GPT nay, model miễn phí sau, qua cùng một cổng.*

<a id="sc-20261114-34"></a>
### SC-20261114-34 — **Tổng kết phiên 48:** 64 dòng tin (#1550–#1635, 2 cửa sổ) · QĐ 306–317 (12) · EXP-119 DONE · EXP-120 DONE KHÔNG ĐẠT · tư vấn CONS-069 / 070 / 071 · CA-051 (đóng) · T33 / T34 · 0 USD · **chưa commit** · 1371 test xanh
**Kế hoạch:** ALN-312…315 Done · ALN-316 / 323 / 324 chờ Andy · [ALN-SES-20261114-48](../../sessions/2026-11/ALN-SES-20261114-48.md)
- Nháp Stage 1 = B (bỏ gate + tắt gộp dài, lưu box ngoài top-7): R 0,42 → 0,53; xếp hạng A không bớt xoá.
- Kiến trúc Andy (QĐ 313): tiêu chuẩn pixel dẫn đường → nhãn chuẩn L1 → train RF 1 lớp + bộ gọi lớp riêng; cold start khách mới (QĐ 314–317).
- Kế hoạch chi tiết 27 task (FID-022…027, EXP-123…131) chờ duyệt.
Hình: [figs/SC-20261114-34_PHIEN48/](figs/SC-20261114-34_PHIEN48/).

![Tổng kết phiên 48](figs/SC-20261114-34_PHIEN48/tong_ket_phien48.png)
*Cách đọc: trái — R tìm vết theo cách chọn box (B được chọn); phải — độ đúng các luật tiêu chuẩn / gọi lớp trên box đã là vết (đỏ = abrasion còn yếu).*

<a id="sc-20261114-33"></a>
### SC-20261114-33 — `[Kiến trúc · ALN-316]` **QĐ 317** vai trò Qwen: không tìm vết; chỉ gọi lớp trên box RF khi EXP-121 đo đạt; chưa chọn 2B / 4B
**Kế hoạch:** ALN-316 (EXP-121 README DRAFT) · [nguồn QĐ 317](../../source/20261114_andy_aln_qd317_vai_tro_qwen_goi_lop.md) (Andy Tin #1623)
- Lý do giữ: cold start khách chưa có nhãn — Qwen đọc class card bằng chữ, DINOv2 cần mẫu đã gán. Không đạt → bỏ Qwen.
Hình: [figs/SC-20261114-33_QD317/](figs/SC-20261114-33_QD317/).

![QĐ 317](figs/SC-20261114-33_QD317/quy_trinh.png)
*Cách đọc: bước 5 (ô xanh lá) — Qwen / DINO chỉ gọi lớp trên vùng RF đã tìm.*

<a id="sc-20261114-32"></a>
### SC-20261114-32 — `[Kiến trúc · ALN-323]` **QĐ 316** giữ danh sách 7 việc máy không tự làm (chưa có số / người xác nhận)
**Kế hoạch:** [nguồn QĐ 316](../../source/20261114_andy_aln_qd316_danh_sach_khong_tu_dong.md) (Andy Tin #1621) · RPT-046 §3.0 · CONS-071 §4
- Không tự: chọn Qwen làm chính · chuyển Stage 1 vì vài chục mẫu · gold 20–30 ảnh làm nghiệm thu · áp toàn bộ ngưỡng cũ · khai lớp mới · loại box theo hồ sơ · train RF chưa duyệt. Người vẫn thử qua README (QĐ 275).
Hình: [figs/SC-20261114-32_QD316/](figs/SC-20261114-32_QD316/).

![QĐ 316](figs/SC-20261114-32_QD316/quy_trinh.png)
*Cách đọc: quy trình cold start (QĐ 315) mà danh sách QĐ 316 áp vào — các cổng đỏ / vàng là nơi máy dừng chờ người.*

<a id="sc-20261114-31"></a>
### SC-20261114-31 — `[Kiến trúc · ALN-323]` **QĐ 315** duyệt quy trình 7 bước cold start → Stage 1 cho khách / miền mới (thiết kế chuẩn, RPT-046 §3.0)
**Kế hoạch:** ALN-323 · [nguồn QĐ 315](../../source/20261114_andy_aln_qd315_duyet_quy_trinh_7_buoc_cold_start.md) (Andy Tin #1618) · [RPT-046 §3.0](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md)
- 3 tập phát triển / hiệu chỉnh / gold · so hồ sơ nền 5 trạng thái · Qwen / DINO chỉ gọi lớp · cổng PASS_LIMITED / INCONCLUSIVE / FAIL; code từng bước cần README.
Hình: [figs/SC-20261114-31_QD315/](figs/SC-20261114-31_QD315/).

![QĐ 315](figs/SC-20261114-31_QD315/quy_trinh.png)
*Cách đọc: quy trình 7 bước đã duyệt làm thiết kế chuẩn — hàng trên bước 1–5, cột trái 5 trạng thái so hồ sơ nền, dưới phải người xác nhận → cổng good enough.*

<a id="sc-20261114-30"></a>
### SC-20261114-30 — `[Kiến trúc · ALN-323]` **QĐ 314** duyệt hướng: data / cáp mới khởi động từ định nghĩa sơ bộ + so hồ sơ đặc tính; không mượn GT nguồn khác
**Kế hoạch:** ALN-323 · [nguồn QĐ 314](../../source/20261114_andy_aln_qd314_duyet_huong_du_lieu_moi_so_ho_so.md) (Andy Tin #1616) · [CONS-071 §4](../../consultations/ALN-CONS-071_20261114_CONSULTATION_REPORT_TONG_HOP_COLD_START_HO_SO.md)
- Chỉ mục 1 (hướng); quy trình 7 bước, vai trò Qwen, README thử gán hồ sơ — chưa duyệt.
Hình: [figs/SC-20261114-30_QD314/](figs/SC-20261114-30_QD314/).

![QĐ 314](figs/SC-20261114-30_QD314/quy_trinh.png)
*Cách đọc: quy trình đề xuất (chưa duyệt) cho khách / miền mới — QĐ 314 chỉ duyệt hướng "đo đặc tính → so hồ sơ → trong dải / lệch / lớp lạ".*

<a id="sc-20261114-29"></a>
### SC-20261114-29 — `[Kiến trúc · ALN-323]` Tư vấn **ALN-CONS-071** (Grok + GPT): cold start khách / miền mới · gold theo miền · so hồ sơ nền ↔ hồ sơ lỗi
**Kế hoạch:** ALN-323 · [báo cáo tổng hợp v1.0](../../consultations/ALN-CONS-071_20261114_CONSULTATION_REPORT_TONG_HOP_COLD_START_HO_SO.md) (Andy Tin #1608–#1614)
- Đồng ý hướng Andy; sửa đề xuất Claude: Qwen chỉ gọi lớp trên vùng RF · 3 tập phát triển / hiệu chỉnh / gold · 2 hồ sơ + máy trạng thái MATCH … COLD_START · cổng PASS_LIMITED / INCONCLUSIVE / FAIL.
- Phát hiện: L_tb đổi chiều có thể do khác vùng đo (mask ↔ box). Việc đầu: thử gán hồ sơ nền bỏ-1-video.
Hình: [figs/SC-20261114-29_CONS071/](figs/SC-20261114-29_CONS071/).

![CONS-071](figs/SC-20261114-29_CONS071/quy_trinh.png)
*Cách đọc: quy trình cold start → Stage 1 cho khách / miền mới; cột trái = 5 trạng thái so hồ sơ nền; dưới phải = cổng good enough 3 kết quả.*

<a id="sc-20261114-28"></a>
### SC-20261114-28 — `[Kiến trúc · RPT-046 §4b]` **QĐ 313** duyệt có điều kiện kiến trúc Andy + lộ trình sau V2 (7 bước) · train RF chưa duyệt chạy
**Kế hoạch:** [ALN-RPT-046 §4b](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md) · backlog ALN-303 / 317 / 318…322 / 316 · [nguồn QĐ 313](../../source/20261114_andy_aln_qd313_duyet_kien_truc_andy_lo_trinh_cons070.md) (Andy Tin #1605, Grok duyệt có điều kiện)
- Nguyên lý: tiêu chuẩn = dẫn đường + thước, không giới hạn học của model; chỉ nhãn L1 xác nhận vào train; gold độc lập kiểm; RF 1 lớp + bộ gọi lớp riêng.
- Lộ trình: 1a V4 Bước 0 · 1b ALN-317 đo đặc tính · 1c đối chứng p23 + 19 vết · 2 kho âm · 3 ngưỡng theo cáp · 4 EXP-121 · 5 sinh nhãn + L1 · 6 train (chưa duyệt chạy) · 7 vòng cải thiện.
Hình: [figs/SC-20261114-28_QD313/](figs/SC-20261114-28_QD313/).

![QĐ 313](figs/SC-20261114-28_QD313/bang_chung.png)
*Cách đọc: bằng chứng nền cho QĐ 313 — trái: tỉ lệ vết tìm được theo cách chọn box; phải: độ đúng luật tiêu chuẩn pixel trên box đã là vết.*

<a id="sc-20261114-27"></a>
### SC-20261114-27 — `[Kiến trúc · ALN-317]` Tư vấn **ALN-CONS-070**: Copilot + GPT đồng ý kiến trúc Andy (tiêu chuẩn pixel dẫn đường → nhãn chuẩn người xác nhận → train detector) · kế hoạch 8 bước · 3 chỗ hở
**Kế hoạch:** ALN-317 · V4 Bước 0 · EXP-121 · [báo cáo tổng hợp v1.0](../../consultations/ALN-CONS-070_20261114_CONSULTATION_REPORT_TONG_HOP_KIEN_TRUC_ANDY.md) (Andy Tin #1600–#1604)
- Chỗ hở: chưa có định nghĩa âm bằng số · ngưỡng không chuyển cáp / nguồn (0 / 8) · giả thuyết "nhãn tốt → detector tốt" chưa đối chứng.
- Làm ngay được: V4 Bước 0 ∥ ALN-317 đo đặc tính ∥ đối chứng train p23 + 19 vết audit. Phát hiện: Shadow 389 ảnh có 225 ảnh `_14` niêm phong → không dùng làm mẫu.
Hình: [figs/SC-20261114-27_CONS070/](figs/SC-20261114-27_CONS070/).

![CONS-070](figs/SC-20261114-27_CONS070/bang_chung.png)
*Cách đọc: trái — tỉ lệ vết tìm được: RF giữ hết 95 %, B 53 %, xếp hạng A không hơn, 4,6 % không có box; phải — độ đúng luật tiêu chuẩn pixel trên box đã là vết (xanh tốt · đỏ yếu / chưa có).*

<a id="sc-20261114-26"></a>
### SC-20261114-26 — `[Bước 8 · ALN-315 · EXP-120]` **QĐ 312** duyệt + chạy EXP-120: xếp 7 box hiện trước bằng điểm A / A₁ — **KHÔNG ĐẠT** (không bớt xoá)
**Kế hoạch:** ALN-315 Done · [nguồn QĐ 312](../../source/20261114_andy_aln_qd312_duyet_exp120.md) (Andy Tin #1590) · [EXP-120](../../../../experiments/ALN-EXP-120_20261114_XEP_HANG_A_TREN_B/README.md)
- Pilot bỏ-1-video: xoá / ảnh B-RF 4,48 · B-A 4,70 · B-A₁ 4,57; R@7 0,53 · 0,51 · 0,53 → không bộ nào bớt xoá ≥ 25 %.
- Q4 (chẩn đoán): B-A R@7 0,52 → 0,59, xoá không giảm. Đi tiếp: bớt xoá bằng giao diện V4 + đo giờ thật; giữ điểm RF.
Hình: [figs/SC-20261114-26_EXP120/](figs/SC-20261114-26_EXP120/).

![EXP-120](figs/SC-20261114-26_EXP120/ket_qua_120.png)
*Cách đọc: trái / giữa — phân bố hạng box đúng (RF xám · A cam · A₁ xanh); phải — xoá / ảnh ↔ R@7 mỗi bộ (tròn pilot, vuông Q4).*

<a id="sc-20261114-25"></a>
### SC-20261114-25 — `[Bước 8 · ALN-315 / 316]` EXP-120 / EXP-121 README DRAFT · Grok + GPT thẩm định EXP-120 · phân bố hạng box đúng · **CA-051** (câu chữ RPT-046 "đo trên box vẽ tay" mơ hồ)
**Kế hoạch:** ALN-315 (EXP-120 v0.3) · ALN-316 (EXP-121 v0.1) chờ Andy duyệt · [ALN-CONS-069 v1.4 §9–§10](../../consultations/ALN-CONS-069_20261114_CONSULTATION_REPORT_GPT_EXP119_BO_LUAT_XOA.md) · [EXP-119 §7](../../../../experiments/ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/README.md)
- Phân bố hạng box đúng (B, điểm RF): hạng 1–7 52–53 % · 8–15 18–22 % · > 50 5–6 % · không box 3–5 % → trần EXP-120 R@7 ≈ 0,70–0,75.
- CA-051: RPT-046 ý gốc "thước = box Andy chưa chuẩn" (CA-048), GPT hiểu "học trên box vẽ tay" → làm rõ RPT-046; EXP-106 học trên box RF (xh106.py:6 / 178).
- EXP-121: ô 1 Define class chạy thật trên LineVue — Qwen3-VL local + class card REF-017 (0 USD).
Hình: [figs/SC-20261114-25_EXP120_GROK_GPT/](figs/SC-20261114-25_EXP120_GROK_GPT/).

![phân bố hạng](figs/SC-20261114-25_EXP120_GROK_GPT/hang_vet_dung.png)
*Cách đọc: tỉ lệ vết theo nhóm hạng của box đúng tốt nhất (cấu hình B, xếp theo điểm RF); "8–15" = ngay sau ngưỡng cắt 7 — phần xếp hạng lại có thể kéo lên.*

<a id="sc-20261114-24"></a>
### SC-20261114-24 — `[Bước 8 · ALN-314]` **QĐ 311** nháp Stage 1 = cấu hình B: bỏ gate · tắt gộp dài · top-7 hiện trước, box còn lại lưu (không xoá)
**Kế hoạch:** ALN-314 Done · [nguồn](../../source/20261114_andy_aln_qd311_stage1_nhap_cau_hinh_b.md) (Andy Tin #1584 "OK") · [configs/stage1_nhap.yaml](../../../../configs/stage1_nhap.yaml) sha `a74619b886c84f38…`
- EXP-119: R pilot 0,42 → 0,53 · Q4 0,38 → 0,52 · 0 ảnh bỏ trắng; thao tác / ảnh 3,4 → 6,0 → chế độ ưu tiên recall.
- Code: `stage1_lo.ngoai_top_k_iou` + `nhap.json` `box_diem_thap` (tầng "xem thêm"); test B khớp EXP-119 + không mất box.
Hình: [figs/SC-20261114-24_QD311/](figs/SC-20261114-24_QD311/).

![QĐ 311](figs/SC-20261114-24_QD311/r_thao_tac.png)
*Cách đọc: mỗi chấm 1 cấu hình EXP-119 (ngang = thao tác / ảnh, dọc = R @IoU 0,3); B = cấu hình được chọn; cột phải = ảnh có lỗi bị bỏ trắng (B: 0).*

<a id="sc-20261114-23"></a>
### SC-20261114-23 — `[Bước 8 · EXP-119]` Tư vấn GPT + Copilot về EXP-119 → **ALN-CONS-069**: đồng ý B ưu tiên recall · nghẽn là xếp hạng (R@7 0,53 · @15 0,74 · @30 0,83 · mọi box 0,95)
**Kế hoạch:** ALN-314 · [ALN-CONS-069](../../consultations/ALN-CONS-069_20261114_CONSULTATION_REPORT_GPT_EXP119_BO_LUAT_XOA.md) (Andy Tin #1580 / #1581) · [EXP-119 §6](../../../../experiments/ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/README.md)
- Kiểm 9 điểm GPT: thao tác = kéo + xoá + vẽ thêm (không lỗi) · lineage đã có ở EXP-102 · xếp hạng R0–R3 đã thử (EXP-106 / 108 KHÔNG ĐẠT).
- Copilot (Tin #1582, CONS-069 §6): ranking layer = EXP-106 / 108 đã làm KHÔNG ĐẠT · gộp dài thiết kế lại = EXP-109 KHÔNG ĐẠT → tắt · chỉ còn đo lại xếp hạng A trên cấu hình B.
- Phương án: stage1_nhap → B (lưu mọi box, không xoá) · trang vẽ V4 3 tầng + nút xoá box chưa xác nhận · đo giờ người thật ở V4.
Hình: [figs/SC-20261114-23_CONS069/](figs/SC-20261114-23_CONS069/).

![CONS-069](figs/SC-20261114-23_CONS069/recall_k.png)
*Cách đọc: trái — đường recall@k khi bỏ gate + tắt gộp dài (ngang = box xoá + kéo / ảnh, dọc = R); vuông = H1 hiện hành; phải — vết phải vẽ thêm / ảnh giảm khi hiện nhiều box hơn.*

<a id="sc-20261114-22"></a>
### SC-20261114-22 — `[Bước 8 · EXP-119]` **QĐ 310** bỏ luật xoá nháp: bỏ gate + tắt gộp dài → R 0,42 → 0,53 (pilot) · 0,38 → 0,52 (Q4), công 3,4 → 6,0 thao tác / ảnh · EXP-119 DONE
**Kế hoạch:** W5 sau EXP-102 / 104 / 109 · [nguồn](../../source/20261114_andy_aln_qd310_bo_luat_xoa_chay_exp119.md) (Andy Tin #1571 / #1574) · [EXP-119](../../../../experiments/ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/README.md)
- Ảnh có lỗi bị bỏ trắng 7 / 14 → 0; vẽ thêm giảm, xoá tăng ~3 / ảnh.
- Mọi box: R 0,95 / 0,97 nhưng ~100 box / ảnh → cần xếp hạng box mới bớt xoá. stage1_nhap.yaml chờ Andy chọn.
Hình: [figs/SC-20261114-22_EXP119/](figs/SC-20261114-22_EXP119/).

![EXP-119](figs/SC-20261114-22_EXP119/r_thao_tac.png)
*Cách đọc: mỗi chấm 1 cấu hình — trục ngang thao tác người / ảnh, trục dọc R @IoU 0,3; H1 = hiện hành, B = bỏ gate + tắt gộp dài; cột phải = ảnh có lỗi bị bỏ trắng.*

<a id="sc-20261114-21"></a>
### SC-20261114-21 — `[Bước 8 · EXP-072]` **QĐ 309** vết ngắn < 1,5 sợi: vẽ sẵn scratch L1 + cờ "nghi không vẽ" · công người 16 → 3
**Kế hoạch:** cây gom QĐ 302 bước b3 · [nguồn](../../source/20261114_andy_aln_qd309_vet_ngan_ve_san_co.md) (Andy Tin #1564 / #1565) · [EXP-072 BANG §8](../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/BANG_40_O_ANDY_SO_DO.md)
- 16 vết ngắn: vẽ hết 13 / 16 = 0,81; cờ rộng ngoài 0,15–0,58 sợi bắt 3 / 3 "không vẽ" (trong mẫu, ngưỡng tạm).
- annotation_spec v0.7 (b3 → vẽ sẵn L1 + cờ). Kiểm lại ở V4 pilot.
Hình: [figs/SC-20261114-21_QD309/](figs/SC-20261114-21_QD309/).

![QĐ 309](figs/SC-20261114-21_QD309/qd309_vet_ngan.png)
*Cách đọc: trái — 16 vết ngắn theo rộng × dài (sợi), xanh = Andy vẽ, xám = không vẽ; ngoài dải xanh nhạt (0,15–0,58) = máy gắn cờ; phải — lần người quyết / sửa: 16 → 3.*

<a id="sc-20261114-20"></a>
### SC-20261114-20 — `[Bước 8 · ALN-313 · EXP-115]` **QĐ 308** điền sẵn "vùng li ti" mức L1 cho box có cờ B ≥ 0,19 sợi · công người 14 → 6 lần sửa / 34 ô
**Kế hoạch:** ALN-313 Done · [nguồn](../../source/20261114_andy_aln_qd308_dien_san_vung_li_ti_l1.md) (Andy Tin #1560 / #1561) · [EXP-115 §9](../../../../experiments/ALN-EXP-115_20261114_VUNG_LI_TI_THANG_NGUOI/README.md)
- 34 ô: TP 8 · FP 5 · FN 1 · TN 20 → R 0,89 · P 0,62 · F1 0,73; bỏ-1-video 0,56 / 0,56 (~8 lần sửa).
- FP không phải box xoá: là scratch thật, người đổi kiểu sang "1 vết". Annotation_spec v0.6 (b1 → điền sẵn L1).
Hình: [figs/SC-20261114-20_QD308/](figs/SC-20261114-20_QD308/).

![QĐ 308](figs/SC-20261114-20_QD308/qd308_cong_nguoi.png)
*Cách đọc: trái — bảng nhầm lẫn cờ vùng li ti trên 34 ô Andy chấm; phải — số lần người phải quyết / sửa: cờ chỉ xếp hàng 14, điền sẵn L1 6 (ước trên video mới ~8).*

<a id="sc-20261114-19"></a>
### SC-20261114-19 — `[Bước 8 · ALN-313 · EXP-072]` **QĐ 307** nhóm C "nhỏ chưa gọi lỗi": vẽ scratch 7 · không vẽ 4 · OTHER 0
**Kế hoạch:** ALN-313 (a) xong, (b) còn chờ · [nguồn](../../source/20261114_andy_aln_qd307_nhom_c_nho_chua_goi_loi.md) (Andy Tin #1557) · [EXP-072 BANG §7](../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/BANG_40_O_ANDY_SO_DO.md)
- annotation_spec v0.5: bước b3 (dài < 1,5 sợi) người chọn vẽ scratch / không vẽ.
- Giả thuyết số (n = 11): rộng 0,17–0,58 sợi → vẽ 7 / 7; ngoài khoảng → không vẽ 4 / 4 — chưa kiểm tập mới.
Hình: [figs/SC-20261114-19_QD307/](figs/SC-20261114-19_QD307/).

![QĐ 307](figs/SC-20261114-19_QD307/nhom_c_andy.png)
*Cách đọc: mỗi điểm 1 ô nhóm C theo rộng × dài (sợi); xanh = Andy vẽ scratch, xám = không vẽ; dải xanh nhạt = rộng 0,15–0,58; đường cam = dài 1,5 sợi (ngưỡng b3).*

<a id="sc-20261114-18"></a>
### SC-20261114-18 — `[Bước 8 · ALN-312 · EXP-118]` **QĐ 306** dừng vòng chấm cổng lớp · cổng 0,68 dạng 2 bước có cờ (abrasion + tin thấp → người) · tiếp ALN-303
**Kế hoạch:** ALN-312 Done → ALN-303 · [nguồn](../../source/20261114_andy_aln_qd306_dung_vong_cham_cong_lop.md) (Andy Tin #1552 "đồng ý")

<a id="sc-20261114-17"></a>
### SC-20261114-17 — `[Bước 8 · ALN-312 · EXP-118]` Cổng lớp vòng 3: 345 box, macro-F1 0,677 — KHÔNG ĐẠT 0,70, bão hoà
**Kế hoạch:** ALN-312 Done · [EXP-118 §12](../../../../experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md)
- Andy chấm 50 (Tin #1551): deposit 21 · scratch 11 · abrasion 7 · crushed 2 · khác 9 (nền đất 8).
- Học lại 306 → 345 box: logistic 0,681 → 0,677; recall scratch 0,83 · deposit 0,69 · abrasion 0,52. Ứng viên abrasion trúng 5 / 20.
- Nghẽn = abrasion; thêm vòng chấm cùng cách không còn tăng.

<a id="sc-20261114-16"></a>
### SC-20261114-16 — **Tổng kết phiên 47:** 55 dòng tin (#1470–#1548) · QĐ 297–305 (9) · 0 FID · EXP-114 / 115 / 116 / 117 / 118 DONE · đối chiếu Copilot (V2) · CA-050 (đóng) · T30–T32 · 0 USD · commit (chưa push) · 1364 test xanh
**Kế hoạch:** ALN-301 (V2) xong · ALN-304…311 Done · ALN-312 / 313 mở · [ALN-SES-20261114-47](../../sessions/2026-11/ALN-SES-20261114-47.md)
- V2 REF-018 V3 v1.2: Phần D (0 đặc tính được loại box) · từ điển 28 F · DENSE_REGION · cảnh báo 61 → 8.
- Máy làm được: tự gán xước dài thon (14 / 15) · cổng scratch tin cao (48 % box, P 0,94); chưa: tự gán vùng li ti (P 0,50) · khoét ngắn ↔ vết nhỏ.
- Cổng lớp 0,55 → 0,68 sau 2 vòng Andy chấm; phiên sau vòng 3.
Hình: [figs/SC-20261114-16_PHIEN47/](figs/SC-20261114-16_PHIEN47/).

![Tổng kết phiên 47](figs/SC-20261114-16_PHIEN47/tong_ket_phien47.png)
*Cách đọc: trái — macro-F1 và recall deposit / abrasion của cổng lớp sau mỗi vòng Andy chấm (đường cam = mức có cờ 0,70); phải — độ chính xác từng việc máy làm: xanh = tự làm được, cam = chỉ gắn cờ, đỏ = chưa.*

<a id="sc-20261114-15"></a>
### SC-20261114-15 — **EXP-118 vòng 2: cổng lớp macro-F1 0,68** (0,55 → 0,63 → 0,68 sau 2 vòng Andy chấm ~40 mẫu / vòng) — abrasion recall 0,22 → 0,52 · deposit 0,50 → 0,69; sát mức có cờ 0,70
**Kế hoạch:** ALN-311 · [README EXP-118 §11](../../../../experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md)
- Ứng viên máy chọn: deposit đúng 79 % · abrasion 55 %. Sổ mẫu crushed 5.
- Andy ghi ca trùng lớp: abrasion / scratch trên nền deposit · chấm trắng trên deposit.
Hình: [figs/SC-20261114-10_EXP118/](figs/SC-20261114-10_EXP118/) (EXP-118 trước học lại).

![SC-20261114-15](figs/SC-20261114-10_EXP118/f1_theo_bo.png)
*Cách đọc: hình dùng chung với mục liên quan (đường dẫn trên); chi tiết số ở báo cáo nguồn.*

<a id="sc-20261114-14"></a>
### SC-20261114-14 — **EXP-118 hướng 2: Andy chấm 50 box nháp RF → học lại cổng lớp macro-F1 0,55 → 0,63** (abrasion recall 0,22 → 0,44) — thêm mẫu có tác dụng, chưa tới 0,70; Andy: overheat mảng lớn xoắn theo dây chiếm đa số deposit LineVue
**Kế hoạch:** ALN-310 · [README EXP-118 §10](../../../../experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md)
- Ứng viên máy: nghi deposit đúng 13 / 20 · nghi abrasion đúng 9 / 20 (+ 3 crushed).
- Đề xuất: thêm 1–2 vòng chấm; cân nhắc crushed làm lớp thứ 4.
Hình: [figs/SC-20261114-10_EXP118/](figs/SC-20261114-10_EXP118/) (EXP-118 trước học lại).

![SC-20261114-14](figs/SC-20261114-10_EXP118/f1_theo_bo.png)
*Cách đọc: hình dùng chung với mục liên quan (đường dẫn trên); chi tiết số ở báo cáo nguồn.*

<a id="sc-20261114-13"></a>
### SC-20261114-13 — **EXP-115 vùng li ti ở thang người: KHÔNG ĐẠT** — T 35 px / sợi P(V) 0,50 · R(V) 0,56 (bỏ-1-video, V 9 · R 25); xước dọc ra 1 vết 3 / 4; dừng hướng luật pixel, vùng li ti giữ người xem
**Kế hoạch:** ALN-305 · [README EXP-115 §7–§8](../../../../experiments/ALN-EXP-115_20261114_VUNG_LI_TI_THANG_NGUOI/README.md) · QĐ 305
- Bề rộng đám B AUC 0,78–0,83 ở T 50–70 nhưng luật không ổn định qua video.
Hình: [figs/SC-20261114-13_EXP115/](figs/SC-20261114-13_EXP115/).

![EXP-115](figs/SC-20261114-13_EXP115/do_nhay_T.png)
*Cách đọc: trái — AUC 3 số đo theo thang T (vạch đứng = 35 px / sợi, QĐ 300); phải — P / R / cân bằng của luật vùng li ti khi giữ riêng từng video.*

<a id="sc-20261114-12"></a>
### SC-20261114-12 — **QĐ 305 + EXP-117 độ sâu hõm: KHÔNG ĐẠT** — không chỉ số nào ≥ 0,80; vết "nhỏ chưa gọi lỗi" lại tối / sâu hơn khoét (ngược); tín hiệu đúng hướng duy nhất: bất đối xứng theo đèn (đảo 0,77) · EXP-115 v0.2 duyệt
**Kế hoạch:** ALN-308 · ALN-305 · [README EXP-117 §6–§7](../../../../experiments/ALN-EXP-117_20261114_DO_SAU_HOM/README.md) · [nguồn QĐ 305](../../source/20261114_andy_aln_qd305_duyet_exp117_exp115.md)
- Bước 3 cây gom (vết ngắn) giữ người xem. "Chưa gọi lỗi" có thể là lớp khác (bụi / chấm đen) chứ không phải xước nhỏ — hỏi Andy.
Hình: [figs/SC-20261114-12_EXP117/](figs/SC-20261114-12_EXP117/).

![EXP-117](figs/SC-20261114-12_EXP117/chi_so_hom.png)
*Cách đọc: mỗi cột = 1 chỉ số; xanh = vết nhỏ chưa gọi lỗi, đỏ = khoét / ngấn (số = ô EXP-072); tiêu đề = AUC [KTC].*

<a id="sc-20261114-11"></a>
### SC-20261114-11 — **QĐ 304: cổng 2 bước** — scratch tin cao (≥ 0,966) → cây gom, còn lại → người chọn lớp: trên 223 box máy cho qua 106 (P 0,94), tự gán trọn 27 box (12 %) đúng 27 / 27
**Kế hoạch:** ALN-309 · [README EXP-118 §9](../../../../experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md) · [nguồn QĐ 304](../../source/20261114_andy_aln_qd304_cong_2_buoc.md)
- Người khỏi chọn lớp cho 48 % box; deposit / abrasion gần như toàn bộ vẫn tới người.
- Bước "vùng li ti" của cây gom tạm người xem (kiểm mù 0 / 4).
Hình: [figs/SC-20261114-10_EXP118/](figs/SC-20261114-10_EXP118/) (macro-F1 + nhầm EXP-118).

![SC-20261114-11](figs/SC-20261114-10_EXP118/f1_theo_bo.png)
*Cách đọc: hình dùng chung với mục liên quan (đường dẫn trên); chi tiết số ở báo cáo nguồn.*

<a id="sc-20261114-10"></a>
### SC-20261114-10 — **QĐ 303 + EXP-118 cổng lớp scratch / deposit / abrasion: KHÔNG ĐẠT** — DINOv2 + đặc tính macro-F1 0,57 (abrasion recall 0,22, bị gọi scratch 17 / 27); dùng được: tự cho qua 55 % box (scratch) ở P 0,90
**Kế hoạch:** ALN-309 · [README EXP-118 §7–§8](../../../../experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md) · [nguồn QĐ 303](../../source/20261114_andy_aln_qd303_duyet_exp118.md)
- 223 box · 17 video · bỏ-1-video; hơn hình học box chỉ +0,05.
- Hướng: cổng 2 bước (scratch tin cao → cây gom, còn lại người chọn lớp) · thêm mẫu deposit / abrasion · đặc tính abrasion đo trên vết.
Hình: [figs/SC-20261114-10_EXP118/](figs/SC-20261114-10_EXP118/).

![EXP-118](figs/SC-20261114-10_EXP118/f1_theo_bo.png)
*Cách đọc: trái — macro-F1 từng bộ (xanh = DINOv2, xám = đối chứng), vạch KTC theo video, đường 0,80 / 0,70 = mức đạt / có cờ. Phải — ma trận nhầm bộ tốt nhất (hàng Andy, cột máy).*

<a id="sc-20261114-09"></a>
### SC-20261114-09 — **QĐ 302: cây gom 4 bước máy ↔ mắt người** — máy đã tách được 1 việc (tự gán xước dài thon 12 / 12, P cận dưới 0,74); vùng li ti + nhô cần thêm mẫu; khoét ngắn ↔ vết nhỏ chưa gọi lỗi cần chỉ tiêu độ sâu
**Kế hoạch:** V11 · [BANG_40_O_ANDY_SO_DO.md §4–§5](../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/BANG_40_O_ANDY_SO_DO.md) · [annotation_spec v0.4](../../../../configs/ref018_v3/annotation_spec.yaml) · [nguồn QĐ 302](../../source/20261114_andy_aln_qd302_cay_gom_4_buoc.md)
- Andy phân 40 ô thành nhóm (Tin #1522–#1526) để so máy ↔ mắt; gom thô A / B / C / D theo quyết định người.
- Ngưỡng ứng viên (thang sợi): rộng 0,8 / 0,52 · dài 1,5 · tương phản 0,67 — hiệu chỉnh trên 33 ô, phải kiểm tập mới.
Hình: [figs/SC-20261114-06_EXP114/](figs/SC-20261114-06_EXP114/) (tấm 40 ô EXP-114; bảng số ở BANG_40_O).

![SC-20261114-09](figs/SC-20261114-06_EXP114/khung_xuong_40_o.png)
*Cách đọc: hình dùng chung với mục liên quan (đường dẫn trên); chi tiết số ở báo cáo nguồn.*

<a id="sc-20261114-08"></a>
### SC-20261114-08 — **QĐ 301 + EXP-116 nhô lên hay lõm xuống: KHÔNG ĐẠT theo tiêu chí lớp, nhưng đúng thứ tự trên mẫu Andy** — S yếu (Hydro 0,58 · LineVue 0,47) · B2 "bóng hai biên" tách ngược chiều lớp (đo hình dạng vạch ↔ mảng) · 3 ô nhô Andy (9 · 20 · 36) đều trong box "scratch" · ô 29 → OTHER
**Kế hoạch:** ALN-306 · [README EXP-116 §7–§8](../../../../experiments/ALN-EXP-116_20261114_NHO_LEN_HAY_LOM_XUONG/README.md) · [nguồn QĐ 301](../../source/20261114_andy_aln_qd301_duyet_exp116_o29_other.md)
- Thước lớp (deposit = nhô) không đo được nhô / lõm; mẫu Andy: nhô S 0,29–0,81 · B2 −0,69…−1,86 ↔ lõm ô 35 S 0,06 · B2 −0,19 (n = 4).
- Việc kế: Andy chấm nhô / lõm trực tiếp 30–40 vạch LineVue (mù) → đo lại S + B2.
Hình: [figs/SC-20261114-08_EXP116/](figs/SC-20261114-08_EXP116/).

![EXP-116 S và B2](figs/SC-20261114-08_EXP116/S_B2_theo_lop.png)
*Cách đọc: mỗi chấm = 1 box; đỏ = lớp kỳ vọng nhô (deposit), xanh = lõm (scratch / crushed); sao = 6 ô Andy (số = ô). Trái S > 0 là nhô; phải B2 < 0 (2 biên có bóng) là nhô.*

<a id="sc-20261114-07"></a>
### SC-20261114-07 — **QĐ 300: ngưỡng nhận biết người ↔ máy cho vùng li ti** = thang bảng 40 hình EXP-072 (≈ 35 px hiển thị / sợi) · xước dọc LineVue đặc trưng = 1 vết · máy giữ chi tiết hiển vi làm cờ
**Kế hoạch:** V11 · [README EXP-114 §8–§9](../../../../experiments/ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/README.md) · [annotation_spec v0.3](../../../../configs/ref018_v3/annotation_spec.yaml) · [nguồn QĐ 300](../../source/20261114_andy_aln_qd300_nguong_mat_nguoi_vung_li_ti.md)
- Andy xem 8 ô máy gọi sai: 6 · 12 · 17 · 33 có li ti thật nhưng gom 1 vết; 20 chấm nhô / rỗ; "máy đang dùng thuật toán tốt, cần ngưỡng nhận biết người ↔ máy".
- Việc kế: hiệu chỉnh thang gom S* trên 40 ô → kiểm mù V4 pilot (README riêng).
Hình: [figs/SC-20261114-06_EXP114/](figs/SC-20261114-06_EXP114/) (tấm khung xương EXP-114).

![SC-20261114-07](figs/SC-20261114-06_EXP114/khung_xuong_40_o.png)
*Cách đọc: hình dùng chung với mục liên quan (đường dẫn trên); chi tiết số ở báo cáo nguồn.*

<a id="sc-20261114-06"></a>
### SC-20261114-06 — **QĐ 299 + EXP-114 DONE KHÔNG ĐẠT**: đo vạch mảnh / tản hướng / giao cắt cho vùng li ti — AUC giao cắt 0,87 nhưng máy bắt **mép sợi**, không bắt mạng vạch xước mảnh mắt Andy thấy (0 đoạn lệch sợi > 10°) → không đưa số vào REF-018
**Kế hoạch:** V11 phần A · ALN-304 · [README EXP-114 §7–§8](../../../../experiments/ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/README.md) · [nguồn QĐ 299](../../source/20261114_andy_aln_qd299_duyet_exp114.md)
- Ô 27 giữ lớp scratch (bản chất deposit, chưa chuyển — Andy Tin #1504). Sau lọc trùng: V 4 · R 29 · 11 video.
- Nguyên nhân nghi: σ thô hơn vạch li ti (1–2 px) · ngưỡng nền bị mép sợi đẩy cao · 4 mẫu V. Không chỉnh tham số trên cùng 40 ô.
- Hướng: thêm mẫu V (V4 pilot 10 ROI vùng dày, vẽ mù) → đo lại σ nhỏ + bỏ mép sợi và / hoặc nhánh nhìn ảnh.
Hình: [figs/SC-20261114-06_EXP114/](figs/SC-20261114-06_EXP114/).

![EXP-114 khung xương](figs/SC-20261114-06_EXP114/khung_xuong_40_o.png)
*Cách đọc: mỗi ô = trái ảnh trong box, phải vạch máy bắt (đỏ sáng · xanh tối); tiêu đề đỏ = Andy chấm vùng li ti. Ở ô 1 / 22 / 24 vạch máy nằm dọc mép sợi, không trùng mạng xước chéo.*

<a id="sc-20261114-05"></a>
### SC-20261114-05 — **CA-050: Claude gợi ý đáp án ngay trong phiếu EXP-072 trước khi Andy chấm** — Andy xác nhận nhãn ô 1 / 22 / 24 là theo mắt Andy → nhãn giữ; CA đóng, bài học: ví dụ định nghĩa lấy ngoài tập đang chấm
**Kế hoạch:** P3 EXP-072 · [README EXP-072 §4b](../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/README.md) · PROJECT_STATUS mục SAI SÓT CA-050
- Andy hỏi (Tin #1499) "vì sao claude biết"; căn cứ Claude chỉ là nhìn ảnh, không số đo — lặp CA-045.
- Tấm chấm V11: Claude không gợi ý trước.
Hình: [figs/SC-20261114-04_EXP072/](figs/SC-20261114-04_EXP072/) (cùng tấm EXP-072).

![SC-20261114-05](figs/SC-20261114-04_EXP072/andy_phan_bo.png)
*Cách đọc: hình dùng chung với mục liên quan (đường dẫn trên); chi tiết số ở báo cáo nguồn.*

<a id="sc-20261114-04"></a>
### SC-20261114-04 — **EXP-072 chạy lại với nhãn Andy: KHÔNG có ngưỡng vùng li ti** — thước vết tối đo 0 vết ở 3 / 5 ô vùng (vùng li ti = vạch SÁNG mảnh) · V chỉ 5 / 40 (~4 độc lập) · ô 27 = deposit overheating
**Kế hoạch:** P3–P4 [DOUBLE_CHECK §6](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/DOUBLE_CHECK_COPILOT_20261114.md) · [README EXP-072 §4b / §5](../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/README.md) · việc kế V11 EXP-B (README chờ duyệt)
- Andy chấm V = ô 1 · 22 · 24 · 27 · 29; 3 = 23 = 31 cùng vết (Tin #1498). Máy thấy thêm ô 1 = 22 cùng ảnh.
- AUC V ↔ R (KTC theo video): số vết 0,36 · mật độ 0,26 · phủ 0,22 · phủ ngang 0,12 — ngược chiều giả vì máy không thấy vết.
- Hướng: đo vết sáng mảnh + gom cụm; tấm chấm có chủ đích ~20 V + 20 R.
Hình: [figs/SC-20261114-04_EXP072/](figs/SC-20261114-04_EXP072/).

![EXP-072 nhãn Andy](figs/SC-20261114-04_EXP072/andy_phan_bo.png)
*Cách đọc: mỗi chấm là một box; xanh = vết rời (R), đỏ = vùng li ti (V, số = ô). Đỏ nằm ở 0 = máy không đếm được vết tối nào trong vùng li ti.*

<a id="sc-20261114-03"></a>
### SC-20261114-03 — **V2 REF-018 V3 rà xong (v1.2)**: từ điển đặc tính 28 F · 8 khái niệm cùng tên nhiều công thức · phiên bản công thức 62 / 70 · DENSE_REGION + quy tắc vùng li ti vào chuẩn vẽ · bỏ luật khe 0,5 sợi · cảnh báo 61 → 8
**Kế hoạch:** ALN-301 (V2) · P1 / P2 [DOUBLE_CHECK §6–7](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/DOUBLE_CHECK_COPILOT_20261114.md) · [README V2 v1.2](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/README.md) · [feature_dictionary.yaml](../../../../configs/ref018_v3/feature_dictionary.yaml)
- Andy Tin #1494 "kiểm tra lại v2 còn sót gì … làm cho xong v2 trước khi đi qua v3". Không đo lại, không đổi số.
- Còn lại thuộc V3 (danh sách cáp) · V5 / V7 (đo lại cùng họ công thức) · EXP-072 (Andy chấm 40 ô) · V11.
- Phát hiện: định nghĩa scratch "chạy DỌC hướng sợi" mâu thuẫn số đo Hydro (100 % vết lệch > 10°) → chờ Andy quyết.
Hình: [figs/SC-20261114-01_DECISION_SPEC/](figs/SC-20261114-01_DECISION_SPEC/) (Phần D; không có hình mới — việc sắp xếp sổ).

![SC-20261114-03](figs/SC-20261114-01_DECISION_SPEC/decision_spec.png)
*Cách đọc: hình dùng chung với mục liên quan (đường dẫn trên); chi tiết số ở báo cáo nguồn.*

<a id="sc-20261114-02"></a>
### SC-20261114-02 — **QĐ 298: coh + L_tb scratch → "chưa dùng chung — chờ đo theo cáp"** — luật khảo sát loại theo AUC gộp là sai: coh tách theo cáp (C1 0,72 · C3 0,83 · C2 0,88 ngược chiều), gộp 0,60 do triệt tiêu
**Kế hoạch:** ALN-301 (V2) · Phần D [decision_spec.yaml](../../../../configs/ref018_v3/decision_spec.yaml) · [nguồn QĐ 298](../../source/20261114_andy_aln_qd298_coh_ltb_cho_theo_cap.md)
- Andy hỏi "đo chưa được trên mẫu này, mẫu khác có không" → Claude đọc số theo cáp, phát hiện xếp "không dùng" sai.
- Giữ hết đặc tính, không xoá; không thuật toán pipeline nào đọc sổ V2 / V3 → không làm rối. Lên quyền khi có hồ sơ cáp (P8).
Hình: [figs/SC-20261114-01_DECISION_SPEC/](figs/SC-20261114-01_DECISION_SPEC/) (hình Phần D; 2 dòng "không dùng" nay là "chờ theo cáp").

![SC-20261114-02](figs/SC-20261114-01_DECISION_SPEC/decision_spec.png)
*Cách đọc: hình dùng chung với mục liên quan (đường dẫn trên); chi tiết số ở báo cáo nguồn.*

<a id="sc-20261114-01"></a>
### SC-20261114-01 — **QĐ 297: REF-018 V3 Phần D Decision Specification** — "đặc tính nào được dùng vào việc gì": 70 đặc tính · 17 được gắn cờ (trong phạm vi) · **0 được loại box** · sau double check V2 với Copilot + 7 câu Andy phản biện (RPT-038 T30)
**Kế hoạch:** ALN-301 (V2) · P7 trong [DOUBLE_CHECK_COPILOT_20261114.md](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/DOUBLE_CHECK_COPILOT_20261114.md) §6 · [decision_spec.yaml](../../../../configs/ref018_v3/decision_spec.yaml) · [nguồn QĐ 297](../../source/20261114_andy_aln_qd297_decision_spec_dac_tinh_dung_viec_gi.md)
- Mục đích: máy không tự xoá vết thật bằng số chưa kiểm (bài học EXP-102 / 104 / 106 / 108 / 109); quyền loại box đi sau bằng chứng.
- Phạm vi = nguồn có n + vùng đo + AUC → goc_truc chỉ Hydro (LineVue n 200 chưa AUC). 58 / 70 cột "việc" do Claude suy — Andy kiểm.
- Andy đúng (T30): V2 mới là sổ sắp xếp; vùng li ti chưa có số đo + ngưỡng → P3 Andy chấm 40 ô EXP-072.
Hình: [figs/SC-20261114-01_DECISION_SPEC/](figs/SC-20261114-01_DECISION_SPEC/).

![Decision Spec](figs/SC-20261114-01_DECISION_SPEC/decision_spec.png)
*Cách đọc: mỗi thanh = một loại việc; xanh = số đặc tính hiện được gắn cờ (chỉ trong nguồn có bằng chứng); xám = chưa được làm gì. Không thanh nào có quyền loại box.*

<a id="sc-20261113-23"></a>
### SC-20261113-50 — **Tổng kết phiên 46:** 77 dòng tin (#1392–#1467) · QĐ 278–296 (19) · 0 FID · 0 EXP chạy (EXP-113 README duyệt) · tư vấn CONS-068 (GPT ×2 + Copilot) · CA-049 · 0 USD · chưa commit · test 1355 xanh
**Kế hoạch:** ALN-300 / 301 / 302 Done · ALN-303 In Progress · [ALN-SES-20261113-46](../../sessions/2026-11/ALN-SES-20261113-46.md) · [kế hoạch chuẩn v1.5](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md)
- Đúng trình tự V1 → V2 → V3 → V4: cây lớp v1.1 · REF-018 V3 chính thức · chia tập theo video (V19 → inspection_14) · README quy chuẩn vẽ box duyệt.
- Phiên sau: Andy rà lại V2 + V3, rồi V4 Bước 0.
Hình: [figs/SC-20261113-50_PHIEN46/](figs/SC-20261113-50_PHIEN46/).

![Tiến độ V1–V4](figs/SC-20261113-50_PHIEN46/tien_do_v1_v4.png)
*Cách đọc: mỗi thanh là một việc của kế hoạch chuẩn làm trong phiên; độ dài = số QĐ phát sinh; chữ = trạng thái cuối phiên.*

### SC-20261113-49 — **QĐ 296: duyệt README ALN-EXP-113 v1.0** (V4 EXP-A quy chuẩn vẽ box) — người 2 = Claude, hình học Andy ↔ Andy 48 giờ, trang HTML cục bộ; việc kế Bước 0
**Kế hoạch:** ALN-303 · [README](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · [nguồn QĐ 296](../../source/20261113_andy_aln_qd296_duyet_exp113.md)
Hình: [figs/SC-20261113-49_TOM_TAT/](figs/SC-20261113-49_TOM_TAT/).

![Tóm tắt SC-20261113-49](figs/SC-20261113-49_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-48 — **README EXP-113 (V4 quy chuẩn vẽ box) v0.9**: rà đủ kế hoạch V4 + GPT 2 lần + Copilot — bảng đối chiếu từng ý; chờ Andy duyệt
**Kế hoạch:** ALN-303 · [README](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) · [Word v0.9](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/ALN-EXP-113_v0.9.docx) · [CONS-068](../../consultations/ALN-CONS-068_20261113_CONSULTATION_REPORT_GPT_THAM_DINH_EXP113.md)
- Người 2 = Claude (HUMAN_AI_PILOT, hình học báo riêng) · chỉ box thẳng · quota 30 ROI (vùng dày 10) · ghép 3 tầng · PASS theo lớp · 4 tệp + D1–D7.
Hình: [figs/SC-20261113-48_TOM_TAT/](figs/SC-20261113-48_TOM_TAT/).

![Tóm tắt SC-20261113-48](figs/SC-20261113-48_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-47 — **Tư vấn ALN-CONS-068: GPT thẩm định EXP-113 (CONDITIONAL APPROVAL) + Claude phản biện** — nhận 12 / 16 ý
**Kế hoạch:** ALN-303 (V4) · [CONS-068](../../consultations/ALN-CONS-068_20261113_CONSULTATION_REPORT_GPT_THAM_DINH_EXP113.md)
- Ý chính GPT: tách nhận diện · instance · lớp / mức · hình học; bỏ ghép IoU 0,1 duy nhất; vùng dày chấm riêng; người 2 độc lập.
- Claude sửa: toạ độ giữ COCO (v0.3) · bootstrap theo video bị giới hạn 15 video · thẻ mẫu loại trùng theo ảnh.
Hình: [figs/SC-20261113-47_TOM_TAT/](figs/SC-20261113-47_TOM_TAT/).

![Tóm tắt SC-20261113-47](figs/SC-20261113-47_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-46 — **Kế hoạch chuẩn ALN-RPT-046 v1.5**: ghi "▶ Đã thực hiện" vào đúng trình tự (§2.2 B chia dữ liệu theo inspection · V1 · V2 · V3 · V5 · V9 · V19 → inspection_14 · §11.4 QĐ 278–295)
**Kế hoạch:** ALN-300…302 Done · [v1.5 md](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md) · [v1.5 docx](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.docx)
Hình: [figs/SC-20261113-46_TOM_TAT/](figs/SC-20261113-46_TOM_TAT/).

![Tóm tắt SC-20261113-46](figs/SC-20261113-46_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-45 — **QĐ 295: nghiệm thu cuối (V19) chuyển sang `new_inspection_14`; E3 gold thành tập so sánh có ghi sổ** · ALN-302 Done
**Kế hoạch:** ALN-302 Done → ALN-303 · [nguồn QĐ 295](../../source/20261113_andy_aln_qd295_v19_inspection14_e3_so_sanh.md) · [CHIA_TAP_V2_DE_XUAT.xlsx](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/CHIA_TAP_V2_DE_XUAT.xlsx)
- E3 đã chấm 4 lần + chung video với pilot; `_14` 226 ảnh chưa vào tập nào (chỉ Andy xếp Shadow).
Hình: [figs/SC-20261113-45_TOM_TAT/](figs/SC-20261113-45_TOM_TAT/).

![Tóm tắt SC-20261113-45](figs/SC-20261113-45_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-44 — **QĐ 294: 39 ảnh old_defect (ALN-189) = 1 bent (C38) + 35 deposit** (36 ảnh khác nhau / 39 tệp) — nhãn cấp ảnh, chỉ học; sửa "đa phần welded" QĐ 152
**Kế hoạch:** ALN-189 · [nguồn QĐ 294](../../source/20261113_andy_aln_qd294_c39_bent_deposit.md)
Hình: [figs/SC-20261113-44_TOM_TAT/](figs/SC-20261113-44_TOM_TAT/).

![Tóm tắt SC-20261113-44](figs/SC-20261113-44_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-43 — **QĐ 293: Andy1011 / cat_chuan là dữ liệu dẫn xuất sẽ xoá** → hồ sơ chỉ trỏ ảnh gốc; khoá danh sách 433 ảnh gốc
**Kế hoạch:** ALN-302 · [nguồn QĐ 293](../../source/20261113_andy_aln_qd293_du_lieu_dan_xuat_se_xoa.md)
- 10 script cũ còn đọc 2 thư mục — xem lại trước khi xoá.
Hình: [figs/SC-20261113-43_TOM_TAT/](figs/SC-20261113-43_TOM_TAT/).

![Tóm tắt SC-20261113-43](figs/SC-20261113-43_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-42 — **ALN-302 kiểm kê LineVue theo video: chỉ `inspection_14` độc lập · CA-049 rò ảnh video nghiệm thu `_09`**
**Kế hoạch:** ALN-302 · [V3_KIEM_KE README](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/README.md)
- 2.241 ảnh / 18 video: pilot · E2 · E3 · Q4 · L01 · RPT-030 · EXP-065 đều rải trên cùng 15 video train → E3 / Q4 không độc lập theo video.
- CA-049: frame 72 `_09` nằm trong RPT-030 + EXP-065 (24 box scratch). Đề xuất split v2: test `_14` · nghiệm thu `_09` trừ cụm f72 · phát triển = 15 video, đánh giá LOVO.
Hình: [figs/SC-20261113-42_TOM_TAT/](figs/SC-20261113-42_TOM_TAT/).

![Tóm tắt SC-20261113-42](figs/SC-20261113-42_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-41 — **QĐ 292: REF-018 V3 thay V2 làm bản chính thức** · V2 đóng băng · ALN-301 Done
**Kế hoạch:** ALN-301 Done → ALN-302 · [nguồn QĐ 292](../../source/20261113_andy_aln_qd292_ref018_v3_chinh_thuc.md) · [README V2](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/README.md)
- V3: 70 dòng (MEASURED 19 · CANDIDATE 51) · 6 ngưỡng mức tạm (QĐ 290) · định nghĩa âm + 13 ảnh âm (QĐ 289).
Hình: [figs/SC-20261113-41_TOM_TAT/](figs/SC-20261113-41_TOM_TAT/).

![Tóm tắt SC-20261113-41](figs/SC-20261113-41_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-40 — **QĐ 291: L3 scratch chờ V4 · không có data thì gộp chung vào nhóm cha**
**Kế hoạch:** ALN-300 → ALN-303 (V4) · [nguồn QĐ 291](../../source/20261113_andy_aln_qd291_l3_cho_v4_khong_data_thi_gop.md)
- DENSE: số mô tả có (16 vùng / 63 vết không E3) nhưng ngưỡng 0,5 sợi chưa kiểm với vùng người vẽ.
Hình: [figs/SC-20261113-40_TOM_TAT/](figs/SC-20261113-40_TOM_TAT/).

![Tóm tắt SC-20261113-40](figs/SC-20261113-40_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-39 — **QĐ 290: nhận 6 ngưỡng mức (light / important) làm ngưỡng TẠM** — máy gợi ý mức, người chốt; chỉ Hydro
**Kế hoạch:** ALN-301 · [nguồn QĐ 290](../../source/20261113_andy_aln_qd290_nhan_6_nguong_muc_tam.md)
Hình: [figs/SC-20261113-39_TOM_TAT/](figs/SC-20261113-39_TOM_TAT/).

![Tóm tắt SC-20261113-39](figs/SC-20261113-39_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-38 — **QĐ 289: cây lớp v1.1 (ý Copilot)** — BROKEN về STRAND_SEPARATION · ABRASION lên L2 · định nghĩa âm + 13 ảnh âm
**Kế hoạch:** ALN-300 / 301 · [nguồn QĐ 289](../../source/20261113_andy_aln_qd289_cay_v11_y_copilot.md) · [CANONICAL_TAXONOMY_v1.1.xlsx](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/CANONICAL_TAXONOMY_v1.1.xlsx)
- Giữ cách dự án ở GOUGE_NICK (số đo không tách) và DEEP_SCRATCH (2D không đo độ sâu); 4 lớp Hydro (crushed · bent · broken · spaced) chưa có ảnh âm.
Hình: [figs/SC-20261113-38_TOM_TAT/](figs/SC-20261113-38_TOM_TAT/).

![Tóm tắt SC-20261113-38](figs/SC-20261113-38_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-37 — **QĐ 288: mức độ (light / important …) phải quy ra số** — khảo sát 3.820 box Hydro: 6 / 9 cặp mức đạt; deposit · welded chưa
**Kế hoạch:** ALN-301 (REF-018 V3) · [nguồn QĐ 288](../../source/20261113_andy_aln_qd288_muc_do_quy_ra_so.md) · [khao_sat_muc_do.xlsx](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/khao_sat_muc_do.xlsx)
- Ngưỡng S1 "1/3 sợi" của scratch không đo lại được; số tách = bề rộng box Hydro 2,18 sợi (AUC 0,86). Chỉ Hydro; LineVue chưa có mức chuyên gia.
Hình: [figs/SC-20261113-37_TOM_TAT/](figs/SC-20261113-37_TOM_TAT/).

![Tóm tắt SC-20261113-37](figs/SC-20261113-37_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-36 — **QĐ 287: V1 cây lớp v1.0 APPROVED** — ALN-300 Done · thư mục cat_chuan khớp nhóm Andy v5 · sang ALN-301 (V2)
**Kế hoạch:** ALN-300 Done → ALN-301 · [nguồn QĐ 287](../../source/20261113_andy_aln_qd287_duyet_v1_cay_lop.md) · [V1_CAY_LOP README](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/README.md)
- Cây L0–L3 31 node (7 lớp Hydro theo S1 · abrasion LineVue · OTHER vùng âm 11 mục) · 72 dòng ánh xạ 6 nguồn · 0 ca mơ hồ · 37 test · quy tắc mở lớp.
Hình: [figs/SC-20261113-36_TOM_TAT/](figs/SC-20261113-36_TOM_TAT/).

![Tóm tắt SC-20261113-36](figs/SC-20261113-36_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-35 — **QĐ 286: OTHER khi train = vùng âm (model học bỏ qua)**, không gộp thành lớp
**Kế hoạch:** ALN-300 → V10 / V17 · [nguồn QĐ 286](../../source/20261113_andy_aln_qd286_other_vung_am.md)
- Căn cứ: EXP-050 âm khó giảm box 4,9 → 4,2 / ảnh, precision 0,13 → 0,17 (KTC chứa 0, 22 vùng); bụi / mốc = 42,9 % box rác (EXP-045).
Hình: [figs/SC-20261113-35_TOM_TAT/](figs/SC-20261113-35_TOM_TAT/).

![Tóm tắt SC-20261113-35](figs/SC-20261113-35_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-34 — **QĐ 285: quy tắc mở lớp mới** — AUC ≥ 0,75 (cận dưới ≥ 0,70) so từng lớp lân cận · cùng bộ · ≥ 30 vết / ≥ 5 video · người 2; không đủ → lớp cha
**Kế hoạch:** ALN-300 · [nguồn QĐ 285](../../source/20261113_andy_aln_qd285_quy_tac_mo_lop.md)
- Áp thử: gouge 0,52–0,70 → gộp scratch (khớp QĐ 278); abrasion = ngoại lệ QĐ 278, ngưỡng TẠM.
Hình: [figs/SC-20261113-34_TOM_TAT/](figs/SC-20261113-34_TOM_TAT/).

![Tóm tắt SC-20261113-34](figs/SC-20261113-34_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-33 — **QĐ 284: Andy xét 9 box M6 → nhóm Andy v5 · dấu hiệu dưới ngưỡng = không lỗi, chỉ ghi nhận** · V1 cây lớp hết ca mơ hồ (M1–M7 chốt QĐ 278–284)
**Kế hoạch:** ALN-300 · [nguồn QĐ 284](../../source/20261113_andy_aln_qd284_m6_xet_9_box.md)
- Nhóm v5: abrasion 47 · không lỗi 7 · ô F 4. Mã: `tra_chuoi_the` không còn coi "không vết + dấu hiệu dưới ngưỡng" là xung đột.
Hình: [M6_9_box.png](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/M6_9_box.png)

![9 box M6](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/M6_9_box.png)
*Cách đọc: box vàng trên ảnh gốc; dòng đen = nhãn ghi ban đầu, dòng đỏ = nhóm Andy v4 trước khi Andy xét lại.*
Hình: [figs/SC-20261113-33_TOM_TAT/](figs/SC-20261113-33_TOM_TAT/).

![Tóm tắt SC-20261113-33](figs/SC-20261113-33_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-32 — **QĐ 283: cả 4 box thư mục welded_strand LineVue = deposit** → nhóm Andy v4 (deposit 60 · welded 0)
**Kế hoạch:** ALN-300 · [nguồn QĐ 283](../../source/20261113_andy_aln_qd283_welded_folder_la_deposit.md) · [`nhom_andy_v4_20261113.csv`](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v4_20261113.csv)
- LineVue hiện 0 box welded; mẫu chảy duy nhất Andy nói (QĐ 279) chưa có box trong nhóm.
Hình: [figs/SC-20261113-32_TOM_TAT/](figs/SC-20261113-32_TOM_TAT/).

![Tóm tắt SC-20261113-32](figs/SC-20261113-32_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-31 — **QĐ 282: mẫu LineVue "sủi bọt" (deposit D-f) → nhóm OTHER (oxy hoá / rỗ)**
**Kế hoạch:** ALN-300 · [nguồn QĐ 282](../../source/20261113_andy_aln_qd282_sui_bot_vao_other.md)
- Bảng ánh xạ thêm 6 dạng deposit Andy D-a…D-f; D-f → OXIDATION_PITTING (OTHER); D-d "chảy tràn" → mơ hồ M7 (deposit theo QĐ 258 hay welded theo QĐ 279).
Hình: [figs/SC-20261113-31_TOM_TAT/](figs/SC-20261113-31_TOM_TAT/).

![Tóm tắt SC-20261113-31](figs/SC-20261113-31_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-30 — **QĐ 281: thư mục "space strand" LineVue = spaced strand theo Hydro** (ALN-300 V1, M4)
**Kế hoạch:** ALN-300 · [nguồn QĐ 281](../../source/20261113_andy_aln_qd281_space_strand_theo_hydro.md)
- 2 ảnh LineVue là cáp sợi dẹt (khác Hydro sợi tròn nhỏ) → mức light / important cần đo khe so khe thường cùng ảnh; chưa đo.
Hình: [figs/SC-20261113-30_TOM_TAT/](figs/SC-20261113-30_TOM_TAT/).

![Tóm tắt SC-20261113-30](figs/SC-20261113-30_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-29 — **QĐ 280: có lớp `other` gom bụi mốc · đổi màu · bóng · … · oxy hoá · corrosion** (ALN-300 V1, M5)
**Kế hoạch:** ALN-300 · [nguồn QĐ 280](../../source/20261113_andy_aln_qd280_lop_other_gom.md)
- Cây lớp: OTHER (L2) dưới NON_DEFECT với 11 mục L3; UNCERTAIN chỉ còn cho hình thái mới. Chưa quyết OTHER có train RF như một lớp.
Hình: [figs/SC-20261113-29_TOM_TAT/](figs/SC-20261113-29_TOM_TAT/).

![Tóm tắt SC-20261113-29](figs/SC-20261113-29_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-28 — **QĐ 279: chuẩn định nghĩa = Hydro S1 · abrasion định nghĩa bổ sung LineVue · welded theo Hydro (chảy, kể cả đứt) · overheat dộp chưa chảy = deposit**
**Kế hoạch:** ALN-300 (RPT-046 v1.4 V1) · [nguồn QĐ 279](../../source/20261113_andy_aln_qd279_chuan_hydro_abrasion_welded.md)
- Cây lớp: node WELDED_STRAND / DEPOSIT / ABRASION ghi định nghĩa mới; nhãn cũ `welded strand` / `welded_doc` → welded chỉ khi thấy chảy (M3 chốt).
- Còn đối chiếu: LineVue welded v3 = 4 box / 2 ảnh, Andy nói 1 mẫu.
Hình: [figs/SC-20261113-28_TOM_TAT/](figs/SC-20261113-28_TOM_TAT/).

![Tóm tắt SC-20261113-28](figs/SC-20261113-28_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-27 — **QĐ 278: tách abrasion thành lớp riêng · gộp gouge vào long scratch** (ALN-300 V1 cây lớp, M1 / M2)
**Kế hoạch:** ALN-300 (RPT-046 v1.4 V1) · [V1_CAY_LOP README](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/README.md) · [nguồn QĐ 278](../../source/20261113_andy_aln_qd278_tach_abrasion_gop_gouge.md)
- Cây lớp chung L0–L3 v0.1 (30 node, 66 dòng ánh xạ, 35 test). Gouge ↔ scratch không tách (AUC 0,52–0,70) → gộp; abrasion tách scratch 0,82 · deposit 0,78–0,81 → lớp riêng; abrasion ↔ crushed chưa kết luận (khác bộ).
- Lỗi Claude trong lượt: bản đầu để GOUGE_NICK riêng, trái QĐ 213 / 214 — đã sửa trước khi Andy chốt.
Hình: sheet `ca_mo_ho` trong [CANONICAL_TAXONOMY_v0.1_r2.xlsx](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/CANONICAL_TAXONOMY_v0.1_r2.xlsx).
Hình: [figs/SC-20261113-27_TOM_TAT/](figs/SC-20261113-27_TOM_TAT/).

![Tóm tắt SC-20261113-27](figs/SC-20261113-27_TOM_TAT/tom_tat.png)
*Cách đọc: thẻ tóm tắt sự kiện — tiêu đề + các điểm chính của mục; chi tiết ở link nguồn.*

### SC-20261113-26 — **Tổng kết phiên 45:** 39 tin (#1352–#1390) · QĐ 275–277 · 0 FID · 0 EXP chạy · tư vấn: rà CONS-066 + CONS-067 (3 AI) + Grok đánh giá chéo + GPT audit · 0 CA (T29) · 0 USD · commit `1e94f19` (phần sau chưa commit) · test 1302 xanh
**Kế hoạch:** ALN-299…303 · [ALN-SES-20261113-45](../../sessions/2026-11/ALN-SES-20261113-45.md) · [kế hoạch chuẩn v1.4](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.4.md)
- QĐ 275 bỏ rào tự đặt; rà lại tư vấn thấy 31 ý bị mất vì Claude áp QĐ cũ như rào → đưa lại.
- Kế hoạch 19 việc V1–V19 qua 2 vòng phản biện (Grok · GPT bắt 8 lỗi Claude) → QĐ 277 duyệt; phiên mới code V1 → V3, README V4.
Hình: [figs/SC-20261113-26_PHIEN45/](figs/SC-20261113-26_PHIEN45/).

![Kế hoạch](figs/SC-20261113-26_PHIEN45/lich_ke_hoach.png)
*Cách đọc: lịch 19 việc theo 5 giai đoạn của kế hoạch đã duyệt — việc phiên tới là 3 thanh xanh đầu (V1–V3) và thanh cam V4.*

### SC-20261113-25 — **QĐ 277: duyệt kế hoạch chuẩn ALN-RPT-046 v1.4** (khung GPT · nội dung Claude v1.3) + D1–D11 / E1–E9 theo cột "Claude khuyên" — 19 việc V1–V19 · 5 giai đoạn · mục tiêu ~4 tuần · 0 USD
**Kế hoạch:** ALN-299 / 298 Done · ALN-300…303 (V1–V4) · [kế hoạch v1.4](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.4.md) · [nguồn QĐ 277](../../source/20261113_andy_aln_qd277_duyet_rpt046_v14.md)
- Phiên mới: V1 cây lớp → V2 REF-018 V3 → V3 kiểm kê + split theo video → README V4 quy chuẩn vẽ box (chờ duyệt). QĐ 164 khe 0,5 sợi thành nhánh thử; REF-018 V3 thay V2.
Hình: [figs/SC-20261113-25_QD277/](figs/SC-20261113-25_QD277/).

![Lịch kế hoạch v1.4](figs/SC-20261113-25_QD277/lich_ke_hoach_v14.png)
*Cách đọc: mỗi thanh là một việc V, màu theo giai đoạn; trục ngang là tuần mục tiêu.*

### SC-20261113-24 — **QĐ 275 không chặn · QĐ 276 đồng ý cập nhật kế hoạch ALN-RPT-046 → bản cuối v1.3 trình duyệt:** 19 việc V1–V19 · 5 giai đoạn · ~4 tuần · 0 USD · tư vấn CONS-066 + CONS-067 (Copilot · Grok · GPT) + Grok đánh giá chéo + GPT audit (bắt 8 lỗi Claude, đã sửa)
**Kế hoạch:** ALN-299 · ALN-298 · [ALN-RPT-046 v1.3](../../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/README.md) · [CONS-067 REPORT](../../consultations/ALN-CONS-067_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_QUY_CHUAN_VE_BOX.md) · [nguồn QĐ 276](../../source/20261113_andy_aln_qd276_dong_y_cap_nhat_rpt046.md)
- QĐ 275: bỏ mọi rào chặn Claude / AI tự đặt; chỉ giữ chỗ dừng Andy (commit · push · xoá · tiền · gửi ngoài · README EXP · gold · LineVue v1.5). Rà lại tư vấn: 31 ý CONS-066 + nhiều ý CONS-067 từng bị bỏ do áp QĐ cũ như rào → đưa lại.
- Bản cuối: làm trước V1–V3 (máy) + V4 quy chuẩn vẽ box; thử nghiệm chốt V14 A/B (tra cứu đặc tính sau RF có giảm công người / ảnh trên lô mới). Chờ Andy "duyệt" §5.
Hình: [figs/SC-20261113-24_QD276_RPT046/](figs/SC-20261113-24_QD276_RPT046/).

![Lịch RPT-046 v1.3](figs/SC-20261113-24_QD276_RPT046/lich_rpt046_v13.png)
*Cách đọc: mỗi thanh là một việc, màu theo giai đoạn; trục ngang là tuần (mục tiêu, không cam kết). V14 ở tuần 4 là thử nghiệm chốt.*

### SC-20261113-23 — **Tổng kết phiên 44:** 51 tin (#1299–#1349) · QĐ 268–274 · CA-048 · 0 FID · EXP-102 DONE · EXP-104 / 108 / 106 / 109 KHÔNG ĐẠT · tư vấn CONS-066 (Copilot · GPT · Grok → B + D 3 / 3) · 0 USD · tests 6 tệp mới, 2 đỏ cũ · chưa commit
**Kế hoạch:** ALN-268 / 292–298 · [ALN-SES-20261113-44](../../sessions/2026-11/ALN-SES-20261113-44.md) · [CONS-066 REPORT](../../consultations/ALN-CONS-066_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_DAC_TINH_KY_THUAT.md)
- Hạng 1 vào vận hành; truy vết + 4 thử nghiệm chỉnh hậu xử lý: chỉ đổi R ↔ công. Andy chỉ ra thước box vẽ tay chưa chuẩn → CA-048; quay về đặc tính kỹ thuật làm quy chuẩn.
- CONS-066: đặc tính ≠ ngưỡng; khoá Feature Dictionary + taxonomy trước; kiểm REF-018 V2: 61 dòng, n 12 · vùng đo 10 · APPROVED 0.
Hình: [figs/SC-20261113-23_PHIEN44/](figs/SC-20261113-23_PHIEN44/).

![EXP-102](figs/SC-20261113-23_PHIEN44/thac_nuoc_exp102.png)
*Cách đọc: vết vẽ tay mất ở bước nào của Hạng 1 — top-7 và gate là chính (số tương đối, thước box vẽ tay).*

![EXP-109](figs/SC-20261113-23_PHIEN44/duong_doi_exp109.png)
*Cách đọc: mọi biến thể hậu xử lý nằm trên một đường R tăng thì công tăng — lý do dừng chỉnh luật box.*

<a id="sc-20261113-22"></a>
### SC-20261113-22 — **CA-048: tư vấn CONS-065 + EXP-102 → 109 chỉnh luật giữ / bỏ box trên thước box vẽ tay chưa chuẩn, gác đặc tính kỹ thuật** · phiếu tư vấn mới **CONS-066** (quy chuẩn GT bằng đặc tính kỹ thuật) DRAFT
**Kế hoạch:** `[Bước 8 · ALN-297]` · [CONS-066 phiếu](../../consultations/ALN-CONS-066_20261113_CONSULTATION_REQUEST_QUY_CHUAN_GT_DAC_TINH_KY_THUAT.md) · [Andy: GT vẽ tay chưa chuẩn](../../source/20261113_andy_aln_gt_andy_ve_chua_chuan.md) · tranh luận T24–T28 RPT-038 §9b
- Andy (Tin #1334–#1336): box Andy vẽ (pilot / Q4 / E3) và cả GT Hydro đều vẽ theo mắt, chưa có quy chuẩn cỡ / mức độ / khe tách–liền → không bám; lý do phải xây đặc tính kỹ thuật.
- Claude sai: phiếu CONS-065 trình bày số theo box vẽ tay như thước đúng → AI tư vấn khuyên "sửa pipeline trước" → 4 / 5 thử nghiệm KHÔNG ĐẠT. Hướng mới đề xuất: người quyết vị trí + lớp · pixel quyết hình học · chấm theo đoạn cáp + công người.
Hình: [figs/SC-20261113-22_CA048/](figs/SC-20261113-22_CA048/).

![đường đổi](figs/SC-20261113-22_CA048/duong_doi_R_cong.png)
*Cách đọc: kết quả cuối của chuỗi chỉnh luật (EXP-109) — mọi biến thể nằm trên một đường R tăng thì công tăng; tối ưu trên thước chưa chuẩn không đưa tới đâu.*

<a id="sc-20261113-21"></a>
### SC-20261113-21 — **QĐ 274: duyệt EXP-109 sửa luật gộp vết dài (QĐ 164) — 8 biến thể × xếp hạng {RF, A} × k {7, 10}; nghiệm thu 4 điều kiện** → **DONE KHÔNG ĐẠT**: mọi biến thể trên cùng đường đổi R ↔ công; gộp cũ thực chất là bỏ box trùng, không giúp vết dài; giữ QĐ 164
**Kế hoạch:** `[Bước 8 · Gate 2 → Stage 1 · ALN-296 Done]` · [README EXP-109](../../../../experiments/ALN-EXP-109_20261113_SUA_LUAT_GOP_VET_DAI/README.md) · [nguồn QĐ 274](../../source/20261113_andy_aln_qd274_duyet_exp109.md)
- Vì sao: gộp dài là nút chung của EXP-102 (10–14 % vết mất) · EXP-104 (nối chuỗi khi nới top-k) · EXP-106 (gộp box được chọn).
- ĐẠT = R +0,05 · thao tác ≤ +0,1 / ảnh · R vết dài ≥ 3 sợi không giảm quá 0,02 · Q4 cùng hướng; an toàn: box > 20 sợi ≤ 2 %.
Hình: [figs/SC-20261113-21_EXP109/](figs/SC-20261113-21_EXP109/) (trước khi chạy: nối chuỗi ở EXP-104).

![nối chuỗi](figs/SC-20261113-21_EXP109/noi_chuoi_exp104.png)
*Cách đọc: hình phải — nới top-k thì R tụt về 0,05 vì gộp dài nối ~140 box thành 1–2 box khổng lồ; EXP-109 sửa đúng luật này.*

- Kết quả: pilot ngoài mẫu R 0,408 · thao tác 3,70 so Hạng 1 0,421 · 3,39; tắt gộp R 0,49 nhưng thao tác 4,39; R vết dài ≥ 3 sợi thấp nhất ở luật cũ. Chuỗi EXP-104 / 108 / 106 / 109: hậu xử lý chỉ đổi R lấy công → cần thông tin mới (W3 / W9) hoặc giá thao tác thật (W2).

![EXP-109](figs/SC-20261113-21_EXP109/ket_qua.png)
*Cách đọc: ĐẠT phải ở góc trên-trái 2 vạch xám — trống ở pilot; các biến thể nằm trên một đường R tăng thì công tăng.*

<a id="sc-20261113-20"></a>
### SC-20261113-20 — **QĐ 273: duyệt EXP-106 (W9 kéo sớm: RF → đặc trưng A → số đo BANG_CHINH B, không ngưỡng → DINOv2-kNN C → xếp hạng; giữ 7 box)** → **DONE KHÔNG ĐẠT**: chọn 7 box tốt hơn RF (precision@7 pilot 0,37 → 0,42 · Q4 0,23 → 0,31) nhưng gộp dài làm hỏng (R pilot 0,42 → 0,28); BANG_CHINH / DINO không thêm
**Kế hoạch:** `[Bước 8 · Gate 2 → Stage 1 · ALN-295 Done · W9]` · [README EXP-106](../../../../experiments/ALN-EXP-106_20261113_RF_DAC_TRUNG_BANG_DINO_XEP_HANG/README.md) · [nguồn QĐ 273](../../source/20261113_andy_aln_qd273_duyet_exp106.md)
- Áp 3 bài học EXP-108: nhãn IoU ≥ 0,3 · đặc trưng pixel không thiên cỡ · chỉ số chính precision@7. BANG_CHINH chưa duyệt (0 / 61 APPROVED) → chỉ lấy số đo. Lệch kế hoạch: nền B = 40 cửa sổ chung / ảnh.
Hình: [figs/SC-20261113-20_EXP106/](figs/SC-20261113-20_EXP106/) (đường cơ sở để so = EXP-108).

![EXP-108 làm mốc so](figs/SC-20261113-20_EXP106/exp108_moc_so.png)
*Cách đọc: kết quả EXP-108 (chỉ đặc trưng pixel + hình học) — EXP-106 phải vượt: chấm vào góc trên-trái 2 vạch xám.*

![EXP-106](figs/SC-20261113-20_EXP106/ket_qua.png)
*Cách đọc: trái — precision@7 theo bộ xếp hạng (A tốt hơn RF; B, C không thêm); giữa — R ↔ thao tác (pilot tròn, Q4 tam giác); phải — tắt gộp dài thì R của A / A+B+C hồi lại (gạch). Việc kế đề xuất: sửa gộp dài.*

<a id="sc-20261113-19"></a>
### SC-20261113-19 — **QĐ 271: duyệt EXP-108 (W5b lớp xếp hạng lại box RF: X0 RF · X1 pixel P1 · X2 logistic · X3 gradient boosting × gate {0,3, không}, giữ 7 box)** → **DONE KHÔNG ĐẠT**: 15 / 15 lượt bỏ-1-video chọn lại Hạng 1; AUC cao hơn RF (0,70 vs 0,63) nhưng top-7 không tốt hơn
**Kế hoạch:** `[Bước 8 · Gate 2 → Stage 1 · ALN-294 · W5b]` · [README EXP-108](../../../../experiments/ALN-EXP-108_20261113_LOP_XEP_HANG_BOX_RF/README.md) · [nguồn QĐ 271](../../source/20261113_andy_aln_qd271_duyet_exp108.md)
- Vì sao: EXP-102 / 104 — 7 box giữ 61–77 % rác, box đúng vết hạng 23–34; nới top-k làm gộp dài nối chuỗi → sửa thứ tự, không sửa số box.
- Kết quả: X2 logistic gate 0,3: P 0,52 · thao tác 3,02 nhưng R 0,37 (−0,05); X1 pixel kéo box to (top-7 dài 4,6 sợi vs 1,9) → R 0,09. Lượt 1 loại do lỗi ID box trùng. Bài học cho EXP-106: nhãn = IoU ≥ 0,3, đặc trưng không thiên cỡ, đo precision@7.

![EXP-108](figs/SC-20261113-19_EXP108/ket_qua.png)
*Cách đọc: ĐẠT phải ở góc trên-trái 2 vạch xám — trống; cột phải: AUC cao hơn RF nhưng box top-7 của pixel dài gấp ~2,4 lần.*

- **QĐ 272** (Andy "ok", Tin #1319): kéo sớm EXP-106 (RF → đặc trưng → BANG_CHINH → DINOv2-kNN → xếp hạng) ngay sau EXP-108, trên nhãn pilot, không chờ W3 — đổi thứ tự RPT-045 (ALN-295).
Hình: [figs/SC-20261113-19_EXP108/](figs/SC-20261113-19_EXP108/) (trước khi chạy: vết đúng bị loại vì điểm RF thấp).

![trước](figs/SC-20261113-19_EXP108/mau_vet_mat_truoc.png)
*Cách đọc: box đỏ nét đứt = box RF đúng vết bị loại (điểm 0,01–0,11) — lớp xếp hạng cần đưa các box này lên trong 7 box giữ.*

<a id="sc-20261113-18"></a>
### SC-20261113-18 — **EXP-104 DONE KHÔNG ĐẠT (W5, QĐ 270): đổi gate / ngưỡng điểm / top-k không lấy lại vết mà không tăng công — giữ Hạng 1; phát hiện top-7 đang che lỗi gộp vết dài nối chuỗi**
**Kế hoạch:** `[Bước 8 · Gate 2 → Stage 1 · ALN-293 Done · W5]` · [README EXP-104 v1.0](../../../../experiments/ALN-EXP-104_20261113_SUA_TOP7_GATE_HANG1/README.md) · [nguồn QĐ 270](../../source/20261113_andy_aln_qd270_duyet_exp104.md)
- 100 tổ hợp; pilot ngoài mẫu (bỏ-1-video): tổ hợp chọn R 0,408 · thao tác 3,52 so Hạng 1 0,421 · 3,39. Trong mẫu cũng không tổ hợp nào R +0,05 với thao tác ≤ +0,1.
- Nới top-k: R pilot 0,42 → 0,44 (k 10) → 0,34 (k 20) → **0,05 (không giới hạn)** — ~140 box gộp dài thành 1–2 box cao ~900 px. Việc kế đề xuất: sửa gộp dài, hoặc xếp hạng lại box (EXP-066).
Hình: [figs/SC-20261113-18_EXP104/](figs/SC-20261113-18_EXP104/).

![EXP-104](figs/SC-20261113-18_EXP104/mat_r_thao_tac.png)
*Cách đọc: chấm xám = tổ hợp; vuông xanh = Hạng 1; sao đỏ = tổ hợp chọn; ĐẠT phải nằm góc trên-trái 2 vạch xanh lá — trống trên pilot. Phải: nới top-k làm R tụt (gộp dài nối chuỗi).*

<a id="sc-20261113-17"></a>
### SC-20261113-17 — **EXP-102 DONE (W1, QĐ 269): RF thô phủ 95–97 % vết — vết mất do TOP-7 (57–64 %) và GATE CẢ ẢNH (13–28 %); NMS IoU / U2 / dải cáp 0 vết** → W5 sửa top-7 + gate
**Kế hoạch:** `[Bước 8 · Gate 2 → Stage 1 · ALN-292 Done · W1 → W5]` · [README EXP-102 v1.0 §7](../../../../experiments/ALN-EXP-102_20261113_TRUY_VET_MAT_VET_B3/README.md) · [nguồn QĐ 269](../../source/20261113_andy_aln_qd269_duyet_exp102.md) · phản biện GPT [GPT.md](../GPT.md)
- Pilot (76 vết, 2 seed) mất: RF thô 3,5 · gate 6,0 · **top-7 29,0** · gộp dài 6,5 · NMS / U2 / dải cáp 0. Q4 (55, 3 seed): 1,7 · **9,7** · **19,7** · 3,3. Số cuối khớp EXP-092 (0,421 · 0,376).
- Top-7 cắt ~62–79 box / ảnh; box đúng vết bị cắt có điểm RF trung vị 0,06–0,12. Gate bỏ trắng pilot 7 / 23 · Q4 14 / 30 ảnh. "Luật IoU −5 vết" (RPT-039) thật ra hiện ra ở top-7.
Hình: [figs/SC-20261113-17_EXP102/](figs/SC-20261113-17_EXP102/).

![thác nước](figs/SC-20261113-17_EXP102/thac_nuoc.png)
*Cách đọc: đường đen = số vết còn box phủ (IoU ≥ 0,3) sau mỗi bước Hạng 1; cột đỏ đậm = bước làm mất ≥ 20 % vết mất.*

![mẫu](figs/SC-20261113-17_EXP102/mau_vet_mat.png)
*Cách đọc: trắng = người vẽ · xanh = box cuối · đỏ nét đứt = box đúng vết bị loại (top-7 · gate · gộp dài · RF thô IoU thấp).*

<a id="sc-20261113-16"></a>
### SC-20261113-16 — **QĐ 268: duyệt hướng "B3 + sửa theo bằng chứng" · nháp Stage 1 từ lô 2 = Hạng 1 (B3 chỉ RF: lọc trùng IoU ≥ 0,5, GPT tắt; cold start giữ GPT zero-shot) — đã đổi cấu hình + code + bộ FINAL** · cho viết README W1 (EXP-102)
**Kế hoạch:** `[Bước 8 · Gate 2 → Stage 1 · ALN-268 Done · ALN-292]` · [nguồn QĐ 268](../../source/20261113_andy_aln_qd268_duyet_huong_b3_kh1_w1.md) · [ALN-RPT-039](../../reports/ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md) · [CONS-065 §0A.3](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md)
- Số căn cứ (RPT-039, IoU 0,3): Q4 P 0,16 → **0,27** · R 0,39 → 0,38 · F1 0,23 → **0,32** · thao tác 4,19 → **2,59 / ảnh**; giá: R pilot 0,55 → 0,42 (tắt GPT −4,5 vết · luật IoU −5 vết) → W1 truy vết.
- Đổi: `configs/stage1_nhap.yaml` (`hang1_b3_qd268`; sha B0 cũ 3527400d…) · `scripts/stage1_lo.py` `lay_nhap_iou` / `gop_u2_iou` · `tests/test_stage1_hang1.py` (200 mẫu khớp chuỗi EXP-092) · RPT-012 v1.3 · CONS-040 v1.5 · lưu đồ ô 5.1 (VI / EN + png) · SOFTWARE_ARCHITECTURE · CLAUDE.md.
Hình: [figs/SC-20261113-16_QD268/](figs/SC-20261113-16_QD268/) (chép từ RPT-039).

![Hạng 1](figs/SC-20261113-16_QD268/chi_so_acc_p_r_f1.png)
*Cách đọc: mỗi ô là một bộ × một ngưỡng IoU; cột viền đen = Hạng 1 (nay là nháp Stage 1). Cao hơn = tốt hơn.*

<a id="sc-20261113-15"></a>
### SC-20261113-15 — **Tổng kết phiên 43:** 50 tin (#1248–#1297) · QĐ 265–267 · 0 CA · EXP-100 DONE KHÔNG ĐẠT · EXP-101 DRAFT · 0 FID (đề xuất FID-016…021) · tư vấn CONS-065 (Copilot · Grok · GPT — 3 / 3 đồng thuận về pipeline sau B3) · RPT-044 · RPT-045 · 0 USD · tests 1267 xanh, 2 đỏ cũ · commit `0def9b3` đã push (hồ sơ end chưa commit)
**Kế hoạch:** ALN-286…291 · [ALN-SES-20261113-43](../../sessions/2026-11/ALN-SES-20261113-43.md) · [CONS-065 REPORT](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md) · [ALN-RPT-045](../../reports/ALN-RPT-045_20261113_KE_HOACH_CHI_TIET_SAU_TU_VAN/README.md)
- Andy phản biện ngưỡng ĐẠT 0,90 (precision LineVue ≈ 0,3) → tiêu chí mức L1 (QĐ 265 / 266); Mask2Former không vẽ được scratch LineVue (EXP-100).
- Tư vấn chỉ ra: dừng khảo sát đặc tính làm việc chính, quay về pipeline B3 (truy vết mất vết → thước 2 nhánh → sửa luật / vùng / nối mảnh → lọc rác + gọi lớp sau RF); GPT sửa Claude 3 chỗ; rà số sửa 12 chỗ.
Hình: [figs/SC-20261113-15_PHIEN43/](figs/SC-20261113-15_PHIEN43/).

![scratch](figs/SC-20261113-15_PHIEN43/scratch.png)
*Cách đọc: precision (xanh) / recall tự nhận + báo (cam) của các cách gọi scratch đã thử; vạch = mức L1 0,60 (QĐ 265).*

![mask](figs/SC-20261113-15_PHIEN43/mask.png)
*Cách đọc: trái = IoU mask SAM 3 theo lớp (xanh ĐẠT L1, QĐ 266); phải = % mask scratch LineVue lệch sợi > 10° — pixel 69 % tốt nhất, Mask2Former 48 % (EXP-100).*

<a id="sc-20261113-14"></a>
### SC-20261113-14 — **ALN-RPT-045 kế hoạch chi tiết sau tư vấn: G0 đo cho đúng → G1 sửa mất vết + vùng + Gabor → G2 lọc rác + định nghĩa + RAG đặc tả → G3 bảng v3; 6 FID mới (016–021), 8 thử nghiệm (EXP-102–107, 047, 101) + E3 một lần** — chờ Andy duyệt
**Kế hoạch:** ALN-291 · ALN-289 · ALN-268 · ALN-030 · ALN-282 · ALN-290 · [ALN-RPT-045](../../reports/ALN-RPT-045_20261113_KE_HOACH_CHI_TIET_SAU_TU_VAN/README.md) · [CONS-065 REPORT §0A](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md)
- Mỗi FID / EXP ghi: làm gì · thuật toán / model (RF-DETR p23 · SAM 3 · DINOv2-small · Gabor / log-Gabor / Hessian · kNN / logistic / Random Forest · Hájek) · dữ liệu (pilot 23 / 76 · Q4 30 / 55 · E3 20 / 60 · 1.408 ảnh / 10.249 box · Hydro 959 mask) · cổng · thời gian ước · cần người không.
- Chạy ngay được khi duyệt: W1 (EXP-102, máy) · W7 (EXP-101). Ngưỡng dừng do Claude đặt ghi rõ.
Hình: [figs/SC-20261113-09_RPT044/](figs/SC-20261113-09_RPT044/) (đường cơ sở B3).

![B3](figs/SC-20261113-09_RPT044/f1_pipeline_b3.png)
*Cách đọc: chỉ số + thao tác B3 trên Q4 — đường cơ sở mọi việc trong kế hoạch phải vượt.*

<a id="sc-20261113-13"></a>
### SC-20261113-13 — **Tổng hợp toàn bộ tư vấn CONS-065 (GPT · Grok · Copilot): hướng cuối cùng Claude đề xuất "B3 + sửa theo bằng chứng" — 10 việc W1–W10; bước đầu W1 truy vết mất vết B3 (máy, 0 USD)** — chờ Andy quyết
**Kế hoạch:** ALN-289 · ALN-268 · ALN-030 · ALN-282 · ALN-290 · [CONS-065 REPORT v0.7 §0A](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md)
- Kiến trúc đích: RF B3 thô → luật sửa theo W1 → Gabor + nối mảnh (scratch) → ROI review vùng dày đặc → đo đặc trưng + tra BANG_CHINH → DINOv2-kNN (kho dương / âm khó / unknown) → giữ + gợi lớp / loại / báo người → người duyệt (log thời gian).
- Không làm tới khi có số W1–W3: train RF thêm · khảo sát 9 lớp · bảng lọc trước Recall · RAG GPT · số box làm mục tiêu. Quy tắc dừng + checklist tự lừa ghi trong §0A.4.
Hình: [figs/SC-20261113-09_RPT044/](figs/SC-20261113-09_RPT044/) (đường cơ sở B3).

![B3](figs/SC-20261113-09_RPT044/f1_pipeline_b3.png)
*Cách đọc: chỉ số + thao tác B3 trên Q4 — mốc mà W1–W10 phải vượt; vẽ tay 1,83 thao tác / ảnh.*

<a id="sc-20261113-12"></a>
### SC-20261113-12 — **Tư vấn CONS-065 (GPT, đợt 3 — chi tiết nhất): 3 / 3 nguồn đồng thuận quay về pipeline; GPT thêm bước đầu cụ thể = khoá B3 + truy vết mất vết theo từng vết; thước LineVue 2 nhánh (mẫu xác suất + audit vùng ngẫu nhiên tìm FN); vùng dày đặc = ROI review riêng, không tính như defect box**
**Kế hoạch:** ALN-287 · ALN-289 · ALN-268 · ALN-030 · ALN-282 · [CONS-065 REPORT v0.5](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md)
- GPT sửa Claude 3 chỗ: "RF thô chạm 96–98 %" là proposal coverage, chưa kiểm trên B3 · không suy P thật cao hơn từ 22 % (mẫu box bị xoá) · box vùng dày đặc tính như defect (iscrowd) làm Recall tăng giả.
- Chưa nên: train RF-DETR thêm · khảo sát đồng loạt 9 lớp · bảng lọc box trước khi kiểm Recall · RAG ảnh GPT · số box / ảnh làm mục tiêu. Chờ Andy duyệt kế hoạch tổng hợp §4.
Hình: [figs/SC-20261113-09_RPT044/](figs/SC-20261113-09_RPT044/) (đường cơ sở B3).

![B3](figs/SC-20261113-09_RPT044/f1_pipeline_b3.png)
*Cách đọc: chỉ số + thao tác B3 trên Q4 — mốc mà kế hoạch P0 phải vượt; vẽ tay 1,83 thao tác / ảnh.*

<a id="sc-20261113-11"></a>
### SC-20261113-11 — **Tư vấn CONS-065 (Grok, đợt 2): 14 / 14 câu đủ định dạng; đồng thuận với Copilot — quay lại KH-1…6 + 7 việc RPT-042 trước; khác Copilot: bảng yếu ở lọc rác, ưu tiên hậu xử lý sau RF hơn train lại, luật đơn giản hơn logistic** · README EXP-101 Gabor DRAFT
**Kế hoạch:** ALN-287 · ALN-289 · ALN-290 · [CONS-065 REPORT v0.3](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md) · [README EXP-101](../../../../experiments/ALN-EXP-101_20261113_GABOR_LOC_XUOC_THEO_HUONG/README.md)
- Grok thêm: 5 điểm tự lừa (Q13), kiểm rò RAG theo vết, kho rác TOP_K 3–5, đo sớm thời gian xoá / vẽ / chỉnh; số ước tăng chỉ số = suy đoán.
- EXP-101: Gabor 14 hướng lệch sợi 10–40°, λ theo bề rộng sợi, trừ vân sợi (α · R_sợi, FFT notch), skeleton + nối mảnh; đặt tham số Hydro bỏ-1-cáp, kiểm LineVue 30 box một lần; ĐẠT khi IoU ≥ 0,30 · góc > 10° ≥ 80 % · bent / spaced bật ≤ 15 %.
Hình: [figs/SC-20261113-09_RPT044/](figs/SC-20261113-09_RPT044/) (đường cơ sở mask).

![mask](figs/SC-20261113-09_RPT044/f3_mask.png)
*Cách đọc: phải = % mask scratch LineVue lệch sợi > 10° (pixel 69 % là đường cơ sở EXP-101 phải vượt; mục tiêu 80 %).*

<a id="sc-20261113-10"></a>
### SC-20261113-10 — **Tư vấn CONS-065 (Copilot, đợt 1): ưu tiên sửa pipeline sau B3 (KH-1…6, rác bụi / mốc, vùng dày đặc, đáp án thiếu) trước khảo sát đặc tính lớp; bảng đặc tính = gọi lớp + lọc rác + chuẩn định nghĩa, chưa hứa khách mới**
**Kế hoạch:** ALN-287 · ALN-268 · ALN-030 · ALN-282 · [CONS-065 REPORT](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md) · [phiếu](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REQUEST_BANG_DAC_TINH_KY_THUAT.md)
- Copilot rõ ý chính, trả 13 / 14 câu (thiếu Q13, Q14 a / d), không ước chỉ số; bổ sung: Frangi + skeleton nối mảnh · logistic · ≥ 30 vết / lớp · 4 cột BANG_CHINH · KPI xoá / ảnh 1,44 → 0,70.
- Điểm chưa đúng: KH-4 ≠ GT completion; hard negatives / verifier đã thử (EXP-048 / 049–051 / 083) chưa thắng → làm lại phải chấm qua B3. Chờ GPT / Grok + Andy quyết 3 câu.
Hình: [figs/SC-20261113-09_RPT044/](figs/SC-20261113-09_RPT044/) (bối cảnh B3).

![B3](figs/SC-20261113-09_RPT044/f1_pipeline_b3.png)
*Cách đọc: chỉ số B3 trên Q4 — mốc mà các đề xuất tư vấn phải vượt.*

<a id="sc-20261113-09"></a>
### SC-20261113-09 — **ALN-RPT-044 tổng kết sau B3: chỉ số tốt nhất vẫn B3 (Q4 P 0,27 · R 0,38 · F1 0,32 · 2,59 thao tác / ảnh), sau B3 chưa chạy lại pipeline; công sức sang khảo sát đặc tính (EXP-094…100) — đạt mức L1 trên Hydro, chưa đo LineVue; KH-1…6 + 7 việc RPT-042 chưa triển khai**
**Kế hoạch:** ALN-288 · ALN-287 · ALN-268 · ALN-030 · [ALN-RPT-044](../../reports/ALN-RPT-044_20261113_TONG_KET_SAU_B3/README.md) · [ALN-RPT-043](../../reports/ALN-RPT-043_20261112_KE_HOACH_TONG_THE_PHIEN39/README.md)
- Bảng theo phiên 38–43: việc chính + nơi ghi (SES · EXP · RPT · sổ cái).
- Chờ Andy: KH-1 (B3 làm nháp Stage 1) · gửi CONS-065 hay quyết thứ tự ngay · review trang ALN-282.
Hình: [figs/SC-20261113-09_RPT044/](figs/SC-20261113-09_RPT044/).

![B3](figs/SC-20261113-09_RPT044/f1_pipeline_b3.png)
*Cách đọc: trái = chỉ số box Q4 (cam 4/11 · xanh B3); phải = thao tác người / ảnh, xanh lục = vẽ tay toàn bộ 1,83.*

<a id="sc-20261113-08"></a>
### SC-20261113-08 — **EXP-100 DONE — KHÔNG ĐẠT: Mask2Former học mask Hydro vẽ mask 30 box scratch LineVue — góc lệch sợi > 10° TB 48 % (seed 33 / 43 / 68 %) ≈ SAM 3 50 % < pixel 69 %; 0 / 30 gán long scratch** (QĐ 267)
**Kế hoạch:** bước 2 + 8 · ALN-286 · QĐ 267 · [nguồn QĐ 267](../../source/20261113_andy_aln_qd267_duyet_exp100.md) · [README EXP-100](../../../../experiments/ALN-EXP-100_20261113_MASK2FORMER_THU_MASK_30/README.md)
- Mask2Former (Auto_Label exp073, 3 seed, chỉ đọc) phủ cả box thành khối như SAM, gán broken / spaced; cả khung gần như không thấy vết. GPU 43 s, 0 USD.
- Hệ quả: số "lỗi dài 0,50" của Mask2Former chỉ đúng trên Hydro; góc trục scratch LineVue tốt nhất hiện có = pixel lệch nền (69 %). Hướng tiếp đề xuất: cách C lọc đường xước theo hướng (README riêng, chờ Andy).
Hình: [figs/SC-20261113-08_EXP100/](figs/SC-20261113-08_EXP100/).

![EXP-100](figs/SC-20261113-08_EXP100/ket_qua.png)
*Cách đọc: trái = % mask lệch sợi > 10° (đỏ 80 % ĐẠT · cam 50 % SAM 3 · lục 93 % Hydro chuyên gia); phải = số box có mask thuôn (/ 30).*

<a id="sc-20261113-07"></a>
### SC-20261113-07 — **QĐ 266: tiêu chí mới EXP-099 — SAM 3 mask nháp L1 theo lớp (IoU ≥ 0,45 · precision ≥ 0,65) → welded · broken · deposit · crushed ĐẠT L1; scratch · spaced · bent không** · README EXP-100 DRAFT (Mask2Former Hydro trên thu_mask_30)
**Kế hoạch:** bước 2 + 8 · ALN-285 · ALN-286 · QĐ 266 · [nguồn QĐ 266](../../source/20261113_andy_aln_qd266_tieu_chi_exp099_muc_l1.md) · [README EXP-099 v1.1 §4b](../../../../experiments/ALN-EXP-099_20261112_SAM3_MASK_TU_BOX/README.md) · [README EXP-100 v0.1 DRAFT](../../../../experiments/ALN-EXP-100_20261113_MASK2FORMER_THU_MASK_30/README.md) · tranh luận T23 [ALN-RPT-038 §9b](../../reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md)
- Andy phản biện (Tin #1254 / #1255): bỏ kết quả mask mảng tốt; sao không dùng seg học mask. Claude nhận lặp lỗi T22 (không neo đường cơ sở — LineVue chưa có mask); seg đã train trước (Mask2Former lỗi dài 0,50 · RF-DETR-Seg 0,29).
- Số không đổi, đo trên Hydro. Thử thu_mask_30 = EXP-100 chờ Andy duyệt README + licence checkpoint.
Hình: [figs/SC-20261113-07_EXP099/](figs/SC-20261113-07_EXP099/).

![EXP-099](figs/SC-20261113-07_EXP099/ket_qua_hydro.png)
*Cách đọc: trái = IoU trung vị mask SAM 3 so mask chuyên gia Hydro theo lớp (vạch xanh 0,50 · cam 0,30); 4 lớp mảng welded / broken / deposit / crushed ≥ 0,45 → ĐẠT L1 (QĐ 266).*

<a id="sc-20261113-06"></a>
### SC-20261113-06 — **QĐ 265: tiêu chí mới EXP-097 — ĐẠT mức L1 (máy gợi ý lớp, người xác nhận) = scratch P ≥ 0,60 · R (tự nhận + báo) ≥ 0,60 → chữ ký scratch ĐẠT L1** (P 0,61 · R+báo 0,65)
**Kế hoạch:** bước 2 + 8 · ALN-280 · ALN-278 · QĐ 265 · [nguồn QĐ 265](../../source/20261113_andy_aln_qd265_tieu_chi_exp097_muc_l1.md) · [README EXP-097 v1.1 §4b](../../../../experiments/ALN-EXP-097_20261112_CHU_KY_7_LOP_THEO_CAP/README.md) · tranh luận T22 [ALN-RPT-038 §9b](../../reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md)
- Andy phản biện (Tin #1250 / #1252): LineVue cả pipeline P cao nhất ≈ 0,3, sao đòi 0,9. Claude nhận sai: ngưỡng 0,90 chép theo mức tự nhận không người, không neo đường cơ sở (baseline); lưu ý 0,3 (tìm vết) ≠ 0,61 (gọi lớp trên vết).
- Số không đổi; tiêu chí cũ giữ cho mức tự nhận không người (L2 / L3). Giới hạn: không chuyển cáp (bỏ-1-cáp P 0,25); P sau RF chưa đo; chưa đưa vào BANG_CHINH.
Hình: [figs/SC-20261113-06_EXP097/](figs/SC-20261113-06_EXP097/).

![EXP-097](figs/SC-20261113-06_EXP097/ket_qua.png)
*Cách đọc: phải = P tự nhận theo lớp; scratch P 0,61 (cả nền) ≥ 0,60 → ĐẠT L1 (QĐ 265).*

<a id="sc-20261113-05"></a>
### SC-20261113-05 — **Tổng kết phiên 42:** 35 tin (#1211–#1245) · QĐ 263–264 · 0 CA · EXP-097 / 098 KHÔNG ĐẠT · EXP-099 MỘT PHẦN · ALN-282 trang review LineVue sẵn sàng · BANG_CHINH_EN · 0 FID · 0 tư vấn · 0 USD · 1267 test xanh (2 đỏ cũ) · **chưa commit** (Andy commit sáng 13/11)
**Kế hoạch:** bước 2 + 8 · ALN-280 · ALN-282…285 · [ALN-SES-20261113-42](../../sessions/2026-11/ALN-SES-20261113-42.md)
- Chưa cách nào đạt P ≥ 0,90 & R ≥ 0,85 cho scratch: chữ ký 7 lớp tách tốt trong các vết (P 0,84) nhưng nhầm nền; luật box trên LineVue đúng khi lên tiếng (P 0,84) nhưng bỏ sót (R 0,38); SAM 3 không giữ được góc trục scratch.
- Sự cố: chạy song song 3 việc nặng → hết RAM, chạy lại lần lượt; bản RF đầu bị top-7 cắt → Andy phát hiện, làm lại. Việc kế: Andy review trang (ALN-282) → nhãn LineVue thật làm thước.
Hình: [figs/SC-20261113-05_PHIEN42/](figs/SC-20261113-05_PHIEN42/).

![phiên 42](figs/SC-20261113-05_PHIEN42/tong_ket.png)
*Cách đọc: P scratch tự nhận (xanh) và R tự nhận + báo (cam) của các cách đã thử đến phiên 42; vạch đỏ 0,90 / cam 0,85 = mức ĐẠT.*

<a id="sc-20261113-04"></a>
### SC-20261113-04 — **ALN-282: trang review LineVue v2 sẵn sàng — RF Hạng 1 bỏ top-7 (10.249 box / 1.408 ảnh) + màu luật scratch hiện hành (SCRATCH 1.452 · báo người 6.274 · không 2.138 · không đo 385)** + sheet BANG_CHINH_EN
**Kế hoạch:** bước 8 · ALN-282 · Andy Tin #1216–#1245 · trang `Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM/review_rf.html` (ngoài git)
- RF p23 (Hydro 1 lớp): NMS IoU 0,5 · gate 0,3 · giữ box ≥ 0,2, bỏ top-7 (bản đầu 1.063 / 1.063 ảnh bị cắt đúng 7 box) · box thô lưu `rf_tho.json` · 374 s GPU, 0 USD.
- Luật = ngưỡng CHUNG BANG_CHINH (nhám / cạnh tầng 1 · b* tầng 2), bỏ cổng góc trục; theo EXP-098 màu chỉ là gợi ý (đỏ đúng ~8 / 10, bỏ sót > 50 %). Trang: xoá · di chuyển · chỉnh cỡ · hoàn tác · thanh trượt điểm RF.
- Sheet BANG_CHINH_EN (62 dòng, dịch 100 %, `scripts/bang_chinh_en.py`) trong REF-018 V2 xlsx.
Hình: [figs/SC-20261113-04_REVIEW_RF/](figs/SC-20261113-04_REVIEW_RF/).

![SC-20261113-04_REVIEW_RF](figs/SC-20261113-04_REVIEW_RF/rf_luat.png)
*Cách đọc: trái = phân bố số box RF / ảnh sau khi bỏ giới hạn 7 (345 ảnh 0 box do gate 0,3); phải = số box theo màu luật scratch (gợi ý).*

<a id="sc-20261113-03"></a>
### SC-20261113-03 — **EXP-098 DONE — KHÔNG ĐẠT: luật scratch thước box trên 171 box Andy vẽ LineVue P 0,84 nhưng R (tự nhận + báo) 0,38; đổi mask → box không cứu recall (luật mask 0,50)**
**Kế hoạch:** bước 2 + 8 · ALN-284 · ALN-282 · QĐ 264 · [README EXP-098](../../../../experiments/ALN-EXP-098_20261112_LUAT_SCRATCH_THUOC_BOX/README.md)
- Ngưỡng box Hydro: nhám 2,37 · cạnh 2,25 · b* −2,11 · dài/rộng ≥ 3,02. Nền LineVue gọi nhầm < 1 %.
- Hệ quả: trên trang review, màu luật chỉ là GỢI Ý (đỏ đúng ~8 / 10, "không đỏ" vẫn có thể là scratch); không ghi ngưỡng box vào BANG_CHINH.
Hình: [figs/SC-20261113-03_EXP098/](figs/SC-20261113-03_EXP098/).

![EXP-098](figs/SC-20261113-03_EXP098/ket_qua.png)
*Cách đọc: trái = P / R tự nhận / R tự nhận + báo của 3 luật trên cùng 171 box scratch LineVue (vạch 0,90 / 0,85 / 0,70); phải = theo bộ pilot · E2 · L01 · Q4.*

<a id="sc-20261113-02"></a>
### SC-20261113-02 — **EXP-097 DONE — KHÔNG ĐẠT: chữ ký 7 lớp theo cáp tách scratch trong các vết tốt hơn (P 0,84 vs luật 1 lớp 0,58–0,71) nhưng nhầm NỀN thành lỗi 29 % → P scratch 0,61; không chuyển cáp (bỏ-1-cáp 0,25)**
**Kế hoạch:** bước 2 + 8 · ALN-280 · ALN-278 · QĐ 263 · [README EXP-097](../../../../experiments/ALN-EXP-097_20261112_CHU_KY_7_LOP_THEO_CAP/README.md)
- 959 mask Hydro đo đủ khung + 12.791 cửa sổ nền · 17 chỉ tiêu (12 bề mặt z + 5 hình) · CPU 0 USD.
- Spaced tách gần hoàn hảo (0,98); welded tự nhận đúng nhưng phần lớn vào báo người; bent quá ít vết (P 0).
- Hệ quả: chữ ký dùng SAU RF để gợi lớp, không dùng tách lỗi ↔ nền; không ghi BANG_CHINH.
Hình: [figs/SC-20261113-02_EXP097/](figs/SC-20261113-02_EXP097/).

![EXP-097](figs/SC-20261113-02_EXP097/ket_qua.png)
*Cách đọc: trái = ma trận nhầm (hàng chuyên gia, cột máy gán, cột cuối báo người); phải = P tự nhận theo lớp: cả nền (tiêu chí) · chỉ trong vết · bỏ-1-cáp.*

<a id="sc-20261113-01"></a>
### SC-20261113-01 — **EXP-099 DONE — MỘT PHẦN: SAM 3 vẽ mask từ box tốt với vết mảng (IoU 0,47–0,59), kém với scratch (IoU 0,22, mất góc > 10° ở 62 % vết)** → không dùng làm cổng góc trục LineVue
**Kế hoạch:** bước 2 + 8 · ALN-285 · QĐ 264 · [README EXP-099](../../../../experiments/ALN-EXP-099_20261112_SAM3_MASK_TU_BOX/README.md)
- 855 mask Hydro, 1.046 s GPU, 0 USD. Scratch: IoU 0,22 · precision 0,31 (SAM ăn sang sợi) · |Δ góc| 5,0° · giữ góc > 10° 38 %. Welded 0,59 · broken 0,53 · deposit 0,51 · crushed 0,47.
- Theo tiêu chí: góc SAM chỉ làm cờ báo người; trước mắt giữ luật thước box (EXP-098). Hướng tiếp (khi Andy cho): cách C lọc đường xước theo hướng.
Hình: [figs/SC-20261113-01_EXP099/](figs/SC-20261113-01_EXP099/).

![EXP-099](figs/SC-20261113-01_EXP099/ket_qua_hydro.png)
*Cách đọc: trái = IoU trung vị mask SAM ↔ mask chuyên gia theo lớp (vạch 0,50 / 0,30); phải = % vết giữ góc > 10° (xanh, cổng 0,85) và |Δ góc| trung vị (cam, cổng 5°).*

<a id="sc-20261112-30"></a>
### SC-20261112-30 — **QĐ 264: Andy duyệt README ALN-EXP-098 (luật scratch thước box) + ALN-EXP-099 (SAM 3 mask từ box)** — 2 cách thay mask LineVue chưa có
**Kế hoạch:** bước 2 + 8 · ALN-284 · ALN-285 · ALN-282 · [nguồn QĐ 264](../../source/20261112_andy_aln_qd264_duyet_exp098_exp099.md) · [EXP-098](../../../../experiments/ALN-EXP-098_20261112_LUAT_SCRATCH_THUOC_BOX/README.md) · [EXP-099](../../../../experiments/ALN-EXP-099_20261112_SAM3_MASK_TU_BOX/README.md)
- Kèm trong phiên: RF Hạng 1 vẽ nháp 1.408 ảnh LineVue (7.441 box, 669 s GPU, 0 USD) cho trang review ALN-282 · sheet BANG_CHINH_EN (bản tiếng Anh BANG_CHINH, `scripts/bang_chinh_en.py`).
- EXP-098 ĐẠT = P scratch ≥ 0,90 và R ≥ 0,85 trên box Andy vẽ LineVue (không E3); EXP-099 ĐẠT = IoU SAM ≥ 0,50 và |Δ góc| ≤ 5° trên Hydro.
Hình: [figs/SC-20261112-30_QD264/](figs/SC-20261112-30_QD264/).

![SC-20261112-30_QD264](figs/SC-20261112-30_QD264/du_lieu_lv.png)
*Cách đọc: box Andy vẽ LineVue đo được theo bộ (pilot bỏ P17 / P19 · E2 · L01 · Q4) chồng theo lớp — thước kiểm EXP-098; E3 để dành nghiệm thu.*

<a id="sc-20261112-29"></a>
### SC-20261112-29 — **QĐ 263: Andy duyệt README ALN-EXP-097 v0.1** (chữ ký 7 lớp Hydro theo cáp) → Claude chạy
**Kế hoạch:** bước 2 + 8 · ALN-280 · ALN-278 · [nguồn QĐ 263](../../source/20261112_andy_aln_qd263_duyet_exp097.md) · [README EXP-097](../../../../experiments/ALN-EXP-097_20261112_CHU_KY_7_LOP_THEO_CAP/README.md)
- Andy "duyet" (Tin #1213). Tiêu chí §4 khoá: ĐẠT = scratch P ≥ 0,90 và R (tự nhận + báo) ≥ 0,85, mọi lớp P ≥ 0,75 (kiểm theo vết trong cáp). CPU, 0 USD.
Hình: [figs/SC-20261112-29_QD263/](figs/SC-20261112-29_QD263/).

![SC-20261112-29_QD263](figs/SC-20261112-29_QD263/du_lieu.png)
*Cách đọc: số mask chuyên gia Hydro của từng lớp theo cáp C1 / C2 / C3 — dữ liệu EXP-097 (bent C1 chỉ 6 mask / 1 vết).*

<a id="sc-20261112-28"></a>
### SC-20261112-28 — **Tổng kết phiên 41:** 80 tin (#1130–#1209) · QĐ 261–262 · CA-046 / CA-047 · EXP-096 DONE (KHÔNG ĐẠT) · EXP-097 DRAFT · 0 FID · 0 tư vấn · 0 USD · 1267 test xanh (2 đỏ cũ) · **chưa commit**
**Kế hoạch:** bước 2 + 8 · ALN-278 · ALN-279 · ALN-280…282 · [ALN-SES-20261112-41](../../sessions/2026-11/ALN-SES-20261112-41.md)
- Khảo sát đủ scratch Hydro (515 box) → TẦNG 1 góc trục ≥ 10° · nhám · cạnh; 3 cáp khác màu vết (C2 trắng kiểu sơn). Thư mục `Andy1011/KHAO_SAT_DAC_TINH` 8 lớp × Hydro / LineVue + 1.408 ảnh LineVue cắt sẵn.
- QĐ 261 deposit LineVue làm lại · QĐ 262 BANG_CHINH file chính, code đọc. EXP-096: luật 1 lớp không đủ trên dữ liệu thật (nhầm crushed / broken) → EXP-097 chữ ký 7 lớp theo cáp (nhận dạng cáp 9 / 9).
Hình: [figs/SC-20261112-28_PHIEN41/](figs/SC-20261112-28_PHIEN41/).

![phân bố theo cáp](figs/SC-20261112-28_PHIEN41/phan_bo_theo_cap.png)
*Cách đọc: scratch Hydro (mask chuyên gia) theo cáp C1 / C2 / C3 — sáng / L* / nhám / b* / coh / góc trục; đường gạch = nền (z 0) hoặc ngưỡng góc 10°.*

<a id="sc-20261112-27"></a>
### SC-20261112-27 — **EXP-096 DONE — KHÔNG ĐẠT: luật scratch trên dữ liệu thật 7 lớp (Hydro bỏ-1-cáp) P 0,58–0,71 · R 0,54–0,63; nhầm chính crushed / broken**
**Kế hoạch:** bước 2 + 8 · ALN-279 · ALN-278 · [README EXP-096](../../../../experiments/ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/README.md)
- Đo chỉ trên vùng scratch (84 % / 4,9 %) đánh giá quá cao — có lớp khác thì broken 37 %, crushed 27 % bị tự nhận là scratch. Cổng dài / rộng mask ≥ 6: broken → 6 %, crushed → 19 %, P 0,71 nhưng R 0,54.
- Thang điểm: muốn P ≥ 0,90 phải đủ ~4 nhóm → gần như mọi box vào báo người.
- Hướng tiếp: xét 7 lớp CÙNG LÚC theo chữ ký từng lớp (làm cùng khảo sát các lớp còn lại). BANG_CHINH: dòng QUYẾT + dài/rộng ≥ 6 chờ ghi (file đang mở trong Excel).
Hình: [figs/SC-20261112-27_EXP096/](figs/SC-20261112-27_EXP096/).

![EXP-096](figs/SC-20261112-27_EXP096/ket_qua.png)
*Cách đọc: trái = P tự nhận / R (tự nhận + báo) trung bình 3 lần bỏ-1-cáp, vạch đỏ 0,90 / cam 0,85 = mục tiêu; giữa / phải = % box lớp khác bị tự nhận là scratch (dài/rộng ≥ 2 · ≥ 6).*

<a id="sc-20261112-26"></a>
### SC-20261112-26 — **QĐ 262: bảng đặc tính = 1 file chính (REF-018 V2 xlsx, sheet BANG_CHINH: Hydro · LineVue · Chuẩn chung · Tầng), code đọc file này** · đo LineVue cùng thước: mask pixel KHÔNG ĐẠT (precision 0,15) → so trên box 2 nguồn
**Kế hoạch:** bước 2 + 8 · ALN-278 / ALN-279 · [nguồn QĐ 262](../../source/20261112_andy_aln_qd262_bang_chinh_va_do_cung_thuoc.md) · [REF-018 V2](../../references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx)
- BANG_CHINH 60 dòng (scratch 11 từ khảo sát đủ + 8 lớp khác từ yaml chờ khảo sát) · LICH_SU · `src/autoline/tieu_chuan.py` + `tests/test_bang_chinh.py` · sinh lại phụ lục giữ BANG_CHINH.
- Mask pixel lệch nền trên 142 box Hydro: IoU trung vị 0,04, precision 0,15 (bắt rãnh sợi) → KHÔNG dùng làm thước. Cùng thước = box: nhám / cạnh cùng chiều (Hydro AUC 0,73 / 0,71 · LineVue 0,88 / 0,88), sáng NGƯỢC chiều.
- Scratch chung: TẦNG 1 góc trục ≥ 10° (Hydro; LineVue chưa đo tin cậy) + nhám / cạnh (z chung 2,63 / 2,55) · TẦNG 2 b* ↓ (z −2,84) · sáng riêng Hydro · L* p10 riêng LineVue.
Hình: [figs/SC-20261112-26_QD262/](figs/SC-20261112-26_QD262/).

![AUC theo cáp](figs/SC-20261112-26_QD262/tk_auc_mu_theo_cap.png)
*Cách đọc: AUC vết ↔ nền từng chỉ tiêu theo cáp C1 / C2 / C3 (scratch Hydro, mask chuyên gia); vạch đỏ 0,80 = tầng 1, cam 0,70 = tầng 2.*

<a id="sc-20261112-25"></a>
### SC-20261112-25 — **QĐ 261: khảo sát deposit LineVue cũ (phiên 34 + EXP-094) KHÔNG DÙNG, làm lại; xoá Andy1011/Deposit** · quy hoạch Andy1011/KHAO_SAT_DAC_TINH (8 lớp × Hydro / LineVue + 1.408 ảnh LineVue chưa phân nhóm)
**Kế hoạch:** bước 2 + 8 · ALN-278 · [nguồn QĐ 261](../../source/20261112_andy_aln_qd261_khao_sat_deposit_lv_lam_lai.md)
- Bộ Andy1011/Deposit (354 ảnh, Andy chọn từ gốc, lẫn lỗi khác): vùng đo cũ là cả ảnh (phiên 34, KHÔNG ĐẠT) hoặc cửa sổ quanh điểm (EXP-094 v0.4, MỘT PHẦN, nhiễu rãnh) — không cắt đúng vết → không dùng. 354 tệp trùng sha data/raw → xoá, danh sách giữ.
- Bộ mới: Andy tự chọn từ `00_LINEVUE_CHUA_PHAN_NHOM/` (1.408 ảnh không trùng, cắt dải cáp, tên track). Bảng deposit: số EXP-094 đánh "KHÔNG DÙNG".
- Thư mục khảo sát: `Andy1011/KHAO_SAT_DAC_TINH/` — 01–08 lớp × HYDRO / LINEVUE (ảnh cắt + chi_muc) · LineVue box trùng A1 / A3 gộp (scratch 335 box → 244 vết).
Hình: [figs/SC-20261112-25_QD261/](figs/SC-20261112-25_QD261/).

![LineVue cắt sẵn chờ Andy phân nhóm](figs/SC-20261112-25_QD261/lv_cat_san_mau.png)
*Cách đọc: 6 ảnh mẫu (ngẫu nhiên) trong 1.408 ảnh LineVue không trùng, đã cắt dải cáp, tên track `LV<stt>_<video>_f<khung>` — Andy chọn deposit (và lớp khác) từ bộ này.*

<a id="sc-20261112-24"></a>
### SC-20261112-24 — **Khảo sát đủ scratch Hydro (515 box · 24 vết · 142 mask) → kết luận thống kê + TẦNG 1 / TẦNG 2 → ghi bảng đặc tính kỹ thuật (T2-K1, CHỜ ANDY REVIEW)**
**Kế hoạch:** bước 2 + 8 · ALN-278 / ALN-279 · [ket_luan_thong_ke.md](../KHAO_SAT_SCRATCH_HYDRO/ket_luan_thong_ke.md) · [scratch_hydro.xlsx](../KHAO_SAT_SCRATCH_HYDRO/scratch_hydro.xlsx)
- TẦNG 1 (AUC ≥ 0,80 cả 3 cáp, cùng chiều): góc trục vết ≥ 10° (AUC 0,97 ↔ bent + spaced) · nhám (0,89) · cạnh (0,89). TẦNG 2: tỉ lệ sáng (0,92, yếu C1) · L* p90 · L* tb · hướng vân · b*. LOẠI: coh (đổi chiều C2 ↔ C3) · tỉ lệ tối.
- Luật ≥ 2 / 5 dấu hiệu: bắt 84 % box · 91 % vết · báo nhầm cáp lành 4,9 %. 3 cáp: C1 sạch (vết nhám) · C2 tối sần (vết trắng kiểu sơn) · C3 sáng (vết sáng vừa, góc lớn).
- Giới hạn: đo trên mask chuyên gia; chưa kiểm cáp mới / vùng máy tạo (ALN-279 cổng 1–3). Không đổi B0 / Stage 1.

Hình: [figs/SC-20261112-24_KHAO_SAT_SCRATCH/](figs/SC-20261112-24_KHAO_SAT_SCRATCH/).

![phân bố](figs/SC-20261112-24_KHAO_SAT_SCRATCH/tk_phan_bo_vet_nen.png)
*Cách đọc: xám = nền cáp lành, đỏ = vết scratch (mask chuyên gia), nét đứt = phân bố chuẩn cùng μ σ, vạch xanh = ngưỡng p95 nền.*

<a id="sc-20261112-23"></a>
### SC-20261112-23 — **CA-047: EXP-095 phân tích 6 lớp Hydro trước khi gom ảnh + Andy review → làm lại theo quy trình Andy (ALN-278)** · gom xong scratch Hydro: 24 vết · 515 box · 419 ảnh · 142 mask
**Kế hoạch:** bước 2 + 8 · ALN-278 · `scripts/gom_lop_hydro.py` · Andy Tin #1142
- Quy trình Andy (Tin #1116 / #1122 / #1142): từng lớp gom TOÀN BỘ ảnh → Andy review → Claude phân tích → cùng xem từng hình → bảng đặc trưng; Hydro xong → LineVue.
- EXP-095 đo mỗi vết ≤ 4 khung (scratch 100 / 515 box), Andy chưa xem ảnh → kết quả 6 lớp (trừ deposit) coi là SƠ BỘ.
- Scratch Hydro: `Andy1011/cABLEhYDRO/SCRATCH_HYDRO/` (ảnh gốc + chi_muc csv, 1,12 GB, chép không di chuyển) · `SCRATCH_HYDRO_THEO_VET/` (24 tấm + tấm tổng đánh số). Chờ Andy review. *(Sau: Tin #1186 thay bằng `Andy1011/KHAO_SAT_DAC_TINH/01_scratch/HYDRO/`, 2 thư mục trên đã xoá.)*
Hình: [figs/SC-20261112-23_SCRATCH_HYDRO/](figs/SC-20261112-23_SCRATCH_HYDRO/).

![phân bố theo cáp](figs/SC-20261112-23_SCRATCH_HYDRO/phan_bo_theo_cap.png)
*Cách đọc: mỗi điểm = 1 box scratch Hydro có mask chuyên gia, theo cáp C1 / C2 / C3; đường gạch = nền (z 0) hoặc ngưỡng góc 10°.*

<a id="sc-20261112-22"></a>
### SC-20261112-22 — **CA-046: ngưỡng z nhám scratch ghi sai "0,4 / 1,7" → đúng 0,47 / 1,03** · tranh luận T15–T17 (ngưỡng nhiều nguồn, chỉ tiêu chung theo khoảng)
**Kế hoạch:** bước 2 + 8 · ALN-276 / ALN-277 · [README EXP-095 §6](../../../../experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) · [RPT-038 §9b T15–T17](../../reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md)
- README §6 viết tay "0,4 Hydro vs 1,7 LineVue"; `thong_ke.json` / `tieu_chuan_ky_thuat.yaml` dòng 469 = 0,47 / 1,03. Claude dẫn số sai cho Andy 2 lượt (Tin #1134 / #1136). Đã sửa README §6 + T16.
- T15–T17: tự động cần ngưỡng (Andy đúng); 0,90 / 0,56 là AUC không phải ngưỡng; ngưỡng theo dự án (`project_id`); chỉ tiêu chung cùng chiều: scratch nhám / cạnh · b* ↓ · L* p10 ↓, deposit coh ↓ · L* ↓ · viền ↑ → đề xuất 3 khoảng + đếm chỉ tiêu vượt (chưa đo, chờ Andy).
- Không đổi B0 / bảng v2 / ngưỡng vận hành.
Hình: [figs/SC-20261112-22_CA046/](figs/SC-20261112-22_CA046/).

![AUC 8 lớp](figs/SC-20261112-22_CA046/ban_do_auc_8_lop.png)
*Cách đọc: AUC vết ↔ nền từng chỉ tiêu × lớp × nguồn (EXP-095); cột long scratch Hydro (24) / LineVue (332) là nơi CA-046 dẫn số ngưỡng nhám.*

<a id="sc-20261112-21"></a>
### SC-20261112-21 — **Tổng kết phiên 40:** 17 tin (#1112–#1128) · QĐ 258–260 · EXP-095 DONE (8 / 8 RIÊNG NGUỒN) · 0 FID · 0 tư vấn · 0 CA · 0 USD · 1263 test xanh (2 đỏ cũ do `Andy1011/`) · **chưa commit**
**Kế hoạch:** bước 2 + 8 · [ALN-SES-20261112-40](../../sessions/2026-11/ALN-SES-20261112-40.md) · [README EXP-095](../../../../experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md)
- Deposit LineVue 6 dạng vào bảng (QĐ 258) · deposit Hydro gom 39 vết cho Andy quan sát.
- Chủ trương QĐ 259: bảng thông số kỹ thuật bao hàm mọi lớp cho khách mới ít ảnh → EXP-095: chữ ký mỗi lớp rõ trong nguồn, chưa có ngưỡng dùng chung → việc kế hiệu chỉnh vài ảnh (ALN-277).
- Treo: ALN-276 (Andy review bảng v2 + 4 câu) · ALN-272 / 273 / 268.
Hình: [figs/SC-20261112-21_PHIEN40/](figs/SC-20261112-21_PHIEN40/).

![deposit Hydro ↔ LineVue](figs/SC-20261112-21_PHIEN40/lop_deposit.png)
*Cách đọc: z so nền cùng video; đỏ / xám = vết / nền Hydro, xanh / xám nhạt = vết / nền LineVue — coh (đồng hướng vân) thấp hơn nền ở cả 2 nguồn (chỉ tiêu gần tổng quát nhất); màu C\* chỉ Hydro (sơn / keo).*

<a id="sc-20261112-20"></a>
### SC-20261112-20 — **QĐ 260 · EXP-095 DONE — đặc trưng tổng quát 8 lớp: RIÊNG NGUỒN 8 / 8, 0 TỔNG QUÁT** (665 vết: Hydro 236 · LineVue 429; CPU 0 USD)
**Kế hoạch:** bước 2 + 8 · ALN-274 / ALN-275 · [README EXP-095 v1.0 §5 / §6](../../../../experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) · [nguồn QĐ 260](../../source/20261112_andy_aln_qd260_duyet_exp095.md)
- Mỗi lớp có chữ ký mạnh trong nguồn của nó (AUC 0,85–1,00): spaced / bent dải tối dọc sợi · broken lệch hướng 0,96 · welded coh thấp 0,99 · crushed mảnh sáng 0,92 · deposit Hydro màu 0,87 · scratch / abrasion LineVue cạnh + nhám 0,93–0,95.
- Kiểm chéo (deposit, scratch): cùng chiều nhưng ngưỡng z không chuyển được (deposit coh BA 0,77 / 0,72 — sát) → khách mới cần hiệu chỉnh ngưỡng bằng vài ảnh.
- Đặc tính cáp: Hydro sợi 35 px · C* nền 2–4; LineVue sợi 55–70 px · C* 7–11; Hydro cable 2 vân rối (coh 0,6).
- Bảng thông số v2: nhóm "6 Tổng quát (z)" 17 chỉ tiêu + T2-Z1 + dòng EXP-095 mỗi lớp — CHỜ ANDY REVIEW. Không đổi B0.
Hình: [figs/SC-20261112-20_EXP095/](figs/SC-20261112-20_EXP095/).

![AUC 8 lớp](figs/SC-20261112-20_EXP095/ban_do_auc_8_lop.png)
*Cách đọc: hàng = chỉ tiêu (dạng z so nền cùng video), cột = lớp × nguồn; ô vàng / xanh lá ≥ 0,80 = tách vết ↔ nền tốt; dấu +/− = vết cao / thấp hơn nền.*

<a id="sc-20261112-19"></a>
### SC-20261112-19 — **QĐ 259: chủ trương đặc trưng TỔNG QUÁT mọi lớp cho khách mới ít ảnh** · deposit Hydro gom theo vết (39) · EXP-095 v0.1 DRAFT (phiên 40, Tin #1116–#1122)
**Kế hoạch:** bước 2 + 8 · ALN-274 (EXP-095 deposit Hydro, chờ duyệt) · ALN-275 (7 lớp còn lại) · [nguồn QĐ 259](../../source/20261112_andy_aln_qd259_dac_trung_tong_quat_moi_lop.md) · [README EXP-095](../../../../experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md)
- Mục đích: dữ liệu mới (khác Hydro / LineVue, vài ảnh) → AutoLine hiểu đặc tính cáp + gán nhãn ngay → bảng thông số kỹ thuật bao hàm, chỉ tiêu tương đối nền cáp.
- Deposit Hydro: 39 vết / 610 box / 542 khung (light 27 · important 12) gom ở `Andy1011/cABLEhYDRO/DEPOSIT_HYDRO_THEO_VET/`; 36 / 39 vết có mask pixel (seg). Andy nhận xét: Hydro sạch hơn LineVue, nhiều đường kính / vật liệu; nhóm keo / cháy / cạ chờ kiểm số.
Hình: [figs/SC-20261112-19_DEPOSIT_HYDRO/](figs/SC-20261112-19_DEPOSIT_HYDRO/).

![39 vết deposit Hydro](figs/SC-20261112-19_DEPOSIT_HYDRO/tong_39_vet.png)
*Cách đọc: số vàng = thứ tự vết (Andy gọi số theo tấm này); khung đỏ vẽ lùi ra ngoài vết — Hydro: keo / sơn đen · xám · trắng · vàng, cháy đen, vệt cạ dọc sợi.*

<a id="sc-20261111-11"></a>
### SC-20261111-11 — **QĐ 258: 6 dạng deposit LineVue (Andy) vào bảng tiêu chuẩn kỹ thuật** (phiên 40, Tin #1113–#1115)
**Kế hoạch:** bước 8 · ALN-272 / ALN-273 · [nguồn QĐ 258](../../source/20261111_andy_aln_qd258_nhan_xet_deposit_lv_5_diem.md) · `configs/tieu_chuan_ky_thuat.yaml` (bang_loi deposit · T2-D3)
- 6 dạng: (a) bụi khe giữa 2 sợi lâu ngày → overheat · (b) phồng rộp mảng to dọc đường xoắn · (c) cạ dây dẫn: đen bám + cạ sáng → dễ lẫn crushed / abrasion · (d) chảy TRÀN mặt cáp (LV) ≠ chảy ĐỨT sợi (Hydro = welded, QĐ 220) · (e) băng keo sửa tạm: chảy đỏ / vết keo · (f) sủi bọt từ trong, mặt bột, lủng lỗ.
- T2-D3 khe bụi thu hẹp: chỉ "không box" khi mảnh, đều, không lan, không đổi màu (chờ Andy chốt). Không đổi ngưỡng số / B0.
Hình: [figs/SC-20261111-11_QD258/](figs/SC-20261111-11_QD258/).

![khung 106 đã / đang / sẽ](figs/SC-20261111-11_QD258/minh_chung_khung106.png)
*Cách đọc: cùng một ảnh LineVue có 3 bậc deposit (1 đã phồng rộp · 2 đang · 3 sẽ) — nền định nghĩa giai đoạn mà QĐ 258 bổ sung 6 dạng.*

<a id="sc-20261112-18"></a>
### SC-20261112-18 — **Tổng kết phiên 39:** 116 tin (#1001–#1110) · QĐ 252–257 · CA-045 · EXP-094 (v0.2 KHÔNG ĐẠT · v0.4 MỘT PHẦN) · 0 tư vấn (2 lượt tra web) · GPT ≈ 0,008 USD · 1263 test xanh (2 đỏ do `Andy1011/`) · **chưa commit**
**Kế hoạch:** bước 8 · [ALN-SES-20261112-39](../../sessions/2026-11/ALN-SES-20261112-39.md) · [RPT-043](../../reports/ALN-RPT-043_20261112_KE_HOACH_TONG_THE_PHIEN39/README.md) · [RPT-038 v1.5 §9b–9d](../../reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md)
- RF thô thấy đủ vết, luật Hạng 1 làm mất (Q23 · Q04 · 420andy: RF thô R 0,75–1,0 vs Hạng 1 F1 0,20) → QĐ 252 / 253 chọn vùng thay điểm.
- Bảng tiêu chuẩn: chẩn đoán đúng 7 / 9 vùng 420andy; thêm T2-G14 (QĐ 254); bảng v2 theo lớp (11 sheet).
- Deposit LineVue: 431 điểm Andy (task 61) · định nghĩa theo giai đoạn + 20 minh chứng (QĐ 256) · v0.4 đặc trưng L* p10 + coh.
- Treo: ALN-272 (8 câu) · ALN-273 (v0.5 thang mức theo bậc) · ALN-268 Hạng 1.
Hình: [figs/SC-20261112-18_PHIEN39/](figs/SC-20261112-18_PHIEN39/).

![420andy chấm 4 nguồn](figs/SC-20261112-18_PHIEN39/a420_cham.png)
*Cách đọc: trắng = đáp án Andy; cam Claude mù · tím GPT · vàng RF thô · xanh Hạng 1 — RF thô bắt đủ vết, Hạng 1 sau luật mất 3 / 4.*
<a id="sc-20261112-17"></a>
### SC-20261112-17 — **QĐ 256 / 257 · EXP-094 v0.4 khảo sát toàn bộ deposit LineVue: MỘT PHẦN** (411 cửa sổ quanh điểm Andy ↔ 1.344 nền cùng ảnh, 112 ảnh, 0 USD)
**Kế hoạch:** bước 8 · ALN-271 · [README EXP-094 §3d / §5b](../../../../experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV/README.md) · [QĐ 256](../../source/20261112_andy_aln_qd256_deposit_lv_giai_doan.md) · [QĐ 257](../../source/20261112_andy_aln_qd257_khao_sat_toan_bo_deposit.md)
- QĐ 256: Andy định nghĩa deposit LineVue theo giai đoạn (vệt dơ dọc rãnh → rãnh nở / phồng rộp → nâu → cháy) + 6 minh chứng; dạng khác: bụi đen bám rãnh giữ ẩm → nguy cơ cháy (đụng T2-D3).
- v0.4: 2 chỉ tiêu đạt "đặc trưng" — **chỗ tối nhất L* p10** (−32 vs −20, AUC 0,76, nhất quán 81 %) · **coh** (0,93 vs 0,94, AUC 0,74, 83 %); **màu nâu không đo được** (AUC ≈ 0,55); sần / phồng yếu. Nhiễu chưa loại: điểm Andy sát rãnh / mép → cần đối chứng cùng khoảng cách tới rãnh.

Hình: [figs/SC-20261112-17_EXP094_V04/](figs/SC-20261112-17_EXP094_V04/).

![v0.4](figs/SC-20261112-17_EXP094_V04/khao_sat_v04.png)
*Cách đọc: mỗi ô một chỉ tiêu, xếp theo AUC; nâu = cửa sổ quanh điểm Andy, xám = nền cùng ảnh.*

![khung 106 — 3 bậc](figs/SC-20261112-17_EXP094_V04/andy_minh_chung_5_khung106_da_dang_se.png)
*Cách đọc: Andy khoanh 1 = đã phồng rộp · 2 = đang · 3 = sẽ (QĐ 256).*
<a id="sc-20261112-16"></a>
### SC-20261112-16 — **QĐ 255 · EXP-094 DONE — KHÔNG: bản đồ đặc trưng deposit LineVue từ 431 điểm Andy** (CVAT task 61, 112 ảnh, 0 USD)
**Kế hoạch:** bước 8 · ALN-271 · [README EXP-094 v1.0](../../../../experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV/README.md) · [QĐ 255](../../source/20261112_andy_aln_qd255_duyet_exp094.md)
- 431 điểm → 385 vùng: **mảng 98** (trung vị 1,5 × 3,0 sợi, 0,42 sợi², ΔL* −30) · **chấm 84** (0,2 × 0,5 sợi, 0,027 sợi²) · **mờ 203 (53 %)** — không có vết tối rõ ≥ 0,30 quanh điểm.
- AUC tập kiểm deposit ↔ 588 vết tối Andy không chấm: cao nhất 0,63 → **KHÔNG** (luật khoá trước). Chấm deposit ≈ chấm tối khác (mọi chỉ tiêu ≤ 0,59) → cặp deposit ↔ mốc vẫn chưa tách. Mảng tách bằng cỡ (mô tả).
- **QĐ 256 (Tin #1087):** Andy định nghĩa deposit LineVue theo giai đoạn — mảng / vệt to DỌC CÁP, chưa cháy đen; dơ đen → phồng rộp → nâu → overheat cháy đứt dây; nhiều vệt tưởng dơ là deposit đang hình thành (minh chứng: [ảnh khung 111](../../../../experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV/figs/andy_minh_chung_deposit_doc_cap.png)). Xung đột T2-D3 (khe bụi không box). v0.3 tấm kiểm: đo pixel v3 + bỏ vạch khe xoá đúng các vệt này.
- Hướng: Andy nói chỉ tiêu mắt dùng cho chấm / điểm mờ · tạm chỉ đưa mảng to vào luật máy · sửa đo nền cho mảng lớn.

Hình: [figs/SC-20261112-16_EXP094/](figs/SC-20261112-16_EXP094/).

![bản đồ deposit](figs/SC-20261112-16_EXP094/ban_do_deposit.png)
*Cách đọc: hộp = p25–p75, gạch = trung vị; nâu = deposit mảng, đỏ = deposit chấm, xám = vết tối Andy không chấm (v0.2 — cách đọc điểm sau đó được sửa).*
<a id="sc-20261112-15"></a>
### SC-20261112-15 — **Phiên 39: QĐ 252 ghi nhận RF "thấy" vết vượt mong đợi — bài toán còn lại là lớp nào + ngưỡng nào** · kế hoạch tổng thể [ALN-RPT-043](../../reports/ALN-RPT-043_20261112_KE_HOACH_TONG_THE_PHIEN39/README.md) v0.1 DRAFT · nhật ký tranh luận RPT-038 §9b T1…T6 · máy cấp số tin (#1001…)
**Kế hoạch:** bước 8 · ô 5 · nguồn: [QĐ 252](../../source/20261112_andy_aln_qd252_rf_detect_du_van_de_lop_nguong.md)
- QĐ 252 (Tin #1005): RF thô trúng 96–98 % vết đáp án pilot / Q4 @0,3 (EXP-092 f, ~100 box / ảnh) · vết < 20 px 7 / 9 (EXP-025) · GPT / Claude nhìn ảnh kém hơn nhiều → việc chính chuyển sang tách lớp + ngưỡng lỗi đo trên box / mask máy. Giới hạn: "toàn bộ" = vết trong đáp án đã vẽ.
- Đề xuất chờ Andy: ALN-268 (Hạng 1) · ALN-269 (RPT-043) · ALN-270 (tạo box từ vùng mask theo V2 / V8).
- **QĐ 253 (Tin #1017):** "chọn box theo vùng thay vì theo điểm RF" — cần khảo sát (ALN-270). Minh hoạ 2 ảnh vùng dày đặc (dự đoán đã lưu, 0 USD): **Q23** RF thô 115 box trúng 5 / 5 vết → Hạng 1 còn 1 box trúng 2 / 5 · GPT 7 box 0 / 5; **Q04** RF thô ≥ 0,1 27 box 2 / 3 (tâm 3 / 3) → Hạng 1 6 box 0 / 3 (box đúng IoU 0,69 / 0,70 xếp hạng điểm 16 / 25 bị top-7 bỏ) · GPT 1 / 3 · Claude 2 / 3 (không mù hoàn toàn). Hình: [figs/SC-20261112-15_Q23/](figs/SC-20261112-15_Q23/).

![Q23](figs/SC-20261112-15_Q23/q23_gpt.png)
![Q04](figs/SC-20261112-15_Q23/q04_so_3_nguon.png)
- **CA-045 (Tin #1019):** Andy yêu cầu chọn ảnh sạch để so Claude / GPT / RF; Claude chọn F100 (Q04) dù đã đọc toạ độ box F100 trong `chi_muc.csv` → kết quả Claude 2 / 3 trên Q04 bị nhiễm đáp án, không dùng. Khắc phục: Andy tự chọn ảnh (Tin #1020); Claude chỉ nhận ảnh trơn, ghi box vào tệp trước khi chấm.
- **Ảnh Andy chọn 420andy.jpg** (= LineVue inspection_19 …000420, ngoài pilot / Q4 / E3; Tin #1021–#1024): Claude ghi 7 box trước · RF máy (0 USD) 128 box thô, mọi vùng Claude đều có box RF · Hạng 1 6 box, sót C4 / C7 / nửa dưới C5 · GPT 1 lượt (Andy cho, ≈ 0,008 USD) 6 box. Chưa có đáp án → Andy phán. Hình: [a420_so_3_nguon.png](figs/SC-20261112-15_Q23/a420_so_3_nguon.png).
- **420andy chấm theo đáp án Andy** (T1 / T2 / T3 scratch + U1 abrasion nhẹ; U2 / U3 không lỗi — Tin #1033–#1040), 1 ảnh, 1 lớp @IoU 0,3: Claude lần 1 (mù) P 0,43 · R 0,75 · F1 0,55 · GPT 0,33 · 0,50 · 0,40 · RF thô ≥ 0,1 0,24 · **1,00** · 0,38 · **Hạng 1 0,17 · 0,25 · 0,20**. Đo pixel v3 + bảng tiêu chuẩn tự chẩn đoán đúng U1 (T2-S1 abrasion) / U3 (bóng tự nhiên) / U2 (T2-B1 sát ngưỡng); chưa bắt vết sáng T2 (ALN-228). Hình: [a420_cham.png](figs/SC-20261112-15_Q23/a420_cham.png).
- **QĐ 254 (Tin #1050):** thêm tiêu chuẩn **T2-G14 crushed mép** (viền cáp lõm ≥ X px trên đoạn ≥ Y sợi, áp trước T2-S15; TẠM, X / Y ở ALN-225). Căn cứ: 420andy V1-8 (Andy crushed) bị bảng cũ coi là bóng mép; viền lõm 8 px tại y 840. Hình: [a420_v8_zoom.png](figs/SC-20261112-15_Q23/a420_v8_zoom.png).
- Tranh luận: Andy đúng ở T2 (giữ luật 0,5 sợi) · T3 (bỏ chữ cờ) · T6 (xử lý trước khi tạo box); Claude rút T4 (vẽ mù trái QĐ 191 / 192).
<a id="sc-20261112-14"></a>
### SC-20261112-14 — **Phiên 38: báo cáo ý chính meeting [ALN-RPT-042](../../reports/ALN-RPT-042_20261112_MEETING_Y_CHINH/README.md) v0.3 (EN + Word)** — 7 tin · 0 QĐ · 0 CA · 0 tư vấn · 1258 test xanh (2 đỏ do `Andy1011/`) · chưa commit
**Kế hoạch:** bước 8 · ô 5 · [ALN-SES-20261112-38](../../sessions/2026-11/ALN-SES-20261112-38.md) · nguồn số: [RPT-041](../../reports/ALN-RPT-041_20261112_SO_SANH_TOT_NHAT/README.md) · [RPT-019](../../reports/ALN-RPT-019_20261104_MEETING_JAMES/README.md)
- Ý 1: tốt nhất 4/11 → hôm nay (Q4): box xấu 133 → 56 (−58 %) · xoá / ảnh 3,86 → 1,44 · thao tác 4,87 → 2,59 · P 0,16 → 0,27. Có được nhờ luật sau model, không nhờ model mới.
- Ý 2: P còn 0,27 vì vết lạ / chấm đen chưa định nghĩa, vùng xước dày đặc, mép cáp / khe, và đáp án vẽ thiếu ~22 %. Kế hoạch: luật box vùng dày đặc (ALN-243).
- Ý 3: Hydro ↔ LineVue khác bề mặt, chấm đen (nâu / đen), số vết tối / khung (67 / 20) và mật độ xước (0,14 / 1,6–2,0 / sợi²) → ngưỡng phải đặt riêng từng bộ.
- Vẽ tay 1,83 = 55 vết / 30 ảnh. Nháp lợi hơn vẽ tay khi vẽ 1 box tốn hơn khoảng 1,7 lần xoá 1 box (chưa đo).
Hình: [figs/SC-20261112-14_RPT042/](figs/SC-20261112-14_RPT042/).

![chỉ số](figs/SC-20261112-14_RPT042/f1_chi_so.png)
*Cách đọc: cam = tốt nhất 4/11, xanh = tốt nhất hôm nay; cùng 30 ảnh Q4, cùng cách chấm; cột cao hơn = tốt hơn.*

![công người](figs/SC-20261112-14_RPT042/f2_cong.png)
*Cách đọc: thanh trái = số thao tác người / ảnh (cam sửa · đỏ xoá · xanh vẽ); thanh dưới = vẽ tay từ đầu 1,83.*
<a id="sc-20261112-13"></a>
### SC-20261112-13 — **Tổng kết phiên 37:** 43 tin · QĐ 240–251 · 12 thí nghiệm EXP-082…093 · 0 tư vấn · 0 CA · 1258 test xanh (2 đỏ do `Andy1011/`) · **chưa commit** — Hạng 1 (B3 chỉ RF) tốt nhất: Q4 P 0,16 → 0,27 · F1 0,23 → 0,32 · thao tác 4,19 → 2,59 / ảnh
**Kế hoạch:** bước 8 · ô 5 · [ALN-SES-20261112-37](../../sessions/2026-11/ALN-SES-20261112-37.md) · [ALN-RPT-041](../../reports/ALN-RPT-041_20261112_SO_SANH_TOT_NHAT/README.md) · [ALN-RPT-039](../../reports/ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md)
Tốt nhất 4/11 (RF một mình, chấm lại cùng thước) ↔ hôm nay: P 0,16 → 0,27 · R 0,45 → 0,38 · F1 0,23 → 0,32 · box / ảnh 5,3 → 2,6. Hydro chưa cải thiện. Chờ Andy: QĐ đổi Stage 1 sang Hạng 1 · nghiệm thu E3 · commit / push.
Hình: [figs/SC-20261112-13_PHIEN37/](figs/SC-20261112-13_PHIEN37/).

![so sánh](figs/SC-20261112-13_PHIEN37/chi_so.png)
<a id="sc-20261112-12"></a>
### SC-20261112-12 — **QĐ 251 · EXP-093: cùng bộ luật cho chỉ GPT · chỉ RF · GPT + RF, Claude duyệt từng box độc lập** — KHÔNG ĐẠT: Claude duyệt làm giảm F1 @0,3 cả 3 nguồn (chỉ RF 0,27 → 0,08 · GPT ∪ RF 0,21 → 0,07); luật 8 gạch nhầm 4 / 5 box trúng (vết trên sợi tối); 5 ảnh Q4 mới / 11 vết (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-267 · [EXP-093](../../../../experiments/ALN-EXP-093_20261112_CUNG_BO_LUAT_GPT_RF/README.md) · [nguồn QĐ 251](../../source/20261112_andy_aln_qd251_cung_bo_luat_gpt_rf.md)
Andy chỉ ra EXP-090 / 091 đổi bộ luật → làm lại với 10 luật gốc như EXP-088 / 089. Claude duyệt: 2 lô tốt (088 / 089), 2 lô xấu (090 / 093) → không ổn định; đề xuất dừng, dùng B3 chỉ RF.
Hình: [figs/SC-20261112-12_EXP093/](figs/SC-20261112-12_EXP093/).

![so sánh](figs/SC-20261112-12_EXP093/so_sanh.png)
<a id="sc-20261112-11"></a>
### SC-20261112-11 — **QĐ 250 · EXP-092: gỡ chặn hậu xử lý nháp + RPT-038 §9 phân tích** — RF thô thấy 96–98 % vết; gỡ chặn FN giảm mạnh nhưng FP tăng nhanh hơn (gỡ 4 chặn ~100 box / ảnh); **B3 (NMS + U2 IoU thay IoMin)** F1 pilot 0,41 → 0,44 · Q4 0,23 → 0,30; **B3 chỉ RF** thao tác −27 % / −38 % (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-266 · [EXP-092](../../../../experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/README.md) · [RPT-038 §9](../../reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) · [nguồn QĐ 250](../../source/20261112_andy_aln_qd250_go_chan_hau_xu_ly.md)
Andy hỏi vì sao tích hợp chưa tốt → nguyên nhân chính: hậu xử lý B0 làm mất 43–60 % vết đã thấy (EXP-046A) + thước thiếu 22 % (EXP-045) + lô 5 ảnh quá nhỏ. Làm song song: fork agent viết RPT-038 §9 + Word v1.2. Đổi stage1_nhap.yaml cần QĐ riêng.
Hình: [figs/SC-20261112-11_QD250_EXP092/](figs/SC-20261112-11_QD250_EXP092/).

![so sánh](figs/SC-20261112-11_QD250_EXP092/so_sanh.png)
<a id="sc-20261112-10"></a>
### SC-20261112-10 — **QĐ 249 · EXP-091 Hydro: GPT + RF tìm box, Claude áp bộ luật duyệt** — KHÔNG ĐẠT: F1 @IoU 0,5 = B0 (0,13); @0,3 0,13 → 0,27; Claude giữ 4 box rác ở cáp mòn nặng (C03); RF gần như không ra box trên Hydro sau gate 0,3; 5 khung / 6 vết (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-265 · [EXP-091](../../../../experiments/ALN-EXP-091_20261112_GPT_RF_CLAUDE_HYDRO/README.md) · [nguồn QĐ 249](../../source/20261112_andy_aln_qd249_gpt_rf_claude_hydro.md)
GPT Hydro dùng lại EXP-019 (không gọi mới). ⚠️ RF có thể đã học Hydro. Bề mặt Hydro nhiều vết thật chuyên gia không ghi → "vết thấy rõ → giữ" không đủ.
Hình: [figs/SC-20261112-10_EXP091/](figs/SC-20261112-10_EXP091/).

![so sánh](figs/SC-20261112-10_EXP091/so_sanh.png)
<a id="sc-20261112-09"></a>
### SC-20261112-09 — **QĐ 248 · EXP-090: cùng lúc GPT + RF tìm box, Claude áp bộ luật duyệt** — KHÔNG ĐẠT trên lô này: F1 @0,3 GPT + RF + Claude 0,17 < B0 0,21 (> chỉ RF 0,12), thao tác 3,8 / ảnh thấp nhất; Claude gạch nhầm 2 box GPT to trúng vết (luật 9 box sát, chọn box khi trùng) (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-264 · [EXP-090](../../../../experiments/ALN-EXP-090_20261112_GPT_RF_CLAUDE_CUNG_LUC/README.md) · [nguồn QĐ 248](../../source/20261112_andy_aln_qd248_gpt_rf_claude_cung_luc.md)
3 lô 5 ảnh (EXP-088 / 089 / 090) cho kết quả khác nhau → cần một lô lớn chấm chung 4 cách. Bài học: khi trùng giữ box to hơn, bỏ luật 9.
Hình: [figs/SC-20261112-09_EXP090/](figs/SC-20261112-09_EXP090/).

![so sánh](figs/SC-20261112-09_EXP090/so_sanh.png)
<a id="sc-20261112-08"></a>
### SC-20261112-08 — **QĐ 247 · EXP-089: Claude dùng bộ luật duyệt từng box nháp CHỈ RF (giữ / gạch)** — ĐẠT (tín hiệu): gạch 11 box, 9 rác; FP 22 → 12 (−45 %); P 0,31 → 0,43; F1 0,39 → 0,44; thao tác 5,4 → 3,6 / ảnh; mất 1 / 10 TP; 5 ảnh Q4 / 32 box / 20 vết, seed 0 (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-263 · [EXP-089](../../../../experiments/ALN-EXP-089_20261112_CLAUDE_DUYET_BOX_RF/README.md) · [nguồn QĐ 247](../../source/20261112_andy_aln_qd247_claude_duyet_box_rf.md)
Chỉ RF + Claude duyệt = tổ hợp tốt nhất trên 5 ảnh này. Box rác còn giữ đều mức tin "thấp" (phản xạ lặp đều Q11). Chạy tự động cần API (QĐ 201).
Hình: [figs/SC-20261112-08_EXP089/](figs/SC-20261112-08_EXP089/).

![so sánh](figs/SC-20261112-08_EXP089/so_sanh.png)
<a id="sc-20261112-07"></a>
### SC-20261112-07 — **QĐ 246 · EXP-088: Claude dùng bộ luật đặc tính duyệt từng box GPT (giữ / gạch)** — ĐẠT (tín hiệu): gạch 6 box GPT = 5 rác + 1 lệch, **0 box trúng bị gạch**; GPT P 0,08 → 0,17 (R giữ); nháp B0 F1 0,19 → 0,22, thao tác 4,13 → 3,40 / ảnh; mẫu 5 ảnh Q4 / 12 box / 8 vết (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-262 · [EXP-088](../../../../experiments/ALN-EXP-088_20261112_CLAUDE_DUYET_BOX_GPT/README.md) · [nguồn QĐ 246](../../source/20261112_andy_aln_qd246_claude_duyet_box_gpt.md)
Vai "người kiểm box GPT" tốt hơn Claude tự detect (EXP-085…087). Không sửa được hình box. Chạy tự động cần API (QĐ 201).
Hình: [figs/SC-20261112-07_EXP088/](figs/SC-20261112-07_EXP088/).

![so sánh](figs/SC-20261112-07_EXP088/so_sanh.png)
<a id="sc-20261112-06"></a>
### SC-20261112-06 — **QĐ 245 · EXP-087: luật v2 (Claude nhìn + bảng, ngưỡng chỉnh) trên 5 ảnh mới** — KHÔNG ĐẠT: 0 / 17 box trúng (F1 0) vs chỉ RF 0,37 · B0 0,25; bỏ ngưỡng 0,25 sợi → Claude vẽ vân thường thành vết (P18 / P20 không vết, 7 box); phần tăng EXP-086 §4c là lạc quan → dừng hướng Claude nhìn ảnh để detect (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-261 · [EXP-087](../../../../experiments/ALN-EXP-087_20261112_LUAT_CHINH_ANH_MOI/README.md) · [nguồn QĐ 245](../../source/20261112_andy_aln_qd245_luat_chinh_anh_moi.md) · EXP-086 §4b–4c (ngưỡng luật hạn chế + chỉnh trên chính lô 0,13 → 0,24)
Claude nhìn ảnh qua 3 lần: EXP-085 F1 0,26 · EXP-086 0,13 · EXP-087 0 — đều < chỉ RF.
Hình: [figs/SC-20261112-06_EXP087/](figs/SC-20261112-06_EXP087/).

![so sánh](figs/SC-20261112-06_EXP087/so_sanh.png)
<a id="sc-20261112-05"></a>
### SC-20261112-05 — **QĐ 244 · EXP-086: Claude tự nhìn ảnh + áp bảng đặc tính (thước 1 sợi)** — KHÔNG ĐẠT: F1 @0,3 0,13 < chỉ RF 0,28 < B0 0,31 (4 ảnh, 10 vết); bảng giúp chọn đúng chỗ (4 / 5 box tâm trong vết, 5 box so 18 ở EXP-085) nhưng box nhỏ hơn cách người vẽ crushed + bỏ vạch mảnh → R 0,10 (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-260 · [EXP-086](../../../../experiments/ALN-EXP-086_20261112_CLAUDE_NHIN_ANH_AP_DAC_TINH/README.md) · [nguồn QĐ 244](../../source/20261112_andy_aln_qd244_claude_nhin_anh_ap_dac_tinh.md)
Luật ghi trước khi nhìn (luat_ap_dung.md, 10 luật theo mã dòng). Sai sót: P17 không thuộc pilot có chấm → chấm 4 ảnh.
Hình: [figs/SC-20261112-05_EXP086/](figs/SC-20261112-05_EXP086/).

![so sánh](figs/SC-20261112-05_EXP086/so_sanh.png)
<a id="sc-20261112-04"></a>
### SC-20261112-04 — **QĐ 243 · EXP-085: Claude tự nhìn 5 ảnh pilot (trong phiên, không API), đặt box + lớp** — KHÔNG ĐẠT: F1 @0,3 Claude 0,26 (P 0,27 · R 0,25) < B0 0,51 < chỉ RF 0,63 trên cùng 5 ảnh / 16 vết; lớp đúng 1 / 4; thấy vết to rõ, sót vết nhỏ / crushed (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-259 · [EXP-085](../../../../experiments/ALN-EXP-085_20261112_CLAUDE_NHIN_ANH_LO_NHO/README.md) · [nguồn QĐ 243](../../source/20261112_andy_aln_qd243_claude_nhin_anh_lo_nho.md)
Ảnh P07–P11 Claude chưa thấy nhãn; box ghi ra tệp (khoá sha) trước khi chấm. Mức tin "cao" 1 / 1 trúng, "thấp" 2 / 14.
Hình: [figs/SC-20261112-04_EXP085/](figs/SC-20261112-04_EXP085/).

![so sánh](figs/SC-20261112-04_EXP085/so_sanh.png)
<a id="sc-20261112-03"></a>
### SC-20261112-03 — **QĐ 242 · EXP-084: Claude tự dò bề mặt cáp bằng pixel + bảng đặc tính (không GPT / RF)** — KHÔNG ĐẠT: F1 @0,3 0,04 (v1) / 0,03 (v2), 26–42 box / ảnh; rãnh giữa sợi + vệt sáng bị bắt thành "scratch" dài cả cáp → bảng chỉ dùng kiểm box có sẵn, không làm bộ dò (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-258 · [EXP-084](../../../../experiments/ALN-EXP-084_20261112_DO_PIXEL_BE_MAT_PILOT/README.md) · [nguồn QĐ 242](../../source/20261112_andy_aln_qd242_claude_tu_do_pixel_lo_mau_pilot.md)
pilot 23 ảnh, 76 vết. Lô mẫu 4 trang mỗi bản. Dừng hướng, không chỉnh ngưỡng tiếp (CA-044).
Hình: [figs/SC-20261112-03_EXP084/](figs/SC-20261112-03_EXP084/).

![lô mẫu v1](figs/SC-20261112-03_EXP084/lo_mau_v1_1.png)
<a id="sc-20261112-02"></a>
### SC-20261112-02 — **QĐ 241 · EXP-083: kiểm box GPT bằng RF + 2 cờ bảng — giữ / gạch bỏ / gắn cờ người xem** — KHÔNG ĐẠT: F1 @0,3 = B0 (pilot 0,41 · Q4 0,23), kém chỉ RF (0,43 · 0,28); gạch ~5 box GPT / lượt (27–57 % là vết thật); box gắn cờ 82–95 % sai (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-257 · [EXP-083](../../../../experiments/ALN-EXP-083_20261112_GACH_CO_BOX_GPT/README.md) · [nguồn QĐ 241](../../source/20261112_andy_aln_qd241_chay_ngay_gach_co_box_gpt.md)
Luồng do Andy đề xuất. "Người kiểm" = RF + cờ T2-S15 / T2-S16 (0 USD). pilot 23 ảnh + Q4 30 ảnh, không E3. Chỉ RF (EXP-082) vẫn tốt nhất.
Hình: [figs/SC-20261112-02_EXP083/](figs/SC-20261112-02_EXP083/).

![so sánh](figs/SC-20261112-02_EXP083/so_sanh.png)
<a id="sc-20261112-01"></a>
### SC-20261112-01 — **QĐ 240 · EXP-082: luật gộp GPT + RF mới** — **chỉ RF** tốt nhất trên cả 2 bộ: F1 @0,3 pilot 0,41 → 0,43 · Q4 0,23 → 0,28; FP −27 / −38 box; thao tác người −18 % / −26 %; giá: pilot R 0,55 → 0,49. Bỏ box chỉ GPT (c) và cắt 5 box / ảnh (d) không hơn. Rủi ro `gop_u2` không xảy ra (sau phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-252 · [EXP-082](../../../../experiments/ALN-EXP-082_20261112_LUAT_GOP_GPT_RF/README.md) · [nguồn QĐ 240](../../source/20261112_andy_aln_qd240_chay_ngay_luat_gop_moi.md)
pilot 23 ảnh (OOF 2 seed) + Q4 30 ảnh (3 seed), 0 USD, không gọi GPT, không E3. Đổi nháp sang chỉ RF = đổi thiết kế cold start ở bộ FINAL → chờ Andy quyết.
Hình: [figs/SC-20261112-01_EXP082/](figs/SC-20261112-01_EXP082/).

![so sánh](figs/SC-20261112-01_EXP082/so_sanh.png)
<a id="sc-20261111-10"></a>
### SC-20261111-10 — **Tổng kết phiên 36:** 16 tin · QĐ 238–239 · duyệt 1 (chạy EXP-081, QĐ 239) · 0 tư vấn · 1 CA (CA-044) · 1258 test xanh (2 đỏ do `Andy1011/`) · **chưa commit**
**Kế hoạch:** bước 8 · ô 5 · ALN-030 / 249 / 252…256 · [SES-36](../../sessions/2026-11/ALN-SES-20261111-36.md) · [ALN-RPT-038](../../reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) (Việt + Anh)
Áp bảng đặc tính lên B0 (EXP-079 v3, EXP-081): P / R / F1 box chưa đổi; 2 cờ T2-S15 + T2-S16 bắt box rác với P 0,97 trên pilot nhưng chỉ 23 %; gợi ý lớp chỉ thắng ở pilot. Nguyên nhân P thấp = luật gộp GPT ∪ RF → việc kế ALN-252.
Hình: [figs/SC-20261111-10_PHIEN36/](figs/SC-20261111-10_PHIEN36/) — cách đọc: cột = F1 @IoU 0,3 từng bộ, xám = B0; bên phải = số box sai (FP).

![tổng quan](figs/SC-20261111-10_PHIEN36/tong_quan.png)

<a id="sc-20261111-09"></a>
### SC-20261111-09 — **QĐ 239 · EXP-081: áp bảng đặc tính vào B0 (gợi ý lớp · cờ · gom vùng, không xoá)** — cờ `khong_thay_vet` 17 / 17 rác và `moc_bui` 13 / 14 rác trên pilot; gợi ý lớp thắng "đoán mọi box = scratch" chỉ ở pilot (0,65 > 0,48), thua ở L01 (0,78 < 0,88) / E2 (0,57 < 1,00); gom vùng cùng lớp hại L01 (R 0,85 → 0,68) (phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-249 · CA-044 · [EXP-081](../../../../experiments/ALN-EXP-081_20261111_AP_BANG_TIEU_CHUAN_VAO_B0/README.md) · [nguồn QĐ 239](../../source/20261111_andy_aln_qd239_ap_bang_tieu_chuan_vao_b0.md)
Số đọc từ 15 luật trên 8 mã dòng (T2-S15 · T2-G12 · T2-01 · T2-B1 · T2-03 · T2-S16 · T2-G4); code kiểm chữ có trong dòng. pilot + L01 + E2, 0 USD, không E3.
Hình: [figs/SC-20261111-09_EXP081/](figs/SC-20261111-09_EXP081/).

![so sánh](figs/SC-20261111-09_EXP081/so_sanh.png)

<a id="sc-20261111-08"></a>
### SC-20261111-08 — **CA-044: bảng đặc tính kỹ thuật chưa được áp vào pipeline** — 84 dòng, B0 chỉ dùng 1 (T2-G2 gộp vết dài 0,5 sợi); EXP-079 v1 dùng luật Claude tự đặt + XOÁ box thay vì "chỉ cờ" như bảng ghi (phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-249 · CA-044 (PROJECT_STATUS)
Andy: "tại sao tôi nói áp dụng đặc tính kỹ thuật vào mà cứ lần quần hoài? vì sao không áp dụng". Khắc phục: áp nguyên văn từng dòng bảng (đọc YAML theo mã dòng, đúng hành động bảng ghi) vào một bước pipeline, đo trên B0.
Hình: [figs/SC-20261111-08_CA044/](figs/SC-20261111-08_CA044/).

![bảng vs pipeline](figs/SC-20261111-08_CA044/bang_vs_pipeline.png)

<a id="sc-20261111-07"></a>
### SC-20261111-07 — **QĐ 238: dừng hướng luật pixel lọc box B0 → nghiệm thu B0 (ALN-030)** — README [ALN-EXP-080](../../../../experiments/ALN-EXP-080_20261111_NGHIEM_THU_B0_E3/README.md) v0.1 DRAFT, chờ Andy duyệt (phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-030 · RPT-037 K6 / P8 · [nguồn QĐ 238](../../source/20261111_andy_aln_qd238_dung_luat_pixel_nghiem_thu_b0.md)
Lý do: EXP-079 v1 C · v2 lợi nhỏ (Q4 −0,30 thao tác / ảnh) · v3 L01 C. README nghiệm thu: B0 khoá sha (`stage1_nhap.yaml` 3527…) chấm một lần trên gold E3 20 ảnh / 60 vết, Q4 chỉ tham khảo. Luật ghi trước: R tâm ≥ 0,70 · R @0,3 ≥ 0,40 · KTC dưới ≥ 0,55 · thao tác / ảnh < 3,0 (mốc vẽ tay). Giới hạn: E3 đã đọc 1 lần ở EXP-027 (cấu hình cũ).
Hình: [figs/SC-20261111-07_QD238/](figs/SC-20261111-07_QD238/): T2-L1 qua các bộ (xám = pilot, chính bộ chọn ngưỡng · xanh = có lợi · đỏ = gây hại).

![T2-L1 qua các bộ](figs/SC-20261111-07_QD238/t2l1_qua_cac_bo.png)

<a id="sc-20261111-06"></a>
### SC-20261111-06 — **EXP-079 v3: T2-L1 trên 2 bộ chưa dùng chọn ngưỡng → KHÔNG tổng quát** — L01: C (cờ 5 box đều đúng, F1 0,83 → 0,78, thao tác +0,50 / ảnh, mất 6 vết); E2 chỉ RF: không cờ box nào → không đưa vào vận hành (phiên 36)
**Kế hoạch:** bước 8 · ô 5 · ALN-249 · QĐ 237 áp tiếp · [EXP-079 §4c](../../../../experiments/ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/README.md)
Ngưỡng đọc từ YAML, không chọn lại. Box báo nhầm trên L01 / E2 có tương phản cao (trung vị 0,85), giống box đúng, nên T2-L1 chỉ bắt được box GPT trên nền trơn (pilot / Q4). E2: RF p23_hydro1_s0 chạy mới trên GPU máy, 0 USD, không GPT. Giới hạn: nhãn L01 do người sửa từ nháp máy nên nghiêng theo máy.
Hình: [figs/SC-20261111-06_EXP079_V3/](figs/SC-20261111-06_EXP079_V3/).

![v3](figs/SC-20261111-06_EXP079_V3/v3_so_sanh.png)

<a id="sc-20261111-05"></a>
### SC-20261111-05 — **Tổng kết phiên 35:** 78 tin · QĐ 232–237 · duyệt 5 (073 v0.4 · 077 · RPT-037 · 078 · chạy thử 079) · 0 tư vấn · 1 CA (CA-043) · 1258 test xanh (2 đỏ do `Andy1011/`) · **chưa commit**
**Kế hoạch:** bước 8 · ô 5 · ALN-247…251 · [SES-35](../../sessions/2026-11/ALN-SES-20261110-35.md)
Đổi hướng đặc tính kỹ thuật sang gỡ lỗi box máy B0. EXP-078: GPT gây 60–67 % box xoá; EXP-079 v2: dòng T2-L1 (tương phản p95) giảm thao tác Q4 −0,30 / ảnh không mất vết. Chờ Andy: RPT-037 §0.5 · commit / push · xoá Andy1011.
Hình: [figs/SC-20261111-05_PHIEN35/](figs/SC-20261111-05_PHIEN35/) — cột = thao tác người / ảnh trên Q4.

![tổng kết](figs/SC-20261111-05_PHIEN35/tong_ket.png)

<a id="sc-20261111-04"></a>
### SC-20261111-04 — **EXP-079 v2: ngưỡng lọc đo trên box máy đúng ↔ sai → dòng mới T2-L1 (tương phản p95 < 0,33)** — Q4: thao tác −0,30 / ảnh, R tâm −0,006 (mức A); pilot −0,43 (B) (phiên 35)
**Kế hoạch:** bước 8 · ô 5 · ALN-249 · RPT-037 §0 P1 · [EXP-079 §4b](../../../../experiments/ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/README.md)
Andy: sửa ngay đặc tính kỹ thuật cho hiệu quả và chạy lại. 9 đặc trưng box (pilot 118 đúng / 126 sai): chỉ tương phản p95 trong box tách được (AUC 0,72); cỡ / hình / mép / nguồn ~0,5. Ghi YAML T2-L1, code đọc YAML. K6 gộp vùng vẫn mất vết.
Hình: [figs/SC-20261111-04_EXP079_V2/](figs/SC-20261111-04_EXP079_V2/).

![v2](figs/SC-20261111-04_EXP079_V2/v2_so_sanh.png)

<a id="sc-20261111-03"></a>
### SC-20261111-03 — **QĐ 237 · EXP-079: áp bảng đặc tính lên B0 → C (gây hại)** — kiểm cắt 20–46 % box nhưng precision gần như không đổi, mất vết (R tâm −0,08…−0,28); K6 gộp vùng là tín hiệu tốt nhất (Q4 F1 0,23 → 0,26) (phiên 35)
**Kế hoạch:** bước 8 · ô 5 · RPT-037 §0 P1 · [Nguồn QĐ 237](../../source/20261111_andy_aln_qd237_chay_thu_truoc_exp079.md) · [EXP-079](../../../../experiments/ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/README.md)
Andy: chạy thử trước, kế hoạch sau. Ngưỡng bảng đặc tính (mép · vạch · chấm · không vết rõ 0,30) đo theo "vết khác nền" → không tách box máy đúng / sai (scratch LineVue thật cũng mảnh, nhỏ, mờ, gần mép). Bảng cần thêm 3 cột đo trên box MÁY: đặc trưng + ngưỡng tách TP / FP · % sai bị loại / % đúng bị loại · theo lớp. Việc kế: đo phân bố đặc trưng box TP ↔ FP trên B0.
Hình: [figs/SC-20261111-03_QD237_EXP079/](figs/SC-20261111-03_QD237_EXP079/).

![so sánh](figs/SC-20261111-03_QD237_EXP079/so_sanh.png)

<a id="sc-20261111-02"></a>
### SC-20261111-02 — **EXP-078 báo cáo: TP / FP / FN theo nguồn** — GPT tạo ~60 % box và 60–67 % box phải xoá; GPT + RF cùng chỉ P 0,50–0,65; đề xuất G1–G6 (phiên 35)
**Kế hoạch:** bước 8 · ô 5 · ALN-248 · [Báo cáo](../../../../experiments/ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/BAO_CAO_THU_NGHIEM.md)
B0 @IoU 0,3 — pilot (23 ảnh / 76 vết): TP 41,5 · FP 85,5 · FN 34,5 · P 0,33 · R 0,55 · F1 0,41; Q4 (30 / 55): TP 21,3 · FP 112,7 · FN 33,7 · P 0,16 · R 0,39 · F1 0,23. Người: xoá 72 / 92 · kéo 13,5 / 20,7 · vẽ thêm 21 / 13. Đề xuất: G1 kiểm box chỉ-GPT bằng pixel · G2 ưu tiên GPT + RF · G3 gộp mảnh · G4 gán lớp · G5 mask · G6 E2.
Hình: [figs/SC-20261111-02_EXP078_BAO_CAO/](figs/SC-20261111-02_EXP078_BAO_CAO/).

![sơ đồ](figs/SC-20261111-02_EXP078_BAO_CAO/so_do_luong.png)

<a id="sc-20261111-01"></a>
### SC-20261111-01 — **QĐ 236 · EXP-078 lượt 1: bảng lỗi model theo lớp** — báo nhầm 43–58 % thao tác; long scratch vỡ mảnh / lệch / bỏ sót là nhóm lớp lớn nhất; spaced không có trong thước; sai lớp không đo được (B0 chưa gán lớp) (phiên 35)
**Kế hoạch:** bước 8 · ô 5 · ALN-248 · RPT-037 K1 + K2 · [Nguồn QĐ 236](../../source/20261110_andy_aln_qd236_duyet_exp078.md) · [EXP-078](../../../../experiments/ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/README.md)
Pilot OOF + Q4, B0: thao tác chia nhóm khớp số cũ (4,63 / 4,19). Máy xếp hạng ưu tiên — pilot: báo nhầm mảng / vết lạ → long scratch bỏ sót → báo nhầm mép (53 %); Q4: long scratch vỡ mảnh → báo nhầm mảng → long scratch lệch (68 %). Deposit / crushed ≤ 0,33 / ảnh. Đề xuất: K3 gộp mảnh trước · K4a lọc mép / chấm / vạch · tách "mảng / vết lạ" bằng pixel · thêm việc gán lớp box cuối · E2 lượt 2.
Hình: [figs/SC-20261111-01_EXP078/](figs/SC-20261111-01_EXP078/) — đỏ = ưu tiên K2.

![bảng lỗi](figs/SC-20261111-01_EXP078/bang_loi_b0.png)

<a id="sc-20261110-38"></a>
### SC-20261110-38 — **CA-043: viết kế hoạch / phiếu không tra lại hệ thống** · bỏ T5 gán lặp (QĐ 192) · đề xuất bỏ 4 phiếu chấm giao Andy (phiên 35)
**Kế hoạch:** quản lý dự án · RPT-037 v0.6 · [EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md)
Andy: "tại sao đã có hết mà vẫn bắt andy gán liên tục … đã bỏ" · "tại sao tôi làm bảng nhiều quá" · "claude không check lại hệ thống làm bảng này làm gì". 5 lần trong phiên Claude viết từ trí nhớ. Khắc phục: tra sổ QĐ / backlog / README / bảng trước mỗi mục, ghi nguồn; mặc định máy làm (QĐ 192). Đề xuất máy chặn check_docs — chờ Andy.
Hình: [figs/SC-20261110-38_CA043/](figs/SC-20261110-38_CA043/).

![CA-043](figs/SC-20261110-38_CA043/ca043.png)

<a id="sc-20261110-37"></a>
### SC-20261110-37 — **QĐ 235: hiệu chỉnh trên pilot T11 + E2, để dành E3 nghiệm thu chính thức** — bỏ K0 (phiên 35)
**Kế hoạch:** bước 8 · ALN-248 · [Nguồn](../../source/20261110_andy_aln_qd235_hieu_chinh_pilot_e2_e3_nghiem_thu.md) · [RPT-037 v0.3](../../reports/ALN-RPT-037_20261110_KE_HOACH_DAC_TINH_THEO_LOI_MODEL/README.md)
Andy hỏi vì sao nghiệm thu khi đang cải tiến → không chấm gold bây giờ. K1–K5 chạy trên bộ cũ pilot T11 (25 ảnh / 82 vết) + E2 (10 / 27), Q4 kiểm nội bộ như trước. Gold E3 (20 ảnh / 60 vết) chỉ dùng ở K6: chấm B0 + cấu hình mới cùng lúc, một lần. EXP-078 v0.2 thêm suy luận B0 trên E2.
Hình: [figs/SC-20261110-37_QD235/](figs/SC-20261110-37_QD235/) — vai trò từng bộ ảnh.

![vai trò bộ ảnh](figs/SC-20261110-37_QD235/vai_tro_bo_anh.png)

<a id="sc-20261110-36"></a>
### SC-20261110-36 — **QĐ 234: duyệt kế hoạch ALN-RPT-037** — đặc tính kỹ thuật định hướng theo LỖI model; K0 → K8 + cải tiến C1–C10 · 3 cột tiêu chuẩn Hydro / LineVue / tổng hợp (phiên 35)
**Kế hoạch:** bước 2 + 8 · ALN-248 · [Nguồn](../../source/20261110_andy_aln_qd234_duyet_rpt037.md) · [RPT-037](../../reports/ALN-RPT-037_20261110_KE_HOACH_DAC_TINH_THEO_LOI_MODEL/README.md)
Andy: đặc tính kỹ thuật phải hỗ trợ GPT / RF (precision / recall còn thấp, bỏ sót spaced + vùng dày đặc); kế hoạch phải gộp kết quả + khó khăn + giải pháp đã đề nghị (RPT-035, CONS-064) và ghi phần nào dùng được / cần thử / cần tư vấn. Đã duyệt kế hoạch; còn chờ: nghiệm thu B0 (K0), README K1 = [EXP-078](../../../../experiments/ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/README.md) DRAFT, luật A–D, CR-1 / 2, S3, người đo giờ, other. Cùng lượt: bảng tiêu chuẩn thêm 3 cột tc_hydro / tc_linevue / tc_tong_hop (11 dòng có số, `tc_3_cot.py`).
Hình: [figs/SC-20261110-36_QD234_RPT037/](figs/SC-20261110-36_QD234_RPT037/) — chuỗi K0 → K8.

![kế hoạch](figs/SC-20261110-36_QD234_RPT037/ke_hoach_k0_k8.png)

<a id="sc-20261110-35"></a>
### SC-20261110-35 — **QĐ 233: EXP-077 bề mặt chuẩn Hydro** — chạy xong: T2-S0 có cột Hydro · màu chấm Hydro ↔ LineVue CHƯA RÕ · chấm 2 bộ cùng cỡ 8 px (phiên 35)
**Kế hoạch:** bước 2 + 8 · ALN-247 · [Nguồn](../../source/20261110_andy_aln_qd233_duyet_exp077.md) · [EXP-077](../../../../experiments/ALN-EXP-077_20261110_BE_MAT_CHUAN_HYDRO/README.md)
Andy: "việc đầu tiên là tìm pixel bề mặt chuẩn của Hydro … LineVue đã có rồi" → "đồng ý". 120 khung · 600 cửa sổ nền: nhám 1,03 (0,95–1,10) · chấm 0,33 / sợi² · nền Hydro đều hơn LineVue (dải hẹp 2–5 lần) → dải riêng từng bộ. Chấm nền: Hydro đỏ hơn (Δa* AUC 0,71), LineVue tối hơn (0,58) — khớp hướng Andy nhưng yếu. Chấm cùng 8 px ở 2 bộ → ngưỡng T2-S16 0,014 sợi² gọi 30 % chấm nền Hydro là deposit → đổi sang px / riêng bộ. Giới hạn: đếm chấm còn lẫn mẩu khe sợi. YAML T2-S0 / S8 / S16 + Excel.
Hình: [figs/SC-20261110-35_EXP077/](figs/SC-20261110-35_EXP077/) — vàng = cửa sổ nền · vòng đỏ = chấm máy đếm.

![cửa sổ nền](figs/SC-20261110-35_EXP077/cua_so_nen.png)

<a id="sc-20261110-34"></a>
### SC-20261110-34 — **EXP-073 v0.4 chạy xong: KHÔNG KẾT LUẬN** — thiếu mốc LineVue (12 / 18 ở E3 / Q4) + khối v3 không đo đúng chấm → làm bề mặt chuẩn Hydro trước (phiên 35)
**Kế hoạch:** bước 2 + 8 · ALN-244 · [EXP-073 §4f](../../../../experiments/ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/README.md)
Mốc LineVue ngoài gold chỉ còn 5 vết đo được. Khối v3 đặt vào box nhỏ quanh chấm lan sang khe / vân nhám (chấm trung vị 0,63 sợi² thay vì ~0,01–0,05). Luật T2-S16 đặt trên vết đơn → với số khối deposit và âm đều qua 100 %. Hydro chấm ↔ deposit màu / bề mặt AUC 0,51–0,65 (đo lẫn nền). Hướng: đo T2-S0 cột Hydro (bề mặt chuẩn: nhám + chấm nền + màu chấm) cùng cách LineVue, rồi so deposit ↔ chấm cùng đơn vị vết đơn.
Hình: [figs/SC-20261110-34_EXP073_V04/](figs/SC-20261110-34_EXP073_V04/) — xanh = box chấm · đỏ = khối v3 (ô 6–11 / 14–18 trùm khe + nền).

![chấm Hydro](figs/SC-20261110-34_EXP073_V04/tam_cham_den_hydro.png)

<a id="sc-20261110-33"></a>
### SC-20261110-33 — **QĐ 232: duyệt EXP-073 v0.4** — deposit ↔ mốc / mold, mẫu âm mới (phiên 35)
**Kế hoạch:** bước 2 + 8 · ALN-244 · [Nguồn](../../source/20261110_andy_aln_qd232_duyet_exp073_v04.md) · [EXP-073 README](../../../../experiments/ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/README.md)
Andy xem tấm âm v0.2: "đâu phải bụi mốc mà là deposit" → mẫu âm "vết tối ngoài box" sai (deposit chưa vẽ), kết luận CẦN SỬA rút. v0.4: âm LineVue = mốc Andy xác nhận (18 kho_ve + 4 box QĐ 231); âm Hydro = chấm đen nhỏ ngoài box (chuyên gia không quan tâm) do máy chọn, Andy liếc 1 tấm. Andy "VẬY LÀM ĐI TÔI DUYỆT". Đang chạy `moc_deposit_v04.py`. Andy thêm: việc đầu tiên là tìm **bề mặt chuẩn Hydro** (nhám + chấm nâu nhỏ là của nền; chấm LineVue đen hơn do ngoài trời).
Hình: [figs/SC-20261110-33_QD232/](figs/SC-20261110-33_QD232/) — tấm âm v0.2 (Andy: đây là deposit, không phải mốc).

![tấm âm v0.2](figs/SC-20261110-33_QD232/tam_kiem_am_v02.png)

<a id="sc-20261110-32"></a>
### SC-20261110-32 — **Áp khối v3 cho mọi số đo:** thẻ 5 lớp sinh lại · EXP-073 / 075 đo lại — kết luận không đổi (phiên 35)
**Kế hoạch:** bước 2 + 8 · ALN-237 / 244 · [EXP-073 §4d](../../../../experiments/ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/README.md) · [EXP-075 §4d](../../../../experiments/ALN-EXP-075_20261110_WELDED_DEPOSIT_KHOI_THO/README.md) · [thẻ lớp](../../references/ALN-REF-018/the_lop/)
Khối v3 (lan viền + cắt đúng box, Andy duyệt) đo xong 5 lớp. Vết nay phủ 19–61 % box (v2: 3–25 %). Thẻ lớp: scratch giữ CHUNG cạnh + nhám (sáng nổi xuống YẾU) · deposit vẫn 0 đặc tính chung. EXP-073: ~~giữ CẦN SỬA~~ → **kết luận RÚT** — Andy xem tấm âm: đó là deposit chưa vẽ, không phải mốc; mẫu đúng = mốc Andy xác nhận (chỉ LineVue), README v0.4 chờ duyệt (§4e). EXP-075 giữ nguyên (coh 0,90; ca khối thô 2 / 5 gọi welded — giảm do ngưỡng chọn lại, không phải cải thiện thật). YAML T2-01…04 / 08 / S16 / S17 + Excel cập nhật.
Hình: [figs/SC-20261110-32_KHOI_V3/](figs/SC-20261110-32_KHOI_V3/) — tấm LineVue deposit v3 (xanh = box người, đỏ = khung vết máy) · luật 2 điều kiện EXP-075.

![LineVue deposit v3](figs/SC-20261110-32_KHOI_V3/tam_kiem_LineVue_deposit_v3.png)

<a id="sc-20261110-31"></a>
### SC-20261110-31 — **bent ↔ broken v4: TÁCH khi có khe hở tối** (góc lệch 0,92 [0,76–1,00]); broken sợi bung sáng vẫn chưa tách (phiên 35)
**Kế hoạch:** bước 2 + 8 · ALN-241 / 242 · [EXP-070 §4d](../../../../experiments/ALN-EXP-070_20261110_LOP_HINH_DANG/README.md)
Andy: "LÀM CHO XONG BENT". v4 tìm khe hở tối giống cách lan viền khối deposit Andy duyệt: lõi đậm lan sang viền liền kề, bỏ lõi chỉ rộng như khe thường, cắt đúng box; thêm nhánh đốm SÁNG (đầu sợi đứt) và đo tách ngang. Phủ 98 / 136 box (v3: 54 %). Bent = khe dọc sợi ~3°, tô gọn trong box. Broken: 22 / 31 vết không có khe tối, nhánh sáng chỉ 0,65 → chưa tách; "lệch 1 sợi" (Hydro) cần mask từng sợi. Sai sót tìm thấy: hình §4c cũ vẽ cỡ sợi 33 px cố định ≠ số đo. Không chốt ngưỡng (mẫu nhỏ, chỉ Hydro).
Hình: [figs/SC-20261110-31_BENT_V4/](figs/SC-20261110-31_BENT_V4/) — hàng 1 / 3 = v3, hàng 2 / 4 = v4; tím = khe hở tối, vàng = đốm sáng, xanh = box chuyên gia.

![bent v4](figs/SC-20261110-31_BENT_V4/khe_ho_toi_v4.png)

<a id="sc-20261110-30"></a>
### SC-20261110-30 — **Tổng kết phiên 34:** 61 tin · QĐ 222–231 · duyệt 9 README (067 · 068 · 069 · 070 · 071 · 072 · 073 · 074 · 075) · 0 tư vấn · 0 CA mới · 1257 test xanh (đỏ do `Andy1011/` chưa xoá) · **chưa commit**
**Kế hoạch:** bước 2 + 8 · ALN-236…246 · [SES-34](../../sessions/2026-11/ALN-SES-20261110-34.md)
Chuẩn hoá tiêu chuẩn AutoLine: đo pixel vết (box chỉ là chỗ tìm); scratch có đặc tính chung Hydro + LineVue; lớp hình dạng tách bằng hình học (spaced ↔ bent, bent ↔ broken); deposit chưa có đặc tính chung; Andy chấm tấm kiểm → sửa gom khối v2 → v3 (đang đo lại nền khi end). Chờ Andy: chấm 072 / 073, ca khối thô, luật A–D cho 076, xoá Andy1011, commit / push.
Hình: [figs/SC-20261110-30_PHIEN34/](figs/SC-20261110-30_PHIEN34/) — bảng kết quả 10 thử nghiệm của phiên.

![tổng kết](figs/SC-20261110-30_PHIEN34/tong_ket.png)

<a id="sc-20261110-29"></a>
### SC-20261110-29 — **QĐ 231: 2 ảnh LineVue "deposit" là MỐC** (4 box) · Andy duyệt lan viền (trễ) "TỐT HƠN NHIỀU" → đo lại 5 lớp bằng khối v3 (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-237 / 244 · [Nguồn](../../source/20261110_andy_aln_qd231_lv_deposit_la_moc.md)
Andy chấm tấm deposit: Hydro 18 / 20 ổn (C1:003 chưa phủ hết, C1:012 sơn trắng 1/3); LineVue lệch nhiều (nới 0,25 sợi = 17 px ≈ 1/4 box nhỏ; khung bao cả khe / loá) và 2 ảnh là mốc. Sửa: khối cắt đúng box + lan viền liền kề (|t| ≥ 0,22 / ΔE ≥ 12 trong 0,5 sợi) — C1:003 phủ hết; sơn trắng vẫn chưa. Đo lại 5 lớp đang chạy.
Hình: [figs/SC-20261110-29_QD231/](figs/SC-20261110-29_QD231/) — tím = vùng sau lan viền, đỏ = khung mới, vàng đứt = khung cũ.

![lan viền](figs/SC-20261110-29_QD231/tre_deposit_hydro.png)

<a id="sc-20261110-28"></a>
### SC-20261110-28 — **Đo lại 5 lớp bằng khối vùng pixel** (Andy "ok làm lại hết"): khối nay phủ đúng mảng lỗi; định nghĩa gốc Hydro (CableInspect-AD Bảng S1) vào EXP-070 §1.2 (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-237 / 239 / 240 · thẻ lớp [the_lop/](../../references/ALN-REF-018/the_lop/) (bản khối cũ: `*_khoi_cu`) · [EXP-070 §1.2](../../../../experiments/ALN-EXP-070_20261110_LOP_HINH_DANG/README.md)
Vùng / box deposit Hydro 1,4 → 15,5 %, LineVue 1,7 → 11,2 %. Scratch giữ chuẩn chung (cạnh, nhám, + sáng nổi). Welded Hydro mạnh hơn (phá vân / cạnh 0,99). Crushed phá vân 0,88. Deposit vẫn chưa có đặc tính chung. 6 việc scratch lỗi do ghi cache song song. Định nghĩa Hydro: broken = có cắt (partial còn nối / complete / extracted) · bent = lệch < / > 1 sợi · crushed = phần dập < / > 1 sợi · spaced = thấy / không thấy lớp sợi dưới. 073 / 075 đang chạy lại trên số mới.
Hình: [figs/SC-20261110-28_DO_LAI_KHOI_V2/](figs/SC-20261110-28_DO_LAI_KHOI_V2/) — deposit Hydro: khung đỏ (khối mới) trùng mảng deposit, kể cả vàng / cam.

![deposit khối v2](figs/SC-20261110-28_DO_LAI_KHOI_V2/deposit_hydro_khoi_v2.png)

<a id="sc-20261110-27"></a>
### SC-20261110-27 — **bent ↔ broken vẫn CHƯA TÁCH** dù thêm đầu khe / sợi lòi / gãy khúc · chẩn đoán + sửa gom khối (EXP-068 §4b–4c), đo lại 5 lớp đang chạy (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-241 / 239 · [README EXP-070 §4b](../../../../experiments/ALN-EXP-070_20261110_LOP_HINH_DANG/README.md) · [README EXP-068 §4b–4c](../../../../experiments/ALN-EXP-068_20261110_DO_PIXEL_V4_MANG_TO/README.md)
bent 15 ↔ broken 31 vết: tốt nhất đáy khe tối 0,74; cả hai lớp đều có khe đứt / gãy so sợi lành → cần mask từng sợi. Gom khối cũ sai 4 kiểu (bỏ vết sáng · khung không cắt theo box · chỉ 1 cụm · deposit dọc mép bị coi là khe) → khối vùng pixel; khung đúng chỗ 4 / 5 ca thử; Andy "ok làm lại hết" → đo lại 5 lớp.
Hình: [figs/SC-20261110-27_BENT_BROKEN/](figs/SC-20261110-27_BENT_BROKEN/) — 6 bent + 6 broken với điểm khe máy dò.

![bent broken](figs/SC-20261110-27_BENT_BROKEN/bent_broken.png)
**Cập nhật cùng phiên (Andy: "xem lại thuật toán, vẫn chưa ổn"):** đổi sang đo hình dạng KHE HỞ TỐI → bent ↔ broken **TÁCH** (góc lệch 0,95: bent dọc sợi 3°, broken xiên / ngang 14°; dài / rộng 0,90); 46 % box chưa thấy khe hở (broken sợi bung sáng), ngưỡng chọn trên cùng mẫu → lạc quan. [EXP-070 §4c](../../../../experiments/ALN-EXP-070_20261110_LOP_HINH_DANG/README.md)

![khe hở tối](figs/SC-20261110-27_BENT_BROKEN/khe_ho_toi.png)

<a id="sc-20261110-26"></a>
### SC-20261110-26 — **EXP-068 khe / mép + pixel v4: MỘT PHẦN** — LineVue vết giả do khe / mép giảm 70 % · Hydro thấy mảng deposit to + deposit màu (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-239 · QĐ 230 · [README EXP-068 §4–5](../../../../experiments/ALN-EXP-068_20261110_DO_PIXEL_V4_MANG_TO/README.md)
Khe / mép (Andy coi là trọng tâm): bỏ vạch nằm trên đường khe → LineVue vết rõ ngoài box 20 → 6 / khung, sát mép 18 → 3. Mảng to: Hydro vết / box 0,9 → 7,9 %, bắt deposit cam / vàng, nhưng vết giả ngoài box +36 %, sơn trắng vẫn trượt; LineVue không đổi. Chờ Andy chấm tấm kiểm 50 ô (S4).
Hình: [figs/SC-20261110-26_EXP068/](figs/SC-20261110-26_EXP068/) — xanh = box người, vàng đứt = khối v3, đỏ = khối v4: v4 phủ cả mảng đen to ở Hydro.

![tấm kiểm 50](figs/SC-20261110-26_EXP068/tam_kiem_50.png)

<a id="sc-20261110-25"></a>
### SC-20261110-25 — **EXP-075 welded ↔ deposit khối thô: tách MỘT PHẦN, chỉ nhờ cỡ vết** · luật mới coh + rộng vết không còn gọi nhầm khối thô (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-245 · [README EXP-075 §4–5](../../../../experiments/ALN-EXP-075_20261110_WELDED_DEPOSIT_KHOI_THO/README.md)
Hydro 17 welded / 37 deposit vết. Đặc trưng "kim loại chảy" mới (phản xạ, khe mất, liền khối) đều yếu (0,50–0,64); tách được là rộng vết (0,76). Luật đề xuất TẠM: coh ≤ 0,79 VÀ rộng > ~0,85 sợi → deposit nhầm 4 / 37 (thay 10 / 37), khối thô Andy1011 0 / 5 (thay 5 / 5), nhưng welded chỉ bắt 7 / 17; ngưỡng chọn trên chính mẫu → lạc quan. Đo lại sau EXP-068.
Hình: [figs/SC-20261110-25_EXP075/](figs/SC-20261110-25_EXP075/) — luật 2 điều kiện: welded / deposit / khối thô theo coh × rộng vết.

![luật 2 điều kiện](figs/SC-20261110-25_EXP075/luat_2_dieu_kien.png)

<a id="sc-20261110-24"></a>
### SC-20261110-24 — **EXP-071 spaced ↔ bent: TÁCH ĐƯỢC** (đáy khe tối 0,84 · tổng hợp 0,87) · 28 % vết chồng lấn → cờ "người xem" · EXP-070 sửa gộp (vết, lớp) (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-242 / 241 · [README EXP-071 §4–5](../../../../experiments/ALN-EXP-071_20261110_CAP_SPACED_BENT/README.md) · [README EXP-070](../../../../experiments/ALN-EXP-070_20261110_LOP_HINH_DANG/README.md)
Cặp chuyên gia Hydro hay nhầm nay tách bằng số: spaced có đáy khe tối hơn (lộ lõi), bent có khe không đều — đúng luật H-01. Trên khung chỉ một lớp vẫn cùng chiều (G4 0,92). 3 / 4 vết chuyên gia gán cả 2 lớp nằm trong nhóm chồng lấn → ca này để người xem. QC: EXP-070 gộp theo anomaly_id trộn lớp (37 / 193 vết Hydro nhiều lớp) → sửa khoá (vết, lớp), kết luận không đổi, bent hết AUC 1,00.
Hình: [figs/SC-20261110-24_EXP071/](figs/SC-20261110-24_EXP071/) — AUC từng đặc trưng spaced ↔ bent; tấm kiểm ca chồng lấn.

![AUC cặp](figs/SC-20261110-24_EXP071/auc_cap.png)

<a id="sc-20261110-23"></a>
### SC-20261110-23 — **EXP-069 xong 4 lớp** (crushed Hydro phá vân 0,85 · abrasion LineVue phá vân / cạnh / sáng nổi 0,81–0,86, V0) · **EXP-072 scratch dày đặc: KHÔNG** với nhãn tên GPT → cần Andy chấm 40 box (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-240 / 243 · [README EXP-069 §4–5](../../../../experiments/ALN-EXP-069_20261110_LOP_BE_MAT/README.md) · [README EXP-072 §4](../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/README.md) · thẻ [crushed](../../references/ALN-REF-018/the_lop/crushed.md) · [abrasion](../../references/ALN-REF-018/the_lop/abrasion.md)
Crushed: 29 % box không có vết tối rõ (biến dạng hình, xem EXP-070). Abrasion đo trên vết tối (lệch kế hoạch — cần nhánh vết sáng). Abrasion ↔ crushed khác bộ chỉ mô tả. EXP-072: mật độ / khoảng cách / hướng không tách "vùng" ↔ "rời" theo tên GPT (AUC 0,45–0,55) — đa số box GPT là vết đơn; Hydro vẽ box dài cả đoạn.
Hình: [figs/SC-20261110-23_EXP069_CRUSHED_ABRASION/](figs/SC-20261110-23_EXP069_CRUSHED_ABRASION/) — tấm kiểm abrasion LineVue (xanh = box, đỏ = khối vết máy đo).

![abrasion](figs/SC-20261110-23_EXP069_CRUSHED_ABRASION/abrasion_tam_kiem.png)

<a id="sc-20261110-22"></a>
### SC-20261110-22 — **EXP-069 (một phần): long scratch có 2 đặc tính CHUẨN CHUNG Hydro + LineVue** (cạnh 0,90 / 0,88 · nhám 0,81 / 0,76) · welded Hydro: tối + ít bóng (0,96–0,98) (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-240 · [README EXP-069 §4](../../../../experiments/ALN-EXP-069_20261110_LOP_BE_MAT/README.md) · [thẻ scratch](../../references/ALN-REF-018/the_lop/long_scratch.md) · [thẻ welded](../../references/ALN-REF-018/the_lop/welded_strand.md)
Scratch: Hydro 24 vết · LineVue 332 box = 42 vết (gộp frame). Lần đầu chương trình có đặc tính dùng chung 2 bộ. Riêng LineVue: phá vân / tối / sáng nổi (0,71–0,79). Welded LineVue chỉ 2 vết → chưa kết luận chung. Lỗi Claude tự phát hiện + sửa: box LineVue scratch không được đo lượt đầu (tên nhóm khác) và chưa gộp frame. Crushed + abrasion đang chạy.
Hình: [figs/SC-20261110-22_EXP069_SCRATCH_WELDED/](figs/SC-20261110-22_EXP069_SCRATCH_WELDED/) — phân bố đặc tính vết scratch Hydro (xanh) ↔ LineVue (nâu): rộng vết trùng nhau quanh 0,3 sợi.

![scratch](figs/SC-20261110-22_EXP069_SCRATCH_WELDED/scratch_so_sanh.png)

<a id="sc-20261110-21"></a>
### SC-20261110-21 — **EXP-070 lớp hình dạng ĐẠT** (4 lớp có đặc trưng hình học; spaced ↔ bent TÁCH bằng độ đều khe + đáy khe tối) · **EXP-073 mốc ↔ deposit: ngưỡng T2-S16 CẦN SỬA** (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-241 / 244 · [README EXP-070 §4–5](../../../../experiments/ALN-EXP-070_20261110_LOP_HINH_DANG/README.md) · [README EXP-073 §4–5](../../../../experiments/ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/README.md)
EXP-070 (Hydro, 461 việc, 0 lỗi): spaced = khe rộng (0,96) · bent = khe không đều + lệch góc (0,90–1,00, chỉ 12 vết) · broken = khe không đều + lệch góc + đứt (0,81–0,94) · crushed yếu (0,72–0,79). 5 / 6 cặp tách; **spaced ↔ bent** tách bằng G5 (0,86) + G4 (0,83) = luật H-01 nay đo bằng số; bent ↔ broken chưa tách. EXP-073 (agent chạy, Claude chính QC): cỡ vẫn tách deposit ↔ vết tối khác (0,91–0,98, cả 2 bộ) nhưng ngưỡng 0,014 sợi² cho lọt 34–50 % âm → cần ngưỡng riêng bộ; màu không tách; âm chưa thuần mốc (chờ Andy chấm).
Hình: [figs/SC-20261110-21_EXP070_073/](figs/SC-20261110-21_EXP070_073/) — trái: AUC lớp ↔ sợi lành (đỏ đậm = tách tốt); phải: deposit ↔ vết tối khác theo cỡ.

![EXP-070 AUC](figs/SC-20261110-21_EXP070_073/exp070_auc.png)
![EXP-073](figs/SC-20261110-21_EXP070_073/exp073_deposit_vs_moc.png)

<a id="sc-20261110-20"></a>
### SC-20261110-20 — **EXP-067 deposit DONE — CHƯA ĐẠT chuẩn chung** · mức theo cỡ VẾT tách tốt (0,82) · **QĐ 230**: khe / mép + scratch dày đặc ưu tiên, cả Hydro; hoãn discoloration · bóng · corrosion (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-237 / 239 / 243 · [README EXP-067 §4–5](../../../../experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) · [thẻ lớp deposit](../../references/ALN-REF-018/the_lop/deposit.md) · [Nguồn QĐ 230](../../source/20261110_andy_aln_qd230_khe_mep_scratch_day_dac_uu_tien.md)
Hydro 39 vết · LineVue 22 vết (sau gộp frame). Mức deposit Hydro theo cỡ VẾT pixel tách important ↔ light AUC 0,82 (cỡ box chỉ 0,55–0,60) → đo vết đúng hướng. Riêng Hydro: deposit phá vân / tối hơn / ít bóng (0,80–0,84); LineVue cùng chiều nhưng ít mẫu → 0 đặc tính chuẩn chung. Giới hạn: vết chỉ ~1,5 % box (mảng to bị nuốt → EXP-068 v4) · deposit vàng / cam / trắng bị bỏ (chỉ đo vết tối → 068 thêm nhánh vết màu) · Hydro 67 vết tối rõ ngoài box / khung. 2 khung LineVue lỗi (sửa code lúc đang chạy).
Hình: [figs/SC-20261110-20_EXP067_DEPOSIT/](figs/SC-20261110-20_EXP067_DEPOSIT/) — xanh = box chuyên gia, đỏ = khối vết máy đo: khối chỉ phủ một phần mảng đen; deposit vàng / cam không được bắt.

![tấm kiểm Hydro](figs/SC-20261110-20_EXP067_DEPOSIT/tam_kiem_Hydro.png)

<a id="sc-20261110-19"></a>
### SC-20261110-19 — **QĐ 229: duyệt EXP-069 · 071 · 073 · 075** · EXP-074 bóng râm HOÃN (Andy: bóng râm + discoloration để sau) (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-240 / 242 / 244 / 245 / 236 · [Nguồn](../../source/20261110_andy_aln_qd229_duyet_exp069_071_073_075.md)
Ưu tiên lớp lỗi: 067 deposit (đang chạy) → 070 hình dạng (agent viết code) → 069 bề mặt / 073 mốc ↔ deposit / 075 welded ↔ deposit thô (sau 067) → 071 spaced ↔ bent (sau 070). EDA 069: LineVue 382 box nằm trong chỉ 55 ảnh, mask đủ → không cần GPU, nhanh hơn ước. Agent EXP-074 dừng trước khi ghi code.
Hình: [figs/SC-20261110-17_QD227_EDA/](figs/SC-20261110-17_QD227_EDA/) — EDA ảnh → vết (quy tắc áp cho 069…075).

![EDA lọc trùng](figs/SC-20261110-17_QD227_EDA/eda_trung.png)

<a id="sc-20261110-18"></a>
### SC-20261110-18 — **QĐ 228: duyệt EXP-070 (lớp hình dạng) + EXP-074 (bóng râm v2)** → đợt A song song: 2 agent viết code, EXP-067 chạy tiếp (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-241 / 236 · [Nguồn](../../source/20261110_andy_aln_qd228_duyet_exp070_074.md)
Andy "duyệt" sau câu hỏi "070 + 074 trước hay cả 9" → chỉ 070 + 074 (luật duyệt ngắn); 7 README còn lại DRAFT. Agent viết code + chạy thử vài khung; Claude chính QC rồi mới chạy đủ (070 ~470 khung · 074 763 ảnh, 4 luồng mỗi việc cạnh EXP-067 8 luồng).
Hình: [figs/SC-20261110-15_QD225_CHUONG_TRINH/](figs/SC-20261110-15_QD225_CHUONG_TRINH/) — danh mục; 070 và 074 là 2 mục chạy song song không phụ thuộc EXP-067.

![chương trình](figs/SC-20261110-15_QD225_CHUONG_TRINH/chuong_trinh.png)

<a id="sc-20261110-17"></a>
### SC-20261110-17 — **QĐ 227: quy tắc chạy thử nghiệm** — dùng lại số đo cũ · lọc trùng box / frame bằng EDA trước khi đo · nhiều agent (phiên 34)
**Kế hoạch:** bước 2 + 8 · chương trình EXP-067…076 · [Nguồn](../../source/20261110_andy_aln_qd227_quy_tac_chay_thu_nghiem.md)
Bối cảnh: EXP-067 chạy lại từ đầu, bỏ qua 45 / 56 ảnh LineVue đã đo ở Andy1011 và mất 20 khung khi khởi động lại (không lưu từng khung) — sơ suất Claude. Quy tắc mới: kiểm kho số đo trước, lưu từng khung, bảng EDA ảnh → vết trước khi đo, thống kê theo vết.
Hình: [figs/SC-20261110-17_QD227_EDA/](figs/SC-20261110-17_QD227_EDA/) — số ảnh / box so số vết thật sau gộp trùng: LineVue deposit 56 box chỉ ≈ 33 vết; Hydro 610 box = 39 vết.

![EDA lọc trùng](figs/SC-20261110-17_QD227_EDA/eda_trung.png)

<a id="sc-20261110-16"></a>
### SC-20261110-16 — **QĐ 226: duyệt EXP-067 v0.2** (khung chương trình + danh mục) · 9 README con EXP-068…076 viết song song bằng 3 agent, Claude chính QC (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-236 / 239…246 · [Nguồn](../../source/20261110_andy_aln_qd226_duyet_exp067_v02.md)
Andy cho chạy song song bằng agent nhưng phải kiểm chất lượng. QC phát hiện + sửa 3 lỗi trước khi trình: EXP-072 nhãn "vùng" lấy từ chính số vết (vòng lặp) → đổi sang tên GPT số nhiều / số ít · EXP-073 ghi "không đo lại" nhưng EXP-067 không lưu đặc trưng vết ngoài box · EXP-074 _14 vừa để dành vừa dùng chọn tham số. README con vẫn chờ Andy duyệt từng bản. EXP-067 chạy lại 8 tiến trình (bản 1 tiến trình ước ~4 giờ).
Hình: [figs/SC-20261110-15_QD225_CHUONG_TRINH/](figs/SC-20261110-15_QD225_CHUONG_TRINH/) — danh mục 10 thử nghiệm (cùng hình SC-15).

![chương trình](figs/SC-20261110-15_QD225_CHUONG_TRINH/chuong_trinh.png)

<a id="sc-20261110-15"></a>
### SC-20261110-15 — **QĐ 225: khung chuẩn hoá lại định nghĩa + tiêu chuẩn kỹ thuật AutoLine** (7 điểm Andy) → chương trình EXP-067…076 (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-236…246 · [README EXP-067 v0.2 §0](../../../../experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) · [Nguồn](../../source/20261110_andy_aln_qd225_khung_chuan_hoa_tieu_chuan.md)
Ngành cáp điện, Hydro + LineVue đại diện; bám đề bài zero-shot + pipeline đang chạy; mục tiêu recall / precision / F1. Chuẩn từ khảo sát pixel mọi vết 2 bộ: mỗi lớp một thẻ (định nghĩa · kích thước · màu · nhận dạng · ngưỡng · mức) + bảng cặp dễ nhầm (spaced ↔ bent, scratch dày đặc, mốc đen, bóng râm, welded ↔ deposit thô, abrasion ↔ crushed ↔ loá, khe ↔ vết). Andy: chạy song song (agent / GPU) có kiểm chất lượng; Andy duyệt từng README cuối; xong EXP là báo cáo ngay.
Hình: [figs/SC-20261110-15_QD225_CHUONG_TRINH/](figs/SC-20261110-15_QD225_CHUONG_TRINH/) — danh mục 10 thử nghiệm và trạng thái.

![chương trình](figs/SC-20261110-15_QD225_CHUONG_TRINH/chuong_trinh.png)

<a id="sc-20261110-14"></a>
### SC-20261110-14 — **QĐ 224: duyệt ALN-EXP-067 v0.1** — đo VẾT pixel trong box chuyên gia Hydro, so LineVue cùng thước; deposit đang chạy (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-237 · [README EXP-067](../../../../experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) · [Nguồn](../../source/20261110_andy_aln_qd224_duyet_exp067.md)
Andy "ok duyệt". Một quy trình cho mọi lớp, deposit trước: Hydro 39 vết × ≤ 3 khung = 117 khung · LineVue 56 box (bỏ Q4). Chỉ mô tả + AUC, không chốt ngưỡng tới khi chia gold. Cáp Hydro nằm ngang trên nền xanh → mask bằng màu + xoay dọc để đo như LineVue.
Hình: [figs/SC-20261110-14_QD224_EXP067/](figs/SC-20261110-14_QD224_EXP067/) — mask dải cáp Hydro (sáng = cáp, tối = nền xanh bị loại): mask khớp mép cáp.

![mask cáp Hydro](figs/SC-20261110-14_QD224_EXP067/mask_cap_hydro.jpg)

<a id="sc-20261110-13"></a>
### SC-20261110-13 — **QĐ 223: deposit Hydro — máy lọc từ nhãn chuyên gia, đo VẾT pixel trong box** · kiểm bóng T1-15 trên 763 ảnh: bắt 94,9 %, chưa khoá (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-236 / 237 · [Nguồn QĐ 223](../../source/20261110_andy_aln_qd223_hydro_may_loc_tu_nhan_chuyen_gia.md) · EXP-065 [báo cáo v0.4 §7.5](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md)
QĐ 223: Andy tin nhãn chuyên gia Hydro, không gom lại; máy dò vết trong box, thống kê theo vết (anomaly_id), bảng kê từng ảnh (box mọi lớp, mức, gold?). Kiểm bóng: bắt 369 / 389 ảnh Shadow (old_video_2 chỉ 69 %); 42 / 374 ảnh khác bị gắn bóng — đa số bóng thật, nhưng có ô bóng trùm chính mảng deposit đen → nguy hiểm → sửa (vùng che vân ≠ bóng, mốc nắng theo video) trước khi khoá.
Hình: [figs/SC-20261110-13_QD223_BONG/](figs/SC-20261110-13_QD223_BONG/) — nham.png: viền vàng = vùng máy gọi bóng trên ảnh Deposit (có ô trùm mảng deposit); sot.png: ảnh bóng máy bỏ sót (cả đoạn cáp trong bóng, bóng nhạt).

![gắn bóng](figs/SC-20261110-13_QD223_BONG/nham.png)

<a id="sc-20261110-12"></a>
### SC-20261110-12 — **QĐ 222: chuẩn kỹ thuật = máy đo pixel VẾT; box người vẽ chỉ cho vị trí + lớp + mức** · Andy gom deposit Hydro vào folder (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-237 / 238 · CT-029 · [Nguồn](../../source/20261110_andy_aln_qd222_chuan_do_pixel_vet_box_chi_vi_tri.md)
Andy: box Hydro do mắt người vẽ, không ổn định, gom to nhỏ không theo kích thước → không cùng hệ quy chiếu với máy. Chuẩn chung = đo pixel vết cho cả Hydro và LineVue; cỡ box trong bảng chỉ là tham khảo cách vẽ. Quy trình: Andy gom folder → máy gộp frame trùng → chuẩn hoá → tìm vết → tấm kiểm mẫu ~50 ô / lớp. Việc: Claude dựng bước máy, thử trên Andy1011 deposit (ALN-238); Andy gom deposit Hydro (ALN-237).
Hình: [figs/SC-20261110-11_DEPOSIT_ANDY1011/](figs/SC-20261110-11_DEPOSIT_ANDY1011/) — lý do: không có vị trí thì máy chọn nhầm khe / mép (cùng hình SC-20261110-11).

![không vị trí → chọn nhầm](figs/SC-20261110-11_DEPOSIT_ANDY1011/tam_kiem.png)

<a id="sc-20261110-11"></a>
### SC-20261110-11 — **ALN-235 deposit Andy1011 (353 ảnh) KHÔNG ĐẠT:** ảnh không có vị trí → không chốt được đặc tính deposit; T2-S16 trên cả ảnh báo 100 % kể cả sau chuẩn hoá bóng (phiên 34)
**Kế hoạch:** bước 2 + 8 · ALN-235 · EXP-065 [báo cáo v0.4 §7.3](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md) · CT-029
Đo pixel v3 + chuẩn hoá bóng T1-15 (42 ảnh có bóng) → giả định deposit = vết tối rõ lớn nhất. Mỗi ảnh có ~53 vết tối rõ (khe, mép, bụi) nên luật T2-S16 luôn đúng; vết lớn nhất trúng deposit khoảng 15 / 40 (Claude nhìn, chờ Andy); 354 ảnh chỉ ≈ 113 vết thật (frame liền nhau). Deposit khối thô có coh thấp → T2-S17 gọi nhầm welded. Không ghi trung vị làm đặc tính; ghi giới hạn vào T2-S16 / S17. Hướng mới (CT-029, chờ Andy): gộp frame trùng → gom khối + loại khe → tấm kiểm mẫu ~50 ô.
Hình: [figs/SC-20261110-11_DEPOSIT_ANDY1011/](figs/SC-20261110-11_DEPOSIT_ANDY1011/) — 40 ảnh Deposit, khung đỏ = vết máy chọn; nhiều khung nằm trên khe sợi / mép, không trên mảng deposit.

![tấm kiểm deposit Andy1011](figs/SC-20261110-11_DEPOSIT_ANDY1011/tam_kiem.png)

<a id="sc-20261110-10"></a>
### SC-20261110-10 — **Tổng kết phiên 33:** ~75 tin · QĐ 216–221 · EXP-066 DONE CHƯA RÕ · ALN-223 DONE · tiêu chuẩn 79 → 83 dòng · báo cáo EXP-065 v0.3 + Word · CA-042 · 0 USD · **chưa commit** (Andy1011 làm check_docs đỏ tới khi xoá)
**Kế hoạch:** bước 2 + 8 · ALN-222 / 223 / 224 / 229 / 230 / 234 / 235 · [SES-33](../../sessions/2026-11/ALN-SES-20261110-33.md)
Andy duyệt bằng mắt từng vết → máy đo được "thấy rõ" bằng tỉ lệ tương phản (≥ 0,30), không bằng z. Thấy ≠ lỗi: deposit ↔ mốc tách bằng CỠ (màu phụ); welded tách bằng PHÁ VÂN (kim loại chảy); overheat chưa chảy, shadow, discoloration không phải lỗi (khách để shadow + discoloration trong good) → nhóm cảnh báo đề xuất. Bóng làm báo nhầm 100 % → bước chuẩn hoá bóng. Đang làm: chốt đặc tính deposit trên bộ Andy1011 (ALN-235). Chờ Andy: commit · K17 / K18 · nhóm cảnh báo · quét nâu đỏ đủ · CA-042.
Hình: [figs/SC-20261110-10_PHIEN33/](figs/SC-20261110-10_PHIEN33/) — trái: ngưỡng thấy rõ 0,30 tách rõ / mờ trên tấm kiểm Andy; phải: deposit ↔ mốc tách theo diện tích (đường chấm 0,014 sợi²), không theo độ đậm.

![ngưỡng thấy rõ](figs/SC-20261110-10_PHIEN33/nguong_thay_ro.png)
![deposit vs mốc](figs/SC-20261110-10_PHIEN33/deposit_vs_moc.png)
<a id="sc-20261110-09"></a>
### SC-20261110-09 — **QĐ 221: bước phát hiện + chuẩn hoá BÓNG vào tiêu chuẩn (T1-15)** · bộ Andy1011 · shadow + discoloration = không lỗi (khách để trong good) (phiên 33)
**Kế hoạch:** bước 8 · ALN-224 · [QĐ 221](../../source/20261110_andy_aln_qd221_chuan_hoa_bong.md) · [EXP-065 §8.12g](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md)
Andy tự phân loại toàn LineVue (Andy1011: Deposit 354 · Discoloration 40 · Shadow 389 · spaced 2). Khách đã xếp shadow + discoloration vào thư mục good. Đo sơ bộ: quy tắc deposit trên cả ảnh báo 100 % ảnh shadow — ranh giới bóng sinh vết giả. Bước mới: bản đồ chiếu sáng → vùng bóng (tối < 0,75 × nắng, ngả xanh, phủ ≥ 60 % bề rộng) → chia ảnh cho chiếu sáng → bỏ vết sát ranh giới. Thử 10 ảnh _14 (chẩn đoán): bóng 9 / 9, vết giả ranh giới loại 7–19 / ảnh, deposit TRONG bóng vẫn bắt. TẠM, kiểm video khác trước khi khoá; không đổi B0.
Hình: [figs/SC-20261110-09_QD221_BONG/](figs/SC-20261110-09_QD221_BONG/) — 1 ảnh gốc (nửa trên cáp trong bóng, deposit đen trong bóng + deposit xám ngoài nắng) · 2 vùng bóng xanh, ranh giới vàng · 3 trước (khung cam = vết giả ở ranh giới) · 4 sau chuẩn hoá (deposit trong bóng vẫn có khung đỏ).

![deposit trong bóng](figs/SC-20261110-09_QD221_BONG/deposit_trong_bong.png)
<a id="sc-20261110-08"></a>
### SC-20261110-08 — **QĐ 220: welded strand = kim loại CHẢY; overheat chưa chảy = deposit → nhóm LineVue v2 (welded 36 → 4, deposit 29 → 61)** · **CA-042** (hàm khoá nhóm tự ghi đè v1) (phiên 33)
**Kế hoạch:** bước 2 (Define class) + 8 · ALN-230 / ALN-229 · [QĐ 220](../../source/20261110_andy_aln_qd220_welded_chay_deposit_overheat.md)
Andy: Hydro gom vết đen do overheat chưa chảy vào deposit (cùng nguyên nhân gốc quá nhiệt); chỉ khi kim loại chảy (dính / rỗ / chảy đứt đoạn) mới là welded strand. Andy tách 4 ảnh welded thật; 32 ảnh còn lại = deposit → đã chuyển thư mục `runs/ALN-EXP-065/cat_chuan/` theo lệnh Andy; bản khoá `nhom_andy_v2_20261110.csv` (v1 giữ). ⚠️ F079 (phiên 32 Andy gọi abrasion) nay theo folder là deposit — chờ xác nhận. Số welded / deposit phiên 32 phải đo lại theo v2. CA-042: `nhom_andy.khoa()` ghi đè v1 theo thư mục sống → đã sửa (chỉ đọc bản khoá); khôi phục v1 trên đĩa chờ Andy cho phép.
Hình: [figs/SC-20261110-08_QD220/](figs/SC-20261110-08_QD220/) — hàng trên: 4 welded thật (kim loại chảy sần / rỗ, lòi biên); hàng dưới: ví dụ 4 ảnh chuyển sang deposit (vệt phồng / trắng đục, chưa chảy).

![QĐ 220](figs/SC-20261110-08_QD220/welded_vs_deposit_overheat.png)

**Đo lại theo v2 (Andy: "xem lại data có gì đặc trưng thì bổ sung vào đặc trưng cho đúng ngưỡng"):** dấu hiệu chảy = **phá vân sợi** — Hydro welded ↔ deposit: coh ≤ 0,79 → welded (78 % / 17 %); **32 ảnh LineVue overheat: 0 / 32 phá vân** (vân nguyên, coh 1,03) → khớp QĐ 220. Ghi tiêu chuẩn **T2-S17** (bảng 82 dòng). ⚠️ deposit overheat LineVue là vệt SÁNG / xám dài — quy tắc T2-S16 (vết tối) không bắt → việc tiếp. Hình `welded_deposit_v2.png`: trái, trục ngang coh — đỏ (welded) nằm trái đường chấm, cam (overheat) nằm phải.

![đo lại](figs/SC-20261110-08_QD220/welded_deposit_v2.png)

<a id="sc-20261110-07"></a>
### SC-20261110-07 — **QĐ 219: ngưỡng deposit ↔ mốc / bụi đen vào tiêu chuẩn kỹ thuật** (T2-S16) + ngưỡng thấy rõ 0,30 (T2-S15) — bảng chuẩn 81 dòng (phiên 33)
**Kế hoạch:** bước 2 + 8 · ALN-224 / ALN-209 / ALN-220 · [QĐ 219](../../source/20261110_andy_aln_qd219_nguong_deposit_moc.md) · `configs/tieu_chuan_ky_thuat.yaml` → [Excel REF-018](../../references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx)
Andy: "chọn ngưỡng phân biệt ghi vào tiêu chuẩn". Vết tối rõ (≥ 0,30): diện tích ≥ 0,014 sợi² → deposit; 0,01–0,03 sợi² xét màu (đen trung tính tối sâu → deposit; có màu → mốc); nhỏ / mảnh → cảnh báo mốc / bụi (chưa có tên lớp). TẠM, chỉ gắn cờ, không đổi B0; cần kiểm trên mẫu mới.
Hình: [figs/SC-20261110-06_DEPOSIT_MOC/](figs/SC-20261110-06_DEPOSIT_MOC/) — căn cứ ngưỡng: trái = diện tích tách nâu (deposit) / xám (mốc) tại đường chấm 0,014 sợi².

![căn cứ ngưỡng](figs/SC-20261110-06_DEPOSIT_MOC/deposit_vs_moc.png)

<a id="sc-20261110-06"></a>
### SC-20261110-06 — **Deposit ↔ mốc / bụi đen: phân biệt bằng CỠ, không bằng độ đậm** — diện tích AUC 0,92 (deposit ~0,074 vs mốc ~0,007 sợi²), tương phản chỉ 0,65 · quy tắc tạm đề xuất ≥ 0,014 sợi² → deposit (phiên 33)
**Kế hoạch:** bước 2 + 8 · ALN-224 / ALN-229 / ALN-209 · [EXP-065 §8.12e](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md)
Andy: deposit là lớp Hydro định nghĩa rõ, đo được trên LineVue; đốm đen bụi / mốc chưa có tên, không gọi deposit → hỏi ngưỡng phân biệt. Đo cùng cách: 27 deposit LineVue vs 18 vết mốc đen Andy chấm. Mốc / bụi = chấm / vạch mảnh (rộng ~3 px); deposit = mảng rộng ~⅓ sợi. Quy tắc tạm (chưa QĐ, V0, 2 nguồn khác nhau): rõ + diện tích ≥ 0,014 sợi² → deposit; rõ nhưng nhỏ → cảnh báo; vùng 0,01–0,03 → người xem.
Hình: [figs/SC-20261110-06_DEPOSIT_MOC/](figs/SC-20261110-06_DEPOSIT_MOC/) — nâu = deposit, xám = mốc / bụi; trái: trục ngang diện tích (log), đường chấm đen = ngưỡng 0,014 sợi² tách gần hết hai màu; trục dọc tương phản — hai màu lẫn nhau (độ đậm không phân biệt).

![deposit vs mốc](figs/SC-20261110-06_DEPOSIT_MOC/deposit_vs_moc.png)

**Bổ sung — MÀU (Andy: deposit Hydro có cả vết cháy đen do overheat, không phải mốc / bụi):** 111 deposit Hydro · 27 deposit LineVue · 17 mốc. Deposit (cả cháy đen) = **đen trung tính, tối sâu** (C* 3–6, ΔL* −31 / −35, hơi ngả đỏ / nâu Δa* +2); mốc / bụi = **nhạt hơn, có màu** (C* ~12, ngả vàng, Δa* ≤ 0). Màu tách yếu hơn cỡ (AUC 0,66–0,83 vs diện tích 1,00) → điểm cộng cho vùng chồng lấn, không làm ngưỡng chính. Cao độ không đo tin cậy từ ảnh 2D. Hình `deposit_mau.png`: trái — mốc (xám) nằm phía Δa* ≤ 0, deposit (nâu / xanh) phía Δa* ≥ 0; giữa — mốc có độ màu C* cao hơn.

![deposit màu](figs/SC-20261110-06_DEPOSIT_MOC/deposit_mau.png)

<a id="sc-20261110-05"></a>
### SC-20261110-05 — **QĐ 218: LineVue có crushed (ít) — giữ lớp, sửa điểm 2 QĐ 215** (phiên 33)
**Kế hoạch:** bước 2 (Define class) + 8 · ALN-224 → ALN-225 · [QĐ 218](../../source/20261110_andy_aln_qd218_crush_linevue_giu.md)
Andy chấm tấm kiểm lỗi khó vẽ có 2 vết crush (V08 F140 "hõm mất kim loại, crush nhẹ" · V38 F038 "crush vừa") → *"crush là có nhưng ít, không bỏ"*. Lớp crushed giữ cho LineVue; crush lẫn vùng dày đặc vẫn box vùng (QĐ 174); đặc trưng hình dạng sợi để tách crushed làm ở ALN-225. Không đổi B0.
Hình: dùng hình SC-20261110-04 — chấm tím = 2 vết Andy chấm crush (trái: tương phản cao 0,65–0,78).

![crush trong tấm kiểm](figs/SC-20261110-04_KHO_VE/ghep.png)

<a id="sc-20261110-04"></a>
### SC-20261110-04 — **ALN-224 bộ lỗi khó vẽ 51 ô: đo từng vết + Andy chấm 40 vết** — mốc đen 21 · scratch 8 · abrasion 6 · crush 2 · khác 2; scratch ↔ mốc tách bằng độ dài (AUC 0,90); cặp tối–sáng không tách lỗi trên vết khó (phiên 33)
**Kế hoạch:** bước 8 · ALN-224 · CT-028 · [EXP-065 §8.12e](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md)
Andy: không làm hết, gom đúng các hình khó vẽ đã ghi chú (vết dọc biên, khe bụi, đen deposit / bụi, mốc, abrasion nhẹ, mix dày đặc, box rộng) → 51 ô; box thước dài chứa 23–46 vết rõ / ô ở nhóm dày đặc. Luật mép đổi: chỉ bỏ bóng liền dọc mép (40–44 % vết rõ nhóm biên nằm sát mép). Andy chấm 40 vết: 39 rõ (ngưỡng 0,30 giữ); lỗi tách bằng cỡ / độ dài / tương phản, không bằng cặp tối–sáng. ⚠️ Andy ghi 2 vết "crush" LineVue (QĐ 215 nói không lớp crush LineVue) → cần Andy quyết.
Hình: [figs/SC-20261110-04_KHO_VE/](figs/SC-20261110-04_KHO_VE/) — `ghep.png`: mỗi chấm = 1 vết Andy chấm, màu = loại (đỏ scratch, xám mốc đen, xanh abrasion, tím crush); trái theo tương phản ↔ |z|, phải theo độ dài ↔ độ nhám — scratch nằm phía dài hơn. `tong_quan.png`: 51 ô theo nhóm.

![ghép](figs/SC-20261110-04_KHO_VE/ghep.png)
![tổng quan](figs/SC-20261110-04_KHO_VE/tong_quan.png)

<a id="sc-20261110-03"></a>
### SC-20261110-03 — **QĐ 217: chốt ngưỡng "thấy rõ" đo pixel = tỉ lệ tương phản 0,30 (vết tối); không làm tấm kiểm lượt 2 · ALN-223 DONE** (phiên 33)
**Kế hoạch:** bước 8 · ALN-223 → ALN-224 / 228 · CT-028 · [QĐ 217](../../source/20261110_andy_aln_qd217_nguong_thay_ro_0_30.md) · [EXP-065 §8.12c](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md)
Andy: lượt chấm đầu lệch vì chấm từng ô, không so các vết với nhau, chưa biết mức tối thiểu; có số đo rồi Andy xác nhận lại → rõ ≥ 0,30 · mờ ≤ 0,27 (35 / 35). Ngưỡng này chỉ cho câu "thấy" (máy đưa người xem); "lỗi / không lỗi" và vết sáng (abrasion) làm tiếp ở ALN-224 / 228. Không đổi B0.
Hình: [figs/SC-20261110-03_QD217/](figs/SC-20261110-03_QD217/) — tấm kiểm sau Andy xác nhận: trái, đường chấm 0,30 tách hết chấm "rõ" (trên) và "mờ / không thấy" (dưới); phải, các ô rõ theo lỗi / không lỗi.

![ngưỡng 0,30](figs/SC-20261110-03_QD217/nguong_0_30.png)

<a id="sc-20261110-02"></a>
### SC-20261110-02 — **ALN-223 tấm kiểm Andy 35 ô: ngưỡng "thấy rõ" = tỉ lệ tương phản 0,30** (đúng 35 / 35 sau Andy xem lại 5 ô lệch — phiếu gốc 31 / 35; rõ ≥ 0,30 · mờ ≤ 0,27; z 0,73) · "lỗi" gợi ý cặp tối–sáng (V0, phản ví dụ K35: bụi cạnh abrasion) (phiên 33)
**Kế hoạch:** bước 8 · ALN-223 · CT-028 · [EXP-065 §8.12c](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md)
Andy chấm mù 35 vết (pilot + F023 + ảnh Andy, không E3 / Q4): **thấy rõ / mờ** khớp tỉ lệ tương phản (nền − vết) / nền, không khớp z → ngưỡng thấy = 0,30. **Thấy ≠ lỗi** (Andy): trong 19 vết rõ có kết luận, lỗi hay đi kèm vết sáng sát bên (9 / 12 vs 4 / 7); K07 = deposit giữa hai cáp, rõ, lỗi — mẫu còn ít; K35: vết đen là bụi nằm cạnh vết sáng abrasion → phải xét vết nào trong cặp là lỗi. Khi soạn: 19 % ứng viên là bóng mép cáp → bỏ dải mép 0,25 sợi. Nền đo dùng lại cho ALN-224…228 (CT-028).
Hình: [figs/SC-20261110-02_TAM_KIEM_223/](figs/SC-20261110-02_TAM_KIEM_223/) — trái: mỗi chấm = 1 ô Andy chấm (trục ngang = tương phản; đường chấm = ngưỡng 0,30); phải: các ô "rõ", xanh = lỗi, xám = không lỗi, tím = không chắc; trục dọc thấp = có vết sáng sát bên.

![tấm kiểm](figs/SC-20261110-02_TAM_KIEM_223/ket_qua.png)

<a id="sc-20261110-01"></a>
### SC-20261110-01 — **QĐ 216 → EXP-066 DONE CHƯA RÕ: đo pixel chấm lại box RF** — pixel P1 xếp hạng box trúng / rác tốt hơn điểm RF (AUC 0,72 vs 0,60), Δ gộp +0,11 / +0,12 nhưng KTC video chạm 0 · Andy duyệt mắt F082 v2 "máy bắt đúng" · đo pixel v3 (phiên 33)
**Kế hoạch:** bước 8 · ALN-223 · ALN-234 · [EXP-066](../../../../experiments/ALN-EXP-066_20261110_DIEM_PIXEL_CHAM_LAI_RF/README.md) · [EXP-065 §8.12b](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) · [QĐ 216](../../source/20261110_andy_aln_qd216_duyet_exp066.md)
Andy xem ảnh gốc F082: 2 vết nhỏ Claude từng đoán "bóng khe" là **vết thật** (dấu + che mất) → đo pixel v2 đúng; Andy chỉ ra ngưỡng z ≤ −2,5 là **ngưỡng bất thường**, không phải ngưỡng lỗi, và z không khớp độ đậm mắt thấy (vết 5 / 6 cùng z, tương phản 60 % / 22 %) → v3 thêm **tỉ lệ tương phản**. Andy: "thử test nhỏ chạy ngay" → EXP-066 (pilot 23 ảnh OOF, không E3 / Q4): dự đoán **đúng chiều** ở cả 2 seed nhưng **CHƯA RÕ** theo tiêu chí khoá. Chờ Andy: tấm kiểm ngưỡng pixel (ALN-223) và / hoặc thêm ảnh không phải gold trước thử nghiệm đầy đủ đo thao tác / ảnh. Không đổi vận hành.
Hình: [figs/SC-20261110-01_EXP066/](figs/SC-20261110-01_EXP066/) — trái: đường ROC (đỏ = pixel, xám = RF; càng lên góc trái trên càng tốt); phải: box RF đang bị gate 0,3 bỏ — xanh = trúng vết, xám = rác, theo tỉ lệ tương phản. Hình 2: 2 vết F082 Andy duyệt (viền rỗng, không dấu +).

![EXP-066](figs/SC-20261110-01_EXP066/ket_qua.png)
![F082 vết 7 / 8](figs/SC-20261110-01_EXP066/vet_7_8_ro.png)

<a id="sc-20261109-31"></a>
### SC-20261109-31 — **Tổng kết phiên 32:** ~45 tin · QĐ 212–215 · EXP-065 v0.4 (chạy một phần) + báo cáo giữa kỳ · REF-018 v0.7 · bảng chuẩn 79 dòng · backlog ALN-223…233 · CA-040 / 041 · 1246 test · 0 USD · **chưa commit — Andy commit sáng 10/11**
**Kế hoạch:** bước 2 + 8 · ALN-222 · [SES-32](../../sessions/2026-11/ALN-SES-20261109-32.md) · [báo cáo EXP-065](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md)
Andy đặt hướng: tiêu chuẩn kỹ thuật phải **đo lường + lượng hoá** từng loại lỗi, khảo sát nhiều mẫu cùng tình huống, quay về ảnh gốc, mỗi lớp đặc tính riêng, phủ cả LineVue + Hydro (min–max, đường dẫn dữ liệu). Kết quả: scratch (gồm gouge — QĐ 213 / 214) · abrasion định nghĩa bằng số (QĐ 212 / 215) · deposit mức S1 ✗ / H-05 ✓ · welded LV ≠ Hydro · vị trí biên SAM 3 · đo pixel v2 trừ nền theo sợi (như DSA). 2 CA tự phát hiện → tấm kiểm từng ảnh thành bước bắt buộc. Chờ Andy: commit · duyệt mắt v2 · H-05 · welded LV · tên surface / strand abrasion · REF-018.
Hình: [figs/SC-20261109-31_PHIEN32/](figs/SC-20261109-31_PHIEN32/) — trái: đặc tính nào nhận ra scratch (AUC, xanh đậm = tách); phải: đo pixel v2 F082 (khe theo hàng, nền theo vị trí ngang trên sợi). Cách đọc: ô "TÁCH" = AUC ≥ 0,85 và KTC ≥ 0,75; v2 cột 4 xám = khe đã che.

![scratch](figs/SC-20261109-31_PHIEN32/dac_trung_scratch.png)
![v2](figs/SC-20261109-31_PHIEN32/pixel_v2_F082.png)

<a id="sc-20261109-30"></a>
### SC-20261109-30 — **EXP-065 báo cáo giữa kỳ + REF-018 v0.7 §8 tổng hợp đặc tính + kế hoạch ALN-223…233** — scratch (gồm gouge) · abrasion (số đo, QĐ 215) · deposit (mức: S1 cỡ ✗ 34,9 % · H-05 độ dày ✓ 0,69–0,78) · welded LV ≠ Hydro · vị trí biên SAM 3 · đo pixel v2 trừ nền theo sợi (phiên 32)
**Kế hoạch:** bước 2 + 8 · ALN-222 (In Progress) · ALN-223…233 · [báo cáo](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md) · [REF-018 §8](../../references/ALN-REF-018_20261109_DAC_TA_KY_THUAT_LOI_VA_TEN_LOP.md)
Andy: "cập nhật toàn bộ đặc tính kỹ thuật vào bảng báo cáo … list kế hoạch phần còn lại (vệt đen mốc, bent khác crush, spaced …) … đo lường và lượng hoá … báo cáo kết thúc". YAML 79 dòng (CÓ 26 · TẠM 35 · CHƯA 18; T2-S9…S14 mới). Qwen + SAM 3 cắt dải 72 ảnh (GPU, 0 USD). Chờ Andy: duyệt mắt v2 · H-05 · welded LV · tên surface / strand abrasion · sửa nhãn.
Hình: [figs/SC-20261109-30_EXP065/](figs/SC-20261109-30_EXP065/) — deposit Hydro: important (đỏ) dày đục che vân; light (đen) mỏng, còn thấy sợi kể cả vệt to.

![deposit](figs/SC-20261109-30_EXP065/deposit_hydro_light_important.png)

<a id="sc-20261109-29"></a>
### SC-20261109-29 — **QĐ 215: abrasion = lớp LineVue định nghĩa bằng số đo (sáng nổi + phá vân + bóng mịn, mức nhẹ / rõ / nặng); sáng loá vân nguyên = không lỗi; không lớp crush LineVue** (phiên 32)
**Kế hoạch:** bước 2 + 8 · ALN-222 · QĐ 212 / 215 · [EXP-065](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) · [nguồn](../../source/20261109_andy_aln_qd215_abrasion_dinh_nghia_do_duoc.md)
Andy: abrasion xuất phát từ tên GPT; LineVue không có crushed theo định nghĩa Hydro; một số "abrasion" chỉ là sáng loá bị model bắt; vết hay dọc 2 biên. Số EXP-065 §8.9: abrasion tách scratch (bóng mịn 0,82), deposit (0,78–0,81); yếu với loá (phá vân 0,73 / sáng nổi 0,75); không tách crush bằng bề mặt. Việc tiếp: đo vị trí biên / giữa + phá vân v2.
Hình: [figs/SC-20261109-29_QD215/](figs/SC-20261109-29_QD215/) — ảnh Andy, mũi tên xanh chỉ vết dọc 2 biên cáp.

![Andy](figs/SC-20261109-29_QD215/andy_vet_doc_2_bien_f00082426.png)

<a id="sc-20261109-28"></a>
### SC-20261109-28 — **CA-041: lặp CA-040 — báo số deposit / welded / abrasion trước khi xem tấm kiểm; cửa sổ đo lòi ra ngoài box (~10 / 47)** → sửa + chạy lại; tấm kiểm thành bước bắt buộc (phiên 32)
**Kế hoạch:** bước 2 + 8 · ALN-222 · [EXP-065 §8.7](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md)
Andy hỏi "claude đã đo gì … có hình ảnh hay tính toán giống scratch" → Claude dựng tấm kiểm từng ảnh (ảnh gốc 33 px / sợi, box cam, cửa sổ đo xanh lá, 4 chỉ số) → thấy cửa sổ đặt chỗ sáng nhất bị căn tâm không giới hạn trong box → đo cả nền / kẹp. Số T2-S10 / S11 / S12 + phần Hydro T2-S9 gắn "chờ đo lại"; `tren_vet` giữ cửa sổ trong box; chạy lại.
Hình: [figs/SC-20261109-28_CA041/](figs/SC-20261109-28_CA041/) — tấm kiểm abrasion bản lỗi: xanh lá lòi ra ngoài cam ở A1-121, A2-010, A2-040, F048 …

![tấm kiểm](figs/SC-20261109-28_CA041/tam_kiem_abrasion_ban_loi.png)

<a id="sc-20261109-27"></a>
### SC-20261109-27 — **QĐ 214: tên xuất họ vết xước = `scratch`** — mọi tên GPT tự đặt (gouge, surface gouge, scraping, surface scratch…) → scratch; không xuất gouge; Hydro long scratch = scratch (phiên 32)
**Kế hoạch:** bước 2 · ALN-220 / ALN-222 · QĐ 213 / 214 · [nguồn](../../source/20261109_andy_aln_qd214_ten_xuat_scratch.md) · [RPT-027](../../reports/ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/README.md)
Andy xem bảng 9 tên GPT chiếm 82 % box LineVue (RPT-027) — GPT tự đặt tên riêng, nhiều tên gouge; sau đo (QĐ 213) gộp scratch → phần đặt tên của yêu cầu kỹ thuật phải là scratch. Cập nhật YAML T2-N1 / T2-N2 / T2-01 (Excel 74 dòng); thêm số liệu cùng phiên: T2-S9 phủ LineVue + Hydro (đường dẫn 2 bộ, khoảng gộp p10–p90, đo trên vết, cùng cỡ 33 px / sợi). Còn chờ Andy: surface / strand abrasion.
Hình: [figs/SC-20261109-27_QD214/](figs/SC-20261109-27_QD214/) — bảng tên GPT theo bề rộng, Andy đánh X xanh lá.

![tên GPT](figs/SC-20261109-27_QD214/ten_gpt_ho_xuoc_andy_danh_dau.png)

<a id="sc-20261109-26"></a>
### SC-20261109-26 — **QĐ 213: gộp gouge vào scratch (LineVue)** — theo điều kiện Andy "số liệu không chênh thì gộp"; sâu / mất vật liệu / to KHÔNG TÁCH (AUC 0,52–0,70), chỉ độ dài box GPT tách → độ dài thành thuộc tính (phiên 32)
**Kế hoạch:** bước 2 + 8 · ALN-222 · QĐ 213 · [EXP-065 §8.2](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) · [nguồn](../../source/20261109_andy_aln_qd213_gop_gouge_vao_scratch.md)
Andy định nghĩa gouge = sâu hơn, to hơn scratch, nhẹ hơn crushed (dập), mất vật liệu. Đo 87 gouge vs 248 long scratch (nhóm Andy chia lại 09/11, 50 ảnh chuyển — khoá `nhom_andy_v1_20261109.csv`), KTC bootstrap cụm video: dấu hiệu sâu 0,53–0,57 · mất vật liệu 0,52–0,54 · bề rộng 0,70 (gouge còn hẹp hơn) → không chênh → gộp. Cùng lượt §8.1: 12 ảnh scratch → abrasion nằm giữa 2 nhóm → abrasion là thang mức độ (QĐ 212). Không đổi Hydro / train / thư mục Andy.
Hình: [figs/SC-20261109-26_QD213/](figs/SC-20261109-26_QD213/) — hộp gouge vs scratch theo 11 đặc tính; tiêu đề xanh = TÁCH (chỉ độ dài box), đen = không tách.

![gouge vs scratch](figs/SC-20261109-26_QD213/gouge_vs_scratch.png)

<a id="sc-20261109-25"></a>
### SC-20261109-25 — **CA-040: số đo pixel V0 (viền sáng tách dơ ↔ scratch) báo sớm, cách đo sai** — bắt nhầm bóng khe sợi, sót cụm xước rõ; T2-S7 ghi "chưa dùng được" (phiên 32)
**Kế hoạch:** bước 8 · ALN-222 · [EXP-065 §8.0](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md)
Andy hỏi hình F082 "vì sao vết rất nhỏ mà box rất lớn, thuật toán nào vẽ" → box xanh = máy RF-DETR `p23`; số = `pixel_vet.py` (bản đầu vẽ chữ nhật bao cụm nghiêng). Vẽ lại đúng pixel: vết 7 · 9 · 12 · 13 · 18 · 24 là bóng mép khe sợi; cụm xước trong box máy bên trái không được đếm. Khắc phục: che khe sợi theo dải, dò đường mảnh sáng + tối có hướng, kiểm trên vết Andy đánh số trước khi báo số.
Hình: [figs/SC-20261109-25_CA040/](figs/SC-20261109-25_CA040/) — viền màu = pixel thuật toán tách; nét trắng đứt = vùng đo; xanh dương = box máy.

![F082](figs/SC-20261109-25_CA040/F082_vet_pixel_ve_lai.png)

<a id="sc-20261109-24"></a>
### SC-20261109-24 — **QĐ 212: duyệt EXP-065 + định nghĩa abrasion (Andy):** ma sát cáp cạ vật khác, càng to càng sáng càng nặng; LineVue đốm sáng không đều thành cụm → 1 box lớn; model bắt cả sáng nhẹ (phiên 32)
**Kế hoạch:** bước 8 · ALN-222 · QĐ 212 · [EXP-065](../../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) · [nguồn](../../source/20261109_andy_aln_qd212_duyet_exp065_dinh_nghia_abrasion.md)
Khảo sát thống kê ≥ 30 mẫu / tình huống bề mặt LineVue (C1 thô nhám · C2 chấm 2 biên · C3 đen / dơ / deposit / scratch · C4 sáng nhẹ ↔ abrasion · C5 dày đặc · C6 weld LineVue phồng dọc sợi), seed = chỗ Andy đã đánh số ở EXP-045 + nhãn Andy RPT-030 v3. Đối chiếu bảng F1 08/11: 8 ô `abrasion_nhe` (6 ô máy bắt sáng nhẹ dưới ngưỡng) · F147 Andy 1 box trùm 4 mảng sáng, máy chia nhỏ (IoU 0,26) — khớp lời Andy. GPU máy, 0 USD, không đổi vận hành.
Hình: [figs/SC-20261109-24_EXP065/](figs/SC-20261109-24_EXP065/) — trái: F147 Andy 1 box đỏ trùm 4 mảng sáng (abrasion), máy chia nhiều box xanh; phải: máy bắt đốm sáng nhẹ dọc sợi (`abrasion_nhe`, chưa phải lỗi).

![F147](figs/SC-20261109-24_EXP065/F147_abrasion_box_lon_trum_cum.png)
![sáng nhẹ](figs/SC-20261109-24_EXP065/abrasion_nhe_may_bat_sang_nhe.png)

<a id="sc-20261109-23"></a>
### SC-20261109-23 — **Tổng kết phiên 31:** RESET đo lại nền (QĐ 209–211) · EXP-062 ĐẠT · EXP-063 KHÔNG ĐẠT · EXP-064 vỡ mảnh ĐẠT · tư vấn GPT + Copilot · **chuẩn kỹ thuật chung Hydro + LineVue** (REF-018 v0.3 + bảng YAML → Excel 64 dòng, đặc tính 16 × 7 lớp) · 48 tin · 0 USD · 1246 test · chưa commit
**Kế hoạch:** bước 8 · ALN-216 / 217 / 218 / 219 / 220 / 221 · [ALN-SES-20261109-31](../../sessions/2026-11/ALN-SES-20261109-31.md) · [REF-018](../../references/ALN-REF-018_20261109_DAC_TA_KY_THUAT_LOI_VA_TEN_LOP.md)
Ba thử nghiệm chẩn đoán chỉ ra 2 nút thắt: RF xếp hạng điểm kém (rác ≈ vết) và vỡ mảnh (Q4 62 %, trần gộp −32 %); train lại lần 4 không thắng `p23`. Bảng chuẩn kỹ thuật chung: khảo sát toàn bộ nhãn Hydro + LineVue theo sợi → Hydro vẽ box to hơn nhiều lần; cỡ box không tách rác nhưng dáng box + độ đồng hướng vân tách crushed ↔ scratch (Hydro 0,84–0,89). Việc kế: nghiệm thu B0 trên E3 + Q4 → bàn giao L1 → gộp mảnh.
Hình: [figs/SC-20261109-23_SES31/](figs/SC-20261109-23_SES31/) — trái: lý do trượt IoU (đỏ = vỡ mảnh); phải: nội dung trong box crushed vs scratch (độ đồng hướng vân tách tốt nhất).

![ses31](figs/SC-20261109-23_SES31/exp064_ly_do.png)

![ses31b](figs/SC-20261109-23_SES31/noi_dung_crushed.png)

<a id="sc-20261109-22"></a>
### SC-20261109-22 — **CONS-064 tư vấn sau EXP-064:** đồng ý gộp mảnh là P0, giữ B0 làm baseline; nhưng đề xuất lại "train lại trên nhãn QĐ 138" (= EXP-063 đã KHÔNG ĐẠT), KPI Q4 ≤ 2,5 / R tâm ≥ 0,85 vượt cả trần oracle, và không đặt mốc nghiệm thu / bàn giao (phiên 31)
**Kế hoạch:** bước 8 · CT-027 · ALN-219 · [ALN-CONS-064](../../consultations/ALN-CONS-064_20261109_CONSULTATION_REPORT_TU_VAN_SAU_EXP064.md)
Một bản trả lời (Andy nêu GPT + Copilot, tệp không ghi tên). 11 ý đối chiếu: nhận 6 (gộp mảnh P0 · trần ≠ thực · chỉ số gộp nhầm · baseline B0 · ràng buộc · thứ tự rule sau), không nhận 1 (Chương trình 2 = EXP-063), sửa 2 (KPI · "18 vết"), chờ Andy 2 (hard negative · người vẽ GT video mới). Claude đề xuất: nghiệm thu B0 trên E3 + Q4 trước → gộp mảnh ngay sau.
Hình: [figs/SC-20261109-22_CONS064/](figs/SC-20261109-22_CONS064/) — trần T2 Q4 2,83 thao tác: KPI tư vấn ≤ 2,5 thấp hơn cả trần này.

![cons064](figs/SC-20261109-22_CONS064/exp064_bien_doi.png)

<a id="sc-20261109-21"></a>
### SC-20261109-21 — **QĐ 211 + EXP-064 DONE — ĐẠT (Đ8 chẩn đoán):** máy đúng chỗ mà trượt IoU 0,3 chủ yếu do **VỠ MẢNH** (Q4 62 %, 3,75 box / vết) + box ngắn (29 %); lỗi thước 1,5 %. Trần gộp đúng mảnh: Q4 4,19 → 2,83 thao tác (−32 %), P@0,3 0,159 → 0,318; phóng box đều không lợi (phiên 31)
**Kế hoạch:** bước 8 · ALN-218 · QĐ 211 · [EXP-064](../../../../experiments/ALN-EXP-064_20261109_QUY_UOC_CO_BOX/README.md) · [nguồn](../../source/20261109_andy_aln_qd211_duyet_exp064.md)
CPU, dự đoán đã lưu B0 `p23`, 0 USD. Phần A: lý do lệch hình pilot L1 41 % · L3 38 % · L2 6 %; Q4 L1 62 % · L3 29 % · L2 1,5 %. Phần B (Δ thao tác vs B0, mọi KTC < 0): trần T1 đúng cỡ −0,59 pilot / −0,68 Q4; trần T2 gộp mảnh −0,57 / −1,36; T3 phóng × 1,25 (k chọn pilot) −0,0 / −0,07 (< MDE) → bỏ. Đây là đòn bẩy lớn nhất tìm được trong đợt — nhưng T1 / T2 là trần (dùng GT). Đề xuất EXP sau: gộp mảnh không đáp án (khe giữa mảnh > 0,5 sợi), chờ Andy + QĐ luật kết luận. Báo cáo Word cùng lượt.
Hình: [figs/SC-20261109-21_EXP064/](figs/SC-20261109-21_EXP064/) — trái: đỏ = vỡ mảnh chiếm đa số; phải: cột T2 Q4 thấp nhất.

![064](figs/SC-20261109-21_EXP064/exp064_ly_do.png)

<a id="sc-20261109-20"></a>
### SC-20261109-20 — **EXP-063 DONE — KHÔNG ĐẠT (Đ2):** train lại `p23` trên nhãn QĐ 138 làm điểm RF vết thật +0,056 nhưng rác cũng tăng → qua B0 thao tác pilot 4,63 → 5,11 (+10 %) · Q4 4,19 → 4,83 (+15 %); giữ `p23_hydro1_s0` + B0 (phiên 31)
**Kế hoạch:** bước 8 · ALN-217 · CT-026 · QĐ 210 · [EXP-063](../../../../experiments/ALN-EXP-063_20261109_TRAIN_LAI_NHAN_QD138/README.md)
Đổi **một** thứ so `p23` (nhãn: 21 box crushed → long scratch ở 10 ảnh + 12 vết audit), cùng công thức, 18 model (OOF pilot 5 fold × 3 seed + cả pilot × 3 seed), GPU máy Andy, 0 USD. Điểm RF trên vết pilot: tất cả +0,056 [0,027 · 0,084] · crushed (QĐ 138) +0,049 [0,010 · 0,093] · vết yếu +0,076. Nhưng đường C0b dịch phải (cần nhiều thao tác hơn cho cùng R tâm), P@0,3 ở cùng thao tác không cao hơn; qua B0 / S3 tệ hơn ở mọi seed (3 / 5 KTC > 0). Luật §2.5: không đạt A, nghiêng C. Lần train lại thứ 4 không thắng `p23` (sau EXP-049 / 050 / 051). Sự cố chạy: guard R20 (valid có P17 / P19) → sửa; khoá tệp Windows ở `moi_s1_full` sau khi train xong → nhận `last.ckpt` đủ epoch. Cộng dồn toàn chặng không đổi: tốt nhất vẫn S3 −36 % pilot / −32 % Q4 so điểm xuất phát.
Hình: [figs/SC-20261109-20_EXP063/](figs/SC-20261109-20_EXP063/) — cam (moi) nằm dưới / phải đường xanh (p23) = tệ hơn; ô vuông = B0, tam giác = S3.

![063](figs/SC-20261109-20_EXP063/exp063_duong_cong.png)

<a id="sc-20261109-19"></a>
### SC-20261109-19 — **QĐ 210 + EXP-062 DONE (phần CPU):** RF trước rule không tốt hơn B0 ở cùng thao tác — nút thắt là điểm tin cậy RF + cỡ box máy, không phải hậu xử lý chặn; EXP-063 (Đ2) đang train GPU (phiên 31)
**Kế hoạch:** bước 8 · ALN-216 · ALN-217 · QĐ 210 · [EXP-062](../../../../experiments/ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) · [EXP-063](../../../../experiments/ALN-EXP-063_20261109_TRAIN_LAI_NHAN_QD138/README.md) · [nguồn](../../source/20261109_andy_aln_qd210_duyet_exp062_063.md)
**Nội dung:** Andy "DUYỆT. CHẠY ĐI" → QĐ 210 duyệt cả 2 README, chạy song song. EXP-062 (CPU, dự đoán đã lưu): ở cùng thao tác, RF bỏ hết rule không cho recall cao hơn B0 (pilot B0 nằm trên đường, Q4 trên đường) → RF **thấy** vết (ngưỡng 0,10: R tâm 0,84 / 0,95) nhưng xếp hạng kém (phải xoá 8,7 / 13,3 box / ảnh). Vết mất hẳn chủ yếu ở top-7 (pilot) / gate theo ảnh (Q4); lệch hình ở IoMin / U2; cuối B0 ~22–24 % vết mất hẳn. 4 checkpoint gần trùng. S3 dưới mức đo được (MDE ~0,18–0,28 / ảnh với 15 video). Vùng dày đặc đáng kể ở Q4 (−0,44 xoá / ảnh nếu chấm vùng). Bước ③ cộng dồn = top-7 (V0). Video chưa dùng: chỉ `inspection_09` / `_14` (chưa GT). EXP-063 train 20 model trên GPU máy Andy (~2,5 giờ). 0 USD.
**Bổ sung v1.1 (đóng EXP-062):** C0a suy luận lại `p23` không NMS (GPU) — áp NMS 0,5 khớp bản đã lưu ở mọi ảnh; NMS 0,5 gần như không mất vết (R tâm chênh ≤ 0,007, bỏ ~2 / 3 box trùng) → kết luận giữ. Kế tiếp theo kế hoạch: Đ8 [EXP-064](../../../../experiments/ALN-EXP-064_20261109_QUY_UOC_CO_BOX/README.md) v0.1 DRAFT chờ Andy duyệt (ALN-218).
Hình: [figs/SC-20261109-19_EXP062/](figs/SC-20261109-19_EXP062/) — trái: đường RF (xanh) theo ngưỡng; sao đỏ = B0 ở trên / trên đường → bỏ rule không lợi. Phải: cột đỏ = vết mất hẳn qua từng bước.

![062](figs/SC-20261109-19_EXP062/exp062_duong_cong.png)

<a id="sc-20261109-18"></a>
### SC-20261109-18 — **RPT-035 tổng kết cải tiến nháp:** thao tác người −33 % pilot / −29 % Q4 so nháp thô 07/11 (−36 % / −32 % với ứng viên S3) · P@0,3 +50 % · R tâm pilot −0,10 (phiên 31)
**Kế hoạch:** bước 8 · ALN-216 · [ALN-RPT-035](../../reports/ALN-RPT-035_20261109_TONG_KET_CAI_TIEN_NHAP/README.md)
**Nội dung:** Andy hỏi vì sao cải tiến nhiều mà báo cáo thấp. Truy lại toàn chuỗi cùng thước (IoU 0,3, GT gốc): ① U2 thô 6,93 thao tác / ảnh pilot → ② gộp vết dài 0,5 sợi 5,72 → ③ B0 (top-7 + lọc dải cáp, có từ QĐ 131) 4,63 → ④ S3 4,46. ≈ 90 % cải tiến đến từ ② + ③ (hình học + cách người vẽ); 11 thử nghiệm 08–09/11 thêm ~5 %; train lại không thắng. Báo cáo trước trông thấp vì chỉ so cấu hình liền trước + luật chặt + EXP-044 đo điểm làm việc khác B0 không ghi chú. Đề xuất chốt `p23_hydro1_s0` + B0 làm mốc CKP-20261109; S3 ứng viên — Andy quyết.
Hình: [figs/SC-20261109-18_RPT035/](figs/SC-20261109-18_RPT035/) — trái: thao tác đi xuống là tốt; giữa: precision đi lên; phải: R tâm pilot giảm là cái giá.

![rpt035](figs/SC-20261109-18_RPT035/tien_do_cong_don.png)

<a id="sc-20261109-17"></a>
### SC-20261109-17 — **QĐ 209: RESET** — tạm dừng thêm rule hậu xử lý; kế hoạch đo lại nền EXP-062 v0.1 DRAFT gửi GPT cross-check (phiên 31)
**Kế hoạch:** bước 8 · ALN-216 · QĐ 209 · [EXP-062](../../../../experiments/ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) · [nguồn](../../source/20261109_andy_aln_qd209_reset_do_lai_nen.md)
**Nội dung:** Andy hỏi vì sao EXP-048 → 061 cải tiến đều không đạt. Phân tích (Claude + GPT.md): pipeline chặn box đúng (gate theo ảnh + top-7 mất ~½ vết, U2 mất thêm) · nhãn chưa ổn (GT thiếu, crushed đổi định nghĩa) · **luật kết luận do Claude đặt vượt cỡ mẫu** (Q4 30 ảnh / 55 vết, ~15 video; S3 cận trên KTC = 0,00 vẫn "chưa đủ") · train lại bị chấm qua pipeline đang chặn. QĐ 209: đóng băng rule mới; EXP-062 đo detector thô (đường đánh đổi) · sổ tổn thất từng bước · danh sách audit · cỡ hiệu ứng nhỏ nhất đo được · kiểm kê video độc lập → đề xuất luật kết luận theo cỡ mẫu. Chưa duyệt chạy (QĐ 109).
**Cập nhật cùng ngày — GPT cross-check v0.1 → v0.2:** GPT đồng ý RESET, yêu cầu sửa trước khi duyệt; nhận cả 21 ý (bảng §9 README): đường cong RF tách C0a không NMS (cần suy luận lại — dự đoán đã lưu đã qua NMS 0,5 giữa ô) / C0b · sổ **thay đổi** đại diện 4 trạng thái (mất hẳn · lệch hình · đại diện IoU · bị gộp) — sửa diễn đạt "mất ~½ vết" (theo tâm chỉ 55 → 45) · MDE tách độ bất định ghép cặp cụm video + MDE dự kiến · luật kết luận A / B / C / D thay "cùng chiều, không hại". Chờ GPT kiểm v0.2 → Andy duyệt.
Hình: [figs/SC-20261109-17_QD209/](figs/SC-20261109-17_QD209/) — số liệu EXP-053 (p23, Q4 55 vết): đường đỏ = vết còn box IoU 0,3 sau từng bước; tụt mạnh nhất ở gate + IoMin + top-7 → lý do RESET đo detector thô.

![qd209](figs/SC-20261109-17_QD209/ton_that_tung_buoc.png)

<a id="sc-20261109-16"></a>
### SC-20261109-16 — Tổng kết phiên 30 (08–09/11, ~45 tin): 15 QĐ (194–208) · 12 EXP DONE · 1 tư vấn · 0 CA · test 1198 → 1228 · chưa commit
**Kế hoạch:** bước 8 · ALN-199 / ALN-209 · [ALN-SES-20261109-30](../../sessions/2026-11/ALN-SES-20261109-30.md) · [ALN-RPT-034](../../reports/ALN-RPT-034_20261109_BAO_CAO_THU_NGHIEM_PHIEN30/README.md)
**Nội dung:** Lọc rác vòng 2 (DINOv2) chưa đủ · kiểm GO / NO-GO train (RPT-033) · 3 lượt train lại RF-DETR (EXP-049 / 050 / 051) đều không thắng `p23_hydro1` · chẩn đoán: gate theo ảnh + top-7 là nghi phạm chính (EXP-053) · chuỗi hậu xử lý EXP-054 → 061: cấu hình an toàn tốt nhất **S3** (RF ≥ 0,10 + U2 giữ RF) Q4 4,19 → 3,99, chưa đủ bằng chứng · box GPT độc quyền là rác chính nhưng chứa vết RF thấy yếu · lớp RF không tách crushed. QĐ 201: chỉ máy Andy, 0 USD. Chờ Andy: dùng S3 làm cấu hình tạm? hướng tiếp (train lại trên nhãn QĐ 138 / tạm dừng).
Hình: [figs/SC-20261109-16_TONG_KET_P30/](figs/SC-20261109-16_TONG_KET_P30/) — cách đọc: cột thấp hơn đường xám (B0 4,19) là tốt hơn; đỏ = train lại, xanh = hậu xử lý.

![p30](figs/SC-20261109-16_TONG_KET_P30/p30_thao_tac_q4.png)

<a id="sc-20261109-15"></a>
### SC-20261109-15 — **EXP-061 DONE: KHÔNG ĐẠT** — đổi box GPT độc quyền lấy box RF yếu cứu 9 / 15 vết ở pilot nhưng không lặp lại trên Q4; lớp RF không dùng được (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · QĐ 208 · [EXP-061](../../../../experiments/ALN-EXP-061_20261109_KHOI_PHUC_RF_YEU/README.md)
**Nội dung:** Chạy lại suy luận RF trên GPU máy để lấy lớp: box và điểm khớp 100 % bản cũ, nhưng lớp dự đoán không tách được crushed → bỏ thử ngưỡng riêng crushed. Thay box GPT không có RF đỡ bằng box RF điểm thấp cùng chỗ: pilot giảm thêm 0,33 thao tác / ảnh so cấu hình an toàn S3, giữ lại 9 / 15 vết, precision tăng — nhưng thêm 1 box gộp nhầm 2 vết và recall theo tâm sát giới hạn → trượt luật; trên Q4 gần như không đổi. Kết luận chuỗi 053–061: hậu xử lý đã gần hết dư địa; cấu hình an toàn tốt nhất có bằng chứng là S3 (EXP-059); bước lớn hơn cần detector chấm điểm / phân lớp tốt hơn.
Hình: [figs/SC-20261109-15_EXP061/](figs/SC-20261109-15_EXP061/) — cách đọc: điểm xanh lá (B2) nằm giữa xanh dương (S3) và đỏ (bỏ hết GPT độc quyền) ở pilot; ở Q4 gần trùng S3.

![061](figs/SC-20261109-15_EXP061/exp061_b2.png)

<a id="sc-20261109-14"></a>
### SC-20261109-14 — **QĐ 208**: EXP-061 thử thay box GPT độc quyền bằng box RF yếu cùng chỗ + ngưỡng riêng crushed (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 208](../../source/20261109_andy_aln_qd208_exp061.md) · [EXP-061](../../../../experiments/ALN-EXP-061_20261109_KHOI_PHUC_RF_YEU/README.md)
**Nội dung:** GPT đề xuất thiết kế EXP-061; Claude sửa 3 điểm (phải bỏ box GPT độc quyền thì mới đo được; box RF yếu phải được cứu trước bước cắt 7 box; dự đoán RF đã lưu không ghi lớp nên phải chạy lại suy luận trên GPU máy, kiểm khớp với bản cũ). Andy duyệt. Mục tiêu: giữ phần giảm thao tác của việc bỏ box GPT độc quyền (−0,3 đến −0,7 / ảnh) mà không mất vết. 0 USD, không gọi GPT, không train.
Hình: [figs/SC-20261109-14_QD208/](figs/SC-20261109-14_QD208/) — cách đọc: phần vàng (RF thấy yếu) là các vết EXP-061 cố cứu.

![060](figs/SC-20261109-14_QD208/exp060_vet_gpt.png)

<a id="sc-20261109-13"></a>
### SC-20261109-13 — **EXP-059 + EXP-060 DONE**: gộp 2 sửa an toàn giảm ~0,2 thao tác / ảnh không mất vết (chưa đủ bằng chứng) · vết chỉ GPT bắt là **crushed mà RF thấy nhưng chấm điểm thấp** (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · QĐ 207 · [EXP-059](../../../../experiments/ALN-EXP-059_20261109_GOP_SUA_AN_TOAN/README.md) · [EXP-060](../../../../experiments/ALN-EXP-060_20261109_VET_CHI_GPT_BAT/README.md)
**Nội dung:** Offline, 0 USD. (1) Gộp lọc RF ≥ 0,10 + luật U2 giữ RF: pilot 4,63 → 4,46, Q4 4,19 → 3,99 thao tác / ảnh, precision tăng, Q4 không mất vết; lợi chủ yếu ở ảnh "good" — đúng chiều cả 2 tập nhưng khoảng tin cậy chạm 0 → chưa đủ bằng chứng theo luật; đổi cấu hình là Andy quyết. (2) 18 vết chỉ GPT bắt: 15 vết RF **có** box ôm vết (IoU tới 0,8) nhưng điểm < 0,30, chỉ 3 vết RF không có box; 11 / 18 là crushed. → Còn đường tăng recall không cần dữ liệu mới: giữ box RF điểm thấp khi GPT cùng chỗ, hoặc ngưỡng riêng cho crushed.
Hình: [figs/SC-20261109-13_EXP059_060/](figs/SC-20261109-13_EXP059_060/) — cách đọc: trái (EXP-059) — cột xanh (ảnh good) thấp dần khi thêm sửa; phải (EXP-060) — phần vàng (RF thấy yếu) chiếm đa số.

![059](figs/SC-20261109-13_EXP059_060/exp059_theo_loai.png)

![060](figs/SC-20261109-13_EXP059_060/exp060_vet_gpt.png)

<a id="sc-20261109-12"></a>
### SC-20261109-12 — **QĐ 207**: gộp 2 sửa an toàn (EXP-059) + tìm hiểu các vết chỉ GPT bắt (EXP-060) (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 207](../../source/20261109_andy_aln_qd207_gop_an_toan_va_vet_gpt.md) · [EXP-059](../../../../experiments/ALN-EXP-059_20261109_GOP_SUA_AN_TOAN/README.md) · [EXP-060](../../../../experiments/ALN-EXP-060_20261109_VET_CHI_GPT_BAT/README.md)
**Nội dung:** GPT (bản 40 dòng) đề xuất thử sửa U2 + bỏ GPT độc quyền — Claude cho thấy đã chạy ở EXP-056 (không bù được vết). Andy chọn làm cả hai hướng tiếp: (1) gộp lọc RF ≥ 0,10 với luật U2 giữ RF, đo thêm thao tác theo loại ảnh và số box gộp nhầm 2 vết; (2) trích các vết mà chỉ GPT bắt được, xem lớp, cỡ và RF có thấy yếu không — để quyết hướng tăng recall của detector. Offline, 0 USD.
Hình: [figs/SC-20261109-12_QD207/](figs/SC-20261109-12_QD207/) — cách đọc: điểm đỏ (bỏ GPT độc quyền) ít thao tác nhưng mất vết; EXP-060 tìm xem đó là vết gì.

![U2](figs/SC-20261109-12_QD207/exp056_u2.png)

<a id="sc-20261109-11"></a>
### SC-20261109-11 — **EXP-056 DONE**: sửa U2 an toàn nhưng lợi nhỏ; không bù được vết mất khi bỏ GPT độc quyền → đòn bẩy lớn còn lại nằm ở **recall của detector** (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · QĐ 206 · [EXP-056](../../../../experiments/ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/README.md)
**Nội dung:** Offline, 0 USD. 52 box RF trúng vết bị U2 loại: 43 ca vết vẫn có box GPT đại diện (chỉ xấu hình học), 9 ca mất hẳn vết. Luật "giữ box RF lớn khi nó chứa mảnh GPT" (Ur) không mất vết ở cả pilot và Q4, giảm thao tác ~0,04 / ảnh — đúng chiều nhưng chưa đủ bằng chứng. Ghép với bỏ box GPT độc quyền vẫn mất ~6 vết / seed ở pilot → các vết đó RF không thấy, không phải do U2. Kết luận chung 054–056: hậu xử lý an toàn chỉ còn lợi nhỏ (~0,2 thao tác / ảnh nếu gộp); muốn giảm mạnh (−0,3 đến −0,7) phải để detector RF bắt được vết mà hiện chỉ GPT bắt.
Hình: [figs/SC-20261109-11_EXP056/](figs/SC-20261109-11_EXP056/) — cách đọc: trái — phần đỏ là ca U2 làm mất hẳn vết; giữa / phải — các điểm đỏ (có bỏ GPT độc quyền) ít thao tác nhưng rơi dưới vạch recall ở pilot.

![U2](figs/SC-20261109-11_EXP056/exp056_u2.png)

<a id="sc-20261109-10"></a>
### SC-20261109-10 — **EXP-055 DONE: KHÔNG ĐẠT** — bỏ box GPT độc quyền giảm thao tác rõ ở cả 2 tập nhưng mất vết; luật "giữa dải cáp" chỉ đúng trên pilot (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · QĐ 206 · [EXP-055](../../../../experiments/ALN-EXP-055_20261109_LOC_GPT_DOC_QUYEN/README.md)
**Nội dung:** Offline, 0 USD. Chọn trên pilot ra luật "giữ box GPT độc quyền nếu nằm giữa dải cáp" (pilot −0,22 thao tác / ảnh, đạt), nhưng trên Q4 luật này không bỏ box nào → vô tác dụng. Bỏ **hết** box GPT không có RF đỡ giảm thao tác ở cả hai tập (pilot 4,63 → 3,94 · Q4 4,19 → 3,86), precision tăng, rác / ảnh giảm — nhưng mất vết theo tâm (pilot ~6 vết / seed, Q4 ~1). Kết luận: GPT độc quyền vừa là nguồn rác lớn vừa bắt được vài vết RF bỏ sót → cần RF giữ được box đúng (EXP-056 sửa U2) rồi thử kết hợp.
Hình: [figs/SC-20261109-10_EXP055/](figs/SC-20261109-10_EXP055/) — cách đọc: điểm đỏ (bỏ hết GPT độc quyền) lệch trái nhất (ít thao tác) nhưng ở pilot rơi dưới vạch giới hạn recall.

![nhánh](figs/SC-20261109-10_EXP055/exp055_nhanh.png)

<a id="sc-20261109-09"></a>
### SC-20261109-09 — **QĐ 206**: lọc box GPT "độc quyền" (EXP-055) rồi sửa U2 (EXP-056); vì sao precision pilot > Q4 (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 206](../../source/20261109_andy_aln_qd206_exp055_056.md) · [EXP-055](../../../../experiments/ALN-EXP-055_20261109_LOC_GPT_DOC_QUYEN/README.md)
**Nội dung:** Andy hỏi vì sao precision pilot (0,33) gấp đôi Q4 (0,16). Claude đo: số box rác mỗi ảnh gần bằng nhau (pilot 3,6 · Q4 4,0); Q4 có 60 % ảnh "good" và chỉ 1,8 vết / ảnh (pilot 3,3) → precision thấp chủ yếu do ít vết để trúng, không phải máy kém hơn; thước thiếu vết là lý do thứ hai. Từ nay báo thêm box rác / ảnh tách ảnh "good" / có lỗi. Andy chọn phương án B (GPT + Claude): EXP-055 lọc box GPT không có RF đỡ (71 % là rác) theo vài tín hiệu khoá trước, chọn trên pilot, chấm Q4 một lần; sau đó EXP-056 sửa U2. Offline, 0 USD.
Hình: [figs/SC-20261109-09_QD206/](figs/SC-20261109-09_QD206/) — cách đọc: cột "GPT độc quyền" gần như toàn đỏ — mục tiêu của EXP-055.

![nguồn](figs/SC-20261109-09_QD206/exp054_nguon.png)

<a id="sc-20261109-08"></a>
### SC-20261109-08 — **QĐ 205** + **EXP-054 DONE**: lọc RF theo box cải thiện nhỏ (chưa đủ bằng chứng) · box GPT "độc quyền" 71 % là rác · U2 bỏ 52 box RF trúng vết (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 205](../../source/20261109_andy_aln_qd205_exp054_precision_theo_nguon.md) · [EXP-054](../../../../experiments/ALN-EXP-054_20261109_PRECISION_THEO_NGUON/README.md)
**Nội dung:** Andy "đồng ý làm ngay". Chạy offline trên CPU, 0 USD, không gọi GPT. Chọn ngưỡng lọc box RF trên dữ liệu pilot (không dùng Q4): ngưỡng 0,1 giảm thao tác nhẹ ở cả pilot (−0,13 / ảnh), Q4 (4,19 → 4,03) và video `_09` (bớt 2 box thừa, vẫn trúng 17 / 23 điểm) — đúng chiều nhưng khoảng tin cậy chạm 0 → **chưa đủ bằng chứng**, chưa đổi cấu hình. Phân tích nguồn: box GPT không có RF nào đỡ thì **71 % không trúng vết**; quy tắc U2 bỏ **52 box RF trúng vết**. Hai chỗ này là đòn bẩy tiếp theo. Bản dựng lại pipeline trên `_09` lệch 6 box so bản gốc — cần truy trước khi dùng `_09` làm nghiệm thu chính thức.
Hình: [figs/SC-20261109-08_EXP054/](figs/SC-20261109-08_EXP054/) — cách đọc: trái — phần đỏ là box không trúng; cột "GPT độc quyền" gần như toàn đỏ. Phải — siết ngưỡng box giảm thao tác nhưng R tâm (cam) tụt nhanh sau 0,1.

![nguồn](figs/SC-20261109-08_EXP054/exp054_nguon.png)

<a id="sc-20261109-07"></a>
### SC-20261109-07 — **QĐ 204** + **EXP-053 chẩn đoán offline DONE**: model train lại không kém về phát hiện — nghi phạm chính là **hậu xử lý gate theo ảnh + top-7** (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 204](../../source/20261109_andy_aln_qd204_chan_doan_offline.md) · [EXP-053](../../../../experiments/ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/README.md)
**Nội dung:** Không train, chỉ chạy lại pipeline trên dự đoán đã lưu (CPU, 0 USD). Đọc code thấy "gate 0,3" là cổng **theo ảnh**: ảnh nào có 1 box ≥ 0,3 thì nhận tới 7 box RF bất kể điểm. Model mới tự tin hơn → thêm ~20 % ảnh qua cổng → nhiều box rác hơn. Khi lọc **theo từng box**, 4 model cho đường đánh đổi thao tác ↔ recall gần trùng nhau → train lại không làm phát hiện kém đi; và lọc theo box tốt hơn cổng theo ảnh ở mọi model (vd model cũ: 3,80 thao tác / R tâm 0,75 so cổng chặt hơn 3,84 / 0,70). 12 vết bổ sung là box máy ngắn hơn box Andy ~3 lần; 4 / 12 lệch quy ước. Đề xuất tiếp: chọn ngưỡng theo box cho model cũ trên dữ liệu pilot (không dùng Q4), rồi chấm Q4 một lần.
Hình: [figs/SC-20261109-07_EXP053/](figs/SC-20261109-07_EXP053/) — cách đọc: bên trái (cổng theo ảnh) đường xanh dương (model cũ) cao hơn; bên phải (lọc theo box) các đường gần trùng nhau và lệch trái hơn — lọc theo box ít thao tác hơn ở cùng recall.

![đường đánh đổi](figs/SC-20261109-07_EXP053/exp053_danh_doi.png)

<a id="sc-20261109-06"></a>
### SC-20261109-06 — **EXP-051 (lượt 3, không L01) DONE**: ngang model cũ theo tiêu chí, trung bình kém hơn — **L01 không phải nguyên nhân chính** · Word RPT-034 v0.3 (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · QĐ 202 · [EXP-051](../../../../experiments/ALN-EXP-051_20261109_TRAIN_KHONG_L01/README.md) · [RPT-034 v0.3](../../reports/ALN-RPT-034_20261109_BAO_CAO_THU_NGHIEM_PHIEN30/README.md)
**Nội dung:** Sau 2 lần Windows khoá tệp checkpoint (đã sửa bằng thử lại), lần 3 chạy trọn (~8 phút / seed, máy Andy, 0 USD). Bỏ L01: pipeline tốn 4,82 thao tác / ảnh so model cũ 4,19 — theo tiêu chí là "ngang" (khoảng tin cậy chứa 0 ở 2 / 3 seed) nhưng trung bình vẫn kém, và so lượt 2 (có L01) lúc tốt lúc kém theo seed → bỏ L01 không giúp ổn định. Ba lượt train lại đều chưa thắng model cũ; nguyên nhân nghi ở phần chung (vết bổ sung là box máy · ngưỡng gate · dao động giữa seed). Nhánh A (EXP-052) chờ Andy duyệt. Báo cáo Word cập nhật v0.3.
Hình: [figs/SC-20261109-06_EXP051/](figs/SC-20261109-06_EXP051/) — cách đọc: cột cam (không L01) gần cột xanh lá (có L01) — bỏ L01 không thay đổi nhiều; cả hai vẫn kém cột xanh dương (model cũ) ở thao tác.

![4 model](figs/SC-20261109-06_EXP051/exp051_so_sanh.png)

<a id="sc-20261109-05"></a>
### SC-20261109-05 — **QĐ 203** + **CONS-063** (GPT + GROK): hoàn tất bộ A / B / C, bỏ ô `bat_dinh`, thêm test chấm điểm (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 203](../../source/20261109_andy_aln_qd203_nhanh_a_va_sua_may.md) · [CONS-063](../../consultations/ALN-CONS-063_20261109_CONSULTATION_REPORT_GPT_GROK_SAU_EXP050.md) · [EXP-052](../../../../experiments/ALN-EXP-052_20261109_NHANH_A_PILOT_13VET/README.md)
**Nội dung:** GPT đề xuất tách nguyên nhân bằng 3 nhánh A / B / C — đã có B (đang chạy) và C (EXP-050), chỉ thiếu A. GROK chỉ ra vùng Andy đánh "bất định" đang bị học như nền — Claude kiểm thấy 7 / 69 ô pilot dính, sẽ bỏ ở nhánh A; 13 vết bổ sung không trùng box cũ (149 box đúng). Thêm 5 test tách "đúng tâm nhưng box sai cỡ" với "lệch tâm". Việc người (vẽ lại nhãn, gán video `_14`) không chặn train. README nhánh A chờ Andy duyệt.
Hình: [figs/SC-20261109-05_QD203/](figs/SC-20261109-05_QD203/) — cách đọc: 3 model đã có; nhánh A sẽ cho biết riêng tác dụng của 12 vết Andy xác nhận.

![3 model](figs/SC-20261109-05_QD203/exp050_so_sanh.png)

<a id="sc-20261109-04"></a>
### SC-20261109-04 — **QĐ 202**: train lại lượt 3 không L01 — tách nguyên nhân lượt 1 kém (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 202](../../source/20261109_andy_aln_qd202_train_khong_l01.md) · [EXP-051](../../../../experiments/ALN-EXP-051_20261109_TRAIN_KHONG_L01/README.md)
**Nội dung:** Lượt 1 (thêm 10 ảnh L01) làm model ra nhiều box hơn; nghi do kiểu vẽ L01 (đoạn ngắn, dày). Andy duyệt train lại chỉ với pilot + 12 vết Andy xác nhận + vùng rác pilot (bỏ L01), cùng công thức, 3 seed, máy Andy, 0 USD. Kết quả sẽ cho biết L01 có phải nguyên nhân.
Hình: [figs/SC-20261109-04_QD202/](figs/SC-20261109-04_QD202/) — cách đọc: so 3 model đã có (cũ · lượt 1 · lượt 2) — lượt 3 sẽ thêm cột thứ tư.

![3 model](figs/SC-20261109-04_QD202/exp050_so_sanh.png)

<a id="sc-20261109-03"></a>
### SC-20261109-03 — **EXP-050 train lại lượt 2 (âm khó) DONE: không khác lượt 1**, vẫn kém model cũ · báo cáo tổng hợp **ALN-RPT-034** (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · QĐ 200 · [EXP-050](../../../../experiments/ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/README.md) · [ALN-RPT-034](../../reports/ALN-RPT-034_20261109_BAO_CAO_THU_NGHIEM_PHIEN30/README.md)
**Nội dung:** Cho detector học 22 vùng rác Andy đã gán làm nền (66 ô, ~11 phút / seed, máy Andy, 0 USD). So lượt 1: ít box hơn (4,9 → 4,2 / ảnh khi chỉ detector), precision tăng (0,13 → 0,17), vết theo tâm giữ — **đúng hướng** nhưng khoảng tin cậy chứa 0 → chưa chắc. Pipeline hiện hành vẫn tốn 4,71 thao tác / ảnh so model cũ 4,19 → **giữ model cũ**. Đề xuất tiếp: train không L01 để biết kiểu nhãn L01 có phải nguyên nhân (README riêng). Báo cáo tổng hợp các thử nghiệm phiên 30: ALN-RPT-034.
Hình: [figs/SC-20261109-03_EXP050/](figs/SC-20261109-03_EXP050/) — cách đọc: cột xanh lá (âm khó) tốt hơn cột đỏ (lượt 1) nhưng vẫn kém cột xanh dương (model cũ) ở thao tác.

![3 model](figs/SC-20261109-03_EXP050/exp050_so_sanh.png)

<a id="sc-20261109-02"></a>
### SC-20261109-02 — **EXP-049 train lại lượt 1 DONE: KÉM HƠN model cũ** — thêm ảnh làm detector ra nhiều box hơn, tốn thêm thao tác (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · QĐ 198 · [EXP-049](../../../../experiments/ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) §4 / §5
**Nội dung:** Train lại RF-DETR trên máy Andy (RTX 2060, ~7 phút / seed, 0 USD) với 33 ảnh (thêm 10 ảnh L01 + 13 vết Andy xác nhận). Trên Q4: model mới bắt nhiều vết theo tâm hơn (0,67 → 0,76 khi chỉ detector) nhưng ra **nhiều box hơn** (3,2 → 4,9 / ảnh), precision giảm (0,22 → 0,13) → pipeline hiện hành tốn **4,89 thao tác / ảnh so 4,19** (KTC > 0 ở 2 / 3 seed) → **giữ model cũ**. Chẩn đoán: model mới cho điểm cao hơn (box ≥ 0,3: 2,0 → 4,4 / ảnh) mà ngưỡng giữ nguyên, và học kiểu nhãn L01 (đoạn ngắn, dày). Q4 cùng video ảnh train → chỉ hướng.
Hình: [figs/SC-20261109-02_EXP049/](figs/SC-20261109-02_EXP049/) — cách đọc: cột đỏ (model mới) thấp hơn ở precision, cao hơn ở thao tác → kém hơn dù recall theo tâm tăng nhẹ.

![so sánh](figs/SC-20261109-02_EXP049/exp049_so_sanh.png)

<a id="sc-20261109-01"></a>
### SC-20261109-01 — **QĐ 199** thứ tự train A → B · **QĐ 200** duyệt EXP-050 âm khó (Claude tự chạy qua đêm) (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 199](../../source/20261109_andy_aln_qd199_huong_train_a_roi_b.md) · [nguồn QĐ 200](../../source/20261109_andy_aln_qd200_duyet_exp050_am_kho.md) · [EXP-050](../../../../experiments/ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/README.md)
**Nội dung:** Sau lượt 1, train tiếp theo thứ tự: A — cho detector học các vùng rác Andy đã gán (bụi / mốc / kết cấu) làm nền, nhắm vào phần xoá rác chiếm ~85 % công người; rồi B — cỡ ô / độ phân giải cho vết mảnh. Andy duyệt A rồi đi ngủ; Claude chạy nối sau lượt 1, báo kết quả sáng 09/11. Hướng B cần README riêng Andy duyệt.
Hình: [figs/SC-20261109-01_QD199_200/](figs/SC-20261109-01_QD199_200/) — cách đọc: nhãn audit Andy theo nguồn — nhóm "rác thật" là dữ liệu âm khó của hướng A.

![nhãn audit](figs/SC-20261109-01_QD199_200/nhan_audit_theo_nguon.png)

<a id="sc-20261108-49"></a>
### SC-20261108-49 — **QĐ 198**: train lại RF-DETR lượt 1 ngay, không giao CVAT cho Andy (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 198](../../source/20261108_andy_aln_qd198_train_luot1_khong_cvat.md) · [EXP-049](../../../../experiments/ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md)
**Nội dung:** Claude đã đề xuất (theo GPT) Andy xác minh 30 ảnh video mới + 97 box máy trên CVAT trước khi train. Andy hỏi "vì sao phải quay lại cvat cho andy" — Claude nhận sai (trái QĐ 192). Đổi lại: train ngay với 33 ảnh + 13 vết Andy đã xác nhận, giữ công thức cũ, 3 seed (~30 phút, 0 USD); chấm trên Q4 so model cũ (chỉ hướng); chấm độc lập cuối dùng 10 điểm Andy đã chấm sẵn ở video `_09`. Việc của Andy: không có (chỉ đọc kết quả). Train chính thức toàn bộ cần ~110–130 ảnh nhãn — đến từ các lô Stage 1 máy điền sẵn, người dùng thật xác minh.
Hình: [figs/SC-20261108-49_QD198/](figs/SC-20261108-49_QD198/) — cách đọc: nhãn audit Andy theo nguồn — gồm 13 vết được thêm vào nhãn train lượt 1.

![nhãn audit](figs/SC-20261108-49_QD198/nhan_audit_theo_nguon.png)

<a id="sc-20261108-48"></a>
### SC-20261108-48 — **QĐ 197** + **EXP-048 vòng 2** (DINOv2): **CHƯA ĐỦ** — nhìn nội dung crop không lọc rác tốt hơn hình học, không thắng cấu hình hiện hành (phiên 30)
**Kế hoạch:** bước 8 · ALN-209 · [nguồn QĐ 197](../../source/20261108_andy_aln_qd197_duyet_exp048_2b_v11.md) · [EXP-048 §4b / §5b](../../../../experiments/ALN-EXP-048_20261108_LOC_RAC/README.md)
**Nội dung:** Andy duyệt vòng 2. Chia công bằng theo video (giữ lại từng video). Kết quả trên Q4: bộ lọc nhìn ảnh (DINOv2) cần 5,32 thao tác / ảnh, bộ lọc hình học 5,42, không lọc 5,81, **cấu hình hiện hành 4,19** → DINOv2 không cải thiện chắc chắn (khoảng tin cậy chứa 0), mất 3 vết / 3 seed (crushed, deposit). Chỉ dùng nhãn Andy thì quá ít (37 box). Bài học: rác và vết mảnh trên LineVue trông giống nhau ở cỡ crop → lọc sau detector có trần thấp; hướng tiếp là **detector tốt hơn** (ALN-199) và **nhãn đủ vết**. Không đổi cấu hình.
Hình: [figs/SC-20261108-48_EXP048V2/](figs/SC-20261108-48_EXP048V2/) — cách đọc: các vết thật bị bộ lọc DINOv2 làm mất — vết crushed mảnh trông như sợi bình thường.

![vết bị lọc mất](figs/SC-20261108-48_EXP048V2/v2_vet_bi_loc_N2.png)

<a id="sc-20261108-47"></a>
### SC-20261108-47 — **QĐ 196**: duyệt có điều kiện kế hoạch train lại RF-DETR (ALN-RPT-033 Q1–Q5) · chưa GO train (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 196](../../source/20261108_andy_aln_qd196_duyet_rpt033_q1_q5.md) · [ALN-RPT-033 v0.2](../../reports/ALN-RPT-033_20261108_KIEM_GO_NOGO_ALN199/README.md) §13b
**Nội dung:** Andy duyệt: Hydro chỉ dùng khởi tạo · giữ 4 lớp như model hiện tại để so · thêm 13 vết Andy đã xác nhận vào nhãn train (ghi nguồn) · video `_14` làm tập thử độc lập (30 ảnh, máy điền sẵn, Andy xác minh) · E2 không train. Chưa duyệt lọc rác vòng 2 (Andy muốn xem nội dung §2b). Chưa được train: còn 5 điều kiện (vòng 2 xong · khoá 30 ảnh `_14` · audit vùng chưa vẽ · README ALN-199 · Andy duyệt README).
Hình: [figs/SC-20261108-47_QD196/](figs/SC-20261108-47_QD196/) — cách đọc: nhãn audit Andy theo nguồn — gồm 13 vết được đưa vào nhãn train.

![nhãn audit](figs/SC-20261108-47_QD196/nhan_audit_theo_nguon.png)

<a id="sc-20261108-46"></a>
### SC-20261108-46 — **QĐ 195** + **ALN-RPT-033** kiểm GO / NO-GO train lại RF-DETR (ALN-199): **READY PENDING QĐ** (phiên 30)
**Kế hoạch:** bước 8 · ALN-199 · [nguồn QĐ 195](../../source/20261108_andy_aln_qd195_giu_qd194_kiem_go_nogo_aln199.md) · [ALN-RPT-033](../../reports/ALN-RPT-033_20261108_KIEM_GO_NOGO_ALN199/README.md)
**Nội dung:** Andy giữ thứ tự QĐ 194 và cho kiểm trước khi train. Kết quả kiểm thật: train được **33 ảnh / 136 box** LineVue (pilot 23 sau khi bỏ P17 / P19 + L01 10), thêm được 13 vết Andy đã đánh "vết chưa vẽ" nếu Andy duyệt · 36 ảnh cách ly (task 56) **chưa vẽ** · model đang dùng thật ra là **4 lớp** (khởi tạo Hydro 1 lớp), không phải 1 lớp như kế hoạch ghi · máy chạy được: thử 1 epoch 24 giây, 2,8 GB VRAM, lưu / nạp lại checkpoint · chấm điểm ghép 1-1 đúng · **thiếu tập thử độc lập theo video** (mọi bộ nhãn hiện có cùng 15 video train) → đề xuất dùng video `_14`. Chờ Andy 6 câu.
Hình: [figs/SC-20261108-46_QD195/](figs/SC-20261108-46_QD195/) — cách đọc: nhãn audit Andy theo nguồn — trong đó có các "vết chưa vẽ" đề xuất đưa vào nhãn train.

![nhãn audit](figs/SC-20261108-46_QD195/nhan_audit_theo_nguon.png)

<a id="sc-20261108-45"></a>
### SC-20261108-45 — **QĐ 194**: EXP-048 vòng 2 lọc theo nội dung ảnh (DINOv2) trước, ALN-199 train lại ngay sau · phát hiện Q4 cùng video pilot (phiên 30)
**Kế hoạch:** bước 8 · ALN-209 · ALN-199 · [nguồn QĐ 194](../../source/20261108_andy_aln_qd194_exp048_vong2_dinov2_va_aln199_sau.md) · [EXP-048 v1.1 §2b](../../../../experiments/ALN-EXP-048_20261108_LOC_RAC/README.md)
**Nội dung:** Andy đồng ý kết luận vòng 1 (chưa đổi cấu hình) và cho thử lọc theo nội dung ảnh: 3 nhánh (không lọc · hình học + điểm · DINOv2), thêm P / R @0,5, đếm vết bị lọc mất theo lớp, chia theo video. Muốn thắng cấu hình hiện hành phải bỏ thêm ~¼ số lần xoá rác mà mất ≤ 5 % vết. Claude kiểm thấy **cả 13 video Q4 đều có trong pilot** → vòng 1 không độc lập theo video, số có thể lạc quan; vòng 2 dùng giữ-lại-1-video. ALN-199 (train lại RF-DETR trên pilot + L01 + Hydro, không E3 / Q4 / `_09`) chạy sau vòng 2, trên thước hiện có, đánh giá tách riêng. README §2b DRAFT chờ Andy duyệt.
Hình: [figs/SC-20261108-45_QD194/](figs/SC-20261108-45_QD194/) — cách đọc: nhãn audit Andy theo nguồn — chính là nhãn bộ lọc vòng 2 học.

![nhãn audit](figs/SC-20261108-45_QD194/nhan_audit_theo_nguon.png)

<a id="sc-20261108-44"></a>
### SC-20261108-44 — Tổng kết phiên 29 (08/11): 19 QĐ (175–193) · 046A / 046B / EXP-047 / EXP-048 chạy · đổi sang "máy hỗ trợ, người xác minh"
**Kế hoạch:** bước 8 · [ALN-SES-20261108-29](../../sessions/2026-11/ALN-SES-20261108-29.md)
**Nội dung:** ~45 tin Andy · **QĐ 175–193** · duyệt REF-017 v0.2 · REF-016 v1.4 · EXP-046 v0.7 · EXP-047 v0.7 · EXP-048 · tư vấn CONS-060 / 061 / 062 (GPT) · **CA-037** (sai số dòng đo) · **CA-038** (task vẽ mù trái QĐ 188) · **CA-039** (bỏ phí 5 giờ nhãn Andy, còn mở). Kết quả chạy (0 USD, không GPU, thước cũ — chỉ hướng): 046A vết mất nhiều nhất ở NMS IoMin / U2 · 046B bỏ "chứa = trùng" −20 % thao tác nhưng mất tâm · EXP-047 phép đo đốm không ổn định (N5 trượt) · lọc rác vòng 1 đạt so B3 không gộp nhưng chưa thắng cấu hình hiện hành (5,28 vs 4,19 thao tác / ảnh). Test 1098 → **1198**. Chưa commit. Tiếp: lọc rác theo nội dung ảnh (DINOv2), không giao CVAT cho Andy.
Hình: [figs/SC-20261108-44_TONG_KET_29/](figs/SC-20261108-44_TONG_KET_29/) — cách đọc: vết thước còn được biểu diễn qua từng bước nháp (046A) — nền của mọi thử nghiệm phiên 29.

![L_s](figs/SC-20261108-44_TONG_KET_29/046a_ls_theo_buoc.png)

<a id="sc-20261108-43"></a>
### SC-20261108-43 — **QĐ 193** + **EXP-048 lọc rác (ALN-209) vòng 1**: đạt so B3 không gộp, **chưa thắng B0** (phiên 29)
**Kế hoạch:** bước 8 · ALN-209 · [nguồn QĐ 193](../../source/20261108_andy_aln_qd193_aln209_truoc_aln199_sau.md) · [EXP-048](../../../../experiments/ALN-EXP-048_20261108_LOC_RAC/README.md)
**Nội dung:** Andy đồng ý làm lọc rác trước, chưa đổi cấu hình. Bộ lọc học trên pilot (46 nhãn Andy + 322 nhãn yếu từ thước), không học trên Q4. Trên Q4: so "B3 không gộp" giảm 0,53 thao tác / ảnh, chỉ mất ~1 % vết → đạt tiêu chí. Nhưng so **cấu hình hiện hành**: bắt nhiều vết hơn (R@0,3 0,39 → 0,50) mà **tốn thêm ~1,1 thao tác / ảnh** (4,19 → 5,28) → chưa đạt "nhiều vết hơn + ít thao tác hơn". Bộ lọc mới dùng hình học + điểm, chưa nhìn nội dung ảnh → bước tiếp: đặc trưng ảnh (DINOv2). Không đổi cấu hình.
Hình: [figs/SC-20261108-43_EXP048/](figs/SC-20261108-43_EXP048/) — cách đọc: phần lớn thao tác người là xoá rác — bộ lọc nhắm vào đó.

![nhãn audit](figs/SC-20261108-43_EXP048/nhan_audit_theo_nguon.png)

<a id="sc-20261108-42"></a>
### SC-20261108-42 — 046B chạy (QĐ 192, chỉ hướng): bỏ luật "chứa = trùng" **giảm ~20 % thao tác / ảnh** trên Q4 nhưng **mất vết theo tâm** → chưa đổi cấu hình (phiên 29)
**Kế hoạch:** bước 8 · ALN-212 · [EXP-046 §4.2](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md)
**Nội dung:** 5 nhánh trên dự đoán đã lưu, không cần Andy. Q4 (thước cũ): hiện hành 4,19 thao tác / ảnh · **B3 (NMS + U2 theo IoU) 3,34** (KTC theo video < 0 cả 3 seed), xoá 3,07 → 2,33, P@0,3 0,16 → 0,23, R@0,3 0,39 → 0,45, cứu phần lớn vết bị U2 bỏ (5 / 7–13 mỗi seed) — **nhưng R theo tâm 0,77 → 0,69** (khoảng 4–5 / 55 vết không còn box chạm). Chỉ sửa NMS gần như vô tác dụng (U2 vẫn bỏ box lồng). Theo tiêu chí viết trước: B3 / B4 "có hại" vì mất tâm → **giữ cấu hình hiện hành**; hướng thử tiếp: B3 nhưng không gộp dài các box lồng nhau. Số trên thước cũ — chỉ hướng.
Hình: [figs/SC-20261108-42_EXP046B/](figs/SC-20261108-42_EXP046B/) — cách đọc: vết thước còn được biểu diễn qua từng bước (046A) — 046B nhắm vào bậc NMS và U2.

![L_s](figs/SC-20261108-42_EXP046B/046a_ls_theo_buoc.png)

<a id="sc-20261108-41"></a>
### SC-20261108-41 — **CA-039** + **QĐ 192**: không giao thêm CVAT; máy dùng thẳng 147 nhãn Andy và chạy liền (phiên 29)
**Kế hoạch:** bước 8 · ALN-212 · ALN-209 · ALN-199 · [nguồn QĐ 192](../../source/20261108_andy_aln_qd192_may_chay_lien_khong_cvat.md)
**Nội dung:** Andy đã bỏ ~5 giờ hôm nay gán 147 ô EXP-045 (có vết / không, lỗi gì, ghi chú), nhưng task 59 Claude dựng chỉ dùng 3 ô và bắt Andy xem lại 97 box máy (**CA-039**). Andy: *"thực là chán claude"*. Quyết định: task 59 không bắt buộc; không giao CVAT tới khi Andy yêu cầu; máy dùng nhãn Andy để sửa thước, dạy lọc rác, kiểm NMS / U2; Claude chạy liền 046B → lọc rác → train lại → đo thao tác / ảnh và báo một bảng.
Hình: [figs/SC-20261108-41_CA039/](figs/SC-20261108-41_CA039/) — cách đọc: nhãn audit Andy theo nguồn (GPT / RF) — dữ liệu Andy đã gán, máy dùng trực tiếp thay vì bắt gán lại.

![nhãn audit theo nguồn](figs/SC-20261108-41_CA039/nhan_audit_theo_nguon.png)

<a id="sc-20261108-40"></a>
### SC-20261108-40 — **QĐ 191** + **CA-038**: pilot vẽ lại **có máy điền sẵn** (bỏ vẽ mù) → **CVAT task 59** (phiên 29)
**Kế hoạch:** bước 8 · ALN-197 · [nguồn QĐ 191](../../source/20261108_andy_aln_qd191_pilot_ve_lai_co_may_ho_tro.md) · `scripts/cvat_197.py`
**Nội dung:** Andy *"tại sao andy vẽ mù bao nhiêu lần rồi. máy không hỗ trợ thì làm sao"* — Claude đã tạo task 58 vẽ mù theo chữ QĐ 172 mà không đối chiếu QĐ 188 (**CA-038**; Andy đã vẽ tay từ đầu ≥ 4 lần, ~85 ảnh). Andy *"làm"* → xoá task 58 (rỗng) · task mới **59 / job 59** (project 20): máy điền sẵn **76 box nhãn pilot cũ + 94 box nháp máy U2 + 3 vết EXP-045 thước cũ thiếu** (bỏ trùng) + 8 bất định cũ; box máy là `nhap_may` để Andy đổi lớp hoặc xoá. Khứ hồi 181 / 181 shape; đếm thao tác khi chưa sửa = giữ 173 · 0 thao tác · 97 box máy chờ quyết → phép đếm công người (QĐ 119) đúng. Chấm máy vẫn trên gold E3 vẽ mù.
Hình: [figs/SC-20261108-40_QD191/](figs/SC-20261108-40_QD191/) — cách đọc: số vết thước còn được biểu diễn qua từng bước nháp máy (046A) — nháp U2 giữ được phần lớn vết, nên điền sẵn giúp Andy chỉ sửa thay vì vẽ lại.

![L_s](figs/SC-20261108-40_QD191/046a_ls_theo_buoc.png)

<a id="sc-20261108-39"></a>
### SC-20261108-39 — ALN-197: **task CVAT 58 sẵn** — vẽ lại mù 23 ảnh pilot theo REF-016 v1.4 + Class Card v0.2 (phiên 29)
**Kế hoạch:** bước 8 · ALN-197 · QĐ 172 / 175 / 177 / 180 / 182 · `scripts/cvat_197.py`
**Nội dung:** Andy *"làm"* → công cụ tạo task + 5 test; Andy *"docker on"* → CVAT local project 19 · **task 58 · job 58** (23 ảnh pilot, bỏ P17 / P19, không nháp máy). Nhãn: 7 lớp Hydro + **abrasion** + `bat_dinh` + thẻ `ca_anh` (tình trạng bề mặt · vùng hỗn hợp · vết lớn trong vùng); mỗi box chọn `instance` / `region` và `day_dac`; welded dọc tick `welded_doc`. `parent_region_id` máy tự tính khi đọc. Khứ hồi đọc lại đạt. Đây là việc mở khoá EXP-046B / C và EXP-047 (chuẩn vùng vết + mẫu dương scratch nhỏ).
Hình: [figs/SC-20261108-39_ALN197/](figs/SC-20261108-39_ALN197/) — cách đọc: ca vùng dày đặc nhiều loại — khi vẽ lại, vết rõ để box instance, li ti cùng loại để box region, tick vùng hỗn hợp ở thẻ ảnh.

![F146](figs/SC-20261108-39_ALN197/F146_dai_dien_mix_day_dac_may_tach_tot.png)

<a id="sc-20261108-38"></a>
### SC-20261108-38 — **QĐ 190**: EXP-047 v0.8 DRAFT — so sánh 3 cách tách vùng vết (SAM 3 · làm mượt + ngưỡng · box chỉnh sát) (phiên 29)
**Kế hoạch:** bước 8 · ALN-215 · ALN-197 · [nguồn QĐ 190](../../source/20261108_andy_aln_qd190_exp047_v08_draft_abc.md) · [EXP-047 §2c](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:** Andy xác nhận dừng M0–M4 và cho viết bản so sánh: **A** SAM 3 nhắc theo box + điểm (hướng chính; EXP-030 từng thấy mask SAM phủ cả dải sợi — phải đo "đúng vùng") · **B** làm mượt + ngưỡng cao hơn (xem có cần mô hình tách không) · **C** đo trên box người kéo sát (baseline bắt buộc). Đánh giá 5 tiêu chí: đúng vùng (so box người ôm sát của pilot vẽ lại) · ổn định — **chỉ tính trên ô đã đúng vùng** · độ phủ · số thao tác người · an toàn (sai vùng mà không gắn cờ ≤ 5 %). Kết luận chỉ sau ALN-197. Chưa code, chưa GPU.
Hình: [figs/SC-20261108-38_QD190/](figs/SC-20261108-38_QD190/) — cách đọc: EXP-030 — mask SAM 3 (tím) so với box người (xanh): mask hay phủ cả dải sợi, lý do nhánh A phải được chấm "đúng vùng".

![EXP-030 SAM](figs/SC-20261108-38_QD190/thu_4box_ABC.jpg)

<a id="sc-20261108-37"></a>
### SC-20261108-37 — **QĐ 189** + EXP-047 v0.7 chạy: hết phụ thuộc cỡ box nhưng **cổng N5 FAIL** (nhạy điểm neo) → dừng phân tích đặc trưng (phiên 29)
**Kế hoạch:** bước 8 · ALN-215 · [nguồn QĐ 189](../../source/20261108_andy_aln_qd189_duyet_exp047_v07.md) · [EXP-047 §4.4](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:** Andy *"duyệt"* (58 ô chấm mù + v0.7). Code phép đo mới (box chỉ làm neo, đốm lan ra ngoài box, nền từ cửa sổ) + 6 test đỏ trước. Kết quả 27 ô dev: tương quan cỡ box ↔ chiều dài giảm từ 0,60 xuống **0,08** — đã hết phụ thuộc cỡ box. Nhưng dời điểm neo chỉ 0,25 sợi làm chiều dài / diện tích đổi > 10 % ở 60–87 % ô → **N5 trượt** (cần ≥ 80–90 % ô ổn định). Lý do: mặt cáp có nhiều đốm sát nhau (38 / 49 ô), đốm tách bằng ngưỡng dính theo kết cấu. Theo tiêu chí viết trước: **dừng** M0–M4, không dùng số cũ. Đề xuất sửa: tách vết bằng SAM 3 nhắc theo box / điểm (đã có từ FID-008, cần GPU) — chờ Andy.
Hình: [figs/SC-20261108-37_QD189/](figs/SC-20261108-37_QD189/) — cách đọc: F146 vùng nhiều đốm sát nhau — dời neo một chút là "đốm gần nhất" đổi, nên phép đo bằng ngưỡng điểm ảnh không ổn định.

![F146](figs/SC-20261108-37_QD189/F146_dai_dien_mix_day_dac_may_tach_tot.png)

<a id="sc-20261108-36"></a>
### SC-20261108-36 — **QĐ 188**: EXP-047 — máy đo + đưa bằng chứng, người chỉ xác minh và quyết định (phiên 29)
**Kế hoạch:** bước 8 · ALN-215 · ALN-209 · [nguồn QĐ 188](../../source/20261108_andy_aln_qd188_may_ho_tro_nguoi_quyet.md) · [EXP-047 §2b](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:** Andy *"máy phải hỗ trợ. tôi chỉ verify và quyết định"*. README ghi nguyên tắc: máy tìm vị trí, tự đo, tự kiểm độ ổn định, đề xuất hoặc xếp hạng kèm bằng chứng và mức không chắc; người chỉ xác nhận / sửa; phép đo không tin được thì sửa thuật toán, không bắt người đo. Đầu ra không bắt buộc là ngưỡng. Phân biệt: lượt **đánh giá máy** (58 ô) người chấm mù để đo máy đúng không; lượt **vận hành** người xem bằng chứng máy rồi quyết định.
Hình: [figs/SC-20261108-36_QD188/](figs/SC-20261108-36_QD188/) — cách đọc: một ô trang gán — người chỉ chọn lỗi / không lỗi / bất định, không đo gì.

![ô T001](figs/SC-20261108-36_QD188/T001_1.jpg)

<a id="sc-20261108-35"></a>
### SC-20261108-35 — **QĐ 187**: EXP-047 v0.7 DRAFT — phép đo độc lập box · cổng N5 viết trước · M0–M4 đơn biến trước (phiên 29)
**Kế hoạch:** bước 8 · ALN-215 · [nguồn QĐ 187](../../source/20261108_andy_aln_qd187_viet_exp047_v07_draft.md) · [EXP-047 §2b](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:** Andy cho viết bản sửa phép đo (chưa chạy). Thiết kế: box chỉ cho điểm neo; tìm đốm trong cửa sổ cố định 2 × 2 sợi, chọn đốm gần neo và **ghi cờ** khi có đốm lớn hơn / neo xa / chạm biên (không thay đốm im lặng); đốm được lan ra ngoài box trong dải cáp tới 6 sợi; nền lấy từ cửa sổ. Cổng N5 viết trước: co / giãn box giữ neo ≥ 90 % ô đổi ≤ 10 %, **dời neo ± 0,25 sợi ≥ 80 %**; trượt → dừng. Sau đó mới phân tích từng đặc trưng một (M0–M2) theo video, hướng ngưỡng khoá trước; đa biến chỉ khi có tín hiệu. Chờ Andy duyệt riêng 3 phần trước khi code.
Hình: [figs/SC-20261108-35_QD187/](figs/SC-20261108-35_QD187/) — cách đọc: F141 — vết scratch đứt quãng dọc biên cáp; v0.7 cho đốm lan ra ngoài box nhưng không ra ngoài dải cáp, cửa sổ chạm biên được gắn cờ.

![F141](figs/SC-20261108-35_QD187/F141_dai_dien_linevue_cham_bien_scratch_dut.png)

<a id="sc-20261108-34"></a>
### SC-20261108-34 — **QĐ 186** + EXP-047 kiểm ổn định phép đo: **dài / diện tích phụ thuộc box** (N5 không đạt trên dữ liệu thật) · **CA-037** sai số dòng đo (phiên 29)
**Kế hoạch:** bước 8 · ALN-215 · [nguồn QĐ 186](../../source/20261108_andy_aln_qd186_kiem_on_dinh_song_song.md) · [EXP-047 §4.3](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:** Andy *"đồng ý"* chạy kiểm W0 / W− / W+ song song Andy gán. Kết quả trên 30 ô dev: co / giãn box ± 25–50 % làm **chiều dài đổi > 10 % ở 59–85 % ô, diện tích ở 67–87 %**, cả tương phản 44–70 %; chiều dài tương quan với cỡ box ρ = 0,60. → khác biệt "lỗi dài 2,3 sợi / không lỗi 0,7 sợi" **chưa tin được**; phải đổi cách tìm đốm cho độc lập box (README mới, Andy duyệt). Nhãn Andy gán 58 ô vẫn dùng được. **CA-037:** Claude ghi sai "101 dòng · 50 / 54 dev" — đúng là 60 dòng · 30 / 34; đã sửa.
Hình: [figs/SC-20261108-34_QD186/](figs/SC-20261108-34_QD186/) — cách đọc: F142 — vùng nhiều đốm sát nhau; box to hay nhỏ đổi "đốm lớn nhất" được chọn, nên số đo dài / diện tích đổi theo box.

![F142](figs/SC-20261108-34_QD186/F142_dai_dien_day_dac_li_ti.png)

<a id="sc-20261108-33"></a>
### SC-20261108-33 — **QĐ 185**: lấy mẫu bổ sung EXP-047 phân tầng → **trang gán mù 58 ô sẵn cho Andy** (phiên 29)
**Kế hoạch:** bước 8 · ALN-215 · [nguồn QĐ 185](../../source/20261108_andy_aln_qd185_lay_mau_bo_sung_exp047.md) · [EXP-047 §4.2](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:** Andy chốt: (a) chấm đen ≤ 25 ô · (b) abrasion ≤ 33 ô · (c) scratch nhỏ chờ ALN-197; lấy phân tầng, gán mù, không biến bất định thành âm. Claude dựng: (a) 12 box deposit RPT-030 + 13 đốm tối · (b) 16 box abrasion RPT-030 + 17 đốm sáng; đốm tìm trên dải cáp / quanh box, **không dựa box máy**; mỗi video ≤ 30 % nhóm (13 video mỗi nhóm); bỏ 21 box ảnh cách ly. Trang chỉ có 4 góc xám — không box cũ, không nguồn. **Việc Andy:** mở `runs/ALN-EXP-047/trang/trang_t.html`, chấm lỗi / không lỗi / bất định, tải CSV.
Hình: [figs/SC-20261108-33_QD185/](figs/SC-20261108-33_QD185/) — cách đọc: một ô trên trang gán — Andy chỉ chấm vết trong 4 góc xám, không thấy box máy hay nhãn cũ.

![ô T001](figs/SC-20261108-33_QD185/T001_1.jpg)

<a id="sc-20261108-32"></a>
### SC-20261108-32 — EXP-047 bước kiểm kê + đo chạy xong: cả 3 nhóm **thiếu mẫu** (N1) · đen-không-lỗi tối hơn đen-lỗi, khác ở **độ dài** (phiên 29)
**Kế hoạch:** bước 8 · ALN-215 · [EXP-047 §4.1](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:** Andy *"làm"* → code `ng.py` (đo theo cửa sổ 1 × 1 sợi tại tâm đốm) + 17 test xanh. Kiểm kê 147 ô EXP-045 đã gán: dev 75 (pilot + L01), Q4 72; khớp bảng README. Dev: đen 6 lỗi / 9 không · abrasion 2 / 5 · scratch nhỏ 0 / 9 → **cả 3 nhóm chưa đủ 20 / 20 và 5 video**. Nguồn bổ sung sẵn có: RPT-030 dev có 24 abrasion · 25 deposit · 252 long scratch. L01 chung 4 video với pilot → không gọi độc lập. Đo mô tả: ô đen Andy gọi "không lỗi" **tối hơn** ô gọi "lỗi"; khác biệt nằm ở **độ dài** (≈ 2,3 vs 0,7 sợi) — đúng điều GPT / Andy nghi: tương phản một mình không đủ. Đặc trưng "độ liên tục" = 1,0 mọi ô → chưa có thông tin (đo trên 1 đốm). Chưa chạy trang gán / ánh xạ / chọn.
Hình: [figs/SC-20261108-32_EXP047/](figs/SC-20261108-32_EXP047/) — cách đọc: F120 — chấm đen 2–5 (không lỗi) tối không kém vết 1 (scratch, lỗi); khác ở hình dạng dài.

![F120](figs/SC-20261108-32_EXP047/F120_scratch_vs_cham_den_bui.png)

<a id="sc-20261108-31"></a>
### SC-20261108-31 — **QĐ 184**: duyệt EXP-046 v0.7 §2B — ma trận NMS × U2 (phiên 29)
**Kế hoạch:** bước 8 · ALN-212 · [nguồn QĐ 184](../../source/20261108_andy_aln_qd184_duyet_exp046_v07_2b.md) · [EXP-046 v0.7](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md)
**Nội dung:** Andy *"duyệt: §2B v0.7."* → 046B = 5 nhánh (B0 hiện hành · B1 chỉ NMS · B2 chỉ U2 · **B3 cả hai "chứa ≠ trùng"** · B4 đủ ma trận), đo vết giữ theo IoU và tâm riêng, rác giữ thêm, thao tác / ảnh, theo dõi F060 + lỗi 046A. Chạy sau ALN-199 (train lại RF-DETR) và ALN-197 (vẽ lại pilot); trước đó không chạy, không đổi pipeline.
Hình: [figs/SC-20261108-31_QD184/](figs/SC-20261108-31_QD184/) — cách đọc: vết thước còn được biểu diễn qua từng bước (046A); 046B nhắm vào 2 bước dốc ở NMS IoMin và U2.

![L_s](figs/SC-20261108-31_QD184/046a_ls_theo_buoc.png)

<a id="sc-20261108-30"></a>
### SC-20261108-30 — **QĐ 183**: 046B thành ma trận NMS × U2 (sửa cả hai cùng nguyên tắc "chứa ≠ trùng") · EXP-046 v0.7 §2B DRAFT · vẫn chạy sau ALN-199 (phiên 29)
**Kế hoạch:** bước 8 · ALN-212 · ALN-199 · [nguồn QĐ 183](../../source/20261108_andy_aln_qd183_046b_sua_ca_nms_va_u2.md) · [EXP-046 v0.7 §2B](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md)
**Nội dung:** Andy trả lời tầng 2 của 046A: **thêm biến thể sửa cả NMS và U2** — không coi U2 là chỗ duy nhất cần sửa. Thiết kế: B0 hiện hành · B1 chỉ đổi NMS sang IoU ≥ 0,5 · B2 chỉ đổi U2 (U2r-0.5 như cũ) · **B3 đổi cả hai sang IoU ≥ 0,5 (box bị chứa không còn bị coi là trùng)** · B4 chỉ U2 theo IoU (đủ ma trận để tách tác dụng từng bước). Mọi thứ khác giữ nguyên; đo vết giữ theo IoU và theo tâm **riêng**, P / R / F1, rác giữ thêm, ca "box lớn giữ — box nhỏ ôm sát bị bỏ", thao tác / ảnh; theo dõi F060 + mọi lỗi 046A. Số trên thước cũ không làm kết luận. **Bây giờ chỉ README** — không chạy, không GPU.
Hình: [figs/SC-20261108-30_QD183/](figs/SC-20261108-30_QD183/) — cách đọc: phân bố điểm box RF vào U2 (046A); nhóm "bị U2 bỏ · khớp vết" là box tốt bị luật IoMin bỏ — đối tượng 046B cần cứu.

![Điểm RF](figs/SC-20261108-30_QD183/046a_diem_rf.png)

<a id="sc-20261108-29"></a>
### SC-20261108-29 — **QĐ 182** + **EXP-046 phần 046A chạy xong**: vết mất nhiều nhất ở **NMS IoMin** (trước U2), U2 thứ hai · F060 tái hiện · rác GPT 17 = RF 17 (phiên 29)
**Kế hoạch:** bước 8 · ALN-212 · [nguồn QĐ 182](../../source/20261108_andy_aln_qd182_trien_khai_code.md) · [EXP-046 §4.1](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md)
**Nội dung:** Andy *"duyệt … không còn việc gì phải chờ. triển khai code ngay"* → EXP-047 v0.6 APPROVED + code. 046A (0 USD, không GPU, dự đoán đã lưu, cấu hình `stage1_nhap.yaml`): pilot 23 ảnh / 76 vết · Q4 30 ảnh / 55 vết. Vết còn được biểu diễn (IoU 0,3) giảm qua: gate −1…−10 · **NMS IoMin −10…−20** · top 7 −2…−9 · **U2 −6…−10** · dải cáp 0 · gộp dài +0…+3. Theo ghép tâm, NMS gần như không mất → box to giữ, box nhỏ ôm sát bỏ — **cùng cơ chế IoMin như U2 / F060**. F060 tái hiện (RF 0,537 bị bỏ vì chứa mảnh GPT) + 17 / 24 vết mới mất ở U2. Truy nguồn audit: A 40 / 40 · C 35 / 35 khớp; rác thật GPT 17 · RF 17. Tầng 1 = "đã biết + có lỗi mới"; **tầng 2 chờ Andy**: NMS IoMin mất nhiều hơn U2 rõ ở 3 / 5 → theo luật README 046B / C xuống sau ALN-199, hoặc thêm biến thể sửa cả NMS (cần README mới).
Hình: [figs/SC-20261108-29_EXP046A/](figs/SC-20261108-29_EXP046A/) — cách đọc: số vết thước còn được biểu diễn sau từng bước; bước dốc nhất là bước làm mất vết nhiều nhất (NMS IoMin với IoU 0,3).

![L_s theo bước](figs/SC-20261108-29_EXP046A/046a_ls_theo_buoc.png)

<a id="sc-20261108-28"></a>
### SC-20261108-28 — **QĐ 181**: EXP-047 đổi khung → **v0.6 DRAFT Visual Defect Ontology** (dấu hiệu nhìn thấy ↔ nghĩa nhãn) (phiên 29)
**Kế hoạch:** bước 8 · ALN-215 · ALN-195 · [nguồn QĐ 181](../../source/20261108_andy_aln_qd181_exp047_visual_defect_ontology.md) · [EXP-047 v0.6](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md) · [CONS-062 v0.2](../../consultations/ALN-CONS-062_20261108_CONSULTATION_REPORT_GPT_EXP047_NGUONG_NHIN.md)
**Nội dung:** Andy chọn: vùng đo = cửa sổ cố định theo bề rộng sợi tại tâm đốm (box máy chỉ để tìm) · scratch nhỏ INCONCLUSIVE tới khi có dương từ pilot vẽ lại · `bat_dinh` chỉ người, luật số chỉ gắn cờ `near_threshold` · đổi khung thành **Visual Defect Ontology**. README v0.6: 2 tầng (T1 dấu hiệu máy đo · T2 nghĩa Class Card A–D người quyết) · bảng giả thuyết 7 dấu hiệu · bước `anh_xa` đo dấu hiệu nào một nghĩa / nhiều nghĩa · tương phản = trung vị điểm đốm (bỏ phân vị trong box) · chọn mẫu không nhãn + nested theo video · phép so "2 số có đủ không" · nhánh D đủ bước · 19 test. **Chưa code** tới khi cross-check v0.6. Ghi thật: dòng 2 của Andy ghi "Q1-C / Q3-A" nhưng nội dung là khuyến nghị Claude — làm theo nội dung.
Hình: [figs/SC-20261108-28_QD181/](figs/SC-20261108-28_QD181/) — cách đọc: F120 — cùng dấu hiệu "tối" nhưng 1 là scratch (vẽ), 2–5 là chấm bụi (không vẽ): lý do tách dấu hiệu khỏi nghĩa.

![F120](figs/SC-20261108-28_QD181/F120_scratch_vs_cham_den_bui.png)

<a id="sc-20261108-27"></a>
### SC-20261108-27 — GPT rà EXP-047 v0.5 → **ALN-CONS-062 v0.1**: 4 lỗi trước code (đo tương phản · vùng đo phụ thuộc box · scratch nhỏ không dương · rò khi chọn mẫu) + trả lời 5 điểm Andy · 4 câu Andy (phiên 29)
**Kế hoạch:** bước 8 · ALN-215 · ALN-195 · [CONS-062](../../consultations/ALN-CONS-062_20261108_CONSULTATION_REPORT_GPT_EXP047_NGUONG_NHIN.md) · [EXP-047 v0.5](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:** GPT: hướng đúng, **chưa code** — phân vị 5 / 95 % trong box làm mất vết nhỏ khi box rộng · số đo phụ thuộc cách máy vẽ box · bước chọn mẫu "gần trung vị 2 nhóm" không chạy được khi scratch nhỏ 0 dương · chọn mẫu trên toàn dev bằng nhãn rồi mới giữ-lại-1-video = rò · nhóm đen gộp bụi / mốc / deposit · cần báo coverage `bat_dinh`. Claude kiểm thêm: **nhánh D crushed ↔ scratch chưa có bước chạy** · README còn dùng dải biên 0,5 sợi (trái REF-017 v0.2 / REF-016 v1.3). Trả lời 5 điểm Andy: (1) README lệch 3 chỗ khỏi "người định nghĩa" · (2) 2 số đủ thử cho scratch / abrasion, không đủ cho đen và nhánh D · (3) viết bước `nhanh_d` · (4) chọn mẫu không dùng nhãn + nested toàn bộ · (5) Visual Defect Ontology = tách dấu hiệu nhìn thấy ↔ nghĩa nhãn (chờ Andy xác nhận). Chờ Andy Q1 vùng đo · Q2 scratch nhỏ · Q3 sát ngưỡng · Q4 khung Ontology.
Hình: [figs/SC-20261108-27_CONS062/](figs/SC-20261108-27_CONS062/) — cách đọc: F118 — vệt sáng nhẹ (1, 2, 5) và bề mặt thô (3, 4, 6): cùng "sáng / nhám" nhưng khác nghĩa nhãn; đây là ví dụ cho điểm 5 (dấu hiệu nhìn thấy ≠ nghĩa).

![F118](figs/SC-20261108-27_CONS062/F118_nguong_sang_cham_den_be_mat_tho.png)

<a id="sc-20261108-26"></a>
### SC-20261108-26 — **QĐ 180**: duyệt ALN-REF-016 v1.4 — 4 câu làm rõ vùng dày đặc (phiên 29)
**Kế hoạch:** bước 8 · ALN-197 · ALN-210 · [nguồn QĐ 180](../../source/20261108_andy_aln_qd180_duyet_ref016_v14.md) · [REF-016 v1.4](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md)
**Nội dung:** Andy *"duyệt v1.4"* → APPROVED: box vùng của một lớp chỉ khi trong vùng có dấu của chính lớp đó · không tự tạo instance cho mọi dấu nhỏ · ranh giới mỗi box vùng ôm sát dấu của lớp đó · `parent_region_id` = ID ổn định trong tệp nhãn · IoMin / quan hệ chứa chỉ để chấm, không để xoá instance. Vẽ lại pilot ghi `quy_uoc_ve: REF016_v1.4`.
Hình: [figs/SC-20261108-26_QD180/](figs/SC-20261108-26_QD180/) — cách đọc: F142 dày đặc li ti cùng loại — box vùng ôm sát đúng các dấu của lớp đó, không trùm vùng không lỗi.

![F142](figs/SC-20261108-26_QD180/F142_dai_dien_day_dac_li_ti.png)

<a id="sc-20261108-25"></a>
### SC-20261108-25 — GPT cross-check EXP-046 v0.6 → **ALN-CONS-061** · **QĐ 179** kế hoạch 046 không đổi · REF-016 v1.4 DRAFT (4 câu làm rõ) (phiên 29)
**Kế hoạch:** bước 8 · ALN-212 · ALN-210 · [nguồn QĐ 179](../../source/20261108_andy_aln_qd179_duyet_crosscheck_gpt_exp046.md) · [CONS-061](../../consultations/ALN-CONS-061_20261108_CONSULTATION_REPORT_GPT_CROSSCHECK_EXP046_V06.md) · [REF-016 v1.4](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md)
**Nội dung:** GPT (chỉ có README 046, không có REF-016 v1.3): Q1–Q3 giữ · 046A không sửa · cổng 046B / C giữ · ALN-197 không trì hoãn. Claude đối chiếu với v1.3: 7 / 12 ý đã có; **mới**: box vùng chỉ khi có dấu của chính lớp đó · không tự tạo instance cho mọi dấu nhỏ · ranh giới region ôm sát dấu của lớp đó · `parent_region_id` = ID ổn định trong tệp nhãn · IoMin / chứa chỉ để chấm → REF-016 v1.4 DRAFT. ALN-210 DoD thêm region box / ảnh · instance mất / gom sai · gộp nhầm. Andy *"duyệt từ dòng 417"* → QĐ 179.
Hình: [figs/SC-20261108-25_CONS061/](figs/SC-20261108-25_CONS061/) — cách đọc: F146 — scratch sâu (instance) nằm trong vùng dày đặc; v1.4 nói ranh giới mỗi box vùng ôm sát dấu của lớp đó, instance giữ `parent_region_id` ổn định.

![F146](figs/SC-20261108-25_CONS061/F146_dai_dien_mix_day_dac_may_tach_tot.png)

<a id="sc-20261108-24"></a>
### SC-20261108-24 — **QĐ 178**: duyệt ALN-EXP-046 v0.6 — 046A + 046B + 046C gom 1 README, duyệt 1 lần (phiên 29)
**Kế hoạch:** bước 8 · ALN-212 · [nguồn QĐ 178](../../source/20261108_andy_aln_qd178_duyet_exp046_v06.md) · [EXP-046 v0.6](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md)
**Nội dung:** Andy hỏi vì sao không gom cả 3 phần → Claude viết v0.6: 046A giữ nguyên (truy vết vết mất ở bước nào) · **046B** U2 / U2r-0.5 / U2r-all trên thước pilot vẽ lại REF-016 v1.3, chọn trên pilot, Q4 xác nhận 1 lần, cổng an toàn R ≥ −0,02 + L_s không tăng, phản thực tế làn · **046C** X0 / X2 gộp xiên theo trục sợi, bộ cặp tự động + Andy 30–50 cặp biên, cổng gộp nhầm / bắc cầu không tăng. Andy *"lần này gom lại là duyệt. vì đã tư vấn kỹ trước rồi"* → APPROVED. Thứ tự: 046A ngay → 046B sau 046A tầng 2 + ALN-197 → 046C sau 046B. 0 USD, không GPU.
Hình: [figs/SC-20261108-24_QD178/](figs/SC-20261108-24_QD178/) — cách đọc: nhãn audit 50 box theo nguồn GPT / RF (EXP-046 v0.4 cross-check) — rác chia gần đều 2 nguồn, nên 046B đo đổi luật U2 bằng số chứ không đoán.

![nhãn audit theo nguồn](figs/SC-20261108-24_QD178/nhan_audit_theo_nguon.png)

<a id="sc-20261108-23"></a>
### SC-20261108-23 — **QĐ 177**: duyệt ALN-REF-016 v1.3 — protocol vẽ box + chấm LineVue (gồm v1.2 + v1.3) (phiên 29)
**Kế hoạch:** bước 8 · ALN-197 · ALN-210 · [nguồn QĐ 177](../../source/20261108_andy_aln_qd177_duyet_ref016_v13.md) · [REF-016 v1.3](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md)
**Nội dung:** Andy *"duyệt …REF-016…"* → v1.3 APPROVED gồm: [v1.2] V8b cây quyết định vùng dày đặc nhiều loại · ngưỡng theo người + đo mức máy + `canh_bao` không xoá · vùng chấm riêng · cảnh báo đếm công theo box · tầng báo; [v1.3] V3 ngoại lệ instance trong region cùng lớp (`parent_region_id`) · V8 3 quyết định (lỗi trước · tách từng vết · gom; K không phải ngưỡng lỗi) · V8b vùng lẫn rõ + chưa rõ → `bat_dinh` riêng + ví dụ mẫu · bỏ "người và máy cùng ngưỡng" · độ phủ = hợp box máy cùng lớp, IoMin chỉ cho FP · bỏ dải biên 0,5 sợi. Hai cổng tài liệu cho vẽ lại pilot (REF-017 v0.2 + REF-016 v1.3) đã duyệt → ALN-197 sẵn. Số K / X % / IoMin (ALN-210) + ngưỡng nhóm B (EXP-047) đo sau.
Hình: [figs/SC-20261108-23_QD177/](figs/SC-20261108-23_QD177/) — cách đọc: F146 vùng dày đặc lẫn loại — theo v1.3, scratch sâu rõ (1–5) giữ box riêng, phần li ti theo loại vẽ box vùng; không 1 box trùm cả dải.

![F146 mix dày đặc](figs/SC-20261108-23_QD177/F146_dai_dien_mix_day_dac_may_tach_tot.png)

<a id="sc-20261108-22"></a>
### SC-20261108-22 — **QĐ 176**: vùng dày đặc nhiều loại Q1-A · Q2-A · Q3-A → **REF-016 v1.3 DRAFT** · DoD ALN-210 sửa (phiên 29)
**Kế hoạch:** bước 8 · ALN-210 · ALN-197 · [nguồn QĐ 176](../../source/20261108_andy_aln_qd176_q1_q3_vung_day_dac.md) · [REF-016 v1.3](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) · [CONS-060 v0.2](../../consultations/ALN-CONS-060_20261108_CONSULTATION_REPORT_GPT_NGUONG_VUNG_DAY_DAC_V8B.md)
**Nội dung:** Andy *"Tôi chọn cả 3 phương án được khuyến nghị"*: **Q1-A** vùng lẫn loại rõ + phần chưa rõ → box vùng mỗi lớp rõ + `bat_dinh` riêng · **Q2-A** vết lớn rõ trong vùng cùng lớp → giữ instance + `parent_region_id`, sửa V3 · **Q3-A** K chọn theo giảm thao tác người, không giảm recall vết đã xác nhận. REF-016 v1.3 DRAFT: V3 ngoại lệ · V8 viết lại 3 quyết định (lỗi trước · tách từng vết · gom; K không phải ngưỡng lỗi) · V8b (6)–(8) + ví dụ mẫu · §3.2b bỏ "người và máy cùng ngưỡng" · §3.4 độ phủ = hợp box máy cùng lớp, IoMin chỉ cho FP, bỏ dải biên 0,5 sợi · §3.7b vẽ pilot theo bản đã duyệt + đánh dấu ca hỗn hợp. ALN-210 DoD bỏ E3 khỏi bước chọn (trái §3.5). ALN-197 không chờ.
Hình: [figs/SC-20261108-22_QD176/](figs/SC-20261108-22_QD176/) — cách đọc: vùng dày đặc li ti cùng loại (F142) — ca V8 (c) gom thành 1 box vùng sau khi các dấu đã là lỗi.

![F142 dày đặc li ti](figs/SC-20261108-22_QD176/F142_dai_dien_day_dac_li_ti.png)

<a id="sc-20261108-21"></a>
### SC-20261108-21 — GPT phân tích ngưỡng vùng dày đặc nhiều loại (V8b) → **ALN-CONS-060 v0.1 DRAFT** (57 mục + 7 điểm Claude tự tìm · 3 câu Andy) (phiên 29)
**Kế hoạch:** bước 8 · ALN-210 · ALN-197 · [ALN-CONS-060](../../consultations/ALN-CONS-060_20261108_CONSULTATION_REPORT_GPT_NGUONG_VUNG_DAY_DAC_V8B.md) · [REF-016 v1.2](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md)
**Nội dung:** GPT: tách 3 quyết định (defect · tách instance · gom vùng) · mật độ cao không biến bụi / texture thành defect · K theo lớp · chấm region tách khỏi instance · chọn chỉ trên validation theo video. Claude kiểm: **đúng** mâu thuẫn §3.2b (v1.1 "người và máy cùng ngưỡng" ↔ v1.2 `canh_bao`) · **chưa đúng** 0,5 sợi (V8 đang dùng cho cụm cùng loại) và công thức phủ (phải dùng hợp các box máy). Claude tự tìm thêm: §3.4 còn "dải biên ≤ 0,5 sợi" trái REF-017 v0.2 · V3 "không box lồng" ↔ `parent_region_id` · "ngưỡng tách" chưa định nghĩa · DoD ALN-210 dùng E3 để chọn (trái §3.5) · chỉ 7 ô `vung_day_dac` để chọn K. Đề xuất REF-016 v1.3 DRAFT sau khi Andy trả lời Q1 (vùng lẫn rõ + chưa rõ) · Q2 (instance trong vùng cùng lớp) · Q3 (mục tiêu ALN-210). Không chặn ALN-197. Nguyên văn GPT lượt cross-check REF-017 bị dán đè ở `Andy_Note/GPT.md` → khôi phục từ lần đọc trong phiên, REF-017 / QĐ 175 trỏ lại.
Hình: [figs/SC-20261108-21_CONS060/](figs/SC-20261108-21_CONS060/) — cách đọc: vùng dày đặc lẫn loại — máy tách đúng từng scratch sâu (1–5), thước trùm cả dải; đây là ca V8b giữ instance riêng trong vùng.

![F146 mix dày đặc](figs/SC-20261108-21_CONS060/F146_dai_dien_mix_day_dac_may_tach_tot.png)

<a id="sc-20261108-20"></a>
### SC-20261108-20 — **QĐ 175**: duyệt ALN-REF-017 v0.2 Class Card LineVue v0 (sửa theo GPT cross-check) → mở cổng vẽ lại pilot (phiên 29)
**Kế hoạch:** bước 8 · ALN-195 (phần v0) · ALN-197 · [nguồn QĐ 175](../../source/20261108_andy_aln_qd175_duyet_ref017_v02.md) · [REF-017 v0.2](../../references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md)
**Nội dung:** GPT cross-check REF-017 v0.1 ↔ Q20–Q23 → Claude sửa 4 điểm: ngưỡng GT = ngưỡng người, không `max(người, máy)` (phần máy chưa bắt = khoảng năng lực còn thiếu) · 0,5 sợi chỉ để tách scratch, vùng biên không phạt, chưa có dải biên · thẻ bề mặt `ca_anh` dùng ngay, schema `surface_condition_*` chưa chốt, không tự động hoá bằng độ nhám · crushed theo bộ (V0 `runs/ALN-176/ket_qua.json`): giữ 20 tổng, **18 thuộc pilot + L01**, 2 ở E3 không train (bảng GPT ghi E3 đổi "—", thật 24) · §3.6 áp dụng ngay / chờ EXP-047 / chờ Andy. Andy *"duyệt ALN-REF-017 lên v0.2"* + §3.5 *"bảng §3.1 và §3.2 đã đúng ý để bắt đầu vẽ"* → v0.2 APPROVED · ALN-197 hết chặn (To Do).
Hình: [figs/SC-20261108-20_QD175/](figs/SC-20261108-20_QD175/) — cách đọc: ca lẫn crushed + scratch; theo Class Card chỉ gán crushed khi thấy sợi biến dạng.

![Lẫn crush + scratch](figs/SC-20261108-20_QD175/mix_chong_crush_scratch.png)

<a id="sc-20261108-19"></a>
### SC-20261108-19 — Tổng kết phiên 28 (07/11 tối → 08/11): EXP-045 DONE · tư vấn 4 nguồn · QĐ 166–174 · 4 bản cuối chờ duyệt
**Kế hoạch:** bước 8 · [ALN-SES-20261108-28](../../sessions/2026-11/ALN-SES-20261108-28.md)
**Nội dung:** ~50 tin Andy · **QĐ 166–174** (9) · **EXP-045 v1.0 DONE** (GT AUDIT REQUIRED) + báo cáo Word · **CA-036** (đóng) · tư vấn CONS-055 · 056 → 057 v1.1 · 058 → 059 v1.0 (GPT 4 lượt · Copilot 2 · Grok 2) · REF-016 v1.0 / v1.1 APPROVED, v1.2 DRAFT · **REF-017 Class Card v0 DRAFT** · EXP-046 / 047 v0.5 DRAFT · backlog ALN-209…215 · 0 USD · 1098 test · **chưa commit**. Việc kế: Andy duyệt 4 bản cuối → Claude code 046A + EXP-047 + task vẽ lại pilot; T5 từ 10/11.
Hình: [figs/SC-20261108-19_TONG_KET_SES28/](figs/SC-20261108-19_TONG_KET_SES28/) — cách đọc: số lượng từng loại kết quả của phiên.

![Tổng kết phiên 28](figs/SC-20261108-19_TONG_KET_SES28/tong_ket_ses28.png)

<a id="sc-20261108-18"></a>
### SC-20261108-18 — **QĐ 174**: đồng ý 4 việc CONS-059 §4 · bản cuối trình duyệt: Class Card v0 (REF-017) · REF-016 v1.2 · EXP-046 v0.5 · EXP-047 v0.5 (phiên 28)
**Kế hoạch:** bước 8 · ALN-195 / 197 / 212 / 215 · [nguồn QĐ 174](../../source/20261108_andy_aln_qd174_dong_y_het_cons059.md) · [REF-017](../../references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md) · [REF-016](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md)
**Nội dung:** Andy *"đồng ý hết triển khai ngay approve"* + *"viết lại từng bản cuối cùng trước khi code trình"* → (1) cổng vẽ lại pilot = Class Card v0 (ALN-197 chờ ALN-195, không chờ EXP-047) · (2) D13 = A → REF-016 V8b · (3) D1 = C + tiêu chí dừng → EXP-046 v0.5 · (4) khung Class Card v0 → REF-017 v0.1. Các bản DRAFT chờ Andy duyệt từng bản trước khi code (QĐ 109).
Hình: [figs/SC-20261108-18_QD174/](figs/SC-20261108-18_QD174/) — cách đọc: số nguồn tư vấn ngoài cùng kết luận chốt cho từng điểm D1–D18 (căn cứ QĐ 174).

![Đồng thuận D1–D18](figs/SC-20261108-18_QD174/dong_thuan_d1_d18.png)

<a id="sc-20261108-17"></a>
### SC-20261108-17 — **QĐ 173**: ngưỡng lỗi theo mắt người + bắt buộc đo mức máy phát hiện ổn định · máy hỗ trợ hết, người chỉ review / verify (phiên 28)
**Kế hoạch:** bước 8 · ALN-215 / 209 · [nguồn QĐ 173](../../source/20261108_andy_aln_qd173_nguong_theo_nguoi_do_muc_may.md) · [EXP-047](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:** Andy *"theo mắt người nhưng phải đo mức máy phát hiện ổn định và máy hỗ trợ hết. human chỉ xem review verify"* → chuẩn 3 mức (lỗi · không lỗi · `bat_dinh`) · recall máy theo cỡ vết báo kèm mọi ngưỡng (EXP-047 bước `do_may`) · box máy dưới ngưỡng gắn cờ cảnh báo thay vì bỏ (QĐ 119).
Hình: [figs/SC-20261108-17_QD173/](figs/SC-20261108-17_QD173/) — cách đọc: dữ liệu nhánh D (crushed / scratch người đã phân định) và quy đổi ngưỡng sợi ↔ pixel theo loại cáp.

![Nhánh D và quy đổi](figs/SC-20261108-17_QD173/nhanh_d_va_quy_doi.png)

<a id="sc-20261108-16"></a>
### SC-20261108-16 — GPT trả lời Q20–Q23 (ngưỡng) → **CONS-059 v0.6** · **EXP-047 v0.3 DRAFT** (nhánh D crushed nhẹ ↔ scratch) (phiên 28)
**Kế hoạch:** bước 8 · ALN-215 / 195 / 209 · [CONS-059 v0.6 §2.6](../../consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) · [EXP-047 v0.3](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md) · nguyên văn `ALN-CONS-058/gpt_1d_20261108.md` (dòng 863–1059)
**Nội dung:**
- **Q20 = A:** ngưỡng lỗi = **định nghĩa theo mắt người**; khả năng máy là đánh giá riêng (lọc cảnh báo + báo recall theo cỡ vết), không dùng để đổi định nghĩa — ý Andy "mức model dễ detect nhất" dùng ở ALN-209. Chuẩn 3 mức: lỗi rõ · không lỗi · `bat_dinh`. **Chờ Andy quyết.**
- **Q21:** crush nhỏ ↔ scratch nhỏ là **bài phân lớp** → nhánh **EXP-047-D**; dữ liệu 18 crushed / 48 scratch (pilot + L01, ALN-176) đủ thăm dò, chưa đủ chốt; đặc trưng hình học: bề rộng sợi cục bộ theo lát cắt vuông góc trục sợi (code `be_rong_soi` sẵn có). Ngưỡng ghi **cả sợi và pixel** (0,5 sợi = 34,5 / 28 / 22 px cáp A / B / C).
- **Q22:** không ngưỡng riêng dải biên; nền tham chiếu **cùng phía biên**; báo biên / trong riêng. **Q23:** thẻ điều kiện bề mặt do người (bình thường / oxy hoá / rỗ / chưa xác định); báo P / R / thao tác riêng nhóm này.
- **Không nhận:** "ngưỡng do khách hàng + chuyên gia thống nhất" — trái quy tắc Andy 06/11; chuẩn do Andy quyết.
Hình: [figs/SC-20261108-16_CONS059_Q20_23/](figs/SC-20261108-16_CONS059_Q20_23/) — cách đọc: trái = số box người đã phân định crushed (cam) / long scratch (xanh) theo tập (E3 là gold, không dùng); phải = quy đổi bề rộng 1 sợi và 0,5 sợi ra pixel theo loại cáp.

![Nhánh D và quy đổi](figs/SC-20261108-16_CONS059_Q20_23/nhanh_d_va_quy_doi.png)

<a id="sc-20261108-15"></a>
### SC-20261108-15 — GPT trả lời đủ §1c → **ALN-CONS-059 v0.5**: chốt 16 điểm D1–D18 · 4 việc Andy quyết (cổng vẽ lại pilot = Class Card v0) (phiên 28)
**Kế hoạch:** bước 8 · ALN-195 / 197 / 199 / 209 / 210 / 212 / 213 / 215 · [CONS-059 v0.5 §2.5 + §4](../../consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) · nguyên văn `ALN-CONS-058/gpt_1c_20261108.md` (dòng 249–860)
**Nội dung:**
- GPT đủ D11–D18 · Q14–Q19 · E1–E14. **D13 = A: 4 / 4 nguồn** (vết rõ tách · vùng theo loại chồng được · vùng không rõ loại → `bat_dinh` · `instance_box` / `region_box` lưu riêng). D11 = A baseline · D12 = C · D17 = B (thẻ ảnh) · D18 = welded + thuộc tính `welded_doc` · D15 = pilot vẽ lại trước, âm khó trong ngữ cảnh sau, không tỉ lệ rỗng cố định.
- **GPT sửa 2 chỗ của phiếu / Claude:** (1) nhóm cảnh báo **không** được đếm 1 thao tác nếu người vẫn xem từng box; (2) **không nên chặn vẽ lại pilot bằng ngưỡng số** EXP-047 khi scratch nhỏ chưa có mẫu lỗi → cổng nên là **Class Card v0** (định nghĩa + 5–10 ảnh mẫu / mục + vùng bất định). Claude đồng ý.
- Khung Class Card v0 (GPT): không vẽ (bụi / mốc · khe bụi) · tình trạng bề mặt (bề mặt thô · discoloration · oxy hoá / rỗ) · lỗi có ngưỡng (scratch li ti · mòn nhẹ) · lớp (abrasion · crushed · scratch · deposit · welded + `welded_doc`).
- **Chờ Andy quyết 4 việc:** cổng vẽ lại = Class Card v0 · D13 = A (QĐ + REF-016 v1.2) · D1 = C + tiêu chí dừng · khung Class Card v0.
Hình: [figs/SC-20261108-15_CONS059_CHOT/](figs/SC-20261108-15_CONS059_CHOT/) — cách đọc: mỗi ô = 1 điểm D1–D18 với kết luận chốt ở CONS-059 §4; màu = số nguồn ngoài (GPT · Copilot · Grok) cùng kết luận đó; vàng = chỉ 1 nguồn, Claude chốt theo lập luận đã ghi.

![Đồng thuận D1–D18](figs/SC-20261108-15_CONS059_CHOT/dong_thuan_d1_d18.png)

<a id="sc-20261108-14"></a>
### SC-20261108-14 — GPT lượt §1b → **CONS-059 v0.4** · lỗi gửi thiếu §1.2g → **CONS-058 v0.8 §1c tự đủ + E1–E14** · EXP-047 v0.2 (phiên 28)
**Kế hoạch:** bước 8 · ALN-212 / 215 / 195 / 199 / 209 / 210 / 213 · [CONS-059 v0.4 §2.4](../../consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) · [CONS-058 v0.8 §1c](../../consultations/ALN-CONS-058_20261108_CONSULTATION_REQUEST_EXP046B_046C_U2R_GOP_XIEN.md) · [EXP-047 v0.2](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)
**Nội dung:**
- GPT §1b: **D1 = C** + khoá luật trước xác nhận, nghiệm thu chỉ trên video chưa dùng → D1 = C có **3 / 4 nguồn** · **D4 = A** (precision GPT ≠ confidence; nếu làm tham số phải đo trên tập riêng theo video) · **Q12**: MDE ≈ 2,8 · s_d / √(số video) — cần thao tác từng ảnh EXP-044 · Class Card 4 thành phần + 6 cặp dễ nhầm · mẫu âm phân tầng 5 nhóm + **giữ đối chứng dương** · cảnh báo bắt đầu bằng hạ ưu tiên · phản biện phân vị 5 % box người (→ EXP-047 v0.2 bỏ box thước cũ làm dương).
- **Lỗi Claude:** §1b chỉ trỏ tới §1.2g / D11–D18 mà §1 chưa gửi → GPT không trả lời được phần đó. Sửa: **§1c tự đủ** (chép nguyên văn) + theo yêu cầu Andy thêm **E1–E14**: ví dụ EXP-045 (F118 ngưỡng abrasion / chấm đen / thô · F120 scratch vs bụi · F126 nốt đen hàng đều · F138 · F141 · F147 · F136 · oxy hoá · F079 welded dọc · F142 · F146) + giá đỡ + danh mục Class Card + bảng 9 việc kế §6.
- Chờ Andy dán §1c cho GPT.
Hình: [figs/SC-20261108-14_CONS059_GPT2/](figs/SC-20261108-14_CONS059_GPT2/) — cách đọc: như SC-20261108-13; hàng GPT cập nhật sau lượt §1b (D1, D4, D15, D16 nay đã trả lời); xám = chưa trả lời (chờ §1c).

![3 nguồn sau GPT §1b](figs/SC-20261108-14_CONS059_GPT2/ba_nguon_d1_d18_gpt2.png)

<a id="sc-20261108-13"></a>
### SC-20261108-13 — Grok trả lời đủ CONS-058 (D1–D18 · Q11–Q19) → **ALN-CONS-059 v0.3**, bảng tạm kết 3 nguồn (phiên 28)
**Kế hoạch:** bước 8 · ALN-212 / 215 / 199 / 209 / 210 / 195 · [tổng hợp CONS-059 v0.3](../../consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) §3b · nguyên văn `ALN-CONS-058/grok_cons058_20261108.md`
**Nội dung:**
- Grok trùng tạm kết ở 14 / 18 điểm: **D1 = C** (thấy đúng vấn đề tập phát triển = tập train mà Copilot bỏ sót) · D8 = C · D9 = A (L01 nhãn từ duyệt nháp → không làm tập chọn) · **D11 = A** · D12 = C · **D13 = A** (3 / 3 nguồn) · D15 = A + B · D16 = B · D17 = B · D18 = A.
- **Nhận thêm:** tiêu chí dừng khi model mới ≠ cũ · EXP-047 thêm số đo **độ sắc mép + hướng so với sợi** · âm khó trong ngữ cảnh (ô có vết thật + bụi) · `iscrowd` theo từng lớp (COCO) · đo tỉ lệ nhóm cảnh báo chứa vết thật · ước hiệu ứng tối thiểu bằng bootstrap giả lập. Kiểm thật: CVAT có sẵn thẻ cấp ảnh `ca_anh` → D17 gần 0 công.
- **Dung hoà D3** (Copilot + Grok chọn "cùng làn", GPT chọn IoMin): B1 dùng IoMin + τ **và ghi phản thực tế** "nếu thêm làn thì ca nào bị chặn" → 1 lần chạy, quyết bằng số.
- **Không nhận:** D5 chọn τ trên lưới 3 mức · các số không nguồn (< 20–30 %, < 25 %, 5–8 %, 0,15–0,20, 30–40 %) · Q13 / Q16 mâu thuẫn D1 của chính Grok.
- Chờ GPT §1b (D1 / D4 / Q12 + D11–D18) → chốt bảng → Andy quyết.
Hình: [figs/SC-20261108-13_CONS059_GROK/](figs/SC-20261108-13_CONS059_GROK/) — cách đọc: mỗi hàng = 1 nguồn tư vấn, mỗi ô = 1 điểm tranh luận; xanh = cùng tạm kết CONS-059 §3b, vàng = một phần, cam = khác, xám = không trả lời.

![3 nguồn D1–D18](figs/SC-20261108-13_CONS059_GROK/ba_nguon_d1_d18.png)

<a id="sc-20261108-12"></a>
### SC-20261108-12 — Copilot trả lời CONS-058 → **ALN-CONS-059 v0.2** (17 mục; xác nhận "pilot = nhãn train"; D1 / D3 / D4 / D11 / D15 khác Claude) (phiên 28)
**Kế hoạch:** bước 8 · ALN-212 / 215 / 199 / 209 / 210 · [tổng hợp CONS-059 v0.2](../../consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) · nguyên văn `ALN-CONS-058/copilot_cons058_20261108.md`
**Nội dung:**
- Đồng thuận: B′ · 046A quan trọng nhất · pilot vẽ lại trước (Copilot gọi là "điểm Claude đúng nhất") · D6 / D7 / D13 = A · D16 = nhóm `canh_bao`.
- **Khác / sai:** D1 = B (sau train lại) bỏ sót **dự đoán trong mẫu** khi train lại trên chính pilot · D3 lý do "F060 = chứa ≠ cùng vết" ngược ca thật · D4 suy điểm GPT từ mẫu box bị xoá · D11 logistic với 20 / 20 mẫu · D15 verifier làm P0 khi chưa đủ nhãn giữ / xoá.
- **Nhận:** bảng nguồn × loại rác làm chỉ số phụ · EXP-047 thêm so sánh khoá trước với logistic 2 biến.
- Không theo khuôn (không nguồn / độ tin cậy); bỏ 9 điểm D + Q11–Q19. Chờ Grok + GPT §1b.
Hình: [figs/SC-20261108-12_CONS059_COPILOT/](figs/SC-20261108-12_CONS059_COPILOT/) — cách đọc: mỗi ô = 1 điểm tranh luận D1–D18; xanh = cùng hướng Claude, vàng = một phần, cam = khác (chú thích = lý do Claude không nhận), xám = Copilot không trả lời.

![Copilot D1–D18](figs/SC-20261108-12_CONS059_COPILOT/copilot_d1_d18.png)

<a id="sc-20261108-11"></a>
### SC-20261108-11 — GPT đề xuất tối ưu 046B / 046C → **ALN-CONS-059 v0.1** (25 mục; nhận 13 · không nhận 7 · GPT chưa trả lời D1 / D4 / Q12) (phiên 28)
**Kế hoạch:** bước 8 · ALN-212 · [tổng hợp CONS-059](../../consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) · nguyên văn `ALN-CONS-058/gpt_046b_046c_20261108.md` (từ dòng 137)
**Nội dung:**
- GPT trả lời trên README **v0.3** (chưa thấy phiếu CONS-058, chưa thấy "rác chia đều"). Claude **không** lưu ý kiến độc lập trước lần này — ghi minh bạch.
- **Nhận:** B0 / B1 U2r-0.5 / B2 mô tả · định nghĩa "chứa" + giữ RF **thay** mảnh GPT · làn sợi chỉ đo mô tả (1 biến / lần) · bảng cặp RF–GPT · bảng "RF giữ thêm vô ích" · công thức X2 chiếu 4 góc · **lỗi bắc cầu** trong chuỗi gộp (ý mới quan trọng nhất) · chuỗi đúng hoàn toàn · an toàn trước, vận hành sau · ΔR viết đúng · Q4 = "xác nhận có kiểm soát".
- **Không nhận:** `_09` làm nghiệm thu (QĐ 154: không có box) · "cùng làn" / "V6b" như điều kiện riêng (trùng) · chặn V8 khi K chưa đặt · người duyệt mù X0 / X2 (tốn giờ, số tự động đủ) · 046A sau ALN-197 (trái QĐ 172) · ảnh web minh hoạ.
- **Claude đề xuất:** D1 = chọn trên model hiện tại, **xác nhận lại 1 lần trên model train lại** · D8 = cặp tự động từ thước mới + Andy gán phần không quyết được.
- Chờ Andy: cho cập nhật EXP-046 v0.5 (khung 046B / C) · gửi CONS-058 cho Copilot / Grok + hỏi GPT D1 / D4 / Q12.
Hình: [figs/SC-20261108-11_CONS059/](figs/SC-20261108-11_CONS059/) — cách đọc: mỗi ô = 1 điểm của phiếu CONS-058; xanh = GPT trả lời rõ, vàng = một phần, cam = chưa trả lời; chú thích = ý chính.

![GPT trả lời phiếu CONS-058](figs/SC-20261108-11_CONS059/gpt_tra_loi_cons058.png)

<a id="sc-20261108-10"></a>
### SC-20261108-10 — GPT vòng 2 duyệt có điều kiện 046A → cross-check → **EXP-046 v0.4 DRAFT** · rác chia đều GPT / RF · phiếu tranh luận 046B / C **CONS-058** (phiên 28)
**Kế hoạch:** bước 8 · ALN-212 · [EXP-046 v0.4](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) · [CONS-057 v1.1 §8](../../consultations/ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) · [phiếu CONS-058](../../consultations/ALN-CONS-058_20261108_CONSULTATION_REQUEST_EXP046B_046C_U2R_GOP_XIEN.md)
**Nội dung:**
- GPT vòng 2: duyệt có điều kiện 046A (5 sửa bắt buộc), chưa duyệt 046B / C. Cross-check 11 điểm: nhận 10 (ghép 1–1 cho IoU và tâm · F060 là ca đã biết, kết luận 3 trạng thái · luật đối chiếu audit · `raw_input` · 6 nhóm điểm chồng lấn · tách gate / top 7 · 4 loại đọc FN · mẫu số theo tập × seed); 1 điểm lưu ý (sửa README là việc Claude, duyệt vẫn Andy).
- **Claude phát hiện thêm (GPT không thấy):** 50 / 85 box audit **đã có nguồn** → rác **GPT 10 / 21 · RF 12 / 29** (gần đều — đổi ưu tiên G ↔ R không tự giảm rác) · 3 nhóm audit từ 3 phiên bản pipeline (A U2 · C U2 + gộp · B lô L01 ngoài đầu vào 046A).
- CONS-058: 10 điểm tranh luận 046B / C (model nào · điều kiện mở · "cùng vết" · điểm GPT · τ · trục · cùng làn · bộ cặp · tập chọn · chỉ số chính) — chờ Andy gửi.
Hình: [figs/SC-20261108-10_EXP046_V04/](figs/SC-20261108-10_EXP046_V04/) — cách đọc: cam = box GPT, xanh = box RF-DETR; mỗi cặp thanh = 1 nhãn audit; rác thật hai nguồn gần bằng nhau.

![Nhãn audit theo nguồn](figs/SC-20261108-10_EXP046_V04/nhan_audit_theo_nguon.png)

<a id="sc-20261108-09"></a>
### SC-20261108-09 — **QĐ 172**: chấp nhận B′ (CONS-057 v1.0) · EXP-046 v0.3 DRAFT = 046A truy vết · ALN-197 mở — vẽ lại thước **pilot trước** (phiên 28)
**Kế hoạch:** bước 8 · ALN-212 / 197 · [nguồn QĐ 172](../../source/20261108_andy_aln_qd172_duyet_b_phay_cons057.md) · [CONS-057 v1.0](../../consultations/ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) · [EXP-046 v0.3](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md)
**Nội dung:**
- Andy *"đồng ý claude"* → QĐ 172 (2 điều đã hỏi): (1) phương án B′ · (2) ALN-197 bắt đầu, pilot trước. Câu Q14 chưa quyết.
- EXP-046 v0.3 DRAFT: **046A** đo vết thật mất ở bước nào (gate + top 7 · U2 · mask · gộp dài) bằng bảng truy vết từng box — không ngưỡng mới, không chọn; 046B (U2r) / 046C (gộp xiên, chiếu lên trục sợi, không trần số đoạn — QĐ 166) chỉ sau thước mới. **Chờ Andy duyệt README** (QĐ 109).
- ALN-197: Blocked → To Do, ưu tiên 1; pilot → Q4 (`Q4_ref016_v11`) → E3; không ghi đè nhãn cũ. Bước kế Claude: chuẩn bị task CVAT pilot vẽ mù.
Hình: [figs/SC-20261108-09_QD172/](figs/SC-20261108-09_QD172/) — cách đọc: lý do vẽ lại pilot trước — nguồn A (pilot) có 30 % box máy "xoá" là vết thật người chưa vẽ, vượt ngưỡng 25 %.

![Thước thiếu theo nguồn](figs/SC-20261108-09_QD172/bc2_thuoc_thieu_theo_nguon.png)

<a id="sc-20261108-08"></a>
### SC-20261108-08 — CONS-056: thêm GPT → **ALN-CONS-057 v0.3**, đủ 4 nguồn · B′ hoàn chỉnh (046A truy vết ngay · 046B / C sau thước mới) · Claude tự sửa 5 điểm (phiên 28)
**Kế hoạch:** bước 8 · ALN-212 / 197 / 199 · [tổng hợp CONS-057 v0.3](../../consultations/ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) · nguyên văn `ALN-CONS-056/gpt_cons056_20261108.md`
**Nội dung:**
- GPT phân tích 26 mục từng dòng — chi tiết nhất: **046A truy vết pipeline** (schema `drop_reason` / `merge_parent_ids`) · **L_s mất vết theo từng bước** · bảng từng FN · 2 nhóm chỉ số (công người / an toàn) · 3 trạng thái (cải thiện / chưa đủ / có hại) · báo 3 phần · G1 tách "tồn tại" / "có ý nghĩa vận hành" · chạy lại baseline trên GT mới.
- **GPT đúng, Claude sửa:** "chuỗi ≤ 4 đoạn" (Claude · Copilot · Grok) **trái QĐ 166** · guard vùng biên bỏ (vết thật sát biên F071 / F079) · câu Q14 → "GT có thể làm P bị đánh giá thấp đáng kể **trong mẫu đã audit**".
- **GPT sai / không nhận:** đọc sai V6b → đề nghị lật QĐ 166 · θ = trục cáp · N01 sau luật gộp · 3 biến thể U2r · thiếu pilot · mục tiêu "P 22–28 % …" không có trong hồ sơ.
- Kiểm thật: dự đoán RF đã lưu là **sau NMS giữa ô cắt, trước gate / U2** → 046A truy được từ gate trở đi.
- **Chờ Andy:** chấp nhận B′ hoàn chỉnh → EXP-046 v0.3 DRAFT · ALN-197 pilot trước.
Hình: [figs/SC-20261108-08_CONS057_GPT/](figs/SC-20261108-08_CONS057_GPT/) — cách đọc: mỗi hàng = 1 nguồn, mỗi ô = 1 câu; xanh = cùng hướng ý kiến độc lập Claude, vàng = một phần, cam = khác; Q9 / Q14 của GPT "khác" nhưng **GPT đúng** → Claude sửa.

![3 nguồn so với Claude](figs/SC-20261108-08_CONS057_GPT/copilot_grok_gpt_vs_claude_q1_q17.png)

<a id="sc-20261108-07"></a>
### SC-20261108-07 — CONS-056: thêm Grok → **ALN-CONS-057 v0.2**, 3 nguồn cùng lõi B′ (phiên 28)
**Kế hoạch:** bước 8 · ALN-212 · [tổng hợp CONS-057 v0.2](../../consultations/ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) · nguyên văn `ALN-CONS-056/grok_cons056_20261108.md`
**Nội dung:**
- Grok trả lời đủ khuôn Q1–Q17; phân tích 20 mục từng dòng. **3 / 3 nguồn (Claude · Copilot · Grok) cùng lõi:** chẩn đoán ngay · không chọn biến thể trước thước mới · thước + âm khó N01 trước luật gộp.
- **Nhận từ Grok:** điểm GPT hiệu chỉnh (đo precision GPT) thay 2,0 cố định · IoA 2 chiều + khoảng cách tâm theo sợi · audit thêm box từ video khác · rủi ro "mải gộp quên N01".
- **Không nhận:** chọn τ trên pilot (tự mâu thuẫn Q10 / Q15) · khe bằng khoảng cách tâm · đo phân bố trên pilot cũ · box trung bình trọng số · hạ cả nguồn ở gộp · **vẽ lại chỉ E3 + Q4 (sót pilot)**.
- Đính chính Claude Q12: L01 có tổng 19,7 phút (V0) — nhưng không tách theo loại thao tác.
Hình: [figs/SC-20261108-07_CONS057_GROK/](figs/SC-20261108-07_CONS057_GROK/) — cách đọc: mỗi hàng = 1 nguồn tư vấn, mỗi ô = 1 câu; xanh = cùng hướng ý kiến độc lập Claude, vàng = một phần, cam = khác; số bên trái = đếm 3 loại.

![Copilot và Grok so với Claude](figs/SC-20261108-07_CONS057_GROK/copilot_grok_vs_claude_q1_q17.png)

<a id="sc-20261108-06"></a>
### SC-20261108-06 — CONS-056 tư vấn luật gộp EXP-046: Claude độc lập (viết trước) + Copilot → **ALN-CONS-057 v0.1**, phương án B′ tạm (phiên 28)
**Kế hoạch:** bước 8 · ALN-212 · [phiếu CONS-056 v0.2](../../consultations/ALN-CONS-056_20261108_CONSULTATION_REQUEST_EXP046_GOP_U2_GOP_XIEN.md) · [tổng hợp CONS-057](../../consultations/ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md)
**Nội dung:**
- Claude lưu ý kiến **trước** khi đọc tư vấn ngoài (sha `30406a1c…8f77`) → Copilot trả lời Q1–Q17, phân tích 25 mục từng dòng.
- **Đồng thuận:** EXP-046 ngay chỉ chẩn đoán · **không chọn biến thể trước khi vẽ lại thước (ALN-197)** · không WBF · rác xử lý ở nguồn, không ở luật gộp.
- **Copilot sai / yếu:** Q7 chiếu lên "trục cáp" (luật hiện hành đang hỏng) thay vì trục sợi · Q5 quét τ trên 23 ảnh mâu thuẫn Q10 · Q2 "coverage > 70 %" chưa rõ chiều · Q12 trọng số 1 / 2 / 3 không nguồn · Q13 "C" thực là D.
- **Nhận từ Copilot:** đếm "F060-like events" theo τ (mô tả) · chặn bề rộng tương đương · thử tuần tự U2r → gộp xiên.
- Chờ GPT / Grok · Andy quyết B′ → EXP-046 v0.3.
Hình: [figs/SC-20261108-06_CONS057/](figs/SC-20261108-06_CONS057/) — cách đọc: mỗi ô = 1 câu Q1–Q17; xanh = Claude và Copilot cùng hướng, vàng = một phần, cam = khác; chú thích = lý do.

![Claude vs Copilot Q1–Q17](figs/SC-20261108-06_CONS057/claude_vs_copilot_q1_q17.png)

<a id="sc-20261108-05"></a>
### SC-20261108-05 — **EXP-045 v1.0 DONE**: báo cáo §5 / §6 — kết luận GT AUDIT REQUIRED · CA-036 viết báo cáo muộn (phiên 28)
**Kế hoạch:** bước 8 · ALN-203 · [EXP-045 v1.0](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) §4.3 / §5 / §6 · CA-036
**Nội dung:**
- Andy: *"tại sao đã thử nghiệm xong mà vẫn chưa làm báo cáo"* → README v1.0 DONE (T5 gán lặp = bổ sung v1.1 sau 10/11).
- Kết luận: box máy "xoá" chỉ **41 %** rác thật · **22 %** vết thật người chưa vẽ · 11 % lỗi hình học → precision thấp một phần do thước; rác lớn nhất bụi / mốc **N01 42,9 %**; FN **68 %** "máy lệch" do thước rộng / gộp / U2.
- Việc kế: ALN-197 vẽ lại thước trước F2 · ALN-199 âm khó N01 · ALN-212 luật gộp · ALN-195 chuẩn lớp có ngưỡng.
- **CA-036 (đóng):** §5 / §6 để trống từ khi có kết quả tới khi Andy hỏi — từ nay viết cùng lượt.
- Báo cáo Word: [BAO_CAO_THU_NGHIEM.md](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/BAO_CAO_THU_NGHIEM.md) → `ALN-EXP-045_BAO_CAO_THU_NGHIEM_v1.0.docx` (13 trang, 7 biểu đồ + 9 ảnh minh chứng, mỗi hình gắn 1 nhận định).
Hình: [figs/SC-20261108-05_EXP045_DONE/](figs/SC-20261108-05_EXP045_DONE/) — cách đọc: trái = 3 khối box máy bị xoá; giữa = Pareto nguyên nhân rác; phải = tỉ lệ thước thiếu theo nguồn A / B / C.

![EXP-045 run cuối](figs/SC-20261108-05_EXP045_DONE/f1_tong_hop.png)

<a id="sc-20261108-04"></a>
### SC-20261108-04 — **QĐ 171**: duyệt ALN-REF-016 v1.1 — protocol vẽ box LineVue thêm 5 luật + bảng "không vẽ" (phiên 28)
**Kế hoạch:** bước 8 · ALN-211 · [nguồn QĐ 171](../../source/20261108_andy_aln_qd171_duyet_ref016_v11.md) · [REF-016 v1.1](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md)
**Nội dung:** Andy *"duyệt"* → v1.1 APPROVED: **V3b** khác loại → 2 box (QĐ 133 Q3) · **V6b** scratch đứt quãng nhiều box · **V6c** khe theo hướng vết xiên · **V8** vùng dày đặc 1 box vùng (vết rõ riêng vẫn tách) · **V9** ôm sát · bảng "không vẽ": bụi / mốc · khe bụi · vệt biên · sáng nhẹ / thô · discoloration · mép sáng (welded dọc là ngoại lệ) · §3.2b khung ngưỡng so nền cục bộ · chấm vùng `day_dac` kiểu iscrowd (báo kèm số cũ). Số K / X % (ALN-210) và ngưỡng (ALN-195) đặt sau. Dùng cho M1a vẽ lại thước (ALN-197).
Hình: [figs/SC-20261108-04_QD171/](figs/SC-20261108-04_QD171/) — cách đọc: ảnh đối chứng của bảng "không vẽ" — chỉ vết 1 là scratch (vẽ), 2–5 là chấm đen bụi (không vẽ).

![scratch vs chấm đen](figs/SC-20261108-04_QD171/F120_scratch_vs_cham_den_bui.png)

<a id="sc-20261108-03"></a>
### SC-20261108-03 — **QĐ 170**: chấp nhận EXP-045 = GT AUDIT REQUIRED, làm tiếp → trang T5 sẵn · REF-016 v1.1 DRAFT (phiên 28)
**Kế hoạch:** bước 8 · ALN-203 / 211 / 214 · [nguồn QĐ 170](../../source/20261108_andy_aln_qd170_chap_nhan_exp045_lam_tiep.md) · [EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) · [REF-016 v1.1 DRAFT](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md)
**Nội dung:**
- Andy: *"làm tiếp chấp nhận không ngừng"* → QĐ 170.
- `f1.py`: T5 chọn ô theo nhãn đã sửa ghi chú · lượt 1 T5 có **4 góc xám** đánh dấu vùng xét (tránh lỗi hướng dẫn lượt 1) — test 17 / 17. Trang `runs/ALN-EXP-045/lap/trang_l.html` **25 ô** (run `20261108t141236z-89f364`, mù nguồn) → Andy gán **từ 10/11** (≥ 48 giờ).
- **REF-016 v1.1 DRAFT** (ALN-211): V3b khác loại → 2 box (QĐ 133 Q3) · V6b scratch đứt quãng nhiều box · V6c khe theo hướng vết xiên · V8 vùng dày đặc · V9 ôm sát · bảng "không vẽ" bổ sung · khung ngưỡng §3.2b · chấm vùng `day_dac`. Chờ Andy duyệt.
Hình: [figs/SC-20261108-03_QD170/](figs/SC-20261108-03_QD170/) — cách đọc: ô T5 lượt 1, 4 góc xám = vùng cần chấm (không phải box máy / người).

![ô T5 lượt 1](figs/SC-20261108-03_QD170/L001_1.jpg)

<a id="sc-20261108-02"></a>
### SC-20261108-02 — EXP-045: Andy làm rõ 3 nhãn → T2b 8 / 10 đạt → kết luận **GT AUDIT REQUIRED** (phiên 28)
**Kế hoạch:** bước 8 · ALN-203 · [EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) §4.2 · bản sửa `runs/ALN-EXP-045/f1_andy_v1_20261108_sua1.csv` (bản gốc giữ) · run cuối `20261108t141015z-b6c6d5`
**Nội dung (V0 · lời Andy V1):**
- F008 → `bat_dinh` (*"cáp cũ, nhìn xa khó thấy, discoloration và bóng râm … không nhận dạng ra là defect hay không"*) · F086 `khong_vet` → `bat_dinh` (*"có vết nhưng chưa chắc là scratch"*) · **F136 → `khong_vet N04`** (*"không phải lỗi nếu đưa định nghĩa vì bề mặt"* — discoloration = tình trạng bề mặt).
- T2b **8 / 10 = 80 % đạt** · T3 kích hoạt (A 30 %) → theo luật khoá trước: **GT AUDIT REQUIRED** (luật không đổi; sửa nhãn xảy ra sau khi thấy T2b trượt — ghi minh bạch). Rác thật 35 · bất định 14 · N01 42,9 %.
- Việc kế không đổi: **ALN-197** rà / vẽ lại thước trước F2 · T5 từ 10/11.
Hình: [figs/SC-20261108-01_EXP045/](figs/SC-20261108-01_EXP045/) — cách đọc như SC-20261108-01 (hình vẽ lại theo run cuối).

![EXP-045 tổng hợp (run cuối)](figs/SC-20261108-01_EXP045/f1_tong_hop.png)

<a id="sc-20261108-01"></a>
### SC-20261108-01 — EXP-045 tổng hợp lượt chính: **INCONCLUSIVE** (T2b 70 %) · thước thiếu 22 % · rác N01 42 % · FN 68 % do định vị / thước rộng (phiên 28)
**Kế hoạch:** bước 8 · ALN-203 · [EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) §4.2 · run `20261108t135702z-05f02d` · CSV `f1_andy_v1_20261108.csv` (Andy gán 147 ô)
**Nội dung (V0):**
- Sửa tầng 1 theo ghi chú `khong_vet` / `bat_dinh` (luật §4.1): **47 / 147 ô**; báo cả số trước sửa. Thêm `sua_theo_ghi_chu` + `dem_ghi_chu` (2 test mới, 15 / 15 xanh).
- T1 85 ✅ · T2a 15 / 15 ✅ · **T2b 7 / 10 ❌** · T2c 20 % · T3 A **30 %** / gộp 22 % (KTC 0,13–0,33) kích hoạt · T4 **N01 41,7 %** · T5 chờ ≥ 48 giờ.
- Box máy "xoá" (85): rác thật 42 % · thước thiếu 22 % · bất định 15 % · hình học 11 % · đúng 9 %. FN (25): `may_lech` 68 % (thước rộng / gộp). **F− 3 / 10 có vết thật cả người lẫn máy bỏ sót** → recall đang đo cao giả.
- Kết luận theo luật khoá trước: **INCONCLUSIVE** (T2b). Andy: *"tất cả kế hoạch phát sinh đưa vào trong bản kế hoạch thử kế tiếp"* → 10 việc §4.2 (ALN-195 · 197 · 199 · 203 · 209 · 210 + mới **ALN-211** REF-016 v1.1 · **212** gộp xiên / F060 · **213** abrasion gần giá đỡ · **214** sửa trang audit). 0 USD.
Hình: [figs/SC-20261108-01_EXP045/](figs/SC-20261108-01_EXP045/) — cách đọc: trái = box máy bị xoá chia 3 khối (đỏ rác thật, cam hình học, tím thước thiếu); giữa = rác theo mã N; phải = tỉ lệ "thước chưa vẽ" theo nguồn, vạch 25 % là ngưỡng T3.

![EXP-045 tổng hợp](figs/SC-20261108-01_EXP045/f1_tong_hop.png)

<a id="sc-20261107-15"></a>
### SC-20261107-15 — **QĐ 169**: duyệt EXP-045 v0.2 → trang gán F1 + FN audit sẵn sàng (phiên 28)
**Kế hoạch:** bước 8 · ALN-203 · [nguồn QĐ 169](../../source/20261107_andy_aln_qd169_duyet_exp045_v02.md) · [EXP-045 v0.2](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) §4.0
**Nội dung:**
- Test `test_f1_audit.py` (13) → `f1.py`. Gom từ tệp đã lưu: A 71 · B 10 · C 122 · E 34 · F+ 32 · F− 20 · G 25 → **lượt 1 147 ô** (BOX A + B + C = 85). Ảnh A / B 20 / 20 train-eligible.
- Trang `runs/ALN-EXP-045/trang/trang_f.html` (mù nguồn, 2 lượt). **Chờ Andy gán lượt 1** (~70–105 phút ước). 0 USD.
Hình: [figs/SC-20261107-15_QD169/](figs/SC-20261107-15_QD169/) — cách đọc: ô mẫu ở lượt 2; đỏ = box đang xét, xanh lá = thước, xanh dương = box máy khác (lượt 1 cùng vùng nhưng không có box).

![ví dụ lượt 2](figs/SC-20261107-15_QD169/vi_du_luot2.jpg)

<a id="sc-20261107-14"></a>
### SC-20261107-14 — **QĐ 168**: duyệt phương án CONS-055 §4 → EXP-045 v0.2 DRAFT (phiên 28)
**Kế hoạch:** bước 8 · ALN-203 · [nguồn QĐ 168](../../source/20261107_andy_aln_qd168_duyet_cons055_exp045_v02.md) · [EXP-045 v0.2](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md)
**Nội dung:**
- Andy "ok" phương án gộp Copilot + GPT. EXP-045 v0.2: tầng 1 có vết? (không box) → tầng 2 quan hệ GT (box máy + GT) · 8 nhóm (A B C D E F+ F− G) · lượt 1 ~140 ô · T1–T7 · kết luận ĐẠT / **GT AUDIT REQUIRED** / INCONCLUSIVE · bảng kết quả → làm gì khoá trước.
- README **chờ Andy duyệt** (QĐ 109) → test `test_f1_audit.py` → `f1.py`. 0 USD.
Hình: [figs/SC-20261107-14_QD168/](figs/SC-20261107-14_QD168/) — cách đọc: số ô lượt 1 mỗi nhóm; xanh dương là 3 nhóm box máy bị xoá dùng cho cổng T3.

![mẫu lượt 1](figs/SC-20261107-14_QD168/mau_luot1.png)

<a id="sc-20261107-13"></a>
### SC-20261107-13 — Tư vấn Copilot + GPT cho EXP-045 (precision thấp vì cái gì) → ALN-CONS-055 v0.1 (phiên 28)
**Kế hoạch:** bước 8 · ALN-203 (F1, QĐ 165) · [ALN-CONS-055](../../consultations/ALN-CONS-055_20261107_CONSULTATION_REPORT_TONG_HOP_EXP045_F1_AUDIT.md) · [EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) v0.1
**Nội dung:**
- Copilot APPROVE (làm trước retrain; thêm `manh_vo`; T1 ≥ 150). GPT duyệt mục tiêu + kiến trúc, **chưa duyệt chạy v0.1**: phân loại 2 tầng (có vết? → quan hệ GT) · đối chứng dương / âm tách · nhóm G vết cả người lẫn máy bỏ sót · T3 theo nguồn · kiểm lặp người · trạng thái `GT AUDIT REQUIRED`.
- Claude gộp: giao diện 2 lượt (không box → box máy + GT) · lượt 1 ~140 ô (≥ 80 box A + B + C) · T2c kiểm thiên "giữ" bằng nhóm B · âm khó chỉ từ A + B · không đổi QĐ 165. Chờ Andy duyệt §4 → EXP-045 v0.2. 0 USD.
Hình: [figs/SC-20261107-13_CONS055/](figs/SC-20261107-13_CONS055/) — cách đọc: xanh = tỉ lệ box Andy xoá khi duyệt thật, đỏ = tỉ lệ thước Q4 tính "xoá"; EXP-045 tìm vì sao chênh.

![L01 vs Q4](figs/SC-20261107-13_CONS055/xoa_l01_vs_q4.png)

<a id="sc-20261107-12"></a>
### SC-20261107-12 — **QĐ 167**: duyệt ALN-REF-016 v1.0 — protocol vẽ box + chấm LineVue (phiên 28)
**Kế hoạch:** bước 8 · ALN-202 Done (M0, QĐ 165) → ALN-196 B2-box mở · [nguồn QĐ 167](../../source/20261107_andy_aln_qd167_duyet_ref016.md) · [REF-016 v1.0](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md)
**Nội dung:**
- Andy duyệt nguyên nội dung: 1 vùng vết = 1 box · gộp ≤ 0,5 sợi (chuỗi gộp hết, QĐ 166) · `bat_dinh` bỏ khỏi đếm · vết giao nhau mỗi vết 1 box · `bat_dinh` ≤ 10 % / lô · chấm IoU 0,3 · chia theo video · đường cơ sở V0 (P 0,148 · R 0,424 · 4,90 thao tác / ảnh). sha256 `410492f6e5dbe3b4…`.
- Phản biện GPT (IoA cho `bat_dinh`, mẫu số 10 %, tách GT thiếu / máy thiếu, kiểm lặp người) chưa đưa vào — cần QĐ mới. 0 USD.
Hình: [figs/SC-20261107-12_QD167/](figs/SC-20261107-12_QD167/) — cách đọc: xám = đường cơ sở V0 khoá trong REF-016, xanh lá = đích vòng 1; mọi cải tiến chấm cùng thước này.

![V0 vs đích](figs/SC-20261107-12_QD167/v0_vs_dich.png)

<a id="sc-20261107-11"></a>
### SC-20261107-11 — **QĐ 166**: chuỗi đoạn vết gộp hết theo luật 0,5 sợi (phiên 28)
**Kế hoạch:** bước 8 · ALN-202 (M0, QĐ 165) · [nguồn QĐ 166](../../source/20261107_andy_aln_qd166_chuoi_doan_gop_het.md) · [REF-016](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) V2 / V6
**Nội dung:**
- GPT phản biện REF-016 v0.1 → duyệt có điều kiện (P0: `bat_dinh` · cách đo V2 · V5 ghép 1–1). Andy chốt câu P0.2: chuỗi A–B–C mọi khe ≤ 0,5 sợi → **gộp hết 1 box**, không trần chiều dài — đúng code `gop_vet_dai` đang chạy (EXP-044 Q4 ĐẠT).
- Ghi thật: khe hiện đo theo **trục dọc ảnh** (box thẳng), không theo góc sợi.
- Các sửa REF-016 v0.2 khác chưa duyệt. 0 USD.
Hình: [figs/SC-20261107-11_QD166/](figs/SC-20261107-11_QD166/) — cách đọc: đen = đoạn vết, xanh = box sau gộp; trái mọi khe nhỏ → 1 box, phải có khe lớn → 2 box.

![chuỗi gộp hết](figs/SC-20261107-11_QD166/chuoi_gop_het.png)

<a id="sc-20261107-10"></a>
### SC-20261107-10 — Tổng kết phiên 27: IoU 0,3 · gộp 0,5 sợi · kế hoạch tăng P / R (QĐ 161–165)
**Kế hoạch:** bước 5 → 10 · [ALN-SES-20261107-27](../../sessions/2026-11/ALN-SES-20261107-27.md) · [RPT-032 v1.0](../../reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md)
**Nội dung:**
- 43 tin Andy · **5 QĐ** (161 IoU 0,3 LineVue · 162 / 163 duyệt EXP-044 · 164 gộp 0,5 sợi · 165 kế hoạch 8 giai đoạn) · 1 EXP DONE (EXP-044) · 3 README DRAFT (EXP-043 · REF-016 · EXP-045) · 5 hồ sơ tư vấn (CONS-050…054: GPT · Copilot · Grok) · 0 CA mới · 0 USD.
- Code: `be_rong_soi.py` (23 test) + bước gộp trong `stage1_lo.py`. Test **1081 passed** · check_docs 0 vi phạm. **Chưa commit** (HEAD `3cdf080`, 4 commit chưa push).
- Việc kế: Andy duyệt REF-016 (ALN-202) + EXP-045 (ALN-203).
Hình: [figs/SC-20261107-10_SES27/](figs/SC-20261107-10_SES27/) — cách đọc: xám = nháp trước phiên, xanh dương = sau gộp 0,5 sợi, xanh lá = đích vòng 1 QĐ 165; cột phải là số thao tác người / ảnh (thấp hơn là tốt).

![tổng kết phiên 27](figs/SC-20261107-10_SES27/p27_tong_ket.png)

<a id="sc-20261107-09"></a>
### SC-20261107-09 — **QĐ 165**: duyệt kế hoạch tăng precision + recall 8 giai đoạn (phiên 27)
**Kế hoạch:** bước 8 → 10 · [RPT-032 v1.0](../../reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) §3A · [CONS-054](../../consultations/ALN-CONS-054_20261107_CONSULTATION_REPORT_TONG_HOP_KE_HOACH_PRECISION_RECALL.md) §4 · [nguồn QĐ 165](../../source/20261107_andy_aln_qd165_duyet_ke_hoach_precision_recall.md)
**Nội dung:**
- Andy "duyệt" kế hoạch gộp 3 AI: M0 protocol → **F1 + FN audit (cổng: "vết thật chưa vẽ" ≥ 25 % → sửa thước trước)** → D1 B2-box → F2 + D2 âm khó A / B / C → D3 độ phân giải → F3 ngưỡng trên validation theo video → F4 verifier có điều kiện → nghiệm thu mù E3 + Q4 + video mới. Đích vòng 1: P @ 0,3 ≥ 0,30 · R @ 0,3 ≥ 0,50 · R tâm ≥ 0,85 · công −25 % (đường cơ sở 0,148 / 0,424 / 0,776 / 4,90 thao tác).
- B2 tách: **ALN-196 B2-box** (1 lớp, không chờ B1) · **ALN-207 B2-lớp** (sau B1). Backlog mới ALN-202…208.
- README DRAFT chờ Andy: [ALN-REF-016](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) protocol vẽ v1 (3 câu: nhãn `bat_dinh` · vết giao nhau · `bat_dinh` ≤ 10 %) · [ALN-EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) F1 + FN audit (~300 ô, 6 nhóm, mù nguồn, 2 tầng).
- 0 USD.
Hình: [figs/SC-20261107-09_QD165/](figs/SC-20261107-09_QD165/) — cách đọc: 8 giai đoạn trái → phải; ô đỏ là cổng quyết, ô xám chỉ làm khi cần.

![kế hoạch 8 giai đoạn](figs/SC-20261107-09_QD165/ke_hoach_8_giai_doan.png)

<a id="sc-20261107-08"></a>
### SC-20261107-08 — Tư vấn Copilot cho kế hoạch tăng precision / recall → ALN-CONS-054 v0.1 (phiên 27)
**Kế hoạch:** bước 5 → 8 · [RPT-032](../../reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) · [CONS-053](../../consultations/ALN-CONS-053_20261107_CONSULTATION_REQUEST_KE_HOACH_PRECISION_RECALL.md) · [CONS-054](../../consultations/ALN-CONS-054_20261107_CONSULTATION_REPORT_TONG_HOP_KE_HOACH_PRECISION_RECALL.md) · [REF-013 v2.0](../../references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md)
**Nội dung:**
- REF-013 viết lại v2.0 (bối cảnh tới 07/11) — link dùng mỗi lần đổi phiên AI / tư vấn ngoài; CONS-053 = phiếu cho RPT-032.
- Copilot: thứ tự F → D → M → T · **thêm verifier "vết / không vết" sau detector (F4)** · F1 thêm nhãn trùng / cắt vụn / quá to · âm khó 1 : 1–2, không lớp not_defect · ô 512 / 768 / SAHI · đích = thao tác / ảnh.
- **Claude kiểm:** câu "78 % công người là box rác" chưa chắc — L01 người thật chỉ loại **10 / 69 (14 %)**, Q4 thước tính **~72 %** "xoá" → F1 phải có nhãn **"vết thật chưa vẽ"** trước khi học verifier. Mẫu hiện có ~98 âm / ~135 dương (Copilot đòi 300 / 300).
- **Grok (phiên đầu)** — CONS-054 v0.2: hiểu ngữ cảnh khá tốt (1 lớp · 6 GB · QĐ 119 · Hydro ngang ↔ LineVue dọc); 3 chỗ sai: (1) "0 → 20 ảnh +0,21 R" — **do phiếu Claude ghi nhầm** (0,35 → 0,56 là khởi tạo Hydro vs COCO cùng ~20 ảnh) → đã sửa CONS-053 / RPT-032; (2) chọn ngưỡng trên Q4 (sai luật); (3) "vết thật chưa vẽ → tăng recall" (đúng ra làm precision thấp giả → sửa thước). Ý mới: hard-negative mining tự động · ảnh âm 0,8–1,5 : 1 · trộn Hydro ≤ 20–30 % · thước phụ 15–20 ảnh video mới.
- **GPT (phiên mới)** — CONS-054 **v0.3 tổng hợp 3 AI**: GPT hiểu ngữ cảnh tốt nhất (không bị câu sai phiếu dẫn lệch; tách "vết thật chưa vẽ" khỏi FP; không chọn ngưỡng trên thước). Ý mới: M0 khoá protocol vẽ trước · FN audit · F1 2 tầng · verifier có điều kiện · ablation âm khó A / B / C · đích vòng 1 P@0,3 ≥ 0,30 · R@0,3 ≥ 0,50 · R tâm ≥ 0,85 · công −25 %. Kế hoạch gộp 8 giai đoạn, 4–6 ngày.
- 0 USD · 0 QĐ.
Hình: [figs/SC-20261107-08_CONS054/](figs/SC-20261107-08_CONS054/) — cách đọc: cùng kiểu nháp, người duyệt thật loại ít hơn nhiều so với số thước tính.

![L01 vs Q4](figs/SC-20261107-08_CONS054/l01_vs_q4.png)

<a id="sc-20261107-07"></a>
### SC-20261107-07 — **QĐ 164**: khe gộp vết dài 0,5 sợi cho máy + người vẽ (phiên 27)
**Kế hoạch:** bước 5 · J05 · ALN-201 · [nguồn QĐ 164](../../source/20261107_andy_aln_qd164_gop_05_soi.md) · [FID-014](../../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) v1.7 §3.14 · `configs/stage1_nhap.yaml` `gop_vet_dai`
**Nội dung:**
- Andy giữ 0,5 sợi (*"Giữ kết quả hiện tại: 0.5 strand"*) → *"duyệt"*.
- **Máy:** nháp Stage 1 gộp box cùng trục khe ≤ 0,5 sợi sau lọc dải cáp; sợi lấy bảng video → đo ảnh → loại cáp. Thử khô trên nháp L01 đã lưu: 69 → 63 box. Áp từ lô Stage 1 kế tiếp (sha cấu hình mới).
- **Người:** QĐ 133 Q1 "≤ 1 sợi" → **"≤ 0,5 sợi"** (FID-014 v1.7).
- **Vào model:** khi nhãn train vẽ theo luật này (B2, ALN-196) → train lại (B4, ALN-199); thước vẽ lại cùng luật (B2d, ALN-197).
Hình: [figs/SC-20261107-07_QD164/](figs/SC-20261107-07_QD164/) — cách đọc: căn cứ chọn 0,5 sợi (EXP-044): xám pilot, cam Q4.

![căn cứ 0,5 sợi](figs/SC-20261107-07_QD164/gop_theo_muc.png)

<a id="sc-20261107-06"></a>
### SC-20261107-06 — **ALN-EXP-044 DONE**: gộp vết dài theo sợi — 0,5 sợi giảm ~1 thao tác / ảnh, tăng cả P và R @ IoU 0,3 (phiên 27)
**Kế hoạch:** bước 5 · J05 · ALN-201 · [EXP-044](../../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) v1.0 DONE · QĐ 161 / 163
**Nội dung:**
- Bảng sợi khoá (Andy xác nhận thước chéo): loại cáp A 69 px · B 56 px · C 44 px / sợi (vuông góc sợi).
- Pilot (chọn mức, out-of-fold): **0,5 sợi** — từ 1 sợi trở lên luật nối các vết khác nhau, R@0,3 tụt.
- **Q4 một lượt (3 seed):** thao tác người **5,91 → 4,90 / ảnh (−17 %)** · P@0,3 0,113 → 0,148 · R@0,3 0,388 → 0,424 · cả 3 seed cùng chiều, không video nào xấu đi. IoU 0,5 và R tâm giảm nhẹ (box gộp to hơn).
- Nhãn người vi phạm luật 0,5 sợi: 20 % (pilot) · 29 % (Q4) → thước chưa theo luật → B2d.
- Đề xuất chờ Andy: đưa luật 0,5 sợi vào pipeline v0 · sửa / giữ QĐ 133 Q1 "1 sợi" · bảng sợi vào hồ sơ khách. 0 USD.
Hình: [figs/SC-20261107-06_EXP044_DONE/](figs/SC-20261107-06_EXP044_DONE/) — cách đọc: trục ngang = khe gộp (số sợi); xám = pilot (chọn mức), cam = Q4 (thước); vạch đứt = mức chọn 0,5.

![gộp theo mức](figs/SC-20261107-06_EXP044_DONE/gop_theo_muc.png)

<a id="sc-20261107-05"></a>
### SC-20261107-05 — **QĐ 162 / 163**: duyệt ALN-EXP-044 (v0.1 → v0.2) · khảo sát bề rộng sợi LineVue theo video (phiên 27)
**Kế hoạch:** bước 5 · J05 · ALN-201 · [EXP-044](../../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) v0.2 APPROVED · [nguồn QĐ 162](../../source/20261107_andy_aln_qd162_duyet_exp044.md) · [nguồn QĐ 163](../../source/20261107_andy_aln_qd163_duyet_exp044_v02.md)
**Nội dung:**
- QĐ 162 duyệt v0.1 → Andy: *"Không dùng ngưỡng cố định theo pixel"* · *"phải khảo sát"* · *"Camera khác là hỏng, Khách mới khác LineVue là hỏng, Hydro đang dùng tư duy theo sợi"* → v0.2 → **QĐ 163**. Nguyên tắc: ngưỡng hình học trên ảnh khách tính theo **bề rộng sợi**.
- Bước `soi` (V0, 0 USD, `src/autoline/be_rong_soi.py` + 14 test): đo khoảng cách khe tối giữa sợi trong mask dải cáp, 55 ảnh (pilot 25 + Q4 30), 19 nhóm video. Lần 1 (tự tương quan) chỉ đo được 9 / 55 → xem ảnh: cáp thường chỉ 3–4 sợi dẹt → đổi cách đo (test mới đỏ trước).
- Kết quả máy: cáp `new_inspection` (dải ~275 px) **65–76 px / sợi** (~3,8 sợi thấy) — khớp số cũ 72–78 · cáp `old_video_2/3/4` (dải ~453 px) **57 px** (~8 sợi — nghi máy bắt cách 1 khe) · `old_video_1` (dải ~125 px) **44 px**. Máy không đo được: `inspection_04 / 05 / 40`, `old_old_video_1`.
- Số px / sợi chênh 44–76 px (1,7 lần) → ngưỡng px cố định sai, đúng như Andy nói. **Chờ Andy xác nhận thước từng video** trước bước gộp.
- Andy: *"vẽ xoay góc theo góc nghiêng của sợi mới xác định chính xác"* → thêm `goc_soi` (tensor cấu trúc, test trước): góc xoắn **−12° đến −16°** (cáp A / B), **+7°** (cáp C); bề rộng **vuông góc sợi** = khe ngang × cos góc: A **64–74 px** (trung vị 69) · B **55,5–56,6 px** · C **43,6 px**. Thước vẽ chéo theo sợi (hình dưới). Kiểm ảnh 1:1: B đúng 1 khe / sợi (rút lại nghi ngờ "bắt cách 1 khe"); `old_video_1` (Q4) = `old_old_video_1` (pilot) cùng tệp gốc → gộp khoá video theo tên tệp.
Hình: [figs/SC-20261107-05_EXP044_SOI/](figs/SC-20261107-05_EXP044_SOI/) — cách đọc: vạch đỏ chạy chéo theo góc sợi, cách nhau 1 sợi; đúng khi vạch nằm trên khe tối giữa các sợi.

![thước sợi theo video](figs/SC-20261107-05_EXP044_SOI/soi_theo_video.png)

<a id="sc-20261107-04"></a>
### SC-20261107-04 — **QĐ 161**: LineVue số chính IoU 0,3 · Hydro IoU 0,5 (phiên 27)
**Kế hoạch:** quản lý đo lường · bộ FINAL · [nguồn QĐ 161](../../source/20261107_andy_aln_qd161_iou_03_linevue.md) · [CONS-040](../../BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) v1.4 · [RPT-012](../../BO_CHOT/README.md) v1.2 · AIMS v2.20 E10 · SRS v3.7 BO-04
**Nội dung:**
- Andy: *"hydro 0.5 có thể. nhưng linevue 0.5 là khó do mảnh nhỏ và tập trung vào long scratch"* · *"nếu để 0.5 thì không bao giờ được"* → **"ok"**.
- Căn cứ: long scratch LineVue rộng trung vị 25 px — lệch ngang 10 px (≈ nửa sợi) là IoU 0,43 (trượt 0,5); Hydro rộng ~108 px cùng lệch vẫn 0,83.
- **LineVue:** P / R / F1 @ IoU 0,3 là số chính, kèm 0,5 + ghép tâm. **Hydro:** giữ 0,5, kèm 0,3. Số cũ giữ nguyên.
- Còn mở (chờ "làm"): đo bề rộng sợi theo video + code luật gộp / tách QĐ 133 Q1 — IoU 0,3 không sửa được lỗi cắt / gộp vết dài.
Hình: [figs/SC-20261107-04_QD161/](figs/SC-20261107-04_QD161/) — cách đọc: trục ngang = box lệch bao nhiêu px; đường cam (LineVue) cắt IoU 0,5 ở ~8 px, đường xanh (Hydro) chưa tới 0,5 dù lệch 30 px.

![IoU theo lệch](figs/SC-20261107-04_QD161/iou_theo_lech.png)

<a id="sc-20261107-03"></a>
### SC-20261107-03 — Copilot trả lời phiếu CONS-050 → tổng hợp ALN-CONS-052 v0.1 (EXP-043 = kiểm chuẩn lớp) (phiên 27)
**Kế hoạch:** bước 2 · J01 · ALN-200 · ALN-195 (B1) · [CONS-052](../../consultations/ALN-CONS-052_20261107_CONSULTATION_REPORT_TONG_HOP_EXP043_DINOV2.md) v0.1 · [EXP-043](../../../../experiments/ALN-EXP-043_20261107_DINOV2_TREN_NHAN_ANDY/README.md) v0.1
**Nội dung:**
- Copilot: EXP-043 là **thí nghiệm kiểm chuẩn lớp** (gouge-nick / abrasion có phải lớp riêng so với long scratch không), không phải chọn classifier.
- 17 ý: nhận 7 · nhận có sửa 8 · thiếu chi tiết 1 · không nhận 1. Không nhận "probe ≫ kNN mới có tín hiệu" (sai phương pháp — so đối chứng hình học K5).
- Ý mới đáng lấy: 3 nhánh A LineVue · B Hydro · C 3 lớp chung · crop xoay trục + chuẩn hoá cỡ · top-2 · **lặp người 100 box ngày 1 / ngày 7** (v3 = ngày 1, gán lại từ 14/11).
- Claude kiểm thêm (V0): video `_29` chứa **66 % gouge-nick** → để-một-video-ra phải báo theo từng video · 28 box nguồn `old_old_*` · 131 box thuộc 50 ảnh Gold LVL v1 (dùng nhãn Andy mới — không vi phạm QĐ 92, ghi giới hạn).
- Phương án EXP-043 v0.2 (10 điểm) chờ GPT + Andy quyết. 0 USD · 0 QĐ.
- **Cập nhật v0.2 (GPT trả lời CONS-050 v0.2):** giá trị EXP-043 = **tách 3 nguyên nhân** (lớp không có ranh giới · người áp chưa ổn · đặc trưng chưa đủ) → thêm bảng logic **lặp người × đặc trưng** (CONS-052 §4.1). GPT sửa lỗi v0.1: Hydro chia theo **cáp** (lượt quay cùng cáp = cùng vết vật lý). Crop C0 / C1 518 không xoay · bỏ K1–K6 → luật đọc có điều kiện. Bản GPT **mất Q11–Q21** khi dán → chờ Andy dán lại.
Hình: [figs/SC-20261107-03_CONS052/](figs/SC-20261107-03_CONS052/) — cách đọc: phần đỏ = số box của lớp nằm trong video `_29`; đỏ càng lớn thì để `_29` ra càng làm nhánh học thiếu mẫu.

![video _29](figs/SC-20261107-03_CONS052/video29_chi_phoi.png)

<a id="sc-20261107-02"></a>
### SC-20261107-02 — Tư vấn GPT "chuẩn lỗi chung Hydro + LineVue": đánh giá (ALN-CONS-051) + phiếu ALN-CONS-050 v0.2 cho EXP-043 (phiên 27)
**Kế hoạch:** bước 2 · J01 · ALN-200 · ALN-195 (B1) · ALN-199 (B4) · [EXP-043](../../../../experiments/ALN-EXP-043_20261107_DINOV2_TREN_NHAN_ANDY/README.md) v0.1 DRAFT · [CONS-050](../../consultations/ALN-CONS-050_20261107_CONSULTATION_REQUEST_EXP043_DINOV2_NHAN_ANDY.md) v0.2 · [CONS-051](../../consultations/ALN-CONS-051_20261107_CONSULTATION_REPORT_DANH_GIA_GPT_CHUAN_LOI_CHUNG.md) v0.1
**Nội dung:**
- Andy hỏi GPT kế hoạch tổng thể (chuẩn lỗi chung → train RF-DETR → gọi đúng lớp). Claude kiểm số: "R 56 % / P 25 %" = RPT-017 (RF-DETR khởi tạo Hydro 1 lớp, **R 0,56 · P 0,28 @ IoU 0,3**); "RF 80 %" = tìm lỗi Hydro **trong miền** (78,5) — không suy ra LineVue.
- Đánh giá 17 ý GPT: đồng ý 13 · một phần 2 · không nhận 2 (chuyên gia gán mù — dự án không có chuyên gia; GPT gọi tên làm cổng trước train). Ý mới đáng lấy: **ảnh âm trong Class Card · RF-DETR 3 nhánh H / L / H+L · catalog lớp + bật lớp theo khách**.
- Phương án P1–P7 (chưa QĐ): đồng thuận = mốc Hydro + Andy gán lại mù; phần trùng EXP-043 → CONS-050 v0.2 §1.2h + Q18–Q21 → Andy gửi lại GPT.
- 0 USD · 0 QĐ · chưa commit.
Hình: [figs/SC-20261107-02_CONS051/](figs/SC-20261107-02_CONS051/) — cách đọc: mỗi thanh = số ý GPT theo mức Claude nhận; nhãn trục ghi các ý không nhận / nhận một phần.

![CONS-051 đánh giá GPT](figs/SC-20261107-02_CONS051/cons051_danh_gia_gpt.png)

<a id="sc-20261107-01"></a>
### SC-20261107-01 — Tổng kết phiên 26 (07/11): Andy đánh dấu lớp đúng 702 ảnh GPT (ALN-200)
Hình: [figs/SC-20261107-01_SES26/](figs/SC-20261107-01_SES26/)
**Kế hoạch:** ALN-200 (RPT-029 APPROVED, QĐ 160) · [ALN-SES-20261107-26](../../sessions/2026-11/ALN-SES-20261107-26.md) · [RPT-030](../../reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/README.md)
**Nội dung:**
- 10 tin · 0 QĐ · 0 USD · test 1058 passed · chưa commit.
- Trang đánh dấu nhanh `danh_dau.html` thay sửa Excel; Andy gán lớp đủ 702 / 702 ảnh (`danh_dau_andy_v3_20261107.csv`). Thêm 2 lớp Andy đặt: **abrasion (mòn bề mặt)** 31 · **khác (corrosion / bóc lớp)** 5; "không lỗi" = GPT báo sai 5.
- Tên GPT trên LineVue: "scratch" khớp mắt Andy 155 / 169; "gouge" / "scrape" / "abrasion" lẫn lộn (gouge 85 → Andy gouge 33 · long scratch 43). Hydro: Andy = chuyên gia 189 / 206.
- Việc kế: ALN-200 README bước 2 DINOv2 trên nhãn Andy → Andy duyệt · ALN-195 B1.
Cách đọc: mỗi thanh = số ảnh Andy xếp vào lớp đó; cam = LineVue, xanh = Hydro.

![Phiên 26](figs/SC-20261107-01_SES26/ses26_lop_andy.png)

<a id="sc-20261106-14"></a>
### SC-20261106-14 — Tổng kết phiên 25 (06/11): nghiệm thu `_09` · GPT thấy gì trên LineVue / Hydro · bản đồ định nghĩa · kế hoạch bộ train chuẩn v1
Hình: [figs/SC-20261106-14_SES25/](figs/SC-20261106-14_SES25/)
**Kế hoạch:** tổng kết phiên · [ALN-SES-20261106-25](../../sessions/2026-11/ALN-SES-20261106-25.md) · [ALN-DAY-20261106](../../daily/2026-11/ALN-DAY-20261106.md)
**Nội dung:**
- 26 dòng hàng đợi (~74 tin) · QĐ 156–160 · RPT-025 … 031 (RPT-029 APPROVED) · EXP-039 … 042 DONE · CA-035 mở · backlog ALN-190 … 200 · chi GPT ~1,79 USD · test 1058 passed · commit theo lệnh Andy "end và commit hôm nay" (chưa push).
- Việc kế: ALN-200 (Andy đánh dấu RPT-030 → DINOv2 bước 2) · ALN-195 (B1 REF chuẩn lớp v1) · ALN-030.
Cách đọc: mỗi thanh = số hạng mục phiên 25 tạo / chốt.

![Phiên 25](figs/SC-20261106-14_SES25/ses25_tong_ket.png)

<a id="sc-20261106-13"></a>
### SC-20261106-13 — **CA-035**: Claude dựng sai 2 thí nghiệm lọc / bản đồ hình (EXP-041 · EXP-042) (phiên 25)
**Kế hoạch:** sai sót · bước 2 · J01 · ALN-193 / 194 · [EXP-041](../../../../experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/README.md) · [EXP-042](../../../../experiments/ALN-EXP-042_20261106_LOC_NHAN_GPT_NGHI_LAN/README.md)
**Nội dung:**
- Andy: *"detect này sai trầm trọng"* · *"đầu tiên là lọc hình gpt và rf detect là việc làm dễ mà vì sao sai"*.
- Nguyên nhân do Claude dựng: chạy RF-DETR 7 lớp trên cả ảnh LineVue **không lọc dải cáp** (bắn bu-lông / kẹp) · lấy **tên GPT làm mốc lọc** dù đã biết các nhóm trùng hình · **crop rộng dính nền** · luật số đo sai thứ tự · **không xem ảnh trước khi lập bảng**.
- Khắc phục: quy tắc mới cho mọi bước lọc / bản đồ hình — lọc dải cáp trước · crop sát / che ngoài box · mốc = nhãn người · xem ảnh mẫu trước · kiểm thứ tự luật. Làm lại = EXP mới, chờ Andy duyệt. CA-035 MỞ.
Hình: [figs/SC-20261106-13_CA035/](figs/SC-20261106-13_CA035/) — cách đọc: các hàng "RF 7 lớp · LineVue" = box RF-DETR rơi vào bu-lông / kẹp (khung xanh lá).

![EXP-041 bắn bu-lông](figs/SC-20261106-13_CA035/exp041_ban_bu_long.png)

<a id="sc-20261106-12"></a>
### SC-20261106-12 — **QĐ 159** (EXP-042) · **QĐ 160** ("duyệt all": EXP-041 + **RPT-029 kế hoạch bộ train chuẩn v1**) · EXP-041 / 042 DONE · RPT-031 (phiên 25)
Hình: [figs/SC-20261106-12_QD159_160/](figs/SC-20261106-12_QD159_160/) (script `experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/rf.py` · `experiments/ALN-EXP-042_20261106_LOC_NHAN_GPT_NGHI_LAN/loc.py`)
**Kế hoạch:** ALN-191 Done (RPT-029 APPROVED → tách ALN-195 B1 · 196 B2 · 197 B2d · 198 B3b · 199 B4 + B5) · ALN-193 / 194 Done · bước 2 · J01 · [RPT-029](../../reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) · [EXP-041](../../../../experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/README.md) · [EXP-042](../../../../experiments/ALN-EXP-042_20261106_LOC_NHAN_GPT_NGHI_LAN/README.md) · [RPT-031](../../reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/README.md)
**Nội dung:**
- **QĐ 160:** kế hoạch bộ train chuẩn v1 APPROVED (79 ảnh LineVue + Hydro quy đổi · chuẩn 2 tầng, gouge / nick ứng viên · chia đoạn vết dài · tiêu chí bàn giao đề xuất). Đổi chuẩn thật ở B1 (QĐ riêng).
- **RPT-031 (GPT):** GPT đặt tên theo cỡ box; LineVue scratch / gouge / scrape / hư sợi giống hình 0,97–0,99; cùng tên khác bộ chỉ 0,57–0,66. Đính chính EXP-040: "abrasion Hydro tối hơn nền" là đọc ngược dấu.
- **EXP-042:** lọc nhãn GPT bằng tâm DINOv2 đánh dấu 288 / 398 box (72 %) → **không thu hẹp** được việc cho Andy; gợi ý số đo có ích hơn (9 / 11 box Andy gạch rơi vào "giống scratch"). Hướng mới: Andy gán mẫu ~60 box rồi học từ nhãn Andy.
- **EXP-041 (RF-DETR):** 7 lớp Hydro trên Hydro bám lớp chuyên gia (deposit 90 / 118 · long scratch 72 / 77 …); **trên LineVue bắn bu-lông / kẹp** (deposit 444 box, 442 không trúng vết Andy); 1 lớp học thêm pilot bắn đúng vạch mảnh (38 / 76 trúng long scratch Andy).
Cách đọc: mỗi hàng = 1 lớp RF-DETR × bộ; khung xanh lá = box RF-DETR; chữ dưới ảnh = lớp người · tên GPT tại box.

![EXP-041](figs/SC-20261106-12_QD159_160/exp041_rf_tung_lop.png)

<a id="sc-20261106-11"></a>
### SC-20261106-11 — **QĐ 158** · ALN-EXP-040 v1.0 DONE + ALN-RPT-029 / 030: **bản đồ định nghĩa lỗi** (GPT · người · RF-DETR) · kế hoạch bộ train chuẩn v1 · bảng quan sát (phiên 25)
Hình: [figs/SC-20261106-11_EXP040/](figs/SC-20261106-11_EXP040/) (script `experiments/ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/bd.py`)
**Kế hoạch:** ALN-191 (RPT-029 DRAFT, chờ Andy) · ALN-192 (EXP-040, QĐ 158, 0 USD) · bước 2 · J01 · [README EXP-040](../../../../experiments/ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/README.md) · [RPT-029](../../reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) · [RPT-030](../../reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/README.md)
**Nội dung:**
- Cây thay thế (CV theo ảnh): **tên GPT không bám đặc điểm đo được** (LineVue khớp 0,36 < đoán đông nhất 0,40; Hydro 0,43 < 0,47); **lớp chuyên gia Hydro bám rõ** (0,55 vs 0,14) theo dài · độ tối · tỉ lệ.
- Bản đồ số đo: crushed Andy LineVue **21 × 60 px** ≈ cỡ scrape / gouge / dent GPT (25–33 × 48–131) → ứng viên lớp **gouge / nick**; long scratch LineVue 29 × 176 vs Hydro 60 × 786.
- DINOv2: **Hydro và LineVue tách hẳn** (khác miền); LineVue scratch / scrape / gouge GPT cùng cụm với long scratch Andy; Hydro welded / crushed / deposit trộn.
- RF-DETR: 1 lớp nhìn box + mép rãnh (vài box dựa bu-lông / nền); 7 lớp đúng lớp chuyên gia 76 / 99 (đã học Hydro), nhầm bent → spaced.
- RPT-029 v0.1 DRAFT: kế hoạch bộ train chuẩn v1 (79 ảnh LineVue + Hydro quy đổi, nháp hợp GPT + RF-DETR out-of-fold, gold vẽ mù). RPT-030: bảng quan sát 702 ảnh / 49 tên.
Cách đọc: t-SNE — mỗi chấm 1 box; ô trên trái tô theo tên GPT, trên phải theo lớp người, dưới trái theo bộ dữ liệu.

![t-SNE](figs/SC-20261106-11_EXP040/ban_do_tsne.png)

<a id="sc-20261106-10"></a>
### SC-20261106-10 — **QĐ 157** · ALN-EXP-039 v1.0 DONE: **GPT zero-shot tự gọi tên vết trên 258 khung Hydro** (phiên 25)
Hình: [figs/SC-20261106-10_EXP039/](figs/SC-20261106-10_EXP039/) (script `experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/ten_hy.py`)
**Kế hoạch:** ALN-190 · bước 6 · J01 / J03 · README [ALN-EXP-039](../../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/README.md) (QĐ 157, Andy "duyêt") · `gpt-6.1-sol` ×1 cả khung, prompt nguyên văn LVL-EXP-037 A-box · **1,70 USD** (trần 2)
**Nội dung:**
- 258 khung (226 có vết + 32 sạch) · **264 box · 29 tên** · 79 % box rộng > 40 px · 22 % không trúng vết chuyên gia nào.
- 3 tên đầu = 52 %: *broken strand* 68 (trúng **broken thật 27 = 40 %**) · *strand damage* 37 (welded 12 · crushed 9) · *surface abrasion* 32 (deposit 14 · long scratch 7).
- **Họ xước (scratch / abrasion / gouge, 96 box) → long scratch chỉ 12 (13 %)** — sửa kết luận mẫu 29 box (8 / 11); luật gom LineVue RPT-027 v1.2 **không dùng cho Hydro**. corrosion → deposit 6 / 7.
- welded / crushed / bent không có tên riêng; spaced được gọi *loose strand / strand separation / birdcaging* (trúng spaced 16 / 26). GPT vẽ trúng 33 % vết spaced, 34 % long scratch, 88 % deposit, 85 % welded.
- RPT-028 Phụ lục H thêm §5b (bảng tên Hydro ↔ LineVue theo nhóm). Kết luận: không dùng tên GPT để điền lớp Hydro.
- **Hình dáng theo nhóm tên (EXP-039 §5.7, `hinh_ten.py`):** 10 trang ảnh mọi box Hydro (ID `HA*-nnn`, cùng kiểu RPT-026 Phụ lục A) + 8 trang so sánh LineVue ↔ Hydro (`A1…A8.png` trong thư mục hình). Cùng tên, box Hydro rộng hơn ~1,4–2 lần; gouge LineVue = rãnh mảnh, Hydro = lỗ / đốm tối; hư sợi Hydro = sợi đứt / bung.
Cách đọc: mỗi hàng = 1 tên GPT; khung đỏ = box GPT; chữ xanh = lớp chuyên gia tại chỗ box · bề rộng px.

![EXP-039 trang 1](figs/SC-20261106-10_EXP039/ten_01.png)

<a id="sc-20261106-09"></a>
### SC-20261106-09 — ALN-RPT-028: **GPT zero-shot nhìn thấy gì so với định nghĩa chuyên gia** — Hydro + LineVue (phiên 25)
Hình: [figs/SC-20261106-09_RPT028/](figs/SC-20261106-09_RPT028/) (script `docs/records/reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA/so_dinh_nghia.py`)
**Kế hoạch:** yêu cầu Andy phiên 25 (hàng đợi #27–#29) · bước 2 / 6 · J01 / J03 · báo cáo [ALN-RPT-028](../../reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA/README.md) — chỉ đọc log EXP-017 / EXP-019 / ALN-044 / E3 / Q4, 0 USD
**Nội dung:**
- Hydro, đưa box chuyên gia: GPT gọi đúng long scratch 90 % · spaced 83 % · welded 63 % · broken 61 % · deposit 59 % · **crushed 33 %** · **bent 11 %**; tự tìm vết: welded 85 % · deposit 60 % · spaced 6 %.
- Dấu hiệu GPT thấy trùng định nghĩa ở spaced (khe 65 %) · broken (đầu đứt 60 %) · crushed (ép bẹp 90 %); không trùng ở long scratch (rãnh dọc 21 %) · bent (lệch 13 %); "ép bẹp" có ở 6 / 7 lớp → không phân biệt.
- LineVue: long scratch gọi đúng 97 %; **crushed của Andy: GPT gọi crushed 0 / 99** (81 long scratch), câu mô tả 0 chữ dập / ép → thêm bằng chứng cho QĐ 138 / ALN-176.
- **Phụ lục H (Andy "khảo sát toàn bộ data hydro … làm tương tự báo cáo linevue"):** 810 box GPT trên Hydro — rộng TV **70 px**, **to dày 57 %**, chỉ 4 % < 20 px (LineVue: 24 px, dài mảnh 43 %); box > 40 px trúng vết chuyên gia **85 %**, < 20 px **1 / 15**; tên tự đặt 29: *broken strand* 8 (**0 broken thật**) · họ xước → **long scratch 8 / 11** · corrosion → deposit 4 / 4; hỏi từng lớp → GPT báo có cả khung không có lớp (welded 16 / 18).
Cách đọc: hàng = lớp chuyên gia; cột = dấu hiệu GPT trả "có"; ô đỏ = dấu hiệu thuộc định nghĩa của lớp đó.

![Hydro thuộc tính](figs/SC-20261106-09_RPT028/h1_hydro_thuoc_tinh.png)

<a id="sc-20261106-08"></a>
### SC-20261106-08 — ALN-RPT-027: **Pareto tên GPT trên LineVue** — 9 / 38 tên = 82 % box · cỡ < 20 / 20–40 / > 40 px · đối chiếu 7 lớp Hydro (phiên 25)
Hình: [figs/SC-20261106-08_RPT027/](figs/SC-20261106-08_RPT027/) (script `docs/records/reports/ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/pareto.py`)
**Kế hoạch:** yêu cầu Andy phiên 25 (hàng đợi #22) · bước 6 · J03 · báo cáo [ALN-RPT-027](../../reports/ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/README.md) — chỉ đọc log, 0 USD
**Nội dung:**
- 438 box GPT có tên · 38 tên; **80/20: 9 tên = 82 %** (long scratch · scraping · surface abrasion · surface gouge · surface scratch · surface gouging · gouge · scratch · strand abrasion) — đều họ xước.
- Bề rộng box chia đều: < 20 px 34 % · 20–40 px 31 % · > 40 px 35 %; < 20 px = vết nhỏ thật (gouge / scratch), > 40 px = vùng rộng (surface abrasion, corrosion).
- **v1.2 (nhận xét Andy: scratch / abrasion / gouge = long scratch · crushed = dập bẹp cục bộ):** **long scratch 403 (92 %)** · crushed 5 (1 %) · bent / welded 0. **Kiểm trên Hydro (EXP-017 M1, 236 vết chuyên gia × 3):** GPT dùng *abrasion* → long scratch 57 % · *scrape* → long scratch 58 % · *dent / flatten* → crushed 44 % · *gouge* nhập nhằng (long scratch 33 % / crushed 35 %) → nhận xét Andy đúng hướng; gouge cần xem riêng.
- (lịch sử) Đối chiếu Hydro **v1.1 theo quan sát Andy** ("long scratch: gom các loại scratch chung, crush: gouge + abrassion +scraping"): **crushed 238 (54 %)** · **long scratch 170 (39 %)** · khác 30 (7 %) · bent / welded 0; long scratch nghiêng vết mảnh (< 20 px 53 %), crushed nghiêng vùng rộng (> 40 px 41 %). Prompt tự do chỉ 2 / 198 box dùng đúng chữ lớp Hydro. (v1.0: Claude đối chiếu theo nghĩa — long scratch 57 %, gouge 20 %, abrasion 15 %.)
Cách đọc: cột cam = tên trong nhóm 80 %; đường đen = % cộng dồn; đường đỏ = 80 %.

![Pareto](figs/SC-20261106-08_RPT027/p1_pareto.png)

<a id="sc-20261106-07"></a>
### SC-20261106-07 — ALN-RPT-026 v2.0: **GPT zero-shot tự thấy gì trên LineVue** — vết dày / mảnh · khả năng đặt tên (phiên 25)
Hình: [figs/SC-20261106-07_RPT026/](figs/SC-20261106-07_RPT026/) (script `docs/records/reports/ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/khao_sat.py`)
**Kế hoạch:** yêu cầu Andy phiên 25 (hàng đợi #19–#22: "không cần so trên andy" · "dày mỏng và khả năng đặt tên" · "hình đại diện 80/20") · bước 6 · J03 · báo cáo [ALN-RPT-026](../../reports/ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/README.md) — chỉ đọc log, 0 USD
**Nội dung:**
- 549 lượt gọi · 178 ảnh · **1.509 box GPT** (LVL + AutoLine), `gpt-6.1-sol` zero-shot; không so nhãn người.
- Hình box GPT: **dài mảnh 43 %** · gọn 23 % · ngắn nhỏ 18 % · to dày 17 % (rộng TV 24 px × dài 128 px); hỏi cả ảnh → vùng to (rộng 56 px), cắt dải cáp + v2.3 → mảnh ~10–20 px.
- Ảnh thư mục `good` bị khoanh gần như `anomaly` (v2.3 3,9 vs 4,5 box / ảnh); 3 lượt cùng ảnh: 56–65 % box lặp cả 3.
- Tên: 438 box · **38 tên** · **92 % họ xước**; dài mảnh → surface scratch, ngắn nhỏ → (surface) gouge, to dày → surface abrasion; prompt gợi tên → long scratch.
Cách đọc: ảnh LineVue thật chọn theo 80/20 (thành phần box gần phân bố chung); màu = hình box, chữ = tên GPT tự đặt.

![Đại diện 80/20](figs/SC-20261106-07_RPT026/h5_dai_dien_80_20.png)

<a id="sc-20261106-06"></a>
### SC-20261106-06 — QĐ 156: **nghiệm thu `_09` chỉ 10 ảnh** (bỏ chạy lại E3 + Q4) · ALN-030 chạy xong: **trúng 17 / 23 điểm lỗi** trên video mới (phiên 25)
Hình: [figs/SC-20261106-06_QD156/](figs/SC-20261106-06_QD156/) (script `scripts/nghiem_thu_09.py ve`)
**Kế hoạch:** [nguồn QĐ 156](../../source/20261106_andy_aln_qd156_nghiem_thu_chi_09.md) · [FID-002 v0.6](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) §3.3 – §3.4 · ALN-030 · bước 5 / 8 · J02 / J05 · báo cáo [ALN-RPT-025](../../reports/ALN-RPT-025_20261106_NGHIEM_THU_09/README.md)
**Nội dung:**
- Andy: "_09 làm đi" sau khi Claude xác nhận E3 / Q4 đã có số của cùng model (EXP-027 / 032) → QĐ 156 sửa QĐ 154 mục 2.
- Chạy một lần pipeline v0 `stage1_nhap.yaml` (`5a827421…`: Qwen → SAM 3 dải cáp · GPT v2.3 1 lượt · RF-DETR Hydro 1 `p23_hydro1_s0` · U2 · top 7 · lọc dải k = 8) trên 10 khung `_09`, khoá sha trước ([khoa_nghiem_thu.json](../../reports/ALN-RPT-025_20261106_NGHIEM_THU_09/khoa_nghiem_thu.json)); 0,084 USD.
- Kết quả (V2): **trúng 17 / 23 (0,74)** · sót 6 · 65 box (6,5 / ảnh; GPT 36 · RF 29) · 46 box không chứa điểm · 2 ảnh không lỗi có 4 box (GPT).
- Đánh giá: tìm vết trên video mới không rơi mạnh (hướng như R tâm Q4 0,82). Andy xem hình N09-03: GPT tìm được cả vết mảnh · box máy là đoạn tách từ box lớn Andy · Andy vẽ thiếu nhiều vết → "thừa" 46 là cận trên, **không** phải số box sai. Đề xuất chốt `stage1_nhap.yaml` làm pipeline v0 → FID-002 DONE → bước 9 — **chờ Andy**.
Cách đọc: cam = GPT · xanh dương = RF-DETR · vòng xanh lá = điểm lỗi Andy chấm mù.

![N09-04](figs/SC-20261106-06_QD156/N09-04.jpg)

<a id="sc-20261106-05"></a>
### SC-20261106-05 — **Tổng kết phiên 24** (06/11): 12 tin · QĐ 154–155 · FID-002 v0.6 APPROVED · CA-034 · Andy chấm điểm 10 ảnh `_09`
Hình: [figs/SC-20261106-05_SES24/](figs/SC-20261106-05_SES24/) (script `scripts/fig_ses24_tong_ket.py`)
**Kế hoạch:** [ALN-SES-20261106-24](../../sessions/2026-11/ALN-SES-20261106-24.md) · ALN-030 · [FID-002 v0.6](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md)
**Nội dung:**
- 12 tin Andy · QĐ 154 (nghiệm thu không vẽ gold `_09`) · QĐ 155 (FID-002 v0.6 APPROVED) · CA-034 mở + đóng (Claude tự thêm mục 3 vào QĐ 153).
- Code `split/linevue.py` + `cvat_09.py` (14 test) · leak_guard chặn train E3 + Q4 · 0 gần trùng giữa 17 video · khoá chia theo video + 10 khung `_09` · Andy chấm 23 điểm lỗi / 4 bat_dinh / 2 ảnh không lỗi (CVAT task 57; thêm nhãn box vì CVAT không hiện tool điểm — lấy tâm box).
- Chưa chạy máy trên `_09`: chờ Andy "chạy" (chốt `stage1_nhap.yaml` = pipeline v0, ~0,09 USD) / "bỏ" (ALN-030). Andy: "sao claude cứ quần ở đây" — bài học: 1 câu, 1 lựa chọn.
- Test 1058 xanh · check_docs 0 · chưa commit.
Cách đọc: mỗi cột = một ảnh `_09`; xanh = điểm lỗi Andy đặt, xám = chỗ không chắc; đây là đáp án máy sẽ được so (trúng / sót / thừa).

![điểm Andy _09](figs/SC-20261106-05_SES24/diem_andy_09.png)
<a id="sc-20261106-04"></a>
### SC-20261106-04 — QĐ 155: **FID-002 v0.6 APPROVED** · chia LineVue khoá theo video · 10 khung `_09` đã chọn · 0 gần trùng giữa video · CA-034 đóng (phiên 24)
Hình: [figs/SC-20261106-04_QD155/](figs/SC-20261106-04_QD155/) (script `scripts/fig_qd155_gan_trung_video.py`)
**Kế hoạch:** [nguồn QĐ 155](../../source/20261106_andy_aln_qd155_duyet_fid002_v06.md) · [FID-002 v0.6](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · bước 5 · J02
**Nội dung:**
- Andy "duyệt" → FID-002 v0.6 APPROVED, 3 câu §6 theo khuyến nghị; CA-034 đóng.
- Code: `src/autoline/split/linevue.py` + `tests/test_split_linevue.py` (13 test, viết đỏ trước) · `leak_guard` chặn train theo vai trò bộ nhãn (gold E3 + Q4 `thuoc_quyet_dinh`) · `gold_registry` nhãn E3 trỏ bản QĐ 138.
- Đo (V2, dHash 256 bit, 2.202 ảnh 17 video): Hamming nhỏ nhất tới ảnh **khác video** — 0 % ≤ 30 bit · 1,9 % ≤ 40 · min 31 · trung vị 71; 20 cặp gần nhất đều `_04` ↔ `_05` (cùng phía train) → chia trọn video không rò.
- Khoá: `projects/autoline/split/linevue/split_linevue_v1.json` (train 1.821 tệp = 1.782 + 39 tệp old_defect_folder · `_09` 194 · `_14` 226) sha `309b8c31…` · `chon_09_v1.json` 10 khung (8 cụm anomaly / 11 + 2 cụm good, seed 20261106) sha `8ade79f9…` · sổ đọc `_09` dòng 1.
- Việc kế: Andy chấm điểm mù 10 ảnh `_09` → khoá cấu hình → chạy nghiệm thu một lần.
Cách đọc: cột = % ảnh có ảnh ở video KHÁC gần hơn ngưỡng; thấp = các video không trùng nhau.

![gần trùng giữa video](figs/SC-20261106-04_QD155/gan_trung_giua_video.png)
<a id="sc-20261106-03"></a>
### SC-20261106-03 — QĐ 154: **nghiệm thu LineVue trên E3 + Q4 (đáp án đã có) + chấm điểm ~10 ảnh `_09`** — không vẽ gold `_09` · CA-034 · FID-002 v0.6 DRAFT (phiên 24)
Hình: [figs/SC-20261106-03_QD154/](figs/SC-20261106-03_QD154/) (script `scripts/fig_qd154_nghiem_thu.py`)
**Kế hoạch:** [nguồn QĐ 154](../../source/20261106_andy_aln_qd154_nghiem_thu_e3_q4_cham_diem_09.md) · [FID-002 v0.6](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · CA-034
**Nội dung:**
- Andy: "vì sao vẽ lại làm gì" · "kế hoạch là chạy nghiệm thu" · "đáp án đã có 5 pilot rồi" · "B".
- **CA-034:** mục 3 QĐ 153 (gold `_09` vẽ mù 40–60 khung, thay QĐ 57) là Claude tự thêm vào lời "A" → gạch; QĐ 57 mục 2 (nghiệm thu chấm điểm) giữ.
- Thước nghiệm thu: E3 20 (chính, chưa train) + Q4 30 (phụ, cờ lạc quan); pilot / E2 / L01 không làm thước. `_09`: Andy chấm điểm mù ~10 ảnh trước khi xem máy. Cấu hình box nháp thô A khoá sha, chạy một lần.
- Chia theo video (QĐ 153 mục 1–2) giữ. FID-002 v0.6 DRAFT — chờ Andy duyệt.
Cách đọc: mỗi cột = một bộ ảnh LineVue; màu = vai trong nghiệm thu (xám = học, không làm thước).

![thước nghiệm thu](figs/SC-20261106-03_QD154/thuoc_nghiem_thu.png)

<a id="sc-20261106-02"></a>
### SC-20261106-02 — **Tổng kết phiên 23** (05 → 06/11): 95 tin · QĐ 141–153 · bước 7 khép · FID-008 DONE · LineVue chia theo video
Hình: [figs/SC-20261106-02_SES23/](figs/SC-20261106-02_SES23/) (script `scripts/fig_ses23_tong_ket.py`)
**Kế hoạch:** [ALN-SES-20261105-23](../../sessions/2026-11/ALN-SES-20261105-23.md) · [lưu đồ FINAL EN](../../BO_CHOT/luu_do_stage_0_1_2_en.html)
**Nội dung:**
- 95 tin Andy · 13 QĐ (141–153) · FID-008 v1.0 DONE · EXP-030 / 036 DONE · EXP-038 v0.1 DRAFT · RPT-023 v1.0 · RPT-024 v0.1 · FID-002 v0.5 DRAFT · CA-033 mở · tư vấn GPT (EXP-030 → QĐ 145).
- Cuối phiên: DATASET_TABLE.xlsx bỏ cột cụm LineVue + sửa lỗi đếm Q4 (23 → 30) / L01 (6 → 10) theo video; lưu đồ FINAL EN ghi tên + mã mọi bộ dữ liệu; lưu đồ VI sửa ô kho chưa xem (≈ 1.474).
- Test 1044 xanh · check_docs 0 vi phạm · data_table 0 biến động · commit + push theo lệnh Andy.
Cách đọc: mỗi cột = một bộ ảnh LineVue Andy đã vẽ / sẽ vẽ, màu = vai; tất cả nằm trong 1.782 ảnh phía train.

![bộ ảnh LineVue](figs/SC-20261106-02_SES23/bo_anh_linevue.png)
<a id="sc-20261106-01"></a>
### SC-20261106-01 — QĐ 153: **chia LineVue theo video** — train 15 video · gold `_09` · test `_14` · FID-002 v0.5 DRAFT (phiên 23)
Hình: [figs/SC-20261106-01_QD153/](figs/SC-20261106-01_QD153/) (script `scripts/fig_qd153_chia_video.py`)
**Kế hoạch:** CA-033 · [nguồn QĐ 153](../../source/20261106_andy_aln_qd153_chia_linevue_theo_video.md) · [FID-002 v0.5](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md)
**Nội dung:**
- Andy chọn **A** (theo video) thay B (theo đoạn lỗi — LineVue không có mã vết, cần đệm ≥ 300 khung, Q4 Q20 / Q03 cách pilot 138 / 246 khung).
- Train 15 video 1.782 ảnh (pilot · E2 · L01 học; E3 · Q4 → kiểm nội bộ) · gold `_09` 194 (Andy vẽ mù 40–60 khung theo cụm) · test `_14` 226 (mở 1 lần).
- Đính chính: FID-002 đã có v0.4 DRAFT (01–02/11, chưa duyệt) — Claude báo nhầm "chưa viết"; v0.5 viết lại theo QĐ 153, chờ Andy duyệt.

![chia theo video](figs/SC-20261106-01_QD153/chia_theo_video.png)
<a id="sc-20261105-20"></a>
### SC-20261105-20 — **CA-033**: thử nghiệm LineVue chạy khi chưa có phép chia chính thức (FID-002) · đo đệm khung · E3 / Q4 không gần trùng ảnh học (phiên 23)
Hình: [figs/SC-20261105-20_CA033/](figs/SC-20261105-20_CA033/) (script `scripts/fig_ca033_dem_khung.py`)
**Kế hoạch:** CA-033 (PROJECT_STATUS) · FID-002 (chưa viết) · FID-001 R08
**Nội dung:**
- Andy: "TRƯỚC KHI LÀM GÌ PHẢI EDA VÀ SPLIT CHƯA? TẠI SAO MODEL ĐÃ XONG RỒI NÓI CHƯA CÓ KẾ HOẠCH SPLIT LINEVUE" — EDA có (EXP-000 / 010 / 011), Hydro chia khoá (FID-001); LineVue chỉ niêm phong _09 / _14 (QĐ 30); FID-002 v0.4 DRAFT có từ 01–02/11 nhưng chưa duyệt, lỗi thời (đính chính 06/11: Claude báo nhầm "chưa viết").
- Đo (V2, dHash 256 bit, mọi cặp cùng video): LineVue gần trùng 96 % @1–3 khung · **29 % @21–30** (đệm E3 hiện tại) · 5 % @121–300 · 1 % @301–1.000; Hydro 10–18 % tới 300 khung (cả video giống nhau) → đệm Hydro ±15 khung gần như vô tác dụng; lượt 01 ↔ 02 cùng cáp gần trùng 90 %.
- Tác động lên số đã báo: E3 20 / Q4 30 ảnh so ảnh học pilot 23 + L01 → **0 ảnh gần trùng**, gần nhất 32 / 27 bit.
- Việc: FID-002 (chia LineVue theo video) trước thí nghiệm LineVue mới · Hydro thêm kiểm để-một-cáp-ra (FID-001 v1.4).

![gần trùng theo khoảng khung](figs/SC-20261105-20_CA033/gan_trung_theo_khoang_khung.png)
<a id="sc-20261105-19"></a>
### SC-20261105-19 — QĐ 152: **đưa 36 ảnh `old_defect_folder` (cách ly) vào học** — lớp hiếm welded / bent · CVAT task 56 (phiên 23)
Hình: [figs/SC-20261105-19_QD152/](figs/SC-20261105-19_QD152/) (script `scripts/fig_qd152_lop_hiem.py`)
**Kế hoạch:** ALN-189 · [nguồn QĐ 152](../../source/20261105_andy_aln_qd152_dua_39_anh_cach_ly_vao_hoc.md) · [nguồn C38 bent](../../source/20261105_andy_aln189_c38_bent_strand.md)
**Nội dung:**
- 39 ảnh `old_old_defect_folder` (RPT-007 R18, cách ly từ 30/10) — Andy xem: C38 **bent strand** (sợi bản giãn bung), phần lớn còn lại **welded** → lớp đang thiếu (5 bộ nhãn: welded 4 vết · bent 0).
- `gold_registry.yaml` `releases`: thả **chỉ mục đích train** (vẫn trong `quarantined_videos` → không vào lô ngẫu nhiên, không gold / thước / nhãn giả).
- 3 cặp **trùng byte** (C13 = C26 · C15 = C28 · C16 = C27) → giữ **36 ảnh**; khoá `runs/ALN-189/danh_sach_khoa.json` sha `311edac8…`.
- CVAT **project 17 · task 56 · job 56** (36 ảnh, vẽ mù) → Andy vẽ → khoá → bộ nhãn `cach_ly_c39` (train). Xử lý như mọi ảnh: cắt dải cáp + chuẩn hoá sợi; thanh kim loại sau cáp = support rộng (Andy), không phải khung robot.

![welded / bent](figs/SC-20261105-19_QD152/welded_bent_hien_co.png)
<a id="sc-20261105-18"></a>
### SC-20261105-18 — QĐ 151: bỏ ALN-181 (gộp cặp lỗi thời) · **ALN-EXP-038 v0.1 DRAFT** — điền lớp đầu-cuối từ nháp Stage 0 trên nhãn mới (phiên 23)
Hình: [figs/SC-20261105-18_QD151/](figs/SC-20261105-18_QD151/) (script `scripts/fig_qd151_lop_sau_aln176.py`)
**Kế hoạch:** ALN-182 (→ EXP-038) · ALN-181 bỏ · Stage 1 ô 7–8 · [nguồn QĐ 151](../../source/20261105_andy_aln_qd151_dien_lop_dau_cuoi_nhan_moi.md) · [README EXP-038 v0.1](../../../../experiments/ALN-EXP-038_20261105_DIEN_LOP_DAU_CUOI_NHAN_MOI/README.md)
**Nội dung:**
- Andy chỉ ra crushed / long scratch đã tách (ALN-176 đổi 119 / 139) → đề xuất gộp cặp của Claude (ALN-181, dựa EXP-029 nhãn cũ) **sai, bỏ**.
- EXP-029 đo trên box ground truth (chọn từ tư vấn CONS-047) → Stage 1 thật điền lớp lên box nháp: EXP-038 số chính **R đầu-cuối @ 0,5** từ nháp Stage 0 (box thô A), chẩn đoán trên box GT; 0 USD, không train, dùng lại nháp + `fold.json` có sẵn.
- Nhãn mới: pilot long scratch 55 / 76 (V0); E3 ~48 / 60 · Q4 ~48 / 55 (V2 suy) → so với **đường cơ sở "luôn long scratch"**.
- Chờ Andy duyệt README (4 câu §9).

![lớp trước / sau ALN-176](figs/SC-20261105-18_QD151/lop_truoc_sau_aln176.png)
<a id="sc-20261105-17"></a>
### SC-20261105-17 — QĐ 150: **FID-008 v1.0 DONE** (nghiệm thu) · ALN-180 Done · N12 tách ALN-188 (phiên 23)
Hình: [figs/SC-20261105-17_QD150/](figs/SC-20261105-17_QD150/) (script `scripts/fig_qd150_nghiem_thu_fid008.py`)
**Kế hoạch:** ALN-180 → Done · bước 7 · [nguồn QĐ 150](../../source/20261105_andy_aln_qd150_nghiem_thu_fid008.md) · [FID-008 v1.0 §8](../../../features/ALN-FID-008_20261104_MASK_OBB.md)
**Nội dung:**
- Nghiệm thu §4: T1 15 · T2 7 · T3 2 · T4 5 · T5 3 · T6 9 · T9 6 · T10 8 test = **55 xanh** (không GPU); T7 thử khô SAM 3 thật ĐẠT (EXP-030 `thu`); T8 đã đo (IoU P1 ↔ P2 tv 0,80 / 0,81).
- Phá thử: percentile 2 / 98 → 0 / 100 (vá trong bộ nhớ) → T2 chấm xa trục + T3 **đỏ** → test bắt được lỗi.
- Phạm vi: code đúng đặc tả; Stage 1 không dùng module trong luồng mặc định (QĐ 148 / 149).
- FID-000 N12 (IoU đa giác vào `score.py`) → **ALN-188** Backlog ưu tiên 6.
- Báo cáo nghiệm thu: [ALN-RPT-023 v1.0](../../reports/ALN-RPT-023_20261105_NGHIEM_THU_FID008_MASK_OBB/README.md) + Word.

![FID-008 nghiệm thu](figs/SC-20261105-17_QD150/nghiem_thu_fid008.png)
<a id="sc-20261105-16"></a>
### SC-20261105-16 — QĐ 149: **Stage 1 giao (A) box / OBB + lớp** — không mask pixel mỗi vết · ALN-183 Done (phiên 23)
Hình: [figs/SC-20261105-16_QD149/](figs/SC-20261105-16_QD149/) (chụp lưu đồ FINAL EN ô 6–9 đã cập nhật)
**Kế hoạch:** ALN-183 → Done · Stage 1 ô 7–9 · [nguồn QĐ 149](../../source/20261105_andy_aln_qd149_stage1_box_obb_lop.md) · [RPT-022 §4](../../reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/README.md)
**Nội dung:**
- Andy chọn **(A)**: đầu ra Stage 1 mỗi vết = box (nháp thô A, QĐ 148) / OBB tuỳ chọn + lớp; phương án (B) mask pixel mỗi vết **bỏ** → U2 / FID-014 §3.15 không làm.
- Người duyệt sửa box + lớp, **không duyệt mask vết** → phần `mask_approved` của CONS-040 X8 không áp cho vết (mask dải cáp vẫn dùng nội bộ).
- Việc kéo theo: FID-009 phần B chỉ còn box + lớp (engine lớp ALN-181); bộ FINAL (CONS-040 X8 + lưu đồ VI) cần cập nhật cùng — chờ Andy cho làm.
- Chưa rõ: Andy quyết hay khách đã trả lời — nếu có thư khách thì chép bổ sung vào source.

![Stage 1](figs/SC-20261105-16_QD149/luu_do_en_stage1.png)
<a id="sc-20261105-15"></a>
### SC-20261105-15 — QĐ 148: **khép bước 7** — ALN-EXP-030 **v1.0 DONE (KHÔNG ĐẠT)** · Stage 1 giữ box nháp thô A · ALN-186 Done (phiên 23)
Hình: [figs/SC-20261105-15_QD148/](figs/SC-20261105-15_QD148/) (`b2_R05_nhanh.png` từ `experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/make_fig_b2.py` · `luu_do_en_buoc7_8.png` chụp lưu đồ FINAL EN đã cập nhật)
**Kế hoạch:** ALN-180 / ALN-168 / ALN-186 → Done · bước 7 (ô 4 slide A) · [nguồn QĐ 148](../../source/20261105_andy_aln_qd148_khep_buoc7_dong_exp030.md) · [README EXP-030 v1.0](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) · Word `ALN-EXP-030_BAO_CAO_THU_NGHIEM_v1.0.docx`
**Nội dung:**
- EXP-030 §9.8 cả 3 câu theo khuyến nghị: **bỏ kiểm lỗi mask** 36 mẫu (lệch kế hoạch, ghi §5) · **Stage 1 (FID-009 phần B) giữ box nháp thô A** · đóng EXP-030.
- Kết luận theo luật ghi trước: **KHÔNG ĐẠT** — D − B Q4 −0,018 · E − B Q4 −0,036 (< +0,05). A cao nhất: R @ 0,5 pilot 0,408 · Q4 0,164; gộp / co / SAM / loang đều thấp hơn.
- `mask_obb.py` (FID-008 v0.4, 55 test) giữ làm công cụ tuỳ chọn; mask cho khách là câu ALN-183 (James).
- Lệch box nằm ở chiều dài vết dài (EXP-036) → việc của detector / dữ liệu: đề xuất **ALN-187** (Backlog, để sau).
- Lưu đồ FINAL EN + PNG: bước 7 / 8 / Stage 1 cập nhật hiện trạng (không đổi thiết kế); bản VI chưa cập nhật.

![EXP-030 b2](figs/SC-20261105-15_QD148/b2_R05_nhanh.png)
<a id="sc-20261105-14"></a>
### SC-20261105-14 — QĐ 147: README ALN-EXP-036 APPROVED → **DONE v1.0: box nháp lệch vì bắt thiếu chiều dài vết dài**, không phải bề ngang (phiên 23)
Hình: [figs/SC-20261105-14_EXP036/](figs/SC-20261105-14_EXP036/) (script `experiments/ALN-EXP-036_20261105_BOX_NHAP_LECH_KIEU_NAO/lk.py`)
**Kế hoạch:** ALN-186 · bước 8 · [nguồn QĐ 147](../../source/20261105_andy_aln_qd147_duyet_exp036.md) · [README EXP-036 v1.0](../../../../experiments/ALN-EXP-036_20261105_BOX_NHAP_LECH_KIEU_NAO/README.md)
**Nội dung:**
- Pilot 76 vết × nháp Stage 1 (147 box), không Q4 / E3: `khop` 31 · `sot` 13 · `ngan` 13 · `to` 8 · `chia_nho` 5 · `hep` 4 · `lech` 2. Vết dài khớp 33 % (18 / 54) vs vết ngắn 59 %; vết xoay 21 % vs thẳng 47 %.
- Nhóm lệch lớn nhất `ngan` 13 / 32 (40,6 %, sát ngưỡng 40 %) + `sot` 10 vết dài → máy **bắt thiếu / không bắt vết dài**.
- "Nếu thì": nới bề ngang × 1,5 → R 0,395 · × 2 → 0,211 (A 0,408) → **bác giả thuyết V3 EXP-030 §6** (đã đính chính); gộp lý tưởng (trần) 0,474.
- Đề xuất (Andy quyết): tăng khả năng bắt trọn vết dài — RF-DETR học box người vẽ LineVue (Stage 2) / GPT prompt "một box trùm vết dài"; dừng hậu xử lý box.

![EXP-036](figs/SC-20261105-14_EXP036/f1_nhom_L_W.png)

<a id="sc-20261105-13"></a>### SC-20261105-13 — QĐ 146: README ALN-EXP-030 v0.6 APPROVED · **b2 XONG: không nhánh nào hơn nháp thô A** (D − B, E − B < +0,05 trên Q4) (phiên 23)
Hình: [figs/SC-20261105-13_EXP030_B2/](figs/SC-20261105-13_EXP030_B2/) (script `experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/make_fig_b2.py`)
**Kế hoạch:** ALN-180 · bước 7 · [nguồn QĐ 146](../../source/20261105_andy_aln_qd146_duyet_exp030_v06.md) · [README EXP-030 v0.6 §5–6](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md)
**Nội dung:**
- b2 (`run-20261105t185508z-78cea8`, 17 phút GPU): pilot chọn g 0,5 · D = crop B S256 k2,0 → khoá `khoa_b2.json` → Q4 một lượt (ghi sổ).
- R @ 0,5 (box thẳng) pilot / Q4: **A nháp thô 0,408 / 0,164** · gộp 0,382 / 0,127 · B gộp + co 0,276 / 0,109 · C SAM cả ảnh 0,355 / 0,109 · D SAM crop 0,342 / 0,091 · E loang 0,289 / 0,073.
- So sánh ghi trước: **D − B** pilot +0,066 (KTC 0,024–0,129) · Q4 −0,018 (−0,077–0,054) → < +0,05 · **E − B** +0,013 / −0,036 → < +0,05. Ngoài luật: B < A — mọi bước làm box gọn đều kéo R xuống so với box Andy vẽ; R tâm A 0,76–0,78 (tìm đúng chỗ, lệch hình box).
- Số phụ: mọi nhánh làm xấu nhiều vết hơn làm tốt; tầng E không tầng nào giúp; T8 P1 ↔ P2 trung vị 0,80. **Chờ Andy** (README §9.8): bỏ kiểm lỗi mask · Stage 1 giữ box nháp thô · đóng EXP-030.

![b2](figs/SC-20261105-13_EXP030_B2/b2_R05_nhanh.png)

<a id="sc-20261105-12"></a>### SC-20261105-12 — QĐ 145: giữ nhánh E như ghi trước · README ALN-EXP-030 v0.6 DRAFT (số phụ ghi trước cho b2) · `m3.py` b2 viết xong (chưa chạy) (phiên 23)
Hình: [figs/SC-20261105-12_QD145/](figs/SC-20261105-12_QD145/) (script `scripts/fig_qd145_tang_e.py`)
**Kế hoạch:** ALN-180 · bước 7 · [nguồn QĐ 145](../../source/20261105_andy_aln_qd145_giu_e_them_so_phu_b2.md) · [README EXP-030 v0.6](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md)
**Nội dung:**
- Andy đưa đánh giá GPT (`Andy_Note/GPT.md`: chọn giữ E, đo công bằng, chống thiên lệch chọn mẫu) → Claude phân tích: đồng ý; GPT hiểu nhầm b2 chạy trên box người vẽ (thực tế: box nháp máy, thước Andy vẽ mù, Q4 chưa đọc) → Andy "dong y a".
- README v0.6 §3.4 thêm 4 số phụ ghi trước: tỉ lệ ra OBB + chất lượng có điều kiện · lên / rớt ngưỡng theo vết so với box gộp · phân tầng E theo σₙ (< 15 · 15–40 · ≥ 40) và d_max / σₙ · khoá sha `mask_obb.py` / ngưỡng / `stage1_nhap.yaml` / nhãn pilot vào `khoa_b2.json`.
- `loang` ghi thêm `d_max` (không đổi hành vi, 55 test) · `m3.py` `kiem_nhap` + `b2` (chọn g → 12 ô D → khoá → A–E + D-P2 → Q4 một lượt, ghi sổ). Đếm nháp (không mở nhãn Q4): pilot 147 → sau gộp 112–121 · Q4 161 → 133–144. **Chờ Andy duyệt README v0.6** để chạy (~15–20 phút GPU).
- Hình: 76 box pilot — 33 box không gieo nằm dưới đường 3σₙ, phần lớn σₙ ≥ 30 dù d_max 100–180 (vết rõ, nhưng vân sợi làm σₙ lớn).

![σₙ vs d_max](figs/SC-20261105-12_QD145/e_sigma_dmax_76box.png)

<a id="sc-20261105-11"></a>### SC-20261105-11 — QĐ 144: README ALN-EXP-030 v0.5 + FID-008 v0.4 APPROVED (nhánh E loang cục bộ) · `loang` code + b1e (phiên 23)
Hình: [figs/SC-20261105-11_QD144/](figs/SC-20261105-11_QD144/) (script `experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/make_fig_k3.py`)
**Kế hoạch:** ALN-180 · bước 7 · [nguồn QĐ 144](../../source/20261105_andy_aln_qd144_duyet_exp030_v05_fid008_v04.md) · [README EXP-030 v0.5](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) · [FID-008 v0.4](../../../features/ALN-FID-008_20261104_MASK_OBB.md)
**Nội dung:**
- Andy duyệt README v0.5 (§9.6 cả 4 câu: (b) chọn D trên pilot bằng R @ 0,5 · nhánh E + so sánh ghi trước E vs B) + FID-008 v0.4 (§3.6 loang, ngưỡng PROVISIONAL).
- T10 viết trước (đỏ) → `mask_obb.loang` + `xu_ly(che_do="loang")` → **54 test xanh**; phá thử `k_loang` 0,5 → mask 28 px (test bắt được); nền phẳng 30 / 30 seed → fallback. Giới hạn ghi bằng test: vạch tương phản ≥ 25 mức xám → mask 7 px (Gauss σ 1).
- **b1e** (`run-20261105t181312z-82d2b5`, 3,8 s, không GPU): E trên 76 box pilot → generated 41 · uncertain 2 · **fallback 33** (không gieo được) · rộng OBB trung vị 12 px (p25 6,7) — hẹp hơn SAM (17–21) nhưng chưa bằng vết (~2,5).
- **Phát hiện (hình K3):** E bỏ sót cả vết tối rõ (P16:b3 vết 5 vs nền 76) vì σₙ = MAD trong box bị **vân sợi / khe sợi** làm phồng (25–74 mức xám) → 3σₙ không đạt. Không phải lỗi code; là giới hạn luật §3.6 — chờ Andy (giữ nguyên như đã ghi trước hay sửa FID v0.5).

![K3](figs/SC-20261105-11_QD144/k3_20vet_ABCE.jpg)

<a id="sc-20261105-10"></a>### SC-20261105-10 — QĐ 143: README ALN-EXP-030 v0.4 + FID-008 v0.3 APPROVED (tách B crop không phóng / C crop phóng) · thử khô T7 ĐẠT (phiên 23)
Hình: [figs/SC-20261105-10_EXP030_THU/](figs/SC-20261105-10_EXP030_THU/)
**Kế hoạch:** ALN-180 · bước 7 · [nguồn QĐ 143](../../source/20261105_andy_aln_qd143_duyet_exp030_v04_fid008_v03.md) · [README EXP-030 v0.4](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) · [FID-008 v0.3](../../../features/ALN-FID-008_20261104_MASK_OBB.md)
**Nội dung:**
- FID-008 v0.3: `crop` (B) = crop trong khung max(S, 1.008), không phóng · `crop_zoom` (C) = phóng lên 1.008 — test viết trước (đỏ) → code → 44 test xanh.
- `m3.py` v0.4 (`thu` · `b1`). **T7 ĐẠT** (run `run-20261105t134818z-467ae5`): tensor 1.008² · mask thô 288² · B hệ số 1 · ~0,4 s / box · VRAM 1,1 GB. Hình 4 box × A / B / C: mask phủ **dải sợi** trong box (OBB rộng 8–41 px, vết ~2,5 px) — V1, 4 box, chưa kết luận.
- **Phát hiện:** luật chọn crop README §3.2 suy biến (box fallback = prompt = box người vẽ → IoU 1) → README §9.5 đề xuất (b) chọn crop bằng R @ 0,5 nhánh D trên pilot — **chờ Andy**. b1 chạy phần đo mô tả (chưa khoá).
- b1 lượt đầu FAILED (box lố mép ảnh y0 = −2,9) → sửa `xu_ly` kẹp box + test (47 xanh) → **b1 XONG** (`run-20261105t135420z-7daf77`, 76 box × 13 cấu hình, 7 phút): luật README sẽ chọn C S128 k1,2 (IoU 1,000) = cấu hình hỏng nhất (41 / 76 uncertain) — **xác nhận suy biến**; bề rộng OBB trung vị **17–21 px mọi cấu hình** (vết ~2,5 px) → SAM 3 tô dải sợi, không tô vệt xước; phóng mạnh → mask vỡ mảnh. Hình: [b1](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/figs/b1_13_cau_hinh.png).

![thử khô](figs/SC-20261105-10_EXP030_THU/thu_4box_ABC.jpg)

<a id="sc-20261105-09"></a>
### SC-20261105-09 — QĐ 142: số chính so box thẳng (AABB) theo chuẩn Hydro + quy ước chung; OBB chỉ số phụ · README EXP-030 v0.4 DRAFT (phiên 23)
Hình: [figs/SC-20261105-09_QD142/](figs/SC-20261105-09_QD142/) (script `scripts/fig_qd142_xoay.py`)
**Kế hoạch:** bước 7 / 8 · [nguồn QĐ 142](../../source/20261105_andy_aln_qd142_so_chinh_box_thang.md) · [README EXP-030 v0.4](../../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) (ALN-180)
**Nội dung:**
- Andy hỏi box xoay vs box thẳng → số đo (V0): Hydro xoay **4,5 %** box (3.864) · pilot Andy **23 %** (82). **Theo lớp gần nhau hơn:** long scratch Hydro 17,5 % / Andy 20 % · crushed 8 % / 17 % · deposit 1 % / 56 % (5 / 9) — chênh tổng chủ yếu do cơ cấu lớp (Hydro nhiều spaced / broken không xoay) + deposit.
- Box thẳng là chuẩn thông dụng (RF-DETR / COCO / YOLO / DETR ra box thẳng; SAM 3 nhận box thẳng) → **QĐ 142**: R / P @ 0,5 chấm box thẳng ↔ AABB (như `score.py` hiện tại, không đổi số cũ); IoU đa giác chỉ số phụ, tuỳ chọn. Quy ước vẽ giữ FID-014 Q2 (QĐ 133).
- README **EXP-030 v0.4 DRAFT** (Andy "ok v4"): thăm dò pilot OOF 76 vết + Q4 55, không đọc E3 · b1 A / B / C + chọn crop · b2 4 nhánh D vs B · kiểm lỗi 36 mask · câu mở: FID-008 §3.1 gộp B = C (lệch RPT-022) → đề xuất v0.3. **Chờ Andy duyệt.**

![QĐ 142](figs/SC-20261105-09_QD142/ty_le_box_xoay.png)

<a id="sc-20261105-08"></a>
### SC-20261105-08 — QĐ 141: ALN-FID-008 v0.2 APPROVED — box → mask → OBB (crop / phóng SAM 3 · OBB robust 3 trạng thái · gộp + co hình học) (phiên 23)
Hình: [figs/SC-20261105-08_FID008/](figs/SC-20261105-08_FID008/) (script `scripts/fig_fid008_obb.py`)
**Kế hoạch:** backlog ALN-180 · bước 7 (ô James "SAM 3 makes masks: box → mask → OBB") · [FID-008](../../../features/ALN-FID-008_20261104_MASK_OBB.md) · [nguồn QĐ 141](../../source/20261105_andy_aln_qd141_duyet_fid008_v02.md)
**Nội dung:**
- Andy "duyệt FID-008 v0.2" → `tests/test_mask_obb.py` viết trước (đỏ: chưa có module) → `src/autoline/mask_obb.py` → **43 test xanh** (T1–T6 · T9 + 2 ca uncertain + 1 ca giới hạn). Phá thử §5: percentile 2 / 98 → 0 / 100 → T2 chấm xa trục + T3 **đỏ** (đạt).
- **Phát hiện khi test (V0, mask tổng hợp):** (1) luật bỏ mảnh §3.3 bước 2 không bỏ được chấm > 2 % mask (bề rộng robust tính trên mọi pixel phình theo chấm) — ghi thành test giới hạn, không sửa ngưỡng (QĐ 141); (2) percentile 2 / 98 cắt ~4 % chiều dài mọi vết (443 / 461 px); vết rộng không đều mất thêm ở đầu mảnh (437). → kiểm ở EXP-030 (so dài OBB với box người vẽ).
- `Sam3Seg` (SAM 3 thật, box + điểm P2) viết nhưng **chưa chạy** — T7 thử khô thuộc EXP-030 v0.4.
- Ngưỡng §3.3 / §3.4 V3 PROVISIONAL — không chỉnh sau khi xem E3 / Q4. T7 / T8 (SAM 3 thật) thuộc EXP-030 v0.4 — Andy duyệt README riêng.
- Cùng phiên: ALN-184 đề xuất máy điền sẵn mức `light` (91 % box pilot + E2 là light — V0).

![FID-008](figs/SC-20261105-08_FID008/obb_robust_8_ca.png)

<a id="sc-20261105-07"></a>
### SC-20261105-07 — ALN-176 DONE: Andy xem lại 139 box crushed → 119 đổi long scratch · 20 giữ · 5 bộ nhãn bản mới (QĐ 138) (phiên 23)
Hình: [figs/SC-20261105-07_ALN176/](figs/SC-20261105-07_ALN176/)
**Kế hoạch:** backlog ALN-176 (Đ1 EXP-029) · [ALN-RPT-021](../../reports/ALN-RPT-021_20261105_KIEM_DINH_NGHIA_CRUSHED/README.md) v1.1 §5
**Nội dung:**
- `scripts/cvat_crushed.py` + 9 test → CVAT task 55 (53 ảnh, chỉ box crushed) → Andy xem → kéo về khớp 139 / 139, 0 lỗi.
- Đổi / giữ: pilot 21 / 12 · E2 21 / 0 · Q4 26 / 0 · L01 27 / 6 · gold E3 24 / 2 → **119 / 139 (86 %) là vệt xước** — khớp QĐ 138.
- Nhãn bản mới `runs/ALN-176/cvat/*_khoa_20261105_qd138.json` đăng ký `data_sources.yaml`; bản cũ → `nhan_thay_the`. Bảng dữ liệu sinh lại, 0 biến động.
- Gold E3 lên bản mới (đọc để dựng / kéo / khoá, ghi sổ, không chấm) → số theo lớp cũ không so thẳng. Giới hạn: mức của box đổi vẫn `light` (không biết đã chọn lại hay chưa).
- Mở khoá **ALN-182** (chạy lại tầng A trên nhãn mới — cần README mới Andy duyệt, QĐ 109).

![ALN-176](figs/SC-20261105-07_ALN176/aln176_giu_vs_doi.jpg)

<a id="sc-20261105-06"></a>
### SC-20261105-06 — Tổng kết phiên 22: 13 tin · QĐ 140 · EXP-029 DONE (INCONCLUSIVE) · mask / OBB: CONS-048 / 049 → RPT-022 · FID-008 v0.2 (phiên 22)
Hình: [figs/SC-20261105-06_PHIEN22/](figs/SC-20261105-06_PHIEN22/)
**Kế hoạch:** [ALN-SES-20261104-22](../../sessions/2026-11/ALN-SES-20261104-22.md) · backlog ALN-167 Done · ALN-176 / 178–183
**Nội dung:**
- **Gán lớp:** ALN-EXP-029 v1.0 DONE — §2.5 INCONCLUSIVE; lỗi trong cặp crushed ↔ long scratch; báo cáo thử nghiệm + Word; Đ1–Đ8 → ALN-176 / 181 / 182 (chờ Andy). Gold E3 đọc lần 7.
- **Mask:** CONS-048 (18 câu) → Copilot 2 lượt + GPT 2 vòng → CONS-049 v0.3 → **QĐ 140** ALN-RPT-022 APPROVED → FID-008 v0.2 DRAFT (ALN-180). Ý Andy "mask loang" (U3, ALN-178) và "đổ nước" (anomaly localization, ALN-179) → thí nghiệm riêng.
- Ghi nhớ mới: không gọi baseline là "mốc" (Andy đọc thành mold).
- 0 CA mới · 980 test xanh · check_docs 0 · chưa commit (6 commit cũ chưa push).

![EXP-029](figs/SC-20261105-06_PHIEN22/f4_thao_tac_sua_lop.png)

![mask](figs/SC-20261105-06_PHIEN22/f1_be_rong_vet_vs_o_mask.png)

> **Cách đọc:** trên — % box người phải sửa lớp theo từng cách điền (A1 thấp nhất trên cả 2 thước; mô tả sau khi xem thước); dưới — vết long scratch hẹp hơn 1 ô mask SAM 3 khi chạy cả ảnh → lý do FID-008 thử crop / phóng.
<a id="sc-20261105-05"></a>
### SC-20261105-05 — ALN-EXP-029 DONE v1.0: gán lớp tự động — INCONCLUSIVE theo luật ghi trước (A1 thắng cả E3 / Q4 nhưng E3 chỉ +0,03 so đối chứng hình học) (phiên 22)
Hình: [figs/SC-20261105-05_EXP029/](figs/SC-20261105-05_EXP029/)
**Kế hoạch:** [ALN-EXP-029](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) v1.0 DONE · ALN-167 · QĐ 136–139
**Nội dung:**
- Chuỗi 029A → E chạy xong: tầng A khoá trên pilot · 10 model RF-DETR (K3 / R7k × 5 nhóm, ~67 phút GPU) · chấm E3 (**gold lần 7**, một lượt) + Q4.
- macro-F1 E3 / Q4: **A1 DINOv2 kNN 0,31 / 0,51** · R7k 0,31 / 0,54 · A2 0,27 / 0,44 · K5 hình học 0,27 / 0,31 · đường cơ sở luôn đoán lớp đông nhất (baseline) 0,20 / 0,17. Hydro (đối chiếu miền) A2 0,69.
- **§2.5 → INCONCLUSIVE:** trên E3 không engine nào hơn đối chứng ≥ 0,10. Lỗi chính crushed ↔ long scratch (nhãn crushed chưa chỉnh — QĐ 138) · deposit / welded gần như luôn sai. Cờ "kiểm kỹ" tách kém (phần không cờ đúng 0,52 / 0,67 < 0,80).
- Kiểm tự động bắt 2 lỗi trước khi mở thước: class_id RF-DETR 0-based + ô no-object; cách kiểm ánh xạ v1 bị pha loãng → v2 top-1 so lệch ±1 (ánh xạ đúng cả 10 model). K3 học lớp kém ngay trên ô train (23–74 %).
- **Báo cáo thử nghiệm** [BAO_CAO_THU_NGHIEM.md](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/BAO_CAO_THU_NGHIEM.md) + Word v1.0: lỗi nằm **trong** cặp crushed ↔ long scratch (gộp cặp đúng 96–98 %, tách 42–71 %) · ảnh thật Q4 · DINOv2 Hydro 0,65–0,69 · đề xuất Đ1 sửa nhãn crushed (ALN-176) → Đ2 chạy lại tầng A · Đ3 Stage 1 tạm gộp cặp + A1 + cờ (sửa lớp E3 57 → 20 %, Q4 75 → 11 %, mô tả) · Đ4 đo lô kế.
- Chờ Andy: Đ1–Đ3 (cần QĐ).

![cặp crushed ↔ long scratch](figs/SC-20261105-05_EXP029/f3_cap_crushed_long_scratch.png)

![EXP-029](figs/SC-20261105-05_EXP029/f1_macro_engine.png)

> **Cách đọc:** thanh xanh = gold E3, cam = Q4; engine DINOv2 / R7k hơn rõ đối chứng hình học (K5) trên Q4 nhưng không trên E3 → chưa đủ tin để máy tự điền lớp.
<a id="sc-20261104-21"></a>
### SC-20261104-21 — QĐ 140: mask / OBB — ALN-RPT-022 APPROVED (U1 trước, FID-008, EXP-030 v0.4 thăm dò) · tư vấn 3 AI CONS-048 / 049 · EXP-029 029B khoá tầng A (phiên 22)
Hình: [figs/SC-20261104-21_MASK/](figs/SC-20261104-21_MASK/)
**Kế hoạch:** [ALN-RPT-022](../../reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/README.md) v1.0 APPROVED · [ALN-CONS-049](../../consultations/ALN-CONS-049_20261104_CONSULTATION_REPORT_TONG_HOP_EXP030_MASK_SAM3.md) v0.3 · backlog ALN-168 / 178 / 179 / 180 · ALN-167
**Nội dung:**
- **Mask (Andy: "cực kỳ quan trọng"):** phiếu CONS-048 (18 câu, N1–N6 của Andy) → Copilot + GPT 2 vòng → CONS-049 → **RPT-022**. Số đo trong phiên: SAM 3 **ép méo** ảnh về 1.008 × 1.008, mask thô 288 → 1 ô = **6,67 px ngang** (V0); vết long scratch rộng trung vị **2,5 px**, 28 / 32 < 1 ô (V1) · lô L01: sửa hình 16 / 69 vs gán lớp 58 (U1 tiết kiệm ≤ ~18 % giờ) · Q4 trần R @ 0,5 0,17 → ~0,51 · `good` pilot 7 / 10 có vết.
- **QĐ 140** ([nguồn](../../source/20261104_andy_aln_qd140_duyet_rpt022_mask_obb.md)): U1 trước · U2 chờ James (câu A / B — Andy gửi) · U3 → ALN-178 · "đổ nước" (anomaly localization) → ALN-179 · Claude viết **FID-008** + FID-000 N12 · EXP-030 v0.4 thăm dò pilot + Q4 (không đọc E3), 4 nhánh, D vs B.
- **EXP-029:** 029B xong — khoá tầng A `2d49d84d…` (crop s50; ngưỡng cờ chỉ A2 0,424); Hydro A2 macro-F1 0,687 vs GPT M1 0,579; đính chính pilot 76 vết; class_id RF-DETR 0-based (kiểm tự động bắt). 029C đang train (10 model).

![Bề rộng vết vs ô mask SAM 3](figs/SC-20261104-21_MASK/f1_be_rong_vet_vs_o_mask.png)

> **Cách đọc:** cột xanh đậm = bề rộng vết long scratch đo trên pilot (trung vị 2,5 px); xanh nhạt = bề ngang box người vẽ; vạch cam = một ô mask SAM 3 khi chạy cả ảnh (6,67 px) — 28 / 32 vết hẹp hơn một ô; vạch đứt = ô mask nếu crop 256 / 512 px.

<a id="sc-20261104-20"></a>
### SC-20261104-20 — Tổng kết phiên 21: 34 tin · QĐ 129–139 · EXP-033 / 034 / 035 DONE · FID-009 phần A nghiệm thu · tư vấn 3 AI EXP-029 · CA-031 / 032 (phiên 21)
Hình: [figs/SC-20261104-20_PHIEN21/](figs/SC-20261104-20_PHIEN21/)
**Kế hoạch:** [ALN-SES-20261104-21](../../sessions/2026-11/ALN-SES-20261104-21.md) · backlog ALN-167 (In Progress) · ALN-176 / 177 · CONS-047
**Nội dung:**
- **Thước:** FID-000 v0.9 (QĐ 129) · EXP-033 R @ 0,5 khớp số cũ → CA-029 đóng (QĐ 130).
- **Stage 1:** FID-009 v0.2 phần A (QĐ 131) · lô thử L01 CVAT tiếng Anh · ALN-RPT-020 6 / 7 ĐẠT · nhãn L01 vào train (QĐ 132).
- **Nháp:** EXP-034 (vết dài) + EXP-035 (luật gộp) đều KHÔNG ĐẠT → giữ cấu hình khoá QĐ 125; quy ước vẽ Q1–Q5 theo Hydro (QĐ 133 / 138).
- **Gán lớp:** QĐ 135–139 · CONS-046 / 047 (Claude · Copilot · GPT) · RPT-021 crushed · EXP-029 v0.7 APPROVED, 029A xong.
- CA-031 (chi phí GPT báo thấp) · CA-032 (ngày UTC). Commit `505e311`; phần sau chưa commit. Test 962 xanh.

![EXP-035](figs/SC-20261104-20_PHIEN21/exp035.png)

![L01](figs/SC-20261104-20_PHIEN21/l01.png)

> **Cách đọc:** trên — luật gộp mới chỉ giảm 9 % box phải xoá trên Q4 (không đạt 20 %); dưới — lô thử Stage 1: thời gian theo ảnh và thao tác của Andy.

<a id="sc-20261104-19"></a>
### SC-20261104-19 — CA-032: hồ sơ ghi ngày UTC (05/11) thay vì giờ Andy (04/11) · EXP-029 v0.7 sửa 10 điểm GPT (phiên 21)
Hình: [figs/SC-20261104-19_CA032/](figs/SC-20261104-19_CA032/)
**Kế hoạch:** CA-032 (PROJECT_STATUS) · [ALN-EXP-029](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) v0.7 DRAFT · ALN-167
**Nội dung:** GPT kiểm README EXP-029 v0.6 → "REVISE — APPROVE AFTER FIXES" (10 điểm) và chỉ ra ngày ghi 05/11 khi hiện tại là 04/11.
- `Get-Date` máy: 2026-11-04 22:24 −05:00 = 2026-11-05 03:24 UTC → Claude đã lấy ngày từ dấu UTC của `run_exp`. Ảnh hưởng: nguồn QĐ 134–138 · CONS-046 / 047 · RPT-021 · EXP-035 · các mục SC-20261105-01…04 bên dưới (mã sai ngày — giữ tới khi Andy cho đổi tên).
- EXP-029 **v0.7**: sửa đủ 10 điểm (grouped CV nội bộ + lineage · K5 không thứ nguyên · INCONCLUSIVE khi E3 / Q4 chọn khác nhau · ngưỡng cờ ngoài fold lồng · tầng B 3 tầng, không xếp ngang · mốc theo fold · mẫu số theo lớp · cấu hình chọn trong fold · kiểm tự động · ngày 04/11).
- **QĐ 139** (Andy "duyệt"): README EXP-029 **v0.7 APPROVED** ([nguồn](../../source/20261104_andy_aln_qd139_duyet_exp029_v07.md)) → **029A chạy xong**: lineage ĐẠT, 5 nhóm lượt quay 22–25 vết thước, `fold.json` sha `6af22798…`. Bước b–e chưa chạy.
- Chờ Andy: cho phép đổi tên tệp `20261105` → `20261104` (CA-032).

![CA-032](figs/SC-20261104-19_CA032/ngay_utc.png)

> **Cách đọc:** hàng trên giờ Andy (UTC−5), hàng dưới UTC; lượt chạy 00:50Z vẫn là tối 04/11 theo giờ Andy.

<a id="sc-20261105-04"></a>
### SC-20261105-04 — ALN-RPT-021: kiểm định nghĩa crushed — Hydro chỉ chia mức theo kích thước; nhãn crushed LineVue phần lớn là vệt xước dọc sợi → chỉnh sau (ALN-176), dự án tiếp tục (phiên 21)
Hình: [figs/SC-20261105-04_RPT021/](figs/SC-20261105-04_RPT021/)
**Kế hoạch:** [ALN-RPT-021](../../reports/ALN-RPT-021_20261105_KIEM_DINH_NGHIA_CRUSHED/README.md) v1.0 · [QĐ 138](../../source/20261105_andy_aln_qd138_crushed_linevue_thanh_long_scratch.md) · FID-014 §3.14 Q5 · ALN-176 (To Do)
**Nội dung:** Andy "kiểm tra ngay định nghĩa của hydro và nếu đúng thì ghi báo cáo và cải tiến sau. andy muốn dự án tiếp tục".
- Nguồn chữ Hydro (bài báo S1 + trang dữ liệu mở): crushed **không có câu định nghĩa** — chỉ mức theo kích thước so bề rộng sợi; long scratch = "scratches along the electrical conductor".
- Ảnh mẫu Hydro: crushed = vết lõm / dập cục bộ; long scratch = xước mảnh dài dọc dây — khớp nhận định Andy.
- 8 mẫu crushed pilot LineVue của Andy: phần lớn là vệt sáng dài dọc sợi, gần như không khác long scratch; vài mẫu khía ngắn có thể là crushed thật → **không đổi hàng loạt**; ALN-176 xem từng box (139 box) sau.

![LineVue](figs/SC-20261105-04_RPT021/linevue_crushed_vs_long_scratch.jpg)

![Hydro crushed](figs/SC-20261105-04_RPT021/hydro_crushed.png)

> **Cách đọc:** trên — hàng 1 nhãn "crushed", hàng 2 "long scratch" của Andy trên pilot LineVue; dưới — crushed của chuyên gia Hydro (vết lõm cục bộ).

<a id="sc-20261105-03"></a>
### SC-20261105-03 — Tư vấn 3 AI cho EXP-029 (CONS-046 / 047) · QĐ 136: Stage 1 luôn điền sẵn lớp top-1, sai thì người sửa (phiên 21)
Hình: [figs/SC-20261105-03_QD136/](figs/SC-20261105-03_QD136/)
**Kế hoạch:** [ALN-CONS-046](../../consultations/ALN-CONS-046_20261105_CONSULTATION_REQUEST_EXP029_GAN_LOP.md) (phiếu) · [ALN-CONS-047](../../consultations/ALN-CONS-047_20261105_CONSULTATION_REPORT_TONG_HOP_EXP029_GAN_LOP.md) v0.2 (tổng hợp Claude · Copilot · GPT) · [QĐ 136](../../source/20261105_andy_aln_qd136_luon_dien_san_lop.md) · FID-009 phần B · ALN-167
**Nội dung:**
- 3 AI: chưa chạy EXP-029 v0.5 nguyên trạng → tách 2 tầng (phân loại crop / detector) · L01 chỉ ablation · chia theo lượt quay (GPT: train lại theo fold nếu báo "theo video") · E3 / Q4 báo riêng · linear probe · không stacking · nghi định nghĩa crushed. Copilot đọc nhầm ngưỡng L2 (cận dưới 0,60 ⇔ precision ~81 % với n = 26).
- **QĐ 136** (Andy "điền tự động, nếu sai thì sửa sẽ nhanh hơn là defect nào cũng click chọn"): Stage 1 **luôn điền sẵn lớp top-1** + cờ "kiểm kỹ" khi tin cậy thấp; EXP-029 chọn engine điền lớp theo lớp. Rủi ro tin máy (automation bias) đo bằng gold ẩn + tỉ lệ đổi lớp.
- **QĐ 137** (Andy "đ2 ok"): train lại K3 / R7k theo **5 nhóm lượt quay** ([nguồn](../../source/20261105_andy_aln_qd137_exp029_train_lai_5_nhom.md)) — 10 model ~55 phút (1 seed) hoặc 20 model ~1,8 h (R7k 3 seed); ổ D trống 57 GB.
- **QĐ 138** (Andy): crushed Hydro = sợi bị dập dẹp; cáp LineVue sợi bản rộng gần như không có crushed thật — vết Andy gán crushed chủ yếu là lỗ nhỏ → **chỉnh thành long scratch** (139 box: pilot 33 · E2 21 · Q4 26 · L01 33 · E3 26) ([nguồn](../../source/20261105_andy_aln_qd138_crushed_linevue_thanh_long_scratch.md)); luật vào FID-014 §3.14 Q5.
- Chờ Andy: cách chỉnh 139 box (CVAT xem từng box / đổi hàng loạt) · Đ4 (README v0.6).

![L01](figs/SC-20261105-03_QD136/l01_ket_qua.png)

> **Cách đọc:** (b) lô L01 lớp để trống → Andy phải gán lớp tay 58 / 69 box — mỗi lớp máy điền đúng bớt một thao tác.

<a id="sc-20261105-02"></a>
### SC-20261105-02 — QĐ 135: EXP-029 không gọi lại GPT M1 (dùng T11 pilot + EXP-017) → 0 USD · README v0.5 chờ duyệt (phiên 21)
Hình: [figs/SC-20261105-02_QD135/](figs/SC-20261105-02_QD135/)
**Kế hoạch:** [QĐ 135](../../source/20261105_andy_aln_qd135_exp029_bo_goi_lai_gpt.md) · [ALN-EXP-029](../../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) v0.5 DRAFT · ALN-167
**Nội dung:** Andy "tại sao không dùng dataset trước mà cứ chạy lại gpt?" → "ok".
- GPT M1 đã chạy trên pilot LineVue (T11, 82 box × 3 lượt, 1,07 USD): đúng 44 / 82 · **crushed 0 / 33** (25 → long scratch) · long scratch 38 / 39 nhưng GPT nói "long scratch" 65 lần (precision ~0,58) → không lớp nào đạt L2.
- → EXP-029 bỏ K1 trên E3 + Q4 (tiết kiệm ~1,45 USD); chỉ chạy K2 DINOv2-kNN · K3 RF-DETR 4 lớp · R7k (0 USD). GPT gọi tên chỉ thử lại nếu là kỹ thuật khác (few-shot).
- README v0.4 đặt K1 chạy lại = Claude soạn chưa tận dụng số đã có (T11).

![M1 T11](figs/SC-20261105-02_QD135/m1_t11_pilot.png)

> **Cách đọc:** (a) xám = số box Andy vẽ mỗi lớp, xanh = GPT M1 gọi đúng; (b) các lỗi nhầm hay gặp nhất.

<a id="sc-20261105-01"></a>
### SC-20261105-01 — QĐ 134 · ALN-EXP-035 DONE: luật gộp theo kiểu lỗi KHÔNG ĐẠT (Q4 −9 % box cần xoá, cần ≥ 20 %) → giữ cấu hình khoá QĐ 125 · Q4 thành thước (phiên 21)
Hình: [figs/SC-20261105-01_EXP035/](figs/SC-20261105-01_EXP035/)
**Kế hoạch:** [QĐ 134](../../source/20261105_andy_aln_qd134_exp035_q4_thuoc_exp029_030.md) · [ALN-EXP-035](../../../../experiments/ALN-EXP-035_20261105_LUAT_GOP_THEO_KIEU_LOI/README.md) v1.0 · ALN-174 (Done) · EXP-029 / 030 (sửa README theo QĐ 134)
**Nội dung:** Andy "kế hoạch phát sinh để sau. tiếp tục theo plan" → duyệt 4 câu (QĐ 134).
- **EXP-035** (0 USD, không đọc gold E3): 7 cấu hình chọn trên pilot (kiểm chéo 2 seed) → **Khoá + (d) nối box dọc vết** cần xoá 2,70 → 2,30 / ảnh (−15 %), P @ 0,5 0,22 → 0,25. Xác nhận một lượt Q4 (3 seed): chỉ **−9 %**, R @ 0,5 −0,024, R tâm −0,055 → **KHÔNG ĐẠT** → `configs/stage1_nhap.yaml` giữ nguyên.
  - (a) GPT lặp chỉ khi Hydro không thấy · (b) gom box vụn Hydro: không giúp. Giới hạn nằm ở nguồn box (~2 box cần xoá / ảnh với mọi luật gộp), không ở cách gộp.
- **Q4 = thước** (không train) cho gán lớp / mask / luật gộp. EXP-029 / 030: Andy đồng ý nội dung (ngưỡng L2 PROVISIONAL · GPT ≤ 1,6 USD — căn cứ đo EXP-017 ≈ 0,0042 USD / lượt M1 · P1 + P2 trên E3 + Q4) → Claude sửa README v0.4 / v0.3 rồi trình duyệt.

![EXP-035](figs/SC-20261105-01_EXP035/f1_ket_qua.png)

> **Cách đọc:** cột = box máy mỗi ảnh (đỏ = phải xoá, tím = kéo sửa); đường xanh = R @ 0,5, xám = R ghép tâm. ★ = cấu hình chọn trên pilot.

<a id="sc-20261104-18"></a>
### SC-20261104-18 — QĐ 133: quy ước vẽ box LineVue Q1–Q4 theo cách chuyên gia Hydro → FID-014 v1.6 §3.14 · ALN-173 Done · ALN-175 kế hoạch đo tác động lên precision (phiên 21)
Hình: [figs/SC-20261104-18_QD133/](figs/SC-20261104-18_QD133/)
**Kế hoạch:** [QĐ 133](../../source/20261104_andy_aln_qd133_quy_uoc_ve_box.md) · [ALN-FID-014](../../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) v1.6 §3.14 · [ALN-EXP-034](../../../../experiments/ALN-EXP-034_20261104_VET_DAI_Q4/README.md) v1.1 §4.4 · ALN-173 (Done) · ALN-175 (To Do)
**Nội dung:** Andy "đồng ý đây sẽ ảnh hưởng nhiều lên precision".
- Q1: 1 box / vùng vết liền mạch (đoạn cách ≤ 1 bề rộng sợi gộp) · Q2: chỉ xoay khi vết xiên rõ · Q3: không 2 box cho 1 vết cùng lớp · Q4: broken / welded nhiều phần → mỗi phần 1 box.
- Căn cứ: nhãn Hydro 3.864 box — long scratch 1 box / vùng (2 % tách), 94 % không xoay; Andy cũ xoay 22–48 %, tách theo đoạn.
- Áp từ lô nhãn mới; không vẽ lại gold / thước cũ. "Ảnh hưởng nhiều lên precision" là giả thuyết → ALN-175: Andy vẽ lại ~10 ảnh Q4 theo QĐ 133, chấm cùng dự đoán đã lưu, so P / R cũ – mới (cần README + duyệt).

![Hydro](figs/SC-20261104-18_QD133/f3_hydro_quy_uoc.jpg)

> **Cách đọc:** ảnh Hydro thật — A: 1 box trùm vùng xước (kể cả đoạn rời); B: broken strand nhiều box theo phần; C: box lồng box = 2 lớp trên cùng vết.

<a id="sc-20261104-17"></a>
### SC-20261104-17 — QĐ 132 · ALN-EXP-034 DONE: vết dài không phải nguyên nhân duy nhất của R @ 0,5 thấp · `duplicate` · nhãn L01 vào train · xoá project 14 (phiên 21)
Hình: [figs/SC-20261104-17_EXP034/](figs/SC-20261104-17_EXP034/)
**Kế hoạch:** [QĐ 132](../../source/20261104_andy_aln_qd132_exp034_duplicate_l01_train.md) · [ALN-EXP-034](../../../../experiments/ALN-EXP-034_20261104_VET_DAI_Q4/README.md) v1.0 · ALN-173 (Waiting Andy) · ALN-133 · [ALN-FID-009](../../../features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md)
**Nội dung:** Andy "đạt đi tiếp" + duyệt 4 câu (QĐ 132).
- **EXP-034** (Q4, dự đoán đã lưu, 0 USD): tính trên OBB Q4 có **40 / 55 vết dài** (README §1 ghi 30 — tính sai trên AABB, đã đính chính).
  - 78–83 % box "kéo sửa" nằm trên vết dài (điều kiện 1 ĐẠT); nhưng R @ 0,5 vết ngắn cũng thấp — U2 0,27 vs dài 0,13 (chênh < 0,2, điều kiện 2 KHÔNG) → **không phải nguyên nhân duy nhất**; box máy lệch hình cả trên vết ngắn.
  - C2 (chấm vết dài theo độ phủ): U2 R 0,17 → 0,50, P 0,05 → 0,37 — đổi thước, không phải máy tốt hơn. C3 (vẽ cắt đoạn): R 0,05 và +133 box người vẽ → **loại**.
  - Đề xuất chờ Andy: giữ quy ước vẽ · C2 làm số chẩn đoán · ALN-174 thêm "nối box vụn dọc vết" · lệch hình xem ở EXP-030.
- `duplicate` thêm vào lý do loại bỏ (7 lý do, từ lô sau).
- Nhãn L01 (60 box) → bộ `stage1_L01` vai trò **train** (`nhan_khoa_L01.json` sha `d989c136…`); bảng dữ liệu sinh lại, 0 rò.
- CVAT project 14 / task 53 (nhãn tiếng Việt, 69 box máy, không sửa) **đã xoá**.

![EXP-034](figs/SC-20261104-17_EXP034/f1_ket_qua.png)

> **Cách đọc:** (a) xanh đậm / nhạt = R @ 0,5 vết dài / ngắn; xám = ghép tâm vết dài; xanh lá = C2; cam = C3. (b) P theo 3 cách chấm; đường tím = phần box "kéo sửa" nằm trên vết dài.

![ảnh thật](figs/SC-20261104-17_EXP034/f2_anh_that.jpg)

**Bổ sung (EXP-034 v1.1 §4.4, Andy hỏi quy ước Hydro):** bài báo Hydro không có luật chữ; đo nhãn thật — long scratch Hydro **1 box / vùng vết** (gộp đoạn rời, chỉ 2 % tách), **gần như không xoay** (94 % lệch ≤ 5°); Andy xoay 22–48 % box và tách box theo đoạn. Box lồng box ở Hydro = 2 lớp trên 1 vết, không phải trùng. Đề xuất quy ước Q1–Q4 cho FID-014 (chờ Andy).

![Hydro](figs/SC-20261104-17_EXP034/f3_hydro_quy_uoc.jpg)

<a id="sc-20261104-16"></a>
### SC-20261104-16 — ALN-RPT-020: nghiệm thu FID-009 phần A trên lô thử L01 — 6 / 7 tiêu chí ĐẠT, T1 một phần · đo giờ khớp CVAT −5,7 % (phiên 21)
Hình: [figs/SC-20261104-16_RPT020/](figs/SC-20261104-16_RPT020/)
**Kế hoạch:** [ALN-RPT-020](../../reports/ALN-RPT-020_20261104_NGHIEM_THU_FID009_PHAN_A/README.md) v1.0 · [ALN-FID-009](../../../features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md) v0.2 phần A · ALN-133
**Nội dung:** Andy sửa task 54 (CVAT tiếng Anh) → `stage1_lo.py keo`.
- Andy: gán lớp 58 · kéo sửa 16 · loại bỏ 10 (dirt 8 · background 1 · texture 1; 0 xoá thẳng) · vẽ thêm 3.
- Thời gian: active 19,7 phút (1,97 phút / ảnh; ảnh đầu 6,1 phút gồm làm quen) vs CVAT `working_time` 20,9 phút → −5,7 % (T5 ĐẠT).
- Lỗi bắt được khi chạy thật: sự kiện CVAT phần lớn không mang số ảnh → lần đầu ra 0 phút; sửa bằng theo dõi ảnh đang mở.
- Chờ Andy: thêm lý do `duplicate`? · nhãn L01 làm thước hay train? · xoá project 14 / task 53 cũ.
- Giới hạn: 10 ảnh, 1 người, không gold ẩn → không phải số năng suất, không phải precision.

![L01](figs/SC-20261104-16_RPT020/l01_ket_qua.png)

> **Cách đọc:** (a) phút theo ảnh (xanh = làm, xám = nghỉ > 2 phút); (b) số thao tác Andy làm trên 69 box máy; (c) lý do loại bỏ.

<a id="sc-20261104-15"></a>
### SC-20261104-15 — Stage 1 lô thử L01: 10 ảnh mới · 69 box nháp · CVAT task 53 · khứ hồi T1 ĐẠT · CA-031 (chi phí GPT báo thấp) · README ALN-EXP-034 DRAFT (phiên 21)
Hình: [figs/SC-20261104-15_STAGE1_L01/](figs/SC-20261104-15_STAGE1_L01/)
**Kế hoạch:** [ALN-FID-009](../../../features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md) v0.2 phần A (QĐ 131) · ALN-133 · CA-031 · [ALN-EXP-034](../../../../experiments/ALN-EXP-034_20261104_VET_DAI_Q4/README.md) v0.1 DRAFT (ALN-173)
**Nội dung:** Andy chọn (a): lô thử 10 ảnh mới, nháp U2 có GPT.
- `scripts/stage1_lo.py chon`: 10 ảnh · 10 lượt quay · 3 anomaly / 7 good; loại 962 / 2.202 ảnh (gold · cách ly · pilot / E2 / E3 / Q4 + cụm khung) · khoá `89222bc9…`.
- `nhap` theo `configs/stage1_nhap.yaml` (khoá tạm): dải cáp 10 / 10 không cờ · **69 box** (GPT 47 · Hydro 1 22) · RF-DETR GPU.
- **CA-031:** GPT tốn **0,0854 USD**, Claude đã báo trước "~0,03" (ước từ trí nhớ; số đo QĐ 127 ≈ 0,0087 USD / lượt). Dưới trần 0,10 USD / lô.
- `tao`: CVAT project 14 · task 53 (nhãn tiếng Việt) → Andy "cvat tiếng anh" → tạo lại **project 15 · task 54 · job 54** với nhãn / thuộc tính tiếng Anh (`draft` · `uncertain` · `source` · `tier` · `reject_reason`), cùng 69 box (nháp từ bộ đệm, 0 USD thêm). `khu_hoi`: **T1 ĐẠT** 69 → 69 cả hai lần (chỉ box thẳng; góc xoay kiểm bằng test đơn vị). Project 14 chờ Andy cho xoá.
- Sự kiện CVAT (`/api/events`) lấy được (202 → 201 → tải CSV); sự kiện mang số khung chỉ có khi người làm trên giao diện → T5 kiểm sau lô thử.
- README **ALN-EXP-034 v0.1 DRAFT**: Q4 có 30 / 55 vết dài (tỉ lệ cạnh > 4) — đo bao nhiêu "kéo sửa" / "sót" do quy ước vẽ vết dài; chờ Andy duyệt.

![nháp L01](figs/SC-20261104-15_STAGE1_L01/nhap_L01.jpg)

> **Cách đọc:** mỗi cột một ảnh (cắt theo dải cáp); xanh dương = box GPT, cam = box Hydro 1; dưới ảnh là số box mỗi nguồn. Chưa có nhãn — chưa biết box nào đúng.

<a id="sc-20261104-14"></a>
### SC-20261104-14 — QĐ 131: FID-009 v0.2 APPROVED phần A (Stage 1 CVAT) · bắt chọn lý do xoá · code `stage1.py` + 20 test (phiên 21)
Hình: [figs/SC-20261104-14_FID009/](figs/SC-20261104-14_FID009/)
**Kế hoạch:** [QĐ 131](../../source/20261104_andy_aln_qd131_duyet_fid009_phan_a.md) · [ALN-FID-009](../../../features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md) v0.2 · ALN-133 (In Progress)
**Nội dung:** Andy duyệt câu 1 (chia phần A làm ngay / phần B sau EXP-029 / 030) và câu 5 (bắt chọn 1 / 6 lý do khi xoá box).
- **Phần A:** chọn lô ngẫu nhiên phân tầng (loại gold / cụm gold / niêm phong) · cấu hình nháp khoá tạm (U2 + top 7 + lọc dải cáp, lớp để trống) · đẩy / kéo CVAT · khứ hồi · đếm thao tác · nhật ký thời gian · báo cáo lô N7. Lô đầu không có gold ẩn → N8 INCONCLUSIVE.
- **Cách bắt lý do xoá:** CVAT không giữ thuộc tính của box đã xoá → người chọn `loai_bo` trên box thay vì xoá; box xoá thẳng vẫn tính xoá nhưng ghi vi phạm.
- **Đã làm:** test viết trước `tests/test_stage1.py` (20 test, gồm phá thử bỏ góc xoay CA-024) → `src/autoline/stage1.py` (hàm thuần). Còn: script CVAT `stage1_lo.py` → lô thử ~10 ảnh (Andy ~10 phút) → báo cáo nghiệm thu.

![phần A](figs/SC-20261104-14_FID009/phan_a_luong.png)

> **Cách đọc:** mỗi ô là một bước của một lô Stage 1; chữ tím = test / QĐ kiểm bước đó.

<a id="sc-20261104-13"></a>
### SC-20261104-13 — QĐ 130: đóng CA-029 · kế hoạch ALN-173 (quy ước vết dài, P0) + ALN-174 (luật gộp theo kiểu lỗi) (phiên 21)
Hình: [figs/SC-20261104-13_QD130/](figs/SC-20261104-13_QD130/)
**Kế hoạch:** [QĐ 130](../../source/20261104_andy_aln_qd130_dong_ca029_ke_hoach_d2_d3.md) · [ALN-EXP-033](../../../../experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/README.md) v1.1 §5.5 / §5.8 · ALN-172 Done · ALN-173 · ALN-174 · CA-029
**Nội dung:** Andy "ok" cho 2 câu hỏi sau EXP-033 v1.1.
- **CA-029 ĐÓNG.** Đủ 5 điều kiện §5.5. Số chính cổng ô 5 = R box @ 0,5, U2 0,378; QĐ 119 giữ nguyên.
- Thêm 2 việc vào backlog, **chỉ là kế hoạch, chưa chạy** (cần README + Andy APPROVE, QĐ 109), cả hai đo trên Q4 để không đọc thêm gold E3 (đã đọc 6 lần):
  - **ALN-173 (P0):** chốt quy ước vẽ vết dài (FID-014) + đo bao nhiêu % box "kéo sửa" rơi vào vết dài.
  - **ALN-174:** thử luật gộp theo kiểu lỗi (GPT lặp cho box GPT mà Hydro 1 không thấy · gộp box vụn Hydro 1 · lọc ngoài dải cáp).

![ví dụ](figs/SC-20261104-13_QD130/f4_vi_du.jpg)

> **Cách đọc:** tím = box máy có tâm trong vết nhưng IoU < 0,5 (kéo sửa). Ví dụ E3-01: vết gold là một box dài, máy chia thành nhiều box → lý do của ALN-173.

<a id="sc-20261104-12"></a>
### SC-20261104-12 — QĐ 129 · FID-000 v0.9 · ALN-EXP-033 DONE: chấm lại EXP-027 đúng thước — U2 R box @ 0,5 = 0,378 (bỏ 1 lượt quay: 0,33–0,41), khớp số cũ; đủ điều kiện đóng CA-029 (phiên 21)
Hình: [figs/SC-20261104-12_EXP033/](figs/SC-20261104-12_EXP033/)
**Kế hoạch:** [ALN-EXP-033](../../../../experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/README.md) **v1.0 DONE** §5 · [QĐ 129](../../source/20261104_andy_aln_qd129_duyet_exp033_v03.md) · [ALN-FID-000](../../../features/ALN-FID-000_20261029_THUOC_DO.md) v0.9 · ALN-172 · CA-029
**Nội dung:** Copilot + GPT nhận xét README v0.1 → v0.2 / v0.3 (tờ trình §9): EXP-033 là **chấm lại dự đoán cố định**, không phải kiểm định độc lập; "bỏ 1 lượt quay" = độ nhạy, không đo video mới (gold E3 cùng 14 lượt với pilot). Andy "aprrove." → **QĐ 129**: README v0.3 APPROVED + box loại `bat_dinh` ra khỏi mẫu số P @ 0,5 (**FID-000 v0.9**, canary C40). Chạy 0 USD, CPU. **R box @ 0,5 khớp tuyệt đối số cũ** ở 5 nguồn × mọi seed: U2 **0,378** (0,327–0,411) · Hydro 1 0,283 · GPT 0,283; P @ 0,5 (số mới) U2 0,174 · Hydro 1 0,153 · GPT 0,254. Không nguồn cổng nào lệch > 0,10 khi bỏ 1 lượt; `inspection_04` (18 / 60 box gold) kéo xuống mạnh nhất. 40–49 % box không khớp chỉ cần kéo sửa. QĐ 119 giữ nguyên. Đủ 5 điều kiện §6 → chờ Andy xác nhận đóng CA-029.

![EXP-033](figs/SC-20261104-12_EXP033/f1_ket_qua.png)

> **Cách đọc:** chấm = số trên đủ 14 lượt quay; thanh = dải khi bỏ 1 lượt (không phải KTC); dấu × = số cổng cũ (R ghép tâm 0,72) chỉ còn là chẩn đoán.

**Bổ sung v1.1 (cùng ngày):** Andy "bổ sung hình ảnh minh hoạ và phân tích đề xuất" → README §5.6–5.8.
- **U2 so với GPT một mình:** thêm khoảng 12 box cho mỗi vết khớp mới, trong đó ~7 box phải xoá.
- **Hai nguồn sai theo hai kiểu:** GPT vẽ box trên ảnh không có vết; Hydro 1 vẽ nhiều box vụn quanh vết to.
- **Vết dài:** gold vẽ một box dài, máy chia thành nhiều box → bị tính "kéo sửa" và vết bị tính sót.
- **Đề xuất P0:** chốt quy ước vẽ vết dài (FID-014); thử luật gộp theo kiểu lỗi trên Q4. Gold E3 đã đọc 6 lần.

![loại box](figs/SC-20261104-12_EXP033/f2_loai_box.png)

<a id="sc-20261104-11"></a>
### SC-20261104-11 — Tổng kết phiên 20: QĐ 120–128 · FID-000 v0.7 / v0.8 · EXP-032 DONE · CA-030 · báo cáo họp James ALN-RPT-019 v0.15 (phiên 20)
Hình: [figs/SC-20261104-11_PHIEN20/](figs/SC-20261104-11_PHIEN20/)
**Kế hoạch:** [ALN-SES-20261104-20](../../sessions/2026-11/ALN-SES-20261104-20.md) · [ALN-RPT-019](../../reports/ALN-RPT-019_20261104_MEETING_JAMES/README.md) · ALN-169 Done · ALN-171 mới
**Nội dung:** ~45 tin Andy · 9 QĐ (120–128) · FID-000 v0.7 → v0.8 APPROVED · EXP-032 v1.0 DONE (GPT 1,128 USD) · tư vấn GPT + Copilot trên README EXP-032 · CA-030 mở → đóng · ALN-RPT-019 v0.15 DRAFT (EN, 15 vòng sửa, số LVL theo QĐ 128) · commit `40941d6` · 924 test xanh.

![Before vs today](figs/SC-20261104-11_PHIEN20/f00_before_today.png)

> **Cách đọc:** recall GPT / RF-DETR trước (28/10, nhãn có mold) và hôm nay (chuẩn Hydro) theo 3 luật chấm; khác bộ đáp án → xu hướng.

<a id="sc-20261104-10"></a>
### SC-20261104-10 — ALN-EXP-032 DONE (QĐ 127): trên lô mới Q4 cấu hình khoá bớt 29 % box phải xoá, P gần như không đổi; "GPT 3 lượt" không lặp lại; thước IoU 0,5 lệch theo cách vẽ box vết dài (phiên 20)
Hình: [figs/SC-20261104-10_EXP032_DONE/](figs/SC-20261104-10_EXP032_DONE/)
**Kế hoạch:** [ALN-EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) **v1.0 DONE** §4.5 / §5 · [QĐ 127](../../source/20261104_andy_aln_qd127_tien_gpt_lo_q4.md) · báo cáo Word `ALN-EXP-032_BAO_CAO_THU_NGHIEM_v1.0.docx` · ALN-169
**Nội dung:** Andy vẽ mù 30 ảnh Q4 (CVAT task 52, 55 vết, khoá `a5a13fa8…`). Một lượt chấm, 3 seed RF-DETR p23_hydro1 (EXP-027), GPT 90 lượt **0,732 USD**. U2 gốc: P @ 0,5 0,049 · R 0,170 · R tâm 0,818 · 81 box phải xoá. **Cấu hình khoá:** P 0,060 · R 0,164 · 57,7 box xoá (**−29 %**) · box / ảnh 6,4 → 5,0 · KTC chồng. Lợi đến từ **top 7**; "GPT lặp ≥ 2 / 3" không lặp lại (81 → 79). **R @ 0,5 thấp do quy ước vẽ:** cạnh dài box Andy Q4 trung vị 292 px (pilot 180 · E3 145), 40 % > 400 px — nháp trúng tâm nhưng chia đoạn. Đề xuất: chốt quy ước vẽ vết dài (FID-014, P0) · nháp Stage 1 = U2 + top 7 + mask k = 8, GPT 1 lượt. Tổng GPT EXP-032 1,128 USD.

![Q4: box Andy vs nháp](figs/SC-20261104-10_EXP032_DONE/q4_vi_du.png)

<a id="sc-20261104-09"></a>
### SC-20261104-09 — QĐ 126: lô quyết định EXP-032 = 30 ảnh kho chưa xem (13 lượt quay, khác cụm khung pilot / E3) · CVAT task 52 chờ Andy vẽ mù · đóng CA-030 (phiên 20)
Hình: [figs/SC-20261104-04_EXP032_V03/](figs/SC-20261104-04_EXP032_V03/) (kho theo nguồn — chỗ lấy lô)
**Kế hoạch:** [QĐ 126](../../source/20261104_andy_aln_qd126_lo_quyet_dinh_kho_chua_xem.md) · [ALN-EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) §4.4 · ALN-169
**Nội dung:** Andy chọn phương án C. `chon_lo_moi.py` (đọc `gold_registry.yaml` bằng code): loại `_09` / `_14` / `old_old_defect_folder` + 50 cụm khung có ảnh pilot / E2 / E3 + ảnh gần trùng → 1.415 ứng viên → 30 ảnh, 13 lượt quay, 12 anomaly / 18 good, khoá sha `6c8739bc…`. CVAT local project 13 · task 52 (vẽ mù, không đề xuất máy). Cấu hình chấm khoá ở QĐ 125. Giới hạn: không độc lập theo video. CA-030 đóng.

![Kho theo nguồn](figs/SC-20261104-04_EXP032_V03/kho_theo_nguon.png)

<a id="sc-20261104-08"></a>
### SC-20261104-08 — QĐ 125 khoá cấu hình bước 4 EXP-032 · CA-030: lô quyết định đề xuất (`old_old_defect_folder`) đang cách ly (phiên 20)
Hình: [figs/SC-20261104-08_CA030/](figs/SC-20261104-08_CA030/)
**Kế hoạch:** [QĐ 125](../../source/20261104_andy_aln_qd125_khoa_cau_hinh_exp032.md) · [ALN-EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) §4.4 · `configs/gold_registry.yaml` `quarantined_videos` · ALN-169
**Nội dung:** Andy "ok" → khoá cấu hình nháp bước 4: RF-DETR Hydro 1 top 7 ∪ GPT 3 lượt chỉ giữ box lặp ≥ 2 / 3 → U2 → lọc mask sợi k = 8; ~0,35 USD đồng ý. Trước khi tạo task CVAT, Claude đọc `gold_registry.yaml`: `old_old_defect_folder` **đang cách ly** (R18) — 39 / 39 ảnh PNG đuôi .jpg, cỡ ~1.670 × 935 (camera: JPEG 1.920 × 1.080), toàn ảnh lỗi, nguồn chưa rõ. **CA-030** (Claude đề xuất lô mà không đọc sổ cách ly) — dừng trước khi dùng dữ liệu; chờ Andy chọn lại lô.

![Ảnh lô cách ly vs ảnh camera](figs/SC-20261104-08_CA030/ca030_khac_co.png)

<a id="sc-20261104-07"></a>
### SC-20261104-07 — QĐ 124 + ALN-EXP-032 bước 2 bổ sung / bước 3: "GPT lặp ≥ 2/3 lượt" + top 7 bớt 45 % box phải xoá; bộ xác minh DINOv2 / Qwen chưa dùng được; lô quyết định 39 ảnh sạch trùng (phiên 20)
Hình: [figs/SC-20261104-07_EXP032_B3/](figs/SC-20261104-07_EXP032_B3/)
**Kế hoạch:** [ALN-EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) §4.2–4.4 · [QĐ 124](../../source/20261104_andy_aln_qd124_dong_y_gpt_dinov2_lo_quyet_dinh.md) (Andy "đồng ý") · báo cáo giữa kỳ **v0.2** (md + Word) · ALN-169
**Nội dung:** 2 lượt GPT v2.3 thêm trên 23 ảnh pilot — 46 lượt, **0,396 USD** (giá V2). **Top 7 + chỉ giữ box GPT lặp ≥ 2 / 3:** box phải xoá 88 → **48**, P 0,184 → **0,250**, R 0,421 giữ (seed 1: 105 → 67, mất 1 vết) — chọn sau khi xem, cần xác nhận. Cổng mềm / đồng ý cục bộ (luật khoá trước): gần như không tác dụng. **Bộ xác minh** (GPU < 1 phút, VRAM 4,4 GB; nhãn âm chưa Andy kiểm): DINOv2 + logistic AUROC 0,66 / **0,71** · Qwen3-VL 2B **0,59** → chưa dùng được (bỏ không mất vết chỉ 11 / 70 box sai). DINOv2-small chép vào `models/dinov2_small` (sha khớp). Lô quyết định `old_old_defect_folder`: **0 / 39 gần trùng** kho (dHash Hamming nhỏ nhất 62 / 256). Chờ Andy: khoá cấu hình · vẽ mù 39 ảnh · ~0,35 USD chạy lô.

![Bộ xác minh](figs/SC-20261104-07_EXP032_B3/xacminh_duong.png)

<a id="sc-20261104-06"></a>
### SC-20261104-06 — QĐ 123 + ALN-EXP-032 bước 2 lọc thuật toán: chỉ top 7 bớt rõ box phải xoá (−27 / 88, mất 1 vết); IoMin thấp không giúp (phiên 20)
Hình: [figs/SC-20261104-06_EXP032_LOC/](figs/SC-20261104-06_EXP032_LOC/)
**Kế hoạch:** [ALN-EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) §4.2 · [QĐ 123](../../source/20261104_andy_aln_qd123_chay_do_khong_cho_v04.md) (Andy "vì sao cứ giới hạn? tôi đã nói không bị illegal gì" → bỏ mốc v0.4, đo đủ rồi chọn) · ALN-169
**Nội dung:** `CV-pilot` khám phá, 23 ảnh, 2 seed kiểm chéo, 0 USD. U2 gốc P @ 0,5 0,184 · R 0,421 · 88 box phải xoá. **Top 7:** P 0,217 · R 0,408 · 61 box xoá (seed 1: 105 → 77, mất 2 vết). **Mask sợi k = 8:** −5 box xoá, 0 vết mất. **IoMin 0,3 / 0,4:** kém hơn gốc ở cả 2 seed. **Chỉ tầng "chắc":** R 0,16 — không dùng để xoá. Không phép nào chạm 25 box trùng trên vết. Còn: (d) cổng ảnh mềm / (f) đồng ý cục bộ (3 lượt GPT ~0,3 USD — chờ Andy) · bước 3 bộ xác minh (chờ Andy kiểm nhóm âm + chép DINOv2).

![Lọc thuật toán](figs/SC-20261104-06_EXP032_LOC/loc_pr.png)

<a id="sc-20261104-05"></a>
### SC-20261104-05 — QĐ 122 + ALN-EXP-032 bước 1 audit xong: 179 box nháp U2 trên 23 ảnh pilot — 38 % box sai nằm trên vết thật, lọc vùng cáp và tầng "chắc" ít tác dụng (phiên 20)
Hình: [figs/SC-20261104-05_EXP032_AUDIT/](figs/SC-20261104-05_EXP032_AUDIT/)
**Kế hoạch:** [ALN-EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) v0.3 **APPROVED** ([QĐ 122](../../source/20261104_andy_aln_qd122_duyet_exp032_v03.md)) §4.1 · phiếu Andy [audit_andy_kiem.md](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/audit_andy_kiem.md) · ALN-169
**Nội dung:** `CV-pilot`, 0 USD, không đọc gold. U2 pilot: P @ 0,5 0,184 · R @ 0,5 0,421 (khớp thước EXP-027). 142 box sai: trùng trên vết 25 + lệch hình 29 (**38 % — trên vết thật**, GPT 38) · ảnh không vết 12 (toàn GPT) · ngoài cáp 5 · trên thân cáp 71 (kết cấu sợi 20 · nền 17, 13 ở mép · bóng 10 · đường tối 6 · khác 18 — **20 box nghi vết thật chưa vẽ**). Lọc mask sợi: bỏ 5 sai, 0 vết bị cắt. Tầng "chắc" GPT ∩ RF-DETR: 57 box / 12 đúng (P 0,21 ≈ toàn bộ). Nhãn mắt do Claude gán mù nguồn — **chờ Andy kiểm** rồi mới viết README v0.4 (giới hạn + luật chọn; bỏ `trung` khỏi mẫu âm bộ xác minh).

![Box U2 đến từ đâu](figs/SC-20261104-05_EXP032_AUDIT/audit_nguyen_nhan.png)

<a id="sc-20261104-04"></a>
### SC-20261104-04 — QĐ 121: EXP-032 v0.3 theo đồng thuận tư vấn GPT / Copilot · FID-000 v0.8 (`fp_trung`) · kiểm kho còn 3 nguồn chưa dùng (phiên 20)
Hình: [figs/SC-20261104-04_EXP032_V03/](figs/SC-20261104-04_EXP032_V03/)
**Kế hoạch:** [ALN-EXP-032](../../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) v0.3 DRAFT · [QĐ 121 nguồn](../../source/20261104_andy_aln_qd121_duyet_dong_thuan_exp032.md) · tư vấn nguyên văn `experiments/ALN-EXP-032…/tu_van/` · [FID-000](../../../features/ALN-FID-000_20261029_THUOC_DO.md) v0.8 · ALN-169
**Nội dung:** README EXP-032 v0.2 tự đủ → gửi GPT + Copilot. **GPT** trả đủ T1–T7, nhận cả 11 sửa (box trùng tách khỏi kéo sửa · `bat_dinh` không FP · vết bị mask cắt · từng phép lọc riêng, ≤ 2 cấu hình cuối · dương người / máy riêng · khoá crop Qwen · t_low / t_high · **lô video chưa dùng = số quyết định, E3 chỉ chẩn đoán** · không tự đặt tỉ lệ đổi công người). **Copilot**: 10 ý — nhận 3 (ảnh sạch · KEEP / DELETE / ADD · Δp 0,10 / Δr 0,03 làm ứng viên), không nhận 4 (chỉnh trên E3 · IoMin 0,6 / 0,7 · GPT xác minh · "top 5 R giảm ít"). FID-000 N3 thêm `fp_trung`. Kiểm kho: 18 nguồn / 2.241 ảnh, 15 đã chạm; chưa dùng `_09` 194 · `_14` 226 (niêm phong) · `old_old_defect_folder` 39. Việc kế: Andy duyệt README v0.3 (§7a: lô quyết định · DINOv2 · 0,3 USD GPT · ảnh sạch) → bước 1 audit.

![Kho LineVue theo nguồn](figs/SC-20261104-04_EXP032_V03/kho_theo_nguon.png)

<a id="sc-20261104-03"></a>
### SC-20261104-03 — QĐ 120: FID-000 v0.7 APPROVED — thước đo thêm lớp · mask · công người kiểm · mức tự động L2 / L3 (phiên 20)
Hình: [figs/SC-20261104-03_FID000_V07/](figs/SC-20261104-03_FID000_V07/)
**Kế hoạch:** [ALN-FID-000](../../../features/ALN-FID-000_20261029_THUOC_DO.md) §3.15 · [QĐ 120 nguồn](../../source/20261104_andy_aln_qd120_duyet_fid000_v07.md) · ALN-122 Done
**Nội dung:** v0.6 (thước box, QĐ 50) giữ nguyên; v0.7 thêm N1–N12 theo QĐ 119: số chính cổng nháp R / P @ IoU 0,5 (LineVue gọi "R box"; Recall (nhóm, lớp) INCONCLUSIVE tới khi có mã vết — khớp B4) · 3 loại precision · box sai xoá / kéo · box ảnh sạch · chỉ số gọi lớp · L2 / L3 theo lớp (lớp < 30 vết giữ L1 theo QĐ 11 → hiện cả 4 lớp gold E3 ở L1) · công người kiểm · lỗi lọt (gold ẩn) · bộ xác minh · leave-one-video-out · chi phí · mask (Đ / S / H khi chưa có mask gold, mask IoU khi có mask người sửa). Không gửi tư vấn. Việc kế: code `score.py` + canary C29–C38 → leave-one-video-out EXP-027 (đóng CA-029).

![FID-000 v0.6 → v0.7](figs/SC-20261104-03_FID000_V07/fid000_v06_v07.png)

<a id="sc-20261104-02"></a>
### SC-20261104-02 — Tổng kết phiên 19 (03–04/11): gold E3 khoá theo cụm · EXP-026 / 027 DONE · tư vấn 3 AI · QĐ 114–119 · CA-027 / 028 / 029 · 6 tài liệu DRAFT (phiên 19)
Hình: [figs/SC-20261103-46_EXP027_DONE/](figs/SC-20261103-46_EXP027_DONE/)
**Kế hoạch:** [ALN-SES-20261104-19](../../sessions/2026-11/ALN-SES-20261104-19.md) · [ALN-CONS-044](../../consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.1 §0-G
**Nội dung:** 55 dòng tin Andy · 6 QĐ (114–119) · FID-013 v1.2 APPROVED · EXP-026 + EXP-027 DONE · tư vấn CONS-043 (GPT 3 vòng · Copilot 3 vòng) → CONS-044 v1.1 APPROVED · CA-027 / 028 (đóng chờ Andy) · CA-029 mở · bộ FINAL CONS-040 v1.3 / RPT-012 v1.1 · 6 tài liệu DRAFT (FID-000 §3.15 · EXP-032 · EXP-029 v0.3 · EXP-030 v0.2 · FID-009 · FID-014 §3.13) · chi GPT ~0,16 USD · ổ D +11,7 GB (xoá best_*.pth) · 924 test xanh · **chưa commit** từ `1161722`.

![Kết quả EXP-027](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png)

<a id="sc-20261104-01"></a>
### SC-20261104-01 — QĐ 119: duyệt ALN-CONS-044 (0-B + 0-F) — AutoLine = tự động gán nhãn cao nhất, người kiểm · cổng ô 5 YES có giới hạn · giờ người Kinectrics đo · CA-029 (phiên 19)
Hình: [figs/SC-20261103-46_EXP027_DONE/](figs/SC-20261103-46_EXP027_DONE/) (kết quả EXP-027 làm căn cứ)
**Kế hoạch:** [ALN-CONS-044](../../consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.0 APPROVED · [QĐ 119 nguồn](../../source/20261104_andy_aln_qd119_duyet_cons044_tu_dong_hoa.md) · bộ FINAL: CONS-040 **v1.3** · RPT-012 **v1.1** · lưu đồ ô 5 · bảng kết quả (dòng EXP-027) · ALN-169 (EXP-032) · ALN-170 (EXP-031)
**Nội dung:** tư vấn 3 AI (GPT 3 vòng · Copilot 3 vòng · Claude) trên phiếu CONS-043 → phương án hợp nhất 0-B + định hướng Andy 0-F: **máy điền sẵn box + lớp + mask ở độ chính xác cao nhất, người xác nhận / sửa / kiểm mẫu**; thước đo = công người / ảnh (+ ảnh gold cài ẩn); mức tự động L1 → L2 → L3 mở dần theo lớp. Cổng ô 5 (EXP-027) = **YES có giới hạn** (gộp U2: R tâm 0,722 · **IoU 0,5 0,378** · P 0,237). Giờ người → **Kinectrics** (EXP-031, thay 2b). Việc kế: FID-009 · FID-000 v0.7 · FID-014 · EXP-029 v0.3 · EXP-030 v0.2 · EXP-032. **CA-029:** README EXP-027 (Claude soạn) lấy R ghép tâm làm số cổng chính, lệch QĐ 94 → không sửa số, EXP-027 v1.2 ghi bảng IoU 0,5; README cổng sau ghi rõ số chính IoU 0,5. Còn mở: mask sau duyệt box · lỗi chính A / B · CLIP · gold đợt 2 A / B.

![Kết quả EXP-027](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png)

<a id="sc-20261103-46"></a>
### SC-20261103-46 — ALN-EXP-027 DONE (bước 2a): cổng ô 5 **YES** sát ngưỡng — gộp GPT v2.3 + RF-DETR Hydro 1 lớp R tâm 0,722 · R @ 0,3 0,517 trên gold E3 · P 0,24 → cần 2b đo giờ (phiên 19)
Hình: [figs/SC-20261103-46_EXP027_DONE/](figs/SC-20261103-46_EXP027_DONE/)
**Kế hoạch:** [ALN-EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) v1.1 DONE (QĐ 118) · ALN-156 · kế hoạch §00e 2a
**Kết quả (V0 — 20 ảnh / 60 vết gold E3, TB 3 seed):** R ghép tâm — COCO 0,433 · Hydro 7 0,567 · Hydro 1 0,567 · GPT v2.3 0,550 · **gộp U2 0,722** (KTC dưới 0,615; 3 seed 0,717–0,733) · phụ Hydro 1 + E2 0,628. R @ 0,3 gộp 0,517 · P 0,237 · ~7 box / ảnh. Theo luật ghi trước: **YES** (≥ 0,70 / ≥ 0,40 / ≥ 0,55). Không nguồn đơn nào đạt. **Đọc kèm:** P thấp (~3 / 4 box sai) → YES = nháp đủ vết để sửa, chưa chứng minh tiết kiệm giờ → 2b. Chạy: train 9 + 3 lượt · dải cáp 30 / 30 · GPT 0,16 USD · lượt chấm 1 lỗi khoá YAML `yes` / `no` (ngưỡng không đổi, sổ đọc gold 2 dòng). Song song: xoá 92 `best_*.pth` EXP-026 (11,7 GB, không script nào đọc) · EXP-028 tô nền **hoãn** (Andy) · ALN-165 vẽ lại lưu đồ (nháp).
**Chờ Andy:** QĐ cổng ô 5 · thứ tự 2b (ALN-133 đẩy nháp CVAT · README 2b · FID-008).

![Kết quả EXP-027](figs/SC-20261103-46_EXP027_DONE/exp027_ket_qua.png)

<a id="sc-20261103-45"></a>
### SC-20261103-45 — QĐ 118: duyệt ALN-EXP-027 (bước 2a — chấm Stage 0 trên gold E3) · xoá 42 checkpoint giữa chừng · đang train (phiên 19)
Hình: [figs/SC-20261103-45_QD118_EXP027/](figs/SC-20261103-45_QD118_EXP027/)
**Kế hoạch:** [ALN-EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) v1.0 APPROVED · [QĐ 118 nguồn](../../source/20261103_andy_aln_qd118_duyet_exp027.md) · ALN-156
**Nội dung (V0):** §7 theo khuyến nghị — cổng ô 5 YES (R tâm ≥ 0,70 · R @ 0,3 ≥ 0,40 · KTC dưới ≥ 0,55) / NO / CHƯA RÕ · GPT ~0,2 USD · nhánh phụ R1+E2 · R7 đầu mới · xoá `checkpoint_N.ckpt` (42 tệp EXP-021 / 022 / 025 / 026 → ổ D trống 50,5 GB; `last.ckpt` còn đủ). Đã chạy: điểm làm việc chọn trên pilot = **mặc định** (cổng 0,3 · top 10 · IoMin 0,5; R tâm 0,746 · P 0,248) · thử khô 1 epoch đạt (23 ảnh, guard qua) · train 9 lượt p23 đang chạy. **Vướng:** dải cáp Qwen cho 20 ảnh E3 + 10 ảnh E2 — transformers nạp thẳng cuda chết native; nạp CPU → `.to(cuda)` được nhưng suy luận báo `CUDA unknown error` (VRAM: model 3,96 GB, desktop giữ ~1,1 GB) → chạy lại khi GPU rảnh / Andy đóng app dùng GPU.

![Nhánh EXP-027](figs/SC-20261103-45_QD118_EXP027/exp027_nhanh.png)

<a id="sc-20261103-44"></a>
### SC-20261103-44 — QĐ 117: 20 ảnh gold E3 mở cổng Stage 0 trước, hiệu chỉnh sau · README 2a (ALN-EXP-027) DRAFT · lưu đồ FINAL EN + pipeline.html cập nhật (phiên 19)
Hình: [figs/SC-20261103-44_QD117_STAGE0_20_ANH/](figs/SC-20261103-44_QD117_STAGE0_20_ANH/)
**Kế hoạch:** [QĐ 117 nguồn](../../source/20261103_andy_aln_qd117_stage0_20_anh_truoc.md) · [ALN-EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) v0.2 DRAFT (ALN-156) · ALN-164 gold đợt 2 (To Do) · kế hoạch §00e 2a / 2c
**Nội dung:** 20 ảnh E3 lấy từ 1.544 ảnh LineVue chưa ai xem (kho 2.241 − `_09` / `_14` − cách ly − pilot / Gold LVL / ảnh ≤ 30 khung). Andy: đủ mở cổng Stage 0, làm trước; không chốt kiến trúc dài hạn từ 20 ảnh — gold đợt 2 (+30–40 ảnh, A kho chưa xem / B `_09` · `_14` độc lập theo video) để sau. README 2a: 5 nhánh (RF-DETR Hydro 1 / Hydro 7 đầu mới / COCO trên 23 ảnh pilot × 3 seed · GPT v2.3 · gộp U2), cách lấy nháp chọn trên pilot, thước thêm box xoay, cổng YES / NO / CHƯA RÕ — chờ Andy duyệt + §7. Cùng lượt: lưu đồ FINAL EN (ô E2 + E3, bước 8, bảng + hàng Exploration EXP-021…026, PNG chụp lại) · pipeline.html khối "Kế hoạch thử nghiệm — đã tới đâu".

![Phễu ảnh](figs/SC-20261103-44_QD117_STAGE0_20_ANH/pheu_anh.png)

<a id="sc-20261103-43"></a>
### SC-20261103-43 — ALN-EXP-026 DONE: khởi tạo Hydro VỮNG qua 3 seed (R @ 0,3 0,44 → 0,53 / 0,56) · Hydro 1 lớp vs 7 lớp NGANG, 1 lớp nhỉnh theo P (phiên 19)
Hình: [figs/SC-20261103-43_EXP026_DONE/](figs/SC-20261103-43_EXP026_DONE/)
**Kế hoạch:** [EXP-026](../../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/README.md) v1.1 DONE (QĐ 113 · dừng 30 / 36 QĐ 116) · ALN-162 Done · kế hoạch §00e bước 1 ∥
**Kết quả (V0, xu hướng — 25 ảnh / 82 vết, seed 2 15 ảnh):** R @ 0,3 trung bình 3 seed **COCO 0,44 (0,37–0,49) · Hydro 7 lớp 0,53 (0,49–0,56) · Hydro 1 lớp 0,56 (0,51–0,59)**; P 0,21 / 0,23 / 0,25. **Q1 VỮNG:** Hydro > COCO ở mọi seed, +0,09 / +0,12. **Q2 NGANG:** 1 lớp − 7 lớp +0,012 / +0,037 / +0,023 (cùng chiều, < 0,05) → chọn theo P → **đề xuất Hydro 1 lớp** cho bước 2a. KTC theo video rộng (~±0,15). Model có P17 / P19 → không dùng chấm gold E3. Bảng kết quả bộ FINAL thêm dòng. Word `ALN-EXP-026_BAO_CAO_THU_NGHIEM_v1.1.docx`.

![R / P theo seed](figs/SC-20261103-43_EXP026_DONE/dv_seed.png)

<a id="sc-20261103-42"></a>
### SC-20261103-42 — QĐ 116: EXP-026 dừng ở 30 / 36 lượt (ổ D đầy) — chấm số đã có · E2 vẽ xong, khoá (phiên 19)
Hình: [figs/SC-20261103-42_QD116_EXP026_DUNG/](figs/SC-20261103-42_QD116_EXP026_DUNG/)
**Kế hoạch:** [EXP-026](../../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/README.md) (QĐ 113; README cho phép dừng sớm — QĐ 102) · [QĐ 116 nguồn](../../source/20261103_andy_aln_qd116_exp026_dung_30_36.md) · ALN-162 · ALN-031
**Sự việc (V0):** ổ D còn 0 GB → train dừng ở 30 / 36 (seed 0–1 đủ fold 1–5 cả 3 nhánh, seed 2 fold 1–3). Chạy tiếp bị guard R20 chặn (P17 / P19 — RPT-018 §4). Andy chọn (a): dừng, chấm số đã có; `dv.py --buoc cham` bỏ qua 6 lượt thiếu + ghi `thieu`; sát ngưỡng → CHƯA RÕ. Dọn ổ: AutoLine `runs/ALN-EXP-026` 40 GB · `models` 17 GB; Andy đang chuyển tệp không dùng sang ổ rời (giữ `last.ckpt` EXP-021 … 026 để chấm). Cùng phiên: **E2 vẽ xong** — CVAT task 51, 10 ảnh / 27 box (crushed 21 · long scratch 5 · deposit 1), khoá `e2_khoa_20261103.json` sha `ba058dad…`, giờ tự báo 20 phút / 10 ảnh (V3, không có bam_gio), 0 ảnh E2 cùng cụm gold; bảng dataset + thẻ DS-003 cập nhật.

![Lượt train EXP-026](figs/SC-20261103-42_QD116_EXP026_DUNG/luot_train.png)

<a id="sc-20261103-41"></a>
### SC-20261103-41 — ALN-163 DONE: bộ chặn rò khoá toàn cụm khung gold E3, nối 4 script train · hồi tố 13 / 13 thư mục train cũ bị chặn (P17 / P19) (phiên 19)
Hình: [figs/SC-20261103-41_ALN163_RPT018/](figs/SC-20261103-41_ALN163_RPT018/)
**Kế hoạch:** [FID-013 v1.2](../../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) §3.3b (QĐ 115) · báo cáo [ALN-RPT-018](../../reports/ALN-RPT-018_20261103_NGHIEM_THU_KHOA_GOLD_E3/README.md) · ALN-163 Done
**Kết quả (V0):** `gold_registry.yaml` `gold_images` 20 ảnh E3 · `leak_guard` gom cụm toàn kho (một hàm, bảng dataset dùng chung) · chặn ở train (manifest / danh sách ảnh / thư mục COCO ô) R20, nhãn giả R31, anchor VLM R30 · guard trước dựng tập / `.train(` ở `a.py` · `h.py` · `lc.py` · `dv.py` (T5i quét repo) · `check_docs` bắt báo cáo `Stage: 0` thiếu giới hạn `CUNG_VIDEO_KHAC_KHUNG` · `chon_e2_e3.py` kiểm cụm toàn kho. Tiêu chí 8–14, 16 ĐẠT; 15 / 17 một phần. **Hồi tố: 13 / 13 thư mục train RF-DETR đã dựng FAIL R20 (ô từ P17 / P19), 0 ô từ ảnh E3** → dữ liệu cũ không train lại được; EXP-026 đang chạy tiếp được, nếu dừng thì bị chặn (Andy quyết). 921 test xanh.

![Hồi tố](figs/SC-20261103-41_ALN163_RPT018/hoi_to.png)
![Khung gần nhất](figs/SC-20261103-41_ALN163_RPT018/khung_gan_nhat.png)

<a id="sc-20261103-40"></a>
### SC-20261103-40 — QĐ 115: duyệt ALN-FID-013 v1.2 — khoá gold E3 theo toàn cụm khung ở mọi pipeline (ALN-163 bắt đầu, hồ sơ cập nhật trước code) (phiên 19)
Hình: [figs/SC-20261103-40_QD115_FID013_V12/](figs/SC-20261103-40_QD115_FID013_V12/)
**Kế hoạch:** [FID-013 v1.2 APPROVED](../../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) §3.3b · [QĐ 115 nguồn](../../source/20261103_andy_aln_qd115_duyet_fid013_v12.md) · ALN-163 In Progress · kế hoạch thử nghiệm §00e bước 1b
**Nội dung:** câu 6–9 theo đề xuất — E3 là gold với giới hạn `CUNG_VIDEO_KHAC_KHUNG` bắt buộc mọi báo cáo Stage 0 · không khoá E2 · gap 30 tính từ mép cụm · nối guard ngay (dv.py chỉ thêm guard trước `.train(`, commit trước `--buoc cham`); câu 10 = QĐ 114. Andy #928 "phải cập nhật những gì trao đổi trên trước khi code" → đã cập nhật backlog ALN-163 · pipeline_map `dang_lam` · kế hoạch §00b / §00e (1b khoá E3, 2a trừ P17 / P19, 2b E2 chưa vẽ) · RPT-008 §6.0 phiên 19 · WORKING_ON · FID thuật ngữ "lượt quay". Việc kế: test đỏ T5b–T5l → code → tiêu chí 8–17 → ALN-RPT-018.

![Điểm vào khoá E3](figs/SC-20261103-40_QD115_FID013_V12/diem_vao_khoa_e3.png)

<a id="sc-20261103-39"></a>
### SC-20261103-39 — QĐ 114: khoá gold E3 theo toàn bộ cụm khung · bảng dataset có bộ nhãn + kiểm rò theo cụm, máy kiểm bắt biến động bộ nhãn (phiên 19)
Hình: [figs/SC-20261103-39_QD114_BANG_DATA_CUM/](figs/SC-20261103-39_QD114_BANG_DATA_CUM/)
**Kế hoạch:** [QĐ 114 nguồn](../../source/20261103_andy_aln_qd114_khoa_e3_theo_cum.md) · FID-013 v1.2 câu 10 · CA-027 / CA-028 · AIMS §13.2 D5
**Kết quả (V0):** `configs/data_sources.yaml` thêm `bo_nhan` (pilot T11 25 ảnh / 82 box · E2 10 ảnh chưa vẽ · gold E3 20 ảnh / 60 box; sha khoá) + `nhan_thay_the` (vòng 1 bản đầu, b2 CA-024). [data/DATASET_TABLE.md](../../../../data/DATASET_TABLE.md) mục "Bộ nhãn" / "Kiểm rò theo cụm khung" + Excel sheet `9_LineVue_bo_nhan`, sheet 7 thêm cột ảnh theo bộ. Gom toàn kho (gap 30, gộp anomaly / good): **20 cụm gold / 97 ảnh kho; ảnh bộ khác trong cụm gold chỉ P19 (E3-02) · P17 (E3-07) → loại khỏi train**; P18 không thuộc cụm khoá. `data_table.py --check` nay đỏ khi: sha nhãn đổi · tệp `*_khoa_*.json` chưa đăng ký · ảnh train / đo giờ cùng cụm gold chưa loại (thử trên dữ liệu thật: bỏ `loai_khoi_train` → bắt đúng P17 / P19). 4 test mới `tests/test_data_table.py`. Thẻ ALN-DS-003 v0.2.

![2 cụm khoá](figs/SC-20261103-39_QD114_BANG_DATA_CUM/cum_khoa.png)

<a id="sc-20261103-38"></a>
### SC-20261103-38 — CA-028: bảng dataset không cập nhật khi có bộ nhãn mới (pilot · E2 · gold E3) — máy kiểm chỉ so ảnh thô (phiên 19)
Hình: [figs/SC-20261103-38_CA028_BANG_DATA/](figs/SC-20261103-38_CA028_BANG_DATA/)
**Kế hoạch:** AIMS §13.2 D5 · [data/DATASET_TABLE.md](../../../../data/DATASET_TABLE.md) · Andy phiên 19 "hệ thống iso không work?"
**Sự việc (V0):** bảng sinh lần cuối 02/11 19:44; sau đó có pilot T11 25 ảnh / 82 box (train), E2 10 ảnh, gold E3 20 ảnh / 60 box — bảng + thẻ ALN-DS-003 không có. `data_table.py --check` chỉ so tệp ảnh thô với manifest → "0 biến động". **Đề xuất sửa (chờ Andy "làm"):** đăng ký bộ nhãn có sha + vai trò · sheet bộ nhãn LineVue theo lượt quay · `--check` ALERT khi tệp nhãn khoá chưa đăng ký / đổi sha · cập nhật thẻ DS + sinh lại bảng.

![Bộ nhãn chưa vào bảng](figs/SC-20261103-38_CA028_BANG_DATA/bo_nhan_chua_vao_bang.png)

<a id="sc-20261103-37"></a>
### SC-20261103-37 — CA-027: gold E3 có 2 ảnh cùng cụm khung với ảnh pilot đang train (E3-02 ↔ P19 · E3-07 ↔ P17) · FID-013 v1.2 DRAFT khoá E3 theo cụm, mọi pipeline (phiên 19)
Hình: [figs/SC-20261103-37_CA027_E3_CUM/](figs/SC-20261103-37_CA027_E3_CUM/)
**Kế hoạch:** [ALN-FID-013](../../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) v1.2 DRAFT §3.3b · ALN-163 (Waiting Andy) · Andy phiên 19 "Thiếu 1–4 … kiểm luôn 20 ảnh E3 thật"
**Kết quả kiểm chỉ-đọc (V0, 2026-11-03):** sha danh sách E3 = `8489faa9…` · sha 20 / 20 ảnh khớp · 26 tập train / valid đã dựng (EXP-021 / 025; EXP-022 / 026 dùng chung) chứa 0 ô từ ảnh E3 · 0 ảnh trùng pixel. **Gom cụm khung trên toàn kho (gap 30): E3-02 (`new_inspection_05` khung 96450) cùng cụm với P19 (cách 45 khung) · E3-07 (`new_inspection_47` khung 30347) cùng cụm với P17 (cách 84 khung)**; P17 / P19 nằm trong tập train của gần hết dataset. 18 ảnh còn lại cách pilot ≥ 450 khung. Nguyên nhân: `chon_e2_e3.py` gom cụm trên kho đã bỏ ảnh gần pilot. **Chờ Andy câu 10 §6 FID-013:** bỏ 2 ảnh khỏi gold · loại P17 / P19 khỏi train (đề xuất) · giữ + báo riêng.

![E3 vs pilot theo lượt quay](figs/SC-20261103-37_CA027_E3_CUM/e3_vs_pilot_khung.png)

<a id="sc-20261103-36"></a>
### SC-20261103-36 — ALN-EXP-025 L-c DONE: phóng ô ×2 KHÔNG RÕ — vết nhỏ chỉ +1 / 9, đổi lấy P thấp hơn, box thừa trên ảnh sạch, train ×3 → giữ ô ×1 (phiên 18)
Hình: [figs/SC-20261103-36_EXP025_LC/](figs/SC-20261103-36_EXP025_LC/)
**Kế hoạch:** [EXP-025](../../../../experiments/ALN-EXP-025_20261103_LC_O_PHONG_X2/README.md) v1.1 DONE (QĐ 112) · ALN-155 Done · kế hoạch §00e
**Kết quả (V0, xu hướng — 15 ảnh / 43 vết):** RF-DETR Hydro 1 lớp ×1 → ×2: P 0,28 → 0,20 · R @ 0,3 0,56 → 0,51 · R tâm 0,72 → 0,84 · vết < 20 px 7 → 8 / 9 · ảnh sạch 0 → 10 box · crushed 10 → 7 / 16 · train 324–438 s → 860–1.209 s / fold. Box đặt đúng chỗ hơn nhưng kém khít, báo nhầm nhiều hơn. EXP-026 (độ vững) bắt đầu train ngay sau.

![L-c ×1 vs ×2](figs/SC-20261103-36_EXP025_LC/lc_so_sanh.png)

<a id="sc-20261103-35"></a>
### SC-20261103-35 — QĐ 113: duyệt ALN-EXP-026 (độ vững khởi tạo Hydro, 3 nhánh × 3 seed × 5 fold) — chạy sau L-c (phiên 18)
Hình: [ha_so_sanh](figs/SC-20261103-31_EXP022_KHOI_TAO_HYDRO/ha_so_sanh.png) (kết quả 1 seed cần kiểm độ vững)
**Kế hoạch:** [EXP-026](../../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/README.md) v1.0 APPROVED · ALN-162 In Progress · [nguồn QĐ 113](../../source/20261103_andy_aln_qd113_duyet_exp026.md)
**Làm gì:** Andy #905 duyệt README → `dv.py` (tận dụng seed 0 fold 1–3 đã có, train mới 36 lượt, chấm đủ 25 ảnh / 82 vết, KTC theo video) · xếp sau L-c (EXP-025 đang train) để không tranh GPU.

![Kết quả 1 seed cần kiểm](figs/SC-20261103-31_EXP022_KHOI_TAO_HYDRO/ha_so_sanh.png)

<a id="sc-20261103-34"></a>
### SC-20261103-34 — QĐ 112: trình tự thử nghiệm mới (E3 trước, so Hydro 1 / 7 lớp, L-c song song) + duyệt EXP-025 L-c; README độ vững EXP-026 DRAFT (phiên 18)
Hình: [figs/SC-20261103-34_QD112_TRINH_TU/](figs/SC-20261103-34_QD112_TRINH_TU/) (vị trí các nguồn nháp hiện tại)
**Kế hoạch:** [kế hoạch thử nghiệm](../ke_hoach_thu_nghiem_sau_LVL.md) v0.6 §00e · [EXP-025](../../../../experiments/ALN-EXP-025_20261103_LC_O_PHONG_X2/README.md) v1.0 APPROVED · [EXP-026](../../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/README.md) v0.1 DRAFT · [nguồn QĐ 112](../../source/20261103_andy_aln_qd112_trinh_tu_va_duyet_exp025.md)
**Làm gì:** Andy #903 đề xuất trình tự "1. E3 (rất cao) 2. So Hydro1 vs Hydro7 trên giờ người 3. L-c ×2 4. tối ưu nhỏ" → Claude góp ý (ảnh E3 đã vẽ không dùng lại để sửa nháp; 2a chấm gold trước, 2b giờ chỉ khi gần ngang, thêm nhánh GPT; L-c + độ vững chạy GPU song song) → #904 "sửa lại và approve" → QĐ 112. L-c: viết `lc.py` (ô 256 cắt **lưới 2 chiều** — hàm 1 cột cũ hụt mép dải), 260 ô (×1: 75), quy đổi lệch 0 px, train 3 fold đang chạy. Độ vững chưa có README → EXP-026 DRAFT (ALN-162), chờ Andy.

![Các nguồn nháp hiện tại](figs/SC-20261103-34_QD112_TRINH_TU/pr_moi_cach.png)

<a id="sc-20261103-33"></a>
### SC-20261103-33 — ALN-RPT-017: báo cáo tổng hợp thử nghiệm phiên 18 (L-a · H-a / H-a1 · U5) có hình — khởi tạo Hydro là đòn bẩy lớn nhất, gộp GPT không thêm khi RF-DETR mạnh (phiên 18)
Hình: [figs/SC-20261103-33_RPT017/](figs/SC-20261103-33_RPT017/)
**Kế hoạch:** [ALN-RPT-017](../../reports/ALN-RPT-017_20261103_KHOI_TAO_HYDRO_VAI_TRO_GPT/README.md) v1.0 + Word · EXP-022 / 023 / 024
**Làm gì:** Andy #898 "viết báo cáo chuẩn có hình" → tổng hợp 3 thử nghiệm trên cùng 15 ảnh / 43 vết; 2 hình mới (P–R mọi cách lấy nháp · lưới 4 ảnh × 4 nguồn Andy / GPT / COCO / Hydro 1 lớp).
**Kết quả (xu hướng):** RF-DETR Hydro 1 lớp riêng P 0,28 · R @ 0,3 0,56 · 0 box ảnh sạch là nháp tốt nhất; Hydro 7 lớp bắt 9 / 9 vết nhỏ; gộp GPT bù được COCO (0,35 → 0,44–0,51) nhưng không thêm với Hydro; P13 mọi nguồn báo thừa trên vết sáng. Không có quyết định mới — vai trò GPT đang trao đổi.

![P–R mọi cách lấy nháp](figs/SC-20261103-33_RPT017/pr_moi_cach.png)
![4 ảnh × 4 nguồn](figs/SC-20261103-33_RPT017/luoi_4_anh_4_nguon.jpg)

<a id="sc-20261103-32"></a>
### SC-20261103-32 — QĐ 111 · ALN-EXP-024 U5 DONE: cổng ảnh RF-DETR bỏ được box GPT trên ảnh sạch nhưng mất ~1 vết; với khởi tạo Hydro, gộp GPT không hơn RF-DETR riêng (phiên 18)
Hình: [figs/SC-20261103-32_QD111_EXP024_U5/](figs/SC-20261103-32_QD111_EXP024_U5/)
**Kế hoạch:** [ALN-EXP-024](../../../../experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/README.md) v1.1 DONE (README duyệt QĐ 111, Andy #897 "duyệt" → chọn "EXP-024 U5") · ALN-158 Done · kế hoạch §00 P3
**Kết quả (V0, xu hướng — 15 ảnh / 4 ảnh sạch):** U5-0,3: COCO + Hydro 1 lớp box ảnh sạch 11 → 0, R @ 0,3 −0,02 (ĐÁNH ĐỔI) · Hydro 7 lớp chỉ −37 % (KHÔNG ÍCH). Hydro 1 lớp riêng (EXP-022: P 0,28 · R 0,56 · 0 box sạch · 6 box / ảnh) không kém bản gộp nào ngoài U1 không lọc (R 0,65 nhưng 9,3 box / ảnh). Số liệu cho trao đổi vai trò GPT (§00f) — không phải quyết định.

![U5 theo nguồn RF-DETR](figs/SC-20261103-32_QD111_EXP024_U5/u5.png)

<a id="sc-20261103-31"></a>
### SC-20261103-31 — ALN-EXP-022 DONE: khởi tạo RF-DETR từ Hydro GIÚP rõ — R @ 0,3 0,35 → 0,54 (7 lớp) / 0,56 (1 lớp), gộp GPT không thêm (phiên 18)
Hình: [figs/SC-20261103-31_EXP022_KHOI_TAO_HYDRO/](figs/SC-20261103-31_EXP022_KHOI_TAO_HYDRO/)
**Kế hoạch:** [ALN-EXP-022](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md) v1.2 DONE (README duyệt QĐ 109, Andy #882) · ALN-153 / 157 Done · kế hoạch v0.5 §00 P1 / P2
**Làm gì:** cùng công thức + dữ liệu EXP-021 (~20 ảnh pilot LineVue / fold, fold 1–3, 15 ảnh / 43 vết kiểm), chỉ đổi trọng số khởi tạo: COCO · Hydro 7 lớp (LVL-EXP-010) · Hydro 1 lớp (Auto_Label production). 0 USD, ~6 lượt × 5–7 phút GPU. Lỗi kỹ thuật hydro1 (checkpoint 1 lớp < 4 lớp dữ liệu → CUDA) đã sửa (num_classes).
**Kết quả (V0, khám phá):** COCO P 0,18 · R @ 0,3 0,35 → **Hydro 7 lớp** P 0,22 · R 0,54 · R tâm 0,81 · vết < 20 px 9 / 9 → **Hydro 1 lớp** P 0,28 · R 0,56 · 0 box ảnh sạch · GPT v2.3 0,23 / 0,33. Gộp GPT với Hydro: 0,51 / 0,56 — không thêm. Ngược dự đoán Claude (NGANG / HẠI).
**Chờ Andy:** dùng khởi tạo Hydro cho P5 / P6 (đề xuất, chưa quyết) · 1 lớp hay 7 lớp cần ≥ 2 seed hoặc gold mới.

![Khởi tạo COCO vs Hydro](figs/SC-20261103-31_EXP022_KHOI_TAO_HYDRO/ha_so_sanh.png)

<a id="sc-20261103-30"></a>
### SC-20261103-30 — "QĐ 110" ghi nhầm rồi gỡ: ý Andy "GPT chỉ khởi tạo Stage 0, đủ tốt mới qua RF-DETR" là trao đổi, chưa quyết — cần thử nghiệm (phiên 18)
Hình: [ha_so_sanh](figs/SC-20261103-30_TRAO_DOI_VAI_TRO_GPT/ha_so_sanh.png) (số đang có khi trao đổi)
**Kế hoạch:** [kế hoạch thử nghiệm §00f](../ke_hoach_thu_nghiem_sau_LVL.md) · [ghi chép trao đổi](../../source/20261103_andy_aln_trao_doi_vai_tro_gpt_stage0.md) (đổi tên bỏ "qd110" — Andy #893)
**Làm gì:** Andy #889 "vai trò hiện nay của gpt làm gì khi mà rfdetr đã tốt" → #890 "lưu đồ zero shot vẫn đúng, nhưng vai trò gpt chỉ cho khởi tạo stage 0 … cho đến khi đủ tốt thì mới qua rf detr". Claude ghi ngay thành **QĐ 110** và sửa kế hoạch / backlog → Andy #891–#892 "tôi đang trao đổi" · "chưa có kết quả thử nghiệm không quyết được gì" → **gỡ QĐ 110**, khôi phục kế hoạch v0.5 + backlog; ý kiến giữ làm **giả thuyết §00f** (đo trên gold P5: GPT riêng · RF-DETR riêng · gộp; điểm "đủ tốt" từ đường học P6).
**Bài học:** Andy nghĩ thành lời / trao đổi ≠ quyết định. Chỉ ghi QĐ khi Andy nói rõ quyết (vd "ok", "duyệt", "chốt", "làm") **và** có kết quả thử nghiệm làm căn cứ khi là đổi thiết kế.

![Số đang có khi trao đổi](figs/SC-20261103-30_TRAO_DOI_VAI_TRO_GPT/ha_so_sanh.png)

<a id="sc-20261103-29"></a>
### SC-20261103-29 — CA-026 + QĐ 109: Claude tự ghi APPROVED cho README thử nghiệm → luật "kế hoạch phải được Andy approve"; Andy duyệt chạy tiếp EXP-022 (phiên 18)
Hình: [ha_mo_c](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png) (mốc COCO / gộp mà EXP-022 sẽ so)
**Kế hoạch:** CLAUDE.md "2 ĐIỀU PHẢI NHỚ" mục 2b · [nguồn QĐ 109](../../source/20261103_andy_aln_qd109_duyet_exp022.md) · [EXP-022](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md) v1.0 APPROVED · [EXP-024](../../../../experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/README.md) v0.2 DRAFT
**Làm gì:** Andy #881 "tất cả những kế hoạch thử nghiệm phải có kế hoạch và báo cáo. kế hoạch phải được approve. rút kinh nghiệm …EXP-022 chưa được approve" → Claude nhận lỗi: coi QĐ 108 ("thử từng phần ưu tiên") là duyệt, tự ghi EXP-022 / 024 "APPROVED — QĐ 108", đã train EXP-022 (hydro7 fold 1) · EXP-023 cũng viết README và chạy cùng lượt. Dừng train, đưa README về DRAFT → **CA-026**. Andy #882 "chạy tiếp" (đang mở README EXP-022) → **QĐ 109**: EXP-022 v1.0 APPROVED, chạy tiếp; EXP-024 vẫn DRAFT. Andy #883 "rút kinh nghiệm lần sau" → luật ghi vào CLAUDE.md + bộ nhớ Claude.
**Bài học:** `run_exp.py` chỉ kiểm chữ APPROVED nên không chặn được việc tự duyệt — chữ APPROVED phải đi kèm # tin Andy duyệt chính README đó.

![Mốc so sánh EXP-022](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)

<a id="sc-20261103-28"></a>
### SC-20261103-28 — QĐ 108: kế hoạch thử nghiệm v0.4 — tận dụng checkpoint cũ làm khởi tạo, chạy lần lượt H-a → H-a1 → U5 → L-c; Stage 0 chính thức trên gold E3 (phiên 18)
Hình: [la_pr](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png) (mốc COCO + gộp U2 để so các nhánh khởi tạo)
**Kế hoạch:** [ke_hoach_thu_nghiem_sau_LVL.md](../ke_hoach_thu_nghiem_sau_LVL.md) **v0.4** §00 (P1–P7) + §00b (P5 chi tiết) · backlog ALN-153 (In Progress) · ALN-157 / 158 · ALN-159 (Waiting Andy) · [nguồn QĐ 108](../../source/20261103_andy_aln_qd108_thu_tung_phan_uu_tien.md)
**Làm gì:** Andy #871 "vì sao không tận dụng check point từ các thử nghiệm trước" → checkpoint Hydro (LVL 7 lớp, CAL 1 lớp) mới chỉ chạy thẳng (EXP-020), chưa làm khởi tạo vì Claude xếp sau E1–E3 (CONS-040 A3 / A7 — AI đặt); baseline A LineVue khoá QĐ 92. #873 "cập nhật hết vào kế hoạch và thử từng phần ưu tiên" → QĐ 108: chép checkpoint CAL production 1 lớp (sha `df4ef674…`, SO_KE_THUA) · EXP-022 README v1.0 (H-a `hydro7` · H-a1 `hydro1`) · chạy lần lượt. H-c (baseline A) chờ Andy nới QĐ 92; P5 Stage 0 chính thức chờ Andy vẽ gold E3 + duyệt ~0,2 USD + ngưỡng (gợi ý R tâm ≥ 0,7 · R @ 0,3 ≥ 0,4).

![Mốc so sánh: nháp GPT / RF-DETR COCO / gộp](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)

<a id="sc-20261103-27"></a>
### SC-20261103-27 — QĐ 107: Andy nhắc lại chủ trương — mục đích tiết kiệm công người gán nhãn; lưu đồ James không cố định, linh động; A6 "không union" (Claude đặt) không còn chặn (phiên 18)
Hình: [la_chong_lan](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png) (bằng chứng EXP-023 làm căn cứ bỏ chặn A6)
**Kế hoạch:** CLAUDE.md mục 🎯 CHỦ TRƯƠNG · [CONS-040](../../BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) v1.2 A6 · bảng kết quả I.4 · [nguồn QĐ 107](../../source/20261103_andy_aln_qd107_chu_truong_linh_dong.md)
**Làm gì:** Andy #867 phản đối câu Claude "Lưu đồ FINAL hiện cấm ghép" → #868 truy nguồn: câu "không union / cascade ở cold start" do **Claude đặt** trong phiếu CONS-039 §C, GPT đồng ý theo phiếu, Copilot không trả lời, vào bộ FINAL qua QĐ 93 — không phải lời Andy, không có trong slide James. #869 Andy nhắc chủ trương: mục đích = model tốt nhất giúp người gán nhãn tiết kiệm công + chi phí; James chỉ đề xuất mô hình (zero-shot / few-shot VLM, không bắt buộc GPT / Qwen / SAM 3); lưu đồ "không phải vì thế mà fix. rất linh động".
**Bài học:** Claude tự đặt ràng buộc trong phiếu tư vấn → AI khác đồng ý theo → thành "thống nhất" → Claude gọi là "cấm". Từ nay: luật do AI đặt phải ghi nguồn + mức bằng chứng, không gọi là "cấm", đổi khi số đo ngược lại.

![EXP-023 — GPT và RF-DETR bắt vết khác nhau](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png)

<a id="sc-20261103-26"></a>
### SC-20261103-26 — QĐ 106 · ALN-EXP-023 L-a DONE: GPT v2.3 và RF-DETR BỔ TRỢ — gộp R @ 0,3 0,34 → 0,51, R ghép tâm → 0,84 (phiên 18)
Hình: [figs/SC-20261103-26_QD106_EXP023_LA/](figs/SC-20261103-26_QD106_EXP023_LA/)
**Kế hoạch:** [ALN-EXP-023](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/README.md) v1.1 · ALN-154 Done · kế hoạch v0.3 §1c · bước 10 (QĐ 104 mục 3)
**Làm gì:** Andy #865 hỏi ghép GPT với RF-DETR lên được bao nhiêu → #866 "làm L-a" → QĐ 106 → offline 0 USD trên 15 ảnh kiểm EXP-021 (43 vết), 7 biến thể khai trước.
**Kết quả (V0, khám phá):** chồng lấn @ IoU 0,3: cả hai 7 · chỉ GPT 7 · chỉ RF-DETR 8 · không ai 21 → **BỔ TRỢ** (+0,16). Gộp không lọc: **R @ 0,3 0,51 · R tâm 0,84 · vết < 20 px 6 / 9** · P 0,15 · 10,3 box / ảnh; gộp IoMin GPT ưu tiên: R 0,44 · P 0,17 · 7,6 box. Box ảnh sạch chỉ từ GPT (11).
**Chờ Andy:** bật nháp song song GPT + RF-DETR sớm (trước mốc ~50 ảnh) = đổi FINAL (CONS-040 A6) → cần QĐ.

![Chồng lấn vết GPT / RF-DETR](figs/SC-20261103-26_QD106_EXP023_LA/la_chong_lan.png)
![P–R nháp từng nguồn và nháp gộp](figs/SC-20261103-26_QD106_EXP023_LA/la_pr.png)

<a id="sc-20261103-25"></a>
### SC-20261103-25 — ALN-RPT-016: Stage 0 chạy lại từ đầu — slide 1 nói NO → người gán, Stage 1; đề xuất phương án B (gold LineVue 20 ảnh E3) (phiên 18)
Hình: [a_so_gpt](figs/SC-20261103-25_RPT016_STAGE0/a_so_gpt.png)
**Kế hoạch:** [ALN-RPT-016](../../reports/ALN-RPT-016_20261103_STAGE0_CHAY_LAI_PHUONG_AN/README.md) v1.0 + Word · backlog ALN-156 (bước 9, Waiting Andy)
**Làm gì:** Andy #861 → đối chiếu slide 1 James: ô 5 "Good enough?" chấm nháp trên **gold** → NO = người gán từ đầu, Stage 1 bắt đầu. AutoLine lệch: **không có gold LineVue** (pilot đã thành train ở EXP-021) + ô 5 đổi thành cổng giờ công F26 → E1 xong mà không đi được nhánh nào, ô 6–10 chưa mở.
**Kết quả (V1):** tốt nhất theo khâu — dải cáp Qwen3-VL 2B + SAM 3 · tìm vùng GPT-6.1 Sol v2.3 (LineVue R tâm 0,53 · P 0,23) · mask SAM 3 prompt box · detector RF-DETR Small ô 512 gốc COCO (~20 ảnh ≈ GPT v2.3). Phương án: **A** giữ FINAL (E2 → E3 → F26) · **B** gold = 20 ảnh E3 + chấm ô 5 đúng slide → Stage 1 + đường học (đề xuất) · **C** model nền Hydro trước.
**Chờ Andy:** chọn A / B / C · ngưỡng ô 5 (gợi ý R tâm ≥ 0,7 · P ≥ 0,3, chưa có căn cứ).

![RF-DETR ~20 ảnh LineVue vs GPT zero-shot](figs/SC-20261103-25_RPT016_STAGE0/a_so_gpt.png)

<a id="sc-20261103-24"></a>
### SC-20261103-24 — Đổi kế hoạch: ghi 6 thử nghiệm tiếp sau EXP-021 vào kế hoạch v0.3 (H-a ALN-153 · L-a ALN-154 · L-c ALN-155 · H-b · L-d) + QĐ 105 đề xuất "recall trước, giờ công sau" (phiên 18)
Hình: [lb_luoi](figs/SC-20261103-22_LB_OFFLINE/lb_luoi.png) (mốc L-b dùng để so H-a / L-a)
**Kế hoạch:** [ke_hoach_thu_nghiem_sau_LVL.md](../ke_hoach_thu_nghiem_sau_LVL.md) **v0.3** §0 / §1c / §1d · backlog ALN-153 / 154 / 155 (bước 10, Waiting Andy) · pipeline `dang_lam`
**Làm gì:** Andy #853 "tại sao không tập trung vào thử model … cải thiện recall. test công để sau" → Claude đề xuất QĐ 105 (đổi thứ tự Gate 2: tập kiểm recall 20 ảnh E3 + đường học ALN-152 trước; E2 / E3 đo giờ dời) — **chưa duyệt**. Andy #855–#856 "bổ sung thử nghiệm trên vào … phiên trước chưa ghi vào báo cáo" → đề xuất #847 phiên 17 (chỉ có trong chat) ghi vào kế hoạch: **H-a** khởi tạo Hydro (~20 phút GPU) · **L-a** gộp GPT + RF-DETR (vài phút CPU) · L-b (XONG) · **L-c** ô ×2 (~20 phút GPU) · **H-b** ô dải trên Hydro (1 fold ~6 giờ) · **L-d** học chung → Gate 4. Thứ tự: L-a ∥ H-a → L-c → H-b nền → L-d. Tất cả 0 USD, khám phá trên 25 ảnh pilot (QĐ 102).
**Bài học:** đề xuất thử nghiệm nằm trong chat không vào tệp kế hoạch → mất khi compact; mọi đề xuất phải ghi vào kế hoạch + backlog ngay lượt đó (CLAUDE.md "2 điều phải nhớ" #1).
**Chờ Andy:** chọn thử nghiệm ("làm L-a, H-a") · "ok QĐ 105".

![Mốc so sánh cho H-a / L-a — L-b: P–R các cách lấy nháp RF-DETR vs GPT v2.3](figs/SC-20261103-22_LB_OFFLINE/lb_luoi.png)

<a id="sc-20261103-23"></a>
### SC-20261103-23 — Tổng kết phiên 17: 36 dòng tin Andy · QĐ 98–104 · EXP-019 / 020 / 021 DONE · RPT-013 v1.4 · RPT-014 v1.1 · RPT-015 v1.2 · chưa commit
Hình: [figs/SC-20261103-23_TONG_KET_PHIEN_17/](figs/SC-20261103-23_TONG_KET_PHIEN_17/)
**Kế hoạch:** [ALN-SES-20261103-17](../../sessions/2026-11/ALN-SES-20261103-17.md) · pipeline `dang_lam` bước 8 Gate 2 + ALN-152 (QĐ 104)
**Phiên:** tin #793–#849 (36 dòng) · **QĐ 7** (98 prompt mở · 99 khép bước 6 · 100 luật khép bước · 101 Gate 3 · 102 / 103 thử nghiệm A · 104 áp dụng RF-DETR ô dải) · duyệt: EXP-020, EXP-021 · tư vấn 0 · CA mới 0 · **commit 0** (chưa commit từ `71b547a`) · test 897 passed · check_docs 0 · API ≈ 0,12 USD · GPU ~40 phút.
**Cách đọc hai hình:** trái — RF-DETR học Hydro chạy thẳng LineVue (EXP-020) gần 0 so GPT; phải — RF-DETR học ~20 ảnh LineVue chuẩn Hydro (EXP-021) với cách lấy nháp mới tiến sát GPT v2.3 → bằng chứng cho QĐ 104.
**Chờ Andy:** chọn L-a / H-a / H-b · duyệt E2 / E3 · P0 D1–D4 · commit / push · đổi mật khẩu CVAT.

![EXP-020 — RF-DETR Hydro chạy thẳng LineVue](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp020_g3.png)
![EXP-021 — RF-DETR học nhãn LineVue chuẩn Hydro, các cách lấy nháp](figs/SC-20261103-23_TONG_KET_PHIEN_17/exp021_lb.png)

<a id="sc-20261103-22"></a>
### SC-20261103-22 — EXP-021 phân tích P thấp + L-b offline: cổng ảnh + IoMin-NMS đưa P 0,10 → 0,18, sát GPT v2.3 (phiên 17)
Hình: [figs/SC-20261103-22_LB_OFFLINE/](figs/SC-20261103-22_LB_OFFLINE/)
**Kế hoạch:** EXP-021 v1.3 §4b / §4c · RPT-015 v1.2 §3b / §3c · ALN-152 (cách lấy nháp mặc định khi áp dụng QĐ 104)
**Làm gì:** Andy #848 → tách box sai RF-DETR top 10: cùng 14 vết đúng như GPT v2.3 nhưng 150 vs 65 box; ~55 % box sai do cách lấy nháp (40 trên ảnh sạch, 34 trùng vết), ~35 % trên nền; AUROC điểm 0,73. Andy #849 "L-b offline" → 15 biến thể khai trước + 4 bổ sung (ghi rõ), 0 USD.
**Kết quả (V0, lạc quan — chọn trên 15 ảnh kiểm):** cổng ảnh 0,3 + IoMin + top 10: **P 0,18 · R @ 0,3 0,35 · R tâm 0,60 · 6 box / ảnh · 0 box ảnh sạch** (GPT v2.3: 0,23 / 0,33 / 0,53 / 4,3 / 11). Nối box dọc sợi **hỏng** (Andy vẽ từng đoạn mảnh). Box nền còn lại → cần thêm nhãn.

![L-b — P–R các cách lấy nháp vs GPT v2.3](figs/SC-20261103-22_LB_OFFLINE/lb_luoi.png)
![Box sai đến từ đâu + điểm tin cậy](figs/SC-20261103-22_LB_OFFLINE/fp_phan_tich.png)

<a id="sc-20261103-21"></a>
### SC-20261103-21 — QĐ 104: áp dụng RF-DETR ô dải cáp vào AutoLine · ALN-RPT-015 báo cáo thử nghiệm A đủ hình (phiên 17)
Hình: [figs/SC-20261103-21_QD104_AP_DUNG_RFDETR/](figs/SC-20261103-21_QD104_AP_DUNG_RFDETR/)
**Kế hoạch:** [ALN-RPT-015](../../reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md) §6 · ALN-152 mới (bước 10, To Do, chờ nhãn) · ALN-141 cấu hình gốc = EXP-021 · lưu đồ EN bảng nguồn thêm dòng "Stage 2 detector (Dec. 104)" · [Nguồn QĐ 104](../../source/20261103_andy_aln_qd104_ap_dung_rfdetr_o_dai.md)
**Làm gì:** Andy #846 "xu hướng đã rõ sẽ áp dụng vào autoline" → báo cáo 4 hình (so GPT · recall theo số nháp · 4 ảnh · **lưới 15 ảnh kiểm**) + áp dụng: (1) detector chính thức Stage 2 · (2) gom nhãn + đường học ~50 / 100 / 170 ảnh · (3) nháp song song GPT từ ~50 ảnh (**đổi bộ FINAL — Andy xác nhận khi tới mốc**) · (4) lấy nháp theo điểm, thêm ảnh sạch + đa dạng dây.
**Nổi bật (V1 từ lưới 15 ảnh):** ảnh nhiều vết trúng tốt, box mảnh dọc sợi · ảnh sạch bị 10 nháp khi ép top 10 · dây khác (P18) box to → đều là triệu chứng thiếu dữ liệu.

![RPT-015 — recall theo số nháp mỗi ảnh](figs/SC-20261103-21_QD104_AP_DUNG_RFDETR/r_theo_so_nhap.png)
![RPT-015 — lưới 15 ảnh kiểm: xanh dương Andy · xanh lá GPT v2.2 · đỏ RF-DETR top 10](figs/SC-20261103-21_QD104_AP_DUNG_RFDETR/luoi_15_anh_kiem.jpg)

<a id="sc-20261103-20"></a>
### SC-20261103-20 — QĐ 103 · ALN-EXP-021 DONE (thử nghiệm A): RF-DETR ô dải học ~20 ảnh nhãn LineVue chuẩn Hydro → CÓ TÍN HIỆU HỌC (phiên 17)
Hình: [figs/SC-20261103-20_QD103_EXP021_THU_NGHIEM_A/](figs/SC-20261103-20_QD103_EXP021_THU_NGHIEM_A/)
**Kế hoạch:** bước 10 (thăm dò sớm) · ALN-147 Done · [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) · [Nguồn QĐ 103](../../source/20261103_andy_aln_qd103_duyet_chay_exp021.md)
**Làm gì:** Andy #845 "approve chạy" → code `a.py` (ô / NMS / coco viết lại theo LVL-EXP-056) → dữ liệu 5-fold theo video (75 ô) → thử khô (ô → gốc lệch 0 px) → fold 1 (8 vết, CHƯA RÕ) → fold 2–3 → **dừng ở 3 fold** (QĐ 102: đủ xu hướng). 0 USD, ~20 phút GPU.
**Kết quả (V0, fold 1–3: 15 ảnh / 43 vết):** top 10 / ảnh R ghép tâm **0,58** · R @ IoU 0,3 **0,33** · P 0,10 · vết < 20 px 3 / 9 — ≈ GPT v2.3 (0,53 / 0,33 / 0,23 / 4 / 9), gấp ~2,8 GPT v2.2 (0,21); ngưỡng cố định 0,35 model gần im lặng (R tâm 0,19). Box **mảnh dọc sợi** đúng kiểu Andy. → **công thức có hiệu quả trên dataset này, cần thêm nhãn** (P thấp, tin cậy thấp). **Chờ Andy:** ưu tiên gom nhãn (E2 / E3 / Stage 1) + đường học ~50 / 100 / 170 ảnh; cân nhắc RF-DETR làm nguồn nháp sớm (cần QĐ).

![EXP-021 — RF-DETR học ~20 ảnh vs GPT cùng ảnh](figs/SC-20261103-20_QD103_EXP021_THU_NGHIEM_A/a_so_gpt.png)
![EXP-021 — xanh dương Andy · đỏ RF-DETR top 10](figs/SC-20261103-20_QD103_EXP021_THU_NGHIEM_A/a_4_anh_top10.jpg)

<a id="sc-20261103-19"></a>
### SC-20261103-19 — QĐ 102: thử nghiệm A (ALN-EXP-021) chỉ cần xu hướng, không luật cắt chỉ số, pilot được làm train → README v0.2 (phiên 17)
Hình: [figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/)
**Kế hoạch:** [ALN-EXP-021 v0.2](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) · ALN-147 · [Nguồn QĐ 102](../../source/20261103_andy_aln_qd102_exp021_xu_huong.md)
**Làm gì:** Andy #842 → bỏ top 10 cố định / chỉ checkpoint cuối / chỉ ngưỡng cố định (báo đủ, số chọn trên tập kiểm ghi "lạc quan") · dừng khi thấy xu hướng (thử khô → fold 1 → 3 fold → 5 fold) · T1 chính, T0 chỉ khi mập mờ · giữ chia theo video. **Chờ Andy:** "chạy".

![Mốc GPT / RF-DETR Hydro trên 25 ảnh pilot — thử nghiệm A sẽ thêm cột RF-DETR học nhãn LineVue](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/moc_gpt_va_rfdetr_hydro.png)

<a id="sc-20261103-18"></a>
### SC-20261103-18 — Kế hoạch thử nghiệm sau LVL: ưu tiên Andy = thử nghiệm A (ALN-EXP-021 README v0.1) · thứ tự 10 việc · H1 / H2–H3 Hydro · Gate 4 N0 / N1 / N2 · D6 tuỳ chọn (phiên 17)
Hình: [figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/)
**Kế hoạch:** [ke_hoach_thu_nghiem_sau_LVL.md](../ke_hoach_thu_nghiem_sau_LVL.md) v0.1 PROPOSED · [ALN-EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) (bước 10, ALN-147) · RPT-014 §9 trỏ tới
**Làm gì:** Andy #840 → README đầy đủ cho thử nghiệm A (5-fold theo video trên pilot T11, 2 nhánh T0 / T1 ô 512 độ phân giải gốc, công thức chép LVL-EXP-056, checkpoint cuối, top 10, chấm hàm E1 + IoU 0,3 + diện tích, GPT E1 cùng ảnh đối chứng, 3 mức ghi trước) · kế hoạch các việc còn lại theo thứ tự (D3 → D1 FID-008 → D2 → D4 → Gate 2 → H1 → H2 / H3 → Gate 4 → D6).
**Chờ Andy:** QĐ "pilot làm train thăm dò" + duyệt README EXP-021 · duyệt thứ tự kế hoạch.

![Mốc hiện có trên 25 ảnh pilot — GPT vs RF-DETR Hydro (EXP-020); thử nghiệm A sẽ đặt RF-DETR học nhãn LineVue cạnh các cột này](figs/SC-20261103-18_KE_HOACH_THU_NGHIEM/moc_gpt_va_rfdetr_hydro.png)

<a id="sc-20261103-17"></a>
### SC-20261103-17 — Đổi kế hoạch: RPT-014 v1.1 — vì sao LVL đạt trên xước nhỏ · thử nghiệm A (công thức LVL trên nhãn chuẩn Hydro) · áp bài học cho Hydro · kế hoạch tổng P0–P5 · 5 việc mới ALN-147–151 (phiên 17)
Hình: [figs/SC-20261103-17_KE_HOACH_SAU_LVL/](figs/SC-20261103-17_KE_HOACH_SAU_LVL/)
**Kế hoạch:** [ALN-RPT-014 v1.1](../../reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) §6–§9 · backlog ALN-147 (bước 10) · 148 (bước 5) · 149 (bước 3) · 150 / 151 (bước 6) — **Waiting Andy** · ghi hướng vào ALN-051 / 053 / 133 / 141
**Làm gì:** Andy #837–#839 → (1) §6 năm nguyên nhân LVL đạt trên xước nhỏ: học thẳng nhãn LineVue + ô dải độ phân giải gốc (chính) · cùng miền / chung video · luật chạm · thêm nhãn · (2) §7 thử nghiệm A: RF-DETR R1-tile trên pilot T11 chuẩn Hydro, 5-fold theo video, ước rất thấp (~20 ảnh / fold), đường chính cần ~170 ảnh / ~560 vết · (3) §8 Hydro H1–H7 · (4) §9 P0 hồ sơ → P1 Gate 2 (+ P1' thử nghiệm A nếu QĐ) → P2 Stage 1 → P3 Hydro nền → P4 Gate 4 N0 / N1 / N2.
**Chờ Andy:** QĐ thử nghiệm A (pilot làm train thăm dò) · duyệt P0 (D1–D4) · D6 AnomalyCLIP.

![EXP-020 — model không học LineVue khoanh cả dải → lý do phải train trên nhãn LineVue](figs/SC-20261103-17_KE_HOACH_SAU_LVL/exp020_ly_do_can_train_linevue.jpg)

<a id="sc-20261103-16"></a>
### SC-20261103-16 — ALN-RPT-014: đọc toàn bộ 59 EXP + 41 RPT của LVL → 10 bài học áp dụng · 5 bẫy đo lường · danh sách không làm lại · 6 đề xuất D1–D6 (phiên 17)
Hình: [figs/SC-20261103-16_RPT014_BAI_HOC_LVL/](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/)
**Kế hoạch:** tham chiếu cho bước 3 / 5 / 6 / 7 / 8 / Stage 2 · [ALN-RPT-014](../../reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) (+ Word)
**Làm gì:** Andy #836 "đọc toàn bộ báo cáo thử nghiệm … cần áp dụng được gì" → trích §0 / §5 / §6 mọi README LVL + đọc sâu RPT-021 / 028 / 031 / 033 / 036 / 041. 0 USD, không chạy lại.
**Nổi bật (V1):** detector cuối phải train trên nhãn khách (Hydro ×9 so zero-shot) · box không point cho SAM 3 · tìm vùng trước gán lớp sau · module gọi tên không hơn danh sách cố định · cắt dải là bước khác biệt lớn nhất · Stage 2 LineVue: ô dải độ phân giải gốc + checkpoint cuối · nút thắt detector là xếp hạng · bản đồ bất thường bổ sung cho lỗi cấu trúc. 5 bẫy: thước vòng tròn · luật chạm thưởng box to · AUROC gộp đo lượt · chọn trên tập kiểm · "đạt quy trình ≠ đạt chất lượng".
**Chờ Andy:** D1 FID-008 · D2 danh sách lớp cố định trong pipeline v0 · D3 thêm 3 luật đo vào mẫu EXP · D4 metadata cỡ sợi · D5 FID-011 N0 / N1 / N2 · D6 (QĐ) AnomalyCLIP nguồn phụ.

![🔒 Bẫy B2 — luật chạm vs IoU (LVL-EXP-056, KHOÁ QĐ 92)](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/bay_b2_luat_cham_vs_iou_KHOA_QD92.png)
![LVL-EXP-010 — Hydro: train trên nhãn ≫ zero-shot](figs/SC-20261103-16_RPT014_BAI_HOC_LVL/lvl010_hydro_train_vs_zeroshot.png)

<a id="sc-20261103-15"></a>
### SC-20261103-15 — QĐ 101 · ALN-EXP-020 DONE (Gate 3): RF-DETR Hydro 7 lớp trên LineVue — KHÔNG TÍN HIỆU kể cả khi xoay + chuẩn hoá cỡ sợi (phiên 17)
Hình: [figs/SC-20261103-15_QD101_GATE3_RFDETR/](figs/SC-20261103-15_QD101_GATE3_RFDETR/)
**Kế hoạch:** bước 6 nhánh "3 alt" · ALN-139 Done · [EXP-020](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/README.md) · [Nguồn QĐ 101](../../source/20261103_andy_aln_qd101_duyet_exp020_gate3.md)
**Làm gì**
- Andy #831 "tập trung vào thử model" · #832 "duyệ" → chép checkpoint LVL-EXP-010 `box_s0` (sha `1465e0c2…`, SO_KE_THUA) · EXP-020 v1.0 APPROVED → thử khô 2 ảnh (quy ngược 0,0 px) → 25 ảnh × R0 khung nguyên / R1 dải xoay 90° / R2 xoay + ×0,5 → chấm bằng thước + hàm chấm E1 (GPT tính lại khớp E1). 0 USD.
- Lệch kỹ thuật ghi thật: `class_id 7` (ô logit thừa) làm lượt đầu lỗi → giữ box nhãn `slot7_khong_lop`, chấm bỏ lớp; ở ngưỡng 0,35 không có box nào như vậy.
**Kết quả (V0):** R0 **20 / 20 box ngoài dải** (tái lập LVL-EXP-038) · R1 R tâm 0,09 · **R2 R tâm 0,07** (P 0,05 · R @ 0,5 0,01) vs GPT v2.2 0,18 → **KHÔNG TÍN HIỆU** (mức ghi trước). Model khoanh **cả đoạn cáp** (box TB ~340.000 px², gán deposit / spaced); chỉ welded P09 trúng. Thu ×0,5 không giúp hơn xoay ×1. **Hướng mới (chờ Andy):** Gate 4 ưu tiên khởi tạo COCO · detector LineVue phải học nhãn LineVue (Stage 1 → 2, ALN-145) · không đầu tư chuẩn hoá cho model Hydro zero-shot · đường chính bước 7 (FID-008) → bước 8. Lưu đồ EN + bảng nguồn · bảng kết quả v1.5 · RPT-013 v1.4 cập nhật.

![EXP-020 — P / R / R tâm: GPT vs RF-DETR R0 / R1 / R2](figs/SC-20261103-15_QD101_GATE3_RFDETR/g3_so_gpt.png)
![EXP-020 — 6 ảnh: xanh dương Andy · xanh lá GPT v2.2 · đỏ RF-DETR R2](figs/SC-20261103-15_QD101_GATE3_RFDETR/g3_6_anh_r2.jpg)

<a id="sc-20261103-14"></a>
### SC-20261103-14 — Model nền RF-DETR Hydro: đã train từ trước (LVL-EXP-010) — không train lại · lưu đồ EN + bảng nguồn / link mọi ô · báo cáo gắn link (phiên 17)
Hình: [figs/SC-20261103-14_RFDETR_HYDRO_LINK/](figs/SC-20261103-14_RFDETR_HYDRO_LINK/)
**Kế hoạch:** ô "TRAIN model nền RF-DETR" + "3 phụ" (Gate 3, ALN-139 → To Do) · QĐ 100 · [RPT-013 v1.3 ★ điểm 5](../../reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md)
**Làm gì**
- Andy #820 "phần này trước kia đã train" → đọc [LVL-EXP-010](../../../../../LineVue_Label/experiments/LVL-EXP-010_20261013_STAGE2_TRAIN_AUTOLABEL_RECIPE/README.md) (V3): RF-DETR Small 7 lớp, COCO init, Hydro TRAIN v3 3.296 khung, 3 seed → gold LVL 289 khung @ IoU 0,3 F1 có lớp **0,641–0,655** · không lớp 0,70 · spaced 0,83 · long scratch 0,18 · bent 0,00; checkpoint `D:\LineVue_Label\runs\LVL-EXP-010\full\box_s0–s2` còn trên đĩa; nhãn Hydro → **không** thuộc khoá QĐ 92.
- Andy #821 → [lưu đồ EN](../../BO_CHOT/luu_do_stage_0_1_2_en.html) (+ png): ô TRAIN RF-DETR → DONE (LVL-EXP-010) + số; ô 3 phụ → "dùng thẳng thất bại (LVL-EXP-038) → đo lại có cắt dải + chuẩn hoá cỡ sợi"; **bảng "Sources & links" 11 dòng** (trạng thái · kết quả cuối · link hồ sơ / dữ liệu / checkpoint cho mọi ô). Lưu đồ VN **không** cập nhật lần này (Andy). RPT-013 v1.3 + docx · bảng kết quả v1.4 + docx: link LVL-EXP-010.
**Kết quả:** Gate 3 không cần train 4,6 giờ. **Chờ Andy:** duyệt chép checkpoint `box_s0` (127 MB) + SO_KE_THUA → README Gate 3.

![Lưu đồ EN — bảng Sources & links](figs/SC-20261103-14_RFDETR_HYDRO_LINK/en_sources_links.png)
![LVL-EXP-010 — RF-DETR Hydro theo lớp](figs/SC-20261103-14_RFDETR_HYDRO_LINK/lvl010_theo_lop.png)

<a id="sc-20261103-13"></a>
### SC-20261103-13 — QĐ 100: luật khép bước (chốt báo cáo + kết quả cuối · không đạt → hướng mới · rồi sang bước sau) · lưu đồ FINAL cập nhật bước 6 KHÉP → Gate 2 (phiên 17)
Hình: [figs/SC-20261103-13_QD100_KHEP_BUOC/](figs/SC-20261103-13_QD100_KHEP_BUOC/)
**Kế hoạch:** bước 6 KHÉP → bước 8 / Gate 2 · ALN-144 / 145 / 146 mới (Waiting Andy) · [Nguồn QĐ 100](../../source/20261103_andy_aln_qd100_khep_buoc_chot_bao_cao.md)
**Làm gì**
- Andy #813 hỏi lưu đồ đã cập nhật chưa → **chưa**: lưu đồ FINAL còn "ĐANG CHUẨN BỊ" ở bước 6 sau QĐ 99 (Claude sót luật 8 RPT-012).
- Andy #814 → **QĐ 100** → AIMS §14.0 **L9 Khép bước**. Áp ngay: [lưu đồ FINAL](../../BO_CHOT/luu_do_stage_0_1_2.html) + [bản EN](../../BO_CHOT/luu_do_stage_0_1_2_en.html) + png — bước 6 và 2 ô E1 → **XONG** + số cuối (LV v2.2 ×1 P 0,42 · R 0,10 · D6 INCONCLUSIVE · Hydro R 0,30 · spaced 7 / 122 · E1 4,74 USD) + **hướng mới** (dừng sửa prompt · vết mảnh / spaced → detector · chọn nháp bằng giờ E3); bước 8 + ô E2 / E3 → ĐANG CHUẨN BỊ.
- Backlog: ALN-144 thước E2 / E3 (IoU 0,5 + ghép tâm phụ, chốt trước khi đo) · ALN-145 spaced / vết mảnh → detector · ALN-146 đốm đen. `pipeline_map` thiếu / sẽ làm cập nhật.
**Kết quả:** bước 6 = MỘT PHẦN (không đạt làm nháp đủ) — đã có báo cáo cuối (RPT-013 v1.2) + hướng mới. **Chờ Andy:** duyệt danh sách E2 / E3 (ALN-135) · QĐ ALN-144 / 145 / 146.

![Lưu đồ FINAL — bước 6 KHÉP, Gate 2 đang chuẩn bị](figs/SC-20261103-13_QD100_KHEP_BUOC/luu_do_buoc6_khep.png)

<a id="sc-20261103-12"></a>
### SC-20261103-12 — QĐ 99: khép bước 6 (VLM tìm vết = E1) — ALN-EXP-019 DONE · ALN-RPT-013 v1.0 DONE · chuyển Gate 2 (E2 / E3) (phiên 17)
Hình: [figs/SC-20261103-10_QD98_PROMPT_MO/](figs/SC-20261103-10_QD98_PROMPT_MO/) · [figs/SC-20261103-09_RA_SOAT_GPT_QWEN/](figs/SC-20261103-09_RA_SOAT_GPT_QWEN/)
**Kế hoạch:** bước 6 → Gate 2 (bước 8) · ALN-132 / ALN-142 Done → ALN-135 · [RPT-013 v1.0](../../reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md)
**Làm gì**
- Andy #800: kết luận "GPT chỉ detect vết lớn, prompt hạn chế, RF-DETR bù" đã có ở LVL (EXP-038 / 056, LVL-RPT-033 — số LineVue KHOÁ QĐ 92). Hydro (không khoá) cùng chiều: G-579 IoU 0,5 GPT-6 Astra R 0,54 vs RF-DETR 7 lớp 0,67 (spaced 0,15 vs 0,63).
- Andy #801 → **QĐ 99** [Nguồn](../../source/20261103_andy_aln_qd99_khep_buoc6_e1.md): EXP-019 DONE (§5 kết luận cuối) · RPT-013 v1.0 DONE (phần "KHÉP BƯỚC 6") · không làm prompt v2.4 · bảng kết quả v1.3 (N14) · CLAUDE.md + pipeline `dang_lam` → Gate 2.
**Kết quả:** bước 6 đóng. E1 ≈ 4,74 USD. Việc kế: ALN-135 chuẩn bị E2 / E3 (tập ảnh LineVue mới chưa xem + script bấm giờ) → Andy duyệt.

![Hydro spaced strand — GPT không khoanh](figs/SC-20261103-09_RA_SOAT_GPT_QWEN/h20_spaced_4_khung.jpg)

<a id="sc-20261103-11"></a>
### SC-20261103-11 — RPT-013 v0.6: bài học E1 — prompt không phải đòn bẩy chính; GPT zero-shot = nháp một phần; chọn prompt bằng giờ công (đề xuất bỏ v2.4, sang E2 / E3) (phiên 17)
Hình: [figs/SC-20261103-10_QD98_PROMPT_MO/](figs/SC-20261103-10_QD98_PROMPT_MO/)
**Kế hoạch:** bước 6 · ALN-132 / ALN-142 / ALN-135 · [RPT-013 v0.6 §6c, §7d](../../reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md)
**Làm gì**
- Andy #798–#799: hỏi ý nghĩa bài học → viết vào báo cáo kèm hình. §4d prompt mở · §6c 5 bài học · §7d kế hoạch · đính chính nhận định cũ "R thấp phần lớn do prompt".
**Kết quả:** đề xuất chờ Andy — khoá E1 · không làm v2.4 · E2 / E3 bấm giờ (vẽ tay vs sửa nháp v2.2 / v2.3) trên lô LineVue mới · spaced strand + vết mảnh → detector (cần QĐ).

![3 prompt — vết < 20 px chỉ v2.3 bắt được, kèm nhiều box sai](figs/SC-20261103-10_QD98_PROMPT_MO/lv_3_prompt.png)

<a id="sc-20261103-10"></a>
### SC-20261103-10 — QĐ 98: E1 khám phá prompt MỞ kiểu LVL-EXP-037 trên 25 ảnh LineVue (×1): P 0,32 · R 0,15 — nằm giữa v2.2 và v2.3 (phiên 17)
Hình: [figs/SC-20261103-10_QD98_PROMPT_MO/](figs/SC-20261103-10_QD98_PROMPT_MO/)
**Kế hoạch:** bước 6 · ALN-132 / ALN-142 · [EXP-019 §4.4](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md)
**Làm gì**
- Andy #795–#797 ("prompt mở kiểu EXP-037 làm gì" · "trên data nào" · "ok") → **QĐ 98**: prompt `prompt_mo.txt` sha `a1f3be07…`, pilot T11 25 ảnh, dải ×1, 25 lượt, thước b3, nhãn KHÁM PHÁ. [Nguồn](../../source/20261103_andy_aln_qd98_kham_pha_prompt_mo.md)
- `e1.py`: nhánh khám phá khai `zoom` / `on_dinh` riêng; chấm lại v2.3 bằng code mới → tệp trùng từng byte. 0,12 USD (tổng E1 ≈ 4,74 / trần 7).
**Kết quả:** v2.2 P 0,42 R 0,10 · **mở P 0,32 R 0,15** · v2.3 P 0,20 R 0,26; vết < 20 px: 0 / 18 · 0 / 18 · 4 / 18. Bỏ câu cấm không đủ — GPT mặc định không coi xước mảnh là lỗi; muốn recall phải dặn rõ, đổi lại FP. KTC chồng nhau → không có prompt "thắng" trên 25 ảnh đã xem.

![3 prompt cùng 25 ảnh](figs/SC-20261103-10_QD98_PROMPT_MO/lv_3_prompt.png)

<a id="sc-20261103-09"></a>
### SC-20261103-09 — Rà soát GPT / Qwen / prompt các lần chạy trước (0 USD): Hydro cùng 31 khung prompt cũ R 0,43 vs v2.2 0,36 · spaced strand ≤ 0,15 mọi VLM (phiên 17)
Hình: [figs/SC-20261103-09_RA_SOAT_GPT_QWEN/](figs/SC-20261103-09_RA_SOAT_GPT_QWEN/)
**Kế hoạch:** bước 6 · ALN-142 · [RPT-013 v0.5 Phụ lục A](../../reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/PHU_LUC_A_RA_SOAT_GPT_QWEN_PROMPT.md)
**Làm gì**
- Andy #794: tách đánh giá GPT Hydro / LineVue / GPT vs Qwen theo prompt. Chấm lại dự đoán đã lưu (LVL-EXP-001 / 037, CAL-EXP-051, E1) — không gọi API.
- Cùng 31 khung (G-579 ∩ E1), cùng thước IoU 0,5: GPT-6 Astra prompt cũ P 0,77 R 0,43 · E1 v2.2 P 0,53 R 0,36; spaced 1 / 15 vs 0 / 15.
**Kết quả:** E1 Hydro thấp hơn số cũ chủ yếu do **bộ khung** (G-579 = 441 box / 29 lỗi vật lý) + **spaced strand khó** (GPT 0–0,15, Qwen ≤ 0,08, SAM 3 trần 0,29, RF-DETR train 0,63–0,83). GPT > Qwen mọi phép so cùng tập. Số LineVue v1.5 cũ: KHOÁ QĐ 92 (chỉ liệt kê).

![4 khung H20 spaced — GPT không khoanh](figs/SC-20261103-09_RA_SOAT_GPT_QWEN/h20_spaced_4_khung.jpg)

<a id="sc-20261103-08"></a>
### SC-20261103-08 — CA-025: chạy lại GPT trên Hydro (516 lượt, 3,65 USD) khi bộ FINAL đã có số GPT-6.1 Sol Hydro (phiên 16)
Hình: [figs/SC-20261103-06_E1_HY/](figs/SC-20261103-06_E1_HY/)
**Kế hoạch:** bước 6 · ALN-132 / ALN-142
**Làm gì**
- Andy #793: "trước đây đã từng test gpt hydro vậy đây cần chạy lại nữa cho tốn tiền vô duyên". Bảng kết quả dòng 45 / C9: CAL-EXP-055 F1 77,7 · H20 P 0,92 R 0,55.
- Giá trị mới thật của E1-HY chỉ là phát hiện prompt chặn spaced strand — kiểm được bằng ~30–50 khung.
**Kết quả:** CA-025 mở; rút Hydro 226 khỏi phương án v2.4; luật mới: tra bảng kết quả + ghi chi phí / lợi ích trước mọi lượt API.

![E1-HY — phần thông tin mới chỉ là spaced strand 7 / 122](figs/SC-20261103-06_E1_HY/hy_chan_doan.png)

<a id="sc-20261103-07"></a>
### SC-20261103-07 — Tổng kết phiên 16: 44 tin · QĐ 94–97 · CA-024 · E1 chạy xong 3 phần · RPT-013 v0.4 · test 885 (phiên 16)
Hình: [figs/SC-20261103-07_TONG_KET_PHIEN_16/](figs/SC-20261103-07_TONG_KET_PHIEN_16/)
**Kế hoạch:** bước 6 · Gate 1 · ALN-132 → tiếp ALN-142 / ALN-143
**Làm gì**
- Biên bản [ALN-SES-20261103-16](../../sessions/2026-11/ALN-SES-20261103-16.md) (tin #732–#791).
- README E1 → tư vấn CONS-041 (GPT 6 lượt + Copilot) → CONS-042 → **QĐ 94** D6 4 trạng thái · **QĐ 95** README v1.0 · **QĐ 96** README v1.1 + prompt v2.1 / v2.2 · **QĐ 97** khám phá v2.3.
- **CA-024** CVAT bỏ góc xoay → sửa + khoá nhãn b3. Dải cáp Qwen + SAM 3 (LV lề 16, Hydro lề 32).
- E1: LV v2.2 P 0,42 · R 0,10 (D6 ×1 INCONCLUSIVE) · Hydro v2.2 P 0,42 · R 0,30 · LV v2.3 (khám phá) P 0,20 · R 0,26 · ≈ 4,63 USD. Key API mới (`D:\AutoLine\.env`).
- [ALN-RPT-013 v0.4](../../reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md): tổng hợp tư vấn, từng box, xung đột prompt ↔ taxonomy, lịch sử prompt, kế hoạch 8 bước. Test 885 passed. **Chưa commit.**
**Kết quả:** phiên sau — Andy duyệt prompt v2.4 + chọn khám phá / lô mới (ALN-142); khoá E1; CA-024 hậu quả (ALN-143).

![Tóm tắt E1: P / R ba phần](figs/SC-20261103-07_TONG_KET_PHIEN_16/r_theo_lop_va_co.png)

<a id="sc-20261103-06"></a>
### SC-20261103-06 — E1-HY xong (chẩn đoán, prompt v2.2): P 0,42 · R 0,30 · R tâm 0,51 — spaced strand 7 / 122 (prompt chặn "gaps between strands") (phiên 16)
Hình: [figs/SC-20261103-06_E1_HY/](figs/SC-20261103-06_E1_HY/)
**Kế hoạch:** bước 6 · Gate 1 · ALN-132 (E1) · ALN-EXP-019 §4.2
**Làm gì**
- 516 / 516 lượt (192 key cũ + 324 key mới), `gpt-6.1-sol`, 3,65 USD. 226 khung / 389 vết chuyên gia / 114 cụm + 32 khung sạch.
- ×1: TP 118 · FP 164 · FN 271 → **P 0,418 (0,332–0,515) · R 0,303 (0,253–0,362)**; khung sạch 0,28 box sai / khung. Welded 28 / 33 · deposit 34 / 57 · spaced strand **7 / 122**.
**Kết quả:** tốt hơn LineVue cùng prompt (R 0,30 vs 0,10) nhưng không so trực tiếp làm kết luận; câu "gaps between strands" trong prompt nghi chặn spaced strand (V3). Tổng E1 đã dùng ≈ 4,6 USD (giá V2).

![E1-HY chẩn đoán](figs/SC-20261103-06_E1_HY/hy_chan_doan.png)

<a id="sc-20261103-05"></a>
### SC-20261103-05 — E1 khám phá prompt v2.3 (25 ảnh đã xem): R 0,10 → 0,26, P 0,42 → 0,20; R tâm 0,54 · đổi key API (phiên 16)
Hình: [figs/SC-20261103-05_E1_V23/](figs/SC-20261103-05_E1_V23/)
**Kế hoạch:** bước 6 · Gate 1 · ALN-132 (E1) · QĐ 97
**Làm gì**
- Key cũ (LineVue_Label) thuộc tổ chức OpenAI khác, hết tiền → Andy tạo `D:\AutoLine\.env` (git-ignore) trong tổ chức còn tiền; config E1 đổi `env_file`.
- v2.3 60 / 60 lượt, 0,58 USD. ×1: TP 21 · FP 83 · FN 61 → **P 0,202 · R 0,256**; R ghép tâm 0,537; box GPT / ảnh 4,28; long scratch 13 / 39 (v2.2: 3 / 39).
- Nhãn bắt buộc: **khám phá trên 25 ảnh đã xem — không phải phép đo độc lập, không thay D6**.
**Kết quả:** giả thuyết "prompt v2.2 chặn long scratch" được ủng hộ; đánh đổi R ↑ / P ↓; một nửa vết được đặt box đúng chỗ nhưng không khít. Hydro đang chạy tiếp.

![v2.2 vs v2.3](figs/SC-20261103-05_E1_V23/lv_v22_vs_v23.png)

<a id="sc-20261103-04"></a>
### SC-20261103-04 — QĐ 97: lượt khám phá prompt v2.3 (25 ảnh đã xem) · API OpenAI hết tiền giữa chừng — Hydro 192 / 516, v2.3 6 / 60 (phiên 16)
Hình: [figs/SC-20261103-04_QD97_HET_TIEN/](figs/SC-20261103-04_QD97_HET_TIEN/)
**Kế hoạch:** bước 6 · Gate 1 · ALN-132 (E1)
**Làm gì**
- Sau D6 ×1 INCONCLUSIVE, Andy chọn (b): **QĐ 97** — prompt v2.3 (xước dọc sợi kể cả hẹp phải báo; sha `cd98bbdb…`), chạy lại 60 lượt LV; **khoá nhãn: khám phá trên 25 ảnh đã xem, không phải phép đo độc lập / xác nhận**. [Nguồn](../../source/20261103_andy_aln_qd97_kham_pha_prompt_v23.md)
- Lỗi 429 "no credits remaining": Hydro (prompt v2.2, lượt chính) dừng ở **192 / 516** lượt hợp lệ · v2.3 dừng ở **6 / 60**. Tổng đã dùng ~1,66 USD (ước theo giá V2).
**Kết quả:** chưa có số Hydro / v2.3. Chờ Andy nạp tiền API → chạy tiếp (code bỏ qua lượt đã có, không gọi lại).

![Kết quả lượt chính v2.2 trước khi sửa prompt](figs/SC-20261103-04_QD97_HET_TIEN/lv_p_r_d6.png)

<a id="sc-20261103-03"></a>
### SC-20261103-03 — E1-LV xong: GPT tìm vùng P 0,42 · R 0,10 (×1) — D6 ×1 INCONCLUSIVE · ×2 DỪNG; nghi prompt chặn long scratch mảnh (phiên 16)
Hình: [figs/SC-20261103-03_E1_LV/](figs/SC-20261103-03_E1_LV/)
**Kế hoạch:** bước 6 · Gate 1 · ALN-132 (E1) · [ALN-EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) v1.1 §4.1
**Làm gì**
- Prompt v2.2 khoá (Andy #775: thêm nền đất / bê tông / rừng / khung đỡ). Dải cáp chạy lại (LV mask + lề 16; Hydro lề 32). Thử khô 6 / 6 · E1-LV 60 / 60 lượt, 0 lỗi, `gpt-6.1-sol`, 0,40 USD.
- ×1: TP 8 · FP 11 · FN 74 → **P 0,421 (0,143–0,643) · R 0,098 (0,025–0,196)** → D6 INCONCLUSIVE. ×2: P 0,250 · R 0,073 → D6 DỪNG. Chọn E3 = ×1 (chỉ ×1 không DỪNG).
- GPT trả 0,8 box / ảnh (11 / 25 ảnh 0 box); bắt vết lớn (deposit, welded), bỏ long scratch mảnh: R long scratch 3 / 39, cạnh < 20 px 0 / 18. Nghi prompt "do not report small or thin scratches" chặn đúng lớp đang chấm (V3).
**Kết quả:** Andy quyết sau INCONCLUSIVE. Hydro 516 lượt đang chạy (bắt buộc).

![E1-LV P / R + D6](figs/SC-20261103-03_E1_LV/lv_p_r_d6.png)
![25 ảnh ×1 — đỏ = GPT, xanh / trắng = Andy](figs/SC-20261103-03_E1_LV/lv_25_anh_x1.png)

<a id="sc-20261103-02"></a>
### SC-20261103-02 — QĐ 96: README E1 v1.1 + prompt GPT v2.1 theo chuẩn vết Hydro (sau CA-024) · LineVue 3–5 loại dây (phiên 16)
Hình: [figs/SC-20261103-02_QD96_PROMPT/](figs/SC-20261103-02_QD96_PROMPT/)
**Kế hoạch:** bước 6 · Gate 1 · ALN-132 (E1)
**Làm gì**
- Thước LV = khoá **b3** (task 49 có góc xoay, sha `91c6fae6…`); `defect_id` 10 / 10 cặp riêng trên b3.
- Khung dải: LV mask SAM 3 + lề 16 (Andy muốn sát mask; giữ lề vì sợi lòi / broken strand) · Hydro lề 32 (lề 0 / 16 / 32 cắt 51 / 15 / 1 box chuyên gia) · khung sạch Hydro 32.
- Andy: thước LV theo **chuẩn chuyên gia Hydro** — chỉ vết đáng kể; mốc, xước nhỏ, đổi màu, bóng, chấm đen không phải lỗi; LineVue có 3–5 loại dây (sợi tròn / sợi dẹt bản rộng).
- **QĐ 96** (Andy #772): README v1.1 APPROVED · prompt **v2.1** thay F05 (bỏ "faint or minor", loại trừ tường minh, nêu sợi tròn / dẹt) sha `a040fb35…`. [Nguồn](../../source/20261103_andy_aln_qd96_readme_e1_v11_prompt_v21.md)
**Kết quả:** chưa gọi GPT. Andy bổ sung (#773–#774): GPT hay báo nhầm trên nền đất, bê tông, khung đỡ, rừng bên dưới → đề xuất prompt v2.2.

![Dải cáp LV mask SAM 3 + lề 16, box Andy b3 đúng góc xoay](figs/SC-20261103-02_QD96_PROMPT/dai_cap_le16.png)

<a id="sc-20261103-01"></a>
### SC-20261103-01 — CA-024: xuất nhãn CVAT bỏ mất góc xoay box — thước E1 (vòng 1 b2) sai hình học ở box xoay · E1 dừng trước khi gọi GPT (phiên 16)
Hình: [figs/SC-20261103-01_CA024_BOX_XOAY/](figs/SC-20261103-01_CA024_BOX_XOAY/)
**Kế hoạch:** bước 6 · Gate 1 · ALN-132 (E1) — dừng ở bước dải cáp
**Làm gì**
- E1 bước `dai_cap`: 25 / 25 dải cáp (Qwen + SAM 3), 0 cờ. Ảnh kiểm lộ ra box ngang mảnh cắt qua cáp ở P10, P11 (+ P09, P12).
- Andy (#754–#757): "box đỏ này khg phải andy tìm" · ảnh CVAT task 49: Andy vẽ box **xoay xiên** dọc vết.
- Nguyên nhân (Claude): `scripts/cvat_t11.py` `doc_task` chỉ đọc `points`, bỏ `rotation` → box xoay lưu thành box chưa xoay. Ảnh hưởng: tệp khoá vòng 1 b1 / b2, 7 cặp `defect_id`, crop GPT M1 T11 (RPT-010).
- Sửa: `doc_task` đọc `rotation` → `bbox` = AABB bao + `rotation` + `obb`; test `test_box_xoay_doc_goc_rotation` đỏ trước → xanh.
**Kết quả:** chưa gọi GPT → chưa có số E1 nào bị nhiễm. Chờ Andy đăng nhập CVAT để xuất lại task 49 → bản khoá b3 → làm lại `defect_id` → README v1.1.

![6 box ngang mảnh — thực ra là box xoay mất góc](figs/SC-20261103-01_CA024_BOX_XOAY/box_ngang_6.png)

<a id="sc-20261102-27"></a>
### SC-20261102-27 — QĐ 95: duyệt README E1 (ALN-EXP-019 v1.0) — Gate 1 mở · hoà ×1 / ×2 → ×1 · `defect_id` 7 / 7 riêng (phiên 16)
Hình: [figs/SC-20261102-27_QD95_GATE1/](figs/SC-20261102-27_QD95_GATE1/)
**Kế hoạch:** bước 6 · Gate 1 mở · ALN-132 In Progress
**Làm gì**
- Andy #744 chốt: ×1 và ×2 không phân biệt được → E3 dùng **×1** (chi phí / độ trễ thấp; không phải kết luận ×1 bằng ×2; ×2 lợi rõ ở vết nhỏ → xem lại) — thay #742.
- `defect_id` (chỉ cho báo cáo phụ Defect Coverage): Andy đánh dấu mù 7 cặp box ứng viên → **7 / 7 hai vết riêng** (đoạn ngắt giữa → riêng; vết xiên, box vuông trục nên box vết to "bao" box vết nhỏ) → 82 box = 82 vết.
- **QĐ 95** (Andy #752): [ALN-EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) **v1.0 APPROVED**; prompt khoá sha `041a0aba…`; CONS-041 DONE. [Nguồn](../../source/20261102_andy_aln_qd95_duyet_readme_e1.md)
**Kết quả:** Gate 1 mở — chạy E1 trong trần 7 USD; E2 / E3 chờ D6. Chưa chạy EXP.

![7 cặp box Andy đã đánh dấu riêng](figs/SC-20261102-27_QD95_GATE1/bay_cap_defect_id.png)

<a id="sc-20261102-26"></a>
### SC-20261102-26 — QĐ 94: cổng dừng D6 của E1 = 4 trạng thái (IoU 0,5 + KTC theo video) · CONS-041 → CONS-042 · README E1 v0.2 (phiên 16)
Hình: [figs/SC-20261102-26_QD94_D6/](figs/SC-20261102-26_QD94_D6/)
**Kế hoạch:** bước 6 · Gate 1 · ALN-132
**Làm gì**
- README E1 = [ALN-EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) v0.1 → phiếu tư vấn [ALN-CONS-041](../../consultations/ALN-CONS-041_20261102_CONSULTATION_REQUEST_E1_GPT_TIM_VUNG.md) (Andy thêm 4 mối lo: 25 ảnh chỉ pilot · Hydro bắt buộc · "có tìm được vùng không" · FP / ảnh).
- GPT trả lời 4 lượt; Claude phản biện (đếm lượt, số nhóm Hydro, bootstrap theo cụm, toạ độ, TIẾP AND) → GPT rút AND, chọn bảng 4 trạng thái → [CONS-042](../../consultations/ALN-CONS-042_20261102_CONSULTATION_REPORT_TONG_HOP_E1_GPT_TIM_VUNG.md).
- **QĐ 94** (Andy "ok"): D6 = DỪNG / TIẾP / TIẾP — CẢNH BÁO / INCONCLUSIVE trên IoU 0,5 + KTC 95 % theo video; ghép tâm chỉ chẩn đoán; toạ độ 0–1000. [Nguồn](../../source/20261102_andy_aln_qd94_d6_bon_trang_thai_e1.md). Sửa D6 QĐ 91 + X2 QĐ 93 → CONS-040 v1.1 · lưu đồ FINAL (VN + EN, PNG sinh lại) · bảng kết quả · CLAUDE.md.
- README E1 v0.2: 3 câu hỏi · `defect_hit_rate` / `FP / ảnh` · `defect_id` (7 cặp box ứng viên) · dải cáp chạy lại 25 ảnh.
**Kết quả:** chưa chạy EXP. Chờ Andy: duyệt README v0.2 + ×1 / ×2 khi hoà + `defect_id`.

![Lưu đồ FINAL — dòng D6 mới](figs/SC-20261102-26_QD94_D6/d6_luu_do.png)

<a id="sc-20261102-25"></a>
### SC-20261102-25 — Tổng kết phiên 15: 22 tin · QĐ 92, 93 · CONS-040 FINAL · bộ chốt BO_CHOT · bản tiếng Anh · test 859
Hình: [figs/SC-20261102-25_TONG_KET_PHIEN_15/](figs/SC-20261102-25_TONG_KET_PHIEN_15/)
**Kế hoạch:** bước 6 · Gate 0 xong → Gate 1 (ALN-132)
**Làm gì**
- Biên bản [ALN-SES-20261102-15](../../sessions/2026-11/ALN-SES-20261102-15.md) (tin #710–#731).
- Tư vấn: CONS-039 → Claude / Copilot / GPT (2 vòng) → [CONS-040 v1.0](../../BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) APPROVED.
- QĐ 92 khoá nhãn LineVue v1.5 · QĐ 93 bộ chốt [BO_CHOT](../../BO_CHOT/README.md) + SRS v3.6 / kiến trúc v1.3 / AIMS v2.19 / CLAUDE.md.
- Lưu đồ Stage 0 / 1 / 2 + bảng kết quả: bản tiếng Việt + bản tiếng Anh (gửi James / khách).
- Commit `998fe66`, `473d3a0`; test 859 passed.
**Kết quả:** phiên sau bắt đầu ở Gate 1 — README E1 (Andy duyệt rồi mới chạy).

![Lưu đồ bản tiếng Anh](figs/SC-20261102-25_TONG_KET_PHIEN_15/luu_do_en.png)

<a id="sc-20261102-24"></a>
### SC-20261102-24 — QĐ 93: BỘ FINAL (lưu đồ · CONS-040 v1.0 sửa CONS-028 · bảng kết quả · RPT-012 mục lục) + cập nhật ISO + máy nhắc bắt buộc (phiên 15)
Hình: [figs/SC-20261102-24_QD93_BO_CHOT/](figs/SC-20261102-24_QD93_BO_CHOT/)
**Kế hoạch:** bước 6 · Gate 0 xong → Gate 1 (ALN-132 README E1) · ALN-138 Done
**Làm gì**
- Andy #724: "theo ISO khi dự án thay đổi lớn phải cập nhật lại … claude.md phải lưu và bắt buộc hệ thống phải duy trì nhắc nhở không đi sai" · #725: "trình lại bản cuối và ghi vào đúng ISO". Andy chọn: duyệt CONS-040 toàn bộ theo đề xuất · X8 duyệt cả mask · RPT-012 thành mục lục. [Nguồn](../../source/20261102_andy_aln_qd93_duyet_bo_final.md)
- [ALN-CONS-040](../../BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) v1.0 APPROVED: A1–A19 (sửa theo GPT vòng 2) · X1 bỏ · X2 IoU 0,5 + ghép tâm · X3 diagnostic · X4 pilot chỉ E1 · X5 hai cổng · X6 (c) · X7 tách licence · X8 duyệt cả mask · X9 khách xác nhận hồ sơ lớp · X10 model 4 tầng định hướng · §4.3 dòng CONS-028 đã sửa · Gate 0–5.
- ALN-CONS-028 v1.3: dấu "đã sửa bởi CONS-040" — **bỏ detector-first**. [ALN-RPT-012](../../BO_CHOT/README.md) v1.0 = mục lục bộ FINAL. Lưu đồ FINAL có số ô slide James + model từng ô. Bảng kết quả v1.2.
- ISO: SRS v3.6 · SOFTWARE_ARCHITECTURE v1.3 · AIMS v2.19 (thẻ nhắc + dòng nhắc trỏ bộ FINAL) · CLAUDE.md mục BỘ FINAL. Máy giữ: `configs/bo_chot.yaml` + `tests/test_bo_chot.py`.
**Kết quả:** bộ FINAL là luật hiện hành; việc kế = Gate 1 README E1 (Andy duyệt rồi mới chạy). Chưa chạy EXP.

![Lưu đồ FINAL Stage 0 / 1 / 2](figs/SC-20261102-24_QD93_BO_CHOT/luu_do_chot.png)

<a id="sc-20261102-23"></a>
### SC-20261102-23 — QĐ 92: KHOÁ nhãn + số LineVue v1.5 của LVL (không xoá) · máy kiểm chặn trích dẫn (phiên 15)
Hình: [figs/SC-20261102-23_QD92_KHOA_V15/](figs/SC-20261102-23_QD92_KHOA_V15/)
**Kế hoạch:** bước 6 · QĐ 91 giữ nguyên · ALN-138
**Làm gì**
- Andy #719: "chấm đen nhỏ khi andy tạo ra vẽ box cho linevue không phù hợp cả kỹ thuật và match với hydro" · #720: khoá phần test của Andy trên LineVue. Andy chọn: **chỉ nhãn v1.5 LVL**, **khoá, không xoá**. [Nguồn](../../source/20261102_andy_aln_qd92_khoa_nhan_linevue_v15.md)
- Danh sách khoá `configs/cam_dung.yaml`; máy kiểm `check_docs.cam_dung_vi_pham()` + `tests/test_cam_dung.py` (canary).
- Bỏ số v1.5 khỏi lập luận: CONS-040 v0.2 · ALN-RPT-012 v0.2 · bảng kết quả Phần I (Phần II giữ lịch sử, có dấu khoá). Checkpoint baseline A ghi cờ khoá trong `data_sources.yaml`.
- Nhắc: CLAUDE.md điều 4 · dòng nhắc đầu tin (AIMS §8.1) · bộ nhớ Claude.
**Kết quả:** trên LineVue **chưa có số tìm vết hợp lệ nào** — E1 (pilot T11 25 ảnh) là phép đo đầu tiên. Đề xuất X1 (đánh dấu chấm đen trước E1) lệch QĐ 83 → Claude đề xuất bỏ, chờ Andy.

![Phần bị khoá và phần dùng được](figs/SC-20261102-23_QD92_KHOA_V15/khoa_va_dung_duoc.png)

<a id="sc-20261102-22"></a>
### SC-20261102-22 — Tư vấn CONS-039 có trả lời (Claude · Copilot · GPT) → tổng hợp CONS-040 trình Andy: 19 điểm thống nhất · 10 điểm chờ chọn (phiên 15)
Hình: [figs/SC-20261102-22_CONS040/](figs/SC-20261102-22_CONS040/)
**Kế hoạch:** bước 6 · ALN-138 · QĐ 91 giữ nguyên
**Làm gì**
- Phiếu [ALN-CONS-039](../../consultations/ALN-CONS-039_20261102_CONSULTATION_REQUEST_LUU_DO_VA_DU_LIEU_THEO_STAGE.md) v0.3: pipeline 12 bước + F01–F32 + bộ lớp 3 tầng + Phụ lục A (23 lượt train) / B (16 lượt zero-shot).
- [Bảng kết quả](../../BO_CHOT/bang_ket_qua_thi_nghiem.md) v1.1 §I.5: cấu hình + kết quả chi tiết từng lượt train.
- Trả lời: Claude (không độc lập) · Copilot 2 lượt (rõ 4 / 11 câu) · GPT (11 / 11, tốt nhất). Grok chưa gửi.
- Tổng hợp [ALN-CONS-040](../../BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) v0.1 DRAFT.
**Kết quả:**
- Thống nhất: GPT zero-shot cold start · SAM 3 chỉ hình học · RF-DETR Hydro chỉ là ứng viên (F03 hiểu lại) · Stage 2 học nhãn khách, không gộp Hydro mặc định · Hydro = gold nghiên cứu duy nhất · J18 hai cổng · giữ bộ lớp 3 tầng.
- Chờ Andy chọn X1–X10; **X1 (`not_defect`) + X2 (ngưỡng dừng D6) chặn E1**.
- Chưa chạy EXP; chưa commit.

![Mức trả lời 11 câu hỏi theo nguồn](figs/SC-20261102-22_CONS040/do_phu_cau_hoi.png)

<a id="sc-20261102-21"></a>
### SC-20261102-21 — Tổng kết phiên 14: 19 tin · QĐ 91 · kim chỉ nam DRAFT · bảng kết quả 3 dự án · test 849
Hình: dùng lại [figs/SC-20261102-19_KE_HOACH_E1_E3/](figs/SC-20261102-19_KE_HOACH_E1_E3/)
**Kế hoạch:** Quản lý phiên 14 · bước 6 · EV (E1–E3) · ALN-132…137
**Làm gì**
- Biên bản [ALN-SES-20261102-14](../../sessions/2026-11/ALN-SES-20261102-14.md) (tin #687–#705).
- Kiểm toán theo đề bài gốc → **QĐ 91** (E1–E3, E3 chỉ đo nháp GPT).
- [ALN-RPT-012 kim chỉ nam](../../BO_CHOT/README.md) v0.1 DRAFT.
- [Bảng kết quả 3 dự án](../../BO_CHOT/bang_ket_qua_thi_nghiem.md) v1.0: ~25 model; khuyến nghị bố trí model (chờ Andy).
- **Đính chính số liệu:**
  - RF-DETR học trên LineVue R 0,52 là luật chạm lỏng; theo IoU 0,3 chỉ 0,12–0,32.
  - GPT đã đo trên GT3 độc lập: R 0,16 · P 0,80.
  - Trên Hydro, GPT-6 zero-shot 72,1 = RF-DETR 44 box / lớp.
- Chưa chạy EXP; chưa commit.
**Kết quả:** phiên sau Andy duyệt kim chỉ nam; Claude viết README E1 (ALN-132) + tập E2 / E3 (ALN-135).

![Nguồn nháp zero-shot trên LineVue](figs/SC-20261102-19_KE_HOACH_E1_E3/nguon_nhap_linevue.png)
*Cách đọc:* số LVL trên thước GT1 (lạc quan cho GPT). Trên GT3 độc lập GPT chỉ R 0,16 → E1 đo lại trên 25 ảnh pilot.

<a id="sc-20261102-20"></a>
### SC-20261102-20 — QĐ 91: Andy duyệt kế hoạch E1–E3 v0.2 theo đánh giá GPT — chuẩn bị, chưa chạy (phiên 14)
Hình: dùng lại [figs/SC-20261102-19_KE_HOACH_E1_E3/](figs/SC-20261102-19_KE_HOACH_E1_E3/)
**Kế hoạch:** Bước 6 · EV · ALN-134 (Done) → ALN-132 ∥ ALN-135 → ALN-031 → ALN-133 → ALN-071 · ALN-136 song song
**Làm gì**
- GPT đánh giá kế hoạch v0.1 ([gpt_audit.md](../gpt_audit.md) dòng 1466–1567): **đồng ý có điều kiện**, chưa duyệt chạy. Andy #697 duyệt → **[QĐ 91](../../source/20261102_andy_aln_qd91_duyet_ke_hoach_e1_e3.md)**.
- Các quyết định đã chốt:
  - **D1 (i):** E3 chỉ GPT draft; RF-DETR chưa vào E3 (không loại khỏi kiến trúc) → ALN-071 gỡ chặn ALN-051 / 121.
  - **D4 (b):** dải cáp 12 ảnh còn thiếu bằng Qwen + SAM 3, cùng cấu hình LVL.
  - **D5:** trần 10 USD. **D6:** ngưỡng dừng pilot. **D7:** script bấm giờ. **D8:** nháp có lớp gợi ý M1.
  - **D10:** E3 ~20 ảnh, ≥ 8 video; loại 50 ảnh Gold LVL. **D12:** chuẩn hoá hồ sơ, giữ lịch sử (ALN-136).
- Điểm chỉnh đưa vào [kế hoạch v0.2](../ke_hoach_E1_E3.md):
  - ignore hình học cho `bat_dinh`;
  - Hydro đã xem / chưa xem **cấp khung**, khung hỗn hợp báo riêng — Hydro chỉ là bằng chứng chẩn đoán;
  - bootstrap R theo **cụm video**;
  - E3 ghi riêng 6 loại thao tác.
**Kết quả:**
- Chưa chạy thí nghiệm. D9 chờ số E2, D11 chờ số E1–E3.
- Việc kế: README E1 + danh sách ảnh trình Andy duyệt.

![Nguồn nháp zero-shot trên LineVue](figs/SC-20261102-19_KE_HOACH_E1_E3/nguon_nhap_linevue.png)
*Cách đọc (hình dùng lại SC-19):* GPT cắt dải ×2 là nguồn zero-shot tốt nhất đã đo trên LineVue (F1 0,44, số LVL, nhãn Andy) → E1 đo lại trên thước hiện hành trước khi quyết bật GPT draft.

<a id="sc-20261102-19"></a>
### SC-20261102-19 — Phiên 14: kiểm toán theo đề bài gốc · Andy bác kế hoạch EXP-018 · kế hoạch mới E1–E3 vào pipeline.html · test 849
Hình: [figs/SC-20261102-19_KE_HOACH_E1_E3/](figs/SC-20261102-19_KE_HOACH_E1_E3/)
**Kế hoạch:** Bước 6 · kế hoạch EV (E1–E3) · ALN-134 → ALN-132 ∥ ALN-031 → ALN-133 → ALN-071 · S1 / ALN-057 dừng
**Làm gì**
- Andy (#688): không phát triển tiếp theo kiến trúc hiện tại mặc định — kiểm toán lại theo đề bài gốc. Ba bản báo cáo:
  - [audit.md](../audit.md) v0.2 (nền);
  - [audit_v2.md](../audit_v2.md) v1.0 — rút 9 kết luận sai của bản nền;
  - [audit_v3_consolidated.md](../audit_v3_consolidated.md) v1.0 — hợp nhất kết quả 10 EXP AutoLine + ~30 EXP LVL.
  - Lệnh GPT nằm trong [gpt_audit.md](../gpt_audit.md).
- **Andy bác kế hoạch EXP-018 (#689)** → không chạy B3. ALN-057 chuyển Waiting Andy. Lỗi kế hoạch (audit_v3 §4.6):
  - không chuẩn hoá cỡ sợi (QĐ 14);
  - train ô căn thân cáp nhưng chạy LineVue lưới cả ảnh;
  - chưa có hàm suy luận / chấm;
  - đặt model nền làm nháp, trái QĐ 5.
- Kế hoạch mới theo ALN-NEXT-EXECUTION-001, đưa vào `pipeline_map.yaml` + `backlog.yaml` (Andy #695):
  - **ALN-134** Andy quyết D1–D12;
  - **ALN-132** E1 GPT tìm vùng ×1 / ×2 (25 ảnh pilot LineVue + Hydro);
  - **ALN-031** E2 vẽ tay bấm giờ;
  - **ALN-133** pipeline v0 tối thiểu;
  - **ALN-071** E3 sửa nháp + cổng F26.
  - Checklist chi tiết: [ke_hoach_E1_E3.md](../ke_hoach_E1_E3.md) (phụ lục).
- **Mâu thuẫn QĐ 5 vs QĐ 59 / 88 chưa giải quyết** (D1). ALN-071 vẫn bị chặn bởi ALN-051 / ALN-121 tới khi Andy quyết.
**Kết quả:**
- Chưa chạy thí nghiệm nào; chưa commit.
- `progress.py` 0 vi phạm; 849 test xanh.
- Kết luận về GPT draft hiện là **chưa đủ bằng chứng**.

![Nguồn nháp zero-shot trên LineVue](figs/SC-20261102-19_KE_HOACH_E1_E3/nguon_nhap_linevue.png)
*Cách đọc:*
- Số cũ của LVL trên 50 ảnh LineVue, nhãn Andy (thước vận hành, không phải expert gold).
- GPT cắt dải ×2 là nguồn tốt nhất đã đo (F1 0,44) nhưng chưa đủ làm detector.
- Các thanh đo theo luật ghép khác nhau (LVL-038 vs LVL-040) → chỉ so được thứ tự, không so trực tiếp con số.
- E1 đo lại GPT trên thước hiện hành (25 ảnh pilot đã khoá).

<a id="sc-20261102-18"></a>
### SC-20261102-18 — Tổng kết phiên 13: 6 tin · EXP-018 v0.2 sửa lỗi train lấy nhầm dataset V0 · Andy không hài lòng, dừng · test 849
Hình: [figs/SC-20261102-18_PHIEN13/](figs/SC-20261102-18_PHIEN13/)
**Kế hoạch:** ALN-057 S1 (bước 6 · J03, song song bước 3)
**Làm gì**
- Biên bản [ALN-SES-20261102-13](../../sessions/2026-11/ALN-SES-20261102-13.md) (tin #681–#686).
- `s1_stage0.py`: sửa lỗi `--dataset` không dùng (B3 sẽ train nhầm V0) · mặc định dataset_v2 · 15 epoch · patience 3 · sha annotations vào INFO · bỏ bước "GPT kiểm lại" tự thêm · EXP-018 v0.2 DRAFT.
- Trả lời Andy: EXP-018 = RF-DETR học Hydro, **zero-shot trên LineVue** (Claude nói sai lúc đầu, đã đính chính #685) · so lưu đồ James slide 1: EXP-018 chỉ phủ ô 3; **chưa phủ ô 2 gold LineVue (FID-002 DRAFT), ô 4 SAM 3, ô 5 Good enough trên gold**.
**Kết quả:** chưa train · chưa commit · Andy bực vì Claude trả lời lòng vòng, chưa có số "nháp đủ tốt?" trên LineVue sau hơn 1 tháng — Andy tạm dừng. Không xoá tệp nào.

![Box rơi theo lớp](figs/SC-20261102-18_PHIEN13/box_roi_theo_lop.png)
*Cách đọc:* đỏ = dataset V0 (rơi 394 box), xanh = dataset v2 (rơi 1) — B3 phải dùng v2; lỗi sửa phiên này đảm bảo điều đó.

<a id="sc-20261102-17"></a>
### SC-20261102-17 — Tổng kết phiên 12: 62 tin · QĐ 85–90 · bước 2 XONG · test 849
Hình: dùng lại [figs/SC-20261102-12_QD88_UU_TIEN/](figs/SC-20261102-12_QD88_UU_TIEN/)
**Kế hoạch:** Quản lý phiên 12 · bước 2 → 3 · S1
**Làm gì**
- Biên bản [ALN-SES-20261102-12](../../sessions/2026-11/ALN-SES-20261102-12.md) (62 tin #615–#679).
- QĐ 85–90 · FID-007 v2.0 DONE (bước 2 ✅) · CONS-035 → 036 DONE · CONS-037 → 038 chờ duyệt · CA-021, CA-022 đóng · RPT-010 v1.0 · RPT-011 v0.2 (máy kiểm 4.798 ảnh ĐẠT) · EXP-018 v0.1 + dataset v2 (rơi 1 / 3.560) · 849 test xanh · **chưa commit**.
**Kết quả:** phiên sau: GPT kiểm lại EXP-018 v2 → Andy duyệt → B3 train.

![Việc ưu tiên](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png)

<a id="sc-20261102-16"></a>
### SC-20261102-16 — S1 (EXP-018) thử khô: dựng dữ liệu + đo tốc độ; tư vấn CONS-037 → CONS-038 (phiên 12)
Hình: [figs/SC-20261102-16_S1_B1_B2/](figs/SC-20261102-16_S1_B1_B2/)
**Kế hoạch:** Bước 6 · S1 · ALN-057 · EXP-018 (song song bước 3, QĐ 89)
**Làm gì**
- **B1** dựng 5.834 ô 512 từ ảnh Hydro gốc. **394 / 3.560 box rơi** — long scratch 36,4 %, spaced 13,8 % (box dài cắt qua ranh ô) → phải sửa luật cắt.
- **B2** train thử 1 epoch: **18,5 phút / epoch, VRAM 4,6 / 6 GB** → 15 epoch ≈ 4,6 giờ.
- Tư vấn [CONS-037](../../consultations/ALN-CONS-037_20261102_CONSULTATION_REQUEST_EXP018_STAGE0_RFDETR.md) (Copilot + GPT) → tổng hợp [CONS-038](../../consultations/ALN-CONS-038_20261102_CONSULTATION_REPORT_TONG_HOP_EXP018_STAGE0.md): 6 điểm sửa EXP-018 (luật cắt · S1-e · ô âm từ khung sạch · đăng ký epoch · P1 + L1 · 4 trạng thái) — chờ Andy duyệt.
**Kết quả:** chưa train thật; Stage 0 ≈ 4,5–6 giờ sau khi Andy duyệt.

![Box rơi theo lớp](figs/SC-20261102-16_S1_B1_B2/box_roi_theo_lop.png)
*Cách đọc:* tỉ lệ box chuyên gia không vào ô train theo lớp; đỏ = > 5 % — cần sửa trước khi train.

<a id="sc-20261102-15"></a>
### SC-20261102-15 — Bước 3: nghiệm thu chuẩn hoá ảnh Hydro (ALN-RPT-011) — máy kiểm 4.798 ảnh đạt; broken strand cần xem (phiên 12)
Hình: [figs/SC-20261102-15_RPT011_NGHIEM_THU_FID003/](figs/SC-20261102-15_RPT011_NGHIEM_THU_FID003/)
**Kế hoạch:** Bước 3 · ALN-036 · FID-003 v1.2
**Làm gì**
- Andy #659 "thử nghiệm xong phải báo cáo ngay, rồi báo cáo vào sổ cái" → [ALN-RPT-011 v0.1](../../reports/ALN-RPT-011_20261102_NGHIEM_THU_FID003_CHUAN_HOA_HYDRO/README.md): máy kiểm **toàn bộ 4.798 ảnh** (459 giây): **T3a nền đúng màu · T3b điểm ảnh cáp khớp gốc 100 % · T7 dựng lại 2 lần khớp · T8 cổng train · T9 0 ảnh loại — ĐẠT**; T1 máy 0 ảnh thước chạm cáp; T4 nhanh 0 biến động.
- **T2:** 6 / 7 lớp giữ trung vị 100 %; **broken strand** 580 box, 62 box giữ < 50 %, 7,6 % tâm box rơi vào nền. Claude xem cả 62: thân sợi đứt lòi ra **được giữ** (box rộng phủ nền nên tỉ lệ thấp); #44, #45 → Andy #672 "chỉ là bóng mờ của broken" → **T2c (< 50 %) ĐẠT**.
- **Còn:** T2d xem 1.367 box giao nền · T6 audit 60 ảnh · T5 RAW vs tô nền (cần train — S1 / EXP-004) · T4 deep. S1 dùng ảnh gốc nên không chờ.
**Kết quả:** FID-003 chưa DONE; đề xuất trình DONE sau T6 + T2d ưu tiên broken, T5 làm cùng S1.

![Box được giữ theo lớp](figs/SC-20261102-15_RPT011_NGHIEM_THU_FID003/box_giu_theo_lop.png)
*Cách đọc:* mỗi thanh = số box chuyên gia của một lớp; xanh = giữ ≥ 90 %, cam = 50–90 %, đỏ = < 50 %. Chỉ broken strand có phần đỏ (62 box) — đã xem tận mắt.

<a id="sc-20261102-14"></a>
### SC-20261102-14 — QĐ 90: bỏ T11c → FID-007 DONE, đóng bước 2 (phiên 12)
Hình: dùng lại [figs/SC-20261102-12_QD88_UU_TIEN/](figs/SC-20261102-12_QD88_UU_TIEN/)
**Kế hoạch:** Bước 2 · J01 · ALN-044 · FID-007 → bước 3
**Làm gì**
- Andy #654–#655: "vì sao phải cần việc này (T11c)?" · "không cần tại sao bắt andy làm". T11c đến từ QĐ 37 (3 câu GPT phản biện FID-007), không từ slide James; không cần cho Stage 0. → **QĐ 90** [Nguồn](../../source/20261102_andy_aln_qd90_bo_t11c_fid007_done.md): bỏ T11c + ≤ 5 ca khó · [RPT-010 v1.0](../../reports/ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md) ghi giới hạn "chưa đo nhất quán người vẽ" · [FID-007 v2.0 **DONE**](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · ALN-044 Done.
**Kết quả:** **bước 2 Define class XONG** → bước 3 (ALN-036) + kế hoạch S1 chạy thử Stage 0.

![Việc ưu tiên](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png)

<a id="sc-20261102-13"></a>
### SC-20261102-13 — QĐ 89: gỡ ràng buộc tự đặt (phiên 12)
Hình: dùng lại [figs/SC-20261102-11_CA022_DETECTOR_FIRST/](figs/SC-20261102-11_CA022_DETECTOR_FIRST/)
**Kế hoạch:** Quản lý dự án — mọi bước
**Làm gì**
- Andy #647: "đây là thử nghiệm. hydro cho public, kinetric cũng cho public … tại sao claude tự xây hàng rào" · "gỡ bỏ hết ràng buộc · ngay và all". → **QĐ 89** [Nguồn](../../source/20261102_andy_aln_qd89_go_bo_rang_buoc.md): GPT / API dùng được trên mọi bộ (câu "ảnh khách chỉ local" không có nguồn — từ câu điều kiện của GPT, CONS-028 F06) · gộp train được · cổng bước không chặn làm việc (AIMS L6) · không bắt tư vấn trước khi làm · T11c không bắt chờ 1 ngày. Đã sửa `CLAUDE.md`, AIMS L6, CONS-028 F06.
**Kết quả:** giữ: gold không train · không bịa · hỏi trước commit / push · LVL chỉ đọc (hook).

![Nguồn đề xuất](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png)

<a id="sc-20261102-12"></a>
### SC-20261102-12 — QĐ 88: tư vấn CONS-035 FINAL — GPT chỉ gợi ý, đi tiếp model nền; danh sách việc ưu tiên (phiên 12)
Hình: [figs/SC-20261102-12_QD88_UU_TIEN/](figs/SC-20261102-12_QD88_UU_TIEN/)
**Kế hoạch:** Bước 2 → 3 · ALN-044, 129, 036, 025, 082, 051 — xem Phần A (1c)
**Làm gì**
- Andy #642 "đồng ý. tổng hợp trình tôi cons 35 final và list công việc ưu tiên tiếp theo. cập nhật lại bản kế hoạch html" → **QĐ 88** [Nguồn](../../source/20261102_andy_aln_qd88_tam_dung_gpt_di_tiep_model_nen.md): CONS-036 §4.4 câu 5–9 theo khuyến nghị.
- [CONS-036 **v2.0 FINAL**](../../consultations/ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md) — §0 kết luận cuối 9 dòng · [CONS-035](../../consultations/ALN-CONS-035_20261102_CONSULTATION_REQUEST_GOI_TEN_LOP_PILOT_T11_NEN_TANG.md) **DONE** (5 bài trả lời) · **CA-022 ĐÓNG**: `CONS_TEMPLATE.md` §1.2 bắt buộc mục "kế hoạch gốc + nguồn chính hiện hành" + "không ghi sẵn phương án đã chọn".
- Áp: [RPT-010](../../reports/ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md) v0.3 (T11c báo riêng crushed / long scratch) · [EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) §6 (nhánh cải thiện GPT = NOT_RUN) · backlog ALN-129 / 044 / 051 / 008 · `pipeline_map.yaml` dang_lam → **pipeline.html sinh lại**.
**Kết quả:** đường găng mới = đóng bước 2 → chuẩn hoá ảnh → **model nền RF-DETR 7 lớp Hydro (nguồn chính)**; GPT M1 chỉ gợi ý.

![Việc ưu tiên](figs/SC-20261102-12_QD88_UU_TIEN/uu_tien.png)
*Cách đọc:* thứ tự làm từ trên xuống; cột phải = mã việc · bước pipeline · khi nào. Dòng cam = việc tạm dừng.

<a id="sc-20261102-11"></a>
### SC-20261102-11 — CA-022: tư vấn bị đóng khung quanh GPT, bỏ sót kế hoạch detector-first (phiên 12)
Hình: [figs/SC-20261102-11_CA022_DETECTOR_FIRST/](figs/SC-20261102-11_CA022_DETECTOR_FIRST/)
**Kế hoạch:** Bước 2 → 3 · ALN-119 (N1) · FID-011 / EXP-004 (model nền) — xem Phần A (1c)
**Làm gì**
- Andy #641: *"claude đang tập trung vào gpt nhiều quá. gpt hay qwen trước đây đã từng thử trên dataset cable nhưng không cao, đó là lý do combine với rf detr … nếu gpt không được thì đi tiếp chứ không dậm chân tại chỗ."*
- Kiểm hồ sơ (V0): CONS-028 **F03** model nền = **RF-DETR Small 7 lớp Hydro** (FID-011 / EXP-004) là nguồn chính; **F28** bỏ GPT nếu không cải thiện; LVL Qwen zero-shot F1 0,07–0,09 FAIL, DINOv2 gọi tên 0,427 dừng (SRS, V2). Phiếu CONS-035 **không nêu** điều này; Q10 gọi detector là "hướng thứ ba" → **CA-022**.
- Phân tích sâu GPT vòng 2 → [claude_phan_tich_gpt_v2_20261102.md](../../consultations/ALN-CONS-035/claude_phan_tich_gpt_v2_20261102.md): câu *"nút thắt có thể là định nghĩa và xác nhận lớp"* đúng cho GPT / người duyệt; **detector học thẳng ranh giới chuyên gia từ box Hydro, không cần định nghĩa bằng chữ** → câu hỏi đúng là model nền tách crushed / bent / long scratch được bao nhiêu (chưa đo). 5 phương án ngoài GPT / Qwen: detector đa lớp (đang có kế hoạch) · detector + classifier crop fine-tune · anomaly detection để đề xuất vùng · người gọi tên · GPT / VLM chỉ gợi ý.
- [CONS-036 v1.3](../../consultations/ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md) §4.4 câu 9: **tạm dừng nhánh cải thiện GPT (NOT_RUN)**, đi tiếp T11c → FID-007 DONE → ALN-036 → FID-011 / EXP-004 — chờ Andy.
**Kết quả:** CA-022 MỞ (đóng khi Andy chốt QĐ + mẫu phiếu thêm mục "kế hoạch gốc + nguồn chính").

![Nguồn đề xuất](figs/SC-20261102-11_CA022_DETECTOR_FIRST/nguon_de_xuat.png)
*Cách đọc:* mỗi dòng một nguồn đề xuất; cột giữa = số đã đo (thước khác nhau, không so trực tiếp); cột phải = vai trò theo kế hoạch CONS-028. Nguồn chính (model nền) **chưa đo** — đó là việc tiếp.

<a id="sc-20261102-10"></a>
### SC-20261102-10 — QĐ 87: duyệt tổng hợp tư vấn CONS-036 — thứ tự cải thiện GPT, cách làm T11c, người duyệt chọn trước (phiên 12)
Hình: [figs/SC-20261102-10_QD87_CONS036/](figs/SC-20261102-10_QD87_CONS036/)
**Kế hoạch:** Bước 2 · J01 · ALN-044 (T11), ALN-119 (N1) · FID-007 v1.9 — xem Phần A (1c)
**Làm gì**
- Andy #635 "đồng ý cập nhật vào báo cáo duyệt cuối cùng" → **QĐ 87** [Nguồn](../../source/20261102_andy_aln_qd87_duyet_cons036.md): [CONS-036 v1.0 APPROVED](../../consultations/ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md) — 4 câu theo khuyến nghị:
  1. Cải thiện GPT M1: **kiểm mù luật crushed ↔ long scratch / broken trước** (nhóm Hydro chưa xem, 0 USD) → crop (một yếu tố mỗi lần) → anchor — thay thứ tự QĐ 86 ([EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) §6).
  2. T11c ngày 03/11: giữ 10 ảnh, nhãn `T11c_CONTAMINATED_BY_MODEL_FEEDBACK`, 6 chỉ số tách, ghép 1–1 · thêm ≤ 5 ảnh ca khó · chữ kết luận: T11a "ĐẠT TẠM VỀ VẬN HÀNH" · T11b "ĐẠT VỀ XỬ LÝ" · T11d "ĐẠT MỘT PHẦN" ([RPT-010 v0.2](../../reports/ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md)).
  3. Bộ vùng `not_defect` 50–80 vùng đã xác nhận làm ở bước gold LineVue ([FID-002](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) v0.4).
  4. Người duyệt **chọn lớp trước, gợi ý GPT hiện sau** — bổ sung QĐ 85 ([FID-007 v1.9](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) §3.8, T13).
- **Vòng 2** (#638): Grok + GPT trả lời phiếu bản mới → lưu `ALN-CONS-035/grok_20261102_v2.md`, `gpt_20261102_v2.md` → [CONS-036 v1.1](../../consultations/ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md) §2.4–§2.5: **cả hai đổi thứ tự theo cách phiếu ghi** (vòng 1 luật trước → vòng 2 crop trước) → không lấy "3 / 3" làm căn cứ thứ tự; GPT thêm: thử trên N1 đã xem chỉ là chẩn đoán hậu nghiệm · định nghĩa "chưa xem" theo nhóm vết · 4 trạng thái kết quả · workflow benchmark. Đánh giá 3 nguồn: GPT > Grok ≈ Copilot. §4.4 câu 5–8 chờ Andy (khuyến nghị: luật ∥ crop song song).
**Kết quả:** FID-007 v1.9 APPROVED (DONE vẫn chờ T11c) · không đổi 7 lớp / mức / luật vẽ.

![Đồng thuận 3 nguồn](figs/SC-20261102-10_QD87_CONS036/dong_thuan_3_nguon.png)
*Cách đọc:* mỗi dòng một chủ đề; xanh = nguồn ủng hộ phương án Andy duyệt, xám = nguồn đề nghị khác (Grok muốn đổi 5 / 10 ảnh và chỉ "không tự điền" thay vì ẩn lớp GPT). Cột phải = quyết định trong QĐ 87.

<a id="sc-20261102-09"></a>
### SC-20261102-09 — CONS-033 đóng hồ sơ · Copilot trả lời phiếu CONS-035 (nguồn 1) (phiên 12)
Hình: [figs/SC-20261102-09_CONS035_COPILOT/](figs/SC-20261102-09_CONS035_COPILOT/)
**Kế hoạch:** Bước 2 · J01 · ALN-044 (T11), ALN-119 (N1) — xem Phần A (1c)
**Làm gì**
- Andy #628 "CONS-033 chưa xong?": về nội dung **đã xong** — 4 nguồn (Claude · Copilot · GPT · Grok) lưu nguyên văn, tổng hợp [CONS-034](../../consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) APPROVED → QĐ 84. Còn sót hồ sơ: phiếu [CONS-033](../../consultations/ALN-CONS-033_20261102_CONSULTATION_REQUEST_BO_LOP_LINH_DONG.md) vẫn DRAFT, thiếu §2 "đã gửi cho ai" → **v1.0 DONE**.
- `Andy_Note/COPILOT.md` mới = **Copilot trả lời CONS-035** → chép byte vào [ALN-CONS-035/copilot_20261102.md](../../consultations/ALN-CONS-035/copilot_20261102.md) (sha `29399564c66f…`). Ý chính (chưa tổng hợp, 1 nguồn): A, C, F đồng ý · E, G đồng ý mạnh · B sửa nhẹ (Copilot xếp **luật crushed trước crop** — ngược thứ tự QĐ 86, ghi để tổng hợp) · D sửa (thêm chỉ số đồng thuận nội bộ) · Q5: T11 "ĐẠT" = **workflow đạt, không phải taxonomy đạt**; thêm 5 ảnh ca khó chọn cố ý · Q6: không đổi ảnh vòng 2, ghi rõ thiên lệch neo · Q7: 5 trạng thái đủ · Q10: dài hạn VLM local phải thắng; hướng 3 = detector + VLM xác minh.
- **Grok trả lời CONS-035** (nguồn 2, #632) → [ALN-CONS-035/grok_20261102.md](../../consultations/ALN-CONS-035/grok_20261102.md): cũng xếp **luật crushed trước** (kiểm mù trên 17 crushed chưa xem, 0 USD) rồi crop theo bề rộng sợi, anchor sau · T11 "ĐẠT" hơi dễ dãi → sau T11c cho người vẽ làm bài kiểm mù 10–15 box Hydro có đáp án · T11c: **đổi 5 / 10 ảnh** sang ảnh mới để giảm neo (Copilot: không đổi) · đo `not_defect` ngay ~50–80 vùng, không chờ gold · VLM local khó gần GPT với vết nhỏ → detector + VLM xác minh.
- Andy #633 → tổng hợp nháp [ALN-CONS-036 v0.1](../../consultations/ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md): 2 / 2 nguồn ngược QĐ 86 (luật crushed trước crop) · T11 giữ 10 ảnh lặp + ≤ 5 ảnh ca khó · 4 câu chờ Andy.
- **GPT trả lời CONS-035** (nguồn 3, #634) → [ALN-CONS-035/gpt_20261102.md](../../consultations/ALN-CONS-035/gpt_20261102.md) → CONS-036 **v0.2**: **3 / 3 nguồn** xếp kiểm mù luật crushed trước crop (ngược QĐ 86) · T11c giữ 10 ảnh, gắn nhãn "đã nhiễm thông tin GPT" · đổi chữ ĐẠT (tạm về vận hành / về xử lý / một phần) · 2 / 3 muốn người duyệt **chọn lớp trước, GPT hiện sau** (bổ sung QĐ 85) · 8 vùng `not_defect` 0 lỗi vẫn có cận trên 31 %.
**Kết quả:** đủ 3 nguồn; 4 câu §4.3 CONS-036 chờ Andy; chưa đổi quyết định nào.

![Copilot A–G](figs/SC-20261102-09_CONS035_COPILOT/copilot_a_g.png)
*Cách đọc:* mỗi dòng một đề xuất của phiếu; xanh = đồng ý, cam / đỏ = đề nghị sửa. Một nguồn — chưa phải kết luận.

<a id="sc-20261102-08"></a>
### SC-20261102-08 — QĐ 86: E4 chỉ đóng băng phần đo · crop sát trước luật · EXP-011 vẽ bù hình → CA-021 đóng · Word EXP-017 (phiên 12)
Hình: [figs/SC-20261102-08_QD86_E4/](figs/SC-20261102-08_QD86_E4/)
**Kế hoạch:** Quản lý dự án (AIMS §13.1) · Bước 2 · J01 · ALN-119 (EXP-017) · bước 0–1 (EXP-011) — xem Phần A (1c)
**Làm gì**
- Andy #626 "các đề xuất này andy duyệt" → **QĐ 86** [Nguồn](../../source/20261102_andy_aln_qd86_thu_hep_e4_crop_word.md):
  - [AIMS](../../../iso/AIMS_MANUAL.md) v2.18 §13.1 **E4**: DONE đóng băng **phần đo** (tiêu chí · `config.yaml` · số §4 · kết luận §5); được bổ sung sau DONE: hình vẽ lại từ tệp kết quả, §6 đánh giá, Word — phiên bản phụ, ghi "không đổi số". Vì sao giữ khoá số: chống sửa tiêu chí sau khi thấy kết quả (bài học LVL).
  - Cải thiện M1: thử **crop sát / phân giải cao trước** luật / anchor ([EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) §6 · [CONS-035 v0.3](../../consultations/ALN-CONS-035_20261102_CONSULTATION_REQUEST_GOI_TEN_LOP_PILOT_T11_NEN_TANG.md) §1.4 B).
  - [EXP-011](../../../../experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/README.md) v1.1 vẽ bù hình từ `results/` (không ảnh khách) → bỏ miễn trừ trong `check_docs` → **CA-021 ĐÓNG**.
  - Word EXP-017 v1.3 (tiếng Việt, 3 hình, 7 bảng).
**Kết quả:** 7 / 7 EXP DONE có hình + §6; check_docs 0 vi phạm.

![EXP DONE sau QĐ 86](figs/SC-20261102-08_QD86_E4/exp_done_chuan.png)
*Cách đọc:* mỗi dòng một thí nghiệm DONE; tròn xanh = có. Sau QĐ 86 không còn thí nghiệm nào thiếu hình hay thiếu đánh giá.

<a id="sc-20261102-07"></a>
### SC-20261102-07 — QĐ 85: người duyệt thấy độ tin theo nhãn GPT gọi · biên bản T11 v0.1 · phiếu tư vấn CONS-035 (phiên 12)
Hình: [figs/SC-20261102-07_QD85_DO_TIN/](figs/SC-20261102-07_QD85_DO_TIN/)
**Kế hoạch:** Bước 2 · J01 · ALN-044 (T11), ALN-119 (N1) · FID-007 v1.8 · EXP-017 — xem Phần A (1c)
**Làm gì**
- **Biên bản T11** [ALN-RPT-010 v0.1](../../reports/ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md) (#615): T11a / T11b / T11d ĐẠT · **T11c chưa** (vẽ lại 10 ảnh xáo từ 03/11) · nhãn thư mục LineVue lệch người vẽ 9 / 25 · crushed ↔ long scratch là bất đồng lớn nhất (Hydro cũng chỉ 10 / 29).
- **Phiếu tư vấn** [ALN-CONS-035 v0.2](../../consultations/ALN-CONS-035_20261102_CONSULTATION_REQUEST_GOI_TEN_LOP_PILOT_T11_NEN_TANG.md) tự đủ (không cần REF-013): N1 + T11 + kiến trúc QĐ 84 + ràng buộc local · Q1–Q11 — chờ Andy gửi.
- Andy hỏi N1 (#617, #622–#624): M2 thuộc tính **không thành công**; "thiếu thông tin" = GPT trả `unclear` nhất quán cho chảy dính / ép bẹp / lớp dưới / khe / vật bám (không liên quan phép đo); crushed M2 17 / 29 > M1 10 / 29 = giả thuyết; ma trận nhầm không làm GPT giỏi hơn nhưng cho **độ tin theo nhãn GPT gọi**.
- Andy #625 "ok duyệt" → **QĐ 85**: [FID-007 v1.8](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) §3.8 — nhãn GPT có độ tin < 0,70 (hoặc n < 15) hiện **danh sách lớp ứng viên**, không chọn sẵn (ngưỡng tạm); T13 P1 (code khi dựng giao diện duyệt) · EXP-017 §6 mục 4–6 · CONS-035 Q1–Q3. [Nguồn](../../source/20261102_andy_aln_qd85_do_tin_theo_nhan_m1.md)
**Kết quả:** FID-007 v1.8 APPROVED; FID-007 DONE vẫn chờ T11c.

![Độ tin theo nhãn GPT gọi](figs/SC-20261102-07_QD85_DO_TIN/do_tin_theo_nhan.png)
*Cách đọc:* mỗi thanh = khi GPT gọi nhãn đó, tỉ lệ chuyên gia Hydro cũng gọi vậy. Xanh (≥ 0,70) → hiện 1 nhãn gợi ý; cam → hiện danh sách ứng viên. GPT gọi "bent" chỉ đúng 2 / 13 (7 lần thật ra là broken).

<a id="sc-20261102-06"></a>
### SC-20261102-06 — CA-021: EXP-017 (N1) DONE mà chưa có hình + đánh giá trong thư mục thí nghiệm (phiên 12)
Hình: [figs/SC-20261102-06_CA021_EXP_CHUAN/](figs/SC-20261102-06_CA021_EXP_CHUAN/)
**Kế hoạch:** Bước 2 · J01 · ALN-119 · EXP-017 — xem Phần A (1c)
**Làm gì**
- Andy #620: [EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) chưa có báo cáo theo chuẩn + hình. Kiểm (V0): không `figs/`, §4 chỉ bảng số, không §6 đánh giá; 2 hình N1 chỉ nằm ở sổ cái (SC-20261101-26, SC-20261102-04) → trái AIMS §13.1 E1; khối (1d) bước 2 không hiện hình N1. `check_docs` không có luật chặn.
- Andy #621 "sửa": **EXP-017 v1.3** — `figs/ve.py` vẽ lại 3 hình từ `ket_qua.json` (theo lớp M1 / M2 · ma trận nhầm M1 · lý do M2 không gọi tên), chèn §4.1; §6 đánh giá / bài học / E10 / E13; **không chạy lại, không đổi số / kết luận**.
- `check_docs`: EXP DONE phải link hình trong `figs/` (hoặc ghi "Không có hình: <lý do>") + có "## 6. Đánh giá" — test đỏ trước `test_exp_done_can_hinh_va_danh_gia`. Rà 7 EXP DONE: 6 đạt, **EXP-011 thiếu hình** → miễn trừ tạm, chờ Andy.
**Kết quả:** CA-021 MỞ (đóng khi xử lý EXP-011).

![EXP DONE theo luật CA-021](figs/SC-20261102-06_CA021_EXP_CHUAN/exp_done_chuan.png)
*Cách đọc:* mỗi dòng một thí nghiệm DONE; tròn xanh = có, X đỏ = thiếu. Chỉ EXP-011 thiếu hình.

![EXP-017 ma trận nhầm M1](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/ma_tran_nham_m1.png)
*Hình nay nằm trong thư mục EXP-017 (E1); sổ cái chỉ trỏ tới.*

<a id="sc-20261102-05"></a>
### SC-20261102-05 — Tổng kết phiên 11 (01–02/11): 116 tin · QĐ 78–84 · test 746 → 848
Hình: [figs/SC-20261102-05_TONG_KET_PHIEN_11/](figs/SC-20261102-05_TONG_KET_PHIEN_11/)
**Kế hoạch:** Quản lý phiên 11 · bước 2 J01 (ALN-043, 044, 119, 041) + bước 3 (ALN-036) — xem Phần A (1c)
**Làm gì**
- Biên bản [ALN-SES-20261102-11](../../sessions/2026-11/ALN-SES-20261102-11.md) (bảng 116 tin Andy #497–#612) · [ALN-DAY-20261102](../../daily/2026-11/ALN-DAY-20261102.md).

**Nổi bật**
1. **N1 FAIL** (M1 0,58 vs M2 0,25) → GPT chọn thẳng là cách gọi tên chính (QĐ 81); FID-014 v1.4 DONE · REF-015 APPROVED (QĐ 82).
2. **T11** vẽ mù trên CVAT (QĐ 83): 25 / 25 ảnh, 82 box; GPT trên pilot 2 lần ≈ 2,19 USD.
3. **Bộ lớp linh động** (QĐ 84): 4 nguồn tư vấn → B01–B18 → SRS v3.5 · FID-007 v1.7 · `taxonomy.py` + 26 test nghiệm thu; CA-020.
4. Báo cáo theo pipeline: Phần A (1a)–(1d) tự sinh; SC-20261102-04 tổng hợp bước 1–5.
5. Bước 2: **7 / 9 việc Done**, còn T11 (ALN-044) → FID-007 DONE. Commit `5f2e45c` · `4a8eadd` · `a0af08e` · `14023b8`; 19 commit chưa push.

**Chờ Andy:** commit hồ sơ cuối phiên · push.

**Hình**

![Tổng kết phiên 11](figs/SC-20261102-05_TONG_KET_PHIEN_11/tong_ket.png)

> **Hình — Số đếm phiên 11** (V0; hàng đợi, bảng QĐ, pytest, git log). **Cách đọc:** mỗi thanh một loại việc; trục log nên thanh ngắn vẫn đọc được số. Chi tiết: [ALN-SES-20261102-11](../../sessions/2026-11/ALN-SES-20261102-11.md).
<a id="sc-20261102-04"></a>
### SC-20261102-04 — Tổng hợp bước 2 · J01 "Define class": type · class card · prompt · anchor — 7 lớp Hydro dễ nhầm ở đâu — Hydro khác LineVue (ghi bù 31/10–02/11, phiên 11)
Hình: [figs/SC-20261102-04_CAP_DE_NHAM/](figs/SC-20261102-04_CAP_DE_NHAM/)
**Kế hoạch:** Bước 1–5 + 2 (tổng hợp) · ALN-041…056, 119, 126 · FID-007 / 014 · EXP-000 / 010 / 013 / 016 / 017 — xem Phần A (1c)
**Làm gì**
- Andy #595–#596: đưa vào báo cáo phần các ngày trước chưa tổng hợp — sự khác nhau lớp Hydro / LineVue, các lớp chuyên gia Hydro định nghĩa dễ làm hệ thống nhầm (spaced, crushed ↔ long scratch…), và **define class thế nào: prompt, anchor**. Mục này **gom lại**, không thay các mục gốc (SC-20261101-12…28); số trích từ [ALN-RPT-009](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) (EXP-016, T01, T03) · [ALN-EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) (N1) · pilot T11 (`runs/ALN-044/`, ngoài git).

**0. Bước 1 · EDA — cỡ sợi và cách chia dữ liệu (nền cho mọi bước sau)**
| Câu hỏi | Hydro | LineVue | Nguồn |
|---|---|---|---|
| **Cỡ sợi** (thước "1 sợi" để đo vết + đặt mức S1) | EXP-000 ước tự tương quan ~**33 px** (V3); EXP-016 đo chính thức: **1 sợi = 12,3 / 12,6 / 12,1 % bề ngang cáp ≈ 36 / 37 / 35 px** (3 cáp), CV ≤ 3,8 %, đo được 355 / 360 khung, kiểm tay 9 / 9 lệch ≤ 9 % (V0) | EXP-000 chỉ ước được vài ảnh **~56–74 px** (V3) — **INCONCLUSIVE**: nền cỏ / giá kim loại cùng độ sáng với cáp → cần tìm dải cáp trước (FID-003, bước 3); nay thêm: dây bản rộng làm "1 sợi" khác hẳn Hydro | [EXP-000](../../../../experiments/ALN-EXP-000_20261029_EDA_0/README.md) · [EXP-016](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) |
| **Đơn vị độc lập** (đếm gì khi chấm) | **nhóm vết** (193; một vết vật lý qua nhiều khung) / cặp (nhóm, lớp) 236 — không đếm box (box / nhóm trung vị 15, max 116) | **cụm ảnh anomaly @ 30 khung** (107 cụm), không đếm ảnh (2.241; 70,7 % cặp khung kề gần trùng) | EXP-000 T2 · EXP-010 |
| **Cách chia (split)** | **5-fold theo cụm chung khung** (114 cụm) trên cả 193 nhóm, **không holdout Hydro** (QĐ 25 — 3 / 3 tư vấn: holdout 20 % để 6 / 7 lớp < 10 nhóm); không bao giờ cắt nhóm; bỏ khung train trong **±15 khung** quanh nhóm chấm (vùng đệm, tốn ~200–250 box / fold); khoá bằng hash (QĐ 26); kiểm rò 9 / 9 PASS | **chia theo video**; 2 video cách ly `new_inspection_09` + `_14` (19 cụm ≈ 18 %, có cả anomaly và good): `_09` nghiệm thu ~10 ảnh, `_14` holdout bàn giao chạy một lần; **không vẽ gold LineVue** (QĐ 57) | EXP-010 · FID-001 · FID-002 · QĐ 25, 26, 57 |
| **Khoảng "good" giữa các cụm** | khung sạch Hydro theo **đoạn video sạch** (khối liền) | cụm anomaly ngắn (~10 ảnh) nhưng cách nhau rất xa (~3.200 khung); **chỉ 22 / 94 khoảng có ảnh good** → ít mẫu cáp sạch làm mẫu âm; thư mục "good" **không tin được** (82–88 % ảnh good có vết thật) | EXP-010 L1–L3 · REF-013 §4 |
**0b. Bước 3 · Chuẩn hoá ảnh — tách vùng cáp + loại thước / nền (CPU, không model)**
| Việc | Hydro | LineVue | Nguồn |
|---|---|---|---|
| **Vùng cáp theo thân cáp nghiêng** | cáp nằm nghiêng trên phông xanh; thử dải cáp = **đường thẳng** → KHÔNG ĐẠT (N1 1,83 % ảnh lệch > 1 %, hỏng ở chỗ cáp phình) → đổi sang **theo thân thật** (mặt nạ "không xanh", khép dọc lấp rãnh sợi) | chưa làm — nền cỏ / ruộng / giá kim loại cùng độ sáng với cáp; cần tìm dải cáp (Qwen → SAM 3 mask) trước | [EXP-013](../../../../experiments/ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO/README.md) · [FID-003 v1.2](../../../features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) |
| **Ảnh gần trùng ở 2 vai của phép chia** (R08 — vd một ảnh ở train, ảnh gần như y hệt ở phía chấm) | chưa kiểm được; Andy quyết bỏ qua (QĐ 35) — 52 ứng viên không xem tay; phép chia đã có vùng đệm ±15 khung | 70,7 % cặp khung kề gần trùng → chia theo video, không theo ảnh | EXP-013 · QĐ 35 |
| **Thước lộ trên dải xanh** (R14) | thước đánh dấu lộ ở **26,7 % ảnh**, theo video; mặt A cáp 1 không lộ → **tô ngoài mặt nạ** cáp (QĐ 33), không cắt hàng | không có thước | EXP-013 N3 |
| **Tô nền 4 vùng** | `M_core` thân cáp (giữ) · `M_ext` sợi bung / đầu sợi sát thân (giữ) · `U` không chắc (**mặc định giữ**) · `BG` nền chắc chắn (chỉ vùng này bị tô xám 128); màu, không model, không đọc nhãn | — | `src/autoline/normalize.py` |
| **Kết quả** | **4.798 / 4.798 ảnh PASS** (1.789 s, 5,45 GB); sợi bung dài, đầu sợi, vết cháy được giữ; 144 ảnh số đo bất thường làm mẫu audit — 100 % PASS **chưa chứng minh mask tốt** | — | SC-20261101-02 · ALN-036 (In Progress) |

**Bước 3 đã xong tới đâu — 3 việc (backlog, V0 2026-11-02)**
| Mã | Việc | Trạng thái | Còn thiếu |
|---|---|---|---|
| ALN-036 | Chuẩn hoá ảnh **Hydro** (FID-003 v1.2): `normalize.py` 4 vùng · che thước · tô nền · ánh xạ toạ độ — 44 test, chạy 4.798 ảnh | **In Progress** — code + chạy xong (**4.798 / 4.798 PASS**, SC-20261101-02) | **báo cáo nghiệm thu T1–T9** + **audit T6** (60 ảnh xem tận mắt, gồm 144 ảnh số đo bất thường) — chưa làm, vì CA-017 dừng để xong bước 2 trước |
| ALN-038 | Dải cáp **LineVue** — EXP-015 (3 tầng: mask · crop · so nguyên khung với crop) | **To Do** | viết README v0.2 → Andy duyệt → chạy; là **nhánh phụ** (không đạt thì dùng nguyên khung, không chặn đường găng) |
| ALN-124 | FID-003 **v1.3**: ảnh tô nền cho VLM = nhánh đối chứng · cấp bề rộng sợi cho máy đo cỡ | **To Do** | viết + Andy duyệt; không chặn ALN-036 |
→ **Bước 3 mới xong phần code + chạy Hydro**; chưa có báo cáo nghiệm thu; phần LineVue chưa bắt đầu. Đây cũng là chỗ trả lời câu hỏi mở Q9 (vết LineVue nhỏ → chuẩn hoá cỡ sợi).
**0c. Câu prompt VLM và luật anchor đã khoá trong SRS**
- **SRS-CS-004 — prompt tìm vùng:** VLM tìm vật (box / point) — **Qwen chạy tại chỗ; GPT chỉ khi dữ liệu công khai** (ngoại lệ LineVue: QĐ 171). Câu prompt trung tính *"list every visible defect, including small or light ones"*; **giữ** *"Only consider the cable itself; ignore the background, clamps, bolts and support hardware"*; **không** dùng câu lọc ngầm *"may need repair"* / *"Natural wear … NOT defects"* (dự án trước: câu này làm mất hẳn lớp nhẹ — mold 1 / 82); câu chữ khoá bằng test snapshot.
- **Luật R40 — ảnh mẫu dùng cho ai** (QĐ 27, FID-007 §3.5, FID-013 LG-6): bảng ảnh mẫu Hydro **chỉ cho người** đọc khi vẽ; khi ảnh đưa vào **prompt / class card / anchor của VLM** thì phải là anchor **có dòng dõi**, lấy từ **phần train của fold**, **không từ video gold**, không từ fold đang chấm — máy chặn ở `leak_guard` (sổ anchor LG-6).
**0d. Bước 5 · J02 "Build gold set" — người vẽ, không bao giờ train (+ thước đo, chia, khoá, chặn rò)**
| Việc | Hydro | LineVue | Nguồn |
|---|---|---|---|
| **Gold là gì** | nhãn chuyên gia Hydro (3.864 box, 193 nhóm vết) — **chỉ để chấm**, không train cấu hình / không làm anchor | **không vẽ gold riêng** (QĐ 57 — khách mới không vẽ lại; không có chuyên gia) | SRS-CS-002 · QĐ 57 |
| **Chia** | **FID-001 v1.2** (QĐ 34, 35, 36): 5-fold theo **114 cụm** chung khung, **không holdout Hydro** (QĐ 25); mỗi nhóm chấm đúng 1 lần; vùng đệm ±15 khung; R08 ảnh gần trùng bỏ qua (QĐ 35) | 2 video cách ly: **`_09`** = nghiệm thu một lần (~10 ảnh, chấm mù rồi kiểm đề xuất) · **`_14`** = holdout bàn giao, chạy một lần | FID-001 · FID-002 · QĐ 25, 57 |
| **Khoá** | phép chia + nhãn nguồn khoá bằng **hash** (`split_hydro_lock.json`, QĐ 26); sửa → dừng | video cách ly ghi trong `gold_registry.yaml` | FID-001 · `projects/autoline/split/` |
| **Chặn rò (bằng code)** | bộ chặn LG-1…LG-7: tên tệp không vào prompt (mã mờ) · video gold không vào train · anchor không từ fold đang chấm / video gold · request kiểm trước khi gửi | như Hydro | [FID-013](../../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) · `leak_guard.py` |
| **Thước đo** | ghép box **IoU 0,5**; báo tổng + **theo lớp** + theo cáp; KTC 95 % bootstrap **theo cụm**; lớp < ~30 vết = "chưa đủ để kết luận" (QĐ 11); cấu hình khoá **trước** khi chấm | đơn vị = **cụm @ 30 khung**; cổng "Good enough?" đo trên **lô sửa đầu** (% box giữ / xoá / thêm, % đổi lớp, phút / ảnh) — luật thắng: **giờ −20 %** (QĐ 57); vết nhỏ → IoU 0,5 là cấu hình ban đầu (Q9) | [FID-000](../../../features/ALN-FID-000_20261029_THUOC_DO.md) v0.6 · SRS-S1-003 / 004 |
| **Trạng thái** | **XONG** (chia + khoá + chặn rò có test) | nghiệm thu `_09` chưa làm | pipeline bước 5 |

**Bộ chặn rò (governance code) — 13 mục, ALN-047** ([FID-013 v1.1](../../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) APPROVED, QĐ 30; nguồn rủi ro ALN-RPT-007 §3f). Nguyên tắc: **kiểm bằng code, từ chối chạy khi vi phạm hoặc thiếu bằng chứng** — không dựa vào trí nhớ người.
| Bộ chặn | Mục rủi ro | Chặn gì |
|---|---|---|
| LG-1 đầu vào sạch | R16, R17 | nhãn, tên tệp, nguồn ảnh không lọt vào request gửi mô hình (ảnh mang **mã mờ**) |
| LG-2 sổ video gold | R20, R31, R23 | ảnh gold + dẫn xuất không vào train / nhãn giả; model phải truy được nguồn mới được chấm gold |
| LG-3 cổng dữ liệu | R18, R21, R25 | nhãn LineVue cũ v1.5 bị từ chối · 39 ảnh `old_defect_folder` cách ly · ảnh trùng cắt ngang vai khi nhập mới |
| LG-4 chọn + so | R26, R35 | không chọn cấu hình trên phần chấm; số chẩn đoán không vào so sánh chính thức |
| LG-5 sổ đọc gold | R27 | ghi đủ mọi lần đọc gold; holdout chấm đúng một lần |
| LG-6 sổ anchor | R30, R40 | anchor có dòng dõi; không từ gold, không từ fold đang chấm |
| LG-7 fit + gold trắng | R29, R32, R33 | fit / augment chỉ từ train; task CVAT gold không có nhãn sẵn |
- Trạng thái: **In Progress** — code `leak_guard.py` + 45 test `test_leak_guard.py` + `test_guard_wiring.py` (mọi hàm nhạy cảm — train, gọi VLM… — phải khai điểm chặn, không khai → test đỏ); LG-1 đã chạy thật ở N1 và T11 (mọi request GPT qua `preflight`, ảnh mã mờ); LG-6 có code + test nhưng chưa dùng thật (chưa có anchor, mặc định 0). Thứ tự bắt buộc: LG-1 / LG-6 xong **trước** lần gọi VLM zero-shot đầu; LG-2 **trước** lần train / gán nhãn giả đầu.
**1. J01 "Define class (type, anchors, prompts)" — AutoLine làm thế nào**
| Ô James J01 | AutoLine làm gì | Ở đâu | Trạng thái |
|---|---|---|---|
| **Type** | 7 lớp Hydro + mức S1 (Hydro chỉ công bố định nghĩa **mức**, không công bố định nghĩa **lớp**); từ QĐ 84 nằm trong khung **gói → danh mục → hồ sơ** + 5 trạng thái ngoài lớp | `hydro7_manifest.yaml` · `configs/domains/cable/` · [FID-007](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) v1.7 | APPROVED (QĐ 84) |
| **Class card** | mỗi lớp: định nghĩa ghép S1 · dấu hiệu dương / âm · lớp dễ nhầm · luật cặp; **mỗi dòng mang nhãn nguồn** (`HYDRO_SOURCE` · `HYDRO_DATA` · `AUTOLINE_OPERATIONAL` · `HYPOTHESIS` · `UNRESOLVED`) — không ghi gì là "định nghĩa chính thức Hydro" ngoài mức S1 | `configs/class_cards/hydro7_tu_dien.yaml` · RPT-009 §5.1 · [ALN-REF-015](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) (chuẩn 7 lớp có hình) | QĐ 74–76, 82 |
| **Prompt lượt 1 — tìm vùng** | quét cáp đầu → cuối, liệt kê **mọi** vết kể cả nhỏ, **không giới hạn số**, **không tên lớp**, giữ vùng chưa rõ; cấm câu tự hạn chế ("may need repair", "natural wear…") vì dự án trước làm mất lớp nhẹ | `configs/prompts/vlm_tim_vung.yaml` | khoá chữ; đo ở bước 6 |
| **Prompt lượt 2 — gọi tên** | gửi **2 ảnh** (ảnh thu nhỏ có khung quanh vùng + crop có lề); **M1** = chọn 1 lớp bật + được trả `uncertain` / `out_of_scope` / `not_defect` (QĐ 84) · M2 = hỏi 12 thuộc tính rồi luật G5 suy lớp | `vlm_chon_lop.yaml` · `declare.tao_m1_ho_so` | N1: **M1 0,58 vs M2 0,25 → M1 là cách gọi tên chính** (QĐ 81) |
| **Anchor** | 3 ảnh / lớp từ **3 nhóm vết khác nhau**, chỉ ở phần train của fold (không fold đang chấm, không video gold `_09` / `_14`), có `class_id` + `permitted_use: model_anchor` + lý do; máy chặn (`leak_guard.check_anchor_fid014`) | FID-014 §3.8 | **mặc định 0 anchor (QĐ 29); chưa đo 0 vs 3 ảnh** |
| **Chống rò** | tên tệp không vào prompt (mã ảnh mờ) · request kiểm trước khi gửi · gold không làm anchor | `leak_guard` | có test |

**1b. Hai thí nghiệm nền của bước 2** (đã DONE, số V0)
| Thí nghiệm | Hỏi gì | Kết quả chính |
|---|---|---|
| [EXP-016](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) — HYDRO_DATA trên 3.864 box chuyên gia | (a) cỡ vết theo bề rộng sợi · (b) cặp lớp đi cùng nhau · (c) box có tách được mức S1 không | **ĐẠT.** (a) độ dài trung vị (sợi): broken partial 1,7 · crushed 2,4–3,6 · welded 4,0–4,6 · deposit 5,4–6,3 · bent 9,8 · spaced 11,4–20,1 · broken extracted 12,9 · long scratch 18,9–23,6. (b) chỉ 2 cặp đi cùng ≥ 10 nhóm vết: **spaced ↔ welded 15 · spaced ↔ broken 13**; 13 / 21 cặp không bao giờ cùng nhóm. (c) **box không cho lại mức light** (bent 0 / 15 · crushed 0 / 24 · deposit 1 / 32 · long scratch 0 / 20) → mức phải do người / luật hình ảnh |
| [EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) — N1 gọi tên trên box chuyên gia | M2 (GPT trả 12 thuộc tính → luật G5 suy lớp) có hơn M1 (GPT chọn thẳng 1 trong 7) không? 236 vết, 3 lượt, KTC bootstrap theo 114 cụm | **KHÔNG ĐẠT (FAIL):** macro M1 **0,579** vs M2 **0,252**, Δ −0,33 [−0,39; −0,26]; độ phủ M1 0,99 / M2 0,51; ≈ 8,07 USD → **M1 là cách gọi tên chính, G5 chỉ khám phá** (QĐ 81). Đúng theo lớp (M1): long scratch 22 / 24 · spaced 68 / 81 · welded 11 / 17 · deposit 23 / 39 · broken 18 / 31 · crushed 10 / 29 · bent 2 / 15 |
**2. 7 lớp Hydro dễ nhầm ở đâu** (người = bài kiểm mù nội bộ; GPT Hydro = N1, 236 vết, đa số 3 lượt; GPT LineVue = pilot 82 box, prompt theo hồ sơ — V0)
| Cặp | Vì sao giống nhau | Người (bài kiểm mù) | GPT trên Hydro | GPT trên LineVue | Luật hiện có |
|---|---|---|---|---|---|
| **bent ↔ spaced** | cả hai có **khe giữa các sợi**; khác ở: sợi **cong / gập ngay tại khe** (khe hình thang) → bent · hai sợi **vẫn song song** (khe chữ nhật) → spaced | H-01 **PASS 16 / 18** | bent → spaced **6 / 15** · spaced → bent 2 / 81 | không gặp | `AUTOLINE_OPERATIONAL` (H-01) |
| **spaced ↔ broken** | spaced important thấy lớp sợi dưới — trông như chỗ sợi mất; khác ở: **chính sợi bị cắt / đứt / biến dạng** → broken | H-04 **PASS 17 / 20** | spaced → broken 4 / 81 · broken → spaced 1 / 31 | không gặp | `AUTOLINE_OPERATIONAL` (H-04) |
| **broken ↔ bent** | broken *partial* = sợi **biến dạng nhưng còn nối** — gần như bent | chưa kiểm | broken → bent **7 / 31** · bent → broken 4 / 15 | không gặp | `HYPOTHESIS` |
| **spaced ↔ welded** | vùng hàn thường nằm trong vùng giãn khe (15 nhóm vết có cả hai) | H-03 v2 **PASS 24 / 27** (người áp: Claude) | spaced → welded 1 / 81 | — | `AUTOLINE_OPERATIONAL` (QĐ 75) |
| **welded deep ↔ broken** | S1 *deep* = "sợi **đứt hẳn do hàn**" | T01: 1 / 3 welded deep chọn broken | welded → broken 2 / 17 | — | ghi chú người áp |
| **deposit ↔ welded** | **chấm đen / lỗ tối** của deposit trông như **rỗ bề mặt** của welded; welded nhẹ trông như lớp bám | H-02 **INCONCLUSIVE** (T03 21 / 27, 6 câu sai đều ở chấm đen / rỗ) | welded → deposit 2 · deposit → welded 2 | chấm đen LineVue: Andy **không vẽ** (Hydro không gán) | `UNRESOLVED` |
| **crushed ↔ long scratch** | cả hai là **vết trên mặt sợi**; Hydro tách bằng **độ dài theo sợi** (crushed trung vị 2,4–3,6 sợi · long scratch 18,9–23,6 sợi, EXP-016) | **chưa có bài kiểm** | crushed → long scratch **8 / 29** | crushed → long scratch **28 / 33** | `UNRESOLVED` — câu hỏi chuyên gia; dây bản rộng làm "độ dài theo sợi" khó đo |
| **crushed ↔ broken** | sợi bị dập biến dạng vs sợi biến dạng còn nối | chưa (ALN-129 T02 chờ) | crushed → broken 5 / 29 | 1 / 33 | `UNRESOLVED` |
| **deposit ↔ crushed / long scratch** | vết tối, ngắn trên mặt sợi | — | deposit → crushed 5 · → long scratch 5 / 39 | deposit → long scratch 2 / 9 | `UNRESOLVED` |
- **Mức (light / important) còn khó hơn lớp:** box chuyên gia **không** cho lại mức S1 ở mức light (1 / 91 khớp, EXP-016 M4); mức **đổi giữa các khung** của cùng một vết (39 / 236 cặp — E-01); mức spaced theo ảnh lệch nhãn cả hai chiều (E-03, E-04) → **mức = nhãn người**, máy không đoán.
- Dự án trước (V2, K8): GPT tự đặt tên **"gouge"** cho 17 vết crushed + 10 vết long scratch — cùng ranh giới khó.

**3. Hydro khác LineVue thế nào**
| | Hydro (CableInspect-AD) | LineVue (khách) |
|---|---|---|
| Ảnh | phông xanh, cáp nằm ngang to, có thước trong ảnh | nhìn từ trên xuống: rừng, ruộng, nền bê tông; giá kim loại ngay dưới cáp |
| Dây | 3 cáp sợi tròn | **≥ 3 dạng** (quan sát Andy, Claude xem 1 khung / video — V2): sợi **bản rộng** (~90 % ảnh, cả 2 video gold) · sợi tròn nhỏ giống Hydro · dây mảnh ít sợi |
| Cỡ vết | cạnh ngắn box trung vị **56–130 px** | pilot **27,8 px** (7 / 82 box < 16 px) → IoU 0,5 khắt khe hơn (câu hỏi mở Q9) |
| Phân bố lớp | spaced 34 % · deposit 16 % · broken 15 % … | pilot: long scratch 48 % · crushed 40 % · deposit 11 % · welded 1 % · **broken / bent / spaced 0** |
| Nhãn | 3.864 box chuyên gia, 193 nhóm vết | không có chuyên gia; thư mục "anomaly / good" **không tin được** (pilot: 2 ảnh anomaly không lỗi, 6 ảnh good có vết) |
| Hệ quả | chuẩn lớp + gold + train | giữ đủ 7 lớp (lớp hiếm như broken nguy hiểm nhất) · hồ sơ `linevue_exploratory` chỉ để thử · cân lớp khi train (Q8) · báo kết quả tách theo loại dây |

**4. Bước 2 đã xong chưa — 9 việc (backlog, V0 2026-11-02)**
| Mã | Việc | Trạng thái | Ở đâu trong báo cáo |
|---|---|---|---|
| ALN-055 | FID-014 khai báo lớp (12 thuộc tính, luật, từ điển, JSON Schema) | **Done** | §1 (J01) · SC-20261101-21 |
| ALN-056 | Code khai báo lớp FID-014 + 3 chỗ vướng `leak_guard` | **Done** | §1 · §0d chặn rò |
| ALN-123 | FID-007 v1.3 — 4 loại bất định D1b (người duyệt · máy · chưa có luật · ngoài phạm vi) | **Done** | §1 (5 trạng thái thay cho D1b khi chiếu sang bộ lớp mới) · SC-03 |
| ALN-126 | Chuẩn lớp có bằng chứng: EXP-016 · ca khó · bài kiểm mù T01 / T03 · card nhãn nguồn | **Done** | §1b · §2 (bảng cặp) · SC-20261101-13…19 |
| ALN-127 | FID-014 v1.2 — engine tách `thieu_thong_tin` + 5 nhãn nguồn | **Done** | §1 (class card nhãn nguồn) |
| ALN-119 | N1 = EXP-017: M2 vs M1 trên 236 vết Hydro | **Done — FAIL** (M1 0,58 vs M2 0,25 → M1 chính) | §1b · SC-20261101-26, 27 |
| ALN-043 | Code bộ lớp FID-007: manifest + `classes.py` + test + **T8 CVAT ĐẠT** + đợt 1 bộ lớp linh động | **Done** (đóng 02/11 — DoD đạt) | §1 · SC-03 · SC-20261101-27 |
| ALN-044 | **T11 pilot LineVue** (QĐ 83 vẽ mù trước) | **In Progress** — vòng 1 xong 25 / 25 · GPT M1 2 lần · **còn: biên bản T11a–d + vòng lặp T11c (vẽ lại ~10 ảnh, từ 03/11)** | SC-01, SC-03 |
| ALN-041 | Bộ lớp (cổng = FID-007 DONE) | **Chờ ALN-044** (không còn chờ Andy — QĐ 84 đã quyết bộ lớp) | SC-03 |
→ **Bước 2 chưa xong hết:** 7 / 9 Done; còn **T11 (ALN-044)** → khi xong thì **FID-007 DONE** → ALN-041 tự Done → đóng bước 2. Các bảng / hình của 7 việc đã xong đều có trong báo cáo (mục này + các mục gốc).
**Nổi bật**
1. J01 đã có đủ **type + class card + prompt** có phiên bản, máy kiểm; **anchor có luật chặn nhưng chưa đo** (mặc định 0).
2. Cặp có luật đã kiểm: bent ↔ spaced, spaced ↔ broken, spaced ↔ welded. Cặp **chưa có luật**: deposit ↔ welded, **crushed ↔ long scratch**, crushed ↔ broken, broken ↔ bent → máy trả `uncertain`, người quyết.
3. **crushed ↔ long scratch là ranh giới khó nhất trên LineVue** (GPT 28 / 33) — cần chuyên gia bên nhận; không tự đặt luật (Andy #556).

**Chờ Andy:** không có quyết định mới — mục tổng hợp.

**Hình**

![Ma trận nhầm Hydro](figs/SC-20261102-04_CAP_DE_NHAM/ma_tran_nham_hydro.png)

> **Hình — GPT M1 gọi tên 236 vết Hydro: ma trận nhầm lẫn** (V0, [EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) `ket_qua.json`). **Cách đọc:** hàng = lớp chuyên gia, cột = GPT gọi; số = số vết; màu đậm = tỉ lệ cao trong hàng. Đường chéo = đúng; ô đậm ngoài chéo = cặp dễ nhầm (bent → spaced, broken → bent, crushed → long scratch / broken).

![Phân bố Hydro vs LineVue](figs/SC-20261102-04_CAP_DE_NHAM/phan_bo_hydro_linevue.png)

> **Hình — Phân bố lớp: box chuyên gia Hydro vs box Andy vẽ mù trên pilot LineVue** (V0; LineVue chỉ 25 ảnh, một người không chuyên — không phải phân bố thật của LineVue). **Cách đọc:** xanh = Hydro, cam = LineVue; Hydro nhiều spaced / broken, LineVue gần như chỉ long scratch + crushed — lý do phải có bộ lớp linh động và cân lớp khi train.

![Cỡ sợi](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/co_soi.png)

> **Hình — Cỡ sợi ước Hydro vs LineVue** (EXP-000, V3 tự tương quan). **Cách đọc:** xanh = Hydro tụ quanh 32–35 px (EXP-016 sau đo chính thức 35–37 px, V0); cam = LineVue chỉ ước được vài ảnh, 56–74 px — sợi LineVue to gấp ~2 lần và chưa đo tin được (chờ tìm dải cáp, bước 3).

![Cụm và khoảng LineVue](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/lv_cum_va_khoang.png)

> **Hình — LineVue: cỡ cụm anomaly và khoảng cách giữa các cụm** (EXP-010, V0). **Cách đọc:** trái — mỗi cụm thường < 20 ảnh; phải — khoảng cách giữa 2 cụm (trục log), xanh đậm = khoảng có ảnh good (22), xám = không có (72) → ít mẫu cáp sạch làm mẫu âm; chia theo video, không theo ảnh.

![Box và mức S1](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/figs/m4_s1.png)

> **Hình — Cỡ box chuyên gia có cho lại mức S1 không** (EXP-016 M4, V0). **Cách đọc:** mức light gần như không bao giờ khớp ngưỡng S1 theo cỡ box → box là khung bao, mức phải do người / luật hình ảnh.

![Cặp đi cùng](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/figs/m3_cap.png)

> **Hình — Cặp lớp cùng có mặt trong một nhóm vết** (EXP-016 M3, V0). **Cách đọc:** chỉ spaced ↔ welded và spaced ↔ broken đi cùng ≥ 10 nhóm; "đi cùng" không có nghĩa là "khó phân biệt" — khó phân biệt chỉ đo bằng bài kiểm mù.

![Vùng cáp theo thân nghiêng](../../../../experiments/ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO/figs/tk_vung_cap_nghieng_9.jpg)

> **Hình — Vùng cáp Hydro theo thân cáp nghiêng, 9 ảnh mẫu** (EXP-013 thử khô, V0). **Cách đọc:** 2 đường đỏ = mép vùng cáp tìm bằng màu (không model); vết, sợi bung nằm trong vùng giữ; phần xanh ngoài vùng là nền sẽ bị tô. Chi tiết: [FID-003](../../../features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md).

<a id="sc-20261102-03"></a>
### SC-20261102-03 — QĐ 84: duyệt bảng chốt B01–B18 — bộ lớp linh động · CA-020 (phiên 11)
Hình: [figs/SC-20261102-03_QD84_BO_LOP/](figs/SC-20261102-03_QD84_BO_LOP/)
**Kế hoạch:** Bước 2 · J01 · ALN-041, ALN-043 · FID-007 v1.7 · CONS-034 — xem Phần A (1c)
**Làm gì**
- Andy đọc [ALN-CONS-034 v0.4](../../consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) (bảng chốt + §7 bảng tranh luận Andy ↔ 4 AI) → #589 **"Andy duyệt B01–B18 · commit"** → **QĐ 84**: CONS-034 v1.0 APPROVED · [SRS](../../../iso/SRS.md) v3.5 (DATA-001 ĐỔI) · [FID-007 v1.7](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · sửa phần lớp QĐ 18. [Nguồn](../../source/20261102_andy_aln_qd84_duyet_bo_lop_linh_dong.md)
- **CA-020:** khoá 7 lớp lệch đề bài James ("lớp mới của từng dự án khách") và phiếu CONS-027 §1.3 (Claude soạn) đã dặn AI "đổi bộ lớp = ngoài phạm vi" → tư vấn không nêu sớm.

**Nổi bật**
1. **7 lớp Hydro giữ nguyên** (mã 1–7, gold, fold, nhãn đã vẽ không đổi) — đặt vào khung **gói tài sản → danh mục → hồ sơ + khuôn nhãn**.
2. **Luôn có "other"** trên giao diện → `uncertain` / `out_of_scope` / `other_defect`, **không train như lớp**; `not_defect` (chấm đen…) = mẫu âm.
3. Thước đo phân tầng như lớp (B18); vết LineVue nhỏ cân bằng chuẩn hoá ảnh, không đổi thước.
4. Code **đợt 1** trong bước 2 (danh mục / hồ sơ / migration + test / CVAT + prompt / GPT pilot lại ≤ 1 USD); đợt 2 khi tới Stage 2.

- **CONS-034 v1.1 (Andy #590):** GPT rà v1.0 — đồng ý giữ B01–B18; khoá 3 cách hiểu (`not_defect` không phải lớp detector · `not_assessed` theo ảnh–lớp · IoU 0,5 chỉ là cấu hình ban đầu) + checklist nghiệm thu đợt 1 N1–N12.

- **Đợt 1 code xong (Andy #591):** `taxonomy.py` + gói `configs/domains/cable/` (danh mục + khoá + hồ sơ `hydro7`) + checklist N1–N12 (26 test; N2 trên gold Hydro thật: 3.864 box / 193 nhóm đọc lại y hệt) · 848 test xanh. **GPT M1 theo hồ sơ** (được trả `not_defect` / `out_of_scope`, ≈ 1,11 USD): vùng không lỗi bị gán lỗi **6 / 7 → 3 / 7**; box lỗi trùng Andy 42 / 82 (trước 44), 3 box lỗi bị gọi `not_defect`; crushed vẫn 0 / 33 (V0, kiểm vận hành prompt — không phải chứng minh độ chính xác).

**Việc tiếp:** biên bản T11a–d → FID-007 DONE → đóng bước 2 · REF-013 v1.2 (đóng CA-020) · vòng lặp T11c từ 2026-11-03.

**Thay đổi kiến trúc bộ lớp — chi tiết (QĐ 84, Andy #593 "rất quan trọng")**

**Yêu cầu đề bài — bộ lớp phải linh động.** Slide 1 của James: cold start chạy **"một lần / lớp / dự án"**, bước đầu là **J01 "Define class (type, anchors, prompts)"** — tức mỗi dự án khách tự khai báo lớp của mình; SRS §1 ghi mục tiêu là pipeline tự gán nhãn cho **"từng lớp mới của từng dự án khách"**. Andy (#560, #565): mỗi sản phẩm có phân loại lỗi khác nhau; Hydro chỉ là bộ lớp đầu tiên; thiết kế phải **linh động nhất có thể** — thêm lớp, bớt lớp, sang ngành khác mà không đập bỏ, và **luôn có "other"**. Thiết kế mới đáp ứng từng tình huống như sau:
| Tình huống (ví dụ của Andy) | Làm thế nào | Sửa gì |
|---|---|---|
| **Thêm lớp** — chấm đen, mốc, đổi màu, bong tróc | chuyên gia định nghĩa → thêm 1 mục vào danh mục (`class_id` ≥ 101) + bật trong hồ sơ; ảnh cũ tự thành `not_assessed` cho lớp mới | 1 tệp YAML + khoá lại; không sửa code, không vẽ lại ảnh cũ |
| **Bớt lớp** — bỏ bent / broken cho một loại cáp | bỏ khỏi danh sách `bat` của hồ sơ; nhãn cũ lớp đó tự chiếu thành `out_of_scope` | 1 dòng trong hồ sơ; nhãn gốc không mất |
| **Gộp lớp** — crushed + long scratch khi không phân biệt được | `anh_xa` trong hồ sơ: 2 mã → 1 nhãn hiển thị | 1 dòng; chiếu ngược về mã gốc được |
| **Sản phẩm / khách khác cùng ngành** — LineVue dây bản rộng | hồ sơ riêng ở tầng 3, dùng chung danh mục `cable` | 1 tệp hồ sơ |
| **Ngành khác** — lò hơi, thiết bị áp lực, gỉ sét, ăn mòn | gói mới `boiler/` song song `cable/` (danh mục + hồ sơ + class card + bộ chuyển dữ liệu), theo template `cable/` | thư mục mới; Hydro không bị đụng |
| **Chưa rõ là lỗi gì** | nút "other" → `uncertain` / `out_of_scope` / `other_defect`; không phải lỗi → `not_defect` | có sẵn trong lõi |

**Vì sao phải đổi ngay.** Thiết kế cũ khoá cứng đúng 7 lớp Hydro, cấm `other` — lệch đề bài (CA-020). Pilot LineVue cho thấy hệ quả (V0): GPT bị ép chọn 1 trong 7 lớp nên gán lỗi cho 6 / 7 vùng Andy cho là không lỗi; LineVue gần như chỉ có xước / crushed / deposit; nhiều loại dây (quan sát Andy). Ngành khác (lò hơi, thiết bị áp lực) có lớp hoàn toàn khác. Chuyên gia hiện chỉ có Hydro.

**Kiến trúc mới — 3 tầng cấu hình + 1 khuôn nhãn:**
| Thành phần | Là gì | Hiện có | Sau này |
|---|---|---|---|
| Tầng 1 · gói tài sản | thư mục cấu hình một loại tài sản | `cable/` (Hydro + LineVue) | `boiler/`… do chuyên gia bên nhận viết theo template `cable/` |
| Tầng 2 · danh mục lớp | mọi lớp của gói; `class_id` bất biến, chỉ đổi vòng đời (`deprecated / merged / split / superseded`) | 7 lớp Hydro, mã 1–7 | chuyên gia thêm lớp (mã ≥ 101) |
| Tầng 3 · hồ sơ | lớp bật + ánh xạ hiển thị (gộp lớp) | `hydro7` (bật 7) | `linevue_exploratory` (thử) · hồ sơ theo khách |
| Khuôn nhãn | mỗi box ghi: lớp · mức · hình học · trạng thái · thuộc tính tuỳ chọn | dùng chung mọi gói | không đổi |

**5 trạng thái ngoài lớp (dùng chung):** `not_defect` (chấm đen, bóng… — **mẫu âm** khi train, không phải lớp) · `uncertain` · `out_of_scope` (lớp có trong danh mục nhưng không bật) · `other_defect` (lỗi thật chưa có lớp) · `not_assessed` (ảnh chưa xét lớp mới — không bao giờ thành mẫu âm). Nút **"other"** trên CVAT dẫn tới `uncertain` / `out_of_scope` / `other_defect` — đúng nguyên tắc Andy "bao giờ cũng có other".

**Không đổi:** 7 lớp Hydro, gold Hydro (3.864 box / 193 nhóm đọc lại y hệt — test N2), chia fold, nhãn đã vẽ (T8, T11), số đo cũ, cấu hình CVAT T8, prompt M1 của EXP-017.

**Thước đo phân tầng như lớp (B18):** lõi (công thức ghép, P / R, KTC, FP trên `not_defect`, giờ người) dùng chung · gói (đơn vị lấy mẫu, box hay mask, IoU) · hồ sơ (lớp chấm, phiên bản). Vết LineVue nhỏ (box trung vị 27,8 px vs Hydro 56–130 px) → cân bằng bằng chuẩn hoá ảnh, IoU 0,5 chỉ là cấu hình ban đầu.

**Đã làm (đợt 1):** `src/autoline/taxonomy.py` + `configs/domains/cable/` + 26 test nghiệm thu N1–N12 (CONS-034 §4.2) · 848 test xanh · GPT theo hồ sơ: gán lỗi bừa 6 / 7 → 3 / 7. **Đợt 2 (Stage 2):** detector + thước chấm số lớp động.

**Quy trình ra quyết định:** phiếu CONS-033 → 4 nguồn (Claude, Copilot, GPT, Grok) → tổng hợp CONS-034 (bảng chốt B01–B18 + bảng tranh luận Andy ↔ AI) → GPT rà lại, đồng ý → Andy duyệt (QĐ 84).
**Hình**

![Khung bộ lớp](figs/SC-20261102-03_QD84_BO_LOP/khung_bo_lop.png)

> **Hình — Khung bộ lớp linh động sau QĐ 84** (sơ đồ, V0 theo CONS-034). **Cách đọc:** khối xanh = đang có (chỉ Hydro); khối xám = để trống cho chuyên gia bên nhận; khối trắng = khuôn nhãn dùng chung.

![GPT trước / sau](figs/SC-20261102-03_QD84_BO_LOP/gpt_truoc_sau.png)

> **Hình — GPT M1 trên 90 box pilot: prompt cũ (ép 7 lớp) vs prompt theo hồ sơ** (V0, kiểm vận hành prompt — không phải chứng minh độ chính xác). **Cách đọc:** cam = cũ, xanh = mới; trái: số vùng không lỗi bị gán lỗi (càng thấp càng tốt); giữa: box lỗi trùng lớp Andy; phải: box lỗi thật bị gọi `not_defect` (cái giá phải trả).

<a id="sc-20261102-02"></a>
### SC-20261102-02 — Tư vấn bộ lớp linh động: CONS-033 → CONS-034 (3 nguồn), bảng chốt B01–B14 (phiên 11)
Hình: [figs/SC-20261102-02_CONS034_BO_LOP/](figs/SC-20261102-02_CONS034_BO_LOP/)
**Kế hoạch:** Bước 2 · J01 · ALN-044, ALN-041 · FID-007 · CONS-033 / 034 — xem Phần A (1c)
**Làm gì**
- T11 bước GPT M1 (QĐ 83, [scripts/t11_m1.py](../../../../scripts/t11_m1.py)): 90 box vòng 1 × 3 lượt ≈ **1,07 USD** → trùng Andy **44 / 82** (long scratch 38 / 39 · deposit 5 / 9 · welded 1 / 1 · **crushed 0 / 33**, 25 → long scratch); 7 / 8 vùng "không phải lỗi / chưa rõ" GPT vẫn gán lỗi (V0).
- Andy #557–#565: bộ lớp phải **linh động** (thêm / bớt lớp, ngành khác), **luôn có other**; #556 không đoán mò — chuyên gia bên nhận cung cấp chi tiết. Claude soạn phiếu [ALN-CONS-033](../../consultations/ALN-CONS-033_20261102_CONSULTATION_REQUEST_BO_LOP_LINH_DONG.md); 3 nguồn trả lời (Claude · Copilot · GPT) → tổng hợp [ALN-CONS-034](../../consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) v0.1.

**Nổi bật**
1. 3 / 3 nguồn: giữ hướng, **không đập bỏ**; 7 lớp Hydro thành bộ lớp chuẩn đầu tiên có phiên bản; **không train `other` như một lớp**; nhãn gốc bất biến; không tự định nghĩa lớp mới.
2. Bảng chốt **B01–B14**: gói tài sản → danh mục (`class_id` bất biến, `deprecated`, `cha` tuỳ chọn) → hồ sơ (lớp bật + ánh xạ) · 5 trạng thái ngoài lớp (`not_defect` = mẫu âm; `uncertain` / `out_of_scope` / `other_defect` / `not_assessed` = bỏ qua) · giao diện luôn có mục "other" · chia 2 đợt code.
3. Sai sót phát hiện: phiếu CONS-027 §1.3 (Claude soạn) đã dặn AI "đổi bộ lớp = ngoài phạm vi" → sẽ ghi CA khi có QĐ.

- **v0.2 (Andy #570):** thêm nguồn thứ 4 **Grok** — tích cực, ít phản biện; Claude phân tích sâu thấy 6 chỗ sai / mâu thuẫn (Q7 ghi "không nên để chuyên gia bên nhận làm domain pack" — ngược chính Grok · cho đổi nghĩa lớp trên cùng mã · `other` 2 nghĩa · thiếu `not_assessed` · nói Hydro công bố định nghĩa lớp — sai V0 · code trước FID). Nhận 1 ý: gói `cable` làm **template** cho chuyên gia bên nhận (B02). Hình giữ số 3 nguồn v0.1.

**Chờ Andy:** duyệt B01–B14 → QĐ (thay SRS-DATA-001, sửa QĐ 18) + CA.

**Hình**

![Đồng thuận CONS-034](figs/SC-20261102-02_CONS034_BO_LOP/dong_thuan.png)

> **Hình — Mức đồng thuận 3 nguồn trên 15 điểm so sánh** (V0, đếm từ §3 CONS-034). **Cách đọc:** xanh đậm = cả 3 đồng ý; xanh nhạt = 2 / 3, đã nhận; xám = khác nhau, bảng chốt chọn phương án gộp.
<a id="sc-20261102-01"></a>
### SC-20261102-01 — QĐ 83: T11 pilot vẽ mù trước (thay QĐ 57) · vòng 1 xong 25 / 25 (phiên 11)
Hình: [figs/SC-20261102-01_T11_VONG1/](figs/SC-20261102-01_T11_VONG1/)
**Kế hoạch:** Bước 2 · J01 · ALN-044 (T11) · FID-007 v1.6 — xem Phần A (1c)
**Làm gì**
- `ve.html` khó dùng (Andy #533–#534: không undo) → T11 chuyển sang **CVAT local** ([scripts/cvat_t11.py](../../../../scripts/cvat_t11.py) + 4 test; task 49, 25 ảnh, không đề xuất GPT). Andy vẽ mù vòng 1 xong 25 / 25, khoá `runs/ALN-044/cvat/vong1_khoa_20261102_b2.json` sha `1354d48b9079…` (bản 1 `cf94dadc…` giữ lại; bản 2 thêm 6 bat_dinh ở P09, vẫn mù).
- Andy #555 → **QĐ 83**: T11 = **vẽ mù trước** (thiết kế A), thay QĐ 57 · trần GPT M1 pilot **3 USD** · mẫu âm `khong_phai_loi` ghi đề xuất, quyết ở bước train → [FID-007 v1.6](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) §3.7. [Nguồn](../../source/20261102_andy_aln_qd83_t11_mu_truoc.md)

**Nổi bật**
1. Vòng 1: **82 box lớp** — long scratch 39 · crushed 33 · deposit 9 · welded 1; **broken / bent / spaced = 0** · 8 bat_dinh · 5 ảnh không lỗi (V0).
2. Andy quan sát (#538–#547, [nguồn](../../source/20261102_andy_aln_quan_sat_linevue_khac_hydro.md)): **LineVue có nhiều loại dây** — video mới sợi bản rộng (~90 % ảnh, cả gold 09 / 14), video cũ sợi tròn nhỏ giống Hydro, `old_old_video_1` dây mảnh (Claude xem 1 khung / video, V2) → báo kết quả tách theo loại dây.
3. Nhãn thư mục LineVue lệch Andy: 2 ảnh `anomaly` Andy thấy không lỗi, 6 ảnh `normal` Andy vẽ được box (V0).
4. Quy ước: chấm đen **không vẽ** (không deposit, không mold — QĐ 18); vết đen bất định → `bat_dinh khong_phai_loi`.

**Việc tiếp:** từ 2026-11-03 Claude chạy GPT M1 25 ảnh (≤ 3 USD) → Andy so + vẽ lại ~10 ảnh → biên bản T11a–d → FID-007 DONE → đóng bước 2.

**Hình**

![T11 vòng 1](figs/SC-20261102-01_T11_VONG1/t11_vong1.png)

> **Hình — Số box theo lớp, T11 vòng 1 vẽ mù** (V0). **Cách đọc:** thanh xanh = box lớp Hydro; thanh xám = vùng bất định. Ba lớp về sợi (broken / bent / spaced) không gặp trên 25 ảnh.
<a id="sc-20261101-28"></a>
### SC-20261101-28 — QĐ 82: duyệt ALN-REF-015 chuẩn 7 lớp có hình (phiên 11)
Hình: [figs/SC-20261101-28_REF015_DUYET/](figs/SC-20261101-28_REF015_DUYET/)
**Kế hoạch:** Bước 2 · J01 · ALN-131 · FID-007 (REF-015) — xem Phần A (1c)
**Làm gì**
- Andy #525 "duyệt ALN-131: duyệt REF-015" → **QĐ 82**: [ALN-REF-015 v1.0](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) APPROVED, nội dung không đổi; ALN-131 Done. [Nguồn](../../source/20261101_andy_aln_qd82_duyet_ref015.md)

**Nổi bật**
1. Người kiểm ở pilot T11 có chuẩn 7 lớp có hình đã duyệt (S1 + Figure 1 Hydro + luật H-01…H-04 + ảnh box chuyên gia), dùng cùng card RPT-009 (V0).
2. Cổng bước 2: **8 / 9** — chỉ còn T11 pilot LineVue (ALN-044).

**Chờ Andy:** "ok T11" để Claude dựng pilot.

**Hình**

![Cổng bước 2](figs/SC-20261101-28_REF015_DUYET/cong_buoc2.png)

> **Hình — Cổng bước 2 sau QĐ 82** (V0). **Cách đọc:** chấm xanh = xong; còn 1 vòng xám = T11 pilot.

<a id="sc-20261101-27"></a>
### SC-20261101-27 — QĐ 81: FID-007 v1.5 (T8 / T9 / T10 đạt) · FID-014 v1.4 — M1 là cách gọi tên chính (phiên 11)
Hình: [figs/SC-20261101-27_BUOC2_CONG/](figs/SC-20261101-27_BUOC2_CONG/)
**Kế hoạch:** Bước 2 · J01 · ALN-041, ALN-043 · FID-007 v1.5 · FID-014 v1.4 — xem Phần A (1c)
**Làm gì**
- **T8 ĐẠT** (#523): CVAT project thử — 7 / 7 lớp, phiên bản + hash manifest khớp, box trống mức bị chặn; project đã xoá (QĐ 55). ALN-056, ALN-130 Done (`.gitattributes` 9 / 9 tệp khoá khớp sha).
- Andy #524 chọn T9 "Đã xem", T10 + áp N1 "Đồng ý" → **QĐ 81**: [FID-007 v1.5](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) (T8–T10 đạt, §3.2 trỏ card RPT-009 + REF-015) · [FID-014 v1.4](../../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) DONE: M1 gọi tên chính, G5 khám phá. [Nguồn](../../source/20261101_andy_aln_qd81_t9_t10_ap_n1.md)

**Nổi bật**
1. Cổng bước 2: **7 / 9 mục xong**; còn ALN-131 (Andy duyệt REF-015) + T11 pilot LineVue (ALN-044, dùng M1) (V0).
2. Quyết định G5 theo đúng luật đăng ký trước — không giữ vì đã đầu tư; code G5 giữ cho nghiên cứu, không xoá.

**Chờ Andy:** duyệt REF-015 · cho Claude dựng T11 pilot (chọn 20–30 ảnh LineVue không gold + GPT M1, hỏi trần USD).

**Hình**

![Cổng bước 2](figs/SC-20261101-27_BUOC2_CONG/cong_buoc2.png)

> **Hình — Cổng bước 2 · Define class sau QĐ 81** (V0). **Cách đọc:** chấm xanh = xong, vòng xám = còn; 2 mục còn lại đều cần giờ của Andy.

<a id="sc-20261101-26"></a>
### SC-20261101-26 — EXP-017 N1 DONE — FAIL: GPT chọn lớp thẳng tốt hơn rõ so với thuộc tính + luật G5 (phiên 11)
Hình: [figs/SC-20261101-26_N1_FAIL/](figs/SC-20261101-26_N1_FAIL/)
**Kế hoạch:** Bước 2 · J01 · ALN-119 · EXP-017 — xem Phần A (1c)
**Làm gì**
- Lượt chính thức [ALN-EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) (`run_exp` COMPLETED): 1.416 / 1.416 lượt `gpt-6.1-sol`, 0 lỗi; 236 vết Hydro × 3 lượt × 2 nhánh. Chấm theo tiêu chí khoá trước (QĐ 78) — [kết quả](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/ket_qua.json).

**Nổi bật**
1. **M1 (GPT chọn 1 trong 7) macro 0,579 · M2 (12 thuộc tính + luật) 0,252 · Δ −0,327, KTC [−0,394; −0,260] → FAIL** (V0). Độ phủ M2 51 % < 60 %.
2. M2 gọi 0 / 39 deposit, 0 / 17 welded, 0 / 15 bent — luật deposit ↔ welded `UNRESOLVED` + thiếu thông tin; khi M2 có gọi tên thì đúng 0,675 ≈ M1 0,661 → `uncertain` không lọc ra phần chắc hơn (V0).
3. Thiên lệch tiếp xúc không đổi kết luận (nhóm đã xem / không xem: M2 0,251 / 0,253). Chi phí ≈ 8,07 USD (giá V2), 0,034 USD / vết.

**Chờ Andy:** áp quyết định F07 — G5 (thuộc tính → lớp) ra khỏi phân lớp chính, **M1 là cách gọi tên ứng viên**; sửa FID-014 + T11 pilot dùng M1.

**Hình**

![N1 theo lớp](figs/SC-20261101-26_N1_FAIL/n1_theo_lop.png)

> **Hình — Tỉ lệ gọi đúng lớp chuyên gia, theo lớp** (V0, 236 vết Hydro). **Cách đọc:** xanh = GPT chọn lớp thẳng, cam = thuộc tính + luật; cam thấp hơn ở 6 / 7 lớp (chỉ crushed cao hơn), 3 lớp cam = 0 % → bỏ luật thuộc tính khỏi phân lớp chính.

<a id="sc-20261101-25"></a>
### SC-20261101-25 — QĐ 80: trần 11 USD — N1 bắt đầu lượt chính thức (phiên 11)
Hình: [figs/SC-20261101-25_N1_TRAN_11USD/](figs/SC-20261101-25_N1_TRAN_11USD/)
**Kế hoạch:** Bước 2 · J01 · ALN-119 · EXP-017 — xem Phần A (1c)
**Làm gì**
- Andy #508 "ok 11usd" → **QĐ 80**: giá V2 $2 / $10 mỗi 1 M token (chưa xác nhận), trần 11 USD tính cả lượt đã gọi; [README ALN-EXP-017 v1.1](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) APPROVED chạy chính thức. [Nguồn](../../source/20261101_andy_aln_qd80_n1_tran_11usd.md)
- Phần chấm `cham()` + 5 test đỏ trước (27 test N1); thử trên kết quả giả: 236 đơn vị, 114 cụm, KTC Δ ngẫu nhiên ≈ ± 0,07.
- Chạy qua `run_exp.py` (lượt `run-20261102t020746z-18f035`); lúc ghi mục này 97 / 1.416 lượt, 0 lỗi, model trả `gpt-6.1-sol` (V0).

**Nổi bật**
1. Ước cũ backlog "2–3 USD" thấp ~3 lần — dự kiến thật ≈ 8,2 USD (V3 ngoại suy thử khô).
2. Số phụ T9 GPT vs đo máy **không** thêm vào đăng ký trước (Andy chưa trả lời — CA-012).

**Chờ Andy:** không — kết quả + kết luận F07 ghi mục sổ cái riêng khi chạy xong.

**Hình**

![Chi phí N1](figs/SC-20261101-25_N1_TRAN_11USD/chi_phi_n1.png)

> **Hình — Chi phí N1: dự kiến so với trần** (V3 dự kiến, giá V2). **Cách đọc:** trần 11 USD cao hơn dự kiến ~35 % để bù lượt gọi lại và dao động token; vượt trần thì code dừng.

<a id="sc-20261101-24"></a>
### SC-20261101-24 — QĐ 79: N1 có code + thử khô đạt — chỉ còn chờ trần USD để chạy chính thức (phiên 11)
Hình: [figs/SC-20261101-24_N1_THU_KHO/](figs/SC-20261101-24_N1_THU_KHO/)
**Kế hoạch:** Bước 2 · J01 · ALN-119 · EXP-017 — xem Phần A (1c)
**Làm gì**
- Andy #502 chỉ khoá OpenAI ở LVL `docs/.env` (đọc lúc chạy, không chép / không in) · #503 "ok" → **QĐ 79**: model `gpt-6.1-sol`, [README ALN-EXP-017 v1.0](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) APPROVED cho code + thử khô. [Nguồn](../../source/20261101_andy_aln_qd79_n1_model_thu_kho.md)
- `config.yaml` + `n1.py` + 22 test viết đỏ trước (chọn đơn vị, 2 ảnh khung ngoài box, đa số M1, macro `uncertain` = sai, bootstrap cụm ghép cặp, bảng F07, chặn chi phí), phá thử 5 / 5.

**Nổi bật**
1. Thử khô 5 đơn vị × 2 nhánh: **10 / 10 lượt đúng schema**, 0 lần gọi lại; M2 ≈ 2.380 + 265 token / lượt, M1 ≈ 1.631 + 94 (V0). Không chấm đúng / sai ở thử khô.
2. Lượt chính 1.416 lượt ≈ **2,84 triệu token vào + 0,25 triệu ra** (V3 ngoại suy); code chặn chạy chính thức khi chưa có đơn giá + trần.

**Chờ Andy:** trần USD (+ đơn giá `gpt-6.1-sol` nếu Andy có) → Claude viết phần chấm + chạy chính thức.

**Hình**

![Token thử khô](figs/SC-20261101-24_N1_THU_KHO/token_thu_kho.png)

> **Hình — Token trung bình mỗi lượt gọi GPT, thử khô N1** (V0, 5 lượt / nhánh). **Cách đọc:** M2 hỏi 12 thuộc tính nên prompt dài hơn và trả lời dài hơn M1 (~1,5 lần token); phần lớn chi phí là token vào (ảnh + prompt).

<a id="sc-20261101-23"></a>
### SC-20261101-23 — QĐ 78: chốt tiêu chí N1 (gọi tên trên Hydro, M2 vs M1) trước khi chạy · ALN-043 D1b xong (phiên 11)
Hình: [figs/SC-20261101-23_N1_README/](figs/SC-20261101-23_N1_README/)
**Kế hoạch:** Bước 2 · J01 · ALN-119, ALN-043 · EXP-017 · FID-007 — xem Phần A (1c)
**Làm gì**
- ALN-043 (`5f2e45c`): [classes.py](../../../../src/autoline/classes.py) D1b — 4 loại bất định × 14 mã đóng, nguồn tạo bắt buộc, `de_xuat_may` không bị người ghi đè; 41 test viết trước, phá thử 8 / 8.
- ALN-119: [README ALN-EXP-017 v0.2](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) — Andy chọn 4 khuyến nghị → **QĐ 78**: δ = 0,10 · độ phủ M2 ≥ 60 % · toàn bộ 236 đơn vị · M1 3 lượt, không nhánh khám phá tốn tiền. [Nguồn](../../source/20261101_andy_aln_qd78_chot_tieu_chi_n1.md)

**Nổi bật**
1. Luật PASS / INCONCLUSIVE / FAIL của G5 khoá **trước** khi có số nào — không chọn nhánh sau khi xem kết quả (F29) (V0).
2. 95 / 236 đơn vị thuộc nhóm Andy đã xem khi đặt luật → kết quả trên các nhóm đó có thể lạc quan; báo tách (V0).

**Chờ Andy:** câu 6 — model GPT + cách gọi API + trần USD → README APPROVED → viết `n1.py` + test đỏ trước.

**Hình**

![Đơn vị N1 theo lớp](figs/SC-20261101-23_N1_README/don_vi_n1.png)

> **Hình — 236 đơn vị (nhóm vết, lớp) N1 theo lớp** (V0, đếm trên `data/raw`). **Cách đọc:** xanh = nhóm Andy không xem khi đặt luật, cam = đã xem; welded chỉ 3 đơn vị chưa xem → chỉ số chính dùng toàn bộ 236, báo tách hai phần.

<a id="sc-20261101-22"></a>
### SC-20261101-22 — Tổng kết phiên 10 (tin #437–#494): 8 QĐ · 1 EXP DONE · 1 FID DONE · 2 bài kiểm mù · test 654 → 746
Hình: [figs/SC-20261101-22_TONG_KET_PHIEN_10/](figs/SC-20261101-22_TONG_KET_PHIEN_10/)
**Kế hoạch:** Quản lý phiên 10 · bước 2 — xem Phần A (1c)
**Làm gì**
- 58 tin Andy · QĐ 70–77 · duyệt: EXP-016 v1.0, tiêu chí T01, 4 luật, card v0.1, H-03, FID-014 v1.3, T12 · tư vấn: GPT (bản chép, không mở CONS) · CA: 0 (3 sai sót ghi ở [SES-10](../../sessions/2026-11/ALN-SES-20261101-10.md)) · commit cff73ee, 56f9eae, 59afbf7 (chưa push).

**Nổi bật**
1. **Define class có bằng chứng lần đầu:** 3 luật cặp qua kiểm mù (bent↔spaced, spaced↔broken, spaced↔welded); phần còn lại `UNRESOLVED` trung thực (V0).
2. **Ô J01 có code:** từ điển + engine G5 + prompt / schema + leak_guard, 50 test viết trước (V0).
3. **Mức S1 không suy được từ box / 1 ảnh** (đổi theo khung, lệch hai chiều) → giữ nhãn người (V0).

**Chờ Andy:** ALN-131 REF-015 · ALN-129 T02 · ALN-130 `.gitattributes` · push.

**Hình**

![Test phiên 10](figs/SC-20261101-22_TONG_KET_PHIEN_10/test_phien10.png)

> **Hình — Số test xanh qua các mốc phiên 10** (V0). **Cách đọc:** mỗi chấm = toàn bộ test chạy xanh tại mốc; tăng 92 test (EXP-016, từ điển + g5, prompt / leak_guard), không mốc nào đỏ.

<a id="sc-20261101-21"></a>
### SC-20261101-21 — QĐ 77: FID-014 v1.3 DONE — ô James J01 "Define class" có code + test (phiên 10)
Hình: [figs/SC-20261101-21_FID014_DONE/](figs/SC-20261101-21_FID014_DONE/)
**Kế hoạch:** Bước 2 · J01 · ALN-056 · FID-014 v1.3 — xem Phần A (1c)
**Làm gì**
- ALN-056 đợt 1 (`56f9eae`): [từ điển](../../../../configs/class_cards/hydro7_tu_dien.yaml) + `declare.py` + `g5.py` · đợt 2: [prompt + schema](../../../../configs/prompts/) + 3 chỗ vướng `leak_guard` + RUN_INFO phiên bản · Andy #494 "ct12 ok" → **QĐ 77** [FID-014 v1.3 DONE](../../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md).

**Nổi bật**
1. Engine G5 chạy đúng card có bằng chứng: bent↔spaced, spaced↔broken, spaced↔welded ra lớp gợi ý; deposit↔welded luôn `uncertain`; luật giả thuyết chỉ ở chế độ thí nghiệm (V0, 50 test viết trước + phá thử 4 / 4).
2. Prompt / schema **sinh từ từ điển** → tên lớp, thuộc tính không thể lệch card (T13); câu gửi GPT bỏ chữ "deposit" (từ điển 0.2.1) (V0).

**Chờ Andy:** không — tiếp ALN-043 → ALN-119 N1.

**Hình**

![Bằng chứng luật](figs/SC-20261101-21_FID014_DONE/bang_chung_luat.png)

> **Hình — Bằng chứng của các luật engine dùng** (V0, cùng hình SC-16). **Cách đọc:** chỉ luật PASS (xanh lá) được engine dùng ở chạy chính; luật INCONCLUSIVE → `uncertain`.

<a id="sc-20261101-20"></a>
### SC-20261101-20 — QĐ 76: FID-014 v1.3 APPROVED + ALN-REF-015 chuẩn 7 lớp có hình — vào code (phiên 10)
Hình: [figs/SC-20261101-20_FID014_V13/](figs/SC-20261101-20_FID014_V13/)
**Kế hoạch:** Bước 2 · J01 · ALN-056 · FID-014 v1.3 — xem Phần A (1c)
**Làm gì**
- Andy #490 → [ALN-REF-015](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) (S1 + Figure 1 Hydro + 12 ảnh box chuyên gia + GPT diễn giải + H-01…H-04) · Andy #492 "ok" → **QĐ 76** [FID-014 v1.3 APPROVED](../../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) §3.12.

**Nổi bật**
1. Engine dùng **3 luật cặp có bằng chứng** qua thuộc tính: bent↔spaced (T4 / T1), spaced↔broken (T3 / T1), spaced↔welded (T6 / T1); deposit↔welded luôn `uncertain` (V0).
2. Ảnh "GPT 7 CLASSES" **không phải Hydro** (lớp "melted", thiếu long scratch) — không dùng làm chuẩn ảnh; chữ GPT chỉ là diễn giải khi trùng luật đã kiểm (V1).

**Chờ Andy:** không — Claude code ALN-056.

**Hình**

![Hydro Figure 1](figs/SC-20261101-20_FID014_V13/hydro_figure1.png)

> **Hình — Ảnh mẫu Hydro (Figure 1 bài báo)** (V1). **Cách đọc:** ảnh thật, nhãn chuyên gia Hydro (lớp + mức) — chuẩn ảnh duy nhất từ Hydro; card AutoLine thêm luật đã kiểm, không thay ảnh này.

<a id="sc-20261101-19"></a>
### SC-20261101-19 — QĐ 75: card có 3 luật cặp đã kiểm (H-01, H-03, H-04) — ALN-126 xong (phiên 10)
Hình: [figs/SC-20261101-19_H03_OPERATIONAL/](figs/SC-20261101-19_H03_OPERATIONAL/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · RPT-009 — xem Phần A (1c)
**Làm gì**
- Andy #484 "ok làm nhanh" → **QĐ 75**: H-03 v2 spaced ↔ welded → `AUTOLINE_OPERATIONAL` ([RPT-009 v1.2](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) §5.1) · commit phiên 10.

**Nổi bật**
1. Card: **3 luật cặp đã qua kiểm** — bent↔spaced (Andy 16 / 18), spaced↔broken (Andy 17 / 20), spaced↔welded (Claude áp 24 / 27, không mù hoàn toàn) (V0).
2. Còn `UNRESOLVED`: deposit↔welded (H-02 v3 = giả thuyết "bề mặt kim loại chảy / hư mới là welded", cần dữ liệu welded mới), crushed, long scratch, mọi mức đo bằng box (V0).

**Chờ Andy:** không — tiếp ③ ALN-056 ∥ ALN-043.

**Hình**

![H-03](figs/SC-20261101-19_H03_OPERATIONAL/h03_bang_chung_t03.png)

> **Hình — Bằng chứng H-03** (V0, cùng hình SC-18). **Cách đọc:** dòng xanh lá dưới = H-03 v2 PASS (cận dưới KTC 72 % ≥ 60 %) → vào card; dòng cam trên = H-02 chưa qua → `UNRESOLVED`.

<a id="sc-20261101-18"></a>
### SC-20261101-18 — T03: đóng welded bằng người áp khác Andy — H-03 PASS, H-02 vẫn chưa (phiên 10)
Hình: [figs/SC-20261101-18_T03_WELDED/](figs/SC-20261101-18_T03_WELDED/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · RPT-009 (T03) — xem Phần A (1c)
**Làm gì**
- Andy #481 "làm cho xong" → chọn "claude làm cho tôi test" + "v2 thêm deep" → khoá luật v2 → khoá T03 (mọi 17 nhóm welded + 10 deposit + 10 spaced, ảnh tên trung tính) → Claude áp luật, lưu bài trước khi chấm → [RPT-009 v1.1 §4.5](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md).

**Nổi bật**
1. **H-03 v2 spaced ↔ welded PASS** 24 / 27 (89%, KTC 72%–96%) — luật Andy truyền được cho người áp khác (V0; người áp = Claude, không mù hoàn toàn).
2. **H-02 v2 deposit ↔ welded INCONCLUSIVE** 21 / 27 (78%, cận dưới 59% < 60 %): 3 deposit có **chấm đen** bị gọi welded theo dấu hiệu "rỗ"; 2 welded nhẹ trông như lớp bám (V0).
3. Welded nhận 14 / 17 — dễ nhận khi có kim loại chảy / cục bóng; khó khi chỉ là vệt / chấm (V0).

**Chờ Andy:** nâng H-03 lên `AUTOLINE_OPERATIONAL` dù người áp là Claude? · H-02 cần dấu hiệu tách chấm đen deposit với lỗ rỗ welded.

**Hình**

![T03](figs/SC-20261101-18_T03_WELDED/t03_ket_qua.png)

> **Hình — T03, luật welded v2 do Claude áp** (V0). **Cách đọc:** chấm = tỉ lệ đúng, vạch = KTC 95 %; vùng xanh ≥ 80 %. Xanh lá = PASS; cam = INCONCLUSIVE (cận dưới < 60 %).

<a id="sc-20261101-17"></a>
### SC-20261101-17 — QĐ 74: card 7 lớp có bằng chứng (v0.1) — RPT-009 v1.0 APPROVED, ALN-126 bước 3–5 xong (phiên 10)
Hình: [figs/SC-20261101-17_CARD_V01/](figs/SC-20261101-17_CARD_V01/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · RPT-009 — xem Phần A (1c)
**Làm gì**
- Andy #476 "làm card" → Claude soạn card truy từng trường tới bằng chứng → Andy #478 "ok" → **QĐ 74**: [RPT-009 v1.0 APPROVED](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) §5.1 card · §3.2 H-05 · §7 nhật ký tiếp xúc.

**Nổi bật**
1. **Chuẩn lớp có bằng chứng đầu tiên:** 2 luật `AUTOLINE_OPERATIONAL` — H-01 bent ↔ spaced (thay "luôn uncertain" cũ), H-04 spaced ↔ broken (V0, T01).
2. **Phần còn lại trung thực là `UNRESOLVED`:** welded (3 vết chưa xem), crushed, long scratch, và **mọi mức đo bằng box** → engine gán `uncertain` / giữ nhãn người (V0).
3. H-05 (mức deposit theo độ nhô) ghi là `HYPOTHESIS`, cần tập kiểm mới. Sổ lượt nhìn: mỗi fold đã nhìn **3 lần**; dòng ca khó **ghi bù** (Claude quên ghi lúc xảy ra) (V0).

**Chờ Andy:** không — tiếp ③ ALN-056 (đưa card vào `hydro7_tu_dien.yaml`) ∥ ALN-043 · commit.

**Hình**

![Bằng chứng card](figs/SC-20261101-17_CARD_V01/card_bang_chung_t01.png)

> **Hình — Bằng chứng cho card v0.1** (V0, cùng hình SC-16). **Cách đọc:** chỉ 2 luật xanh lá (PASS) được vào card với nhãn `AUTOLINE_OPERATIONAL`; 2 luật cam (INCONCLUSIVE) vào card là `UNRESOLVED` — engine không dùng.

<a id="sc-20261101-16"></a>
### SC-20261101-16 — Bài kiểm mù T01: 2 luật PASS, 2 INCONCLUSIVE vì thiếu welded (phiên 10)
Hình: [figs/SC-20261101-16_KET_QUA_T01/](figs/SC-20261101-16_KET_QUA_T01/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · RPT-009 (T01) — xem Phần A (1c)
**Làm gì**
- Andy áp 4 luật H-01…H-04 trên 41 box chuyên gia **chưa từng xem** (T01) → Claude chấm theo tiêu chí chốt trước (QĐ 72), kiểm sha đáp án + luật trước khi chấm → [RPT-009 v0.7 §4.4](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md).

**Nổi bật**
1. **H-01 bent ↔ spaced PASS** 16 / 18 (89 %, KTC 67–97 %) · **H-04 spaced ↔ broken PASS** 17 / 20 (85 %, KTC 64–95 %) → đủ điều kiện nhãn `AUTOLINE_OPERATIONAL` (V0).
2. **H-02 deposit ↔ welded** 12 / 13, **H-03 spaced ↔ welded** 10 / 13 → **INCONCLUSIVE** vì welded chỉ 3 vết chưa xem (luật chốt trước: ≥ 5 / lớp) — giới hạn dữ liệu (V0).
3. **4 câu sai** gợi ý sửa card: 2 spaced → bent; welded **deep** (sợi đứt do hàn) → broken; broken **extracted** (sợi lòi ra ngoài cáp, trên nền) → uncertain (V0).

**Chờ Andy:** bước 5 — duyệt card 7 lớp (H-01, H-04 vào card; H-02, H-03 `UNRESOLVED`).

**Hình**

![T01](figs/SC-20261101-16_KET_QUA_T01/t01_ket_qua.png)

> **Hình — Kết quả bài kiểm mù T01** (V0). **Cách đọc:** mỗi dòng một luật; chấm = tỉ lệ đúng, vạch = KTC 95 %; vùng xanh = ≥ 80 %. Xanh lá = PASS; cam = INCONCLUSIVE (welded chỉ 3 vết).

<a id="sc-20261101-15"></a>
### SC-20261101-15 — QĐ 73: Andy đặt 4 luật 1 câu phân biệt lớp (H-01…H-04) — khoá trước bài kiểm mù (phiên 10)
Hình: [figs/SC-20261101-15_LUAT_H01_H04/](figs/SC-20261101-15_LUAT_H01_H04/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · RPT-009 — xem Phần A (1c)
**Làm gì**
- Andy xem trang ca khó (67 nhóm đã xem), khoanh ảnh, nhận xét từng cặp (#452–#472) → Claude viết gọn → Andy nộp 4 luật → **QĐ 73** khoá v1 2026-11-01T14:47:08-05:00 (sha cf9a6899…) — [RPT-009 v0.6 §3.1](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md).

**Nổi bật**
1. **H-01 bent ↔ spaced:** sợi **cong / gập ngay tại khe** (khe hình thang) → bent; khe giữa **hai sợi song song** → spaced — kể cả khi thấy lớp dưới (V1, lời Andy).
2. **H-02 deposit ↔ welded:** **chính sợi nóng chảy** (dính liền / rỗ bề mặt) → welded; lớp bám **phủ lên** sợi → deposit. H-03 spaced ↔ welded, H-04 spaced ↔ broken ghép từ cùng các dấu hiệu + S1 broken (V1).
3. **Mức lệch nhãn chuyên gia** (E-01…E-04, `EXPLORATORY`): mức đổi theo khung trong cùng vết (39 / 236 cặp nhóm × lớp); spaced "trông light mà important" khi box sát mép ảnh (26 / 27, 19 / 24); spaced "thấy lớp dưới mà light" ở 5 vết, nhãn ổn định → mức spaced / deposit để `UNRESOLVED` (V0).

**Chờ Andy:** làm `bai_kiem_mu_T01.html` (41 câu) · H-05 (mức deposit theo độ nhô) ghi hay không.

**Hình**

![Andy khoanh H-01](figs/SC-20261101-15_LUAT_H01_H04/h01_andy_vong_do_xanh.png)

> **Hình — Andy khoanh bằng chứng cho H-01** (V1). **Cách đọc:** vòng đỏ (cột bent) = sợi cong / gập ngay chỗ khe; vòng xanh (cột spaced) = khe giữa hai sợi vẫn song song. Ảnh chỉ từ nhóm vết Andy đã xem, không thuộc bài kiểm.

<a id="sc-20261101-14"></a>
### SC-20261101-14 — QĐ 71–72: bài kiểm mù ALN-126 chia theo "đã xem" · khoá tập T01 · chốt tiêu chí · trang ca khó (phiên 10)
Hình: [figs/SC-20261101-14_BAI_KIEM_MU_T01/](figs/SC-20261101-14_BAI_KIEM_MU_T01/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · RPT-009 — xem Phần A (1c)
**Làm gì**
- Andy #447–#448 "3,4,5" → chọn "Chia theo đã xem" → **QĐ 71**: ca khó chỉ dùng 67 nhóm vết Andy đã xem (REF-011); bài kiểm mù = nhóm chưa xem ở 5 fold. Khoá **T01** trước khi Andy đặt luật ([RPT-009 v0.5 §4](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md)) · dựng [trang ca khó](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/ca_kho.html) 4 cặp.

**Nổi bật**
1. **T01 khoá trước luật:** 41 vết (deposit 10 · spaced 10 · broken 10 · bent 8 · welded 3), sha đáp án 1280d383…; 0 nhóm trùng ca khó (V0).
2. **welded chỉ còn 3 nhóm chưa xem** → cặp có welded chắc INCONCLUSIVE — giới hạn dữ liệu, không phải lỗi luật (V0).
4. **QĐ 72 — tiêu chí chốt trước luật** (Andy #451): PASS = đúng ≥ 80 % + cận dưới KTC ≥ 60 % + mỗi lớp ≥ 5 vết; FAIL = cận trên < 80 %; còn lại INCONCLUSIVE; "không tách được" = UNRESOLVED (V0).
3. **Sai sót Claude:** câu hỏi gửi Andy báo bent 11 / welded 6 chưa xem — đúng là 8 / 3 (bỏ sót nhóm bài kiểm 1 + 2); đính chính ở nguồn QĐ 71 (V0).

**Chờ Andy:** mở `ca_kho.html` viết 4 luật 1 câu → khoá luật → làm `bai_kiem_mu_T01.html`.

**Hình**

![Chia T01](figs/SC-20261101-14_BAI_KIEM_MU_T01/t01_chia.png)

> **Hình — Chia theo tiếp xúc (QĐ 71)** (V0). **Cách đọc:** mỗi lớp 3 thanh: xanh = nhóm Andy đã xem (dùng ở trang ca khó), cam = nhóm chưa xem (được vào bài kiểm), xanh lá = số vào T01. Welded chỉ 3 nhóm chưa xem.

<a id="sc-20261101-13"></a>
### SC-20261101-13 — EXP-016 DONE (ĐẠT): đo HYDRO_DATA trên 3.864 box chuyên gia — RPT-009 §2 có số (phiên 10)
Hình: [figs/SC-20261101-13_EXP016_KET_QUA/](figs/SC-20261101-13_EXP016_KET_QUA/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · EXP-016 — xem Phần A (1c)
**Làm gì**
- QĐ 70 → 2 lượt chính thức qua `run_exp.py --official` (trùng từng byte) → ghi sổ lượt nhìn (mỗi fold 1 lần) → Claude đọc thước Q2 9 khung → [EXP-016 v1.0 DONE](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) · [RPT-009 v0.4](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) §2 điền số.

**Nổi bật**
1. **Thước "1 sợi" tin được:** 1 sợi = 12,3 / 12,6 / 12,1 % bề ngang cáp (≈ 36 / 37 / 35 px), CV ≤ 3,5 %, đo được 355 / 360 khung; kiểm tay 9 / 9 lệch ≤ 9,0 % (V0; Q2 V1 — Claude đọc, không mù thật).
2. **Box không cho lại mức S1 "light":** chỉ 1 / 91 nhóm vết light có box nhỏ hơn ngưỡng (1 sợi; ⅓ sợi cho long scratch) — box là khung bao, lớn hơn vết. Mức S1 **không** suy được từ kích thước box → bước 3 cần luật dựa trên hình hoặc giữ nhãn người (V0, chỉ tả — QĐ 67).
3. **Cặp lớp đi cùng:** chỉ spaced ↔ welded (15 nhóm) và spaced ↔ broken (13) ≥ 10 nhóm; 13 / 21 cặp không bao giờ đi cùng. "Đi cùng" ≠ "khó phân biệt" — cái đó chỉ đo được ở bài kiểm mù (V0).
4. 7 / 16 ô lớp × mức < 10 nhóm vết (welded cả 3 mức, bent important…) → `INSUFFICIENT_EVIDENCE`, không kết luận.

**Chờ Andy:** xem RPT-009 §2 → ALN-126 bước 3 (Andy đặt luật cặp khó / mức) theo REF-014.

**Hình**

![M4](figs/SC-20261101-13_EXP016_KET_QUA/m4_s1.png)

> **Hình — M4: kích thước box so với ngưỡng S1** (V0). **Cách đọc:** mỗi dòng một lớp; chấm xanh = mức light (kỳ vọng nhỏ hơn ngưỡng), cam = important (kỳ vọng lớn hơn); vạch ngang = KTC 95 %; số bên phải = nhóm khớp / tổng. Xanh dồn về 0 % = box light gần như luôn lớn hơn ngưỡng.

![M3](figs/SC-20261101-13_EXP016_KET_QUA/m3_cap.png)

> **Hình — M3: số nhóm vết có cả hai lớp** (V0). **Cách đọc:** ô đậm = nhiều nhóm vết chứa cả hai lớp; đường chéo (chữ xám) = số nhóm của từng lớp. Spaced strand đi cùng welded (15) và broken (13) nhiều nhất.

<a id="sc-20261101-12"></a>
### SC-20261101-12 — QĐ 70: EXP-016 v1.0 APPROVED — phép đo bề rộng sợi qua thử khô, khoá sha trước lượt chính thức (phiên 10)
Hình: [figs/SC-20261101-12_EXP016_KHOA/](figs/SC-20261101-12_EXP016_KHOA/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · EXP-016 — xem Phần A (1c)
**Làm gì**
- ALN-126 ② (Andy #437): viết test trước (42 test) → [`do.py`](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/do.py) + `config.yaml` (120 khung M1 / cáp theo seed) → thử khô 3 lượt (chỉ M1, **không tính số M2–M4**) → README v0.4 → Andy #441 duyệt → **QĐ 70**, [EXP-016 v1.0 APPROVED](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md).

**Nổi bật**
1. **Bề rộng sợi đo được ổn định:** tỉ lệ sợi / bề ngang cáp 0,122 / 0,127 / 0,121 (≈ 36 / 37 / 35 px), CV 3,0 / 3,8 / 3,3 % trên 40 khung thử khô / cáp — dưới ngưỡng Q1 5 % (V0, thử khô, chưa phải kết quả).
2. **Thử khô sửa 3 lỗi trước khoá:** camera phóng to làm px đổi → đo tỉ lệ sợi / cáp; khoảng chu kỳ theo khung; thuỳ phụ cửa sổ làm giả đỉnh → lọc thông cao + Blackman (V0, test).
3. **Mẫu đủ rộng:** 18 / 18 video, trải đầu → cuối video (V0). **Kiểm tay 15 khung:** 13 đọc được lệch ≤ 6,2 %; 2 vạch thước rơi vào vết lỗi (V1 — Claude đọc, chưa mù).
4. **Khoá:** sha256 `do.py` c554c133… · `config.yaml` 75cddcae…; Q2 đọc mù, vướng vết → khung dự phòng kế (Andy #439).

**Chờ Andy:** không — tiếp: chạy chính thức 2 lượt → Q2 → RPT-009 §2.

**Hình**

![Thước đọc Q2](figs/SC-20261101-12_EXP016_KHOA/q2_thuoc_mau.png)

> **Hình — Hình đọc thước Q2** (V0, thử khô, khung `C03_A02_frame_000124`). **Cách đọc:** cột giữa ảnh ± 60 px phóng × 3; vạch đỏ 10 px (số mỗi 50 px); 2 vạch xanh = dải giữa. Người đọc ghi hàng các rãnh tối ở vạch thước trong dải xanh → khoảng cách × cos(góc sợi) = bề rộng sợi tay.

<a id="sc-20261101-11"></a>
### SC-20261101-11 — Tổng kết phiên 9 (tin #380–#433): 9 QĐ · 5 lần duyệt văn bản · 4 tư vấn · 2 CA (+ CA-019) · test 590 → 654
Hình: [figs/SC-20261101-11_TONG_KET_PHIEN_9/](figs/SC-20261101-11_TONG_KET_PHIEN_9/)
**Kế hoạch:** Quản lý phiên 9 — xem Phần A (1c)
**Làm gì**
- Biên bản [ALN-SES-20261101-09](../../sessions/2026-11/ALN-SES-20261101-09.md) (có **bảng 49 tin Andy**) · nhật ký [ALN-DAY-20261101](../../daily/2026-11/ALN-DAY-20261101.md) · commit `31f792a` … `a801f73`.

**Nổi bật**
1. **Kết quả:** ALN-036 chuẩn hoá ảnh Hydro 4.798 PASS (SC-…-02) · bước 2: FID-014 v1.2 + FID-007 v1.4 (SC-…-03) · chuẩn lớp có bằng chứng QĐ 62–63 + REF-014 v1.2 · EXP-016 v0.3 + RPT-009 v0.3 sẵn để chạy (SC-…-06…10) · sổ cái tự kiểm QĐ 66 (SC-…-05) · chống hậu nghiệm hoá QĐ 67–68 (V0).
2. **Sai sót:** CA-017 nhảy bước · CA-018 sổ cái + RPT-008 bỏ trống 3 phiên · **CA-019** cuối phiên: biên bản không có tin Andy, sổ cái không có mục tổng kết, Phần A dòng Git cũ — Andy #433 chỉ ra (V0).
3. **QĐ 69 (sau mục này, Andy #435):** gọn hồ sơ — 3 nơi Andy đọc (PROJECT_STATUS · SO_CAI · pipeline.html); SES / DAY máy sinh; bỏ RPT-008 §6.0 → ALN-128.
4. **Phiên 10 bắt đầu:** ALN-126 EXP-016 `do.py` (test đỏ trước) → thử khô → khoá → chạy. Chờ Andy: push 10 commit.

**Hình**

> **Hình — Phiên 9 theo loại việc** (V0, đếm từ PROJECT_STATUS + `git log`, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** mỗi cột là số lần trong phiên; cột "test mới" vẽ ÷ 10 cho vừa trục (nhãn ghi số thật +64). Nhiều QĐ + duyệt văn bản = phiên chủ yếu chốt quy trình, ít chạy dữ liệu.

![SC-20261101-11](figs/SC-20261101-11_TONG_KET_PHIEN_9/tong_ket.png)

---

<a id="sc-20261101-10"></a>
### SC-20261101-10 — QĐ 68: RPT-009 v0.3 + REF-014 v1.2 — bài kiểm mù nội bộ khoá tập kiểm trước luật, bằng chứng tách khỏi luật, nhật ký tiếp xúc (phiên 9)
Hình: [figs/SC-20261101-09_GPT_KIEM_RPT009/](figs/SC-20261101-09_GPT_KIEM_RPT009/) (dùng chung hình chuỗi truy vết)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · RPT-009 / REF-014 — xem Phần A (1c)
**Làm gì**
- Andy #428 "ok" → **QĐ 68**: [RPT-009 v0.3](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) · [REF-014 v1.2](../../references/ALN-REF-014_20261101_HUONG_DAN_CHUAN_LOP_CO_BANG_CHUNG.md) · `scripts/so_nhin.py` (13 test) · [CONS-032](../../consultations/ALN-CONS-032_20261101_CONSULTATION_REPORT_GPT_KIEM_RPT009.md) DONE.

**Nổi bật**
1. **Bằng chứng tách khỏi luật:** mỗi ô có cột "trạng thái bằng chứng" và cột "trạng thái luật" riêng; "cặp lớp" báo 4 nghĩa tách (V1).
2. **Bài kiểm mù nội bộ:** tập kiểm khoá **trước** luật · Andy không thấy nhãn trước khi nộp · loại nhóm vết Andy đã xem · PASS / FAIL / INCONCLUSIVE / UNRESOLVED; PASS chỉ thành `AUTOLINE_OPERATIONAL`, không phải chuyên gia xác nhận (V1).
3. REF-014: bỏ luật mẫu do Claude viết (tránh dẫn dắt Andy) · số LVL ghi rõ V2 chờ đo lại (V1).
4. Sổ lượt nhìn thành **nhật ký tiếp xúc**: loại nội dung · tệp · người · quyết định; đặt luật bắt buộc ghi quyết định (V0, test).

**Chờ Andy:** đọc duyệt văn bản REF-014 v1.2.

**Hình**

> **Hình — Chuỗi truy vết một luật** (V1, cùng hình SC-20261101-09). **Cách đọc:** QĐ 68 đưa chuỗi này vào RPT-009 §3 (mã `H-nn`) — thiếu mắt xích nào thì luật không vào card.

![SC-20261101-10](figs/SC-20261101-09_GPT_KIEM_RPT009/chuoi_truy_vet.png)

---

<a id="sc-20261101-09"></a>
### SC-20261101-09 — GPT kiểm chéo RPT-009 v0.2: chưa duyệt, 4 P0 — tách trạng thái, khoá tập kiểm trước luật, truy vết giả thuyết (phiên 9)
Hình: [figs/SC-20261101-09_GPT_KIEM_RPT009/](figs/SC-20261101-09_GPT_KIEM_RPT009/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · RPT-009 — xem Phần A (1c)
**Làm gì**
- Andy gửi [RPT-009 v0.2](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) → GPT trả lời → Claude đánh giá chéo [ALN-CONS-032](../../consultations/ALN-CONS-032_20261101_CONSULTATION_REPORT_GPT_KIEM_RPT009.md) (Andy #426).

**Nổi bật**
1. GPT: **chưa duyệt v0.2, đồng ý hướng**; 4 P0 + 3 P1; không đổi kiến trúc (V1).
2. Điểm mới quan trọng nhất: **tập kiểm mù phải khoá TRƯỚC khi Andy đặt luật**; Andy vừa đặt vừa áp luật → chỉ gọi **bài kiểm mù nội bộ**, không phải xác nhận độc lập (V1).
3. Mỗi luật có mã giả thuyết + thời điểm, truy được từ phát hiện tới card (hình) (V1).
4. Claude nhận 8 / 9 ý; sửa 1 (cột chuyên gia ghi "không có — QĐ 62"); ý "sửa M1 trước" đã làm ở EXP-016 v0.2 (V1).

**Chờ Andy:** duyệt CONS-032 §4 → RPT-009 v0.3 + `so_nhin.py` mở rộng.

**Hình**

> **Hình — Chuỗi truy vết một luật** (V1, minh hoạ CONS-032 P0.4, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** đọc trái → phải; ô xanh dương (tập kiểm) phải khoá **trước** ô cam (luật); thiếu một mắt xích thì luật không được vào card.

![SC-20261101-09](figs/SC-20261101-09_GPT_KIEM_RPT009/chuoi_truy_vet.png)

---

<a id="sc-20261101-08"></a>
### SC-20261101-08 — QĐ 67 chống hậu nghiệm hoá: EXP-016 v0.3 · REF-014 luật 7 · RPT-009 thêm mục khám phá / sai lệch · sổ đếm lượt nhìn (phiên 9)
Hình: [figs/SC-20261101-08_SO_NHIN_FOLD/](figs/SC-20261101-08_SO_NHIN_FOLD/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · EXP-016 — xem Phần A (1c)
**Làm gì**
- Andy #425 "ĐỒNG Y" → **QĐ 67**. [EXP-016 v0.3](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) §2.1 · [REF-014 v1.1](../../references/ALN-REF-014_20261101_HUONG_DAN_CHUAN_LOP_CO_BANG_CHUNG.md) §5 luật 7 · [RPT-009 v0.2](../../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) §6–§7 · `scripts/so_nhin.py` + 8 test.

**Nổi bật**
1. Mọi kết quả mang 1 trong 4 trạng thái: theo kế hoạch · khám phá · chưa đủ bằng chứng · không kiểm; điều thấy **sau** khi xem số chỉ là khám phá → giả thuyết mới (V1).
2. Luật máy theo từng fold; luật người (Andy) **một lần chia**, bỏ nhóm vết Andy đã xem (V1).
3. **Sổ đếm lượt nhìn** fold Hydro: chỉ ghi thêm, chuỗi sha — sửa / xoá dòng cũ bị phát hiện (test); "lần thứ mấy" do máy đếm (V0).

**Chờ Andy:** duyệt chạy EXP-016 v0.3.

**Hình**

> **Hình — Số lần nhìn mỗi fold Hydro: mốc 0 trước EXP-016** (V0, `scripts/so_nhin.py bao`, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** mỗi cột là số lần đã mô tả / đặt luật / chấm trên fold đó, tính từ khi có sổ (01/11); mọi báo cáo sau phải ghi số này — cột càng cao, kết quả trên fold đó càng dễ bị "may đo".

![SC-20261101-08](figs/SC-20261101-08_SO_NHIN_FOLD/so_lan_nhin.png)

---

<a id="sc-20261101-07"></a>
### SC-20261101-07 — Chống hậu nghiệm hoá (HARKing): GPT đề xuất 5 khoá cho EXP-016; Claude sửa phần fold cho luật người (phiên 9)
Hình: [figs/SC-20261101-07_CHONG_HARKING/](figs/SC-20261101-07_CHONG_HARKING/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · EXP-016 — xem Phần A (1c)
**Làm gì**
- Andy #423 hỏi rủi ro lớn nhất CONS-028 là HARKing → GPT trả lời (#424) → [ALN-CONS-031](../../consultations/ALN-CONS-031_20261101_CONSULTATION_REPORT_GPT_DUYET_EXP016.md) v1.1 (nguyên văn `ALN-CONS-031/gpt_20261101_harking.md`).

**Nổi bật**
1. Rủi ro **phương pháp** lớn nhất: không chuyên gia, không holdout Hydro (QĐ 25), không gold LineVue (QĐ 57) → mọi quyết định đặt **và** kiểm trên cùng 193 nhóm vết Hydro (V1).
2. GPT: 5 khoá — đăng ký trước · khoá phương pháp + hash · tách kết quả theo kế hoạch / khám phá · không dùng fold kiểm để đặt luật · luật mới qua bài kiểm riêng. **Báo theo fold không tự ngăn HARKing** (V1).
3. Claude sửa: luật **người** (Andy) không chia 5 fold được (không thể quên ảnh đã xem) → **một lần chia**: ca khó từ 4 fold, bài kiểm mù từ fold còn lại, bỏ nhóm vết Andy đã xem ở REF-011. Thêm **đếm lượt nhìn** trên fold (R28 — `leak_guard` tự ghi chưa phủ) (V3, đề xuất).

**Chờ Andy:** duyệt 5 khoá + 2 sửa của Claude → EXP-016 v0.3 · REF-014 · RPT-009.

**Hình**

> **Hình — Việc gì được / không được làm với 5 fold** (V1, minh hoạ bảng GPT §4 + sửa của Claude, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** xanh = được làm; đỏ = hậu nghiệm hoá / rò, không được làm.

![SC-20261101-07](figs/SC-20261101-07_CHONG_HARKING/duoc_khong_duoc.png)

---

<a id="sc-20261101-06"></a>
### SC-20261101-06 — GPT duyệt có điều kiện EXP-016 (đo HYDRO_DATA): khoá cách đo bề rộng sợi; đơn vị độc lập là nhóm vết (phiên 9)
Hình: [figs/SC-20261101-06_GPT_DUYET_EXP016/](figs/SC-20261101-06_GPT_DUYET_EXP016/)
**Kế hoạch:** Bước 2 · J01 · ALN-126 · EXP-016 — xem Phần A (1c)
**Làm gì**
- Andy gửi README [ALN-EXP-016](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) (có phụ lục tự đủ) → GPT trả lời → [ALN-CONS-031](../../consultations/ALN-CONS-031_20261101_CONSULTATION_REPORT_GPT_DUYET_EXP016.md) → README **v0.2** (ALN-126).

**Nổi bật**
1. GPT: **duyệt có điều kiện** — đồng ý mục tiêu, đếm theo nhóm vết, báo theo 5 fold, chỉ đo không đặt luật; **1 P0**: khoá cách đo bề rộng sợi (chọn đỉnh, khung không đo được có mã lý do, không ép số, kiểm tay theo seed). Đã áp vào v0.2 (V1).
2. GPT xác nhận cách hiểu của Andy: **khai thác nhãn chuyên gia đã có để xây bằng chứng**, không tìm lại nhãn (V1).
3. **Đơn vị độc lập là nhóm vết:** 3.864 box nhưng chỉ **236 cặp (nhóm vết, lớp)**; bent 15, welded 17 nhóm — gần ngưỡng "chưa đủ bằng chứng" (V0, hình).
4. Andy hỏi rủi ro **hậu nghiệm hoá (HARKing)** — Claude đánh giá ở chat #423; chặn: luật Andy đặt chỉ kiểm trên nhóm vết chưa thấy, ngưỡng chốt trước (CONS-031 §6).

**Chờ Andy:** duyệt README EXP-016 v0.2 để chạy.

**Hình**

> **Hình — Box so với nhóm vết theo lớp** (V0, `cable_{1,2,3}.json`, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** trái là số box (phồng vì một vết quay ở nhiều khung); phải là số nhóm vết — đơn vị độc lập thật; vạch đỏ = 10 nhóm (dưới đó ghi "chưa đủ bằng chứng"). Spaced nhiều nhất (81 nhóm), bent ít nhất (15).

![SC-20261101-06](figs/SC-20261101-06_GPT_DUYET_EXP016/box_vs_nhom_vet.png)

---

<a id="sc-20261101-05"></a>
### SC-20261101-05 — Sổ cái tự kiểm: máy chặn khi thiếu, khối việc ALN tự sinh, Word chỉ khi Andy cần (QĐ 66, phiên 9)
Hình: [figs/SC-20261101-05_SO_CAI_TU_KIEM/](figs/SC-20261101-05_SO_CAI_TU_KIEM/)
**Kế hoạch:** Quản lý dự án · sổ cái (QĐ 66) — xem Phần A (1c)
**Làm gì**
- Andy #414 "phải setup code … cập nhật khi có thay đổi ngay" · #415 "verify lại mã này đã có chưa … có hiểu được ALN-126" · #416 "Daily Reports.docx chỉ khi nào andy cần … SO_CAI bắt buộc cập nhật liên tục" → **QĐ 66**. Code: `scripts/check_docs.py` `so_cai_thieu()` · `scripts/session_digest.py` · `scripts/progress.py` `build_so_cai_md()` · `tests/test_so_cai_du.py` · CLAUDE.md điều 6 · AIMS v2.17.

**Nổi bật**
1. **Máy chặn:** QĐ ≥ 53 · CA ≥ 016 · FID APPROVED / DONE chưa có trong sổ → `check_docs` vi phạm → test đỏ, hook chặn commit (V0, 7 test).
2. **Nhắc mỗi tin nhắn:** "[Sổ cái THIẾU — ghi mục SC-… NGAY]" — đã bắt thật **FID-013 v1.1** (thiếu từ trước) và **QĐ 66** (ngay lúc ghi nguồn, trước khi có mục này) (V0).
3. **Khối tự sinh Phần A:** bước đang làm + mọi việc ALN (mã · nội dung · trạng thái · ai · truy ở đâu · ghi chú) — sinh lại mỗi lần `progress.py` / mở phiên; trước đó 6 mã bước 2–3 không có trong sổ (V0).
4. **QĐ 66:** sổ cập nhật liên tục, cùng lượt; `Daily Reports.docx` chỉ sinh khi Andy yêu cầu.

**Hình**

> **Hình — Số sự kiện chính thiếu trong sổ cái: trước ghi bù → sau ghi bù + máy chặn** (V0, chạy `so_cai_thieu` trên bản sổ ở commit `c115dca` và bản hiện tại, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** cột trái là số QĐ / CA / FID đã có mà sổ không ghi; cột phải phải luôn bằng 0 — khác 0 là test đỏ, không commit được.

![SC-20261101-05](figs/SC-20261101-05_SO_CAI_TU_KIEM/thieu_truoc_sau.png)

---

<a id="sc-20261101-04"></a>
### SC-20261101-04 — Sai sót: nhảy bước (CA-017) · sổ cái + RPT-008 bỏ trống 2 phiên (CA-018) (phiên 9)
Hình: [figs/SC-20261101-04_SAI_SOT_CA017_CA018/](figs/SC-20261101-04_SAI_SOT_CA017_CA018/)
**Kế hoạch:** Quản lý dự án · CA-017 / 018 — xem Phần A (1c)
**Làm gì**
- Andy #383 "VÌ SAO 2. Define class … CHƯA LÀM MÀ NHẢY QUA FID 003" · #410–#412 "báo cáo phải record lại tất cả task phát sinh … quy định iso lâu này đã có". Ghi ở PROJECT_STATUS §SAI SÓT.

**Nổi bật**
1. **CA-017:** Claude code FID-003 (bước 3) khi bước 2 còn FID-014 v0.2 là việc của chính Claude → trái AIMS §14.0 **L6** ("song song chỉ khi bước trước chờ người"); F28 (CONS-028) và L6 lệch nhau mà Claude không báo trước (V0).
2. **CA-018:** sổ cái này **không có mục nào ngày 31/10 và 01/11** dù có QĐ 53–65, 4 FID duyệt, tư vấn, 2 CA (V0, hình); ALN-RPT-008 không cập nhật từ #374 tới #410 — trái §11d L1 ("trong cùng lượt") và §14.0 L8 (c). Hai biên bản phiên 7, 8 đều ghi "sổ cái chưa ghi — chờ Andy" rồi bỏ quên.
3. Khắc phục: ghi bù 5 mục (SC-20261031-01, SC-20261101-01…04) · RPT-008 v1.2 §6.0 bảng việc phát sinh · từ nay mỗi việc mới / QĐ ghi ngay cùng lượt.

**Hình**

> **Hình — Số mục sổ cái theo ngày, trước khi ghi bù** (V0, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** cột đỏ là 2 ngày không có mục nào trong khi dự án có nhiều sự kiện chính — đó là lỗ CA-018.

![SC-20261101-04](figs/SC-20261101-04_SAI_SOT_CA017_CA018/so_muc_theo_ngay.png)

---

<a id="sc-20261101-03"></a>
### SC-20261101-03 — Bước 2: FID-014 v1.2 + FID-007 v1.4 APPROVED · không chuyên gia → chuẩn lớp có bằng chứng (QĐ 60–65, phiên 9)
Hình: [figs/SC-20261101-03_BUOC2_FID_CHUAN_LOP/](figs/SC-20261101-03_BUOC2_FID_CHUAN_LOP/)
**Kế hoạch:** Bước 2 · J01 · ALN-127, ALN-123 · FID-014 v1.2 · FID-007 v1.4 — xem Phần A (1c)
**Làm gì**
- [FID-014](../../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) v0.2 → v1.0 (QĐ 60) → v1.1 (QĐ 61) → **v1.2 APPROVED (QĐ 65)** · [FID-007](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) v1.3 → **v1.4 APPROVED (QĐ 64)** · tư vấn GPT [CONS-029](../../consultations/ALN-CONS-029_20261101_CONSULTATION_REPORT_GPT_Y_KIEN_FID014.md), [CONS-030](../../consultations/ALN-CONS-030_20261101_CONSULTATION_REPORT_GPT_FID007_CHUAN_LOP.md) · hướng dẫn [ALN-REF-014](../../references/ALN-REF-014_20261101_HUONG_DAN_CHUAN_LOP_CO_BANG_CHUNG.md) · bảng việc [RPT-008 §6.0](../../reports/ALN-RPT-008_20261031_QUY_TRINH_THEO_LUU_DO_VA_HIEN_TRANG/README.md).

**Nổi bật**
1. **FID-014** (ô J01): G5 12 thuộc tính, M1 / M1b / M2 cho N1, anchor có `class_id` + theo nhóm vết, 5 nhãn nguồn, `thieu_thong_tin`; G5 là **giả thuyết** N1 đo, không phải kiến trúc bắt buộc (V1).
2. **FID-007 v1.4** = **hợp đồng taxonomy** (7 lớp, ID, S1, luật vẽ, 4 loại bất định D1b, 13 mã); **chưa phải** chuẩn nhận diện lớp cho model (V1).
3. GPT: "CHƯA SẴN SÀNG" v1.3 vì thiếu định nghĩa nhận diện lớp (vd bent ↔ spaced); Andy: "một người mới hoặc AI có thể nhận biết nhất quán" (#396). **QĐ 62 không tìm chuyên gia cáp** → **QĐ 63**: Andy quyết luật, **nhãn chuyên gia Hydro kiểm** (bài kiểm mù), Claude chỉ đo / dựng / chấm; 5 nhãn nguồn (hình).
4. Thứ tự bước 2 (Andy #407): FID-014 v1.2 ✔ → ALN-126 đo `HYDRO_DATA` → code ALN-056 ∥ ALN-043 → Andy ca khó + bài kiểm mù → README N1.

**Chờ Andy:** tạo ALN-EXP-016 (đo) + ALN-RPT-009 (bảng chuẩn lớp) cho ALN-126 · push.

**Hình**

> **Hình — 5 nhãn nguồn của chuẩn lớp** (V1, minh hoạ QĐ 63 / REF-014 §2, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** mỗi dòng card / luật mang một nhãn; 3 nhãn trên được dùng làm luật, xám chỉ dùng khi thí nghiệm, đỏ không bao giờ dùng (máy trả `uncertain`).

![SC-20261101-03](figs/SC-20261101-03_BUOC2_FID_CHUAN_LOP/nam_nhan_nguon.png)

---

<a id="sc-20261101-02"></a>
### SC-20261101-02 — ALN-036: code chuẩn hoá ảnh Hydro + chạy toàn bộ 4.798 ảnh — 4.798 PASS (phiên 9)
Hình: [figs/SC-20261101-02_CHUAN_HOA_TOAN_HYDRO/](figs/SC-20261101-02_CHUAN_HOA_TOAN_HYDRO/)
**Kế hoạch:** Bước 3 · ALN-036 · FID-003 v1.2 — xem Phần A (1c)
**Làm gì**
- [FID-003 v1.2](../../../features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md): `src/autoline/normalize.py` (4 vùng `M_CORE` / `M_EXT` / `U` / `BG`, màu, không model, không đọc nhãn) · `configs/transformations.yaml` · 44 test · commit `a11fa74` · chạy ra `data/derived/cableinspect_ad_nen_v1_xam128` (ngoài git).

**Nổi bật**
1. **4.798 / 4.798 ảnh PASS**, 1.789 giây, 5,45 GB (V0). Sợi bung dài, đầu sợi, vết cháy được giữ; thước + mảnh viền thước bị tô (xem tận mắt 12 ảnh mẫu, V0; lưới 6 ảnh số đo lệch nhất đã tạo, **chưa xem** — làm ở audit T6).
2. 100 % PASS **không chứng minh mask tốt** (Copilot): tiêu chí PASS hiện chỉ bắt mask rỗng / tỉ lệ thân cáp lạ / thước chạm cáp → ghi thêm số đo mỗi ảnh; **144 ảnh** số đo bất thường làm mẫu audit T6 (V0).
3. Hàng 0 mọi ảnh gốc là 1 hàng pixel đen — giữ (vùng không chắc), ghi là lỗi ảnh đã biết.
4. CA-017: việc này làm trước khi xong bước 2 (xem SC-20261101-04).

**Chờ Andy:** báo cáo T1–T9 + audit T6 (60 ảnh, xem tận mắt) trước khi đóng ALN-036.

**Hình**

> **Hình — Bề rộng cáp và độ lệch bề rộng trên 4.798 ảnh** (V0, từ `so_do.jsonl`, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** trái — gần như mọi ảnh cáp rộng 285–310 px (mask ổn định); phải — đa số lệch < 15 px, phần đuôi kéo dài tới 170 px là ảnh cáp phình / mask loang, đó là nơi lấy mẫu audit T6.

![SC-20261101-02](figs/SC-20261101-02_CHUAN_HOA_TOAN_HYDRO/so_do_toan_hydro.png)

---

<a id="sc-20261101-01"></a>
### SC-20261101-01 — Kế hoạch FINAL ALN-CONS-028: tư vấn 2 vòng + kiểm 2 lần · khách mới không vẽ lại (QĐ 56–59, phiên 8) *(ghi bù)*
Hình: [figs/SC-20261101-01_CONS028_FINAL/](figs/SC-20261101-01_CONS028_FINAL/)
**Kế hoạch:** Kế hoạch tổng · CONS-028 FINAL (QĐ 56–59) — xem Phần A (1c)
**Làm gì**
- Tổng hợp tư vấn vòng 2 (Copilot, Grok, GPT) → CONS-026 · phiếu kiểm CONS-027 → kiểm 2 lần → [ALN-CONS-028 v1.2 FINAL](../../BO_CHOT/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md) (bảng F01–F32) · SRS v3.4 · FID-002 v0.3 · ALN-REF-013 · biên bản [ALN-SES-20261101-08](../../sessions/2026-11/ALN-SES-20261101-08.md).

**Nổi bật**
1. **QĐ 57:** khách mới **không vẽ lại** — model nền Hydro (+ GPT) đề xuất, người chỉ kiểm / sửa; không có chuyên gia → trên LineVue chỉ có đánh giá vận hành (V1).
2. **QĐ 59:** CONS-028 là **tệp duy nhất** Claude làm theo; đổi dòng F nào cần QĐ mới; thứ tự F28 (hình).
3. Sai sót phiên: CA-016 (vòng tới lui gold LineVue).

**Hình**

> **Hình — Thứ tự làm theo F28** (V1, đọc nguyên văn dòng F28, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** đọc từ trên xuống; mỗi đợt chỉ bắt đầu khi đợt trên xong; ∥ là làm song song.

![SC-20261101-01](figs/SC-20261101-01_CONS028_FINAL/thu_tu_f28.png)

---

<a id="sc-20261031-01"></a>
### SC-20261031-01 — Quản lý theo lưu đồ James (QĐ 54, 55) · code 3a-2 + bộ lớp FID-007 · tư vấn khai báo lớp vòng 1 (phiên 7) *(ghi bù)*
Hình: [figs/SC-20261031-01_LUU_DO_JAMES_BO_LOP/](figs/SC-20261031-01_LUU_DO_JAMES_BO_LOP/)
**Làm gì**
- Biên bản [ALN-SES-20261031-07](../../sessions/2026-10/ALN-SES-20261031-07.md) · code 3a-2 FID-005 (`e32deff`) · bộ lớp FID-007 (`hydro7_manifest.yaml`, `classes.py`, 21 test) · [ALN-RPT-008](../../reports/ALN-RPT-008_20261031_QUY_TRINH_THEO_LUU_DO_VA_HIEN_TRANG/README.md) · ALN-REF-012 · CONS-023 → 024 → phiếu vòng 2 CONS-025.

**Nổi bật**
1. **QĐ 54:** quản lý dự án theo **lưu đồ gốc James** — 12 bước, ô J01–J21, epic theo bước, `pipeline.html` máy sinh; **QĐ 55** AIMS v2.15 luật L1–L8 (L6 theo thứ tự, L8 bám `pipeline.html`) (V1).
2. Bước 2 (J01): code bộ lớp FID-007 · FID-014 v0.1 DRAFT · tư vấn 3 AI về khai báo lớp bằng prompt + anchor.
3. EXP-011 DONE KHÔNG ĐẠT · EXP-015 v0.1 DRAFT (dải cáp LineVue).

**Hình**

> **Hình — Số test tự động theo phiên** (V0, [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py)). **Cách đọc:** mỗi cột là số test xanh cuối phiên; tăng nhiều nhất ở phiên 7–8 (code 3a-2 + bộ lớp), phiên 9 thêm chuẩn hoá ảnh.

![SC-20261031-01](figs/SC-20261031-01_LUU_DO_JAMES_BO_LOP/so_test_theo_phien.png)

---

<a id="sc-20261030-08"></a>
### SC-20261030-08 — Bài kiểm bộ lớp: Andy khớp lớp 22 / 40 với chuyên gia Hydro, rủi ro cho gold theo lớp (phiên 6)
Hình: [figs/SC-20261030-08_BAI_KIEM_BO_LOP/](figs/SC-20261030-08_BAI_KIEM_BO_LOP/)
**Làm gì**
- Andy làm 2 bài 20 box ([bài 1](../../references/ALN-REF-011/bai_kiem.html), [bài 2](../../references/ALN-REF-011/bai_kiem_2.html)) · [trang hướng dẫn phân biệt lớp](../../references/ALN-REF-011/huong_dan_phan_biet.html) · ALN-041, FID-007 §3.6. Không phải đạt / trượt.

**Nổi bật**
1. Bài 1: đúng lớp 11 / 20, đúng mức 4 / 11. Bài 2, sau hướng dẫn: đúng lớp 11 / 20, đúng mức 8 / 11 (V0). Mỗi lớp chỉ 2–3 câu, đề khác nhau: chỉ là gợi ý.
2. Hydro **không công bố định nghĩa lớp**, S1 chỉ định nghĩa mức; chuyên gia gán theo hình dạng (V1). 110 / 193 lỗi do nhóm tự tạo, nên nhãn có thể không chỉ dựa vào ảnh (V3).
3. `broken` không đòi đứt: `partial` là sợi còn nối (S1). Mức `spaced` xét có thấy lớp sợi dưới, không đo độ rộng khe (S1). Cùng một vết đổi mức theo video (V0).
4. Bent ↔ spaced chưa phân xử được: vết `C1:036_00` thấy khe + lớp dưới mà chuyên gia ghi bent (V0).
5. Mức không vào train / chấm, nên việc khó nhất lại ít ảnh hưởng nhất. Trên LineVue, đo vị trí tin được hơn đo theo lớp (V3).

**Chờ Andy:** hướng làm nhẹ việc vẽ · luật bent ↔ spaced · pilot ALN-044 · hỏi James.

**Hình**

> **Hình — Đúng lớp theo từng lớp, hai bài** (V0, [so_cai_s6_figs.py](scripts/so_cai_s6_figs.py)). **Cách đọc:** mỗi lớp 2 thanh, xanh là bài 1, cam là bài 2; số bên phải là đúng / số câu. Thanh càng dài càng khớp nhãn chuyên gia. Không so hai thanh như một phép đo chính xác vì mỗi lớp rất ít câu. Chi tiết: [ALN-SES-20261030-06](../../sessions/2026-10/ALN-SES-20261030-06.md).

![SC-20261030-08](figs/SC-20261030-08_BAI_KIEM_BO_LOP/dung_lop_hai_bai.png)

---

<a id="sc-20261030-07"></a>
### SC-20261030-07 — Code đo đợt 3a-1: thước FID-000 thành code, phá thử 104 đột biến, khớp từng phần tử Hydro thật (phiên 6)
Hình: [figs/SC-20261030-07_CODE_DO_DOT_3A1/](figs/SC-20261030-07_CODE_DO_DOT_3A1/)
**Làm gì**
- ALN-040, [FID-005 v1.3](../../../features/ALN-FID-005_20261030_CHEP_CODE_DOT_3A.md): `geometry`, `masks`, `score`, `stats`, `data`, `requirements.lock`. Test đỏ viết trước, expected tính tay (QĐ 42). Commit `14afce6`.
- GPT kiểm chéo: [CONS-021](../../consultations/ALN-CONS-021_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID001.md) FID-001 → v1.3 DRAFT · [CONS-022](../../consultations/ALN-CONS-022_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID007.md) FID-007 → v1.1 APPROVED (QĐ 52).

**Nổi bật**
1. 341 test xanh; 91 mã canary đợt 3a-1 đủ (V0). FID-005 **chưa DONE**: còn đợt 3a-2, T4 b–d.
2. Phá thử bắt 5 lỗ ở test mà lần chạy xanh không lộ, ví dụ bỏ ưu tiên số cặp chỉ lộ ở ca 3 cặp thấp so với 2 cặp cao (V0).
3. T5 đầy đủ: 4.798 khung · 3.864 box · 193 nhóm · 236 cặp · 114 cụm · 260 box xoay · 108 lệch khớp từng phần tử; **0 ảnh trùng pixel** (V0).
4. Phép chia khoá `774c59f3…` đúng: dựng lại cụm độc lập trùng 114 / 114 (V0). Thiếu thật: hàm `fold_view` (684 lượt-khung chấm nằm trong cột drop của fold chọn).
5. Cổng chưa bao giờ ra YES tới khi Andy duyệt luật đủ dữ liệu; ngưỡng còn TẠM nên mọi kết quả mang `PROVISIONAL`.

**Chờ Andy:** "làm 3a-2" · duyệt FID-001 v1.3 · câu 15–17 FID-005 §6.

**Hình**

> **Hình — Test và phá thử theo module** (V0, [so_cai_s6_figs.py](scripts/so_cai_s6_figs.py)). **Cách đọc:** trái là số test tự động; phải là số lần cố ý làm hỏng code, mỗi lần đều phải có test đỏ đúng nguyên nhân. `score` lớn nhất vì chứa thước đo, cổng và báo cáo. T5 chạy trên dữ liệu thật nên không phá thử riêng. Chi tiết: [ALN-SES-20261030-06](../../sessions/2026-10/ALN-SES-20261030-06.md).

![SC-20261030-07](figs/SC-20261030-07_CODE_DO_DOT_3A1/test_va_pha_thu.png)

---

<a id="sc-20261030-06"></a>
### SC-20261030-06 — Backlog chuẩn ALN-nnn + chuẩn quản lý dự án AIMS §14 + QĐ 24 ưu tiên đường găng + FID-007 bộ lớp v0.3 (Tin #169–#177)
Hình: [figs/SC-20261030-06_BACKLOG_CHUAN_UU_TIEN/](figs/SC-20261030-06_BACKLOG_CHUAN_UU_TIEN/)
**Làm gì**
- Kế hoạch chuyển sang **backlog chuẩn kiểu Jira**: mỗi việc một mã `ALN-nnn`, trạng thái / blocked_by / DoD, máy tự tính ([ALN-RPT-006](../../reports/ALN-RPT-006_20261030_BACKLOG_CHUAN_JIRA/README.md)); ghi thành **AIMS §14** + mẫu copy cho dự án mới.
- **QĐ 24:** ưu tiên theo đường găng = giờ Andy vẽ bộ kiểm LineVue (1 chia gold · 2 bộ lớp + đặc tả bộ kiểm · 3 Andy vẽ · 4 code nền · 5 EXP-004).
- **FID-007 bộ lớp** v0.1 → v0.3 qua phản biện Copilot + GPT (nguyên văn `consultations/ALN-CONS-011/`); thêm ALN-044 (bảng mẫu + bài kiểm + pilot) trước khi Andy vẽ.

**Nổi bật**
1. V0: box khác lớp cùng vết chồng 342 cặp nhưng 0 cặp IoU ≥ 0,5 → luật vẽ "chồng một phần được, không vẽ trùng" (dữ liệu phân xử Copilot vs GPT).
2. **Chờ Andy:** ALN-041 duyệt FID-007 v0.3 (4 câu) · ALN-018 đưa bộ chuẩn vào khuôn D:\ISO.

**Hình**

> **Hình — Trang tiến độ dạng backlog chuẩn** (`pipeline.html`, chụp 30/10). **Cách đọc:** hàng nút trên cùng lọc theo trạng thái; bảng "Đang chờ Andy" là các việc anh cần quyết; bảng "Thứ tự ưu tiên" xếp theo QĐ 24; mỗi việc có mã ALN, người làm, blocked by, DoD. Chi tiết: [ALN-RPT-006](../../reports/ALN-RPT-006_20261030_BACKLOG_CHUAN_JIRA/README.md).

![SC-20261030-06](figs/SC-20261030-06_BACKLOG_CHUAN_UU_TIEN/pipeline_backlog.png)

<a id="sc-20261030-05"></a>
### SC-20261030-05 — QĐ 25: bỏ holdout Hydro, giữ holdout khách (Tin #178–#183)
Hình: [figs/SC-20261030-05_BO_HOLDOUT_HYDRO/](figs/SC-20261030-05_BO_HOLDOUT_HYDRO/)
**Làm gì**
- Andy chốt theo tư vấn CONS-009 Q1 (GPT / Grok chọn B): **không tách holdout Hydro**, cả 193 nhóm vào 5-fold theo cụm; **gold khách LineVue vẫn là holdout / cổng nghiệm thu**. Thay QĐ 22 B2.
- Sửa theo: bảng dataset (bỏ cột holdout Hydro sheet 3 / 4 / 6) · SRS v3.2 CS-002 / 009 · FID-000 v0.5 · pipeline_map (cổng = khoá phép chia 5-fold) · backlog ALN-028.

**Nổi bật**
1. Lý do (Andy): "DATASET ĐÃ ÍT MÀ HOLDOUT GIỮ KHG CÓ Ý NGHĨA" — holdout 20 % chỉ 39 nhóm, 6 / 7 lớp còn 3–7 nhóm (V0, EXP-010).
2. **Sai sót CA-004:** Claude hiểu câu hỏi Tin #178 thành quyết định, tự ghi QĐ rồi hoàn tác; luật mới: hồ sơ không có quyết định → hỏi lại, không tự ghi.

**Hình**

> **Hình — Holdout 20 % lấy mất quá nhiều nhóm ở lớp hiếm** (EXP-010, V0). **Cách đọc:** cột xanh = số nhóm được chấm theo lớp khi dùng 5-fold (phương án B, đã chọn); cột đỏ = số nhóm rơi vào holdout 20 % nếu giữ (phương án A, đã bỏ). 6 / 7 lớp cột đỏ dưới vạch 10 → không kết luận được theo lớp. Chi tiết: [CONS-009](../../consultations/ALN-CONS-009_20261030_CONSULTATION_REQUEST_CHIA_GOLD_HYDRO.md).

![SC-20261030-05](figs/SC-20261030-05_BO_HOLDOUT_HYDRO/holdout_vs_kfold_theo_lop.png)

<a id="sc-20261030-04"></a>
### SC-20261030-04 — Gộp một sổ cái toàn dự án, mỗi ngày một biểu đồ, luật cập nhật cuối phiên (Tin #162–#164)
Hình: [figs/SC-20261030-04_GOP_SO_CAI_TOAN_DU_AN/](figs/SC-20261030-04_GOP_SO_CAI_TOAN_DU_AN/)
**Làm gì**
- Gộp sổ LVL (`Daily Reports.md`, 09/10 → 29/10) vào sổ này thành **một sổ duy nhất** (Phần B2). [Daily Reports.docx](Daily%20Reports.docx) = bản Word sinh từ sổ để Andy đọc.
- 17 ngày LVL mỗi ngày gắn **một biểu đồ gốc** (LVL EXP / RPT) ngay sau "Nổi bật", chú thích "Cách đọc" + mã báo cáo nguồn. 4 mục AutoLine chưa có hình được bù (2 biểu đồ vẽ từ số liệu thật, 1 sơ đồ luồng, 1 hình gốc). Thêm biểu đồ **hành trình toàn dự án** (Phần A).
- Luật **AIMS v2.8 §11d**: sổ duy nhất + bản Word · mỗi mục ≥ 1 hình (ưu tiên biểu đồ) · **L7 cuối phiên**: hỏi Andy cần cập nhật chi tiết gì; không có thì Claude tự ghi điểm nổi bật + biểu đồ + giải thích + link. `end` 4d · `check_docs` chặn mục không có hình.

**Nổi bật**
1. Sổ có 28 thư mục hình (10 SC + 18 NK, gồm hình tổng), 131 link, 0 hỏng (V0); `check_docs` 0 vi phạm, 36 test xanh.
2. Nguồn: [source/20261030_andy_aln_so_cai_cuoi_phien.md](../../source/20261030_andy_aln_so_cai_cuoi_phien.md).

**Hình**

> **Hình — Hành trình toàn dự án 09/10 → 30/10** (V1 — `scripts/hanh_trinh_du_an.py`). **Cách đọc:** mỗi thanh là một chặng, chữ bên phải là kết quả chính. Xanh lá = hướng hiệu quả (model train riêng) · đỏ = không đạt (nháp zero-shot) · cam = tiến bộ nhưng chưa đủ tốt · xanh dương = AutoLine theo chuẩn Hydro.

![SC-20261030-04](figs/SC-20261030-04_GOP_SO_CAI_TOAN_DU_AN/hanh_trinh_du_an.png)

<a id="sc-20261030-03"></a>
### SC-20261030-03 — Bảng Excel dataset tự cập nhật + sổ cái thành luật hệ thống (Tin #159, #161)
Hình: [figs/SC-20261030-03_KHO_EXCEL_SO_CAI/](figs/SC-20261030-03_KHO_EXCEL_SO_CAI/)
**Làm gì**
- `data/DATASET_TABLE.xlsx` (ngoài git) là bảng Excel dataset duy nhất. Nội dung là bản chép bảng chia dữ liệu theo mục đích của ALN-RPT-003 v0.3 (9 sheet); sinh bằng `scripts/dataset_xlsx.py` cùng lượt với `python scripts/data_table.py`. Sheet 2 lấy số tệp / GB / trạng thái kho trực tiếp từ manifest.
- `data_table.py --check` (lệnh `start` / `end`) báo **Excel cũ** khi lệch kho. Có thêm test canary; AIMS v2.6 §13.2 D5.
- Mở sổ cái này + luật AIMS §11d + kiểm `check_docs` (mục có thư mục hình thì phải có link, link hình không hỏng).

**Nổi bật**
1. Excel kiểm trên bản sao bằng Excel: 70 công thức, 0 lỗi; 9 bộ khớp kho, tổng 32.617 tệp / 15,61 GB (V0).
2. Cách làm chép từ LVL (`LINEVUE_DATA_TABLE.xlsx` + check báo đỏ khi bảng cũ), áp vào cơ chế D5 đã có của AutoLine.

**Hình**

> **Hình — Bảng dataset tự cập nhật** (vẽ từ luật AIMS §13.2 D5 — `scripts/so_cai_aln_figs.py`). **Cách đọc:** trái → phải: dữ liệu đổi → `data_table.py` so manifest với đĩa → sinh lại `DATASET_TABLE.md` + `.xlsx` → `start` / `end` chạy `--check`, báo đỏ khi có biến động hoặc Excel cũ.

![SC-20261030-03](figs/SC-20261030-03_KHO_EXCEL_SO_CAI/luong_cap_nhat_dataset.png)

<a id="sc-20261030-02"></a>
### SC-20261030-02 — Rò dữ liệu khi chia Hydro: vì sao không chia 70/15/15; cụm chung khung (chat nhầm LVL #2320–#2333 → ALN-REF-010)
Hình: [figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/)
**Làm gì**
- Andy hỏi nhầm vào phiên LVL sáng 30/10. Phiên LVL tổng hợp vào một tệp; AutoLine chép nguyên byte vào [ALN-REF-010](../../references/ALN-REF-010_20261030_CHAT_NHAM_LVL_CHIA_GOLD_RO_DU_LIEU.md) (+ hình + script). Lời Andy được lưu ở [source/20261030_andy_chat_nham_lvl_chia_gold_ro_du_lieu.md](../../source/20261030_andy_chat_nham_lvl_chia_gold_ro_du_lieu.md).
- Phiên AutoLine **tự chạy lại** các số: tất cả khớp. Chạy lại `leak_sim.py` cho ra JSON trùng sha (V0).

**Nổi bật**
1. **Chia ngẫu nhiên theo ảnh: 99,9 % ảnh chấm có vết đã thấy ở train** → điểm cao giả. Chia theo vết vẫn rò 31,4 % (511 ảnh chứa ≥ 2 vết). **Chia theo cụm chung khung: 0 %**. Còn 22,5 % ảnh chấm có khung kề ±3 ở train → lý do có vùng đệm (V0, 20 lần chia, phần chấm 30 %).
2. **8 nguồn rò L1–L8** (cùng vết khung kề · khác lượt · 2 mặt · khung dùng chung · khung kề khác cụm · cùng cáp · dải xanh · đọc holdout nhiều lần).
3. Cột `cum_chung_khung` (EXP-010) là **mã cụm**, không phải số vết: Andy đọc nhầm 3 lần → đề nghị đổi tên cột (e).
4. Mức (gradation) đổi theo lượt: cùng chỗ welded, A02 = partial, A03 = superficial → chấm theo **lớp**. 53 / 193 vết có ≥ 2 mức; 72 vết có mức nặng (complete / deep / extracted / important) (V0).
5. C01_A03 / C01_B03 lấy mọi khung (bước 1); 16 video còn lại bước 3; khoảng hở lẻ C02_A01 (27) · C02_A03 (114) (V0).
6. **Chờ Andy:** đề nghị a–f, trong đó (a) phân tầng theo mức khi chia.

**Hình**

> **Hình — H4 — Rò dữ liệu theo 3 cách chia (V0)**

![H4](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/H4_ro_theo_cach_chia.png)

> **Hình — H2 — Khung dùng chung + chuỗi cụm mã 4**

![H2](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/H2_khung_dung_chung_cum4.png)

> **Hình — H1 — C1:001_00: một vết, 2 lớp, mức khác nhau theo lượt**

![H1](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/H1_C1_001_00_muc.png)

> **Hình — H6 — C1:001_00 qua các khung (A02) và ở lượt khác (A03 18 ≈ A02 27)**

![H6](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/H6_A02_vs_A03.png)

> **Hình — H3b — Cùng chỗ welded, 2 lượt quay**

![H3b](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/H3b_cung_vet_khac_luot.png)

> **Hình — H5 — Một vết C1:022_00 ở 3 lượt quay mặt B**

![H5](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/H5_mot_vet_ba_luot.png)

Số của H4: [H4_leak_sim.json](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/H4_leak_sim.json) · script: [ALN-REF-010/scripts/](../../references/ALN-REF-010/scripts/).

<a id="sc-20261030-01"></a>
### SC-20261030-01 — Chia gold Hydro: phiếu tư vấn CONS-009, 3 trả lời, bảng Excel chia theo mục đích (Tin #151–#156)
Hình: [figs/SC-20261030-01_CHIA_GOLD_TU_VAN/](figs/SC-20261030-01_CHIA_GOLD_TU_VAN/)
**Làm gì**
- Andy: "split dataset is the most important for autoline". Viết phiếu [ALN-CONS-009](../../consultations/ALN-CONS-009_20261030_CONSULTATION_REQUEST_CHIA_GOLD_HYDRO.md) (§1 tiếng Anh, Q1–Q10, phương án A / B / C / D).
- Copilot, Grok và GPT trả lời (nguyên văn đang ở `Andy_Note/COPILOT.md`, `GROK.md`, `GPT.md`). Claude đánh giá từng bên và so sánh 3 nguồn trong chat.
- Bảng Excel chia dữ liệu theo mục đích, 9 sheet (RPT-003 v0.3).

**Nổi bật**
1. **3 / 3 tư vấn phản đối holdout Hydro 20 %**: lớp hiếm chỉ còn 12–14 nhóm cho phát triển. 2 / 3 chọn **B (không holdout Hydro, 5-fold theo cụm trên cả 193 nhóm)**. Gold khách (LineVue) vẫn là holdout và cổng nghiệm thu.
2. Lỗi các bên: ý OOF trên mọi fold của Grok là rò (không nhận). Lỗi của Claude: câu Q3 trong phiếu đặt dẫn dắt ("±15 khung gốc không nhất quán"), trong khi số khung gốc là nhất quán theo thời gian → đề nghị sửa phiếu v0.2.
3. Đề xuất của GPT nên giữ: kiểm rò L06–L14 · tập hiệu chỉnh tách bên trong 4 fold train · một cách chia khoá + đo độ nhạy theo seed · khung sạch theo khối liền.
4. **Chờ Andy:** lưu 3 nguyên văn + tổng hợp CONS-010 · xem lại QĐ 22 B2 · duyệt README EXP-012 (mô phỏng chia, CPU) → FID-001 v0.2.

**Hình**

> **Hình — Vì sao 3 / 3 tư vấn phản đối holdout 20 %** (EXP-010 `split_sensitivity.json`, V0 — `scripts/so_cai_aln_figs.py`). **Cách đọc:** cột xanh = số nhóm được chấm theo lớp nếu chia B (5-fold, mỗi nhóm chấm 1 lần); cột đỏ = số nhóm rơi vào holdout 20 % (A). 6 / 7 lớp chỉ còn 3–7 nhóm, dưới vạch đỏ 10 → phía holdout không kết luận được theo lớp. Chi tiết: [CONS-009](../../consultations/ALN-CONS-009_20261030_CONSULTATION_REQUEST_CHIA_GOLD_HYDRO.md) · [EXP-010](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md).

![SC-20261030-01](figs/SC-20261030-01_CHIA_GOLD_TU_VAN/holdout_vs_kfold_theo_lop.png)

<a id="sc-20261029-05"></a>
### SC-20261029-05 — Thước đo FID-000 v0.4 APPROVED (hợp đồng chỉ số), RPT-005, FID-001 nháp, QĐ 20–23 (Tin #104–#146)
Hình: [figs/SC-20261029-05_THUOC_DO_RPT005/](figs/SC-20261029-05_THUOC_DO_RPT005/)
**Làm gì**
- FID-000 qua 4 bản (v0.1 → v0.4) với 2 vòng phản biện GPT (CONS-006 phiếu "một thước", CONS-007 / 008 tổng hợp).
- Chuẩn hoá tư vấn: phiếu 6 phần + báo cáo tổng hợp (**QĐ 20**, `check_docs` chặn từ CONS-005). Báo cáo + hình viết tiếng Anh (**QĐ 21**).
- **QĐ 22** bổ sung E2: EXP-001 chỉ thu gọn khung LineVue · giữ holdout Hydro (chỉ số tổng) + 5-fold theo cụm · FID-002 song song · EXP-004 thêm nhánh model chỉ train Hydro.
- [RPT-005](../../reports/ALN-RPT-005_20261029_EXPERIMENT_SUMMARY_NEXT_STEPS/README.md) (tiếng Anh): tổng hợp thí nghiệm, vì sao LineVue chưa đánh giá được, 9 việc tiếp.
- [FID-001 v0.1 DRAFT](../../../features/ALN-FID-001_20261029_CHIA_GOLD_HYDRO.md): holdout 20 % cụm · 5-fold theo cụm · tập hiệu chỉnh = fold kế tiếp · vùng đệm ±15 · 5 kiểm rò.

**Nổi bật**
1. **QĐ 23 — FID-000 v0.4 APPROVED** dưới dạng hợp đồng chỉ số: một thước 4 tầng · 2 tầng đánh giá (kỹ thuật + giờ người S1-004) · cổng A nay / D sau · **Hydro không vào cổng** · IoU 0,5 là số chính · ngưỡng 0,50 / 0,50 / 0,30 + δ 0,03 vẫn **TẠM**.
2. GPT bắt được 3 lỗi thật của v0.3 (2,33 · Coverage 2 nghĩa · bootstrap theo 193 nhóm thay vì 114 cụm). GPT sót S1-004 / S1-007 (Claude bổ sung).
3. Commit bị chặn từ sau `a96b835` (PA-012).

**Hình**

> **Hình — LineVue — dòng thời gian khung theo video (RPT-005)**

![lv_timeline](figs/SC-20261029-05_THUOC_DO_RPT005/lv_timeline.png)

> **Hình — LineVue — số ảnh / cụm theo video (RPT-005)**

![lv_per_video](figs/SC-20261029-05_THUOC_DO_RPT005/lv_per_video.png)

<a id="sc-20261029-04"></a>
### SC-20261029-04 — EXP-010 EDA theo nhóm vết ĐẠT: 114 cụm chung khung, cáp 2 khác hẳn, 5-fold theo cụm (Tin #103–#127)
Hình: [figs/SC-20261029-04_EXP010_NHOM_VET/](figs/SC-20261029-04_EXP010_NHOM_VET/)
**Làm gì**
- [EXP-010 v1.2 DONE ĐẠT](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md): S1–S8 (đủ mọi đề xuất GPT) + LineVue L1–L3; kiểm rò 9 / 9 PASS; báo cáo Word tiếng Anh.
- **Sai sót CA-003:** Claude chạy khảo sát chia trước khi có README tiêu chí. Andy bắt được ("viết exp khảo sát phải có phương án trước khi làm") → viết EXP-010 README trước, công khai số đã thấy; luật mới: việc "khảo sát / phân tích / so sánh phương án" phải có README EXP trước khi chạy.

**Nổi bật (V0)**
1. Hydro: 193 nhóm → **114 cụm chung khung** (lớn nhất 9 nhóm, 74 nhóm đứng riêng). Holdout 20 % làm **6 / 7 lớp < 10 nhóm** ở phía chấm → luật R3 chọn **5-fold theo cụm**.
2. Trong một lượt các khung gần giống nhau (SSIM căn chỉnh 0,66); giữa các lượt trông khác hẳn (0,33) — cáp xoay, vết đổi chỗ trên mặt cắt.
3. **Cáp 2 khác hẳn:** độ nét trung vị C2 524, so với C1 6.547 / C3 12.525 → phải báo kết quả theo cáp.
4. Thu gọn khung **F2 (2 khung / lượt): 924 khung (−65 %), vẫn phủ 100 % (nhóm, lớp)**.
5. Lớp nhỏ: crushed 29 · long scratch 24 · welded 17 · bent 15 nhóm (< 30 → chưa đủ làm cổng, QĐ 11). Welded gần như luôn đi kèm lớp khác.
6. LineVue: cụm trung vị 10 ảnh / 57 khung, cách nhau ~3.200 khung; 22 / 94 khoảng có ảnh good.

**Hình**

> **Hình — S1 — số lớp / nhóm**

![S1](figs/SC-20261029-04_EXP010_NHOM_VET/s1_lop_moi_nhom.png)

> **Hình — S2 — box / nhóm**

![S2](figs/SC-20261029-04_EXP010_NHOM_VET/s2_box_moi_nhom.png)

> **Hình — S3 — khung / lượt**

![S3](figs/SC-20261029-04_EXP010_NHOM_VET/s3_khung_moi_luot.png)

> **Hình — S4 — trong lượt và giữa lượt**

![S4](figs/SC-20261029-04_EXP010_NHOM_VET/s4_trong_vs_giua_luot.png)

> **Hình — S5 — nhóm theo lớp × cáp**

![S5](figs/SC-20261029-04_EXP010_NHOM_VET/s5_nhom_theo_lop_cap.png)

> **Hình — S7 — độ nhạy chia + vùng đệm**

![S7](figs/SC-20261029-04_EXP010_NHOM_VET/s7_vung_dem.png)

> **Hình — S8 — thu gọn khung F0 / F1 / F2**

![S8](figs/SC-20261029-04_EXP010_NHOM_VET/s8_f0_f1_f2.png)

> **Hình — Một vết C2:040_00 ở 3 lượt quay**

![C2_040_00](figs/SC-20261029-04_EXP010_NHOM_VET/vi_du_C2_040_00_3_luot.png)

> **Hình — LineVue — cụm và khoảng hở**

![lv_cum](figs/SC-20261029-04_EXP010_NHOM_VET/lv_cum_va_khoang.png)

<a id="sc-20261029-03"></a>
### SC-20261029-03 — EXP-000 EDA-0 ĐẠT: hồ sơ dữ liệu Hydro + LineVue lần đầu (Tin #81–#102)
Hình: [figs/SC-20261029-03_EXP000_EDA0/](figs/SC-20261029-03_EXP000_EDA0/)
**Làm gì**
- [EXP-000](../../../../experiments/ALN-EXP-000_20261029_EDA_0/README.md): README v0.2 theo góp ý PL-E.9 của LVL → APPROVED → chạy → **v1.0 DONE ĐẠT** (T1 12 / 12; ngưỡng cụm 30 khung; T5 INCONCLUSIVE). Bảng Excel khảo sát từng ảnh / box / vết (bo_sung).

**Nổi bật (V0)**
1. LineVue: 2.241 ảnh · 18 nhóm video · **107 cụm anomaly** (ngưỡng 30 khung).
2. Hydro: 4.798 khung · 193 vết · 236 cặp · 3.864 box; **4 / 7 lớp < 30 vết**.
3. Cỡ sợi (T5) **INCONCLUSIVE**: Hydro đo được 64 % ảnh, sợi trung vị 33 px (khớp khoảng LVL 36–38 ± 15 %); LineVue chỉ đo được 2,5 % vì tìm dải cáp bằng độ sáng không tin được trên nền cỏ / giá kim loại. QĐ 14 (tạm chuẩn hoá sợi ≈ 75 px) vẫn chờ FID-003 tự đo.
4. LineVue: 11 bản trùng / 9 nhóm · 39 PNG mang đuôi .jpg · 5 video chỉ anomaly · 4 video chỉ good.

**Hình**

> **Hình — LineVue — cụm anomaly theo video**

![lv](figs/SC-20261029-03_EXP000_EDA0/linevue_cum_theo_video.png)

> **Hình — Hydro — số khung / vết**

![hydro](figs/SC-20261029-03_EXP000_EDA0/hydro_khung_moi_vet.png)

> **Hình — Cỡ sợi ước (V3)**

![co_soi](figs/SC-20261029-03_EXP000_EDA0/co_soi.png)

<a id="sc-20261029-02"></a>
### SC-20261029-02 — Nhập 9 bộ dữ liệu, kế hoạch theo epic, tiến độ tự sinh: P0 QUA (Tin #14–#80)
Hình: [figs/SC-20261029-02_NHAP_DU_LIEU_P0/](figs/SC-20261029-02_NHAP_DU_LIEU_P0/)
**Làm gì**
- A2: nhập **9 bộ 32.617 tệp / 15,61 GB** (ALN-DS-001…009) + SAM 3 + 2 checkpoint baseline A; sha256 từng tệp nguồn = đích (V0). `configs/data_sources.yaml` + `scripts/data_table.py` → `data/DATASET_TABLE.md`.
- [ALN-RPT-004](../../reports/ALN-RPT-004_20261029_KE_HOACH_TOAN_DU_AN_EPIC/README.md) kế hoạch 10 epic E0–E9. `pipeline_map.yaml` gồm phases / epics / 34 cổng; `progress.py` sinh RPT-001 + `pipeline.html`.
- CVAT riêng org `AUTOLINE` (**QĐ 13**). Test 18 → 33.

**Nổi bật**
1. **P0 QUA** (E0 4/4 · E1 4/4).
2. **Sai sót CA-001:** ghi "đã chứng minh R@10 0,08 → 0,49" nhưng đó là bản thử 45 ảnh → sửa; luật: mỗi số trích ghi mã EXP + lượt + dòng.
3. **Sai sót CA-002:** ghi Wire Rope "không có trên máy" trong khi có 16.529 tệp ở `D:\Auto_Label` (tìm hẹp). Phiên LVL bắt được → nhập DS-007 / 008 / 009; luật: trước khi ghi "không có" phải liệt kê toàn bộ thư mục.
4. Rủi ro: chưa push lần nào; có lúc 2 phiên AutoLine mở song song.

**Hình**

> **Hình — Kho dữ liệu AutoLine sau A2** (manifest, V0 — `scripts/so_cai_aln_figs.py`). **Cách đọc:** mỗi thanh là một bộ dữ liệu, dài theo số tệp; chữ bên phải = số tệp · GB. Xanh = dùng tham chiếu / train sau; xám = chỉ đánh giá lớp mới (không train). Hydro chiếm 12,98 / 15,61 GB. Chi tiết: [data/DATASET_TABLE.xlsx](../../../../data/DATASET_TABLE.xlsx) · [ALN-RPT-003](../../reports/ALN-RPT-003_20261029_DANH_MUC_DATASET_KE_HOACH_SU_DUNG/README.md).

![SC-20261029-02](figs/SC-20261029-02_NHAP_DU_LIEU_P0/kho_du_lieu.png)

<a id="sc-20261029-01"></a>
### SC-20261029-01 — Nhận bàn giao LVL (QĐ 174), chốt chuẩn Hydro, tài liệu hệ thống APPROVED (QĐ 2–19)
Hình: [figs/SC-20261029-01_CHUAN_HYDRO_7_LOP/](figs/SC-20261029-01_CHUAN_HYDRO_7_LOP/)
**Làm gì**
- Phiên Claude LVL rà soát và sửa AutoLine (QĐ 172 / 173), rồi **QĐ 174: bàn giao, AutoLine tự làm**. Tự kiểm sẵn sàng ALN-RPT-002 v0.1 → v0.3.
- Chép hồ sơ LVL làm tham khảo ALN-REF-001…009 (gồm bảng S1 Hydro nguyên văn + PDF bài báo, ALN-REF-007).
- SRS v0.2 → v3.1 · AIMS v1.2 → v2.3 · kiến trúc v0.2 → v1.1.

**Nổi bật — quyết định chính**
1. **Chuẩn nhãn = chuyên gia Hydro**, 7 lớp gốc (QĐ 2, 9) · **bỏ `other`** (QĐ 18) · **chỉ Hydro làm chuẩn gold**, bỏ hết nhãn LineVue v1.5 (QĐ 10 / 12) — nhãn LineVue vẽ lại theo chuẩn Hydro.
2. Được **gộp dữ liệu train model nền** có điều kiện SRS-DATA-013 (QĐ 4) · pipeline "C có điều kiện" (QĐ 5) · duyệt hết bản quyền (QĐ 8) · luật lớp ít vết < ~30 (QĐ 11).
3. **QĐ 16 duyệt PA-001** — SRS / AIMS / kiến trúc APPROVED · **QĐ 17** Claude AutoLine = trưởng kỹ thuật, AI khác = tham vấn · **QĐ 19** Andy + Claude quyết kỹ thuật; Stage 0 lặp tới khi đạt.
4. Chia gold = holdout trước + k-fold (QĐ 15) — về sau được xem lại (SC-20261029-04, SC-20261030-01).

**Hình**

> **Hình — 7 lớp chuẩn Hydro** (LVL-RPT-036 `fig3_lop_hydro.png`). **Cách đọc:** mỗi ô là một ví dụ box của chuyên gia Hydro theo lớp / mức — đây là chuẩn nhãn duy nhất của AutoLine (QĐ 2 / 9 / 10 / 18). Định nghĩa đầy đủ: [ALN-REF-007](../../references/ALN-REF-007_20261029_CHUAN_GAN_NHAN_HYDRO_BANG_S1_NGUYEN_VAN.md).

![SC-20261029-01](figs/SC-20261029-01_CHUAN_HYDRO_7_LOP/fig3_lop_hydro.png)

<a id="sc-20261028-01"></a>
### SC-20261028-01 — Khởi động AutoLine: LVL đóng băng, dựng repo A1
Hình: [figs/SC-20261028-01_KHOI_DONG_AUTOLINE/](figs/SC-20261028-01_KHOI_DONG_AUTOLINE/)
**Làm gì**
- Nhãn LineVue v1.5 bị đánh giá là vẽ "sai chuẩn" (mold, shadow) → **đóng băng LVL** (QĐ 170) và làm mới AutoLine, chép code chọn lọc theo giai đoạn.
- A1 (QĐ 1): tạo repo từ `D:\ISO\ISO_lean_template` (18 test xanh ngay). Chép `source/` (3 slide James + lời Andy, sha256 khớp, COPY_MANIFEST). Viết SRS v0.1, kiến trúc v0.1, AIMS v1.1. Hook chặn ghi vào LVL / Auto_Label; `progress.py` + `pipeline_map.yaml`.

**Nổi bật**
1. Luật gốc: **mọi yêu cầu / thiết kế chỉ dựa vào `docs/records/source/`**; LVL + Auto_Label chỉ đọc.
2. Ngày 28/10 không có biên bản phiên riêng; ghi bù từ lịch sử PROJECT_STATUS (V1).

**Hình**

> **Hình — Đề bài — 3 slide James (09/10)**

![James](figs/SC-20261028-01_KHOI_DONG_AUTOLINE/all.jpg)

---

## Phần B2 — Giai đoạn LVL 09/10 → 29/10 (trước AutoLine; chép từ sổ LVL `Daily Reports.md`, V1)
Mục LVL 30/10 không chép (trùng [SC-20261030-02](#sc-20261030-02)). Chi tiết từng ngày: báo cáo LVL ghi trong chú thích hình (`D:\LineVue_Label\…`, chỉ đọc).

### LVL 2026-10-29 — Phản biện kế hoạch + dataset AutoLine, EDA LineVue, QĐ 176 (LVL #2305–#2319)
**Làm gì**
- Phản biện kế hoạch AutoLine (ALN-RPT-001): thiếu FID thước đo, thiếu kịch bản lớp mới, cỡ bộ kiểm, quy trình vẽ 2 lượt, trình tự cổng → AutoLine đã nhận vào ALN-RPT-004 v0.2.
- Rà bảng dataset → ghi **PL-E.1…E.9** vào ALN-RPT-002 (trước QĐ 176).
- EDA LineVue từ tên tệp, rà README EXP-000, rà 8 cổng E2.
- **QĐ 176:** LVL chỉ đọc AutoLine → mở file nháp gửi AutoLine (`NHAP_GUI_AUTOLINE_20261029.md`, hồ sơ LVL) (N-01…N-05).

**Nổi bật**
1. **Wire Rope có sẵn trên máy** (`D:\Auto_Label\data\raw\Wire Rope Defects.v1i.coco\`, 16.524 ảnh) — hồ sơ AutoLine ghi sai "không có trên máy" (V0).
2. Bị sót: **araz** (drone, thay được DS-007) · **kinectrics_general_sector2** (ống, có nhãn — bộ thử "lớp mới") · mask chuyên gia Hydro (chấm SAM 3) · 2.159 khung sạch (đo báo sai).
3. **LineVue:** tên tệp chứa video + số khung (2.241 / 2.241); **107 cụm anomaly** (khớp LVL-EXP-063); 5 video chỉ anomaly, 4 old_video chỉ normal; holdout `new_inspection_14` chỉ 8 cụm; **39 PNG mang đuôi .jpg** + 11 trùng (V0).
4. **Thu gọn khung không mất vết:** Hydro 1 vết chỉ thấy ở 1 khung, 5 vết ≤ 3 khung (V0) → luật A (phủ dọc dây) / B (khung cô lập) / C (khung nét); phản biện "cách (b)": hậu kiểm sau khi Andy vẽ là **vòng tròn** nếu Andy chỉ vẽ khung đã giữ.
5. Cổng E2: 3 cổng `file:` chỉ kiểm tệp tồn tại (`progress.py` dòng 146–147) → đề nghị kiểm bằng test (N-01).


> **Hình — LineVue: cụm anomaly theo video** (AutoLine EXP-000, V0). **Cách đọc:** mỗi cột là một video, chiều cao = số cụm anomaly (khung cách nhau ≤ 30) → tổng 107 cụm. Hai video ni_19 / ni_20 nhiều nhất; ni_15 / ni_46 chỉ 1 cụm; 4 old_video (ov_) không có cụm nào (chỉ ảnh good).

![2026-10-29](figs/NK-20261029_EDA_LINEVUE/linevue_cum_theo_video.png)

**Chờ Andy:** Y-13…Y-25 (ALN-RPT-002) · gỡ ngoại lệ hook `ALN_RPT_002` (sửa code LVL đóng băng) · commit / push LVL.
> **Các mục từ 28/10 trở về trước:** ghi bù ngày 2026-10-30 từ nhật ký ngày [`docs/records/daily/2026-10/LVL-DAY-*.md`](../../daily/2026-10/) và `git log` — mức **V1** (đọc lại hồ sơ, không đo lại). Số liệu là số tại thời điểm đó; nhiều số về sau bị thay (thước cũ, gold cũ) — xem ghi chú "về sau".

### LVL 2026-10-28 — Chuẩn Hydro, tư vấn 6 phần, đóng băng LVL
**Làm gì:** QĐ 161 (Kinectrics có giấy phép Hydro) · QĐ 162 (mọi cỡ dây, Hydro làm nền) · QĐ 163 (gom 5 dataset ngoài) · QĐ 164 (bộ lớp = **7 lớp Hydro + `other`**) · bảng duyệt overheating 578 dòng · LVL-CONS-051 tách 6 phần, 3 AI phản biện · dọn ổ đĩa · **đóng băng LVL** (QĐ 170) + LVL-RPT-041 bàn giao sang AutoLine.
**Nổi bật:** nhãn LineVue v1.5 do Andy tự vẽ theo "chuẩn Andy" → không dùng làm chuẩn; **Hydro là chuẩn duy nhất**. Số đo cỡ sợi: Hydro 36–38 px, LineVue 72–78 px (~2 lần), LineVue 3 cỡ dây. Dự án làm tiếp ở `D:\AutoLine`.

> **Hình — Chuẩn 7 lớp Hydro** (LVL-RPT-036). **Cách đọc:** mỗi ô là một ví dụ box của chuyên gia Hydro theo lớp / mức. Từ ngày này đây là **chuẩn nhãn duy nhất**; nhãn LineVue v1.5 tự vẽ bị bỏ.

![2026-10-28](figs/NK-20261028_CHUAN_HYDRO_7_LOP/fig3_lop_hydro.png)

### LVL 2026-10-27 — I-gold khoá, RF-DETR giữ R1-tile, chuẩn ngành
**Làm gì:** kéo task 44 / 45 → I-gold khoá 30 ảnh / 113 vết; EXP-056 chính thức; D2 gọi tên bằng ảnh mẫu; CONS-048 → RPT-033 kế hoạch; D9 (FID-019) code đủ 9 / 9 bước + chạy thử GPU; E3 rà báo sai (task 47).
**Nổi bật:** giữ **RF-DETR R1-tile** (QĐ 152); gọi tên ảnh mẫu INCONCLUSIVE; nháp chạy ~4,5 s / ảnh nhưng **chưa tốt** (R@10 0,52, ~4 FP / ảnh); LineVue = robot Kinectrics (camera HD, 7 tham số, 3 cỡ dây); **CA-067:** 132 vết sót trên ảnh đã vẽ, 4 giờ vẽ lại.

> **Hình — Nháp RF-DETR R1-tile trên VALID 15 ảnh / 172 vết** (LVL-RPT-034, EXP-056). **Cách đọc:** trục ngang K = số nháp tối đa / ảnh. K tăng thì recall (cam) lên tới 0,52, nhưng precision (xanh) tụt về ~0,6 và báo nhầm (cột xám) lên ~4 / ảnh → nháp **chưa tốt**.

![2026-10-27](figs/NK-20261027_NHAP_CHUA_TOT/fig2_p_r_theo_k.png)

### LVL 2026-10-26 — RF-DETR thắng tạm, chia theo khối
**Làm gì:** cổng A vòng 2; GPT chia đoạn; CONS-045 (3 AI); chia + khoá I-gold (30 ảnh / 15 khối) và `handover50_v2` (50 ảnh / 16 khối); FID-019 v1.0, EXP-059 / 060 v1.0 duyệt.
**Nổi bật:** RF-DETR ô dải cáp **R@10 0,52 vs 0,29** → `PROVISIONAL_WINNER` (3 / 3 video); GPT chia đoạn tăng recall nhưng FP 0,8 → 3,3 / ảnh; phát hiện `inspection_14` chỉ 8 cụm anomaly và handover v1 đã chiếm hết (CA-065) → chia theo **khối** (QĐ 149).

> **Hình — Recall theo số nháp / ảnh** (LVL-RPT-032). **Cách đọc:** 4 đường = 4 cách chạy RF-DETR. Ô dải cáp (đỏ, xanh) vượt hẳn cả ảnh (xám 0,08); 6 lớp ô dải cáp đạt **0,52** ở K = 10 → được chọn tạm (`PROVISIONAL_WINNER`).

![2026-10-26](figs/NK-20261026_RECALL_THEO_K/fig6_recall_theo_k.png)

### LVL 2026-10-25 — EXP-053 lần A, gỡ ràng buộc, RF-DETR 2 × 2
**Làm gì:** GT3 v1.3 đóng băng (24 ảnh, 254 vết); lô tăng mẫu 60 ảnh; EXP-053 lần A; RPT-031 gỡ ràng buộc (QĐ 128–142); FID-018 v1.4; EXP-056 RF-DETR 2 × 2.
**Nổi bật:** nguồn nháp tốt nhất chỉ chạm **23 %** vết; mold 1 / 82; đúng chỗ + đúng tên 8 % → Andy: **chưa good enough**. RF-DETR ô dải cáp ở độ phân giải gốc: R@10 0,08 → 0,49 (1 lớp), 0,39 → 0,52 (6 lớp).

> **Hình — RF-DETR 2 × 2** (LVL-RPT-032, EXP-056). **Cách đọc:** cùng model, chỉ đổi đầu vào. Nhóm R@10: cả ảnh 1 lớp 0,08 · cả ảnh 6 lớp 0,39 · **ô dải cáp** 1 lớp 0,49 · 6 lớp 0,52 → cắt ô dải cáp ở độ phân giải gốc là tác dụng chính; vẫn dưới mục tiêu 0,55 (đường đứt).

![2026-10-25](figs/NK-20261025_RFDETR_O_DAI_CAP/fig5_rfdetr_2x2.png)

### LVL 2026-10-24 — GT3 thước độc lập, đánh giá tổng
**Làm gì:** làm sạch kho ảnh lành (không đạt); thước box S3 / S4 / S5; GT3 vẽ mù 24 ảnh / 122 box; pilot RF-DETR; RPT-028 đánh giá tổng; dataset LineVue (CVAT task 32–39); Class Card v2.1.
**Nổi bật:** **GT3:** nháp đúng chỗ 54–76 % nhưng chỉ tìm ra **21–28 % vết**; số dev 0,35–0,42 bị **thổi phồng** (gold dev dựng từ chính đề xuất). Kho "good" của khách 82–88 % có vết. Kết luận RPT-028: zero-shot / few-shot thuần **chưa đủ**; nghiệm thu pipeline James trên LineVue chưa đạt (cold start mới "đạt quy trình").

> **Hình — GT3, thước vẽ mù** (LVL-RPT-030). **Cách đọc:** thanh xanh = precision (box nháp trúng vết) 0,54–0,84; thanh cam = recall (vết được tìm thấy) chỉ 0,09–0,25 → mọi nguồn nháp chỉ tìm được khoảng **1 / 4 vết**.

![2026-10-24](figs/NK-20261024_GT3_NHAP_TIM_1_PHAN_4/fig1_gt3_precision_recall.png)

### LVL 2026-10-23 — Gold v1 thiên lệch, chuẩn vết theo Hydro
**Làm gì:** CONS-040; FID-017 v1.2 / FID-008 v1.5; DEC-001 chuẩn vết theo Hydro; F3 / F4 / F5 / F8.1; RPT-026 thước đo; gold_linevue v2 (247 vết).
**Nổi bật:** gold v1 **thiếu vết** (35 % vùng ngẫu nhiên có lỗi) và **nghiêng về nguồn đã đề xuất** → đổi thước là đổi F1 (Qwen 0,194 → 0,419). 88 % ảnh good có vết (task 39).

> **Hình — Đổi thước là đổi F1** (LVL-EXP-048). **Cách đọc:** mỗi nhóm cột = một nguồn nháp; mỗi màu = một bản thước (gold v1, bỏ vết nhỏ, thêm vết…). Cùng một nháp mà điểm nhảy theo thước (Qwen A11 0,19 → 0,42) → gold v1 không đáng tin.

![2026-10-23](figs/NK-20261023_DOI_THUOC_DOI_F1/f1_rulers.png)

### LVL 2026-10-22 — Họp tuần, repo nhóm, kế hoạch Qwen
**Làm gì:** AIMS §15 quy trình họp tuần; bộ họp tuần v0.17 → v0.18; repo nhóm `research/andy/` (QĐ 95); CONS-039 → RPT-024 → FID-017.
**Nổi bật:** RPT-024 kết luận: **dừng Qwen**, song song thuật toán + thước độc lập, Stage 2 là đường local chính. Colab của Andy tái hiện đúng thí nghiệm.

> **Hình — Vì sao cần thước độc lập** (LVL-RPT-022 slide 13). **Cách đọc:** cùng 50 ảnh, cùng đầu ra; chỉ đổi thước (cột xám = nhãn thư mục khách, cột xanh = gold dự án) thì điểm lệch tới 0,35. Gold dựng từ đề xuất của chính model nên không đo được → phải có thước vẽ mù.

![2026-10-22](figs/NK-20261022_CAN_THUOC_DOC_LAP/w_slide_en_13.png)

### LVL 2026-10-21 — Dừng tối ưu Qwen
**Làm gì:** EXP-041 thang A0–A11 (13 cấu hình Qwen3-VL-4B); GPT cùng đường; LVL-RPT-022 deck họp VI + EN.
**Nổi bật:** Qwen tốt nhất **F1 0,194**, cổng FAIL mọi bậc → **dừng tối ưu Qwen (QĐ 94)**; GPT S2 F1 0,44; GPT S2 + bản đồ top 3: 0,58 trên dev (về sau: dev thổi phồng — 23–24/10).

> **Hình — GPT vs Qwen trên cùng ô ảnh** (LVL-RPT-022 slide 10). **Cách đọc:** cùng 50 ảnh, cùng ô cắt: Qwen 4B recall 0,09 (cột trái), GPT 0,33; GPT trên cả dải cáp precision 0,77 → GPT tìm ~4 lần nhiều vết hơn Qwen → **dừng tối ưu Qwen**.

![2026-10-21](figs/NK-20261021_DUNG_QWEN/w_slide_en_10.png)

### LVL 2026-10-20 — Pipeline chạy thật, Phase 1B không đạt
**Làm gì:** RPT-021; FID-008 v1.2 + code; EXP-040 chạy LineVue với Qwen3-VL-4B + SAM 3 gọi thật; EXP-041 K5 / K9.
**Nổi bật:** nháp Qwen zero-shot trên Gold LineVue **F1 ≈ 0,01**; Andy sửa 20 ảnh mất 45 phút → **nháp có hại → Phase 1B KHÔNG ĐẠT**. Lỗi ở đầu vào + cách hỏi + thước chấm (SAM 3 ép méo 1008², độ phân giải hiệu dụng ~46 px / token > vết 42 px). CA-035: lần thử trước không gọi model thật.

> **Hình — Pipeline thật trên Gold LineVue v1** (LVL-EXP-040). **Cách đọc:** gần như không có cột: nháp Qwen3-VL-4B → SAM 3 đạt ~0 ở 4 / 5 lớp, chỉ deposit F1 ~0,06; đường đứt = ngưỡng 0,5 → **Phase 1B KHÔNG ĐẠT**.

![2026-10-20](figs/NK-20261020_PHASE1B_KHONG_DAT/e40_cold_prf.png)

### LVL 2026-10-19 — Gold LineVue v1, GPT trên LineVue
**Làm gì:** FID-008 v1.0 + `stage1.py` + `pipeline.py`; Stage 1 thật trên CVAT; EXP-036 / 037 / 038; LVL-RPT-019 báo cáo tổng VI + EN.
**Nổi bật:** **Gold LineVue v1** (50 ảnh, 188 vết, đóng băng); GPT phóng dải cáp F1 0,44 (P 0,77 / R 0,31), Qwen 4B 0,07; Qwen 4B prompt mở báo lỗi 20 / 20 ảnh; nháp Qwen → SAM 3 đúng 0 / 16. Mốc deploy 19/10 trễ.

> **Hình — GPT trên Gold LineVue v1** (LVL-RPT-022 slide 8). **Cách đọc:** cột cam trái: GPT nhìn dải cáp phóng ×2 đạt F1 **0,44**; GPT cả khung 0,26; Qwen 4B 0,07 → cắt dải cáp giúp GPT tìm gấp đôi vết (29 → 58), nhưng vẫn sót 130 / 188.

![2026-10-19](figs/NK-20261019_GPT_LINEVUE/w_slide_en_8.png)

### LVL 2026-10-18 — Kiểm nhãn, ảnh mẫu, Class Card
**Làm gì:** FID-014 (kiểm nhãn) / 015 (gợi ý nhãn bằng ảnh mẫu) / 016 (Class Card) APPROVED; EXP-031 / 032 / 033 / 035; QĐ 57 tiến độ tự động (`progress.py`).
**Nổi bật:** DINOv2 cả khung AUROC 0,845 > PatchCore 0,778 > Qwen-kNN 0,612; bỏ phiếu ảnh mẫu 0,6 → 0,888.

> **Hình — Bản đồ bất thường trên LineVue** (LVL-EXP-031). **Cách đọc:** khung trái = AUROC (càng dài càng tốt): DINOv2 cả khung **0,845**, PatchCore 0,778, mốc Qwen-kNN 0,612; khung phải = % ảnh good bị báo nhầm.

![2026-10-18](figs/NK-20261018_DINOV2_PATCHCORE/e31_results.png)

### LVL 2026-10-17 — Đường học Stage 2, bộ sạch LineVue
**Làm gì:** EXP-012 / 013 / 014 (GPU); CONS-024; bộ sạch LineVue 2.230 ảnh + phép chia v4; EXP-017 thử cấp ảnh LineVue.
**Nổi bật:** Stage 2: **200 ảnh / lớp → F1 0,66–0,68**; Qwen 2B point không lớp F1 0,49 (Hydro); 5 lỗi / lớp 0,54–0,64.

> **Hình — Đường học Stage 2** (LVL-EXP-012). **Cách đọc:** trục ngang = số ảnh / lớp. F1 tăng đều từ ~0,31 (10 ảnh) lên **0,66–0,68 (200 ảnh)**, chạm 90 % mức train đủ (đường đứt 0,64) → ~200 ảnh / lớp là đủ dùng.

![2026-10-17](figs/NK-20261017_DUONG_HOC_STAGE2/fig1_curve_aggregate.png)

### LVL 2026-10-12 → 10-16 — Thử từng khâu trên Hydro (không có nhật ký ngày; theo `git log`)
**Làm gì:** EXP-002 (Qwen 2B / 4B trên gold v1) · EXP-003 (SAM 3) · EXP-004 (Qwen trả điểm) · EXP-005 / 006 (sửa nháp Stage 1) · EXP-007 (RF-DETR trên GPU) · EXP-009 (checkpoint Auto_Label làm mốc) · EXP-010 (Stage 2 train lại) · FID-006 / 007 APPROVED · `cvat_client`, `stage2.py`.
**Nổi bật:** box hỏng ở Qwen, điểm hỏng ở SAM 3 (RPT-008); sửa nháp tốn ~6–8 lần thao tác so với vẽ từ đầu (EXP-005); **Stage 2 RF-DETR train lại F1 0,641–0,655 vs zero-shot Qwen 0,07–0,09** (EXP-010) → hướng "model riêng dự án" mạnh hơn zero-shot rõ rệt.

> **Hình — Zero-shot vs model train trên nhãn Hydro** (LVL-RPT-011). **Cách đọc:** cột xám Qwen 2B zero-shot 0,33; các cột màu = model có train 0,63–0,70 → **model riêng dự án mạnh gấp ~2 lần**. (Hình tính box không phân lớp, IoU 0,3; số ở ý trên tính theo lớp nên zero-shot thấp hơn.)

![2026-10-12](figs/NK-20261012_STAGE2_TRAIN_VS_ZEROSHOT/fig7_trained_vs_zeroshot.png)

### LVL 2026-10-11 — Làm lại sạch theo 3 slide James, 6 FID
**Làm gì:** làm lại từ đầu theo slide James; kế hoạch end-to-end; FID-001…005, 009 APPROVED; code + 118 test; chép đủ 4.798 ảnh Hydro; EXP-001 đo Qwen3-VL.
**Nổi bật:** **zero-shot Qwen3-VL-2B trên Hydro F1 0,306 vs GPT 0,744**, AUROC ảnh 0,5; 2,19 s / lượt, VRAM 4,4 GB. Andy: mọi yêu cầu chỉ dựa vào `docs/records/source/`.

> **Hình — F1 trên Hydro G-579** (LVL-EXP-001). **Cách đọc:** thanh càng dài càng tốt. Qwen3-VL-2B tại chỗ **30,6** (cam) kém xa GPT **74,4** (tím) và model có train 78–80 (xám).

![2026-10-11](figs/NK-20261011_QWEN_VS_GPT/fig1_f1_models.png)

### LVL 2026-10-10 — Khởi tạo dự án
**Làm gì:** tạo repo LVL từ template ISO, chép hồ sơ CAL; SRS / kiến trúc / AIMS_MANUAL DRAFT; hook + check_docs + run_exp.
**Nổi bật:** hệ thống hồ sơ kiểm bằng code ngay từ ngày đầu.

> **Hình — Khung pipeline theo 3 slide** (vẽ 11/10, LVL-RPT-001). **Cách đọc:** A cold start (vàng = VLM, xanh = SAM 3, cam = người) → cổng "Good enough?" → B Stage 1 người sửa nháp → C Stage 2 model riêng, chỉ giữ khi tốt hơn trên gold.

![2026-10-10](figs/NK-20261010_KHOI_TAO_PIPELINE/pipeline_e2e.png)

### LVL 2026-10-09 — Đề bài
James gửi **3 slide**: cold start cho lớp mới (VLM + SAM 3 + gold, "never trained on") → vòng 2 stage với model pre-label riêng dự án (giữ khi tốt hơn trên gold) → Phase 1: thử GPT, đo VLM Qwen tại chỗ, pipeline một người dùng. Nguồn: `docs/records/source/20261009_james_slides/`.

> **Hình — Đề bài: 3 slide James.** **Cách đọc:** slide 1 cold start lớp mới (VLM + SAM 3 + gold, gold không bao giờ train) → slide 2 vòng 2 stage với model pre-label riêng → slide 3 việc Phase 1.

![2026-10-09](figs/NK-20261009_DE_BAI/all.jpg)

---

## Phần C — Danh mục thư mục hình
| Mục | Thư mục | Tệp | Gốc (chép nguyên byte) |
|---|---|---|---|
| SC-20261102-05 | [figs/SC-20261102-05_TONG_KET_PHIEN_11/](figs/SC-20261102-05_TONG_KET_PHIEN_11/) | tong_ket | vẽ mới: [ve.py](figs/SC-20261102-05_TONG_KET_PHIEN_11/ve.py) |
| SC-20261102-04 | [figs/SC-20261102-04_CAP_DE_NHAM/](figs/SC-20261102-04_CAP_DE_NHAM/) | ma_tran_nham_hydro · phan_bo_hydro_linevue | vẽ mới: [ve.py](figs/SC-20261102-04_CAP_DE_NHAM/ve.py) · [ve_phan_bo.py](figs/SC-20261102-04_CAP_DE_NHAM/ve_phan_bo.py) |
| SC-20261102-03 | [figs/SC-20261102-03_QD84_BO_LOP/](figs/SC-20261102-03_QD84_BO_LOP/) | gpt_truoc_sau · khung_bo_lop | vẽ mới: [ve.py](figs/SC-20261102-03_QD84_BO_LOP/ve.py) · [ve_gpt.py](figs/SC-20261102-03_QD84_BO_LOP/ve_gpt.py) |
| SC-20261102-02 | [figs/SC-20261102-02_CONS034_BO_LOP/](figs/SC-20261102-02_CONS034_BO_LOP/) | dong_thuan | vẽ mới: [ve.py](figs/SC-20261102-02_CONS034_BO_LOP/ve.py) |
| SC-20261102-01 | [figs/SC-20261102-01_T11_VONG1/](figs/SC-20261102-01_T11_VONG1/) | t11_vong1 | vẽ mới: [ve.py](figs/SC-20261102-01_T11_VONG1/ve.py) |
| SC-20261101-28 | [figs/SC-20261101-28_REF015_DUYET/](figs/SC-20261101-28_REF015_DUYET/) | cong_buoc2 | vẽ mới: [ve.py](figs/SC-20261101-28_REF015_DUYET/ve.py) |
| SC-20261101-27 | [figs/SC-20261101-27_BUOC2_CONG/](figs/SC-20261101-27_BUOC2_CONG/) | cong_buoc2 | vẽ mới: [ve.py](figs/SC-20261101-27_BUOC2_CONG/ve.py) |
| SC-20261101-26 | [figs/SC-20261101-26_N1_FAIL/](figs/SC-20261101-26_N1_FAIL/) | n1_theo_lop | vẽ mới: [ve.py](figs/SC-20261101-26_N1_FAIL/ve.py) |
| SC-20261101-25 | [figs/SC-20261101-25_N1_TRAN_11USD/](figs/SC-20261101-25_N1_TRAN_11USD/) | chi_phi_n1 | vẽ mới: [ve.py](figs/SC-20261101-25_N1_TRAN_11USD/ve.py) |
| SC-20261101-24 | [figs/SC-20261101-24_N1_THU_KHO/](figs/SC-20261101-24_N1_THU_KHO/) | token_thu_kho | vẽ mới: [ve.py](figs/SC-20261101-24_N1_THU_KHO/ve.py) |
| SC-20261101-23 | [figs/SC-20261101-23_N1_README/](figs/SC-20261101-23_N1_README/) | don_vi_n1 | vẽ mới: [ve.py](figs/SC-20261101-23_N1_README/ve.py) |
| SC-20261101-22 | [figs/SC-20261101-22_TONG_KET_PHIEN_10/](figs/SC-20261101-22_TONG_KET_PHIEN_10/) | test_phien10 | vẽ mới: — |
| SC-20261101-21 | [figs/SC-20261101-21_FID014_DONE/](figs/SC-20261101-21_FID014_DONE/) | bang_chung_luat | vẽ mới: — |
| SC-20261101-20 | [figs/SC-20261101-20_FID014_V13/](figs/SC-20261101-20_FID014_V13/) | hydro_figure1 | vẽ mới: — |
| SC-20261101-19 | [figs/SC-20261101-19_H03_OPERATIONAL/](figs/SC-20261101-19_H03_OPERATIONAL/) | h03_bang_chung_t03 | vẽ mới: — |
| SC-20261101-18 | [figs/SC-20261101-18_T03_WELDED/](figs/SC-20261101-18_T03_WELDED/) | t03_ket_qua | vẽ mới: — |
| SC-20261101-17 | [figs/SC-20261101-17_CARD_V01/](figs/SC-20261101-17_CARD_V01/) | card_bang_chung_t01 | vẽ mới: — |
| SC-20261101-16 | [figs/SC-20261101-16_KET_QUA_T01/](figs/SC-20261101-16_KET_QUA_T01/) | t01_ket_qua | vẽ mới: — |
| SC-20261101-15 | [figs/SC-20261101-15_LUAT_H01_H04/](figs/SC-20261101-15_LUAT_H01_H04/) | h01_andy_vong_do_xanh | vẽ mới: — |
| SC-20261101-14 | [figs/SC-20261101-14_BAI_KIEM_MU_T01/](figs/SC-20261101-14_BAI_KIEM_MU_T01/) | t01_chia | vẽ mới: — |
| SC-20261101-13 | [figs/SC-20261101-13_EXP016_KET_QUA/](figs/SC-20261101-13_EXP016_KET_QUA/) | m3_cap · m4_s1 | vẽ mới: — |
| SC-20261101-12 | [figs/SC-20261101-12_EXP016_KHOA/](figs/SC-20261101-12_EXP016_KHOA/) | q2_thuoc_mau | vẽ mới: — |
| SC-20261101-11 | [figs/SC-20261101-11_TONG_KET_PHIEN_9/](figs/SC-20261101-11_TONG_KET_PHIEN_9/) | tong_ket | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261101-09 | [figs/SC-20261101-09_GPT_KIEM_RPT009/](figs/SC-20261101-09_GPT_KIEM_RPT009/) | chuoi_truy_vet | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261101-08 | [figs/SC-20261101-08_SO_NHIN_FOLD/](figs/SC-20261101-08_SO_NHIN_FOLD/) | so_lan_nhin | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261101-07 | [figs/SC-20261101-07_CHONG_HARKING/](figs/SC-20261101-07_CHONG_HARKING/) | duoc_khong_duoc | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261101-06 | [figs/SC-20261101-06_GPT_DUYET_EXP016/](figs/SC-20261101-06_GPT_DUYET_EXP016/) | box_vs_nhom_vet | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261101-05 | [figs/SC-20261101-05_SO_CAI_TU_KIEM/](figs/SC-20261101-05_SO_CAI_TU_KIEM/) | thieu_truoc_sau | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261101-04 | [figs/SC-20261101-04_SAI_SOT_CA017_CA018/](figs/SC-20261101-04_SAI_SOT_CA017_CA018/) | so_muc_theo_ngay | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261101-03 | [figs/SC-20261101-03_BUOC2_FID_CHUAN_LOP/](figs/SC-20261101-03_BUOC2_FID_CHUAN_LOP/) | nam_nhan_nguon | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261101-02 | [figs/SC-20261101-02_CHUAN_HOA_TOAN_HYDRO/](figs/SC-20261101-02_CHUAN_HOA_TOAN_HYDRO/) | so_do_toan_hydro | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261101-01 | [figs/SC-20261101-01_CONS028_FINAL/](figs/SC-20261101-01_CONS028_FINAL/) | thu_tu_f28 | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261031-01 | [figs/SC-20261031-01_LUU_DO_JAMES_BO_LOP/](figs/SC-20261031-01_LUU_DO_JAMES_BO_LOP/) | so_test_theo_phien | vẽ mới: [so_cai_s9_figs.py](scripts/so_cai_s9_figs.py) |
| SC-20261030-08 | [figs/SC-20261030-08_BAI_KIEM_BO_LOP/](figs/SC-20261030-08_BAI_KIEM_BO_LOP/) | dung_lop_hai_bai | vẽ mới: [so_cai_s6_figs.py](scripts/so_cai_s6_figs.py) |
| SC-20261030-07 | [figs/SC-20261030-07_CODE_DO_DOT_3A1/](figs/SC-20261030-07_CODE_DO_DOT_3A1/) | test_va_pha_thu | vẽ mới: [so_cai_s6_figs.py](scripts/so_cai_s6_figs.py) |
| SC-20261030-06 | [figs/SC-20261030-06_BACKLOG_CHUAN_UU_TIEN/](figs/SC-20261030-06_BACKLOG_CHUAN_UU_TIEN/) | pipeline_backlog | chụp `pipeline.html` (Edge headless) |
| SC-20261030-05 | [figs/SC-20261030-05_BO_HOLDOUT_HYDRO/](figs/SC-20261030-05_BO_HOLDOUT_HYDRO/) | holdout_vs_kfold_theo_lop | chép từ SC-20261030-01 (vẽ bằng so_cai_aln_figs.py) |
| SC-20261030-04 | [figs/SC-20261030-04_GOP_SO_CAI_TOAN_DU_AN/](figs/SC-20261030-04_GOP_SO_CAI_TOAN_DU_AN/) | hanh_trinh_du_an | vẽ mới: [hanh_trinh_du_an.py](scripts/hanh_trinh_du_an.py) |
| SC-20261030-03 | [figs/SC-20261030-03_KHO_EXCEL_SO_CAI/](figs/SC-20261030-03_KHO_EXCEL_SO_CAI/) | luong_cap_nhat_dataset | vẽ mới: [so_cai_aln_figs.py](scripts/so_cai_aln_figs.py) |
| SC-20261030-01 | [figs/SC-20261030-01_CHIA_GOLD_TU_VAN/](figs/SC-20261030-01_CHIA_GOLD_TU_VAN/) | holdout_vs_kfold_theo_lop | vẽ mới từ EXP-010: [so_cai_aln_figs.py](scripts/so_cai_aln_figs.py) |
| SC-20261029-02 | [figs/SC-20261029-02_NHAP_DU_LIEU_P0/](figs/SC-20261029-02_NHAP_DU_LIEU_P0/) | kho_du_lieu | vẽ mới từ manifest: [so_cai_aln_figs.py](scripts/so_cai_aln_figs.py) |
| SC-20261029-01 | [figs/SC-20261029-01_CHUAN_HYDRO_7_LOP/](figs/SC-20261029-01_CHUAN_HYDRO_7_LOP/) | fig3_lop_hydro | LVL-RPT-036 |
| SC-20261030-02 | [figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/](figs/SC-20261030-02_RO_DU_LIEU_CUM_CHUNG_KHUNG/) | H1 · H2 · H3b · H4 (+ json) · H5 · H6 | `Main reports/figs/` (phiên LVL vẽ) = [ALN-REF-010](../../references/ALN-REF-010_20261030_CHAT_NHAM_LVL_CHIA_GOLD_RO_DU_LIEU.md) |
| SC-20261029-05 | [figs/SC-20261029-05_THUOC_DO_RPT005/](figs/SC-20261029-05_THUOC_DO_RPT005/) | lv_timeline · lv_per_video | [RPT-005 figs](../../reports/ALN-RPT-005_20261029_EXPERIMENT_SUMMARY_NEXT_STEPS/figs/) |
| SC-20261029-04 | [figs/SC-20261029-04_EXP010_NHOM_VET/](figs/SC-20261029-04_EXP010_NHOM_VET/) | s1 · s2 · s3 · s4 · s5 · s7 · s8 · vi_du_C2_040_00 · lv_cum_va_khoang | [EXP-010 figs](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/) |
| SC-20261029-03 | [figs/SC-20261029-03_EXP000_EDA0/](figs/SC-20261029-03_EXP000_EDA0/) | linevue_cum_theo_video · hydro_khung_moi_vet · co_soi | [EXP-000 figs](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/) |
| SC-20261028-01 | [figs/SC-20261028-01_KHOI_DONG_AUTOLINE/](figs/SC-20261028-01_KHOI_DONG_AUTOLINE/) | all.jpg | [source/20261009_james_slides/](../../source/20261009_james_slides/) |
Tệp ở gốc `figs/` (H1–H6 không có thư mục mục) là hình của sổ LVL cũ `Daily Reports.md` — giữ nguyên (bản dùng trong sổ này ở `SC-20261030-02_…`).

**Giai đoạn LVL** (Andy Tin #163). Mỗi ngày có một thư mục `figs/NK-<ngày>_<TÊN>/`; hình chép nguyên byte từ báo cáo gốc LVL (`D:\LineVue_Label\…`, chỉ đọc) hoặc AutoLine; chi tiết xem trong báo cáo gốc.
| Ngày | Thư mục | Hình gốc |
|---|---|---|
| tổng | [NK-TONG_QUAN_DU_AN](figs/NK-TONG_QUAN_DU_AN/) | vẽ mới: [hanh_trinh_du_an.py](scripts/hanh_trinh_du_an.py) |
| 29/10 | [NK-20261029_EDA_LINEVUE](figs/NK-20261029_EDA_LINEVUE/) | AutoLine EXP-000 `linevue_cum_theo_video.png` |
| 28/10 | [NK-20261028_CHUAN_HYDRO_7_LOP](figs/NK-20261028_CHUAN_HYDRO_7_LOP/) | LVL-RPT-036 `fig3_lop_hydro.png` |
| 27/10 | [NK-20261027_NHAP_CHUA_TOT](figs/NK-20261027_NHAP_CHUA_TOT/) | LVL-RPT-034 `fig2_p_r_theo_k.png` |
| 26/10 | [NK-20261026_RECALL_THEO_K](figs/NK-20261026_RECALL_THEO_K/) | LVL-RPT-032 `fig6_recall_theo_k.png` |
| 25/10 | [NK-20261025_RFDETR_O_DAI_CAP](figs/NK-20261025_RFDETR_O_DAI_CAP/) | LVL-RPT-032 `fig5_rfdetr_2x2.png` |
| 24/10 | [NK-20261024_GT3_NHAP_TIM_1_PHAN_4](figs/NK-20261024_GT3_NHAP_TIM_1_PHAN_4/) | LVL-RPT-030 `fig1_gt3_precision_recall.png` |
| 23/10 | [NK-20261023_DOI_THUOC_DOI_F1](figs/NK-20261023_DOI_THUOC_DOI_F1/) | LVL-EXP-048 `f1_rulers.png` |
| 22/10 | [NK-20261022_CAN_THUOC_DOC_LAP](figs/NK-20261022_CAN_THUOC_DOC_LAP/) | LVL-RPT-022 slide 13 |
| 21/10 | [NK-20261021_DUNG_QWEN](figs/NK-20261021_DUNG_QWEN/) | LVL-RPT-022 slide 10 |
| 20/10 | [NK-20261020_PHASE1B_KHONG_DAT](figs/NK-20261020_PHASE1B_KHONG_DAT/) | LVL-EXP-040 `e40_cold_prf.png` |
| 19/10 | [NK-20261019_GPT_LINEVUE](figs/NK-20261019_GPT_LINEVUE/) | LVL-RPT-022 slide 8 |
| 18/10 | [NK-20261018_DINOV2_PATCHCORE](figs/NK-20261018_DINOV2_PATCHCORE/) | LVL-EXP-031 `e31_results.png` |
| 17/10 | [NK-20261017_DUONG_HOC_STAGE2](figs/NK-20261017_DUONG_HOC_STAGE2/) | LVL-EXP-012 `fig1_curve_aggregate.png` |
| 12–16/10 | [NK-20261012_STAGE2_TRAIN_VS_ZEROSHOT](figs/NK-20261012_STAGE2_TRAIN_VS_ZEROSHOT/) | LVL-RPT-011 `fig7_trained_vs_zeroshot.png` |
| 11/10 | [NK-20261011_QWEN_VS_GPT](figs/NK-20261011_QWEN_VS_GPT/) | LVL-EXP-001 `fig1_f1_models.png` |
| 10/10 | [NK-20261010_KHOI_TAO_PIPELINE](figs/NK-20261010_KHOI_TAO_PIPELINE/) | LVL-RPT-001 `pipeline_e2e.png` |
| 09/10 | [NK-20261009_DE_BAI](figs/NK-20261009_DE_BAI/) | `docs/records/source/20261009_james_slides/all.jpg` |
