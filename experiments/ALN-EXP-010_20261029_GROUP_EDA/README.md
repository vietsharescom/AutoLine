# ALN-EXP-010 — EDA theo nhóm vết Hydro + độ dài cụm / khoảng good LineVue: chọn cách split (CPU)
ID: ALN-EXP-010 | Version: v1.3 | Status: DONE | Date: 2026-10-29
Truy vết: SRS-DATA-005, SRS-DATA-012, SRS-DATA-014, SRS-CS-002, SRS-CS-010
Owner: Andy Phan | Author: Claude AutoLine | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-010 -- python experiments/ALN-EXP-010_20261029_GROUP_EDA/group_eda.py --config experiments/ALN-EXP-010_20261029_GROUP_EDA/config.yaml` | Phần nặng: `runs/ALN-EXP-010/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train) | Chỉ số chính theo E10: **không áp dụng**, vì đây là thống kê mô tả, không có model và không có dự đoán
Nguồn ý kiến: Andy tin #96–#103 · [ALN-CONS-004](../../docs/records/consultations/ALN-CONS-004_20261029_CONSULTATION_REPORT_PILOT_GROK_GPT_GROUP_EDA.md) (PILOT lần 2 · Grok · GPT đề xuất "EXP-000A")

## 1. Mục tiêu
EXP-000 đếm theo **ảnh / khung**. Sau đó Andy cùng PILOT, Grok và GPT xem ảnh và chỉ ra rằng đơn vị độc lập của Hydro là **nhóm vết** (`anomaly_id`, tức một chỗ hỏng thật):
- một nhóm vết có thể có nhiều khung, nhiều lượt quay (cáp xoay / xoắn nên cùng vết trông khác nhau), nhiều box và nhiều lớp;
- trong **một** lượt, các khung liền nhau gần như chỉ dịch ngang.

Muốn chốt **FID-001 (chia gold Hydro)** và đặt đầu vào cho **EXP-001 (thu gọn khung)** thì phải có thống kê **theo nhóm**. Câu hỏi:
- **S1 Độ phức tạp nhóm:** mỗi nhóm mấy lớp (1 / 2 / 3+; trung bình, trung vị, P90, max); những lớp nào hay đi chung (ma trận đồng xuất hiện); danh sách nhóm nhiều lớp.
- **S2 Box / nhóm:** min, trung vị, trung bình, P75, P90, max; theo lớp và theo cáp. **Tách box thành 3 nguồn:**
  - (a) cùng vết được vẽ trên nhiều khung / lượt;
  - (b) nhiều lớp trên cùng chỗ hỏng;
  - (c) cùng lớp, cùng khung nhưng vẽ thành nhiều box.
- **S3 Khung / lượt:** bảng nhóm × video (mặt + lượt). Phân bố khung / lượt. Tỉ lệ nhóm có 1 / 2 / 3+ lượt. Lớp nào hay xuất hiện ở lượt nào.
- **S4 Giống nhau trong lượt và giữa lượt:** vùng quanh box của khung liền nhau **cùng lượt** so với khung **khác lượt** của cùng nhóm, cùng lớp.
- **S5 Số nhóm độc lập theo lớp:** khung · box · **số nhóm** · nhóm chỉ có ở 1 lượt hay nhiều lượt · theo cáp. Đây là "sức mạnh thật" của từng lớp.
- **S6 Đóng góp từng lượt:** mỗi (nhóm, lớp) ở từng lượt thấy **rõ / một phần / rất nhỏ / không có**; lớp nào chỉ thấy ở 1 lượt.
- **S7 Độ nhạy split:**
  - nhóm vết nào **phải đi chung** một phía vì có chung khung, hoặc nằm cạnh nhau trong cùng video;
  - độ nhạy theo vùng đệm;
  - phụ thuộc theo cáp;
  - so 3 phương án chia: holdout theo cụm · k-fold theo cụm · giữ 1 cáp làm test, mỗi phương án có số nhóm từng lớp, KTC và số box train phải bỏ vì vùng đệm.
- **L1–L3 LineVue** (Andy tin #103):
  - L1 độ dài cụm anomaly (số ảnh, số khung);
  - L2 độ dài đoạn good liên tiếp (số ảnh, số khung);
  - L3 khoảng giữa hai cụm liền nhau, khoảng đó có ảnh good chen vào hay không.

**Bổ sung v0.3 — làm đủ mọi đề xuất GPT** (Andy tin #120 "làm hết các đề xuất của gpt xem lại kỹ tư vấn"; rà từng dòng `ALN-CONS-004/goc/gpt_group_eda_20261029.md`):
- **S1+** phân bố số lớp / nhóm **theo từng lớp chính** (trong các nhóm có lớp X, bao nhiêu nhóm 1 / 2 / 3 lớp).
- **S3+** số **khung không có box của nhóm nhưng nằm trong khoảng theo dõi** của nhóm ở từng video (khung đầu → khung cuối).
- **S4+** thêm 4 phép đo cho cả cặp trong lượt và cặp giữa lượt:
  - SSIM **sau khi căn chỉnh** (dịch crop b về a bằng tương quan pha);
  - **độ giống đặc trưng** (ORB, tỉ lệ cặp điểm khớp qua kiểm tỉ lệ Lowe 0,75);
  - **tỉ lệ cỡ box** b / a;
  - **vị trí tương đối của tâm box trong dải cáp** (0 = mép trên, 1 = mép dưới; dải cáp đo cục bộ quanh box bằng độ sáng như EXP-000, V3).
- **S6+** số (nhóm, lớp) có **ít nhất một lượt "rõ" và ít nhất một lượt "rất nhỏ" hoặc "không có"**.
- **S7+** tầng **lượt / phiên quay** (theo lượt 01 / 02 / 03: số box, số nhóm, phân bố lớp, cỡ box trung vị), và **điều kiện ảnh** theo từng video / cáp / lượt (độ sáng, độ nét Laplacian, bề rộng dải cáp; mẫu 40 khung / video, seed cố định).
- **S8 thu gọn khung F0 / F1 / F2** (GPT §3), **chỉ so sánh, không chọn**:
  - **F0** giữ mọi khung có box.
  - **F1** giữ 1 khung / (nhóm, video): khung có tổng diện tích box của nhóm lớn nhất; box chạm mép ảnh tính nửa; hoà thì lấy khung nét hơn trong vùng box.
  - **F2** thêm 1 khung **bổ sung thông tin**: ưu tiên khung có lớp mà khung F1 chưa có; nếu không có, chọn trong các khung còn thấy rõ (diện tích ≥ 0,5 lần lớn nhất) khung khác F1 nhiều nhất theo dHash vùng quanh vết.
  - Báo đủ 6 tiêu chí của GPT cho từng phương án: phủ nhóm · phủ lớp (nhóm, lớp) · phủ box · phủ lượt (nhóm, video) · đa dạng hình ảnh (Hamming trung bình giữa các khung giữ của cùng nhóm) · mức giảm khung.
  - Xuất `thinning_candidates.csv` có ánh xạ từ khung đại diện về nhóm, video và mọi khung / box mà nó thay thế.
  - **Quyết định số khung / lượt vẫn là của EXP-001** với luật thắng riêng (phủ vết ≥ 99 % / 100 %, giảm ≥ 50 %); S8 chỉ cung cấp số.
- **Không làm được:** "đặc trưng" bằng model học sâu (chưa có model trích đặc trưng trong dự án). Dùng ORB thay thế, đúng ý GPT "nếu có phương pháp phù hợp". Không có "IoU mask" vì GPT không đề xuất (đó là ý của Grok).
- **Ghi lại để không suy diễn quá:** 4 đơn vị đếm (khung · box · nhóm · cặp nhóm–lớp); 193 nhóm **chưa chứng minh** độc lập về vật lý; 7 quyết định **chưa được chốt** theo GPT §6 (1 hay 2 khung / lượt · tỉ lệ thu gọn · tỉ lệ train / val / test · 193 nhóm có đủ cho 7 lớp không · gộp nhóm vì giống · bỏ lượt A02 / A03 · coi 236 cặp là 236 mẫu).

**Giới hạn đã biết:**
- `anomaly_id` do chuyên gia gán. Thí nghiệm này **không chứng minh** 193 nhóm độc lập về vật lý hay về điều kiện quay (GPT §1). S7 chỉ đo các ràng buộc thấy được: chung khung, cạnh nhau, cùng cáp.
- LineVue **không có box**. Cụm suy ra từ thư mục `anomaly` / `good` của khách, không phải đáp án (SRS-DATA-014).

**Công khai về quy trình:** trước khi có README này, Claude đã chạy một bản phân tích thăm dò trong `experiments/ALN-EXP-000_20261029_EDA_0/bo_sung/phan_tich_split.py`. Đây là lỗi quy trình, ghi ở CA-003. Vì vậy Claude **đã thấy** một số con số: 114 cụm chung khung, độ nhạy vùng đệm, holdout 20 % và S4.
- Các con số đó **không dùng làm kết quả**, chỉ coi là thử khô.
- Để tránh chỉnh luật theo số đã thấy, **ngưỡng vùng đệm và cỡ test ở §2 do Andy chốt**, không do Claude chọn.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy, không sửa sau)
Đây là thống kê mô tả, không có "model thắng". Chấm **từng mục** và chấm **cả lượt**.
| Tiêu chí | Ngưỡng / luật | Đơn vị đếm |
|---|---|---|
| T1 Đối chiếu | Phải khớp đúng. Hydro: 4.798 khung · 2.639 khung có box · 3.864 box · **193 nhóm** · **236 cặp (nhóm, lớp)** · 7 lớp · 5 nhóm có cả mặt A và B. LineVue: 2.241 ảnh · 107 cụm @ 30. Số nào lệch → KHÔNG ĐẠT tới khi giải thích được | khung / box / nhóm / cụm |
| T2 S1 + S5 | Có bảng nhóm theo lớp (theo cáp, 1 lượt hay nhiều lượt), phân bố số lớp / nhóm, ma trận đồng xuất hiện. Đánh dấu lớp có **< 30 nhóm** là "chưa đủ kết luận" (QĐ 11) | nhóm · cặp (nhóm, lớp) |
| T3 S2 | Có thống kê box / nhóm, cộng thêm phần tách 3 nguồn (a) / (b) / (c). Kiểm tổng: số box = Σ(khung, lớp) + số box cùng lớp dư (c). Không khớp → KHÔNG ĐẠT | box |
| T4 S3 + S6 | Có bảng nhóm × video và bảng (nhóm, lớp) × lượt với mức thấy. Mức thấy được định nghĩa theo diện tích box trung vị của lượt chia cho lượt lớn nhất của cùng (nhóm, lớp): **rõ ≥ 0,5 · một phần 0,2–0,5 · rất nhỏ < 0,2 · không có**. Đây là ngưỡng mô tả, không dùng để loại ảnh | (nhóm, lớp, video) |
| T5 S4 | **Chỉ báo số, không có ngưỡng đạt.** Lấy crop quanh box (giãn 1,5 lần, cộng 16 px), đưa về 64 × 64 xám, rồi tính: Hamming dHash 64 bit · SSIM · đỉnh tương quan pha. Cặp so sánh: khung liền nhau cùng lượt, và khung giữa của hai lượt khác nhau (cùng nhóm, cùng lớp). Báo phân bố của từng loại cặp. **Không** kết luận "trùng" bằng một ngưỡng duy nhất (GPT S4) | cặp crop |
| T6 S7 | Báo đủ ba phần: (1) cụm chung khung, gồm số cụm, cụm lớn nhất, nhóm đứng riêng; (2) độ nhạy vùng đệm 0 / 3 / 6 / 9 / 15 / 30 khung; (3) ba phương án chia, mỗi phương án có số nhóm từng lớp ở phía chấm, KTC Wilson (giả định recall 0,7) và số box train phải bỏ vì vùng đệm. Tham số **Andy đã chốt (tin #118, ALN-CONS-004 §4):** gộp cụm theo **chung khung** (vùng đệm gộp = 0), và **bỏ khỏi train mọi khung nằm trong ±15 khung** (cùng video) quanh nhóm ở phía chấm · tỉ lệ holdout = **20 %** · k = **5** | nhóm · cụm |
| T7 Luật đề xuất cho FID-001 (viết trước, máy chỉ áp) | **R1** Đơn vị chia = cụm nhóm có chung ≥ 1 khung (bắt buộc). **R2** Lớp nào có **< 10 nhóm** ở phía chấm thì ghi "không kết luận được theo lớp ở phương án này". **R3** Nếu holdout làm **≥ 4 / 7 lớp** rơi vào R2 → đề xuất **k-fold theo cụm** cho phần chấm phát triển, holdout chỉ báo số **tổng**. **R4** Giữ 1 cáp làm test chỉ đề xuất khi **mọi lớp** có ≥ 10 nhóm ở cáp đó. Kết quả T7 là **đề xuất**; FID-001 chốt sau khi Andy duyệt | lớp · nhóm |
| T9 Bổ sung v0.3 (S1+ · S3+ · S4+ · S6+ · S7+ · S8) | **Chỉ báo số, không có ngưỡng đạt** (mô tả). Riêng **S8** phải kiểm hai điều: phủ nhóm = 100 % và phủ lượt (nhóm, video) = 100 % với F1 và F2 (theo cách xây). Không đạt → lỗi code, KHÔNG ĐẠT | như từng mục |
| T8 L1–L3 LineVue | Có phân bố độ dài cụm (ảnh, khung), độ dài đoạn good (ảnh, khung), khoảng giữa cụm kèm cờ "có good chen giữa"; báo theo từng video. Đánh dấu video chỉ có anomaly / chỉ có good | cụm · đoạn good · ảnh |
| **Cả lượt** | **ĐẠT** = T1 khớp, và T2…T9 đều có số, có tệp đầu ra. **KHÔNG ĐẠT** = T1 lệch không giải thích được, kiểm tổng T3 sai, hoặc script lỗi | — |

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | nhóm (cáp, `anomaly_id`) · cặp (nhóm, lớp) · box · (nhóm, lớp, video). Box nhỏ: **báo** tỉ lệ box có cạnh ngắn < 32 px theo lớp, không loại box nào |
| Cách ghép + chỉ số E10 (BH-M2) | không áp dụng, vì không ghép dự đoán với đáp án |
| IoU + lý do theo cỡ box (BH-M3) | không áp dụng; S6 **báo** độ lệch cỡ box giữa các lượt làm đầu vào cho FID-000 (Q6, box mảnh / box ở mép) |
| Nguồn gốc thước (BH-M4) | nhãn chuyên gia Hydro-Québec (`cable_*.json`, ALN-DS-002). LineVue chỉ có cờ thư mục của khách |
| Luật kết luận 3 trạng thái + KTC (BH-M5) | bảng §2. KTC Wilson chỉ để minh hoạ cỡ mẫu phía chấm (R2), không phải kết quả model |
| Chọn cấu hình trên tập nào; holdout đọc mấy lần (BH-M7 / M8) | chưa có holdout thật. S7 chỉ **mô phỏng** cách chia trên nhãn, không có model. Rủi ro đã thấy số thử khô: ghi ở §1; vùng đệm và tỉ lệ do Andy chốt |
| Giao nhau train ↔ kiểm theo video + nhóm = 0 (BH-D3 / M9) | S7 **kiểm**: mỗi phương án phải có 0 khung dùng chung giữa hai phía, sau khi bỏ khung trong vùng đệm |
| Thử khô (BH-P3) | `--limit-groups 20` trước khi chạy hết; ghi `runs/ALN-EXP-010/dry/` |
| Số trích từ EXP khác (BH-R8, E14) | EXP-000 v1.0 lượt chính thức (T1 / T3) · Tin #94–#102 (V0, đếm trong phiên); số thử khô từ `bo_sung/phan_tich_split.py` **không trích** |

## 3. Cách chạy
- **Dữ liệu (chỉ đọc):** `data/raw/cableinspect_ad/` (ALN-DS-002: `cable_{1,2,3}.json` + ảnh) · `data/raw/linevue/` (ALN-DS-003). Trước khi chạy: `python scripts/data_table.py --check` phải ra 0 biến động.
- **Model:** không. **GPU:** không. **Chi phí:** 0 USD · 0 giờ Andy. Phần đọc ảnh chỉ có ở S4 (khoảng 3.300 crop).
- **Script:** `group_eda.py` **viết mới** sau khi README được duyệt. Chỉ dùng lại các hàm đã qua EXP-000 (`eda0.py`): tách tên tệp, luật cụm, `dhash`. Bản thăm dò ở EXP-000/bo_sung không được chạy làm kết quả.
- **Tham số:** `config.yaml` gồm seed `20261029`, vùng đệm, tỉ lệ holdout, k, ngưỡng mức thấy (S6), cỡ crop (S4), số lần tìm phương án chia.
- **Đầu ra (`results/`):** `group_summary.csv` (mỗi nhóm 1 dòng) · `group_class_matrix.csv` · `group_complexity.json` · `boxes_per_group.json` (có phần tách 3 nguồn) · `frames_per_pass.csv` · `pass_visibility.csv` · `similarity_analysis.json` · `split_candidates.csv` (nhóm → cụm → holdout / fold / cáp) · `split_sensitivity.json` · `linevue_cluster_gap.csv` · `similarity_pairs.csv` · `khung_trong_khoang.csv` (S3+) · `dieu_kien_anh.csv` (S7+) · `thinning_candidates.csv` + `thinning_compare.json` (S8) · `KET_QUA_EXP010.xlsx` (gom các bảng trên cho Andy đọc) · `RUN_INFO.json`.
- **Hình (`figs/`):** chỉ vẽ hình **trả lời được một câu hỏi**. Tiêu đề là câu hỏi, cột theo số nguyên, ghi rõ đơn vị, dưới hình có một dòng "→ hệ quả cho FID / EXP nào" (bài học Tin #91). Gồm: lớp / nhóm · box / nhóm · khung / lượt · S4 trong lượt so với giữa lượt · nhóm theo lớp × cáp · độ nhạy vùng đệm · độ dài cụm và đoạn good của LineVue.

## 4. Kết quả
**Lượt chính thức:** 2026-10-30 01:30–01:34 UTC, khoảng 3,5 phút, exit 0. Xem [RUN_INFO.json](RUN_INFO.json): commit `a7d384a`, **`git_dirty: true`**, vì code và README chưa commit (Andy chưa cho commit, N7 chưa chặn). Mã chạy = `group_eda.py` + `config.yaml` trong thư mục này. Trước đó có 2 lượt **thử khô** `--limit-groups 20` (v0.2 và v0.3, ghi ở `runs/ALN-EXP-010/dry/`, không tính). Mọi số dưới đây là **V0** (đếm trên `data/raw`), trừ chỗ ghi V3. Bảng đầy đủ nằm trong [KET_QUA_EXP010.xlsx](results/KET_QUA_EXP010.xlsx).

**T1 đối chiếu — 9 / 9 khớp** ([results/summary.json](results/summary.json)): Hydro 4.798 khung · 2.639 khung có box · 3.864 box · 193 nhóm · 236 cặp (nhóm, lớp) · 7 lớp · 5 nhóm ở cả 2 mặt; LineVue 2.241 ảnh · 107 cụm.

**S1 độ phức tạp nhóm** ([group_complexity.json](results/group_complexity.json), [group_class_matrix.csv](results/group_class_matrix.csv)):
- Số lớp / nhóm: **1 lớp: 156 · 2 lớp: 31 · 3 lớp: 6**. Trung vị 1, P90 2, max 3. Lượt gán lớp thêm = 43, đến từ **37 nhóm** nhiều lớp.
- S1+ theo lớp chính: **welded strand gần như luôn đi kèm lớp khác** (2 nhóm chỉ welded · 11 nhóm 2 lớp · 4 nhóm 3 lớp). Spaced strand 47 / 28 / 6 · broken 17 / 9 / 5. Deposit (36 / 3) và long scratch (22 / 2) hầu như đứng riêng.

![S1](figs/s1_lop_moi_nhom.png)

**S2 box / nhóm** ([boxes_per_group.json](results/boxes_per_group.json)):
- Box / nhóm: min 1 · trung vị 15 · trung bình 20,0 · P75 23 · P90 36 · max 116. Theo cáp, trung vị: C1 20,5 · C2 13 · C3 16.
- **Tách 3 nguồn, kiểm tổng khớp:** 3.864 = **3.290** cặp (nhóm, khung) + **489** do nhiều lớp + **85** box cùng lớp bị tách.
- Ghi chú: Tin #94 đếm "34 ca" là số (khung, nhóm) mà *mọi* box cùng lớp. Số 85 ở đây đếm *mọi* box cùng lớp thừa, kể cả trong ca có lớp khác đi kèm.

![S2](figs/s2_box_moi_nhom.png)

**S3 khung / lượt** ([frames_per_pass.csv](results/frames_per_pass.csv)):
- Khung / (nhóm, video): trung vị **5** · P75 7 · P90 11 · max 43.
- Số lượt / nhóm: 1 lượt: 35 · 2 lượt: 28 · **3 lượt: 130**. Số video / nhóm: 1: 35 · 2: 28 · 3: 125 · 4: 1 · 6: 4.
- Lớp hiện đều ở cả 3 lượt; ví dụ spaced strand có 55 / 66 / 62 nhóm ở lượt 01 / 02 / 03.
- **S3+ khung trống trong khoảng theo dõi** ([khung_trong_khoang.csv](results/khung_trong_khoang.csv)): chỉ **6 / 494** cặp (nhóm, video) có khung trống, tổng 39 khung, trong đó 32 là khung sạch. Vậy chuyên gia **vẽ liên tục**, gần như không bỏ khung giữa chừng.

![S3](figs/s3_khung_moi_luot.png)

**S4 trong lượt và giữa lượt** ([similarity_analysis.json](results/similarity_analysis.json), [similarity_pairs.csv](results/similarity_pairs.csv)). Bảng ghi trung vị:
| Chỉ số | Trong lượt (3.186 cặp khung liền nhau) | Giữa lượt (566 cặp) | Nghĩa |
|---|---|---|---|
| Hamming dHash (nhỏ = giống) | 18 | 26 | giữa lượt khác hơn |
| SSIM | 0,54 | 0,36 | |
| SSIM sau căn chỉnh | **0,66** | **0,33** | căn chỉnh giúp cặp trong lượt (chỉ dịch ngang), không giúp cặp giữa lượt (hình dạng khác) |
| Đỉnh tương quan pha | 0,53 | 0,29 | |
| ORB, tỉ lệ khớp | 0,20 | 0,09 | |
| Tỉ lệ cỡ box b / a | 1,00 | 0,95 | |
| Lệch vị trí trong dải cáp (0–1, V3) | **0,04** | **0,31** | giữa các lượt vết **đổi chỗ trên mặt cắt cáp** (cáp xoay) |

Cả 7 chỉ số đều cùng chiều: **trong một lượt các khung gần giống nhau; giữa các lượt cùng vết trông khác hẳn.**

![S4](figs/s4_trong_vs_giua_luot.png)

**S5 nhóm độc lập theo lớp** ([s5_nhom_theo_lop.csv](results/s5_nhom_theo_lop.csv)):
| Lớp | Khung | Box | **Nhóm** | 1 lượt | Nhiều lượt | C1 / C2 / C3 | Nhóm nhiều lớp | |
|---|---|---|---|---|---|---|---|---|
| spaced strand | 1.249 | 1.309 | **81** | 21 | 60 | 42 / 28 / 11 | 34 | |
| deposit | 542 | 610 | **39** | 3 | 36 | 14 / 9 / 16 | 3 | |
| broken strand | 492 | 580 | **31** | 12 | 19 | 12 / 11 / 8 | 14 | |
| crushed | 385 | 399 | **29** | 6 | 23 | 12 / 6 / 11 | 7 | ⚠️ < 30 |
| long scratch | 419 | 515 | **24** | 1 | 23 | 7 / 8 / 9 | 2 | ⚠️ |
| welded strand | 288 | 288 | **17** | 0 | 17 | 6 / 7 / 4 | 15 | ⚠️ |
| bent strand | 163 | 163 | **15** | 5 | 10 | 3 / 8 / 4 | 5 | ⚠️ |

![S5](figs/s5_nhom_theo_lop_cap.png)

**S6 đóng góp từng lượt** ([pass_visibility.csv](results/pass_visibility.csv)):
- (nhóm, lớp, video): rõ 509 · một phần 77 · rất nhỏ 7 · không có 46.
- **34 / 236** cặp (nhóm, lớp) có một lượt thấy **rõ** và một lượt **rất nhỏ hoặc không thấy**.
- **13** cặp (nhóm, lớp) chỉ thấy ở 1 video, dù nhóm đó có mặt ở nhiều video. Lớp đó sẽ mất nếu bỏ đúng lượt ấy.

**S7 độ nhạy split** ([split_sensitivity.json](results/split_sensitivity.json), [split_candidates.csv](results/split_candidates.csv)):
- **Cụm chung khung (R1): 114 cụm**, cụm lớn nhất 9 nhóm, 74 nhóm đứng riêng.
- Gộp thêm theo vùng đệm: 105 / 90 / 68 / 41 / **8** cụm ở vùng đệm 3 / 6 / 9 / 15 / 30 khung. Ở vùng đệm 30, cụm lớn nhất chiếm 31 % số nhóm, nên không gộp kiểu này (đúng quyết định của Andy).

| Phương án | Nhóm chấm | bent · broken · crushed · deposit · long sc. · spaced · welded | Box train bỏ (±15 khung) | Khung dùng chung |
|---|---|---|---|---|
| Holdout 20 % theo cụm | 39 | 3 · 7 · 6 · 7 · 6 · 16 · 3 | 227 (+ 548 khung sạch) | **0** |
| 5-fold theo cụm (mỗi fold) | 38–39 | 3 · 6–7 · 5–6 · 7–8 · 4–5 · 16–17 · 3–4 | 204–254 | **0** |
| 5-fold **gộp** (mỗi nhóm chấm 1 lần) | 193 | 15 · 31 · 29 · 39 · 24 · 81 · 17, KTC ± 0,21 · 0,15 · 0,16 · 0,14 · 0,17 · 0,10 · 0,20 | — | — |
| Giữ cáp 1 / 2 / 3 làm test | 76 / 66 / 51 | ít nhất 3 / 5 / 4 lớp có < 10 nhóm | 0 | 0 |

- **Tầng lượt (S7+):** lượt 03 có **1.811 box**, so với 976 ở lượt 01 và 1.077 ở lượt 02. Lý do: hai video `C01_A03` / `C01_B03` lấy **mọi khung**, không lấy 1 / 3 như các video khác (EXP-000). Lượt 03 cũng có độ nét box trung vị thấp nhất (7.419, so với 10.287 / 9.539). Vậy đếm theo box sẽ bị lượt 03 chi phối.
- ⚠️ **Đính chính v1.3 (CA-007, 2026-10-30): số độ nét, độ sáng, bề rộng dải của cáp 2 dưới đây là SAI ĐO** — `cable_band` rơi vào nền xanh (y = 4–303) hoặc sai trục (76 / 240 khung rộng ngoài 200–420 px). Giữ nguyên số gốc để truy vết, **không dùng**; đo lại ở ALN-EXP-012.
- **Điều kiện ảnh theo cáp (S7+, mẫu 40 khung / video):** **cáp 2 khác hẳn**. Độ nét trung vị trong dải cáp: **C2 524**, so với C1 6.547 và C3 12.525. C2 cũng sáng hơn (146, so với 114 / 121) và dải cáp rộng hơn (312, so với 289 / 260 px). Giữa các lượt 01 / 02 / 03 thì gần như không khác (sáng ~121 · nét 6.200–7.100 · dải 283–288). → **Có phụ thuộc theo cáp** (GPT S7). Phải báo kết quả theo cáp; một model có thể tốt ở C1 / C3 mà kém ở C2.

![S7](figs/s7_vung_dem.png)

**S8 thu gọn khung F0 / F1 / F2, chỉ so sánh** ([thinning_compare.json](results/thinning_compare.json), [thinning_candidates.csv](results/thinning_candidates.csv)):
| Phương án | Khung giữ | Giảm khung | Phủ nhóm | Phủ (nhóm, lớp) | Phủ box | Phủ (nhóm, video) | Đa dạng (Hamming tb) |
|---|---|---|---|---|---|---|---|
| F0 giữ hết | 2.639 | 0 % | 100 % | 100 % | 100 % | 100 % | 28,0 |
| F1 1 khung / lượt | **481** | **82 %** | 100 % | **99,2 %** (mất 2 cặp) | 20,9 % | 100 % | 24,3 |
| F2 2 khung / lượt | **924** | **65 %** | 100 % | **100 %** | 38,5 % | 100 % | 29,0 |
T9: phủ nhóm và phủ (nhóm, video) = 100 % với F1 và F2 → **đạt**. F2 giữ lại mọi lớp với mức đa dạng ngang F0, chỉ dùng 35 % số khung.

![S8](figs/s8_f0_f1_f2.png)

**T7 áp luật** (máy áp luật viết trước):
- **R1:** chia theo 114 cụm chung khung.
- **R2:** holdout 20 % làm **6 / 7 lớp** có < 10 nhóm ở phía chấm.
- **R3:** vì vậy **đề xuất k-fold theo cụm** cho phần chấm phát triển; holdout chỉ báo số tổng.
- **R4:** không cáp nào đủ ≥ 10 nhóm cho mọi lớp → không giữ 1 cáp làm test.

**L1–L3 LineVue** ([linevue_cluster_gap.csv](results/linevue_cluster_gap.csv)), bỏ `old_defect_folder`:
- **Cụm anomaly:** trung vị **10 ảnh**, trải **57 khung** (P90 21 ảnh / 123 khung, max 47 / 258).
- **Đoạn good liên tiếp:** chỉ có 36 đoạn, trung vị 23 ảnh nhưng trải **2.349 khung** (P90 21.960). Ảnh good thưa hơn ảnh anomaly rất nhiều.
- **Khoảng giữa 2 cụm liền nhau:** trung vị **3.194 khung** (min 31, P90 16.146). **Chỉ 22 / 94 khoảng có ảnh good chen giữa.**

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
**ĐẠT** (theo luật cả lượt §2): T1 khớp 9 / 9 · kiểm tổng T3 đúng · T2, T4–T6, T8 có số và có tệp · T9 S8 phủ 100 % · T7 áp xong luật.

**Hệ quả:**
- **FID-001 (split Hydro):**
  - Đơn vị chia = **cụm nhóm chung khung** (114 cụm).
  - Bỏ khung train trong ±15 khung quanh nhóm chấm, tốn khoảng 200–250 box train mỗi fold.
  - Phần chấm phát triển = **5-fold theo cụm**, vì R3: holdout 20 % để 6 / 7 lớp dưới 10 nhóm.
  - Muốn có holdout khoá thì chỉ dùng cho **số tổng**.
  - **Báo kết quả theo cáp** (~~vì C2 mờ hơn khoảng 10–20 lần~~ — lý do này sai đo, CA-007; vẫn báo theo cáp vì 3 cáp là 3 buổi khác nhau).
- **FID-000 (thước đo):**
  - Chấm theo **nhóm / cặp (nhóm, lớp)**, không theo box: box / nhóm lệch mạnh (trung vị 15, P90 36, max 116), và lượt 03 có gần gấp đôi box.
  - Welded strand gần như luôn đi kèm lớp khác, nên kết quả theo lớp của nó không độc lập.
  - Thêm khối báo theo cáp.
- **EXP-001 (thu gọn khung):**
  - S4 xác nhận: khung **trong** một lượt lặp nhiều, còn **các lượt khác nhau mang hình khác** (vết đổi chỗ trên mặt cắt cáp).
  - S6: 34 cặp (nhóm, lớp) chỉ thấy rõ ở một lượt, 13 cặp chỉ thấy ở 1 video.
  - → **Giữ mọi lượt, chỉ thu gọn trong lượt.**
  - S8: F2 (2 khung / lượt) giữ 100 % (nhóm, lớp) với 35 % số khung; F1 mất 2 cặp. EXP-001 chốt bằng luật thắng của nó.
- **FID-002 (LineVue):** cụm anomaly LineVue ngắn (khoảng 10 ảnh / 57 khung) nhưng cách nhau rất xa (khoảng 3.200 khung), và chỉ 22 / 94 khoảng có ảnh good. Vậy phần lớn LineVue **chưa có ảnh cáp sạch giữa các cụm** để làm mẫu âm. Đây cũng là đầu vào cho EXP-011 (khung trùng nội dung).

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Vì sao một EXP mới thay vì sửa EXP-000:** EXP-000 đã DONE với kế hoạch được duyệt. Thêm câu hỏi mới sau khi có kết quả thì phải là một EXP mới (AIMS E4). GPT gọi là "EXP-000A"; theo cách đánh số của dự án thì đây là EXP-010, số kế tiếp chưa dùng.
- **Không chọn:** (a) ~~chạy F0 / F1 / F2 ở đây~~ — v0.3 đã thêm S8 theo Andy tin #120, nhưng chỉ so sánh; EXP-001 vẫn chọn · (b) chia theo cáp làm mặc định, vì chỉ có 3 cáp nên phía chấm sẽ nhỏ và lệch lớp (GPT S7), ở đây chỉ báo số làm phương án so sánh · (c) gộp các nhóm chỉ vì crop giống nhau, vì GPT §6 và Grok đều khuyên chưa làm.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.3 | 2026-10-30 | Đính chính S7+ (CA-007): số điều kiện ảnh cáp 2 sai đo do `cable_band` rơi vào nền; giữ số gốc, không dùng |
| v1.2 DONE | 2026-10-29 | **Phụ lục sau GPT đánh giá** ([ALN-CONS-005](../../docs/records/consultations/ALN-CONS-005_20261029_CONSULTATION_REPORT_PILOT_DANH_GIA_EXP010.md)), lượt chính thức giữ nguyên. `kiem_ro_ri.py` → [leak_check.csv](results/leak_check.csv) / `.json`: 9 / 9 phương án PASS (0 nhóm và 0 khung ở cả hai phía; 0 / 114 cụm bị tách; 158 nhóm nhiều video luôn đi chung). Phạm vi F0 = 2.639 khung có box + 2.159 khung sạch = 4.798. Phân biệt chia theo nhóm (không bao giờ cắt) với chia theo cụm (đơn vị gán) · F2 chỉ là ứng viên chính (box 38,5 %) · 114 / 193 không phải mẫu độc lập. Báo cáo Word [v1.2](ALN-EXP-010_20261029_GROUP_EDA_v1.2.docx) |
| v1.1 DONE | 2026-10-29 | **Báo cáo Word tiếng Anh** [ALN-EXP-010_20261029_GROUP_EDA_v1.1.docx](ALN-EXP-010_20261029_GROUP_EDA_v1.1.docx) (Andy tin #121: mục đích · kết quả · hình · phân tích · đề xuất; QĐ 21 tiếng Anh) sinh bằng `bao_cao_docx.py` · **vẽ lại mọi hình bằng tiếng Anh** từ kết quả chính thức (`ve_hinh_bo_sung.py`, không tính lại thống kê) · thêm 3 hình: LineVue L1–L3 [lv_cum_va_khoang.png](figs/lv_cum_va_khoang.png) (có trong kế hoạch §3 nhưng lượt chính thức sót) · S6 [s6_muc_thay_theo_lop.png](figs/s6_muc_thay_theo_lop.png) · ví dụ 3 lượt [vi_du_C2_040_00_3_luot.png](figs/vi_du_C2_040_00_3_luot.png) |
| v1.0 DONE | 2026-10-29 | Chạy chính thức (`run_exp.py`, ~3,5 phút, exit 0, `git_dirty: true`) → **ĐẠT**: T1 9 / 9 · S2 kiểm tổng đúng · 114 cụm chung khung · R3 → 5-fold theo cụm · cáp 2 mờ hơn ~10–20× · trong lượt lặp, giữa lượt khác (7 chỉ số) · F2 giữ 100 % (nhóm, lớp) với 35 % khung. Thử khô ×2 (v0.2, v0.3) |
| v0.3 APPROVED | 2026-10-29 | **Andy tin #120 "làm hết các đề xuất của gpt xem lại kỹ tư vấn"** (thay cho duyệt lại): thêm S1+ · S3+ · S4+ (SSIM sau căn chỉnh, ORB, tỉ lệ cỡ, vị trí trong dải cáp) · S6+ · S7+ (tầng lượt + điều kiện ảnh) · S8 F0 / F1 / F2 (chỉ so sánh) + T9. Bản v0.2 chưa chạy chính thức (chỉ thử khô 20 nhóm) |
| v0.2 APPROVED | 2026-10-29 | **Andy duyệt** (tin #118 "bổ sung luôn các phần ở trên vào đây duyệt luôn để làm thử nghiệm", qua ALN-CONS-004 v0.3 §4): vùng đệm (gộp theo chung khung + bỏ khung train ±15 khung quanh nhóm chấm) · holdout 20 % · k = 5 · không gửi phiếu. Kế hoạch + tiêu chí chốt, không sửa sau |
| v0.1 | 2026-10-29 | Kế hoạch (Andy tin #103 "phân tích chuyên sâu … 7 mục" + "LineVue cluster length · good-gap length" + "viết exp khảo sát phải có phương án trước khi làm"); gộp PILOT S1–S5, Grok, GPT S1–S7 (ALN-CONS-004) |
