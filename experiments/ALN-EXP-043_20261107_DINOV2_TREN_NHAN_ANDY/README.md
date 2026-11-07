# ALN-EXP-043 — Bước 2: DINOv2 trích đặc trưng trên nhãn Andy v3 (678 box GPT · lọc dải cáp · crop sát · mốc = nhãn người) → bản đồ đặc trưng từng lớp cho B1
ID: ALN-EXP-043 | Version: v0.1 | Status: DRAFT | Date: 2026-11-07
Truy vết: SRS-CS-001 (khai báo lớp) · [ALN-RPT-030](../../docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/README.md) (nhãn Andy v3) · [ALN-EXP-042](../ALN-EXP-042_20261106_LOC_NHAN_GPT_NGHI_LAN/README.md) (lần trước, lỗi CA-035) · [ALN-RPT-031](../../docs/records/reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/README.md) · [ALN-RPT-029](../../docs/records/reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) (B1) · CA-035 · QĐ 92 · QĐ 109 | Bước pipeline: 2 · J01
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-043 -- python experiments/ALN-EXP-043_20261107_DINOV2_TREN_NHAN_ANDY/dn.py --buoc <dai_cap|xem|dac_trung|ban_do>` | Phần nặng: `runs/ALN-EXP-043/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-200** | Train? **KHÔNG** (DINOv2 đóng băng, chỉ kNN / tâm) | Chỉ số chính: **kNN đúng lớp Andy (bỏ cùng video / cùng lượt quay)** trên LineVue + Hydro, so với cách crop cũ
Stage: 0

## 1. Mục tiêu
Andy phiên 25: *"tại sao không căn cứ trên đây [bang_quan_sat.html] và dùng dino làm bước 2 tìm đặc trưng"*. Thứ tự Andy đặt (CA-035): **Andy đánh dấu trước → DINOv2 bước 2**. Phần Andy xong phiên 26 (702 / 702, `danh_dau_andy_v3_20261107.csv`).

**Câu hỏi:** khi mốc là **nhãn Andy** (không phải tên GPT) và crop **sát vết, bỏ nền**, đặc trưng DINOv2 có tách được các lớp không? Nhất là trên LineVue: **long scratch ↔ gouge-nick ↔ abrasion (mòn bề mặt)**.
- Tách được → có **bản đồ đặc trưng từng lớp** (ảnh điển hình · ảnh biên · lớp hay lẫn) đưa vào B1 (ALN-195), và kNN dùng để **gợi ý lớp** cho box mới ở Stage 1.
- Không tách được → B1 dựa vào **định nghĩa người + khoảng số đo**, không dựa DINOv2.

## 2. Kết quả trước đây
| Nguồn | Số |
|---|---|
| RPT-031 (mốc = tên GPT, crop vuông rộng) | tâm các nhóm tên GPT LineVue giống nhau cos **0,97–0,99** |
| EXP-042 (mốc = tên GPT) | đánh dấu nghi lẫn **72 %** box → không thu hẹp; gợi ý DINOv2 bị **kẹp / nền** kéo |
| CA-035 | lỗi do Claude dựng: không lọc dải cáp · mốc = tên GPT · crop rộng dính nền · luật số đo sai thứ tự · không xem ảnh trước |
| Andy v3 (RPT-030) so tên GPT | "gouge" 85 → Andy gouge 33 / long scratch 43 · "scrape" 79 → long scratch 40 / gouge 25 · Hydro: Andy = chuyên gia 189 / 206 |

## 3. Kế hoạch + mức ghi trước
### 3.1 Dữ liệu (0 USD, chỉ đọc — đã kiểm khi viết README, V0)
- Nhãn: `danh_dau_andy_v3_20261107.csv` (702 dòng). Toạ độ box: `runs/ALN-EXP-040/do.json` (678 box GPT có toạ độ). 24 box thiếu toạ độ = **đúng 24 box video `_09`** → tự loại (nghiệm thu). 0 box `_14`.
- Bỏ: "không lỗi" (5, GPT báo sai) · "khác (corrosion)" (5, quá ít — chỉ đưa vào hình, không tính số).
- Không dùng gold E3 / Q4 / `_09`, không dùng nhãn / checkpoint LineVue v1.5 (QĐ 92).

| Lớp Andy | LineVue | Hydro |
|---|---|---|
| long scratch | 260 | 19 |
| gouge-nick | 59 | 0 |
| abrasion (mòn bề mặt) | 29 | 2 |
| welded strand | 30 | 25 |
| deposit | 26 | 82 |
| broken strand | 0 | 47 |
| crushed | 0 | 39 |
| spaced strand | 0 | 33 |
| bent strand | 0 | 17 |
| **Tổng tính** | **404** (63 ảnh, 9 video) | **264** (192 ảnh, cáp C01–C03) |

**Bẫy đã thấy:** lớp **trùng với bộ** (gouge-nick chỉ LineVue; broken / crushed / spaced / bent chỉ Hydro) → gộp 2 bộ thì kNN có thể "đúng" chỉ vì nhận ra bộ. Nên **chỉ số chính tính trong từng bộ**; so khác bộ chỉ ở lớp có mặt cả hai (long scratch · welded · deposit).

### 3.2 Cách làm (theo quy tắc CA-035)
1. **Lọc dải cáp trước** (`--buoc dai_cap`): mask dải cáp Qwen + SAM 3 cho 63 ảnh LineVue + 192 ảnh Hydro, dùng lại bước dải cáp như `scripts/stage1_lo.py` (local, 0 USD). Box có tâm ngoài mask giãn 8 px (`configs/stage1_nhap.yaml` `loc_dai_cap_k_px`) → **ghi ra, không âm thầm bỏ** (Andy đã xem từng box). Ảnh không ra được mask → không che nền, gắn cờ.
2. **Crop sát** (`--buoc dac_trung`): box + lề 8 px; điểm ảnh **ngoài dải cáp** tô xám trung bình; giữ tỉ lệ (cạnh dài → 224, đệm xám). DINOv2-small (`models/dinov2_small`, như RPT-031) → **chỉ lấy trung bình các patch nằm trong box** (không lấy cả crop).
3. **Xem ảnh trước** (`--buoc xem`, chạy trước bước 2 đầy đủ): tấm ảnh 6 crop ngẫu nhiên / lớp / bộ (đúng đầu vào DINOv2). Claude **mở xem từng tấm**, ghi vào §5 "đã xem" + lỗi thấy (nền / lệch / cắt mất vết). Sai → sửa crop **trước** khi tính số; không sửa sau khi thấy số.
4. **Mốc = nhãn Andy v3**, không dùng tên GPT.
5. **Đo** (`--buoc ban_do`):
   - **kNN k = 5 (cos)** đoán lớp Andy, **bỏ láng giềng cùng video** (LineVue) / **cùng lượt quay** (Hydro, 7 ký tự đầu, vd `C01_B01`) — tránh khung liền kề gần trùng.
   - Chỉ số chính: **độ chính xác cân bằng** (trung bình recall các lớp) trong từng bộ · ma trận lẫn.
   - **Đường so:** (a) cùng kNN nhưng **crop vuông cũ RPT-031** (đo CA-035 có đáng không) · (b) kNN chỉ trên **số đo** (rộng · dài · dài / rộng, chuẩn hoá) — đo DINOv2 có hơn số đo không · (c) đoán bừa theo tỉ lệ lớp.
   - Cos giữa tâm lớp Andy (so RPT-031 0,97–0,99 của tên GPT).
   - Khác bộ: với long scratch / welded / deposit, láng giềng gần nhất **khác bộ** có cùng lớp không (đặc trưng chung hay đặc trưng bộ).
   - Khoảng số đo (rộng · dài · dài / rộng, trung vị + p10–p90) từng lớp Andy — đầu vào B1. **Không đặt luật cứng** ở thí nghiệm này (bài học thứ tự luật EXP-042).

### 3.3 Đầu ra
- `ket_qua.json` · `ban_do.xlsx` (mỗi box: ID · lớp Andy · bộ · kNN đoán · 5 láng giềng · khoảng cách tới tâm lớp · số đo · trong dải cáp?) — **box Andy gán khác kNN xếp trước** để Andy xem lại nếu muốn (không bắt buộc).
- Hình: `figs/xem_<bộ>_<lớp>.png` (đầu vào DINOv2, bước 3) · `figs/ban_do_<bộ>.png` (mỗi lớp: 6 ảnh gần tâm nhất = **điển hình**, 6 ảnh xa tâm / bị đoán sai = **biên**) · `figs/lan_<bộ>.png` (ma trận lẫn) · `figs/so_do.png` (khoảng số đo từng lớp).
- Báo cáo §5 / §6 + sổ cái cùng lượt.

### 3.4 Kỳ vọng (ghi trước)
| # | Kỳ vọng | Ngưỡng |
|---|---|---|
| K1 | LineVue 5 lớp: độ chính xác cân bằng kNN (crop sát) | **≥ 0,50** (đoán bừa 0,20) |
| K2 | Hydro 7 lớp: độ chính xác cân bằng kNN | **≥ 0,50** (đoán bừa ~0,14) |
| K3 | Crop sát hơn crop vuông cũ (cùng kNN) | **+0,05** trở lên ở LineVue |
| K4 | DINOv2 hơn số đo (đường so b) | **+0,05** trở lên ở ít nhất 1 bộ |
| K5 | gouge-nick recall (LineVue) | **≥ 0,40**; lẫn chủ yếu sang long scratch |
| K6 | cos tâm lớp Andy LineVue | **< 0,97** (thấp hơn tâm tên GPT RPT-031) cho ít nhất cặp long scratch ↔ gouge-nick |

Đọc kết quả:
- K1 + K3 đạt → DINOv2 (crop sát) dùng được để **gợi ý lớp** + bản đồ cho B1.
- K1 không đạt nhưng K4 thấy số đo ≥ DINOv2 → B1 dựa vào **số đo + định nghĩa người**.
- Cả hai thấp → các lớp LineVue này **không tách được bằng hình đơn** → B1 xét gộp (vd gouge-nick vào long scratch, như RPT-029 §2.1 đã dự phòng).
- Trái kỳ vọng ghi đúng số ra, không chỉnh ngưỡng sau khi thấy số.

### 3.5 Chi phí · thời gian
0 USD · GPU local: dải cáp 255 ảnh (Qwen + SAM 3) ~10–20 phút + DINOv2 vài phút · < 1 phiên. Andy: xem hình bản đồ ~15 phút (không bắt buộc sửa nhãn).

## 4. Rủi ro / giới hạn
- Lớp ít mẫu (abrasion 29, bent 17) → recall dao động lớn; ghi số box kèm mỗi tỉ lệ.
- LineVue chỉ 9 video, long scratch chiếm 64 % → dùng **độ chính xác cân bằng**, không dùng độ chính xác thường.
- Box là box **GPT** (Andy xác nhận lớp, không vẽ lại) → box rộng / lệch còn dính một phần nền; che ngoài dải cáp giảm được, không hết.
- Nhãn Andy 1 lần, chưa đo đồng thuận lặp → "sai" của kNN có thể là nhãn khó; xếp các box này trước trong Excel cho Andy xem.
- Mask dải cáp trên Hydro chưa chạy bao giờ (V1 — mới chạy trên LineVue); nếu hỏng trên Hydro → không che nền Hydro, ghi rõ.

### Giới hạn gold E3
Không dùng gold E3 / Q4 / `_09` (24 box `_09` tự loại vì không có toạ độ) → cờ `CUNG_VIDEO_KHAC_KHUNG` (FID-013 v1.2 §3.3b-5) **không áp dụng**.

## 5. Kết quả
(chưa chạy — chờ Andy duyệt README này)

## 6. Đánh giá
(sau khi chạy)

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-07 | DRAFT — Andy phiên 27 "ALN-200"; chờ Andy duyệt chính README này (QĐ 109) |
