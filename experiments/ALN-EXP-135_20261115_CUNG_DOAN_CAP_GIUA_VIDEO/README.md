# ALN-EXP-135 — M04 (T44 / V3.1): hai video LineVue khác mã có quay cùng đoạn cáp vật lý không — lọc DINOv2 + dHash → xác minh SIFT + hình học → Andy xác nhận ca khó
ID: ALN-EXP-135 | Version: v1.0 | Status: DỪNG — giữ tham khảo ([QĐ 330](../../docs/records/source/20261115_andy_aln_qd330_tap_trung_ke_hoach.md), Andy Tin #1726; lượt 2 Q3 INCONCLUSIVE, không làm v1.1) · trước đó APPROVED — Andy Tin #1723 "đồng ý" (QĐ 328) | Date: 2026-11-15
Truy vết: SRS-DATA-001, SRS-DATA-002 · [QĐ 327](../../docs/records/source/20261115_andy_aln_qd327_duyet_cons074_v31_chia_tap.md) mục 7 · [CONS-074 REPORT v1.0](../../docs/records/consultations/ALN-CONS-074_20261115_CONSULTATION_REPORT_TONG_HOP_RA_CHEO_V3.md) §4 · [V3_KIEM_KE §7](../../docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/README.md) · TASK v0.2 **T44** · backlog ALN-329 · lưu đồ kiến trúc ô 02–07 (EDA / chia tập) · 28a (giữ chỗ Gold) | Bước pipeline: 8 (Gate 2 → Stage 1 — chuẩn bị Gold)
Hai bảng (QĐ 336 / 337): **dữ liệu** = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` + vai trò V3.1 (sheet 7) · **đặc tả** = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (không dùng — EXP không đo đặc tính vết). **Trạng thái: DỪNG — giữ tham khảo (QĐ 330).**
Owner: Andy Phan | Author: Claude | Dự án: AutoLine | Phần nặng: `runs/ALN-EXP-135/` | Train: KHÔNG (DINOv2-small đóng băng `models/dinov2_small`, SIFT OpenCV) | Chi phí: **0 USD** (local RTX 2060)
Rà README: [Grok](tu_van/grok_20261115.md) (duyệt có điều kiện nhẹ, 3 P0 → v0.2) · [GPT](tu_van/gpt_20261115.md) (không duyệt chạy v0.1, 4 P0 → v0.3) — Andy Tin #1720 / #1721 "ok" cho viết v0.3.

---

## 0. Vì sao
Rà chéo V3 (GPT ×2 + Grok, QĐ 327): chia theo video chưa đủ — hai video khác mã có thể quay lại **cùng đoạn cáp**, khi đó cùng một vết vật lý nằm cả ở DEV lẫn Gold / tập đo công → số đánh giá cao giả. V3 chưa kiểm (Claude tự rà bỏ sót).
**Giới hạn nói trước (GPT P0-1):** không ai biết trước cặp video nào cùng đoạn → **không có mẫu dương cross-video thật**. EXP này **tìm được** cặp cùng đoạn nếu có (đủ để quyết `_14` / `_09`), nhưng nếu không tìm thấy thì **không chứng minh được độc lập** (NO_MATCH_EVIDENCE ≠ độc lập).

## 1. Câu hỏi
**Q1:** mỗi cặp video → **MATCHED / POSSIBLE_MATCH / NO_MATCH_EVIDENCE / UNKNOWN** (§3.5).
**Q2 (chính cho Gold / đo công):** `_14` (Gold v1 có hạn chế) và `_09` (pilot đo công) có cặp MATCHED / POSSIBLE với video DEV nào không?
**Q3:** phương pháp có phân biệt **cùng đoạn ↔ khác đoạn cùng loại cáp** không — chấm trên P2 / N2 (§2.3), không trên mẫu dễ.

## 2. Dữ liệu
### 2.1 Ảnh
2.241 ảnh LineVue `data/raw/linevue` (manifest V3, sha256) = 17 video + `old_old_defect_folder` (39, không mã video — so như một "video" riêng). Mỗi video trải dài hàng chục nghìn khung (vd `_14` f168…f84295, `_09` f12…f81672) — robot chạy dọc cáp.
⛔ Không đọc / không tạo nhãn lỗi; M04 không đổi box / lớp / trạng thái lỗi. Ảnh `_14` / `_09` chỉ để tính embedding / hash / điểm khớp — **dẫn xuất ghi lineage** (`split_role` gốc GOLD_V1_LIMITED / EFFORT_PILOT) trong `runs/ALN-EXP-135/lineage.csv`; không dùng cho train / tune / prompt / RAG. Andy xem thêm khung `_14` / `_09` ở tầng 3 → cập nhật `prior_exposure` (M05 đã thấy `_14` từng được đo đặc tính ở EXP-065 — ghi riêng ở V3.1; `_14` không thành Gold sạch sau M04).

### 2.2 Loại cáp — `CABLE_TYPE_PROVISIONAL` khi chưa chắc (Grok P0 · GPT P0-4)
A = 11 `inspection_*` (EXP-044) + `_09` (sợi 71,2 px mask SAM, M07 — chắc) + `_14` (**PROVISIONAL**: sợi pixel TV 60,0 → chỉnh ≈ 64 px · dải ≈ 240 px pixel ≈ 270 SAM → nghiêng A) · B = `old_video_2/3/4` · C = `old_video_1` · `old_old_defect_folder` = UNKNOWN.
**Không loại cặp vì loại cáp chưa chắc:** `_14` so với **mọi** video A + 3 video B + 1 video C; `old_old_defect_folder` so với mọi video. Cặp hai video **chắc chắn** khác loại cáp (A chắc ↔ B / C) → không so, ghi NO_MATCH_EVIDENCE lý do "khác cáp" (đồng thời dùng làm N1).
Cặp so: A chắc 12 video → 66 · `_14` × 16 video còn lại = 16 · B 3 → 3 · `old_old` × 17 → 17 ⇒ **102 cặp**.

### 2.3 Mẫu biết trước — 4 nhóm (GPT P0-1)
| Nhóm | Cặp khung | Vai | Có sẵn? |
|---|---|---|---|
| **P1** | cùng video, cách ≤ 12 khung | kiểm pipeline cơ bản (phụ) | có |
| **P2** | (a) **P2-tổng hợp:** khung P1 + biến đổi ảnh giả lập khác ngày quay (sáng ±30 %, gamma 0,7–1,4, mờ Gauss σ 0–2, co giãn 0,85–1,15, xoay ±5°, dịch dọc trục ±20 %), seed 135 · (b) **P2-thật:** cặp khác video Andy xác nhận cùng đoạn ở tầng 3 · (c) **P2-quay lại:** cặp cùng video cách ≥ 5.000 khung mà Andy xác nhận cùng đoạn (robot đi lại) | **quyết định** (dương khó) | (a) có · (b) (c) chỉ có sau tầng 3 |
| **N1** | hai video chắc khác loại cáp | âm dễ (phụ) | có |
| **N2** | **cùng video, cách ≥ 5.000 khung** (cùng cáp, cùng ngày, khác đoạn); loại cặp nào sau tầng 3 Andy nói cùng đoạn (→ P2c) | **quyết định** (âm khó) | có |
Lấy mẫu: ≤ 300 cặp / nhóm, rải đều theo video (≤ 30 cặp / video), seed 135.

## 3. Cách làm (khoá trước khi chạy)
### 3.0 Vùng cáp
Mask SAM 3 có sẵn nếu có (`runs/*/dai_cap`), còn lại dải pixel `scripts/v31_kiem_may.py dai_pixel` (chỉnh trên 10 ảnh `_09`: IoU cột TV 0,77, min 0,73). Cắt dải → chiều cao 1.080, xám.

### 3.1 Tách tập chỉnh ngưỡng ↔ kiểm (GPT P0-2)
Chia **theo video** (không theo cặp khung) 50 / 50, seed 135, cân theo loại cáp: video nhóm **THRESHOLD_DEV** → mọi cặp P1 / P2a / N1 / N2 của chúng dùng chọn ngưỡng; video nhóm **LOCKED_Q3_VALIDATION** → chỉ dùng để chấm Q3 sau khi khoá. `_14`, `_09` **không** vào mẫu biết trước (chỉ là cặp cần trả lời).
Khoá: `nguong.json` (τ1, τ2_cao, τ2_thap, top-K) + sha256 cấu hình + sha danh sách mẫu + danh sách video hai nhóm → **code từ chối chạy tầng 1 trên 102 cặp thật nếu `nguong.json` chưa có hoặc sha lệch** (Grok P0).

### 3.2 Tầng 1 — lọc ứng viên
Mỗi khung: DINOv2-small (CLS + trung bình patch, chuẩn L2) + dHash 16×16 trên dải. Mỗi cặp video: **top-K** cặp khung cosine cao nhất (K chính = 5) + mọi cặp dHash ≤ 20 / 256 bit. τ1 = phân vị 99,5 % cosine của **N2** (âm khó, nhóm THRESHOLD_DEV).
**Độ nhạy (GPT P0-3):** trên LOCKED_Q3_VALIDATION báo **candidate_recall** = tỷ lệ cặp P2a lọt tầng 1 với K = 5 / 10 / 20. Nếu K = 5 bỏ sót > 10 % mà K = 20 không → dùng K = 20 cho 102 cặp thật (quyết theo quy tắc này, ghi sổ; không tối ưu thêm).

### 3.3 Tầng 2 — xác minh hình học
SIFT (OpenCV) + ratio test 0,75 + RANSAC affine từng phần → n_in, tỷ lệ inlier. Trên THRESHOLD_DEV: **τ2_cao** = phân vị 5 % n_in của P2a · **τ2_thap** = phân vị 99,5 % n_in của N2. **Điều kiện:** τ2_cao > τ2_thap; nếu không (hai phân bố chồng) → không có vùng phân biệt → Q3 FAIL / INCONCLUSIVE, báo hình phân bố + độ chồng (GPT P0-2).

### 3.4 Tầng 3 — Andy xác nhận (≤ 40 cặp khung)
Thứ tự chọn (GPT §4 · Grok P0): (1) cặp có `_14`, rồi `_09` · (2) n_in cao nhất · (3) vài cặp DINOv2 cao nhưng SIFT yếu (kiểm ứng viên giả) · (4) ≤ 3 cặp khung / cặp video (đa dạng) · (5) ứng viên N2 có n_in ≥ τ2_cao (nghi robot đi lại → P2c). Trang HTML mỗi cặp: video A / B · khung A / B · cosine · dHash · số SIFT match · n_in · tỷ lệ inlier · hai dải cáp cạnh nhau + đường nối inlier · Andy chọn **cùng đoạn / khác / không chắc**.

### 3.5 Trạng thái cặp video (GPT §3)
| Điều kiện | Trạng thái |
|---|---|
| ≥ 1 cặp khung n_in ≥ τ2_cao **và** Andy xác nhận cùng đoạn | **MATCHED** |
| ứng viên vượt τ1 hoặc n_in > τ2_thap, **chưa xem / Andy "không chắc"** · hoặc **Andy nói khác nhưng n_in ≥ τ2_cao** (bất đồng → rà lại) | **POSSIBLE_MATCH** |
| Q3 **PASS**, đã chạy đủ, không ứng viên nào vượt τ1 và n_in ≤ τ2_thap (hoặc mọi ứng viên Andy xem đều "khác" và không bất đồng) | **NO_MATCH_EVIDENCE** — chỉ là "chưa tìm thấy bằng chứng", **không** là độc lập |
| Q3 INCONCLUSIVE / FAIL, ảnh thiếu / mờ, thiếu vùng cáp | **UNKNOWN** |
Ứng viên chưa xem **không bao giờ** tự chuyển NO_MATCH_EVIDENCE. Q3 không đạt → **không có kết luận MATCHED nào từ máy**; MATCHED chỉ khi Andy xác nhận (Grok P1).

## 4. Đánh giá · tiêu chí (ghi trước — Andy duyệt)
### 4.1 Q3 (trên LOCKED_Q3_VALIDATION, ngưỡng đã khoá)
| Kết quả | Điều kiện |
|---|---|
| **PASS** | có P2 + N2 trên validation · tầng 1 + 2 bắt **≥ 95 %** P2 với báo nhầm **≤ 1 %** N2 · KTC 95 % **bootstrap theo video** (1.000 lần) — cận dưới recall ≥ 0,85 và cận trên FP ≤ 0,05 |
| **PASS_PROXY** | đạt như trên nhưng **chỉ có P2a tổng hợp** (chưa có P2b / P2c thật) → ghi rõ: phân biệt tốt trên mẫu thay thế, chưa kiểm trên cùng đoạn khác ngày thật |
| **INCONCLUSIVE** | < 4 video mỗi nhóm có mẫu, hoặc KTC quá rộng, hoặc τ2_cao ≤ τ2_thap |
| **FAIL** | đủ mẫu nhưng không đạt |
Báo kèm P1 / N1 (phụ — không thay P2 / N2). Mọi KTC ghi số video độc lập thật.

### 4.2 Cổng M04 (phần GOLD_PREPARATION_GATE) — xét cả `_14` và `_09` (GPT §5)
| Kết quả | Hệ quả |
|---|---|
| `_14` MATCHED với DEV | gộp `physical_segment_group`; `_14` không là Gold độc lập theo nhóm đó → Andy quyết (bỏ khung / gộp / chấp nhận) |
| `_14` POSSIBLE với DEV | chưa tuyên bố độc lập; giữ hạn chế / Andy xử lý |
| `_09` MATCHED với DEV | `_09` không dùng làm effort holdout độc lập |
| `_09` POSSIBLE với DEV | giữ giới hạn, không tuyên bố effort độc lập |
| không bằng chứng + Q3 PASS / PASS_PROXY | NO_MATCH_EVIDENCE (ghi mức PASS) — **không** tuyên bố độc lập tuyệt đối |
| Q3 INCONCLUSIVE / FAIL | kết quả M04 **không** mở cổng Gold độc lập; chỉ dùng phần MATCHED Andy xác nhận |
Dù kết quả thế nào, lịch sử tiếp xúc cũ của `_14` / `_09` giữ nguyên.

## 5. Đầu ra
`runs/ALN-EXP-135/` (embedding · hash · điểm khớp · lineage.csv · trang tầng 3) · trong git: `ket_qua_cap_video.csv` (102 cặp × trạng thái · số ứng viên · n_in lớn nhất · đã xem / chưa) · `nguong.json` · `q3.json` (PASS / PASS_PROXY / INCONCLUSIVE / FAIL · candidate_recall K 5 / 10 / 20 · KTC) · `chua_xem.csv` · README §5 kết quả + §6 đánh giá + hình (phân bố cosine / n_in P1 · P2a · N1 · N2; 3 cặp ứng viên mạnh nhất) · cập nhật `V3_KIEM_KE/V3_1/` cột `physical_segment_group` · sổ cái.

## 6. Rủi ro / giới hạn
- **Không có P2 thật trước khi chạy** → Q3 tốt nhất là PASS_PROXY; "không tìm thấy" ≠ độc lập.
- Cáp xoắn đều → embedding đoạn khác nhau vẫn gần → tầng 1 chỉ lọc; kết luận bằng tầng 2 + người.
- **Báo nhầm giữa hai đoạn cùng loại cáp** (âm khó) → đo bằng N2; nếu N2 cũng vượt τ2_cao nhiều → Q3 FAIL.
- Khác ngày quay → SIFT có thể không khớp dù cùng đoạn → P2a giả lập một phần; ghi giới hạn.
- **Rò do chỉnh ngưỡng trên mẫu** → tách THRESHOLD_DEV / LOCKED_Q3_VALIDATION theo video.
- N2 giả định robot không quay lại cùng đoạn trong một video — nếu có, tầng 3 bắt (→ P2c) và loại khỏi N2.
- Không có metadata vị trí → hỏi khách GPS / thời gian / mã cột kèm T45.

## 7. Thứ tự
Bước 0: vùng cáp + loại cáp PROVISIONAL + dựng P1 / P2a / N1 / N2 + chia THRESHOLD_DEV / VALIDATION theo video → chọn + **khoá `nguong.json`** → **Q3 trên VALIDATION** (báo trước khi chạy cặp thật) → tầng 1 + 2 trên 102 cặp → trang tầng 3 (Andy ≤ 40 cặp) → bảng trạng thái + cổng M04 → cập nhật V3.1 + sổ cái. Ước tính máy: < 1 giờ.

## 8. Kết quả (V0 — chạy 15/11, `run_exp.py`, RUN_INFO_20261115t200905z… → t202230z…)
**Lượt 1 HỎNG — không dùng** ([luot1_loi_sift/](luot1_loi_sift/)): lỗi cài đặt SIFT của Claude — nhiều điểm khớp đổ về 1 điểm, RANSAC nhận phép biến đổi suy biến (hình [c00_suy_bien.jpg](luot1_loi_sift/c00_suy_bien.jpg)) → số inlier thổi phồng (âm khác cáp N1 lên 82). Sửa cài đặt (không đổi phương pháp README): khớp 1–1 + loại phép biến đổi co ngoài 0,7–1,4 hoặc xoay > 15° → **khoá lại ngưỡng từ đầu** (sha cấu hình mới) → lượt 2 dưới.

**Lượt 2 (số chính):**
| Mẫu (DEV + VAL) | n cặp | cosine TV | SIFT inlier TV · p95 · max | ≥ 20 inlier |
|---|---|---|---|---|
| P1 khung cách ≤ 12 | 312 | 0,94 | 4 · 122–376 · 712 | 46 (15 %) |
| P2a P1 + biến đổi ảnh | 312 | 0,75 | 0 · 37–217 · 393 | 31 (10 %) |
| N1 khác loại cáp | 600 | 0,58–0,65 | 0 · 0–2 · **4** | 0 |
| N2 cùng video cách ≥ 5.000 khung | 420 | 0,84–0,86 | 0 · 5 · **13** | 0 |
![Phân bố mẫu](figs/phan_bo_mau.png)
*Cách đọc: trái — cosine DINOv2: khung cùng video (N2 đỏ) đã giống tới ~0,86 → cosine chỉ lọc thô. Phải — SIFT inlier: âm (N1 xám, N2 đỏ) không vượt 13; dương có đuôi lên hàng trăm.*

- **Ngưỡng khoá (DEV):** τ1 cosine 0,9716 · τ2_cao 0 · τ2_thap 9 → **τ2_cao ≤ τ2_thap** (không tách) → **Q3 = INCONCLUSIVE** theo luật §4.1 (khoá trước, không chỉnh).
- **candidate_recall (VAL, P2a):** K 5 = 0,21 · K 10 = 0,24 · K 20 = 0,42 → dùng K 20 (theo §3.2) — tầng 1 vẫn **bỏ sót ~58 %**.
- **102 cặp video thật:** **0 cặp khung có SIFT inlier > 9** (lớn nhất 9: `old_video_2` ↔ `_3`, cùng cáp B; 7: `inspection_19` ↔ `_20`) · 11 cặp khung ứng viên chỉ do cosine ≥ τ1, trong 2 cặp video (`19` ↔ `20`, `old_2` ↔ `old_3`) → máy: **POSSIBLE_MATCH 2 · UNKNOWN 100** · **`_14` và `_09`: 0 ứng viên** (inlier lớn nhất 4) — [ket_qua_cap_video.csv](ket_qua_cap_video.csv).
- Trang tầng 3: `runs/ALN-EXP-135/trang/index.html` — **10 cặp khung** (không cặp nào có `_14` / `_09`) → chờ Andy.

## 9. Đánh giá (V1 — suy từ số; chưa có tầng 3)
1. **Thiết kế mẫu dương sai (lỗi Claude, không do dữ liệu):** "khung cách ≤ 12 = cùng đoạn" chỉ đúng ~15 % cặp (robot đã đi qua) → τ2_cao khoá ra 0 → Q3 không thể đạt dù SIFT tách tốt. GPT đã cảnh báo P1 dễ / không đại diện; thực tế còn tệ hơn: P1 **lẫn** cặp không chồng.
2. **Điều đo được dù Q3 INCONCLUSIVE:** âm (N1 + N2, 1.020 cặp) **không bao giờ** vượt 13 inlier; cặp chồng thật lên hàng chục – hàng trăm → SIFT **đặc hiệu**. Trong 102 cặp thật, **không cặp khung nào vượt vùng âm** — kể cả mọi cặp có `_14` / `_09`.
3. **Nhưng không kết luận độc lập:** tầng 1 chỉ đưa ~42 % dương vào SIFT; mỗi cặp video chỉ xét top-20 khung → cặp cùng đoạn thật có thể bị bỏ sót. Trạng thái giữ **UNKNOWN** (đúng luật §3.5), **không** NO_MATCH_EVIDENCE.
4. **Cổng M04:** Q3 INCONCLUSIVE → M04 **không mở cổng Gold độc lập** (§4.2); `_14` vẫn Gold v1 có hạn chế (đã vậy theo QĐ 327 / 328) — kết quả M04 không làm xấu thêm (0 ứng viên).
5. **Đề xuất sửa (README v1.1, cần Andy duyệt):** (a) P1 = cặp khung cách ≤ 12 **và** SIFT ≥ 20 inlier (chồng thật, đo tự động) → P2a dựng trên P1 sạch; (b) tầng 1 bỏ top-K — chạy SIFT **mọi cặp khung** của cặp video có `_14` / `_09` (226 × ~2.000 ≈ 450 nghìn phép, vài giờ máy) để không bỏ sót ở phần quan trọng; (c) ngưỡng "khớp mạnh" = vượt max âm (> 13) có KTC.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 + §8 / §9 | 2026-11-15 | Chạy: lượt 1 hỏng (lỗi SIFT suy biến, lưu `luot1_loi_sift/`) · lượt 2: Q3 INCONCLUSIVE (mẫu P1 lẫn) · 102 cặp: POSSIBLE 2 · UNKNOWN 100 · `_14` / `_09` 0 ứng viên · chờ Andy tầng 3 (10 cặp) + quyết v1.1 |
| **v1.0** | 2026-11-15 | **APPROVED** — Andy Tin #1723 "đồng ý" (QĐ 328); nội dung = v0.3 |
| v0.3 DRAFT | 2026-11-15 | GPT rà ([tu_van/gpt_20261115.md](tu_van/gpt_20261115.md), Andy Tin #1721 "ok"): 4 nhóm mẫu P1 / P2 / N1 / N2 (N2 = cùng video cách ≥ 5.000 khung; P2 tổng hợp + Andy xác nhận) · tách THRESHOLD_DEV / VALIDATION theo video · τ2_cao > τ2_thap · bootstrap theo video · candidate_recall K 5 / 10 / 20 · `_14` PROVISIONAL so cả B + C (102 cặp) · logic trạng thái (chưa xem / không chắc / bất đồng) · cách chọn 40 cặp · Q3 PASS / PASS_PROXY / INCONCLUSIVE / FAIL · cổng M04 xét `_09` |
| v0.2 DRAFT | 2026-11-15 | Grok rà ([tu_van/grok_20261115.md](tu_van/grok_20261115.md)): Bước 0a loại cáp `_14` · 0b khoá `nguong.json` + sha · tầng 3 ưu tiên `_14` / `_09` · Q3 không đạt → không MATCHED |
| v0.1 DRAFT | 2026-11-15 | Tạo (Andy Tin #1717 "T44 / ALN-329"; QĐ 327 mục 7 — M04 cần README duyệt) |
