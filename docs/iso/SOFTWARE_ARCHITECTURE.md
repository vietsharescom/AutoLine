# SOFTWARE_ARCHITECTURE.md — Kiến trúc + thiết kế AutoLine | ISO/IEC/IEEE 42010 + 1016 | v1.6b APPROVED (v1.6b = QĐ 381 vòng đời §4c; phạm vi QĐ 374: giai đoạn 1 chỉ LineVue · kiến trúc theo QĐ 319–325)
# Version History:
# v1.6b 2026-11-18  QĐ 381 (Andy Tin #2388): + §4c Vòng đời theo thành phần — thành phần ↔ code / cấu hình ↔ giai đoạn (trạng thái một nguồn: configs/lifecycle.yaml; quy tắc AIMS §15). Không đổi kiến trúc / thuật toán.
# v1.6a 2026-11-17  QĐ 374 (Andy Tin #2205 "đồng ý chọn phương án 2"; sửa Tin #2208: lớp do khảo sát LineVue quyết, không cố định 3): PHẠM VI — giai đoạn 1 chuẩn + model chỉ LineVue (lớp theo khảo sát, hiện thấy scratch · abrasion · deposit,
#                   ranh giới theo good / anomaly khách); giữ khung cây lớp 8 + OTHER + pixel-first + hồ sơ cáp theo nguồn (ô 09);
#                   giai đoạn 2 = Hydro · cáp / khách khác · lớp hiếm · > 8 lớp đa tầng. Kết quả Hydro giữ làm tham chiếu. Thay phần
#                   "chuẩn hoá Hydro + LineVue cùng lúc" (pipeline 2 nguồn) — §1 "Phạm vi theo giai đoạn".
# v1.6  2026-11-15  QĐ 325 (Andy Tin #1693): lưu đồ v1.5 — ô 28a G1–G3 (Gold có trợ giúp không rò) · ô 15a RAG ví dụ chưa bật (chờ EXP-123) · ô 54 Bàn giao khách.
# v1.5  2026-11-15  QĐ 323 / 324 (Andy Tin #1682 / #1687 "sửa hết lại cho phù hợp"): chuẩn = cây lớp AutoLine + đặc tả đo (không Hydro) · nguyên lý QĐ 313 + 3 lớp tài liệu · K0 tri thức nền · 02a / 02b · "hiện hành vận hành ≠ đích" (nháp B) · bộ gọi lớp DINOv2 = logistic trên DINOv2 đóng băng · FID-022…025 ghi "chưa viết" · luật 1 theo cơ chế thật `leak_guard` · luật 6 theo QĐ 324 · luật 10 QĐ 316 · §4 bỏ "ngoài CVAT" (RPT-047 §2 S-a…S-c).
# v1.4a 2026-11-15  QĐ 322 (Andy Tin #1679): lưu đồ v1.2 — Gold là cổng chấm, không là điều kiện bắt đầu; giữ chỗ video Gold ô 03; ô 35a NOT EVALUABLE (§1 hàng "Tiếp nhận" + "Good enough").
# v1.4  2026-11-15  QĐ 318–320 (Andy Tin #1667 duyệt lưu đồ v1.1; Tin #1670–#1671 "chưa change kiến trúc các tài liệu"): viết lại §1 / §2 / §5 theo kiến trúc đích —
#                   chia tập theo video ngay đầu (DEV · CALIB · GOLD · tập đo công) · mọi nguồn candidate cùng chạy → Candidate Store (thay "không union ở cold start" A6)
#                   · hồ sơ sợi → GPT từ đầu · cổng VLM (GPT nay, đổi model được) · Decision Policy · mức tự động L1 / L2 / L3 theo lớp · DINOv2 gọi lớp Stage 1
#                   · good enough = 2 cổng (Gold + công người) · Stage 2 duyệt riêng. Luật 6 theo cây lớp v1.1 (QĐ 278 / 280 / 289). Bản §1–§2 cũ: lịch sử git `b15a19d`.
# v1.3a 2026-11-13  QĐ 268 (CONS-040 v1.5): nháp Stage 1 lô 2+ = Hạng 1 (B3 chỉ RF, lọc trùng IoU) — dòng nguồn nháp §2.
# v1.3  2026-11-02  QĐ 93 (ALN-CONS-040 v1.0): model nền = ứng viên chuyển miền (A3 / A4); nguồn nháp cold start = GPT, không union ở cold start (A6); kiến trúc model 4 tầng định hướng (X10); checkpoint A khoá (QĐ 92).
# v1.2  2026-10-31  QĐ 55 (Andy "ok hết", ALN-118 phần kiến trúc): T1 theo QĐ 25 — bỏ holdout Hydro (thay QĐ 15).
# v1.1  2026-10-29  QĐ 18 (Andy tin #52): luật 6 + §5 T2 bỏ lớp `other` — chỉ 7 lớp Hydro.
# v1.0  2026-10-29  **APPROVED** — Andy duyệt PA-001 (phiên ALN tin #43–#46 — source/20261029_andy_aln_duyet_pa001.md, QĐ 16). Nội dung = v0.7 (+ T1 QĐ 15). Chi tiết theo tầng (§5) điền khi viết FID.
# v0.7  2026-10-29  Phiên ALN (Andy tin #18 "Cho sửa tất cả"): QĐ 12 — nhánh dự phòng = người tự gán (§1) · §3 + luật 8 gỡ ràng buộc an toàn / luật 9 prompt khoá bằng test (ALN-REF-008 §11b) ·
#                   §5 mặc định thiết kế T2 (tìm vùng trước, gọi tên sau; detector cả ảnh vs ô = EXP — SRS-S1-008) · §4b dữ liệu đã nhập + `configs/data_sources.yaml` + `models/`.
# v0.6  2026-10-29  Phiên Claude LVL (LVL #2273): T1 gold theo QĐ 10.
# v0.5  2026-10-29  Phiên Claude LVL (LVL #2266): QĐ 8 — luật 2 DS-007, luật 5 giao khách khác.
# v0.4  2026-10-29  Phiên Claude LVL (LVL #2261): §4b K-2 chốt giữ quy ước LVL (QĐ 7) — dòng v0.3 dưới ghi "chờ Andy" là lúc đó.
# v0.3  2026-10-29  Theo góp ý kiến trúc 8 điểm (ALN-REF-003 GOP_Y_KIEN_TRUC) + QĐ 5 pipeline "C có điều kiện": 2 mức model (§1, K-1 duyệt gián tiếp qua QĐ 5);
#                   quy ước cấu hình / kho giữ như LVL (K-2 — đề xuất, chờ Andy); xếp lại module theo tầng (prep / fuse → T2); thêm anchors / class_card /
#                   cvat_client / batch_select / data_roles / promotion; luật 1 hai lớp (khoá gold + split_audit); luật 2 cổng `usage` (`train_candidate`, không `gold` — AIMS §13.2 D2, theo góp ý bản cuối `413b5947…`); luật 4 kiểm bằng test.
# v0.2  2026-10-29  Luật 2 / 5 / 6 theo SRS v0.2 (gộp train có điều kiện DATA-013; model Hydro giao Kinectrics; chỉ số chính 7 lớp Hydro).
# v0.1  2026-10-28  Kiến trúc ngắn A1 (LVL-RPT-041 §7.1): tầng theo slide James + kho dữ liệu + luật tuyệt đối. Chưa có code (`src/autoline/` rỗng) — module chép ở A3. Yêu cầu (CÁI GÌ): SRS.md.
# Chuẩn tham chiếu: ISO/IEC/IEEE 42010 (kiến trúc), 1016 (thiết kế) — khung, không xin chứng nhận.
# Hình: docs/iso/fig/ — mỗi hình phải được chèn ở đây bằng cú pháp ảnh markdown trỏ `fig/<tên>.png` (check_docs kiểm).
# ============================================================================

## 1. TỔNG QUAN
Vòng tự gán nhãn theo slide James (SRS §3): **cold start** mỗi lớp mỗi dự án → **Stage 1** (máy nháp, người xác nhận) → **Stage 2** (model học nhãn đã xác nhận, retrain khi đủ, giữ khi tốt hơn). Mục tiêu (QĐ 107 / 119): **tự động gán nhãn cao nhất** — máy điền sẵn box + lớp (+ mask), người chỉ xác nhận / sửa / kiểm mẫu; thước đo = chất lượng trên Gold **và** công người / ảnh. Một **dự án** = một `project_id` (đầu tiên: `autoline` — LineVue). **Chuẩn = cây lớp AutoLine + bảng đặc tả có đo (REF-018 V3), chung cho máy và người; Hydro không phải chuẩn** (QĐ 324, thay QĐ 279 phần "chuẩn = Hydro").

**Nguyên lý (QĐ 313):** *tiêu chuẩn kỹ thuật là thông số dẫn đường và thước đo, không phải giới hạn học của model.* Kiến trúc **đi từ pixel, chưa cần biết lớp**: tìm chỗ (1 lớp) → đo đặc tính → gọi tên theo cây lớp → người xác nhận → model học thêm, vượt luật cố định nhưng **không tự định nghĩa lại lỗi** → Gold độc lập kiểm tiến bộ. Bộ lớp hiện 8 + OTHER, **tăng / giảm theo khách** sau khảo sát (QĐ 285).

**Ba lớp tài liệu** (để kiến trúc không đổi theo từng EXP): **Architecture** = tệp này (thành phần · vai trò · luồng · luật bảo vệ dữ liệu, không ngưỡng / số) · **Specification** = cây lớp (`configs/taxonomy/`) · REF-018 V3 (Phần A định nghĩa · B Annotation Spec V4 · C máy đo · D quyết định) · hồ sơ cáp · **Implementation** = FID · README EXP · code · YAML · test. Phase 1 = một người dùng, một lệnh (SRS-P1-001).

**Phạm vi theo giai đoạn (QĐ 374, 17/11):** kiến trúc dưới là **đích chung**, nhưng **giai đoạn 1 chỉ áp cho LineVue** — chuẩn (định nghĩa · số đo · ngưỡng "là lỗi") và model chỉ từ dữ liệu khách; **số lớp / loại / tên lớp do khảo sát cụ thể trên LineVue quyết định** (Andy Tin #2208 — scratch · abrasion · deposit là các lớp hiện đã thấy, không cố định); ranh giới lỗi ↔ chấp nhận theo good / anomaly của khách; vết lớp khác không xoá → "khác → người xem". **Giai đoạn 2:** Hydro (mốc chấp nhận, pipeline 2 nguồn) · loại cáp / khách khác · lớp hiếm · > 8 lớp đa tầng. Ô 09 hồ sơ cáp + Sổ đặc tính theo nguồn giữ nguyên để mở rộng không làm lại; số Hydro đã đo = tham chiếu.

**Kiến trúc đích hiện hành = lưu đồ v1.5, 54 ô + 02a / 02b / 15a / 28a / 35a / K0 (QĐ 319 · 320 · 322 · 323 · 324 · 325)** — nguồn: [KIEN_TRUC_DICH_QD319.mmd](../records/Andy_Note/KIEN_TRUC_DICH_QD319.mmd) · giải thích: [RPT-046 §4a / §4a.1](../records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md).

![Kiến trúc đích AutoLine v1.1 (QĐ 319 / 320)](../records/Andy_Note/KIEN_TRUC_DICH_QD319.png)

| Khối (ô lưu đồ) | Làm gì | Thiết kế / căn cứ |
|---|---|---|
| **K0 · Tri thức nền** | kho có phiên bản: chuẩn (cây lớp + REF-018 V3) · Hydro GT (tìm chỗ không lớp · mẫu đo · định nghĩa tham chiếu — **không** chuẩn lớp / Gold / cỡ box) · nhãn LineVue đã xác nhận · thư viện hồ sơ cáp · checkpoint RF · bộ gọi lớp. Nối → 08 / 09 / 10 / 17, ⇢ 47 (gộp Hydro = nhánh thử) | QĐ 323 / 324 · `configs/data_sources.yaml` |
| **0 · Tiếp nhận + vai trò data** (01–07) | ảnh khách / loại cáp **mới** (lô Stage 1 vào ô 39) → hash · manifest · video ID → **02a EDA lọc trùng khung** (QĐ 227) → **02b chuẩn hoá ảnh** (cắt dải cáp, che thước, tô nền — FID-003) → **nhóm theo video, gán vai trò**: DEV (**bắt đầu vận hành ngay, không cần Gold**) · CALIBRATION · **tập đo công** (Kinectrics) · **giữ chỗ video Gold trước khi ai xem nháp** (không đủ video độc lập → "Gold: chưa có", không ép đủ 4 tập). **GOLD v1 vẽ khi cần chấm cổng**, độc lập theo V4, không train. Nhãn người sửa từ nháp = dữ liệu phát triển, không phải Gold | QĐ 319 · **QĐ 322** (thay QĐ 57 mục 1–2) · V3 kiểm kê (QĐ 293–295) |
| **Khai lớp** (08) [J1-1] | Class Card + prompt có phiên bản; tên lớp = cây lớp AutoLine; khách / miền mới khởi động từ định nghĩa sơ bộ + so hồ sơ (QĐ 314 / 315) | FID-014 · `configs/taxonomy/canonical_classes_v0.1.yaml` (taxonomy 1.1.0) |
| **Hồ sơ cáp / miền** (09) | đo **nền** 1 lần / ảnh: bề rộng sợi, hướng sợi, màu, nhám → so thư viện K0 → MATCH / NEAR / OOD / COLD_START; CALIBRATION (05) hiệu chỉnh ngưỡng / profile. Chỉ chỉnh mức tin / ngưỡng / cờ — **không tắt nguồn candidate**. **Hồ sơ sợi đưa vào GPT từ đầu** (Discovery + prompt gọi tên) | FID-024 / 025 **(chưa viết)** · QĐ 320 / 323 |
| **Tìm chỗ** (10–13) [J1-3] | **mọi nguồn cùng chạy**: RF-DETR 1 lớp (checkpoint từ K0, giữ toàn bộ box) + pixel lệch nền + **GPT Discovery** (cold start luôn · Stage 1 chỉ OOD / audit) → **Candidate Store**: `candidate_id` · box · nguồn · lineage · gộp trùng · không xoá vì điểm thấp · 5 loại box tách tên `rf_proposal_box` / `pixel_candidate_region` / `tight_box` / `review_roi` / `training_box` | FID-023 **v0.1 DRAFT** · QĐ 313 / 319 (thay "không union ở cold start" CONS-040 A6) |
| **Đo đặc tính** (14–15) | trong từng box, chuẩn hoá theo nền (đơn vị sợi) → Feature Card; trạng thái đặc tính theo **7 bậc Sổ đặc tính** (QĐ 337; bộ tên cũ đã bỏ) theo lớp × miền × cáp; quyền dùng từng đặc tính theo REF-018 V3 Phần D (loại box chỉ khi OPERATIONAL_VALIDATED) | FID-024 / 025 **(chưa viết)** · REF-018 V3 · QĐ 297 |
| **RAG ví dụ** (15a) — **chưa bật** | 3 ví dụ đã người xác nhận giống nhất (video khác) + dòng đặc tả lớp ứng viên → prompt gọi tên; bật chỉ khi EXP-123 ĐẠT; cùng kho K0 với bộ gọi lớp → 1 phiếu | QĐ 325 · SRS-KT-014 · EXP-123 (DRAFT) |
| **Gọi tên** (16) [J1-3] | **cổng VLM** (GPT nay, Qwen / model khác sau — đổi adapter, không đổi pipeline): tên khoá enum cây lớp v1.1; 1 request / ảnh; log + ngân sách USD; mặc định cấu hình A (ảnh sạch), B chỉ thay khi A/B chứng minh | **[FID-026](../features/ALN-FID-026_20261115_CONG_VLM_GOI_TEN.md)** · QĐ 318 |
| **Decision Policy** (17) | bảng luật gộp GPT · **bộ gọi lớp DINOv2** (logistic trên DINOv2 đóng băng + đặc tính; chỉ khi K0 có bộ đã train cùng miền) · đặc tính VALIDATED → 1 trạng thái / box; không bỏ phiếu ngầm; nguồn không độc lập = 1 phiếu | FID-026 §3.4 / §3.5b |
| **Mức tự động theo lớp** (18–24) | **L1** REVIEW (tên máy chỉ gợi ý, người chọn lớp) · **L2** PREFILL (máy điền sẵn, người bấm xác nhận / sửa) · **L3** tự chấp nhận, người kiểm mẫu ngẫu nhiên + gold cài ẩn · CONFLICT / UNCERTAIN / NO_OPINION → người. Hiện trạng 15/11: **mọi lớp L1** | QĐ 119 · QĐ 320 mục 3 · `cong_lop.yaml` (FID-026 §3.5) |
| **Người xác nhận** (25–27) [J1-4] | xác nhận / sửa lớp / sửa box / vẽ thêm, log thao tác + giây · nhãn ra = dữ liệu phát triển, **không phải Gold** · SAM 3 tuỳ chọn, **sau** người xác nhận (box đã duyệt → mask) | FID-022 **(chưa viết)** |
| **Good enough** (28–38) [J1-5] | đóng băng cấu hình có phiên bản → **vẽ Gold (28a) trên video giữ chỗ theo V4 với G1 thước đo · G2 hai lượt · G3 nguồn gợi ý ngoài hệ đang chấm** (QĐ 325) → chạy trên **Gold** (cổng 1 chất lượng: recall candidate · box · lớp theo từng lớp · n · CI; lớp hiếm thiếu mẫu = INCONCLUSIVE) **và** trên **tập đo công** (cổng 2: giây / ảnh + thao tác) → đạt **cả 2** = PASS · FAIL → sửa trên DEV, không sửa Gold v1 · INCONCLUSIVE → video mới → GOLD v2 · **NOT EVALUABLE** (ô 35a, chưa có Gold hợp lệ) → không tự PASS, tiếp tục vận hành có người xác nhận, không lên Stage 1 | QĐ 319 · QĐ 322 · QĐ 316 |
| **Stage 1** (39–44) [J2-1…5] | lô mới → RF + pixel candidate · GPT gọi tên (Discovery chỉ OOD / audit) → đặc tính + **bộ gọi lớp DINOv2** (dùng bộ đã train — EXP-118, cổng 2 bước QĐ 304 / 306) → Decision Policy → người xác nhận; chỉ lớp đã lên L2 mới điền sẵn | QĐ 304 / 306 / 320 |
| **Bàn giao** (54) | chỉ khi ô 53 đạt: cấu hình đóng băng + kết quả Gold một lần + mức tự động từng lớp + công người + hướng dẫn (tiếng Anh) | QĐ 325 · SRS-KT-013 |
| **Stage 2** (45–53) [J2-6…10] — **duyệt riêng** | **vòng học có đặc tả (QĐ 313):** tách Validation Stage 2 theo video (không phải Gold) → **kiểm nhãn trước train bằng đặc tả** (gắn cờ, không tự xoá; OTHER = vùng âm QĐ 286) → train RF-DETR 1 lớp + **train lại bộ gọi lớp** (logistic; DINOv2 giữ đóng băng) chỉ trên nhãn đã người xác nhận → draft → cổng VLM xử lý conflict / uncertain / lớp mới → người → retrain có kiểm soát, chọn model chỉ trên Validation · Gold chỉ đánh giá cuối khi đã đóng băng | QĐ 313 / 319 · ALN-322 (cần README + QĐ) |

**Hiện hành vận hành ≠ kiến trúc đích (Copilot điểm 2).** Code đang chạy thật = **nháp B** (`configs/stage1_nhap.yaml` `loai: hang1_b_qd311`, `scripts/stage1_lo.py`): RF-DETR 1 lớp `p23_hydro1_s0` + NMS IoU 0,5 + top-7 hiện trước, box còn lại lưu `box_diem_thap` (không xoá), **GPT tắt, không gọi lớp, chưa có pixel candidate / Candidate Store / cổng VLM / Decision Policy** (QĐ 268 / 311). Các khối đích bật **dần**, mỗi khối khi FID của nó APPROVED + EXP đo đạt (QĐ 109) — không coi lưu đồ là đã triển khai.

**Model (cập nhật từ "2 mức" QĐ 5 / QĐ 93):**
| Model | Vai | Ghi chú |
|---|---|---|
| RF-DETR 1 lớp (`p23_hydro1`) | lưới vét candidate (không gọi lớp) | train local RTX 2060 (QĐ 201); giữ khi tốt hơn trên Gold dự án (ACC-01) |
| GPT (qua cổng VLM) | Discovery + gọi tên | QĐ 318: trước mắt GPT; mọi lượt chạy có README + ước USD, hỏi Andy trước khi tiêu tiền |
| Qwen / model miễn phí | adapter cổng VLM, sau | cùng schema, chấm cùng thước (FID-026 §3.6) |
| Bộ gọi lớp: logistic trên DINOv2-small **đóng băng** + đặc tính | phiếu gọi lớp Stage 1; Stage 2 **train lại phần logistic** (DINOv2 không train) | chỉ khi có nhãn cùng miền (K0); cáp mới hoàn toàn: không có ở cold start (QĐ 317 / 320) |
| SAM 3 | mask từ box đã duyệt | tuỳ chọn, sau người xác nhận |

Checkpoint A (RF-DETR trên nhãn LineVue v1.5): **khoá QĐ 92**. Nhánh dự phòng = người tự gán.

*Đã thay (giữ để truy vết):* "cold start = GPT zero-shot, không union / cascade" (QĐ 93, CONS-040 A6) → nay mọi nguồn cùng chạy + lineage (QĐ 319) · "GPT không làm nguồn nháp chính, trần ~2 box / ảnh" (§5 cũ) → GPT Discovery là một nguồn candidate có ngân sách · "model nền = ứng viên chuyển miền" (QĐ 93 A3 / A4) → RF-DETR 1 lớp là lưới vét · "2 mức model nền / dự án" (QĐ 5) → bảng model trên. Bản đầy đủ cũ: git `b15a19d`.

## 2. CÁC TẦNG
| Tầng | Ô lưu đồ | Làm gì | SRS | Module (`src/autoline/` hiện có · *dự kiến*) |
|---|---|---|---|---|
| T0 Dữ liệu + cấu hình | 01–03 · K0 | kho `data/raw/<nguồn>/` + manifest sha256 có `usage`; cấu hình dự án; EDA lọc trùng (02a); chuẩn hoá ảnh / dải cáp (02b); kho tri thức nền K0 | SRS-DATA-005…013, SRS-P1-003, SRS-CS-001 | `manifest` `data` `provenance` `normalize` `dai_cap` `prep` |
| T1 Chia + Gold | 03–07 · 38 · 53 | **chia theo video ngay đầu** (DEV · CALIB · GOLD v1 · tập đo công); gold khoá sha256, chặn khỏi train; gold v2 khi INCONCLUSIVE | SRS-CS-002, CS-003, CS-009, DATA-012, NFR-006 | `leak_guard` · *`split` `split_audit` `gold`* |
| T2a Khai lớp + hồ sơ | 08–09 | cây lớp v1.1 + class card + prompt có phiên bản · hồ sơ cáp / miền (bề rộng / hướng sợi) | SRS-CS-001…004 | `canonical_taxonomy` `taxonomy` `classes` `declare` `be_rong_soi` |
| T2b Candidate | 10–13 · 40 | RF + pixel + GPT Discovery → Candidate Store (lineage, gộp trùng, không xoá) | SRS-S1-001…004 | `geometry` · *`candidate_store` (FID-023)* |
| T2c Đặc tính | 14–15 · 41 | đặc tính trong box chuẩn hoá theo nền, **theo `feature_id` + trạng thái 7 bậc + `quyen_dung` của [Sổ đặc tính REF-018 V3](../records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)** (QĐ 336 / 337; phiếu Decision Policy chỉ khi ≥ THRESHOLD_VALIDATED — `vlm_gateway.co_tham_quyen`) | SRS-S1-005 · SRS-KT-004 | `ref018_v3` `tieu_chuan` · *FID-024 / 025* |
| T2d Gọi tên + Decision Policy | 16–24 · 41 | cổng VLM · Decision Policy · DINOv2 (Stage 1) · mức tự động theo lớp | SRS-CS-001, SRS-S1-005 | `g5` (gọi tên theo thuộc tính, FID-014) · *`vlm_gateway` (FID-026)* |
| T2e Người xác nhận | 25–27 · 42–43 | màn xác nhận / sửa, log giây · SAM 3 sau người | SRS-P1-006 | `stage1` (đếm thao tác / giây, FID-009) `masks` `mask_obb` · *FID-022* |
| T3 Good enough | 28–37 | đóng băng · chấm Gold · đo công trên tập đo công · 2 cổng | SRS-CS-005…007 | `score` `tim_vung` (chấm tìm vùng) `stats` (KTC bootstrap) · *đo công (FID-022)* |
| T4 Stage 2 | 45–53 | validation Stage 2 · kiểm nhãn trước train · train / retrain có kiểm soát (duyệt riêng) | SRS-S2-001…004, SRS-DATA-013 | *`batch_select` `data_roles` `promotion` `stage2*`* |
| T5 Pipeline | toàn bộ | một lệnh nối T0–T4, ghi lượt chạy | SRS-P1-001…003 | *`monitor`* |

Chép từ LVL: [SO_KE_THUA.md](../records/SO_KE_THUA.md). Module in nghiêng = chưa có tệp.

## 3. LUẬT TUYỆT ĐỐI (ABSOLUTE RULES)
**QĐ 275 (Andy Tin #1362, 2026-11-13) — chỉ luật 1 (gold không train) là chặn thật; luật 2 phần "nhãn LineVue v1.5" theo QĐ 92 giữ.** Luật 3–9 là **cách làm nên theo** — lệch thì cảnh báo + ghi lại, không dừng việc; licence ở luật 5 **không cần rà** (ghi nguồn khi biết). `leak_guard.preflight`: mã R20 / R23 / R25 / R29 / R31 + mọi lỗi nhắc gold + thiếu bằng chứng khi train → dừng; mã khác → `WARN`, làm tiếp.
1. **Gold không bao giờ vào train.** **Cơ chế đang có (15/11):** `src/autoline/leak_guard.py` — `gold_lock` (khoá danh sách ảnh / video gold theo sha256) + `gold_hit` (mã **R20**: ảnh / crop / video trùng gold → dừng) + `preflight` trước lệnh train / chấm; test `tests/test_leak_guard.py` · `tests/test_leak_guard_e3.py` (FID-013, SRS-CS-011). Video **giữ chỗ cho Gold** (ô 07) phải vào `gold_lock` ngay lúc giữ chỗ (QĐ 322). *Cơ chế LVL dự kiến chép (`store` / `gold.read_for_scoring` / `GOLD_KEY` / `IsolationError` / `split_audit`) **chưa có trong `src/`** — bản trước của luật này ghi nhầm là đã có test.*
2. **Lệnh train chỉ nhận nguồn có `usage` chứa `train_candidate` và không chứa `gold`** (giá trị theo AIMS §13.2 D2) trong manifest; thiếu / sai → lỗi, không cảnh báo — đây là cổng thay cho "cấm gộp" (SRS-DATA-013 điều kiện (a)–(f); nhãn LineVue chưa chấm lại theo Hydro **không** được gán `train_candidate`; DS-007 quyền đã duyệt — QĐ 8 — gán khi có dữ liệu + quy đổi).
3. **Nhãn Hydro chỉ đọc** — không ghi đè; khác ý → sổ bất đồng (SRS-DATA-002).
4. **Không đường dẫn cứng** tới dự án khác (`D:\LineVue_Label`, `D:\Auto_Label`, `projects/linevue`) trong code — đường dẫn vào qua cấu hình / manifest (SRS-NFR-003, SRS-NFR-004). **Kiểm bằng test:** grep `LineVue_Label` / `Auto_Label` / `projects/linevue` / `lvl` trong `src/` + `configs/` = 0 (danh sách kiểm 5 mục, AIMS §13.4) — viết test khi chép đợt 3a.
5. Mỗi model ghi **sổ nguồn dữ liệu + licence + phiên bản kho**; model có dữ liệu Hydro ghi attribution Hydro-Québec (SRS-NFR-001) và **được giao Kinectrics và khách khác** (QĐ 161, QĐ 3, QĐ 8); sổ licence ghi đủ nghĩa vụ (ghi nguồn, SAM License).
6. **Chuẩn lớp = cây lớp AutoLine + bảng đặc tả có đo** (QĐ 324; `configs/taxonomy/canonical_classes_v0.1.yaml` taxonomy 1.1.0 · REF-018 V3): 8 lớp lỗi (LONG_SCRATCH · ABRASION · CRUSHED · BENT · SPACED · BROKEN · WELDED · DEPOSIT) + **OTHER** (gom ngoài-lỗi, QĐ 280; **train = vùng âm** QĐ 286) + NON_DEFECT; **UNCERTAIN là trạng thái**. Bộ lớp **tăng / giảm theo khách** sau khảo sát (QĐ 285). 7 lớp Hydro chỉ là **ánh xạ nguồn** (`source_class_mapping`); số chấm riêng trên Hydro (nếu cần) theo 7 nhãn gốc. *Thay QĐ 18 "không có other" và QĐ 279 phần "chuẩn = Hydro".* (SRS-DATA-001 / 002)
7. Nhãn xuất mang `project_id` + ontology + nguồn + bảng quy đổi (tên nguồn → đích) (SRS-NFR-005, SRS-NFR-007).
8. **Gỡ ràng buộc an toàn** (AIMS E12, ALN-REF-008 §11b(3)): đổi hành vi = **thêm tham số có mặc định giữ hành vi cũ** (vd IoU của `score` thành tham số, mặc định 0,5 theo E10); cấu hình mới = phiên bản mới + EXP mới; test cũ phải còn xanh.
9. **Prompt gửi model khoá bằng test snapshot** (ALN-REF-008 BH-P5): chuỗi gửi đi đúng câu chữ đã duyệt (SRS-CS-004), không chứa ghi chú `#` của yaml.
10. **Máy không tự** (QĐ 316, SRS-KT-010): chọn Qwen 2B / 4B · lên Stage 1 vì vài chục mẫu · lấy gold 20–30 ảnh làm nghiệm thu cuối · áp toàn bộ ngưỡng hồ sơ cũ cho data mới · tự khai lớp mới · tự loại box theo hồ sơ · train RF mới khi chưa có README duyệt. Nhãn máy chưa người xác nhận **không vào train** (QĐ 313).

## 4. NGOÀI PHẠM VI KIẾN TRÚC
Deploy, nhiều người dùng. *(Bản trước còn "giao diện riêng ngoài CVAT" — bỏ: màn người xác nhận / vẽ Gold có thể là trang HTML riêng — FID-022, V4 Bước 0; QĐ 192 không bắt buộc CVAT.)*

## 4b. CODE Ở ĐÂU
| Đường dẫn | Nội dung |
|---|---|
| `src/autoline/` | package Python (namespace `autoline`, khai trong `pyproject.toml`) — 22 module (15/11), xếp theo tầng ở §2; module chép từ LVL ghi ở [SO_KE_THUA.md](../records/SO_KE_THUA.md) |
| `scripts/` | công cụ quy trình: `check_docs` · `hook_guard` · `session_digest` · `run_exp` · `progress` |
| `configs/pipeline_map.yaml` | bản đồ tầng / bước + kế hoạch (nguồn cho `scripts/progress.py`) |
| `configs/projects/<project_id>.project.yaml` | cấu hình dự án (lớp, prompt, ngưỡng) — **giữ quy ước LVL** (`pipeline.open_project` đọc đây — V0 `src/lvl/pipeline.py:987`) → ít sửa code; **K-2 chốt — QĐ 7** (tạo ở A4) |
| `projects/<project_id>/{data, gold, preds, scores, models, cache, logs, reports, state, split}` | kho theo dự án của `ProjectStore` (giữ quy ước LVL; ngoài git trừ cấu hình nhỏ) — tạo ở A3 / A4 |
| `tests/` | test công cụ + test code |
| `data/raw/<nguồn>/` · `models/` (ngoài git) | dữ liệu + model đã **nhập** (chép, không trỏ — AIMS D1), mỗi nguồn một `manifest_sha256.json`; danh mục ở `configs/data_sources.yaml` (ALN-DS-001…006, SAM 3, baseline A, **bộ nhãn `bo_nhan`**) → bảng người đọc **[DATASET_TABLE.xlsx](../../data/DATASET_TABLE.xlsx)** (QĐ 336). Code đọc đường dẫn **và tệp nhãn** qua đây, kiểm sha (AIMS §13.2 D6, CA-052); không ghi cứng `D:\Auto_Label` / `D:\LineVue_Label` / `runs/*/cvat/*_khoa_*.json` (luật 4) |
| `configs/ref018_v3/*.yaml` → **[Sổ đặc tính ALN-REF-018 V3](../records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)** (`scripts/ref018_v3.py --excel`) | **đặc tả một nguồn** (QĐ 336, AIMS D7): định nghĩa lớp (A) · vẽ box (B) · đặc tính `feature_id` + trạng thái 7 bậc (C) · việc được dùng (D) · từ điển + họ công thức (E). Mọi FID / EXP / prompt đọc đặc tính từ đây |
| Kế hoạch chép module | [SO_KE_THUA §A3](../records/SO_KE_THUA.md) (đợt 3a / 3b / 3c / 3d / không chép — theo ALN-RPT-002 PL-A, 48 module LVL) |

## 4c. VÒNG ĐỜI THEO THÀNH PHẦN (QĐ 381 — PILOT → BUILD → OPERATE → IMPROVE → RELEASE)
Giai đoạn hiện tại của từng thành phần **chỉ ghi ở `configs/lifecycle.yaml`** (máy kiểm `tests/test_lifecycle.py`); quy tắc chuyển + quyền: AIMS §15. Bảng dưới chỉ nối thành phần ↔ code / cấu hình (không lặp giai đoạn):
| `lifecycle.yaml` id | Thành phần (ô lưu đồ) | Code | Cấu hình đọc lúc chạy |
|---|---|---|---|
| `stage0_nhap` | nháp B: dải cáp → RF-DETR → NMS → top 7 (ô 02b · 10 · 13) | `scripts/stage1_lo.py nhap` | `configs/stage1_nhap.yaml` |
| `do_dac_tinh` | SAM 3 tách vết + 17 chỉ tiêu (ô 14) | `experiments/ALN-EXP-140_…/do_vet_v4.py do_full_v5` | `configs/ref018_v3/` |
| `goi_lop` | gọi lớp DINOv2 + chỉ tiêu + chặn ABRASION (ô 17) | `goi_lop_full.py` · `src/autoline/ap_chuan.py lop_sau_chan` | `configs/chuan_v02_khoa.yaml` `bo_goi_lop` · `buoc_3_lop` |
| `luat_la_loi` | "là lỗi" 3 vùng QĐ 380 (ô 17) | `src/autoline/ap_chuan.py vung_ba` | `configs/chuan_v02_khoa.yaml` `buoc_2_ba_vung_tam` |
| `stage1_xac_nhan` | người xác nhận theo lô (ô 25 · 26) | `scripts/stage1_trang.py` · `scripts/trang_duyet_b10.py` | `runs/STAGE1/lo_<LO>/` + registry `configs/data_sources.yaml` |
| `stage2_train` | train RF-DETR từ nhãn Stage 1 (Stage 2) | — (PILOT) | — |
| `nghiem_thu` | Gold v2 video mới, 2 cổng (ô 28a · 35a) | — (PILOT) | `configs/gold_registry.yaml` |
## 5. THIẾT KẾ CHI TIẾT THEO TẦNG (điền khi viết FID)
### Mặc định thiết kế đã biết trước FID (ALN-REF-008 §11b / §11c — bài học LVL; FID chi tiết hoá, không đổi lặng lẽ)
| Tầng | Mặc định | Căn cứ |
|---|---|---|
| T2b / T2d | **Tìm chỗ trước, gọi tên sau:** candidate 1 lớp `defect` từ mọi nguồn → cổng VLM gọi tên theo `candidate_id`, **không vẽ lại box**; tên khoá enum cây lớp v1.1 | SRS-S1-005 · BH-L1 / L2 · FID-026 §3.1–3.2 |
| T2d | Prompt VLM trung tính + "Only consider the cable itself…"; không câu lọc ngầm; hồ sơ sợi (bề rộng / hướng) được đưa vào prompt (QĐ 320) | SRS-CS-004 · §11b |
| T2b / T2e | Prompt cho SAM 3 / GPT Discovery bằng **box** (không điểm) | SRS-CS-005 · BH-X2 · FID-026 §3.1 |
| T2b | Cách nhìn ảnh của detector (cả ảnh / ô dải cáp độ phân giải gốc) = **EXP, không mặc định** | SRS-S1-008 · BH-X1 |
| T2b / T2d | **[QĐ 318 / 319] GPT = một nguồn candidate (Discovery, có ngân sách / ảnh) + người gọi tên qua cổng VLM**; Qwen / model miễn phí = adapter sau, nạp tuần tự / NF4 trên GPU 6 GB. *Thay "GPT không làm nguồn nháp chính, trần ~2 box / ảnh".* | QĐ 318 / 319 · SRS-P1-005 / 006 |
| T2d | Không trạng thái nào tự thành nhãn khi lớp còn L1; PREFILL chỉ cho lớp đã qua cổng L2 | QĐ 119 · FID-026 §3.4–3.5 |
| T0 / T1 | Cắt dải cáp trước mọi nguồn nháp; **chia theo video ngay đầu** (DEV · CALIB · GOLD · tập đo công) + kiểm giao nhau theo **video + vết** | SRS-DATA-006 · CS-003 · BH-D1 / D3 / M9 · QĐ 319 |
