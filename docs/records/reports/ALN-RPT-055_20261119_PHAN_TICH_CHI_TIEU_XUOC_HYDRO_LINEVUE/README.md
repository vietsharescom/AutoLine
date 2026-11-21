# ALN-RPT-055 — Phân tích chỉ tiêu vết XƯỚC (LONG_SCRATCH) Hydro ↔ LineVue + đề xuất chuẩn + kế hoạch
ID: ALN-RPT-055 | Version: v2.15 | Status: DONE (phân tích v2 qua cổng mới, ALN-372) · §11 luật CẤP ẢNH v0.5 — **Andy DUYỆT QĐ 396** (TẠM, kiểm độc lập trên OP02 / OP03) | Date: 2026-11-20
Truy vết: TASK v0.2 **T55** (mới) · T54 · T53 · ALN-355 · QĐ 368 · QĐ 374 · QĐ 380 · QĐ 382 · QĐ 324 · [ALN-CONS-078](../../consultations/ALN-CONS-078_20261119_CONSULTATION_REPORT_DANH_GIA_COPILOT_XUOC.md) · Andy Tin #2504–#2510
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue · cohort `X140F` 917 ảnh · nhãn Stage 1 `OP04` + `X141`) · đặc tả = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
**Kết quả cũ đã tra:** [KHAO_SAT_SCRATCH_HYDRO](../../Andy_Note/KHAO_SAT_SCRATCH_HYDRO/ket_luan_thong_ke.md) (142 mask Hydro) · ALN-278 góc trục Hydro · EXP-140 v0.5 (good ↔ anomaly) · ALN-RPT-049 · ALN-RPT-054 (EXP-141) · EXP-116 (nhô / lõm, QĐ 301) · QĐ 298 (coh theo cáp) · EXP-108 / 118 / 138 (đa biến).
Chi phí: **0 USD** — chỉ phân tích lại số đã lưu + đo góc từ mask đã lưu. Không đổi YAML / ngưỡng / nhãn.

---

## 0b. v2 — KHẢO SÁT LẠI QUA CỔNG MỚI (ALN-372, Andy Tin #2608 · QĐ 388 / 394) — đọc phần này trước §0
Notebook: [`notebooks/chi_tieu_xuoc.ipynb`](../../../../notebooks/chi_tieu_xuoc.ipynb) (IPO × 5M 15 ô · kiểm đầu vào 12 / 12 sha · chạy đủ bằng `scripts/chay_notebook.py`) · số: `runs/STAGE1/khao_sat_xuoc/v2/` · 0 USD.

| Kho nhãn người | Chuẩn chấm | Box lỗi / không | AUC `d_canh` | AUC bề rộng p90 | Lỗi bị chuẩn bề rộng §7 tự chấp nhận |
|---|---|---|---|---|---|
| OP04 + X141 (= v1) | S1 · lỗi ↔ chấp nhận | 40 / 62 | **0,71** | 0,58 | 36 / 40 (90 %) |
| X113V1 *(v1 bỏ sót)* | S0 lô 1 · giữ ↔ bỏ (chuẩn vết) | 44 / 9 | **0,90** (ít mẫu) | 0,09 (ngược, ít mẫu) | 43 / 44 (98 %) |
| X113V2 *(v1 bỏ sót)* | S0 lô 2 · giữ ↔ bỏ (thư mục khách) | 19 / 51 | **0,88** | 0,31 (ngược) | 19 / 19 (100 %) |

![phân bố theo kho](figs/phan_bo_theo_kho_v2.png)
*Mỗi cặp hộp = một kho: lỗi / giữ ↔ không. Đường đỏ = 1/3 sợi (Hydro light). `d_canh` (phải) lỗi cao hơn không ở mọi kho; bề rộng (trái) gần hết dưới 1/3 sợi ở cả hai phía.*

## Kết luận
1. v1 dùng 2 / 4 kho nhãn có số đo; v2 thêm X113V1 / V2 → **225 box** (v1 102), đầu vào khớp sha 12 / 12 (`runs/STAGE1/khao_sat_xuoc/v2/box_nhan_tat_ca.csv` · `runs/kiem_ke/xuoc.json`).
2. **Năng lượng cạnh `d_canh` tách lỗi ↔ không ở cả 3 nhóm kho** (0,71 · 0,90 · 0,88; trung vị lỗi 84–202 ↔ không 21–80) — sửa §0.4 v1 "chưa chỉ tiêu nào tách"; khớp bằng chứng cũ mọi lớp lô 1 / 2: 0,68 / 0,85 (`configs/ref018_v3/nguong_la_loi_bang_chung.yaml`, v1 không trích) — `runs/STAGE1/khao_sat_xuoc/v2/auc_theo_kho.csv`.
3. Bề rộng / chiều dài / diện tích không tách (S1 0,55–0,58; X113V2 lỗi còn hẹp / ngắn hơn) — giữ §0.2 v1 (`runs/STAGE1/khao_sat_xuoc/v2/auc_theo_kho.csv`).
4. **Chuẩn bề rộng §7 KHÔNG ĐẠT mức an toàn chốt trước (≤ 10 % box lỗi bị tự chấp nhận): 88–100 % ở mọi kho**; luật đang chạy (độ sáng, QĐ 380) 31–53 % — `runs/STAGE1/khao_sat_xuoc/v2/vung_theo_kho.csv`.
5. → Trang kiểm ALN-368 (3 vùng bề rộng) **nên dừng** tới khi Andy chọn hướng chuẩn (§0b cuối) — kiểm trang đó chủ yếu sẽ xác nhận lại điều số đã cho thấy (`runs/STAGE1/khao_sat_xuoc/v2/vung_theo_kho.csv`).

6. **Bộ 4 đặc trưng cạnh (Andy Tin #2622):** ở câu hỏi đúng (S1 lỗi ↔ chấp nhận) chỉ **năng lượng cạnh** có tín hiệu (0,72); hướng cạnh so sợi 0,54 · độ rõ vân sợi 0,58 · phân bố cạnh 0,48–0,63. **Tổ hợp 4 nhóm chấm trên video chưa thấy KHÔNG hơn chỉ năng lượng** (S1 0,52 ↔ 0,65 · X113V2 0,74 ↔ 0,78) — thêm đặc trưng làm máy học thuộc nhiễu. Riêng X113V2: box bỏ có cạnh **song song sợi** (lệch 3° ↔ lỗi 8°, AUC 0,73) = khe sợi → dùng **hướng cạnh làm cờ 'nghi khe sợi'**, không cộng vào điểm (`runs/STAGE1/khao_sat_xuoc/v2/dac_trung_canh.csv` · `runs/STAGE1/khao_sat_xuoc/hinh/03c_bo_4_dac_trung_canh.png`).

## Bằng chứng ngược / giả thuyết khác
- Nhãn Andy không phải chuẩn chuyên gia: `d_canh` có thể đo "vết **nhìn rõ**" chứ không phải "vết **nặng**" (người gọi lỗi cái thấy rõ). Nếu chuẩn khách theo Hydro (bề rộng) thì nhãn mới là thứ lệch.
- 4 kho dùng chung phần lớn video (trùng 3–7 video mỗi cặp) → nhất quán giữa kho ≠ nhất quán trên video mới (T45).
- Ba chuẩn chấm khác nhau (S1 / S0 chuẩn vết / S0 thư mục khách) → báo riêng, n nhỏ mỗi kho; X113V1 chỉ 9 box bỏ (dài 12,7 sợi — có thể khe sợi / sai lớp).
- Mẫu là box RF nháp → xước máy không đề xuất thì không có trong mẫu.

GT không độc lập — nhãn người xác nhận (Andy), không phải Gold / vẽ mù; GE20 (vẽ mù) chỉ tham khảo, không dùng chỉnh ngưỡng (CLAUDE.md §5).

| Gate (RPT-056 §E) | Trạng thái | Bằng chứng |
|---|---|---|
| G1 đủ bước (15 ô IPO × 5M) | đạt | `tests/test_ipo_5m.py` |
| G2 đủ nguồn | đạt (hình thức — xem §10 P2) | `nhat_ky_doc.py --phu` 1 / 1 |
| G3 bằng chứng | đạt | `kiem_trich_dan.py` · kiểm sha 12 / 12 |
| G4 đúng kỹ thuật (GT độc lập) | chưa | không có Gold xước · T45 |
| G5 test | đạt | `tests/test_khao_sat_xuoc_v2.py` · `tests/test_gd23_dieu_tra_cong.py` |
| G6 dùng / phát hành | chưa | Andy chọn hướng chuẩn → QĐ |

**Thử phương án ngay trong notebook (Andy Tin #2611 — giao diện như `scripts/xem_chuan_xuoc.ipynb`):** ô **① TIÊU CHUẨN** (`PHUONG_AN` a / b / c / dang_chay · `CANH_CO_DINH`) → Run All → ô **③b quét ngưỡng cạnh** + ô **④ xem ảnh từng vùng** (mỗi kho 1 hình, viền cam = người gọi lỗi).

**Sửa khuyến nghị (Tin #2611, sau khi thử số):** (c) kết hợp với ngưỡng cạnh lấy từ ảnh good (p90 = 340 / 263 / 277) **cũng không an toàn** (lọt 88–100 %) — ảnh good có nhiều vết cạnh cao. Quét ngưỡng: **không ngưỡng một chỉ tiêu nào vừa lọt ≤ 10 % vừa người xem < 50 % ở mọi kho**; cạnh ≥ 60 (hoặc rộng ≥ 1/3): lọt 0 / 24 · 7 / 44 · 0 / 19 · 3 / 16, người xem 70–81 % (`runs/STAGE1/khao_sat_xuoc/v2/quet_nguong_canh.csv`). Ảnh cho thấy box **bỏ** rộng 0,4–0,8 sợi ở cáp B / C là **khe giữa sợi** — "bề rộng lớn" đang đo khe, không đo xước (`runs/STAGE1/khao_sat_xuoc/v2/xem_anh_X113V2.png`).
**Andy chọn:** (1) **ưu tiên an toàn** — cạnh ≥ ~60 hoặc rộng ≥ 1/3 → người xem (~75 % box, giảm ~25 % công) · (2) **ưu tiên giảm công** — chấp nhận bỏ lọt (vd cạnh ≥ 100: xem 40–60 %, lọt 25–50 %) · (3) **chuẩn lại nhãn trước** — tách "xước thật ↔ khe sợi ↔ bám bẩn" rồi mới đặt ngưỡng. Khuyến nghị **(1)** cho vận hành Stage 1 ngay (an toàn, vẫn giảm công), song song gom nhãn đúng nghĩa để hạ ngưỡng sau (QĐ 382 IMPROVE).

## 0. ĐỌC NHANH
1. **Vì sao Y143 nhiều xước dài chỉ "nghi ngờ":** luật 3 vùng TẠM chỉ dùng **một** chỉ tiêu `sang` (QĐ 380 §3b) — mà `sang` **= 0 ở 56 %** vết xước → "< 0,229 = chắc chấp nhận" thực chất là "không sáng hơn nền". Chiều dài không nằm trong luật.
2. **Chiều dài không tách lỗi:** nhãn Andy (102 box) AUC 0,56 · good ↔ anomaly: ảnh good có xước **nhiều hơn, dài hơn, sáng hơn** anomaly (cáp A).
3. **Hydro chia mức theo BỀ RỘNG 1/3 sợi**, không theo dài / sáng. Xước Hydro rộng 2,1 sợi · dài 17 sợi; xước LineVue rộng 0,35 · dài 1,6 sợi → theo Hydro gần như mọi xước LineVue là *light*.
4. **Nhận dạng "là xước"** có nền (cạnh / nhám 94 % vết > nền; tensor coh tách lớp 0,72–0,78). **"Xước có là lỗi"** chưa chỉ tiêu nào tách (tốt nhất 0,71) — vì **không có nhãn đúng** (good / anomaly không tách xước; Andy không phải chuyên gia) → đây là việc **đặt chuẩn**, không phải nghiên cứu thêm chỉ tiêu.
5. **Góc trục vết (Hydro 0,97) KHÔNG chuyển sang LineVue:** xước LineVue gần song song sợi (trung vị 8° cáp A · 3° cáp B / C) · AUC 0,50–0,57.
6. **Đề xuất chuẩn (Andy Tin #2507, căn cứ Hydro + good):** 3 vùng theo bề rộng — < 1/3 sợi chấp nhận · 1/3 → trần good người quyết · ≥ trần good (A 0,42 · B 0,45 · C 1,19 sợi) lỗi. Y143: người xem **83 → 15** box. **Chờ Andy kiểm** trang `runs/STAGE1/khao_sat_xuoc/de_xuat_xuoc.html`.

## 1. Dữ liệu
| Nguồn | Nội dung | Vai trò |
|---|---|---|
| Hydro `cableinspect_ad` | 142 mask chuyên gia (24 vết, C1 / C2 / C3) + 2.213 cửa sổ nền | nhận dạng vết ↔ nền |
| LineVue cohort `X140F` | 917 ảnh (good 590 · anomaly 327), 6.852 vết máy (EXP-140 v0.5 `vet_full.json`, sha `daf86616…`) · lớp = **máy gọi** | phân bố · good ↔ anomaly |
| Nhãn Stage 1 `OP04` + `X141` | 102 box xước Andy chấm (40 lỗi · 61 chấp nhận · 1 bỏ) · **không phải Gold** | lỗi ↔ chấp nhận |
| Lô `Y143` | 123 box xước máy | áp thử đề xuất |

Đơn vị: dài / rộng = **sợi** (1 sợi: cáp A 69,3 px · B 56 · C 43,6) · `Δ` = trong vết − vành 1 sợi quanh vết.

## 2. Hydro — chỉ tiêu nhận dạng (vết ↔ nền; nguồn KHAO_SAT_SCRATCH_HYDRO)
| Tầng | Chỉ tiêu | AUC chung | Trung vị vết | Ghi chú theo cáp |
|---|---|---|---|---|
| 1 | Góc trục vết lệch sợi | **0,97** (↔ bent / spaced) | 16° (93 % ≥ 10°) | C1 0,95 · C2 0,97 · C3 0,98 |
| 1 | Độ nhám | 0,89 | z +3,2 | 0,82–0,93 |
| 1 | Năng lượng cạnh | 0,89 | z +3,1 | 0,82–0,94 |
| 2 | Tỉ lệ pixel sáng · L\* p90 · L\* tb | 0,92 · 0,90 · 0,85 | z +6,9 · +3,0 · +2,7 | C1 yếu 0,71–0,76 · C2 1,00 |
| 2 | Tensor: hướng vân lệch sợi | 0,80 | z +4,6 | C1 0,67 |
| Loại | Tensor: coh | 0,60 | z −1,2 | đổi chiều (C2 0,12 · C3 0,83) |
| Loại | Tỉ lệ pixel tối | 0,65 | z −1,0 | — |

Phân bố vết Hydro phần lớn **không chuẩn** (lệch / nhọn) → dùng trung vị / phân vị, không μ ± 2σ. Mức Hydro (hydro7_manifest): *light* rộng < 1/3 sợi · *important* > 1/3 — **không dùng dài / sáng**.

## 3. LineVue — 22 chỉ tiêu (cáp A, 3.992 vết xước máy)
Bảng đủ: `runs/STAGE1/khao_sat_xuoc/chi_tieu_linevue.xlsx`.

| Chỉ tiêu | p10 · p50 · p90 | % vết > nền | Tách lớp (↔ ABR / DEP) | anomaly ↔ good | Lỗi ↔ chấp nhận |
|---|---|---|---|---|---|
| Năng lượng cạnh `d_canh` | 12 · **104** · 260 | 94 % | 0,69 / 0,63 | 0,47 | **0,71** |
| Độ nhám `d_nham` (≡ cạnh, Spearman 0,99) | 1,1 · **7,8** · 20 | 94 % | 0,70 / 0,65 | 0,47 | 0,70 |
| Tensor coh trong vết | 0,89 · **0,96** · 0,98 | — | **0,72 / 0,78** | 0,42 | 0,44 |
| Tensor lệch hướng (Δ) | −1,3 · **2,5** · 6,7 | 79 % | 0,55 / 0,60 | 0,47 | 0,50 |
| Tỉ lệ pixel sáng | 0 · **0** · 0,23 (50 % = 0) | 31 % | 0,41 / 0,69 | 0,52 | 0,66 |
| Độ sáng `sang` (luật hiện tại) | 0 · **0** · 7,8 (**56 % = 0** · p95 11,8 · p99 20,3 · lệch 3,3) | — | 0,36 / 0,63 | 0,40 | 0,64 |
| ΔL\* tb | −16 · **0** · 9,6 | 50 % | 0,33 / 0,74 | 0,45 | 0,53 |
| Dải tối dọc sợi (gần độ sâu) | −0,10 · **−0,01** · 0,07 | 13 % | 0,50 / 0,29 | 0,49 | 0,46 |
| Bề rộng p90 (sợi) | 0,09 · **0,17** · 0,28 | — | 0,38 / 0,30 | 0,48 | 0,58 |
| Chiều dài (sợi) | 0,55 · **2,0** · 6,4 | — | 0,35 / 0,33 | 0,42 | 0,55 |
| **Góc trục vết lệch sợi** (mới, §5) | 1,5° · **8,1°** · 15° | — | 0,55 / 0,57 | 0,46 | 0,50 |

Giới hạn: lớp do máy gọi (cột tách lớp có phần tự chứng) · nhãn Andy 40 lỗi, gần hết cáp A · AUC đo khả năng xếp hạng, không phải % đúng.

## 4. good ↔ anomaly (cáp A: 429 good · 323 anomaly; trung vị vết lớn nhất / ảnh)
| Lớp (máy gọi) | Vết / ảnh | Dài | Rộng p90 | Sáng | Tối | AUC tốt nhất |
|---|---|---|---|---|---|---|
| Xước | 5,9 / 4,5 | 5,6 / 4,6 | 0,26 / 0,25 | 6,0 / 4,2 | 10,5 / 12,3 | ≤ 0,53 — không tách |
| Mài mòn | 1,2 / 1,0 | 6,1 / 6,8 | 0,25 / 0,28 | 7,6 / 2,3 | 2,2 / 5,2 | ≤ 0,52 — không tách |
| Bám bẩn | 0,2 / 2,0 | 3,8 / 7,9 | 0,22 / 0,38 | 0 / 0 | 5,3 / 22,7 | **0,77 — tách** |

Khớp EXP-140 v0.5: thư mục khách chỉ tách **bám bẩn**. Mốc Hydro 1/3 sợi: ảnh có vết ≥ 1/3 — good 21 % · anomaly 22 % (không tách); nhãn Andy ≥ 1/3 lỗi 33 % · < 1/3 lỗi 40 %.

## 5. Góc trục vết LineVue (B1, Andy Tin #2510)
Thuật toán = ALN-278 Hydro (`scripts/goc_truc_vet.py`): trục PCA mask vết so hướng sợi tại chỗ (tensor cấu trúc quanh vết, bỏ mask) · chỉ vết dài / rộng ≥ 2 · `scripts/goc_truc_linevue.py` → `runs/STAGE1/khao_sat_xuoc/goc_truc_linevue.json` (6.628 / 6.852 vết đo được · 6.244 đủ thuôn).

| Lớp | Cáp | n | Góc p10 · p50 · p90 | > 10° | < 5° |
|---|---|---|---|---|---|
| Xước | A | 3.757 | 1,5° · **8,1°** · 15,3° | 40 % | 33 % |
| Xước | B | 292 | 0,6° · **3,2°** · 9,9° | 10 % | 68 % |
| Xước | C | 276 | 0,7° · **3,5°** · 9,8° | 9 % | 68 % |
| Mài mòn | A | 786 | 1,3° · 6,8° · 14,3° | 28 % | 36 % |
| Bám bẩn | A | 645 | 1,2° · 5,9° · 17,0° | 27 % | 44 % |
| *Hydro xước (ALN-278)* | C1–C3 | 140 | 10,4° · **16,3°** · 32° | 93 % | — |

**Kết luận B1:** xước LineVue chạy **gần song song sợi** (đúng định nghĩa LineVue trong Sổ: "chạy theo hướng sợi") → góc **không** tách xước ↔ mài mòn / bám bẩn (0,55 / 0,57), không tách good ↔ anomaly (0,46), không tách lỗi ↔ chấp nhận (0,50). AUC 0,97 của Hydro **không chuyển** sang LineVue. Dùng được duy nhất: **cờ "nghi khe sợi"** — xước dài ≥ 5 sợi ở cáp B / C có góc < 5° ở **83 % / 74 %** (cáp A 35 %) → chỉ hiện cho người xem, chưa kiểm bằng ảnh.

## 6. Độ sâu · tensor
- **Độ sâu:** ảnh 2D không đo trực tiếp. EXP-116 (nhô / lõm theo bóng hai biên) **KHÔNG ĐẠT** (Hydro 0,58 · LineVue 0,47, QĐ 301). LineVue: dải tối (bóng rãnh) chỉ 3–13 % vết → xước LineVue là **vạch sáng nông**. → dừng ưu tiên.
- **Tensor:** đã đo (`coh`, `lech_huong`, `d_coh`, `d_lech_huong`). Có ích cho **nhận dạng lớp** (coh 0,72–0,78), không cho "là lỗi" (≤ 0,50); Hydro coh đổi chiều theo cáp (QĐ 298) → ngưỡng theo cáp.

## 7. Đề xuất chuẩn xước (Andy Tin #2507 — căn cứ Hydro + good / anomaly, KHÔNG dùng nhãn Andy)
| Vùng | Luật | Cáp A | Cáp B | Cáp C |
|---|---|---|---|---|
| Máy tự **chấp nhận** | rộng p90 < 1/3 sợi (Hydro *light*) | < 0,33 | < 0,33 | < 0,33 |
| **Người quyết** | 1/3 sợi ≤ rộng < trần good | 0,33–0,42 | 0,33–0,45 | 0,33–1,19 |
| Máy tự gọi **lỗi** | rộng ≥ trần good (p90 vết lớn nhất / ảnh good, QĐ 368) | ≥ 0,42 | ≥ 0,45 | ≥ 1,19 |

Trên ảnh good cáp A, 96 % vết xước < 1/3 sợi. Y143 (123 box): chấp nhận 25 → **103** · người quyết 83 → **15** · lỗi 15 → **5**.
**Hệ quả Andy cần biết:** (a) xước dài nhưng mảnh → tự chấp nhận (Hydro không dùng dài); (b) trần good chỉ là "mức khách đã nhận" (cáp A: ảnh vượt trần good 10 % = anomaly 10 %); (c) cáp C trần 1,19 nghi khe sợi (§5); (d) 36 / 40 box Andy gọi lỗi rơi vào vùng chấp nhận; (e) **khác QĐ 324** (chuẩn không theo Hydro) → nếu Andy duyệt cần QĐ mới.

## 8. KẾ HOẠCH (T55 — OPERATE, QĐ 382; không mở EXP)
| Bước | Việc | Ai | Trạng thái | Đầu ra |
|---|---|---|---|---|
| B1 | Đo góc trục vết LineVue (Copilot ưu tiên 1) | Claude | ✅ 19/11 | §5 — không chuyển từ Hydro |
| B2 | Sổ đặc tính: ghi nhám ≡ cạnh (Spearman 0,99) · `sang` 56 % = 0 (thêm tỉ lệ 0, p95 / p99, lệch vào báo cáo phân bố) | Claude | ✅ 19/11 | `configs/ref018_v3/machine_spec.yaml` ghi chú `LONG_SCRATCH.canh` / `.nham` + Sổ sinh lại · ghi chú `sang` 56 % = 0 chỉ ở báo cáo này (KHÔNG sửa `chuan_v02_khoa.yaml` — tệp khoá, sha đang ghi trong may.json các lô) |
| **B3** | **Andy kiểm trang 3 vùng bề rộng** (123 box Y143, Đúng / Sai → `kiem_de_xuat_xuoc.json`) | **Andy** | ⏳ chờ | tỉ lệ đúng từng vùng |
| B4 | Andy quyết chuẩn → QĐ mới (thay `sang` bằng `rong_p90` theo cáp trong `buoc_2_ba_vung_tam`) | Andy → Claude | sau B3 | QĐ · YAML · Sổ · test |
| B5 | Dựng lại trang chấm Y143 / OP02 / OP03 theo chuẩn mới + cột góc / cờ "nghi khe sợi" (chỉ hiện) → Andy chấm → chỉ số lô (T53) | Claude → Andy | sau B4 | box người xem / ảnh · giây / ảnh |
| B6 | Khi đủ nhãn theo chuẩn mới (≥ 20 box / cáp): ngưỡng theo cáp tự chỉnh (`stage1_xu_ly_lo.py --tong --ap`, ALN-355) | Claude | vận hành | `theo_cap` |
| — | KHÔNG mở: phân tích theo thời gian · Gabor · đa biến · kiểm chứng (CONS-078 giai đoạn 2–6) — chỉ khi Andy yêu cầu riêng | — | hoãn | — |

Điểm Andy quyết: **B3 kiểm trang · B4 duyệt chuẩn (QĐ)**. Việc Claude làm trong lúc chờ: chấm lô có tệp ngay (T53), không chờ B3.

## 9. Tệp
`scripts/khao_sat_xuoc.py` · `scripts/goc_truc_linevue.py` · `scripts/trang_de_xuat_xuoc.py` → `runs/STAGE1/khao_sat_xuoc/` (`khao_sat_xuoc.xlsx` · `good_anomaly.xlsx` · `chi_tieu_linevue.xlsx` · `goc_truc_bang.xlsx` · `goc_truc_linevue.json` · `nguong_de_xuat.json` · `de_xuat_xuoc.html`).

## 0c. THỬ 3 TẦNG ĐỘC LẬP RF-DETR (Andy Tin #2625 / #2626 · CA-060) — notebook mục ⑧ · `runs/STAGE1/khao_sat_xuoc/hinh/08_ba_tang_doc_lap.png`
⚠️ **§0b (chỉ tiêu trên box RF) KHÔNG dùng làm Technical Specification** — mẫu, vùng đo, nhãn đều qua RF-DETR (CA-060).

| Tầng | Dữ liệu (không qua box máy) | Kết quả |
|---|---|---|
| 1 Technical Specification | vết xước Andy **vẽ mù / tay** — pilot T11 · E2 · E3 · Q4 (85 ảnh) | **182 vết: 177 light · 5 important** (cả 5 ở pilot) — theo chính nhãn độc lập của Andy, xước LineVue gần như toàn mức **light**; không đủ mẫu "important" để học ranh giới chấp nhận / lỗi |
| 2 RF-DETR tìm vết | Q4 (vẽ mù, chưa từng train), p23 đã lưu, top-7, IoU ≥ 0,3 | **19 / 48 vết xước = 40 %** [KTC 95 % 27–54 %] (bộ ghép đơn giản; bản EXP-119 mọi lớp 24 / 55, bộ này 21 / 55) |
| 3 Tích hợp trên Q4 | 48 vết người vẽ | RF bỏ sót **29** · 0 vết important → vùng chỉ phụ thuộc **chuẩn**: light = chấp nhận ⇒ máy cho qua hết, không gì cần xem · light = người xem ⇒ người nhận 19 / 48 (40 %) |

**Mâu thuẫn chuẩn cần Andy quyết:** khi vẽ mù, Andy gán gần như mọi xước là **light**; khi chấm trang Stage 1, Andy gọi **40 % box xước RF là "lỗi"** (OP04 + X141 40 / 102). Hai cách chấm khác nghĩa → phải có **một định nghĩa viết ra** "xước light có là lỗi không / khi nào" trước khi đặt ngưỡng; số đo không thay được quyết định này.

## 0d. TIÊU CHUẨN XƯỚC v0 — AutoLine tự đề xuất, Andy review và chỉnh (Andy Tin #2627 / #2628) — notebook ⑨ · `runs/STAGE1/khao_sat_xuoc/hinh/09_tieu_chuan_v0.png`
**Hướng (Andy):** James chưa có định nghĩa chuẩn bằng con số, chỉ chia good / anomaly bằng mắt → AutoLine đề xuất tiêu chuẩn số từ thống kê → áp cho model → Andy review, chỉnh. **Chống vòng tròn (CA-060):** số lấy từ nguồn không do model sinh — thư mục khách · mức Andy gán khi vẽ mù · Hydro; nhãn Stage 1 chỉ để xem hệ quả.

| Nguồn độc lập | Nói gì về xước | Số |
|---|---|---|
| Thư mục good / anomaly của khách (cáp A: 422 good · 312 anomaly) | **Không tách** theo năng lượng cạnh: mọi ngưỡng gắn ảnh good và anomaly gần như cùng tỉ lệ | AUC ảnh 0,47 · t = 340 (p90 good): good 10 % · anomaly 9 % (`runs/STAGE1/khao_sat_xuoc/v2/tieu_chuan_v0.csv`) |
| Mức Andy gán khi vẽ mù (4 tập) | Xước LineVue gần như toàn **light** | 177 / 182 light (§0c) |
| Hydro | light = rộng < 1/3 sợi · important = rộng > 1/3 | RPT-055 §2 |

**Luật v0 (đề xuất từ nguồn độc lập):** xước **mặc định CHẤP NHẬN**; **người xem** khi rộng ≥ 1/3 sợi (Hydro important) **hoặc** cạnh ≥ p95 ảnh good (378); không tự gọi lỗi (không có mẫu). Hệ quả: gắn 26 % ảnh good và 26 % ảnh anomaly (không phân biệt thư mục khách — đúng như dữ liệu khách) · người xem 8–16 % box · **box Andy gọi lỗi ở Stage 1 bị cho qua 22 / 24 · 14 / 16 · 42 / 44 · 19 / 19** (`runs/STAGE1/khao_sat_xuoc/v2/tieu_chuan_v0.csv`).

**Đọc:** với xước, **thư mục khách không chứa thông tin "lỗi"** — ảnh anomaly của khách không có xước sắc / rộng hơn ảnh good; anomaly do lớp khác (bám bẩn tách 0,74 — ALN-RPT-049). Hai nguồn độc lập (khách · vẽ mù) cùng nói: **xước LineVue ≈ chấp nhận**. Nhãn Stage 1 của Andy **chặt hơn khách** (40 % box xước gọi lỗi). Đây là chỗ Andy review: giữ v0 (theo khách) hay siết chặt hơn khách (cạnh ≥ ~60 → người xem, ~70 % box phải xem) — notebook ⑨ sửa `MOC_V0` / ④ sửa `PHUONG_AN` rồi Run All.

## 10. KIỂM TRA TUÂN THỦ QUY TRÌNH MỚI (Andy Tin #2608 — `/khao-sat` · AIMS §16 · QĐ 388 / 394)
| Bước quy trình | Yêu cầu | Đã làm (v2) | v1 (19/11) | Đạt |
|---|---|---|---|---|
| 1 Hàng đợi | ghi PROJECT_STATUS trước khi làm | (phiên 67) 8 · Tin #2608 | có | ✅ |
| 2 Từ khoá máy | `kiem_ke.py --lop` (không đoán tay) | 14 từ khoá chính từ cây lớp + 14 chỉ tiêu `machine_spec` → `runs/kiem_ke/xuoc.json` | ~8 nguồn chọn tay (CA-057) | ✅ |
| 2b Bật cổng G2 + Stop | `nhat_ky_doc.py --bat-dau` | bật trước khi đọc; tắt khi xong | chưa có công cụ | ✅ |
| 2b Mắt xích không mang tên lớp | `quan_he_code.py` | tìm ra `nguong_la_loi_bang_chung.yaml` (AUC lô 1 / 2) — v1 không trích | chưa có | ✅ |
| 2b Hồ sơ đầu vào **trước** khi tính | `ho_so_dau_vao.py` | 5 tập · cờ cáp A · GT không độc lập · GE20 chỉ tham khảo — **phát hiện + sửa lỗi công cụ P1** | chưa có | ✅ (sau sửa) |
| 3 Đọc theo hạng | hạng đầu + DONE / APPROVED liên quan | RPT-055 (hạng đầu) + EXP-047 · RPT-049 · EXP-113 §6C · EXP-140 · RPT-054 · EXP-065 · YAML bằng chứng; 5 nguồn tổng kết chưa đọc — ghi lý do ở ô A · Method | không | ✅ |
| 4 Notebook từ mẫu, id cố định | `_mau_ipo_5m.ipynb` | `notebooks/chi_tieu_xuoc.ipynb` 13 ô | notebook riêng, không đủ ô gate | ✅ |
| 5–6 A / B 10 ô | 5M có nguồn + mức tin | đủ (`test_ipo_5m`) | đủ (sau QĐ 388) | ✅ |
| 7 C viết **trước** khi tính | thước đo + mức đạt | M1 AUC 0,70 / 0,60 · ≥ 10 box · M2 an toàn ≤ 10 % · giảm công < 50 % — ghi trước lần chạy đầu | mức đạt không chốt trước | ✅ |
| 8 Kiểm sha trước khi tính | lệch → dừng | 12 / 12 (thêm X113 + số đo X113) | 4 mục | ✅ |
| 9 Tính + xem hình | bảng → phân bố → ma trận → chi tiết | đủ · đã xem hình | có | ✅ |
| 10 Kết luận có nguồn · bằng chứng ngược · cờ GT · 6 gate | `kiem_trich_dan.py` | ĐẠT (notebook + README) | thiếu bằng chứng ngược / gate | ✅ |
| 11 `test_ipo_5m` · báo Andy · sổ cái | | xanh · SC-20261120-04 | — | ✅ |

**Điểm yếu của chính quy trình (tìm ra khi chạy thật — P1 sửa cùng lượt · P2–P4 làm theo Andy Tin #2609):**
| # | Vấn đề | Hệ quả | Xử lý |
|---|---|---|---|
| P1 | `ho_so_dau_vao` gọi mọi ảnh lô khác X140F là **cáp C** (không có mask → bề rộng 0 → dải đầu) | hồ sơ đầu vào báo sai phân bố cáp (OP04 "C 20", thật A 12 · B 6 · C 2) | **đã sửa** (`khao_sat_xuoc.loai_cap` theo lô, không đoán khi thiếu mask) + 2 test hồi quy |
| P2 | G2 "hạng đầu" = nguồn điểm phụ cao nhất → ở đây chỉ **1 nguồn** → đạt dễ; nguồn quyết định (X113V1 / V2) đến từ bảng **Material**, G2 không đo | cổng G2 không bắt được lỗi CA-057 đúng loại (bỏ sót kho dữ liệu) | **đã làm (Andy Tin #2609):** G2b `nhat_ky_doc.phu_kho` — mọi kho có box của lớp phải được nhắc trong báo cáo; cổng Stop chặn khi thiếu · thử thật: RPT-055 **v1 bị bắt** (thiếu GE20 · X113V1 · X113V2), v2 đạt |
| P3 | `kiem_ke` đếm box kho nhãn chỉ ở `nhan`, không đếm `am` (box bỏ) | X113V2 hiện 21 box, thật 72 (51 bỏ) — phía âm bị giấu | **đã làm:** đếm `am` thành dòng `muc = bo` · X113V2 nay 21 lỗi + 51 bỏ |
| P5 | Claude tạo notebook **mới** `chi_tieu_xuoc_v2.ipynb` thay vì cập nhật `chi_tieu_xuoc.ipynb` — trái AIMS §16.5 N2 ("một notebook / chủ đề, cập nhật + chạy lại, không tạo bản mới") | hai notebook cùng chủ đề, dễ đọc nhầm bản cũ | **đã gộp (Andy Tin #2613 "nhìn đây chi_tieu_xuoc.ipynb"):** nội dung v2 viết lại vào `chi_tieu_xuoc.ipynb` theo kiểu hình của bản phiên 65 + KTC 95 % + xác suất (AIMS §16.5 N3b); tệp v2 còn — xoá cần lệnh "xoá" |
| P4 | Kho nhãn khác **chuẩn chấm** (S1 / S0 chuẩn vết / S0 thư mục khách) nhưng registry không ghi trường chuẩn | dễ gộp nhầm "lỗi" khác nghĩa | **đã làm:** `configs/data_sources.yaml` trường `chuan_cham` (5 tập có kho) · `kiem_ke` hiện cột `chuan_cham` cho từng kho, thiếu → "CHƯA GHI (registry)" |

## 11. LUẬT CẤP ẢNH v0.5 — từ review CVAT của Andy (phiên 68, Tin #2650–#2660) — ĐỌC PHẦN NÀY TRƯỚC
Dữ liệu: CVAT task 62 — 12 ảnh Y143 (không vẽ mù) · 84 box máy · Andy sửa box + kết luận cả ảnh (HUMAN CONFIRMED, 1 người) · `runs/STAGE1/khao_sat_xuoc/cvat_xuoc_v0.json`. Code `scripts/luat_anh.py` · ngưỡng `configs/luat_anh_xuoc_v0.yaml` · test `tests/test_luat_anh.py` (6) · 0 USD.

### 11.1 Andy sửa gì (84 box máy)
| giữ đúng lớp | đổi lớp | xoá trùng | xoá (Andy không tính lỗi) | Andy thêm |
|---|---|---|---|---|
| 39 | 3 | 11 | 31 | 4 |
Khớp chuẩn máy ↔ Andy 42 / 73 = 58 % · cùng lớp 39 / 42 · phủ 42 / 46. Andy Tin #2655: **không phải máy nhầm — hai chuẩn chưa khớp, cả hai đang xây** (RPT-038 §9b T65). Chỗ lệch chính = **cáp**: Andy giữ cáp A 40 / 48 · B 1 / 19 · C 1 / 6.

### 11.2 Sáu case Andy chỉ → luật
| # | ảnh | Andy | số đo | thành luật |
|---|---|---|---|---|
| 1 | Y143-02 | vòng đỏ = cáp **biến màu do keo cao su** | tối −14,4 L\* · sắc Δ < 1 · vân còn · ranh ngang 30 px · bám cáp giữa 2 khung | cờ keo → **người xem** (`chan_doan_keo` — 1 mẫu chưa tách được bóng nắng) |
| 2 | Y143-04 | 2 đường xước dọc; vẽ đúng 2–3 box / đường; luật 0,5 sợi "chưa đúng" | khe trái 0,03 / 0,11 / 0,43 / 2,64 sợi · phải 2,28 / 1,08 | **gộp box khe ≤ 0,5 sợi áp ĐÚNG → trái 2 · phải 3 box = đúng ý Andy**; lỗi cũ = máy không áp luật |
| 3 | Y143-06 | deposit theo xoắn + overheat (rất nhiều) · vùng 2 máy thiếu · không đạt; xước 3 / 4 / 5 + deposit nhỏ 6 chấp nhận | vùng không tối hơn — chấm tối ×2,3 / ×3,2 · deposit 6,2 sợi² ↔ box 6 0,37 | **deposit tổng ≥ 3 sợi² → không đạt** |
| 4 | Y143-08 | 1 đường thẳng suốt chiều dài = không đạt; (a) box nhỏ rải rác chấp nhận, **gom lại > 1/2** ảnh = lỗi; (b) khe > 0,5 sợi = 2 box | 14,8 sợi = 95 % ảnh | **xước + mài mòn gom lại ≥ 7,8 sợi (= 1/2 ảnh cáp A) → không đạt** |
| 5 | Y143-10 (thư mục **good**) | xước nhỏ 1 / 3 / 6 / 7 + mài mòn lốm đốm 2 / 4 / 5 / 8 (8 máy sót) → không đạt; mài mòn kéo dài như xước tính như xước (Tin #2662) | mài mòn sáng +8…+17 L\* ở hông cáp · vết đều ≤ 3,8 sợi | **mài mòn ≥ 4 đốm → không đạt** (v0.4; Y143 không đổi 10 / 11 · OP03-15 đổi đạt → không đạt) |
| 6 | Y143-12 · 14 · 16 (thư mục **good**) | "áp rule trên thì những trường hợp này không đạt" (Tin #2663) | v0.4: 12,8 · 12,9 sợi ✅ · Y143-16 **7,4 < 7,8** ❌ — xước chạy tiếp thành deposit cùng sợi | **chuỗi tính cả DEPOSIT cùng đường** (v0.5) → Y143-16 9,2 sợi ✅ |

### 11.3 Kết quả — 11 ảnh Andy có kết luận (luật rút từ chính các ảnh này → CHƯA độc lập)
| bản | trên box ANDY đã sửa | trên box MÁY gốc |
|---|---|---|
| v0.1 (chuỗi theo tâm x · % ảnh) | 7 / 11 | — |
| v0.2 (chuỗi xiên · sợi · chuỗi dài nhất) | 9 / 11 + 1 người xem | 8 / 11 + 2 người xem |
| v0.3 (gom lại = tổng · gộp 0,5 sợi) | 10 / 11 | 8 / 11 |
| v0.4 (+ mài mòn ≥ 4 đốm) | 10 / 11 | 8 / 11 |
| **v0.5 (+ deposit cùng đường vào chuỗi)** | **11 / 11** | **9 / 11** (lệch Y143-20 / 22 cáp B — box máy thừa) |
v0.3 lệch: box Andy — **Y143-16** gom lại 7,4 sợi < 7,8 (sát ngưỡng; 47 % ảnh) · box máy — **Y143-20 / 22 (cáp B, Andy đạt)** bị kết lỗi do box máy thừa cộng dồn (9,6 / 8,8 sợi) + Y143-16.
Gộp box xước (vẽ nhãn): Y143-04 Andy 8 → 5 · máy 7 → 2 · Y143-12 máy 5 → 1 · Y143-22 máy 6 → 4.

### 11.4 Đề xuất (việc kế, theo thứ tự)
1. **Dùng luật v0.3 làm kết luận ĐỀ XUẤT cấp ảnh** trên lô kế (OP02 / OP03): máy điền đạt / không đạt + lý do, Andy chỉ xác nhận → đo khớp độc lập (chưa thấy dữ liệu).
2. **Box máy cáp B / C** — nguyên nhân 2 / 3 lệch trên box máy; Andy giữ 2 / 25 box ở B / C → lọc box B / C chặt hơn trước khi gom (cần đo trên lô có cáp B / C, không chỉnh theo 2 ảnh).
3. **Keo** — cần thêm 5–10 mẫu Andy chỉ (video khác) để tách keo ↔ bóng; tới lúc đó cờ keo = người xem.
4. **Deposit theo xoắn** (máy bỏ sót vùng 2): đặc trưng chấm tối / sần thay độ tối — đưa vào bước tìm deposit khi có thêm mẫu.
5. Y143-16 sát ngưỡng → giữ 7,8 sợi (= lời Andy "1/2 ảnh"), không hạ theo 1 ảnh.

### 11.5 Áp luật v0.3 làm ĐỀ XUẤT trên lô OP02 / OP03 (Andy Tin #2661 "tiếp tục") — kiểm ĐỘC LẬP
`scripts/cvat_luat_anh.py tao OP02 | OP03`: CVAT task **63** (OP02) · **64** (OP03) — 20 + 20 ảnh, box máy xước gộp 0,5 sợi (126 → 88 · 136 → 98), thẻ `ket_luan` máy điền sẵn + `may_de_xuat` (lý do), Andy tích `da_xac_nhan`. Khứ hồi ĐẠT.
| lô | đề xuất máy | theo cáp | thư mục khách |
|---|---|---|---|
| OP02 | không đạt 14 · đạt 5 · người xem 1 | A: 11 / 12 không đạt · B: 2 / 6 · C: 1 / 2 | **20 / 20 good** |
| OP03 | không đạt 14 · đạt 5 · người xem 1 | A: 10 / 12 · B: 2 / 6 · C: 2 / 2 | **20 / 20 good** |
⚠️ Máy kết "không đạt" 28 / 40 ảnh khách để good. Hai khả năng: (a) box máy thừa cộng dồn (như Y143-20 / 22) → luật quá chặt trên box máy; (b) chuẩn Andy chặt hơn khách (QĐ 324: chuẩn ≠ thư mục khách). Andy xác nhận → `python scripts/cvat_luat_anh.py kiem OP02` tách được (a) ↔ (b).

## 12. BẢNG NGƯỠNG THEO NHÓM LỖI — trạng thái (Andy Tin #2689 / #2690, phiên 68) — nguồn sống, cập nhật khi Andy gửi khảo sát mới
Chưa ngưỡng nào kiểm trên dữ liệu ĐỘC LẬP (đầu tiên: ALN-375 OP02 / OP03). Danh sách ảnh mẫu Andy: `configs/mau_andy_v0.yaml` (đọc qua `scripts/mau_andy.py`).

### 12.1 Khá chắc
| nhóm | ngưỡng | vai trò | căn cứ | còn thiếu | tệp |
|---|---|---|---|---|---|
| Gộp box xước | khe ≤ 0,5 sợi → gộp | vẽ box | QĐ 164 + QĐ 396 · Y143-04 trái 2 · phải 3 box (= Andy) | — | `configs/luat_anh_xuoc_v0.yaml` gop_box · `scripts/do_khe_box_xuoc.py` |
| Mài mòn lốm đốm | ≥ 4 đốm → không đạt | luật ảnh | QĐ 396 · Andy xác nhận Tin #2664 | 1 ảnh mẫu (Y143-10) | `configs/luat_anh_xuoc_v0.yaml` mai_mon |
| Xước nổi / lõm nhỏ lấm chấm | chấm tối nhỏ ≥ 2,0 / sợi² | ghi nhận / cờ | AUC 0,996 · 34 / 34 · R 2 / 139 (trong từng video ≥ 0,997) | 2 video | `configs/suoc_noi_gan_v0.yaml` · `scripts/khao_sat_mau_andy.py` |
| Vùng xước li ti dày đặc (cả ảnh) | vạch sáng mảnh ≥ 3,85 / sợi² | ghi nhận `day_dac` | QĐ 398 · AUC 0,970 · 20 / 22 · R 4 / 73 | 1 video | `configs/vung_day_dac_v0.yaml` · `scripts/khao_sat_vung_day_dac.py` |

### 12.2 Tạm — còn yếu
| nhóm | ngưỡng | vai trò | vì sao chưa rõ | việc |
|---|---|---|---|---|
| Xước gom lại (xước + mài mòn + deposit cùng đường) | ≥ 7,8 sợi → không đạt | luật ảnh (QĐ 396) | 11 / 11 trên box NGƯỜI sửa; box RF thô vượt 84 % ảnh good | ALN-376 lọc box |
| Deposit | tổng ≥ 3 sợi² → không đạt | luật ảnh (QĐ 396) | chọn giữa 1,0 ↔ 6,2 từ 1 ảnh | ALN-375 · ALN-380 |
| Keo cao su | tối ≥ 10 L\* · Δsắc ≤ 3 · ranh ≤ 60 px · vân ≥ 0,8 | cờ người xem | 1 mẫu; bắt nhầm bóng nắng | ALN-379 |
| Sợi biến màu / rỗ (cáp nhỏ) | nâu ≥ 0,10 hàng · rỗ ≥ 9 / sợi² | cờ người xem | 1 video; rỗ có khe 5,7 → 13,6; sợi nâu chưa có nhóm sạch Andy xác nhận | ALN-379 |
| Vệt mép sợi mài bóng (cáp lớn) | tương phản ≥ 30 · liền ≥ 0,6 · rộng ≤ 8 px | ghi nhận (nhẹ) | 9 / 9 đúng dạng bằng mắt Claude, chưa nhãn Andy; chưa quyết loại khỏi gom lại | ALN-374 |
| Gom box vùng (RF điểm thấp) | điểm ≥ 0,04 · ≥ 3 box chồng | đề xuất box vùng (QĐ 397) | chọn theo 1 ảnh OP03-04 | ALN-375 |

### 12.3 Chưa có ngưỡng
| nhóm | lý do | việc |
|---|---|---|
| Xước dọc trục (case 2) | pixel không tách (AUC ≤ 0,72) — vạch gần trùng hướng rãnh sợi (~12°) | ALN-376 |
| Mài mòn hai biên | so trong cùng ảnh 4 ảnh: vạch sáng ×1,1–2,3 · L\* p90 +6…+12 nhất quán, chưa đủ mẫu | ALN-379 |
| Crush nhỏ ↔ nổi / lõm | cùng họ số đo — cần thước HÌNH DẠNG | ALN-383 |
| Chấm / mốc biên–khe (cáp lớn) | mới mô tả xu hướng (biên trái ×2,3 · 50 % trong khe) | — |
| Vùng dày đặc định vị theo ô | ô 7,5 (chặt) ↔ 6,0 (nhạy) — vùng chồng 6–7,5 | ALN-381 |

### 12.4 Nhóm lỗi tách từ ANOMALY (Andy Tin #2691 trở đi) — đặc tính làm ảnh KHÔNG ĐẠT so cùng dạng ở good
| nhóm | so với | ngưỡng tạm | căn cứ | trạng thái | tệp |
|---|---|---|---|---|---|
| Mài mòn anomaly (17 ảnh inspection_04) | mài mòn good cùng video (82) | vạch tối mảnh ≥ 4,5 / sợi² (11 / 17 · good 22 / 82) · hoặc kết hợp k ≥ 2,5 (11 / 17 · 9 / 82) | AUC 0,79 / 0,82 · mài mòn lan vào giữa cáp, vân bị phá, vệt sáng dài mảnh | TẠM — tách vừa | `scripts/so_sanh_nhom_mau.py` · `runs/STAGE1/so_sanh_nhom_mau/anomaly_Abrassion__Abrassion/` |
| **Xước anomaly** (10 ảnh `anomaly/Srcatch`, Tin #2694) | mài mòn good cùng video (82) + mài mòn anomaly (17) | % pixel vạch sáng ô dày nhất ≥ 16 → 7 / 10 · mài mòn anomaly 2 / 17 · good 0 / 82 · hỗ trợ coh < 0,93 | AUC 0,95 (↔ good) · 0,90 (↔ mài mòn anomaly) · búi vạch sáng rối tập trung | TẠM — n = 10 | `configs/luat_anh_xuoc_v0.yaml` xuoc_anomaly |
| **Deposit anomaly** (240 ảnh, 9 nguồn, Tin #2696) | good cùng video (4 video: 65 deposit ↔ 280 good), cùng mask | k = z(L\* p10 thấp) + z(ô vạch sáng) + z(coh thấp) ≥ 4 → 49 / 65 · good 12 / 280 | AUC 0,920 (L p10 0,874 · ô vạch sáng 0,866 · coh 0,842) · nặng = mảng đen sần dọc sợi | TẠM — deposit nhẹ (vệt dơ mờ) sót; 175 ảnh chưa có good cùng video | `configs/deposit_v0.yaml` |
| **Chảy tràn (Welded LineVue)** (2 ảnh inspection_49, Tin #2697) | cáp thường cùng ảnh + 390 ô good + 108 ô deposit nặng | ô 160 × 460: nứt ≥ 24 % · nhám ≥ 6,0 · coh ≤ 0,91 → 3 / 3 · good 6 / 390 · deposit 0 / 108 | lớp trắng vỏ nứt, rãnh sợi mất | TẠM — 2 ảnh; lớp CHỜ ANDY (QĐ 220 / 258 d = deposit nặng) | defect_spec WELDED_STRAND `dac_tinh_linevue_chay_tran` |

### 12.5 MÀI MÒN — ĐÃ CHỐT vào technical spec (QĐ 399, Andy Tin #2693) — `configs/ref018_v3/defect_spec.yaml` ABRASION `nguong_chot_qd399`
| dạng | ngưỡng | mức |
|---|---|---|
| biên sáng do hướng sáng video | loại trừ — chỉ so cùng ảnh / cùng video | không lỗi |
| mài mòn biên | L\* p90 ≥ đoạn biên sạch cùng ảnh + 5 · vạch sáng ≥ 1,1× | nhẹ |
| vệt mép sợi mài bóng | tương phản ≥ 30 · liền ≥ 0,6 · rộng ≤ 8 px | nhẹ |
| mài mòn vùng | coh ≥ 0,94 (vân còn) | nhẹ |
| lốm đốm | ≥ 4 đốm | KHÔNG ĐẠT |
| mòn nặng (lan giữa cáp, vân phá) | k ≥ 2,5 (vạch tối + ô vạch sáng − coh, chuẩn hoá theo mài mòn good) | nghi không đạt → người xem |

### 12.6 XƯỚC — ĐÃ CHỐT vào technical spec (QĐ 400, Andy Tin #2695) — `configs/ref018_v3/defect_spec.yaml` LONG_SCRATCH `nguong_chot_qd400`
| dạng | ngưỡng | mức |
|---|---|---|
| vẽ box | khe ≤ 0,5 sợi → gộp | — |
| xước rời | dài < 3 sợi | chấp nhận |
| gom lại (xước + mài mòn + deposit cùng đường) | tổng phủ ≥ 7,8 sợi — trên box đã lọc / người sửa | KHÔNG ĐẠT |
| vùng li ti dày đặc | cả ảnh vạch sáng ≥ 3,85 / sợi² · ô ≥ 7,5 | ghi nhận `day_dac` |
| nổi / lõm lấm chấm (+ crush nhỏ) | chấm tối ≥ 2,0 / sợi² | ghi nhận / cờ |
| dọc trục (case 2) | chưa ngưỡng pixel → dùng gom lại | — |
| xước nặng (anomaly) | % pixel vạch sáng ô dày nhất ≥ 16 (coh < 0,93 hỗ trợ) | nghi không đạt → người xem |

Đích: gom mọi ngưỡng vào `configs/ref018_v3/decision_spec.yaml` kèm trạng thái MEASURED / THRESHOLD (ALN-377).

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v2.15 | 2026-11-20 | §12.4 chảy tràn / Welded LineVue (Andy Tin #2697) → defect_spec v0.11 |
| v2.14 | 2026-11-20 | §12.4 deposit anomaly (Andy Tin #2696) — điểm k AUC 0,920 |
| v2.13 | 2026-11-20 | §12.6 QĐ 400 chốt ngưỡng xước vào technical spec (defect_spec v0.10) |
| v2.12 | 2026-11-20 | §12.4 xước anomaly (Andy Tin #2694) — ô vạch sáng ≥ 16 % |
| v2.11 | 2026-11-20 | §12.5 QĐ 399 chốt ngưỡng mài mòn vào technical spec (defect_spec v0.9) |
| v2.10 | 2026-11-20 | §12.4 nhóm lỗi tách từ anomaly — mài mòn anomaly ↔ good (Andy Tin #2691) |
| v2.9 | 2026-11-20 | §12 bảng ngưỡng theo nhóm lỗi + trạng thái (Andy Tin #2689 / #2690 "lưu ngay vào báo cáo") — 4 khá chắc · 6 tạm · 5 chưa có |
| v2.8 | 2026-11-20 | QĐ 396 (Andy Tin #2670) duyệt luật v0.5 + cờ người xem (keo · sợi biến màu / rỗ cáp C) · defect_spec v0.6 · thẻ CVAT OP02 / OP03 lên v0.5 (không đạt 31 · đạt 7 · người xem 2 / 40) |
| v2.7 | 2026-11-20 | case 6 (Andy Tin #2663) Y143-12 / 14 / 16 không đạt → luật v0.5 chuỗi gồm deposit cùng đường · box Andy 11 / 11 · box máy 9 / 11 |
| v2.6 | 2026-11-20 | case 5 (Andy Tin #2662) Y143-10 mài mòn lốm đốm → luật v0.4 mài mòn ≥ 4 đốm |
| v2.5 | 2026-11-20 | §11.5 áp luật v0.3 làm đề xuất trên OP02 / OP03 (CVAT task 63 / 64) — máy kết không đạt 28 / 40 ảnh thư mục good |
| v2.4 | 2026-11-20 | Phiên 68 (Andy Tin #2650–#2660): §11 luật cấp ảnh v0.3 từ review CVAT task 62 — 4 case Andy (keo · gộp 0,5 sợi · deposit theo xoắn · xước gom lại > 1/2 ảnh) · khớp 10 / 11 box Andy · 8 / 11 box máy · `scripts/luat_anh.py` + `chan_doan_keo.py` + YAML + test |
| v2.3 | 2026-11-20 | Andy Tin #2621 / #2622: bộ 4 đặc trưng cạnh (E · O · S · F) — `scripts/dac_trung_canh.py` + test · notebook ③c · tổ hợp không hơn năng lượng; hướng cạnh = cờ khe sợi |
| v2.2 | 2026-11-20 | Andy Tin #2612 / #2613: trình bày bằng HÌNH như notebook phiên 65 — gộp vào `notebooks/chi_tieu_xuoc.ipynb`: ① AUC + KTC 95 % (bootstrap) 5 câu hỏi · ② phân bố theo kho · ③ **xác suất** P(lỗi \| chỉ tiêu) + KTC Wilson · ④ chuẩn sửa được + hình lọt / xem + ma trận nhầm · ⑤ quét ngưỡng (đường) · ⑥ ảnh · ⑦ Hydro · AIMS N3b |
| v2.1 | 2026-11-20 | Andy Tin #2611: notebook thêm ① TIÊU CHUẨN (sửa → Run All) · ③b quét ngưỡng cạnh · ④ xem ảnh từng vùng 4 kho · **sửa khuyến nghị** — (c) với ngưỡng từ ảnh good không an toàn; không ngưỡng một chỉ tiêu nào vừa an toàn vừa giảm công · khe sợi trong box bỏ |
| v2.0 | 2026-11-20 | ALN-372 (Andy Tin #2608): khảo sát lại qua cổng mới — thêm X113V1 / V2 (225 box) · `d_canh` tách ở mọi kho · chuẩn bề rộng §7 không đạt mức an toàn · §0b + §10 tuân thủ quy trình · sửa lỗi `ho_so_dau_vao` gọi cáp C |
| v1.0 | 2026-11-19 | Phiên 65 — Andy Tin #2504–#2510: phân tích chỉ tiêu xước Hydro ↔ LineVue · đề xuất chuẩn bề rộng (Hydro + good) · B1 góc trục · thẩm định Copilot (CONS-078) · kế hoạch T55 |
