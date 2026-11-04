# AUTOLINE — KẾ HOẠCH THỬ NGHIỆM SAU KHI ĐỌC LVL (phụ lục chi tiết của ALN-RPT-014 §9)

> **Kế hoạch chính ở [pipeline.html](Main%20reports/pipeline.html)** (sinh từ `configs/pipeline_map.yaml` + `configs/backlog.yaml`). Hai nơi lệch → pipeline.html đúng.
> Nguồn đề xuất: [ALN-RPT-014 v1.1](../reports/ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) (đọc 59 EXP + 41 RPT LVL). Yêu cầu: Andy #840 "toàn bộ những đề xuất trên viết kế hoạch thử nghiệm. ưu tiên của andy trước".
> Trạng thái: **v0.5 — QĐ 109: mỗi thử nghiệm chạy chỉ khi Andy APPROVE chính README EXP của nó** (Claude không tự duyệt; CA-026). Mỗi thí nghiệm: README EXP riêng → Andy duyệt → chạy → báo cáo + sổ cái cùng lượt (QĐ 100). 🔒 = số nhãn LineVue v1.5 (QĐ 92) — chỉ làm mốc ước.

## 00. THỨ TỰ ĐANG CHẠY — v0.6 (Andy phiên 18 #873 "trước mắt cập nhật hết vào kế hoạch và thử từng phần ưu tiên"; chủ trương QĐ 107)
Mục đích (QĐ 107): **model / bố trí giúp người gán nhãn tiết kiệm công nhất**. Mỗi bước dưới đây chạy xong → README EXP + báo cáo + sổ cái cùng lượt (QĐ 100) → bước kế. Tất cả là **khám phá trên 15 ảnh kiểm fold 1–3 pilot** (QĐ 102) — so cùng thước với EXP-021 / 023; số chốt lại trên gold mới (bước P6).

Cột **"Đã thử trước đây?"** tra hồ sơ AutoLine · LVL · Auto_Label (CAL); 🔒 = số nhãn LineVue v1.5 (QĐ 92) chỉ dùng **cách làm / hướng**, không dùng số. Kết quả mong đợi = **ghi trước** (mô tả), số V3.

| Ưu tiên | Mã | Thử nghiệm | Mục đích | Đầu vào | Kết quả mong đợi (ghi trước) | Đã thử trước đây? → áp dụng gì | Chi phí | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| ✅ | ALN-147 · EXP-021 | **A** — RF-DETR Small ô dải 512 gốc, khởi tạo COCO, học pilot | thuật toán LVL có học được nhãn LineVue chuẩn Hydro không | pilot T11 25 ảnh / 82 vết, 5-fold theo video (chạy fold 1–3) | có / không / chưa rõ tín hiệu học | LVL-EXP-051 (cả ảnh 512, 41 ảnh → kém) · LVL-EXP-056 🔒 (ô dải tốt hơn) → **chép công thức 056** | 0 USD · ~20 phút GPU | **XONG** — CÓ TÍN HIỆU: R @ 0,3 0,33 ≈ GPT v2.3 |
| ✅ | ALN-147 · EXP-021 §4c | **L-b** — đổi cách lấy nháp (cổng ảnh + IoMin + top K) | P thấp do model hay do cách lấy nháp | dự đoán đã lưu EXP-021 | P tăng, không mất recall | LVL-EXP-062 🔒 (vết có nháp nhưng không lọt top 10) → **thử cổng / số nháp theo điểm** | 0 USD | **XONG** — P 0,10 → 0,18 · R 0,35 · 0 box ảnh sạch |
| ✅ | ALN-154 · EXP-023 | **L-a** — gộp nháp GPT v2.3 + RF-DETR | hai nguồn bắt vết khác nhau không, gộp lên bao nhiêu | nháp GPT E1 + dự đoán EXP-021, 15 ảnh kiểm | BỔ TRỢ nếu R hợp − max ≥ 0,05 | CAL / LVL union **hai nguồn cùng kiểu** → báo sai × 4 (căn cứ cũ của A6) · LVL-RPT-033 §B3 🔒 (hai nguồn khác vết) → **đo lại trên cặp GPT + RF-DETR** | 0 USD | **XONG** — BỔ TRỢ: R 0,34 → 0,51 · R tâm 0,84 · P 0,15 |
| **P1** | ALN-153 · EXP-022 `hydro7` | **H-a** — khởi tạo từ RF-DETR **Hydro 7 lớp** (LVL-EXP-010 `box_s0`) | model đã quen cáp có học LineVue nhanh hơn COCO không (câu Gate 4, bản rẻ) | dữ liệu ô + phép chia EXP-021 · checkpoint `box_s0` (sha `1465e0c2…`) | GIÚP nếu R @ 0,3 ≥ COCO + 0,05 · HẠI nếu ≤ −0,05 · còn lại NGANG | **Chưa từng** (LVL-EXP-056 khởi tạo COCO). Liên quan: EXP-020 chạy thẳng không train → KHÔNG TÍN HIỆU · CAL-EXP-048 pretrain transmission-line → Hydro +1,4 (không đạt) → **kỳ vọng thấp, có thể hại** | 0 USD · ~15 phút GPU | **XONG — GIÚP** (EXP-022): R @ 0,3 0,35 → **0,54** · R tâm 0,81 · vết < 20 px 9 / 9 |
| **P2** | ALN-157 · EXP-022 `hydro1` | **H-a1** — khởi tạo từ RF-DETR **Hydro 1 lớp** (Auto_Label production) | model 1 lớp (khớp việc tìm vết bỏ lớp) có hơn 7 lớp / COCO | như P1 · checkpoint CAL (sha `df4ef674…`) | như P1 | **Chưa từng.** Ý tưởng "detector 1 lớp tìm + gọi tên tách riêng" có trong tư vấn Claude CONS-039 Q1 / Q8 (chưa chạy) · CAL: 1 lớp 83,05 > 7 lớp 78,5 trên Hydro | 0 USD · ~15 phút GPU | **XONG — GIÚP** (EXP-022): R @ 0,3 **0,56** · P **0,28** · 0 box ảnh sạch |
| **P3** | ALN-158 | **U5** — gộp U2 + cổng ảnh RF-DETR bỏ luôn box GPT trên ảnh RF-DETR coi là sạch | bỏ box GPT trên ảnh sạch mà không mất vết | nháp GPT E1 + dự đoán model tốt nhất P1 / P2 | box ảnh sạch 11 → ~0, R hợp giảm ≤ 0,02 | **Chưa từng.** EXP-023: 11 / 11 box ảnh sạch là của GPT · L-b: cổng ảnh RF-DETR xoá 40 / 40 box ảnh sạch → **áp cổng đó cho GPT** | 0 USD · vài phút | **XONG — ĐÁNH ĐỔI** (EXP-024, QĐ 111): cổng xoá box GPT ảnh sạch nhưng mất ~1 vết; gộp GPT không hơn Hydro 1 lớp riêng |
| P4 | ALN-155 | **L-c** — RF-DETR ô phóng ×2 (vết nhỏ to gấp đôi) | vết < 20 px có lên không | dữ liệu pilot cắt ô 256 gốc → phóng 512 | vết < 20 px (4 / 9) tăng, P không giảm mạnh | GPT ×2: **AutoLine E1 đã thử → kém hơn ×1** (R 0,07 vs 0,10) · LVL-EXP-038 🔒 GPT ×2 tốt hơn · CAL 768 px (+2,4, ít nhãn Hydro) → với **RF-DETR** chưa từng → kỳ vọng vừa | 0 USD · ~1 giờ GPU | **XONG — KHÔNG RÕ** ([EXP-025](../../../experiments/ALN-EXP-025_20261103_LC_O_PHONG_X2/README.md) v1.1 DONE, QĐ 112): vết < 20 px +1 / 9, P 0,28 → 0,20, ảnh sạch 0 → 10, train ×3 → giữ ô ×1 |
| **chờ Andy** | ALN-159 | **H-c** — khởi tạo từ RF-DETR **LineVue baseline A** (LVL-EXP-056 R1-tile) | model đã thấy ~85 ảnh LineVue có hơn hẳn COCO / Hydro | như P1 · `models/baseline_a_lvl_exp056/R1-tile` | GIÚP rõ nhất (đã quen miền LineVue) | Chính model LVL-EXP-056 🔒; **chưa từng** dùng làm khởi tạo · tư vấn Claude CONS-039 Q5 từng nói "không dùng (học mold)" | 0 USD · ~15 phút GPU | **cần Andy nới QĐ 92** cho riêng khởi tạo |
| chờ Andy | ALN-160 | **Tìm lỗi cấu trúc** (spaced / broken / bent) — AnomalyCLIP xếp hạng 1.544 ảnh → Andy xem top 60 | LineVue có lớp này không, đủ ≥ 5 vết / lớp / ≥ 2 video chưa | 1.544 ảnh chưa xem (ALN-135) · checkpoint AnomalyCLIP LVL | ĐỦ / THIẾU / VẮNG theo lớp (§00d) | LVL-EXP-031 bản đồ chỉ **354 ảnh** · LVL-EXP-046 🔒 · Hydro: spaced mọi VLM ≤ 0,15 → **chạy lại trên kho còn lại** | 0 USD · < 1 giờ GPU + ~15 phút Andy | **chờ Andy duyệt** |
| P5 | ALN-156 · RPT-016 | **Stage 0 chính thức** (ô 5 slide 1) trên gold độc lập — §00b | bố trí tốt nhất Good enough? trên ảnh chưa ai xem | 20 ảnh E3 Andy vẽ (gold, không train) · GPT v2.3 · RF-DETR khởi tạo tốt nhất train đủ 25 ảnh · gộp | YES / NO theo ngưỡng Andy chốt trước (gợi ý R tâm ≥ 0,7 · R @ 0,3 ≥ 0,4) + giờ vẽ tay | E1 pilot T11 (cùng cách, nhưng pilot đã thành train) · LVL GT3 24 ảnh vẽ mù 🔒 → **dùng lại thước + hàm chấm E1** | ~0,2 USD + công Andy | gold E3 **XONG** (20 ảnh / 60 box) · khoá chống rò **XONG** (ALN-163, RPT-018) · **chờ README 2a**: Andy chốt ngưỡng YES / NO + 0,2 USD GPT · train 23 ảnh pilot (trừ P17 / P19) |
| P5b | ALN-053 → 133 | **Mask SAM 3 trên vết LineVue** (box → mask → OBB) | mask có dùng được, người duyệt mất bao lâu | box đã duyệt (gold / lô Stage 1) | tỉ lệ Andy chấp nhận mask ≥ 50 box, theo lớp | LVL-EXP-003 / 006 (Hydro): trần từ box 0,28 (spaced) … 0,70 (welded), lỗi dài kém · box > điểm → **dùng prompt box, cờ cho lỗi dài** | 0 USD · GPU | **README [EXP-030](../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) v0.1 DRAFT** (ALN-168, Andy phiên 19 "đồng ý … làm ngay"): 60 box gold E3 + nháp U2 → mask → Andy xem lưới · bảng kết quả LVL trước ở README §2 — chờ duyệt |
| P6 | ALN-152 | **Đường học** RF-DETR ~50 / ~100 / ~170 ảnh | thêm nhãn thì lên tới đâu, khi nào đủ thay / bù GPT | lô Stage 1 đã duyệt · chấm trên gold P5 | R tăng theo số ảnh, chưa bão hoà ở 170 | Hydro LVL-EXP-012 / 013 + CAL A4 (9 → 128 lỗi: 72,6 → 80,6) · LVL LineVue 🔒 (45 → 85 ảnh còn tăng) → **dùng làm mốc ước số nhãn** | GPU ~5 phút / mốc | sau P5 + lô Stage 1 |
| P7 | ALN-051 / 151 | **H-b** — ô dải trên chính Hydro (1 fold, cả khung vs ô) | lớp yếu Hydro (long scratch 0,18 · bent 0) có lên không | Hydro 4.798 khung, phép chia AutoLine | lớp yếu tăng ≥ 0,05 | **CAL đã thử ô 960 × 540 trên Hydro → âm tính** (77,7 vs 80,6) · CAL exp043 ô · LVL-EXP-010 cả khung → **kỳ vọng thấp, để cuối** | 0 USD · ~6 giờ GPU | chạy nền khi rảnh |
| P8 | ALN-141 | **L-d** — học chung Hydro + LineVue (Gate 4 N2) | học chung có hơn chỉ LineVue | Hydro + nhãn LineVue đã duyệt (chuẩn hoá cỡ) | hơn chỉ LineVue ≥ 0,05 | CAL-EXP-048 pretrain ngoài +1,4 không đạt · CAL A12 nhãn AI duyệt kỹ ≈ chuyên gia → **chờ P1 / P2 / P6** | GPU | Gate 4 |

### 00e. TRÌNH TỰ — v0.6 (QĐ 112, Andy #903 "1. E3 (rất cao) 2. So Hydro1 vs Hydro7 trên giờ người 3. L-c ×2 4. Các tối ưu nhỏ khác" · #904 "sửa lại và approve")
| Bước | Làn | Việc | Ra gì | README / trạng thái |
|---|---|---|---|---|
| **1** | **Andy** | **E3** — vẽ tay 20 ảnh chưa xem (danh sách khoá `8489faa9…`), bấm giờ; đánh dấu ảnh sạch | **gold** LineVue (không bao giờ train) + **giờ vẽ tay** | **XONG (phiên 18):** 20 ảnh / 60 box (crushed 26 · long scratch 24 · deposit 7 · welded 3), khoá `e3_khoa_20261103.json` sha `86e6344f…` · 1 ảnh sạch (E3-16) · **không bấm giờ → chưa có giờ vẽ tay** (để bước 2b) |
| **1b** | Claude | **Khoá chống rò gold E3** (ALN-163, [FID-013](../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) v1.2 APPROVED — QĐ 115): khoá **toàn cụm khung** chứa ảnh E3 (gom toàn kho, gap 30, gộp anomaly / good — QĐ 114) ở mọi pipeline · guard trước mọi `.train(` · canary 20 ảnh E3 thật · giới hạn `CUNG_VIDEO_KHAC_KHUNG` bắt buộc mọi báo cáo Stage 0 · hồi tố EXP-021 … 026 | bằng code: ảnh E3 / cùng cụm không vào train được | **XONG** — [ALN-RPT-018](../reports/ALN-RPT-018_20261103_NGHIEM_THU_KHOA_GOLD_E3/README.md): 20 cụm gold / 97 ảnh kho; **P17 / P19 cùng cụm E3-07 / E3-02 → guard chặn** (CA-027); guard nối 4 script; hồi tố 13 / 13 thư mục train cũ FAIL R20 → dữ liệu cũ không train lại được, EXP-026 nếu dừng thì không chạy tiếp; bảng dataset mục "Kiểm rò theo cụm khung" (CA-028) |
| 1 ∥ | GPU | **L-c ×2** (EXP-025) | vết < 20 px có lên không | **XONG — KHÔNG RÕ** (EXP-025): vết nhỏ +1 / 9, P 0,28 → 0,20, ảnh sạch 0 → 10, train ×3 → giữ ô ×1 |
| 1 ∥ | GPU | **Độ vững H-a / H-a1** — fold 4–5 + 2 seed (COCO / Hydro 7 / Hydro 1) | 1 lớp hay 7 lớp hơn thật | **XONG** ([EXP-026](../../../experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/README.md) v1.1 DONE, dừng 30 / 36 — QĐ 116): **Q1 VỮNG** — R @ 0,3 tb COCO 0,44 · Hydro 7 0,53 · Hydro 1 0,56, Hydro > COCO mọi seed · **Q2 NGANG** (+0,01…+0,04 cùng chiều) → đề xuất **Hydro 1 lớp** cho 2a |
| **2a** | Claude (sau 1b) | chấm Hydro 1 lớp · Hydro 7 lớp · GPT v2.3 trên **gold E3** (offline; GPT ~0,2 USD cần duyệt); RF-DETR train trên 25 ảnh pilot **trừ ảnh cụm khoá (P17 / P19 — QĐ 114)**; ghi giới hạn `CUNG_VIDEO_KHAC_KHUNG` (E3 cùng 14 lượt quay với pilot, khác cụm khung) | độ đúng trên ảnh **chưa train, cùng lượt quay khác cụm** (không phải "độc lập theo video") | **XONG** — [ALN-EXP-027](../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) v1.1 DONE (QĐ 118, báo cáo Word v1.1): cổng ô 5 **YES** sát ngưỡng — gộp GPT v2.3 + RF-DETR Hydro 1 R tâm 0,722 · R @ 0,3 0,517 · P 0,24; không nguồn đơn nào đạt · chờ Andy QĐ cổng |
| **QĐ 119** | Andy + Claude | **(2026-11-04, Andy "duyệt 0-B + 0-F")** Stage 1 = **tự động gán nhãn cao nhất**, người kiểm; **2b đo giờ chuyển cho Kinectrics (EXP-031)**; việc kế: FID-009 · FID-000 v0.7 · FID-014 · EXP-029 v0.3 (gán lớp) · EXP-030 v0.2 (mask) · EXP-032 (tăng precision) | mức tự động L1 → L2 → L3 theo lớp | [ALN-CONS-044](../consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.0 |
| **2b** | Andy + Claude | *(thay bởi QĐ 119 → EXP-031 tại Kinectrics)* **chỉ khi 2a gần ngang:** **E2** (10 ảnh — **VẼ XONG phiên 19**: CVAT task 51, 27 box, khoá `e2_khoa_20261103.json` sha `ba058dad…`; giờ chỉ tự báo 20 phút / 10 ảnh, V3 — không có bam_gio → T_manual chính thức cần lô mới bấm giờ) + lô ảnh **mới** ~20 sửa nháp Hydro 1 / Hydro 7 / GPT bấm giờ → **T_assisted**; R = (T_assisted − T_manual) / T_manual, KTC bootstrap theo lượt quay; ảnh mới cũng đi qua khoá cụm gold | giờ người theo nguồn (kèm câu "GPT ở Stage 0 có tiết kiệm giờ không") | README riêng |
| **2c** | Andy + Claude | **GIAI ĐOẠN CẢI TIẾN (sau cổng Stage 0 — Andy phiên 19 "ghi vào báo cáo để vào giai đoạn cải tiến"):** **Gold đợt 2** (ALN-164, QĐ 117): +30–40 ảnh — A vẽ mù từ 1.544 ảnh chưa xem · B lượt quay `_09` / `_14` (độc lập theo video) → gold 50–60 ảnh | chọn kiến trúc dài hạn + hiệu chỉnh kết luận 2a (20 ảnh chỉ mở cổng Stage 0) | Andy chọn A / B — sau 2a |
| **2a′** | Claude (sau 2a) | **Tô nền dải cáp LineVue** (ALN-166, EXP-028 — Andy phiên 19 chọn (b)): màu tương phản cao chọn bằng số đo, giữ dải sát mép mask, lề 16 → RF-DETR + GPT trên dải tô nền, chấm gold E3, so 2a (không tô) | tô nền giúp / hại / ngang | **HOÃN** (Andy: "chưa cần cho lần này") — README [EXP-028](../../../experiments/ALN-EXP-028_20261103_TO_NEN_DAI_CAP_LV/README.md) v0.1 giữ làm kế hoạch |
| **3** | GPU | L-c ×2 — đã chạy ở bước 1 ∥ | — | — |
| **4** | — | tối ưu nhỏ: ALN-161 ảnh sạch · ALN-160 lỗi cấu trúc · H-c (cần nới QĐ 92) · H-b | — | chờ |
Lưu ý: ảnh E3 đã vẽ tay **không dùng lại** để đo giờ sửa nháp (Andy đã nhớ vết) → 2b cần ảnh mới.
**Cập nhật phiên 19 (2026-11-03):** "video" ở kế hoạch này = **lượt quay** LineVue suy từ tên tệp (`new_inspection_NN` / `old_old_video_N`), chưa có tệp video gốc, fps chưa biết · 25 ảnh pilot ở 15 lượt quay, 20 ảnh E3 ở 14 lượt (đều có pilot), 0 trùng tên / sha · kiểm rò đối chiếu ở [data/DATASET_TABLE.md](../../../data/DATASET_TABLE.md) mục "Kiểm rò theo cụm khung" (tự sinh, `--check` đỏ khi ảnh train cùng cụm gold chưa loại) · QĐ 114 / 115 · CA-027 / CA-028.

### 00b. P5 chi tiết — Stage 0 chính thức trên gold độc lập (ALN-156 · RPT-016 phương án B; Andy #874 hỏi "đã bổ sung vào kế hoạch chưa")
| Bước | Ai | Làm gì | Cần |
|---|---|---|---|
| 1 | **Andy** | vẽ **20 ảnh E3** (danh sách khoá `runs/ALN-135/e2_e3_danh_sach.json` sha `8489faa9…`, 14 video, chưa ai xem) theo luật chuẩn Hydro trên CVAT → **gold LineVue**: đăng ký `configs/gold_registry.yaml`, **không bao giờ train** (leak_guard chặn) · chạy `python scripts/bam_gio.py --tap e3` song song → có luôn **giờ vẽ tay** (T_manual) | Andy đồng ý dùng E3 làm gold (sửa QĐ 57 / 58 cho dự án này) |
| 2 | Claude | GPT-6.1 Sol **v2.3** dải cáp ×1 trên 20 ảnh gold | **~0,2 USD — Andy duyệt chi** |
| 3 | Claude | RF-DETR ô dải train trên **25 ảnh pilot trừ ảnh cùng cụm khung với gold E3 (P17 / P19 — QĐ 114; còn 23 ảnh)**, khởi tạo tốt nhất từ P1 / P2, cách lấy nháp mặc định; guard ALN-163 chạy trước `.train(` | 0 USD · ~5 phút GPU |
| 4 | Claude | gộp **U2** (GPT ưu tiên, IoMin) → chấm trên gold: R @ 0,3 / 0,5 · R ghép tâm · P · box / ảnh · box ảnh sạch · theo lớp / cỡ | 0 USD |
| 5 | Andy + Claude | **kết luận Stage 0 (ô 5 slide 1):** YES / NO theo **ngưỡng Andy chốt TRƯỚC khi chấm** | — |

**Ngưỡng gợi ý (Claude, V3 — chưa có căn cứ đo):** YES nếu nháp gộp đạt **R ghép tâm ≥ 0,7 và R @ IoU 0,3 ≥ 0,4** trên gold. Andy sửa / chốt trước bước 4. Mục đích cuối (QĐ 107) đo bằng giờ: sau bước 5, Andy sửa nháp một lô mới có bấm giờ → so với T_manual bước 1.

### 00c. Stage 0 đã đủ điều kiện chấm "Good enough?" (ô 5 slide 1) chưa — và bù chỗ thiếu ở đâu (Andy #875)
Ô 5 cần chấm **nháp** trên **bộ ảnh có nhãn đúng chưa từng dùng để train** theo **ngưỡng đặt trước**. Hiện chỉ chấm được **khám phá**:
| Điều kiện | Hiện có (V0) | Đủ chưa | Bù ở đâu trong kế hoạch |
|---|---|---|---|
| Ảnh chấm chưa dùng để train | 15 ảnh kiểm chéo fold 1–3 EXP-021 (RF-DETR không train trên chính ảnh đó) | tạm — ảnh Andy đã xem, chỉ 43 vết | §00 P1–P4 vẫn chấm ở đây (so sánh tương đối các nhánh) |
| Gold độc lập, không bao giờ train | chưa có (pilot 25 ảnh đã thành train ở EXP-021) | **thiếu** | **§00b bước 1** — 20 ảnh E3 làm gold |
| Ngưỡng ghi trước | chưa chốt | **thiếu** | **§00b** — gợi ý R tâm ≥ 0,7 · R @ 0,3 ≥ 0,4, Andy chốt trước bước 4 |
| Giờ công người (mục đích QĐ 107) | chưa đo | **thiếu** | **§00b bước 1** (`bam_gio.py` khi vẽ gold = giờ vẽ tay) + lô sửa nháp sau bước 5 = giờ sửa |
| Mask SAM 3 trên vết LineVue | chưa chạy (SAM 3 mới dùng cắt dải cáp) | **thiếu** | §0 ưu tiên 3–4: **ALN-053** FID-008 (box → mask → OBB) → ALN-133 pipeline v0 — chưa xếp lịch |
| Lớp spaced / broken / bent | pilot 0 vết ba lớp này (crushed 33 · long scratch 39 · deposit 9 · welded 1) | **thiếu** | **chưa có trong kế hoạch** → đề xuất: khi chọn lô Stage 1 / gold, Claude lọc thêm ảnh nghi có lỗi cấu trúc (bản đồ bất thường T9 / AnomalyCLIP ALN-150) để Andy xem — cần Andy duyệt |

### 00d. Cách khẳng định ĐỦ / THIẾU từng điều kiện §00c + kế hoạch chạy (Andy #876 "có kế hoạch chạy … làm thế nào khẳng định thiếu hay đủ")
| Điều kiện | ĐỦ khi (kiểm bằng code / hồ sơ — đề xuất Claude, Andy chốt) | Kế hoạch chạy |
|---|---|---|
| Gold độc lập | ≥ 20 ảnh · ≥ 10 video · ≥ 60 vết · tệp nhãn khoá sha · có trong `configs/gold_registry.yaml` · test `leak_guard` đỏ nếu ảnh gold vào train | §00b bước 1 (Andy vẽ E3) → Claude khoá + đăng ký + test |
| Ngưỡng ghi trước | ngưỡng ghi trong README EXP chấm gold, trạng thái APPROVED **trước** lượt chấm (RUN_INFO ghi giờ sau giờ duyệt) | Andy chốt → README APPROVED → mới chấm |
| Giờ công người | `bam_gio.py` có đủ dòng cho 20 ảnh gold (vẽ tay) **và** ≥ 20 ảnh lô sửa nháp; báo trung vị + KTC bootstrap theo video | §00b bước 1 + lô Stage 1 đầu |
| Mask SAM 3 trên vết | FID-008 APPROVED + code; Andy duyệt mask trên **≥ 50 box** (chấp nhận / sửa / bỏ) → tỉ lệ chấp nhận ghi theo lớp | ALN-053 → ALN-133 (chưa xếp lịch — sau P1–P4) |
| Lớp spaced / broken / bent | **có dữ liệu:** mỗi lớp ≥ 5 vết độc lập ở ≥ 2 video (mốc đường học Hydro: lớp gọn đạt ≥ 0,7 từ ~5 lỗi — LVL-EXP-013) · **xác nhận vắng:** Andy xem **top 60 ảnh nghi lỗi cấu trúc** mà **0** ảnh có → ghi "lớp không có trong dữ liệu khách hiện tại" (bộ lớp linh động QĐ 84), không chặn Stage 0 | **ALN-160** (dưới) |

**ALN-160 — tìm ảnh LineVue có lỗi cấu trúc (spaced / broken / bent), đề xuất, chờ Andy duyệt:**
1. Kho: 1.544 ảnh LineVue chưa xem (ALN-135 — đã loại pilot / Gold LVL / E2 / cụm gần). Bản đồ bất thường LVL-EXP-031 (`maps_anomalyclip.npz`) **chỉ phủ 354 ảnh** → chạy lại **AnomalyCLIP** (checkpoint sẵn ở `D:\LineVue_Label\models\anomalyclip\`, chép theo QĐ 170) trên dải cáp 1.544 ảnh → điểm bất thường mỗi ảnh. 0 USD · GPU ước < 1 giờ (V3, chưa đo).
2. Xếp hạng, lấy **top 60** (≤ 4 ảnh / video, cách nhau > 30 khung) → 1 trang lưới ảnh (dải cáp + vùng nóng).
3. Andy xem ~10–15 phút, đánh dấu ảnh có spaced / broken / bent (hoặc "không có").
4. Đếm theo ĐỦ / THIẾU ở bảng trên → ghi kết luận + báo cáo + sổ cái. Có ảnh → đưa vào lô Stage 1 / gold bổ sung.
Phương án rẻ hơn nếu Andy muốn: bỏ bước 1, Claude xếp ảnh theo thư mục `anomaly` của khách + xáo theo video → Andy xem 60 ảnh (độ nhạy thấp hơn).


### 00g. Thiếu ảnh sạch trong tập kiểm (Andy #895) — đề xuất, chờ Andy
Tập kiểm EXP-021 / 022 / 023 chỉ có **4 ảnh sạch** → P và box báo nhầm trên ảnh sạch chưa tin được (R không ảnh hưởng). **Đề xuất (ALN-161):** khi vẽ gold E3 (P5) Andy đánh dấu luôn ảnh **không có vết** (E3 có 12 ảnh thư mục `good`, chưa biết bao nhiêu thật sự sạch) + thêm **~30 ảnh sạch đã xác nhận, ≥ 10 video** từ kho chưa xem (Andy chỉ cần bấm "sạch / có vết", ~10 phút) → chạy RF-DETR (COCO / Hydro 7 / Hydro 1) + GPT trên đó → **box báo nhầm / ảnh sạch** theo nguồn. 0 USD (RF-DETR) · GPT ~0,3 USD nếu đo cả GPT. README riêng → Andy duyệt.
**Bố trí Stage 0 hiện đề xuất (V1, theo số EXP-021 / 023):** dải cáp Qwen3-VL 2B + SAM 3 → **GPT-6.1 Sol v2.3** (zero-shot, lô đầu) → khi có ~20–25 ảnh duyệt: **+ RF-DETR ô dải** (few-shot) → **gộp U2** → gợi ý lớp GPT M1 (người chốt) → mask SAM 3 prompt box → người duyệt CVAT (bấm giờ) → train lại RF-DETR theo mốc.

### 00f. Ý kiến Andy đang trao đổi — CHƯA QUYẾT, cần thử nghiệm (Andy #890–#892 "tôi đang trao đổi" · "chưa có kết quả thử nghiệm không quyết được gì")
Ý kiến (#890): *"lưu đồ zero shot vẫn đúng, nhưng vai trò gpt chỉ cho khởi tạo stage 0. gpt detect sơ bộ không cần rf đi qua sam 3 và human reviewer. cho đến khi đủ tốt thì mới qua rf detr"* — tức **nối tiếp** (GPT → SAM 3 → người; đủ tốt mới chuyển RF-DETR), **không gộp**. Phép thử để quyết: trên **gold P5** đo cùng ảnh (a) nháp GPT riêng · (b) RF-DETR riêng (khởi tạo tốt nhất, train trên nhãn đã có) · (c) gộp — R / P / box thừa + **giờ sửa** khi có; và ở mỗi mốc đường học (P6) xem RF-DETR vượt GPT từ bao nhiêu ảnh → đó là điểm "đủ tốt". README riêng → Andy duyệt.

## 0. Thứ tự ưu tiên (v0.1–v0.3 — giữ để truy vết; thứ tự đang dùng ở §00)
| Ưu tiên | Mã | Việc | Loại | Phụ thuộc | Chi phí | Andy cần |
|---|---|---|---|---|---|---|
| **1 (Andy)** | **ALN-147 · [ALN-EXP-021](../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md)** | **Thử nghiệm A** — công thức LVL-EXP-056 trên pilot chuẩn Hydro, 5-fold theo video | EXP | — | 0 USD · ~20 phút GPU | **XONG (QĐ 103)** — CÓ TÍN HIỆU HỌC: top 10 R tâm 0,58 ≈ GPT v2.3, P 0,10 → cần thêm nhãn |
| 1a | ALN-147 · EXP-021 §4c | **L-b** — đổi cách lấy nháp offline (cổng ảnh + IoMin-NMS + top K) | offline | EXP-021 | 0 USD | **XONG** — P 0,10 → 0,18 · R @ 0,3 0,35 (lạc quan) · §1c |
| **1b (đề xuất chạy trước)** | **ALN-153 · EXP-022** | **H-a** — khởi tạo từ checkpoint Hydro thay COCO, công thức EXP-021 giữ nguyên | EXP | EXP-021 · checkpoint `box_s0` đã chép | 0 USD · ~20 phút GPU | duyệt README |
| **1c (song song 1b)** | **ALN-154 · EXP-023 (dự kiến)** | **L-a** — gộp nháp GPT v2.3 + RF-DETR (offline) | offline | EXP-021 · box GPT E1 | 0 USD · vài phút | **XONG (QĐ 106, [EXP-023](../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/README.md)) — BỔ TRỢ:** gộp R @ 0,3 0,34 → 0,51 · R tâm → 0,84 · P 0,15 |
| 1d | ALN-155 · L-c | **L-c** — phóng ô ×2 cho vết nhỏ (bài học LVL-EXP-038) | EXP | EXP-021 | 0 USD · ~20 phút GPU | duyệt README |
| 1e | ALN-051 / 151 (§3) · H-b | **H-b** — công thức ô dải cáp trên chính Hydro (= H1 / H2 §3) · đợt 1: 1 fold cả khung vs ô dải | EXP | GPU rảnh | 0 USD · 1 fold ~6 giờ · 5 fold ~14–30 giờ | duyệt README |
| 1f | ALN-141 (§4) · L-d | **L-d** — học chung Hydro + LineVue cùng chuẩn hoá (N2, LVL-RPT-036 S1–S5) | EXP | H-a / H-b | GPU | để Gate 4 |
| 2 | ALN-148 | D3 — 3 luật đo vào mẫu EXP | hồ sơ | — | 0 | duyệt AIMS |
| 3 | ALN-053 | D1 — FID-008 SAM 3 (box → mask → OBB) | FID | — | 0 | duyệt FID |
| 4 | ALN-133 | D2 — pipeline v0: danh sách lớp cố định + mask SAM 3 | code | ALN-053 | 0 | — |
| 5 | ALN-149 | D4 — metadata cỡ sợi `soi_px` | code | — | 0 | — |
| 6 | ALN-135 → 031 → 071 | Gate 2: E2 → D9 → E3 (đường chính, đã có [kế hoạch E1–E3](ke_hoach_E1_E3.md)) | EXP | 3, 4 (cho E3) | ~0,5 USD | duyệt danh sách E2 / E3 |
| 7 | ALN-051 · EXP mới (dự kiến) | H1 — model nền Hydro trên phép chia AutoLine | EXP | GPU rảnh | 0 · GPU dài | duyệt README |
| 8 | ALN-151 · EXP mới (dự kiến) | H2 / H3 — ô dải vs cả khung + chuẩn hoá sợi 48 px trên Hydro | EXP | 7 | 0 · GPU | duyệt README |
| 9 | ALN-141 | Gate 4 — FID-011 + N0 / N1 / N2 | FID + EXP | đủ nhãn Stage 1 · 1 · 7 / 8 | GPU | duyệt FID |
| 10 (tuỳ) | ALN-150 · EXP-024 (dự kiến) | D6 — AnomalyCLIP nguồn phụ lỗi cấu trúc | EXP | có ảnh spaced LineVue | 0 · GPU | **QĐ** |

## 1. Ưu tiên 1 — Thử nghiệm A (ALN-EXP-021, README v0.1 DRAFT)
**QĐ 102 (Andy #842):** chỉ cần xu hướng là dừng (fold 1 → 3 → 5) · không luật nào cắt chỉ số · pilot được làm train. Tóm tắt (chi tiết trong README v0.3): 25 ảnh pilot T11 · 5-fold theo video (15 video) · 2 nhánh T0 (1 lớp) / **T1** (lớp Hydro) · ô 512 độ phân giải gốc dọc dải cáp E1 · công thức chép LVL-EXP-056 (15 epoch, batch 2 × 8, lr 1e-4, checkpoint cuối, top 10) · chấm bằng hàm E1 (IoU 0,5 / 0,3 + ghép tâm + diện tích box / vết + cạnh ngắn) · GPT E1 cùng ảnh làm đối chứng · mức ghi trước **CÓ TÍN HIỆU HỌC / KHÔNG TÍN HIỆU / KHÔNG RÕ**.
**Ước (V3):** thấp — mỗi fold ~20 ảnh / ~65 vết (mốc 🔒 LVL: 41 ảnh F1 ~0,03 · 45 ảnh IoU ≥ 0,3 0,22). Giá trị chính: biết **có học được** + dựng sẵn code train theo ô.

### 1b. (chép từ README EXP-021 v0.3) Thuật toán · mục đích · kỳ vọng (Andy #843 "thử nghiệm này dùng thuật toán gì và mục đích hướng tới mong đợi sau thử nghiệm là gì")
**Thuật toán (4 bước):**
1. **Chuẩn bị ảnh:** cắt dải cáp (khung E1, lề 16 px) → chia dải thành **ô 512 × 512 độ phân giải gốc**, chồng 10 % — vết xước 13–20 px không bị thu còn 3–4 px như khi đưa cả ảnh (LVL-EXP-051 → 056).
2. **Model:** **RF-DETR Small** — detector transformer (backbone DINOv2 + đầu dò box kiểu DETR), khởi tạo trọng số COCO công khai, **train có giám sát trên box Andy vẽ** (chuẩn 7 lớp Hydro).
3. **Công thức train:** chép nguyên LVL-EXP-056 R1-tile (15 epoch · batch 2 × 8 · lr 1e-4 · lặp ảnh lớp hiếm).
4. **Suy luận:** dò từng ô → quy box về toạ độ ảnh gốc → gộp trùng (NMS) → chấm bằng thước + hàm chấm E1.

**Mục đích:** trả lời "**thuật toán này có hiệu quả trên dataset này không**" — (1) học được xước / crushed LineVue chuẩn Hydro không, kể cả vết < 20 px · (2) học từ ~20 ảnh đã hơn GPT zero-shot cùng ảnh chưa · (3) code train theo ô trong AutoLine chạy thông (dùng lại cho Stage 2).

**Kỳ vọng sau thử nghiệm (V3):**
| Kết quả | Nghĩa là | Việc tiếp |
|---|---|---|
| **Có hiệu quả** (R ghép tâm ≥ 2 × GPT, có bắt vết nhỏ) | thuật toán đúng hướng, chỉ cần thêm nhãn | ưu tiên gom nhãn Stage 1 tới ~170 ảnh → Gate 4 train thật |
| **Không hiệu quả** (R ≈ 0) | thiếu nhãn quá nặng, hoặc chuẩn Hydro khó học hơn nhãn v1.5 | phân tích nguyên nhân trước khi đổ công vào Stage 1 |
| **Chưa rõ** | 25 ảnh chưa đủ để thấy | thêm fold / chờ nhãn E2 + E3 |

Dự đoán: ~20 ảnh / ~65 vết mỗi fold → nhiều khả năng **chưa rõ hoặc tín hiệu yếu** (mốc 🔒 LVL: 41 ảnh rất thấp, 85 ảnh mới khá). Dù kết quả nào cũng có ích: biết **cần bao nhiêu nhãn** + có sẵn code cho Stage 2.

**Kết quả (QĐ 103):** CÓ TÍN HIỆU HỌC — top 10 R ghép tâm 0,58 · R @ 0,3 0,33 · P 0,10 ≈ GPT v2.3 ([RPT-015](../reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md)).

## 1c. Thử nghiệm tiếp sau A — tập trung recall (Andy #847–#849, phiên 18 #855)
Mục tiêu chung (Andy phiên 18 #853): **thử model có chạy không, hệ thống có cải thiện recall không**; đo giờ công để sau (QĐ 105 đề xuất — §1d). Cả ba dùng lại dữ liệu + dự đoán EXP-021 (pilot 25 ảnh, fold 1–3, 15 ảnh / 43 vết kiểm, thước + hàm chấm E1) → **so được trực tiếp với EXP-021**; số đều là **khám phá trên ảnh đã xem** (QĐ 102), chốt lại trên tập kiểm mới.

| | **L-b** (XONG) | **H-a** (ALN-153) | **L-a** (ALN-154) |
|---|---|---|---|
| Câu hỏi | P thấp do model hay do cách lấy nháp? | Khởi tạo từ model đã học **cáp Hydro** có giúp học nhanh hơn khi chỉ ~20 ảnh LineVue không? (Gate 4 N1, bản rẻ) | GPT và RF-DETR có bắt **vết khác nhau** không — gộp lại recall tăng bao nhiêu? |
| Đổi gì so EXP-021 | chỉ cách lấy nháp trên dự đoán đã lưu | **chỉ trọng số khởi tạo**: `models/rfdetr_hydro_lvl_exp010/box_s0` (RF-DETR Small 7 lớp, LVL-EXP-010, sha `1465e0c2…`) thay `rf-detr-small.pth` COCO | không train: hợp box GPT v2.3 (E1) + RF-DETR (cách lấy nháp L-b) → NMS / IoMin → chấm |
| Giữ nguyên | — | ô 512 gốc dải cáp · 15 epoch · batch 2 × 8 · lr 1e-4 · seed 0 · fold 1–3 · checkpoint cuối · nhánh T1 (7 lớp Hydro — khớp đầu ra checkpoint) | thước, 15 ảnh kiểm |
| Chỉ số | P · R @ 0,3 · R ghép tâm · box ảnh sạch | như EXP-021 + **đường loss theo epoch** (Hydro có hội tụ nhanh hơn không) · vết < 20 px · theo lớp | R hợp · số vết **chỉ GPT bắt / chỉ RF-DETR bắt / cả hai** · P hợp · box / ảnh |
| Ghi trước (mô tả, không cổng) | — | **Hydro giúp:** R ghép tâm top-K (cách lấy L-b) tăng ≥ 0,05 trên 43 vết so COCO · **hại:** giảm ≥ 0,05 · còn lại **ngang** | **bổ trợ:** R hợp − max(R từng nguồn) ≥ 0,05 · còn lại **trùng nhau** |
| Rủi ro | lạc quan (chọn trên 15 ảnh) | EXP-020: model Hydro chạy thẳng LineVue khoanh cả dải (khác miền / cỡ sợi) → có thể kéo lệch; 1 seed, 15 ảnh → chênh nhỏ không kết luận | box GPT là dự đoán E1 đã lưu (không gọi API mới) |
| Chi phí | 0 | 0 USD · ~20 phút GPU (như EXP-021) | 0 USD · vài phút CPU |

**Ba thử nghiệm còn lại (nguyên văn đề xuất #847, Andy dán lại phiên 18 #856):**
| # | Thử nghiệm | Bài học / căn cứ | Câu hỏi | Chi phí |
|---|---|---|---|---|
| **H-b** | Công thức ô dải cáp trên chính Hydro (H1 / H2, ALN-051 / 151 — chi tiết §3) | LVL-EXP-010: long scratch 0,18 · bent 0 · crushed 0,55 | Trên Hydro, cắt ô ở độ phân giải gốc có nâng các lớp yếu không? Kèm: số Hydro sạch trên phép chia 5-fold AutoLine. Đợt 1: 1 fold, cả khung vs ô dải; tốt thì đủ 5 fold | 1 fold ~6 giờ · 5 fold ~14–30 giờ GPU |
| **L-c** | Phóng ô ×2 cho vết nhỏ | LVL-EXP-038: phóng ×2 gấp đôi recall GPT | Vết < 20 px có lên không? | ~20 phút GPU |
| **L-d** | Học chung Hydro + LineVue cùng chuẩn hoá (N2) | LVL-RPT-036 S1–S5 | Học chung có hơn chỉ LineVue không? | sau H-a / H-b → Gate 4 (§4) |
Căn cứ L-a (#847): LVL-RPT-033 §B3 — hai nguồn bắt vết khác nhau, trần hợp 0,72 → căn cứ cho mục 3 QĐ 104 (nháp song song). Căn cứ L-b: LVL-EXP-062 — 88 % vết có nháp nhưng chỉ 31 % lọt top 10.

**Thứ tự (đề xuất gốc #847):** L-a (vài phút) → H-a (~20 phút) → L-b + L-c (~30 phút; L-b đã XONG) → H-b 1 fold chạy nền (~6 giờ) → L-d để Gate 4. **Cập nhật phiên 18 (Claude):** L-a và H-a chạy **song song** được (H-a dùng GPU, L-a chỉ CPU) → cùng xong trong ~20 phút; sau đó L-c, rồi H-b chạy nền. Mọi số vẫn là khám phá trên 25 ảnh pilot (QĐ 102) — kết luận chính thức cần tập nhãn mới (E2 / E3 / Stage 1).

## 1d. QĐ 105 (ĐỀ XUẤT — chờ Andy "ok", Andy #853 "tại sao không tập trung vào thử model … test công để sau")
Đổi thứ tự Gate 2: **recall trước, giờ công sau.** (1) Andy vẽ 20 ảnh E3 đã khoá (`runs/ALN-135/e2_e3_danh_sach.json`, 14 video) làm **tập kiểm recall LineVue chuẩn Hydro độc lập** — không train · (2) pilot 25 + E2 10 + lô mới → train lại RF-DETR ở mốc ~50 / ~100 / ~170 ảnh (ALN-152) · (3) thử H-a / L-a / 5 fold song song · (4) vẫn chạy `bam_gio.py` khi vẽ để có sẵn T_manual · (5) E2 / E3 đo giờ (F26) dời tới khi recall đạt mốc Andy đặt. Sửa QĐ 58 (nhãn E2 / E3 được làm train / thước) + QĐ 91 (thứ tự) + bộ FINAL cùng lượt (RPT-012 luật 8).

## 2. Việc hồ sơ / code (ưu tiên 2–5, không GPU)
| Mã | Đầu ra | Nghiệm thu |
|---|---|---|
| ALN-148 (D3) | AIMS §13.1 E11 + `experiments/EXP_TEMPLATE.md` thêm 3 ô: (a) **tỉ lệ diện tích box / vết** cạnh mọi R ghép tâm · (b) chỉ số cấp ảnh kèm **mốc chỉ-biết-video + chỉ số trong video** · (c) Stage 2 dùng **checkpoint cuối**, không best chọn trên tập kiểm | check_docs xanh; EXP-021 trở đi điền đủ |
| ALN-053 (D1) | **FID-008** v0.1: SAM 3 chỉ hình học · đầu vào box (không point) · chế độ M0 · lọc box phủ ≥ 0,8 bề rộng dải trước SAM 3 · cờ lớp dài / mảnh (long scratch, spaced) cho người xem kỹ · OBB = hình chữ nhật xoay nhỏ nhất bao mask · cờ `box_approved` / `mask_approved` tách (X8) · thước = **giờ sửa mask E3** (không có mask độc lập); trần tham khảo Hydro (LVL-EXP-003 / 006) | FID APPROVED trước E3; sửa ALN-053 bỏ phụ thuộc ALN-051 |
| ALN-133 (D2) | pipeline v0: nháp box (E1) + **mask SAM 3** → CVAT; danh sách 7 lớp Hydro **thứ tự cố định** (long scratch → crushed → deposit → welded → spaced → broken → bent — theo tần suất pilot 39 / 33 / 9 / 1 rồi Hydro) cho người chọn; gom nhãn theo lỗi vật lý khi nhiều khung | test + thử 2 ảnh trên CVAT |
| ALN-149 (D4) | mỗi dải cáp ghi `soi_px` (đo bề rộng sợi trung vị trên dải) + `he_so` về 48 px + `huong_cap` | test trên 25 dải pilot + E2 / E3 |

## 3. Hydro (ưu tiên 7–8, chạy nền khi GPU rảnh)
### 3.1 H1 — model nền Hydro trên phép chia AutoLine (ALN-051 → EXP-022 dự kiến)
| Mục | Kế hoạch |
|---|---|
| Câu hỏi | Model RF-DETR 7 lớp học từ nhãn chuyên gia Hydro đạt bao nhiêu **trên fold giữ lại của phép chia AutoLine** (không dùng số LVL-EXP-010 vì phép chia khác) — mốc trong miền cho Gate 4 N1 / N2 |
| Dữ liệu | Hydro 4.798 khung · `split_hydro_lock.json` 5-fold 114 cụm (`774c59f3…`) · fold chấm **không bao giờ** vào train của chính lượt đó |
| Công thức | LVL-EXP-010: RF-DETR Small 7 lớp · COCO · 15 epoch · batch 2 × 8 · lr 1e-4 · **checkpoint cuối** · ngưỡng chọn trên train-val tách theo cụm (trong 4 fold train) |
| Lượt | **Đợt 1:** 1 seed × 5 fold (~2,6–3 giờ / lượt theo LVL-EXP-010 → ~14 giờ GPU, V2) · **Đợt 2** (nếu đợt 1 ổn): +2 seed (≥ 3 seed — LVL-EXP-010) |
| Chỉ số | IoU 0,5 / 0,3 + diện tích box / vết · **theo lớp, theo lỗi vật lý** (spaced · long scratch · bent riêng) · gộp 5 fold + KTC theo cụm |
| Tiêu chí ghi trước | mô tả (mốc trong miền) — không cổng; C0: 0 khung fold chấm trong train (kiểm `leak_guard`) |
| Sửa trước khi chạy | ALN-051 bỏ phụ thuộc cũ (ALN-036 / 042 / 082 — chuỗi detector-first CONS-028 đã bỏ) — cần Andy đồng ý |

### 3.2 H2 / H3 — ô dải vs cả khung + chuẩn hoá sợi 48 px (ALN-151 → EXP-023 dự kiến)
| Mục | Kế hoạch |
|---|---|
| Câu hỏi | Trên Hydro, cắt **ô dải ở độ phân giải gốc** (bài học N2 LVL) có nâng lớp yếu (long scratch 0,18 · bent 0,00 · crushed 0,55 trong LVL-EXP-010) không; đưa sợi về **48 px** + nền xám (RPT-036 S1–S5) có giữ được chất lượng không — điều kiện cho học chung Gate 4 N2 |
| Thiết kế | trên **1 fold** (đợt 1): 3 nhánh — cả khung (mốc H1) · ô dải gốc · ô dải sợi 48 px; cùng seed; checkpoint cuối |
| Chỉ số | như H1, nhấn **long scratch / bent / crushed** + diện tích box / vết |
| Tiêu chí ghi trước | ô dải "hơn" khi R IoU ≥ 0,3 lớp yếu tăng ≥ 0,05 và không lớp nào giảm > 0,05 (KTC theo cụm) — chi tiết khoá trong README |
| Chi phí | 0 USD · ~3 lượt × ~3 giờ GPU |

## 4. Gate 4 — Stage 2 (ưu tiên 9, ALN-141)
FID-011 cập nhật: cấu hình gốc **LVL-EXP-056 R1-tile** (đã thử ở EXP-021) · thí nghiệm **N0** chỉ nhãn LineVue (khởi tạo COCO) · **N1** khởi tạo từ model nền Hydro (H1) · **N2** học chung Hydro + LineVue cùng chuẩn hoá (H3) · tập kiểm LineVue **mới, không chung video** (pilot đã dùng ở EXP-021) · IoU 0,3 / 0,5 + diện tích · recall theo hạng + thử xếp hạng lại (bài học RPT-033 §B1) · ≥ 3 seed · checkpoint cuối. Điều kiện: Stage 1 đạt ~170 ảnh / ~560 vết (ước RPT-014 §7.1), đủ long scratch + crushed.

## 5. Tuỳ chọn — D6 AnomalyCLIP (ALN-150, cần QĐ)
Chỉ mở khi có ảnh spaced / lỗi cấu trúc trên LineVue (pilot 0). Câu hỏi: S5 AnomalyCLIP (zero-shot, không cần kho ảnh good — LVL-EXP-031 / 046) bắt thêm lỗi cấu trúc GPT bỏ sót không; dùng cho khách mới chưa có nhãn. Chấm cùng thước E1.

## 6. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.6 | 2026-11-03 | **QĐ 112** (Andy #903–#904): §00e trình tự mới (E3 → 2a chấm gold → 2b giờ nếu cần; GPU song song L-c → độ vững) · EXP-025 APPROVED |
| v0.5 | 2026-11-03 | Andy phiên 18 #877 "liệt kê vào kế hoạch. phải ghi rõ cột mục đích, đầu vào thử nghiệm, kết quả mong đợi. cột kiểm tra lại đã từng thử trước đó chưa …": bảng §00 viết lại 9 cột cho 14 dòng (3 XONG · P1–P8 · H-c · ALN-160 · mask SAM 3) — tra AutoLine / LVL / CAL: H-a / H-a1 / U5 / H-c chưa từng; L-c GPT ×2 đã thử ở E1 (kém); H-b ô trên Hydro CAL đã âm tính |
| v0.4 | 2026-11-03 | Andy phiên 18 #873 "trước mắt cập nhật hết vào kế hoạch và thử từng phần ưu tiên": §00 thứ tự P1–P7 (H-a · **H-a1** Hydro 1 lớp CAL · **U5** cổng ảnh cho GPT · L-c · **H-c** baseline A chờ nới QĐ 92 · Stage 0 chính thức trên gold E3 · đường học · H-b) + bố trí Stage 0 đề xuất · ALN-157 / 158 / 159 |
| v0.3 | 2026-11-03 | Andy phiên 18 #855 "bổ sung thử nghiệm trên vào": §0 dòng 1a–1d · §1c L-b (XONG) / H-a (ALN-153) / L-a (ALN-154) + thứ tự đề xuất · §1d QĐ 105 đề xuất (chờ Andy) · Andy #856 "phiên trước chưa ghi vào báo cáo. claude ghi ngay vào" (dán lại #847): thêm H-b / L-c (ALN-155) / L-d + căn cứ LVL + thứ tự gốc |
| v0.2 | 2026-11-03 | Andy #842–#844: QĐ 102 + §1b thuật toán · mục đích · kỳ vọng cho thử nghiệm A |
| v0.1 | 2026-11-03 | Andy #840 — kế hoạch thử nghiệm cho mọi đề xuất RPT-014 §9, ưu tiên Andy (thử nghiệm A = ALN-EXP-021 README v0.1) trước |
