# Ghi chú cho Andy — 2026-10-29 (Claude chép Tin #127, #128, #129, #130 theo yêu cầu Andy, để nghiên cứu sau)

Nguồn số liệu: EXP-000 v1.0 · EXP-010 v1.2 (lượt chính thức, V0). Tư vấn: ALN-CONS-002…005.
Ghi chú tạm trong `Andy_Note`, không phải hồ sơ chính thức. Hồ sơ chính thức: PROJECT_STATUS (hàng đợi #70–#71, CT-016…019), ALN-RPT-005, ALN-CONS-005.

---

## 1. Phản biện khoa học của Claude: ý nào không làm / làm khác, thí nghiệm nào cần (Tin #127)

Không phải đề xuất nào của PILOT / GPT cũng phải làm. Đánh giá từng ý có đáng tốn công không:

| Ý (ai nói) | Phản biện | Quyết định đề xuất |
|---|---|---|
| F2 chỉ phủ 38,5 % box → đo thêm phủ theo cỡ box, box mép, box nhỏ, đa dạng vị trí (GPT P1-5…7) | Chỉ số đại diện, không trả lời câu hỏi thật. Câu hỏi thật là "train trên F2 có kém train trên F0 không", chỉ trả lời được bằng **train 2 model rồi so recall cùng fold**. Box bị bỏ gần trùng box được giữ (S4: SSIM căn chỉnh 0,66 trong cùng lượt). Thêm 5 thống kê phủ cũng không đổi quyết định nào | Không làm. Nếu cần thì so F0 với F2 bằng train (GPU) sau khi có pipeline train → **CT-016** |
| Thu gọn khung Hydro để train (GPT; PILOT: "F2 baseline") | Sai mục đích. Thu gọn khung trong AutoLine là để **giảm công người vẽ**. Hydro đã có nhãn chuyên gia, không ai phải vẽ thêm. 4.798 ảnh là nhỏ, train hết được; xử lý trùng bằng **cân trọng số theo nhóm** khi train và chấm theo nhóm | **EXP-001 chuyển sang LineVue** (giảm số khung Andy vẽ, phủ 100 % clip anomaly). Hydro train đủ khung |
| Hai kiểm tra rò riêng `group_id` và khung dùng chung (GPT P0) | Kiểm `group_id` đúng theo cách xây: nhóm là một khoá duy nhất, cụm là hợp các nhóm, nên không thể cắt đôi nhóm. Đã chứng minh 9 / 9 | Giữ 1 dòng assert trong FID-001. Không làm thí nghiệm |
| Train 2 cáp, kiểm cáp còn lại (GPT P2) | R4: không cáp nào đủ ≥ 10 nhóm mọi lớp, nên số theo lớp vô nghĩa. Chỉ có ý nghĩa ở mức tổng, khi đã có model | Hoãn tới khi có model; chỉ báo số → **CT-017** |
| Vùng đệm ±15 khung (Andy đã duyệt; GPT "đồng ý có điều kiện") | Lý do yếu: chuyên gia vẽ liên tục (S3+: 6 / 494 có khung trống), luật chung khung đã chặn khung thấy vết eval. Vùng đệm chỉ chặn nền cáp lân cận, tốn 200–250 box train / fold | Giữ vì Andy đã duyệt và làm phép chấm thận trọng hơn; xem lại nếu lớp hiếm hụt box train → **CT-018** |
| SSIM căn chỉnh, ORB, vị trí trong dải cáp (GPT S4) | Chỉ xác nhận điều dHash đã cho thấy; không đổi quyết định | Đã làm ở EXP-010 v0.3, không mở rộng |

**Ý đúng, không cần thí nghiệm, chỉ ghi vào tài liệu:**
- Phân biệt chia theo nhóm và chia theo cụm; 114 / 193 không phải số mẫu độc lập → FID-000 / FID-001.
- Báo tổng + theo cáp + theo video; KTC cấp nhóm → FID-000.
- LineVue 3 trạng thái nhãn (confirmed clean · good flag · unknown); thư mục good không phải nhãn âm → một trường dữ liệu trong FID-002.

**Thí nghiệm thật sự cần:**
| Câu hỏi khoa học còn mở | Vì sao quan trọng | Thử nghiệm | Khi nào |
|---|---|---|---|
| Model học từ Hydro có dùng được trên LineVue không? | rủi ro lớn nhất dự án (LVL cũ: 125 / 137 box ngoài cáp); mọi thứ khác phụ thuộc câu này | **EXP-004 lát mỏng**: zero-shot · baseline A · model chỉ train Hydro, trên 30–50 ảnh gold LineVue | khi có gold → **FID-002 là đường găng** |
| Andy phải vẽ bao nhiêu ảnh LineVue | quyết định giờ công | EXP-001 phần LineVue (giữ 100 % clip anomaly) | trước khi vẽ nhiều |
| Có tìm được khung trùng nội dung trên LineVue không | bước tiền xử lý cho khách mới | EXP-011 (đã duyệt, CPU, rẻ) | song song, **không chặn FID-002**; 2 video holdout `ni_09` + `ni_14` = 420 ảnh, Andy có thể vẽ hết nếu EXP-011 chưa xong |

Không cần thêm thí nghiệm nào cho split Hydro: viết FID-001 (code) ngay sau FID-000 v0.2.

Thứ tự sửa theo phản biện:
```
FID-000 v0.2 → FID-001 (code split Hydro)       ─┐
FID-002 chọn video holdout + Andy vẽ (đường găng) ├─► EXP-004: Hydro → LineVue có chạy không?
EXP-011 (song song, không chặn)                  ─┘
EXP-001 chỉ cho LineVue (giảm công vẽ) · F0 so F2 Hydro: hoãn (CT-016)
```

Câu hỏi cho Andy (Tin #127):
1. Đồng ý bỏ thu gọn khung cho Hydro train và chuyển EXP-001 sang LineVue?
2. Giữ vùng đệm ±15 hay bỏ?
3. Cho FID-002 đi song song, không chờ EXP-011?

---

## 2. E2 · Thước đo + gold (đường găng): đã làm tới đâu + việc phát sinh (Tin #128)

**2 / 9 cổng đạt.**
| # | Cổng | Trạng thái | Còn thiếu |
|---|---|---|---|
| 1 | EXP-000 EDA-0 | ✅ DONE (ĐẠT) | — |
| 2 | EXP-010 EDA theo nhóm vết | ✅ DONE v1.2 (ĐẠT, kiểm rò 9 / 9) | — |
| 3 | FID-000 thước đo | 🟡 v0.1 DRAFT | lên v0.2 (chấm theo nhóm / (nhóm, lớp) · Coverage Recall · báo tổng + theo cáp + theo video · KTC cấp nhóm) + 6 câu Andy chốt |
| 4 | FID-001 chia gold Hydro | ⬜ chưa viết | đủ dữ liệu để viết ngay: 114 cụm · 5-fold · ±15 · 2 kiểm rò |
| 5 | Tệp khoá holdout Hydro | ⬜ | ra từ FID-001 (câu B2) |
| 6 | EXP-001 thu gọn khung | ⬜ chưa viết README | đề xuất đổi phạm vi (câu B1) |
| 7 | FID-002 bộ kiểm LineVue | ⬜ | chọn video holdout, Andy vẽ |
| 8 | Tệp khoá bộ kiểm LineVue | ⬜ | ra từ FID-002 |
| 9 | Mốc giờ vẽ tay (lượt 1 vẽ mù) | ⬜ | ra từ lúc Andy vẽ FID-002 |

Ngoài cổng E2: EXP-011 (LineVue khung trùng) đã duyệt, chưa chạy · commit đang chờ (bị chặn; Andy tự chạy hoặc cho phép).

**A. Đã ghi "làm sau" (không cần duyệt — VIỆC MỞ trong PROJECT_STATUS):**
| Mã | Việc | Khi nào làm |
|---|---|---|
| CT-016 | So F0 với F2 bằng train trên Hydro (các chỉ số phủ box bổ sung: không làm) | khi có pipeline train và thời gian train là vấn đề |
| CT-017 | Giữ 1 cáp làm test, mức tổng | sau model đầu tiên; chỉ báo số |
| CT-018 | Xem lại vùng đệm ±15 khung | sau FID-001, nếu bent / welded hụt box train |
| CT-019 | Tập LineVue "sạch đã xác nhận" để đo báo nhầm | gắn vào FID-002, đo ở EXP-004 |

**B. Cần Andy đồng ý để đưa vào kế hoạch ngay:**
| # | Việc phát sinh | Claude đề xuất | Ảnh hưởng nếu đồng ý |
|---|---|---|---|
| B1 | Đổi phạm vi EXP-001: chỉ thu gọn khung LineVue để giảm công Andy vẽ (giữ 100 % clip anomaly); Hydro train đủ khung, cân theo nhóm | Đồng ý (Hydro đã có nhãn, không ai phải vẽ thêm) | sửa tiêu chí cổng 6 trong `pipeline_map.yaml` |
| B2 | Holdout Hydro (cổng 5): QĐ 15 yêu cầu "holdout khoá trước + k-fold", nhưng EXP-010 R3 cho thấy holdout 20 % chỉ còn 3–7 nhóm / lớp | Giữ holdout (khoá trước, chấm 1 lần cuối, chỉ báo số tổng) + 5-fold phát triển. Phương án khác: bỏ holdout, chỉ 5-fold | QĐ của Andy (QĐ 15) — Andy chọn |
| B3 | FID-002 đi song song, không chờ EXP-011 | Đồng ý (FID-002 là đường găng tới EXP-004) | đổi `can_truoc` của FID-002 |
| B4 | Thêm nhánh "model chỉ train Hydro" vào EXP-004 (CONS-003, còn treo) | Đồng ý; checkpoint: train ngắn sau FID-005 / 006, hoặc nhập checkpoint Hydro LVL (cần Andy cho phép) | thêm vào tiêu chí cổng EXP-004 (E5) |

---

## 3. FID-000 chấm trên bộ nào, tập nào (Tin #129)

FID-000 là **MỘT cây thước** (một bộ luật chấm). Không có "thước Hydro" hay "thước LineVue". Cái khác nhau là **tập đem ra chấm** (như một barem dùng cho nhiều đề thi): mỗi tập ra một bảng điểm riêng, không cộng lẫn (Tin #139; cách tính con số cổng chờ tư vấn CONS-006).
-------------------

MỘT THƯỚC (FID-000) = một bộ luật
            ─ đếm theo nhóm vết · ghép 1–1 IoU 0,5 · recall nhóm / Coverage / precision
            ─ KTC theo nhóm · ngưỡng 0,50 / 0,50 / 0,30 · 3 trạng thái
                         │  (luật này không đổi, dù chấm tập nào)
        ┌────────────────┼────────────────────┐
   Đề thi 1           Đề thi 2             Đề thi 3 (cuối dự án)
   Hydro phần chấm    Gold LineVue         Holdout Hydro
   5-fold             (Andy vẽ)            (chấm 1 lần)
   → bảng điểm 1      → bảng điểm 2        → bảng điểm 3




-----------------

```
HYDRO (ALN-DS-002 — nhãn chuyên gia, có sẵn)            LINEVUE (ALN-DS-003 — chưa có nhãn)
193 nhóm → 114 cụm (FID-001)                            chia theo VIDEO (FID-002)
├─ HOLDOUT ~20 % cụm — khoá trước, KHÔNG train,         ├─ GOLD LineVue = video holdout, Andy vẽ theo chuẩn Hydro
│   chấm 1 lần lúc bàn giao, chỉ báo số tổng (B2)       │   KHÔNG BAO GIỜ train → CỔNG "Good enough?" cho khách
└─ PHẦN PHÁT TRIỂN ~80 % → 5-fold theo cụm              └─ (sau, Stage 1) phần TRAIN LineVue = video khác,
    mỗi fold:  train (4 / 5) ─┬─ validation (cắt từ         Andy sửa nháp → chỉ train khi QĐ 4 / SRS-DATA-013 cho
                              │   phần train, theo cụm):     phép, không phải gold
                              │   chọn cấu hình / ngưỡng
                              └─ phần chấm (1 / 5): quyết
                                  giữ / bỏ (QĐ 15)
```

| Tập | Bộ | Dùng để | Có train không | Ai làm nhãn |
|---|---|---|---|---|
| Validation | Hydro (cắt từ phần train mỗi fold, theo cụm) | chọn cấu hình, checkpoint, ngưỡng | không, trong fold đó | chuyên gia Hydro |
| Phần chấm k-fold | Hydro | đo phát triển, quyết giữ / bỏ (QĐ 15); mỗi nhóm chấm đúng 1 lần | có, ở các fold khác | chuyên gia Hydro |
| Holdout Hydro | Hydro | chấm một lần cuối dự án (CS-009), có sổ đếm lượt đọc | không bao giờ | chuyên gia Hydro |
| **Gold LineVue** | LineVue | **cổng "Good enough?" thật cho khách** (QĐ 5) | không bao giờ | Andy vẽ mới (FID-002) |

- Hôm nay FID-000 chỉ chấm được trên Hydro, vì LineVue chưa có nhãn.
- Cổng quyết định cho khách phải là gold LineVue; Hydro chỉ là thước phát triển.
- **Chỗ hở trong FID-000 v0.1:** §3.6 không nói chấm trên bộ nào. v0.2 sẽ ghi rõ:
  1. bảng bộ × tập;
  2. cổng Good enough = gold LineVue;
  3. cách cắt validation theo cụm;
  4. LineVue chỉ chấm khi có gold;
  5. báo riêng từng bộ, tổng + theo cáp / video.

---

## 4. Kết quả thí nghiệm giúp gì cho FID-000 (Tin #130)

EXP-000 / EXP-010 không đo model. Chúng khoá được các luật của cây thước bằng số thật:

| Luật FID-000 | Nếu không có thí nghiệm | Thí nghiệm cho biết (V0) | Thước chốt thành |
|---|---|---|---|
| Đơn vị đếm (§3.2) | đếm ảnh (4.798) hoặc box (3.864) | 193 nhóm; trung vị 15 box / nhóm, max 116; lượt 03 có gần gấp đôi box (S2, S7+) | chấm theo nhóm và (nhóm, lớp); box chỉ là số phụ |
| "Vết được tìm thấy" + Coverage | ≥ 1 box trúng | 130 / 193 nhóm có 3 lượt; khoảng 5 khung / lượt; 34 cặp chỉ rõ ở 1 lượt (S3, S6) | Recall nhóm + Coverage Recall theo từng lượt; box mép / rất nhỏ báo riêng |
| Chấm theo lớp (§3.7) | 7 lớp như nhau | bent 15 · welded 17 · long scratch 24 · crushed 29; welded đi kèm lớp khác ở 15 / 17 nhóm (S1, S5) | lớp < 30 nhóm không làm cổng; đếm theo (nhóm, lớp); welded không độc lập |
| KTC (§3.8) | bootstrap theo ảnh / box (hẹp giả) | ảnh liền nhau gần trùng (S4); nhóm có chung khung (511 khung) | bootstrap theo nhóm / cụm; KTC dự kiến 5-fold gộp ± 0,10 (spaced) tới ± 0,21 (bent) |
| Tập chấm (§3.9) | holdout 20 % "như thường lệ" | holdout 20 % chỉ còn 3–7 nhóm / lớp → R3 (S7) | phát triển = 5-fold theo cụm; holdout chỉ báo số tổng; cổng khách = gold LineVue |
| Khối báo cáo bắt buộc | một số tổng | cáp 2 mờ hơn ~10–20×; LineVue: độ nét giữa video chênh ~16× (S7+, EXP-000 T7) | báo tổng + theo cáp (Hydro) / theo video (LineVue) |
| Chống rò khi chấm | tin vào cách chia | 0 nhóm, 0 khung ở cả hai phía, 9 / 9 PASS (v1.2) | thước từ chối chấm nếu giao nhau theo nhóm / khung (test canary) |
| IoU 0,5 hay ghép tâm (câu hỏi 6) | — | cạnh ngắn box Hydro trung vị 56–130 px, 3 box < 16 px (EXP-000); long scratch mảnh chéo, mask phủ ~15 % box (Tin #97) | IoU 0,5 số chính; ghép tâm báo kèm bắt buộc, nhất là long scratch / spaced |
| LineVue đếm theo gì | theo cụm @30 (v0.1) | 72 / 94 khoảng giữa cụm không có ảnh good → cụm không phải vết (L3) | LineVue chỉ chấm khi có gold FID-002 với mã vết xuyên khung; bỏ ý "KTC theo cụm" của v0.1 |

**Không phục vụ FID-000:** S8 F0 / F1 / F2 và S4 → EXP-001 · L1 / L3 LineVue → FID-002 / EXP-011 · độ nhạy vùng đệm → FID-001.

**Còn chờ Andy chốt:** cổng Good enough đặt trên bộ nào (đề xuất: gold LineVue) · câu hỏi 6 (IoU 0,5 hay ghép tâm) · B1–B4 (§2).

---

## 5. GPT trả lời phiếu CONS-006 "một thước đo" — tập trung vào đâu, ai xây thước (Tin #141)

Tổng hợp chính thức: ALN-CONS-007 (nguyên văn GPT ở `ALN-CONS-007/goc/`).

### 5.1 Thước đo do ai xây dựng?
Không phải Hydro, cũng không phải một mình Andy. Có ba thứ khác nhau:
| Thứ | Là gì | Ai làm |
|---|---|---|
| **Thước đo** (FID-000) | bộ luật chấm: đếm gì, ghép thế nào, chỉ số nào, ngưỡng bao nhiêu, quyết YES / NO ra sao | **AutoLine**: Claude soạn, **Andy duyệt** (Andy quyết cuối) |
| **Chuẩn lớp** | 7 lớp lỗi và định nghĩa từng lớp | **Hydro-Québec** (chuẩn chuyên gia, QĐ 2 / 18) |
| **Đáp án** (gold) | box đúng để so với model | Hydro: chuyên gia Hydro vẽ sẵn · LineVue: Andy vẽ theo chuẩn Hydro |

Hydro cho chuẩn lớp và đáp án bộ Hydro. **Thước là của AutoLine**, do Andy duyệt.

### 5.2 GPT tập trung vào đâu, vì sao
- **Trọng tâm: tách "thước" với "cổng".** GPT đồng ý với Andy là chỉ một thước, nhưng một thước = **một bộ luật bất biến**, không phải **một con số gộp**. GPT tách 4 tầng: chỉ số · tập chấm · luật nghiệm thu · báo cáo.
- **Vì sao không gộp:** model recall 0,90 trên Hydro (190 nhóm) và 0,20 trên LineVue (30 vết) → gộp ra **0,805**, trông rất tốt dù hỏng trên dữ liệu khách. Đúng rủi ro mà số 125 / 137 box ngoài cáp của dự án cũ đã cảnh báo.
- **Cổng:** **A ngay bây giờ** (gold LineVue). **D về sau**, khi AutoLine cam kết hỗ trợ nhiều khách: mỗi miền đã cam kết phải đạt. Hydro là **miền nguồn**, chỉ để phát triển và kiểm tụt, không vào cổng.

### 5.3 Phản biện của Claude: ý nào nhận, ý nào không
| Ý GPT | Claude đánh giá |
|---|---|
| Một bộ luật; cổng A nay, D sau; Hydro không vào cổng | **Nhận.** Khớp ý Andy về một thước, có bằng chứng lệch miền |
| Câu "đơn vị = nhóm" trong FID-000 v0.2 quá gọn, có thể làm code tính sai → tách: ghép theo box từng khung · gộp theo nhóm · bootstrap theo nhóm | **Nhận, đây là lỗi thật** trong bản nháp |
| Recall theo **cặp (nhóm, lớp)** thay vì theo nhóm | **Nhận.** 37 nhóm nhiều lớp; chấm theo nhóm thì sót một lớp vẫn tính "tìm thấy" |
| Đo báo nhầm trên **khung sạch đã xác nhận** | **Nhận.** Số box sai phải xoá rất quan trọng với người sửa |
| Sai lớp = 1 FP + 1 FN · khoá ngưỡng confidence trước khi chấm gold · IoU 0,75 kiểm tra phụ | **Nhận** |
| **16 test canary + ví dụ phản chứng tổng hợp** để kiểm luật cổng ngay, không chờ model | **Nhận — điểm đáng giá nhất**: không cần thí nghiệm dữ liệu thật để chọn cổng |
| "30–50 ảnh ≠ 30–50 mẫu" | **Nhận.** Lát mỏng EXP-004 là thăm dò; muốn quyết phải đủ vết, thiếu → INCONCLUSIVE |
| Bootstrap LineVue theo video | **Không nhận nguyên.** Gold chỉ 2 video → lấy mẫu lại theo video vô nghĩa. Bootstrap theo vết, phân tầng video, ghi giới hạn |
| Worst-domain Gate Margin · sổ đăng ký miền | **Hoãn** tới khi có khách thứ hai |
| Nguồn NIST / CVPR / AAAI | có thật ở mức chung (V2), chưa đọc, không trích số |

### 5.4 Đề xuất (Andy đã "ok duyệt viết", Tin #142)
Không cần thí nghiệm mới. Viết **FID-000 v0.3**: một bộ luật 4 tầng · cổng A nay / D sau · phân tầng đơn vị · recall (nhóm, lớp) · báo nhầm khung sạch · luật ghép chặt · canary C01–C16.
