# ALN-EXP-114 — Vùng li ti: đo vạch mảnh sáng / tối · tản hướng · giao cắt (đổi cái mắt thấy thành số)
ID: ALN-EXP-114 | Version: v1.1 | Status: **DONE — KHÔNG ĐẠT** (README APPROVED QĐ 299, Andy Tin #1504 "OK" / #1505 "duyệt") | Date: 2026-11-14
Truy vết: kế hoạch chuẩn [ALN-RPT-046 v1.5](../../docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md) **V11** (EXP-B vùng dày đặc — phần A: đặc trưng vùng li ti) · P6 [DOUBLE_CHECK §6](../../docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/DOUBLE_CHECK_COPILOT_20261114.md) · tiếp [EXP-072 v0.2 §5](../ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/README.md) · QĐ 225 điểm 7 | Bước pipeline: 8 (Stage 1 — chuẩn vẽ / đặc tính)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-114/` (ngoài git) | Dự án: AutoLine | Train: KHÔNG | Chi phí: 0 USD, CPU, vài phút

---

## 0. Vì sao làm (lời Andy)
- Tin #1478: *"CHUẨN THÌ PHẢI CÓ SỐ ĐO VÀ NGƯỠNG. ĐÃ CÓ CHƯA VÀ NGUYÊN TẮC THUẬT TOÁN NÀO"* → chưa có.
- EXP-072 với nhãn Andy (Tin #1498): **KHÔNG có ngưỡng** — thước cũ chỉ đếm **vết tối** (tương phản ≥ 0,30) → đếm **0 vết** ở ô 1 · 22 · 24 mà mắt Andy thấy rõ vùng li ti.
- Tin #1502: *"CLAUDE PHẢI CÓ SỐ LIỆU MỚI ĐOÁN VẬY"* — Claude đoán bằng mắt (khớp Andy 8 / 8 ca rõ). Claude mô tả cái mắt thấy thành 3 đặc điểm đo được → Andy Tin #1503 *"OK"* cho viết README này.

## 1. Câu hỏi · giả thuyết
**Câu hỏi:** 3 số đo dưới đây có tách **vùng li ti (V)** khỏi **vết rời (R)** trên đúng 40 ô EXP-072 đã có nhãn Andy không?
| # | Số đo (cái mắt thấy) | Giả thuyết |
|---|---|---|
| **M1** | **Mật độ vạch mảnh**: số đoạn vạch (sáng **và** tối, bề rộng < 1/3 sợi) / sợi² trong box | V > R |
| **M2** | **Tản hướng**: các đoạn vạch đi nhiều hướng — `1 − |mean e^{2iθ}|` (0 = cùng hướng, 1 = mọi hướng) + tỉ lệ đoạn lệch trục sợi > 10° | V > R |
| **M3** | **Giao cắt**: số điểm vạch cắt nhau (điểm khung xương ≥ 3 nhánh) / sợi² | V > R |

## 2. Dữ liệu
- 40 ô [EXP-072 phiếu](../ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/figs/andy_cham_vung_roi.csv): box GPT trên ảnh gốc `data/raw/linevue/` (11 video) · nhãn Andy V = ô 1 · 22 · 24 · 27 (deposit) · 29, còn lại R.
- **Lọc trùng trước khi đo:** ô 3 = 23 = 31 (Andy xác nhận) → 1 mẫu; ô 1 / 22 cùng ảnh `f00076893` → nếu box chồng (IoU > 0) tính 1 mẫu. → V ≈ 4–5 · R ≈ 33.
- Bề rộng sợi từng video: `experiments/ALN-EXP-044_…/soi_px.json` (bảng đang dùng ở `configs/stage1_nhap.yaml`).
- Không dùng: gold E3 · video nghiệm thu `_09` / `_14` ngoài phạm vi đã có trong phiếu (chỉ đo, không train) · nhãn LineVue v1.5 (QĐ 92).

## 3. Cách đo (khoá trước — không chỉnh tham số theo nhãn)
1. Cắt **đúng box** (vùng Andy chấm). Đổi sang xám, chuẩn hoá theo trung vị / MAD **nền cùng ảnh** (6 cửa sổ cáp lành cạnh box, cùng cỡ — họ `z6_nen_box` của từ điển đặc tính).
2. **Lọc đường mảnh Hessian nhiều thang** (OpenCV + numpy, không cài thêm thư viện): σ = **0,05 · 0,08 · 0,12 × bề rộng sợi** (vạch < 1/3 sợi — mốc Hydro S1 light / important). Hai nhánh: **sáng** (λ₂ < 0) và **tối** (λ₂ > 0).
3. Ngưỡng đáp ứng = **p95 đáp ứng của 6 cửa sổ nền** cùng ảnh (cố định, không dò theo nhãn) → mask vạch → làm mảnh (khung xương Zhang-Suen) → bỏ đoạn < 0,3 sợi.
4. **Loại vân sợi bình thường:** khe giữa sợi và mép sáng sợi chạy **song song trục sợi** (trục ước từ structure tensor của nền). M1 / M3 tính 2 cách: (a) mọi đoạn · (b) chỉ đoạn lệch trục > 10° — báo cả hai.
5. Tính M1 · M2 · M3 cho nhánh sáng, tối, gộp.
6. 
**Máy gọi ô nào là vùng li ti** (Andy Tin #1506 — [ve_may_goi_v.py](ve_may_goi_v.py)): ở ngưỡng Youden giao cắt sáng ≥ 1,577 / sợi², máy gọi **12 ô** = **4 đúng** (1 · 24 · 29 · 27) + **8 sai** (6 · 12 · 17 · 20 · 33 · 34 · 36 · 40) → **P 0,33 · R 1,0** (bắt hết 4 V nhưng 2 / 3 là báo sai). Ô sai chủ yếu là box **hẹp / nhỏ**: 1–2 điểm giao chia diện tích nhỏ ra số lớn (ô 12: 1 điểm ÷ 0,2 sợi² = 4,9) → chia theo diện tích không ổn với box nhỏ.

![máy gọi vùng li ti](figs/may_goi_vung_li_ti.png)

**Andy xem lại 3 ô máy "sai" (Tin #1507, nguyên văn):** *"12: nhìn kỹ thì có nhiều chấm chân li ti nhưng gom lại thành 1 vết, mắt người không nhận rõ do các vùng chân li ti này gom về hội tụ và có thể vẽ thành 1 — tôi vẽ là rời. Hình 33, 17: máy không sai khi nhìn kỹ vào, còn mắt người xem đó là 1 cụm gom lại 1 vết rời."*
→ Ô 12 · 17 · 33: **máy thấy đúng cấu trúc li ti thật**; khác nhau ở **quy ước vẽ**: các chấm li ti **hội tụ theo một đường** → người vẽ **1 box vết rời (R)**. Vùng li ti (V) = các vạch **rải ra nhiều hướng / phủ một diện**, không gom về một đường.
**Ô 20 (Andy Tin #1508, nguyên văn):** *"ô 20 là trường hợp hơi khác, nó không phải scratch, mà là vật liệu bị dư nhô lên bề mặt, có thể rỗ trong lúc sử dụng hay là rỗ trong quá trình chế tạo sợi. và vùng rỗ này có nhiều chấm nhô lên chạy thành hình long dọc cạnh cáp"* → không phải scratch; **chấm nhô / rỗ chạy dọc mép sợi** — máy bắt chi tiết đúng, nhưng là **hiện tượng khác lớp** → **OTHER** (Andy Tin #1513: *"ô 20 không nhiều, có thể cho vào other lớp khác"*; L3 gần nhất `OXIDATION_PITTING`). → vùng li ti cần **tách theo lớp** trước khi đo (chấm nhô / rỗ ≠ vạch xước).
**Ô 6 · 17 · 33 (Andy Tin #1509, nguyên văn):** *"ô 6, 17, 33 là trường hợp rất thông dụng xước dọc của LineVue — phóng to sẽ thấy vùng li ti, nhưng mắt người thì thấy gom lại"* → **xước dọc LineVue thông thường** = R; chi tiết li ti chỉ thấy khi phóng to. **Bài học thang đo:** người phán ở **thang sợi** (nhìn cả vết), máy đang đo ở **thang vài px** → máy luôn thấy "li ti" trong xước dọc. Đo lại phải tính ở thang người nhìn (làm mờ / gom theo bề rộng sợi rồi mới đếm đường riêng) + số đo "hội tụ một đường".
Tổng 8 ô máy "sai": 6 · 12 · 17 · 33 = cấu trúc li ti thật nhưng gom 1 vết (quy ước R) · 20 = chấm nhô / rỗ, khác lớp · 34 · 36 · 40 = chưa xem.
**Ô 20 (OTHER — chấm nhô / rỗ) so với scratch** (Andy Tin #1514; số có sẵn EXP-072 + EXP-114, không đo lại; R = 28 ô scratch rời, V = 4): ô 20 khác rõ nhất ở **vết tối nhiều + sát nhau**: số vết tối 11 (R p50 2, cao hơn 89 % R) · mật độ vết tối 4,0 / sợi² (R p50 1,24, cao hơn **96 %** R; V p50 0,12) · khoảng cách vết gần nhất **0,14 sợi** (R p50 0,28, thấp hơn 88 % R; V p50 0,71). Vạch sáng / phủ diện tích ≈ trung vị R (không khác). → dấu hiệu ứng viên: **chuỗi chấm tối dày, sát nhau dọc mép sợi** ↔ scratch (ít vết, thưa hơn) ↔ vùng li ti (vạch sáng, vết tối thưa). **n = 1** → chỉ là gợi ý, chưa phải ngưỡng; GPT gọi ô 20 là "Long scratch".
→ Số đo còn thiếu: **độ "hội tụ một đường"** của đám chấm / vạch — bề rộng đám đo vuông góc trục chính (sợi) · tỉ lệ dài / rộng của đám · số đường riêng. Giao cắt / mật độ chỉ nói "có nhiều chi tiết", không nói "gom một đường hay rải một diện".

**Kiểm máy có thấy cái mắt thấy:** tấm 40 ô vẽ khung xương lên ảnh (đỏ = sáng, xanh = tối) → `figs/khung_xuong_40_o.png` để Andy nhìn.

## 4. Đánh giá · tiêu chí (ghi trước)
- AUC V ↔ R từng số đo · **KTC 95 % bootstrap theo video** (2.000 lần) · ngưỡng Youden · số V / R bị xếp sai ở ngưỡng đó (liệt kê ô).
- **Tín hiệu ĐẠT:** ≥ 1 số đo AUC ≥ 0,80 **và** cận dưới KTC > 0,5, **và** tấm khung xương cho thấy máy bắt được vạch ở ô 1 · 22 · 24.
- **KHÔNG ĐẠT:** mọi AUC < 0,70 hoặc KTC chứa 0,5 → dừng hướng pixel cho vùng li ti, đề xuất nhánh nhìn ảnh (DINOv2-kNN / VLM, README riêng).
- **Giới hạn ghi thật:** V chỉ ~4–5 mẫu và **nhãn đã thấy trước khi viết README** → kết quả này chỉ là **tín hiệu**, **không phải ngưỡng chuẩn**. Ngưỡng chỉ được ghi vào REF-018 (trạng thái MEASURED, quyền gắn cờ) sau bước 5.

## 5. Nếu ĐẠT — bước xác nhận (cần duyệt riêng khi tới)
Tấm chấm mới **có chủ đích ~20 V + 20 R** (chọn theo số đo M1–M3, từ video khác 40 ô này, cả scratch lẫn deposit overheating như ô 27), Andy chấm **mù — Claude không gợi ý** (CA-050) → AUC + ngưỡng trên tập mới = ngưỡng đưa vào REF-018 V3 (`DENSE_REGION`, Phần D: chỉ gắn cờ).

## 6. Rủi ro
- n V rất nhỏ → KTC rộng; có thể "không kết luận" dù số đo đúng.
- Mép sáng sợi / phản xạ cũng là vạch sáng mảnh → bước 3.4 lọc theo hướng có thể chưa đủ; xem tấm khung xương.
- Box GPT có thể không ôm hết vùng → đo trong box đúng như Andy đã chấm, không nới.

## 7. Kết quả (14/11 — `do_vach_manh.py`, tham số §3 không chỉnh)
Nhãn từ [andy_cham_vung_roi.csv](../ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/figs/andy_cham_vung_roi.csv) Andy cập nhật (Tin #1504): V = 1 · 22 · 24 · 27 · 29; **ô 27 giữ lớp scratch** (bản chất quan sát là deposit nhưng lúc này chưa chuyển). Lọc trùng (§2): 3 = 23 = 31 + ô cùng ảnh chồng box (22 ← 1 · 13 · 25 · 26 · 37) → **V 4 · R 29 · 11 video**. Số: `runs/ALN-EXP-114/ket_qua.json`.

| Số đo (6 mạnh nhất) | AUC V ↔ R [KTC 95 % theo video] | V (ô: giá trị) | R p10 / p50 / p90 |
|---|---|---|---|
| sáng · M3 giao cắt / sợi² | **0,87 [0,70–0,98]** | 1: 3,7 · 24: 5,0 · 27: 1,6 · 29: 2,4 | 0 / 0 / 2,9 |
| gộp · M3 giao cắt / sợi² | 0,82 [0,62–0,97] | 7,4 · 5,4 · 3,7 · 5,2 | 0 / 1,1 / 6,6 |
| tối · M3 giao cắt / sợi² | 0,76 [0,63–0,90] | | |
| tối · M1 mật độ vạch | 0,66 [0,53–0,84] | | |
| sáng · M1 mật độ vạch | 0,63 [0,36–0,87] | | |
| M1b / M2b (đoạn lệch trục > 10°) | ≈ 0,5 — **0 đoạn lệch ở mọi ô** | | |

![khung xương 40 ô](figs/khung_xuong_40_o.png)
![phân bố](figs/phan_bo.png)

**Kiểm máy có thấy cái mắt thấy (tiêu chí bắt buộc §4) — KHÔNG:** nhìn tấm khung xương, ở ô 1 · 22 · 24 máy bắt chủ yếu **mép / khe sợi dài** (vạch đỏ / xanh chạy dọc sợi) + vài mẩu ngắn; **mạng vạch xước mảnh cắt chéo mà mắt Andy thấy hầu như không được bắt**. Xác nhận bằng số: **0 đoạn lệch trục sợi > 10° ở mọi ô**, tản hướng ≈ 0 → máy đang đo vân / mép sợi.
→ AUC 0,87 của "giao cắt" **không tin được**: điểm "giao" chủ yếu là nhánh vụn trên khung xương của mép sợi trong box V (box V rộng, cắt qua khe sợi nhiều hơn), không phải chỗ vết xước cắt nhau.

## 8. Kết luận — KHÔNG ĐẠT theo tiêu chí ghi trước · Andy đánh giá thuật toán TỐT, thiếu ngưỡng thang người

**Andy (Tin #1510, nguyên văn):** *"chính xác, tôi cho rằng máy đang dùng thuật toán tốt. cần có ngưỡng nhận biết chấp nhận giữa người và máy. vì nếu người dùng kính hiển vi thì sẽ thấy vùng li ti."*
→ Đọc lại: máy đo ở thang chi tiết (như kính hiển vi) và thấy **đúng** cấu trúc li ti (ô 6 · 12 · 17 · 33 Andy xác nhận là li ti thật). Cái thiếu **không phải thuật toán thấy**, mà là **ngưỡng nhận biết người ↔ máy**: ở thang nào thì người coi các chi tiết là "gom một vết" (R) hay "vùng" (V). Kết luận tiêu chí §4 giữ nguyên (trượt vế 2 ở ô V: vạch máy chủ yếu dọc mép sợi) — **không đưa số vào REF-018**; hướng tiếp đổi theo Andy: hiệu chỉnh ngưỡng thang người (§9).

1. Tiêu chí §4 đòi **cả** AUC **và** máy bắt được vạch ở ô 1 · 22 · 24 → **trượt vế 2** → không đưa số nào vào REF-018.
2. Nguyên nhân (ghi thật, chưa kiểm): (a) σ ≥ 0,05 sợi ≈ 3,5 px **thô hơn** vạch xước li ti (1–2 px); (b) ngưỡng p95 nền bị **mép sợi** (vạch mạnh) đẩy cao → vạch mảnh yếu rơi dưới ngưỡng; (c) chỉ 4 mẫu V.
3. Không chỉnh σ / ngưỡng rồi chạy lại trên **cùng 40 ô** (đã thấy nhãn → tự khớp). Hướng tiếp (README mới, Andy chọn): **lấy thêm mẫu V** — gộp vào V4 pilot EXP-113 (10 ROI vùng dày, vẽ mù) — rồi đo lại với σ nhỏ (theo px, không theo sợi) + bỏ mép sợi trước khi ngưỡng; và / hoặc nhánh nhìn ảnh (DINOv2-kNN / VLM) trên cùng tập mới.

## 9. Hướng tiếp (đề xuất — README mới, chờ Andy)
**Hiệu chỉnh "ngưỡng nhận biết người ↔ máy"** bằng **thang gom** S (đơn vị sợi): trước khi đếm, gom các chi tiết cách nhau < S thành một (làm mờ / nối theo S) → đếm **số đường riêng** + **bề rộng đám vuông góc trục** + tản hướng. Quét S = 0,05 → 1 sợi; với mỗi S đo độ khớp máy ↔ Andy (V / R). **S\*** = thang khớp nhất = "mắt người nhìn ở thang này". Hiệu chỉnh trên 40 ô hiện có (có nhãn) → **kiểm trên tập mới mù** (V4 pilot 10 ROI vùng dày + R lấy thêm) → đạt mới ghi S\* + ngưỡng vào REF-018 (`DENSE_REGION`, chỉ gắn cờ). Giữ cả 2 tầng: máy vẫn lưu chi tiết thang hiển vi (cờ "li ti vi mô"), quyết V / R ở thang S\*.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.1 DONE | 2026-11-14 | chạy · §7 / §8 KHÔNG ĐẠT (máy đo mép sợi, không thấy vạch li ti; AUC giao cắt 0,87 không tin) |
| v1.0 APPROVED | 2026-11-14 | **QĐ 299** Andy Tin #1504 "OK" + #1505 "duyệt experiments/ALN-EXP-114…/README.md" |
| v0.1 DRAFT | 2026-11-14 | Andy Tin #1503 "OK" cho viết (sau Tin #1502 "phải có số liệu") |
