# TIẾN ĐỘ V1–V19 + RELEASE CHECKLIST — bảng theo dõi chung (dựng lại 2026-11-18, Tin #2413)

> Nguồn: các phần Claude viết vào `docs/records/Andy_Note/GPT.md` ở Tin #2404 / #2405 / #2407 / #2409. GPT.md đã được thay bằng tư vấn GPT (Tin #2413) và phần này chưa commit, nên Claude dựng lại nguyên nội dung các bảng từ những lần sửa trong phiên 63. **Bảng theo dõi duy nhất từ nay:** V nào đổi trạng thái thì sửa đúng dòng của V đó, cùng lượt.
> Mức bằng chứng: CODE · UNIT · REAL (dữ liệu thật) · HUMAN (người xác nhận) · INDEP (đánh giá độc lập) · APPROVED. Phạm vi QĐ 374: Hydro / lớp khác = **GĐ 2** (hoãn theo quyết định, không phải chặn).

## A. Bảng V1–V19
| V | Nội dung (RPT-046) | Stage | T · EXP · QĐ · code | Đầu ra thực tế | Tiêu chí → kết quả | Trạng thái |
|---|---|---|---|---|---|---|
| V1 | Cây lớp + ánh xạ nguồn | chuẩn bị | ALN-300 · QĐ 287 / 289 · LineVue v1 = QĐ 376 | taxonomy v1.1 · lớp LineVue v1 = LONG_SCRATCH · ABRASION · DEPOSIT · **WELDED_STRAND** (QĐ 408, gọi tên luật + người, chưa train) + OTHER | 0 ca mơ hồ | **DONE** |
| V2 | REF-018 V3 sổ đặc tính | chuẩn bị | ALN-301 · QĐ 292 · `ref018_v3.py` · DT00b | Excel V3 · **77** `feature_id` (+ F029–F032 băng keo, phiên 71) | đủ trường; còn 4 chỗ CŨ / V2 ngoài chuỗi | **DONE** (nợ L1 / L2) |
| V3 | Kiểm kê + chia theo video | chuẩn bị | ALN-302 · T44 · QĐ 295 / 327 / 328 / 330 | manifest 2.241 ảnh · bảng chia V3.1 | không video giao nhau; không còn tập độc lập sạch | **DONE** |
| V4 | Annotation Spec + đồng thuận | Stage 0 | T01 · T02 · EXP-113 v1.3 · QĐ 372 | spec v0.2 khoá tạm · trang chấm B10 | kappa / IoU người–người: UNKNOWN (chưa đo) | **PARTIAL** |
| V5 | Kho mẫu người xác nhận | Stage 0 → 1 | T08 · kho Stage 1 (QĐ 383) | X141 138 box HUMAN nhưng CHẶN TRAIN · kho Stage 1: **OP04 đã chấm 18/11** (20 ảnh good · 54,7 s / ảnh · tên lớp 90 % · máy tự quyết 64 %) + X141 / X113 (đã dùng train thử QĐ 385 / 386) — **chấm TRƯỚC bộ chuẩn QĐ 410** · Y143 / OP02 / OP03 (trang theo chuẩn mới 21/11) · OP04M chưa chấm | 30–50 positive / lớp / cáp → chưa | **IN PROGRESS** |
| V6 | Ngưỡng nhìn thấy | Stage 0 → IMPROVE | T09 · EXP-140 · QĐ 368 / 372 / 379 / 380 · `vung_ba` | ngưỡng good / anomaly theo lớp · 3 vùng TẠM · khung theo cáp (chưa số) · **ngưỡng theo lớp `defect_spec` v0.22 (QĐ 396–409, TẠM / MEASURED — chỉ cờ / điền sẵn) · tổng kết [RPT-058](../records/reports/ALN-RPT-058_20261121_TONG_KET_THU_NGHIEM_TECHNICAL_SPEC/README.md)** | cờ 1 ngưỡng cạnh KHÔNG ĐẠT · AUC ảnh 0,50 / 0,47 / 0,73 | **PARTIAL** |
| V7 | Feature Dictionary + ổn định đo | Stage 0 | T04 / T05 · EXP-110 chưa chạy | từ điển v0.1 · đo 6.852 vết | độ ổn định phép đo: chưa đo | **PARTIAL** |
| V8 | Đặc tính chung / riêng nguồn | GĐ 2 | T10 · EXP-111 | — | — | NOT STARTED → GĐ 2 |
| V9 | Ranh giới lớp | Stage 0 | T50 ✅ · T51 ▶ · EXP-137 / 138 | lớp v1 · định nghĩa LineVue chờ Andy (ALN-357) · **phiên 71: 17 chỉ tiêu trên box GPT + RF đúng 23 / 34 vết (deposit 7 / 8) · tầng 2 luật: băng đen / chảy đỏ 5 / 5 · WELDED 3 / 4 (QĐ 406–409)** | gọi lớp 0,69 · Andy chấp nhận tên 72–75 % | **PARTIAL** |
| V10 | Audit Hydro | GĐ 2 | T13 · T47 | T47 bước Hydro | — | SUPERSEDED → GĐ 2 |
| V11 | RF vùng dày | Stage 1 → 2 | T15 · EXP-128 | — | — | NOT STARTED |
| V12 | VLM cục bộ | — | T14 ⏸ · QĐ 318 / 347 / 349 | gateway VLM · máy DINOv2 thắng GPT | — | SUPERSEDED |
| V13 | Log công người | Stage 1 | T16 · `active_seconds` · `stage1_xu_ly_lo` | log giây; Stage 0 lô 1 47 s / ảnh · X141 127 s (không sạch) | đối chiếu log ↔ thao tác ≥ 30 ảnh: chưa | **IN PROGRESS** |
| V14 | A/B giảm công | Stage 1 | T20 · EXP-112 · ALN-358 | — | phương pháp chờ Andy; không tự mở EXP-112 | NOT STARTED |
| V15 | Khách / cáp mới | GĐ 5 | T24 · EXP-130 | — | — | NOT STARTED |
| V16 | Hydro vào detector | GĐ 2 | T25 · EXP-131 | — | — | NOT STARTED → GĐ 2 |
| V17 | Nhãn chuẩn + train RF | Stage 1 → 2 | T21 · T22 · T23 · ALN-359 · `stage1_xu_ly_lo` · `stage2_train` | (a) pipeline nhãn + (b) đường train: CODE · UNIT · **REAL đầu-cuối trên nhãn Andy X141** (scratchpad, X141 CHẶN TRAIN): 13 ảnh đủ · 73 box dương · 36 ô COCO · nháp B P 0,80 / R 0,97 @0,3 (**R vòng tròn**: 71 / 73 GT từ p23; GT độc lập 0 / 2) · (c) nhãn hợp lệ: **OP04 + X141 + X113 lô 1 / 2 = 168 vết người / 34 ảnh (train 136 + valid 32; "247" trước đây là số box đếm theo ô cắt, có trùng)** (QĐ 386) · (d) **RF-DETR train thử 2 lần** (QĐ 385 / 386, 18/11): GE20 vẽ mù top-7 R@0,3 0,46 → 0,49 · R@0,5 0,14 → 0,22 · điểm ≥ 0,3 R 0,24 → 0,60; tập đánh giá theo video (11 ảnh, GT từ p23): R@0,3 0,44 → 0,54, P 0,68 → 0,41 · luật chọn checkpoint = model cuối (`best_ema` kẹt epoch 0) | `san_sang_train` = false · model chưa thay p23 (Andy quyết) | **IN PROGRESS** (a–d · REAL, chưa INDEP) |
| V18 | Lớp khác | GĐ 2 | T26 | — | — | NOT STARTED → GĐ 2 |
| V19 | Nghiệm thu cuối | RELEASE | T27 · T35 ⏹ · T36 · T37 · T45 | `cong_gt.py` (code) · kênh GT vẽ mù OP04M (CODE · UNIT · trang REAL 0 lỗi; chưa nhãn) | Gold v2 video mới: chưa có | **BLOCKED** (T45) |

**Đếm:** DONE 3 · PARTIAL 4 · IN PROGRESS 3 · BLOCKED 1 · NOT STARTED 3 · SUPERSEDED / GĐ 2: 5. **Tiến độ theo đầu ra: 1 / 4 cổng lớn** (Stage 0 ✅ · Stage 1 ≥ 3 lô có nhãn 0 / 3 · Stage 2 train 0 · nghiệm thu Gold v2 0, BLOCKED T45).

## A2. Theo dõi tiếp
| V | Còn thiếu | Việc tiếp | Ai | Điều kiện | Andy quyết? |
|---|---|---|---|---|---|
| V4 | kappa / IoU người–người | đo khi có lô chấm lặp | Claude | ≥ 1 lô chấm | không |
| V5 | nhãn Stage 1 được train = 0 | xử lý lô khi có tệp chấm | Andy chấm → Claude | tệp chấm | có (chấm) |
| V6 | ngưỡng theo cáp đã xác nhận: 0 cáp | `stage1_xu_ly_lo.py --tong --ap` | Claude (áp + báo) | ≥ 20 box / cáp | không |
| V7 | độ ổn định phép đo | đo lặp trên số đã lưu (0 USD) | Claude | — | không |
| V9 | định nghĩa lớp chưa duyệt | ALN-357 | Andy | — | **có** |
| V13 | đối chiếu log ↔ thao tác | từ log lô Stage 1 | Claude | ≥ 30 ảnh | không |
| V14 | phương pháp | ALN-358 | Andy | — | **có** |
| V17 | nhãn hợp lệ · train · GT độc lập | chờ nhãn; train khi đủ + Andy duyệt | Claude chuẩn bị · Andy quyết | `san_sang_train` | **có** |
| V19 | Gold v2 · tập đo công · vẽ mù | Andy vẽ OP04M (~10 phút) · T45 | Andy / khách · Claude | video mới | có |

## B. RELEASE CHECKLIST — mức DEV · TECH · OPS · ACC · APPR · REL (hệ thống: **chưa tới TECH**)
| # | Tiêu chí | Mức | Còn thiếu |
|---|---|---|---|
| 1 | Code quality | DEV | review độc lập · type check |
| 2 | Regression tests | DEV | — (1584 xanh cuối phiên 63) |
| 3 | Integration tests | DEV | — |
| 4 | End-to-end | TECH một phần (X141) | E2E trên lô Stage 1 thật · `du_doan` / `train` chưa chạy |
| 5 | Dataset provenance | DEV | chưa có dataset thật |
| 6 | Model provenance | — | chưa có model mới (p23 = `runs/ALN-EXP-027/models/p23_hydro1_s0`) |
| 7 | Configuration | DEV | khoá sha cấu hình nháp B ở gói phát hành |
| 8 | Installation | — | hướng dẫn cài + requirements khoá phiên bản |
| 9 | Dependency | — | liệt kê + khoá phiên bản (rfdetr · torch · playwright · PIL · yaml) |
| 10 | Hardware | DEV | đo lại khi train thật (RTX 2060 6 GB) |
| 11 | Logging | DEV | log train / suy luận |
| 12 | Error handling | DEV | — (train từ chối khi chưa đủ / chưa duyệt · leak guard) |
| 13 | Recovery | DEV | chưa thử gián đoạn thật |
| 14 | Performance | — | đo công chấm trên lô Stage 1 |
| 15 | Documentation | DEV | hướng dẫn vận hành tiếng Anh (T38) |
| 16 | Security / data | DEV | — |
| 17 | Known limitations | DEV | GT vòng tròn p23 · video model đã thấy · kho anomaly cạn · ⧉ trùng 21 % |
| 18 | Rollback | — | quy trình rollback thành văn |
| 19 | Versioning | DEV | tag phát hành |
| 20 | Acceptance criteria | ACC chưa mở | Gold v2 (T45) · ≥ 3 lô ổn định · RPT nghiệm thu · Andy duyệt |
