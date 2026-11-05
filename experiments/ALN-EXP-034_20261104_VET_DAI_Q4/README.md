# ALN-EXP-034 — Vết dài trên Q4: bao nhiêu "kéo sửa" / "sót" do quy ước vẽ box dài · so 3 cách chấm / vẽ (ALN-173, P0)
ID: ALN-EXP-034 | Version: v1.1 | Status: DONE | Date: 2026-11-04
Truy vết: SRS-CS-006 · SRS-CS-010 · QĐ 130 (Đ2 vào kế hoạch) · [ALN-EXP-033](../ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/README.md) v1.1 §5.7 ý 3 / §5.8 Đ2 · [ALN-EXP-032](../ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) v1.0 (Q4: R tâm 0,82 vs R @ 0,5 0,17) · FID-000 v0.9 N1 / N3 · [ALN-FID-014](../../docs/features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) (quy ước vẽ — chưa có mục vết dài) · CA-024 (box xoay) | Bước pipeline: 8 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-034 -- python experiments/ALN-EXP-034_20261104_VET_DAI_Q4/vd.py` | Phần nặng: `runs/ALN-EXP-034/`
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-173** | Train gộp nguồn? **KHÔNG** (không train, không gọi API, không sinh dự đoán mới) | Chỉ số chính: **R box @ IoU 0,5** (FID-000 N1) — tách vết dài / vết ngắn
Stage: 0

<!-- Andy phiên 21 (04/11): "ok" (QĐ 130: Đ2 vào kế hoạch) → "làm tiếp kế hoạch". DRAFT — chỉ chạy sau khi Andy APPROVE chính README này (QĐ 109). -->

## 1. Mục đích
Trả lời một câu hẹp: **R @ IoU 0,5 thấp (Q4 0,17) là do máy tìm sai chỗ, hay do quy ước vẽ vết dài?**

- Bằng chứng gợi ý (V1, định tính): EXP-033 Hình 3 / 4 — gold E3-01 là **một box dài trùm cả sợi**, máy vẽ 3–4 box nối nhau, mỗi box tâm trong vết nhưng IoU < 0,5 → tính "kéo sửa", vết tính "sót".
- Số đã có (V0, EXP-032): Q4 **R tâm 0,82** nhưng **R @ 0,5 0,17**.
- Q4 (V0, đọc `runs/ALN-135/cvat/q4.json` lúc soạn README — chỉ hình dạng box, không chấm): **55 vết · 30 vết dài** (cạnh dài / cạnh ngắn > 4: long scratch 16 · crushed 14) · tỉ lệ cạnh trung vị 4,9 · 12 vết vẽ box xoay.

Kết quả dùng để **Andy chốt quy ước vẽ vết dài** (FID-014) và **cách chấm vết dài** (FID-000) trước EXP-029 / 030 và trước khi dùng R @ 0,5 làm cổng tiếp. EXP-034 **không** tự đặt quy ước.

## 2. Đầu vào (khoá, không đổi)
- Nhãn Q4 (Andy vẽ mù, QĐ 126): `runs/ALN-135/cvat/q4_khoa_20261104.json` sha `a5a13fa8b81c5793421baf7d7affa34a3ac917eeec8819f7d6b93aeee26cde1e` (= `Q4_NHAN_SHA` ở `tp.py` EXP-032; số hình dạng ở §1 đọc từ bản kéo `q4.json` cùng nội dung); 30 ảnh · 55 vết.
- Danh sách Q4: `runs/ALN-EXP-032/lo_quyet_dinh.json` (sha khoá `lo_quyet_dinh.sha256`).
- Dự đoán đã lưu EXP-032: RF-DETR `runs/ALN-EXP-032/q4/preds/p23_hydro1_s{0,1,2}.json` · GPT v2.3 `runs/ALN-EXP-032/q4/goi_q4_v23_3luot.jsonl` (lượt 0) · dải cáp `runs/ALN-EXP-032/q4/dai_cap/`.
- Cấu hình nháp: **U2 gốc** (EXP-027 điểm làm việc) và **cấu hình khoá QĐ 125** (top 7 · mask k = 8) — như EXP-032 bước 4, không chọn lại.
- Thước: `src/autoline/score.py` FID-000 v0.9 (`so_chinh_nhap` · `fp_ba_loai`).
- **Gold E3: không đọc** (sổ E3 đã 6 lần — EXP-033 Đ6).

## 3. Cách làm
**3.1 Phân nhóm vết (khoá trước):** vết **dài** = cạnh dài / cạnh ngắn của bbox gold > **4** (ngưỡng phụ 3 báo kèm, không chọn sau); còn lại **ngắn**. Box xoay: tỉ lệ tính trên OBB (cạnh thật), không trên AABB.

**3.2 Đo theo thước hiện hành (C1 — một box dài = một vết):** với từng nguồn (GPT · Hydro 1 · U2 · cấu hình khoá) × seed:
- R @ 0,5 · R tâm **tách dài / ngắn**.
- Box máy loại `fp_keo` (N3): **% có tâm trong vết dài** — số chính của câu hỏi.
- Vết dài bị "sót @ 0,5" nhưng **phủ dọc** bởi box máy (hợp các box máy có tâm trong vết phủ ≥ 50 % chiều dài vết) — đếm riêng.

**3.3 So 2 cách khác — CHỈ mô phỏng trên số, không vẽ lại nhãn:**
| Cách | Nội dung | Đo |
|---|---|---|
| **C2 — chấm theo độ phủ cho vết dài** | Vết dài tính "tìm thấy" khi các box máy tâm trong vết phủ ≥ 50 % chiều dài **và** mỗi box có IoMin ≥ 0,5 với vết; vết ngắn giữ IoU 0,5 | R / P theo C2; số box "kéo sửa" chuyển thành "đúng" |
| **C3 — cắt vết dài thành đoạn** | Mô phỏng quy ước vẽ "mỗi đoạn ≤ 3 × cạnh ngắn": cắt box gold dài thành đoạn đều theo trục dài (OBB), chấm IoU 0,5 1–1 với đoạn | R / P theo đoạn; số đoạn / vết |
C2 = đổi **thước** (FID-000), người vẫn vẽ như cũ. C3 = đổi **quy ước vẽ** (FID-014), công vẽ của người tăng (nhiều box hơn). Cả hai đều chỉ là **mô phỏng** — không phải Andy vẽ lại.

**3.4 Hình:** ảnh thật Q4 với vết dài + box máy (C1 / C2 / C3) · biểu đồ R theo dài / ngắn × 3 cách.

## 4. Kết quả (chạy 2026-11-04, `run_exp` COMPLETED — `runs/ALN-EXP-034/run-20261105t002826z-67a0d5/` · [ket_qua.json](ket_qua.json))
0 USD, CPU. 2 lượt trước FAILED chỉ vì lỗi ghi JSON kiểu numpy (`int64`), chưa ghi kết quả nào → sửa ép kiểu, chạy lượt con (`--parent-run-id`). Không đọc gold E3; đọc nhãn Q4 ghi sổ `runs/ALN-EXP-034/so_doc_q4.jsonl`.

**Đính chính §1:** tính trên **cạnh box xoay (OBB)** đúng luật §3.1 thì Q4 có **40 / 55 vết dài** (tỉ lệ > 4; > 3: 44), tỉ lệ cạnh trung vị **8,0**. Số "30 vết dài · trung vị 4,9" ở §1 là tính trên AABB lúc soạn README — sai luật, không dùng.

![Kết quả](figs/f1_ket_qua.png)
*(a) recall theo nguồn: R @ 0,5 vết dài / ngắn · ghép tâm vết dài · C2 (chấm theo độ phủ) · C3 (cắt đoạn). (b) P theo 3 cách chấm + tỉ lệ box "kéo sửa" nằm trên vết dài. Trung bình seed (Hydro 1 / U2 / khoá: 3 seed; GPT 1 lượt).*

![Ảnh thật](figs/f2_anh_that.jpg)
*3 ảnh Q4 nhiều vết dài nhất. Xanh lá = vết Andy vẽ · tím = box U2 (seed 0) tâm nằm trong vết · đỏ = ngoài vết. Q10: mỗi vết dài là một box gold dài, máy vẽ 2–3 box ngắn, hẹp nằm trong.*

### 4.1. Số chính (40 vết dài · 15 vết ngắn)
| Nguồn | R @ 0,5 dài | R @ 0,5 ngắn | Ghép tâm dài / ngắn | Box "kéo sửa" trên vết dài | Vết dài sót @ 0,5 nhưng phủ ≥ 50 % |
|---|---|---|---|---|---|
| GPT v2.3 | 0,10 | 0,07 | 0,55 / 0,47 | **83 %** (59 box) | 11 / 36 |
| Hydro 1 | 0,23 | 0,38 | 0,71 / 0,82 | **78 %** (69) | 16 / 31 |
| **U2** | **0,13** | **0,27** | 0,81 / 0,84 | **82 %** (88) | **19 / 35** |
| Cấu hình khoá QĐ 125 | 0,13 | 0,27 | 0,78 / 0,78 | **83 %** (77) | 16 / 35 |

### 4.2. Ba cách chấm (toàn 55 vết)
| Nguồn | C1 hiện hành R / P @ 0,5 | **C2 vết dài theo độ phủ** R / P | C3 cắt đoạn R (đoạn) / P |
|---|---|---|---|
| GPT v2.3 | 0,09 / 0,05 | 0,29 / 0,37 | 0,02 / 0,04 |
| Hydro 1 | 0,27 / 0,09 | **0,54 / 0,40** | 0,06 / 0,07 |
| **U2** | 0,17 / 0,05 | **0,50 / 0,37** | 0,05 / 0,05 |
| Cấu hình khoá | 0,16 / 0,06 | 0,44 / 0,40 | 0,04 / 0,05 |
C3 thêm **133 box gold** (40 vết dài → 173 đoạn) — công vẽ của người tăng ~3,4 × số box vết dài.

### 4.3. Đọc theo tiêu chí khoá trước (§5)
- Điều kiện 1 — ≥ 50 % box "kéo sửa" nằm trên vết dài: **ĐẠT** ở cả 4 nguồn (78–83 %).
- Điều kiện 2 — R @ 0,5 vết ngắn cao hơn vết dài ≥ 0,2: **KHÔNG ĐẠT** (U2 chênh 0,13 · Hydro 1 0,15 · khoá 0,14 · GPT ngược −0,03).
- → Theo luật §5: **quy ước vết dài KHÔNG phải nguyên nhân chính duy nhất** của R @ 0,5 thấp. Vết ngắn cũng chỉ R @ 0,5 0,27 (U2) dù ghép tâm 0,84 → box máy **lệch hình cả trên vết ngắn** (thường hẹp hơn / dài ngắn khác gold — Hình 2).

### 4.4. Bổ sung (Andy sau v1.0): quy ước vẽ box của chuyên gia Hydro so với Andy
Andy: *"xem lại quy ước của chuyên gia hydro thế nào. andy thường cố gắng vẽ bounding vừa ôm defect. nằm nghiêng thì vẽ nghiêng. còn nếu vết bị ngắt thì box ngắt theo. … có lúc vẽ trùm hết thành big box, thay vì đúng là 2 hay 3 boxes, hoặc có khi box xiên nằm dưới box vuông"*. Script [ve_hydro_quy_uoc.py](ve_hydro_quy_uoc.py) — chỉ đọc nhãn (Hydro 3 cáp + pilot T11 · E2 · Q4 · L01), **không đọc gold E3**, không chấm.
- **Bài báo Hydro không có luật chữ** về vết dài / vết đứt / box xoay (ALN-REF-007: chỉ "≥ 4 chuyên gia, 5 vòng đồng thuận", và tự nhận *"bounding boxes lack precision"*). → quy ước chỉ suy ra từ **nhãn thật** (V0 dưới).

| | Hydro (IREQ, 3.864 box) | Andy pilot T11 | Andy E2 | Andy Q4 | Andy L01 (sửa nháp) |
|---|---|---|---|---|---|
| Box xoay (góc lệch > 5°) | **long scratch 6 %** · các lớp khác 0–3 % · góc lệch trung vị 1,4° | 23 % (trung vị 15,5°) | 48 % (21,7°) | 22 % (12,1°) | 0 % (nháp máy thẳng) |
| Tỉ lệ cạnh long scratch (trung vị) | 9,1 | 6,6 | 24,8 (5 box) | 10,1 | 6,9 |
| Cùng lớp, 1 vết, > 1 box trong 1 khung | long scratch 2 % · broken 6 % · khác ≤ 2 % | — (không có mã vết) | — | — | — |
| Box lồng box (IoMin ≥ 0,8) | 71 cặp / 2.639 ảnh — 62 cùng vết (thường **khác lớp** trên cùng vết, vd welded + broken) | 1 (box xoay lồng box thẳng) | 0 | 1 | 0 |

![Hydro](figs/f3_hydro_quy_uoc.jpg)
*Ảnh Hydro thật (cáp nằm ngang; dải xanh là dải che băng đánh dấu). A: long scratch — **một box lớn trùm cả vùng vết**, kể cả khi vết gồm nhiều đoạn rời trên nhiều sợi (ảnh 2); xoay chỉ khi vết chạy xiên rõ (ảnh 3–4). B: broken strand — **nhiều box rời** cho các phần của một vết. C: box lồng box cùng mã vết.*

**Đọc (V1 từ số + ảnh):**
1. **Long scratch — Hydro vẽ "1 vùng = 1 box"**, gom các đoạn xước gần nhau thành một box dài (2 % mới tách). Andy mô tả "vết ngắt thì box ngắt theo" → **khác Hydro**. Đây có thể là một nguồn lệch giữa Andy và model học Hydro.
2. **Box xoay — Hydro gần như không xoay** (94 % long scratch lệch ≤ 5°); Andy xoay 22–48 % box. Model / máy hiện ra box thẳng → box xoay của Andy hạ IoU với box máy (thước dùng AABB bao box xoay → box thẳng của máy phải to hơn mới đạt 0,5).
3. **Box lồng box** ở Hydro là để **gán 2 lớp** cho 2 phần một vết, không phải vẽ trùng. Ca Andy kể ("box xiên nằm dưới box vuông" cùng 1 vết) **hiếm** trong dữ liệu đã khoá (1 cặp pilot · 1 cặp Q4) nhưng là **trùng**, nên tránh.
4. Hydro cáp **nằm ngang**, LineVue cáp **đứng** — góc so với trục ảnh khác nhau; so "xoay" ở đây là so thói quen, không so góc tuyệt đối.

**Đề xuất quy ước LineVue (cho FID-014, Andy quyết — chưa phải QĐ):**
- (Q1) **Long scratch / crushed kéo dài: 1 box cho 1 vùng vết liền mạch**; các đoạn xước cách nhau **≤ 1 bề rộng sợi** gộp chung 1 box (như Hydro); cách xa hơn → box riêng.
- (Q2) **Box xoay chỉ khi vết xiên rõ so với sợi** (box thẳng sẽ chứa > ~2 lần diện tích vết); không thì box thẳng — gần Hydro, khớp kiểu box máy ra.
- (Q3) **Không vẽ 2 box cho cùng 1 vết cùng lớp** (không lồng, không xiên-dưới-vuông). Hai lớp trên cùng vết → 2 box, mỗi box một lớp (như Hydro).
- (Q4) Vết nhiều phần rời của lớp sợi (broken / welded) → mỗi phần 1 box (như Hydro).
- Hệ quả đo: Q4 / E3 đã vẽ theo thói quen cũ → nếu đổi quy ước, **không vẽ lại gold cũ**; ghi phiên bản quy ước vào bộ nhãn mới; C2 (độ phủ) giữ làm số chẩn đoán để so được cũ – mới.

## 5. Tiêu chí đọc (khoá trước khi chạy — không phải ngưỡng đạt / không đạt)
- Nếu **≥ 50 %** box `fp_keo` có tâm trong vết dài **và** R @ 0,5 vết ngắn cao hơn rõ vết dài (chênh ≥ 0,2) → quy ước vết dài là **nguyên nhân chính** của R @ 0,5 thấp → đề xuất Andy chọn C2 hoặc C3.
- Nếu không → R @ 0,5 thấp chủ yếu do máy → không đổi quy ước; ưu tiên ALN-174 (luật gộp).
- Báo cả seed; không chọn nguồn / seed / ngưỡng sau khi xem.
- **Kết luận (sau khi chạy, §4.3):** điều kiện 1 **ĐẠT** (78–83 %) · điều kiện 2 **KHÔNG ĐẠT** (chênh 0,13–0,15; GPT ngược) → kết quả **KHÔNG ĐẠT** tiêu chí "quy ước vết dài là nguyên nhân chính" → không đổi quy ước vẽ; ưu tiên ALN-174 (thêm nối box vụn dọc vết).

## 6. Đánh giá
1. **Kết luận theo tiêu chí khoá trước:** không đổi quy ước chỉ vì vết dài — R @ 0,5 thấp đến từ **hai nguồn cùng lúc**: (a) vết dài bị máy chia nhỏ (82 % box kéo sửa của U2 nằm trên vết dài; 19 / 35 vết dài "sót" thật ra đã được phủ ≥ 50 %); (b) box máy lệch hình cả trên vết ngắn (R @ 0,5 0,27 vs ghép tâm 0,84).
2. **C3 (vẽ cắt đoạn) loại:** R tụt còn 0,05 và người phải vẽ thêm 133 box — máy hiện **không** vẽ theo đoạn đều; đổi cách vẽ không giúp, còn tăng công.
3. **C2 (chấm vết dài theo độ phủ)** đưa U2 từ R 0,17 / P 0,05 lên **0,50 / 0,37** — nhưng đây là **đổi thước**, không làm máy tốt hơn. Câu đúng cho dự án (QĐ 119: công người) là: box "phủ đúng vết dài nhưng chia nhỏ" có tốn công người sửa không? → đo bằng thao tác thật (Stage 1 / EXP-031), không chọn thước cho đẹp số.
4. **Đề xuất (Andy quyết, không phải QĐ):**
   - (a) **Giữ quy ước vẽ hiện tại** (1 box / vết, box xoay theo vết) — không chọn C3.
   - (b) **FID-000: thêm C2 làm số chẩn đoán bắt buộc** cạnh R @ 0,5 (không thay số chính, QĐ 94) — báo tách vết dài / ngắn.
   - (c) **ALN-174 (luật gộp) thêm bước "nối box vụn dọc theo vết"**: gộp các box máy cùng trục, chồng / sát nhau thành 1 box dài trước khi đưa người — nhắm thẳng vào 82 % box kéo sửa; đo trên Q4.
   - (d) Lệch hình trên vết ngắn: xem ở EXP-030 (SAM 3 → OBB khít hơn box thẳng).
5. **Bài học:** con số "30 vết dài" viết ở §1 lúc soạn README tính trên AABB, trái chính luật §3.1 (OBB) → đính chính ở §4; từ nay số mô tả trong README cũng chạy đúng hàm của luật trước khi ghi.

## 7. Giới hạn
### Giới hạn gold E3
EXP-034 **không đọc gold E3**. Thước ở đây là Q4 (Andy vẽ mù, 30 ảnh) — cùng lượt quay với pilot / E3, khác cụm khung → nhãn `CUNG_VIDEO_KHAC_KHUNG`; không phải kiểm định độc lập theo video.

### Giới hạn khác
- Q4 30 ảnh → xu hướng, không phải số tổng quát.
- C2 / C3 là mô phỏng trên số; C3 cắt đều không giống hệt người vẽ thật. Công vẽ thêm của C3 chỉ ước lượng (số đoạn), không đo giờ.
- Q4 do Andy vẽ — đọc Q4 ở đây **ghi sổ** `runs/ALN-EXP-034/so_doc_q4.jsonl` (Q4 đang được đề xuất làm thước — EXP-029 / 030 §9).

## 8. Câu hỏi cho Andy
1. **Duyệt README v0.1 để chạy** (0 USD, CPU ~1 phút, không đọc gold E3)? — khuyến nghị: **duyệt**.
2. Ngưỡng "vết dài" = tỉ lệ cạnh > **4** (phụ 3)? — khuyến nghị: **giữ 4** (trung vị Q4 4,9 → chia gần đôi).
3. C3 cắt đoạn ≤ **3 × cạnh ngắn**? — khuyến nghị: **giữ 3**.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 DONE | 2026-11-04 | Andy "xem lại quy ước của chuyên gia hydro…" → §4.4: số đo quy ước box Hydro vs Andy (xoay · tỉ lệ cạnh · nhiều box / vết · lồng box) + hình `f3_hydro_quy_uoc.jpg` (`ve_hydro_quy_uoc.py`, chỉ đọc nhãn, không gold E3) + đề xuất quy ước Q1–Q4 cho FID-014 (chờ Andy) |
| v1.0 DONE | 2026-11-04 | Chạy (QĐ 132): §4 kết quả + 2 hình (`make_fig.py`) · đính chính §1 (40 / 55 vết dài trên OBB, không phải 30) · §6 đánh giá: điều kiện 1 ĐẠT, điều kiện 2 KHÔNG → quy ước vết dài không phải nguyên nhân chính duy nhất; C3 loại; đề xuất (a)–(d) |
| v0.1 DRAFT → **APPROVED** | 2026-11-04 | Bản đầu (QĐ 130 · ALN-173 · Andy "làm tiếp kế hoạch", phiên 21) → **QĐ 132** (Andy chọn "Duyệt, chạy" — ngưỡng 4, đoạn 3 × cạnh ngắn). [Nguồn](../../docs/records/source/20261104_andy_aln_qd132_exp034_duplicate_l01_train.md) |
