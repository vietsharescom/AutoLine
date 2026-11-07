# ALN-EXP-040 — Bản đồ định nghĩa lỗi: GPT · RF-DETR · người "định nghĩa" từng dạng lỗi thế nào trên Hydro và LineVue (hộp đen + mở model)
ID: ALN-EXP-040 | Version: v1.0 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-001 (khai báo lớp) · SRS-CS-004 (VLM tìm vùng) · [ALN-RPT-029](../../docs/records/reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) (B1 chuẩn v1) · [ALN-EXP-039](../ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/README.md) · [ALN-RPT-026](../../docs/records/reports/ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/README.md) · [ALN-REF-015](../../docs/records/references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) · QĐ 92 · QĐ 109 | Bước pipeline: 2 (Define class) · J01
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-040 -- python experiments/ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/bd.py --buoc <do|cay|ban_do|rf|bao_cao>` | Phần nặng: `runs/ALN-EXP-040/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-192** | Train? **KHÔNG** (chỉ đo + fit cây giải thích; không train detector) | Chỉ số chính: **độ khớp cây thay thế** (cây đoán đúng tên GPT / lớp người bao nhiêu % — CV 5 fold) + bản đồ định nghĩa
Stage: 0

## 1. Mục tiêu
Andy phiên 25 (nguyên văn): *"nhìn vào hình ảnh và tên defect có thể gpt không nhất quán. nhưng hiện nay là ứng viên ổn nhất. andy yêu cầu Claude tìm hiểu thuật toán bên trong gpt vì sao detect ra được kết quả hiện nay thông qua các hình ảnh của hydro và linevue đang có. tổng hợp theo dạng lỗi và data set hydro, linevue. qua đó andy sẽ nhìn so sánh human có gì khác biệt. claude cắt phân rã ảnh cnn, patch … tìm bên trong họ định nghĩa crush là gì, gouging hay scratch khác nhau gì … và như vậy sẽ có bản đồ định nghĩa cho defect và class. tương tự làm cho rf detr."* → *"ok"* (cho viết kế hoạch).
- **Q1:** GPT "định nghĩa" mỗi tên (scratch · abrasion · gouge · scrape · crushed / dent · broken / damage · corrosion …) bằng **đặc điểm đo được** nào (cỡ, tỉ lệ, hướng so sợi, độ tối, độ nhám, cạnh)? Khác giữa Hydro và LineVue thế nào?
- **Q2:** Người (chuyên gia Hydro · Andy trên LineVue) phân lớp bằng đặc điểm nào? **Chỗ GPT và người lệch nhau** (vd GPT "abrasion" ↔ người deposit)?
- **Q3:** RF-DETR **nhìn vào đâu** khi báo một vết; model 7 lớp Hydro tách crushed / long scratch / deposit bằng gì?
- **Ra:** bản đồ định nghĩa (dạng lỗi × bộ dữ liệu × người / GPT / RF-DETR) → đầu vào B1 chuẩn v1 (RPT-029).

**Giới hạn nói trước:** GPT là model đóng — **không xem được bên trong** (trọng số, attention). Mọi kết luận về GPT là **hành vi** ("GPT xử sự như thể …"), suy từ ảnh vào / tên ra. Lời GPT tự giải thích (M2 EXP-017) không dùng làm bằng chứng chính. RF-DETR mở → xem được vùng nhìn thật.

## 2. Kết quả trước đây (đọc lại)
| Nguồn | Số | Dùng ở đây |
|---|---|---|
| EXP-039 (Hydro, 258 khung) | 264 box GPT có tên · 29 tên · lớp chuyên gia tại box | đầu vào GPT-Hydro |
| RPT-026 / 027 (LineVue) | 438 box GPT có tên · 38 tên | đầu vào GPT-LineVue |
| EXP-017 M1 / M2 | GPT gọi tên + thuộc tính trên 236 vết chuyên gia Hydro | đối chiếu (lời GPT, phụ) |
| EXP-039 §5.7 | cùng tên, box Hydro rộng hơn ~1,4–2 lần; gouge LV = rãnh mảnh, HY = lỗ tối | giả thuyết kiểm lại bằng số |
| EXP-029 (DINOv2 kNN) | lỗi chính crushed ↔ long scratch | đặc trưng DINOv2 tách lớp kém ở cặp này |

## 3. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
### 3.1 Dữ liệu (chỉ đọc, 0 USD)
| Nhóm | Bộ | Số (ước) | Ghi chú |
|---|---|---|---|
| GPT-Hydro | box EXP-039 (`runs/ALN-EXP-039/box.json`) | 264 | tên GPT + lớp chuyên gia tại box |
| GPT-LineVue | box có tên RPT-026 (`khao_sat.gom()`) | 438 | tên GPT; **không** so nhãn Andy (như RPT-026) |
| Người-Hydro | box chuyên gia `cable_1/2/3.json` | lấy mẫu ≤ 150 / lớp (seed 20261106) → ≤ 1.050 | 7 lớp |
| Người-LineVue | nhãn Andy **bộ train** pilot (23) · E2 · L01 (`runs/ALN-176/cvat/*_qd138.json`) | 170 box | **không** đọc gold E3 / Q4 / `_09` |
| RF-DETR | `p23_hydro1_s0` (1 lớp, pipeline v0) trên E2 + L01 (chưa học) · `rfdetr_hydro_lvl_exp010` (7 lớp Hydro) trên 258 khung E1 + E2 / L01 | ≤ 400 box | không dùng `baseline_a_lvl_exp056` (QĐ 92) |

**Nguồn = đúng các box đã thống kê + có hình trong phiên 25** (Andy: *"những hình ảnh hôm nay đã thống kê từng loại lỗi rất rõ trên hydro linvue, chỉ cần tổng hợp lại … lấy hình rõ nét nhất"*): LineVue ID `A*-nnn` ([RPT-026 figs/ten](../../docs/records/reports/ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/figs/ten/)) · Hydro ID `HA*-nnn` ([EXP-039 figs/ten](../ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/figs/ten/), [hinh_ten.json](../ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/hinh_ten.json)) · trang so sánh [EXP-039 figs/so_sanh](../ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/figs/so_sanh/) — không gom nguồn mới. Bảng cuối giữ **cùng ID** để Andy tra ngược hình.
**Chọn hình rõ nét nhất** cho bảng định nghĩa: mỗi tên / lớp lấy 4–6 crop có **độ nét cao nhất** (phương sai Laplacian trong box) **và** tương phản vết / nền cao, bỏ crop lặp cùng vết ở khung liền nhau (giữ 1 / nhóm vết); Andy được thay ảnh mẫu bằng ID mình chọn.

### 3.2 Bước
1. **`do` — đo đặc điểm mỗi box** (cùng code cho mọi nhóm): bề rộng · dài · tỉ lệ dài / rộng · **góc box so hướng sợi** (hướng sợi ước từ gradient trong vùng quanh box) · độ sáng trong box so vành ngoài (tối / sáng hơn nền) · độ lệch chuẩn (nhám) · mật độ cạnh (Canny) · độ bão hoà màu · bề rộng **tương đối** = bề rộng / bề rộng sợi ước (nếu đo được bằng nhịp sáng tối; không đo được → bỏ, ghi rõ).
2. **`cay` — cây thay thế (surrogate):** cây quyết định sâu ≤ 4, cân lớp, CV 5 fold theo **ảnh** (box cùng ảnh cùng fold): (a) đoán **nhóm tên GPT** (A1–A8, RPT-026) từ đặc điểm — riêng Hydro, riêng LineVue, chung; (b) đoán **lớp người**. In luật cây ra chữ (vd *"rộng < 30 px và dài / rộng ≥ 4 → scratch"*) + độ khớp CV.
3. **`ban_do` — bản đồ đặc trưng ảnh:** crop vuông (như hình `figs/ten`) → DINOv2-small (`models/dinov2_small`) trung bình patch → t-SNE 2D; 4 hình tô màu: tên GPT · lớp người · bộ dữ liệu · nguồn (GPT / người / RF-DETR); k-means ~12 cụm → mỗi cụm 8 ảnh tiêu biểu + thành phần (bao nhiêu % tên GPT nào, lớp người nào).
4. **`rf` — RF-DETR nhìn vào đâu:** bản đồ **che từng ô** (occlusion: che ô xám trượt trên crop, đo điểm box giảm bao nhiêu) — không phụ thuộc cấu trúc trong model; Grad-CAM trên backbone **nếu** gọi được gradient trong gói `rfdetr` (chưa kiểm — không được thì chỉ occlusion). Model 7 lớp: ma trận lớp RF-DETR × lớp chuyên gia × nhóm tên GPT trên cùng vết.
5. **`bao_cao`:** bảng **bản đồ định nghĩa**: mỗi dạng lỗi × Hydro / LineVue → luật người · luật GPT · vùng RF-DETR nhìn · ảnh mẫu · chỗ lệch.

### 3.3 Kỳ vọng (ghi trước)
- Cây đoán **nhóm tên GPT** khớp ≥ 0,6 (CV) trên LineVue; chủ yếu theo **tỉ lệ dài / rộng + bề rộng** (scratch dài mảnh · gouge ngắn).
- Trên Hydro: tên GPT họ abrasion tách theo **độ tối / bão hoà** (mảng tối → người gọi deposit).
- crushed ↔ long scratch (người) **khó tách** bằng đặc điểm đơn giản (khớp < 0,7) — như EXP-029.
- RF-DETR 1 lớp nhìn chủ yếu **viền sáng / tối của rãnh**, không nhìn nền.
- Trái kỳ vọng ghi đúng số ra.

### 3.4 Chi phí · thời gian
**0 USD** (không gọi GPT mới). CPU + GPU vài chục phút. ~1 phiên Claude. Phần C (che ảnh rồi hỏi lại GPT, ~1–3 USD) **không thuộc README này** — chỉ đề xuất sau khi xem bản đồ, cần duyệt riêng.

## 4. Rủi ro / giới hạn
- GPT: kết luận là hành vi, không phải cơ chế bên trong.
- Đặc điểm đo tay có thể bỏ sót thứ GPT thật sự dùng → độ khớp cây thấp ≠ GPT ngẫu nhiên; bản đồ DINOv2 bù phần này.
- Nhãn Andy chỉ 170 box (83 % long scratch) → luật người-LineVue cho lớp ít (crushed 18, deposit 11) yếu.
- Box GPT Hydro có lặp cùng vết qua khung liền nhau (EXP-039 §6) → CV chia theo ảnh, báo thêm số đã gộp theo nhóm vết nếu được.
- Model 7 lớp Hydro (LVL-EXP-010) đã học ảnh Hydro → bản đồ nhìn trên Hydro chỉ để giải thích, không phải số đo độ chính xác.

### Giới hạn gold E3
Không dùng gold E3 / Q4 / `_09` → cờ `CUNG_VIDEO_KHAC_KHUNG` (FID-013 v1.2 §3.3b-5) **không áp dụng**.

## 5. Kết quả
Chạy 2026-11-06 (V0): `run-do` → `run-cay` → `run-ban_do` → `run-rf` → `run-bao_cao`, 0 USD. Số: [cay.json](cay.json) · [cum.json](cum.json) · [dac_diem_trung_vi.json](dac_diem_trung_vi.json) · phần nặng `runs/ALN-EXP-040/` (do.json · ban_do.json · rf.json).
**Kết luận (§13.1): ĐẠT** — khảo sát chạy đủ 5 bước, trả lời được Q1–Q3; kỳ vọng §3.3 đúng 0 / 4 — 1 một phần, 1 không kết luận (§6; sửa 06/11 — xem đính chính).
Box dùng: GPT-Hydro 264 · GPT-LineVue 414 (bỏ 24 box video `_09`) · chuyên gia Hydro 1.050 (7 × 150) · Andy LineVue 163 (bỏ P17 / P19).
**Lệch README (ghi rõ):** bước `rf` model 1 lớp chạy trên box Andy **gồm cả pilot** (model đã học pilot) chứ không chỉ E2 + L01 → bản đồ nhìn của 1 lớp chỉ để giải thích, như model 7 lớp. Đặc điểm "lệch hướng sợi" ra trung vị 8–10° ở **mọi** nhóm → đo hướng sợi bằng box thẳng không phân biệt được, coi như không dùng.

### 5.1 Cây thay thế — đặc điểm đo được giải thích tên / lớp đến đâu (CV 5 fold theo ảnh)
| Cây | Box | Khớp CV | Macro-F1 CV | Đoán toàn lớp đông nhất | Đặc điểm quan trọng nhất |
|---|---|---|---|---|---|
| GPT · LineVue · nhóm tên | 414 | **0,36** | 0,17 | 0,40 | tỉ lệ dài / rộng · dài |
| GPT · Hydro · nhóm tên | 261 | **0,43** | 0,36 | 0,47 | bão hoà màu · bề rộng |
| GPT · chung | 678 | 0,34 | 0,27 | 0,25 | bề rộng (tách theo bộ dữ liệu) |
| **Người · Hydro · 7 lớp chuyên gia** | 1.050 | **0,55** | **0,55** | 0,14 | **dài · độ tối · tỉ lệ** |
| Người · LineVue · lớp Andy | 162 | 0,69 | 0,36 | 0,83 | bề rộng (83 % long scratch) |
→ **Tên GPT không bám theo hình dạng / độ sáng đo được** (cây đoán tên GPT còn kém đoán bừa lớp đông nhất); **lớp chuyên gia Hydro bám rõ** (gấp ~4 lần đoán bừa). Luật cây chuyên gia Hydro (rút gọn, [cay.json](cay.json)): *dài > 258 px và tỉ lệ > 6,8 → long scratch* · *dài ≤ 258, rộng ≤ 69, dài ≤ 96 → broken / welded nhỏ* · *rộng > 69, dài ≤ 167, ít nhám → crushed* · *dài > 258, tỉ lệ ≤ 4,6, không tối → spaced*.

### 5.2 Bản đồ định nghĩa theo số đo (trung vị; rộng × dài px · tỉ lệ dài / rộng)
| Dạng | Người · Hydro | Người · LineVue (Andy) | GPT · LineVue | GPT · Hydro |
|---|---|---|---|---|
| **Xước dài** | long scratch **60 × 786 · 8,9** | long scratch **29 × 176 · 5,0** | scratch **19 × 128 · 5,4** | (scratch 2 box) |
| **Vết ngắn cục bộ** | crushed 69 × 139 · 1,8 | **crushed 21 × 60 · 2,8** | **scrape 29 × 93 · 3,4** · **gouge 33 × 131 · 3,6** · dent 25 × 48 | gouge 43 × 147 · 2,3 |
| **Mảng rộng trên mặt sợi** | deposit 113 × 199 · 1,9 | deposit 41 × 80 · 2,3 | abrasion 84 × 357 · 3,7 · ăn mòn 96 × 445 | abrasion 121 × 439 · 3,8 (box ôm cả bề ngang cáp) |
| **Biến dạng / đứt / xếp sợi** | broken 56 × 239 · 4,3 · bent 81 × 355 · 3,9 · spaced 129 × 444 · 3,3 | — | hư sợi 39 × 158 (14 box) | hư sợi 74 × 156 · 2,1 |
| **Nhiệt** | welded 111 × 157 · 1,4 | welded 1 box | — | — |
Đọc: (1) **crushed của Andy trên LineVue (21 × 60)** trùng cỡ với **scrape / gouge / dent của GPT** (25–33 × 48–131) — đây chính là vùng "vết ngắn cục bộ" mà Hydro không có lớp riêng (crushed Hydro to gấp 3 lần). (2) long scratch LineVue mảnh hơn Hydro ~2 lần, ngắn hơn ~4 lần. (3) Hydro: crushed · welded · deposit đều **gọn** (tỉ lệ < 2) → tách nhau bằng bề mặt (nhám, tối), không bằng hình.

### 5.3 Bản đồ DINOv2 ([figs/ban_do_tsne.png](figs/ban_do_tsne.png) · cụm [figs/cum.png](figs/cum.png))
![t-SNE](figs/ban_do_tsne.png)
Hình cụm vẽ lại theo Andy (*"đánh số ký hiệu thế nào hay là cho cột defect hay class ở ngoài"*): cột trái = số cụm · **tên dạng vết** (Claude đặt khi xem ảnh, V1, Andy sửa — `TEN_CUM` trong `bd.py`) · bộ dữ liệu · 4 thành phần đông nhất; ảnh đánh số 1–8, nhãn cam = tên GPT, xanh = lớp người. Cụm **không đổi** (đọc `runs/ALN-EXP-040/ban_do.json`); 8 ảnh điển hình lấy lại = gần tâm cụm **trên bản đồ 2D** (bản đầu: gần tâm trong không gian DINOv2 — không lưu), lệnh `bd.py --buoc ve_cum` (chỉ vẽ, không tính lại).
- **Hydro và LineVue tách hẳn 2 vùng** (ô dưới trái) — khác miền ảnh rất lớn; GPT và người lẫn nhau trong từng vùng (ô dưới phải).
- LineVue: cụm 3 · 5 · 9 trộn **GPT scratch + scrape + gouge + long scratch của Andy** → về mặt ảnh, 3 tên GPT này **cùng một loại vết**; cụm 8 = GPT abrasion + long scratch Andy (vết to hơn).
- Hydro: cụm 6 = long scratch (99 / 251) · cụm 1 = bent + spaced · cụm 7 = spaced · cụm 0 / 2 / 10 = **welded + crushed + deposit trộn** → nhóm "gọn" khó tách bằng ảnh (khớp §5.2).

### 5.4 RF-DETR nhìn vào đâu (che ô 8 × 8)
- **1 lớp (pipeline v0) trên LineVue** ([figs/rf_hydro1_p23.png](figs/rf_hydro1_p23.png)): 38 / 40 box có điểm; vùng làm điểm tụt khi che **nằm trên box và mép rãnh sợi kề box**; vài box điểm phụ thuộc cả **bu-lông / nền** (vd NL-L01-01-04) → model dựa một phần vào bối cảnh.
- **7 lớp Hydro trên box Hydro** ([figs/rf_hydro7.png](figs/rf_hydro7.png)): lớp RF-DETR = lớp chuyên gia **76 / 99** box (model đã học Hydro → lạc quan); nhầm chính **bent → spaced 7 / 17**; box GPT "hư sợi" → RF-DETR gọi broken 3 · spaced 3 · crushed 2.

![RF-DETR 1 lớp](figs/rf_hydro1_p23.png)

## 6. Đánh giá
| Kỳ vọng §3.3 | Kết quả | Đạt? |
|---|---|---|
| Cây đoán nhóm tên GPT LineVue ≥ 0,6 | 0,36 (< đoán đông nhất 0,40) | ❌ |
| Hydro: abrasion tách theo độ tối / màu | **Đính chính (06/11):** bản đầu ghi "abrasion Hydro tối hơn nền" là **đọc ngược dấu** — `toi` = vành − trong, âm = trong box **sáng hơn** vành. Với box to ôm cả cáp, vành dính **nền xanh tối, nhiều màu** → `toi` / `bao_hoa` đo "box phủ hết bề ngang cáp", **không** đo bề mặt vết | ❓ không kết luận |
| crushed ↔ long scratch khó tách | Hydro: tách được bằng **chiều dài** (crushed 139 vs 786 px); LineVue: crushed 21 × 60 vs long scratch 29 × 176 — tách được theo cỡ nhưng ít mẫu | ❌ (dễ hơn dự đoán) |
| RF-DETR nhìn viền rãnh, không nhìn nền | chủ yếu viền rãnh; một số box dựa cả bu-lông / nền | một phần |

**Trả lời Q1–Q3:**
1. **GPT không có "định nghĩa" nhất quán đo được** cho tên trên LineVue: scratch / scrape / gouge cùng một cụm ảnh, cùng cỡ gần nhau; tên đổi nghĩa giữa 2 bộ. GPT hợp để **tìm vùng**, không hợp để **đặt lớp**.
2. **Người (chuyên gia Hydro) có định nghĩa nhất quán theo hình + bề mặt** (dài · tỉ lệ · tối · nhám). → chuẩn v1 nên xây trên **định nghĩa người + khoảng số đo**, không trên tên GPT.
3. **Vùng "vết ngắn cục bộ" trên LineVue** (Andy gọi crushed, GPT gọi scrape / gouge / dent; ~20–35 px × 50–130 px) là ứng viên lớp **gouge / nick** của RPT-029 — có số đo riêng, khác crushed Hydro (to gấp 3) và khác long scratch (dài gấp 2–3).
4. **Khác miền Hydro ↔ LineVue rất lớn** (DINOv2 tách hẳn) → học thêm nhãn LineVue (RPT-029 B2) là bắt buộc; Hydro chỉ bù lớp LineVue không có.

## 7. Việc tiếp
- Đưa §5.2 (bản đồ số đo) + §6 vào **B1 chuẩn v1** (RPT-029): long scratch · gouge / nick (ứng viên, khoảng cỡ trên) · crushed (biến dạng bẹp — LineVue cần xem lại 18 box Andy) · deposit · nhóm Hydro.
- (Đề xuất, Andy quyết) Andy xem [figs/cum.png](figs/cum.png) cụm 3 / 5 / 9 xác nhận scratch / scrape / gouge LineVue là một loại hay hai.

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-06 | DRAFT — Andy phiên 25 "tìm hiểu thuật toán bên trong gpt … bản đồ định nghĩa … tương tự làm cho rf detr" → "ok"; chờ Andy duyệt README (QĐ 109) |
| v0.1 APPROVED | 2026-11-06 | Andy "duyệt" (phiên 25) → **QĐ 158** ([nguồn](../../docs/records/source/20261106_andy_aln_qd158_duyet_exp040_ban_do_dinh_nghia.md)) |
| v1.0 DONE | 2026-11-06 | Chạy 5 bước, 0 USD · §5–7 + hình |
