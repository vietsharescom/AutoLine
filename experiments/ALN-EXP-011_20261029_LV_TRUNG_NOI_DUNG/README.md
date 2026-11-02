# ALN-EXP-011 — LineVue: đo dịch chuyển dọc cáp giữa các khung để tìm khung trùng nội dung (thử khả thi, CPU)
ID: ALN-EXP-011 | Version: v1.1 | Status: DONE | Date: 2026-10-29
Truy vết: SRS-DATA-005, SRS-DATA-014
Owner: Andy Phan | Author: Claude AutoLine | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-011 -- python experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/dich_chuyen.py --config experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/config.yaml` | Phần nặng: `runs/ALN-EXP-011/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train) | Chỉ số chính theo E10: **không áp dụng**, vì đây là phép đo hình học, không có model và không có dự đoán vết

## 1. Mục tiêu
Andy tin #114–#115: "trường hợp 2: bỏ vì không có thông tin mới — cùng một đoạn cáp sạch, ảnh gần như giống hệt nhau, làm sao xác định" · "hydro họ đã làm chuẩn … linevue thì chưa … tương lai khách mới sẽ bị hiện tượng này. vì sao không thử".

**Hiện trạng (V0, đếm trong phiên):**
- **Hydro:** 16 / 18 video được trích **đều 3 khung lấy 1, không hở** (2 video lấy mọi khung), tức là chỉ lấy mẫu đều theo thời gian, **không lọc theo nội dung**. Hai khung liền nhau vẫn chồng khoảng 75–80 % chiều dài (EXP-000 T6, V3).
- **LineVue:** cặp ảnh liền nhau cùng cờ `anomaly` cách nhau **trung vị 6 khung** (p25 3 · p75 9; 1.104 / 1.176 cặp cách ≤ 30 khung). Cặp `good` cách nhau trung vị 78 khung (p25 30 · p75 180). 70,7 % cặp liền kề có dHash ≤ 6 (EXP-000 T4).
- Khách mới về sau sẽ gửi ảnh kiểu LineVue (trích từ video, chưa lọc), nên đây là **bước tiền xử lý của pipeline**, không chỉ là việc dọn riêng dữ liệu LineVue.

**Vì sao không dùng độ giống ảnh (dHash / SSIM) để quyết định trùng:** vân sợi xoắn lặp đều, nên hai đoạn cáp khác nhau vẫn có thể "giống" nhau. Câu đúng phải hỏi là: **"đoạn cáp trong khung này đã nằm trong khung khác chưa?"** Muốn trả lời thì phải đo **khung sau dịch bao nhiêu px dọc cáp** so với khung trước.

**Câu hỏi của thí nghiệm:** trên LineVue, có đo được độ dịch dọc cáp giữa hai khung liền nhau một cách **tin được** không, khi **chưa có** bộ tìm dải cáp của FID-003? Nếu đo được, bỏ được bao nhiêu khung mà vẫn phủ 100 % chiều dài cáp đã quay?

**Giới hạn đã biết:**
- EXP-000 T6 ghép LineVue thất bại vì phép ghép **bám vào giá kim loại đứng yên** trong khung hình, và dải cáp đo sai.
- Thí nghiệm này thử cách **che phần đứng yên theo thời gian** thay vì phải tìm dải cáp trước.
- Không xoá ảnh nào. Chỉ đánh dấu ứng viên "trùng nội dung"; việc chọn khung chính thức là của EXP-001.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy, không sửa sau)
| Tiêu chí | Ngưỡng | Đơn vị |
|---|---|---|
| T1 Đối chứng dương trên Hydro (cùng phương pháp) | Chạy trên các cặp khung Hydro liền nhau, cách nhau 3 khung, mẫu 200 cặp (seed cố định). Trung vị độ dịch dọc trục nằm trong **380–480 px** (mốc EXP-000 T6: 412–434), **và** ≥ 90 % cặp ghép được. Không đạt → phương pháp hỏng, dừng, KHÔNG ĐẠT | cặp khung |
| T2 Tỉ lệ ghép được (LineVue) | Xét các cặp liền nhau cùng video, cách ≤ 30 khung: **≥ 80 % cặp ghép được** (đỉnh tương quan ≥ ngưỡng ở config). Báo riêng cặp `anomaly` và cặp `good` | cặp khung |
| T3 Tự nhất quán (không cần người) | Với bộ ba khung liền nhau a → b → c: \|dịch(a→c) − (dịch(a→b) + dịch(b→c))\| ≤ **10 %** của dịch(a→c), đạt ở **≥ 80 % bộ ba** | bộ ba khung |
| T4 Không bám vật đứng yên | Tỉ lệ cặp có độ dịch ≈ 0 (\|dx\| < 5 px) mà dHash > 10 (ảnh khác nhau) **≤ 5 %**. Nếu vượt → nghi phép ghép bám giá kim loại như EXP-000 T6 | cặp khung |
| T5 Kiểm bằng mắt | Lấy ngẫu nhiên 20 cặp được máy đánh dấu "trùng nội dung" và 10 cặp "không trùng", ghép ảnh cạnh nhau. **Andy** chấm "cùng đoạn cáp / khác đoạn". Sai **≤ 1 / 20** ở nhóm "trùng" và ≤ 2 / 10 ở nhóm "không trùng" | cặp khung |
| T6 Mức giảm (chỉ báo, không có ngưỡng đạt) | Áp luật "bỏ khung khi đoạn cáp của nó đã được các khung giữ lại phủ ≥ X %" với **X = 100 % và 80 %**. Báo số khung giữ / bỏ theo video và theo cờ `anomaly` / `good`. **Ca ghép thất bại → giữ khung** (nghi ngờ thì giữ) | khung |
| **Cả lượt** | **ĐẠT** = T1 + T2 + T3 + T4 + T5 đạt → đề xuất đưa vào FID-003 / EXP-001 làm bước tiền xử lý cho khách mới. **INCONCLUSIVE** = T1 đạt nhưng một trong T2–T5 không đạt → cần bộ tìm dải cáp FID-003 trước rồi chạy lại. **KHÔNG ĐẠT** = T1 không đạt (phương pháp hỏng) hoặc script lỗi | — |

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm (BH-M1) | cặp khung liền nhau cùng video · bộ ba khung · khung |
| Ghép + E10 (BH-M2 / M3) | không áp dụng (không ghép dự đoán với nhãn) |
| Nguồn gốc thước (BH-M4) | T1 dùng Hydro (mốc EXP-000) · T3 tự nhất quán · T5 do Andy chấm bằng mắt. Không dùng model |
| Luật 3 trạng thái (BH-M5) | bảng §2 |
| Holdout (BH-M7 / M8) | không áp dụng (không chọn model). Ngưỡng đỉnh tương quan chọn trên **Hydro T1**, không chỉnh theo LineVue |
| Giao nhau train ↔ kiểm (BH-D3 / M9) | không áp dụng |
| Thử khô (BH-P3) | `--limit 30` cặp mỗi bộ, ghi `runs/ALN-EXP-011/dry/` |
| Số trích từ EXP khác (BH-R8) | EXP-000 v1.0 lượt chính thức: T4 70,7 % · T6 412–434 px · thất bại ghép LineVue |

## 3. Cách chạy
- **Dữ liệu (chỉ đọc):** `data/raw/linevue/` (ALN-DS-003, 2.241 ảnh) · `data/raw/cableinspect_ad/` (ALN-DS-002, cho T1). Trước khi chạy: `python scripts/data_table.py --check` phải ra 0 biến động.
- **Model / GPU:** không. **Chi phí:** 0 USD. **Giờ Andy:** khoảng 10 phút cho T5 (chấm 30 cặp).
- **Phương pháp:**
  1. **Che phần đứng yên:** với mỗi video LineVue, tính độ lệch tuyệt đối trung vị theo thời gian của từng điểm ảnh giữa các khung liền nhau (ảnh xám, thu nhỏ). Điểm ảnh gần như không đổi suốt video (giá kim loại, chữ in trên ảnh) bị che. Hydro bỏ dải xanh đáy ảnh (CT-007).
  2. **Ghép:** tương quan pha (`cv2.phaseCorrelate`, cửa sổ Hanning) trên phần không bị che, thu nhỏ ảnh theo config. Kết quả gồm dx, dy và độ cao đỉnh. Hướng trục cáp ước theo hướng dịch trung vị của video.
  3. **Vị trí dọc cáp:** cộng dồn dx theo thứ tự khung. Khung **i** bị đánh dấu "trùng nội dung" khi đoạn [vị trí_i, vị trí_i + bề rộng ảnh] đã được các khung giữ trước đó phủ ≥ X %.
  4. **Ảnh cho T5:** ghép cặp cạnh nhau, ghi tên tệp và độ dịch đo được, xuất ra `figs/kiem_mat/`.
- **Tham số:** `config.yaml` gồm seed `20261029`, cỡ thu nhỏ, ngưỡng đỉnh (chốt trên Hydro T1), ngưỡng chuyển động để che, X = 100 / 80 %.
- **Đầu ra:** `results/cap_dich_chuyen.csv` (mỗi cặp: video, khung a / b, dx, dy, đỉnh, dHash, ghép được?) · `results/bo_ba.csv` · `results/giam_khung.json` (theo video, X) · `results/kiem_mat.csv` (Andy điền) · `figs/kiem_mat/*.jpg` · `RUN_INFO.json`.
- **Script:** `dich_chuyen.py` viết mới sau khi README được duyệt; dùng lại `LV_VID` / `LV_FR` / `dhash` của `eda0.py`.

## 4. Kết quả
**Lượt chính thức** 2026-10-31 (V0, [RUN_INFO.json](RUN_INFO.json), lượt `run-20261031t185116z-1aaae1`, script [dich_chuyen.py](dich_chuyen.py) + [config.yaml](config.yaml) viết sau khi duyệt, đúng phương pháp §3). Thử khô 30 cặp trước đó (`runs/ALN-EXP-011/dry/`): T1 414 px, 90 % ghép được — mẫu nhỏ, không dùng làm kết quả. Số: [results/tong_hop.json](results/tong_hop.json) · [results/cap_dich_chuyen.csv](results/cap_dich_chuyen.csv) · [results/hydro_t1.csv](results/hydro_t1.csv) · [results/bo_ba.csv](results/bo_ba.csv) · [results/giam_khung.json](results/giam_khung.json).
| Tiêu chí | Kết quả | Ngưỡng | Đạt |
|---|---|---|---|
| T1 Hydro đối chứng | 200 cặp, 95 % ghép được, **dịch dọc trục trung vị 347 px** | 380–480 px **và** ≥ 90 % | **KHÔNG** |
| T2 tỉ lệ ghép LineVue | 1.352 cặp: 97,4 % (anomaly 99,1 % · good 89,9 %) | ≥ 80 % | có |
| T3 tự nhất quán | 1.068 bộ ba: **18,6 %** đạt | ≥ 80 % | **KHÔNG** |
| T4 không bám vật đứng yên | 1,7 % cặp nghi bám | ≤ 5 % | có |
| T5 kiểm mắt | không đưa Andy chấm (T1 đã hỏng, ảnh ở `runs/ALN-EXP-011/kiem_mat/`, ngoài git) | — | — |
| T6 mức giảm (chỉ báo) | X = 100 %: bỏ 680 / 1.117 khung anomaly · 76 / 256 good. X = 80 %: bỏ 1.094 / 1.117 · 223 / 256 — gần như mọi khung, **không tin được** vì T1, T3 hỏng | — | — |
- Ghép "được" (đỉnh cao) nhưng **độ dịch không cộng nhất quán** (T3 18,6 %) và **lệch mốc Hydro** (347 so 412–434 px): đỉnh tương quan cao không chứng minh độ dịch đúng.
- `old_video_*` không có cặp nào cách ≤ 30 khung nên không vào T2–T6. T5: 20 ảnh "trùng" + 0 "không trùng" sinh ra, chỉ để tra cứu.
- Chưa kiểm riêng phần tính T3 bằng tay (V2); kết luận không phụ thuộc T3 vì T1 đã không đạt.

![T1–T4 so ngưỡng + phân bố sai lệch bộ ba T3](figs/t1_t4_va_t3.png)
*Hình 1 (V0, vẽ bù v1.1 bằng `figs/ve.py` từ `results/tong_hop.json` + `results/bo_ba.csv`, không ảnh khách):* trái — T1 và T3 không đạt; phải — chỉ 18,6 % bộ ba nằm dưới ngưỡng 10 %, ~280 bộ ba lệch ≥ 100 % (độ dịch a→c không bằng tổng hai bước).

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
**KHÔNG ĐẠT** (luật §2: T1 không đạt → phương pháp hỏng). Che phần đứng yên + tương quan pha trên cả ảnh **không đo được độ dịch dọc cáp tin được**, kể cả trên Hydro. Không dùng để thu gọn khung LineVue. Hệ quả: thu gọn khung (ALN-117 / EXP-001) cần **dải cáp tìm trước** (phần LineVue của FID-003, mask SAM 3) hoặc cách khác — Andy quyết. Chạy lại với tham số khác = mã EXP mới (E4), không sửa README này.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Vì sao thử ngay, không chờ FID-003:** che phần đứng yên theo thời gian không cần tìm dải cáp. Nếu ĐẠT thì có luôn bước tiền xử lý cho khách mới. Nếu INCONCLUSIVE thì biết chắc phải chờ FID-003, và T1–T4 cho biết hỏng ở đâu.
- **Không chọn:**
  - (a) loại khung theo dHash / SSIM: vân sợi lặp đều làm sai.
  - (b) loại theo khoảng cách số khung (ví dụ giữ 1 / 3): không biết robot chạy nhanh hay chậm. LineVue có cặp cách 3 khung và cặp cách 180 khung.
  - (c) dùng model tìm cáp: chưa có, và sẽ thêm một nguồn sai số.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-02 | **Bổ sung trình bày, không chạy lại, không đổi số / kết luận** (Andy #626, CA-021, QĐ 86): `figs/ve.py` + hình T1–T4 / T3 từ `results/` chèn §4 |
| v1.0 DONE | 2026-10-31 | Lượt chính thức (Andy "tiếp"): **KHÔNG ĐẠT** — T1 347 px ngoài 380–480, T3 18,6 %. Script + config viết sau duyệt theo §3 |
| v0.2 APPROVED | 2026-10-29 | **Andy duyệt** (tin #118, qua [ALN-CONS-004](../../docs/records/consultations/ALN-CONS-004_20261029_CONSULTATION_REPORT_PILOT_GROK_GPT_GROUP_EDA.md) v0.3 §4). Kế hoạch + tiêu chí T1–T6 chốt, không sửa sau |
| v0.1 | 2026-10-29 | Kế hoạch (Andy tin #114–#115 "vì sao không thử"): thử khả thi đo dịch chuyển dọc cáp LineVue bằng che phần đứng yên + tương quan pha; đối chứng Hydro; tiêu chí T1–T6 |
