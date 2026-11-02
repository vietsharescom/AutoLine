# ALN-FID-007 — Bộ lớp AutoLine: 7 lớp chuyên gia Hydro + mức S1 + luật vẽ + hợp đồng cấu hình (chốt TRƯỚC khi Andy vẽ bộ kiểm LineVue)
ID: ALN-FID-007 | Version: v2.0 | Status: DONE | Date: 2026-11-02
Truy vết: SRS-DATA-001, SRS-DATA-002, SRS-DATA-003, SRS-CS-001 | Bước pipeline: 2 · J01
Owner: Andy Phan | Author: Claude | Làm ở: `configs/projects/autoline.project.yaml` (mục `taxonomy`) · `configs/taxonomy/hydro7_manifest.yaml` · `src/autoline/classes.py` · `tests/test_classes.py`
Dự án: AutoLine (project_id: autoline) · Backlog: **ALN-041** (Story, ưu tiên 2 — QĐ 24) · việc theo sau: **ALN-044** pilot luật vẽ (trước ALN-031) · **ALN-043** code

## 1. Mục tiêu (1–2 câu)
Chốt **một bộ lớp duy nhất, có phiên bản, máy kiểm được** cho mọi bước (vẽ CVAT, train, chấm): đúng 7 lớp gốc chuyên gia Hydro-Québec, mức theo bảng S1, luật vẽ áp dụng được trên ảnh LineVue — và **chứng minh Andy áp dụng nhất quán được** trước khi vẽ bộ kiểm (ALN-031), để không phải vẽ lại (bài học CA-067 LVL: 132 vết sót, 4 giờ vẽ lại).

> **[QĐ 84 — 2026-11-02] Bộ lớp linh động** ([ALN-CONS-034](../records/consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) B01–B18, [nguồn](../records/source/20261102_andy_aln_qd84_duyet_bo_lop_linh_dong.md)): 7 lớp Hydro của FID này **giữ nguyên** = danh mục gói `cable` + hồ sơ `hydro7` (mã 1–7, mức, luật vẽ, sha Hydro không đổi). Bỏ khoá "đúng 7 lớp / cấm `other`": số lớp lấy từ hồ sơ; thêm 5 trạng thái ngoài lớp (`not_defect` mẫu âm · `uncertain` · `out_of_scope` · `other_defect` · `not_assessed` — bỏ qua khi train) + mục "other" trên CVAT. Code đợt 1 (B12) trong bước 2: `classes.py` + `declare.py` + migration / test; T11 đóng theo bộ lớp mới. Phần dưới đây (v1.6) vẫn hiệu lực cho nội dung 7 lớp.

## 2. Phạm vi — làm / không làm
**Ba lớp chính sách tách riêng** (phản biện GPT): **(1) taxonomy** = 7 lớp + mức (FID này §3.1) · **(2) luật vẽ** = vẽ gì, box thế nào, gán mức ra sao trên ảnh LineVue (FID này §3.2) · **(3) luật chấm** = box nào là TP / FP / FN (**FID-000**, không định nghĩa lại ở đây). Ba lớp phải tương thích nhưng không gộp làm một.
- **Làm:** taxonomy + manifest khoá (§3.1) · luật vẽ nhóm A / B / C / D (§3.2) · cấu hình nhãn CVAT + kiểm sau export (§3.3) · hợp đồng cấu hình có phiên bản + module + test (§3.4) · bảng ảnh mẫu (§3.5) · bài kiểm 20 box Hydro (§3.6) · pilot luật vẽ trên LineVue (§3.7).
- **Không làm:** lớp ngoài 7 lớp (không `other`, `overheating`, mold, shadow, discolouration — QĐ 18) · luật "quá nhẹ" riêng (QĐ 9) · **trạng thái nhãn (không chắc / bất định), mã vết xuyên khung, chọn ảnh bộ kiểm, tập "sạch đã xác nhận"** → **FID-002 / ALN-030** · luật chấm → FID-000 · chuẩn hoá cỡ sợi → FID-003.

## 3. Cách làm
**Phạm vi + phụ thuộc (v1.4, CONS-030 P0.1):** FID-007 = **hợp đồng taxonomy**: 7 lớp, ID, 16 cặp mức S1, luật vẽ, hợp đồng bất định D1 / D1b, manifest. **Chưa tuyên bố đã có đủ định nghĩa nhận diện lớp cho model.** Định nghĩa nhận diện bằng hình ảnh, thuộc tính, luật phân biệt lớp, hành vi bất định của engine = **FID-014 v1.1** (và bản sau); mỗi dòng mang nhãn nguồn `HYDRO_SOURCE` / `HYDRO_DATA` / `AUTOLINE_OPERATIONAL` / `HYPOTHESIS` / `UNRESOLVED` theo **ALN-REF-014** (QĐ 63); bằng chứng xây ở **ALN-126**. Mọi class card, prompt, anchor phải ghi `taxonomy_version` khớp manifest này; **không prompt / card nào được tự đổi taxonomy**.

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
- **Train + chấm theo lớp**, không tách mức (SRS-DATA-003). Bộ chuyển dữ liệu **bỏ `muc` khỏi target có chủ đích** (có test), giữ `muc` trong nhãn + metadata **chỉ để báo cáo / kiểm phân bố** — **không** vào mục tiêu hay bước `repair` của phép chia (QĐ 26 (5), FID-001 §3.3; V0: `hydro.py` không dùng `muc`). (v1.1 sửa câu "phân tầng khi chia" — CONS-022 P1.8.)
- **Số liệu nguồn (provenance, KHÔNG đưa vào cấu hình chạy):** V0 2026-10-30 trên 3.864 **box** Hydro (box, không phải vết độc lập — 193 nhóm): broken 119 / 102 / 359 · welded 80 / 93 / 115 · bent 147 / 16 · long scratch 394 / 121 · crushed 316 / 83 · spaced 943 / 366 · deposit 402 / 208 (theo thứ tự mức ở bảng). Bộ mức trong JSON **trùng khít** S1 (16 cặp); **3.864 / 3.864 box có mức**.

**(v1.5, QĐ 81 — T10) Phân biệt lớp khi vẽ / kiểm:** dùng **card 7 lớp [ALN-RPT-009](../records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) §5.1** (luật cặp H-01 bent ↔ spaced · H-03 v2 spaced ↔ welded · H-04 spaced ↔ broken = `AUTOLINE_OPERATIONAL`, qua bài kiểm mù T01 / T03; cặp chưa có luật → `uncertain`) + hình [ALN-REF-015](../records/references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md). Bảng §3.1 (7 lớp, 16 mức S1) và luật A–D dưới đây không đổi.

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
| B3 | Hai lớp **cùng một vùng không tách được** → **không vẽ 2 box gần trùng nhau**; dùng bất định (D1). **Luật tạm, xác nhận ở pilot**: pilot **đếm riêng số ca B3 gặp thật**; chưa gặp ca đủ rõ → ghi "chưa xác nhận", không coi là đã kiểm chứng. IoU **không** là ngưỡng quyết định B3. Tham khảo V0: 342 cặp box khác lớp cùng mã vết chồng nhau, 0 cặp IoU ≥ 0,5 (330 cặp < 0,3 · 12 cặp 0,3–0,5). IoU chỉ tả hình học, **không chứng minh** hai lớp không thể cùng một vùng; không có chuyên gia Hydro để xác nhận | đo V0 2026-10-30; GPT P0-3 vs Copilot ý 3 — dữ liệu phân xử |
| B4 | **Một box bao một vùng biểu hiện liên tục quan sát được trên ảnh hiện tại.** Cùng lớp, cùng vết không tự động là một box: tách khi hai vùng **rời nhau rõ trên chính ảnh này**, không suy khoảng hở từ khung khác, không dùng mã vết để gộp vùng rời. Luật vẽ; ghép box do FID-000. Lý do: luật chấm ghép 1–1, không tự gộp box (FID-000 v0.4). Nhãn Hydro gốc giữ nguyên (V0: 85 box cùng lớp bị tách — EXP-010 S2) | FID-000; EXP-010 S2 |
| B5 | Box **chỉ bao vùng lỗi quan sát và xác định được trên ảnh hiện tại**, sát mép; được gồm dải chuyển tiếp mỏng khi không tách được ranh giới; **không nội suy** phần bị che, **không kéo** sang vùng không thấy, **không dùng khung khác** để mở rộng box khung này; không bao cả đoạn cáp | GPT P0-4; cách vẽ Hydro |

**Nhóm C — Mức**
| # | Luật | Căn cứ |
|---|---|---|
| C1 | Mức là **thuộc tính của box trên từng ảnh (frame-level)**, gán theo hình trên chính ảnh đó; **không suy từ khung kề hay lượt khác**, không suy mức của cả vết. V0: 53 / 193 nhóm Hydro có ≥ 2 mức (vd C1:001_00 welded: A02 partial, A03 superficial — ALN-REF-010) | S1 "Depending on the point of view"; Copilot ý 2; GPT 4.2 |
| C2 | **Mức của nhóm** (khi cần phân tầng) = **tập mức gặp trong nhóm** + cờ "có mức nặng" (complete / deep / extracted / important); không dùng một mức đại diện | ALN-REF-010 |
| C3 | Thước đo = **bề rộng 1 sợi trên chính ảnh đang vẽ** — không quy đổi px từ Hydro (Hydro sợi ~33 px — EXP-000 V0; LineVue ~72–78 px — số thử LVL, V1) | GPT P0-1 |
| C4 | Sợi tham chiếu = **đoạn sợi bình thường gần vùng lỗi nhất, quan sát rõ**. Đo **vuông góc với trục sợi**, không đo theo chiều dài. Nhiều sợi khả dụng → ưu tiên cùng mặt phẳng, cùng vùng ảnh. Không lấy trung bình nhiều sợi. **Thao tác (v1.1):** (1) xác định vùng lỗi · (2) tìm đoạn sợi bình thường gần nhất quan sát rõ · (3) xác định trục sợi tại đoạn đó · (4) đo vuông góc trục · (5) khi mức phải so ngưỡng → **lưu vị trí đo** (2 điểm đầu đo trên ảnh) · (6) không có đoạn đo tin được → `khong_do_duoc`. Không dùng một cỡ pixel cố định cho cả video | GPT P0-1 v0.4. **Đề xuất của AutoLine, không phải định nghĩa chuyên gia**; pilot xác nhận |
| C5 | **Không đoán mức**, chuyển bất định (D1) với **lý do riêng**: `khong_do_duoc` (ảnh không rõ, không có sợi tham chiếu) · `dung_ranh_gioi` (đo được nhưng nằm đúng ngưỡng < / > của S1; không tự sửa S1 thành ≤ / ≥ — QĐ 37) · `dinh_tinh_khong_ro` (mức định tính, không phân biệt được). Ba lý do **không trộn**; vùng bất định **không có mức mặc định** — CVAT / bộ chuyển không được tự điền | GPT P0-1, P0-2 v0.4; CONS-022 P0.5 |
| C6 | Chữ S1 không đủ → đối chiếu **bảng mẫu đo từ nhãn chuyên gia** (ALN-REF-009, LVL-DEC-001 §3: chuyên gia chấm theo phán đoán) + bảng ảnh mẫu §3.5 | SRS-DATA-002 |

**Nhóm D — Bất định + lớp cần chú ý**
| # | Luật | Căn cứ |
|---|---|---|
| D1 | Không chắc lớp / mức / có lỗi → **không đoán**. Bất định **không phải** lớp Hydro, không vào taxonomy. **Hợp đồng tối thiểu với FID-002 (chưa viết, FID-002 không được làm trái):** (1) bất định ghi ở **cấp vùng** (box), có lý do; cấp ảnh dùng khi cả ảnh không đọc được · (2) vùng chắc chắn trong cùng ảnh **vẫn vẽ** · (3) box bất định **có export**, mang cờ + lý do, không có lớp chắc · (4) box bất định **không vào train** · (5) khi chấm, tính thế nào do FID-000 / FID-002 quyết, không tính là FP / FN mặc định · (6) lý do: `khong_chac_lop` · `khong_chac_co_loi` · 3 lý do mức ở C5. **Mục (5) là câu mở (v1.1, CONS-022 P0.6): FID-000 v0.6 chưa có luật vùng bất định → phải có trước ALN-031** (FID-002 định schema lưu; FID-000 bổ sung tác động lên ghép, FP / FN, mẫu số; không mặc định là vùng sạch, không mặc định dự đoán trên đó là FP). Không chặn code Hydro (ALN-040). Test bắt buộc: một ảnh có box chắc + vùng bất định + vùng ngoài taxonomy → bộ đọc, train, chấm giữ đúng 3 loại | GPT P0-5 v0.4; CONS-022 P0.6 |
| D1b | **(v1.3, CONS-028 F17 + FID-014 v1.1) 4 loại bất định tách riêng** — mỗi vùng bất định mang 3 trường: `uncertainty_type` · `uncertainty_reason` (danh sách **đóng**, phải thuộc đúng loại) · `uncertainty_source` (ai / cái gì tạo + phiên bản). Không trộn loại; **không loại nào vào train** (D1 (4)).
  | `uncertainty_type` | Ai tạo (`uncertainty_source`) | `uncertainty_reason` hợp lệ |
  |---|---|---|
  | `nguoi_duyet` | người trong CVAT (mã người + `annotation_policy_version`) | `khong_chac_lop` · `khong_chac_co_loi` · `khong_do_duoc` · `dung_ranh_gioi` · `dinh_tinh_khong_ro` (5 mã cũ D1 (6) + C5, không đổi) |
  | `may` | engine gọi tên FID-014 (`g5` + `tu_dien_version` + `prompt_version` + model) hoặc model nền (checkpoint) | `khong_dau_hieu` · **`thieu_thong_tin`** (v1.4) · `thuoc_tinh_xung_dot` · `tu_dien_phu_quyet` · `phieu_lech` · `phu_dinh` |
  | `chua_co_luat` | engine FID-014 khi cặp lớp không có luật chuyên gia | `luat_cap_chua_co` (hiện: bent ↔ spaced) |
  | `ngoai_pham_vi` | engine FID-014 (T11a / T11b) hoặc người (A2) | `ngoai_7_lop` (vết thật ngoài 7 lớp: gỉ, sơn, đổi màu… — ứng viên lớp mới, EXP-009) · `khong_phai_loi` (bóng, phản xạ, cây cỏ, phụ kiện, thước) |
  Luật: (1) mã máy (`may`, `chua_co_luat`) là **gợi ý**; người duyệt chốt — giữ bất định thì ghi loại `nguoi_duyet` với mã của người (không chép mã máy sang) · (2) `ngoai_pham_vi` **không** phải ảnh / vùng sạch (A2) và không phải FP mặc định · (3) mã lạ, mã sai loại, thiếu `uncertainty_source` → validator lỗi · (4) FID-002 / FID-000 đếm **riêng theo loại** (độ phủ máy ≠ bất định người) · **(5) (v1.4, P0.4)** `ngoai_7_lop` và `khong_phai_loi` **giữ riêng từng mã** khi export, train và chấm: không mã nào được đổi thành nền / ảnh sạch / mẫu âm khi train; FID-000 / FID-002 báo **tách 2 mã** (`ngoai_7_lop` = ứng viên lớp mới, EXP-009; `khong_phai_loi` = nhiễu) · **(6) (v1.4, P1)** người chốt **không ghi đè** đề xuất máy: bản ghi giữ `de_xuat_may {uncertainty_type, uncertainty_reason, uncertainty_source, suggested_class}` nguyên văn + quyết định người ở trường riêng (`quyet_dinh_nguoi`) | CONS-028 F17 · FID-014 v1.1 §3.6 · QĐ 60 câu 3 |
| D2 | **Rà kỹ `welded strand`**: V0 17 nhóm, chỉ 2 đứng riêng, 15 đi kèm lớp khác (thường spaced / broken) → dễ gán nhầm thành spaced hoặc bỏ sót phần welded. Thấy sợi dính / dấu nóng chảy trong vùng spaced / broken → xem có box welded riêng không (B2) | EXP-010 S1 / S5; Copilot |

### 3.3 Cấu hình nhãn CVAT (org `AUTOLINE`, QĐ 13)
- 7 label đúng tên §3.1 (rectangle), **sinh bằng code** từ cấu hình, không gõ tay; không label nào khác. `aln_checklist` giữ là **tag ảnh**, không thành label.
- Thuộc tính `muc` gắn **từng shape**, kiểu select, **giá trị riêng theo lớp** (bảng §3.1); **không đặt giá trị mặc định** là mức đầu tiên (nếu CVAT bắt buộc có mặc định → đặt giá trị trống `__chua_chon__` và validator chặn).
- **Kiểm sau export (validator):** box thiếu `muc`, `muc` = `__chua_chon__`, hoặc `muc` không thuộc lớp → **không được chuyển trạng thái "vẽ xong"**; báo danh sách. Lý do: thuộc tính trong cấu hình chưa đảm bảo người vẽ không bỏ trống (GPT P0-8).
- **(v1.1, CONS-022 P0.7) Validator phân biệt 3 loại annotation** — luật trên chỉ áp cho **box chắc**:
  | Loại | Lớp | `muc` | Validator |
  |---|---|---|---|
  | Box chắc | 1 trong 7 | bắt buộc, đúng tập mức của lớp | qua → được xét vào train |
  | Vùng bất định (D1) | không có lớp chắc | không có mức | **hợp lệ** khi có `uncertainty_reason` (D1 mục 6); export, không vào train |
  | Chưa hoàn tất | có thể đã chọn lớp | thiếu / `__chua_chon__` | **chặn** "vẽ xong" |
  Không dùng lớp giả hay mức giả để lách schema. Cách lưu cờ bất định trên CVAT do FID-002 chốt, phải giữ phân biệt này.
- **Round-trip một lần trên CVAT thật** (T8): sinh cấu hình → tạo project → vẽ thử 1 box mỗi lớp → export → đọc lại → so lớp + mức không mất / không đổi. Thuộc tính mã vết + trạng thái nhãn: FID-002 thêm.

### 3.4 Hợp đồng cấu hình có phiên bản (ALN-043, sau khi FID này APPROVED)
- `configs/taxonomy/hydro7_manifest.yaml` = **manifest khoá trong repo**: `taxonomy_id` · `taxonomy_version` · `schema_version` · 7 lớp (`class_id`, `hydro_class_id`, `name`, mức) · định nghĩa S1 gốc + bản dịch đã duyệt · nguồn · **sha256 khối `categories`** gốc (chứng minh nhãn nguồn không đổi) · **sha256 toàn manifest** (chứng minh cấu hình AutoLine không đổi) · lịch sử thay đổi. Đổi manifest = đổi phiên bản + ghi lý do.
- **`annotation_policy_version` tách riêng:** đổi luật §3.2 mà không đổi 7 lớp → chỉ đổi số này. Bộ nhãn nào cũng truy được theo cả hai số.
- **Bốn tầng `muc`:** nguồn annotation giữ · bản ghi chuẩn giữ + provenance · target model **bỏ** · bản ghi chấm giữ để phân tích. Bỏ khỏi target không phải xoá khỏi dữ liệu chuẩn. Bộ chuyển không biểu diễn đủ thông tin → báo lỗi, không tự bỏ.
- ~~`configs/projects/autoline.project.yaml` mục `taxonomy:` — … `classes` …; nguồn duy nhất~~ **(v1.1, CONS-022 P0.1 — v1.0 có 2 nơi cùng định nghĩa lớp / mức):** **`hydro7_manifest.yaml` là nguồn chuẩn duy nhất** của lớp + mức. `autoline.project.yaml` mục `taxonomy:` **chỉ trỏ**: `taxonomy_id: ALN-HYDRO-7` · `taxonomy_version` · `manifest_path` · `manifest_sha256`; **không chép** danh sách lớp / mức. `classes.py` đọc manifest, so sha với project.yaml, lệch → lỗi. CVAT, train, chấm, báo cáo đi qua `classes.py` (K-2, QĐ 7). V0 2026-10-31: đã tạo cả hai (ALN-043); `classes.py` kiểm sha manifest với project.yaml.
- `src/autoline/classes.py`: (1) đọc + kiểm schema · (2) đúng 7 lớp · (3) không trùng ID / tên · (4) đúng tập mức từng lớp · (5) từ chối mức sai lớp · (6) sinh cấu hình CVAT · (7) cung cấp ánh xạ chuẩn cho train / chấm · (8) xuất `taxonomy_version` + hash để ghi vào `RUN_INFO.json` mọi lượt chạy (gắn với N7 `run_exp`, ALN-040).
- Không chép code bộ lớp LVL (v1.5 sai chuẩn — QĐ 10 / 12).

### 3.5 Bảng ảnh mẫu tham chiếu (**bắt buộc**, làm trước CVAT — T9)
- Mỗi ô thêm `diversity_status` (ADEQUATE · LIMITED · INSUFFICIENT) · `selection_reason` · `permitted_use` (human_reference · internal_documentation · model_anchor · training · external_distribution). Ảnh không tự chuyển từ người sang model. **(v1.1)** `permitted_use` của REF-011 **không** truyền sang artefact khác: mỗi anchor model có **manifest sử dụng riêng**. Mục đích nào chưa có xác nhận quyền → **mặc định không được phép**; trường `model_anchor` không có nghĩa giấy phép đã xử lý. V0: 51 / 51 ô chỉ `human_reference` + `internal_documentation`. Không đủ ví dụ khác nhóm → ghi thiếu, không lấy khung gần nhau.
- Mỗi cặp lớp × mức **3 ví dụ** (16 × 3 = 48) + **3 ví dụ welded đi kèm lớp khác** (D2) = 51 ô, chọn bằng seed cố định, **ưu tiên khác cáp / khác lượt / khác nhóm vết**; không lấy 2 khung gần trùng của cùng một nhóm.
- Mỗi ô 3 phần: **ảnh cắt** quanh box (đủ lớn để xem chi tiết) · **ảnh ngữ cảnh** (rộng hơn, thấy vị trí trên cáp) · **lớp phủ** box chuyên gia + vạch đánh dấu bề rộng 1 sợi tham chiếu (nếu xác định được). Ghi: lớp, mức, cáp, mã vết, lượt / khung, chỉ số box Hydro, nguồn + giấy phép.
- **Dùng cho ai (QĐ 27 (4), Andy Tin #221 — R40 ALN-RPT-007):** bảng này **chỉ cho người** đọc khi vẽ gold LineVue. Khi ảnh mẫu đưa vào **prompt / class card / anchor của VLM** (SRS-CS-001):
  1. chấm trên Hydro → anchor lấy **theo fold, chỉ từ phía train** (5 bộ class card, chọn bằng seed cố định);
  2. chấm trên gold LineVue → anchor không lấy từ video gold (`new_inspection_09` / `_14`) hay ảnh dẫn xuất của chúng;
  3. mỗi anchor ghi dòng dõi `anchor_id → source_image_id → source_video → transformation → hash`;
  4. **không** dành riêng tập dữ liệu nào cho anchor.
- Lưu `docs/records/references/ALN-REF-011/` + danh sách box (để T10 không trùng). Chỉ đọc `data/raw/cableinspect_ad/`. **Giấy phép:** CC BY-NC-SA 4.0 — dùng nội bộ làm tài liệu hướng dẫn vẽ theo QĐ 3 · QĐ 8; quyết định nội bộ không mở rộng giấy phép, dùng cho model / giao ra ngoài cần kiểm riêng; luôn ghi nguồn Hydro-Québec; không phát hành ra ngoài. Hạn chế: bent / important chỉ có 16 box V0 **và chỉ 1 nhóm** (`C2:075_00`) trong toàn Hydro → 3 ô cùng một vết, `diversity_status = INSUFFICIENT` (v1.0 ghi "đủ 3 ví dụ nhưng ít đa dạng" — sai, CONS-022). Các cặp lớp × mức khác 6–74 nhóm.

### 3.6 Bài kiểm hiểu định nghĩa trên Hydro (T10 — đề xuất Copilot)
**20 box chuyên gia Hydro** chọn ngẫu nhiên (seed cố định), **phân tầng theo lớp** (~3 / lớp), không trùng 51 ô mẫu; hiện ảnh cắt có khung, giấu lớp / mức. Andy gán lớp + mức (~15–20 phút) → **% đồng ý lớp** (chính) · % đồng ý mức (tham khảo, vì mức đổi theo góc nhìn — C1). **Không phải cổng đạt / trượt, không phải chứng nhận năng lực**: lớp lệch ≥ 2 / 3 box, hoặc một lỗi đơn lẻ nghiêm trọng → xem lại cùng ảnh mẫu, sửa câu chữ §3.1–3.2. Lưu seed, danh sách box, cách phân tầng. **(v1.1, CONS-022 P1.4)** Trang bài kiểm có lựa chọn **"không chắc"** (lớp / mức) và ô mức chỉ hiện mức hợp lệ của lớp đã chọn. Báo cáo: theo từng lớp · nhầm lớp (lớp nào → lớp nào) · nhầm mức · "không chắc" · ca đáng lẽ bất định nhưng đã đoán. Không có điểm tổng.

### 3.7 Pilot luật vẽ trên ảnh LineVue (T11 — đề xuất GPT; việc mới **ALN-044**, trước ALN-031)
- **Mục đích:** kiểm luật §3.2 **áp dụng được và nhất quán trên LineVue** (dây khác, nền khác, cỡ sợi khác) — không phải tạo nhãn train.
- **Chọn ảnh:** Claude chọn ~20–30 ảnh LineVue phủ đủ tình huống khó (lỗi rõ · lỗi nhẹ · nhiều lớp cùng vùng · ảnh khó / mờ · ảnh chỉ có hiện tượng ngoài 7 lớp · ảnh không lỗi), **chỉ từ video KHÔNG dùng làm gold** — **loại `new_inspection_09` + `new_inspection_14`** (ứng viên gold, FID-000 §3.1) để không nhìn trước bộ kiểm. Không có ví dụ cho một tình huống → ghi "chưa xác nhận tình huống đó".
- **[QĐ 83 — 2026-11-02] THAY QĐ 57 — vẽ mù trước (thiết kế A):** lý do Andy #527: đề xuất máy neo nhãn người, không tạo nhãn độc lập → không đo được GPT đúng bao nhiêu, REF-015 đúng bao nhiêu, Andy tự phân biệt lớp tốt thế nào. Cách làm: **vòng 1** Andy vẽ mù 25 ảnh trên CVAT local (`scripts/cvat_t11.py`, task 49; nhãn 7 lớp + `bat_dinh` mã người D1b + thẻ `ca_anh`), không xem đề xuất máy — **xong 25 / 25, khoá** `runs/ALN-044/cvat/vong1_khoa_20261102_b2.json` (sha `1354d48b9079…`) → sau ≥ 1 ngày Claude chạy **GPT M1** trên 25 ảnh (**trần 3 USD**, dừng khi chạm) → Andy xem đề xuất, so với vòng 1 + vẽ lại ~10 ảnh đã xáo (vòng lặp QĐ 37). Quy ước vòng 1 (Andy #547): chấm đen **không vẽ** (không deposit, không mold — QĐ 18); vết đen bất định → `bat_dinh` `khong_phai_loi` làm mẫu. **Đề xuất chờ quyết ở bước train** (#553): `khong_phai_loi` làm mẫu âm — chưa đổi D1b. [Nguồn](../records/source/20261102_andy_aln_qd83_t11_mu_truoc.md)
- **[QĐ 57 — 2026-11-01, hết hiệu lực cho T11 từ QĐ 83] ĐỔI cách pilot:** Andy **không vẽ tay từ đầu**; Claude chạy đề xuất máy (GPT cắt dải ×2; model nền Hydro khi có) trên các ảnh pilot → Andy **kiểm / sửa** theo FID này (giữ / xoá / sửa hình, chọn lớp trong đề xuất hoặc `uncertain`, thêm vết sót gắn `human_added`) và ghi mọi chỗ vướng như dưới. Vòng lặp vẽ lại → **kiểm lại** cùng ảnh sau ≥ 1 ngày. **Bản trước:** Andy vẽ theo FID dự thảo, ghi mọi chỗ vướng: không xác định lớp · không phân biệt mức · không tìm được sợi tham chiếu · hai lớp chồng · không rõ ranh giới box · hiện tượng ngoài taxonomy.
- **Vòng lặp (QĐ 37):** sau ít nhất 1 ngày, vẽ lại ~10 ảnh đã xáo, không xem kết quả cũ; so lớp, mức, số box, hình học; ghi nguyên nhân thay đổi. Đo **nhất quán nội tại**, không phải đồng thuận hai người, không đặt ngưỡng.
- **(v1.1, CONS-022 P0.2–P0.4) Bảng tình huống để pilot kết luận** — không phải định nghĩa Hydro, không đặt thứ tự ưu tiên lớp từ tên lớp; mỗi ô ghi kết quả pilot hoặc "chưa xác nhận":
  | Tình huống | Cách xử lý trong pilot |
  |---|---|
  | Sợi đứt, có dấu nóng chảy nhận ra được | ghi lại: broken, welded hay 2 vùng riêng (B2) — đối chiếu bảng mẫu |
  | Sợi đứt, thò ra, không thấy dấu nóng chảy | không tự suy ra welded |
  | Vùng spaced có phần welded tách được | B2: 2 box nếu vùng biểu hiện thật sự tách |
  | Không phân biệt được lớp tại vùng đó | D1 `khong_chac_lop` |
  | Ảnh mờ, không đủ chi tiết | không đoán lớp (D1) |
  Đếm riêng số ca B3. **Đo C4 lặp:** một số ảnh đo 2 lần độc lập; mức khác nhau → ghi nguyên nhân (chọn sợi tham chiếu · hướng đo · ảnh thiếu thông tin · ranh giới S1).
- **Tình huống cần có:** lỗi rõ · lỗi nhẹ · 2 lớp tách được · 2 lớp cùng vùng · một lớp nhiều vùng rời · không có sợi tham chiếu · mức gần ranh giới · ngoài taxonomy · ảnh mờ · vùng chắc + vùng bất định cùng ảnh. Thiếu → bổ sung có chủ đích từ video không gold, ghi rõ không phải mẫu ngẫu nhiên.
- **Rà:** không có chuyên gia thứ hai → Claude hỗ trợ rà nhất quán giữa nhãn, luật và ví dụ tham chiếu, **không phải đánh giá chuyên gia độc lập**; đối chiếu với bảng mẫu Hydro + luật, **phân loại bất đồng theo nguyên nhân** (taxonomy · định nghĩa mức · hình học box · ảnh thiếu thông tin · quy trình) → sửa FID + test trước khi khoá. Hạn chế ghi rõ: một người vẽ, chưa đo được đồng thuận giữa hai người.
- **[QĐ 87 — 2026-11-02, CONS-036 3 nguồn]** Vòng lặp T11c: 10 ảnh lặp **giữ nguyên**, gắn nhãn `T11c_CONTAMINATED_BY_MODEL_FEEDBACK` (người vẽ đã biết GPT nhầm crushed trước vòng 2); báo 6 chỉ số tách (box giữ · thêm / bớt · IoU · cùng lớp · cùng mức · lý do), ghép 1–1 IoU + tâm, theo ảnh + nhóm vết, **không gộp**. Thêm **≤ 5 ảnh ca khó** mới cho tình huống chưa gặp, vẽ mù cùng đợt. Chữ kết luận: T11a "ĐẠT TẠM VỀ VẬN HÀNH" · T11b "ĐẠT VỀ XỬ LÝ" · T11d "ĐẠT MỘT PHẦN" khi còn tình huống chưa xác nhận — **T11 chứng minh quy trình dùng được, không chứng minh bộ lớp đúng.** [Nguồn](../records/source/20261102_andy_aln_qd87_duyet_cons036.md)
- **Qua pilot khi đủ 4:** **T11a** Andy hoàn thành không phải tự phát minh luật · **T11b** mọi câu hỏi P0 đã giải quyết hoặc chuyển có chủ đích sang FID-002 · **T11c** vòng lặp đã so và giải thích · **T11d** tình huống đã pilot có kết luận, tình huống chưa gặp ghi "chưa xác nhận". Khoá `taxonomy_version` + `annotation_policy_version`.

### 3.8 Hiển thị đề xuất máy cho người duyệt — độ tin theo nhãn GPT gọi (**QĐ 85**, v1.8)
- **Vì sao:** M1 (GPT chọn lớp) là cách gọi tên chính (QĐ 81) nhưng độ tin rất khác nhau theo **nhãn GPT gọi**; hiện một nhãn duy nhất cho mọi trường hợp làm người duyệt neo theo nhãn yếu. [Nguồn](../records/source/20261102_andy_aln_qd85_do_tin_theo_nhan_m1.md)
- **Bảng khởi đầu** (N1 = [EXP-017](../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) §6, 236 vết Hydro, V0) — khi GPT gọi X, tỉ lệ chuyên gia cũng là X:
  | GPT gọi | n | đúng | Hiển thị | Lớp ứng viên kèm theo (nhầm thường gặp) |
  |---|---|---|---|---|
  | spaced strand | 76 | 0,89 | 1 nhãn | — |
  | deposit | 30 | 0,77 | 1 nhãn | — |
  | welded strand | 15 | 0,73 | 1 nhãn | — |
  | long scratch | 41 | 0,54 | **danh sách** | crushed · deposit |
  | broken strand | 36 | 0,50 | **danh sách** | crushed · spaced · bent |
  | crushed | 22 | 0,45 | **danh sách** | deposit |
  | bent strand | 13 | 0,15 | **danh sách** | broken · spaced · crushed |
  (Dòng "1 nhãn" không hiện ứng viên; dòng "danh sách": lớp chiếm ≥ 10 % cột.)
- **Luật hiển thị (tham số trong hồ sơ, không viết cứng):** đúng < 0,70 **hoặc** n < 15 → hiện danh sách "nhãn GPT + lớp ứng viên", không chọn sẵn; còn lại hiện 1 nhãn có ghi "gợi ý máy". Lớp ứng viên = lớp chuyên gia chiếm ≥ 10 % cột của nhãn đó. Ngưỡng 0,70 / 15 / 10 % là **tạm, Claude đề xuất** — Andy đổi được, ghi phiên bản.
- **Giới hạn:** số đo trên **Hydro** (box chuyên gia), không phải độ chính xác trên LineVue (T11: crushed 0 / 33 trùng Andy) → đo lại khi có gold LineVue, thay bảng theo hồ sơ. **Không** dùng bảng này để sửa prompt rồi chấm lại trên cùng 236 vết (QĐ 67).
- **Thứ tự hiện (QĐ 87 bổ sung QĐ 85 — CONS-036, 2 / 3 nguồn):** người duyệt xem vùng → **tự chọn lớp hoặc `uncertain` trước** (tên lớp GPT ẩn) → sau đó mới hiện gợi ý GPT + bảng độ tin để so; đổi lớp dễ, ghi lý do; người vẫn phải quét vùng GPT bỏ sót. Đo: tỉ lệ giữ / sửa / chuyển `uncertain` · box thiếu phát hiện thêm · thời gian. Lý do: đề xuất điền sẵn làm người duyệt neo (CONS-036 §3). [Nguồn](../records/source/20261102_andy_aln_qd87_duyet_cons036.md)
- **Ghi lại:** bản ghi `de_xuat_may` thêm `bang_do_tin_version` + danh sách ứng viên đã hiện; bản ghi duyệt thêm `lop_nguoi_truoc_goi_y` (lớp người chọn trước khi thấy GPT); người chốt bằng mã của người (D1b) — không đổi luật lưu nhãn.
- **Code:** chưa làm (bước 3 / Stage 1, khi dựng giao diện duyệt có đề xuất) — tiêu chí T13.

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
| T8 | Round-trip CVAT thật không mất / đổi lớp + mức | chạy 1 lần, ghi kết quả vào ALN-043 | P0 — **ĐẠT 2026-11-01** (7 / 7 lớp, phiên bản + hash khớp, box trống mức bị chặn; ALN-043, `runs/ALN-043/t8/ket_qua.json`) |
| T9 | Bảng mẫu §3.5 đã sinh (51 ô, có ngữ cảnh + nguồn) và Andy đã xem | REF-011 + Andy xác nhận | P0 — **ĐẠT (QĐ 81, Andy "Đã xem")** |
| T10 | Bài kiểm 20 box §3.6 đã làm, lớp lệch đã xem lại | bảng kết quả (chỉ báo, không ngưỡng) | P0 — **ĐẠT (QĐ 81)**: bài kiểm 1 + 2 (11 / 20 lớp) · lớp lệch xử lý bằng luật cặp + card RPT-009 + T01 37 / 41 |
| T11 | Pilot LineVue §3.7 đủ T11a–d (ALN-044) | biên bản pilot + FID sửa theo | P0 — **ĐẠT (QĐ 90)**: T11a / b / d — RPT-010 v1.0; **T11c bỏ** (giới hạn: chưa đo nhất quán người vẽ) |
| T12a | `taxonomy_version` + `annotation_policy_version` + hash manifest ghi ở **3 cấp**: metadata CVAT project / task · tệp export · **manifest dữ liệu sau khi đọc export** (v1.1, CONS-022 P0.8) (QĐ 37). Đổi lớp / mức → đổi `taxonomy_version`; đổi luật §3.2 → đổi `annotation_policy_version` | test + round-trip T8 | **P0, trước ALN-031** |
| T12b | Các số trên ghi trong `RUN_INFO` mọi lượt chạy | test (làm cùng ALN-040 / N7) | P1 |
| T13 | (v1.8, QĐ 85; v1.9, QĐ 87) Hiển thị §3.8: tên lớp GPT **ẩn tới khi người chọn lớp / `uncertain`**; sau đó nhãn dưới ngưỡng → danh sách ứng viên, không chọn sẵn; ngưỡng + bảng đọc từ hồ sơ có phiên bản; `de_xuat_may` ghi `bang_do_tin_version`; bản ghi duyệt có `lop_nguoi_truoc_goi_y` | test (khi code giao diện duyệt) | P1 — không chặn FID DONE |
**FID DONE** khi T1–T12a đạt; T12b làm cùng code nền, không chặn ALN-031. Duyệt FID không có nghĩa nhãn đã đúng chuyên môn.

## 5. Test / phép đo
`tests/test_classes.py` — test hợp đồng **luôn chạy** (không cần `data/raw/`) + kiểm nguồn (bỏ qua khi không có dữ liệu — laptop, AIMS §11c M6). Canary: (1) thêm lớp thứ 8 · (2) `deposit` → `Deposit` · (3) thiếu `extracted` · (4) `broken strand` thêm `superficial` · (5) `welded strand` nhận `light` · (6) trùng `class_id` · (7) trùng tên · (8) box không có `muc` → validator lỗi · (9) `muc` không hợp lệ → lỗi · (10) bộ chuyển dữ liệu đưa `muc` vào target → lỗi · (11) `muc` mất khỏi dữ liệu chuẩn → lỗi · (12) bản ghi báo cáo thiếu `muc` → lỗi · (13) export thiếu hash manifest → lỗi · **(v1.1)** (14) bộ chuyển tự gán mức mặc định → lỗi · (15) vùng bất định thành box chắc khi chuyển → lỗi · (16) vùng bất định có `uncertainty_reason` → validator **cho qua**, vùng bất định không lý do → chặn · (17) `autoline.project.yaml` chứa danh sách lớp, hoặc sha manifest lệch → lỗi. Đường kiểm đủ: cấu hình → `classes.py` → cấu hình CVAT → export CVAT (round-trip T8) → bộ đọc dữ liệu → ánh xạ train / chấm. Kết quả ghi ở backlog ALN-041 / 043 / 044.
**Canary v1.3 (D1b):** (a) `uncertainty_reason` lạ → lỗi · (b) `phieu_lech` với `uncertainty_type: nguoi_duyet` (sai loại) → lỗi · (c) thiếu `uncertainty_type` / `uncertainty_source` → lỗi · (d) `ngoai_pham_vi` có `lop` / `muc` → lỗi · (e) vùng bất định bất kỳ loại vào bộ chuyển train → lỗi · (f) 5 mã cũ vẫn hợp lệ với `nguoi_duyet` (không gãy dữ liệu cũ) · **(g) (v1.4)** thuộc tính bắt buộc của lớp ứng viên là `unclear` → `thieu_thong_tin`, **không** `khong_dau_hieu` · **(h)** `ngoai_7_lop` / `khong_phai_loi` qua export + bộ chuyển train giữ đúng mã, không thành nền / sạch · **(i)** người chốt khác máy → `de_xuat_may` còn nguyên.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
**Đã chốt (QĐ 37):** mức đúng ranh giới chuyển bất định · version + hash trên CVAT trước ALN-031 · vẽ lặp ~10 ảnh.
1. **Bắt buộc chọn mức cho mọi box, kèm validator?** **Khuyến nghị: có.** 3.864 / 3.864 box chuyên gia có mức.
2. **Vết 2 lớp vẽ 2 box khi tách được vùng; cùng vùng không tách được thì bất định?** **Khuyến nghị: có**, B3 là luật tạm.
3. **Duyệt hợp đồng bất định D1?** **Khuyến nghị: có**; FID-002 chưa viết nên đây là ràng buộc cho nó.
4. **Làm bài kiểm 20 box (~15–20 phút) + pilot 20–30 ảnh (~45–60 phút) + vẽ lặp (~15–20 phút, V3)?** **Khuyến nghị: có.**
6. **(v1.1) Duyệt bản sửa theo GPT ([CONS-022](../records/consultations/ALN-CONS-022_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID007.md))?** manifest là nguồn lớp duy nhất · validator 3 loại annotation · `muc` không vào chia · bent / important 1 nhóm · C4 6 bước · không mức mặc định cho vùng bất định · bảng tình huống pilot + đếm B3 + đo C4 lặp · bài kiểm có "không chắc" · T12a 3 cấp · quyền dùng mặc định không · canary 14–17 · **D1 (5) thành câu mở chặn ALN-031** · backlog: ALN-031 chặn thêm bởi ALN-043. **Khuyến nghị: duyệt**; 7 lớp, 16 mức, luật A / B / C / D đã duyệt giữ nguyên.
5. Rủi ro còn lại: cách đo C4 và B3 không có chuyên gia Hydro xác nhận · lớp hiếm trên LineVue có thể gần như không có → "chưa đủ kết luận" (QĐ 11) · một người vẽ, chưa đo đồng thuận · giấy phép CC BY-NC-SA cho việc giao khách chưa được kiểm pháp lý.
Bài học áp dụng: `ALN-REF-008 BH-L*` (bộ lớp chốt trước khi vẽ — CA-067) · `BH-R8` (số trích ghi nguồn + ngày đếm) · `BH-M*` (tách luật vẽ khỏi luật chấm).

7. **(v1.3) Duyệt D1b — 4 loại bất định (`nguoi_duyet` · `may` · `chua_co_luat` · `ngoai_pham_vi`), mỗi loại danh sách mã đóng + `uncertainty_source`; mã máy chỉ là gợi ý, người chốt bằng mã của người?** Nguồn: CONS-028 F17 (QĐ 59) + FID-014 v1.1 (QĐ 60 câu 3). Thêm 2 mã mới `ngoai_7_lop`, `khong_phai_loi` cho T11a / T11b. **Khuyến nghị: duyệt.** Code: `classes.validate_annotation` + hàm kiểm bản ghi máy (ALN-043 / ALN-056).

**Kết quả (QĐ 64, Andy #405 "FID-007 v1.3 DRAFT approve được rồi"):** câu 7 duyệt + 4 sửa CONS-030 (P0.1 phạm vi + phụ thuộc FID-014 · P0.3 `thieu_thong_tin` · P0.4 giữ riêng 2 mã ngoài phạm vi · P1 giữ `de_xuat_may`) → **v1.4 APPROVED với nghĩa hợp đồng taxonomy** — chưa phải chuẩn nhận diện lớp cho model (ALN-126). Ma trận 21 cặp (P0.2) làm ở ALN-126 bước 1. [Nguồn](../records/source/20261101_andy_aln_qd64_duyet_fid007_v14.md)

## Phụ lục V13 — Để kiểm chéo v1.3 (tệp tự đủ — Andy #386, #393)
**Chỉ kiểm phần mới của v1.3: dòng D1b (§3.2), canary v1.3 (§5), câu 7 (§6).** Các phần khác đã duyệt ở v1.0–v1.2 (QĐ 38, 55, 57), không cần kiểm lại.

**V13.1 Bối cảnh D1b.** CONS-028 F17 (QĐ 59): *"4 loại bất định tách riêng (model · người duyệt · chưa có luật chuyên gia · ngoài phạm vi), mỗi loại có mã lý do + nguồn tạo; không vào train."* FID-014 v1.1 (QĐ 60–61) = engine gọi tên theo 12 thuộc tính GPT trả lời (yes / no / unclear) → luật → **lớp gợi ý** hoặc `uncertain` + mã lý do; người duyệt chọn lớp cuối. Hai thuộc tính T11a / T11b tách vùng không thuộc 7 lớp.

**V13.2 Nghĩa từng mã máy (từ FID-014 v1.1 §3.6)**
| Mã | Loại | Sinh khi |
|---|---|---|
| `khong_dau_hieu` | `may` | (v1.4) không lớp nào thoả luật bắt buộc **và các thuộc tính cần xét đều đã quan sát được** (yes / no, không `unclear`) |
| `thieu_thong_tin` | `may` | (v1.4, P0.3) không lớp nào thoả, nhưng **có lớp sẽ thoả nếu các thuộc tính đang `unclear` là yes** — thiếu thông tin, không phải "không có dấu hiệu" |
| `thuoc_tinh_xung_dot` | `may` | ≥ 2 lớp thoả và luật cặp không phân xử được; hoặc T11a / T11b = yes nhưng có dấu hiệu lỗi |
| `tu_dien_phu_quyet` | `may` | (chỉ chế độ từ điển M3a) chữ tự do của GPT là từ đồng nghĩa trỏ lớp khác lớp luật |
| `phieu_lech` | `may` | 3 lượt GPT lệch ≥ 3 / 12 thuộc tính giữa 2 lượt bất kỳ |
| `phu_dinh` | `may` | chữ tự do phủ định ("intact", "no defect") trong khi luật ra lớp |
| `luat_cap_chua_co` | `chua_co_luat` | 2 lớp ứng viên thuộc cặp chưa có luật chuyên gia (hiện: bent ↔ spaced) |
| `ngoai_7_lop` | `ngoai_pham_vi` | T11a = yes, không dấu hiệu lỗi: vết thật ngoài 7 lớp (gỉ, sơn, đổi màu) |
| `khong_phai_loi` | `ngoai_pham_vi` | T11b = yes, không dấu hiệu lỗi: bóng, phản xạ, cây cỏ, phụ kiện, thước |
Mã người (`nguoi_duyet`, đã có từ v1.1): `khong_chac_lop` · `khong_chac_co_loi` · `khong_do_duoc` (ảnh không rõ / không có sợi tham chiếu) · `dung_ranh_gioi` (đo được nhưng đúng ngưỡng S1) · `dinh_tinh_khong_ro` (mức định tính không phân biệt được).

**V13.3 Câu hỏi kiểm** — trả lời **theo bảng**: mục · ĐỒNG Ý / SỬA / KHÔNG · **P0** (chặn duyệt) / P1 / P2 · lý do ngắn · sửa thế nào. Chỉ nêu điều làm đổi quyết định duyệt; không đề xuất kiến trúc mới.
- **Q1.** D1b có đúng và đủ F17 (4 loại, mã + nguồn tạo, không vào train) không?
- **Q2.** Mã nào **xếp sai loại**, trùng nghĩa, hoặc thiếu (tình huống thực tế không có mã nào phù hợp)?
- **Q3.** Luật "mã máy chỉ là gợi ý — người giữ bất định thì ghi mã của người, không chép mã máy" có làm **mất thông tin** cần cho chấm điểm / FID-002 không?
- **Q4.** `ngoai_pham_vi` để trong D1 (bất định) hay nên là trạng thái riêng ngoài D1? (Hiện: trong D1b, nhưng ghi rõ không phải vùng sạch, không phải FP mặc định.)
- **Q5.** Canary (a)–(f) có bắt đủ lỗi không? Thiếu ca nào?
- **Q6.** Kết luận một dòng: **SẴN SÀNG DUYỆT** hoặc **CHƯA — còn P0 ở …**.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v2.0 DONE | 2026-11-02 | **QĐ 90** (Andy #655): bỏ T11c → T11 đạt theo RPT-010 v1.0 → **FID DONE**, đóng bước 2. [Nguồn](../records/source/20261102_andy_aln_qd90_bo_t11c_fid007_done.md) |
| v1.9 | 2026-11-02 | **QĐ 87** (Andy #635, CONS-036 v1.0): §3.7 T11c giữ 10 ảnh + nhãn CONTAMINATED + 6 chỉ số tách + ≤ 5 ảnh ca khó + chữ kết luận T11a / b / d · §3.8 người chọn lớp trước, GPT hiện sau (bổ sung QĐ 85) · T13 cập nhật. Không đổi 7 lớp / mức / luật vẽ. [Nguồn](../records/source/20261102_andy_aln_qd87_duyet_cons036.md) |
| v1.8 | 2026-11-02 | **QĐ 85** (Andy #625 "ok duyệt"): §3.8 hiển thị độ tin theo nhãn GPT gọi (bảng khởi đầu từ N1, nhãn yếu → danh sách ứng viên) · T13 (P1, không chặn DONE). Không đổi 7 lớp / mức / luật vẽ. [Nguồn](../records/source/20261102_andy_aln_qd85_do_tin_theo_nhan_m1.md) |
| v1.7 | 2026-11-02 | **QĐ 84** (Andy #589): khung bộ lớp linh động (CONS-034 B01–B18) — 7 lớp Hydro giữ nguyên làm hồ sơ `hydro7`; bỏ khoá N = 7 / cấm `other`; 5 trạng thái ngoài lớp; code đợt 1 trong bước 2. [Nguồn](../records/source/20261102_andy_aln_qd84_duyet_bo_lop_linh_dong.md) |
| v1.6 | 2026-11-02 | **QĐ 83** (Andy #555 "Chốt A" + "3 USD"): §3.7 T11 = vẽ mù trước, thay QĐ 57; vòng 1 xong 25 / 25 (CVAT task 49, khoá) · trần GPT M1 3 USD · quy ước chấm đen · đề xuất mẫu âm `khong_phai_loi` chờ bước train. Không đổi 7 lớp / 16 mức / luật A–D / D1b. [Nguồn](../records/source/20261102_andy_aln_qd83_t11_mu_truoc.md) |
| v1.5 | 2026-11-01 | **QĐ 81** (Andy #524 chọn "Đã xem" + "Đồng ý"): sửa chữ, không đổi 7 lớp / 16 mức / luật A–D — §3.2 dòng trỏ card RPT-009 §5.1 + REF-015 · §4 **T8 ĐẠT** (#523) · **T9 ĐẠT** · **T10 ĐẠT**. Còn T11 (ALN-044) → chưa DONE. [Nguồn](../records/source/20261101_andy_aln_qd81_t9_t10_ap_n1.md) |
| v1.4 | 2026-11-01 | **APPROVED — QĐ 64** (Andy #405): v1.3 + 4 sửa đã thống nhất ở ALN-CONS-030 / QĐ 63 mục 4b — P0.1 §3 phạm vi = hợp đồng taxonomy, phụ thuộc FID-014 + REF-014 · P0.3 mã `thieu_thong_tin` (13 mã) · P0.4 D1b luật (5) · P1 D1b luật (6) `de_xuat_may` · canary (g)–(i) · Phụ lục V13.2. P0.2 (ma trận 21 cặp) → ALN-126 |
| v1.3 DRAFT | 2026-11-01 | CONS-028 F17 + FID-014 v1.1 (QĐ 60 câu 3, QĐ 61; Andy #390 "việc tiếp theo là FID-007 v1.3"): **D1b** 4 loại bất định + 3 trường + 12 mã (5 cũ + 7 mới) · canary (a)–(f) · câu 7. Phần đã duyệt v1.2 giữ nguyên; v1.2 vẫn hiệu lực tới khi v1.3 được duyệt |
| v1.3 · tự đủ | 2026-11-01 | Andy #393 "file này gửi gpt cross check?": thêm **Phụ lục V13** (bối cảnh F17 · nghĩa 8 mã máy + 5 mã người · 6 câu hỏi kiểm) để gửi GPT riêng tệp này. Nội dung D1b không đổi |
| v1.2 | 2026-11-01 | QĐ 57 (Andy "tôi đồng ý" — source/20261101_andy_aln_qd57_khach_moi_khong_ve_lai.md): §3.7 T11 pilot = Andy **kiểm / sửa đề xuất máy**, không vẽ tay; vòng lặp = kiểm lại. Lời Andy là duyệt |
| v0.1 | 2026-10-30 | Bản đầu (ALN-041, QĐ 24 ưu tiên 2): 7 lớp + S1 + số box V0 · luật vẽ V1–V7 · CVAT · T1–T5 · 3 câu hỏi |
| v0.2 | 2026-10-30 | Phản biện Copilot (`Andy_Note/COPILOT.md`, Andy Tin #176): nhận 6 / 6 — V2 câu chữ · box khác lớp chồng · mức frame-level · welded rà kỹ · bảng mẫu bắt buộc · bài kiểm 20 box; Claude thêm "cùng lớp cùng vết = 1 box" |
| v0.3 | 2026-10-30 | Phản biện GPT (`Andy_Note/GPT.md`, Andy Tin #177 — GPT đọc v0.1): tách 3 lớp chính sách · luật vẽ chia nhóm A / B / C / D · đo mức trên ảnh LineVue (C3–C5) · ảnh ngoài 7 lớp ≠ ảnh sạch (A2) · box chồng: **dữ liệu V0 phân xử** Copilot vs GPT (B2 / B3: 342 cặp chồng, 0 cặp IoU ≥ 0,5) · box chỉ phần thấy, không nội suy (B5) · bất định = giao diện FID-002 (D1) · ID AutoLine / Hydro / CVAT (T7) · manifest khoá + test hợp đồng luôn chạy (T1) · validator + round-trip CVAT (T5 / T8) · bảng mẫu có ngữ cảnh + nguồn · pilot LineVue ALN-044 (không dùng video gold — Claude thêm) · T1–T12, 10 canary. Không nhận: giấy phép là điều kiện chặn (đã có QĐ 3 / 8) · số box V0 đưa vào cấu hình chạy (chỉ để provenance) |
| v0.4 | 2026-10-30 | §3.5 thêm luật **dùng cho ai** của bảng ảnh mẫu (QĐ 27 (4), Andy Tin #221 — R40 ALN-RPT-007 / CONS-012): chỉ cho người; khi vào prompt VLM thì anchor theo fold từ phía train, không từ video gold, có dòng dõi, không dành riêng tập dữ liệu |
| v0.5 | 2026-10-30 | Phản biện GPT v0.4 ([gpt_fid007_v04.md](../records/consultations/ALN-CONS-011/gpt_fid007_v04.md), Andy Tin #381) + QĐ 37: cách đo C4 · 3 lý do bất định mức · B3 luật tạm · B4 vùng liên tục · hợp đồng D1 · manifest + `annotation_policy_version` · 4 tầng `muc` · cột bảng mẫu · vẽ lặp · T11a–d · T12a / b. Không nhận: dựng 5 adapter ngay |
| v1.0 APPROVED | 2026-10-30 | **Andy duyệt** (QĐ 38, Tin #423 "ok duyệt"): 4 câu §6 |
| v1.1 DRAFT | 2026-10-30 | Theo GPT tư vấn v1.0 ([CONS-022](../records/consultations/ALN-CONS-022_20261030_CONSULTATION_REPORT_PHAN_BIEN_FID007.md), Andy phiên 6 "LÀM TỪNG PHẦN … FID 07 ĐÃ CẬP NHẬT TƯ VẤN VÀO CHƯA"): sửa 3 mâu thuẫn trong văn bản (2 nguồn lớp · validator ↔ D1 · `muc` khi chia) + 1 câu sai dữ liệu (bent / important 1 nhóm) · C4 thao tác · C5 không mặc định · D1 (5) thành câu mở trước ALN-031 · validator 3 loại · quyền dùng · bài kiểm "không chắc" · bảng tình huống pilot · T12a 3 cấp · canary 14–17 · câu 6 §6. Không đổi 7 lớp / 16 mức / luật đã duyệt. **APPROVED — QĐ 52** (Andy phiên 6 "duyệt FID-007 v1.1"), câu 6. [Nguồn](../records/source/20261030_andy_aln_qd52_duyet_fid007_v11.md) |
| v1.1 · ghi chú | 2026-10-31 | Sửa chữ theo QĐ 55 (Andy "ok hết"), không đổi nội dung đã duyệt: §3.4 ghi hai tệp đã tạo (ALN-043) · dòng "Bước pipeline: 2" |
