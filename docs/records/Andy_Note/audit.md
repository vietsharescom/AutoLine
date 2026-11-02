# BÁO CÁO KIỂM TOÁN DỰ ÁN AUTOLINE — đối chiếu đề bài gốc, sai lệch, bằng chứng, kiến trúc và roadmap đề xuất

| Mục | Giá trị |
|---|---|
| Người yêu cầu | Andy Phan (chủ dự án), phiên 14, 2026-11-02 |
| Người lập | Claude (AutoLine) |
| Trạng thái | **DRAFT — chờ Andy duyệt.** Chưa sửa tài liệu nào khác, chưa chạy thí nghiệm nào (theo lệnh Andy) |
| Phạm vi | Toàn bộ AutoLine (repo `D:\AutoLine`, commit `2fac27b` + 13 tệp chưa commit của phiên 13) và bằng chứng kế thừa từ LVL (chỉ đọc) |
| Thước đối chiếu | **Chỉ đề bài gốc:** 3 slide James ([1.jpg](../source/20261009_james_slides/1.jpg) · [2.jpg](../source/20261009_james_slides/2.jpg) · [3.jpg](../source/20261009_james_slides/3.jpg)) và lời Andy trong `docs/records/source/` |
| Cách lấy số | Đếm trực tiếp trên đĩa / git lúc kiểm toán (V0). Số từ LVL ghi rõ "LVL" kèm tệp nguồn, mức tin thấp hơn |

---

## 0. Kết luận điều hành (đọc 1 phút)

1. **Sau 5 ngày AutoLine (29/10–02/11) và khoảng 3,5 tuần tính từ slide James (09/10), chưa có ô nào trong lưu đồ James chạy được từ đầu đến cuối trên dữ liệu khách LineVue.** Các phần còn thiếu:
   - không có gold LineVue (ô 2);
   - không có lượt nguồn nháp nào được chấm (ô 3);
   - SAM 3 chưa chạy lần nào trong AutoLine (ô 4);
   - không có cổng "Good enough?" (ô 5);
   - không có vòng gán nhãn Stage 1 / Stage 2;
   - không có phiên bản pipeline một người dùng nào (slide 3, mục 3).
2. **Công sức dồn vào thủ tục, không dồn vào sản phẩm:**

   | Hạng mục | Số lượng |
   |---|---|
   | Quyết định (QĐ 1–90) | 90 |
   | Mã tư vấn (CONS) | 37 |
   | Tệp tài liệu .md | 357 (4,6 MB), riêng hồ sơ tư vấn 2,3 MB |
   | Code thư viện `src/` | 4.263 dòng |
   | Script quản trị hồ sơ | ≈ 2.475 dòng |
   | Script chạy model / CVAT | ≈ 904 dòng |

3. **Kiến trúc hiện hành "detector-first" (CONS-028, QĐ 59) lệch slide 1:** slide ghi "VLM tìm đối tượng + SAM 3 tạo mask". Lý do lệch có bằng chứng thật nhưng yếu:
   - Ở LVL, VLM zero-shot tìm vết trên LineVue kém (GPT F1 0,44, Qwen 0,07).
   - **Giả định cốt lõi chưa đo lần nào:** model RF-DETR học trên Hydro sẽ tìm được vết trên LineVue.
   - Bằng chứng hiện có đi ngược giả định đó: dây LineVue khác loại, vết nhỏ hơn 2–4 lần, 3 trong 7 lớp Hydro không xuất hiện trong 25 ảnh pilot.
4. **Một số việc đã làm ngoài đề bài hoặc làm quá mức đề bài cần:**
   - "Gold Hydro": slide quy định gold là của dự án khách, tức LineVue.
   - Suy ngược chuẩn chuyên gia Hydro từ nhãn (EXP-016, RPT-009, kiểm mù luật).
   - Thu gọn khung LineVue (EXP-011 KHÔNG ĐẠT).
   - Vùng cáp Hydro (EXP-013 KHÔNG ĐẠT).
   - GPT gọi tên box có sẵn (EXP-017 FAIL): slide yêu cầu VLM **tìm** vết, không phải gọi tên vết đã có.
5. **Chưa đo thước của chính mục tiêu dự án:** SRS-S1-004 đặt mục tiêu giảm 20 % giờ người mà không giảm recall, nhưng chưa có mốc giờ vẽ tay (ALN-031 vẫn ở To Do).
6. **Đề xuất:** quay về đúng lưu đồ James. Cold start là cuộc thi giữa các nguồn nháp, chấm trên gold LineVue, và **model Hydro chỉ là một ứng viên**. Kết quả NO thì sang Stage 1, gán nhãn LineVue trong CVAT. Đủ nhãn thì sang Stage 2, train trên nhãn LineVue đã duyệt. Ưu tiên dựng **khung pipeline chạy thông** trước, tối ưu sau. Roadmap 4 giai đoạn ở §6, mỗi giai đoạn có cổng đo bằng số. Từ nay không mở nhánh tài liệu mới nếu chưa có số.

---

## 1. Đề bài gốc (chuẩn đối chiếu)

### 1.1 Slide 1 — Cold start: nhãn đầu tiên cho lớp mới

| Ô | Nội dung slide (nguyên văn) | Đầu ra phải có |
|---|---|---|
| 1 | Define class — Type, anchors, prompts | Thẻ lớp: tên, ảnh mẫu, prompt |
| 2 | Build gold set — People label a small set; it is never trained on | Gold **của dự án khách**, nhỏ, người vẽ |
| 3 | VLM finds items — Boxes or points. Qwen locally; GPT only if data is public | Box / điểm nháp do VLM tạo |
| 4 | SAM 3 makes masks — Box prompt → mask → OBB | Mask và OBB |
| 5 | Good enough? — Score the drafts on the gold set | Điểm nháp trên gold → YES / NO |
| YES | VLM + SAM 3 draft — In Stage 1, people check and adjust | Nháp lên CVAT |
| NO | People label — Stage 1 starts from scratch in CVAT | Vẽ tay trên CVAT |
| Ghi chú | Runs once per class, per project. Client data is never pooled. Gold set scores every model, now and later | Gold theo từng dự án; không gộp dữ liệu khách |

### 1.2 Slide 2 — Vòng gán nhãn hai giai đoạn
- **Stage 1:** Next batch → VLM → SAM 3 → People verify (CVAT) → đủ nhãn để train chưa? NO thì lặp lại, YES thì train model v1 trên toàn bộ nhãn đã duyệt.
- **Stage 2:** pre-label model tạo nháp (box và mask) → người sửa trên CVAT → đến lúc retrain chưa (N nhãn mới)? → retrain, **giữ model mới nếu tốt hơn trên gold**.

### 1.3 Slide 3 — Việc cần làm

| # | Việc | Nội dung |
|---|---|---|
| 1 | LineVue GPT Test | Thử GPT trên LineVue, mẫu ~50 ảnh, xem bằng mắt |
| 2 | Open Source Models | Họ Qwen: đo tốc độ chạy local, **so độ đúng box với model thương mại** |
| 3 | Pipeline Build | **Bản pipeline một người dùng**, gắn vòng auto-label, hạ tầng cho thử nghiệm Phase 1 |

### 1.4 Bổ sung từ Andy (nguồn trong `docs/records/source/`)
- **QĐ 19:** khách đưa vài chục đến vài trăm ảnh không nhãn, kèm mô tả và prompt. Stage 0 lặp cho đến khi "good enough". Andy và Claude quyết kỹ thuật, kể cả có dùng model nền / dữ liệu Hydro hay không.
- **ACC-04:** "Đạt slide 1" gồm (a) cổng chấm trên gold đi đúng nhánh và (b) báo chất lượng nháp theo lớp (R@10, P, giờ người). Mục tiêu dự án đo ở SRS-S1-004: **giờ người −20 %, không giảm recall**.
- **QĐ 29:** baseline chính là zero-shot.
- **QĐ 88:** Andy cho biết GPT / Qwen từng thử trên cáp và không cao, nên mới kết hợp RF-DETR. Không dậm chân tại chỗ.
- **Quan sát 02/11 (Andy):** dây LineVue bản rộng, khác dây Hydro, có nhiều loại dây. Vết chủ yếu là xước và crushed nhẹ; không thấy broken / bent.

---

## 2. Kiểm kê hiện trạng (số liệu V0)

### 2.1 Dữ liệu ([data/DATASET_TABLE.md](../../../data/DATASET_TABLE.md), `data_table --check`: 0 biến động)

| Bộ | Tệp | Nhãn | Vai trò theo đề bài |
|---|---|---|---|
| CableInspect-AD (Hydro) | 4.806 (12,98 GB) | 3.864 box chuyên gia, 7 lớp, 193 nhóm vết | Dữ liệu công khai: định nghĩa lớp, model nền (tuỳ chọn) |
| **LineVue (khách)** | **2.241 ảnh** | **0 nhãn dùng được** (nhãn thư mục sai: 7/10 ảnh "good" có lỗi theo Andy, RPT-010 §3) | **Dự án chính, nơi phải có gold và vòng lặp** |
| 25 ảnh pilot LineVue (Andy vẽ mù, T11) | 25 | 82 box lớp + 8 bất định | Ghi rõ "không phải gold, không phải nhãn train" |
| 6 bộ phụ (ds005, ds006, wire_rope, araz, overheat, kinectrics) | 25.517 | khác chuẩn | Tham khảo |

Model trên đĩa: Qwen3-VL 2B / 4B · SAM 3 · RF-DETR Small pretrain · 2 checkpoint LVL (baseline A, đã loại theo QĐ 29).

### 2.2 Thí nghiệm AutoLine — có phục vụ ô nào của slide không?

| EXP | Nội dung | Kết quả | Ô slide phục vụ | Đánh giá |
|---|---|---|---|---|
| 000 | EDA dữ liệu | DONE | chuẩn bị | Cần, nhưng chỉ là đầu vào |
| 003 | Benchmark Qwen (tốc độ, VRAM) | Chưa đạt: 2B chạy được, 4B crash (mã 139) | Slide 3 #2 (một phần) | **Chưa đo độ đúng box**, mà slide 3 #2 yêu cầu so với model thương mại |
| 010 | Nhóm vết Hydro | DONE | chia gold **Hydro** | Ngoài slide: gold của slide là gold dự án khách |
| 011 | Thu gọn khung trùng LineVue | **KHÔNG ĐẠT** (T1 347 px ngoài 380–480) | không ô nào | Ngoài slide |
| 012 | Chia Hydro phương án B | DONE | gold Hydro | Ngoài slide (như 010) |
| 013 | Vùng cáp / gần trùng / thước | **KHÔNG ĐẠT** (N1 1,83 % > 1 %) | chuẩn bị | Ngoài slide |
| 015 | Dải cáp LineVue bằng SAM 3 | **DRAFT, chưa chạy** | gần ô 4 | SAM 3 chưa chạy lần nào trong AutoLine |
| 016 | Đo chuẩn lớp từ box Hydro | ĐẠT | ô 1 (quá mức cần) | Slide chỉ yêu cầu "type, anchors, prompts" |
| 017 | GPT gọi tên box có sẵn (Hydro) | **FAIL** (cận trên KTC Δ = −0,26); M1 top-1 0,58 | lệch ô 3 | Slide yêu cầu VLM **tìm** vết; EXP này đo VLM **gọi tên** box chuyên gia đã vẽ |
| 018 | RF-DETR học Hydro → suy luận LineVue | **DRAFT, chưa chạy. Andy xác định kế hoạch viết sai, bỏ qua** (phiên 14) | — | **Loại khỏi kiểm toán:** không dùng làm bằng chứng, không dùng trong roadmap |

**Tổng kết:**
- 10 EXP: 6 DONE, 2 KHÔNG ĐẠT / FAIL, 2 chưa chạy (trong đó EXP-018 bị Andy loại vì kế hoạch sai).
- **0 / 10 EXP cho ra số "nháp tốt đến đâu trên LineVue".**
- **0 / 10 EXP đo giờ người.**

### 2.3 Feature (FID)
- APPROVED / DONE: 000 thước đo · 001 chia gold Hydro · 003 chuẩn hoá ảnh · 005 / 006 chép code · 007 bộ lớp Hydro (DONE) · 013 bộ chặn rò · 014 khai báo lớp (DONE).
- **FID-002 Gold LineVue: v0.4 DRAFT.** Đây là ô 2 của slide, điều kiện của mọi cổng đánh giá, và vẫn chưa duyệt.
- Không có FID cho: VLM tìm vết · SAM 3 → OBB · cổng Good enough · vòng Stage 1 / Stage 2 · CVAT nạp nháp / lấy nhãn · retrain.

### 2.4 Code — có gì chạy được theo lưu đồ

| Thành phần slide | Code AutoLine | Trạng thái |
|---|---|---|
| Thẻ lớp (ô 1) | `src/autoline/classes.py`, `taxonomy.py`, `declare.py` | Có |
| Gold dự án (ô 2) | — | **Không** (chưa có dữ liệu gold LineVue) |
| VLM tìm box (ô 3) | — (chỉ `t11_m1.py` gọi tên box có sẵn; `prep.py` đổi cỡ ảnh cho Qwen) | **Không** |
| SAM 3 box → mask (ô 4) | — | **Không** |
| mask → OBB (ô 4) | `geometry.py`, `masks.py` (chép từ LVL) | Có hàm, chưa nối vào luồng nào |
| Chấm nháp trên gold (ô 5) | `score.py` (665 dòng) | Có hàm, chưa có gold LineVue để chấm |
| CVAT đẩy nháp / lấy nhãn | `cvat_t8.py`, `cvat_t11.py` (dùng riêng cho pilot) | Một phần |
| Train / retrain model | `s1_stage0.py` (viết cho EXP-018, kế hoạch đã bị Andy loại; chỉ còn giá trị là code tham khảo) | Không dùng được như hiện tại |
| Điều phối batch, đếm nhãn, quyết định train / retrain | — | **Không** |

**Code quản trị hồ sơ:** progress 797 · check_docs 449 · dataset_xlsx 296 · backlog 287 · hook_guard 188 · data_table 176 · so_nhin 110 · session_digest 108 · leak_guard_inventory 64. **Tổng ≈ 2.475 dòng**, chưa kể `leak_guard.py` 546 dòng và `provenance.py` 215 dòng trong `src/`.

### 2.5 Nỗ lực quản trị (đếm trên đĩa)

| Chỉ số | Giá trị | Trong 5 ngày (29/10–02/11) |
|---|---|---|
| Quyết định Andy (QĐ) | 90 | ≈ 18 / ngày |
| Mã tư vấn AI (CONS) | 37 | ≈ 7 / ngày |
| Tệp lời Andy (`source/`) | 116 | |
| Tệp tài liệu .md (`docs/`) | 357 (4,6 MB) | |
| Commit | 48 (26 feat · 18 docs · 4 khác) | |
| Test | 849 (43 tệp) | Kiểm phần lớn hồ sơ và hàm phụ trợ, **không kiểm luồng pipeline** vì luồng chưa có |
| Sự cố CA | 24 | |

---

## 3. Sai lệch phát hiện

Mức độ: **NGHIÊM TRỌNG** = chặn mục tiêu · **LỚN** = tốn nhiều công mà không phục vụ mục tiêu · **VỪA** = cần chỉnh.

| Mã | Sai lệch | Bằng chứng | Mức |
|---|---|---|---|
| **D1** | **Kiến trúc lệch ô 3–4 slide 1:** slide là VLM + SAM 3; CONS-028 F03 lấy RF-DETR học trên Hydro làm nguồn nháp chính, VLM làm nguồn phụ | CONS-028 F03 / F28, QĐ 59, QĐ 88; slide 1 ô 3–4 | **NGHIÊM TRỌNG**: đổi giả định cốt lõi mà chưa đo (xem E1, E5) |
| **D2** | **Chưa có gold LineVue:** ô 2 là điều kiện của ô 5, của "keep if better on gold" và của ACC-04; mọi phép đo đều tắc ở đây | FID-002 v0.4 DRAFT; 0 ảnh gold có nhãn | **NGHIÊM TRỌNG** |
| **D3** | **Không có pipeline chạy thông** (slide 3 #3) | §2.4: thiếu ô 3, ô 4, điều phối, retrain | **NGHIÊM TRỌNG** |
| **D4** | **Chưa đo thước mục tiêu:** chưa có giờ vẽ tay / ảnh, nên không thể nói "−20 % giờ người" | ALN-031 To Do; EXP-018 S1-d tự ghi INCONCLUSIVE | **LỚN** |
| **D5** | **"Gold Hydro" và chia Hydro chiếm nhiều công:** slide nói gold là của từng dự án khách ("runs once per class, per project") | FID-001, EXP-010, EXP-012, QĐ 25–26, CONS liên quan | **LỚN**: chỉ cần nếu dùng model nền Hydro, và khi đó là valid nội bộ, không phải gold |
| **D6** | **Define class quá mức:** slide là "type, anchors, prompts"; AutoLine đã làm FID-007 (v2.0), FID-014, EXP-016, RPT-009, luật H01–H04, kiểm mù, bộ lớp linh động B01–B18 | QĐ 60–90 phần lớn xoay quanh lớp; CONS-033 / 034 / 035 / 036 | **LỚN** |
| **D7** | **VLM được thử ở đúng phần slide không yêu cầu** (gọi tên box có sẵn), còn phần slide yêu cầu (tìm box trên LineVue, so với GPT) thì AutoLine chưa đo | EXP-017 FAIL; RPT-010 §4 (GPT gọi đúng 0 / 33 crushed); EXP-003 chỉ đo tốc độ | **LỚN** |
| **D8** | **Thí nghiệm ngoài lưu đồ:** thu gọn khung, vùng cáp, thước lộ, rò rỉ | EXP-011, EXP-013 (cả hai KHÔNG ĐẠT), FID-013, `leak_guard.py` | **VỪA**: phòng rò rỉ là đúng nguyên tắc nhưng làm trước khi có thứ để rò |
| **D9** | **Quản trị lấn sản phẩm:** ≈ 18 QĐ / ngày, ≈ 7 phiếu tư vấn / ngày, ≈ 2.475 dòng code quản trị so với ≈ 900 dòng chạy model / CVAT | §2.5 | **LỚN**: QĐ 89 đã gỡ một phần ràng buộc tự đặt, nhưng thói quen vẫn còn |
| **D10** | **Nhầm khái niệm và trả lời lòng vòng làm mất niềm tin** (ví dụ nói EXP-018 "không zero-shot") | ALN-SES-20261102-13 | **VỪA** |
| **D11** | **Hydro → LineVue chưa đo trong khi có tín hiệu lệch miền mạnh** | §4 E5 | **LỚN**: kiến trúc lấy "model nền Hydro" làm chính mà chưa có phép đo nào |
| **D12** | **Kế hoạch thí nghiệm viết sai mà vẫn đi đến sát lượt chạy GPU:** kế hoạch EXP-018 được một phiên Claude viết dựa trên đọc tài liệu; Andy xác định là sai (phiên 14) | EXP-018 v0.2 DRAFT; ALN-SES-20261102-13 | **LỚN**: cho thấy kế hoạch được dựng từ hồ sơ nội bộ thay vì từ đề bài; mọi kế hoạch EXP mới phải truy thẳng về một ô slide và được Andy đọc trước khi chạy |

---

## 4. Đánh giá lại bằng chứng

Mức tin: **Mạnh** = đo đúng miền, đúng nhãn, có tệp chạy lại được · **Vừa** = đúng hướng nhưng nhãn hoặc miền có lỗi · **Yếu** = gián tiếp hoặc ít mẫu · **Không có**.

| # | Mệnh đề đang làm nền cho kiến trúc | Bằng chứng | Mức tin | Ghi chú |
|---|---|---|---|---|
| E1 | VLM zero-shot tìm vết LineVue kém | LVL: GPT nguyên khung F1 0,26 (R 0,15) → cắt dải cáp ×2 F1 0,44 (P 0,77 / R 0,31), ~2 box / ảnh; Qwen 4B F1 0,07 (LVL-EXP-038, [ALN-REF-013](../references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md)) | **Vừa** | Chấm trên nhãn v1.5 mà QĐ 10 đã xác định sai chuẩn; mẫu nhỏ. Hướng "VLM yếu" khả tin, con số chính xác thì không |
| E2 | Detector học **trên nhãn LineVue** tốt hơn VLM | LVL-EXP-056: RF-DETR R1-tile R@10 0,52 / P 0,59, F1 ≈ 0,56; tăng nhãn 45 → 85 ảnh kéo R từ 0,08 lên 0,52 ([SO_KE_THUA](../SO_KE_THUA.md)) | **Vừa** | Nhãn v1.5 sai chuẩn; có rò `new_inspection_09`. **Tín hiệu đáng giá nhất:** vài chục ảnh LineVue có nhãn là đòn bẩy lớn |
| E3 | RF-DETR học tốt trong miền Hydro | LVL CAL-RES-030: F1 80,6–83 khi đủ dữ liệu; few-shot 44 box / lớp 72,1 ≈ GPT-6 zero-shot 72,1 | **Vừa–Mạnh** (trong miền Hydro) | Không nói gì về LineVue |
| E4 | Pretrain miền ngoài giúp fine-tune | LVL CLM-264: +1,4 F1 (pretrain transmission-line → Hydro, 44 box / lớp, 3 seed) | **Yếu** | Lợi nhỏ, chưa thử khi đủ dữ liệu |
| **E5** | **Model Hydro dùng được trên LineVue (giả định của D1)** | **Chưa đo.** Bằng chứng ngược: dây LineVue bản rộng / nhiều loại dây (Andy 02/11) · cạnh ngắn box trung vị **27,8 px** so với Hydro **56–130 px** · pilot 25 ảnh **không có broken / bent / spaced** (3 / 7 lớp) · 39 / 82 box là long scratch, 33 / 82 là crushed (RPT-010 §3) | **Không có** (ngược chiều: Yếu) | Đây là lỗ hổng lớn nhất. Một nửa sức chứa của model 7 lớp dành cho lớp chưa thấy trên LineVue |
| E6 | GPT gọi tên lớp | Hydro M1 top-1 0,58 (đoán ngẫu nhiên 0,14); LineVue 44 / 82 trùng Andy, crushed 0 / 33 | **Vừa** | Không phải câu hỏi slide đặt ra |
| E7 | Phải có chuẩn lớp suy ngược từ chuyên gia mới gán được | EXP-016: kích thước box không suy ra được mức S1 (light 1 / 91) | **Yếu** cho kết luận "cần" | Slide không yêu cầu; người gán (Andy) đã vẽ 25 ảnh với 0 / 25 cờ vướng (RPT-010 §3), tức là luật hiện tại đã đủ dùng để vẽ |
| E8 | Qwen chạy được local | EXP-003: 2B 40 / 40 parse nhưng sát trần VRAM (còn 167 MiB); 4B crash | **Vừa** | Chưa có số độ đúng |
| E9 | SAM 3 cho mask tốt trên vết cáp | Không có số AutoLine (EXP-015 chưa chạy) | **Không có** | Ô 4 của slide hoàn toàn chưa kiểm |

**Kết luận phần bằng chứng:**
- **(a)** Lập luận "VLM yếu" có cơ sở ở mức Vừa (E1).
- **(b)** Lập luận "vì vậy dùng model học trên Hydro làm nguồn chính" **không có bằng chứng** (E5) và còn có tín hiệu ngược.
- **(c)** Bằng chứng mạnh nhất hiện có (E2) chỉ về **đúng hướng Stage 1 → Stage 2 của James**: gán nhãn vài chục ảnh LineVue rồi train detector trên chính LineVue.

---

## 5. Kiến trúc đề xuất (bám slide, có điều chỉnh theo bằng chứng)

### 5.1 Nguyên tắc
1. **Đơn vị là dự án khách** (LineVue). Gold, cổng và model đều theo dự án. Hydro chỉ đóng vai trò tài nguyên công khai: định nghĩa lớp, ảnh mẫu, pretrain tuỳ chọn.
2. **Cold start là cuộc thi giữa các nguồn nháp, chấm trên gold LineVue.** Không chọn trước nguồn nào là "chính". Nguồn nào thắng trên gold thì dùng. Không nguồn nào đạt thì NO, sang vẽ tay. Đây đúng là nhánh NO của slide, không phải thất bại.
3. **Làm pipeline chạy thông trước, tối ưu từng khối sau.** Mỗi khối là một module có giao diện vào / ra cố định, thay được.
4. **Thước đo chính là thước của khách:** giờ người / ảnh và recall trên gold. Mọi thí nghiệm phải trả lời một ô slide bằng số.

### 5.2 Sơ đồ khối

```
[Thẻ lớp LineVue]  tên · 3–5 ảnh mẫu · prompt  (tái dùng taxonomy.py; chỉ các lớp thật sự có trên LineVue)
        │
[Gold LineVue]  ~50 ảnh, 2 video giữ riêng (ni_09, ni_14), Andy vẽ, đo phút / ảnh  ← đồng thời là mốc giờ người
        │
[Nguồn nháp — chạy song song, cùng giao diện: ảnh → list(box, lớp, điểm)]
   A. GPT (cắt dải cáp ×2, code LVL)  B. Qwen3-VL 2B local  C. RF-DETR học Hydro (kế hoạch mới, không theo EXP-018)  D. SAM 3 prompt chữ
        │
[SAM 3: box → mask → OBB]  (geometry.py / masks.py đã có)
        │
[Cổng Good enough] score.py, ghép tâm 1–1, theo lớp, ngưỡng Andy chốt trước
   ├─ YES → nháp lên CVAT (Stage 1: người sửa)
   └─ NO  → CVAT trống (Stage 1: người vẽ)
        │
[Vòng Stage 1]  batch → CVAT → lấy nhãn đã duyệt → đếm → đủ N₁ ảnh?
        │ YES
[Stage 2]  train RF-DETR trên nhãn LineVue đã duyệt (pretrain: COCO hoặc Hydro, chọn bằng số)
   → nháp → CVAT sửa → đủ N₂ nhãn mới → retrain → GIỮ nếu tốt hơn trên gold
```

### 5.3 Điều chỉnh so với CONS-028 (cần QĐ mới vì đổi dòng F)

| Dòng | Hiện hành | Đề xuất |
|---|---|---|
| F03 | RF-DETR Hydro là nguồn nháp chính | RF-DETR Hydro là **ứng viên C** trong cuộc thi cold start; vai trò chính thuộc RF-DETR **học trên nhãn LineVue** ở Stage 2 |
| F28 thứ tự | detector-first | **gold-first** → cuộc thi nguồn nháp → vòng lặp |
| Gold | Gold Hydro (FID-001) và gold LineVue (FID-002 DRAFT) | **Chỉ gold LineVue** là gold theo slide; phần chia Hydro đổi tên thành valid nội bộ của ứng viên C |
| Bộ lớp | 7 lớp Hydro cố định cho mọi ảnh | 7 lớp Hydro giữ làm từ điển; **thẻ lớp LineVue chỉ bật các lớp có thật trên gold** (QĐ 84 bộ lớp linh động đã cho phép) |

---

## 6. Roadmap đề xuất

Mọi mốc là ước tính và cần Andy duyệt. Mỗi giai đoạn kết thúc bằng **một báo cáo có số + một mục sổ cái**, không mở QĐ hay phiếu tư vấn trung gian trừ khi đổi phạm vi.

| GĐ | Việc | Đầu ra đo được | Cổng qua | Ước tính |
|---|---|---|---|---|
| **0** Đóng băng | Andy duyệt báo cáo này · QĐ sửa F03 / F28 · ngừng mở nhánh tài liệu mới | 1 QĐ | Andy "làm" | 0,5 ngày |
| **1** Gold + mốc giờ | Chốt FID-002 (bản tối giản) · Andy vẽ ~50 ảnh từ 2 video gold trên CVAT · **ghi phút / ảnh** · thẻ lớp LineVue theo các lớp thực có | gold LineVue khoá sha · phút / ảnh (mốc SRS-S1-004) · số vết theo lớp | gold ≥ 50 ảnh có nhãn; có phút / ảnh | 1–2 ngày (phụ thuộc giờ của Andy) |
| **2** Cuộc thi cold start | Dựng giao diện nguồn nháp chung · chạy A, B, D trên gold (C chỉ chạy nếu Andy duyệt kế hoạch mới viết từ slide, không dựa EXP-018) · SAM 3 box → mask → OBB · chấm theo lớp | Bảng R / P ghép tâm 1–1 theo lớp × từng nguồn · tỉ lệ mask hợp lệ · giây / ảnh | Andy đặt ngưỡng trước → YES / NO cho từng nguồn | 2–3 ngày (C nếu có: thêm vài giờ GPU, ước lượng lại khi có kế hoạch) |
| **3** Khung pipeline một người dùng (slide 3 #3) | `pipeline.py` điều phối: batch → nguồn nháp tốt nhất (hoặc rỗng) → CVAT → lấy nhãn → đếm → kích hoạt train / retrain → chấm gold → giữ / bỏ | Chạy thông 1 vòng trên 1 batch thật · test tích hợp end-to-end | 1 vòng Stage 1 chạy không cần tay ngoài CVAT | 3–5 ngày |
| **4** Stage 1 → Stage 2 thật | Andy làm 2–3 batch LineVue (ví dụ 30 ảnh / batch) có hoặc không có nháp · train v1 khi đủ nhãn (E2 gợi ý ~85 ảnh) · Stage 2 sửa nháp | Phút / ảnh theo batch so với mốc GĐ1 · R / P model v1 trên gold · đường học theo số ảnh | **Giờ người −20 % mà recall trên gold không giảm** (SRS-S1-004), hoặc báo trung thực là chưa đạt và vì sao | 1–2 tuần |

**Tạm dừng cho đến khi GĐ 4 có số** (không xoá, chỉ dừng):
- kiểm mù luật crushed (ALN-129);
- chẩn đoán crop GPT;
- FID-001 v1.3;
- thu gọn khung LineVue;
- T6 / T2d / T5 / T4 của ALN-036 (chỉ giữ phần chuẩn hoá ảnh mà GĐ 2 cần);
- EXP-004 5-fold Hydro;
- **EXP-018: bỏ qua theo lệnh Andy (kế hoạch sai); không chạy B3.**
- mở rộng bộ chặn rò.

**Giữ lại và dùng ngay:**
- `score.py` (thước, đã có test);
- `geometry.py` / `masks.py` (OBB);
- `taxonomy.py` / `classes.py` (thẻ lớp);
- code CVAT pilot;
- 25 ảnh pilot (tập dev để chỉnh prompt; không chọn ngưỡng trên gold).

---

## 7. Quyết định cần Andy

1. **Duyệt hướng §5:** gold-first, cuộc thi nguồn nháp, RF-DETR Hydro chỉ là ứng viên. Đây là đổi dòng F03 / F28 của CONS-028 (QĐ 59), nên cần QĐ mới.
2. **Gold LineVue:** cỡ ~50 ảnh từ 2 video `new_inspection_09` / `_14`, Andy vẽ, có bấm giờ. Đồng ý không?
3. **Ứng viên C (model học Hydro):** EXP-018 đã bị bỏ qua (Andy, phiên 14). Có cần viết kế hoạch mới từ slide cho ứng viên C, hay chỉ thi A / B / D?
4. **Ngưỡng "Good enough"** (OPN-07): Andy đặt trước GĐ 2. Đề xuất mặc định để Andy sửa: recall ghép tâm ≥ 0,5 **và** precision ≥ 0,5 trên các lớp có ≥ 10 vết trong gold.
5. **Quản trị:** từ GĐ 1 trở đi chỉ ghi 1 báo cáo / giai đoạn + sổ cái; QĐ chỉ khi đổi phạm vi; không mở phiếu tư vấn cho việc nằm trong roadmap. Đồng ý không?
6. Andy đã nhắc "vứt hết lưu đồ + pipeline.html" (phiên 13). Đề xuất: **giữ lại, không xoá**, đánh dấu "thay bằng roadmap §6" sau khi Andy duyệt. Cần Andy xác nhận.

---

## 8. Giới hạn của báo cáo
- Số LVL (E1–E4) đọc từ tệp tham chiếu trong `docs/records/references/`, không chạy lại. Nhãn LVL v1.5 đã được xác định sai chuẩn (QĐ 10), nên mức tin tối đa là "Vừa".
- Số dòng code đếm cả dòng trống và chú thích; số QĐ đếm theo tên tệp `source/` (QĐ cao nhất là 90).
- Ước tính thời gian trong §6 là ước tính của Claude, chưa có đo đạc. Thời gian GĐ 1 và GĐ 4 phụ thuộc giờ vẽ của Andy.
- Theo lệnh Andy, báo cáo này **chưa** ghi vào PROJECT_STATUS, sổ cái hay pipeline.html. Các việc đó làm sau khi Andy duyệt.

## 9. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-02 | Lập theo yêu cầu Andy phiên 14: "quay về đề bài gốc … báo cáo chính thức có số liệu và bài bản" |
| v0.2 DRAFT | 2026-11-02 | Andy: "kế hoạch EXP-018 … viết sai. bỏ qua bên kế hoạch EXP-018" → loại EXP-018 khỏi bằng chứng và roadmap; thêm D12; sửa câu hỏi 3 |
