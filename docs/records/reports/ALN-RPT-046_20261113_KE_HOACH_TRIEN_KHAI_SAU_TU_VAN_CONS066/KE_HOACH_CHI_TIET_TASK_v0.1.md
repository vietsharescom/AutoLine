# ALN-RPT-046 — KẾ HOẠCH CHI TIẾT THEO TASK (bóc từ kế hoạch chuẩn v1.5) · v0.1 DRAFT
Mã: ALN-RPT-046 / phụ lục task | Version: v0.1 | Status: **DRAFT — chờ Andy duyệt** | Date: 2026-11-14 | Andy Tin #1631
Nguồn: [ALN-RPT-046 KE_HOACH_CHUAN v1.5](ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md) — §4 V1–V19 · §3.0 cold start (QĐ 314–317) · §4b lộ trình kiến trúc Andy (QĐ 313) · §6 điểm kiểm G1–G5 · QĐ 311 (nháp B).
Mục đích: mọi việc nhỏ trong kế hoạch chuẩn thành **task có mã, có tài liệu (FID / EXP / ALN), có thứ tự trước–sau, đầu vào / đầu ra / xong khi**, để làm không sót.

---

## 0. Cách đọc
| Loại task | Nghĩa | Cần Andy duyệt gì trước khi làm |
|---|---|---|
| **MÁY** | Claude làm, không phải thử nghiệm (kiểm kê, viết tài liệu, sinh bảng) | không — làm theo kế hoạch đã duyệt (QĐ 277) |
| **FID** | **code đưa vào pipeline vận hành** — viết FID (thiết kế) → Andy duyệt FID → viết test đỏ → code → test xanh → DONE | **duyệt FID** |
| **EXP** | thử nghiệm — viết README → Andy duyệt README → chạy → báo cáo + sổ cái | **duyệt README** (QĐ 109) |
| **NGƯỜI** | Andy chấm / xác nhận trên trang review hoặc tấm chấm mù (không CVAT — QĐ 192) | Andy dành thời gian |

**Mã tài liệu mới** (số tiếp theo, không trùng mã đã giữ): FID-015…021 đã được giữ ở kế hoạch cũ (FID-015 thu gọn khung · FID-017…021 kế hoạch RPT-045 chưa làm) → **FID mới bắt đầu từ FID-022**. EXP-110 / 111 / 112 đã được kế hoạch chuẩn giữ cho V7 / V8 / V14; EXP-113…122 đã dùng → **EXP mới từ EXP-123**.
Trạng thái: ✅ xong · ▶ đang làm / sẵn sàng · ⏳ chờ task trước · ⏸ chưa duyệt chạy.

## 1. Thứ tự tổng thể (đường găng)
```
P0 ✅ V1 cây lớp · V2 REF-018 V3 · V3 chia tập · QĐ 311 nháp B · EXP-119 / 120
 │
P1 Quy chuẩn + nền đo (song song)
 ├─ T01 V4 Bước 0 (FID-022 trang review 3 tầng + log) → T02 V4 đồng thuận (EXP-113) ─┐
 ├─ T03 FID-023 lưu đủ box + lý do (box lineage)                                         │
 ├─ T04 FID-024 máy đo đặc tính (ALN-317) → T05 EXP-110 độ ổn định đo (V7)            │
 ├─ T06 EXP-123 đối chứng T34 (ALN-318)                                                  │
 └─ T07 FID-002 v0.7 thiết kế gold theo miền (3 tập)                                     │
       ▼ G1 + G2 (Claude báo Andy)                                                        │
P2 Kho mẫu + ngưỡng                                                                       │
 T08 V5 kho mẫu dương / âm N1–N3 (ALN-319, NGƯỜI) ◄──────────────────────────────────────┘
 → T09 EXP-124 ngưỡng nhìn thấy (V6) · T10 EXP-111 chung / riêng + kiểm vùng đo mask↔box (V8)
 → T11 EXP-125 ngưỡng âm theo cáp (ALN-320) · T12 V9 ranh giới lớp + UNKNOWN_CLASS · T13 EXP-126 audit Hydro (V10)
       ▼ G3
P3 Hệ thống (song song)
 T14 EXP-121 Qwen gọi lớp (V12) · T15 EXP-127 RF vùng dày + nối mảnh (V11) · T16 V13 log công (FID-009 kiểm)
 T17 EXP-122 gán hồ sơ nền → T18 FID-025 module hồ sơ nền · T19 FID-026 bộ gọi lớp (DINOv2 + Qwen + novelty)
       ▼ G4
P4 Chốt
 T20 EXP-112 A/B công người (V14) → T21 FID-027 sinh nhãn theo tiêu chuẩn + provenance (ALN-321)
 → T22 V17 phần 1 chuẩn hoá nhãn pilot → T23 EXP-128 train RF 1 lớp (ALN-322, ⏸ chưa duyệt chạy)
       ▼ G5
P5 Mở rộng: T24 V15 hiệu chỉnh K-mẫu · T25 V16 bổ sung Hydro · T26 V18 lớp khác · T27 V19 nghiệm thu `_14`
```

## 2. Bảng task chi tiết

### P1 — Quy chuẩn vẽ + nền đo (làm song song, ~1 tuần)
| Mã | Việc | Thuộc | Loại · tài liệu | Làm gì (bước) | Đầu vào | Đầu ra | Xong khi | Phụ thuộc | Andy | Ước | TT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **T01** | V4 Bước 0 — chuẩn bị quy chuẩn vẽ | V4 · §4b-1a | EXP-113 (APPROVED QĐ 296) + **FID-022** trang review / vẽ 3 tầng | (a) FID-022: trang HTML vẽ / duyệt box — tầng 1 = 7 box đầu · tầng 2 "xem thêm" ≤ 15 · tầng 3 kho đầy đủ; nút **xác nhận → xoá mọi box chưa xác nhận một lần**; lưu `rf_proposal_box · pixel_candidate_region · tight_box · review_roi · training_box` + `defect_id / fragment_id`; log thao tác keep / edit / delete / draw / join / split / reclassify / uncertain + giây · (b) 30–50 thẻ ảnh mẫu (dương · âm · khó · không vẽ · liền / tách · vùng trộn) · (c) ngưỡng ghép (IoU / tâm) · (d) 3 ca thử A / B / C · (e) khoá hash spec v0.1 | annotation_spec v0.7 · QĐ 300–309 · `nhap.json` B (QĐ 311) | Annotation Spec v0.1 khoá · trang review có test · thẻ mẫu | spec + thẻ mẫu khoá hash; test trang xanh | — | duyệt FID-022 · duyệt thẻ mẫu (~1 giờ) | 1,5 phiên | ▶ |
| **T02** | V4 đồng thuận → v0.2 | V4 | EXP-113 (chạy) | pilot 30 ROI phân tầng → Andy gán 2 lần cách ≥ 48 giờ (**intra-rater**) → sửa v0.2 → ~100 ROI video khác | T01 | Annotation Spec v0.2 · báo cáo bất đồng · kappa | số instance ≥ 85 % · kappa lớp ≥ 0,70 · median IoU ≥ 0,70 (mốc nội bộ) | T01 | gán 2 lượt (~4 giờ) | 1 phiên | ⏳ |
| **T03** | Lưu đủ box + lý do (không chặn box — Tin #1599) | §4b · QĐ 311 | **FID-023** box lineage | `stage1_lo` lưu cả box bị **lọc trùng / ngoài dải cáp** với `drop_reason` + `rf_score` + `rank` + id ổn định; bảng `box_lifecycle` | `stage1_lo.py` · QĐ 311 | `nhap.json` đủ box + lý do · test | không box nào biến mất khỏi dữ liệu (test) | — | duyệt FID-023 | 0,5 phiên | ▶ |
| **T04** | Máy đo đặc tính mọi box RF | V7 · §4b-1b · ALN-317 | **FID-024** feature engine | module đo 70 đặc tính REF-018 V3 (Phần C) trên box RF: vùng đo · phiên bản công thức · `invalid_reason` · raw + normalized; chạy pilot + Q4 (không `_09` / `_14`) — **chỉ đo + ghi, không loại** | machine_spec v0.2 · từ điển 28 F · T03 | bảng box × đặc tính có phiên bản | 100 % box có số hoặc lý do không đo | T03 | duyệt FID-024 | 1,5 phiên | ⏳ |
| **T05** | V7 độ ổn định phép đo | V7 | **EXP-110** | đo lại khi đổi crop · mask · cửa sổ nền · trục sợi → đặc tính nhạy gắn cờ; 14 trường đặc tả máy đọc | T04 | `FEATURE_DICTIONARY v0.1` · báo cáo repeatability | mỗi đặc tính có n · video · cáp · điều kiện hợp lệ | T04 | duyệt README | 1,5 phiên | ⏳ |
| **T06** | Đối chứng giả thuyết T34 | §4b-1c · ALN-318 | **EXP-123** | train lại `p23` trên pilot + 19 vết audit (`vet_chua_ve`) ↔ `p23` gốc, cùng checkpoint / seed / cấu hình; chấm `_09` sạch | pilot · audit EXP-045 · `_09` | bảng R / P / box / ảnh 2 model | chạy xong; kết quả âm **không** bác kiến trúc | — | duyệt README | 1 phiên (GPU) | ▶ |
| **T07** | Thiết kế gold theo miền + 3 tập | §3.0 · QĐ 315 | **FID-002 v0.7** (sửa) | 3 tập phát triển / hiệu chỉnh / gold cho LineVue (theo cáp A / B / C); gold mới vẽ theo V4 v0.2; chọn trước khi xem; khoá hash; E3 = so sánh có ghi sổ; `_14` = V19 | V3 chia tập · QĐ 295 | FID-002 v0.7 + danh sách khoá | danh sách khoá hash, không rò | — | duyệt FID-002 v0.7 | 0,5 phiên | ▶ |
**Điểm kiểm G1 + G2** (Claude báo Andy): V1–V3 ✅ · V4 v0.2 + bất đồng ghi lại · kho mẫu có provenance.

### P2 — Kho mẫu + ngưỡng (~1 tuần)
| Mã | Việc | Thuộc | Loại · tài liệu | Làm gì | Đầu vào | Đầu ra | Xong khi | Phụ thuộc | Andy | Ước | TT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **T08** | Kho mẫu dương / âm N1–N3 | V5 · §4b-2 · ALN-319 | MÁY + NGƯỜI | chọn phân tầng (điểm RF · cáp · video · nhóm) box RF điểm cao trên video phát triển → tấm chấm mù 50 box / vòng: dương · N1 nền vật liệu · N2 hiện tượng ảnh · N3 dễ nhầm · không chắc; + 36 ảnh old_defect; **loại `_09` / `_14` (kể cả Shadow) / E3** | T02 · T04 | kho có version + provenance | ≥ 300 âm + 200 dương có lý do (báo n thật nếu thiếu) | T02 | chấm ~6 tấm (~3–4 giờ) | 0,5 phiên + người | ⏳ |
| **T09** | Ngưỡng nhìn thấy theo số đo | V6 | **EXP-124** | ≥ 100 vùng · 3 cáp · chia video calibration / validation / test · tách vết tối / sáng / abrasion · điểm vận hành theo chi phí bỏ sót + báo nhầm + công | T08 · T04 | bảng ngưỡng nhìn thấy v0.1 (PROVISIONAL) → REF-018 | P / R trên test + KTC | T08 | duyệt README | 1 phiên | ⏳ |
| **T10** | Đặc tính chung hay riêng theo nguồn / cáp | V8 | **EXP-111** | **trước hết đo cùng loại vùng đo** Hydro ↔ LineVue (kiểm L_tb / coh đổi chiều có phải do mask ↔ box — GPT CONS-071); chuyển nguồn 2 chiều · leave-one-cable-out · bootstrap video | T04 · T05 | COMMON / COMMON_MEASURE_DOMAIN_THRESHOLD / DOMAIN_SPECIFIC / UNVALIDATED từng đặc tính → REF-018 | mỗi đặc tính có trạng thái chuyển giao | T05 | duyệt README | 1,5 phiên | ⏳ |
| **T11** | Ngưỡng dương / âm theo cáp | §4b-3 · ALN-320 | **EXP-125** | AUC + ngưỡng tách dương ↔ N1 / N2 / N3 theo cáp (bỏ-1-video) trên kho T08 + số đo T04 | T08 · T10 | bảng ngưỡng âm theo cáp | mục tiêu (giả thuyết) R ≥ 0,90 + bớt 50 % box; không đạt → chế độ giữ hết + REVIEW + L1 | T08 · T10 | duyệt README | 1 phiên | ⏳ |
| **T12** | Ranh giới lớp + UNKNOWN_CLASS | V9 | MÁY (khảo sát) + cây lớp **V1 v1.2** | 120–180 vùng ≥ 5 video: lớp cha / con / UNCERTAIN; abrasion ↔ crushed; chấm đen tách nguyên nhân; thêm **UNKNOWN_CLASS ≠ NON_DEFECT** (GPT CONS-071) | T02 · T08 · T04 | Class Cards + báo cáo ranh giới · cây lớp v1.2 | macro-F1 · confusion · n mỗi lớp | T08 | duyệt cây lớp v1.2 | 2 phiên | ⏳ |
| **T13** | Audit nhãn Hydro + 142 mask scratch | V10 | **EXP-126** | kiểm kê lớp × cáp · audit mask · người vẽ theo V4 ↔ thuật toán đề xuất riêng | V4 v0.2 · Hydro | bảng mức dùng được Hydro theo nhiệm vụ | IoU người ↔ thuật toán + boundary F | T02 | duyệt README · xác nhận trên trang review (~2–3 giờ) | 2 phiên | ⏳ |
**Điểm kiểm G3:** đặc tính có định nghĩa + công thức + vùng đo + version + ổn định; đặc tính thiếu bằng chứng ở UNVALIDATED.

### P3 — Hệ thống (song song, ~1 tuần)
| Mã | Việc | Thuộc | Loại · tài liệu | Làm gì | Đầu vào | Đầu ra | Xong khi | Phụ thuộc | Andy | Ước | TT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **T14** | Qwen gọi lớp trên box RF | V12 · §4b-4 · QĐ 317 · ALN-316 | **EXP-121** (sửa README v0.2) | 2B lượng tử trước → 2B few-shot → 4B nếu vừa 6 GB; class card REF-017; đo macro-F1 · recall lớp · UNKNOWN · lỗi JSON · giây / box · VRAM; so DINOv2 trên 345 box | REF-017 · EXP-118 345 box | bảng so Qwen ↔ DINOv2 | đạt: macro-F1 + 0,05 hoặc abrasion ≥ 0,60 | — (song song được) | duyệt README v0.2 | 1,5 phiên | ⏸ |
| **T15** | RF ở vùng dày + nối mảnh | V11 | **EXP-127** | ô 512 → 384 → 256; nối M0–M3; báo Miss / Localization / Merge-Fragment theo mật độ instance người | T08 · T03 | cấu hình ô · luật nối · box lifecycle | phân tách 3 loại lỗi | T08 | duyệt README | 3 phiên (GPU) | ⏳ |
| **T16** | Log công người đáng tin | V13 | MÁY — kiểm **FID-009** + FID-022 | đối chiếu log ↔ hành động thật trên ≥ 30 ảnh | T01 | bảng thời gian + thao tác / ảnh | sai lệch log báo thật | T01 | gán 30 ảnh (~1 giờ) | 0,5 phiên | ⏳ |
| **T17** | Thử gán hồ sơ nền bỏ-1-video | §3.0 · QĐ 315 b2 · ALN-323 | **EXP-122** (README v0.1 DRAFT) | 11 video A · 3 B · 1 C · Hydro 3 cáp; 3 nhóm đặc tính nền; 5 trạng thái | dải cáp · EXP-044 / 095 | bảng gán đúng / không chắc / sai | 0 gán sai nguy hiểm · ≥ 70 % đúng · cáp C ra OUT_OF_DOMAIN | — | duyệt README | 1 phiên | ⏸ |
| **T18** | Module hồ sơ nền (Domain Profile) | QĐ 315 | **FID-025** | schema hồ sơ (GPT CONS-071 §III) + so median + MAD + máy trạng thái MATCH / NEAR_MATCH / AMBIGUOUS / OUT_OF_DOMAIN / COLD_START + log | T17 đạt | module + hồ sơ Hydro / LineVue A / B / C v0.1 PROVISIONAL | test luật trạng thái | T17 | duyệt FID-025 | 1 phiên | ⏳ |
| **T19** | Bộ gọi lớp riêng | §4b · QĐ 313 / 317 | **FID-026** | cổng DINOv2 (QĐ 304 / 306) + phiếu 2 Qwen (nếu T14 đạt) + điểm novelty → KNOWN / LOW_CONF / UNKNOWN_CLASS | T14 · T12 | module gọi lớp có version | test + so EXP-118 | T12 (T14 tuỳ) | duyệt FID-026 | 1 phiên | ⏳ |
**Điểm kiểm G4:** ranh giới lớp · audit Hydro · RF vùng dày · benchmark VLM · log đã kiểm → mới chạy V14.

### P4 — Thử nghiệm chốt + nhãn chuẩn + train (~1–2 tuần)
| Mã | Việc | Thuộc | Loại · tài liệu | Làm gì | Đầu vào | Đầu ra | Xong khi | Phụ thuộc | Andy | Ước | TT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **T20** | A/B công người: tra cứu đặc tính sau RF có giảm công? | V14 | **EXP-112** | A = nháp B hiện hành · B = B + tầng đặc tính đã kiểm (T11 / T19); lô LineVue mới; cùng ảnh, crossover, thứ tự cân bằng; median + IQR giây / ảnh | T11 · T16 · T19 | báo cáo A/B giữ / sửa / dừng tầng đặc tính | guardrail: không giảm công bằng tăng bỏ sót | G4 | duyệt README · gán lô A/B (2–4 giờ) | 2,5 phiên | ⏳ |
| **T21** | Sinh nhãn theo tiêu chuẩn + provenance | §4b-5 · ALN-321 | **FID-027** | áp tiêu chuẩn (T11 / T19) lên lô mới → nhãn ứng viên → người xác nhận L1 trên FID-022 → lưu nguồn nhãn · phiên bản tiêu chuẩn + code · box gốc · người xác nhận · chỉnh sửa | T20 có lợi · T01 | bộ nhãn chuẩn đã L1 | tỉ lệ người sửa đo được; nhãn chưa L1 không vào train | T20 | duyệt FID-027 · xác nhận lô | 1,5 phiên + người | ⏳ |
| **T22** | Chuẩn hoá nhãn pilot theo V4 | V17 phần 1 | MÁY + NGƯỜI | pilot chỉ hình học + lớp theo V4 v0.2; vòng đầu **không** dùng đặc tính máy tạo nhãn train | T02 | pilot chuẩn hoá có nguồn gốc | người xác nhận 100 % | T02 | xác nhận (~2 giờ) | 1 phiên | ⏳ |
| **T23** | Train RF-DETR 1 lớp trên nhãn chuẩn | §4b-6 · V17 phần 2 · ALN-322 | **EXP-128** | train vs `p23` cùng cấu hình, ≥ 2 seed; chấm gold V4 + `_09` sạch + giờ người | T21 · T22 · T06 | model mới + báo cáo | thắng `p23` + giờ người giảm | T21 | **QĐ 313: chưa duyệt chạy** → duyệt riêng | ≥ 2 phiên (GPU) | ⏸ |
**Điểm kiểm G5:** V14 A/B trên lô mới · metric + guardrail khoá trước · không rò → mới quyết P5.

### P5 — Mở rộng (sau G5)
| Mã | Việc | Thuộc | Loại · tài liệu | Xong khi | Phụ thuộc | TT |
|---|---|---|---|---|---|---|
| **T24** | Hiệu chỉnh khách / cáp mới K = 1 / 3 / 5 / 10 mẫu (đường học số ảnh hiệu chỉnh — Grok 8–15 ↔ GPT 30–50) | V15 · QĐ 315 | **EXP-129** | bảng dữ liệu tối thiểu (PROVISIONAL) | T18 | ⏳ |
| **T25** | Bổ sung Hydro vào detector H0–H3 | V16 | **EXP-130** | LineVue không giảm, công không tăng | T23 | ⏳ |
| **T26** | Lớp khác: welded · spaced · bent · broken | V18 | EXP theo lớp | lặp T04 → T11 → T20 cho lớp đó | G5 | ⏳ |
| **T27** | Nghiệm thu cuối trên `inspection_14` (vẽ mù V4, chấm 1 lần) | V19 · QĐ 295 | **EXP-131** | khoá checkpoint · code · cấu hình · taxonomy · spec · metric trước khi mở | mọi task trên | ⏳ |

## 3. FID mới cần lập (code vào pipeline)
| FID | Tên | Task | Thay / nối | Ưu tiên |
|---|---|---|---|---|
| **FID-022** | Trang review / vẽ 3 tầng + xoá một lần + 5 đối tượng hình học + log thao tác | T01 · T16 · T21 | nối FID-009 (Stage 1 CVAT nháp) — thay CVAT cho người duyệt (QĐ 192) | P1 |
| **FID-023** | Box lineage: lưu mọi box + `drop_reason` + rank + id ổn định | T03 | nối QĐ 311 `box_diem_thap` | P1 |
| **FID-024** | Feature engine đo đặc tính REF-018 trên box RF | T04 · T05 | dùng code EXP-095 / 096 / 097 / 114–117 | P1 |
| **FID-002 v0.7** | Gold LineVue theo miền + 3 tập (sửa FID cũ) | T07 | FID-002 v0.6 | P1 |
| **FID-025** | Hồ sơ nền (Domain Profile) + máy trạng thái | T18 | mới | P3 |
| **FID-026** | Bộ gọi lớp (DINOv2 + Qwen phiếu 2 + novelty) | T19 | cổng QĐ 304 / 306 | P3 |
| **FID-027** | Sinh nhãn theo tiêu chuẩn + provenance + L1 | T21 | mới | P4 |

## 4. EXP mới cần lập
| EXP | Task | Tên | Ghi chú |
|---|---|---|---|
| EXP-110 | T05 | Feature Dictionary + độ ổn định đo (V7) | mã đã giữ ở kế hoạch chuẩn |
| EXP-111 | T10 | Chung / riêng theo nguồn / cáp (V8) | mã đã giữ |
| EXP-112 | T20 | A/B công người (V14) | mã đã giữ |
| EXP-113 | T01 · T02 | Quy chuẩn vẽ box (V4) | APPROVED QĐ 296 |
| EXP-121 | T14 | Qwen gọi lớp (V12) | README v0.1 → sửa v0.2 |
| EXP-122 | T17 | Gán hồ sơ nền bỏ-1-video | README v0.1 DRAFT |
| **EXP-123** | T06 | Đối chứng T34 (train p23 + 19 vết audit) | mới |
| **EXP-124** | T09 | Ngưỡng nhìn thấy (V6) | mới |
| **EXP-125** | T11 | Ngưỡng dương / âm theo cáp | mới |
| **EXP-126** | T13 | Audit Hydro + 142 mask (V10, EXP-C cũ) | mới |
| **EXP-127** | T15 | RF vùng dày + nối mảnh (V11, EXP-B cũ) | mới |
| **EXP-128** | T23 | Train RF 1 lớp trên nhãn chuẩn | ⏸ QĐ 313 |
| EXP-129 · 130 · 131 | T24 · T25 · T27 | V15 · V16 · V19 | sau G5 |

## 5. Việc Andy (gom theo thời điểm)
| Khi | Andy làm | Thời gian ước |
|---|---|---|
| Ngay | duyệt **kế hoạch task này** · duyệt FID-022 / 023 / 002 v0.7 · README EXP-123 · (tuỳ) EXP-121 v0.2 / EXP-122 | đọc |
| P1 | duyệt 30–50 thẻ mẫu · gán 30 ROI × 2 lượt cách ≥ 48 giờ · ~100 ROI | ~5 giờ |
| P2 | chấm ~6 tấm mẫu âm / dương · xác nhận Hydro trên trang review · duyệt cây lớp v1.2 | ~6 giờ |
| P3 | gán 30 ảnh kiểm log · duyệt FID-024 / 025 / 026 | ~1 giờ + đọc |
| P4 | gán lô A/B · xác nhận nhãn chuẩn · quyết train | ~4–6 giờ |

## 6. Việc làm được ngay khi Andy duyệt kế hoạch này (song song)
1. **T01** — viết FID-022 (trang review 3 tầng) + chuẩn bị thẻ mẫu V4.
2. **T03** — viết FID-023 (box lineage — làm xong ý "không chặn box" Tin #1599).
3. **T06** — viết README EXP-123 (đối chứng T34).
4. **T07** — viết FID-002 v0.7 (gold theo miền + 3 tập).
5. (song song, chờ duyệt README) **T14** EXP-121 · **T17** EXP-122.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-14 | Tạo (Andy Tin #1631 "lên kế hoạch chi tiết từng task cần làm gì trước sau … có tên gọi FID … tôi sẽ duyệt") — 27 task · 7 FID (4 mới + 1 sửa + 2 về sau) · 12 EXP |
