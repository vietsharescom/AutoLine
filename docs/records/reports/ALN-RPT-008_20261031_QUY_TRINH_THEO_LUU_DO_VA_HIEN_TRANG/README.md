# ALN-RPT-008 — Quy trình quản lý theo lưu đồ James + hiện trạng từng bước + việc tiếp (31/10/2026)
ID: ALN-RPT-008 | Version: v1.4 | Status: DONE | Date: 2026-11-17
Truy vết: SRS-P1-003 · QĐ 54 · AIMS §14.0 (L1–L8)
> **[QĐ 381 — 2026-11-18] VÒNG ĐỜI PILOT → BUILD → OPERATE → IMPROVE → RELEASE** ([nguồn](../../source/20261118_andy_aln_qd381_vong_doi_phat_trien.md)): quy tắc [AIMS §15](../../../iso/AIMS_MANUAL.md) · trạng thái từng thành phần `configs/lifecycle.yaml` · **Stage 1 = OPERATE** (lô theo AIMS §15.4, đo kèm) · luật "là lỗi" 3 vùng = IMPROVE · SAD v1.6b §4c · SRS-NFR-008. Không đổi kiến trúc / thuật toán.
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Căn cứ: Andy phiên 2026-10-31, hàng đợi #260–#268 — nguyên văn tin cuối: *"tổng hợp vào báo cáo 1. iso về quy trình mới sau này sẽ làm tem plate 2. cập nhật bảng kế hoạch mới html 3. các việc đã làm và việc cẩn làm tiếp có gì chỉnh sửa. việc gì có thể làm ngay bây gì. và ghi vào quy định hệ thồng từ đây bắt buộc phải bám theo html và cập nhật báo cáo làm thực thiện theo đúng . NOte. xem lại lưu đồ gốc của jame đánh số ô thứ tự từng mục vào lưu đồ."* · [QĐ 54](../../source/20261031_andy_aln_qd54_quan_ly_theo_luu_do_pipeline.md)

**Cách dùng báo cáo này:** số trạng thái chụp ngày 31/10. Trạng thái **sống** luôn ở `docs/records/Andy_Note/Main reports/pipeline.html` (máy sinh từ hồ sơ). Báo cáo này cập nhật khi đổi bước hoặc cuối phiên (AIMS §14.0 L8 (c)).

> **[QĐ 319–324, 2026-11-15] Lưu đồ quản lý đổi:** quy trình kỹ thuật hiện hành = [lưu đồ kiến trúc đích v1.4](../../Andy_Note/KIEN_TRUC_DICH_QD319.png) (53 ô + 02a / 02b / 28a / 35a / K0, mã ô James [J1-n] / [J2-n]) · [SOFTWARE_ARCHITECTURE v1.5](../../../iso/SOFTWARE_ARCHITECTURE.md) · [SRS v3.9](../../../iso/SRS.md) nhóm KT. 12 bước dưới (J01–J21) giữ làm khung quản lý `pipeline.html`; tên bước 6–10 đã đổi theo kiến trúc đích (`configs/pipeline_map.yaml`). Ánh xạ đủ 53 ô ↔ 12 bước: **chưa làm**. Rà chéo: [ALN-RPT-047](../ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md).

## 1. Tóm tắt
- **Quy trình mới:** quản lý theo **lưu đồ gốc James**, không theo đợt viết code. 21 ô trên 3 slide được đánh số **J01–J21**; 12 bước của dự án (0–11) gắn vào các ô đó; mỗi bước có FID (viết · duyệt · code · nghiệm thu) + EXP (chạy · kết quả) + cổng sang bước kế. Chuẩn căn cứ: ISO/IEC 5338, ISO/IEC/IEEE 29148, CRISP-ML(Q) ([ALN-REF-012](../../references/ALN-REF-012_20261031_QUY_TRINH_PIPELINE_TEMPLATE.md)).
- **Bắt buộc từ nay (AIMS §14.0 L8):** mọi việc phải thuộc một bước trên `pipeline.html`; làm xong cập nhật ô ĐANG LÀM + sinh lại trang; đổi bước / cuối phiên cập nhật báo cáo này.
- **Hiện trạng:** bước 0–1 XONG · bước 2–6, 8 một phần · bước 7, 9–11 chưa. **Đang làm bước 2 (J01 Define class)**: code FID-007 xong hôm nay, còn T8 CVAT + T11 pilot (Andy) + FID-014 (chờ Andy cho viết).
- **Không FID nào phải viết lại.** 2 lỗi code đã biết chưa vá (bước 5) · 7 chỗ hồ sơ lệch cần sửa chữ · 1 chồng lấn cần canh.

## 2. Quy trình ISO mới (sẽ làm khuôn cho dự án sau)
| Tầng | AutoLine | Ở đâu |
|---|---|---|
| Lưu đồ nguồn | 3 slide James, ô J01–J21 | `docs/records/source/20261009_james_slides/` · `configs/pipeline_map.yaml` mục `james_luu_do` |
| Giai đoạn | P0 chuẩn bị · P1 cold start · P2 Stage 1 · P3 Stage 2 · P4 bàn giao | `pipeline_map.yaml` `phases` |
| Epic = đoạn liền của lưu đồ | E0 nền · E1 bước 0–1 · E2 bước 2 · E3 bước 3–4 · E4 bước 5 · E5 bước 6–8 · E6 bước 9 · E7 bước 10 · E8 bước 11 | `epics` + backlog ALN-001…010 |
| Bước | 12 bước 0–11, có tên ngắn, làn, cổng | `quy_trinh` (một nguồn thứ tự; backlog `thu_tu_chuan` phải trùng — test) |
| FID / code / EXP | ô tính máy: viết · duyệt · code x/y · nghiệm thu · chạy · ĐẠT | `scripts/progress.py` đọc README + dòng "Làm ở:" |
| Đang làm | bước · mã · còn thiếu · sẽ làm | `dang_lam` |

**Tám luật (AIMS §14.0):** L1 lưu đồ là gốc · L2 mỗi bước đủ ô · L3 một FID một bước (mẫu FID / EXP có ô "Bước pipeline") · L4 code phải nối vào chỗ chạy · L5 EXP là cổng, tiêu chí chốt trước · L6 xong bước mới sang bước kế (song song chỉ khi chờ người) · L7 một bảng máy sinh · **L8 bắt buộc bám `pipeline.html` + cập nhật báo cáo này**.

**Làm khuôn cho dự án sau:** bài mẫu [ALN-REF-012](../../references/ALN-REF-012_20261031_QUY_TRINH_PIPELINE_TEMPLATE.md) (có YAML mẫu + checklist mở dự án). Chép vào khuôn chung `D:\ISO\ISO_lean_template` (cùng `progress.py` mới + mục `quy_trinh` / `james_luu_do` / `dang_lam`) là ghi ra ngoài `D:\AutoLine` → **chờ Andy cho phép**.

## 3. Lưu đồ gốc James đánh số (J01–J21) → bước của dự án
| Ô | Slide | Chữ trên slide (nguyên văn) | Bước dự án |
|---|---|---|---|
| J01 | 1 | 1 · Define class — Type, anchors, prompts | **2** |
| J02 | 1 | 2 · Build gold set — People label a small set; it is never trained on | **5** |
| J03 | 1 | 3 · VLM finds items — Boxes or points. Qwen locally; GPT only if data is public | **6** |
| J04 | 1 | 4 · SAM 3 makes masks — Box prompt → mask → OBB | **7** |
| J05 | 1 | 5 · Good enough? — Score the drafts on the gold set | **8** |
| J06 | 1 | YES · VLM + SAM 3 draft — In Stage 1: people check and adjust | **8** |
| J07 | 1 | NO · People label — Stage 1 starts from scratch in CVAT | **8** |
| J08 | 1 | Go to labeling loop — Stage 1, next slide | **8** |
| J09 | 2 | Next batch — Of client images | **9** |
| J10 | 2 | VLM finds items — Qwen local; GPT if public | **9** |
| J11 | 2 | SAM 3 masks — Box → mask → OBB | **9** |
| J12 | 2 | People verify — Fix drafts in CVAT; labels saved | **9** |
| J13 | 2 | Enough labels to train? — NO → next batch, repeat Stage 1 | **9** |
| J14 | 2 | Train model v1 — On all verified labels | **10** |
| J15 | 2 | Model drafts — Pre-label model: boxes and masks | **10** |
| J16 | 2 | People verify — Fix drafts in CVAT, labels saved | **10** |
| J17 | 2 | Retrain due? — N new labels since last train; NO → next batch, repeat Stage 2 | **10** |
| J18 | 2 | YES · Retrain — Kept if better on the gold set | **10** |
| J19 | 3 | 1 · LineVue GPT Test — LineVue data, ~50 images, visual inspection | **6** (EXP-014) |
| J20 | 3 | 2 · Open Source Models — Qwen family, benchmark local, compare box accuracy | **6** (EXP-003) |
| J21 | 3 | 3 · Pipeline Build — single-user pipeline, auto-labeling loop, base infrastructure | **11** |

**Bước THÊM (không có ô James, có nguồn):** 0 kho dữ liệu (AIMS §13.2) · 1 EDA (CT-013) · 3 chuẩn hoá ảnh (QĐ 32, 33, 36, 41, 53) · 4 thu gọn khung LineVue (SRS-DATA-005). Máy kiểm: mỗi ô J phải gắn ≥ 1 bước (`progress.py --check`).

## 4. Bảng kế hoạch mới (`pipeline.html`) có gì
1. **Lưu đồ dự án** — 5 làn (chuẩn bị · cold start · Stage 1 · Stage 2 · bàn giao), mỗi ô = một bước, ghi ô J hoặc THÊM, màu xanh / vàng / đỏ, viền đứt = bước thêm, viền đậm = đang làm.
2. **Lưu đồ gốc James J01–J21** — từng ô gốc, ghi "→ bước N" và màu theo trạng thái bước.
3. **Ô ĐANG LÀM** — bước · mã · còn thiếu · sẽ làm.
4. **Bảng từng bước** — James · trạng thái · cổng sang bước kế · FID (viết · duyệt · code x/y · nghiệm thu) · EXP (chạy · kết quả) · việc backlog.
5. Phía dưới: backlog (việc tiếp, epic, toàn bộ việc) + chi tiết cũ (giữ để tra; đề nghị bỏ — §6.3).

## 5. Việc đã làm — theo bước (V0, rà tệp thật 31/10)
| Bước | Ô J | FID | Code | EXP | Đúng / sai / lệch |
|---|---|---|---|---|---|
| 0 Kho dữ liệu | THÊM | — | `data_table.py` | — | XONG |
| 1 EDA | THÊM | — | — | 000 ĐẠT · 010 ĐẠT | XONG |
| 2 Define class | J01 | **007 v1.4 APPROVED (QĐ 64) · 014 v1.2 APPROVED (QĐ 65)** (cập nhật 01/11 phiên 9) | 007: 4/4 (chưa kiểm 13 mã D1b — ALN-043) · 014: 0/10 (ALN-056) | — | Chuẩn nhận diện lớp chưa có → ALN-126 (QĐ 63) |
| 3 Chuẩn hoá ảnh | THÊM | 003 APPROVED | **2/2** (`normalize.py`, 44 test, `a11fa74`); toàn Hydro **4.798 / 4.798 PASS** (`data/derived/cableinspect_ad_nen_v1_xam128`, 5,45 GB) — chưa báo cáo T1–T9 (ALN-036) | 013 KHÔNG ĐẠT · 015 DRAFT | FID-003 còn ghi LineVue "đợt sau" ↔ QĐ 53 |
| 4 Thu gọn khung | THÊM | chưa viết | — | 011 KHÔNG ĐẠT · 001 chưa viết | Chờ bước 3 |
| 5 Gold set | J02 | 000 · 001 (v1.2 DONE, v1.3 chờ) · 002 chưa viết · 006 · 013 | 000 2/2 · 001 có · 006 2/8 · 013 có, **0 chỗ gọi** | 012 KHÔNG ĐẠT | **Lỗi code đã biết:** `leak_guard` H1–H3, `write_manifest` không nguyên tử (vá ở ALN-042). FID-000 ghi sai đường dẫn `score/` |
| 6 VLM | J03 J19 J20 | 014 · 008 chưa viết · 013 | — | 003 chưa xong (4B lỗi nạp) · 014 chưa viết | FID-013 hẹn nối VLM "đợt C / FID-008" ↔ EXP-015 nối trước |
| 7 SAM 3 → OBB | J04 | 008 chưa viết | — | — | — |
| 8 Good enough? | J05–J08 | 000 · 005 | 005 9/9, **chưa nối** | 004 · 009 chưa viết | ALN-115 nhánh NO, ALN-116 cổng tạm, ALN-059 chấm mask: chờ Andy |
| 9 Stage 1 | J09–J13 | 009 · 010 chưa viết | — | 005 · 006 | — |
| 10 Stage 2 | J14–J18 | 004 · 011 chưa viết | — | 002 · 007 | — |
| 11 Pipeline | J21 | 012 chưa viết | — | 008 | — |

**Hồ sơ lệch khác:** kiến trúc T1 còn "holdout tách" (QĐ 15) ↔ QĐ 25 · `CLAUDE.md` còn `other` ↔ QĐ 18 (cả hai: ALN-118) · AIMS v2.13–v2.15 chờ Andy xác nhận.
**Chồng lấn cần canh:** FID-006 `project.py` "khớp autoline.project.yaml, FID-007" → phải **gọi** `classes.load()`, không viết lại phần kiểm bộ lớp.
**Bài học:** trước đây làm theo thứ tự đường găng (QĐ 24) + lệnh từng việc, nên bước 2 bị bỏ qua; ALN-043 (code FID-007) bị khoá vòng sau ALN-041 nên không hiện "sẵn sàng" — đã gỡ (#266).

## 6. Việc tiếp — theo thứ tự bước
> **[v1.4 — 2026-11-17] KẾ HOẠCH HIỆN HÀNH = [TASK v0.2 §8](../ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) — giai đoạn 1 CHỈ LINEVUE (QĐ 374), mã việc duy nhất = T (QĐ 373).** Thứ tự: **P1** T50 khảo sát lớp LineVue → T51 định nghĩa lớp (dọn lẫn Hydro) → T09 chuẩn đo v1.0 (kiểm theo video) · **P2** T52 Stage 0 lượt 3 · T37 / T16 đo công · **P3** T35 → T36 Gold `_14` thử (hoãn, Andy mở) · **P4** T53 Stage 1 ≥ 3 lô · T21 · **P5** T45 video mới → T27 nghiệm thu 2 cổng → T38 bàn giao. Hydro · cáp khác · lớp hiếm = giai đoạn 2. Mọi khối dưới (CONS-028 F28, `_09` / `_14` niêm phong) = **lịch sử**.
> **[v1.1 — 2026-11-01] KẾ HOẠCH HIỆN HÀNH = [ALN-CONS-028 v1.1 FINAL](../../BO_CHOT/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md) (QĐ 59), bảng F01–F32, thứ tự F28.** Phần 6.1–6.2 dưới là bản 31/10 (lịch sử). Thay đổi lớn: khách mới không vẽ lại / không vẽ gold (QĐ 57); model nền Hydro train sớm làm nguồn nháp; thu gọn khung không chặn.
> | Đợt | Việc (mã backlog) | Ai |
> |---|---|---|
> | **0** | code FID-003 Hydro (ALN-036) → FID-011 + EXP-004 model nền 5-fold + checkpoint toàn Hydro (ALN-082, ALN-051) ∥ FID-014 v0.2 G5 + code + N1 M2 vs M1 (ALN-055, ALN-056, ALN-119) ∥ benchmark vẽ tay ~10 ảnh D-B (ALN-031) ∥ pilot T11 kiểm đề xuất (ALN-044) | Claude · Andy |
> | **1** | N2 GPT tìm vùng Hydro + N8 open-vocab (ALN-120) ∥ EXP-015 dải cáp 3 tầng (ALN-038) → **khoá pipeline v0** (ALN-121) | Claude · Andy duyệt |
> | **2** | lô sửa đầu LineVue → cổng tạm F26 (giờ R, cận trên KTC < −0,20 + `human_added`, `uncertain`) (ALN-071) | Andy kiểm · Claude đo |
> | **3** | nghiệm thu vận hành `_09`: premarks → B0–B4 độc lập → duyệt cấu hình chọn (ALN-030, ALN-032) → bật chính thức → retrain chỉ khi đạt F32 | Andy · Claude |
> | Bàn giao | `_14` niêm phong, mở một lần (ALN-091) | — |
> FID bản mới theo mục H CONS-028: FID-007 v1.3 (ALN-123) · FID-003 v1.3 (ALN-124) · FID-000 v0.7 (ALN-122) · hồ sơ (ALN-125).
### 6.0 Việc phát sinh — phiên 60 (2026-11-17)
- Cuối phiên: QĐ 375 (§8 APPROVED) · QĐ 376 (lớp LineVue v1) · T50 ✅ (RPT-051) · T09 ✅ = QĐ 372 (RPT-052 trùng RPT-049) · T51 viết xong chờ Andy · **T52 = EXP-141 README DRAFT** (ALN-353) · CA-054.
- QĐ 373 (một hệ mã T + Gantt máy sinh) · QĐ 374 (Phương án 2 — chỉ LineVue giai đoạn 1; lớp theo khảo sát LineVue) · FID-022 v0.1 DRAFT · TASK v0.2 §8 kế hoạch đến nghiệm thu (T50–T53 mới) · T35 Gold `_14` hoãn · ALN-350 phần Hydro → giai đoạn 2 · truy: SC-20261117-14 / 15 · RPT-038 T56–T58.

### 6.0 Việc phát sinh — phiên 44 (2026-11-13)
- Cuối phiên: QĐ 269–274 · EXP-102 DONE · EXP-104 / 108 / 106 / 109 KHÔNG ĐẠT · CA-048 (thước box vẽ tay chưa chuẩn) · CONS-066 (B + D 3 / 3; kiểm REF-018 V2) → ALN-298 chờ Andy quyết D1–D9.
- QĐ 268: duyệt hướng "B3 + sửa theo bằng chứng" · nháp Stage 1 lô 2+ = Hạng 1 (B3 chỉ RF, IoU, GPT tắt) — cấu hình + code + test + bộ FINAL (ALN-268 Done, SC-20261113-16) · QĐ 269 → EXP-102 DONE: vết mất do top-7 57–64 % + gate cả ảnh 13–28 %, NMS / U2 / dải cáp 0, RF thô phủ 95–97 % (SC-20261113-17) → W5 sửa top-7 + gate.

### 6.0 Việc phát sinh — phiên 43 (2026-11-13)
- QĐ 265 / 266 tiêu chí mức L1 (EXP-097 scratch gợi lớp ĐẠT · EXP-099 SAM mask nháp 4 lớp mảng ĐẠT) · EXP-100 Mask2Former KHÔNG ĐẠT (QĐ 267) · tư vấn CONS-065 (3 / 3 nguồn: quay về pipeline sau B3) · kế hoạch ALN-RPT-045 (W1 truy vết mất vết B3 trước) · EXP-101 Gabor DRAFT — chờ Andy duyệt hướng + KH-1.

### 6.0 Việc phát sinh — phiên 42 (2026-11-13)
- EXP-097 (chữ ký 7 lớp theo cáp) KHÔNG ĐẠT · EXP-098 (luật scratch thước box LineVue) KHÔNG ĐẠT · EXP-099 (SAM 3 mask từ box) MỘT PHẦN (QĐ 263 / 264) · ALN-282 RF nháp + trang review LineVue chờ Andy · ALN-283 đề xuất ghép Hydro + LineVue.

### 6.0 Việc phát sinh — phiên 37 (2026-11-12)
- EXP-082…093 (QĐ 240–251): Hạng 1 B3 chỉ RF tốt nhất (Q4 F1 0,32 · thao tác 2,59 / ảnh) · chờ QĐ đổi stage1_nhap.yaml + nghiệm thu E3 · Claude nhìn / duyệt box dừng. Báo cáo RPT-039…041.

### 6.0 Việc phát sinh — phiên 36 (2026-11-11)
- Bước 8 (ô 5 "Good enough?"): **QĐ 238** dừng luật pixel lọc box · **EXP-080** v0.1 DRAFT nghiệm thu B0 trên gold E3 (ALN-030, chờ Andy duyệt §5 mới) · **QĐ 239 / EXP-081** áp bảng đặc tính vào B0 (2 cờ P 0,97 pilot; P / R / F1 box chưa đổi) · **CA-044** · việc kế **ALN-252** luật gộp mới (GPT ∪ RF là nguyên nhân P thấp) · ALN-253…256 ([ALN-RPT-038 §6](../ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md)).

### 6.0 Việc phát sinh — phiên 24 (2026-11-06)
- Bước 5 (ô 5, `_09` nghiệm thu một lần): **QĐ 154 / 155** FID-002 v0.6 APPROVED — LineVue chia theo trọn video (khoá) · thước nghiệm thu E3 + Q4 + Andy chấm điểm 10 ảnh `_09` (23 điểm, khoá) · CA-034 (QĐ 153 mục 3 Claude tự thêm) đóng · **ALN-030** Waiting Andy: "chạy" / "bỏ" lượt máy trên `_09`.

### 6.0 Việc phát sinh — phiên 22 (2026-11-04 → 05)
- Bước 8: **ALN-EXP-029 DONE** — gán lớp INCONCLUSIVE (lỗi trong cặp crushed ↔ long scratch) → ALN-181 (Stage 1 điền lớp tạm) · ALN-182 (chạy lại sau ALN-176).
- Bước 7 (ô James SAM 3 → OBB): **QĐ 140** ALN-RPT-022 APPROVED → **FID-008** v0.2 DRAFT (ALN-180) · EXP-030 v0.3 không chạy → v0.4 thăm dò · ALN-178 (U3) / ALN-179 (vùng bất thường) / ALN-183 (James câu A / B).

### 6.0 Việc phát sinh — phiên 19 (tiếp, 2026-11-04)
- EXP-027 DONE (cổng ô 5 YES có giới hạn) · CONS-043 / 044 (GPT + Copilot 3 vòng) · **QĐ 119** tự động gán nhãn cao nhất · CA-029 · bộ FINAL CONS-040 v1.3 / RPT-012 v1.1.
- Việc mới: ALN-165 (vẽ lại lưu đồ cho khách) · ALN-166 / EXP-028 tô nền (hoãn) · ALN-167 / EXP-029 v0.3 · ALN-168 / EXP-030 v0.2 · ALN-169 / EXP-032 · ALN-170 / EXP-031 (Kinectrics) · FID-009 v0.1 · FID-000 §3.15 · FID-014 §3.13 — DRAFT chờ duyệt.

### 6.0 Việc phát sinh — phiên 19 (2026-11-03)
| Mã | Nội dung | Vì sao (lời Andy / QĐ) | Truy ở đâu | Trạng thái |
|---|---|---|---|---|
| ALN-163 | Khoá gold E3 theo toàn cụm khung ở mọi pipeline (guard trước mọi train, canary 20 ảnh E3 thật, giới hạn `CUNG_VIDEO_KHAC_KHUNG`, hồi tố EXP-021 … 026) | **QĐ 114 / 115** · Andy #916–#927 | [FID-013 v1.2](../../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) §3.3b · [RPT-018](../ALN-RPT-018_20261103_NGHIEM_THU_KHOA_GOLD_E3/README.md) | Done |
| CA-027 | E3-02 / E3-07 cùng cụm khung với pilot P19 / P17 (chọn E3 gom cụm trên kho đã bớt) → P17 / P19 loại khỏi train | Andy #920 "khoá theo cụm frame … kiểm luôn 20 ảnh E3 thật" | PROJECT_STATUS CA · sổ cái SC-37 | MỞ |
| CA-028 | Bảng dataset không có bộ nhãn mới → thêm `bo_nhan` + mục "Kiểm rò theo cụm khung" + `--check` bắt biến động bộ nhãn | Andy #923 "hệ thống iso không work?" | [data/DATASET_TABLE.md](../../../../data/DATASET_TABLE.md) · sổ cái SC-38 / 39 | Đã sửa, chờ Andy đóng |

### 6.0 Việc phát sinh — phiên 17 (2026-11-03)
| Mã | Nội dung | Vì sao (lời Andy / QĐ) | Truy ở đâu | Trạng thái |
|---|---|---|---|---|
| ALN-132 / 142 | Khép bước 6 (E1), không làm prompt v2.4 | **QĐ 99** · Andy #800–#801 | [RPT-013](../ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md) | Done |
| ALN-135 | Danh sách E2 / E3 + script bấm giờ | Gate 2 · Andy #802 | `scripts/chon_e2_e3.py` · `scripts/bam_gio.py` | Waiting Andy |
| ALN-139 | Gate 3 RF-DETR Hydro chạy thẳng LineVue — KHÔNG TÍN HIỆU | **QĐ 101** · Andy #831–#832 | [EXP-020](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/README.md) | Done |
| ALN-144–151 | Thước E2 / E3 · spaced → detector · đốm đen · luật đo · metadata sợi · AnomalyCLIP · Hydro ô dải | QĐ 100 · RPT-014 §9 · Andy #814 / #839 | `configs/backlog.yaml` | Waiting Andy |
| ALN-147 | Thử nghiệm A — RF-DETR ô dải học nhãn chuẩn Hydro: CÓ TÍN HIỆU HỌC | **QĐ 102 / 103** · Andy #838–#849 | [EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) | Done |
| ALN-152 | Áp dụng RF-DETR ô dải: đường học ~50 / 100 / 170 ảnh, nháp song song GPT từ ~50 ảnh | **QĐ 104** · Andy #846 | [RPT-015](../ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md) | To Do (chờ nhãn) |

### 6.0 Việc phát sinh — phiên 15 (2026-11-02)
| Mã | Nội dung | Vì sao (lời Andy / QĐ) | Truy ở đâu | Trạng thái |
|---|---|---|---|---|
| ALN-138 | Phiếu tư vấn lưu đồ + dữ liệu → tổng hợp CONS-040 | Andy #709–#718 | [CONS-040](../../BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) | **Done** — v1.0 APPROVED (QĐ 93) |
| — | Khoá nhãn + số LineVue v1.5 của LVL | **QĐ 92** · Andy #719 / #720 | `configs/cam_dung.yaml` | Done |
| — | Bộ chốt BO_CHOT + cập nhật ISO + máy nhắc | **QĐ 93** · Andy #724–#727 | [BO_CHOT/README.md](../../BO_CHOT/README.md) | Done |
| ALN-139 / 140 / 141 | RF-DETR Hydro diagnostic (Gate 3) · licence Hydro (X7) · FID-011 Stage 2 | CONS-040 X3 / X7 / A6–A12 | `configs/backlog.yaml` | To Do / Waiting Andy |

### 6.0 Việc phát sinh — phiên 11 (2026-11-01)
| Mã | Nội dung | Vì sao (lời Andy / QĐ) | Truy ở đâu | Trạng thái |
|---|---|---|---|---|
| ALN-043 | `classes.py` D1b: 4 loại × 14 mã đóng, `uncertainty_source`, `target_anh`, `de_xuat_may` / `chot_nguoi` | FID-007 v1.4 (QĐ 64) · Andy #497 | [classes.py](../../../../src/autoline/classes.py) · `tests/test_classes.py` · `5f2e45c` | code xong; còn T8 CVAT thật (Andy), T10 / T11 (ALN-044) |
| ALN-119 | README N1 = ALN-EXP-017: M2 vs M1 trên 236 đơn vị Hydro, bảng F07 nguyên văn · code `n1.py` + 22 test · thử khô 10 / 10 | CONS-028 F29 · Andy #499, #502, #503 · **QĐ 78, 79** | [ALN-EXP-017](../../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) | **DONE — FAIL** (QĐ 80 trần 11 USD; M1 0,579 vs M2 0,252, Δ −0,33 [−0,39; −0,26]) → G5 ra khỏi phân lớp chính, M1 gọi tên — chờ Andy áp vào FID-014 |
| ALN-130 | `.gitattributes` `-text` 9 tệp khoá sha; 2 đáp án T01 / T03 renormalize theo byte CRLF đã khoá | Andy #513 "ok làm ngay" | [.gitattributes](../../../../.gitattributes) | Done — 9 / 9 khớp |
| ALN-043 T8 | CVAT project 9 / task 48 — Andy vẽ → `cvat_t8.py kiem` (3 lần) → xoá project | FID-007 §4 T8 · Andy #513 | `scripts/cvat_t8.py` · `runs/ALN-043/t8/` | **ĐẠT** 7 / 7 (#523) |
| ALN-041 (QĐ 81) | FID-007 v1.5: T9 + T10 đạt · FID-014 v1.4: M1 gọi tên chính, G5 khám phá | Andy #524 | [FID-007](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · [FID-014](../../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) | còn T11 (ALN-044) + REF-015 (ALN-131) |
| ALN-044 (QĐ 83) | T11 pilot = vẽ mù trước (thay QĐ 57) trên CVAT local (`scripts/cvat_t11.py`, task 49); vòng 1 xong 25 / 25, khoá sha `1354d48b…`; trần GPT M1 3 USD | Andy #533–#555 | [FID-007 v1.6](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · [nguồn](../../source/20261102_andy_aln_qd83_t11_mu_truoc.md) | GPT M1 từ 2026-11-03 → Andy so + vẽ lại ~10 ảnh → biên bản T11a–d |
| ALN-044 · CONS-033 / 034 | GPT M1 pilot 1,07 USD (44 / 82 trùng) · tư vấn bộ lớp linh động 3 nguồn → bảng chốt B01–B14 | Andy #552–#569 | [CONS-034](../../consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) | chờ Andy duyệt B01–B14 → QĐ + CA → code đợt 1 → đóng T11 |
| ALN-041 (QĐ 84) · CA-020 | Duyệt B01–B18 bộ lớp linh động — SRS v3.5 · FID-007 v1.7 · CONS-034 v1.0 | Andy #589 | [CONS-034](../../consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) · [FID-007](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) | code đợt 1 (B12) → GPT pilot lại → đóng T11 |
| ALN-041 đợt 1 (QĐ 84) | `taxonomy.py` + gói `cable` + N1–N12 (848 test) · GPT M1 theo hồ sơ: vùng không lỗi bị gán lỗi 6 / 7 → 3 / 7 (≈ 1,11 USD) | Andy #591 | [CONS-034 §4.2](../../consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) | biên bản T11 → FID-007 DONE → đóng bước 2 |

### 6.0 Việc phát sinh — phiên 9 (2026-11-01) — mã · nội dung · vì sao · truy ở đâu · trạng thái
| Mã | Nội dung | Vì sao (lời Andy / QĐ) | Truy ở đâu | Trạng thái |
|---|---|---|---|---|
| **ALN-036** | Code chuẩn hoá ảnh Hydro FID-003 (4 vùng, tô nền, dòng dõi) + chạy toàn Hydro | CONS-028 F28 đợt 0 · Andy #381 "bắt tay vào làm", #384 "có cho chạy toàn Hydro" | `src/autoline/normalize.py` · `configs/transformations.yaml` · `tests/test_normalize.py` · `data/derived/cableinspect_ad_nen_v1_xam128/RUN_INFO.json` · commit `a11fa74` · CA-017 (làm trước bước 2, trái L6) | In Progress — 4.798 PASS; chờ báo cáo T1–T9 + audit T6 (144 ảnh số đo bất thường) |
| ALN-055 | Viết FID-014 v0.2 → v1.0 → v1.1 (G5 12 trường, M1 / M1b / M2, phụ lục tự đủ, `class_id` anchor, T13) | CONS-028 F05, F07–F14 · QĐ 60, 61 | [FID-014](../../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) · [CONS-029](../../consultations/ALN-CONS-029_20261101_CONSULTATION_REPORT_GPT_Y_KIEN_FID014.md) | Done |
| ALN-123 | FID-007 v1.3 → v1.4: D1b 4 loại bất định, 13 mã, `thieu_thong_tin`, `de_xuat_may` | CONS-028 F17 · GPT kiểm (CONS-030 P0) · QĐ 64 | [FID-007](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) §3, D1b · [CONS-030](../../consultations/ALN-CONS-030_20261101_CONSULTATION_REPORT_GPT_FID007_CHUAN_LOP.md) | Done |
| **ALN-126** (mới) | **Chuẩn lớp có bằng chứng**: (1) bảng phân tích khoảng trống 7 lớp × 21 cặp × mức S1 · (2) đo `HYDRO_DATA` trên 3.864 box chuyên gia Hydro · (3) trang ca khó — Andy viết luật 1 câu hoặc "không tách được → uncertain" · (4) bài kiểm mù, ngưỡng chốt trước · (5) card 7 lớp có nhãn nguồn từng dòng | GPT CONS-030 P0.1–P0.2 + giải pháp · Andy #396 "p0 vẫn chưa được định nghĩa đủ…" · **QĐ 62** không tìm chuyên gia · **QĐ 63** Andy quyết luật, nhãn chuyên gia Hydro kiểm, Claude đo / dựng / chấm | cách làm: [REF-014](../../references/ALN-REF-014_20261101_HUONG_DAN_CHUAN_LOP_CO_BANG_CHUNG.md) · vì sao: [CONS-030](../../consultations/ALN-CONS-030_20261101_CONSULTATION_REPORT_GPT_FID007_CHUAN_LOP.md) §4 · QĐ 62, 63 (`docs/records/source/`) · backlog ALN-126 · kết quả: **[ALN-EXP-016](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md)** (đo, bước 2 — README v0.2 sau GPT duyệt có điều kiện [CONS-031](../../consultations/ALN-CONS-031_20261101_CONSULTATION_REPORT_GPT_DUYET_EXP016.md), chờ Andy duyệt) + **[ALN-RPT-009](../ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md)** (bảng + ca khó + bài kiểm + card, bước 1, 3–5) — Andy #417 đồng ý | In Progress — chưa đo |
| **ALN-127** (mới) | FID-014 v1.2: 5 nhãn nguồn + engine dùng luật theo nhãn · `thieu_thong_tin` · 3 trường D1b | khớp FID-007 v1.4 (QĐ 64) + QĐ 63 · Andy #407 thứ tự ① · QĐ 65 | [FID-014](../../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) §3.1b, §3.6, T14 | Done |
| (QĐ 68) | RPT-009 v0.3 (cột tách, `H-nn`, bài kiểm mù nội bộ, card truy từng trường, nhật ký tiếp xúc) · REF-014 v1.2 (7 sửa) · `so_nhin.py` nhật ký tiếp xúc | GPT CONS-032 · Andy #426–#428 | [CONS-032](../../consultations/ALN-CONS-032_20261101_CONSULTATION_REPORT_GPT_KIEM_RPT009.md) · [RPT-009](../ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) | Done |
| (QĐ 67) | Chống hậu nghiệm hoá: EXP-016 v0.3 §2.1 · REF-014 luật 7 · RPT-009 §6–§7 · `scripts/so_nhin.py` (sổ đếm lượt nhìn fold Hydro) | GPT CONS-031 lượt 2 · Andy #423–#425 | [CONS-031](../../consultations/ALN-CONS-031_20261101_CONSULTATION_REPORT_GPT_DUYET_EXP016.md) · `docs/records/SO_NHIN_FOLD.jsonl` | Done |
| ALN-056 | Code FID-014 (`declare.py`, `g5.py`, YAML / schema, 3 chỗ `leak_guard`) | Andy #407 thứ tự ③ | FID-014 v1.2 §3, §4 | To Do — code được |
| ALN-043 | Code FID-007 v1.4: `classes.py` kiểm 13 mã + `de_xuat_may` | Andy #407 thứ tự ③ | FID-007 v1.4 D1b, canary (a)–(i) | In Progress — phần D1b chưa code |
| ALN-119 | README N1 (M2 vs M1) — dùng bài kiểm mù ALN-126 làm tập đo | CONS-028 F29 · Andy #407 thứ tự ⑤ | FID-014 · CONS-028 §2.10 | Blocked — sau ALN-056 + ALN-126 |
**Thứ tự bước 2 (Andy #407):** ① ALN-127 ✔ → ② ALN-126 bước 1 + 2 → ③ ALN-056 ∥ ALN-043 → ④ ALN-126 bước 3–5 (Andy) → ⑤ ALN-119.
**Sai sót phiên:** CA-017 (nhảy sang bước 3 khi bước 2 còn việc của Claude) · RPT-008 không cập nhật từ #374 tới #410 (trái L8 (c)) — sửa ở v1.2 này.

### 6.1 Claude làm ngay được (không chờ Andy) — bản 31/10 (lịch sử)
| # | Bước | Việc | Mã |
|---|---|---|---|
| 1 | 2 | T12b: ghi `taxonomy_version` + hash manifest vào `RUN_INFO` mọi lượt (`run_exp.py` gọi `classes.version_info`) — test đỏ trước | ALN-043 |
| 2 | 2 | Soạn script T8 round-trip CVAT (sinh nhãn từ `classes.cvat_labels` → tạo project → Andy vẽ 1 box mỗi lớp → export → `check_export` + so lớp / mức) — Andy chạy | ALN-043 |
| 3 | 2 | Chuẩn bị bảng rà pilot (phân loại bất đồng theo nguyên nhân, FID-007 §3.7) để rà ngay khi Andy vẽ xong | ALN-044 |

### 6.2 Cần Andy (theo thứ tự bước)
| Bước | Việc | Mã |
|---|---|---|
| 2 | **Pilot vẽ 25 ảnh LineVue** (T11) → vòng 2 sau ≥ 1 ngày | ALN-044 |
| 2 | Chạy round-trip CVAT (T8) bằng script ở 6.1 #2 | ALN-043 |
| 2 | **Q6: cho viết FID-014** (anchor, prompt — J01) | ALN-055 |
| 3 | Duyệt README EXP-015 (dải cáp LineVue) | ALN-038 |
| 5 | Duyệt FID-001 v1.3 · FID-005 §6 câu 15–25 | ALN-025, 040 |
| 6 | Quyết sửa / bỏ Qwen 4B (EXP-003) · cho gửi ảnh LineVue lên GPT (J19, EXP-014) | ALN-050, 057 |
| 8 | ALN-115 nhánh NO · ALN-116 cổng tạm · ALN-059 chấm mask | — |
| — | Xác nhận AIMS v2.13–v2.15 · commit | — |

### 6.3 Sửa hồ sơ (sửa chữ, không đổi cách làm đã duyệt) — chờ Andy "ok"
FID-003 thêm dòng QĐ 53 · FID-000 sửa đường dẫn `score.py` / `stats.py` · FID-007 dòng 81 · FID-013 + `guard_points.yaml`: EXP-015 là chỗ nối VLM đầu · kiến trúc T1 + `CLAUDE.md` `other` (ALN-118) · thêm dòng "Bước pipeline" vào 7 FID cũ (L3) · bỏ bảng "chi tiết cũ" khỏi `pipeline.html`.

### 6.4 Để sau theo thứ tự (làm được nhưng L6: xong bước trước)
Code FID-003 + EXP-015 (bước 3, sau duyệt) → FID thu gọn khung + EXP-001 (bước 4) → FID-002 + vá `leak_guard` H1–H3 + code FID-006 (bước 5) → FID-008 (bước 6–7).

## 7. Quy định bắt buộc (đã ghi vào hệ thống, 31/10)
| Nơi | Ghi gì |
|---|---|
| [AIMS §14.0](../../../iso/AIMS_MANUAL.md) L8 (v2.15) | Trước việc: phải thuộc một bước · sau việc: `dang_lam` + `progress.py` · đổi bước / cuối phiên: cập nhật RPT-008 · ô J01–J21 phải gắn bước |
| `CLAUDE.md` mục ĐỌC GÌ | con trỏ tới `pipeline.html` (kế hoạch bắt buộc bám) + RPT-008 |
| `.claude/commands/start.md` 5a | đầu phiên báo: bước · ô James · FID / EXP · còn thiếu · sẽ làm |
| `.claude/commands/end.md` 4a | cuối phiên: cập nhật `dang_lam` → sinh lại trang → cập nhật RPT-008 |
| `tests/test_progress.py` | đỏ khi: FID / EXP không thuộc bước · ô J chưa gắn bước · backlog `thu_tu_chuan` lệch `quy_trinh` · `pipeline.html` cũ |

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.4 | 2026-11-17 | QĐ 374 (Andy Tin #2214 — đồng bộ khi đổi SAD): §6 kế hoạch hiện hành = TASK v0.2 §8 (chỉ LineVue, mã T) · §6.0 phiên 60 |
| v1.2 | 2026-11-01 | Andy #410 "thường thì trong báo cáo có record lại tất cả task phát sinh … trace ở đâu" + #411 "ALN-126 truy ở đâu nói gì": §5 cập nhật bước 2, 3 · **§6.0 bảng việc phát sinh phiên 9** (mã · nội dung · vì sao · truy ở đâu · trạng thái) · ghi lỗi không cập nhật RPT-008 từ #374 |
| v1.1 | 2026-11-01 | Andy #374: §6 thêm kế hoạch hiện hành theo ALN-CONS-028 v1.1 FINAL (QĐ 59) — 4 đợt F28 + mã backlog; phần 31/10 giữ làm lịch sử |
| v1.0 | 2026-10-31 | Tạo (Andy hàng đợi #268): quy trình ISO mới · lưu đồ James J01–J21 → bước · bảng kế hoạch mới · hiện trạng theo bước + lỗi / lệch · việc tiếp · quy định bắt buộc L8 |
