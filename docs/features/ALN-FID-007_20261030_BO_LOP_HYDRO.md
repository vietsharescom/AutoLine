# ALN-FID-007 — Bộ lớp AutoLine: 7 lớp chuyên gia Hydro + mức S1 + luật vẽ + hợp đồng cấu hình (chốt TRƯỚC khi Andy vẽ bộ kiểm LineVue)
ID: ALN-FID-007 | Version: v0.4 | Status: DRAFT | Date: 2026-10-30
Truy vết: SRS-DATA-001, SRS-DATA-002, SRS-DATA-003, SRS-CS-001
Owner: Andy Phan | Author: Claude | Làm ở: `configs/projects/autoline.project.yaml` (mục `taxonomy`) · `configs/taxonomy/hydro7_manifest.yaml` · `src/autoline/classes.py` · `tests/test_classes.py`
Dự án: AutoLine (project_id: autoline) · Backlog: **ALN-041** (Story, ưu tiên 2 — QĐ 24) · việc theo sau: **ALN-044** pilot luật vẽ (trước ALN-031) · **ALN-043** code

## 1. Mục tiêu (1–2 câu)
Chốt **một bộ lớp duy nhất, có phiên bản, máy kiểm được** cho mọi bước (vẽ CVAT, train, chấm): đúng 7 lớp gốc chuyên gia Hydro-Québec, mức theo bảng S1, luật vẽ áp dụng được trên ảnh LineVue — và **chứng minh Andy áp dụng nhất quán được** trước khi vẽ bộ kiểm (ALN-031), để không phải vẽ lại (bài học CA-067 LVL: 132 vết sót, 4 giờ vẽ lại).

## 2. Phạm vi — làm / không làm
**Ba lớp chính sách tách riêng** (phản biện GPT): **(1) taxonomy** = 7 lớp + mức (FID này §3.1) · **(2) luật vẽ** = vẽ gì, box thế nào, gán mức ra sao trên ảnh LineVue (FID này §3.2) · **(3) luật chấm** = box nào là TP / FP / FN (**FID-000**, không định nghĩa lại ở đây). Ba lớp phải tương thích nhưng không gộp làm một.
- **Làm:** taxonomy + manifest khoá (§3.1) · luật vẽ nhóm A / B / C / D (§3.2) · cấu hình nhãn CVAT + kiểm sau export (§3.3) · hợp đồng cấu hình có phiên bản + module + test (§3.4) · bảng ảnh mẫu (§3.5) · bài kiểm 20 box Hydro (§3.6) · pilot luật vẽ trên LineVue (§3.7).
- **Không làm:** lớp ngoài 7 lớp (không `other`, `overheating`, mold, shadow, discolouration — QĐ 18) · luật "quá nhẹ" riêng (QĐ 9) · **trạng thái nhãn (không chắc / bất định), mã vết xuyên khung, chọn ảnh bộ kiểm, tập "sạch đã xác nhận"** → **FID-002 / ALN-030** · luật chấm → FID-000 · chuẩn hoá cỡ sợi → FID-003.

## 3. Cách làm
### 3.1 Taxonomy (nguồn: `categories` `cable_1/2/3.json` — V0 2026-10-30, giống nhau cả 3 tệp · định nghĩa mức: bảng S1 nguyên văn ALN-REF-007 §3.1, V1)
| `class_id` | `hydro_class_id` | `name` (nhãn gốc, chữ thường, giữ dấu cách) | Mức hợp lệ (S1) | Định nghĩa mức (S1, dịch sát) |
|---|---|---|---|---|
| 1 | 1 | `broken strand` | partial · complete · extracted | sợi bị biến dạng nhưng còn nối · sợi đứt hẳn nhưng còn nằm chỗ cũ · sợi đứt, một phần thò ra ngoài cáp |
| 2 | 2 | `welded strand` | superficial · partial · deep | còn nhận ra từng sợi · các sợi dính vào nhau · một sợi bị đứt rời do nóng chảy |
| 3 | 3 | `bent strand` | light · important | cong lệch < bề rộng 1 sợi · > bề rộng 1 sợi |
| 4 | 4 | `long scratch` | light · important | bề rộng vết xước < 1/3 bề rộng sợi · > 1/3 |
| 5 | 5 | `crushed` | light · important | phần bị dập < bề rộng 1 sợi · > 1 sợi |
| 6 | 6 | `spaced strand` | light · important | hở nhẹ, chưa thấy lớp sợi bên dưới · thấy lớp sợi bên dưới |
| 7 | 7 | `deposit` | light · important | chất bám < bề rộng 1 sợi · > 1 sợi |
- **Quyết định ID:** `class_id` AutoLine **dùng chung số với** `hydro_class_id` (1–7) — quyết định có chủ đích, ghi rõ, không ngầm đồng nhất. **ID nội bộ CVAT không phải ID chuẩn**: ánh xạ theo `name` mỗi lần tạo project / export; code train / chấm không bao giờ dùng ID CVAT.
- Mức là **thuộc tính theo lớp**: cùng chữ "partial" ở broken và welded là hai giá trị khác nhau; mức của lớp này **không hợp lệ** ở lớp khác (vd `broken strand` + `superficial` → lỗi).
- **Train + chấm theo lớp**, không tách mức (SRS-DATA-003). Bộ chuyển dữ liệu **bỏ `muc` khỏi target có chủ đích** (có test), giữ `muc` trong nhãn + metadata để báo cáo và phân tầng khi chia (đề nghị a, ALN-026).
- **Số liệu nguồn (provenance, KHÔNG đưa vào cấu hình chạy):** V0 2026-10-30 trên 3.864 **box** Hydro (box, không phải vết độc lập — 193 nhóm): broken 119 / 102 / 359 · welded 80 / 93 / 115 · bent 147 / 16 · long scratch 394 / 121 · crushed 316 / 83 · spaced 943 / 366 · deposit 402 / 208 (theo thứ tự mức ở bảng). Bộ mức trong JSON **trùng khít** S1 (16 cặp); **3.864 / 3.864 box có mức**.

### 3.2 Luật vẽ trên ảnh LineVue — trả lời lần lượt 3 câu: thuộc taxonomy không? box nào? mức nào?
**Nhóm A — Phạm vi**
| # | Luật | Căn cứ |
|---|---|---|
| A1 | Vẽ **mọi vết thuộc 7 lớp**, kể cả mức `light`; không bỏ vì "quá nhẹ" | QĐ 9; S1 |
| A2 | Hiện tượng **ngoài 7 lớp** (mold, shadow, discolouration, corrosion, nứt…) **không vẽ thành box, không làm mẫu dương** — có thể là hiện tượng thật, chỉ là **ngoài phạm vi taxonomy**. Ảnh chỉ có loại đó **không có lỗi thuộc 7 lớp** (QĐ 18); **không tự động là "ảnh sạch"** — ảnh nào vào tập sạch / âm do **FID-002** quyết (CT-019). Khi chấm, box model đặt lên đó tính theo luật chấm FID-000 | QĐ 18; Copilot ý 1; GPT P0-2 |
| A3 | Không tự tạo `other`, `unknown`, mức mới hay giá trị ngoài bảng §3.1 | SRS-DATA-001 |

**Nhóm B — Box**
| # | Luật | Căn cứ |
|---|---|---|
| B1 | **Một box = một lớp**; không gán hai lớp cho một box | SRS-DATA-001 |
| B2 | Vết mang 2 lớp, **vùng biểu hiện phân biệt được** (vd Hydro 005_00: spaced trái + welded phải) → **2 box**, mỗi box bao phần của lớp đó; **được chồng một phần**, không ép gộp, không cắt cho khỏi chồng | ALN-REF-007 §3.3 |
| B3 | Hai lớp **cùng một vùng không tách được** → **không vẽ 2 box gần trùng nhau**; dùng cơ chế bất định của FID-002 (D1). Căn cứ V0: chuyên gia Hydro có **342 cặp box khác lớp cùng mã vết chồng nhau** nhưng **0 cặp IoU ≥ 0,5** (330 cặp < 0,3 · 12 cặp 0,3–0,5) → chuyên gia chồng một phần, không bao giờ vẽ trùng | đo V0 2026-10-30; GPT P0-3 vs Copilot ý 3 — dữ liệu phân xử |
| B4 | **Cùng lớp, cùng vết, trên một ảnh = 1 box** bao trọn; chỉ tách khi phần lỗi **rời nhau rõ** (khoảng hở thấy được). Lý do: luật chấm ghép 1–1, không tự gộp box (FID-000 v0.4). Nhãn Hydro gốc giữ nguyên (V0: 85 box cùng lớp bị tách — EXP-010 S2) | FID-000; EXP-010 S2 |
| B5 | Box **chỉ bao vùng lỗi quan sát và xác định được trên ảnh hiện tại**, sát mép; được gồm dải chuyển tiếp mỏng khi không tách được ranh giới; **không nội suy** phần bị che, **không kéo** sang vùng không thấy, **không dùng khung khác** để mở rộng box khung này; không bao cả đoạn cáp | GPT P0-4; cách vẽ Hydro |

**Nhóm C — Mức**
| # | Luật | Căn cứ |
|---|---|---|
| C1 | Mức là **thuộc tính của box trên từng ảnh (frame-level)**, gán theo hình trên chính ảnh đó; **không suy từ khung kề hay lượt khác**, không suy mức của cả vết. V0: 53 / 193 nhóm Hydro có ≥ 2 mức (vd C1:001_00 welded: A02 partial, A03 superficial — ALN-REF-010) | S1 "Depending on the point of view"; Copilot ý 2; GPT 4.2 |
| C2 | **Mức của nhóm** (khi cần phân tầng) = **tập mức gặp trong nhóm** + cờ "có mức nặng" (complete / deep / extracted / important); không dùng một mức đại diện | ALN-REF-010 |
| C3 | Thước đo = **bề rộng 1 sợi trên chính ảnh đang vẽ** — không quy đổi px từ Hydro (Hydro sợi ~33 px — EXP-000 V0; LineVue ~72–78 px — số thử LVL, V1) | GPT P0-1 |
| C4 | Sợi tham chiếu = **sợi bình thường gần vùng lỗi nhất** thấy được; không đo trên đoạn sợi đang biến dạng nếu có đoạn bình thường kề bên | GPT P0-1 (đề xuất — pilot §3.7 xác nhận) |
| C5 | Không xác định được bề rộng tham chiếu, hoặc không phân biệt được hai mức → **không đoán mức**; dùng cơ chế bất định FID-002 (D1) | GPT P0-1 |
| C6 | Chữ S1 không đủ → đối chiếu **bảng mẫu đo từ nhãn chuyên gia** (ALN-REF-009, LVL-DEC-001 §3: chuyên gia chấm theo phán đoán) + bảng ảnh mẫu §3.5 | SRS-DATA-002 |

**Nhóm D — Bất định + lớp cần chú ý**
| # | Luật | Căn cứ |
|---|---|---|
| D1 | Không chắc lớp / mức / có lỗi → **không đoán**. **Trạng thái bất định do FID-002 định nghĩa** (áp cho box hay ảnh, có vào train / chấm không). FID này chỉ quy định: bất định **không phải** lớp Hydro, **không** thêm vào taxonomy; vẫn vẽ tiếp các vùng chắc chắn khác trong ảnh | GPT P0-5 |
| D2 | **Rà kỹ `welded strand`**: V0 17 nhóm, chỉ 2 đứng riêng, 15 đi kèm lớp khác (thường spaced / broken) → dễ gán nhầm thành spaced hoặc bỏ sót phần welded. Thấy sợi dính / dấu nóng chảy trong vùng spaced / broken → xem có box welded riêng không (B2) | EXP-010 S1 / S5; Copilot |

### 3.3 Cấu hình nhãn CVAT (org `AUTOLINE`, QĐ 13)
- 7 label đúng tên §3.1 (rectangle), **sinh bằng code** từ cấu hình, không gõ tay; không label nào khác. `aln_checklist` giữ là **tag ảnh**, không thành label.
- Thuộc tính `muc` gắn **từng shape**, kiểu select, **giá trị riêng theo lớp** (bảng §3.1); **không đặt giá trị mặc định** là mức đầu tiên (nếu CVAT bắt buộc có mặc định → đặt giá trị trống `__chua_chon__` và validator chặn).
- **Kiểm sau export (validator):** box thiếu `muc`, `muc` = `__chua_chon__`, hoặc `muc` không thuộc lớp → **không được chuyển trạng thái "vẽ xong"**; báo danh sách. Lý do: thuộc tính trong cấu hình chưa đảm bảo người vẽ không bỏ trống (GPT P0-8).
- **Round-trip một lần trên CVAT thật** (T8): sinh cấu hình → tạo project → vẽ thử 1 box mỗi lớp → export → đọc lại → so lớp + mức không mất / không đổi. Thuộc tính mã vết + trạng thái nhãn: FID-002 thêm.

### 3.4 Hợp đồng cấu hình có phiên bản (ALN-043, sau khi FID này APPROVED)
- `configs/taxonomy/hydro7_manifest.yaml` = **manifest khoá trong repo**: 7 lớp (`class_id`, `hydro_class_id`, `name`, mức) + nguồn (ALN-REF-007, `cable_1/2/3.json`), ngày trích, **sha256 của khối `categories`** gốc. Đổi manifest = đổi phiên bản + ghi lý do.
- `configs/projects/autoline.project.yaml` mục `taxonomy:` — `schema_version` · `taxonomy_id: ALN-HYDRO-7` · `taxonomy_version` · `source` · `classes` (định nghĩa mức dịch sát S1); **nguồn duy nhất** cho CVAT, train, chấm, báo cáo (K-2, QĐ 7).
- `src/autoline/classes.py`: (1) đọc + kiểm schema · (2) đúng 7 lớp · (3) không trùng ID / tên · (4) đúng tập mức từng lớp · (5) từ chối mức sai lớp · (6) sinh cấu hình CVAT · (7) cung cấp ánh xạ chuẩn cho train / chấm · (8) xuất `taxonomy_version` + hash để ghi vào `RUN_INFO.json` mọi lượt chạy (gắn với N7 `run_exp`, ALN-040).
- Không chép code bộ lớp LVL (v1.5 sai chuẩn — QĐ 10 / 12).

### 3.5 Bảng ảnh mẫu tham chiếu (**bắt buộc**, làm trước CVAT — T9)
- Mỗi cặp lớp × mức **3 ví dụ** (16 × 3 = 48) + **3 ví dụ welded đi kèm lớp khác** (D2) = 51 ô, chọn bằng seed cố định, **ưu tiên khác cáp / khác lượt / khác nhóm vết**; không lấy 2 khung gần trùng của cùng một nhóm.
- Mỗi ô 3 phần: **ảnh cắt** quanh box (đủ lớn để xem chi tiết) · **ảnh ngữ cảnh** (rộng hơn, thấy vị trí trên cáp) · **lớp phủ** box chuyên gia + vạch đánh dấu bề rộng 1 sợi tham chiếu (nếu xác định được). Ghi: lớp, mức, cáp, mã vết, lượt / khung, chỉ số box Hydro, nguồn + giấy phép.
- **Dùng cho ai (QĐ 27 (4), Andy Tin #221 — R40 ALN-RPT-007):** bảng này **chỉ cho người** đọc khi vẽ gold LineVue. Khi ảnh mẫu đưa vào **prompt / class card / anchor của VLM** (SRS-CS-001):
  1. chấm trên Hydro → anchor lấy **theo fold, chỉ từ phía train** (5 bộ class card, chọn bằng seed cố định);
  2. chấm trên gold LineVue → anchor không lấy từ video gold (`new_inspection_09` / `_14`) hay ảnh dẫn xuất của chúng;
  3. mỗi anchor ghi dòng dõi `anchor_id → source_image_id → source_video → transformation → hash`;
  4. **không** dành riêng tập dữ liệu nào cho anchor.
- Lưu `docs/records/references/ALN-REF-011/` + danh sách box (để T10 không trùng). Chỉ đọc `data/raw/cableinspect_ad/`. **Giấy phép:** CC BY-NC-SA 4.0 — dùng nội bộ làm tài liệu hướng dẫn vẽ nằm trong phạm vi đã duyệt (QĐ 3 giấy phép Kinectrics · QĐ 8 duyệt bản quyền); luôn ghi nguồn Hydro-Québec; không phát hành ra ngoài. Hạn chế: bent / important chỉ có 16 box V0 → đủ 3 ví dụ nhưng ít đa dạng.

### 3.6 Bài kiểm hiểu định nghĩa trên Hydro (T10 — đề xuất Copilot)
**20 box chuyên gia Hydro** chọn ngẫu nhiên (seed cố định), **phân tầng theo lớp** (~3 / lớp), không trùng 51 ô mẫu; hiện ảnh cắt có khung, giấu lớp / mức. Andy gán lớp + mức (~15–20 phút) → **% đồng ý lớp** (chính) · % đồng ý mức (tham khảo, vì mức đổi theo góc nhìn — C1). **Không phải cổng đạt / trượt**: lớp lệch ≥ 2 / 3 box → xem lại cùng ảnh mẫu, sửa câu chữ §3.1–3.2.

### 3.7 Pilot luật vẽ trên ảnh LineVue (T11 — đề xuất GPT; việc mới **ALN-044**, trước ALN-031)
- **Mục đích:** kiểm luật §3.2 **áp dụng được và nhất quán trên LineVue** (dây khác, nền khác, cỡ sợi khác) — không phải tạo nhãn train.
- **Chọn ảnh:** Claude chọn ~20–30 ảnh LineVue phủ đủ tình huống khó (lỗi rõ · lỗi nhẹ · nhiều lớp cùng vùng · ảnh khó / mờ · ảnh chỉ có hiện tượng ngoài 7 lớp · ảnh không lỗi), **chỉ từ video KHÔNG dùng làm gold** — **loại `new_inspection_09` + `new_inspection_14`** (ứng viên gold, FID-000 §3.1) để không nhìn trước bộ kiểm. Không có ví dụ cho một tình huống → ghi "chưa xác nhận tình huống đó".
- **Andy vẽ theo FID dự thảo**, ghi mọi chỗ vướng: không xác định lớp · không phân biệt mức · không tìm được sợi tham chiếu · hai lớp chồng · không rõ ranh giới box · hiện tượng ngoài taxonomy.
- **Rà:** không có chuyên gia thứ hai → Claude đối chiếu với bảng mẫu Hydro + luật, **phân loại bất đồng theo nguyên nhân** (taxonomy · định nghĩa mức · hình học box · ảnh thiếu thông tin · quy trình) → sửa FID + test trước khi khoá. Hạn chế ghi rõ: một người vẽ, chưa đo được đồng thuận giữa hai người.
- **Qua pilot khi:** không còn câu hỏi P0 chưa quyết · tình huống bất định có cách xử lý thống nhất (FID-002) · Andy áp dụng luật mà không phải tự nghĩ cách · test phản ánh quyết định · khoá `taxonomy_version`.

## 4. Tiêu chí đạt (chốt trước khi code)
| # | Tiêu chí | Cách đo | Mức |
|---|---|---|---|
| T1 | Đúng 7 lớp, tên + ID trùng manifest; manifest trùng `categories` cả 3 tệp gốc | **test hợp đồng luôn chạy** (so manifest khoá) + **kiểm nguồn** khi có `data/raw/` | P0 |
| T2 | Đúng 16 cặp lớp × mức, trùng S1 | test | P0 |
| T3 | Không lớp ngoài 7 (`other`, `overheating`…) | canary | P0 |
| T4 | Cấu hình CVAT sinh ra: đúng 7 label, `muc` theo từng lớp, không mặc định mức thật | test trên JSON sinh ra | P0 |
| T5 | Validator chặn box thiếu / sai mức | canary | P0 |
| T6 | Mức sai lớp bị từ chối (`broken strand` + `superficial`; `welded strand` + `light`) | canary | P0 |
| T7 | Ánh xạ ID rõ: `class_id` = `hydro_class_id`, duy nhất; CVAT ánh xạ theo tên | test | P0 |
| T8 | Round-trip CVAT thật không mất / đổi lớp + mức | chạy 1 lần, ghi kết quả vào ALN-043 | P0 |
| T9 | Bảng mẫu §3.5 đã sinh (51 ô, có ngữ cảnh + nguồn) và Andy đã xem | REF-011 + Andy xác nhận | P0 |
| T10 | Bài kiểm 20 box §3.6 đã làm, lớp lệch đã xem lại | bảng kết quả (chỉ báo, không ngưỡng) | P0 |
| T11 | Pilot LineVue §3.7 qua (ALN-044) | biên bản pilot + FID sửa theo | P0 |
| T12 | `taxonomy_version` + hash ghi trong `RUN_INFO` mọi lượt chạy; đổi taxonomy = đổi version | test (làm cùng ALN-040 / N7) | P1 |
**FID DONE** khi T1–T11 đạt; T12 làm cùng code nền (ALN-040), không chặn ALN-031.

## 5. Test / phép đo
`tests/test_classes.py` — test hợp đồng **luôn chạy** (không cần `data/raw/`) + kiểm nguồn (bỏ qua khi không có dữ liệu — laptop, AIMS §11c M6). Canary: (1) thêm lớp thứ 8 · (2) `deposit` → `Deposit` · (3) thiếu `extracted` · (4) `broken strand` thêm `superficial` · (5) `welded strand` nhận `light` · (6) trùng `class_id` · (7) trùng tên · (8) box không có `muc` → validator lỗi · (9) `muc` không hợp lệ → lỗi · (10) bộ chuyển dữ liệu đưa `muc` vào target → lỗi. Đường kiểm đủ: cấu hình → `classes.py` → cấu hình CVAT → export CVAT (round-trip T8) → bộ đọc dữ liệu → ánh xạ train / chấm. Kết quả ghi ở backlog ALN-041 / 043 / 044.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Bắt buộc chọn mức cho mọi box?** **Khuyến nghị: có** (chuẩn Hydro: 3.864 / 3.864 box có mức), **kèm validator** chặn mức thiếu / sai (§3.3) — không chỉ dựa vào giao diện CVAT.
2. **Vết 2 lớp vẽ 2 box?** **Khuyến nghị: có khi vùng phân biệt được (được chồng một phần); cùng một vùng không tách được → không vẽ 2 box trùng, dùng bất định FID-002** (khớp dữ liệu chuyên gia: 0 cặp IoU ≥ 0,5).
3. Bảng ảnh mẫu §3.5: **bắt buộc** (T9) — Andy chỉ cần xem + xác nhận.
4. **Làm bài kiểm 20 box Hydro (~15–20 phút) + pilot ~20–30 ảnh LineVue (~45–60 phút) trước khi vẽ bộ kiểm?** **Khuyến nghị: có** — tổng ~1 giờ, rẻ hơn vẽ lại (CA-067: 4 giờ); pilot không dùng video gold `ni_09` / `ni_14`.
5. Rủi ro còn lại: luật đo mức bằng bề rộng sợi trên LineVue **chưa được chứng minh** (C3–C5 là đề xuất, pilot xác nhận) · lớp hiếm trên LineVue (bent, welded) có thể gần như không có → "chưa đủ kết luận" theo QĐ 11, không gộp lớp · một người vẽ → chưa đo được đồng thuận giữa người vẽ.
Bài học áp dụng: `ALN-REF-008 BH-L*` (bộ lớp chốt trước khi vẽ — CA-067) · `BH-R8` (số trích ghi nguồn + ngày đếm) · `BH-M*` (tách luật vẽ khỏi luật chấm).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Bản đầu (ALN-041, QĐ 24 ưu tiên 2): 7 lớp + S1 + số box V0 · luật vẽ V1–V7 · CVAT · T1–T5 · 3 câu hỏi |
| v0.2 | 2026-10-30 | Phản biện Copilot (`Andy_Note/COPILOT.md`, Andy Tin #176): nhận 6 / 6 — V2 câu chữ · box khác lớp chồng · mức frame-level · welded rà kỹ · bảng mẫu bắt buộc · bài kiểm 20 box; Claude thêm "cùng lớp cùng vết = 1 box" |
| v0.3 | 2026-10-30 | Phản biện GPT (`Andy_Note/GPT.md`, Andy Tin #177 — GPT đọc v0.1): tách 3 lớp chính sách · luật vẽ chia nhóm A / B / C / D · đo mức trên ảnh LineVue (C3–C5) · ảnh ngoài 7 lớp ≠ ảnh sạch (A2) · box chồng: **dữ liệu V0 phân xử** Copilot vs GPT (B2 / B3: 342 cặp chồng, 0 cặp IoU ≥ 0,5) · box chỉ phần thấy, không nội suy (B5) · bất định = giao diện FID-002 (D1) · ID AutoLine / Hydro / CVAT (T7) · manifest khoá + test hợp đồng luôn chạy (T1) · validator + round-trip CVAT (T5 / T8) · bảng mẫu có ngữ cảnh + nguồn · pilot LineVue ALN-044 (không dùng video gold — Claude thêm) · T1–T12, 10 canary. Không nhận: giấy phép là điều kiện chặn (đã có QĐ 3 / 8) · số box V0 đưa vào cấu hình chạy (chỉ để provenance) |
| v0.4 | 2026-10-30 | §3.5 thêm luật **dùng cho ai** của bảng ảnh mẫu (QĐ 27 (4), Andy Tin #221 — R40 ALN-RPT-007 / CONS-012): chỉ cho người; khi vào prompt VLM thì anchor theo fold từ phía train, không từ video gold, có dòng dõi, không dành riêng tập dữ liệu |
