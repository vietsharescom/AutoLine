# ALN-RPT-036 — Định nghĩa lỗi đi vào model thế nào: AutoLine đã có gì, còn thiếu gì
ID: ALN-RPT-036 | Version: v1.0 | Status: DRAFT — trình Andy | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 92 / 154 / 173 / 175 / 192 · bước pipeline 8 · Word: [ALN-RPT-036_DINH_NGHIA_LOI_v1.0.docx](ALN-RPT-036_DINH_NGHIA_LOI_v1.0.docx)
Người viết: Claude · Người đọc: Andy · Nguồn: [REF-017 Class Card v0.2](../../references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md) (APPROVED QĐ 175) · [EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) · [EXP-047](../../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md) · [EXP-062](../../../../experiments/ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) · [EXP-063](../../../../experiments/ALN-EXP-063_20261109_TRAIN_LAI_NHAN_QD138/README.md)

## 1. Câu hỏi của Andy
> Để model tự biết đâu là lỗi, đâu là tốt thì phải **định nghĩa**: ví dụ chấm đen giống hình mẫu là **mốc**, có **ngưỡng đo** để loại trừ / báo cáo; khe hở giữa 2 sợi (**spaced strand**) thế nào là báo, hình ảnh thế nào. Rồi model **trích đặc trưng từ ảnh gốc do người định nghĩa**, lưu vào hệ thống, dùng để **phân biệt với đặc trưng ảnh mới**. Đúng không?

## 2. Trả lời: ĐÚNG — kèm 3 điểm chỉnh
1. **Định nghĩa vào model qua NHÃN, không qua chữ.** Model không đọc định nghĩa; nó học từ ảnh mà người đã **vẽ box đúng theo định nghĩa** (vết lỗi) và **không vẽ** (vùng tốt, mốc, bụi). Định nghĩa đúng mà nhãn vẽ không theo → model học sai.
2. **Phải có cả mẫu "KHÔNG lỗi".** Muốn máy biết chấm đen là mốc (không báo), tập học phải có **nhiều ảnh chấm mốc không vẽ box** — đủ để máy thấy "loại này bỏ qua".
3. **Đặc trưng "lưu vào hệ thống" = trọng số model** (tệp checkpoint, vd `p23_hydro1_s0`). Ảnh mới đi qua model → so với cái đã học → ra box + tên. (Cách thứ hai — lưu **kho ảnh mẫu** rồi so độ giống với ảnh mới — AutoLine đã thử ở EXP-029 / EXP-048, chưa đủ tốt.) **Ngưỡng số** (vd khe hở > X px) là để **người vẽ thống nhất** và để **gắn cờ** box sát ngưỡng — model không đọc con số đó.

```
NGƯỜI định nghĩa (chữ + ảnh mẫu + ngưỡng)          ← REF-017
        │
        ▼
NGƯỜI vẽ nhãn THEO định nghĩa: vết lỗi = box · mốc / bụi / tốt = không box
        │
        ▼
MODEL học → đặc trưng lưu trong trọng số (checkpoint)
        │
        ▼
ẢNH MỚI → model tự detect: box + tên ─► NGƯỜI duyệt ─► nhãn mới → học thêm
```

## 3. AutoLine đã có gì — cụ thể
| Phần | Đã có? | Chi tiết |
|---|---|---|
| **Định nghĩa bằng chữ + ảnh mẫu** | **CÓ** | REF-017 v0.2 APPROVED: 4 nhóm — (A) lớp lỗi vẽ box · (B) lỗi khi qua ngưỡng · (C) tình trạng bề mặt, không box · (D) không vẽ (bụi, mốc, khe, bóng); 12 ảnh mẫu kèm lời Andy |
| **Ngưỡng bằng số** (chấm đen, vệt sáng, scratch nhỏ) | **CHƯA** | EXP-047 đo 2 lần, số không ổn định (bề mặt cáp nhiều đốm sát nhau) → dừng; REF-017 ghi "số ngưỡng v0 chưa có → dùng ảnh mẫu" |
| **Spaced strand (khe hở 2 sợi) cho LineVue** | **CHƯA** | chỉ có định nghĩa Hydro (REF-015); LineVue gần như chưa gặp → chưa có ảnh mẫu, chưa có ngưỡng khe |
| **Đơn vị đo theo sợi** | **CÓ** | bề rộng sợi theo cáp: A 69 · B 56 · C 44 px (EXP-044) |
| **Nhãn học vẽ THEO định nghĩa** | **MỘT PHẦN** | pilot 23 ảnh vẽ **trước** REF-017 (05/11 vs 08/11); chỉ sửa lớp crushed (ALN-176); vẽ lại pilot theo REF-017 (ALN-197) **chưa làm** |
| **Mẫu "không lỗi" (mốc, bụi, khe) cho model học** | **YẾU** | chỉ là vùng không vẽ trong 23 ảnh; thử thêm 147 mẫu rác Andy (EXP-050) — không thắng |
| **Model + đặc trưng đã lưu** | **CÓ** | RF-DETR `p23_hydro1_s0` (khởi tạo Hydro → học 23 ảnh pilot) |
| **Tự detect ảnh mới** | **CÓ** | video mới `_09`: trúng 17 / 23 điểm lỗi Andy chấm (RPT-025) |

**Ảnh mẫu định nghĩa đã có (REF-017):**

![chấm đen vs scratch](figs/F120_scratch_vs_cham_den_bui.png)
*Andy: "chỉ có 1 là scratch, còn lại 2, 3, 4, 5 không phải" — chấm đen / bụi = nhóm D, không vẽ.*

![vệt sáng nhẹ / bề mặt thô](figs/F118_nguong_sang_cham_den_be_mat_tho.png)
*Andy: "1, 2, 5 hơi sáng chưa phải abrasion … có ngưỡng để báo; 4, 3, 6 gồ ghề thô nhưng không lỗi" — nhóm B / C.*

![scratch rất nhỏ](figs/scratch_rat_nho_nguong.png)
*Andy: "scratch rất nhỏ … cần giới hạn mức, dưới ngưỡng này thì không cho là lỗi" — nhóm B, chưa có số.*

## 4. Hệ quả đã đo được của phần còn thiếu
- Máy **thấy vết** (tìm đúng chỗ ~¾ số vết) nhưng **chấm điểm rác gần bằng vết thật** → phải xoá 2–3 box thừa / ảnh (EXP-062). Đây đúng là dấu hiệu model **chưa học đủ "cái gì KHÔNG phải lỗi"**.
- Train lại sau khi chỉ sửa tên lớp crushed (EXP-063) **không giúp** — vì phần thiếu là **ranh giới lỗi / không lỗi** (nhóm B / D), không phải tên lớp.

## 5. Việc cần làm để định nghĩa thật sự "vào" model (đề xuất, theo thứ tự)
| # | Việc | Ai | Ghi chú |
|---|---|---|---|
| 1 | **Gán lại nhãn tập học theo REF-017** (pilot + L01 + Q4 nếu Andy cho chuyển sang học): máy điền sẵn, người chỉ xác nhận / sửa | người xác nhận (Andy / Kinectrics) | đụng QĐ 192 (không giao CVAT cho Andy) → **Andy quyết người làm** |
| 2 | **Thêm mẫu "không lỗi" có xác nhận**: mốc, bụi, khe đen, vệt sáng nhẹ — dạng ảnh không box | người xác nhận | máy tìm ứng viên sẵn (đã có 58 ô EXP-047), người chỉ bấm đúng / sai |
| 3 | **Ngưỡng số nhóm B** chỉ để **gắn cờ** cho người duyệt | Claude (máy) | đổi cách đo (EXP-047 v0.8) — làm sau, không chặn |
| 4 | **Spaced strand LineVue**: Andy chỉ 3–5 ảnh mẫu có / không khe hở → định nghĩa + ngưỡng khe theo bề rộng sợi | Andy chỉ ảnh, Claude đo | hiện chưa gặp trên LineVue |
| 5 | Train lại trên nhãn đã đồng bộ → chấm trên gold E3 | Claude (GPU máy Andy) | sau 1–2 |

**Kết luận một câu:** nguyên tắc Andy nêu đúng; AutoLine **đã có định nghĩa (chữ + ảnh) và đã có model tự detect**, nhưng **chưa đưa định nghĩa đó vào nhãn học một cách nhất quán** (nhất là mẫu "không lỗi") và **chưa có ngưỡng số** — đây là lý do máy còn nhiều box rác.

### Giới hạn gold E3
Báo cáo này không chấm gold E3 và không dùng E3 để học (gold không bao giờ train — QĐ 154 / 192). Nhãn LineVue v1.5 LVL không dùng (QĐ 92). Số trích từ EXP / RPT đã có, không đo mới.

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.0 DRAFT | 2026-11-09 | Andy: "TRẢ LỜI TẬP TRUNG VÀ VIẾT BÁO CÁO … ĐỊNH NGHĨA … NGƯỠNG … SPACE STRAND … ĐÚNG KHÔNG" |
