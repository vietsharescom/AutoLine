# ALN-EXP-101 — Điều tra lọc Gabor theo hướng (đối chứng Frangi) để lấy vùng vết scratch mảnh — Hydro (mask chuyên gia) → LineVue (30 box)
ID: ALN-EXP-101 | Version: v0.2 | Status: DRAFT — chờ Andy duyệt (QĐ 109) | Date: 2026-11-13
Truy vết: SRS-DATA-001 / 002 · QĐ 89 / 107 / 109 / 201 / 262 / 266 · [CONS-065 REPORT §2c / §3](../../docs/records/consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md) (Grok Q2: Gabor / ridge + trừ vân sợi · Copilot Q2: Frangi + skeleton + nối mảnh) · [EXP-099](../ALN-EXP-099_20261112_SAM3_MASK_TU_BOX/README.md) · [EXP-100](../ALN-EXP-100_20261113_MASK2FORMER_THU_MASK_30/README.md) · `scripts/mask_scratch_lv.py` (`mask_px`, `huong_soi`, `lech`) · `experiments/ALN-EXP-096…/kiem_luat.py` (`G_ds_full`) | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Backlog: ALN-290 · ALN-278 · ALN-289 (P2) | Yêu cầu: Andy Tin #1279 *"tiếp theo là chi tiết Investigate Gabor"*
Loại: **đo** — không train, không GPT, CPU máy Andy, 0 USD

## 1. Mục tiêu
Scratch mảnh (rộng ~0,1–0,5 sợi, dài ~20 sợi, **cắt chéo sợi 10–32°**) cần **vùng đúng hình vết** để đo đặc tính (mask AUC 0,89 ↔ box 0,73) và lấy **góc trục / chiều dài**. SAM 3 (IoU 0,22) và Mask2Former (góc > 10° 48 %) phủ cả box; tốt nhất hiện có là **pixel lệch nền** (LineVue 30 box: 69 % giữ góc > 10°). Câu hỏi: **bộ lọc Gabor chọn hướng — loại hướng sợi, giữ hướng cắt chéo — có lấy vùng scratch đúng hơn pixel lệch nền không?** Frangi (Copilot) chạy cùng để so.

Ý tưởng: vân sợi cáp là một **họ đường song song cùng hướng θ_sợi, chu kỳ = bề rộng sợi**; scratch là đường mảnh **lệch θ_sợi ≥ 10°**. Gabor là bộ lọc "đường mảnh theo một hướng + một bề rộng" → bật mạnh ở hướng vết, tắt ở hướng sợi. Đo được, không cần train.

## 2. Dữ liệu
- **Đặt tham số (Hydro, mask chuyên gia):** long scratch 142 mask (`G_ds_full`, như EXP-099); **âm** = mask bent / spaced (song song sợi — Gabor phải KHÔNG bật) ≤ 6 khung / vết + cửa sổ cáp lành cùng video (EXP-097, 6 / box). Chia **theo cáp**: đặt tham số trên C1 + C2, kiểm C3; lặp 3 lần (bỏ-1-cáp) — chống rò (Grok Q13).
- **Kiểm LineVue (1 lần, sau khi khoá tham số):** 30 box `thu_mask_30` (cùng thước góc với EXP-100: SAM 50 % · pixel 69 % · Mask2Former 48 %) + 171 box scratch Andy vẽ (EXP-098) để đếm số mảnh / box. ⛔ không E3 · không nhãn LineVue v1.5 (QĐ 92).
- Ảnh tấm cho Andy xem (không bắt buộc): `Andy1011/KHAO_SAT_DAC_TINH/01_scratch/LINEVUE/thu_mask_30/gabor/`.

## 3. Cách làm
**3.0 Kiểm quy ước góc / γ bằng ảnh tổng hợp (bắt buộc trước khi chạy — GPT dòng 520 / 556):** vẽ đường thẳng biết góc (0° … 170°, bước 10°) trên nền vân sợi giả → kiểm hướng cho đáp ứng cực đại. Đã thử nhanh 13/11 (`cv2.getGaborKernel`, θ = 0, γ = 0,5): nhân **dao động theo trục x, vân dọc trục y** → `theta` của OpenCV = **hướng pháp tuyến** của vân; γ < 1 **kéo dài dọc vân** (σ_y = σ / γ). ⇒ đường vết hướng φ ⇒ `theta = φ + 90°`. Log-Gabor tự dựng: kiểm cùng ảnh tổng hợp.

**3.1 Chuẩn bị mỗi box** (vùng quanh box ×1,5, trong dải cáp): xám → **trừ nền** (median cửa sổ ~1 sợi, như `mask_px`) → chuẩn hoá MAD vành quanh box · **θ_sợi** = tensor cấu trúc quanh box (`huong_soi`) · **w** = bề rộng sợi từng khung (cách EXP-044).

**3.2 Bộ lọc Gabor (nhánh chính G)** — kernel thực (even), 2 cực tính (vết sáng Hydro / vết tối LineVue → lấy |đáp ứng|):
| Tham số | Giá trị thử (theo bề rộng sợi w, không theo px) | Lý do |
|---|---|---|
| Hướng đường vết φ | **tương đối:** φ_sợi ± {10°, 15°, 20°, 25°, 30°, 35°, 40°} (14 hướng, φ_sợi ước **cục bộ**) — **không quét |φ − φ_sợi| < 8°**; OpenCV `theta = φ + 90°` (3.0) | scratch Hydro lệch 10,4–32° (p10–p90); bent 1,9° |
| Bước sóng λ | {0,2 · 0,35 · 0,5 · 0,75} × w | vết đo được ≈ 0,4 sợi (mask Hydro) → λ / 2 ≈ 0,1–0,4 sợi. **Không dùng λ ≈ 1 × w trở lên** (GPT đề xuất 1–4 × w dựa trên "vết rộng 1–2 sợi" — đó là bề rộng box): λ ≈ w **trùng chu kỳ vân sợi** → bộ lọc bật theo sợi lành |
| σ (bao Gauss) | 0,56 λ (băng thông 1 octave) | chuẩn Gabor |
| γ (thuôn) | {0,3 · 0,5 · 0,7} (GPT / Grok 0,3–0,7) | γ < 1 kéo dài dọc vết (đã kiểm 3.0) |
| Cỡ kernel | 6σ, lẻ | |
Đáp ứng vết **R_vết** = max theo (θ, λ) ngoài vùng hướng sợi; đáp ứng sợi **R_sợi** = max ở |θ − θ_sợi| < 8°. Điểm Gabor = **R_vết − α · R_sợi** (α ∈ {0, 0,5, 1}) — trừ vân sợi.

**3.2b Biến thể theo tổng quan tối ưu Gabor của Grok** ([grok_gabor_20261113.md](../../docs/records/consultations/ALN-CONS-065/grok_gabor_20261113.md)):
- **LG — log-Gabor** (không thành phần DC ở mọi băng thông; nhiều nơi hơn Gabor thường cho đường mảnh): cùng hướng / λ như 3.2, băng thông theo tỉ lệ σ_f / f₀ ∈ {0,55 · 0,65}, dựng trong miền tần số.
- **Năng lượng cặp vuông pha** (cos + sin, √(even² + odd²)) bên cạnh Gabor thực: định vị đường tốt hơn, không phụ thuộc cực tính sáng / tối.
- **Chọn tham số:** lưới nhỏ ở 3.2 + **điểm Fisher** (khác biệt trung bình đáp ứng scratch ↔ âm ÷ phương sai) trên cáp đặt, bên cạnh Youden. **Không dùng PSO / GA ở v0.1** — chỉ 2 cáp để đặt, tối ưu đen dễ quá khớp (chính Grok nêu rủi ro này); mở PSO ở bản sau nếu lưới đạt MỘT PHẦN.
- **Không làm lớp Gabor học được trong CNN** ở v0.1 (cần nhãn LineVue — chờ ALN-282).
- Hậu xử lý (sửa theo GPT dòng 485 / 659–681): **khử không cực đại theo phương VUÔNG GÓC với đường vết** (làm mảnh, không xoá điểm liên tiếp dọc vết) → **ngưỡng trễ** cao = p95 nền, thấp = p85 nền → **nối theo phương tiếp tuyến** (khoảng cách · lệch hướng · bề rộng · đáp ứng tương đồng); **không closing nhân lớn toàn ảnh** (nối sợi lành / gộp nhiều vết thành vùng giả).

**3.2c Bổ sung theo tư vấn chuyên sâu GPT** ([gpt_gabor_20261113.md](../../docs/records/consultations/ALN-CONS-065/gpt_gabor_20261113.md)):
- **Thêm nhánh GA — Gabor tuyệt đối** (quét 12 hướng cố định 0–165° trong ảnh) để so với **Gabor tương đối** theo hướng sợi cục bộ (nhánh chính) — chứng minh lợi của việc ước hướng sợi.
- **Hàm mục tiêu chọn tham số nhiều thành phần** thay Fisher đơn (Fisher có thể chọn bộ lọc phân biệt độ sáng / loại cáp thay vì scratch): J = a · tách (Fisher scratch ↔ nền) + b · recall vết − c · bật nhầm sợi lành / bent / spaced − d · **bất ổn giữa các cáp** (độ lệch J giữa 2 cáp đặt). a … d khoá trước: 1 · 1 · 1 · 0,5.
- **Tập âm phải gồm:** sợi lành · chỗ giao / khe sợi · vùng loá · vùng kết cấu mạnh · bent / spaced.
- **3 trạng thái đầu ra:** ứng viên scratch · nền · **chưa chắc → báo người**.
- **PSO chỉ sau lưới** (nếu lưới đạt MỘT PHẦN), không bao giờ trên E3; GA không cần nếu PSO ổn định. **Separable / recursive** và **Gabor học được** để giai đoạn sau.
- **Trả lời câu hỏi GPT (dòng 784):** scratch LineVue **chỉ có box** (171 box Andy vẽ, không mask / đường tâm); mask chỉ có ở Hydro (142). ⇒ hàm mục tiêu tính trên **mask Hydro**; LineVue không dùng để chọn tham số; nếu cần đo trên box LineVue thì lấy **phân vị cao (p90) đáp ứng trong box**, không trung bình cả box (tránh nền trong box làm loãng).
- Ghi chú: Grok viết "vết rộng ~1–2 bề rộng sợi" — đó là **bề rộng box** (KHAO_SAT: box rộng trung vị 1,7 sợi); bản thân vết mảnh hơn (diện tích mask 8,3 sợi² ÷ dài 21 sợi ≈ 0,4 sợi) → λ giữ theo 3.2.

**3.3 Biến thể trừ vân sợi (G-FFT, theo rủi ro Grok):** trước khi lọc, **notch FFT** ở tần số chu kỳ sợi (1 / w) theo hướng vuông góc θ_sợi (băng ±10 %) → chạy lại 3.2.

**3.4 Đối chứng:** **F** = Frangi (Hessian, σ ∈ {0,05 · 0,1 · 0,2} × w, 2 cực tính) + giữ pixel có hướng Hessian lệch sợi > 10° (Copilot) · **P** = pixel lệch nền hiện hành (`mask_px`) · **S** = SAM 3 (số EXP-099 / 100, không chạy lại).

**3.5 Từ đáp ứng → vùng vết:** ngưỡng = p95 điểm trên **cửa sổ cáp lành cùng video** (z) → mask ∩ box ∩ dải cáp → bỏ mảnh < 0,05 sợi² → **skeleton** → **nối mảnh** cùng hướng (|Δθ| ≤ 10°, khe dọc trục ≤ 0,5 sợi — luật hiện hành QĐ 164, không nới) → vùng = skeleton giãn về bề rộng đáp ứng.

**3.6 Đo** (mỗi nhánh G / G-FFT / F / P):
| Chỉ tiêu | Tập | Đơn vị |
|---|---|---|
| IoU vùng ↔ mask chuyên gia (trung vị, p10–p90) | Hydro scratch, cáp kiểm | — |
| % vết giữ góc trục > 10° · \|Δ góc\| trung vị | Hydro scratch · LineVue 30 box | % · độ |
| % box bent / spaced **bị bật** (vùng thuôn ≥ 2, lệch > 10°) | Hydro âm | % (thấp = tốt) |
| % cửa sổ cáp lành bị bật | Hydro nền | % (thấp = tốt) |
| AUC đặc tính bề mặt (nhám · cạnh) đo **trên vùng nhánh này** vs nền | Hydro scratch | so mask chuyên gia 0,89 · box 0,73 |
| Số mảnh / vết sau nối · chiều dài trục (sợi) | Hydro · LineVue 171 box | — |
| Thời gian / box | — | ms |
| **Recall theo nhóm góc lệch** (10–15° · 15–20° · 20–30° · > 30°) và **theo nhóm bề rộng** (< 0,3 · 0,3–0,6 · > 0,6 sợi) | Hydro scratch | % — chỉ báo, không làm tiêu chí khi nhóm < 15 vết (GPT dòng 746) |
| **Tỉ lệ vết bị phân mảnh** (> 1 thành phần sau nối) | Hydro · LineVue | % |
| **RF bỏ sót nhưng Gabor thấy** ↔ **RF đã thấy, Gabor chỉ xác nhận** (GPT dòng 767–770): so 171 box scratch LineVue với dự đoán B3 đã lưu (IoU 0,3) | LineVue | số vết mỗi loại — chỉ loại đầu chứng minh Gabor **bổ sung recall** |
Chọn tham số trên cáp đặt bằng hàm mục tiêu J (3.2c), báo trung bình 3 lần bỏ-1-cáp; **Hydro và LineVue báo riêng, không gộp**. LineVue chạy **một lần** với tham số đã khoá.

## 4. Tiêu chí (khoá trước, neo đường cơ sở P = pixel lệch nền và S = SAM 3)
| Kết luận | Điều kiện (nhánh tốt nhất G · GA · G-FFT · LG, trung bình bỏ-1-cáp) |
|---|---|
| **ĐẠT** — Gabor thay pixel làm vùng vết scratch (mức L1: vùng nháp, người sửa) + dùng đo góc / đặc tính LineVue | Hydro: IoU trung vị ≥ 0,30 (S 0,22) **VÀ** giữ góc > 10° ≥ 80 % **VÀ** bent / spaced bị bật ≤ 15 % **VÀ** nền bị bật ≤ 10 %; LineVue 30 box: giữ góc > 10° ≥ 80 % (P 69 %) |
| **MỘT PHẦN** — Gabor làm cờ hướng (báo người), chưa thay vùng | hơn P ở góc LineVue (> 69 %) nhưng hụt một vế Hydro |
| **KHÔNG ĐẠT** — giữ pixel lệch nền; ghi tham số đã thử | LineVue ≤ 69 % hoặc bent / spaced bị bật > 30 % |
Frangi so cùng tiêu chí, ghi kèm; nếu F thắng G thì báo F (không đổi tiêu chí). Giới hạn: LineVue chỉ có thước thay thế (góc trục), không IoU; 30 box là thử nhỏ — ĐẠT chỉ mở bước dùng vùng này đo đặc tính LineVue (README riêng).

## 5. Rủi ro đã biết
- **Vân sợi tạo ridge giả** (Grok) → bỏ hướng ±8°, trừ α · R_sợi, nhánh G-FFT.
- **Sợi xoắn đổi hướng trong box dài** → θ_sợi tính theo cửa sổ con ~2 sợi dọc box (ghi kèm nếu cần).
- **Mép sợi / khe sợi** (đường tối song song sợi) — bị loại bởi luật hướng; mép cáp loại bằng dải cáp co 0,5 sợi.
- Crushed / broken cũng cắt chéo sợi → Gabor bật cả hai: đây là bước **lấy vùng**, không phải bước gọi lớp.
- Tham số theo w: w sai (EXP-044) → λ sai; ghi w từng khung.

## 6. Nguồn lực
CPU máy Andy (OpenCV `getGaborKernel` / `filter2D` + log-Gabor tự dựng bằng numpy FFT; **Frangi + skeleton tự viết bằng OpenCV / numpy** — đã kiểm 13/11: máy **không có** `scikit-image`, không cài thêm), ước ≤ 30 phút cho 142 + ~200 âm + 30 + 171 box × 4 nhánh × lưới tham số; 0 USD; không GPU. Chạy một mình (bài học hết RAM phiên 42).

## 7. Kết quả
(chưa chạy)

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-13 | Andy Tin #1284 "tư vấn chuyên sâu log-Gabor / elongated real Gabor (γ 0,3–0,7) từ dòng 480 GPT.md": §3.0 kiểm quy ước góc / γ (đã thử: OpenCV theta = pháp tuyến, γ < 1 kéo dài dọc vân) · γ {0,3 · 0,5 · 0,7} · λ thêm 0,75 w, **không dùng λ ≥ w** (trùng chu kỳ sợi — khác GPT) · §3.2c nhánh Gabor tuyệt đối · hàm mục tiêu J nhiều thành phần · tập âm đủ loại · 3 trạng thái · PSO sau lưới · sửa NMS vuông góc vết · đo recall theo góc / bề rộng, phân mảnh, "RF bỏ sót – Gabor thấy" · trả lời GPT: LineVue chỉ có box — DRAFT, chờ Andy duyệt |
| v0.1 | 2026-11-13 | DRAFT theo Andy Tin #1279 + tư vấn Grok / Copilot Q2 (CONS-065) — chờ Andy duyệt · Andy Tin #1280 "tiếp từ dòng 130 GROK.md": thêm §3.2b (log-Gabor · cặp vuông pha · điểm Fisher · NMS + hysteresis; PSO / GA / CNN hoãn — lý do) · Frangi tự viết (không có scikit-image) |
