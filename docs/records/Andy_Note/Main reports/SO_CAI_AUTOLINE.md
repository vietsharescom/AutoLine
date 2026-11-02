# SỔ CÁI AUTOLINE — sổ cái chính toàn dự án (LVL 09/10 → AutoLine 28/10 → nay)
Chủ sổ: Andy Phan | Người ghi: Claude AutoLine | Mở sổ: 2026-10-30 (Andy Tin #161; gộp sổ LVL Tin #164) | Luật ghi: [AIMS_MANUAL §11d](../../../iso/AIMS_MANUAL.md)
**Đây là sổ cái DUY NHẤT của dự án** (Andy Tin #164 "gom chung 1 sổ"). **Sổ này cập nhật liên tục, cùng lượt khi có thay đổi (QĐ 66); máy chặn khi thiếu.** Bản Word [Daily Reports.docx](Daily%20Reports.docx) chỉ sinh khi Andy yêu cầu (`python scripts/md_to_docx.py SO_CAI_AUTOLINE.md "Daily Reports.docx"`). Không sửa tay bản Word. Trang tiến độ Phase → Epic → Cổng (tự sinh mỗi lần mở phiên): [pipeline.html](pipeline.html).
**Cấu trúc:** Phần A = toàn dự án (bảng tổng + hành trình) · Phần B = sự kiện AutoLine, mã **`SC-YYYYMMDD-NN`**, mới nhất trên cùng · Phần B2 = giai đoạn LVL 09/10 → 29/10 (ghi bù từ sổ LVL, V1) · Phần C = danh mục thư mục hình. **Mỗi mục có ít nhất 1 hình / biểu đồ** trong thư mục `figs/<mã mục>_<TÊN>/`, chú thích **"Cách đọc"** + link báo cáo nguồn. Không sửa mục cũ; sai thì ghi đính chính ở mục mới. Số liệu ghi mức **V0** (đo trực tiếp) · **V1** (đọc hồ sơ / lời người) · **V2** (suy ra) · **V3** (đề xuất / ước).
**Nguồn ghi bù:** [PROJECT_STATUS](../../../../PROJECT_STATUS.md) · biên bản [ALN-SES-20261029-01](../../sessions/2026-10/ALN-SES-20261029-01.md) / [-02](../../sessions/2026-10/ALN-SES-20261029-02.md) · [ALN-DAY-20261029](../../daily/2026-10/ALN-DAY-20261029.md) · `git log` · README EXP / RPT · sổ LVL `Daily Reports.md` (Claude LVL, 2026-10-30). Hình chép **nguyên byte** từ hồ sơ gốc (sha khớp, V0); bản gốc giữ nguyên.
**Nguồn ảnh:** CableInspect-AD © Hydro-Québec (CC BY-NC-SA 4.0). Ảnh LineVue là dữ liệu khách — chỉ dùng nội bộ.
---

## Phần A — Tổng dự án (cập nhật: 2026-11-01)
| Mục | Trạng thái | Nguồn |
|---|---|---|
| Đề bài | 3 slide James 09/10: cold start lớp mới (VLM + SAM 3 + gold, gold không bao giờ train) → vòng gán nhãn 2 stage với model pre-label riêng dự án → Phase 1 | [source/20261009_james_slides/](../../source/20261009_james_slides/) |
| Dự án | AutoLine = pipeline tự gán nhãn lỗi dây cáp cao thế; dự án đầu `autoline` = dữ liệu khách LineVue, **chuẩn nhãn = chuyên gia Hydro-Québec, 7 lớp** (QĐ 2 / 18) | [CLAUDE.md](../../../../CLAUDE.md) |
| Tài liệu hệ thống | SRS v3.4 · AIMS v2.16 · kiến trúc **APPROVED** · FID: 000 v0.6 · 003 v1.2 · 005 v1.3 · 006 v1.0 · **007 v1.4 · 014 v1.2** · 013 v1.1 (bộ chặn rò) APPROVED · 001 v1.2 DONE | `docs/iso/` · `docs/features/` |
| Kế hoạch | **ALN-CONS-028 FINAL** (QĐ 59) · quản lý theo lưu đồ James (QĐ 54) · đang ở **bước 2 J01 Define class** (+ bước 3 chuẩn hoá ảnh đã chạy) | [ALN-RPT-004](../../reports/ALN-RPT-004_20261029_KE_HOACH_TOAN_DU_AN_EPIC/README.md) · `python scripts/progress.py --plan` |
| Dữ liệu | 9 bộ **32.617 tệp / 15,61 GB** + SAM 3 + 2 checkpoint baseline A; 0 biến động (V0 2026-10-30) | [data/DATASET_TABLE.xlsx](../../../../data/DATASET_TABLE.xlsx) · `.md` |
| Hydro | 4.798 khung · 193 nhóm vết · 236 cặp (nhóm, lớp) · 3.864 box · **114 cụm chung khung** · 4 / 7 lớp < 30 nhóm | EXP-000 / EXP-010 (V0) |
| LineVue | 2.241 ảnh · 18 nhóm video · 107 cụm anomaly · **chưa có nhãn chuẩn mới** (QĐ 10 / 12) | EXP-000 / EXP-010 (V0) |
| Đang chờ quyết | xem cột "Trạng thái" / "Ghi chú" (Waiting Andy, CHỜ ANDY) ở **khối Việc ALN tự sinh** ngay dưới bảng này | khối tự sinh (`progress.py`) |
| Git | **không ghi tay** (ghi tay luôn cũ — CA-019): xem `git log --oneline -5` · `git log origin/master..master` | `git` |

<!-- AUTO:BEGIN — sinh bởi scripts/progress.py, không sửa tay -->

### Việc ALN — bước đang làm (tự sinh từ `configs/backlog.yaml` + `pipeline_map.yaml`, không sửa tay)
**Bước 2 · Define class: type · anchors · prompts** · ô James J01 · cổng: FID-007 DONE (T11 = Andy kiểm đề xuất, QĐ 57) + FID-014 DONE (code ALN-056) + ALN-126 chuẩn lớp có bằng chứng (QĐ 63, REF-014) + N1 xong (CONS-028 F07–F14, F29)

**Đang làm:** Thứ tự Andy duyệt #407 (L6 — xong bước 2 trước): ① ALN-127 FID-014 v1.2 (thieu_thong_tin + 5 nhãn nguồn, Andy duyệt) → ② ALN-126 bước 1 + 2 (gap analysis 7 lớp × 21 cặp × S1 + đo HYDRO_DATA trên 3.864 box chuyên gia — Claude, không cần giờ Andy) → ③ song song ALN-056 code FID-014 + ALN-043 code FID-007 v1.4 (classes.py 13 mã, de_xuat_may) → ④ ALN-126 bước 3–5 (Andy: ca khó + bài kiểm mù) → ⑤ ALN-119 README N1

**Còn thiếu:** ALN-043 classes.py kiểm 13 mã D1b + de_xuat_may (FID-007 T8 / T10 / T11) · N1 chưa có README (ALN-119) · (song song) ALN-036 báo cáo + audit T6

| Mã | Nội dung | Trạng thái | Ai | Truy ở đâu | Ghi chú |
|---|---|---|---|---|---|
| ALN-041 | Bộ lớp 7 lớp Hydro (chốt trước khi Andy vẽ) | Waiting Andy | Claude → Andy | FID-007 | QĐ 81 (phiên 11, #524): FID-007 v1.5 — T8 ĐẠT (#523) · T9 ĐẠT (Andy đã xem) · T10 ĐẠT (bài kiểm 1 + 2, luật cặp + card RPT-009 + T01); còn T11 (ALN-044) → FID-007 DONE. Trước: FID-007 v1.1 APPROVED (QĐ 52); Andy đã làm b |
| ALN-044 | Pilot T11 = Andy kiểm / sửa đề xuất máy (QĐ 57, FID-007 v1.2) + 9 câu nhầm T10 + bài kiểm box Hydro | To Do | Andy (vẽ) + Claude (rà) | FID-007 §3.5–3.7 | ALN-CONS-028 v1.1 FINAL (QĐ 59) F18, F20: không vẽ tay; số bài kiểm Hydro báo cạnh, không suy cho LineVue |
| ALN-043 | Code bộ lớp FID-007 — hydro7_manifest.yaml + classes.py + test (T1–T7, T12a; T8 round-trip CVAT sau) | In Progress | Claude | QĐ 2 / 7 / 9 | T8 ĐẠT 2026-11-01 (phiên 11, #523): CVAT project 9 / task 48 — cấu hình nhãn đọc lại khớp manifest, phiên bản ALN-HYDRO-7 1.0.0 / policy 1.1.0 / manifest bead6ff3… khớp, 7 / 7 lớp có box chắc, box __chua_chon__ bị chặn đ |
| ALN-055 | FID-014 v0.2 khai báo lớp G5 — 12 trường thuộc tính, luật, 7 luật cặp, từ điển, JSON Schema (CONS-028 F07–F14) | Done | Claude → Andy | SRS-CS-001, SRS-CS-004, QĐ 19 | ALN-CONS-028 v1.1 FINAL (QĐ 59); bản nháp nội dung ở CONS-026 §4.18.6 |
| ALN-056 | Code khai báo lớp theo FID-014 + sửa 3 chỗ vướng (check_anchors đọc tệp khoá thật · build_request chỗ cho anchor · nguồn anchor_set_version, prompt_version) | Done | Claude | FID-014 | XONG phiên 10 (QĐ 77, FID-014 v1.3 DONE; commit 56f9eae + 59afbf7) — backlog ghi Done muộn ở phiên 11 (#513). ALN-CONS-028 v1.1 FINAL (QĐ 59) F07–F14: code engine G5 + canary (đỏ trước) |
| ALN-126 | Chuẩn lớp có bằng chứng (QĐ 63, REF-014): gap analysis 7 lớp × 21 cặp × mức S1 · đo HYDRO_DATA trên 3.864 box chuyên gia · trang ca khó (Andy viết luật) · bài kiểm mù · ghi card nhãn nguồn | Done | Claude (đo, dựng, chấm); Andy (phân xử vận hành, bài kiểm) | ALN-REF-014 · ALN-CONS-030 · ALN-EXP-016 (đo) · ALN-RPT-009 (kết quả) | XONG phiên 10 (QĐ 70–75): EXP-016 DONE ĐẠT · T01 (Andy) + T03 (Claude áp) · RPT-009 v1.2 APPROVED — H-01, H-03 v2, H-04 AUTOLINE_OPERATIONAL; deposit ↔ welded UNRESOLVED (H-02 v3, H-05 HYPOTHESIS) |
| ALN-127 | FID-014 v1.2 — engine tách thieu_thong_tin (khớp FID-007 v1.4) · YAML 5 nhãn nguồn (REF-014) · dòng UNRESOLVED không dùng làm luật | Done | Claude → Andy duyệt | FID-014 · FID-007 v1.4 · REF-014 | QĐ 63, QĐ 64; Andy #407 thứ tự ① |
| ALN-119 | N1 gọi tên trên box chuyên gia Hydro — so sánh chính M2 vs M1 (CONS-028 F29): README chốt tiêu chí trước + chạy | Done | Claude | CONS-028 F29 · ALN-EXP-017 (README N1) | Phiên 11 (#516): N1 DONE — FAIL: M1 0,579 · M2 0,252 · Δ −0,327 [−0,394; −0,260] · phủ M2 50,8 % · ~8,07 USD → F07: G5 ra khỏi phân lớp chính, M1 gọi tên (chờ Andy áp FID-014). Phiên 11 (#503, QĐ 79): README v1.0 APPROVE |
| ALN-123 | FID-007 v1.3 — D1 thêm 4 loại bất định (model / người duyệt / chưa có luật chuyên gia / ngoài phạm vi) (CONS-028 F17) | Done | Claude; Andy duyệt | CONS-028 F17 | ALN-CONS-028 v1.1 FINAL (QĐ 59) mục H · xong ở v1.4 APPROVED (QĐ 64) = hợp đồng taxonomy + 4 sửa CONS-030 |
| ALN-036 | Chuẩn hoá ảnh — tách vùng cáp + bỏ thước, dải xanh, không mất lỗi (FID-003) | In Progress | Claude | FID-003 v1.2 APPROVED (QĐ 41, 48) | ALN-CONS-028 v1.1 FINAL (QĐ 59) F28 ĐỢT 0 — việc đầu tiên: code FID-003 phần Hydro (che thước, tô nền, cỡ sợi, ánh xạ toạ độ crop ↔ gốc), test đỏ trước |
| ALN-082 | FID-011 model nền Hydro — nguồn nháp Stage 0 ngay (QĐ 57) + model thích nghi khách + retrain theo F32 | To Do | Claude | FID-011 | ALN-CONS-028 v1.1 FINAL (QĐ 59) F03, F04, F32; viết FID → Andy duyệt |
| ALN-051 | EXP-004 model nền RF-DETR Small 7 lớp Hydro: 5-fold theo cụm (development CV) + checkpoint toàn Hydro (CONS-028 F03, F28 đợt 0) | Blocked | Claude | EXP-004, QĐ 22 B4 | ALN-CONS-028 v1.1 FINAL (QĐ 59): làm sớm ở đợt 0 (không chờ Stage 1); LineVue chạy ở F21 / F25 |
| ALN-124 | FID-003 v1.3 — §3.5 ảnh tô nền cho VLM = nhánh đối chứng; cấp bề rộng sợi cho máy đo cỡ (CONS-028 F05, F10) | To Do | Claude; Andy duyệt | CONS-028 F05, F10 | ALN-CONS-028 v1.1 FINAL (QĐ 59) mục H; không chặn code FID-003 phần Hydro (ALN-036) |
| ALN-122 | FID-000 v0.7 — Metric A / B / G / C, mask (IoU / Dice) + OBB riêng, độ phủ, báo động giả tập sạch vận hành (CONS-028 F16) | To Do | Claude; Andy duyệt | CONS-028 F16 | ALN-CONS-028 v1.1 FINAL (QĐ 59) mục H; box giữ v0.6, mask / OBB khoá trước bước 7 |
| ALN-031 | Benchmark vẽ tay ~10 ảnh train LineVue (D-B, QĐ 58) → mốc giờ S1-007 — chỉ đo giờ, nhãn không vào train | Blocked | Andy | SRS-S1-007 | ALN-CONS-028 v1.1 FINAL (QĐ 59) F25 Tập 1; ngoại lệ thí nghiệm D-B; không phải gold, không chờ thu gọn khung (QĐ 57) |
| ALN-030 | Nghiệm thu vận hành LineVue `_09` một lần (ALN-FID-002 v0.3; CONS-028 F19–F23: premarks N-1 → B0–B4 độc lập N-2a → duyệt cấu hình chọn N-2b) | Blocked | Claude → Andy | FID-002 (chưa viết) | ALN-CONS-028 v1.1 FINAL (QĐ 59): không vẽ gold (QĐ 57); FID-002 v0.3 DRAFT chờ Andy duyệt; chạy sau khi khoá pipeline v0 (F22, F28 đợt 3) |
| ALN-038 | Dải cáp LineVue — EXP-015 README v0.2 (3 tầng A mask / B crop / C so B0 vs B1–B2; CONS-028 §4 J) → Andy duyệt → chạy | To Do | Claude → Andy | FID-003 §3.2, QĐ 53, EXP-011, EXP-015 v0.1 DRAFT | ALN-CONS-028 v1.1 FINAL (QĐ 59) F06, §4 J: nhánh phụ — không đạt thì dùng nguyên khung, không chặn đường găng |
| ALN-025 | Chia gold Hydro | Waiting Andy | Claude → Andy | FID-001 v1.2 DONE, CONS-009 | FID-001 v1.2 APPROVED (QĐ 34, 35, 36); hydro.py + 11 test xong; tái lập đúng ứng viên, 6 kiểm 0 vi phạm; tệp khoá đã commit. Mở lại 30/10 phiên 6 (CONS-021, QĐ 51) — v1.3 DRAFT chờ Andy duyệt rồi code fold_view + kiểm sh |

Bảng đầy đủ mọi việc: [pipeline.html](pipeline.html) · việc phát sinh theo phiên: ALN-RPT-008 §6.0.

<!-- AUTO:END -->

### Hành trình toàn dự án (chặng LVL → AutoLine; chi tiết LVL ở Phần B2, AutoLine ở Phần B)
| Chặng | Ngày | Điểm chính |
|---|---|---|
| 0. Đề bài | 09/10 | 3 slide James (cold start lớp mới → Stage 1 / Stage 2 → pipeline Phase 1) |
| 1. Dựng nền | 10–11/10 | repo + bộ ISO tinh gọn (SRS, kiến trúc, AIMS), hook + check_docs; 6 FID APPROVED; zero-shot Qwen 2B trên Hydro F1 0,31 vs GPT 0,74 |
| 2. Thử từng khâu trên Hydro | 12–17/10 | Qwen box / point → SAM 3; Stage 2 RF-DETR train lại F1 0,64–0,66 ≫ zero-shot Qwen 0,07–0,09; đường học 200 ảnh / lớp |
| 3. Chuyển sang LineVue | 17–20/10 | bộ sạch LineVue 2.230 ảnh; Gold LineVue v1 (50 ảnh); pipeline chạy thông suốt thật; **nháp Qwen zero-shot F1 ≈ 0,01 → Phase 1B KHÔNG ĐẠT** |
| 4. Dừng Qwen, tìm nguồn nháp | 21–24/10 | Qwen 13 cấu hình F1 ≤ 0,19 → dừng tối ưu Qwen (QĐ 94); GPT S2 0,44; gold v1 thiếu vết + thiên lệch → GT3 vẽ mù: nháp chỉ tìm 21–28 % vết |
| 5. RF-DETR thành nguồn nháp chính | 25–27/10 | RF-DETR ô dải cáp R@10 0,52 (PROVISIONAL_WINNER); pipeline FID-019 9 / 9 bước code; nháp vẫn chưa tốt (~4 FP / ảnh) |
| 6. Chuẩn Hydro + đóng băng | 28/10 | 7 lớp Hydro + `other` (QĐ 164); nhãn LineVue v1.5 tự vẽ "sai chuẩn" → **đóng băng LVL**, chuyển sang AutoLine (QĐ 170) |
| 7. Bàn giao + giám sát AutoLine | 29–30/10 | rà A–I tài liệu AutoLine; QĐ 174 / 176 (LVL chỉ đọc); phản biện kế hoạch, dataset, EDA, chia gold, rò dữ liệu |


> **Hình — Hành trình toàn dự án 09/10 → 30/10** (V1, vẽ từ bảng trên — `scripts/hanh_trinh_du_an.py`). **Cách đọc:** mỗi thanh là một chặng, chữ bên phải là kết quả chính. Xanh lá = hướng hiệu quả (model train riêng) · đỏ = không đạt (nháp zero-shot) · cam = có tiến bộ nhưng chưa đủ tốt · xanh dương = chuyển sang AutoLine theo chuẩn Hydro.

![hanh_trinh](figs/NK-TONG_QUAN_DU_AN/hanh_trinh_du_an.png)

### Dòng thời gian AutoLine (chi tiết ở Phần B)
| Ngày | Mục | Điểm chính |
|---|---|---|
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
| 01/11 | [SC-20261101-01](#sc-20261101-01) | **CONS-028 FINAL** (QĐ 56–59) · khách mới không vẽ lại *(ghi bù)* |
| 01/11 | [SC-20261101-02](#sc-20261101-02) | ALN-036 chuẩn hoá ảnh Hydro: **4.798 / 4.798 PASS**, 144 ảnh cần audit |
| 01/11 | [SC-20261101-03](#sc-20261101-03) | **FID-014 v1.2 + FID-007 v1.4 APPROVED** · QĐ 62 không chuyên gia → QĐ 63 chuẩn lớp có bằng chứng |
| 01/11 | [SC-20261101-04](#sc-20261101-04) | sai sót CA-017 (nhảy bước) · CA-018 (sổ cái + RPT-008 bỏ trống) |
| 02/11 | [SC-20261102-03](#sc-20261102-03) | **QĐ 84** duyệt B01–B18: bộ lớp linh động — Hydro 7 lớp giữ nguyên trong khung 3 tầng + khuôn nhãn, luôn có "other" (không train) · SRS v3.5 · FID-007 v1.7 · CA-020 |
| 02/11 | [SC-20261102-02](#sc-20261102-02) | **Tư vấn bộ lớp linh động** (CONS-033 → CONS-034, 3 nguồn): bỏ khoá 7 lớp, Hydro thành bộ lớp chuẩn đầu tiên; danh mục + hồ sơ + 5 trạng thái ngoài lớp; bảng chốt B01–B14 chờ Andy · GPT M1 pilot: 44 / 82 trùng, crushed 0 / 33 |
| 02/11 | [SC-20261102-01](#sc-20261102-01) | **QĐ 83** T11 vẽ mù trước (thay QĐ 57) · vòng 1 xong 25 / 25 trên CVAT local: 82 box (xước 39 · crushed 33 · deposit 9 · welded 1), không broken / bent / spaced · LineVue nhiều loại dây · trần GPT 3 USD |
| 01/11 | [SC-20261101-28](#sc-20261101-28) | **QĐ 82** duyệt REF-015 chuẩn 7 lớp có hình — cổng bước 2 còn T11 pilot |
| 01/11 | [SC-20261101-27](#sc-20261101-27) | **QĐ 81** FID-007 v1.5 T8 / T9 / T10 đạt · FID-014 v1.4 DONE: M1 gọi tên chính, G5 thành khám phá — cổng bước 2 còn REF-015 + T11 |
| 01/11 | [SC-20261101-26](#sc-20261101-26) | **EXP-017 N1 DONE — FAIL**: GPT chọn lớp thẳng (M1 0,58) hơn thuộc tính + luật G5 (M2 0,25); Δ −0,33 [−0,39; −0,26] → bỏ G5 khỏi phân lớp chính · ~8,07 USD |
| 01/11 | [SC-20261101-25](#sc-20261101-25) | **QĐ 80** trần 11 USD → N1 chạy chính thức 1.416 lượt `gpt-6.1-sol` (đang chạy) |
| 01/11 | [SC-20261101-24](#sc-20261101-24) | **QĐ 79** N1 dùng `gpt-6.1-sol` · code + 22 test · thử khô 10 / 10 hợp lệ, dự toán ≈ 2,84 M token vào + 0,25 M ra — chờ trần USD |
| 01/11 | [SC-20261101-23](#sc-20261101-23) | **QĐ 78** chốt tiêu chí N1 trước khi chạy (δ 0,10 · độ phủ ≥ 60 % · 236 đơn vị) · ALN-043 D1b code xong |
| 01/11 | [SC-20261101-22](#sc-20261101-22) | **tổng kết phiên 10**: 58 tin · QĐ 70–77 · EXP-016 DONE · FID-014 DONE · RPT-009 APPROVED · test 746 |
| 01/11 | [SC-20261101-21](#sc-20261101-21) | **QĐ 77** FID-014 v1.3 DONE — khai báo lớp + engine G5 + prompt / schema có test (50 test) |
| 01/11 | [SC-20261101-20](#sc-20261101-20) | **QĐ 76** FID-014 v1.3 APPROVED — card có bằng chứng vào engine; ALN-REF-015 chuẩn 7 lớp có hình; bắt đầu code ALN-056 |
| 01/11 | [SC-20261101-19](#sc-20261101-19) | **QĐ 75** H-03 spaced↔welded vào card (`AUTOLINE_OPERATIONAL`) — card có 3 luật cặp đã kiểm |
| 01/11 | [SC-20261101-18](#sc-20261101-18) | **T03 welded (Claude áp luật v2):** spaced↔welded PASS 24/27; deposit↔welded 21/27 INCONCLUSIVE — chấm đen deposit lẫn với rỗ welded |
| 01/11 | [SC-20261101-17](#sc-20261101-17) | **QĐ 74** card 7 lớp v0.1 duyệt — RPT-009 v1.0 APPROVED; engine dùng H-01, H-04 + S1, phần còn lại `uncertain` |
| 01/11 | [SC-20261101-16](#sc-20261101-16) | **Bài kiểm mù T01**: 37 / 41 đúng · H-01 bent↔spaced PASS · H-04 spaced↔broken PASS · 2 cặp có welded INCONCLUSIVE (welded 3 vết) |
| 01/11 | [SC-20261101-15](#sc-20261101-15) | **QĐ 73** Andy đặt 4 luật 1 câu H-01…H-04 (cả 4 cặp tách được) — khoá trước bài kiểm mù; mức spaced / deposit lệch nhãn (E-01…E-04) |
| 01/11 | [SC-20261101-14](#sc-20261101-14) | **QĐ 71–72** bài kiểm mù chia theo "đã xem" · khoá T01 (41 vết) · chốt tiêu chí PASS / FAIL · trang ca khó 4 cặp chờ Andy đặt luật |
| 01/11 | [SC-20261101-13](#sc-20261101-13) | **EXP-016 DONE — ĐẠT**: 1 sợi ≈ 12,3 % bề ngang cáp; box không cho lại mức S1 light (1 / 91); chỉ spaced↔welded, spaced↔broken đi cùng ≥ 10 nhóm |
| 01/11 | [SC-20261101-12](#sc-20261101-12) | **QĐ 70** EXP-016 v1.0 APPROVED: đo bề rộng sợi (thử khô 18 / 18 video, 13 / 15 khung kiểm tay ≤ 6,2 %) → khoá sha, chạy chính thức |
| 01/11 | [SC-20261101-11](#sc-20261101-11) | **tổng kết phiên 9**: 9 QĐ · 5 duyệt · 4 tư vấn · CA-017…019 · test 654 |
| 01/11 | [SC-20261101-10](#sc-20261101-10) | **QĐ 68** RPT-009 v0.3 + REF-014 v1.2: bài kiểm mù nội bộ, bằng chứng tách luật, nhật ký tiếp xúc |
| 01/11 | [SC-20261101-09](#sc-20261101-09) | GPT kiểm chéo RPT-009: chưa duyệt, 4 P0 — khoá tập kiểm trước luật, truy vết giả thuyết |
| 01/11 | [SC-20261101-08](#sc-20261101-08) | **QĐ 67** chống hậu nghiệm hoá: EXP-016 v0.3 · REF-014 · RPT-009 · sổ đếm lượt nhìn |
| 01/11 | [SC-20261101-07](#sc-20261101-07) | chống hậu nghiệm hoá: 5 khoá GPT + một lần chia cho luật người + đếm lượt nhìn |
| 01/11 | [SC-20261101-06](#sc-20261101-06) | GPT duyệt có điều kiện EXP-016 · đơn vị độc lập = nhóm vết (236 cặp nhóm × lớp) |
| 01/11 | [SC-20261101-05](#sc-20261101-05) | **QĐ 66** sổ cái tự kiểm (máy chặn + khối việc ALN tự sinh) · Word chỉ khi Andy cần |

---

## Phần B — Sự kiện (mới nhất ở trên)

*Chưa có mục riêng cho phiên 2–5 ngày 30/10 (rò dữ liệu, khoá phép chia, 4 FID nền): xem [ALN-DAY-20261030](../../daily/2026-10/ALN-DAY-20261030.md).*

<a id="sc-20261102-03"></a>
### SC-20261102-03 — QĐ 84: duyệt bảng chốt B01–B18 — bộ lớp linh động · CA-020 (phiên 11)
Hình: [figs/SC-20261102-03_QD84_BO_LOP/](figs/SC-20261102-03_QD84_BO_LOP/)
**Làm gì**
- Andy đọc [ALN-CONS-034 v0.4](../../consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) (bảng chốt + §7 bảng tranh luận Andy ↔ 4 AI) → #589 **"Andy duyệt B01–B18 · commit"** → **QĐ 84**: CONS-034 v1.0 APPROVED · [SRS](../../../iso/SRS.md) v3.5 (DATA-001 ĐỔI) · [FID-007 v1.7](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) · sửa phần lớp QĐ 18. [Nguồn](../../source/20261102_andy_aln_qd84_duyet_bo_lop_linh_dong.md)
- **CA-020:** khoá 7 lớp lệch đề bài James ("lớp mới của từng dự án khách") và phiếu CONS-027 §1.3 (Claude soạn) đã dặn AI "đổi bộ lớp = ngoài phạm vi" → tư vấn không nêu sớm.

**Nổi bật**
1. **7 lớp Hydro giữ nguyên** (mã 1–7, gold, fold, nhãn đã vẽ không đổi) — đặt vào khung **gói tài sản → danh mục → hồ sơ + khuôn nhãn**.
2. **Luôn có "other"** trên giao diện → `uncertain` / `out_of_scope` / `other_defect`, **không train như lớp**; `not_defect` (chấm đen…) = mẫu âm.
3. Thước đo phân tầng như lớp (B18); vết LineVue nhỏ cân bằng chuẩn hoá ảnh, không đổi thước.
4. Code **đợt 1** trong bước 2 (danh mục / hồ sơ / migration + test / CVAT + prompt / GPT pilot lại ≤ 1 USD); đợt 2 khi tới Stage 2.

**Việc tiếp:** test (đỏ) → code đợt 1 → GPT pilot lại → đóng T11 → bước 2 DONE.

**Hình**

![Khung bộ lớp](figs/SC-20261102-03_QD84_BO_LOP/khung_bo_lop.png)

> **Hình — Khung bộ lớp linh động sau QĐ 84** (sơ đồ, V0 theo CONS-034). **Cách đọc:** khối xanh = đang có (chỉ Hydro); khối xám = để trống cho chuyên gia bên nhận; khối trắng = khuôn nhãn dùng chung.
<a id="sc-20261102-02"></a>
### SC-20261102-02 — Tư vấn bộ lớp linh động: CONS-033 → CONS-034 (3 nguồn), bảng chốt B01–B14 (phiên 11)
Hình: [figs/SC-20261102-02_CONS034_BO_LOP/](figs/SC-20261102-02_CONS034_BO_LOP/)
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
**Làm gì**
- Tổng hợp tư vấn vòng 2 (Copilot, Grok, GPT) → CONS-026 · phiếu kiểm CONS-027 → kiểm 2 lần → [ALN-CONS-028 v1.2 FINAL](../../consultations/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md) (bảng F01–F32) · SRS v3.4 · FID-002 v0.3 · ALN-REF-013 · biên bản [ALN-SES-20261101-08](../../sessions/2026-11/ALN-SES-20261101-08.md).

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
