# ALN-RPT-029 — Kế hoạch bộ train "chuẩn AutoLine v1": học theo chuẩn nào · số lượng · nguồn · ai tạo · cách tạo · chống rò
ID: ALN-RPT-029 | Version: v0.1 | Status: APPROVED | Date: 2026-11-06
Truy vết: SRS-CS-001 (khai báo lớp) · SRS-DATA-001 · SRS-DATA-002 · QĐ 89 (gộp train được, ghi nguồn) · QĐ 92 · QĐ 107 · QĐ 114 · QĐ 138 · QĐ 152 · QĐ 153 · [ALN-REF-015](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) · [ALN-RPT-010](../ALN-RPT-010_20261102_BIEN_BAN_PILOT_T11_LINEVUE/README.md) · [ALN-EXP-039](../../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/README.md) | Bước pipeline: 2 (Define class) · 9–10 (Stage 1 → Stage 2)
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)

Yêu cầu Andy (phiên 25, nguyên văn): *"báo cáo kế hoạch làm bộ mới này train học tiêu chuẩn thế nào, số lượng, nguồn lấy từ đâu, ai tạo, cách tạo thế nào hạn chế leak mà có thể học được toàn bộ vết hay defect từ hydro và linevue hiện nay."*
Bối cảnh trao đổi (phiên 25, **chưa là QĐ**): hướng Andy = **pretrain + train lại RF-DETR theo chuẩn lớp có định nghĩa rõ** (Hydro không phủ vết LineVue); ghép GPT / Qwen zero-shot để tăng recall; Andy + Claude (+ AI tư vấn) quyết, không chờ khách.

## 1. Tóm tắt
- **Bộ mới = bộ TRAIN (nhãn người đã duyệt), không phải gold.** Gold (E3 · `_09` · Q4) giữ vai thước đo, vẽ lại **mù** theo chuẩn mới, **không bao giờ train**.
- **Chuẩn học:** "chuẩn AutoLine v1" hai tầng — máy học **nhóm lớn**, lớp chi tiết = 7 lớp Hydro (+ lớp ứng viên gouge / nick nếu đo thấy tách được); vết dài **chia đoạn**.
- **Nguồn:** Hydro 4.798 ảnh / 3.864 vết (đủ 7 lớp, vết to) + LineVue 43 ảnh nhãn Andy (pilot · E2 · L01) + 36 ảnh `old_old_defect_folder` (QĐ 152, có bent hiếm) + lô Stage 1 mới; ảnh LineVue chưa nhãn (chỉ video train) cho pretrain tự học.
- **Ai / cách:** Claude dựng nháp = **hợp** nhãn Andy cũ + box GPT đã lưu + box RF-DETR **out-of-fold** → CVAT; Andy duyệt từng box + rà cả ảnh + gán lớp chuẩn mới; mỗi box ghi nguồn; khoá sha.
- **Chống rò:** chia theo video (QĐ 153) + loại cụm khung gold (QĐ 114) + máy chặn vai trò gold / thước + nháp chỉ từ model chưa học ảnh đó + gold vẽ mù riêng.
- **Phase 1 ≈ 79 ảnh LineVue + Hydro quy đổi** → RF-DETR mới đầu tiên trong ~2–3 ngày (ước, V3); Phase 2 + 3–5 lô Stage 1.

## 2. Học theo tiêu chuẩn nào
### 2.1 Chuẩn lớp AutoLine v1 (DRAFT — chốt ở bước B1, Andy duyệt → QĐ)
| Nhóm lớn (máy học) | Lớp chi tiết | Định nghĩa gốc | Có ở Hydro | Có ở LineVue (nhãn Andy) | Tên GPT hay gọi (RPT-027 · EXP-039) |
|---|---|---|---|---|---|
| **G1 · Hư bề mặt** | long scratch | REF-015 §3.7 (rãnh mảnh dài theo sợi) | 515 vết | **139** (pilot 60 · E2 26 · L01 53) | LV: scratch · scraping · surface abrasion; HY: surface abrasion |
| | *gouge / nick (ứng viên)* | **mới** — khoét / khía ngắn cục bộ, mất kim loại, sợi không bẹp | — | chưa tách (đang nằm trong long scratch / crushed) | LV: gouge · strand gouging (85); HY: gouge (42, rải lớp) |
| **G2 · Biến dạng / đứt / xếp sợi** | crushed | REF-015 §3.6 | 399 | 18 (pilot 12 · L01 6) | strand damage · broken strand · gouge |
| | broken strand | REF-015 §3.3 | 580 | 0 | broken strand (40 % đúng) |
| | bent strand | REF-015 §3.1 + H-01 | 163 | 0 (36 ảnh QĐ 152 có bent — chưa vẽ) | broken strand |
| | spaced strand | REF-015 §3.2 + H-01 / H-04 | **1.309** | 0 | loose strand · strand separation · birdcaging |
| **G3 · Vật bám / nhiệt** | deposit | REF-015 §3.5 | 610 | 11 | surface abrasion · surface damage · corrosion |
| | welded strand | REF-015 §3.4 + H-02 / H-03 | 288 | 1 | strand damage · broken strand |
- Lý do nhóm: các cặp hay nhầm nằm **trong** cùng nhóm (welded ↔ broken, deposit ↔ welded, spaced ↔ bent) — trừ crushed ↔ long scratch (giữa G1 và G2) → luật ranh giới riêng (QĐ 138) + đo lại khi vẽ.
- **gouge / nick** chỉ thành lớp nếu Andy vẽ 2 lần cách vài ngày đồng thuận đủ (ngưỡng chốt ở B1); không đạt → gộp long scratch, ghi chú.
- Mức light / important Hydro giữ làm **thuộc tính**, không thành lớp.

### 2.2 Quy ước vẽ box (đổi so pilot T11)
| Mục | Pilot T11 (cũ) | Chuẩn v1 |
|---|---|---|
| Vết dài | 1 box dài cả vết | **chia đoạn** nối tiếp, mỗi đoạn ~150–250 px theo chiều dài (số chốt ở B1) |
| Vết mảnh < 20 px | vẽ như thường | vẽ, box ôm sát; ghi bề rộng |
| Không chắc | `bat_dinh` | giữ `bat_dinh` (không train), lý do bắt buộc |
| Chấm đen | không vẽ (QĐ 83) | giữ |
| Nguồn box | — | **bắt buộc**: `may_giu` · `may_sua` · `nguoi_them` (+ máy nào: GPT / RF-DETR / Andy cũ) |

## 3. Nguồn và số lượng
### 3.1 Hydro (CableInspect-AD, `data/raw/cableinspect_ad`) — nhãn chuyên gia
| Lớp | Vết | Ảnh | Bề rộng TV (p10) px | Dài TV px | < 20 px |
|---|---|---|---|---|---|
| spaced strand | 1.309 | 1.249 | 130 (81) | 463 | 0 |
| deposit | 610 | 542 | 104 (42) | 196 | 2 |
| broken strand | 580 | 492 | 56 (35) | 287 | 2 |
| long scratch | 515 | 419 | 59 (36) | 741 | 7 |
| crushed | 399 | 385 | 64 (37) | 139 | 1 |
| welded strand | 288 | 288 | 110 (68) | 159 | 6 |
| bent strand | 163 | 163 | 83 (42) | 361 | 0 |
| **Tổng** | **3.864** | 2.639 / 4.798 | | | 18 |
Số V0 (đọc `cable_1/2/3.json`). Chia sẵn 5 fold theo **nhóm vết** (`projects/autoline/split/split_hydro_lock.json`, FID-001 v1.1). Dùng: (a) **khởi tạo** (đã có: `rfdetr_hydro_cal_production` 1 lớp); (b) **train chung** sau khi quy đổi sang chuẩn v1 (7 lớp → nhóm G1–G3, 1–1), ghi nguồn (QĐ 89); giữ 1 fold Hydro làm thước Hydro.

### 3.2 LineVue (`data/raw/linevue`, 2.241 ảnh, chỉ ảnh — QĐ 10)
| Bộ | Ảnh | Box hiện có (QĐ 138) | Vai trò trong kế hoạch |
|---|---|---|---|
| Pilot T11 (bỏ P17 / P19) | 23 | 82: long scratch 60 · crushed 12 · deposit 9 · welded 1 (bề rộng TV 28 px) | **train** — vẽ lại có hỗ trợ |
| E2 | 10 | 27: long scratch 26 · deposit 1 | **train** |
| L01 | 10 | 60: long scratch 53 · crushed 6 · deposit 1 | **train** |
| `old_old_defect_folder` (QĐ 152, CVAT task 56) | 36 | chưa vẽ (ALN-189) — có **bent** hiếm (C38) | **train** |
| Lô Stage 1 mới (chỉ video train) | 10 / lô | — | **train**, phase 2 |
| Ảnh chưa nhãn, video train (trừ cụm gold) | ~2.000 (ước; số chính xác tính ở B3b) | — | **pretrain tự học** backbone (B3b) |
| Gold E3 | 20 | 60 | **thước** — vẽ lại MÙ, không train |
| Q4 (EXP-032) | 30 | 55 | **thước** — vẽ lại MÙ, không train |
| `_09` (nghiệm thu) | 10 | 23 điểm Andy | **thước** — chấm điểm lại theo chuẩn mới |
| Video `_14` · cụm khung gold | — | — | **không dùng** |

### 3.3 Mục tiêu số lượng
| Phase | LineVue train | Hydro | Mục tiêu |
|---|---|---|---|
| 1 | 43 + 36 = **79 ảnh** | toàn bộ fold train (quy đổi) | RF-DETR mới đầu tiên; so `p23_hydro1_s0` trên Q4 / `_09` |
| 2 | + 3–5 lô Stage 1 = **~110–130 ảnh** | như trên | đạt tiêu chí bàn giao (đề xuất: R tâm ≥ 0,90 · precision thật ≥ 0,60 · công người ≤ 50 % vẽ tay) |
- Mục tiêu tối thiểu (đề xuất, chốt ở B1): mỗi lớp chi tiết LineVue có ≥ 50 vết; lớp LineVue không có (broken · spaced · bent) **học từ Hydro**; lớp chỉ LineVue có (gouge / nick nếu thành lớp) phải đủ từ LineVue — ưu tiên chọn ảnh lô Stage 1 nơi GPT gọi tên họ gouge / scrape (RPT-026 Phụ lục A có ID).

## 4. Ai tạo, tạo thế nào
| Bước | Việc | Ai | Ra |
|---|---|---|---|
| B1 | Chuẩn lớp v1 + quy ước box (REF mới, ảnh mẫu Hydro + LineVue) | Claude viết · **Andy duyệt → QĐ** | REF chuẩn v1 |
| B2a | Nháp cho 79 ảnh train: **hợp** (chỉ bỏ box trùng gần hết, không ưu tiên nguồn) của (1) nhãn Andy cũ · (2) box GPT đã lưu (E1 v2.2 / v2.3, Stage 1 L01) · (3) box RF-DETR **out-of-fold** | Claude (0 USD; GPU ~1 giờ nếu phải train fold) | task CVAT 3 màu + trang ảnh / Excel có ID |
| B2b | Duyệt từng box (giữ / sửa / xoá / chia đoạn) → **rà cả ảnh** tìm vết thiếu → gán lớp chuẩn v1 → ghi giờ | **Andy** (~1–2 giờ, ước) | nhãn train v1 |
| B2c | Khoá sha · đăng ký `configs/data_sources.yaml` (vai trò `train`) · DATASET_TABLE | Claude | bộ "chuẩn v1 – train" |
| B2d | Gold E3 · Q4 vẽ lại **mù** (không nháp) theo chuẩn v1; `_09` chấm điểm lại | **Andy** | thước v1 |
| B3b | Pretrain tự học backbone trên ảnh LineVue chưa nhãn (video train) — thử khả thi trước | Claude (GPU vài giờ, chưa kiểm) | backbone LineVue |
| B4 | Train RF-DETR: khởi tạo Hydro 1 lớp (± backbone B3b), dữ liệu = LineVue v1 + Hydro quy đổi; 3 seed | Claude (GPU ~nửa ngày) | model v1 + báo cáo so model cũ |
| B5 | Luật gộp nháp mới (ưu tiên RF-DETR / hợp có lọc) + GPT ghép | Claude | cấu hình pipeline v1 |
Mỗi B2 / B3b / B4 là EXP riêng: README DRAFT → **Andy APPROVE (QĐ 109)** → chạy → báo cáo + sổ cái.

## 5. Chống rò (leak)
| Rủi ro | Luật | Máy chặn |
|---|---|---|
| Ảnh gold / thước vào train | chia theo **video** (QĐ 153); E3 · Q4 · `_09` vai trò `gold` / `thuoc_quyet_dinh` | `configs/gold_registry.yaml` `chan_train_vai_tro` · `leak_guard` |
| Ảnh **cùng cụm khung** với gold (gần như trùng) | loại cả cụm (QĐ 114; vd P17, P19) | guard gom cụm toàn kho (FID-013 v1.2 §3.3b) |
| Nháp RF-DETR "nhớ bài" | box nháp cho ảnh X chỉ từ model **chưa học X** (out-of-fold); `p23_hydro1` không dùng cho pilot | ghi `model_nguon` + danh sách ảnh học của model vào từng box; test kiểm giao rỗng |
| Thước bị kéo về máy | gold / Q4 vẽ **mù**, tách task, không mở nháp | task CVAT riêng, không có lớp nháp |
| Pretrain tự học thấy ảnh gold | B3b chỉ lấy ảnh **video train**, trừ cụm gold | dùng chung guard ở trên |
| Hydro: model khởi tạo CAL đã học Hydro theo phép chia **Auto_Label** (khác fold AutoLine) | số trên fold Hydro giữ lại **không sạch** nếu trùng ảnh CAL đã học → **cần kiểm giao** trước khi báo số Hydro; số LineVue không ảnh hưởng | kiểm ở B4 (chưa làm) |
| Nhãn LineVue v1.5 LVL | **cấm** (QĐ 92) | `configs/cam_dung.yaml` |
| Tên GPT thành nhãn | tên GPT chỉ là gợi ý (EXP-039: tên đổi nghĩa theo bộ) — lớp do Andy gán | — |

## 6. Có học được toàn bộ vết Hydro + LineVue không
| Loại vết | Học từ | Đủ chưa (Phase 1) |
|---|---|---|
| Vết mảnh dài trên mặt sợi (LineVue chủ đạo) | LineVue v1 (~139+ box, chia đoạn → nhiều hơn) + Hydro long scratch 515 | **gần đủ**; cỡ LineVue nhỏ (TV 28 px) — cần ảnh vào đủ phân giải (kiểm cỡ đầu vào RF-DETR ở B4) |
| Khoét / khía ngắn (gouge / nick) | LineVue (sau B1) | **chưa** — cần lô Stage 1 chọn theo ID GPT |
| Dập / bẹp (crushed) | Hydro 399 + LineVue 18 | Hydro đủ; LineVue ít, ranh giới với scratch còn mơ hồ |
| Đứt / bung / cong / hở sợi | Hydro (broken 580 · spaced 1.309 · bent 163) + 36 ảnh QĐ 152 | Hydro đủ; **LineVue chưa có mẫu** → máy học từ Hydro, chưa đo được trên LineVue |
| Vật bám / hàn | Hydro (deposit 610 · welded 288) + LineVue 12 | Hydro đủ; LineVue ít |
→ Train chung Hydro + LineVue cho phép model **thấy đủ 7 lớp**; điểm yếu là các lớp chỉ có trên một bộ (đo trên bộ kia chưa được).

## 7. Thứ tự, thời gian (ước V3), điểm Andy quyết
| Bước | Thời gian | Andy quyết |
|---|---|---|
| B1 chuẩn v1 | ~1 phiên Claude + 30–60 phút Andy | **QĐ chuẩn v1** (thay REF-015, cập nhật bộ FINAL) |
| B2a–c bộ train | ~1 phiên Claude + **1–2 giờ Andy** | duyệt README EXP B2 |
| B2d thước mù | ~1–2 giờ Andy (song song) | — |
| B3b pretrain tự học | thử khả thi 1 phiên + vài giờ GPU | duyệt README EXP B3b |
| B4 train + so | ~nửa ngày GPU | duyệt README EXP B4; đọc kết quả |
| Phase 2 lô Stage 1 | ~1–1,5 giờ / lô | mỗi lô |
Đường găng: **B1 → B2b → B4** ≈ 2–3 ngày nếu Andy làm 1–2 giờ / ngày.

## 8. Andy cần chốt
1. Duyệt hướng: bộ train chuẩn v1 (phase 1 = 79 ảnh LineVue + Hydro quy đổi), gold vẽ mù riêng.
2. Chuẩn hai tầng (G1–G3) + gouge / nick là **ứng viên** (đo 2 lần mới thành lớp).
3. Quy ước chia đoạn vết dài (độ dài đoạn chốt ở B1).
4. Tiêu chí bàn giao đề xuất: R tâm ≥ 0,90 · precision thật ≥ 0,60 · công người ≤ 50 % vẽ tay · lớp nhóm đúng ≥ 0,85.

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-06 | DRAFT — kế hoạch theo yêu cầu Andy phiên 25; số Hydro / LineVue đọc từ tệp (V0), thời gian là ước (V3); chờ Andy duyệt |
| v0.1 APPROVED | 2026-11-06 | Andy "duyệt all" (phiên 25) → **QĐ 160** ([nguồn](../../source/20261106_andy_aln_qd160_duyet_exp041_rpt029.md)) |
