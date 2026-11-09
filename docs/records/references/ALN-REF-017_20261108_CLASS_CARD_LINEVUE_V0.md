# ALN-REF-017 — Class Card LineVue v0: vết nào là lỗi, vẽ thế nào (dùng khi vẽ lại thước pilot)
ID: ALN-REF-017 | Version: v0.2 | Status: APPROVED (QĐ 175, [nguồn](../source/20261108_andy_aln_qd175_duyet_ref017_v02.md)) | Date: 2026-11-08
Nguồn: QĐ 173 (ngưỡng theo mắt người + đo mức máy) · QĐ 174 (khung Class Card v0 = cổng vẽ lại pilot) · lời Andy khi gán EXP-045 ([README](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) §4.1, [báo cáo Word](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/BAO_CAO_THU_NGHIEM.md)) · ALN-176 (139 box crushed xem lại — số theo bộ: `runs/ALN-176/ket_qua.json`, V0) · tư vấn [ALN-CONS-059](../consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) v1.0 (GPT lượt 3 #17 bảng phân nhóm · Q19 ranh giới hình thái · Q20–Q23) · **GPT cross-check REF-017 v0.1 ↔ Q20–Q23** ([ALN-CONS-060](../consultations/ALN-CONS-060_20261108_CONSULTATION_REPORT_GPT_NGUONG_VUNG_DAY_DAC_V8B.md) §2.1, nguyên văn `ALN-CONS-060/gpt_ref017_crosscheck_20261108_khoi_phuc.md`, 08/11 — 4 điểm sửa, §3.6) · 7 lớp Hydro [ALN-REF-015](ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) | Độ tin cậy: **V1** cho lời Andy / QĐ · **V3** cho câu chữ hình thái (chưa đo — số ngưỡng ở EXP-047) | Thẻ: nhãn, chuẩn lớp, LineVue
Dự án: AutoLine (project_id: autoline) · Backlog: **ALN-195** (phần v0) · dùng cùng [ALN-REF-016](ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) (cách vẽ box)

## 1. Tóm tắt — đọc phần này khi vẽ
1. **Người quyết vết nào là lỗi** (QĐ 173). Máy thấy được **không** có nghĩa là lỗi; máy không thấy **không** có nghĩa là không lỗi. Ngưỡng vẽ GT = **ngưỡng người** (`nguong_nguoi`); **không** lấy `max(nguong_nguoi, do_may)`. Vết người thấy là lỗi mà máy chưa bắt ổn định → ghi là **khoảng năng lực máy còn thiếu**, không đổi thành "không lỗi".
2. Mỗi dấu hiệu rơi vào **1 trong 4 nhóm**: **(A) lớp lỗi** → vẽ box có lớp · **(B) lỗi khi qua ngưỡng** → vẽ khi rõ, dưới ngưỡng không vẽ · **(C) tình trạng bề mặt** → **không box**, gắn thẻ cấp ảnh · **(D) không vẽ** (bụi, bóng, khe, kết cấu, phụ kiện).
3. Không chắc → **`bat_dinh`** (không tính TP / FP / FN), **không** ép thành "không lỗi".
4. Cỡ đo theo **bề rộng sợi** (cáp A 69 px · B 56 px · C 44 px / sợi); ví dụ 0,5 sợi ≈ 34,5 / 28 / 22 px. Số ngưỡng v0 **chưa có** → dùng ảnh mẫu; số vào bản sau khi EXP-047 ĐẠT. Con số 0,5 sợi chỉ dùng để **tách box scratch đứt quãng** (REF-016, QĐ 164), **không** dùng làm dải biên.
6. **Vùng biên cáp không bị phạt:** vết ở sát biên xét như vết ở giữa. Chưa có dải biên nào được chốt (EXP-047 đo khoảng cách tới biên dạng số liên tục, §3.6).
5. **Welded không bao giờ bị loại vì "mờ / dưới ngưỡng"** — lớp cần recall cao; nghi welded → vẽ hoặc `bat_dinh`.

## 2. Dùng cho
Vẽ lại thước pilot → Q4 → E3 (ALN-197, cổng = bản này, QĐ 174) · EXP-047 (đo ngưỡng) · ALN-209 (lọc cảnh báo) · Stage 1 duyệt nháp · chuẩn lớp đầy đủ ALN-195 (bản sau thay REF-015 cho LineVue).

## 3. Nội dung
### 3.1 Bảng nhóm (khung QĐ 174)
| Mục | Nhóm | Xử lý khi vẽ | Thẻ / thuộc tính |
|---|---|---|---|
| Bụi / bẩn / mốc đen (chấm, vệt ngắn) | **D không vẽ** | không box | mã N01 (audit) |
| Khe sợi bám bụi (vệt đen dài giữa 2 sợi) | **D không vẽ** | không box | N03 |
| Bóng / phản sáng · mép sáng sợi | **D không vẽ** | không box | N02 |
| Bề mặt thô / xù xì / kim loại nhô (vật liệu) | **C tình trạng** | không box | thẻ ảnh `tinh_trang_be_mat = tho` |
| Discoloration (biến màu hồng nhạt, gỉ nhẹ) | **C tình trạng** (Andy chốt: không phải lỗi) | không box | `tinh_trang_be_mat = discoloration` |
| Cáp oxy hoá / rỗ (nền xỉn, rỗ toàn dây) | **C tình trạng (tạm)** | không box nền; lỗ rỗ đơn lẻ nổi bật → `bat_dinh` | `tinh_trang_be_mat = oxy_hoa` / `ro` |
| Scratch li ti / scratch rất nhẹ | **B có ngưỡng** | vẽ khi rõ (≥ ngưỡng); dưới → không vẽ; sát → `bat_dinh` | — |
| Mòn nhẹ / vệt sáng nhẹ | **B có ngưỡng** | như trên; rõ mài mòn → lớp abrasion | — |
| **Abrasion** (mài mòn mảng sáng) | **A lớp** (mới — Hydro không có) | box ôm vùng mòn | lớp `abrasion` |
| **Scratch** (long scratch) | **A lớp** | box theo vệt; đứt quãng khe > 0,5 sợi → nhiều box | `long scratch` |
| **Crushed** | **A lớp** | chỉ khi có **biến dạng hình sợi** | `crushed` |
| **Deposit** | **A lớp** | phải khác bụi / mốc (xem 3.3) | `deposit` |
| **Welded** (gồm welded chạy dọc dây LineVue) | **A lớp** | luôn vẽ khi nghi; không loại vì mờ | `welded` + thuộc tính `welded_doc` |
| Broken / bent / spaced strand | **A lớp** (Hydro) | theo REF-015 | — |
Thẻ cấp ảnh **v0 dùng ngay:** thẻ `ca_anh` sẵn có trên CVAT (thêm giá trị `tinh_trang_be_mat`), **người gán xác nhận**. **Chưa chốt schema (Andy quyết, chưa code):** tách riêng `surface_condition` (normal · oxidized · pitted · mixed · uncertain) · `_source` · `_scope` (image / video) · `_severity`. **Không tự động hoá:** chưa phân loại oxy hoá / rỗ bằng độ nhám nền; độ nhám không được dùng làm luật loại box lỗi.

### 3.2 Ranh giới hình thái (ảnh xám; V3 — chưa đo)
| Lớp | Dấu hiệu chính | Không nhầm với |
|---|---|---|
| Abrasion | mảng **sáng / mài phẳng** trên một vùng, ít cạnh sắc, **không** biến dạng sợi | mép sáng sợi · phản xạ · discoloration · vệt sáng nhẹ (dưới ngưỡng) |
| Scratch | **vạch mảnh có hướng**, dạng rãnh / vệt, thường có **cặp sáng–tối**, có thể đứt quãng | bụi kéo dài theo rãnh · khe tối giữa sợi · vệt phản xạ |
| Crushed | sợi bị **ép / biến dạng**: mép sợi lệch, bề rộng sợi cục bộ đổi, rãnh giữa sợi méo / mất | mảng sáng abrasion · vệt tối scratch (ALN-176: 119 / 139 box "crushed" thật ra là vệt xước) |
| Deposit | lớp vật liệu **bám trên bề mặt sợi**, ranh giới rõ, có độ dày / khối | chấm bụi / mốc rời, tròn / méo, chỉ tối, không mép sáng |
| Welded (dọc) | đường / dải **chạy dọc dây** liên tục từ trên xuống, khác hình welded Hydro | deposit · vệt bẩn dài dọc sợi |
Ảnh xám không luôn cho biết chiều sâu → thiếu bằng chứng thì **`bat_dinh`**.

### 3.3 Từng mục — lời Andy + ảnh mẫu (EXP-045; số trên ảnh là số Andy đánh)
**Chấm đen / bụi / mốc (D):** *"so sánh các vết thì chỉ có 1 là scratch, còn lại 2, 3, 4, 5 không phải"* (F120) · *"hình này đại diện cho những nốt đen số 3. rất nhiều nốt này không phải lỗi"* (F126) · *"1, 2, 3 là chấm đen dọc theo biên cáp như bụi dơ không thấy defect"* (F141).
![F120 scratch vs chấm đen](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/F120_scratch_vs_cham_den_bui.png)
![F126 nốt đen hàng đều](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/F126_not_den_hang_deu_sang_nhe.png)

**Khe bụi (D):** *"khe giữa 2 cáp bị đen bụi bám lâu ngày"* (F120) · F138: máy không bắt khe đen — đúng.
![Khe đen bụi LineVue](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/khe_den_bui_linevue.png)

**Vệt sáng nhẹ / bề mặt thô (B / C):** *"1, 2, 5 hơi sáng hơn bình thường chưa phải abrasion. những dạng sáng có ngưỡng để báo chứ không lỗi. còn 4, 3, 6 … bề mặt kim loại có chấm đen nhìn gồ ghề thô nhưng không lỗi"* (F118).
![F118 ngưỡng sáng / chấm đen / thô](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/F118_nguong_sang_cham_den_be_mat_tho.png)

**Abrasion (A):** *"đại diện cho lỗi chưa có tên abrasion, mài mòn bề mặt mà Hydro không có. còn nếu so với scratch thì không đúng. crush thì khác bị ấn biến dạng"* (F147).
![F147 abrasion](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/F147_dai_dien_abrasion_mai_mon.png)

**Scratch rất nhỏ / đứt quãng (B):** *"đây là dạng scratch rất nhỏ … vì tính chất bề mặt dây và reflect nên cần giới hạn mức … dưới ngưỡng này thì không cho là lỗi"* · *"4, 5 là scratch rất light chạy dọc nhưng đứt quãng. nếu cho là defect scratch nhẹ và vẽ thành nhiều box"* (F141).
![Scratch rất nhỏ](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/scratch_rat_nho_nguong.png)
![F141 chấm biên + scratch đứt](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/F141_dai_dien_linevue_cham_bien_scratch_dut.png)

**Discoloration (C):** *"cáp bị biến màu hồng nhạt như bị gỉ sét nhẹ"* (F136) → Andy: *"không phải lỗi nếu đưa định nghĩa vì bề mặt"*.
![F136 discoloration](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/F136_discoloration_hong_gi.png)

**Oxy hoá / rỗ (C tạm):** *"hình mờ và rỗ bề mặt giống như oxy hoá và có những rỗ … rất khó quan sát"*.
![Oxy hoá rỗ](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/cap_oxy_hoa_ro_mat.png)

**Welded dọc (A):** *"vết này là cực quan trọng, nó dạng welded mà đi dọc theo dây từ trên xuống. vết này khác hydro welded"* (F079).
![F079 welded dọc](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/F079_welded_doc_day.png)

**Crushed ↔ scratch (A):** ALN-176 (05/11): 139 box nhãn crushed xem lại → **giữ 20**, đổi long scratch 119 — "crushed" chỉ khi thấy biến dạng. Số theo bộ (`runs/ALN-176/ket_qua.json`, V0):

| Bộ | Giữ crushed | Đổi long scratch | Vào train? |
|---|---|---|---|
| pilot T11 | 12 | 21 | có (thước pilot vẽ lại) |
| Stage 1 L01 | 6 | 27 | có |
| E2 | 0 | 21 | không mặc định |
| Q4 (EXP-032) | 0 | 26 | không mặc định |
| gold E3 | 2 | 24 | **không** (gold không train) |
| **Tổng** | **20** | **119** | **18 crushed / 48 scratch** thuộc pilot + L01 |

Dùng đúng ngữ cảnh: **20** = tổng người giữ trong đợt xem lại; **18** = phần pilot + L01 dùng được (EXP-047 nhánh D). Không ghi "tổng crushed = 18"; không đưa 2 box E3 vào train.
![Lẫn crush + scratch](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/mix_chong_crush_scratch.png)

**Vùng dày đặc (vẽ theo REF-016 V8 / V8b):** F142 li ti cùng loại → 1 box vùng; F146 lẫn nhiều loại → vết rõ tách + vùng theo từng loại (QĐ 174).
![F142 dày đặc li ti](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/F142_dai_dien_day_dac_li_ti.png)
![F146 mix dày đặc](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/figs/F146_dai_dien_mix_day_dac_may_tach_tot.png)

### 3.4 Còn thiếu trong v0 (ghi thật)
- **Ảnh mẫu:** mỗi mục mới có 1–2 ảnh (EXP-045); đích 5–10 ảnh / mục, **có ca sát ranh giới** (GPT Q14 / #17) → Andy chọn thêm khi vẽ lại pilot (đánh dấu ảnh "mẫu Class Card").
- **Số ngưỡng** nhóm B: chưa có → EXP-047 (3 nhánh + nhánh D crushed ↔ scratch) + bước `do_may` (mức máy phát hiện ổn định, QĐ 173).
- **Deposit LineVue:** chưa có ảnh mẫu LineVue rõ → lấy từ pilot khi vẽ lại.
- Bent / broken / spaced: dùng nguyên REF-015 (Hydro) — LineVue gần như chưa gặp.

### 3.5 Andy cần duyệt (1 câu)
Bảng §3.1 (nhóm từng mục) + §3.2 (ranh giới) có đúng ý Andy để **bắt đầu vẽ lại pilot** chưa? Sửa mục nào?
→ **Andy duyệt (QĐ 175, 08/11):** "bảng §3.1 và §3.2 đã đúng ý để bắt đầu vẽ" → cổng ALN-197 mở.

### 3.6 Áp dụng ngay · chờ EXP-047 · chờ Andy (theo GPT cross-check 08/11)
Mục đích bản này = **vẽ lại thước pilot**, không phải chốt ngưỡng cho detector → code giai đoạn này chỉ làm **công cụ giúp người áp quy tắc đều tay**, **không** tự loại box theo ngưỡng chưa đo.

| Loại | Gồm |
|---|---|
| **Áp dụng ngay khi gán** (khi Andy duyệt §3.1–§3.2) | 4 nhóm A / B / C / D · tên lớp + ranh giới hình thái §3.2 · `bat_dinh` · thẻ tình trạng bề mặt cấp ảnh (`ca_anh`) · welded không bị ngưỡng loại · long scratch đứt quãng khe > 0,5 sợi → tách box (REF-016) · discoloration / bụi / mốc / khe đen / bóng / phản sáng → không box |
| **Chưa code số — chờ EXP-047** | ngưỡng scratch rất nhỏ (px / sợi) · ngưỡng mòn nhẹ / vệt sáng nhẹ · ngưỡng crushed nhẹ ↔ scratch nhỏ · ngưỡng riêng vùng biên (EXP-047 lưu `khoang_cach_bien / be_rong_soi` dạng số liên tục, xem recall / FP theo khoảng cách rồi mới chọn vùng) · nhận oxy hoá / rỗ tự động bằng kết cấu |
| **Chờ Andy duyệt** | bảng §3.1 · ranh giới §3.2 · ảnh mẫu bổ sung (deposit LineVue, ca sát ranh giới) · schema `surface_condition_*` (nếu cần tách khỏi `ca_anh`) |

Cross-check này **không** thay Andy duyệt (§3.5).

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 APPROVED | 2026-11-08 | **QĐ 175** — Andy "duyệt ALN-REF-017 lên v0.2" + §3.5 "bảng §3.1 và §3.2 đã đúng ý để bắt đầu vẽ" → cổng vẽ lại pilot (ALN-197) mở; nội dung không đổi so với DRAFT |
| v0.2 DRAFT | 2026-11-08 | Theo GPT cross-check ([ALN-CONS-060](../consultations/ALN-CONS-060_20261108_CONSULTATION_REPORT_GPT_NGUONG_VUNG_DAY_DAC_V8B.md) §2.1): §1.1 ngưỡng GT = ngưỡng người, không `max(người, máy)` · §1.4 + §1.6 mới: 0,5 sợi chỉ để tách scratch, vùng biên không phạt, chưa có dải biên · §3.1 thẻ bề mặt: `ca_anh` dùng ngay, schema `surface_condition_*` chưa chốt, không tự động hoá bằng độ nhám · §3.3 bảng crushed theo bộ (20 tổng / 18 pilot + L01; kiểm `ket_qua.json`; bảng GPT ghi E3 đổi "—", thực tế là 24) · §3.6 mới: áp dụng ngay / chờ EXP-047 / chờ Andy |
| v0.1 DRAFT | 2026-11-08 | Bản cuối trình duyệt (QĐ 174 mục 4–5): khung 4 nhóm · bảng ranh giới hình thái · lời Andy + 12 ảnh mẫu EXP-045 · đơn vị sợi / pixel · thẻ tình trạng bề mặt · welded không bị ngưỡng loại · mục còn thiếu |
