# ALN-CONS-041 — Phiếu yêu cầu tư vấn: README E1 (ALN-EXP-019) — GPT zero-shot tìm vùng lỗi trên dải cáp ×1 / ×2, luật chấm hai thước, cổng dừng D6
ID: ALN-CONS-041 | Version: v0.2 | Status: DONE | Date: 2026-11-02
Loại: PHIẾU YÊU CẦU
Liên quan: [ALN-EXP-019](../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) v0.1 DRAFT · ALN-132 · CONS-040 v1.0 A1 / X1 / X2 / §6 Gate 1 (QĐ 93) · QĐ 91 D3–D6 · CONS-028 F05 / F16
Nguồn được hỏi: tuỳ Andy (GPT · Grok · Copilot) — nguyên văn lưu `ALN-CONS-041/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy #735 (phiên 16): "phức tạp cần tư vấn request experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md".
     Dán NGUYÊN §1 (tự đủ — AI đã tư vấn CONS-039 / 040 chỉ cần tệp này; AI mới gửi kèm ALN-REF-013).
     Theo mẫu CA-020 / CA-022: có kế hoạch gốc + nguồn chính; câu hỏi lựa chọn liệt kê ngang nhau, đề xuất Claude ghi riêng.
     Không đính ảnh khách. Số V0 = Claude đọc / tính từ tệp ngày 2026-11-02. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI)
Ai soạn: Claude AutoLine (trưởng kỹ thuật), theo yêu cầu Andy (chủ dự án). Dự án **thử nghiệm**; dữ liệu dùng được với GPT qua API (Hydro-Québec CableInspect-AD công khai; LineVue cho phép).

### 1.1 Mục đích
AutoLine = pipeline tự gán nhãn lỗi trên ảnh dây cáp điện cao thế: **máy đề xuất box → người sửa → (về sau) train detector trên nhãn đã duyệt**. Thiết kế đã duyệt (vòng tư vấn trước): **cold start = GPT zero-shot tìm vùng + người chốt**; detector RF-DETR train trên Hydro chỉ là ứng viên chẩn đoán, chưa dùng.
Trước khi cho người dùng sửa nháp GPT (thí nghiệm E3), chúng tôi chạy **E1** để trả lời một câu: **GPT zero-shot, trên dải cáp đã cắt (×1 và phóng ×2), không cho tên lớp, tìm được bao nhiêu vết và đặt bao nhiêu box sai?** Kết quả E1 quyết (a) **dừng hay đi tiếp** sang đo giờ người (E2 vẽ tay / E3 sửa nháp) và (b) **dùng ×1 hay ×2** cho nháp E3.
Nhờ bạn **rà README E1 trước khi chạy** — chỗ nào đo sai, thiên lệch, thiếu, hoặc luật khó bảo vệ.

### 1.2 Hiện trạng
**(a) Kế hoạch gốc + thứ tự (đã duyệt):** E1 (GPT tìm vùng) → E2 (Andy vẽ tay ~10 ảnh, bấm giờ) → E3 (Andy sửa nháp GPT ~20 ảnh, bấm giờ) → cổng giờ: R = (T_sửa − T_vẽ) / T_vẽ, PASS khi cận trên KTC < −0,20. E1 là **phép đo hợp lệ đầu tiên trên LineVue**: mọi số LineVue cũ (nhãn dự án trước, vẽ sai chuẩn) đã bị khoá, không dùng. Đã thử và thất bại ở dự án trước: Qwen zero-shot tìm vết F1 0,07–0,09; GPT gọi tên theo thuộc tính (M2) thua GPT chọn thẳng lớp (0,252 vs 0,579 top-1 macro trên 236 vết Hydro).

**(b) Dữ liệu E1-LV (thước quyết định):**
- 25 ảnh pilot LineVue 1.920 × 1.080, cáp chạy **dọc** ảnh; 15 video (1–3 ảnh / video); 15 ảnh thư mục "anomaly" + 10 "good" (nhãn thư mục của khách lệch với nhãn người — đã biết). Không ảnh của 2 video niêm phong.
- Nhãn tham chiếu: Andy (chủ dự án, **không phải chuyên gia**) vẽ **mù** (chưa thấy đầu ra GPT tìm vùng), khoá sha: **82 box** theo 7 lớp Hydro (long scratch 39 · crushed 33 · deposit 9 · welded strand 1) + **8 vùng `bat_dinh`** ("không chắc", 7 ghi lý do "không phải lỗi" — 6 trong một ảnh — 1 ghi "ngoài 7 lớp"). 5 / 25 ảnh không có lỗi. Cạnh ngắn box: trung vị 27,8 px, min 10,2, max 130,1; nhiều box **mảnh dài** (long scratch, vd 20 × 500 px).
- Gọi là **tập đánh giá vận hành**, không phải gold.

**(c) Dữ liệu E1-HY (chỉ chẩn đoán):** Hydro CableInspect-AD (3 cáp, video, box chuyên gia 7 lớp). 226 khung (mỗi khung chứa ≥ 1 vết đã dùng ở thí nghiệm gọi tên trước), tham chiếu = **mọi** box chuyên gia trên khung = 389 box; 114 cụm độc lập. Chia 3 nhóm theo việc Andy **đã xem** các vết đó khi đặt luật lớp: chưa xem 110 khung / 150 box · đã xem 73 / 115 · hỗn hợp 43 / 124. + 40 khung sạch. Không có tập Hydro giữ riêng (đã quyết không holdout) → số Hydro **không** là ước lượng tổng quát hoá. Cáp Hydro chạy **ngang**, dải cáp rộng gần hết 1.920 px.

**(d) Dải cáp:** LineVue — 13 / 25 ảnh có dải từ dự án trước (Qwen3-VL-2B tìm box "cable" → SAM 3 → mask, chất lượng mask IoU dự đoán 0,96–0,99); 12 ảnh còn lại sẽ chạy **cùng code / cấu hình**, người xem ảnh ghép trước khi gửi GPT. Hydro — mask thân cáp đã có (100 % khung qua kiểm chuẩn hoá). Crop = khung bao mask + lề 16 px; cắt trên **ảnh gốc** (không tô nền).

**(e) Model:** `gpt-6.1-sol` (2 lần chạy trước: model trả về đúng ID này 1.416 / 1.416 và 270 / 270 lượt), `image_detail: high`, không nhận `temperature`, JSON schema strict. **GPT không có điểm tin cậy** cho box. Lượt trước: ~2.000 token vào, ~170 ra / lượt (gọi tên; tìm vùng chưa đo). Trần chi phí E1 + E3 = 10 USD.

### 1.3 Vấn đề — cần tư vấn
**Mối lo chính của chủ dự án (Andy) — nhờ bạn xét trước tiên:**
1. **Chỉ 25 ảnh LineVue.** 25 ảnh đủ làm **pilot**, **không đủ kết luận chiến lược** (bật / bỏ GPT cho cả pipeline). E1 phải nói rõ kết luận được phép tới đâu, và cần gì thêm để có kết luận chiến lược.
2. **Hydro diagnostic cực kỳ quan trọng.** Hydro là bộ duy nhất có nhãn **chuyên gia** (389 box / 226 khung / 114 cụm) — lớn hơn và đáng tin hơn 82 box người không chuyên của LineVue. Phần Hydro **phải chạy**, không phải tuỳ chọn; cần thiết kế để số Hydro đọc được và dùng được (trong giới hạn: không holdout, khác miền).
3. **Câu hỏi gốc là "GPT có tìm được vùng nghi lỗi hay không".** Toàn bộ pipeline theo đề bài (máy đề xuất → người sửa) trước hết cần biết **có tìm được vùng hay không** — trước cả độ khít box. Chỉ số phải trả lời thẳng câu này (theo vết và theo ảnh), không chỉ P / R @ IoU 0,5.
4. **Bổ sung chỉ số FP / ảnh** (số box sai trung bình mỗi ảnh — gánh nặng người sửa phải xoá), báo cạnh P, tách ảnh có lỗi / ảnh không lỗi / khung sạch Hydro.

**Các điểm kỹ thuật:**
- Luật chấm (IoU 0,5 + ghép tâm), cổng dừng D6 và luật chọn ×1 / ×2 có **bảo vệ được** không với n nhỏ (82 box / 15 video).
- Cách xử lý vùng `bat_dinh` "không phải lỗi" có làm P cao giả không.
- ×2 có ý nghĩa không khi API có thể tự thu nhỏ ảnh lớn; toạ độ thang 0–1000.
- GPT có thể **cắt một vết dài thành nhiều box** (hoặc gộp nhiều vết thành một) → với ghép 1–1, mỗi mảnh thừa thành FP; luật hiện tại có phạt quá tay không.
- **Ngoài phạm vi:** đổi 7 lớp · quay lại cải thiện GPT gọi tên · đổi kiến trúc đã duyệt · thương mại.

### 1.4 Hướng chúng tôi đề xuất — thiết kế hiện tại + các điểm còn mở (đề xuất Claude ghi rõ là đề xuất)
**Đã khoá bởi quyết định trước (chỉ góp ý nếu thấy sai rõ):**
| Mục | Luật |
|---|---|
| Thước chính | Ghép 1–1 trong ảnh, **bỏ lớp**, cặp IoU ≥ 0,5, Hungarian cực đại số cặp rồi tổng IoU. TP / FP / FN → P, R, F1 |
| Thước chẩn đoán (ghép tâm) | Box GPT đủ điều kiện khi **tâm** nằm trong box tham chiếu nới mỗi cạnh max(5 px, 25 % cạnh ngắn); ghép 1–1 Hungarian theo khoảng cách tâm |
| Chấm chuẩn | Mọi box GPT không ghép = FP, kể cả trên chấm đen / mốc người không vẽ; **không** thêm vùng "không phải lỗi" mới; một số P duy nhất |
| `bat_dinh` | Ghép box xác nhận trước; box GPT chưa ghép có IoU ≥ 0,5 với vùng `bat_dinh` **hoặc** ≥ 50 % diện tích nằm trong → **ignore** (không TP, không FP); vùng `bat_dinh` không bao giờ là FN; báo riêng số ignore |
| Cổng dừng D6 (trên LV ×2) | **DỪNG** khi R < 0,2 **và** P < 0,5 trên **cả hai** thước · chỉ một thước chạm → **INCONCLUSIVE** · không thước nào → **TIẾP**. Điểm ước lượng, không dùng KTC |
| Prompt | Trung tính, quét đầu → cuối, mọi vết kể cả nhẹ, không giới hạn số, không tên lớp, không bỏ vì chưa rõ loại, chỉ xét cáp; trả `[x1, y1, x2, y2]` thang 0–1000; không nhắc chấm đen |

Văn bản prompt:
```text
This image is a strip cut along an overhead power-line cable (a stranded metal conductor).
Only consider the cable itself; ignore the background, clamps, bolts and support hardware.
Scan the cable systematically from one end of the strip to the other.
Report every visible anomaly on the cable surface or strands, including faint or minor ones.
Do not limit the number of findings. Do not name or classify the anomaly, and do not skip a
candidate because its type is unclear. Give one tight bounding box per anomaly.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2]. If there is no anomaly, return an empty list.
```

**Điểm còn mở (phương án ngang nhau; đề xuất Claude in đậm):**
| # | Chủ đề | Phương án |
|---|---|---|
| O1 | 7 vùng `bat_dinh` ghi "không phải lỗi" | **(a) ignore như luật trên, báo riêng** · (b) chỉ ignore vùng "ngoài 7 lớp", vùng "không phải lỗi" coi như không có (box GPT ở đó = FP) · (c) báo cả hai, (a) là số chính |
| O2 | Hydro ×2 (dải ~1.920 px → ~3.840 px, API có thể thu nhỏ) | **(a) nguyên dải ×2, ghi cỡ ảnh gửi đi, nêu giới hạn** · (b) cửa sổ chồng 30–50 % + hợp box WBF IoU 0,5 (~3× lượt) · (c) Hydro chỉ ×1 |
| O3 | Nhánh nguyên khung (không cắt dải) — từng đăng ký là "so sánh chính" ở thiết kế cũ | **(a) không chạy trong E1** · (b) thêm 25 ảnh LV nguyên khung (+25 lượt) |
| O4 | Chọn ×1 thay ×2 khi | **F1(×1) − F1(×2) ≥ 0,05 trên E1-LV @ IoU 0,5**, ngược lại giữ ×2 · khác (vd dùng KTC bootstrap cặp) |
| O5 | Độ ổn định | **5 ảnh × ×2 × thêm 2 lượt**: số box / lượt min–max, % box lượt 1 có cặp IoU ≥ 0,5 ở cả lượt 2, 3 · nhiều hơn |
| O6 | Thứ tự / chi phí | **LV trước (60 lượt) → báo D6 → Hydro (532 lượt) chạy luôn** (Hydro bắt buộc — mối lo 2); trần E1 7 USD |

### 1.5 Kế hoạch thử nghiệm (tóm tắt README)
- **Câu hỏi:** P / R / F1 của GPT tìm vùng (bỏ lớp) trên dải cáp ×1 và ×2.
- **So:** ×1 vs ×2 (cùng prompt, cùng ảnh).
- **Dữ liệu / đơn vị:** box; LV 25 ảnh / 15 video / 82 box (+ 8 vùng ignore); Hydro 226 khung / 114 cụm / 389 box + 40 khung sạch (báo FP / khung sạch, không vào P).
- **Báo:** TP · FP · FN · ignore · P · R · F1 mỗi thước · **FP / ảnh** (tách ảnh có lỗi / không lỗi / khung sạch) · **"tìm được vùng"**: % vết được ít nhất một box GPT chạm (tâm trong box nới) và % ảnh có lỗi mà GPT trúng ≥ 1 vết; ảnh không box · box / ảnh · box ngoài dải cáp · R theo lớp tham chiếu và theo cỡ cạnh ngắn (< 20 / 20–40 / > 40 px) — mô tả; KTC 95 % bootstrap 2.000 lần theo **video** (LV) / **cụm** (Hydro).
- **Tiêu chí:** D6 (bảng §1.4) + luật chọn ×1 / ×2 (O4). Hydro không có ngưỡng.
- **Kiểm rò:** không ảnh niêm phong; prompt / ngưỡng không chỉnh sau khi xem số; GPT không thấy box tham chiếu; không ảnh mẫu.
- **Chi phí:** ~598 lượt GPT, ước 4–7 USD (giá chưa xác nhận); GPU chỉ cho dải cáp 12 ảnh (vài phút). Thử khô 3 khung Hydro ngoài tập để đo token thật trước.

### 1.6 Câu hỏi + khuôn trả lời
- **Q1 (luật ghép):** ghép 1–1 cho box tìm vùng của GPT có hợp lý không khi GPT có thể cắt vết dài thành nhiều mảnh? Có nên báo thêm một số phụ (vd "box GPT nằm trên vết đã được tìm" không tính FP, hoặc recall theo **vết** bằng phủ tâm nhiều–một) — và nếu có, làm sao để không thành "P thứ hai" gây hiểu lầm?
- **Q2 (ngưỡng ghép tâm):** max(5 px, 25 % cạnh ngắn) với box cạnh ngắn 10–130 px: rộng / hẹp quá? Hungarian theo khoảng cách tâm có vấn đề gì khi box tham chiếu chồng nhau?
- **Q3 (`bat_dinh`):** O1 chọn gì? Ignore vùng người ghi "không phải lỗi" có mâu thuẫn với nguyên tắc "chấm chuẩn, mọi box không ghép = FP" không?
- **Q4 (D6):** cổng dừng trên điểm ước lượng với 82 box / 15 video — có nên thêm điều kiện KTC, hay giữ điểm ước lượng vì chỉ là cổng dừng pilot? Luật "hai thước mới DỪNG, một thước → INCONCLUSIVE" có làm cổng khó bao giờ dừng không?
- **Q5 (chọn ×1 / ×2):** chọn cấu hình trên cùng 25 ảnh dùng để báo số → thiên lệch lạc quan; có chấp nhận được không khi E3 dùng ảnh khác? O4 ngưỡng 0,05 hợp lý không?
- **Q6 (×2 và API):** O2 chọn gì? Có cách kiểm rẻ để biết API có thu nhỏ ảnh của model này không (vd ghi cỡ ảnh, so token vào ×1 / ×2)? Thang 0–1000 có ổn cho box rất mảnh (≈ 10–20 px trên 1.080 px ⇒ ~10–20 đơn vị) không, hay nên đòi toạ độ pixel?
- **Q7 (Hydro chẩn đoán — mối lo 2):** Hydro là bộ có nhãn chuyên gia lớn nhất, sẽ chạy bắt buộc. Thiết kế (226 khung, chia chưa xem / đã xem / hỗn hợp + 40 khung sạch) có đủ để rút ra điều gì đáng tin về **khả năng tìm vùng của GPT** không? Nên tăng / đổi gì (thêm khung, chọn khung khác — vd khung ngẫu nhiên thay vì khung chứa vết đã dùng)? Số Hydro được phép kết luận gì và **không** được kết luận gì về LineVue — trình bày thế nào?
- **Q11 (cỡ mẫu — mối lo 1):** với 25 ảnh / 15 video / 82 box, E1-LV được phép kết luận tới đâu (pilot, cổng dừng) và **không** được kết luận gì? Để có kết luận chiến lược cần gì thêm (bao nhiêu ảnh / video / vết, ai vẽ, lấy từ đâu) — và có nên mở rộng ngay trong E1 không hay để các lô sau?
- **Q12 (chỉ số "tìm được vùng" — mối lo 3, 4):** bộ chỉ số trên (FP / ảnh · % vết được chạm · % ảnh có lỗi được trúng ≥ 1 vết) đã trả lời thẳng câu "GPT có tìm được vùng nghi lỗi không" chưa? Nên chọn chỉ số nào làm **số chính** cho câu này, ngưỡng nào là "đáng dùng cho người sửa"? Có nên đưa FP / ảnh vào cổng D6 không?
- **Q8 (dải cáp):** 13 dải cũ + 12 dải chạy mới cùng code: có nên chạy lại cả 25 cho đồng nhất không? Lề 16 px có thể cắt mất vết ở mép cáp (sợi lòi) — nên rộng hơn?
- **Q9 (prompt):** prompt có câu nào dẫn GPT bỏ sót / báo thừa? "one tight bounding box per anomaly" có nên nói rõ cách xử lý vết dài (một box bao cả vết)?
- **Q10:** README còn thiếu / sai gì? Bạn sẽ làm khác thế nào? Chỉ ra **chỗ chúng tôi có thể đang sai**.

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). Không chắc thì nói không chắc; không bịa nguồn.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| Copilot | 2026-11-03 | đọc kết quả E1 — nguyên văn [ALN-CONS-041/copilot_20261103_ket_qua_e1.md](ALN-CONS-041/copilot_20261103_ket_qua_e1.md) → tổng hợp ở ALN-RPT-013 v0.3 §0 |
| GPT | 2026-11-02 | nguyên văn [ALN-CONS-041/gpt_20261102.md](ALN-CONS-041/gpt_20261102.md) (chép byte từ `Andy_Note/GPT.md`, sha256 `ccc48dc98e7f…`, 552 dòng) — dòng 1–285 bản đầu (Q4 cụt ở dòng 59) · **dòng 286–484 Q4–Q7 đầy đủ** (#738) · **dòng 487–534 GPT phản biện bảng D6 của Claude** (TIẾP: OR → AND) (#739) · **dòng 536–552 GPT rút AND, chọn bảng 4 trạng thái (a) của Claude** + điều kiện "TIẾP — CẢNH BÁO = quyền sang E3, không phải localization đạt" (#740) · **lượt 5 (đọc kết quả E1, 03/11)**: [ALN-CONS-041/gpt_20261103_ket_qua_e1.md](ALN-CONS-041/gpt_20261103_ket_qua_e1.md) sha `89144d06…` → tổng hợp ở ALN-RPT-013 v0.3 §0 · tổng hợp: [ALN-CONS-042](ALN-CONS-042_20261102_CONSULTATION_REPORT_TONG_HOP_E1_GPT_TIM_VUNG.md) v1.0 APPROVED (QĐ 94) · phiếu DONE (QĐ 95) |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-02 | Soạn phiếu (Andy #735) từ README ALN-EXP-019 v0.1: 10 câu Q1–Q10, 6 điểm mở O1–O6 |
| v0.2 | 2026-11-02 | Andy #736: thêm 4 mối lo chính đầu §1.3 (25 ảnh chỉ pilot · Hydro diagnostic cực kỳ quan trọng, bắt buộc · câu gốc "có tìm được vùng không" · FP / ảnh) · O6 Hydro chạy luôn · §1.5 thêm FP / ảnh + chỉ số tìm được vùng · Q7 viết lại · Q11, Q12 mới |
