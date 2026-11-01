# ALN-EXP-016 — Đo HYDRO_DATA trên box chuyên gia Hydro: cỡ vết theo bề rộng sợi · cặp lớp đi cùng nhau · tách mức S1
ID: ALN-EXP-016 | Version: v1.0 | Status: DONE | Date: 2026-11-01
Truy vết: SRS-DATA-001, SRS-DATA-002, SRS-CS-001
Owner: Andy Phan | Author: Claude AutoLine | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-016 -- python experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/do.py --config experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/config.yaml`
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train, không model) | Chỉ số chính theo E10: **không áp dụng** — đo mô tả nhãn chuyên gia, không chấm dự đoán
Backlog: **ALN-126** bước 2 · **Khoá (QĐ 70, sha256):** `do.py` `c554c133ceed8de7…` · `config.yaml` `75cddcae3f06660e…` (đủ trong [nguồn QĐ 70](../../docs/records/source/20261101_andy_aln_qd70_duyet_exp016_v10.md)); `do.py` ghi sha vào `hydro_data.json` · Căn cứ: [QĐ 63](../../docs/records/source/20261101_andy_aln_qd63_chuan_lop_co_bang_chung.md) · [ALN-REF-014](../../docs/records/references/ALN-REF-014_20261101_HUONG_DAN_CHUAN_LOP_CO_BANG_CHUNG.md) §3 bước 2 · [ALN-CONS-030](../../docs/records/consultations/ALN-CONS-030_20261101_CONSULTATION_REPORT_GPT_FID007_CHUAN_LOP.md) P0.2 · FID-007 v1.4 · FID-014 v1.2 §3.1b · Andy #417 đồng ý tạo EXP-016 + RPT-009

## 1. Mục tiêu
Đo lại **trong kho AutoLine** các mẫu trên **3.864 box chuyên gia Hydro** để thành nguồn `HYDRO_DATA` (số REF-011 / LVL-DEC-001 đo ở LVL, V2 — chưa dùng làm luật). Trả lời 4 câu, làm đầu vào cho bảng phân tích khoảng trống 7 lớp × 21 cặp × mức S1 (ALN-RPT-009):
- **M1** — bề rộng một sợi theo cáp (đơn vị đo mọi cỡ vết).
- **M2** — cỡ vết theo lớp × mức: dài dọc cáp, cao ngang cáp (đơn vị sợi), theo **nhóm vết**.
- **M3** — cặp lớp đi cùng nhau: 21 cặp, số nhóm vết có cả hai lớp; box hai lớp chồng nhau thế nào.
- **M4** — mức S1 đo được: với lớp có ngưỡng theo cỡ (bent, crushed, deposit theo 1 sợi; long scratch theo 1/3 sợi), mức chuyên gia gán có khớp phía ngưỡng không.
**Không làm:** đặt luật · gọi tên · chọn ngưỡng mới · sửa S1 · đo trên LineVue.
**M4 diễn giải (v0.2, CONS-031):** là **mức tương ứng** giữa kích thước đo được và mức S1 chuyên gia gán — **không** dùng để kết luận chuyên gia gán sai (ảnh 2D, góc nhìn, sợi tham chiếu đều gây lệch).

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
| Tiêu chí (chất lượng phép đo — không phải "lớp tốt / xấu") | Ngưỡng | Đơn vị đếm |
|---|---|---|
| Q1 M1 ổn định: **tỉ lệ sợi / bề ngang cáp** (v0.4) mỗi cáp đo trên ≥ 40 khung, hệ số biến thiên | CV ≤ 5 % | khung, theo cáp |
| Q2 M1 khớp kiểm tay: 3 khung / cáp **đọc thước** hàng các rãnh trong dải giữa → bề rộng sợi (v0.4) | lệch ≤ 10 % so với số máy của khung đó | khung |
| Q3 M2–M4 tính theo **nhóm vết** (trung vị các box của nhóm), không theo khung | 100 % ô | nhóm vết |
| Q4 Ô < 10 nhóm vết độc lập | ghi **"chưa đủ bằng chứng"**, không kết luận | ô lớp × mức / cặp |
| Q5 Tái lập: chạy 2 lần cùng config, seed | kết quả trùng từng byte (JSON) | lượt |
**Kết luận:** **ĐẠT** = Q1–Q5 đạt → số M2–M4 dùng được làm `HYDRO_DATA` (vẫn phải qua bài kiểm mù trước khi thành luật — QĐ 63) · **KHÔNG ĐẠT** = Q1 hoặc Q2 trượt (không có đơn vị sợi tin được) → M2, M4 không dùng; M3 (không cần đơn vị) vẫn báo · **INCONCLUSIVE** = Q5 trượt.

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | **nhóm vết** (`source_group_id`, FID-005); box mọi cỡ, không bỏ vết nhỏ |
| Cách ghép: tâm 1–1 + chỉ số E10 (BH-M2) | không áp dụng — không có dự đoán để ghép; M3 chồng box dùng IoU chỉ để **tả**, không quyết định |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | không quyết định gì bằng IoU (FID-007 B3: IoU chỉ tả hình học) |
| Nguồn gốc thước (BH-M4) | box + lớp + mức = chuyên gia Hydro (`cable_{1,2,3}.json`); bề rộng sợi đo từ ảnh, không do ứng viên sinh |
| Luật kết luận 3 trạng thái + KTC (BH-M5) | như trên; M2 báo trung vị + IQR theo nhóm; M4 báo tỉ lệ + KTC 95 % Wilson theo nhóm |
| Chọn cấu hình trên tập nào; đọc mấy lần (BH-M7 / M8) | không chọn cấu hình; Hydro không có holdout (QĐ 25) — **báo thêm theo từng fold** (tệp chia khoá FID-001) để ALN-126 bước 5 / N1 dùng số **phía train của fold** khi đặt luật (tránh luật đặt trên chính dữ liệu chấm) |
| Giao nhau train ↔ kiểm (BH-D3 / M9) | không train; trang ca khó + bài kiểm mù (RPT-009) chọn nhóm vết **tách nhau** — EXP này ghi danh sách nhóm theo fold để chọn |
| GPU dài / thử khô (BH-P3) | CPU, không model; thử khô `--limit-frames 40` trước, ghi `runs/ALN-EXP-016/dry/` |
| Số trích từ EXP khác (BH-R8, AIMS E14) | so với LVL-DEC-001 (V2, LVL 2026-10-23) chỉ để **đối chiếu**, ghi rõ nguồn; không dùng số LVL làm kết quả |

### 2.1 Chống hậu nghiệm hoá (HARKing) + khoá diễn giải (v0.3 — QĐ 67, ALN-CONS-031)
**EXP-016 là đo mô tả, không phải thí nghiệm xác nhận định nghĩa lớp, thuộc tính nhận diện, ngưỡng phân loại hay luật phân biệt 7 lớp.**
- **Nhãn trạng thái kết quả:** `PRE_REGISTERED` (M1–M4 + Q1–Q5 khoá ở README này) · `EXPLORATORY` (mẫu hình / ngưỡng / cặp đáng chú ý thấy **sau** khi xem số — ghi kèm câu hỏi phát sinh) · `INSUFFICIENT_EVIDENCE` (< 10 nhóm vết — **không** đọc thành "không khác biệt") · `NOT_TESTED` (ngoài phạm vi).
- **Khoá trước lượt chính thức** (hash vào RUN_INFO qua `run_exp.py`): `do.py`, `config.yaml`, seed · danh sách khung M1 + 3 khung kiểm tay / cáp · luật chọn đỉnh + mã khung không đo được · công thức M2–M4 theo `source_group_id`, mẫu số, xử lý thiếu · danh sách 7 lớp, 21 cặp, ô lớp × mức · Q1–Q5 + luật kết luận. Sửa sau khi xem kết quả = phiên bản mới + **lượt mới**, ghi lý do; không âm thầm đổi cấu hình.
- **Khoá diễn giải:** không tự biến trung vị / phân vị / khoảng / tương quan thành ngưỡng phân loại · không coi phân bố khác nhau là dấu hiệu phân biệt lớp · không chọn riêng cặp "đẹp" làm kết luận chính · số tổng 5 fold **chỉ để mô tả**.
- **Fold:** luật **máy** dùng số phía train của fold k để chấm fold k; luật **người** (Andy) dùng **một lần chia** — ca khó từ 4 fold, bài kiểm mù từ fold còn lại, bỏ nhóm vết Andy đã xem ở REF-011 (QĐ 67). Không xem fold kiểm để chọn thuộc tính / cặp / ngưỡng / prompt / anchor.
- **Sổ đếm lượt nhìn:** lượt chạy ghi `python scripts/so_nhin.py ghi --exp ALN-EXP-016 --fold 1,2,3,4,5 --muc-dich mo_ta --config-sha <sha config>`; §4 ghi "đã nhìn N lần" mỗi fold.
- **EXP-016 không phê duyệt luật nào.** Mỗi luật hình thành từ kết quả = giả thuyết riêng ở ALN-RPT-009 (cặp lớp · thuộc tính + nguồn · luật + điều kiện uncertain · nhóm vết tạo giả thuyết · nhóm vết kiểm · PASS / FAIL / INCONCLUSIVE chốt trước bài kiểm mù). Qua kiểm → `AUTOLINE_OPERATIONAL`; **không** gọi là định nghĩa Hydro chính thức.

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
- Dữ liệu: **ALN-DS-002** Hydro CableInspect-AD (`data/raw/cableinspect_ad`, chỉ đọc; manifest sha256) + mask thân cáp ALN-036 (`data/derived/cableinspect_ad_nen_v1_xam128`, `M_CORE`) + tệp chia khoá `projects/autoline/split/`.
- **M1 (khoá v0.2 — CONS-031 P0; cụ thể hoá v0.4 sau thử khô):** trong **dải giữa** `M_CORE` (50 % bề ngang cáp quanh đường tâm — giảm nén do cong trụ), lọc thông cao (trừ mờ Gauss σ = chu_ky_max / 2, bỏ bóng sáng tối) + cửa sổ Blackman ngang dải → phổ 2D → đỉnh = chu kỳ rãnh theo phương **vuông góc sợi** = bề rộng một sợi (px) + góc sợi. **M1 cáp = trung vị tỉ lệ sợi / bề ngang cáp của khung** (`w_px ÷ rong_tv`; không đổi khi camera phóng to); px chỉ báo kèm. Báo thêm M1 chỉ trên khung `CONFIRMED_CLEAN` — nhãn **`EXPLORATORY`**, không vào Q1 — để xem khung có vết có làm lệch số không (Andy #439).
  - **Khung M1:** 120 khung / cáp chọn bằng seed 20261101 (`random.Random("20261101:<cáp>")`), danh sách ghi trong `config.yaml`; `do.py` sinh lại và **dừng nếu config lệch**.
  - **(1) Chọn đỉnh:** chỉ nhận chu kỳ trong khoảng `[rong_tv ÷ 12, rong_tv ÷ 6]` px — `rong_tv` = bề ngang cáp **của chính khung** (v0.4); lấy đỉnh cao nhất trong khoảng; đỉnh thứ hai (cực đại cục bộ ngoài thuỳ chính) ≥ 0,8 × đỉnh nhất **và** tỉ lệ chu kỳ không gần (± 10 %) 1, 2, 3, ½, ⅓ → **khung không đo được** (`hai_dinh`).
  - **(2) Khung không đo được** (mã lý do, lưu): `M_CORE` < 90 % bề rộng ảnh (`cap_ngan`) · độ nét Laplacian < ngưỡng config (`mo`) · bề rộng cáp lệch > 15 % trung vị video (`phinh`) · không có đỉnh trong khoảng (`khong_dinh` = đỉnh cao nhất nằm trên biên khoảng, tức không phải cực đại cục bộ, **hoặc** đỉnh ÷ trung vị phổ trong khoảng < 6; nhiễu thuần ~4) · `hai_dinh`. Thứ tự gán mã: `cap_ngan` > `phinh` > `mo` > mã phổ. `mo` (v0.4): phương sai Laplacian trong dải giữa < 0,5 × trung vị các khung M1 cùng video.
  - **(3) Không ép:** khung không đo được **không** lấy số; tỉ lệ khung không đo được báo theo cáp; > 30 % / cáp → cáp đó M1 KHÔNG ĐẠT.
  - **(4) Kiểm tay Q2:** 3 khung / cáp = **3 khung đo được đầu tiên theo thứ tự danh sách khung M1** trong `config.yaml` (thứ tự do seed, khoá trước chạy) + 5 khung dự phòng kế tiếp. **Vạch thước rơi vào vết lỗi** → người đọc ghi `"khong_doc_duoc"` → lấy khung dự phòng kế tiếp theo thứ tự; số khung bỏ qua được đếm và báo; khung **đọc được mà lệch không được bỏ**. **Đọc mù:** `kiem_tay_q2_mau.json` và hình **không có số máy**; người đọc điền hết `y_ranh` rồi mới chạy `--q2` (lấy số máy từ `m1_khung.csv`; còn ô trống → dừng). (Andy #439) `do.py` vẽ `figs/q2_<khung>.png`: cột giữa ảnh ± 60 px, phóng × 3, vạch thước 10 px, 2 vạch xanh = biên dải giữa. Người đọc ghi hàng các rãnh trên vạch thước trong dải giữa vào `kiem_tay_q2_mau.json` (`y_ranh`) → `w_tay = (y_cuối − y_đầu) ÷ (số rãnh − 1) × cos(góc sợi máy)` → `python do.py --q2 …` tính lệch (v0.4: thay "đếm số sợi ngang cáp" vì đổi số sợi ra bề rộng cần giả định hình trụ + nửa chu vi; góc sợi 11–16° nên cos chỉ ảnh hưởng ≤ 4 %).
  - **(5)** M1 trượt Q1 hoặc Q2 → M2, M4 không dùng theo đơn vị sợi; chỉ giữ M3 (§2 Kết luận).
- **M2:** mỗi box (xywh + `rotation` quanh tâm) → dài theo trục cáp, cao ngang cáp (hướng cáp = đường tâm `M_CORE` khớp bậc 1) ÷ **sợi px của khung box = tỉ lệ M1 cáp × `rong_tv` khung đó** (v0.4); trung vị theo (nhóm vết, lớp, mức). Cáp trượt Q1 → nhóm của cáp đó không vào M2 / M4 (vẫn vào M3).
- **M3:** ma trận 7 × 7: số nhóm vết có cả hai lớp; trong cùng khung, IoU box khác lớp cùng nhóm (tả).
- **M4:** so cỡ đo được với ngưỡng S1 theo mức chuyên gia gán — **chiều khoá trước (v0.4):** bent / crushed / deposit ("… smaller than the width of a strand") so **max(dài, cao)** với 1 sợi; long scratch ("Scratch width …") so **min(dài, cao)** với ⅓ sợi; light ↔ nhỏ hơn, important ↔ lớn hơn; tỉ lệ khớp + KTC 95 % Wilson theo nhóm vết. Box là khung bao nên **lớn hơn vết** → M4 lệch về phía "lớn hơn" — chỉ tả, không suy chuyên gia sai. spaced (thấy lớp dưới), broken, welded là ngưỡng **định tính** → `NOT_TESTED`.
- `config.yaml`: seed 20261101, số khung M1 mỗi cáp, khung kiểm tay. Không model, không GPU.
- Đầu ra: `results/hydro_data.json` (M1–M4 + theo phạm vi `tat_ca` · `fold_k` · `train_k`) · `results/m1_khung.csv` · `results/bang_lop_muc.csv` · `results/ma_tran_cap.csv` · `results/kiem_tay_q2_mau.json` · `figs/` · `RUN_INFO`.
- Test: `tests/test_exp016.py` (41 test, viết trước code — 5 điểm khoá M1, hình học box, nhóm vết, M3, M4, Wilson, JSON tất định).
- Q5: chạy chính thức 2 lượt (`run_exp.py`, lượt 2 `--parent-run-id`) → `python do.py --so-sanh <lượt 1>/hydro_data.json <lượt 2>/hydro_data.json`.

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
### 4.0 Thử khô (2026-11-01, phiên 10 — trước khoá, `runs/ALN-EXP-016/dry/`, ngoài git)
`python do.py --config config.yaml --out runs/ALN-EXP-016/dry --limit-frames 40 --kho` — 40 khung M1 đầu / cáp. Chế độ `--kho` **không tính số M2–M4** (chỉ đếm cấu trúc) → chưa ai nhìn số M2–M4 (QĐ 67). Mục đích: kiểm code chạy + phép đo M1.
- **Lượt 1 (code v0.3):** chạy 85 s. Đỉnh rất nổi (đỉnh ÷ trung vị ≥ 53; đỉnh 2 ≤ 0,25 × đỉnh 1). 2 vấn đề: (a) khung có w ≈ 43 px đều là khung cáp **rộng hơn** (rong 327–334 px so với ~295) — camera gần hơn → bề rộng sợi px đổi theo phóng to; (b) 1 khung `khong_dinh` dù đỉnh nổi × 102 do khoảng chu kỳ lấy theo trung vị video (291 px) trong khi khung đó rộng 334 px → đỉnh 48,3 px rơi ra ngoài `291 ÷ 6`. Test tổng hợp còn bắt (c) thuỳ phụ cửa sổ Hann làm sọc ngoài khoảng (80 px) giả đỉnh trong khoảng → thêm lọc thông cao + Blackman. → sửa thành v0.4 (khoảng theo khung, M1 = tỉ lệ sợi / cáp).
- **Kiểm mắt 1 khung** (`C02_B02_frame_000398`, V1): đọc thước, rãnh cột giữa ở hàng ~450 · 492 · 528 · 567 · 603 → 38 px dọc × cos 15° ≈ 36,7 px; máy 38,1 px.
- **Lượt 2 (code v0.4), V0:** tỉ lệ sợi / cáp trung vị **0,1223 / 0,1272 / 0,1207** (cáp 1 / 2 / 3; ≈ 36,0 / 37,2 / 35,2 px), CV tỉ lệ **3,0 / 3,8 / 3,3 %** (CV px 2,4 / 6,2 / 4,4 %); khung không đo được 0 / 1 (`phinh`) / 0. Hình Q2 đọc được (thử: `C01_A03_frame_000246` rãnh ~433 · 468 · 507 · 542 · 575 → ≈ 34,9 px; máy 36,0 px; lệch ~3 %). Số này **chưa phải kết quả** (40 khung, trước khoá).
- **Phân bố 120 khung M1 / cáp (Andy #438, V0):** đủ **18 / 18 video** (6 / cáp); số khung mỗi video gần tỉ lệ kho (vd C01_A03 35 % mẫu / 32 % kho, C01_B03 22 % / 28 %); chia 5 đoạn đầu → cuối video đều có khung (1 ô trống: C02_B02 đoạn 2); 40 khung thử khô cũng đủ 18 video. Trạng thái khung: có vết 71 / 57 / 66, sạch 47 / 63 / 53, chưa rõ 2 / 0 / 1 (cáp 1 / 2 / 3). Chọn ngẫu nhiên theo seed, **không phân tầng** theo video.
- **Kiểm tay thêm 15 khung (Andy #438, V1 — Claude đọc thước bằng mắt, KHÔNG mù: đã biết số máy khi đọc):** luật chọn = 5 khung đo được **tiếp theo** sau 3 khung Q2 trong danh sách seed / cáp (không tự chọn). Kết quả `runs/ALN-EXP-016/dry/kiem_them/ket_qua.json`. **13 / 15 đọc được và lệch ≤ 10 %**: lệch máy − tay −3,9 · −1,6 · −3,7 · −2,3 · +1,3 % (cáp 1) · +4,6 · +6,2 · +5,7 · +0,7 · −0,1 % (cáp 2) · +0,1 · −3,5 · −3,7 % (cáp 3). Cáp 2 máy **lớn hơn** tay 3 / 5 khung (+4,6 … +6,2 %); cáp 1 và 3 máy nhỏ hơn. **2 khung vạch thước rơi vào vết lỗi lớn**: `C03_A01_frame_000006` không đọc được; `C03_A02_frame_000208` đọc thô lệch −12,5 % (rãnh méo quanh vết dập — không tin cậy). Sai số đọc thước ước ± 3–4 % (± 3–5 px trên ~110 px).
- **Lượt 3 (code v0.4 cuối, sau Andy #439), V0:** M1 không đổi so lượt 2; mẫu Q2 24 khung (8 / cáp), không có số máy; M1 khung sạch (EXPLORATORY) tỉ lệ 0,1228 / 0,1276 / 0,1183, CV 2,4 / 2,7 / 3,4 % (16 / 21 / 15 khung sạch trong 40).

### 4.1 Lượt chính thức (QĐ 70) — V0
- Lượt 1 `run-20261101t173400z-3e5ce7` (`--official`, COMPLETED) → `results/`; lượt 2 `run-20261101t173909z-a1faa8` (`--parent-run-id`, COMPLETED) → `runs/ALN-EXP-016/lan2_out/`. `hydro_data.json` ghi `khoa` = sha khoá (`do.py` c554c133… · `config.yaml` 75cddcae…) — khớp. Đối chiếu: 3.864 box · 193 nhóm vết. Sổ lượt nhìn: mỗi fold **đã nhìn 1 lần** (mô tả, Claude).
- **Q1 — ĐẠT:** tỉ lệ sợi / bề ngang cáp **0,1228 / 0,1264 / 0,1207** (≈ 36,1 / 37,1 / 35,2 px), CV **2,9 / 3,5 / 3,4 %**; đo được 117 / 118 / 120 trên 120 khung (không đo: cáp 1 `phinh` 2 + `mo` 1, cáp 2 `phinh` 2). M1 khung sạch (`EXPLORATORY`): 0,1226 / 0,1266 / 0,1215, CV 2,3 / 3,0 / 3,3 % (47 / 63 / 53 khung) — gần số chung.
- **Q2 — ĐẠT** (`results/q2.json`, đọc thước `results/kiem_tay_q2_dem.json`): 9 / 9 khung đọc được, 0 bỏ qua; lệch máy − tay +1,7 · −1,9 · −4,5 % (cáp 1) · +4,5 · **+9,0** · −4,6 % (cáp 2) · −0,0 · −6,5 · +1,2 % (cáp 3). **Hạn chế:** Claude đọc, **không mù thật** — 9 khung này trùng 9 khung thử khô lượt 1 mà tệp mẫu cũ có in số máy (V1).
- **Q3 — ĐẠT** (mọi ô M2–M4 tính từ dòng nhóm vết) · **Q4 — ĐẠT** (7 / 16 ô lớp × mức < 10 nhóm → `INSUFFICIENT_EVIDENCE`; theo fold mọi ô < 10) · **Q5 — ĐẠT** (2 lượt `hydro_data.json` trùng byte, sha 9b33a30c…).
- **M2** (sợi, trung vị theo nhóm vết; bảng đủ ở [RPT-009 §2.1](../../docs/records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) + `results/bang_lop_muc.csv`): box dài dọc cáp từ ~1,7 sợi (broken complete / partial) tới ~19–24 sợi (long scratch, spaced important); cao ngang cáp 1,3–8,1 sợi. `PRE_REGISTERED` — chỉ tả.
- **M3** (`results/ma_tran_cap.csv`): (a) nhóm vết có cả 2 lớp ≥ 10 chỉ ở **spaced ↔ welded 15 · spaced ↔ broken 13**; 13 / 21 cặp = 0. (c) box spaced ↔ welded chạm 77 % cặp box (IoU trung vị 0,11).
- **M4:** mức **light** khớp phía ngưỡng S1 ở **1 / 91 nhóm** (bent 0 / 15 · crushed 0 / 24 · deposit 1 / 32 · long scratch 0 / 20); mức important khớp 33 / 33 (deposit 18 / 18 `PRE_REGISTERED`; 3 ô còn lại < 10 nhóm). Đúng hướng đã báo trước ở §3: box là khung bao, **lớn hơn vết** → gần như mọi box > ngưỡng. Chỉ tả — không suy chuyên gia sai, không đặt ngưỡng mới (§2.1).

![M4](figs/m4_s1.png)

![M3](figs/m3_cap.png)


## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
**ĐẠT** (Q1–Q5 đạt) → số M2–M4 dùng được làm `HYDRO_DATA` cho [RPT-009 §2](../../docs/records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) — vẫn phải qua bài kiểm mù trước khi thành luật (QĐ 63). Không phê duyệt luật nào.

**Trả lời 4 câu §1:** **M1** bề rộng một sợi ≈ 12,1–12,6 % bề ngang cáp (≈ 35–37 px), ổn định (CV ≤ 3,5 %) · **M2** cỡ box theo lớp × mức có ở RPT-009 §2.1 · **M3** chỉ 2 cặp có ≥ 10 nhóm vết đi cùng (spaced ↔ welded, spaced ↔ broken) · **M4** kích thước **box** không cho lại mức S1 của chuyên gia ở mức light (1 / 91) → mức S1 không suy được từ box; cần luật dựa trên hình hoặc giữ nhãn người.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- Không dùng lại số LVL-DEC-001: đo ở dự án khác, script không chép sang AutoLine, chưa kiểm lại (V2).
- Không đo theo khung: khung gần trùng cùng vết làm phồng số (ALN-REF-010) → đếm theo nhóm vết.
- Không đặt luật ở EXP này: luật do Andy quyết sau khi xem số + ảnh, rồi qua bài kiểm mù (QĐ 63).

## Phụ lục K — Để AI kiểm chéo (tệp tự đủ — Andy #386, #422)
**K.1 Bối cảnh tối thiểu.** Hydro-Québec (CableInspect-AD) gán **3.864 box** lỗi cáp theo **7 lớp** + mức, do ≥ 4 chuyên gia thống nhất quy tắc nội bộ (không công bố). Công bố ra ngoài chỉ **bảng S1** — định nghĩa **mức** theo bề rộng sợi (vd bent light = "Distortion smaller than the width of a strand"), không định nghĩa cách nhận diện **lớp**. Dự án **không có chuyên gia** (QĐ 62). Hướng đã chốt (QĐ 63): **suy ngược chuẩn từ nhãn** — đo trên box chuyên gia (`HYDRO_DATA`), Andy đặt luật 1 câu cho cặp khó, luật chỉ được dùng khi qua **bài kiểm mù** trên nhóm vết chưa thấy; cặp không tách được → `uncertain`. 3.864 box thuộc **193 nhóm vết** (một vết thật quay ở nhiều khung), đã chia **5 fold theo cụm** (tệp chia khoá). Mask thân cáp (`M_CORE`) đã có cho 4.798 khung (bước chuẩn hoá ảnh). EXP này **chỉ đo**, không đặt luật, không train.

**K.2 Câu hỏi kiểm** — trả lời **theo bảng**: mục · ĐỒNG Ý / SỬA / KHÔNG · **P0** (chặn chạy) / P1 / P2 · lý do ngắn · sửa thế nào. Chỉ nêu điều đổi quyết định chạy; không đề xuất kiến trúc mới.
- **K1.** Tiêu chí Q1–Q5 (§2) có đủ để tin số đo không? Thiếu tiêu chí nào làm số sai mà không ai biết?
- **K2.** Cách đo **bề rộng sợi** (M1: chu kỳ rãnh sợi trong `M_CORE`, FFT / tự tương quan, kiểm tay 3 khung / cáp) có lỗ nào? Sợi xoắn nghiêng, cáp phình, mờ có làm sai không?
- **K3.** Đo **cỡ vết theo nhóm vết** (trung vị box của nhóm) có đúng đơn vị độc lập không? Box nghiêng / sát mép cáp đo dài – cao thế nào cho đúng?
- **K4.** **M4** (mức chuyên gia gán khớp phía ngưỡng S1) có nên làm không, hay dễ đọc sai thành "chuyên gia sai"?
- **K5.** Báo **theo fold** để luật dùng cho N1 chỉ đặt từ phía train của fold — đủ chặn rò (luật may đo trên chính dữ liệu chấm) chưa?
- **K6.** Kết luận một dòng: **SẴN SÀNG CHẠY** hoặc **CHƯA — còn P0 ở …**.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 · DONE | 2026-11-01 | Lượt chính thức 2 lượt (Q5 trùng byte) + Q2 đọc thước 9 / 9 → **ĐẠT**; §4.1 + §5 (phiên 10, Andy #441) |
| v1.0 | 2026-11-01 | **APPROVED — QĐ 70** (Andy #441 "ok Andy duyệt README EXP-016 v0.4 → APPROVED"): nội dung = v0.4; khoá sha `do.py` c554c133ceed… · `config.yaml` 75cddcae3f06… (`do.py` thêm `dau_khoa`, 42 test). Sửa sau = phiên bản + lượt mới |
| v0.4 | 2026-11-01 | Phiên 10, sau thử khô (§4.0, chưa nhìn số M2–M4): M1 = tỉ lệ sợi / bề ngang cáp (Q1 CV trên tỉ lệ) · khoảng chu kỳ theo `rong_tv` khung · cụ thể hoá phép đo (dải giữa 50 %, lọc thông cao, Blackman, `khong_dinh` / `mo` định nghĩa số) · Q2 đọc thước thay đếm sợi · M2 sợi px theo khung · M4 khoá chiều (max / min) · khung M1 120 / cáp theo seed trong config · `do.py` + `config.yaml` + 41 test · Andy #438: phân bố 120 khung (18 / 18 video) + kiểm tay 15 khung · Andy #439 đồng ý 3 điểm Q2: vướng vết → khung dự phòng kế · đọc mù · M1 khung sạch EXPLORATORY. Chờ Andy duyệt → APPROVED (khoá) |
| v0.3 | 2026-11-01 | QĐ 67 (Andy #425 "ĐỒNG Y"): §2.1 chống hậu nghiệm hoá — 4 nhãn trạng thái kết quả · khoá trước + hash · khoá diễn giải · fold máy / người · sổ đếm lượt nhìn · luật mới qua RPT-009 + bài kiểm mù. Chờ Andy duyệt chạy |
| v0.2 | 2026-11-01 | GPT duyệt có điều kiện ([ALN-CONS-031](../../docs/records/consultations/ALN-CONS-031_20261101_CONSULTATION_REPORT_GPT_DUYET_EXP016.md), Andy #423): khoá M1 — chọn đỉnh, 5 mã khung không đo được, không ép, kiểm tay theo seed + ID, M1 trượt → chỉ M3 · M4 diễn giải mức tương ứng. Chờ Andy duyệt |
| v0.1 · tự đủ | 2026-11-01 | Andy #422 gửi GPT: thêm Phụ lục K (bối cảnh + câu hỏi K1–K6); §1–§6 không đổi |
| v0.1 | 2026-11-01 | Kế hoạch (Andy #417 đồng ý tạo EXP-016 + RPT-009 cho ALN-126) — chờ Andy duyệt §2 trước khi chạy |
