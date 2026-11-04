# ALN-EXP-033 — Chấm lại dự đoán đã lưu của EXP-027 (gold E3) bằng thước FID-000 v0.8 + độ nhạy theo lượt quay (đóng CA-029)
ID: ALN-EXP-033 | Version: v1.1 | Status: DONE | Date: 2026-11-04
Truy vết: SRS-CS-006 · SRS-CS-010 · CA-029 · QĐ 94 (IoU 0,5 số chính) · QĐ 119 · QĐ 120 / 121 (FID-000 v0.7 / v0.8 APPROVED) · FID-000 **v0.8** §3.15 N1 / N3 / N4 / N10 · [ALN-EXP-027](../ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) v1.2 · góp ý GPT [GPT.md](../../docs/records/Andy_Note/GPT.md) + Copilot [COPILOT.md](../../docs/records/Andy_Note/COPILOT.md) (Andy chuyển, phiên 21) | Bước pipeline: 8 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-033 -- python experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/lovo.py` | Phần nặng: `runs/ALN-EXP-033/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-172** | Train gộp nguồn? **KHÔNG** (không train, không gọi API, không sinh dự đoán mới) | Chỉ số chính: **R box / P @ IoU 0,5** (FID-000 §3.5 / N1)
Stage: 0

<!-- Andy phiên 21 (04/11): "Code score.py §3.15 theo FID-000 v0.8 + đánh giá leave-one-video-out (để đóng CA-029)". run_exp từ chối chạy lại trong EXP-027 (DONE → E4: mã mới) → mã này. v0.2: theo góp ý GPT (GPT.md, "chưa duyệt v0.1 nguyên trạng") + Copilot. CHƯA chạy. -->

## 1. Mục đích
CA-029: README EXP-027 lấy **R ghép tâm** làm số cổng ô 5, lệch QĐ 94 (số chính = IoU 0,5 — QĐ có **trước** EXP-027; đây là lỗi báo cáo thước, không phải "thước đổi sau khi chạy"). Biện pháp đã ghi ở CA-029: **không sửa số đã chạy**; bổ sung số chính IoU 0,5 theo thước FID-000 v0.8 và độ nhạy theo lượt quay (N10, bắt buộc khi < 20 lượt; gold E3 có 14) trên **dự đoán đã lưu**.

Hai câu hỏi hẹp (GPT.md §0):
1. Dùng đúng thước FID-000 v0.8, 3 nguồn cổng có **R box / P @ IoU 0,5** bao nhiêu? (đã biết từ `ket_qua.json` EXP-027: U2 R @ 0,5 = 0,378 — EXP-033 **kiểm chéo** bằng code `score.py` §3.15, không kỳ vọng số mới khác nhiều ở R)
2. Số đó dao động thế nào khi lần lượt bỏ từng lượt quay trong 14 lượt?

### 1.1. Chấm lại ≠ kiểm định độc lập
ALN-EXP-033 là phép **chấm lại dự đoán cố định** của EXP-027 theo FID-000 v0.8. **Không** gọi lại mô hình, **không** sinh dự đoán mới, **không** huấn luyện, **không** tinh chỉnh, **không** chọn cấu hình.

Phần "leave-one-video-out" (LOVO, mã `lovo()`) ở đây là **phân tích độ nhạy trên dự đoán cố định**: lần lượt bỏ một lượt quay khỏi tập chấm rồi tính lại trên phần còn lại. Không train lại trên 13 lượt rồi dự đoán lượt thứ 14 → **không phải cross-validation, không ước lượng khả năng tổng quát hoá sang video mới**.

Vì sao không độc lập (bằng chứng trong hồ sơ):
- Gold E3: 20 ảnh thuộc **14 lượt quay cũng có trong pilot**, khác cụm khung (`CUNG_VIDEO_KHAC_KHUNG`, QĐ 114).
- RF-DETR train trên **pilot 23 ảnh** (`config.yaml` EXP-027: `p23`); **điểm làm việc** (gate 0,3 · top 10 · IoMin 0,5) chọn trên dự đoán pilot EXP-026 (`s0.py buoc_diem`). Chấm lại không xoá được ảnh hưởng này.
- GPT v2.3 zero-shot không train trên dữ liệu này → với GPT, bỏ một lượt chỉ cho biết độ dao động, không có rò.
- Chia theo cụm khung chặn được rò khung trùng (mô phỏng Hydro ở [ALN-REF-010](../../docs/records/references/ALN-REF-010_20261030_CHAT_NHAM_LVL_CHIA_GOLD_RO_DU_LIEU.md): ngẫu nhiên theo ảnh 99,9 % ảnh chấm có vết đã thấy ở train · theo cụm 0 %), nhưng **không** chặn "cùng video" — đó là lý do kết quả này mang nhãn `CUNG_VIDEO_KHAC_KHUNG`.

Đo "video chưa từng thấy" thật cần train lại mỗi lượt bỏ hẳn khỏi train (GPU, 14 fold × seed) — **ngoài phạm vi**; nếu cần → đề xuất EXP riêng, Andy duyệt.

## 2. Đầu vào (đã khoá, không đổi)
- Gold E3: `runs/ALN-135/cvat/e3_khoa_20261103.json` sha256 `86e6344f75019ddac7d8a84ced788ad15347dff90468d13829b1c3f8d578e31d` (20 ảnh · 60 box · 20 `bat_dinh`).
- Danh sách ảnh: `runs/ALN-135/e2_e3_danh_sach.json` sha256 `8489faa9d54a78d891fa7df4d4c22b1309dc0d98577553205f0233347436f784` (mã lượt quay = trường `run`, 14 lượt).
- Dự đoán RF-DETR: `runs/ALN-EXP-027/preds/p23_{hydro1,hydro7,coco}_s{0,1,2}.json` (9 tệp; sha256 đầy đủ ghi vào manifest lúc chạy).
- GPT v2.3: `runs/ALN-EXP-027/goi_e3_v23.jsonl`, lượt 0 (`x1|0`), prompt sha256 `cd98bbdb…` (đầy đủ trong `config.yaml` EXP-027).
- Điểm làm việc RF-DETR: `runs/ALN-EXP-027/diem_lam_viec.json` → `chon` (chọn trên pilot, **không đổi**).
- Thước: `src/autoline/score.py` §3.15 (`so_chinh_nhap` · `fp_ba_loai` · `box_anh_sach` · `lovo`), canary C29–C39 (`tests/test_score_v08.py`).

### 2.1. Phạm vi nguồn và seed (chốt trước khi chạy)
| Nguồn | Dự đoán được chấm | Vai trò |
|---|---|---|
| RF-DETR Hydro 1 (`p23_hydro1`) | seed 0, 1, 2 — **từng seed** qua `lay_nhap(**chon)` | **Nguồn cổng** — báo từng seed + trung bình 3 seed |
| GPT v2.3 (`gpt_v23`) | 1 lượt (`x1|0`) | **Nguồn cổng** |
| U2 (`u2_gpt_hydro1`) | `s0.gop_u2(GPT, Hydro 1 seed s)`, s = 0, 1, 2 (ghép lại từ dự đoán đã lưu, không gọi model) | **Nguồn cổng** — từng seed + trung bình |
| Hydro 7 · COCO | seed 0, 1, 2 | **Chẩn đoán** — báo trong phụ lục, không vào tiêu chí đóng CA-029 |
| `p23e2_hydro1` (nhánh phụ có E2) | — | **Không chấm** (không phải nguồn cổng) |

Gộp seed = **trung bình cộng 3 seed**; kết quả từng seed luôn lưu. Không chọn seed / nguồn sau khi xem kết quả.

## 3. Hợp đồng chấm điểm (FID-000 v0.8, nguyên trạng `score.py`)
| Mục | Cách tính (code hiện có) |
|---|---|
| Ghép | Trong từng ảnh, **1–1** (Hungarian, `_assign`): chỉ cặp IoU ≥ 0,5; cực đại **số cặp** rồi tổng IoU; **không theo lớp** (`by_class=False`). Một box máy ghép tối đa 1 gold và ngược lại. |
| TP | số cặp ghép |
| FN | gold không được ghép = 60 − TP |
| **R box @ 0,5** | TP / 60 box gold |
| **P @ 0,5** | TP / **tổng box máy** (gồm cả box rơi vào `bat_dinh` — xem 3.1) |
| Box máy không ghép (N3) | mỗi box 1 loại, theo thứ tự: `fp_keo` (tâm trong gold **chưa** khớp) → `fp_trung` (tâm trong gold **đã** khớp, ghi `duplicate_of`) → `bat_dinh` (tâm trong vùng bất định, báo riêng, không phải FP) → `fp_xoa` (còn lại) |
| `p_tam` | 1 − (fp_xoa + fp_trung) / tổng box máy |
| `box_anh_sach` (N4) | **tổng box** máy trên ảnh không có box gold + **số ảnh** đó (cấp ảnh; gồm ảnh chỉ có `bat_dinh`) |
| Chẩn đoán (không làm điều kiện) | R box @ 0,3 · R ghép tâm (gold có ≥ 1 box máy tâm trong nó, nhiều–một) |
| Vùng `bat_dinh` | **không** là gold defect, **không** là gold negative: không vào mẫu số R; box máy tâm trong vùng → loại `bat_dinh` ở N3 |

### 3.1. Chỗ đặc tả chưa rõ — DỪNG, chờ Andy (không tự đặt luật trong EXP-033)
FID-000 v0.8 N3 nói box tâm trong `bat_dinh` "không thuộc loại FP nào", nhưng **N1 không nói box đó có bị loại khỏi mẫu số P @ 0,5 hay không**. Code hiện có: `P_05` = TP / **mọi** box máy (box trong `bat_dinh` bị tính như sai). Thước E1 cũ của EXP-027 (`tim_vung.cham_anh`) thì **loại** box nằm phần lớn trong `bat_dinh` khỏi mẫu số (`ignore`). → P mới và P cũ sẽ lệch vì luật, không vì model.
Theo GPT.md §3B: không tự chọn ở đây. **Câu hỏi 2 cho Andy (§7).** Tới khi Andy quyết: script báo **cả hai** — `P_05` (code v0.8 nguyên trạng) và `P_05_bo_bat_dinh` = TP / (box máy − box loại `bat_dinh`) gắn nhãn *chẩn đoán, chờ quyết*.

### 3.2. Kiểm tra toàn vẹn đầu vào (trước khi tính)
1. sha256 gold · danh sách ảnh khớp giá trị khoá (`s0.nap()` đã dừng nếu lệch); 20 ảnh · 60 box · 20 `bat_dinh`.
2. Mỗi ảnh gold có đúng 1 `run`; đúng 14 lượt quay.
3. Mỗi tệp dự đoán RF-DETR có **khoá cho đủ 20 ảnh** (ảnh không có box = danh sách rỗng có mặt); **thiếu khoá → DỪNG**, không coi là "không có box". *(Bản `lovo.py` hiện tại dùng `raw.get(m, [])` — phải sửa trước khi chạy.)*
4. GPT: mỗi ảnh có bản ghi `lv|<ảnh>|x1|0`; bản ghi lỗi API → **báo số ảnh lỗi**, xử lý **như EXP-027 đã làm** (0 box — không đổi luật), không im lặng.
5. Không sửa, lọc lại, sinh lại hay chọn lại dự đoán.
6. Manifest đầu ra: commit · phiên bản `score.py` (`FID000_V08`) · sha256 mọi tệp đầu vào · lệnh chạy · số bản ghi đọc / ghi · môi trường Python.

## 4. Cách làm
1. Nạp như `s0.py` (kiểm sha khoá); ghi một dòng vào `so_doc_gold.jsonl` (LG-5); chạy kiểm §3.2.
2. Mỗi nguồn × seed (§2.1): `so_chinh_nhap(co_ma_vet=False)` → R box @ 0,5 · P @ 0,5 (+ `P_05_bo_bat_dinh`, §3.1) · chẩn đoán R @ 0,3 + R tâm.
3. `fp_ba_loai` → TP · FN · `fp_xoa` · `fp_trung` · `fp_keo` · `bat_dinh` · `p_tam`; `box_anh_sach`.
4. Độ nhạy theo lượt quay: bỏ lần lượt 1 lượt, báo **bảng đầy đủ 14 dòng** (kể cả lượt không có gold / không có box máy — ghi rõ cách xử lý, vd mẫu số 0 → UNDEFINED):

   | Lượt bỏ | Ảnh còn | Gold còn | Box máy còn | R box @ 0,5 | P @ 0,5 | ΔR so tổng | ΔP so tổng |
   |---|---|---|---|---|---|---|---|
   | (không bỏ) | 20 | 60 | … | … | … | 0 | 0 |
   | lượt 1 … 14 | … | … | … | … | … | … | … |

   + min–max và **lượt quay tạo ra hai đầu**.
5. Đối chiếu cũ – mới: bảng cùng nguồn × seed — `r05` / `r_tam` trong `ket_qua.json` EXP-027 vs R @ 0,5 / R tâm mới; nêu khác biệt **do thước** (luật vết nhỏ < 20 px · `ignore` `bat_dinh` của thước E1 cũ · ghép tâm 1–1 cũ vs nhiều–một mới). Không chọn số đẹp hơn.

Đầu ra: `runs/ALN-EXP-033/lovo.json` + bản sao + `manifest.json` trong thư mục này · README §5 · báo cáo ngắn có hình · sổ cái.

## 5. Kết quả (chạy 2026-11-04, `run_exp` COMPLETED — `runs/ALN-EXP-033/run-20261104t184425z-f0a155/` · [lovo.json](lovo.json) · [manifest.json](manifest.json))
Thước: FID-000 **v0.9** (QĐ 129: box loại `bat_dinh` ra khỏi mẫu số P). Đầu vào khớp sha khoá; 9 tệp dự đoán RF-DETR đủ khoá 20 ảnh; GPT 0 ảnh lỗi API. `CUNG_VIDEO_KHAC_KHUNG` — không phải kiểm định độc lập (§1.1).

![Kết quả](figs/f1_ket_qua.png)
*(a) R box / P @ IoU 0,5; chấm = đủ 14 lượt, thanh = dải khi bỏ 1 lượt. (b) ΔR khi bỏ từng lượt, seed 0; dải xám = cờ ±0,10. Không phải KTC 95 %, không phải kiểm tra video mới.*

### 5.1. Số chính (trung bình seed; Hydro 1 / U2 3 seed, GPT 1 lượt)
| Nguồn | Vai trò | **R box @ 0,5** | Dải khi bỏ 1 lượt | **P @ 0,5** | Dải khi bỏ 1 lượt | Cờ > 0,10 |
|---|---|---|---|---|---|---|
| **U2 (GPT + Hydro 1)** | cổng | **0,378** | 0,327–0,411 | **0,174** | 0,133–0,207 | không |
| **Hydro 1** | cổng | **0,283** | 0,214–0,327 | **0,153** | 0,098–0,193 | không |
| **GPT v2.3** | cổng | **0,283** | 0,262–0,304 | **0,254** | 0,200–0,279 | không |
| Hydro 7 | chẩn đoán | 0,250 | 0,143–0,345 | 0,120 | 0,067–0,165 | **có** (bỏ `inspection_04`) |
| COCO | chẩn đoán | 0,144 | 0,095–0,189 | 0,091 | 0,048–0,119 | không |

### 5.2. Box máy cho người duyệt (trung bình / lượt chấm, trên 20 ảnh)
| Nguồn | Box máy | TP | Cần xoá (`fp_xoa`) | Trùng (`fp_trung`) | Kéo sửa (`fp_keo`) | Trong `bat_dinh` | `p_tam` | Box trên 4 ảnh không có gold (seed 0) |
|---|---|---|---|---|---|---|---|---|
| U2 | 141,7 | 22,7 | 59,3 | 1,0 | 47,3 | 11,3 | 0,574 | 28 |
| Hydro 1 | 120,0 | 17,0 | 47,7 | 1,3 | 45,3 | 8,7 | 0,591 | 20 |
| GPT v2.3 | 74,0 | 17,0 | 21,0 | 1,0 | 28,0 | 7,0 | 0,703 | 14 |
→ Box sai của máy chia gần đều giữa **cần xoá** và **chỉ cần kéo sửa** (tâm đã nằm trong vết, IoU < 0,5) — công người sửa nhẹ hơn số P @ 0,5 gợi ý (D13; đo thật ở EXP-031 Kinectrics).

### 5.3. Đối chiếu cũ – mới (cùng nguồn × seed)
| Nguồn | R @ 0,5 cũ (`ket_qua.json`) | R @ 0,5 mới | R tâm cũ (số cổng) | R tâm mới (chẩn đoán) | P cũ | P mới |
|---|---|---|---|---|---|---|
| U2 | 0,378 | **0,378** | 0,722 | 0,717 | 0,237 (**IoU 0,3**) | 0,174 (IoU 0,5) |
| Hydro 1 | 0,283 | **0,283** | 0,567 | 0,550 | 0,226 (IoU 0,3) | 0,153 |
| GPT v2.3 | 0,283 | **0,283** | 0,550 | 0,533 | 0,328 (IoU 0,3) | 0,254 |
- **R @ 0,5 khớp tuyệt đối** cả 5 nguồn × mọi seed → code thước v0.9 và thước E1 cũ cho cùng số chính; số chính EXP-027 đúng, chỉ **báo cáo sai số nào là số cổng** (CA-029).
- **R tâm** mới thấp hơn 0,005–0,03: do luật — cũ ghép tâm 1–1 có dung sai px; mới = gold có ≥ 1 box máy tâm nằm **trong** box gold, không dung sai. Chỉ là chẩn đoán.
- **P cũ ≠ P mới không phải do model:** EXP-027 chỉ báo P ở **IoU 0,3** (+ luật box nhỏ / phủ của thước E1); chưa từng báo P @ 0,5. P @ 0,5 ở đây là số **mới**, lần đầu theo thước chính. P mọi box (không loại `bat_dinh`): U2 0,160 · Hydro 1 0,142 · GPT 0,230 (`lovo.json`).

### 5.4. Đọc kết quả
1. **Số chính cổng ô 5 theo đúng thước (QĐ 94):** U2 **R box @ 0,5 = 0,378**, bỏ bất kỳ 1 lượt quay nào vẫn trong **0,33–0,41**; không lượt nào làm lệch quá 0,10 ở 3 nguồn cổng → số chính **không phụ thuộc một lượt quay** trong gold E3. QĐ 119 "YES có giới hạn" giữ nguyên.
2. Lượt **`inspection_04`** (2 ảnh, 18 / 60 box gold = 30 %) là lượt kéo xuống mạnh nhất ở cả 3 nguồn cổng (U2 ΔR −0,05; Hydro 1 seed 0 −0,07) và là lượt duy nhất gắn cờ — chỉ ở Hydro 7 (chẩn đoán). Gold E3 bị một lượt quay nhiều vết chi phối một phần → gold đợt 2 nên cân số vết theo lượt (gợi ý cho Andy, không phải QĐ).
3. P @ 0,5 thấp (0,15–0,25): 77–86 % box máy không khớp @ 0,5 (GPT 77 % · U2 84 % · Hydro 1 86 %); nhưng **40–49 % box không khớp chỉ cần kéo sửa** (U2 40 % · Hydro 1 44 % · GPT 49 %). Precision nháp vẫn là việc chính của EXP-032 / Stage 1.
4. Giới hạn: cùng video với pilot (`CUNG_VIDEO_KHAC_KHUNG`); dải ở đây là độ nhạy trên dự đoán cố định, không phải KTC và không đo video mới.

### 5.5. Điều kiện đóng CA-029 (§6)
| | Điều kiện | Trạng thái |
|---|---|---|
| (a) | R / P @ 0,5 ba nguồn cổng theo v0.8 / v0.9 + bảng độ nhạy 14 lượt | **Đạt** — §5.1 · `lovo.json` `bang_14_luot` |
| (b) | Bảng đối chiếu cũ – mới | **Đạt** — §5.3 |
| (c) | Manifest đầu vào + số bản ghi | **Đạt** — `manifest.json` (sha256 gold / danh sách / 9 tệp preds / GPT jsonl / score.py; 20 ảnh · 60 box · 20 `bat_dinh`) |
| (d) | README EXP-027 trỏ tới kết quả | **Đạt** — mục "Bổ sung CA-029" ở README EXP-027 |
| (e) | Canary C29–C40 xanh | **Đạt** — `tests/test_score_v08.py` 17 / 17 |
Ghi chú tái lập: lượt chạy dùng `score.py` **chưa commit** (v0.9 viết cùng phiên; manifest ghi `score_py_chua_commit: true` + sha256 `score.py`). → **Đề nghị Andy xác nhận đóng CA-029.**

### 5.6. Hình minh hoạ (bổ sung sau DONE — không đổi số nào ở §5.1–5.5)
Script [make_anh.py](make_anh.py): vẽ lại **dự đoán đã lưu** của EXP-027 (GPT v2.3 lượt 0 · Hydro 1 seed 0 · U2 seed 0), tô màu theo loại FID-000 v0.9 N3 (`score.fp_ba_loai`). Không train, không gọi API, không chấm số mới. Script đọc gold E3 để vẽ nên có ghi vào sổ `so_doc_gold.jsonl`: 3 dòng, vì vẽ 3 lần để chỉnh bố cục. Sổ hiện có **6** lần đọc.

**Hình 2 — người duyệt sẽ gặp những box nào** (từ `lovo.json`, trung bình seed):
![Loại box](figs/f2_loai_box.png)

**Hình 3 — ảnh thật.** Hàng = nguồn; cột = 5 ảnh: nhiều vết (E3-01) · vết to (E3-05) · cáp to (E3-17) · ảnh thứ hai của lượt `inspection_04` (E3-09) · ảnh không có gold (E3-16). Xanh lá = gold, vàng = bất định (gold). Màu box máy: xanh dương TP · tím kéo sửa · cam trùng · xám bất định · đỏ cần xoá. Dưới mỗi ô là số box theo loại.
![Ảnh thật](figs/f3_anh_that.jpg)

**Hình 4 — phóng to từng loại** (U2 seed 0, chấm = tâm box máy, ghi IoU với vết gold gần nhất):
![Ví dụ](figs/f4_vi_du.jpg)

### 5.7. Phân tích (V1 — đọc từ hình + `lovo.json`; mục có dấu ◇ là quan sát định tính trên 5 ảnh, chưa đo trên đủ 20 ảnh)
1. **U2 tăng R nhưng người duyệt phải xử lý thêm nhiều box.** So với GPT một mình, U2 thêm khoảng 68 box. Trong đó chỉ **+5,7 TP**, còn lại **+38 box cần xoá** và **+19 box kéo sửa** (Hình 2). Tính ra mỗi vết khớp thêm kéo theo khoảng 12 box mới, trong đó ~7 box phải xoá. R @ 0,5 tăng 0,283 → 0,378, nhưng cái giá là công duyệt. Thước đo dự án là công người / ảnh (QĐ 119), nên chưa thể kết luận U2 "tốt hơn" GPT khi chưa đo giờ (EXP-031 Kinectrics).
2. **◇ Hai nguồn sai theo hai kiểu khác nhau, bù cho nhau (Hình 3).**
   - **GPT vẽ box trên ảnh không có vết:** E3-16 có 5 box đỏ, có box dài trùm cả sợi ở chỗ sáng / tối. Hydro 1 trên ảnh này: 0 box. U2 giữ nguyên 5 box của GPT, vì luật gộp nhận mọi box GPT.
   - **Hydro 1 vẽ nhiều box vụn quanh vết to:** E3-05 có 7 box xoá + 2 box trùng quanh một vết, trong khi GPT chỉ vẽ 1 box khớp. U2 vẫn giữ 7 box xoá của Hydro 1.

   → Luật gộp hiện tại cộng **cả hai kiểu lỗi** vào. Khớp với phát hiện ở RPT-019 §6: luật gộp ưu tiên GPT làm mất box RF-DETR khít hơn.
3. **◇ Một phần "kéo sửa" là do quy ước vẽ vết dài, không phải máy tìm sai chỗ.**
   - E3-01 (lượt `inspection_04`): gold là **một box dài trùm gần hết chiều dài sợi**. Hydro 1 / U2 chia vết này thành 3–4 box nối nhau. Mỗi box có tâm nằm trong vết, nhưng IoU với box dài < 0,5 (ví dụ IoU 0,43, Hình 4) → tất cả bị tính "kéo sửa", và vết gold vẫn bị tính là sót.
   - Cùng hiện tượng ở Q4 (EXP-032): R @ 0,5 = 0,17 trong khi R tâm = 0,82.
   - → R @ 0,5 thấp và 40–49 % box chỉ cần kéo sửa (§5.4) **một phần đến từ quy ước vẽ vết dài** (FID-014 P0 đang chờ). Lượt `inspection_04` kéo số xuống nhiều nhất (§5.4 ý 2) cũng có vết dài này.
4. **◇ Vết nhỏ, rời rạc được tìm khá tốt.** E3-09 (9 vết nhỏ): U2 khớp 6, GPT khớp 4. Box sót ở đây chủ yếu do lệch vài px trên vết rất nhỏ (ví dụ 14 × 43 px, IoU 0,28). Với box cỡ này, IoU 0,5 rất khắt khe.
5. **◇ Có box "cần xoá" nằm ngoài dải cáp** (E3-17: box nằm trên nền cây, Hình 4). Lọc theo mask dải cáp, đã có trong cấu hình khoá EXP-032 (mask k = 8), sẽ bỏ được loại này mà không mất vết.

### 5.8. Đề xuất (chưa phải QĐ — Andy quyết; mỗi việc phải có kế hoạch trong pipeline / backlog trước khi làm)
| # | Đề xuất | Căn cứ | Ưu tiên | Chi phí |
|---|---|---|---|---|
| Đ1 | **Đóng CA-029** | §5.5 đủ 5 điều kiện | ngay | 0 |
| Đ2 | **Chốt quy ước vẽ vết dài (FID-014 P0)** trước EXP-029 / 030 và trước khi dùng R @ 0,5 làm cổng tiếp. Kèm một phép đo: bao nhiêu % box "kéo sửa" rơi vào vết gold dài (ví dụ cạnh dài / cạnh ngắn > 4). Phép đo này đọc gold thêm một lần, nên nên đo trên **Q4** thay vì E3 | ý 3 · EXP-032 Q4 R tâm 0,82 vs R @ 0,5 0,17 | **P0** | 0 USD, CPU |
| Đ3 | **Thử luật gộp theo kiểu lỗi** thay cho "nhận mọi box GPT": (a) box GPT trên vùng Hydro 1 không thấy gì phải qua thêm GPT lặp ≥ 2/3; (b) gộp box vụn Hydro 1 nằm trong / chồng lên box GPT; (c) lọc box ngoài mask dải cáp. Thử trên **Q4** (không đọc thêm E3); E3 chỉ dùng cho lượt chấm cuối | ý 1, 2, 5 · RPT-019 §6 · cấu hình khoá EXP-032 | P1 | ~0 USD (dùng dự đoán / lượt GPT đã lưu) |
| Đ4 | **Báo kèm bảng loại box (Hình 2) cạnh mọi số P** trong báo cáo, nhất là báo cáo cho James: người duyệt cần biết bao nhiêu box phải xoá và bao nhiêu chỉ cần kéo, không chỉ P | ý 1 · FID-000 N3 | P1 | 0 |
| Đ5 | **Gold đợt 2: cân số vết theo lượt quay** (E3: `inspection_04` chiếm 30 % vết) | §5.4 ý 2 | P2 | — |
| Đ6 | **Giảm số lần đọc gold E3**: sổ đã có 6 lần → EXP-029 / 030 sẽ là lần **thứ 7**. Dùng Q4 làm thước chính khi phát triển (đề xuất trong tờ trình EXP-029 / 030 §9), để E3 cho lần chấm cuối | sổ `so_doc_gold.jsonl` | P1 | 0 |
| Đ7 | Đo giờ thật (EXP-031 Kinectrics) để biết **kéo sửa rẻ hơn vẽ mới bao nhiêu** — quyết định U2 hay GPT một mình | ý 1 · QĐ 119 | theo lịch Kinectrics | — |

## 6. Đánh giá, bài học — tiêu chí / cách đọc (khoá trước khi chạy) + bài học sau khi chạy
- **Không có ngưỡng đạt / không đạt mới**; không mở lại quyết định cổng ô 5 (QĐ 119 "YES có giới hạn" giữ nguyên); không chọn model / cấu hình.
- Min–max theo lượt quay = **khoảng dao động quan sát** từ 14 tập con chồng lấn — **không phải KTC 95 %**, không phải sai số chuẩn, không chứng minh hiệu năng trên video mới. Khoảng tin cậy chính thức vẫn là bootstrap theo lượt quay đã báo ở EXP-027.
- **Cờ mô tả "phụ thuộc lượt quay"** khi |ΔR| hoặc |ΔP| > 0,10 ở bất kỳ lượt nào — cảnh báo, **không** phải tiêu chí đạt / không đạt, không tự đổi QĐ 119 (Andy quyết có cần gold đợt 2 sớm hơn không).
- Báo đủ 3 đơn vị: **60 box gold · 20 ảnh · 14 lượt quay**; đơn vị độc lập = lượt quay, không phải box.
- **Duyệt chạy** (Andy) ≠ **đóng CA-029**. CA-029 chỉ đóng khi có đủ: (a) số chính R / P @ 0,5 của 3 nguồn cổng theo v0.8 + bảng độ nhạy 14 lượt; (b) bảng đối chiếu cũ – mới; (c) manifest đầu vào + số bản ghi thực tế; (d) README EXP-027 trỏ tới kết quả này; (e) canary C29–C39 xanh. *(Canary xanh chỉ chứng minh scorer qua test, không chứng minh đầu vào đúng — vì vậy cần (c).)*

### 6.1. Bài học (sau khi chạy)
1. **Lỗi CA-029 là lỗi chọn số để báo, không phải lỗi số:** R @ 0,5 cũ và mới khớp tuyệt đối → code thước E1 và `score.py` v0.9 nhất quán; chỗ sai là README đặt R ghép tâm làm số cổng. Cách chặn đã có: FID-000 N1 + đề xuất `check_docs` bắt README `Stage: 0 / 1` chỉ nêu R tâm.
2. **Chạy lại sau DONE phải mở mã mới** (`run_exp` chặn — E4) — đã đúng quy trình; script viết nhầm chỗ (`lovo.py` trong EXP-027) đã chuyển theo QĐ 129.
3. **Đọc mã chấm trước khi viết hợp đồng chấm** tìm ra chỗ đặc tả trống (`bat_dinh` trong mẫu số P) → sửa đặc tả (v0.9) trước, không tự đặt luật trong EXP — theo góp ý GPT.
4. **Đặt tên đúng phép đo:** "bỏ một lượt quay" trên dự đoán cố định là độ nhạy, không phải kiểm định video mới (Copilot hiểu nhầm) — giữ cách gọi này trong mọi báo cáo sau.
5. Vì sao không chọn cách khác: train lại 14 fold (LOVO thật) đo được video mới nhưng tốn GPU và không cần cho CA-029 (lỗi báo cáo) → để thành đề xuất riêng nếu Andy cần.

## 7. Giới hạn
### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với pilot (khác cụm khung) — không độc lập theo video; **không gọi là "independent video test"**. 20 ảnh → bỏ 1 lượt = bỏ 1–2 ảnh, khoảng dao động là xu hướng. Đơn vị = box gold (LineVue chưa có mã vết, B4) — gọi "R box", không gọi Recall phát hiện (nhóm, lớp).

### Giới hạn diễn giải
EXP-033 chỉ sửa tính nhất quán của phép đo và mô tả độ nhạy theo lượt quay trên dự đoán đã lưu. **Không:** tạo tập kiểm định độc lập mới · loại ảnh hưởng của pilot và gold E3 chung lượt quay · chứng minh tổng quát hoá sang video mới · chứng minh độ đúng gọi lớp hay recall theo nhóm vết · mở lại lựa chọn model / cấu hình / cổng ô 5. Mọi kết luận giới hạn ở R box / P box theo thước nêu trên, trong phạm vi gold E3.

## 8. Câu hỏi cho Andy
1. **Duyệt README v0.3 để chạy** (0 USD, ~1 phút CPU) — khuyến nghị: **duyệt** (sau khi trả lời câu 2).
2. **Box máy có tâm trong vùng `bat_dinh` có bị loại khỏi mẫu số P @ 0,5 không?** (đặc tả FID-000 v0.8 chưa nói, §3.1)
   - (a) **Loại** (giống thước E1 cũ và cách N3 "không phải FP") → sửa FID-000 lên v0.9 một dòng ở N1, thêm canary — **khuyến nghị**;
   - (b) **Không loại** (giữ code hiện có);
   - (c) chưa quyết — EXP-033 báo cả hai, số chính tạm = (b), ghi "chờ quyết".
3. Script `lovo.py` viết nhầm chỗ vào thư mục EXP-027 (phiên 21, **chưa chạy** — run_exp chặn). **Chuyển** sang thư mục này và sửa theo §2.1 / §3.1 / §3.2 / §4 (thêm bảng 14 lượt đầy đủ, P bỏ `bat_dinh`, dừng khi thiếu khoá dự đoán, manifest)? — khuyến nghị: **chuyển**.

## 9. Tờ trình duyệt — báo cáo tổng hợp đầy đủ (đọc phần này là đủ để quyết)

### 9.1. Việc gì, vì sao
- **Lỗi cần sửa (CA-029):** EXP-027 lấy **R ghép tâm** làm số cổng ô 5, trong khi QĐ 94 (có **trước** EXP-027) đã chốt **IoU 0,5** là số chính. Đây là lỗi báo cáo thước, không phải model sai, không phải thước đổi sau khi chạy.
- **Cách sửa:** giữ nguyên số cũ (không ghi đè lịch sử); chấm lại **dự đoán đã lưu** bằng code thước v0.8 (`score.py` §3.15, đã viết + canary C29–C39 xanh, 940 test) và báo độ nhạy theo 14 lượt quay.
- **Bản chất:** audit phép đo (chấm lại), **không** phải thí nghiệm model mới, **không** phải kiểm định độc lập (§1.1).

### 9.2. Số đã biết trước khi chạy (V0 — đọc từ `ket_qua.json` EXP-027, trung bình seed)
| Nguồn | R ghép tâm (số cổng cũ) | R @ IoU 0,3 | **R @ IoU 0,5 (số chính QĐ 94)** |
|---|---|---|---|
| **U2 (GPT + Hydro 1)** — cổng | 0,722 | 0,517 | **0,378** |
| **Hydro 1** — cổng | 0,567 | 0,422 | **0,283** |
| **GPT v2.3** — cổng | 0,550 | 0,367 | **0,283** |
| Hydro 7 — chẩn đoán | 0,567 | 0,400 | 0,250 |
| COCO — chẩn đoán | 0,433 | 0,261 | 0,144 |
| Hydro 1 + E2 — không chấm | 0,628 | 0,472 | 0,311 |

→ Số cổng 0,72 rơi còn **0,38** ở thước chính. Kết luận "model không mạnh như số cũ" **đã được rút ra** ở QĐ 119 ("YES có giới hạn"); EXP-033 không đổi điều đó.

### 9.3. EXP-033 thêm được gì (chưa có trước đây)
1. **Kiểm chéo** R @ 0,5 bằng code thước v0.8 (độc lập với code thước E1 cũ) — nếu lệch, bảng đối chiếu nêu lý do do luật.
2. **P @ 0,5** theo v0.8 + phân loại box sai cho người duyệt: cần xoá · trùng · kéo sửa · vùng bất định · `p_tam` · box trên ảnh sạch.
3. **Độ nhạy theo lượt quay:** bảng đủ 14 lượt (ΔR, ΔP, lượt tạo hai đầu min–max) + cờ khi lệch > 0,10.
4. **Manifest** đầu vào đầy đủ (sha256, commit, số bản ghi) → CA-029 đóng được bằng bằng chứng kiểm lại được.

### 9.4. Đối chiếu góp ý AI (Copilot · GPT)
| Ý | Nguồn | Đánh giá Claude (có bằng chứng) | Đưa vào README |
|---|---|---|---|
| EXP-033 = audit / chấm lại, không train lại | Copilot · GPT | **Đúng** | §1, §1.1 |
| "Thước đã đổi" (split unit, group recall, lớp < 30, coverage…) | Copilot | **Không đúng cho ca này:** QĐ 94 có trước EXP-027; group recall / lớp < 30 không áp dụng (box không theo lớp, LineVue chưa mã vết) | §1 (ghi đúng nguyên nhân) |
| "EXP-027 = 0,72 · EXP-032 = 0,68" | Copilot | 0,72 **có thật** (R tâm U2); **0,68 không có trong hồ sơ** (EXP-032 Q4: R tâm 0,82 · R @ 0,5 0,17); hai bộ dữ liệu khác nhau, không so được | không dùng |
| "Random split → rò cực lớn; cụm khung → khác hẳn" | Copilot | **Có bằng chứng** nhưng là chia Hydro ([REF-010](../../docs/records/references/ALN-REF-010_20261030_CHAT_NHAM_LVL_CHIA_GOLD_RO_DU_LIEU.md): 99,9 % / 31,4 % / 0 %; khung kề ±3 còn 22,5 %), không phải bằng chứng về EXP-027 | §1.1 (bối cảnh) |
| "LOVO trả lời: gặp video mới model còn đúng không?" | Copilot | **Sai cho EXP-033:** không train lại; RF-DETR + điểm làm việc đã dùng pilot cùng 14 lượt quay | §1.1 sửa thành "độ nhạy trên dự đoán cố định" |
| LOVO ≠ cross-validation; gọi đúng tên | GPT | **Đúng** | §1.1 |
| Chốt nguồn / seed trước khi chạy | GPT | Đúng | §2.1 |
| Hợp đồng chấm: tử / mẫu số, `bat_dinh` | GPT | Đúng — **và phát hiện chỗ đặc tả trống** (box trong `bat_dinh` có vào mẫu số P?) | §3, §3.1, câu 2 |
| Bảng 14 lượt đủ, ΔR + ΔP | GPT | Đúng | §4 bước 4 |
| Min–max ≠ KTC 95 % | GPT | Đúng | §6 |
| Kiểm toàn vẹn; thiếu dự đoán không được coi là 0 box | GPT | Đúng — **`lovo.py` hiện vi phạm** (`raw.get(m, [])`) | §3.2, câu 3 |
| Tách "duyệt chạy" và "đóng CA-029"; canary xanh ≠ đầu vào đúng | GPT | Đúng | §6 |

### 9.5. Chi phí · rủi ro
- **Chi phí:** 0 USD API · 0 GPU · ~1 phút CPU. Không đụng gold khác, không train, gold vẫn không vào train.
- **Rủi ro:** thấp. Rủi ro chính là **diễn giải sai** (đọc khoảng dao động như KTC, hoặc như độ đúng trên video mới) → đã chặn bằng §1.1 / §6 / §7.
- **Điều không thay đổi dù kết quả ra sao:** QĐ 119 · cổng ô 5 "YES có giới hạn" · lựa chọn model / cấu hình.

### 9.6. Andy cần quyết (3 câu — chi tiết §8)
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | Duyệt README để chạy | **Duyệt** (sau câu 2) |
| 2 | Box tâm trong `bat_dinh`: loại khỏi mẫu số P @ 0,5? (a) loại — FID-000 v0.9 + canary · (b) không loại · (c) báo cả hai, chờ | **(a)** |
| 3 | Chuyển `lovo.py` sang thư mục này + sửa theo v0.3 | **Chuyển** |

### 9.7. Sau khi Andy duyệt — các bước và sản phẩm
1. (Nếu 2a) FID-000 v0.9 dòng N1 + canary mới → test đỏ → sửa `score.py` → xanh.
2. Chuyển + sửa `lovo.py` (bảng 14 lượt, P hai cách nếu 2c, dừng khi thiếu dự đoán, manifest).
3. Chạy qua `run_exp` → `lovo.json` + `manifest.json`.
4. README §5 kết quả + hình (R / P @ 0,5 ba nguồn + dải độ nhạy 14 lượt) + bảng đối chiếu cũ – mới.
5. Trỏ README EXP-027 tới kết quả · sổ cái `SC-…` · đề nghị Andy **đóng CA-029** khi đủ 5 điều kiện §6.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-04 | Bản đầu (Andy phiên 21: code §3.15 + LOVO để đóng CA-029); chờ Andy duyệt |
| v0.2 DRAFT | 2026-11-04 | Theo góp ý GPT (GPT.md: "chưa duyệt v0.1 nguyên trạng") + Copilot (COPILOT.md): §1.1 chấm lại ≠ kiểm định độc lập (LOVO = độ nhạy trên dự đoán cố định); §2.1 bảng nguồn / seed; §3 hợp đồng chấm điểm + §3.1 chỗ đặc tả chưa rõ (`bat_dinh` trong mẫu số P) + §3.2 kiểm toàn vẹn; §4 bảng 14 lượt + đối chiếu cũ – mới; §6 min–max ≠ KTC, tách duyệt chạy / đóng CA-029; câu hỏi `bat_dinh`. Chờ Andy duyệt |
| v1.0 DONE | 2026-11-04 | Chạy (QĐ 129): FID-000 v0.9 + canary C40 · `lovo.py` chuyển từ EXP-027 + sửa theo §2.1 / §3.2 / §4 · §5 kết quả + hình `figs/f1_ket_qua.png` (`make_fig.py`) · R @ 0,5 khớp số cũ tuyệt đối; U2 0,378 (dải 0,327–0,411), không cờ ở nguồn cổng · đủ 5 điều kiện đóng CA-029 → chờ Andy xác nhận |
| v1.1 DONE | 2026-11-04 | Andy "bổ sung hình ảnh minh hoạ và phân tích đề xuất" → thêm §5.6 với 3 hình: `f2_loai_box.png` · `f3_anh_that.jpg` · `f4_vi_du.jpg` (script `make_anh.py`, vẽ lại dự đoán đã lưu, không chấm số mới; 3 lần đọc gold đã ghi sổ, sổ có 6 lần). Thêm §5.7 phân tích: U2 thêm khoảng 12 box mỗi TP mới · hai nguồn sai theo hai kiểu · quy ước vẽ vết dài gây "kéo sửa" · box ngoài dải cáp. Thêm §5.8 đề xuất Đ1–Đ7. Số §5.1–5.5 không đổi |
| v0.3 DRAFT → **APPROVED** | 2026-11-04 | **QĐ 129** (Andy "aprrove.", phiên 21 — duyệt chính README v0.3 theo khuyến nghị §9.6: chạy · câu 2 = (a) loại `bat_dinh` khỏi mẫu số P → FID-000 v0.9 · chuyển `lovo.py`). [Nguồn](../../docs/records/source/20261104_andy_aln_qd129_duyet_exp033_v03.md). Trước đó: Andy "bổ sung vào trình duyệt báo cáo tổng hợp đầy đủ cuối" → thêm **§9 tờ trình duyệt**: việc / vì sao · bảng số đã biết (6 nguồn, V0 từ `ket_qua.json`) · EXP-033 thêm gì · bảng đối chiếu góp ý Copilot / GPT (đúng / sai + bằng chứng) · chi phí / rủi ro · 3 câu quyết · bước sau duyệt. Nội dung kỹ thuật §1–§8 không đổi. Chờ Andy duyệt |
