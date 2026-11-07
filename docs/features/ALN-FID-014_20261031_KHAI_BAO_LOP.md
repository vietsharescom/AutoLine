# ALN-FID-014 — Khai báo lớp: class card + prompt + anchor + gọi tên theo thuộc tính (ô James J01 "Define class — Type, anchors, prompts")
ID: ALN-FID-014 | Version: v1.7 | Status: DONE | Date: 2026-11-04
Truy vết: SRS-CS-001, SRS-CS-004, SRS-S1-005, SRS-DATA-001 | Bước pipeline: 2 · J01
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `configs/class_cards/hydro7_tu_dien.yaml` · `configs/prompts/vlm_tim_vung.yaml` · `configs/prompts/vlm_thuoc_tinh.yaml` · `configs/prompts/vlm_chon_lop.yaml` · `configs/prompts/vlm_thuoc_tinh.schema.json` · `configs/prompts/vlm_chon_lop.schema.json` · `src/autoline/declare.py` · `src/autoline/g5.py` · `tests/test_declare.py` · `tests/test_g5.py`
Dự án: AutoLine (project_id: autoline) · Backlog: **ALN-055** (FID) · **ALN-056** (code + 3 chỗ vướng) · **ALN-119** (README N1 — dùng FID này) · Căn cứ: slide 1 ô J01 · **[ALN-CONS-028 v1.2 APPROVED](../records/BO_CHOT/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md) (QĐ 59) F05, F07–F14, F29** · nháp nội dung [ALN-CONS-026](../records/consultations/ALN-CONS-026_20261031_CONSULTATION_REPORT_GPT_ZEROSHOT_TEN_NHAT_QUAN.md) §4.18.5–§4.18.6 · QĐ 19 · QĐ 8 · QĐ 27 (4) · QĐ 29 · QĐ 57 · FID-007 v1.2 · FID-013 v1.1 LG-1, LG-6

## 1. Mục tiêu (1–2 câu)
Hoàn tất ô J01: mỗi lớp có **type** (FID-007) + **class card** + **prompt** (tìm vùng, gọi tên) + **anchor** (tuỳ chọn) + **bộ luật gọi tên theo thuộc tính (G5)** — **có phiên bản, máy kiểm được, không rò** — để N1 (gọi tên trên Hydro, ALN-119) và bước 6 (VLM / model tìm vùng) chạy được mà không phải tự chế câu chữ lúc chạy.
**(v1.4 — QĐ 81, kết quả N1) CÁCH GỌI TÊN CHÍNH = M1** (GPT chọn 1 trong 7 lớp + `uncertain`, prompt `vlm_chon_lop` §3.4). [ALN-EXP-017](../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) **FAIL**: M1 macro 0,579 vs M2 0,252, Δ −0,327 [−0,394; −0,260], độ phủ M2 50,8 % → theo luật F07 đăng ký trước: **G5 (12 thuộc tính + luật → lớp) hạ cấp thành nhánh khám phá, không dùng trong phân lớp chính**; `g5.py` + prompt M2 giữ (không xoá) cho nghiên cứu; cơ chế `uncertain` của G5 không dùng tới khi đo riêng thấy có ích; 12 thuộc tính chỉ giữ khi chứng minh giá trị độc lập. Người vẫn chọn lớp cuối (SRS-S1-005). Chỉ trên Hydro — không suy cho LineVue (F07). Các mục bên dưới mô tả G5 giữ nguyên làm hồ sơ.
**G5 là GIẢ THUYẾT, không phải thành phần kiến trúc bắt buộc** (CONS-028 F07 §2.10): FID này cung cấp đủ công cụ để N1 **đo** G5 (M2) so với GPT chọn thẳng (M1); kết quả N1 quyết giữ / bỏ.

**J01 ↔ FID-014 (v1.1, CONS-029):**
| Ô James J01 | Thành phần FID-014 | Ở đâu |
|---|---|---|
| Type | 7 lớp + mức qua FID-007 (`classes.load`) | §3.1 |
| Anchors | sổ anchor theo fold + nhóm vết + `class_id`, có dòng dõi | §3.8 |
| Prompts | prompt tìm vùng + M1 / M1b / M2 + JSON Schema, có phiên bản | §3.3, §3.4 |
| Consistency | một `class_id` / tên chuẩn xuyên card · prompt M1 · schema enum · anchor (T13) | §3.2, §4 |
| Uncertainty | `uncertain` + mã lý do, không đoán lớp / mức | §3.6, FID-007 D1 |

## 2. Phạm vi — làm / không làm
**Làm:** (1) từ điển + card thuộc tính + card lớp + luật trong **một tệp YAML** có phiên bản (F07) · (2) prompt lượt 1 tìm vùng trung tính (F05) · (3) prompt lượt 2: **M2** hỏi 12 thuộc tính (F07) và **M1 / M1b** chọn 1 trong 7 + `uncertain` (F08, F29) · (4) JSON Schema đầu ra GPT cho từng prompt lượt 2 · (5) engine luật `g5.py`: thuộc tính → lớp gợi ý / `uncertain` (thứ tự cố định §3.6), bỏ phiếu 3 lượt (F14), từ điển 2 chế độ M3a / M3b (F09) · (6) quy ước ảnh lượt 2 (F12) · (7) sổ anchor theo nhóm vết + fold (F13) · (8) đầu vào khách → khai báo dự án (QĐ 19) · (9) 3 chỗ vướng `leak_guard` (ALN-056) · (10) ghi phiên bản vào request + `RUN_INFO` + `goi_ten.jsonl`.
**Không làm:** đổi taxonomy (FID-007 là nguồn duy nhất lớp + mức) · gọi tên bằng vector DINOv2 / kNN (SRS-S1-005; K10) · **chạy GPT / đo** (N1 = ALN-119, N2 = ALN-120 — README riêng, chốt tiêu chí trước) · chọn biến thể "tốt nhất" (việc của N1) · máy đo cỡ từ mask (F10 — FID-003 v1.3 / FID-000 v0.7; ở đây chỉ có T9 / T10 so thô, cờ `size_source: vlm_coarse`) · gửi ảnh khách ra ngoài (F06: khách không cho → chỉ local).

## 3. Cách làm
### 3.1 Type — dùng nguyên FID-007
`declare.py` đọc lớp + mức **chỉ qua** `classes.load()`; từ điển có lớp / mức không có trong manifest, hoặc `categories_sha256` / `levels_sha256` lệch manifest → lỗi. Không định nghĩa lớp lần thứ hai.

### 3.1b Nhãn nguồn 5 loại (v1.2 — QĐ 63, ALN-REF-014; khớp FID-007 v1.4 §3)
Mọi dòng card / thuộc tính / luật / luật cặp trong YAML mang **một** trường `nguon` ∈ `HYDRO_SOURCE` · `HYDRO_DATA` · `AUTOLINE_OPERATIONAL` · `HYPOTHESIS` · `UNRESOLVED`. Đổi nhãn cũ: **S1 → `HYDRO_SOURCE`** · **ĐO → `HYPOTHESIS`** cho tới khi ALN-126 đo lại trên box chuyên gia trong kho AutoLine (số REF-011 đo ở LVL, V2) rồi mới thành `HYDRO_DATA` · **SUY, LVL → `HYPOTHESIS`** · cặp bent ↔ spaced → **`UNRESOLVED`**. Sau ALN-126: luật Andy đặt qua bài kiểm mù → `AUTOLINE_OPERATIONAL`; không qua → `UNRESOLVED`.
**Engine dùng luật theo nhãn:** `HYDRO_SOURCE` · `HYDRO_DATA` · `AUTOLINE_OPERATIONAL` = dùng ở chế độ chạy chính · `HYPOTHESIS` = **chỉ** dùng khi chạy thí nghiệm (cờ `che_do: thi_nghiem`, vd N1 đo M2) — ghi `rule_sources` vào `goi_ten.jsonl` · `UNRESOLVED` = **không bao giờ** dùng làm luật; cặp / lớp rơi vào đó → `uncertain`, loại `chua_co_luat`.

### 3.2 Một tệp YAML: `configs/class_cards/hydro7_tu_dien.yaml` (`tu_dien_version`, sha)
Khuôn và nội dung **lấy nguyên CONS-026 §4.18.6 (a)**, sửa theo CONS-028:
| Khối | Nội dung | Gửi GPT? |
|---|---|---|
| đầu tệp | `tu_dien_id` · `tu_dien_version` · `taxonomy_id` / `taxonomy_version` · `annotation_policy_version` · `categories_sha256` · `levels_sha256` · `chuan_hoa_chu` | không |
| `thuoc_tinh` | **12 trường cố định** (F07, F14): T1 khe giữa 2 sợi kề · T2 thấy lớp sợi dưới · T3 đầu sợi đứt / sợi thò ra · T4 một sợi rời đường xoắn · T5 vật lạ phủ, sợi dưới nguyên · T6 sợi dính / kim loại chảy · T7 mặt sợi dẹt / lõm · T8 đường mảnh / rãnh dọc sợi · T9 dài / ngắn so thô theo sợi · T10 gói 1 sợi / trải nhiều sợi · **T11a** vết ngoài 7 lớp (gỉ, sơn, đổi màu…) · **T11b** vùng không phải cáp / không phải lỗi (bóng, phản xạ, cây cỏ, phụ kiện, thước). Mỗi trường: `hoi` · `gia_tri` · `look_for` · `not_this` · `unclear_when` · `nguon` (S1 / ĐO / SUY) | **có — phần duy nhất gửi ở M2** (không có tên lớp) |
| `lop` (card lớp) | 7 lớp, trường theo Andy #306: `pref_label` · `class_id` · `nhan_vi` · `dinh_nghia_lop` + nguồn · `muc_s1` (nguyên văn manifest) · `dau_hieu` · `co_dien_hinh` (ĐO, REF-011 §1) · `khong_phai_trong_lop` · `vi_du_duong` / `vi_du_am` (chỉ trỏ ảnh cho người) · `bat_dinh` · `luat` (`bat_buoc` / `bat_buoc_mot_trong` / `loai_tru` / `ho_tro`) · `lien_quan` · `nhan_thay_the` (để trống — §3.7) · `nhan_an` · `nguon` từng dòng | **không** (cho người + engine) |
| `luat_cap` | 7 cặp REF-011 §2: crushed ↔ long scratch theo T9 [ĐO] · spaced ↔ crushed theo T9 [ĐO] · deposit ↔ long scratch theo T9 [ĐO] · broken ↔ crushed theo T10 [ĐO] · broken ↔ bent theo T3 [SUY] · deposit ↔ welded theo T6 [SUY] · **bent ↔ spaced luôn `uncertain`** (không có luật chuyên gia) | không |
| từ điển | `tu_mo_ho` (trỏ **tập** ứng viên, không ép lớp) · `tu_chung_chung` · `ngoai_pham_vi` · `phu_dinh` · `nguong_xep_tu` | không |
| `lich_su` | mỗi lần đổi một dòng | không |

**Luật viết card (K18, F07):** mọi câu có nhãn `nguon`; **không gọi định nghĩa dự án viết là "định nghĩa chính thức của Hydro"** — chỉ `muc_s1` là nguyên văn S1. Mọi luật thuộc tính → lớp là **giả thuyết tới khi N1 đo**; ngưỡng cỡ (T9: short ≈ ≤ 5 sợi · long ≈ ≥ 10 sợi; K21) chỉ là **ngưỡng ứng viên**, không thành luật cứng ngoài engine này.
Sửa bất kỳ dòng nào mà không tăng `tu_dien_version` → test đỏ (sha nội dung ghi trong tệp khoá cạnh YAML).

### 3.3 Prompt lượt 1 — tìm vùng (`configs/prompts/vlm_tim_vung.yaml`, F05)
- Mẫu `{system, user}` + `sha256` đúng dạng `leak_guard.build_request`; chỗ trống duy nhất `{image_id}` (mã mờ, FID-013 LG-1). Thêm câu → `prompt_version` mới.
- Nội dung bắt buộc (F05): quét cáp **từ đầu đến cuối** · liệt kê **mọi** vết nhìn thấy **kể cả nhỏ / nhẹ** · **không giới hạn số** · **không tên lớp** · **không bỏ ứng viên vì chưa rõ loại** · giữ "Only consider the cable itself; ignore the background, clamps, bolts and support hardware". **Cấm:** "may need repair", "natural wear … NOT defects", mọi câu tự hạn chế (A6).
- Bản đầu (`vlm_tim_vung` v1.0.0):
  > You are inspecting one image of an overhead power cable. Only consider the cable itself; ignore the background, clamps, bolts and support hardware. Scan the cable from one end to the other and list every visible defect region, including small or light ones. Do not limit the number of regions. Do not name defect types. Keep a region even if you are not sure what kind of defect it is. Return JSON only: {"regions": [{"box_2d": [x1, y1, x2, y2], "note": "<= 5 words"}]}.
- Biến thể của N2 (nguyên khung · ×1 · ×2 · ×3 · **T2: card lớp trong prompt tìm vùng** — đối chứng · prompt cũ) = **mục riêng trong cùng tệp**, mỗi mục một `prompt_version`; FID này chỉ khoá chữ, N2 chọn.

### 3.4 Prompt lượt 2 — gọi tên (3 biến thể cho N1, F08, F29)
| Mã N1 | Tệp | Gửi gì | Đầu ra (JSON Schema, enum) |
|---|---|---|---|
| **M2** (so sánh chính) | `vlm_thuoc_tinh.yaml` + `vlm_thuoc_tinh.schema.json` | 12 câu `thuoc_tinh.hoi` + `look_for` / `not_this` / `unclear_when`; **không có tên lớp** | `attributes` 12 trường · `evidence` ≤ 80 ký tự · `free_text` ≤ 80 ký tự; T1–T8, T11a, T11b ∈ {yes, no, unclear} · T9 ∈ {short, long, unclear} · T10 ∈ {one, several, unclear}; thuộc tính đứng **trước** `free_text` |
| **M1** (so sánh chính) | `vlm_chon_lop.yaml` + `vlm_chon_lop.schema.json` | 7 tên lớp + `uncertain` + định nghĩa ngắn (≤ 3 dòng / lớp, tiếng Anh, từ `muc_s1` + dấu hiệu phân biệt) | `label` ∈ 7 lớp ∪ {`uncertain`} · `evidence` ≤ 80 |
| **M1b** (khám phá) | `vlm_chon_lop.yaml` mục `m1b` | như M1 + 12 câu thuộc tính cùng lượt | `label` + `attributes` |
- `additionalProperties: false` mọi tầng; giá trị ngoài enum → `status: error` (gọi lại 1 lần, vẫn sai → `error`, đếm riêng, không vào chỉ số gọi tên).
- **`confidence` của GPT không dùng trong luật** (F11) — nếu API trả thì chỉ lưu.
- M0 (luôn đoán lớp đông nhất) không cần prompt — engine tính từ phân bố phần train của fold.

### 3.5 Ảnh gửi lượt 2 (F12)
Gửi **2 ảnh**: (1) ảnh gốc thu nhỏ có **khung** vẽ quanh vùng hỏi · (2) crop vùng có lề ngữ cảnh. Khung vẽ **ngoài** vùng (viền ngoài box + lề), không che pixel cần nhìn. Lưu: kích thước ảnh gốc, ảnh thu nhỏ, crop, lề, độ dày khung, phép biến đổi toạ độ (dùng `prep.tile_to_image` / `image_to_tile`, FID-005). Cùng crop cho M1 / M1b / M2 (F08: cùng crop, fold, anchor, điều kiện).

### 3.6 Engine `g5.py` — thứ tự chạy cố định (CONS-026 §4.18.6 (b), sửa T11 theo F07)
| Bước | Làm gì | Kết quả |
|---|---|---|
| 0 | Kiểm JSON theo schema | sai → `error` |
| 1 | **T11b = yes** và không thuộc tính lỗi nào (T1–T8) `yes` → `not_defect` · **T11a = yes** và không thuộc tính lỗi nào `yes` → `out_of_scope` (vết ngoài 7 lớp — ghi để xét lớp mới, EXP-009) · T11a / T11b = yes **và** có thuộc tính lỗi `yes` → `uncertain`, `thuoc_tinh_xung_dot` | |
| 2 | Lớp có `bat_buoc` / `bat_buoc_mot_trong` thoả (`unclear` = không thoả) | ứng viên |
| 3 | Bỏ lớp bị `loai_tru` — chỉ khi chắc sang lớp khác; **cặp có luật thì không loại trừ, để bước 4** | ứng viên còn lại |
| 4 | 0 ứng viên → **(v1.2, khớp FID-007 v1.4 P0.3)** nếu có lớp **sẽ thoả khi các thuộc tính đang `unclear` là yes** → `uncertain`, **`thieu_thong_tin`**; nếu mọi thuộc tính cần xét đã quan sát (yes / no) → `uncertain`, `khong_dau_hieu` · 1 → lớp đó · ≥ 2 → `luat_cap` từng đôi; không phân xử được → `uncertain`, `luat_cap_chua_co` / `thuoc_tinh_xung_dot` | |
| 5 | Từ điển trên `free_text` (sau `chuan_hoa_chu`) — **chỉ ở M3a / M3b** (F09): **M3a phủ quyết** (nhãn thay thế trỏ lớp khác → `uncertain`, `tu_dien_phu_quyet`; phủ định → `uncertain`, `phu_dinh`) · **M3b phải trùng** (lớp luật phải nằm trong tập từ điển trỏ tới, không → `uncertain`) · từ lạ / chung chung → **không tác động** · từ điển chỉ áp trên từ **đã xác minh** | |
| 6 | **3 lượt** cùng crop (F14): "lệch" = cùng trường khác giá trị giữa 2 lượt, **`unclear` ≠ yes / no tính là lệch**, trên **12 trường**. **≥ 3 / 12 trường lệch giữa bất kỳ 2 lượt → `uncertain`, `phieu_lech` ngay**; không → đa số ≥ 2 / 3 **từng trường** rồi chạy lại bước 1–5 trên thuộc tính đa số. Báo riêng biến thiên giữa lượt và nhất quán qua khung kề (K20). Ngưỡng 3 / 12 + cách đếm **đăng ký trước N1**, không dò lại sau khi thấy kết quả | `suggested_class` |
| 7 | Ghi `goi_ten.jsonl` | |
`suggested_class` chỉ là **gợi ý**; người chọn lớp cuối (SRS-S1-005). Mức (light / important…) **không** do engine đoán — FID-007 C5.
**(v1.2) Mỗi bản ghi `uncertain` / `out_of_scope` / `not_defect` mang 3 trường FID-007 D1b:** `uncertainty_type` (`may` · `chua_co_luat` · `ngoai_pham_vi`) · `uncertainty_reason` (danh sách đóng 13 mã) · `uncertainty_source` (`g5` + `tu_dien_version` + `prompt_version` + model). Khi đưa vào CVAT, cả bản ghi máy giữ nguyên ở `de_xuat_may` — người chốt ghi trường riêng (FID-007 D1b (6)).
**Mã `status`:** `suggested` · `uncertain` · `out_of_scope` · `not_defect` · `error`. **Mã `uncertainty_reason` mới** (`khong_dau_hieu`, `thuoc_tinh_xung_dot`, `luat_cap_chua_co`, `tu_dien_phu_quyet`, `phieu_lech`, `phu_dinh`) **phải thêm vào hợp đồng D1 của FID-007** (đang có `khong_do_duoc`, `dung_ranh_gioi`, `dinh_tinh_khong_ro` cho mức) → FID-007 v1.3 (backlog mục H, CONS-028).

### 3.7 Từ điển — lập + khoá (F09, CONS-026 §4.18.4)
`nhan_thay_the` để **trống** ở `tu_dien_version 0.1.0`. Điền chỉ từ `free_text` của **phần train của fold** (không fold chấm, không 2 video LineVue cách ly); ngưỡng xếp từ `nguong_xep_tu` (n ≥ 3, một lớp ≥ 80 % → nhãn thay thế; nhiều lớp ≥ 20 % → từ mơ hồ). Từ điển dựng từ fold đang chấm → chặn. Mỗi lần điền = version mới + sha.

### 3.8 Anchor (F13)
- Chỉ ở **lượt 2**; N1 so **0 vs 3 ảnh / lớp**. Mặc định 0 (QĐ 29).
- 3 ảnh / lớp lấy từ **3 nhóm vết khác nhau** ở **phần train của fold** (không fold chấm, không `new_inspection_09` / `_14` hay dẫn xuất, không ảnh cách ly, không ô bảng mẫu REF-011 `audience: human`). Mỗi anchor: `ANCHOR_KEYS` + **`class_id` (bắt buộc, v1.1 — phải có trong manifest FID-007)** + `permitted_use: model_anchor` + **mã nhóm vết + lý do chọn**. `check_anchors` chặn, tra video + fold từ inventory + tệp chia khoá, không tin trường tự ghi.
- **Thứ tự dùng anchor** (Andy #308): 1 tham chiếu cho người · 2 SAM 3 exemplar (N7, sau) · 3 ảnh mẫu lượt 2 GPT · 4 embedding DINOv2 chỉ làm mốc · 5 open-vocab. Không gọi tên bằng kNN (K10).

### 3.9 Đầu vào khách → khai báo dự án (QĐ 19, giữ v0.1)
Lưu nguyên văn vào `configs/projects/<project>.project.yaml` mục `khach:` — **hồ sơ, không phải cấu hình chạy**. Người chọn bộ lớp + mẫu prompt đã khoá, ghi lý do. Chữ khách **không** vào prompt, **không** đổi taxonomy; lớp ngoài taxonomy → `ngoai_taxonomy`, báo Andy.

### 3.10 Ba chỗ vướng `leak_guard` (ALN-056, giữ v0.1)
1. `check_anchors` đọc tệp chia `{"videos", "image_fold"}` — chưa khớp tệp khoá thật `projects/autoline/split/` (FID-001) → thêm bộ đọc tệp khoá thật, test trên tệp Hydro thật.
2. `build_request` chỉ nhận **một** ảnh → thêm danh sách ảnh (ảnh thu nhỏ có khung + crop + anchor), mỗi ảnh mã mờ riêng, cùng luật bất biến.
3. Request + `RUN_INFO` thêm `tu_dien_version`, `prompt_version`, `schema_sha256`, `anchor_set_version`.

### 3.12 (v1.3) Card có bằng chứng → engine (ALN-RPT-009 v1.2 §5.1, QĐ 74–75; ALN-REF-015)
Thay hàng **"bent ↔ spaced luôn `uncertain`"** của §3.2 `luat_cap`. Luật Andy viết bằng lời nhìn ảnh; engine dùng qua thuộc tính có sẵn (T1 khe giữa 2 sợi kề · T3 đầu sợi đứt / sợi thò ra · T4 một sợi rời đường xoắn · T6 sợi dính / kim loại chảy) — **ánh xạ do Claude đề xuất, Andy duyệt ở câu 7**:
| Cặp | Luật (lời Andy) | Ánh xạ thuộc tính | `nguon` |
|---|---|---|---|
| bent ↔ spaced | H-01: sợi cong / gập tại khe → bent; khe giữa sợi song song → spaced | T4 = yes → bent · T1 = yes và T4 = no → spaced · T4 = unclear → `uncertain` (`thieu_thong_tin`) | `AUTOLINE_OPERATIONAL` |
| spaced ↔ broken | H-04: sợi cắt / đứt / biến dạng (kể cả lòi ra ngoài cáp) → broken; sợi nguyên, khe song song → spaced | T3 = yes → broken · T1 = yes và T3 = no → spaced · T3 = unclear → `uncertain` | `AUTOLINE_OPERATIONAL` |
| spaced ↔ welded | H-03 v2: sợi chảy / rỗ / đứt do hàn → welded; chỉ khe song song → spaced | T6 = yes → welded · T1 = yes và T6 = no → spaced · T6 = unclear → `uncertain` | `AUTOLINE_OPERATIONAL` |
| deposit ↔ welded | H-02 v1 / v2 INCONCLUSIVE; v3 `HYPOTHESIS` | luôn `uncertain`, `luat_cap_chua_co` (chạy chính) | `UNRESOLVED` |
| 17 cặp còn lại | luật cũ Phụ lục A (T9, T10, T3…) | giữ, chỉ chạy `che_do: thi_nghiem` | `HYPOTHESIS` |
Card lớp (`dinh_nghia_lop`, `dau_hieu`, `khong_phai_trong_lop`, `lien_quan`, `bat_dinh`, `muc_s1`) lấy **nguyên** RPT-009 §5.1 + ALN-REF-015 §3, giữ nhãn nguồn từng dòng; mọi mức đo bằng box `UNRESOLVED` (engine không đoán mức — FID-007 C5, giữ). Prompt M1 (§3.4) dùng `dinh_nghia_lop` này (tiếng Anh, ≤ 3 dòng / lớp).

### 3.13 Đề xuất v1.5 — **DRAFT, chờ Andy duyệt** (QĐ 119 · CONS-044 D12.2 / D12.5d / D12.6 · gộp ALN-129): bảng định nghĩa lớp + cặp dễ nhầm · schema lớp điền sẵn
v1.4 (§3.1–§3.12) **vẫn hiệu lực**; mục này thêm phần cần cho **máy điền sẵn lớp** (QĐ 119). G5 / M2 thuộc tính giữ vai khám phá (EXP-017 FAIL) — **không** dùng làm đường gán lớp chính.

**(a) Bảng định nghĩa lớp — `configs/class_cards/hydro7_bang_lop.yaml` (mới, có phiên bản + sha)**
Mỗi lớp 6 trường; **định nghĩa lấy từ FID-007 / thẻ lớp `hydro7_tu_dien` + luật vẽ** (nhãn nguồn §3.1b) — **không** dùng định nghĩa AI tự diễn giải (GPT vòng 1 dòng 129–130 không nhận):
| Trường | Nội dung | Nguồn |
|---|---|---|
| `dinh_nghia` | câu định nghĩa hiện hành | FID-007 / `hydro7_tu_dien` (nhãn nguồn giữ nguyên) |
| `dau_hieu_nhan` | dấu hiệu nhìn thấy để nhận lớp | thẻ lớp + luật vẽ FID-007 §3.2 |
| `dau_hieu_loai_tru` | dấu hiệu **không** phải lớp này | danh sách loại trừ prompt v2.3 · luật vẽ |
| `vi_du_duong` | 3–5 crop LineVue đã kiểm (pilot / lô Stage 1 — **không** gold) | `nhan_da_kiem.json` (FID-009) |
| `vi_du_de_nham` | crop của lớp dễ nhầm kèm lý do | `mau_kho_lop.json` (FID-009) |
| `cap_de_nham` | danh sách lớp hay nhầm với lớp này | bảng (b) |
**Andy chốt nội dung** (không có chuyên gia); bản đầu chỉ có ví dụ 4 lớp có trong pilot (crushed · long scratch · deposit · welded); 3 lớp còn lại ví dụ Hydro (chỉ cho người, REF-011).

**(b) Cặp dễ nhầm (ưu tiên)**
| Cặp | Bằng chứng | Cách xử lý khi gợi ý |
|---|---|---|
| **crushed ↔ long scratch** | T11: crushed 0 / 33, 25 → long scratch · CIGRE xếp chung "hư bề mặt" (CONS-033) | 2 ứng viên + cảnh báo lớp cha "hư bề mặt" (nhóm hiển thị, **không** gộp taxonomy) |
| **bent ↔ spaced** | EXP-017 Hydro: bent 2 / 15 | 2 ứng viên + cờ |
| **crushed ↔ broken** | ALN-129 (bài kiểm mù crushed ↔ broken, 17 crushed + 7 broken chưa xem) | 2 ứng viên + cờ; ALN-129 làm bằng chứng |
| deposit ↔ bẩn / vết đổi màu (không phải lớp) | danh sách loại trừ v2.3 · GPT vòng 3 | bộ xác minh (EXP-032) xử lý trước khi gán lớp |
Nhóm hiển thị (chỉ giao diện / báo cáo, GPT vòng 2 — có điều kiện EXP-029 ma trận nhầm): **cấu trúc sợi** (broken · welded · bent · spaced) · **hư bề mặt** (long scratch · crushed) · **bám** (deposit).

**(c) Schema lớp điền sẵn (dùng ở FID-009 / FID-010)**
```
lop: {ai_class, ai_alternative_classes: [..], ai_confidence, ky_thuat: "K1|K2|K3|K4|ket_hop",
      muc: "L1|L2|L3|kiem_ky", nhom_hien_thi, ly_do_uncertain?}
      → người: {final_class, class_approved: true|false}
```
`ai_confidence` **theo kỹ thuật, không so thẳng giữa kỹ thuật**: K1 = tỉ lệ phiếu 3 lượt GPT · K2 = tỉ lệ phiếu kNN × độ gần · K3 = điểm detector · K4 = xác suất CLIP; ngưỡng hiệu chỉnh **theo lớp** (FID-000 v0.7 N5 ECE / N6).

**(d) Ngân hàng mẫu K2 (kNN)** — `runs/ngan_hang_lop/` có phiên bản: chỉ crop từ **nhãn đã người kiểm**; loại ảnh cùng cụm gold (FID-013); mỗi lô Stage 1 thêm mẫu mới → phiên bản mới (sha); ghi dòng dõi crop → ảnh → lượt quay.

**Tiêu chí (thêm vào §4):** T-B1 bảng lớp đủ 6 trường cho 7 lớp (ví dụ LineVue cho lớp có) · T-B2 không trường nào lấy từ gold E3 · T-B3 schema (c) có validator + test · T-B4 ngân hàng mẫu bỏ ảnh cụm gold (canary) · T-B5 Andy duyệt nội dung bảng.

### 3.14 Quy ước vẽ box LineVue — **APPROVED, QĐ 133** (v1.6)
Nguồn: [QĐ 133](../records/source/20261104_andy_aln_qd133_quy_uoc_ve_box.md). Căn cứ: nhãn chuyên gia Hydro 3.864 box (bài báo không có luật chữ) đo ở [ALN-EXP-034](../../experiments/ALN-EXP-034_20261104_VET_DAI_Q4/README.md) v1.1 §4.4. Áp từ **lô nhãn mới** (Stage 1 lô sau L01); không vẽ lại E3 · Q4 · pilot · E2 · L01.
| # | Luật | Vì sao (số đo) |
|---|---|---|
| Q1 | Long scratch / crushed kéo dài: **1 box cho 1 vùng vết liền mạch**; đoạn cách nhau **≤ 0,5 bề rộng sợi** → gộp 1 box; xa hơn → box riêng **[QĐ 164 — 07/11: từ "≤ 1 sợi"; ALN-EXP-044: 0,5 sợi giảm 17 % thao tác, giữ recall; 1 sợi nối nhầm vết khác. Bề rộng sợi theo loại cáp LineVue: A 69 · B 56 · C 44 px — `experiments/ALN-EXP-044…/soi_px.json`]** | Hydro long scratch chỉ 2 % (khung, vết) có > 1 box; ảnh: 1 box trùm nhiều đoạn xước rời |
| Q2 | **Chỉ xoay box khi vết xiên rõ** so với sợi (box thẳng sẽ chứa > ~2 lần diện tích vết); còn lại box thẳng | Hydro: 94 % long scratch lệch ≤ 5° (trung vị 1,4°); Andy cũ xoay 22–48 % box |
| Q3 | **Không 2 box cho 1 vết cùng lớp** (không lồng, không box xiên dưới box vuông); 2 lớp trên 1 vết → 2 box, mỗi box 1 lớp | Hydro: 62 / 71 cặp lồng nhau là cùng vết **khác lớp** |
| Q4 | Broken / welded nhiều phần rời → mỗi phần 1 box | Hydro broken 6 % · nhiều box / vết theo phần |
| Q5 | **crushed trên LineVue (QĐ 138):** chỉ gán crushed khi sợi **bị dập, ép dẹp / lõm** rõ (định nghĩa Hydro S1); **lỗ nhỏ / vết xước** → **long scratch**. Cáp LineVue sợi bản rộng → crushed thật rất hiếm | GPT M1 gọi 25 / 33 crushed pilot là long scratch; 1 ngưỡng tỉ lệ cạnh chỉ tách 65–71 % (CONS-046) |
Bộ nhãn mới ghi `quy_uoc_ve: QD133` (data_sources.yaml). Số chẩn đoán C2 (độ phủ vết dài) báo cạnh R @ 0,5 để so được cũ – mới. Tác động lên precision (Andy: "sẽ ảnh hưởng nhiều") = giả thuyết, đo riêng.
### 3.11 Đầu ra
`declare.load_project()` → `{taxonomy, tu_dien, prompts{tim_vung, m1, m1b, m2}, schemas, anchor_set | None, versions}`. `g5.decide(outputs_3_luot, tu_dien, mode)` → bản ghi `goi_ten.jsonl` (trường: CONS-026 §4.18.6 (d) + `attributes` 12 trường + `size_source: vlm_coarse` + `variant` M1 / M1b / M2 / M3a / M3b).

## 4. Tiêu chí đạt (chốt TRƯỚC khi code)
| # | Tiêu chí | Cách đo | Mức |
|---|---|---|---|
| T1 | Từ điển đủ 7 lớp; lớp / mức + 2 sha trùng manifest FID-007; `muc_s1` trùng nguyên văn `dinh_nghia_s1` | test qua `classes.load` | P0 |
| T2 | Lớp / mức lạ, thiếu lớp, sửa dòng không tăng version → lỗi | canary | P0 |
| T3 | Prompt tìm vùng = chuỗi khoá (snapshot), sha khớp; có đủ 6 ý bắt buộc F05; không câu cấm; không tên lớp; không `#` | snapshot + canary | P0 |
| T4 | Request qua `build_request` + `check_request` + `check_text`: không tên tệp / thư mục / nhãn (R16, R17) | test + canary | P0 |
| T5 | Schema: 12 trường bắt buộc, enum đúng, `additionalProperties: false`; giá trị ngoài enum → `error`; M2 không có trường lớp | test | P0 |
| T6 | Engine theo đúng thứ tự §3.6: 3 ví dụ CONS-026 §4.18.6 (e) ra đúng kết quả · **(v1.3) 3 luật cặp §3.12 đúng ánh xạ; deposit ↔ welded luôn `uncertain`** · T11a / T11b đúng nhánh · đổi thứ tự trường JSON không đổi kết quả · `confidence` không ảnh hưởng | test | P0 |
| T7 | Bỏ phiếu: ≥ 3 / 12 trường lệch → `uncertain`; `unclear` vs yes tính lệch; 2 / 3 từng trường | test | P0 |
| T8 | Từ điển: từ lạ không đổi kết quả · từ mơ hồ không ép lớp · M3a / M3b khác nhau đúng §3.6 · dựng từ fold đang chấm → chặn | canary | P0 |
| T9 | Anchor: thiếu trường · video gold · fold đang chấm · `audience: human` · thiếu `permitted_use` · thiếu mã nhóm vết · 3 anchor cùng nhóm vết → chặn | canary + bộ đọc tệp khoá thật | P0 |
| T10 | Phiên bản (`tu_dien_version`, `prompt_version`, `schema_sha256`, `anchor_set_version`) có trong request + `RUN_INFO` + `goi_ten.jsonl` | test | P0 |
| T11 | Chữ khách không vào prompt; lớp khách ngoài taxonomy → `ngoai_taxonomy` | canary | P0 |
| T14 | (v1.2) Mọi dòng luật có `nguon` hợp lệ (5 nhãn) · luật `UNRESOLVED` không bao giờ được engine dùng · luật `HYPOTHESIS` chỉ chạy khi `che_do: thi_nghiem` · `unclear` ở thuộc tính bắt buộc → `thieu_thong_tin`, không `khong_dau_hieu` · bản ghi bất định có đủ 3 trường D1b | canary: luật thiếu `nguon` · bật luật `UNRESOLVED` · chạy chính dùng luật `HYPOTHESIS` · T5 = unclear ở deposit | P0 |
| T13 | (v1.1) **Nhất quán `class_id` / tên lớp** giữa card · danh sách lớp prompt M1 / M1b · enum schema `vlm_chon_lop` · bản ghi anchor — tất cả trùng manifest FID-007; lệch bất kỳ chỗ nào → lỗi | test + canary (đổi tên 1 lớp trong prompt M1 · anchor `class_id` 9 · anchor `class_id` khác lớp của nhóm vết) | P0 |
| T12 | Andy đọc 7 card lớp + 12 câu thuộc tính và xác nhận **không thêm chữ ngoài nguồn** (không phải xác nhận "đúng chuyên gia" — QĐ 57 không có chuyên gia) | Andy xác nhận | P0 |
**FID DONE** khi T1–T14 đạt. **Không đo chất lượng gọi tên ở FID này** — N1 (ALN-119) đo M2 vs M1 theo luật quyết định F07 / F29 (PASS · INCONCLUSIVE · FAIL), README chép nguyên văn luật trước khi chạy.

## 5. Test / phép đo
`tests/test_declare.py` + `tests/test_g5.py` (test đỏ trước) — canary CONS-026 §4.18.6 (f) + v0.1 §5: lớp lạ trong từ điển · sửa 1 dòng không đổi version · GPT trả ngoài enum · từ lạ không đổi kết quả · từ mơ hồ không ép lớp · bent ↔ spaced luôn `uncertain` · T11a = yes + T3 = yes → `uncertain` · T11b = yes + không dấu hiệu → `not_defect` · đổi thứ tự trường · từ điển từ fold chấm · prompt thêm "may need repair" · prompt bỏ "Only consider the cable itself" · prompt có tên lớp (lượt 1) · chữ khách chứa `val_anomaly_x.jpg` · anchor từ `new_inspection_09` · anchor cùng fold chấm · 3 anchor cùng nhóm vết · request thiếu `prompt_version`. Phá thử: mỗi luật tắt → ≥ 1 test đỏ. Kết quả ghi ALN-055 / ALN-056.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Duyệt nội dung v0.2 = CONS-028 F05, F07–F14 + nháp CONS-026 §4.18.6, chỉ sửa: tách T11 thành T11a / T11b (12 trường), thêm M1 / M1b, F12, F13 nhóm vết, F14 3 / 12?** **Khuyến nghị: duyệt.**
2. **Nhánh T11 (§3.6 bước 1): T11a (vết ngoài 7 lớp) → `out_of_scope`; T11b (không phải cáp / không phải lỗi) → `not_defect` (mã `status` mới); có kèm dấu hiệu lỗi → `uncertain`?** CONS-028 chỉ tách T11, chưa nói kết quả mỗi nhánh — đây là đề xuất của Claude. **Khuyến nghị: duyệt** (2 nhánh có hậu quả khác: T11a có thể là lớp mới, T11b là nhiễu).
3. **6 mã `uncertainty_reason` mới thêm vào FID-007 D1 qua FID-007 v1.3 (mục H)?** **Khuyến nghị: có**, viết FID-007 v1.3 ngay sau khi duyệt FID này (cùng bước 2).
4. **Giữ v0.1: chữ khách chỉ lưu hồ sơ · anchor Hydro theo fold · tiếng Anh cho bản model, Việt + Anh cho bản người?** **Khuyến nghị: có.**
5. ~~(v0.1) VLM chỉ tìm vùng, không gọi tên~~ — **thay bởi CONS-028 F07 / F29**: gọi tên bằng VLM là đối tượng đo của N1 (M1, M2), không mặc định; người chọn lớp cuối (SRS-S1-005).
6. **(v1.2) Duyệt 3 sửa:** (a) 5 nhãn nguồn + quy tắc engine dùng luật theo nhãn (§3.1b) · (b) `thieu_thong_tin` tách khỏi `khong_dau_hieu` (§3.6 bước 4) · (c) bản ghi bất định mang 3 trường D1b + `de_xuat_may` khi vào CVAT? **Khuyến nghị: duyệt** — chỉ làm FID-014 khớp FID-007 v1.4 (QĐ 64) và QĐ 63, không đổi kiến trúc.

7. **(v1.3) Đưa card RPT-009 v1.2 vào engine theo §3.12:** 3 luật cặp `AUTOLINE_OPERATIONAL` (H-01, H-03 v2, H-04) qua ánh xạ T1 / T3 / T4 / T6 · deposit ↔ welded `UNRESOLVED` · card lớp lấy nguyên RPT-009 §5.1 + REF-015 · T6 sửa theo? **Khuyến nghị: duyệt** — không đổi kiến trúc, chỉ thay 1 hàng `luat_cap` + thêm 2 hàng có bằng chứng.

Rủi ro: luật thuộc tính chủ yếu SUY / ĐO trên Hydro → có thể sai trên LineVue (kết quả N1 **không** suy cho LineVue — F07) · GPT có thể trả `unclear` nhiều → độ phủ thấp (đo ở N1) · 3 lượt nhân 3 chi phí (README N1 ghi USD / ảnh, USD / vết) · từ điển rỗng ở 0.1.0 nên M3a / M3b chỉ có ý nghĩa sau khi thu từ trên fold train.
Bài học áp dụng: `ALN-REF-008 BH-P5` (snapshot prompt) · `BH-X5` · `BH-TOP5` · CA-017 (bám thứ tự bước — FID này là việc bước 2).

**Kết quả (QĐ 76, Andy #492 "ok"):** câu 7 duyệt → **v1.3 APPROVED**. [Nguồn](../records/source/20261101_andy_aln_qd76_duyet_fid014_v13.md)

**Kết quả (QĐ 65, Andy #408 "duyệt FID-014 v1.2"):** câu 6 duyệt → **v1.2 APPROVED**. [Nguồn](../records/source/20261101_andy_aln_qd65_duyet_fid014_v12.md)

**Kết quả (QĐ 61, Andy #389–#390):** v1.1 APPROVED — 3 sửa CONS-029 §4. [Nguồn](../records/source/20261101_andy_aln_qd61_duyet_fid014_v11.md)

**Kết quả (QĐ 60, Andy #387 "approve"):** 5 / 5 câu duyệt theo khuyến nghị → **v1.0 APPROVED**. Duyệt không chờ GPT kiểm Phụ lục B. [Nguồn](../records/source/20261101_andy_aln_qd60_duyet_fid014.md)

## Phụ lục A — Nội dung khoá (để tệp này tự đủ; nguồn CONS-026 §4.18.6, sửa 12 trường theo CONS-028 F07 / F14)
Nguồn mọi số / chữ: `configs/taxonomy/hydro7_manifest.yaml` (S1 nguyên văn) · `ALN-REF-011/huong_dan_phan_biet.html` §1 (ĐO: dài × cao theo bề rộng sợi, trung vị, số lỗi) · §2 (7 cặp). Nhãn `nguon`: S1 = nguyên văn chuyên gia · ĐO = đo trên box chuyên gia Hydro · SUY = Claude suy, chưa đo · LVL = gợi ý từ dự án trước.

**A.1 Card thuộc tính — phần DUY NHẤT gửi GPT ở M2 (không tên lớp). `unclear` = "không thoả" khi xét luật bắt buộc.**
| Trường | Câu hỏi (gửi GPT) | Giá trị | Look for / not this / unclear when | Nguồn |
|---|---|---|---|---|
| T1_gap | Is there a gap opening between two adjacent strands? | yes · no · unclear | two neighbouring strands pulled apart, strands stay roughly straight / the normal dark seam between strands / the seam only looks slightly wider | SUY |
| T2_lower_layer | Through that gap, is a lower layer of strands visible? | yes · no · unclear | a second layer of strands seen inside the gap / shadow inside the seam / lighting hides the bottom of the gap | S1 (spaced important) |
| T3_cut_end | Is there a cut strand end, or a piece of strand outside the cable surface? | yes · no · unclear | a clean cut across one strand, or a strand piece lifted out of the cable outline / glare spot, image border, clamp edge / the end is out of focus | S1 (broken complete / extracted) |
| T4_off_path | Does one continuous strand leave its normal helical path (bulge or kink)? | yes · no · unclear | a long section of one strand pushed out of the lay, no cut / perspective curvature of the whole cable / only the outline changes | S1 (bent) |
| T5_material_on_top | Is there foreign material lying on top of the strands, with strand shape intact underneath? | yes · no · unclear | a patch on the surface, strand edges still visible around it / dirt on the background, reflection / cannot tell on top vs fused | SUY |
| T6_fused | Are strands merged together or is there melted / beaded metal? | yes · no · unclear | strands lose their outline and join, melted look / a deposit sitting on top / strands still identifiable | S1 (welded partial) |
| T7_flattened | Is the strand surface flattened or dented (shape deformed)? | yes · no · unclear | strand looks pressed flat or dented / clamp shadow, colour change only / only the colour changes | SUY |
| T8_groove_along | Is there a thin line or groove running along the strand direction? | yes · no · unclear | thin mark parallel to the strand / normal edge highlight, seam between strands / the mark is very short | SUY |
| T9_extent | How long is the damage along the cable, compared with the width of one strand? | short · long · unclear | short ≈ up to about 5 strand widths · long ≈ 10 or more · between → unclear | ĐO (crushed p75 light 4,2 sợi ↔ long scratch p25 light 12,6 sợi) |
| T10_span | Is the damage confined to one strand, or does it span several strands? | one · several · unclear | — | ĐO (broken 1,7–1,8 × 1,3–1,7 sợi · crushed 2,4–3,6 × 2,6–3,9) |
| **T11a_other_mark** | Is this region only a surface mark outside strand damage — rust colour, paint or discolouration — with no deformation, cut, gap or deposit? | yes · no · unclear | colour / paint change on intact strands / dark seam, shadow / cannot tell colour change from damage | QĐ 18 + FID-007 A2 (**mới v0.2**) |
| **T11b_not_cable_damage** | Is this region not cable damage at all — shadow, reflection, vegetation, hardware (clamp, bolt), ruler or background? | yes · no · unclear | object or light effect, cable intact / — / region half on cable, half on object | QĐ 18 + FID-007 A2 (**mới v0.2**) |

**A.2 Card lớp + luật (chỉ cho người + engine, KHÔNG gửi GPT).** `muc_s1` = nguyên văn manifest; cỡ điển hình = [dài, cao (bề rộng sợi), số lỗi] trung vị.
| class_id · lớp | `muc_s1` (nguyên văn) | Cỡ điển hình (ĐO) | Luật |
|---|---|---|---|
| 1 broken strand | partial: The strand is modified but still connected. · complete: The strand is completely cut but still in place. · extracted: The strand is cut; part of it is seen outside of the cable. | partial 1,8 × 1,7 (12) · complete 1,7 × 1,3 (9) · extracted 13,9 × 1,6 (15) | **một trong:** {T10 one + T3 yes} · {T10 one + T7 yes} · {T10 one + T4 yes} · **loại trừ:** T10 several · T6 yes |
| 2 welded strand | superficial: Each strand is identifiable. · partial: Strands are fused together. · deep: A strand is completely disconnected by the fusion. | 4,4 × 2,4 (6) · 4,9 × 3,6 (7) · 4,6 × 3,0 (7) | **bắt buộc:** T6 yes · ghi chú: 15 / 17 nhóm welded đi kèm lớp khác (FID-007 D2) |
| 3 bent strand | light: Distortion smaller than the width of a strand. · important: Distortion bigger than the width of a strand. | 10,3 × 2,5 (15) · 10,6 × 2,7 (1 — không đại diện) | **bắt buộc:** T4 yes + T3 no · không loại trừ theo T1 (để luật cặp bent ↔ spaced) |
| 4 long scratch | light: Scratch width smaller than 1/3 of a strand width. · important: Scratch width bigger than 1/3 of a strand width. | 18,8 × 1,7 (20) · 23,1 × 5,1 (7) | **bắt buộc:** T8 yes + T9 long |
| 5 crushed | light: Crushed part is smaller than the width of a strand. · important: Crushed part is bigger than the width of a strand. | 2,4 × 2,6 (24) · 3,6 × 3,9 (7) | **bắt buộc:** T7 yes + T9 short + T10 several |
| 6 spaced strand | light: Slightly spaced, the next layer of strands cannot be seen. · important: Next layer of strands can be seen. | 13,2 × 3,4 (74) · 22,3 × 9,1 (22) | **bắt buộc:** T1 yes · hỗ trợ: T9 long · T2 yes (gợi ý mức important cho người) · không loại trừ theo T4 |
| 7 deposit | light: Deposit is smaller than the width of a strand. · important: Deposit is bigger than the width of a strand. | 5,7 × 2,5 (32) · 5,7 × 3,8 (18) | **bắt buộc:** T5 yes + T6 no · hỗ trợ: T9 short |
Card lớp đầy đủ trong YAML còn: `nhan_vi`, `dinh_nghia_lop` (ghép các mức S1, không thêm ý), `dau_hieu`, `khong_phai_trong_lop`, `vi_du_duong / am` (trỏ ảnh REF-011 cho người), `bat_dinh`, `lien_quan`, `nhan_thay_the: []`, `nhan_an`.

**A.3 Bảy luật cặp (REF-011 §2)**
| Cặp | Tách bằng | Kết quả | Nguồn |
|---|---|---|---|
| crushed ↔ long scratch | T9 | short → crushed · long → long scratch · unclear → uncertain | ĐO |
| spaced ↔ crushed | T9 | short → crushed · long → spaced · unclear → uncertain | ĐO |
| deposit ↔ long scratch | T9 | short → deposit · long → long scratch · unclear → uncertain | ĐO |
| broken ↔ crushed | T10 | one → broken · several → crushed · unclear → uncertain | ĐO |
| broken ↔ bent | T3 | yes → broken · no → bent · unclear → uncertain | SUY |
| deposit ↔ welded | T6 | yes → welded · no → deposit · unclear → uncertain | SUY |
| bent ↔ spaced | — | **luôn uncertain** (không có luật chuyên gia; vết C1:036_00) | REF-011 |

**A.4 Từ điển (0.1.0)** — `tu_mo_ho`: gouge → {crushed, long scratch}, phân xử T9 (LVL B6 17 / 10, gợi ý) · abrasion → {long scratch}, phân xử T8 (LVL B5, gợi ý) · `tu_chung_chung`: damage, defect, wear, anomaly, irregularity · `ngoai_pham_vi`: mold, shadow, discolouration, corrosion, crack, paint, reflection, vegetation, clamp, bolt, ruler · `phu_dinh`: normal, intact, no defect, undamaged, clean · `nguong_xep_tu`: n ≥ 3 · một lớp ≥ 0,80 · ứng viên ≥ 0,20 · `nhan_thay_the`: trống tới khi thu từ trên fold train.

**A.5 Ba ví dụ (đầu vào giả định để minh hoạ luật — không phải kết quả đo)**
| Ví dụ | Thuộc tính | Bước 2–4 | Bước 5 (M3) | Kết quả |
|---|---|---|---|---|
| "gouge" | T7 yes · T8 yes · T9 short · T10 several | crushed thoả; long scratch cần T9 long → không → **crushed** | gouge = mơ hồ {crushed, long scratch}, crushed trong tập → giữ | `suggested: crushed` |
| khe + sợi lệch | T1 yes · T4 yes · T3 no | spaced + bent cùng ứng viên → luật cặp bent ↔ spaced | — | `uncertain`, `luat_cap_chua_co` |
| bám hay hàn? | T5 yes · T6 unclear | deposit cần T6 no, welded cần T6 yes → 0 ứng viên | từ lạ → không tác động | `uncertain`, `khong_dau_hieu` |

**A.6 Bản ghi `goi_ten.jsonl` (một dòng / vùng)** — `region_id` · `image_id` · `group_id` · `variant` (M0 / M1 / M1b / M2 / M3a / M3b) · `proposal_source` (`gpt_l1` / `model_nen` / `sam3_exemplar` / `open_vocab` / `human`) · `mode` (`ZERO_SHOT_PROMPT` / `ZERO_SHOT_PRETRAINED` / `FEW_SHOT_ADAPTED`) · `attributes` (12) × 3 lượt · `evidence` · `free_text` · `candidates_rule` · `lexicon {term, match, effect}` · `votes` · `suggested_class` · `status` · `uncertainty_reason` · `size_source: vlm_coarse` · `versions {taxonomy, annotation_policy, tu_dien, prompt sha, schema sha, model GPT}`.

## Phụ lục B — Câu hỏi kiểm cho AI tư vấn (Andy gửi tệp này)
Trả lời **theo bảng**: mỗi ý một dòng — `mục` · ĐỒNG Ý / SỬA / KHÔNG · **P0** (chặn duyệt) / P1 (nên sửa) / P2 · lý do ngắn · sửa thế nào. **Chỉ nêu điều thay đổi được quyết định duyệt**; không đề xuất kiến trúc mới (kiến trúc đã chốt ở CONS-028 QĐ 59).
- **B1.** FID có lệch / thiếu so với CONS-028 F05, F07–F14, F29 (nội dung các dòng F được ghi lại trong §2–§3 tệp này) không?
- **B2.** Luật A.2 + A.3: có lớp nào **không bao giờ** ra được, hai luật mâu thuẫn, hay tổ hợp thuộc tính phổ biến rơi vào `uncertain` vô lý không?
- **B3.** Nhánh T11a / T11b (§3.6 bước 1, câu 2 §6 — đề xuất riêng của Claude, CONS-028 chưa quy định kết quả) có hợp lý không? Câu hỏi A.1 cho T11a / T11b có rõ không?
- **B4.** Luật bỏ phiếu §3.6 bước 6 (≥ 3 / 12 lệch → `uncertain`, còn lại đa số từng trường rồi chạy lại luật) có chỗ mơ hồ / đếm sai không?
- **B5.** Có tiêu chí T1–T12 nào **không test được** bằng code, hoặc phần nào trong §3 **chưa code được** vì thiếu định nghĩa?
- **B6.** Kết luận một dòng: **SẴN SÀNG DUYỆT** hoặc **CHƯA — còn P0 ở …**.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.7 **DONE (§3.14)** | 2026-11-07 | **QĐ 164** (Andy "duyệt"): Q1 khe gộp "≤ 1 sợi" → "≤ 0,5 sợi" (ALN-EXP-044 v1.0); máy áp cùng luật trong nháp Stage 1 (`configs/stage1_nhap.yaml` `gop_vet_dai`) |
| v1.6 **DONE (§3.14)** | 2026-11-04 | **QĐ 133** (luật vẽ, không có code → DONE khi duyệt) (Andy "đồng ý đây sẽ ảnh hưởng nhiều lên precision"): §3.14 quy ước vẽ box Q1–Q4 theo nhãn chuyên gia Hydro (EXP-034 v1.1 §4.4). §3.13 (v1.5) vẫn DRAFT. Nội dung v1.4 DONE không đổi |
| v1.5 DRAFT (§3.13) | 2026-11-04 | **Đề xuất — chờ Andy duyệt** (QĐ 119 · CONS-044 D12 · gộp ALN-129): bảng định nghĩa lớp 6 trường (định nghĩa từ FID-007, không từ AI) · cặp dễ nhầm crushed ↔ long scratch · bent ↔ spaced · crushed ↔ broken · nhóm hiển thị · schema lớp điền sẵn + confidence theo kỹ thuật · ngân hàng mẫu K2. v1.4 vẫn hiệu lực |
| v0.1 · tư vấn | 2026-10-31 | Andy: chủ đề phức tạp → gửi tư vấn [ALN-CONS-023](../records/consultations/ALN-CONS-023_20261031_CONSULTATION_REQUEST_KHAI_BAO_LOP_ZEROSHOT.md). Chưa duyệt FID-014 tới khi có tổng hợp tư vấn |
| v0.1 | 2026-10-31 | Bản đầu (hàng đợi #272): class card từ nguồn có sẵn · prompt tìm vùng trung tính khoá sha · đầu vào khách chỉ lưu hồ sơ · anchor là biến thể theo fold · 3 chỗ vướng ALN-056 · T1–T9 · 5 câu hỏi |
| v0.2 | 2026-11-01 | Viết lại theo ALN-CONS-028 v1.2 APPROVED (QĐ 59) F05, F07–F14, F29 + nháp CONS-026 §4.18.5–§4.18.6 (Andy #384 "quay lại bước 2 ngay", sau CA-017): một YAML từ điển + card thuộc tính 12 trường (T11a / T11b) + card lớp + 7 luật cặp · prompt lượt 1 theo F05 · lượt 2 M2 / M1 / M1b + JSON Schema · ảnh lượt 2 (F12) · engine 7 bước · bỏ phiếu 3 / 12 (F14) · từ điển M3a / M3b (F09) · anchor theo nhóm vết (F13) · T1–T12 · 5 câu hỏi. Chờ Andy duyệt |
| v0.2 · tự đủ | 2026-11-01 | Andy #386 (AI đã tư vấn chỉ nhận đúng tệp FID): thêm **Phụ lục A** nội dung khoá (12 câu thuộc tính — T11a / T11b mới · card lớp + luật · 7 luật cặp · từ điển 0.1.0 · 3 ví dụ · bản ghi) + **Phụ lục B** câu hỏi kiểm B1–B6. 16 / 16 câu S1 trùng nguyên văn manifest (V0). Nội dung §1–§6 không đổi |
| v1.4 | 2026-11-01 | **DONE — QĐ 81** (Andy #524 "Đồng ý" áp N1): ALN-EXP-017 FAIL → **M1 là cách gọi tên chính**, G5 hạ cấp thành khám phá (luật F07 đăng ký trước); code không đổi, không xoá; T11 pilot dùng M1. [Nguồn](../records/source/20261101_andy_aln_qd81_t9_t10_ap_n1.md) |
| v1.3 | 2026-11-01 | **DONE — QĐ 77** (Andy #494 "ct12 ok"): T1–T11, T13, T14 bằng test (`test_declare` 17 · `test_g5` 16 · `test_prompts` 17) + T12 Andy xác nhận · code ALN-056 đợt 1 (`56f9eae`) + đợt 2 |
| v1.3 | 2026-11-01 | **APPROVED — QĐ 76** (Andy #492 "ok") |
| v1.3 DRAFT | 2026-11-01 | Phiên 10 (Andy #490 "đi tiếp code"): §3.12 card có bằng chứng → engine (H-01, H-03 v2, H-04 `AUTOLINE_OPERATIONAL`; deposit ↔ welded `UNRESOLVED`) · T6 sửa · câu 7. v1.2 vẫn hiệu lực tới khi v1.3 được duyệt |
| v1.2 | 2026-11-01 | **APPROVED — QĐ 65** (Andy #408 "duyệt FID-014 v1.2") |
| v1.2 DRAFT | 2026-11-01 | Andy #407 thứ tự ① (ALN-127): §3.1b 5 nhãn nguồn (QĐ 63, REF-014) + engine dùng luật theo nhãn (`UNRESOLVED` không dùng, `HYPOTHESIS` chỉ thí nghiệm) · §3.6 bước 4 `thieu_thong_tin` (khớp FID-007 v1.4) · 3 trường D1b + `de_xuat_may` · T14 · câu 6. Phụ lục A giữ nhãn S1 / ĐO / SUY cũ, đổi theo bảng §3.1b khi viết YAML. v1.1 vẫn hiệu lực tới khi v1.2 được duyệt |
| v1.1 | 2026-11-01 | **APPROVED — QĐ 61** (Andy #389 "ok" + #390 "duyệt" cho đề xuất CONS-029 §4): (a) anchor bắt buộc `class_id`, `check_anchors` kiểm trong manifest · (b) T13 nhất quán `class_id` / tên giữa card · prompt M1 · schema · anchor · (c) bảng J01 ↔ FID-014 ở §1. Không nhận: định nghĩa lớp vào M2 · so 1 / 5 anchor (CONS-029 §5) |
| v1.0 | 2026-11-01 | **APPROVED — QĐ 60** (Andy #387 "…ALN-FID-014… approve"): 5 câu §6 theo khuyến nghị; nội dung = v0.2 không đổi chữ. Mở ALN-056 (code) + ALN-119 (README N1); FID-007 v1.3 thêm 6 mã `uncertainty_reason` |
