# ALN-EXP-065 — Khảo sát THỐNG KÊ theo TÌNH HUỐNG bề mặt LineVue (nhiều mẫu cùng tình huống → số đo → nhận định)
ID: ALN-EXP-065 | Version: v0.4 | Status: APPROVED | Date: 2026-11-09
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 138 / 173 / 192 / 201 · [ALN-REF-018 §1.6](../../docs/records/references/ALN-REF-018_20261109_DAC_TA_KY_THUAT_LOI_VA_TEN_LOP.md) (v0.5 — đo bề mặt lần 1) · [REF-017](../../docs/records/references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md) · [EXP-045](../ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) (hình Andy chỉ số) · [EXP-048](../ALN-EXP-048_20261108_LOC_RAC/README.md) (DINOv2) | Bước pipeline: 2 (Define class) + 8
Owner: Andy Phan | Author: Claude | Chạy: một phần (phiên 32 — §8, [báo cáo giữa kỳ](BAO_CAO_THU_NGHIEM.md)) | Phần nặng: `runs/ALN-EXP-065/`
Dự án: AutoLine (project_id: autoline) | Loại: **khảo sát thống kê** — không đổi vận hành, không thêm rule | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **CÓ — máy Andy** (Qwen + SAM 3 cắt dải, DINOv2-small tìm mẫu giống) · 0 USD (QĐ 201)
Backlog: **ALN-222**
Duyệt: Andy duyệt v0.2 (QĐ 212, phiên 32, "duyệt 1 và 2 …"); v0.3 chỉ thêm phần đo cấp cụm + mức độ abrasion **theo đúng định nghĩa Andy trong cùng tin** (§2 C4b, §4 B3)

## 0. Lời Andy (phiên 32, 09/11)
> *"phải khảo sát trên nhiều mẩu có cùng tình huống. trong thống kê hôm qua andy có chỉ ra từng hình trong báo cáo khảo sát. ví dụ lấy lỗi hay gặp đặc trưng: bề mặt cáp kim loại thô nhám, xuất hiện nhiều vết đen hai biên của cáp, vết đen, vết dơ không biết là scratch. hay là đen deposit lâu ngày. ...phân tích thống kê các case này lấy số liệu mới đánh giá được kết quả nhận định. hay là 1 vế tương tự là vùng dày đặc có vùng sáng lên của abrassion, và bề mặt bị phồng xù xí do nhiệt overheat..."*

Vì sao cần: REF-018 §1.6 (lần 1) đo trên **box GPT lỏng** và **không có mẫu** bụi / thô / bóng mờ / phồng → không ra ngưỡng. Phải đo trên **nhiều mẫu đúng cùng một tình huống**, xuất phát từ đúng chỗ Andy đã chỉ.

## 1. Mục tiêu
Với mỗi tình huống C1–C6: (1) gom **≥ 30 mẫu** cùng tình huống trên LineVue · (2) đo đặc tính (hình học + ánh sáng + bề mặt, theo sợi) · (3) thống kê: dải giá trị từng tình huống + **độ tách giữa các tình huống dễ lẫn** · (4) viết nhận định **có số**: tình huống nào máy phân biệt được bằng đặc tính nào, ngưỡng tạm bao nhiêu, tình huống nào **không** tách được (phải dùng cách khác).

## 2. Tình huống (khoá trước khi chạy) — điểm gốc = chỗ Andy đã đánh số
| Mã | Tình huống | Andy kết luận (nguyên văn, EXP-045) | Hình gốc · số Andy chỉ | Nhóm REF-017 |
|---|---|---|---|---|
| C1 | **Bề mặt kim loại thô nhám, chấm đen gồ ghề** | "bề mặt kim loại có chấm đen nhìn gồ ghề thô nhưng không lỗi" · "1 mặt bản chất vật liệu" | F118 số 3 · 4 · 6 · F142 số 1 | C (không box) |
| C2 | **Chấm / vết đen dọc HAI BIÊN cáp** | "1, 2, 3 là chấm đen dọc theo biên cáp như bụi dơ không thấy defect" | F141 số 1 · 2 · 3 | D |
| C3a | **Vết đen / dơ — bụi, mốc** | "chỉ có 1 là scratch, còn lại 2, 3, 4, 5 không phải" · "nốt đen số 3 … không phải lỗi" · "2 và 3 là vết đen bụi bám" | F120 số 2–5 · F126 số 3 · F136 số 2 · 3 | D |
| C3b | **Khe đen bụi giữa 2 sợi** | "khe giữa 2 cáp bị đen bụi bám lâu ngày" | F120 · F138 số 3 · 4 | D |
| C3c | **Đen deposit lâu ngày** (so với C3a) | EXP-045 `den_chua_dinh_nghia`: "mũi tên 2 = rubber deposit · mũi tên 1 = bụi đen" | ô `den_chua_dinh_nghia` EXP-045 + 25 vùng deposit RPT-030 v3 (bỏ 1 băng dính) | A |
| C3d | **Scratch thật** (đối chứng của C3a) | "1 là scratch" · "4, 5 scratch rất light chạy dọc nhưng đứt quãng" | F120 số 1 · F141 số 4 · 5 | A / B |
| C4a | **Vệt sáng nhẹ — chưa phải abrasion** | "1, 2, 5 hơi sáng hơn bình thường chưa phải abrasion" · "box đỏ bắt đúng vệt sáng nhẹ không phải lỗi" | F118 số 1 · 2 · 5 · F126 số 1 · 2 | B |
| C4b | **abrasion** (mài mòn mảng sáng) | "đại diện cho lỗi chưa có tên abrasion, mài mòn bề mặt" · **QĐ 212:** *"abrasion là ma sát cạ cáp vào vật khác, càng to càng sáng mức độ càng lớn. đối với linevue thì thường bị những đốm sáng không đều … model thường detect phần sáng dù sáng nhẹ … andy vẽ thường vẽ nguyên box lớn là vì vậy"* | F147 (Andy 1 box trùm mảng 1–4, máy chia nhỏ IoU 0,26) · **F079** (Andy phiên 32: *"đây là ví dụ abrasion"* — vệt sáng nổi chạy dọc dây; 07/11 Andy ghi `welded_doc` → nay xếp abrasion) · **`vet_lech_giao_dung_vet.png`** (Andy phiên 32: *"abrasion khá nhiều nhẹ"* — nhiều đốm sáng / rỗ nhỏ rải trên mặt sợi; mức **nhẹ – nhiều đốm**, nằm giữa C4a và F147 trên thang mức độ) + 29 vùng abrasion RPT-030 v3 · đối chứng sáng nhẹ: 8 ô `abrasion_nhe` bảng F1 08/11 (F048 · F073 · F076 · F117 · F118 · F126 · F137 · F144 · F145) | A |
| C4c | **Biên cáp lão hoá — mòn rất nhẹ dọc biên, chỗ sáng lên** (v0.3, Andy chỉ ví dụ phiên 32) | Andy 07/11: *"dọc hai biên … thực tế không có defect nhưng do cũ, bị abrasion rất nhẹ, và dọc xuống thì có box xanh là do sáng lên"* | F076 `bien_lao_hoa_may_trum_dai.png`: máy 1 box dài trùm cả dải biên · thước 2 box nhỏ ở chỗ sáng lên → đo: dải biên (nền lão hoá) ↔ điểm sáng lên trong dải ↔ abrasion C4b | B / D |
| C5 | **Vùng dày đặc có mảng sáng abrasion** | "đặc trưng nhất cho mật độ mix dày đặc các loại lỗi" · "dày đặc li ti" | F146 · F142 | A (box vùng / tách vết — QĐ 174) |
| C7 | **Crush NẶNG trong vùng dày đặc** (v0.3, Andy phiên 32) | *"đây là dạng crush nặng khác hẳn scratch và các defect mix trong vùng dày đặc. phần trên khi có nhận dạng crush sẽ tách được lỗi này"* | `mix_chong_crush_scratch.png` (vùng Andy khoanh tím = crush: mảng kim loại sáng vỡ, biến dạng; đường cam = scratch mảnh) + ô F1 08/11 ghi `mix_chong` / `lop_crush_scratch`: F038 · F066 · F109 · F124 · F146. RPT-030 v3 **không có** lớp crushed LineVue → mẫu chủ yếu từ DINOv2 k gần nhất; đối chứng khác miền: crushed Hydro bộ train (không gold). **Andy phiên 32: "data của LineVue không thấy crush"** — xác nhận: RPT-030 v3 0 box · nhóm Andy 09/11 chỉ 1 ảnh (F038, Q4) → **C7 không đủ dữ liệu thống kê LineVue**; chỉ mô tả. Lệch cần xem: nhãn train pilot QĐ 138 có 18 box crushed LineVue (REF-018 §6 K7) | A |
| C6 | **Bề mặt phồng xù xì do quá nhiệt (overheat) — "weld" kiểu LineVue** | Andy phiên 32: *"nhìn các hình weld của linevue. phồng dọc theo đường xiên sợi cáp. hơi khác welded bị chảy kim loại của hydro"* | **30 box LineVue Andy đánh `welded strand`** trong RPT-030 v3 (12 ảnh · video 04 / 20 / 22 / 29 / 40 / old_defect_folder) — rõ nhất: A6-014 · A4-070 (vệt phồng trắng đục chạy dọc đường xiên sợi). Đối chứng khác miền: 25 box Hydro `welded strand` (kim loại chảy đen sần, tràn ngang nhiều sợi, vd HA2-011) | A (lớp welded strand) |

## 3. Dữ liệu
- **Kho tìm mẫu:** LineVue ALN-DS-003 (2.241 ảnh). **Không dùng** E3 gold · Q4 · `_09` · `_14` (giữ cho chấm sau này); không dùng nhãn / số LineVue v1.5 LVL (QĐ 92). Lấy **300 ảnh** ngẫu nhiên chia đều theo video (seed 20261109) + 25 ảnh pilot + 10 ảnh L01 (đã có dải cáp).
- **Dải cáp:** ảnh chưa có mask → chạy Qwen + SAM 3 **đúng cấu hình `configs/stage1_nhap.yaml`** (GPU máy). Bề rộng sợi: bảng sợi EXP-044 theo video.
- **Mẫu đã có lớp:** RPT-030 v3 (abrasion 29 · deposit 26 · long scratch 265 · gouge-nick 78 · welded 30) — dùng làm điểm gốc C3c / C3d / C4b, **cắt sát lại** theo §4 B2.

## 4. Cách làm
**B1 — ĐO TRÊN ẢNH GỐC (Andy phiên 32: *"khi phân tích phải quay về hình gốc. nhưng hình andy đính kèm đây đã bị vẽ thêm"*).** Hình `figs/*.png` EXP-045 là ảnh chụp trang gán có box + nét Andy → **chỉ dùng để biết chỗ**, không đo trên đó. Mã ô F → ô gốc bằng `f1.ma_hoa(o_luot1, SEED, "F")` (mã đã xáo, **không** theo thứ tự danh sách) → `path` ảnh gốc `data/raw/linevue/…` + `box` + `soi`; đo pixel trên ảnh gốc. Kiểm tra: F079 → Q14 `inspection_20` box [956, 2, 39, 203] khớp README EXP-045. **Vướng:** 13 / 21 ô seed nằm trên ảnh **Q4** (F038 · F048 · F079 · F109 · F120 · F124 · F136 · F137 · F138 · F141 · F144 · F146 · F147) — §3 giữ Q4 để chấm → chờ Andy quyết (§7 câu 3).

**B1b — Điểm gốc (seed).** Claude đọc từng hình F (đã có toạ độ ô trong `runs/ALN-EXP-045/o.json`) → ghi toạ độ từng số Andy chỉ (vùng ≈ 1 × 1 sợi quanh số) → `seed.json` + **1 tấm hình kiểm** (mỗi seed 1 ô, có mã C) để Andy liếc. Seed sai chỗ → sửa trước khi đi tiếp. Dự kiến ~25 seed.

**B2 — Tìm nhiều mẫu cùng tình huống (máy, không người vẽ).**
1. Chia dải cáp mỗi ảnh thành ô vuông **1,5 × 1,5 sợi**, bước 0,75 sợi; ghi vị trí ô (giữa dải / sát biên ≤ 0,5 sợi).
2. DINOv2-small (`models/dinov2_small`, như EXP-048) → vector mỗi ô.
3. Mỗi tình huống: lấy **k = 60 ô gần nhất** với trung bình vector seed của tình huống đó (cosine), tối đa 3 ô / ảnh và 15 ô / video (tránh một video chiếm hết). Ô thuộc ≥ 2 tình huống → giữ cho tình huống gần hơn.
4. **Nền đối chứng:** 300 ô ngẫu nhiên giữa dải, xa mọi seed + box RPT-030.
5. **Độ sạch mẫu (không bắt buộc người):** mỗi tình huống in tấm 30 ô ngẫu nhiên trong 60 ô. Andy **có thể** đánh dấu ô sai (trang bấm nhanh như RPT-030 `danh_dau.html`, ~10 phút) — **không bắt buộc** (QĐ 192); nếu Andy không đánh dấu → báo cáo ghi "độ sạch chưa kiểm" và kết luận chỉ ở mức chỉ hướng.

**B3 — Đo.** Mỗi ô / vùng: 16 đặc tính cũ (`dac_tinh_tat_ca.py`) + 7 đặc tính bề mặt (`dac_tinh_be_mat.py`) + 3 mới cho tình huống:
- **vị trí ngang trong dải** (0 = giữa · 1 = biên) — cho C2;
- **độ phủ đều cả ảnh**: tỉ lệ ô trong dải vượt p90 nền về nhám / chấm — cho C1 (thô là tính chất **cả ảnh**, không phải điểm);
- **độ dài liền theo hướng sợi** của vết tối (sợi) — tách khe đen C3b / scratch C3d / chấm C3a.
- **(v0.3, QĐ 212) abrasion cấp CỤM + MỨC ĐỘ:** gom các đốm sáng (> p90 nền) cách nhau ≤ 1 sợi thành cụm → mỗi cụm đo: số đốm · diện tích sáng (sợi²) · độ sáng hơn vòng nền · **mức độ = diện tích × độ sáng hơn nền**. So: cụm trong box abrasion Andy ↔ đốm sáng nhẹ máy bắt (ô `abrasion_nhe`) ↔ nền. Hỏi số: có ngưỡng mức độ nào tách "sáng nhẹ không lỗi" với abrasion không; box cụm có khớp box lớn Andy vẽ (IoU) hơn box từng đốm không.

**B4 — Thống kê.**
- Mỗi tình huống: n, trung vị, p10–p90 từng đặc tính; hình hộp + tấm ảnh mẫu.
- **Cặp dễ lẫn** (khoá trước): C1 ↔ C4b · C2 ↔ C3d · C3a ↔ C3c · C3a ↔ C3d · C3b ↔ C3d · C4a ↔ C4b · C4c dải biên ↔ C4c điểm sáng · C4c ↔ C4b · C5 ↔ C4b · **C7 crush nặng ↔ C3d scratch · C7 ↔ C4b abrasion · C7 ↔ phần còn lại của C5** (hỏi: nhận ra crush trước thì phần còn lại của vùng dày đặc có tách gọn hơn không) · C6 ↔ C1 · C6 ↔ C4b · C6 ↔ C4a · **C6 LineVue ↔ welded Hydro** (khác miền ảnh → chỉ mô tả khác nhau ở đâu: hướng vết so với sợi, sáng / tối, độ phồng; không lấy ngưỡng). Mỗi cặp: AUC từng đặc tính + khoảng tin cậy bootstrap 2.000 lần **cụm theo video**; 3 đặc tính tách tốt nhất; ngưỡng tạm = điểm Youden trên cặp.
- **(v0.3, Andy hỏi phiên 32) Hai tầng chuẩn hoá:** (1) **độ nhám = đơn vị** — đo trên vùng sạch **theo từng video** (camera / ánh sáng / khoảng cách / độ cũ khác nhau; không lấy trung bình toàn bộ) · (2) **hệ số "k lần độ nhám = vết"** — **một số chung** đặt trên toàn mẫu, rồi kiểm từng video (k tối ưu từng video + KTC); chỉ tách theo loại cáp / nhóm sợi A / B / C khi số cho thấy khác. LineVue chưa có thông tin loại cáp → tạm coi 1 video = 1 cáp. Ghi chú: "bình thường" = bình thường **trên ảnh** (vật liệu + camera), chưa phải độ nhám vật liệu thật.
- So kết quả với chỗ Andy đã chỉ: seed của Andy có rơi đúng phía ngưỡng không (x / tổng seed).

## 5. Tiêu chí nhận định (khoá trước)
| Kết luận cặp | Điều kiện |
|---|---|
| **TÁCH ĐƯỢC** — ghi ngưỡng tạm vào bảng chuẩn (TAM) | AUC ≥ 0,85 **và** cận dưới KTC 95 % ≥ 0,75 **và** ≥ 80 % seed Andy đúng phía |
| **TÁCH MỘT PHẦN** — dùng làm cờ cho người xem, không tự quyết | AUC 0,70–0,85 |
| **KHÔNG TÁCH** bằng đặc tính ảnh 2D — phải đổi cách (khung video liền kề · thẻ cả ảnh · người xác nhận) | AUC < 0,70 hoặc KTC cắt 0,5 |
Mọi ngưỡng ghi vào `configs/tieu_chuan_ky_thuat.yaml` ở trạng thái **TAM, chỉ gắn cờ** (QĐ 173) — không đưa vào vận hành khi chưa có QĐ luật kết luận (QĐ 209).

## 6. Kỳ vọng · rủi ro · chi phí
- **Kỳ vọng (giả thuyết, chưa đo):** C2 tách tốt nhờ vị trí biên · C3b tách nhờ độ dài liền theo sợi · C4a ↔ C4b tách nhờ "phá vân" (REF-018 §1.6: 0,98 với nền) · **C3a ↔ C3c khó nhất** (đều tối; khác ở độ dày / khối — ảnh 2D có thể không đủ) · C1 chỉ tách ở **cấp cả ảnh**.
- **Rủi ro:** DINOv2 gom theo "giống nhìn" chứ không theo "đúng lớp" → mẫu lẫn (giảm bằng §4 B2 bước 5); ít seed (C4a / C6) → k gần nhất trôi; nền có thể còn lỗi chưa vẽ.
- **Chi phí:** 0 USD. Máy: cắt dải ~300 ảnh (Qwen + SAM 3) ước 20–40 phút GPU · DINOv2 ~150 nghìn ô ước 10–15 phút · đo + thống kê CPU ~10 phút. Người: Andy liếc tấm seed (~5 phút); đánh dấu độ sạch **không bắt buộc**.
- **Ra:** `runs/ALN-EXP-065/` (dải, vector, ô) · `ket_qua.json` · hình `figs/` · báo cáo §8 + Word · REF-018 v0.6 §1.6 thay số đo lần 1 · YAML T2-S cập nhật · sổ cái.

## 7. Câu hỏi Andy (trước khi duyệt)
1. ~~C6: Andy chỉ 1–3 ảnh~~ → **ĐÃ TRẢ LỜI (phiên 32):** dùng hình weld LineVue (30 box Andy đánh `welded strand`, RPT-030 v3); khác welded Hydro (kim loại chảy). Claude đã xem crop: A6-014 · A4-070 đúng mô tả; A2-049 · A4-014 box chạm kẹp / sát biên → B1 cắt sát lại theo dải cáp, ô dính kẹp bỏ.
2. ~~Vệt trắng đục nổi có xếp vào abrasion~~ → **ĐÃ TRẢ LỜI (QĐ 212):** abrasion = ma sát cạ vật khác, càng to càng sáng càng nặng; LineVue đốm sáng không đều thành cụm, Andy vẽ 1 box lớn. Vệt phồng **dọc đường xiên sợi** xếp C6 (weld LineVue); mảng / đốm sáng do cạ xếp C4b; sáng nhẹ đơn lẻ xếp C4a.

3. **Seed trên ảnh Q4 (13 / 21 ô):** Claude đề xuất **dùng ô Q4 chỉ làm seed tham chiếu** (lấy vector + kiểm "seed rơi đúng phía"), **không** lấy ảnh Q4 vào kho tìm mẫu và **không** dùng để đặt ngưỡng; mọi lần chấm Q4 sau dùng ngưỡng này ghi "Q4 đã nhìn" (Q4 đã được xem ở EXP-045). Chờ Andy.

## 8. Kết quả
### 8.0 Thử cách đo PIXEL trên ảnh gốc — 2 ô Andy chỉ (phiên 32, V0, chưa phải kết quả khảo sát)
Andy: *"claude phải tách pixel bề mặt có nhận dạng và đưa vào yêu cầu kỹ thuật … F023 bề mặt nhám gồ ghề … vệt dài … chưa phải là scratch, có thể là vệt dirty bụi hay scratch cục nhỏ … dựa trên pixel thì có thể phân biệt mức độ sâu nặng và biết ngưỡng nào nên là scratch"* · F082 *"tương tự"*. Script [`pixel_vet.py`](pixel_vet.py) (CPU, 0 USD) → `runs/ALN-EXP-065/pixel/F023.json · F082.json`. Cả 2 ảnh thuộc **Q4** — chỉ chẩn đoán vì Andy chỉ đích danh, không đặt ngưỡng.

| Ô | Andy nói | Độ nhám nền (MAD) | Số vết (bỏ 3 khe sợi) | Độ sâu (lần nhám) | Viền sáng | Sắc mép | Góc so trục cáp | Máy bắt |
|---|---|---|---|---|---|---|---|---|
| F023 | chưa rõ dơ / bụi hay scratch nhỏ | 9,4 | 30 | 5,2 (3,7–8,8) | **0,01** (0–0,39) | 0,54 | 1,6° | 18 / 30 |
| F082 | xước dày đặc | 13,8 | 26 | 3,5 (2,9–4,4) | **0,43** (0,22–0,57) | 0,81 | 8,3° | 7 / 26 |

Nhận định (V0, 2 ảnh — giả thuyết để kiểm ≥ 30 mẫu): **độ tối không phân biệt** (vệt F023 còn tối hơn) · khác biệt nằm ở **viền sáng** (rãnh xước có nổi → cặp tối + sáng) và **mép sắc**; vệt F023 chạy gần đúng trục cáp (1,6°), xước F082 lệch theo sợi hơn (8,3°). Ghi vào bảng yêu cầu kỹ thuật **T2-S7** (CHƯA ngưỡng).

![pixel F023](figs/pixel_F023.png)
![pixel F082](figs/pixel_F082.png)

**⚠️ Tự kiểm (Andy hỏi hình F082 "vì sao vết rất nhỏ mà box rất lớn, thuật toán nào vẽ"):** box xanh dương = máy (RF-DETR `p23` + B0, dự đoán đã lưu); vết đánh số = thuật toán pixel ở trên — bản đầu vẽ **hình chữ nhật bao thẳng đứng** của mỗi cụm pixel → cụm nghiêng thành box to (đã đổi: tô đúng viền pixel + nét trắng đứt = vùng đo). Vẽ lại thì lộ **2 lỗi cách đo V0**: (1) vết 7 · 9 · 12 · 13 · 18 · 24 (F082) là **bóng mép khe sợi** đoạn ngắn, không phải vết · (2) **cụm xước rõ** trong box máy bên trái **không được đánh số** — thuật toán chỉ dò điểm TỐI so trung vị 0,5 sợi; xước là cặp sáng + tối và cụm dày làm trung vị tối theo. → **Số bảng trên CHƯA DÙNG ĐƯỢC** (T2-S7 đã ghi). Sửa trước khi đo tiếp: che khe sợi theo dải (dò đường xoắn tuần hoàn) · dò đường mảnh cả sáng lẫn tối có hướng · **kiểm trên vết Andy đánh số** trước khi tin số.

**Tham số do Claude tự đặt, CHƯA kiểm (Andy hỏi "13,84 ai định nghĩa"):** độ nhám = MAD × 1,4826 của độ lệch **trong chính box đang có vết** (giả định > ½ pixel là bề mặt bình thường — yếu: box vẽ quanh vết + chứa khe) · ngưỡng 2,5 lần · ô nền 35 px (½ sợi). Sửa: độ nhám bình thường lấy từ **vùng sạch xác nhận** (ô nền giữa dải, xa vết + khe, theo video — T2-S0); ngưỡng + cỡ ô chọn bằng số trên vết Andy xác nhận.

### 8.1 Andy chia lại nhóm bộ ảnh cắt sạch (phiên 32, V0)
Andy chuyển **50 / 461** ảnh trong `runs/ALN-EXP-065/cat_chuan/` → khoá [`nhom_andy_v1_20261109.csv`](nhom_andy_v1_20261109.csv) (sha256 `19dbfda9…f4c4`). Script [`nhom_andy.py`](nhom_andy.py) đo 16 đặc tính box (REF-018) trên **ảnh gốc + box gốc** → `runs/ALN-EXP-065/nhom_andy.json`. Nhóm mới: long scratch 248 · gouge-nick 87 · abrasion 47 · welded 36 · deposit 29 · khác 5 · crushed 1 · không lỗi 1 · ô F chưa chuyển 7.

| Kiểm | Kết quả |
|---|---|
| 12 ảnh long scratch → abrasion (đặc tính ngoại hình, trung vị) | **nằm GIỮA** 2 nhóm: bóng mịn 0,05 (abrasion gốc 0,14 · scratch 0,005) · đồng hướng vân 0,996 (0,96 · 1,00) · chênh sáng +8,0 (+14,2 · +3,8) → đây là **abrasion NHẸ** — khớp định nghĩa Andy (QĐ 212: càng to càng sáng càng nặng) → abrasion là **thang mức độ liên tục**, không phải 2 lớp tách hẳn |
| Độ tách abrasion ↔ long scratch (AUC tốt nhất, bóng mịn) | nhãn cũ 0,895 → **nhãn mới 0,788** — giảm vì nhóm abrasion nay gồm cả đầu nhẹ (dự kiến, không phải lỗi nhãn) |
| Ảnh chuyển có số đo gần nhóm mới hơn nhóm cũ? (34 ảnh có đủ nhóm tham chiếu) | ngoại hình 20 / 34 · hình học 18 / 34 ≈ ngẫu nhiên. Đồng ý tốt: deposit → abrasion 2 / 2 · abrasion → welded 2–3 / 3 · → welded 3 / 3. **Không đồng ý:** long scratch → deposit 0 / 2 · long scratch → gouge 2–4 / 8 |
| Đặc tính tách nhóm mạnh nhất | **rộng / dài box** (gouge ↔ welded 0,99 · deposit ↔ gouge 0,96) — đây là **hình box GPT vẽ**, không phải tính chất vết: Andy đổi nhãn nhưng box giữ hình cũ |

Nhận định (V0): (1) đặc tính box hiện có xác nhận được hướng abrasion / welded; **không** xác nhận được long scratch → gouge / deposit — hoặc đặc tính chưa đo đúng thứ Andy nhìn (sâu / mép / khối), hoặc box GPT lỏng làm nhoè → cần box chặt / mask và lý do Andy chuyển · (2) abrasion nên định nghĩa **theo mức** (nhẹ / rõ / nặng) bằng bóng mịn + chênh sáng + phá vân, không chỉ có / không · (3) đặc tính hình học chỉ dùng được khi box do người vẽ theo protocol REF-016. 1 giá trị đồng hướng 10,2 (abrasion) là đo hỏng — chưa loại.

![nhóm Andy](figs/nhom_andy_dac_tinh.png)

### 8.2 Gouge vs long scratch theo định nghĩa Andy → QĐ 213 gộp
Andy: *"gouge nó sâu hơn, vết to hơn nhưng không bằng crushed; crush thì dập; gouge thì bị mất vật liệu … nếu gouge và scratch số liệu không chênh nhau thì gộp chung lại cùng 1 loại là scratch"*. Script [`gouge_scratch.py`](gouge_scratch.py) → `runs/ALN-EXP-065/gouge_vs_scratch.json`. Gouge 87 box (8 video) · long scratch 248 box (11 video), nhóm Andy 09/11; AUC + KTC 95 % bootstrap 2.000 cụm video; tiêu chí §5.

| Dấu hiệu Andy | Đặc tính | Trung vị gouge / scratch | AUC [KTC] | Kết luận |
|---|---|---|---|---|
| SÂU | tối lõm · chênh sáng · tương phản | 2,03 / 1,63 · 1,85 / 3,73 · 0,93 / 0,86 | 0,53 · 0,55 · 0,57 | KHÔNG TÁCH |
| MẤT VẬT LIỆU | cạnh · khối tối · nhám · chấm | ≈ bằng nhau | 0,52–0,54 | KHÔNG TÁCH |
| | phá vân (đồng hướng) | 0,968 / 1,000 | 0,74 [0,64–0,86] | MỘT PHẦN |
| TO | bề rộng (sợi) | **0,25 / 0,36** (gouge hẹp hơn) | 0,70 [0,53–0,80] | KHÔNG TÁCH |
| | độ dài (sợi) · dài / rộng | 0,64 / 2,18 · 2,6 / 5,3 | 0,90 · 0,87 | TÁCH — box GPT; "long scratch" vốn là dài |

→ Dấu hiệu định nghĩa gouge không chênh → **QĐ 213: gộp gouge vào scratch**, độ dài thành thuộc tính. Giới hạn: box GPT lỏng; ảnh 2D không đo độ sâu thật (REF-018 §7.5).

![gouge vs scratch](figs/gouge_vs_scratch.png)

### 8.3 Đặc trưng nhóm SCRATCH gộp → yêu cầu kỹ thuật T2-S9
Andy: *"trích xuất đặc trưng gì nhóm scratch – gouge đưa vào yêu cầu kỹ thuật"*. Script [`dac_trung_scratch.py`](dac_trung_scratch.py) → `runs/ALN-EXP-065/dac_trung_scratch.json`. 335 box scratch gộp (11 video) so: nền sạch 139 cửa sổ pilot · abrasion 47 · deposit 29 · welded 36; KTC bootstrap cụm video; ngưỡng Youden (TẠM, chọn trên chính mẫu → lạc quan).

| So với | Đặc tính nhận ra scratch (AUC, kết luận) | Ngưỡng TẠM (đúng scratch · đúng nhóm kia) |
|---|---|---|
| Nền sạch | **mật độ cạnh** cao 1,77 vs 1,01 — 0,90 TÁCH · **bóng mịn** ≈ 0 (0,004 vs 0,12) — 0,88 TÁCH | cạnh ≥ 1,40 (77 % · 99 %) · bóng mịn ≤ 0,033 (77 % · 88 %) · cả hai (cạnh ≥ 1,3 + bóng mịn ≤ 0,05): 65 % · nền chỉ 4 % |
| Abrasion | bóng mịn 0,80 · bề ngang 0,79 · cạnh 0,70 — MỘT PHẦN | bóng mịn ≤ 0,046 (80 % · 79 %) |
| Deposit | **bề ngang** 0,32 vs 1,17 sợi — 0,88 TÁCH | ngang ≤ 0,58 sợi (77 % · 83 %) |
| Welded | bề ngang 0,96 · dài 0,88 — TÁCH | ngang ≤ 0,93 sợi (95 % · 89 %) |

**Không** nhận ra scratch: độ tối / lõm / tương phản / nhám / chấm (AUC 0,51–0,63). Thuộc tính độ dài: ngắn < 1 sợi 103 · vừa 1–3 sợi 148 · dài > 3 sợi 84. Giới hạn: bề ngang / dài là box GPT; ngưỡng chưa kiểm trên mẫu độc lập.

![đặc trưng scratch](figs/dac_trung_scratch.png)

### 8.4 Scratch LineVue (gộp) vs long scratch HYDRO chuyên gia — đo TRÊN VẾT
Andy: *"chưa so với scratch chung của Hydro"* · *"đo trên vết của Hydro scratch"*. Script [`hydro_scratch.py`](hydro_scratch.py) (`--vet`) → `runs/ALN-EXP-065/hydro_scratch.json` · `hydro_scratch_tren_vet.json`. Hydro: 3 cáp, long scratch ~510 box / 414 khung / 17 cụm (cáp × lượt), sợi 33 px (TẠM). Hydro không có lớp gouge (7 lớp) → khớp QĐ 213.

| Cách đo | Khác nhau (AUC) | Giống nhau | Ngưỡng T2-S9 bắt được Hydro |
|---|---|---|---|
| **Cả box** | ngang 0,98 · dài 0,98 (Hydro 1,84 × 22 sợi vs LV 0,32 × 1,7) · bóng mịn 0,88 · độ đỏ 0,86 | tối / lõm / nhám / chấm | cạnh ≥ 1,4: 25 % · bóng mịn ≤ 0,033: 11 % · cả hai: 13 % |
| **Trên vết** (cửa sổ 0,5 × 1,7 sợi tại chỗ chi tiết mảnh mạnh nhất trong box) | chỉ còn MỘT PHẦN: bóng mịn 0,83 (LV 0,004 · HY 0,10) · cạnh 0,78 (1,92 · 1,31) · đồng hướng 0,71 | **ngang 0,49 vs 0,32 · dài / rộng 3,5 vs 3,5 · tối lõm · tương phản · nhám · màu — KHÔNG TÁCH** | cạnh ≥ 1,4: 35 % · bóng mịn ≤ 0,033: 17 % · cả hai: 20 % |

**⚠️ Sửa (Claude tự phát hiện cùng phiên):** ở chế độ "trên vết", ngang / dài / dài-rộng của **Hydro = cỡ cửa sổ** (0,48 × 1,7 sợi, vì box Hydro lớn hơn cửa sổ) → dòng "ngang 0,49 vs 0,32 · dài / rộng 3,5 vs 3,5 giống" ở trên **không có giá trị**; hình dạng chưa so được (cần mask / box chặt).

**Cùng cỡ 33 px / sợi** (thu nhỏ ảnh LineVue như Hydro, `--vet --cung_co` → `hydro_scratch_tren_vet_cung_co.json`): **cạnh hết lệch** (0,78 → 0,70, LV 1,73 vs HY 1,31 → độ phân giải là nguyên nhân) · **bóng mịn vẫn khác** (0,90 TÁCH: LV tv 0 · HY tv 0,10) → khác thật giữa 2 bộ (ánh sáng / bề mặt Hydro). Khoảng GỘP p10–p90 (phủ cả 2): cạnh 1,05–2,27 · tối lõm 0,91–6,6 · tương phản 0,72–1,40 · nhám 0,93–1,83 · đồng hướng 0,94–1,15 · chênh sáng −15 … +19 → ghi T2-S9 kèm đường dẫn 2 bộ dữ liệu (Andy: "đường dẫn hai bộ data này phải có trong đặc tính kỹ thuật").

Nhận định (V0): (1) đo **cả box Hydro** sai lệch vì box chuyên gia trùm 22 sợi → vết bị pha loãng bởi bề mặt thường → **mọi so sánh phải đo trên vết** · (2) trên vết, cùng cỡ: scratch LineVue và Hydro **cùng một loại** về độ tối / tương phản / nhám / cạnh (khớp gộp QĐ 213 + quy đổi tên T2-N2); hình dạng chưa so được · (3) 2 đặc tính nhận dạng (cạnh, bóng mịn) **lệch theo bộ** (Hydro sợi 33 px — ít chi tiết mảnh / sợi hơn; ánh sáng khác) → ngưỡng T2-S9 **chỉ dùng cho LineVue**; Hydro cần ngưỡng riêng (như độ nhám theo video, §7.3). Cửa sổ chọn theo chi tiết mảnh mạnh nhất → thiên về vết rõ ở cả 2 bộ.

![so với Hydro, cả box](figs/scratch_lv_vs_hydro.png)
![so với Hydro, trên vết](figs/scratch_lv_vs_hydro_tren_vet.png)
![so với Hydro, trên vết, cùng cỡ 33 px / sợi](figs/scratch_lv_vs_hydro_tren_vet_cung_co.png)

### 8.5 Abrasion — bản cửa sổ CHUNG 1 × 2 sợi (CHỈ THAM CHIẾU) + GPT gọi abrasion bao nhiêu
[`abrasion_khao_sat.py`](abrasion_khao_sat.py) → `runs/ALN-EXP-065/abrasion_khao_sat.json`. 47 abrasion LV vs nền 139 · scratch LV 332 · Hydro 7 lớp (deposit 603 · spaced 1.301 · welded 284 · long scratch 507 · broken 567 · crushed 395 · bent 158). Gần nhất: **nền 0,31** · welded HY 0,34 · deposit HY 0,35 · crushed HY 0,41 … scratch LV 0,70. Có ý nghĩa: bóng mịn vs scratch 0,78 · sáng nổi vs nền 0,72; vs crushed HY ngoại hình chưa khác (AUC TB 0,65); còn lại = rộng / dài (= cỡ cửa sổ, sai số đo) + độ đỏ (camera). **Không kết luận:** Andy "mỗi lớp có đặc tính riêng" → đo lại bằng thước riêng (cỡ box abrasion, đặt cửa sổ tại chỗ SÁNG nhất — [`khao_sat_lop.py`](khao_sat_lop.py)).

**GPT gọi abrasion (RPT-030 v3, 702 box):** 120 lần (LineVue 68 / 438 · Hydro 52 / 264; tên: surface abrasion 87 · strand abrasion 28 · abrasion 4 · longitudinal 1) → Andy đồng ý abrasion **18 / 120 = 15 %**. LineVue còn lại: long scratch 21 · welded 19 · deposit 5 · gouge 4 · không lỗi 3. Hydro: chuyên gia **không có lớp abrasion** → GPT abrasion = deposit 20 · không trúng 11 · long scratch 10 · crushed 4 · spaced 4 · welded 2 · bent 1. Ngược lại 31 box Andy xếp abrasion (LV 29 · Hy 2): GPT gọi abrasion 18 · scrape 5 · gouge 6 · khác 2. → "abrasion" là **từ chung của GPT cho mảng sáng / mòn / thô rộng** (RPT-027: box > 40 px → surface / strand abrasion), không phải nhận dạng lớp.

![abrasion cửa sổ chung — tham chiếu](figs/abrasion_khao_sat.png)

### 8.6 DEPOSIT — thước riêng (Andy: "mỗi lớp có đặc tính riêng" · "làm lớp deposit trước")
[`khao_sat_lop.py --lop deposit`](khao_sat_lop.py) → `runs/ALN-EXP-065/khao_sat_LV_deposit.json` (cache `dac_tinh_tren_vet_33px_deposit.json`). Thước deposit = trung vị box deposit LineVue **1,17 × 3,07 sợi**, cửa sổ đặt tại chỗ **TỐI nhất** (so nền mượt 1 sợi); mọi nhóm đo bằng thước này; cùng cỡ 33 px / sợi. 29 deposit LV (nhóm Andy) vs nền 139 · abrasion 47 · scratch 335 · welded LV 35 · Hydro 7 lớp (deposit 606 · crushed 393 …).

| Đặc tính deposit LV (trung vị, p10–p90) | vs nền | vs abrasion | vs scratch | vs deposit Hydro | vs crushed Hydro |
|---|---|---|---|---|---|
| **tối hơn vành** −16,6 (−38,8 … +9,2) | −5,7 · 0,69 | +0,4 · **0,74** | −0,4 · **0,76** | −14,2 · 0,53 | −7,4 · 0,65 |
| **bão hoà màu** +9,4 (−3,4 … +37,5) | +0,4 · 0,68 | −1,7 · **0,73** | −4,3 · **0,82** | +4,1 · 0,60 | +1,7 · **0,72** |
| **mịn** (nhám 0,91) | 1,07 · **0,71** | 1,11 · 0,69 | 1,11 · 0,65 | 0,98 · 0,59 | 1,08 · **0,73** |
| **ít cạnh** 0,96 | 1,11 · 0,66 | 1,16 · **0,71** | 1,45 · **0,76** | 0,99 · 0,54 | 1,10 · 0,69 |
| bóng mịn 0 | 0,01 · 0,62 | 0,03 · 0,64 | 0 · 0,61 | 0,03 · 0,66 | 0,08 · **0,79** |
(ô = trung vị nhóm kia · AUC; **đậm** ≥ 0,70 = MỘT PHẦN; không cặp nào TÁCH ≥ 0,85 ngoài hình học = cỡ cửa sổ)

Nhận định (V0): (1) **deposit LV ≈ deposit Hydro** (AUC TB 0,59, khoảng cách 0,20 — gần thứ 2) → cùng một lớp ở 2 bộ · (2) deposit = **mảng tối hơn, có MÀU (bão hoà), MỊN, ít cạnh** → tách MỘT PHẦN với scratch / abrasion (0,71–0,82), với crushed Hydro (bão hoà 0,72 · mịn 0,73 · không bóng 0,79) · (3) **vs nền chỉ 0,68–0,71** → deposit nhạt khó tách khỏi vùng tối tự nhiên của cáp · (4) gần nhất là **welded LV (0,085, AUC TB 0,55)** — nhưng welded đo ở chỗ TỐI nhất của nó (thước deposit), không phải đặc trưng welded (vệt sáng phồng) → chờ chạy welded bằng thước riêng.

![deposit thước riêng](figs/khao_sat_LV_deposit.png)

### 8.7 WELDED và ABRASION — thước riêng
Cùng script → `runs/ALN-EXP-065/khao_sat_LV_welded_strand.json` · `khao_sat_LV_abrasion.json`. Bỏ hình học (rộng / dài phụ thuộc cỡ cửa sổ). AUC ≥ 0,70 in đậm.

**WELDED LineVue** (36 · thước 2,86 × 7,95 sợi · đặt chỗ chi tiết nhất): nhiều cạnh 1,31 · nhám 1,24 · **ít màu** (bão hoà −8,3, trắng xám) · phá vân 0,98.
| So với | Đặc tính (trung vị kia · AUC) |
|---|---|
| nền | **cạnh 1,04 · 0,85** · **bão hoà −0,4 · 0,77** · **nhám 1,06 · 0,77** · **phá vân 1,01 · 0,74** |
| **welded Hydro** | **tối lõm 3,0 vs 1,5 · 0,75** · **khối tối · 0,74** · độ đỏ 0,84 (camera) → Hydro = kim loại chảy TỐI, LineVue = phồng SÁNG — khớp lời Andy (C6) |
| deposit LV | **nhám 0,72** (welded thô hơn) |
| **abrasion LV** | **không đặc tính bề mặt nào ≥ 0,70** (AUC TB 0,60) — chỉ khác cỡ (welded 2,8 × 6,8 vs abrasion 0,76 × 2,8 sợi) |

**ABRASION LineVue** (47 · thước 0,76 × 2,81 sợi · đặt chỗ SÁNG nhất): sáng hơn vành +18,4 · sáng nổi 2,52 · bóng mịn 0,16 · phá vân 0,96 · ít màu −9,9.
| So với | Đặc tính (trung vị kia · AUC) |
|---|---|
| nền (chỗ sáng nhất của nền) | **sáng nổi 1,54 · 0,75** · **phá vân 1,00 · 0,74** (chênh sáng chỉ 0,58 — nền cũng có chỗ sáng) |
| scratch LV | **bóng mịn 0 · 0,82** · **chênh sáng 5,9 · 0,71** |
| welded LV | **phá vân 1,00 · 0,75** |
| **crushed Hydro** | **không đặc tính nào ≥ 0,70** (AUC TB 0,60; cao nhất độ đỏ 0,67 = camera) |
| deposit Hydro | phá vân 0,71 |

Nhận định (V0): (1) **abrasion ↔ crushed KHÔNG tách bằng bề mặt 2D** — crushed = **dập, biến dạng hình sợi** (Andy) → cần đặc tính **hình dạng sợi** (bề rộng sợi / mép sợi thay đổi tại chỗ), chưa đo · (2) **welded LV ↔ abrasion LV không tách bằng bề mặt**, chỉ khác cỡ → củng cố câu hỏi đang chờ Andy (30 box welded LV là C6 hay abrasion; F079 Andy đã xếp abrasion) · (3) welded LV ≠ welded Hydro (Hydro tối lõm hơn) → khớp Andy · (4) dấu hiệu abrasion đáng tin nhất: **sáng nổi + phá vân + bóng mịn**.

![welded thước riêng](figs/khao_sat_LV_welded_strand.png)
![abrasion thước riêng](figs/khao_sat_LV_abrasion.png)

**⚠️ CA-041 — số §8.6 / §8.7 (và phần Hydro trên vết §8.4) CHỜ ĐO LẠI.** Andy hỏi "claude đã đo gì … có hình ảnh?" → tấm kiểm từng ảnh [`tam_kiem_lop.py`](tam_kiem_lop.py): cửa sổ đo (xanh lá) lòi ra ngoài box (cam) sang nền / kẹp ở ~10 / 47 ảnh abrasion (A1-121 · A2-010 · A2-011 · A2-033 · A2-040 · A6-001 · F048 · F076 …) — căn tâm chỗ sáng nhất nhưng không giới hạn trong box. Đã sửa (giữ cửa sổ trong box) → chạy lại 3 lớp + scratch ↔ Hydro + tấm kiểm 4 lớp. Thấy thêm trên tấm kiểm: chuỗi **chấm trắng dọc sợi** (A2-003 … A2-016) là một dạng abrasion riêng; vài box abrasion trùm phần lớn nền / kẹp (A2-040, A7-010).

Bản lỗi lưu ở sổ cái SC-20261109-28. **Đã đo lại (sau sửa, tấm kiểm Claude xem trước khi đọc số) → §8.9.**

![tấm kiểm abrasion — sau sửa CA-041 (cửa sổ trong box)](figs/tam_kiem_abrasion.png)

### 8.8 DEPOSIT — chuẩn MỨC: cỡ (S1 Hydro) hay độ cao (H-05 Andy)?
Andy: *"deposit cũng làm tương tự bài bản có số liệu và đo chuẩn riêng. lưu ý Hydro còn có tiêu chuẩn chiều cao … đọc lại"*. Đọc lại: REF-015 §3.5 **S1** light = *smaller than the width of a strand* · important = *bigger* · RPT-009 **H-05** (Andy #463, QĐ 74 HYPOTHESIS) mức theo **độ nhô / cao**, đa số khung. Script [`deposit_chuan.py`](deposit_chuan.py) → `runs/ALN-EXP-065/deposit_chuan.json`; đo CẢ BOX (deposit lấp box — không dùng cửa sổ, không dính CA-041). Hydro ALN-DS-002 `data/raw/cableinspect_ad/cable_1|2|3.json`: **610 box · 39 vết** (`anomaly_id`; đa số khung: 27 light · 12 important) · 63 khung (10 %) lệch mức của vết · 14 box xoay. KTC bootstrap 2.000 **theo vết**. **Tấm kiểm xem trước khi đọc số.**

| Chuẩn | Chỉ số | Light / important (trung vị) | AUC [KTC] | Kết luận |
|---|---|---|---|---|
| **S1 cỡ** | cạnh ngắn (sợi) | 2,67 / 3,48 | 0,60 [0,46–0,74] | KHÔNG khớp nhãn |
| | cạnh dài (sợi) | 5,73 / 6,34 | 0,55 [0,40–0,69] | KHÔNG khớp |
| | luật "> 1 sợi = important" | — | đúng **34,9 %** | gần như mọi deposit Hydro > 1 sợi (light trung vị 2,7 sợi) |
| **H-05 độ cao** (chỉ số thay — ảnh 2D) | **chênh tối** (trong − vành) | −4,1 / **−30,4** | **0,78 [0,64–0,89]** (important tối hơn) | MỘT PHẦN |
| | **mật độ cạnh** (vân sợi còn thấy) | 1,14 / **0,95** | **0,69 [0,58–0,78]** (important che vân) | gần MỘT PHẦN |
| | bóng mịn · sáng nổi · nhám | 0,086 / 0,045 · 1,63 / 1,25 · 1,09 / 0,99 | 0,67 · 0,66 · 0,62 | yếu |
| | bão hoà màu · tối lõm · khối tối | −0,3 / +6,4 · 2,27 / 2,91 · ≈ 0 | 0,63 · 0,62 · 0,52 | không |

Nhận định (V0): (1) **chuẩn cỡ S1 không tái tạo nhãn mức Hydro** (khớp RPT-009 E-01 "box không cho lại mức") · (2) **ủng hộ H-05**: important = lớp **DÀY, ĐỤC, TỐI, che kín vân sợi**; light = lớp **mỏng / loang, còn thấy sợi bên dưới** — kể cả vệt rất to (C2:052_00 17,7 sợi, C3:089_00 11,9 sợi vẫn light). Chỉ số = độ đục / che phủ, không phải chiều cao thật (ảnh 2D); ngoại lệ: lớp sơn trắng dày (C2:053_00 important) sáng chứ không tối → cần chỉ số "che vân" hơn là "tối" · (3) 39 vết, 1 bộ → giả thuyết, chưa phải chuẩn.

**LineVue deposit (29, nhóm Andy):** cạnh dài > 1 sợi 25 / 29 · trung vị chênh tối −7,6 · cạnh 1,21 → gần **light Hydro** (mỏng, còn thấy vân). Tấm kiểm thấy **lỗi nhãn**: **A7-006 + A8-006 = băng dính đen quấn trên KẸP** (phụ kiện, không phải deposit; T2-S6 trước chỉ ghi 1) · không thấy deposit rõ: A1-109 · A2-029 · F118 · F137 · F146.

### 8.9 ĐO LẠI sau CA-041 (cửa sổ trong box) — số dùng được (V0)
Tấm kiểm 4 lớp xem trước: cửa sổ nằm trong box ở mọi ảnh; vấn đề còn lại là **box** (welded A2-059 / A2-062 trùm kẹp + nền, A2-063…066 rộng hơn cáp; abrasion A2-040 / A7-010 trùm nền / kẹp; deposit A7-006 / A8-006 băng dính) — chưa loại khỏi số.

| Lớp (thước · đặt) | vs nền | vs lớp LV khác | vs Hydro |
|---|---|---|---|
| **Deposit** (1,17 × 3,07 · tối) | tối −25 vs +5 **0,81** · không bóng **0,83** · sáng nổi thấp 0,75 | abrasion: tối 0,81 · bão hoà 0,78 ‖ scratch: bão hoà 0,82 · tối 0,80 | deposit HY: cùng lớp (TB 0,60) ‖ crushed HY: không bóng **0,88** · sáng nổi 0,78 · tối 0,74 |
| **Welded** (2,86 × 7,95 · chi tiết) | cạnh **0,88** · nhám 0,79 · ít màu 0,74 | deposit: vân 0,72 · nhám 0,71 ‖ abrasion: khối tối 0,74 (còn lại = cỡ) | welded HY: **phá vân 0,88** · tương phản 0,80 · tối lõm 0,76 → KHÁC lớp |
| **Abrasion** (0,76 × 2,81 · sáng) | sáng nổi 0,75 · ít màu 0,73 · phá vân 0,73 · cạnh 0,72 | scratch: bóng mịn **0,82** ‖ welded: phá vân 0,75 | **crushed HY: không đặc tính ≥ 0,70** |
| **Scratch** ↔ long scratch HY (trên vết, 33 px) | — | — | bóng mịn **0,92 TÁCH** · vân 0,80 · cạnh 0,64 (giống) · ngưỡng T2-S9 bắt 15 % Hydro |

So bản lỗi: deposit tách nền rõ hơn hẳn (0,68–0,71 → 0,75–0,83); welded ≠ welded Hydro rõ hơn (phá vân 0,88); abrasion ↔ crushed vẫn không tách. YAML T2-S9 / S10 / S11 / S12 cập nhật, bỏ nhãn "chờ đo lại".

![tấm kiểm deposit (thước riêng)](figs/tam_kiem_deposit.png)
![tấm kiểm welded](figs/tam_kiem_welded_strand.png)
![tấm kiểm scratch](figs/tam_kiem_scratch.png)

### 8.10 Abrasion ↔ crush: giả thuyết z của Andy
Andy: *"nếu đổ màu z lên crush sẽ thấy độ sâu hơn abrasion"*. [`z_crush_abrasion.py`](z_crush_abrasion.py) → `runs/ALN-EXP-065/z_crush_abrasion.json`. z = (ảnh − nền trung vị ½ sợi) ÷ độ nhám **lấy ở vành quanh box**; cùng 33 px / sợi; 29 vết crushed Hydro (1 khung / vết) · 47 abrasion LV; KTC theo cụm. Hình xem trước khi đọc số.

| Chỉ số | Crushed | Abrasion | AUC |
|---|---|---|---|
| z p5 (đuôi tối) | −4,9 | −7,6 | 0,69 [0,47–0,86] (abrasion tối hơn) |
| % z ≤ −2,5 | 12 % | 16 % | 0,66 |
| z p95 (đuôi sáng) | 2,3 | 4,7 | **0,88** (abrasion sáng hơn) |
| % z ≥ +2,5 | 4 % | 14 % | 0,86 |

Nhận định (V0): **chưa xác nhận, số đang ngược** — nhưng phép đo NHIỄU: (1) đuôi tối chủ yếu là **khe sợi** (đường đỏ chéo, CA-040) · (2) **mặt dập crush** = mảng phẳng SÁNG rộng vài sợi có viền tối (C2:063_00, C3:099_00) → ô nền ½ sợi coi là nền → z ≈ 0 ngay giữa vết · (3) Hydro nhiễu hơn (độ nhám vành 13–23 vs 6–13) → z Hydro bị nén. Hình gợi ý dấu hiệu crush = **dập phẳng: mặt sáng phẳng + viền tối** (biến dạng hình) — khác abrasion (vệt sáng nhỏ, vân còn). Cần: che khe · nền dọc sợi dài hơn vết · chuẩn nhiễu theo bộ → đo lại.

![z crush vs abrasion](figs/z_crush_abrasion.png)

### 8.11 Thử đo pixel v1 — che khe + nền dọc sợi (Andy "thử") — CHƯA ĐẠT
[`nen_doc_soi.py`](nen_doc_soi.py) → `runs/ALN-EXP-065/pixel_v1/`. 3 vòng: (1) góc structure tensor −10° (bị vệt xước gần đứng kéo lệch) → che 0,2 % · (2) dò góc khe bằng phương sai trung bình dọc đoạn 5 sợi → −14,5°, che 22 % nhưng nuốt đường mảnh Andy khoanh (dài, song song khe) · (3) khe theo mặt cắt ngang (cực tiểu sâu nhất / chu kỳ) → che 18 %. Kiểm 3 điểm (F082): vết 1 (bóng khe) **vẫn còn** ❌ · cụm xước trái **được bắt nhiều hơn** ✅ · đường mảnh x 1044 **bị che một phần** ⚠️. F023 dò góc sai (−0,5°). Nguyên nhân: khe **cong** theo mặt trụ (1 góc chung không ôm hết) + dải phản quang sát khe lọt. Hướng tiếp (chờ Andy): dùng **dò khe theo từng hàng của EXP-044** (`be_rong_soi.py`) → vị trí ngang trên sợi (0 = khe trái · 1 = khe phải) → nền = trung vị pixel cùng sợi, cùng vị trí ngang, hàng trên / dưới.

![pixel v1 F082](figs/pixel/F082/v1_so_sanh.png)
![pixel v1 F023](figs/pixel/F023/v1_so_sanh.png)

### 8.12 Đo pixel v2 — khe theo TỪNG HÀNG (EXP-044) + nền theo VỊ TRÍ NGANG TRÊN SỢI (Andy "ok")
[`nen_theo_soi_v2.py`](nen_theo_soi_v2.py) → `runs/ALN-EXP-065/pixel_v2/`. Khe: cực tiểu nổi theo sd cục bộ trên từng hàng → nối thành đường (dài ≥ 1 sợi, sâu ≥ 35 % đường sâu nhất) → bù khe hụt theo chu kỳ 1 sợi; che lõi tối + dải phản quang (liền tới điểm |lệch| > 1 sd xa nhất trong ±0,25 khe). Nền = trung vị cùng sợi, cùng vị trí ngang f (20 ngăn), ±2,5 sợi. 4 vòng (coverage nền trong vùng đo 58 % → 74 % → 90 % → 77 % sau che dải phản quang).

| Kiểm (F082) | Kết quả v2 |
|---|---|
| Đường mảnh Andy khoanh (x 1044 · y 124) phải GIỮ | ✅ giữ, bắt thành vết tối (z −6,0) |
| Cụm xước bên trái được bắt | ✅ |
| Vết 1 (x 1074 · y 124) "phải mất" | ❌ còn: z −4,35 so **chính vị trí đó trên cùng sợi** → "vết 1 = bóng khe" là **giả thuyết Claude** (từ cách đo cũ trùm khe) — v2 cho thấy có thể là vết nhỏ thật ở mép sợi → **Andy nhìn quyết** |

Còn lại: che dải phản quang lan vào mép sợi sáng (trái vùng đo); coverage 77 %; độ nhám F082 16,9 · F023 8,6; vết tối 38 / 40 · sáng 28 / 33 (F082 / F023). Tham số K 2,5 · ±2,5 sợi · 20 ngăn · ngưỡng khe = Claude đặt, chưa kiểm. **Chưa áp cho lớp khác** cho tới khi Andy duyệt bằng mắt trên F082 / F023.

![pixel v2 F082](figs/pixel/F082/v2_so_sanh.png)
![pixel v2 F023](figs/pixel/F023/v2_so_sanh.png)

### 8.12b Duyệt mắt v2 (Andy, phiên 33 — 10/11) + đo pixel v3 (ALN-223, Andy "ok")
**Andy duyệt mắt F082 v2: "máy bắt đúng"** — vết x 1044 · y 124 (đường mảnh) và vết x 1074 · y 124 ("vết 1" mà Claude phiên 32 đoán là bóng khe) đều là **vết thật**; dấu + ở hình v2 đã che vết → hình kiểm không đặt dấu đè ([vet_7_8_ro.png](figs/pixel/F082/vet_7_8_ro.png)). Andy: vết nhỏ "mờ, nhỏ hơn", đoán 60 % là vết thật (xước nhỏ / bụi) — **ngưỡng z ≤ −2,5 = ngưỡng BẤT THƯỜNG, không phải ngưỡng lỗi**. Andy: vết 5 (z −2,82) đậm gần vết 8, vết 6 (z −2,83) rất nhạt → z (chênh ÷ độ nhám CHUNG) không theo mắt; tỉ lệ tương phản (nền − ảnh) / nền thô: 60 % / 22 % → khớp mắt.

[`nen_theo_soi_v3.py`](nen_theo_soi_v3.py) → `runs/ALN-EXP-065/pixel_v3/` (CPU; mask F082 / F023 chạy thêm Qwen + SAM 3 GPU máy, 0 USD, `dai_cap_065.chay`). Đổi so v2: (1) vùng đo = box ∩ mask SAM · (2) che khe **không lan** (hở > 2 px thì dừng) · (3) mỗi vết thêm `ti_le_tuong_phan` (trên nền theo sợi). Không gộp cặp tối–sáng (chưa duyệt); không bỏ viền bóng sát khe (Andy: vết sát khe là thật).

| | F082 v2 → v3 | F023 v3 | Ảnh Andy f00082426 v3 |
|---|---|---|---|
| mask SAM phủ box | — → 100 % (không đổi vùng) | 100 % | 96,6 % (vùng = cả mask) |
| khe che / có nền trong vùng | 25,9 / 77,3 % → 25,3 / 78,1 % | 18,3 / 84,0 % | 20,7 / 73,9 % |
| vết tối / sáng | 38 / 28 → 41 / 29 | 50 / 40 | 93 / 82 |
| 2 vết Andy duyệt (thật) | giữ: đường mảnh z −6,38 · tl 63 % · vết nhỏ z −3,63 · tl 80 % | — | — |

Nhận định (V1, 1–3 ảnh, chưa thống kê): (a) mask SAM không đổi gì trên ô EXP-045 (box nằm trọn trong cáp) — chỉ có tác dụng khi đo cả dải · (b) che không lan đổi rất ít (khe 25,9 → 25,3 %) · (c) **vết 5 F082 (z −2,82, Andy: đậm) MẤT ở v3** — độ nhám 16,93 → 17,05 đủ đẩy vết sát ngưỡng xuống dưới 2,5 / ngắn < 0,15 sợi → ngưỡng z quá nhạy với vết sát ngưỡng · (d) ảnh Andy: 93 vết tối, phần lớn tỉ lệ tương phản 15–35 % và dồn ở mép trái cáp → ngưỡng z bắt nhiều "bất thường nhạt". ⚠️ Số thứ tự vết đổi giữa v2 / v3 (đánh theo y): vết nhỏ x 1074 = v2 số 8 → v3 số 7; đường mảnh x 1044 = v2 số 7 → v3 số 8. Việc kế (chờ Andy): tấm kiểm Andy có / không / không chắc trên vết trải đều tỉ lệ tương phản → chọn ngưỡng theo mắt (z, tỉ lệ, hay cả hai).

![pixel v3 F082](figs/pixel/F082/v3_so_sanh.png)
![pixel v3 F023](figs/pixel/F023/v3_so_sanh.png)
![pixel v3 ảnh Andy](figs/pixel/ANDY_f00082426/v3_so_sanh.png)

### 8.12c Tấm kiểm ngưỡng đo pixel (ALN-223 / CT-028, Andy "triển khai ngay 223", phiên 33)
[`tam_kiem_223.py`](tam_kiem_223.py) → [trang 1](figs/tam_kiem_223/trang_1.png) · [2](figs/tam_kiem_223/trang_2.png) · [3](figs/tam_kiem_223/trang_3.png) · [4](figs/tam_kiem_223/trang_4.png) + phiếu [`tam_kiem_223_phieu.csv`](tam_kiem_223_phieu.csv); khoá ô → số đo `runs/ALN-EXP-065/tam_kiem_223/khoa.json` (Andy chấm mù). Nguồn: đo pixel v3, ứng viên **z ≥ 2,0** (hạ từ 2,5 vì vết 5 F082 rớt ở v3), pilot T11 23 ảnh + F023 + ảnh Andy f00082426 — **không E3 / Q4** (F082 thuộc Q4 → không đưa vào). Chỉ vết tối; 8 ngăn tỉ lệ tương phản 0,10–0,90 × 5 vết, ≤ 3 vết / ảnh, seed 20261110, xáo thứ tự.
**Lượt 1 xem hình trước khi trình (bài học CA-040 / 041):** 6 / 10 ô trang 1 là vết nằm **trên đường mép cáp ↔ nền** (bóng mép mặt trụ) → thêm luật bỏ vết cách mép mask < 0,25 sợi: bỏ **878 / 4.629** vết tối ứng viên (19 %); ngăn tương phản 0,8–0,9 còn **0** vết (toàn bộ vết tương phản rất cao là bóng mép) → tấm kiểm **35 ô** (7 ngăn × 5). Ghi nhận: đo pixel cần bỏ dải mép cáp khi dùng thật (≠ "viền bóng sát khe" — Andy: vết sát khe là thật).
Andy chấm mỗi ô: (1) **rõ / mờ / không thấy** (mốc mắt: vết 5 F082 = rõ · vết 6 = mờ) · (2) **lỗi / không / không chắc** → Claude ghép khoá → ngưỡng tỉ lệ tương phản = mức Andy bắt đầu "rõ"; xem "lỗi" có tách bằng số đo (tương phản, cặp tối–sáng) không.

**Kết quả (Andy chấm đủ 35 ô, phiên 33 — [`tam_kiem_223_ghep.py`](tam_kiem_223_ghep.py) → `runs/ALN-EXP-065/tam_kiem_223/ghep.json`; Andy sửa / xác nhận 5 ô sau khi xem ô lệch → [`tam_kiem_223_sua.json`](tam_kiem_223_sua.json): K07 → **rõ / lỗi — deposit giữa hai cáp** (Andy: "nhìn rất rõ vệt to và biết ngay là lỗi"; phiếu ghi không thấy / không tính) · K20 → rõ / không lỗi · K27 → **rõ** / không lỗi (Andy: "thấy rõ hơn K28, gần bằng K23 · K28 nhìn kỹ mới thấy") · K35 → **rõ**: **vết đen = bụi (không lỗi), vết sáng ngay cạnh = abrasion (lỗi)** (Andy: "k35 rất rõ … nếu đen thì không phải lỗi, nếu tính sáng chính là lỗi abrasion"; phiếu ghi mờ):** rõ 25 · mờ 8 · không thấy 2 · lỗi 14 · không 16 · không chắc 5.
1. **"Thấy" ↔ tỉ lệ tương phản (V1, 35 ô / 25 ảnh):** AUC rõ vs (mờ + không) = **1,00** — tách hoàn toàn (|z| 0,73 · độ dài 0,68) · **ngưỡng tương phản ≥ 0,30 → đúng 35 / 35**; rõ: 0,30–0,77 (trung vị 0,55) · mờ: 0,12–0,27 (trung vị 0,20) · không thấy: 0,15–0,24 → ranh giới thấy rõ nằm giữa **0,27 và 0,30**. Diễn tiến: phiếu gốc 31 / 35 (AUC 0,886) → sau Andy xem lại 5 ô lệch: 35 / 35. 5 ô Andy sửa đều là ô máy "lệch" (35 / 35 là mức khớp sau đối chiếu). **QĐ 217 — Andy chốt ngưỡng 0,30, không làm lượt 2:** *"không phải andy không thấy. nhưng vì andy không so sánh các vết với nhau. và không biết ngưỡng nào là min. sau khi có số đo andy đã xác nhận lại. không cần test nữa"*. ⇒ **ngưỡng "thấy rõ" = tỉ lệ tương phản 0,30 cho vết tối (QĐ 217)** (thay z 2,5 làm ngưỡng thấy; z chỉ còn để lấy ứng viên).
2. **"Lỗi" trong nhóm rõ (V0 — 12 lỗi vs 7 không, bỏ 5 không chắc + 2 ô khe K17 / K18):** **có vết sáng sát bên (≤ 0,3 sợi)** AUC 0,77 — lỗi 9 / 12 có cặp, không lỗi 4 / 7 · |z| 0,64 · tương phản 0,69. **Phản ví dụ K35:** cặp tối–sáng nhưng vết tối là bụi, vết sáng mới là lỗi (abrasion) → cặp tối–sáng chỉ nói "có gì đó ở đây", phải xét **vết nào trong cặp** là lỗi (vết sáng → abrasion ALN-228; vết tối → bụi / scratch ALN-224). ⇒ gợi ý (chưa đủ mẫu), cần thêm mẫu lỗi / không lỗi trước khi dùng.
3. Andy ghi chú: K17 / K18 "lỗi (đây là khe giữa hai cáp)" · K07 rãnh giữa 2 sợi "không tính" · K21 / K26 "vết đen trên biên cáp" = không lỗi → khe sâu / bẩn vẫn lọt qua che khe và biên cáp vẫn sinh vết → việc tiếp: hỏi Andy nghĩa K17 / K18 (khe có lỗi hay khe = không lỗi) · đo khe riêng (dùng cho ALN-226 spaced).

![tấm kiểm ALN-223 — kết quả](figs/tam_kiem_223/ket_qua.png)

### 8.12d Dải mép cáp vs vùng sát khe + kiểm C2 F141 (Andy phiên 33: "bổ sung sơ đồ mép cáp vào báo cáo và thử nghiệm chấm đen dọc hai biên cáp")
[`mep_cap_c2.py`](mep_cap_c2.py) → `runs/ALN-EXP-065/mep_cap_c2.json` + [hình](figs/mep_cap/so_do_mep_cap.png). F141 = ảnh Q4 (cùng F082) — chẩn đoán vì Andy chỉ đích danh. Đo pixel v3 (z ≥ 2,0, cả mask): 174 vết tối cả ảnh, 27 bị bỏ vì dải mép 0,25 sợi · ô F141 cách mép cáp 0,72–1,58 sợi → **47 vết trong ô, 0 bị bỏ**; 4 vết rõ ≥ 0,30 (còn lại mờ, khớp Andy "bụi dơ, không thấy defect"). Kết luận V0 (1 ảnh): "biên cáp" của C2 = sợi sát biên, không phải đường mép cáp ↔ nền → dải mép không bỏ nhầm; kiểm thêm ảnh C2 khác ở ALN-224. Báo cáo: [BAO_CAO_THU_NGHIEM v0.3](BAO_CAO_THU_NGHIEM.md) §7.1–7.2.

![dải mép cáp vs vùng sát khe](figs/mep_cap/so_do_mep_cap.png)

### 8.12e Bộ lỗi khó vẽ — gom 51 ô + đo từng vết (ALN-224, Andy phiên 33: "tập hợp tất cả hình tương tự có defect và khó vẽ … phân tích trên các hình đó thay vì làm hết" · "ok")
Gom: [`gom_kho_ve.py`](gom_kho_ve.py) → `runs/ALN-EXP-065/kho_ve/` (51 ô EXP-045 Andy đã ghi chú khó vẽ: Q4 33 · pilot 15 · L01 3; cắt ảnh gốc giữ tỉ lệ, 48 px / sợi) + [tổng quan](figs/kho_ve/tong_quan.png). Q4 chỉ định nghĩa lớp / chẩn đoán (Andy tự đưa ví dụ Q4). Đo: [`do_kho_ve.py`](do_kho_ve.py) → `runs/ALN-EXP-065/kho_ve_do/` (pixel v3, ứng viên z ≥ 2,0, vết tối + sáng, rõ = tương phản ≥ 0,30 — QĐ 217; vết sáng dùng tạm cùng mức, chưa kiểm). **Luật mép mới:** chỉ bỏ BÓNG LIỀN dọc mép (cách mép < 0,25 sợi, dài ≥ 0,5 sợi, mảnh cao / rộng ≥ 4) — chấm rời sát mép giữ (Andy bien_bui_den_moc). Bỏ 41 bóng liền / 51 ô.

| Nhóm | Ô | Box thước TB (sợi) | Vết rõ / ô | Rõ tối / sáng | Rõ sát mép (< 0,25) | Rõ có cặp tối–sáng ≤ 0,3 sợi |
|---|---|---|---|---|---|---|
| 1 vết dọc biên | 6 | 8,0 | 6,0 | 24 / 12 | 16 / 36 | 33 / 36 |
| 2 khe bụi | 3 | 2,3 | 2,0 | 4 / 2 | 2 / 6 | 2 / 6 |
| 3 đen deposit hay bụi | 4 | 2,3 | 8,0 | 19 / 13 | 13 / 32 | 22 / 32 |
| 4 mốc bụi đen | 11 | 2,1 | **1,4** | 8 / 7 | 7 / 15 | 10 / 15 |
| 5 abrasion nhẹ | 7 | 2,0 | 2,3 | 11 / 5 | 4 / 16 | 9 / 16 |
| 6 mix dày đặc | 8 | 7,4 | **45,9** | 205 / 162 | 19 / 367 | 252 / 367 |
| 7 box rộng nhiều vết | 12 | 5,9 | **23,0** | 153 / 123 | 14 / 276 | 181 / 276 |

Nhận định (V0, chưa Andy xác nhận loại): (a) box thước dài ở nhóm 6 / 7 chứa trung bình 23–46 vết rõ → "1 box / vết" không khả thi cho người; khớp đề xuất box vùng (ALN-210) · (b) **mốc bụi đen** chỉ 1,4 vết rõ / ô — phần lớn **mờ** (< 0,30), khớp Andy "không defect" · (c) vết dọc biên + đen deposit / bụi: **40–44 % vết rõ nằm sát mép** (< 0,25 sợi) → luật mép cũ (bỏ cả dải 0,25) sẽ mất gần nửa; luật mới giữ · (d) cặp tối–sáng gặp ở hầu hết vết rõ nhóm dày đặc → không đủ để tách lỗi, cần loại từng vết. **Tấm kiểm loại từng vết** (40 vết rõ, ≤ 6 / nhóm, ≤ 2 / ô, xáo, chấm mù): [trang 1](figs/kho_ve/tam_kiem_1.png) · [2](figs/kho_ve/tam_kiem_2.png) · [3](figs/kho_ve/tam_kiem_3.png) · [4](figs/kho_ve/tam_kiem_4.png) + phiếu [`kho_ve_phieu_v2.csv`](kho_ve_phieu_v2.csv) (Andy phiên 33: thêm mức thấy như tấm kiểm 223 + tên defect → 3 cột: **thấy** rõ / mờ / không · **lỗi** có / không / không chắc · **tên defect** bụi / mốc / deposit / abrasion / scratch / khác; phiếu v1 `kho_ve_phieu.csv` bỏ, chưa điền) — **chờ Andy chấm**.

**Kết quả Andy chấm 40 vết** ([`kho_ve_ghep.py`](kho_ve_ghep.py) → `runs/ALN-EXP-065/kho_ve_do/ghep.json`; tên Andy ghi tự do → chuẩn hoá nhóm, giữ nguyên văn cột `ten_andy`):
- **Thấy:** 39 rõ · 1 mờ (V25, tương phản 0,32 — sát ngưỡng) → ngưỡng 0,30 (QĐ 217) giữ trên loại vết khó.
- **Loại:** mốc đen 21 (không lỗi; 18 tối) · scratch 8 (gồm "scratch vết mốc đen" — xước cũ bám mốc = lỗi) · abrasion 6 (đều vết sáng) · **crush 2** (V08 "hõm mất kim loại, crush nhẹ" F140 · V38 "crush vừa" F038 — ⚠️ QĐ 215 ghi "~~không lớp crush LineVue~~ (sửa QĐ 218: LineVue có crush, ít, giữ lớp)") · khác 2 (V26 F035: *"vết này rất nhiều … cả hai bên biên cáp mà cả trên bề mặt, nhìn vết dơ và kéo dài như là scratch long nhưng không phải xước"* · V34 vết đen trong mảng đen lớn, có thể cáp bị cạ) · sáng nhẹ không lỗi 1.
- **Lỗi vs không lỗi (15 vs 19, V0):** cỡ (số px) AUC 0,83 · độ dài 0,80 · tương phản 0,78 · |z| 0,51 · cặp tối–sáng 0,52 · nhám 0,41 → **trên vết khó, cặp tối–sáng KHÔNG tách lỗi** (khác tấm kiểm 223); cỡ + độ dài + tương phản mới tách.
- **Scratch vs mốc đen (8 vs 21):** độ dài AUC **0,90** (trung vị 0,48 vs 0,24 sợi) · cỡ 0,87 (71 vs 30 px) · cách mép 0,77 (scratch 1,18 vs mốc 0,53 sợi — mốc gần biên hơn) · tương phản chỉ 0,64.
- Nhóm Andy xếp ở `kho_ve` ≠ loại từng vết: ví dụ nhóm "khe bụi" có 2 abrasion + 4 mốc; nhóm "đen deposit hay bụi" có 3 scratch + 3 mốc → trong một ô khó vẽ có **nhiều loại vết lẫn** — khớp Andy "box dài trùm hết các vết là sai".

![40 vết lỗi khó vẽ theo loại Andy chấm — trái: tương phản ↔ |z|; phải: độ dài ↔ độ nhám (● tối · ▲ sáng)](figs/kho_ve/ghep.png)

**Andy làm rõ tên gọi (phiên 33):** *"Deposit: lưu ý trong hydro định nghĩa rõ và ngưỡng này làm được kể cả ở linevue. phần đang nghiên cứu nhiều vết đốm đen là bụi bẩn mốc,… chưa thống nhất tên gọi là deposit."* → (1) **deposit = lớp Hydro định nghĩa rõ**, đo được cả trên LineVue (§8.6 / §8.8: tách nền 0,75–0,83, LV ≈ Hydro; mức theo độ dày / che vân H-05 0,69–0,78) · (2) nhóm **đốm đen bụi / bẩn / mốc** đang nghiên cứu ở §8.12e **KHÔNG gọi là deposit** — tên chưa thống nhất (tên làm việc: "mốc / bụi đen", không lỗi, cảnh báo ALN-209).

**Deposit ↔ mốc / bụi đen — khi nào deposit, khi nào cảnh báo** (Andy phiên 33; [`deposit_vs_moc.py`](deposit_vs_moc.py) → `runs/ALN-EXP-065/deposit_vs_moc.json`). Cùng đo pixel v3: 27 / 29 box deposit LineVue (nhóm Andy `nhom_andy_v1`, vết tối lớn nhất trong box) vs 18 vết tối Andy chấm mốc đen (tấm kiểm). Đơn vị theo sợi.

| Đặc trưng | Deposit (trung vị) | Mốc / bụi (trung vị) | AUC | Ngưỡng Youden (deposit ≥) | Deposit qua / mốc qua |
|---|---|---|---|---|---|
| **Diện tích vết tối** | 0,074 sợi² | 0,007 sợi² | **0,92** | **0,014 sợi²** (≈ 65 px khi sợi 68 px) | 93 % / 17 % |
| **Rộng** | 0,30 sợi | 0,05 sợi | **0,92** | 0,07 sợi | 85 % / 17 % |
| **Dài** | 0,73 sợi | 0,24 sợi | **0,91** | 0,34 sợi | 93 % / 22 % |
| Tỉ lệ tương phản | 0,51 | 0,43 | 0,65 | 0,47 | 74 % / 33 % |
| Cách mép | 0,93 sợi | 0,55 sợi | 0,65 | — | — |
| \|z\| | 3,6 | 4,5 | 0,38 (ngược) | — | — |

Nhận định (V0): **độ đậm KHÔNG phân biệt** deposit với mốc (cả hai đều tối rõ, tương phản 0,43–0,51); **CỠ phân biệt** — mốc / bụi là chấm / vạch **mảnh** (rộng ~0,05 sợi ≈ 3 px, dài ~¼ sợi), deposit là **mảng** rộng ~⅓ sợi, dài ~¾ sợi, diện tích gấp ~10 lần. Quy tắc tạm đề xuất (chưa QĐ): vết tối **rõ (tương phản ≥ 0,30)** và **diện tích ≥ 0,014 sợi²** (hoặc rộng ≥ 0,07 sợi) → **deposit**; rõ nhưng nhỏ / mảnh → **cảnh báo mốc / bụi**; vùng chồng lấn 0,01–0,03 sợi² → người xem. Giới hạn: 2 nguồn khác nhau (RPT-030 v3 vs tấm kiểm phần lớn Q4), ít mẫu, ngưỡng chọn trên chính mẫu (lạc quan); 3 / 27 deposit có tương phản < 0,30 (deposit mờ); mức nặng / nhẹ deposit vẫn theo H-05 (độ dày / che vân). Cần kiểm trên mẫu mới trước khi khoá.

![deposit vs mốc / bụi đen — trái: diện tích ↔ tương phản; phải: rộng ↔ dài](figs/kho_ve/deposit_vs_moc.png)

**Đo lại MÀU + gợi ý cao độ** (Andy phiên 33: *"theo hydro deposit khá lớn rộng, thậm chí có cao độ … deposit Hydro có cả vết cháy đen nhưng độ đen này do overheat chứ không phải mold hay bụi bẩn. phân biệt màu thế nào đo lại"*; ví dụ Andy gửi: `cat_chuan/deposit/A8-003` · `A3-024`). [`deposit_mau.py`](deposit_mau.py) → `runs/ALN-EXP-065/deposit_mau.json`. Lab OpenCV, CHÊNH so vành nền 0,5 sợi quanh box; vùng vết = pixel tối trong box. HY = 111 box deposit Hydro (≤ 3 / vết) · LV = 27 deposit LineVue · MỐC = 17 vết mốc đen.

| Trung vị | Deposit Hydro | Deposit LineVue | Mốc / bụi đen | AUC LV ↔ mốc | AUC HY ↔ mốc |
|---|---|---|---|---|---|
| ΔL* (độ tối so nền) | −31 | **−35** | −26 | 0,66 (deposit tối hơn) | 0,64 |
| Độ màu C* của vết | 3,2 | **6,3** | **12,2** | 0,69 (mốc **có màu** hơn) | 0,80 |
| Δa* (+ đỏ / nâu) | +2 | +2 | 0 | 0,76 | **0,83** |
| Δb* (+ vàng) | −2 | −2 | +0,5 | 0,76 (mốc ngả vàng) | 0,71 |
| Sáng nổi trong box (cao độ?) | 0,002 | 0,011 | 0 | 0,66 | 0,60 |
| Diện tích box (sợi²) | 15,7 | 3,6 | 0,03 | **1,00** | **1,00** |

Ví dụ Andy: **A8-003** mảng đen lớn — ΔL* −70, C* 2,8 (đen trung tính), tương phản 0,78, vết 0,37 sợi² → deposit rõ · **A3-024** vệt đen trong khe dưới sợi — ΔL* −49, C* 4,1, vết 0,021 sợi² (rơi vào vùng chồng lấn 0,01–0,03) → cỡ một mình chưa đủ, màu đen trung tính + rất tối nghiêng về deposit.
Nhận định (V0): **màu phân biệt YẾU HƠN cỡ** — deposit (kể cả cháy đen overheat Hydro) là **đen trung tính, tối sâu** (C* thấp 3–6, hơi ngả đỏ / nâu Δa* +2); mốc / bụi **nhạt hơn và có màu** (C* ~12, ngả vàng / xám). Chênh màu chỉ vài đơn vị Lab trên ảnh JPEG → dùng làm **điểm cộng**, không làm ngưỡng chính. Cao độ (sáng nổi, dốc biên) **không đo được tin cậy** từ ảnh 2D (AUC 0,60–0,66). Đề xuất quy tắc (chưa QĐ): vết tối rõ + diện tích ≥ 0,014 sợi² → deposit; vùng chồng lấn 0,01–0,03 sợi² → thêm màu: ΔL* ≤ −35 và C* ≤ 6 → nghiêng deposit, C* ≥ 10 → nghiêng mốc / bụi; còn lại người xem.

![deposit Hydro / LineVue vs mốc — trái: màu Δa*–Δb*; giữa: độ tối ↔ độ màu; phải: gợi ý cao độ](figs/kho_ve/deposit_mau.png)

### 8.12f QĐ 220 — welded (kim loại CHẢY) ↔ deposit (kể cả overheat chưa chảy): nhóm v2 + đo lại đặc trưng
Andy (phiên 33): Hydro gom vết đen do overheat chưa chảy vào deposit; chỉ khi kim loại chảy (dính / rỗ / chảy đứt đoạn) mới là welded. Andy tách 4 welded thật (A3-084 · A4-014 · A6-013 · A6-014); 32 ảnh còn lại của thư mục welded → deposit; *"chỉnh lại file đúng folder và sửa tên cho đúng. xem lại data có gì đặc trưng thì bổ sung vào đặc trưng cho đúng ngưỡng"*. Đã: chuyển thư mục `runs/ALN-EXP-065/cat_chuan/` (welded_strand 4 · deposit 61; bỏ thư mục `real welded`) · khoá [`nhom_andy_v2_20261110.csv`](nhom_andy_v2_20261110.csv) ([`nhom_andy_v2.py`](nhom_andy_v2.py), từ v1 ở git HEAD; v1 giữ) · CA-042 (hàm khoá cũ tự ghi đè v1 — đã sửa).
Đo: [`welded_deposit_v2.py`](welded_deposit_v2.py) → `runs/ALN-EXP-065/welded_deposit_v2.json` (16 chỉ số REF-018 cả box + màu Lab). Hydro welded 51 · deposit 117 (≤ 3 box / vết) · LineVue welded 4 · deposit gốc 29 · deposit overheat 32.

| Trung vị | Welded HY | Deposit HY | Welded LV (4) | Deposit LV gốc | Deposit LV overheat |
|---|---|---|---|---|---|
| **Độ đồng hướng vân `coh`** (thấp = phá vân) | **0,71** | 0,92 | **0,75** | 0,97 | **1,03** |
| Cạnh | 1,50 | 1,12 | 2,14 | 1,21 | 1,32 |
| Độ nhám | 1,34 | 1,08 | 1,61 | 1,06 | 1,20 |
| Tối lõm | 3,7 | 2,6 | 2,0 | 2,2 | 1,4 |
| ΔL* vùng tối | −34 | −31 | −25 | **−35** | **−22** |
| Dài box (sợi) | 4,9 | 5,6 | 4,2 | 3,1 | **8,6** |

- **Dấu hiệu "chảy" = PHÁ VÂN sợi:** Hydro welded ↔ deposit tách tốt nhất bằng `coh` (AUC 0,16 → đảo chiều = 0,84); ngưỡng Youden **coh ≤ 0,79 → welded** (welded HY 78 % · deposit HY 17 %). Phụ: cạnh ≥ 1,33 (AUC 0,76) · nhám ≥ 1,23 (0,71).
- **LineVue overheat (32) — 0 / 32 rơi phía welded theo coh** (trung vị 1,03 = vân nguyên) → **ủng hộ QĐ 220**: vệt phồng / trắng đục dọc sợi là overheat **chưa chảy** → deposit. Deposit gốc LV: 3 / 29.
- **Welded LineVue 4:** A4-014 (coh 0,59) · A6-013 (0,39) phá vân rõ — kim loại chảy lòi biên; A3-084 (0,97) · A6-014 (0,91) **vân còn** theo số đo (A3-084 hõm nhỏ, A6-014 mảng trắng sần) → 2 / 4 không qua ngưỡng phá vân — n = 4, chỉ mô tả; cạnh / nhám cao ở cả 4 (cạnh 1,29–3,47).
- **Deposit LineVue có 2 dạng:** gốc = mảng **đen** (ΔL* −35) ngắn · overheat = vệt **sáng / xám** dài (ΔL* −22, dài 8,6 sợi, có màu C* 9). ⚠️ Quy tắc deposit ↔ mốc T2-S16 (QĐ 219) chỉ áp **vết tối** → dạng overheat sáng **không** được T2-S16 bắt — cần đặc trưng riêng (vân còn + phồng / trắng đục, dài) → việc tiếp.
V0: Hydro sợi 33 px tạm; LV welded 4 box; ngưỡng chọn trên chính mẫu.

![welded ↔ deposit v2 — trái: coh (phá vân) ↔ cạnh, đường chấm = ngưỡng Hydro; phải: màu vùng tối](figs/welded_deposit_v2.png)

**Kiểm 5 ảnh Andy tách khỏi deposit (`cat_chuan/deposit/New folder`: A2-029 · A5-004 · F079 · F118 · F137 — "vết dơ giữa cáp hay vết mốc đen?")** — [`kiem_new_folder.py`](kiem_new_folder.py) → `runs/ALN-EXP-065/kiem_new_folder.json` (V0):

| Ảnh | Vết tối / rõ | Vết rõ lớn nhất (sợi²) · rộng (sợi) | T2-S16 | Khe trong box − khe ngoài (mức xám) | Cách mép (sợi) |
|---|---|---|---|---|---|
| A2-029 | 2 / 1 | 0,005 · 0,03 | cảnh báo mốc / bụi | +22 (không tối hơn) | 0,0 |
| A5-004 | 1 / 1 | 0,008 · 0,12 | cảnh báo mốc / bụi | không có khe trong box | 1,2 |
| F079 | 6 / 1 | **0,015** · 0,09 | deposit (sát ngưỡng 0,014) | +12 | 0,2 |
| F118 | 5 / 0 | — | không có vết tối rõ | **−14** (khe tối hơn) | 1,9 |
| F137 | 0 / 0 | — | không có vết tối rõ | không có khe trong box | 0,9 |

Nhận định: **không ảnh nào là deposit rõ** (khớp Andy tách ra) — A2-029 · A5-004 = chấm / vạch mốc–bụi nhỏ (cảnh báo) · F118 · F137 = không có vết tối rõ (mờ) · F079 sát ngưỡng → người xem (phiên 32 Andy gọi abrasion). **"Dơ giữa cáp" chưa đo được tin cậy:** chỉ F118 có khe trong box tối hơn khe xung quanh (−14); đo pixel v3 che khe nên vết trong khe không thành "vết" → cần cách đo riêng cho khe (độ tối / bề rộng khe theo hàng, nối ALN-226).

Andy "ok": A2-029 · A5-004 → thư mục `cat_chuan/canh_bao_moc_bui/` · F118 · F137 → `cat_chuan/không_lỗi/` · F079 → `abrasion/` (khớp khoá `nhom_andy_v3_20261110.csv`); bỏ `deposit/New folder`. Thư mục hiện: long_scratch 248 · gouge_nick 87 · deposit 56 · abrasion 48 · o_F_EXP045 7 · khác 5 · welded_strand 4 · không_lỗi 3 · canh_bao_moc_bui 2 · Crushed 1.

**Nhóm "khác" (corrosion / bóc lớp)** (Andy phiên 33: "phân tích cat_chuan/khác") — [`phan_tich_khac.py`](phan_tich_khac.py) → `runs/ALN-EXP-065/phan_tich_khac.json`. 5 box A7-002…007 nhưng chỉ **2 khung của 1 video** (old video 1) → thực chất 2 mẫu; hình: dải **nâu đỏ chạy dọc một sợi** cáp mảnh.

| Trung vị vùng tối so nền | Khác (5) | Deposit LV (56) | Abrasion LV (48) | Mốc / bụi (17) |
|---|---|---|---|---|
| ΔL* | **−47** | −28 | −18 | −26 |
| Δa* (+ đỏ) | **+3** (2…+7) | +1 | 0 | 0 |
| Δb* (+ vàng / nâu) | **+3** (+1…+5) | **−2** | −0,5 | +0,5 |

Nhận định (V0, 2 mẫu): vùng tối nhóm "khác" là **duy nhất nằm ở góc ĐỎ + NÂU** (Δa* > 0 **và** Δb* > 0, cả 5 box), rất tối; deposit LV ngả lạnh (Δb* < 0), mốc gần trung tính. Màu **cả box** không phân biệt (box ôm nhiều nền sợi bạc). Gợi ý đặc trưng corrosion / gỉ: vùng tối Δa* ≥ +2 và Δb* ≥ +1 (chưa phải ngưỡng — cần thêm video). Lớp corrosion vẫn **chờ Andy chốt** (T2-N1); dữ liệu hiện chỉ 1 video.

![nhóm khác so deposit / abrasion / mốc — trái: màu cả box; phải: màu vùng tối](figs/phan_tich_khac.png)

**Sàng lọc dải nâu đỏ trong dataset gốc** (Andy: "loại này trong dataset cũng nhiều, vào dataset gốc kiểm tra") — [`quet_nau_do.py`](quet_nau_do.py) → `runs/ALN-EXP-065/quet_nau_do.json`. Mẫu 375 ảnh: mọi ảnh 4 video cũ + 12 ảnh / video inspection + 20 old_defect; mask dải cáp Qwen + SAM 3 (tạo thêm 358, GPU máy, 0 USD; ước lượng dải bằng màu thất bại — lẫn kẹp). Ứng viên = vùng tối (ΔL ≤ −25) ngả đỏ + nâu so trung vị dải, dài dọc ≥ 60 px.
- Ngưỡng lỏng (Δa*, Δb* ≥ +2): **229 / 375** — xem [top 24](figs/quet_nau_do/ung_vien_top24.png): phần lớn ở inspection là **mép tối của cáp giáp nền đất nâu** (giả) → ngưỡng lỏng vô dụng.
- Ngưỡng chặt **Δb* ≥ 10 (Δa* ≥ 2):** **25 / 375** — **21 ở old_old_video_1** (21 / 73 khung), 3 inspection_04, 1 inspection_14 ([hình](figs/quet_nau_do/db10_ngoai_video1.png)): video 1 = dải nâu đỏ rõ dọc một sợi (đúng kiểu A7); inspection_04 / 14 = sợi tối phía bóng giáp nền đất — **chưa chắc** là đổi màu thật.
- Nhận định (V0, mẫu): trong tập quét, dải nâu đỏ rõ **tập trung ở old_old_video_1**; ở video inspection chưa thấy rõ (mỗi video chỉ quét 12 ảnh). Ngưỡng sàng lọc tạm Δb* ≥ 10 — chờ Andy xem hình xác nhận trước khi quét đủ 2.241 ảnh (~2 giờ GPU).

### 8.12g Bộ Andy1011 (Andy tự phân loại toàn LineVue) — SƠ BỘ SHADOW
Andy (phiên 33) tạo `D:\AutoLine\Andy1011` (bản copy, xoá sau khảo sát): Deposit 354 · Discoloration 40 · Shadow (Big strand 256 · Small cable 73 · Small strand 60) · space strand 2 — 763 ảnh khác nhau, đều trong ALN-DS-003. Thư mục gốc của khách: **Discoloration 40 / 40 và Shadow Small cable / Small strand 100 % nằm trong `good`** (Big strand 105 good / 151 anomaly; Deposit 354 / 354 anomaly) → khách coi shadow + discoloration là **không lỗi**. Andy: shadow / discoloration không cần đo hết — báo sơ bộ. Đo: [`do_andy1011.py`](do_andy1011.py) (mask Qwen + SAM 3 cả 763 ảnh, đo pixel v3 cả dải cáp) · sơ bộ: [`shadow_so_bo.py`](shadow_so_bo.py) → `runs/ALN-EXP-065/shadow_so_bo.json`.

Đã đo: **94 ảnh shadow (đều inspection_14 = tập để dành → CHỈ MÔ TẢ)** · 75 ảnh deposit (không để dành, đang đo tiếp).

| Vết tối rõ (≥ 0,30) | Shadow (94) | Deposit (75) |
|---|---|---|
| Ảnh có vết tối rõ | 100 % | 100 % |
| Vết rõ / ảnh (TB) | 32 | 58 |
| **Quy tắc deposit T2-S16 báo "deposit"** | **100 %** | 100 % |
| Vết lớn nhất — phủ ngang cáp | 0,19 | 0,13 |
| — tương phản | 0,37 | 0,40 |
| — ΔL* | −20 | −30 |
| — **Δb*** | **−5 (ngả xanh)** | 0 |

Nhận định (V0, sơ bộ):
1. **Shadow** (hình): dải tối cắt ngang cả cáp, ranh giới mượt, vân sợi liên tục xuyên qua bóng, ngả xanh (bóng nắng), tối nhẹ hơn deposit.
2. ⚠️ **T2-S16 (QĐ 219) KHÔNG dùng được làm bộ dò deposit ở cấp ẢNH:** đo pixel v3 trên cả dải cáp ảnh nào cũng có vết tối rõ ≥ 0,014 sợi² (khe, mép, bóng) → báo deposit 100 % ảnh shadow. T2-S16 được xây để tách deposit ↔ mốc **trong box đã khoanh** (box RF / người) — không phải để tìm deposit trên cả ảnh. Ghi giới hạn này vào T2-S16.
3. **Ranh giới bóng sinh vết giả** ([hình](figs/andy1011/shadow_bao_nham.png)): nền theo sợi ±2,5 sợi trộn phần sáng + phần bóng → vết "tối rõ" nằm ngay mép bóng. Cần bước **phát hiện / chuẩn hoá bóng** trước khi đo vết: vùng tối phủ ≥ ~80 % bề rộng cáp, ranh giới mượt, vân liên tục, Δb* < 0 → gắn nhãn "bóng" (cảnh báo) và trừ nền theo vùng sáng / vùng bóng riêng.

![shadow sơ bộ — trái: phủ ngang ↔ diện tích; phải: màu](figs/andy1011/shadow_so_bo.png)

**Thử bước PHÁT HIỆN + CHUẨN HOÁ BÓNG** (Andy: "trong cùng image có shadow và defect thì có ngưỡng tách shadow ra … làm luôn") — [`bong.py`](bong.py) → `runs/ALN-EXP-065/bong/` + `figs/bong/`. Cách: bản đồ chiếu sáng = phân vị 80 % L* trong cửa sổ 2 sợi (trong mask) → vùng bóng = < 0,75 × chiếu sáng nắng, Δb* < 0, phủ ≥ 60 % bề rộng cáp theo hàng → chia ảnh cho bản đồ chiếu sáng (bóng giảm sáng theo tỉ lệ) → đo pixel v3 → bỏ vết chạm ranh giới bóng ±0,3 sợi. 10 ảnh inspection_14 (để dành → chẩn đoán): 5 ảnh Andy xếp CẢ deposit + shadow, 5 ảnh chỉ shadow.

| Ảnh (_14) | Phát hiện bóng · phủ · Δb* | Vết rõ TRƯỚC (chạm ranh giới) | Vết rõ SAU | Vết rõ SAU nằm trong bóng |
|---|---|---|---|---|
| f80353 (deposit + bóng) | có · 40 % · −11 | 57 (7) | 44 | 8 |
| f80356 | có · 40 % · −11 | 64 (9) | 52 | 4 |
| f80359 | có · 40 % · −11 | 46 (12) | 42 | 10 |
| f80362 | có · 40 % · −11 | 42 (14) | 32 | 11 |
| f80365 | có · 39 % · −11 | 35 (14) | 14 | 8 |
| f05084 (chỉ bóng) | có · 24 % · −13 | 34 (12) | **14** | 0 |
| f68753 | có · 46 % · −12 | 69 (9) | 56 | 1 |
| f84262 | **không** (Δb* +2) | 13 (0) | 12 | 0 |
| f07649 | có · 28 % · −14 | 19 (13) | **5** | 0 |
| f81606 | có · 40 % · −13 | 48 (19) | **21** | 3 |

Nhận định (V0, 10 ảnh, xem hình): (1) **bóng phát hiện đúng 9 / 9 ảnh có bóng**, Δb* bóng −11 … −14 (ngả xanh ổn định) — 1 ảnh không bóng không bị gắn nhầm · (2) **vết giả ở ranh giới bóng bị loại** (7–19 vết / ảnh); ảnh chỉ bóng giảm vết rõ 19 → 5, 34 → 14, 48 → 21 · (3) **deposit nằm TRONG bóng vẫn được bắt** sau chuẩn hoá (f80353: khối đen trong vùng bóng có khung; deposit ngoài nắng giữ nguyên) · (4) vết còn lại ở ảnh chỉ bóng là khe / mép (không do bóng) — việc tách lỗi vẫn cần quy tắc lớp trong box. Tham số (0,75 · 60 % · ±0,3 sợi · cửa sổ 2 sợi) do Claude đặt, chưa kiểm trên video khác.

![deposit + bóng f80353 — 1 gốc · 2 vùng bóng · 3 trước · 4 sau](figs/bong/val_anomaly_new_inspection_14_unspecified_f00080353_000815.png)
![chỉ bóng f07649](figs/bong/val_normal_new_inspection_14_unspecified_f00007649_000131.png)

### 8.12h Phiên 34 — Andy1011: deposit (ALN-235 / 238) + kiểm bóng (ALN-236) — chi tiết ở [báo cáo v0.4 §7.3–7.5](BAO_CAO_THU_NGHIEM.md)
- [`deposit_andy1011.py`](deposit_andy1011.py): 353 ảnh Deposit, chuẩn hoá bóng → vết tối rõ lớn nhất trúng deposit ~15 / 40 → **KHÔNG ĐẠT** (ảnh không vị trí). Hình [figs/deposit_andy1011/](figs/deposit_andy1011/).
- [`deposit_khoi.py`](deposit_khoi.py): gộp frame trùng 353 → 113 vết · gom khối trúng ~20 / 50 → CHƯA ĐẠT. Hình [figs/deposit_khoi/](figs/deposit_khoi/).
- [`kiem_bong.py`](kiem_bong.py): T1-15 bắt 369 / 389 ảnh Shadow (94,9 %), gắn 42 / 374 ảnh khác; có ô trùm mảng deposit → chưa khoá. Hình [figs/kiem_bong/](figs/kiem_bong/).
- Hướng tiếp: QĐ 222 / 223 → [ALN-EXP-067](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) (đo vết trong box chuyên gia).

![tấm kiểm 50 khối](figs/deposit_khoi/tam_kiem_50.png)

### 8.13 QĐ 215 — vị trí biên / giữa + ảnh Andy "vết dọc 2 biên"
Ước lượng dải nhanh **không dùng** ([`vi_tri_bien.py`](vi_tri_bien.py): vân sợi IoU 0,73 lan ra cỏ · cạnh dọc 0,80 có ảnh 0 so SAM 3 pilot) → chạy **Qwen3-VL 2B + SAM 3** ([`dai_cap_065.py`](dai_cap_065.py), cấu hình EXP-019, GPU máy, 0 USD): 72 ảnh, 0 cờ. Tấm kiểm: mép SAM đúng mép cáp. d = 2·min(pos, 1 − pos) (0 biên · 1 giữa).

| Lớp | n | d trung vị | % sát biên (d < 0,3) |
|---|---|---|---|
| abrasion | 47 | 0,54 | 13 % |
| scratch | 335 | 0,77 | 9 % |
| deposit | 29 | 0,55 | 3 % |
| **welded LV** | 36 | 0,57 | **39 %** |
AUC (abrasion sát biên hơn): vs scratch 0,64 · deposit 0,57 · welded 0,50. **Ảnh Andy** (`f00082426_000403`, [`anh_andy_2_bien.py`](anh_andy_2_bien.py), đo pixel v2 cả dải): 75 vết tối (50 sát biên) · 72 vết sáng (34 sát biên) — khớp nhận xét "dọc 2 biên", nhưng **sát mép còn lẫn viền bóng mặt trụ** (vùng đo = khung chữ nhật, chưa = mask) → ALN-223.

![tấm kiểm dải cáp](figs/tam_kiem_dai_cap.png)
![ảnh Andy — v2 cả dải](figs/pixel/ANDY_f00082426/v2_so_sanh.png)

![tấm kiểm deposit Hydro](figs/tam_kiem_deposit_hydro.png)
![tấm kiểm deposit LineVue](figs/tam_kiem_deposit_lv.png)

Giới hạn: khung 1 sợi; luật bỏ khe sợi tạm; ngưỡng tách vết −2,5 cố định; ánh sáng từng video khác nhau (đã chia theo độ nhám, chưa chuẩn hướng đèn).

## 9. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-09 | Andy phiên 32 — khảo sát nhiều mẫu cùng tình huống (C1–C6) từ chỗ Andy đã đánh số ở EXP-045; chờ duyệt |
| v0.2 DRAFT | 2026-11-09 | Andy chỉ nguồn C6 = hình weld LineVue (phồng dọc đường xiên sợi, khác welded Hydro chảy kim loại) → seed C6 = 30 box `welded strand` LineVue RPT-030 v3; thêm cặp C6 ↔ C4a và C6 LineVue ↔ welded Hydro (mô tả, không ngưỡng); chờ duyệt |
| v0.4 APPROVED | 2026-11-09 | Kết quả phiên 32 §8.0–8.13 (đo pixel v0 → v2 · nhóm Andy · gouge gộp QĐ 213 / 214 · đặc trưng scratch + so Hydro · deposit / welded / abrasion thước riêng · CA-041 đo lại · deposit S1 vs H-05 · z crush ↔ abrasion · vị trí biên SAM 3 · ảnh Andy) + [báo cáo giữa kỳ](BAO_CAO_THU_NGHIEM.md). Phần chính B1–B4 (DINOv2 ≥ 30 mẫu / tình huống) chưa chạy → ALN-224 |
| v0.3 APPROVED | 2026-11-09 | **QĐ 212** Andy duyệt v0.2 + định nghĩa abrasion → thêm đo abrasion cấp cụm + mức độ (diện tích × độ sáng); seed sáng nhẹ = 8 ô `abrasion_nhe` bảng F1 08/11; F147 = mẫu box lớn trùm cụm. F079 (07/11 ghi `welded_doc`) → **seed C4b abrasion** theo Andy phiên 32 "đây là ví dụ abrasion" · seed C4b nhẹ – nhiều đốm `vet_lech_giao_dung_vet.png` · thêm **C7 crush nặng trong vùng dày đặc** (`mix_chong_crush_scratch.png`) · thêm **C4c biên lão hoá** (Andy chỉ ví dụ F076 `bien_lao_hoa_may_trum_dai.png`) |
