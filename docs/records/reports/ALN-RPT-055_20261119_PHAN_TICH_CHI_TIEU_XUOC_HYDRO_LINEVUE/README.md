# ALN-RPT-055 — Phân tích chỉ tiêu vết XƯỚC (LONG_SCRATCH) Hydro ↔ LineVue + đề xuất chuẩn + kế hoạch
ID: ALN-RPT-055 | Version: v1.0 | Status: DONE (phân tích) · đề xuất chuẩn CHỜ ANDY KIỂM | Date: 2026-11-19
Truy vết: TASK v0.2 **T55** (mới) · T54 · T53 · ALN-355 · QĐ 368 · QĐ 374 · QĐ 380 · QĐ 382 · QĐ 324 · [ALN-CONS-078](../../consultations/ALN-CONS-078_20261119_CONSULTATION_REPORT_DANH_GIA_COPILOT_XUOC.md) · Andy Tin #2504–#2510
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue · cohort `X140F` 917 ảnh · nhãn Stage 1 `OP04` + `X141`) · đặc tả = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)
**Kết quả cũ đã tra:** [KHAO_SAT_SCRATCH_HYDRO](../../Andy_Note/KHAO_SAT_SCRATCH_HYDRO/ket_luan_thong_ke.md) (142 mask Hydro) · ALN-278 góc trục Hydro · EXP-140 v0.5 (good ↔ anomaly) · ALN-RPT-049 · ALN-RPT-054 (EXP-141) · EXP-116 (nhô / lõm, QĐ 301) · QĐ 298 (coh theo cáp) · EXP-108 / 118 / 138 (đa biến).
Chi phí: **0 USD** — chỉ phân tích lại số đã lưu + đo góc từ mask đã lưu. Không đổi YAML / ngưỡng / nhãn.

---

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

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-19 | Phiên 65 — Andy Tin #2504–#2510: phân tích chỉ tiêu xước Hydro ↔ LineVue · đề xuất chuẩn bề rộng (Hydro + good) · B1 góc trục · thẩm định Copilot (CONS-078) · kế hoạch T55 |
