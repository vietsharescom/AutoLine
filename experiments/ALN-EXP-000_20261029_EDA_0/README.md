# ALN-EXP-000 — EDA-0: đơn vị độc lập, cân bằng, trùng, định dạng, cỡ sợi của Hydro + LineVue (CPU)
ID: ALN-EXP-000 | Version: v0.2 | Status: DRAFT | Date: 2026-10-29
Truy vết: SRS-DATA-005, SRS-DATA-006, SRS-DATA-012, SRS-DATA-014, SRS-CS-002, SRS-CS-010
Owner: Andy Phan | Author: Claude AutoLine | Chạy: `python scripts/run_exp.py ALN-EXP-000 -- python experiments/ALN-EXP-000_20261029_EDA_0/eda0.py --config experiments/ALN-EXP-000_20261029_EDA_0/config.yaml` | Phần nặng: `runs/ALN-EXP-000/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train) | Chỉ số chính theo E10: **không áp dụng** — thống kê mô tả, không có model / dự đoán (E10 "không tính được → ghi vì sao")

## 1. Mục tiêu
Cổng đầu của E2 (CT-013, PL-E.6; quyết định kỹ thuật QĐ 17). Trước khi viết **FID-000 thước đo**, **FID-001 chia gold Hydro**, **FID-002 bộ kiểm LineVue**, **FID-003 thu gọn khung**, phải biết **đơn vị độc lập** thật của từng bộ. Khung trong cùng một video gần như trùng nhau, nên cỡ mẫu, k-fold và KTC phải đếm theo **vết / cụm**, không theo ảnh. Câu hỏi:
- **Q1 LineVue:** mỗi ảnh thuộc video nào, khung số mấy · bao nhiêu nhóm video · cụm khung liền nhau theo cờ `anomaly` của khách · video chỉ có `anomaly` / chỉ có `good`.
- **Q2 LineVue:** ảnh trùng y hệt (sha256) và gần trùng · ảnh sai định dạng (PNG mang đuôi `.jpg`) · cỡ ảnh · **độ nét** trong dải cáp (phương sai Laplacian) theo video — chỉ báo, không loại ảnh (đầu vào luật C "khung nét nhất" của CT-014 B7; PL-E.9 R4).
- **Q3 Hydro:** khung / vết (`anomaly_id`) / cặp (vết, lớp) theo cáp, mặt, lượt quay · độ dài vết tính bằng khung (vết ≤ 3 khung — CT-014 B2) · khung sạch · mức `gradation` theo lớp · vết có ở cả hai mặt (CT-005).
- **Q4 cả hai:** **cỡ sợi** (px) và **bề rộng dải cáp** (px) từng ảnh, để QĐ 14 (sợi ≈ 75 px) và FID-003 có số đo thật (SRS-DATA-006).
- **Q5 hệ quả:** lớp nào có dưới ~30 vết (QĐ 11 → "chưa đủ kết luận") · **số cụm anomaly + số ảnh good của từng video** để chọn holdout LineVue 2–3 video (FID-002 chốt; `new_inspection_14` chỉ có 8 cụm @ 30 — PL-E.9 R8).
- **Q6 độ chồng khung (PL-E.9 R3):** hai khung liền nhau trong cùng video có chồng lên nhau không, dịch bao nhiêu px dọc dây — tách anomaly / good. Tập gốc đã hở sẵn chưa (khoảng cách khung anomaly 3–9 · good 12–480, PL-E.6 E15)? Đây là đầu vào cho mục tiêu "không tạo thêm khoảng hở so với tập gốc" của FID-003 / EXP-001 (CT-014 B3 / B5).

**Giới hạn đã biết:** thư mục `good` / `anomaly` của LineVue là **cờ của khách, không phải đáp án** (SRS-DATA-014; LVL V0: 103 / 114 ảnh `good` đã vẽ có vết). Cụm tính từ cờ này chỉ dùng để **ước** đơn vị độc lập và chia phân tầng, không dùng để chấm.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
Đây là phép đo mô tả nên không có "model thắng". Chấm **từng mục** ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE, và chấm cả lượt.
| Tiêu chí | Ngưỡng | Đơn vị đếm |
|---|---|---|
| T1 Đối chiếu số đã biết (V0 29/10, CT-013 · ALN-DS-002 / 003 · LVL kiểm lại PL-E.9) | khớp đúng: LineVue **2.241** ảnh · **18** nhóm · tách được video + khung **2.241 / 2.241** · **11** ảnh trùng y hệt (9 nhóm) · **39** PNG-đuôi-jpg · **5** video chỉ anomaly (`new_inspection_20 / 22 / 46 / 47 / 49`) · **4** video chỉ good (`old_video_1–4`) · **107** cụm @ 30 khung; Hydro **4.798** khung · **193** vết · **2.159** khung sạch · **7** lớp. Lệch → KHÔNG ĐẠT tới khi giải thích được | ảnh / khung / vết / cụm |
| T2 Cụm anomaly LineVue | báo số cụm (bỏ `old_defect_folder` — không phải video) với ngưỡng khoảng cách **5 / 15 / 30 / 45 / 60 / 120 khung**. **Luật đoạn ổn định** (PL-E.9 R1): chọn ngưỡng **nhỏ nhất t** sao cho số cụm từ t tới 2t đổi **< 10 %** → ngưỡng cho FID-002. Không có t nào thoả → INCONCLUSIVE, chuyển câu hỏi sang FID-002. Mốc V0 (ALN đếm lại 29/10, khớp LVL PL-E.9): 673 / 142 / 107 / 104 / 102 @ 5 / 15 / 30 / 45 / 60 → 15 → 30 đổi 24,6 % · **30 → 60 đổi 4,7 %** → dự kiến chọn 30 | cụm |
| T3 Hydro theo vết | bảng (cáp × lớp) số vết + cặp (vết, lớp) + phân bố số khung / vết (min · trung vị · max, số vết ≤ 3 khung) · số vết có cả mặt A và B | vết · cặp (vết, lớp) |
| T4 Gần trùng LineVue | dHash 64 bit trong cùng video, báo **cả hai ngưỡng Hamming ≤ 4 và ≤ 6** (PL-E.9 R5). Với ≤ 6, đối chiếu số LVL "**75 %** cặp liền kề gần trùng" (ALN-REF-004 RPT-037 §7.1 · ALN-REF-005 EXP-063 dòng 9, V1): lệch > 10 điểm % → ghi lý do. Chỉ báo, không xoá ảnh | cặp ảnh liền kề |
| T5 Cỡ sợi + dải cáp | đo được trên **≥ 80 %** ảnh mẫu mỗi bộ, **và** trung vị nằm trong khoảng đã biết (LVL V0, bản thử 18 / 20 ảnh): sợi Hydro **36–38 px** · LineVue **72–78 px**; dải LineVue rơi vào 3 cỡ D1 ~140 / D2 ~265–310 / D3 ~465–476 px. Đo được < 80 % hoặc trung vị ngoài khoảng ± 15 % → INCONCLUSIVE (FID-003 tự đo, EDA chỉ ghi phân bố) | ảnh |
| T6 Độ chồng khung (Q6) | **không có ngưỡng ĐẠT — chỉ báo số:** mỗi video lấy mẫu cặp khung liền nhau (seed cố định, tách anomaly / good) → ghép ảnh bằng tương quan pha trong dải cáp → **% cặp có chồng / không chồng** + phân bố dịch chuyển (px). Ghép thất bại (đỉnh tương quan yếu) ghi riêng, không tính là "không chồng" | cặp khung |
| T7 Độ nét (Q2) | chỉ báo: phân bố phương sai Laplacian trong dải cáp theo video + ảnh nét thấp nhất (không loại ảnh) | ảnh |
| **Cả lượt** | **ĐẠT** = T1 khớp + T2…T7 đều có số (ĐẠT hoặc INCONCLUSIVE có lý do) · **KHÔNG ĐẠT** = T1 lệch không giải thích được, hoặc script lỗi | — |

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11 — bắt buộc điền trước khi duyệt):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | ảnh (LineVue) · khung / vết (`anomaly_id`) / cặp (vết, lớp) (Hydro) · cụm (LineVue, theo cờ khách). Luật vết nhỏ: không áp dụng (không chấm box) — chỉ **báo** box Hydro < 16 px cạnh ngắn |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | không áp dụng — không ghép dự đoán với đáp án |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | không áp dụng; EDA **báo** phân bố cỡ box Hydro theo lớp làm đầu vào cho FID-000 chọn IoU |
| Nguồn gốc thước (người / model nào vẽ; không do ứng viên sinh) (BH-M4) | nhãn Hydro = chuyên gia Hydro-Québec (`cable_*.json`, ALN-DS-002); LineVue **không có nhãn** (QĐ 10) — chỉ cờ thư mục của khách |
| Luật kết luận 3 trạng thái ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE + KTC (BH-M5) | bảng §2 trên; không có KTC vì không ước tỉ lệ từ mẫu (T5 dùng ngưỡng % ảnh đo được) |
| Chọn cấu hình / checkpoint trên tập nào; test / holdout đọc mấy lần (BH-M7 / M8) | **chưa có holdout** (FID-001 / 002 tạo sau). EDA đọc **toàn bộ** Hydro + LineVue một lần, **chỉ thống kê**, không chọn ngưỡng model. Rủi ro "nhìn trước holdout": EDA chỉ đếm cấu trúc (video / vết / lớp), không xem kết quả model → chấp nhận; FID-001 / 002 ghi rõ đã đọc thống kê này |
| Giao nhau train ↔ tập kiểm theo video + vết = 0 (lệnh kiểm) (BH-D3 / M9) | không áp dụng (chưa chia); EDA **xuất** khoá nhóm (video LineVue · (cáp, `anomaly_id`) Hydro) để FID-001 / 002 kiểm giao nhau |
| GPU dài: đã thử khô trên vài ảnh đúng bản code? ghi kết quả dần? (BH-P3) | CPU, không GPU. Thử khô `--limit 20` trước khi chạy hết; ghi `results/*.json` theo từng mục |
| Số trích từ EXP khác ghi mã + lượt (thử / chính thức) + dòng (BH-R8, AIMS E14) | khoảng sợi / dải: SRS-DATA-006 (LVL-DAY-20261028, **bản thử** 18 / 20 ảnh) — chỉ dùng làm khoảng đối chiếu T5, không làm kết luận |

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
- **Dữ liệu (chỉ đọc):** `data/raw/linevue/` (ALN-DS-003, 2.241 ảnh) · `data/raw/cableinspect_ad/` (ALN-DS-002: `cable_{1,2,3}.json` box + `_seg.json` mask, ảnh `Cable_N/images/NN/C0N_A0N_frame_NNNNNN.png`, 1920 × 1080). Trước khi chạy: `python scripts/data_table.py --check` = 0 biến động.
- **Model:** không có. **GPU:** không. **Chi phí:** 0 USD · 0 giờ Andy.
- **Script:** `eda0.py` trong thư mục này — **viết mới** sau khi README được duyệt (PL-E.9 R2: bản kiểm nhanh phiên trước nằm ở scratchpad ngoài repo, không phải tệp của dự án; chỉ dùng lại cách tách tên tệp → video + số khung). Chỉ đọc `data/`, ghi vào `results/` + `runs/ALN-EXP-000/`.
- **Cách đo cỡ sợi (T5, V3 — thử):** lấy 200 ảnh mẫu mỗi bộ (seed cố định, phân tầng theo video / cáp). Ảnh Hydro: **che dải xanh đáy ảnh trước** (CT-007; PL-E.9 R7). Tìm dải cáp bằng biên độ sáng theo hàng / cột → bề rộng dải (px). Trong dải, tính tự tương quan của mặt cắt sáng dọc trục cáp → chu kỳ sợi (px). Ảnh không ra đỉnh rõ thì ghi "không đo được". Phương pháp này chỉ để mô tả; FID-003 có thể chọn cách khác. **Không** kiểm chéo bằng `boxes_qwen.json` của LVL như R7 gợi ý: đọc tệp LVL lúc chạy trái kiến trúc luật 4 / cổng G7 (0 đường dẫn chạy sang dự án chỉ đọc). Muốn dùng thì phải nhập thành ALN-DS mới (Andy duyệt).
- **Cách đo độ chồng (T6) + độ nét (T7):** dùng chung dải cáp đã tìm ở T5. Mỗi video lấy tối đa 20 cặp khung liền nhau (seed cố định). Ghép bằng tương quan pha (`numpy` FFT) → dịch chuyển dx / dy + độ cao đỉnh. Độ nét = phương sai Laplacian 3 × 3 trong dải.
- **Tham số:** `config.yaml` (seed, ngưỡng cụm, ngưỡng dHash, cỡ mẫu T5, khoảng đối chiếu).
- **Đầu ra:** `results/linevue.json` · `results/hydro.json` · `results/strand.json` · `results/overlap.json` · `results/sharpness.json` · `results/group_keys.csv` (khoá nhóm cho FID-001 / 002) · `figs/` (phân bố khung / vết, cỡ sợi, cụm theo video) · `RUN_INFO.json` (tự sinh).

## 4. Kết quả (số ghi mức V0–V3; hình trong `figs/` chèn tại chỗ)
(điền sau khi chạy)

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
(điền sau khi chạy — chưa chạy)

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Vì sao EDA trước FID-000:** cỡ mẫu và KTC của thước phụ thuộc số đơn vị độc lập. Đếm theo ảnh sẽ thổi phồng n lên (LVL: VALID 15 / GT3 24 ảnh ra nhiều INCONCLUSIVE — ALN-RPT-004 §0b).
- **Không chọn:** (a) gán nhãn thử LineVue để đếm vết, vì tốn giờ Andy và thuộc FID-002 · (b) dùng nhãn v1.5 để đếm, vì bị cấm (QĐ 10 / 12) · (c) đo cỡ sợi bằng model, vì chưa có model và sẽ lệch nguồn thước (BH-M4).
- (bài học điền sau khi chạy; E13: xem bảng "giá ràng buộc" nếu kết quả kém)

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 | 2026-10-29 | Sửa theo rà soát LVL **ALN-RPT-002 PL-E.9** (Andy tin #82): R1 luật T2 → đoạn ổn định (t → 2t < 10 %) + ngưỡng 45 / 120 (ALN đếm lại V0: 673 / 142 / 107 / 104 / 102 — khớp LVL) · R2 bỏ câu "dựa trên eda_linevue.py", ghi viết mới · R3 + Q6 / T6 độ chồng khung · R4 + T7 độ nét · R5 T4 báo cả ≤ 4 và ≤ 6, đối chiếu 75 % · R6 T1 + video chỉ anomaly / good + 107 cụm · R7 che dải xanh (không đọc `boxes_qwen.json` LVL — luật 4 / G7) · R8 Q5 báo cụm từng video |
| v0.1 | 2026-10-29 | Kế hoạch (CT-013; Andy tin #80 bước 4 "viết README … EDA-0, CPU → tôi duyệt → FID-000") |
