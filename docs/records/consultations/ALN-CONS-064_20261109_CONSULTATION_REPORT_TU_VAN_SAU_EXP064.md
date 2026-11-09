# ALN-CONS-064 — Tổng hợp tư vấn GPT + Copilot sau EXP-064: kế hoạch cải tiến 5 chương trình (gộp mảnh P0)
ID: ALN-CONS-064 | Version: v1.1 | Status: DRAFT — chờ Andy quyết (§4) | Date: 2026-11-09
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [EXP-062](../../../experiments/ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) · [EXP-063](../../../experiments/ALN-EXP-063_20261109_TRAIN_LAI_NHAN_QD138/README.md) · [EXP-064](../../../experiments/ALN-EXP-064_20261109_QUY_UOC_CO_BOX/README.md) · [ALN-RPT-035](../reports/ALN-RPT-035_20261109_TONG_KET_CAI_TIEN_NHAP/README.md) · [FID-002](../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · CT-027 / ALN-219 · QĐ 154 / 192 / 201 / 209
Nguồn tư vấn: Andy gửi (Andy nêu "GPT và Copilot") — nguyên văn ở `ALN-CONS-064/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho | Ngày |
|---|---|---|---|
| Tệp `GPT.md` Andy dán — **một bản trả lời, không ghi tên model** (Andy nêu GPT + Copilot; Claude không tách được phần nào của ai) | [tu_van_sau_exp064_20261109.md](ALN-CONS-064/tu_van_sau_exp064_20261109.md) · 14 529 byte · `a39fb00b…ff549e6` | đọc RPT-035 v1.3 + báo cáo Word EXP-064 v1.0; đề xuất kế hoạch cải tiến lớn tiếp theo | 2026-11-09 |
| **Copilot** — `COPILOT.md` Andy dán | [copilot_sau_rpt035_20261109.md](ALN-CONS-064/copilot_sau_rpt035_20261109.md) · 5 720 byte · `6877e5b3…afa290c` | đọc **RPT-035 v1.3 Word** (trước EXP-062 / 063 / 064); kế hoạch 4 phase | 2026-11-09 |
Cả hai **không nhắc EXP-062 / EXP-063** và **không trả lời** câu Andy hỏi cùng ngày (tạm dừng để nghiệm thu? khi nào bàn giao? chỉ số bàn giao?). Copilot có các mã trích `turn281search2` hỏng (mã nội bộ ChatGPT / Copilot, không trỏ tới tài liệu nào).

### 2b. Copilot — đối chiếu
| # | Ý Copilot | Claude kiểm (V0–V3) | Nhận / không |
|---|---|---|---|
| C1 | KPI đúng là thao tác / ảnh (−36 %), không phải mAP / F1 | Khớp mục đích dự án (QĐ 107 / 119) | **Nhận** |
| C2 | Nút thắt lớn nhất = **hiệu chỉnh điểm RF** (RF thấy nhưng điểm < 0,10) | Khớp EXP-062 (V0): xếp hạng kém | **Nhận** phần chẩn đoán |
| C3 | P1: **Đ2 — tăng điểm RF vết yếu** bằng nhãn sửa | **Đã làm = EXP-063, KHÔNG ĐẠT** (điểm rác tăng cùng) | **Không nhận như viết** |
| C4 | "15 / 18 vết chỉ GPT bắt, đa số crushed" | 18 = lượt vết × seed; crushed theo nhãn cũ (EXP-062 §6) | Sửa cách gọi |
| C5 | Phase 1–2: chuẩn định nghĩa (EXP-047 ngưỡng nhìn) + **sửa GT pilot / Q4** (ALN-197), KPI "GT completeness < 10 %, hiện audit 22 %" | Cần người vẽ / chấm → QĐ 192 (không giao CVAT cho Andy). EXP-064: lỗi thước về cỡ box chỉ 1,5–6 % → sửa GT **không** phải đòn bẩy cho trượt IoU. Số "22 %" **chưa xác minh nguồn** — trùng tỉ lệ vết **máy** mất hẳn ở B0 (22–24 %, EXP-062), không phải tỉ lệ GT thiếu | Ghi nhận hướng định nghĩa; **không** ưu tiên sửa GT |
| C6 | Phase 4: **Verifier** defect / không defect (dirt, mold, texture, hardware) sau RF | Gần với EXP-048 lọc DINOv2 (CHƯA ĐỦ) + EXP-050 âm khó (không thắng) | Không nhận lúc này |
| C7 | Mục tiêu checkpoint: P@0,3 0,33 → 0,45 / 0,17 → 0,30 · R tâm ≥ 0,75 · thao tác 4,46 → 3,0 · xoá 3,84 → 2,0 | "xoá 3,84" **không khớp** số đo (B0 xoá 3,13 / 3,07; S3 2,93 / 2,88); thao tác pilot 3,0 thấp hơn trần gộp mảnh pilot (4,07) | Ghi nhận như đích dài hạn, không làm tiêu chí EXP |
| C8 | Vùng dày đặc: 2 lớp Damage Region + defect riêng (iscrowd) | EXP-062 F (V0): Q4 P@0,3 0,157 → 0,174, −0,44 xoá / ảnh; pilot ~0 | Nhận, ưu tiên thấp (P3 — Copilot cũng xếp P3) |
| C9 | Không dùng "đậm hơn = lỗi"; đặc trưng dài / sợi, diện tích / sợi², độ sắc cạnh, hướng, độ biến thiên vân | Khớp EXP-047 (ảnh không lỗi tối hơn) | Nhận làm ghi chú cho EXP-047 |
| C10 | Video mới `_14` + đo giờ thật (P2) | Khớp Claude + GPT | **Nhận** |
Copilot **không biết** phát hiện vỡ mảnh (EXP-064) — đòn bẩy lớn nhất hiện có.

## 2. Phân tích từng báo cáo — đối chiếu từng ý với số đo
| # | Ý tư vấn | Claude kiểm (V0–V3) | Nhận / không |
|---|---|---|---|
| 1 | Gộp mảnh là ưu tiên P0; không phóng box đều | Khớp EXP-064 (V0): L1 vỡ mảnh 62 % Q4; T3 −0,07 < MDE | **Nhận** = CT-027 / ALN-219 |
| 2 | Trần T2 (2,83 / 0,318) ≠ kết quả làm được | Khớp README EXP-064 §6 | **Nhận** |
| 3 | Chỉ số bắt buộc của EXP gộp mảnh: box trước / sau, gộp đúng, **gộp nhầm**, P / R / R tâm, thao tác tách xoá / kéo / vẽ thêm, theo seed + video | Bổ sung hợp lý; "gộp nhầm" là rủi ro đã thấy ở EXP-046B và luật gộp QĐ 164 | **Nhận** vào README EXP gộp mảnh |
| 4 | Giữ `p23_hydro1_s0` + B0 làm baseline; S3 ứng viên; Q4 chỉ chẩn đoán; 0 USD; README duyệt trước | Khớp QĐ hiện hành | **Nhận** |
| 5 | **Chương trình 2:** sửa nhãn QĐ 138 + vết thiếu, giữ công thức `p23` để cải thiện scoring | **Đã làm = EXP-063 (V0), KHÔNG ĐẠT**: điểm vết +0,056 nhưng rác cũng tăng; B0 pilot 4,63 → 5,11, Q4 4,19 → 4,83. Tư vấn không có số này. Tư vấn §VII cũng tự nói "không train lại theo cách cũ khi chưa có giả thuyết mới" | **Không nhận như viết** — chỉ mở lại khi có giả thuyết mới / dữ liệu nhiều hơn hẳn 23 ảnh |
| 6 | Chương trình 3: ngưỡng theo box thay gate theo ảnh; sửa gộp vết dài | Đ3 / Đ4 RPT-035; EXP-062: chênh dự kiến sát / dưới MDE | Nhận, thứ tự sau |
| 7 | Chương trình 4: hard negative (dirt / shadow / hardware…) do người xác nhận | Cần người xác nhận → đụng QĐ 192 (không giao CVAT cho Andy); EXP-050 âm khó đã không thắng | Ghi nhận, **chưa lên kế hoạch** |
| 8 | Chương trình 5: tập xác nhận video mới, GT vẽ không nhìn box máy, đo giờ thật | Đúng hướng; nhưng vẽ GT mới trái QĐ 154 / 192 nếu giao Andy → cần nguồn vẽ khác hoặc Kinectrics | Nhận hướng, **Andy quyết người vẽ** |
| 9 | KPI phát triển: Q4 ≤ 2,5 thao tác · R tâm ≥ 0,85 · P@0,3 ≥ 0,35 / 0,45 | **Không khả thi chỉ bằng gộp mảnh:** Q4 ≤ 2,5 thấp hơn cả trần oracle T2 (2,83); gộp mảnh **làm giảm** R tâm (T2: 0,770 → 0,733) → R tâm ≥ 0,85 cần cải thiện detector / dữ liệu, không đến từ gộp | Ghi là đích dài hạn, **không dùng làm tiêu chí EXP gộp mảnh** |
| 10 | "Score RF trên 18 defect EXP-060" | 18 là **lượt vết × seed** (15 pilot / 2 seed + 3 Q4 / 3 seed), không phải 18 vết (EXP-062 §6) | Sửa cách gọi khi dùng |
| 11 | Thứ tự 10 bước: gộp mảnh → scoring → rule → video mới → giờ thật → mới quyết checkpoint | **Không có mốc nghiệm thu / bàn giao** — E3 (thước chính FID-002) chưa từng chấm với B0 | Xem §3 |

## 3. So sánh các báo cáo
| Chủ đề | GPT (`GPT.md`, có EXP-064) | Copilot (chỉ RPT-035) | Số đo hiện có |
|---|---|---|---|
| Đòn bẩy số 1 | **gộp mảnh** | hiệu chỉnh điểm RF (Đ2) | gộp mảnh: trần Q4 −32 %; Đ2 = EXP-063 KHÔNG ĐẠT |
| Train lại trên nhãn sửa | P1 (Chương trình 2) | P1 (Đ2) | **đã làm, thua** |
| Sửa GT / định nghĩa | Chương trình 4–5 | Phase 1–2 (P0) | lỗi thước cỡ box 1,5–6 %; cần người → QĐ 192 |
| Verifier / hard negative | Chương trình 4 | Phase 4 | EXP-048 / 050 chưa đủ |
| Video mới + giờ thật | có | có | chưa làm — **cả hai đồng ý** |
| Mốc nghiệm thu / bàn giao | **không có** | **không có** | E3 chưa chấm |
→ Chỗ cả hai cùng đúng: thao tác / giờ là thước đúng; không train backbone mới; cần video mới + giờ thật. Chỗ cả hai cùng thiếu: kết quả EXP-063 và mốc nghiệm thu.

So với **phân tích Claude** (tin trả lời Andy cùng ngày): **giống** — gộp mảnh là đòn bẩy kế, trần oracle không phải cam kết, dừng tinh chỉnh ngưỡng / phóng box, giữ B0, cần video mới + giờ thật. **Khác** — tư vấn đặt "scoring bằng nhãn QĐ 138" (P1) và chưa có mốc nghiệm thu; Claude đặt nghiệm thu B0 trên E3 trước, bỏ nhánh nhãn QĐ 138 (EXP-063), và coi dữ liệu Stage 1 đã sửa là đòn bẩy scoring dài hạn.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
1. **Nghiệm thu B0 trước** (FID-002 / QĐ 154): khoá `p23_hydro1_s0` + B0 (sha cấu hình hiện hành `3527…`), chạy một lần E3 20 + Q4 30, 0 USD (GPT E3 đã lưu) → bàn giao mức L1 với số thật + giới hạn. Tư vấn giữ B0 làm baseline nên không mâu thuẫn; chỉ khác là tư vấn chưa đặt mốc bàn giao.
2. **Ngay sau đó: gộp mảnh** (CT-027 / ALN-219) theo thiết kế tư vấn §III-1 + chỉ số §2 #3; tiêu chí = luật A / B / C / D, **không** dùng KPI #9.
3. **Bỏ Chương trình 2 dạng hiện tại** (đã là EXP-063); scoring chỉ quay lại khi có dữ liệu Stage 1 đã sửa đủ nhiều.
4. Chương trình 3 / 4 / 5: giữ thứ tự sau; Chương trình 5 cần Andy chọn người vẽ GT video mới (không giao CVAT cho Andy — QĐ 192) + đo giờ thật (Kinectrics — QĐ 119).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- **Chương trình 2 (train lại `p23` trên nhãn QĐ 138 + vết thiếu, cùng công thức):** đã chạy = EXP-063, KHÔNG ĐẠT (điểm rác tăng cùng điểm vết; thao tác +10 % / +15 %); lần thứ 4 train lại không thắng `p23`.
- **KPI Q4 ≤ 2,5 thao tác · R tâm ≥ 0,85 làm tiêu chí gộp mảnh:** thấp hơn trần oracle T2 (2,83) và gộp mảnh làm giảm R tâm (0,770 → 0,733) → không đạt được bằng bước này; dùng luật A / B / C / D.
- **"18 defect EXP-060":** là 18 lượt vết × seed.
- **Copilot Đ2 / sửa GT pilot + Q4 làm P0:** Đ2 đã thua (EXP-063); sửa GT không giải trượt IoU (EXP-064 L2 1,5–6 %) và cần người vẽ (QĐ 192).
- **Copilot Verifier dirt / mold:** hướng tương tự EXP-048 / 050 đã chưa đủ; chỉ mở lại khi có nhãn âm do người xác nhận từ lô thật.
- **Số Copilot "xoá 3,84" và "audit 22 %":** không khớp số đo / chưa xác minh nguồn — không dùng.

## 6. Việc tiếp theo
| # | Quyết định (Andy) | Claude khuyến nghị |
|---|---|---|
| 1 | Nghiệm thu B0 ngay (E3 + Q4) rồi mới gộp mảnh, hay gộp mảnh trước | **Nghiệm thu B0 ngay** |
| 2 | Cho viết README EXP gộp mảnh (tư vấn QĐ 1) | Có — sau khi khoá nghiệm thu |
| 3 | Ban hành luật kết luận A / B / C / D, thêm "số vết bị gộp nhầm" (tư vấn QĐ 2) | Có |
| 4 | Không nhận Chương trình 2 như viết (EXP-063 đã làm) | Có |

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.1 DRAFT | 2026-11-09 | Thêm Copilot (`COPILOT.md`, đọc RPT-035 v1.3): 10 ý đối chiếu C1–C10 + bảng so sánh GPT / Copilot / số đo |
| v1.0 DRAFT | 2026-11-09 | Andy "BÁO CÁO TƯ VẤN GPT VÀ COPILOT. TỔNG HỢP PHÂN TÍCH TRƯỚC." — lưu nguyên văn, đối chiếu 11 ý với EXP-062 / 063 / 064 |
