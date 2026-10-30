# ALN-RPT-006 — Backlog chuẩn (kiểu Jira / WBS): một mã duy nhất cho mỗi việc + bảng nối mã cũ → mới
ID: ALN-RPT-006 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Truy vết: SRS-P1-003
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Căn cứ: Andy Tin #169 "rất khó trace mapping khi claude nói. làm theo chuẩn quản lý dự án thì thế nào" → Tin #170 "làm theo chuẩn" (chọn phương án A). **v1.0 DONE (Andy Tin #172 "làm đi"):** §5 đã làm — `configs/backlog.yaml` (nguồn duy nhất) + `scripts/backlog.py` + bảng backlog đầu `pipeline.html` + `tests/test_backlog.py` + AIMS v2.9 §6. Trạng thái sống xem ở `pipeline.html`; bảng §3 dưới đây là ảnh chụp lúc duyệt.

## 1. Vấn đề
Hiện một việc mang tới **7 hệ mã**: Phase `P1` · Epic `E2` · cổng (đánh số vị trí "6 / 9") · bước kế hoạch `F0 / A3 / N2` · thứ tự `n 1…14` · việc mở `CT- / PA-` · hàng đợi `#80 / Tin #151`. Ví dụ EXP-001 = "cổng 6 E2" = `N1` = "thứ tự 5", phụ thuộc FID-003 (E3) và CT-014 — không bảng nào nối các mã này. Jira / PMBOK WBS: **mỗi việc một mã, một chỗ, có cha, trạng thái, người làm, phụ thuộc, tiêu chí xong**.

## 2. Cấu trúc đề xuất (chuẩn Jira / WBS)
| Thành phần | Quy ước |
|---|---|
| **Mốc (Milestone / Fix version)** | giữ `P0…P4` (đã quen) — không phải việc, chỉ là nhóm thời gian |
| **Mã việc** | **`ALN-nnn` duy nhất**, một dãy số; Epic = `ALN-001…010`; việc con đánh số theo dải của epic (E2 → `ALN-02x`, E3 → `ALN-03x` …) để nhìn mã là biết epic. Không đổi mã khi đổi tên / đổi epic |
| **Loại** | Epic · Story (đặc tả FID → code + test) · Task (EXP, dữ liệu, hạ tầng) · Decision (việc Andy quyết, người làm = Andy) |
| **Trường bắt buộc** | Cha (Epic) · Tên · Trạng thái · Người · **Blocked by** (mã ALN) · **DoD** (tiêu chí xong, kiểm bằng code nếu được) · Tài liệu (FID / EXP / CONS / QĐ) · Mã cũ |
| **Trạng thái** | `Backlog` (làm sau, có điều kiện kích hoạt) · `To Do` · `In Progress` · `Waiting Andy` · `Blocked` · `Done` |
| **Tài liệu ≠ việc** | FID / EXP / CONS / RPT là **tài liệu gắn vào việc**, không phải mã việc. Truy vết một chiều: SRS → Epic → Story / Task → tài liệu → test |
| **Cổng** | bỏ đánh số cổng; **DoD của Epic = mọi việc con Done** (+ kiểm tự động trên từng việc) |
| **Hàng đợi / Tin #** | giữ để ghi lời Andy; mỗi dòng hàng đợi trỏ tới mã `ALN-nnn` nó tạo / sửa |
| **CT- / PA-** | thôi dùng mã mới; việc mở hiện có chuyển thành `ALN-nnn` (bảng §4) |

## 3. Backlog (trạng thái V0 30/10, đọc từ README / PROJECT_STATUS)
| Mã | Loại | Cha | Tên | Trạng thái | Người | Blocked by | DoD (tiêu chí xong) | Tài liệu | Mã cũ |
|---|---|---|---|---|---|---|---|---|---|
| **ALN-001** | Epic | P0 | Nền tảng + nhận bàn giao | **Done** | Claude | — | mọi việc con Done | — | E0 |
| ALN-011 | Task | ALN-001 | Nhận bàn giao LVL, commit đầu, kéo kế hoạch | Done | Claude | — | commit `0fd34f0` + `8fe18e7` | — | A1, PA-002, Y-04 |
| ALN-012 | Decision | ALN-001 | Duyệt SRS / AIMS / kiến trúc | Done | Andy | — | 3 tài liệu APPROVED | QĐ 16 | PA-001, cổng E0 1–3 |
| ALN-013 | Task | ALN-001 | Sổ cái duy nhất + trang tiến độ + luật cuối phiên | Done | Claude | — | check_docs kiểm sổ cái | AIMS §11d | S0 (phần sổ cái) |
| **ALN-002** | Epic | P0 | Kho dữ liệu + độc lập khỏi LVL | **Done** | Claude | — | mọi việc con Done | — | E1 |
| ALN-014 | Task | ALN-002 | Nhập dữ liệu bắt buộc (9 bộ, sha256) | Done | Claude | — | `data_sources.yaml` có ALN-DS-003 | ALN-DS-001…009 | A2, CT-006 |
| ALN-015 | Task | ALN-002 | Bảng kho tự cập nhật (.md + Excel) + test canary | Done | Claude | — | `test_bat_bien_dong` + `test_excel_cu_bi_bat` | AIMS §13.2 D5 | S0 (phần Excel) |
| ALN-016 | Task | ALN-002 | Không đường dẫn chạy sang dự án chỉ đọc (G7) | Done | Claude | — | `test_no_runtime_path_to_readonly_projects` | kiến trúc luật 4 | cổng E1 3 |
| **ALN-003** | Epic | P1 | Thước đo + gold (đường găng) | In Progress | Claude | — | mọi việc con Done | — | E2 |
| ALN-020 | Task | ALN-003 | EDA-0 Hydro + LineVue | Done | Claude | — | EXP-000 DONE | EXP-000 | cổng E2-1, CT-013 |
| ALN-021 | Task | ALN-003 | EDA theo nhóm vết | Done | Claude | — | EXP-010 DONE | EXP-010 | cổng E2-2 |
| ALN-022 | Story | ALN-003 | Thước đo — **đặc tả** (hợp đồng chỉ số) | Done | Claude → Andy | — | FID-000 APPROVED | FID-000 v0.4, QĐ 23 | cổng E2-3 (phần a) |
| ALN-023 | Story | ALN-003 | Thước đo — **code + test** (ghép, IoU, R@K, đơn vị, KTC, INCONCLUSIVE) | To Do | Claude | ALN-040 | module `score` + test canary xanh | FID-000 | cổng E2-3 (phần b), A3 |
| ALN-024 | Decision | ALN-003 | Chốt ngưỡng nghiệm thu (0,50 / 0,50 / 0,30 + δ đang TẠM) | Backlog | Andy + Claude | ALN-031, ALN-051, ALN-071 | FID-000 phiên bản mới, ngưỡng chốt | QĐ 23 | CT-020, cổng E2-3 (phần c) |
| ALN-025 | Story | ALN-003 | Chia gold Hydro | In Progress | Claude → Andy | ALN-026, ALN-027 | FID-001 DONE + test chia + 2 kiểm rò | FID-001 v0.1, CONS-009 | cổng E2-4, CT-024, F0, #80 / #81 |
| ALN-026 | Decision | ALN-025 | Tổng hợp tư vấn chia gold (lưu 3 nguyên văn → CONS-010) + xem lại QĐ 22 B2 + đề nghị a–f | **Waiting Andy** | Andy | — | CONS-010 DONE + QĐ mới về holdout | CONS-009, ALN-REF-010 | #82–#84, #88 |
| ALN-027 | Task | ALN-025 | Mô phỏng chia A / B / C × vùng đệm × seed (CPU) | **Waiting Andy** (duyệt README) | Claude | ALN-026 | EXP-012 DONE | EXP-012 (chưa viết) | đề xuất Tin #154 |
| ALN-028 | Task | ALN-003 | Khoá holdout Hydro (sha256) — *phụ thuộc kết quả ALN-026* | Blocked | Claude | ALN-025 | `holdout_hydro_lock.json` | QĐ 22 B2 | cổng E2-5 |
| ALN-029 | Task | ALN-003 | CVAT riêng AutoLine | Done | Andy | — | org AUTOLINE đăng nhập ĐẠT | QĐ 13 | CV, PA-010 |
| ALN-030 | Story | ALN-003 | Bộ kiểm LineVue (video holdout, cỡ mẫu KTC, vẽ 2 lượt, tập sạch xác nhận) | To Do | Claude → Andy | ALN-022, ALN-041 | FID-002 DONE | FID-002 (chưa viết) | cổng E2-7, QĐ 22 B3, CT-019 |
| ALN-031 | Task | ALN-003 | Andy vẽ lượt 1 (mù) → mốc giờ vẽ tay S1-007 | Blocked | Andy | ALN-030 | `moc_gio_ve_tay.json` | SRS-S1-007 | cổng E2-9, N2 |
| ALN-032 | Task | ALN-003 | Khoá holdout + bộ kiểm LineVue (sha256) | Blocked | Claude | ALN-031 | `holdout_linevue_lock.json` | — | cổng E2-8, N2 |
| **ALN-004** | Epic | P1 | Chuẩn hoá ảnh + thu gọn khung | To Do | Claude | — | mọi việc con Done | — | E3 |
| ALN-035 | Task | ALN-004 | Khung trùng nội dung LineVue | To Do (README APPROVED) | Claude + Andy | — | EXP-011 DONE | EXP-011 v0.2 | CT-023, thứ tự n1 |
| ALN-036 | Story | ALN-004 | Chuẩn hoá S1–S5 + dải xanh + thu gọn khung cách (d) | To Do | Claude | ALN-022 | FID-003 DONE | FID-003 (chưa viết) | CT-014, CT-007 |
| ALN-037 | Task | ALN-004 | Thu gọn khung LineVue (giảm công vẽ) — **chuyển từ E2 sang E3** | Blocked | Claude | ALN-035, ALN-036 | EXP-001 DONE (phủ 100 % clip, giảm ≥ 50 %) | EXP-001 (chưa viết) | cổng E2-6, N1, QĐ 22 B1 |
| **ALN-005** | Epic | P1 | Code nền + bộ lớp | To Do | Claude | — | mọi việc con Done | — | E4 |
| ALN-040 | Story | ALN-005 | Chép code đợt 3a (hình học / chấm điểm / manifest) + run_exp không ghi đè | To Do | Claude | — | FID-005 DONE | FID-005 | A3, CT-004, N7 |
| ALN-041 | Story | ALN-005 | Bộ lớp 7 lớp Hydro (chốt trước khi Andy vẽ) | To Do | Claude → Andy | — | FID-007 DONE | FID-007 | A4 (đặc tả), CA-067 |
| ALN-042 | Story | ALN-005 | Chép code đợt 3b (store / gold / split / split_audit) | Blocked | Claude | ALN-025, ALN-040 | FID-006 DONE | FID-006 | A3 |
| ALN-043 | Task | ALN-005 | `autoline.project.yaml` theo bộ lớp | Blocked | Claude | ALN-041 | tệp cấu hình + test | QĐ 2 / 7 / 9 | A4 (code) |
| **ALN-006** | Epic | P1 | Cold start / Stage 0 + lớp mới | To Do | Claude | — | mọi việc con Done | — | E5 |
| ALN-050 | Task | ALN-006 | Benchmark Qwen (giây / ảnh, VRAM) | To Do | Claude | — | EXP-003 DONE | EXP-003 | thứ tự n8 |
| ALN-051 | Task | ALN-006 | Lát mỏng: baseline A + zero-shot + model chỉ Hydro + cổng Good enough? | Blocked | Claude | ALN-032 (30–50 ảnh), ALN-042 | EXP-004 DONE | EXP-004, QĐ 22 B4 | A5 |
| ALN-052 | Task | ALN-006 | Lớp mới (giấu 1 lớp) | Blocked | Claude | ALN-051 | EXP-009 DONE | EXP-009 | A5 |
| ALN-053 | Story | ALN-006 | Stage 0 (VLM → SAM 3 → OBB) | Blocked | Claude | ALN-051 | FID-008 DONE | FID-008 | A5 |
| ALN-054 | Decision | ALN-006 | ACC-04: Andy đọc kết luận cổng + chất lượng nháp theo lớp | Blocked | Andy | ALN-051 | Andy xác nhận (ghi Tin #) | SRS ACC-04 | cổng E5 "tay" |
| **ALN-007** | Epic | P2 | Stage 1 — lô + CVAT | To Do | Claude | — | mọi việc con Done | — | E6 |
| ALN-060 | Story | ALN-007 | Stage 1 (lô + CVAT riêng) | Blocked | Claude | ALN-053 | FID-009 DONE | FID-009 | A5 |
| ALN-061 | Task | ALN-007 | Cả ảnh vs ô dải cáp | Blocked | Claude | ALN-053 | EXP-005 DONE | EXP-005 | — |
| ALN-062 | Task | ALN-007 | Lô 1 chạy thật, nhãn đã sửa lưu | Blocked | Claude + Andy | ALN-060 | `stage1_lo_001.json` | SRS-S1-001 | — |
| **ALN-008** | Epic | P2 | Phân xử nguồn nháp | To Do | Claude | — | mọi việc con Done | — | E7 |
| ALN-070 | Story | ALN-008 | Phân xử + mốc giờ | Blocked | Claude | ALN-031, ALN-053 | FID-010 DONE | FID-010 | N3 |
| ALN-071 | Task | ALN-008 | Vẽ tay / A / C (giờ −20 %, không giảm recall) | Blocked | Claude + Andy | ALN-070 | EXP-006 DONE | EXP-006 | N3 |
| **ALN-009** | Epic | P3 | Stage 2 + kho gộp + model nền | To Do | Claude | — | mọi việc con Done | — | E8 |
| ALN-080 | Story | ALN-009 | Kho gộp có phiên bản | Blocked | Claude | nhãn LineVue vẽ mới | FID-004 DONE | FID-004 | A6 |
| ALN-081 | Task | ALN-009 | Cỡ ảnh 48 vs 75 px | Blocked | Claude | model đã train | EXP-002 DONE | EXP-002 | A6 |
| ALN-082 | Story | ALN-009 | Stage 2 + model nền | Blocked | Claude | ALN-080 | FID-011 DONE | FID-011 | A6 |
| ALN-083 | Task | ALN-009 | Giữ / bỏ trên phần chấm k-fold | Blocked | Claude | ALN-082 | EXP-007 DONE | EXP-007 | A6 |
| ALN-084 | Task | ALN-009 | Test chặn gold vào train (split_audit) | Blocked | Claude | ALN-042 | `tests/test_split_audit.py` | SRS-CS-003 | cổng E8 |
| **ALN-010** | Epic | P4 | Pipeline + bàn giao + GitHub | To Do | Claude | — | mọi việc con Done | — | E9 |
| ALN-090 | Story | ALN-010 | Pipeline một lệnh | Blocked | Claude | ALN-009 | FID-012 DONE | FID-012 | A6 |
| ALN-091 | Task | ALN-010 | Holdout chạy một lần | Blocked | Claude | ALN-090 | EXP-008 DONE | EXP-008, ACC-05 | A6 |
| ALN-092 | Task | ALN-010 | GitHub private + `.gitattributes` | Backlog | Andy confirm | ALN-090 | push đầu (Andy confirm) | — | A7 |
| **Làm sau (Backlog — đã duyệt, có điều kiện kích hoạt)** | | | | | | | | | |
| ALN-100 | Task | ALN-009 | So F0 vs F2 bằng train trên Hydro | Backlog | Claude | ALN-082 | chỉ làm khi train đủ khung là vấn đề | CONS-005 | CT-016 |
| ALN-101 | Task | ALN-006 | Giữ 1 cáp làm test (mức tổng, không làm cổng) | Backlog | Claude | ALN-051 | báo số theo cáp | CONS-005 | CT-017 |
| ALN-102 | Task | ALN-003 | Xem lại vùng đệm ±15 khung | Backlog | Claude → Andy | ALN-027 | kết quả EXP-012 / lớp hiếm hụt box | Tin #118 | CT-018 |
| ALN-103 | Task | ALN-003 | README EXP-000 v1.1 trỏ EXP-010 + bảng Excel | Backlog | Claude | — | README v1.1 | EXP-000 | CT-022 |
| **Quyết định Andy đang mở** | | | | | | | | | |
| ALN-110 | Decision | ALN-001 | Xác nhận QĐ 21 (tiếng Anh cho báo cáo / hình) | Waiting Andy | Andy | — | QĐ ghi rõ | QĐ 21 | PA-013 |
| ALN-111 | Decision | ALN-006 | EXP "đường học" + "khách mới 50 ảnh" có làm không | Waiting Andy | Andy | — | có / không | — | CT-012 |
| ALN-112 | Decision | ALN-001 | Câu mở SRS (OPN-04…09) | Waiting Andy | Andy | — | đóng từng OPN | SRS §6 | PA-003 |
| ALN-113 | Decision | ALN-009 | Thu hẹp QĐ 165 dataset ngoài · tư vấn CONS-051 phần 3–6 | Waiting Andy | Andy | — | QĐ | — | PA-007, PA-008 |
| ALN-114 | Task | ALN-004 | Andy vẽ đủ khung 2–3 video (hậu kiểm thu gọn) | Waiting Andy | Andy | ALN-036 | 2–3 video vẽ đủ | CT-014 B6 | Y-24 |

## 4. Bảng nối mã cũ → mới (tra ngược)
| Mã cũ | → | Mã cũ | → | Mã cũ | → |
|---|---|---|---|---|---|
| E0…E9 | ALN-001…010 | A1 | ALN-011 | A2 | ALN-014 |
| S0 | ALN-013 + ALN-015 | CV | ALN-029 | F0 | ALN-022 / 025 / 030 / 036 / 041 |
| A3 | ALN-040 / 042 | A4 | ALN-041 / 043 | N1 | ALN-037 |
| N2 | ALN-028 / 031 / 032 | A5 | ALN-051…053 / 060 | N3 | ALN-070 / 071 |
| A6 | ALN-080…083 / 090 / 091 | A7 | ALN-092 | cổng E2-3 | ALN-022 + 023 + 024 |
| CT-012 | ALN-111 | CT-014 | ALN-036 (+ ALN-114) | CT-016 / 017 / 018 | ALN-100 / 101 / 102 |
| CT-019 | ALN-030 | CT-020 | ALN-024 | CT-022 / 023 / 024 | ALN-103 / 035 / 025 |
| PA-003 / 007 / 008 / 013 | ALN-112 / 113 / 113 / 110 | Y-24 | ALN-114 | hàng đợi #80–#84, #88 | ALN-025 / 026 / 027 |

## 5. Cách làm sau khi Andy duyệt (chưa làm)
1. `configs/backlog.yaml` = **nguồn duy nhất** (thay `ke_hoach` + `thu_tu` + `cong` + bảng `tang` trong `pipeline_map.yaml`); mỗi việc có trường `kiem` (exp: / fid: / fid_ok: / file: / has:) để **tự tính Done** như hiện nay.
2. `progress.py` sinh `pipeline.html` dạng **bảng Jira**: Epic → việc, cột trạng thái / người / blocked by / DoD / tài liệu / mã cũ; lọc theo trạng thái, người, epic; nhóm "Waiting Andy" lên đầu. RPT-001 / RPT-004 khối tự động theo backlog.
3. Kiểm bằng code (test): mã duy nhất · mọi `Blocked by` trỏ mã có thật · không vòng phụ thuộc · Epic Done ⇔ mọi việc con Done · mọi FID / EXP gắn vào đúng 1 việc · việc `Done` có kiểm đạt.
4. PROJECT_STATUS: VIỆC MỞ chỉ còn trỏ mã `ALN-nnn`; hàng đợi ghi mã việc liên quan; Claude nói chuyện **luôn kèm mã ALN**.
5. AIMS §3 / §6 / §11: luật mã việc + trạng thái; `start` báo theo backlog (Waiting Andy · In Progress · 3 việc To Do kế tiếp).

## 6. Andy cần duyệt
1. Cấu trúc §2 (mã `ALN-nnn` theo dải epic, 6 trạng thái, 4 loại việc) — đồng ý / sửa?
2. Backlog §3, đặc biệt 3 thay đổi so với kế hoạch cũ: **tách thước đo thành ALN-022 / 023 / 024** · **EXP-001 chuyển sang E3 (ALN-037)** · **khối "Làm sau" + "Quyết định Andy" thành việc có mã**.
3. Cho làm §5 (sửa `progress.py` + test + AIMS) — ước 1 phiên, 0 USD.
