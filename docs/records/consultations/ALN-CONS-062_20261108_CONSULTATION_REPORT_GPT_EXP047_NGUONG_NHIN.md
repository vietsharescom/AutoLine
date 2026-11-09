# ALN-CONS-062 — Tổng hợp tư vấn: GPT rà soát EXP-047 v0.5 (ngưỡng nhìn đen · sáng · scratch nhỏ · nhánh D)
ID: ALN-CONS-062 | Version: v0.2 | Status: APPROVED (QĐ 181 — Andy chọn Q1 · Q2-A · Q3 · Q4-A) | Date: 2026-11-08
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-EXP-047](../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md) v0.5 DRAFT · backlog ALN-215 / ALN-195 · QĐ 173 (ngưỡng theo mắt người + đo mức máy) · QĐ 174 / 175 (Class Card REF-017 v0.2) · QĐ 177 / 180 (REF-016 v1.4) · [ALN-CONS-059](ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) (Q14 · Q20–Q23) · [ALN-CONS-060](ALN-CONS-060_20261108_CONSULTATION_REPORT_GPT_NGUONG_VUNG_DAY_DAC_V8B.md) / [061](ALN-CONS-061_20261108_CONSULTATION_REPORT_GPT_CROSSCHECK_EXP046_V06.md)
Nguồn tư vấn: GPT (Andy tự gửi README EXP-047 v0.5) — nguyên văn ở `ALN-CONS-062/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| GPT phần A — rà EXP-047 | [gpt_exp047_v05_20261108.md](ALN-CONS-062/gpt_exp047_v05_20261108.md) dòng **500–838** · 63 494 byte · `926f1dfcdd536b40886c60736e8c2fba6710d1581417be7d1ef36d5f712a25f3` (dòng 1–498 = CONS-060 / 061, đã lưu) | Andy gửi README EXP-047 v0.5, Andy tự hỏi | 2026-11-08 |
| Andy quyết Q1–Q4 (soạn cùng GPT) | [gpt_luot2_20261108.md](ALN-CONS-062/gpt_luot2_20261108.md) · `864ca70b533c5866e47bc770cc68a61476b1655ec444d35352a2db0565193631` (Andy thay toàn bộ `GPT.md` bằng 46 dòng này) | §4 Q1–Q4 → **QĐ 181** (nhãn "Q1-C / Q3-A" ở dòng 2 lệch nội dung; nội dung = khuyến nghị Claude — làm theo nội dung) | 2026-11-08 |
| GPT phần B — vùng dày đặc (lặp lại) | cùng tệp, dòng **840–953** | GPT tự bổ sung về V8b | 2026-11-08 |

**Andy yêu cầu phân tích theo 5 điểm** (phiên 29): (1) ngưỡng là định nghĩa nhãn theo mắt người, máy chỉ hỗ trợ · (2) dài theo sợi + tương phản có đủ không · (3) crushed nhẹ ↔ long scratch · (4) holdout theo video · (5) **Visual Defect Ontology Experiment**. §2 phân tích từng ý GPT; **§3 trả lời 5 điểm của Andy**.

**Ghi chú độc lập:** Claude không viết ý kiến trước khi đọc GPT. Mọi ý "Claude kiểm" viết sau khi đọc, đối chiếu chữ README v0.5 + REF-016 v1.4 + REF-017 v0.2 + CONS-059.

Ký hiệu: **V0** đúng theo chữ README / hồ sơ đã kiểm · **V1** đúng theo suy luận từ hồ sơ · **V3** hợp lý, chưa kiểm · **MỘT PHẦN** · **SAI** · **NHIỄU**.

## 2. Phân tích từng báo cáo — GPT
### 2.1 Phần A — EXP-047 (dòng 500–838)
| # | Dòng | Ý GPT | Claude kiểm | Xử lý |
|---|---|---|---|---|
| 1 | 503 | Hướng đúng, **chưa nên code `ng.py`**: 4 vấn đề trước code · 3 khoá protocol · thêm test | V1 | nhận — sửa README v0.6 trước code |
| 2 | 509–518 | Điểm tốt: không train · đơn vị sợi · 3 nhóm riêng · không E3 / Q4 chọn · `do_may` thô + cuối · có INCONCLUSIVE | V0 — khớp README §1, §2.2, §2.4 | giữ |
| 3 | 527–548 | **P0-1 Phân vị 5 % / 95 % phụ thuộc tỉ lệ diện tích vết trong box:** vết < 5 % ROI → `tuong_phan_toi` thấp dù vết tối rõ; nguy hiểm nhất khi **box máy rộng hơn vết** | **V1 — đúng toán.** README §2.3 dùng phân vị 5 / 95 % **trong box**. EXP-045 có `gt_rong` 17 ô (box rộng) → ca này có thật trong dữ liệu (V0). Vết li ti là **chính đối tượng** của EXP-047 → lỗi đo này đánh trúng mục tiêu | **nhận P0** |
| 4 | 549–554 | Kiểm bằng ảnh tổng hợp: vết 1 / 2 / 5 / 10 % ROI × đổi padding box → số đo có ổn định không | V1 — rẻ, test thuần | nhận → test (8)(9) |
| 5 | 556 | **3 MAD** để tạo đốm cũng là lựa chọn tay — kiểm độ nhạy, không chỉ quét X / Y | V0 — README ghi "> 3 MAD" không ghi "chọn tay" | nhận — ghi "chọn tay" + báo kết quả ở 2,5 / 3 / 4 MAD |
| 6 | 559–573 | **P0-2 ROI + nền phụ thuộc box:** box rộng / lệch / chứa nhiều dấu / sát biên → 2 box cùng vết cho số khác → X / Y học **cách detector vẽ box** thay vì đặc tính vết; nền vành dính vết khác / bụi → MAD đổi | **V1 — đúng.** Thêm (Claude): ô EXP-045 nhóm A / B / C đến từ **3 phiên bản pipeline khác nhau** (EXP-046 §2, V0) → box của 3 nhóm có kiểu rộng / hẹp khác nhau → nguồn nhiễu hệ thống, không chỉ ngẫu nhiên | **nhận P0** |
| 7 | 575–579 | Quy tắc: ROI nhất quán · nếu dùng box máy thì đo độ nhạy co / giãn · nền loại vùng ngoài cáp + vết đã biết · không đủ nền → `khong_do_duoc` | V1 | nhận |
| 8 | 580 | MAD thô hay ×1,4826? | **V0 — README không nói.** Đổi 1,4826 lần → mọi X / Y đổi theo | nhận — khoá: **MAD thô**, ghi rõ |
| 9 | 583–592 | **P0-3 scratch nhỏ 0 dương** (bảng kiểm kê) | V0 — README §2.1 | — |
| 10 | 595–600 | Bước `trang` chọn mẫu "gần **trung vị hai nhóm**" → 0 dương thì **không có trung vị nhóm dương** → bước không tự chạy được | **V0 — lỗi logic thật trong README §2.4 bước 3.** Claude sót | **nhận P0** |
| 11 | 602–610 | 702 box Andy (RPT-030) có thể là nguồn dương nhưng phải kiểm: qua `leak_guard` · đếm theo video · **có thật là scratch nhỏ theo định nghĩa mới** hay scratch lớn · thiếu → không dùng chọn quanh ranh giới, scratch nhỏ = INCONCLUSIVE hoặc Andy gán thêm dương mù | V1 — nhãn RPT-030 là **tên lớp** Andy gán cho box GPT (gouge → Andy gouge 33 / long scratch 43 — PROJECT_STATUS phiên 26, V0), **không** có thông tin "nhỏ / dưới ngưỡng". Cỡ box GPT thường lớn hơn vết li ti → nghi ngờ GPT đúng | nhận — bước `kiem_ke` đếm thêm theo cỡ (`dai_soi`) |
| 12 | 611 | **Không** biến `nho_duoi_nguong` thành nhóm âm rồi học ngưỡng từ đó — tái tạo định nghĩa cũ | **V1 — đúng và quan trọng.** `nho_duoi_nguong` = Andy ghi "dưới ngưỡng" khi chưa có ngưỡng → âm theo **cảm giác cũ**; dùng làm âm duy nhất thì luật chỉ học lại cảm giác đó | nhận — 14 ô `nho_duoi_nguong` đánh dấu **nguồn âm cũ**, báo riêng; không là âm duy nhất |
| 13 | 614–624 | **P0-4** chọn mẫu quanh ranh giới cho cả phát triển lẫn đánh giá → BA không phản ánh dữ liệu độc lập cách chọn mẫu; tách: mẫu chọn ngưỡng · mẫu đánh giá · mẫu đại diện | V1 — README §2.4 bước 6 đã ghi "20 / 20 không đại diện tỉ lệ thực" nhưng **vẫn tính BA trên chính mẫu đó** | nhận P0 |
| 14 | 626–636 | **Nested theo video:** video giữ lại không được dùng tính trung vị · chọn mẫu bổ sung · chọn X / Y · chọn / chỉnh logistic; chọn mẫu bổ sung **một lần trên toàn dev rồi mới chia fold** = rò | **V0 — rò thật.** README bước 3 chọn mẫu trên toàn dev **bằng trung vị nhãn** rồi bước 4 mới giữ-lại-1-video. Test (5) README chỉ kiểm bước chọn X / Y, không kiểm bước chọn mẫu | **nhận P0** — xem §3 điểm 4 |
| 15 | 638–645 | Báo thêm: sensitivity · specificity · BA · số mẫu phân loại rõ · số `bat_dinh` · coverage; BA trên mẫu không `bat_dinh` dễ đẹp giả | V1 | nhận |
| 16 | 650–670 | **P1-1 nhóm đen / mốc gộp nhiều khái niệm:** chấm đen = dấu hiệu hình ảnh · mốc = tình trạng · bụi = vật bám · deposit = lớp lỗi · `den_chua_dinh_nghia` = chưa xác định → luật học "vùng tối" chứ không học ranh giới lỗi / không lỗi; báo **phân tầng** theo nguồn ghi chú / hình thái; `bat_dinh` không coi là âm | **V1 — đúng, và là gốc của điểm 5 Andy** (§3). Kiểm thêm (Claude): theo Class Card REF-017 v0.2 §3.1, **bụi / mốc / khe bụi = nhóm D (không vẽ)** · **deposit = nhóm A (lớp)** → "dương" của nhánh đen là gì? README không nói. Nếu 8 "dương" là deposit, thì nhánh đen thực chất là **deposit ↔ bụi / mốc** — bài **hình thái** (REF-017 §3.2: lớp bám có mép / khối vs chấm rời chỉ tối), không phải bài ngưỡng tương phản | **nhận P1 → nâng P0** cho nhánh đen: phải định nghĩa "dương" trước |
| 17 | 671–686 | **P1-2** 20 / 20 dồn 2 video ≠ trải nhiều video; báo số video có dương / âm riêng, mẫu / video, bỏ từng video; KTC ít cụm không mạnh; **kiểm N1 có đạt được không trước khi bắt Andy gán** | V1 — README N1 ≥ 5 video chọn tay; sáng mòn hiện 8 video, dương 4 (V0) | nhận — thêm bước kiểm khả thi N1 trước `trang` |
| 18 | 687–704 | **P1-3** `bat_dinh` cần chỉ số riêng: vùng chắc lỗi · chắc không lỗi · vùng chuyển tiếp · tỉ lệ mỗi vùng; luật có thể đẩy ca khó vào `bat_dinh` để BA cao; `bat_dinh` không phải cách xử lý lỗi máy — máy vẫn gắn cờ cảnh báo (QĐ 173) | V1 | nhận — xem Q3 §4 |
| 19 | 707–716 | Cross-check 046 / ALN-197: nhất quán; **REF-016 trích v1.1 / v1.2 cũ** | **V0** — README dòng 3, 10, 12, 60 | nhận P2 → trỏ **REF-016 v1.4** + REF-017 v0.2 |
| 20 | 718 | `do_may` thô + cuối có giá trị, cùng tư duy L_s của 046A | V1 | giữ |
| 21 | 722–726 | **Rò `do_may`:** pilot = RF out-of-fold (EXP-044) · **L01 phải xác minh** model có train trên ảnh đó không · dự đoán trên ảnh đã train ≠ recall độc lập · khoá phiên bản dự đoán / config / seed | **V3 — chưa kiểm.** Claude chưa xác minh nguồn dự đoán RF trên L01 | nhận — bước `kiem_ke` ghi provenance từng nguồn dự đoán; không xác minh được → L01 ra khỏi `do_may` |
| 22 | 727 | Cập nhật REF-016 | = #19 | — |
| 23 | 732–748 | 10 test bổ sung: padding ROI · vết 1–10 % · MAD ≈ 0 · nền nhiễm bẩn · biên cáp · không mẫu dương · nested CV · `bat_dinh` coverage · đảo thứ tự · phơi sáng; giữ test xoay | V1 — đều kiểm được bằng ảnh tổng hợp / hàm thuần | nhận cả 10 |
| 24 | 763–784 | Giữ luật chữ nhật X / Y làm chính (dễ giải thích, dùng được trong Class Card), logistic đối chứng; **luật chữ nhật là giả thuyết**, không phải chân lý: vết dài tương phản thấp / ngắn tương phản cao đều bị loại — chưa chứng minh đúng ý người; logistic dễ overfit, ≥ 0,05 BA phải trong cùng nested CV | V1 | nhận — ghi rõ "luật chữ nhật = giả thuyết" + so trong cùng fold |
| 25 | 786–805 | Giữ 8 điểm · sửa 6 điểm trước code | tóm tắt #3–#21 | — |
| 26 | 807–835 | **3 câu Andy:** Q1 ROI (A chuẩn hoá quanh dấu vết · B box máy + độ nhạy · C đo cả hai) · Q2 scratch nhỏ không dương (A INCONCLUSIVE · B Andy gán thêm · C chỉ mô tả) · Q3 vùng sát ngưỡng (A vùng chuyển tiếp = `bat_dinh` + coverage · B ép 2 lớp · C chỉ người quyết `bat_dinh`) | xem §4 | §4 |
| 27 | 538–543 | Chèn ảnh minh hoạ thống kê ("không phải ảnh LineVue") | **NHIỄU** | bỏ |
| 28 | — | **GPT không nhắc nhánh D** (crushed nhẹ ↔ long scratch) | **Claude phát hiện:** README §1 có nhánh D nhưng **§2.4 không có bước, không tiêu chí, không test** cho nhánh D (V0) — nhánh D hiện **không chạy được** | xem §3 điểm 3 |
| 29 | — | **GPT không nhắc dải biên 0,5 sợi** | **Claude phát hiện:** README §2.3 còn "dải biên (≤ 0,5 sợi — chọn tay)" + "nền vành cùng phía biên khi đốm trong dải biên 0,5 sợi" → **trái REF-017 v0.2 §1.6 / REF-016 v1.3 §3.4** (QĐ 175 / 177: 0,5 sợi không dùng làm dải biên; khoảng cách biên = số liên tục) (V0) | sửa: `khoang_cach_bien` liên tục; nền cùng phía biên khi vành chạm mép mask (không dùng mốc 0,5) |

### 2.2 Phần B — vùng dày đặc (dòng 840–953)
GPT nhắc lại 3 câu hỏi tách (lỗi · tách instance · gom vùng), bảng V8b, ranh giới region, K ≠ ngưỡng lỗi, chấm vùng tách khỏi instance, Q1–Q3 Andy đã chọn. **Đối chiếu REF-016 v1.4 (V0): mọi ý đã có** — V8 (a)(b)(c) · V8b (1)–(11) · §3.4 [v1.3] / [v1.4]. Hai ý cũ đã xử lý: công thức phủ 1 box (dòng 926–929) → v1.3 dùng **hợp** box máy (CONS-060 M5) · "Human time/image" → QĐ 119 giờ người Kinectrics đo. **Không có gì mới → không sửa REF-016.**

## 3. So sánh các báo cáo — và trả lời 5 điểm Andy nêu
Một nguồn (GPT). So với tư vấn trước (CONS-059 Q14 / Q20–Q23): nhất quán; lần này GPT đi sâu vào **cách đo** (phân vị, vùng đo, MAD) và **rò khi chọn mẫu** — các điểm vòng trước chưa thấy. GPT không thấy nhánh D và dải biên 0,5 sợi (Claude bổ sung #28 / #29).
### Điểm 1 — Ngưỡng là định nghĩa nhãn theo mắt người, máy chỉ hỗ trợ
**Kết luận: README v0.5 đúng nguyên tắc ở §1 nhưng §2 viết lệch ở 3 chỗ.**
- **Đúng:** §1 trích QĐ 173; `do_may` chỉ mô tả, "không đổi định nghĩa X, Y" (V0); không dùng E3 / Q4.
- **Lệch 1 — câu luật:** "luật chính **`lỗi ⇔ dai_soi ≥ X và tuong_phan ≥ Y`**" đọc như **máy định nghĩa lỗi**. Phải viết: X / Y là **mô tả bằng số ngưỡng người** (người đã gán lỗi / không lỗi; số chỉ tóm lại người vạch ở đâu) — dùng cho (a) ảnh mẫu Class Card hai bên ranh giới, (b) **cờ cảnh báo** cho box máy (QĐ 173: dưới ngưỡng gắn cờ, không xoá). **Không** dùng X / Y để tự xoá box hay tự đổi nhãn.
- **Lệch 2 — `nho_duoi_nguong` làm âm (GPT #12):** dùng nhãn "dưới ngưỡng" cũ làm âm duy nhất thì luật học lại cảm giác cũ chứ không phải định nghĩa mới của người. Ngưỡng người phải đến từ **lượt gán mới theo Class Card REF-017 v0.2**.
- **Lệch 3 — vùng chuyển tiếp (GPT P1-3, Q3):** nếu luật số tự tạo `bat_dinh`, máy đang định nghĩa nhãn. Theo QĐ 173: `bat_dinh` là **nhãn người**; luật số chỉ tạo **cờ "sát ngưỡng — người xem"** (xem Q3 §4).

### Điểm 2 — Dài theo sợi + tương phản có đủ không?
**Kết luận: đủ để thử cho abrasion nhẹ và scratch nhỏ ở mức có / không; chưa chắc đủ cho nhánh đen; không đủ cho nhánh D. Và hiện cách đo 2 số này chưa ổn định (P0-1 / P0-2).**
| Nhánh | 2 số (dài · tương phản) | Thiếu gì | Căn cứ |
|---|---|---|---|
| Scratch nhỏ (có / không) | hợp lý: scratch là vạch mảnh có hướng, dài hơn rộng | **hướng so sợi** + **liên tục** để tách scratch đứt quãng với chuỗi chấm bụi; **cặp mép sáng–tối** để tách rãnh với khe tối | REF-017 §3.2 · REF-016 §3.2b · GPT Q14 (CONS-059) · Grok Q14 |
| Abrasion nhẹ (có / không) | **tương phản sáng** chính; "dài" kém phù hợp — abrasion là **mảng** | **diện tích theo sợi²** / tỉ lệ diện tích thay chiều dài; **độ sắc mép** thấp (lan) tách với phản xạ / mép sáng sợi | REF-017 §3.2 (abrasion = mảng sáng, ít cạnh sắc) · F139 mép sáng = N02 |
| Chấm đen / mốc | **không đủ, và có thể sai đề bài** (GPT P1-1): bụi, mốc, deposit, khe bụi **đều tối** → tương phản không tách | **hình thái**: có mép sáng / khối (deposit) vs chỉ tối, tròn / méo (bụi) · vị trí so khe sợi | REF-017 §3.2 (deposit vs bụi) · REF-016 §3.2 N01 "chỉ tối, không mép sáng" |
| Nhánh D crushed ↔ scratch | **không dùng 2 số này** — bài phân lớp hình học | bề rộng sợi cục bộ theo lát cắt · lệch mép sợi · rãnh giữa sợi | README §1 · GPT Q21 (CONS-059 §2.6 #5) |
**Cách trả lời câu "có đủ không" bằng số (đề xuất khoá trước):** mỗi nhánh so BA nested của (i) luật 2 số với (ii) logistic thêm **số đo mô tả đúng loại** (scratch: + hướng + liên tục · abrasion: + diện tích + sắc mép · đen: + sắc mép + có mép sáng) — **(ii) hơn (i) ≥ 0,05 BA** ⇒ ghi "2 số không đủ cho loại này" → Class Card mô tả bằng ảnh + đặc trưng thêm. README v0.5 đã có số đo mô tả nhưng **không** có phép so này (chỉ "nếu tách rõ hơn → v0.2"). **Điều kiện trước:** P0-1 / P0-2 phải qua test, không thì "không đủ" có thể do **đo sai** chứ không do đặc trưng.

### Điểm 3 — Crushed nhẹ ↔ long scratch
**Kết luận: nhánh D có trong §1 nhưng chưa có kế hoạch chạy — phải viết đủ ở v0.6. GPT không xét nhánh này.**
- **Dữ liệu (V0, `runs/ALN-176/ket_qua.json`):** dev = pilot (giữ 12 · đổi 21) + L01 (giữ 6 · đổi 27) = **18 crushed / 48 long scratch**; E3 2 / 24 **không dùng** (gold). Đơn vị = box người (thước sau ALN-176, QĐ 138).
- **Đề xuất bước `nhanh_d`:** với mỗi box: trục sợi θ (`goc_soi`) → lát cắt vuông góc trục sợi mỗi 0,25 sợi dọc box → bề rộng sợi từng lát (`do_soi`) → **biến thiên bề rộng cục bộ** so 2 đoạn lân cận ngoài box (chuẩn hoá theo sợi) · **lệch mép sợi** (độ lệch vị trí mép so đường thẳng) · **độ rõ rãnh giữa sợi** (tương phản rãnh trong box ÷ ngoài box) · tương phản sáng–tối 2 bên. Báo: phân bố từng đặc trưng crushed vs scratch · AUC từng đặc trưng + KTC bootstrap theo video · ca chồng lấn nhiều nhất → **ảnh mẫu Class Card** crushed / long scratch + ca dễ nhầm.
- **Tiêu chí (mô tả, không chốt luật — 18 crushed chỉ đủ thăm dò):** đặc trưng nào AUC cận dưới KTC > 0,5 → ghi "có tín hiệu" · không đặc trưng nào → "2D không tách được, giữ luật người: crushed chỉ khi thấy sợi biến dạng (REF-017)".
- **Rủi ro:** 18 crushed từ ít video → bootstrap theo video yếu; box người đã sửa theo QĐ 138 → crushed còn lại có thể là ca rõ nhất, không đại diện "crushed nhẹ". Test: lát cắt trên ảnh tổng hợp sợi thẳng (biến thiên ≈ 0) và sợi ép (biến thiên > 0).

### Điểm 4 — Holdout theo video
**Kết luận: README v0.5 có giữ-lại-1-video cho bước chọn X / Y nhưng rò ở bước chọn mẫu bổ sung (GPT P0-4, V0). Phải làm nested toàn bộ.**
- **Rò hiện tại:** bước 3 `trang` chọn mẫu "gần trung vị hai nhóm" **trên toàn dev bằng nhãn** → video sau này bị giữ lại đã góp vào việc chọn mẫu.
- **Sửa đề xuất (Claude):** chọn mẫu bổ sung **không dùng nhãn**: lấy box máy / GPT trên ảnh dev, chia lưới phân vị (`dai_soi` × `tuong_phan`) **phủ đủ dải**, rút đều theo video (seed 0) — không nhìn nhãn nên không rò, và có cả mẫu xa ranh giới (gần đại diện hơn). Sau đó mọi bước **có nhìn nhãn** (chuẩn hoá nếu có · chọn X / Y · chọn logistic · chọn vùng chuyển tiếp) chạy **trong từng fold**; video giữ lại chỉ chấm cuối fold.
- **Đơn vị video:** pilot + L01 + kho có thể chung video → gom theo `video_id` khoá ở `projects/autoline/split/linevue/` (QĐ 153), `old_video_N` = `old_old_video_N`.
- **Báo theo video (GPT P1-2):** số video có dương / có âm · mẫu / video · BA khi bỏ từng video · KTC ít cụm ghi "yếu".
- **Kiểm khả thi trước khi Andy gán:** nếu số video có dương < 5 sau kiểm kê + nguồn 702 box → báo trước, Andy quyết có gán thêm không.
- **Q4 = holdout cuối, đọc 1 lần** (giữ như v0.5).

### Điểm 5 — Visual Defect Ontology Experiment
**Claude hiểu (cần Andy xác nhận):** tách 2 tầng mà EXP-047 v0.5 đang trộn:
- **Tầng 1 — dấu hiệu nhìn thấy** (visual primitive, máy đo được): chấm tối rời · vệt tối có hướng · mảng sáng · vệt sáng mảnh · cặp sáng–tối · biến dạng mép sợi · lớp bám có mép · rỗ / nhám nền …
- **Tầng 2 — nghĩa nhãn** (người quyết, Class Card REF-017): lớp lỗi A (scratch · abrasion · crushed · deposit · welded …) · lỗi có ngưỡng B · tình trạng bề mặt C · không vẽ D · `bat_dinh`.
- **Thí nghiệm** = đo **ánh xạ** tầng 1 → tầng 2: mỗi dấu hiệu rơi vào nhóm nghĩa nào bao nhiêu % (theo video), dấu hiệu nào **một nghĩa** (dùng được làm luật / cờ) và dấu hiệu nào **nhiều nghĩa** (vd "chấm tối" → bụi D hoặc deposit A → bắt buộc người xem / thêm đặc trưng). Đây chính là gốc vấn đề GPT P1-1 (chấm đen = dấu hiệu · mốc = tình trạng · bụi = vật bám · deposit = lớp).
- **Lợi ích:** (a) trả lời thẳng điểm 2 ("2 số có đủ không" = dấu hiệu đo được có ánh xạ một nghĩa không) · (b) cho ALN-195 (chuẩn lớp v1) bảng định nghĩa đo được · (c) cho ALN-209 (cảnh báo) biết dấu hiệu nào được tự gắn cờ · (d) đúng chủ trương QĐ 107 — giúp người gán nhanh bằng cách máy chỉ ra dấu hiệu, người chốt nghĩa.
- **Cách đặt (Andy chọn — câu Q4 §4):** (A) **đổi khung EXP-047 v0.6** thành Visual Defect Ontology: 3 nhánh ngưỡng + nhánh D thành các "ô ánh xạ" của cùng 1 bảng, số đo tầng 1 dùng chung (khuyến nghị — 1 bộ số đo, 1 lượt gán, không 2 thí nghiệm đo trùng) · (B) EXP mới riêng (EXP-048), EXP-047 giữ hẹp 3 ngưỡng.
- **Nguồn:** chữ "Visual Defect Ontology Experiment" là **lời Andy** (phiên 29), không có trong GPT hay hồ sơ trước (grep "ontology": chỉ ontology lớp v1.5 LVL / QĐ 9, khác nghĩa). Ý gần nhất đã có: CONS-026 §4.8 "Ontology Engine" (phiên 8, chưa kết luận).

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
**Phương án:** viết **EXP-047 v0.6 DRAFT** (chưa code) với: P0-1 / P0-2 (ROI + đo ổn định, test padding / vết nhỏ / MAD thô) · P0-3 (định nghĩa dương từng nhánh; scratch nhỏ không có trung vị dương → không chọn quanh ranh giới) · P0-4 + điểm 4 (chọn mẫu không dùng nhãn + nested theo video toàn bộ) · P1 (phân tầng nhánh đen, coverage / `bat_dinh`, báo theo video, provenance `do_may`) · điểm 2 (phép so 2 số vs + đặc trưng mô tả, khoá trước) · điểm 3 (bước `nhanh_d` đủ) · `khoang_cach_bien` liên tục (bỏ dải 0,5 sợi) · REF-016 v1.4 / REF-017 v0.2 · 10 test GPT + test nhánh D. **Khung theo Q4 dưới.**

**Andy cần quyết (4 câu — 3 câu GPT + 1 câu điểm 5):**
- **Q1 — ROI đo:** Claude khuyến nghị **A cụ thể hoá**: ROI = cửa sổ cố định **theo bề rộng sợi** (vd 1 × 2 sợi, chọn tay) đặt tại **tâm đốm lớn nhất** tìm trong box (box chỉ để tìm, không làm vùng đo); nền = vành ngoài cửa sổ đó ∩ mask, loại vùng ngoài cáp; **cộng** test độ nhạy padding (ý B) để chứng minh ổn định. (C đo cả hai = gấp đôi việc, không cần nếu test padding qua.)
- **Q2 — scratch nhỏ không có dương hợp lệ sau kiểm 702 box:** **A INCONCLUSIVE**, không đặt ngưỡng scratch v0; dương sẽ đến tự nhiên từ **thước pilot vẽ lại theo Class Card** (ALN-197) → chạy lại nhánh này sau, không bắt Andy gán riêng.
- **Q3 — vùng sát ngưỡng:** Claude khuyến nghị **C + cờ**: `bat_dinh` **chỉ do người** gán (QĐ 173 — ngưỡng là nhãn người); luật số chỉ tạo **cờ "sát ngưỡng — người xem"** cho box máy, báo coverage (tỉ lệ ô rõ / sát ngưỡng) như GPT A. Khác A ở chỗ: luật **không** đặt nhãn `bat_dinh`.
- **Q4 — Visual Defect Ontology:** Claude hiểu đúng ý Andy ở §3 điểm 5 chưa? Nếu đúng: **A** đổi khung EXP-047 v0.6 thành Visual Defect Ontology (khuyến nghị) hay **B** EXP-048 riêng?

**Cần thử nghiệm:** có — chính EXP-047 v0.6; 0 USD, không GPU. Giờ Andy: chỉ lượt gán bổ sung (ước sau bước kiểm khả thi, ghi V3).

## 5. Không nhận — vì sao
- **Ảnh minh hoạ thống kê** (dòng 538–543): không phải dữ liệu.
- **Phần B vùng dày đặc** (dòng 840–953): đã có hết trong REF-016 v1.4; công thức phủ 1 box đã thay bằng hợp box (v1.3).
- **Q3-A nguyên văn GPT (luật số tạo `bat_dinh`)**: trái QĐ 173 — nhãn do người; nhận phần coverage, đổi thành cờ.

## 6. Việc tiếp theo
- ~~Andy trả lời Q1–Q4~~ → **QĐ 181** → Claude đã viết **[EXP-047 v0.6 DRAFT — Visual Defect Ontology](../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md)** → **cross-check v0.6** (QĐ 181: chưa code tới khi cross-check) → Andy duyệt (QĐ 109) → test đỏ → code `ng.py`.
- ALN-197 vẽ lại pilot **không chờ** EXP-047 (QĐ 174); khi vẽ, thước mới sẽ là nguồn dương scratch nhỏ (Q2).
- Lần gửi GPT sau cho EXP-047 v0.6: kèm REF-017 v0.2 (định nghĩa nhóm A–D) — GPT lần này không có Class Card nên không thấy "dương nhánh đen = deposit?".

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 APPROVED | 2026-11-08 | **QĐ 181** — Andy chọn Q1 (cửa sổ cố định, Claude) · Q2-A · Q3 (`bat_dinh` chỉ người) · Q4-A; lưu nguyên văn `gpt_luot2_20261108.md` · EXP-047 v0.6 DRAFT viết xong |
| v0.1 | 2026-11-08 | Tạo (phiên 29, Andy "phân tích đánh giá chi tiết tư vấn từ GPT từ dòng 500 … 5 lưu ý"): nguyên văn · 29 mục phần A (gồm 2 điểm Claude tự tìm: nhánh D không có bước · dải biên 0,5 sợi trái REF-017 / REF-016) · phần B không có gì mới · trả lời 5 điểm Andy · 4 câu Andy |
