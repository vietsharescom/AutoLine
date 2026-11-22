# ALN-RPT-046 — KẾ HOẠCH CHI TIẾT THEO TASK · v0.2 (cập nhật 17/11: QĐ 373 mã T · QĐ 374 chỉ LineVue · §8 kế hoạch đến nghiệm thu)
Mã: ALN-RPT-046 / phụ lục task | Version: v0.2 | Status: **APPROVED — QĐ 326 (Andy Tin #1705): MỌI VIỆC PHẢI THEO TỆP NÀY**; kế hoạch nào được duyệt khác → cập nhật vào RPT-046 (tệp này / KE_HOACH_CHUAN) **và ra FID** trước khi làm | Date: 2026-11-17 (§8 DRAFT chờ Andy duyệt) | Andy Tin #1699 / #1705 (ALN-324)
Nguồn: [KE_HOACH_CHUAN v1.6](ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md) §0 (QĐ 318–325) + §4 V1–V19 · [lưu đồ kiến trúc v1.5](../../Andy_Note/KIEN_TRUC_DICH_QD319.png) · [SRS v3.10](../../../iso/SRS.md) nhóm KT · [ALN-RPT-047 §00](../ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md) · bản v0.1: [KE_HOACH_CHI_TIET_TASK_v0.1](KE_HOACH_CHI_TIET_TASK_v0.1.md) (chi tiết "làm gì / đầu vào / đầu ra" của T01–T27 vẫn đọc ở v0.1 khi v0.2 không ghi lại).
Mục đích: **một danh sách duy nhất** mọi việc · FID · EXP còn phải làm, gắn ô lưu đồ, thứ tự trước–sau, cái Andy cần duyệt, có tốn tiền không.
**[QĐ 336 / 337] Hai bảng bắt buộc cho mọi task:** DỮ LIỆU = [DATASET_TABLE.xlsx](../../../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` (T07 · T35 · T37 · T44 · T45 · mọi EXP: đọc qua registry + sha) · ĐẶC TẢ = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) ← `configs/ref018_v3/` (T04 · T05 · T09 · T11 · T21 · T28 · mọi EXP đo đặc tính: theo `feature_id` + trạng thái 7 bậc; kết quả → YAML + sinh lại sổ cùng lượt).

---

## 0. Đổi so với v0.1
1. **EXP-123 = RAG vết dài mảnh** (README đã viết, 15/11). Các mã v0.1 giữ chỗ dời: đối chứng T34 **EXP-124** · ngưỡng nhìn thấy **EXP-125** · ngưỡng âm **EXP-126** · audit Hydro **EXP-127** · RF vùng dày **EXP-128** · train RF 1 lớp **EXP-129** · V15 **EXP-130** · V16 **EXP-131** · V19 nghiệm thu `_14` **EXP-132**. Mới: GPT Discovery **EXP-133** · cổng VLM A/B **EXP-134**.
2. **FID-026 = cổng VLM + Decision Policy + bộ gọi lớp DINOv2 + mức tự động** (v0.3 DRAFT) — gộp "bộ gọi lớp" T19 cũ; Qwen chỉ là adapter (QĐ 317 / 318).
3. **Thêm FID:** FID-000 v1.0 (2 cổng + đóng băng + NOT EVALUABLE) · FID-028 pixel candidate (ô 11) · FID-029 gói bàn giao (ô 54). FID-023 mở rộng thành **Candidate Store** mọi nguồn.
4. **Thêm task T28–T43** (việc phiên 49 + 50). Bỏ chữ "người L1" → "người xác nhận"; "nháp Hạng 1" → **nháp B**.
5. Không REJECT / không xoá candidate (QĐ 311 / 316) ở mọi task.

## 1. Cách đọc
| Loại | Nghĩa | Andy duyệt gì trước |
|---|---|---|
| **MÁY** | Claude làm, không phải thử nghiệm | không (QĐ 275) |
| **FID** | code vào pipeline: viết FID → test đỏ → code → test xanh | không bắt buộc (QĐ 275); **Andy muốn xem FID trước** (phiên 49) → trình FID, chờ "ok" |
| **EXP** | thử nghiệm: README → **Andy duyệt README** → chạy → báo cáo + sổ cái | **bắt buộc** (QĐ 109) |
| **NGƯỜI** | Andy chấm / xác nhận / quyết | thời gian Andy |
| **USD** | gọi GPT tốn tiền | **Andy duyệt số USD** (QĐ 318) |
Trạng thái: ✅ xong · ▶ làm được ngay · ⏳ chờ task trước · ⏸ chờ Andy.

## 2. Đường găng
> **[QĐ 373, 17/11] Đường găng hiện hành + Gantt = §6b0 (mã T).** Sơ đồ dưới là bản đồ toàn bộ task theo giai đoạn P0–P5 (15/11).
```
P0 ✅ V1–V3 · nháp B (QĐ 311) · QĐ 318–325 · lưu đồ v1.5 · SRS / SAD / FINAL đồng bộ
P1 Nền (song song, 0 USD)
 ├─ T28a FID-026 VLM Gateway Foundation ✅ (QĐ 331 / 332) · T28b Decision Policy Integration ⏳ sau T03 / T04 / T18
 ├─ T03 FID-023 Candidate Store + lineage (mọi nguồn) ─┐
 ├─ T34 FID-028 pixel candidate (ô 11) ─────────────────┤
 ├─ T04 FID-024 máy đo đặc tính + T30 sửa góc lệch sợi ─┼─→ T05 EXP-110 ổn định đo
 ├─ T07 FID-002 v0.7 vai trò data + giữ chỗ Gold + tập đo công · T36 FID-000 v1.0 2 cổng
 ├─ T01 FID-022 trang review / vẽ (3 tầng · log công · G1–G3) → T02 EXP-113 v1.1 = Pixel GT Spec (QĐ 351) + đo neo
 ├─ T47 đo bám pixel theo lớp (QĐ 351 B11, ALN-336)                  ⏸ duyệt README — EXP-139 v0.3 (QĐ 356): Hydro trước → CỔNG Andy → LineVue
 ├─ T48 Hydro Pixel GT mẫu + bảng bất đồng (sau T47, ALN-337)          ⏸ duyệt README — QĐ 358: **dùng lại RP-HY-v1 do EXP-139 Bước 1H tạo**, chỉ mở rộng sau cổng Hydro (không xây lại)
 │   [gói GT 16/11: QĐ 352–357 — FID-002 v0.7 · FID-000 v1.0 · EXP-113 v1.1 · EXP-139 v0.3 · lưu đồ v1.7 nháp, duyệt một lần ALN-339]
│   [QĐ 360 (16/11): T02 EXP-113 v1.2 DRAFT — bỏ vẽ mù, verify + đề xuất bẫy; T01 trang verify cần chế độ bẫy — README v1.2 APPROVED QĐ 361, code = ALN-345]
 ├─ T49 phân tích lại gộp nguồn + đoán nguồn + CRUSHED (ALN-338)       ⏸ duyệt README
 ├─ T33 EXP-123 RAG vết dài mảnh (+ EXP-121) Bước 0–1 local          ⏸ duyệt README
 ├─ T17 EXP-122 gán hồ sơ nền → T18 FID-025                          ⏸ duyệt README
 └─ T24b EXP-124 đối chứng T34                                        ⏸ duyệt README
P2 GPT + kho mẫu (USD từ đây)
 T31 EXP-133 GPT Discovery D0 / D1 / D2 · T32 EXP-134 cổng VLM A/B  (⏸ README + USD)
 T08 kho mẫu N1–N3 → T09 EXP-125 · T10 EXP-111 · T11 EXP-126 · T12 cây lớp v1.2 · T13 EXP-127
P3 Hệ thống: T15 EXP-128 RF vùng dày · T16 log công · T19 nối bộ gọi lớp vào cổng
P4 Good enough: T35 vẽ Gold `_14` (ô 28a, G1–G3) → T20 EXP-112 A/B công người → T21 FID-027 sinh nhãn → T22 → T23 EXP-129 train (⏸ QĐ 313)
P5 Mở rộng + bàn giao: T24 EXP-130 · T25 EXP-131 · T26 lớp khác · T27 EXP-132 nghiệm thu ~~`_14`~~ **video mới (QĐ 351 B6: `_14` chỉ thử quy trình; chưa có video mới → NOT EVALUABLE)** → T38 FID-029 bàn giao (ô 54)
Note chờ: T32b EXP-136 hoãn (Andy Tin #1919) · T32e BENT hàng đợi cải tiến
Quản trị (song song): T39 CONS-072 + SUPERSEDED · T40 lưu đồ khách EN · T41 ánh xạ 54 ô ↔ 12 bước · T42 Q-L1 · T43 commit
```

## 3. Bảng task (đủ)
| Mã | Việc | Ô lưu đồ | Loại · tài liệu | Phụ thuộc | Andy | Tiền | TT |
|---|---|---|---|---|---|---|---|
| **T01** | Trang review / vẽ 3 tầng (7 box · xem thêm · kho) + log thao tác + giây; **G1 thước đo · G2 hai lượt · G3 nguồn gợi ý ngoài hệ** cho vẽ Gold; thẻ mẫu V4 · **[QĐ 351] máy đề xuất trước + người sửa biên / mảnh / tách gộp / UNCERTAIN (B2) · lưu G1 / G2 / kết quả không ghi đè, mỗi box `may_de_xuat` / `nguoi_them` (B4) · trạng thái NO_VALID_MASK (B10) · chế độ A/B đo neo (B12)** | 25 · 28a · 42 | **FID-022** + EXP-113 Bước 0 | — | xem FID-022 · duyệt thẻ mẫu | 0 | ✅ **phần dùng cho Stage 0 + Gold `_14`** (17/11): trang verify / duyệt nhanh / đọc kết quả / xuất nhãn (ALN-345 Done · bẫy bỏ QĐ 363) · trang verify mask EXP-139 1H (ALN-342) · [FID-022 v0.1 DRAFT](../../../features/ALN-FID-022_20261117_TRANG_VERIFY_NGUOI.md) · còn M2 vẽ mask từ đầu · M5 báo cáo công · M6 test |
| **T02** | V4 đồng thuận → Annotation Spec v0.2 (intra-rater 2 lượt). **[QĐ 351] README EXP-113 v1.1 = Pixel GT Specification**: đưa nguyên văn B1–B15 CONS-075 (B2 máy đề xuất trước · B4 Gold protocol + 4 cờ độc lập + `prior_proposal_exposure` + tổ hợp cờ nghiệm thu · B8 bảng ứng viên theo lớp · B9 cổng PREFILL theo nguồn × lớp · B10 trạng thái mask · **B12 đo neo A/B ngay trong pilot 30 ROI**) — Andy duyệt README (QĐ 109) mới chạy | 28a | **EXP-113** (v1.0 APPROVED QĐ 296 · v1.1 viết theo QĐ 351) | T01 | duyệt README v1.1 · gán 2 lượt ~4 giờ | 0 | ✅ **khoá tạm (17/11)**: README v1.3 APPROVED QĐ 362 → Stage 0 chạy lô 1 (đúng 83 %) + lô 2 (27 %) · spec v0.2 **KHOÁ TẠM QĐ 372** (`configs/chuan_v02_khoa.yaml`) · "chưa xác nhận trên video khác" → kiểm khi T35 |
| **T48** | **[QĐ 351 B6 / B13 bước 5] Hydro Pixel GT trên mẫu đại diện** — **[QĐ 358] dùng lại `RP-HY-v1` do EXP-139 Bước 1H (T47) tạo; chỉ mở rộng sau cổng Hydro, không xây lại** — giữ Hydro Legacy nguyên; box chuyên gia = gợi ý vị trí, máy tìm vết pixel gần đó, Andy xác nhận; bảng bất đồng `original_annotation` · `pixel_candidate` · `human_verified` · `disagreement_reason` · `supersedes`; kiểm tra bỏ-1-cáp | 14 · K0 | README EXP mới (chưa viết) | T47 | duyệt README | 0 | ⏳ |
| **T49** | **[QĐ 351 B15 / B8] Phân tích lại 0 USD: bộ gọi lớp gộp Hydro + LineVue ↔ riêng nguồn** (chấm riêng từng nguồn) + **thử đoán nguồn từ đặc trưng** (rủi ro học tắt) + **CRUSHED chuyển nguồn** — dùng đặc trưng đã đo EXP-137 / 138, không đo mới | 16–17 | README RPT / EXP mới (chưa viết) | — | duyệt README | 0 | ⏳ |
| **T47** | **[QĐ 351 · CONS-075 B11] Đo độ đúng bám pixel theo lớp** — Reference Pixel GT nhỏ: Hydro trước (976 mask = Hydro Legacy, xác minh mẫu theo Spec, cờ `verified` / `legacy_reference`), rồi LineVue 30–50 ROI (thăm dò); báo **phủ vết trước, chất lượng mask sau**; thước phụ tỉ lệ mask nhận không sửa; ổn định tham số | 14 · 28a | **[EXP-139](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/README.md)** v0.1 DRAFT (gói GT) | T02 song song (viết) | duyệt README | 0 | ▶ README **v0.3 APPROVED QĐ 359**; Bước 0 · 1H (29 vết, kiểm code) · 2H · 4H ✅ (SC-20261116-23 / 24); Q3a + cổng §7 còn |
| **T03** | **Candidate Store**: mọi nguồn (RF · pixel · GPT Discovery) · `candidate_id` · lineage · 5 loại box · `drop_reason` (không xoá) | 13 | **FID-023** (ALN-330) | — | xem FID + trả lời Q1 | 0 | ⏸ **FID-023 v0.1 DRAFT — HOÃN (QĐ 333)**; [QĐ 339] điều kiện mở = kết quả cũ (RPT-026 · RPT-030 · EXP-118, sheet 11) + phân tích lại 0 USD cho thấy GPT có giá trị — không chờ EXP mới |
| **T04** | Máy đo đặc tính mọi candidate (REF-018 V3 Phần C), chuẩn hoá theo sợi, `validity_status` | 14–15 | **FID-024** | T03 | xem FID | 0 | ▶ **[Tin #2436] code ĐANG CHẠY** (`do_full_v5` · `ap_chuan`, EXP-140 / 141 / Stage 1) · [FID-024 v0.1 as-built](../../../features/ALN-FID-024_20261118_FEATURE_ENGINE.md) · thiếu `validity_status` (T05 EXP-110) + chuyển code vào `src/` |
| **T05** | Độ ổn định phép đo → Feature Dictionary v0.1 | 14 | **EXP-110** | T04 · T30 | duyệt README | 0 | ⏳ |
| **T06** | → dời thành **T24b** (đối chứng T34 = EXP-124) | — | — | — | — | — | — |
| **T07** | Vai trò data theo video · **giữ chỗ video Gold** (vào `gold_lock`) · **tập đo công** (Kinectrics) · ~~`_14` = Gold nghiệm thu · E3 so sánh~~ **[QĐ 351] B3 tên tập (Train · Validation · Calibration · Tập đo công · Test Gold · Reference Pixel GT) · B6 `_14` = Gold v1 có hạn chế (thử quy trình), nghiệm thu = video mới · E3 = Validation · B15 kho chung + cột nguồn / cáp / video / đoạn cáp** · **[QĐ 352] định nghĩa bộ mã tập TR / VA / CA / EF / TG / RP / LG + quy đổi tên cũ; registry `ma_tap` · DATASET_TABLE · lưu đồ v1.7 (gói GT cùng T36 / T01 / T02 / T47)** | 03–07 | **FID-002 v0.7** | — | xem FID | 0 | ✅ code 16/11 (ALN-340: `ma_tap` + `tap_con` / `chan_train` + TR-HY, QĐ 359) |
| **T08** | Kho mẫu dương / âm N1–N3 (tấm chấm mù) | K0 | MÁY + NGƯỜI (ALN-319) | T02 · T04 | chấm ~6 tấm | 0 | ⏳ |
| **T09** | Ngưỡng nhìn thấy theo số đo (V6) · **[Andy Tin #2060–#2064, 17/11] ngưỡng chấp nhận THEO LỚP: sàn = p95 vết trong `good` · trần = vết lớn nhất / ảnh `anomaly` · mốc Andy (abrasion `_04` · scratch `_09` chỉ minh hoạ — EF)** | 14–15 | **EXP-125** · đang làm qua **EXP-140 v0.5** (ALN-346, ~940 ảnh, đo từng vết + lớp) | T50 · T51 (§8) | — | 0 | ✅ **[Andy Tin #2227] chuẩn ĐÃ CHỐT = QĐ 372** (`configs/chuan_v02_khoa.yaml`, Andy chấm hình lô 2 rồi khoá ở mức chấp nhận được) — dùng cho T52 / T53, không mở lại · RPT-052 trùng RPT-049 §6–§7 (CA-054) · *lịch sử:* phân tích (17/11, Andy Tin #2226) → [ALN-RPT-052](../ALN-RPT-052_20261117_CHUAN_DO_V10_KIEM_THEO_VIDEO/README.md): "cạnh ≥ 88" mức ảnh không tách good ↔ anomaly ở mọi video (nhầm good 91 %, AUC 0,54); mức box lô 2 AUC 0,85 (lạc quan) · DEPOSIT diện tích giữ qua video (AUC 0,56–0,80) · scratch / abrasion: thư mục khách không cho ranh giới → cần nhãn box nhiều video (T52) · **chờ Andy quyết chuẩn v1.0 "có điều kiện"** · *cũ:* — EXP-140 v0.5 DONE (QĐ 367, 917 ảnh) · chuẩn v0.2 khoá tạm (QĐ 372) · tiếp: **chuẩn v1.0** theo lớp T50, kiểm bỏ-1-video trên số đã lưu (§8 bước 3, 0 USD) |
| **T10** | Đặc tính chung / riêng theo nguồn / cáp (V8) | 15 · K0 | **EXP-111** | T05 | duyệt README | 0 | ⏳ |
| **T11** | Ngưỡng dương / âm theo cáp (ALN-320) | 15 → 17 | **EXP-126** | T08 · T10 | duyệt README | 0 | ⏳ |
| **T12** | Ranh giới lớp + UNKNOWN_CLASS → cây lớp v1.2 | 08 · K0 | MÁY | T08 · T29 | duyệt cây lớp | 0 | ⏳ |
| **T13** | Audit nhãn Hydro + 142 mask (Hydro = mẫu, QĐ 324) | K0 | **EXP-127** | T02 | duyệt README | 0 | ⏳ |
| **T14** | Qwen gọi lớp trên box — **chạy chung với T33** | 16 (adapter) | **EXP-121** | — | duyệt README (+ sửa câu "GPT không chạy QĐ 201") | 0 | ⏸ |
| **T15** | RF ở vùng dày + nối mảnh (V11) | 10 | **EXP-128** | T08 · T03 | duyệt README | 0 | ⏳ |
| **T16** | Log công người đáng tin (≥ 30 ảnh) | 25 · 32 | MÁY — kiểm FID-009 + FID-022 | T01 | gán 30 ảnh | 0 | ⏳ |
| **T17** | Gán hồ sơ nền bỏ-1-video | 09 | **EXP-122** | — | duyệt README | 0 | ⏸ |
| **T18** | Module hồ sơ cáp / miền + thư viện K0 | 09 · K0 | **FID-025** | T17 đạt | xem FID | 0 | ▶ **[Tin #2436] một phần ĐANG CHẠY**: hồ sơ cáp A / B / C (px / sợi + ngưỡng theo cáp) · [FID-025 v0.1 as-built](../../../features/ALN-FID-025_20261118_HO_SO_CAP.md) · thiếu tự nhận miền / OOD (T17 EXP-122) + K0 |
| **T19** | Nối **bộ gọi lớp DINOv2** (logistic EXP-118) vào cổng làm phiếu Stage 1 · **[QĐ 351 B8 / B9, mức 2] bộ gọi theo lớp: SCRATCH DINOv2 + GPT tên tự do · DEPOSIT DINOv2 + đặc tính · ABRASION khối + 17 chỉ tiêu (không DINO) · SPACED / BROKEN / WELDED DINOv2 · CRUSHED chờ kiểm chuyển nguồn · BENT không tự động; PREFILL mở theo nguồn × lớp** | 17 · 41 | **FID-026** §3.5b | T28 | — | 0 | ⏳ |
| **T20** | A/B công người: A = **nháp B** · B = B + tầng đặc tính / gọi lớp đã kiểm (V14) · **[QĐ 351 B12] đo neo quy mô lớn (pilot nhỏ đã ở T02)** | 31–34 | **EXP-112** | G4 · T16 | duyệt README · gán lô | 0 / USD nếu có GPT | ⏳ |
| **T21** | Sinh nhãn theo tiêu chuẩn + provenance + người xác nhận | 26 · 46 | **FID-027** | T20 | xem FID · xác nhận lô | 0 | ⏳ |
| **T22** | Chuẩn hoá nhãn pilot theo V4 | 26 | MÁY + NGƯỜI | T02 | xác nhận ~2 giờ | 0 | ⏳ |
| **T23** | Train RF-DETR 1 lớp + train lại bộ gọi lớp trên nhãn chuẩn (Stage 2) | 45–47 | **EXP-129** (ALN-322) | T21 · T22 · T24b | **duyệt riêng (QĐ 313)** | 0 | ⏸ |
| **T24** | Hiệu chỉnh khách / cáp mới K-mẫu (V15) | 05 · 09 | **EXP-130** | T18 | duyệt README | 0 | ⏳ |
| **T24b** | Đối chứng T34: `p23` train lại + 19 vết audit ↔ `p23` gốc, chấm `_09` sạch (ALN-318) | 10 · 47 | **EXP-124** | — | duyệt README | 0 | ⏸ |
| **T25** | Bổ sung Hydro vào detector H0–H3 (V16, nhánh thử) | K0 → 47 | **EXP-131** | T23 | duyệt README | 0 | ⏳ |
| **T26** | Lớp khác: welded · spaced · bent · broken (V18) | 14–17 | EXP theo lớp | G5 | duyệt README | 0 | ⏳ |
| **T27** | Nghiệm thu cuối ~~trên `new_inspection_14` (V19)~~ **trên Gold v2 = video mới (T45) + tập đo công (T37)** — chấm 1 lần, 2 cổng (QĐ 351 B6 / 374) | 53 | **EXP-132** | T35 · T36 · T37 · T45 · T53 | duyệt README | 0 | ⏳ |
| **T28a** | **VLM Gateway Foundation (QĐ 332)**: `vlm_gateway.py` · `configs/vlm_gateway.yaml` · schema tên **cây lớp v1.1** · bảng luật `quyet_dinh` (đầu vào test) · `cong_lop.yaml` (mọi lớp L1) · ngân sách dừng máy · top-k · log · test T1–T7 — **chưa gọi GPT** | 16–24 | **FID-026 v0.3** APPROVED (QĐ 331) · ALN-325 | — | — | **0** | ✅ 15/11 (18 test) |
| **T28c** | **[QĐ 333] Adapter GPT thật + prompt 2 chế độ**: `goi_ten` (ảnh + 7 box nháp B đánh số + class card + đặc tính pixel → lớp / UNCERTAIN từng box) · `discovery` (ảnh + class card + hồ sơ sợi → box mới, JSON tên trường FID-023) — dùng lõi T28a (schema · trần USD · log) | 15–17 · 11 | FID-026 v0.4 | README EXP-134 duyệt | duyệt README + USD | 0 (code) | ⏳ sau README |
| **T28b** | **Decision Policy Integration (QĐ 332)**: nối `quyet_dinh` với candidate thật (Candidate Store) + đặc tính có `validity_status` + hồ sơ cáp / miền | 13–24 | FID-026 + FID-023 / 024 / 025 | **T03 · T04 · T18** (interface ổn định) · **[QĐ 333] DỪNG** — [QĐ 339] điều kiện mở = kết quả cũ + phân tích lại 0 USD, không chờ EXP-134 / 133 | — | **0** | ⏸ |
| **T29** | Quyết định nghĩa scratch **dọc / chéo** sợi (Hydro 140 / 140 chéo) → cập nhật class card + REF-018 Phần A | 08 | NGƯỜI (ALN-326) | — | **quyết** | 0 | ⏸ |
| **T30** | Sửa phép đo **góc lệch sợi** LineVue (chưa tin cậy) — điều kiện đưa hồ sơ sợi cho GPT (D1) | 09 · 14 | MÁY trong FID-024 / EXP-110 | T04 | — | 0 | ⏳ |
| **T31** | **GPT Discovery** D0 (chỉ ảnh) / D1 (+ hồ sơ sợi, ô phóng) / D2 (+ box RF, tìm vết còn thiếu) trên pilot T11 | 12 | **EXP-133** | T28 · T30 | **[QĐ 339] trước hết tra RPT-026 (1.509 box GPT zero-shot đã có trên LineVue = D0)** → chỉ viết README + USD cho phần dữ liệu cũ không trả lời | 0 trước · USD chỉ khi thiếu | ⏳ |
| **T32** | **Cổng VLM A/B** gọi tên: A ảnh sạch ↔ B + Feature Card | 16 | **EXP-134** | T28 · T04 | **[QĐ 338] dừng gọi GPT** — A = RPT-030 (702 box, sheet 11) · B = ghép RPT-030 × số đo `feature_id`, 0 USD | 0 (đã tiêu 0,072) | ⏹ |
| T32b | **[Andy Tin #1828 / #1829 / #1834] GPT gọi tên 7 lớp Hydro (236 vết) — lần này chỉ Hydro, LineVue dùng lại EXP-134; chấm tách nguồn; prompt v2.1 bỏ ngưỡng loại lỗi** (sau EXP-134 v1.1: dòng Severity làm GPT gạt scratch) | 16 | **EXP-136** | T32 | README v0.2 DRAFT · **[NOTE CHỜ — Andy Tin #1919, QĐ 351 B8]** hoãn: gọi tên 8 lớp phần lớn đã có câu trả lời (máy 0,744 > GPT M1 0,579 Hydro); nếu mở lại chỉ **thu hẹp còn SCRATCH** (GPT tên tự do = phiếu thứ hai cùng DINOv2) | ≈ 3–5 (trần 7) | ⏸ chờ |
| T32c | **[Andy Tin #1839 / #1841] Bộ gọi lớp MÁY DINOv2 + 17 chỉ tiêu cho đủ 8 lớp** — Hydro 236 vết 7 lớp (LineVue = EXP-118), so GPT M1 cùng vết; ưu tiên trước GPT (0 USD) | 17 | **EXP-137** | T32 | **DONE ĐẠT** (QĐ 347): C3 0,744 vs GPT M1 0,567 · v1.2 DONE (QĐ 348): cáp lạ 0,607 MỘT PHẦN · BENT 0,47 · ô 17 chưa chọn (đạt LV / không HY) | 0 | ✅ |
| T32d | **[Andy Tin #1860–#1865] Gọi lớp LineVue 3 lớp bằng KHỐI PIXEL máy tự gom trong box ↔ đo cả box** (pixel-first trên dữ liệu khách) | 14 → 17 | **EXP-138** | T32c | **DONE** (QĐ 349): khối ↔ box NGANG · máy 0,69 ↔ GPT 0,47 (216 box) | 0 | ✅ |
| T32e | **[HÀNG ĐỢI CẢI TIẾN — Andy Tin #1882] Đo BENT theo 5 dấu hiệu Andy** (khe không đều · dốc viền cáp · thấy sợi trong · khe xéo · khe gãy khúc → D1–D5) + máy tự dò khe quanh box (box chuyên gia lệch 2 / 15) → bộ BENT nhỏ thay 10 chỉ tiêu G (BENT hiện 0,47) | 14 → 17 | **EXP-137 §15 v1.3** (ALN-332) | T32c | README §15 DRAFT — **không trên đường găng §6b**; mở khi vào vòng cải tiến bộ gọi lớp (Andy duyệt §15 lúc đó) | 0 | ⏸ cải tiến |
| **T33** | **RAG ví dụ cho vết dài mảnh** (ô 15a): Bước 0–1 Qwen local; Bước 2 GPT | 15a | **EXP-123** (README v0.1 DRAFT) | — | duyệt README (Bước 2: USD) | 0 → USD | ⏸ |
| **T34** | **Pixel candidate** (vùng lệch nền / cấu trúc sợi) đưa vào Candidate Store · **[QĐ 351 B13 bước 4] pixel full-strip discovery đo A (RF) / B (pixel) / C (RF + pixel), không dùng box RF làm chuẩn — sau T47** | 11 | **FID-028** (mới) | T03 · T04 | xem FID | 0 | ⏳ |
| **T35** | **Vẽ Gold `_14`** theo V4 v0.2 với G1–G3; khoá hash. **[QĐ 351 B6]** `_14` = Gold v1 có hạn chế → **chỉ thử quy trình Gold (B4)**, không phải Test Gold nghiệm thu; nghiệm thu LineVue = video mới (T45), chưa có → NOT EVALUABLE · Hydro không có Test Gold detector | 28a | NGƯỜI + FID-022 | T01 · T02 · T07 · T47 | vẽ Gold | 0 | ⏹ **HOÃN — chưa cần** (Andy Tin #2162 "Gold _14 chưa dùng" · Tin #2193): không hỏi lại, không xếp đầu; mở khi Andy tự nói. Đã có sẵn: lô `G14V1` 130 ảnh · nháp B 893 đề xuất (QĐ 370) · trang `runs/ALN-EXP-113/gold_g14v1/duyet.html` sinh 16/11 theo spec TẠM QĐ 369 → **sinh lại theo QĐ 372** trước khi Andy verify (FID-022 M1) |
| **T36** | Thước good enough: **đóng băng có phiên bản · 2 cổng · PASS / FAIL / INCONCLUSIVE / NOT EVALUABLE** · **[QĐ 351] sửa §3.1 (đáp án = người verify trên đề xuất máy, cây lớp AutoLine, Gold theo V4) · 4 cờ độc lập + `prior_proposal_exposure` + tổ hợp cờ nghiệm thu (B4) · recall phần người thêm · N12 phủ vết trước, mask sau (B11) · NO_VALID_MASK / UNREVIEWED không là âm (B10) · báo theo nguồn × cáp × lớp (B7 / B9 / B15)** | 28–35a | **FID-000 v1.0** (sửa v0.9) | T07 | xem FID | 0 | ⏳ chờ T35 — code ✅ 16/11 (`cong_gt.py` M1–M11 + canary C41–C63, QĐ 359), chưa có TG / EF để chấm |
| **T37** | Thiết kế **tập đo công** độc lập (người đo khác / video chưa xem; Kinectrics) + cách đo giây / thao tác | 04 · 31–34 | trong FID-002 v0.7 + EXP-112 | T07 · T16 | quyết ai đo | 0 | ⏳ |
| **T38** | **Gói bàn giao khách** (cấu hình đóng băng · kết quả Gold · mức tự động · công người · hướng dẫn tiếng Anh) | 54 | **FID-029** (mới) | T27 | xem FID | 0 | ⏳ |
| **T39** | Lưu tư vấn GPT kiến trúc (GPT.md phiên 49 + M1 phiên 50) thành **CONS-072**; đánh dấu SUPERSEDED 9 README cũ (EXP-015 · 018 · 028 · 038 · 043 · 052 · 076 · 080 · 101) | — | MÁY (ALN-327) | — | — | 0 | ▶ |
| **T40** | Lưu đồ FINAL cũ `luu_do_stage_0_1_2` (vi / en, sinh bằng script) → thay bằng lưu đồ kiến trúc đích bản tiếng Anh cho khách | — | MÁY | — | duyệt bản EN | 0 | ▶ |
| **T41** | Ánh xạ đủ **54 ô ↔ 12 bước** trong `configs/pipeline_map.yaml` → pipeline.html | — | MÁY | — | — | 0 | ▶ |
| **T42** | Xác nhận **Q-L1**: "L1" trong QĐ 265 / 266 / 313 = "đã qua người xác nhận" | — | NGƯỜI | — | **trả lời** | 0 | ⏸ |
| **T43** | Commit phiên 49 + 50 · `Andy1011/` vào `.gitignore` hay không | — | NGƯỜI | — | **lệnh commit** | 0 | ⏸ |
| **T44** | **V3.1 (QĐ 327)**: manifest + `split_role` · `prior_exposure` · `physical_segment_group` · M05 quét ảnh dẫn xuất (`runs/` · `Andy1011/`; không truy được = UNKNOWN) · M06 lịch sử dùng theo video · M07 bề rộng sợi `_09` / `_14` · M04 cùng đoạn cáp (dHash/pHash + DINOv2 lọc → khớp điểm + hình học → Andy xác nhận) → **GOLD_PREPARATION_GATE** | 02–07 · 28a | MÁY + FID-002 v0.7 / FID-023 · **EXP-135** (M04) | QĐ 327 | — | 0 | ✅ **KHÉP (QĐ 330, Andy Tin #1726)** ở M04a + M05–M07, chia tập không đổi · **EXP-135 DỪNG, giữ tham khảo** (không v1.1, không xem 10 cặp) · còn nhỏ: DATASET_TABLE sheet 7 theo vai trò V3.1. *Lịch sử dưới:* ▶ **M05 / M06 / M07 ✅** ([V3_1/](V3_KIEM_KE/V3_1/): `_09` cáp A · `_14` cáp A PROVISIONAL · 533 ảnh dẫn xuất · `_14` = **MEASURED** QĐ 328) · **M04 = EXP-135 đã chạy**: Q3 INCONCLUSIVE · `_14` / `_09` 0 ứng viên · POSSIBLE 2 · UNKNOWN 100 (README §8 / §9) · còn: Andy tầng 3 (10 cặp) + quyết v1.1 → cột `physical_segment_group` + cổng |
| **T46** | **[QĐ 336 / 337] Hai bảng bắt buộc + máy kiểm**: sửa 10 chỗ rà Tin #1749 (link DATASET_TABLE / Sổ đặc tính ở SRS · SAD · RPT-046 · TASK · FID · EXP; bộ trạng thái 7 bậc ở FID-026 / `vlm_gateway` / EXP-134; kết quả EXP-114…118 vào sổ; bộ nhãn EXP-118 vào registry; Word RPT-046) + `check_docs.py` kiểm "hai bảng" + cảnh báo mỗi tin | — | MÁY · AIMS §13.2 D5–D7 | — | — | 0 | ✅ 15/11 (SC-20261115-21) |
| **T45** | Xin khách **video mới** cho Gold v2 + tập đo công; gán vai trò trước khi mở ảnh (QĐ 327 mục 10) | 01–02 · 28a | NGƯỜI (Andy gửi) | — | **Andy gửi** | 0 | ⏸ |
| **T50** | **[QĐ 374 · Tin #2208] Khảo sát lớp LineVue** — toàn bộ 1.250 ảnh anomaly + 991 good (lọc trùng khung trước, QĐ 227; gắn thẻ ảnh `_09` / `_14` / E3, không đo vào chuẩn): gom vết máy đã đo (EXP-140 `vet_full` 6.852 vết · nhóm Andy v5 461 box) → cụm theo đặc tính Sổ V3 cột LineVue → tấm xem theo cụm → Andy đặt tên / gộp / tách → **danh sách lớp LineVue v1** (số lớp · loại · tên) + số vết / video mỗi lớp + lớp nào đủ mở (QĐ 285) | 09–16 | MÁY + NGƯỜI · RPT mới (phân tích lại 0 USD, QĐ 339) | — | xác nhận danh sách lớp | 0 | ✅ **QĐ 376 (Andy Tin #2225 "ok"): lớp LineVue v1 = LONG_SCRATCH · ABRASION · DEPOSIT + OTHER / "khác → người xem"**; 5 lớp còn lại = giai đoạn 2 · *lịch sử:* **[Tin #2224] RÚT GỌN — khảo sát đã có ở [ALN-RPT-049](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/README.md)** (917 ảnh EXP-140 v0.5 · 61 mốc Andy theo lớp · ánh sáng → lớp, cỡ → lỗi): danh sách lớp v1 đề xuất = SCRATCH · ABRASION · DEPOSIT + OTHER / "khác → người xem" · [ALN-RPT-051](../ALN-RPT-051_20261117_KHAO_SAT_LOP_LINEVUE/README.md) (gom cụm cùng số đo, không đo lại) chỉ thêm: dữ liệu không tự tách lớp (silhouette 0,165) → giữ lớp theo mốc Andy · **chờ Andy xác nhận** |
| **T51** | **[QĐ 374] Định nghĩa lớp LineVue + dọn chỗ lẫn Hydro** (Tin #2202): viết định nghĩa từng lớp T50 từ ảnh khách (bỏ "theo Hydro" ở DEPOSIT / WELDED; Hydro → cột tham chiếu) trong `configs/ref018_v3/defect_spec.yaml` → `ref018_v3.py --excel` · ghi chú `p23_hydro1_s0` khởi tạo Hydro · box deposit lô 1 / 2 đổi lớp → Andy xem lại | 16 · Sổ A | MÁY | T50 | duyệt định nghĩa ~20 phút | 0 | ✅ **DONE — QĐ 387 (Andy Tin #2497, 18/11)** · **bổ sung phiên 71:** QĐ 407 kim loại chảy tràn LineVue = WELDED · **QĐ 408 WELDED vào lớp v1** (gọi tên luật + người, chưa train, không gộp Hydro) · QĐ 409 định nghĩa BENT (giai đoạn 2) · dạng con DEPOSIT băng keo (đen · chảy đỏ · vết keo) / sủi bọt — `defect_spec` v0.22: bản trong Technical Spec (Sổ V3 DT21) là bản dùng; "là lỗi" cập nhật luật 3 vùng QĐ 380 (số TẠM, James hiệu chỉnh) · *lịch sử:* viết xong 17/11: `defect_spec.yaml` v0.5 — cột `pham_vi_gd1` + `dinh_nghia_linevue` cho 3 lớp + OTHER (từ RPT-049 · QĐ 212 / 278 / 283 / 372); 5 lớp còn lại ghi GIAI ĐOẠN 2; "theo Hydro" → "[tham chiếu Hydro, giai đoạn 2]"; Sổ V3 sheet A sinh lại · ghi chú `p23` trong `configs/stage1_nhap.yaml` · deposit lô 1 / 2 **không đổi lớp** (định nghĩa LineVue vẫn gồm sém / cháy tối) |
| **T52** | **= [ALN-EXP-141](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) **v0.3 APPROVED (QĐ 378, Tin #2307 "duyệt EXP-141") — ✅ **DONE (PILOT) 18/11** [RPT-054](../ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md): tìm vết ĐẠT 0,97 (lạc quan) · cờ `d_canh` KHÔNG ĐẠT · công chưa đo sạch → QĐ 382 PILOT DONE, sang Stage 1 OPERATE (sửa trạng thái phiên 71, Tin #2852) · *lịch sử:* trước đó v0.2 DRAFT (QĐ 377, Tin #2301: tư vấn CONS-077 duyệt — màn hình cờ màu + đồng hồ · 6 chỉ tiêu + mức đạt · sửa Sổ + kiểm tương đương lô 2 trước) — chờ Andy duyệt README v0.2 · PILOT, không nghiệm thu** · **[Tin #2229] trước khi chạy: code `ap_chuan` (src/) đọc ngưỡng từ Sổ DT15 = `configs/chuan_v02_khoa.yaml` (QĐ 372) — không viết cứng số 88 trong script; nối sau nháp B để MỌI lô mới tự so ngưỡng** · **Stage 0 lượt 3 theo chuẩn QĐ 372** (trước ghi "v1.0" — T09 ✅ = QĐ 372): lô 20 ảnh mới từ video DEV chưa dùng (không `_09` / `_14`) · nháp B đóng băng + bộ gọi lớp + chuẩn v1.0 → trang verify (FID-022) → Andy verify → đúng / sửa / công người so lô 1 / 2 | 25 · 28–35 | EXP-141 (README v0.3 APPROVED QĐ 378) | T09 · T51 | — | 0 | ✅ **DONE (PILOT)** — [ALN-RPT-054](../ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) · QĐ 379 / 380 · Stage 0 PILOT DONE (QĐ 382, Tin #2394) · còn mở → đo trong Stage 1 (T53): luật 3 vùng (T54) · chất lượng mask · recall độc lập (T45) |
| **T54** | **[QĐ 380, Andy Tin #2375–#2377] Luật "là lỗi" 3 vùng** (chắc chấp nhận → máy cho qua · không chắc → cờ người quyết · chắc lỗi → máy gán, người kiểm mẫu) — số TẠM theo độ sáng `sang` (< 0,229 / > 16,2 L*) trong `chuan_v02_khoa.yaml` `buoc_2_ba_vung_tam` (ALN-RPT-054 §0c); việc: code `ap_chuan` hỗ trợ 3 vùng + trang chấm "một câu" (D3) → kiểm trên video mới (T45). EXP-142 HOÃN (Andy: không thử thêm) · **T52 / EXP-141 DONE (PILOT) — [ALN-RPT-054](../ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md)** | 25–26 |
| **T53** | **Stage 1 vận hành LineVue ≥ 3 lô** (mỗi lô ~20–30 ảnh DEV): nháp B + bộ gọi lớp + chuẩn v1.0 → người xác nhận → nhãn có provenance (T21) + log công từng lô (T16) → công / ảnh có giảm qua các lô không | 25–27 · 42 | **OPERATE theo AIMS §15.4 — không README** (QĐ 381 / 382; README chỉ cho PILOT) · `stage1_chon_lo.py` → `stage1_trang.py` → `kiem_trang_cham.py` → `stage1_xu_ly_lo.py` | T52 | **chấm lô ~1 giờ / lô** (Andy giữ quyền xác nhận nhãn) | 0 | ▶ **IN PROGRESS — BƯỚC KẾ (sau T55 chốt, RPT-058 §9)** — lô Y143 (24 ảnh · 169 box) + OP02 (20 ảnh · 128 box) dựng + tự kiểm 0 lỗi · chưa chấm · nhãn xác nhận 0 · **thêm vào lô:** gọi tên 2 tầng (17 chỉ tiêu + luật dạng con / WELDED, ALN-393) + 4 cờ spec (QĐ 406) + lọc box trước gom lại (ALN-376) · train RF-DETR = T23, Andy quyết riêng |
| **T55** | **[Andy Tin #2504–#2510] Chuẩn xước LineVue theo Hydro + good / anomaly** — [ALN-RPT-055](../ALN-RPT-055_20261119_PHAN_TICH_CHI_TIEU_XUOC_HYDRO_LINEVUE/README.md): B1 góc trục vết LineVue ✅ (không chuyển từ Hydro, AUC 0,50–0,57) · B2 Sổ: nhám ≡ cạnh, `sang` 56 % = 0 ✅ · **B3 Andy kiểm trang 3 vùng bề rộng** (`runs/STAGE1/khao_sat_xuoc/de_xuat_xuoc.html`) → B4 QĐ chuẩn → YAML `buoc_2_ba_vung_tam` chỉ tiêu `rong_p90` theo cáp → B5 áp lô Y143 / OP02 / OP03 → chỉ số lô (T53) · cờ "nghi khe sợi" cáp B / C (dài ≥ 5 sợi + góc < 5°) chỉ hiện, không quyết | 25–27 | OPERATE (QĐ 382) — không EXP · CONS-078 (Copilot) giai đoạn 2–6 KHÔNG mở | T54 · T53 | **kiểm trang ~30 phút + QĐ chuẩn** | 0 | ✅ **CHỐT phiên 71 (21/11, Andy Tin #2850)** — thử technical spec phiên 68–71 khép: [ALN-RPT-058](../ALN-RPT-058_20261121_TONG_KET_THU_NGHIEM_TECHNICAL_SPEC/README.md) · vai spec QĐ 406 (gọi tên chính · cờ phụ, không lọc) · ngưỡng theo lớp `defect_spec` v0.22 (TẠM / MEASURED, chỉ cờ / điền sẵn) · QĐ 396–409 · ngưỡng chỉnh tiếp TRONG VẬN HÀNH (T53) · *B3 (Andy kiểm trang bề rộng xước) chuyển thành việc chờ Andy ALN-368, không chặn* |

## 4. FID cần làm (đủ)
| FID | Tên | Ô | Task | Trạng thái |
|---|---|---|---|---|
| **FID-000 v1.0** | Thước good enough: đóng băng · 2 cổng · NOT EVALUABLE (sửa v0.9) | 28–35a | T36 | **v1.0 APPROVED (QĐ 359, 16/11, SC-20261116-20)** — [sửa 17/11 Tin #2184: ô này ghi "chưa viết" là cũ] |
| **FID-002 v0.7** | Vai trò data theo video · giữ chỗ Gold · tập đo công (sửa v0.6) | 03–07 | T07 · T37 | **v0.7 APPROVED (QĐ 359, 16/11, SC-20261116-20)** |
| **FID-022** | Trang review / vẽ 3 tầng · log công · G1–G3 | 25 · 28a · 42 | T01 · T16 · T35 | **[v0.1 DRAFT](../../../features/ALN-FID-022_20261117_TRANG_VERIFY_NGUOI.md) (17/11, Tin #2189 — ghi lại phần đã code + thiếu M1–M6, để đó)** · **code phần B đã có + đã dùng** (ALN-345 Done): `scripts/trang_verify_de_xuat.py` (box + lớp, log `active_seconds`, test) · `scripts/trang_duyet_nhanh.py` (✓ / ✗, Stage 0) · `scripts/nhan_verify_de_xuat.py` · EXP-139 `trang_verify_1h.py` (mask) — [17/11 Tin #2186] |
| **FID-023** | Candidate Store + lineage mọi nguồn | 13 | T03 | **v0.1 DRAFT** (15/11) |
| **FID-024** | Feature engine (+ sửa góc lệch sợi) | 14–15 | T04 · T30 | **v0.1 DRAFT as-built** (18/11, Tin #2436) — ghi code đang chạy, chờ Andy duyệt |
| **FID-025** | Hồ sơ cáp / miền + thư viện K0 | 09 · K0 | T18 | **v0.1 DRAFT as-built** (18/11, Tin #2436) — phần hồ sơ cáp A / B / C, chờ Andy duyệt |
| **FID-026** | Cổng VLM + Decision Policy + bộ gọi lớp DINOv2 + mức tự động (+ RAG ô 15a khi EXP-123 đạt) | 15a–24 · 41 · 49 | T28 · T19 | **v0.3 APPROVED (QĐ 331)** — ✅ phần nền code xong (`vlm_gateway.py`, 18 test, 0 USD) · còn: nối FID-023 / 024 + adapter GPT (EXP-133 / 134) |
| **FID-027** | Sinh nhãn theo tiêu chuẩn + provenance + người xác nhận | 26 · 46 | T21 | chưa viết |
| **FID-028** | Pixel candidate | 11 | T34 | chưa viết (mới) |
| **FID-029** | Gói bàn giao khách | 54 | T38 | chưa viết (mới) |

## 5. EXP cần làm (đủ — mã sau đánh số lại)
| EXP | Task | Tên | Tiền | Trạng thái |
|---|---|---|---|---|
| EXP-110 | T05 | Feature Dictionary + độ ổn định đo (V7) | 0 | chưa viết |
| EXP-111 | T10 | Chung / riêng theo nguồn / cáp (V8) | 0 | chưa viết |
| EXP-112 | T20 · T37 | A/B công người (V14) | 0 / USD | chưa viết |
| EXP-113 | T01 · T02 | Quy chuẩn vẽ box V4 | 0 | **APPROVED** (QĐ 296) — Bước 0 |
| EXP-121 | T14 | Qwen gọi lớp (chạy chung T33) | 0 | README v0.1 DRAFT |
| EXP-122 | T17 | Gán hồ sơ nền bỏ-1-video | 0 | README v0.1 DRAFT |
| **EXP-123** | T33 | RAG ví dụ cho vết dài mảnh | 0 → USD | **README v0.1 DRAFT** |
| **EXP-124** | T24b | Đối chứng T34 (train `p23` + 19 vết audit) | 0 | chưa viết (v0.1 ghi "EXP-123") |
| **EXP-125** | T09 | Ngưỡng nhìn thấy (V6) | 0 | chưa viết |
| **EXP-126** | T11 | Ngưỡng dương / âm theo cáp | 0 | chưa viết |
| **EXP-127** | T13 | Audit Hydro + 142 mask (V10) | 0 | chưa viết |
| **EXP-128** | T15 | RF vùng dày + nối mảnh (V11) | 0 | chưa viết |
| **EXP-129** | T23 | Train RF 1 lớp + bộ gọi lớp trên nhãn chuẩn (Stage 2) | 0 | ⏸ QĐ 313 |
| **EXP-130 · 131 · 132** | T24 · T25 · T27 | V15 K-mẫu · V16 Hydro · V19 nghiệm thu `_14` | 0 | sau G5 |
| **EXP-133** | T31 | GPT Discovery D0 / D1 / D2 | 0 trước (RPT-026 = D0 có sẵn) · USD chỉ phần thiếu (QĐ 339) | chưa viết — tra RPT-026 trước |
| **EXP-134** | T32 | **[QĐ 333 / 334] GPT gọi tên 7 box nháp B (pilot 23 + Q4 30 ảnh) · A0 class card / A1 + số đo đặc tính** | 0,072 USD đã tiêu · **dừng gọi GPT (QĐ 338)** | APPROVED v1.0 (QĐ 335) → **phần GPT dừng (QĐ 338)**: A0 = RPT-030 · A1 nếu cần = ghép 0 USD |
| **EXP-135** | T44 | M04 cùng đoạn cáp giữa video (DINOv2 + dHash → SIFT + hình học → Andy; P1 / P2 / N1 / N2) — QĐ 327 | 0 | **APPROVED v1.0 (QĐ 328) · đã chạy: Q3 INCONCLUSIVE, `_14` / `_09` 0 ứng viên** · chờ Andy tầng 3 + v1.1 |

## 6. Andy cần làm (gom)
| Khi | Andy | Ước |
|---|---|---|
| **Ngay** | duyệt **TASK v0.2 này** · xem + "ok" **FID-026 v0.3** (T28) · quyết **scratch dọc / chéo** (T29) · trả lời **Q-L1** (T42) · duyệt README **EXP-123** (+ 121) · (tuỳ) EXP-122 · EXP-124 · lệnh **commit** (T43) | đọc + vài câu trả lời |
| P1 | xem FID-022 / 023 / 024 / 002 v0.7 / 000 v1.0 · duyệt thẻ mẫu V4 · gán 30 ROI × 2 lượt | ~5 giờ |
| P2 | duyệt README + **USD** EXP-133 / 134 · chấm ~6 tấm mẫu · duyệt cây lớp v1.2 | ~6 giờ |
| P4 | **vẽ Gold `_14`** (G1–G3) · gán lô A/B · xác nhận nhãn chuẩn · quyết train | ~6–8 giờ |

## 6b0. ĐƯỜNG GĂNG tới nghiệm thu Stage 0 — **viết bằng mã T (QĐ 373, Andy Tin #2192 "SỬA LẠI")** · thu gọn "vừa đủ" (QĐ 362)
> **[Tin #2210, 17/11] Kế hoạch đầy đủ từ đầu đến nghiệm thu = §8** (giai đoạn 1 LineVue, DRAFT chờ Andy). Bảng dưới = phần đã làm (T01 / T02) + lịch sử.
**[QĐ 373] Một hệ mã duy nhất = T (bảng §3).** Mã cũ V1–V19 (KE_HOACH_CHUAN §4) và G1–G9 (phiên 56, Claude tự đặt khi Andy Tin #2003 hỏi "trình tự ưu tiên, tập trung đúng gant" — RPT-038 §9b T57) **chỉ còn ở cột "Mã cũ"**, không dùng để gọi việc. "G1–G3" từ nay chỉ còn nghĩa *hỗ trợ vẽ Gold* (G1 thước đo · G2 hai lượt · G3 nguồn gợi ý — T01 / T35). Việc mới → thêm **T** vào §3 trước.
Nghiệm thu chấm **hệ thống đang vận hành đóng băng** (nháp B, QĐ 311) — không chờ code khối đích. Đường găng = **thước + Gold + đo công**; khối đích (T04 / T05 Feature Engine…) chạy **song song** khi Andy đang chờ.
**Gantt (máy sinh, QĐ 373):** nguồn `configs/gantt_task.yaml` (thứ tự + ngày ước) + cột TT bảng §3 (trạng thái) · sinh lại: `python scripts/gantt_task.py` · hình ở §8.

| Thứ tự | Task | Việc | Ai | Phụ thuộc | TT | Mã cũ |
|---|---|---|---|---|---|---|
| 1 | **T01** | Trang verify đề xuất máy + log công (ALN-345) · FID-022 v0.1 | Claude | — | ✅ phần Stage 0 / Gold | G1 · V4 |
| 2 | **T02** | Stage 0: 20 ảnh · nháp B 136 đề xuất · không bẫy (QĐ 363) → Andy verify → bất đồng → **spec v0.2 KHOÁ TẠM QĐ 372** (`configs/chuan_v02_khoa.yaml`: lỗi = cạnh ≥ 88 · lớp v0.5 + chặn abrasion · abrasion theo vùng sáng) · bỏ V1r + bước D (QĐ 362) | Claude → Andy | T01 | ✅ khoá tạm | G2 · G3 · G5 (G4 · G6 bỏ) · V4 |
| 3 | **T35** | **Gold `_14`** máy đề xuất + Andy verify toàn ảnh (thử quy trình, QĐ 351 B6): lô `G14V1` **130 ảnh** (good 94 · anomaly 36, GOLD_TG; theo `runs/STAGE1/lo_G14V1/danh_sach.json`) · nháp B 893 đề xuất (QĐ 370) · **sinh lại trang theo QĐ 372** (FID-022 M1) → Andy verify → Gold TG-LV-v1 | Andy + máy | T02 · T07 ✅ · T47 ✅ | ⏹ **HOÃN — chưa cần** (Andy Tin #2162 / #2193) · không hỏi lại | G7 · (V19 cũ) |
| 4 | **T36** | Đóng băng nháp B + chấm thử cổng 1 trên `_14` (FID-000 v1.0) | Claude | T35 | code ✅ · hoãn theo T35 | G8 |
| 5 | **T27** | **Nghiệm thu chính thức** cổng 1 + 2 (EXP-132) | — | **T45 video mới** + **T37 tập đo công** | ⏳ ngoài | G9 · V19 |
**[QĐ 374, 17/11] PHẠM VI: giai đoạn 1 = chỉ LineVue (PA 2)** — chuẩn + model theo good / anomaly khách, **số lớp / loại / tên lớp do khảo sát LineVue quyết** (Tin #2208; hiện thấy scratch · abrasion · deposit); Hydro · cáp khác · lớp hiếm · > 8 lớp = **giai đoạn 2** (task Hydro T47 / T48 / T49 · ALN-350 V5 xếp giai đoạn 2). **Việc chờ Andy nói thời điểm (chưa làm):** dọn 3 chỗ lẫn Hydro (Tin #2202) — (a) viết lại định nghĩa 3 lớp LineVue trong `defect_spec.yaml` (deposit / welded đang "theo Hydro") · (b) ghi chú `p23_hydro1_s0` khởi tạo trọng số Hydro · (c) chuẩn LineVue chỉ đọc cột LineVue Sổ V3; rồi kiểm ngưỡng theo video EXP-140 (0 USD) → chốt chuẩn → Stage 0 lô mới.
**Song song (không chặn):** **T45** Andy gửi khách ngay · **T16** log công → **T37** · **T04 / T05** FID-024 Feature Engine (Claude, lúc Andy làm T35) · ALN-341 đồng bộ ISO · ALN-350 pipeline 2 nguồn (backlog, chưa là T — Andy duyệt mới thêm).

## 6b. Thứ tự phiên tới (Andy Tin #1704) — *LỊCH SỬ (15/11); thứ tự hiện hành = §6b0 theo mã T (QĐ 373). Cột "Bước" dưới là số thứ tự cũ, không phải mã việc.*
| Bước | Việc | Task | Ai | Tiền |
|---|---|---|---|---|
| 0 | Andy: duyệt TASK v0.2 · "ok" **FID-026 v0.3** · quyết scratch dọc / chéo · Phần D "loại box" → "ẩn, vẫn lưu" · vai trò `_09` / tập đo công · lệnh commit | T29 · T42 · T43 | Andy | 0 |
| 1 | **Code cổng VLM (FID-026)** — làm TRƯỚC: nền cho GPT Discovery, A/B, RAG, Decision Policy — **✅ phần nền xong 15/11 (FID-026 v0.3 APPROVED, QĐ 331): `src/autoline/vlm_gateway.py` + `configs/vlm_gateway.yaml` + `configs/cong_lop.yaml` + 18 test** · phần nối Store / đặc tính chờ T03 / T04 → **tiếp: bước 2** | **T28** | Claude | 0 (chưa gọi GPT) |
| **★** | **[QĐ 334] KIẾN TRÚC VẬN HÀNH PILOT:** `RF-DETR (nháp B ✅) → Feature Engine (T04 / T05) → Technical Spec (REF-018 V3 ✅ · V4 T01 / T02) → GPT + class card (T28c · EXP-134) → Andy review (T16) → Verified Spec Data (T21 FID-027) → RF-DETR training (T23 EXP-129) → Gold (T35 · T36 · T27)`. **Song song:** bước 1b (EXP-134) ∥ FID-000 v1.0 (T36) + V4 Bước 0 (T01 / T02). **Sau EXP-134:** ĐẠT → T20 EXP-112 A/B công người · đạt nhờ số đo → T04 FID-024 + EXP-110 · không đạt → giữ nháp B + người chọn lớp · rồi EXP-133 | — | Claude → Andy | — |
| **1b** | **[QĐ 333] GPT đơn giản trước:** README **EXP-134** (mục tiêu B — GPT gọi tên 7 box nháp B, Stage 1, ước USD) → Andy duyệt → code **T28c** → chạy → báo cáo · rồi README **EXP-133** (mục tiêu A — Discovery). T28b + FID-023 hoãn tới khi đạt. **[QĐ 338 / 339] Đổi: tra kết quả cũ trước (RPT-030 · RPT-026 · EXP-118 — DATASET_TABLE sheet 11), không chạy GPT mới khi dữ liệu cũ trả lời; EXP-134 dừng gọi GPT** | T32 · T28c · T31 | Claude → Andy | 0 trước |
| 2 | Song song: FID-000 v1.0 (2 cổng) · FID-002 v0.7 (vai trò data) · ~~FID-023 (Candidate Store)~~ hoãn (QĐ 333) | T36 · T07 | Claude | 0 |
| 3 | V4: README EXP-113 v1.1 (**= Pixel GT Specification theo QĐ 351 / CONS-075**: G1–G3, 5 loại box, scratch, B1–B15) + FID-022 trang vẽ ∥ README **T47** đo bám pixel → Andy duyệt từng README → **V4 Bước 0** (kèm đo neo A/B) · T47 chạy | T01 · T02 · T47 | Claude → Andy | 0 |
| 4 | EXP-123 RAG (+ EXP-121 chạy chung) Bước 0–1, chỉ khi Andy duyệt README | T33 · T14 | Andy duyệt → Claude | 0 |
| 5 | Gửi CONS-073 / 074 → báo cáo tổng hợp → chỉnh TASK nếu cần | — | Andy gửi → Claude | 0 |
| 0b | ~~Andy rà chéo V3~~ ✅ **QĐ 327** (phiên 51) → T44 M05–M07 ✅ · `_14` MEASURED ✅ (QĐ 328) | T44 | Andy | 0 |
| **0c** | **[phiên 51, QĐ 328] EXP-135 M04** (cùng đoạn cáp): ✅ đã chạy (Q3 INCONCLUSIVE · `_14` / `_09` 0 ứng viên) — **giữ làm tham khảo**; README v1.1 không làm (QĐ 329) | T44 | — | 0 |
| **0c'** | **[QĐ 329] M04a — cùng lượt quay?** kiểm metadata (tên tệp · ngày · EXIF · kích thước / mã hoá JPEG) + trình tự / khoảng số khung của 17 mã video → bảng cặp "cùng lượt / khác lượt / chưa rõ" → cột `luot_quay` V3.1. Chỉ khi chia tập cần mới mở rộng sang cùng đoạn cáp | T44 | Claude | 0 | ✅ **xong**: `_09` / `_14` không liên kết · old 2+3(+4) một buổi (DEV) · không đổi chia tập |
| 0d | Andy gửi khách: xin **video mới** (Gold v2 + tập đo công) + hỏi GPS / thời gian / mã cột (EXP-135 §6) | T45 | Andy | 0 |

### 6d. [QĐ 330, phiên 51] Quay lại kế hoạch — T44 khép · 6 vấn đề tư vấn (Andy Tin #1726) — ĐỀ XUẤT, chờ Andy
T44 **khép** (M04a + M05–M07 ✅, chia tập không đổi; EXP-135 dừng — tham khảo). Bước tiếp theo §6b = **bước 1 T28 FID-026**.
| # | Vấn đề tư vấn | Claude đánh giá | Ghi vào task nào |
|---|---|---|---|
| 1 | Thiếu EXP-135 trong V3 | ✅ đã có (V3 §7, QĐ 327–329) — nay khép | T44 |
| 2 | FID-026 triển khai trước dependency | **✅ QĐ 332 (Andy Tin #1728): T28a làm ngay (xong) · T28b sau FID-023 / 024 / 025** — FID-026 đọc candidate từ FID-023 + đặc tính từ FID-024 chưa có → tách **T28a skeleton** (adapter VLM · Decision Policy · schema tên v1.1 · test với candidate giả, 0 USD) và **T28b integration** (nối Candidate Store + Feature Engine, sau T03 / T04) | T28 |
| 3 | Candidate Store chưa đủ lineage pixel / GPT | Đúng — viết vào FID-023 (nguồn · tham số · phiên bản · split_role kế thừa, QĐ 327 mục 8) | T03 |
| 4 | Gold + độc lập theo đoạn cáp chưa khoá | Phần lượt quay ✅ (M04a); ghi khoá `split_role` / `prior_exposure` / `gold_lock` vào FID-002 v0.7 + FID-000 v1.0 | T07 · T36 |
| 5 | Feature Engine dùng feature chưa VALIDATED | Đúng — FID-024: feature chỉ vào cổng / luật khi trạng thái VALIDATED (EXP-110 đo ổn định) | T04 · T05 |
| 6 | Train RF-DETR chưa có cổng cho nhãn tự sinh | Đúng (P1) — FID-027 + EXP-129: chỉ train nhãn đã người xác nhận / đạt cổng; nhãn máy chưa xác nhận không vào train | T21 · T23 |

### 6c. Rà chéo V3 — GPT trả lời CONS-074 (15/11, nguyên văn đã lưu) — **ĐÃ QUYẾT: QĐ 327** (Andy Tin #1716 duyệt [báo cáo tổng hợp CONS-074 v1.0](../../consultations/ALN-CONS-074_20261115_CONSULTATION_REPORT_TONG_HOP_RA_CHEO_V3.md) §4: GPT ×2 + Grok) → `_14` Gold v1 có hạn chế · `_09` pilot đo công · E3 DEV_REGRESSION · CALIB độc lập để trống · T44 / T45. Bảng dưới = đề xuất GPT lượt 1 (lịch sử).
**Claude đã kiểm 3 "lệch số" GPT nêu (V0, manifest `V3_KIEM_KE/manifest_linevue_v3.csv`) — không có lỗi số, chỉ do phiếu ghi chưa rõ:** (a) 15 video = **1.782** ảnh **gồm** 20 ảnh E3 → phát triển trừ E3 = 1.762 ✔ · (b) `_09` ±30 khung quanh frame 72 chỉ có **đúng 1 ảnh** (khung kề gần nhất 12 và 108) → 194 − 1 = 193 ✔ · (c) `_14`: 223 Shadow + **2 vừa Discoloration vừa Shadow** + 1 không nhóm = 226 (chồng lấp, không đếm sai) ✔.
| Đề xuất GPT | Mức | Đưa vào |
|---|---|---|
| Kiểm **cùng đoạn cáp vật lý** giữa video (lọc DINOv2 / dHash → xác minh SIFT + hình học → người xác nhận khó; MATCHED / POSSIBLE / NO_MATCH / UNKNOWN); chia theo `physical_segment_group` | P0 | **T44** |
| `_14` **không** là Gold sạch → COMPROMISED_GOLD / AUDIT_BENCHMARK (`prior_exposure = CATEGORY_ONLY`); Gold sạch = **video mới** (Gold v2) | P0 | T35 · T27 — **Andy quyết** |
| Không tạo CALIBRATION "độc lập" từ video đã phát triển; CALIB độc lập cần data mới | P0 | T07 (FID-002 v0.7) — **Andy quyết** |
| `_09` = effort pilot **có điều kiện** (ghi prior exposure); tập đo công phải có nhãn tham chiếu đo chất lượng cùng lúc | P0 | T37 |
| E3 → **DEV_REGRESSION_BENCHMARK** (không dùng làm bằng chứng good enough, không vào RAG / prompt) | P1 | T07 — **Andy quyết** |
| `gold_lock` theo **lineage** (asset_id · parent · transform · split_role kế thừa) — khoá cả crop / tile / overlay / embedding / RAG index / annotation / log | P0 | T44 + FID-023 (lineage) |
| 10 kiểm máy **M01–M10** + cổng **GOLD_PREPARATION_GATE** (chưa qua → chưa vẽ Gold cuối) | P0 | **T44** |
| Lớp hiếm thiếu mẫu → **INCONCLUSIVE theo lớp**, không gộp lớp cha để PASS; bootstrap theo video / đoạn cáp | P1 | T36 (FID-000 v1.0) |
| old_old_defect_folder = reference / exploratory | P1 | T07 |
| Mô hình dữ liệu Customer → Cable → Physical Segment → Video → Frame → Derived → Annotation | P1 | T07 · T44 |

**T44 (mới)** — **V3.1: kiểm máy M01–M10 + cùng đoạn cáp + lineage + GOLD_PREPARATION_GATE** · ô 02–07 · MÁY + FID-002 v0.7 / FID-023 · phụ thuộc: Andy rà chéo V3 (bước 0b) · 0 USD · TT ⏳.

**FID-026 trước EXP-121:** EXP-121 (Qwen gọi lớp) theo QĐ 318 là nghiên cứu sau, nay chạy chung với EXP-123 (bước 4) và cần README duyệt; FID-026 là code nền 0 USD mà mọi thử nghiệm VLM sau đều dùng.

## 7. Làm được ngay (0 USD, không cần duyệt README)
1. ~~**T36** FID-000 v1.0 · **T07** FID-002 v0.7 — viết FID.~~ ✅ cả hai APPROVED QĐ 359 (16/11).
2. **T03** FID-023 · **T34** FID-028 · **T01** FID-022 — viết FID.
3. **T39** CONS-072 + SUPERSEDED · **T40** lưu đồ EN · **T41** ánh xạ 54 ô.
4. **T28** code cổng VLM — ngay khi Andy "ok" FID-026 v0.3.

## 8. KẾ HOẠCH TRIỂN KHAI GIAI ĐOẠN 1 — LINEVUE, TỪ ĐẦU ĐẾN NGHIỆM THU (Andy Tin #2210 · QĐ 373 mã T · QĐ 374 PA 2) — **APPROVED QĐ 375 (Andy Tin #2223)** · thứ tự: T45 (Andy) ∥ T50 ✅ → T51 ✅ → T09 ✅ (QĐ 372) → T52 (EXP-141) → **T53 ▶ đang làm** (T55 spec ✅ chốt 21/11) — *cập nhật phiên 71, Andy Tin #2851*
**Phạm vi:** chỉ LineVue (QĐ 374). Lớp do khảo sát LineVue quyết (Tin #2208). Hydro · cáp khác · lớp hiếm · Stage 2 train = **ngoài** kế hoạch này (giai đoạn 2 / duyệt riêng QĐ 313).
**Đích nghiệm thu (T27):** trên **video mới** của khách (Gold v2, T45) — **cổng 1** chất lượng nháp so Gold (FID-000 v1.0, ngưỡng hiện TẠM) **và cổng 2** công người / ảnh trên tập đo công (T37) giảm so vẽ tay → PASS / FAIL / INCONCLUSIVE / NOT EVALUABLE. Chưa có video mới → T27 = NOT EVALUABLE (QĐ 322).
**Đã có (không làm lại):** nháp B đóng băng (QĐ 311) · bộ gọi lớp v0.5 (332 box Andy) · chuẩn v0.2 khoá tạm (QĐ 372) · trang verify / duyệt nhanh / đọc kết quả (FID-022 v0.1) · thước 2 cổng code (FID-000 v1.0, `cong_gt.py`) · vai trò data (FID-002 v0.7) · đo vết 917 ảnh (EXP-140) · Stage 0 lô 1 (đúng 83 %) / lô 2 (27 %).
**Gantt** (`python scripts/gantt_task.py`; ngày = ước Claude, 1 phiên ≈ 1 buổi; mốc Andy / khách có thể dời):

![Gantt giai đoạn 1 LineVue → nghiệm thu](figs/gantt_task.png)


### 8.1. Các bước (theo thứ tự, mã T)
| # | Task | Việc | Đầu ra | Tiêu chí đạt | Andy | Tiền | Ước |
|---|---|---|---|---|---|---|---|
| **P1 — Chuẩn LineVue** | | | | | | | |
| 1 | **T50** | Khảo sát lớp LineVue toàn bộ ảnh (lọc trùng, gắn thẻ `_09` / `_14` / E3) — cụm vết đã đo → tấm xem → Andy đặt tên | RPT khảo sát + **danh sách lớp LineVue v1** (số · loại · tên · số vết / video) | mọi vết anomaly thuộc 1 lớp hoặc OTHER / "khác"; lớp mở theo QĐ 285 (≥ 30 vết / ≥ 5 video) | xếp cụm 1–2 giờ · **QĐ danh sách lớp** | 0 | 1 phiên |
| 2 | **T51** | Định nghĩa lớp LineVue (từ ảnh khách) + dọn lẫn Hydro | `defect_spec.yaml` + Sổ V3 sheet A · ghi chú `p23` | không còn chữ "theo Hydro" trong định nghĩa LineVue; test xanh | duyệt ~20 phút | 0 | 0,5 phiên |
| 3 | **T09** | **Chuẩn đo v1.0:** mỗi lớp T50 → chỉ tiêu + ngưỡng lỗi ↔ chấp nhận từ good / anomaly; **kiểm theo từng video** (bỏ-1-video) trên số EXP-140 đã lưu; so "cạnh ≥ 88" với z theo nền video | RPT + `configs/chuan_v10.yaml` | ngưỡng giữ trên video không dùng để chọn (tỉ lệ nhầm good / bắt anomaly báo theo video); lớp không đạt → "người xem" | **QĐ chốt chuẩn v1.0** | 0 | 1–1,5 phiên |
| **P2 — Stage 0 + đo công** | | | | | | | |
| 4 | **T52** | Stage 0 lượt 3: 20 ảnh DEV mới theo chuẩn v1.0 → Andy verify | nhãn + công người · so lô 1 / 2 | % đúng ≥ lô 1 (83 %) trên chuẩn đã chốt; công / ảnh ghi được | duyệt README · verify ~1 giờ | 0 | 1 phiên + Andy |
| 5 | **T16** | Log công đáng tin (cùng T52 / T53, ≥ 30 ảnh) | `cong.json` theo lô · bảng giây / ảnh | đủ ≥ 30 ảnh, có `active_seconds` + số thao tác | — | 0 | trong T52 / T53 |
| 6 | **T37** | Thiết kế **tập đo công** độc lập (video chưa xem; vẽ tay ↔ sửa nháp, cùng người) | thiết kế trong FID-002 v0.7 + README EXP-112 | người đo + video + cách tính chốt trước khi đo | quyết người đo | 0 | 0,5 phiên |
| **P3 — Thước + Gold thử** | | | | | | | |
| 7 | **T35** | Gold `_14` thử quy trình (máy đề xuất theo chuẩn v1.0 → Andy verify toàn ảnh) — **⏹ hoãn tới khi Andy mở** (Tin #2162 / #2193) | Gold TG-LV-v1 khoá sha | đủ 130 ảnh verify, khoá hash, không train | verify ~1,5–2 giờ | 0 | 1 phiên + Andy |
| 8 | **T36** | Đóng băng nháp B + chấm thử cổng 1 trên `_14` (FID-000) | báo cáo chấm thử | thước chạy đúng đầu–cuối; ra 1 trong 4 trạng thái | — | 0 | 0,5 phiên |
| **P4 — Stage 1 vận hành** | | | | | | | |
| 9 | **T53** | Stage 1 ≥ 3 lô DEV (nháp → người xác nhận → nhãn + công) | nhãn có provenance · đường công / lô | công / ảnh không tăng qua lô; nhãn đủ provenance | duyệt README · verify ~1 giờ / lô | 0 | 3 phiên + Andy |
| 10 | **T21** | Sinh nhãn theo chuẩn + provenance + người xác nhận (FID-027) | FID-027 + code + test | mỗi nhãn truy được máy / người / phiên bản chuẩn | xem FID | 0 | 1 phiên (song song T53) |
| **P5 — Nghiệm thu + bàn giao** | | | | | | | |
| 11 | **T45** | Video mới từ khách (Gold v2 + tập đo công) — **gửi ngay**, gán vai trò trước khi mở ảnh | video + vai trò trong registry | vai trò khoá trước khi xem | **Andy gửi khách** | 0 | ngày nhận chưa biết |
| 12 | **T27** | Nghiệm thu: vẽ Gold v2 (Andy verify trên video mới) → chấm 2 cổng (EXP-132) | báo cáo nghiệm thu | PASS / FAIL / INCONCLUSIVE / NOT EVALUABLE theo FID-000 (ngưỡng phải chốt trước khi chấm) | duyệt README · verify Gold v2 | 0 | 1–2 phiên + Andy |
| 13 | **T38** | Gói bàn giao (cấu hình đóng băng · kết quả · mức tự động theo lớp · công người · hướng dẫn tiếng Anh) | FID-029 + gói | khách chạy lại được một lệnh | duyệt gói | 0 | 1 phiên |

### 8.2. Đường găng + song song
`T50 → T51 → T09 (QĐ chuẩn v1.0) → T52 → T53 → T27 → T38` · song song: **T45 gửi ngay** (đường găng thật của T27) · T37 + T16 cùng T52 · T21 cùng T53 · T35 → T36 khi Andy mở.
**Tổng ước (Claude):** P1–P4 ≈ 9–11 phiên ≈ 2–2,5 tuần + thời gian Andy ≈ 8–10 giờ; T27 phụ thuộc ngày nhận video mới (T45).

### 8.3. Điểm Andy quyết (theo thứ tự)
1. Duyệt kế hoạch §8 này. 2. QĐ danh sách lớp LineVue v1 (sau T50). 3. Duyệt định nghĩa lớp (T51). 4. **QĐ chốt chuẩn v1.0** (sau T09). 5. Duyệt README T52 / T53 / T27 (QĐ 109). 6. Người đo tập đo công (T37). 7. Mở T35 Gold `_14` (khi Andy muốn). 8. Ngưỡng 2 cổng FID-000 chốt **trước** T27.

### 8.4. Rủi ro
| Rủi ro | Mức | Giảm bằng |
|---|---|---|
| Video mới (T45) về muộn → T27 không chấm được | **cao** | gửi khách ngay; trong lúc chờ chạy T53 + T36; chưa có → NOT EVALUABLE, không đổi Gold |
| Chuẩn khớp quá sát vài video (ngưỡng 88 chọn trên lô 2) | cao | T09 kiểm bỏ-1-video trước khi chốt |
| Khảo sát T50 ra lớp ít vết (< 30 / < 5 video) | vừa | gộp lớp cha / "người xem" (QĐ 285 / 291) |
| Một người chấm (Andy) cho cả chuẩn và Gold | vừa | tập đo công T37 người / video độc lập; ghi giới hạn trong báo cáo |
| Ngưỡng 2 cổng FID-000 còn TẠM | vừa | chốt bằng QĐ trước T27, không chỉnh sau khi xem kết quả |

## 9. KẾ HOẠCH KIỂM CHỨNG TOÀN CHUỖI STAGE 0 (Andy Tin #2381 / #2382, 18/11) · **QĐ 381 vòng đời: Stage 1 = OPERATE (AIMS §15.4), đo kèm lô — không mở EXP riêng** — **THAY bằng vận hành (Andy Tin #2386 "tại sao cứ test hoài mà không đi tiếp")**: không chạy EXP-143; đi **T53 Stage 1 vận hành**, lô 1 = Y143 (`scripts/stage1_trang.py`, màu 3 vùng, nhãn = dữ liệu train), các mắt xích dưới đo kèm từ log + nhãn mỗi lô
Andy: *"chạy toàn hệ thống stage 0 và chỉnh dần, không ngồi đây chờ"* · *"kiểm chứng toàn bộ chuỗi: tìm được defect → đo đúng pixel → áp dụng Specification → gọi đúng lớp → người xác nhận → giảm công gán nhãn → tạo dữ liệu chuẩn để train RF-DETR"*. Nền: [ALN-RPT-054](../ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) (EXP-141) · QĐ 380 (3 vùng).

**Mỗi mắt xích: đo gì · mức đạt · đã có gì · còn thiếu**
| # | Mắt xích | Đo gì | Mức đạt | Đã có (EXP-141) | Còn thiếu → cách đo ở lượt Y |
|---|---|---|---|---|---|
| 1 | Tìm được defect | recall vết (IoU 0,3) **độc lập** | ≥ 0,65 | 0,96 nhưng lạc quan (chấm trên box máy) · đo độc lập cũ EXP-119 0,52 | ½ ảnh lô Y: Andy **vẽ trước, không thấy box máy** → so box máy |
| 2 | Đo đúng pixel | mask SAM 3 ôm đúng vết | ≥ 80 % mask "đạt" | 136 / 136 có mask, **chưa chấm chất lượng** | trang một câu "mask ôm đúng vết?" ~40 mask (gồm X141 có sẵn) |
| 3 | Áp Specification | luật 3 vùng: máy tự quyết đúng · box đưa người | đúng ≥ 90 % · cờ ≤ 50 % | số TẠM độ sáng (chọn trên 94 box) · **cohort 917 ảnh đang chạy** (phân bố, không nhãn) | đo trên nhãn lô Y (ngưỡng không chọn trên lô này) |
| 4 | Gọi đúng lớp | lớp đúng **không hiện lớp máy** | ≥ 70 % | 75 % có neo · DEPOSIT chưa kiểm | ½ ảnh lô Y Andy chọn lớp mù · so DINOv2 ↔ chỉ tiêu Sổ |
| 5 | Người xác nhận | trang khoá, một câu / box, không đổi giữa lượt | log đủ thao tác | trang B10 + trang hỏi lại ("nhanh, dễ") | trang lô Y = trang hỏi lại + vẽ thêm |
| 6 | Giảm công | giây / ảnh: **xác nhận máy** ↔ **vẽ tay** cùng người, cùng lô | ≥ −30 % so vẽ tay | 91–121 s / ảnh không sạch | ½ ảnh vẽ tay (đo giây) · ½ ảnh xác nhận (đo giây) |
| 7 | Dữ liệu chuẩn train RF-DETR | nhãn xác nhận → COCO + provenance → train RF-DETR local → thử trên video giữ lại | RF mới ≥ RF `p23` (recall + precision) | nhãn lô 2 + X141 (~60 box lỗi) — **chưa đủ train** | gom nhãn Stage 0 các lô (≥ ~200 ảnh) → T53 train thử (GPU local, QĐ 201) |

**Thứ tự (không chờ — Andy Tin #2381):**
| Bước | Việc | Ai | Khi | Chờ gì |
|---|---|---|---|---|
| S0 | Cohort 917 ảnh: chạy toàn luật (Ngưỡng 1 / 2 · 3 vùng · vùng ABRASION) → box / ảnh mỗi vùng = ước công | Claude | **đang chạy** | — |
| S1 | Code trang lô Y (một câu · vẽ thêm · chế độ "vẽ mù" ½ ảnh · đo giây) + trang chấm mask (mắt xích 2) | Claude | ngay | — |
| S2 | Chọn lô Y ~30 ảnh: ½ anomaly có lỗi rõ + ½ good nhiều bụi / mốc / cáp B–C (D6) — **video mới T45** nếu có; chưa có → ảnh X140F chưa dùng (ghi `model_video_exposed`) | Claude | sau S1 | T45 (Andy xin khách) — không chặn |
| S3 | README EXP-143 (lô Y, 7 mắt xích, mức đạt trên) | Claude → **Andy duyệt** | sau S2 | QĐ 109 |
| S4 | Andy chấm lô Y (~1 giờ) + chấm mask (~10 phút) | Andy | sau duyệt | — |
| S5 | Báo cáo 7 mắt xích → chỉnh ngưỡng 3 vùng / luật lọc bụi (D5) / bỏ trùng IoMin (D2) → lượt kế | Claude | sau S4 | — |
| S6 | Đủ nhãn (≥ ~200 ảnh qua các lô) → T53 train RF-DETR thử + so `p23` trên video giữ lại | Claude (GPU local) | sau 3–5 lô | Andy duyệt README train |
Ánh xạ T: S0–S5 = **T54** (luật 3 vùng) + **T52 lượt sau** · S6 = **T53** · video mới = **T45**.
## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-21 | Phiên 71 — Andy Tin #2851 "kiểm tra lại toàn bộ kế hoạch và cập nhật": T55 ✅ CHỐT ([RPT-058](../ALN-RPT-058_20261121_TONG_KET_THU_NGHIEM_TECHNICAL_SPEC/README.md)) · T51 bổ sung QĐ 407–409 (WELDED vào lớp v1) · T53 = bước kế + gọi tên 2 tầng / cờ / lọc box (ALN-393 · ALN-376) · §8 thứ tự hiện hành |
| v0.2 | 2026-11-17 | Phiên 60 — **QĐ 375** (Andy Tin #2223 "duyệt"): §8 APPROVED · T50 bắt đầu |
| v0.2 | 2026-11-17 | Phiên 60 — Andy Tin #2217: **Word tự sinh lại** mỗi khi tệp .md này (hoặc KE_HOACH_CHUAN v1.6) đổi — `scripts/word_tu_dong.py` qua hook PostToolUse (Edit / Write) + UserPromptSubmit (bắt cả Andy sửa tay); Gantt sinh lại cùng |
| v0.2 | 2026-11-17 | Phiên 60 — Andy Tin #2210: **§8 kế hoạch triển khai giai đoạn 1 LineVue từ đầu đến nghiệm thu** (DRAFT) · task mới T50–T53 · T27 → video mới · Gantt theo §8 |
| v0.2 | 2026-11-17 | Phiên 60 — **QĐ 373** (Andy Tin #2192 "SỬA LẠI"): một hệ mã T — §6b0 viết lại bằng T (G / V chỉ cột "Mã cũ") · §6b đánh dấu lịch sử · Gantt máy sinh (`scripts/gantt_task.py` → `figs/gantt_task.png`) · sửa TT cũ: T01 · T02 · T35 · §4 FID-000 / 002 APPROVED (QĐ 359) · FID-022 v0.1 · G7 130 ảnh (không 131) |
| v0.2 | 2026-11-15 | Phiên 51 — QĐ 331–333: FID-026 APPROVED · T28a ✅ · T28b dừng · T28c mới · FID-023 hoãn · §6b bước 1b README EXP-134 → EXP-133 |
| v0.2 | 2026-11-15 | Phiên 51 — QĐ 329 (M04a metadata) · QĐ 330: T44 khép, EXP-135 dừng, §6d 6 vấn đề tư vấn + đề xuất T28a / T28b |
| v0.2 | 2026-11-15 | Phiên 51 — QĐ 328 (Andy Tin #1723): T44 M05–M07 xong · `_14` MEASURED · EXP-135 APPROVED · §6b bước 0c / 0d · KE_HOACH_CHUAN §0.5 |
| v0.2 | 2026-11-15 | Phiên 51 — QĐ 327 (Andy Tin #1716): §6c đã quyết · T44 chi tiết · thêm T45 xin video mới |
| v0.2 DRAFT | 2026-11-15 | Andy Tin #1699: theo QĐ 318–325 + việc phiên 49 / 50 — 43 task · 10 FID · EXP đánh số lại (EXP-123 = RAG; 124…134) · bỏ REJECT · nháp B · người xác nhận |
| v0.1 DRAFT | 2026-11-14 | Tạo (Andy Tin #1631) — 27 task |
