# ALN-CONS-026 — Tổng hợp tư vấn vòng 2: GPT zero-shot tìm được, đặt tên được nhưng không nhất quán — phương án tối ưu ra nhãn 7 lớp
ID: ALN-CONS-026 | Version: v0.26 | Status: DONE | Date: 2026-11-01
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu ALN-CONS-025 v0.7 · ALN-CONS-024 v0.4 (vòng 1) · ALN-FID-014 (bước 2 · J01) · FID-002 (gold LineVue, chưa viết) · FID-008 (bước 6 · J03) · FID-011 (bước 10 · Stage 2) · EXP-004 (nhánh model chỉ train Hydro, QĐ 22 B4) · EXP-006 (công người) · ALN-055, 056
Nguồn tư vấn: Copilot · Grok (Andy gửi, 2026-10-31) · **GPT vòng 2 (2026-11-01)** · Claude AutoLine (nội bộ, không độc lập) — nguyên văn ở `ALN-CONS-025/` (không sửa). GPT vòng 1 bản mở rộng ở `ALN-CONS-023/`.
Dự án: AutoLine (project_id: autoline)

<!-- Andy 2026-10-31 (hàng đợi #291): "hãy phân tích rất chi tiết từng dòng. tìm ra phương án tối ưu nhất cho câu hỏi tư vấn này. phần này là quan trọng nhất của dự án.
     viết báo cáo ngay vào tổng hợp …\Andy_Note\COPILOT.md" → Claude hiểu: COPILOT.md = nguyên văn Copilot vòng 2 → lưu nguyên văn + viết tổng hợp (không sửa COPILOT.md).
     Khi đọc thấy GROK.md cũng là vòng 2 → gộp luôn. Ký hiệu kiểm: V0 = Claude đã đọc tệp gốc / số trong phiếu · V1 = suy từ tệp · SAI = trái tệp gốc · V3 = chưa có số. -->

> **[2026-11-01] DONE — thay bởi bảng chốt APPROVED (QĐ 58). TỔNG HỢP CUỐI = [ALN-CONS-028](../BO_CHOT/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md)** (gộp vòng 1 + vòng 2 + verify + QĐ 56 / 57). Tệp này là hồ sơ quá trình; khi lệch, theo CONS-028.
> **GHI CHÚ ANDY (2026-10-31, hàng đợi #293): "ghi note vào báo cáo làm tiếp. và sẽ kết luận khi đủ hết tư vấn".**
> → Báo cáo **CHƯA KẾT LUẬN**. §4 (kể cả §4.6) là **phân tích tạm** trên 2 / 3 nguồn (Copilot, Grok) + Claude nội bộ — không dùng làm QĐ, chưa sửa FID-014 / SRS theo nó.
> **[v0.20, 2026-11-01] ĐÃ ĐỦ 4 NGUỒN** (Copilot · Grok · GPT vòng 2 · Claude nội bộ; + GPT vòng 1 mở rộng). Claude viết **§4.20 PHƯƠNG ÁN TỐT NHẤT — ĐỀ XUẤT KẾT LUẬN** (thay §4.0 khi Andy chốt). Báo cáo vẫn DRAFT tới khi Andy chốt §4.5 → khi đó mới ghi QĐ + tệp nguồn + sửa SRS / FID.
> **Làm tiếp khi đủ tư vấn:** (1) Andy dán GPT vòng 2 vào `Andy_Note/` → lưu nguyên văn `ALN-CONS-025/gpt_*.md` · (2) rà từng dòng GPT như §2.1 / §2.2 · (3) cập nhật §3 so sánh + §4 phương án · (4) **khi đó mới kết luận** → Andy chốt §4.5 (QĐ H6, QĐ G5, cho chạy N1, CA trích số R12 + Hb3) → FID-014 v0.2.

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho | Ngày |
|---|---|---|---|
| Copilot | `ALN-CONS-025/copilot_20261031.md` (chép byte từ `Andy_Note/COPILOT.md`, 9.097 byte, sha256 `a2ec0a46c4d34dee…`) | phiếu v0.7 — Q0, Q13, Q1–Q9, Q11, Q12 · **không trả lời Q10**; Q11 (b)(c), Q12 (a)(c)(e) thiếu | 2026-10-31 |
| Grok | `ALN-CONS-025/grok_20261031.md` (chép byte từ `Andy_Note/GROK.md`, 14.020 byte, sha256 `fd199ec0ad8aa272…`) | phiếu v0.7 — đủ Q0, Q13, Q1–Q12 | 2026-10-31 |
| Claude (nội bộ) | `ALN-CONS-025/claude_20261031.md` (= `Andy_Note/CLAUDE.md`, sha256 `e49c3db69a7fef9a…`) | phiếu **trước v0.4** — Q0–Q10 · **không có Q11, Q12, Q13** (hàng đợi #290) | 2026-10-31 |
| GPT vòng 2 (bổ sung v0.20) | `ALN-CONS-025/gpt_20261101.md` (chép byte từ `Andy_Note/GPT.md` lưu 2026-11-01 06:25, 60.861 byte, sha256 `d4475f2b046e1f64…`) | **nguyên phiếu v0.7** — đủ Q0, Q13, Q1–Q12 + nguy cơ + thứ tự + 7 nguồn ngoài | 2026-11-01 |
| GPT **vòng 1 bản mở rộng** (bổ sung v0.3) | `ALN-CONS-023/gpt_20261031_v2_mo_rong.md` (chép byte từ `Andy_Note/GPT.md` lưu 22:03, 52.942 byte, sha256 `d391d10427d6c4ce…`) | phiếu **CONS-023** (R1–R13, Q1–Q7) — **không phải** CONS-025; chưa từng được tổng hợp (CONS-024 dùng bản cũ 27.557 byte) → đưa vào đây vì là nguồn **viết trước** các hướng nghiêng của phiếu vòng 2 (§3a) | 2026-10-31 |

## 2. Phân tích từng báo cáo
### 2.1 Copilot — rà từng dòng
| Dòng | Copilot nói | Kiểm | Ghi chú |
|---|---|---|---|
| 1–26 | Q0: tiếp tục S1–S8; giữ S1, S2, S3, S4, S6, S7; **đổi S5 và S8** sang "model nền trước, prompt / anchor chỉ là cold start" | V1 / V3 | Hướng khớp Grok + Claude. **S5 (thu gọn khung) đổi thế nào: không nói** — không dùng được. S8 vốn đã là model nền → "đổi" thực chất là **đổi ưu tiên**, không đổi bước |
| 36–44 | GPT Astra Hydro F1 ≈ 72 % | V0 | phiếu A1 |
| 55–62 | "B2, B5, B6, R4, R8, R10 đều thất bại" | V1 | R4 / R8 / R10 là **mã phiếu vòng 1** (CONS-023), không có trong phiếu vòng 2. R8 = Qwen few-shot **xếp hạng vùng**, không phải gọi tên — dẫn sai loại |
| 66–75 | "Điều duy nhất tăng mạnh khi có nhãn người: R12, 45 ảnh R@10 0,08 → 85 ảnh 0,52" | **V1 — đúng số, kết luận quá mức** | Đúng cho nhánh **cả ảnh** (ALN-REF-008 v1.3 §11b R6, BH-X1 — đính chính CA-075 LVL). Nhưng cùng 45 ảnh, **ô dải cáp đã 0,49** (LVL-RPT-032 dòng 15, 97–99) → **nhãn và zoom là hai đòn bẩy tương đương**, không phải "điều duy nhất". Thêm: VALID **rò 9 / 13 video**; đòi box khớp vết (IoU ≥ 0,3) mức tăng chỉ 0,02 → 0,12 (LVL-EXP-056 README dòng 169, ALN-REF-009). **Gốc lỗi đọc nằm ở phiếu vòng 1 của mình** (CONS-023 R12 viết "số nhãn quyết định: 45 → 85 ảnh nâng R 0,08 → 0,52", không nêu nhánh ô) — xem §6 |
| 89 | "đúng kết luận vòng trước, dữ liệu củng cố" | V1 | khớp CONS-024 I1 |
| 91–152 | Q13: Hydro → foundation detector → gold nhỏ khách → người sửa → train lặp; "gần như chính là H6"; "AutoLine đã tiến hoá về gần phương án tối ưu" | V3 | Thiếu phần phiếu hỏi: thước đo, vai trò người, mask, cách ra tên lớp, so từng S. Câu "đã gần tối ưu" là ý kiến, **không có số** — hai nguồn khen ≠ đúng (C4). "RTX 2060 6GB": phiếu chỉ ghi "GPU 6 GB" → tên GPU không có nguồn |
| 155–171 | Q1(a): GPT tối ưu precision, tránh báo sai | V3 (một phần) | Bỏ sót 2 nguyên nhân **có số**: câu tự hạn chế (A6) và vết quá nhỏ so với ảnh (A2 → A3 gần gấp đôi recall) |
| 173–196 | Q1(b): LLM tối ưu nghĩa, không tối ưu từ vựng có kiểm soát | V3 | hợp lý, cùng ý Grok, Claude |
| 197–221 | Q1(c): "Is there X?" bị hiểu là "tìm bằng chứng cho X", không phải "chọn đúng 1 lớp" | V3 — **giải thích tốt nhất** | khớp B2 + Hc2 (Qwen hỏi 1 lần precision 0,60–0,66 vs hỏi 7 lần 0,13–0,17) |
| 223–246 | Q1(d): lỗi nằm ở hình thái thị giác, không phải ngôn ngữ (dẫn "R6 và B3") | V1 | R6 = mã vòng 1 (= B2 + B3) |
| 248–297 | Q2: **G3 + G5** sản xuất · G1 mốc · **không ưu tiên G2** | V3 | (1) **không trả lời câu phiếu hỏi đích danh**: "G2 có tái tạo đồng ý giả không" (B2 hỏi từng lớp ≠ G2 chọn một). (2) **Không đưa prompt nguyên văn** (Q2 yêu cầu). (3) Không nói G4. (4) Gọi G3 + G5 là "Production" mâu thuẫn chính Q0 (production = detector) |
| 298–330 | Q3: card ≤ 5–7 dòng; ví dụ spaced; không nhét bảng S1 / mức / đoạn văn | V3 | Ví dụ "Not this class: bent strand, broken strand" chỉ liệt **tên** lớp — không phải dấu hiệu nhìn thấy; nên viết "không phải khi …" bằng dấu hiệu |
| 332–387 | Q4: GPT trả `free_text` + `attributes` → ontology engine (luật thuộc tính + bảng đồng nghĩa) → 1 lớp; xung đột → `uncertain`; "gouge" (17 crushed / 10 long scratch) phải phân xử bằng thuộc tính | V0 (số B6) / V3 (thiết kế) | **Ý mạnh nhất của Copilot**; trùng G5 của Andy. Không nói bỏ phiếu |
| 389–409 | Q5: cắt dải + zoom có · thay nền "có thể" · chia 4 đoạn không | V0 / V3 | Bỏ qua lựa chọn "chia đoạn + lượt lọc sau" (Qwen hợp xác minh, AUROC 0,78 — A9) |
| 411–442 | Q6: anchor ở bộ phân loại = **tốt nhất**; 3–5 ảnh / lớp | **SAI với số** | D3: trên LineVue VALID, anchor top-3 0,83–0,84 **thấp hơn** mốc "3 lớp đông nhất" 0,94–0,97. **Lặp lại đúng lỗi vòng 1** (CONS-024 §2.1 (d)). 3–5 ảnh: không có số |
| 443–461 | Q7: tách benchmark 3 bậc (tìm vùng · gọi tên trên vùng đúng · cả chuỗi) | V1 | trùng GPT vòng 1, Claude Q7 → nhận |
| 463–528 | Q8: H6 > H1 > H4 > H2 > H3; khách mới ~10 vết / lớp "đã có ích", nhắm 10–20 vết / lớp (không phải ảnh) | V1 / V3 | Hb3 là **trong miền Hydro** (F1 0,60–0,63; bent = 0) → **không** dùng làm số cho LineVue. Đếm theo vết độc lập: đúng. H6 và H1 cùng một model nền — H6 = H1 + vòng sửa |
| 529–596 | Q9: gold 2 tầng; `uncertain` bắt buộc; "85–90 % đồng thuận lớp đã là rất tốt" | V1 / V3 | 85–90 % **không có nguồn**, cách xa F2 (55 %) và Grok (0,5–0,65) — không nhận làm mục tiêu |
| 598–653 | Q11: H6 là hướng chọn; điểm yếu = domain shift; ngưỡng bắt đầu "Group Recall > 0,5" + "nhanh hơn vẽ tay"; **không auto-accept**; khách mới vẫn cần gold nhỏ vẽ mù | V3 | "Group Recall" không định nghĩa (gần R@10 E3 0,52). Thiếu (b) luật duyệt, (c) đo chuẩn chuyên gia |
| 654–714 | Q12: GPT làm tốt thuộc tính có / không (gap, protruding, deposited, melted, elongated); **không tin** số đo theo bề rộng sợi; không thêm `other`, dùng `out_of_scope = true` + `uncertain` | V3 / khớp QĐ 18 | Thiếu (a) chuẩn công nghiệp, (e) cặp khó |
| 715–732 | "hướng **duy nhất** được hỗ trợ bởi R1–R13, Hb, He" | **SAI (quá mức)** | Chuyển Hydro → LineVue **chưa có số** (I2; chính Copilot Q11 cũng nói vậy) → tự mâu thuẫn |
| cả bài | — | — | **Không theo khuôn phiếu**: không có Nguồn · Độ tin cậy từng Q; không tách "có số / suy đoán"; không có mục "chỗ chúng tôi đang sai" |

### 2.2 Grok — rà từng đoạn
| Dòng | Grok nói | Kiểm | Ghi chú |
|---|---|---|---|
| 1–25 | Q0: tiếp tục; giữ S1–S3 + chuẩn Hydro; S4–S5 đo trên dải cáp; S6 chấm 2 tầng; S7–S8 **đo transfer Hydro → LineVue trên gold nhỏ trước khi tin model nền**; thêm ngay G3 / G5 | V0 (A3, F2, He1, I2) | **Q0 tốt nhất trong 3 nguồn**: chỉ đúng chỗ chưa có số, nêu rủi ro He1 (sửa nháp chậm hơn vẽ) |
| 25–44 | Q13: chuẩn Hydro làm xương sống; cold start GPT mở + cắt dải; gọi tên hai lượt có `uncertain`; train model nền Hydro **ngay**; H6 có điều kiện; "không đáng đập đi" | V1 / V3 | Khác S1–S8 ở **thứ tự**: đo transfer + H6 sớm hơn — nhận |
| 44–55 | Q1 (a)–(d): bảo thủ precision; yếu từ vựng có kiểm soát; hỏi độc lập không tối ưu toàn cục; card chữ không thắng prior | V3 | tách "có số / suy đoán" đúng khuôn. (a) cũng bỏ sót A6, A2 / A3 |
| 56–76 | Q2: G3 + G5 đáng thử nhất, G1 mốc, G2 rủi ro cao, G4 giữ so; **có 2 prompt nguyên văn** | V3 | Lượt 2 hỏi **cùng lúc chọn lớp + thuộc tính** → rủi ro model chọn lớp trước rồi "hợp lý hoá" thuộc tính. Thuộc tính "length … in strand widths, approximate" là **số đo** — trái chính Grok Q12 (b) (số đo kém tin). Lượt 1 có "Ignore … measuring tools" — đúng cho Hydro (thước) |
| 76–83 | Q3: 3–5 dòng: hình dạng · dấu phân biệt · lớp hay nhầm · gợi ý cỡ tương đối | V3 | nhận (gần Claude ≤ 3 dòng, Copilot 5–7) |
| 83–90 | Q4: enum + `uncertain` · từ điển đồng nghĩa + từ mơ hồ · luật thuộc tính · bỏ phiếu khi cần; "gouge" → thuộc tính | V3 | nhận |
| 90–94 | Q5: cắt dải + zoom **bắt buộc**; chia đoạn chỉ khi chấp nhận FP; thay nền chưa có số với GPT | V0 / V3 | nhận |
| 94–96 | Q6: anchor ở lượt gọi tên; 3–5 ảnh / lớp từ phía train; **D3 → kỳ vọng vừa phải** | V0 (D3) | đọc D3 đúng (Copilot sai) |
| 96–102 | Q7: đo nhất quán qua lần chạy / khung · cắt dải bắt buộc · tách chỉ số · **mốc mạnh = detector Hydro chuyển thẳng** · 5–20 ảnh khách: prototype / fine-tune nhẹ | V1 / V3 | "5–20 ảnh fine-tune" không có số (Hb3 trong miền; He3 41 ảnh cả ảnh R 0,09) |
| 102–111 | Q8: H1 / H6 > H2 > H3 > H4; cùng miền cần "vài chục → ~100 vết độc lập" | V3 | H2 xếp trên H4 dù D3 cho prototype chưa hơn mốc trên LineVue — yếu |
| 111–118 | Q9: 2 tầng · `uncertain` · vẽ lặp · trần "đúng lớp" LineVue **~0,5–0,65** · chuyên gia / người đã calibrate rà mẫu nhỏ | V1 / V3 | trần khớp F2 (55 %). **AutoLine không có chuyên gia Hydro** → "chuyên gia rà" thay bằng: tầng lớp chỉ đo chính xác **trên Hydro** (nhãn chuyên gia) |
| 118–128 | Q12: đúng hướng; định tính tin được, kích thước kém; JSON tự do + thuộc tính + lớp đề xuất + `uncertain`; không `other`, chỉ cờ; cặp khó → luật thuộc tính, chấp nhận `uncertain` cao | V3 | (a) "giống hệ annotation công nghiệp / y tế" — **không dẫn nguồn** (phiếu bắt buộc) |
| 128–137 | Q11: khả thi với điều kiện chặt; (a) đúng trong phân bố đã thấy; **(b) luật duyệt: chỉ xoá / thêm / sửa hình; đổi lớp chỉ khi rõ, mặc định giữ hoặc `uncertain`; log mọi lần đổi lớp**; (c) tầng "có lỗi" tin hơn tầng lớp; không auto-accept khi chưa đo precision theo lớp trên gold | V3 | **Q11 tốt nhất** — nhận gần nguyên |
| 137–145 | Q10: cùng miền dùng lại model nền + chuẩn hoá + luật vẽ + gold nhỏ; khác miền làm lại taxonomy, card, gold, model | V3 | nhận |
| 145–151 | Kết luận + đề nghị viết kế hoạch 2–3 tuần (G1 vs G3 + G5 vs transfer) | — | kế hoạch đó = §4.3 dưới |

### 2.3 Claude nội bộ (đối chiếu, không tính là nguồn độc lập)
- **Ý chính:** cùng Q0 (tiếp tục, model nền là trục, VLM nháp phụ). Đóng góp riêng: **đo gọi tên trên Hydro trước** (có nhãn chuyên gia, có fold — không chờ gold LineVue); nhánh lai **G3 + G4** (anchor gợi top-3 → GPT chọn trong 3); báo % `uncertain` + chi phí; lớp < ~30 vết "chưa đủ kết luận"; 2 prompt nguyên văn.
- **Thiếu / sai:** không có Q11, Q12, Q13 (viết trước v0.4); dòng 49 "0,68 → 0,89" và dòng 57 "EXP-049 ΔAUROC −0,013" không có trong phiếu (EXP-049 có lẽ là R8 vòng 1, V3 — cần đối chiếu); G2 được đề xuất làm nhánh rẻ nhưng chưa có số.

### 2.4 GPT vòng 1 bản mở rộng — rà từng phần (bổ sung v0.3, Andy #296)
| Dòng | GPT nói | Kiểm | Ghi chú |
|---|---|---|---|
| 1, 70–79 | "Lưu đồ hiện tại 9 bước; Stage 0 = RF-DETR trên ô dải cáp → gợi ý tên từ ảnh mẫu → SAM 3 → OBB" | **SAI với AutoLine** | Đó là lưu đồ LVL / bàn giao. AutoLine theo lưu đồ James 12 bước (QĐ 54); checkpoint RF-DETR LVL (baseline A) cấm làm nguồn nháp (QĐ 12); gọi tên bằng ảnh mẫu bị dừng (SRS-S1-005) → nhiều đề xuất dưới dựa trên lưu đồ không còn hiệu lực |
| 140–206 | Bảng R1–R13 + mức tin từng nhận định; "không suy rộng Hydro → LineVue" | V0 (theo phiếu vòng 1) | đọc số cẩn thận nhất trong mọi nguồn |
| 188, 196, 664–673, 808 | R12 "45 → 85 ảnh, 0,08 → 0,52" **kèm cảnh báo P0**: nhãn cũ, rò 9 / 13 video, mô tả VALID không khớp giữa các bản → **phải truy manifest trước khi dùng** | **V0 — đúng** | GPT **tự phát hiện** đúng lỗi mà Claude tìm ra ở §2.1 (nhánh cả ảnh vs ô; REF-008 v1.3 đính chính CA-075). Copilot vòng 2 thì đọc thẳng số không cảnh báo |
| 243–292 | Giữ bước gợi ý tên từ anchor nhưng chỉ là `suggested_class` / top-k (D5); không hỏi từng lớp — dùng **một bộ chọn trong 7 lớp + `uncertain`**; mỗi box ghi `proposal_source` (rfdetr / vlm / sam3_text / sam3_exemplar / anomaly / human) | V1 / **trái SRS-S1-005** ở D5 | D5 không nhận (chính GPT dòng 157, 699: R10 top-3 thua mốc). "Một bộ chọn trong 7 lớp" **ủng hộ G2 / G3 enum** — ngược Copilot / Grok vòng 2. `proposal_source`: nhận — nối module `provenance` (FID-005 đợt 3a-2) |
| 294–323, 360–422 | Anchor nên dùng ở: (1) phân loại vùng đã có box (DINOv2 + kNN, ưu tiên 1) · (2) **SAM 3 exemplar prompt** tìm vùng tương tự (ưu tiên 2) · (3) anomaly proposal (ưu tiên 3) | (1) **không nhận** (S1-005, D3) · (2) **ý mới** · (3) yếu | **SAM 3 exemplar = ý duy nhất trong mọi nguồn biến "anchor" thành công cụ TÌM VÙNG** (không phải gọi tên) → không bị S1-005 chặn; khớp đề bài "anchors" (J01) trực tiếp. Rủi ro GPT tự nêu: kéo theo vùng texture giống, lớp nhỏ, VRAM 6 GB. Chưa có số (V3). (3) anomaly: Hc4 chỉ tìm 21–28 % vết |
| 424–473 | Class card 2 bản; bản model: 1 câu định nghĩa · 2–4 dấu hiệu nhìn thấy · 1 câu phân biệt lớp gần · 1 câu "do not infer" · `uncertain`; **không** đưa ngưỡng pixel | V3 | khớp §4.2 card + G5 — nhận; câu "do not infer a break from shadow, reflection" = hard negative tốt |
| 475–518 | 5–20 ảnh: không nhét prompt; anchor / retrieval / linear probe; detector chỉ khi đủ nhóm vết độc lập; dòng 509 "**không trộn dữ liệu khách nếu chính sách yêu cầu tách**" | V1 | dòng 509 trái QĐ 4 / SRS-DATA-013 (gộp được) — GPT viết theo slide gốc |
| 520–576 | Q7: 3 chỉ số (localization · classification trên vùng đúng · end-to-end) · **mốc majority + fixed top-3** · danh sách chặn rò · **chi phí người** (giờ vẽ / sửa, box xoá / chỉnh / thêm / sai lớp, vết bỏ sót, % ảnh nháp vô ích) · theo lớp / video, KTC 95 %, INCONCLUSIVE | V1 | **khung đo đầy đủ nhất** — nhận vào N1–N5 (§4.3) |
| 643 | lớp < ~30 nhóm / vết độc lập → chưa đủ bằng chứng | V1 | trùng Claude |
| 647–659 | **P0-1: định nghĩa 3 chế độ** `ZERO_SHOT_PROMPT` (chỉ prompt) · `ZERO_SHOT_PRETRAINED` (model nền train nguồn khác, chưa train khách) · `FEW_SHOT_ADAPTED` (đã hiệu chỉnh bằng dữ liệu khách) — "nếu không, người đọc tưởng detector train Hydro là zero-shot hoàn toàn" | V1 — **rất có giá trị** | trả lời đúng câu Andy #292: model nền Hydro trên LineVue = **`ZERO_SHOT_PRETRAINED`**, không phải "zero-shot prompt" → phải báo tách, đặt tên chế độ trong FID-014 / FID-011 |
| 674–677 | P0-4: gold v1 R5 dựng từ ứng viên máy → thiên lệch | V0 (F5) | nhận |
| 686–687, 774 | P0-7 / D14: SAM 3 chỉ dùng nội bộ tới khi pháp lý xác nhận | **cũ** | SRS dòng 161: SAM 3 ✅ **kể cả giao khách (QĐ 8)**, tuân SAM License |
| 688–696 | Hard negative cho card: bóng, phản xạ, kết cấu sợi bình thường, bẩn nền, clamp / bolt, vùng bị che, lớp gần nhau | V3 | nhận → T11 + card |
| 707–719, 816 | Thứ tự: khoá taxonomy / card → gold LineVue → **tái lập R1–R13** → baseline Stage 0 → DINOv2 → SAM 3 exemplar → anomaly → đo giờ sửa; bảng truy R1–R13 → manifest / checkpoint / split / metric | V3 | tái lập toàn bộ R1–R13 tốn; làm **có chọn lọc** cho số dùng ra quyết định (R12 đã truy ở REF-008 v1.3). Bảng truy nguồn: phiếu CONS-025 §2 đã có một phần |
| 811–813 | "AI Meta+2", "GitHub" (dẫn tài liệu SAM 3, DINOv2) | không kiểm được | link mất khi dán — chỉ còn chữ |
**Tóm lại:** GPT vòng 1 **không** đặt model nền trước prompt + anchor — giữ Phương án 1, RF-DETR "nếu đã có model phù hợp", Stage 2 train riêng từng khách. Đây là **ý kiến bất đồng độc lập** với đồng thuận vòng 2 (§3a), viết trước khi phiếu vòng 2 có I7 / "Đang nghiêng về". Hai đóng góp mới thật: **SAM 3 exemplar** (anchor để tìm vùng) và **3 chế độ zero-shot**.

### 2.5 GPT vòng 2 — rà từng phần (bổ sung v0.20, Andy #326)
Tệp: `ALN-CONS-025/gpt_20261101.md` (chép byte từ `Andy_Note/GPT.md` lưu 2026-11-01 06:25, 60.861 byte, 1.247 dòng, sha256 `d4475f2b046e1f64…`). GPT nhận **nguyên phiếu v0.7** (dòng 3: "đã đọc A–I, S1–S8, G1–G5, H1–H6, Q0–Q13") → có đọc I7 / "Đang nghiêng về" (xem §3a (5)). Nguồn ngoài GPT dẫn — Claude kiểm bằng tìm web 2026-11-01 (V2, mức tóm tắt / trang xuất bản, chưa đọc toàn văn): **ISO 704:2022** *Terminology work — Principles and methods* (bản 4, 05/07/2022, ISO/TC 37/SC 1 — có thật) · **Wong, Ferguson, Law, Lee (NIST), "An Assistive Learning Workflow for Annotating Images for Object Detection", IEEE Big Data 2019** (có thật; tóm tắt: giảm ~79 % / ~83 % giờ gán tay trên 2 bộ) · **Zhang & Wang, "Good at Captioning, Bad at Counting", CVPR Workshops 2024 (EarthVision)** (có thật) · CableInspect-AD (NeurIPS 2024), SAM 3 (Meta 2025), Krippendorff's alpha — có thật. Dòng 373 "qifanelectric.en.made-in-china.com" = ảnh web dính khi dán, không phải nguồn.
| Dòng | GPT nói | Kiểm | Ghi chú |
|---|---|---|---|
| 9–61 | Q0: tiếp tục S1–S8, **model nền là trung tâm, VLM hỗ trợ**; giữ S1–S7 P0, S8 P1 "sau khi có bằng chứng chuyển miền"; 4 thay đổi: GPT không quyết tên cuối · thử Hydro → LineVue sớm · không tự nhận nháp theo confidence · **đo giờ người trước khi mở rộng** (He1) | V0 (số A1, A3, He2, He1 đúng phiếu) | **GPT đổi lập trường so với vòng 1** (vòng 1 không đặt model nền trước — §2.4). Có thể do phiếu nghiêng (I7) → trọng số thấp (§3a (5)). Thay đổi 4 (giờ người trước) là điểm mạnh nhất |
| 63–142 | Q13: 5 tầng (chuẩn hoá ảnh · detector Hydro 7 lớp · **xác minh lớp** GPT / Qwen · SAM 3 + **QC hình học** · người + active learning); bảng model; không lấy Grounding DINO / YOLO-World làm trung tâm vì chưa có số; SAM 3 nhận prompt khái niệm nhưng "không chứng minh hiểu 7 lớp Hydro" | V3 (tự ghi "đề xuất, chưa thử") | khớp §4.14 bản vá. **Mới:** tầng QC hình học (phát hiện nháp bất thường) — chưa ai nêu. "Tầng 3 xác minh lớp **sau** detector 7 lớp" = GPT làm ý kiến thứ hai cho lớp detector — khớp §4.0 C3 |
| 116–129 | Lịch số vết / lớp 0 · 5 · 10 · 20 · 30–50 · 100+ làm **mức thử**, không cam kết; Hb3 không suy cho LineVue | V3, ghi đúng giới hạn | **tốt hơn Copilot / Grok** (không đưa số cam kết) → dùng làm trục đường học N4 |
| 144–173 | Q1 (a): 5 giải thích; dẫn Zhang & Wang 2024 (VLM yếu đếm / định vị); "không có cơ chế bảo đảm quét hết" → không dùng số box GPT ước số vết; thử: bỏ câu tự hạn chế (P0), giữ cắt ×2 (P0), cửa sổ chồng lấn + **2 lượt độc lập hợp box** (P1), kiểm FP + giờ sửa (P1) | V2 (nguồn có thật) | **đầy đủ nhất trong 4 nguồn** — có cả A6 (câu tự hạn chế) lẫn độ phân giải (giải thích 5), Copilot / Grok bỏ sót. "Hai lượt độc lập hợp box" = ý mới → N2 |
| 174–193 | Q1 (b): GPT làm 2 việc — **nhận biết hình** và **chọn tên gọi (designation)**; dẫn ISO 704 (đối tượng / khái niệm / định nghĩa / tên gọi) | V2 | **lấp lỗ §4.18.3** (Claude chỉ nêu SKOS / ISO 25964 không có REF) — ISO 704 là nguồn đúng cho cấu trúc mục từ điển. Đề xuất lập REF khi Andy cho |
| 194–213 | Q1 (c): 4 nguyên nhân; **"G2 khác B2"** (một lần chọn trong tập ≠ 7 câu nhị phân) → G2 phải thử riêng | V1 | trùng ý Claude nội bộ + GPT vòng 1 → giữ M1 trong N1 |
| 214–227 | Q1 (d): chữ không tạo khả năng phân biệt hình thái; cần **tiêu chí phân biệt quan sát được** | V3 | khớp §4.19; **không** nêu điểm B6 (card giúp nhất quán từ) |
| 229–320 | Q2: **G3 + G5 chính**, G1 mốc, G2 đối chứng, G4 phụ; prompt lượt 1 nguyên văn (quét có hệ thống, không giới hạn số, không tên lớp, `needs_classification`, `visibility`); prompt lượt 2 **có danh sách 7 lớp + `selected_class`** + so mọi lớp + UNCERTAIN; "G3 chỉ đáng dùng nếu crop không mất ngữ cảnh" | V3 | Lượt 1: **nhận** (tốt hơn bản Claude / Grok — thêm "quét từ đầu tới cuối", "không bỏ ứng viên vì không rõ loại", báo chồng lấn). Lượt 2: **tự mâu thuẫn** với chính GPT dòng 1053 ("không để GPT vừa nhìn, vừa đo, vừa tự quyết lớp") và với G5 → giữ làm **M1b** (enum + thuộc tính cùng lượt) để so M2 (thuộc tính, không tên lớp). Lượt 2 gửi **ảnh gốc + crop** — ý mới (giữ ngữ cảnh) → biến thể N1 |
| 321–336 | Bảng 8 chỉ số (P / R / F1 vùng IoU 0,5 · top-1 trên vùng đúng · end-to-end · consistency 3 lượt · USD / ảnh · **phút sửa / 100 vết**); "không chỉ tính accuracy trên crop đã tìm thấy" (He2 77 %) | V0 | khớp Metric A / B / C §4.12 + thêm đơn vị **phút / 100 vết** — nhận |
| 338–406 | Q3: card 9 trường (`class_id` C01–C07 · `canonical_name` · `concept_definition` · `positive_features` · `negative_features` · `visual_attributes` · `confusable_classes` · `reference_images` · `uncertainty_rule`); 80–150 từ / lớp cho GPT, JSON đầy đủ ngoài prompt; ví dụ long scratch; **không dùng ảnh web làm anchor**; bảng "GPT đánh giá / máy đo": độ dài pixel, độ dài / bề rộng sợi, diện tích mask, hướng OBB → **máy**; khoảng độ dài G5 là số đo thực nghiệm, **chưa phải luật chuyên gia** | V3 | 9 trường ≈ 10 trường §4.7.8 → khớp. **Bảng GPT / máy = điểm mới quan trọng** (§4.20 C). Câu "số đo chưa phải luật" đúng — trùng nhãn ĐO / SUY của REF-011. Ví dụ long scratch yếu như card Broken strand vòng 1 (§4.7.7): không cỡ, không hard negative T11 |
| 408–482 | Q4: 3 cơ chế (từ vựng có kiểm soát · thuộc tính · **abstention**); "gouge → long scratch là luật sai"; 3 tầng A lexical → B attribute → C luật; JSON mẫu (`lexical_candidates`, `rule_candidates`, `final_class`, `uncertainty_reason`); 3 cặp khó → UNCERTAIN khi không đủ; bent ↔ spaced "phải có luật chuyên gia hoặc chấp nhận không chắc"; **không `other`**, 2 trạng thái quy trình **UNCERTAIN / OUT_OF_SCOPE** | V0 (B6) / khớp QĐ 18 | khớp gần trọn §4.18.6 (engine + `status`). Khác ở luật kết hợp — xem dòng 1054–1070 |
| 484–521 | Q5: thang **×1 / ×2 / ×3 / (×4)** + nguyên khung mốc — "không mặc định ×2 là tối ưu"; không chia đoạn mặc định → **cửa sổ chồng lấn, toạ độ quy về ảnh gốc, hợp box trùng, vùng biên**; bgfill chỉ nhánh đối chứng (C2 là bộ dò khác); không thử thêm màu nền (C3) | V0 (A2, A3, A7, C2, C3, He3) | nhận — mở rộng N2 (thang zoom + cửa sổ chồng lấn) |
| 523–550 | Q6: anchor **chỉ ở lượt phân loại crop**; 0 / 1 / 3 / 5 ảnh / lớp; mỗi lớp 1 điển hình + 1 khó + 1 khác góc / mức; không từ fold chấm / video gold; bỏ nếu không tăng end-to-end hoặc tăng giờ sửa | V0 (D3) | khớp §4.11 thứ tự 3 (ảnh trong GPT lượt 2). **Không nhắc SAM 3 exemplar** (ý chính GPT vòng 1) — GPT tự bỏ ý cũ, không giải thích |
| 552–603 | Q7: thiếu **mốc người vẽ từ đầu** + so sửa nháp GPT / RF-DETR / RF-DETR + SAM 3, **cùng người, thứ tự ngẫu nhiên / crossover**; tách giờ theo 7 loại công (tìm vết sót · xoá FP · sửa box · mask · OBB · đổi lớp · xử lý uncertain); đo mask / OBB riêng (Hd1 0,425 / 0,483 là Hydro); lấy mẫu theo nhóm vết + video (70,7 % khung gần trùng); **tiêu chí thắng phải có mức cải thiện thực tế tối thiểu**, không chỉ "KTC không chứa 0" | V0 (He1, Hd1, Ha3) | **có giá trị nhất của Q7 trong mọi nguồn**: crossover + 7 loại công → EXP-006 (N5). Mức thực tế tối thiểu = công thức §4.17 + SRS-S1-004 (−20 %) — đã có, GPT xác nhận. Đo mask / OBB riêng: FID-000 hoãn `score_mask` (QĐ 49) → cần mở lại khi tới bước 7 |
| 605–662 | Q8: xếp **H1 > H6 > H3 > H4 > H2**; "H6 là chiến lược vận hành trên H1, không phải model riêng"; H1 cảnh báo long scratch 0,18 / bent 0 / crushed 0,55 = lớp đông LineVue; H3 (Grounding DINO / YOLO-World) thử phụ cùng crop / gold; H2 không đầu tư (D3); **2 model: nền chung + thích nghi khách**; lưu checkpoint + nguồn + phiên bản nhãn + chia + lịch sử train | V0 (Hb1, D3) | khớp §4.14, §4.15 (N8 = H3). "2 model" + lưu lịch sử = SRS-DATA-013 + `provenance` (đã có code) — nhận |
| 664–784 | Q9: 3 nguồn bất định (định nghĩa · quan sát · người) không gộp vào một F1; **"không lấy 11 / 20 làm trần của model"**; gold **3 tầng**: có lỗi · lớp · **hình học**; người vẽ: chính + người thứ hai (đồng thuận) + **chuyên gia cáp rà subset** + Andy vẽ lại; subset chuyên gia **100–150 vết độc lập** phân tầng (tăng cặp nhầm, vết bỏ sót / FP, ngoài phạm vi), chuyên gia làm độc lập; chỉ số **Krippendorff's alpha (nominal) · Cohen's kappa · ma trận nhầm · % uncertain · KTC bootstrap theo nhóm**; **4 loại bất định** (model · người vẽ · chuyên gia chưa thống nhất · ngoài phạm vi); báo 2 bản (toàn bộ / subset chuyên gia đồng ý); tên trung thực: *"Independent operational reference labels, expert-audited on a stratified subset"* | V0 (F1–F3, F6) / V2 (Krippendorff) | **phần mạnh nhất của GPT vòng 2.** (1) "11 / 20 không phải trần model" — **đúng, sửa Claude**: §4.16 G-1 gọi "trần mức lớp" là sai chữ → đúng là **giới hạn đo được của gold LineVue** (gold nhiễu thì model tốt hơn người vẫn bị chấm thấp), không phải trần năng lực model. (2) Tầng hình học: thêm **Metric G** (box / mask / OBB). (3) 4 loại bất định → FID-007 D1 cần thêm (hiện có bất định cấp vùng + lý do). (4) Chuyên gia rà subset: §5 cũ "không nhận vì không có chuyên gia" → đổi thành **câu hỏi Andy (tiêu tiền)**. (5) Tên gold khi báo khách — nhận (QĐ 21: tiếng Anh) |
| 786–841 | Q10: cùng miền 10 bước (không phải khách nào cũng cần fine-tune — nếu zero-shot model nền đã tiết kiệm giờ + không giảm recall thì giữ); khác miền: giữ 9 hạ tầng, làm lại 8 phần nội dung; khách khác miền đưa 30–100 ảnh khảo sát + mô tả + danh sách hỏng + ví dụ lỗi / bình thường + quy tắc + mức + **người có chuyên môn phân xử gold**; "không biến Hydro thành bộ lớp dùng chung" | V3 | khớp §4.16 (giữ cách làm, làm mới nội dung miền). Thêm "người chuyên môn của khách phân xử gold" — nhận vào SRS-CS-001 khi kết luận |
| 843–975 | Q11: H6 khả thi = human-in-the-loop (dẫn NIST 2019, "không lấy 79–83 % làm kỳ vọng"); **sửa lập luận Andy**: model mang chuẩn chuyên gia **trong miền đã thấy**, áp sang miền mới là giả thuyết riêng; bảng luật duyệt (đổi lớp có bằng chứng rõ: có điều kiện; cặp khó: **không**; tự tạo luật: không) + **log JSON mỗi lần đổi lớp**; 3 cổng A tìm vùng / B hình học / C công người + 5 điều kiện (−20 % giờ, không giảm recall lớp trọng yếu, precision qua gold khách, mask / OBB không thêm công, không suy giảm theo video); tự nhận: chưa — sau này theo **lớp + điều kiện ảnh**, kiểm toán ngẫu nhiên có KTC; 6 lớp chống tự học sai + **lưu riêng nhãn người sửa / nhãn model đề xuất**; khách mới **vẫn cần gold** | V0 (SRS-S1-003 / 004 đúng) / V2 (NIST) | khớp §4.17 + Grok Q11 (b). **Mới:** cổng B hình học · "30 box không lỗi chưa chứng minh precision 100 %" (đúng — cận Clopper-Pearson 30 / 30 ≈ 0,88) · log đổi lớp có `reason` + `model_version` → FID-009 |
| 977–1107 | Q12: G5 = hướng gọi tên tốt nhất; ISO 704 là phương pháp thuật ngữ, **không** phải luật lớp cáp; bảng thuộc tính GPT tin được (khe, sợi thò, vật phủ, cong, dập: "khá phù hợp"; nóng chảy / dính: "thận trọng"; độ dài / bề rộng / diện tích / góc: **máy**); thuộc tính **3 giá trị** true / false / unknown + `evidence` + `confidence`; **Nhóm A GPT quan sát · Nhóm B máy đo** (dài / rộng px, tỉ lệ, khoảng cách sợi, góc, diện tích mask, độ lệch đường tâm sợi) **· Nhóm C luật chuyên gia**; luật **từ điển và thuộc tính phải trùng, khác → UNCERTAIN**; bảng phân xử bent ↔ spaced / deposit ↔ welded / long scratch ↔ crushed "không đặt luật cứng khi chưa có chuyên gia"; "không nhầm bảng mức S1 với định nghĩa lớp" | V2 (ISO 704) / V3 | (1) 3 giá trị = `yes / no / unclear` §4.18.6 — đã có. (2) **Nhóm B máy đo = điểm mới lớn nhất** — §4.18.6 đang để GPT so thô T9 (ngắn / dài) → nên chuyển cỡ sang máy đo từ mask / OBB + bề rộng sợi (§4.20 C). (3) Luật "phải trùng" **khác** §4.18.6 (từ điển chỉ phủ quyết) — xem §4.20 B2. (4) "Không đặt luật cứng" ≠ §4.18.6 luật cặp — thực ra §4.18.6 cặp bent ↔ spaced cũng ra `uncertain`; khác ở 4 cặp tách bằng số ĐO → giữ, nhưng gắn nhãn SUY / ĐO và để N1 đo. (5) Câu "không nhầm bảng mức S1 với định nghĩa lớp" — **trùng phát hiện riêng của Claude** (§4.0 dòng "Phát hiện riêng"), độc lập |
| 1109–1121 | 10 nguy cơ dự án (P0: coi model Hydro đã chuyển miền · coi gold người là gold chuyên gia · tin confidence GPT · từ điển quyết lớp · người đổi lớp tự do · đưa mọi nhãn sửa vào train; P1: đếm ảnh thay vết · chọn model theo F1 · tối ưu SAM 3 trước detector; P2: thử nhiều model trước gold LineVue) | V1 | nhận làm **danh sách kiểm** cho FID-014 / 009 / 011. Nguy cơ 9 (SAM 3) và 10 (nhiều model) khớp §4.9 "nút thắt là tìm vùng + gold" |
| 1123–1173 | Thứ tự 5 giai đoạn: (1) khoá J01 (card, G5, thuộc tính, uncertain, prompt G1 / G3, anchor Hydro) → (2) J03–J05 trên Hydro (GPT, Qwen, RF-DETR, SAM 3, G1–G4, giờ người) → (3) **gold LineVue = đường găng** → (4) model nền Hydro → LineVue → (5) H6 | V3 | **Tự mâu thuẫn nhẹ:** gọi gold LineVue là đường găng nhưng xếp giai đoạn 3 → đường găng phải **bắt đầu ngay, song song** (§4.0 D1 đúng hơn). "Một người — không chạy nhiều nhánh đồng thời" — đúng, áp vào N1–N8: cắt bớt (§4.20 D) |
| 1175–1190 | Bảng ưu tiên Q0–Q13 | — | tóm lại các mục trên |
| 1212–1247 | Kết: "**dự án đang dành quá nhiều chú ý cho VLM gọi tên 7 lớp**"; 3 câu quan trọng nhất: model nền tìm được vết LineVue không · người không chuyên duyệt có làm trôi chuẩn không · nháp có giảm giờ không; hệ thống tốt = biết khi nào chọn lớp / chỉ biết có lỗi / ngoài phạm vi / cần chuyên gia; "ưu tiên xử lý an toàn 70–80 % hơn tuyên bố 100 %"; việc tiếp: **khoá J01 (G3 + G5) + đưa RF-DETR Hydro → LineVue và gold LineVue lên đường găng; không tối ưu GPT vô thời hạn** | V3 (70–80 % không nguồn — ý kiến) | **Phê bình đúng — áp cả cho chính CONS-026** (§4.18 từ điển rất chi tiết trước khi có số). Nhận làm nguyên tắc §4.20 A |
**Tóm lại:** GPT vòng 2 là **nguồn đầy đủ và cẩn thận nhất** của vòng 2 (dẫn nguồn có thật, tự ghi V-mức, phân biệt số / suy đoán). Đóng góp mới thật: **máy đo cỡ (Nhóm B) thay GPT ước** · **gold 3 tầng có hình học + 4 loại bất định + alpha / kappa + subset chuyên gia** · **"11 / 20 không phải trần model"** · **crossover + 7 loại công** · **cổng hình học** · **ISO 704** · thang zoom + cửa sổ chồng lấn · lượt 2 gửi cả ảnh gốc + crop. Điểm yếu: lượt 2 cho GPT chọn lớp (trái chính nguyên tắc của nó) · gold LineVue xếp giai đoạn 3 · bỏ SAM 3 exemplar không giải thích · đổi lập trường Q0 so với vòng 1 sau khi đọc phiếu nghiêng.

## 3. So sánh các nguồn
| Chủ đề | Copilot | Grok | Claude (nội bộ) | Claude kiểm | Kết luận |
|---|---|---|---|---|---|
| Q0 tiếp tục / đổi | tiếp tục, đổi trọng tâm | tiếp tục, **đo transfer trước khi tin model nền** | tiếp tục, đo sớm | V1 — 3 / 3 cùng ý, nhưng **chưa có số transfer** | **Tiếp tục S1–S8**; thêm **cổng đo** trước khi chọn H6 làm trục (§4.1) |
| Cơ chế (a) dè dặt | precision bias | precision bias | A6 + độ phân giải + bias | V0 với A6, A2 / A3 | 3 nguyên nhân, 2 có số → sửa được bằng prompt trung tính + cắt dải |
| Cơ chế (c) đồng ý giả | "tìm bằng chứng cho X" | không tối ưu toàn cục | lớp không cạnh tranh | V0 (B2, Hc2) | nhận; **hỏi một lần chọn một** là biến thể phải đo, không bỏ trước |
| Gọi tên | G3 + G5 | G3 + G5 (+ chọn lớp cùng lượt) | G3, G3 + G4 lai | V3 — chưa ai có số | **G5 thuộc tính-trước** trong lượt 2 của G3; G2 / G4 làm nhánh so (§4.2) |
| Prompt nguyên văn | không | có | có | — | ghép bản Claude + Grok (§4.2) |
| Anchor | bộ phân loại tốt nhất | kỳ vọng vừa (D3) | kỳ vọng thấp–vừa | Copilot **SAI** (D3) | anchor = **tie-breaker top-3**, không phải bộ gọi tên chính |
| Thuộc tính tin được | có / không (5 loại) | định tính | — | V3 | dùng **có / không / không rõ + so sánh thô** (ngắn / dài, trong 1 sợi / nhiều sợi); không số đo |
| `other` | không, cờ `out_of_scope` | không, cờ | — | khớp QĐ 18 | cờ `out_of_scope`, không thành lớp |
| H6 | số 1 | H1 / H6 có điều kiện | (chưa trả lời) | V3 | trục dài hạn **có cổng** (§4.1) |
| Luật duyệt H6 | không nói | xoá / thêm / sửa hình; đổi lớp chỉ khi rõ; log | — | V3 | nhận Grok + thêm luật thuộc tính (§4.4) |
| Trần "đúng lớp" | 85–90 % (không nguồn) | 0,5–0,65 | ≈ đồng thuận người | F2 = 55 % (V0) | **không đặt trần cứng**; đo trên Hydro (chuyên gia) + đo đồng thuận Andy trên LineVue |
| Khách mới cần | 10–20 vết / lớp | vài chục → ~100 vết | chưa biết | Hb3 chỉ trong miền | **chưa có số** — EXP transfer + đường học trả lời |
| **[v0.3] Cột GPT vòng 1 mở rộng (§2.4)** — so cùng chủ đề | | | | | |
| Model nền trước prompt + anchor? | có (trung tâm) | có, sau khi đo transfer | có (trục chính) | GPT v1: **không** — giữ Phương án 1, Stage 2 train riêng khách | **bất đồng độc lập duy nhất**; quyết bằng N4, không bằng số phiếu |
| Gọi tên: hỏi một lần chọn một (G2 / enum) | không ưu tiên | rủi ro cao | nhánh rẻ, phải đo | GPT v1: **nên dùng** "một bộ chọn trong 7 lớp + `uncertain`" | giữ M1 trong N1 (§4.3) — 2 / 4 nguồn ủng hộ đo |
| Anchor dùng để làm gì | phân loại (tốt nhất) | lượt gọi tên, kỳ vọng vừa | lượt 2, kỳ vọng thấp | GPT v1: phân loại (ưu tiên 1) + **SAM 3 exemplar tìm vùng** (ưu tiên 2) | phân loại: không nhận (S1-005, D3) · **SAM 3 exemplar: ý mới, đưa vào N7** |
| Gọi tên chế độ | — | — | — | GPT v1: `ZERO_SHOT_PROMPT` / `ZERO_SHOT_PRETRAINED` / `FEW_SHOT_ADAPTED` | **nhận** — dùng trong mọi báo cáo số (§4.6.4) |
| R12 0,08 → 0,52 | dùng thẳng | — | — | GPT v1: P0, truy manifest trước | GPT đúng (REF-008 v1.3) |
| Khung đo chi phí người | — | — | % `uncertain`, USD | GPT v1: giờ vẽ / sửa, box xoá / chỉnh / thêm / sai lớp, vết bỏ sót, % ảnh nháp vô ích | **nhận** vào N5 |
| **[v0.20] Cột GPT vòng 2 (§2.5)** — so cùng chủ đề | | | | | |
| Q0 / model nền | tiếp tục, model nền trung tâm | tiếp tục, đo transfer trước | tiếp tục, đo sớm | GPT v2: tiếp tục, **model nền trung tâm**, S8 sau bằng chứng chuyển miền; **đổi so với GPT v1** | 4 / 4 cùng hướng — nhưng phiếu nghiêng (§3a (5)) → vẫn quyết bằng N4 |
| Lượt 2 có tên 7 lớp trong prompt? | có (enum) | có (chọn lớp + thuộc tính) | — | GPT v2: **có** (`selected_class`) dù tự nói "không để GPT tự quyết lớp" | Claude §4.7.2: **không** → giữ cả hai làm nhánh đo (M1b vs M2) |
| Cỡ / độ dài | — | số đo "in strand widths" | so thô | GPT v2: **máy đo** từ mask / OBB + bề rộng sợi; GPT không ước | **nhận GPT v2** — sửa §4.18.6 T9 (§4.20 C) |
| Từ điển + thuộc tính kết hợp | — | — | từ điển chỉ phủ quyết (§4.18.6) | GPT v2: **phải trùng**, khác → UNCERTAIN | chưa chốt — N1 đo cả hai (M3a phủ quyết · M3b phải trùng) |
| Gold | 2 tầng | 2 tầng + chuyên gia rà | 2 tầng | GPT v2: **3 tầng** (có lỗi · lớp · hình học) + 4 loại bất định + alpha / kappa + subset chuyên gia 100–150 vết | **nhận** (§4.20 E) |
| Trần lớp | 85–90 % | 0,5–0,65 | ≈ đồng thuận | GPT v2: **11 / 20 không phải trần model** | GPT v2 đúng — sửa chữ "trần" ở §4.16 G-1 thành "giới hạn đo của gold" |
| Đo công người | nhanh hơn vẽ tay | — | % uncertain, giây | GPT v2: mốc vẽ tay + **crossover** + **7 loại công** + phút / 100 vết + mức cải thiện tối thiểu | **nhận** vào EXP-006 (N5) |
| Thứ tự | — | đo transfer sớm | gold sớm | GPT v2: J01 → thí nghiệm Hydro → gold LineVue → model nền → H6 | gold LineVue **song song từ đầu** (đường găng), không đợi giai đoạn 3 |
| Nguồn ngoài | 0 | 0 | 0 | GPT v2: 7 nguồn, Claude kiểm có thật (V2) | GPT v2 là nguồn duy nhất dẫn được |

### 3a. Các AI có đi theo ý Claude không? (Andy #295 — kiểm độc lập nguồn)
**Cách kiểm (V0, 2026-10-31):** đếm cụm từ riêng của từng tệp trong `ALN-CONS-025/` (phiếu · `claude_20261031.md` = `Andy_Note/CLAUDE.md` sha `e49c3db6…`, không đổi · Copilot · Grok) + so lập trường từng Q.
**(1) Không thấy dấu hiệu Copilot / Grok đọc bản trả lời của Claude:** cụm chỉ có trong bản Claude — `needs_visual_classification`, "đo gọi tên trên Hydro trước", "lớp < ~30 vết", "% `uncertain`", nhánh lai G3 + G4 — **0 lần** ở cả hai. Lập trường khác Claude ở: G2 (Claude: nhánh rẻ phải đo · Copilot / Grok: bỏ / rủi ro) · anchor (Copilot: tốt nhất) · trần đúng lớp (Copilot 85–90 %) · Q1 (a) (hai AI bỏ sót A6 + độ phân giải mà Claude nêu). Riêng Copilot Q8 xếp H1 > H4 > H2 > H3 **trùng thứ tự Claude** (chỉ chèn H6 lên đầu) — có thể trùng hợp.
**(2) Nhưng hai AI đi theo PHIẾU — mà phiếu do Claude soạn và đã chứa sẵn hướng nghiêng:**
| Chỗ phiếu nghiêng | Phiếu ghi | AI lặp lại |
|---|---|---|
| §1.2 I7 | "Tiếp tục S1–S8, đổi trọng tâm sang model nền + đo sớm Hydro → LineVue" (ý nội bộ) | Copilot + Grok Q0: "tiếp tục, đổi trọng tâm" |
| §1.2 I1 | "prompt + anchor = khởi động, detector = sản xuất" | Copilot nguyên câu (Cold Start / Production, 7 lần) |
| §1.4 | "Đang nghiêng về G3 chính, G1 mốc, G4 so … G5 ứng viên mạnh, ghép vào lượt 2 của G3" | cả hai chọn **G3 + G5, G1 mốc** |
| Q11 (b) | gợi sẵn "chỉ xoá / thêm / sửa hình box; đổi lớp chỉ khi rõ ràng, còn lại `uncertain`; ghi lại mọi lần đổi lớp" | Grok Q11 (b) gần nguyên văn |
| Q11 (c) | gợi "chuyên gia rà một mẫu nhỏ" | Grok Q9 |
| Q12 (b) | gợi sẵn "có / không, hình dạng" tin được · "kích thước theo bề rộng sợi" không | cả hai trả đúng cách chia này |
| Q12 (d) | "có nên thêm `other` … (dự án hiện **không** có `other`)" | cả hai: không, dùng cờ |
| ý chưa thử (5) | "list every visible defect, including small or light ones" | Grok prompt lượt 1 |
**(3) Kết luận kiểm:** đồng thuận Copilot + Grok + Claude ở Q0, G3 + G5, H6, 2 tầng **phần lớn là phản chiếu phiếu**, không phải 3 ý kiến độc lập → theo C4 ("hai nguồn cùng ý ≠ đúng") **trọng số thấp**. Đóng góp độc lập thật (không có trong phiếu): Copilot Q1 (c) "Is there X? = tìm bằng chứng cho X" · Grok "ignore measuring tools" + mâu thuẫn tự thân về số đo · các chỗ hai AI **sai** (anchor, 85–90 %) cũng là độc lập. Không nguồn nào dẫn link / tài liệu ngoài (0 `http`), không ai phân tích H3 (Grounding DINO / OWLv2 / YOLO-World) dù phiếu liệt kê.
**(5) [v0.20] GPT vòng 2:** nhận **nguyên phiếu v0.7** (Andy chưa chọn phiếu trung tính) → cùng điều kiện với Copilot / Grok, **không phải nguồn kiểm độc lập**. Dấu hiệu theo phiếu: chọn đúng "G3 + G5, G1 mốc" (§1.4 "Đang nghiêng về") · Q0 "tiếp tục, đổi trọng tâm" (I7) · luật duyệt Q11 lặp gợi ý Q11 (b) · Q12 (b)(d) trả đúng cách chia phiếu gợi. **Đổi lập trường so với GPT vòng 1** (model nền trước: không → có) sau khi đọc phiếu nghiêng → không tính là bằng chứng mới cho H6. Ý **độc lập** (không có trong phiếu): máy đo cỡ (Nhóm B) · gold tầng hình học · "11 / 20 không phải trần" · 4 loại bất định · alpha / kappa · crossover · cổng hình học · ISO 704 · NIST 2019 · cửa sổ chồng lấn · lượt 2 có ảnh gốc · tên gold trung thực. Chỗ GPT **phản biện phiếu** (độc lập): lập luận "model mang chuẩn chuyên gia" chỉ đúng trong miền đã thấy · "không tối ưu GPT vô thời hạn".
**(4) Hệ quả:** quyết định §4.5 phải dựa vào **số đo** (N1, N4), không dựa vào đồng thuận. **Đề xuất cho GPT vòng 2** (Andy quyết): gửi **bản phiếu trung tính** — bỏ §1.2 I7, câu "Đang nghiêng về", và phần gợi đáp án trong Q11 (b)(c), Q12 (b)(d) — để có một nguồn kiểm độc lập; hoặc gửi nguyên phiếu để so cùng điều kiện với 2 AI kia.

## 4. Phương án tốt nhất (tối ưu) + kế hoạch thử nghiệm đề xuất
### 4.0 PHƯƠNG ÁN TỐI ƯU — BẢN GỌN (v0.8, Andy #303 "viết báo cáo tối ưu")
> **Trạng thái: phương án TẠM, chưa kết luận** (#293 — chờ GPT vòng 2 + số đo). Mọi chỗ đã sửa ở các bản trước (v0.2–v0.7) đã áp vào bản gọn này; chi tiết + bằng chứng ở §4.1–§4.10.

**A. Một câu.** Giữ S1–S8 và lưu đồ James; đo riêng **tìm vùng** và **gọi tên**; gọi tên bằng **thuộc tính nhìn thấy + luật** (GPT không đặt tên); tìm vùng bằng **cắt dải cáp ×2 + prompt trung tính**, sau này hợp với **model nền Hydro** khi nó qua cổng; đường găng là **gold LineVue**.

**B. Năm điều đã rõ (có số)**
| # | Điều | Số | Nguồn |
|---|---|---|---|
| B1 | Nút thắt LineVue là **tìm vùng** | cả chuỗi đúng chỗ + đúng tên 8 %; **77 % vết mất ở bước tìm**; GPT tốt nhất R 0,31 | phiếu D5, A3 |
| B2 | Cắt dải cáp + ×2 **giúp GPT**, **không giúp Qwen** tìm box | GPT 0,26 → 0,44 · Qwen 4B 0,010 → 0,013 (box cả khung) | LVL-EXP-038, 040 (§4.10) |
| B3 | Hỏi **từng lớp** → đồng ý giả | F1 0,69 → 0,20; Qwen precision 0,60–0,66 (hỏi 1 lần) vs 0,13–0,17 (hỏi 7 lần) | phiếu B2, Hc2 |
| B4 | Tên tự do GPT **không quy được** về 7 lớp bằng bảng từ | 4 / 43 – 28 / 51; "gouge" = 17 crushed + 10 long scratch | phiếu B6 |
| B5 | Model Hydro **yếu đúng ở lớp đông LineVue** | crushed 0,55 (~0,35 theo vết) · long scratch 0,18 · ≈ 69 % vết LineVue thuộc 2 lớp này | LVL-EXP-010, 013; phiếu §1.2 (§4.6 P2) |

**C. Phương án — 4 phần**
| Phần | Làm gì | Vì sao | Chi tiết |
|---|---|---|---|
| **C1 Tìm vùng** (ưu tiên 1 cho LineVue) | GPT: cắt dải cáp lấp đầy khung đầu vào (~×2) + prompt trung tính; Qwen chỉ tìm **dải cáp** + **xác minh** vùng; về sau **hợp nguồn** GPT ∪ model nền, mỗi box ghi `proposal_source` | B1, B2 | §4.2 lượt 1 · §4.10 |
| **C2 Gọi tên** (G5) | lượt 2 trên crop: GPT trả **T1–T11 thuộc tính** (`yes` / `no` / `unclear`, cỡ so thô theo sợi), **không có 7 tên lớp trong prompt** → luật suy lớp + **luật 7 cặp** → `uncertain` khi không tách được; từ điển chỉ phủ quyết, từ lạ không phủ quyết; bỏ phiếu 3 lượt + qua khung; mức không giao GPT; vùng `uncertain` → người chọn trong CVAT | B3, B4; 4 / 7 cặp tách được bằng số đo chuyên gia | §4.7 · §4.8 |
| **C3 Model nền Hydro** | ưu tiên đầu tư; gọi đúng **`ZERO_SHOT_PRETRAINED`**; train 5-fold trên Hydro đã chuẩn hoá (che thước, tô nền, cỡ sợi QĐ 14); 2 đầu ra (`defect` + 7 lớp); chỉ làm nguồn nháp khi qua **SRS-S1-003 / S1-004** (giờ người −20 %, không giảm recall lớp trọng yếu); ở crushed / long scratch dùng C2 làm ý kiến thứ hai; không tự nhận nháp | B5; chưa có số chuyển miền | §4.1 · §4.6 |
| **C4 Thước + chuẩn** | 3 chỉ số (tìm vùng · gọi tên trên vùng đúng · cả chuỗi) · 2 tầng (Hydro tầng 2 = chuẩn chuyên gia; LineVue tầng 2 = đồng thuận Andy) · mốc lớp đông nhất + 3 lớp đông nhất · đo công người đủ loại sửa · `uncertain` bắt buộc · lớp < ~30 vết → chưa đủ · từ điển chỉ dựng từ fold train | GPT vòng 1 + 3 nguồn | §4.3 · §4.4 · §4.8.3 |

**D. Thứ tự làm**
| Bước | Việc | Ai | Chặn bởi |
|---|---|---|---|
| D1 | **FID-002 gold LineVue** (cỡ mẫu, 2 video giữ riêng, vẽ mù) — **đường găng** | Andy quyết + vẽ; Claude viết FID | khoá bộ lớp + pilot (ALN-044) |
| D2 | **N1** gọi tên trên box chuyên gia Hydro: M0 mốc · M1 enum 7 lớp (cách GPT) · **M2 thuộc tính + luật** · M2b + hard negative · M3 + từ điển + bỏ phiếu (~2–3 USD) | Claude (Andy cấp đường gọi GPT) | README EXP + FID-014 v0.2 duyệt |
| D3 | **N2** tìm vùng GPT trên Hydro: prompt cũ / trung tính / + cắt ×2 / + cắt ×2 + tô nền (~1 USD) · **N7** SAM 3 exemplar (local) | Claude | README EXP |
| D4 | ALN-042 (FID-006) → ALN-036 (FID-003 chuẩn hoá Hydro) → FID-011 + EXP-004 (model nền 5-fold) | Claude | Andy cho làm |
| D5 | Khi có gold LineVue: **N4** chuyển miền model nền · **N5** công người (cổng S1-004) · **N6** = N1 trên LineVue (QĐ 171) | Claude + Andy | D1, D4 |

**E. Không làm / không hứa**
Không hứa khách "zero-shot đúng 7 lớp" · không gọi tên bằng ảnh mẫu (SRS-S1-005) · không dùng checkpoint baseline A (QĐ 12) · không thêm lớp `other` (QĐ 18) · không hỏi GPT từng lớp · không để chữ tự do thành nhãn · không đầu tư thêm cắt / zoom cho Qwen tìm box · không chốt bằng đồng thuận AI (§3a) — chốt bằng N1 / N4 / N5.

**F. Andy cần quyết (gộp §4.5)**
1. QĐ G5 (C2) → cho viết FID-014 v0.2 — **[Andy #306 đồng ý hướng: card 7 luật + trường mới + `suggested_class`; QĐ chính thức khi kết luận]** · 2. QĐ H6 có cổng (C3) theo S1-003 / S1-004 · 3. cho chạy N1 + N2 + N7, chốt tiêu chí ĐẠT trước · 4. FID-002: cỡ mẫu + 2 video · 5. GPT vòng 2 nhận phiếu trung tính hay nguyên phiếu · 6. ghi CA cho 2 lỗi trích số (CONS-023 R12, CONS-025 Hb3).

**G. Độ tin cậy:** C1 cắt ×2 cho GPT — **cao** · C2 tên nhất quán do cấu trúc — **cao**; C2 đúng hơn GPT chọn thẳng — **thấp** (chưa đo) · C3 chuyển miền — **thấp** (chưa có số, B5 bất lợi) · C4 — **cao** (4 nguồn cùng khung, có số làm mốc). **Thiên lệch:** Claude soạn phiếu (§3a).

Vì sao đây là tối ưu (dựa trên §3):
1. **Câu chính (vì sao tên trôi) đã có lời giải thích chung của 3 nguồn**: GPT mô tả bề ngoài bằng chữ tự do; lớp Hydro định nghĩa bằng cơ chế + ngưỡng thị giác. Sửa đúng chỗ = **đổi thứ GPT phải xuất ra**: từ *tên* (không ràng buộc) sang *thuộc tính* (ràng buộc, kiểm được). Từ điển đồng nghĩa một mình không đủ (B6: "gouge" = 17 crushed + 10 long scratch) — thuộc tính phân xử được chỗ đó.
2. **Phát hiện riêng của Claude khi rà (V0):** bảng S1 chuyên gia ([hydro7_manifest.yaml](../../../configs/taxonomy/hydro7_manifest.yaml)) **chỉ định nghĩa mức** (light / important, partial / complete…), **không định nghĩa lớp**. Nếu "class card nguyên văn chuyên gia" ở B3 là chữ này, model được cho **ngưỡng mức** mà không có **dấu hiệu nhận lớp** → có thể là một phần lý do B3 không giúp (V3). Dấu hiệu nhận lớp phải lấy từ bảng phân biệt đo trên Hydro (ALN-REF-011 §2) — đúng chất liệu cho G5.
3. **Đo trên Hydro trước** cắt được vòng "thử nhiều, không kết luận": Hydro có nhãn chuyên gia (thước tầng 2 thật, không phải thước của người không chuyên), là dữ liệu công khai (GPT được dùng — QĐ 171 chỉ là ngoại lệ LineVue), fold đã khoá (S2), anchor lấy từ phía train. Vài USD là có câu trả lời "G5 có làm tên nhất quán + đúng hơn không".
4. **Model nền là trục nhưng có cổng**: cả 3 nguồn nghiêng H6, cả 3 thừa nhận transfer chưa có số; He1 (sửa nháp chậm hơn vẽ) là phản ví dụ thật. Cổng đo biến ý kiến thành quyết định.

### 4.1 PHẦN 1 + 2 — chiến lược (Q0, Q8, Q11, Q13)
| Trục | Vai trò | Khi nào dùng | Bước pipeline |
|---|---|---|---|
| **A. Model nền Hydro → H6** | sản xuất: model vẽ nháp theo chuẩn chuyên gia → người sửa trong luật hẹp → train lại | **sau cổng H6** | bước 10 (Stage 2, FID-011) — đo transfer ở EXP-004 |
| **B. GPT tìm vùng + G5 gọi tên** | cold start + nguồn nháp thứ hai; gợi ý lớp cho người duyệt | ngay trên Hydro; LineVue khi Andy cho gửi ảnh (QĐ 171) | bước 2 (khai báo lớp = từ điển + card, FID-014) · bước 6 (J03, FID-008) |
| **C. Thước chung** | 3 năng lực · 2 tầng · nhất quán · công người | mọi EXP | FID-000 (hợp đồng đo) + FID-002 (gold LineVue) |

**[v0.2] Cổng này đã có trong SRS — không phải yêu cầu mới:** SRS-S1-003 (model nền làm nguồn nháp **chỉ khi qua cổng LineVue** trên gold dự án; không qua → người tự gán) + SRS-S1-004 (nguồn nháp mặc định quyết bằng thí nghiệm vẽ tay / C, luật **giờ người −20 % và không giảm recall lớp trọng yếu**, ghi trước). Dòng dưới chỉ là cách đo cụ thể; số chốt theo S1-004.
**Cổng H6 (đề xuất, Andy chốt số trước khi đo):** trên gold LineVue nhỏ vẽ mù (FID-002) — (1) model nền Hydro chuyển thẳng: recall tầng 1 (ghép 1–1, IoU 0,5; báo phụ ghép tâm) với KTC; (2) micro-pilot công người cặp theo độ khó: sửa nháp vs vẽ tay (EXP-006; dạng 6 ảnh như LVL-RPT-032 đề xuất 5) — **ĐẠT khi phút / vết sửa nháp < vẽ tay** và vết bỏ sót không tăng. Không ĐẠT → trục B làm nháp lô đầu (H4: GPT cắt dải ×2) + người vẽ theo chuẩn → train → đo lại cổng sau mỗi lô.
**Không auto-accept** nháp tới khi precision **theo lớp** trên gold đạt ngưỡng chốt trước (Copilot + Grok + Claude cùng ý).

### 4.2 Gọi tên nhất quán — thiết kế G5 cụ thể (Q1–Q6, Q12)
**Lượt 1 — tìm vùng** (G1 / mở, giữ precision B1): ảnh **cắt dải cáp ×2** (A3); prompt trung tính, bỏ câu tự hạn chế (A6); không hỏi lớp.
> You are inspecting one image of an overhead power cable. Only consider the cable itself; ignore the background, clamps, bolts, support hardware and measuring tools. List every visible defect region on the cable, including small or light ones; images usually contain several defects. Return JSON only: {"regions": [{"box_2d": [x1, y1, x2, y2], "note": "<= 5 words"}]}.

**Lượt 2 — mô tả thuộc tính trên từng vùng** (crop có lề ngữ cảnh, vùng đóng khung đỏ). **Thuộc tính trước, không hỏi tên lớp** (tránh chọn lớp rồi hợp lý hoá — điểm yếu prompt Grok). Mỗi thuộc tính chỉ nhận `yes` / `no` / `unclear`, hoặc so sánh thô — **không số đo bề rộng sợi** (3 nguồn cùng ý: số đo kém tin).

| Mã | Thuộc tính (câu hỏi cho model, tiếng Anh trong prompt) | Giá trị | Dấu hiệu cho lớp |
|---|---|---|---|
| T1 | gap between adjacent strands | yes / no / unclear | spaced |
| T2 | lower layer of strands visible through the gap | yes / no / unclear | spaced (mức important) |
| T3 | cut strand end, or strand sticking out of the cable | yes / no / unclear | broken |
| T4 | one strand leaves its normal helical path (bulges / kinks) | yes / no / unclear | bent |
| T5 | foreign material on top of the strands, strand shape intact underneath | yes / no / unclear | deposit |
| T6 | strands fused together / melted or beaded metal | yes / no / unclear | welded |
| T7 | strand surface flattened or dented (shape deformed) | yes / no / unclear | crushed |
| T8 | thin line or groove along the strand direction | yes / no / unclear | long scratch |
| T9 | extent along the cable | short (≈ a few strand widths) / long (many strand widths) / unclear | crushed (2,4–3,6 sợi) ↔ long scratch (18,8–23,1) — chênh ~6× nên so thô được (số: ALN-REF-011 §2, Hydro) |
| T10 | confined to one strand / spans several strands | one / several / unclear | broken partial gói trong 1 sợi ↔ crushed rộng hơn |
| T11 | out of scope: rust, paint, shadow, reflection, vegetation, hardware | yes / no | cờ `out_of_scope`, không thành lớp (QĐ 18) |
| — | `free_text` (≤ 10 từ) + `evidence` | chữ | chỉ để đối chiếu từ điển |

**Luật suy ra lớp (bảng cố định, có phiên bản như manifest — V3, chốt khi viết FID-014 v0.2):**
1. T11 = yes → `out_of_scope`.
2. Đúng **một** dấu hiệu chính (T1, T3, T4, T5, T6, T7, T8) = yes → lớp đó. **[sửa v0.4 — REF-011 §1:** broken **partial** = "sợi biến dạng nhưng còn nối" → **không cần** đầu đứt; T3 một mình bỏ sót broken partial. Thêm: tổn thương **gói trong 1 sợi** (T10 = one) + biến dạng → broken; T7 + T10 = several → crushed. Bảng đầy đủ ở §4.7.**]**
3. Nhiều dấu hiệu → luật cặp: **T7 + T8** → T9 (short → crushed · long → long scratch · unclear → `uncertain`) · **T5 + T6** → "strand shape intact underneath" (T5 đúng nghĩa → deposit · không → welded) · **T1 + T4** (bent ↔ spaced) → **`uncertain`** (chưa có luật chuyên gia — phiếu G5) · cặp khác → `uncertain`.
4. Không dấu hiệu nào = yes → `uncertain`.
5. **Đường thứ hai:** `free_text` qua từ điển (tên chuẩn · đồng nghĩa · từ mơ hồ). Từ đồng nghĩa trỏ **một tập ứng viên**, từ mơ hồ ("gouge", "abrasion") trỏ nhiều lớp. Lớp từ luật **không nằm trong** tập ứng viên → `uncertain`.
6. **Bỏ phiếu:** 3 lượt cùng crop + mọi khung của cùng vết (nhóm vết Hydro, FID-007 §3.2) — đa số ≥ 2 / 3 → nhận; không → `uncertain` (D4: bỏ phiếu qua khung đưa bộ gọi tên ảnh mẫu lên đúng 0,89 trên 83 % vết — bộ khác, cùng nguyên lý).
7. ~~**Anchor = tie-breaker**: vùng `uncertain` → DINOv2 / kNN gợi top-3 cho người~~ **[sửa v0.2 — trái SRS-S1-005: không gọi tên bằng ảnh mẫu, LVL QĐ 157 dừng đầu tư]** Vùng `uncertain` → **người chọn lớp khi sửa trong CVAT** hoặc model đa lớp đã train (S1-005). Ảnh mẫu chỉ còn vai minh hoạ trong class card cho người / cho lượt 2 GPT (đo được ở N1), không thành bộ gọi tên riêng.
8. **Mức (severity) không giao GPT** ở vòng này — ngưỡng 1/3 sợi, 1 sợi là số đo (kém tin); người / model nền gán.

**Class card cho model** (Q3): ≤ 4 dòng / lớp, tiếng Anh: dấu hiệu nhìn thấy (= các T ở trên) · dấu phân biệt với lớp hay nhầm · "not this class when …" bằng dấu hiệu, không bằng tên lớp. Bản đầy đủ (mức, luật vẽ) chỉ cho người. Card + bảng thuộc tính + luật + từ điển = **một tệp có phiên bản** (cùng cơ chế sha như `hydro7_manifest.yaml`) — đây là nội dung "Define class: type · anchors · prompts" của J01.

### 4.3 Kế hoạch thử nghiệm (tiêu chí Andy chốt trước; mã EXP cấp khi viết README)
| # | Thí nghiệm | Dữ liệu / đơn vị | Nhánh so | Chỉ số | Chi phí (GPT ~5 USD / 750 lượt, phiếu Hc5) |
|---|---|---|---|---|---|
| **N1** (làm trước) | **Gọi tên trên box chuyên gia Hydro** — tách sạch "gọi tên" khỏi "tìm" | Hydro, box chuyên gia, **1 fold** chấm, anchor / ví dụ từ fold train; pilot **10 vết độc lập / lớp = 70 vết** (bent có thể ít — báo `chưa đủ`) | M0 lớp đông nhất + "3 lớp đông nhất" · M1 G2 chọn 1 trong 7 + `uncertain` (enum, card ngắn) · **M2 G5 thuộc tính + luật** · M3 G5 + từ điển + bỏ phiếu 3 lượt · ~~M4 anchor DINOv2 kNN~~ (bỏ v0.2 — SRS-S1-005; số cũ D1 chỉ báo tham chiếu) | top-1 theo lớp + macro trên vùng **không** `uncertain` · **độ phủ** (% không `uncertain`) · ma trận nhầm 3 cặp khó · **nhất quán**: % vết ra cùng lớp qua 3 lượt + qua khung (mốc D4 38 %) · USD / vết | M1, M2 ×1 + M3 ×3 lượt ≈ 70 × 5 = 350 lượt ≈ **2–3 USD** |
| N2 | Tìm vùng GPT: prompt trung tính vs prompt cũ, cắt dải ×2 | Hydro fold chấm (~50 khung) | prompt cũ · trung tính · trung tính + cắt · **+ cắt + tô nền** (v0.7) · **+ cắt + class card trong prompt = GPT T2** (v0.12, Andy #311) | recall / precision tầng 1 (ghép 1–1, IoU 0,5; phụ ghép tâm) · box / ảnh · % ảnh 0 box (mốc A5 1/3) | ~50–150 lượt ≈ 1 USD |
| N3 | Cả chuỗi Hydro: N2 thắng → N1 thắng | cùng fold | so mốc D5 (8 %) | đúng chỗ + đúng tên | ~1–2 USD |
| N4 = EXP-004 | **Transfer model nền Hydro → gold LineVue** (cổng H6 phần 1) | gold LineVue vẽ mù (FID-002) | chuyển thẳng · + lô vết LineVue duyệt (đường học theo vết) | recall tầng 1 + KTC; tầng 2 báo là **đồng thuận với Andy**, không gọi "đúng chuẩn chuyên gia" | GPU local |
| N5 = EXP-006 | Công người: sửa nháp vs vẽ tay (cổng H6 phần 2) | ~6 ảnh cặp theo độ khó | nháp model nền · nháp GPT · vẽ tay | phút / vết · vết bỏ sót | Andy ~30 phút |
| N6 | N1 lặp trên LineVue (khi Andy cho gửi ảnh — QĐ 171) | box gold LineVue | M2 / M3 thắng ở N1 | như N1 | ~2 USD |
| **N7** (v0.3, ý GPT vòng 1) | **SAM 3 exemplar — anchor để TÌM vùng** (không gọi tên → không vướng SRS-S1-005) | Hydro fold chấm; exemplar từ fold train, có hard negative + ảnh sạch | text prompt · exemplar 1 / lớp · 3–5 / lớp | recall / precision tầng 1 theo lớp · FP trên ảnh sạch · VRAM / giây trên GPU 6 GB | local (SAM 3 có trong `models/sam3`) |
| **N8** (v0.14, Andy #314 — X1 §4.15) | **Open-vocabulary detector** (text + truy vấn bằng ảnh mẫu) — tìm vùng không train | Hydro fold chấm; ảnh mẫu từ fold train | text prompt · truy vấn bằng ảnh 1 / lớp · 3–5 / lớp | Metric A (tầng 1, không xét lớp) · FP / ảnh sạch · VRAM / giây trên GPU 6 GB; **dừng nếu thua N2 (GPT cắt ×2)** | local, 0 USD (model chọn khi viết README, licence kiểm trước) |
**[v0.3] Bổ sung từ GPT vòng 1 cho mọi N:** mốc **majority + fixed top-3** bắt buộc ở bài gọi tên · mỗi box ghi `proposal_source` (nối module `provenance`) · N5 đo đủ: giờ vẽ / sửa, box xoá / chỉnh / thêm / sai lớp, vết bỏ sót, % ảnh nháp vô ích · báo theo lớp + video, KTC 95 % theo đơn vị độc lập, INCONCLUSIVE khi thiếu.

**Tiêu chí ĐẠT gợi ý cho N1** (Andy chốt): nhánh G5 thắng khi (a) top-1 macro trên vùng không `uncertain` hơn M0 và M1 với KTC chênh không chứa 0, **và** (b) nhất quán qua 3 lượt ≥ một ngưỡng chốt trước (mốc hiện có D4 38 %), **và** (c) độ phủ ≥ một ngưỡng chốt trước (gọi tên mà 90 % `uncertain` thì người vẫn phải làm). So với **trần người**: Andy khớp chuyên gia 11 / 20 (F2) — báo cạnh, không làm tiêu chí.
**Chặn rò:** anchor / ví dụ chỉ từ fold train; không tên tệp trong prompt (S3); gold LineVue không bao giờ chọn cấu hình.

### 4.4 Gold / chuẩn + luật duyệt (Q9, Q11 b–c)
- **Chấm 2 tầng**, tầng 1 là số chính. Tầng 2 có **hai nghĩa khác nhau phải ghi rõ**: trên Hydro = đúng chuẩn chuyên gia · trên LineVue = đồng thuận với người vẽ gold (Andy). Không gọi số LineVue tầng 2 là "độ chính xác chuẩn chuyên gia".
- Gold LineVue: vẽ mù, có `uncertain`, **vẽ lặp ~10 ảnh sau ≥ 1 ngày** đo tự nhất quán; lớp < ~30 vết độc lập → `chưa đủ kết luận`.
- **Luật duyệt H6** (Grok Q11 b + G5): chỉ xoá / thêm / sửa hình box tự do; **đổi lớp** chỉ khi thuộc tính khớp luật §4.2 (ghi thuộc tính làm lý do), không thì `uncertain`; log mọi lần đổi lớp; thêm vết bỏ sót → lớp do người chọn theo luật thuộc tính hoặc `uncertain` ~~lấy từ gợi ý top-3~~ (sửa v0.8 — gợi ý top-3 từ ảnh mẫu trái SRS-S1-005).
- Khách mới (Q10): cùng miền → model nền + chuẩn hoá ảnh + gold nhỏ + vòng sửa; khác miền → giữ khung (manifest có phiên bản, từ điển thuộc tính, gold, chặn rò, thước 2 tầng, pipeline), làm lại taxonomy, card, từ điển, model; khách đưa định nghĩa lớp + ảnh mẫu + chấp nhận gold nhỏ.

### 4.6 Phân tích sâu (Andy #292): "Hydro-trained foundation detector" có nên đặt **trước** Prompt + Anchor không — và tối ưu hiện nay thế nào
**Nguồn ý:** Copilot dòng 133–144 ("Tôi sẽ KHÔNG đặt Prompt + Anchor làm trung tâm … đặt Hydro-trained foundation detector làm trung tâm"). Grok Q13 cùng ý nhưng có điều kiện "đo transfer trước". Mọi số dưới đây là V0 (Claude đọc tệp ở cột Nguồn), trừ chỗ ghi V3.

**4.6.1 "Đặt trước" có hai nghĩa — phải tách ra:**
- **(a) Thứ tự trong lưu đồ:** model nền chạy **thay** bước J01 (khai báo lớp) / J03 (VLM tìm vật) ở cold start.
- **(b) Ưu tiên đầu tư + vai trò:** model nền là **ứng viên nguồn nháp chính** và nguồn gọi tên cho miền cáp điện; prompt + anchor vẫn chạy, nhưng không còn là chỗ dồn công tối ưu.

**4.6.2 Lý do NÊN (bằng chứng)**
| # | Lý do | Số | Nguồn | Sức nặng |
|---|---|---|---|---|
| L1 | **Tên nhất quán do cấu trúc**: detector chỉ xuất được 7 mã lớp → hiện tượng "trôi từ" (câu chính phiếu CONS-025) không thể xảy ra | Hydro, train đủ, gold 289 khung: welded 0,89 · spaced 0,83 · broken 0,75 · deposit 0,62 · crushed 0,55 · long scratch 0,18 · bent 0,00; gộp có lớp 0,64–0,66 · so GPT: quy tên về 7 lớp 4 / 43 – 28 / 51 (B6), cả chuỗi đúng chỗ + đúng tên **8 %** (D5) | LVL-EXP-010 dòng 15; phiếu B6, D5 | **cao** — nhưng "nhất quán qua khung" của detector **chưa đo** (V3) |
| L2 | **Mang chuẩn chuyên gia**: học từ nhãn chuyên gia Hydro, không từ người không chuyên | người vẽ gold khớp lớp chuyên gia 11 / 20 (F2); chuyên gia cần ≥ 4 người, 5 vòng (F1) | phiếu F1, F2 | cao (lập luận) — chỉ đúng **trong phân bố đã thấy** (Grok Q11 a) |
| L3 | **Chạy local, không gửi ảnh khách**: đề bài "GPT only if data is public"; VLM local (Qwen) hỏng ở việc tìm | Qwen F1 0,01–0,19, nháp 65–96 % là box cả ảnh | SRS-CS-004 (SL1 bước 3); phiếu A9, Hc3 | **cao** — với dữ liệu khách, detector đã train là **ứng viên local duy nhất có số** |
| L4 | **Rẻ, nhanh** | GPU 6 GB, VRAM 2,6–3,5 GB, ~5 phút / lần train pilot; không tốn USD / ảnh | phiếu Hb5 | vừa |
| L5 | **Tìm vùng trong miền tốt hơn GPT khi đủ nhãn** | RF-DETR 1 lớp train đủ 2.418 box: F1 80,6 % vs GPT Astra 72,1 % | phiếu A1, E1 | vừa (chỉ trong miền Hydro) |
| L6 | **Đã có trong yêu cầu** — không phải quyết định mới | QĐ 4 (gộp train model nền) · SRS-DATA-013 · SRS-S1-003 (nguồn nháp khi qua cổng) · S1-004 (phân xử giờ người) · S1-005 (tên từ danh sách cố định / model đa lớp) | `docs/iso/SRS.md`; PROJECT_STATUS QĐ 4 | cao |

**4.6.3 Phản biện — vì sao CHƯA được coi là thắng**
| # | Phản biện | Số | Nguồn | Sức nặng |
|---|---|---|---|---|
| P1 | **Chưa có một số nào Hydro → LineVue** | — | phiếu I2; Copilot Q11, Grok Q0 tự thừa nhận | **rất cao** |
| P2 | **Lớp chiếm đa số LineVue lại là lớp model Hydro yếu nhất**: crushed ~39 % + long scratch ~30 % ≈ **69 %** vết LineVue rơi vào 2 lớp có F1 0,55 và 0,18 (học theo số vết: crushed dừng ~0,35); bent = 0 mọi mức | như bên trái | phiếu §1.2 đầu (phân bố), F6; LVL-EXP-010 dòng 15, 55; LVL-EXP-013 dòng 73 | **rất cao** — lợi thế L1 mất đúng chỗ LineVue cần |
| P3 | **Khoảng cách miền**: Hydro phông xanh, cáp ngang, to; LineVue hiện trường, dọc / nghiêng, vết 13–19 px | RF-DETR cả ảnh 512 px trên LineVue: R 0,09 (vết 13 px còn ~3,5 px) | phiếu Ha5, He3 | cao |
| P4 | **Ít nhãn thì detector ≈ GPT zero-shot** | GPT Astra 72,1 % ≈ RF-DETR train 44 box / lớp | phiếu A1 | vừa — lợi thế cần nhiều nhãn chuyên gia (Hydro có), không có ở khách mới |
| P5 | **Số "ít mẫu là đủ" trong phiếu lạc quan**: Hb3 "long scratch / welded / deposit ≥ 0,7 từ ~5 vết" đo trên **train-val nhỏ** (long scratch 14 nhãn, ngưỡng chọn trên chính train-val); trên gold thật long scratch **0,18** | — | LVL-EXP-013 dòng 73, 80 vs LVL-EXP-010 dòng 15 | cao — Copilot Q8 "~10 vết / lớp đã có ích" dựa vào số này → **sai sót phiếu CONS-025 Hb3** (thiếu giới hạn), ghi §6 |
| P6 | **Khác miền** (lò hơi, thiết bị): model nền Hydro không dùng được; đề bài bắt buộc khai báo lớp | — | SRS-CS-001 (SL1 bước 1); 3 nguồn Q10 | cao — prompt + anchor **không bỏ được** |
| P7 | **Nháp kém làm người chậm hơn vẽ tay** | lô thật 20 ảnh nháp Qwen → 45 phút, sửa chậm hơn vẽ | phiếu He1 | vừa — nháp model nền phải qua S1-004 (giờ người) |
| P8 | **Lệch lưu đồ James**: Stage 2 (train model) vốn đến **sau** khi có nhãn của khách; model train sẵn ở Stage 0 là lệch | — | slide 2; QĐ 4 "lệch có chủ đích", James xác nhận sau (PA-004) | thấp — đã được Andy duyệt |

**4.6.4 Kết luận**
- **Nghĩa (a) — KHÔNG.** Đề bài và SRS-CS-001 bắt buộc khai báo lớp (J01); model nền chỉ được làm nguồn nháp **sau** cổng LineVue (S1-003), mà cổng cần gold LineVue (J02) → về thời gian, prompt + VLM vẫn chạy trước ở cold start; ở miền mới nó là đường duy nhất (P6).
- **Nghĩa (b) — CÓ, cho miền cáp điện, với điều kiện.** Ưu tiên công: model nền > tinh chỉnh prompt thêm (L1, L3, L6). Nhưng **chưa được gọi là phương án thắng** tới khi có số transfer (P1); và vì P2, model nền **một mình** không giải được LineVue → **G5 (thuộc tính) vẫn cần, đúng ở cặp crushed ↔ long scratch** (thuộc tính T7 / T8 / T9 phân xử đúng cặp này).
- Câu đúng để nói: **"Prompt + anchor = khai báo lớp + nháp cold start + miền mới. Model nền Hydro = ứng viên nguồn nháp chính cho miền cáp — thắng hay không do cổng S1-003 / S1-004 quyết."** · Độ tin cậy: **vừa** (đổi khi có N4).
- **[v0.3] Gọi đúng tên chế độ (GPT vòng 1 P0-1):** model nền Hydro chạy trên LineVue = **`ZERO_SHOT_PRETRAINED`** (đã train nguồn khác, chưa train khách) — khác `ZERO_SHOT_PROMPT` (chỉ prompt + anchor) và `FEW_SHOT_ADAPTED` (đã hiệu chỉnh bằng nhãn khách). Mọi số báo cáo phải ghi chế độ, để không ai hiểu "model nền Hydro đạt X" là "zero-shot đạt X".
- **[v0.3] Bất đồng phải giữ:** GPT vòng 1 (viết trước các hướng nghiêng của phiếu vòng 2) **không** đặt model nền trước — giữ Phương án 1, Stage 2 train riêng khách. Ba nguồn vòng 2 đồng ý "model nền trước" nhưng phần lớn phản chiếu phiếu (§3a) → câu "đặt trước" chỉ được chốt bằng N4 / S1-004.

**4.6.5 Tối ưu hiện nay — thứ tự làm**
| # | Việc | Vì sao (gắn P / L) | Ở đâu | Trạng thái |
|---|---|---|---|---|
| O1 | **Gold LineVue nhỏ vẽ mù = đường găng.** Không có nó thì không đo được cổng nào | P1 | FID-002 (chưa viết) · bước 5 · QĐ 22 B3 "FID-002 song song" | chưa viết; Andy vẽ sau khoá bộ lớp + pilot (ALN-044 T11) |
| O2 | **Chuẩn hoá ảnh Hydro trước khi train**: che thước, tô nền phông xanh — để model không học "nền xanh = cáp" | P3 | FID-003 APPROVED · ALN-036 · QĐ 36 (che thước trước lần train đầu) | To Do |
| O3 | **Train theo 5-fold đã khoá**: 5 model, mỗi model chấm fold của nó → số trong miền không rò; model train toàn Hydro chỉ dùng để đo LineVue | L1 / P1 | FID-001 (chia đã khoá) · FID-011 (chưa viết) · EXP-004 nhánh B4 (QĐ 22) | chờ FID-006 code (ALN-042) |
| O4 | **Ô dải cáp ở độ phân giải gốc** cho LineVue; **chuẩn hoá tỉ lệ theo bề rộng sợi** (đưa sợi Hydro và LineVue về cùng số px) | P3 (He3 R 0,09 cả ảnh; ô dải cáp 0,49 — LVL-RPT-032 dòng 97–99) | FID-003 phần LineVue · EXP-015 | ô dải: có số V2; tỉ lệ theo sợi: ~~**V3** — ý mới~~ **[sửa v0.7] đã có trong yêu cầu**: SRS-DATA-006 + QĐ 14 (sợi Hydro 36–38 px · LineVue 72–78 px; mặc định sợi ≈ 75 px; "train và chạy thật cùng tỉ lệ") — chưa code |
| O5 | **Hai đầu ra**: 1 lớp `defect` (tầng 1 — dùng cho cổng) + 7 lớp (tầng 2) | P2 (không xét lớp 0,70 vs có lớp 0,64 — LVL-EXP-010) | FID-011 · hợp đồng đo FID-000 | thiết kế |
| O6 | **Lớp yếu**: long scratch box quá rộng, mask rời (LVL-EXP-010 dòng 58) → luật vẽ box dài mảnh (FID-007 policy) + G5 T7 / T8 / T9 làm ý kiến thứ hai; model ra crushed / long scratch mà G5 lệch → `uncertain`; bent → mặc định `uncertain` tới khi có dữ liệu | P2 | FID-007 · FID-014 v0.2 | V3 |
| O7 | **Đo đúng thứ tự**: (i) EXP-004 B4 train ngắn chỉ Hydro → (ii) chuyển thẳng trên gold LineVue tầng 1 → (iii) S1-004 giờ người (vẽ tay vs nháp model nền) → (iv) đường học theo **vết** LineVue đã duyệt | P1, P7 | EXP-004 · EXP-006 | chưa viết README |
| O8 | **Không tự nhận nháp**; luật duyệt §4.4 (đổi lớp chỉ khi thuộc tính khớp luật) | L2 (giữ chuẩn chuyên gia) | FID-009 / FID-011 | thiết kế |
| O9 | **Không đi tắt bằng checkpoint cũ**: `models/baseline_a_lvl_exp056` train trên nhãn LineVue v1.5 → cấm làm nguồn nháp (QĐ 12); checkpoint Hydro của LVL / Auto_Label chia khác fold AutoLine → rò khi chấm Hydro → **train mới** | S2 / S3 | QĐ 12; SRS-CS-003 | — |

**Việc Claude làm được ngay khi Andy cho:** ALN-042 (code FID-006) → ALN-036 (FID-003 chuẩn hoá Hydro) → viết FID-011 + README EXP-004 nhánh B4. Song song Andy: FID-002 (gold LineVue) cần Andy quyết cỡ mẫu + 2 video giữ riêng.

### 4.7 Q3 trong thiết kế G5 — class card tối ưu thế nào (Andy #298, phân tích tạm — chưa kết luận, #293)
> **Tóm tắt (Andy #299 "viết vào báo cáo"):**
> - 4 nguồn cùng ý: card **ngắn · dấu hiệu nhìn thấy · có loại trừ · có `uncertain` · không ngưỡng pixel · bản người tách bản model** — nhưng cả 4 vẫn viết card **theo lớp**.
> - Với G5 (GPT không chọn lớp), card gửi GPT phải là **card THUỘC TÍNH** và **không có 7 tên lớp** → không còn tên để trôi hay để "đồng ý giả"; tên chỉ ra sau luật. (V3 — đo ở N1: M1 enum + card lớp vs M2 card thuộc tính + luật.)
> - **3 tầng, 1 tệp có phiên bản:** A card thuộc tính (GPT, T1–T11, mỗi dấu hiệu: nhìn gì · đừng nhầm với gì · khi nào "không rõ") · B card lớp (luật + người: bắt buộc / hỗ trợ / loại trừ, cỡ ĐO, mức S1, từ đồng nghĩa / mơ hồ) · C luật (suy lớp + 7 cặp → `uncertain`).
> - **Luật 7 cặp** (REF-011) = đúng 7 cặp Andy nhầm: **4 cặp tách bằng số đo chuyên gia** (crushed ↔ long scratch, spaced ↔ crushed, deposit ↔ long scratch theo độ dài ~3 vs ~20 sợi; broken ↔ crushed theo "gói 1 sợi / rộng hơn") · 2 cặp chỉ có SUY (broken ↔ bent, deposit ↔ welded) · **bent ↔ spaced chưa có luật → luôn `uncertain`**.
> - **Sửa:** broken **partial** = "sợi biến dạng nhưng còn nối" → không cần đầu đứt (luật cũ §4.2 bỏ sót).
> - **Rủi ro:** vết LineVue 13–19 px GPT có thể nhìn sai dấu hiệu (vẫn phải cắt dải ×2) · luật SUY chưa chuyên gia xác nhận · bỏ tên lớp có thể mất ngữ cảnh → N1 đo **độ đúng từng dấu hiệu**.

**Câu hỏi:** Copilot Q4 / Q12: "GPT trả attributes → rules → class". Khi đó class card viết thế nào?
**Nguồn dữ kiện:** ALN-REF-011 `huong_dan_phan_biet.html` (V0, Claude đọc 2026-10-31): mỗi ý có nhãn **S1** (chữ chuyên gia nguyên văn) · **ĐO** (đo ngược từ nhãn chuyên gia, đơn vị số sợi, trung vị theo lỗi) · **SUY** (Claude suy ra, **chưa chuyên gia xác nhận**). Điểm gốc: *"Hydro không công bố định nghĩa lớp. Bảng S1 chỉ định nghĩa mức, và chuyên gia gán theo hình dạng."*

**4.7.1 Bốn nguồn nói gì về card**
| Nguồn | Độ dài | Trường | Ghi chú |
|---|---|---|---|
| Copilot Q3 | ≤ 5–7 dòng | visual cues · "not this class" · output `class \| uncertain` | không nhét bảng S1 / mức / đoạn văn; "not this class" chỉ ghi **tên** lớp (yếu) |
| Grok Q3 | 3–5 dòng | hình dạng · dấu phân biệt chính · lớp hay nhầm · gợi ý cỡ tương đối | số đo để ở thuộc tính, không ở card |
| GPT vòng 1 §8 | bản model ngắn + bản người đầy đủ | 1 câu định nghĩa · 2–4 dấu hiệu · 1 câu phân biệt lớp gần · 1 câu **"do not infer"** · `uncertain` | không ngưỡng pixel; card **hard negative** (bóng, phản xạ, sợi lành, bẩn nền, clamp / bolt, bị che) |
| Claude §4.2 | ≤ 3–4 dòng | dấu hiệu nhìn thấy · phân biệt · "không phải khi …" bằng dấu hiệu | lấy từ REF-011 |
→ 4 / 4 cùng ý: **ngắn, dấu hiệu nhìn thấy, có loại trừ, có `uncertain`, không ngưỡng pixel, bản người tách bản model.** Nhưng **cả 4 vẫn viết card theo LỚP** — chưa ai rút ra hệ quả của G5.

**4.7.2 Điểm mấu chốt: với G5, card gửi GPT là card THUỘC TÍNH, không phải card LỚP** (V3 — suy luận, phải đo ở N1)
- G5 không cho GPT chọn lớp → GPT cần hiểu **từng dấu hiệu**, không cần hiểu **từng lớp**. Card gửi model = định nghĩa 10 dấu hiệu; card lớp (dấu hiệu nào → lớp nào) nằm ở **luật**, không gửi model.
- **Không đưa 7 tên lớp vào prompt lượt 2** → GPT không thể "đồng ý giả" với một tên (B2) và không bị kéo về từ quen ("abrasion", "gouge" — B5); tên chỉ xuất hiện sau luật. Đây là cách cắt tận gốc cả 3 hiện tượng (b), (c), (d) của Q1.
- Cái giá: mất nhánh "GPT chọn lớp trực tiếp" → giữ nó làm nhánh so M1 (enum 7 lớp + card lớp) trong N1; card thuộc tính là M2.

**4.7.3 Ba tầng — một tệp có phiên bản** (cùng cơ chế sha như `configs/taxonomy/hydro7_manifest.yaml`)
| Tầng | Ai đọc | Nội dung |
|---|---|---|
| **A. Card thuộc tính** | GPT (lượt 2), tiếng Anh | 10 dấu hiệu, mỗi dấu hiệu ≤ 3 dòng: *look for* · *not this* (hard negative) · *unclear when*; **không tên lớp, không số pixel**; cỡ chỉ so thô theo bề rộng sợi |
| **B. Card lớp** | luật + người + báo cáo | tên chuẩn · dấu hiệu **bắt buộc / hỗ trợ / loại trừ** · cỡ điển hình (ĐO) · mức S1 nguyên văn (chỉ người) · cặp dễ lẫn + luật cặp · từ đồng nghĩa · từ mơ hồ · ảnh minh hoạ (chỉ người) · nhãn nguồn S1 / ĐO / SUY từng dòng |
| **C. Luật** | code | bảng suy lớp + luật 7 cặp (dưới) + điều kiện `uncertain` |

**4.7.4 Tầng A — card thuộc tính (bản nháp gửi GPT; chữ trong prompt = tiếng Anh)**
| Mã | Dấu hiệu (look for) | Not this (hard negative) | Unclear when |
|---|---|---|---|
| T1 | a **gap opens between two adjacent strands**; strands stay roughly straight | dark groove that is the normal seam between strands | the seam looks only slightly wider |
| T2 | through the gap, **a lower layer of strands is visible** | shadow inside the seam | lighting hides the bottom |
| T3 | a **cut strand end**, or part of a strand **outside** the cable surface | glare spot on a strand edge | end is out of focus |
| T4 | **one strand leaves its normal helical path** (bulge / kink) while still continuous | perspective curvature of the whole cable | only the outline changes |
| T5 | **material lying on top** of the strands; strand shape intact underneath | dirt on the background; reflection | cannot tell on top vs fused |
| T6 | **strands merged / melted metal**, individual strands lose their outline | deposit sitting on top | strands still identifiable (welded superficial looks like deposit — REF-011 §2) |
| T7 | strand surface **flattened or dented** (shape deformed) | shadow from a clamp | only colour changes |
| T8 | a **thin line or groove along the strand direction** | normal strand edge highlight | very short mark |
| T9 | **extent along the cable** (ordinal): `short` ≈ up to ~5 strand widths · `long` ≈ 10 or more · `unclear` between | — | ngưỡng từ khoảng trống ĐO: crushed dài 2,4–3,6 sợi (p75 light 4,2) vs long scratch 18,8–23,1 (p25 light 12,6) |
| T10 | damage **confined to one strand** vs **spans several strands** | — | ĐO: broken partial / complete 1,7–1,8 × 1,3–1,7 (gói 1 sợi) · crushed 2,4–3,6 × 2,6–3,9 (rộng hơn) |
| T11 | out of scope: rust colour only, paint, shadow, reflection, vegetation, clamp / bolt / hardware, ruler | — | → cờ `out_of_scope`, không thành lớp (QĐ 18) |
Đầu ra lượt 2: JSON **thuộc tính trước** (`T1`…`T11`: `yes` / `no` / `unclear`; T9 `short` / `long` / `unclear`; T10 `one` / `several` / `unclear`) → `evidence` (≤ 10 từ) → `free_text` (≤ 10 từ). **Không có trường lớp** ở nhánh M2.

**4.7.5 Tầng B + C — card lớp và luật (không gửi GPT)**
| Lớp | Bắt buộc | Hỗ trợ | Loại trừ | Cỡ điển hình dài × cao (sợi, ĐO) | Nhãn |
|---|---|---|---|---|---|
| broken strand | T10 = one **và** (T3 **hoặc** biến dạng T7 / T4 trong 1 sợi) | T3 (extracted dài 13,9 × 1,6) | T10 = several → crushed | partial / complete 1,7–1,8 × 1,3–1,7 · extracted 13,9 × 1,6 | S1 + ĐO + SUY |
| welded strand | T6 | — | T5 rõ + sợi dưới nguyên → deposit | 4,4–4,9 × 2,4–3,6 | S1 + ĐO + SUY |
| bent strand | T4 **và** T3 = no | — | T1 rõ → `uncertain` (cặp chưa có luật) | 10,3 × 2,5 (important chỉ 1 lỗi) | S1 + ĐO + SUY |
| long scratch | T8 **và** T9 = long | — | T7 + T9 = short → crushed | 18,8–23,1 × 1,7–5,1 | S1 + ĐO + SUY |
| crushed | T7 **và** T9 = short **và** T10 = several | — | T10 = one → broken | 2,4–3,6 × 2,6–3,9 | S1 + ĐO + SUY |
| spaced strand | T1 | T2 (→ mức important), T9 = long | T4 rõ → `uncertain` | light 13,2 × 3,4 · important 22,3 × 9,1 | S1 + ĐO + SUY |
| deposit | T5 | T9 = short | T6 → xem luật cặp | 5,7 × 2,5–3,8 | S1 + ĐO + SUY |
**Luật 7 cặp (REF-011 §2)** — đúng 7 cặp Andy nhầm ở bài kiểm 20 box (9 câu: broken ↔ crushed 2 · bent ↔ spaced 2 · deposit ↔ long scratch 1 · deposit ↔ welded 1 · broken ↔ bent 1 · spaced ↔ crushed 1 · crushed ↔ long scratch 1):
| Cặp | Tách bằng | Loại bằng chứng | Không tách được → |
|---|---|---|---|
| crushed ↔ long scratch | T9 (short / long) | **ĐO** — khoảng trống rõ | `uncertain` khi T9 = unclear |
| spaced ↔ crushed | T9 | **ĐO** | `uncertain` |
| deposit ↔ long scratch | T5 + T9 | **ĐO** (5,7 vs 18,8–23,1) | `uncertain` |
| broken ↔ crushed | T10 (one / several) | **ĐO** | `uncertain` |
| broken ↔ bent | T3 (đầu đứt / thò ra) vs T4 sợi liền | SUY — số đo không đủ (13,9 vs 10,3) | `uncertain` |
| deposit ↔ welded | T5 "sợi dưới nguyên" vs T6 "sợi dính" | SUY — số đo chồng nhau; 15 / 17 nhóm welded đi kèm lớp khác (FID-007 D2) | `uncertain` |
| bent ↔ spaced | **chưa có luật** — chuyên gia ghi bent ở vết C1:036_00 có khe thấy lớp dưới | — | **luôn `uncertain`** |
→ 4 / 7 cặp tách bằng **số đo chuyên gia (ĐO)** qua so thô T9 / T10 — đây là chỗ G5 có cơ sở mạnh nhất. 2 cặp dựa SUY. 1 cặp không có luật.

**4.7.6 Vì sao thiết kế này tối ưu hơn 4 đề xuất card ở 4.7.1** (V3 — chờ N1)
1. **Đúng chỗ dữ liệu có:** chuyên gia không cho định nghĩa lớp, chỉ cho mức + nhãn; cái đo được là **hình dạng + cỡ theo sợi** (ĐO) → card dựng trên dấu hiệu + cỡ thô, đúng chất liệu có thật.
2. **Cắt nguồn trôi từ / đồng ý giả:** không tên lớp trong prompt → không có tên để trôi hay để đồng ý.
3. **Không đòi GPT đo:** chỉ so thô "~5 vs ≥ 10 sợi", nằm trong khoảng trống ĐO (4,2 → 12,6) — không ngưỡng 1/3 sợi (mức để người / model nền).
4. **Kiểm được từng phần:** sai ở dấu hiệu nào (GPT nhìn sai) tách khỏi sai ở luật nào (luật sai) — card lớp cũ không tách được.
5. **Mỗi dòng mang nhãn S1 / ĐO / SUY** → biết luật nào có cơ sở chuyên gia, luật nào là Claude suy; luật SUY đổi được mà không đổi bộ lớp (chỉ đổi `annotation_policy_version` / phiên bản card).
**Rủi ro:** GPT có thể nhìn sai dấu hiệu nhỏ trên vết 13–19 px LineVue (A2, A3) → card không cứu được độ phân giải, cần cắt dải ×2 · luật SUY chưa chuyên gia xác nhận · bỏ tên lớp có thể làm GPT mất ngữ cảnh "đây là cáp điện, lỗi gì" — đo M1 vs M2.
**Thử ở N1 (bổ sung):** M1 enum 7 lớp + card lớp ngắn (kiểu 4.7.1) · **M2 card thuộc tính tầng A + luật (không tên lớp)** · M2b = M2 + hard negative đầy đủ · M3 = M2 + từ điển + bỏ phiếu 3 lượt. Chỉ số thêm: **độ đúng từng dấu hiệu** T1–T10 (so với nhãn lớp chuyên gia qua cột "bắt buộc") để biết GPT nhìn sai dấu hiệu nào.

**4.7.7 Rà ví dụ card "Broken strand" của GPT vòng 1 (§8.2, dòng 451–456) — Andy #304** (GPT tự ghi "chỉ là ví dụ cấu trúc", dòng 457)
| Dòng card GPT | Kiểm với S1 / REF-011 (V0) | Lỗi |
|---|---|---|
| *Definition: "physically broken or separated from its continuous cable structure"* | S1 có **3 mức**: partial "**modified but still connected**" · complete "cut but still in place" · extracted "cut; part … seen outside" | **SAI — bỏ mất broken partial** (12 / 36 lỗi broken trên Hydro = 1 / 3); "separated" còn lệch với complete ("still in place") |
| *Visual cues: discontinuity, broken end, separated segment* | partial / complete **gói trong 1 sợi** (1,7–1,8 × 1,3–1,7 sợi); extracted dài 13,9 × 1,6 | thiếu dấu hiệu cho partial; **thiếu cỡ** — dấu hiệu tách broken ↔ crushed duy nhất có số |
| *Distinguish from: bent strand, where the strand remains continuous* | broken **partial cũng "still connected"** | **GÂY HẠI**: luật này đẩy broken partial sang bent. Phân biệt đúng = **cỡ dọc cáp**: partial ~1,8 sợi (một chấm) vs bent ~10,3 sợi (đoạn dài) |
| (không có) | **crushed** — cặp Andy nhầm nhiều nhất với broken (2 / 9 câu; REF-011 "câu nhầm nhiều nhất") | **thiếu cặp quan trọng nhất** |
| (không có) | welded **deep** = "a strand is completely disconnected by the fusion" — cũng là sợi đứt | **thiếu**: định nghĩa "broken = sợi đứt" sẽ hút cả welded deep; phân biệt bằng dấu nóng chảy |
| *Do not infer: shadow, reflection, unclear edge* | đúng hướng | thiếu: rãnh bình thường giữa 2 sợi · mép ảnh · mép kẹp / bulông |
| *If uncertain: return uncertain* | đúng | — |
**Kết luận rà:** card **không quá ngắn — mà thiếu và có một dòng sai**. Độ dài không phải vấn đề (B3: chữ dài không giúp); vấn đề là card viết từ **ý chung "broken = đứt"**, không từ **S1 + số đo**. Lỗi này lặp lại đúng lỗi Claude ở §4.2 luật 2 (đã sửa v0.4).

**Bản sửa đề xuất — card lớp cho nhánh M1 (V3, chờ N1; tiếng Anh vì gửi model):**
> **Broken strand** — damage to **one single strand**.
> - Levels covered: deformed but still connected · cut but still in place · cut with a piece outside the cable.
> - Look for: (a) a small notch or deformed spot **confined to one strand** · (b) a cut line across one strand, both ends still in the lay · (c) a strand piece **lifted out of the cable outline**.
> - Size: cut / deformed spot ≈ 1–2 strand widths; a piece outside may run along the cable.
> - Not crushed: crushed flattens an area **wider than one strand**.
> - Not bent: bent is a **long section** (≈ 10 strand widths) of a continuous strand pushed off its path, with no notch or cut.
> - Not welded: welded shows **melted / fused metal**; a broken strand shows no melting.
> - Do not infer from: shadow, reflection, the normal seam between strands, image border, clamp or bolt edges.
> - If not sure: return `uncertain`.
Nguồn từng dòng: S1 (3 mức) · ĐO REF-011 §1 (cỡ) · REF-011 §2 (cặp broken ↔ crushed, broken ↔ bent) · S1 welded deep · GPT vòng 1 (cấu trúc + "do not infer"). Dòng "not welded" là **SUY** (chưa chuyên gia xác nhận).
**Nhánh M2 (G5) không dùng card này** — prompt chỉ có card thuộc tính T1–T11; broken suy bằng luật: T10 = one **và** (T3 **hoặc** biến dạng), không có T6 (§4.7.5).

**Luật viết card cho cả 7 lớp (rút từ lần rà này):** (1) định nghĩa = **hợp các mức S1** của lớp, không dùng ý chung · (2) mỗi mức một dấu hiệu nhìn thấy · (3) cỡ **so thô theo sợi** từ ĐO · (4) mục "not X" cho **mọi cặp REF-011** có lớp đó + lớp có mức chồng nghĩa (welded deep ↔ broken) · (5) "do not infer" = hard negative · (6) mỗi dòng ghi nguồn S1 / ĐO / SUY · (7) ~8–10 dòng là đủ — dài hơn không giúp (B3).

**4.7.8 Đã quy chuẩn lớp chưa? — đối chiếu 10 trường "bản đầy đủ" (GPT vòng 1 §8.1) với AutoLine (Andy #305, V0 Claude đọc tệp)**
| # | Trường GPT §8.1 | AutoLine đang có | Trạng thái |
|---|---|---|---|
| 1 | Tên lớp | `configs/taxonomy/hydro7_manifest.yaml` (7 lớp, `class_id` = mã chuyên gia) · `src/autoline/classes.py` · 21 test | ✅ **quy chuẩn xong** (FID-007 APPROVED, code ALN-043) |
| 2 | Định nghĩa | chỉ `dinh_nghia_s1` **từng mức** — Hydro **không công bố định nghĩa lớp** (REF-011) · FID-014 §3.2 lấy nguyên S1 | ⚠️ **thiếu định nghĩa cấp lớp** — đề xuất: định nghĩa lớp = **hợp các mức S1** (luật §4.7.7 (1)), ghi rõ là ghép, không thêm ý |
| 3 | Dấu hiệu quan sát được | chỉ ở trang người `ALN-REF-011/huong_dan_phan_biet.html` (nhãn **SUY**) · **FID-014 v0.1 không có trường này** | ❌ **chưa quy chuẩn** — cần trường `dau_hieu` (+ T1–T11 cho nhánh G5) |
| 4 | Các mức | manifest `muc` + S1 nguyên văn + `levels_sha256` | ✅ xong |
| 5 | Lớp dễ nhầm | FID-014 §3.2 `de_lan_voi` ← REF-011 §2 (7 cặp) | ⚠️ thiết kế (DRAFT), **tệp chưa có** · thiếu cặp chồng nghĩa welded deep ↔ broken (§4.7.7) |
| 6 | Ví dụ dương | bảng mẫu `ALN-REF-011/mau_51.json` + `bang_mau.html` (cho người) · FID-014 §3.5 anchor cho model **mặc định tắt** | ⚠️ có cho người, chưa gắn vào card |
| 7 | Ví dụ âm | FID-014 `khong_phai` = hiện tượng **ngoài** 7 lớp (mold, shadow, đổi màu — FID-007 A2) | ❌ **thiếu hard negative trong lớp** (rãnh giữa sợi, phản xạ, mép ảnh, kẹp) và không có ảnh âm |
| 8 | Quy tắc uncertainty | FID-007 **D1** (bất định cấp vùng, có `uncertainty_reason`) + **C5** (`khong_do_duoc`, `dung_ranh_gioi`) + **B3** | ✅ luật có; ⚠️ card chưa trỏ tới D1 |
| 9 | Nguồn chuyên gia | manifest `nguon` (CableInspect-AD Table S1 tr. 16, ALN-REF-007, CC BY-NC-SA 4.0) | ✅ cấp tệp; ⚠️ **chưa có nhãn S1 / ĐO / SUY từng dòng** trong card |
| 10 | Phiên bản taxonomy + annotation policy | manifest `taxonomy_version 1.0.0` · `annotation_policy_version 1.1.0` · FID-014 thêm `class_card_version` | ✅ taxonomy / policy xong; `class_card_version` chưa có |
**Kết luận đối chiếu:** **Type (tên · mức · nguồn · phiên bản) đã quy chuẩn bằng code** (5 / 10 trường ✅). **Class card chưa** — chỉ là FID-014 v0.1 DRAFT, tệp `configs/class_cards/hydro7_cards.yaml` **chưa tồn tại** (V0, kiểm 2026-10-31); thiếu 3 trường (dấu hiệu · ví dụ âm · nhãn nguồn từng dòng) + định nghĩa cấp lớp + cỡ ĐO.
**Đề xuất cho FID-014 v0.2 (khi Andy cho):** thêm trường `dinh_nghia_lop` (hợp các mức S1) · `dau_hieu` (mỗi mức) · `co_dien_hinh` (ĐO, đơn vị sợi) · `khong_phai_trong_lop` (hard negative) · `vi_du_duong` / `vi_du_am` (trỏ `mau_51.json`, chỉ cho người) · `bat_dinh: FID-007 D1` · `nguon` từng dòng (S1 / ĐO / SUY) · card thuộc tính T1–T11 (nhánh G5) — test T1 của FID-014 giữ: định nghĩa EN từng mức trùng nguyên văn S1.
**⚠️ Vướng SRS phải Andy quyết:** SRS-S1-005 ghi tên lớp do **người chọn trong CVAT** hoặc **model đa lớp đã train**; FID-014 v0.1 câu 2 khuyến nghị **VLM chỉ tìm vùng, không gọi tên**. G5 (GPT thuộc tính → luật ra lớp) **không thuộc hai đường đó** → hoặc G5 chỉ xuất **`suggested_class`** cho người chọn trong CVAT (giữ S1-005, theo GPT vòng 1 "suggested ≠ approved"), hoặc Andy ra QĐ sửa S1-005. Khuyến nghị tạm: **`suggested_class`**.

> **ANDY ĐỒNG Ý (2026-10-31, hàng đợi #306): "đồng ý claude ghi vào báo cáo"** — áp cho đề xuất §4.7.7 + §4.7.8:
> (1) card lớp viết theo **7 luật** §4.7.7 (định nghĩa = hợp các mức S1 · mỗi mức một dấu hiệu · cỡ so theo sợi từ ĐO · "not X" cho mọi cặp REF-011 + welded deep ↔ broken · hard negative · nhãn S1 / ĐO / SUY từng dòng · ~8–10 dòng) — bản sửa "Broken strand" là mẫu;
> (2) FID-014 v0.2 thêm các trường §4.7.8 (`dinh_nghia_lop` · `dau_hieu` · `co_dien_hinh` · `khong_phai_trong_lop` · `vi_du_duong` / `vi_du_am` · `bat_dinh: FID-007 D1` · `nguon` từng dòng · card thuộc tính T1–T11);
> (3) G5 chỉ xuất **`suggested_class`** — người chọn lớp trong CVAT, **giữ nguyên SRS-S1-005**.
> **Ghi nhận là đồng ý hướng, chưa phải QĐ chính thức:** theo #293, QĐ ghi sổ khi báo cáo kết luận (đủ tư vấn); khi đó chép nguyên văn vào `docs/records/source/` + QUYẾT ĐỊNH trong PROJECT_STATUS.

### 4.8 Q4 — chuẩn hoá tên theo "GPT trả JSON {free_text, attributes} → Ontology Engine": xung đột GPT ↔ Claude (Andy #300, phân tích tạm)
**Thiết kế đang xét (Copilot Q4, dòng 332–387):** GPT trả `{"free_text": …, "attributes": {…}}` → Ontology Engine (luật thuộc tính + bảng đồng nghĩa) → 1 trong 7 lớp; xung đột → `uncertain`.

**4.8.1 Bất đồng giữa GPT (tư vấn vòng 1, 2 bản) và Claude**
| # | Điểm | GPT nói | Claude nói | Kiểm | Phân xử (tạm) |
|---|---|---|---|---|---|
| X1 | **Model có được tự đặt tên không** | **Không** — "Không để model tự đặt tên lỗi" (`ALN-CONS-023/gpt_20261031.md` §8.2, dòng 281–282) | `free_text` được phép, nhưng **không bao giờ thành nhãn**; chỉ là đường đối chiếu thứ hai (§4.2 luật 5) | GPT dựa vào **R4 = Qwen** ("dirt" cho cả ảnh tốt), **không phải GPT**; với GPT, tên tự do **hợp lý nhưng trôi** (B5) và quy được 28 / 51 khi có card (B6) → GPT suy rộng từ Qwen sang GPT | Giữ `free_text` ở vai **bằng chứng phụ, không quyết**; đo giá trị của nó ở N1 (M2 có / không đường từ điển) — nếu không thêm gì → bỏ, theo đúng ý GPT |
| X2 | **Ai chọn lớp** | model chọn **1 trong 7 + `uncertain`** (enum) làm `suggested_class` (`gpt_20261031_v2_mo_rong.md` dòng 263, 267) | model **không chọn lớp**, luật chọn từ thuộc tính; prompt không có tên lớp (§4.7.2) | cả hai **chưa có số** (V3); B2 chỉ chứng minh "hỏi từng lớp" hỏng, chưa đo "chọn một" | giữ cả hai làm nhánh đo: **M1 = cách GPT** · **M2 = cách Claude** (N1) |
| X3 | **Ảnh mẫu gợi tên** | giữ, ra `suggested_class` / top-k (v2 dòng 806 — "không được xoá bước này") | không — SRS-S1-005 cấm, D3 thua mốc | V0 với SRS + D3 | không nhận (trái SRS); muốn mở lại phải là QĐ mới của Andy |
| X4 | **Cỡ / ngưỡng** | không ngưỡng pixel; bề rộng sợi chỉ dùng nếu đo được, ranh giới → `uncertain` (v2 dòng 459–465) | so thô theo sợi: T9 `short` ≲ 5 · `long` ≳ 10 sợi, giữa → `unclear` (§4.7.4) | không mâu thuẫn thật: Claude không dùng pixel; khoảng 5–10 sợi là vùng `unclear` (khoảng trống ĐO 4,2 → 12,6) | khớp — ghi rõ "so theo sợi, không pixel" |
| X5 | **Chuẩn hoá tên bằng LLM theo nghĩa** | không đề cập | **chính Claude tự mâu thuẫn**: bản nội bộ Q4 đề xuất "LLM chuẩn hoá theo nghĩa" (`claude_20261031.md` Q4); CONS-026 §4.2 đổi sang từ điển → **tập ứng viên** | Claude tự đổi, chưa ghi lý do | chốt theo §4.2: **không** dùng LLM thứ hai để dịch tên (thêm một lớp mô hình trôi chữ) — từ điển có phiên bản, kiểm được |
| X6 | **Bỏ phiếu nhiều lượt** | không đề cập cho GPT | 3 lượt + qua khung cùng vết (§4.2 luật 6) | D4: bỏ phiếu qua khung giúp **bộ ảnh mẫu** (0,89 trên 83 % vết) — bộ khác | đo ở N1 (M3); chi phí ×3 |

**4.8.2 Xung đột BÊN TRONG Ontology Engine — thiết kế Copilot chỉ ghi "nếu xung đột → `uncertain`", chưa nói xung đột loại gì**
| Mã | Loại xung đột | Ví dụ | Luật đề xuất (V3) |
|---|---|---|---|
| K1 | **Từ đồng nghĩa trỏ lớp X, thuộc tính suy ra lớp Y** | `free_text` "surface scratch" → long scratch; thuộc tính T7 = yes, T9 = short → crushed | `uncertain` + ghi cặp (X, Y) vào sổ để rà từ điển |
| K2 | **Từ mơ hồ** trỏ nhiều lớp | "gouge" → {crushed, long scratch} (B6: 17 / 10) | lớp từ luật **nằm trong** tập → nhận; ngoài tập → `uncertain` |
| K3 | **Từ không có trong từ điển** | "scraping", "surface gouging" (B6: 20 / 51 không có trong bảng) | đường từ điển **bỏ phiếu trắng** (không phủ quyết) → lớp theo luật thuộc tính; ghi từ mới vào hàng chờ rà. **Nếu coi là phủ quyết, ~40 % vùng thành `uncertain`** (20 / 51) |
| K4 | **Nhiều dấu hiệu chính cùng `yes`** | T1 + T4 (spaced + bent) | luật 7 cặp §4.7.5; cặp không có luật → `uncertain` |
| K5 | **Không dấu hiệu nào `yes`** nhưng `free_text` gọi tên lỗi | "abrasion" mà T1–T8 đều `no` / `unclear` | `uncertain` (không để chữ quyết thay hình) |
| K6 | **`out_of_scope` = yes cùng lúc dấu hiệu lỗi = yes** | vết gỉ + T5 vật bám | `uncertain` + cờ `out_of_scope` để người xem |
| K7 | **`free_text` nói "không có lỗi"** nhưng thuộc tính `yes` | "normal strand" + T8 = yes | `uncertain` |
| K8 | **Các lượt bỏ phiếu lệch nhau** | lượt 1 crushed, lượt 2 long scratch, lượt 3 crushed | đa số ≥ 2 / 3 → nhận; không → `uncertain` |
**Thứ tự ưu tiên (đề xuất):** thuộc tính + luật **quyết**; từ điển chỉ **phủ quyết** khi từ đã biết trỏ ra ngoài lớp luật (K1, K2); từ lạ **không phủ quyết** (K3); chữ không bao giờ tự sinh lớp (K5, K7) — dung hoà X1: đúng tinh thần GPT "model không tự đặt tên".

**4.8.3 Rủi ro rò khi dựng từ điển (chưa nguồn nào nêu)**
Copilot / Andy G5: "gom từ đồng nghĩa từ chính câu trả lời GPT". Nếu gom từ câu trả lời trên **fold đang chấm** rồi chấm lại fold đó → từ điển "học" đúng bộ chấm = **rò** (cùng loại chặn rò S3). **Luật:** từ điển chỉ dựng từ câu trả lời trên **fold train** (Hydro) / ảnh không thuộc video gold (LineVue); phiên bản từ điển khoá trước khi chạy N1; từ mới gặp lúc chấm chỉ ghi hàng chờ, **không** sửa từ điển trong lượt chấm.

**4.8.4 Chỉ số thêm cho N1:** % vùng mỗi loại K1–K8 · % `uncertain` do từng loại · đường từ điển **có thêm gì** so với chỉ luật thuộc tính (M2 vs M2 + từ điển) — trả lời X1 bằng số.

### 4.9 Đề xuất của Claude có khả thi không — ý kiến riêng của Claude (Andy #301; **không phải kết luận báo cáo** — #293)
**Lưu ý thiên lệch:** Claude soạn phiếu và §3a cho thấy phiếu đã nghiêng theo ý Claude → ý kiến dưới đây **không độc lập**; GPT vòng 2 có thể đổi.

**4.9.1 Khả thi từng đề xuất**
| Đề xuất | Làm được không | Cần gì | Điều chưa biết | Đánh giá |
|---|---|---|---|---|
| **N1** — gọi tên trên box chuyên gia Hydro (M1 enum · M2 card thuộc tính · M3 + bỏ phiếu) | **Có, rẻ, sớm nhất**: Hydro công khai (GPT được dùng), fold đã khoá, box chuyên gia có sẵn | README EXP duyệt trước · đường gọi GPT (tài khoản / API do Andy cấp hoặc Andy chạy) · ~2–3 USD · code cắt crop | Hydro vết to, nền đơn giản → số N1 **lạc quan** so với LineVue | **khả thi cao** |
| **G5 card thuộc tính, không tên lớp** | Có — chỉ là prompt + JSON + bảng luật | FID-014 v0.2 (card + luật + từ điển có phiên bản) | GPT nhìn đúng dấu hiệu nhỏ (khe vs rãnh sợi, bẹp vs bóng) được bao nhiêu; % `uncertain` có quá cao không | **nhất quán tên: gần như chắc** (do cấu trúc — chỉ ra được 7 mã hoặc `uncertain`) · **độ đúng: chưa biết** |
| **Ontology engine K1–K8** | Có — code đơn giản, test được | luật §4.8 + từ điển dựng trên fold train | giá trị của đường `free_text` (X1) | khả thi cao, giá trị chờ N1 |
| **Model nền Hydro + cổng (H6)** | Có, nhưng **đường dài** | gold LineVue (FID-002, **chưa viết, Andy vẽ**) · FID-003 chuẩn hoá · FID-006 code · FID-011 + EXP-004 | chuyển Hydro → LineVue (P1) · lớp yếu = lớp đông LineVue (P2) | khả thi, **chậm**; rủi ro lớn nhất dự án |
| **N7** SAM 3 exemplar | Có — SAM 3 đã có local (`models/sam3`, 0,38 s / ảnh — Hc5) | đọc tài liệu chế độ exemplar · VRAM 6 GB | có tìm đúng loại lỗi hay chỉ tìm texture giống | thử được, kỳ vọng thấp–vừa |

**4.9.2 Điều Claude phải nói thẳng**
- **Nút thắt thật của LineVue là TÌM VÙNG, không phải GỌI TÊN.** D5: cả chuỗi chỉ đúng chỗ + đúng tên 8 % (20 / 254), và **77 % vết mất ở bước tìm vùng**. GPT tốt nhất trên LineVue chỉ R 0,31 (A3). G5 làm tên nhất quán nhưng **không nâng recall** → nếu dồn hết công vào tên, số cả chuỗi LineVue vẫn thấp. Câu chính của phiếu ("vì sao tên trôi") là vấn đề thật nhưng **thứ yếu** so với recall.
- **Đường găng không phải model hay prompt, mà là gold LineVue** (FID-002): không có nó thì không đo được cổng H6, không đo được N6, không biết model nền chuyển miền ra sao.
- **Không được hứa với khách "zero-shot đúng 7 lớp"** — không nguồn nào, không số nào ủng hộ.

**4.9.3 Ý kiến cuối của Claude (tạm, đổi khi có GPT vòng 2 / số đo)**
1. **Giữ S1–S8 và lưu đồ James** — không đổi toàn bộ.
2. **Gọi tên:** G5 card thuộc tính + luật (không tên lớp trong prompt) là cách tốt nhất Claude thấy để có **tên nhất quán, kiểm được, truy được về chuẩn chuyên gia**; giữ M1 (cách GPT) làm nhánh so. Chỉ tin sau N1.
3. **Tìm vùng (ưu tiên cao hơn gọi tên trên LineVue):** cắt dải cáp ×2 + prompt trung tính ngay; về sau **hợp nguồn** GPT ∪ model nền (mỗi box ghi `proposal_source`), chấm tầng 1 trên gold.
4. **Model nền Hydro:** ưu tiên đầu tư, gọi đúng là `ZERO_SHOT_PRETRAINED`, chỉ làm nguồn nháp khi qua S1-003 / S1-004; ở crushed / long scratch phải có G5 làm ý kiến thứ hai (P2).
5. **Thứ tự làm đề xuất:** (a) Andy viết / chốt FID-002 gold LineVue — **song song** (b) N1 trên Hydro (rẻ, trả lời câu chính trong vài ngày) → (c) ALN-042 → ALN-036 → FID-011 + EXP-004 → (d) cổng H6 khi có gold LineVue.
6. **Độ tin cậy ý kiến này: vừa.** Phần "tên nhất quán do cấu trúc": cao. Phần "G5 đúng hơn GPT chọn thẳng": thấp (chưa đo). Phần "model nền chuyển sang LineVue tốt": thấp (chưa có số, P2 bất lợi).

### 4.10 Q5 — "cắt dải cáp + zoom" cho GPT đã ghi nhận / học chưa? Qwen có làm vậy và có thay nền không? (Andy #302)
**4.10.1 Đã thử gì (dự án trước, V0 Claude đọc README LVL — chỉ đọc)**
| Model / cách dùng | Nguyên khung | Cắt dải cáp | Cắt + ×2 | Thay nền | Nguồn |
|---|---|---|---|---|---|
| **GPT-6.1 Sol — tìm box** (gold LineVue 50 ảnh) | F1 0,26 (R 0,15) | — | **F1 0,44** (P 0,77 / R 0,31) | **chưa thử** | LVL-EXP-038 dòng 15, 28: cắt theo `crop_xyxy` (mask cáp Qwen + SAM 3 của EXP-022) → ×2 LANCZOS, không xoay |
| **Qwen3-VL 4B — tìm box** (cùng gold, cả chuỗi → SAM 3) | F1 0,010 | — | **F1 0,013** (@ IoU 0,3: 0,042) — **gần như không giúp**; 65–96 % nháp là **box cả ảnh đầu vào**; nhầm **bóng râm thành deposit** | **chưa thử** | LVL-EXP-040 dòng 15, 69, 105 |
| **Qwen làm "mắt" đặc trưng + kNN — chấm ảnh bất thường** (không phải tìm box) | AUROC 0,48 | **0,61** | — | **0,71 (thay nền xám — tốt nhất)** | LVL-EXP-022 dòng 14 |
| Cùng, cắt + tô màu ngoài mask | — | xám 0,65 · **xanh lá 0,63** · xanh lá + CLAHE 0,61 | — | màu tương phản / cân sáng **không giúp** | LVL-EXP-023 (phiếu C3) |
| RF-DETR train (để so) | cả ảnh 512 px, 45 ảnh: R@10 0,08 | — | ô 512 px độ phân giải gốc: 0,49 (45 ảnh) · 85 ảnh: 0,52 = 0,52 | — | LVL-RPT-032; ALN-REF-008 v1.3 |
**Đọc đúng:**
- Cắt + zoom **giúp GPT** (recall gần gấp đôi) nhưng **không giúp Qwen 4B tìm box** — Qwen hỏng vì xuất box cả khung, không vì độ phân giải. Bài học "cắt + zoom" **không chuyển được** sang Qwen.
- "Thay nền tốt nhất" (0,71) là kết quả của **Qwen làm bộ trích đặc trưng cho kNN cấp ảnh**, **không phải** VLM tìm box. **Chưa ai thử thay nền cho GPT hay Qwen khi tìm box.**
- Với detector train, zoom quan trọng **khi ít nhãn**; đủ nhãn thì ngang nhau.

**4.10.2 AutoLine đã ghi nhận / học chưa (V0, Claude đọc tệp AutoLine)**
| Bài học | Đã ghi ở đâu | Trạng thái |
|---|---|---|
| Cắt dải cáp **trước mọi nguồn nháp** | `SOFTWARE_ARCHITECTURE.md` dòng 74 (T0 / T1) | ghi — chưa code |
| `prep`: cắt dải cáp, ô, zoom cho nguồn nháp | `SOFTWARE_ARCHITECTURE.md` dòng 34 (T2) | ghi ở kiến trúc — **chưa có FID**: FID-003 **loại trừ** crop / resize (dòng 17); FID-008 (Stage 0 VLM → SAM 3) **chưa viết** → **tỉ lệ ×2 cho GPT chưa nằm trong FID nào** |
| Tìm dải cáp LineVue: Qwen "the cable" → SAM 3 mask | EXP-015 (prompt chép nguyên văn LVL-EXP-022 D1); QĐ 53 | đang làm (bước 3) |
| Tô nền ngoài cáp; **VLM chính thức chỉ nhận ảnh dẫn xuất PASS** | FID-003 §3.3, §3.5 (APPROVED) | ghi — chưa code (ALN-036); **màu chưa chốt** (đen · xanh dương đậm · xám 128), **đã loại xanh lá** — học từ LVL-EXP-023 |
| Chuẩn hoá cỡ sợi ≈ 75 px, train và chạy cùng tỉ lệ | SRS-DATA-006 + QĐ 14 | ghi — chưa code |
| Prompt trung tính "list every visible defect, including small or light ones" | SRS-CS-004 | ghi — chưa code |
**→ Có ghi nhận, nhưng rải ở kiến trúc / SRS / FID-003; phần "cắt + zoom cho GPT" chưa thành yêu cầu đo được ở FID nào.**

**4.10.3 Chỗ cần làm rõ (V3 — chưa có số)**
1. **Zoom của GPT ≠ cỡ sợi QĐ 14.** Sợi LineVue gốc đã 72–78 px; ×2 cho GPT lợi vì GPT **thu nhỏ ảnh vào** (giới hạn độ phân giải đầu vào của model), không vì sợi cần to hơn. → FID-008 nên định nghĩa zoom theo **"dải cáp lấp đầy khung đầu vào của model"**, tách khỏi cỡ sợi dùng cho train (QĐ 14).
2. **Xung đột tiềm ẩn:** FID-003 §3.5 bắt VLM chính thức dùng ảnh **đã tô nền**, nhưng thay nền **chưa từng thử** với GPT / Qwen tìm box → con số GPT 0,44 đo trên ảnh **chưa tô nền**. Phải đo GPT: cắt ×2 **có / không** tô nền trước khi khoá §3.5 cho VLM.
3. **Qwen tìm box:** không đầu tư thêm cắt / zoom; Qwen giữ vai **tìm dải cáp** (EXP-015) và **xác minh vùng có sẵn** (AUROC 0,78 — phiếu A9).
**Thêm vào kế hoạch đo:** N2 thêm nhánh **cắt ×2 + tô nền** (cùng ảnh, cùng prompt) — đo được trên Hydro ngay (luật màu FID-003), trên LineVue khi EXP-015 xong.

### 4.11 Q6 — Anchor dùng ở đâu, thứ tự nào, bao nhiêu; quy tắc theo số lượng (Andy #307, phân tích tạm)
**4.11.1 Bốn nguồn nói gì**
| Nguồn | Thứ tự dùng anchor | Bao nhiêu | Quy tắc theo số lượng |
|---|---|---|---|
| Copilot Q6 | 1 Classifier (tốt nhất) · 2 Top-3 suggestion · 3 Open-vocabulary detector · 4 Prompt (kém nhất) | 3–5 / lớp, khác cáp, khác lượt | Q8: ~10 vết / lớp "đã có ích", nhắm 10–20 vết / lớp |
| Grok Q6–Q8 | ở lượt gọi tên trên crop (không ở lượt tìm vùng); xếp H2 prototype trên H3 open-vocab | 3–5 / lớp, đa dạng mức + góc, chỉ phía train | 5–20 ảnh khách: prototype / fine-tune nhẹ hơn few-shot prompt; cùng miền cần "vài chục → ~100 vết" |
| GPT vòng 1 §6, §9 | 1 phân loại vùng đã có box (DINOv2 kNN) · 2 **SAM 3 exemplar** tìm vùng · 3 tham chiếu retrieval; **không mặc định đưa anchor vào prompt** | 3–5 / lớp (thử đầu) · 5–10 (mở rộng) — tự ghi **V3**; đa dạng nhóm / video / góc / sáng, có điển hình + dễ nhầm + âm; sổ anchor đủ trường | **0 ảnh** → zero-shot · **5** → anchor, kiểm retrieval · **20** → kNN / linear probe · **vài chục nhóm** → thử detector riêng · **nhiều video** → train + nghiệm thu; "**hiệu chỉnh nhẹ trước, không mặc định fine-tune; chỉ tăng mức học khi đủ nhóm / vết độc lập + gold riêng**"; "20 ảnh ≠ 20 mẫu độc lập" |
| Claude nội bộ Q6 | chỉ ở lượt 2 GPT, đo có / không; kỳ vọng thấp | 1–2 / lớp, từ fold train | — |

**4.11.2 Số đo + ràng buộc (V0)**
| Mã | Thử | Số | Ý nghĩa |
|---|---|---|---|
| D1 | Hydro, DINOv2 + kNN trên box chuyên gia | 5 ảnh / lớp: top-1 0,53 · mọi ảnh: 0,70 · top-3 0,82–0,90 (đoán 0,14) | **trong miền, vùng đúng**: anchor có tín hiệu; thêm ảnh có lợi |
| D2 | LineVue, box người, anchor 112 ảnh | top-1 0,48 · top-3 0,80 (xáo nhãn 0,19 · lớp đông 0,32) | hơn đoán |
| D3 | LineVue VALID tách video | top-3 0,83–0,84 **< mốc "3 lớp đông nhất" 0,94–0,97** | **"Top-3 suggestion" thua một danh sách cố định** — LineVue gần như chỉ 4 lớp |
| R8 | Qwen few-shot 1 dương + 1 âm trong prompt | AUROC 0,682 → 0,670 (KTC chứa 0) | anchor-trong-prompt không giúp (một cách thử) |
| D4 | cùng vết qua nhiều khung | chỉ 38 % ra cùng lớp | gọi tên bằng anchor **không ổn định** nếu không bỏ phiếu |
| SRS-S1-005 | — | **không gọi tên bằng ảnh mẫu** (LVL QĐ 157 dừng đầu tư) | Copilot thứ tự 1–2 **trái yêu cầu** |
| FID-014 §3.5 | — | mặc định **không anchor** ở zero-shot đầu; anchor là biến thể đo bằng EXP; Hydro, theo fold, 1–3 ảnh / lớp | đã có khung |
**Không nguồn nào có số cho "bao nhiêu anchor là tốt nhất"** — 3–5, 5–10, 1–3 đều là ý kiến (V3). Số duy nhất: D1 (5 / lớp → 0,53; mọi ảnh → 0,70), trong miền Hydro. **Không nguồn nào thử open-vocabulary detector** (H3: Grounding DINO / OWLv2 / YOLO-World).

**4.11.3 Thứ tự thống nhất đề xuất (V3 — theo bằng chứng + SRS, không theo số phiếu)**
| Ưu tiên | Anchor dùng làm gì | Vì sao | Đo ở |
|---|---|---|---|
| **1** | **Tham chiếu cho NGƯỜI** — ví dụ dương / âm trong class card bản người, hiện trong CVAT khi duyệt | rủi ro 0, không vướng S1-005; F2: sau khi đọc bảng hướng dẫn, Andy khớp **mức** 4 / 11 → 8 / 11 | pilot vẽ (ALN-044) |
| **2** | **Tìm vùng — SAM 3 exemplar** (anchor = ảnh mẫu để tìm vùng giống) | đúng chữ "anchors" của J01; không gọi tên → không vướng S1-005; SAM 3 có sẵn local | **N7** |
| **3** | **Ảnh mẫu trong lượt 2 GPT** (1 ảnh / lớp ứng viên, cạnh card thuộc tính) → chỉ ra `suggested_class` | đo được rẻ; R8 cho kỳ vọng thấp | **N1** nhánh M2 + anchor vs M2 |
| **4** | **Bộ phân loại embedding** (DINOv2 kNN) | D1 trong miền tốt nhưng D3 thua mốc; S1-005 cấm làm đường gọi tên | chỉ **mốc tham chiếu** trong N1 (số D1 cũ), không vào pipeline — muốn mở lại cần QĐ mới |
| **5** | **Open-vocabulary detector** (text / image query) | chưa ai thử, chưa ai phân tích | để sau; nếu thử thì như nguồn tìm vùng giống N7 |
| ✗ | **Top-3 suggestion từ anchor** | thua danh sách cố định (D3) | bỏ — nếu cần gợi ý, dùng "3 lớp đông nhất của dự án" (rẻ, tốt hơn) |
| ✗ | **Ví dụ trong prompt tìm vùng** | R8; FID-014 mặc định tắt | không |
→ **Khác Copilot:** Copilot đặt Classifier + Top-3 lên đầu — hai vị trí đó đúng là chỗ số (D3) và yêu cầu (S1-005) chống lại. **Gần GPT vòng 1** ở SAM 3 exemplar, nhưng hạ "phân loại vùng" xuống mốc.

**4.11.4 Bao nhiêu anchor (đề xuất, V3 — đo bằng đường cong 0 / 1 / 3 / 5)**
- **Đếm theo vết độc lập, không theo khung** (cả 4 nguồn + GPT "20 ảnh ≠ 20 mẫu").
- **Phủ mức S1:** mỗi lớp ít nhất 1 anchor / mức (broken 3 mức, welded 3 mức → ≥ 3; các lớp light / important → ≥ 2) + **1 anchor âm** cho mỗi cặp REF-011 của lớp đó.
- **Khởi điểm:** lượt 2 GPT: **1 / lớp ứng viên** (giới hạn token / chi phí) · SAM 3 exemplar: **1 và 3–5 / lớp** để thấy đường cong · người: đủ mức + âm (bảng mẫu 51 ở REF-011 đã có).
- **Nguồn:** Hydro phía train của fold đang chấm (5 bộ, mỗi fold một bộ — FID-014 §3.5); không từ video gold LineVue; chọn bằng seed; ghi sổ đủ trường (GPT §6.5 + `ANCHOR_KEYS`).
- **Giới hạn:** bent có ít nhóm vết (10 đơn vị train — LVL-EXP-012) → có thể không đủ anchor đa dạng → báo `LIMITED`.

**4.11.5 Quy tắc theo số lượng — bản AutoLine (đề xuất; GPT vòng 1 §9.4 sửa theo SRS + số)**
| Nhãn của khách (đếm **vết độc lập / lớp**, đã duyệt, **không lấy từ gold**) | Chế độ (§4.6.4) | Làm gì | Được phép kết luận |
|---|---|---|---|
| 0 | `ZERO_SHOT_PROMPT` · `ZERO_SHOT_PRETRAINED` (model nền) | prompt trung tính + cắt dải; model nền nếu qua cổng; người vẽ / sửa | khả năng tạo ứng viên |
| 1–5 | như trên | anchor cho **người** + thử SAM 3 exemplar; kiểm card có hợp ảnh khách không | tín hiệu ban đầu |
| ~10–30 | `FEW_SHOT_ADAPTED` | **hiệu chỉnh nhẹ trước**: ngưỡng điểm trên tập dev **không phải gold**; tinh chỉnh ngắn model nền (đầu ra / ít vòng) — **không** dùng linear probe để gọi tên (S1-005) | so phương án; chưa khẳng định tổng quát (Hb3 "10 vết → 0,60–0,63" chỉ trong miền, lạc quan — §4.6 P5) |
| ≥ ~30 / lớp, **nhiều video**, có **gold riêng** của khách | Stage 2 | train đầy đủ (FID-011), giữ khi tốt hơn trên gold (J18) | nghiệm thu theo lớp; lớp < ~30 vết → `INCONCLUSIVE` |
- **Đồng ý nguyên tắc GPT:** "hiệu chỉnh nhẹ trước, không mặc định fine-tune; chỉ tăng mức học khi đủ nhóm / vết độc lập + gold riêng". Khớp ô James **J13 "Enough labels to train?"** → đề xuất SRS-S1-002 (đang đếm "số ảnh cấu hình") **đếm theo vết độc lập / lớp** — cần Andy quyết (đổi yêu cầu).
- **Ngưỡng 5 / 10 / 30 là V3** — chốt bằng đường học theo vết của EXP-004 (N4) trên LineVue, không lấy từ Hydro.

> **ANDY ĐỒNG Ý (2026-10-31, hàng đợi #308): "đồng ý"** — áp cho §4.11:
> (1) thứ tự dùng anchor: **1 tham chiếu cho người · 2 SAM 3 exemplar tìm vùng (N7) · 3 ảnh mẫu ở lượt 2 GPT → `suggested_class` (N1) · 4 embedding DINOv2 chỉ làm mốc · 5 open-vocab để sau**; **bỏ** top-3 từ anchor và ảnh mẫu trong prompt tìm vùng;
> (2) số anchor: đếm theo vết độc lập · ≥ 1 / mức S1 + 1 âm / cặp dễ lẫn · nguồn Hydro phía train của fold · đo đường cong 0 / 1 / 3 / 5;
> (3) quy tắc số lượng theo **vết độc lập / lớp** (0 · 1–5 · ~10–30 hiệu chỉnh nhẹ trước · ≥ ~30 + nhiều video + gold riêng → Stage 2); ngưỡng chốt bằng EXP-004;
> (4) **đổi SRS-S1-002** "đủ nhãn để train?" từ đếm số ảnh sang **đếm vết độc lập / lớp**.
> **Ghi nhận là đồng ý hướng** (như #306): QĐ + sửa SRS-S1-002 + tệp nguồn `docs/records/source/` làm cùng lúc khi báo cáo kết luận (#293).

### 4.12 Q7 — Kế hoạch 1.5 còn thiếu gì; có nên chi tiết "theo lớp + video" và "3 metric A / B / C"? Ý các AI (Andy #309, phân tích tạm)
**4.12.1 Bốn nguồn nói gì**
| Nguồn | Q7 thiếu gì | 3 metric | Theo lớp / video / KTC |
|---|---|---|---|
| **GPT vòng 1 §10–§11** | 3 metric · mốc majority + fixed top-3 + classifier hiện tại + **human reference** · danh sách chặn rò · **chi phí người** (giờ vẽ / sửa, box xoá / chỉnh / thêm / sai lớp, bỏ sót, % ảnh nháp vô ích) · bootstrap theo đơn vị độc lập | **có — A localization · B classification trên vùng đúng · C end-to-end**; "không dùng top-1 trên box chuyên gia để tuyên bố end-to-end" | **có — đủ nhất**: recall / precision từng lớp · confusion matrix · số nhóm / vết · số video · **điều kiện ảnh** · KTC 95 % · INCONCLUSIVE · lớp < ~30 nhóm |
| Copilot Q7 | tách 3 bậc: localization only → classification only (vùng đúng) → end-to-end; "nhiều kết quả đang bị trộn" | **có** (cùng ý GPT) | không nói |
| Grok Q7 | **nhất quán tên** qua lần chạy / khung · cắt dải bắt buộc · tách chỉ số · **mốc mạnh: detector Hydro chuyển thẳng** · 5–20 ảnh: prototype / fine-tune nhẹ | có (localization vs classification-on-correct-localization) | không nói |
| Claude nội bộ Q7 | **gọi tên trên Hydro trước** · **trần người** (tự nhất quán + 11 / 20) · IoU 0,5 chính, ghép tâm / 0,3 phụ · **chi phí + giây / ảnh + % `uncertain`** · gold vẽ mới | ngầm (gọi tên Hydro tách khỏi tìm) | không nói |
→ **4 / 4 đồng ý tách tìm vùng khỏi gọi tên** (GPT + Copilot gọi rõ 3 bậc). **Chỉ GPT** đưa danh sách báo theo lớp / video / điều kiện ảnh. Ý riêng có giá trị: Grok **nhất quán qua lần chạy / khung**; Claude **trần người + % `uncertain`**; GPT **human reference + chi phí người chi tiết**.

**4.12.2 AutoLine đã có gì — FID-000 v0.6 APPROVED (hợp đồng đo, V0 Claude đọc)**
| Mục GPT liệt kê | FID-000 v0.6 | Trạng thái |
|---|---|---|
| Recall / precision **từng lớp** | ghép trong khung, **theo lớp, 1–1**, IoU 0,5 (§3.4–§3.5); trạng thái từng lớp YES / NO / INCONCLUSIVE (§3.7) | ✅ có |
| Số nhóm / vết độc lập | đơn vị phân tầng §3.2 (nhóm · cụm · cáp · video · ảnh · box); "30–50 ảnh không phải 30–50 mẫu" | ✅ có |
| Số video | phân tầng báo cáo: lớp · cáp (Hydro) / **video** (LineVue) · lượt · miền (§3.2) | ✅ có |
| KTC 95 % | §3.9 lấy mẫu lại theo đơn vị (code `stats` — FID-005) | ✅ có |
| INCONCLUSIVE + lớp < 30 nhóm | §3.7 3 trạng thái theo cận KTC · QĐ 11 (< 30 nhóm → chưa đủ) | ✅ có |
| Chi phí người | **tầng 2** "hiệu quả quy trình" (§3.3; nơi đo FID-010 / EXP-006) | ✅ khung có, chi tiết loại sửa chưa |
| Báo nhầm trên ảnh sạch | §3.3 FP / khung *confirmed clean*, theo video | ✅ có |
| **Metric A — localization không xét lớp** | **không** — FID-000 ghép **theo lớp** | ❌ thiếu |
| **Metric B — gọi tên trên vùng đúng** + **confusion matrix** | **không** — FID-000 "chỉ đầu ra box" (§2) | ❌ thiếu |
| **Metric C — end-to-end** | = cách FID-000 đang đo (box đúng lớp, IoU 0,5) | ✅ có (chính là C) |
| **Điều kiện ảnh** (nền, sáng, cỡ dây) | không có trong phân tầng | ❌ thiếu |
| Nhất quán tên qua lần chạy / khung (Grok) | không | ❌ thiếu |
| % `uncertain`, mốc lớp đông nhất, trần người | không (bất định có luật ở FID-007 D1, chưa có chỉ số) | ❌ thiếu |
→ **Phần "theo lớp + video + KTC + INCONCLUSIVE" đã có trong thước đã duyệt** — không cần chi tiết thêm ở kế hoạch 1.5, chỉ cần **dẫn FID-000**. **Phần thật sự thiếu là Metric A, Metric B (+ ma trận nhầm, nhất quán, % `uncertain`, mốc) và phân tầng điều kiện ảnh.**

**4.12.3 Đề xuất (V3 — Andy quyết vì FID-000 đã APPROVED)**
- **Không viết thước riêng trong từng EXP** (AutoLine "một thước" — FID-000 §1). Bổ sung vào **FID-000 v0.7**:
  - **A — Tìm vùng (không xét lớp):** cùng luật ghép 1–1, IoU 0,5, cùng đơn vị / KTC; chỉ bỏ điều kiện "đúng lớp". Đây là số chính cho C1 (tìm vùng) và cho **cổng model nền** tầng 1.
  - **B — Gọi tên trên vùng đúng:** đầu vào = box gold (Hydro: box chuyên gia; LineVue: box gold Andy) → top-1 theo lớp · macro · **ma trận nhầm 7 lớp + `uncertain`** · **độ phủ** (% không `uncertain`) · **nhất quán** (% vết cùng lớp qua 3 lượt + qua khung; mốc D4 38 %) · **mốc bắt buộc**: lớp đông nhất + "3 lớp đông nhất" · **trần người** (Andy ↔ chuyên gia 11 / 20, báo cạnh, không làm ngưỡng). Ghi rõ: **B không phải end-to-end** (ý GPT).
  - **C — Cả chuỗi:** giữ nguyên định nghĩa FID-000 hiện tại.
  - **Phân tầng thêm "điều kiện ảnh"** (chỉ báo, không làm cổng): LineVue — cỡ dây D1 / D2 / D3 (SRS-DATA-006), nền, sáng / bóng · Hydro — cáp, lượt. Lý do: gold LineVue chỉ 2 video (FID-000 §3.9) → cần biết số đúng ở điều kiện nào.
  - **Tầng 2 chi tiết loại sửa** theo GPT (box xoá / chỉnh / thêm / sai lớp · vết bỏ sót · % ảnh nháp vô ích) — nơi đo vẫn là FID-010 / EXP-006.
  - Mỗi số ghi **chế độ** (`ZERO_SHOT_PROMPT` / `ZERO_SHOT_PRETRAINED` / `FEW_SHOT_ADAPTED` — §4.6.4) + `proposal_source`.
- **Kế hoạch 1.5 / §4.3** dẫn FID-000 v0.7: N1, N6 đo **B**; N2, N7 đo **A**; N3, N4 đo **A + C**; N5 đo tầng 2.

### 4.13 Bộ thử nghiệm GPT vòng 1 đã vào kế hoạch chưa; các AI khác đề xuất gì (Andy #310, phân tích tạm)
**4.13.1 GPT §11.1 (T0–T6) + §11.2 + §11.3 ↔ kế hoạch §4.3 (N1–N7)**
| GPT | Nội dung | Trong kế hoạch? | Vì sao |
|---|---|---|---|
| T0 | RF-DETR hiện tại làm mốc detector | **đổi** → model nền Hydro mới (N4 = EXP-004) | checkpoint RF-DETR "hiện tại" là baseline A train trên nhãn LineVue v1.5 → **cấm** (QĐ 12) |
| T1 | VLM prompt defect tổng quát | ✅ **N2** (prompt cũ / trung tính / + cắt ×2 / + tô nền) | — |
| T2 | T1 + class card **trong prompt tìm vùng** | ⚠️ **chưa** — card chỉ ở lượt 2 (N1) | số cũ B4: prompt mở + card chỉ R 0,14 → 0,16 (lợi nhỏ) — **rẻ, có thể thêm 1 nhánh vào N2** |
| T3 | T1 + anchor trong prompt | ✗ không | R8 không giúp; FID-014 §3.5 mặc định tắt; Andy #308 đồng ý bỏ |
| T4 | SAM 3 exemplar | ✅ **N7** | — |
| T5 | DINOv2 + kNN trên box đã có | ✗ chỉ dùng **số cũ D1 làm mốc** | SRS-S1-005 cấm gọi tên bằng ảnh mẫu; D3 thua mốc |
| T6 | Anomaly localization + anchor | ✗ không | Hc4: chỉ tìm ra 21–28 % vết; R11 là AUROC **cấp ảnh** (chính GPT cảnh báo) |
| §11.2 bài 1 | classification trên box người vẽ | ✅ **N1** (Hydro) · **N6** (LineVue) | — |
| §11.2 bài 2 | end-to-end | ✅ **N3** (Hydro) · N4 (LineVue) | — |
| §11.3 | ma trận dữ liệu 0 / 5 / 20 ảnh | ✅ **đổi đơn vị** → §4.11.5 theo **vết độc lập**; đo bằng đường học EXP-004 | "20 ảnh ≠ 20 mẫu" (chính GPT) |
| §11.4–§11.5 | chỉ số A / B / C, thước cũ + FID-000, bootstrap theo đơn vị | ✅ §4.12 → đề xuất **FID-000 v0.7** | — |

**4.13.2 GPT §13 thứ tự 10 bước ↔ thứ tự D1–D5 (§4.0)**
| GPT §13 | Trong kế hoạch? |
|---|---|
| 1 Khoá taxonomy, card, policy | ✅ taxonomy / policy **xong** (FID-007 code) · card → FID-014 v0.2 (Andy #306 đồng ý hướng) |
| 2 Khoá gold LineVue | ✅ **D1** — đường găng |
| 3 Tái lập R1–R13 | ⚠️ **chọn lọc**: N2 đo lại GPT tìm vùng trên Hydro (≈ A1), R12 đã truy (REF-008 v1.3); không tái lập toàn bộ (tốn, nhiều số chỉ để tham khảo) |
| 4 Baseline Stage 0 "hiện tại" (RF-DETR + gọi tên ảnh mẫu + SAM 3 + OBB) | ✗ — đó là luồng LVL, vướng QĐ 12 + SRS-S1-005 |
| 5 DINOv2 retrieval | ✗ mốc |
| 6 SAM 3 exemplar | ✅ N7 |
| 7 Anomaly proposal | ✗ |
| 8 Đo thời gian sửa nháp | ✅ **N5** (EXP-006, cổng S1-004) |
| 9 Chọn cấu hình | ✅ theo tiêu chí chốt trước từng N |
| 10 Stage 1 / Stage 2 | ✅ D4 / D5 |
| (§5.2 D) `proposal_source` mọi box | ✅ áp cho mọi N (§4.3) |
| (cuối) bảng truy R1–R13 → manifest / checkpoint / split / metric | ⚠️ một phần (phiếu CONS-025 §2 nguồn số) — **đề xuất**: chỉ lập cho số dùng làm mốc trong N1–N7 |

**4.13.3 Các AI khác đề xuất thử nghiệm gì**
| Nguồn | Đề xuất | Ứng với |
|---|---|---|
| Copilot | không đưa bộ thử nghiệm cụ thể; Q7 benchmark 3 bậc · Q11 ngưỡng H6 "Group Recall > 0,5 + nhanh hơn vẽ tay" | §4.12 (A / B / C) · cổng S1-004 (N4 + N5) |
| Grok | (kết bài) đề nghị viết "kế hoạch 2–3 tuần: **G1 vs G3 + G5 vs model nền transfer**, tiêu chí chốt trước, ngân sách GPT" · Q7 **nhất quán tên** qua lần chạy / khung · mốc detector Hydro chuyển thẳng | N2 (G1) · N1 (G3 + G5) · N4 (transfer) · chỉ số nhất quán trong B |
| Claude nội bộ | gọi tên trên Hydro trước · chuyển thẳng model nền + 5 / 20 / 45 vết · nhánh lai G3 + G4 | N1 · N4 · ~~G3 + G4~~ bỏ (gọi tên bằng ảnh mẫu — S1-005) |
| **Chỉ có trong kế hoạch, không AI nào đề xuất** | N1 nhánh **M2 / M2b card thuộc tính không tên lớp** · N2 nhánh **cắt ×2 + tô nền** · chỉ số **đúng từng dấu hiệu T1–T10** · % xung đột K1–K8 · từ điển chỉ dựng trên fold train | §4.7, §4.8, §4.10 |
**Kết luận đối chiếu:** từ GPT đã nhận **T1, T4, bài 1, bài 2, ma trận số lượng (đổi đơn vị), đo thời gian sửa, `proposal_source`, A / B / C**; **không nhận T0 (đổi), T3, T5, T6, bước 4–5–7** vì vướng QĐ 12 / SRS-S1-005 / số đo. **Một chỗ nên thêm: T2** (card trong prompt tìm vùng) làm 1 nhánh của N2 — rẻ (~0,3 USD), có số cũ B4 để so.

> **ANDY ĐỒNG Ý (2026-10-31, hàng đợi #311): "đồng ý ghi báo cáo"** — áp cho §4.13: nhận từ GPT **T1, T4, bài 1, bài 2, ma trận số lượng (theo vết), đo thời gian sửa, `proposal_source`, A / B / C**; không nhận T0 (đổi sang model nền mới), T3, T5, T6, §13 bước 4–5–7; tái lập R1–R13 **chọn lọc** (chỉ số làm mốc); **thêm T2 thành nhánh của N2** (đã ghi vào bảng §4.3). Đồng ý hướng — QĐ chính thức khi kết luận (#293).

### 4.14 Q8 Phần 2 — kiến trúc Copilot "Hydro → Foundation RF-DETR · LineVue → small gold → human correction → retrain → deploy": model nào, khác Grok gì, Claude đánh giá (Andy #312, phân tích tạm)
**4.14.1 "~10 vết độc lập / lớp" đến từ model nào (V0)**
Copilot Q8 dẫn Hb3 nhưng **không nói model, cách khởi tạo, dữ liệu, cỡ ảnh**. Gốc số: **LVL-EXP-013** — **RF-DETR Small 7 lớp, khởi tạo từ COCO công khai** (không từ model nền), 15 epoch, batch 2 × 8, lr 1e-4 (README dòng 26), train **chỉ Hydro**, chấm trên **train-val nhỏ** (long scratch 14 nhãn, ngưỡng chọn trên chính train-val — dòng 73, 80). → Số đó trả lời "**Hydro, từ COCO, cần bao nhiêu vết**", **không** trả lời "khách LineVue, tinh chỉnh từ model nền Hydro, cần bao nhiêu vết". Trên gold Hydro thật (LVL-EXP-010, cùng RF-DETR Small): long scratch 0,18 · bent 0,00 · crushed 0,55. Copilot dùng số này cho khách mới là **suy rộng sai bối cảnh** (cùng lỗi phiếu Hb3 — §4.6 P5).

**4.14.2 Copilot vs Grok — Phần 2**
| Điểm | Copilot | Grok | Kiểm |
|---|---|---|---|
| Xếp hạng | **H6 > H1 > H4 > H2 > H3** | **H1 / H6 > H2 > H3 > H4** | cả hai chưa có số chuyển miền |
| Có bước VLM cold start trong kiến trúc | **không** (prompt + anchor "chỉ cold start", không vẽ vào sơ đồ) | **có**: GPT prompt mở + cắt dải (Q13) | **cả hai tự mâu thuẫn**: Copilot xếp H4 (GPT nháp) thứ 3 nhưng sơ đồ không có VLM; Grok dùng GPT nháp ở cold start nhưng xếp H4 **cuối** |
| Gọi tên | không nêu trong sơ đồ (detector 7 lớp) | hai lượt + thuộc tính + `uncertain` | Grok khớp G5; Copilot bỏ trống chỗ lớp yếu (P2) |
| Cổng trước khi dùng model nền | **không** (mũi tên thẳng tới human correction) | **có**: "đo transfer trên gold nhỏ **trước khi tin** model nền"; nháp phải nhanh hơn vẽ (He1) | Grok đúng với SRS-S1-003 / S1-004 |
| Luật người sửa | không | xoá / thêm / sửa hình; đổi lớp chỉ khi rõ; log | Grok đầy đủ hơn |
| Cổng "Deploy" | không nêu tiêu chí | không nêu riêng | thiếu ở cả hai — FID-000 §3.7 (tầng 1 YES + tầng 2 YES) |
| Khách cần bao nhiêu | 10–20 vết / lớp | vài chục → ~100 vết | cả hai V3; Copilot dựa Hb3 sai bối cảnh |
| Đặc tả model | "Foundation RF-DETR" — không cỡ, không khởi tạo, không đầu vào | "detector trên Hydro" — không cỡ | cả hai thiếu |

**4.14.3 Claude đánh giá kiến trúc Copilot**
**Đúng hướng** (khớp H6, QĐ 4, SRS-DATA-013, vòng Stage 2 J14–J18), **đơn giản**, nhưng **chưa dùng được nguyên dạng** — thiếu 8 chỗ:
| # | Thiếu | Hệ quả nếu làm nguyên dạng | Vá |
|---|---|---|---|
| 1 | **Cổng** giữa model nền và người sửa | nháp kém → người sửa chậm hơn vẽ (He1) | SRS-S1-003 / S1-004: Metric A tầng 1 + giờ người −20 %, không giảm recall lớp trọng yếu |
| 2 | **Gold tách khỏi luồng sửa** (mũi tên "small gold → human correction → retrain" dễ hiểu là gold đi vào train) | rò gold | gold = 2 video giữ riêng, vẽ mù, **không bao giờ train** (SRS-CS-003); sửa nháp trên video khác |
| 3 | **Đường dự phòng** khi model nền không qua cổng | kẹt | GPT cắt ×2 (C1) làm nháp hoặc người vẽ lô đầu (S1-003 nhánh dự phòng) |
| 4 | **Khai báo lớp (J01)** — prompt + anchor + card | trái đề bài SL1, SRS-CS-001 | giữ J01 (FID-014): card, prompt, anchor cho người / SAM 3 exemplar |
| 5 | **Đặc tả model** | không lặp lại được | RF-DETR Small, **2 đầu ra** (`defect` + 7 lớp), train **5-fold** trên Hydro **đã chuẩn hoá** (che thước, tô nền, cỡ sợi ≈ 75 px — QĐ 14), suy luận trên **ô dải cáp độ phân giải gốc** (C4, He3) |
| 6 | **Lớp yếu = lớp đông LineVue** (P2) | ~69 % vết LineVue rơi vào lớp F1 0,18–0,55 | G5 làm `suggested_class` thứ hai ở crushed / long scratch; bent → `uncertain` |
| 7 | **Tiêu chí "Deploy"** | giao hàng không có bằng chứng | FID-000 §3.7: tầng 1 YES **và** tầng 2 YES; lớp INCONCLUSIVE không được tuyên bố |
| 8 | **Tên chế độ + số vết** | báo nhầm "zero-shot" · đếm theo ảnh | `ZERO_SHOT_PRETRAINED` → `FEW_SHOT_ADAPTED`; "đủ nhãn?" đếm **vết độc lập / lớp** (Andy #308) |

**Kiến trúc Copilot sau khi vá (đề xuất Claude, V3):**
```
HYDRO (nhãn chuyên gia)
  └─ chuẩn hoá: che thước · tô nền · cỡ sợi ≈ 75 px (FID-003, QĐ 14)
      └─ RF-DETR Small, 2 đầu ra (defect + 7 lớp), 5-fold + bản toàn Hydro   [ZERO_SHOT_PRETRAINED]
J01 khai báo lớp: card thuộc tính + card lớp + prompt + anchor (FID-014)
LINEVUE
  ├─ GOLD: 2 video giữ riêng, vẽ mù, KHÔNG BAO GIỜ TRAIN ───────────► chấm mọi thứ (FID-000 A / B / C)
  └─ video khác → dải cáp (Qwen → SAM 3) → ô độ phân giải gốc
        └─ nháp = model nền ∪ GPT cắt ×2 (ghi proposal_source)
              └─ G5 → suggested_class · SAM 3 → mask → OBB
                    └─ CỔNG S1-003 / S1-004 ── không đạt → người vẽ lô đầu
                          └─ người sửa (luật hẹp, log đổi lớp)
                                └─ đủ vết / lớp? (S1-002 theo vết) ── chưa → lô tiếp
                                      └─ tinh chỉnh từ model nền   [FEW_SHOT_ADAPTED]
                                            └─ giữ nếu tốt hơn trên gold (J18) → lặp
DEPLOY chỉ khi FID-000 tầng 1 YES + tầng 2 YES
```
**Độ tin cậy:** khung — **cao** (khớp lưu đồ James + SRS đã có) · hiệu quả trên LineVue — **thấp** (chưa có N4; P2 bất lợi) · số vết cần cho khách — **chưa biết** (đo bằng đường học EXP-004 trên LineVue).

### 4.15 Phương án NGOÀI kế hoạch hiện nay — GPT và Claude chưa đánh giá (Andy #313, phân tích tạm)
**4.15.1 Vì sao thiếu (tự kiểm)**
- **GPT vòng 1** chỉ trả lời Phương án 1 (CONS-024 §1: "không trả lời Q4 hướng tự do"); §7 "ba hướng bổ sung" (SAM 3 exemplar · DINOv2 retrieval · anomaly) tự ghi "**không thay thế Phương án 1**". GPT **vòng 2** (có Phần 2 tự do) chưa có.
- **Claude** (nội bộ Q8 + CONS-026 §4.14) chỉ **xếp hạng lại H1–H5 do chính phiếu đưa ra** và vá kiến trúc Copilot → không có phương án mới (cùng thiên lệch §3a). Không ai phân tích H3 dù phiếu liệt kê.

**4.15.2 Mười phương án khác — Claude đánh giá so với kế hoạch hiện nay (C1–C4, §4.0)**
Tất cả là **V3** (chưa đo trong dự án); chỗ có số cũ ghi mã. Không ghi số VRAM / độ chính xác của model ngoài vì chưa đo — phải đo trên GPU 6 GB này.
| # | Phương án | Ý chính | Hợp đề bài (prompt + anchor) | Bằng chứng có | Rủi ro / chi phí | Đánh giá |
|---|---|---|---|---|---|---|
| X1 | **Open-vocabulary detector** (Grounding DINO · OWLv2 có truy vấn bằng ảnh · YOLO-World) — phiếu H3 | box từ **chữ** hoặc **ảnh mẫu**, không train, chạy local | **rất hợp** — đúng nghĩa đen "prompts + anchors" của J01 | chưa có; Qwen / VLM local tìm box hỏng (A9, Hc3) gợi ý model học trên vật phổ thông có thể yếu với vết 13–19 px | rẻ; VRAM phải đo | **THÊM — thử nhanh Metric A trên Hydro** (cạnh N2 / N7); nếu thua GPT cắt ×2 thì dừng |
| X2 | **Tự huấn luyện (self-training / teacher–student)** trên ảnh LineVue **không nhãn**: model nền nháp → giữ box độ tin cậy cao → train lại, lặp | giảm công người của H6 | trung tính | chưa có; He1 cho thấy nháp kém nguy hiểm | **tự học sai** (nháp sai tự củng cố); bắt buộc chấm mỗi vòng trên gold | **ĐỂ SAU N4** — chỉ làm khi model nền qua cổng; là bản mở rộng H6, không thay H6 |
| X3 | **Chọn ảnh chủ động (active learning)** cho lô Stage 1 (J09 "next batch"): ưu tiên ảnh model không chắc / đa dạng video | cùng số giờ người, nhãn có ích hơn | trung tính | LineVue nhiều khung gần trùng (70,7 % cặp liền kề — Ha3) → chọn ngẫu nhiên lãng phí | rẻ, không đổi lưu đồ | **THÊM vào FID-009** (Stage 1) — cộng với thu gọn khung (bước 4) |
| X4 | **Tăng cường miền cho Hydro** trước khi train: đổi nền / màu / mờ / tỉ lệ / xoay cho giống LineVue | thu hẹp khoảng cách miền P3 khi chưa có nhãn LineVue | trung tính | chưa có; FID-003 §2 hiện **loại** "dán nền ngẫu nhiên" | có thể làm model học nền giả; đổi FID-003 cần Andy | **ĐỂ SAU N4** — chỉ khi N4 cho chuyển miền kém; là EXP riêng, Andy quyết đổi FID-003 |
| X5 | **Phân loại theo ô** (ô dải cáp có lỗi / không, rồi mới gọi tên) | nhãn rẻ hơn box; dùng cho xếp hạng R@10 (SRS-S1-006) | trung tính | R11 DINOv2 cả ảnh AUROC 0,845 (cấp ảnh) | vị trí thô; không ra box chuẩn | **ĐỂ SAU** — chỉ như bộ xếp hạng nháp, không thay detector |
| X6 | **Tinh chỉnh VLM local** (Qwen3-VL 2B, LoRA / QLoRA) trên box + thuộc tính Hydro | giữ giao diện prompt, chạy local, gọi tên theo G5 | hợp | Hf4: 2B fp16 **sát trần VRAM** 6 GB; 4B nf4 lỗi khi nạp | train nặng, có thể không vừa 6 GB | **KHÔNG lúc này** — vượt phần cứng; xem lại nếu có GPU lớn hơn |
| X7 | **Bất thường trước, gọi tên sau** (PatchCore / AnomalyCLIP → vùng → lớp) | không cần nhãn lỗi | trung tính | Hc4: chỉ tìm ra 21–28 % vết; bản đồ không tách vết bám / mốc khỏi cáp lành (AUROC 0,48–0,60) | đã thử ở dự án trước | **KHÔNG** — số cũ yếu (cũng là T6 GPT, đã bỏ ở #311) |
| X8 | **Phân đoạn trước** (Mask2Former / SAM 3 toàn dải) thay detector box | mask là đầu ra cuối của đề bài | trung tính | Hd2: lớp mảnh / dài (spaced 0,28) mask khó nhất; LVL-EXP-010 mask long scratch / bent = 0 | không tốt hơn box ở lớp khó | **KHÔNG** — giữ box → SAM 3 (A8, Hd3) |
| X9 | **Chưng cất từ GPT**: GPT (G5) gán thuộc tính cho nhiều crop → train bộ phân loại nhỏ local | bỏ phụ thuộc API khi chạy thật | hợp | chưa có; cần N1 chứng minh G5 đúng trước | lỗi GPT thành lỗi model; LineVue phải theo QĐ 171; không dùng ảnh gold | **ĐỂ SAU N1** — chỉ khi G5 thắng |
| X10 | **Sinh vết giả** (dán / vẽ lỗi tổng hợp lên cáp lành) | thêm mẫu lớp hiếm (bent, welded) | trung tính | chưa có | khoảng cách thật / giả; tốn công | **KHÔNG lúc này** — xem lại cho bent nếu vẫn 0 sau Stage 2 |

**4.15.3 Kết luận (tạm)**
- **Không phương án nào ở trên đủ cơ sở thay kế hoạch hiện nay** (C1–C4) — đa số chưa có số, vài cái đã có số xấu (X7, X8) hoặc vượt phần cứng (X6).
- **Thêm ngay (rẻ):** **X1 open-vocab** — thử Metric A trên Hydro, vì đây là cách **sát chữ đề bài nhất** ("prompts + anchors") mà chưa ai đo; **X3 chọn ảnh chủ động** cho Stage 1.
- **Để sau, có điều kiện:** X2 self-training + X4 tăng cường miền (sau N4) · X9 chưng cất (sau N1) · X5 (sau khi có detector).
- **Không:** X6, X7, X8, X10 (lúc này).
- Khi có **GPT vòng 2 Phần 2** → đối chiếu bảng này; nếu GPT / Grok / Copilot đưa phương án ngoài 10 dòng trên → thêm dòng.

> **ANDY ĐỒNG Ý (2026-10-31, hàng đợi #314): "đồng ý"** — áp cho §4.15: **thêm X1** (open-vocabulary detector — thử Metric A trên Hydro, cạnh N2 / N7; thua GPT cắt ×2 thì dừng) → mã **N8** trong kế hoạch · **thêm X3** (chọn ảnh chủ động cho lô Stage 1) → ghi vào FID-009 khi viết · để sau có điều kiện: X2, X4 (sau N4), X9 (sau N1), X5 · không làm lúc này: X6, X7, X8, X10. Đồng ý hướng — QĐ chính thức khi kết luận (#293).

### 4.16 Q9 + Q10 — Gold "2 tầng" có nên không; khách cùng miền / khác miền giữ gì, làm mới gì (Andy #315, phân tích tạm)
> **Tóm tắt (Andy #316 "ghi báo cáo"):** (1) "gold 2 tầng" của các AI **trùng chữ** với 2 tầng của FID-000 → gọi là **2 mức nhãn**: VỊ TRÍ (Metric A) · LỚP (Metric B / C). (2) **Nên làm** — 4 / 4 nguồn + F1, F2, Ha2; luật FID-007 D1 / C5 / B3 đã cho gold ghi "box chắc, lớp chưa chắc"; thiếu cách chấm tách (FID-000 v0.7). (3) Gold LineVue thêm: **kiểm hiệu chỉnh người trên Hydro = trần mức lớp** · vẽ lặp ~10 ảnh · cặp hay nhầm → dễ dãi bất định · mức lớp LineVue gọi là "đồng thuận với người vẽ gold" · không trần cứng. (4) **Cùng miền:** giữ taxonomy, card, model nền, chuẩn hoá, chặn rò, FID-000, pipeline; làm mới gold nhỏ, tập hiệu chỉnh, kiểm miền, tinh chỉnh. (5) **Khác miền:** giữ toàn bộ **"cách làm"** (chặn rò, cổng train, FID-000, quy trình gold, cơ chế G5, mẫu card, mã model, pipeline / lưu đồ James); làm mới toàn bộ **"nội dung miền"** (chuẩn chuyên gia, taxonomy, card, thuộc tính, gold, trọng số model, phần chuẩn hoá riêng đối tượng); **phần đắt nhất là dựng chuẩn chuyên gia** nếu khách chưa có.

**4.16.1 ⚠️ Trùng chữ "2 tầng" — phải đổi tên trước khi dùng**
- Copilot / Grok / Claude Q9 "gold 2 tầng" = tầng 1 **"có phải lỗi không"** (vị trí) · tầng 2 **"đúng lớp Hydro không"**.
- **FID-000 v0.6 (APPROVED) đã dùng "2 tầng" cho nghĩa khác:** tầng 1 = **chất lượng kỹ thuật** · tầng 2 = **hiệu quả quy trình** (giờ người) — §3.3.
- → Dùng chung chữ sẽ lẫn. Đề xuất gọi ý Q9 là **2 mức nhãn của gold**: **mức VỊ TRÍ** (box) và **mức LỚP** (lớp + mức S1 + bất định) — chấm bằng **Metric A** (vị trí) và **Metric B / C** (lớp) của §4.12. Không thêm "tầng" thứ ba vào FID-000.

**4.16.2 Có nên làm gold 2 mức nhãn không — CÓ (4 / 4 nguồn + số)**
| Lý do | Số / nguồn |
|---|---|
| Người vẽ gold khớp **lớp** chuyên gia chỉ ~55 % | Andy 11 / 20 (F2) |
| Chính chuyên gia Hydro cần ≥ 4 người, 5 vòng mới thống nhất luật | F1 (bài báo CableInspect-AD) |
| Vị trí ("có lỗi ở đây") đáng tin hơn lớp | Copilot "Defect? rất đáng tin" · Grok "tầng có lỗi tin được hơn tầng lớp" (V3, hợp lý) |
| Cùng một vết qua khung, mức thay đổi | 53 / 193 nhóm Hydro có ≥ 2 mức (Ha2); FID-007 C1: mức là thuộc tính từng khung |
**Đã có sẵn trong AutoLine:** FID-007 **D1** (bất định cấp vùng + `uncertainty_reason`) · **C5** (`khong_do_duoc`, `dung_ranh_gioi`) · **B3** (hai lớp không tách được → không vẽ 2 box, dùng bất định) — tức gold **đã** ghi được box chắc + lớp chưa chắc. **Thiếu:** cách **chấm tách** 2 mức (Metric A / B — §4.12, đề xuất FID-000 v0.7) và cách **báo trần** mức lớp.

**4.16.3 Gold LineVue — đề xuất thêm (V3)**
| # | Việc | Vì sao | Ở đâu |
|---|---|---|---|
| G-1 | **Kiểm hiệu chỉnh người vẽ trên Hydro trước khi vẽ gold LineVue**: bài kiểm mới (box Hydro chưa thấy, giấu lớp) sau pilot + bảng hướng dẫn → số khớp lớp / mức với chuyên gia | đó là **trần mức lớp** của gold LineVue — báo cạnh mọi số tầng lớp LineVue | FID-007 T10 / T11 (ALN-044) + FID-002 |
| G-2 | **Vẽ lặp** ~10 ảnh sau ≥ 1 ngày → tự nhất quán vị trí + lớp | trần thứ hai (người với chính mình) | FID-002 |
| G-3 | Ở **cặp người hay nhầm** (bent ↔ spaced, broken ↔ crushed, deposit ↔ welded… — 9 câu F2) → **dễ dãi dùng bất định** hơn ép lớp | giảm nhãn lớp sai trong gold | FID-002 + luật D1 |
| G-4 | **Mức LỚP trên LineVue ghi là "đồng thuận với người vẽ gold"**, không gọi "đúng chuẩn chuyên gia"; "đúng chuẩn chuyên gia" chỉ đo trên **Hydro** | không có chuyên gia LineVue (Grok "chuyên gia rà mẫu nhỏ" không làm được) | FID-000 v0.7 |
| G-5 | Người thứ hai vẽ một phần (nếu có) → đo đồng thuận giữa người | ước lượng nhiễu nhãn | tuỳ chọn, Andy quyết |
| G-6 | Gold = 2 video giữ riêng, vẽ mù, **không bao giờ train / chọn cấu hình**; KTC chỉ phản ánh bất định giữa vết (FID-000 §3.9) → mọi kết luận ghi "trên tập video gold vX" | đã là luật | FID-002 / FID-000 |
**Trần thực tế mức lớp:** không đặt số cứng — Copilot "85–90 %" **không nguồn**; Grok "0,5–0,65" khớp F2; trần thật = **G-1 + G-2 đo được**.

**4.16.4 Khách CÙNG MIỀN (cáp điện, khách khác) — giữ gì, làm mới gì**
| Giữ (dùng lại) | Làm mới cho khách |
|---|---|
| taxonomy 7 lớp Hydro + mức + luật vẽ (nếu khách chấp nhận chuẩn Hydro) | **gold nhỏ vẽ mù của khách** (luôn luôn — 4 / 4 nguồn) |
| card lớp + card thuộc tính T1–T11 + luật 7 cặp + từ điển (có phiên bản) | **tập hiệu chỉnh** ngưỡng (video khác gold) |
| model nền Hydro (+ LineVue khi đủ) — `ZERO_SHOT_PRETRAINED` | **kiểm miền**: cỡ dây / cỡ sợi (SRS-DATA-006: LineVue có 3 cỡ dây), nền, góc |
| chuẩn hoá: tìm dải cáp, tô nền, cỡ sợi ≈ 75 px | **tinh chỉnh** khi đủ vết / lớp (§4.11.5) → `FEW_SHOT_ADAPTED` |
| chặn rò (FID-013), chia theo video / vết, cổng train, provenance, FID-000, pipeline, CVAT | **phân bố lớp của khách** (LineVue ≠ Hydro) → báo theo lớp, không dùng số gộp |
| prompt tìm vùng trung tính, cắt dải ×2, SAM 3 box → mask | |

**4.16.5 Khách KHÁC MIỀN (lò hơi, thiết bị công nghiệp…)**
Grok Q10 (b): *"Giữ được: hạ tầng chống rò, chuẩn hoá, cổng train, quy trình gold. Phải làm lại: taxonomy, class card, gold, và gần như toàn bộ model."* — **đúng hướng, nhưng chưa tách đủ**:
| Thành phần | Grok | Claude chỉnh |
|---|---|---|
| Chặn rò, cổng train, provenance, manifest sha | giữ | **giữ nguyên** (không phụ thuộc miền) |
| **Thước đo FID-000** (đơn vị, ghép, KTC, 3 trạng thái, Metric A / B / C, giờ người) | (không nêu) | **giữ nguyên** — "một thước" cho mọi miền (FID-000 §1) |
| Quy trình gold (vẽ mù, không train, bất định D1, vẽ lặp, kiểm hiệu chỉnh người) | giữ | **giữ quy trình**, **làm mới dữ liệu gold** |
| Chuẩn hoá ảnh | giữ | **chỉ giữ khung** (tách vùng đối tượng → tô nền → thước tỉ lệ); **phần riêng cáp làm lại**: tìm dải cáp → tìm vùng thiết bị; cỡ sợi 75 px → vật tham chiếu tỉ lệ của miền mới |
| Taxonomy, card lớp | làm lại | làm lại — **từ chuyên gia của khách**; giữ **mẫu card + 7 luật viết card** (§4.7.7) |
| Card thuộc tính T1–T11 + luật cặp + từ điển | (không nêu) | **giữ cơ chế G5** (thuộc tính → luật → `suggested_class`), **làm lại nội dung** thuộc tính / luật / ngưỡng |
| Model | làm lại gần như toàn bộ | **trọng số** model nền Hydro không dùng được → cold start từ VLM + người; **giữ mã train / suy luận** (RF-DETR, SAM 3, VLM prompt, open-vocab N8, SAM 3 exemplar N7) |
| Pipeline, CVAT, lưu đồ James | (không nêu) | **giữ nguyên** — lưu đồ James vốn viết cho "lớp mới của khách mới" |
| **Chuẩn chuyên gia của miền mới** | (không nêu) | **phần đắt nhất**: nếu khách không có chuẩn nhãn như Hydro, phải dựng (Hydro cần ≥ 4 chuyên gia, 5 vòng — F1). Khách phải đưa: định nghĩa lớp + mức, ảnh mẫu, **người có thẩm quyền xác nhận**, và chấp nhận gold nhỏ |
| Gộp dữ liệu với Hydro | — | **không có lợi** cho miền khác; SRS-DATA-013 chỉ gộp khi cùng chuẩn |
> **ANDY ĐỒNG Ý (2026-10-31, hàng đợi #317): "đồng ý claude"** — áp cho toàn bộ §4.16: đổi tên thành **2 mức nhãn** (vị trí / lớp, chấm Metric A / B–C — không đụng "2 tầng" của FID-000) · gold LineVue thêm G-1…G-6 (kiểm hiệu chỉnh người trên Hydro = trần mức lớp · vẽ lặp · dễ dãi bất định ở cặp hay nhầm · mức lớp LineVue = đồng thuận người vẽ) · bảng cùng miền / khác miền như trên. Đồng ý hướng — QĐ chính thức khi kết luận (#293); nội dung G-1…G-6 đưa vào FID-002 khi viết.

→ **Một câu:** khác miền **giữ toàn bộ "cách làm"** (thước, chặn rò, quy trình gold, cơ chế G5, mẫu card, pipeline, mã model) và **làm mới toàn bộ "nội dung miền"** (chuẩn chuyên gia, taxonomy, card, thuộc tính, gold, trọng số model, phần chuẩn hoá riêng đối tượng).

### 4.17 Q11 — H6 có khả thi; ngưỡng bắt đầu (group recall 0,5 / 0,6 / 0,7? "nhanh hơn vẽ tay"?); tự nhận nháp; gold nhỏ — các AI nói gì (Andy #318, phân tích tạm)
**4.17.1 Bốn nguồn**
| Điểm | Copilot Q11 | Grok Q11 | GPT vòng 1 (không có Q11 — ý liên quan) | Claude |
|---|---|---|---|---|
| H6 khả thi? | "hướng tôi chọn"; đúng ở "giữ prior chuyên gia", sai khi domain shift lớn | "khả thi, đáng theo, **điều kiện chặt**"; model mang chuẩn chuyên gia **trong phân bố đã thấy** | không đánh giá H6; giữ Stage 2 train **riêng từng khách** (bất đồng — §2.4) | khả thi, đường dài, có cổng (§4.6, §4.9) |
| Ngưỡng bắt đầu | **Group Recall > 0,5** + "workflow faster than scratch" | "nháp phải đạt **precision đủ cao** trên gold nhỏ để sửa nhanh hơn vẽ tay (He1 là phản ví dụ)" — không số | §10.4 đo đủ chi phí người (giờ vẽ / sửa, box xoá / chỉnh / thêm / sai lớp, bỏ sót, % ảnh nháp vô ích); P1-5 "nhiều FP → người chậm hơn vẽ từ đầu" — không số | dùng cổng SRS-S1-003 / S1-004 |
| Tự nhận nháp (auto-accept) | **"KHÔNG — chưa có dữ liệu nào ủng hộ"** | không, nếu chưa đo **precision theo lớp** trên gold | **D6** không để VLM tự duyệt nhãn cuối · **D13** chỉ tuyên bố tự động khi có kết quả gold độc lập · `suggested_class` ≠ `approved_class` | không (§4.1) |
| Gold nhỏ cần không? | **có** — mọi khách mới phải có small blind gold | **có** — khách cung cấp gold nhỏ vẽ mù | **có** — D10 gold không dùng làm anchor / train / tuning; D13 | có (đường găng) |
| Luật người sửa | không | xoá / thêm / sửa hình; đổi lớp chỉ khi rõ; log | người là nguồn nhãn có thẩm quyền ở Stage 1 | §4.4 + thuộc tính |
→ **4 / 4 đồng ý: gold nhỏ bắt buộc · không tự nhận nháp.** Ngưỡng: **chỉ Copilot đưa số (0,5)** — và đó **trùng ngưỡng tạm có sẵn** của FID-000 §3.8 (recall phát hiện nhóm 0,50 · Workflow Coverage 0,50 · precision 0,30), không phải số mới có căn cứ.

**4.17.2 Luật đã có (V0)** — FID-000 §3.8 + SRS-S1-004
- Tầng 1 **tạm**: recall phát hiện (nhóm, lớp) 0,50 · Workflow Coverage 0,50 · precision box 0,30.
- Tầng 2 (**cổng thật**): **tiết kiệm thời gian ≥ 20 %** + recall phát hiện lớp đủ vết **không giảm** (cận dưới hiệu ≥ −0,03). Giờ sửa gồm xoá box sai + chỉnh box lệch + vẽ thêm box sót.
- **"Ngưỡng tầng 1 được chọn lại từ mức chất lượng tối thiểu để tầng 2 đạt, không chọn tuỳ ý."**

**4.17.3 0,5 hay 0,6 hay 0,7? — Claude: không chọn bằng tay; tính ra từ giờ người**
Theo đúng luật FID-000, ngưỡng recall / precision phải **suy ra** từ điều kiện "tiết kiệm ≥ 20 %". Mô hình đơn giản cho một ảnh có N vết (V3 — mô hình, không phải số đo):
- Vẽ tay: `N · t_vẽ`
- Sửa nháp: `R·N · t_chỉnh` (box đúng phải xem + chỉnh) + `(1 − R)·N · t_vẽ` (vết sót phải vẽ) + `F · t_xoá` (box sai), với `F = R·N·(1 − P)/P`
- Điều kiện tiết kiệm ≥ 20 %: **`R · [(t_vẽ − t_chỉnh) − t_xoá·(1 − P)/P] ≥ 0,2 · t_vẽ`**
**Ví dụ minh hoạ (số giây giả định, KHÔNG phải số đo):**
| t_vẽ | t_chỉnh | t_xoá | P | Recall tối thiểu |
|---|---|---|---|---|
| 30 s | 10 s | 3 s | 0,60 | **≈ 0,33** |
| 30 s | 10 s | 3 s | 0,30 | ≈ 0,46 |
| 30 s | 20 s | 3 s | 0,60 | **≈ 0,75** |
| 30 s | 25 s | 3 s | 0,60 | **không đạt được** (vế trong ngoặc ≤ 0,2·t_vẽ / R) |
**Đọc ra:**
1. **Biến quyết định là `t_chỉnh`** (thời gian xem + sửa một box nháp đúng), không phải recall. Chỉnh box mảnh 13–19 px gần bằng vẽ lại → không ngưỡng recall nào cứu được. **He1 chính là trường hợp này**: nháp Qwen 65–96 % là box cả khung → "chỉnh" = vẽ lại → sửa chậm hơn vẽ.
2. Cùng một nháp, ngưỡng recall có thể là 0,33 hoặc 0,75 tuỳ `t_chỉnh` → **chọn 0,6 hay 0,7 trước khi đo giờ là đoán**.
3. Precision thấp chỉ hại vừa phải khi `t_xoá` nhỏ (xoá box nhanh) — hại lớn khi box sai nằm chồng vết thật (phải xem kỹ).
**Cách chốt (đề xuất):** micro-pilot **N5 / EXP-006** đo `t_vẽ`, `t_chỉnh`, `t_xoá` (phút / vết, theo lớp, cùng người, ảnh cặp theo độ khó) → thế vào công thức → ra **cặp (R, P) tối thiểu** → đó là ngưỡng tầng 1 thay cho 0,50 / 0,30 tạm. Trong lúc chưa có N5: giữ **0,50 / 0,30 tạm** (đã duyệt) **chỉ để theo dõi**, cổng quyết định vẫn là **tiết kiệm ≥ 20 % đo trực tiếp**.

**4.17.4 Tự nhận nháp + gold nhỏ (đề xuất bổ sung, V3)**
- **Không tự nhận** tới khi: precision **theo lớp** có **cận dưới KTC 95 %** ≥ ngưỡng chốt trước (logic 3 trạng thái FID-000 §3.7), trên gold — không phải trên tập sửa. Lớp INCONCLUSIVE (< 30 nhóm) → **không bao giờ** tự nhận.
- Khi đã cho tự nhận một phần: mỗi lô Stage 1 cài **ảnh canary vẽ mù** (ý từ luồng GPT §2 bước 5) để phát hiện trôi; trôi → tắt tự nhận.
- **Gold nhỏ: bắt buộc, nhưng phải nói thật về cỡ:** LineVue gần như chỉ 4 lớp (crushed ~39 %, long scratch ~30 %, spaced ~19 %, deposit ~6 %) → gold nhỏ sẽ cho kết luận theo lớp **chỉ ở vài lớp đông**; broken / welded / bent gần như chắc **INCONCLUSIVE** (QĐ 11 < 30 nhóm). Cỡ gold chốt ở FID-002 theo độ rộng KTC (FID-000 §3.9), không theo số ảnh.
> **ANDY ĐỒNG Ý (2026-10-31, hàng đợi #319): "đồng ý rất hay claude ghi vào báo cáo"** — áp cho §4.17: (1) **không chọn tay** ngưỡng recall 0,5 / 0,6 / 0,7 — ngưỡng tầng 1 **suy ra từ giờ người** bằng công thức §4.17.3, số giây đo ở **N5 / EXP-006** (`t_vẽ`, `t_chỉnh`, `t_xoá` theo lớp); tới lúc đó giữ 0,50 / 0,30 tạm **chỉ để theo dõi**, cổng quyết định = **tiết kiệm ≥ 20 %** (SRS-S1-004) · (2) **không tự nhận nháp** tới khi cận dưới KTC precision từng lớp trên gold ≥ ngưỡng chốt trước; lớp INCONCLUSIVE không bao giờ tự nhận; ảnh canary vẽ mù mỗi lô · (3) **gold nhỏ bắt buộc**, ghi rõ chỉ kết luận được vài lớp đông LineVue. Đồng ý hướng — QĐ chính thức khi kết luận (#293). **Còn chờ Andy:** định nghĩa "lớp trọng yếu" (dòng dưới).
- **"Lớp trọng yếu"** trong SRS-S1-004 ("không giảm recall lớp trọng yếu") **chưa được định nghĩa** ở đâu (V0: FID-000 ghi "lớp đủ vết") → cần Andy chốt lớp nào là trọng yếu (an toàn: broken? crushed?) trước N5.

### 4.18 Q12 — G5 "Image → Attributes → Rule Engine → 1 / 7 lớp" + câu kết Copilot "giá trị chính = model nền Hydro": các AI phản biện; có nên; lập từ điển chi tiết (Andy #320, phân tích tạm)
**4.18.1 Phản biện của các nguồn**
| Ý | Copilot | Grok | GPT vòng 1 | Claude |
|---|---|---|---|---|
| G5 có đúng hướng? | "ý tưởng tốt nhất trong toàn bộ phần classification" | "đúng hướng, đáng thử — cách công nghiệp hoá khả năng ngữ nghĩa của GPT" | **không có G5** (vòng 1); nguyên tắc liên quan: "**không để model tự đặt tên**" + **một bộ chọn trong 7 lớp + `uncertain`** → nghiêng về enum, không về thuộc tính | đúng hướng; **thuộc tính trước, không tên lớp trong prompt** (§4.7) |
| Chuẩn công nghiệp (Q12 a) | không dẫn | "gần controlled vocabulary + decision rules ở annotation công nghiệp / y tế" — **không dẫn nguồn** | — | xem 4.18.3 (SKOS / ISO 25964 — Claude biết, **chưa có REF trong dự án**, V3) |
| Thuộc tính tin được (b) | có / không: gap, protruding, deposited, melted, elongated · **không**: tỉ lệ 0,3 / 0,7 / 1,1 sợi | định tính tin được · kích thước kém | "không ngưỡng pixel; ranh giới → uncertainty" | so thô theo sợi T9 / T10 (khoảng trống ĐO) |
| Đầu ra (c) | JSON `free_text` + `attributes` | JSON tự do + thuộc tính + **lớp đề xuất** + `uncertain` | `suggested_class` ≠ `approved_class` | thuộc tính + bằng chứng + `free_text`; lớp do luật; ra `suggested_class` (Andy #306) |
| `other` (d) | không, `out_of_scope = true` | không, cờ | không tự tạo lớp mới | không (QĐ 18) |
| Cặp khó (e) | không trả lời | "luật thuộc tính, chấp nhận `uncertain` cao" — không chi tiết | — | luật 7 cặp từ REF-011, 4 / 7 tách bằng ĐO (§4.7.5) |
| **Câu kết "giá trị chính = model nền Hydro + người sửa + gold nhỏ + train lặp"** | đề xuất | **đồng ý có điều kiện**: đo transfer trước khi tin | **bất đồng**: Stage 2 train **riêng từng khách**, không model nền trước (dòng 509 còn "không trộn dữ liệu khách") | ưu tiên đầu tư nhưng = `ZERO_SHOT_PRETRAINED`, qua cổng S1-003 / S1-004; **P2**: model Hydro yếu đúng ở lớp đông LineVue |
| **Hai ý của Copilot có mâu thuẫn không?** | "G5 tốt nhất" + "giá trị chính là model nền" — không nói hai cái ghép thế nào | — | — | **không mâu thuẫn nếu phân vai**: model nền = **tìm vùng + lớp ở lớp nó mạnh** (welded, spaced, broken); G5 = **ý kiến thứ hai** ở lớp model yếu (crushed / long scratch) + cold start khi chưa có model + miền mới (cơ chế G5 dùng lại được — §4.16.5) |
→ **Đồng thuận:** G5 đúng hướng (Copilot, Grok, Claude) · không lớp `other` (4 / 4) · không số đo chính xác. **Bất đồng thật:** GPT vòng 1 thiên về **enum chọn thẳng** (→ giữ M1 trong N1) và **không** đặt model nền làm giá trị chính. **Chưa ai** dẫn được chuẩn công nghiệp, chưa ai thiết kế từ điển cụ thể.

**4.18.2 Có nên lập từ điển không — CÓ, nhưng đúng vai**
- Vai: **chỉ phủ quyết / bổ trợ** cho luật thuộc tính (thứ tự ưu tiên §4.8.2) — **không bao giờ tự sinh lớp** (giữ đúng tinh thần GPT "model không tự đặt tên"). Đầu ra cuối vẫn là `suggested_class` cho người (SRS-S1-005).
- Lợi đo được ở **N1**: M2 (chỉ thuộc tính + luật) vs M2 + từ điển (X1 §4.8.1). Không thêm gì → bỏ từ điển, giữ phần còn lại.
- Giá trị phụ không cần đo: **từ vựng chuẩn cho báo cáo gửi khách** (một lỗi một tên — đúng lý do Andy nêu G5 "công nghiệp không thể nói khác quá nhiều từ").

**4.18.3 Cấu trúc từ điển (đề xuất, V3)** — mô phỏng cách tổ chức từ vựng có kiểm soát kiểu **SKOS** (W3C) / **ISO 25964** (thesaurus): mỗi khái niệm có *nhãn ưu tiên · nhãn thay thế · nhãn ẩn · định nghĩa · ghi chú phạm vi · khái niệm liên quan*. ⚠️ Claude biết hai chuẩn này từ kiến thức chung, **chưa có tài liệu REF trong dự án** → nếu dùng làm căn cứ chính thức phải nhập REF trước.
Tệp đề xuất: `configs/class_cards/hydro7_tu_dien.yaml` (cạnh `hydro7_cards.yaml` của FID-014), có `tu_dien_version` + sha, `classes.load()` kiểm tên lớp trùng manifest.
| Khối | Trường | Ví dụ | Nguồn |
|---|---|---|---|
| **Khái niệm lớp** (7) | `pref_label` (EN, = tên taxonomy) · `nhan_vi` · `dinh_nghia_lop` (hợp các mức S1) · `pham_vi` (not-this, hard negative) · `lien_quan` (cặp REF-011) | `long scratch` · "vết xước dài" · …· not: rãnh bình thường giữa sợi · liên quan: crushed, deposit | S1 · REF-011 |
| **Nhãn thay thế** (đồng nghĩa, trỏ **1 lớp**) | `term` · `class` · `so_lan` · `do_tinh_khiet` · `nguon` · `ngay` · `nguoi_duyet` | `longitudinal scratch` → long scratch | thu từ `free_text` GPT trên **fold train Hydro** (4.18.4) |
| **Nhãn ẩn** (biến thể chữ) | số nhiều / gạch nối / lỗi chính tả | `scratches`, `long-scratch` | chuẩn hoá chữ |
| **Từ mơ hồ** (trỏ **tập ứng viên** + thuộc tính phân xử) | `term` · `ung_vien` · `phan_xu_bang` | `gouge` → {crushed, long scratch} · phân xử T9 · `abrasion` → {long scratch, …} · T8 / T9 | B6 (17 / 10) + thu thập |
| **Từ chung chung** (không mang lớp) | `damage`, `defect`, `wear` | → bỏ phiếu trắng | — |
| **Ngoài phạm vi** | `rust`, `corrosion`, `mold`, `paint`, `shadow`, `reflection`, `vegetation`, `clamp`, `ruler` | → cờ `out_of_scope` (K6) | FID-007 A2, QĐ 18 |
| **Phủ định / bình thường** | `normal`, `intact`, `no defect` | → K7 | — |
| **Thuộc tính T1–T11** | `look_for` · `not_this` · `unclear_when` · giá trị cho phép | §4.7.4 | REF-011 SUY / ĐO |
| **Luật** | bảng lớp ← thuộc tính (bắt buộc / hỗ trợ / loại trừ) + 7 luật cặp + điều kiện `uncertain` | §4.7.5 | S1 · ĐO · SUY |
Mỗi dòng có `nguon` ∈ {S1, ĐO, SUY, GPT-quan-sát} — để biết dòng nào có cơ sở chuyên gia.

**4.18.4 Quy trình lập + khoá (đề xuất, V3)**
1. **Hạt giống:** 7 khái niệm từ manifest + S1; thuộc tính + luật từ REF-011; ngoài phạm vi từ FID-007 A2; từ mơ hồ ban đầu từ B5 / B6 (ghi `nguon: LVL`, **chỉ dùng làm gợi ý**, vì đo trên gold LineVue cũ).
2. **Thu thập trên Hydro fold train** (không phải fold chấm): GPT lượt 2 xuất `free_text` cho crop box chuyên gia → đếm từ theo **lớp chuyên gia thật** → mỗi từ có phân bố lớp. Chi phí cỡ một nhánh N1 (~1 USD).
3. **Luật xếp từ (chốt trước):** từ có **≥ n lần** và **≥ x %** rơi vào 1 lớp → nhãn thay thế; rải ≥ 2 lớp (mỗi lớp ≥ y %) → từ mơ hồ với tập ứng viên = các lớp đó; còn lại → chung chung. n / x / y chọn trên fold train, **không** trên fold chấm (gợi ý xuất phát n = 3, x = 80 %, y = 20 % — V3).
4. **Andy duyệt** bản người (HTML như REF-011): bỏ / sửa từng dòng; ghi `nguoi_duyet`.
5. **Khoá:** `tu_dien_version` + sha; **canary test**: từ lạ → bỏ phiếu trắng (K3) · từ mơ hồ không ép lớp (K2) · từ ngoài phạm vi → cờ (K6) · từ phủ định + thuộc tính `yes` → `uncertain` (K7) · sửa 1 dòng mà không đổi version → test đỏ.
6. **Chấm (N1):** chỉ trên fold chấm; từ mới gặp → hàng chờ, **không sửa trong lượt chấm** (chặn rò §4.8.3).
7. **Lặp:** sau mỗi lô (Hydro fold khác, LineVue video không thuộc gold) → thêm từ → version mới → Andy duyệt.
**Chuẩn hoá chữ trước khi tra:** chữ thường · bỏ dấu câu · đưa về số ít · ghép cụm dài nhất trước (`surface scratch` trước `scratch`) · chỉ tiếng Anh.
**Cỡ dự kiến:** 7 khái niệm · ~5–20 nhãn thay thế / lớp · ~10–20 từ mơ hồ · ~10 từ ngoài phạm vi — nhỏ, người đọc hết được.
**Thuộc về:** FID-014 v0.2 (khai báo lớp, J01) — cùng card lớp + card thuộc tính; code tra từ điển = một phần `declare.py` / module luật.

**4.18.5 CHỐT ĐỊNH DẠNG + NỘI DUNG MẪU (Andy #321 "phải chi tiết là gì, json hay thế nào, chốt lại nội dung viết vào là gì")** — bản nháp cho FID-014 v0.2; **chưa tạo tệp** (FID-014 còn DRAFT — AIMS: không làm khi FID chưa APPROVED)
| Tệp | Định dạng | Vì sao | Ai đọc / ghi |
|---|---|---|---|
| ① `configs/class_cards/hydro7_tu_dien.yaml` — từ điển + card thuộc tính + luật | **YAML** | người duyệt đọc được, có chú thích, cùng kiểu `hydro7_manifest.yaml`; sha + version như manifest | Andy duyệt · code đọc |
| ② `configs/prompts/vlm_thuoc_tinh.schema.json` — khuôn đầu ra GPT lượt 2 | **JSON Schema** | API GPT nhận JSON có kiểu + enum → GPT **không thể** trả giá trị ngoài danh sách | code gửi kèm prompt |
| ③ `runs/<EXP>/goi_ten.jsonl` — kết quả engine từng vùng | **JSON** (một dòng / vùng) | máy đọc, chấm FID-000, truy vết | code ghi · chấm điểm đọc |

**① Từ điển — YAML (mẫu: khối đầu + 1 lớp đầy đủ + 1 luật cặp; 6 lớp còn lại cùng khuôn)**
```yaml
# hydro7_tu_dien.yaml — từ điển kỹ thuật + card thuộc tính + luật (FID-014 v0.2, nháp)
tu_dien_id: ALN-HYDRO-7-TUDIEN
tu_dien_version: '0.1.0'
taxonomy_id: ALN-HYDRO-7          # phải khớp hydro7_manifest.yaml
taxonomy_version: '1.0.0'
categories_sha256: 9bf79c61443550001ff428158c5f8ab004ca853989084274106ba137349492de
chuan_hoa_chu: [lowercase, bo_dau_cau, so_it, ghep_cum_dai_nhat_truoc]   # chỉ tiếng Anh

thuoc_tinh:                        # card THUỘC TÍNH — phần duy nhất gửi GPT (không có tên lớp)
  T7_flattened:
    hoi: "Is the strand surface flattened or dented (shape deformed)?"
    gia_tri: [yes, no, unclear]
    look_for: "strand cross-section looks pressed flat or dented"
    not_this: "shadow from a clamp; colour change only"
    unclear_when: "only the colour changes, shape cannot be judged"
    nguon: SUY                     # REF-011 §2
  T8_groove_along:
    hoi: "Is there a thin line or groove running along the strand direction?"
    gia_tri: [yes, no, unclear]
    look_for: "thin mark parallel to the strand"
    not_this: "normal highlight on a strand edge; seam between two strands"
    unclear_when: "mark is very short"
    nguon: SUY
  T9_extent:
    hoi: "How long is the damage along the cable, compared with the width of one strand?"
    gia_tri: [short, long, unclear]   # short ≈ tới ~5 sợi · long ≈ ≥ 10 sợi · giữa → unclear
    nguon: ĐO                      # crushed dài 2,4–3,6 sợi (p75 light 4,2) · long scratch 18,8–23,1 (p25 light 12,6)
  # T1 … T6, T10, T11: cùng khuôn (bảng §4.7.4)

lop:
  - pref_label: long scratch       # = tên trong manifest (classes.load kiểm)
    class_id: 4
    nhan_vi: vết xước dài
    dinh_nghia_lop: "A scratch along the strand; its width may be smaller or bigger than 1/3 of a strand width."
    dinh_nghia_lop_nguon: "ghép 2 mức S1 (light / important) — không thêm ý"
    muc_s1:                        # nguyên văn manifest — chỉ cho NGƯỜI, không gửi GPT
      light: "Scratch width smaller than 1/3 of a strand width."
      important: "Scratch width bigger than 1/3 of a strand width."
    co_dien_hinh_soi: {light: [18.8, 1.7], important: [23.1, 5.1]}   # dài × cao, trung vị (ĐO, REF-011 §1)
    luat:
      bat_buoc: {T8_groove_along: yes, T9_extent: long}
      loai_tru: [{T7_flattened: yes, T9_extent: short, sang: crushed}]
    pham_vi_khong_phai: ["normal strand edge highlight", "seam between two strands"]
    lien_quan: [crushed, deposit]  # cặp REF-011 §2
    nhan_thay_the: []              # ĐỂ TRỐNG — điền sau bước thu từ trên fold train (4.18.4 bước 2–4)
    nhan_an: [scratches, long-scratch]
    vi_du_nguoi: "ALN-REF-011/mau_51.json → long scratch"   # ảnh mẫu chỉ cho người

tu_mo_ho:                          # trỏ TẬP ứng viên — không ép lớp
  - term: gouge
    ung_vien: [crushed, long scratch]
    phan_xu_bang: T9_extent
    nguon: "LVL B6 — 17 crushed / 10 long scratch (gợi ý, đo trên gold LineVue cũ)"
  - term: abrasion
    ung_vien: [long scratch]       # chờ thu thập xác nhận / mở rộng
    phan_xu_bang: T8_groove_along
    nguon: "LVL B5 (gợi ý)"
tu_chung_chung: [damage, defect, wear, anomaly]          # → bỏ phiếu trắng
ngoai_pham_vi: [mold, shadow, discolouration, corrosion, crack, paint, reflection, vegetation, clamp, bolt, ruler]   # FID-007 A2 + phần cứng
phu_dinh: [normal, intact, no defect, undamaged]

luat_cap:                          # 7 cặp REF-011 §2
  - cap: [crushed, long scratch]
    tach_bang: T9_extent
    loai_bang_chung: ĐO
    khi_khong_tach: uncertain
  - cap: [bent strand, spaced strand]
    tach_bang: null                # chưa có luật chuyên gia (vết C1:036_00)
    loai_bang_chung: null
    khi_khong_tach: uncertain      # luôn luôn
  # 5 cặp còn lại: cùng khuôn (bảng §4.7.5)

lich_su:
  - {tu_dien_version: '0.1.0', ngay: '2026-10-31', ly_do: 'nháp CONS-026 §4.18.5'}
```

**② Khuôn đầu ra GPT lượt 2 — JSON Schema (rút gọn)**
```json
{
  "type": "object",
  "required": ["region_id", "attributes", "evidence", "free_text"],
  "properties": {
    "region_id": {"type": "string"},
    "attributes": {
      "type": "object",
      "required": ["T1_gap","T2_lower_layer","T3_cut_end","T4_off_path","T5_material_on_top",
                   "T6_fused","T7_flattened","T8_groove_along","T9_extent","T10_span","T11_out_of_scope"],
      "properties": {
        "T7_flattened":    {"enum": ["yes", "no", "unclear"]},
        "T8_groove_along": {"enum": ["yes", "no", "unclear"]},
        "T9_extent":       {"enum": ["short", "long", "unclear"]},
        "T10_span":        {"enum": ["one", "several", "unclear"]},
        "T11_out_of_scope":{"enum": ["yes", "no"]}
      },
      "additionalProperties": false
    },
    "evidence":  {"type": "string", "maxLength": 80},
    "free_text": {"type": "string", "maxLength": 80}
  },
  "additionalProperties": false
}
```
→ **Không có trường lớp** trong đầu ra GPT (nhánh M2). Thuộc tính đứng **trước** `free_text` (thứ tự sinh).

**③ Kết quả engine từng vùng — JSON (một dòng / vùng, ví dụ)**
```json
{"region_id": "h_c1_000123_r03",
 "proposal_source": "gpt_l1",
 "mode": "ZERO_SHOT_PROMPT",
 "attributes": {"T7_flattened": "no", "T8_groove_along": "yes", "T9_extent": "long", "T10_span": "one", "T11_out_of_scope": "no"},
 "free_text": "longitudinal scratch",
 "rule_path": ["long scratch: bat_buoc T8=yes, T9=long"],
 "lexicon": {"term": "longitudinal scratch", "match": "khong_co_trong_tu_dien", "effect": "bo_phieu_trang"},
 "votes": ["long scratch", "long scratch", "long scratch"],
 "suggested_class": "long scratch",
 "status": "suggested",
 "uncertainty_reason": null,
 "versions": {"taxonomy": "1.0.0", "annotation_policy": "1.1.0", "tu_dien": "0.1.0", "prompt": "<sha>", "schema": "<sha>"}}
```
`status` ∈ {`suggested`, `uncertain`, `out_of_scope`} · `uncertainty_reason` ∈ {`khong_dau_hieu`, `thuoc_tinh_xung_dot`, `luat_cap_chua_co`, `tu_dien_phu_quyet`, `phieu_lech`, `phu_dinh`} (K1–K8 §4.8.2). ⚠️ Các mã lý do này **mới** — phải khớp hợp đồng `uncertainty_reason` của FID-007 D1 / FID-002 (đang có `khong_do_duoc`, `dung_ranh_gioi` — C5) → bổ sung khi viết FID-014 v0.2.
**Người duyệt trong CVAT thấy:** `suggested_class` + `evidence` + lý do nếu `uncertain` — người chọn lớp cuối (SRS-S1-005).

**4.18.6 BẢN ĐẦY ĐỦ (Andy #322 "chi tiết hơn") — nháp nội dung FID-014 v0.2; chưa tạo tệp**
Nguồn mọi số / chữ: `configs/taxonomy/hydro7_manifest.yaml` (S1 nguyên văn) · `ALN-REF-011/huong_dan_phan_biet.html` §1 (ĐO: dài × cao theo sợi, trung vị theo lỗi, số lỗi) · §2 (7 cặp, SUY). Nhãn `nguon` từng dòng: S1 / ĐO / SUY / LVL (gợi ý).

**(a) `hydro7_tu_dien.yaml` — đủ 11 thuộc tính · 7 lớp · 7 luật cặp**
```yaml
tu_dien_id: ALN-HYDRO-7-TUDIEN
tu_dien_version: '0.1.0'
taxonomy_id: ALN-HYDRO-7
taxonomy_version: '1.0.0'
annotation_policy_version: '1.1.0'
categories_sha256: 9bf79c61443550001ff428158c5f8ab004ca853989084274106ba137349492de
levels_sha256: 9b1df52aafc0475d3023b6b25abc0e5a69aa74f32ba3b8cd4df13f4fda6dea45
chuan_hoa_chu: [lowercase, bo_dau_cau, so_it, ghep_cum_dai_nhat_truoc]

# ───────── CARD THUỘC TÍNH — phần DUY NHẤT gửi GPT lượt 2 (không có tên lớp) ─────────
# unclear tính là "không đạt" khi xét luật bắt buộc.
thuoc_tinh:
  T1_gap:
    hoi: "Is there a gap opening between two adjacent strands?"
    gia_tri: [yes, no, unclear]
    look_for: "two neighbouring strands pulled apart, strands stay roughly straight"
    not_this: "the normal dark seam between strands"
    unclear_when: "the seam only looks slightly wider"
    nguon: SUY
  T2_lower_layer:
    hoi: "Through that gap, is a lower layer of strands visible?"
    gia_tri: [yes, no, unclear]
    look_for: "a second layer of strands seen inside the gap"
    not_this: "shadow inside the seam"
    unclear_when: "lighting hides the bottom of the gap"
    nguon: S1                      # spaced important: "Next layer of strands can be seen."
  T3_cut_end:
    hoi: "Is there a cut strand end, or a piece of strand outside the cable surface?"
    gia_tri: [yes, no, unclear]
    look_for: "a clean cut across one strand, or a strand piece lifted out of the cable outline"
    not_this: "glare spot on a strand edge; image border; clamp edge"
    unclear_when: "the end is out of focus"
    nguon: S1                      # broken complete / extracted
  T4_off_path:
    hoi: "Does one continuous strand leave its normal helical path (bulge or kink)?"
    gia_tri: [yes, no, unclear]
    look_for: "a long section of one strand pushed out of the lay, no cut"
    not_this: "perspective curvature of the whole cable"
    unclear_when: "only the outline changes"
    nguon: S1                      # bent: "Distortion …"
  T5_material_on_top:
    hoi: "Is there foreign material lying on top of the strands, with strand shape intact underneath?"
    gia_tri: [yes, no, unclear]
    look_for: "a patch sitting on the surface; strand edges still visible below or around it"
    not_this: "dirt on the background; reflection"
    unclear_when: "cannot tell whether it sits on top or is fused into the strands"
    nguon: SUY
  T6_fused:
    hoi: "Are strands merged together or is there melted / beaded metal?"
    gia_tri: [yes, no, unclear]
    look_for: "individual strands lose their outline and join; melted look"
    not_this: "a deposit sitting on top"
    unclear_when: "strands still identifiable (welded superficial can look like a deposit)"
    nguon: S1                      # welded partial: "Strands are fused together."
  T7_flattened:
    hoi: "Is the strand surface flattened or dented (shape deformed)?"
    gia_tri: [yes, no, unclear]
    look_for: "strand looks pressed flat or dented"
    not_this: "shadow from a clamp; colour change only"
    unclear_when: "only the colour changes"
    nguon: SUY
  T8_groove_along:
    hoi: "Is there a thin line or groove running along the strand direction?"
    gia_tri: [yes, no, unclear]
    look_for: "thin mark parallel to the strand"
    not_this: "normal strand edge highlight; seam between strands"
    unclear_when: "the mark is very short"
    nguon: SUY
  T9_extent:
    hoi: "How long is the damage along the cable, compared with the width of one strand?"
    gia_tri: [short, long, unclear]
    dinh_nghia: "short ≈ up to about 5 strand widths · long ≈ 10 or more · between → unclear"
    nguon: ĐO                      # khoảng trống: crushed p75 light 4,2 sợi ↔ long scratch p25 light 12,6 sợi
  T10_span:
    hoi: "Is the damage confined to one strand, or does it span several strands?"
    gia_tri: [one, several, unclear]
    nguon: ĐO                      # broken partial / complete 1,7–1,8 × 1,3–1,7 · crushed 2,4–3,6 × 2,6–3,9
  T11_out_of_scope:
    hoi: "Is this region only rust colour, paint, shadow, reflection, vegetation, hardware (clamp, bolt) or a ruler, with no strand damage?"
    gia_tri: [yes, no]
    nguon: QĐ 18 + FID-007 A2

# ───────── CARD LỚP — chỉ cho luật + người, KHÔNG gửi GPT ─────────
lop:
  - pref_label: broken strand
    class_id: 1
    nhan_vi: sợi đứt / hỏng
    dinh_nghia_lop: "Damage to one single strand: modified but still connected, cut but in place, or cut with a piece outside the cable."
    muc_s1:
      partial: "The strand is modified but still connected."
      complete: "The strand is completely cut but still in place."
      extracted: "The strand is cut; part of it is seen outside of the cable."
    co_dien_hinh_soi: {partial: [1.8, 1.7, 12], complete: [1.7, 1.3, 9], extracted: [13.9, 1.6, 15]}   # dài, cao, số lỗi
    luat:
      bat_buoc_mot_trong: [{T10_span: one, T3_cut_end: yes}, {T10_span: one, T7_flattened: yes}, {T10_span: one, T4_off_path: yes}]
      loai_tru: [{T10_span: several}, {T6_fused: yes}]
    lien_quan: [crushed, bent strand, welded strand]
  - pref_label: welded strand
    class_id: 2
    nhan_vi: sợi hàn / dính do nóng chảy
    dinh_nghia_lop: "Strands affected by melting: still identifiable, fused together, or a strand disconnected by the fusion."
    muc_s1:
      superficial: "Each strand is identifiable."
      partial: "Strands are fused together."
      deep: "A strand is completely disconnected by the fusion."
    co_dien_hinh_soi: {superficial: [4.4, 2.4, 6], partial: [4.9, 3.6, 7], deep: [4.6, 3.0, 7]}
    luat:
      bat_buoc: {T6_fused: yes}
    ghi_chu: "15 / 17 nhóm welded đi kèm lớp khác (FID-007 D2)"
    lien_quan: [deposit, broken strand]
  - pref_label: bent strand
    class_id: 3
    nhan_vi: sợi cong lệch
    dinh_nghia_lop: "A continuous strand distorted off its path; distortion smaller or bigger than one strand width."
    muc_s1:
      light: "Distortion smaller than the width of a strand."
      important: "Distortion bigger than the width of a strand."
    co_dien_hinh_soi: {light: [10.3, 2.5, 15], important: [10.6, 2.7, 1]}   # important chỉ 1 lỗi — không đại diện
    luat:
      bat_buoc: {T4_off_path: yes, T3_cut_end: no}
      # KHÔNG loại trừ theo T1: nếu cả spaced cùng thoả → bước 4 luật cặp bent ↔ spaced → uncertain
    lien_quan: [spaced strand, broken strand]
  - pref_label: long scratch
    class_id: 4
    nhan_vi: vết xước dài
    dinh_nghia_lop: "A scratch along the strand; its width may be smaller or bigger than 1/3 of a strand width."
    muc_s1:
      light: "Scratch width smaller than 1/3 of a strand width."
      important: "Scratch width bigger than 1/3 of a strand width."
    co_dien_hinh_soi: {light: [18.8, 1.7, 20], important: [23.1, 5.1, 7]}
    luat:
      bat_buoc: {T8_groove_along: yes, T9_extent: long}
    lien_quan: [crushed, deposit]
  - pref_label: crushed
    class_id: 5
    nhan_vi: dập bẹp
    dinh_nghia_lop: "A short crushed (flattened) part; smaller or bigger than one strand width."
    muc_s1:
      light: "Crushed part is smaller than the width of a strand."
      important: "Crushed part is bigger than the width of a strand."
    co_dien_hinh_soi: {light: [2.4, 2.6, 24], important: [3.6, 3.9, 7]}
    luat:
      bat_buoc: {T7_flattened: yes, T9_extent: short, T10_span: several}
    lien_quan: [long scratch, spaced strand, broken strand]
  - pref_label: spaced strand
    class_id: 6
    nhan_vi: sợi hở
    dinh_nghia_lop: "Strands spaced apart; the next layer may or may not be visible."
    muc_s1:
      light: "Slightly spaced, the next layer of strands cannot be seen."
      important: "Next layer of strands can be seen."
    co_dien_hinh_soi: {light: [13.2, 3.4, 74], important: [22.3, 9.1, 22]}
    luat:
      bat_buoc: {T1_gap: yes}
      ho_tro: [{T9_extent: long}, {T2_lower_layer: yes, goi_y_muc_cho_nguoi: important}]
      # KHÔNG loại trừ theo T4 — để luật cặp bent ↔ spaced xử lý (bước 4)
    lien_quan: [bent strand, crushed]
  - pref_label: deposit
    class_id: 7
    nhan_vi: chất bám
    dinh_nghia_lop: "Material deposited on the strands; smaller or bigger than one strand width."
    muc_s1:
      light: "Deposit is smaller than the width of a strand."
      important: "Deposit is bigger than the width of a strand."
    co_dien_hinh_soi: {light: [5.7, 2.5, 32], important: [5.7, 3.8, 18]}
    luat:
      bat_buoc: {T5_material_on_top: yes, T6_fused: no}
      ho_tro: [{T9_extent: short}]
    lien_quan: [welded strand, long scratch]
# Mọi lớp: nhan_thay_the: [] (điền sau khi thu từ — 4.18.4) · nhan_an: số nhiều / gạch nối · vi_du_nguoi: ALN-REF-011/mau_51.json

# ───────── LUẬT 7 CẶP (REF-011 §2) ─────────
luat_cap:
  - {cap: [crushed, long scratch],     tach_bang: T9_extent,   short: crushed,        long: long scratch, unclear: uncertain, nguon: ĐO}
  - {cap: [spaced strand, crushed],    tach_bang: T9_extent,   short: crushed,        long: spaced strand, unclear: uncertain, nguon: ĐO}
  - {cap: [deposit, long scratch],     tach_bang: T9_extent,   short: deposit,        long: long scratch, unclear: uncertain, nguon: ĐO}
  - {cap: [broken strand, crushed],    tach_bang: T10_span,    one: broken strand,    several: crushed,   unclear: uncertain, nguon: ĐO}
  - {cap: [broken strand, bent strand],tach_bang: T3_cut_end,  "yes": broken strand,  "no": bent strand,  unclear: uncertain, nguon: SUY}
  - {cap: [deposit, welded strand],    tach_bang: T6_fused,    "yes": welded strand,  "no": deposit,      unclear: uncertain, nguon: SUY}
  - {cap: [bent strand, spaced strand],tach_bang: null,        luon: uncertain,       ly_do: "chưa có luật chuyên gia — vết C1:036_00", nguon: REF-011}

# ───────── TỪ ĐIỂN ─────────
tu_mo_ho:
  - {term: gouge,    ung_vien: [crushed, long scratch], phan_xu_bang: T9_extent,       nguon: "LVL B6 17 / 10 (gợi ý)"}
  - {term: abrasion, ung_vien: [long scratch],          phan_xu_bang: T8_groove_along, nguon: "LVL B5 (gợi ý, chờ thu thập)"}
tu_chung_chung: [damage, defect, wear, anomaly, irregularity]
ngoai_pham_vi: [mold, shadow, discolouration, corrosion, crack, paint, reflection, vegetation, clamp, bolt, ruler]
phu_dinh: [normal, intact, no defect, undamaged, clean]
nguong_xep_tu: {n_toi_thieu: 3, ty_le_mot_lop: 0.80, ty_le_ung_vien: 0.20}   # V3 — chốt trên fold train
```

**(b) Thứ tự chạy engine (mỗi vùng, mỗi lượt) — chốt trước, code theo đúng thứ tự**
| Bước | Làm gì | Kết quả |
|---|---|---|
| 0 | Kiểm JSON theo schema (c); sai → gọi lại 1 lần; vẫn sai | `status: error` (không đếm vào chỉ số gọi tên, đếm riêng) |
| 1 | `T11 = yes` | không có dấu hiệu lỗi nào `yes` → `out_of_scope` · có → `uncertain` + cờ (K6) |
| 2 | Lấy lớp có **bắt buộc** thoả (`unclear` = không thoả) | danh sách ứng viên |
| 3 | Bỏ lớp bị **loại trừ** (loại trừ chỉ dùng khi chắc chắn sang lớp khác, ví dụ broken + T10 several; **cặp có luật thì không loại trừ** — để bước 4) | ứng viên còn lại |
| 4 | 0 ứng viên → `uncertain`, `khong_dau_hieu` · 1 → lớp đó · ≥ 2 → **luật cặp** từng đôi; không phân xử được → `uncertain`, `luat_cap_chua_co` / `thuoc_tinh_xung_dot` | ứng viên luật |
| 5 | Tra `free_text` (sau chuẩn hoá chữ): phủ định + có ứng viên → `uncertain`, `phu_dinh` (K7) · nhãn thay thế trỏ lớp khác → `uncertain`, `tu_dien_phu_quyet` (K1) · từ mơ hồ mà ứng viên **ngoài** tập → `uncertain` (K2) · từ lạ / chung chung → **không tác động** (K3) · từ ngoài phạm vi → cờ | ứng viên sau từ điển |
| 6 | Bỏ phiếu: 3 lượt cùng crop (+ các khung cùng nhóm vết nếu có) — đa số ≥ 2 / 3 cùng lớp → giữ; không → `uncertain`, `phieu_lech` (K8) | `suggested_class` |
| 7 | Ghi bản ghi (d) | — |

**(c) JSON Schema đầu ra GPT lượt 2 — đầy đủ**
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ALN vlm_thuoc_tinh v0.1",
  "type": "object",
  "required": ["region_id", "attributes", "evidence", "free_text"],
  "additionalProperties": false,
  "properties": {
    "region_id": {"type": "string"},
    "attributes": {
      "type": "object",
      "additionalProperties": false,
      "required": ["T1_gap","T2_lower_layer","T3_cut_end","T4_off_path","T5_material_on_top","T6_fused",
                   "T7_flattened","T8_groove_along","T9_extent","T10_span","T11_out_of_scope"],
      "properties": {
        "T1_gap":             {"enum": ["yes","no","unclear"]},
        "T2_lower_layer":     {"enum": ["yes","no","unclear"]},
        "T3_cut_end":         {"enum": ["yes","no","unclear"]},
        "T4_off_path":        {"enum": ["yes","no","unclear"]},
        "T5_material_on_top": {"enum": ["yes","no","unclear"]},
        "T6_fused":           {"enum": ["yes","no","unclear"]},
        "T7_flattened":       {"enum": ["yes","no","unclear"]},
        "T8_groove_along":    {"enum": ["yes","no","unclear"]},
        "T9_extent":          {"enum": ["short","long","unclear"]},
        "T10_span":           {"enum": ["one","several","unclear"]},
        "T11_out_of_scope":   {"enum": ["yes","no"]}
      }
    },
    "evidence":  {"type": "string", "maxLength": 80},
    "free_text": {"type": "string", "maxLength": 80}
  }
}
```

**(d) Bản ghi kết quả engine — `goi_ten.jsonl`, các trường**
| Trường | Kiểu | Ý nghĩa |
|---|---|---|
| `region_id` · `image_id` · `group_id` | chuỗi | vùng · ảnh · nhóm vết (Hydro) |
| `proposal_source` | `gpt_l1` / `model_nen` / `sam3_exemplar` / `open_vocab` / `human` | ai tạo box (GPT vòng 1 §5.2 D) |
| `mode` | `ZERO_SHOT_PROMPT` / `ZERO_SHOT_PRETRAINED` / `FEW_SHOT_ADAPTED` | chế độ (§4.6.4) |
| `attributes` · `evidence` · `free_text` | như (c) | đầu ra GPT nguyên văn |
| `candidates_rule` | danh sách | ứng viên sau bước 4 |
| `lexicon` | `{term, match, effect}` | bước 5 (`match` ∈ alt / an / mo_ho / chung_chung / ngoai_pham_vi / phu_dinh / khong_co) |
| `votes` | danh sách | bước 6 |
| `suggested_class` | tên lớp hoặc `null` | gợi ý cho người (S1-005) |
| `status` | `suggested` / `uncertain` / `out_of_scope` / `error` | |
| `uncertainty_reason` | `khong_dau_hieu` / `thuoc_tinh_xung_dot` / `luat_cap_chua_co` / `tu_dien_phu_quyet` / `phieu_lech` / `phu_dinh` | phải bổ sung vào hợp đồng FID-007 D1 |
| `versions` | taxonomy · policy · tu_dien · prompt sha · schema sha · model GPT | truy vết, chặn đổi ngầm |

**(e) Ba ví dụ chạy từng bước (đầu vào giả định để minh hoạ luật — không phải kết quả đo)**
| Ví dụ | Thuộc tính GPT trả | Bước 2–4 | Bước 5 | Kết quả |
|---|---|---|---|---|
| **"gouge"** | T7 yes · T8 yes · T9 **short** · T10 several | crushed (T7 + short + several) và long scratch? — **không** (long scratch cần T9 long) → **crushed** | `gouge` = từ mơ hồ {crushed, long scratch} → crushed **nằm trong** tập → giữ | `suggested: crushed` |
| **khe + sợi lệch** | T1 yes · T4 yes · T3 no | spaced (T1) và bent (T4, T3 no) **cùng là ứng viên** → bước 4 luật cặp bent ↔ spaced = **luôn uncertain** | — | `uncertain`, `luat_cap_chua_co` |
| **vật bám hay hàn?** | T5 yes · T6 **unclear** | deposit cần T6 = no → **không thoả**; welded cần T6 = yes → không thoả → 0 ứng viên | `free_text` "foreign material" (từ lạ) → không tác động | `uncertain`, `khong_dau_hieu` → người chọn |

**(f) Test canary bắt buộc khi code (đỏ trước)**: lớp trong từ điển không có trong manifest → lỗi · sửa 1 dòng mà không đổi `tu_dien_version` → lỗi · GPT trả giá trị ngoài enum → `error` · từ lạ không đổi kết quả · từ mơ hồ không ép lớp · cặp bent ↔ spaced luôn `uncertain` · `T11 = yes` + dấu hiệu lỗi → `uncertain` · đổi thứ tự trường JSON không đổi kết quả · từ điển dựng từ fold đang chấm → chặn.

### 4.19 Q1 (d) — "định nghĩa chữ gần như không sửa được": Grok chưa đưa giải pháp, GPT trả lời câu khác — Claude thấy thế nào (Andy #323, phân tích tạm)
**4.19.1 Các nguồn nói gì**
| Nguồn | Cơ chế (d) | Giải pháp cho (d) |
|---|---|---|
| Grok Q1 (d) dòng 52 | "card chữ không đủ mạnh để thắng prior của model về mô tả bề mặt kim loại", nhất là bent / spaced, long scratch / crushed | **không nêu** ở Q1 (Q2–Q3 mới nói G3 + G5, card 3–5 dòng) |
| Copilot Q1 (d) dòng 223–246 | lỗi nằm ở **hình thái thị giác**, không phải ngôn ngữ | ngầm: morphology / thuộc tính (Q4, Q12) |
| GPT vòng 1 mở rộng dòng 180–240 | **trả lời Q1 của CONS-023** ("zero-shot prompt + anchor có khả thi không"), không phải Q1 (d) vòng 2. Ý gần nhất: "Prompt không tạo ra kiến thức hình ảnh mới"; card "chuẩn hoá cách gọi, chưa bảo đảm model hiểu định nghĩa chuyên gia" | không có giải pháp riêng cho (d); kết luận chung = **cổng "Good enough?" theo số đo**, không đạt → nhánh người vẽ / người sửa |
| Claude nội bộ Q1 (d) | định nghĩa Hydro dựa **thước thị giác** ("so với bề rộng sợi") model không đo được từ chữ | chữ + 1–2 ảnh mẫu ở lượt 2 (Q3) |
→ GPT **không tự mâu thuẫn** — nó trả lời câu khác (phiếu vòng 1). Ý kiến GPT về đúng câu (d) phải chờ **GPT vòng 2**.

**4.19.2 Claude: vì sao chữ không sửa được — 4 nguyên nhân, xếp theo chỗ tắc** (V3 trừ chỗ ghi số)
1. **Chữ không có gì để dạy:** card B3 "nguyên văn chuyên gia" thực chất là **chữ của mức S1**, vì Hydro **không công bố định nghĩa lớp** (REF-011: "bảng S1 chỉ định nghĩa mức, chuyên gia gán theo hình dạng"). Chữ mang ít thông tin phân biệt lớp ngay từ đầu.
2. **Tắc ở phía ảnh, không ở phía chữ:** chữ chỉ điều khiển phần **ngôn ngữ** của model; nó không làm bộ mã hoá ảnh thấy thêm chi tiết. Vết 13–19 px trên khung 1920 px đã mất khi mã hoá → định nghĩa nào cũng không cứu. Bằng chứng cùng hướng: cắt dải ×2 (đổi **ảnh**) nâng R 0,15 → 0,31 [số: A2, A3]; đổi **chữ** (B3) không đổi F1 [số: B3].
3. **Ngưỡng tương đối không đo được bằng mắt model:** "hẹp hơn 1/3 bề rộng sợi", "dài nhiều sợi" — VLM không đo được cỡ đáng tin (Grok Q12 b, Copilot Q12 cùng ý).
4. **Card đặt sai khuôn câu hỏi:** B3 đo card **trong prompt hỏi từng lớp** — khuôn gây "đồng ý giả" (B2). Card không thể sửa lỗi của khuôn. Nghĩa là B3 chỉ chứng minh "card + hỏi từng lớp" không cứu được; **chưa đo** card trong khuôn chọn một / thuộc tính.

**Điểm các AI đều bỏ sót — card chữ CÓ giúp một việc:** B6 — quy tên tự do về 7 lớp: khớp 4 / 43 (không card) → **28 / 51 (có card)** [số: B6]. Card chữ **làm từ ngữ nhất quán hơn**, chỉ không làm **đúng lớp** hơn. → Chữ có ích để **chuẩn hoá từ** (việc của từ điển, §4.18), không có ích để **dạy nhìn**.

**4.19.3 Giải pháp — đặt đúng chỗ tắc** (đã có trong báo cáo, gom lại cho (d))
| Chỗ tắc | Cách sửa | Trạng thái | Ở đâu |
|---|---|---|---|
| Ảnh thiếu chi tiết (nguyên nhân 2) | cắt dải cáp + phóng ×2 làm mặc định | **có số** (A3) | §4.10, N2 |
| Chữ phải mang dấu hiệu đơn giản, không mang tên lớp (1, 4) | G5: GPT chỉ trả **thuộc tính nhìn thấy** T1–T11 (khe, đầu sợi chìa, vật lạ…), mỗi câu một dấu hiệu, không tên lớp; luật suy lớp | chưa đo → N1 M2 vs M1 | §4.7, §4.18 |
| Cỡ tương đối (3) | chỉ so thô T9 (ngắn / dài), không số; cỡ ĐO nằm ở luật, không hỏi GPT | chưa đo | §4.18.6 |
| Cặp gần nhau (bent / spaced, long scratch / crushed) | luật cặp; không đủ dấu hiệu → **`uncertain`**, người chọn | thiết kế | §4.7.6, §4.18.6 |
| Model không có khái niệm thị giác mới | **ảnh**, không chữ: ảnh mẫu ở lượt 2 (anchor thứ 3), SAM 3 exemplar (thứ 2) | chưa đo → N1, N7 | §4.11 |
| Chỉ dạy được "nhìn" bằng **học có giám sát** | model nền Hydro (trục H6) | có số trong miền Hydro (LVL-EXP-010) | §4.6, §4.14 |

**4.19.4 Ý Claude về câu kết GPT ("giữ zero-shot / few-shot trong thiết kế, cổng Good enough? theo số đo, không đạt → nhánh người")**
- **Đồng ý** — khớp lưu đồ James (ô "Good enough?") và SRS-S1-003 / S1-004.
- **Bổ sung 2 điểm:**
  1. Cổng nên xét **theo năng lực và theo lớp**, không một cổng cho cả hệ: tìm vùng (Metric A) có thể đạt khi gọi tên (Metric B) chưa đạt → dùng GPT **vẽ box**, lớp để người chọn / `uncertain`; lớp nào đạt Metric B thì mới gợi ý lớp đó (§4.12, §4.17).
  2. "Không đạt" không bỏ zero-shot ở **khách khác miền**: ở đó không có model nền, zero-shot vẫn là nháp duy nhất (§4.16, P6).
- **Kết luận tạm cho (d):** đừng sửa chữ để mong đúng lớp. Dùng chữ cho **dấu hiệu đơn giản + từ điển**, dùng **ảnh** (cắt dải, ảnh mẫu) cho chi tiết, dùng **model nền** để học hình dạng, và chấp nhận **`uncertain`** ở cặp gần. Nếu N1 cho M2 (thuộc tính) **không hơn** M1 / M0 → GPT chỉ giữ vai **tìm vùng**, gọi tên giao model nền + người.
- Chỗ có thể sai: GPT phiên bản mới có thể đọc card tốt hơn số B3 cũ (một phiên bản, 50 ảnh) → N1 có nhánh M1 (card lớp) để kiểm.

### 4.20 PHƯƠNG ÁN TỐT NHẤT — ĐỀ XUẤT KẾT LUẬN sau khi đủ 4 nguồn (v0.20, Andy #326)
> Gộp §4.0 (bản gọn) + các khối ANDY ĐỒNG Ý (§4.7, §4.11, §4.13, §4.15, §4.16, §4.17) + GPT vòng 2 (§2.5). Là **đề xuất** của Claude (trưởng kỹ thuật, QĐ 17) — thành kết luận khi Andy chốt §4.5. Mọi số dẫn ở §2–§3; V3 = chưa đo.

**A. Nguyên tắc (nhận phê bình GPT v2 dòng 1214: "đang dành quá nhiều chú ý cho VLM gọi tên")**
Dự án chỉ cần trả lời **4 câu**, theo thứ tự giá trị; mọi việc khác phục vụ 4 câu này hoặc để sau:
| # | Câu hỏi quyết định | Trả lời bằng | Hiện có |
|---|---|---|---|
| Q-A | Model nền Hydro **tìm được vết** trên LineVue không (`ZERO_SHOT_PRETRAINED`)? | EXP-004 → N4 trên gold LineVue | **chưa có số nào** (P1) |
| Q-B | Nháp có **giảm giờ người** ≥ 20 % mà không giảm recall lớp trọng yếu? | N5 (EXP-006, crossover) | He1: nháp Qwen **chậm hơn** |
| Q-C | Người không chuyên duyệt có **làm trôi chuẩn** không? | luật duyệt + log đổi lớp + đo trên Hydro | F2: 11 / 20 |
| Q-D | Gọi tên G5 có **nhất quán + đúng hơn** GPT chọn thẳng không? | N1 trên Hydro (vài USD) | B2–B6: cách cũ hỏng |
J01 (bước 2) làm **đủ để chạy N1 một vòng** rồi khoá — không tối ưu GPT vô thời hạn. **Gold LineVue là đường găng → bắt đầu ngay, song song**, không đợi.

**B. Điểm 4 nguồn cùng ý (giữ) và điểm còn khác (giải bằng đo, không bằng phiếu bầu)**
Giữ (4 / 4, nhưng một phần phản chiếu phiếu — §3a): tiếp tục S1–S8, không đập · tách **tìm vùng / gọi tên / hình học** khi chấm · GPT không quyết tên cuối · `uncertain` + `out_of_scope`, không `other` · gold không train, gold khách bắt buộc · không tự nhận nháp lúc này · đếm theo vết độc lập · cắt dải ×2 là mặc định hiện tại.
| # | Còn khác | Phía | Cách giải | Claude nghiêng |
|---|---|---|---|---|
| B1 | Lượt 2 có đưa **tên 7 lớp** cho GPT không | Copilot / Grok / GPT v2: có · Claude §4.7.2: không | N1: **M1b** (enum + thuộc tính, prompt GPT v2) vs **M2** (chỉ thuộc tính, luật ra lớp) | M2 — vì B2 / B5 (tên kéo câu trả lời); nhưng chấp nhận số N1 |
| B2 | Từ điển kết hợp thuộc tính: **phủ quyết** hay **phải trùng** | Claude §4.18.6: phủ quyết · GPT v2: phải trùng, khác → UNCERTAIN | N1: **M3a** vs **M3b**, so độ phủ (% không `uncertain`) + đúng | M3a — B6 chỉ 28 / 51 từ có trong bảng → "phải trùng" đẩy `uncertain` rất cao; M3b an toàn hơn nếu đúng lớp quan trọng hơn độ phủ |
| B3 | Gold LineVue làm lúc nào | GPT v2: giai đoạn 3 · Claude: ngay | — | **ngay** (GPT v2 tự gọi là đường găng) |
| B4 | Anchor ở đâu | GPT v1: SAM 3 exemplar tìm vùng · GPT v2: chỉ lượt 2 | N7 giữ, **ưu tiên thấp** (một người — GPT v2 dòng 1124) | lượt 2 trước (0 / 3 ảnh), N7 sau |
| B5 | Cỡ / độ dài do ai ước | Grok: GPT số · Claude: GPT so thô · GPT v2: **máy đo** | — | **máy đo** (mục C1) |

**C. Sửa thiết kế G5 (§4.18.6) theo GPT v2**
1. **Cỡ do máy đo, không hỏi GPT** (Nhóm B): dài / rộng theo **số sợi** từ mask SAM 3 / OBB chia bề rộng sợi (chuẩn hoá sợi SRS-DATA-006, QĐ 14) · tỉ lệ dài / rộng · khoảng cách sợi · diện tích mask. Tới khi mask có thước (bước 7) → giữ T9 GPT so thô làm **tạm**, gắn cờ `size_source: vlm_coarse`; khi có mask → `size_source: mask`. Ngưỡng cỡ trong luật vẫn là nhãn **ĐO / SUY** (REF-011), chưa phải luật chuyên gia → N1 kiểm.
2. **Lượt 2 gửi ảnh gốc thu nhỏ có khung đỏ + crop** (giữ ngữ cảnh; GPT v2 dòng 277) — biến thể đo trong N1.
3. **Prompt lượt 1 = bản GPT v2** (quét có hệ thống, không giới hạn số, không bỏ ứng viên vì chưa rõ loại, báo chồng lấn, không tên lớp) **+ giữ câu "Only consider the cable itself…"** (SRS-CS-004).
4. Mỗi thuộc tính trả `value` (yes / no / unclear) + `evidence` ngắn; **bỏ `confidence` tự khai** khỏi luật (GPT v2 nguy cơ 3: confidence chưa hiệu chuẩn) — chỉ ghi để phân tích.
5. Cấu trúc mục từ điển theo **ISO 704:2022** (đối tượng · khái niệm · định nghĩa · tên gọi) — lập REF khi Andy cho; ISO 704 **không** cho luật lớp cáp.

**D. Bộ thí nghiệm GỌN cho một người (cắt từ N1–N8)**
| Đợt | Việc | Câu | Chi phí | Điều kiện |
|---|---|---|---|---|
| 0 (ngay, song song) | **FID-002 gold LineVue**: 2 video giữ riêng, cỡ mẫu theo KTC, vẽ mù, vẽ lại ~10 ảnh, 4 loại bất định | đường găng | giờ Andy | sau pilot luật vẽ (ALN-044) |
| 1 | **N1** gọi tên trên box chuyên gia Hydro (fold khoá): M0 mốc lớp đông · M1 enum · **M1b** enum + thuộc tính · **M2** thuộc tính + luật · **M3a / M3b** + từ điển; anchor **0 / 3** ảnh; 3 lượt lặp | Q-D | ~2–3 USD | FID-014 v0.2 + README duyệt |
| 2 | **N2** GPT tìm vùng Hydro: prompt cũ vs GPT v2 · zoom ×1 / ×2 / ×3 · cửa sổ chồng lấn có hợp box (thay chia đoạn); tô nền = 1 nhánh đối chứng | Q-A (nhánh VLM) | ~1–2 USD | sau N1 |
| 3 | **EXP-004** model nền Hydro 5-fold (FID-011) → **N4** trên gold LineVue + đường học 0 / 5 / 10 / 20 / 30–50 vết | **Q-A** | GPU | đợt 0 xong + FID-003 Hydro |
| 4 | **N5** công người: vẽ tay / sửa nháp GPT / sửa nháp model nền (± SAM 3), **cùng người, crossover**, 7 loại công, phút / 100 vết | **Q-B** | giờ Andy | đợt 3 |
| Sau | N7 SAM 3 exemplar · N8 open-vocab · N6 (= N1 trên LineVue) · anchor 1 / 5 | — | — | chỉ khi đợt 1–4 để lại câu chưa trả lời |
**Luật dừng J01:** N1 chạy **một vòng**; lấy nhánh tốt nhất theo tiêu chí chốt trước (§4.3) rồi khoá FID-014 — kể cả khi G5 không thắng (khi đó GPT chỉ giữ vai tìm vùng, tên do model nền + người).

**E. Gold + thước (nhận GPT v2 Q9)**
- Chấm **3 tầng nhãn** + 1 tổng: **A** có lỗi (vị trí, không lớp) · **B** đúng lớp trên vùng đúng · **G** hình học (box IoU, mask mIoU, OBB IoU, % phải vẽ lại) · **C** end-to-end. Đề xuất **FID-000 v0.7** (thêm A / B / G; mở lại `score_mask` đã hoãn ở QĐ 49 khi tới bước 7).
- **4 loại bất định** tách riêng: model không chắc · người vẽ không chắc · chuyên gia chưa thống nhất (vd bent ↔ spaced) · ngoài phạm vi → bổ sung **FID-007 D1** (bản mới, cần Andy duyệt vì FID-007 APPROVED).
- **Sửa chữ:** 11 / 20 (F2) **không phải trần của model** — là **giới hạn đo của gold LineVue** (gold người nhiễu thì model tốt hơn người vẫn bị chấm thấp). Áp cho §4.16 G-1, §4.3, §4.12.
- Đồng thuận: Andy vẽ lại sau ≥ 1 ngày (Cohen's kappa với chính mình); nếu có **người thứ hai / chuyên gia cáp** rà subset **100–150 vết** phân tầng (tăng 3 cặp nhầm, vết model bỏ sót / báo nhầm, ngoài phạm vi), làm độc lập → Krippendorff's alpha (nominal) + ma trận nhầm + KTC theo nhóm; báo 2 bản (toàn bộ / subset đồng ý). **Thuê chuyên gia = tiêu tiền → Andy quyết.**
- Báo khách gọi đúng tên gold: *"Independent operational reference labels, expert-audited on a stratified subset"* (bỏ "expert-audited" nếu không có chuyên gia).

**F. H6 + luật duyệt (nhận GPT v2 Q11, khớp §4.17)**
- 3 cổng trước khi bật "sửa nháp": **A** tìm vùng theo lớp · **B hình học** (mới) · **C** công người; điều kiện = SRS-S1-003 / S1-004 (−20 % giờ, không giảm recall lớp trọng yếu, qua gold khách) + mask / OBB không thêm công + không suy giảm theo video.
- Người duyệt: xoá / thêm / sửa hình tự do · đổi lớp chỉ khi có thuộc tính khớp luật · **cặp khó: không đổi, ghi `uncertain`** · không tự tạo luật · **log mỗi lần đổi lớp** (`model_class`, `final_class`, `reason`, `model_version`, thời điểm) → FID-009.
- Lưu **riêng** nhãn người sửa và nhãn model đề xuất (`provenance` đã có); nhãn chưa duyệt không vào train; tự nhận nháp: **chưa** — sau này theo lớp + điều kiện ảnh, kiểm toán ngẫu nhiên có KTC (30 / 30 đúng chỉ cho cận dưới ≈ 0,88).
- Model: **nền chung** + **thích nghi từng khách**; lưu checkpoint + nguồn + phiên bản nhãn + chia + lịch sử train.

**G. Hồ sơ phải sửa khi Andy chốt** (chưa làm — FID / SRS đã APPROVED cần bản mới + duyệt)
QĐ mới + tệp nguồn `docs/records/source/` · FID-014 v0.2 (G5 + mục C) · FID-000 v0.7 (A / B / G, crossover, phút / 100 vết) · FID-007 D1 (4 loại bất định) · FID-002 (mục E) · SRS-S1-002 đếm theo vết · SRS-CS-001 (khách khác miền đưa người chuyên môn phân xử gold) · REF ISO 704 + NIST 2019 (nếu Andy cho) · §4.16 G-1 chữ "trần" · CA trích số (R12, Hb3) · §5 câu "RTX 2060" (có nguồn ở hồ sơ LVL).

**H. Độ tin cậy:** A, B giữ, E, F — **cao** (có số hoặc là luật đo) · C1 máy đo cỡ — **vừa** (cần mask đạt) · D thứ tự — **vừa–cao** · Q-A model nền chuyển miền — **thấp** (chưa số, lớp đông LineVue là lớp yếu Hydro) · Q-D G5 hơn GPT chọn thẳng — **thấp–vừa** (chưa số). **Thiên lệch:** cả 3 AI vòng 2 nhận phiếu nghiêng do Claude soạn (§3a) → các điểm "4 / 4 đồng ý" không thay được số đo.

### 4.21 Andy hỏi kiểm chứng sau khi đủ tư vấn (#327–#329) — trả lời + rà trạng thái từng vấn đề (v0.21, Andy #330)
> Andy #330: "ghi trả lời các câu hỏi andy vào báo cáo, phải rà lại chắc chắn các vấn đề đã được giải quyết và rõ ràng". Mọi dòng dưới Claude đã đối chiếu tệp thật ngày 2026-11-01 (V0: `configs/pipeline_map.yaml`, README EXP, đầu FID, thư mục `src/`, phiếu CONS-025 §1.2) trừ chỗ ghi V3.

**4.21.1 Câu 1 (#327) — quy trình hiện nay, việc đã làm, FID đã viết / code, thay đổi theo §4.20**
| Bước | Việc đã làm (V0) | FID / EXP — viết · duyệt · code | Thay đổi theo §4.20 (đề xuất, **chưa sửa**) |
|---|---|---|---|
| 0 Kho dữ liệu | 9 bộ, manifest sha256, `data_table.py`, 32.617 tệp · 15,6 GB · 0 biến động | (không FID) · **XONG** | không đổi |
| 1 EDA | EXP-000 **ĐẠT** (LineVue = 107 cụm @ 30 khung; ứng viên holdout `_09` + `_14`) · EXP-010 **ĐẠT** (Hydro 114 cụm khung chung, đệm ±15) | **XONG** | không đổi (đã có số để lấy mẫu theo nhóm / video — GPT v2 Q7) |
| 2 Define class · J01 | bộ lớp 7 Hydro có code + test; `cvat_t8.py`; tư vấn CONS-023…026 | FID-007 v1.1 APPROVED · **code có** (`classes.py`) · thiếu T8 / T10 / T11 (Andy) · FID-014 v0.1 **DRAFT, chưa code** | FID-007 D1 thêm 4 loại bất định (v1.2) · **FID-014 v0.2 thay lớn** (G5, máy đo cỡ, ảnh gốc + crop, prompt lượt 1 GPT v2; đổi tên tệp "Làm ở" cho khớp `hydro7_tu_dien.yaml`) |
| 3 Chuẩn hoá ảnh | EXP-013 **KHÔNG ĐẠT** (R08 bỏ qua QĐ 35) · EXP-015 DRAFT chưa chạy | FID-003 v1.2 APPROVED · **chưa code** (`normalize.py` chưa có) | §3.5 đang bắt "VLM chính thức" dùng ảnh tô nền → nới thành nhánh đối chứng (v1.3) · thêm vai cấp **bề rộng sợi** cho máy đo cỡ |
| 4 Thu gọn khung | EXP-011 **KHÔNG ĐẠT** | FID-015 chưa viết | không đổi (làm lại theo dải cáp, QĐ 53) |
| 5 Gold set | gold Hydro 5-fold khoá; code đo + bảo vệ + chặn rò | FID-000 v0.6 APPROVED · code `score`, `stats` · FID-001 v1.2 DONE (v1.3 DRAFT) · code `split/hydro.py` · FID-005 v1.3 · **code đủ 8 module** · FID-006 v1.0 APPROVED · **chưa code** · FID-013 v1.1 · **code có** · **FID-002 chưa viết** · EXP-012 lượt 1 KHÔNG ĐẠT | **FID-002 lên ưu tiên 1, làm ngay** · FID-000 v0.7 (Metric A / B / G, crossover, phút / 100 vết, sửa chữ "trần", mở lại `score_mask`) |
| 6 VLM tìm vùng · J03 | EXP-003 Qwen **chưa đạt** (4B lỗi nạp, 2B sát trần VRAM) | FID-008 chưa viết · EXP-014 chưa viết | FID-008: prompt lượt 1 GPT v2, zoom ×1 / ×2 / ×3, cửa sổ chồng lấn, 2 lượt hợp box · EXP-014 → N2 |
| 7 SAM 3 → OBB · J04 | — | FID-008 chưa viết | Metric G; mask dùng cho máy đo cỡ; nhánh so "model có đầu mask train Hydro" (4.21.2) |
| 8 Good enough? · J05 | — | EXP-004 chưa viết | cổng theo năng lực + theo lớp + cổng hình học · **EXP-004 (model nền Hydro) làm sớm — đợt 3** |
| 9 Stage 1 | — | FID-009 / 010, EXP-005 / 006 chưa viết | luật duyệt + log đổi lớp · EXP-006 crossover, 7 loại công |
| 10 Stage 2 | — | FID-004 / 011 chưa viết | 2 model (nền chung + thích nghi khách) · lưu riêng nhãn người sửa / model đề xuất |
| 11 Pipeline + bàn giao | — | FID-012, EXP-008 chưa viết | không đổi |
Tóm: **có code** FID-005 (8 module) · FID-013 · FID-001 · FID-007 — 590 test xanh · **duyệt, chưa code** FID-003 · FID-006 · **chưa viết** FID-002, 008–012, 015; EXP-004–006, 014. **Đổi thứ tự duy nhất so với lưu đồ:** gold LineVue (bước 5) + model nền Hydro (EXP-004) kéo lên sớm, song song khoá J01.

**4.21.2 Câu 2 (#328) — GPT zero-shot yếu, gọi tên sai; model nào cho mask; khắc phục theo lưu đồ James hay cách khác**
- **Ba vấn đề tách rời:** tìm vùng (GPT LineVue R 0,31 sau cắt ×2; Qwen F1 ≤ 0,19) · gọi tên (đúng chỗ + đúng tên 8 %) · mask.
- **Mask = SAM 3 từ box** (ô J04), không phải GPT. Hydro: box GPT → mIoU 0,425, box chuyên gia → 0,483 (trần) · theo lớp spaced 0,28 → welded 0,70 · point 0,27 → dùng box · **LineVue chưa có thước mask** (mask gold cũ do chính SAM 3 sinh — vòng tròn) [CONS-025 Hd1–Hd4]. SAM 3 không tạo được vùng bị bỏ sót → sửa tìm vùng quan trọng hơn sửa mask.
- **Khắc phục = giữ khung James, đổi nội dung từng ô** (SRS-S1-003 đã cho ô "VLM finds items" dùng model nền khi qua cổng): J01 → G5 · J03 → hợp nguồn model nền Hydro ∪ GPT (cắt ×2, prompt trung tính), ghi `proposal_source` · J04 → SAM 3 từ box + Metric G · J05 → cổng theo năng lực / lớp / hình học · J14–J18 → model nền train trên Hydro ngay từ đầu (gộp theo QĐ 4 — chỗ lệch có chủ đích với slide).
- **Cách khác đã xét:** model có đầu mask train Hydro (dự án trước dùng Mask2Former ở E1) — **đề xuất mới làm nhánh so SAM 3** ở bước 7 (V3) · SAM 3 exemplar (N7) — ưu tiên thấp · open-vocab (N8) — thử phụ · bản đồ bất thường — bỏ (21–28 % vết) · Qwen tìm vết / fine-tune — bỏ · gọi tên bằng kNN ảnh mẫu — bỏ (D3, SRS-S1-005).
- **Nói thẳng:** chưa phương án nào chứng minh trên LineVue; trả lời bằng N4 (model nền trên gold LineVue) + N5 (giờ người) — cả hai cần gold LineVue.

**4.21.3 Câu 3 (#329) — khách mới cùng loại cáp, ít dữ liệu, chỉ prompt + anchor: model có tìm và gọi đúng tên không? Người duyệt không vẽ được như chuyên gia Hydro: có giải pháp chưa?**
(a) **Chỉ prompt + anchor: tìm được một phần, gọi tên không** — kết luận vòng 1 (CONS-024, I1) và số: GPT R 0,31 · cả chuỗi 8 % · kNN ảnh mẫu thua mốc "3 lớp đông nhất" (D3). Giải pháp báo cáo: **model nền Hydro (`ZERO_SHOT_PRETRAINED`) + ít mẫu khách + vòng người sửa**; đo bằng N4 với đường học **0 / 5 / 10 / 20 / 30–50 vết / lớp**. Chưa hứa vì: Hydro → LineVue **chưa có số** (§4.6 P1) và lớp đông LineVue (crushed, long scratch) là lớp yếu nhất của model Hydro (0,55 / 0,18). Đã bàn ở §4.6, §4.14, §4.16, §4.20 A (Q-A).
(b) **Người không chuyên giữ chuẩn chuyên gia — giải được một phần, tách 2 việc:**
- **Vẽ box đúng chỗ / đúng hình** (học được): FID-007 **B3** (hai lớp không tách được → không vẽ 2 box, dùng bất định) · **C4** (cách đo sợi tham chiếu để chọn **mức**) · **C5** (không đoán mức) · **D1** (bất định cấp vùng có lý do) · REF-011 có cỡ box **đo ngược từ nhãn chuyên gia** (số sợi) · pilot + 9 câu nhầm (T10, T11 — Andy).
- **Gọi đúng lớp** (phần khó): (1) **H6** — model học nhãn chuyên gia vẽ trước, người chỉ xoá / thêm / sửa hình; đổi lớp chỉ khi thuộc tính khớp luật; cặp khó → `uncertain`; log mọi lần đổi lớp (§4.17, §4.20 F) — giới hạn: chuẩn chuyên gia chỉ mang được **trong miền đã thấy** (GPT v2 Q11) · (2) **kiểm người trước khi vẽ gold** (G-1, §4.16) — thước "gold LineVue tin được tới đâu" · (3) **gold trung thực**: 2 mức nhãn, `uncertain` + 4 loại bất định, vẽ lại ~10 ảnh, báo khách là *operational reference labels* (§4.20 E) · (4) **chuyên gia cáp rà subset 100–150 vết** — cách duy nhất có chuẩn chuyên gia thật trên LineVue; tiêu tiền → §4.5 câu 8.
- **Phần chưa giải, nói thẳng:** không có chuyên gia thì **không ai xác nhận được lớp LineVue đúng ý chuyên gia Hydro** — hệ thống chỉ giữ chuẩn bằng model + luật, đo độ lệch, báo trung thực phần bất định.
- **Ý mới (V3, chưa thử, chờ Andy):** **kiểm hình box của người so phân bố box chuyên gia** — mỗi lớp so dài / rộng (số sợi) box Andy vẽ với phân bố box chuyên gia Hydro (REF-011); lệch xa → **cờ** xem lại (không chặn, vì vết LineVue có thể khác cỡ thật). Nếu nhận → đưa vào FID-002.

**4.21.4 Rà trạng thái từng vấn đề — cái gì đã giải quyết thật, cái gì mới có giải pháp trên giấy**
| # | Vấn đề | Trạng thái | Bằng chứng / còn thiếu |
|---|---|---|---|
| V1 | Một chuẩn lớp duy nhất (7 lớp Hydro, không `other`) | ✅ **ĐÃ GIẢI** | QĐ 2, 10, 18 · FID-007 APPROVED + code + test (còn T8 / T10 / T11 của Andy để DONE) |
| V2 | Gold Hydro chia không rò | ✅ **ĐÃ GIẢI** | FID-001 v1.2 DONE, phép chia khoá sha · R08 = rủi ro chấp nhận (QĐ 35), không phải đã kiểm |
| V3 | Chặn rò bằng code | ✅ **ĐÃ GIẢI một phần** | FID-013 code có; điểm nối còn lại theo bước (R16 / R17 ở bước 6, train ở bước 10) |
| V4 | Kho dữ liệu + EDA | ✅ **ĐÃ GIẢI** | bước 0–1 XONG |
| V5 | Thước đo chung | ✅ **ĐÃ GIẢI phần chính** | FID-000 v0.6 + code `score` / `stats`; thiếu Metric A / B / G (v0.7 chờ duyệt) |
| V6 | Vì sao GPT trôi tên / đồng ý giả / card chữ không giúp | ✅ **ĐÃ HIỂU** (cơ chế) | 4 nguồn + số B2–B6 (§3, §4.19); hiểu ≠ sửa xong |
| V7 | Gọi tên 7 lớp nhất quán | 🟡 **CÓ GIẢI PHÁP, CHƯA ĐO** | G5 (§4.18, §4.20 C) · đo bằng N1 (~2–3 USD) · cần FID-014 v0.2 duyệt |
| V8 | GPT tìm vùng yếu (R 0,31) | 🟡 **CÓ CẢI THIỆN, CHƯA ĐỦ** | cắt ×2 có số (0,26 → 0,44); thang zoom / cửa sổ chồng lấn / prompt mới chưa đo (N2); GPT **không** làm nguồn chính |
| V9 | Model nền Hydro dùng được cho LineVue | 🟡 **CÓ HƯỚNG, CHƯA CÓ SỐ** | EXP-004 + N4 chưa viết; cần FID-003 code + gold LineVue |
| V10 | Nháp có nhanh hơn vẽ tay | 🔴 **CHƯA** | He1 (cũ) chậm hơn; N5 / EXP-006 chưa viết |
| V11 | Gold LineVue | 🔴 **CHƯA** — đường găng | FID-002 chưa viết; cần pilot vẽ (T11) trước |
| V12 | Người không chuyên giữ chuẩn chuyên gia | 🟡 **CÓ GIẢI PHÁP MỘT PHẦN** | luật vẽ FID-007 có; luật duyệt + log đổi lớp chưa thành FID (FID-009); xác nhận lớp LineVue cần chuyên gia (§4.5 câu 8) |
| V13 | Mask lớp mảnh (spaced 0,28) + LineVue chưa có thước mask | 🔴 **CHƯA** | Metric G đề xuất; nhánh model mask train Hydro là V3 |
| V14 | Cặp bent ↔ spaced | 🟡 **CHẤP NHẬN `uncertain`** | chuyên gia Hydro không có luật phân xử; 4 nguồn cùng ý |
| V15 | Khách khác miền (lò hơi…) | 🟡 **CÓ KHUNG, CHƯA THỬ** | §4.16: giữ cách làm, làm mới nội dung miền; khách đưa người chuyên môn |
| V16 | Qwen chạy tại chỗ (J20) | 🔴 **CHƯA ĐẠT** | EXP-003: 4B lỗi nạp; 2B sát trần VRAM |
→ **Đã giải thật: V1–V6** (nền dữ liệu, chuẩn, thước, chặn rò, hiểu cơ chế). **Câu hỏi sản phẩm (V7–V13) đều chưa có số** — §4.20 D là thứ tự đo để trả lời.

**4.21.5 Đính chính trong chat (ghi để không lặp)**
- Tin #329 viết "luật vẽ FID-007: **quy trình vẽ 6 bước (C4)**" — **sai**: C4 là **cách đo sợi tham chiếu để chọn mức** (đoạn sợi bình thường gần nhất, đo vuông góc trục), không phải quy trình vẽ box. Đã sửa ở 4.21.3.

### 4.22 Đề xuất giải V11 (gold LineVue) và V10 (nháp có nhanh hơn vẽ tay) — Andy #331 (đề xuất, chưa QĐ)
**Ràng buộc đã có (V0):** SRS-DATA-012 (vẽ mới theo Hydro, khoá sha trước mọi so sánh, ~50 vết / lớp chính — V3) · SRS-CS-009 (holdout bàn giao chạy một lần) · SRS-CS-010 (lớp < ~30 vết độc lập → chưa đủ kết luận) · SRS-DATA-005 (thử thu gọn khung **trước** khi vẽ / chia LineVue) · SRS-S1-007 (đo giờ vẽ tay làm mốc **trước** S1-004) · SRS-S1-004 (−20 % giờ, không giảm recall lớp trọng yếu) · FID-007 (pilot + T10 / T11 trước khi vẽ) · EXP-000 (LineVue 107 cụm @ 30 khung; ứng viên holdout `new_inspection_09` + `_14` = 19 cụm ≈ 18 %) · QĐ 30 (đã cách ly `_09`, `_14` theo video).

**4.22.1 V11 — gold LineVue: vì sao đang tắc**
1. **Tắc bởi thu gọn khung:** SRS-DATA-005 đòi thu gọn khung trước khi vẽ, nhưng EXP-011 KHÔNG ĐẠT, cách mới chờ dải cáp (FID-003 chưa code, EXP-015 chưa chạy) → chuỗi FID-003 → EXP-015 → FID-015 → EXP-001 → gold: **4 việc nối tiếp** trước khi Andy vẽ được ảnh nào.
2. **Chưa biết cỡ:** 19 cụm holdout có bao nhiêu vết độc lập mỗi lớp — chưa đếm. Theo tỉ lệ lớp LineVue (crushed ~39 %, long scratch ~30 %, spaced ~19 %, deposit ~6 %, 3 lớp còn lại ~2 %), muốn deposit đủ 30 vết cần ~500 vết tổng — **không khả thi** cho một người.
3. **Người vẽ chưa hiệu chỉnh:** pilot luật vẽ (T11) + 9 câu nhầm (T10) chưa làm.

**4.22.2 Đề xuất V11 — 6 bước, gỡ tắc thu gọn khung**
| # | Việc | Ai | Ghi chú |
|---|---|---|---|
| G1 | **Chọn ảnh gold theo cụm EDA, không chờ thuật toán thu gọn khung:** trong video holdout, mỗi cụm @ 30 khung (EXP-000) lấy **1–2 khung** rõ nhất (Andy chọn bằng mắt, hoặc khung giữa cụm — chốt trước) | Claude script, Andy duyệt | Cụm đã là đơn vị độc lập (EXP-000); gold chỉ cần ít khung đại diện, không cần thu gọn toàn bộ video. **Đây là cách hiểu SRS-DATA-005 cho riêng gold** ("đã thử" = EXP-011; chọn khung theo cụm thay thế) → **Andy quyết**; thu gọn khung cho **train** vẫn làm theo FID-015 |
| G2 | **Đếm cỡ trước khi khoá:** Andy lướt nhanh các khung đã chọn, chỉ đếm số vết thấy được theo lớp (không vẽ box) → biết lớp nào đạt ~30 vết | Andy (~1 giờ, V3) | Không đủ → thêm cụm từ video khác vào holdout trước khi khoá (không sau khi xem kết quả). **Không** dùng nhãn v1.5 để đếm (QĐ 10) |
| G3 | **Hiệu chỉnh người vẽ:** pilot luật vẽ (T11) + 9 câu nhầm (T10) + bài kiểm box Hydro mới (G-1) | Andy | số G-1 = giới hạn đo của gold lớp (§4.20 E) |
| G4 | **Vẽ mù** theo chuẩn Hydro: không nhìn nháp máy, không nhìn nhãn v1.5; box chắc vẽ, chỗ không chắc → bất định có lý do (FID-007 D1) | Andy | tuỳ chọn: kiểm hình box so phân bố chuyên gia (§4.21.3, cờ) |
| G5 | **Vẽ lại ~10 ảnh sau ≥ 1 ngày** → tự nhất quán (vị trí + lớp, kappa) | Andy | trần thứ hai (G-2) |
| G6 | **Khoá sha256** + đăng ký `gold_registry` (FID-013) + **sổ lượt đọc** | Claude | từ đây không đổi ảnh / nhãn sau khi xem kết quả |
**Kỳ vọng cỡ thật (V3, phải đếm ở G2):** 3 lớp **crushed, long scratch, spaced** có thể đạt ~30 vết; **deposit, broken, welded, bent** gần như chắc **"chưa đủ để kết luận"** (SRS-CS-010) — báo thẳng, không cố. Các lớp ít vết đo trên **Hydro** (có nhãn chuyên gia, 5-fold).
**Chia gold LineVue — 2 phương án, Andy chọn:**
| Phương án | Chia | Ưu | Nhược |
|---|---|---|---|
| **P-a (đề xuất)** | 2 video: **1 video = gold cổng** (chấm Good enough?, giữ / bỏ model, có giới hạn lượt đọc) · **1 video = holdout bàn giao** (chạy một lần — SRS-CS-009) | đúng SRS-CS-009; số báo khách sạch | mỗi phần nhỏ (~9–10 cụm) → KTC rộng |
| P-b | gộp 2 video thành **một gold cổng**, holdout bàn giao dựng sau từ video mới khách cấp | gold cổng lớn gấp đôi | trái SRS-CS-009 tới khi có video mới → cần QĐ |

**4.22.3 V10 — nháp có nhanh hơn vẽ tay: đề xuất thiết kế EXP-006**
**Nguyên tắc:** đo trên ảnh **train** LineVue (video không phải gold) — **không** đo trên ảnh gold (Andy đã vẽ gold → nhớ ảnh → giờ sửa giả). Nhãn sinh ra trong thí nghiệm **dùng luôn làm nhãn train** (đây chính là lô Stage 1 đầu tiên) → công Andy không phí.
| # | Việc | Ghi chú |
|---|---|---|
| T1 | **Mốc vẽ tay trước (SRS-S1-007)** — làm được **ngay**, không cần model: lô đầu Stage 1 vẽ tay, ghi phút / ảnh + phút / vết | đồng thời là nhãn train đầu tiên |
| T2 | **Thiết kế chéo (crossover) 2 phiên:** chia ảnh thành 2 nửa H1, H2 cùng phân bố video / cụm. Phiên 1: H1 vẽ tay, H2 sửa nháp. Phiên 2 (cách **≥ 1 tuần**): H1 sửa nháp, H2 vẽ tay | mỗi ảnh có **cả** nhãn vẽ tay **và** nhãn sửa nháp → so cặp giờ + so recall (nhãn vẽ tay làm tham chiếu cho nhãn sửa nháp và ngược lại; chỗ lệch → Andy phân xử); thứ tự đảo giữa 2 nửa → triệt hiệu ứng nhớ / quen tay |
| T3 | **Nhánh nháp:** B = GPT (cắt ×2, prompt trung tính) — **có thể chạy sớm** · C = model nền Hydro (sau EXP-004) · (D = C + mask SAM 3, khi bước 7 có) | He1: nháp Qwen chậm hơn → không đo lại Qwen |
| T4 | **Ghi số:** giờ mỗi ảnh (bắt đầu / kết thúc) + **đếm thao tác bằng code** (so nháp với nhãn cuối: box xoá, box thêm, box sửa hình, đổi lớp, đặt `uncertain`) | 7 loại công (GPT v2) **không đo trực tiếp từng giây** được nếu công cụ không ghi — ước phần giờ mỗi loại bằng hồi quy giờ theo số thao tác (V3) |
| T5 | **Cỡ:** ~20 ảnh / nửa (He1: 20 ảnh ≈ 45 phút) → 2 phiên × ~2 nửa ≈ 3–4 giờ Andy / nhánh nháp (V3) | báo KTC theo cụm; nhỏ → có thể INCONCLUSIVE, chấp nhận |
| T6 | **Luật thắng ghi trước (Andy chốt):** giờ ≤ −20 % so vẽ tay (SRS-S1-004) **và** recall sau sửa không giảm quá **mức cho phép chốt trước** (gợi ý ≤ 0,05) ở **lớp trọng yếu** · chênh nhỏ → INCONCLUSIVE | **"lớp trọng yếu" chưa định nghĩa** (S1-004) → đề xuất = các lớp đủ ~30 vết trong gold (G2) — Andy quyết |
| T7 | **Thiên lệch tự động (automation bias):** đếm vết **nháp bỏ sót mà người cũng không thêm** (so với nửa vẽ tay) — chỉ số riêng | đây là rủi ro chính của nháp, không chỉ giờ |

**4.22.4 Thứ tự đề xuất (khớp §4.20 D)**
1. **Ngay:** G3 (pilot, 9 câu, kiểm Hydro) ∥ Claude viết **FID-002** (G1–G6 + chia P-a / P-b) ∥ T1 mốc vẽ tay trên lô train đầu (cần ảnh train chọn theo cụm — cùng cách G1).
2. Sau FID-002 duyệt: G1 → G2 → G4 → G5 → G6 (khoá gold).
3. Song song: N1 (gọi tên Hydro) → FID-003 code → EXP-004 model nền.
4. T2 phiên với nhánh B (GPT) có thể chạy trước model nền; nhánh C khi EXP-004 xong.
**Andy quyết:** (a) chọn khung gold theo cụm EDA thay chờ thu gọn khung (G1) · (b) chia P-a hay P-b · (c) mức recall cho phép + định nghĩa lớp trọng yếu (T6) · (d) cho đo nhánh GPT trước khi có model nền (T3).
> **ANDY ĐỒNG Ý (2026-11-01, hàng đợi #332): "đồng ý claude" → QĐ 56** ([nguồn](../source/20261101_andy_aln_qd56_gold_linevue_va_do_gio_nguoi.md)): (a) có · (b) **P-a** · (c) recall giảm ≤ 0,05, lớp trọng yếu = lớp ≥ ~30 vết độc lập trong gold · (d) có · cho viết FID-002 + README EXP-006 (DRAFT). **Chỉ câu 12** — §4.5 câu 0–11 chưa chốt.
> **ANDY LÀM RÕ (2026-11-01, hàng đợi #341) — chưa thành QĐ:** *"không có chuyên gia. andy là người code cũng là review. như đã đề cập phải dùng hydro làm chuẩn trích đặc trưng và tất cả dataset sau này phải theo. nếu andy vẽ sai thì sẽ không đúng hydro. andy có thể hỗ trợ khi mà hydro đề xuất và verify chỉnh sửa. như đã chốt lại trong tranh luận hôm qua"*. **Claude kiểm hồ sơ (V0):** ý này có ở phiếu CONS-025 (I3, H6, Andy #286) làm **lý do của H6**; nhưng các chỗ đã chốt — §4.16 (Andy #317), §4.17 (#319), QĐ 56, FID-002 G4 — đều ghi **Andy vẽ mù gold LineVue**; 5 / 5 AI cũng đòi gold vẽ mù. → Lời Andy hôm nay **đổi G4** (Andy không vẽ từ đầu, chỉ kiểm đề xuất của model Hydro) → mâu thuẫn với nguyên tắc gold độc lập (gold dựng từ đề xuất máy có lợi cho chính máy đó — bài học LVL, phiếu CONS-025 F5). Phương án dung hoà + câu hỏi chốt: Tin #341 (sẽ ghi QĐ khi Andy chọn).

### 4.5 Andy cần quyết
0. **[v0.20] Nhận §4.20 làm kết luận** (thay §4.0) — hoặc sửa điểm nào. Các câu 7–10 dưới là mới từ GPT vòng 2.
1. **QĐ H6:** nhận "model nền Hydro là trục sản xuất **có cổng** (§4.1)" — và số cổng.
2. **QĐ G5:** nhận "GPT trả thuộc tính, luật suy ra lớp; không để GPT đặt tên" → nội dung FID-014 v0.2 (từ điển + card + luật, có phiên bản).
3. **Cho chạy N1 trên Hydro** (~2–3 USD, dữ liệu công khai) + chốt tiêu chí ĐẠT trước khi chạy.
4. Có chờ GPT vòng 2 trước khi chốt 1–3 không (Copilot + Grok + Claude đã cùng hướng ở 1, 2 — nhưng §3a: phần lớn phản chiếu phiếu; GPT vòng 1 bất đồng ở 1).
5. **[v0.3] GPT vòng 2 nhận phiếu nào:** (a) **phiếu trung tính** — bỏ §1.2 I7, câu "Đang nghiêng về", phần gợi đáp án Q11 (b)(c), Q12 (b)(d) → có một nguồn kiểm độc lập · (b) **nguyên phiếu v0.7** → so cùng điều kiện với Copilot / Grok.
6. **[v0.3] Cho thêm N7 (SAM 3 exemplar)** vào kế hoạch đo không. **[v0.20]** đề xuất: giữ, ưu tiên thấp (§4.20 D "Sau").
7. **[v0.20] Bộ thí nghiệm gọn §4.20 D** (đợt 0–4) thay N1–N8 đầy đủ + **luật dừng J01** (N1 một vòng rồi khoá).
8. **[v0.20] Thuê người thứ hai / chuyên gia cáp** rà subset 100–150 vết của gold LineVue (tiêu tiền) — có / không / để sau.
9. **[v0.20] Cho viết bản mới** FID-000 v0.7 (tầng G + công người) · FID-007 D1 (4 loại bất định) — cả hai đang APPROVED.
10. **[v0.20] Lập REF** cho ISO 704:2022 + NIST 2019 (nguồn GPT dẫn, Claude kiểm có thật ở mức trang xuất bản) — ISO 704 là tài liệu mua (~200 EUR); REF chỉ ghi trích dẫn, không mua nếu Andy không cho.
11. **[v0.21] Ý mới 4.21.3:** kiểm hình box người vẽ so phân bố box chuyên gia (cờ, không chặn) → đưa vào FID-002 không.
12. **[v0.22] §4.22 V11 + V10:** (a) chọn khung gold LineVue theo cụm EDA, không chờ thu gọn khung · (b) chia gold P-a (1 video cổng + 1 video holdout) hay P-b · (c) mức recall cho phép + định nghĩa "lớp trọng yếu" · (d) đo nhánh nháp GPT trước khi có model nền · → cho Claude viết **FID-002** + README **EXP-006**.

### 4.23 BẢNG DUYỆT CUỐI (Andy #333 "trình bảng tổng hợp duyệt lần cuối mới bắt đầu làm")
Gộp mọi câu chờ Andy của §4.5 (0–12) + FID-002 §6 + việc treo của báo cáo. Andy trả lời theo mã (vd "duyệt hết theo khuyến nghị", hoặc "D03 không, còn lại theo khuyến nghị"). **Chưa duyệt thì Claude không bắt đầu việc nào ở cột "Duyệt xong Claude làm".**
| Mã | Quyết định | Khuyến nghị Claude | Duyệt xong Claude làm | Chi phí / ai |
|---|---|---|---|---|
| — | §4.5 câu 4, 5 (chờ GPT vòng 2? phiếu trung tính?) | **đã qua** — GPT vòng 2 đã trả lời trên nguyên phiếu (§3a (5)) | — | — |
| — | §4.5 câu 12 (gold LineVue, đo giờ người) | **đã duyệt = QĐ 56** | FID-002 v0.1 đã viết | — |
| **D01** | Nhận **§4.20 làm kết luận** báo cáo (thay §4.0); CONS-026 → DONE | **Có** | QĐ + tệp nguồn; CONS-026 v1.0 DONE; cập nhật `pipeline.html` ô bước 2 | Claude |
| **D02** | **H6 có cổng**: model nền Hydro là trục nguồn nháp, chỉ dùng khi qua SRS-S1-003 / S1-004 (−20 % giờ, recall giảm ≤ 0,05 lớp trọng yếu — QĐ 56) + cổng hình học; không tự nhận nháp | **Có** | ghi vào FID-011 khi viết; EXP-004 làm sớm (đợt 3) | Claude |
| **D03** | **G5**: GPT trả thuộc tính, luật suy lớp, `uncertain` / `out_of_scope`; cỡ do **máy đo**; GPT không đặt tên cuối | **Có** | viết **FID-014 v0.2** (§4.18.6 + §4.20 C) → Andy duyệt | Claude |
| **D04** | Chạy **N1** gọi tên trên box chuyên gia Hydro: M0 · M1 · M1b · M2 · M3a / M3b · anchor 0 / 3 · 3 lượt | **Có**, sau FID-014 v0.2 duyệt + README chốt tiêu chí trước | README EXP N1 → Andy duyệt → chạy | **~2–3 USD GPT** · cần Andy cấp đường gọi API |
| **D05** | **Bộ thí nghiệm gọn** §4.20 D (đợt 0–4) thay N1–N8 đầy đủ + **luật dừng J01** (N1 một vòng rồi khoá) · N7 / N8 / N6 để sau | **Có** | sửa `configs/backlog.yaml` + `pipeline_map` theo đợt | Claude |
| **D06** | Viết bản mới **FID-000 v0.7** (Metric A / B / G, crossover, phút / 100 vết, sửa chữ "trần", mở lại `score_mask`) | **Có** | viết v0.7 DRAFT → Andy duyệt | Claude |
| **D07** | Viết bản mới **FID-007 v1.2** — D1 thêm 4 loại bất định (model / người vẽ / chuyên gia chưa thống nhất / ngoài phạm vi) | **Có** | viết v1.2 DRAFT → Andy duyệt | Claude |
| **D08** | Sửa **FID-003 v1.3** §3.5: ảnh tô nền cho VLM thành **nhánh đối chứng**, không bắt buộc; thêm vai cấp bề rộng sợi cho máy đo cỡ | **Có** | viết v1.3 DRAFT → Andy duyệt | Claude |
| **D09** | **Thuê người thứ hai / chuyên gia cáp** rà subset 100–150 vết gold LineVue | **Để sau** — quyết khi gold LineVue có bản đầu (biết cỡ thật) | — | **tiền** — Andy |
| **D10** | **Lập REF** ISO 704:2022 + NIST 2019 (chỉ trích dẫn, không mua ISO) | **Có, không mua** | 1 REF ghi trích dẫn + chỗ dùng | Claude |
| **D11** | FID-002 câu 1: **`_09` = gold cổng, `_14` = holdout** | **Có** | ghi vào FID-002 | — |
| **D12** | FID-002 câu 2: gold cổng **không giới hạn lượt đọc cứng**, mỗi lần đọc là quyết định đăng ký trước + ghi sổ | **Có** | ghi vào FID-002 | — |
| **D13** | FID-002 câu 3: vết ngoài 7 lớp ghi **cờ `ngoai_pham_vi`** (không lớp, không train) | **Có** | ghi vào FID-002 | — |
| **D14** | FID-002 câu 4 + §4.5 câu 11: **kiểm hình box người vẽ** so phân bố box chuyên gia (cờ, không chặn) | **Có** | ghi vào FID-002 | — |
| **D15** | **Duyệt FID-002** (sau D11–D14) → APPROVED | **Có** | code `split/linevue.py` + test (đỏ trước) → Andy làm G2–G5 | Claude code · **Andy vẽ** |
| **D16** | Viết README **EXP-006** (giờ người, crossover — QĐ 56) | **Có** | README DRAFT → Andy duyệt; T1 mốc vẽ tay làm được ngay | Claude · **Andy vẽ** |
| **D17** | Ghi **1 CA** cho 2 lỗi trích số trong phiếu (CONS-023 R12 thiếu nhánh ô dải cáp + rò; CONS-025 Hb3 lạc quan) | **Có** | dòng CA trong PROJECT_STATUS | Claude |
| **D18** | Sửa câu §5 "RTX 2060 không có nguồn" (hồ sơ LVL có ghi RTX 2060 6 GB) | **Có** | sửa 1 dòng | Claude |
| **D19** | Phiếu gửi AI từ nay **tách dữ kiện khỏi ý nội bộ** (ý nội bộ chỉ đưa sau khi AI trả lời lượt đầu) — dùng ALN-REF-013 làm phần bối cảnh | **Có** | ghi vào AIMS §12 bản mới (Andy duyệt) | Claude |
| **D20** | **Commit** toàn bộ phiên 8 (CONS-026, FID-002, REF-013, QĐ 56, nguyên văn tư vấn; xoá 2 .docx RPT-007 v1.2 / v1.3 đang chờ) | **Có**, sau khi duyệt bảng này | `git commit` (không push) | Claude |
**4.23a CẬP NHẬT BẢNG DUYỆT SAU QĐ 56 + QĐ 57 (2026-11-01, Andy #345 "cập nhật lại bảng cuối tư vấn chưa?")** — bảng trên giữ nguyên để truy vết; trạng thái hiện hành theo bảng này:
| Mã | Trạng thái mới | Ghi chú |
|---|---|---|
| D01 | **chờ** — gộp verify CONS-027 (Grok + GPT + Copilot) → bảng final → Andy duyệt | kết luận báo cáo theo bảng final, không theo §4.20 nguyên văn |
| D02 | **đã đổi theo QĐ 57** | model nền Hydro làm nháp **ngay**; cổng = lô sửa đầu (giờ −20 % + `human_added` dưới mức chốt trước) — CONS-027 F03, F26, F27 |
| D03, D04, D06, D07, D08, D10 | **chờ** bảng final CONS-027 | không đổi nội dung |
| D05 | **đã đổi theo QĐ 57** | thứ tự mới CONS-027 F28: chuẩn hoá Hydro → train model nền ∥ N1 ∥ mốc vẽ tay → N2 → nghiệm thu `_09` → lô sửa đầu |
| D09 | **BỎ** (QĐ 57) | không có chuyên gia, không thuê |
| D11 | **đã đổi** | `_09` = nghiệm thu một lần (~10 ảnh), `_14` = holdout bàn giao chạy một lần — FID-002 v0.2 |
| D12 | **bỏ** | không còn gold cổng nhiều lượt đọc |
| D13, D14 | **giữ** trong FID-002 v0.2 | cờ `ngoai_pham_vi` · kiểm hình box cho box `human_added` |
| D15 | **chờ** Andy duyệt **FID-002 v0.2** (3 câu §6) | |
| D16 | **chờ** README EXP-006 theo CONS-027 F25–F26 | mốc vẽ tay ~10 ảnh không vào train |
| D17–D20 | **chờ** | D20 commit sau khi Andy duyệt |
| **D21** (mới) | **XONG — QĐ 57** | SRS v3.4 (9 yêu cầu) · `pipeline_map` (cổng bước 2 / 4 / 5 / 8; FID-011 ở bước 6) · FID-007 v1.2 (T11 = kiểm đề xuất) · FID-002 v0.2 · CONS-027 v0.2 |
**4.23b Ý các AI theo từng mã quyết định** (Andy #333 "bảng tư vấn tổng hợp các AI về vấn đề này" — rút từ §2.1–§2.5, §3, §4.12, §4.17; ⚠ = Copilot / Grok / GPT v2 nhận phiếu nghiêng §3a, GPT v1 viết trước phiếu vòng 2)
| Mã | Copilot | Grok | GPT vòng 1 (mở rộng) | GPT vòng 2 | Claude | Đồng thuận |
|---|---|---|---|---|---|---|
| D01 hướng chung | tiếp tục S1–S8, model nền trung tâm | tiếp tục, **đo transfer trước** | giữ Phương án 1, **không** đặt model nền trước | tiếp tục, model nền trung tâm, VLM hỗ trợ | tiếp tục, đổi trọng tâm, có cổng | 4 / 5 (GPT v1 khác) |
| D02 H6 + cổng | "hướng tôi chọn"; ngưỡng Group Recall > 0,5 + nhanh hơn vẽ tay; không tự nhận | khả thi, điều kiện chặt; chuẩn chuyên gia chỉ trong miền đã thấy; không tự nhận | Stage 2 train **riêng từng khách**; không để VLM tự duyệt | H1 nền, H6 đích; 3 cổng (tìm vùng / hình học / công người); chưa tự nhận, sau này theo lớp + kiểm toán | trục có cổng S1-003 / S1-004 | 5 / 5 không tự nhận · 4 / 5 H6 |
| D03 gọi tên G5 | attributes → rules → class | G3 + G5, nhưng chọn lớp **cùng lượt** + thuộc tính số | **một bộ chọn 7 lớp + `uncertain`** (enum) | G3 + G5; lượt 2 vẫn có `selected_class`; **cỡ do máy đo**; từ điển + thuộc tính **phải trùng** | thuộc tính **không tên lớp**; từ điển chỉ phủ quyết; cỡ máy đo (theo GPT v2) | hướng G5: 4 / 5 · **chi tiết khác nhau** → N1 đo M1 / M1b / M2 / M3a / M3b |
| D04 đo gọi tên trên Hydro trước | không đưa bộ thử cụ thể | mốc mạnh: detector Hydro chuyển thẳng | bộ T0–T6 (tái lập R1–R13 trước) | giai đoạn 1–2: chạy GPT, Qwen, RF-DETR trên Hydro | **N1 Hydro trước** (nhãn chuyên gia, vài USD) | đo Hydro trước: 3 / 5 |
| D05 làm gọn, luật dừng | — | — | 10 bước tuần tự | **"không chạy nhiều nhánh; không tối ưu GPT vô thời hạn"** | nhận ý GPT v2 | chỉ GPT v2 + Claude |
| D06 thước đo | 3 bậc (vị trí / lớp / cả chuỗi) | tách chỉ số + **nhất quán tên** qua lần chạy / khung | 3 chỉ số + mốc majority / top-3 + **chi phí người chi tiết** | **3 tầng + hình học**; phút / 100 vết; crossover; mức cải thiện tối thiểu | trần người + % `uncertain` + giây / ảnh | 5 / 5 tách tìm vùng / gọi tên · **hình học chỉ GPT v2** |
| D07 bất định | `uncertain` + cờ `out_of_scope` | `uncertain` + cờ | `uncertain` | **4 loại bất định** (model / người / chuyên gia / ngoài phạm vi) | FID-007 D1 (cấp vùng + lý do) | 5 / 5 có `uncertain`, không `other` |
| D08 tô nền cho VLM | "có thể" | chưa có số với GPT | — | **chỉ nhánh đối chứng**; không thử thêm màu nền | đối chứng (§4.10) | không ai bắt buộc |
| D09 chuyên gia rà | trần 85–90 % (không nguồn) | **chuyên gia / người đã hiệu chỉnh rà mẫu nhỏ** | — | **thuê chuyên gia cáp, 100–150 vết**, alpha / kappa | không có chuyên gia → đo lớp trên Hydro; để Andy quyết | Grok + GPT v2: nên có |
| D10 nguồn ngoài | 0 nguồn | 0 nguồn | link mất khi dán | **7 nguồn** (ISO 704, NIST 2019, CVPRW 2024…) — Claude kiểm có thật | SKOS / ISO 25964 (không REF) | chỉ GPT v2 dẫn được |
| D11–D15 gold LineVue | mọi khách mới phải có **small blind gold** | khách cung cấp **gold nhỏ vẽ mù** | gold không làm anchor / train / tuning | gold độc lập 3 tầng; **gọi là "operational reference labels"**; vẽ mù không xem nháp | 2 video giữ riêng, vẽ mù, vẽ lại (QĐ 56) | **5 / 5 gold nhỏ vẽ mù bắt buộc** · chọn video / lượt đọc / cờ: chỉ Claude (FID-002) |
| D16 đo giờ người | "workflow faster than scratch" | nháp phải đủ precision để sửa nhanh hơn vẽ (He1 phản ví dụ) | giờ vẽ / sửa, box xoá / chỉnh / thêm / sai lớp, bỏ sót | **mốc vẽ tay + crossover + 7 loại công**; tiêu chí cải thiện tối thiểu | đo trên ảnh train, crossover 2 phiên (QĐ 56) | 5 / 5 phải đo · thiết kế chi tiết: GPT v2 + Claude |
| D17 lỗi trích số R12 | đọc thẳng 0,52 "nhãn là điều duy nhất" (**sai**) | — | **cảnh báo P0, truy manifest** (đúng) | ghi R12 có rò, chỉ tham chiếu | phát hiện + CA | GPT v1 bắt được trước |
| D19 phiếu trung tính | — | — | — | (nhận phiếu nghiêng — chính là lý do) | §3a đề xuất | chỉ Claude |
**Đọc bảng:** chỗ **5 / 5 đồng thuận** (không tự nhận nháp · gold nhỏ vẽ mù · tách tìm vùng / gọi tên · có `uncertain`, không `other` · phải đo giờ người) là chắc nhất — nhưng phần lớn phiếu đã gợi (§3a). **Chỗ còn khác** (GPT có thấy tên lớp ở lượt 2 không · từ điển phủ quyết hay phải trùng · model nền trước hay train riêng khách) → **quyết bằng N1 / N4**, không bằng số phiếu. Ý **độc lập có giá trị nhất**: GPT v1 (cảnh báo R12, SAM 3 exemplar, 3 chế độ zero-shot) · GPT v2 (máy đo cỡ, gold hình học, 4 loại bất định, crossover, "11 / 20 không phải trần") · Grok (chuẩn chuyên gia chỉ trong miền đã thấy) · Copilot ("Is there X?" = tìm bằng chứng cho X).

**Thứ tự làm sau khi duyệt (một việc một lúc, §11b):** D17, D18 (nhỏ) → D01 → D11–D14 → D15 → D16 → D03 (FID-014 v0.2) → D06, D07, D08 → D04 (README N1) → D05 → D10 → D20 commit. Andy song song: FID-007 T10 / T11 + bài kiểm Hydro (G3) — điều kiện trước khi vẽ gold.

### 4.24 Rà ràng buộc làm hệ thống không chạy được (Andy #344 "kiểm tra lại báo cáo đang ràng buộc gì mà hệ thống không chạy được. cứ vòng vòng vì những quy định phi lý") — V0, đọc SRS / AIMS / pipeline_map / FID ngày 2026-11-01
**Nguyên tắc sản phẩm của Andy (#341, #343):** khách mới chỉ đưa ảnh + prompt → model nền Hydro (+ GPT) đề xuất → người **kiểm / sửa** → nhãn → train lại. **Không vẽ lại, không vẽ gold theo khách.** Chuẩn = Hydro.
| Nhóm | Ràng buộc (nguồn) | Chặn gì | Đề xuất |
|---|---|---|---|
| **1. Ép vẽ gold / vẽ lại theo từng khách** | SRS-CS-002 (ii) "bộ kiểm LineVue nhỏ **vẽ MỚI**" · SRS-DATA-012 "~50 vết / lớp chính", khoá trước mọi so sánh · SRS-CS-009 holdout bàn giao **= gold LineVue** · SRS-S1-003 model nền chỉ làm nháp "khi qua cổng **chấm trên gold của dự án**" · SRS-S1-004 phân xử trên "bộ kiểm LineVue vẽ mới" · SRS-P1-006 zero-shot "đo trên bộ kiểm LineVue vẽ mới" · QĐ 56 + FID-002 G4 "Andy vẽ mù" | model nền **không được dùng** cho tới khi Andy vẽ xong gold; mỗi khách mới lặp lại | **Đổi:** cổng "Good enough?" = số đo trên **lô sửa đầu tiên** (% giữ / xoá / thêm box, % đổi lớp, phút / ảnh); gold vẽ theo khách = **tuỳ chọn**; nghiệm thu AutoLine **một lần** = ~10 ảnh LineVue Andy chấm điểm chỗ có lỗi |
| | SRS-DATA-004 "**vẽ mới mọi nhãn LineVue** theo chuẩn Hydro" | chữ "vẽ mới" bị hiểu là vẽ tay | **Đổi chữ:** "nhãn LineVue = model Hydro đề xuất + người sửa theo chuẩn Hydro; không dựa v1.5" |
| | SRS-S1-007 "đo giờ **vẽ tay từ đầu** … **trước** S1-004" | bắt Andy vẽ tay một lô theo chuẩn mà Andy không vẽ được | **Giữ nhỏ:** đo giờ vẽ tay trên ~10 ảnh chỉ để có mốc −20 %; nhãn đó **không vào train** |
| **2. Thứ tự chặn chạy** | `pipeline_map` `cong` (QĐ 54, AIMS §14.0): bước sau chỉ khi bước trước DONE · model nền nằm **bước 10 (Stage 2)**, EXP-004 ở bước 8 | không được train model nền Hydro trước khi qua bước 2–9 — trong khi model nền là **nguồn nháp** của Stage 0 | **Đổi:** tách "train model nền Hydro" lên ngay sau bước 3 (chuẩn hoá Hydro) — đúng SRS-S1-003 "nguồn nháp Stage 0" |
| | SRS-DATA-005 "thử **thu gọn khung trước khi** vẽ nhãn / chia gold" | EXP-011 KHÔNG ĐẠT → chặn mọi bước LineVue sau | **Đổi:** thu gọn khung = tối ưu giờ người, **không chặn**; dùng cụm thời gian đơn giản (EXP-000) tới khi có cách tốt hơn |
| | FID-007 DONE (cổng bước 2) cần **T11 pilot luật vẽ** + T10 9 câu — Andy vẽ | khoá bộ lớp chờ Andy vẽ thử | **Đổi:** pilot = Andy **kiểm đề xuất** của model / GPT trên vài ảnh, không vẽ tay; T10 giữ (ngắn) |
| | AIMS L2 "FID chưa APPROVED → không làm" + mọi FID đi qua AI phản biện (CONS-011, 014, 017–022, 025, 027) | mỗi bước tốn nhiều vòng tư vấn trước khi có code | **Đổi:** chỉ gửi AI cho quyết định lớn; FID nhỏ Andy duyệt thẳng |
| **3. Đo quá chặt so với cỡ dữ liệu** | SRS-CS-010 lớp < ~30 vết → "chưa đủ kết luận" (Hydro: bent 15 · welded 17 · long scratch 24 · crushed 29 vết) | 4 / 7 lớp Hydro không bao giờ "kết luận" được | **Giữ làm cách báo**, không làm điều kiện chạy |
| | FID-003: ảnh REVIEW / FAIL không vào train / VLM (QĐ 41) | train chờ FID-003 code + rà ảnh | **Giữ** (chặn thước / dấu lạ thật — R14), nhưng code FID-003 ngay |
| **4. Giữ — hợp lý, không chặn** | gold Hydro không train (CS-003) · chặn rò bằng code (FID-013) · 7 lớp Hydro, không `other` (QĐ 18) · licence (QĐ 8) · không dùng v1.5 (QĐ 10, 12) · không tự nhận nháp khi chưa có số | — | giữ |
**Gốc của vòng lặp:** luật nhóm 1–2 viết cho **phép đo nghiệm thu** (từ LVL + tư vấn), rồi được áp như quy trình **cho mọi khách** (CA-016). Đổi 7 chỗ nhóm 1–2 là hệ thống chạy được theo đúng nguyên tắc Andy: chuẩn hoá Hydro → train model nền → model đề xuất trên LineVue → Andy sửa → train lại.

## 5. Không nhận — vì sao
- **Anchor là bộ phân loại tốt nhất** (Copilot Q6) — trái D3 (LineVue VALID dưới mốc 3 lớp đông nhất); lặp lỗi vòng 1.
- **"Hướng duy nhất có bằng chứng"** (Copilot kết) — transfer Hydro → LineVue chưa có số (I2).
- **"Nhãn là điều duy nhất tăng mạnh"** (Copilot 66–75) — cùng 45 ảnh, ô dải cáp đã 0,49; VALID rò 9 / 13 video.
- **Trần đồng thuận 85–90 %** (Copilot Q9) — không nguồn; F2 = 55 %.
- **Số vết khách cần** (Copilot 10–20 / lớp, Grok vài chục → ~100) — chưa có số LineVue; Hb3 chỉ trong miền Hydro. Chờ N4.
- **Thuộc tính độ dài "in strand widths, approximate"** dạng số (Grok Q2) — dùng so thô T9 thay thế.
- **Hỏi lớp cùng lượt với thuộc tính** (Grok Q2) — giữ làm biến thể đo được (M1 vs M2), không mặc định.
- **"RTX 2060"** (Copilot Q13) — phiếu chỉ ghi GPU 6 GB.
- ~~**Chuyên gia rà mẫu nhỏ** (Grok Q9) — AutoLine không có chuyên gia Hydro; thay bằng đo tầng 2 trên Hydro.~~ **[v0.20]** đổi thành câu hỏi Andy (§4.5 câu 8): GPT v2 đề xuất thuê chuyên gia **cáp** (không cần chuyên gia Hydro) rà subset — là việc tiêu tiền, không phải bất khả.
- **[v0.20] GPT v2 không nhận:** lượt 2 cho GPT **chọn lớp làm mặc định** (trái chính nguyên tắc GPT dòng 1053 — giữ làm nhánh M1b) · gold LineVue ở **giai đoạn 3** (đường găng phải bắt đầu ngay) · "xử lý an toàn **70–80 %**" (không nguồn — ý kiến) · dùng **confidence tự khai** của thuộc tính trong luật (chính GPT nguy cơ 3).

## 6. Việc tiếp theo
- Andy: chốt §4.5 (1–4); nếu muốn đủ 3 AI → gửi §1 phiếu CONS-025 cho GPT (vòng 2), dán vào `Andy_Note/` → CONS-026 v0.2.
- Claude (sau QĐ): FID-014 v0.2 (§4.2 thành tệp có phiên bản) → README EXP N1 (tiêu chí chốt trước) → sửa `pipeline.html` ô bước 2.
- **Ghi sai sót:** phiếu vòng 1 CONS-023 R12 viết "số nhãn quyết định: 45 → 85 ảnh nâng R 0,08 → 0,52" mà không nêu nhánh ô dải cáp (0,49 ở 45 ảnh) và rò VALID → Copilot đọc thành "điều duy nhất". Phiếu vòng 2 (C4) đã đúng. **[v0.2] Thêm:** phiếu vòng 2 Hb3 "≥ 0,7 từ ~5 vết" thiếu giới hạn train-val nhỏ / lạc quan (LVL-EXP-013 dòng 73, 80; gold thật long scratch 0,18 — LVL-EXP-010). Đề xuất ghi 1 CA chung cho 2 lỗi trích số này trong PROJECT_STATUS (chờ Andy).
- ~~`Andy_Note/GPT.md` … hỏi Andy có lưu bản này vào `ALN-CONS-023/` không.~~ **[v0.3] Đã lưu** `ALN-CONS-023/gpt_20261031_v2_mo_rong.md` (bản cũ giữ nguyên) + rà ở §2.4. Có nên ghi bổ sung vào CONS-024 (vòng 1) không — chờ Andy.
- **[v0.3] Sai sót Claude (ghi để không lặp):** đầu phiên xếp `GPT.md` là "vòng 1" chỉ từ vài dòng đầu + tìm dấu vòng 2, không đọc hết, không so sha với bản đã tổng hợp → bỏ sót một nguồn bất đồng độc lập. Cách làm đúng: mọi tệp trong `Andy_Note/` đổi sha so với bản lưu → đọc đủ + ghi vào tổng hợp.
- **[v0.3] Phiếu CONS-025 tự nghiêng** (§3a): I7, "Đang nghiêng về", gợi đáp án trong câu hỏi → từ nay phiếu gửi AI tách **phần dữ kiện** khỏi **ý nội bộ**; ý nội bộ chỉ đưa sau khi AI trả lời lượt đầu (đề xuất, chờ Andy).
- Phiếu CONS-025 §2: thêm dòng Copilot, Grok (đã làm cùng v0.1 này).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.26 | 2026-11-01 | Andy #345 (QĐ 57 + "cập nhật lại bảng cuối tư vấn chưa?"): **§4.23a** trạng thái mới D01–D21 sau QĐ 56 / 57 (D09, D12 bỏ; D02, D05, D11 đổi; D21 = sửa SRS / pipeline_map / FID-007 / FID-002 / CONS-027 xong) |
| v0.25 | 2026-11-01 | Andy #341–#344 (không có chuyên gia; khách mới chỉ prompt → model đề xuất → sửa, không vẽ lại; rà ràng buộc phi lý): khối ANDY LÀM RÕ §4.22 · **§4.24** rà ràng buộc (4 nhóm; 7 chỗ phải đổi: SRS-CS-002 / DATA-012 / CS-009 / S1-003 / S1-004 / P1-006 / DATA-004 / DATA-005 / S1-007, cổng thứ tự pipeline_map, FID-007 T11, nhịp tư vấn) · CA-016 |
| v0.24 | 2026-11-01 | Andy #333 "trình bảng tổng hợp duyệt lần cuối mới bắt đầu làm" + #334 "bảng tư vấn tổng hợp các AI về vấn đề này": **§4.23 BẢNG DUYỆT CUỐI** D01–D20 (khuyến nghị · việc làm sau duyệt · chi phí) + thứ tự làm · **§4.23b ý 5 nguồn theo từng mã** + chỗ đồng thuận / còn khác |
| v0.23 | 2026-11-01 | Andy #332 "đồng ý claude" → khối ANDY ĐỒNG Ý cuối §4.22 = **QĐ 56** (chỉ §4.5 câu 12) · FID-002 v0.1 DRAFT đã viết |
| v0.22 | 2026-11-01 | Andy #331 "V10 nháp có nhanh hơn vẽ tay · V11 gold LineVue đề xuất thế nào": **§4.22** — V11: 3 chỗ tắc (thu gọn khung SRS-DATA-005, chưa biết cỡ, người vẽ chưa hiệu chỉnh) · 6 bước G1–G6 (chọn khung gold theo cụm EDA, đếm cỡ trước khoá, hiệu chỉnh, vẽ mù, vẽ lại, khoá) · kỳ vọng 3 lớp đủ ~30 vết, 4 lớp chưa đủ · chia P-a / P-b · V10: đo trên ảnh train (không ảnh gold), mốc vẽ tay làm ngay (S1-007), crossover 2 phiên cách ≥ 1 tuần, nhánh GPT / model nền, đếm thao tác bằng code, luật thắng ghi trước, chỉ số thiên lệch tự động · §4.5 câu 12 |
| v0.21 | 2026-11-01 | Andy #330 "ghi trả lời các câu hỏi andy vào báo cáo, rà lại chắc chắn các vấn đề đã được giải quyết và rõ ràng": **§4.21** — trả lời #327 (bảng 12 bước: việc đã làm, FID viết / duyệt / code, thay đổi theo §4.20) · #328 (3 vấn đề tách rời; mask = SAM 3 từ box; giữ khung James, đổi nội dung ô; cách khác) · #329 (prompt + anchor chỉ tìm một phần; người không chuyên giữ chuẩn — giải một phần, phần chưa giải; ý mới kiểm hình box) · **bảng rà 16 vấn đề** (đã giải V1–V6 · có giải pháp chưa đo · chưa) · đính chính C4 · §4.5 câu 11 |
| v0.20 | 2026-11-01 | Andy #326 "đây gpt đã tư vấn chi tiết cụ thể. đọc từng dòng và tổng hợp phân tích bổ sung … tư vấn tốt nhất cho dự án": lưu nguyên văn `ALN-CONS-025/gpt_20261101.md` (sha `d4475f2b…`) · **§2.5** rà 22 đoạn GPT vòng 2 (kiểm 7 nguồn ngoài bằng tìm web — có thật, V2) · §1, §3 (cột GPT v2), §3a (5) (GPT nhận nguyên phiếu, đổi lập trường Q0 so với vòng 1 → không độc lập; liệt kê ý độc lập) · **§4.20 PHƯƠNG ÁN TỐT NHẤT — ĐỀ XUẤT KẾT LUẬN** (4 câu quyết định Q-A…Q-D · điểm còn khác B1–B5 giải bằng N1 · sửa G5: máy đo cỡ, ảnh gốc + crop, prompt lượt 1 GPT v2 · bộ thí nghiệm gọn đợt 0–4 + luật dừng J01 · gold 3 tầng A / B / G + 4 loại bất định + "11 / 20 không phải trần model" · H6 3 cổng + log đổi lớp · hồ sơ phải sửa) · §4.5 câu 0, 7–10 · §5 sửa dòng chuyên gia + 4 điểm GPT v2 không nhận |
| v0.19 | 2026-11-01 | Andy #323 "Q1 (d) định nghĩa chữ gần như không sửa được … giải pháp Grok chưa đề cập, GPT không thống nhất, Claude thấy thế nào" + câu kết Q1 GPT: **§4.19** — GPT vòng 1 trả lời Q1 CONS-023 (câu khác), không mâu thuẫn · 4 nguyên nhân theo chỗ tắc (chữ S1 chỉ định nghĩa mức · tắc ở phía ảnh · ngưỡng tương đối · B3 đo trong khuôn hỏi từng lớp) · **B6: card chữ có giúp nhất quán từ (4 / 43 → 28 / 51), không giúp đúng lớp** · bảng giải pháp theo chỗ tắc · đồng ý cổng theo số đo + bổ sung cổng theo năng lực / lớp và khác miền |
| v0.18 | 2026-10-31 | Andy #321 "phải chi tiết là gì, json hay thế nào, chốt lại nội dung viết vào là gì": **§4.18.5** — chốt 3 tệp: ① từ điển **YAML** (mẫu đầy đủ lớp long scratch + T7 / T8 / T9 + từ mơ hồ + ngoài phạm vi + 2 luật cặp; nhãn thay thế để trống tới khi thu từ) · ② khuôn đầu ra GPT **JSON Schema** (enum, không trường lớp) · ③ kết quả engine **JSON** một dòng / vùng (`suggested_class`, `status`, `uncertainty_reason`, versions) · mã lý do mới phải khớp FID-007 D1 · chưa tạo tệp (FID-014 DRAFT) · Andy #322 "chi tiết hơn" → **§4.18.6 bản đầy đủ**: YAML đủ 11 thuộc tính / 7 lớp (S1 nguyên văn + cỡ ĐO + luật) / 7 luật cặp / từ điển · thứ tự engine 8 bước · JSON Schema đầy đủ · trường bản ghi · 3 ví dụ chạy luật · 9 canary |
| v0.17 | 2026-10-31 | Andy #320 "Q12 G5 … Image → Attributes → Rule Engine → 1 / 7 lớp; giá trị chính = model nền … các AI phản biện thế nào? có nên và lập từ điển chi tiết thế nào": **§4.18** — bảng phản biện (GPT vòng 1 thiên enum + không model nền trước; chưa ai dẫn chuẩn / thiết kế từ điển) · hai ý Copilot ghép bằng phân vai · nên lập từ điển, vai chỉ phủ quyết · cấu trúc kiểu SKOS / ISO 25964 (V3, chưa REF) · quy trình lập 7 bước (thu từ trên fold train, luật xếp từ chốt trước, Andy duyệt, khoá sha + canary) |
| v0.16 | 2026-10-31 | Andy #318 "Q11 H6 khả thi, ngưỡng bắt đầu group recall 0,6 hay 0,7, workflow faster than scratch, gold nhỏ, chưa thấy đánh giá chi tiết các AI, GPT?": **§4.17** — bảng 4 nguồn (4 / 4: gold nhỏ bắt buộc, không tự nhận; chỉ Copilot đưa 0,5 = ngưỡng tạm FID-000) · luật có sẵn FID-000 §3.8 + S1-004 · **công thức suy ngưỡng từ giờ người** (biến quyết định là t_chỉnh; He1 giải thích được) · tự nhận theo cận dưới KTC từng lớp + canary · gold nhỏ chỉ kết luận được vài lớp đông · "lớp trọng yếu" S1-004 chưa định nghĩa · Andy #319 "đồng ý rất hay" → khối ANDY ĐỒNG Ý trong §4.17.4 |
| v0.15 | 2026-10-31 | Andy #315 "Q9 Gold / Ground Truth … có nên gold 2 tầng, cùng miền và khác miền thế nào, phần nào giữ phần nào làm mới": **§4.16** — trùng chữ "2 tầng" với FID-000 → đổi thành **2 mức nhãn** (vị trí / lớp, chấm Metric A / B–C) · nên làm (F1, F2, Ha2) — luật D1 / C5 / B3 đã có · gold LineVue thêm G-1…G-6 (kiểm hiệu chỉnh người trên Hydro = trần lớp, vẽ lặp, dễ dãi bất định ở cặp hay nhầm) · bảng cùng miền · bảng khác miền (chỉnh Grok: giữ "cách làm", làm mới "nội dung miền"; phần đắt nhất là chuẩn chuyên gia) · Andy #316 "ghi báo cáo" → khối tóm tắt đầu §4.16 · Andy #317 "đồng ý claude" → khối ANDY ĐỒNG Ý trong §4.16.5 |
| v0.14 | 2026-10-31 | Andy #313 "không thấy GPT và Claude đánh giá phương án nào thêm so với hiện nay": **§4.15** — tự kiểm vì sao thiếu (GPT vòng 1 chỉ Phương án 1; Claude chỉ xếp lại H1–H5 của phiếu) · 10 phương án ngoài X1–X10 + đánh giá · thêm ngay X1 open-vocab (Metric A Hydro) + X3 chọn ảnh chủ động · để sau X2 / X4 / X5 / X9 · không X6 / X7 / X8 / X10 · Andy #314 "đồng ý" → khối ANDY ĐỒNG Ý cuối §4.15 · X1 thành **N8** trong bảng §4.3 · X3 ghi cho FID-009 |
| v0.13 | 2026-10-31 | Andy #312 "Q8 Phần 2 thiết kế tự do (Hydro → Foundation RF-DETR … deploy), ~10 vết / lớp chưa đề cập model nào? khác gì Grok? đánh giá Claude": **§4.14** — số "~10 vết" = RF-DETR Small khởi tạo COCO, chỉ Hydro, train-val nhỏ (LVL-EXP-013) → suy rộng sai bối cảnh · bảng Copilot vs Grok (cả hai tự mâu thuẫn về H4; Grok có cổng + luật duyệt) · 8 chỗ thiếu của kiến trúc Copilot + bản vá |
| v0.12 | 2026-10-31 | Andy #310 "bộ thử nghiệm đề xuất GPT đã đưa vào kế hoạch chưa, AI khác thế nào": **§4.13** — T0–T6 + §11.2–§11.5 ↔ N1–N7 (nhận T1, T4, bài 1–2, ma trận số lượng, A / B / C; không nhận T0 / T3 / T5 / T6 vì QĐ 12, S1-005, số đo) · §13 10 bước ↔ D1–D5 · Copilot / Grok / Claude đề xuất gì · đề xuất thêm **T2 vào N2** · Andy #311 "đồng ý ghi báo cáo" → khối ANDY ĐỒNG Ý cuối §4.13 + N2 thêm nhánh T2 ở §4.3 |
| v0.11 | 2026-10-31 | Andy #309 "Q7 kế hoạch 1.5 còn thiếu gì, có nên chi tiết theo lớp + video, 3 metric A / B / C, ý các AI khác GPT": **§4.12** — bảng 4 nguồn (4 / 4 tách tìm vùng / gọi tên; chỉ GPT có danh sách theo lớp / video) · đối chiếu FID-000 v0.6: theo lớp / video / KTC / INCONCLUSIVE **đã có**; **thiếu Metric A, Metric B + ma trận nhầm / nhất quán / % `uncertain` / mốc, điều kiện ảnh** · đề xuất FID-000 v0.7 (chờ Andy — FID đã APPROVED) |
| v0.10 | 2026-10-31 | Andy #307 "Q6 anchor nên dùng ở đâu, thứ tự thống nhất tối ưu, bao nhiêu anchor, các AI ý kiến thế nào, quy tắc theo số lượng ảnh, hiệu chỉnh nhẹ trước": **§4.11** — bảng 4 nguồn · số D1–D4, R8 + ràng buộc S1-005 / FID-014 · thứ tự đề xuất (1 người · 2 SAM 3 exemplar · 3 lượt 2 GPT · 4 embedding chỉ làm mốc · 5 open-vocab; bỏ top-3 anchor) · bao nhiêu anchor (phủ mức S1 + âm theo cặp; đo 0 / 1 / 3 / 5) · quy tắc số lượng theo **vết độc lập** + đề xuất SRS-S1-002 đếm theo vết · Andy #308 "đồng ý" → khối ANDY ĐỒNG Ý cuối §4.11 (đồng ý hướng; QĐ + sửa SRS-S1-002 khi kết luận) |
| v0.9 | 2026-10-31 | Andy #304 "bản dành cho model ví dụ này ổn chưa? có ngắn gọn quá không? đã phân tích kỹ chưa" (card Broken strand của GPT vòng 1): **§4.7.7** — card thiếu broken partial (1 / 3 lỗi broken), dòng "distinguish from bent" gây hại, thiếu cặp crushed + welded deep, thiếu cỡ · bản sửa 9 dòng có nguồn từng dòng · 7 luật viết card cho cả 7 lớp · Andy #305 "đã quy chuẩn class chưa" (10 trường GPT §8.1): **§4.7.8** — Type quy chuẩn xong bằng code (5 / 10 ✅), class card chưa (FID-014 v0.1 DRAFT, tệp chưa có, thiếu dấu hiệu / ví dụ âm / nguồn từng dòng / định nghĩa cấp lớp) · đề xuất trường FID-014 v0.2 · vướng SRS-S1-005 với G5 → khuyến nghị `suggested_class` · Andy #306 "đồng ý claude ghi vào báo cáo" → khối ANDY ĐỒNG Ý sau §4.7.8 + §4.0 F câu 1 (đồng ý hướng, QĐ chính thức khi kết luận) |
| v0.8 | 2026-10-31 | Andy #303 "viết báo cáo tối ưu": **§4.0 viết lại thành PHƯƠNG ÁN TỐI ƯU — BẢN GỌN** (A một câu · B 5 điều có số · C 4 phần tìm vùng / gọi tên / model nền / thước · D thứ tự làm D1–D5 · E không làm · F Andy cần quyết gộp · G độ tin cậy), áp mọi sửa v0.2–v0.7 · §4.4 bỏ "gợi ý top-3" (S1-005). Vẫn chưa kết luận |
| v0.7 | 2026-10-31 | Andy #302 "Q5 cable crop + zoom tốt đã ghi nhận và học gì chưa? qwen có làm vậy không, background fill": **§4.10** — bảng đã thử (GPT cắt ×2 0,26 → 0,44 · Qwen 4B cắt ×2 0,010 → 0,013, không giúp · "thay nền 0,71" là Qwen-kNN cấp ảnh, chưa ai thử thay nền khi tìm box) · AutoLine đã ghi ở kiến trúc / SRS / FID-003 nhưng tỉ lệ zoom GPT chưa thuộc FID nào (FID-008 chưa viết) · 3 điểm làm rõ (zoom GPT ≠ cỡ sợi QĐ 14; FID-003 §3.5 bắt VLM dùng ảnh tô nền chưa đo; Qwen không đầu tư cắt / zoom) · N2 thêm nhánh tô nền · **sửa §4.6 O4**: chuẩn hoá theo sợi đã có ở SRS-DATA-006 / QĐ 14 |
| v0.6 | 2026-10-31 | Andy #301 "đề xuất của claude có khả thi không, ý kiến cuối cùng claude là gì": **§4.9** — bảng khả thi 5 đề xuất · nói thẳng: nút thắt LineVue là tìm vùng (D5: 77 % vết mất ở bước tìm), đường găng là gold LineVue · ý kiến cuối Claude 6 điểm (tạm, ghi thiên lệch) |
| v0.5 | 2026-10-31 | Andy #300 "Q4 chuẩn hoá tên theo ý tưởng GPT trả JSON {free_text, attributes} → Ontology Engine thì xung đột gì GPT và Claude": **§4.8** — 6 bất đồng X1–X6 (GPT "không để model tự đặt tên" dựa R4 = Qwen; enum vs luật; anchor; cỡ; Claude tự mâu thuẫn LLM chuẩn hoá; bỏ phiếu) · 8 loại xung đột trong engine K1–K8 + thứ tự ưu tiên · rủi ro rò khi dựng từ điển · chỉ số N1 |
| v0.4 | 2026-10-31 | Andy #298 "COPILOT.md g5 trả ra attributes → rules → class. Q3 class card tối ưu thế nào": **§4.7** (4 nguồn về card · card gửi GPT = card **thuộc tính**, không tên lớp · 3 tầng một tệp · bảng T1–T11 có hard negative · card lớp bắt buộc / hỗ trợ / loại trừ + cỡ ĐO · luật 7 cặp = 7 cặp Andy nhầm, 4 / 7 tách bằng ĐO · nhánh M2b + chỉ số đúng từng dấu hiệu) · **sửa §4.2 luật 2**: broken partial không cần đầu đứt (REF-011 §1) · Andy #299 "viết vào báo cáo": khối tóm tắt đầu §4.7 + cập nhật tóm tắt §4.0 |
| v0.3 | 2026-10-31 | Andy #295 "các AI có theo ý kiến Claude ngay từ đầu chưa" → **§3a** kiểm độc lập nguồn · Andy #296 "vì sao chưa đọc GPT.md" → **§2.4** rà GPT vòng 1 bản mở rộng (chưa từng tổng hợp; lưu `ALN-CONS-023/gpt_20261031_v2_mo_rong.md`): ý mới SAM 3 exemplar + 3 chế độ zero-shot; bất đồng với "model nền trước" · §1 thêm nguồn · Andy #297 "viết vào báo cáo" → GPT vòng 1 đưa vào thân báo cáo: §3 thêm 6 dòng so sánh · §4.3 **N7 SAM 3 exemplar** + khung đo chung · §4.6.4 chế độ `ZERO_SHOT_PRETRAINED` + bất đồng phải giữ · §4.5 câu 5–6 · §6 sai sót Claude + phiếu tự nghiêng |
| v0.2 | 2026-10-31 | Andy #292 "phân tích cẩn thận từng phần … rà lại phản biện … Hydro-trained foundation detector vì sao nên đặt trước Prompt + Anchor, hiện nay tối ưu thế nào": thêm **§4.6** (2 nghĩa "đặt trước" · 6 lý do L1–L6 · 8 phản biện P1–P8 · kết luận · 9 bước tối ưu O1–O9) · **tự sửa v0.1 trái SRS**: §4.2 luật 7 anchor gọi tên → bỏ (SRS-S1-005), N1 bỏ nhánh M4; §4.1 cổng H6 = SRS-S1-003 / S1-004 đã có · phát hiện **phiếu CONS-025 Hb3 lạc quan** (LVL-EXP-013 dòng 73, 80) |
| v0.1 | 2026-10-31 | Tạo (hàng đợi #291): lưu nguyên văn Copilot + Grok vòng 2 · rà từng dòng Copilot (21 mục) + Grok (14 mục) + đối chiếu Claude nội bộ · phương án tối ưu: 3 năng lực / 2 tầng · G5 thuộc tính-trước (T1–T11 + 8 luật) · đo N1 gọi tên trên Hydro trước · model nền H6 có cổng · 6 thí nghiệm N1–N6 |
