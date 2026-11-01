# ALN-EXP-016 — Đo HYDRO_DATA trên box chuyên gia Hydro: cỡ vết theo bề rộng sợi · cặp lớp đi cùng nhau · tách mức S1
ID: ALN-EXP-016 | Version: v0.3 | Status: DRAFT | Date: 2026-11-01
Truy vết: SRS-DATA-001, SRS-DATA-002, SRS-CS-001
Owner: Andy Phan | Author: Claude AutoLine | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-016 -- python experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/do.py --config experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/config.yaml`
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train, không model) | Chỉ số chính theo E10: **không áp dụng** — đo mô tả nhãn chuyên gia, không chấm dự đoán
Backlog: **ALN-126** bước 2 · Căn cứ: [QĐ 63](../../docs/records/source/20261101_andy_aln_qd63_chuan_lop_co_bang_chung.md) · [ALN-REF-014](../../docs/records/references/ALN-REF-014_20261101_HUONG_DAN_CHUAN_LOP_CO_BANG_CHUNG.md) §3 bước 2 · [ALN-CONS-030](../../docs/records/consultations/ALN-CONS-030_20261101_CONSULTATION_REPORT_GPT_FID007_CHUAN_LOP.md) P0.2 · FID-007 v1.4 · FID-014 v1.2 §3.1b · Andy #417 đồng ý tạo EXP-016 + RPT-009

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
| Q1 M1 ổn định: bề rộng sợi mỗi cáp đo trên ≥ 40 khung, hệ số biến thiên | CV ≤ 5 % | khung, theo cáp |
| Q2 M1 khớp kiểm tay: 3 khung / cáp đếm tay số sợi ngang cáp → bề rộng sợi | lệch ≤ 10 % so với M1 | khung |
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
- **M1 (khoá v0.2 — CONS-031 P0):** trong `M_CORE`, hồ sơ cường độ dọc theo trục cáp → chu kỳ lặp của rãnh sợi (FFT / tự tương quan) → bước rãnh theo phương vuông góc sợi = bề rộng một sợi; trung vị theo cáp.
  - **(1) Chọn đỉnh:** chỉ nhận chu kỳ trong khoảng đăng ký trước `[chu_ky_min, chu_ky_max]` px (config, đặt từ bề rộng cáp ÷ 6 … ÷ 12 sợi); lấy đỉnh cao nhất trong khoảng; đỉnh thứ hai ≥ 0,8 × đỉnh nhất **và** không là bội / ước (± 10 %) → **khung không đo được** (`hai_dinh`).
  - **(2) Khung không đo được** (mã lý do, lưu): `M_CORE` < 90 % bề rộng ảnh (`cap_ngan`) · độ nét Laplacian < ngưỡng config (`mo`) · bề rộng cáp lệch > 15 % trung vị video (`phinh`) · không có đỉnh trong khoảng (`khong_dinh`) · `hai_dinh`.
  - **(3) Không ép:** khung không đo được **không** lấy số; tỉ lệ khung không đo được báo theo cáp; > 30 % / cáp → cáp đó M1 KHÔNG ĐẠT.
  - **(4) Kiểm tay Q2:** 3 khung / cáp chọn bằng seed 20261101 trong các khung **đo được**, ID ghi trong `config.yaml` trước khi chạy; đếm tay số sợi ngang cáp → bề rộng sợi; hình kèm đường đếm lưu `figs/`.
  - **(5)** M1 trượt Q1 hoặc Q2 → M2, M4 không dùng theo đơn vị sợi; chỉ giữ M3 (§2 Kết luận).
- **M2:** mỗi box (xywh + góc nếu có) → dài theo trục cáp, cao ngang cáp (dùng đường biên `M_CORE` ước hướng cáp) ÷ bề rộng sợi của cáp; trung vị theo nhóm vết.
- **M3:** ma trận 7 × 7: số nhóm vết có cả hai lớp; trong cùng khung, IoU box khác lớp cùng nhóm (tả).
- **M4:** so cỡ đo được với ngưỡng S1 (1 sợi; 1/3 sợi cho long scratch) theo mức chuyên gia gán; spaced (thấy lớp dưới), broken, welded là ngưỡng **định tính** → không đo M4.
- `config.yaml`: seed 20261101, số khung M1 mỗi cáp, khung kiểm tay. Không model, không GPU.
- Đầu ra: `results/hydro_data.json` (M1–M4 + theo fold) · `results/bang_lop_muc.csv` · `results/ma_tran_cap.csv` · `figs/` · `RUN_INFO`.

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
*(chưa chạy — chờ Andy duyệt README)*

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
*(chưa chạy)*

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
| v0.3 | 2026-11-01 | QĐ 67 (Andy #425 "ĐỒNG Y"): §2.1 chống hậu nghiệm hoá — 4 nhãn trạng thái kết quả · khoá trước + hash · khoá diễn giải · fold máy / người · sổ đếm lượt nhìn · luật mới qua RPT-009 + bài kiểm mù. Chờ Andy duyệt chạy |
| v0.2 | 2026-11-01 | GPT duyệt có điều kiện ([ALN-CONS-031](../../docs/records/consultations/ALN-CONS-031_20261101_CONSULTATION_REPORT_GPT_DUYET_EXP016.md), Andy #423): khoá M1 — chọn đỉnh, 5 mã khung không đo được, không ép, kiểm tay theo seed + ID, M1 trượt → chỉ M3 · M4 diễn giải mức tương ứng. Chờ Andy duyệt |
| v0.1 · tự đủ | 2026-11-01 | Andy #422 gửi GPT: thêm Phụ lục K (bối cảnh + câu hỏi K1–K6); §1–§6 không đổi |
| v0.1 | 2026-11-01 | Kế hoạch (Andy #417 đồng ý tạo EXP-016 + RPT-009 cho ALN-126) — chờ Andy duyệt §2 trước khi chạy |
