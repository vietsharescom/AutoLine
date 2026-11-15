# ALN-EXP-120 — Xếp hạng 7 box hiện trước trên cấu hình B: điểm RF ↔ điểm A (logistic RF + hình học + pixel)
ID: ALN-EXP-120 | Version: v1.1 | Status: **DONE — KHÔNG ĐẠT** (README APPROVED QĐ 312, Andy Tin #1590) | Date: 2026-11-14
Truy vết: [QĐ 311](../../docs/records/source/20261114_andy_aln_qd311_stage1_nhap_cau_hinh_b.md) (nháp = B) · [EXP-119](../ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/README.md) §6 (R@7 0,53 → @15 0,74: vết đúng đứng sau rác) · [EXP-106](../ALN-EXP-106_20261113_RF_DAC_TRUNG_BANG_DINO_XEP_HANG/README.md) (điểm A; gộp dài làm hỏng) · [ALN-CONS-069](../../docs/records/consultations/ALN-CONS-069_20261114_CONSULTATION_REPORT_GPT_EXP119_BO_LUAT_XOA.md) §7–§8 (GPT + Copilot) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-120/` | Train: KHÔNG train detector (logistic trên đặc trưng box) | Chi phí: 0 USD, CPU máy Andy (QĐ 201) · dự đoán RF + pixel đã lưu

---

## 0. Vì sao
B (QĐ 311) không mất vết nhưng người xoá ~4,5 box rác / ảnh: điểm RF xếp rác trên vết thật (vết bị cắt khỏi top-7 có điểm RF trung vị 0,06–0,12 — EXP-102). EXP-106 đo điểm A khi **còn gate 0,3 + gộp dài** → gộp dài làm hỏng (R 0,42 → 0,28–0,30); chẩn đoán phụ tắt gộp: A Q4 R 0,47 > RF 0,43. **Chưa ai đo A trên B.**

## 1. Câu hỏi
Trên cấu hình B (cùng kho box, cùng NMS, cùng dải cáp, không gate, không gộp), chọn 7 box hiện trước bằng **điểm A** thay điểm RF có **bớt box rác trong 7 box đầu** mà **không mất vết**?

## 2. Dữ liệu
Pilot 23 ảnh / 76 vết / 15 video (RF out-of-fold 2 seed) — học + đánh giá bỏ-1-video · Q4 30 ảnh / 55 vết / 10 video (3 seed) — **chỉ chẩn đoán, 1 lần** (chung video với pilot — V3 §4). ⛔ Không E3 · không `_09` / `_14` · không nhãn LineVue v1.5 (QĐ 92).

## 2a. Đối chiếu EXP-106 gốc (GPT lần 3 hỏi — CONS-069 §10) · V0 đọc code + README
| Câu | EXP-106 thực tế | Nguồn |
|---|---|---|
| Logistic A fit trên box RF hay box vẽ tay? | **Box RF** sau NMS IoU 0,5, mọi ảnh, không gate (`hang.append(... "box": bx, "y": y)` từ `raw(s)`) | `xh106.py:6 · 163 · 178` · README §3.1 |
| Nhãn? | y = 1 khi IoU ≥ 0,3 với một vết; box chỉ trong `bat_dinh` → bỏ; còn lại y = 0 (không ghép 1–1) | §3.1 |
| Chia video? | logistic + kNN bỏ-1-video; `StandardScaler` trong pipeline fit trên phần học | `xh106.py:251–253` |
| RF dự đoán OOF theo video? | pilot = 5 fold RF (EXP-021 / 022 / 026), **0 video chung train ↔ kiểm** | EXP-022 README |
| Điểm A tính trên box nào? | box RF thô sau NMS (trước gate / gộp); gate + gộp áp **sau** khi xếp → gộp dài làm hỏng (R 0,28–0,30) | §3.5 · §4 |
| Vì sao kế hoạch RPT-046 ghi "EXP-106 đo trên box vẽ tay"? | Ý gốc = **thước chấm** là box Andy vẽ chưa chuẩn (CA-048), không phải box học; câu chữ mơ hồ → đã làm rõ RPT-046 + CA-051 | CA-048 |
→ **EXP-120 dùng lại đúng phân phối của EXP-106 (box RF), không phải bài toán chuyển miền.** Giới hạn còn đúng của RPT-046: **thước chấm vẫn là box Andy vẽ chưa chuẩn** (CA-048) — EXP-120 cũng chấm theo thước này (+ thước + audit); kết luận chính thức chờ quy chuẩn vẽ V4. Mô hình **không bê nguyên**: fit lại trong từng lượt bỏ-1-video trên box của B.

## 2b. Định nghĩa 7 đặc trưng nhóm A (khoá, = `xh108.dac_trung` + EXP-106 bổ sung)
| Đặc trưng | Công thức | Ghi chú |
|---|---|---|
| `rf` | điểm RF-DETR của box | đầu vào, không phải nhãn |
| `dai_soi` · `rong_soi` | cạnh dài / ngắn box ÷ bề rộng sợi px (bảng sợi EXP-044, khoá sha) | thiếu sợi → 1,0 + cờ |
| `ti_le_canh` | cạnh dài ÷ max(cạnh ngắn, 1e-6) | |
| `p1` | max `ti_le_tuong_phan` của các **vết pixel v3** có tâm trong box; không có → 0 | vết pixel = đầu ra thuật toán pixel EXP-066 (`runs/ALN-EXP-066/pixel/`, khoá sha) — **không dùng nhãn GT** |
| `mat_do_px` | số vết pixel trong box ÷ diện tích box (sợi²) | sửa thiên cỡ (bài học EXP-108) |
| `ti_le_dt_px` | diện tích box có vết pixel ÷ diện tích box | |
Giá trị thiếu / NaN → 0 + đếm số box bị thay; không cắt ngoại lệ.

## 3. Cách làm (khoá trước)
1. Box = box RF sau NMS IoU 0,5, lọc tâm trong dải cáp 8 px (đúng B / `stage1_lo`).
2. Đặc trưng nhóm A (y như EXP-106 §3.2): điểm RF · dài / sợi · rộng / sợi · tỉ lệ cạnh · P1 tương phản lớn nhất · mật độ vết pixel · tỉ lệ diện tích có vết pixel.
3. Nhãn (2 biến thể, so cùng lúc):
   - **A** — như EXP-106: y = 1 khi IoU ≥ 0,3 với một vết · box chỉ trong `bat_dinh` → bỏ (UNCERTAIN) · còn lại y = 0.
   - **A₁** — ghép **1–1 toàn ảnh** (GPT CONS-069 §8 / §10): `score.match` (Hungarian — **nhiều cặp hợp lệ nhất trước, tổng IoU lớn nhất sau**, FID-005 §3.2; cặp hợp lệ IoU ≥ 0,3) → mỗi box ≤ 1 vết, mỗi vết ≤ 1 box. Box ghép được → dương; box IoU ≥ 0,3 với vết nhưng không được ghép (trùng / mảnh) → **UNCERTAIN** (bỏ khỏi học).
   - **Âm** (cả A và A₁) = box không IoU ≥ 0,3 với vết nào **và** không nằm trong `bat_dinh` **và** (ở A-clean) không trùng box `vet_chua_ve` audit EXP-045. Không có người xác nhận từng box âm (≈ 100 box / ảnh) → nhiễu âm còn lại báo bằng độ nhạy thước gốc ↔ thước + audit.
   - Báo **số dương / âm / UNCERTAIN mỗi lượt**; A₁ loại > 30 % box dương của A → ghi cờ "học trên tập dễ hơn".
4. Logistic (`StandardScaler` + `LogisticRegression C = 1`) fit **trong từng lượt bỏ-1-video** (chuẩn hoá chỉ trên phần học). Q4: mô hình học cả pilot, chấm 1 lần.
5. Cấu hình: **B-RF** (điểm RF — = B EXP-119, phải khớp R 0,526 · thao tác 6,04 pilot) · **B-A** · **B-A₁**. k = 7 chính; báo phụ k 10 / 15 / 30.
6. Box ngoài top-7 **giữ** (`box_diem_thap`) — điểm A chỉ đổi thứ tự, không xoá.
7. **(Grok P0) Biến thể A-clean:** học + chấm với thước **"thước + audit"** (QĐ 192 — thêm box Andy gán `vet_chua_ve` ở EXP-045 vào đáp án, `g046.thuoc_audit`) → box là vết thật chưa vẽ không còn bị tính âm. Báo song song thước gốc / thước + audit.
8. **(Grok P0)** Log **hệ số logistic** (chuẩn hoá) mỗi lượt — biết tín hiệu đến từ điểm RF hay hình học / pixel; nếu chỉ là biến đổi đơn điệu của điểm RF (thứ tự top-7 trùng B-RF > 90 %) → ghi rõ.
9. **(Grok P0)** Hạng của vết = hạng **box đúng tốt nhất** (nhỏ nhất) trong các box IoU ≥ 0,3 — ghi trong code + báo cáo. B-RF phải khớp EXP-119 (R@7 0,526 · thao tác 6,04 pilot) — lệch → **dừng**.

**Công thức công người (EXP-082 `cham`, như EXP-119 §6.1):** mỗi ảnh — **kéo** = box trúng tâm vết nhưng IoU < 0,3 · **xoá** = box không ghép vết · **vẽ thêm** = vết không có box ghép / kéo · **thao tác = kéo + xoá + vẽ thêm** (đơn vị lần / ảnh, mẫu số = số ảnh, trung bình seed). Box ngoài top-7 (ẩn) không tính thao tác.
**Bảng theo box** `runs/ALN-EXP-120/box.csv`: ảnh · video · box_id · rf · 7 đặc trưng · nhãn A / A₁ · điểm A / A₁ từng lượt · hạng RF / A / A₁ · top-7? — kèm **test bất biến thứ tự** (đảo thứ tự box đầu vào → cùng ghép 1–1, cùng hạng; điểm bằng nhau phá hoà theo box_id).

## 4. Đánh giá · tiêu chí (ghi trước — Andy duyệt)
Chỉ số (chấm EXP-082 `cham`, IoU 0,3 chính + 0,5): **precision@7** · **R@7** · hạng box đúng tốt nhất mỗi vết · số box sai đứng trên box đúng · xoá / ảnh · vẽ thêm / ảnh · thao tác / ảnh · R@15 / @30 · KTC 95 % bootstrap theo video. Báo theo video + loại cáp + **mật độ vết (1–2 / 3–5 / ≥ 6 vết / ảnh)**; nhóm riêng: vết đúng điểm RF < 0,15 · rác điểm RF > 0,3 · **vết có box đúng ngoài top-7 nhưng điểm A cao** (Grok P1).
**Phân bố hạng box đúng** (histogram) B-RF ↔ B-A — đường cơ sở đã đo (EXP-119 §7): hạng 1–7 52–53 % · 8–15 18–22 % · 16–50 13–17 % · > 50 5–6 % · không có box 3–5 % → trần nếu kéo hết nhóm 8–15 lên: R@7 ≈ 0,70–0,75.
Q4 chung video với pilot → **chỉ mô tả, không dùng chọn mô hình**.
- **ĐẠT:** B-A (hoặc B-A₁) **pilot bỏ-1-video** **xoá / ảnh giảm ≥ 25 %** so B-RF **và** R@7 giảm ≤ 0,02 **và** vẽ thêm / ảnh không tăng. **Chọn A hay A₁ chỉ trên pilot**; Q4 = chẩn đoán 1 lần, không quyết.
- **MỘT PHẦN:** precision@7 tăng nhưng xoá giảm < 25 %, hoặc KTC chạm 0.
- **KHÔNG ĐẠT:** còn lại → kết luận tín hiệu A đã cạn; bớt xoá đi bằng giao diện (V4: nút xoá box chưa xác nhận) hoặc tín hiệu mới.
Đạt → chỉ **đề xuất** đổi điểm xếp `stage1_nhap.yaml` (QĐ mới), không tự đổi.

## 5. Đầu ra
`runs/ALN-EXP-120/ket_qua.json` · `figs/p7_xoa.png` (precision@7 ↔ xoá / ảnh) · `figs/hang_vet_dung.png` · bảng theo video · test `tests/test_exp120.py` (B-RF khớp EXP-119; nhãn A₁ đúng 1 dương / vết; không mất box ngoài top-7).

## 6. Rủi ro / giới hạn
- Nhãn âm có vết thật chưa vẽ (≈ 22 %, EXP-045) — chưa sửa ở đây (cần người, V4).
- Pilot 23 ảnh, 15 video → KTC rộng; vài vết đổi kết luận.
- Thời gian người thật **không** đo ở đây (V4 pilot).

## 7. Kết quả (báo cáo thử nghiệm: [BAO_CAO_THU_NGHIEM.md](BAO_CAO_THU_NGHIEM.md)) (chạy 14/11 — [tv120.py](tv120.py) · [ket_qua.json](ket_qua.json) · `runs/ALN-EXP-120/box.csv`)
Kiểm đầu vào: B-RF pilot R@7 0,5263 · thao tác 6,043 = EXP-119 B ✅ · 0 giá trị thiếu · nhãn pilot: A dương 456 / âm 4.237 / UNCERTAIN 154 · **A₁ dương 145** / UNCERTAIN 465 (A₁ loại 68 % dương của A → cờ "học trên tập hẹp hơn").
| Tập · thước | Bộ | R@7 | P@7 | xoá / ảnh | vẽ thêm / ảnh | thao tác / ảnh | R@15 |
|---|---|---|---|---|---|---|---|
| pilot · goc | B-RF | 0.526 | 0.261 | 4.48 | 1.11 | 6.04 | 0.74 |
| pilot · goc | B-A | 0.507 | 0.248 | 4.70 | 1.24 | 6.33 | 0.67 |
| pilot · goc | B-A1 | 0.526 | 0.257 | 4.57 | 1.11 | 6.13 | 0.71 |
| pilot · audit | B-RF | 0.511 | 0.293 | 4.24 | 1.39 | 6.11 | 0.74 |
| pilot · audit | B-Acl | 0.477 | 0.271 | 4.52 | 1.61 | 6.52 | 0.65 |
| pilot · audit | B-A1cl | 0.511 | 0.292 | 4.20 | 1.33 | 6.07 | 0.70 |
| q4 · goc | B-RF | 0.515 | 0.146 | 4.97 | 0.32 | 5.86 | 0.68 |
| q4 · goc | B-A | 0.594 | 0.166 | 5.07 | 0.34 | 5.81 | 0.80 |
| q4 · goc | B-A1 | 0.564 | 0.156 | 5.11 | 0.33 | 5.91 | 0.80 |
| q4 · audit | B-RF | 0.525 | 0.165 | 4.83 | 0.39 | 5.80 | 0.71 |
| q4 · audit | B-Acl | 0.563 | 0.174 | 4.96 | 0.42 | 5.84 | 0.78 |
| q4 · audit | B-A1cl | 0.552 | 0.170 | 5.00 | 0.42 | 5.91 | 0.77 |

![EXP-120](figs/ket_qua_120.png)
*Cách đọc: trái / giữa — tỉ lệ vết theo nhóm hạng box đúng tốt nhất (xám RF · cam A · xanh A₁); phải — mỗi chấm 1 bộ (tròn pilot, vuông Q4): ngang = box xoá / ảnh trong 7 box đầu, dọc = R@7; ĐẠT phải dịch sang trái ≥ 25 % mà không đi xuống.*

**Theo tiêu chí ghi trước (pilot bỏ-1-video, thước gốc):** B-A xoá **-4.9%** · R@7 -0.020 · P@7 -0.013 → **KHÔNG ĐẠT** · B-A₁ xoá **-1.9%** · R@7 +0.000 → **KHÔNG ĐẠT**. KTC 95 % (theo video) chênh xoá / ảnh B-A − B-RF [-0.023, 0.417] · A₁ [-0.071, 0.25] — **không bộ nào bớt xoá**.
**Thước + audit (A-clean):** cùng kết luận (B-A1cl xoá 4,20 so B-RF 4,24 — −1 %).
**Q4 (chẩn đoán, mô hình học cả pilot — không quyết):** B-A R@7 0,515 → **0,594** (KTC TP [0.037; 0.278]), R@15 0,68 → 0,80, hạng > 50: 6,1 % → 0,6 % — nhưng xoá / ảnh **không giảm** (4,97 → 5,07).
**Hệ số logistic (trung bình lượt, đã chuẩn hoá):** A: {'rf': 0.58, 'dai_soi': 0.46, 'rong_soi': 0.02, 'ti_le_canh': -0.06, 'p1': 0.32, 'mat_do_vet': 0.06, 'ti_le_dt_vet': 0.06} · A₁: {'rf': 0.74, 'dai_soi': 0.17, 'rong_soi': 0.12, 'ti_le_canh': 0.05, 'p1': 0.26, 'mat_do_vet': 0.07, 'ti_le_dt_vet': 0.02} → tín hiệu chủ yếu từ **điểm RF + dài / sợi + P1**; thứ tự top-7 trùng B-RF 59% (pilot) / 53% (Q4) → A **không chỉ là RF đổi thang**, nhưng đổi chỗ chủ yếu là vết ↔ vết, không đẩy rác ra.

## 8. Đánh giá
1. **KHÔNG ĐẠT** — điểm A / A₁ không bớt box xoá trên B (pilot +2 … +5 %, KTC chạm 0); đúng như cảnh báo CONS-069 (tín hiệu nhóm A đã cạn cho việc **loại rác** ở top-7).
2. **Pilot ↔ Q4 trái chiều về R:** pilot bỏ-1-video R giảm nhẹ / bằng; Q4 (mô hình học đủ 15 video pilot) R@7 +0,08, R@15 +0,12 — gợi ý A **có ích cho tìm thêm vết** khi đủ dữ liệu học, nhưng Q4 chung video với pilot → **không dùng để quyết** (README §4).
3. Đường đi tiếp (theo §4 KHÔNG ĐẠT): bớt xoá bằng **giao diện** (V4 Bước 0: nút xoá box chưa xác nhận, 3 tầng hiển thị) và đo giờ người thật; xếp hạng chỉ thử lại khi có **tín hiệu mới** (đặc tính REF-018 đạt THRESHOLD_VALIDATED, cổng lớp) hoặc thêm dữ liệu học (lô Stage 1 mới).
4. `stage1_nhap.yaml` **giữ điểm RF** (không đề xuất đổi).

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.1 DONE | 2026-11-14 | Chạy: KHÔNG ĐẠT — A / A₁ không bớt xoá (pilot +2…+5 %); Q4 chẩn đoán R@7 +0,08 |
| **v1.0 APPROVED** | 2026-11-14 | **QĐ 312** Andy Tin #1590 "duyệt EXP-120" (duyệt bản v0.3) |
| v0.3 DRAFT | 2026-11-14 | GPT lần 3 (CONS-069 §10): §2a đối chiếu EXP-106 (box RF, không phải box vẽ tay) · §2b định nghĩa 7 đặc trưng · A₁ ghép 1–1 toàn ảnh `score.match` · định nghĩa âm / UNCERTAIN · công thức thao tác · bảng theo box + test bất biến thứ tự · tiêu chí chỉ trên pilot |
| v0.2 DRAFT | 2026-11-14 | Grok (CONS-069 §9): A-clean (thước + audit) · log hệ số · định nghĩa hạng box tốt nhất · mật độ vết · phân bố hạng (đường cơ sở EXP-119 §7) |
| v0.1 DRAFT | 2026-11-14 | Tạo (Andy Tin #1587 "nếu cần thì làm luôn, chưa thì bố trí vào kế hoạch") — theo CONS-069 §8 |
