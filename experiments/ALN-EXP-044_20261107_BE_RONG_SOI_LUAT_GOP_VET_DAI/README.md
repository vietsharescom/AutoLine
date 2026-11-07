# ALN-EXP-044 — Khảo sát bề rộng sợi + luật gộp vết dài QĐ 133 Q1 bằng code (hậu xử lý nháp): quét khe gộp 0,5 / 1,0 / 1,5 / 2,0 sợi → precision · recall · công người
ID: ALN-EXP-044 | Version: v1.0 | Status: DONE | Date: 2026-11-07
Truy vết: SRS-CS-004 (VLM / detector tìm vùng) · [FID-014](../../docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) v1.6 §3.14 (QĐ 133 Q1–Q5) · [ALN-EXP-034](../ALN-EXP-034_20261104_VET_DAI_Q4/README.md) (82 % box kéo sửa nằm trên vết dài) · [ALN-EXP-033](../ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/README.md) (E3: 47 box kéo sửa · 59 cần xoá) · QĐ 161 (LineVue IoU 0,3 chính) · QĐ 162 (v0.1 duyệt) · QĐ 109 | Bước pipeline: 5 (Good enough? — chất lượng nháp) · J05
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-044 -- python experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/gv.py --buoc <soi|hoc|q4>` | Phần nặng: `runs/ALN-EXP-044/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-201** | Train? **KHÔNG** | Chỉ số chính: **thao tác người / ảnh** và **P / R @ IoU 0,3** (QĐ 161) của nháp sau luật gộp, mức khe chọn trên phần học → chấm Q4 một lần
Stage: 0

## 1. Mục tiêu
Andy phiên 27: *"thậm chí khoảng cách của 2 vết theo quy ước là 1 sợi thì tách box. nhưng chưa làm được"* → *"ok"*. Sau đó Andy đề nghị: *"Tôi sẽ đo 0.5 / 1.0 / 1.5 / 2.0 strand rồi xem Precision · Recall · Workflow effort thay đổi thế nào"* → *"ok"*.

Quy ước **QĐ 133 Q1** (FID-014 §3.14): hai đoạn vết cách nhau ≤ 1 bề rộng sợi thì vẽ 1 box; xa hơn thì tách. Luật chưa ai áp được. Thí nghiệm này:
- biến Q1 thành **code chắc chắn** (gộp box nháp);
- **quét khe gộp** để biết gộp mạnh / yếu thì precision, recall và công người đổi thế nào;
- chọn **một mức** ghi vào quy ước vẽ (cho người và máy), dưới dạng "X sợi = Y px" trong hồ sơ khách.

Bối cảnh: TP thấp kéo precision xuống. Trên E3 có 47 box nằm đúng chỗ nhưng sai hình (EXP-033).

## 2. Kết quả trước đây
| Nguồn | Số |
|---|---|
| EXP-033 (E3, U2) | 142 box: 23 khớp @ 0,5 · **47 kéo sửa** · 59 cần xoá · 11 bất định |
| EXP-034 (Q4) | 82 % box kéo sửa (U2) nằm trên vết dài; vết ngắn R @ 0,5 cũng chỉ 0,27 → vết dài **không phải nguyên nhân duy nhất** |
| Nhãn Andy v3 (RPT-030) | long scratch LineVue rộng trung vị 25 px · dài 144 px (≈ 0,3 × 1,9 sợi) |
| **Bề rộng sợi đã đo trước** (Andy: "trước đây đã đo") | **Hydro ~33 px** (EXP-000: p25–p75 32–34, đo được 64 % / 200 ảnh; theo cáp 31 / 36 / 35,5 px — LVL-DEC-001). **LineVue 72–78 px** (LVL bản thử 18 / 20 ảnh, khớp 73,5 cũ — V0 ở LVL, không theo video). EXP-000 LineVue chỉ đo được 5 / 200 ảnh (57 px, INCONCLUSIVE). Cáp LineVue có 3 cỡ (dải ~140 / ~265–310 / ~465–476 px) |
| E3 vs Q4 (cùng người vẽ) | cạnh dài trung vị ~145 vs ~292 px — cách gộp của người chưa ổn định |

## 3. Kế hoạch + mức ghi trước
### 3.1 Khảo sát bề rộng sợi (`--buoc soi`) — Andy: "không dùng ngưỡng cố định theo pixel · phải khảo sát"
Khe gộp tính **theo sợi**, không theo px cố định. **Lý do (Andy, nguyên văn):** *"Camera khác là hỏng, Khách mới khác LineVue là hỏng, Hydro đang dùng tư duy theo sợi"* — px cố định gãy khi đổi camera / khoảng cách / khách; chuẩn chuyên gia Hydro (bảng S1) định nghĩa theo bề rộng sợi → luật gộp cũng phải theo sợi để dùng được cho chuẩn chung. Bề rộng sợi **khảo sát trên chính các ảnh dùng** (pilot 25 + Q4 30):
1. **Máy đo từng ảnh:** trong mask dải cáp Qwen + SAM 3 đã lưu (`runs/ALN-EXP-019/dai_cap/` cho pilot · `runs/ALN-EXP-032/q4/dai_cap/` cho Q4), lấy nhiều đường cắt **vuông góc trục cáp**, tính chu kỳ lặp độ sáng (tự tương quan) → chu kỳ ≈ bề rộng 1 sợi. Ghi kèm bề rộng dải cáp (px) và **số sợi nhìn thấy ≈ dải ÷ sợi**. Ảnh không ra đỉnh rõ → "không đo được", không đoán.
2. **Gộp theo video:** trung vị các ảnh cùng video → `soi_px[video]`; báo p25–p75 và số ảnh đo được.
3. **Đối chiếu số cũ:** LineVue 72–78 px (LVL) · dải cáp 3 cỡ. Video lệch > ± 15 % so 72–78 px **không tự sửa** — đưa vào bước 4.
4. **Andy xác nhận:** mỗi video, Claude vẽ thước "1 sợi = N px" lên 1 khung → Andy xác nhận / sửa (~10 phút, ~12 video). **Số Andy xác nhận là số dùng** (V2). Video máy không đo được → Andy đo tay trên khung đó.
5. Ra `soi_px.json` {video: px, nguồn: máy / Andy, số ảnh, p25–p75} + hình `figs/soi_theo_video.png`. Khoá sha trước bước `hoc`.

**Mức khe quét (theo sợi của từng video):** 0 (không gộp — đường cơ sở) · **0,5 · 1,0 · 1,5 · 2,0 sợi** → px = mức × `soi_px[video]`.

Hydro (~33 px / sợi, EXP-000) không đo trong EXP này (không có nháp Hydro cùng dạng); áp sau theo cùng cách.

### 3.2 Dữ liệu (0 USD, chỉ đọc)
- **Phần học — để CHỌN mức:**
  - pilot T11 25 ảnh / 82 vết (nhãn Andy vẽ mù, thước E1);
  - nháp U2 = GPT v2.3 (E1) ∪ RF-DETR Hydro 1 lớp **out-of-fold**: `runs/ALN-EXP-022/preds/hydro1_f{1,2,3}_last.json` + `runs/ALN-EXP-026/preds/hydro1_s0_f{4,5}_last.json` (seed 0) · `runs/ALN-EXP-026/preds/hydro1_s1_f{1..5}_last.json` (seed 1);
  - gộp U2 như EXP-027 (`s0.gop_u2`).
- **Thước — chấm MỘT LẦN mức đã chọn:**
  - Q4 30 ảnh: nhãn `runs/ALN-135/cvat/q4_khoa_20261104.json` (sha `a5a13fa8…`);
  - nháp U2 từ dự đoán đã lưu EXP-032 (`runs/ALN-EXP-032/q4/preds/p23_hydro1_s{0,1,2}.json` + GPT v2.3 lượt 0);
  - mask dải cáp `runs/ALN-EXP-032/q4/dai_cap/` (lấy trục cáp).
- **Không dùng:** gold E3 · `_09` · nhãn LineVue v1.5 (QĐ 92). L01 **không dùng để chọn** (nhãn L01 sinh từ sửa nháp → thiên về nháp); chỉ xem ảnh minh hoạ.

### 3.3 Luật gộp (`src/autoline/gop_vet_dai.py`, test viết trước)
- **Trục cáp:** từ mask dải cáp (LineVue cáp dọc; ảnh không có mask → dùng trục dọc ảnh, gắn cờ).
- **Khe tính theo sợi:** ngưỡng px = mức × `soi_px` của **video chứa ảnh** (§3.1).
- **Gộp 2 box** nếu cả hai điều kiện:
  - phần chồng **vuông góc trục cáp** ≥ 50 % bề rộng box hẹp hơn;
  - **khe dọc trục cáp ≤ mức khe**.
- Kết quả gộp = box bao. Lặp tới khi không gộp thêm. Không xét lớp (nháp chưa có lớp). Box xoay → bỏ qua, gắn cờ.
- **Không tách** box (cần mask vết — ngoài phạm vi).
- Test (đỏ trước): đo sợi trên ảnh tổng hợp có chu kỳ biết trước (vd 40 / 75 px) → sai ≤ 5 % · khe = mức − 1 → gộp · khe = mức + 1 → không · chồng ngang < 50 % → không · chuỗi 3 box → 1 · box xoay → bỏ qua · mức 0 → không đổi gì.

### 3.4 Đo — mỗi mức (`--buoc hoc` trên pilot; `--buoc q4` trên Q4)
1. **Precision / Recall / F1:** @ IoU **0,3 (chính)** · @ 0,5 · ghép tâm. Ghép 1–1 như EXP-027 / 033.
2. **Công người (ước theo thao tác, chưa phải giờ):** chia box nháp theo FID-000 N3 như EXP-033:
   - **giữ** (khớp @ 0,3);
   - **kéo sửa** (tâm trong vết chưa khớp);
   - **xoá** (cần xoá / trùng);
   - **vẽ thêm** (vết sót).

   Thao tác / ảnh = kéo sửa + xoá + vẽ thêm. Báo riêng từng loại.
3. **Khớp cách người vẽ:** trong nhãn người, đếm cặp box cùng trục, khe ≤ mức mà vẫn tách riêng (vi phạm luật ở mức đó). Chỉ gắn cờ, không sửa nhãn.
4. **Theo video:** báo P / R / thao tác theo từng video (bắt video cáp nhỏ bị gộp quá tay).
5. Số box / ảnh trước ↔ sau.

### 3.5 Luật chọn mức (ghi trước — chỉ trên phần học, trung bình seed 0 / 1)
- Chọn mức có **ít thao tác người / ảnh nhất**, với điều kiện **R @ 0,3 không giảm quá 0,02** so với mức 0 (không gộp).
- Hoà (chênh thao tác < 0,1 / ảnh) → chọn mức **gần 1,0 sợi** (đúng QĐ 133).
- Không mức nào giảm thao tác ≥ 0,1 / ảnh so với mức 0 → kết luận **"gộp không giúp"**; vẫn chấm Q4 mức 1,0 để mô tả.
- **Q4 chấm 1 lần mức đã chọn** (3 seed, báo trung bình + min–max). Bốn mức trên Q4 chỉ in để **mô tả đường thay đổi**, không dùng để chọn (E11).

### 3.6 Luật đọc kết quả Q4 (mức đã chọn so mức 0)
| Kết quả | Đọc | Việc tiếp |
|---|---|---|
| Thao tác / ảnh giảm ≥ 0,1 và R @ 0,3 không giảm quá 0,02 | luật gộp giúp người | đề xuất QĐ: đưa luật + mức vào hậu xử lý pipeline v0 (sha cấu hình mới) và vào quy ước vẽ QĐ 133 ("X sợi = Y px" LineVue) |
| P tăng nhưng R giảm > 0,02 | gộp quá tay | xem ảnh cặp gộp sai → EXP mới |
| Không đổi | sai hình không do khe gộp | luật tách (cần mask vết) · quy ước vẽ trong B1 |
| Nhãn người vi phạm luật ở mức đã chọn ≥ 10 % cặp cùng trục | chính thước chưa theo luật | đưa vào B2d (vẽ lại thước v1) |
Số chỉ mô tả (pilot 25 ảnh, Q4 30 ảnh, 1 người vẽ); không dựng KTC.

### 3.7 Chi phí · thời gian
0 USD · CPU vài phút · Claude < 1 phiên · Andy: không cần thao tác khi chạy; xem kết quả + danh sách vi phạm (tuỳ).

## 4. Rủi ro / giới hạn
- Cáp LineVue sợi **xoắn** → chu kỳ đo vuông góc trục có thể lệch bề rộng sợi thật; vì vậy Andy xác nhận từng video.
- Một số ảnh không có mask / không ra đỉnh → video ít ảnh đo được → dựa vào Andy đo tay.
- Nhãn pilot vẽ **trước** QĐ 133 → mức chọn trên pilot phản ánh cách vẽ cũ của Andy.
- Chỉ gộp, không tách → chỉ sửa được một phần lỗi hình.
- Thao tác là số đếm, không phải giờ (giờ thật: Kinectrics).
- Q4 cùng lượt quay với pilot (QĐ 134, deployment-shift chưa kiểm).

### Giới hạn gold E3
Không dùng gold E3 / `_09` → cờ `CUNG_VIDEO_KHAC_KHUNG` (FID-013 v1.2 §3.3b-5) **không áp dụng**. Q4 cùng lượt quay với pilot, khác cụm khung.

## 5. Kết quả
Chạy 2026-11-07 (V0, 0 USD, CPU; `RUN_INFO*.json`). Số: [soi_px.json](soi_px.json) (khoá sha `1f26bfb6…`) · [hoc_ket_qua.json](hoc_ket_qua.json) · [q4_ket_qua.json](q4_ket_qua.json). Code: `src/autoline/be_rong_soi.py` + `tests/test_be_rong_soi.py` (19 test, viết trước).
**Kết luận (§13.1): ĐẠT** — luật gộp 0,5 sợi trên Q4 giảm thao tác người 5,91 → 4,90 / ảnh, P@0,3 +0,035, R@0,3 +0,036 (cả 3 seed cùng chiều; §6).

### 5.1 Bề rộng sợi (bước `soi`)
- Lượt 1 (tự tương quan theo hàng) chỉ đo được 9 / 55 ảnh. Xem ảnh: cáp thường chỉ 3–4 sợi dẹt → đổi sang **khoảng cách khe tối giữa sợi** (test mới đỏ trước).
- Andy: *"vẽ xoay góc theo góc nghiêng của sợi mới xác định chính xác"* → thêm `goc_soi` (tensor cấu trúc). Bề rộng = khe ngang × cos góc (**vuông góc sợi**). Thước vẽ chéo theo sợi: [figs/soi_theo_video.png](figs/soi_theo_video.png).
- Andy xác nhận: *"đã đúng khoảng cách 1 sợi tương ứng từng loại lớn nhỏ"*.

| Loại cáp | Video | Góc xoắn | 1 sợi ⊥ (px) |
|---|---|---|---|
| A — 4 sợi dẹt (dải ~275 px) | 8 video `inspection_*` đo được | −13° … −16° | 64–74 (trung vị **69,3**) |
| A — máy không đo được | inspection_04 / 05 / 40 | — | **69,3** (suy theo loại cáp) |
| B — ~8 sợi tròn (dải ~453 px) | old_old_video_2 / 3 / 4 | −12° … −13° | **55,5–56,6** |
| C — cáp nhỏ (dải ~124 px) | old_old_video_1 | +7° | **43,6** |
Px / sợi chênh 1,7 lần giữa các loại cáp → ngưỡng px cố định sai (đúng lý do Andy nêu). Danh sách Q4 đặt tên ngắn `old_video_N_20240617` = `old_old_video_N_…` (cùng tệp gốc) → khoá video lấy theo tên tệp.

### 5.2 Pilot — chọn mức (23 ảnh, seed 0 / 1, trung bình)
| Mức (sợi) | P@0,3 | R@0,3 | P@0,5 | R@0,5 | R tâm | Box / ảnh | Thao tác / ảnh (kéo · xoá · vẽ thêm) | Nhãn người vi phạm |
|---|---|---|---|---|---|---|---|---|
| 0 | 0,221 | 0,539 | 0,165 | 0,401 | 0,829 | 8,32 | 6,93 (0,91 · 5,41 · 0,61) | 0 / 55 |
| **0,5** | **0,276** | **0,566** | 0,190 | 0,388 | 0,770 | 6,97 | **5,72** (0,63 · 4,28 · 0,80) | 11 / 55 |
| 1,0 | 0,254 | 0,447 | 0,175 | 0,309 | 0,625 | 6,04 | 5,65 | 16 / 55 |
| 1,5 | 0,242 | 0,388 | 0,156 | 0,250 | 0,553 | 5,50 | 5,50 | 21 / 55 |
| 2,0 | 0,279 | 0,414 | 0,182 | 0,270 | 0,539 | 5,11 | 5,04 | 24 / 55 |
Luật §3.5 → **chọn 0,5 sợi** (ít thao tác nhất trong các mức giữ R@0,3; 1,0 trở lên R@0,3 giảm > 0,02).

### 5.3 Q4 — MỘT lượt chấm (30 ảnh, 3 seed; mức khác chỉ mô tả)
| Mức (sợi) | P@0,3 | R@0,3 | P@0,5 | R@0,5 | R tâm | Box / ảnh | Thao tác / ảnh (kéo · xoá · vẽ thêm) | Nhãn người vi phạm |
|---|---|---|---|---|---|---|---|---|
| 0 | 0,113 (0,105–0,120) | 0,388 (0,364–0,418) | 0,049 | 0,170 | 0,818 | 6,38 | 5,91 (0,79 · 4,79 · 0,33) — 5,43–6,27 | 0 / 31 |
| **0,5 (chọn)** | **0,148** (0,139–0,159) | **0,424** (0,418–0,436) | 0,055 | 0,158 | 0,776 | 5,33 | **4,90** (0,64 · 3,84 · 0,41) — 4,57–5,13 | 9 / 31 |
| 1,0 | 0,159 | 0,424 | 0,059 | 0,158 | 0,739 | 4,98 | 4,58 | 11 / 31 |
| 1,5 | 0,169 | 0,418 | 0,067 | 0,164 | 0,697 | 4,62 | 4,33 | 13 / 31 |
| 2,0 | 0,188 | 0,424 | 0,079 | 0,176 | 0,667 | 4,21 | 3,98 | 17 / 31 |
Theo video (seed 0): mức 0,5 **không làm video nào xấu đi**; video A cải thiện rõ (vd inspection_19 thao tác 10,5 → 8,25 / ảnh; inspection_29 R@0,3 0,25 → 0,50).

![gộp theo mức](figs/gop_theo_muc.png)

## 6. Đánh giá
| Luật đọc §3.6 | Kết quả Q4 (0,5 so 0) | Đọc |
|---|---|---|
| Thao tác giảm ≥ 0,1 / ảnh và R@0,3 không giảm quá 0,02 | thao tác **−1,01 / ảnh (−17 %)** · R@0,3 **+0,036** · P@0,3 **+0,035** · cả 3 seed cùng chiều | **ĐẠT — luật gộp giúp người** → đề xuất QĐ đưa vào hậu xử lý pipeline v0 + quy ước vẽ |
| Nhãn người vi phạm ≥ 10 % cặp cùng trục | pilot 11 / 55 (20 %) · Q4 9 / 31 (29 %) ở 0,5 sợi | **chính thước chưa theo luật** → đưa vào B2d (vẽ lại thước v1) |

**Đọc:**
1. **Gộp đoạn vết cách ≤ 0,5 sợi** giảm ~1 thao tác / ảnh, chủ yếu bớt box phải **xoá** (4,79 → 3,84) và **kéo sửa** (0,79 → 0,64), không mất vết.
2. **QĐ 133 Q1 ghi "≤ 1 sợi"**, nhưng số đo cho thấy **0,5 sợi** an toàn hơn: trên pilot, 1 sợi đã nối các vết khác nhau (R@0,3 0,539 → 0,447). Trên Q4 các mức cao hơn vẫn giảm thao tác mà giữ R — Q4 vẽ box dài hơn (EXP-032 / 034) nên hợp gộp mạnh; **chưa thống nhất giữa 2 bộ** → đề xuất **0,5 sợi** (mức chọn trước, không chọn theo Q4).
3. Số chính IoU 0,3 tăng; **IoU 0,5 và R tâm giảm nhẹ** (box gộp to hơn box từng đoạn vết người vẽ) — đúng hướng QĐ 161 nhưng phải báo kèm.
4. Precision vẫn thấp (0,148 Q4): phần lớn thao tác còn lại là **xoá FP thật** (3,84 / ảnh) → hướng giảm FP (bộ FP có nguyên nhân, mẫu âm) vẫn cần.

**Việc tiếp (đề xuất, chờ Andy):**
- QĐ: (a) thêm luật gộp 0,5 sợi vào hậu xử lý pipeline v0 (`configs/stage1_nhap.yaml`, sha mới); (b) sửa QĐ 133 Q1 thành "≤ 0,5 sợi" hoặc giữ 1 sợi cho người vẽ — Andy chọn; (c) bảng sợi theo loại cáp vào hồ sơ khách LineVue.
- B2d (ALN-197): vẽ lại thước theo cùng luật.

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-07 | DRAFT — Andy phiên 27 "… 1 sợi thì tách box. nhưng chưa làm được" → "ok" (cho lập kế hoạch) |
| v0.1 APPROVED | 2026-11-07 | Andy "duyệt experiments/ALN-EXP-044…/README.md" → **QĐ 162** ([nguồn](../../docs/records/source/20261107_andy_aln_qd162_duyet_exp044.md)) |
| v0.1 APPROVED + ghi chú | 2026-11-07 | §2 thêm bề rộng sợi đã đo trước (Andy "trước đây đã đo" · "xem lại kết quả") |
| v0.2 | 2026-11-07 | DRAFT — Andy "đo 0.5 / 1.0 / 1.5 / 2.0 strand → precision · recall · workflow effort" → "ok". **Đổi thiết kế:** quét 5 mức khe theo sợi (0 / 0,5 / 1,0 / 1,5 / 2,0) · thêm công người (thao tác / ảnh) · **chọn mức trên pilot (out-of-fold), Q4 chấm 1 lần** · L01 không dùng chọn. Giữa lúc viết, Andy: **"Không dùng ngưỡng cố định theo pixel." · "phải khảo sát"** → giữ bước **khảo sát bề rộng sợi theo video** (máy đo trên mask dải cáp + Andy xác nhận), khe px = mức × sợi của video. Chờ Andy duyệt lại (QĐ 109) — chưa chạy |
| v1.0 DONE + ghi chú | 2026-11-07 | Andy hỏi vì sao 0,5 (không 1 / 0,3) → Claude: 0,5 là mức tốt nhất trong lưới 5 mức đặt sẵn, chưa khảo sát phân bố khe (0,3 chưa thử) → đề xuất khảo sát; Andy: **"Giữ kết quả hiện tại: 0.5 strand"** — không khảo sát thêm lúc này |
| v1.0 DONE | 2026-11-07 | Chạy soi / hoc / q4 (0 USD): sợi theo loại cáp A 69 · B 56 · C 44 px (Andy xác nhận thước chéo) · pilot chọn **0,5 sợi** · Q4: thao tác −1,01 / ảnh, P@0,3 +0,035, R@0,3 +0,036 → **ĐẠT** · nhãn người vi phạm 20–29 % |
| v0.2 APPROVED | 2026-11-07 | Andy "duyệt" → **QĐ 163** ([nguồn](../../docs/records/source/20261107_andy_aln_qd163_duyet_exp044_v02.md)) |
