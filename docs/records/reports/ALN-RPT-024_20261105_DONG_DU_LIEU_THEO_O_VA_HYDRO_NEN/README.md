# ALN-RPT-024 — Dòng dữ liệu theo ô James: model nào dùng dữ liệu nào (train / chọn / thước / niêm phong), chống rò, và Hydro làm nền
ID: ALN-RPT-024 | Version: v0.1 | Status: DRAFT | Date: 2026-11-05
Truy vết: SRS-S1-004, SRS-S1-008 · lưu đồ FINAL [luu_do_stage_0_1_2_en.html](../../BO_CHOT/luu_do_stage_0_1_2_en.html) · [luu_do_du_lieu_theo_o_james_en.html](../../BO_CHOT/luu_do_du_lieu_theo_o_james_en.html) (ALN-165, bản 03/11 — báo cáo này cập nhật + mở rộng) · ALN-CONS-040 A3 / A7 / X3 · QĐ 89 · QĐ 92 · QĐ 104 · QĐ 107 · QĐ 112–115 · QĐ 119 · QĐ 125 · QĐ 148 / 149
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 0
Yêu cầu (Andy phiên 23, nguyên văn rút gọn): *"báo cáo, lập bảng dòng trên cùng là stage bắt đầu là 0, và các ô 1, 2 … tương ứng. cột data vào tại công đoạn nào pipeline … tôi muốn kiểm tra dòng nguyên liệu vào thử từng model dùng data nào? e3, pilot … train / dev / test / validation … về nguyên tắc thử nghiệm từng model sẽ riêng tránh leak. sau khi đã chắc thì thử toàn bộ, ví dụ stage 0 thì dùng dataset nào? đánh giá thế nào … PIPELINE với mỗi new linevue vài chục mẫu thì không bao giờ đạt … bắt buộc phải dùng hydro làm nền và train trước, data hydro vào từ ô nào, số lượng, và train cho tới khi nào đạt? đạt trên hydro hay ngay sau đó đưa thêm new linevue vào huấn luyện"*

## 0. Trả lời ngắn
| Câu Andy | Trả lời (mức chứng cứ) |
|---|---|
| Model nào dùng data nào? | Bảng 1 (theo ô) + Bảng 3 (theo model). Tóm: **chỉ RF-DETR và bộ điền lớp được học**; GPT · Qwen · SAM 3 không học, chỉ **chọn cấu hình** trên pilot |
| Thử từng model riêng tránh rò? | Đã làm như vậy (EXP-019 GPT · EXP-021…026 RF-DETR · EXP-030 SAM 3 · EXP-029 lớp) trên **pilot** làm tập chọn, chấm trên thước khác. **3 lỗ** còn lại — §4 |
| Stage 0 ghép toàn bộ dùng dataset nào, đánh giá thế nào? | **Gold E3** (20 ảnh, Andy vẽ mù, khoá cụm khung) — EXP-027 đã chấm: YES có giới hạn. Nhưng E3 đã đọc 12 lần → cần **gold đợt 2 chưa mở** cho lần xác nhận cuối (§3) |
| Vài chục ảnh LineVue không bao giờ đạt? | **Đúng, có số:** GPT một mình R 0,10 (E1) · RF-DETR khởi tạo COCO học pilot R @ 0,3 0,44 · khởi tạo **Hydro** 0,53–0,56 (EXP-026, vững cả 3 seed). Hydro làm nền **đã đang dùng** trong nháp hiện tại (`p23_hydro1`) — nhưng lưu đồ FINAL vẫn ghi Hydro là "thử, không mặc định" (A7) → cần QĐ ghi rõ |
| Hydro vào ô nào, bao nhiêu, train tới khi nào? | Đề xuất §5: **ô 0b (trước ô 3)** — "model nền Hydro"; 4 / 5 fold Hydro (theo 114 cụm) để học, 1 fold giữ để kiểm; dừng khi điểm fold giữ ngừng tăng. **Cổng thật nằm trên LineVue**, không trên Hydro (Hydro cao không chuyển sang LineVue — EXP-020) → xong nền thì **đưa LineVue vào ngay** |
| Lỗ chính phát hiện khi lập bảng | Hai checkpoint Hydro đang dùng (`hydro1` Auto_Label · `hydro7` LVL-EXP-010) **train ngoài AutoLine, phép chia không phải 5 fold AutoLine** → không chấm được trên gold Hydro AutoLine, và `hydro1` không rõ nguồn chia (V3) |

## 1. Bảng 1 — theo ô James (dòng trên cùng = Stage / ô)
Ký hiệu vai trò dữ liệu: **H** = học (train) · **C** = chọn cấu hình / kiểm chéo (dev / validation) · **T** = thước chấm (test) · **G** = gold (thước, không bao giờ học) · **N** = niêm phong (mở 1 lần lúc bàn giao) · — = không dùng.

| | **Stage 0 · ô 1** Define class | **ô 2** Gold set | **ô 0b (đề xuất)** Model nền Hydro | **ô 3** Tìm vết (nháp) | **ô 4** SAM 3 mask → OBB | **ô 5** Good enough? | **Stage 1 · ô 6** Lô mới | **ô 7–8** Nháp + lớp | **ô 9** Người duyệt | **ô 10** Đủ nhãn? | **Stage 2 · ô 11** Train v1 | **ô 12–13** Model nháp + duyệt | **ô 14–15** Train lại, giữ khi tốt | **Bàn giao C** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Việc** | 7 lớp Hydro + quy ước vẽ (FID-014 v1.6) | Andy vẽ mù E3 | RF-DETR học Hydro | GPT v2.3 ∪ RF-DETR (Hydro nền + pilot) · Qwen + SAM 3 cắt dải cáp | box → mask → OBB | chấm nháp trên gold | chọn ảnh chưa xem | box thô A + điền lớp | sửa box + lớp (QĐ 149) | đếm vết / lớp | RF-DETR học nhãn đã duyệt | nháp model → người sửa | train lại, 2 cổng | chạy đầu-cuối |
| **Model** | — | — | RF-DETR Small | GPT-6.1 · RF-DETR · Qwen3-VL 2B · SAM 3 | SAM 3 | `score.py` | — | như ô 3 + bộ điền lớp | CVAT | — | RF-DETR Small | RF-DETR (+ SAM 3 tuỳ chọn) | RF-DETR | toàn chuỗi |
| **Hydro** | luật lớp + mức | — | **H** 4 fold · **T** 1 fold (114 cụm) | (qua trọng số nền) | — | — | — | — | — | — | nền (trọng số) | — | gate Hydro chỉ khi model phục vụ Hydro | — |
| **LineVue pilot** 23 ảnh / 76 vết | ví dụ quy ước | — | — | **C** chọn prompt GPT · **H** + **C** RF-DETR (5 fold theo lượt quay) | **C** chọn tham số | — | — | **H** bộ điền lớp | — | tính | **H** | — | **H** | — |
| **E2** 10 ảnh / 27 vết (vẽ tay, bấm giờ) | — | — | — | — | — | giờ vẽ tay (mốc) | — | (đề xuất **H**) | — | tính | **H** | — | **H** | — |
| **Gold E3** 20 ảnh / 60 vết | — | **G** | — | — | — | **G** (EXP-027) | — | **G** (EXP-029 / 038) | — | — | — | **G** | **G** | — |
| **Q4** 30 ảnh / 55 vết | — | — | — | — | **T** (EXP-030) | **T** (EXP-032…036) | — | **T** | — | — | (có thể **H** khi thôi làm thước) | — | — | — |
| **L01** 10 ảnh / 60 vết (sửa từ nháp) | — | — | — | — | — | — | — | (nhánh phụ **H**) | lô thử | tính | **H** | — | **H** | — |
| **Kho chưa xem** ≈ 1.470 ảnh (V2) | — | nguồn gold đợt 2 (ALN-164) | — | — | — | — | **nguồn lô** | | → nhãn duyệt | tính | **H** | lô kế | **H** | — |
| **Niêm phong** _09 (194) · _14 (226) | — | — | — | — | — | _09 nghiệm thu vận hành 1 lần | — | — | — | — | — | — | — | **N** _14 |
| **Trạng thái 05/11** | DONE | DONE | **chưa có ô** — đang dùng checkpoint ngoài | DONE (E1 khép · RF-DETR pilot) | DONE (QĐ 148: không dùng mặc định) | YES có giới hạn (QĐ 119) | lô L01 xong · L02 chưa | FID-009 phần B chưa | phần A xong | chưa | chưa | chưa | chưa | chưa |
Không bao giờ học: gold E3 + cả cụm khung của nó (khoá bằng code, P17 / P19 loại — QĐ 114 / 115) · _09 / _14 · nhãn + model LineVue v1.5 của LVL (QĐ 92).

## 2. Bảng 2 — dữ liệu: bao nhiêu, vai trò, đã đọc bao lần
| Bộ | Ảnh / vết | Nguồn nhãn | Vai trò | Đã "mở" làm thước | Ghi chú rò |
|---|---|---|---|---|---|
| Hydro CableInspect-AD | 4.798 khung · 3.864 box · **193 vết vật lý** · 18 video · 114 cụm | chuyên gia Hydro, 7 lớp + mức | luật lớp · nền RF-DETR · gold nghiên cứu (5 fold theo cụm, khoá sha) | — | box nhiều nhưng vết thật ít: long scratch **24 vết** (515 box) · crushed 29 · welded 17 · bent 15 (EXP-000 T3) — đếm theo vết, không theo box |
| pilot T11 | 25 (dùng 23) / 76 vết | Andy, quy ước Hydro | **chọn + học** | — (là tập học) | P17 / P19 cùng cụm E3 → loại |
| E2 | 10 / 27 | Andy vẽ tay | đo giờ vẽ tay | 0 | hiện chưa học (vai trò `do_gio`, không phải luật cấm) |
| Gold E3 | 20 / 60 | Andy vẽ mù | **gold** | **12 lần** (`so_doc_gold.jsonl`) | đã dùng để chọn nguồn nháp (EXP-027) → không còn "chưa thấy" hoàn toàn |
| Q4 | 30 / 55 | Andy vẽ mù | thước quyết định | ≥ 4 lần (EXP-032 · 034 · 029 · 030 ×2) | thước đang **mòn** — mỗi lần chọn theo Q4 làm nó thành tập chọn |
| L01 | 10 / 60 | Andy sửa nháp máy | lô thử Stage 1 · học nhánh phụ | — | nhãn mang dấu nháp máy (không mù) |
| Kho chưa xem | ≈ 1.470 (1.544 − E2 / E3 − Q4 − L01, V2; còn trừ cụm khung E3) | chưa có | nguồn lô Stage 1 + gold đợt 2 | 0 | lấy gold đợt 2 **trước** khi chia lô |
| _09 / _14 | 194 / 226 | chưa có | niêm phong | 0 | không đụng |

## 3. Bảng 3 — theo model: học gì, chọn trên gì, chấm trên gì
| Model (ô) | Học (H) | Chọn cấu hình (C) | Chấm riêng (T / G) | Kết quả riêng | Rò / lỗ |
|---|---|---|---|---|---|
| GPT-6.1 v2.3 (ô 3, 7) | không học | prompt viết sau khi xem **25 ảnh pilot** | pilot (E1) · Hydro 226 khung · E3 (EXP-027) · Q4 | LV R 0,10–0,26 · Hydro R 0,30 · chỉ vết to rõ | pilot là tập chọn của GPT → số pilot lạc quan |
| Qwen3-VL 2B + SAM 3 dải cáp (ô 3 thêm) | không học | xem trên pilot | (hình học, không chấm vết) | 882 mask có sẵn | — |
| **RF-DETR nền Hydro** `hydro1` / `hydro7` (ô 0b đề xuất) | Hydro **ngoài AutoLine**: `hydro7` = LVL-EXP-010 (Hydro TRAIN v3 3.296 khung, COCO init, 15 epoch) · `hydro1` = Auto_Label production (1 lớp, val F1 ~80–83 — V3) | ngoài AutoLine | **không chấm được** trên gold Hydro AutoLine (phép chia khác) | dùng thẳng trên LineVue: **không tín hiệu** (EXP-020) | **lỗ 1** — §4 |
| RF-DETR LineVue `p23_hydro1` (ô 3) | pilot 23 ảnh, khởi tạo `hydro1` | 5 fold pilot theo lượt quay (EXP-021…026) | E3 (EXP-027) · Q4 (EXP-032) | pilot R @ 0,3: COCO 0,44 · Hydro 7 0,53 · **Hydro 1 0,56** | sạch (E3 cụm khoá, Q4 chưa học) |
| Luật gộp U2 + top 7 + dải cáp (ô 3) | — | pilot (EXP-032 bước 2) | Q4 (khoá QĐ 125) · EXP-035 | box phải xoá −29 % | — |
| SAM 3 box → OBB (ô 4) | không học | pilot (b1 / chọn D) | Q4 (EXP-030 b2) | không hơn box thô A (QĐ 148) | — |
| Bộ điền lớp DINOv2 (ô 7–8) | pilot (+ L01) | kiểm chéo lồng theo lượt quay | E3 + Q4 (EXP-029; EXP-038 đề xuất) | INCONCLUSIVE (nhãn cũ) | — |
| RF-DETR Stage 2 (ô 11–15) | nhãn đã duyệt (pilot + E2 + L01 + lô) | phần kiểm chia theo video | gold E3 → gold đợt 2 | chưa chạy | cần gold đợt 2 |

**Ghép Stage 0 toàn bộ (đã chạy):** EXP-027 — nháp GPT + RF-DETR `hydro1` trên **gold E3**: R tâm 0,722 · R @ 0,5 0,378 · P 0,24 → **YES có giới hạn** (QĐ 119). Q4 (30 ảnh mới, EXP-032): R @ 0,5 0,17 · R tâm 0,82. Đánh giá theo FID-000 v0.9: R / P @ IoU 0,5 box thẳng (số chính) + R tâm (chẩn đoán) + box phải xoá / ảnh; giờ người đo tại Kinectrics (EXP-031).

## 4. Lỗ rò / lỗ quy trình phát hiện khi lập bảng
| # | Lỗ | Hệ quả | Đề xuất |
|---|---|---|---|
| 1 | Checkpoint nền `hydro1` / `hydro7` train **ngoài AutoLine**, phép chia Hydro không phải 5 fold AutoLine; `hydro1` không rõ ảnh nào đã học (V3) | không đo được "nền Hydro đạt chưa" trên gold Hydro AutoLine; nếu sau này chấm Hydro gold sẽ **rò** | train **nền Hydro của AutoLine** theo 5 fold cụm (§5) |
| 2 | Gold E3 đọc 12 lần, đã dùng để chọn nguồn nháp | E3 thành nửa tập chọn → số E3 lạc quan | **gold đợt 2** (ALN-164, 30–40 ảnh chưa xem) cho lần xác nhận Stage 0 cuối; E3 giữ làm thước theo dõi |
| 3 | Q4 mở ≥ 4 lần làm thước quyết định | thước mòn | ngừng chọn theo Q4; Q4 có thể chuyển thành **dữ liệu học** khi có gold đợt 2 |
| 4 | Lưu đồ FINAL chưa có ô "nền Hydro"; A7 ghi Hydro init "thử, không mặc định" trong khi nháp hiện tại **đã** dùng Hydro nền (EXP-026 vững) | hồ sơ lệch thực tế | QĐ: Hydro nền là mặc định (theo số EXP-026), thêm ô 0b vào lưu đồ |
| 5 | Licence Hydro CC BY-NC-SA cho checkpoint dùng trong sản phẩm (ALN-140) | rủi ro bàn giao | Andy rà trước bàn giao |

## 5. Hydro làm nền — vào ô nào, bao nhiêu, tới khi nào đạt (đề xuất, chờ Andy)
**Andy đúng ở điểm chính:** vài chục ảnh LineVue một mình không đủ — số: COCO + pilot R @ 0,3 0,44 vs Hydro + pilot 0,56 (EXP-026, 3 seed đều Hydro hơn). Nhưng **Hydro điểm cao không tự chuyển sang LineVue**: `hydro7` gold LVL F1 0,64 mà dùng thẳng trên LineVue R tâm 0,07 (EXP-020). → Hydro là **nền**, cổng đạt nằm **trên LineVue**.

| Bước | Dữ liệu | Số lượng | Dừng khi | Cổng |
|---|---|---|---|---|
| **0b-1** Train nền Hydro AutoLine | Hydro ô dải cáp 512 (EXP-018 v2: 9.552 ô) — **4 / 5 fold** theo 114 cụm; fold 5 giữ | ~3.100 box / ~150 vết (V2, 4 / 5 của 3.864 / 193) | điểm fold giữ (R @ 0,5 không lớp + F1 có lớp) **ngừng tăng 3 lần đánh giá liền** (checkpoint tốt nhất theo fold giữ, không theo LineVue) | **kiểm sức khoẻ**, không phải cổng: ≥ mức LVL-EXP-010 (F1 @ 0,3 ~0,64) trên fold giữ — dưới thì sửa công thức trước khi đi tiếp |
| **0b-2** Đưa LineVue vào **ngay** | pilot 23 (+ E2 + L01 nếu Andy cho) | 76–163 vết | công thức EXP-021 (15 epoch) | — |
| **ô 5** Cổng | gold E3 (theo dõi) → **gold đợt 2** (xác nhận) | 20 → 50–60 ảnh | — | R @ 0,5 + R tâm + box phải xoá / ảnh so nguồn hiện tại (`p23_hydro1`) — chỉ thay khi hơn |
| Stage 1–2 | mỗi lô duyệt thêm | 20–50 ảnh / lô | đường học ~50 / 100 / 170 ảnh (ALN-152) | giờ người / ảnh (Kinectrics) |

**Hai cách đưa Hydro vào, đề xuất so trong một thí nghiệm (0 USD, GPU):**
- **(a) Tuần tự** — nền Hydro → học tiếp LineVue (đang làm, EXP-022 / 026).
- **(b) Học chung** — trộn Hydro + LineVue (LineVue lặp nhiều lần để không bị Hydro át; ghi nguồn từng ảnh — QĐ 89). Chưa thử (ALN-051 / ALN-141).
Khuyến nghị: **(a) làm mặc định** (đã có số), **(b) thử** khi có nền Hydro AutoLine; chọn theo gold đợt 2.

### Giới hạn gold E3
Báo cáo này không đọc nhãn gold E3; số E3 trích từ EXP-027 / 029 (đã báo cáo). `CUNG_VIDEO_KHAC_KHUNG`: E3 · Q4 · pilot cùng các lượt quay (khác cụm khung) — không phải kiểm định video mới; vì vậy cần gold đợt 2 lấy từ lượt quay / khung chưa dùng.

## 6. Andy cần quyết
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | Thêm **ô 0b "model nền Hydro"** vào lưu đồ FINAL; Hydro nền = **mặc định** (sửa CONS-040 A7 "thử, không mặc định") — căn cứ EXP-026 | **Đồng ý** → QĐ + cập nhật bộ FINAL cùng lượt |
| 2 | Train **nền Hydro của AutoLine** theo 5 fold cụm (thay checkpoint ngoài `hydro1` / `hydro7`), dừng theo fold giữ | **Đồng ý** — README EXP DRAFT trước (QĐ 109) |
| 3 | Lấy **gold đợt 2** (30–40 ảnh chưa xem, ALN-164) làm thước xác nhận; E3 / Q4 giữ theo dõi | **Đồng ý** — Andy vẽ mù ~30–40 phút |
| 4 | So (a) tuần tự vs (b) học chung Hydro + LineVue | **Sau** #2 |
| 5 | E2 (+ L01) vào dữ liệu học | **Đồng ý** (E2 hiện chỉ đo giờ, không có luật cấm) |

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-05 | Bản đầu theo yêu cầu Andy phiên 23 — cập nhật ALN-165 (03/11) tới phiên 23; thêm Bảng 3 theo model, lỗ rò §4, đề xuất Hydro nền §5 |
