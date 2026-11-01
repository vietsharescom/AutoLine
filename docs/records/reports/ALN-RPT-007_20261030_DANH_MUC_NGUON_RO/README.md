# ALN-RPT-007 — Danh mục đủ các nguồn rò dữ liệu tiềm năng (trước khi chia Hydro + dựng gold LineVue)
ID: ALN-RPT-007 | Version: v2.4 | Status: APPROVED | Date: 2026-10-31
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-009
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Căn cứ:
- Andy Tin #189 *"trước khi split data thường thì có khảo sát dataset eda và autoline đã và đang làm. Và nhằm hạn chế leak thì cần list tất cả risk potential có khá năng leak. nhưng dự án chưa thấy list all. chỉ đề cập vài vấn đề. tôi muốn phải có báo cáo này xem phần thảo luận trong file này …\ALN-REF-010\CHAT_NHAM_LVL_20261030_CHO_AUTOLINE.md"*.
- QĐ 26 (6): làm báo cáo này trước README EXP-012. Backlog **ALN-046**.
- **v0.2** (Andy Tin #213 *"cập nhật tất cả báo cáo tư vấn đồng thuận cuối cùng vào báo cáo"*) áp đồng thuận của [ALN-CONS-012 v0.3](../../consultations/ALN-CONS-012_20261030_CONSULTATION_REPORT_PHAN_BIEN_RPT007.md) (Copilot · Grok · GPT phản biện v0.1) và [ALN-CONS-010](../../consultations/ALN-CONS-010_20261030_CONSULTATION_REPORT_CHIA_GOLD_HYDRO.md).

> **Vị thế tài liệu (QĐ 27, Andy Tin #215 "đồng ý duyệt trên"; theo GPT, CONS-012):** đây là **danh mục rủi ro chính thức** để thiết kế kiểm soát. Nó **chưa phải bản phát hành phép chia**:
> - không mục nào ở đây chứng minh dữ liệu "sạch rò";
> - **"không phát hiện rò" ≠ "không có rò"** → không bao giờ ghi `LEAK_FREE = TRUE`.

## 0a. Cập nhật sau EXP-012 / EXP-013: phần nào đã bỏ, phần nào giữ (2026-10-30, QĐ 35, 36)
Andy quyết dừng nghiên cứu leak để vào phần chính (Tin #393, #407, #409). **"Bỏ" dưới đây là bỏ nghiên cứu, không phải đã hết rủi ro.**

| Mục | Quyết định | Không làm nữa | Vẫn giữ | Rủi ro còn lại |
|---|---|---|---|---|
| **R08** gần trùng khác vai | **BỎ** (QĐ 35) `ACCEPTED_RISK` | Hash lại 88 ảnh, xem tay 52 ứng viên | 0 trùng sha trên kho (V0) | Có ảnh gần trùng ở 2 vai thì điểm Hydro cao giả; **không kiểm** |
| **R14** thước / dải xanh | **BỎ khảo sát, GIỮ chặn** (QĐ 36) | Xem tay 60 ảnh, tìm dấu trên thân cáp | **Bắt buộc che ở FID-003 trước lần train / VLM đầu** | Thước lộ 26,7 % ảnh (V0), **chưa chặn**; dấu trên thân cáp chưa rõ |
| **R05** khung kề | **BỎ đo cỡ cuối, GIỮ đệm** (QĐ 36) | Đo cỡ đệm cuối ở Bước 2 | Đệm ±0,5 s, cờ `drop` trong tệp khoá | ±0,5 s không chứng minh đủ chặn rò |
| R09 cáp 2 | Chỉ báo cáo | Đo lại chính thức | Báo điểm theo cáp | Số đo mới chưa dùng được, CA-007 mở |

**Đã xong:** R36, R37 (EXP-012 T5a: 2.127 khung sạch, 0 UNKNOWN trong tập âm) · R01–R04 (T2: 44 phép chia, 0 vi phạm) · phép chia khoá `split_hydro_lock.json` sha `774c59f3…`.

**Không đổi:** các mục 🛡️ CODE vẫn nối dần theo đợt B–D, hiện **0 ENFORCED** · R06, R28, R34, R38 làm theo bước tương ứng · R15, R19, R22, R39 để sau · R07, R24 không thể kiểm.

## 0. Bảng hành động ngắn (theo cổng, trong mỗi cổng xếp theo mức hại)
| Cổng | Chặn bước nào | Phải xong | Khảo sát? (QĐ 28 — chỉ khi kết quả đổi việc làm) | Ở đâu |
|---|---|---|---|---|
| **A** | khoá phép chia Hydro (**ALN-028**) | R01–R04 kiểm trên **manifest cuối** · R08 gần trùng toàn bộ · R36 / R37 khung sạch (3 trạng thái, gán theo đoạn) · R05 **phương pháp + cỡ tạm** (QĐ 27: phương án a) · R07 ghi `NOT_AVAILABLE` + giới hạn | **Có — trong EXP-012:** R08 · R14 · R36 / R37 · chi phí R05 · kiểm lại R01–R04 | **EXP-012** (bộ kiểm rò) |
| **B** | dựng gold LineVue + chạy Baseline A | **R23** nguồn gốc checkpoint LVL · **R16 / R17** định danh không mang nhãn / vị trí · **R21** trùng cắt ngang video gold · **R29** gold vẽ độc lập · **R30 / R40** dòng dõi ảnh mẫu · R18 tập 39 ảnh | **XONG 2026-10-30 (§3e):** R23 `ni_09` **NHIỄM** · R21 0 cắt ngang · R18 cùng 39 ảnh. Còn lại (R16, R17, R29, R30) = luật / code | việc mới (chưa mã) + FID-002 / FID-007 |
| **C** | lần train / đánh giá đầu tiên | **R20 / R31** code chặn video gold kể cả dẫn xuất + checkpoint · **R14** dải xanh (kiểm sớm trong EXP-012 vì rẻ) · **R26 / R27** chọn + sổ đọc · R32 / R33 fit theo fold · R06 đóng góp mỗi nhóm · R15 · R19 ablation · R22 · R25 code · R28 · R34 · R35 · R38 · R39 · R09–R13 báo cáo | **Không** — luật / code khi tới bước; R06 đo trong EXP-001; R15 / R19 / R22 / R39 để sau | FID train / FID-005 / EXP-001 |
| **—** | không chặn; ghi giới hạn | R24 phơi nhiễm lúc huấn luyện trước · R10 (3 cáp) | **Không** | báo cáo kết quả |

**Thứ tự viết code chặn** (Copilot + GPT): R20 / R31 → R26 / R27 → R05.

## 1. Mục đích + phạm vi
- **Rò (leak)** = phần chấm "biết trước" điều nó không được biết. Hậu quả: điểm cao giả → chọn sai mô hình.
- Danh mục gồm cả những thứ không phải rò theo nghĩa hẹp nhưng cũng làm kết luận sai. Phân **4 cấp** (đồng thuận Copilot + GPT, CONS-012):
  - **A — rò thật:** phần chấm có thông tin / vật thể đã ở train → điểm **chắc chắn** cao giả nếu xảy ra;
  - **B — rò gần / dấu hiệu tắt:** thông tin liên quan nhãn thấm vào đầu vào hoặc phụ thuộc gần; **có thể** làm điểm lạc quan;
  - **C — bất ổn / lạc quan thống kê:** mất cân bằng, ít mẫu, điều kiện thu → KTC hẹp giả hoặc chọn mô hình "may";
  - **D — bất định nhãn:** nhãn chấm không đủ chắc để nói mô hình đúng hay sai.
- Phạm vi: Hydro CableInspect-AD (5-fold, QĐ 25 / 26) · gold LineVue (holdout khách, SRS-CS-009) · luồng pipeline (cold start → Stage 1 → Stage 2) · dữ liệu / mô hình kế thừa.
- Gom từ:
  - REF-010 (L1–L8 + mô phỏng H4, LVL #2326 — Andy: *"list all những khả năng có thể bị leak trong dataset này"*);
  - CONS-010 (GPT L06–L14, Q9);
  - CONS-012 (phản biện v0.1);
  - REF-007 (bài báo Hydro);
  - EXP-000 / EXP-010 (EDA).
- **Mức bằng chứng:** V0 = đếm / đọc tệp trong phiên 2026-10-30 hoặc kết quả EXP đã DONE · V1 = nguồn chính (bài báo, SRS, QĐ) · V2 = thứ cấp · V3 = giả thuyết, **chưa kiểm**.

## 2. Bằng chứng gốc (vì sao chia ngẫu nhiên không được)
Mô phỏng REF-010 H4 (20 seed, 30 % làm phần chấm; ALN chạy lại, JSON trùng sha → V0):
| Cách chia | % ảnh chấm có vết đã thấy ở train | % vết chấm có khung ở train | % ảnh chấm có khung kề (≤ 3 số khung gốc) ở train |
|---|---|---|---|
| Ngẫu nhiên theo ảnh (70 / 30 thường) | **99,9** | 99,6 | 93,3 |
| Theo vết (`anomaly_id`) | 31,4 | 46,7 | 31,2 |
| **Theo cụm chung khung** | **0** | **0** | **22,5** |

- Chia 70 / 15 / 15 theo ảnh → gần như mọi ảnh chấm đã "thấy" vết ở train.
- Chia theo vết vẫn rò, vì 511 ảnh chứa ≥ 2 vết.
- Chia theo cụm chặn hết rò vết. Phần 22,5 % còn lại là việc của vùng đệm (R05). Con số này chỉ nói "có khung kề ở train", **chưa nói điểm tăng bao nhiêu** (CONS-012).
- Chia theo cụm là **điều kiện cần, không phải điều kiện đủ** (GPT).

Hình minh hoạ "khung dùng chung → cụm" (cụm 4: 000_02 —12 khung— 001_00 —5— 001_01 —5— 001_04): [REF-010 H2](../../references/ALN-REF-010/figs/H2_khung_dung_chung_cum4.png) · rò theo cách chia: [H4](../../references/ALN-REF-010/figs/H4_ro_theo_cach_chia.png).

## 3. Danh mục
**Cột:**
- **Cấp:** A / B / C / D.
- **Hại** = mức hại **nếu xảy ra**, tách khỏi trạng thái: CC cực cao · C cao · V vừa · T thấp.
- **Cổng:** A / B / C / — (xem §0).
- **Trạng thái — 4 tầng** (GPT, CONS-012; sửa lỗi v0.1, CA-006):
  - **DECIDED** = đã có quyết định / luật;
  - **SIMULATED** = đã kiểm trên mô phỏng;
  - **IMPLEMENTED_UNWIRED** = có code + canary, chưa nối vào điểm vào (thêm v1.8, QĐ 30);
  - **ENFORCED** = code đã ngăn vi phạm, đủ 6 điều FID-013 §3.10;
  - **VERIFIED** = đã kiểm trên manifest chính thức;
  - **MỞ** = chưa quyết cách chặn;
  - **CHƯA KIỂM** = chưa biết có hay không;
  - **NOT_AVAILABLE** = không đo được do thiếu dữ liệu.
  
  Hiện **chưa mục nào ENFORCED**.

### 3.1 Cùng vật thể lọt sang hai phía (Hydro)
| Mã | Nguồn rò · cơ chế | Bằng chứng | Biện pháp · kiểm | Cấp | Hại | Cổng | Trạng thái |
|---|---|---|---|---|---|---|---|
| R01 | Cùng vết, khung kề trong một lượt — gần trùng (SSIM căn chỉnh 0,66; chồng ~75–80 %) | V0 EXP-010 S4 · EXP-000 T6; trung vị 15 khung / vết | không tách 1 vết · K1 không vết ở 2 vai | A | CC | A | **SIMULATED** (9 phép chia ứng viên PASS, `EXP-010/results/leak_check.csv`) |
| R02 | Cùng vết, khác lượt quay (130 / 193 vết có cả 3 lượt) | V0 EXP-010 S3 / S4 | như R01 · K1 | A | CC | A | **SIMULATED** |
| R03 | Cùng vết, 2 mặt A / B (5 vết) | V0 EXP-000 T3; V1 bài báo tr. 15–16 | khoá (cáp, `anomaly_id`) gộp 2 mặt · K1 | A | CC | A | **SIMULATED** |
| R04 | Khung dùng chung giữa các vết (511 ảnh ≥ 2 vết) | V0 REF-010 H2 / H4 | cụm chung khung (114 cụm) · K2 không ảnh có box của 2 vai · K3 không cụm bị tách | A | CC | A | **SIMULATED** |
| R05 | Khung kề **khác cụm** / khung sạch kề vùng chấm (cùng đoạn cáp, nền, ánh sáng) | V0 22,5 % (H4) — chưa phải mức tăng điểm | vùng đệm theo **thời gian = số khung gốc / 30 fps, chuẩn hoá trong từng video** (QĐ 26 (3)) · K4 không khung train trong đệm. EXP-012 đo theo từng ngưỡng: số cặp trong đệm · ảnh train bị loại · ảnh chấm bị ảnh hưởng · nhóm / lớp / lượt mất đại diện · độ ổn định khi đổi ngưỡng. **Không chọn đệm chỉ vì giảm rò mạnh nhất** | B | C | A ⚠️ | **DECIDED** (phương pháp); cỡ: chờ Andy §5 câu 2 |
| R06 | Hai video 30 fps (`C01_A03`, `C01_B03`) — mật độ gần trùng ×3. Lượt 03 có 1.811 box, so với 976 / 1.077. **(a)** chỉ số bị nhóm lớn chi phối; **(b)** **huấn luyện** bị nhóm nhiều khung chi phối (đóng góp gradient — GPT) | V0 EXP-000 / EXP-010 S7+; V1 bài báo tr. 4 (30 → 10 fps) | (a) chấm theo nhóm / cặp (nhóm, lớp); (b) đo ảnh / box / tỉ lệ đóng góp mỗi nhóm × lượt; nhánh F0 / F1 / F2 ở **EXP-001** (đã so ở EXP-010 S8). Không bắt buộc về 10 fps; không xoá ảnh nguồn | C | V | C | **MỞ** |
| R07 | Vết gần nhau dọc cáp (khác mã, khác cụm) | **V0: không có metadata vị trí** — `cable_*.json` ảnh chỉ có `file_name`, `date_captured` = 0; box chỉ có `anomaly_id`, `rotation`, `gradation` | ghi `NOT_AVAILABLE` + giới hạn; **không suy vị trí từ `anomaly_id`** hay từ số khung (GPT); giảm thiểu bằng báo theo cáp (R09) | B | V | A (ghi giới hạn) | **NOT_AVAILABLE** |
| R08 | Ảnh trùng / gần trùng **khác vai** | V0 Hydro 0 trùng sha (manifest kho 4.806 tệp); gần trùng chưa đo | hash chính xác + hash cảm nhận trên **toàn bộ**, so sau căn chỉnh cho cặp ứng viên, xem tay mẫu nghi ngờ. Tách 4 loại: trùng · nén / đổi cỡ lại · cắt khác · khung kề (L07 / L08) | B | C | A | trùng y hệt: **VERIFIED** trên manifest kho · gần trùng: **ACCEPTED_RISK** (QĐ 35, không kiểm) |

### 3.2 Điều kiện thu → bất ổn / lạc quan
| Mã | Nguồn · cơ chế | Bằng chứng | Biện pháp · kiểm | Cấp | Hại | Cổng | Trạng thái |
|---|---|---|---|---|---|---|---|
| R09 | Cùng cáp / buổi quay (⚠️ số "cáp 2 mờ" sai đo — CA-007) — fold lệch cáp che chỗ yếu | EXP-010 S7+ ghi C2 524 · C1 6.547 · C3 12.525 — **số C2 SAI** (vùng đo rơi vào nền, CA-007); chưa có số đúng, đo lại ở EXP-012 | phân tầng phụ theo cáp; báo điểm theo cáp **và thành phần cáp của từng fold** (nhóm / lớp / lượt — GPT) | C | C | C | **DECIDED** |
| R10 | 114 cụm ≠ 114 mẫu độc lập; chỉ **3 cáp** | V1 GPT | ghi câu giới hạn vào FID-001; bootstrap theo cụm, không diễn giải như mẫu lớn đại diện mọi cáp | C | V | — | **DECIDED** |
| R11 | Lớp hiếm (bent 15, welded 17 nhóm) — chọn mô hình "may" | V0 EXP-010 S5 | lớp < 30 nhóm không làm cổng (FID-000) nhưng **luôn báo** số, KTC, trạng thái thiếu bằng chứng; 1 split chính + seed phụ (QĐ 26 (1)) | C | V | C | **DECIDED** |
| R12 | Đa lớp (welded 15 / 17 nhóm đi kèm lớp khác) | V0 EXP-010 S1 | phân tầng cặp (nhóm, lớp) | C | V | C | **DECIDED** |
| R13 | Mức lỗi lệch giữa fold | V0 REF-010: 53 / 193 vết ≥ 2 mức | **báo** phân bố mức (QĐ 26 (5)) | C | V | C | **DECIDED** |

### 3.3 Dấu hiệu tắt
| Mã | Nguồn · cơ chế | Bằng chứng | Biện pháp · kiểm | Cấp | Hại | Cổng | Trạng thái |
|---|---|---|---|---|---|---|---|
| R14 | **Băng dán đánh dấu vị trí lỗi** (Hydro) — "có băng = có lỗi" nếu dải xanh che không đủ | V1 bài báo tr. 16 | kiểm dải xanh che đủ băng ở **mọi** ảnh Hydro; khi cắt / che phải kiểm **không mất cáp / lỗi sát mép** (GPT). Chạy sớm trong EXP-012 vì rẻ; không đổi phép gán cụm. **EXP-013 (V0): vật lộ là thước, 1.280 / 4.798 ảnh = 26,7 %, theo video 0–99 %, có box 24,9 % / không box 28,8 %** | B | CC | C (FID-003) | **ĐÃ ĐO, CHƯA CHẶN**; không khảo sát thêm, bắt buộc che ở FID-003 (QĐ 36) |
| R15 | Dải xanh chỉ có ở Hydro → "dải xanh = Hydro" khi gộp (SRS-DATA-013) — **tách khỏi R14** | V1 REF-007 §3.4 | che / cắt khi chuẩn hoá (FID-003) + kiểm như R14 | B | V | C | **DECIDED** (FID-003 chưa viết) |
| R16 | **Tên tệp / thư mục LineVue mang nhãn** (`anomaly/`, `good/`, `val_anomaly_new_inspection_04_…`) | **V0** `data/raw/linevue/`: 1.250 tệp `anomaly/`, 991 `good/` | tách 3 loại định danh (GPT): `opaque_image_id` (mô hình / prompt / log VLM / giao diện) · `label_metadata` (chỉ bộ chấm) · `source_metadata` (video, khung, lượt — chỉ bước cần). **Không xoá metadata nguồn trước khi chia.** Kiểm prompt / log / manifest đầu vào không chứa `anomaly` / `good` / tên lớp / đường dẫn | A | CC | B | **MỞ** |
| R17 | Tên tệp Hydro mang cáp / mặt / lượt / số khung → suy ra vết kề | V1 bài báo tr. 30 | như R16 (định danh mờ cho đầu vào) | B | V | — | **MỞ** |
| R18 | 39 ảnh LineVue khác cỡ · 39 PNG đuôi .jpg · `old_defect_folder` 39 ảnh toàn anomaly — nghi cùng một tập | V0 từng số (EXP-000); "cùng tập" = V3 | **so trước, quyết sau** (GPT): hash → hash cảm nhận → tên / nguồn → có phải bản sao tập khác → nguồn nhãn → mới quyết train / tham chiếu / loại. Không loại chỉ vì tên thư mục | B | V | B | **ĐÃ KIỂM (V0, §3e):** 3 danh sách là **cùng 39 ảnh** = `old_defect_folder` (cỡ khác 1920 × 1080, nội dung PNG, toàn anomaly, không trùng sha với video khác) → **DECIDED (QĐ 29 (5))**: không vào gold; train chỉ sau chuẩn hoá cỡ / định dạng |
| R19 | Phần đứng yên trong khung LineVue (giá kim loại) | **V3** — EXP-000 T6 chỉ cho thấy phép ghép thất bại, không chứng minh mô hình học giá | **giả thuyết**; kiểm bằng ablation (ảnh gốc / che nền / cắt vùng cáp) trên cùng split. Không che mặc định | B | T | C | **CHƯA KIỂM** |

### 3.4 Giữa bộ dữ liệu / dự án; dữ liệu + mô hình kế thừa
| Mã | Nguồn · cơ chế | Bằng chứng | Biện pháp · kiểm | Cấp | Hại | Cổng | Trạng thái |
|---|---|---|---|---|---|---|---|
| R20 | **Video gold LineVue (`ni_09`, `ni_14`) lọt vào train** — kể cả **dẫn xuất**: crop, đổi cỡ, augment, nhãn giả, cache, gói dữ liệu, **checkpoint đã học từ chúng** (GPT) | V1 SRS-CS-003 / CS-009 | chặn theo **video**; lệnh train từ chối manifest có ảnh / dẫn xuất của video gold; checkpoint mang danh sách dữ liệu đã học | A | CC | C | **DECIDED** |
| R21 | Ảnh trùng giữa các video LineVue cắt ngang video gold | V0 11 bản trùng / 9 nhóm (EXP-000 T1); cắt ngang chưa kiểm | gộp bản trùng về một video trước khi chia; L07 + hash cảm nhận | A | CC | B | **ĐÃ KIỂM (V0, §3e):** 9 nhóm / 11 bản trùng sha **đều trong cùng một video** → **0** cắt ngang video gold; 12 cặp "gần trùng" dHash ≤ 4 gold ↔ ni_29 là **báo nhầm** (xem tay 3 / 12: khác cảnh, giống nhau do giá kim loại cố định) |
| R22 | Dataset ngoài trùng ảnh Hydro / LineVue | V3 | lọc trùng trước khi dùng (SRS-DATA-007) | A | C | C | **DECIDED** |
| R23 | **Checkpoint kế thừa LVL** (Baseline A RF-DETR, LVL-EXP-056) — tập train LVL có thể chứa `ni_09` / `ni_14` | V0 SO_KE_THUA dòng 45; manifest train LVL chưa kiểm | kết quả 3 trạng thái (GPT): `CLEAN_PROVEN` · `CONTAMINATED` · `UNKNOWN_PROVENANCE`. **UNKNOWN ≠ sạch** → khi đó Baseline A chỉ là tham khảo, không hợp lệ trên gold | A | CC | B | **ĐÃ KIỂM (V0, §3e): `ni_09` CONTAMINATED** (cả 5 nhánh EXP-056 train trên `inspection_09` = `new_inspection_09`, 3 ảnh) · **`ni_14` CLEAN_PROVEN** (với checkpoint EXP-056) → **QĐ 29: baseline chính = zero-shot; Baseline A không còn là baseline** |
| R24 | Mô hình nền / VLM đã thấy CableInspect-AD lúc huấn luyện trước | V3 | Hydro không làm cổng (QĐ 25 / CS-009); ghi **giới hạn nguồn gốc** — phép chia không giải được. Kết luận: KNOWN / UNKNOWN / NOT_VERIFIABLE | B | V | — | **DECIDED** (giảm hậu quả) |
| R25 | Nhãn LineVue v1.5 (lệch chuẩn Hydro) | V1 QĐ 10 | cấm dùng (SRS-CS-002); code từ chối nhãn v1.5 | D | V | C | **DECIDED** — v0.1 ghi nhầm CHẶN (CA-006) |

### 3.5 Quy trình (người + pipeline)
| Mã | Nguồn · cơ chế | Bằng chứng | Biện pháp · kiểm | Cấp | Hại | Cổng | Trạng thái |
|---|---|---|---|---|---|---|---|
| R26 | Chọn checkpoint / ngưỡng / cấu hình trên fold chấm | V1 CONS-010 (Grok Q5 mắc lỗi này) | QĐ 26 (2): (i) dò hướng train 3 / chọn 1 / chấm 1 · (ii) cấu hình cuối chọn trong 4 fold train + train lại; L14 | A | CC | C | **DECIDED** |
| R27 | Đọc gold / holdout nhiều lần | V1 SRS-CS-009 | sha256 + chạy 1 lần + **sổ đọc** ghi ai / tiến trình nào · lúc nào · tệp nào · chế độ nào · kết quả hiện ra · có đổi ngưỡng / mô hình sau khi đọc (GPT). Hash chỉ bảo vệ dữ liệu, không bảo vệ việc người học từ kết quả đã xem | A | CC | C | **DECIDED** |
| R28 | Thử nhiều mô hình trên cùng k-fold (meta-overfitting) | V1 GPT / Copilot | ghi mọi lần chạy; k-fold không phải test độc lập; cổng = gold LineVue | A | C | C | **DECIDED** |
| R29 | **Gold vẽ bằng cách sửa nháp** → gold neo theo mô hình | V3 (suy từ luồng SL1); 3 / 3 tư vấn đồng ý | luật cứng FID-002 (GPT):<br>- người gán **không thấy** nháp / dự đoán;<br>- không lấy nhãn giả làm điểm xuất phát;<br>- ghi nguồn gốc từng lần gán;<br>- có quy trình phân xử bất đồng;<br>- chỉ mở dự đoán để đối chiếu **sau khi gold khoá** | A | CC | B | **MỞ** |
| R30 | Class card / prompt anchor lấy ví dụ từ **gold LineVue** | V3 (SRS-CS-001 khai báo anchors / prompts) | sha **chưa đủ** (crop / đổi cỡ từ gold khác hash) → hash cảm nhận + **dòng dõi** `anchor_id → source_image_id → source_video → transformation → hash`. Không rõ nguồn → không dùng | A | CC | B | **MỞ** |
| R31 | Nhãn giả (Stage 1 / 2) chạy trên ảnh gold rồi vào train | V3 | cùng bộ chặn R20 | A | CC | C | **DECIDED** |
| R32 | Tiền xử lý **fit** trên toàn bộ (thống kê màu, chuẩn hoá…) | V1 GPT L10 | tham số **cố định định trước** dùng chung được; tham số **fit từ dữ liệu** chỉ fit trên train của fold | A | C | C | **MỞ** — FID train |
| R33 | Augment / ảnh dẫn xuất từ ảnh chấm | V1 GPT L11 | chỉ tạo từ train của fold; dẫn xuất ghi dòng dõi về ảnh gốc | A | C | C | **MỞ** — FID train |
| R34 | Thu gọn khung chọn bằng mô hình / nhãn chấm | V3 | luật chọn khung độc lập với kết quả (EXP-001) | A | C | C | **MỞ** |
| R35 | Số từ cách chia ẩu (đo cỡ rò) lọt vào so mô hình | V1 GPT CONS-010 Q10 | gắn `diagnostic_only` (QĐ 26 (4)) | A | V | C | **DECIDED** |
| R40 | **Ảnh mẫu FID-007 / class card ∩ fold chấm Hydro** (Copilot) | **V0 FID-007 §3.5:** 51 ô ảnh mẫu lấy từ box chuyên gia Hydro; QĐ 25 → mọi nhóm Hydro ở 1 fold chấm → **mọi ảnh mẫu chắc chắn thuộc một fold chấm** | (a) chỉ cho **người** đọc khi vẽ gold LineVue → không rò điểm Hydro; (b) vào **prompt / class card VLM** → chọn ảnh mẫu **theo từng fold, chỉ từ fold train**, dòng dõi như R30 | A | CC (nếu b) · T (nếu a) | C | **DECIDED** (QĐ 27 (4)): hiện chỉ cho người; khi vào prompt → theo fold từ phía train, không từ video gold, có dòng dõi, không dành riêng tập dữ liệu (FID-007 v0.4 §3.5) |

### 3.6 Định nghĩa nhãn
| Mã | Nguồn · cơ chế | Bằng chứng | Biện pháp · kiểm | Cấp | Hại | Cổng | Trạng thái |
|---|---|---|---|---|---|---|---|
| R36 | "Không có box" ≠ "sạch" (vết bị che / ngoài tầm nhìn → FP / FN giả) | V0 6 / 494 cặp (nhóm, video) có khoảng hở, 39 khung (32 khung sạch) | 3 trạng thái (GPT): `CONFIRMED_CLEAN` · `DEFECT_PRESENT` · `UNKNOWN_OR_UNOBSERVABLE`. Không ép trạng thái 3 thành sạch; khung trong khoảng hở không làm khung sạch | D | C | A | **MỞ** |
| R37 | Khung sạch gán vai theo "nhóm gần nhất" | V1 CONS-010 Q4 | gán theo **đoạn** thời gian có nguồn gốc; kiểm đoạn chạm vùng đệm / vùng theo dõi; chỉ dùng khung sạch có bằng chứng sạch (L13); so K1 / K2 / K3 ở EXP-012 | D | C | A | **MỞ** |
| R38 | Mức đổi theo lượt / nhiễu nhãn (A02 partial / A03 superficial cùng chỗ) | V0 REF-010 #2329; bài báo tr. 30 | chấm theo **lớp**, không theo mức (SRS-DATA-003); mức chỉ để phân tích, không thành lớp / cổng. Thêm câu vào FID-000 | D | V | C | **DECIDED** (FID-000 chưa ghi) |
| R39 | Lỗi rất nhẹ bị bỏ sót khi gán (Hydro) → bắt đúng bị tính FP | V1 bài báo tr. 15 | trạng thái `ADJUDICATION_REQUIRED` cho FP nghi là lỗi nhẹ, kèm log quyết định; **không tự sửa ground truth** vì mô hình bắt thêm; sổ bất đồng (SRS-DATA-002) | D | V | C | **MỞ** |

## 3b. Bảng bằng chứng: rủi ro · nguồn · giải thích · đã chứng minh chưa · còn phải nghiên cứu gì
Andy Tin #225: *"khi nói gì phải có chứng minh số liệu hình ảnh … toàn bộ list leak này đã có proof chưa? leak nào lớn leak nào mức độ thấp không cần khảo sát"*.

**Cột "Proof":**
- **Có** = số đo V0 + hình;
- **Số** = có số V0, chưa có hình riêng;
- **Một phần** = đo được một nửa câu hỏi;
- **Tài liệu** = chỉ có nguồn chữ (bài báo, SRS, QĐ), chưa đo trên ảnh;
- **Chưa** = chưa đo;
- **—** = rủi ro **của việc làm sau này** (quy trình / pipeline). Không đo được trên dữ liệu hôm nay; chỉ chặn được bằng luật + code.

**Cột "Mức"** = hại × khả năng xảy ra. Khả năng là đánh giá của Claude (V3).

Hình (bấm để xem):
- EXP-010: [s1](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s1_lop_moi_nhom.png) · [s3](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s3_khung_moi_luot.png) · [s4](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s4_trong_vs_giua_luot.png) · [s5](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s5_nhom_theo_lop_cap.png) · [s7](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s7_vung_dem.png) · [ví dụ 3 lượt](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/vi_du_C2_040_00_3_luot.png);
- EXP-000: [khung / vết](../../../../experiments/ALN-EXP-000_20261029_EDA_0/figs/hydro_khung_moi_vet.png);
- REF-010: [H1](../../references/ALN-REF-010/figs/H1_C1_001_00_muc.png) · [H2](../../references/ALN-REF-010/figs/H2_khung_dung_chung_cum4.png) · [H3b](../../references/ALN-REF-010/figs/H3b_cung_vet_khac_luot.png) · [H4](../../references/ALN-REF-010/figs/H4_ro_theo_cach_chia.png) · [H5](../../references/ALN-REF-010/figs/H5_mot_vet_ba_luot.png) · [H6](../../references/ALN-REF-010/figs/H6_A02_vs_A03.png).

| Mã | Tên rủi ro | Nguồn rủi ro | Giải thích (vì sao làm điểm cao giả) | Đã có thông tin gì (số V0 · hình) | Proof | Còn phải nghiên cứu gì | Mức → khảo sát? |
|---|---|---|---|---|---|---|---|
| R01 | Ảnh liền nhau của cùng một vết gần như giống hệt | Hydro quay video, camera chạy dọc cáp, giữ 10 khung/giây | Train thấy khung 15, chấm khung 18 của cùng vết = gần như cho chép đáp án | 3.186 cặp khung liền: SSIM sau căn chỉnh trung vị **0,66**; khung liền dịch ~410 / 1.920 px → chồng ~75–80 %; trung vị **15 khung / vết** · [s4] · [khung / vết] | **Có** | Không. Chỉ kiểm lại trên manifest cuối (EXP-012) | Cao · đã chặn bằng cụm → **không khảo sát thêm** |
| R02 | Cùng vết ở lượt quay khác (**cáp xoay** nên trông khác) | 3 lượt quay mỗi mặt cáp | Vẫn là cùng một lỗi vật lý; train lượt 01, chấm lượt 02 → mô hình đã học đúng vật đó | **130 / 193** vết có ở cả 3 lượt; vị trí vết trên mặt cắt cáp lệch **0,31** giữa lượt so với **0,04** trong lượt (= cáp xoay); SSIM giữa lượt 0,33 · [ví dụ 3 lượt] · [H5] · [H3b] | **Có** | Không | Cao · đã chặn (không tách vết) → **không** |
| R03 | Cùng vết thấy ở cả 2 mặt A / B | 2 mặt cáp quay riêng | Vết qua 2 phía nếu chia theo mặt | **5 vết** ở cả 2 mặt (EXP-000 T3) | **Số** | Không | Thấp (5 vết, luật gộp 2 mặt) → **không** |
| R04 | Một ảnh chứa nhiều vết | Lỗi nằm gần nhau, cùng lọt khung | Chia theo vết: ảnh có vết A (train) + B (chấm) nằm ở cả 2 phía | **511** ảnh ≥ 2 vết; chia theo vết **31,4 %** ảnh chấm có vết đã thấy; theo cụm **0 %** · [H2] · [H4] | **Có** | Không | Cực cao · đã chặn bằng cụm → **không** |
| R05 | Khung kề khác cụm nằm ở train | Video liên tục: khung kề có cùng nền, ánh sáng, đoạn cáp | Mô hình học "đoạn cáp này" từ khung kề | **22,5 %** ảnh chấm có khung kề (≤ 3 số khung gốc) ở train · [H4] · [s7] | **Một phần** — có tỉ lệ khung kề, **chưa có số điểm tăng bao nhiêu** | EXP-012: chi phí từng ngưỡng (box / nhóm mất); Bước 2: đo điểm tăng bằng mô hình | Cao × cao → **khảo sát** |
| R06 | 2 video giữ mọi khung (30 fps) chi phối huấn luyện | `C01_A03`, `C01_B03` lệch bài báo (10 fps) | Nhóm có nhiều khung gần trùng "nặng" gấp 3 khi train | `C01_A03` **667** ảnh, `C01_B03` **585**; lượt 03 **1.811** box so với 976 / 1.077 · [s3] | **Số** | EXP-001: đo đóng góp mỗi nhóm; so F0 / F1 / F2 | Vừa → khảo sát ở **EXP-001**, không chặn chia |
| R07 | Vết khác mã nằm sát nhau dọc cáp | Lỗi gần nhau vật lý | Hai vết sát nhau ở 2 phía = gần như cùng đoạn cáp | Nhãn Hydro **không có trường vị trí** (đọc `cable_1.json`) | **Không thể** | Không (thiếu dữ liệu) | Vừa · ghi giới hạn + báo theo cáp → **không** |
| R08 | Ảnh trùng / gần trùng nằm ở 2 phía | Sao chép, nén lại, khung kề | Cùng ảnh lọt 2 phía qua đường khác | **0** ảnh trùng sha / 4.806 tệp Hydro; gần trùng **không kiểm** | **Một phần** | **Bỏ (QĐ 35)** | Cao × chưa biết → **chấp nhận rủi ro** |
| R09 | Khác điều kiện ảnh giữa 3 cáp (chưa đo đúng) | 3 cáp quay khác ngày / điều kiện | Fold thiếu cáp 2 → điểm đẹp giả, che chỗ yếu | ⚠️ Số EXP-010 (C2 524 · C1 6.547 · C3 12.525) **sai đo ở cáp 2**: vùng đo rơi vào nền (V0, CA-007) · [hình R09](figs/r09_do_net_theo_cap.png). Toàn ảnh: C2 5.977–6.679, C1 3.394 (mẫu 3 khung) | **Chưa** — số cũ bỏ | EXP-012 đo lại độ nét trong vùng cáp đã kiểm (T9) + báo thành phần cáp mỗi fold | Cao (bất ổn) → **chỉ báo cáo** |
| R10 | 114 cụm không phải 114 mẫu độc lập | Chỉ 3 cáp | KTC hẹp giả | 114 cụm · 3 cáp | **Tài liệu** | Không | Vừa · ghi giới hạn → **không** |
| R11 | Lớp hiếm | Bộ dữ liệu nhỏ | Mô hình "may" trên 1–2 vết | bent **15** · welded **17** · long scratch 24 · crushed 29 vết · [s5] | **Có** | Không | Vừa → **không** (luôn báo KTC) |
| R12 | Một vết nhiều lớp | Welded hay đi kèm lớp khác | Điểm theo lớp không độc lập | welded **15 / 17** vết đi kèm lớp khác; 37 vết nhiều lớp · [s1] | **Có** | Không | Vừa → **không** |
| R13 | Mức lỗi lệch giữa fold | Mức đổi theo góc nhìn | Fold toàn vết nhẹ → điểm khác | **53 / 193** vết có ≥ 2 mức · [H1] | **Có** | Không — EXP-012 báo phân bố mức | Thấp → **không** |
| R14 | Thước / tape đánh dấu vị trí lỗi (bản đầu ghi "dán lên cáp": bài báo không nói vậy) | Tape đặt dưới cáp, có vạch + chữ mét | Mô hình học vị trí nếu dải xanh che không đủ | **1.280 / 4.798 ảnh lộ** · có box 24,9 % / không box 28,8 % · theo video 0–99 % (EXP-013 V0) | **Số + hình** | Che ở FID-003 (QĐ 36) | Cao → **phải chặn trước train / VLM** |
| R15 | Dải xanh chỉ có ở Hydro | Cách Hydro che băng | Gộp với LineVue → "dải xanh = Hydro" | Bài báo tr. 16; ảnh LineVue không có dải xanh | **Tài liệu** | Khi chuẩn hoá (FID-003) | Vừa → khảo sát **khi gộp dữ liệu** |
| R16 | Tên tệp / thư mục LineVue ghi sẵn nhãn | Cách khách đặt tên | Đường dẫn lọt vào prompt VLM = cho đáp án | **1.250** tệp trong `anomaly/`, **991** trong `good/`; tên dạng `val_anomaly_new_inspection_04_…` (đếm phiên này) | **Số** | Không cần khảo sát — cần **thiết kế** mã ảnh không mang nhãn | Cực cao × cao → **luật + code** |
| R17 | Tên tệp Hydro mang cáp / lượt / số khung | Cách Hydro đặt tên | Suy ra khung kề (không ra lớp) | `C02_B01_frame_000376` (bài báo tr. 30) | **Tài liệu** | Không | Thấp → **code**, chặn chung module mã mờ R16 (§3f; v2.4) |
| R18 | 39 ảnh LineVue lạ (khác cỡ, PNG đuôi .jpg, `old_defect_folder` toàn anomaly) | Thư mục cũ của khách | Cỡ / định dạng = nhãn → mô hình học mẹo | **Cùng một tập 39 ảnh** = `old_defect_folder`: khác cỡ ∩ PNG ∩ old_defect = 39 / 39 / 39 · [hình R21 / R18](figs/r21_r18_khao_sat.png) | **Có** | Không — chỉ còn quyết cách dùng (§3e) | Vừa → **xong khảo sát** |
| R19 | Giá kim loại đứng yên trong khung LineVue | Camera gắn trên giá | Mô hình học nền thay vì lỗi | Chỉ thấy phép ghép ảnh EXP-000 T6 thất bại; không phải bằng chứng | **Chưa** | Ablation khi có mô hình | Thấp → **không, bây giờ** |
| R20 | Ảnh video gold LineVue lọt vào train | Pipeline tự gán nhãn chạy trên mọi ảnh | Chấm trên ảnh đã học = vô nghĩa | Luật SRS-CS-003; pipeline chưa có | **—** | Không khảo sát — **viết code chặn** (cả dẫn xuất + checkpoint) | Cực cao × cao → **code** |
| R21 | Ảnh trùng nằm cắt ngang video gold | Khách có bản trùng giữa video | Một bản ở gold, một bản ở train | **11** bản trùng / 9 nhóm, **đều trong cùng một video** → 0 cắt ngang gold; gần trùng dHash ≤ 4: 12 cặp, xem tay = khác cảnh · [hình R21 / R18](figs/r21_r18_khao_sat.png) · [xem tay](figs/r21_gan_trung_xem_tay.png) | **Có** | Không (với ảnh hiện có) | Cực cao × **không xảy ra** → **xong khảo sát** |
| R22 | Dataset ngoài trùng ảnh Hydro / LineVue | Bộ công khai chép lại nhau | Trùng lọt vào train | Chưa có bộ ngoài nào vào train | **Chưa** | Khi gộp (SRS-DATA-007) | Thấp bây giờ → **không** |
| R23 | Checkpoint LVL (Baseline A) đã train trên video gold | LVL train trên nhãn LineVue v1.5 | Baseline A chấm trên gold đã học | **Đã đọc manifest:** cả 5 nhánh EXP-056 train trên `inspection_09` (**3 ảnh `new_inspection_09`**); không có `ni_14` · [hình R23](figs/r23_checkpoint_lvl.png) | **Có** | Không — **Andy quyết** dùng Baseline A thế nào (§3e) | Cực cao × **ĐÃ XẢY RA** với `ni_09` |
| R24 | Mô hình nền đã thấy CableInspect-AD khi huấn luyện trước | Bộ công khai từ 2024 | Điểm Hydro cao giả | Không kiểm được | **Không thể** | Không | Vừa · Hydro không làm cổng → **không** |
| R25 | Dùng nhầm nhãn LineVue v1.5 | Nhãn cũ lệch chuẩn | Gold sai chuẩn | QĐ 10 cấm | **Tài liệu** | Không | Thấp → **không** |
| R26 | Chọn ngưỡng / checkpoint trên fold chấm | Thói quen thí nghiệm | Chọn trên phần chấm = rò | Grok mắc đúng lỗi này trong tư vấn (CONS-010) | **—** | Không — code + sổ chọn | Cực cao × cao → **luật + code** |
| R27 | Đọc gold nhiều lần | Muốn xem kết quả để sửa | Mỗi lần xem để sửa = học gold | SRS-CS-009 | **—** | Không — sổ đọc | Cực cao × vừa → **luật + code** |
| R28 | Thử rất nhiều mô hình trên cùng 5-fold | Phương án B không có holdout Hydro | Dần khớp với k-fold | 3 / 3 tư vấn nêu (CONS-009) | **—** | Không — sổ thí nghiệm | Cao × cao → **luật** |
| R29 | Gold vẽ bằng cách sửa nháp mô hình | AutoLine là "nháp → người sửa" | Gold neo theo mô hình | 3 / 3 tư vấn đồng ý (CONS-012) | **—** | Không — luật FID-002 | Cực cao × cao → **luật** |
| R30 | Anchor / class card lấy ảnh gold LineVue | Ảnh mẫu dễ lấy nhất là ảnh đã vẽ kỹ | VLM đã thấy phần chấm | SRS-CS-001 có anchors | **—** | Không — dòng dõi anchor | Cực cao × vừa → **luật** |
| R31 | Nhãn giả trên ảnh gold vào train | Stage 1 / 2 chạy trên mọi ảnh | Như R20 | — | **—** | Code chặn như R20 | Cực cao × cao → **code** |
| R32 | Tiền xử lý fit trên toàn bộ dữ liệu | Chuẩn hoá màu / thống kê | Thông tin phần chấm lọt vào thống kê | GPT L10 | **—** | FID train | Cao × vừa → **luật** |
| R33 | Augment từ ảnh chấm | Ảnh dẫn xuất | Ảnh chấm biến dạng lọt vào train | GPT L11 | **—** | FID train | Cao × thấp → **luật** |
| R34 | Chọn khung theo kết quả mô hình | Thu gọn khung | Chọn khung "dễ" | — | **—** | Luật EXP-001 | Cao × thấp → **luật** |
| R35 | Số chẩn đoán lọt vào so mô hình | Đo cỡ rò bằng cách chia ẩu | Số cao giả bị dùng nhầm | QĐ 26 (4) | **—** | Không | Thấp → **không** |
| R36 | "Không có box" bị coi là "sạch" | Vết bị che / nằm ngoài tầm nhìn | Tính FP / FN sai | **6 / 494** cặp (vết, video) có khoảng hở, **39** khung (32 khung không box) (EXP-010 S3+) | **Số** | EXP-012: gắn 3 trạng thái cho khung | Vừa → **khảo sát** |
| R37 | Khung sạch gán theo "vết gần nhất" | Luật gán tạm | Đoạn sạch giữa 2 phía kề vùng chấm | Chưa đo khoảng cách khung sạch → vết | **Chưa** | EXP-012: đo khoảng cách; so K1 / K2 / K3 | Cao → **khảo sát** |
| R38 | Mức lỗi đổi theo lượt | Góc nhìn / nhiễu nhãn | Chấm theo mức sẽ sai | Cùng chỗ: A02 **partial**, A03 **superficial** · [H6] | **Có** | Không | Thấp · chấm theo lớp → **không** |
| R39 | Chuyên gia bỏ sót lỗi rất nhẹ | Gán nhãn đồng thuận | Mô hình bắt đúng bị tính FP | Bài báo tr. 15 thừa nhận | **Tài liệu** | Khi có mô hình: xem tay FP nghi | Vừa → khảo sát **sau** |
| R40 | Ảnh mẫu FID-007 ∩ fold chấm Hydro | Bảng ảnh mẫu từ box Hydro | Ảnh mẫu vào prompt = VLM đã thấy phần chấm | FID-007 §3.5: 51 ô từ box Hydro; QĐ 25: mọi vết ở 1 fold chấm | **Có** (lý luận + dữ liệu) | Không — luật QĐ 27 (4) | Cực cao nếu vào prompt → **luật** (đã có) |

### 3c. Trả lời gọn
- **Đã có proof (số + hình) — 11 mục:** R01, R02, R04, R11, R12, R13, R38, R40 · **R18, R21, R23** (khảo sát QĐ 28, §3e).
  - Đây chủ yếu là các rủi ro **phép chia Hydro**, đã đo ở EXP-000 / EXP-010 / REF-010.
  - Ba rủi ro lớn nhất (R01, R02, R04) đã có proof **và** đã chặn bằng cụm (mới ở mô phỏng — chưa kiểm manifest cuối).
- **Có số, chưa có hình riêng — 4 mục:** R03, R06, R16, R36.
- **Mới đo một nửa — 2 mục:** R05 (có tỉ lệ khung kề, chưa có số điểm tăng), R08.
- **Chỉ có tài liệu / chưa đo / không thể đo — 12 mục:** R07, R09 (số cũ sai đo, CA-007), R10, R14, R15, R17, R19, R22, R24, R25, R37, R39.
- **Rủi ro của việc làm sau này — 11 mục:** R20, R26–R35.
- Kiểm tổng: 11 + 4 + 2 + 12 + 11 = 40.
- → **Chưa phải toàn bộ danh mục đã có proof.** Phần phép chia Hydro đã đo tốt. Phần LineVue và phần pipeline phần lớn chưa.

**Cần khảo sát (8 mục, đều chạy CPU / đọc tệp, không cần mô hình):**
| Ưu tiên | Mã | Việc | Ước công |
|---|---|---|---|
| 1 | **R23** | đọc manifest train checkpoint LVL, xem có `ni_09` / `ni_14` | ✅ **XONG** — `ni_09` NHIỄM (§3e) |
| 2 | **R21** | 11 bản trùng LineVue thuộc video nào | ✅ **XONG** — 0 cắt ngang gold |
| 3 | **R18** | so hash 3 danh sách 39 ảnh | ✅ **XONG** — cùng 39 ảnh `old_defect_folder` |
| 4 | **R14** | dải xanh có che đủ băng trên mọi ảnh Hydro; box sát mép đáy | EXP-012 |
| 5 | **R08** | gần trùng khác phía, toàn bộ | EXP-012 |
| 6 | **R36 / R37** | 3 trạng thái khung · khoảng cách khung sạch → vết | EXP-012 |
| 7 | **R05** | chi phí vùng đệm theo ngưỡng (số điểm tăng: Bước 2) | EXP-012 |

**Lớn nhưng không cần khảo sát — cần luật / code:** R16, R20 / R31, R26–R30.

**Mức thấp, không cần khảo sát:** R03, R07 (không thể), R10, R11–R13 (chỉ báo cáo), R17, R19 (để sau), R22 (để sau), R24 (không thể), R25, R35, R38.

## 3d. Hình minh hoạ theo từng rủi ro (nhìn vào đâu)
Andy Tin #229: *"nhìn bảng này hoa mắt nếu không có hình minh hoạ đi kèm"*.
- Hình `figs/r*.png` vẽ mới trong phiên này bằng [figs_rpt007.py](figs_rpt007.py) (chỉ đọc `data/raw/cableinspect_ad/`, chạy lại được). Các hình còn lại lấy từ EXP-010 / REF-010.
- Ảnh: Hydro-Québec CableInspect-AD, CC BY-NC-SA 4.0.
- Rủi ro nào **chưa có hình** được ghi rõ ở cuối mục.

**R01 — ảnh liền nhau của cùng một vết gần như giống hệt.**
![R01](figs/r01_khung_lien_nhau.png)
Nhìn vào: 3 khung 18 / 21 / 24 của vết C1:001_00 (cách nhau 0,1 s). Cùng sợi cáp, cùng lỗi, chỉ dịch ngang. Nếu khung 18 ở train và khung 21 ở phần chấm, mô hình gần như được chép đáp án.
![S4](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s4_trong_vs_giua_luot.png)
Hình S4 (khoảng cách dHash, nhỏ = giống): cặp khung liền **trong một lượt** (xanh, 3.186 cặp) dồn về phía giống nhau hơn cặp **giữa các lượt** (cam, 566 cặp). Cùng chiều với SSIM sau căn chỉnh: trung vị **0,66** trong lượt, so với **0,33** giữa lượt (`EXP-010/results/similarity_analysis.json`).

**R02 — cùng vết ở lượt quay khác (cáp xoay nên trông khác).**
![Ví dụ 3 lượt](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/vi_du_C2_040_00_3_luot.png)
Nhìn vào: cùng vết C2:040_00 ở 3 lượt quay. Vị trí vết trên mặt cắt cáp đổi chỗ, vì cáp xoay giữa các lượt (lệch trung vị **0,31** giữa lượt, so với **0,04** trong lượt). Trông khác nhưng vẫn là **một lỗi vật lý** → không được để lượt này ở train, lượt kia ở phần chấm.
![H5](../../references/ALN-REF-010/figs/H5_mot_vet_ba_luot.png)

**R03 — cùng vết thấy ở cả 2 mặt A / B.**
![R03](figs/r03_hai_mat.png)
Nhìn vào: vết C2:047_00 ở mặt A (trái) và mặt B (phải). Đây là 1 trong 5 vết như vậy. Bài báo Hydro chia từng mặt riêng; AutoLine gộp 2 mặt cho chặt hơn.

**R04 — một ảnh chứa nhiều vết (khung dùng chung).**
![H2](../../references/ALN-REF-010/figs/H2_khung_dung_chung_cum4.png)
Nhìn vào: các vết 000_02 · 001_00 · 001_01 · 001_04 nối nhau qua các ảnh chứa 2 vết → thành **một cụm**, phải đi cùng một phía.
![H4](../../references/ALN-REF-010/figs/H4_ro_theo_cach_chia.png)
Kết quả: chia theo vết vẫn có **31,4 %** ảnh chấm chứa vết đã thấy ở train; chia theo cụm còn **0 %**. Cột thứ ba (**22,5 %** ảnh chấm có khung kề ở train) là R05.

**R05 — khung kề khác cụm nằm ở train.** Cùng hình H4 (cột phải). Hình S7 dưới cho thấy vì sao không gom cụm theo vùng đệm: đệm càng rộng, số cụm càng ít, tới mức 1 cụm chiếm 31 % số vết.
![S7](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s7_vung_dem.png)

**R06 — hai video giữ mọi khung chi phối huấn luyện.**
![R06](figs/r06_anh_moi_video.png)
Nhìn vào: 2 cột đỏ (`C01_A03` 667 ảnh, `C01_B03` 585 ảnh) gấp 2–4 lần các video khác. Bài báo nói giữ 1 / 3 khung (10 fps) cho mọi video; 2 video này giữ mọi khung.

**R09 — khác điều kiện ảnh giữa 3 cáp: ⚠️ số cũ sai đo (CA-007).**
![R09](figs/r09_do_net_theo_cap.png)
Hình trên là số EXP-010, **giữ để đối chiếu, không dùng**. Ở cáp 2, vùng đo `cable_band` rơi vào **nền xanh** (2 khung gần trung vị: dải y = 4–303) hoặc sai trục (76 / 240 khung rộng ngoài 200–420 px, tới 1.335 px). Tính trên toàn ảnh, cáp 2 (5.977; 6.679) còn cao hơn cáp 1 (3.394) — mẫu 3 khung, V0.
- Hình dưới, ô gần trung vị của cáp 2 **không mờ** — khớp với việc số 524 không đo dây cáp.
- Chưa có số đúng về độ nét theo cáp → EXP-012 đo lại trên vùng cáp đã kiểm (T9).
- Vẫn báo kết quả theo cáp (không tốn gì, 3 cáp vẫn là 3 buổi khác nhau), nhưng **bỏ lý do "cáp 2 mờ"**.

**R11 / R12 — lớp hiếm, một vết nhiều lớp.**
![S5](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s5_nhom_theo_lop_cap.png)
![S1](../../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/figs/s1_lop_moi_nhom.png)
Nhìn vào:
- S5: bent 15 · welded 17 vết, chia cho 3 cáp → mỗi cáp chỉ vài vết.
- S1: welded gần như luôn đi kèm lớp khác (15 / 17).

**R13 / R38 — mức lỗi đổi theo lượt / góc nhìn.**
![H6](../../references/ALN-REF-010/figs/H6_A02_vs_A03.png)
Nhìn vào: cùng một chỗ trên cáp — lượt A02 chuyên gia ghi **partial**, lượt A03 ghi **superficial** → chấm theo **lớp**, không theo mức.

**R14 — dải xanh che băng dán.**
![R14](figs/r14_dai_xanh.png)
Nhìn vào: dải xanh đặc ở đáy ảnh của cả 3 cáp. **Đây chỉ cho thấy dải xanh trông thế nào, chưa chứng minh nó che đủ băng ở mọi ảnh** → kiểm ở EXP-012.

**R36 — "không có box" ≠ "đã xác nhận sạch".**
![R36](figs/r36_khoang_ho.png)
Nhìn vào: vết C2:039_01 có box ở khung 53 (sát mép trái) và 59 (sát mép phải), khung 56 ở giữa không có box. Nhiều khả năng ở khung 56 vết nằm ngoài tầm nhìn — không phải chuyên gia bỏ sót. Nhưng khung đó cũng **không chắc là "sạch"** → trạng thái `UNKNOWN_OR_UNOBSERVABLE`, không dùng làm khung sạch.

**R23 — checkpoint LVL (Baseline A) đã học video gold `ni_09`.**
![R23](figs/r23_checkpoint_lvl.png)
Nhìn vào: cột `ni_09` có viền đậm (gold dự kiến) mà **màu đỏ** = cả 5 nhánh EXP-056 đã train trên video này (3 ảnh). `ni_14` màu xanh = chưa dùng. Chỉ còn `ni_14`, `ni_46`, `ni_47`, `ni_49` chưa dùng ở EXP-056 (cả train lẫn valid).

**R21 / R18 — ảnh trùng và 39 ảnh lạ.**
![R21 R18](figs/r21_r18_khao_sat.png)
Nhìn vào:
- Bên trái: mỗi hàng là một nhóm ảnh trùng y hệt, chấm là video chứa nó. Mọi nhóm chỉ có **một chấm** = trùng trong cùng video, **không nhóm nào nối 2 video**, không chấm đỏ (gold).
- Bên phải: 3 danh sách "39 ảnh" là cùng một tập.

![R21 xem tay](figs/r21_gan_trung_xem_tay.png)
Nhìn vào: 3 cặp "gần trùng" theo dHash. Vị trí cáp và mặt đất khác nhau → **không cùng cảnh**. Giống nhau chỉ vì **giá kim loại cố định** chiếm phần lớn khung. Đây cũng là bằng chứng phụ cho R19: so ảnh toàn khung LineVue bị giá đứng yên chi phối (chưa chứng minh mô hình học giá).

**Chưa có hình** (chỉ có số hoặc chưa đo):
- R16 — tên tệp: bằng chứng là chính tên tệp `val_anomaly_new_inspection_04_…`, xem ở §3b;
- R08, R37 — chưa đo → hình sẽ có ở EXP-012;
- R07, R24 — không thể đo;
- R20, R26–R35 — rủi ro của việc làm sau này.

## 3e. Kết quả khảo sát QĐ 28 (2026-10-30) — R23 · R21 · R18
Andy Tin #233 *"đồng ý claude sau khảo sát phải cập nhật hình và báo cáo"*.
- Cả 3 là **tra cứu sự thật trên tệp, không có ngưỡng chọn theo kết quả**. Ngưỡng dHash ≤ 4 lấy từ T4 EXP-000; nó chỉ dùng để lọc ứng viên cho xem tay.
- Script + kết quả để chạy lại: [khao_sat_r23.py](khao_sat_r23.py) → [khao_sat_r23.json](khao_sat_r23.json) · [khao_sat_r21_r18.py](khao_sat_r21_r18.py) → [khao_sat_r21_r18.json](khao_sat_r21_r18.json).
- `D:\LineVue_Label` chỉ đọc; `data/raw/linevue/` chỉ đọc.

| Mã | Câu hỏi | Kết quả (V0) | Hệ quả |
|---|---|---|---|
| **R23** | Checkpoint Baseline A (LVL-EXP-056) có học video gold dự kiến không? | **`new_inspection_09`: CONTAMINATED.** Cả 5 nhánh (R0-full, R0-tile, R1-full, R1-tile, R1-tile_f50) có `inspection_09` trong `train_videos`. Manifest `valid_selection_v1.json` có **3 ảnh train** `new_inspection_09`. **`new_inspection_14`: CLEAN_PROVEN** với checkpoint EXP-056 (không ở train, không ở valid). Video chưa dùng ở EXP-056: `ni_14`, `ni_46`, `ni_47`, `ni_49` | **Baseline A chấm trên `ni_09` = không hợp lệ.** Cần Andy quyết (dưới). Chỉ kết luận cho checkpoint EXP-056; các mô hình LVL khác (N3…) chưa kiểm |
| **R21** | Ảnh trùng có cắt ngang video gold không? | 9 nhóm / 11 bản trùng sha (khớp EXP-000) — **mọi nhóm nằm trong cùng một video**; **0** cắt ngang gold, 0 cắt ngang 2 video bất kỳ. Gần trùng dHash ≤ 4: 12 cặp gold `ni_09` ↔ `ni_29` (11 / 12 cặp cùng 1 ảnh `ni_29`); xem tay 3 / 12 → **khác cảnh**, giống do giá cố định | **Không có rò trùng ảnh** với dữ liệu hiện có. Phép so dHash toàn khung LineVue **không dùng được** để tìm gần trùng (bị giá chi phối) → EXP-012 / FID-002 phải so trong vùng cáp |
| **R18** | 3 danh sách "39 ảnh lạ" có là một tập? | **Có**: khác cỡ (≠ 1920 × 1080) ∩ PNG mang đuôi .jpg ∩ `old_defect_folder` = **39 / 39 / 39**. Không ảnh nào trùng sha với video khác | 39 ảnh này **toàn anomaly** và khác cỡ / định dạng → nếu dùng để train, cỡ / định dạng = dấu hiệu nhãn. Cách dùng: chờ Andy (dưới) |

**Andy đã quyết câu 1 — QĐ 29 (Tin #239 "Zero-shot làm baseline chính"):** baseline chính = **zero-shot** (mô hình chưa từng train trên LineVue). Baseline A không còn là baseline. Gold giữ ứng viên `ni_09` + `ni_14`. Thêm phương án (d) zero-shot · (e) video mới của khách · (f) checkpoint LVL khác được nêu ở Tin #238. ~~Câu 2 (39 ảnh) còn chờ.~~ **Câu 2 — QĐ 29 (5) (Tin #241 "ok claude"):** 39 ảnh `old_defect_folder` không vào gold; train chỉ sau chuẩn hoá cỡ / định dạng (FID-003), ghi rõ nguồn.

**Các câu đã hỏi (Tin #234):**
1. **Baseline A vs gold `ni_09`** (R23):
   - (a) đổi video gold: thay `ni_09` bằng video chưa dùng (`ni_46` 11 ảnh · `ni_47` 73 · `ni_49` 22 — cả 3 nhỏ, chỉ có anomaly theo EXP-000);
   - (b) giữ `ni_09` làm gold, nhưng Baseline A **chỉ chấm trên `ni_14`** và ghi rõ lý do;
   - (c) train lại Baseline A bỏ `ni_09`.
   
   Claude đề xuất **(b)**:
   - `ni_09` vẫn là video tốt cho gold (có cả anomaly lẫn good);
   - Baseline A chỉ là mốc tham chiếu LVL (số train trên nhãn v1.5 — QĐ 10) → không đáng tốn GPU train lại;
   - các video chưa dùng (a) quá nhỏ.
   
   Chốt ở FID-002.
2. **39 ảnh `old_defect_folder`** (R18): Claude đề xuất **không đưa vào gold**; nếu dùng để train thì chỉ sau chuẩn hoá cỡ / định dạng (FID-003) và ghi rõ nguồn.

## 3f. Kế hoạch xử lý từng rủi ro — đã xong gì · khảo sát thế nào · governance / code gì
Andy Tin #243: *"đã hạn chế được phần nào ghi rõ vào done hay code hay sẽ làm kế hoạch gì … phần nào xong thì đã có hình ảnh chưa? phần nào sẽ khảo sát thì thế nào, phần nào dùng biện pháp governance code thì ghi rõ"*.

**6 cách xử lý:**
| Ký hiệu | Nghĩa |
|---|---|
| ✅ **XONG** | đã đo / đã quyết, có proof (số + hình). Phần "còn lại" (nếu có) ghi ở cột cuối |
| 🔍 **KHẢO SÁT** | sẽ đo, chỉ khi kết quả có thể đổi việc làm (QĐ 28). Ghi: cách đo · hình sẽ có · ở đâu |
| 🛡️ **CODE** | chặn bằng code + test: lệnh **từ chối** khi vi phạm. Ghi: chặn gì · test gì · trước bước nào |
| 📋 **QUY TRÌNH** | chặn bằng luật trong FID / sổ ghi (không tự động hoàn toàn) |
| 📊 **BÁO CÁO** | không chặn được, chỉ in bảng / hình kèm kết quả để người đọc biết |
| ⏳ **ĐỂ SAU** / ⛔ **KHÔNG THỂ** | chưa tới bước / không có dữ liệu để đo → ghi giới hạn |

**Cập nhật đợt A1 ALN-047 (2026-10-30, FID-013 v1.0 APPROVED — QĐ 30):** đã có [`leak_guard.py`](../../../../src/autoline/leak_guard.py) + 46 test, trạng thái **`IMPLEMENTED_UNWIRED`** (có code + canary, **chưa nối vào điểm vào nào**) cho 10 mục: R16, R17, R18, R20, R21, R23, R25, R27 (hàm thuần), R29, R31.
- **Đợt A2 (v1.9):** thêm LG-4 + LG-6 → thêm 4 mục R26, R30, R35, R40; tổng **14 / 16 mục `IMPLEMENTED_UNWIRED`**, tổng 59 test bộ chặn. Còn R32, R33 làm ở đợt D (chưa có code train).
- **Kiểm test có răng:** tắt từng hàm kiểm (13 hàm đợt A1 + 4 hàm đợt A2) → test đều đỏ (V0).
- **Chạy trên dữ liệu thật** (`scripts/leak_guard_inventory.py`, V0): 7.039 ảnh = **420 gold** (194 + 226) · **39 cách ly** · **6.580 đủ điều kiện**. Mã mờ 0 va chạm; 9 nhóm cùng pixel (khớp R21). `preflight(train)` trên tập đủ điều kiện: PASS. Cùng lệnh trên kho thô: **dừng R20, 420 ảnh**. Không ảnh nào cùng nội dung cắt ngang 2 video — theo sha tệp **và** sha pixel, trên cả LineVue lẫn Hydro.

**Vẫn chưa có luật nào chặn thật trong pipeline (0 ENFORCED).** Một luật chỉ ENFORCED khi đủ 6 điều (FID-013 §3.10); pipeline chưa có code train / VLM để nối. Gom vào **việc backlog ALN-047 "bộ chặn rò"** (Andy Tin #246 "đồng ý"), làm **trước lần gọi VLM zero-shot đầu tiên trên LineVue** (baseline chính, QĐ 29).

| Mã | Rủi ro | Đã làm (proof · hình) | Cách xử lý tiếp | Chi tiết: làm thế nào · hình sẽ có · test | Trước bước nào |
|---|---|---|---|---|---|
| R01 | Khung liền nhau cùng vết | ✅ SSIM 0,66 · hình **R01, S4** · luật cụm, mô phỏng 0 vi phạm | 🛡️ CODE | script tạo phép chia **từ chối** khi một vết nằm ở 2 vai (K1); chạy lại trên **manifest cuối** | khoá chia ALN-028 |
| R02 | Cùng vết, khác lượt (cáp xoay) | ✅ 130 / 193 vết 3 lượt · hình **ví dụ 3 lượt, H5, H3b** | 🛡️ CODE | như R01 (cùng K1) | ALN-028 |
| R03 | Cùng vết 2 mặt A / B | ✅ 5 vết · hình **R03** | 🛡️ CODE | khoá nhóm = (cáp, `anomaly_id`), gộp 2 mặt; test: vết 047_00 phải cùng một vai | ALN-028 |
| R04 | Khung dùng chung | ✅ 511 ảnh, 31,4 % → 0 % · hình **H2, H4** | 🛡️ CODE | K2 không ảnh có box 2 vai · K3 không cụm bị tách | ALN-028 |
| R05 | Khung kề khác cụm | ✅ một phần: 22,5 % · hình **H4, S7** · **giữ ±0,5 s, bỏ đo cỡ cuối (QĐ 36)** | 🛡️ CODE | **Khảo sát (EXP-012):**<br>- đệm theo thời gian 0 / ±0,1 / ±0,3 / ±0,5 s;<br>- đo % ảnh chấm còn khung kề ở train, box / nhóm train mất theo lớp;<br>- **hình:** đường "rò còn lại ↔ box mất".<br>**Code:** bộ lọc đệm trong bước tạo tập train (K4); cỡ tạm, cỡ cuối sau Bước 2 (QĐ 27) | ALN-028 (phương pháp + cỡ tạm) |
| R06 | 2 video 30 fps chi phối train | ✅ số 667 / 585 ảnh · hình **R06** | 📊 BÁO CÁO + 🔍 EXP-001 | EXP-001 đo tỉ lệ ảnh / box mỗi nhóm × lượt; so F0 / F1 / F2. **Hình:** cột "đóng góp mỗi nhóm" | lần train đầu |
| R07 | Vết sát nhau dọc cáp | ⛔ nhãn không có vị trí (V0) | ⛔ KHÔNG THỂ | ghi giới hạn; giảm bằng báo theo cáp (R09) | — |
| R08 | Gần trùng khác vai | ✅ một phần: 0 trùng sha Hydro · **BỎ, không kiểm (QĐ 35)** | ⛔ BỎ | **EXP-012:**<br>- hash cảm nhận **trong vùng cáp** (không toàn khung — bài học R21: toàn khung bị giá cố định chi phối);<br>- mọi cặp khác vai → ứng viên → SSIM căn chỉnh → xem tay mẫu.<br>**Hình:** phân bố khoảng cách cùng vai vs khác vai + lưới cặp nghi ngờ | ALN-028 |
| R09 | Cáp 2 khác điều kiện ảnh | ⚠️ số cũ sai đo (CA-007) · hình **R09** | 📊 BÁO CÁO | EXP-012 in thành phần cáp mỗi fold. **Hình:** bảng nhiệt fold × cáp. Kết quả mô hình luôn báo theo cáp | ALN-028 |
| R10 | 114 cụm không độc lập, 3 cáp | ✅ (lý luận) | 📊 BÁO CÁO | câu giới hạn trong FID-001 + mọi báo cáo kết quả | — |
| R11 | Lớp hiếm | ✅ bent 15 · welded 17 · hình **S5** | 📊 BÁO CÁO | luôn báo số vết + KTC theo lớp, kể cả lớp < 30 | — |
| R12 | Một vết nhiều lớp | ✅ welded 15 / 17 · hình **S1** | 📊 BÁO CÁO | phân tầng cặp (vết, lớp) trong EXP-012 | ALN-028 |
| R13 | Mức lệch giữa fold | ✅ 53 / 193 · hình **H1** | 📊 BÁO CÁO | EXP-012 in phân bố mức mỗi fold. **Hình:** bảng nhiệt fold × mức | ALN-028 |
| R14 | **Thước / dải xanh che chưa đủ** | ✅ đã đo 26,7 % ảnh (EXP-013) · **bỏ khảo sát, vẫn che (QĐ 36)** | 🛡️ CODE | **Khảo sát (EXP-012):**<br>- tìm dải xanh (màu cố định) trên **mọi** ảnh Hydro: chiều cao dải, ảnh không có dải / dải lệch;<br>- box chạm mép dải.<br>**Hình:** phân bố chiều cao dải + ảnh lạ.<br>**Code:** che / cắt dải khi chuẩn hoá (FID-003) + test không cắt mất box | lần train đầu (đo sớm ở EXP-012) |
| R15 | Dải xanh = "Hydro" khi gộp | — | ⏳ ĐỂ SAU + 🛡️ CODE | che / cắt ở FID-003 (cùng code R14) | khi gộp dữ liệu |
| R16 | **Tên tệp / thư mục LineVue mang nhãn** | ✅ số V0: 1.250 `anomaly/` · 991 `good/` · tên `val_anomaly_…` | 🛡️ CODE | **Mã ảnh mờ:** mỗi ảnh có `opaque_image_id` (từ sha256); bảng nối mã → tên / nhãn / video **chỉ bộ chấm đọc**; bước gọi VLM / mô hình **chỉ nhận ảnh + mã mờ**.<br>**Test:**<br>(1) **hai ảnh khác nhãn phải cho prompt giống hệt, chỉ khác mã mờ** (tên lớp được phép nằm trong mẫu prompt cố định — class card bắt buộc nêu lớp; v1.6 ghi cấm tên lớp là **sai**, sửa theo FID-013);<br>(2) quét prompt + log: không có đường dẫn, tên tệp, mã video;<br>(3) manifest đầu vào mô hình không có cột nhãn;<br>(4) canary: nhét 1 tên tệp `val_anomaly_x` vào prompt → test phải **đỏ** | **trước lần gọi VLM zero-shot đầu tiên** |
| R17 | Tên tệp Hydro mang vị trí | ✅ (bài báo) | 🛡️ CODE | cùng module mã mờ R16, áp cho Hydro | trước VLM đầu tiên |
| R18 | 39 ảnh `old_defect_folder` | ✅ cùng 39 ảnh · hình **R21 / R18** · QĐ 29 (5) | 🛡️ CODE | manifest gold **từ chối** ảnh `old_defect_folder`; train chỉ sau chuẩn hoá cỡ / định dạng (FID-003) | dựng gold |
| R19 | Giá kim loại cố định | ⚠️ bằng chứng phụ: hình **R21 xem tay** | ⏳ ĐỂ SAU | ablation (gốc / che nền / cắt vùng cáp) khi có mô hình | sau baseline |
| R20 | **Video gold vào train** (kể cả dẫn xuất, checkpoint) | — (luật SRS-CS-003) | 🛡️ CODE | **Bộ chặn gold:** danh sách video gold khoá sha. Mọi lệnh train / gán nhãn giả / tạo cache đọc manifest, **dừng** nếu có ảnh (hoặc ảnh dẫn xuất, theo `source_video`) thuộc video gold. Checkpoint ghi kèm danh sách video đã học.<br>**Test canary:** cho 1 ảnh `ni_09` vào manifest train → lệnh phải dừng | lần train / gán nhãn giả đầu tiên |
| R21 | Trùng cắt ngang gold | ✅ 0 nhóm · hình **R21 / R18, R21 xem tay** | 🛡️ CODE | chạy lại `khao_sat_r21_r18.py` mỗi khi nhập ảnh mới (gắn vào kiểm kho dữ liệu) | khi nhập dữ liệu mới |
| R22 | Dataset ngoài trùng | — | ⏳ ĐỂ SAU | chạy kiểm trùng (như R21, trong vùng cáp) khi nhập bộ ngoài (SRS-DATA-007) | khi gộp bộ ngoài |
| R23 | **Checkpoint LVL nhiễm `ni_09`** | ✅ CONTAMINATED · hình **R23** · QĐ 29 | 🛡️ CODE | bộ chặn gold (R20) đọc danh sách video đã học của **mọi checkpoint** trước khi chấm gold; không có danh sách = `UNKNOWN_PROVENANCE` → **từ chối** | chấm gold |
| R24 | Pretrain đã thấy Hydro | ⛔ | ⛔ KHÔNG THỂ | ghi giới hạn; Hydro không làm cổng | — |
| R25 | Nhãn v1.5 | — (QĐ 10) | 🛡️ CODE | manifest ghi nguồn nhãn; bộ nạp nhãn **từ chối** nguồn v1.5; test | dựng gold / train |
| R26 | Chọn trên fold chấm | — (QĐ 26 (2)) | 🛡️ CODE | lệnh chọn checkpoint / ngưỡng chỉ được đọc fold hiệu chỉnh; đọc fold chấm khi chưa khoá cấu hình → dừng; test | lần train đầu |
| R27 | Đọc gold nhiều lần | — (SRS-CS-009) | 🛡️ CODE | **sổ đọc gold** chỉ ghi thêm (ai · lúc · tệp · chế độ · kết quả); lệnh chấm gold từ chối lần 2; test | chấm gold |
| R28 | Thử nhiều lần trên k-fold | — | 📋 QUY TRÌNH | mọi lần chạy ghi `RUN_HISTORY`; báo cáo ghi số lần thử | lần train đầu |
| R29 | **Gold vẽ từ nháp** | — | 📋 QUY TRÌNH + 🛡️ CODE | luật FID-002: người gán không thấy nháp. **Code:** task CVAT gold tạo ra phải có **0 annotation ban đầu** (kiểm khi xuất / nhập CVAT); ghi nguồn gốc từng lần gán | dựng gold |
| R30 | Anchor từ gold LineVue | — | 🛡️ CODE | sổ anchor có dòng dõi `anchor_id → ảnh nguồn → video → biến đổi → hash`; từ chối anchor có video gold hoặc không rõ nguồn; kiểm thêm hash cảm nhận | trước VLM đầu tiên |
| R31 | Nhãn giả trên ảnh gold | — | 🛡️ CODE | cùng bộ chặn R20 | gán nhãn giả |
| R32 | Fit tiền xử lý trên toàn bộ | — | 🛡️ CODE | FID train: tham số fit chỉ trên fold train; test | lần train đầu |
| R33 | Augment từ ảnh chấm | — | 🛡️ CODE | augment chỉ từ fold train; ảnh dẫn xuất ghi ảnh gốc | lần train đầu |
| R34 | Chọn khung theo kết quả | — | 📋 QUY TRÌNH | luật EXP-001: chọn khung không nhìn kết quả mô hình | EXP-001 |
| R35 | Số chẩn đoán lọt vào so mô hình | — (QĐ 26 (4)) | 🛡️ CODE | kết quả gắn cờ `diagnostic_only`; bảng so mô hình từ chối kết quả có cờ | Bước 2 |
| R36 | "Không box" ≠ "sạch" | ✅ xong EXP-012 T5a | 🛡️ CODE | **EXP-012:** gắn 3 trạng thái cho mọi khung (`CONFIRMED_CLEAN` / `DEFECT_PRESENT` / `UNKNOWN_OR_UNOBSERVABLE`); đếm từng loại. **Hình:** dải thời gian mỗi video (vết / sạch / hở). **Code:** khung UNKNOWN không vào tập âm | ALN-028 |
| R37 | Khung sạch gán theo vết gần nhất | ✅ xong EXP-012: chọn K1 | ✅ XONG | **EXP-012:** đo khoảng cách khung sạch → vết; so K1 (gần nhất) / K2 (theo đoạn) / K3 (kho âm). **Hình:** phân bố khoảng cách + số khung sạch mỗi vai | ALN-028 |
| R38 | Mức đổi theo lượt | ✅ hình **H6** | 📋 QUY TRÌNH | thêm câu "chấm theo lớp, không theo mức" vào FID-000 | — |
| R39 | Chuyên gia sót lỗi nhẹ | — (bài báo) | ⏳ ĐỂ SAU | khi có FP: trạng thái `ADJUDICATION_REQUIRED` + sổ bất đồng | sau baseline |
| R40 | Ảnh mẫu FID-007 ∩ fold chấm | ✅ QĐ 27 (4) | 🛡️ CODE | cùng sổ anchor R30; chọn anchor theo fold, chỉ từ phía train | trước VLM đầu tiên |

**Tóm tắt theo cách xử lý** (một mục có thể có 2 cách; đếm theo cách **chính**):

| Cách xử lý | Số | Mã |
|---|---|---|
| ✅ Đo xong, chỉ còn code K1–K3 trên manifest | 4 | R01–R04 |
| ✅ Khảo sát xong + đã quyết, còn code | 3 | R18, R21, R23 |
| 🔍 Khảo sát (EXP-012 / EXP-001) | 6 | R05, R06, R08, R14, R36, R37 |
| 🛡️ Code chặn (bộ chặn rò) | 13 | R16, R17, R20, R25, R26, R27, R29, R30, R31, R32, R33, R35, R40 |
| 📋 Quy trình | 3 | R28, R34, R38 |
| 📊 Báo cáo | 5 | R09–R13 |
| ⏳ Để sau | 4 | R15, R19, R22, R39 |
| ⛔ Không thể | 2 | R07, R24 |

Kiểm tổng: 4 + 3 + 6 + 13 + 3 + 5 + 4 + 2 = 40.

**Vì sao R16 / R17 phải là code, không phải khảo sát:**
- Rủi ro đã chắc chắn có (V0: tên tệp ghi sẵn `anomaly` / `good`). Khảo sát thêm không đổi gì.
- Cái cần là **chặn**: chỉ cần một lần gọi VLM có đường dẫn tệp trong prompt là mô hình đọc được đáp án.
- Lần gọi VLM đầu tiên sẽ là **baseline zero-shot** (QĐ 29) → bộ chặn R16 phải xong **trước** lần đó, để chính baseline không có nguy cơ rò.
- **Đính chính (v1.7, đọc code LVL V0):** `vlm_run.ask` mở ảnh bằng `Image.open`, **không** đưa đường dẫn vào prompt. Khả năng rò R16 ở nhánh local thấp hơn đánh giá trước; rủi ro nằm ở code mới, nhánh API và log. Mức hại không đổi. Thiết kế chi tiết: [ALN-FID-013](../../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) (ALN-047).

## 4. Tóm tắt
**Theo trạng thái** (40 mục; R08 tách 2 phần):
| Trạng thái | Số | Mã |
|---|---|---|
| ENFORCED | 0 | — |
| VERIFIED | 1 phần | R08 (chỉ trùng y hệt, trên manifest kho) |
| SIMULATED | 4 | R01–R04 |
| DECIDED | 18 | R05 (phương pháp), R09–R13, R15, R20, R22, R24–R28, R31, R35, R38, R40 |
| MỞ | 11 | R06, R16, R17, R29, R30, R32–R34, R36, R37, R39 |
| CHƯA KIỂM | 5 + 1 phần | R14, R18, R19, R21, R23 · R08 (gần trùng) |
| NOT_AVAILABLE | 1 | R07 |

Kiểm tổng: 4 + 18 + 11 + 5 + 1 = 39 mục, cộng R08 (1 phần VERIFIED + 1 phần CHƯA KIỂM) = 40.

**Theo cấp:**
- A rò thật — 20: R01–R04, R16, R20–R23, R26–R35, R40.
- B rò gần / dấu hiệu tắt — 9: R05, R07, R08, R14, R15, R17–R19, R24.
- C bất ổn — 6: R06, R09–R13.
- D bất định nhãn — 5: R25, R36–R39.

## 5. Đồng thuận tư vấn + việc chờ Andy
**Đã áp vào v0.2** (CONS-012 §3; ✓ = nguồn đồng ý hoặc đề xuất):
| Thay đổi | Copilot | Grok | GPT |
|---|---|---|---|
| Tách cấp rò / bất ổn (+ D bất định nhãn) | ✓ 3 cấp | ✓ 2 nhóm | ✓ 3 vấn đề, có bất định nhãn |
| Trạng thái 4 tầng, R25 / R01–R04 không còn "CHẶN" | — | — | ✓ |
| Cột mức hại riêng với trạng thái | ✓ ngầm | ✓ | ✓ ngầm |
| Cổng A / B / C | — | ✓ (trộn cổng — đã sửa) | ✓ |
| R40 class card ∩ fold chấm | ✓ | — | ✓ (R30 dòng dõi) |
| R14 / R16 / R23 / R29 mức hại cực cao | ✓ R14 / R16 / R29 | ✓ | ✓ |
| R07 `NOT_AVAILABLE` + giới hạn | ✓ quan trọng | ✓ | ✓ |
| Điều kiện chi tiết R05 / R06 / R08 / R16 / R18 / R19 / R20 / R23 / R27 / R29 / R30 / R32 / R33 / R36 / R37 / R39 | — | — | ✓ |
| Không rút gọn danh mục (Andy Tin #189) | — | ✗ muốn rút gọn | — |

**Bộ kiểm rò EXP-012** (GPT, 3 / 3 đồng ý gói cổng A):
- 4 nhóm: (1) toàn vẹn phép chia K1–K4 · (2) nhiễm nội dung R08 / R14 · (3) khung sạch R36 / R37 · (4) nguồn gốc L06 (+ R07 `NOT_AVAILABLE`).
- Mỗi kiểm ghi:
  - `status` PASS / FAIL / INCONCLUSIVE / NOT_APPLICABLE;
  - `checked_count`, `violation_count`;
  - `evidence_path`;
  - `input_manifest_sha256`, `config_sha256`;
  - `code_version`, `timestamp`;
  - `limitations`.
- **INCONCLUSIVE không tự thành PASS.**
- Không tự sửa rồi tự tuyên PASS → lưu: manifest trước · báo vi phạm · quyết định xử lý · manifest sau · kiểm lại.
- Kết luận theo nhóm: rò cấu trúc · rò trùng · phơi nhiễm thời gian · khung sạch · nguồn gốc · phơi nhiễm lúc huấn luyện trước (KNOWN / UNKNOWN / NOT_VERIFIABLE).
- **ALN-028 nhận một đặc tả phép chia đủ 8 phần** (GPT):
  1. đơn vị chia;
  2. luật gom cùng ảnh + 2 mặt;
  3. vùng đệm;
  4. khung sạch;
  5. trùng / gần trùng;
  6. seed + thuật toán;
  7. manifest có hash;
  8. bộ kiểm.

**Andy đã quyết (QĐ 27, Tin #215 "đồng ý duyệt trên"):** câu 1 — duyệt; câu 2 — **(a)**. Câu 3 (R40): hỏi lại (Claude chưa đề xuất) → **QĐ 27 (4)**, Tin #221 "đồng ý cladue": chỉ cho người; khi vào prompt → anchor theo fold từ phía train, không từ video gold, có dòng dõi, không dành riêng tập dữ liệu.

**Các câu đã hỏi (Tin #214):**
1. **Duyệt v0.2** là "danh mục rủi ro chính thức, chưa phải bản phát hành phép chia"?
2. **R05 cỡ vùng đệm:**
   - (a) **giữ QĐ 26 (3)** — đặc tả khoá ghi phương pháp + **cỡ tạm**, cỡ cuối sau Bước 2; không đổi phép gán (Claude đề xuất). Lý do: GPT muốn chốt cỡ trước ALN-028, nhưng cỡ cần Bước 2, Bước 2 cần train, train cần phép chia đã khoá → vòng lặp;
   - (b) **theo GPT** — chốt cỡ trước ALN-028 chỉ bằng đo không cần mô hình.
3. **R40:** 51 ảnh mẫu FID-007 dùng cho ai?
   - (a) chỉ người vẽ;
   - (b) cả prompt / class card VLM → ảnh mẫu theo fold.

**Không nhận** (lý do ở CONS-012 §5):
- xếp R04 đầu danh sách việc;
- vùng đệm ±3–5 ảnh (trái QĐ 26 (3));
- R14 / R16 / R21 / R23 / R29 chặn phép gán Hydro;
- R30 mức thấp;
- rút gọn danh mục;
- suy vị trí từ `anomaly_id`;
- vẽ hình mới cho cụm (đã có H2).

**Việc kéo theo:**
- tạo việc backlog cổng B "kiểm LineVue trước gold / Baseline A" (R16 / R18 / R21 / R23 / R29 / R30);
- luật R29 → FID-002;
- R40 → FID-007 §3.5;
- R16 định danh 3 loại → SOFTWARE_ARCHITECTURE;
- R38 → FID-000.

## 6. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (ALN-046; Andy Tin #189 + QĐ 26 (6)): 39 mục R01–R39, 6 nhóm; gom REF-010 L1–L8 · CONS-010 L06–L14 · REF-007 · EXP-000 / 010; V0 mới: tên tệp / thư mục LineVue mang nhãn (R16) |
| v0.2 | 2026-10-30 | Áp đồng thuận CONS-012 v0.3 (Andy Tin #213): §0 bảng hành động theo cổng A / B / C · 4 cấp A–D · **trạng thái 4 tầng** (R25 → DECIDED, R01–R04 → SIMULATED — sửa CA-006) · cột mức hại · thêm **R40** · R07 → NOT_AVAILABLE (V0 không có metadata vị trí) · R14 tách R15 + kiểm sát mép · điều kiện chi tiết GPT cho 16 mục · R18 / R19 bỏ quyết định sớm · trỏ H2 / H4 · §5 bảng đồng thuận + bộ kiểm EXP-012 + 3 câu chờ Andy |
| v1.0 | 2026-10-30 | **APPROVED** (QĐ 27, Andy Tin #215): danh mục rủi ro chính thức, chưa phải bản phát hành phép chia; R05 (a). R40 chưa quyết |
| v1.1 | 2026-10-30 | R40 → DECIDED (QĐ 27 (4), Andy Tin #221); bảng tóm tắt sửa số (DECIDED 18 · MỞ 11) |
| v1.2 | 2026-10-30 | Thêm **§3b bảng bằng chứng** (tên · nguồn · giải thích · số + hình · proof · còn nghiên cứu gì · mức → khảo sát?) + §3c trả lời gọn (Andy Tin #225). Không đổi trạng thái / quyết định |
| v1.3 | 2026-10-30 | Thêm **§3d hình minh hoạ theo từng rủi ro** (Andy Tin #229): 6 hình mới vẽ từ dữ liệu thật (`figs_rpt007.py`: R01 · R03 · R06 · R09 · R14 · R36) + 9 hình EXP-010 / REF-010, mỗi hình có "nhìn vào đâu". Ghi chú trung thực R09: ô cáp 2 gần trung vị không mờ rõ bằng mắt — chắc chắn "khác điều kiện ảnh", "mờ" là theo phép đo. Không đổi trạng thái / quyết định |
| v1.4 | 2026-10-30 | **Khảo sát QĐ 28** (Andy Tin #233): §3e kết quả R23 / R21 / R18 + 3 hình mới + 2 script / 2 JSON. **R23: `new_inspection_09` NHIỄM** trong checkpoint EXP-056 (3 ảnh train) · R21: 0 cắt ngang gold (gần trùng dHash = báo nhầm do giá cố định) · R18: cùng 39 ảnh `old_defect_folder`. §0 thêm cột "Khảo sát?"; §3b / §3c / §3d cập nhật. 2 câu chờ Andy |
| v1.5 | 2026-10-30 | §3e câu 1 → **QĐ 29** (Andy Tin #239): zero-shot làm baseline chính; R23 trạng thái cập nhật. Câu 2 (39 ảnh) còn chờ → cùng ngày QĐ 29 (5) (Tin #241): không vào gold, R18 → DECIDED |
| v1.6 | 2026-10-30 | Thêm **§3f kế hoạch xử lý từng rủi ro** (Andy Tin #243): mỗi mục ghi đã làm (proof · hình) · cách xử lý (✅ / 🔍 / 🛡️ / 📋 / 📊 / ⏳ / ⛔) · làm thế nào + hình sẽ có + test · trước bước nào. 13 mục cần code → đề xuất việc backlog "bộ chặn rò", làm trước lần gọi VLM zero-shot đầu tiên. Không đổi quyết định |
| v1.7 | 2026-10-30 | Đính chính §3f R16: bỏ test "cấm tên 7 lớp trong prompt" (sai — class card phải nêu lớp) → bất biến "prompt chỉ khác mã mờ"; ghi V0 `vlm_run.ask` không đưa đường dẫn vào prompt; trỏ ALN-FID-013 |
| v1.8 | 2026-10-30 | Kết quả đợt A1 ALN-047 ở §3f: 10 mục `IMPLEMENTED_UNWIRED`, kiểm trên 7.039 ảnh thật; vẫn 0 ENFORCED. QĐ 29 (5) thu chặt bởi QĐ 30 (`old_defect_folder` QUARANTINED) |
| v1.9 | 2026-10-30 | Kết quả đợt A2: thêm R26, R30, R35, R40 → 14 / 16 mục `IMPLEMENTED_UNWIRED`; vẫn 0 ENFORCED |
| v2.4 | 2026-10-31 | Sửa lệch R17: §0 cổng "—" / §3b "không chặn" trái §3f "CODE" (code đã có: `leak_guard.HYDRO_RE`, FID-013) → R17 vào cổng B cùng R16, §3b ghi code. Mức hại giữ "thấp". Andy "ok" (phiên 2026-10-31, hàng đợi #258). Word chưa sinh lại |
| v2.3 | 2026-10-30 | Thêm §0a: phần nào bỏ, phần nào giữ (Andy Tin #411); sửa R05, R08, R14, R36, R37 ở §3b / §3f; sinh Word v2.3 |
| v2.2 | 2026-10-30 | QĐ 36: R14 không khảo sát thêm, vẫn che; R05 giữ ±0,5 s, không đo cỡ cuối. Word chưa sinh lại |
| v2.1 | 2026-10-30 | EXP-013: R14 đã đo; R08 ACCEPTED_RISK (QĐ 35). Word chưa sinh lại |
| v2.0 | 2026-10-30 | **Đính chính R09 (CA-007):** "cáp 2 mờ 10–20 lần" là sai đo, vùng đo rơi vào nền; bỏ khỏi proof; đo lại ở EXP-012 T9. Không đổi quyết định |
