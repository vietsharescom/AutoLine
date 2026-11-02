# ALN-RPT-012 — KIM CHỈ NAM AUTOLINE: đề bài · quyết định hiệu lực · kết luận kiểm toán · kế hoạch thi hành · luật làm việc
ID: ALN-RPT-012 | Version: v0.2 | Status: DRAFT | Date: 2026-11-02
Truy vết: SRS-S1-004 (giờ người −20 %), SRS-S1-003 · 3 slide James (`docs/records/source/20261009_james_slides/`) · QĐ 2, 4, 5, 10, 14, 18, 25, 29, 56–59, 62, 88–91 · ALN-CONS-028 FINAL · Andy_Note/gpt_audit.md (lệnh GPT dòng 1–1567) · Andy_Note/audit_v3_consolidated.md
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Yêu cầu: Andy phiên 14 — "báo cáo toàn bộ thành 1 file sau audit đã thống nhất cuối cùng và toàn dự án xem đó là kim chỉ nam phải bám theo. viết lại cho tôi duyệt"

> **TRẠNG THÁI: DRAFT — CHỜ ANDY DUYỆT.** Khi Andy duyệt (QĐ mới), tệp này là **kim chỉ nam duy nhất** của AutoLine. Mọi phiên Claude đọc tệp này đầu tiên, sau PROJECT_STATUS.
>
> Tệp này **không tạo quyết định mới**. Nó gom các quyết định Andy đã duyệt và các kết luận kiểm toán đã đính chính vào một chỗ. Chỗ nào ghi `CHỜ ANDY` là chưa có quyết định.

---

## 0. Đọc 1 phút

1. **AutoLine làm gì:** hệ thống AI vẽ nháp nhãn lỗi cáp điện, người sửa trên CVAT, để **giảm giờ gán nhãn mà không giảm chất lượng nhãn**. Khung là 3 slide James: cold start → Stage 1 → Stage 2. **Gold không bao giờ train.**
2. **Hai câu hỏi tách riêng, không dùng số của câu này cho câu kia:**
   - **A — nghiên cứu (Hydro):** AI zero-shot tìm và gọi tên lỗi tốt đến đâu, đo trên nhãn chuyên gia Hydro.
   - **B — sản phẩm (LineVue):** sửa nháp AI có nhanh hơn vẽ tay ít nhất 20 % không, đo trên dữ liệu khách LineVue.
3. **Hiện trạng thật (02/11):**
   - Chưa có số nào trả lời câu B. Chưa đo giờ người lần nào.
   - Chưa có pipeline chạy thông trong AutoLine.
   - Trên LineVue **chưa có số tìm vết hợp lệ nào**: mọi số LVL đo trên nhãn v1.5 (KHOÁ QĐ 92). GPT là ứng viên cold start dựa trên số Hydro (F1 72,1); E1 là phép đo LineVue đầu tiên.
   - Model RF-DETR học trên Hydro **cũng là zero-shot với LineVue** (`ZERO_SHOT_PRETRAINED`, CONS-028 F03). Dùng thẳng thì đã thất bại một lần (125 / 137 box rơi ngoài cáp).
   - Hai kiểu "zero-shot" khác nhau — xem §2.3.
4. **Việc phải làm bây giờ (QĐ 91):** ba bằng chứng **E1** (GPT tìm vùng) · **E2** (vẽ tay bấm giờ) · **E3** (sửa nháp GPT bấm giờ), rồi qua cổng F26 để ra một trong ba kết luận: **bật tạm / không bật / chưa đủ bằng chứng** cho GPT vẽ nháp. Kế hoạch đã duyệt để **chuẩn bị**; **chưa duyệt chạy** cho đến khi Andy duyệt README E1.
5. **Không làm gì ngoài §6** khi chưa có QĐ mới.

---

## 1. Thứ bậc văn bản — khi mâu thuẫn, văn bản trên thắng

| Bậc | Văn bản | Vai trò |
|---|---|---|
| 1 | **3 slide James** + **lời Andy trong `docs/records/source/`** | Đề bài. Mọi yêu cầu phải truy về đây |
| 2 | **Quyết định Andy (QĐ)** — QĐ số lớn hơn thắng QĐ số nhỏ hơn khi cùng nội dung | Luật. Hiện hành nhất: **QĐ 91** (kế hoạch E1–E3) |
| 3 | **ALN-CONS-028 FINAL (QĐ 59)** — bảng F01–F32, thứ tự F28 | Thiết kế kỹ thuật đã duyệt. **Đã sửa bởi QĐ 89, 90, 91** (§3.2) |
| 4 | **Tệp này (ALN-RPT-012)** — khi APPROVED | Bản đọc hợp nhất của bậc 1–3 + kết luận kiểm toán. Lệch bậc 1–3 thì bậc 1–3 đúng và tệp này phải sửa |
| 5 | **`pipeline.html`** (sinh từ `configs/pipeline_map.yaml` + `configs/backlog.yaml`) | Thứ tự thi hành + trạng thái việc ALN. Phải khớp tệp này |
| 6 | FID / README EXP đã APPROVED | Đặc tả từng việc |
| 7 | Báo cáo kiểm toán, phiếu tư vấn AI, phụ lục | **Tham chiếu bằng chứng**, không phải luật |

**Thay thế (SUPERSEDED) khi tệp này được duyệt — giữ tệp, không xoá:**

| Tệp | Lý do |
|---|---|
| `Andy_Note/audit.md` v0.2 | Có 9 kết luận sai (đã rút ở audit_v2 §1.3) |
| `Andy_Note/audit_v2.md` v1.0 | Bản trung gian; có 2 chỗ quá mức (đã đính chính ở audit_v3 §2.3) |
| `Andy_Note/audit_v3_consolidated.md` v1.0 | Nội dung còn đúng đã gộp vào §4–§5 tệp này; giữ làm phụ lục số liệu chi tiết |
| `Andy_Note/ke_hoach_E1_E3.md` v0.2 (+ `.html`) | Giữ làm **phụ lục checklist chi tiết** của §6; không phải kế hoạch độc lập |
| EXP-018 (kế hoạch S1) | Andy bác (#689); đổi REJECTED ở ALN-136, giữ lịch sử |

**GPT auditor:** chưa có văn bản nào GPT chấm "ĐẠT — ĐƯỢC PHÉP CHUYỂN SANG BƯỚC TIẾP THEO". Mức cao nhất GPT đã cho là **"đồng ý duyệt có điều kiện"** cho kế hoạch E1–E3 v0.1 (gpt_audit.md dòng 1466–1567). Andy đã duyệt mức đó thành QĐ 91.

---

## 2. Đề bài gốc

### 2.1 James (3 slide, 09/10)

| Ô | Nguyên văn | Ghi chú AutoLine |
|---|---|---|
| J01 | 1 · Define class — Type, anchors, prompts | 7 lớp Hydro (QĐ 2, 18) — **xong** (FID-007, FID-014 DONE) |
| J02 | 2 · Build gold set — People label a small set; it is never trained on | Gold chuyên gia = **Hydro** (QĐ 10). LineVue **không có expert gold** (QĐ 57, 62) — chỉ có nhãn vận hành |
| J03 | 3 · VLM finds items — Boxes or points. Qwen locally; GPT only if data is public | GPT dùng được mọi bộ (QĐ 89). Qwen **loại khỏi vai trò tìm vết** (§4.2) |
| J04 | 4 · SAM 3 makes masks — Box prompt → mask → OBB | Chỉ là khâu hình học, không phải bộ tìm / phân loại |
| J05 | 5 · Good enough? — Score the drafts on the gold set | LineVue: cổng = **F26 trên lô sửa đầu** (QĐ 57, 59) |
| J06 / J07 | YES: nháp → người sửa · NO: người vẽ từ đầu trên CVAT | NO là nhánh hợp lệ, không phải thất bại |
| J09–J13 | Stage 1: lô → nháp → người sửa → đủ nhãn? | Đủ nhãn = đếm theo vết độc lập (F32) |
| J14–J18 | Stage 2: train v1 trên nhãn đã duyệt → model nháp → retrain khi đến hạn → **giữ nếu tốt hơn trên gold** | Tập "gold" LineVue để giữ / bỏ model: **CHỜ ANDY** (§7) |
| J19 | Slide 3 mục 1: LineVue GPT Test ~50 ảnh | LVL đã làm (LVL-EXP-037 / 038) |
| J20 | Slide 3 mục 2: Qwen local, so độ đúng box với model thương mại | LVL đã so (Qwen 0,06–0,33 vs GPT 0,69–0,74 trên Hydro, có giới hạn) |
| J21 | Slide 3 mục 3: Pipeline một người dùng | **Chưa có trong AutoLine** |
| Ghi chú slide | "Client data is never pooled" · "Gold set scores every model … never used for training" | Gộp train **được** — lệch có chủ đích (QĐ 4, 89) |

### 2.2 Mục tiêu do Andy đặt
- Giảm chi phí gán nhãn mà vẫn đúng chuẩn (QĐ 19, Andy #55).
- Khách mới chỉ đưa ảnh + prompt, **không phải vẽ lại** (QĐ 57, Andy #343).
- Chuẩn lớp duy nhất là **chuyên gia Hydro** (QĐ 10). Andy không phải chuyên gia (QĐ 57, 62).
- **Zero-shot chạy thật ở cold start, là baseline chính** (QĐ 5, 29).
- Thước đo sản phẩm: **giờ người −20 %** (QĐ 56), tuyên bố khi cận trên KTC 95 % < −0,20 (F26). Không tuyên bố "không giảm recall" khi chưa có phép đo độc lập (F26).

### 2.3 "Zero-shot" — hai nghĩa, không được lẫn

"Zero-shot" ở AutoLine = **0 nhãn của khách (LineVue) dùng để train hay chỉnh**. Có hai loại nguồn nháp đều thoả điều này:

| | **Z-VLM** — VLM theo prompt (GPT, Qwen) | **Z-PRE** — detector học trước (RF-DETR học trên Hydro, `ZERO_SHOT_PRETRAINED`) |
|---|---|---|
| Đã học gì | Không học gì về cáp; hiểu ảnh qua câu prompt | **Có giám sát** trên 3.864 box chuyên gia Hydro |
| Zero-shot với LineVue? | Có | **Có** (Andy đúng, #685) |
| Lớp | Bất kỳ lớp nào viết được thành prompt → hợp yêu cầu "khách mới chỉ viết prompt" (QĐ 57) | **Chỉ 7 lớp Hydro**; khách có lớp khác thì không tìm được |
| Phụ thuộc giống miền | Ít | **Nhiều** — LineVue khác Hydro: dây khác loại, vết nhỏ hơn 2–4 lần, ngoài trời |
| Bằng chứng trên LineVue | chưa có số hợp lệ (nhãn v1.5 KHOÁ QĐ 92) — E1 đo lần đầu | Dùng thẳng: 125 / 137 box ngoài cáp (đếm hình học); **chưa có phép thử có chuẩn hoá** |
| Trong QĐ | QĐ 5 / 29: zero-shot chạy thật ở cold start, baseline chính | QĐ 5: chỉ là nguồn nháp khi qua cổng LineVue · QĐ 59 F03: được làm nháp ngay |

**QĐ 91 không loại Z-PRE vì "không zero-shot".** Lý do Z-PRE chưa vào E3:
1. Bằng chứng duy nhất trên LineVue là âm.
2. Phép thử chuyển giao hợp lệ chưa có (EXP-018 bị bác).
3. E3 cần cô lập hiệu quả của **một** nguồn (GPT).

Z-PRE vẫn là ứng viên kiến trúc (§7 T1).

---

## 3. Quyết định đang hiệu lực

### 3.1 Bảng QĐ chủ chốt

| QĐ | Nội dung (rút gọn) | Hiệu lực |
|---|---|---|
| 2, 18 | 7 lớp Hydro, không `other` | Còn |
| 4, 89 | Gộp train được, ghi nguồn | Còn |
| 5 | Pipeline "C có điều kiện": zero-shot chạy thật ở cold start; **model nền chỉ là nguồn nháp khi qua cổng LineVue** | Còn — **mâu thuẫn QĐ 59 / 88**, đã xử lý **cho phạm vi E1–E3** bằng QĐ 91 (D1). Ngoài E1–E3: **CHỜ ANDY** (§7) |
| 10, 62 | Chuẩn duy nhất = gold chuyên gia Hydro; không chuyên gia; LineVue chỉ có nhãn vận hành | Còn |
| 14 | Train và chạy thật **cùng tỉ lệ** cỡ sợi (tạm ~75 px) | Còn — EXP-018 vi phạm điều này |
| 25 | Không holdout Hydro; 5-fold theo cụm (193 nhóm, 114 cụm) → số Hydro chỉ là CV | Còn |
| 29 | Zero-shot là baseline chính | Còn |
| 56–58 | Luật thắng −20 % giờ · khách mới không vẽ lại · vẽ tay ~10 ảnh chỉ để đo giờ (D-B) · người được thêm vết sót tối thiểu (D-A) | Còn |
| 59 | **CONS-028 FINAL** — bảng F01–F32 | Còn, đã sửa ở §3.2 |
| 88 | Tạm dừng cải thiện GPT **gọi tên** M1; đi tiếp detector-first | Còn cho gọi tên; **không chặn E1** (QĐ 91 D2) |
| 89 | Gỡ ràng buộc tự đặt: GPT / API dùng mọi bộ; cổng bước không chặn làm việc | Còn |
| 90 | Bỏ T11c → FID-007 DONE, đóng bước 2 | Còn |
| **91** | **Duyệt kế hoạch E1–E3** theo đánh giá GPT: D1 (i) · D2 · D3 · D4 (b) · D5 10 USD · D6 · D7 (a) · D8 · D10 · D12 | **Mới nhất** — chi tiết §6 |

### 3.2 CONS-028 — dòng F nào đã đổi

| Dòng F | Nội dung gốc | Đã sửa bởi | Hiện hành |
|---|---|---|---|
| F03 | Model nền RF-DETR 7 lớp Hydro, "được làm nguồn nháp ngay" | QĐ 91 D1 | **Trong E1–E3: không vào E3.** Ngoài E1–E3: CHỜ ANDY (§7) |
| F05 | GPT tìm vùng: prompt trung tính, ×2 là mốc, so ×1 / ×2 | — | Còn → là **E1** |
| F06 | Qwen không dùng tìm vết; "ảnh khách chỉ local" | QĐ 89 | Bỏ "chỉ local"; phần Qwen còn |
| F16 | Chấm 4 khâu A / B / G / C; box IoU 0,5 ghép 1–1 (FID-000 v0.6); mask / OBB khoá ở FID-000 v0.7 | — | Còn |
| F21 / F22 | `_09` nghiệm thu vận hành **một lần** sau khoá pipeline v0; `_14` niêm phong, mở một lần lúc bàn giao | — | Còn — `_09` / `_14` **độc lập một phần** (§4.4) |
| F24 | Không chuyên gia; không tuyên bố "expert-validated" cho LineVue | — | Còn |
| F25 | 2 tập ảnh riêng: tập 1 vẽ tay ~10 ảnh · tập 2 lô sửa đầu | QĐ 91 (D10) | Còn → **E2, E3** (E3 ~20 ảnh, ≥ 8 video) |
| F26 | R = (T_assisted − T_manual) / T_manual; PASS khi cận trên KTC 95 % < −0,20; ngưỡng `human_added`, `uncertain` đăng ký trước | QĐ 91 | Còn; bootstrap **theo cụm video** |
| F28 | Thứ tự: đợt 0 chuẩn hoá + model nền + N1 + vẽ tay → đợt 1 N2 GPT + EXP-015 → khoá pipeline v0 → đợt 2 lô sửa đầu → đợt 3 `_09` | QĐ 91 | **Trong phạm vi hiện tại: thứ tự §6.4** |
| F32 | "Đủ nhãn để train" đếm theo vết độc lập / lớp | — | Còn |

---

## 4. Hiện trạng có bằng chứng (bản kiểm toán cuối, đã đính chính)

Số lấy từ README / tệp kết quả. "LVL" = thí nghiệm dự án trước (09–28/10), chỉ đọc, chưa chạy lại.

### 4.1 Đã xong, đóng — không làm lại

| Việc | Kết quả |
|---|---|
| Kho dữ liệu | 9 bộ, 32.617 tệp, sha256, 0 biến động |
| EXP-000 / 010 / 012 | EDA · 193 nhóm vết / 114 cụm · 5-fold khoá |
| EXP-016 | 1 sợi ≈ 35–37 px (CV ≤ 3,5 %); cỡ box không suy ra được mức S1 |
| EXP-017 (N1) | GPT gọi tên trên box chuyên gia Hydro: M1 **0,579** (chưa xem 0,577 / đã xem 0,598); phương pháp thuộc tính M2 **FAIL** (Δ −0,327 [−0,394; −0,260]) |
| EXP-011, EXP-013 | KHÔNG ĐẠT — đã có hệ quả, không làm lại |
| FID-007, FID-014 | DONE — bộ lớp + khai báo lớp |
| T11 / RPT-010 | Luật vẽ áp được trên LineVue (1 người, 25 ảnh, 0 / 25 vướng) |
| FID-003 phần máy | 4.798 / 4.798 ảnh ĐẠT T3a / T3b / T7 / T8 / T9 |

### 4.2 Bằng chứng theo nguồn nháp

| Nguồn | Hydro (nhãn chuyên gia) | LineVue (nhãn Andy, vận hành) | Kết luận được phép |
|---|---|---|---|
| **GPT** | tìm vùng F1 0,69 (**chỉ 20 khung**, LVL-037) · gọi tên 0,58 (EXP-017) | chưa có số hợp lệ (KHOÁ QĐ 92) — E1 | Ứng viên tốt nhất; **chưa đủ làm detector** |
| **Qwen 2B / 4B** | F1 0,30–0,49 tuỳ cách hỏi (LVL-001 / 002 / 014) | cấp ảnh gần đoán mò trên nhãn thư mục khách (LVL-017 / 018 / 021); box cả ảnh / ngoài cáp (LVL-036) | **Loại khỏi vai trò tìm vết**; kiểm lần hai cũng không giúp (LVL-054) |
| **RF-DETR học Hydro** | F1 có lớp 0,641–0,655 **@ IoU 0,3** trên gold hydro_sim 289 khung, train 3.296 khung (LVL-010) | **dùng thẳng: 125 / 137 box ngoài cáp, 0 giữ** (LVL-038) | Mạnh trong miền; **chưa có phép thử chuyển giao hợp lệ** sang LineVue |
| **RF-DETR học LineVue** | — | train trên nhãn v1.5 — **KHOÁ QĐ 92, cấm dùng** | Chưa có lượt train trên nhãn LineVue chuẩn Hydro |
| **SAM 3** | từ box chuyên gia: IoU 0,28 (spaced) … 0,70 (welded) (LVL-003 / 006) | **không có thước độc lập** (LVL-042 đo vòng tròn) | Chỉ hình học; lỗi dài / mảnh kém |
| Cả chuỗi Qwen + SAM 3 | F1 ≤ 0,25 ở 6 / 7 lớp (LVL-011) | 65–96 % nháp là box cả ảnh (LVL-040, đếm hình học) | Không dùng được |
| Giờ người | sửa nháp Qwen tốn ~6–8 lần thao tác vẽ mới (LVL-005, 20 khung) | **chưa đo** | Nháp xấu làm **tăng** công |

### 4.3 Chưa có
- Số giờ người (E2, E3).
- GPT tìm vùng trên thước hiện hành (E1).
- Pipeline v0.
- Thước mask / OBB (FID-000 v0.7).
- Tập LineVue dùng lặp cho "giữ nếu tốt hơn".
- Văn bản licence cho model học trên Hydro.

### 4.4 Ba loại nhãn — không được lẫn

| Loại | Có ở đâu | Dùng cho |
|---|---|---|
| **Expert gold** | **Chỉ Hydro**: 3.864 box, 193 nhóm | Đánh giá nghiên cứu (nhánh A). Không train phần chấm |
| **Nhãn vận hành** | LineVue: 25 ảnh pilot (82 box, khoá `1354d48b…`), nhãn sửa nháp sau này. **Nhãn v1.5: KHOÁ QĐ 92** (QĐ 10) | Kiểm vận hành; train Stage 1 / 2 sau khi duyệt. **Không gọi là expert gold** |
| **Nhãn đo giờ** | E2 (sắp làm) | Chỉ đo giờ; không train, không làm thước |

**`_09` (194 ảnh) / `_14` (226 ảnh) — độc lập một phần:**
- Andy đã xem / vẽ cả 2 video ở LVL.
- ≥ 25 ảnh đã qua model trong 17 thí nghiệm LVL.
- 3 ảnh `_09` từng nằm trong tập train baseline A.
- ALN-EXP-011 đưa 18 ảnh vào phép đo, 8 ảnh trong bộ kiểm mắt.

Vẫn giữ vai trò F21 / F22. **Không dùng để train, tạo anchor, chỉnh prompt hay ngưỡng.**

### 4.5 Kết luận kiểm toán đã rút lại — không được dùng nữa

| Câu sai (đã rút) | Đúng là |
|---|---|
| "Andy vẽ ~50 ảnh gold LineVue trên `_09` / `_14`" | Trái QĐ 57, 62, F22 — không vẽ gold LineVue |
| "Gold Hydro nằm ngoài slide" | QĐ 10: Hydro là chuẩn duy nhất |
| "Chưa ai đo Hydro → LineVue" | LVL-038 đã đo kiểu dùng thẳng: thất bại |
| "SAM 3 chưa chạy lần nào" | Chỉ đúng trong AutoLine; LVL có số trên Hydro |
| Ngưỡng mặc định R ≥ 0,5 / P ≥ 0,5 | Không có căn cứ; ngưỡng phải dựng theo F26 / D9 |
| "Số zero-shot Hydro EXP-017 bị nhiễm" | EXP-017 đã tách: chưa xem 0,577 ≈ đã xem 0,598 |
| Số trong lệnh GPT "recall ~80 %, 0,4 %, 0,55 %"; "James yêu cầu quay lại Hydro" | Là F1 0,64–0,66 / (số LineVue v1.5 — KHOÁ QĐ 92) / ~0,56 (không phải %); quyết định Hydro là của Andy (QĐ 10) |

### 4.6 Vì sao trước đây làm sai dù đã có CONS-028 (bài học)
1. Claude **không bám thứ tự F28**:
   - vẽ tay F25 (đợt 0) chưa làm vì ALN-031 bị khoá nhầm bởi việc đã Done;
   - GPT tìm vùng N2 (đợt 1) chưa làm;
   - trong khi đó công dồn vào T11, bộ lớp linh động và 6 phiếu tư vấn trong khoảng 1 ngày.
2. Claude **đề xuất "cách A" cho EXP-018 trái F03 và QĐ 14** mà không cảnh báo: ảnh Hydro gốc, không chuẩn hoá cỡ, train và chạy khác tiền xử lý.
3. Khi soạn CONS-028, Claude **không đối chiếu QĐ 5** (mâu thuẫn F03).
4. Bản kiểm toán đầu tiên ngày 02/11 **lặp lại lỗi**: đề xuất trái QĐ 57 / F22.
5. **Gốc rễ:**
   - làm theo trí nhớ và tài liệu mới nhất, không đối chiếu từng việc với dòng F / QĐ;
   - hồ sơ quá nhiều (357 tệp .md, 37 mã tư vấn, 90 QĐ trong 5 ngày), nên luật chính bị chìm.

---

## 5. Kiến trúc

**Khung đang dùng:**
- Lưu đồ James 12 bước (F01).
- Các nguồn nháp là **module thay được**, cùng đầu vào / ra: ảnh → danh sách (box, điểm tin, lớp gợi ý, nguồn).
- **SAM 3 chỉ lo hình học.**
- Người sửa trên CVAT, có log thao tác + giờ.
- Stage 2 train RF-DETR **trên nhãn LineVue đã duyệt**.

**Đã chốt:**
- Qwen không tìm vết (F06; bằng chứng §4.2).
- Trong E1–E3 chỉ đo GPT draft (QĐ 91 D1).
- Model Stage 2 = model học trên nhãn đã duyệt (slide 2).

**Chưa chốt — CHỜ ANDY, sau E1–E3 (§7):**
- Model nền Hydro có làm nguồn nháp cold start không (QĐ 5 vs QĐ 59 / 88).
- Có hợp nhiều nguồn (hybrid) không — chưa có bằng chứng thuận: LVL-054 hợp nguồn cho R tăng nhưng FP × 4.

**Không được** chọn kiến trúc chỉ vì một model có số tốt trên một dataset. Không suy số Hydro sang LineVue.

---

## 6. KẾ HOẠCH THI HÀNH (QĐ 91) — việc duy nhất được làm bây giờ

**Câu hỏi:** có bật GPT vẽ nháp trong gán nhãn LineVue không? **Trạng thái:** đã duyệt để chuẩn bị; **chưa duyệt chạy**.

### 6.1 Ba bằng chứng

| Mã | Việc | Dữ liệu | Thước | ALN |
|---|---|---|---|---|
| **E1** | GPT tìm vùng (khâu A, bỏ lớp), cắt dải cáp ×1 / ×2 | **LineVue:** 25 ảnh pilot (`runs/ALN-044/pilot/danh_sach.json`, 15 video, không `_09` / `_14`), nhãn Andy khoá · **Hydro:** 226 khung EXP-017 + ~40 khung sạch, tách **đã xem / chưa xem / hỗn hợp ở cấp khung** | IoU 0,5 ghép 1–1 bỏ lớp (chính) · tâm, IoU 0,3 (chẩn đoán) · P / R / F1, TP / FP / FN / ignore, box ngoài cáp, giây, USD · KTC bootstrap theo video / cụm | ALN-132 |
| **E2** | Andy vẽ tay ~10 ảnh, bấm giờ (chỉ đo giờ) | LineVue 15 video, 1.782 ảnh; loại 25 ảnh pilot + 50 ảnh Gold LVL + khung cùng cụm | phút / ảnh, số box, thao tác | ALN-031 (chuẩn bị: ALN-135) |
| **E3** | Andy sửa nháp GPT (box + lớp gợi ý M1), bấm giờ | ~20 ảnh, ≥ 8 video, tách hẳn E2 | phút / ảnh + **6 loại thao tác:** giữ · sửa hình · xoá · đổi lớp · thêm (`human_added`) · bất định (`uncertain`) | ALN-133 (pipeline v0) · ALN-071 |
| **F26** | R = (T_assisted − T_manual) / T_manual | E2 + E3 | bootstrap **theo cụm video** riêng mỗi tập · PASS cận trên < −0,20 · FAIL cận dưới ≥ 0 · còn lại / KTC rộng → INCONCLUSIVE | ALN-071 |

### 6.2 Quyết định QĐ 91

| Mã | Chốt |
|---|---|
| D1 | E3 chỉ GPT draft; RF-DETR chưa vào E3, không bị loại khỏi kiến trúc |
| D2 | E1 không phạm QĐ 88 |
| D3 | Claude viết README + prompt; **Andy duyệt trước khi chạy** |
| D4 | Dải cáp 12 / 25 ảnh còn thiếu bằng Qwen + SAM 3, cùng cấu hình LVL; kiểm chất lượng |
| D5 | Trần **10 USD** cho E1 + E3 (tính cả lỗi gọi lại) |
| D6 | **Ngưỡng dừng pilot:** GPT ×2 trên LineVue có R < 0,2 **và** P < 0,5 → không chạy E3, kết luận "không bật" |
| D7 | Script bấm giờ từng ảnh, ghi JSON |
| D8 | Nháp E3 có lớp gợi ý GPT M1 |
| D9 | Ngưỡng `human_added` / `uncertain`: đăng ký **sau E2, trước E3** — **chờ số** |
| D10 | E3 ~20 ảnh, ≥ 8 video (quy mô thực dụng, không bảo đảm KTC hẹp); loại 50 ảnh Gold LVL |
| D11 | Bật / không bật GPT draft — **chờ số E1–E3** |
| D12 | Chuẩn hoá hồ sơ (EXP-018 REJECTED · EXP-003 4B INVALID do crash · sổ tiếp xúc `_09` / `_14` · audit cũ SUPERSEDED), giữ lịch sử — **không chặn thí nghiệm** (ALN-136) |

**Quy tắc `bat_dinh` khi chấm E1** (khoá trong README):
1. Ghép box xác nhận trước.
2. Box GPT còn lại trùng vùng `bat_dinh` thì **ignore** (không TP, không FP).
3. `bat_dinh` không tính FN.
4. Báo riêng số box bị ignore.

### 6.3 Ngoài phạm vi (không làm trong giai đoạn này)
- Retrain, auto-accept, active learning.
- Model nền Hydro trong E3.
- Nghiệm thu `_09`.
- EXP mới ngoài E1–E3. Trừ khi phát hiện lỗi làm phép đo không hợp lệ — khi đó phải nêu lỗi, ảnh hưởng, và xin Andy trước.

### 6.4 Trình tự + điều kiện dừng

| # | Việc | Ai | Xong khi |
|---|---|---|---|
| 1 | Viết README E1 (prompt, cấu hình, quy tắc `bat_dinh`, danh sách ảnh + sha, ngưỡng dừng, ngân sách) · tính Hydro đã xem / chưa xem cấp khung · dựng dải cáp 12 ảnh · chọn + khoá tập E2 / E3 · script bấm giờ | Claude | ALN-132, ALN-135 sẵn sàng trình |
| 2 | **Andy duyệt README E1 + danh sách ảnh** — chưa chạy trước bước này | Andy | README APPROVED |
| 3 | Chạy E1; Andy làm E2 song song → báo cáo + sổ cái **ngay** | Claude · Andy | có số E1, E2 |
| 4 | E1 chạm ngưỡng dừng D6 → **dừng**, kết luận "không bật", người vẽ từ đầu (nhánh NO slide 1). Không chạm → chốt D9 → pipeline v0 tối thiểu → E3 | Claude → Andy | có số E3, hoặc dừng có lý do |
| 5 | Tính F26 → **bật tạm / không bật / chưa đủ bằng chứng** → báo cáo + sổ cái | Claude | D11 có số để Andy quyết |
| song song | ALN-136 chuẩn hoá hồ sơ (D12) | Claude | không chặn bước nào |

Checklist chi tiết từng dòng: [ke_hoach_E1_E3.md](../../../../docs/records/Andy_Note/ke_hoach_E1_E3.md) v0.2 (phụ lục). Trạng thái việc: `docs/records/Andy_Note/Main reports/pipeline.html`.

---

## 7. Câu hỏi treo — quyết sau E1–E3, không làm trước khi có QĐ

| # | Câu hỏi | Cần gì để quyết |
|---|---|---|
| T1 | Kiến trúc tổng thể: model nền Hydro có làm nguồn nháp cold start không (QĐ 5 vs QĐ 59 / 88)? | Kết quả E1–E3; nếu giữ thì cần kế hoạch chuyển giao hợp lệ (cùng tỉ lệ QĐ 14, cùng tiền xử lý vùng cáp, cùng thước 25 ảnh, luật dừng ghi trước) — **không dùng lại EXP-018** |
| T2 | "Giữ model nếu tốt hơn trên gold" (slide 2) dùng tập LineVue nào, khi `_14` chỉ mở một lần? | Andy chọn: Hydro gold · tập vận hành LineVue dùng lặp (ghi rõ không độc lập) · hoặc chỉ số vận hành của lô sau |
| T3 | Licence model học trên Hydro dùng cho khách (LVL ghi CC BY-NC-SA "chỉ nội bộ" vs QĐ 164) | Văn bản giấy phép |
| T4 | Đánh giá độc lập thật cho LineVue | Video mới chưa ai xem, hoặc người duyệt thứ hai |
| T5 | Nhánh nghiên cứu Hydro zero-shot đầy đủ (khâu B có / không anchor, khâu G, khâu C) | Sau E1; mỗi phép đo phải chỉ ra câu hỏi nó trả lời |

---

## 8. Luật làm việc — Claude và toàn AutoLine phải bám

1. **Mỗi việc phải trỏ về một dòng của tệp này** (mục §6, hoặc dòng F / QĐ). Không trỏ được → không làm, hỏi Andy.
2. **Trước mỗi đề xuất, trích nguyên văn** dòng F / QĐ liên quan. Lệch thì nói rõ "lệch" và hỏi; không tự giải quyết mâu thuẫn giữa các QĐ.
3. **Kế hoạch chỉ ở một nơi:** `pipeline_map.yaml` / `backlog.yaml` → `pipeline.html`. Không lập kế hoạch riêng ở tệp khác (bài học #694).
4. **Mỗi thí nghiệm:** 1 README (Andy duyệt) → chạy → báo cáo §5 / §6 + 1 mục sổ cái **cùng lượt**. Không mở phiếu tư vấn AI cho việc đã có trong §6. Chỉ mở khi đổi phạm vi.
5. **Dữ liệu:**
   - gold không bao giờ train;
   - không `_09` / `_14` / nhãn v1.5 (KHOÁ QĐ 92) / 50 ảnh Gold LVL trong E1–E3;
   - không gọi nhãn Andy là expert gold;
   - không gộp số Hydro với LineVue;
   - không chỉnh prompt / ngưỡng sau khi xem số phần chấm.
6. **Số liệu:** mỗi kết luận có nhãn FACT / INFERENCE / UNKNOWN và trỏ tệp / run ID / sha. Ngưỡng chưa duyệt ghi PROPOSED. KTC rộng → INCONCLUSIVE, không hạ tiêu chuẩn.
7. **Hỏi Andy trước:** commit · push · xoá / di chuyển tệp · tiêu tiền vượt trần · đổi quyết định.
8. **Sửa tệp này:** chỉ khi có QĐ mới. Mỗi bản ghi lịch sử ở §10.

---

## 9. Khi Andy duyệt tệp này — Claude sẽ làm (chưa làm)

1. Ghi QĐ mới: "ALN-RPT-012 là kim chỉ nam".
2. Sửa con trỏ trong `CLAUDE.md` và dòng nhắc tự động (hook) từ "theo CONS-028 detector-first" thành **"theo ALN-RPT-012 (kim chỉ nam) — CONS-028 FINAL đã sửa bởi QĐ 89 / 90 / 91"**.
3. Đánh dấu SUPERSEDED các tệp ở §1 (giữ tệp, có dòng lịch sử).
4. Sửa phần ngoài E1–E3 trong `pipeline_map.yaml` cho khớp §5 / §7. Ví dụ: cổng bước 6 đang ghi "EXP-004 model nền + N2 DONE" → ghi rõ chờ T1.
5. Thêm kiểm bằng máy: mỗi việc ALN mới phải có trường trỏ về mục tệp này / dòng F (luật 1).
6. (Tuỳ Andy) gửi tệp này cho GPT kiểm đến khi GPT trả lời "ĐẠT".

---

## 10. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-02 | **KHOÁ QĐ 92** (Andy #720): bỏ mọi số LineVue nhãn v1.5 khỏi §0, §2.3, §4.2, §4.4, §8; LineVue chưa có số tìm vết hợp lệ — E1 đo lần đầu. Vẫn DRAFT chờ duyệt |
| v0.1 | 2026-11-02 | Soạn theo yêu cầu Andy phiên 14: gom đề bài · QĐ hiệu lực (CONS-028 + QĐ 89 / 90 / 91) · kiểm toán bản cuối đã đính chính (audit_v3 + các rút lại) · kế hoạch E1–E3 (QĐ 91) · câu hỏi treo · luật làm việc. **DRAFT chờ Andy duyệt** |
