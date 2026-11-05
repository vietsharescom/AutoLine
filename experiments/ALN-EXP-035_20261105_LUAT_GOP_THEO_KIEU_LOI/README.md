# ALN-EXP-035 — Luật gộp nháp theo kiểu lỗi (thay "nhận mọi box GPT"): GPT lặp cho box Hydro không thấy · gộp box vụn · lọc ngoài dải cáp · nối box dọc vết (ALN-174)
ID: ALN-EXP-035 | Version: v1.0 | Status: DONE | Date: 2026-11-05
Truy vết: SRS-S1-004 · SRS-CS-006 · QĐ 119 (công người) · QĐ 130 (Đ3 vào kế hoạch) · QĐ 133 (quy ước vẽ Q1–Q4) · [ALN-EXP-033](../ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/README.md) v1.1 §5.7 ý 1, 2, 5 · [ALN-EXP-034](../ALN-EXP-034_20261104_VET_DAI_Q4/README.md) v1.1 §6 (c) · [ALN-EXP-032](../ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) v1.0 (cấu hình khoá QĐ 125) · ALN-EXP-021 V3 (nối dọc sợi đã hỏng — §1.2) | Bước pipeline: 8 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-035 -- python experiments/ALN-EXP-035_20261105_LUAT_GOP_THEO_KIEU_LOI/lg.py --buoc chon` rồi `--buoc xac_nhan` | Phần nặng: `runs/ALN-EXP-035/`
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-174** | Train gộp nguồn? **KHÔNG** (không train, không gọi API, chỉ dự đoán / lượt GPT đã lưu) | Chỉ số chính: **P @ IoU 0,5** + **box cần xoá / ảnh** (N3), giữ **R @ 0,5** không giảm quá ngưỡng (§5)
Stage: 0

<!-- Andy phiên 21 (04–05/11): QĐ 130 (Đ3 vào kế hoạch) → "kế hoạch phát sinh để sau. tiếp tục theo plan". DRAFT — chạy chỉ sau khi Andy APPROVE chính README này (QĐ 109). -->

## 1. Mục đích
Luật gộp U2 hiện tại **nhận mọi box GPT** rồi thêm box Hydro 1 không trùng. EXP-033 (E3, định tính 5 ảnh) cho thấy hai nguồn sai **theo hai kiểu khác nhau** và U2 cộng cả hai:
- GPT vẽ box trên ảnh **không có vết** (ảnh sạch, chỗ sáng / tối) — Hydro 1 không thấy gì ở đó.
- Hydro 1 vẽ **nhiều box vụn** quanh một vết to.
- Có box nằm **ngoài dải cáp**.
- EXP-034: 82 % box "kéo sửa" nằm trên vết dài — máy chia một vết thành nhiều box ngắn.
Và U2 thêm ~12 box mỗi vết khớp thêm so với GPT một mình (EXP-033 §5.7 ý 1).

Câu hỏi: **luật gộp nào giảm box người phải xoá / sửa mà không mất vết**?

### 1.2. Vì sao thử lại "nối box dọc vết" (đã hỏng ở EXP-021 V3)
EXP-021 V3 nối dọc sợi → P 0,05, vì nhãn pilot **vẽ từng đoạn** (Andy). EXP-034 cho thấy chính quy ước vẽ từng đoạn làm phép nối bị chấm thấp, và **QĐ 133 Q1** đã đổi quy ước sang "1 box / vùng vết liền mạch" (như Hydro). → Thử lại **có lý do mới**, nhưng nhãn hiện có (pilot, Q4) vẫn vẽ theo quy ước cũ → luật (d) chỉ đánh giá được bằng **C2 (độ phủ)**; đánh giá thật cần nhãn QĐ 133 (ALN-175, để sau).

## 2. Đầu vào (khoá, không đổi)
- **Chọn luật — pilot 23 ảnh** (25 − P17 / P19, QĐ 114): dự đoán **kiểm chéo** RF-DETR Hydro 1 (`tp.rf_cv`, seed 0 / 1) · GPT v2.3 3 lượt (`goi_lv_v23.jsonl` + `runs/ALN-EXP-032/goi_lv_v23_3luot.jsonl`) · nhãn pilot T11 b3 (sha `91c6fae6…`) · mask dải cáp EXP-019. Như EXP-032 bước 2 (chọn trên pilot).
- **Xác nhận một lượt — Q4 30 ảnh**: dự đoán đã lưu EXP-032 (`p23_hydro1_s{0,1,2}` · GPT 3 lượt) · nhãn Q4 sha `a5a13fa8…` · ghi sổ đọc Q4.
- **Gold E3: không đọc.**
- Thước: `score.py` FID-000 v0.9 (`so_chinh_nhap` · `fp_ba_loai`) + C2 (EXP-034 `vd.py`).

## 3. Cách làm
**3.1 Các luật (bật / tắt từng cái, khoá trước):**
| # | Luật | Nhắm vào |
|---|---|---|
| (a) | Box GPT **không có box Hydro 1 gần** (IoMin < 0,3 với mọi box Hydro thô ≥ cổng) → chỉ giữ nếu **GPT lặp ≥ 2 / 3 lượt** | GPT vẽ trên chỗ không có vết |
| (b) | Box Hydro 1 **nằm trong / chồng** box GPT (IoMin ≥ 0,5) → bỏ box Hydro (giữ GPT) — như U2; **thêm**: các box Hydro chồng nhau IoMin ≥ 0,3 trong cùng vùng → giữ box điểm cao nhất | box vụn Hydro quanh vết to |
| (c) | Bỏ box có tâm ngoài mask dải cáp giãn 8 px | box ngoài cáp (đã có trong cấu hình khoá QĐ 125) |
| (d) | **Nối box dọc vết**: 2 box cùng trục dài (lệch góc ≤ 10°), cách nhau dọc trục ≤ 1 cạnh ngắn, chồng ngang ≥ 50 % → gộp 1 box bao | máy chia vết dài thành đoạn (EXP-034) |
Cấu hình đo: U2 gốc · khoá QĐ 125 · từng luật (a)–(d) thêm vào khoá · tổ hợp (a)+(b)+(c) · (a)+(b)+(c)+(d). **Tối đa 7 cấu hình** — không dò ngưỡng.

**3.2 Chọn (pilot):** chấm mỗi cấu hình trên pilot (2 seed): P @ 0,5 · R @ 0,5 · box cần xoá / ảnh · box kéo sửa / ảnh · C2 R / P. Chọn **1 cấu hình** theo luật §5 — **trước khi** nhìn Q4.

**3.3 Xác nhận (Q4, một lượt):** chấm **chỉ** cấu hình đã chọn + U2 gốc + khoá QĐ 125, 3 seed. Không đổi lựa chọn sau khi xem Q4.

**3.4 Hình:** bảng / biểu đồ loại box (TP · kéo · trùng · xoá) theo cấu hình; ảnh thật trước / sau luật trên 3 ảnh Q4.

## 4. Kết quả (chạy 2026-11-05, `run_exp` COMPLETED — chọn `run-20261105t005008z-31fab0` · xác nhận `run-20261105t005018z-3e590e` · [chon.json](chon.json) · [xac_nhan.json](xac_nhan.json))
0 USD, CPU. "Cần xoá" = `fp_xoa` + `fp_trung` (N3). Không đọc gold E3; Q4 đọc 1 lần (sổ `runs/ALN-EXP-035/so_doc_q4.jsonl`).

![Kết quả](figs/f1_ket_qua.png)
*Cột: box cần xoá (đỏ) + box kéo sửa (tím) mỗi ảnh; đường: R @ 0,5 (xanh) và R ghép tâm (xám). ★ = cấu hình chọn trên pilot.*

### 4.1. Chọn trên pilot (23 ảnh, kiểm chéo seed 0 / 1)
| Cấu hình | R @ 0,5 | R tâm | P @ 0,5 | Box / ảnh | **Cần xoá / ảnh** | Kéo / ảnh | C2 R / P |
|---|---|---|---|---|---|---|---|
| U2 gốc | 0,401 | 0,783 | 0,165 | 8,3 | 4,54 | 2,24 | 0,61 / 0,33 |
| **Khoá QĐ 125** (mốc) | 0,395 | 0,750 | 0,221 | 6,1 | 2,70 | 1,96 | 0,56 / 0,39 |
| Khoá + (a) GPT lặp chỉ khi Hydro không thấy | 0,382 | 0,750 | 0,206 | 6,3 | 2,93 | 1,98 | 0,54 / 0,36 |
| Khoá + (b) gom box vụn Hydro | 0,395 | 0,750 | 0,220 | 6,2 | 2,74 | 1,93 | 0,56 / 0,39 |
| **Khoá + (d) nối box dọc vết ★** | 0,388 | 0,717 | **0,250** | 5,3 | **2,30** | 1,59 | 0,54 / 0,40 |
| (a)+(b)+(c) | 0,382 | 0,750 | 0,205 | 6,4 | 2,98 | 1,96 | 0,54 / 0,36 |
| (a)+(b)+(c)+(d) | 0,368 | 0,724 | 0,228 | 5,6 | 2,52 | 1,65 | 0,53 / 0,37 |
Cả 7 cấu hình hợp lệ theo giới hạn R (§5) → chọn **Khoá + (d)** (cần xoá thấp nhất, −15 % so với khoá).

### 4.2. Xác nhận một lượt trên Q4 (30 ảnh, 3 seed)
| Cấu hình | R @ 0,5 | R tâm | P @ 0,5 | Box / ảnh | **Cần xoá / ảnh** | Kéo / ảnh | C2 R / P |
|---|---|---|---|---|---|---|---|
| U2 gốc | 0,170 | 0,818 | 0,049 | 6,4 | 3,08 | 2,92 | 0,50 / 0,37 |
| Khoá QĐ 125 (mốc) | 0,164 | 0,776 | 0,060 | 5,0 | 2,10 | 2,57 | 0,44 / 0,40 |
| Khoá + (d) ★ | 0,139 | 0,721 | 0,060 | 4,4 | **1,91** | 2,13 | 0,39 / 0,35 |
→ Cần xoá giảm **9,0 %** (cần ≥ 20 %), R @ 0,5 −0,024 (≤ 0,03) → **KHÔNG ĐẠT**.

## 5. Tiêu chí (khoá trước khi chạy)
- **Chọn trên pilot:** cấu hình có **box cần xoá / ảnh thấp nhất** mà **R @ 0,5 không giảm quá 0,03** và **R ghép tâm không giảm quá 0,05** so với khoá QĐ 125; hoà → ít luật hơn.
- **Xác nhận Q4 — ĐẠT** khi cấu hình chọn so với khoá QĐ 125: box cần xoá / ảnh **giảm ≥ 20 %** **và** R @ 0,5 giảm ≤ 0,03 (trung bình 3 seed). Không đạt → giữ cấu hình khoá QĐ 125 cho Stage 1.
- Luật (d) báo thêm C2; không dùng C2 để chọn (đổi thước).
- **Kết luận (sau khi chạy, §4.2):** **KHÔNG ĐẠT** — cấu hình chọn (Khoá + (d)) chỉ giảm 9 % box cần xoá trên Q4 → **giữ cấu hình khoá QĐ 125** cho Stage 1; configs/stage1_nhap.yaml không đổi.

## 6. Đánh giá
1. **Không luật gộp mới nào đạt mốc** → Stage 1 giữ cấu hình khoá QĐ 125 (`configs/stage1_nhap.yaml` không đổi).
2. **(a) và (b) không giúp** trên pilot (cần xoá tăng hoặc ngang): box GPT "đơn độc" mà Hydro cũng thấy gần đó vẫn phần lớn là sai; box vụn Hydro đã bị U2 / top 7 loại phần lớn. → không theo hướng này nữa.
3. **(d) nối box dọc vết** là luật duy nhất có tác dụng: pilot −15 % cần xoá, P @ 0,5 0,22 → 0,25; Q4 chỉ −9 % và **R ghép tâm giảm 0,055** — nối cả những box thuộc hai vết khác nhau (box bao to, tâm rơi ra ngoài vết). Nhãn pilot / Q4 vẽ theo quy ước cũ (trước QĐ 133) nên (d) còn bị chấm thiệt; đánh giá lại (d) khi có nhãn theo QĐ 133 (ALN-175, để sau).
4. **Pilot lạc quan hơn Q4** (như EXP-032): chọn trên pilot, giảm trên Q4 chỉ còn ~một nửa → chọn trên pilot rồi xác nhận một lượt là đúng cách; không chỉnh luật sau khi xem Q4.
5. **Bài học / hướng tiếp:** box cần xoá trên Q4 vẫn ~2 / ảnh với mọi luật gộp — giới hạn nằm ở **nguồn box** (GPT / Hydro 1 tìm vùng), không ở cách gộp. Việc kế theo kế hoạch: EXP-029 / 030 (lớp, mask) và Stage 1 lô thật để có thêm nhãn → train (Stage 2, ALN-152).

## 7. Giới hạn
### Giới hạn gold E3
Không đọc gold E3. Pilot và Q4 cùng lượt quay với E3 (khác cụm khung) → `CUNG_VIDEO_KHAC_KHUNG`; không phải kiểm định độc lập theo video.

### Giới hạn khác
- Pilot 23 ảnh / Q4 30 ảnh → xu hướng. Q4 đã dùng ở EXP-032 / 034 → đây là lần đọc Q4 thứ 3 (sổ `so_doc_q4.jsonl` + EXP-032); nếu Q4 được chốt làm thước cho EXP-029 / 030 thì nên dừng chọn luật trên Q4 sau EXP-035.
- Nhãn pilot / Q4 vẽ theo quy ước cũ (trước QĐ 133) → luật (d) bị chấm thiệt (§1.2).
- Không đo giờ người — "box cần xoá / ảnh" là ước lượng công; số giờ thật = Stage 1 / EXP-031.

## 8. Câu hỏi cho Andy
1. **Duyệt README v0.1 để chạy** (0 USD, CPU vài phút)? — khuyến nghị: **duyệt**.
2. Mốc xác nhận: **giảm ≥ 20 % box cần xoá, R @ 0,5 giảm ≤ 0,03**? — khuyến nghị: **giữ**.
3. Cấu hình ĐẠT → thay `configs/stage1_nhap.yaml` cho lô Stage 1 sau (sha mới, lô mới)? — khuyến nghị: **có**.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-05 | Chạy (QĐ 134): chọn trên pilot = Khoá + (d) (−15 % cần xoá) · xác nhận Q4: −9 % → **KHÔNG ĐẠT** → giữ cấu hình khoá QĐ 125 · §4 + hình `f1_ket_qua.png` · §6 đánh giá |
| v0.1 DRAFT → **APPROVED** | 2026-11-05 | Bản đầu (ALN-174 · QĐ 130 Đ3 · EXP-034 §6 (c) · Andy "tiếp tục theo plan", phiên 21) → **QĐ 134** (Andy "Duyệt, chạy"). [Nguồn](../../docs/records/source/20261105_andy_aln_qd134_exp035_q4_thuoc_exp029_030.md) |
