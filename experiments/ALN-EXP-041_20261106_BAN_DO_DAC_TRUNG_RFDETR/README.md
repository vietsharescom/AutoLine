# ALN-EXP-041 — Bản đồ đặc trưng từng lớp RF-DETR (Hydro + LineVue): RF-DETR "gọi" lớp nào cho vết thế nào — so GPT và người
ID: ALN-EXP-041 | Version: v1.0 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-001 (khai báo lớp) · [ALN-RPT-031](../../docs/records/reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/README.md) (cùng cách cho GPT) · [ALN-EXP-040](../ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/README.md) · [ALN-RPT-029](../../docs/records/reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) (B1) · QĐ 92 · QĐ 109 | Bước pipeline: 2 · J01
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-041 -- python experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/rf.py --buoc <du_doan|ban_do>` | Phần nặng: `runs/ALN-EXP-041/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-193** | Train? **KHÔNG** (chỉ dự đoán bằng checkpoint có sẵn) | Chỉ số chính: chân dung số đo + giống hình từng lớp RF-DETR × bộ
Stage: 0

## 1. Mục tiêu
Andy phiên 25: *"… sẽ tạo ra bản đồ đặc trưng cho từng defect do chính thuật toán gpt làm. tương tự làm vậy với rf detr"*. RPT-031 đã làm cho GPT (0 USD, dữ liệu có sẵn). Với RF-DETR phải **chạy dự đoán mới** → EXP này.
- **Q1:** RF-DETR 7 lớp Hydro gán mỗi lớp cho vết có cỡ / dạng / hình nào — trên Hydro và trên **LineVue** (miền lạ)?
- **Q2:** cùng vị trí, lớp RF-DETR ↔ tên GPT ↔ lớp người khớp / lệch thế nào?
- **Q3:** RF-DETR 1 lớp (pipeline v0) coi "vết" là dạng nào trên LineVue (cỡ, hình) — so box Andy?

## 2. Kết quả trước đây
| Nguồn | Số |
|---|---|
| EXP-040 (che ô) | RF-DETR 7 lớp đúng lớp chuyên gia 76 / 99 box Hydro (đã học Hydro → lạc quan); nhầm bent → spaced 7 / 17 |
| RPT-031 | GPT: tên theo cỡ / dạng; cùng tên khác bộ giống hình 0,57–0,66; LineVue scratch / gouge / scrape một dạng |
| EXP-027 / 033 | RF-DETR 1 lớp `p23_hydro1_s0`: R tâm ~0,76–0,82, box lệch vết dài |

## 3. Kế hoạch + mức ghi trước
### 3.1 Model (checkpoint có sẵn, không train)
| Model | Tệp | Ghi chú |
|---|---|---|
| RF-DETR Small **7 lớp Hydro** | `models/rfdetr_hydro_lvl_exp010/box_s0/checkpoint_best_total.pth` | khởi tạo hydro7 (EXP-022); đã học ảnh Hydro → số trên Hydro chỉ để mô tả |
| RF-DETR Small **1 lớp** pipeline v0 | `runs/ALN-EXP-027/models/p23_hydro1_s0/last.ckpt` | đã học pilot → chỉ dự đoán trên E2 + L01 (chưa học) |
Không dùng `baseline_a_lvl_exp056` (QĐ 92).

### 3.2 Ảnh
| Bộ | Ảnh | Model chạy |
|---|---|---|
| Hydro E1 | 258 khung (226 có vết + 32 sạch; như EXP-039) | 7 lớp |
| LineVue bộ train | pilot 23 · E2 10 · L01 10 | 7 lớp (cả 43) · 1 lớp (chỉ E2 + L01) |
**Không** chạy trên gold E3 · Q4 · `_09` · `_14`.

### 3.3 Bước
1. `du_doan`: chạy theo ô vuông như pipeline (`stage1_lo` / EXP-027: ô 512, chồng, NMS), ngưỡng điểm 0,3 (= gate pipeline v0); giữ box + lớp + điểm. Ghép mỗi box RF-DETR với box GPT (EXP-039 / RPT-026 log) và box người (chuyên gia Hydro / Andy) cùng ảnh theo **luật ghép tâm E1** (`tim_vung.tam_trong`).
2. `ban_do`: với mỗi **lớp RF-DETR × bộ** (≥ 5 box): đo cùng 7 đặc điểm EXP-040 · Cohen d giữa lớp · giống hình DINOv2 · 8 ảnh điển hình → bảng như RPT-031 §2–5; thêm ma trận **lớp RF-DETR × tên GPT × lớp người** tại cùng vị trí.

### 3.4 Kỳ vọng (ghi trước)
- Trên Hydro: lớp RF-DETR bám lớp chuyên gia (đã học) — giống hình giữa lớp **cao hơn** GPT (vì học từ người).
- Trên LineVue: RF-DETR 7 lớp dồn phần lớn box vào **long scratch / spaced** (miền lạ, vết mảnh); ít deposit / welded.
- RF-DETR 1 lớp trên E2 + L01: box hẹp dài như vết Andy (rộng TV ~25–35 px).
- Trái kỳ vọng ghi đúng số ra.

### 3.5 Chi phí · thời gian
0 USD · GPU ~10–20 phút · ~1 phiên.

## 4. Rủi ro / giới hạn
- Model 7 lớp đã học Hydro → chân dung trên Hydro phản ánh **nhãn người nó học**, không độc lập.
- LineVue chỉ 43 ảnh (bộ train) → lớp hiếm có thể < 5 box, không phân tích.
- Đặc điểm "sáng / tối, bão hoà so vành" nhiễu với box to ôm cả cáp (đính chính EXP-040 §6).

### Giới hạn gold E3
Không dùng gold E3 / Q4 / `_09` → cờ `CUNG_VIDEO_KHAC_KHUNG` (FID-013 v1.2 §3.3b-5) **không áp dụng**.

## 5. Kết quả
Chạy 2026-11-06 (V0): `run-du_doan` (7 lớp: 301 ảnh · 1.447 box; 1 lớp: 20 ảnh · 76 box) → `run-ban_do` FAILED (khoá JSON kiểu tuple — lỗi code) → `run-ban_do2` (sửa, chạy lại). 0 USD. Số: [ket_qua.json](ket_qua.json) · hình [figs/h3_dien_hinh.png](figs/h3_dien_hinh.png) · [figs/h2_giong_hinh.png](figs/h2_giong_hinh.png).
**Kết luận (§13.1): ĐẠT** về chạy; kết quả chính: **RF-DETR 7 lớp Hydro trên LineVue bắn vào phụ kiện (bu-lông, kẹp), không vào cáp.**
**Giới hạn ghép GPT:** ảnh LineVue bộ train **không có box GPT có tên** (box GPT có tên ở RPT-026 thuộc ảnh khác) → cột GPT LineVue = "–".

![RF-DETR từng lớp](figs/h3_dien_hinh.png)

| Model · bộ · lớp RF-DETR | Box | Rộng × dài TV px | Người tại box (đông nhất) | GPT tại box |
|---|---|---|---|---|
| 7 lớp · Hydro · spaced | 258 | 120 × 417 | spaced 202 · không trúng 27 | – 118 · khác 72 · hư sợi 61 |
| 7 lớp · Hydro · broken | 159 | 40 × 134 | broken 87 · không trúng 29 · bent 18 | hư sợi 90 |
| 7 lớp · Hydro · deposit | 118 | 65 × 152 | **deposit 90** | **abrasion 48** · khác 24 |
| 7 lớp · Hydro · welded | 84 | 68 × 127 | welded 59 · broken 10 | hư sợi 66 |
| 7 lớp · Hydro · long scratch | 77 | 87 × 445 | **long scratch 72** | **abrasion 55** |
| 7 lớp · Hydro · crushed | 53 | 51 × 108 | crushed 33 · welded 7 | hư sợi 31 · gouge 10 |
| 7 lớp · Hydro · bent | 18 | 75 × 307 | bent 8 · spaced 7 | hư sợi 11 |
| 7 lớp · **LineVue** · deposit | **444** | 53 × 72 | **không trúng 442** | – |
| 7 lớp · LineVue · broken | 109 | 62 × 129 | không trúng 109 | – |
| 7 lớp · LineVue · spaced | 48 | 259 × 493 | không trúng 42 · long scratch 6 | – |
| 7 lớp · LineVue · welded | 45 | 46 × 67 | không trúng 44 | – |
| 7 lớp · LineVue · crushed | 34 | 45 × 83 | không trúng 33 | – |
| **1 lớp p23 · LineVue (E2 + L01)** | 76 | 46 × 140 | **long scratch 38** · không trúng 35 | – |

## 6. Đánh giá
| Kỳ vọng §3.4 | Kết quả | Đạt? |
|---|---|---|
| Hydro: lớp RF-DETR bám lớp chuyên gia | deposit 90 / 118 · long scratch 72 / 77 · spaced 202 / 258 · welded 59 / 84 · crushed 33 / 53 · broken 87 / 159 · bent 8 / 18 (đã học Hydro) | ✅ |
| LineVue: dồn vào long scratch / spaced | dồn vào **deposit (444)** — **trên bu-lông / kẹp**, gần như không box nào trúng vết Andy | ❌ |
| 1 lớp trên E2 + L01: box hẹp dài như vết Andy | 46 × 140, dài / rộng 3,2; 38 / 76 trúng long scratch Andy | ✅ một phần |
**Đọc:**
1. **RF-DETR có "định nghĩa" lớp rõ khi học đúng miền** (Hydro): mỗi lớp ứng một dạng — deposit = mảng bám tối; long scratch = vạch dài trên cả đoạn cáp; welded = cục chảy; crushed = chỗ bẹp gọn (ảnh điển hình §5). Khác GPT: cùng các vết đó GPT gọi chung *abrasion* (deposit **và** long scratch) hoặc *hư sợi* (welded · broken · crushed).
2. **Sang LineVue, model 7 lớp Hydro không dùng được:** bắn **bu-lông → deposit / welded**, **tấm kẹp → broken / crushed**, đoạn cáp to → spaced. Đây là bằng chứng mạnh nhất cho khác miền Hydro ↔ LineVue (cùng EXP-040 DINOv2).
3. **Model 1 lớp học thêm 23 ảnh pilot LineVue** đã chuyển sang bắn đúng **vạch mảnh trên cáp** (một nửa trúng vết Andy, phần "không trúng" cần xem — có thể vết Andy chưa vẽ, như RPT-025). → Ủng hộ hướng RPT-029: **học thêm nhãn LineVue theo chuẩn rõ** là cách RF-DETR có "định nghĩa" đúng cho LineVue.

## 7. Việc tiếp
- B1 (ALN-195): định nghĩa lớp chuẩn v1 dùng ảnh điển hình RF-DETR Hydro (§5) làm mẫu lớp Hydro; LineVue dùng nhãn Andy.
- Khi train lại (B4): crop sát dải cáp / loại vùng phụ kiện để model không học bu-lông, kẹp (lọc dải cáp như pipeline v0).
- Andy xem hình (phiên 25): *"detect này sai trầm trọng"* — đồng ý. Nguyên nhân: (1) model chỉ học Hydro (cáp trên nền xanh, không có phụ kiện) → bu-lông = deposit / welded, tấm kẹp = broken / crushed; (2) EXP này cố ý chạy cả ảnh, **không lọc dải cáp** như pipeline v0; (3) model này **không** phải model pipeline (pipeline dùng 1 lớp p23). Đưa vào B4 (ALN-199): **có ảnh LineVue + phụ kiện làm nền âm** trong bộ train · **crop / lọc dải cáp** khi train và chạy · **thước chấm cả box thừa trên phụ kiện**.

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-06 | DRAFT — phần RF-DETR của yêu cầu Andy phiên 25 ("tương tự làm vậy với rf detr"); chờ Andy duyệt README (QĐ 109) |
| v0.1 APPROVED | 2026-11-06 | Andy "duyệt all" (phiên 25) → **QĐ 160** ([nguồn](../../docs/records/source/20261106_andy_aln_qd160_duyet_exp041_rpt029.md)) |
| v1.0 DONE | 2026-11-06 | Chạy 0 USD · RF 7 lớp Hydro trên LineVue bắn phụ kiện; RF 1 lớp p23 bắn vạch mảnh trên cáp |
