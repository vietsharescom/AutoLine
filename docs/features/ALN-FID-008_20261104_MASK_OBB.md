# ALN-FID-008 — Box → mask → OBB: crop / phóng cho SAM 3, OBB robust 3 trạng thái, gộp box cùng trục (U1)
ID: ALN-FID-008 | Version: v0.4 | Status: APPROVED | Date: 2026-11-05
Truy vết: SRS-S1-004, SRS-CS-006 | Bước pipeline: 7 (ô James slide 1 bước 4 "SAM 3 makes masks: box → mask → OBB")
Owner: Andy Phan | Author: Claude | Làm ở: `src/autoline/mask_obb.py` (mới) · `tests/test_mask_obb.py` (mới) · `src/autoline/score.py` (FID-000 N12 bổ sung — tài liệu riêng)
Dự án: AutoLine (project_id: autoline)

<!-- QĐ 140 (Andy "duyệt …ALN-RPT-022…"): Claude được viết FID-008 theo RPT-022 §3.3 / §5. DRAFT — Andy duyệt trước khi code dùng cho EXP-030 (QĐ 109).
     Căn cứ số: RPT-022 §1 S1–S11 (SAM 3 ép méo 1.008², mask thô 288 → ô 6,67 px ngang; vết long scratch trung vị 2,5 px — V1; L01 sửa hình 16 / 69). -->

## 1. Mục tiêu (1–2 câu)
Một module **thuần, có test** biến **box nháp** thành **box / OBB gọn hơn** theo hai đường: **(B) gộp + co bằng hình học, không SAM** và **(C / D) SAM 3 → mask → OBB** — để EXP-030 v0.4 đo được SAM có góp thêm gì so với hình học (QĐ 140). Mask chỉ là **trung gian** (U1); người duyệt không phải xem mask.

## 2. Phạm vi — làm / không làm
**Làm:** (1) crop / phóng đầu vào SAM 3 + ánh xạ mask về ảnh gốc · (2) điểm dương dọc trục (prompt P2) · (3) OBB robust từ mask, **3 trạng thái** · (4) gộp box cùng trục (nhánh B) · (5) co bề ngang box theo mặt cắt độ sáng (nhánh B) · (6) bản ghi metadata đủ cho EXP-030 + ALN-178.
**Không làm:** quy ước mask giao khách (U2 — FID-014 §3.15, chờ James) · hiển thị CVAT (FID-009 phần B) · thước chấm (FID-000 N12) · train (ALN-178) · vùng bất thường (ALN-179) · chọn ngưỡng sau khi xem E3 / Q4.

## 3. Cách làm
### 3.1 Đầu vào SAM 3 — 3 chế độ (RPT-022 §3.2)
| Chế độ | Cách | Ánh xạ về ảnh gốc |
|---|---|---|
| `full` (A) | cả ảnh → processor (ép méo 1.008 × 1.008 — hành vi hiện tại `dai_cap.Sam3Box`) | processor tự hậu xử lý về cỡ gốc |
| `crop` (B) | crop **vuông** quanh tâm box, cạnh `S = max(S_min, k_le × cạnh dài box)`, kẹp trong ảnh; **pad** (không ép méo) tới vuông; **v0.3 (QĐ 143):** đặt crop vào góc trên-trái khung `K = max(S, 1.008)` (nền 0) → processor **không phóng** khi S ≤ 1.008 (hệ số 1); S > 1.008 → thu nhỏ như C | mask (K × K) → lấy `[0:S, 0:S]` → dán vào ảnh gốc tại `(x0, y0)` |
| `crop_zoom` (C) | crop S × S → processor **phóng** lên 1.008; hệ số `1.008 / S` | mask (S × S) → dán vào ảnh gốc |
Ghi cho mỗi box: `che_do · crop_xyxy · S · he_so · tensor_hw · mask_lowres_hw · mask_hw_sau_hau_xu_ly`. Tham số (`S_min`, `k_le`) **chọn trên pilot** ở EXP-030 bước 1, mặc định đề xuất `S_min = 256`, `k_le = 1,2` (V3). Box nằm trong crop phải còn nguyên (kiểm tự động: crop rỗng / box tràn crop → lỗi).

### 3.2 Prompt
- **P1:** 1 box (hộp thẳng bao box / OBB nháp), toạ độ trong hệ crop.
- **P2:** P1 + **3 điểm dương** tại 25 % · 50 % · 75 % trục dài box (OBB nếu có).
- `multimask_output=False` (như `Sam3Box`); nếu sau này bật multimask, luật chọn phải **ghi vào FID trước khi chạy**.

### 3.3 OBB robust từ mask (GPT CONS-048 Q2 + vòng 2)
1. Tách thành phần liên thông (8-kề).
2. Trục chính sơ bộ = PCA trên toàn pixel mask; bỏ thành phần **nhỏ** (diện tích < 5 % mask) **và xa trục** (khoảng cách tâm tới trục > 3 × bề rộng robust) — cả hai điều kiện.
3. Trục chính robust = PCA lại trên pixel còn lại.
4. Đầu mút = percentile **2 / 98** của hình chiếu pixel lên trục; bề rộng = percentile **2 / 98** hình chiếu lên pháp tuyến (tối thiểu 1 px). Mask **< 50 px** (sau bước 2) dùng min / max thay percentile (percentile dao động khi quá ít pixel — v0.2).
5. OBB = hình chữ nhật theo trục, đầu mút, bề rộng.
6. **Trạng thái** (luật ghi trước, kiểm theo thứ tự):
| Trạng thái | Khi | Dùng trong chấm |
|---|---|---|
| `fallback_original_box` | mask < 10 px **hoặc** (diện tích mask < 2 % box **và** chiều dài skeleton < 30 % cạnh dài box) — v0.2: không dùng luật diện tích đứng riêng (vết thật chiếm tới mức 2 % — RPT-022 S5: min 0,020) | box nháp gốc |
| `obb_uncertain` | còn > 3 thành phần sau bước 2 · **hoặc** (mask thuôn — dài / rộng ≥ 3 — **và** trục OBB lệch trục box > atan(cạnh ngắn / cạnh dài box) + 5°) · **hoặc** < 70 % diện tích OBB nằm trong box nháp mở rộng 20 % · **hoặc** diện tích OBB > 1,5 × box · **hoặc** cạnh dài OBB < 0,3 × cạnh dài box | box nháp gốc, đếm riêng |
| `obb_generated` | còn lại | OBB |
(v0.2: ngưỡng góc **theo hình box** thay 15° cố định — vết nằm trong box chỉ lệch tối đa atan(ngắn / dài): long scratch trung vị 8,3°, crushed 15,4°, deposit 22,1° (V0, pilot + L01); mask không thuôn thì góc không xác định → không xét. Ngưỡng là V3, ghi trước, không chỉnh sau khi xem thước.)

### 3.4 Nhánh B — gộp + co hình học (không SAM)
- **Gộp cùng trục:** hai box gộp khi **cả ba**: lệch góc trục ≤ 10° · khoảng lệch ngang giữa hai trục ≤ 0,5 × bề ngang box rộng hơn · khoảng hở dọc trục ≤ `g` × bề ngang box rộng hơn (proxy cho "≤ 1 bề rộng sợi" QĐ 133 Q1 — bề rộng sợi LineVue chưa đo, V3). v0.2: `g ∈ {0,5 · 1 · 1,5}` — **chọn trên pilot** (OOF, cùng luật chọn cỡ crop); hai giá trị còn lại chỉ báo độ nhạy, không chọn lại trên Q4 / E3. Gộp lặp tới khi không còn cặp nào; điểm = max điểm; nguồn = hợp.
- **Co bề ngang** (chỉ box thẳng, cạnh dài ≥ 3 × cạnh ngắn): mặt cắt độ sáng ngang box (trung bình dọc trục, nền = trung vị dải box ± 1 bề ngang) → đỉnh lệch nền lớn nhất trong box → bề rộng tại nửa đỉnh (FWHM) + lề `m = 2` px mỗi bên. **Không co** khi: đỉnh < 3 mức xám · đỉnh nằm ngoài **phần giữa 80 %** bề ngang box (khe sợi thường ở mép) · đỉnh không cao hơn đỉnh thứ hai ≥ 1,5 lần (v0.2 — tránh bám khe sợi / bóng).
- Nhánh C / D dùng **cùng** bước gộp trước khi đưa box vào SAM 3 (để tách công của SAM khỏi công của gộp).

### 3.6 Nhánh E — loang cục bộ theo độ lệch nền (không SAM) — v0.4 (QĐ 144)
Andy phiên 23: *"phương án tô màu theo vết nước hay dầu loang thì sao"* — sau EXP-030 b1: SAM 3 cho mask rộng 17–21 px (dải sợi), vết ~2,5 px. Loang = **ngưỡng trễ (hysteresis) nối từ điểm gieo**, trên ảnh xám trong box (mở rộng `m_mo = 2` px):
1. Làm mượt Gauss σ = 1 px. **Nền** = trung vị độ xám trong box; **nhiễu** σₙ = 1,4826 × MAD trong box (tối thiểu 1 mức xám). Độ lệch `d = |xám − nền|` (vết sáng hay tối đều được).
2. **Điểm gieo:** tại 25 / 50 / 75 % trục dài box, trên mặt cắt ngang lấy pixel `d` lớn nhất **trong phần giữa 80 %** bề ngang (tránh khe sợi ở mép — như §3.4); là gieo khi `d ≥ k_gieo × σₙ`, `k_gieo = 3`.
3. **Loang:** vùng yếu = `d ≥ k_loang × σₙ`, `k_loang = 1,5`; giữ các thành phần liên thông (8-kề) của vùng yếu **có chứa điểm gieo**.
4. Mask → `obb_robust` (§3.3, cùng 3 trạng thái). Không có điểm gieo → `fallback_original_box` (lý do "không có điểm lệch nền").
Ngưỡng (σ, `m_mo`, `k_gieo`, `k_loang`, 80 %) = **V3 ghi trước, PROVISIONAL** — không chỉnh sau khi xem Q4. Hàm thuần `loang(img, xyxy, cfg) → (mask H × W, meta {nen, sigma_n, n_gieo})`; `xu_ly(…, che_do="loang")` dùng hàm này thay SAM (không cần GPU).

### 3.5 Đầu ra
`mask_obb.xu_ly(anh, boxes, che_do, prompt, cfg) → [ {box_goc, box_moi | obb_moi, trang_thai, ly_do, n_manh, truc_deg, dai_px, rong_px, do_lan_px{1,2,3}, che_do, crop_xyxy, he_so, tensor_hw, mask_hw, t_ms} ]` + mask nhị phân lưu `.npz` (không chỉ ảnh phủ). Hàm thuần (không cần SAM / GPU để test): `crop_vuong` · `dan_mask` · `diem_truc` · `obb_robust` · `gop_cung_truc` · `co_be_ngang`. Lớp `Sam3Crop` bọc `Sam3Box` cho chế độ `crop` / `crop_zoom`.

## 4. Tiêu chí đạt (chốt TRƯỚC khi code)
| # | Tiêu chí | Cách đo | Mức |
|---|---|---|---|
| T1 | Ánh xạ crop ↔ ảnh gốc đúng: dán mask crop rồi cắt lại = mask crop (khứ hồi), mọi `S`, sát mép ảnh | test | P0 |
| T2 | `obb_robust` trên 7 mask tổng hợp: thẳng · **cong** · **đứt đoạn trên trục** · **2 vết song song sát nhau** · **chấm đen xa trục** · bề rộng không đều · rỗng → đúng trạng thái + đúng trục ± 2° / dài ± 5 % (ca hợp lệ) | test | P0 |
| T3 | Chấm đen xa trục **không** kéo dài OBB > 5 % (so với không có chấm) | test | P0 |
| T4 | `gop_cung_truc`: 3 box ngắn cùng trục, hở ≤ g → 1 box; 2 box song song cách ngang > 0,5 × rộng → không gộp; lệch 20° → không gộp; bất biến thứ tự đầu vào | test | P0 |
| T5 | `co_be_ngang`: vạch tối 3 px trên nền nhiễu trong box 26 px → bề ngang mới 3–7 px chứa vạch; nền phẳng → không co | test | P0 |
| T6 | Số box vào = số box ra (trước gộp) · gộp ghi nguồn đủ · toạ độ trong ảnh · không NaN | test | P0 |
| T7 | Thử khô 4 box pilot × 3 chế độ trên SAM 3 thật: ghi đủ metadata §3.5, tensor 1.008², `mask_hw` = cỡ crop / ảnh | chạy `--thu` (EXP-030 bước 1) | P1 |
| T8 | **Nhất quán prompt** (Copilot): IoU đa giác OBB(P1) ↔ OBB(P2) trên cùng box pilot — báo phân bố; box IoU thấp ưu tiên vào mẫu kiểm lỗi mask. **Số đo của EXP-030**, không phải unit test, không đặt ngưỡng cổng | EXP-030 bước 1 | P1 |
| T10 | `loang` (v0.4): vạch tối 3 px trên nền nhiễu σ 2 trong box 26 × 300 → mask rộng 2–5 px, dài ≥ 90 % vạch, `obb_generated` · nền phẳng / chỉ nhiễu → `fallback` · khe tối sát mép box + vạch giữa → mask chỉ trên vạch · vạch **sáng** cũng loang được | test | P0 |
| T9 | Ca biên v0.2: vết mảnh 2 px chạy 40 % chiều dài box (diện tích < 2 %) → **không** fallback · box gần vuông + mask xiên 18° (nằm trong box) → **không** uncertain · box thuôn 8° + mask lệch 20° → uncertain · khe tối sát mép box → co bề ngang **không** co | test | P0 |

## 5. Test / phép đo
`tests/test_mask_obb.py` viết **trước** (đỏ) cho T1–T6, không cần GPU. T7 = thử khô trong EXP-030 v0.4 (ghi README §5). Phá thử: đổi `percentile` 2 / 98 → 0 / 100 thì T3 phải đỏ (chứng minh test bắt được `minAreaRect` kiểu cũ).

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
- Ngưỡng §3.3 / §3.4 (5 %, 3 ×, 2 %, 15°, 1,5 ×, 0,3 ×, g = 1, m = 2 px) là **V3 ghi trước** — không chỉnh sau khi xem E3 / Q4; chỉ được chọn `S_min` / `k_le` trên **pilot**.
- `g` dùng bề ngang box làm proxy bề rộng sợi (QĐ 133 Q1) vì chưa đo bề rộng sợi LineVue (ALN-149).
- Co bề ngang có thể co vào **khe sợi / bóng** thay vì vết — kiểm ở bước kiểm lỗi mask EXP-030 (7 nhãn) bằng cùng ảnh hình.
- Box xoay (`obb` nháp) chưa có trong nháp máy (RF-DETR / GPT ra box thẳng) → §3.4 co chỉ cho box thẳng; OBB chỉ sinh từ mask (C / D).
- **Cách đọc EXP-030 (v0.2, Copilot):** D − B ≥ 0,10 có triển vọng · 0,05–0,10 chưa rõ · < 0,05 SAM không đáng cho OBB → Stage 1 dùng nhánh B. Mô tả, không cổng (QĐ 140).
- **Câu 1:** duyệt FID-008 **v0.2** để code (`mask_obb.py` + test) — **Duyệt**.
- **Câu 2:** chấp nhận bộ ngưỡng ghi trước §3.3 / §3.4 (V3) — **Chấp nhận, ghi PROVISIONAL**.
Bài học áp dụng: `BH-ALN` kiểm tự động bắt lỗi ánh xạ (EXP-029 class_id 0-based — kiểm `class_names` / toạ độ bằng test, không giả định) · ALN-REF-008 BH (test viết trước, phá thử).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.4 APPROVED | 2026-11-05 | **QĐ 144** ([nguồn](../records/source/20261105_andy_aln_qd144_duyet_exp030_v05_fid008_v04.md)) — Andy "…README.md …FID-008…md duyêt" |
| v0.4 DRAFT | 2026-11-05 | §3.6 **nhánh E loang cục bộ** (hysteresis từ điểm gieo dọc trục, nền = trung vị box, σₙ = MAD; k_gieo 3 · k_loang 1,5 · phần giữa 80 %) + T10 — Andy "phương án tô màu theo vết nước hay dầu loang" → "ok" thêm nhánh E (sau EXP-030 b1: SAM mask 17–21 px vs vết 2,5 px). Thêm (phiên 23): `xu_ly` kẹp box lố mép ảnh. **Chờ Andy duyệt** |
| v0.3 APPROVED | 2026-11-05 | **QĐ 143** ([nguồn](../records/source/20261105_andy_aln_qd143_duyet_exp030_v04_fid008_v03.md)): §3.1 tách `crop` (B — khung max(S, 1.008), không phóng) khỏi `crop_zoom` (C — phóng lên 1.008), theo ALN-RPT-022 §3.2; v0.2 viết cả hai "processor phóng lên 1.008" nên B ≡ C |
| v0.2 APPROVED | 2026-11-05 | **QĐ 141** — Andy "duyệt FID-008 v0.2" ([nguồn](../records/source/20261105_andy_aln_qd141_duyet_fid008_v02.md)); ngưỡng §3.3 / §3.4 PROVISIONAL (câu 2 theo khuyến nghị) |
| v0.2 | 2026-11-04 | Theo Copilot đánh giá v0.1 + số đo trong phiên ([phân tích](../records/consultations/ALN-CONS-048/claude_phan_tich_copilot_fid008_20261104.md)): S1 fallback = diện tích **và** skeleton (không diện tích đứng riêng) · S2 góc theo hình box (atan ngắn / dài + 5°) chỉ khi mask thuôn + luật 70 % OBB trong box · S3 T8 nhất quán P1 ↔ P2 (số đo EXP-030) · g chọn trên pilot · cách đọc 3 vùng · mask < 50 px dùng min / max · co bề ngang chặn khe sợi · T9 ca biên — chờ Andy duyệt |
| v0.1 | 2026-11-04 | Bản đầu theo QĐ 140 / ALN-RPT-022 §3.3 / §5 |
