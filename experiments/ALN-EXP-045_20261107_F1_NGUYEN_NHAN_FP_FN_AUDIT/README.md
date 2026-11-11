# ALN-EXP-045 — F1 + FN audit: box máy sai vì đâu, vết máy bỏ sót là gì
ID: ALN-EXP-045 | Version: v1.0 | Status: DONE (lượt chính — kết luận GT AUDIT REQUIRED; T5 gán lặp bổ sung v1.1 sau 10/11) | Date: 2026-11-08
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 119 · QĐ 161 · QĐ 164 · **QĐ 165** ([RPT-032](../../docs/records/reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) §3A giai đoạn 1) · **QĐ 168** (phương án [ALN-CONS-055](../../docs/records/consultations/ALN-CONS-055_20261107_CONSULTATION_REPORT_TONG_HOP_EXP045_F1_AUDIT.md) §4) · protocol [ALN-REF-016](../../docs/records/references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) v1.0 (QĐ 167) | Bước pipeline: 8 (Good enough? — chẩn đoán nháp)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-045 -- python experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/f1.py --buoc <gom|trang|tong_hop|lap>` | Phần nặng: `runs/ALN-EXP-045/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG — không train | Chỉ số chính theo E10 (§13.1): không đo P / R model; đo **tỉ lệ nguyên nhân** + **tỉ lệ "vết thật chưa vẽ"** (số đếm gốc + tỉ lệ)
Stage: 0
Backlog: **ALN-203** · 0 USD · không GPU · Andy gán lượt 1 ~70–105 phút (ước V3, 30–45 giây / ô — đo thật bằng trang gán)

## 1. Mục tiêu
Trả lời 4 câu trước khi đầu tư train lại / verifier (CONS-054 §4 · CONS-055):
1. **Box máy bị "xoá" là gì?** — tách 3 khối: **rác thật** (không có vết, N01–N10) · **lỗi hình học** (vết thật nhưng box lệch / trùng / phủ nhiều vết / mảnh vỡ) · **thước thiếu** (vết thật, thước chưa vẽ).
2. **Rác loại nào lớn nhất** (Pareto theo box · ảnh · video · cáp A / B / C) → chọn loại âm khó cho F2.
3. **Vết máy bỏ sót (FN) thuộc nhóm nào** — khó nhận diện (mờ / mảnh / nhỏ) · khó định vị (máy có box gần, IoU < 0,3) · lỗi quy ước GT.
4. **[MỚI v0.2]** Có vết thật mà **cả người lẫn máy đều bỏ sót** không (nhóm G)?

Căn cứ phải làm: L01 người duyệt thật chỉ xoá **10 / 69 box (14 %)** (dirt 8 · background 1 · texture 1, `runs/STAGE1/lo_L01/mau_am.json`), trong khi thước Q4 tính **~72 %** box là "xoá" (EXP-044: 3,84 / 5,33 box / ảnh). Chưa biết chênh vì rác thật, box lệch (IoU 0,3 tính 1 FP + 1 FN), thước thiếu vết, hay người duyệt có nháp thiên "giữ".

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
### 2.1 Mẫu — 2 loại đơn vị, không chung mẫu số
- **BOX** = 1 box máy hoặc 1 box người. **PATCH** = 1 vùng dải cáp chọn không dựa trên box nào.
- Chọn **theo video + nhóm** (seed 0), không lấy ô đầu; ghi số ô · ảnh · video từng nhóm. Đếm thật khi `gom` (số dưới là ước V3).

| Nhóm | Đơn vị | Nguồn | Có sẵn (ước) | **Lượt 1** | Dùng |
|---|---|---|---|---|---|
| A — box máy không ghép nhãn pilot | BOX | EXP-032 `audit.json` (Claude gán mắt — **không hiện**, Andy gán lại từ đầu) | 71 | 40–50 | chẩn đoán + ứng viên âm khó F2 (nếu qua `leak_guard`) |
| B — box Andy xoá ở L01 | BOX | `runs/STAGE1/lo_L01/mau_am.json` (lý do cũ **không hiện**) | 10 | 10 | kiểm **hành vi người duyệt** (T2c) — không gộp trọng số với C |
| C — box máy "xoá" Q4 | BOX | dự đoán đã lưu EXP-044 (0,5 sợi, seed 0) | ~115 | 30–40 | **chỉ phân tích** |
| D — box máy "xoá" E3 | BOX | EXP-033 (59 box) | ~59 | — (lượt 2) | chỉ phân tích |
| E — FN: box người không ghép @ 0,3 | BOX | Q4 + E3 + L01 `vet_sot.json` | ~40–60 | 20–30 | FN audit |
| F+ — đối chứng dương | BOX | box máy đã ghép TP (pilot + L01) | ~30 | 15 | T2a |
| F− — đối chứng âm | PATCH | ô dải cáp không box người / máy | ~20 | 10 | T2b |
| G — rà ngẫu nhiên dải cáp | PATCH | ô dải cáp ngẫu nhiên (đủ cáp A / B / C, nhiều video) | — | 10–15 | câu 4 |
Lượt 1 ~140 ô (BOX A + B + C ≥ 80). **Lượt 2** (sau khi đọc lượt 1): D + mở A / C tới toàn bộ nếu T3 / T4 lưng chừng hoặc lệch giữa nguồn.

**Lưu (ẩn với người gán):** video · ảnh · toạ độ · điểm tin · nguồn / nhánh · trước / sau hậu xử lý · ID box GT + box máy gần nhất · IoU · khoảng cách tâm.

### 2.2 Phân loại 2 tầng + trang gán 2 lượt (mù nguồn, xáo seed 0)
**Lượt 1 — không box.** Crop quanh vị trí (lề 1 sợi, phóng to về ảnh gốc được) + ảnh dải cáp đủ độ phân giải; ô BOX và PATCH trộn lẫn (giảm gợi ý "giữa crop có gì"). Không hiện box đỏ · GT · nguồn · điểm tin · nhãn Claude.
- **Tầng 1:** `co_vet` · `khong_vet` · `bat_dinh`.
- Khi `khong_vet`: N01 bụi / bẩn · N02 bóng / phản sáng · N03 khe sợi · N04 kết cấu · N05 bu-lông / kẹp / phụ kiện · N09 ngoài dải cáp · N10 khác.
- Ô PATCH: Andy đánh dấu vết thật thấy được (nếu có).

**Lượt 2 — hiện box máy + box GT** (tầng 1 đã khoá, không sửa được). Chỉ cho ô BOX `co_vet`:
- **Tầng 2 (thứ tự quyết):** có box GT đại diện cùng vết? **không** → `vet_chua_ve`; **có** → xét `trung` (ghi `duplicate_of`) · `phu_nhieu` (ghi ID các GT bị phủ) · `manh_vo` (1 vết bị cắt nhiều box) · `vet_lech` (sai vị trí / cỡ) · `vet_dung`. Nhiều lỗi → **1 nhãn chính + cờ phụ**.
- **Ô FN (nhóm E):** `vet_mo` · `vet_manh_nho` (khó nhận diện) · `may_lech` · `bi_gop` (khó định vị — ghi ID box máy) · `khong_phai_vet` (lỗi quy ước GT) · `bat_dinh`. Claude điền sẵn gợi ý hình học; Andy sửa.
- Ô PATCH: đối chiếu vết Andy đánh dấu với GT + máy → có GT có máy · có GT không máy · không GT có máy · **không GT không máy** (cả hai bỏ sót) · `bat_dinh`.
- Phím tắt + ghi giờ mỗi ô + lưu CSV như `danh_dau.html` (RPT-030), nạp lại được.

### 2.3 Tiêu chí (ghi trước)
| ID | Tiêu chí | Ngưỡng | Đơn vị |
|---|---|---|---|
| T1 | Đủ mẫu (chẩn đoán **sơ bộ**, không suy rộng toàn LineVue) | ≥ 80 BOX thuộc A + B + C; có số ô / ảnh / video từng nhóm | BOX |
| T2a | Đối chứng dương | ≥ 80 % F+ là `co_vet` | BOX F+ |
| T2b | Đối chứng âm | ≥ 80 % F− là `khong_vet` | PATCH F− |
| T2c | Thiên "giữ" của duyệt L01 | báo tỉ lệ B nay gán `co_vet`; ≥ 30 % → số 14 % L01 ghi "không tin được" | BOX B |
| T3 | **Cổng thước** | `vet_chua_ve` báo **riêng A / B / C** + gộp; gộp ≥ **25 %** hoặc tập trung 1 nguồn / video → **GT AUDIT REQUIRED** → mở M1a (ALN-197) trước F2. Là tín hiệu mở điều tra, không phải "precision thấp đúng bằng tỉ lệ đó" | BOX |
| T4 | Pareto rác | theo box · ảnh · video · cáp A / B / C; nguyên nhân lớn nhất ≥ 40 % `khong_vet` → F2 ưu tiên âm khó loại đó (luật ưu tiên, không phải ngưỡng thống kê) | BOX `khong_vet` |
| T5 | Nhất quán người | Andy gán lại **mù** 20–30 ô (chọn có chủ đích: `vet_chua_ve` · `vet_lech` · `bat_dinh` · `trung` · `phu_nhieu`) sau **≥ 48 giờ** (luật ALN-206); báo đồng thuận tầng 1 + tầng 2 + danh sách bất đồng | ô |
| T6 | Phủ FN | E có phân loại 3 nhóm + G có ≥ 1 lượt | ô |
| T7 | Không rò | C / D / E **không** vào âm khó F2; A / B qua `leak_guard` (train-eligible) trước khi dùng | — |
Kết luận 3 trạng thái: **ĐẠT** = T1 + T2a + T2b + T5 đạt, T3 < 25 % không tập trung · **GT AUDIT REQUIRED** = T1 + T2a + T2b đạt và T3 kích hoạt · **INCONCLUSIVE** = T1 / T2a / T2b không đạt hoặc T5 đồng thuận tầng 1 < 70 %. T4 / T6 là hướng đi.

**Bảng "kết quả → làm gì" (khoá trước, CONS-055 G16):**
| Kết quả | Ưu tiên |
|---|---|
| `vet_chua_ve` cao | M1a — rà / sửa thước, chấm lại cả đường cơ sở trên thước mới |
| N01 / N02 / N04 cao | âm khó theo nguyên nhân (F2) |
| N03 cao | âm khó khe sợi; xem lại lọc hình học |
| N05 / N09 cao | âm khó phụ kiện; sửa mask dải cáp |
| `vet_lech` cao | hình học · độ phân giải · hậu xử lý |
| `trung` / `manh_vo` cao | khử trùng box · xem lại luật gộp 0,5 sợi |
| `phu_nhieu` cao | tách box · 1 box / 1 vết |
| FN mảnh / nhỏ cao | crop / tile, dữ liệu vết nhỏ |
| FN mờ cao | chất lượng ảnh, tính khả thi |
| FN `may_lech` / `bi_gop` cao | định vị / luật gộp, không vội tăng độ nhạy |
| G "không GT không máy" có | mở rộng G, cảnh báo recall đang bị đo cao giả |
| `bat_dinh` cao | chưa train theo nhãn đó; sửa protocol / ảnh |

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | BOX / PATCH tách; không bỏ box nhỏ |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | ghép 1–1 IoU 0,3 (QĐ 161) để xác định "xoá" / FN; ghép tâm chỉ ghi kèm |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | 0,3 — vết LineVue mảnh (TV rộng ~25 px) |
| Nguồn gốc thước (BH-M4) | thước = nhãn Andy (E3 · Q4 · pilot · L01); nhãn F1 cũng do Andy, mù nguồn, 2 lượt |
| Luật kết luận 3 trạng thái + KTC (BH-M5) | §2.3; KTC 95 % bootstrap theo video; số đếm gốc cạnh tỉ lệ |
| Chọn cấu hình trên tập nào; test đọc mấy lần (BH-M7 / M8) | không chọn cấu hình; E3 / Q4 dùng dự đoán đã lưu, đọc 1 lần cho chẩn đoán |
| Giao nhau train ↔ kiểm theo video + vết (BH-D3 / M9) | không train; C / D / E chặn khỏi âm khó F2 (`leak_guard`) |
| GPU dài (BH-P3) | không GPU |
| Số trích từ EXP khác (BH-R8, E14) | EXP-044 `q4_ket_qua.json` (lượt chính, 0,5 sợi) · EXP-033 (E3 59 box) · EXP-032 `audit.json` · L01 `mau_am.json` |

### 2.4 Trạng thái Q4 / E3 sau audit (CONS-055 G4)
Q4 / E3 vẫn **không train, không chọn ngưỡng**, nhưng sau EXP-045 ghi **"đã mở để audit"** trong `data_sources.yaml`. Sửa thước theo audit → phiên bản thước mới (không sửa đè) + chấm lại đường cơ sở; nghiệm thu cuối vòng 1 dựa tập video mới (ALN-205).

## 3. Cách chạy
1. `--buoc gom`: gom 8 nhóm từ tệp đã lưu (không chạy model), chọn lượt 1 theo video, ghi `runs/ALN-EXP-045/o.json` + sha; đếm thật thay ước §2.1.
2. `--buoc trang`: sinh `trang_f1.html` (lượt 1 không box → lượt 2 box máy + GT; crop JPEG; mù nguồn; xáo seed 0; ghi giờ) → Andy gán → tải `f1_andy_v1_YYYYMMDD.csv`.
3. `--buoc lap` (≥ 48 giờ sau): sinh trang gán lại 20–30 ô (T5).
4. `--buoc tong_hop`: 3 khối · Pareto box / ảnh / video / cáp · `vet_chua_ve` theo nguồn · FN 3 nhóm · G · đồng thuận · KTC → §4 + hình + sổ cái.
Test trước code: `tests/test_f1_audit.py` — html **không** chứa tên tập / nguồn / điểm tin / nhãn Claude EXP-032 / lý do L01; lượt 1 không vẽ box; tầng 1 đã khoá không sửa ở lượt 2; BOX / PATCH tách mẫu số; C / D / E bị chặn khỏi danh sách âm khó.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung (gom toàn kho, gap 30) — **không phải "độc lập theo video"**. Ảnh cùng cụm gold đã loại khỏi train (QĐ 114: P17 / P19 · CA-027); kiểm ở `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + guard `preflight('train', …)`. Ở đây E3 chỉ để chẩn đoán (lượt 2), không train.

**Ghi cách code hiểu luật (không đổi tiêu chí):** T3 "tập trung 1 nguồn" = một nhóm A / B / C có ≥ 10 ô và `vet_chua_ve` ≥ 25 % → tự kích hoạt; "tập trung 1 video" (video ≥ 5 ô, ≥ 50 %) chỉ **in ra để Andy xem**, không tự kích hoạt. Ô C = box "xoá" theo đúng luật `gv.thao_tac` EXP-044 (bất định → bỏ · tâm trên vết chưa ghép → "kéo", không vào C). PATCH = ô vuông 4 sợi, tâm trong mask dải cáp.

## 4. Kết quả
### 4.0 Bước gom + trang (07/11, phiên 28)
- `gom` (run `20261107t234631z-fd8ea2`): có sẵn **A 71 · B 10 · C 122 · D 0 (lượt 2) · E 34 (Q4 32 + L01 2) · F+ 32 · F− 20 · G 25**. Lượt 1 = A 40 · B 10 · C 35 · E 25 · F+ 15 · F− 10 · G 12 = **147 ô** (BOX A + B + C = 85 ≥ 80). Kiểm chéo: Q4 seed 0 còn 23 / 55 vết ghép @ 0,3 (R ≈ 0,42, khớp EXP-044 0,424). T7: 20 / 20 ảnh A / B `train_eligible` (leak_guard). `runs/ALN-EXP-045/o.json` + sha.
- `trang` (run `20261107t234748z-d2196d`): `runs/ALN-EXP-045/trang/trang_f.html` · 588 crop (27 MB) · html kiểm không chứa tên tập / nguồn / video. Bảng mã `bang_ma.json` để riêng.
- **Chờ Andy gán lượt 1** → tải CSV `f1_andy_v1_YYYYMMDD.csv` vào `runs/ALN-EXP-045/`.
### 4.1 Quan sát Andy trong lúc gán lượt 2 (ghi chú, chưa phải kết quả đếm)
Ghi chú Andy dùng để tách khi tổng hợp (Claude đổi thành nhãn khi chạy `tong_hop`):

| Ghi chú | Nghĩa | Ví dụ |
|---|---|---|
| `gt_rong` | thước vẽ **1 box rộng** trùm vùng mờ / nhiều vết; máy vẽ đúng phần vết rõ nhưng IoU < 0,3 → bị tính FN oan. Lỗi quy ước thước, không phải máy sót | F016 · F023 (hình dưới) |
| `gt_gop` | thước gom **2 vết song song** (khác sợi) vào 1 box — trái V1 REF-016 | — |
| `gop_xien` | thước đúng (2 đoạn cùng vết, khe < 0,5 sợi) nhưng máy **không gộp vì vết xiên theo sợi** — luật gộp `be_rong_soi.gop_vet_dai` đòi chồng ngang ≥ 50 % | — |
| `khong_vet N0x` / `bat_dinh N0x` | sửa tầng 1 đã khoá: vùng giữa ô không có vết / không chắc (lượt 1 Andy đã chấm cả vùng cắt — hướng dẫn sai của Claude, sửa giữa chừng) | F013 |

**F023 — 1 box thước chứa ≥ 6 box máy nhỏ** (Andy, 07/11): thước (đỏ) vẽ một box dài trùm cả sợi; máy (xanh dương) vẽ từng vết rõ. Theo định nghĩa REF-016 V1 (1 box = 1 vùng vết liền mạch) và V2 (khe > 0,5 sợi → tách), cách vẽ cũ của thước làm **số FN thay đổi** — chấm bằng thước cũ, máy "sót" vết này dù đã thấy hết.

![F023 — 1 box thước chứa nhiều box máy](figs/F023_gt_rong_1_box_nhieu_vet.png)

**F082 — xước dày đặc: 1 box thước trùm 6 box máy** (Andy, 07/11, chọn làm **hình đại diện**): *"lỗi xước quá nhiều và vẽ box cũng khó. đỏ trùm 6 box ảnh hưởng fn"*. Thước (đỏ, ô FN) vẽ 1 box dài cả sợi; máy vẽ 6 box nhỏ từng vết xước (IoU gần nhất 0,05) → cả vùng bị chấm là 1 FN, đồng thời 6 box máy thành FP. Nhãn: `may_lech` + `gt_rong`. Vùng xước dày đặc là nơi luật V1 / V2 (1 box / vết, tách khe > 0,5 sợi) **khó áp** cho người — đề xuất (chưa QĐ): vùng có ≥ N vết trên cùng sợi → cho phép **1 box vùng** + cờ `vung_day_dac`, chấm theo **độ phủ vùng** (như `mix_chong`), không IoU từng box.

![F082 — xước dày đặc, 1 box thước trùm 6 box máy](figs/F082_xuoc_day_dac_1box_6box.png)

**Box máy lệch — phần giao mới là vết** (Andy, 07/11): phần giao giữa box máy (đỏ) và thước (xanh lá) đúng là vết; ngoài phần giao, **đỏ lệch ra vùng không vết nhiều hơn xanh lá**. IoU = giao / hợp bị phần thừa của cả hai kéo xuống → box bị tính FP dù đã trúng vết. Nhãn: `vet_lech`. Ca này là lý do giữ số kèm "R ghép tâm" (REF-016 §3.4) và cân nhắc thước phụ IoA / phủ vết khi sửa REF-016 v1.1 (phản biện GPT P0.1 — chưa có QĐ).

![Box máy lệch — giao đúng vết, đỏ thừa nhiều hơn](figs/vet_lech_giao_dung_vet.png)

**`den_chua_dinh_nghia` — vết đen: deposit hay bụi?** (Andy, 07/11, "dạng này khá nhiều và khó"): mũi tên 2 = vết đen **rubber deposit**; mũi tên 1 = **bụi đen**. Box máy (đỏ) trùm cả hai; thước (xanh lá) lại vẽ phần bụi. Vết đen **chưa định nghĩa** là mold hay bụi đen (N01); theo Andy, Hydro chỉ quan tâm deposit (mũi tên 2). Nhãn: `vet_lech` + ghi chú `den_chua_dinh_nghia`. Gốc là chuẩn lớp → **ALN-195 (B1)**, không sửa được bằng box.

![Vết đen — deposit (2) và bụi đen (1) trong cùng box máy](figs/den_chua_dinh_nghia_deposit_bui.png)

Thêm ca **vạch đen dọc sợi** (Andy, 07/11): *"vết đen chứ không phải scratch, rất nhiều. có thể ban đầu là vết scratch nhưng theo thời gian bụi mốc bám dần và detect. chưa biết đó là gì"*. Box máy khớp thước (hình học đúng) → `vet_dung` + ghi chú `den_chua_dinh_nghia`. Câu cho Class Card (ALN-195): vạch đen = scratch cũ bám bụi (tính defect) hay chỉ bẩn (cảnh báo, ALN-209)?

![Vạch đen dọc sợi — scratch cũ bám bụi hay bẩn?](figs/vach_den_scratch_bam_bui.png)

**`vet_doc_bien` — vết chạy dọc sát hai biên cáp** (Andy, 07/11): *"dạng này ở linevue rất nhiều, đặc biệt hai biên. vết này chưa nhận định là dơ, deposit hay scratch nhưng có vết chạy dọc và khác bình thường. nếu vẽ theo hết chiều dài thì không đúng. nhưng ngắt ra cũng không được"*. Thước (đỏ) vẽ 1 box dài hết biên; máy không có box chạm (IoU 0). Chưa có **lớp** (ALN-195) lẫn **cách vẽ box** (REF-016) cho dạng này → gán `bat_dinh vet_doc_bien`, không tính P / R. Cần quyết: lớp nào (hoặc bỏ qua như vùng bất định) + vẽ box thế nào.

![Vết dọc biên cáp — chưa có lớp và cách vẽ](figs/vet_doc_bien_chua_dinh_nghia.png)

Thêm ca (Andy, 07/11): *"dọc hai biên … thực tế không có defect nhưng do cũ, bị abrasion rất nhẹ, và dọc xuống thì có box xanh là do sáng lên. vậy vẽ phần này định nghĩa thế nào"*. Box máy (đỏ) dài trùm cả dải biên; thước chỉ có 2 box nhỏ ở chỗ sáng lên. Nhãn: `vet_lech` + ghi chú `vet_doc_bien`.
**Định nghĩa Claude đề xuất (chưa QĐ) — "biên cáp lão hoá":** dải dọc biên mòn / xỉn **đều**, không sâu, không cạnh sắc = **tình trạng nền, không vẽ box defect** (máy gặp → cờ cảnh báo, ALN-209). **Chỉ vẽ box** ở điểm **khác hẳn nền**: kim loại lộ sáng rõ, có cạnh / rãnh — box ôm sát điểm đó (như 2 box thước nhỏ). Phân vân → box cam `bat_dinh`. Gộp chung với `abrasion_nhe` vào Class Card abrasion (ALN-195).

![Biên cáp lão hoá — máy trùm cả dải, thước chỉ vẽ chỗ sáng](figs/bien_lao_hoa_may_trum_dai.png)

**`mix_chong` — vết lẫn loại, chồng sát nhau** (Andy, 07/11): *"dạng này cũng rất nhiều linevue và mix, 1 là scratch 2 là crush. box đỏ chỉ cover ít crush trong khi box xanh chia ra làm nhiều box khác nhau. nếu đúng thì có 2 box crush và những box scratch chồng lên nhau. việc này có hướng xử lý gì không"*. Vùng tím = Andy khoanh 2 cụm crush; mũi tên cam = scratch. Nhãn: `manh_vo` + ghi chú `mix_chong`. Hướng (Claude đề xuất, chưa QĐ): **người vẽ** theo QĐ 133 Q3 + V5 (mỗi lớp 1 box, chồng được — như Hydro `da_nhan`, QĐ 72); **máy** chỉ tách đúng khi detector nhiều lớp + loại trùng theo từng lớp (Stage 2, sau ALN-195); **Stage 1 1 lớp** chấm vùng `mix_chong` theo **độ phủ vùng** thay vì IoU từng box. Cần QĐ (REF-016 v1.1) sau khi đếm số ô.

![Vết lẫn crush + scratch chồng nhau](figs/mix_chong_crush_scratch.png)

**`abrasion_nhe` — mòn nhẹ dọc sợi, ranh giới có / không vết** (Andy, 07/11, "dạng này khá nhiều"): *"màu sáng lên của kim loại do abrasion nhẹ dọc theo box đỏ và trong đó có những điểm sáng hơn được box xanh blue máy bắt được. và lý do người không vẽ green là phân vân có defect hay không"*. Thước (đỏ, ô FN) vẽ 1 box dài theo dải mòn; máy chỉ bắt các điểm sáng hơn (IoU 0,09). Nhãn: `may_lech` + ghi chú `abrasion_nhe`.
Hướng (Claude đề xuất, chưa QĐ): trong **Class Card abrasion** (ALN-195; lớp abrasion Andy thêm ở ALN-200) ghi rõ ngưỡng: **mòn nhẹ (kim loại sáng đều, không vết sâu)** → vẽ box **cam `bat_dinh`** (không tính P / R, như REF-016 §3.4); **mòn rõ** → box abrasion 1 vùng liền mạch. Người không phải phân vân "vẽ hay không", máy không bị phạt ở vùng mơ hồ. Số ô `abrasion_nhe` đếm khi tổng hợp → quyết bằng QĐ.

![Mòn nhẹ dọc sợi — thước 1 box dài, máy bắt điểm sáng](figs/abrasion_nhe_doc_soi.png)

**`mold` / đen dọc biên — chấm đen, bụi bẩn đen: không phải defect** (Andy, 07/11): *"vết đen thế này rất nhiều trong linevue. đó là lý do andy lần trước có phân là mold chấm đen. không phải defect"* · *"bụi vết bẩn màu đen dọc hai biên nhiều. không phải là defect. và hiện tượng đen như mold nhiều. và đó là có box … vẽ trùm cho chắc"*. Hai hình:
- Box máy trên chấm đen (mold) → `khong_vet N01 mold`.
- Ô PATCH: thước (xanh lá, 2 cạnh dọc) **vẽ 1 box trùm cả đoạn cáp "cho chắc"** lên vùng bụi đen dọc biên; ô PATCH lấn lên **giá đỡ + vít** (mép mask dải cáp sát giá đỡ) → `co_gt_khong_may` + `khong_vet N01 gt_rong`.

Hướng (Claude đề xuất, chưa QĐ):
1. **Chuẩn lớp (ALN-195):** ghi rõ trong Class Card "không phải lỗi": chấm đen / mold, bụi đen dọc biên — kèm ảnh mẫu; tách khỏi **deposit** (Hydro quan tâm) bằng tiêu chí nhìn được (xem `den_chua_dinh_nghia`).
2. **Luật vẽ (REF-016 v1.1):** không vẽ box "cho chắc" — phân vân → box cam `bat_dinh` (không tính P / R).
3. **Máy:** đưa chấm đen / bụi biên vào **âm khó** — chỉ lấy từ pilot / L01 (A / B), không từ Q4 / E3 (T7, `CHAN_AM`); mép mask dải cáp trừ giá đỡ / kẹp (V7, N05).
4. Đếm số ô `mold` + `N01` khi tổng hợp → nếu là nguyên nhân lớn nhất ≥ 40 % (T4) thì F2 ưu tiên âm khó loại này.

![Box máy trên chấm đen (mold)](figs/mold_cham_den_box_may.png)

![Thước trùm vùng bụi đen dọc biên; ô PATCH lấn giá đỡ](figs/den_bien_mold_gt_trum_gia_do.png)

Andy (07/11) thêm ca **bụi bám dọc sợi** (mũi tên tím): *"không phải lỗi dơ bụi nhưng khi máy detect sẽ nhận dạng. tìm thuật toán loại bỏ phần này ra như mold đen hay bụi bám dọc...chỉ cảnh báo chứ không defect"* → backlog **ALN-209** (lọc "cảnh báo": gắn cờ, không xoá; đề xuất DINOv2 + kNN trên crop box — chờ số đếm EXP-045).

![Bụi bám dọc sợi — máy bắt nhưng không phải defect](figs/bui_bam_doc_soi.png)

Andy (07/11): *"đó là lý do mà đỏ cover 1 đoạn đen. còn nhiều đoạn đen khác (mũi tên tím). có quy ước tách phần này ra để train. không xem nó là defect, có thể là nhóm khác"*. Hiện **chưa có** quy ước. Claude đề xuất (chưa QĐ, ghi vào ALN-209): **lớp riêng `canh_bao` (không phải defect)** — người vẽ box các đoạn đen / bẩn / mold như một lớp; detector học nó **như một lớp** (không phải nền) → máy biết phân biệt với scratch và xuất ra cờ cảnh báo; khi chấm defect, lớp `canh_bao` không tính P / R. Lớp linh động theo QĐ 84.

![Nhiều đoạn đen dọc sợi — đề xuất nhóm cảnh báo riêng](figs/doan_den_nhom_canh_bao.png)

Minh chứng tiếp (Andy, 07/11): *"hai biên có bụi đen mốc"* — box máy nằm trên chuỗi chấm đen sát biên cáp (giáp nền đất) → `khong_vet N01 mold`.

![Biên cáp — chuỗi chấm bụi đen mốc, máy bắt](figs/bien_bui_den_moc_2.png)

**Khác miền Hydro ↔ LineVue** (Andy, 07/11): *"cáp hydro thì giữa strand không thấy đen bụi mốc. nhưng linevue thì nhiều. có thể là cáp trung thế gần dưới đất tán cây … vết này đen bụi bẩn"*. Box máy trên khe đen giữa sợi → `khong_vet N01` (+ N03 nếu là khe). Hệ quả (Claude, giả thuyết — chưa đo): RF-DETR khởi tạo từ Hydro **chưa từng thấy** bụi / mốc đen → hành vi trên LineVue không ổn định (F060: chấm đen điểm 0,031 bị bỏ; ở đây khe đen lại bị bắt). Thêm lý do cho ALN-209: nhóm `canh_bao` phải học **từ ảnh LineVue** (pilot / L01), không có sẵn trong Hydro.

![Khe đen bụi bẩn giữa sợi — LineVue, Hydro không có](figs/khe_den_bui_linevue.png)

**F060 — luật ghép U2 bỏ mất box RF-DETR đúng** (tra theo câu hỏi Andy, 07/11; V0 = đọc `runs/ALN-EXP-032/q4/preds/p23_hydro1_s0.json` ảnh Q10): thước (đỏ) `[953, 171, 29, 145]`. RF-DETR thô **hạng 1 / 130, điểm 0,537, IoU 0,79 với thước** — tức máy đã tìm đúng cả vết. Nhưng đầu ra cuối chỉ còn 3 mảnh nhỏ (IoU gần nhất 0,20) → bị chấm FN. Nghi do luật `gop: u2` (`configs/stage1_nhap.yaml`: G ∪ R, bỏ box lồng IoMin ≥ 0,5, **GPT ưu tiên**) — mảnh GPT nằm trong box RF → box RF bị bỏ. **Chưa kiểm từng bước** (cần chạy lại `gop_u2` trên Q10 in box nào bị loại); nếu đúng thì đây là một nguyên nhân FN kiểu `gop_xien` / `gt_rong` do **luật ghép**, không phải do model. Chấm đen mốc (mũi tên tím, ước vị trí `≈ [969, 341, 23, 23]`): RF-DETR điểm **0,031** (hạng 66) ≪ ngưỡng 0,3 → model chấm thấp (học gián tiếp từ nhãn Hydro / pilot), không phải bị cắt top 7.

**`nho_duoi_nguong` — scratch rất nhỏ: đặt ngưỡng tối thiểu** (Andy, 07/11): *"đây là dạng scratch rất nhỏ. so với hydro thì không có dạng này. nếu mà detect loại này thì nhiều lắm và sẽ có lúc sẽ bỏ. vì tính chất bề mặt dây và reflect nên cần giới hạn mức mà model có thể dễ detect nhất rồi gán threshold. dưới ngưỡng này thì không cho là lỗi"*. Box máy trên vết xước li ti → ghi chú `nho_duoi_nguong` (Andy không vẽ → `vet_chua_ve` chỉ khi Andy cho là phải vẽ).
Đề xuất Claude (chưa QĐ): **ngưỡng tối thiểu = 1 luật của chuẩn lớp (ALN-195) áp cho cả người lẫn máy** — vết có (a) chiều dài < X × bề rộng sợi **hoặc** (b) tương phản với nền < Y → **không phải lỗi** (không vẽ, máy bỏ / cờ cảnh báo). Chọn X, Y bằng số đo: đo trên box người đã vẽ (Hydro + pilot + Q4) phân bố dài / tương phản → đặt ngưỡng tại mức người **luôn** vẽ (vd phân vị 5 %) → kiểm trên ô EXP-045 `nho_duoi_nguong`. Ngưỡng theo sợi (A 69 · B 56 · C 44 px) để không phụ thuộc zoom. Khớp ý Andy "giới hạn mức model dễ detect nhất".

![Scratch rất nhỏ — đề xuất ngưỡng tối thiểu](figs/scratch_rat_nho_nguong.png)

**`chua_co_lop` — kim loại nổi lên chạy dọc biên sợi** (Andy, 07/11): *"vết này lạ và chưa được định nghĩa trong cả hydro. kim loại bị nổi lên chạy dọc theo biên cáp. khá nhiều. nhưng không biết phân vào đâu"*. Thước (đỏ, ô FN) vẽ 1 box; máy bắt 1 mảnh sáng (IoU 0,06). Nhãn: `may_lech` + ghi chú `chua_co_lop`. Lớp gần nhất trong 7 lớp Hydro: có thể **crushed** (dập, biến dạng sợi) hoặc **scrape** (cạo, kim loại bị đẩy lên mép) — chưa đủ căn cứ. Cần mục **"lớp mới / chưa xếp"** trong Class Card (ALN-195); lớp linh động theo QĐ 84. Đếm số ô khi tổng hợp.

![Kim loại nổi dọc biên sợi — chưa có lớp](figs/kim_loai_no_doc_bien.png)

**`cap_oxy_hoa` — đặc trưng loại dây: mờ, rỗ bề mặt như oxy hoá** (Andy, 07/11): *"đặc trưng của loại dây này quan sát hình mờ và rỗ bề mặt giống như oxy hoá và có những rỗ. đỏ cover lỗ rỗ của dây. rất khó quan sát"*. Box máy (đỏ) trên lỗ rỗ; nền cả dây đã rỗ / xỉn → vết khó tách khỏi nền. Ghi chú `cap_oxy_hoa` (+ `bat_dinh` nếu Andy không chắc là lỗi). Hệ quả (Claude, chưa đo): (1) loại dây này nên là **một nhóm riêng khi chấm** (báo P / R tách, như theo cáp A / B / C — REF-016 §3.4) vì nền khác hẳn; (2) Class Card cần câu "rỗ / oxy hoá toàn bề mặt = tình trạng nền hay lỗi (corrosion — lớp `khác` Andy đặt ở ALN-200)?"; (3) ngưỡng tối thiểu (`nho_duoi_nguong`) phải tính **so với nền cục bộ**, không ngưỡng tuyệt đối.

![Dây mờ, rỗ bề mặt như oxy hoá — lỗ rỗ khó quan sát](figs/cap_oxy_hoa_ro_mat.png)

**⚠️ F079 — `welded_doc`: welded chạy dọc dây — "cực quan trọng", khác welded Hydro** (Andy, 07/11): *"vết này là cực quan trọng, nó dạng welded mà đi dọc theo dây từ trên xuống. vết này khác hydro welded"*. Box máy (đỏ) `[956, 2, 39×203]` bắt đúng đoạn trên của vết; thước (xanh lá) là box lớn `[934, 67, 325×744]` (bị cắt — chỉ thấy 2 cạnh) → IoU thấp. Nhãn: `vet_lech` + ghi chú `welded_doc`.
Hệ quả (Claude, chưa đo): (1) **lớp quan trọng nhất cần R cao** — Class Card (ALN-195) cần mục **welded LineVue (dọc dây)** tách / mở rộng định nghĩa welded Hydro, kèm ảnh mẫu; (2) vết dài dọc dây → luật gộp 0,5 sợi + `gop_xien` ảnh hưởng trực tiếp; (3) khi đặt ngưỡng tối thiểu / cờ cảnh báo (ALN-209) **không được** cắt lớp này — kiểm R riêng welded trước khi áp; (4) nghiệm thu (ALN-208) báo R riêng cho welded. (5) Andy: *"vết này dễ bị nhầm deposit"* → cặp nhầm **welded ↔ deposit** vào Class Card: cần tiêu chí nhìn được để tách (Claude đề xuất, chưa kiểm: welded = kim loại **nóng chảy / liền khối, ánh kim, nổi gờ** dọc sợi; deposit = **vật bám phủ lên** bề mặt, thường xỉn / tối, không ánh kim) — Andy xác nhận; ghi `welded_doc` cho mọi ô nghi welded để đếm.

![F079 — welded chạy dọc dây (LineVue), khác welded Hydro](figs/F079_welded_doc_day.png)

**`bent_strand` / `gt_hep` — biến đổi bên trong sợi dẫn tới cong sợi** (Andy, 07/11): *"vết này giống như biến đổi bên trong dẫn đến bent strand, thấy dây rạn dần, trên thì sáng dưới thì như deposit. nếu đúng thì vẽ box đỏ to ra"*. Thước (đỏ, ô FN) vẽ hẹp theo vệt sáng; theo Andy cả vùng (khoanh tím) là **một** lỗi → thước **quá hẹp** (`gt_hep`, ngược `gt_rong`); box máy lớn (xanh dương, IoU 0,30 — sát ngưỡng) có thể gần đúng hơn. Nhãn: `may_lech` + ghi chú `gt_hep bent_strand`. Câu cho Class Card (ALN-195): dạng "sợi rạn / biến đổi dần, đoạn sáng + đoạn như deposit" xếp lớp nào, vẽ box ôm cả vùng biến đổi? Lại là một ca dễ nhầm **deposit**.

![Sợi biến đổi dần (bent strand?) — thước vẽ hẹp](figs/bent_strand_gt_hep.png)

**⚠️ F118 — TÓM LẠI của Andy: cần NGƯỠNG cho abrasion nhẹ · chấm đen · bề mặt thô** (Andy, 08/11): *"phân biệt 1, 2, 5 hơi sáng hơn bình thường chưa phải abrassion. những dạng sáng có ngưỡng để báo chứ không lỗi. còn 4, 3, 6 cũng vậy là bề mặt kim loại có chấm đen nhìn gồ ghề thô nhưng không lỗi. box đỏ nhìn thấy được defect 1 vệt sáng, nhưng không nhìn thấy vệt sáng hơn 2. TÓM LẠI CÓ NGƯỠNG cho abrassion và chấm đen và bề mặt thô."* Box máy (đỏ) bắt vệt sáng 1 nhưng bỏ vệt 2 sáng hơn → máy chưa nhất quán theo độ sáng. Nhãn: tầng 2 bỏ trống + ghi chú `khong_vet N04 abrasion_nhe nho_duoi_nguong`.
Gom lại (Claude, chưa đo — đề xuất, chưa QĐ): 3 dạng **dưới ngưỡng = cảnh báo, không lỗi**: (a) vệt **sáng hơn nền** chưa tới abrasion; (b) **chấm / vệt đen** (bụi, mốc); (c) **bề mặt thô / rỗ**. Mỗi dạng cần 1 thước đo + 1 ngưỡng tính **so với nền cục bộ** (vd chênh sáng, diện tích, độ dài theo bề rộng sợi), đặt từ ô Andy đã gán trong EXP-045 (`abrasion_nhe` · `mold` · `nho_duoi_nguong` · `cap_oxy_hoa`), kiểm không cắt welded (`welded_doc`). Thuộc ALN-209 (lọc cảnh báo); Class Card (ALN-195) ghi ranh giới "từ mức nào là lỗi".

![F118 — sáng nhẹ (1, 2, 5) · chấm đen / thô (3, 4, 6): dưới ngưỡng, không lỗi](figs/F118_nguong_sang_cham_den_be_mat_tho.png)

**⚠️ F120 — ảnh đối chứng scratch ↔ chấm đen bụi** (Andy, 08/11): *"so sánh các vết thì chỉ có 1 là scratch, còn lại 2, 3, 4, 5 không phải. xây dựng ngưỡng scratch phân biệt vết đen bụi kia"*. Box máy (đỏ) trên cụm chấm đen (2, 3) → `khong_vet N01 mold`; box máy xanh dương bên phải bắt đúng scratch (1). Thước (xanh lá) lại là box dài bị cắt (chỉ thấy cạnh dọc).
Đặc trưng nhìn được để tách (Claude, chưa đo — đề xuất): **scratch (1)** = vệt **dài, mảnh**, chạy **theo hướng sợi**, có **cặp mép sáng + tối** (gờ / rãnh nổi khối do ánh sáng); **chấm đen bụi (2–5)** = đốm **ngắn, tròn / méo**, **chỉ tối** (không mép sáng), rải rác không theo hướng. → Thước đo ứng viên: tỉ lệ dài / rộng · độ dài theo bề rộng sợi · góc so với hướng sợi · có / không cặp sáng-tối (gradient hai chiều) · chênh sáng so nền cục bộ. Ngưỡng đặt trên ô EXP-045 Andy đã gán (`mold` vs vết scratch đúng); cách thay thế không cần luật tay: âm khó F2 (`khong_vet N01`) + DINOv2 kNN (ALN-209). Chưa QĐ.

![F120 — chỉ 1 là scratch; 2–5 là chấm đen bụi / mốc](figs/F120_scratch_vs_cham_den_bui.png)

Andy giải thích thêm (08/11): *"tôi vẽ là vì chưa có định nghĩa và chưa biết khả năng phân biệt của máy. nếu máy phân biệt được đâu là mốc, đen dơ, đâu là defect nhỏ mức độ nào pixel, gì là crush nhỏ gì là scratch nhỏ ngưỡng nào, gì là abrasion nhỏ, gì là bề mặt kim loại xù xì nhô lên không phải lỗi, thì người vẽ cũng dễ vẽ ground truth. nhìn chung hình trên khe giữa 2 cáp bị đen bụi bám lâu ngày. 1 thì được vẽ, 2 thì không"*.
→ Gốc của thước không nhất quán (vùng giống nhau, chỗ vẽ chỗ không) = **thiếu định nghĩa có ngưỡng**. Đề xuất (Claude, chưa QĐ): Class Card (ALN-195) mỗi lớp nhỏ ghi **ngưỡng nhìn được** — cỡ tối thiểu (px và theo bề rộng sợi), dạng (dài / mảnh / theo hướng sợi vs đốm), có mép sáng-tối hay chỉ tối — cho 6 cặp: mốc / đen dơ · scratch nhỏ · crush nhỏ · abrasion nhẹ · bề mặt xù xì nhô (không lỗi) · khe sợi bám bụi; mỗi cặp 2–3 ảnh mẫu "là lỗi / không lỗi" lấy từ EXP-045. Người vẽ lại thước (REF-016 v1.1) theo cùng ngưỡng máy dùng → thước và máy cùng một thước đo.

**F126 — ảnh đại diện: nốt đen thành hàng + vệt sáng nhẹ, không lỗi** (Andy, 08/11): *"1. box đỏ bắt đúng vệt sáng nhẹ không phải lỗi giống như vệt box xanh 2. hình này đại diện cho những nốt đen số 3. rất nhiều nốt này không phải lỗi"*. Box máy (đỏ, 1) và box máy (xanh dương, 2) đều trên vệt sáng nhẹ → `khong_vet N10 abrasion_nhe nho_duoi_nguong`. Nốt đen (3) xếp **thành hàng đều dọc sợi** — Claude (chưa kiểm): có thể là dấu sản xuất / dập của sợi hoặc bụi đọng theo rãnh; cần ảnh khác cùng cáp để xác nhận. Thêm vào Class Card (ALN-195) mục "không lỗi": **nốt đen thành hàng**; ứng viên âm khó F2.

![F126 — nốt đen thành hàng (3) + vệt sáng nhẹ (1, 2): không lỗi](figs/F126_not_den_hang_deu_sang_nhe.png)

**F136 — `discoloration`: cáp biến màu hồng nhạt như gỉ nhẹ → nhóm `khác`** (Andy, 08/11): *"hình này lưu lại vì discoloration, trong nhóm khác. cáp bị biến màu hồng nhạt như bị gỉ sét nhẹ 1. số 2 và 3 là vết đen bụi bám"*. Ô PATCH: không thước, không box máy → `khong_gt_khong_may` + ghi chú `discoloration khac` (tầng 1 giữ `co_vet`). Cả người lẫn máy đều chưa vẽ dạng này. Hệ quả (Claude, chưa QĐ): lớp `khác` (corrosion / bóc lớp — Andy đặt ở ALN-200) cần thêm **discoloration (biến màu, gỉ nhẹ)** trong Class Card (ALN-195), kèm ranh giới với `cap_oxy_hoa` (rỗ / xỉn toàn dây) và cách vẽ (1 box vùng biến màu); vết đen 2, 3 = `mold` không lỗi.

![F136 — biến màu hồng nhạt như gỉ nhẹ (1); vết đen bụi (2, 3)](figs/F136_discoloration_hong_gi.png)

**⚠️ F138 — Andy kết luận: máy bắt được vết rất nhỏ, lỗi nằm ở ĐỊNH NGHĨA** (Andy, 08/11): *"kiểm tra lại model đã loại vết đen giữa hai sợi cáp được chưa? với hình này thì 4 không detect, trong khi 3 box đỏ detect cũng chung với 1: rất nhẹ đen dơ, 2 vết sáng nhẹ, không phải defect. 5 cũng không phải defect, chỉ vệt sáng rất nhỏ. NGHĨA LÀ KHẢ NĂNG DETECT MODEL VẾT RẤT NHỎ CŨNG LÀM ĐƯỢC NHƯNG DO ĐỊNH NGHĨA CHƯA ĐÚNG"*.
Kiểm (Claude): ô này là **ô FN** — box đỏ là **thước người vẽ** (không phải máy), trùm khe đen 3 + vệt đen dơ 1 + vệt sáng nhẹ 2 → thước vẽ thừa; máy **không** đặt box lên khe đen (3, 4) ở ảnh này (chỉ 2 box nhỏ trên vệt sáng, gồm 5). Nhãn: tầng 2 trống + `khong_vet N03 khe_bui gt_thua`. Máy có "đã loại khe đen" chưa thì **chưa trả lời được từ 1 ảnh** — F121 máy vẫn bắt khe đen; số thật sẽ đếm khi tổng hợp: số ô box máy ghi `khe_bui` / `mold` (máy bắt nhầm) và số ô FN ghi `khong_vet` (thước vẽ nhầm).
Hệ quả: khớp hướng đã ghi ở F120 / F128 — giữ độ nhạy máy; sửa **định nghĩa + ngưỡng** (Class Card ALN-195) rồi lọc sau detect (ALN-209) và vẽ lại thước theo cùng định nghĩa (REF-016 v1.1). Chưa QĐ.

![F138 — thước (đỏ) trùm khe đen + vệt nhẹ; máy không bắt khe đen 3, 4](figs/F138_gt_ve_khe_den_may_khong_bat.png)

**⚠️ F141 — ảnh ĐẠI DIỆN lỗi LineVue: chấm đen dọc biên + scratch rất nhẹ đứt quãng** (Andy, 08/11): *"hình này đại diện cho lỗi LineVue. 1, 2, 3 là chấm đen dọc theo biên cáp như bụi dơ không thấy defect. 4, 5 là scratch rất light chạy dọc nhưng đứt quãng. nếu cho là defect scratch nhẹ và vẽ thành nhiều box."* Ô FN: thước (đỏ) là **1 box dài trùm gần hết chiều cao ảnh** dọc biên sợi; máy chia thành nhiều box nhỏ (IoU tốt nhất 0,16) → `may_lech` + ghi chú `gt_rong vet_doc_bien`.
Hệ quả (Claude, chưa QĐ): (1) chấm đen dọc biên (1–3) = không lỗi (cùng nhóm `mold` / `vet_doc_bien`); (2) scratch nhẹ **đứt quãng** → nếu tính là lỗi thì **vẽ nhiều box theo từng đoạn** (Andy) — khớp cách máy làm; cần ghi vào REF-016 v1.1 cùng luật gộp 0,5 sợi (khe giữa 2 đoạn ≥ 0,5 sợi → 2 box) và ngưỡng scratch nhẹ (Class Card ALN-195); (3) 1 box dài kiểu cũ làm R / P sai cả hai chiều.

![F141 — đại diện LineVue: chấm đen biên (1–3) · scratch nhẹ đứt quãng (4, 5)](figs/F141_dai_dien_linevue_cham_bien_scratch_dut.png)

**⚠️ F142 — ảnh ĐẠI DIỆN lỗi dày đặc li ti + giải pháp** (Andy, 08/11): *"hình này đại diện cho lỗi dày đặc li ti. 1 mặt bản chất vật liệu, 3 nhiều lỗ scratch dọc theo cáp. Andy phải vẽ bọc hết khung và box đỏ cũng bọc hết. tuy nhiên có box xanh thì định vị nhiều box nhỏ hơn chạy lung tung số 2. nếu tính chỉ số precision thì rất thấp cho hình này. Claude có giải pháp gì? khi có ngưỡng thì có thể vẽ rõ ràng hơn và máy sẽ làm chuẩn"*. Ô box máy: box đỏ (vùng lớn) khớp thước (xanh lá) → `vet_dung` + ghi chú `vung_day_dac`.
**Giải pháp đề xuất (Claude, chưa đo, chưa QĐ) — 4 lớp, làm theo thứ tự:**
1. **Định nghĩa "vùng dày đặc"** (Class Card ALN-195 + REF-016 v1.1): khi ≥ K vết nhỏ cùng loại nằm sát nhau (khe < 0,5 sợi — luật gộp đã có) → vẽ **1 box vùng** + thuộc tính `day_dac = có`, không vẽ từng vết. K và cỡ tối thiểu lấy từ các ô `vung_day_dac` của EXP-045.
2. **Chấm điểm vùng như COCO `iscrowd`**: box thước có `day_dac` là **vùng bỏ qua** — box máy nhỏ nằm trong vùng (IoMin ≥ 0,7) **không tính FP**, không tính TP riêng; vùng tính TP khi box máy phủ ≥ X % diện tích vùng (độ phủ thay IoU). Precision không còn bị phạt bởi các box nhỏ "chạy lung tung" (2) trong vùng đúng.
3. **Hậu xử lý máy**: gom các box nhỏ cùng lớp nằm dày (khe < 0,5 sợi) thành 1 box vùng (mở rộng `gop_vet_dai`, bỏ điều kiện chồng ngang ≥ 50 % cho cụm dày); box nhỏ nằm trong box vùng lớn hơn của máy → bỏ (lọc bao hàm).
4. **Ngưỡng tối thiểu** (ALN-209): bỏ trước các vết dưới ngưỡng (`nho_duoi_nguong`, `mold`, bề mặt vật liệu như vùng 1) để cụm chỉ còn vết thật.
Kiểm khi làm: (2) chỉ là đổi cách chấm — phải báo **cả hai** số (chấm cũ + chấm vùng) để không "đẹp số"; (3) chạy lại trên Q10 / E3 và đo P / R trước-sau.

![F142 — đại diện dày đặc li ti: vùng đúng (đỏ ≈ xanh lá) nhưng nhiều box nhỏ lung tung (2)](figs/F142_dai_dien_day_dac_li_ti.png)

**⚠️ F146 — ảnh ĐẶC TRƯNG NHẤT cho mix dày đặc: máy tách vết tốt hơn người** (Andy, 08/11): *"hình này đặc trưng nhất cho mật độ mix dày đặc các loại lỗi. human cũng khó. tuy nhiên blue từ máy detect tốt đặc biệt là scratch sâu có ngấn 1, 2, 3, 4, 5 và sát nhau vẫn vẽ tách ra. có thể đây là điểm mạnh của RF-DETR. tuy nhiên các box blue trùng nhau. nên định nghĩa cho blue thống nhất. box đỏ gần như trùm hết theo human. vậy thì chưa chi tiết được như blue, cũng nên cải tiến box đỏ"*. Ô FN: thước (đỏ) = 1 box dài trùm cả dải; máy chia nhiều box (IoU tốt nhất 0,07) → `may_lech` + ghi chú `gt_rong mix_chong vung_day_dac`.
Hệ quả (Claude, chưa QĐ): (1) **ranh giới với F142**: vết **nhìn rõ riêng từng cái** (scratch sâu có ngấn, như 1–5) → **vẽ tách từng box** dù sát nhau; chỉ vết **li ti dưới ngưỡng tách** mới gộp thành box vùng `day_dac` (ALN-210) — ngưỡng tách ghi Class Card; (2) **box máy trùng nhau** → hậu xử lý NMS / lọc bao hàm cùng lớp (IoU hoặc IoMin cao → giữ 1) — thuộc ALN-210 bước 3; (3) **sửa thước**: dải mix kiểu này vẽ lại theo từng vết (REF-016 v1.1) — máy đang chi tiết hơn người; có thể dùng box máy làm nháp để người sửa (đúng hướng QĐ 119: máy điền sẵn, người xác nhận / sửa).

![F146 — mix dày đặc: máy tách đúng từng scratch sâu (1–5), thước trùm cả dải](figs/F146_dai_dien_mix_day_dac_may_tach_tot.png)

**⚠️ F147 — ảnh ĐẠI DIỆN abrasion (mài mòn bề mặt) — Hydro không có** (Andy, 08/11): *"hình này đại diện cho lỗi chưa có tên abrasion, mài mòn bề mặt mà Hydro không có. còn nếu so với scratch thì không đúng. crush thì khác bị ấn biến dạng..."*. Ô FN: thước (đỏ) 1 box lớn trùm 3–4 vùng mòn; máy chia nhiều box (IoU tốt nhất 0,26) → `may_lech` + ghi chú `gt_rong chua_co_lop abrasion`.
Hệ quả (Claude, chưa QĐ): lớp **abrasion** đã có trong nhãn Andy ALN-200 (31 ảnh, phiên 26) nhưng **chưa có trong 7 lớp Hydro** → Class Card (ALN-195) cần định nghĩa abrasion LineVue + ranh giới 3 cặp: **abrasion** (mặt sợi bị mài phẳng, **sáng bóng thành mảng**, không rãnh, không biến dạng) ↔ **scratch** (rãnh / vạch **mảnh, dài**, có mép) ↔ **crushed** (sợi bị **ấn lõm, biến dạng** hình học); kèm ngưỡng `abrasion_nhe` (dưới ngưỡng = không lỗi, xem F118). Ảnh này + F117 / F131 làm ảnh mẫu.

![F147 — abrasion (mài mòn bề mặt, mảng sáng 1–3): khác scratch, khác crushed](figs/F147_dai_dien_abrasion_mai_mon.png)

**Giả thuyết nguồn gốc abrasion / corrosion LineVue** (Andy, 08/11): *"theo quan sát có thể cáp cao thế chạy trên cao ít trụ đỡ, khoảng cách xa. còn cáp LineVue có nhiều trụ đỡ, nên khả năng ma sát nhiều dẫn đến những lỗi mài mòn corrosion như thế này, nhưng ít."* — **giả thuyết, chưa kiểm**. Hệ quả nếu đúng: abrasion / corrosion tập trung **gần giá đỡ / kẹp** → (1) giải thích vì sao Hydro (cáp trên cao, ít điểm đỡ) không có lớp này; (2) vị trí so với giá đỡ có thể là **gợi ý ngữ cảnh** cho máy / người kiểm. Cách kiểm (Claude đề xuất, 0 USD, chưa làm): trên nhãn Andy ALN-200 (abrasion 31 ảnh + `khác`) và box EXP-045, đo khoảng cách box → mép giá đỡ trong khung (nhiều khung LineVue thấy giá đỡ), so tỉ lệ gần / xa với scratch làm đối chứng.

### 4.2 Tổng hợp lượt chính (08/11, run `20261108t135702z-05f02d`, V0)
CSV Andy: `runs/ALN-EXP-045/f1_andy_v1_20261108.csv` (147 ô; sha trong `ket_qua.json`). Số dưới là **sau sửa tầng 1 theo ghi chú** (`khong_vet` / `bat_dinh`, luật §4.1 — **47 / 147 ô** bị sửa, đa số ô lượt 1 chấm cả vùng cắt); số **trước sửa** để cạnh để không "đẹp số". Kết quả đầy đủ: [ket_qua.json](ket_qua.json).

| ID | Kết quả (sau sửa) | Trước sửa | Đạt? |
|---|---|---|---|
| T1 | BOX A + B + C = **85** (A 40 ô / 15 ảnh / 11 video · B 10 / 4 / 4 · C 35 / 21 / 12) | = | ✅ |
| T2a | F+ `co_vet` **15 / 15** | = | ✅ |
| T2b | F− `khong_vet` **7 / 10 = 70 %** (< 80 %) | 2 / 10 | ❌ |
| T2c | B nay `co_vet` **2 / 10 = 20 %** (< 30 %) → số 14 % L01 **không** bị nghi thiên "giữ" | = | — |
| T3 | `vet_chua_ve` A **12 / 40 = 30 %** · B 1 / 10 · C 6 / 35 = 17 % · gộp **19 / 85 = 22 %** (KTC 95 % theo video 0,13–0,33); A ≥ 25 % → **kích hoạt**; video `inspection_04` 5 / 9 (xem tay) | gộp 20 / 85 | kích hoạt |
| T4 | rác thật 36 box: lớn nhất **N01 bụi / bẩn 41,7 %** (≥ 40 %) → F2 ưu tiên âm khó N01 | 6 box | ưu tiên |
| T5 | **BỎ — QĐ 192** (08/11: không giao gán cho Andy; máy dùng thẳng 147 nhãn) — ghi lại phiên 35 | — | không làm |
| T6 | E 25 ô · G 12 ô | — | ✅ |

**3 khối box máy bị "xoá" (n = 85):** rác thật **36 (42 %)** · thước thiếu (`vet_chua_ve`) **19 (22 %)** · bất định **13 (15 %)** · hình học **9 (11 %)** · vết đúng 8 (9 %).
**FN (E, n = 25):** `may_lech` **17 (68 %)** — khó định vị, đa số do **thước vẽ rộng / gộp** (ghi chú `gt_rong` 9 · `vung_day_dac` 4 · `gop_xien` 3 ở ô FN) · `vet_mo` 4 · không phải vết 3 · bất định 1.
**G (n = 12):** `co_vet` 4 → có GT có máy 2 · không GT có máy 1 · **1 ô thiếu tầng 2 (F109)**. **F− có vết thật 3 / 10** (F008 · F071 · F136 discoloration) — vùng **không box người, không box máy** vẫn có vết → đúng dòng "G không GT không máy có" của bảng §2.3: **cảnh báo recall đang bị đo cao giả**.
**Thẻ ghi chú (đếm ô):** `gt_rong` 17 · `nho_duoi_nguong` 16 · `mold` 12 · `abrasion_nhe` 9 · `vung_day_dac` 7 · `vet_doc_bien` 6 · `cap_oxy_hoa` 5 · `den_chua_dinh_nghia` 4 · `mix_chong` 4 · `gop_xien` 3 · `khe_bui` 3 · `chua_co_lop` 2 · 1 mỗi thẻ: `welded_doc` · `bent_strand` · `gt_hep` · `gt_gop` · `gt_thua` · `discoloration` · `khac` · `canh_bao` · `phan_sang` · `lop_crush_scratch` · `abrasion` (`theo` = từ trong câu tự do F015, bỏ qua).
**Âm khó F2 ứng viên (T7):** 23 box A / B `khong_vet`, qua `leak_guard`.
**Giờ:** cột giây lượt 2 tính cả lúc trang mở không gán (735 phút) → **không dùng làm số công / ảnh**.

![EXP-045 tổng hợp: 3 khối · Pareto rác · T3 theo nguồn](figs/f1_tong_hop.png)

**Kết luận theo luật khoá trước (§2.3): INCONCLUSIVE** — vì **T2b không đạt** (70 % < 80 %). Không đổi luật sau khi thấy số. Ghi thêm (không thay kết luận): nếu T2b đạt thì T3 đã kích hoạt → GT AUDIT REQUIRED. T2b trượt **không do trang / người gán**: 3 ô F− là vết thật cả người lẫn máy bỏ sót — chính là tín hiệu thước thiếu, cùng chiều T3.
**Nguyên nhân T2b (Andy + Claude xem lại ảnh cắt, 08/11):** F136 = **lớp chưa có** (discoloration — không ai vẽ vì chưa có định nghĩa) · F071 = xước rất mờ sát **biên cáp** (dưới ngưỡng, dải biên người hay bỏ) · **F008 → `bat_dinh`** (Andy: *"loại cáp này bị cũ và nhìn xa khó thấy, còn bị discoloration và bóng râm. thực tế tôi cũng không nhận dạng ra là defect hay không"*) — sửa trong bản `f1_andy_v1_20261108_sua1.csv` (bản gốc giữ nguyên), chạy lại run `20261108t140814z-4fae79`: T2b vẫn **7 / 10** (bất định không tính là "không vết"), kết luận không đổi. → 3 nguồn: lớp chưa định nghĩa · vết mờ dải biên chưa có ngưỡng · ảnh cáp cũ + bóng râm không đủ để người quyết (giới hạn ảnh — dòng "`bat_dinh` cao" của bảng §2.3).
**Sửa tiếp (Andy, 08/11):** F086 *"vết này tôi đã ghi là có vết nhưng chưa chắc là scratch"* → ghi chú `khong_vet` → **`bat_dinh nho_duoi_nguong`** (bản `_sua1.csv`, run `20261108t140910z-28ae7d`): 3 khối thành rác thật **35** · bất định **14** (còn lại không đổi) · T4 N01 **42,9 %**; kết luận không đổi. Bảng trên là bản gốc — số hiện hành theo `ket_qua.json`.
**Sửa tiếp (Andy, 08/11):** F136 *"tôi cũng ghi chú rất cẩn thận rồi. không phải lỗi nếu đưa định nghĩa vì bề mặt"* → discoloration = **tình trạng bề mặt, không phải lỗi** → `khong_vet N04` (đính chính dòng "F136 = lớp chưa có" ở trên và §4.1: tầng 1 không giữ `co_vet`). Chạy lại run `20261108t141015z-b6c6d5`: **T2b 8 / 10 = 80 % → đạt** · T3 kích hoạt → **kết luận theo luật §2.3: GT AUDIT REQUIRED** (không đổi luật; đổi do người gán làm rõ nhãn sau khi xem lại — ghi minh bạch: sửa xảy ra **sau** khi đã thấy T2b trượt).
**Kết luận hiện hành: GT AUDIT REQUIRED** → làm M1a rà / vẽ lại thước (ALN-197) trước F2. T5 vẫn chạy (≥ 48 giờ) để báo độ nhất quán.
**Giới hạn:** (1) 47 ô sửa tầng 1 giữa chừng (hướng dẫn lượt 1 sai của Claude) → lượt 1 không còn hoàn toàn "mù box" cho các ô đó; T5 sẽ kiểm độ nhất quán; (2) 1 ô G thiếu tầng 2; (3) mẫu sơ bộ, không suy rộng toàn LineVue.

**Việc kế — đưa vào bản kế hoạch thử kế tiếp (Andy 08/11: "tất cả kế hoạch phát sinh đưa vào trong bản kế hoạch thử kế tiếp"; chưa QĐ, mỗi EXP cần README Andy duyệt — QĐ 109):**
| # | Việc | Căn cứ EXP-045 | Mã |
|---|---|---|---|
| 1 | T5 gán lại mù 25 ô (≥ 48 giờ, từ 10/11) | §2.3 | ALN-203 |
| 2 | M1a rà / vẽ lại thước E3 + Q4 theo chuẩn v1 | T3 A 30 % · F− 3 / 10 · `gt_rong` 17 | ALN-197 |
| 3 | REF-016 v1.1: khác lớp → 2 box (QĐ 133 Q3) · scratch đứt quãng → nhiều box · vùng dày đặc · luật vết dọc biên | `khac_loai_gt_gop` · F141 · F142 / F146 | ALN-211 |
| 4 | Class Card: ngưỡng nhìn được 6 cặp (mốc / đen dơ · scratch nhỏ · crush nhỏ · abrasion nhẹ · bề mặt xù xì · khe bụi) + lớp abrasion / discoloration / welded dọc / kim loại nổi + nhóm cáp oxy hoá chấm riêng | `nho_duoi_nguong` 16 · `mold` 12 · F118 / F120 / F136 / F147 | ALN-195 |
| 5 | Lọc cảnh báo + ngưỡng sau detect (giữ độ nhạy máy) | T4 N01 41,7 % · F128 / F138 | ALN-209 |
| 6 | Vùng dày đặc: box vùng + chấm kiểu iscrowd + gom cụm / NMS box máy trùng | `vung_day_dac` 7 · F142 / F146 | ALN-210 |
| 7 | Âm khó N01 (23 box A / B) cho F2 | T4 · T7 | ALN-199 |
| 8 | Luật gộp xiên (`gop_vet_dai` đòi chồng ngang ≥ 50 %) + kiểm gộp U2 làm rơi box RF đúng (F060) | `gop_xien` 3 · F060 | ALN-212 |
| 9 | Giả thuyết abrasion / corrosion gần giá đỡ — đo khoảng cách box → giá đỡ | Andy 08/11 | ALN-213 |
| 10 | Sửa trang audit lần sau: nút FN `khong_phai_vet` / `bat_dinh` · khung giữa lượt 1 · mũi tên thước bị cắt · `may_lech` → `lech_hinh_hoc` · "đã gán" đếm cả ô có ghi chú | §4.1 | ALN-214 |

**Cũng sẽ ghi vào kết luận:** (1) REF-016 V3 chép sót QĐ 133 Q3 "hai lớp trên cùng vết → 2 box" (ghi chú `khac_loai_gt_gop`); (2) nhãn gợi ý `may_lech` ngầm coi thước đúng — đổi tên `lech_hinh_hoc` nếu chạy lại; (3) trang cắt mất box thước lớn (chỉ thấy 1 cạnh) — 6 ô đỏ nằm trong thước dài: F038 · F072 · F112 · F115 · F134 · F140.

### 4.3 Số hiện hành (run cuối `20261108t141015z-b6c6d5`, CSV `f1_andy_v1_20261108_sua1.csv`, V0 — [ket_qua.json](ket_qua.json))
Bảng §4.2 là lần chạy đầu. Sau đó Andy làm rõ 3 nhãn (F008 · F086 · F136) và chạy lại; số dưới là bản cuối, dùng cho §5.
| ID | Kết quả | Ngưỡng | Đạt? |
|---|---|---|---|
| T1 | A + B + C = **85** (A 40 / 15 ảnh / 11 video · B 10 / 4 / 4 · C 35 / 21 / 12) | ≥ 80 | ✅ |
| T2a | F+ có vết **15 / 15** | ≥ 80 % | ✅ |
| T2b | F− không vết **8 / 10 = 80 %** | ≥ 80 % | ✅ (sau làm rõ nhãn — xem §4.2) |
| T2c | B nay có vết **2 / 10 = 20 %** | < 30 % → số L01 tin được | ✅ |
| T3 | thước thiếu A **12 / 40 = 30 %** · B 1 / 10 · C 6 / 35 = 17 % · gộp **19 / 85 = 22 %** (KTC 95 % theo video 0,13–0,33) | gộp ≥ 25 % **hoặc** 1 nguồn ≥ 25 % | **kích hoạt** (A) |
| T4 | rác thật lớn nhất **N01 bụi / bẩn / mốc 42,9 %** (box N01 15 · N10 7 · N04 5 · N02 3 · N03 1 · chưa mã 4) | ≥ 40 % | ưu tiên âm khó N01 |
| T5 | trang 25 ô sẵn (`runs/ALN-EXP-045/lap/trang_l.html`), Andy gán từ 10/11 | đồng thuận tầng 1 ≥ 70 % | **chờ** |
| T6 | E 25 ô · G 12 ô | có | ✅ |
| T7 | 23 box A / B âm khó qua `leak_guard`; C / E không vào | — | ✅ |
**3 khối box máy "xoá" (n = 85):** rác thật **35 (41 %)** · thước thiếu **19 (22 %)** · bất định 14 (16 %) · hình học **9 (11 %)** · vết đúng 8 (9 %).
**FN (n = 25):** `may_lech` 17 (68 %) · `vet_mo` 4 · không phải vết 3 · bất định 1. **G (n = 12):** có GT có máy 2 · không GT có máy 1 · thiếu tầng 2 1 (F109).

![EXP-045 tổng hợp run cuối: 3 khối · Pareto rác · T3 theo nguồn](figs/f1_tong_hop.png)

**Biểu đồ cho báo cáo thử nghiệm** (bổ sung sau DONE, QĐ 86 — vẽ từ `ket_qua.json` bằng [make_bao_cao.py](make_bao_cao.py), không số mới; giải thích ở [BAO_CAO_THU_NGHIEM.md](BAO_CAO_THU_NGHIEM.md)):

![3 khối box xoá](figs/bc1_ba_khoi.png)
![Thước thiếu theo nguồn](figs/bc2_thuoc_thieu_theo_nguon.png)
![Pareto rác thật](figs/bc3_pareto_rac.png)
![FN theo nguyên nhân](figs/bc4_fn_nguyen_nhan.png)
![Tầng 1 theo nhóm — đối chứng](figs/bc5_doi_chung_theo_nhom.png)
![Thẻ ghi chú trên box máy](figs/bc6_the_ghi_chu_may.png)
![Trước / sau sửa tầng 1 theo ghi chú](figs/bc7_truoc_sau_sua_ghi_chu.png)

## 5. Kết luận: **GT AUDIT REQUIRED** (theo luật khoá trước §2.3: T1 + T2a + T2b đạt, T3 kích hoạt)
Quy đổi sang ô nhị phân của sổ (§13.1): **KHÔNG ĐẠT** điều kiện "ĐẠT" của §2.3 (vì T3 kích hoạt) — trạng thái đúng là **GT AUDIT REQUIRED** (thí nghiệm trả lời được câu hỏi; kết quả chỉ ra thước phải rà lại), không phải INCONCLUSIVE.
Trả lời 4 câu hỏi của thí nghiệm (§1):
1. **Box máy bị "xoá" là gì?** Chỉ **41 %** là rác thật. **22 %** là vết thật người chưa vẽ, 11 % là vết thật nhưng box lệch / trùng / phủ nhiều vết, 9 % là vết đúng. → Precision Q4 thấp (0,148 @ 0,3) **một phần do thước**, không hoàn toàn do máy. Nguồn pilot (A) thiếu nhiều nhất (30 %).
2. **Rác thật vì đâu?** Lớn nhất là **bụi / bẩn / mốc đen (N01, 42,9 %)**. Đây là đặc trưng LineVue mà Hydro không có. Bu-lông / kẹp (N05) không xuất hiện trong mẫu vì đã lọc dải cáp.
3. **Vết máy bỏ sót (FN) là gì?** **68 % là "máy lệch"**: máy có box gần vết nhưng không khớp @ 0,3, phần lớn vì **thước vẽ rộng / gộp nhiều vết** (`gt_rong` 9 · `vung_day_dac` 4 · `gop_xien` 3). Chỉ 4 / 25 là vết mờ máy thật sự không thấy. Thêm ca F060: luật gộp U2 bỏ box RF-DETR đúng.
4. **Có vết cả người lẫn máy bỏ sót không?** Có, nhưng ít: G 0 ô "cả hai bỏ sót"; F− 1 / 10 có vết (F071 vết mờ dọc biên) + 1 bất định (F008). Recall có thể đang bị đo cao giả một chút ở vết mờ dải biên.

**Hệ quả theo bảng "kết quả → làm gì" (khoá trước):** (1) **M1a — rà / vẽ lại thước** Q4 + E3 theo REF-016 v1.1 (ALN-197) **trước** F2, rồi chấm lại đường cơ sở trên thước mới · (2) F2 âm khó ưu tiên **N01** (23 box ứng viên, ALN-199) · (3) FN `may_lech` → định vị / **luật gộp**, không vội tăng độ nhạy (ALN-212 · EXP-046) · (4) `bat_dinh` 14 + `nho_duoi_nguong` 16 → **chuẩn lớp có ngưỡng** (ALN-195) trước khi train theo nhãn đó.
**Mức tin:** V0 (đếm thật trên nhãn Andy), mẫu **sơ bộ** 147 ô / 1 người gán — không suy rộng toàn LineVue. T5 chưa có → độ nhất quán người chưa đo; nếu T5 đồng thuận tầng 1 < 70 % thì kết luận đổi thành INCONCLUSIVE (luật §2.3) và ghi ở v1.1.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
**Đánh giá thí nghiệm:**
- **Được:** đối chứng dương / âm đủ (T2a 15 / 15, T2b 8 / 10) nên trang gán đáng tin; tách được 3 khối thay vì coi mọi box "xoá" là FP. Andy ghi chú rất nhiều (thẻ ghi chú §4.2) → sinh ra 10 việc kế có căn cứ (§4.2 bảng việc kế) và REF-016 v1.1 (QĐ 171).
- **Chưa được:** (1) **hướng dẫn lượt 1 sai** (Claude): lượt 1 chấm cả ảnh cắt thay vì vùng giữa → 47 / 147 ô phải sửa tầng 1 qua ghi chú; đã sửa trang T5 (4 góc xám); (2) **T2b chỉ đạt sau khi người gán làm rõ 3 nhãn — sửa xảy ra sau khi thấy số**; bản gốc giữ, cả hai run ghi lại; (3) nhãn `may_lech` ngầm coi thước đúng → đổi tên `lech_hinh_hoc` lần sau; (4) trang cắt mất cạnh box thước lớn (6 ô); (5) cột giây tính cả lúc trang mở không gán → **không đo được công / ảnh**; (6) F109 thiếu tầng 2.
- **Vì sao không chọn cách khác:** không chấm lại P / R trên thước hiện tại sau khi bỏ khối "thước thiếu" — vì thước sẽ vẽ lại theo REF-016 v1.1 (M1a), chấm bây giờ là chấm 2 lần; không đưa ngay 23 âm khó vào train (F2) — vì luật §2.3 đặt M1a trước khi T3 kích hoạt.

**Bài học:**
- Với ảnh cắt có ngữ cảnh, lượt "không box" phải **đánh dấu rõ vùng xét** — nếu không người gán chấm cả ảnh.
- LineVue khó hơn Hydro rất nhiều: **định nghĩa + ngưỡng nhìn được** (bụi / mốc · scratch li ti · mòn nhẹ · biến màu) quyết định nhãn nhiều hơn model (Andy F138: *"khả năng detect model … rất nhỏ cũng làm được nhưng do định nghĩa chưa đúng"*).
- **Báo cáo ngay khi có kết quả lượt chính**, không chờ phần bổ sung (T5): lần này §5 / §6 để trống từ 08/11 tới khi Andy hỏi — CA-036.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 + báo cáo | 2026-11-08 | Bổ sung sau DONE (QĐ 86 — không đổi số / kết luận): [báo cáo thử nghiệm](BAO_CAO_THU_NGHIEM.md) + Word `ALN-EXP-045_BAO_CAO_THU_NGHIEM_v1.0.docx` (13 trang, 7 biểu đồ `figs/bc*.png` vẽ từ `ket_qua.json` bằng [make_bao_cao.py](make_bao_cao.py) + 9 ảnh minh chứng) — Andy "xuất báo cáo Word theo chuẩn có hình biểu đồ chứng minh nhận định" |
| v1.0 DONE | 2026-11-08 | Lượt chính xong: §4.2 tổng hợp + làm rõ 3 nhãn (F008 / F086 / F136) · §4.3 số hiện hành · **§5 GT AUDIT REQUIRED** · §6 đánh giá · việc kế ALN-197 / 199 / 195 / 209–214 · QĐ 170 chấp nhận · T5 bổ sung ở v1.1 (CA-036: viết §5 / §6 muộn) |
| v0.2 | 2026-11-07 | QĐ 168 (CONS-055 §4): phân loại 2 tầng (có vết? → quan hệ GT, + `manh_vo`) · trang 2 lượt (không box → box máy + GT) · BOX / PATCH tách · thêm F− + nhóm G (vết cả hai bỏ sót) · lượt 1 ~140 ô, lượt 2 mở rộng · T2a / T2b / T2c / T5 / T6 / T7 · T3 theo nguồn → **GT AUDIT REQUIRED** · Pareto box / ảnh / video / cáp · bảng kết quả → làm gì · Q4 "đã mở để audit" · protocol REF-016 v1.0 |
| v0.1 | 2026-11-07 | Kế hoạch — QĐ 165 giai đoạn 1; gộp ý Copilot (nhãn trùng / quá to) · Grok (100–150 box) · GPT (2 tầng, FN audit, N06 tách khỏi FP) |
