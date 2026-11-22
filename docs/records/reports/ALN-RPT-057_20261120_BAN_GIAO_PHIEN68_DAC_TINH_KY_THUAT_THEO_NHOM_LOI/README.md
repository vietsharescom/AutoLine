# ALN-RPT-057 — Báo cáo bàn giao phiên 68: đặc tính kỹ thuật theo nhóm lỗi LineVue — đã thử gì · làm được gì · kết quả ở đâu · đặc tính nào vào code · thử tiếp gì
ID: ALN-RPT-057 | Version: v1.0 | Status: DONE — bàn giao (Andy Tin #2707) | Date: 2026-11-20
Truy vết: TASK v0.2 **T55** (tiêu chuẩn xước) · **T53** (Stage 1 OPERATE) · QĐ 374 (chỉ LineVue) · QĐ 382 / 383 · **QĐ 396 · 397 · 398 · 399 · 400** · backlog ALN-373 … ALN-385
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue) + danh sách mẫu Andy [`configs/mau_andy_v0.yaml`](../../../../configs/mau_andy_v0.yaml) · đặc tả = [Sổ đặc tính V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) ← [`configs/ref018_v3/defect_spec.yaml`](../../../../configs/ref018_v3/defect_spec.yaml) **v0.12**
**Kết quả cũ đã tra:** `tra_cuu.py` (deposit · dày đặc · CVAT) → EXP-072 (vùng dày đặc không ra ngưỡng — đo vết tối) · QĐ 256 / 258 (deposit theo giai đoạn, D-d chảy tràn, D-e keo) · QĐ 220 (welded = chảy đứt) · Tin #2096 / #2098 (deposit: độ tối AUC 0,74, mức theo cỡ) · REF-016 V8 (box vùng `day_dac`) · RPT-053 · RPT-055 §0–§10.
Chi phí: **0 USD** — đo pixel trên máy, không GPT, không train. Không đụng Gold / nhãn LineVue v1.5 (QĐ 92).

> **ĐỌC NHANH**
> 1. Phiên 68 **không mở EXP** — toàn bộ là **phân tích vận hành** (OPERATE, QĐ 382) trên mẫu Andy chỉ: 12 ảnh Y143 review trên CVAT + **7 nhóm mẫu good** + **4 nhóm anomaly** (≈ 860 ảnh).
> 2. Kết quả = **ngưỡng theo nhóm lỗi** đã ghi vào technical spec máy đọc (`defect_spec.yaml` v0.12, QĐ 396–400) + **luật cấp ảnh v0.5** (`scripts/luat_anh.py`) + CVAT lô OP02 / OP03 có **kết luận máy điền sẵn** chờ Andy xác nhận.
> 3. **Mọi ngưỡng là TẠM** — rút từ chính mẫu Andy chỉ (nhiều nhóm chỉ 1–2 video), **chưa kiểm độc lập**. Phép kiểm độc lập đầu tiên = **ALN-375** (Andy xác nhận 40 ảnh OP02 / OP03).
> 4. Vấn đề lớn nhất phát hiện: luật "gom lại ≥ 7,8 sợi" đúng trên **box người sửa** (11 / 11) nhưng trên **box RF thô** vượt ở **84 % ảnh good** → phải **lọc box trước khi gom** (ALN-376) trước khi cho máy tự kết luận.

---

## 1. Bối cảnh — vì sao làm
- Phiên 67 dựng tiêu chuẩn xước v0 + trang review; Andy Tin #2645 "làm CVAT". Phiên 68 bật CVAT, Andy chấm **cả ảnh** (đạt / không đạt) 12 ảnh Y143 và giải thích từng case → Claude đo, dựng luật.
- Andy sau đó đưa lần lượt các **thư mục mẫu** (tách từ `good/` và `anomaly/`) để tìm **đặc tính nổi bật nhất** của từng dạng lỗi → ngưỡng → ghi technical spec.
- Nguyên tắc đo (rút ra trong phiên): **so cùng video / cùng ảnh** (ánh sáng mỗi video khác hẳn — biên trái sáng +36 L\* là ánh sáng, không phải lỗi) · **cùng kiểu mask** cho mọi nhóm (mask SAM ↔ mask dự phòng làm đảo chiều số đo) · đơn vị **theo sợi** (cáp A 69,3 · B 56,0 · C 43,6 px / sợi).

## 2. Đã thử / khảo sát những gì (theo thứ tự trong phiên)
| # | Tin Andy | Mẫu | So với | Đặc tính nổi bật nhất | Kết quả | Trạng thái |
|---|---|---|---|---|---|---|
| 1 | #2650–#2655 | CVAT task 62 — 12 ảnh Y143 (Andy sửa 84 box máy + kết luận cả ảnh) | box máy | — | giữ 42 · đổi lớp 3 · xoá trùng 11 · xoá (Andy không tính lỗi) 31 · thêm 4 → khớp chuẩn 58 % (Andy: "hai chuẩn chưa khớp, cả hai đang xây") · lệch chính theo **cáp** (A giữ 40 / 48 · B 1 / 19 · C 1 / 6) | xong |
| 2 | #2656 | Y143-02 — keo cao su biến màu | mặt cáp cùng ảnh | tối đi −14,4 L\* · sắc không đổi · vân còn · ranh ngang 30 px · bám cáp giữa 2 khung | kho 2.241 ảnh: 44 cờ, ~4 đúng dạng (còn lại bóng / deposit) | cờ người xem — tạm |
| 3 | #2657 / #2659 / #2660 | Y143-04 (case 2) · Y143-08 (case 4) | khe giữa box | khe 0,03–2,64 sợi; luật 0,5 sợi **áp đúng** → trái 2 · phải 3 box (= Andy) | luật gộp + luật "gom lại > 1/2 ảnh" | QĐ 396 |
| 4 | #2658 | Y143-06 deposit theo xoắn | mặt cáp sạch cùng ảnh | KHÔNG tối hơn — chấm tối nhỏ ×2–3 + sần; máy sót vùng 2 | deposit ≥ 3 sợi² → không đạt | QĐ 396 — tạm |
| 5 | #2662 / #2664 | Y143-10 mài mòn lốm đốm | đoạn biên cùng ảnh | đốm sáng hông cáp +8…+17 L\*; đốm 8 máy sót (nhám nhất) | ≥ 4 đốm → không đạt (Andy xác nhận) | QĐ 396 |
| 6 | #2663 | Y143-12 / 14 / 16 | luật v0.4 | Y143-16 sai (7,4 < 7,8) → xước nối deposit cùng sợi | v0.5 tính cả deposit cùng đường → **khớp 11 / 11** (box người) · 9 / 11 (box máy) | QĐ 396 |
| 7 | #2665–#2669 | `Little cable` 73 ảnh (cáp nhỏ old_video_1) | 73 ảnh cùng video | sợi nâu Y143-18 hạng 97 % (ΔE 27) · rỗ rõ 3 ảnh (13,6–17,7 / sợi²) | cờ sợi biến màu / rỗ | cờ người xem — tạm |
| 8 | #2671–#2673 | `Big cable` 127 ảnh (cáp lớn old_video 2–4) | toàn nhóm · cùng ảnh | chấm tối biên ×2,3 · 50 % trong khe (mốc) · biên trái sáng = ánh sáng · box 1 Y143-24 = vệt mép sợi mài bóng (tương phản ×1,5–2) | ngưỡng vệt mài bóng 9 / 9 ô đúng dạng | ghi nhận — tạm |
| 9 | #2674 / #2675 | OP03-04 — vùng dày đặc + mài mòn vùng 6 / 7 máy sót | mặt cáp cùng ảnh | RF **có thấy** (điểm 0,05–0,12) nhưng bị **top-7** cắt | gom box RF điểm thấp ≥ 0,04, ≥ 3 box chồng → box vùng (lấy lại vùng 2 / 6 / 7) | QĐ 397 |
| 10 | #2676 / #2677 | `Vung day dac` 22 ảnh (inspection_05) | 73 good cùng video | **vạch sáng mảnh / sợi²** (EXP-072 trước đo vết tối nên không ra) | AUC **0,970** · ≥ 3,85 → 20 / 22 · good 4 / 73 · vùng không phân biệt 3,6–3,9 | QĐ 398 |
| 11 | #2681 | `Suoc doc` 24 ảnh (inspection_40, case 2) | good cùng video + video khác | pixel KHÔNG tách (AUC ≤ 0,72; vạch gần trùng rãnh sợi ~12°) | **luật gom lại trên box RF thô vượt 84 % good** | chưa ngưỡng pixel |
| 12 | #2682–#2685 | `Abrassion` 82 ảnh good + 4 ảnh Andy khoanh biên phải | good cùng video · đoạn biên sạch cùng ảnh | biên sáng = ánh sáng · trong cùng ảnh: vạch sáng ×1,1–2,3 + L\* p90 +6…+12 (4 / 4) | mài mòn biên nhẹ | QĐ 399 — tạm |
| 13 | #2686 | `Suoc noi gan` 34 ảnh (inspection_15 / 29) | 139 good cùng video | **chấm tối nhỏ** 6,8 ↔ 0,5 / sợi² · cặp sáng–tối · vân phá | AUC **0,996** · ≥ 2,0 → 34 / 34 · good 2 / 139 | QĐ 400 — chắc |
| 14 | #2687 | `Crush` 4 ảnh (inspection_19) | 68 good cùng video | cùng họ nổi / lõm (chấm tối 4,7) — không tách bằng số | cần thước hình dạng (lưỡi liềm) | chưa |
| 15 | #2691 / #2693 | `anomaly/Abrassion` 17 ảnh | mài mòn good cùng video (82), cùng mask | vạch tối mảnh · ô vạch sáng · vân phá · mòn lan vào giữa | AUC 0,82 · k ≥ 2,5 → 11 / 17 · good 9 / 82 | QĐ 399 — người xem |
| 16 | #2694 / #2695 | `anomaly/Srcatch` 10 ảnh | mài mòn good (82) + mài mòn anomaly (17) | **% vạch sáng ô dày nhất** (búi vạch rối) | AUC 0,95 · ≥ 16 % → 7 / 10 · good 0 / 82 | QĐ 400 — người xem |
| 17 | #2696 | `anomaly/Deposit` 240 ảnh (9 nguồn) | 280 good cùng video (4 video) | L\* p10 thấp · ô vạch sáng · vân phá (chuẩn hoá theo good cùng video) | AUC **0,920** · k ≥ 4 → 49 / 65 · good 12 / 280; deposit nhẹ (vệt dơ mờ) sót · 175 ảnh chưa có good cùng video | tạm |
| 18 | #2697 | `anomaly/Welded` 2 ảnh (inspection_49) — kim loại chảy lan, sợi chưa đứt | cáp thường cùng ảnh + 390 ô good + 108 ô deposit nặng | nứt tối mảnh ≥ 24 % · nhám ≥ 6 · coh ≤ 0,91 | 3 / 3 · good 6 / 390 · deposit 0 / 108 | tạm — **lớp chờ Andy** |
| — | #2692 | `anomaly/Abrassion 2` · `Deposit 2` | — | thư mục trống | — | chưa có ảnh |
| 19 | #2828–#2831 (phiên 71) | `anomaly/Deposit 2` 19 ảnh — **họ BĂNG KEO (Andy xác nhận)**: (1) băng đen còn quấn 5 · (2) băng quá nhiệt chảy đỏ 5 · (3) vết keo sau bóc, cáp đổi màu 9 | 111 good cùng video, cùng mask | đai ngang 1 sợi: **% pixel rất tối** · **% pixel cam đỏ** · **đai tối hơn cáp** · **bậc sáng mép ngang** (mép băng cũ) | (1) 5 / 5 · (2) 5 / 5 · (3) 9 / 9 · cả họ 19 / 19 · good 3 / 111 | tạm — `deposit_v0.yaml` v0.2 |
| 20 | #2834 (phiên 71) | `anomaly/Deposit 3` — deposit SỦI BỌT từ trong (overheat, kim loại sủi bọt): 4 ảnh, 3 _14 Gold bỏ → **1 ảnh** | 540 ô good cùng video (9 ảnh) | ô 1,5 sợi: % trắng đục · % lỗ tối nhỏ | chặt trắng ≥ 13 và lỗ ≥ 20 → 2 ô tâm bọt · good 0 / 540; lỏng → good 38 / 540 · "trắng tròn" không đạt | ứng viên — cần thêm ảnh |
| 21 | #2836 (phiên 71) | KIỂM GỌI TÊN dòng 19 + 20 trên thư mục lỗi khác (Deposit 196 · Abrasion 41 · Scratch 9 · Welded 4; bỏ _14 + vẽ mù 26, không mask 43) | — | cùng ngưỡng | **chảy đỏ 0 nhầm** · băng đen 0 ngoài deposit (8 deposit tối _29) · vết keo + sủi bọt bật rộng (Scratch 1 / 9 · 6 / 9 …) → chỉ cờ lỗi, không gọi tên | `kiem_nham_lop_keo_bot.py` |
| 22 | #2837 (phiên 71) | `anomaly/Welded` 4 ảnh (_19 2 mới · _49 2) — kim loại chảy TRÀN, sợi liền | good cùng video 70 + Deposit 196 · Abrasion 41 · Scratch 9 · Deposit 2 19 | ô 1,5 sợi: **nứt ngắn không theo sợi** + **ô nứt SÁNG** (L* ≥ 60) + **chói** (≥ 5 % L* ≥ 95) | chặt → 3 / 4 · good 0 / 70 · abrasion / scratch 0 · deposit 5 / 196; lỏng (bỏ chói) → 4 / 4 · deposit 25 / 196 | tạm — `defect_spec` WELDED.dac_tinh_linevue_v2 · lớp chờ Andy |
| — | — | `anomaly/Space strand` 1 ảnh | — | — | — | chưa làm |

## 3. Đã làm được gì (sản phẩm)
**3.1 Quyết định (nguyên văn ở `docs/records/source/`)**
| QĐ | Nội dung |
|---|---|
| 396 | Luật cấp ảnh v0.5 (TẠM) + cờ người xem (keo · sợi biến màu / rỗ) + đề xuất RPT-055 §11.4 |
| 397 | Gom box RF điểm thấp thành box vùng + bổ sung tiêu chuẩn #2674 |
| 398 | Ngưỡng vùng xước li ti dày đặc |
| 399 | Chốt ngưỡng mài mòn vào technical spec |
| 400 | Chốt ngưỡng xước vào technical spec |

**3.2 Code (chạy thật trên dữ liệu — mức RAN ON REAL DATA; chưa INDEPENDENTLY EVALUATED)**
| Script | Làm gì | Test |
|---|---|---|
| `scripts/luat_anh.py` | luật cấp ảnh: chuỗi / gom lại · gộp box 0,5 sợi · mài mòn ≥ 4 đốm · deposit ≥ 3 sợi² · cờ keo / bề mặt → đạt / không đạt / người xem | `tests/test_luat_anh.py` (9) |
| `scripts/cvat_luat_anh.py` | lô vận hành trên CVAT: box máy (gộp) + thẻ kết luận máy điền sẵn · `tao` / `cap_nhat` / `kiem` | — |
| `scripts/gom_vung.py` | box RF ngoài top-7 → box vùng | `tests/test_gom_vung.py` (3) |
| `scripts/chan_doan_keo.py` | cờ keo cao su | `tests/test_chan_doan_keo.py` (3) |
| `scripts/mau_andy.py` | danh sách ảnh mẫu Andy (đọc được kể cả khi Andy dọn thư mục) | — |
| `scripts/khao_sat_mau_andy.py` | khảo sát dùng chung 1 thư mục mẫu ↔ good cùng video (+ đặc tính deposit · `CUNG_MASK=1`) | — |
| `scripts/so_sanh_nhom_mau.py` | so 2 nhóm mẫu (anomaly ↔ good cùng dạng) | — |
| `khao_sat_mau_soi.py` · `khao_sat_cap_lon.py` · `vet_mai_bong.py` · `khao_sat_vung_day_dac.py` · `dinh_vi_vung_day_dac.py` · `khao_sat_suoc_doc*.py` · `khao_sat_abrasion_bien.py` · `do_mai_mon_bien.py` · `do_khe_box_xuoc.py` · `vung_chay.py` | khảo sát từng nhóm | — |
| sửa: `cvat_t8._client` (slug tổ chức hoa / thường) · `quan_he_code.tim` (trần 40 → 60) | | test cũ xanh |
Bộ test: **1.654 xanh** (đủ, gồm T4c). Commit `a3a0c7a` + `2609dab` (chưa push).

**3.3 CVAT (localhost)**
| Task | Lô | Trạng thái |
|---|---|---|
| 62 | Y143 12 ảnh | Andy đã chấm 11 / 12 kết luận + sửa box → `runs/STAGE1/khao_sat_xuoc/cvat_xuoc_v0.json` |
| 63 | OP02 20 ảnh | box máy gộp + 37 box vùng + kết luận máy v0.5 (không đạt 15 · đạt 4 · người xem 1) — **chờ Andy** |
| 64 | OP03 20 ảnh | box máy gộp + 37 box vùng + kết luận máy v0.5 (không đạt 16 · đạt 3 · người xem 1) — **chờ Andy** |
Lưu ý: cả 40 ảnh OP02 / OP03 nằm trong thư mục **good** của khách → kết quả Andy sẽ cho biết luật quá chặt (box thừa) hay chuẩn Andy chặt hơn khách.

## 4. Kết quả đã đưa vào đâu
| Loại | Nơi | Ghi chú |
|---|---|---|
| **Technical spec máy đọc** | [`configs/ref018_v3/defect_spec.yaml`](../../../../configs/ref018_v3/defect_spec.yaml) v0.12 — `thang_muc` các khoá `muc_anh` · `muc_anh_bo_sung` · `nguong_chot_qd399` (ABRASION) · `nguong_chot_qd400` (LONG_SCRATCH) · `dac_tinh_khao_sat_phien68` (DEPOSIT) · `dac_tinh_linevue_chay_tran` (WELDED_STRAND) · `co_nguoi_xem` | nguồn duy nhất cho code đọc ngưỡng |
| Sổ đặc tính (Excel, người đọc) | [ALN-REF-018_V3_SO_DAC_TINH.xlsx](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) | máy sinh từ YAML (`ref018_v3.py --excel`) |
| Báo cáo technical spec | [ALN-RPT-053 §5b](../ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md) v1.3 | bảng ngưỡng theo lớp + trạng thái |
| Báo cáo phân tích xước / nhóm lỗi | [ALN-RPT-055 §11–§12](../ALN-RPT-055_20261119_PHAN_TICH_CHI_TIEU_XUOC_HYDRO_LINEVUE/README.md) v2.15 | luật cấp ảnh · 6 case · §12 bảng ngưỡng (12.1 chắc · 12.2 tạm · 12.3 chưa · 12.4 anomaly · 12.5 mài mòn · 12.6 xước) |
| YAML ngưỡng chi tiết (tạm, có bằng chứng từng số) | `configs/luat_anh_xuoc_v0.yaml` · `chan_doan_keo_v0.yaml` · `be_mat_cap_v0.yaml` · `vung_day_dac_v0.yaml` · `gom_vung_v0.yaml` · `suoc_noi_gan_v0.yaml` · `deposit_v0.yaml` | sẽ gom vào `decision_spec.yaml` (ALN-377) |
| Số đo từng ảnh / ô | `runs/STAGE1/khao_sat_xuoc/` · `khao_sat_mau_soi/` · `khao_sat_cap_lon/` · `khao_sat_vung_day_dac/` · `khao_sat_suoc_doc/` · `khao_sat_abrasion_bien/` · `khao_sat_mau_andy/<nhóm>/` · `so_sanh_nhom_mau/` · `chan_doan_keo/` · `lo_OP02|OP03/` | ngoài git, trên máy Andy |
| Bảng số theo tin | [SO_DO_ANH_ANDY_DAN.md](../../Andy_Note/SO_DO_ANH_ANDY_DAN.md) mục Tin #2656 … #2697 | |
| Ảnh Andy khoanh + hình Claude + toạ độ vùng | [figs/PHIEN68_DAU_VAO_BAO_CAO/](../../Andy_Note/Main%20reports/figs/PHIEN68_DAU_VAO_BAO_CAO/) | 14 ảnh Andy · 27 hình · `vung_andy_khoanh.json` |
| Lời Andy nguyên văn | `docs/records/source/20261120_andy_aln_*.md` (21 tệp) | |
| Sổ cái | [SO_CAI_AUTOLINE.md](../../Andy_Note/Main%20reports/SO_CAI_AUTOLINE.md) SC-20261120-09 … -38 | ~30 mục còn thiếu hình (ALN-385) |
| Phiên / ngày | [ALN-SES-20261120-68](../../sessions/2026-11/ALN-SES-20261120-68.md) · [ALN-DAY-20261120](../../daily/2026-11/ALN-DAY-20261120.md) | |

## 5. Đặc tính kỹ thuật sẽ APPLY vào code — từng chỉ tiêu dùng technical spec nào
Quy tắc dùng (decision_spec hiện hành): chỉ tiêu mới đo (**MEASURED / TẠM**) → chỉ được **gắn cờ / điền sẵn cho người**; chỉ khi **kiểm độc lập đạt** (ALN-375) mới được **tự kết luận**.

| Chỉ tiêu (đặc tính) | Cách tính (hàm) | Khoá technical spec (defect_spec v0.12) | Ngưỡng | Dùng vào bước | Vai trò khi apply |
|---|---|---|---|---|---|
| Khe giữa 2 box xước | `luat_anh.gop_box` | LONG_SCRATCH `nguong_chot_qd400.gop_box` | ≤ 0,5 sợi → gộp | sinh nhãn (vẽ box) | **áp dụng được ngay** |
| Tổng phủ chuỗi gom lại | `luat_anh.chuoi` + `phu_soi` | `nguong_chot_qd400.gom_lai_khong_dat` · `muc_anh` | ≥ 7,8 sợi → không đạt | kết luận ảnh | chỉ trên **box đã lọc / người sửa** — box RF thô thì chưa (ALN-376) |
| Xước rời dài | box | `nguong_chot_qd400.roi_chap_nhan` | < 3 sợi → chấp nhận | kết luận ảnh | áp dụng |
| Vạch sáng mảnh / sợi² (cả ảnh · ô) | `khao_sat_vung_day_dac.dac_trung` | `nguong_chot_qd400.vung_day_dac` | ≥ 3,85 · ô ≥ 7,5 | gắn box vùng `day_dac` | ghi nhận (AUC 0,970) |
| Chấm tối nhỏ / sợi² | `khao_sat_mau_andy.tam_cham` | `nguong_chot_qd400.noi_lom_lam_cham` | ≥ 2,0 | cờ nổi / lõm (+ crush nhỏ) | ghi nhận / cờ (AUC 0,996) |
| % vạch sáng ô dày nhất (+ coh) | `dac_trung` `o_pxs` | `nguong_chot_qd400.nang_nghi_khong_dat` | ≥ 16 % (coh < 0,93) | nghi xước nặng | người xem |
| Số đốm mài mòn | `luat_anh.ket_luan` | ABRASION `nguong_chot_qd399.lom_dom_khong_dat` | ≥ 4 → không đạt | kết luận ảnh | áp dụng (Andy xác nhận) |
| L\* p90 + vạch sáng biên so đoạn sạch cùng ảnh | `do_mai_mon_bien.do_vung` | `nguong_chot_qd399.nhan_dien_bien` | +5 L\* · ×1,1 | nhận mài mòn biên (nhẹ) | ghi nhận |
| Vệt mép sợi bóng (tương phản · liền · rộng) | `vet_mai_bong.vach` | `nguong_chot_qd399.vet_mep_soi_bong` | ≥ 30 · ≥ 0,6 · ≤ 8 px | ghi nhận nhẹ | ghi nhận |
| Coh vân (mài mòn vùng) | `dac_trung` `coh` | `nguong_chot_qd399.vung_nhe` | ≥ 0,94 → nhẹ | mức | áp dụng (thang cũ) |
| Điểm k mài mòn nặng | z(vạch tối) + z(ô vạch sáng) − z(coh) | `nguong_chot_qd399.nang_nghi_khong_dat` (+ hằng chuẩn hoá) | k ≥ 2,5 | nghi không đạt | người xem |
| Loại trừ biên sáng | so cùng ảnh / video | `nguong_chot_qd399.loai_tru_anh_sang` | — | lọc báo nhầm | áp dụng |
| Diện tích deposit | box | DEPOSIT `muc_anh` | ≥ 3 sợi² → không đạt | kết luận ảnh | tạm (1 ảnh) |
| Điểm k deposit (L p10 · ô vạch sáng · coh, chuẩn hoá theo good cùng video) | `khao_sat_mau_andy` | DEPOSIT `dac_tinh_khao_sat_phien68` | k ≥ 4 | nhận / điền lớp deposit | người xem — cần khung good cùng video làm nền |
| Ranh tối ngang (keo) | `chan_doan_keo.chan_doan` | DEPOSIT `muc_anh_bo_sung` (keo) · `co_nguoi_xem` | ΔL ≥ 10 · Δsắc ≤ 3 · ranh ≤ 60 px | cờ keo | người xem |
| Nứt % · nhám · coh (ô 160 × 460) | `vung_chay.cua_so` | WELDED_STRAND `dac_tinh_linevue_chay_tran` | ≥ 24 % · ≥ 6 · ≤ 0,91 | cờ kim loại chảy | người xem — **lớp chờ Andy** |
| Sợi nâu · rỗ (cáp nhỏ) | `khao_sat_mau_soi.do` | `co_nguoi_xem` (→ `be_mat_cap_v0.yaml`) | ≥ 0,10 hàng · ≥ 9 / sợi² | cờ bề mặt cũ | người xem |
| Box RF điểm thấp → vùng | `gom_vung.gom` | (`gom_vung_v0.yaml`, QĐ 397) | điểm ≥ 0,04 · ≥ 3 box | đề xuất box vùng | box UNCERTAIN cho người gán lớp |

**Đường code đích (chưa làm):** một bộ chẩn đoán đọc `decision_spec.yaml` (ALN-377) thay cho 7 YAML lẻ, gắn vào bước Stage 1 sau nháp RF: nháp RF → gom vùng → đo đặc tính → cờ / kết luận đề xuất → CVAT cho người xác nhận.

## 6. Thử nghiệm / việc tiếp (thứ tự đề xuất)
| # | Việc | Mã | Ai | Điều kiện / đích |
|---|---|---|---|---|
| 1 | **Kiểm độc lập** toàn bộ ngưỡng: Andy xác nhận 40 ảnh OP02 / OP03 → `cvat_luat_anh.py kiem` | ALN-375 | Andy → Claude | đo khớp luật ↔ Andy trên ảnh chưa thấy; đếm box vùng đúng / thừa |
| 2 | **Lọc box trước khi gom** (box RF thô làm luật kết lỗi 84 % good) | ALN-376 | Claude | dùng box người sửa ALN-375 tìm đặc trưng tách box RF đúng / sai |
| 3 | Gom ngưỡng vào `decision_spec.yaml` + 1 bộ chẩn đoán đọc nó + test hồi quy theo mẫu Andy | ALN-377 | Andy duyệt cấu trúc → Claude | 7 YAML lẻ chỉ còn trỏ |
| 4 | Notebook IPO × 5M gom 11 nhóm lỗi (đầu vào · đo · AUC · ngưỡng · hình mẫu) | ALN-384 | Claude (phiên sau) | thay phần hình theo nhóm; đầu vào ở `figs/PHIEN68_DAU_VAO_BAO_CAO/` |
| 5 | Deposit nhẹ (vệt dơ tối mờ) + deposit theo xoắn — đặc tính mảng mờ cục bộ | ALN-380 | Claude | bắt lại deposit sót, không tăng báo thừa |
| 6 | Dò dải cáp nền xám / bê tông | ALN-382 | Claude | dò đúng ≥ 95 % |
| 7 | Thước hình dạng (crush lưỡi liềm ↔ nổi / lõm) · đo "mất rãnh sợi" cho vùng chảy | ALN-383 | Claude — cần thêm mẫu | |
| 8 | Thêm mẫu: keo 5–10 · mài mòn biên có đoạn sạch · crush · xem 6 ảnh good bị gắn cờ | ALN-379 | Andy | đủ mẫu đặt ngưỡng chắc |
| 9 | 175 ảnh deposit chưa có good cùng video (_09 _14 _20 _22 old_defect) — cần khung good làm nền | — | Claude + Andy | |
| 10 | Space strand (1 ảnh) · `Abrassion 2` / `Deposit 2` (trống) | — | khi Andy giao | |
| 11 | Hình cho ~30 mục sổ cái + 6 vi phạm CONS-078 | ALN-385 | Claude | check_docs 0 vi phạm sổ cái mới |

## 7. Quyết định chờ Andy
1. **Lớp kim loại chảy tràn** (sợi chưa đứt): giữ **deposit nặng** theo QĐ 220 / 258 d, hay tách lớp **welded** riêng cho LineVue?
2. **ALN-374** Y143-24: sửa CVAT thành **đạt** + box ABRASION; luật "vệt mài bóng liền không cộng vào gom lại".
3. **ALN-377** đổi cấu trúc technical spec sang `decision_spec`.
4. **ALN-378** đăng ký thư mục mẫu Andy (data_table thừa 456 bản sao) · 7 ảnh `anomaly/Abrassion` mới.
5. **ALN-381** vùng dày đặc: ô 7,5 tự gắn + vùng chồng → người xem.
6. Push (42 commit chưa push).

## 8. Rủi ro / giới hạn
- **Không độc lập:** mọi ngưỡng rút từ chính mẫu Andy; nhiều nhóm chỉ 1–2 video, khung liên tiếp.
- **Box RF thô** làm luật cấp ảnh quá chặt → chưa cho máy tự kết luận "không đạt" trước ALN-376.
- **Ánh sáng theo video** chi phối số đo tuyệt đối → mọi ngưỡng tuyệt đối (L\*) phải chuẩn hoá theo good cùng video hoặc so trong cùng ảnh.
- **Mask:** ảnh không có mask SAM dùng dải trung vị video / dò theo màu — dễ sai ở nền xám; đã dùng `CUNG_MASK` để không lệch nhóm.
- **Hồ sơ:** check_docs còn 110 vi phạm mới (sổ cái thiếu hình) — cảnh báo, không chặn (QĐ 275).

## Lịch sử
| Version | Ngày | Nội dung |
|---|---|---|
| v1.0 | 2026-11-20 | Andy Tin #2707: báo cáo bàn giao phiên 68 — đã thử gì · làm được gì · kết quả ở đâu · đặc tính apply vào code ↔ khoá technical spec · thử tiếp · quyết định chờ Andy |
