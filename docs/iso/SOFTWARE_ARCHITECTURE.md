# SOFTWARE_ARCHITECTURE.md — Kiến trúc + thiết kế AutoLine | ISO/IEC/IEEE 42010 + 1016 | v1.3 APPROVED
# Version History:
# v1.3a 2026-11-13  QĐ 268 (CONS-040 v1.5): nháp Stage 1 lô 2+ = Hạng 1 (B3 chỉ RF, lọc trùng IoU) — dòng nguồn nháp §2.
# v1.3  2026-11-02  QĐ 93 (ALN-CONS-040 v1.0): model nền = ứng viên chuyển miền (A3 / A4); nguồn nháp cold start = GPT, không union ở cold start (A6); kiến trúc model 4 tầng định hướng (X10); checkpoint A khoá (QĐ 92).
# v1.2  2026-10-31  QĐ 55 (Andy "ok hết", ALN-118 phần kiến trúc): T1 theo QĐ 25 — bỏ holdout Hydro (thay QĐ 15).
# v1.1  2026-10-29  QĐ 18 (Andy tin #52): luật 6 + §5 T2 bỏ lớp `other` — chỉ 7 lớp Hydro.
# v1.0  2026-10-29  **APPROVED** — Andy duyệt PA-001 (phiên ALN tin #43–#46 — source/20261029_andy_aln_duyet_pa001.md, QĐ 16). Nội dung = v0.7 (+ T1 QĐ 15). Chi tiết theo tầng (§5) điền khi viết FID.
# v0.7  2026-10-29  Phiên ALN (Andy tin #18 "Cho sửa tất cả"): QĐ 12 — nhánh dự phòng = người tự gán (§1) · §3 + luật 8 gỡ ràng buộc an toàn / luật 9 prompt khoá bằng test (ALN-REF-008 §11b) ·
#                   §5 mặc định thiết kế T2 (tìm vùng trước, gọi tên sau; detector cả ảnh vs ô = EXP — SRS-S1-008) · §4b dữ liệu đã nhập + `configs/data_sources.yaml` + `models/`.
# v0.6  2026-10-29  Phiên Claude LVL (LVL #2273): T1 gold theo QĐ 10.
# v0.5  2026-10-29  Phiên Claude LVL (LVL #2266): QĐ 8 — luật 2 DS-007, luật 5 giao khách khác.
# v0.4  2026-10-29  Phiên Claude LVL (LVL #2261): §4b K-2 chốt giữ quy ước LVL (QĐ 7) — dòng v0.3 dưới ghi "chờ Andy" là lúc đó.
# v0.3  2026-10-29  Theo góp ý kiến trúc 8 điểm (ALN-REF-003 GOP_Y_KIEN_TRUC) + QĐ 5 pipeline "C có điều kiện": 2 mức model (§1, K-1 duyệt gián tiếp qua QĐ 5);
#                   quy ước cấu hình / kho giữ như LVL (K-2 — đề xuất, chờ Andy); xếp lại module theo tầng (prep / fuse → T2); thêm anchors / class_card /
#                   cvat_client / batch_select / data_roles / promotion; luật 1 hai lớp (khoá gold + split_audit); luật 2 cổng `usage` (`train_candidate`, không `gold` — AIMS §13.2 D2, theo góp ý bản cuối `413b5947…`); luật 4 kiểm bằng test.
# v0.2  2026-10-29  Luật 2 / 5 / 6 theo SRS v0.2 (gộp train có điều kiện DATA-013; model Hydro giao Kinectrics; chỉ số chính 7 lớp Hydro).
# v0.1  2026-10-28  Kiến trúc ngắn A1 (LVL-RPT-041 §7.1): tầng theo slide James + kho dữ liệu + luật tuyệt đối. Chưa có code (`src/autoline/` rỗng) — module chép ở A3. Yêu cầu (CÁI GÌ): SRS.md.
# Chuẩn tham chiếu: ISO/IEC/IEEE 42010 (kiến trúc), 1016 (thiết kế) — khung, không xin chứng nhận.
# Hình: docs/iso/fig/ — mỗi hình phải được chèn ở đây bằng cú pháp ảnh markdown trỏ `fig/<tên>.png` (check_docs kiểm).
# ============================================================================

## 1. TỔNG QUAN
Vòng tự gán nhãn theo slide James (SRS §3): **cold start** mỗi lớp mỗi dự án → **Stage 1** (nháp, người sửa CVAT) → **Stage 2** (model pre-label nháp, retrain khi đủ nhãn mới, giữ khi tốt hơn trên gold). Một **dự án** = một `project_id` (đầu tiên: `autoline` — dữ liệu LineVue, chuẩn lớp Hydro). Bản Phase 1 = một người dùng, một lệnh (SRS-P1-001).
**Pipeline "C có điều kiện" (QĐ 5)** — **2 mức model** (thiết kế mới theo SRS-DATA-013 / S1-003; **cần FID riêng trước khi code**, trước A6):
| Mức | Train trên | Thuộc về | Dùng làm | Giữ khi |
|---|---|---|---|---|
| **(a) Model nền** | kho gộp có phiên bản (SRS-DATA-011) — chỉ nguồn có `usage` chứa `train_candidate` và không chứa `gold` | không thuộc riêng khách nào; có phiên bản + sổ nguồn dữ liệu + licence | **[QĐ 93] ứng viên chuyển miền** — chỉ chạy kỹ thuật có phạm vi duyệt, không vào workflow trước cổng vận hành (SRS-S1-003, CONS-040 A3 / A4); không phải nguồn nháp chính mặc định; khởi điểm cho model dự án | tốt hơn phiên bản trước trên gold các dự án đã có |
| **(b) Model dự án** | nhãn đã kiểm của `project_id` (+ khởi từ model nền) | một `project_id` | Stage 2 của dự án (SL2) | tốt hơn trên **gold của dự án đó** (ACC-01) |
Nguồn nháp theo thứ tự **[QĐ 93]**: cold start = **GPT zero-shot** (Qwen không tìm vết — chỉ dải cáp, F06) · **không union / cascade ở cold start** (CONS-040 A6) · model nền Hydro = ứng viên (A3 / A4) · Stage 2 = detector học nhãn khách đã duyệt, chuyển giao qua benchmark mỗi ảnh một nguồn (A6) · nhánh dự phòng = **người tự gán**. Checkpoint A (RF-DETR train trên nhãn LineVue v1.5): **KHOÁ QĐ 92 — cấm dùng**. Định hướng model 4 tầng: định vị (không lớp) · phân loại theo hồ sơ · hình học · kiểm soát; model gặp lớp không hỗ trợ → `model_unsupported_class` (X10). Đổi nguồn nháp mặc định chỉ sau thí nghiệm phân xử vẽ tay / A / C (SRS-S1-004). **[QĐ 268, 2026-11-13] Stage 1 từ lô 2: nháp = Hạng 1 (B3 chỉ RF)** — RF-DETR p23 + lọc trùng IoU ≥ 0,5 (NMS + U2), GPT tắt (`configs/stage1_nhap.yaml` `hang1_b3_qd268`, `scripts/stage1_lo.py` `lay_nhap_iou` / `gop_u2_iou`, test `tests/test_stage1_hang1.py`); cold start lô 1 giữ GPT zero-shot. Căn cứ ALN-RPT-039; hướng tiếp CONS-065 §0A.3.

**[QĐ 319, 2026-11-14] KIẾN TRÚC ĐÍCH HIỆN HÀNH** — [lưu đồ v1.0](../records/Andy_Note/KIEN_TRUC_DICH_QD319.png) · [RPT-046 §4a](../records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md) (thay câu "không union ở cold start" ở trên — nay mọi nguồn candidate cùng chạy, ghi lineage):
| Khối | Làm gì | Thiết kế |
|---|---|---|
| Chia data | DEV · CALIB · GOLD v1 · tập đo công, theo video, trước khi xem nháp | QĐ 319 |
| Tìm chỗ | RF-DETR 1 lớp (lưới vét) + pixel + GPT Discovery (cold start luôn · Stage 1 OOD / audit) → Candidate Store (đánh số · nguồn · gộp trùng · không xoá) | FID-023 (lineage) |
| Đo | hồ sơ cáp / miền = **nền** (thước) · đặc tính candidate = **trong box**, chuẩn hoá theo nền | FID-024 / FID-025 |
| Gọi tên | **cổng VLM** (GPT nay, Qwen sau): tên khoá enum cây lớp v1.1 · Decision Policy phối hợp GPT ↔ đặc tính VALIDATED · PREFILL theo lớp | **[FID-026](../features/ALN-FID-026_20261115_CONG_VLM_GOI_TEN.md) v0.1 DRAFT** |
| Người | L1 xác nhận / sửa / vẽ thêm, log giây · SAM 3 sau L1 | FID-022 |
| Cổng | good enough = chất lượng Gold + công người tập đo công · Stage 2 duyệt riêng | QĐ 319 |

## 2. CÁC TẦNG
| Tầng | Làm gì | SRS | Module (chép LVL ở A3 → đổi tên `autoline`; V0 docstring LVL) |
|---|---|---|---|
| T0 Dữ liệu + cấu hình | kho `data/raw/<nguồn>/` + manifest sha256 có `usage`; kho gộp có phiên bản; cấu hình dự án; chuẩn hoá S1–S5 + thu gọn khung video (qua EXP) | SRS-DATA-005…013, SRS-P1-003, SRS-CS-001 | `manifest` `data` `provenance` `project` `store` (3a / 3b) · chuẩn hoá / thu gọn khung: viết theo EXP N1 |
| T1 Gold + chia | **QĐ 25: Hydro không holdout — toàn bộ chia k-fold theo cụm, nhóm vết nguyên khối** (SRS-CS-002 v3.2; thay QĐ 15) · gold riêng dự án — **gold chính Hydro chia lại + bộ kiểm LineVue vẽ mới theo Hydro (QĐ 10)**, khoá sha256; split theo vết; chặn gold khỏi train; **holdout chạy một lần** — sổ lượt đọc, lệnh chấm lần hai bị từ chối | SRS-CS-002, SRS-CS-003, SRS-CS-009, SRS-DATA-012, SRS-NFR-006 | `gold` `split` `split_audit` (3b) |
| T2 Cold start / Stage 1 | khai lớp (anchors, class card) → nguồn nháp (zero-shot / model nền / dự phòng) → chuẩn bị ảnh cho nguồn nháp (`prep`: cắt dải cáp, ô, zoom) → SAM 3 mask → OBB → gộp nguồn nháp cho CVAT (`fuse`) → chấm trên gold → quyết định → người sửa CVAT | SRS-CS-001…007, SRS-S1-001…004, SRS-P1-006 | `anchors` `class_card` `prep` `fuse` `geometry` `masks` `score` `score_mask` `decide` `cvat_client` (3a / 3b) — VLM / SAM 3 ở A5 |
| T3 Stage 2 | chọn lô · vai trò dữ liệu · train model dự án (và model nền — FID riêng) → nháp → retrain due → giữ / bỏ (promotion) | SRS-S2-001…004, SRS-DATA-013 | `batch_select` `data_roles` `promotion` `stage2*` `rfdetr_tiles` (A6) |
| T4 Pipeline | một lệnh nối T0–T3, ghi lượt chạy | SRS-P1-001…003 | `monitor` (3a) + A6 |
Danh sách module = **dự kiến** theo tên ở LVL (`D:\LineVue_Label\src\lvl\`); chép đợt nào, sửa gì → [SO_KE_THUA.md](../records/SO_KE_THUA.md).

## 3. LUẬT TUYỆT ĐỐI (ABSOLUTE RULES)
**QĐ 275 (Andy Tin #1362, 2026-11-13) — chỉ luật 1 (gold không train) là chặn thật; luật 2 phần "nhãn LineVue v1.5" theo QĐ 92 giữ.** Luật 3–9 là **cách làm nên theo** — lệch thì cảnh báo + ghi lại, không dừng việc; licence ở luật 5 **không cần rà** (ghi nguồn khi biết). `leak_guard.preflight`: mã R20 / R23 / R25 / R29 / R31 + mọi lỗi nhắc gold + thiếu bằng chứng khi train → dừng; mã khác → `WARN`, làm tiếp.
1. **Gold không bao giờ vào train — hai lớp:** (a) `store` **khoá thư mục gold**: chỉ mở qua `gold.read_for_scoring` với `GOLD_KEY`, `store.path("gold")` không khoá → `IsolationError` (giữ cơ chế LVL — V0 `src/lvl/store.py`, `gold.py:12, 221, 284–288`) · (b) mọi lệnh train gọi `split_audit` kiểm giao nhau train / gold trước, đỏ thì dừng (SRS-CS-003). Cả hai có test.
2. **Lệnh train chỉ nhận nguồn có `usage` chứa `train_candidate` và không chứa `gold`** (giá trị theo AIMS §13.2 D2) trong manifest; thiếu / sai → lỗi, không cảnh báo — đây là cổng thay cho "cấm gộp" (SRS-DATA-013 điều kiện (a)–(f); nhãn LineVue chưa chấm lại theo Hydro **không** được gán `train_candidate`; DS-007 quyền đã duyệt — QĐ 8 — gán khi có dữ liệu + quy đổi).
3. **Nhãn Hydro chỉ đọc** — không ghi đè; khác ý → sổ bất đồng (SRS-DATA-002).
4. **Không đường dẫn cứng** tới dự án khác (`D:\LineVue_Label`, `D:\Auto_Label`, `projects/linevue`) trong code — đường dẫn vào qua cấu hình / manifest (SRS-NFR-003, SRS-NFR-004). **Kiểm bằng test:** grep `LineVue_Label` / `Auto_Label` / `projects/linevue` / `lvl` trong `src/` + `configs/` = 0 (danh sách kiểm 5 mục, AIMS §13.4) — viết test khi chép đợt 3a.
5. Mỗi model ghi **sổ nguồn dữ liệu + licence + phiên bản kho**; model có dữ liệu Hydro ghi attribution Hydro-Québec (SRS-NFR-001) và **được giao Kinectrics và khách khác** (QĐ 161, QĐ 3, QĐ 8); sổ licence ghi đủ nghĩa vụ (ghi nguồn, SAM License).
6. **Chỉ số chính = 7 lớp chuyên gia Hydro** (`class_id` = nhãn gốc `cable_*.json`); **không có `other`** — vết ngoài 7 lớp không vẽ / không tính (QĐ 18, SRS-DATA-001).
7. Nhãn xuất mang `project_id` + ontology + nguồn + bảng quy đổi (tên nguồn → đích) (SRS-NFR-005, SRS-NFR-007).
8. **Gỡ ràng buộc an toàn** (AIMS E12, ALN-REF-008 §11b(3)): đổi hành vi = **thêm tham số có mặc định giữ hành vi cũ** (vd IoU của `score` thành tham số, mặc định 0,5 theo E10); cấu hình mới = phiên bản mới + EXP mới; test cũ phải còn xanh.
9. **Prompt gửi model khoá bằng test snapshot** (ALN-REF-008 BH-P5): chuỗi gửi đi đúng câu chữ đã duyệt (SRS-CS-004), không chứa ghi chú `#` của yaml.

## 4. NGOÀI PHẠM VI KIẾN TRÚC
Deploy, nhiều người dùng, giao diện riêng ngoài CVAT.

## 4b. CODE Ở ĐÂU
| Đường dẫn | Nội dung |
|---|---|
| `src/autoline/` | package Python (namespace `autoline`, khai trong `pyproject.toml`) — A1: chỉ `__init__.py`; module chép theo đợt A3, mỗi tệp một dòng [SO_KE_THUA.md](../records/SO_KE_THUA.md) |
| `scripts/` | công cụ quy trình: `check_docs` · `hook_guard` · `session_digest` · `run_exp` · `progress` |
| `configs/pipeline_map.yaml` | bản đồ tầng / bước + kế hoạch (nguồn cho `scripts/progress.py`) |
| `configs/projects/<project_id>.project.yaml` | cấu hình dự án (lớp, prompt, ngưỡng) — **giữ quy ước LVL** (`pipeline.open_project` đọc đây — V0 `src/lvl/pipeline.py:987`) → ít sửa code; **K-2 chốt — QĐ 7** (tạo ở A4) |
| `projects/<project_id>/{data, gold, preds, scores, models, cache, logs, reports, state, split}` | kho theo dự án của `ProjectStore` (giữ quy ước LVL; ngoài git trừ cấu hình nhỏ) — tạo ở A3 / A4 |
| `tests/` | test công cụ + test code |
| `data/raw/<nguồn>/` · `models/` (ngoài git) | dữ liệu + model đã **nhập** (chép, không trỏ — AIMS D1), mỗi nguồn một `manifest_sha256.json`; danh mục ở `configs/data_sources.yaml` (ALN-DS-001…006, SAM 3, baseline A). Code đọc đường dẫn qua đây, không ghi cứng `D:\Auto_Label` / `D:\LineVue_Label` (luật 4) |
| Kế hoạch chép module | [SO_KE_THUA §A3](../records/SO_KE_THUA.md) (đợt 3a / 3b / 3c / 3d / không chép — theo ALN-RPT-002 PL-A, 48 module LVL) |

## 5. THIẾT KẾ CHI TIẾT THEO TẦNG (điền khi viết FID)
### Mặc định thiết kế đã biết trước FID (ALN-REF-008 §11b / §11c — bài học LVL; FID chi tiết hoá, không đổi lặng lẽ)
| Tầng | Mặc định | Căn cứ |
|---|---|---|
| T2 | **Tìm vùng trước, gọi tên sau:** box chấm 1 lớp `defect`, tên từ danh sách cố định **7 lớp Hydro** (QĐ 18) | SRS-S1-005 · BH-L1 / L2 |
| T2 | Prompt VLM trung tính + "Only consider the cable itself…"; không câu lọc ngầm | SRS-CS-004 · §11b |
| T2 | SAM 3 nhận **box** làm prompt (không điểm) | SRS-CS-005 · BH-X2 |
| T2 / T3 | Cách nhìn ảnh của detector (cả ảnh / ô dải cáp độ phân giải gốc) = **EXP, không mặc định** | SRS-S1-008 · BH-X1 |
| T2 | GPT không làm nguồn nháp chính (trần mềm ~2 box / ảnh); Qwen cho cổng zero-shot + benchmark, nạp tuần tự / NF4 trên GPU 6 GB | SRS-P1-005 / 006 · BH-X4 / X5 |
| T0 / T1 | Cắt dải cáp trước mọi nguồn nháp; chia + kiểm giao nhau theo **video + vết** | SRS-DATA-006 · CS-003 · BH-D1 / D3 / M9 |
