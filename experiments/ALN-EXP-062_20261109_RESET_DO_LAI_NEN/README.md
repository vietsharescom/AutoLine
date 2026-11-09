# ALN-EXP-062 — RESET: đóng băng rule hậu xử lý · đường cong RF trước rule AutoLine · sổ thay đổi đại diện từng bước · độ bất định
ID: ALN-EXP-062 | Version: v1.1 | Status: DONE (QĐ 210 APPROVED; gồm C0a) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 201 / 205 / 209 ([nguồn](../../docs/records/source/20261109_andy_aln_qd209_reset_do_lai_nen.md)) · [EXP-053](../ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/README.md) · [EXP-059](../ALN-EXP-059_20261109_GOP_SUA_AN_TOAN/README.md) · [EXP-060](../ALN-EXP-060_20261109_VET_CHI_GPT_BAT/README.md) · [EXP-061](../ALN-EXP-061_20261109_KHOI_PHUC_RF_YEU/README.md) · GPT.md 09/11 (đề xuất RESET 356 dòng · thẩm định v0.1 382 dòng) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: chưa có (viết sau khi duyệt) | Phần nặng: `runs/ALN-EXP-062/`
Dự án: AutoLine (project_id: autoline) | Loại: **chẩn đoán nền** — không tìm cấu hình thắng | Train? **KHÔNG** · GPT? **KHÔNG** · 0 USD · GPU máy Andy **chỉ để suy luận lại** C0a (QĐ 201) · Thay đổi vận hành: **KHÔNG**
Stage: 0
Backlog: **ALN-216** (RESET đo lại nền)

> **Gửi GPT cross-check:** tệp tự đủ — bối cảnh + số liệu ở **Phụ lục A**; bảng tiếp nhận ý kiến lần 1 ở **§9**; câu hỏi cho lần kiểm này ở **§8**.

## 1. Mục tiêu — vì sao RESET
17 thử nghiệm gần nhất (EXP-045 → 061): **chẩn đoán đều ĐẠT** (045 · 053 · 060), **cải tiến đều KHÔNG ĐẠT / CHƯA ĐỦ** (048 – 051 · 054 – 056 · 059 · 061). Phân tích phiên 31 nêu 4 nguyên nhân có thể:
1. **Hậu xử lý thay đổi / làm mất đại diện của vết** — EXP-053: đại diện theo IoU 0,3 giảm 54 → 27 / 55 qua gate + IoMin + top-7 (**theo tâm chỉ 55 → 45**), U2 giảm thêm; EXP-060: 15 / 18 vết "chỉ GPT bắt" có box RF ôm vết nhưng điểm < 0,10.
2. **Nhãn chưa ổn** — GT thiếu vết (EXP-045: 19 / 85 box bị xoá là `vet_chua_ve`); crushed đổi định nghĩa (QĐ 138) sau khi checkpoint `p23` đã học nhãn cũ.
3. **Luật kết luận cũ vượt cỡ mẫu** — Q4 30 ảnh / 55 vết, pilot 23 ảnh, cùng ~15 video; "KTC < 0 mọi seed" coi seed như đơn vị độc lập; "R giảm ≤ 0,02" ≈ 1 vết.
4. **Train lại bị chấm qua pipeline B0** đã chỉnh theo `p23`.

**Câu hỏi chính (một giả thuyết):** *Trước các rule hậu xử lý của AutoLine, RF-DETR cung cấp bao nhiêu box hữu ích ở mỗi mức thao tác — và mỗi bước của pipeline B0 làm thay đổi đại diện của từng vết thế nào (mất hẳn · lệch hình · gộp)?*

Đây là **phép đo trung lập**: kết quả nào cũng là kết quả. Ba tình huống và hướng đi tương ứng (khoá trước):
| Kết quả | Chẩn đoán | Hướng |
|---|---|---|
| C0 recall cao, B0 thấp ở cùng mức thao tác | hậu xử lý đang chặn detector | sửa hậu xử lý |
| C0 recall cũng thấp | detector chưa thấy / định vị đủ vết | nhãn · dữ liệu · huấn luyện |
| C0 recall cao nhưng thao tác quá nhiều | detector thấy nhưng xếp hạng / precision kém | cải thiện điểm / xếp hạng, không chỉ tăng recall |
Ngoài ra: nếu các checkpoint gần trùng ở C0 → vấn đề không nằm ở seed / âm khó mà ở dữ liệu, định nghĩa lớp, khả năng học dạng vết.

## 2. Kế hoạch (khoá trước khi chạy)
### 2.0 Đóng băng (QĐ 209)
Trong thời gian EXP-062: **không thêm rule mới** (không lọc hình học / DINO / G2c / ngưỡng lớp / ngoại lệ). Không đổi cấu hình vận hành. Không train. Không sửa nhãn. Không chọn ngưỡng trên Q4.

### 2.1 Bước 1 — Kiểm kê dự đoán (trước khi viết code đo)
Lập **ma trận checkpoint × seed × tập × ảnh × điểm bắt đầu dữ liệu** và báo trước khi đo. Đã biết (V0, đọc code):
- Dự đoán RF đã lưu được sinh **theo ô 512 px** dọc dải cáp: mỗi ô `predict(threshold=0,01)` → ghép toạ độ → **NMS IoU 0,5 giữa các ô** (`nms_keep`, config EXP-021 `predict: {min_score: 0.01, nms_iou: 0.5}`). → Dữ liệu đã lưu **không phải pre-NMS**.
- RF-DETR chỉ trả **một lớp + một điểm** mỗi box, không có điểm theo từng lớp (EXP-061); lớp của model fold pilot không tách được crushed.
- Giới hạn số query / detection nội bộ RF-DETR mỗi ô: **chưa kiểm** → ghi ở kiểm kê.
- OOF pilot thật (ảnh không nằm trong phần train của fold): có cho `p23` (seed 0 / 1, dự đoán 5 fold — EXP-022 / 026 / 061). p33 / p33ak / p23ak: train trên cả pilot → **không có OOF pilot**, chỉ có Q4. Kiểm kê xác nhận lại từng ô.

### 2.2 Cấu hình (cố định, không chọn tham số mới; thứ tự xử lý ghi theo `stage1_nhap.yaml` + commit code)
| Mã | Mô tả | Mục đích |
|---|---|---|
| **C0a** | RF, mỗi ô điểm ≥ 0,01, **không NMS nào** (cả giữa các ô); chỉ `p23` — cần **suy luận lại trên GPU máy** (như EXP-061, kiểm tái lập với bản đã lưu sau khi áp NMS 0,5) | gần đầu ra thô nhất có thể; nếu thiếu → ghi giới hạn, không gọi C0b là "thô" |
| **C0b** | RF đã lưu = mỗi ô ≥ 0,01 + NMS IoU 0,5 giữa ô; quét ngưỡng t ∈ {0,01 · 0,05 · 0,10 · 0,20 · 0,30 · 0,40 · 0,50} | **đường cong chính**: "hiệu năng RF trước các rule hậu xử lý của AutoLine"; mọi checkpoint |
| **C1** | RF + gate theo ảnh + IoMin + top-7 + mask dải cáp + gộp dài; **không GPT → không có U2** | tổn thất do các rule RF |
| **C2** | B0 = GPT + RF hiện hành (khoá `stage1_nhap.yaml`, commit code, checkpoint, seed như EXP-053 / 054; kiểm tái lập số B0 cũ 4,19 Q4 / 4,63 pilot trước khi đo) | mốc vận hành |
| **C3** | S3 (B0 + RF ≥ 0,10 + U2 giữ RF, EXP-059) = **ứng viên hậu xử lý có tín hiệu tốt nhất đã đo — chưa đủ bằng chứng** | tham chiếu |
U2 chỉ có ở C2 / C3. Checkpoint: **`p23` chính**; p33 · p33ak · p23ak phụ (chỉ C0b / C1 / C2 trên Q4). C0a không phải cấu hình vận hành.

### 2.3 Đo
- **(A) Đường đánh đổi** C0a / C0b theo t, so điểm C1 / C2 / C3: thao tác / ảnh (xoá box sai + vẽ thêm vết thiếu; báo riêng kéo sửa) ↔ R tâm · R@0,3 · R@0,5 · P@0,3; số box / ảnh; mỗi checkpoint · seed · tập; tách good / có lỗi; theo lớp (crushed riêng).
- **(B) Sổ thay đổi đại diện từng bước** (thô → NMS giữa ô → gate → IoMin → top-7 → U2 → mask → gộp dài), mỗi vết GT xếp **một trong 4 trạng thái** sau mỗi bước, báo **số đếm + ID vết**:
  1. **mất hẳn** — không box nào chứa tâm vết;
  2. **đúng chỗ, lệch hình** — còn theo tâm, không đạt IoU 0,3;
  3. **đại diện IoU** — đạt IoU ≥ 0,3;
  4. **bị gộp** — box chứa tâm ≥ 2 vết GT (`hop_le` nếu các vết cách ≤ khe gộp QĐ 164, ngược lại `nham`).
  Hai cách truy vết song song: **ghép 1–1 (Hungarian)** cho số đại diện hợp lệ, và **phả hệ box** (box nào bị bỏ ở bước nào, lý do; box gộp từ box nào). Không suy "box X bị loại" chỉ từ chênh số ghép giữa hai bước. Sổ **không giả định giảm đơn điệu** (gộp dài có thể tạo đại diện mới).
- **(C) Danh sách audit** (máy lập, không giao CVAT — QĐ 192; không tự sửa GT), thứ tự ưu tiên: ① 18 vết EXP-060 (RF định vị nhưng điểm thấp?) · ② box RF đúng bị U2 loại · ③ crushed điểm thấp — tách: RF đoán lớp khác / điểm thấp / GT đã đổi nhãn QĐ 138 mà checkpoint học nhãn cũ (không có điểm theo lớp → ghi giới hạn) · ④ box gộp nhiều vết · ⑤ RF điểm ≥ 0,3 không có GT (**nghi vấn**, không mặc định là vết thật). Trang bấm đúng / sai chỉ khi Andy muốn — **không** thành việc gán nhãn mới trong EXP-062.
- **(D) Độ bất định — không dùng làm bằng chứng xác nhận:**
  - **D1 hiện tại:** Δ thao tác **ghép cặp theo ảnh** (cùng ảnh, cùng seed) giữa C0b@t / C2 / C3; bootstrap **cụm theo video**; báo trung bình + KTC 95 % + số video + số ảnh; pilot · Q4 riêng, gộp chỉ mô tả. Biến thiên giữa seed báo **riêng** (seed không phải đơn vị độc lập).
  - **D2 MDE dự kiến:** mô phỏng từ phân bố Δ theo video, α = 0,05, power 80 %, theo số video độc lập giả định (5 · 10 · 15 · 20 · 30) → Δ nhỏ nhất phát hiện được. Ghi rõ: ước lượng sơ bộ từ ~15 video cũ, không đảm bảo cho video mới.
- **(E) Kiểm kê tập độc lập:** liệt kê video LineVue **chưa** tham gia train / chọn rule / chấm (ngoài ~15 video); số ảnh; có GT chưa. Báo theo 3 cấp: **(1)** video mới có GT · **(2)** video mới chưa có GT (vd `inspection_14`) — nếu dùng: khoá mẫu ảnh trước, GT vẽ **không nhìn box dự đoán** · **(3)** chỉ còn cụm khung mới trong video cũ — ghi rõ "kiểm nội bộ, không phải xác nhận theo video". Không chấm gì trên tập này ở EXP-062.

- **(F) Độ nhạy vùng dày đặc (iscrowd) — chỉ đo, không đổi thước chính** (RPT-035 §3.4 / Đ8; REF-016 v1.4 V8 / §3.4): nhãn hiện **không có `region_box`** (task 59 chưa xác minh, 0 region) → máy **đánh dấu ô nghi vùng dày đặc** trên GT: ≥ 3 box GT cùng lớp, khe < 0,5 bề rộng sợi (số tạm từ QĐ 164; K thật đo ở ALN-210) → bao chúng thành `vung_gia` (vùng giả định). Chấm lại B0 / S3 theo §3.4: box máy nằm trong `vung_gia` (IoMin ≥ 0,7) không tính FP; vùng TP khi hợp box máy cùng lớp phủ ≥ 50 % (X tạm; báo thêm 30 % / 70 %). Báo: số ảnh / vết rơi vào `vung_gia` · Δ P@0,3 · Δ thao tác so chấm thường · danh sách ô cho Andy xem (không bắt buộc). **Mục đích:** biết vấn đề vùng dày đặc **lớn hay nhỏ** trước khi đầu tư nhãn vùng (ALN-210). **Không** chọn K / X ở đây; không dùng số này làm số chính.
- **(G) Bảng tiến độ + tham chiếu** (RPT-035 bài học 2–4): (G1) dòng cộng dồn ① nháp thô (U2 top-10, chưa lọc, chưa gộp) → ② + gộp vết dài → ③ B0 → ④ S3 trên **cùng code, cùng lượt chạy** (đổi bước ③ từ V1 → V0); (G2) **tách bước ③**: chỉ top-7 · chỉ lọc dải cáp · cả hai; (G3) tham chiếu **"vẽ tay = số vết / ảnh"** cạnh mọi thao tác / ảnh; (G4) mọi chỉ số tách **ảnh có vết / ảnh trống** (Q4 1 / 3 ảnh trống — RPT-035 H3); (G5) cỡ box người theo tập (pilot · Q4) cạnh cỡ box máy.

### 2.4 Gộp pilot + Q4
| Phân tích | Gộp? |
|---|---|
| Sổ thay đổi từng bước · kiểm kê box / vết | có (báo kèm riêng từng tập) |
| Phân bố điểm RF · lớp · hình học · box rác | có, tách tập |
| Dao động giữa seed | mô tả |
| Ước lượng tổng quát hoá · xác nhận cấu hình | **không** |
Khi gộp: báo số video thật, số ảnh / vết mỗi tập, cách trọng số (theo ảnh hay video). Không coi 23 + 30 là 53 quan sát độc lập.

### 2.5 Kết luận của EXP-062 (mô tả, không xếp thắng / thua)
Trả lời 4 câu:
1. Ở cùng mức thao tác với B0 (4,19 Q4 / 4,63 pilot), C0b (và C0a nếu có) đạt R tâm / R@0,3 bao nhiêu — cao hơn / ngang / thấp hơn B0 (kèm D1)?
2. Bước nào thay đổi đại diện nhiều nhất — tách **mất hẳn** / **lệch hình** / **gộp** (số đếm, theo lớp)?
3. 4 checkpoint khác nhau ở C0b không, so với dao động giữa seed?
4. Độ bất định D1 và MDE dự kiến D2 → các Δ cũ (vd S3 −0,20 Q4) nằm trong hay ngoài vùng đo được?
**ĐẠT** = trả lời được cả 4 câu bằng số · **CHƯA ĐỦ** = thiếu ≥ 1 câu (nêu lý do: vd không có C0a). Không đổi cấu hình vận hành dù kết quả thế nào (Andy quyết riêng).

### 2.6 Đề xuất luật kết luận cho EXP **sau** (đưa vào QĐ riêng sau EXP-062; không áp ngược EXP cũ)
| Mức | Điều kiện | Hành động |
|---|---|---|
| **A — Có bằng chứng cải thiện** | KTC Δ thao tác (ghép cặp, cụm video) cho thấy lợi **và** recall **không thua kém** theo biên khoá trước (đặt bằng số vết, có KTC) **và** gộp nhầm đạt tiêu chí | được đề xuất đổi cấu hình |
| **B — Tín hiệu tích cực, chưa đủ bằng chứng** | cùng chiều nhưng KTC chứa 0, hoặc chưa có video độc lập | giữ làm ứng viên, **không** vận hành |
| **C — Có bằng chứng gây hại** | recall giảm quá biên · mất vết quan trọng · gộp nhầm tăng | bỏ / thiết kế lại |
| **D — Không kết luận được** | thiếu dữ liệu, lỗi truy vết, thiếu dự đoán thô, GT không tin được | không dùng để quyết định |
- **Không** dùng "Δ < MDE" hay "0 vết mất" để nâng B lên A: 0 / 55 vết mất vẫn cho cận trên 95 % tỉ lệ mất ≈ 5,5 % (coi vết độc lập; tương quan theo video → rộng hơn).
- Thay "KTC < 0 mọi seed" bằng **KTC Δ ghép cặp, cụm theo video**; seed báo riêng.
- "R giảm ≤ 0,02" → **biên không thua kém** đặt trước bằng số vết + video. "Precision không giảm" → báo cáo, không là luật tuyệt đối. "Gộp nhầm không tăng" → giữ, với định nghĩa §2.3 (B4).
- Mỗi EXP **một giả thuyết**; đổi ≥ 2 cơ chế → ablation từng cái. So train lại ở **C0b** cạnh B0.
- **Luật dừng:** 2 EXP liên tiếp **cùng giả thuyết, cùng hướng** không lên được mức A → dừng nhánh; không áp cho EXP chẩn đoán; mở giả thuyết mới phải nêu bằng chứng mới.
- Pilot để phát triển; tập xác nhận khoá trước, dùng một lần.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3. Nhãn LineVue v1.5 LVL không dùng (QĐ 92).

## 3. Cách chạy (sau khi duyệt)
| Bước | Việc | Đầu ra |
|---|---|---|
| 1 | Kiểm kê dự đoán (§2.1) | ma trận checkpoint × seed × tập × ảnh × điểm bắt đầu |
| 2 | Test trước: `tests/test_reset_do_lai_nen.py` — C0a không NMS · 4 trạng thái vết · phả hệ box · Δ ghép cặp + bootstrap cụm · MDE mô phỏng trên dữ liệu giả có Δ biết trước | test đỏ → xanh |
| 3 | Suy luận lại C0a `p23` (GPU máy, chỉ suy luận) + kiểm tái lập | `runs/ALN-EXP-062/preds_c0a/` |
| 4 | Chạy C0a / C0b / C1 / C2 / C3 | đường cong (A) |
| 5 | Sổ thay đổi đại diện | (B) theo ID vết |
| 6 | Danh sách audit | (C) |
| 7 | Độ bất định + MDE + kiểm kê video | (D) (E) |
| 7b | Vùng dày đặc giả định + bảng cộng dồn / tham chiếu | (F) (G) |
| 8 | Báo cáo + sổ cái | trả lời 4 câu §2.5 |
Lệnh: `python scripts/run_exp.py ALN-EXP-062 -- python experiments/ALN-EXP-062_20261109_RESET_DO_LAI_NEN/rs.py --buoc <...>`. Thời gian: ước tính sau bước 1 (không cam kết trước); phần CPU dự kiến ngắn vì dùng dự đoán đã lưu.

## 4. Kết quả — phần CPU, run `20261109t153026z-812a3b` (V0, `ket_qua.json`); 0 USD, 0 GPT. **C0a (suy luận lại không NMS) chưa chạy — GPU đang train EXP-063, chạy sau.**
### 4.1 Kiểm kê (§2.1, E)
- Pilot: 23 ảnh · 76 vết · **3,30 vết / ảnh** · 15 video · 5 ảnh trống · OOF `p23` seed 0 / 1. Q4: 30 ảnh · 55 vết · **1,83 vết / ảnh** · 13 video · **10 ảnh trống** · `p23` seed 0–2 + p33 / p33ak / p23ak.
- Dự đoán đã lưu = mỗi ô điểm ≥ 0,01 + NMS IoU 0,5 giữa ô → mọi "C0" dưới đây là **C0b**.
- **Video (E):** kho 2.241 ảnh = 17 video + 39 ảnh lẻ không rõ video. 15 video đã dùng (pilot / Q4 / E2-E3 / L01). **Chưa dùng: `inspection_09` (194 ảnh — chỉ 10 khung chấm điểm, không GT box) · `inspection_14` (226 ảnh, chưa GT)** → **cấp 2** (video mới chưa có GT). Không có cấp 1.

### 4.2 (A) Đường cong RF trước rule vs B0 — thao tác / ảnh · P@0,3 · R@0,3 · R tâm
![đường cong](figs/exp062_duong_cong.png)
| Cấu hình | Pilot | Q4 |
|---|---|---|
| C0b@0,10 | 8,74 · 0,22 · 0,72 · **0,84** | 13,30 · 0,10 · 0,80 · **0,95** |
| C0b@0,20 | 3,80 · 0,39 · 0,47 · 0,60 | 4,39 · 0,20 · 0,55 · 0,81 |
| C0b@0,30 | 3,02 · 0,49 · 0,32 · 0,42 | 2,22 · 0,31 · 0,33 · 0,56 |
| C1 RF + rule, không GPT | 3,80 · 0,39 · 0,49 · 0,62 | 3,10 · 0,22 · 0,38 · 0,67 |
| **C2 = B0** | **4,63 · 0,33 · 0,55 · 0,74** | **4,19 · 0,16 · 0,39 · 0,77** |
| C3 = S3 | 4,46 · 0,34 · 0,54 · 0,73 | 3,99 · 0,17 · 0,39 · 0,77 |
| *vẽ tay = số vết / ảnh* | *3,30* | *1,83* |
Q4 checkpoint khác (C0b, thao tác · R tâm): @0,20 p33 7,69 · 0,85 · p33ak 5,06 · 0,81 · p23ak 4,81 · 0,78 · @0,30 p33 4,10 · 0,75 · p33ak 3,07 · 0,66 · p23ak 2,93 · 0,67 — các đường **gần trùng** đường p23 (hình phải).

### 4.3 (B) Sổ thay đổi đại diện — B0, trung bình / seed
![sổ thay đổi](figs/exp062_so_thay_doi.png)
| Bước | Pilot (76 vết): IoU · lệch hình · **mất hẳn** | Q4 (55 vết): IoU · lệch hình · **mất hẳn** |
|---|---|---|
| thô | 73 · 3 · 0 | 54 · 1 · 0 |
| gate theo ảnh | 68 · 6 · 2 | 46 · 4 · **6** |
| IoMin | 54 · **18** · 4 | 30 · **19** · 6 |
| top-7 | 48 · 16 · **12** | 27 · 18 · **10** |
| U2 | 39 · **23** · 14 | 19 · **24** · 12 |
| mask | 39 · 23 · 14 | 19 · 24 · 12 |
| gộp dài | 42 · 17 · **18** | 21 · 22 · 12 |
- **Mất hẳn** chủ yếu ở **top-7** (pilot +8) và **gate theo ảnh** (Q4 +6); gộp dài pilot +4 (tâm box gộp rơi ra ngoài vết mảnh). **Lệch hình** sinh ở **IoMin** (+12 / +15) và **U2** (+7 / +6 — box GPT thay box RF).
- Cuối B0: pilot mất hẳn 18 / 76 (24 %) · Q4 12 / 55 (22 %). Lớp QĐ 138 của vết mất hẳn (vết × seed): pilot long scratch 28 · crushed 5 · deposit 2; Q4 long scratch 27 · deposit 9.

### 4.4 (C) Danh sách audit (`ket_qua.json → audit`)
Pilot 69 lượt vết × seed không đại diện IoU ở cuối B0 (mất hẳn 35 · lệch hình 34; mỗi mục ghi box RF / GPT chứa tâm + điểm + lý do bị bỏ) + 7 box RF ≥ 0,3 không GT · Q4 101 + 17. Chưa đưa Andy xem (không bắt buộc).

### 4.5 (D) Độ bất định — Δ thao tác ghép cặp theo ảnh, KTC 95 % bootstrap cụm video (so B0)
| So B0 | Pilot (seed 0 · 1) | Q4 (seed 0 · 1 · 2) |
|---|---|---|
| C3 = S3 | −0,22 [−0,52; 0,06] · −0,13 [−0,41; 0,09] | −0,17 [−0,48; 0,00] · −0,33 [−0,65; 0,00] · −0,10 [−0,29; 0,00] |
| C1 (bỏ GPT) | −1,00 [−1,67; −0,42] · −0,65 [−1,19; −0,11] | −0,87 · −1,20 · −1,20 (KTC đều < 0) |
| top-7 riêng (G3a) | 0,00 · +0,09 | +0,07 · +0,17 · +0,07 |
**MDE dự kiến (D2, α 0,05, power 80 %, từ phân bố Δ S3 − B0 theo video):** pilot N = 5 / 10 / 15 / 20 / 30 video → 0,46 / 0,34 / **0,28** / 0,26 / 0,22 thao tác / ảnh · Q4 → 0,24 / 0,22 / **0,18** / 0,16 / 0,14. Ước lượng sơ bộ từ ~15 video cũ.

### 4.6 (F) Vùng dày đặc giả định (≥ 3 vết cùng lớp, khe ≤ 0,5 sợi) — B0
Pilot: 5 vùng / 15 vết; box máy được miễn FP rất ít → P@0,3 0,319 → 0,320, giảm xoá 0,02 / ảnh. **Q4: 3 vùng / 12 vết; 13 box máy được miễn → P@0,3 0,157 → 0,174, giảm xoá 0,44 / ảnh.** Vùng TP (phủ ≥ 50 %): pilot 3 / 5 · Q4 0,3 / 3. (P tính lại bằng ghép riêng không trừ `bat_dinh` → lệch ~0,01 so bảng chính.)

### 4.7 (G) Bảng cộng dồn cùng code (V0 — thay số V1 của RPT-035)
| Bước | Pilot thao tác · P@0,3 · R tâm | Q4 thao tác · P@0,3 · R tâm |
|---|---|---|
| ① U2 top-10, chưa lọc, chưa gộp | 6,93 · 0,22 · 0,83 | 5,91 · 0,11 · 0,82 |
| ② + gộp vết dài | 5,72 · 0,28 · 0,77 | 4,90 · 0,15 · 0,78 |
| ②+ top-7 (chưa lọc) | 4,67 · 0,33 · 0,74 | 4,29 · 0,16 · 0,77 |
| ②+ lọc dải cáp (top-10) | 5,50 · 0,29 · 0,77 | 4,73 · 0,15 · 0,78 |
| ③ B0 (top-7 + lọc) | 4,63 · 0,33 · 0,74 | 4,19 · 0,16 · 0,77 |
| ④ S3 | 4,46 · 0,34 · 0,73 | 3,99 · 0,17 · 0,77 |
→ Bước ③ gần như toàn bộ là **top-7** (pilot −1,05 · Q4 −0,61); lọc dải cáp thêm −0,04 / −0,10. **Cỡ box (trung vị cạnh ngắn × dài):** người pilot 31 × 180 · Q4 **58 × 292**; máy B0 pilot 25 × 128 · Q4 27 × 137.

### 4.8 C0a — suy luận lại `p23` không NMS (GPU, run `20261109t172216z-5d285a`; đo lại `--buoc do` run sau đó)
**Kiểm tái lập:** áp NMS 0,5 lên C0a → khớp bản đã lưu ở **mọi ảnh** (pilot 25 / 25 ảnh suy luận × 2 seed · Q4 30 / 30 × 3 seed). C0a: ~16 nghìn box pilot · ~24 nghìn box Q4 / seed.
| Ngưỡng | Pilot C0a: thao tác · P@0,3 · R tâm | Pilot C0b | Q4 C0a | Q4 C0b |
|---|---|---|---|---|
| 0,10 | 27,72 · 0,08 · 0,849 | 8,74 · 0,22 · 0,842 | 48,63 · 0,03 · 0,945 | 13,30 · 0,10 · 0,945 |
| 0,20 | 9,35 · 0,16 · 0,605 | 3,80 · 0,39 · 0,599 | 12,18 · 0,09 · 0,812 | 4,39 · 0,20 · 0,812 |
| 0,30 | 5,35 · 0,23 · 0,428 | 3,02 · 0,49 · 0,421 | 4,47 · 0,15 · 0,564 | 2,22 · 0,31 · 0,558 |
→ NMS 0,5 giữa ô **gần như không mất vết** (R tâm chênh ≤ 0,007) và bỏ ~2 / 3 box trùng do ô chồng. C0b là điểm "thô" hợp lệ; kết luận §5 câu 1 **giữ nguyên**.
![C0a vs C0b](figs/exp062_c0a_c0b.png) ![cỡ box](figs/exp062_co_box.png)
*Trái: C0a (tím) vs C0b (xanh) cùng ngưỡng. Phải: cỡ box người vs máy (trung vị).*
**Báo cáo Word cho Andy:** [ALN-EXP-062_BAO_CAO_v1.1.docx](ALN-EXP-062_BAO_CAO_v1.1.docx) (nguồn [BAO_CAO_EXP062_v1.1.md](BAO_CAO_EXP062_v1.1.md); 4 hình · 5 bảng).

## 5. Kết luận: **ĐẠT** — trả lời được 4 câu §2.5 bằng số; C0a đã bổ sung (§4.8)
**ĐẠT** (mục tiêu chẩn đoán, đủ phần CPU + C0a).
1. **Ở cùng mức thao tác, RF trước rule KHÔNG tốt hơn B0:** pilot B0 (4,63 · R tâm 0,74) nằm **trên** đường C0b (nội suy ở 4,63 ≈ 0,64 — V1); Q4 B0 nằm **trên đường** (≈ 0,77–0,79). → Hậu xử lý **không chặn** detector ở mức vận hành; GPT bù recall ở pilot. Đây là **tình huống 3** (§1): RF **thấy** vết (R tâm 0,84 pilot / 0,95 Q4 ở ngưỡng 0,10) nhưng **xếp hạng kém** — muốn giữ recall đó phải xoá 8,7 / 13,3 box / ảnh.
2. **Bước thay đổi đại diện nhiều nhất:** mất hẳn — top-7 (pilot) · gate theo ảnh (Q4); lệch hình — IoMin · U2. Cuối B0 ~22–24 % vết mất hẳn; phần còn lại phần lớn **lệch hình** (đúng chỗ, sai cỡ — cỡ box máy nhỏ hơn người, nhất là Q4).
3. **4 checkpoint gần trùng ở C0b** (Q4) — khớp EXP-053; train lại kiểu 049–051 không đổi năng lực detector. (Dao động seed của C0b chưa tách riêng — ghi giới hạn.)
4. **Δ của S3 (−0,10…−0,33) nằm dưới / sát MDE** (pilot 0,28 · Q4 0,18 với 15 video) → không thể kết luận với cỡ mẫu này, đúng như phân tích RESET. Bỏ GPT (C1) giảm 0,65–1,20 thao tác — **vượt MDE** — nhưng mất R tâm 0,10–0,12.
- **Thêm (F):** vùng dày đặc **đáng kể ở Q4** (−0,44 xoá / ảnh nếu chấm vùng), nhỏ ở pilot → ALN-210 có giá trị cho Q4 / ảnh nhiều vết li ti.
- **Đổi bước ③ RPT-035 từ V1 → V0:** đóng góp chính là **top-7**, không phải lọc dải cáp.
Không đổi cấu hình vận hành (Andy quyết riêng).

## 6. Đánh giá, bài học
- Giả thuyết "hậu xử lý chặn detector" (phân tích RESET nguyên nhân 1) **chỉ đúng một phần**: các bước có làm mất / lệch vết, nhưng thay chúng bằng RF thô **không** cho đánh đổi tốt hơn. Nút thắt là **điểm tin cậy RF** (xếp hạng) + **cỡ box máy** (lệch hình) — đúng hướng Đ2 (EXP-063) và Đ8.
- Kiểm kê video bằng so khớp chuỗi cho kết quả sai lần đầu (`inspection_09 / 14` bị tính "đã dùng") → sửa sang khoá theo đường dẫn ảnh; bài học: kiểm kê phải dùng đúng hàm khoá video.
- "18 vết chỉ GPT bắt" (EXP-060) là **lượt vết × seed** (15 pilot / 2 seed + 3 Q4 / 3 seed) và lớp crushed theo **nhãn cũ** — RPT-035 / README cũ diễn đạt như 18 vết riêng.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.1 DONE | 2026-11-09 | Andy "chạy ngay để đóng EXP-062.": C0a suy luận lại GPU + đo lại — tái lập khớp mọi ảnh; NMS 0,5 không mất vết (§4.8); kết luận giữ. (Trạng thái tạm trả APPROVED để run_exp chạy phần C0a thuộc kế hoạch đã duyệt.) |
| v1.0 DONE (CPU) | 2026-11-09 | QĐ 210 chạy: §4–§6 phần CPU (A B C D E F G) — RF trước rule không tốt hơn B0 ở cùng thao tác (tình huống 3); mất hẳn ở top-7 / gate, lệch hình ở IoMin / U2; checkpoint gần trùng; S3 dưới MDE; vùng dày đặc đáng kể ở Q4; ③ = top-7. C0a chờ GPU |
| v0.3 DRAFT | 2026-11-09 | Andy "làm ngay từng phần cho tôi kế hoạch thử ngay" (sau RPT-035): thêm **(F)** độ nhạy vùng dày đặc kiểu iscrowd trên vùng giả định (chỉ đo) · **(G)** bảng cộng dồn ① → ④ cùng code (③ V1 → V0) · tách top-7 vs lọc dải cáp · tham chiếu vẽ tay · tách ảnh có vết / trống · cỡ box người vs máy. Đ2 tách thành [EXP-063](../ALN-EXP-063_20261109_TRAIN_LAI_NHAN_QD138/README.md) |
| v0.2 DRAFT | 2026-11-09 | Sửa theo GPT cross-check lần 1 (§9): C0 → C0a (không NMS, suy luận lại `p23`) + C0b (đã lưu, NMS 0,5 giữa ô) · C1 ghi rõ không U2 · C3 đổi tên "ứng viên, chưa đủ bằng chứng" · sổ tổn thất → **sổ thay đổi đại diện** 4 trạng thái + phả hệ box · MDE → D1 độ bất định (ghép cặp, cụm video) + D2 MDE dự kiến (α 0,05, power 80 %) · bảng gộp pilot + Q4 · audit có thứ tự · kiểm kê video 3 cấp · luật kết luận A / B / C / D thay "cùng chiều, không hại" · thêm bước kiểm kê dự đoán + kiểm tái lập B0 · bỏ cam kết < 30 phút |
| v0.1 DRAFT | 2026-11-09 | Viết theo QĐ 209 cho GPT cross-check |

## 8. Câu hỏi cho GPT cross-check lần 2 (v0.2)
1. Bảng §9 đã tiếp nhận đúng ý lần 1 chưa? Có ý nào hiểu sai / bỏ sót?
2. C0a chỉ cho `p23` (suy luận lại); các checkpoint khác chỉ C0b — đủ để trả lời câu 3 §2.5 không?
3. D2: mô phỏng MDE bằng cách lấy mẫu lại Δ theo video (có hoàn lại) cho N video giả định — chấp nhận được cho mục đích lập kế hoạch?
4. Biên không thua kém recall (§2.6 mức A): đề xuất con số cụ thể (theo số vết / tỉ lệ) phù hợp mục tiêu "giảm công người, không bỏ sót vết quan trọng"?
5. Còn điều gì khiến v0.2 chưa nên duyệt chạy?

## 9. Kiểm chéo — ý kiến GPT lần 1 (GPT.md 09/11, 382 dòng) → tiếp nhận
| # | Ý GPT | Nhận? | Sửa ở |
|---|---|---|---|
| 1 | Gọi C0 là "đường cong RF trước rule AutoLine", không phải "năng lực detector thực" | nhận | tiêu đề · §2.2 C0b |
| 2 | C0 cần khoá điểm bắt đầu dữ liệu; tách C0a (không NMS thêm) / C0b (+ NMS 0,5) | nhận + kiểm code: dữ liệu đã lưu **đã** qua NMS 0,5 giữa ô → C0a cần suy luận lại | §2.1 · §2.2 |
| 3 | C1 không có GPT → không có U2; ghi rõ | nhận | §2.2 |
| 4 | C2 khoá yaml + code + checkpoint + seed, không dùng code mới khác B0 cũ | nhận + thêm kiểm tái lập số B0 | §2.2 |
| 5 | C3 không gọi "an toàn tốt nhất" | nhận | §2.2 · §1 |
| 6 | Không đánh đồng mất IoU với mất vết (tâm 55 → 45, không phải ½) | nhận — sửa diễn đạt v0.1 / phân tích phiên 31 | §1 mục 1 · §2.3 (B) |
| 7 | Sổ 4 trạng thái + ID vết; ghép 1–1 + phả hệ box; không giảm đơn điệu | nhận | §2.3 (B) |
| 8 | MDE ≠ KTC loại trừ 0 → tách D1 độ bất định / D2 MDE dự kiến (α, power, đơn vị video) | nhận | §2.3 (D) |
| 9 | Seed không phải đơn vị độc lập | nhận | §2.3 (D) · §2.6 |
| 10 | Gộp pilot + Q4 chỉ cho chẩn đoán, báo riêng, không coi 53 quan sát độc lập | nhận | §2.4 |
| 11 | Thứ tự audit ①–⑤; crushed tách nguyên nhân; box điểm cao không GT chỉ là nghi vấn | nhận | §2.3 (C) |
| 12 | Trang xem không thành việc gán nhãn mới | nhận | §2.3 (C) |
| 13 | Tập độc lập 3 cấp; GT mới không nhìn box dự đoán; cụm khung ≠ độc lập | nhận | §2.3 (E) |
| 14 | "Cùng chiều, không hại" không chứng minh an toàn; 0 / 55 → cận trên ~5,5 % | nhận — bỏ, thay A / B / C / D | §2.6 |
| 15 | KTC loại trừ 0 chưa đủ vận hành; kiểm riêng recall / vết quan trọng / gộp nhầm / rác / sửa hình | nhận | §2.6 mức A · §2.3 (A) |
| 16 | Không nâng B → A bằng "Δ < MDE"; không thua kém cần biên đặt trước | nhận; con số biên hỏi lại ở §8 câu 4 | §2.6 |
| 17 | Luật dừng: cùng giả thuyết + hướng; không áp chẩn đoán; giả thuyết mới cần bằng chứng mới | nhận | §2.6 |
| 18 | Ràng buộc: giữ QĐ của Andy; sửa luật thống kê do Claude đặt | nhận | §2.6 · Phụ lục A.4 |
| 19 | Phép đo trung lập — C0 không hơn B0 thì quay về detector / nhãn | nhận | §1 bảng 3 tình huống |
| 20 | Không cam kết < 30 phút trước khi kiểm kê | nhận | §3 |
| 21 | Giữ trong EXP-062, không tạo EXP-063 | nhận | — |
Không có ý nào bị từ chối.

---
## Phụ lục A — Bối cảnh tự đủ cho GPT
### A.1 Dự án
AutoLine = pipeline tự gán nhãn lỗi dây cáp điện cao thế (ảnh LineVue của khách Kinectrics). Mục tiêu: **giảm công người gán nhãn** — máy điền sẵn box + lớp, người xác nhận / sửa. Thước chính: **thao tác / ảnh** (xoá box sai + vẽ thêm vết thiếu) kèm recall (R tâm = ghép theo tâm; R@0,3 = IoU 0,3 — QĐ 161). Detector: RF-DETR Small khởi tạo Hydro (`p23_hydro1`), train trên RTX 2060 6 GB (~500 s / lượt). Nháp Stage 0 = GPT zero-shot box (đã lưu, không gọi lại) + RF-DETR.

### A.2 Pipeline B0 hiện hành (`configs/stage1_nhap.yaml`)
RF theo ô 512 px (điểm ≥ 0,01, NMS 0,5 giữa ô) + GPT box → **gate theo ảnh** (điểm RF cao nhất của ảnh < 0,3 → bỏ mọi box RF của ảnh) → **IoMin** NMS → **top-7** box RF / ảnh → **U2** (GPT ∪ RF; RF bị GPT bao chứa thì bỏ) → mask dải cáp → **gộp vết dài** (khe 0,5 bề rộng sợi, QĐ 164).

### A.3 Số liệu đã đo (V0, dự đoán đã lưu)
**EXP-053 — Q4 30 ảnh, 55 vết, 3 seed, B0:**
| Model | gate 0,3 (B0) thao tác / R tâm / R@0,3 | box ≥ 0,1 | box ≥ 0,2 | box ≥ 0,3 |
|---|---|---|---|---|
| p23 | **4,19** / 0,77 / 0,39 | 4,03 / 0,77 / 0,39 | 3,80 / 0,75 / 0,36 | 3,67 / 0,68 / 0,31 |
| p33 (+L01) | 4,89 / 0,78 / 0,36 | 4,56 / 0,79 / 0,36 | 4,22 / 0,78 / 0,35 | 3,90 / 0,76 / 0,33 |
| p33ak (+L01 +âm khó) | 4,71 / 0,79 / 0,37 | 4,26 / 0,78 / 0,36 | 4,04 / 0,76 / 0,34 | 3,86 / 0,73 / 0,31 |
| p23ak (âm khó) | 4,82 / 0,78 / 0,38 | 4,42 / 0,78 / 0,38 | 4,01 / 0,76 / 0,36 | 3,71 / 0,73 / 0,35 |
Vết còn đại diện theo bước (p23, IoU 0,3 · tâm, / 55): thô 54,0 · 55,0 → gate + IoMin + top-7 26,7 · 45,0 → U2 19,3 · 43,0 → mask 19,3 · 43,0 → gộp dài 21,3 · 42,3. (Theo tâm mất 10 / 55 ở gate + IoMin + top-7; phần lớn chênh IoU là **lệch hình**, chưa phải mất hẳn.)

**EXP-059 — S3 (RF ≥ 0,10 + U2 giữ RF):** thao tác pilot 4,63 → 4,46 · Q4 4,19 → 3,99; Q4 0 vết mất, pilot mất 1 vết ở 1 seed; KTC 95 % Δ Q4 [−0,48; 0,00] · [−0,65; 0,00] · [−0,29; 0,00]; pilot [−0,52; 0,06] · [−0,41; 0,09] → CHƯA ĐỦ.

**EXP-061 — OOF pilot 23 ảnh, 2 seed:**
| Nhánh | Thao tác / ảnh | P@0,3 | R@0,3 | R tâm | Vết mất so B1 (IoU · tâm) | 15 vết EXP-060 còn |
|---|---|---|---|---|---|---|
| B0 | 4,63 | 0,328 | 0,546 | 0,737 | — | 15 |
| B1 = S3 | 4,46 | 0,337 | 0,540 | 0,730 | — | 15 |
| B1G1 (bỏ mọi GPT độc quyền) | 3,67 | 0,394 | 0,493 | 0,651 | 3,5 · 6,0 | 0 |
| B2 (GPT độc quyền → RF yếu đồng thuận) | 4,13 | 0,363 | 0,540 | 0,711 | 1,0 · 2,0 | 9 |
Suy luận lại khớp 100 % bản đã lưu; lớp do RF trả không tách được crushed.

**EXP-060:** 18 vết chỉ GPT bắt: 15 có box RF ôm vết nhưng điểm < 0,10; 11 / 18 là crushed.
**EXP-045:** audit box bị người xoá: 19 / 85 thực ra là vết chưa vẽ (GT thiếu).
**EXP-049 / 050 / 051** (train lại 3 kiểu, 3 seed): qua B0 đều không thắng p23 (Q4 4,71 – 4,89 vs 4,19).

### A.4 Ràng buộc đang áp
| Ràng buộc | Nguồn | Trong EXP-062 |
|---|---|---|
| Không gọi GPT, không GPU thuê, chỉ máy Andy | QĐ 201 (Andy) | giữ |
| Nhãn LineVue v1.5 cũ khoá | QĐ 92 (Andy) | giữ |
| Gold không bao giờ train | luật dự án | giữ |
| README EXP phải Andy duyệt trước khi chạy | QĐ 109 (Andy) | giữ |
| Không chọn ngưỡng trên Q4 | Claude đặt (EXP-053) | giữ |
| Không giao CVAT cho Andy | QĐ 192 (Andy) | giữ |
| KTC < 0 mọi seed · R giảm ≤ 0,02 · P không giảm · gộp nhầm không tăng | Claude đặt (EXP-048 – 061) | **đề xuất thay** bằng §2.6 (QĐ riêng sau EXP-062) |
Chủ trương QĐ 107: kế hoạch linh động, luật do AI đặt không phải luật cấm — có bằng chứng thì đề xuất đổi.
