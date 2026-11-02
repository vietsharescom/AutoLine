# ALN-CONS-034 — Tổng hợp tư vấn CONS-033: bộ lớp linh động (4 nguồn) → bảng chốt B01–B18 APPROVED (QĐ 84)
ID: ALN-CONS-034 | Version: v1.1 | Status: APPROVED | Date: 2026-11-02
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-CONS-033](ALN-CONS-033_20261102_CONSULTATION_REQUEST_BO_LOP_LINH_DONG.md) (phiếu) · ALN-REF-013 v1.1 · ALN-FID-007 v1.6 · SRS-DATA-001 · QĐ 18 · source [lớp linh động](../source/20261102_andy_aln_lop_linh_dong_luon_co_other.md) · [không đoán mò](../source/20261102_andy_aln_khong_doan_mo_ban_giao_kinetrics.md)
Nguồn tư vấn: Claude · Copilot · GPT · Grok — nguyên văn `ALN-CONS-033/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy 2026-11-02 (hàng đợi #569): "viết vào báo cáo tổng hợp ngay". Sau khi Andy duyệt → QĐ mới (thay SRS-DATA-001, sửa QĐ 18) + CA (CONS-027 §1.3 đã dặn AI "đổi bộ lớp = ngoài phạm vi"). -->

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn | Cỡ / sha | Ghi chú |
|---|---|---|---|
| Claude | [claude_20261102_tu_van.md](ALN-CONS-033/claude_20261102_tu_van.md) | 12.354 B · `ac78e7fd` | Andy #567; **thiên lệch** — Claude soạn cả phiếu + hướng L1–L6 |
| Copilot | [copilot_20261102.md](ALN-CONS-033/copilot_20261102.md) | 6.074 B · `2d3a4043` | Andy dán `Andy_Note/COPILOT.md` (#568) |
| GPT | [gpt_20261102.md](ALN-CONS-033/gpt_20261102.md) | 22.367 B · `f787030e` | Andy dán `Andy_Note/GPT.md`; có dẫn nguồn web (Claude **chưa kiểm** các nguồn này) |
| Grok | [grok_20261102.md](ALN-CONS-033/grok_20261102.md) | 6.055 B · `a5c99459` | Andy dán `Andy_Note/GROK.md` (#570: "grok nhìn tích cực, cần phân tích sâu hơn"); bảng bị dính dòng khi dán |

## 2. Phân tích từng báo cáo
- **Claude:** đồng ý L1–L6; sửa L3 thành bảng ánh xạ nhiều-về-một, thêm cha–con ở L2; tách `other` / `uncertain` / `not_defect`; Q3 nêu ISO 6520-1 / 5817 / 8501-1 / 4628, API 571 (chỉ cấu trúc); ước 2–3 giờ; LineVue giữ `hydro7` + thí nghiệm gộp lớp.
- **Copilot:** duyệt sau khi sửa L2 (cho `deprecated` thay "chỉ thêm") và L5 (tách `other_defect` / `not_defect` / `unknown`); không làm ontology sâu, không đa nhãn; tạo `linevue_v1` = lớp Hydro + other ngay; ý hay: **subtype nội bộ trong `other`** để tách lại sau. Yếu: Q3 chung chung (chỉ tên tổ chức), không nói nhãn thiếu khi thêm lớp.
- **GPT:** đầy đủ nhất. Đồng ý hướng, sửa L1 (nhiều pack trong một ngành — theo **tài sản**), L2 (`deprecated / merged / split / superseded`), L3 (ghi lớp bật / lớp loại / lớp chưa hỗ trợ), L4 (nhãn bất biến + **projection** theo hồ sơ), L5 (**4 trạng thái** + `not_assessed`); thêm tầng **annotation schema** (lớp · thuộc tính · mức · hình học · bất định · quan hệ); cảnh báo không ép mọi thứ vào cây cha–con (cơ chế ≠ hình thái ≠ mức); Q3 dẫn CIGRE TB 708, ELECTRA 2023, PG&E job aid, API 570 / 574 / 571, NBIC Part 2, ASM / EPRI, ISO 6520-1; cho rằng **2–3 giờ là quá lạc quan** nếu gồm cả model / gold / metric / CVAT tương thích; LineVue chỉ tạo hồ sơ **exploratory**.
- **Grok (phân tích sâu, theo #570):** giọng **tích cực, ít phản biện** — đồng ý 4 / 6 mã, sửa L2 + L5. Đúng với nhóm: không train `other`, `non_defect` làm mẫu âm, giữ `hydro7` làm mốc, hồ sơ `linevue_ban_rong` chỉ để thử, cảnh báo % `other`, **cung cấp template domain pack + ví dụ Hydro** (ý mới, nên nhận). **Nhưng có 6 chỗ sai / mâu thuẫn:**
  1. **Q7 tự mâu thuẫn:** liệt kê "Để chuyên gia bên nhận làm phần domain pack của họ" dưới mục **"Không nên"** — ngược chính Grok (L6, R3: "cung cấp template domain pack") và ngược Andy #556 / #559. Nhiều khả năng lỗi trình bày (dòng "Nên" bị dính vào danh sách "Không nên"), nhưng đọc nguyên văn thì sai → **không nhận câu đó**.
  2. **L2 "cho phép đổi nghĩa có kiểm soát"** ngược 3 nguồn kia (`class_id` bất biến, đổi nghĩa = mã mới + `superseded`) **và ngược chính Grok Q7** ("không đổi nghĩa lớp Hydro gốc"). Đổi nghĩa trên cùng mã làm nhãn cũ, gold, số đo cũ âm thầm sai nghĩa → **không nhận**.
  3. **`other` bị dùng 2 nghĩa:** Q2 "other = lỗi chưa rõ loại", nhưng Q4 "lớp cũ bị bỏ → other (cờ legacy)" — lớp bị bỏ là lớp **đã biết**, phải là `out_of_scope`. Chính là bẫy "thùng rác" Grok tự cảnh báo ở rủi ro 2.
  4. **Thiếu nhãn thiếu khi thêm lớp** (`not_assessed`): Q4 nói "không vẽ lại" nhưng không nói ảnh cũ chưa được xét lớp mới → model coi là âm tính. (Copilot cũng thiếu; Claude + GPT có.)
  5. **Q3 sai dữ kiện đã cho:** "Hydro-Québec định nghĩa 7 lớp + mức (công bố công khai)" — REF-013 §5 (V0) ghi rõ **Hydro chỉ công bố định nghĩa MỨC, không công bố định nghĩa LỚP**. Danh sách chuẩn (API 571 / 579-1, ASME VIII / V, API 510 / 570 / 653, ISO 5817 / 6520-1, NACE) viết giọng "chắc chắn" kèm năm phiên bản nhưng **không dẫn được** — V3, chưa kiểm; trùng phần lớn với GPT / Claude → chỉ dùng làm danh sách hỏi chuyên gia.
  6. **Q6 thứ tự trái quy trình dự án:** code (1) → chạy pilot (2) → **rồi mới** cập nhật FID / SRS (3). AutoLine bắt buộc QĐ + FID APPROVED **trước** code (AIMS §8). Grok cũng không thấy phần thước chấm / detector số lớp động → đánh giá công sức thấp (GPT: "2–3 giờ quá lạc quan").
  - Ít dùng số pilot (chỉ nhắc crushed 25 / 33); không có chỉ số FP trên vùng `not_defect`.

## 3. So sánh — rà từng điểm (cột Grok ghi ở cột Kết)
| Điểm | Claude | Copilot | GPT | Kết |
|---|---|---|---|---|
| Giữ hướng L1–L6, không đập bỏ, Hydro thành bộ lớp có phiên bản | ✔ | ✔ | ✔ | **3 / 3** · Grok ✔ |
| `class_id` bất biến, không tái dùng | ✔ | ✔ | ✔ | 3 / 3 · Grok cho "đổi nghĩa có kiểm soát" — **không nhận** |
| Cho lớp `deprecated` (+ merged / split) thay "chỉ thêm" | — | ✔ | ✔ | nhận (2 / 3, Claude không phản đối) |
| Không train một lớp `other` gom tất cả | ✔ | ✔ | ✔ | 3 / 3 |
| Tách trạng thái ngoài lớp | 3 | 3 | 4 + `not_assessed` | nhận bản GPT (đủ nhất) |
| Nhãn gốc bất biến, nhãn hồ sơ tính lại (ánh xạ / projection) | ✔ | ✔ | ✔ | 3 / 3 |
| Thêm lớp → nhãn cũ "chưa xét", không coi là âm | ✔ | — | ✔ | nhận · Grok thiếu |
| Số đo gắn phiên bản; so chỉ trên phần lớp ánh xạ tương đương | ✔ | ✔ (gắn) | ✔ | nhận |
| Cha–con | có | không sâu | tuỳ chọn, không ép | **trường `cha` tuỳ chọn** |
| Hồ sơ = tập con / ánh xạ | ánh xạ | tập con | bật + loại + chưa hỗ trợ | **lớp bật + bảng ánh xạ; lớp loại → `out_of_scope`** |
| Hồ sơ LineVue bây giờ | chưa, chỉ thí nghiệm | `linevue_v1` ngay | exploratory | **`linevue_exploratory`**, ghi rõ thử |
| Pack theo ngành hay theo tài sản | ngành | ngành | tài sản, nhiều pack / ngành | nhận GPT |
| Công sức | 2–3 giờ | — | quá lạc quan nếu làm hết | **chia 2 đợt** (B12) |
| Không tự định nghĩa lớp mới / taxonomy lò hơi; không lấy "193" làm mục tiêu | ✔ | ✔ | ✔ | 3 / 3 |
| Prompt GPT cho phép "không chọn" (abstain) | ✔ (ngầm) | — | ✔ | nhận |
- **"193":** cả 3 nguồn: chưa có nguồn. Claude: REF-013 §4 ghi Hydro có **193 nhóm vết** (vết vật lý) — có thể là gốc con số. Chờ Andy xác nhận.
- **Nguồn ngành (Q3):** Claude và GPT cùng nêu ISO 6520-1 và API 571; GPT thêm CIGRE / NBIC / API 570 / 574 / PG&E / ASM–EPRI. Mọi nguồn = **V3, chưa kiểm**; chỉ dùng làm danh sách để chuyên gia bên nhận xác nhận, không chép thành lớp (3 / 3).

## 4.0 Khuyến nghị của Claude sau tổng hợp 4 nguồn (Andy #572)
**Một câu:** *đặt 7 lớp Hydro vào một khung bộ lớp linh động có phiên bản — không vứt bỏ, không thêm lớp nào lúc này — và làm phần tối thiểu đủ để thêm / bớt / đổi lớp bằng cấu hình, luôn có "other".*
**Bao nhiêu tầng (Andy #573–#574):** **3 tầng cấu hình** — (1) gói tài sản → (2) danh mục lớp → (3) hồ sơ — **+ 1 khuôn nhãn** (mỗi box ghi gì: lớp · mức · hình học · trạng thái · thuộc tính tuỳ chọn). "4 thành phần" của GPT = 3 tầng này + khuôn nhãn. "5 chiều" của GPT (bộ phận → cơ chế → hình thái → mức → xử lý) **không phải tầng** mà là 5 ô trong khuôn nhãn: hình thái = lớp, mức = đã có, 3 ô còn lại tuỳ chọn cho chuyên gia (B16).
**Làm ngay (đợt 1, trong bước 2 — ước ~1 phiên, V3; GPT ≤ 1 USD):**
1. Gói `cable/`: `catalog.yaml` = 7 lớp Hydro giữ nguyên `class_id` 1–7, mức S1, nguồn, `trang_thai: active`, `cha` để trống · `profiles/hydro7.yaml` = bật cả 7, giữ khoá sha Hydro · chú thích để làm **template** cho chuyên gia bên nhận.
2. Lõi: 5 trạng thái chung (`not_defect` · `uncertain` · `out_of_scope` · `other_defect` + `subtype` · `not_assessed`); nút **"other"** trên CVAT dẫn tới 3 trạng thái `uncertain` / `out_of_scope` / `other_defect`.
3. Nhãn lưu `class_id` + phiên bản danh mục; nhãn hồ sơ = phép chiếu, không ghi đè.
4. **Bằng chứng không vỡ trước khi đổi code:** bảng migration + test đọc lại y hệt mọi nhãn đã có (gold Hydro, T8, T11 vòng 1) qua `hydro7`; test thêm / bớt / gộp lớp; model không chạy với hồ sơ không tương thích.
5. CVAT + prompt sinh từ hồ sơ; GPT được trả `not_defect` / `uncertain` / `out_of_scope`.
6. Thử: chạy lại GPT M1 trên 90 box pilot với prompt mới → đo **selective accuracy** + **FP trên vùng `not_defect`** (so 7 / 8 hiện tại).
**Chưa làm:** thuộc tính quan sát (chỉ để trường trống) · lớp mới · hồ sơ theo loại dây (chỉ `linevue_exploratory` nếu cần thử) · detector / thước chấm số lớp động (đợt 2, khi tới Stage 2) · gói ngành khác.
**Thứ tự:** QĐ + CA + SRS / FID → migration + test (đỏ) → code → GPT lại → đóng T11 → bước 2 DONE.
**Vì sao là phương án tốt nhất:** đúng yêu cầu Andy (linh động, luôn có other) và đề bài James · 4 / 4 nguồn cùng hướng · không mất nhãn / gold / số đo · thay đổi nhỏ, có test chứng minh · đóng được bước 2 sớm · bàn giao có template, chuyên gia bên nhận tự thêm lớp.

## 4. Phương án tốt nhất — BẢNG CHỐT B01–B18 (APPROVED — QĐ 84, Andy #589)
| Mã | Nội dung sẽ thực hiện | Nguồn |
|---|---|---|
| B01 | **Bỏ khoá "đúng 7 lớp, không other"** (SRS-DATA-001, QĐ 18 phần lớp): bộ lớp linh động theo cấu hình. 7 lớp Hydro giữ nguyên làm **bộ lớp chuẩn đầu tiên** có phiên bản; gold Hydro, chia fold, nhãn đã vẽ không đổi. | Andy #557–#565 · 3 / 3 |
| B02 | **Gói tài sản (domain / asset pack)** = một thư mục cấu hình: danh mục lớp, mức, luật vẽ, mô tả cho VLM, ảnh mẫu, nguồn chuẩn. Gói đầu: `cable` (Hydro) — **đồng thời là template có chú thích** để chuyên gia bên nhận tự viết gói của họ. Một ngành có thể nhiều gói. Không cơ chế nạp động, không giao diện quản lý. | GPT L1 · Claude L1 · Grok rủi ro 3 |
| B03 | **Danh mục lớp:** mỗi lớp có `class_id` bất biến (không tái dùng), `ten`, `muc`, `nguon`, `trang_thai` (`active` / `deprecated` / `merged` / `split` / `superseded`), `cha` **tuỳ chọn**. Cơ chế hư hỏng (vd corrosion) để là **thuộc tính** do chuyên gia gán, không ép vào cây. | Copilot L2 · GPT L2, Q1 · Claude L2 |
| B04 | **Hồ sơ lớp (task profile):** danh sách lớp **bật** + bảng ánh xạ nhiều-về-một (gộp / đổi tên hiển thị) + phiên bản + sha. Lớp có trong danh mục nhưng không bật → `out_of_scope`. CVAT, prompt VLM, model, thước chấm chỉ dùng hồ sơ. | Claude L3 · GPT L3 |
| B05 | **5 trạng thái ngoài lớp, dùng chung mọi gói** (không phải lớp lỗi): `not_defect` (đã xác nhận không lỗi: chấm đen, bóng, phản xạ…) · `uncertain` · `out_of_scope` · `other_defect` (lỗi thật chưa có lớp; có `subtype` ghi chú tự do để tách sau) · `not_assessed` (chưa xét lớp mới). **Giao diện luôn có mục "other"** dẫn tới 3 trạng thái `uncertain` / `out_of_scope` / `other_defect` — đúng nguyên tắc Andy "bao giờ cũng có other". | GPT Q2 · Copilot R1 · Claude Q2 · Andy #558 |
| B06 | **Train:** `not_defect` = **mẫu âm** (đúng ý Andy #553 "có thể cho model học"); `uncertain` / `out_of_scope` / `other_defect` / `not_assessed` = **vùng bỏ qua**. Không train một lớp `other` gom tất cả. | 3 / 3 |
| B07 | **Chấm:** P / R theo lớp chỉ trên lớp bật; dự đoán trúng `not_defect` **tính FP** (đo "gán lỗi bừa"); `uncertain` báo độ phủ; `other_defect` / `out_of_scope` báo số lượng + **% theo lô** (canh "thùng rác", vượt ngưỡng → xem lại). | GPT Q2 · Claude Q2 |
| B08 | **Nhãn bất biến:** lưu `class_id` danh mục + phiên bản danh mục + nguồn; nhãn theo hồ sơ luôn **tính lại** (projection), không ghi đè. Bỏ lớp = ánh xạ, không xoá lịch sử. | 3 / 3 |
| B09 | **Thêm lớp:** ảnh cũ gắn `not_assessed` cho lớp mới (cờ `da_xet_lop` theo ảnh), train bỏ qua lớp mới trên ảnh đó. **Tách lớp** (một → nhiều) không suy được từ nhãn cũ → người xét lại hoặc `unresolved`. | GPT Q4 · Claude Q4 |
| B10 | **Model / gold / số đo:** model gắn phiên bản hồ sơ, không chạy với hồ sơ không tương thích; gold bất biến, chấm hồ sơ mới qua ánh xạ; số đo ghi phiên bản danh mục + hồ sơ + thước; so 2 phiên bản **chỉ trên phần lớp ánh xạ tương đương**, nêu rõ phần bị loại; không gọi là "cải thiện" khi chỉ bớt lớp. | GPT Q4 · Claude Q4 · Copilot |
| B11 | **Prompt GPT:** chỉ đưa lớp bật + cho phép trả `uncertain` / `out_of_scope` / `not_defect` (không ép chọn). Đo lại trên pilot 25 ảnh (82 box + 8 vùng đã có): tỉ lệ gán lỗi bừa trên vùng `not_defect`. | GPT Q6 · pilot V0 |
| B12 | **Chia 2 đợt.** Đợt 1 (bây giờ, bước 2): schema danh mục / hồ sơ / ánh xạ + validator + đọc nhãn cũ + sinh CVAT / prompt theo hồ sơ + test (thêm / bớt / gộp lớp, hồ sơ không tương thích, gold cách ly, nhãn bất biến). Đợt 2 (khi tới bước train / chấm, Stage 2): detector + evaluator số lớp động, `score.py` theo hồ sơ. Không hứa 2–3 giờ cho cả hai đợt. | GPT Q6 · Claude Q6 |
| B13 | **LineVue:** `hydro7` = hồ sơ chuẩn; được tạo `linevue_exploratory` (lớp người vẽ đã thấy + trạng thái ngoài lớp) **chỉ để thử** giao diện / prompt, kết quả ghi "exploratory", không tuyên bố là bộ lớp khách. Không bỏ 7 lớp Hydro khỏi danh mục vì pilot 25 ảnh. Hồ sơ theo loại dây: chưa. | GPT Q5 · Copilot Q5 · Claude Q5 |
| B15 | **Thuộc tính quan sát = tuỳ chọn theo gói** (vd hình dạng, liền / đứt, biến dạng); gói `cable` hiện để trống; **không dùng thuộc tính để gọi tên lớp** (G5 thua 0,25 vs 0,58, V0). | GPT Q1 · [phân tích GPT](ALN-CONS-033/claude_phan_tich_gpt_20261102.md) §3.3 |
| B16 | **Lớp ảnh = hình thái nhìn thấy**; mức = nặng cỡ nào (đã có); bộ phận · cơ chế hư hỏng · xử lý là trường tuỳ chọn do chuyên gia gán, model không đoán. | GPT Q1, Q3 |
| B17 | **Tài liệu bàn giao ghi giới hạn:** không có taxonomy ảnh chung giữa các ngành · 25 ảnh pilot không phải gold / phân phối · thêm lớp vào YAML ≠ hỗ trợ ngành mới (cần adapter, luật vẽ, bộ đánh giá) · bớt lớp làm F1 tăng không phải tiến bộ. | GPT Q3, Q4, Q7 |
| B18 | **Thước đo phân tầng như lớp:** *lõi* (công thức ghép, P / R / F1, KTC, FP trên `not_defect`, giờ người, luật khoá trước khi chấm) dùng chung · *gói* (đơn vị lấy mẫu chống rò, box hay mask, ngưỡng IoU, ngưỡng cổng) · *hồ sơ* (lớp chấm, phiên bản). Trong `cable/` **một bộ tham số chung** cho Hydro + LineVue; khác cỡ vết cân bằng **chuẩn hoá ảnh** (bước 3), không đổi thước; báo thêm theo loại dây. Tách lấy mẫu "đoạn video sạch" Hydro khỏi `score.py` sang gói `cable` ở đợt 2. | Andy #582–#584 · GPT L6, Q6 · Claude |
| B14 | **Không làm bây giờ:** tự định nghĩa lớp mới (chấm đen, mốc, gỉ, cháy, bong tróc) · taxonomy lò hơi / áp lực · bộ chuyển ngành khác · ontology engine / graph DB / giao diện quản lý · lấy "193" làm số lớp mục tiêu · tuyên bố hỗ trợ ngành mới chỉ vì thêm được lớp vào YAML. Danh sách chuẩn ngành (§3) chuyển chuyên gia bên nhận xác nhận. | 3 / 3 · Andy #556 |

## 4.1 Cách hiểu kỹ thuật khoá trước khi code (v1.1 — GPT rà v1.0, Andy #590 "cơ bản là đồng thuận nhưng phải hiệu chỉnh")
GPT rà v1.0 ([nguyên văn](ALN-CONS-034/gpt_20261102_ra_soat_v10.md), sha `b451b6ce`): **đồng ý giữ nguyên B01–B18, không mở lại tranh luận**; cần khoá 3 cách hiểu + chuyển B01–B18 thành checklist nghiệm thu đợt 1. Không đổi quyết định nào — chỉ làm rõ:
| Mã | Cách hiểu khoá |
|---|---|
| B06 | `not_defect` **không có `class_id`, không phải lớp thứ 8 của detector**. Lưu như bản ghi nhãn có `trang_thai: not_defect`; khi train chuyển thành **nền / mẫu âm** theo cơ chế trainer hỗ trợ (vd vùng không box, hoặc cắt mẫu âm) — **không** tạo box mang nhãn `not_defect` cho detector. `to_target` loại nó như mọi trạng thái ngoài lớp. |
| B09 | `not_assessed` ghi **theo cặp (ảnh, lớp mới)** là mặc định: ảnh chưa được xét toàn bộ cho lớp X → cả ảnh là `not_assessed` cho X. Chỉ hạ xuống **cấp vùng** khi người duyệt đánh dấu rõ vùng nào đã xét. **Vùng / ảnh chưa xét không bao giờ thành mẫu âm cho lớp mới.** |
| B18 | Một bộ tham số chung Hydro + LineVue (IoU 0,5) là **cấu hình ban đầu**, không phải kết luận. Không tuyên bố IoU 0,5 hợp với mọi cỡ vết; làm Q9 (§6.6) ở bước 3 / 8 trước khi kết luận số LineVue. |
| B11 | Chạy lại GPT trên pilot = **kiểm tra vận hành / prompt**, không phải đánh giá gold hay chứng minh độ chính xác trên LineVue. |

## 4.2 Checklist nghiệm thu đợt 1 (B12) — mỗi dòng = test máy, viết TRƯỚC code
| # | Kiểm | Chứng minh |
|---|---|---|
| N1 | Hồ sơ `hydro7` nạp ra **đúng** 7 `class_id` / tên / mức / `categories_sha256` / `levels_sha256` như `hydro7_manifest.yaml` hiện tại | Hydro không đổi (B01) |
| N2 | Gold Hydro (`data.load_hydro`) đọc lại **y hệt**: 3.864 box, số box theo lớp, 193 nhóm, khoá chia fold | gold không bị sửa (B08, B10) |
| N3 | Nhãn đã vẽ đọc lại không mất: T8 + T11 vòng 1 (82 box lớp + 8 `bat_dinh`); mã D1b ánh xạ sang trạng thái: mã `nguoi_duyet` → `uncertain` · `ngoai_7_lop` → `other_defect` · `khong_phai_loi` → `not_defect` | nhãn bất biến (B08) |
| N4 | `class_id` bất biến: đổi tên / nghĩa lớp có sẵn hoặc tái dùng mã → lỗi; `deprecated` hợp lệ | B03 |
| N5 | Thêm lớp: lớp mới vào danh mục + hồ sơ → mọi ảnh cũ là `not_assessed` cho lớp đó; không vào mẫu âm | B09 |
| N6 | Bỏ lớp: hồ sơ không bật `broken strand` → nhãn broken **chiếu** thành `out_of_scope`, bản gốc không đổi | B04, B08 |
| N7 | Gộp lớp: hồ sơ thử ánh xạ crushed + long scratch → 1 nhãn hiển thị; chiếu ngược lại được mã gốc | B04 |
| N8 | `not_defect` không có `class_id`; `to_target` không sinh box cho nó; 5 trạng thái đều không vào target lớp | B05, B06 |
| N9 | Nhãn CVAT sinh từ hồ sơ: 7 lớp như T8 (đã ĐẠT) + mục "other" dẫn tới `uncertain` / `out_of_scope` / `other_defect` + `not_defect` | B05 |
| N10 | Prompt M1 sinh từ hồ sơ: chỉ lớp bật + được trả `uncertain` / `out_of_scope` / `not_defect`; khoá sha lại; `leak_guard` qua | B11 |
| N11 | Model / số đo gắn sha hồ sơ; chạy với hồ sơ không tương thích → từ chối | B10 |
| N12 | Chặn rò gold giữ nguyên (toàn bộ test `leak_guard` / `guard_wiring` xanh); toàn bộ test cũ xanh | B10 |

## 5. Không nhận
- Train `other` như lớp thứ 8 (phương án L5-b) — 3 / 3 bác.
- Ontology nhiều tầng bắt buộc cha–con — GPT, Copilot bác; chỉ giữ `cha` tuỳ chọn.
- Tạo `linevue_v1` chính thức ngay (Copilot) — thay bằng `linevue_exploratory` (B13).
- Chép nguồn ngành (CIGRE, API, NBIC…) thành lớp — chưa kiểm, không có chuyên gia.
- Grok L2 "đổi nghĩa lớp có kiểm soát" trên cùng mã — đổi nghĩa = mã mới + `superseded` (B03).
- Grok Q4 "lớp bị bỏ → other" — dùng `out_of_scope` (B04, B05).
- Grok Q7 "không nên để chuyên gia bên nhận làm domain pack" — ngược Andy #556 / #559 và chính Grok rủi ro 3.
- Grok Q6 thứ tự "code trước, FID / SRS sau" — trái AIMS §8.

## 6. Việc tiếp theo
1. **Andy duyệt B01–B18** (hoặc sửa dòng) → **QĐ mới** thay SRS-DATA-001 + sửa QĐ 18 phần lớp → SRS v3.5 · FID-007 v1.7 (hoặc FID mới "bộ lớp linh động") · REF-013 v1.2 · ghi **CA** (CONS-027 §1.3 dặn AI "đổi bộ lớp = ngoài phạm vi" → tư vấn không nêu sớm; lệch đề bài James "lớp mới của từng dự án khách").
2. Code đợt 1 (B12) + test.
3. Chạy lại GPT M1 trên pilot với prompt B11 (≤ 1 USD, trong trần 3 USD QĐ 83 — đã dùng 1,07).
4. Đóng T11 (biên bản T11a–d theo bộ lớp mới) → FID-007 DONE → đóng bước 2.
5. Xác nhận nguồn con số "193".
6. **Câu hỏi mở — KHÔNG gửi phiếu mới bây giờ** (Andy #587; không chặn bước 2, hỏi khi tới bước tương ứng): Q8 lệch lớp LineVue ↔ Hydro khi train (Stage 2) · Q9 vết LineVue nhỏ (cạnh ngắn box trung vị 27,8 px vs Hydro 56–130 px, V0) — IoU 0,5 / chuẩn hoá ảnh (bước 3, 8) · Q10 thước phân tầng lõi / gói / hồ sơ + tách lấy mẫu Hydro khỏi `score.py` (đợt 2) · Q11 lỗi loang (gỉ) đo bằng mask / diện tích (khi có gói ngành khác). Grok Q7 mơ hồ không cần hỏi lại — 3 / 4 nguồn + Andy #559 đã rõ.

## 7. BẢNG TRANH LUẬN — Andy ↔ Claude · GPT · Copilot · Grok (Andy #588: "tổng hợp hết ý kiến tranh luận phản biện … tôi đọc lại")
Ký hiệu: ✅ đồng ý / trả lời đủ · ⚠️ một phần / khác chi tiết · ❌ ngược / không trả lời · — không đề cập. Cột **Kết** = điều đưa vào bảng chốt.

### 7.1 Ý kiến / phản biện của Andy (nguyên ý, theo số hàng đợi)
| # | Andy nói / hỏi | Claude | GPT | Copilot | Grok | Kết |
|---|---|---|---|---|---|---|
| 527 | Đề xuất GPT → Andy sửa = nhãn bị neo, không chứng minh được GPT đúng bao nhiêu | ✅ đồng ý, đổi T11 sang vẽ mù trước | ✅ "44 / 82 không dùng đánh giá độ chính xác" | — | — | QĐ 83 (vẽ mù) |
| 538, 544–546 | LineVue dây khác Hydro, nhiều loại dây; vết xước / crushed nhẹ, ít broken / bent | ✅ ghi quan sát, xem ảnh ghép 16 video (V2) | ✅ "nhiều loại dây → phân phối khác"; chưa đủ để khoá hồ sơ | — | ⚠️ chỉ nhắc pilot nhỏ | quan sát → câu hỏi chuyên gia (B13, B17) |
| 547, 553 | Chấm đen Hydro không quan tâm → không vẽ; "không nên đưa vào nhưng có thể cho model học" | ✅ `not_defect` = mẫu âm | ✅ background / no_defect = mẫu âm | ✅ `not_defect` | ✅ `non_defect` mẫu âm | **4 / 4** → B05, B06 |
| 556 | Thiết kế để bàn giao; chuyên gia bên nhận cung cấp chi tiết, **không đoán mò** | ✅ bỏ bảng loại dây / hỏi LineVue | ✅ Q7 "không tự xây taxonomy lò hơi", "không tự tạo mold / corrosion" | ✅ Q7 | ⚠️ đồng ý không tự tạo lớp, nhưng Q7 ghi "không nên để chuyên gia bên nhận làm domain pack" | B14, B17 |
| 557–558 | "Chưa rõ thì cho vào other"; "nguyên tắc bao giờ cũng có other" | ⚠️ đồng ý có other, nhưng tách nghĩa | ✅ "other luôn có trên giao diện, là định tuyến, không phải lớp" | ✅ "other là trạng thái vận hành" | ✅ other = thùng chứa | **4 / 4 giữ "luôn có other"** + tách 3 nghĩa → B05 |
| 559 | Tương lai chuyên gia bên nhận thiết kế riêng / làm thêm | ✅ template gói `cable` | ✅ | ✅ | ❌ Q7 ngược (rủi ro 3 lại đồng ý) | B02 (template) |
| 560 | 7 lớp Hydro không đủ (có "193 loại"); phải linh động; thêm chấm đen, bỏ broken dễ dàng | ✅ 3 tầng | ✅ 4 thành phần | ✅ 3 tầng | ✅ L1–L4 | **4 / 4** → B01–B04 |
| 560 | "193 loại defect" | ⚠️ có thể là 193 **nhóm vết** Hydro (REF-013) | ⚠️ chưa có nguồn, không lấy làm mục tiêu | ⚠️ "193 chưa phải taxonomy vận hành" | ⚠️ không có nguồn | chờ Andy xác nhận nguồn (§6.5) |
| 562 | LineVue không thấy broken / bent → cô lập 1 loại cáp chỉ 4 lớp? | ✅ hồ sơ tầng 3 | ✅ được, nhưng exploratory; không thấy ≠ không có | ✅ `linevue_v1` | ✅ `linevue_ban_rong` chỉ để thử | `hydro7` chuẩn + `linevue_exploratory` thử (B13) |
| 563 | Tốn nhiều thời gian không? | ⚠️ ước 2–3 giờ | ❌ "2–3 giờ **quá lạc quan** nếu làm hết" | — | ⚠️ không ước | **chia 2 đợt** (B12) — Claude nhận GPT đúng |
| 564 | Mấy hôm tư vấn sao không đề cập? | ✅ nhận lỗi: CONS-027 §1.3 dặn AI "đổi bộ lớp = ngoài phạm vi" | — | — | — | ghi **CA** khi có QĐ |
| 565 | Có áp dụng được cho lò hơi, gỉ sét… hay phải đập bỏ? linh động nhất có thể | ✅ không đập bỏ; lõi / bộ chuyển | ✅ "hướng đúng: biến 7 lớp Hydro thành taxonomy / profile có phiên bản, không vứt bỏ" | ✅ | ✅ | **4 / 4** → B01, B02 |
| 573–574 | Bao nhiêu tầng — 4 hay 5? | 3 tầng + 1 khuôn nhãn | 4 thành phần + "5 chiều" (bộ phận → cơ chế → hình thái → mức → xử lý) | 3 tầng | 3 tầng (L1–L4) | cùng thiết kế; "5 chiều" = 5 ô trong khuôn nhãn (B16) |
| 575, 578 | Ngành khác nhau thế nào; lò hơi đặt đâu, thay Hydro hay thêm? | ✅ gói song song `boiler/`, không thay | ✅ nhiều pack theo tài sản | ⚠️ "domain pack" chung | ✅ domain pack mới + template | B02 |
| 576 | Nhiều tầng có ảnh hưởng khi chỉ có chuyên gia Hydro? | ✅ mỗi tầng 1 phần tử, 2 tệp YAML | ⚠️ "YAML + validator là đủ" | ⚠️ "ít code" | ⚠️ "dễ bàn giao" | khung tối thiểu (B12 đợt 1) |
| 579 | Class card có bị ảnh hưởng? | ✅ nội dung giữ, đổi vỏ + khoá lại | ⚠️ "12 thuộc tính giữ ở Cable pack; prompt sửa" | — | ⚠️ "sinh prompt" | đợt 1: chuyển card vào `cable/`, prompt theo hồ sơ |
| 580 | LineVue nằm Hydro hay tách tầng 3? | ✅ chung `cable/` + `hydro7`; tách tầng 3 khi cần | ✅ | ✅ | ✅ | B13 |
| 581 | LineVue lệch lớp (ít welded, không broken) thì sao? | ✅ giữ đủ 7 lớp (lớp hiếm nguy hiểm nhất); gộp Hydro bù; cân lớp khi train; chấm theo lớp, < 30 vết = "chưa đủ" | ⚠️ chỉ "không thấy ≠ không có" | ❌ | ❌ | câu hỏi mở Q8 (Stage 2) |
| 582 | Thước đo có đổi? cáp to nhỏ khác nhau | ✅ lõi giữ; vết LineVue nhỏ (27,8 px vs 56–130 px, V0) → IoU 0,5 khắt khe | ⚠️ "đơn vị hình học theo pack" | ❌ | ❌ | B18 + câu hỏi mở Q9 |
| 583 | Có cần chuẩn hoá thước từng loại? | ✅ không; một thước, chuẩn hoá **ảnh** | ⚠️ evaluator theo profile | ❌ | ❌ | B18 |
| 584 | Lò hơi có phải xây thước mới? thước có phân tầng? | ✅ thước 3 tầng; lò hơi chọn box / mask có sẵn | ✅ "metric engine chung ở lõi, evaluator / sampling theo pack" | ❌ | ⚠️ "lõi đo chung" | B18 + câu hỏi mở Q10, Q11 |
| 585–587 | GPT / Grok có trả lời đủ? cần phiếu mới? | ✅ đối chiếu; không cần phiếu mới bây giờ | — | — | — | câu hỏi mở §6.6, hỏi khi tới bước |

### 7.2 Tranh luận giữa các AI (chỗ không thống nhất và cách chốt)
| Điểm | Claude | GPT | Copilot | Grok | Chốt — lý do |
|---|---|---|---|---|---|
| Danh mục "chỉ thêm, không xoá" | chỉ thêm | ⚠️ thêm vòng đời `deprecated / merged / split / superseded` | ⚠️ `deprecated` | ❌ cho **đổi nghĩa** có kiểm soát | **GPT** — đổi nghĩa trên cùng mã làm nhãn cũ sai âm thầm (B03) |
| Hồ sơ = ? | ánh xạ nhiều-về-một | bật + loại + chưa hỗ trợ | tập con | tập con + other | **bật + ánh xạ; lớp không bật → `out_of_scope`** (B04) |
| Lớp bị bỏ đi đâu | `other` (bản đầu) | `out_of_scope` | migration → other | `other` + cờ legacy | **`out_of_scope`** — lớp đã biết, không phải "chưa rõ" (Claude tự sửa) |
| Số trạng thái ngoài lớp | 3 | 4 + `not_assessed` | 3 | 2 (other + non_defect) | **5** (B05) — đủ nhất |
| Thêm lớp: ảnh cũ | `da_xet_lop` | `not_assessed_for_new_class` | — | — | **`not_assessed`** (B09) — Copilot, Grok thiếu |
| Cha–con | có | tuỳ chọn, không ép | không sâu | không | **tuỳ chọn, để trống** (B03) |
| Thuộc tính quan sát | — | nên có (shape, continuity…) | — | không (G5 đã thua) | **tuỳ chọn, không gọi tên bằng thuộc tính** (B15) — bằng chứng G5 0,25 vs 0,58 |
| Hồ sơ LineVue | chưa, thí nghiệm | 3 exploratory theo loại dây | `linevue_v1` ngay | `linevue_ban_rong` để thử | **1 `linevue_exploratory`** (B13) — Andy #556 không đi chi tiết |
| Công sức | 2–3 giờ | quá lạc quan | — | — | **2 đợt** (B12) |
| Thứ tự làm | QĐ → test → code | schema → migration → code | — | code → pilot → FID / SRS | **QĐ + FID trước code** (AIMS §8) — Grok sai quy trình |
| Q3 nguồn ngành | ISO / API (cấu trúc) | CIGRE, NBIC, API, PG&E… (web, chưa kiểm) | tên tổ chức | API / ASME / ISO (giọng "chắc chắn", không dẫn) | **danh sách hỏi chuyên gia**, không chép thành lớp (B14) |
| Hydro công bố định nghĩa lớp? | không (chỉ mức) | — | — | ❌ "có" | **không** — REF-013 §5 V0 |

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-02 | Andy #590 "cơ bản là đồng thuận nhưng phải hiệu chỉnh" + GPT rà v1.0 (đồng ý B01–B18): §4.1 khoá cách hiểu B06 / B09 / B18 / B11 · §4.2 checklist nghiệm thu đợt 1 N1–N12. Không đổi quyết định |
| v1.0 | 2026-11-02 | **APPROVED — QĐ 84** (Andy #589 "Andy duyệt B01–B18 · commit") [Nguồn](../source/20261102_andy_aln_qd84_duyet_bo_lop_linh_dong.md) |
| v0.4 | 2026-11-02 | Andy #588: §7 bảng tranh luận Andy ↔ 4 AI (7.1 theo ý Andy #527–#587 · 7.2 tranh luận giữa các AI); thêm B18 thước phân tầng; §6.6 câu hỏi mở Q8–Q11 |
| v0.3 | 2026-11-02 | Andy #571–#572: thêm B15–B17 từ phân tích từng dòng GPT; §4.0 khuyến nghị Claude (phương án tốt nhất, đợt 1 tối thiểu) |
| v0.2 | 2026-11-02 | Andy #570: thêm Grok (phân tích sâu — 6 chỗ sai / mâu thuẫn); B02 thêm template domain pack; §5 thêm 4 dòng không nhận. Nội dung chính B01–B14 không đổi |
| v0.1 | 2026-11-02 | Tổng hợp 3 nguồn (Claude, Copilot, GPT) theo Andy #569 |
