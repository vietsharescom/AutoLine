# ALN-RPT-021 — Kiểm định nghĩa "crushed" của Hydro so với cách gán trên LineVue (QĐ 138)
ID: ALN-RPT-021 | Version: v1.1 | Status: DONE | Date: 2026-11-05
Truy vết: SRS-DATA-001 · QĐ 138 · [ALN-CONS-047](../../consultations/ALN-CONS-047_20261105_CONSULTATION_REPORT_TONG_HOP_EXP029_GAN_LOP.md) Đ3 · [ALN-REF-007](../../references/ALN-REF-007_20261029_CHUAN_GAN_NHAN_HYDRO_BANG_S1_NGUYEN_VAN.md) · [ALN-REF-015](../../references/ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) · LVL-REF-007 §3.3 · FID-014 §3.14 Q5 · ALN-129 / ALN-176
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 0
Yêu cầu: Andy phiên 21 — *"kiểm tra ngay định nghĩa của hydro và nếu đúng thì ghi báo cáo và cải tiến sau. andy muốn dự án tiếp tục"*

## 0. Tóm tắt
| Câu hỏi | Trả lời |
|---|---|
| Hydro định nghĩa crushed bằng chữ thế nào? | **Không có câu định nghĩa.** Cả bảng S1 bài báo (tr. 16) lẫn trang dữ liệu mở Hydro-Québec chỉ **chia mức theo kích thước**: "crushed part / crushing smaller / larger than the width of a strand". Long scratch thì có mô tả: *"scratches along the electrical conductor"*, mức theo bề rộng ⅓ sợi (V1 — nguồn gốc). |
| Ảnh mẫu Hydro cho thấy gì? | **crushed** = vết **lõm / dập cục bộ**: mặt sáng bị ép phẳng, khía chữ V, thường vài chấm nối hàng · **long scratch** = **đường xước mảnh dài dọc dây** (V1 — Claude đọc ảnh, không phải chuyên gia). Khớp nghĩa từ "crushing" (ép, dập) và nhận định Andy "bị dập làm biến dạng dẹp, ngấn xuống". |
| Vết Andy gán crushed trên LineVue trông thế nào? | 8 mẫu ngẫu nhiên pilot: **phần lớn là vệt sáng dài dọc sợi**, nhìn gần như **không khác** 8 mẫu long scratch của chính Andy; vài mẫu (P08, P23) là **khía ngắn** có thể là crushed thật kiểu Hydro (V1). |
| Kết luận | Nhận định Andy (QĐ 138) **đúng với phần lớn mẫu**: trên LineVue nhãn "crushed" của Andy chủ yếu là vết xước dọc sợi → thuộc long scratch theo Hydro. **Không đúng cho mọi mẫu** → không đổi hàng loạt; khi chỉnh thì **xem từng box**. |
| Làm gì | Theo Andy "cải tiến sau": **chưa chỉnh nhãn** bây giờ; mở việc **ALN-176** (xem lại 139 box crushed trên CVAT theo FID-014 §3.14 Q5). Dự án tiếp tục với nhãn hiện tại, ghi rõ giới hạn crushed ở mọi kết quả theo lớp. |

## 1. Nguồn đã kiểm
| Nguồn | Nội dung về crushed | Mức |
|---|---|---|
| Bài báo CableInspect-AD (arXiv 2409.20353), bảng S1 tr. 16 — PDF gốc `ALN-REF-007/goc/` sha `43898a1e…`, tìm toàn văn "crush" | chỉ 2 dòng mức: *Light — Crushed part is smaller than the width of a strand · Important — … bigger …*; tr. 25 chỉ là ví dụ nhãn | V1 |
| Trang dữ liệu mở Hydro-Québec (LVL-REF-007 §3.3, Andy dán nguyên văn) | *[5-Crushing] Slight: Presence of crushing less than the width of a strand · Major: … larger …* | V1 |
| ALN-REF-015 §3.6 | "ép bẹp hoặc biến dạng do lực nén" = **GPT diễn giải**, `UNRESOLVED` | V3 |
| Ảnh mẫu Hydro (ALN-REF-015 `mau/`) | Hình 1 · Hình 2 | V1 (đọc ảnh) |

## 2. Hình
**Hình 1 — Hydro crushed** (box chuyên gia):
![Hydro crushed](figs/hydro_crushed.png)
*Vết lõm / dập cục bộ: mặt sáng phẳng, khía chữ V, vài chấm nối hàng dọc sợi.*

**Hình 2 — Hydro long scratch:**
![Hydro long scratch](figs/hydro_long_scratch.png)
*Đường xước mảnh, dài dọc theo dây; box trải dài.*

**Hình 3 — LineVue pilot, nhãn Andy: hàng trên "crushed" · hàng dưới "long scratch"** (8 mẫu ngẫu nhiên mỗi lớp, seed 20261105; script [so_crushed_linevue.py](so_crushed_linevue.py), chỉ đọc nhãn pilot b3 — bộ train):
![LineVue](figs/linevue_crushed_vs_long_scratch.jpg)
*Hai hàng gần như cùng kiểu: vệt sáng dài dọc sợi. Vài mẫu hàng trên (P08, P23) là khía ngắn.*

## 3. Đọc kết quả + giới hạn
1. Hydro **không viết** định nghĩa hình thái crushed; nghĩa "dập / ép dẹp" đến từ tên lớp + ảnh mẫu — nhận định Andy khớp cả hai.
2. Trên LineVue, nhãn "crushed" của Andy chủ yếu rơi vào kiểu vết của long scratch → giải thích vì sao GPT gọi 25 / 33 crushed pilot là long scratch (T11) và vì sao hình dạng box chỉ tách hai lớp 65–71 % (CONS-046).
3. **Giới hạn:** Claude đọc ảnh (không chuyên gia); 8 mẫu / lớp; ảnh LineVue độ phân giải thấp hơn Hydro trên mỗi sợi → khó thấy "lõm". Chưa có chuyên gia Hydro / Kinectrics xác nhận.

### Giới hạn gold E3
Báo cáo **không đọc gold E3** (số 26 crushed E3 lấy từ hồ sơ). Ảnh LineVue so sánh là pilot (bộ train), cùng lượt quay với E3 / Q4 — `CUNG_VIDEO_KHAC_KHUNG`; kết luận là nhận xét định tính về cách gán nhãn, không phải số đo trên thước.

## 4. Việc tiếp (cải tiến sau — Andy)
| Việc | Khi nào |
|---|---|
| **ALN-176:** Andy xem lại 139 box crushed (pilot 33 · E2 21 · Q4 26 · L01 33 · gold E3 26) trên CVAT theo FID-014 §3.14 Q5 — đổi long scratch / giữ crushed nếu thấy dập thật; nhãn mới sha mới, gold E3 lên bản mới | sau, khi Andy có thời gian (~15–20 phút) |
| Mọi kết quả theo lớp (EXP-029 …) ghi giới hạn: "crushed LineVue chưa chỉnh theo QĐ 138" | ngay |
| (tuỳ chọn) nhờ chuyên gia Kinectrics / Hydro xem ~20 crop | khi có kênh |

## 5. Kết quả ALN-176 — Andy xem lại 139 box crushed (phiên 23, 05/11)
Andy: *"ALN-176 sửa 139 box crushed"* → *"xong"*. Script [cvat_crushed.py](../../../../scripts/cvat_crushed.py) (9 test): CVAT project 16 · task 55 — 53 ảnh, chỉ box crushed, giữ hình + góc + mức; khứ hồi ĐẠT; kéo về khớp **139 / 139** box theo hình, 0 lỗi (V0).

| Bộ | Đổi → long scratch | Giữ crushed | Nhãn bản mới (`runs/ALN-176/cvat/`) · sha |
|---|---|---|---|
| Pilot T11 (train) | 21 | 12 | `pilot_t11_khoa_20261105_qd138.json` · `8477c301…` |
| E2 | 21 | 0 | `e2_khoa_20261105_qd138.json` · `8ac3a4da…` |
| Q4 (thước 2) | 26 | 0 | `q4_exp032_khoa_20261105_qd138.json` · `79338b8b…` |
| L01 (train) | 27 | 6 | `stage1_L01_khoa_20261105_qd138.json` · `a4c4fc9f…` |
| Gold E3 | 24 | 2 | `gold_e3_khoa_20261105_qd138.json` · `7c8fbdf6…` |
| **Tổng** | **119 (86 %)** | **20** | |

![ALN-176](figs/aln176_giu_vs_doi.jpg)
*Hàng 1–2: 20 box Andy giữ crushed — phần lớn vết ngắn, mặt lõm / sần (P08, L01-03); hàng 3–4: 20 box đổi (ngẫu nhiên) — vệt mảnh dài dọc sợi. Script [make_fig_aln176.py](make_fig_aln176.py).*

**Đọc kết quả (V0 số đếm · V1 nhận xét hình):** khớp §0 — "crushed" LineVue chủ yếu là vệt xước; 20 box còn lại tập trung ở 9 ảnh (P02 · P04 · P05 · P08 · P12 · P13 · P16 · P21 · L01-03 · E3-13).
**Giới hạn:**
1. Mức (`muc`) của 92 box đổi vẫn là `light` như cũ — CVAT giữ giá trị thuộc tính khi đổi nhãn, nên **không phân biệt được** Andy đã chọn lại theo thang long scratch (< 1/3 sợi) hay giữ mặc định. L01 không có mức (Stage 1 phần A). → **Andy xác nhận (phiên 23):** *"gần như defect trên linevue là light thin tiny"* — mức `light` đúng; không cần sửa.
2. Đọc gold E3 để dựng task / kéo / khoá / vẽ hình — ghi sổ chung `runs/ALN-EXP-027/so_doc_gold.jsonl`, **không chấm**. Gold E3 lên bản mới → số theo lớp trước 05/11 (EXP-027 / 029 / 033 …) không so thẳng với số trên bản mới; các script cũ giữ sha cũ nên vẫn tái lập được.
3. Bản cũ giữ nguyên, chuyển `nhan_thay_the` trong `configs/data_sources.yaml`.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-05 | §5 kết quả ALN-176: 119 / 139 đổi long scratch · 5 bộ nhãn bản mới · hình giữ vs đổi |
| v1.0 | 2026-11-05 | Kiểm nguồn chữ (PDF + trang mở) + ảnh mẫu Hydro + 16 mẫu LineVue; kết luận + hoãn chỉnh nhãn (Andy "cải tiến sau") |
