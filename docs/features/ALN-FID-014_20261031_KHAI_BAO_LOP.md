# ALN-FID-014 — Khai báo lớp: class card + prompt + anchor (ô James J01 "Define class — Type, anchors, prompts")
ID: ALN-FID-014 | Version: v0.1 | Status: DRAFT | Date: 2026-10-31
Truy vết: SRS-CS-001, SRS-CS-004, SRS-S1-005, SRS-DATA-001 | Bước pipeline: 2 · J01
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `configs/class_cards/hydro7_cards.yaml` · `configs/prompts/vlm_tim_vung.yaml` · `src/autoline/declare.py` · `tests/test_declare.py`
Dự án: AutoLine (project_id: autoline) · Backlog: **ALN-055** (FID) · **ALN-056** (code + 3 chỗ vướng) · Căn cứ: slide 1 ô J01 · QĐ 19 · QĐ 8 · QĐ 27 (4) · QĐ 29 · ALN-REF-008 §11b · FID-007 v1.1 · FID-013 v1.1 LG-1, LG-6 · Andy 2026-10-31 "làm theo trình tự của kế hoạch làm cho xong 2. Define class" (= Q6 cho viết)

## 1. Mục tiêu (1–2 câu)
Hoàn tất ô J01: mỗi lớp của dự án có **type** (FID-007, đã có) + **class card** (mô tả chữ cho người và model) + **prompt** (câu gửi VLM) + **anchor** (ảnh mẫu cho model, nếu dùng) — **có phiên bản, máy kiểm được, không rò**, để bước 6 (VLM tìm vật, J03 / J19) chạy được mà không phải tự chế câu chữ lúc chạy.

## 2. Phạm vi — làm / không làm
**Làm:** (1) class card 7 lớp sinh từ manifest FID-007 + nguồn đã có · (2) mẫu prompt tìm vùng (VLM) khoá sha + test snapshot · (3) đường đi từ đầu vào khách (QĐ 19: mô tả công ty / ngành + câu yêu cầu) sang khai báo dự án · (4) sổ anchor cho model (định dạng, dòng dõi, quyền dùng) + chọn anchor theo fold · (5) ghi `class_card_version` · `prompt_version` · `anchor_set_version` vào request + `RUN_INFO` · (6) 3 chỗ vướng ở `leak_guard` (ALN-056).
**Không làm:** đổi taxonomy (FID-007 là nguồn duy nhất lớp + mức) · gọi tên lớp bằng ảnh mẫu kiểu vector DINOv2 / logistic (**SRS-S1-005 cấm**) · chạy VLM (bước 6, FID-008, EXP-014) · chọn prompt "tốt nhất" (việc của EXP, đo trên cùng thước) · GPT (gửi ảnh ra ngoài = Andy xác nhận riêng, Q7).

## 3. Cách làm
### 3.1 Type — dùng nguyên FID-007
`declare.py` đọc lớp + mức **chỉ qua** `classes.load()`; class card nào có lớp / mức không có trong manifest → lỗi. Không định nghĩa lớp lần thứ hai.

### 3.2 Class card (`configs/class_cards/hydro7_cards.yaml`, `class_card_version`)
Mỗi lớp một thẻ, **chỉ ghép từ nguồn đã có**, không viết định nghĩa mới:
| Trường | Nguồn |
|---|---|
| `name`, `class_id`, `muc` | manifest FID-007 (tham chiếu, so sha) |
| `dinh_nghia_en` (mỗi mức) | manifest `dinh_nghia_s1` — nguyên văn bảng S1 (ALN-REF-007 §3.1) |
| `de_lan_voi` (lớp hay nhầm + dấu hiệu phân biệt) | `ALN-REF-011/huong_dan_phan_biet.html` §2 (7 cặp) — bản người đã dùng cho bài kiểm 2 |
| `khong_phai` (hiện tượng ngoài 7 lớp: mold, shadow, đổi màu…) | FID-007 §3.2 A2 |
| `audience` | `human` · `model` — một thẻ có hai bản chữ: bản người (tiếng Việt + Anh), bản model (**chỉ tiếng Anh**, ngắn, không ví dụ ảnh) |
- Bản model dùng trong prompt gọi tên **chỉ khi** Andy chọn có bước gọi tên bằng VLM (câu hỏi 2). Mặc định: **VLM chỉ tìm vùng `defect`, không gọi tên** (luật LVL giữ số 2 "tìm vùng trước, gọi tên sau"; SRS-S1-005: tên do người chọn trong CVAT hoặc model đa lớp đã train).

### 3.3 Prompt tìm vùng (`configs/prompts/vlm_tim_vung.yaml`, `prompt_version`)
- Mẫu `{system, user}` + `sha256` đúng dạng `leak_guard.build_request` đang nhận; chỗ trống duy nhất `{image_id}` (mã mờ, FID-013 LG-1).
- Câu chữ theo SRS-CS-004 + ALN-REF-008 §11b: **trung tính** "list every visible defect on the cable, including small or light ones"; **giữ** "Only consider the cable itself; ignore the background, clamps, bolts and support hardware"; **không** có "may need repair", "natural wear … NOT defects"; đầu ra JSON box (+ điểm tin cậy nếu model trả). Bản đầu = mốc zero-shot (QĐ 29); đổi câu chữ = `prompt_version` mới + EXP mới (§11b (3)).
- **Không** đưa chữ tự do của khách vào prompt (xem 3.4).

### 3.4 Đầu vào khách → khai báo dự án (QĐ 19)
Khách đưa: vài chục → vài trăm ảnh không nhãn + mô tả công ty / ngành / dữ liệu + câu yêu cầu ("hãy tìm defect loại cáp điện …").
1. Lưu nguyên văn vào `configs/projects/<project>.project.yaml` mục `khach:` (`mo_ta`, `yeu_cau`, nguồn, ngày) — **hồ sơ, không phải cấu hình chạy**.
2. Người (Andy + Claude) chọn **bộ lớp** (AutoLine: ALN-HYDRO-7) + **mẫu prompt** đã khoá phù hợp; ghi lý do.
3. Chữ của khách **không** vào prompt gửi model, **không** đổi taxonomy. Lý do: chữ tự do có thể mang nhãn / tên tệp (R16), đổi câu chữ ngoài kiểm soát phiên bản, và khó chấm lại. Lớp khách muốn mà không có trong taxonomy → ghi `ngoai_taxonomy`, báo Andy (có thể là lớp mới — EXP-009, bước 8).

### 3.5 Anchor cho model (sổ `anchors.json` theo `leak_guard.write_anchors`, `anchor_set_version`)
- **Mặc định: không dùng anchor** ở lượt zero-shot đầu (QĐ 29 — mốc là model chưa thấy dữ liệu dự án). Anchor là **biến thể** đo bằng EXP (có / không anchor, cùng thước) — chỉ bật khi EXP thắng (§11b (3)).
- Khi dùng: nguồn **Hydro**, chọn bằng seed, **1–3 ảnh / lớp**, mỗi anchor đủ trường `anchor_id · source_image_id · transformation · sha256 · audience: model` (ANCHOR_KEYS) + `permitted_use: model_anchor` (quyền: QĐ 8 duyệt dùng Hydro cho train / đánh giá).
- **Không rò (QĐ 27 (4), FID-007 §3.5, FID-013 LG-6):** chấm Hydro fold k → anchor chỉ từ phía train của fold k (5 bộ anchor, mỗi fold một bộ); chấm gold LineVue → không từ `new_inspection_09` / `_14` hay dẫn xuất; không từ ảnh cách ly; ô bảng mẫu REF-011 (`audience: human`) **không** dùng làm anchor. `check_anchors` chặn — tra video + fold từ inventory + tệp chia, không tin trường anchor tự ghi.

### 3.6 Ba chỗ vướng ở `leak_guard` (ALN-056, đọc code V0 2026-10-31)
1. `check_anchors` đọc tệp chia dạng `{"videos", "image_fold"}` — **chưa khớp** tệp khoá thật `projects/autoline/split/` của FID-001 → thêm bộ đọc tệp khoá thật (qua `fold_view` nếu FID-001 v1.3 được duyệt), test trên tệp khoá Hydro thật.
2. `build_request` chỉ nhận **một** ảnh (`pixels`) → thêm chỗ cho anchor: danh sách `(anchor_id mờ, pixels)`, cùng luật bất biến (2 request chỉ khác pixel + mã mờ).
3. Request + `RUN_INFO` chưa có `class_card_version`, `prompt_version`, `anchor_set_version` → thêm (cạnh `taxonomy` đã ghi từ T12b FID-007).

### 3.7 Đầu ra
`declare.load_project()` → `{taxonomy (FID-007), class_cards, prompt_template, anchor_set | None, versions}`; mọi bước 6–10 lấy khai báo qua hàm này.

## 4. Tiêu chí đạt (chốt trước khi code)
| # | Tiêu chí | Cách đo | Mức |
|---|---|---|---|
| T1 | Class card đủ 7 lớp, mọi lớp / mức trùng manifest FID-007; định nghĩa EN trùng nguyên văn `dinh_nghia_s1` | test (so manifest qua `classes.load`) | P0 |
| T2 | Card có lớp / mức lạ, hoặc thiếu lớp → lỗi | canary | P0 |
| T3 | Prompt gửi đi = chuỗi khoá (snapshot), sha khớp, không có `#`, không có câu cấm, có câu "Only consider the cable itself…" | test snapshot (BH-P5) | P0 |
| T4 | Request qua `build_request` + `check_request` + `check_text`: không tên tệp / thư mục / nhãn (R16, R17) | test + canary | P0 |
| T5 | Chữ khách không vào prompt; lớp khách ngoài taxonomy → `ngoai_taxonomy`, không đổi taxonomy | canary | P0 |
| T6 | Anchor: thiếu trường · từ video gold · từ fold đang chấm · `audience: human` · không `permitted_use: model_anchor` → chặn | canary (`check_anchors` + bộ đọc tệp khoá thật) | P0 |
| T7 | 3 version (`class_card_version`, `prompt_version`, `anchor_set_version`) có trong request + `RUN_INFO` | test | P0 |
| T8 | Bộ đọc tệp chia khoá thật chạy trên `projects/autoline/split/` (V0) | test trên tệp thật | P0 |
| T9 | Andy đọc 7 class card bản người và xác nhận đúng ý chuyên gia (không thêm chữ ngoài nguồn) | Andy xác nhận | P0 |
**FID DONE** khi T1–T9 đạt. Không đo chất lượng VLM ở FID này (EXP-014, EXP-004).

## 5. Test / phép đo
`tests/test_declare.py` (test đỏ trước) — canary: (1) card thêm lớp `mold` · (2) card `broken strand` + `superficial` · (3) sửa 1 chữ định nghĩa EN · (4) prompt thêm "may need repair" · (5) prompt bỏ câu "Only consider the cable itself" · (6) ghi chú `#` lọt vào prompt · (7) chữ khách chứa `val_anomaly_x.jpg` vào prompt · (8) anchor từ `new_inspection_09` · (9) anchor cùng fold đang chấm · (10) anchor `audience: human` · (11) anchor thiếu `permitted_use` · (12) request thiếu `prompt_version`. Phá thử từng luật (như FID-007): mỗi luật tắt → ≥ 1 test đỏ. Kết quả ghi ALN-055 / ALN-056.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Duyệt hướng: card + prompt + anchor như §3; mặc định zero-shot không anchor, anchor là biến thể đo bằng EXP?** **Khuyến nghị: duyệt.**
2. **VLM có gọi tên lớp (dùng card bản model, chọn trong 7 lớp) hay chỉ tìm vùng `defect`, người chọn lớp trong CVAT?** **Khuyến nghị: chỉ tìm vùng ở bản đầu** (luật LVL số 2, SRS-S1-005); gọi tên bằng VLM là biến thể đo trong EXP, không mặc định.
3. **Chữ khách (QĐ 19) chỉ lưu hồ sơ, không vào prompt gửi model?** **Khuyến nghị: có.**
4. **Anchor lấy từ Hydro, theo fold, 1–3 ảnh / lớp, quyền theo QĐ 8?** **Khuyến nghị: có.** LineVue chưa có nhãn hợp lệ (QĐ 10) nên chưa làm anchor từ LineVue.
5. **Tiếng Anh cho bản model của card + prompt, tiếng Việt + Anh cho bản người?** **Khuyến nghị: có** (QĐ 21 tiếng Anh cho tài liệu ra ngoài vẫn chờ — ALN-110).
Rủi ro: câu chữ prompt ảnh hưởng mạnh số đo (LVL R2) → mọi đổi câu = phiên bản + EXP · anchor có thể làm VLM "chép" ảnh mẫu → chỉ dùng khi EXP thắng · card chỉ ghép nguồn có sẵn nên có thể thiếu dấu hiệu nhận biết trên ảnh LineVue → bổ sung sau pilot ALN-044 (T11 FID-007), phiên bản mới.
Bài học áp dụng: `ALN-REF-008 BH-P5` (snapshot prompt) · `BH-X5` (GPT trần ~2 box / ảnh, không làm nguồn chính) · `BH-TOP5` (không nói "prompt đã có câu" khi chưa kiểm) · §11b (2) luật giữ 1, 2, 4.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 · tư vấn | 2026-10-31 | Andy: chủ đề phức tạp, kết quả GPT Astra / Sol cũ thấp → gửi tư vấn [ALN-CONS-023](../records/consultations/ALN-CONS-023_20261031_CONSULTATION_REQUEST_KHAI_BAO_LOP_ZEROSHOT.md) (Phương án 1 = FID này · Phương án 2 tự do). **Chưa duyệt FID-014 tới khi có tổng hợp tư vấn** |
| v0.1 | 2026-10-31 | Bản đầu (Andy "làm theo trình tự của kế hoạch làm cho xong 2. Define class" = Q6 cho viết; hàng đợi #272): class card từ nguồn có sẵn · prompt tìm vùng trung tính khoá sha · đầu vào khách chỉ lưu hồ sơ · anchor là biến thể theo fold · 3 chỗ vướng ALN-056 · T1–T9 · 5 câu hỏi. Chờ Andy duyệt |
