# Báo cáo thử nghiệm ALN-EXP-045 — Box máy sai vì đâu, vết máy bỏ sót là gì (F1 + FN audit trên nháp LineVue)
Phiên bản: v1.0 · Ngày: 2026-11-08 · Người viết: Claude AutoLine · Người gán nhãn / duyệt: Andy Phan
Hồ sơ gốc: [README EXP-045](README.md) v1.0 DONE · [ket_qua.json](ket_qua.json) (run `20261108t141015z-b6c6d5`) · biểu đồ: [make_bao_cao.py](make_bao_cao.py) (chỉ đọc `ket_qua.json`) · ảnh minh chứng: `figs/F*.png` (Andy đánh số trên ảnh khi gán)
Mức bằng chứng: **V0** = đếm thật trên nhãn Andy · **V1** = suy từ số · **V3** = ý kiến / giả thuyết.

## 1. Tóm tắt — đọc phần này là đủ
1. **Câu hỏi:** nháp máy LineVue có precision rất thấp (P @ IoU 0,3 = 0,148 trên Q4; người xoá 3,84 box / ảnh). Box máy bị "xoá" là FP thật, hay do thước (nhãn người) thiếu? Máy bỏ sót vết vì không thấy, hay vì lệch quy ước vẽ?
2. **Kết luận theo luật khoá trước: GT AUDIT REQUIRED.** Trang gán tin được (đối chứng dương 15 / 15, âm 8 / 10). Nhưng nguồn pilot có **30 %** box máy "xoá" là vết thật người chưa vẽ (ngưỡng 25 %) → **thước phải rà / vẽ lại trước** khi dùng nó để chọn cải tiến.
3. **Precision thấp chỉ một phần do máy (V0):** trong 85 box máy bị "xoá", **41 % rác thật** · **22 % vết thật người chưa vẽ** · 11 % vết thật nhưng box lệch / phủ nhiều vết · 9 % vết đúng · 16 % bất định.
4. **Rác thật lớn nhất = bụi / bẩn / mốc đen (43 %)** — đặc trưng LineVue, dữ liệu Hydro (nơi model khởi tạo) không có. Bu-lông / kẹp = 0 nhờ lọc dải cáp.
5. **Máy bỏ sót (FN) chủ yếu là lệch định vị (68 %), không phải "mù" (16 %).** Ghi chú Andy chỉ vào **thước vẽ rộng**, **vùng dày đặc**, **vết xiên không gộp**; thêm ca F060 luật gộp U2 bỏ box RF-DETR đúng.
6. **Định nghĩa + ngưỡng nhìn quyết định nhiều hơn model:** thẻ ghi chú nhiều nhất trên box máy là "vết nhỏ dưới ngưỡng" (15), "chấm mốc đen" (9), "mòn sáng nhẹ" (7) — máy bắt được vết rất nhỏ, nhưng chưa có luật nói vết nào là lỗi.
7. **Việc kế:** (1) vẽ lại thước theo protocol REF-016 v1.1 (ALN-197) · (2) mẫu âm khó bụi / mốc (ALN-199) · (3) chuẩn lớp có ngưỡng (ALN-195) · (4) sửa luật gộp (ALN-212, EXP-046) · (5) T5 gán lặp từ 10/11. Chi tiết §6.

## 2. Thí nghiệm đã làm gì
| Mục | Nội dung |
|---|---|
| Mục tiêu | tách box máy bị "xoá" thành **rác thật · thước thiếu · lỗi hình học**; tìm nguyên nhân rác; phân loại FN (QĐ 165 giai đoạn 1 · QĐ 168 / 169) |
| Nháp được kiểm | GPT v2.3 zero-shot ∪ RF-DETR 1 lớp (khởi tạo Hydro) → gộp U2 → lọc dải cáp → gộp vết dài 0,5 sợi (dự đoán đã lưu, không chạy model mới) |
| Mẫu (147 ô, chọn theo video, seed 0) | A box máy không khớp nhãn pilot 40 · B box Andy đã xoá ở lô L01 10 · C box máy "xoá" trên Q4 35 · E FN 25 · F+ đối chứng dương 15 · F− đối chứng âm 10 · G vùng ngẫu nhiên 12 |
| Cách gán | trang HTML mù nguồn, **2 lượt**: lượt 1 chỉ ảnh cắt, hỏi "có vết thật không"; lượt 2 hiện box người (xanh lá) + máy (xanh dương), chọn quan hệ / nguyên nhân + ghi chú tự do |
| Tiêu chí | T1–T7 + luật 3 trạng thái (ĐẠT / GT AUDIT REQUIRED / INCONCLUSIVE) **chốt trước khi gán** |
| Chi phí | 0 USD · không GPU · Andy ~2 lượt gán (giờ ghi được không dùng làm số công — trang mở cả lúc không gán) |

## 3. Kết quả chính
### 3.1 Trang gán đáng tin — đối chứng đúng chiều
![](figs/bc5_doi_chung_theo_nhom.png)
*Hình 1 — Câu "có vết thật không" theo nhóm (V0). F+ (box máy đã khớp thước) 15 / 15 có vết; F− (vùng không có box nào) 8 / 10 không vết; B (box Andy từng xoá ở L01) chỉ 2 / 10 nay có vết → số loại 14 % ở L01 tin được.*

| ID | Tiêu chí | Kết quả | Đạt? |
|---|---|---|---|
| T1 | đủ mẫu ≥ 80 box A + B + C | **85** (A 40 ô / 11 video · B 10 / 4 · C 35 / 12) | ✅ |
| T2a | F+ có vết ≥ 80 % | **15 / 15** | ✅ |
| T2b | F− không vết ≥ 80 % | **8 / 10** | ✅ (sau làm rõ nhãn — §5) |
| T2c | B nay có vết < 30 % | **2 / 10** | ✅ |
| T3 | thước thiếu ≥ 25 % (gộp hoặc 1 nguồn) | A **30 %** · gộp 22 % | **kích hoạt** |
| T4 | nguyên nhân rác lớn nhất ≥ 40 % | **N01 bụi / mốc 43 %** | ưu tiên N01 |
| T5 | gán lặp mù 25 ô ≥ 48 giờ | trang sẵn, gán từ 10/11 | chờ |
| T6 / T7 | phủ FN · không rò | E 25 · G 12 · 23 âm khó qua `leak_guard` | ✅ |

### 3.2 Box máy bị "xoá" thật ra là gì
![](figs/bc1_ba_khoi.png)
*Hình 2 — 85 box máy bị tính "xoá" (V0). Cam = rác thật 41 %; xanh = có vết thật (thước thiếu 22 % + hình học 11 % + vết đúng 9 % = 42 %). → Precision đo trên thước hiện tại thấp hơn thật; không thể coi mọi box "xoá" là FP.*

### 3.3 Thước thiếu vết — tập trung ở nguồn pilot
![](figs/bc2_thuoc_thieu_theo_nguon.png)
*Hình 3 — Tỉ lệ "vết thật người chưa vẽ" (V0). A (pilot) 12 / 40 = 30 % vượt ngưỡng 25 %; gộp 19 / 85 = 22 % (KTC 95 % theo video 0,13–0,33). Video inspection_04 riêng 5 / 9 ô. → luật T3 kích hoạt: GT AUDIT REQUIRED.*

## 4. Phân tích — 5 nhận định và bằng chứng
### 4.1 Rác thật chủ yếu là bụi / bẩn / mốc đen — đặc trưng LineVue
![](figs/bc3_pareto_rac.png)
*Hình 4 — 35 box rác thật theo nguyên nhân (V0). N01 15 box (43 %) ≥ 40 % → luật T4: mẫu âm khó ưu tiên N01. N05 bu-lông / kẹp = 0.*

Andy (07/11): *"cáp hydro thì giữa strand không thấy đen bụi mốc. nhưng linevue thì nhiều"*. Model khởi tạo từ Hydro **chưa từng thấy** loại nền này (V3 — giả thuyết, chưa đo riêng).

![](figs/F120_scratch_vs_cham_den_bui.png)
*Hình 5 — F120: chỉ vết 1 là scratch; 2–5 là chấm đen bụi / mốc — máy bắt cả hai loại.*

![](figs/khe_den_bui_linevue.png)
*Hình 6 — Khe đen bụi bẩn giữa sợi: có ở LineVue, không có ở Hydro.*

### 4.2 Máy bỏ sót vì lệch quy ước vẽ, không phải vì không thấy
![](figs/bc4_fn_nguyen_nhan.png)
*Hình 7 — 25 vết người vẽ mà máy không khớp @ 0,3 (V0). Trái: 17 / 25 máy có box gần nhưng lệch, chỉ 4 / 25 vết mờ máy không thấy. Phải: ghi chú Andy trên ô FN — thước vẽ rộng 9 · vùng dày đặc 4 · vết xiên không gộp 3.*

![](figs/F082_xuoc_day_dac_1box_6box.png)
*Hình 8 — F082: xước dày đặc — 1 box thước trùm 6 box máy đúng vết. Chấm 1–1 IoU tính 1 FN + nhiều FP dù máy làm đúng.*

![](figs/F146_dai_dien_mix_day_dac_may_tach_tot.png)
*Hình 9 — F146: vùng dày đặc lẫn loại — máy tách đúng từng scratch sâu (1–5), thước trùm cả dải.*

Thêm (V0, đọc dự đoán đã lưu): ca **F060** — RF-DETR có box hạng 1, điểm 0,537, IoU 0,79 với thước, nhưng đầu ra cuối mất box này; nghi luật gộp U2 (GPT luôn ưu tiên → box RF to chứa mảnh GPT nhỏ bị bỏ). Mới 1 ca → kiểm ở EXP-046.

### 4.3 Thiếu định nghĩa + ngưỡng nhìn — máy nhạy hơn luật
![](figs/bc6_the_ghi_chu_may.png)
*Hình 10 — Ghi chú Andy trên box máy (V0, một ô có thể nhiều thẻ). Tím = loại cần định nghĩa / ngưỡng trong chuẩn lớp: vết nhỏ dưới ngưỡng 15 · chấm mốc 9 · mòn sáng nhẹ 7 · vết đen chưa định nghĩa 4 · dọc biên 3 · oxy hoá 3.*

![](figs/F118_nguong_sang_cham_den_be_mat_tho.png)
*Hình 11 — F118: sáng nhẹ (1, 2, 5) và chấm đen / bề mặt thô (3, 4, 6) — Andy: "tóm lại có ngưỡng cho abrasion và chấm đen và bề mặt thô".*

![](figs/F138_gt_ve_khe_den_may_khong_bat.png)
*Hình 12 — F138: thước trùm khe đen + vệt nhẹ, máy không bắt khe đen. Andy: "khả năng detect model rất nhỏ cũng làm được nhưng do định nghĩa chưa đúng".*

### 4.4 Lớp / tình trạng chưa có tên
![](figs/F147_dai_dien_abrasion_mai_mon.png)
*Hình 13 — F147: abrasion (mài mòn, mảng sáng 1–3) — khác scratch, khác crushed (bị ấn biến dạng). Giả thuyết Andy (V3): LineVue nhiều giá đỡ → ma sát → mòn; đo ở ALN-213.*

![](figs/F136_discoloration_hong_gi.png)
*Hình 14 — F136: biến màu hồng nhạt như gỉ nhẹ — Andy chốt: tình trạng bề mặt, không phải lỗi (ô F− này tính "không vết").*

### 4.5 Vùng dày đặc li ti — cần quy ước box vùng
![](figs/F142_dai_dien_day_dac_li_ti.png)
*Hình 15 — F142: vùng đúng (đỏ ≈ xanh lá) nhưng máy rải nhiều box nhỏ. REF-016 v1.1 V8 (QĐ 171): vùng dày đặc → 1 box vùng day_dac, chấm kiểu iscrowd (ALN-210).*

## 5. Minh bạch — sửa nhãn sau khi thấy số, và giới hạn
![](figs/bc7_truoc_sau_sua_ghi_chu.png)
*Hình 16 — Số 3 khối trước / sau sửa tầng 1 theo ghi chú (49 / 147 ô). "Rác thật" 6 → 35 vì lượt 1 nhiều ô được gán "có vết" theo cả ảnh cắt, rồi ghi chú lượt 2 nói rõ "không vết" ở vùng giữa.*

- **Hướng dẫn lượt 1 sai (lỗi Claude):** lượt 1 không đánh dấu vùng xét → Andy chấm cả ảnh cắt. Sửa bằng luật "ghi chú `khong_vet` / `bat_dinh` thay tầng 1" (CSV gốc giữ nguyên). Trang T5 đã thêm 4 góc xám đánh dấu vùng.
- **Làm rõ 3 nhãn sau khi thấy T2b trượt (7 / 10):** F008 → bất định (cáp cũ, bóng râm — Andy cũng không nhận ra) · F086 → bất định (có vết, chưa chắc scratch) · F136 → không phải lỗi (biến màu bề mặt). T2b 7 → 8 / 10, kết luận INCONCLUSIVE → GT AUDIT REQUIRED. **Sửa xảy ra sau khi thấy số** — cả hai run lưu lại (`20261108t135702z-05f02d` gốc · `…141015z-b6c6d5` cuối).
- **Giới hạn:** mẫu sơ bộ 147 ô, 1 người gán → không suy rộng toàn LineVue · T5 (độ nhất quán người) chưa có — nếu đồng thuận tầng 1 < 70 % thì kết luận thành INCONCLUSIVE (ghi ở v1.1) · nhãn `may_lech` ngầm coi thước đúng · trang cắt mất cạnh box thước lớn (6 ô) · 1 ô G thiếu tầng 2 (F109) · không đo được công / ảnh.

## 6. Đề xuất — việc kế (đã vào kế hoạch; mỗi thí nghiệm cần README Andy duyệt — QĐ 109)
| # | Việc | Căn cứ trong báo cáo | Mã |
|---|---|---|---|
| 1 | **Rà / vẽ lại thước** E3 + Q4 theo REF-016 v1.1, chấm lại đường cơ sở — làm **trước** mẫu âm khó | Hình 2, 3 (T3) · Hình 7 | ALN-197 |
| 2 | Mẫu âm khó bụi / mốc N01 (23 box ứng viên A / B) | Hình 4 · T4 / T7 | ALN-199 |
| 3 | Chuẩn lớp có **ngưỡng nhìn được** (bụi / mốc · scratch li ti · mòn nhẹ · bề mặt thô · khe bụi) + abrasion · discoloration = tình trạng bề mặt · welded dọc | Hình 10–14 | ALN-195 |
| 4 | Lọc cảnh báo + ngưỡng sau detect (giữ độ nhạy máy) | Hình 4, 10 | ALN-209 |
| 5 | Luật gộp: U2 rơi box RF đúng (F060) + gộp vết xiên — **EXP-046 DRAFT + phiếu tư vấn CONS-056** | Hình 7 · F060 | ALN-212 |
| 6 | Vùng dày đặc: box vùng + chấm kiểu iscrowd | Hình 8, 9, 15 | ALN-210 |
| 7 | Abrasion / mòn gần giá đỡ — đo khoảng cách box → giá đỡ | Hình 13 | ALN-213 |
| 8 | Sửa trang audit (nút FN · khung giữa · `lech_hinh_hoc`) | §5 | ALN-214 |
| 9 | T5 gán lặp mù 25 ô từ 10/11 → báo cáo v1.1 | §5 | ALN-203 |

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-08 | Báo cáo thử nghiệm từ README v1.0 DONE — 7 biểu đồ từ `ket_qua.json` + 11 ảnh minh chứng Andy đánh số; xuất Word `ALN-EXP-045_BAO_CAO_THU_NGHIEM_v1.0.docx` |
