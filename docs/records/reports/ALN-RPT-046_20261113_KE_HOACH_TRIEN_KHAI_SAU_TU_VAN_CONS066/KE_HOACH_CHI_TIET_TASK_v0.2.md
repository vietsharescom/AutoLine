# ALN-RPT-046 — KẾ HOẠCH CHI TIẾT THEO TASK · v0.2 DRAFT (theo kiến trúc đích QĐ 318–325)
Mã: ALN-RPT-046 / phụ lục task | Version: v0.2 | Status: **APPROVED — QĐ 326 (Andy Tin #1705): MỌI VIỆC PHẢI THEO TỆP NÀY**; kế hoạch nào được duyệt khác → cập nhật vào RPT-046 (tệp này / KE_HOACH_CHUAN) **và ra FID** trước khi làm | Date: 2026-11-15 | Andy Tin #1699 / #1705 (ALN-324)
Nguồn: [KE_HOACH_CHUAN v1.6](ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md) §0 (QĐ 318–325) + §4 V1–V19 · [lưu đồ kiến trúc v1.5](../../Andy_Note/KIEN_TRUC_DICH_QD319.png) · [SRS v3.10](../../../iso/SRS.md) nhóm KT · [ALN-RPT-047 §00](../ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md) · bản v0.1: [KE_HOACH_CHI_TIET_TASK_v0.1](KE_HOACH_CHI_TIET_TASK_v0.1.md) (chi tiết "làm gì / đầu vào / đầu ra" của T01–T27 vẫn đọc ở v0.1 khi v0.2 không ghi lại).
Mục đích: **một danh sách duy nhất** mọi việc · FID · EXP còn phải làm, gắn ô lưu đồ, thứ tự trước–sau, cái Andy cần duyệt, có tốn tiền không.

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
```
P0 ✅ V1–V3 · nháp B (QĐ 311) · QĐ 318–325 · lưu đồ v1.5 · SRS / SAD / FINAL đồng bộ
P1 Nền (song song, 0 USD)
 ├─ T28 FID-026 code cổng VLM + Decision Policy + schema tên v1.1 + cong_lop.yaml   (0 USD, chưa gọi GPT)
 ├─ T03 FID-023 Candidate Store + lineage (mọi nguồn) ─┐
 ├─ T34 FID-028 pixel candidate (ô 11) ─────────────────┤
 ├─ T04 FID-024 máy đo đặc tính + T30 sửa góc lệch sợi ─┼─→ T05 EXP-110 ổn định đo
 ├─ T07 FID-002 v0.7 vai trò data + giữ chỗ Gold + tập đo công · T36 FID-000 v1.0 2 cổng
 ├─ T01 FID-022 trang review / vẽ (3 tầng · log công · G1–G3) → T02 EXP-113 đồng thuận V4
 ├─ T33 EXP-123 RAG vết dài mảnh (+ EXP-121) Bước 0–1 local          ⏸ duyệt README
 ├─ T17 EXP-122 gán hồ sơ nền → T18 FID-025                          ⏸ duyệt README
 └─ T24b EXP-124 đối chứng T34                                        ⏸ duyệt README
P2 GPT + kho mẫu (USD từ đây)
 T31 EXP-133 GPT Discovery D0 / D1 / D2 · T32 EXP-134 cổng VLM A/B  (⏸ README + USD)
 T08 kho mẫu N1–N3 → T09 EXP-125 · T10 EXP-111 · T11 EXP-126 · T12 cây lớp v1.2 · T13 EXP-127
P3 Hệ thống: T15 EXP-128 RF vùng dày · T16 log công · T19 nối bộ gọi lớp vào cổng
P4 Good enough: T35 vẽ Gold `_14` (ô 28a, G1–G3) → T20 EXP-112 A/B công người → T21 FID-027 sinh nhãn → T22 → T23 EXP-129 train (⏸ QĐ 313)
P5 Mở rộng + bàn giao: T24 EXP-130 · T25 EXP-131 · T26 lớp khác · T27 EXP-132 nghiệm thu `_14` → T38 FID-029 bàn giao (ô 54)
Quản trị (song song): T39 CONS-072 + SUPERSEDED · T40 lưu đồ khách EN · T41 ánh xạ 54 ô ↔ 12 bước · T42 Q-L1 · T43 commit
```

## 3. Bảng task (đủ)
| Mã | Việc | Ô lưu đồ | Loại · tài liệu | Phụ thuộc | Andy | Tiền | TT |
|---|---|---|---|---|---|---|---|
| **T01** | Trang review / vẽ 3 tầng (7 box · xem thêm · kho) + log thao tác + giây; **G1 thước đo · G2 hai lượt · G3 nguồn gợi ý ngoài hệ** cho vẽ Gold; thẻ mẫu V4 | 25 · 28a · 42 | **FID-022** + EXP-113 Bước 0 | — | xem FID-022 · duyệt thẻ mẫu | 0 | ▶ |
| **T02** | V4 đồng thuận → Annotation Spec v0.2 (intra-rater 2 lượt) | 28a | **EXP-113** (APPROVED QĐ 296) | T01 | gán 2 lượt ~4 giờ | 0 | ⏳ |
| **T03** | **Candidate Store**: mọi nguồn (RF · pixel · GPT Discovery) · `candidate_id` · lineage · 5 loại box · `drop_reason` (không xoá) | 13 | **FID-023** | — | xem FID | 0 | ▶ |
| **T04** | Máy đo đặc tính mọi candidate (REF-018 V3 Phần C), chuẩn hoá theo sợi, `validity_status` | 14–15 | **FID-024** | T03 | xem FID | 0 | ⏳ |
| **T05** | Độ ổn định phép đo → Feature Dictionary v0.1 | 14 | **EXP-110** | T04 · T30 | duyệt README | 0 | ⏳ |
| **T06** | → dời thành **T24b** (đối chứng T34 = EXP-124) | — | — | — | — | — | — |
| **T07** | Vai trò data theo video · **giữ chỗ video Gold** (vào `gold_lock`) · **tập đo công** (Kinectrics) · `_14` = Gold nghiệm thu · E3 so sánh | 03–07 | **FID-002 v0.7** | — | xem FID | 0 | ▶ |
| **T08** | Kho mẫu dương / âm N1–N3 (tấm chấm mù) | K0 | MÁY + NGƯỜI (ALN-319) | T02 · T04 | chấm ~6 tấm | 0 | ⏳ |
| **T09** | Ngưỡng nhìn thấy theo số đo (V6) | 14–15 | **EXP-125** | T08 | duyệt README | 0 | ⏳ |
| **T10** | Đặc tính chung / riêng theo nguồn / cáp (V8) | 15 · K0 | **EXP-111** | T05 | duyệt README | 0 | ⏳ |
| **T11** | Ngưỡng dương / âm theo cáp (ALN-320) | 15 → 17 | **EXP-126** | T08 · T10 | duyệt README | 0 | ⏳ |
| **T12** | Ranh giới lớp + UNKNOWN_CLASS → cây lớp v1.2 | 08 · K0 | MÁY | T08 · T29 | duyệt cây lớp | 0 | ⏳ |
| **T13** | Audit nhãn Hydro + 142 mask (Hydro = mẫu, QĐ 324) | K0 | **EXP-127** | T02 | duyệt README | 0 | ⏳ |
| **T14** | Qwen gọi lớp trên box — **chạy chung với T33** | 16 (adapter) | **EXP-121** | — | duyệt README (+ sửa câu "GPT không chạy QĐ 201") | 0 | ⏸ |
| **T15** | RF ở vùng dày + nối mảnh (V11) | 10 | **EXP-128** | T08 · T03 | duyệt README | 0 | ⏳ |
| **T16** | Log công người đáng tin (≥ 30 ảnh) | 25 · 32 | MÁY — kiểm FID-009 + FID-022 | T01 | gán 30 ảnh | 0 | ⏳ |
| **T17** | Gán hồ sơ nền bỏ-1-video | 09 | **EXP-122** | — | duyệt README | 0 | ⏸ |
| **T18** | Module hồ sơ cáp / miền + thư viện K0 | 09 · K0 | **FID-025** | T17 đạt | xem FID | 0 | ⏳ |
| **T19** | Nối **bộ gọi lớp DINOv2** (logistic EXP-118) vào cổng làm phiếu Stage 1 | 17 · 41 | **FID-026** §3.5b | T28 | — | 0 | ⏳ |
| **T20** | A/B công người: A = **nháp B** · B = B + tầng đặc tính / gọi lớp đã kiểm (V14) | 31–34 | **EXP-112** | G4 · T16 | duyệt README · gán lô | 0 / USD nếu có GPT | ⏳ |
| **T21** | Sinh nhãn theo tiêu chuẩn + provenance + người xác nhận | 26 · 46 | **FID-027** | T20 | xem FID · xác nhận lô | 0 | ⏳ |
| **T22** | Chuẩn hoá nhãn pilot theo V4 | 26 | MÁY + NGƯỜI | T02 | xác nhận ~2 giờ | 0 | ⏳ |
| **T23** | Train RF-DETR 1 lớp + train lại bộ gọi lớp trên nhãn chuẩn (Stage 2) | 45–47 | **EXP-129** (ALN-322) | T21 · T22 · T24b | **duyệt riêng (QĐ 313)** | 0 | ⏸ |
| **T24** | Hiệu chỉnh khách / cáp mới K-mẫu (V15) | 05 · 09 | **EXP-130** | T18 | duyệt README | 0 | ⏳ |
| **T24b** | Đối chứng T34: `p23` train lại + 19 vết audit ↔ `p23` gốc, chấm `_09` sạch (ALN-318) | 10 · 47 | **EXP-124** | — | duyệt README | 0 | ⏸ |
| **T25** | Bổ sung Hydro vào detector H0–H3 (V16, nhánh thử) | K0 → 47 | **EXP-131** | T23 | duyệt README | 0 | ⏳ |
| **T26** | Lớp khác: welded · spaced · bent · broken (V18) | 14–17 | EXP theo lớp | G5 | duyệt README | 0 | ⏳ |
| **T27** | Nghiệm thu cuối trên `new_inspection_14` (V19) — chấm 1 lần | 53 | **EXP-132** | T35 · mọi task chốt | duyệt README | 0 | ⏳ |
| **T28** | **Code cổng VLM**: `vlm_gateway.py` · `configs/vlm_gateway.yaml` · schema tên **cây lớp v1.1** (thay 7 lớp Hydro) · Decision Policy 6 ca · `cong_lop.yaml` (mọi lớp L1) · ngân sách dừng máy · log · test T1–T7 — **chưa gọi GPT** | 16–24 | **FID-026 v0.3** (ALN-325) | — | xem FID-026 rồi "ok" | **0** | ⏸ |
| **T29** | Quyết định nghĩa scratch **dọc / chéo** sợi (Hydro 140 / 140 chéo) → cập nhật class card + REF-018 Phần A | 08 | NGƯỜI (ALN-326) | — | **quyết** | 0 | ⏸ |
| **T30** | Sửa phép đo **góc lệch sợi** LineVue (chưa tin cậy) — điều kiện đưa hồ sơ sợi cho GPT (D1) | 09 · 14 | MÁY trong FID-024 / EXP-110 | T04 | — | 0 | ⏳ |
| **T31** | **GPT Discovery** D0 (chỉ ảnh) / D1 (+ hồ sơ sợi, ô phóng) / D2 (+ box RF, tìm vết còn thiếu) trên pilot T11 | 12 | **EXP-133** | T28 · T30 | duyệt README + **USD** | **USD** | ⏳ |
| **T32** | **Cổng VLM A/B** gọi tên: A ảnh sạch ↔ B + Feature Card | 16 | **EXP-134** | T28 · T04 | duyệt README + **USD** | **USD** | ⏳ |
| **T33** | **RAG ví dụ cho vết dài mảnh** (ô 15a): Bước 0–1 Qwen local; Bước 2 GPT | 15a | **EXP-123** (README v0.1 DRAFT) | — | duyệt README (Bước 2: USD) | 0 → USD | ⏸ |
| **T34** | **Pixel candidate** (vùng lệch nền / cấu trúc sợi) đưa vào Candidate Store | 11 | **FID-028** (mới) | T03 · T04 | xem FID | 0 | ⏳ |
| **T35** | **Vẽ Gold `_14`** theo V4 v0.2 với G1–G3; khoá hash | 28a | NGƯỜI + FID-022 | T01 · T02 · T07 | vẽ Gold | 0 | ⏳ |
| **T36** | Thước good enough: **đóng băng có phiên bản · 2 cổng · PASS / FAIL / INCONCLUSIVE / NOT EVALUABLE** | 28–35a | **FID-000 v1.0** (sửa v0.9) | T07 | xem FID | 0 | ▶ |
| **T37** | Thiết kế **tập đo công** độc lập (người đo khác / video chưa xem; Kinectrics) + cách đo giây / thao tác | 04 · 31–34 | trong FID-002 v0.7 + EXP-112 | T07 · T16 | quyết ai đo | 0 | ⏳ |
| **T38** | **Gói bàn giao khách** (cấu hình đóng băng · kết quả Gold · mức tự động · công người · hướng dẫn tiếng Anh) | 54 | **FID-029** (mới) | T27 | xem FID | 0 | ⏳ |
| **T39** | Lưu tư vấn GPT kiến trúc (GPT.md phiên 49 + M1 phiên 50) thành **CONS-072**; đánh dấu SUPERSEDED 9 README cũ (EXP-015 · 018 · 028 · 038 · 043 · 052 · 076 · 080 · 101) | — | MÁY (ALN-327) | — | — | 0 | ▶ |
| **T40** | Lưu đồ FINAL cũ `luu_do_stage_0_1_2` (vi / en, sinh bằng script) → thay bằng lưu đồ kiến trúc đích bản tiếng Anh cho khách | — | MÁY | — | duyệt bản EN | 0 | ▶ |
| **T41** | Ánh xạ đủ **54 ô ↔ 12 bước** trong `configs/pipeline_map.yaml` → pipeline.html | — | MÁY | — | — | 0 | ▶ |
| **T42** | Xác nhận **Q-L1**: "L1" trong QĐ 265 / 266 / 313 = "đã qua người xác nhận" | — | NGƯỜI | — | **trả lời** | 0 | ⏸ |
| **T43** | Commit phiên 49 + 50 · `Andy1011/` vào `.gitignore` hay không | — | NGƯỜI | — | **lệnh commit** | 0 | ⏸ |

## 4. FID cần làm (đủ)
| FID | Tên | Ô | Task | Trạng thái |
|---|---|---|---|---|
| **FID-000 v1.0** | Thước good enough: đóng băng · 2 cổng · NOT EVALUABLE (sửa v0.9) | 28–35a | T36 | chưa viết |
| **FID-002 v0.7** | Vai trò data theo video · giữ chỗ Gold · tập đo công (sửa v0.6) | 03–07 | T07 · T37 | chưa viết |
| **FID-022** | Trang review / vẽ 3 tầng · log công · G1–G3 | 25 · 28a · 42 | T01 · T16 · T35 | chưa viết |
| **FID-023** | Candidate Store + lineage mọi nguồn | 13 | T03 | chưa viết |
| **FID-024** | Feature engine (+ sửa góc lệch sợi) | 14–15 | T04 · T30 | chưa viết |
| **FID-025** | Hồ sơ cáp / miền + thư viện K0 | 09 · K0 | T18 | chưa viết |
| **FID-026** | Cổng VLM + Decision Policy + bộ gọi lớp DINOv2 + mức tự động (+ RAG ô 15a khi EXP-123 đạt) | 15a–24 · 41 · 49 | T28 · T19 | **v0.3 DRAFT** |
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
| **EXP-133** | T31 | GPT Discovery D0 / D1 / D2 | **USD** | chưa viết (mới) |
| **EXP-134** | T32 | Cổng VLM A/B gọi tên | **USD** | chưa viết (mới) |

## 6. Andy cần làm (gom)
| Khi | Andy | Ước |
|---|---|---|
| **Ngay** | duyệt **TASK v0.2 này** · xem + "ok" **FID-026 v0.3** (T28) · quyết **scratch dọc / chéo** (T29) · trả lời **Q-L1** (T42) · duyệt README **EXP-123** (+ 121) · (tuỳ) EXP-122 · EXP-124 · lệnh **commit** (T43) | đọc + vài câu trả lời |
| P1 | xem FID-022 / 023 / 024 / 002 v0.7 / 000 v1.0 · duyệt thẻ mẫu V4 · gán 30 ROI × 2 lượt | ~5 giờ |
| P2 | duyệt README + **USD** EXP-133 / 134 · chấm ~6 tấm mẫu · duyệt cây lớp v1.2 | ~6 giờ |
| P4 | **vẽ Gold `_14`** (G1–G3) · gán lô A/B · xác nhận nhãn chuẩn · quyết train | ~6–8 giờ |

## 6b. Thứ tự phiên tới (Andy Tin #1704)
| Bước | Việc | Task | Ai | Tiền |
|---|---|---|---|---|
| 0 | Andy: duyệt TASK v0.2 · "ok" **FID-026 v0.3** · quyết scratch dọc / chéo · Phần D "loại box" → "ẩn, vẫn lưu" · vai trò `_09` / tập đo công · lệnh commit | T29 · T42 · T43 | Andy | 0 |
| 1 | **Code cổng VLM (FID-026)** — làm TRƯỚC: nền cho GPT Discovery, A/B, RAG, Decision Policy | **T28** | Claude | 0 (chưa gọi GPT) |
| 2 | Song song: FID-000 v1.0 (2 cổng) · FID-002 v0.7 (vai trò data) · FID-023 (Candidate Store) | T36 · T07 · T03 | Claude | 0 |
| 3 | V4: README EXP-113 v1.1 (G1–G3, 5 loại box, scratch) + FID-022 trang vẽ → Andy duyệt → **V4 Bước 0** | T01 · T02 | Claude → Andy | 0 |
| 4 | EXP-123 RAG (+ EXP-121 chạy chung) Bước 0–1, chỉ khi Andy duyệt README | T33 · T14 | Andy duyệt → Claude | 0 |
| 5 | Gửi CONS-073 / 074 → báo cáo tổng hợp → chỉnh TASK nếu cần | — | Andy gửi → Claude | 0 |
| 0b | **Andy rà chéo V3** (Tin #1706) — đọc trả lời GPT [ALN-CONS-074/gpt_20261115.md](../../consultations/ALN-CONS-074/gpt_20261115.md) + mục §6c dưới → quyết vai trò `_14` / `_09` / E3 / CALIBRATION | T44 | Andy | 0 |

### 6c. Rà chéo V3 — GPT trả lời CONS-074 (15/11, nguyên văn đã lưu) — ĐỀ XUẤT, chờ Andy (phiên tới)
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
1. **T36** FID-000 v1.0 · **T07** FID-002 v0.7 — viết FID.
2. **T03** FID-023 · **T34** FID-028 · **T01** FID-022 — viết FID.
3. **T39** CONS-072 + SUPERSEDED · **T40** lưu đồ EN · **T41** ánh xạ 54 ô.
4. **T28** code cổng VLM — ngay khi Andy "ok" FID-026 v0.3.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.2 DRAFT | 2026-11-15 | Andy Tin #1699: theo QĐ 318–325 + việc phiên 49 / 50 — 43 task · 10 FID · EXP đánh số lại (EXP-123 = RAG; 124…134) · bỏ REJECT · nháp B · người xác nhận |
| v0.1 DRAFT | 2026-11-14 | Tạo (Andy Tin #1631) — 27 task |
