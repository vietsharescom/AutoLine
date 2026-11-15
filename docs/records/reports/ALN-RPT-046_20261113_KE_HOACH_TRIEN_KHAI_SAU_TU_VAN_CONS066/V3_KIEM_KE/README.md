# V3 — Kiểm kê dữ liệu LineVue theo video + đề xuất chia tập (ALN-302) · v1.0 — QĐ 295

Thuộc: [ALN-RPT-046 kế hoạch chuẩn v1.4](../ALN-RPT-046_KE_HOACH_CHUAN_v1.4.md) §4 V3 · nguyên tắc §2.2 B (tách theo video, E3 được bảo vệ) · sau QĐ 292.
Loại việc: máy làm, không phải thử nghiệm. Chạy: `python scripts/kiem_ke_v3.py`.

## 1. Đầu ra
| Tệp | Nội dung |
|---|---|
| [manifest_linevue_v3.csv](manifest_linevue_v3.csv) | 2.241 ảnh: path · sha256 · video · nhãn thư mục · frame · vai QĐ 153 · **đã dùng ở tập nào** |
| [bang_video.csv](bang_video.csv) | 18 dòng video (17 video + thư mục `old_old_defect_folder` 39 ảnh không mã video) · số ảnh mỗi tập · độc lập? |
| [kiem_ke.json](kiem_ke.json) | tóm tắt |

Tập đã dùng (khớp 100 % ảnh mỗi danh sách): **Andy1011 (sha256, Tin #1429) 433 ảnh gốc** · pilot 25 (train RF `p23_hydro1` + chọn luật) · E2 10 · **E3 gold 20** · Q4 30 · L01 10 · RPT-030 v3 57 ảnh (GPT gọi tên) · EXP-065 71 ảnh (khảo sát đặc tính / ngưỡng).

## 2. Kết quả
| Video | Ảnh | pilot | E2 | E3 | Q4 | L01 | RPT-030 | EXP-065 | Andy1011 | Độc lập? |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 video train (QĐ 153) | 1.782 | 25 | 10 | 20 | 30 | 10 | 56 | 70 | 206 | **không — cả 15 video** |
| **inspection_09** (nghiệm thu) | 194 | 0 | 0 | 0 | 0 | 0 | **1** | **1** | 0 | ⚠️ 1 ảnh đã dùng (CA-049) |
| **inspection_14** (test) | 226 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **225** | ⚠️ **Andy đã xem + xếp vào `Andy1011/Shadow`** (225) · Discloration (2) |
| old_old_defect_folder | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | chỉ học (QĐ 152), nguồn chưa rõ |

**Phát hiện:**
0. **Bổ sung Tin #1429 (tính cả Andy1011 theo sha256): KHÔNG còn video nào chưa ai xem.** `inspection_14` có 225 / 226 ảnh nằm trong `Andy1011/Shadow` (Andy xếp tay là bóng — không box lỗi, không đo đặc tính ở V3 này). Mức rò: **nhẹ** (chỉ xem + xếp nhóm không lỗi) nhưng không còn "chưa ai thấy".
1. Trước khi tính Andy1011: chỉ `inspection_14` độc lập (226 ảnh). Mọi tập phát triển / đánh giá (pilot · E2 · E3 · Q4 · L01) **rải trên cùng 15 video train** — E3 gold và Q4 **chung video** với pilot (tập train RF). E3 chỉ cách ly theo cụm khung (gap 30), **không cách ly theo video** → E3 không phải test độc lập theo nguyên tắc §2.2 B (đúng như RPT-046 đã cảnh báo cho Q4).
2. ⚠️ **Rò `_09`:** ảnh `good/val_normal_new_inspection_09_unspecified_f00000072_000346.jpg` (frame 72) nằm trong RPT-030 v3 (3 box GPT) và **EXP-065 (24 box scratch Andy xếp nhóm)** → số đo đặc tính scratch EXP-065 / REF-018 có dùng ảnh của video nghiệm thu. Không thuộc 10 ảnh chấm `_09` (frame gần nhất 5.350). → CA-049.
3. **Ảnh trùng hệt (cùng sha256) trong kho: 9 nhóm** — đều trong cùng 1 video (khung cách 12, vd inspection_05 f96495 [pilot] = f96507 = f96519); không chéo video / chéo tập train ↔ test.
4. Gần trùng giữa video: đã kiểm ở QĐ 153 (0 cặp gần trùng giữa 17 video) — không chạy lại.

## 3. Hydro + RF (theo kế hoạch V3, số có sẵn)
- Hydro **có severity**: mức chuyên gia S1 trên 3.820 box 7 lớp (light / important · superficial / partial / deep · partial / complete / extracted) — đã dùng ở QĐ 288.
- Hướng cáp Hydro: cáp nằm ngang, nền xanh (CONS-039, V2 — **chưa đo lại trong V3**).
- RF proposal / ô + box trùng: EXP-062 §4.8 — NMS 0,5 giữa ô bỏ ~2 / 3 box trùng do ô chồng, R tâm chênh ≤ 0,007 (số cũ, không đo lại).

## 4. Chia tập v2 — QĐ 295 (Andy Tin #1447): V19 trên new_inspection_14 · E3 so sánh có ghi sổ · bảng: [CHIA_TAP_V2_DE_XUAT.xlsx](CHIA_TAP_V2_DE_XUAT.xlsx) (sheet video · anh · giai_thich)
| Tập | Video | Dùng cho |
|---|---|---|
| **test = V19 nghiệm thu cuối (QĐ 295)** | `inspection_14` (226) — niêm phong, vẽ mù theo V4 rồi chấm một lần; **ghi cờ "Andy đã xếp Shadow"** → không dùng _14 để đánh giá luật bóng / shadow | báo cáo cuối, một lần |
| **nghiệm thu** | `inspection_09` **trừ cụm frame 72 (± 30 khung)** | nghiệm thu QĐ 154 |
| **E3 so sánh** | 20 ảnh gold E3 (+ cụm khung gap 30, guard) | không train · so model ↔ model, mọi lần đọc ghi sổ · không tuyên bố kết quả cuối (QĐ 295) |
| phát triển | 15 video train trừ E3 | train / chọn ngưỡng / luật — đánh giá chỉ bằng bỏ-1-video (LOVO); Q4 không phải test độc lập |
| chỉ học | old_old_defect_folder (39) | QĐ 152 |
Lựa chọn khác (Andy quyết): xin **video mới chưa ai xem** từ khách cho tập test thật sự độc lập.

**Theo inspection (Tin #1437)** — 1 "video" = 1 lượt quay (mã trong tên file):
| Tập v2 | Inspection / video | anomaly | good | Tổng | % |
|---|---|---|---|---|---|
| Phát triển | new_inspection_04 · 05 · 15 · 19 · 20 · 22 · 29 · 40 · 46 · 47 · 49 (11) + old_old_video_1 · 2 · 3 · 4 (4) | 980 | 782 | 1.762 | 78,6 % |
| Nghiệm thu | **new_inspection_09** (bỏ frame 72) | 103 | 90 | 193 | 8,6 % |
| Test | **new_inspection_14** | 120 | 106 | 226 | 10,1 % |
| Bảo vệ E3 | 20 ảnh rải trong 14 video phát triển (04 · 05 · 15 · 19 · 20 · 22 · 29 · 40 · 47 · 49 · old 1–4) | 8 | 12 | 20 | 0,9 % |
| Chỉ học | old_old_defect_folder (không mã lượt quay) | 39 | 0 | 39 | 1,7 % |
| Bỏ (rò) | new_inspection_09 frame 72 | 0 | 1 | 1 | 0,04 % |

Hệ quả: số EXP cũ trên E3 / Q4 = **phát triển**, không phải độc lập; mọi tuyên bố "độc lập" từ nay chỉ trên `_14` (và `_09` sạch).

## 4b. Kho dữ liệu gốc (Tin #1429)
`python scripts/data_table.py --check` → **0 biến động**. [DATASET_TABLE](../../../../../data/DATASET_TABLE.md): 9 bộ gốc · 32.617 tệp · 15,61 GB — LineVue DS-003 **2.241 / 2.241** (khớp manifest, = 2.241 ảnh kiểm kê V3) · Hydro DS-002 4.806 / 4.806 · 5 bộ nhãn (pilot · E2 · E3 · Q4 · L01) ✅ khớp sha.
**Chưa đăng ký trong bảng:** `Andy1011/` (5.582 ảnh: 433 ảnh gốc LineVue trùng sha + 5.149 ảnh dẫn xuất / ảnh cắt / hình khảo sát; ngoài git) · `runs/ALN-EXP-065/cat_chuan/` (461 ảnh cắt) · nhóm Andy `nhom_andy_v1…v5` (CSV). Đây là dữ liệu **làm việc / dẫn xuất**, không phải data gốc — mọi số đo phải truy về ảnh gốc DS-003 / DS-002 qua sha256.

## 4c. old_old_defect_folder — ALN-189 / QĐ 152 (Tin #1440–#1441)
39 ảnh (đều anomaly, không mã lượt quay, 3 cặp trùng hệt, nguồn chưa rõ — RPT-007 R18). QĐ 152: **chỉ học** (bù welded / bent); Andy đã xem (trang `runs/ALN-189/xem_39_anh.html`, ngoài git vì `runs/` nằm trong `.gitignore` — AIMS §6); **chưa vẽ nhãn** (`cach_ly_c39` chưa có, ALN-189 In Progress). Bản sao trong git: [ALN-189_C39/](ALN-189_C39/) (danh_sach_khoa.json + sha256 khớp · ảnh Andy C38 bent strand). Không làm test / nghiệm thu.

## 5. Còn thiếu (ghi thật)
- Hydro: chia theo cáp / lượt chưa đưa vào manifest V3 (đã có `src/autoline/split/hydro.py`).
- Hướng cáp Hydro, số proposal RF: chưa đo lại trong V3.
- Tập train RF lượt EXP-049 / 050 (pilot + L01 + 13 box) đã nằm trong cột pilot / L01.

## 6. Rà lại trước V4 (ALN-303, phiên 48, 14/11 — sau QĐ 306)
| Kiểm | Kết quả |
|---|---|
| Chạy lại `python scripts/kiem_ke_v3.py` | manifest · bang_video · kiem_ke.json **trùng khít** bản v1.0 (git không thấy khác) |
| Cộng bảng §4 | phát triển 1.762 + E3 20 = 1.782 (15 video) · nghiệm thu 193 + bỏ 1 = 194 · test 226 · chỉ học 39 → **2.241** = DS-003 |
| Thẻ E3 trong manifest | 20 ảnh |
| Ảnh phiên 47–48 (EXP-113…118, quét tên ảnh trong `runs/` + `experiments/`) | EXP-118: 368 ảnh gốc — **_09: 0 · _14: 0 · E3: 0** · EXP-114: 17 ảnh — _14: 0 · E3: 0 · _09: 1 = `inspection_09 f72` (ảnh rò đã biết CA-049, đã bỏ khỏi nghiệm thu ở QĐ 295; EXP-114 dùng lại số đo EXP-065) |
| `data_table.py --check` | 0 biến động |
**Kết luận:** chia tập v2 (QĐ 295) **giữ nguyên**, chưa có rò mới vào test `_14` / nghiệm thu `_09` sạch / E3. Còn mở như §5 (Hydro chưa vào manifest · hướng cáp Hydro · số proposal RF chưa đo lại) — không chặn V4 Bước 0 (LineVue).

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-14 | §6 rà lại trước V4 (ALN-303): chạy lại trùng khít · phiên 47 không chạm _14 / E3; _09 chỉ ảnh f72 đã biết |
| **v1.0** | 2026-11-13 | **QĐ 295**: V19 trên inspection_14 · E3 so sánh có ghi sổ · ALN-302 Done |
| v0.4 DRAFT | 2026-11-13 | Tin #1440–#1441: §4c old_defect ALN-189 · chép danh sách khoá vào git |
| v0.3 DRAFT | 2026-11-13 | Tin #1432: đối chiếu kế hoạch chuẩn — E3 giữ BẢO VỆ cho V19 (không đưa vào phát triển); bảng CHIA_TAP_V2_DE_XUAT.xlsx |
| v0.2 DRAFT | 2026-11-13 | Tin #1429: tính Andy1011 theo sha256 → `_14` 225 ảnh Andy đã xếp Shadow; 9 nhóm ảnh trùng hệt trong kho; kiểm DATASET_TABLE 0 biến động |
| v0.1 DRAFT | 2026-11-13 | Tạo (ALN-302, sau QĐ 292) |
