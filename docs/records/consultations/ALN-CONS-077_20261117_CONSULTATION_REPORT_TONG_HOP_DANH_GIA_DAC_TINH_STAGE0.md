# ALN-CONS-077 — Tổng hợp tư vấn: thiết kế thử nghiệm "đặc tính kỹ thuật có giúp máy + giảm công người không" (LineVue, Stage 0, EXP-141)
ID: ALN-CONS-077 | Version: v0.3 | Status: APPROVED (QĐ 377, Andy Tin #2301 "đồng ý duyệt": §4b + D1–D6 theo đề xuất Claude) | Date: 2026-11-17
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-077 v0.3](ALN-CONS-077_20261117_CONSULTATION_REQUEST_DANH_GIA_DAC_TINH_STAGE0_LINEVUE.md) · [bản gửi](ALN-CONS-077/BAN_GUI_CONS077_v0.3.md) · [README EXP-141 v0.1](../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) · [ALN-RPT-053](../reports/ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md) · TASK T52
Nguồn tư vấn: Grok · GPT — nguyên văn ở `ALN-CONS-077/` (không sửa) · Copilot: chưa có
Dự án: AutoLine (project_id: autoline)
Hai bảng: dữ liệu = [DATASET_TABLE](../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue · X140F · X141) · đặc tả = [Sổ đặc tính REF-018 V3](../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT15 · DT00b)
Yêu cầu: Andy Tin #2293 ("phân tích đánh giá Grok chi tiết") · Tin #2294 ("viết vào báo cáo")
Ký hiệu kiểm: **V0** Claude đã kiểm trên tệp / số dự án · **V1** suy từ số · **SAI** kiểm thấy sai · **V3** ý kiến, chưa có số.

---

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256 12 ký tự) | Trả lời | Ngày |
|---|---|---|---|
| Grok | [`ALN-CONS-077/grok_20261117.md`](ALN-CONS-077/grok_20261117.md) (8.172 B, `401D703B6B47`) — chép từ `Andy_Note/GROK.md` | Q1–Q12 (bản gửi chưa có Q13 / Q14) · không ghi nguồn / độ tin từng câu | 2026-11-17 |
| GPT | [`ALN-CONS-077/gpt_20261117.md`](ALN-CONS-077/gpt_20261117.md) (48.719 B, `819EAD3D23C6`) — chép từ `Andy_Note/GPT.md` | Q1–Q12 + đề xuất sơ đồ mới + bảng P0 / P1 / P2 · có nguồn + độ tin từng câu · chưa có Q13 / Q14 | 2026-11-17 |
| Copilot | — | chưa gửi / chưa trả lời | — |

## 2. Phân tích từng báo cáo
### 2.1 Grok
- **Ý chính:** đồng ý phương án C (máy chạy 917 ảnh + người chấm 20–40 ảnh gộp N0 ∪ N1); thu gọn còn 3 câu: cạnh ≥ 88 còn đúng trên ảnh mới? · đặc tính có giúp gọi lớp hơn DINOv2? · có giảm công?
- **Đề xuất cụ thể:** ghi nguồn từng box, báo P / R theo nguồn (P0) · tách "lọc sau RF" với "tìm thêm vết" (P0) · 917 ảnh chỉ mô tả (P0) · ghi giới hạn cáp A (P0) · không GPT, không SAM 3 · đo công bằng giây + thao tác trên trang gộp, **bỏ** phương án D · giữ hiện lớp máy · tăng mẫu 30–40 ảnh (P2).
- **Điểm mạnh:** ngắn, thực dụng, ưu tiên rõ; đúng ở GPT tắt (V0 EXP-134), SAM 3 để sau (V0: LineVue chưa có mask chuẩn), 917 ảnh chỉ mô tả.
- **Điểm yếu / sai:**
  - **SAI** Q2 "chỉ tính vết người vẽ thêm mà N1 tìm được còn N0 không" — vết người phải vẽ thêm là vết **cả hai nhánh sót**; tự mâu thuẫn.
  - **SAI (mâu thuẫn nội bộ)** Q8 bỏ đo công riêng từng nhánh, nhưng Q11 lấy **công người làm chỉ số chính** → trang gộp chỉ cho tổng giây, không trả lời được "N1 giảm công hơn N0".
  - **SAI (không khả thi với data)** Q6 / Q12 "15–20 video" · "tăng anomaly từ video đa dạng" — V0 (đếm kho, Tin #2276): sau khi loại `_09` / `_14` còn 15 video; **cáp B / C không có ảnh anomaly nào**.
  - V1: Q1 cho rằng N1 "sinh thêm box" → thực tế N0 / N1 **dùng chung box RF**; N1 chỉ thêm box ở ABRASION vùng (lô 2: ~8 vùng / 20 ảnh).
  - Không ghi nguồn / độ tin cậy như khuôn yêu cầu → mọi ý là V3.

### 2.2 GPT
- **Ý chính:** "chưa duyệt chạy theo sơ đồ hiện tại" — **N1 gộp 3 can thiệp** (gọi lớp · cờ · nguồn pixel) nên N1 thắng / thua đều không biết nhờ cái gì → tách **N1a gọi lớp · N1b cờ · N1c nguồn pixel**, kết luận **từng chức năng HELPS / HURTS / INCONCLUSIVE**.
- **Đề xuất cụ thể:**
  - **Reference rà toàn ảnh**: người vẽ thêm vết máy sót (`human_added`); phân loại mỗi vết RF_ONLY / PIXEL_ONLY / BOTH / NEITHER — NEITHER là phần đánh giá chỉ trên đề xuất máy sẽ mất.
  - Gộp trùng N0 ↔ N1 + giữ lineage, xáo thứ tự, ẩn nguồn / cờ.
  - **Công thức cờ**: precision_flag = lỗi có cờ / box có cờ · recall_flag = lỗi có cờ / tổng lỗi · tỉ lệ box bị gắn cờ (workload) — 3 đại lượng khác nhau, phiếu đang trộn.
  - Đo công **trực tiếp** (active seconds), N0-only / N1-only trên ảnh khác nhau; thao tác chỉ để giải thích. Chỉ số chính = giảm thời gian ở **chất lượng cuối tương đương** (guardrail recall / lỗi nhãn).
  - Gọi lớp: **hai pha** — ẩn lớp máy trước (độ đúng mù), hiện sau (tỉ lệ đổi lớp).
  - Khoá manifest + hash (code · model · YAML · SAM · NMS · top-K); ghi **exposure theo video** của RF-DETR (`model_video_exposed`).
  - Top-7 không được thành cổng cắt: lưu đủ box ngoài top-7 + lý do không hiện.
  - 20 ảnh / 10 video = **pilot**, không đủ thấy chênh 0,10; mở rộng 40–60 ảnh, ưu tiên video độc lập; cáp B / C không có positive → NOT_EVALUABLE.
  - Không GPT (chỉ thử sau trên tập conflict, có duyệt tiền); SAM 3 chỉ thành ablation riêng, cảnh báo vòng tự xác nhận (đặc tính đo trên mask SAM rồi dùng đặc tính làm prompt SAM).
- **Điểm mạnh:** sâu, có nguồn + độ tin từng câu; bắt đúng lỗi thiết kế lớn nhất (N1 gộp can thiệp); định nghĩa cờ chặt; phát hiện exposure video (V0 xác nhận — §3).
- **Điểm yếu / sai:**
  - V1: cũng cho rằng N1 "đưa thêm nhiều đề xuất" — phần lớn box chung (như Grok).
  - **V3 (khó khả thi)** N0-only / N1-only trên ảnh khác nhau với 20 ảnh → mỗi nhánh 10 ảnh / ~5 video; phương sai giữa ảnh lớn hơn nhiều mức chênh muốn đo (Grok cũng nêu). Hai pha gọi lớp tăng công chấm ~140 box.
  - "40–60 ảnh" — không cùng giới hạn data (tối đa ~15 video sau khi loại `_09` / `_14`).
  - Nguồn ngoài (giảm ~23 % thời gian với pre-annotation, Cord Vision / ACM TiiS) — **Claude chưa kiểm được**; GPT tự ghi "bối cảnh khác, không dùng làm mục tiêu" → chỉ tham khảo.

## 3. So sánh các báo cáo
| Chủ đề | Grok | GPT | Claude kiểm chứng | Kết luận |
|---|---|---|---|---|
| Phương án tổng | C, thu gọn 3 câu | C nhưng **sửa P0 trước** | V1 — cả hai cùng hướng | **Giữ C, sửa P0** |
| N1 gộp nhiều can thiệp | tách 2 vai trò (lọc / tìm thêm) | tách **N1a / N1b / N1c** | V0: B6 · B7 · B8 là 3 khối riêng trong EXP-141 §3 | **Nhận GPT** — báo cáo riêng 3 chức năng |
| Box N0 ↔ N1 | "N1 thêm box" | "N1 thêm đề xuất" | **V0: chung box RF-DETR (B1–B4)**; N1 chỉ thêm box ABRASION vùng | Sửa cách nói: so **cùng box, khác lớp / cờ / thứ tự** + 1 nguồn box riêng (N1c) |
| Vết máy sót | SAI (định nghĩa mâu thuẫn) | **Reference rà toàn ảnh + RF_ONLY / PIXEL_ONLY / BOTH / NEITHER** | V1 | **Nhận GPT** |
| Gộp trùng + lineage | ghi nguồn từng box | gộp trùng + lineage + xáo + ẩn | V1 | Nhận (cả hai) |
| Công thức cờ | precision cờ + tỉ lệ lỗi trong nhóm cờ | precision_flag · recall_flag · tỉ lệ box gắn cờ | V0: mục tiêu "b" trong phiếu trộn 2 đại lượng | **Nhận GPT** — sửa mục tiêu b |
| **Đo công** | suy từ giây + thao tác trang gộp (bỏ D) | đo trực tiếp N0-only / N1-only | **Mâu thuẫn hai nguồn**; 20 ảnh chia đôi → V3 phương sai lớn; trang gộp không tách nhánh | **Claude chọn: công mô phỏng ghép cặp** (§4) là số chính lượt này; N0-only / N1-only để lượt có video mới |
| Gọi lớp: ẩn lớp máy? | giữ hiện, đo đổi lớp | 2 pha (mù → hiện) | V0: gọi lớp đã đối chứng ở EXP-138 bỏ-1-video (0,669 / 0,696 / 0,699) → lượt này chỉ **kiểm lại** | **Nhận Grok** (giữ hiện + đo đổi lớp, ghi giới hạn neo) — 2 pha tốn ~140 box công, cho câu đã có số |
| Tiêu chí | 0,10 + KTC dùng được | **từng chức năng HELPS / HURTS / INCONCLUSIVE**, không 1 ngưỡng chung; KTC rộng → INCONCLUSIVE, không KHÔNG GIÚP | V1 | **Nhận GPT** |
| Cỡ mẫu | 20 mỏng; 30–40 / 15–20 video | 20 = pilot; 40–60 | **V0: tối đa ~15 video** (loại `_09` / `_14`); cáp B / C không anomaly | 20 ảnh = **PILOT_X141**; mở rộng ≤ ~30 ảnh / 15 video; tổng quát hoá cần video mới (T45) |
| Exposure RF-DETR | — | ghi `model_video_exposed` (P0) | **V0 (Claude kiểm 17/11):** RF-DETR `p23_hydro1_s0` train trên **23 ảnh pilot** (`runs/ALN-044/pilot/danh_sach.json`) phủ **cả 10 video của X141** (04 · 05 · 15 · 19 · 20 · 22 · 29 · 40 · old_old_1 · old_old_2) — khác khung | **Nhận GPT** — mọi kết quả recall RF trên X141 ghi `model_video_exposed`, có thể lạc quan so video mới |
| Top-7 | — | không thành cổng cắt | **V0:** `stage1_nhap.yaml` `luu_ngoai_top_k: true` (QĐ 311) — box ngoài top-7 đã lưu `box_diem_thap` | Đã có; chỉ thêm: box N1c (pixel) hiển thị theo cùng luật, ghi lý do không hiện |
| Khoá manifest / hash | — | P0 | V0: L1 / L1b (Sổ DT00b: 10 ngưỡng viết cứng · 3 tham số ẩn) | Nhận — trùng việc `ap_chuan` đọc Sổ |
| GPT | tắt | tắt; sau này chỉ tập conflict | V0 EXP-134 | Nhận (cả hai) |
| SAM 3 | bỏ lượt này | giữ chung, ablation riêng, cảnh báo vòng tự xác nhận | V1 | Nhận: SAM 3 chung cả 2 nhánh, **không** là câu hỏi lượt này; lưu `mask_source / validity / failure_reason` |
| 917 ảnh | chỉ mô tả | chỉ mô tả + danh sách thống kê cụ thể; gọi "cohort X140F", không "toàn LineVue" | V1 | Nhận GPT |
| Q13 (tham số ẩn / kiểm tương đương) · Q14 | không trả lời | không trả lời | bản gửi trước khi thêm | **Còn mở** — giữ đề xuất Claude (§4 bước 0) |
Hai nguồn cùng ý ≠ đúng (C4). Ý V3 không đưa vào SRS / FID.

## 3b. Câu GPT "không nên cố chứng minh 17 đặc tính tốt" — đối chiếu yêu cầu kỹ thuật (Andy Tin #2295)
- **Yêu cầu gốc của Andy (Tin #2259):** *"đánh giá đặc tính kỹ thuật … có giúp quá trình model detect và name … có giúp GPT, RF-DETR hay SAM 3 hoàn thành tốt nhiệm vụ … giúp người … tiết kiệm công"* → là **đánh giá có giúp không**, chấp nhận cả kết quả âm. GPT nói cùng ý: thiết kế không được dựng để *xác nhận* (dễ thiên lệch), mà để kết luận trung thực **đặc tính nào giúp việc nào**.
- **Yêu cầu kỹ thuật thật (V0):** SRS-KT-004 — mỗi đặc tính là một `feature_id` có **trạng thái 7 bậc theo lớp × miền × cáp**; Decision Spec (DT09b) cấp quyền theo bậc: `gan_co` ≥ MEASURED · **`xep_hang` / `goi_lop` ≥ THRESHOLD_VALIDATED** · `loai_box` ≥ OPERATIONAL_VALIDATED. Hiện Sổ: **48 MEASURED · 22 CANDIDATE · 0 THRESHOLD_VALIDATED** → mọi đặc tính mới chỉ được **gắn cờ**. ⇒ Đầu ra mà hệ thống cần từ thử nghiệm = **bằng chứng nâng bậc cho từng `feature_id` × lớp × cáp** (vd chỉ tiêu cạnh trên LONG_SCRATCH / DEPOSIT, cáp A → THRESHOLD_VALIDATED để được `xep_hang`), **không phải** "17 đặc tính tốt".
- **Vì sao không chứng minh được "17 tốt" bằng lượt này:** N1 dùng 17 chỉ tiêu **cùng lúc** trong một model (logistic) + 3 luật → chỉ đo được **cả gói** theo từng chức năng; tách đóng góp từng chỉ tiêu cần bỏ-một-đặc-tính (Q14) trên mẫu lớn hơn 20 ảnh. Bằng chứng **từng chỉ tiêu tách vết ↔ nền** đã có ở DT05 (AUC theo lớp, EXP-095 / 140); bằng chứng **gói 17 chỉ tiêu gọi lớp** đã có ở EXP-138 (0,699 bỏ-1-video).
- **GPT bỏ sót (Claude bổ sung):** (1) không nối kết quả với **thang trạng thái + quyền** — mỗi kết luận HELPS phải ghi rõ feature_id / phạm vi nào được đề xuất nâng bậc nào; (2) **chỉ tiêu của luật "là lỗi" QĐ 372 (`d_canh` = cạnh vết − vành) chưa có `feature_id` riêng trong Sổ** — Sổ có `LONG_SCRATCH.canh` (MEASURED, AUC vết ↔ nền 0,88, n 209: đo *vết khác nền*, không đo *lỗi khác chấp nhận*) · `ABRASION.canh` CANDIDATE · DEPOSIT không có `canh` thô → phải đăng ký `d_canh` (lớp × cáp) trước khi chạy để có chỗ ghi kết quả; (3) N1b ghi "cờ / xếp hạng" nhưng theo Decision Spec hiện chỉ được **gắn cờ** — trong thử nghiệm cờ ẩn để đo thì được, nhưng không được bật xếp hạng cho người dùng trước khi đạt THRESHOLD_VALIDATED.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất (→ README EXP-141 v0.2)
**Phương án:** giữ C (máy chạy cohort X140F 917 ảnh để mô tả · người chấm PILOT_X141 20 ảnh), **sửa theo P0 của GPT**, chọn của Grok ở gọi lớp, và **đo công bằng công mô phỏng ghép cặp** thay cho chia ảnh.

| Bước | Nội dung | Từ đâu |
|---|---|---|
| **0 · kiểm tương đương** | module `ap_chuan` đọc ngưỡng từ Sổ (`chuan_v02_khoa.yaml`) + đưa 3 tham số ẩn vào YAML; **tái lập bảng lô 2 (27 / 5 / 23 / 63)** với tham số cũ trước khi chạy ảnh mới; rồi bật bản "đúng Sổ" (px / sợi theo cáp) và báo chênh | Claude Q13 · RPT-053 L1 / L1b |
| 1 · khoá | manifest + hash: code · model · YAML · SAM config · NMS · top-K · danh sách ảnh; ghi `model_video_exposed` cho cả 10 video | GPT P0 · V0 exposure |
| 2 · máy chạy | chung B1–B4 (chuẩn hoá · RF-DETR · SAM 3) → **N0** (DINOv2 chỉ ảnh, thứ tự RF) · **N1a** (+17 đặc tính + chặn ABRASION) · **N1b** (cờ cạnh ≥ 88) · **N1c** (box vùng ABRASION, `source=PIXEL_REGION`) | GPT §2 |
| 3 · người chấm | một trang: hợp đề xuất **đã gộp trùng**, xáo thứ tự, ẩn nguồn + cờ, hiện lớp máy · giữ / bỏ / đổi lớp / sửa box · **rà toàn ảnh, vẽ vết máy sót** (`human_added`) · đếm giây theo từng thao tác | GPT Q1 / Q2 · Grok Q9 |
| 4 · chỉ số theo chức năng | **N1a** % đúng lớp + ma trận nhầm (kiểm lại EXP-138) · **N1b** precision_flag · recall_flag · tỉ lệ box gắn cờ · **N1c** vết thêm do pixel (PIXEL_ONLY), vùng sai / ảnh · **Reference** RF_ONLY / PIXEL_ONLY / BOTH / NEITHER | GPT Q7 |
| 5 · **công (số chính)** | **công mô phỏng ghép cặp trên cùng ảnh**: từ một lần chấm, tính thao tác người *phải làm* nếu chỉ thấy N0 vs chỉ thấy N1 (bỏ box rác · đổi lớp · vẽ vết sót · xem box có cờ trước) × giây / loại thao tác đo được trên chính trang → giây / ảnh N0 vs N1, ghép cặp theo ảnh, KTC theo video. Guardrail: N1 không làm tăng NEITHER / lỗi nhãn | Claude (giải mâu thuẫn Grok Q8 ↔ Q11 và giới hạn mẫu của GPT Q8) · V3 — cần ghi rõ là ước lượng |
| 6b · trạng thái Sổ | trước khi chạy: đăng ký `d_canh` (cạnh vết − vành) thành `feature_id` theo lớp; sau khi chạy: mỗi HELPS → **đề xuất nâng bậc** feature_id × lớp × cáp (Andy duyệt), ghi `machine_spec.yaml` → Sổ tự sinh lại | §3b · SRS-KT-004 · DT09b |
| 6 · kết luận | từng chức năng **HELPS / HURTS / INCONCLUSIVE** (ngưỡng hiệu quả tối thiểu + guardrail chốt trước); 20 ảnh = **PILOT** → EXPLORATORY; cáp B / C phân lớp = NOT_EVALUABLE | GPT Q7 / Q12 |
| 7 · cohort 917 ảnh | chỉ báo phân bố (candidate / ảnh qua từng bước, mask hợp lệ, cờ, lớp, vùng ABRASION theo video / cáp); **không** P / R / accuracy | GPT Q5 · Grok Q5 |
Không: GPT · train lại RF-DETR · so prompt SAM 3 · sửa ngưỡng sau khi mở nhãn. Chi phí 0 USD; người chấm ~1–1,5 giờ (thêm rà toàn ảnh).

**Andy cần quyết:**
1. Duyệt hướng tổng hợp này để Claude viết **README EXP-141 v0.2** (vẫn cần Andy duyệt chính README đó trước khi chạy — QĐ 109).
2. Đo công: **công mô phỏng ghép cặp** (Claude đề xuất) — đồng ý?
3. Mẫu: giữ **20 ảnh làm pilot** (mở rộng sau khi xem phương sai) — đồng ý?

## 4b. THIẾT KẾ CUỐI — đơn giản hoá theo Andy (Tin #2296–#2299) · **bản này thắng §4 ở chỗ khác nhau**
Andy Tin #2299: *"tôi chỉ cần biết các chỉ tiêu accuracy đạt mức độ nào? đề xuất của model flag thế nào. tôi có thể review trên màn hình là biết ngay công lao động. không làm phức tạp."*

**Màn hình review** (dùng lại trang duyệt nhanh FID-022): mỗi ảnh hiện box máy **tô màu theo cờ** — 🔴 đỏ = máy nghi LỖI (cạnh ≥ 88) · ⚪ xám = máy cho là khách chấp nhận · 🟠 cam = vùng ABRASION máy tìm thêm — kèm **tên lớp máy**. Andy bấm **Đúng / Sai / Đổi lớp** và **vẽ thêm** chỗ máy sót. Góc màn hình luôn hiện **giây / ảnh · tổng thao tác · % box đúng · % cờ đỏ đúng**.

**Bảng kết quả duy nhất:**
| Chỉ tiêu | Cách tính | Hiện có | Mức đạt (V3) |
|---|---|---|---|
| Công người | giây / ảnh (đo thật trên màn hình) | lô 2: 34,9 s | ≤ 28 s (−20 %) |
| Cờ bắt lỗi (recall cờ) | lỗi có cờ đỏ / tổng lỗi Andy giữ | lô 2: 84 % (lạc quan) | ≥ 75 % |
| Cờ gọn (workload) | box cờ đỏ / tổng box | — | ≤ 50 % |
| Cờ đúng (precision cờ) | lỗi thật / box cờ đỏ | lô 2: 40 % | báo số |
| Tìm vết (recall) | vết máy tìm / (máy tìm + Andy vẽ thêm) | ~0,52 (`model_video_exposed`) | ≥ 0,65 |
| Tên lớp đúng | box đúng tên / box giữ | ~70 % | ≥ 70 % |
**Có / không đặc tính:** hai bản dùng chung box → máy tự tính số bản **không đặc tính** (tên lớp chỉ DINOv2, không cờ) từ chính lần chấm, đặt cạnh trong bảng — Andy không chấm thêm. Giữ: 20 ảnh / 10 video (pilot) · GPT tắt · 0 USD · ngưỡng đọc từ Sổ + kiểm tương đương lô 2 trước khi chạy · đăng ký `d_canh` + 3 tham số ẩn vào Sổ.

**Đổi so với §4 (vì đơn giản):** (1) **hiện cờ** cho Andy thay vì ẩn — đúng cách hệ thống sẽ chạy thật; cái giá: số "cờ đúng" có thể bị neo → ghi giới hạn · (2) **công = giây / ảnh đo thật**, so mốc lô 2; bỏ "công mô phỏng ghép cặp" · (3) bỏ tách báo cáo N1a / N1b / N1c thành 3 bảng — các chỉ tiêu trên đã tách sẵn theo việc (tên lớp = N1a · cờ = N1b · tìm vết gồm vùng cam = N1c) · (4) **Andy duyệt 1 lần** (README EXP-141 v0.2 = QĐ cho cả hướng này, Tin #2298).

## 4c. Điểm tranh luận cần Andy duyệt (khi duyệt README EXP-141 v0.2)
| # | Điểm | Ý kiến | Claude đề xuất |
|---|---|---|---|
| D1 | Hiện hay ẩn cờ khi chấm | GPT: ẩn (đo không neo) · Andy #2299: thấy cờ trên màn hình | **Hiện** + ghi giới hạn neo |
| D2 | Đo công thế nào | Grok: giây + thao tác trang gộp · GPT: N0-only / N1-only ảnh khác nhau | **Giây / ảnh đo thật, so lô 2** (34,9 s) |
| D3 | Mức đạt 6 chỉ tiêu | GPT: 0,10 + KTC không dùng chung; mức là V3 | **Bảng §4b** (Andy ok a–d ở Tin #2272; thêm "cờ gọn ≤ 50 %") |
| D4 | Cỡ mẫu | Grok 30–40 · GPT 40–60 · data tối đa ~15 video | **20 ảnh pilot**, mở rộng sau khi xem số |
| D5 | Ẩn lớp máy (2 pha) | GPT: có · Grok: không | **Không** (gọi lớp đã có số EXP-138) |
| D6 | Sửa Sổ trước khi chạy | GPT bỏ sót; Claude §3b | **Có**: `d_canh` thành `feature_id` + 3 tham số ẩn vào `chuan_v02_khoa.yaml` |
Còn mở, không chặn: Copilot chưa trả lời · Q13 / Q14 chưa AI nào trả lời (Claude tự quyết: kiểm tương đương bước 0; trọng số bộ gọi lớp vào Sổ = việc sau).

## 4d. GPT cross-check README EXP-141 v0.2 (Andy Tin #2306) — Claude thẩm định
Nguyên văn: [`ALN-CONS-077/gpt_crosscheck_exp141_v02_20261117.md`](ALN-CONS-077/gpt_crosscheck_exp141_v02_20261117.md) (chép từ `Andy_Note/GPT.md`, 14.263 B). GPT: "duyệt có điều kiện — chưa GO chạy X141", 6 P0 + 7 P1 + checklist GO.
| GPT | Claude kiểm | Xử lý (README v0.3) |
|---|---|---|
| P0.1 Sổ ↔ code; `d_canh` là đặc tính thứ 18? · bỏ `<commit>` | **V0:** `canh` nằm trong 17 chỉ tiêu (DT05) → `d_canh` = `canh` dạng vết − vành, **không phải thứ 18** · commit thật `do_vet_v4.py@6780ac4` · `goi_lop_khoi.py@d12406b` · joblib `01c73e0cfd92` | nhận — B0a ghi vào `<LOP>.canh` (không tạo feature_id trùng), commit thật, thứ tự đầu vào |
| P0.2 4 số 27 / 5 / 23 / 63 là gì, từ tệp nào, sai số | **V0:** đếm ở `ve_ap_chuan.py` dòng 55–56 từ `vet_X113V2.json` + `verify_v2/verify_ket_qua.json`; **không có tệp kết quả lưu sẵn** (`ap_chuan_v02.json` là luật CỠ cũ 5 / 27 — không dùng) | nhận — B0b định nghĩa 4 ô + sha 4 tệp đầu vào + **trùng từng box** |
| P0.3 gọi lớp 2 lượt (mù → hiện) | **Trái QĐ 377 D5** (Andy duyệt hiện lớp máy) | **không mở lại D5**; sửa đúng tên chỉ tiêu: **"tên lớp được chấp nhận"** + tỉ lệ đổi lớp; độ đúng độc lập = EXP-138 |
| P0.4 công thức cờ / tìm vết / mẫu số | V1 | nhận — §4 định nghĩa khoá (gộp trùng IoU ≥ 0,5, ghép một-một IoU 0,3, đơn vị = vết) |
| P0.5 nhánh có đặc tính gộp 17 chỉ tiêu + chặn ABRASION | V1 · **Claude làm tốt hơn đề xuất:** chặn ABRASION chạy *sau* bộ gọi lớp → tách 3 bản **0 công** | nhận — B6 báo 3 bản (i) · (ii) · (iii) |
| P0.6 lineage, `NO_VALID_MASK` ≠ không lỗi | V1 | nhận — B4 |
| P1 n / N · theo video / cáp · B / C NOT EVALUABLE · active_seconds không cộng giờ máy · không tự nâng bậc | V1 | nhận — §4 |
| Checklist GO 7 điều | V1 | nhận — §4 cuối (máy ghi `go.json`) |
Sai / thiếu của GPT: không — chỉ P0.3 trái quyết định đã có của Andy (GPT không biết QĐ 377 chốt D5).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- **GPT cross-check P0.3 (gọi lớp 2 lượt)** — Andy đã chốt D5 (QĐ 377); thay bằng đổi tên chỉ tiêu cho đúng nghĩa.
- **Gọi lớp hai pha (ẩn lớp máy trước)** — GPT: gọi lớp có / không đặc tính đã đối chứng ở EXP-138 bỏ-1-video (V0); lượt này chỉ kiểm lại → không đáng tốn thêm công ~140 box; ghi giới hạn neo + đo tỉ lệ đổi lớp (Grok).
- **N0-only / N1-only trên ảnh khác nhau lượt này** — GPT: 20 ảnh chia đôi ~5 video / nhánh, phương sai lớn (Grok cùng ý) → để lượt có video mới (T45).
- **"15–20 video" · "40–60 ảnh" · "tăng anomaly cáp B / C"** — data không có (V0 đếm kho).
- **Định nghĩa vết sót của Grok** — mâu thuẫn (§2.1).
- **Lấy mức giảm ~23 % từ tài liệu ngoài làm mục tiêu** — bối cảnh khác, Claude chưa kiểm nguồn; giữ mục tiêu a–d Andy đã ok (Tin #2272) làm mức V3.

## 6. Việc tiếp theo
- **[v0.3]** Claude viết README EXP-141 v0.2 theo **§4b** (một trang) + bảng D1–D6 → Andy duyệt **một lần** ("duyệt EXP-141") = QĐ cho cả hướng · rồi Claude: kiểm tương đương → chạy → Andy chấm ~1 giờ → bảng §4b.
- ~~Andy duyệt §4 → Claude viết README EXP-141 v0.2 (T52) + sửa phiếu / bản gửi (mục tiêu "b" theo công thức cờ mới).~~ (thay bởi dòng trên)
- Copilot: tuỳ Andy gửi bản gửi hiện có (đã có Q13 / Q14) — nếu trả lời, thêm cột vào §3.
- Grok / GPT chưa trả lời Q13 / Q14: có thể gửi riêng 2 câu.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-17 | Andy Tin #2296–#2300: **§4b thiết kế cuối đơn giản** (màn hình cờ màu + đồng hồ giây / ảnh · bảng 6 chỉ tiêu + mức đạt · số "không đặc tính" máy tự tính) thắng §4 ở chỗ khác · **§4c 6 điểm tranh luận D1–D6** Andy duyệt cùng README EXP-141 v0.2 · duyệt 1 lần (Tin #2298) · §6 sửa |
| v0.2 | 2026-11-17 | Andy Tin #2295: §3b đối chiếu câu GPT "không chứng minh 17 đặc tính tốt" với yêu cầu kỹ thuật (SRS-KT-004 · Decision Spec: 0 THRESHOLD_VALIDATED) · GPT bỏ sót: nối kết quả với nâng bậc · `d_canh` chưa có feature_id · N1b chỉ được gắn cờ · §4 thêm bước 6b |
| v0.1 | 2026-11-17 | Tạo — Andy Tin #2293 / #2294: thẩm định Grok + GPT · Claude kiểm V0 exposure RF-DETR (pilot 23 ảnh phủ cả 10 video X141) · top-7 đã lưu box ngoài (QĐ 311) · chọn phương án §4 |
