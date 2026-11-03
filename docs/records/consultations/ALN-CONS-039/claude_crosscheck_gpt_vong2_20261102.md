# ALN-CONS-040 — Claude đối chiếu GPT cross-check vòng 2 (trình Andy trước khi duyệt CONS-040)
Người đối chiếu: Claude AutoLine | Ngày: 2026-11-02 | Yêu cầu: Andy #718 "đọc kỹ cross check từ dòng 393 …\ALN-CONS-039\gpt_20261102.md và các đề xuất bên dưới cùng. báo cáo tôi trước khi tôi approve: ALN-CONS-040"
Nguồn: [gpt_20261102.md](gpt_20261102.md) **dòng 393–649** (Andy dán thêm sau vòng 1; vòng 1 = dòng 1–390). Gồm 2 lượt:
- **(R2a) "GPT cross-check cuối cùng"**
- **(R2b) "đề xuất"** (phương án thực thi + Gate 0–5)

Đối chiếu với: [ALN-CONS-040](../../BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) v0.1 · SRS · CONS-028 · CONS-034.

> **Lưu ý đọc:**
> - GPT gọi văn bản đang rà là "CONS-039", nhưng nội dung GPT rà (A1–A19, X1–X10, §4.1 / §4.2) là của **CONS-040**. Mọi chỗ "CONS-039" trong R2 hiểu là CONS-040.
> - **Bản dán bị mất chữ** ở R2b: dòng bảng "§4.2 – X3" bị cắt giữa câu. Tiêu đề mục "3. Trình tự" bị dính vào dòng đó. Phần sửa X3 của GPT (stop rule, chi phí) **không đọc được trọn**. Ý chính đọc lại được ở R2a §4.3 và R2b bước 4 / Gate 3.

## 1. Kết luận đối chiếu (1 phút)
1. **GPT không đổi hướng** của CONS-040. GPT đề nghị **duyệt chủ trương A1–A19 sau khi sửa câu chữ**, chốt X1 / X2 trước E1, giữ nguyên QĐ 91.
2. **Claude kiểm từng ý (V0 trên tệp):**
   - **17 ý GPT đúng → nhận.**
   - **2 ý GPT nói chưa chính xác về CONS-040:** A13 và A16 (CONS-040 đã ghi gần đúng ý GPT). Vẫn nhận phần sửa chữ.
   - **1 chỗ GPT tự lệch giữa vòng 1 và vòng 2** (X1: vùng chấm đen chưa đánh dấu).
3. **Hai lỗi thật của CONS-040 mà GPT bắt được:**
   - **X1 "2 số P" không có định nghĩa toán học.** Đánh dấu vùng `not_defect` không tạo ra GT dương mới, nên "P thứ hai" không phải precision. **GPT đúng — lỗi nặng nhất của CONS-040.**
   - **D6 chưa nói xét P và R trên thước nào.** Và "ghép tâm" chưa có công thức, ngưỡng khoảng cách, luật 1–1.
4. **Claude đổi ý 1 điểm:** **X4 → chọn (a)** theo GPT (pilot 25 ảnh chỉ dùng cho E1). Sau E1, cả Andy và Claude đã xem đầu ra GPT trên 25 ảnh này. Dùng lặp để chọn model sẽ bị thiên lệch chọn, và 25 ảnh quá nhỏ cho J18.
5. **Claude phát hiện thêm 1 xung đột GPT chưa nêu đủ:**
   - **X8(b) "người chỉ duyệt box" trái SRS-S1-001 / SRS-S2-002.** Hai yêu cầu này (Must) ghi nháp **box + mask** đưa người sửa.
   - Đề bài James ô J04 / J15 có mask và OBB là đầu ra.
   - GPT chỉ ghi điều kiện "nếu chỉ bàn giao box". → **Andy phải chốt mask / OBB có phải đầu ra bàn giao Stage 1 không.** Nếu có thì X8(b) không dùng được (hoặc cần sửa SRS).
6. **Đề nghị:** Andy **chưa duyệt CONS-040 v0.1**. Claude sửa thành **v0.2** theo bảng §3, rồi Andy duyệt một lần. Không cần gửi GPT lần 3, trừ khi Andy muốn kiểm v0.2.

## 2. Đối chiếu từng ý GPT
Ký hiệu: ✅ GPT đúng, nhận · ⚠️ GPT nói chưa chính xác về CONS-040 (V0), vẫn nhận phần hợp lý · ✎ nhận có điều chỉnh · ❗ xung đột mới.

### 2.1 Phần A (§4.1)
| Mã | GPT nói (R2) | CONS-040 v0.1 thật ghi | Đánh giá | Sửa CONS-040 |
|---|---|---|---|---|
| Tiêu đề / §0 | Không ghi "3 nguồn cùng hướng" như bằng chứng độc lập; không ghi "GPT 11 / 11 tốt nhất" như năng lực kỹ thuật — GPT đang tự đánh giá mình (R2a §5.1–5.2) | §0: "Ba nguồn cùng hướng chính" · "Nguồn tốt nhất: GPT — 11 / 11" | ✅ | §0 đổi thành "các nguồn đã tham gia có nhiều điểm cùng hướng; không phải 3 nguồn độc lập (Claude soạn phiếu, GPT chưa đọc bài Claude, Copilot thiếu câu, Grok chưa gửi)". "11 / 11" chỉ nói về **độ đủ của câu trả lời** |
| A1 | Ghi rõ zero-shot = không train / fine-tune trên dữ liệu khách; **khoá model ID thật** (không phải tên hiển thị), ngày chạy, API version, prompt hash, tiền xử lý trong manifest E1 | "GPT-6.1 Sol zero-shot …" | ✅ | Thêm vào A1 + checklist README E1 |
| A2 | Mask đẹp không xác nhận box / lớp | Đã có | ✅ | Giữ |
| A3 | Đúng | — | ✅ | Giữ |
| A4 | "Khi có phạm vi duyệt" → phải có **phạm vi dữ liệu + mục đích + protocol duyệt trước**; không chỉnh prompt / ngưỡng / checkpoint theo kết quả rồi gọi lần sau là độc lập; **không chạy trên tập niêm phong**; ghi `source_domain` / `target_domain` / hash / tiền xử lý | Câu ngắn | ✅ | Thêm 4 ranh giới vào A4 |
| A5 | "Không đầu tư thêm" → **"tạm dừng đầu tư trong phase hiện tại; chưa đủ bằng chứng kết luận kém hơn; mở lại khi E1 không đạt hoặc có yêu cầu lớp / điều kiện mới"**. Grounding DINO từng được nêu làm đối chứng | "Không đầu tư thêm GPT gọi tên M2 / Qwen / Grounding DINO / GPT-4o" | ✎ | Nhận câu sửa. **Lưu ý:** Grounding DINO **đã có kết quả âm** trên Hydro (F1 2,6 — CAL-RES-016), không phải "benchmark chưa chạy" như GPT viết. Câu sửa vẫn đúng vì là quyết định ưu tiên. Claude **không tìm thấy** trong CONS-028 chỗ Grounding DINO được nêu làm đối chứng (F13 chỉ ghi "open-vocab" thứ tự 5) → ý đó của GPT chưa kiểm chứng được |
| A6 | Protocol: phân ngẫu nhiên **theo video / cụm**, cân bằng độ khó + lớp; người không thấy nhánh kia trước khi xong ảnh; chạy cả hai model thì **lưu + khoá kết quả ẩn** trước khi mở đối chiếu | Ý chính có, thiếu chi tiết | ✅ | Thêm vào A6 (sẽ vào FID Stage 2) |
| A7 | Đúng; thêm "có đánh giá độc lập" | — | ✅ | Giữ + thêm |
| A8 | 768 px là cấu hình thử; tiền xử lý **cùng quy tắc train / inference**, kiểm cỡ vết sau xử lý; chọn checkpoint theo video / cụm, **tập cuối không quay lại chọn**; 3 seed = **3 lần train độc lập**; 1 seed → không trình bày như đã ổn định | Gần đủ | ✅ | Thêm 3 câu |
| A9–A11 | Đúng | — | ✅ | Giữ |
| A12 | Cổng Hydro **chỉ áp dụng khi model còn nhiệm vụ Hydro** · "suy giảm nghiêm trọng" phải có **chỉ số + ngưỡng đăng ký trước** · "giờ người lô sau không tăng" phải **chuẩn hoá theo ảnh / vết / độ khó** hoặc lô tương đương · thiếu bằng chứng = `insufficient_evidence` | Đã có "(nếu model còn nhiệm vụ Hydro)"; thiếu 2 điều kiện sau | ✅ | Thêm 2 điều kiện + tên trạng thái |
| A13 | Đổi "4 tầng gold" → **"4 loại nguồn đánh giá"**; chỉ Hydro là expert gold; `_09` / `_14` không tự là gold | ⚠️ CONS-040 A13 ghi **"4 tầng đánh giá"** (không ghi "gold"). Chữ "4 tầng gold" nằm ở bản phân tích GPT (G13), không ở CONS-040 | ⚠️ ✎ | Vẫn đổi "tầng" → "loại nguồn" (không phải bậc thay thế nhau) + tên riêng từng loại |
| A14 | Thêm: điều khoản gửi ảnh qua API, **lưu trữ / xoá dữ liệu**, quyền truy cập, provenance trước khi đưa ảnh khách vào dịch vụ ngoài | Có "kiểm quyền gửi ảnh ra API"; thiếu lưu trữ / xoá / truy cập | ✅ | Thêm |
| A15 | Đúng | — | ✅ | Giữ |
| A16 | Không khẳng định chắc P bị thổi cao → "có nguy cơ" | ⚠️ CONS-040 đã ghi **"có thể bị thổi cao"** | ⚠️ | Đổi chữ "có thể" → "có nguy cơ … không dùng để xếp hạng" (cùng nghĩa, chặt hơn) |
| A17–A18 | Đúng | — | ✅ | Giữ |
| A19 | Hai số 10 / 29 (Hydro) và 0 / 33 (LineVue) **khác nguồn, khác cách gán** → không so tỉ lệ trực tiếp, không coi là đã xác định nguyên nhân | "→ nghi lỗi định nghĩa / luật, không chỉ model" | ✅ | Sửa câu. Claude xác nhận: 10 / 29 = GPT gọi tên trên box **chuyên gia** Hydro; 0 / 33 = GPT **trùng nhãn Andy** trên LineVue — hai phép đo khác nhau |

### 2.2 Phần X (§4.2)
| Mã | GPT chọn (R2) | Claude v0.1 đề xuất | Đánh giá | Kết sau đối chiếu |
|---|---|---|---|---|
| **X1** | (a)+(b) ghép; gọi vùng là **`operational_confirmed_negative_region`**, không gọi expert GT. **Bỏ "2 số P"**: báo **FP trên vùng âm tính đã xác nhận + FP / ảnh**; precision chỉ khi đủ GT dương, luật ghép, mẫu số | (a)+(b), "báo 2 số P" | ✅ **GPT đúng — lỗi của Claude.** Đánh dấu vùng âm không tạo GT dương mới, nên "P loại vùng `not_defect`" không phải precision | **Sửa X1:** (1) P / R / F1 chuẩn của E1 **giữ nguyên định nghĩa**: mọi box GPT không ghép được box Andy = FP (trừ vùng `bat_dinh` = bỏ qua). (2) **Thêm chỉ số chẩn đoán:** số FP rơi vào vùng âm đã đánh dấu, tỉ lệ đó trên tổng FP, FP / ảnh. Luật "rơi vào": **tâm box GPT nằm trong polygon vùng âm** (đề xuất, khoá trước). ❗ **Lệch giữa vòng 1 và vòng 2 của GPT:** vòng 1 (G19) nói vùng chấm đen *chưa đánh dấu* → "không tính TP / FP / FN". Luật đó **không thi hành được** (không biết box nằm trên chấm đen chưa đánh dấu nếu không đánh dấu). Vòng 2 bỏ ý đó. Claude theo **vòng 2** |
| **X2** | (b), nhưng **IoU 0,5 là thước chính**; ghép tâm chỉ chẩn đoán, **phải có công thức + ngưỡng khoảng cách + ghép 1–1**; hai thước **trái nhau ở D6 → INCONCLUSIVE**, không lấy thước có lợi; D6 phải nói rõ xét P và R trên thước nào | (b) | ✅ | **Sửa X2, đề xuất luật cụ thể (Andy duyệt):** (1) **Ghép tâm:** box GPT ghép box Andy khi **tâm GPT nằm trong box Andy nới mỗi cạnh max(5 px, 25 % cạnh ngắn)**; ghép 1–1 Hungarian theo khoảng cách tâm. Ngưỡng 5 px / 25 % là **V3**, khoá trước khi chạy. (2) **D6 ("dừng")** khi **R < 0,2 và P < 0,5 trên IoU 0,5 VÀ cũng R < 0,2 và P < 0,5 trên ghép tâm**. Chỉ một thước chạm → **INCONCLUSIVE** → không kết luận "không bật"; báo Andy |
| **X3** | (b) có giới hạn: benchmark kỹ thuật riêng **sau khi E1 khoá cấu hình**; không vào E3; không người xem trước khi khoá; trên 25 ảnh chỉ gọi **đối chiếu vận hành / thăm dò**, không gọi accuracy / recall độc lập; "0 USD", "< 1 giờ GPU" = **ước tính** | (b) + stop rule có số | ✅ | **Sửa X3:** bỏ "stop rule quyết định model" → chỉ **báo mô tả** (so với GPT cùng ảnh, box ngoài cáp, đối chiếu box Andy); **không chọn model từ 25 ảnh**; chi phí ghi "ước tính". Cần QĐ / EXP riêng |
| **X4** | **(a)** — pilot chỉ theo protocol E1; J05 / J18 dùng các lô vận hành sau với protocol khoá | (b) dùng lặp | ✅ **Claude đổi ý → (a)** | Lý do nhận: sau E1, đầu ra GPT trên pilot đã được xem → dùng lặp để chọn model bị thiên lệch chọn; 25 ảnh quá nhỏ cho J18 |
| **X5** | Hai cổng (định vị theo tổng vết / gọi tên theo lớp) về kiến trúc, **chưa chốt số 100**; F32 dải hướng dẫn, không tự động | (b) hai cổng, ~100 (V3) | ✅ | **Thống nhất:** hai cổng; bỏ số 100 khỏi quyết định → chốt bằng đường học LineVue khi tới Stage 2 |
| **X6** | **(c)** trước mắt — chỉ số các lô sau theo protocol khoá; chưa đặt 10–15 ảnh vẽ mù / đợt (đụng QĐ 57 / 58) | (b) nếu Andy chịu công, không thì (c) | ✅ | **Thống nhất (c)**; (b) để mở, cần QĐ riêng |
| **X7** | (a) tách thử nghiệm / sản phẩm; cờ `licence_scope`; không kết luận pháp lý | (a) | ✅ | **Thống nhất** |
| **X8** | (b) **chỉ khi** Stage 1 chỉ bàn giao box; mask là sản phẩm phụ; nếu mask là đầu ra / dùng train / eval → **duyệt mask riêng**; tách `box_approved` / `mask_approved` | (b) | ❗ **Xung đột SRS** | SRS-S1-001 (Must): "VLM tìm vật → SAM 3 mask → nháp đưa người sửa"; SRS-S2-002: "model nháp box + mask → người sửa"; James J04 "box → mask → OBB", J15 "boxes and masks". → Theo đề bài, **mask / OBB là đầu ra** → (b) **trái SRS** nếu không sửa SRS. **Andy chọn:** (i) giữ mask là đầu ra → người duyệt cả mask (tách `box_approved` / `mask_approved`, E3 đo giờ cả hai phần) · (ii) Stage 1 giai đoạn này chỉ bàn giao box, mask = xem trước → **sửa SRS-S1-001 / S2-002** (QĐ mới) |
| **X9** | (b); khách xác nhận taxonomy nghiệp vụ không biến khách thành chuyên gia gán nhãn | (b) | ✅ | **Thống nhất** |
| **X10** | (a); **`out_of_scope` phải tách**: "model không hỗ trợ lớp" (phạm vi model) ≠ trạng thái nhãn | (a) | ✅ GPT đúng | Kiểm V0: CONS-034 B04 / B05 định nghĩa `out_of_scope` = **trạng thái nhãn** (lớp có trong danh mục, hồ sơ không bật). Ý "model Hydro7 gặp lớp ngoài → `out_of_scope`" (G18) **dùng lẫn nghĩa**. **Sửa:** thêm cờ riêng cho đầu ra model, vd `model_unsupported_class`; không dùng `out_of_scope` |

### 2.3 Gate 0–5 + phân công (R2b)
| Ý | Đánh giá | Ghi chú |
|---|---|---|
| Gate 0 khoá quyết định → Gate 1 E1 → Gate 2 E2 / E3 + khoá Stage 1 → Gate 3 RF-DETR diagnostic → Gate 4 mở Stage 2 → Gate 5 triển khai chính thức; "duyệt chủ trương ≠ duyệt mọi thí nghiệm" | ✅ | Khớp QĐ 91 (D3: Andy duyệt README trước khi chạy) + pipeline 12 bước. Đưa vào CONS-040 §6 |
| Gate 1: 5 điều kiện (luật + ví dụ vùng âm · cách đếm FP vùng âm · IoU 0,5 chính + ghép tâm chẩn đoán có ngưỡng · khoá model ID / prompt / crop / tiền xử lý / ngưỡng / manifest / schema · Andy đánh dấu vùng âm **trước khi xem** đầu ra GPT) | ✅ | Đây đúng là checklist README E1 (ALN-132) |
| Gate 2: tách `box_approved` / `mask_approved`; mask không phải đầu ra → không coi là nhãn đã nghiệm thu / nhãn train | ✅ | Phụ thuộc Andy chọn X8 |
| Gate 4: chưa đủ dữ liệu → tiếp GPT + người duyệt, **không ép model dự đoán lớp thiếu bằng chứng** | ✅ | Khớp X5 |
| Gate 5: INCONCLUSIVE / INSUFFICIENT_EVIDENCE không mặc định PASS | ✅ | Khớp F26 |
| Phân công "Người chạy thử nghiệm", "Nhóm dự án" | ✎ | Dự án chỉ có Andy + Claude → Claude chạy (sau Andy duyệt), Andy đánh dấu / vẽ / duyệt |
| R2b "không chờ thử nghiệm Stage 2 để chạy E1" | ✅ | Đúng QĐ 91 |

## 3. Bảng sửa CONS-040 → v0.2 (Claude sẽ làm khi Andy đồng ý)
| # | Chỗ | Sửa |
|---|---|---|
| 1 | Tiêu đề phụ + §0 | "Tổng hợp rà soát CONS-039 — đề xuất quyết định trình Andy"; bỏ "3 nguồn cùng hướng" như bằng chứng; ghi rõ giới hạn độc lập |
| 2 | A1 | Thêm: khoá model ID thật + API version + ngày + prompt hash + tiền xử lý trong manifest E1 |
| 3 | A4 | Thêm 4 ranh giới: phạm vi dữ liệu / mục đích / protocol duyệt trước · không chỉnh theo kết quả · không chạy tập niêm phong · ghi domain + hash |
| 4 | A5 | "Tạm dừng đầu tư trong phase hiện tại; chưa đủ bằng chứng kết luận kém hơn; mở lại khi E1 không đạt hoặc có yêu cầu mới" |
| 5 | A6, A8 | Thêm chi tiết protocol (chia theo cụm, khoá kết quả ẩn; 3 seed = 3 lần train; tập cuối không chọn checkpoint) |
| 6 | A12 | Ngưỡng "suy giảm nghiêm trọng" đăng ký trước; giờ người chuẩn hoá theo ảnh / vết / độ khó; trạng thái `insufficient_evidence` |
| 7 | A13 | "4 loại nguồn đánh giá" + tên riêng từng loại |
| 8 | A14 | Thêm lưu trữ / xoá dữ liệu, quyền truy cập, điều khoản API |
| 9 | A16, A19 | "có nguy cơ thổi cao"; A19 không so tỉ lệ trực tiếp |
| 10 | X1 | P / R / F1 giữ định nghĩa chuẩn; thêm FP trên vùng âm đã đánh dấu (tâm trong polygon) + FP / ảnh; bỏ "2 số P"; tên vùng `operational_confirmed_negative_region` |
| 11 | X2 | Luật ghép tâm cụ thể (nới max(5 px, 25 % cạnh ngắn), Hungarian 1–1, V3 khoá trước) + D6 xét cả hai thước, trái nhau → INCONCLUSIVE |
| 12 | X3 | Chỉ diagnostic mô tả, không chọn model, chi phí "ước tính" |
| 13 | X4 | Đề xuất Claude đổi sang (a) |
| 14 | X5, X6 | Bỏ số 100 khỏi quyết định; X6 đề xuất (c) |
| 15 | X8 | Ghi xung đột SRS-S1-001 / S2-002 + 2 phương án (i) / (ii) |
| 16 | X10 | Tách `model_unsupported_class` khỏi `out_of_scope` |
| 17 | §6 | Thêm Gate 0–5 + phân công Andy / Claude |
| 18 | §1 | Thêm nguồn "GPT vòng 2 (cross-check)" + tệp này |

## 4. Andy cần chốt (sau khi đọc tệp này)
| # | Câu hỏi | Claude đề xuất |
|---|---|---|
| 1 | Cho Claude sửa CONS-040 → v0.2 theo §3? | Có |
| 2 | **X8:** mask / OBB có phải đầu ra bàn giao Stage 1 (SRS-S1-001) không? | Theo đề bài James + SRS: **có** → chọn (i), duyệt cả mask, tách `box_approved` / `mask_approved`. Muốn giảm công thì (ii), nhưng phải sửa SRS bằng QĐ |
| 3 | **X2:** ngưỡng ghép tâm "nới max(5 px, 25 % cạnh ngắn)" — chấp nhận làm luật khoá trước? | Có (V3; chỉ là thước chẩn đoán) |
| 4 | X1, X3, X4, X5, X6, X7, X9, X10 | Theo cột "Kết sau đối chiếu" ở §2.2 (Claude và GPT đã cùng ý) |
