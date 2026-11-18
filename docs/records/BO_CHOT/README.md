# ALN-RPT-012 — KIM CHỈ NAM AUTOLINE = MỤC LỤC BỘ FINAL: đề bài · bộ tài liệu FINAL · quyết định hiệu lực · việc được làm · luật làm việc
ID: ALN-RPT-012 | Version: v1.5 | Status: APPROVED | Date: 2026-11-17
Truy vết: SRS-S1-003, SRS-S1-004, SRS-S2-004 · 3 slide James (`docs/records/source/20261009_james_slides/`, ảnh Andy đánh số: `Pipeline Original Jame.jpg`) · QĐ 2, 4, 5, 10, 14, 18, 25, 29, 56–59, 62, 83, 84, 88–93 · ALN-CONS-040 v1.0 FINAL · ALN-CONS-028 v1.3
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Yêu cầu: Andy phiên 14 (#702) "kim chỉ nam phải bám theo" · phiên 15 (#724 / #725, **QĐ 93**): "cập nhật bộ file và link final … claude.md phải lưu và bắt buộc hệ thống phải duy trì nhắc nhở không đi sai" · "TRÌNH LẠI BẢN CUỐI VÀ GHI VÀO ĐÚNG ISO" · chọn "RPT-012 thành trang mục lục bộ FINAL"

> **APPROVED — QĐ 93.** Đây là **trang đầu tiên phải đọc** sau PROJECT_STATUS. Mọi việc trỏ về một tệp trong bộ FINAL dưới đây. Lệch bộ FINAL → dừng, hỏi Andy. Nội dung chi tiết bản v0.2 (kiểm toán, hiện trạng cũ) còn trong lịch sử git.

> **[QĐ 374 — 2026-11-17, v1.5] PHẠM VI GIAI ĐOẠN 1 = CHỈ LINEVUE (Phương án 2).** Andy (Tin #2205 / #2206 / #2208): *"đồng ý chọn phương án 2 … chỉ phương án 2"* · *"linevue, bao nhiêu lớp loại gì tên gì là phụ thuộc vào khảo sát cụ thể trên linevue"*. → Chuẩn (định nghĩa · số đo · ngưỡng "là lỗi") + model **chỉ từ dữ liệu khách LineVue**, lớp do khảo sát LineVue quyết, ranh giới lỗi ↔ chấp nhận theo good / anomaly; **Hydro · cáp khác · lớp hiếm · > 8 lớp = giai đoạn 2** (số Hydro đã đo = tham chiếu). Nghiệm thu = **Gold v2 trên video mới** (T27; `_14` chỉ thử quy trình). Mã việc duy nhất = T (QĐ 373) — kế hoạch đến nghiệm thu = [TASK v0.2 §8](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md). Tệp 0 hiện hành: lưu đồ kiến trúc đích (khung giữ) + **SOFTWARE_ARCHITECTURE v1.6a** + **SRS v3.11**. CONS-040 thêm banner QĐ 374. Nguồn: [QĐ 374](../source/20261117_andy_aln_qd374_pa2_linevue_truoc.md).
> **[QĐ 381 — 2026-11-18] VÒNG ĐỜI PILOT → BUILD → OPERATE → IMPROVE → RELEASE** ([nguồn](../source/20261118_andy_aln_qd381_vong_doi_phat_trien.md)): quy tắc [AIMS §15](../../iso/AIMS_MANUAL.md) · trạng thái từng thành phần `configs/lifecycle.yaml` · **Stage 1 = OPERATE** (lô theo AIMS §15.4, đo kèm) · luật "là lỗi" 3 vùng = IMPROVE · SAD v1.6b §4c · SRS-NFR-008. Không đổi kiến trúc / thuật toán.

> **[QĐ 324 — 2026-11-15, v1.4] KIẾN TRÚC ĐÍCH THẮNG.** Andy (Tin #1687): *"đúng phải sửa theo kiến trúc mới bám vào đặc tính kỹ thuật rà lại tài liệu hệ thống còn thiếu gì sửa hết lại cho phù hợp."* → **Tệp 0** dưới (lưu đồ kiến trúc đích v1.4 + SOFTWARE_ARCHITECTURE v1.5 + SRS v3.9) đứng **trên** CONS-040 và lưu đồ `luu_do_stage_0_1_2` khi mâu thuẫn. **Chuẩn = cây lớp AutoLine + bảng đặc tả có đo (REF-018 V3)**, không phải Hydro. Các dòng CONS-040 hết hiệu lực: **A1 / A3 / A4 / A5 / A6** (xem banner đầu CONS-040). Lưu đồ `luu_do_stage_0_1_2` (vi / en) = **lịch sử** (bước 0 / 1 / 2 cũ, ô 3 "GPT zero-shot" không còn đúng) — chưa vẽ lại; gửi khách dùng lưu đồ kiến trúc đích. Nguồn: [QĐ 324](../source/20261115_andy_aln_qd324_chuan_la_dac_ta_khong_la_hydro.md) · rà chéo [ALN-RPT-047](../reports/ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md).

## 0. BỘ FINAL — 5 tệp
| # | Tệp | Trả lời câu hỏi gì | Trạng thái |
|---|---|---|---|
| **0** | **Lưu đồ kiến trúc đích** [KIEN_TRUC_DICH_QD319.png](../Andy_Note/KIEN_TRUC_DICH_QD319.png) (nguồn [KIEN_TRUC_DICH_QD319.mmd](../Andy_Note/KIEN_TRUC_DICH_QD319.mmd)) v1.4 + [SOFTWARE_ARCHITECTURE](../../iso/SOFTWARE_ARCHITECTURE.md) v1.5 + [SRS](../../iso/SRS.md) v3.9 nhóm KT | Hệ thống làm gì, ô nào, model nào, data / Gold / Hydro vào đâu, đang vận hành gì (nháp B) và đích là gì | **HIỆN HÀNH** (QĐ 319–324) |
| 1 | **Lưu đồ công nghệ + dữ liệu** [luu_do_stage_0_1_2.html](luu_do_stage_0_1_2.html) (ảnh: [.png](luu_do_stage_0_1_2.png)) | Stage 0 / 1 / 2 + bàn giao theo **số ô slide James** (A 1–6 · B 6–15 · C 1–3); model nào ở ô nào; Hydro vào đâu; LineVue vào lúc nào; ô nào đã có QĐ | FINAL (QĐ 93) |
| 1en | **Flowchart — English version** [luu_do_stage_0_1_2_en.html](luu_do_stage_0_1_2_en.html) (image: [.png](luu_do_stage_0_1_2_en.png)) | Cùng nội dung bản 1, tiếng Anh — dùng gửi James / khách (CLAUDE.md: tài liệu gửi khách bằng tiếng Anh). Sinh cùng script với bản 1; sửa bản 1 thì phải sinh lại bản này | FINAL (QĐ 93) |
| 2 | **Tư vấn tổng hợp FINAL** [ALN-CONS-040](ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) v1.0 | A1–A19 · X1–X10 đã chốt · **§4.3 các dòng CONS-028 đã sửa** · Gate 0–5 | APPROVED (QĐ 93) |
| 2b | Thiết kế gốc [ALN-CONS-028](ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md) v1.3 | Bảng F01–F32 — **chỉ các dòng không bị CONS-040 §4.3 sửa** | APPROVED (QĐ 59), đã sửa bởi QĐ 93 |
| 3 | **Bảng kết quả thí nghiệm** [bang_ket_qua_thi_nghiem.md](bang_ket_qua_thi_nghiem.md) v1.2 | Số đã đo của 3 dự án (CAL / LVL / ALN), cấu hình train chi tiết §I.5; **số LineVue nhãn v1.5 KHOÁ QĐ 92** | Tham chiếu bằng chứng (bậc 7) |
| 3en | **Results table — English presentation** [bang_ket_qua_thi_nghiem_en.html](bang_ket_qua_thi_nghiem_en.html) | Bản trình bày tiếng Anh của bảng 3 cho James / khách: Phần I đủ (I.1–I.5) + chi tiết Hydro (CAL, LVL) và AutoLine; **không đưa** số LineVue v1.5 (QĐ 92), đường dẫn nội bộ (mục C), suy luận nội bộ (mục D). Sửa bảng 3 thì phải xuất lại | Tham chiếu (bậc 7) |
| 4 | **Tệp này** | Mục lục + thứ bậc + luật | APPROVED (QĐ 93) |

Danh sách máy đọc của bộ FINAL: `configs/bo_chot.yaml` (test `tests/test_bo_chot.py` đỏ nếu tệp thiếu, sai trạng thái, hoặc CLAUDE.md / dòng nhắc không trỏ về đây).

## 1. Thứ bậc văn bản — khi mâu thuẫn, văn bản trên thắng
| Bậc | Văn bản | Vai trò |
|---|---|---|
| 1 | 3 slide James + lời Andy trong `docs/records/source/` | Đề bài |
| 2 | Quyết định Andy (QĐ) — số lớn thắng số nhỏ khi cùng nội dung; mới nhất về phạm vi: **QĐ 374** (chỉ LineVue giai đoạn 1) · mã việc: QĐ 373 | Luật |
| 3 | **[QĐ 324 / 374] Tệp 0: lưu đồ kiến trúc đích + SOFTWARE_ARCHITECTURE v1.6a + SRS v3.11** (QĐ 374: giai đoạn 1 chỉ LineVue) · sau đó **ALN-CONS-040 v1.6** (phần còn hiệu lực; X2 sửa bởi QĐ 94 + QĐ 161; nháp Stage 1 QĐ 268 / 311; + ALN-CONS-028 phần chưa sửa) | Thiết kế kỹ thuật đã duyệt |
| 4 | **Tệp này + lưu đồ FINAL** | Bản đọc hợp nhất; lệch bậc 1–3 thì bậc 1–3 đúng và phải sửa tệp này |
| 5 | `pipeline.html` (sinh từ `configs/pipeline_map.yaml` + `configs/backlog.yaml`) | Thứ tự thi hành + trạng thái việc ALN |
| 6 | FID / README EXP đã APPROVED | Đặc tả từng việc |
| 7 | Bảng kết quả, báo cáo kiểm toán, phiếu / trả lời tư vấn | Tham chiếu bằng chứng, không phải luật |

## 2. Đề bài — số ô slide James (Andy đánh số trên `Pipeline Original Jame.jpg`)
| Slide | Ô | Bước AutoLine | Model / người |
|---|---|---|---|
| A — Cold start | 1 Define class | Bước 2 | Hồ sơ lớp `hydro7` (QĐ 84) |
| | 2 Build gold set | Bước 5 | Hydro = gold nghiên cứu; LineVue không có gold chuyên gia |
| | 3 VLM finds items | Bước 6 = E1 | **GPT-6.1 Sol** zero-shot (+ gợi ý lớp, người chốt) · RF-DETR Hydro = ô "3 phụ" diagnostic |
| | 4 SAM 3 makes masks | Bước 7 | SAM 3 từ box |
| | 5 Good enough? → 5.1 YES / 5.2 NO | Bước 8 | Cổng giờ người F26 (E2 vẽ tay vs E3 sửa nháp GPT) |
| | 6 Go to labeling loop | → Stage 1 | — |
| B — Stage 1 | 6 Next batch · 7 VLM · 8 SAM 3 · 9 People verify · 10 Enough labels? | Bước 9 | GPT nháp + SAM 3 → **người duyệt box + mask** (X8) |
| B — Stage 2 | 11 Train v1 · 12 Model drafts · 13 People verify · 14 Retrain due? · 15 Kept if better | Bước 10 | **RF-DETR Small** học nhãn LineVue đã duyệt; ô 15 = hai cổng (A12) |
| C — Action items | 1 LineVue GPT test · 2 Qwen local benchmark · 3 Pipeline build | E1 · EXP-003 · bước 11 | Qwen **chỉ** benchmark + tìm dải cáp, **không tìm lỗi** (F06) |

Bước AutoLine thêm, không có trên slide: kho dữ liệu, EDA, chuẩn hoá ảnh, thu gọn khung, benchmark chuyển giao GPT ↔ detector.

## 3. Quyết định hiệu lực chủ chốt
| QĐ | Nội dung |
|---|---|
| 2, 18 → 84 | 7 lớp Hydro = bộ chuẩn đầu tiên trong bộ lớp linh động 3 tầng |
| 4, 89 | Gộp train được (ghi nguồn) · GPT / API dùng mọi bộ (thử nghiệm) |
| 5, 29 | Zero-shot chạy thật ở cold start, baseline chính |
| 10, 62 | Chuẩn lớp = chuyên gia Hydro; Andy không phải chuyên gia; LineVue chỉ có nhãn vận hành |
| 14 | Train và chạy thật cùng tỉ lệ cỡ sợi |
| 25 | Hydro 5-fold theo cụm, không holdout riêng |
| 56–58 | Luật thắng −20 % giờ · khách không vẽ lại · vẽ tay ~10 ảnh chỉ đo giờ |
| 83 | Pilot T11 vẽ mù; chấm đen không vẽ; mẫu âm quyết ở bước train |
| 88 | Tạm dừng cải thiện GPT gọi tên; gợi ý lớp chỉ là gợi ý |
| 91 | Kế hoạch E1 → E2 → E3 → F26 |
| 92 | **Nhãn + số LineVue v1.5 của LVL KHOÁ** (`configs/cam_dung.yaml`) |
| **319** | **Kiến trúc đích AutoLine (lưu đồ v1.0)**: chia tập theo video ngay đầu (+ tập đo công) · RF + pixel + GPT Discovery (cold start luôn, Stage 1 OOD / audit) · cổng VLM GPT mặc định A · PREFILL theo lớp · good enough = chất lượng Gold + công người · Stage 2 duyệt riêng. Thay lưu đồ FINAL ở phần kiến trúc; QĐ 268 (nháp B3) vẫn là nguồn RF trong ô candidate [nguồn](../source/20261114_andy_aln_qd319_duyet_kien_truc_dich.md) · [lưu đồ](../Andy_Note/KIEN_TRUC_DICH_QD319.png) |
| **268** | **Nháp Stage 1 từ lô 2 = Hạng 1 (B3 chỉ RF)**: RF-DETR p23 + lọc trùng IoU ≥ 0,5, GPT tắt; cold start lô 1 giữ GPT zero-shot · hướng "B3 + sửa theo bằng chứng" (CONS-065 §0A.3) → CONS-040 **v1.5** [nguồn](../source/20261113_andy_aln_qd268_duyet_huong_b3_kh1_w1.md) |
| **161** | **Thước theo bộ:** LineVue ngưỡng IoU chính **0,3** (kèm 0,5 + ghép tâm) · Hydro **0,5** (kèm 0,3) — sửa X2 / QĐ 94 cho LineVue → CONS-040 **v1.4** [nguồn](../source/20261107_andy_aln_qd161_iou_03_linevue.md) |
| **119** | **Tự động gán nhãn cao nhất** (máy điền sẵn box + lớp + mask, người kiểm; L1 → L2 → L3 theo lớp) · cổng ô 5 = độ đúng trên gold (IoU 0,5) → EXP-027 **YES có giới hạn** · giờ người **Kinectrics đo** · CONS-040 **v1.3** [Nguồn](../source/20261104_andy_aln_qd119_duyet_cons044_tu_dong_hoa.md) |
| **93** | **Bộ FINAL** (tệp này) · CONS-040 v1.0 APPROVED, sửa CONS-028 · X1–X10 chốt · người duyệt cả box + mask |
| **95** | **Duyệt README E1** (ALN-EXP-019 v1.0) — **Gate 1 mở** [Nguồn](../source/20261102_andy_aln_qd95_duyet_readme_e1.md) |
| **94** | **D6 của E1 = 4 trạng thái** (IoU 0,5 + KTC theo video; DỪNG / TIẾP / TIẾP — CẢNH BÁO / INCONCLUSIVE); ghép tâm chỉ chẩn đoán → CONS-040 **v1.1** (X2) [Nguồn](../source/20261102_andy_aln_qd94_d6_bon_trang_thai_e1.md) |

## 4. Bây giờ được làm gì
- **[QĐ 119 — 2026-11-04] Hiện tại:** Stage 0 khép **có giới hạn** (EXP-027) → chuẩn bị **Stage 1 tự động hoá**: FID-009 (đẩy nháp CVAT + nhật ký) · FID-000 v0.7 · FID-014 · EXP-029 v0.3 (gán lớp) · EXP-030 v0.2 (mask) · EXP-032 (tăng precision) — mỗi việc README / FID Andy duyệt trước. Các dòng Gate dưới là lịch sử.
- **Gate 0 — XONG** (QĐ 93): bộ FINAL + ISO + máy kiểm.
- **Gate 1 — MỞ (QĐ 95):** README E1 = [ALN-EXP-019](../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) v1.0 APPROVED (D6 theo QĐ 94) → đang chạy E1 (ALN-132).
- Song song: ALN-135 (chọn + khoá tập E2 / E3, script bấm giờ) · ALN-136 (chuẩn hoá hồ sơ) · ALN-129 (crushed, nâng ưu tiên).
- **Không làm** ngoài Gate đang mở; Gate 3 (RF-DETR diagnostic), Gate 4 (Stage 2), Gate 5 (triển khai) chờ điều kiện ở CONS-040 §6.

## 5. Luật làm việc — Claude và toàn AutoLine
1. **Mỗi việc trỏ về một dòng của bộ FINAL** (CONS-040 mục A / X / Gate, dòng F còn hiệu lực, hoặc QĐ). Không trỏ được → không làm, hỏi Andy.
2. **Trước mỗi đề xuất, trích nguyên văn** dòng FINAL / QĐ liên quan; lệch thì nói rõ "lệch" và hỏi.
3. **Kế hoạch chỉ ở một nơi:** `pipeline_map.yaml` / `backlog.yaml` → `pipeline.html`.
4. **Mỗi thí nghiệm:** README (Andy duyệt) → chạy → báo cáo + sổ cái cùng lượt.
5. **Dữ liệu:** gold không bao giờ train · không `_09` / `_14` / 50 ảnh Gold LVL trong E1–E3 · **không trích nhãn / số LineVue v1.5 (QĐ 92)** · không gọi nhãn người không chuyên là gold · không gộp số Hydro với LineVue · không chỉnh prompt / ngưỡng sau khi xem số.
6. **Số liệu:** nhãn FACT / INFERENCE / UNKNOWN + trỏ tệp / run ID / sha; ngưỡng chưa duyệt ghi PROPOSED; KTC rộng → INCONCLUSIVE.
7. **Hỏi Andy trước:** commit · push · xoá / di chuyển tệp · tiền · licence · đổi quyết định.
8. **Thay đổi lớn** (đổi kiến trúc, đổi nguồn nháp, đổi thước, đổi bộ dữ liệu) → QĐ mới + **cập nhật cùng lượt** cả bộ FINAL, SRS / kiến trúc / AIMS nếu chạm, CLAUDE.md, dòng nhắc, sổ cái (ISO 9001 Cl.7.5).

## 6. Máy giữ bộ FINAL — nhắc mỗi phiên, chặn khi lệch
| Cơ chế | Ở đâu |
|---|---|
| Con trỏ đầu tiên | `CLAUDE.md` mục "BỘ FINAL" |
| Dòng nhắc mỗi tin + thẻ nhắc đầu phiên | `docs/iso/AIMS_MANUAL.md` §8.1 (REMIND-LINE / REMIND-CARD) — trỏ bộ FINAL ALN-RPT-012 (QĐ 93) |
| Danh sách bộ FINAL + test | `configs/bo_chot.yaml` · `tests/test_bo_chot.py`: tệp tồn tại, trạng thái đúng, RPT-012 trỏ đủ, CLAUDE.md + dòng nhắc trỏ về RPT-012, thẻ nhắc không còn luật cũ |
| Danh sách cấm dùng | `configs/cam_dung.yaml` · `tests/test_cam_dung.py` (QĐ 92) |
| Chặn commit khi test đỏ | hook `scripts/hook_guard.py commit` |

## 7. Thay thế (SUPERSEDED) — giữ tệp, không xoá
| Tệp | Lý do |
|---|---|
| `Andy_Note/audit.md` · `audit_v2.md` · `audit_v3_consolidated.md` | Bản kiểm toán trung gian; phần còn đúng đã vào CONS-040 + bộ FINAL |
| `Andy_Note/ke_hoach_E1_E3.md` (+ `.html`) | Phụ lục checklist E1–E3; luật hiện hành ở CONS-040 + QĐ 91 / 93 |
| Thiết kế "model nền Hydro là nguồn nháp chính" trong CONS-028 F01 / F03 | Sửa bởi CONS-040 §4.3 |
| EXP-018 (kế hoạch S1) | Andy bác (#689) |

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.5 | 2026-11-17 | **QĐ 374** (Andy Tin #2205 / #2206 / #2208): phạm vi giai đoạn 1 = chỉ LineVue (Phương án 2) — banner đầu tệp · thứ bậc §1 (tệp 0 = SAD v1.6a + SRS v3.11) · CONS-040 banner QĐ 374 (A3 / A4 / A7 / A9 / A12 / A13-(1) không áp giai đoạn 1) · `configs/bo_chot.yaml` |
| v1.3 | 2026-11-13 | **QĐ 268**: dòng QĐ 268 (§3) — nháp Stage 1 lô 2+ = Hạng 1 (B3 chỉ RF); lưu đồ ô 5.1 (html VI / EN; ảnh png chưa sinh lại); CONS-040 v1.5 |
| v1.2 | 2026-11-07 | **QĐ 161**: dòng QĐ 161 (§3) — LineVue IoU 0,3 chính · Hydro 0,5; CONS-040 v1.4 |
| v1.1 | 2026-11-04 | **QĐ 119**: thêm dòng QĐ 119 (§3) + hiện tại (§4); CONS-040 v1.3 |
| v1.0 | 2026-11-02 | **APPROVED — QĐ 93** (Andy #724 / #725): viết lại thành **mục lục bộ FINAL** (lưu đồ · CONS-040 v1.0 + CONS-028 v1.3 · bảng kết quả · tệp này); số ô James; QĐ hiệu lực tới 93; Gate hiện tại; luật 8 (thay đổi lớn phải cập nhật cùng lượt); máy giữ bộ FINAL. Nội dung v0.2 (kiểm toán chi tiết) còn trong git |
| v0.2 | 2026-11-02 | KHOÁ QĐ 92 (Andy #720): bỏ mọi số LineVue nhãn v1.5 khỏi §0, §2.3, §4.2, §4.4, §8 |
| v0.1 | 2026-11-02 | Soạn theo yêu cầu Andy phiên 14: đề bài · QĐ hiệu lực · kiểm toán · kế hoạch E1–E3 · câu hỏi treo · luật làm việc. DRAFT |
