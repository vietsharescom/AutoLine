# ALN-REF-016 — Protocol vẽ box + chấm LineVue v1 (M0)
ID: ALN-REF-016 | Version: v1.2 | Status: APPROVED tới v1.1 (QĐ 171); các dòng **[v1.2]** = DRAFT bản cuối trình duyệt (QĐ 174) | Date: 2026-11-08
Nguồn: QĐ 133 (FID-014 §3.14 Q1–Q5) · QĐ 161 (IoU 0,3) · QĐ 163 / 164 (0,5 sợi) · QĐ 165 (RPT-032 §3A giai đoạn 0) · ý GPT M0 ([ALN-CONS-054](../consultations/ALN-CONS-054_20261107_CONSULTATION_REPORT_TONG_HOP_KE_HOACH_PRECISION_RECALL.md) §2.4) — Claude soạn, phiên 27 | Độ tin cậy: V1 cho phần trích QĐ · V3 cho phần đề xuất mới (đánh dấu **[MỚI]**) | Thẻ: nhãn, chấm điểm, LineVue
Dự án: AutoLine (project_id: autoline) · Backlog: **ALN-202** (v1.0) · **ALN-211** (v1.1 — từ EXP-045 §4.1 / §4.2, QĐ 170)

> **v1.1 APPROVED (QĐ 171):** các dòng **[v1.1]** lấy từ quan sát Andy khi gán EXP-045 (08/11). Số còn mở (đặt sau, không chặn vẽ): K của V8 (ALN-210) · số ngưỡng §3.2b (ALN-195) · X % vùng `day_dac` (ALN-210).

## 1. Tóm tắt
1. Một box = **một vùng vết liền mạch**, detector **1 lớp** (chưa gán lớp — lớp theo B1 sau). Đoạn cách nhau ≤ **0,5 bề rộng sợi** → gộp 1 box (QĐ 164).
2. Bụi, bóng, khe sợi, kết cấu bề mặt, phụ kiện **không vẽ**. Vùng người không chắc → box nhãn **`bat_dinh`** **[MỚI]**: không tính TP / FP / FN, ảnh có `bat_dinh` không dùng làm ảnh rỗng.
3. Chấm LineVue: số chính **P / R @ IoU 0,3**, kèm @ 0,5 + ghép tâm + **thao tác người / ảnh** (giữ · kéo sửa · xoá · vẽ thêm).
4. Chia theo **video**; ngưỡng chỉ chọn trên validation theo video; E3 · Q4 · tập video mới chỉ để nghiệm thu.
5. Đường cơ sở (baseline) khoá: nháp U2 + lọc dải cáp + gộp 0,5 sợi, `configs/stage1_nhap.yaml` sha `3527400dd4a210b2…`.

## 2. Dùng cho
F1 + FN audit (ALN-203, EXP-045) · D1 B2-box 79 ảnh (ALN-196) · M1a sửa / vẽ lại thước E3 + Q4 (ALN-197) · M1b đo lặp (ALN-206) · tập video mới (ALN-205) · nghiệm thu vòng 1 (ALN-208). Bộ nhãn vẽ theo protocol này ghi `quy_uoc_ve: REF016_v1` trong `data_sources.yaml`.

## 3. Nội dung
### 3.1 Vẽ box (người + máy dùng chung)
| # | Luật | Nguồn |
|---|---|---|
| V1 | 1 box cho 1 vùng vết liền mạch; box thẳng, chỉ xoay khi vết xiên rõ | QĐ 133 Q1 / Q2 |
| V2 | Hai đoạn cùng trục (chồng ngang ≥ 50 %), khe dọc trục ≤ **0,5 sợi** → 1 box; khe > 0,5 sợi → 2 box. Bề rộng sợi: A 69 · B 56 · C 44 px (`soi_px.json`, EXP-044) | QĐ 164 |
| V3 | Không 2 box cho 1 vết **cùng lớp**; không box lồng | QĐ 133 Q3 |
| V3b | **[v1.1]** **Hai loại lỗi khác nhau** trên cùng vết / sát nhau (vd ngấn sâu gouge cạnh scratch; crush chồng scratch) → **mỗi loại 1 box**, kể cả khi khe < 0,5 sợi (V2 chỉ gộp **cùng loại**) | QĐ 133 Q3 — v1.0 chép sót (EXP-045 ghi chú `khac_loai_gt_gop`, Andy 07/11 "hai loại defect thì phải vẽ riêng") |
| V4 | Broken / welded nhiều phần rời → mỗi phần 1 box | QĐ 133 Q4 |
| V5 | **[MỚI]** Hai vết **giao nhau** (chữ X / chữ T): mỗi vết 1 box, chấp nhận box chồng nhau | đề xuất Claude (GPT M0 hỏi, chưa có QĐ) |
| V6 | **[MỚI]** Vết **đứt đoạn** (chuỗi chấm / vệt ngắn) cùng trục: áp V2 cho từng khe | suy từ QĐ 164 |
| V6b | **[v1.1]** Scratch nhẹ **đứt quãng** dọc sợi: nếu tính là lỗi (qua ngưỡng §3.2b) → **nhiều box theo từng đoạn** (khe > 0,5 sợi); **không** 1 box dài trùm cả sợi "cho chắc" | Andy F141 (08/11); EXP-045: `gt_rong` 17 ô — box dài làm FN / FP oan |
| V6c | **[v1.1]** Vết **xiên theo sợi**: khe đo **dọc theo hướng vết**, không theo trục dọc ảnh (máy hiện chỉ gộp khi chồng ngang ≥ 50 % → bỏ sót gộp, `gop_xien` 3 ô) | EXP-045 §4.1; sửa máy ở ALN-212 |
| V7 | Chỉ vẽ vết **trên dải cáp**; vết trên bu-lông / kẹp / phụ kiện không vẽ | mask dải cáp (Qwen3-VL + SAM 3, lọc k = 8 ở `stage1_nhap.yaml`) |
| V8 | **[v1.1]** **Vùng dày đặc li ti** (≥ K vết nhỏ cùng loại sát nhau, khe < 0,5 sợi, từng vết dưới ngưỡng tách) → **1 box vùng** + thuộc tính `day_dac`; vết **nhìn rõ riêng** (scratch sâu có ngấn) vẫn vẽ tách từng box dù sát nhau. K đặt ở ALN-210 | Andy F142 / F146 (08/11) |
| V8b | **[v1.2 — QĐ 174, D13 = A]** **Vùng dày đặc lẫn nhiều loại** — cây quyết định: (1) vết phân biệt được riêng → **box riêng** (`instance_box`) · (2) li ti không tách ổn định nhưng rõ loại → **1 box vùng mỗi loại** (`region_box`, `day_dac`) · (3) nhiều loại trong cùng khu vực → nhiều box vùng, **được chồng** · (4) không xác định được loại → vùng **`bat_dinh`** · (5) **cấm** 1 vùng chung gán lớp chiếm đa số. Lưu `parent_region_id` cho box riêng nằm trong vùng | GPT / Grok / Copilot / Claude 4 / 4 (CONS-059 §4) · F146 |
| V9 | **[v1.1]** Box **ôm sát phần vết**, không trùm vùng không lỗi "cho chắc" (vd F131 trùm cả vùng 3 không lỗi) | Andy F131 (08/11) |

### 3.2 Vết hay không vết
| Không vẽ (không phải vết) | Mã nguyên nhân F1 |
|---|---|
| Bụi / bẩn bám (lau được, không đổi bề mặt sợi) | N01 |
| Bóng / phản sáng | N02 |
| Khe giữa sợi (đường tối song song sợi, đều) | N03 |
| Kết cấu / vân bề mặt bình thường | N04 |
| Bu-lông · kẹp · phụ kiện | N05 |
**[MỚI]** Không chắc là vết hay N01–N04 → vẽ box nhãn `bat_dinh` (không đoán). Đích: `bat_dinh` ≤ 10 % số box mỗi lô; vượt → đưa ra bàn (F1 / B1).

**[v1.1] Bổ sung "không vẽ" từ EXP-045 (Andy, 07–08/11):**
| Không vẽ | Mã | Ví dụ |
|---|---|---|
| Chấm / vệt **đen bụi, mốc** (đốm ngắn, tròn / méo, **chỉ tối**, không mép sáng) — kể cả thành hàng dọc sợi | N01 | F120 · F126 · F141 |
| **Khe sợi bám bụi** lâu ngày (vệt đen dài giữa 2 sợi) | N03 | F120 · F121 · F138 |
| Vệt / bụi đen **dọc 2 biên cáp** | N01 | F133 · F141 |
| Vệt **sáng nhẹ** chưa tới abrasion; bề mặt **thô / xù xì / rỗ** của vật liệu | N04 | F118 · F128 · F144 |
| **Discoloration** (biến màu hồng nhạt, gỉ nhẹ toàn mặt) — tình trạng bề mặt | N04 | F136 |
| Vệt sáng **mép biên sợi** (cạnh cáp) | N02 | F139 |
Ngoại lệ: **welded dọc dây** (F079) dễ nhầm deposit / vệt — **không** xếp vào "không vẽ" khi nghi welded; vẽ + ghi chú.

### 3.2b Ngưỡng tối thiểu **[v1.2 — QĐ 173 / 174]**
**Nguyên tắc (QĐ 173):** ngưỡng = **định nghĩa theo mắt người**, chuẩn **3 mức** (lỗi rõ · không phải lỗi · `bat_dinh`); **bắt buộc đo và báo kèm mức máy phát hiện ổn định** (recall theo cỡ vết); **máy điền sẵn hết** — box máy dưới ngưỡng **gắn cờ `canh_bao`, không bỏ**; người chỉ xem / duyệt / xác nhận. Nhóm và ảnh mẫu từng mục: **[ALN-REF-017 Class Card v0](ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md)** (cổng vẽ lại pilot — QĐ 174). Ngưỡng ghi cả **sợi** và **pixel** theo loại cáp. **Welded không bị ngưỡng loại.**

*(v1.1, giữ):*
Vết tính là lỗi khi **qua ngưỡng** so với **nền cục bộ** (không ngưỡng tuyệt đối — cáp cũ / oxy hoá nền tối khác): độ dài theo bề rộng sợi · tỉ lệ dài / rộng · chênh sáng · có / không cặp mép sáng-tối · hướng so với sợi. Dưới ngưỡng → không vẽ (hoặc lớp `canh_bao` nếu QĐ — ALN-209). **Số ngưỡng** đặt trong Class Card (ALN-195) từ các ô EXP-045 Andy gán (`nho_duoi_nguong` 16 · `abrasion_nhe` 9 · `mold` 12), kiểm không cắt welded. Người vẽ và máy dùng **cùng** ngưỡng.

### 3.3 Ảnh âm (ảnh rỗng dùng train)
Ảnh chỉ được tính **ảnh âm** khi: (a) người đã rà hết dải cáp, (b) không box vết, (c) **không** box `bat_dinh`. Vùng chưa rà / không chắc **không bao giờ** coi là âm (cảnh báo GPT: crop âm chứa vết thật làm hỏng recall).

### 3.4 Chấm
| Mục | Định nghĩa |
|---|---|
| TP | box máy ghép 1–1 với box người, IoU ≥ 0,3 (LineVue, QĐ 161); Hydro IoU 0,5 |
| FP | box máy không ghép được và không chồng `bat_dinh` |
| FN | box người không ghép được |
| `bat_dinh` **[MỚI]** | box máy chồng `bat_dinh` (IoU ≥ 0,3) → bỏ khỏi đếm; box `bat_dinh` không tính FN |
| Vùng `day_dac` **[v1.1 → v1.2]** | `region_box` chấm **riêng**, **không** trộn vào P / R instance chung (GPT CONS-059 #19): box máy nằm trong vùng (IoMin ≥ 0,7 — **chọn tay**) không tính FP; vùng TP khi box máy phủ ≥ X % (X **đo**, ALN-210). **Luôn báo cả số chấm cũ** |
| Nhóm `canh_bao` **[v1.2]** | box máy dưới ngưỡng / vùng hay sai: hiện riêng, **không** xoá cả nhóm 1 lần; công = số box thực sự xem / giữ / bỏ / sửa (không tính nhóm = 1 thao tác); báo Recall trong nhóm cảnh báo (ALN-209) |
| Tầng báo **[v1.2]** | báo riêng: dải biên (≤ 0,5 sợi) / trong · cáp A / B / C · `tinh_trang_be_mat` (thẻ người) |
| Số kèm | P / R @ 0,5 · R ghép tâm (dung sai max(5 px, 25 % cạnh ngắn) — **nới**, chỉ chẩn đoán) · thao tác / ảnh: giữ · kéo sửa (đúng chỗ, IoU < 0,3) · xoá · vẽ thêm · tách theo cáp A / B / C |
| Báo | luôn có cỡ mẫu (ảnh · vết) + KTC 95 % bootstrap theo **video** |

### 3.5 Chia tập
- Khoá chia LineVue theo video (`projects/autoline/split/linevue/`, QĐ 153); `old_video_N` = `old_old_video_N` cùng video.
- Train / validation: theo video, ngưỡng · top-k · hậu xử lý chọn trên validation.
- E3 (20 ảnh) · Q4 (30 ảnh) · tập video mới (ALN-205): **chỉ nghiệm thu**, không chọn gì trên đó; E3 / Q4 cùng lượt quay với pilot (`CUNG_VIDEO_KHAC_KHUNG`).

### 3.6 Đường cơ sở khoá (V0, EXP-044 Q4, trung bình 3 seed)
P @ 0,3 **0,148** · R @ 0,3 **0,424** · R tâm 0,776 · box / ảnh 5,33 · thao tác / ảnh **4,90** (kéo 0,64 · xoá 3,84 · vẽ thêm 0,41). Mọi cải tiến so với dòng này, cùng thước.

### 3.7 Kiểm vết thiếu (FN audit — dùng cho thước + lô)
Mỗi lần chấm, in danh sách box máy "xoá" có **điểm tin cao** + box người không ghép → người xem lại mù nguồn: "vết thật chưa vẽ" → sửa thước (ghi phiên bản thước mới, không sửa đè); "không vết" → giữ. Tỉ lệ "vết thật chưa vẽ" báo cạnh P.

### 3.8 Andy cần quyết (3 câu)
1. Dùng nhãn **`bat_dinh`** (bỏ khỏi đếm) như §3.2 / §3.4? — khuyến nghị **có**.
2. **V5** vết giao nhau: mỗi vết 1 box, cho chồng? — khuyến nghị **có**.
3. Đích `bat_dinh` ≤ 10 % / lô? — khuyến nghị **có**.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.2 DRAFT | 2026-11-08 | Bản cuối trình duyệt (QĐ 173 / 174): **V8b** vùng dày đặc nhiều loại (cây quyết định 5 bước, `instance_box` / `region_box`) · §3.2b nguyên tắc ngưỡng theo người + đo mức máy + `canh_bao` + Class Card v0 (REF-017) · §3.4 vùng chấm riêng · nhóm cảnh báo đếm công theo box · tầng báo biên / cáp / bề mặt |
| v1.1 APPROVED | 2026-11-08 | **QĐ 171** Andy "duyệt". **ALN-211** (QĐ 170 làm tiếp): từ EXP-045 — V3b khác loại → 2 box (QĐ 133 Q3, v1.0 chép sót) · V6b scratch đứt quãng nhiều box · V6c khe đo theo hướng vết xiên · V8 vùng dày đặc · V9 ôm sát · §3.2 bảng "không vẽ" bổ sung (bụi / mốc · khe bụi · biên · sáng nhẹ / thô · discoloration · mép sáng) · §3.2b khung ngưỡng (số ở ALN-195) · §3.4 chấm vùng `day_dac` |
| v1.0 APPROVED | 2026-11-07 | **QĐ 167** Andy duyệt nguyên văn nội dung v0.1 (3 câu §3.8 = theo khuyến nghị: có · có · có). Kèm **QĐ 166**: chuỗi V6 mọi khe ≤ 0,5 sợi → gộp hết 1 box, không trần chiều dài. Ghi thật: khe V2 đo theo trục dọc ảnh (box thẳng). Phản biện GPT (P0.1 IoA cho `bat_dinh` · P0.3 · §4.1 mẫu số 10 % · §4.2 tách GT thiếu / máy thiếu…) **chưa đưa vào** — sửa sau cần QĐ mới (v1.1) |
| v0.1 DRAFT | 2026-11-07 | QĐ 165 giai đoạn 0 (M0) — Claude soạn từ QĐ 133 / 161 / 164 + ý GPT; 3 câu chờ Andy |
