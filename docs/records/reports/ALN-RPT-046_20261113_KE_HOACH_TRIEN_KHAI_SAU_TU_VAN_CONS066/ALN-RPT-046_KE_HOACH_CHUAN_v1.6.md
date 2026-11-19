# KẾ HOẠCH TRIỂN KHAI AUTOLINE — Chuẩn hoá dữ liệu, đặc tính kỹ thuật, mô hình AI và đánh giá hiệu quả gán nhãn

| | |
|---|---|
| Mã tài liệu | **ALN-RPT-046** — bản kế hoạch chuẩn |
| Phiên bản | **v1.6 + §0.5 (15/11 phiên 51) — QĐ 327 / 328: rà chéo V3 → V3.1, `_14` Gold v1 có hạn chế + MEASURED, EXP-135 APPROVED** · **v1.6 (15/11) — thêm §0 cập nhật theo QĐ 318–325 + TASK v0.2 (danh sách đủ việc / FID / EXP)** · trước đó: **v1.5 + §3.0 (QĐ 314–317) + §4b (QĐ 313), 14/11** — §3.0 cold start / Stage 1 / Stage 2 + quy trình chuẩn khách mới (ALN-CONS-071) · §4b lộ trình sau V2 theo kiến trúc Andy (ALN-CONS-070); v1.5 — v1.4 + ghi phần **đã thực hiện** vào đúng chỗ trong trình tự (Andy Tin #1448); nội dung kế hoạch v1.4 giữ nguyên, phần mới đánh dấu **▶ Đã thực hiện** |
| Trạng thái | **v1.6: §0 ghi lại các QĐ 318–325 Andy đã duyệt; TASK v0.2 DRAFT chờ Andy duyệt** · nền: **APPROVED — QĐ 277** · cập nhật thực hiện v1.5 theo QĐ 278–295 (phiên 46) (Andy "đồng ý duyệt", Tin #1388): kế hoạch điều hành; D1–D11 + E1–E9 theo cột "Claude khuyên". Mỗi thử nghiệm vẫn cần README duyệt trước khi chạy (QĐ 109) |
| Chủ dự án | Andy Phan (Maple Leaf Group) |
| Người lập | Claude AutoLine |
| Phạm vi | AutoLine — hỗ trợ phát hiện và gán nhãn lỗi trên ảnh cáp điện cao thế (dự án đầu: LineVue / Kinectrics; tham chiếu Hydro-Québec CableInspect-AD) |
| Cơ sở lập kế hoạch | Nội dung ALN-RPT-046 v1.3 (Claude) · khung kế hoạch chuẩn GPT v1.1 ([nguyên văn](gpt_ke_hoach_chuan_v1.1_20261113.md)) · tư vấn [CONS-066](../../consultations/ALN-CONS-066_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_DAC_TINH_KY_THUAT.md) + [CONS-067](../../consultations/ALN-CONS-067_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_QUY_CHUAN_VE_BOX.md) (Copilot · Grok · GPT) · [Grok đánh giá chéo](grok_danh_gia_cheo_v1.0_20261113.md) · [GPT audit](gpt_audit_v1.0_20261113.md) · các QĐ đang hiệu lực (QĐ 92 · 107 · 109 · 119 · 161 · 201 · 215 · 217 · 268 · 275 · 276) |
| Ngân sách | **[v1.6] Local 0 USD mặc định (RTX 2060 6 GB, không thuê GPU — QĐ 201); GPT được dùng qua cổng VLM, mỗi lượt có README + ước USD, Andy duyệt tiền (QĐ 318).** *(v1.5: "0 USD, không gọi API trả tiền")* |
| Thời gian | **Mục tiêu 4 tuần** cho V1–V14; có thể kéo dài nếu điều kiện dữ liệu / kiểm định chưa đạt — không phải cam kết |
| Truy vết | SRS-S1-004 · SRS-CS-004 · SRS-DATA-001 / 002 · backlog ALN-299 · ALN-298 · bản làm việc chi tiết: [README v1.3](README.md) |

---

## 0. CẬP NHẬT v1.6 — THEO QĐ 318–325 (15/11, phiên 50) — **§0 THẮNG MỌI MỤC DƯỚI KHI MÂU THUẪN**
Andy Tin #1699: *"tổng ra những công việc đề xuất phiên trước, và những việc sáng nay tất cả phải có trong file cuối cùng rpt 046 … từ RPT 046 có list all EXP và FID cần làm. toàn bộ phải được triển khai và cập nhật theo kế hoạch."*
**Danh sách đầy đủ mọi việc · FID · EXP + thứ tự:** [KE_HOACH_CHI_TIET_TASK_v0.2](KE_HOACH_CHI_TIET_TASK_v0.2.md) (T01–T43). Các mục §1–§9 dưới = nội dung v1.5 giữ nguyên (lịch sử + chi tiết V1–V19); chỗ nào trái bảng 0.2 thì bảng 0.2 đúng.

### 0.1. Kiến trúc hiện hành (đọc trước kế hoạch)
[Lưu đồ kiến trúc đích v1.5](../../Andy_Note/KIEN_TRUC_DICH_QD319.png) (54 ô + 02a / 02b / 15a / 28a / 35a / K0) · [SOFTWARE_ARCHITECTURE v1.6](../../../iso/SOFTWARE_ARCHITECTURE.md) · [SRS v3.10](../../../iso/SRS.md) nhóm KT-001…014 · rà chéo [ALN-RPT-047](../ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md) · bản đồ tài liệu [BAN_DO_TAI_LIEU_HE_THONG](../../Andy_Note/BAN_DO_TAI_LIEU_HE_THONG.md).
**[QĐ 336 / 337] HAI BẢNG BẮT BUỘC — mọi task / FID / EXP đọc và cập nhật từ đây:** DỮ LIỆU = [DATASET_TABLE.xlsx](../../../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` · ĐẶC TẢ = [Sổ đặc tính ALN-REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) ← `configs/ref018_v3/` (đặc tính theo `feature_id`, trạng thái 7 bậc). **Kiến trúc vận hành pilot (QĐ 334):** RF-DETR (nháp B) → Feature Engine → Technical Spec (sổ) → GPT + class card → Andy review → Verified Spec Data → RF-DETR training → Gold.
**Vận hành thật hôm nay = nháp B** (QĐ 311: RF-DETR 1 lớp `p23_hydro1_s0` + NMS IoU + 7 box hiện trước, box còn lại lưu "xem thêm", GPT tắt, không gọi lớp). Khối đích bật **dần**, mỗi khối khi FID của nó code xong + EXP đo đạt.

### 0.2. Điều v1.5 bị thay
| Chỗ trong v1.5 | v1.5 ghi | Nay (nguồn) |
|---|---|---|
| Bảng đầu — Ngân sách · §7 | 0 USD, không gọi API trả tiền (QĐ 201) | **Local mặc định 0 USD; GPT được dùng** qua cổng VLM — mỗi lượt có README + ước USD, Andy duyệt tiền (QĐ 318) |
| §1.3 · §3.2 trạng thái | KEEP · REVIEW · **REJECT** · … | **Không REJECT / không xoá candidate** (QĐ 311 / 316 mục 6). Trạng thái: PREFILL (L2) · REVIEW (L1) · CONFLICT_REVIEW · UNCERTAIN_REVIEW · NO_OPINION · (L3 tự chấp nhận, sau này) — FID-026 §3.4 |
| §2.2 B | E3 bảo vệ làm tập nghiệm thu cuối | E3 = **tập so sánh có ghi sổ** (QĐ 327: DEV_REGRESSION); nghiệm thu cuối = `new_inspection_14` (QĐ 295) → **[QĐ 327 / 328] `_14` = Gold v1 có hạn chế (MEASURED), không là bằng chứng good enough cuối; Gold sạch = video mới (§0.5)**; Gold mới **giữ chỗ video ngay lúc nhận ảnh, vẽ khi cần chấm** (QĐ 322) |
| §3.0 cold start | zero-shot class card + **Qwen3-VL local** (vì QĐ 201 chặn GPT) | mọi nguồn candidate cùng chạy: RF 1 lớp + pixel + **GPT Discovery** → Candidate Store → đặc tính → **cổng VLM GPT** gọi tên (QĐ 318 / 319); Qwen chỉ gọi lớp trên box khi đo đạt (QĐ 317) |
| §4a.1 b / f | "Người L1" chốt · bộ tên "chuẩn Hydro" | **Người xác nhận** (L1 / L2 / L3 chỉ cho mức tự động — QĐ 320 / 321) · **chuẩn = cây lớp AutoLine + bảng đặc tả có đo**, Hydro không là chuẩn (QĐ 324) |
| GĐ 4 V12 | VLM ≤ 3B, bắt đầu Qwen2.5-VL-3B | VLM = **GPT qua cổng** (FID-026); Qwen = adapter thử (EXP-121 / EXP-123 Bước 1, local) |
| V14 tầng 1 A/B | A = **nháp Hạng 1** | A = **nháp B** (QĐ 311) |
| §4b mục 1c | Đối chứng T34 = "EXP-123" (TASK v0.1) | **EXP-124** — EXP-123 nay là RAG vết dài mảnh (đánh số lại ở TASK v0.2 §4) |
| Đánh giá good enough | 1 cổng trên gold | **2 cổng**: chất lượng trên Gold độc lập + công người trên tập đo công; chưa có Gold → **NOT EVALUABLE** (QĐ 319 / 322) |
| Vẽ Gold | "vẽ độc lập, không xem nháp" | vẽ ở ô 28a theo V4 với **G1 thước đo · G2 hai lượt · G3 nguồn gợi ý ngoài hệ đang chấm** (QĐ 325) |
| (không có) | — | **Ô 15a RAG ví dụ** (chưa bật, chờ EXP-123) · **ô 54 Bàn giao khách** (QĐ 325) · **K0 tri thức nền** · **02a EDA / 02b chuẩn hoá** (QĐ 323) |

### 0.3. Việc đề xuất phiên 49 + phiên 50 — đã đưa vào TASK v0.2
| Nguồn | Việc | Task v0.2 |
|---|---|---|
| Phiên 49 #1666.2 / .3 | duyệt + code FID-026 cổng VLM (0 USD) | T28 |
| | quyết scratch dọc / chéo (ALN-326) → nâng schema tên lớp | T29 |
| | KE_HOACH_TASK v0.2 (ALN-324) | **tệp này + TASK v0.2** |
| | README EXP Discovery D0 / D1 / D2 + A/B gọi tên, ước USD | T31 (EXP-133) · T32 (EXP-134) |
| | sửa phép đo góc lệch sợi LineVue (điều kiện hồ sơ sợi → GPT) | T30 |
| | README EXP-122 gán hồ sơ nền | T17 |
| | tách DINOv2 thành ô riêng | ✅ xong bằng lưu đồ v1.4 (ô 17 / 41 / 47 ghi "bộ gọi lớp") |
| | EXP-121 Qwen (hoãn theo QĐ 318) | gộp với T33 (EXP-123 Bước 1 dùng Qwen local) |
| | CONS-072 lưu tư vấn GPT + SUPERSEDED 9 README cũ (ALN-327) | T39 |
| | commit phiên 49 + `Andy1011/` .gitignore | T43 (Andy) |
| Phiên 50 (sáng nay) | rà chéo RPT-047 · QĐ 321–325 · lưu đồ v1.5 · SRS v3.10 · SAD v1.6 · REF-013 v2.5 · bản đồ tài liệu | ✅ xong (RPT-047 §00) |
| | Gold giữ chỗ video + G1–G3 vào quy chuẩn vẽ + trang vẽ | T01 · T07 · T35 |
| | 2 cổng + đóng băng + NOT EVALUABLE vào thước | T36 (FID-000 v1.0) |
| | pixel candidate (ô 11) | T34 (FID-028) |
| | ô 15a RAG — EXP-123 (+ EXP-121 chạy chung) | T33 |
| | ô 54 bàn giao | T38 (FID-029) |
| | vẽ lại lưu đồ FINAL cũ / bản tiếng Anh cho khách | T40 |
| | ánh xạ 54 ô ↔ 12 bước `pipeline_map` | T41 |
| | xác nhận Q-L1 ("L1" trong QĐ 265 / 266 / 313 = đã qua người xác nhận) | T42 (Andy) |
| | schema tên lớp GPT còn 7 lớp Hydro | trong T28 |

### 0.5. Cập nhật phiên 51 (15/11) — QĐ 327 / 328: rà chéo V3 → V3.1
| Nguồn | Nội dung | Thay chỗ nào ở dưới | Task |
|---|---|---|---|
| [CONS-074 REPORT v1.0](../../consultations/ALN-CONS-074_20261115_CONSULTATION_REPORT_TONG_HOP_RA_CHEO_V3.md) (GPT ×2 + Grok) · **QĐ 327** | V3 giữ, nâng **V3.1**: cột `split_role` · `prior_exposure` · `physical_segment_group`; không chia lại 17 video | V3 (GĐ 1) · bảng chia §4 V3 | T44 |
| QĐ 327 mục 2 | `_14` = **Gold v1 có hạn chế** (chạy thử chấm 2 cổng; **không** là bằng chứng good enough cuối) — thay "V19 trên `_14`" (QĐ 295) | §0.2 dòng "§2.2 B" · bảng chia V3 dòng Test · V19 | T27 · T35 |
| QĐ 327 mục 3–6 | CALIB độc lập **để trống** (chỉ `CALIBRATION_DEV`) · `_09` = pilot đo công có tiếp xúc · E3 = DEV_REGRESSION · old_old = REFERENCE_ONLY | V3 · V14 · §4b | T07 · T37 |
| QĐ 327 mục 7–10 | T44 kiểm máy M04–M07 → GOLD_PREPARATION_GATE · lineage + `gold_lock` (FID-023) · lớp hiếm INCONCLUSIVE (FID-000 v1.0) · lô mới gán vai trò trước khi mở ảnh + **xin video mới** | GĐ 2 (thước) · Gold ô 28a | T44 · T36 · T45 |
| **T44 đã chạy** (`scripts/v31_kiem_may.py` → [V3_KIEM_KE/V3_1/](V3_KIEM_KE/V3_1/)) | **M07:** `_09` cáp A (sợi 71,2 px, mask SAM) · `_14` cáp A khả năng cao (pixel, PROVISIONAL) · **M05:** 42.044 ảnh + 7.896 tệp chữ quét → 533 ảnh dẫn xuất `_09` / `_14` · **M06:** bảng lịch sử dùng 18 video | V3 | T44 |
| M05 phát hiện · **QĐ 328** | `_14` **prior_exposure = MEASURED**: EXP-065 đo 94 ảnh bóng · luật bóng T1-15 thử trên 10 ảnh `_14` · 5 ảnh từng xếp Deposit → **không dùng `_14` đánh giá luật bóng / deposit-trong-bóng**. T1-15 chưa vào code / nháp B | V3 · V19 | T44 · T27 |
| **QĐ 328** | **EXP-135 v1.0 APPROVED** — M04 cùng đoạn cáp (DINOv2 + dHash → SIFT + hình học → Andy ≤ 40 cặp; mẫu P1 / P2 / N1 / N2; Q3 PASS / PASS_PROXY / INCONCLUSIVE / FAIL); Grok + GPT đã rà README | V3 | T44 |
| **EXP-135 đã chạy (15/11)** — [README §8 / §9](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/README.md) | Lượt 1 hỏng (lỗi SIFT, lưu riêng) · lượt 2: **Q3 INCONCLUSIVE** (mẫu dương "khung kề" chỉ ~15 % chồng thật — lỗi thiết kế mẫu của Claude) · âm không vượt 13 inlier · **102 cặp thật: 0 cặp khung vượt vùng âm; `_14` / `_09` 0 ứng viên** · máy: POSSIBLE 2 (`19`↔`20`, `old_2`↔`old_3`) · UNKNOWN 100 → **cổng M04 chưa mở**; chờ Andy tầng 3 (10 cặp) + quyết README v1.1 (P1 sạch + SIFT mọi khung cho `_14` / `_09`) | V3 | T44 |
| **QĐ 329** (Andy Tin #1724) | **M04 thu hẹp:** hai mã video có **cùng lượt quay** không → kiểm **metadata + trình tự khung** trước (máy, 0 USD, không model). DINOv2 + SIFT (EXP-135) chỉ mở rộng khi chia tập thật sự cần; README v1.1 EXP-135 **không làm** | V3 | T44 (M04a) |
| **M04a đã chạy** ([V3_KIEM_KE §7](V3_KIEM_KE/README.md)) | Không EXIF, cùng cỡ + bảng nén JPEG → metadata ảnh không phân biệt lượt · 13 `new_inspection_*` bộ đếm khung riêng, không bằng chứng cùng lượt, tên không có ngày · `old_video_2` + `3` (+ `4`) cùng máy, cùng ngày, v3 bắt đầu ~28 giây sau khi v2 dừng → một buổi quay (đều DEV) · **`_09` / `_14` không liên kết** → **không đổi chia tập; chưa cần cùng đoạn cáp** (QĐ 329) · hỏi khách ngày / tuyến quay kèm T45 | V3 | T44 · T45 |
| **QĐ 330–333** (Andy Tin #1725–#1732) | Quay lại kế hoạch chính (CLAUDE.md "tập trung, không lan man") · FID-026 v0.3 APPROVED → **T28a lõi cổng ✅** (18 test) · **nguyên tắc: không xây hạ tầng trước khi chứng minh giá trị** → **T28c** adapter GPT + prompt 2 chế độ · **T28b Decision Policy dừng** · **FID-023 hoãn** · thứ tự: **EXP-134** (GPT gọi tên 7 box nháp B, Stage 1) → **EXP-133** (Discovery) | V12 · §3.0 · §4a | T28a–c · T32 · T31 · T03 |
| **QĐ 334** (Andy Tin #1733–#1735) | **Kiến trúc vận hành pilot:** `Ảnh → RF-DETR (nháp B) → Feature Engine → Technical Spec → GPT + class card → Andy review → Verified Spec Data → RF-DETR training → Independent Validation (Gold)` — lưu đồ v1.5 = đích, phần đích chưa chứng minh thêm sau (QĐ 333). **Thứ tự:** EXP-134 ∥ FID-000 v1.0 + V4 Bước 0 → sau EXP-134: ĐẠT → T20 A/B công người · đạt nhờ số đo → T04 FID-024 · không đạt → giữ nháp B + người chọn lớp → EXP-133 | §0.1 · §4a · V12–V19 | T32 · T36 · T01 / T02 · T20 · T04 |
| **QĐ 336 / 337** (Andy Tin #1748–#1751) | **Hai bảng bắt buộc** (DATASET_TABLE + Sổ đặc tính) ở CLAUDE.md · AIMS §13.2 D5–D7 · dòng nhắc · start / end; rà Tin #1749 → sửa 10 chỗ (link SRS / SAD / RPT-046 / TASK / FID / EXP · bộ trạng thái đặc tính = 7 bậc sổ · kết quả EXP-114…118 vào sổ · bộ nhãn EXP-118 vào registry · Word v1.6) + **máy kiểm "hai bảng" mỗi tin** | §0.1 · V2 · V3 | T46 |
| QĐ 328 mục 3 | Mọi kết quả / việc mới → cập nhật RPT-046 (tệp này + TASK) **trước** khi làm chi tiết (nhắc lại QĐ 326) | — | — |
| **QĐ 351** (Andy Tin #1915, 16/11) | **Xây GT theo kiến trúc mới** ([CONS-075 v1.0](../../consultations/ALN-CONS-075_20261116_CONSULTATION_REPORT_TONG_HOP_XAY_DUNG_GT_PIXEL_FIRST.md)): **mức 1 nguyên tắc** B1 (GT = pixel đo + Spec + người verify) · B3 (tên tập; chỉ Test Gold là Gold) · B5 · B6 (`_14` chỉ thử quy trình Gold; nghiệm thu LineVue = video mới, chưa có → NOT EVALUABLE; Hydro không Test Gold detector) · B7 · B10 · B14 · B15 (kho chung + metadata nguồn) · **mức 2 hướng, CHƯA GO** B2 · B4 · B8 · B9 · B11 · B12 · B13 → README V4 EXP-113 v1.1 (Pixel GT Spec) + README đo bám pixel, Andy duyệt từng README (QĐ 109) · tổ hợp cờ Test Gold: model-unseen + development-unseen + physical-segment-independent + B4, annotation-blind không bắt buộc | V4 · GĐ 2 (thước) · Gold ô 28a | T01 · T02 · T35 · T36 · T07 · T47 (mới) |
| **QĐ 352–357** (Andy Tin #1925–#1951, 16/11) — **gói GT sau cross-check** | QĐ 352 bộ mã tập TR / VA / CA / EF / TG / RP / LG · **QĐ 353** FID-002 v0.7: vai chính theo **video** + `tap_con` / `chan_train`, Hydro một mã `TR-HY` (fold ở `fold_id`) · **QĐ 354** FID-000 v1.0 §3.16: cổng `cong_1` / `cong_2` / `tong`, B4 chép nguyên, M11 trạng thái lớp · **QĐ 355** EXP-113 v1.1: định nghĩa pixel 3 vùng vào **Sổ đặc tính v0.4**, neo B2 + đối chứng B1r · **QĐ 356** EXP-139 v0.3: cổng sau Hydro, verify (bỏ khoanh mù), **không cấp quyền PREFILL** · **QĐ 357** lưu đồ v1.7 nháp (ô 14s, cổng riêng, PASS theo lớp × miền × cáp). **Tất cả còn DRAFT — Andy duyệt một lần (ALN-339)** | GĐ 2 (thước) · V4 · ô 14r / 14s · 28a · 33–35a | T07 · T36 · T02 · T47 · T48 · T01 |
| **QĐ 360** (Andy Tin #1999, 16/11, phiên 56) | **EXP-113 bỏ vẽ mù** (lượt B / B1r) → mọi lượt người = verify đề xuất máy; đo neo bằng **đề xuất bẫy** T1–T4 ≈ 20 %; Andy ↔ Claude verify độc lập đo độ rõ; README v1.2 §3.0 **APPROVED — QĐ 361** (Andy Tin #2000); việc tiếp ALN-345 T01 trang chế độ bẫy. Cùng phiên: EXP-139 1H (29 vết) + 4H chấm (thước box 3 câu · IoU ±20 %), RPT-038 T50–T52 |

### 0.4. Trạng thái tệp này
v1.6 = v1.4 (APPROVED QĐ 277) + phần thực hiện v1.5 + **§0 cập nhật theo QĐ 318–325** (các QĐ đó Andy đã duyệt; §0 chỉ ghi lại vào kế hoạch). **TASK v0.2 = DRAFT, chờ Andy duyệt** thứ tự + danh sách. Mỗi EXP vẫn cần README duyệt trước khi chạy (QĐ 109); tiêu tiền GPT cần Andy duyệt số USD.

---

## 1. TÓM TẮT ĐIỀU HÀNH

### 1.1. Mục tiêu dự án
Mục tiêu của AutoLine **không** chỉ là tăng Precision, Recall hay F1 của mô hình. Mục tiêu vận hành (QĐ 107 / 119):

> **Giảm thời gian và số thao tác thực tế mà con người bỏ ra để tạo bộ nhãn lỗi cáp có chất lượng chấp nhận được.**

Hệ thống hỗ trợ người gán nhãn ở các công đoạn: (1) tìm vùng có khả năng chứa lỗi · (2) đo đặc tính kỹ thuật của vùng · (3) đề xuất lớp lỗi, mức độ, độ tin cậy · (4) phân biệt giữ / xem lại / loại · (5) hỗ trợ chỉnh hình học box / mask khi đủ căn cứ · (6) đưa trường hợp không chắc cho người quyết.

**Không** coi việc máy tạo nhiều box hơn là cải thiện nếu số thao tác sửa / xoá / vẽ lại / kiểm tra của người tăng.

### 1.2. Hiện trạng làm căn cứ
| Hạng mục | Số liệu hiện có | Cách diễn giải | Nguồn |
|---|---|---|---|
| Công người trên Q4 | 2,59 thao tác / ảnh (nháp Hạng 1) · 1,83 thao tác / ảnh vẽ tay | Nháp hiện tại **chưa giảm công** | RPT-039 |
| Thời gian | 1,97 phút / ảnh (thử 10 ảnh) | Mẫu nhỏ, chưa đại diện vận hành theo lô | RPT-020 |
| RF tìm vùng | phủ 95–97 % vết Andy vẽ @IoU 0,3; @IoU 0,5 chỉ 0,44–0,75 | Không phải độ phủ trên ground truth độc lập; Q4 chung 9 / 10 video với ảnh train | EXP-102 · T24 |
| REF-018 V2 (bảng đặc tính) | 61 dòng; chỉ 12 dòng có n; 0 dòng APPROVED | Chưa đủ điều kiện làm bộ quyết định tự động | CONS-066 §2.2c |
| Chuyển ngưỡng Hydro ↔ LineVue | 0 / 8 lớp chuyển được | Không giả định ngưỡng phổ quát | EXP-095 |
| Vùng đo bảng hiện tại | Hydro đo trên mask, LineVue đo trên box | Hai nguồn **khác vùng đo** — chưa so sánh được | BANG_CHINH · EXP-101 §1 |
| Scratch Hydro | 515 box · 24 vết · 142 mask | Box và mask có độ tin hình học khác nhau | khảo sát phiên 41 |
| Scratch LineVue | 171 box Andy (EXP-098) · 30 box (EXP-100) | Nhãn tham khảo, không mặc nhiên là ground truth hình học | — |
| RF proposals | 10.249 box / 1.408 ảnh LineVue | Đề xuất máy, **không** phải 10.249 mẫu lỗi đã xác nhận | ALN-282 |
| Mask từ box (SAM 3) | đạt mức nháp cho welded · broken · deposit · crushed; không đạt scratch (IoU 0,22) | Dùng được cho lớp dạng mảng | EXP-099 · QĐ 266 |
| RF-DETR đã cài | `num_queries = 300`, `num_select = 300` | ~105–116 box / ảnh → trung bình mỗi ô còn xa giới hạn | V0 `rfdetr.config` · EXP-102 |
Các số trên là **điểm xuất phát**, không phải tiêu chí nghiệm thu.

### 1.3. Kiến trúc được chọn — B, thứ tự D (3 / 3 AI tư vấn đồng thuận)
- **Một RF detector chung** tìm vùng nghi lỗi (không bắt chốt lớp).
- **Một từ điển đặc tính** dùng chung về định nghĩa và phép đo.
- **Hồ sơ hiệu chỉnh + ngưỡng riêng** theo nguồn dữ liệu, loại cáp, điều kiện ảnh khi cần.
- **Tầng quyết định** trả về KEEP · REVIEW · REJECT · UNCERTAIN · CONFLICT_REVIEW.
- **LineVue ưu tiên** cho triển khai hiện tại; **Hydro** hỗ trợ huấn luyện (khởi tạo `p23_hydro1`), tham chiếu ngữ nghĩa, nghiên cứu — không tự dùng ngưỡng Hydro cho LineVue.
- Không gộp mọi đặc tính / ngưỡng thành một bảng chung khi chưa có bằng chứng chuyển nguồn.

### 1.4. Câu hỏi cuối cùng phải trả lời
> **Đo và tra cứu đặc tính sau RF có làm giảm công người gán nhãn trên một lô LineVue mới, độc lập với dữ liệu phát triển, hay không?** (V14)

Không chứng minh được lợi ích → **không** đưa tầng đặc tính vào chế độ tự động; giữ làm công cụ hỗ trợ người gán nhãn.

---

## 2. NGUYÊN TẮC QUẢN TRỊ VÀ CHUẨN MỰC

### 2.1. Tham chiếu
Áp dụng nguyên tắc quản lý chất lượng và vòng đời AI phù hợp quy mô AutoLine. **Đây là khung tham chiếu, không phải tuyên bố dự án đã được chứng nhận hay tuân thủ đầy đủ một tiêu chuẩn ISO.**
| Tham chiếu | Nguyên tắc áp dụng |
|---|---|
| ISO/IEC 42001:2023 | Quản trị hệ thống AI: vai trò, kiểm soát vòng đời, theo dõi, cải tiến (khung sổ tay AIMS của dự án) |
| ISO/IEC 23894:2023 | Nhận diện, đánh giá, xử lý, theo dõi rủi ro AI |
| ISO/IEC 5259 (bộ) | Chất lượng dữ liệu cho phân tích và học máy |
| ISO/IEC 23053:2022 | Mô tả hệ thống AI / ML và thành phần vòng đời |
| ISO/IEC TS 4213:2022 | Phương pháp đánh giá hiệu năng phân loại học máy |
| ISO 9001 Cl.7.5 · ISO/IEC/IEEE 29148 | Kiểm soát hồ sơ · yêu cầu (đang dùng trong AIMS / SRS) |

### 2.2. Nguyên tắc làm việc
**A. Truy xuất nguồn gốc** — mỗi kết quả truy ngược được: dataset · video · ảnh · nguồn nhãn · `taxonomy_version` · `annotation_version` · `measurement_version` + mã nguồn · checkpoint · config · seed · tập train / validation / test · README + quyết định duyệt.
**B. Tách dữ liệu theo video** — không chia ngẫu nhiên theo frame. Q4 không phải test độc lập (chung video với train). **E3 được bảo vệ** làm tập nghiệm thu cuối — không dùng phát triển prompt, chọn ngưỡng, chọn mô hình, sửa pipeline.
▶ *Nguyên tắc B được thực hiện ở **V3** (bảng chia theo inspection ghi ở V3 bên dưới).*
**C. Tách phát triển và đánh giá** — không dùng cùng mẫu để chọn đặc tính, chọn ngưỡng, chỉnh quy tắc **và** báo kết quả cuối. Ít dữ liệu → ghi **PILOT / EXPLORATORY**.
**D. Người giữ quyền quyết định** — thiếu bằng chứng → REVIEW / UNCERTAIN, không ép lớp.
**E. Không đổi tiêu chí sau khi xem kết quả** — đổi định nghĩa / ngưỡng / matching / metric sau khi xem tập đánh giá → phiên bản mới + đánh giá trên dữ liệu độc lập khác.
**F. Không rào chặn tự đặt (QĐ 275)** — chỉ dừng hỏi Andy khi: commit · push · xoá / di chuyển tệp · tiêu tiền · gửi ra ngoài · **chạy thử nghiệm khi README chưa duyệt (QĐ 109)**. Luôn giữ: gold / E3 không train · nhãn + số LineVue v1.5 khoá (QĐ 92). Các điểm kiểm (§6) là để báo Andy, không phải rào.

---

## 3. KIẾN TRÚC KỸ THUẬT MỤC TIÊU

### ▶ 3.0. Luồng này thuộc giai đoạn nào (làm rõ 14/11, Andy Tin #1606)
§3.1 bắt đầu từ **RF-DETR** → đây là luồng **Stage 1 trở đi** (đã có detector), **không phải cold start**. Theo 3 slide James:
| Giai đoạn | Nguồn nháp | Có nhãn? | Trạng thái LineVue |
|---|---|---|---|
| **Cold start** (slide 1) | **zero-shot**: VLM + class card / prompt (J01 Define class) + người chốt; model Hydro 1 lớp chỉ là ứng viên (CONS-040 A1 / A3) | không | đã qua: E1 GPT zero-shot (EXP-019) + Andy vẽ pilot 25 ảnh → `p23_hydro1` |
| **Stage 1** (slide 2) | detector RF-DETR nháp → tiêu chuẩn đặc tính → người xác nhận (§3.1, QĐ 268 / 311) | ít, đang tích luỹ | **đang ở đây** |
| **Stage 2** (slide 3) | train lại detector trên nhãn chuẩn đã xác nhận → vòng cải thiện (§4b bước 6–7, QĐ 313) | đủ | chưa |
Khách / loại cáp **mới** đi lại từ **cold start**: zero-shot bằng class card + VLM (GPT trả tiền bị QĐ 201 chặn → Qwen3-VL local, **EXP-121**) + model nền RF 1 lớp làm ứng viên + tiêu chuẩn pixel (hiệu chỉnh theo cáp, §4b bước 3) → người chốt tập nhỏ → Stage 1.
**Dữ liệu mới — so hồ sơ đặc tính (Andy Tin #1607 · hướng duyệt QĐ 314 · quy trình 7 bước duyệt QĐ 315):** AutoLine đo đặc tính trên data mới (bề rộng sợi, độ sáng / màu nền, nhám, coh… + đặc tính vết trên nháp) → so với hồ sơ đã có (Hydro · LineVue cáp A / B / C) → **trong dải** → dùng hồ sơ có sẵn · **lệch ngưỡng** → hồ sơ mới, hiệu chỉnh ngưỡng bằng vài ảnh người xác nhận · **lớp mới / khác** → khai báo class card + định nghĩa sơ bộ, người xác nhận. Căn cứ: EXP-095 (ngưỡng z 0 / 8 lớp dùng chung, nhưng deposit / scratch **cùng chiều** ở 2 nguồn) · EXP-044 (máy tự đo bề rộng sợi theo cáp). **Gold** mỗi khách = tập nhỏ vẽ theo quy chuẩn V4, **không train**, dùng chấm "good enough" + kiểm hồ sơ — **không mượn GT Hydro cho LineVue**.

**▶ Quy trình chuẩn cold start → Stage 1 cho khách / miền mới (QĐ 315, ALN-CONS-071 §2):**
| Bước | Việc | Cổng |
|---|---|---|
| 1 | Nhận data → khoá hash · manifest (khách, cáp, camera, ánh sáng) · chia theo video | — |
| 2 | **Hồ sơ nền** (bề rộng sợi, màu, texture nền) → so hồ sơ có sẵn bằng median + MAD → MATCH / NEAR_MATCH / AMBIGUOUS / OUT_OF_DOMAIN / COLD_START + lý do | AMBIGUOUS / COLD_START → không áp ngưỡng cũ, người xác nhận |
| 3 | Class card + prompt (phiên bản) | định nghĩa đủ rõ |
| 4 | Chọn **3 tập trước khi ai xem**: phát triển · hiệu chỉnh · **gold theo miền** (pilot 20–30 ảnh, ≥ 5 video) | gold không train, không chọn ngưỡng / prompt |
| 5 | Nháp: RF 1 lớp + tiêu chuẩn pixel tìm vùng; Qwen / DINOv2 chỉ gọi lớp + novelty trên vùng RF; ngưỡng lỗi chỉ dùng phần đã chứng minh chuyển giao | trạng thái KNOWN / LOW_CONF / UNKNOWN_CLASS / UNCERTAIN |
| 6 | Người xác nhận trên tập phát triển (V4, giao diện 3 tầng + xoá một lần), log thao tác + thời gian | không chắc → UNKNOWN |
| 7 | **Cổng good enough** trên gold: tìm lỗi · box · gọi lớp theo lớp · **công người** | PASS_LIMITED → Stage 1 trong miền đã kiểm · INCONCLUSIVE → tiếp cold start · FAIL → sửa |
Hồ sơ nền chỉ nhận **miền** — không dùng kết luận lớp lỗi. Code / chạy từng bước cần README duyệt (QĐ 109).
**Qwen (QĐ 317):** không tìm vết; chỉ gọi lớp / mô tả trên box RF khi EXP-121 đo thấy đạt; chưa chọn 2B / 4B.
**Máy không tự (QĐ 316):** chọn Qwen 2B / 4B làm chính · chuyển Stage 1 vì vài chục mẫu · dùng gold 20–30 ảnh làm nghiệm thu cuối · áp toàn bộ ngưỡng hồ sơ cũ · tự khai lớp mới · tự loại box theo hồ sơ · train RF chưa có README duyệt — người vẫn thử / quyết qua README.

### 3.1. Luồng xử lý (Stage 1 trở đi)
1. Nhận ảnh; xác định nguồn, loại cáp (+ độ tin cậy), camera, điều kiện ảnh nếu có.
2. RF-DETR tạo vùng đề xuất.
3. Kiểm tra chất lượng + nguồn gốc proposal (box lifecycle).
4. Đo đặc tính trên **vùng đo đúng loại** (§3.4).
5. Tra cứu hồ sơ đặc tính theo nguồn / cáp (không chắc loại cáp → hồ sơ bảo thủ / riêng).
6. Đề xuất lớp, thuộc tính, mức độ, độ tin cậy.
7. Đưa ra trạng thái xử lý (§3.2).
8. Người gán nhãn xác nhận / chỉnh sửa.
9. Ghi log thao tác, thời gian, kết quả cuối.

### 3.2. Trạng thái quyết định
| Trạng thái | Ý nghĩa | Hành động |
|---|---|---|
| KEEP | Đủ căn cứ giữ đề xuất | Giữ; người xác nhận |
| REVIEW | Có khả năng là lỗi, cần kiểm | Đưa vào hàng chờ xem (xếp thứ tự theo độ chắc) |
| REJECT | Đủ căn cứ là nền / không lỗi | Loại theo quyền người dùng hoặc quy tắc đã duyệt |
| UNCERTAIN | Không đủ căn cứ phân loại | Không tự gán lớp; chuyển người |
| CONFLICT_REVIEW | Các nguồn gợi ý mâu thuẫn (vd đặc tính ↔ VLM) | Giữ cả 2 thông tin, yêu cầu phân xử — **không bỏ phiếu tự động** |
Không dùng một ngưỡng confidence duy nhất thay toàn bộ các trạng thái.

### 3.3. Ba loại hình học
- **defect_instance** — một lỗi vật lý / đơn vị lỗi theo quy chuẩn.
- **tight_box** — ôm sát vùng pixel người xác nhận là lỗi (lề 0) — dùng đo đặc tính, định vị.
- **review_roi** — vùng rộng hơn để người xem ngữ cảnh (lề 1–2 sợi) — **không** dùng làm box ground truth để tính định vị hay đo diện tích / bề rộng.
- Vết đứt đoạn: lưu quan hệ mảnh bằng `fragment_ids`; không tự gộp mảnh chỉ vì gần.

### 3.4. Vùng đo — bắt buộc 1 trong 4 loại
`mask_nguoi` · `mask_SAM_nguoi_chinh` · `pixel_lech_nen` (ghi công thức + tham số) · `box` (tạm, ghi hạn chế). **Không so Hydro ↔ LineVue khi khác loại vùng đo** — bảng hiện tại (Hydro mask ↔ LineVue box) phải đo lại cùng loại.

---

## 4. KẾ HOẠCH TRIỂN KHAI V1–V19
Thời gian = **ước của Claude** (1 phiên ≈ một buổi làm việc). Mọi con số ở mục "Đánh giá" là **mốc nháp nội bộ**, chốt trong README từng thử nghiệm. Bảng tóm tắt một dòng / việc: [README v1.3 §2.1](README.md).

**▶ [QĐ 373, 17/11, Andy Tin #2192] MÃ VIỆC DUY NHẤT = T** ([TASK v0.2](KE_HOACH_CHI_TIET_TASK_v0.2.md) bảng §3). Đường găng hiện hành + **Gantt** = [TASK v0.2 §6b0](KE_HOACH_CHI_TIET_TASK_v0.2.md) (`scripts/gantt_task.py`). V1–V19 dưới là **nội dung kỹ thuật tham chiếu** (làm gì, đánh giá thế nào) — không dùng để gọi việc / xếp thứ tự. Bảng ánh xạ V → T + trạng thái 17/11:
| V (tham chiếu) | Task T | Trạng thái 17/11 |
|---|---|---|
| V1 cây lớp + bảng ánh xạ | (xong trước TASK v0.2) | ✅ QĐ 287 / 289 |
| V2 REF-018 V3 | (xong trước TASK v0.2) | ✅ QĐ 292 |
| V3 kiểm kê + chia theo video | T44 (V3.1) | ✅ QĐ 295 → V3.1 QĐ 327 / 328, T44 khép QĐ 330 |
| V4 quy chuẩn vẽ (EXP-113) | **T01 · T02** | ✅ khoá tạm — EXP-113 v1.3 (QĐ 362) chạy Stage 0 · spec v0.2 **khoá tạm QĐ 372** · còn kiểm trên `_14` (T35) |
| V5 kho mẫu · V6 ngưỡng nhìn thấy | T08 · T09 | ngoài đường găng (QĐ 362) |
| V7 Feature Dictionary · V8 · V9 · V10 | T04 · T05 · T10 · T11 · T13 | song song (T04 / T05) · chờ |
| V11 RF vùng dày · V12 VLM · V13 log công · V14 chốt | T15 · T31 / T32 · T16 · T20 | T16 song song · còn lại chờ |
| V15–V18 mở rộng | T24 · T25 · T26 | sau nghiệm thu |
| V19 nghiệm thu cuối | **T27** (EXP-132) | **Gold v2 = video mới (T45) + tập đo công (T37), chấm 1 lần, 2 cổng** (QĐ 351 B6 / 374 · TASK T27) · `_14` = Gold v1 có hạn chế, chỉ thử quy trình, **T35 HOÃN** (Andy Tin #2162 / #2193) — không còn là đường tới nghiệm thu · BLOCKED chờ T45 (Bảng A, GPT.md Tin #2404) |
*Bảng cũ (13/11, phiên 46) bị thay — xem lịch sử git.*

### ▶ §4a. KIẾN TRÚC ĐÍCH (QĐ 319, 14/11, Andy Tin #1648 / #1650) — lưu đồ v1.0 *(nay v1.5 — xem §0.1)*
[Lưu đồ PNG](../../Andy_Note/KIEN_TRUC_DICH_QD319.png) · [mermaid](../../Andy_Note/KIEN_TRUC_DICH_QD319.mmd) · [HTML + bảng](../../Andy_Note/KIEN_TRUC_MOI_20261114.html) · [nguồn](../../source/20261114_andy_aln_qd319_duyet_kien_truc_dich.md). Bổ sung cho §3.0 / §4b, không thay số thứ tự việc:
- Chia tập theo video **ngay đầu**: DEV · CALIBRATION · GOLD v1 (vẽ độc lập, không xem nháp) · **TẬP ĐO CÔNG**.
- Candidate: RF 1 lớp + pixel + **GPT Discovery (cold start luôn chạy; Stage 1 chỉ OOD / audit)** → Candidate Store (lineage). Profile **không tắt nguồn**.
- Cổng VLM (QĐ 318) mặc định A ảnh sạch · Decision Policy · PREFILL **theo lớp** · đặc tính DESCRIPTIVE_ONLY tới khi VALIDATED · SAM 3 sau L1.
- Good enough = **2 cổng riêng** (chất lượng Gold + công người tập đo công) · INCONCLUSIVE → Gold v2 mới · Stage 2 duyệt riêng, retrain chọn model trên Validation Stage 2.
- Thử nghiệm Discovery · VLM A/B · giá trị vận hành · Stage 2 = README riêng (QĐ 109).

**§4a.1 Làm rõ vai trò từng ô (Andy Tin #1653–#1656, 15/11, phiên 49)**

*a. Hồ sơ cáp / miền ≠ class card + prompt (Tin #1654)*
| | [J1-1] Class card + prompt | ◆ Hồ sơ cáp / miền |
|---|---|---|
| Là gì | Định nghĩa **lớp lỗi** bằng chữ | Số đo **nền** ảnh (sợi lành), không đo vết |
| Ai làm | Người viết, có phiên bản | Máy đo trên ảnh mới |
| Nội dung | Tên lớp, định nghĩa, ảnh mẫu, ca chưa rõ | Bề rộng sợi (px), hướng sợi, màu / độ sáng nền, nhám |
| Kết quả | Văn bản cho GPT | MATCH / NEAR / OOD / COLD_START |
| Dùng | GPT gọi tên / tìm | Chọn bộ ngưỡng · phóng to theo bề rộng sợi · cảnh báo cáp lạ |
Hồ sơ nền chỉ nhận **miền**, không kết luận lớp lỗi (§3.0). Hai thứ gặp nhau ở nhánh D1 (mục c): số hồ sơ điền vào prompt → prompt đổi theo loại cáp.

*b. RF tìm chỗ — GPT gọi tên — người chốt (Tin #1655)*
| | RF-DETR 1 lớp (p23) | GPT tìm vết |
|---|---|---|
| Vết thật tìm được (LineVue) | giữ mọi box **R 0,95**, ~100 box / ảnh (EXP-119) | **R 0,10–0,26** (E1, EXP-019) |
| Vết < 20 px | có bắt | sót ở mọi prompt |
| Chi phí / ổn định | 0 USD, local, chạy lại ra y nguyên | tốn tiền, dao động |
→ RF = lưới vét (1 lớp, **không gọi tên**); GPT Discovery = nguồn tìm phụ.
| Gọi tên lớp | Ai | Vai trò |
|---|---|---|
| Cold start + Stage 1 | **GPT qua cổng VLM** | tên + lý do + độ tin trên mọi box; gắn "không phải lỗi" |
| Hỗ trợ | ◆ đặc tính | thẻ số cho GPT; chỉ VALIDATED được phản đối |
| Chốt | **Người L1** | lớp đã qua cổng → điền sẵn; chưa → tên GPT chỉ gợi ý |
| Stage 2 | bộ gọi lớp riêng (QĐ 313) học từ nhãn L1 | GPT giảm dần, còn box khó / lớp mới |

*c. GPT Discovery dùng thông tin gì (Tin #1653) — đề xuất, đo trong EXP Discovery, chưa chốt*
Lưu đồ v1.0 chỉ có mũi tên hồ sơ → GPT Discovery, chưa ghi GPT nhận gì → GPT tìm "mù" như E1.
| Nhánh | GPT nhận | Lợi | Rủi ro |
|---|---|---|---|
| D0 | chỉ ảnh (= E1) | đường cơ sở | sót vết nhỏ |
| D1 | D0 + hồ sơ sợi: cắt ô phóng to theo bề rộng sợi + hướng sợi · class card viết bằng đặc tính | thấy vết nhỏ; biết hình dạng cần tìm | nhiều lượt gọi hơn; góc lệch sợi LineVue chưa tin cậy |
| D2 | D1 + vẽ sẵn box RF / pixel, hỏi "tìm vết **CÒN THIẾU**" | tập trung phần RF sót, ít trùng | GPT bị box dẫn dắt — phải đo |
D2 không phạm luật "cùng nguồn" (GPT chỉ thêm vùng mới, không xác nhận box RF). Chọn nhánh bằng **tăng recall + số vết người vẽ thêm**; có số → sửa ô GPT Discovery trên lưu đồ (thêm mũi tên RF / pixel → GPT Discovery).

*d. GPT gọi tên lớp — khoá tên + xử lý gọi sai (Tin #1656)* → ghi vào FID cổng VLM (ALN-325)
1. **Tên ngoài danh sách** (vd "gouge", "nick", "crack") → máy chặn 100 %: JSON schema, trường `lop` chỉ nhận cây lớp v1.1 (QĐ 287 / 289) `LONG_SCRATCH · ABRASION · CRUSHED · BENT · SPACED · BROKEN · WELDED · DEPOSIT · OTHER · UNCERTAIN`; sai → từ chối, gọi lại. Class card ghi gộp "gouge / nick → LONG_SCRATCH" (QĐ 213 / 278); tên tự do chỉ vào `mo_ta`. Lớp chặn 2: SOURCE_CLASS_MAPPING (V1, 72 dòng).
2. **Đúng tên nhưng sai lớp** → schema không chặn được: pilot T11 GPT trùng Andy **54 %**, crushed **0 / 33**. Xử lý: PREFILL theo lớp đã qua cổng · lớp chưa qua → REVIEW, tên GPT chỉ gợi ý · cho phép UNCERTAIN, không ép chọn · A/B đo thẻ đặc tính có giúp phân biệt (vd crushed ↔ broken).
→ Nhãn trong kho **luôn đúng tên chuẩn**; độ đúng lớp hiện ~½ nên người vẫn chốt tới khi từng lớp qua cổng.

*e. Candidate Store + đo 2 lần (Tin #1658)* — Store = kho chung: đánh số · ghi nguồn (RF / pixel / GPT) · gộp box trùng (1 box nhiều nguồn) · không xoá điểm thấp (QĐ 311). Đo 2 lần **khác đối tượng**: hồ sơ = **nền** (1 lần / ảnh, làm thước) · candidate = **trong từng box vết** (rộng / sợi · góc lệch sợi · sáng hơn nền · cắt mấy sợi · coh), chuẩn hoá bằng số nền (vd 8 px / sợi 30 px = 0,27 sợi).

*f. Hai vai GPT + box (Tin #1659 / #1660)* — Discovery = **tìm thêm box** (cold start luôn, Stage 1 OOD / audit) · cổng VLM = **gọi tên + kiểm từng box đánh số**, không vẽ lại box. "Cổng" = cửa chung: đổi model · khoá tên · log · ngân sách · cấu hình A / B. Dùng **box** (box > điểm 0,42 vs 0,27; vết dài cần chiều dài). GPT biết tên từ class card [J1-1]; bộ tên do **Andy quyết** (chuẩn Hydro), gán tên từng box = GPT đề xuất → người L1 chốt. Gộp 2 vai 1 lượt / ảnh = nhánh đo trong EXP Discovery.

*g. Phối hợp đặc tính ↔ GPT gọi tên (Tin #1661)* — đặc tính **VALIDATED** chạm ngưỡng = phiếu thứ 2 **độc lập** với GPT cấu hình A: cùng X → PREFILL (lớp đã qua cổng) · X ↔ Y → CONFLICT_REVIEW · GPT UNCERTAIN → REVIEW gợi ý X · đặc tính chưa VALIDATED → GPT một mình (REVIEW nếu lớp chưa qua cổng). Cấu hình B không độc lập. Hiện **0 đặc tính VALIDATED** → trước mắt GPT gọi tên một mình; lớp nào đặc tính chín → máy tự gọi lớp đó, GPT giảm dần (L1 → L2 → L3 theo lớp, QĐ 119). Chi tiết thiết kế: **[ALN-FID-026](../../../features/ALN-FID-026_20261115_CONG_VLM_GOI_TEN.md) v0.1 DRAFT** §3.1–§3.6.

### ▶ §4b. LỘ TRÌNH SAU V2 — KIẾN TRÚC ANDY (QĐ 313, Andy Tin #1605 · ALN-CONS-070 v1.0 · Grok duyệt có điều kiện)
**Nguyên lý:** tiêu chuẩn kỹ thuật = thông số dẫn đường + thước đo, **không phải giới hạn học của model**; tiêu chuẩn sinh nhãn → người xác nhận (L1) → model học thêm đặc trưng → gold độc lập kiểm. Model không tự định nghĩa lại lỗi.
**Cấu trúc:** RF-DETR **1 lớp** (giữ hết box — QĐ 311) + **bộ gọi lớp riêng** · 5 đối tượng hình học `rf_proposal_box` · `pixel_candidate_region` · `tight_box` · `review_roi` · `training_box` · chỉ nhãn L1 đã xác nhận vào train.
| Thứ tự | Việc | Backlog | Gắn V | Quyết định (QĐ 313) | Điều kiện / tiêu chí | Trạng thái |
|---|---|---|---|---|---|---|
| 1a | **V4 Bước 0** quy chuẩn vẽ + provenance + 3 đối tượng box mới | ALN-303 · EXP-113 | V4 | Duyệt | 2 lần vẽ nhất quán | ▶ kế tiếp |
| 1b | **ALN-317** máy đo đặc tính mọi box RF (pilot + Q4) — chỉ đo + ghi | ALN-317 | V7 | Duyệt | 100 % box có số, có phiên bản; **chưa tự loại** | README chờ viết |
| 1c | **Đối chứng T34:** `p23` train lại + 19 vết audit ↔ `p23` gốc, cùng checkpoint / seed / cấu hình, chấm `_09` sạch | ALN-318 | — | Duyệt thử nghiệm | kết quả âm **không** bác kiến trúc | README chờ viết |
| 2 | **Kho mẫu âm N1 / N2 / N3** (box RF điểm cao, video phát triển, Andy chấm mù theo tấm) | ALN-319 | V5 | Duyệt hướng | có lý do âm; **không `_09` / `_14` (kể cả Shadow)** | sau 1b |
| 3 | **Ngưỡng dương / âm theo cáp** (bỏ-1-video) | ALN-320 | V8 / V9 | Duyệt nghiên cứu | mục tiêu R ≥ 0,90 + bớt 50 % box là giả thuyết; không đạt → chế độ giữ ứng viên + REVIEW + L1 | sau 2 |
| 4 | **EXP-121** Qwen3-VL + class card gọi lớp | ALN-316 | V12 | Duyệt hướng — chuẩn bị song song | README phải duyệt trước khi chạy | README v0.1 DRAFT |
| 5 | **Sinh nhãn theo tiêu chuẩn** + L1 xác nhận | ALN-321 | — | Duyệt có điều kiện | tiêu chuẩn + provenance + quy trình xác nhận đủ; lưu nguồn nhãn / phiên bản / người xác nhận / chỉnh sửa | sau 3 |
| 6 | **Train RF-DETR 1 lớp** trên nhãn chuẩn | ALN-322 | V14 | **Chưa duyệt chạy** | chờ nhãn chuẩn + thiết kế đối chứng; thắng `p23` trên gold V4 + `_09`, giờ người giảm | sau 5 |
| 7 | Vòng cải thiện | — | V15–V18 | Duyệt nguyên lý | mỗi vòng đánh giá độc lập | — |
| 8 | **Cold start khách / cáp mới + so hồ sơ đặc tính** + gold riêng mỗi khách (§3.0) | ALN-323 | V8 / V15 | chờ tư vấn ALN-CONS-071 | gold không train; không mượn GT nguồn khác | phiếu tư vấn v0.1 |
**Đo hiệu quả (bắt buộc):** vết thật tìm được (kể cả GT cũ bỏ sót) · box sai phải xoá · vết vẽ thêm · **giờ người / ảnh** · chất lượng nhãn sau xác nhận — không chỉ P / R / F1.
**Không làm:** train thêm chỉ bằng box tay cũ · áp thẳng ngưỡng Hydro ↔ LineVue · máy tự xoá box chưa đủ bằng chứng · Qwen làm GT · dự đoán chưa xác nhận vào train · tuyên bố model tốt hơn chỉ vì khớp tiêu chuẩn pixel.
Nguồn: [QĐ 313](../../source/20261114_andy_aln_qd313_duyet_kien_truc_andy_lo_trinh_cons070.md) · [ALN-CONS-070 v1.0](../../consultations/ALN-CONS-070_20261114_CONSULTATION_REPORT_TONG_HOP_KIEN_TRUC_ANDY.md) · [Grok duyệt](../../consultations/ALN-CONS-070/grok_duyet_20261114.md).

### GIAI ĐOẠN 1 — CHUẨN BỊ TAXONOMY, TỪ ĐIỂN VÀ DỮ LIỆU (máy làm ngay, không phải thử nghiệm)

**V1. Cây lớp lỗi và bảng ánh xạ nguồn**
- **Mục tiêu:** taxonomy chuẩn để Hydro và LineVue ánh xạ mà không mất định nghĩa gốc.
- **Thực hiện:** L0 DEFECT / NON_DEFECT / UNCERTAIN → L1 nhóm vật lý (Material Removal · Deformation · Strand Separation · Fusion · Surface Deposit · Non-defect) → L2 lớp chuẩn → L3 subtype (abrasion · gouge / nick …); lớp cha **SURFACE_DAMAGE**; tách **class · attribute · severity · decision status**; bảng `nhãn nguồn → lớp chuẩn → độ tin → mapping_rule_version`; giữ nguyên định nghĩa nhãn tại nguồn — LineVue không đổi định nghĩa Hydro khi chưa có chuyên gia; xếp chấm đen / bóng / loá / đổi màu theo D8.
- **Đầu vào:** danh sách nhãn LineVue, Hydro 7 lớp; QĐ 18 / 84 / 215 / 220.
- **Đầu ra:** `CANONICAL_CLASSES v0.1` · `SOURCE_CLASS_MAPPING v0.1`.
- **Đánh giá:** mọi nhãn nguồn có ánh xạ hoặc ghi "chưa ánh xạ"; test máy kiểm nhãn không hợp lệ; Andy duyệt ca mơ hồ.
- **Ước lượng:** 0,5 phiên; Andy ~20 phút.

**▶ Đã thực hiện V1 (13/11, ALN-300 Done) — cây lớp v1.1 APPROVED (QĐ 287 / 289):** [V1_CAY_LOP](V1_CAY_LOP/README.md) · [sheet](V1_CAY_LOP/CANONICAL_TAXONOMY_v1.1.xlsx)
- **L0** DEFECT / NON_DEFECT / UNCERTAIN · **L1** MATERIAL_REMOVAL (LONG_SCRATCH · ABRASION) · DEFORMATION (CRUSHED · BENT) · STRAND_SEPARATION (SPACED · BROKEN) · FUSION (WELDED) · SURFACE_DEPOSIT (DEPOSIT) · NON_DEFECT → **OTHER** (vùng âm, 11 mục: bụi / mốc · chấm đen · loá · bóng · đổi màu · khe · vân · phụ kiện · ngoài cáp · oxy hoá / sủi bọt · corrosion).
- **Định nghĩa:** lớp Hydro theo **S1** (QĐ 279) · abrasion = định nghĩa bổ sung LineVue "mài mòn làm sáng bề mặt" · **gouge gộp scratch** (QĐ 213 / 278, số đo không tách) · welded = kim loại chảy; sém / dộp / chảy tràn chưa đứt = deposit (QĐ 279 / 283) · sủi bọt → OTHER (QĐ 282) · space strand = hở sợi Hydro (QĐ 281).
- **Bổ sung ngoài v1.4:** quy tắc mở lớp (AUC ≥ 0,75 · cận dưới ≥ 0,70 · cùng bộ · ≥ 30 vết / ≥ 5 video · người 2 — QĐ 285) · không có data → gộp nhóm cha (QĐ 291) · OTHER = vùng âm khi train (QĐ 286) · **L3 chưa mở** (chờ V4; DENSE có số mô tả, chưa kiểm).
- Ánh xạ: 72 dòng · 6 nguồn · 0 ca mơ hồ (M1–M7 chốt QĐ 278–284) · nhóm Andy v5 (461 box).

**V2. REF-018 V3 — sổ đặc tính kỹ thuật 3 phần**
- **Mục tiêu:** chuyển REF-018 từ bảng ngưỡng rời rạc thành sổ đặc tính kiểm tra và truy xuất được.
- **Thực hiện:** tách **Defect Specification** (lỗi / không lỗi / chưa chắc; định nghĩa dương / âm; ảnh dương / âm) · **Annotation Specification** (người vẽ + ghi nhãn thế nào) · **Machine Specification** (máy đo / phát hiện / nối / phân lớp / từ chối thế nào). Mỗi đặc tính có: `feature_id` · định nghĩa + ý nghĩa vật lý · đơn vị · công thức + version · **vùng đo (1 / 4 loại)** · đầu vào · điều kiện hợp lệ · lý do không hợp lệ · nguồn · n · số video · số cáp · kết quả theo nguồn / cáp · AUC / metric · trạng thái chuyển nguồn · quyền dùng trong quyết định; trạng thái 7 bậc MEASURED → FINAL. Giữ nguyên số V2, đánh dấu trạng thái thật; không nâng MEASURED khi thiếu vùng đo / n / version. Ngừng thêm ngưỡng vào V2 (D10).
- **Đầu ra:** REF-018 V3 + module đọc / kiểm tra (`tieu_chuan.py`).
- **Đánh giá:** test cảnh báo khi thiếu trường bắt buộc; đọc được bảng; Andy xem 5 dòng mẫu.
- **Ước lượng:** 1 phiên.

**▶ Đã thực hiện V2 (13/11, ALN-301 Done) — REF-018 V3 = bản chính thức, V2 đóng băng (QĐ 292):** [V2_REF018_V3](V2_REF018_V3/README.md) · [Excel V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
- 3 phần: A Defect Spec (9 lớp · định nghĩa âm + 13 ảnh âm trỏ ảnh gốc — QĐ 289 / 293) · B Annotation Spec (khung, chờ V4) · C Machine Spec **70 dòng** (61 dòng V2 không mất số + 9 dòng mức) — MEASURED 19 · CANDIDATE 51.
- **Bổ sung ngoài v1.4 — mức độ quy ra số (QĐ 288 / 290):** 3.820 box Hydro, 6 / 9 cặp mức đạt → ngưỡng TẠM: scratch box > 2,18 sợi · crushed > 1,83 sợi² · bent > 0,65 · spaced > 4,86 sợi · broken p→c L* p10 < −34 · c→e dài > 3,56 sợi; deposit / welded chưa đạt; cập nhật khi có data.

**V3. Kiểm kê dữ liệu và chia tập**
- **Mục tiêu:** xác định dữ liệu nào thật sự độc lập, đủ điều kiện cho từng thử nghiệm.
- **Thực hiện:** đếm **video LineVue độc lập** (không thuộc pilot · Q4 · E3 · ảnh train RF · chưa dùng chọn ngưỡng / luật); kiểm frame trùng / gần trùng; kiểm nguồn + **hướng cáp** Hydro; Hydro có trường **severity** không; kiểm kê model, cấu hình RF, **số proposal thật / ô + tỉ lệ box trùng**; manifest ảnh / video + checksum; chia train / development / validation / test theo video; đánh dấu tập có liên hệ / rò nguồn.
- **Đầu ra:** data manifest · bảng split · báo cáo chất lượng dữ liệu.
- **Đánh giá:** mọi ảnh truy được về video / nguồn; không có video giao nhau giữa các tập tuyên bố độc lập; trường thiếu ghi rõ.
- **Ước lượng:** 0,5 phiên.

**▶ Đã thực hiện V3 (13/11, ALN-302 Done — QĐ 293 / 294 / 295):** [V3_KIEM_KE](V3_KIEM_KE/README.md) · manifest 2.241 ảnh LineVue (DS-003 khớp, 0 biến động) · bảng chia ngay dưới.
- Chỉ `new_inspection_14` chưa vào tập nào (Andy đã xếp 225 ảnh vào Shadow) → **V19 chuyển sang `_14`**; E3 → so sánh có ghi sổ (QĐ 295) · **CA-049** frame 72 `_09` lọt RPT-030 / EXP-065 · 9 nhóm ảnh trùng hệt (cùng video).
- Andy1011 / cat_chuan = dẫn xuất, sẽ xoá → khoá danh sách 433 ảnh gốc, hồ sơ trỏ ảnh gốc (QĐ 293) · old_defect 39 tệp = 1 bent + 35 deposit (+ có abrasion / scratch), chỉ học (QĐ 294).
- Hydro có severity (đã dùng QĐ 288); hướng cáp Hydro + số proposal RF: dùng số cũ, chưa đo lại.

**▶ Bảng chia dữ liệu LineVue (thực hiện nguyên tắc §2.2 B · QĐ 153 / 295):** 1 "video" = 1 lượt quay (mã trong tên file). Quy luật giữ **QĐ 153** (trọn video, trộn chung `anomaly` + `good`, không chia theo frame, không 70 / 15 / 15 theo ảnh) + 3 ghi chú kiểm kê. [Bảng chia](V3_KIEM_KE/CHIA_TAP_V2_DE_XUAT.xlsx)

| Tập | Inspection / video | anomaly | good | Tổng | % |
|---|---|---|---|---|---|
| Phát triển (train · chọn ngưỡng · luật; đánh giá bỏ-1-video) | new_inspection_04 · 05 · 15 · 19 · 20 · 22 · 29 · 40 · 46 · 47 · 49 + old_old_video_1–4 | 980 | 782 | 1.762 | 78,6 % |
| Nghiệm thu (QĐ 154) | **new_inspection_09** — bỏ frame 72 (CA-049) | 103 | 90 | 193 | 8,6 % |
| **Test = V19 nghiệm thu cuối (QĐ 295)** | **new_inspection_14** — vẽ mù theo V4, chấm một lần; cờ "Andy đã xếp Shadow" | 120 | 106 | 226 | 10,1 % |
| E3 so sánh có ghi sổ (QĐ 295) | 20 ảnh rải trong 14 video phát triển — không train; đã chấm 4 lần | 8 | 12 | 20 | 0,9 % |
| Chỉ học (QĐ 152 / 294) | old_old_defect_folder (36 ảnh khác nhau: 1 bent · 35 deposit) | 39 | 0 | 39 | 1,7 % |

> Hệ quả: E3 / Q4 **không** độc lập theo video (chung video pilot); "độc lập" chỉ tuyên bố trên `new_inspection_14`.

**▶ V3.1 (15/11, phiên 51 — QĐ 327 / 328; thay dòng "Test = V19" và câu "Hệ quả" ngay trên):** rà chéo GPT ×2 + Grok → **không còn tập nào độc lập sạch**. `_14` = **Gold v1 có hạn chế**, `prior_exposure` = **MEASURED** (đã xếp nhóm + đo đặc tính ở EXP-065 + thử luật bóng) · `_09` = pilot đo công · E3 = DEV_REGRESSION · CALIB độc lập trống · Gold v2 / tập đo công sạch = **video mới** (T45). Bảng vai trò: [V3_KIEM_KE §7](V3_KIEM_KE/README.md) · kết quả máy M05–M07: [V3_KIEM_KE/V3_1/](V3_KIEM_KE/V3_1/) · M04 cùng đoạn cáp: [EXP-135](../../../../experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/README.md) — **DỪNG, giữ tham khảo** ([QĐ 330](../../source/20261115_andy_aln_qd330_tap_trung_ke_hoach.md), Andy Tin #1726): đã chạy lượt 2 → Q3 INCONCLUSIVE (`_14` / `_09` 0 ứng viên cùng đoạn cáp) · không làm v1.1, không bắt Andy xem 10 cặp; M04 thay bằng M04a metadata + trình tự khung (QĐ 329, ✅) · **chia tập không đổi → T44 / V3 khép**. *(Sửa 16/11, Andy Tin #1883: dòng cũ ghi "APPROVED, đang làm" là chưa cập nhật theo QĐ 330.)*

### GIAI ĐOẠN 2 — QUY CHUẨN VẼ VÀ THƯỚC ĐÁNH GIÁ CỦA NGƯỜI

**V4. EXP-A — Annotation Specification v0.1 → v0.2 và kiểm tra đồng thuận** *(thử nghiệm — README duyệt trước khi chạy)*
- **Mục tiêu:** chuẩn hình học + ngữ nghĩa **trước** khi dùng nhãn đánh giá máy (mọi đo sau phụ thuộc vào đây).
- **Thực hiện:** định nghĩa CONFIRMED_DEFECT · UNCERTAIN_CANDIDATE · NON_DEFECT; tight_box · review_roi · defect_instance; toạ độ `(x_min, y_min, x_max, y_max)`, số nguyên / thực + làm tròn, biên inclusive / exclusive, clipping, mask cùng cỡ ảnh gốc, định dạng lưu; vết sát nhau / khác lớp / vết dài / đứt đoạn / vùng dày / bị che; `fragment_ids`; mức độ **riêng theo lớp** (`severity_label` người + `severity_features` máy); số phiên bản quy chuẩn; **30–50 thẻ ảnh mẫu** đủ: dương · âm · khó · không vẽ · vẽ liền · vẽ tách · vùng trộn. **Tương phản 0,30 chỉ là dấu hiệu hỗ trợ cho vết tối (QĐ 217)**; **không** dùng dài tối thiểu 1 sợi để phủ nhận một lỗi nhỏ có thật.
- **Kiểm tra đồng thuận:** pilot **30 ROI** phân tầng (≥ 10 vùng dày nếu có; cả vùng thưa, vết dài, vết mảnh, bóng / loá, ca không chắc) — **2 người gán độc lập, không xem nhãn của nhau** → sửa thành v0.2 → **~100 ROI xác nhận từ video khác** nhóm đã dùng sửa (thiếu → ghi "xác nhận nội bộ"). Không có người thứ 2: Andy gán lại sau ≥ 48 giờ — **chỉ đo intra-rater, không thay inter-rater**.
- **Đánh giá:** báo riêng (1) đồng thuận có / không lỗi · (2) số instance · (3) lớp + mức (Cohen's kappa · weighted kappa) · (4) IoU box **sau ghép cặp 1–1** + số box không ghép mỗi phía · (5) lệch diện tích / biên mask · thời gian / vùng. Mốc pilot nội bộ: số instance ≥ 85 % · kappa lớp ≥ 0,70 · kappa mức ≥ 0,60 · median IoU ≥ 0,70 — không phải tiêu chuẩn quốc tế; không đạt → sửa định nghĩa / ảnh mẫu trước khi mở rộng.
- **Đầu ra:** Annotation Specification v0.1 → v0.2 · Class Cards · báo cáo bất đồng.
- **Ước lượng:** 2–3 phiên; Andy ~4 giờ; người thứ 2 ~4 giờ.

**V5. Kho mẫu người xác nhận**
- **Mục tiêu:** kho dương · âm khó · nền lành · chưa chắc có nguồn gốc rõ.
- **Thực hiện:** mở rộng trang review ALN-282 theo V4; chọn mẫu phân tầng (điểm RF · cáp · video · nhóm lỗi), lưu `sampling_stratum`; ghi lớp, trạng thái, lý do không lỗi, người xác nhận; âm khó có chủ đích: bụi · mốc · bóng · loá · mép cáp · khe sợi · phụ kiện · chấm tối trong khe · vân bình thường; **proposal RF không phải positive** cho tới khi người xác nhận theo V4; chia theo video; **E3 không vào kho**.
- **Đầu vào:** 10.249 RF proposals · 1.408 ảnh LineVue · V4.
- **Đầu ra:** kho mẫu có version + provenance.
- **Đánh giá:** độ phủ theo cáp / video / lớp · số mẫu thiếu · ảnh trùng · tỉ lệ uncertain · xác nhận 0 ảnh E3. Mục tiêu 30–50 positive / lớp / cáp và 50–100 âm khó / cáp **khi dữ liệu cho phép** — không ép quota, báo n thật.
- **Ước lượng:** 0,5 phiên; người 2–4 giờ.

**▶ Bổ sung V5 (Tin #1446):** thêm 36 ảnh old_defect (ALN-189: 35 deposit · 1 bent · có abrasion / scratch; nguồn khác cỡ) làm mẫu dương; vẽ box cùng lượt V4 / V5 · ảnh âm sẵn (QĐ 284 / 289).

**V6. Ngưỡng nhìn thấy theo số đo**
- **Mục tiêu:** giới hạn quan sát theo lớp / cáp — **không chọn ngưỡng chỉ vì AUC cao**.
- **Thực hiện:** ≥ 100 vùng (lỗi rõ · lỗi nhẹ · nền lành · âm khó; 3 cáp); **chia theo video thành calibration** (chọn ngưỡng) · **validation** (so phương án) · **test** (giữ riêng, không chỉnh); tách vết tối · vết sáng · abrasion; đo tương phản · dài · rộng (sợi) · diện tích · liên tục; đường P–R / ROC; chọn điểm vận hành theo **chi phí bỏ sót + báo nhầm + công người**; bootstrap theo video.
- **Đầu ra:** bảng ngưỡng nhìn thấy v0.1 theo lớp / cáp + độ bất định (PROVISIONAL) → V2.
- **Đánh giá:** P / R trên phần test · số positive / negative · số video / cáp · KTC · chi phí thao tác.
- **Ước lượng:** 1 phiên.

### GIAI ĐOẠN 3 — TỪ ĐIỂN ĐẶC TÍNH VÀ KIỂM ĐỊNH

**V7. EXP-110 — Feature Dictionary và độ ổn định phép đo** *(thử nghiệm)*
- **Mục tiêu:** đặc tính có định nghĩa, phiên bản, điều kiện dùng rõ.
- **Nhóm đặc tính:** lõi (góc lệch sợi · dài / rộng theo sợi · diện tích · thuôn · tương phản có dấu · liên tục / số mảnh) · texture (nhám · năng lượng cạnh · coherence **theo từng cáp** · Gabor response) · ngữ cảnh (khoảng cách tới lỗi gần nhất · tới mép cáp · box–mask overlap · box width / strand width · phân nhánh) · phụ (độ sắc mép · `depth_visual_proxy` / `deformation_2d_score` · `severity_features`). **Không** dùng `physical_depth` với ảnh RGB 2D.
- **Thực hiện:** dùng lại code EXP-095 / 096 / 097 / 101; đặc tả máy đọc 14 trường (`feature_id · definition · unit · input_representation · measurement_region · preprocessing_version · formula_version · validity_conditions · invalid_reason · source_domain · sample_count · video_count · cable_count · measurement_code_version`); đo trên mask người · mask SAM · box ở **nhánh riêng**; nền 3 vòng + cờ `background_unreliable` + lý do; giữ raw + normalized, giữ dấu tương phản; Gabor lưu bank · scale · wavelength · orientation · gamma · phase · chuẩn hoá · version — **bank cố định làm baseline; tối ưu bank (PSO / GA) chỉ sau khi có validation độc lập theo video**; đối chứng chuẩn hoá Retinex · gray-world · vùng kim loại; hồ sơ cáp × camera × ánh sáng. EXP-101 (Gabor tách vết) là thử nghiệm riêng.
- **Đầu ra:** `FEATURE_DICTIONARY v0.1` · module đo có version · unit test · báo cáo repeatability.
- **Đánh giá:** (1) cùng đầu vào + version → kết quả xác định (**chỉ là tính xác định của code**) · (2) **độ ổn định đo**: lượng hoá độ lệch khi đổi crop · mask · cửa sổ nền · ước lượng trục sợi → đặc tính nhạy gắn cờ · (3) mỗi đặc tính có n · số video · số cáp · điều kiện hợp lệ · (4) không lên MEASURED khi thiếu n / vùng đo / version.
- **Ước lượng:** 1,5–2 phiên.

**V8. EXP-111 — Đặc tính chung hay riêng theo nguồn / cáp** *(thử nghiệm)*
- **Mục tiêu:** đặc tính nào dùng chung về phép đo, đặc tính nào cần hiệu chỉnh riêng.
- **Trạng thái:** COMMON (định nghĩa + phép đo + chiều diễn giải ổn định trong phạm vi đã kiểm; ngưỡng vẫn có thể khác) · COMMON_MEASURE_DOMAIN_THRESHOLD · DOMAIN_SPECIFIC · UNVALIDATED.
- **Thực hiện:** **trước hết kiểm tương đương vùng đo** Hydro ↔ LineVue; so theo từng nguồn và từng cáp; chuyển nguồn **2 chiều** (Hydro → LineVue và ngược lại) + confusion matrix; leave-one-cable-out; bootstrap theo video; AUC trên **cả mẫu lỗi lẫn nền**, báo n dương · n âm · số video · KTC; ngưỡng đặt trên cả phân bố lỗi và nền.
- **Đầu ra:** `LINEVUE_SCRATCH_PROFILE v0.1` (PROVISIONAL) + hồ sơ Hydro riêng · transfer status + decision eligibility từng đặc tính → V2.
- **Đánh giá:** báo riêng từng nguồn / cáp; mốc AUC 0,80 / 0,75 / không đảo chiều chỉ là **sàng lọc nội bộ**, không tự duyệt; **3 cáp → leave-one-cable-out chỉ là kiểm độ nhạy, không chứng minh tổng quát cho cáp mới**; không tự chuyển ngưỡng vì AUC trong nguồn cao (EXP-095).
- **Ước lượng:** 1,5 phiên.

**V9. Ranh giới lớp lỗi và thuộc tính phụ (deposit · abrasion · gouge / nick · crush · chấm đen)** *(khảo sát — chưa tự động phân lớp)*
- **Mục tiêu:** khả năng phân biệt các lớp LineVue và dấu hiệu phụ.
- **Thực hiện:** 120–180 vùng **tổng** (≥ 5 video, mỗi nhóm 30–50 nếu có); mỗi mẫu có lớp cha · lớp con · UNCERTAIN (không ép chọn lớp con); **crush chỉ khi có bằng chứng biến dạng** — chỉ bề mặt → SURFACE_DAMAGE + `deformation_visible`; gouge / nick là nhãn ứng viên định nghĩa bằng thẻ ảnh + người phân xử (không lấy định nghĩa chi tiết kim loại khác); chấm đen / mốc tách nguyên nhân quan sát được: bụi · mốc · deposit thật · chấm tối khe sợi · bóng (dùng `circularity` + vị trí so sợi) — không suy "đen = deposit"; không dùng sáng / tối làm tiêu chí duy nhất; không suy độ sâu từ RGB; so 3 cách: lớp riêng · lớp cha + thuộc tính · lớp riêng có quyền uncertain.
- **Đầu vào:** V4 · V5 · bộ deposit mới Andy chọn (QĐ 261) · V7.
- **Đầu ra:** Class Cards + báo cáo ranh giới lớp.
- **Đánh giá:** macro-F1 · confusion matrix · P / R từng lớp · **số mẫu mỗi lớp** · tỉ lệ uncertain · kết quả theo video (LOVO) · tỉ lệ bất đồng người. Lớp con không ổn định → vận hành dùng lớp cha, dữ liệu vẫn lưu lớp con ứng viên.
- **Ước lượng:** 2 phiên; người dùng chung V5.

**▶ Cập nhật V9 sau V1:** gouge / nick **không** còn là nhãn ứng viên — gộp scratch (QĐ 278); SURFACE_DAMAGE đã bỏ (QĐ 289) → "chỉ bề mặt, chưa chắc" gán nhóm L1 MATERIAL_REMOVAL; abrasion ↔ crushed còn chưa kết luận (cần đo cùng bộ LineVue).

**V10. EXP-C — Audit nhãn Hydro và 142 mask scratch** *(thử nghiệm)*
- **Mục tiêu:** xác định nhãn Hydro dùng được cho nhiệm vụ nào; không coi box / mask hiện tại là ground truth hình học tuyệt đối.
- **Thực hiện:** box + lớp chuyên gia giữ cho detector / ngữ nghĩa. **Bước 0** kiểm kê số mẫu thật từng tổ hợp lớp × cáp (không có → `NOT_AVAILABLE`, không lấy bù). **Bước 1** audit độc lập 142 mask scratch (nguồn tạo · độ phân giải · ranh giới · nhất quán) — chia 2 phần, **không vừa tối ưu thuật toán vừa báo kết quả cuối trên cùng mask**. **Bước 2** lấy mẫu phân tầng (lớp · cáp · chất lượng nhãn): (1) người xác nhận vùng + lớp trên ảnh gốc → (2) **người vẽ** mask / box theo V4 → (3) thuật toán pixel / SAM tạo đề xuất **riêng** → (4) người đánh giá độc lập sửa / chấp nhận đề xuất → (5) **so thuật toán với hình học người vẽ** (không so với hình học do chính thuật toán tạo). Người thứ 2 kiểm chéo 20–30 % nếu có; không có → ghi "kiểm tra một người". Lưu `expert_original_box · pixel_proposed_mask · human_corrected_mask · final_box` + người sửa + version.
- **Đầu ra:** bảng mức dùng được của Hydro theo lớp / nhiệm vụ · tập hình học đã người xác nhận.
- **Đánh giá:** IoU mask / box người–người và thuật toán–người · boundary F-score · lệch diện tích · số sửa · thời gian sửa · tỉ lệ không phân xử được.
- **Ước lượng:** 2 phiên; Andy / người duyệt ~2–3 giờ (QĐ 192: không giao CVAT cho Andy — dùng trang review / máy đề xuất).

### GIAI ĐOẠN 4 — RF VÙNG DÀY, VLM VÀ ĐO HIỆU QUẢ VẬN HÀNH

**V11. EXP-B — RF ở vùng dày đặc và nối mảnh** *(thử nghiệm — không đổi cấu hình vận hành khi chưa có QĐ)*
- **Mục tiêu:** xác định nguyên nhân RF bỏ sót, định vị sai, gộp nhầm, chia vụn ở vùng dày.
- **Dữ liệu:** mật độ phân tầng theo **số instance người xác nhận** (1–2 · 3–5 · ≥ 6 · không đếm được), **không theo số box RF**; mục tiêu 200–300 ROI, ≥ 8 video độc lập (V3) — thiếu thì dùng hết, ghi **PILOT**; không thay video bằng frame liền kề.
- **Thí nghiệm RF (mỗi lượt đổi 1 yếu tố, đóng băng baseline):** ô 512 / chồng 0,10 (baseline) → ô 384 → ô 256 chỉ vùng dày → độ phân giải đầu vào → số query (đổi cấu hình mô hình: xác nhận implementation · checkpoint · fine-tune · `num_select` · VRAM — chỉ khi V3 cho thấy ô dày dùng gần hết query; **không đồng nhất `num_select` với `num_queries`**) → RF ROI + pixel segmentation. Ghi mỗi lượt: cỡ ô + chồng thật · cỡ ảnh trước / sau resize · pixel / bề rộng sợi · cách ghép vết qua biên ô · hợp nhất instance nhiều ô.
- **Nối mảnh:** M0 baseline (QĐ 164) · M1 khe **theo trục vết** 0,25 / 0,5 / 0,75 sợi · M2 + lệch hướng 15° / 30° · M3 + skeleton / ridge + tương phản nối — M3 đặc tả chạy lại được (hướng trục 2 đoạn · khe theo trục vết · skeleton từ ảnh / mask nào · đường nối kiểm ở đâu · tương phản nối so nền · điều kiện nối / bắt REVIEW). Giá trị là nhánh thí nghiệm, **không** phải luật vẽ cho người; không tự gộp 2 lỗi khác instance / khác lớp.
- **Đầu ra:** cấu hình ô tốt nhất trong phạm vi thử · luật nối đã đánh giá · báo cáo box lifecycle.
- **Đánh giá:** báo riêng **Miss** (instance người không có proposal) · **Localization error** (có proposal, hình học không đạt) · **Merge / Fragmentation**; recall @IoU 0,3 và 0,5 theo instance và mật độ · số proposal · tỉ lệ trùng · thao tác + giây người / ROI · VRAM + runtime; bootstrap theo video.
- **Ước lượng:** 3 phiên máy; người xác nhận dùng kho V5.

**V12. EXP-D — Benchmark VLM cục bộ** *(benchmark — không dùng tự động)*
- **Mục tiêu:** VLM chạy máy có giúp mô tả / gợi ý nhãn cho dấu hiệu phụ (bóng · loá · chấm đen · đổi màu) mà đặc tính khó phân biệt không.
- **Cấu hình:** mô hình ≤ 3B — bắt đầu Qwen2.5-VL-3B lượng tử trên RTX 2060 6 GB; đo VRAM · tốc độ · OOM · ổn định theo batch **trước** khi chạy lô; không mặc định 7B chạy được. Prompt lượt 1: mô tả dấu hiệu, không ép lớp · lượt 2: chọn trong taxonomy đã duyệt, tối đa 3 nhãn, có UNCERTAIN. Đầu vào: crop RF + crop rộng có sợi lân cận + ảnh mẫu + ảnh đối chứng bóng / loá. 100–150 crop (pilot); **tập phát triển prompt và tập đánh giá tách theo video** (không sửa prompt sau khi xem tập đánh giá). Lưu model ID · lượng tử · runtime · prompt version · ảnh đầu vào · thứ tự ảnh mẫu · output nguyên bản.
- **So sánh:** CV · VLM · CV + VLM trên cùng crop, cùng người xác nhận, thứ tự cân bằng.
- **Đầu ra:** báo cáo chất lượng gợi ý · runtime · VRAM · nhóm lỗi phù hợp.
- **Đánh giá:** precision theo từng hiện tượng · tỉ lệ uncertain · tỉ lệ conflict · giây người tăng / giảm · lỗi VLM tự suy diễn; nhãn thiếu mẫu → "chưa đủ mẫu". **VLM không tạo ground truth, không sửa mask, không tự loại box**; mâu thuẫn VLM ↔ CV → CONFLICT_REVIEW.
- **Ước lượng:** 1,5 phiên.

**V13. Ghi log công người theo lô**
- **Mục tiêu:** số thao tác và thời gian đo được đáng tin trước khi làm thước V14.
- **Thực hiện:** ghi riêng hành động keep · edit · delete · draw · join · split · reclassify · mark uncertain; tách thời gian người chủ động · chờ hệ thống · inference · gián đoạn; kiểm log FID-009 so hành động thật trên **≥ 30 ảnh** nhiều loại thao tác.
- **Đầu ra:** bảng thời gian + thao tác theo ảnh / lô.
- **Đánh giá:** đối chiếu log ↔ quan sát; báo sai lệch thật (mốc ~6 % từ thử 10 ảnh chỉ là kết quả ban đầu), ảnh lỗi, hành động thiếu.
- **Ước lượng:** 0,5 phiên + người ~1 giờ.

**V14. EXP-112 — Thử nghiệm chốt: tra cứu đặc tính sau RF có giảm công người không?** *(thử nghiệm — README mới theo thiết kế dưới)*
- **Mục tiêu:** quyết định giá trị vận hành của kiến trúc đặc tính.
- **Tầng 1 — A/B:** A = nháp Hạng 1 hiện hành · B = Hạng 1 + đo và tra cứu đặc tính đã kiểm định (chưa thêm DINOv2, sửa hình, đổi thứ tự xem). **Tầng 2 — ablation từng nhánh** sau khi biết B có lợi: DINOv2-kNN → sửa hình box / mask theo đặc tính → xếp thứ tự review → kết hợp nhánh có bằng chứng riêng.
- **Thiết kế:** lô LineVue mới (không dùng phát triển ngưỡng / prompt); cùng ảnh cho A và B; cùng quy chuẩn V4; cùng phần cứng; cùng người hoặc crossover có kiểm soát; thứ tự A / B cân bằng; nhãn tham chiếu do người xác nhận độc lập với đầu ra máy.
- **Metric chính:** thời gian chủ động của người / ảnh · số thao tác / ảnh · công sửa / xoá / vẽ / ghép / tách · lỗi thật bị loại nhầm · lỗi bị bỏ sót · tỉ lệ uncertain + thời gian xử lý uncertain. P / R, F1, IoU là metric hỗ trợ.
- **Guardrail:** không chấp nhận giảm công bằng cách tăng bỏ sót; không chấp nhận giảm thao tác bằng tự động loại vùng khó; báo **median, IQR**, phân bố theo video / lớp / cáp; có khoảng bất định. Mốc giảm công 15 % là **mục tiêu nội bộ**, không phải ngưỡng thống kê; cỡ mẫu theo biến thiên thời gian; thiếu → PILOT.
- **Đầu ra:** báo cáo A/B + khuyến nghị giữ / sửa / dừng tầng đặc tính.
- **Ước lượng:** 2,5 phiên máy; người xác nhận 2–4 giờ.

### GIAI ĐOẠN 5 — MỞ RỘNG SAU KHI CÓ BẰNG CHỨNG (ngoài đường găng 4 tuần)

**V15. Hiệu chỉnh cho khách / loại cáp mới ít dữ liệu** — thử K = 1 / 3 / 5 / 10 mẫu lỗi + ảnh nền lành cùng nguồn; leave-one-cable-out / leave-one-domain-out; chỉ hiệu chỉnh đặc tính đã chứng minh cần; không mặc định dịch toàn bộ ngưỡng z (chỉ là nhánh đối chứng); kết quả ban đầu chỉ **PROVISIONAL** (gợi ý + quyền từ chối), không gọi VALIDATED vì đạt trên vài mẫu. *Đầu ra:* quy trình cold-start + bảng dữ liệu tối thiểu (provisional). *Đánh giá:* P / R · báo nhầm nền lành · video không dùng phát triển · bất định. *Ước lượng:* 1,5 phiên.

**V16. Thử nghiệm bổ sung Hydro vào detector** — H0 LineVue hiện hành · H1 + Hydro cùng lớp (tỉ lệ thử 20 % / 40 % — nhánh thử, không mặc định) · H2 thêm lớp Hydro mới · H3 trộn cân bằng · nhánh âm khó + trọng số mẫu · nhánh RF ra nhóm L1 · nhánh đầu ra riêng theo nguồn; tập kiểm LineVue cố định, chia theo video, không lọt vào train / chọn checkpoint; nhiều seed; không đổi nhiều yếu tố một lúc. LineVue giảm hoặc công người tăng → về H0. *Ước lượng:* 3 phiên máy.

**V17. Chuẩn hoá nhãn pilot và quyết định train lại RF** *(mở khi có quyết định riêng)* — **Phần 1:** chuẩn hoá một phần nhãn pilot **chỉ hình học + lớp theo V4**, người làm / xác nhận; giữ nguồn gốc nhãn; **vòng đầu không dùng đặc tính máy (V7) để tạo nhãn train** (tránh tự xác nhận); không đưa nhãn chưa xác nhận vào tập chuẩn. **Phần 2:** train lại RF chỉ khi đủ dữ liệu chất lượng + Andy quyết; 80–300 vết / lớp là mốc lập kế hoạch; xét số video · đa dạng · cáp · chất lượng nhãn · lớp hiếm; so `p23` trên lô mới độc lập. *Ước lượng:* 1 phiên (phần 1) · ≥ 2 phiên (phần 2).

**V18. Mở rộng sang lớp lỗi khác** — welded · spaced · bent · broken · lớp khác theo dữ liệu sẵn có; lặp Feature Dictionary → Validation → Operational A/B **chỉ sau khi khung đo + quy chuẩn lớp đó đã có**; **không sao chép ngưỡng scratch**. *Ước lượng:* ~1 tuần / lớp.

**V19. Nghiệm thu cuối trên E3** → **▶ đổi sang `new_inspection_14` (QĐ 295):** E3 đã chấm 4 lần + chung video pilot; `_14` vẽ mù theo V4 rồi chấm một lần; E3 thành tập so sánh có ghi sổ. *(Nội dung gốc v1.4:)* — trước khi mở E3 **khoá**: checkpoint · mã nguồn + commit · cấu hình inference · taxonomy · annotation specification · metric + matching rule · checksum + manifest · người + thời điểm đánh giá. E3 dùng **một lần**; không dùng kết quả E3 chỉnh ngưỡng / prompt / taxonomy / model rồi báo lại trên E3. E3 = 20 ảnh / 60 vết, box vẽ bằng mắt → nghiệm thu trong phạm vi tập này, không phải bằng chứng tổng quát. *Ước lượng:* 1 phiên.

---

## 5. THIẾT KẾ ĐÁNH GIÁ VÀ QUY TẮC THỐNG KÊ CHUNG

### 5.1. Matching box
- Xác định điều kiện matching trước (IoU tối thiểu); **ghép 1–1** tối đa số cặp hợp lệ (Hungarian — đã có trong FID-000); nhiều nghiệm cùng số cặp → tiêu chí phụ định trước; không để một prediction ghép nhiều GT hoặc ngược lại.
- Báo TP · FP · FN · unmatched. **IoU 0,3 là metric chính cho LineVue (QĐ 161)**; IoU 0,5 bổ sung; ghép tâm chỉ chẩn đoán. Báo theo lớp · kích thước · mật độ · cáp · video.

### 5.2. Đo công người
`Công người / ảnh = thời gian người chủ động + số thao tác` — không gộp thời gian inference / chờ máy. Phân biệt keep · edit · delete · draw · join · split · reclassify · uncertain.

### 5.3. Khoảng bất định và tính độc lập
Báo số ảnh · video · cáp · lỗi; bootstrap theo **video**, không theo frame; KTC khi cỡ mẫu cho phép; không diễn giải chênh lệch nhỏ trên vài video là cải thiện chắc chắn; lớp hiếm ghi rõ n + bất định.

### 5.4. Không trộn ba loại bằng chứng
Mọi báo cáo phân biệt: **kết quả đo** (số trực tiếp) · **kết quả pilot** (chưa đủ khẳng định tổng quát) · **giả thuyết / đề xuất** (chưa kiểm). Không đổi trạng thái giả thuyết → đã xác nhận chỉ vì một lần chạy tốt.

---

## 6. ĐIỂM KIỂM VÀ ĐIỀU KIỆN CHUYỂN GIAI ĐOẠN
Điểm kiểm là cơ chế quản trị: Claude kiểm và **báo Andy**; không thay quy định duyệt README (QĐ 109); **không phải rào tự đặt** (QĐ 275) — Andy quyết khi chưa đạt.
| Điểm kiểm | Điều kiện | Chưa đạt thì |
|---|---|---|
| **G1** Dữ liệu + taxonomy | V1 xong · V2 có schema + version · V3 có manifest + split theo video · nhãn chưa ánh xạ ghi rõ · không tuyên bố độc lập cho tập trùng video | tiếp tục chuẩn bị dữ liệu; chưa mở rộng đánh giá mô hình |
| **G2** Annotation | V4 có quy chuẩn + ảnh mẫu + kết quả pilot đồng thuận + bất đồng ghi lại · V5 có provenance + trạng thái xác nhận · V6 tách lỗi rõ / nhẹ / nền khó · tập test không tham gia sửa quy chuẩn | sửa Annotation Spec; không lấy nhãn chưa ổn định làm GT |
| **G3** Đo đặc tính | V7 có định nghĩa · công thức · vùng đo · version + độ ổn định · V8 phân tích theo nguồn / cáp · đặc tính thiếu bằng chứng ở UNVALIDATED · không dùng ngưỡng chuyển nguồn chưa xác nhận | giữ đặc tính ở chế độ đo / nghiên cứu, không cho tự quyết |
| **G4** Sẵn sàng hệ thống | V9 báo cáo ranh giới lớp · V10 audit Hydro · V11 phân tích riêng miss / localization / merge / fragmentation · V12 benchmark · V13 log đã kiểm | không tích hợp nhánh mới vào pipeline vận hành; báo Andy trước khi chạy V14 |
| **G5** Thử nghiệm chốt + nghiệm thu | V14 A/B trên lô mới · metric + guardrail khoá trước · không rò dữ liệu · công người + chất lượng báo cùng lúc → mới quyết V15–V18 · V19 trên E3 sau khi khoá toàn bộ | không tuyên bố hệ thống đã giảm công hay sẵn sàng sản xuất |

---

## 7. QUẢN LÝ THỬ NGHIỆM, MÃ NGUỒN VÀ TÀI LIỆU
- **Mọi thử nghiệm cần README được Andy duyệt (QĐ 109) trước khi chạy.** README tối thiểu: mã + tên · câu hỏi nghiên cứu (một câu chính) · giả thuyết · phạm vi + giới hạn · dataset manifest + split · đầu vào / đầu ra · baseline (model · checkpoint · config · commit · seed) · biến độc lập + biến kiểm soát · `annotation_version` · `measurement_version` · vùng đo · metric + matching rule · cỡ mẫu + cách lấy mẫu · kiểm soát rò rỉ · công người (cách ghi log) · điều kiện dừng · rủi ro + xử lý · quyết định PASS / FAIL / INCONCLUSIVE / PILOT · người duyệt · kết quả thực tế + sai lệch so kế hoạch.
- **Mỗi lần chạy lưu:** commit · checkpoint hash · config hash · dataset manifest hash · seed · log runtime / VRAM · prediction + kết quả matching · báo cáo metric · ca lỗi đại diện (chạy qua `scripts/run_exp.py`, tự ghi RUN_INFO).
- **Quy tắc:** mỗi thử nghiệm đổi một nhóm yếu tố (trừ ablation thiết kế rõ) · không ghi đè kết quả / báo cáo cũ · sửa quy tắc / code → phiên bản mới truy lại được · cùng video ở train và test thì không gọi độc lập · không nâng VALIDATED khi thiếu n / vùng đo / version / số video · box vẽ tay cũ không là bằng chứng hình học tuyệt đối · E3 không dùng chọn / chỉnh gì · không thay pipeline vận hành chỉ vì P / R tốt hơn.
- **Ghi hồ sơ cùng lượt:** README EXP + sổ cái SC + PROJECT_STATUS + pipeline.html (AIMS §11d).

---

## 8. LỊCH TRIỂN KHAI VÀ NGUỒN LỰC

### 8.1. Lịch dự kiến (mốc theo điều kiện)
| Thời gian | Hạng mục | Kết quả cần đạt |
|---|---|---|
| **Tuần 1** | V1 · V2 · V3 · khởi động V4 (v0.1 + 30 ROI pilot); nền máy: V10 bước 0–1 · V12 kiểm VRAM · viết README V7 | taxonomy · schema · manifest + split · Annotation Spec v0.1 |
| **Tuần 2** | V4 → v0.2 · V5 · V6 · V7; khởi động V10 bước 2 / V11 nếu đủ điều kiện | quy chuẩn nhãn · kho mẫu · feature dictionary + test |
| **Tuần 3** | V8 · V9 · V10 · V11 · V12 · V13 (V15 / V16 nhánh nghiên cứu nếu máy rảnh) | báo cáo đặc tính · Hydro · RF vùng dày · VLM · log; ghi rõ phần thiếu mẫu |
| **Tuần 4** | V14 (khi G1–G4 đạt, Andy duyệt README) | kết quả A/B công người + chất lượng |
| **Sau tuần 4** | V15 · V16 · V17 · V18 · V19 | cold-start · Hydro · chuẩn hoá nhãn / train lại · mở rộng lớp · nghiệm thu E3 |
Lịch 4 tuần là **mục tiêu**, không phải cam kết bất kể chất lượng dữ liệu; V4 / dữ liệu chưa đạt → lùi bước phụ thuộc, không bỏ qua kiểm định để giữ lịch.
![Lịch RPT-046](../../Andy_Note/Main%20reports/figs/SC-20261113-24_QD276_RPT046/lich_rpt046_v13.png)

### 8.2. Nguồn lực
| Nguồn lực | Dự kiến |
|---|---|
| Máy tính | máy cục bộ hiện có, RTX 2060 6 GB |
| Ngân sách | 0 USD |
| Claude AutoLine | phân tích, viết tài liệu, code, kiểm tra, chạy thử nghiệm đã duyệt |
| AI tư vấn (GPT · Grok · Copilot) | phản biện, đánh giá chéo — Andy gửi khi cần |
| Andy | chủ dự án: duyệt quy chuẩn, duyệt README, quyết định thử nghiệm + nghiệm thu |
| Người thứ 2 | kiểm độc lập V4 và một phần V10 nếu có (ưu tiên người gán nhãn Kinectrics) |
| Thời gian máy (Claude) | ~27–31 phiên cho V1–V14 + V17 (1); V15 / V16 thêm ~4–5 phiên |
| Thời gian Andy | ~7–12 giờ |
| Người thứ 2 | ~4–6 giờ |
| V18 | tính riêng theo từng lớp |
Ước lượng cập nhật sau tuần đầu; không phải dự báo chắc chắn.

---

## 9. RỦI RO CHÍNH VÀ BIỆN PHÁP KIỂM SOÁT
| Rủi ro | Hậu quả | Biện pháp |
|---|---|---|
| Box cũ không phải ground truth hình học | metric định vị sai lệch | V4 tạo chuẩn mới; box cũ chỉ là nhãn tham khảo |
| Không đủ video LineVue độc lập (~8) | kết luận không tổng quát | dùng hết video còn lại, ghi PILOT; không thay bằng frame liền kề |
| Rò rỉ video | kết quả quá lạc quan | chia theo video, kiểm manifest |
| Đặc tính phụ thuộc vùng đo / mask | ngưỡng không ổn định | ghi vùng đo 1 / 4 loại, đo độ nhạy, gắn cờ |
| Chuyển ngưỡng giữa nguồn | báo nhầm / bỏ sót | hồ sơ riêng theo domain / cáp |
| RF gộp / chia vết | sai số instance, tăng công sửa | box lifecycle; đo merge / fragmentation riêng |
| VLM suy diễn / vượt 6 GB | nhãn sai có vẻ thuyết phục / không chạy được | chỉ gợi ý + uncertain + conflict review; lượng tử thấp hơn hoặc bỏ nhánh |
| Thiếu người thứ 2 | không đo được inter-rater | ghi rõ giới hạn; không gọi intra-rater là đồng thuận giữa người |
| Quy chuẩn không đạt đồng thuận | thước người không tin được | phân tích bất đồng (định nghĩa · mức · ranh giới · tách / liền), sửa thẻ mẫu, chấm lại — không chỉ tăng mẫu |
| Máy tự xác nhận | tốt trên kho, xấu trên lô mới | kho chia video; V14 lô mới; đặc tính không gắn nhãn tập kiểm; V17 không dùng đặc tính tạo nhãn |
| E3 bị dùng để tinh chỉnh | mất giá trị nghiệm thu | khoá E3 + quy trình mở tập |
| Giảm thao tác nhưng tăng bỏ sót | lợi ích giả | guardrail chất lượng + kiểm độc lập |
| Thiếu dữ liệu lớp hiếm | kết luận không đáng tin | ghi UNVALIDATED / NOT_AVAILABLE; không lấy proposal máy làm GT |
| V14 không giảm công | không có giá trị tự động hoá | dừng dùng tra cứu cho tự động; giữ bảng đặc tính làm tài liệu hỗ trợ người |

---

## 10. TIÊU CHÍ THÀNH CÔNG CỦA KẾ HOẠCH
Kế hoạch đạt mục tiêu nghiên cứu khi có bằng chứng trả lời:
1. Annotation Specification có giúp người gán nhãn **nhất quán hơn** không?
2. Các đặc tính kỹ thuật có **phép đo tái lập + ổn định** không?
3. Đặc tính nào **dùng chung** được về phép đo, đặc tính nào cần **ngưỡng riêng**?
4. RF đang thất bại do **miss, localization hay merge / fragmentation**?
5. **Hydro** hỗ trợ được nhiệm vụ nào mà không làm sai lệch LineVue?
6. **VLM** có tăng giá trị hỗ trợ sau khi tính cả thời gian người kiểm tra không?
7. Tầng **tra cứu đặc tính sau RF có giảm công người** trên lô mới không?
8. **Chất lượng lỗi thật** có được bảo toàn khi giảm thao tác không?

**Thước thành công vòng 1:** (1) quy chuẩn v0.1 → v0.2 đạt đồng thuận theo mốc pilot · (2) từ điển scratch có vùng đo + trạng thái rõ · (3) V14: công người / ảnh giảm (mục tiêu ≥ 15 %) — tối thiểu không tăng — mà lỗi thật bị loại nhầm không tăng.
**Tiêu chí triển khai:** chỉ đưa một thành phần vào pipeline vận hành khi có bằng chứng phù hợp nhiệm vụ, nguồn dữ liệu và phạm vi dùng; thành phần chưa đủ bằng chứng ở chế độ nghiên cứu / hỗ trợ người.

---

## 11. CÁC QUYẾT ĐỊNH CẦN CHỦ DỰ ÁN PHÊ DUYỆT
Ghi từng quyết định: **Đồng ý · Đồng ý có sửa · Không đồng ý.** Việc viết lại kế hoạch **không** phải bằng chứng Andy đã phê duyệt các quyết định này (QĐ 276 chỉ đồng ý nội dung cập nhật).

### 11.1. D1–D11 (sau CONS-066)
| Mã | Quyết định | Claude khuyên | Việc | Andy |
|---|---|---|---|---|
| D1 | Kiến trúc B (RF chung tìm vùng + tra đặc tính theo cáp) · LineVue trước | Đồng ý | V1–V14 || **Đồng ý** (QĐ 277) |
| D2 | Cùng cách đo, không bắt cùng ngưỡng | Đồng ý | V2 · V7 · V8 || **Đồng ý** (QĐ 277) |
| D3 | LineVue là hồ sơ dùng thật; Hydro hồ sơ riêng + khởi tạo RF | Đồng ý | V8 · V10 · V16 || **Đồng ý** (QĐ 277) |
| D4 | Cây lớp nhiều tầng; tách lớp · thuộc tính · trạng thái | Đồng ý | V1 || **Đồng ý** (QĐ 277) |
| D5 | Scratch là vòng đầy đủ đầu tiên; lớp khác khảo sát song song | Đồng ý | V7–V9 · V18 || **Đồng ý** (QĐ 277) |
| D6 | Đặc tính vào train RF chỉ khi FINAL + kiểm chứng (khuyến nghị) | Đồng ý | V17 || **Đồng ý** (QĐ 277) |
| D7 | Thước cuối = công người / ảnh + giới hạn bỏ sót | Đồng ý | V13 · V14 || **Đồng ý** (QĐ 277) |
| D8 | Chấm đen · bóng · loá · đổi màu | Bóng / loá / đổi màu = cờ, không tính lỗi; chấm đen đo tách deposit / cảnh báo | V1 · V5 · V9 || **Đồng ý** (QĐ 277) |
| D9 | Đo độ nhất quán người chấm | Đồng ý — người 2 độc lập; Andy 2 lần chỉ là intra-rater | V4 || **Đồng ý** (QĐ 277) |
| D10 | REF-018 V2 ngừng thêm ngưỡng; dựng V3 3 phần, không xoá số cũ | Đồng ý | V2 || **Đồng ý** (QĐ 277) |
| D11 | Gửi tiếp Grok vòng 2? | Không cần (đã có CONS-067 + đánh giá chéo) | — || **Đồng ý** (QĐ 277) |

### 11.2. E1–E9 (sau CONS-067)
| Mã | Nguyên tắc | Claude khuyên | Andy |
|---|---|---|---|
| E1 | Không dùng box cũ Andy / Hydro làm ground truth hình học tuyệt đối | Đồng ý || **Đồng ý** (QĐ 277) |
| E2 | Quy chuẩn vẽ có số đo + ảnh mẫu + mục đích sử dụng | Đồng ý || **Đồng ý** (QĐ 277) |
| E3 | Tách tight_box · review_roi · defect_instance | Đồng ý || **Đồng ý** (QĐ 277) |
| E4 | Không dùng 0,5 sợi làm luật bắt buộc cho người hay luật nối duy nhất của máy | Đồng ý (thay phần QĐ 164) || **Đồng ý** (QĐ 277) |
| E5 | Kiểm vùng dày trước khi tăng query / đổi kiến trúc | Đồng ý || **Đồng ý** (QĐ 277) |
| E6 | Hydro cho detector / ngữ nghĩa; hình học chỉ sau audit | Đồng ý || **Đồng ý** (QĐ 277) |
| E7 | Giữ lớp con + thuộc tính; cho phép lớp cha + uncertain | Đồng ý || **Đồng ý** (QĐ 277) |
| E8 | VLM chỉ gợi ý mô tả / nhãn, không tạo GT | Đồng ý || **Đồng ý** (QĐ 277) |
| E9 | Có người thứ 2 cho vòng xác nhận khi có thể; không có thì ghi giới hạn intra-rater | Đồng ý || **Đồng ý** (QĐ 277) |

### 11.3. Phê duyệt thử nghiệm
Sau khi phê duyệt kế hoạch, **từng thử nghiệm vẫn cần README riêng được duyệt (QĐ 109)** trước khi chạy. Phê duyệt kế hoạch không đồng nghĩa phê duyệt mọi thay đổi code, mọi lần train, mọi nhánh thí nghiệm, hay đổi pipeline vận hành.

---

### 11.4. ▶ Quyết định phát sinh khi thực hiện V1–V3 (13/11, phiên 46)
| QĐ | Nội dung | Việc |
|---|---|---|
| 278 | tách abrasion · gộp gouge vào long scratch | V1 |
| 279 | chuẩn định nghĩa = Hydro S1 · abrasion định nghĩa LineVue · welded = chảy · overheat dộp = deposit | V1 |
| 280 · 282 · 286 | lớp OTHER gom bụi / bóng / đổi màu / corrosion / sủi bọt · khi train = vùng âm | V1 |
| 281 · 283 · 284 | space strand = Hydro · 4 welded LineVue = deposit (+ chảy tràn) · Andy xét 9 box M6 | V1 |
| 285 · 291 | quy tắc mở lớp · không có data → gộp nhóm cha | V1 |
| 287 · 289 | cây lớp v1.0 → v1.1 (ý Copilot: BROKEN → STRAND_SEPARATION · ABRASION lên L2 · ảnh âm) | V1 |
| 288 · 290 | mức độ quy ra số · 6 ngưỡng tạm | V2 |
| 292 | REF-018 V3 chính thức, V2 đóng băng | V2 |
| 293 · 294 · 295 | dữ liệu dẫn xuất sẽ xoá · old_defect 1 bent + 35 deposit · V19 trên inspection_14 | V3 |

## 12. KẾT LUẬN VÀ KIẾN NGHỊ
Thứ tự triển khai: (1) chuẩn hoá taxonomy + dữ liệu → (2) khoá quy chuẩn annotation → (3) kho mẫu người xác nhận → (4) chuẩn hoá phép đo + từ điển đặc tính → (5) kiểm định đặc tính theo nguồn / cáp → (6) audit Hydro + RF vùng dày → (7) VLM như bộ gợi ý → (8) đo công người kiểm chứng được → (9) A/B V14 trên lô mới → (10) chỉ mở rộng train, lớp, nghiệm thu sau khi có bằng chứng.

**Quyết định kỹ thuật cốt lõi:** RF tìm vùng · từ điển đặc tính đo và mô tả · hồ sơ theo domain / cáp hiệu chỉnh · tầng quyết định có quyền từ chối · người giữ quyền xác nhận.
**Quyết định vận hành cốt lõi:** không tối ưu detector chỉ để có nhiều box hơn; tối ưu toàn quy trình để **giảm công người mà không tăng bỏ sót lỗi thật**.

**Kiến nghị:** phê duyệt ALN-RPT-046 v1.4 làm **kế hoạch điều hành** sau khi Andy xác nhận D1–D11 / E1–E9 (§11). Khi duyệt: Claude ghi QĐ, cập nhật bộ FINAL + pipeline.html + backlog, làm ngay V1–V3, viết README V4 trình duyệt. V14 là thử nghiệm quyết định giá trị vận hành; V19 là nghiệm thu cuối trên E3 được bảo vệ.

**Không được hiểu là:** kết quả thử nghiệm đã hoàn tất, pipeline đã được nghiệm thu, hay hệ thống đã đạt chứng nhận ISO.

---

## PHỤ LỤC 1 — Điều chỉnh của Claude so với khung GPT v1.1
Khung GPT v1.1 ([nguyên văn](gpt_ke_hoach_chuan_v1.1_20261113.md)) dựng từ bản v1.0, nên ở vài chỗ **quay lại nội dung trước khi sửa**. v1.4 giữ bản đã sửa:
| # | Khung GPT v1.1 ghi | v1.4 ghi | Vì sao |
|---|---|---|---|
| 1 | V10: "Máy có thể đề xuất mask; người chỉnh theo V4" | Người **vẽ trước**, thuật toán đề xuất **riêng**, so thuật toán với hình học người | GPT audit A11 tự chỉ ra lỗi thiên lệch neo này |
| 2 | V17: chuẩn hoá nhãn "theo V4 / V7" | Chỉ hình học + lớp theo **V4**; vòng đầu không dùng đặc tính máy (V7) tạo nhãn | Grok đánh giá chéo P1-4 · GPT CONS-066 P56 — tránh tự xác nhận |
| 3 | V6 không nêu chia tập riêng | Calibration / validation / test theo video | GPT audit A7 |
| 4 | V15: "COLD_START, PROVISIONAL hoặc VALIDATED" | Kết quả ban đầu chỉ PROVISIONAL | GPT audit §2.11 |
| 5 | Nguồn lực: 25–28 phiên · Andy 6–10 giờ | 27–31 phiên · Andy 7–12 giờ | tính lại ở v1.2 sau khi thêm việc |
| 6 | Cổng G1–G5 "không đạt thì không …" | Điểm kiểm Claude báo Andy, Andy quyết (QĐ 275) | QĐ 275 — không rào tự đặt; chỗ dừng thật là duyệt README (QĐ 109) |
| 7 | — | Thêm §1.2 dòng "vùng đo khác nhau" · "RF `num_queries = 300`" · "SAM mask" · §3.4 vùng đo 1 / 4 loại · §2.2 F | số đo dự án / Grok P0-1 |
| 8 | Gabor bank: "PSO / GA chỉ sau validation độc lập" | Giữ nguyên (ý mới của GPT, nhận) | — |

## PHỤ LỤC 2 — Nguồn và lịch sử
- Bản làm việc chi tiết (bảng 1 dòng / việc, đối chiếu mã H cũ → V, đánh giá chéo, audit, phụ lục lịch sử): [README.md v1.3](README.md).
- Nguyên văn: [Grok đánh giá chéo v1.0](grok_danh_gia_cheo_v1.0_20261113.md) · [GPT audit v1.0](gpt_audit_v1.0_20261113.md) · [GPT khung kế hoạch chuẩn v1.1](gpt_ke_hoach_chuan_v1.1_20261113.md).
- QĐ 275 (không chặn) · QĐ 276 (đồng ý cập nhật, trình bản cuối) — [nguồn](../../source/20261113_andy_aln_qd276_dong_y_cap_nhat_rpt046.md).

| Version | Date | Thay đổi |
|---|---|---|
| **v1.5** | 2026-11-13 | Andy Tin #1448 / #1449: bảng **trình tự + trạng thái** đầu §4 · ghi **▶ Đã thực hiện** vào đúng chỗ — bảng chia dữ liệu đặt trong **V3** (§2.2 B chỉ trỏ tới) · V1 · V2 · V3 · V5 · V9 · V19 (→ inspection_14) · §11.4 QĐ 278–295. Kế hoạch v1.4 giữ nguyên. |
| v1.4 | 2026-11-13 | **APPROVED — QĐ 277** (Andy Tin #1388 "đồng ý duyệt"): trạng thái + cột Andy §11 = Đồng ý. |
| v1.4 (dựng) | 2026-11-13 | **Bản kế hoạch chuẩn** (Andy Tin #1386): dựng theo khung GPT v1.1 (12 mục: tóm tắt · quản trị · kiến trúc · V1–V19 · đánh giá · điểm kiểm · quản lý thử nghiệm · lịch · rủi ro · tiêu chí · quyết định · kết luận) với nội dung RPT-046 v1.3; giữ 8 điều chỉnh của Claude (Phụ lục 1) |

## Lịch sử v1.6
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.6 | 2026-11-17 | Andy Tin #2217 / #2218: Word tệp này **tự sinh lại** khi .md đổi (`scripts/word_tu_dong.py`, hook PostToolUse + UserPromptSubmit) |
| v1.6 | 2026-11-17 | QĐ 373 (Andy Tin #2192): §4 bảng trình tự V1–V19 → bảng ánh xạ V → T + trạng thái 17/11; mã việc duy nhất = T; đường găng + Gantt ở TASK v0.2 §6b0 |
| v1.6 | 2026-11-15 | Andy Tin #1699: §0 cập nhật theo QĐ 318–325 (bảng điều bị thay · việc phiên 49 + 50 → task) · ngân sách GPT theo QĐ 318 · trỏ TASK v0.2 (T01–T43, FID / EXP đầy đủ, đánh số lại EXP-124…134). Nội dung v1.5 giữ làm chi tiết + lịch sử |
