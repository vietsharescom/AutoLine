# ALN-EXP-095 — Khảo sát đặc trưng TỔNG QUÁT 8 lớp (deposit trước, rồi 7 lớp) Hydro + LineVue → BẢNG THÔNG SỐ KỸ THUẬT bao hàm cho dữ liệu mới ít ảnh
ID: ALN-EXP-095 | Version: v1.0 | Status: DONE — RIÊNG NGUỒN 8 / 8 (QĐ 260 — Andy "duyet", Tin #1127) | Date: 2026-11-12
Truy vết: SRS-DATA-001 / 002 · QĐ 89 / 92 / 107 / 109 / 119 / 201 / 220 / 227 / 256 / 257 / 258 / **259** · [EXP-094 §3d / §5b](../ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV/README.md) (khuôn đo) · [EXP-067](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) · `configs/tieu_chuan_ky_thuat.yaml` (`chi_tieu` + `bang_loi`) · `scripts/tieu_chuan_v2.py` → `ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx` | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Backlog: **ALN-274** (deposit Hydro) · **ALN-275** (7 lớp còn lại) | Yêu cầu: Andy phiên 40 Tin #1117 · #1119–#1124 — *"autoline phải hiểu đặc tính và nhận dạng label ngay cho dù họ chỉ có vài image … khảo sát lại toàn bộ đặc trưng quét bề mặt mô tả lỗi trích xuất đặc trưng ghi vào thông số kỹ thuật bao hàm cho tất cả. đang làm deposit, sau đó 7 class còn lại"* · *"giao lại cho claude làm việc trên tất cả class còn lại cho đến khi ra được bảng thông số kỹ thuật"*
Loại: **đo + thống kê** — không train, không GPT, không đổi vận hành / B0 · CPU (GPU RTX 2060 chỉ nếu thiếu mask SAM 3) · 0 USD (QĐ 201)

## 1. Mục tiêu (QĐ 259)
Khách MỚI có thể chỉ có vài ảnh, cáp khác đường kính / vật liệu → AutoLine phải nhận dạng lỗi NGAY bằng **thông số kỹ thuật**, không chờ train. Hiện chỉ có 2 nguồn (Hydro sạch, vết nhân tạo · LineVue bẩn, vết tự nhiên). Thí nghiệm này, cho **từng lớp trong 8 lớp**:
1. Đo **đặc tính CÁP** (nền lành) từng đoạn / video — bề rộng sợi, sáng, màu, nhám, coh, bóng.
2. Đo **đặc trưng VẾT** cùng một bộ chỉ tiêu, ở 2 dạng: tuyệt đối và **tương đối nền cùng cáp** (z = (vết − trung vị nền) ÷ MAD nền; cỡ tính bằng sợi).
3. Tìm chỉ tiêu **TỔNG QUÁT** = tách vết ↔ nền (và lớp ↔ lớp gần) trên **CẢ HAI** nguồn, ngưỡng chọn ở nguồn này **áp sang nguồn kia vẫn đúng** (mô phỏng "khách mới").
4. Ghi vào bảng thông số kỹ thuật v2: mỗi lớp — chỉ tiêu chính / phụ · dải Hydro · dải LineVue · **ngưỡng tổng quát** · trạng thái (CHUNG / RIÊNG nguồn / CHƯA).

## 2. Dữ liệu (đã kiểm số trên đĩa 12/11)
| Lớp | Hydro ALN-DS-002 (box · vết · mask seg) | LineVue ALN-DS-003 (nguồn được dùng) |
|---|---|---|
| deposit | 610 · 39 · 181 | EXP-094 v0.4 (431 điểm Andy, task 61) · Andy1011/Deposit |
| long scratch | 515 · 24 · 142 | nhóm Andy v2 (`nhom_andy_v2_20261110.csv`): scratch 265 · gouge 78 |
| crushed | 399 · 29 · 105 | rất ít (QĐ 218) — 420andy V1-8 · Q23 F038 |
| welded strand | 288 · 17 · 69 | 4 (nhóm Andy v2, QĐ 220) |
| spaced strand | 1.309 · 81 · 287 | ~2 ảnh (Andy1011/space strand) |
| bent strand | 163 · 15 · 42 | 0 |
| broken strand | 580 · 31 · 150 | 0 |
| abrasion (lớp LineVue) | — | nhóm Andy 29 + 47 box Andy (EXP-065) |
- Hydro: `data/raw/cableinspect_ad/cable_1|2|3.json` (box) + `cable_n_seg.json` (mask pixel vết — Hydro có HÌNH vết thật).
- **Lọc trùng (QĐ 227):** đơn vị thống kê = **VẾT** (anomaly_id Hydro; vết / video LineVue) — trung vị các khung của vết; bootstrap theo vết.
- **Không dùng** nhãn LineVue v1.5 GT1 / GT2 / GT3 / VALID / train_fit (QĐ 92). Không train → không đụng gold.
- Dùng lại số đo đã có (EXP-065 / 067 / 094, mask SAM 3 kho EXP-065) trước khi đo mới (QĐ 227).

## 3. Cách làm (khuôn EXP-094 v0.4, chạy lần lượt từng lớp)
1. **Vùng vết:** Hydro = mask seg (thiếu mask → lõi box co 15 %); LineVue = khối pixel trong box / quanh điểm Andy như EXP-094.
2. **Nền cùng khung:** cửa sổ cùng cỡ trên mặt cáp, cách mọi box > 2 sợi, **cùng khoảng cách tới mép cáp** với vết (sửa nhiễu v0.4), ≤ 12 / khung, seed 20261112.
3. **Đặc tính cáp:** bề rộng sợi từng khung (cách EXP-044) + trung vị / MAD nền: L* · a* · b* · C* · nhám |Laplace| · coh · cạnh · bóng mịn.
4. **Chỉ tiêu vết** (bảng `chi_tieu` 15 dòng + thêm): L* tb / p10 · tỉ lệ pixel tối / sáng · a* b* C* (tb, p90) · dải tối dọc sợi · nhám · chấm tối nhỏ · sáng nổi · coh · cạnh · bóng mịn · góc so sợi · rộng × dài · diện tích (sợi²) · lệch viền cáp (crushed) — mỗi chỉ tiêu 2 dạng tuyệt đối / tương đối.
5. **Thống kê mỗi lớp:** (a) dải p10–p90 vết vs nền từng nguồn · (b) AUC vết ↔ nền, KTC 95 % bootstrap theo vết · (c) nhất quán = % vết lệch đúng chiều so nền cùng khung · (d) **AUC lớp ↔ lớp gần** (cặp dễ nhầm trong `phan_biet`: deposit ↔ mốc / abrasion / crushed / welded · scratch ↔ abrasion · bent ↔ broken ↔ spaced …) · (e) **chéo nguồn:** ngưỡng Youden chọn trên Hydro → áp LineVue và ngược lại (lớp có ≥ 10 vết ở cả hai) · (f) AUC light ↔ important (Hydro) → chỉ tiêu làm thang mức.
6. **Ghi bảng:** cập nhật `bang_loi` từng lớp (dai_hy · dai_lv · ngưỡng tổng quát · trạng thái) → `python scripts/tieu_chuan_v2.py` sinh lại xlsx → test.
7. **Thứ tự + tự chạy (Andy Tin #1124):** deposit → long scratch → abrasion → crushed → welded → spaced → bent → broken. Claude chạy liền các lớp, **mỗi lớp xong ghi ngay** §5 README này + sổ cái SC + PROJECT_STATUS (QĐ 100 / Andy #659), không chờ giữa lớp. Lớp thiếu dữ liệu LineVue (< 10 vết) → chỉ Hydro, ghi "RIÊNG Hydro — CHƯA kiểm chéo".

## 4. Tiêu chí (khoá trước) — mỗi lớp
| Kết luận | Điều kiện |
|---|---|
| **TỔNG QUÁT** | ≥ 1 chỉ tiêu (dạng tương đối) AUC vết ↔ nền ≥ 0,80 ở CẢ HAI nguồn (cận dưới KTC > 0,70) VÀ ngưỡng chéo nguồn giữ AUC ≥ 0,75 |
| **RIÊNG NGUỒN** | đạt ≥ 0,80 ở một nguồn, nguồn kia < 0,70 hoặc không đủ vết → ghi thước riêng, cờ "khách mới cần kiểm" |
| **CHƯA** | mọi AUC < 0,70 hoặc < 10 vết → ghi lý do + dữ liệu cần thêm |
Chỉ tiêu "đặc trưng" = AUC ≥ 0,70 VÀ nhất quán ≥ 70 % vết (như EXP-094). Kết thúc thí nghiệm = cả 8 lớp có kết luận + bảng v2 sinh lại + báo cáo tổng hợp §6.

## 5. Kết quả (V0 — [thong_ke.json](thong_ke.json) · `runs/ALN-EXP-095/do.json`; code [do_dac_trung.py](do_dac_trung.py) · [thong_ke.py](thong_ke.py) · [ghi_bang.py](ghi_bang.py))
**Đã đo:** 832 khung · 1.370 bản ghi vết → **665 vết** (Hydro 236 · LineVue 429). Hydro 7 lớp; LineVue 4 lớp (deposit 52 · scratch 332 box · abrasion 41 · welded 4) — LineVue **không có** crushed / spaced / bent / broken đủ mẫu.
**Ghi chú chạy (sửa trong lúc chạy, không đổi tiêu chí §4):** lượt 1 LineVue deposit chỉ 13 / 52 vết có nền (ảnh dày box) → nới khoảng cách nền 2 → 1 → 0,5 sợi; chỉ tiêu thưa (chấm tối) MAD ≈ 0 làm z bùng nổ → thang = max(MAD, 0,5 × độ lệch chuẩn). Sau sửa: LineVue deposit 28 / 52 vết có nền (box deposit to, nhiều ảnh không còn chỗ nền cùng cỡ).
**Chéo nguồn:** "ngưỡng chéo giữ AUC ≥ 0,75" đo bằng **độ chính xác cân bằng** (BA) khi lấy ngưỡng Youden của nguồn này áp nguồn kia (một ngưỡng cố định không có AUC).

![bản đồ AUC 8 lớp](figs/ban_do_auc_8_lop.png)
*Cách đọc: mỗi ô = AUC vết ↔ nền cùng video của một chỉ tiêu (hàng) cho một lớp × nguồn (cột); dấu + / − = vết cao / thấp hơn nền; ô vàng–xanh lá ≥ 0,80.*

### 5.1 Kết luận theo §4 — từng lớp
| Lớp | Hydro (vết) — chỉ tiêu mạnh nhất, AUC [cận dưới KTC] | LineVue (vết) — chỉ tiêu mạnh nhất | Chéo nguồn | **Kết luận** |
|---|---|---|---|---|
| **deposit** | 39 — **C\* độ màu ↑ 0,87** [0,79] · C\* p90 0,86 · **coh ↓ 0,81** [0,71] | 52 — **coh ↓ 0,85** [0,75] · cạnh ↑ 0,81 · nhám ↑ 0,79 | **coh**: cùng chiều cả 2, phân bố vết HY ≈ LV (AUC 0,60); BA HY→LV 0,77 · LV→HY **0,72** (< 0,75) | **RIÊNG NGUỒN** (sát TỔNG QUÁT ở coh) |
| **scratch** | 24 — lệch viền ↑ 0,90 · tỉ lệ sáng ↑ 0,83 · nhám ↑ 0,77 | 332 — **cạnh ↑ 0,95** [0,93] · **nhám ↑ 0,95** [0,93] · L\* p10 ↓ 0,78 | nhám cùng chiều; BA HY→LV 0,82 · LV→HY 0,63 (ngưỡng z LineVue quá cao cho Hydro) | **RIÊNG NGUỒN** |
| **abrasion** | — (Hydro không có lớp) | 41 — **cạnh ↑ 0,93** [0,88] · **nhám ↑ 0,90** [0,83] · coh ↓ 0,80 · L\* p90 ↑ 0,80 | — | **RIÊNG LineVue** |
| **crushed** | 29 — **tỉ lệ sáng ↑ 0,92** [0,86] · **nhám ↑ 0,91** [0,81] · cạnh ↑ 0,87 · coh ↓ 0,81 | (1–2 mẫu) | — | **RIÊNG Hydro** |
| **welded** | 17 — **bề rộng dải tối ↑ 1,00** · **coh ↓ 0,99** · tỉ lệ tối ↑ 0,97 · C\* p90 ↑ 0,97 | 4 — nhám / cạnh ↑ 1,00 (4 mẫu, chỉ tham khảo) | — (< 10) | **RIÊNG Hydro** |
| **spaced** | 81 — **tỉ lệ tối ↑ 0,99** · dải tối dọc sợi ↑ 0,99 · L\* p10 ↓ 0,99 · bề rộng dải tối ↑ 0,98 | (~2 ảnh) | — | **RIÊNG Hydro** |
| **bent** | 15 — **bề rộng dải tối ↑ 1,00** · C\* p90 ↑ 0,99 · tỉ lệ tối ↑ 0,98 · L\* p10 ↓ 0,97 | 0 | — | **RIÊNG Hydro** |
| **broken** | 31 — **lệch hướng so sợi ↑ 0,96** [0,91] · C\* ↑ 0,89 · tỉ lệ tối ↑ 0,84 | 0 | — | **RIÊNG Hydro** |
**Kết luận theo §4: TỔNG QUÁT — KHÔNG ĐẠT ở cả 8 lớp; mức đạt = RIÊNG NGUỒN (tương đương MỘT PHẦN). Tổng: 0 / 8 TỔNG QUÁT · 8 / 8 RIÊNG NGUỒN · 0 CHƯA.** Mỗi lớp đều có chỉ tiêu mạnh (AUC ≥ 0,85) **trong nguồn của nó**; chưa lớp nào qua được kiểm chéo nguồn với một ngưỡng cố định.

### 5.2 Đặc tính cáp (nền lành, trung vị theo video)
| Nguồn | Bề rộng sợi (px) | Số sợi ngang dải | Sáng L\* nền | Độ màu C\* nền | Nhám nền | coh nền |
|---|---|---|---|---|---|---|
| Hydro cable 1 (3 video) | 35,2–35,4 (đo được 100 % khung) | 8,4–8,5 | 68,6 | 2,2–2,8 | 4,4–4,7 | 0,84–0,85 |
| Hydro cable 2 | 33,9–34,9 | 8,6–8,8 | 60,6–60,8 | 3,6–4,5 | 5,0–5,5 | **0,59–0,61** |
| Hydro cable 3 | 34,1–34,2 | 8,6–8,7 | 70,2–72,8 | 2,8–3,0 | 5,8–6,2 | 0,82–0,86 |
| LineVue (19 video / thư mục) | 54–70 (đo được chỉ ~20 % khung → dùng bảng EXP-044) | 3,6–5,2 (old_old_video_3: 8,1) | 32–69 | **7,3–11,4** | **1,0–4,7** | 0,82–0,96 |
**Đọc:** Hydro = cáp xám sạch (C\* 2–4), nhiều sợi nhỏ trong khung, nhám cao (ảnh nét); cable 2 vân rối hơn hẳn (coh 0,6) — đúng ý Andy "nhiều loại cáp". LineVue = cáp ngả màu (C\* gấp 3), sợi to gấp ~2 lần, mịn hơn (nhám thấp), sáng thay đổi mạnh giữa video. → Đây là lý do số tuyệt đối không dùng chung được và cần dạng tương đối.

### 5.3 Thang mức (Hydro light ↔ important, AUC)
| Lớp | light / important (vết) | Chỉ tiêu tách mức tốt nhất |
|---|---|---|
| crushed | 24 / 5 | dài / rộng box ↓ 0,94 · rộng box ↑ 0,89 (important gọn và rộng hơn) |
| spaced | 67 / 14 | rộng box ↑ 0,91 · dài box ↑ 0,90 · lệch viền ↑ 0,89 |
| scratch | 17 / 7 | rộng box ↑ 0,86 · lệch viền ↑ 0,79 |
| deposit | 32 / 7 | L\* trung bình ↓ 0,81 (important tối hơn) · cạnh ↓ 0,79 · nhám ↓ 0,78 (mảng đặc, che vân — khớp H-05 Andy) |

### 5.4 Phân biệt lớp ↔ lớp (dễ nhầm, AUC trên z)
| Cặp | Chỉ tiêu tách tốt nhất |
|---|---|
| bent ↔ broken (Hydro) | **lệch hướng so sợi 0,98** (broken cắt xiên) — khớp T2-05 / T2-06 |
| bent ↔ spaced (Hydro) | coh 0,74 · lệch hướng 0,74 — **yếu** |
| crushed ↔ deposit (Hydro) | L\* p90 0,86 · tỉ lệ sáng 0,85 (crushed có mảnh sáng) |
| crushed ↔ scratch (Hydro) | dài box 0,93 · dài / rộng 0,87 (crushed gọn) |
| deposit ↔ welded (Hydro) | dài / rộng 0,85 · tỉ lệ sáng 0,82 · nhám 0,81 |
| abrasion ↔ deposit (LineVue) | L\* p10 0,80 (abrasion sáng hơn) · rộng box 0,75 |
| abrasion ↔ scratch (LineVue) | L\* tb 0,84 · rộng box 0,80 |
| deposit ↔ scratch (LineVue) | rộng box 0,94 · nhám 0,81 (scratch nhám / cạnh hơn) |

### 5.5 Vùng mask pixel (Hydro seg) — so với lõi box
AUC vết ↔ nền khi đo trên **mask seg** thay lõi box: deposit C\* 0,87 → **0,91** · scratch tỉ lệ sáng 0,83 → **0,97** · crushed coh 0,81 → **0,92** · welded coh → 1,00 · broken lệch hướng 0,96. → Vùng đúng hình vết (SAM / mask) làm chỉ tiêu mạnh hơn rõ, nhất là lớp mảnh (scratch).

Hình từng lớp: [deposit](figs/lop_deposit.png) · [scratch](figs/lop_long_scratch.png) · [abrasion](figs/lop_abrasion.png) · [crushed](figs/lop_crushed.png) · [welded](figs/lop_welded_strand.png) · [spaced](figs/lop_spaced_strand.png) · [bent](figs/lop_bent_strand.png) · [broken](figs/lop_broken_strand.png).
![deposit](figs/lop_deposit.png)
*Cách đọc: z so nền cùng video; đỏ = vết Hydro, xám = nền Hydro, xanh = vết LineVue, xám nhạt = nền LineVue. coh (đồng hướng vân) thấp hơn nền ở CẢ HAI nguồn; C\* chỉ Hydro (sơn / keo màu).*

## 6. Đánh giá, bài học — kết luận theo §4 (khoá trước): **8 / 8 RIÊNG NGUỒN, 0 TỔNG QUÁT**
1. **Mỗi lớp có "chữ ký" đo được rất rõ trong nguồn của nó** (AUC 0,85–1,00): spaced / bent = dải tối dọc sợi · broken = lệch hướng so sợi · welded = phá vân (coh thấp) + dải tối rộng · crushed = mảnh sáng + nhám · deposit Hydro = màu (sơn / keo) · scratch / abrasion LineVue = cạnh + nhám. Các chữ ký này **khớp mô tả bản chất** trong bảng (`ban_chat` / `nhin_thay`) → bảng thông số có cơ sở số.
2. **Chưa có ngưỡng dùng chung cho khách mới.** Hai lớp kiểm chéo được (deposit, scratch) đều có chỉ tiêu **cùng chiều** ở cả 2 nguồn (deposit: coh thấp — gần đạt: AUC 0,81 / 0,85, BA 0,77 / 0,72; scratch: nhám cao) nhưng **mức z khác nhau** (vd. scratch nhám z ngưỡng 0,47 Hydro vs 1,03 LineVue — `thong_ke.json`; bản trước ghi nhầm "0,4 / 1,7", CA-046) → **thứ hạng đúng, thang không chuyển được**. Nghĩa là: với khách mới, **hướng chỉ tiêu dùng ngay được, ngưỡng phải hiệu chỉnh bằng vài ảnh của khách** (đúng kịch bản Andy "chỉ có vài image").
3. **Đặc tính cáp khác hẳn giữa 2 nguồn** (§5.2: sợi 35 vs 55–70 px, C\* nền 2–4 vs 7–11, nhám 4–6 vs 1–5) và cả **trong Hydro** (cable 2 coh 0,6) → bước đầu tiên với dữ liệu mới phải là **đo đặc tính cáp** (đã có code: bề rộng sợi + nền) rồi mới so vết.
4. **Vùng đo đúng hình vết quan trọng** (§5.5: mask > lõi box, scratch 0,83 → 0,97) → khi áp vào pipeline nên đo trên mask (SAM 3) chứ không trên box.
5. **Giới hạn:** LineVue thiếu 4 / 7 lớp Hydro (crushed / spaced / bent / broken) → chưa kiểm chéo được; box LineVue = box RPT-030 v3 nhóm Andy (box ≠ vết chính xác; 332 box scratch / 64 ảnh, bootstrap theo vết nên KTC LineVue lạc quan); LineVue deposit chỉ 28 / 52 vết có nền cùng cỡ; gold Hydro chưa chia (ALN-025) → ngưỡng z chỉ **mô tả**, chưa chốt. Hydro deposit là vết nhân tạo (Andy Tin #1118) → C\* là chỉ tiêu RIÊNG Hydro, không dùng cho LineVue.

**Đầu ra đã ghi:** bảng thông số kỹ thuật v2 — nhóm mới **"6 Tổng quát (z)"** (17 chỉ tiêu `z_*`, định nghĩa ở sheet chỉ tiêu) + dòng gốc **T2-Z1** + mỗi lớp ≤ 6 dòng chỉ tiêu EXP-095 (dải Hydro · dải LineVue · ngưỡng z · kết quả chéo) trạng thái **CHỜ ANDY REVIEW** (Tin #1126) · `ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx` sinh lại · sổ cái SC-20261112-20. **KHÔNG** đổi B0 / Stage 1 / ngưỡng vận hành.
**Việc kế đề xuất (chưa làm, cần README + Andy duyệt):** (a) **hiệu chỉnh vài ảnh** — mô phỏng khách mới: lấy k = 1 / 3 / 5 ảnh của nguồn kia để chỉnh ngưỡng z, đo BA còn lại → biết cần bao nhiêu ảnh; (b) đo lại trên mask SAM 3 cho LineVue; (c) Andy review từng đặc tính (sheet 2, trạng thái CHỜ ANDY REVIEW).

## 6b. Đầu ra cuối (kế hoạch)
Bảng thông số kỹ thuật v2 (YAML + xlsx) có cột **ngưỡng tổng quát** cho 8 lớp · báo cáo tổng hợp (hình bản đồ chỉ tiêu Hydro ↔ LineVue mỗi lớp + bảng TỔNG QUÁT / RIÊNG / CHƯA) · sổ cái. **KHÔNG** đổi B0 / Stage 1 / ngưỡng vận hành — áp vào pipeline là QĐ sau.
**Ngoài phạm vi:** gộp dataset deposit AutoLine (định dạng / chia tập) — README riêng sau khi có bảng.

## 7. Kỳ vọng / rủi ro
- Kỳ vọng: deposit chung = L* p10 + coh (LineVue v0.4); scratch chung = cạnh + dài / rộng; bent / broken / spaced chỉ có Hydro → RIÊNG.
- Rủi ro: Hydro vết nhân tạo (keo / sơn — Andy Tin #1118) khác LineVue tự nhiên → nhiều chỉ tiêu màu RIÊNG; LineVue thiếu 3 lớp hình học → kiểm chéo chỉ được 4–5 lớp.

## 8. Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | DRAFT deposit Hydro (Tin #1117 / #1119 / #1120 / #1121) |
| v0.2 | 2026-11-12 | Viết lại theo QĐ 259 (Tin #1122–#1124): 8 lớp · đặc tính cáp + chỉ tiêu tương đối · kiểm chéo nguồn = mô phỏng khách mới · Claude tự chạy lần lượt các lớp sau khi duyệt — chờ duyệt |
| v1.0 | 2026-11-12 | APPROVED (QĐ 260) → chạy 8 lớp: §5 kết quả · §6 kết luận 8 / 8 RIÊNG NGUỒN · bảng v2 nhóm "6 Tổng quát (z)" chờ Andy review |
