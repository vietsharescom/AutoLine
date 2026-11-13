# ALN-EXP-109 — Sửa luật gộp vết dài (QĐ 164) để nó không nuốt box đúng vết — trên nháp Hạng 1 và lớp xếp hạng A
ID: ALN-EXP-109 | Version: v1.0 | Status: DONE — APPROVED QĐ 274 (Andy "ok", Tin #1328); kết quả §5 / §7 | Date: 2026-11-13
Truy vết: SRS-S1-004 · QĐ 107 / 109 / 133 / 161 / 164 / 201 / 227 / 268 · [EXP-044](../ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) (gốc luật) · [EXP-064](../ALN-EXP-064_20261109_QUY_UOC_CO_BOX/README.md) (vỡ mảnh) · [EXP-102](../ALN-EXP-102_20261113_TRUY_VET_MAT_VET_B3/README.md) · [EXP-104](../ALN-EXP-104_20261113_SUA_TOP7_GATE_HANG1/README.md) · [EXP-106](../ALN-EXP-106_20261113_RF_DAC_TRUNG_BANG_DINO_XEP_HANG/README.md) · [EXP-108](../ALN-EXP-108_20261113_LOP_XEP_HANG_BOX_RF/README.md)
Owner: Andy Phan | Author: Claude | Backlog: ALN-296 | Yêu cầu: Andy Tin #1327 "viết README EXP sửa luật gộp vết dài. Điều kiện nghiệm thu là gì"
Loại: **đo / chọn tham số** — không train RF, không GPT, CPU máy Andy, 0 USD · bước pipeline 8 (Gate 2 → Stage 1)

## 1. Mục tiêu
**Luật hiện hành (QĐ 164, `be_rong_soi.gop_vet_dai`):** hai box được gộp thành box bao khi chồng ngang ≥ 50 % box hẹp **và** khe dọc trục cáp ≤ 0,5 sợi (khe âm = chồng nhau cũng tính); **lặp tới khi ổn định**. Mục đích gốc: nối các mảnh của một vết dài (EXP-064: 62 % số vết Q4 "đúng chỗ, sai hình" là do vỡ mảnh).
**Vấn đề đã đo:**
| Nguồn | Gộp dài gây ra |
|---|---|
| EXP-102 | mất đầu tiên 10–14 % số vết mất (box đúng vết bị gộp thành box to, IoU < 0,3) |
| EXP-104 | nới top-k → **nối chuỗi**: không giới hạn box thì ~140 box / ảnh thành 1–2 box cao ~900 px, R 0,05 |
| EXP-106 | xếp hạng A chọn 7 box tốt hơn RF (precision@7 0,37 → 0,42) nhưng gộp dài gộp chúng → R pilot 0,42 → 0,29; **tắt gộp** thì A R 0,47 |
**Câu hỏi:** có biến thể luật gộp nào **giữ được lợi ích nối mảnh vết dài** mà **không nuốt box đúng vết** — để Hạng 1 và / hoặc lớp xếp hạng A lấy lại vết mà không tăng công người?

## 2. Dữ liệu
Như EXP-102 / 106: **pilot** 23 ảnh / 76 vết / 15 video (RF out-of-fold 2 seed) — **chọn** (bỏ-1-video) · **Q4** 30 ảnh / 55 vết / 10 video (3 seed) — **chỉ chẩn đoán, 1 lần**. Điểm xếp hạng A: học lại theo `xh106` (logistic nhóm A, bỏ-1-video; cache đặc trưng B / C của EXP-106 không dùng). Bảng sợi EXP-044 (khoá sha như `stage1_nhap.yaml`).
⛔ Không E3 (W4) · không nhãn LineVue v1.5 (QĐ 92) · gold không train.

## 3. Cách làm
### 3.1 Biến thể luật gộp (khoá trước)
| Mã | Luật | Ý |
|---|---|---|
| V0 | hiện hành (QĐ 164) | đường cơ sở |
| V1 | tắt gộp | trần R / sàn công (EXP-106 chẩn đoán) |
| V2a / V2b | như V0 nhưng **dừng** nếu box gộp dài > **10 / 20 sợi** | chặn nối chuỗi |
| V3a / V3b | như V0 nhưng box gộp chứa tối đa **2 / 3 box con** | chặn nối chuỗi |
| V4 | chỉ gộp **box mảnh cùng đường**: cả hai rộng ≤ 1 sợi **và** lệch tâm ngang ≤ 0,5 sợi **và** khe dọc 0 … 0,5 sợi (**không** gộp box chồng / lồng nhau) | đúng ý "nối mảnh vết mảnh" |
| V5 | như V0 nhưng **một lượt** (không lặp) | chặn nối chuỗi đơn giản nhất |
| V6 | V4 + giới hạn 20 sợi | kết hợp |
= **8 biến thể**. Ngưỡng 10 / 20 sợi · 2 / 3 box · 1 / 0,5 sợi do Claude đặt (vết LineVue dài nhất pilot ≈ 10–15 sợi — EXP-102 §7.3).

### 3.2 Ghép với chuỗi
Mỗi biến thể × **bộ xếp hạng** {X0 = điểm RF (Hạng 1), A = logistic EXP-106 nhóm A} × **giới hạn box** k {7, 10} · gate 0,3 · NMS IoU 0,5 · dải cáp 8 px → **8 × 2 × 2 = 32 cấu hình**; (V0, X0, 7) = Hạng 1 (phải khớp R 0,421 · thao tác 3,39).

### 3.3 Chọn + chấm
Chọn **bỏ-1-video lồng nhau** trên pilot (luật EXP-104: thao tác / ảnh thấp nhất trong cấu hình có R ≥ Hạng 1; ± 0,05 → R cao hơn) → số pilot ngoài mẫu; Q4 chấm 1 lần cấu hình chọn trên cả pilot. Chấm `cham` EXP-082: IoU 0,3 chính + 0,5 · P · R · F1 · thao tác / ảnh (kéo + xoá + vẽ thêm) · box / ảnh. Báo thêm theo **cỡ vết** (dài < 3 · 3–10 · ≥ 10 sợi) và **số box con / box gộp**.

## 4. Điều kiện nghiệm thu (khoá trước — Claude đặt, Andy duyệt)
So **Hạng 1 hiện hành** (V0, X0, k 7), **pilot ngoài mẫu**, IoU 0,3:
| Kết luận | Điều kiện — **phải đủ cả 4** cho ĐẠT |
|---|---|
| **ĐẠT** | (1) **R tăng ≥ 0,05** · (2) **thao tác / ảnh tăng ≤ 0,1** · (3) **vết dài ≥ 3 sợi không mất thêm**: R nhóm vết dài ≥ 3 sợi không thấp hơn V0 quá 0,02 (giữ mục đích gốc QĐ 164) · (4) **Q4 cùng hướng**: R không giảm, thao tác ≤ +0,2 |
| **MỘT PHẦN** | (1) đạt nhưng thao tác tăng 0,1 … 0,8 / ảnh, **hoặc** (1)(2) đạt nhưng (3) hoặc (4) hỏng — Andy chọn có đổi hay không |
| **KHÔNG ĐẠT** | không cấu hình nào đạt (1) với thao tác ≤ +0,8 → giữ QĐ 164 |
Kiểm an toàn (bắt buộc, không phải tiêu chí): box cuối dài > 20 sợi ≤ 2 % số box (không còn nối chuỗi) · mọi box gộp truy được box con.
**ĐẠT → đề xuất QĐ sửa QĐ 164** (luật gộp mới vào `be_rong_soi` + `stage1_nhap.yaml` sha mới + bộ FINAL) và, nếu cấu hình chọn dùng A, đề xuất thêm lớp xếp hạng vào `stage1_lo`. **Không tự đổi.**

## 5. Kết luận
**KHÔNG ĐẠT** (§4): nghiệm thu (1) R +0,05 ✗ · (2) thao tác ≤ +0,1 ✗ · (3) vết dài không mất ✓ · (4) Q4 cùng hướng ✓ · an toàn (box > 20 sợi ≤ 2 %) ✓. Pilot ngoài mẫu: cấu hình chọn R 0,408 · thao tác 3,70 so Hạng 1 0,421 · 3,39 (13 / 15 lượt chọn lại V0 RF k 7). Giữ QĐ 164.

- **Không có "bữa trưa miễn phí":** mọi biến thể nằm trên cùng một đường đổi R lấy công — gộp ít hơn → nhiều box hơn → R tăng **và** thao tác tăng (vd V1 tắt gộp: R 0,42 → 0,49 nhưng thao tác 3,39 → 4,39; V2a k 10: R 0,47 · thao tác 3,72).
- **Luật gộp cũ thật ra đang làm việc "bỏ box trùng / lồng nhau", không phải "nối mảnh vết dài":** R vết dài ≥ 3 sợi thấp nhất ở V0 (0,39; tắt gộp 0,43; V4 0,43). Bỏ gộp → thêm box trùng → người phải xoá thêm.
- Ở k ≤ 10 **không có nối chuỗi** (box > 20 sợi 0 % ở pilot) — nối chuỗi EXP-104 chỉ xảy ra khi bỏ giới hạn box.
- Q4 (chẩn đoán) lạc quan hơn: một số cấu hình xếp hạng A (V3b k 7: R 0,430 · thao tác 2,29; V2a k 7: 0,424 · 2,34) tốt hơn Hạng 1 cả 2 mặt — nhưng pilot (bộ quyết định) không xác nhận.

## 5b. Đầu ra
`ket_qua.json` (32 cấu hình × seed × bộ · lượt bỏ-1-video · theo cỡ vết · box con) · `RUN_INFO.json` · Hình: R ↔ thao tác 32 cấu hình (pilot ngoài mẫu + Q4) · R theo cỡ vết V0 ↔ chọn · phân bố dài box cuối · 4 ảnh mẫu trước / sau.

## 5c. Test trước khi chạy
`tests/test_exp109.py` (ảnh tổng hợp): V0 = `be_rong_soi.gop_vet_dai` · V2 không tạo box dài > giới hạn · V3 không quá n box con · V4 không gộp box lồng nhau / lệch tâm > 0,5 sợi nhưng nối 2 mảnh mảnh cùng đường khe 0,3 sợi · V5 chỉ một lượt · (V0, X0, 7) = Hạng 1 vận hành · chạy lại cùng kết quả.

## 6. Đánh giá, bài học
- Chuỗi EXP-104 → 108 → 106 → 109 cùng kết luận: với RF p23 + nhãn pilot hiện có, **mọi cách chỉnh hậu xử lý chỉ di chuyển trên đường đổi R ↔ công**; Hạng 1 nằm gần điểm "ít công nhất". Muốn vượt cần **thông tin mới** (bộ lọc rác học từ nhãn rác thật — W3 / W9) hoặc **biết giá thật của từng thao tác** (W2: vẽ 1 box tốn gấp mấy lần xoá) để chọn điểm trên đường đó.
- Luật QĐ 164 nên **đổi tên / mô tả** thành "bỏ box trùng dọc trục" (đúng việc nó làm); mục đích "nối mảnh vết dài" chưa đạt — vỡ mảnh (EXP-064) vẫn là bài toán mở.
- Pilot ↔ Q4 lại lệch hướng (như EXP-106) → pilot 15 video quá nhỏ để chọn tinh; cần lô Stage 1 mới (EXP-107) hoặc E3 (W4) để quyết.
- Số `thao_tac_w_anh` của dòng ngoài mẫu trong `ket_qua.json` sai mẫu số (lỗi tổng hợp, không dùng); số trọng số đúng ở các dòng trong mẫu / Q4.

## 6a. Rủi ro đã biết
- Pilot nhỏ (76 vết / 15 video); pilot ↔ Q4 đã ngược hướng ở EXP-106 → tiêu chí (4) bắt buộc.
- Đáp án thiếu vết (≈ 22 % "rác" có thể là vết thật chưa vẽ) → thao tác bị đếm dư.
- Vết dài ≥ 10 sợi ít (pilot ~6, Q4 ~13) → tiêu chí (3) dùng nhóm ≥ 3 sợi.
- 32 cấu hình → chọn lạc quan; bỏ-1-video lồng nhau giảm rủi ro.

## 6b. Nguồn lực
CPU ~20–40 phút · 0 USD · không cần người · ~1 phiên Claude.

## 7. Kết quả (V2 — `runs/ALN-EXP-109/run-20261113t213408z-08fac0`, RUN_INFO COMPLETED)
Kiểm: 6 test §5c xanh · (V0, RF, 7) khớp EXP-092 (R 0,4211 · thao tác 3,391).

![kết quả](figs/ket_qua.png)
*Cách đọc: trái / giữa — mỗi điểm 1 cấu hình (màu = biến thể gộp, tròn = RF, tam giác = xếp hạng A, to = k 7, viền đen = Hạng 1); ĐẠT phải ở góc trên-trái 2 vạch xám — trống ở pilot. Phải — R vết dài ≥ 3 sợi: luật gộp cũ V0 thấp nhất. (V2b ≡ V0 và V6 ≡ V4 ở k ≤ 10 vì không box nào chạm giới hạn 20 sợi.)*

| Cấu hình (gate 0,3) | R pilot | P pilot | Thao tác pilot | Box / ảnh | R vết dài ≥ 3 sợi | R Q4 | Thao tác Q4 |
|---|---|---|---|---|---|---|---|
| **V0 · RF · k 7 = Hạng 1** | 0,421 | 0,438 | 3,39 | 3,28 | 0,39 | 0,376 | 2,59 |
| V1 tắt gộp · RF · k 7 | 0,493 | 0,346 | 4,39 | 4,83 | 0,43 | 0,430 | 3,46 |
| V2a ≤ 10 sợi · RF · k 7 | 0,428 | 0,414 | 3,54 | 3,52 | 0,41 | 0,406 | 2,62 |
| V2a ≤ 10 sợi · RF · k 10 | 0,467 | 0,403 | 3,72 | 3,96 | 0,46 | 0,485 | 2,92 |
| V3b ≤ 3 box con · RF · k 7 | 0,428 | 0,409 | 3,61 | 3,57 | 0,39 | 0,388 | 2,69 |
| V4 mảnh cùng đường · RF · k 7 | 0,480 | 0,341 | 4,39 | 4,76 | 0,43 | 0,430 | 3,40 |
| V5 một lượt · RF · k 10 | 0,520 | 0,351 | 4,46 | 5,02 | 0,48 | 0,485 | 3,46 |
| V3b · xếp hạng A · k 7 | 0,349 | 0,424 | 3,50 | 2,76 | 0,50 | 0,430 | 2,29 |
| **Ngoài mẫu (bỏ-1-video, chọn)** | **0,408** | 0,392 | **3,70** | 3,54 | 0,375 | — | — |

Tệp: `ket_qua.json` (32 cấu hình × pilot / Q4 · lượt · theo cỡ vết) · `gd109.py` · `ve.py`.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-13 | DONE — KHÔNG ĐẠT; gộp cũ = bỏ trùng, không giúp vết dài; mọi biến thể trên cùng đường đổi R ↔ công |
| v0.1 | 2026-11-13 | DRAFT (Andy Tin #1327); APPROVED QĐ 274 |
