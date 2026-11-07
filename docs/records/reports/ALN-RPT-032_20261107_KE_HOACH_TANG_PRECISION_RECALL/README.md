# ALN-RPT-032 — Kế hoạch dự kiến tăng precision + recall nháp LineVue · chuẩn chung sáng 07/11 triển khai khi nào, có hiệu quả không
ID: ALN-RPT-032 | Version: v1.0 | Status: APPROVED (QĐ 165 — Andy "duyệt" kế hoạch gộp [ALN-CONS-054](../../consultations/ALN-CONS-054_20261107_CONSULTATION_REPORT_TONG_HOP_KE_HOACH_PRECISION_RECALL.md) §4 = §3A dưới đây) | Date: 2026-11-07
Truy vết: SRS-CS-004 (tìm vùng) · SRS-S1-004 · QĐ 119 (tự động hoá cao nhất, thước = công người) · QĐ 161 (LineVue IoU 0,3 chính) · QĐ 164 (gộp 0,5 sợi) · [ALN-RPT-029](../ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) (B1–B4, APPROVED) · [ALN-EXP-044](../../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) · [ALN-EXP-043](../../../../experiments/ALN-EXP-043_20261107_DINOV2_TREN_NHAN_ANDY/README.md) · [ALN-CONS-051](../../consultations/ALN-CONS-051_20261107_CONSULTATION_REPORT_DANH_GIA_GPT_CHUAN_LOI_CHUNG.md) · [ALN-CONS-052](../../consultations/ALN-CONS-052_20261107_CONSULTATION_REPORT_TONG_HOP_EXP043_DINOV2.md) · bước pipeline 5 → 8
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 0

Yêu cầu Andy (phiên 27, nguyên văn): *"chuẩn chung sáng nay khi nào triển khai? hay không hiệu quả? báo cáo dự kiến toàn bộ kế hoạch cải tiến precision và tăng recall"*.
Báo cáo này là **kế hoạch dự kiến** — chưa phải QĐ. Mỗi thí nghiệm trong đây vẫn cần README riêng được Andy duyệt (QĐ 109). Thời gian là **ước lượng (V3)**, giả định Andy làm 1–2 giờ / ngày.

## 0. Trả lời nhanh
| Câu hỏi | Trả lời |
|---|---|
| Chuẩn chung sáng nay là thử nghiệm nào? | **Chuẩn lớp chung** (Hydro + LineVue): [EXP-043](../../../../experiments/ALN-EXP-043_20261107_DINOV2_TREN_NHAN_ANDY/README.md) (DINOv2 trên 702 box nhãn Andy) → **B1** chuẩn lớp v1 (ALN-195). Sáng nay mới có kế hoạch + tư vấn GPT / Copilot (CONS-050 / 051 / 052); **chưa chạy gì**. |
| Khi nào triển khai? | Dự kiến **QĐ chuẩn lớp v1 khoảng 15–17/11**: EXP-043 v0.2 (duyệt → chạy, ~1 phiên) · Andy gán lại mù 100 box (**14/11**, cách 7 ngày) · B1 viết chuẩn (~1 phiên + 30–60 phút Andy) → QĐ. |
| Có hiệu quả cho precision / recall không? | **Chuẩn lớp chung không trực tiếp tăng P / R** của nháp hiện tại: model nháp là RF-DETR **1 lớp** (chỉ tìm vết, không gọi tên). Chuẩn lớp chung tác động **gọi tên đúng lớp** + **khách mới**. Phần chuẩn chung **có** tác động P / R là **chuẩn vẽ box** — đã làm: **0,5 sợi** (QĐ 164) đo được trên Q4 P@0,3 +0,035 · R@0,3 +0,036 · thao tác −17 %. → Không bỏ chuẩn lớp, nhưng **không để nó chặn** việc tăng P / R. |
| Kế hoạch P / R | 4 luồng song song (§3): **F** giảm box sai thật · **T** tăng box đúng hình · **D** thêm dữ liệu LineVue + train lại · **M** thước đo công bằng. Luồng **L** (chuẩn lớp) chạy song song, không chặn. |

## 1. Hiện trạng — số đang có (V0, đều ở thước nhãn Andy)
| Nguồn | Tập | P | R | Ghi chú |
|---|---|---|---|---|
| Nháp U2 (GPT + RF-DETR Hydro 1 lớp) — chưa gộp | Q4 30 ảnh | **0,113** @ 0,3 | **0,388** @ 0,3 | thao tác người **5,91 / ảnh** (kéo 0,79 · xoá 4,79 · vẽ thêm 0,33) — EXP-044 |
| + gộp 0,5 sợi (QĐ 164) | Q4 | **0,148** @ 0,3 | **0,424** @ 0,3 | thao tác **4,90 / ảnh** (kéo 0,64 · **xoá 3,84** · vẽ thêm 0,41) |
| RF-DETR khởi tạo Hydro 1 lớp, học ~20 ảnh pilot (out-of-fold) | pilot | 0,28 @ 0,3 | 0,56 @ 0,3 | RPT-017 — số "56 % / 25 %" Andy nhớ |
| Nháp U2 trên gold E3 | E3 20 ảnh | — | — | 142 box: 23 khớp @ 0,5 · **47 kéo sửa** (đúng chỗ, sai hình) · **59 cần xoá** (FP thật) — EXP-033 |
Tiêu chí bàn giao đề xuất (RPT-029 §8, đã duyệt kế hoạch): R tâm ≥ 0,90 · **precision thật ≥ 0,60** · công người ≤ 50 % vẽ tay · lớp nhóm đúng ≥ 0,85. **Khoảng cách tới đích còn rất lớn ở precision.**

## 2. Vì sao precision / recall thấp — 4 nguyên nhân (theo số)
| # | Nguyên nhân | Bằng chứng | Tác động |
|---|---|---|---|
| N1 | **FP thật**: bụi / bẩn, bóng, khe sợi, kết cấu, phụ kiện (bu-lông, kẹp) | Q4 sau gộp còn **3,84 box xoá / ảnh** (≈ 78 % thao tác); L01 Andy loại 10 box: **dirt 8** · background 1 · texture 1; EXP-041: model Hydro trên cả ảnh bắn bu-lông / kẹp | **Precision** — lớn nhất |
| N2 | **Đúng chỗ, sai hình** (cắt / gộp vết dài khác người vẽ) | E3: 47 / 142 box kéo sửa; 82 % nằm trên vết dài (EXP-034) | P và R @ IoU — **đã giảm một phần** bằng 0,5 sợi + IoU 0,3 |
| N3 | **Model học quá ít ảnh LineVue** (~20 ảnh pilot) | RF-DETR Hydro chạy thẳng LineVue hỏng (EXP-020 / 041); có ~20 ảnh LineVue: khởi tạo Hydro R @ 0,3 0,56 vs COCO 0,35 (RPT-017 — tác dụng khởi tạo, không phải số ảnh) **[sửa 07/11]** | **Recall** và P |
| N4 | **Thước chưa nhất quán** (vết thật chưa vẽ · nhãn vi phạm luật gộp 20–29 % · E3 / Q4 vẽ khác nhau) | EXP-044: nhãn người vi phạm 0,5 sợi 9 / 31 (Q4); EXP-041: 35 / 76 box "không trúng" chưa xem; E3 box dài ~145 vs Q4 ~292 px | số P / R **đo sai lệch** — có thể thấp hơn thực |

## 3A. KẾ HOẠCH HIỆN HÀNH (QĐ 165) — 8 giai đoạn, gộp tư vấn Copilot · Grok · GPT ([CONS-054](../../consultations/ALN-CONS-054_20261107_CONSULTATION_REPORT_TONG_HOP_KE_HOACH_PRECISION_RECALL.md) §4)
Thay §3 / §4 / §6 bên dưới (giữ làm lịch sử v0.1). Thời gian **4–6 ngày làm việc** (V3, không cam kết cứng).

| Giai đoạn | Việc | Mã | Công người (ước) | Cổng / ghi chú |
|---|---|---|---|---|
| **0 — M0** | Khoá protocol vẽ v1: gộp 0,5 sợi · khi nào tách · định nghĩa TP / FP / FN / bất định · luật ảnh âm · chia video · khoá đường cơ sở (baseline) U2 + gộp | ALN-202 | 1–2 giờ (Claude soạn, Andy duyệt) | song song giai đoạn 1 |
| **1 — F1 + FN audit** | Trang 2 tầng (trạng thái box → nguyên nhân N01–N10; "vết thật chưa vẽ" tách khỏi FP) · mù nguồn · trộn ảnh sạch · box âm có sẵn + box "xoá" / vết sót trên E3 / Q4 **chỉ phân tích** | ALN-203 | 30–60 phút | **cổng quyết**: "vết thật chưa vẽ" ≥ 25 % box xoá → sửa thước (M1a, ALN-197) trước |
| **2 — D1** | B2-box: duyệt box 79 ảnh theo protocol v1, **1 lớp, không chờ B1**; vùng không chắc = bất định, không coi ảnh âm | ALN-196 | 1–2 giờ | — |
| **3 — F2 + D2** | Kiểm trainer nhận ảnh rỗng (1 batch) → ablation A / B / C (âm khó · ảnh sạch; tỉ lệ âm 1 : 2 và 1 : 1 ghi trước) · 1 seed sàng lọc → 3 seed nhánh thắng | ALN-199 | 1 giờ giám sát | GPU nhiều giờ |
| **4 — D3** | Recall theo cỡ vết + loại cáp A / B / C: ô 512 gốc · 512 chồng 25 % · 640 / 768 nếu VRAM cho phép | ALN-199 | 30 phút | không crop hẹp + resize |
| **5 — F3** | Ngưỡng / top-k / hậu xử lý trên **validation theo video**; Pareto recall · FP / ảnh · công / ảnh, 5–7 mức | ALN-199 | — | không chọn trên E3 / Q4 / video mới |
| **6 — F4** | Verifier **có điều kiện**: DINOv2 đóng băng + logistic, học box out-of-fold, chỉ loại xác suất rất thấp; đạt khi loại ≥ 20–30 % FP, mất ≤ 3–5 % TP | ALN-204 | — | chỉ làm nếu sau giai đoạn 5 còn nhiều FP phân biệt được bằng crop |
| **7 — Nghiệm thu mù** | E3 + Q4 (đã rà vết thiếu) + **tập video mới 20–30 ảnh** (ALN-205, vẽ trước, khoá); P / R @ 0,3 / 0,5 / tâm · FP / FN / ảnh · thao tác / ảnh · theo cáp A / B / C | ALN-208 | vẽ video mới 1–2 giờ | **đích vòng 1: P @ 0,3 ≥ 0,30 · R @ 0,3 ≥ 0,50 · R tâm ≥ 0,85 · công −25 %** |
| Song song | **M1b** đo lặp 20 ảnh, cách ≥ 48 giờ (trùng lịch 14/11 với đo lặp lớp) · luồng L chuẩn lớp · B2-lớp sau B1 | ALN-206 · ALN-195 · ALN-207 | — | — |

Không nhận (CONS-054 §5): học verifier từ box xoá trên thước · chọn ngưỡng trên Q4 · crop hẹp + resize · đẩy thước xuống P2 · Andy tự đo giờ thật (QĐ 119: Kinectrics đo).

## 3. Kế hoạch v0.1 (lịch sử — thay bởi §3A) — 4 luồng tăng P / R + 1 luồng chuẩn lớp
### Luồng F — giảm FP thật (precision)
| Bước | Việc | Mã | Ai · công | Kỳ vọng (V3, ghi trước trong README) |
|---|---|---|---|---|
| F1 | **Bộ FP có nguyên nhân**: gom box "cần xoá / nền" từ pilot + L01 (+ E3 / Q4 **chỉ phân tích**, không train) → trang gán 6 nhãn: bu-lông · kẹp · bóng · khe sợi · bụi / bẩn · **vết thật chưa vẽ** | *chưa có mã* | Claude dựng trang (0 USD) · **Andy 20–30 phút** | biết nguyên nhân nào lớn nhất (Pareto) + bao nhiêu "FP" thực ra là vết thật (sửa thước) |
| F2 | **Mẫu âm khó** đúng loại FP lớn nhất (crop bóng / khe / bụi / phụ kiện + ảnh cáp sạch) đưa vào train | gộp vào B4 (ALN-199) | Claude · GPU 1–2 giờ | giảm box xoá / ảnh |
| F3 | Ngưỡng / top-k / luật gộp nháp chọn trên **phần học**, báo đường P–R + số box sai / ảnh | ALN-199 (B5) | Claude · 0 USD | đổi R lấy P theo mức Andy chọn |

### Luồng T — tăng box đúng hình (TP → cả P và R)
| Bước | Việc | Mã | Trạng thái |
|---|---|---|---|
| T1 | Gộp vết dài **0,5 sợi** cho máy + người | QĐ 164 · EXP-044 | **XONG** — áp từ lô Stage 1 kế tiếp |
| T2 | Thước đo **IoU 0,3** cho LineVue | QĐ 161 | **XONG** |
| T3 | **Luật tách** box máy phủ 2 vết cách > 0,5 sợi (cần mask vết) | *chưa có mã* | để sau B4 — chỉ làm nếu kéo sửa còn lớn |

### Luồng D — thêm dữ liệu LineVue + train lại (recall chính, cả precision)
| Bước | Việc | Mã | Ai · công |
|---|---|---|---|
| D1 | **B2-box (đề xuất tách khỏi B2)**: Andy duyệt **box** 79 ảnh train theo luật 0,5 sợi + rà vết thiếu — **chưa gán lớp** (không chờ B1) | ALN-196 (tách) | Claude nháp 3 màu (0 USD) · **Andy 1–2 giờ** |
| D2 | **B4-box**: train lại RF-DETR **1 lớp** (khởi tạo Hydro 1) trên 79 ảnh + mẫu âm F2 + lọc dải cáp; 3 seed; so `p23_hydro1` | ALN-199 | Claude · GPU ~nửa ngày |
| D3 | Kiểm **độ phân giải đầu vào** cho vết mảnh (rộng TV 25 px; gouge-nick 19 × 48) — ô 512 gốc có đủ không | ALN-199 | Claude |
| D4 | Lô Stage 1 tiếp (L02 …) với nháp mới (gộp 0,5 sợi) → mỗi lô thêm ảnh học + đo thao tác thật | FID-009 | Andy duyệt lô |
| D5 | (thử khả thi) pretrain tự học backbone trên ~2.000 ảnh LineVue chưa nhãn | ALN-198 (B3b) | Claude · GPU vài giờ |

### Luồng M — thước đo công bằng (không tăng P / R thật, nhưng số đo đúng)
| Bước | Việc | Mã | Ai · công |
|---|---|---|---|
| M1 | **B2d**: vẽ lại **mù** thước E3 + Q4 theo luật 0,5 sợi + quy ước v1 | ALN-197 | **Andy 1–2 giờ** |
| M2 | Báo cáo nào cũng: P / R @ 0,3 (chính) + 0,5 + ghép tâm + **thao tác người / ảnh** | QĐ 161 | — |

### Luồng L — chuẩn lớp chung (song song, KHÔNG chặn F / T / D / M)
| Bước | Việc | Mã | Dự kiến |
|---|---|---|---|
| L1 | EXP-043 v0.2 (sửa theo CONS-052) → Andy duyệt → chạy (0 USD) | ALN-200 | tuần này |
| L2 | Andy gán lại mù 100 box (đo lặp người) | *chưa có mã* (CONS-052 §4) | **14/11** |
| L3 | B1 chuẩn lớp v1 (định nghĩa theo **sợi**, Class Card có ảnh âm, catalog + hồ sơ khách) → **QĐ** | ALN-195 | ~15–17/11 |
| L4 | B2-lớp: gán lớp lên box đã duyệt ở D1 → train nhiều lớp + gợi ý top-2 | ALN-196 | sau L3 |

## 4. Lịch dự kiến (V3 — Andy 1–2 giờ / ngày)
| Ngày (dự kiến) | Claude | Andy |
|---|---|---|
| 1 (08/11) | README F1 + D1 (B2-box) + EXP-043 v0.2 → trình duyệt; dựng trang F1 + nháp 3 màu 79 ảnh | duyệt 3 README |
| 2 | chạy EXP-043 (Andy không xem kNN) | **F1 gán nguyên nhân FP (20–30 phút)** + **D1 duyệt box 79 ảnh (1–2 giờ)** |
| 3 | F2 mẫu âm · D2 train 1 lớp 3 seed (GPU ~nửa ngày) | **M1 vẽ lại thước mù (1–2 giờ)** |
| 4 | chấm trên thước mới → **báo cáo P / R / thao tác mới** → đề xuất QĐ cấu hình nháp v1 | đọc kết quả, quyết |
| 14/11 | — | L2 gán lại 100 box |
| 15–17/11 | L3 B1 chuẩn lớp v1 | duyệt → QĐ |
Đường găng P / R: **F1 + D1 → D2 → M1 → chấm** ≈ 4 ngày làm việc.

## 5. Kỳ vọng và rủi ro (chưa phải cam kết)
- **Không có căn cứ dự đoán con số cụ thể** sau D2. Số cũ cho thấy hướng: 0 ảnh LineVue (model Hydro chạy thẳng) hỏng → ~20 ảnh + khởi tạo Hydro đạt R @ 0,3 0,56 (RPT-017; chưa có số tách riêng tác dụng số ảnh) **[sửa 07/11]**; gộp 0,5 sợi tăng P / R ~0,035 (EXP-044). Mỗi README sẽ ghi mức kỳ vọng trước khi chạy.
- Precision ≥ 0,60 (tiêu chí bàn giao) **khó đạt chỉ bằng D** — cần F (mẫu âm đúng nguyên nhân) và M (thước đủ vết).
- 79 ảnh vẫn ít; 2 / 3 gouge-nick nằm trong 1 video (`_29`) → tách theo video khi chấm.
- Thước mới (M1) do cùng 1 người vẽ → đo lặp người (L2) cho biết độ tin.

### Giới hạn gold E3
Báo cáo trích số E3 từ EXP-033 (không đọc gold E3 lần mới). `CUNG_VIDEO_KHAC_KHUNG`: E3 và Q4 cùng lượt quay với pilot, khác cụm khung → số E3 / Q4 không phải bộ kiểm độc lập mới; M1 (vẽ lại thước) cũng là cùng ảnh.

## 6. Cần Andy quyết
1. **Tách B2** thành B2-box (làm ngay) + B2-lớp (sau B1)? — khuyến nghị **có**.
2. **Làm F1** (bộ FP có nguyên nhân)? — khuyến nghị **có**, đây là cách duy nhất biết FP đến từ đâu.
3. **Duyệt kế hoạch này** (RPT-032) → Claude ghi việc chưa có mã vào backlog + pipeline.html, rồi viết README F1 + D1 + EXP-043 v0.2.

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v1.0 APPROVED | 2026-11-07 | **QĐ 165** — Andy "duyệt" CONS-054 §4 → §3A kế hoạch 8 giai đoạn (M0 · F1 + FN audit · D1 · F2 + D2 · D3 · F3 · F4 có điều kiện · nghiệm thu mù + video mới) · B2 tách box / lớp · backlog ALN-202…208 |
| v0.1 + sửa | 2026-11-07 | §2 N3 + §5: sửa câu nhầm "thêm 20 ảnh → R 0,35 → 0,56" (đúng: khởi tạo Hydro vs COCO cùng ~20 ảnh) |
| v0.1 | 2026-11-07 | DRAFT — Andy phiên 27 "chuẩn chung sáng nay khi nào triển khai? hay không hiệu quả? báo cáo dự kiến toàn bộ kế hoạch cải tiến precision và tăng recall" |
