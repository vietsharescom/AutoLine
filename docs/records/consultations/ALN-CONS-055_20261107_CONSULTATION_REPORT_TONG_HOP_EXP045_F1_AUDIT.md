# ALN-CONS-055 — Tổng hợp tư vấn: EXP-045 F1 + FN audit — precision thấp vì cái gì
ID: ALN-CONS-055 | Version: v0.1 | Status: DRAFT | Date: 2026-11-07
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-EXP-045](../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) v0.1 DRAFT · ALN-203 · QĐ 165 ([RPT-032](../reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) giai đoạn 1) · [ALN-REF-016](../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) v1.0 (QĐ 167) · ALN-197 (M1a) · ALN-206 (đo lặp)
Nguồn tư vấn: Copilot · GPT — gửi thẳng README EXP-045 v0.1 (không có phiếu request riêng). Nguyên văn ở `ALN-CONS-055/` (không sửa): `copilot_exp045_20261107.md` (sha256 đầu `E083DAB14912`) · `gpt_exp045_20261107.md` (sha256 đầu `4B3D635C947C`)

<!-- Andy phiên 28 (07/11): "precision thấp, nhưng chưa ai biết chính xác precision thấp vì cái gì. phân tích chi tiết …\COPILOT.md"
     → Claude phân tích trong chat; "đồng ý và lưu vào báo cáo phân tích tiếp gpt" + trích GPT "duyệt mục tiêu và kiến trúc thí nghiệm,
     nhưng chưa duyệt chạy toàn bộ mẫu theo đúng v0.1" → v0.1 này. -->

## 0. Kết luận một đoạn
Cả hai AI đồng ý **làm EXP-045 trước khi train lại**: hiện chỉ biết "precision thấp" (P @ 0,3 = 0,148), chưa biết box máy bị xoá là **rác thật**, **vết thật nhưng box sai hình**, hay **vết thật thước chưa vẽ** — ba loại cần ba cách sửa khác nhau. Copilot APPROVE nguyên trạng + 3 sửa nhỏ. GPT **duyệt mục tiêu + kiến trúc, chưa duyệt chạy v0.1**: sửa phân loại 2 tầng, tách đối chứng dương / âm, thêm nhóm G (vết cả người lẫn máy bỏ sót), cổng T3 xem theo nguồn, kiểm lặp người, thêm trạng thái kết luận `GT AUDIT REQUIRED`. Claude: nhận gần hết; gộp 3 lượt giao diện của GPT còn 2 lượt; cỡ mẫu theo GPT (lượt 1 ~80 box) + lượt 2 mở rộng (đáp ý Copilot ≥ 150). Phương án gộp ở §4 → EXP-045 v0.2, **chờ Andy duyệt** (QĐ 109).

## 1. Nguồn tư vấn
Copilot + GPT, nguyên văn ở `ALN-CONS-055/` (xem đầu tệp). Bằng chứng đã có (Claude kiểm, V1):
| Nguồn | Số | Ghi chú |
|---|---|---|
| L01 — Andy duyệt nháp thật | xoá **10 / 69 box (14 %)**: dirt 8 · background 1 · texture 1; nguồn gpt_v23 5 · hydro1 5 | đọc `runs/STAGE1/lo_L01/mau_am.json` phiên 28 |
| Q4 — thước | **~72 %** box máy là "xoá" (3,84 / 5,33 box / ảnh), kéo sửa 0,64 / ảnh | EXP-044 · REF-016 §3.6 |
| EXP-032 pilot | 71 box "cần xem" — Claude gán mắt, **Andy chưa kiểm** | không dùng làm số |
Câu cần trả lời: vì sao người duyệt thật xoá 14 % mà thước tính 72 %.

## 2. Phân tích từng báo cáo
### 2.1 Copilot (nguyên văn `copilot_exp045_20261107.md`)
| # | Ý Copilot | Claude | Lý do |
|---|---|---|---|
| C1 | EXP-045 làm trước D2 retrain — "không train lại detector khi chưa biết nó sai vì cái gì" | **Đồng ý** | đúng thứ tự QĐ 165 |
| C2 | Cổng T3 (`vet_chua_ve` ≥ 25 % → M1a) là luật mạnh nhất | **Đồng ý** | thước thiếu → mọi lần train tối ưu lên dữ liệu sai |
| C3 | T1 80 → **≥ 150 ô** (nhiều lớp nguyên nhân, 80 dễ nhiễu) | **Một phần** | KTC ±11 điểm % (80) vs ±8 (150) đúng; nhưng tốn công Andy → lượt 1 ~80, lượt 2 mở rộng (§4) |
| C4 | Thêm nhãn **mảnh vỡ** (1 vết bị cắt thành nhiều box) | **Đồng ý** → `manh_vo` | khác `trung`; đo luật gộp 0,5 sợi (QĐ 164 / 166) đủ chưa |
| C5 | Dự đoán FP = bụi / kết cấu / khe sợi, không phải phụ kiện (đã có lọc dải cáp); FN = vết rất mảnh | **Giả thuyết (V3)** | mask có lỗi biên; EXP-041 có FP trên bu-lông → giữ N05 |
| C6 | Đưa verifier F4 lên ngay sau F2 | **Chưa** | đổi thứ tự QĐ 165 (F4 có điều kiện, cuối) — quyết sau kết quả F1; Copilot chép sai lộ trình (F1 → F2 → F3 → D1; thật: F1 → D1 → F2) |
| C7 | EXP-045 tạo "bộ âm khó đầu tiên, giá trị hơn 79 ảnh train" | **Không nhận** | chỉ A + B (~81 box) được train; C / D / E là thước Q4 / E3, `leak_guard` chặn |
Claude thêm (cả hai AI chưa nêu ở vòng Copilot): (a) `vet_lech` ở IoU 0,3 bị tính 1 FP + 1 FN → phải tách khỏi "FP thật"; (b) người duyệt **có nháp** dễ giữ box (L01) → cần kiểm thiên "giữ", không chỉ thiên "xoá".

### 2.2 GPT (nguyên văn `gpt_exp045_20261107.md`)
| # | Ý GPT | Claude | Lý do / cách đưa vào |
|---|---|---|---|
| G1 | Tầng 1 đang trộn 2 câu (có vết không? · box quan hệ thế nào với GT?) → tách: **tầng 1** `co_vet` / `khong_vet` / `bat_dinh`; **tầng 2** (khi `co_vet`) `vet_dung` / `vet_lech` / `vet_chua_ve` / `trung` / `phu_nhieu` + thứ tự quyết định; nhiều lỗi → 1 nhãn chính + cờ phụ; `trung` ghi `duplicate_of` | **Đồng ý** | điểm mạnh nhất; thêm `manh_vo` (C4) vào tầng 2 |
| G2 | Nhóm A: Andy gán lại từ đầu, **không thấy nhãn Claude**; lưu video · toạ độ · điểm tin · nguồn · trước / sau hậu xử lý (ẩn với người gán) | **Đồng ý** | test: html không chứa cột gán mắt EXP-032 |
| G3 | Nhóm B dùng kiểm **hành vi người duyệt**, không gộp trọng số với C | **Đồng ý** | = kiểm thiên "giữ" Claude đề xuất |
| G4 | Q4 sau audit **không còn "holdout chưa mở"**: vẫn không train / không chọn ngưỡng, nhưng sửa GT theo audit Q4 → cần tập nghiệm thu mới độc lập | **Đồng ý** | đã có trong QĐ 165: tập video mới ALN-205 cho nghiệm thu cuối → ghi rõ ở README |
| G5 | Nhóm D (E3) sang lượt 2 | **Đồng ý** | v0.1 đã để D lượt 2 khi thiếu giờ |
| G6 | FN chia 3 nhóm: khó nhận diện (mờ / mảnh / nhỏ) · khó định vị (`may_lech`) · lỗi quy ước GT; lưu ID box máy gần nhất + IoU + khoảng tâm | **Đồng ý** | |
| G7 | F tách **BOX_ITEM** (TP controls) và **PATCH_ITEM** (dải cáp sạch) — không chung mẫu số | **Đồng ý** | |
| G8 | Thêm **nhóm G — random strip audit** 10–15 vùng (lượt 1): Andy rà vùng không overlay → đối chiếu GT + máy → tìm vết **cả hai bỏ sót** | **Đồng ý** | đúng lo ngại GPT đã nêu ở phản biện REF-016 §4.2 |
| G9 | Giao diện **3 lượt**: không box → bật box máy → mới hiện GT | **Một phần** → **2 lượt** | lượt 1 crop **không box** (`co_vet` / `khong_vet` / `bat_dinh` + mã N); lượt 2 hiện box máy **và** GT cùng lúc (tầng 2). Lượt 1 đã khoá "có vết" trước khi thấy GT nên vẫn chặn dẫn dắt; 3 lượt tốn ~1,5× giờ Andy. Thêm: crop luôn đặt giữa vị trí box → có gợi ý "ở đây có gì" → trộn ô PATCH (F âm + G) vào lượt 1 để giảm gợi ý |
| G10 | T1 giữ ≥ 80, đọc là "đủ chẩn đoán sơ bộ"; ghi số theo nhóm / video / ảnh; audit toàn bộ = thống kê mô tả, không suy rộng | **Đồng ý** | thay C3: lượt 1 ≥ 80, lượt 2 mở tới toàn bộ ~196 nếu T3 / T4 lưng chừng |
| G11 | T2a TP controls ≥ 80 % `co_vet` · **T2b** đối chứng âm ≥ 80 % `khong_vet` | **Đồng ý** | thêm **T2c**: nhóm B (Andy đã xoá L01) — nếu nay gán `co_vet` nhiều → số 14 % L01 không tin được |
| G12 | T3 báo theo **từng nguồn A / B / C** + gộp; ≥ 25 % hoặc tập trung 1 nguồn / video → **tín hiệu mở M1a**, không phải kết luận precision thấp đúng bằng tỉ lệ đó | **Đồng ý** | |
| G13 | T4 Pareto theo **box · ảnh · video · cáp A / B / C**; 40 % chỉ là luật ưu tiên | **Đồng ý** | |
| G14 | **T5** nhất quán người: người thứ hai 20–30 %, không có → Andy gán lại 20–30 ô sau 7–14 ngày | **Một phần** | chỉ có Andy → gán lại mù 20–30 ô, cách **≥ 48 giờ** (cùng luật ALN-206) để không chặn tiến độ 1–2 tuần |
| G15 | Thêm trạng thái kết luận **GT AUDIT REQUIRED** cạnh ĐẠT / INCONCLUSIVE | **Đồng ý** | quyết định có được dùng số P / R hiện tại hay không |
| G16 | Bảng "kết quả → làm gì" khoá trước (N03 cao → âm khó khe sợi · `vet_lech` cao → hình học · FN mảnh → crop / tile …) | **Đồng ý** | đưa nguyên vào §2.3 README |
| G17 | Âm khó: chỉ `khong_vet` rõ, thuộc tập được train; kiểm A / B có thực sự train-eligible | **Đồng ý** | kiểm bằng `leak_guard` lúc `gom`, chưa claim |
| G18 | Thời gian 30–45 giây / ô (ước, GPT tự ghi chưa đo) · lượt 1 ~80 ô ≈ 40–60 phút | **Nhận làm ước V3** | đo thật bằng trang gán (ghi giờ mỗi ô) |
| G19 | Lưu số đếm gốc cạnh tỉ lệ (18 / 50 ≠ 18 / 115) | **Đồng ý** | |
GPT chưa nêu: nhãn `manh_vo` (Copilot) · kiểm thiên "giữ" bằng nhóm B (Claude, G11 T2c).

## 3. So sánh các báo cáo
| Điểm | Copilot | GPT | Chọn |
|---|---|---|---|
| Duyệt v0.1 | APPROVE nguyên trạng | duyệt mục tiêu + kiến trúc, chưa duyệt chạy | GPT — sửa thành v0.2 trước khi chạy |
| Cỡ mẫu | ≥ 150 ô | ≥ 80 là chẩn đoán sơ bộ, chia 2 lượt | GPT + lượt 2 mở rộng (đáp ý Copilot) |
| Phân loại | thêm `manh_vo` | tách 2 tầng có vết / quan hệ GT | cả hai |
| Vết cả hai bỏ sót | không nêu | nhóm G random strip | GPT |
| Verifier | lên ngay sau F2 | không nêu | giữ QĐ 165 |
| Âm khó | "tài sản lớn hơn 79 ảnh" | chỉ `khong_vet` rõ + train-eligible | GPT |

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất — EXP-045 v0.2 (chờ Andy duyệt)
1. **§1 thêm câu 4:** có vết mà cả người lẫn máy bỏ sót không (nhóm G).
2. **Phân loại 2 tầng (G1 + C4):** tầng 1 `co_vet` / `khong_vet` / `bat_dinh` (+ N01–N05 · N09 · N10 khi `khong_vet`); tầng 2 `vet_dung` / `vet_lech` / `vet_chua_ve` / `trung` (+ `duplicate_of`) / `phu_nhieu` / `manh_vo`; 1 nhãn chính + cờ phụ.
3. **Giao diện 2 lượt (G9):** lượt 1 crop không box, trộn ô PATCH; lượt 2 box máy + GT. Không hiện nhãn Claude / nguồn / điểm tin. Ghi giờ mỗi ô.
4. **Mẫu lượt 1 (~140 ô, ~70–105 phút ước V3):** A 40–50 · B 10 · C 30–40 (BOX ≥ 80 thuộc A + B + C) · E 20–30 · F dương 15 · F âm 10 (PATCH) · G 10–15 (PATCH); chọn theo video, không lấy ô đầu. **Lượt 2:** D (E3) + mở A / C tới toàn bộ nếu cần.
5. **Tiêu chí:** T1 ≥ 80 BOX A + B + C (sơ bộ) · T2a ≥ 80 % TP `co_vet` · T2b ≥ 80 % PATCH âm `khong_vet` · T2c nhóm B — báo tỉ lệ `co_vet` (cao → L01 thiên giữ) · T3 `vet_chua_ve` theo A / B / C + gộp, ≥ 25 % hoặc tập trung → **GT AUDIT REQUIRED** → M1a · T4 Pareto box / ảnh / video / cáp · T5 Andy gán lại mù 20–30 ô sau ≥ 48 giờ · T6 FN 3 nhóm + G có ≥ 1 lượt · T7 C / D / E không vào âm khó, A / B qua `leak_guard`. Kết luận 3 trạng thái: **ĐẠT** · **INCONCLUSIVE** · **GT AUDIT REQUIRED**.
6. **Báo cáo:** tách 3 khối — rác thật (N) · lỗi hình học (`vet_lech` / `trung` / `phu_nhieu` / `manh_vo`) · thước thiếu (`vet_chua_ve`); số đếm gốc + tỉ lệ + KTC theo video; bảng "kết quả → làm gì" (G16) khoá trước.
7. **Q4 sau audit (G4):** ghi "đã mở để audit"; nghiệm thu cuối dựa tập video mới (ALN-205).
8. **Không đổi QĐ 165:** verifier F4 giữ chỗ cũ (C6).
0 USD, không GPU, không train.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- C6 verifier lên sớm: đổi thứ tự QĐ 165 khi chưa có số F1.
- C7 "âm khó giá trị hơn 79 ảnh": C / D / E là thước, không train được.
- G9 3 lượt giao diện: gộp 2 lượt (đủ chặn dẫn dắt, ít giờ hơn).
- G14 kiểm lặp 7–14 ngày / người thứ hai: chỉ có Andy; dùng ≥ 48 giờ như ALN-206.

## 6. Việc tiếp theo
1. Andy duyệt §4 → Claude viết EXP-045 v0.2 (README DRAFT) → Andy duyệt README (QĐ 109).
2. Test trước `tests/test_f1_audit.py` → `f1.py --buoc gom / trang` → Andy gán lượt 1.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-07 | Andy "ok" §4 → **QĐ 168** → EXP-045 v0.2 DRAFT |
| v0.1 DRAFT | 2026-11-07 | Phiên 28 — tổng hợp Copilot (C1–C7) + GPT (G1–G19) về EXP-045 v0.1; phương án v0.2 §4 chờ Andy |
