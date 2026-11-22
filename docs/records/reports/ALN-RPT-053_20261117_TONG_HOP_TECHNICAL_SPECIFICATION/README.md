# ALN-RPT-053 — TECHNICAL SPECIFICATION (Đặc tả kỹ thuật) của AutoLine: tổng hợp một chỗ — là gì · nằm ở đâu · cái nào đang dùng / cũ · đã thử gì · kết quả · việc tiếp
ID: ALN-RPT-053 | Version: v1.6 | Status: DONE — BÁO CÁO SỐNG (cập nhật mỗi khi đặc tả / ngưỡng / thử nghiệm đặc tả thay đổi) | Date: 2026-11-17
Truy vết: SRS-CS-009 (chuẩn = cây lớp + đặc tả có đo, QĐ 324) · QĐ 292 / 336 / 372 / 374 · TASK v0.2 T52
Yêu cầu: Andy Tin #2261 / #2262 — *"technical specification đang để rải rác khắp nơi … khi code dùng thì không biết đâu cũ mới, owner cũng không thể kiểm tra … tổng hợp toàn bộ những gì liên quan đặc tính kỹ thuật đến thử nghiệm này, viết báo cáo cho phiên sau tiếp cận dễ, và cập nhật thường xuyên"* · *"phiên này không code, chỉ tổng hợp"*
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` · đặc tả = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) ← `configs/ref018_v3/*.yaml`
**Kết quả cũ đã tra:** `tra_cuu.py` (Technical Specification · Decision Policy · Feature Card · DT09 · vẽ box) · Sổ V3 (`configs/ref018_v3/*.yaml` đầu tệp) · `configs/tieu_chuan_ky_thuat.yaml` · `configs/chuan_v02_khoa.yaml` · grep code đọc từng nguồn (src · scripts · experiments EXP ≥ 130) · RPT-049 §6–§8 · RPT-050 · RPT-051 · RPT-052 · EXP-113 / 134 / 137 / 138 / 139 / 140 / 141 · QĐ 292 / 313 / 319 / 324 / 334 / 336 / 351 / 372 / 374 / 376 · phiên 60 Tin #2229–#2255.

> **ĐỌC NHANH (cho phiên sau):**
> ★★ **[CHỐT phiên 71, Tin #2850] TỔNG KẾT THỬ NGHIỆM TECHNICAL SPEC + bàn giao bước mới = [ALN-RPT-058](../ALN-RPT-058_20261121_TONG_KET_THU_NGHIEM_TECHNICAL_SPEC/README.md)** — đọc §0 CHỐT trước.
> ★ **[v1.6, phiên 71, Tin #2847] BẢNG NHẬN DẠNG TÊN (§5e)** — mỗi tên (lớp lớn · dạng con deposit · WELDED · BENT) + dấu hiệu máy nhận ra + ngưỡng + mẫu đang có + có thêm mẫu thì làm gì · QĐ 407 chảy tràn = WELDED · QĐ 408 WELDED vào lớp v1 (gọi tên luật + người, chưa train) · QĐ 409 định nghĩa BENT.
> ★ **[v1.5, QĐ 406 — phiên 71, 21/11] KẾT LUẬN VAI CỦA TECHNICAL SPEC (§5d):** spec **có hiệu quả**; dùng tốt nhất để **GỌI TÊN box** (17 chỉ tiêu đo trong box → bộ phân loại học từ nhãn Andy, EXP-138 0,699 > GPT ≈ +0,2) · **gợi ý box = phụ, ít** (4 cờ chỉ gắn cờ / thứ tự xem, sau GPT + RF, trước SAM 3 — **không lọc, không xếp hạng thay box, không gán lớp**) · **A2 = cờ chính cho xước**.
> 0. **[v1.1, Andy Tin #2283] BẢNG TỔNG = Sổ V3 sheet `DT00b_BAN_DO`** (máy sinh `scripts/ban_do_dac_ta.py`): A mọi nguồn + trạng thái + code đang đọc · B ngưỡng YAML ↔ số viết cứng trong code (tệp:dòng, KHỚP / LỆCH / ẨN / CŨ) · C 70 feature_id. `python scripts/ban_do_dac_ta.py --check` in mọi chỗ lệch. Bảng §3 dưới = bản chụp 17/11; số luôn mới ở DT00b.
> 1. **Bảng review chính thức duy nhất = Sổ đặc tính V3 (Excel), mở sheet `DT00_MUC_LUC` trước.** Sổ do máy sinh từ YAML `configs/ref018_v3/` + `configs/chuan_v02_khoa.yaml` — sửa YAML, không sửa Excel.
> 2. **Báo cáo này = cửa vào**: giải thích Sổ, chỉ ra **cái gì cũ / mới**, **code nào đang đọc nguồn nào**, **thử nghiệm nào ra số nào**.
> 3. **Sổ CHƯA phải bảng cuối cùng đầy đủ** — 4 chỗ lệch ở §4 (ngưỡng viết cứng trong code thử nghiệm · bảng V2 cũ vẫn được 1 cờ đọc · Phần D mới là khung · kết quả thử nghiệm chỉ có ở RPT). Sửa các chỗ đó cần code → **để phiên có code** (§7).
> 5. **[v1.3, phiên 68 — 20/11] Ngưỡng theo nhóm lỗi đã ghi vào `defect_spec.yaml` v0.12 (máy đọc) — xem §5b.** QĐ 396 (luật cấp ảnh) · 397 (gom box vùng) · 398 (vùng dày đặc) · 399 (mài mòn) · 400 (xước). Mọi ngưỡng TẠM tới kiểm độc lập ALN-375.
> 4. **Phạm vi hiện hành: chỉ LineVue** (QĐ 374) · lớp v1 = LONG_SCRATCH · ABRASION · DEPOSIT + OTHER (QĐ 376) · Hydro = tham chiếu, giai đoạn 2.

---

<!-- BAN_DO_LINK_BAT_DAU (máy sinh scripts/ban_do_dac_ta.py — không sửa tay) -->

## 0b. MỌI LINK — máy sinh, luôn mới (Andy Tin #2284)
**Sổ đặc tính V3 (Excel, bảng review duy nhất):** [ALN-REF-018_V3_SO_DAC_TINH.xlsx](../../../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) — **sheet `DT00b_BAN_DO` = BẢNG TỔNG** (nguồn · ngưỡng YAML ↔ code · 70 đặc tính). Sinh lại: `python scripts/ref018_v3.py --excel` · kiểm lệch: `python scripts/ban_do_dac_ta.py --check` · máy sinh: [ban_do_dac_ta.py](../../../../scripts/ban_do_dac_ta.py) · test: [test_ban_do_dac_ta.py](../../../../tests/test_ban_do_dac_ta.py)

**Sheet Excel ↔ tệp nguồn (Andy Tin #2286 — Excel chỉ là bản xem; muốn sửa thì sửa tệp nguồn rồi sinh lại):**

| Sheet | Nội dung | Tệp nguồn |
|---|---|---|
| `DT00_MUC_LUC` | mục lục mã sheet → ô lưu đồ → cách dùng | [ma_sheet.yaml](../../../../configs/ref018_v3/ma_sheet.yaml) |
| `DT00b_BAN_DO` | BẢNG TỔNG (Andy Tin #2283): A mọi nguồn đặc tả + trạng thái + code đang đọc · B ngưỡng YAM | [ban_do_dac_ta.py](../../../../scripts/ban_do_dac_ta.py) (quét YAML + code) |
| `DT01_HO_SO_CAP` | hồ sơ cáp / nền: bề rộng sợi · rộng cáp · L* / C* / nhám / coh nền | [bang_view.yaml](../../../../configs/ref018_v3/bang_view.yaml) (view V1) |
| `DT02_CHUAN_ANH` | chuẩn ảnh · cắt dải cáp · đơn vị sợi | [feature_dictionary.yaml](../../../../configs/ref018_v3/feature_dictionary.yaml) (chuan_anh) |
| `DT03_CLASS_CARD` | CLASS CARD (thẻ lớp, chung mọi box): định nghĩa · dấu hiệu · âm · thang mức — khác FEATURE | [spec_pack.json](../../../../docs/records/references/ALN-REF-018/spec_pack.json) (lop ← defect_spec.yaml) |
| `DT03b_CANONICAL_CLASSES` | CANONICAL CLASSES: cây lớp AutoLine L0–L3 (30 node, v1.1.0) — danh sách lớp chuẩn | [canonical_classes_v0.1.yaml](../../../../configs/taxonomy/canonical_classes_v0.1.yaml) |
| `DT04_ANH_XA_NHAN_NGUON` | SOURCE_CLASS_MAPPING: nhãn Hydro · LineVue (nhóm / thư mục Andy) · tên GPT → node (autolin | [source_class_mapping_v0.1.yaml](../../../../configs/taxonomy/source_class_mapping_v0.1.yaml) |
| `DT05_MA_TRAN_CHUAN` | cùng 17 chỉ tiêu × mọi lớp (AUC vết ↔ nền, z) | [ma_tran_chuan.yaml](../../../../configs/ref018_v3/ma_tran_chuan.yaml) |
| `DT06_CONG_THUC` | họ công thức đo (z6_nen_box · z_mad_video …) | [feature_dictionary.yaml](../../../../configs/ref018_v3/feature_dictionary.yaml) (ho_cong_thuc) |
| `DT06b_E_FEATURE_ID` | PHẦN E Feature Dictionary — feature_id ↔ khái niệm F001–F028 | [feature_dictionary.yaml](../../../../configs/ref018_v3/feature_dictionary.yaml) (tu_dien) |
| `DT07_SPEC_PACK` | đặc tính + ngưỡng tầng 1–4 dùng cho model (spec_pack.json) | [spec_pack.json](../../../../docs/records/references/ALN-REF-018/spec_pack.json) (← machine_spec + defect_spec) |
| `DT08_CAP_LOP_KHO` | phân biệt 2 lớp ở ngưỡng khó | [bang_view.yaml](../../../../configs/ref018_v3/bang_view.yaml) (view V3) |
| `DT09_D_DECISION_SPEC` | PHẦN D Decision Specification — đặc tính được dùng vào việc gì (gắn cờ / xếp hạng / gợi lớ | [decision_spec.yaml](../../../../configs/ref018_v3/decision_spec.yaml) (dong) |
| `DT09b_D_KHUNG_QUYEN` | hành động × trạng thái tối thiểu | [decision_spec.yaml](../../../../configs/ref018_v3/decision_spec.yaml) (khung) |
| `DT10_QUY_DINH_BOX` | quy ước đếm / vẽ box theo sợi | [bang_view.yaml](../../../../configs/ref018_v3/bang_view.yaml) (view V5) |
| `DT11_VUNG_LI_TI` | vùng li ti dày đặc · lỗi chồng / gần nhau | [bang_view.yaml](../../../../configs/ref018_v3/bang_view.yaml) (view V4) |
| `DT12_OTHER_AM_CO` | OTHER · định nghĩa âm · cờ (bóng · loá · bụi · mốc · khe) | [bang_view.yaml](../../../../configs/ref018_v3/bang_view.yaml) (view V6) |
| `DT13_DAC_TINH_LOP` | đặc tính từng lớp — người xác nhận xem | [bang_view.yaml](../../../../configs/ref018_v3/bang_view.yaml) (view V2) |
| `DT14_FEATURE_CARD` | FEATURE CARD: số đo từng box + khớp chữ ký lớp (mẫu; đủ ở experiments/ALN-EXP-134_…/featur | [feature_card_v2_lovo.json](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/feature_card_v2_lovo.json) |
| `DT15_NGUONG_LA_LOI_LV` | NGƯỠNG 'LÀ LỖI' LINEVUE ĐANG DÙNG (QĐ 372, Andy chốt 17/11): cạnh ≥ 88 · lớp v0.5 + chặn a | [chuan_v02_khoa.yaml](../../../../configs/chuan_v02_khoa.yaml) + configs/ref018_v3/nguong_la_loi_bang_chung.yaml |
| `DT20_C_MACHINE_SPEC` | PHẦN C Machine Specification — 70 đặc tính theo feature_id · bằng chứng HY / LV · trạng th | [machine_spec.yaml](../../../../configs/ref018_v3/machine_spec.yaml) (features) |
| `DT21_A_DEFECT_SPEC` | PHẦN A Defect Specification — định nghĩa lớp đầy đủ (nguồn DT03 · DT13) | [defect_spec.yaml](../../../../configs/ref018_v3/defect_spec.yaml) (lop) |
| `DT22_CT_THANG_MUC` | chi tiết: thang mức 9 lớp (từ V2) | [defect_spec.yaml](../../../../configs/ref018_v3/defect_spec.yaml) (thang_muc) |
| `DT23_CT_KHONG_LOI` | chi tiết: không lỗi & sát ngưỡng (từ V2) | [defect_spec.yaml](../../../../configs/ref018_v3/defect_spec.yaml) (khong_loi_sat_nguong) |
| `DT24_CT_TEN_GPT_V2` | chi tiết: T2-N1…N3 nguyên văn V2 | [defect_spec.yaml](../../../../configs/ref018_v3/defect_spec.yaml) (quy_doi_ten_gpt.dong_v2) |
| `DT25_B_ANNOTATION_SPEC` | PHẦN B Annotation Specification — khung quy chuẩn vẽ theo lớp (nguồn DT10) | [annotation_spec.yaml](../../../../configs/ref018_v3/annotation_spec.yaml) (lop) |
| `DT26_CT_QUY_UOC_BOX` | chi tiết: quy ước box V2 + REF-016 | [annotation_spec.yaml](../../../../configs/ref018_v3/annotation_spec.yaml) (quy_uoc_box + quy_uoc_ve_ref016) |
| `DT27_CT_KET_QUA_EXP` | chi tiết: kết quả EXP đo đặc tính (kể cả KHÔNG ĐẠT) | [machine_spec.yaml](../../../../configs/ref018_v3/machine_spec.yaml) (ket_qua_exp) |

**A. Nguồn đặc tả → code đang đọc**

| Tệp | Trạng thái | Sheet | Code đọc |
|---|---|---|---|
| [defect_spec.yaml](../../../../configs/ref018_v3/defect_spec.yaml) | HIỆN HÀNH | DT21 · DT03 · DT13 | [ref018_v3.py](../../../../src/autoline/ref018_v3.py) · [spec_pack.py](../../../../src/autoline/spec_pack.py) · [ap_spec_xuoc.py](../../../../scripts/ap_spec_xuoc.py) · [bang_view.py](../../../../scripts/bang_view.py) · [chuyen_v2_v3.py](../../../../scripts/chuyen_v2_v3.py) · [co_spec_theo_box.py](../../../../scripts/co_spec_theo_box.py) · [cvat_spec_xuoc.py](../../../../scripts/cvat_spec_xuoc.py) · [goi_ten_tang2.py](../../../../scripts/goi_ten_tang2.py) · [goi_ten_them_co.py](../../../../scripts/goi_ten_them_co.py) · [hinh_gpt_rf_spec_10_mau.py](../../../../scripts/hinh_gpt_rf_spec_10_mau.py) · [hinh_mai_mon_10_mau.py](../../../../scripts/hinh_mai_mon_10_mau.py) · [hinh_spec_xuoc_10_mau.py](../../../../scripts/hinh_spec_xuoc_10_mau.py) · [hinh_xuoc_10_mau_andy.py](../../../../scripts/hinh_xuoc_10_mau_andy.py) · [kiem_ke.py](../../../../scripts/kiem_ke.py) · [kiem_k_mai_mon_theo_video.py](../../../../scripts/kiem_k_mai_mon_theo_video.py) · [kiem_nham_lop_keo_bot.py](../../../../scripts/kiem_nham_lop_keo_bot.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [stage1_trang.py](../../../../scripts/stage1_trang.py) · [trang_duyet_spec.py](../../../../scripts/trang_duyet_spec.py) · [chay.py](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/chay.py) · [trang_verify_1h.py](../../../../experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/trang_verify_1h.py) · [chay_x141.py](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/chay_x141.py) · [dung_trang_y.py](../../../../experiments/ALN-EXP-143_20261118_KIEM_CHUNG_TOAN_CHUOI_STAGE0/dung_trang_y.py) |
| [annotation_spec.yaml](../../../../configs/ref018_v3/annotation_spec.yaml) | HIỆN HÀNH (mục spec_v0_2_qd369 = THAY bởi QĐ 372) | DT25 · DT10 · DT11 | [ref018_v3.py](../../../../src/autoline/ref018_v3.py) · [bang_view.py](../../../../scripts/bang_view.py) · [chuyen_v2_v3.py](../../../../scripts/chuyen_v2_v3.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [trang_duyet_spec.py](../../../../scripts/trang_duyet_spec.py) |
| [machine_spec.yaml](../../../../configs/ref018_v3/machine_spec.yaml) | HIỆN HÀNH | DT20 | [ap_chuan.py](../../../../src/autoline/ap_chuan.py) · [ref018_v3.py](../../../../src/autoline/ref018_v3.py) · [spec_pack.py](../../../../src/autoline/spec_pack.py) · [do_lai_z_abrasion.py](../../../../scripts/do_lai_z_abrasion.py) · [feature_card.py](../../../../scripts/feature_card.py) · [hinh_mai_mon_10_mau.py](../../../../scripts/hinh_mai_mon_10_mau.py) · [kiem_ke.py](../../../../scripts/kiem_ke.py) · [nhap_so_cu_vao_so.py](../../../../scripts/nhap_so_cu_vao_so.py) · [ref018_tu_dien.py](../../../../scripts/ref018_tu_dien.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [chay_x141.py](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/chay_x141.py) |
| [decision_spec.yaml](../../../../configs/ref018_v3/decision_spec.yaml) | HIỆN HÀNH — KHUNG (chưa có số) | DT09 · DT09b | [ap_chuan.py](../../../../src/autoline/ap_chuan.py) · [ref018_v3.py](../../../../src/autoline/ref018_v3.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [chay_x141.py](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/chay_x141.py) |
| [feature_dictionary.yaml](../../../../configs/ref018_v3/feature_dictionary.yaml) | HIỆN HÀNH | DT06 · DT06b | [chuyen_v2_v3.py](../../../../scripts/chuyen_v2_v3.py) · [feature_card.py](../../../../scripts/feature_card.py) · [ref018_tu_dien.py](../../../../scripts/ref018_tu_dien.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) |
| [ma_tran_chuan.yaml](../../../../configs/ref018_v3/ma_tran_chuan.yaml) | HIỆN HÀNH | DT05 | [bang_chung_nguong_lv.py](../../../../scripts/bang_chung_nguong_lv.py) · [bang_view.py](../../../../scripts/bang_view.py) · [feature_card.py](../../../../scripts/feature_card.py) · [ma_tran_chuan.py](../../../../scripts/ma_tran_chuan.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [pipeline_2_nguon.py](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/pipeline_2_nguon.py) |
| [nguong_la_loi_bang_chung.yaml](../../../../configs/ref018_v3/nguong_la_loi_bang_chung.yaml) | HIỆN HÀNH (máy sinh) | DT15 (phần dưới) | [bang_chung_nguong_lv.py](../../../../scripts/bang_chung_nguong_lv.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) |
| [ma_sheet.yaml](../../../../configs/ref018_v3/ma_sheet.yaml) | HIỆN HÀNH | DT00 | [cay_lop_sheet.py](../../../../scripts/cay_lop_sheet.py) · [gan_ma_sheet_luu_do.py](../../../../scripts/gan_ma_sheet_luu_do.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [ve_luu_do_tu_dong.py](../../../../scripts/ve_luu_do_tu_dong.py) |
| [chuan_v02_khoa.yaml](../../../../configs/chuan_v02_khoa.yaml) | HIỆN HÀNH — KHOÁ TẠM | DT15 | [ap_chuan.py](../../../../src/autoline/ap_chuan.py) · [bang_chung_nguong_lv.py](../../../../scripts/bang_chung_nguong_lv.py) · [check_docs.py](../../../../scripts/check_docs.py) · [do_khe_box_xuoc.py](../../../../scripts/do_khe_box_xuoc.py) · [khao_sat_cap_lon.py](../../../../scripts/khao_sat_cap_lon.py) · [kiem_ke.py](../../../../scripts/kiem_ke.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [so_tu_dong.py](../../../../scripts/so_tu_dong.py) · [stage1_xu_ly_lo.py](../../../../scripts/stage1_xu_ly_lo.py) · [chay_x141.py](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/chay_x141.py) |
| [stage1_nhap.yaml](../../../../configs/stage1_nhap.yaml) | HIỆN HÀNH | DT01 (loai_cap) | [ap_spec_xuoc.py](../../../../scripts/ap_spec_xuoc.py) · [ban_do_tai_lieu.py](../../../../scripts/ban_do_tai_lieu.py) · [cvat_197.py](../../../../scripts/cvat_197.py) · [khao_sat_xuoc.py](../../../../scripts/khao_sat_xuoc.py) · [nghiem_thu_09.py](../../../../scripts/nghiem_thu_09.py) · [quan_he_code.py](../../../../scripts/quan_he_code.py) · [stage1_lo.py](../../../../scripts/stage1_lo.py) · [stage1_trang.py](../../../../scripts/stage1_trang.py) · [stage2_train.py](../../../../scripts/stage2_train.py) · [chay_x141.py](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/chay_x141.py) · [cohort.py](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/cohort.py) · [tuong_duong.py](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/tuong_duong.py) |
| [canonical_classes_v0.1.yaml](../../../../configs/taxonomy/canonical_classes_v0.1.yaml) | HIỆN HÀNH | DT03b | [canonical_taxonomy.py](../../../../src/autoline/canonical_taxonomy.py) · [ban_do_tai_lieu.py](../../../../scripts/ban_do_tai_lieu.py) · [quan_he_code.py](../../../../scripts/quan_he_code.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [sinh_prompt_goi_ten.py](../../../../scripts/sinh_prompt_goi_ten.py) |
| [source_class_mapping_v0.1.yaml](../../../../configs/taxonomy/source_class_mapping_v0.1.yaml) | HIỆN HÀNH | DT04 | [canonical_taxonomy.py](../../../../src/autoline/canonical_taxonomy.py) · [ten_lop.py](../../../../src/autoline/ten_lop.py) · [ban_do_tai_lieu.py](../../../../scripts/ban_do_tai_lieu.py) · [kiem_ke.py](../../../../scripts/kiem_ke.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) |
| [spec_pack.json](../../../../docs/records/references/ALN-REF-018/spec_pack.json) | HIỆN HÀNH (máy sinh) | DT07 | [spec_pack.py](../../../../src/autoline/spec_pack.py) · [bang_view.py](../../../../scripts/bang_view.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [sinh_prompt_goi_ten.py](../../../../scripts/sinh_prompt_goi_ten.py) · [so_tu_dong.py](../../../../scripts/so_tu_dong.py) |
| [tieu_chuan_ky_thuat.yaml](../../../../configs/tieu_chuan_ky_thuat.yaml) | ĐÓNG BĂNG — lịch sử (V2), không thêm ngưỡng | — (không trong Sổ V3) | [bang_chinh.py](../../../../scripts/bang_chinh.py) · [chuyen_v2_v3.py](../../../../scripts/chuyen_v2_v3.py) · [gom_khao_sat_8_lop.py](../../../../scripts/gom_khao_sat_8_lop.py) · [ref018_tu_dien.py](../../../../scripts/ref018_tu_dien.py) · [ref018_v3.py](../../../../scripts/ref018_v3.py) · [thong_ke_chi_tieu.py](../../../../scripts/thong_ke_chi_tieu.py) · [tieu_chuan.py](../../../../scripts/tieu_chuan.py) · [tieu_chuan_v2.py](../../../../scripts/tieu_chuan_v2.py) |

**B. Ngưỡng / tham số đang chạy — YAML ↔ số viết cứng trong code**

| Ý nghĩa | YAML | Code | Chỗ | Kết quả |
|---|---|---|---|---|
| là lỗi: cạnh − vành ≥ ngưỡng | 88 | 88 | [vung_abrasion.py:80](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L80) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| ABRASION vùng: mật độ sáng tối thiểu | 0.13 | 0.13 | [vung_abrasion.py:20](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L20) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| ABRASION vùng: diện tích ≥ (sợi²) | 2.0 | 2.0 | [vung_abrasion.py:20](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L20) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| ABRASION vùng: cửa sổ n × n sợi | 3 | 3 | [vung_abrasion.py:31](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L31) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| bỏ vùng sáng chung > +x L* | 5 | 5 | [vung_abrasion.py:50](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L50) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| bỏ vùng sát mép ≤ x sợi | 0.15 | 0.15 | [vung_abrasion.py:50](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L50) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| pixel sáng: L* > trung vị + k·MAD (YAML ghi chữ '2 MAD') | L* > trung vị cột cáp + 2 MAD | 2.0 | [vung_abrasion.py:29](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L29) | KHỚP (YAML ghi chữ) · code viết cứng, KHÔNG đọc YAML (L1) |
| chặn ABRASION: ΔL* ≤ x → DEPOSIT (YAML ghi chữ) | ΔL* tb ≤ −8 → DEPOSIT | -8 | [vung_abrasion.py:69](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L69) | KHỚP (YAML ghi chữ) · code viết cứng, KHÔNG đọc YAML (L1) |
| chặn ABRASION: phải sáng — tỉ lệ sáng ≥ x (YAML ghi chữ) | tỉ lệ pixel sáng − nền ≥ 0,1 hoặc ΔL* tb ≥ +3, và diện tích ≥ 0,1 sợi² | 0.1 | [vung_abrasion.py:68](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L68) | KHỚP (YAML ghi chữ) · code viết cứng, KHÔNG đọc YAML (L1) |
| px / sợi CỐ ĐỊNH (cáp A) cho mọi ảnh — YAML đúng Sổ = soi_px_theo_cap (B0a, QĐ 378) | 69.3 | 69.3 | [vung_abrasion.py:19](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L19) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| coh_max = ngưỡng coh phá vân (1,0 = KHÔNG lọc theo vân) | 1.0 | 1.0 | [vung_abrasion.py:20](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L20) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| co mask dải cáp (px) trước khi tìm vùng | 15 | 15 | [vung_abrasion.py:76](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py#L76) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| là lỗi (bản Hydro, giai đoạn 2) | 88 | 88 | [hydro_kien_truc_moi.py:26](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/hydro_kien_truc_moi.py#L26) | KHỚP · code viết cứng, KHÔNG đọc YAML (L1) |
| CŨ v0.4 (lô 2): cờ 'nghi nặng' bề rộng ≥ x sợi — không còn trong YAML | — | 0.35 | [dung_goi_v2.py:28](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/dung_goi_v2.py#L28) | CŨ |
| CŨ v0.4 (lô 2): tổng diện tích ≥ x sợi² — không còn trong YAML | — | 3.6 | [dung_goi_v2.py:29](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/dung_goi_v2.py#L29) | CŨ |
| CŨ QĐ 369 (trang G7 _14) — đã THAY bởi QĐ 372 | — | 0.33 | [dung_goi_gold14.py:26](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/dung_goi_gold14.py#L26) | CŨ |
| cờ EXP-081 'không thấy vết' / 'mốc bụi' (Stage 0 lô 1: sai 19 / 22) đọc ngưỡng từ configs/tieu_chuan_ky_thuat.yaml (V2) | (V2) | — | [danh_co_v1.py](../../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/danh_co_v1.py) | ĐỌC BẢNG ĐÓNG BĂNG (L2) |
| công thức LONG_SCRATCH.d_canh | 6780ac4 | 6780ac4 | [do_vet_v4.py](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet_v4.py) | KHỚP (công thức Sổ = code chuỗi) |
| công thức ABRASION.d_canh | 6780ac4 | 6780ac4 | [do_vet_v4.py](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet_v4.py) | KHỚP (công thức Sổ = code chuỗi) |
| công thức DEPOSIT.d_canh | 6780ac4 | 6780ac4 | [do_vet_v4.py](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet_v4.py) | KHỚP (công thức Sổ = code chuỗi) |

**Tài liệu liên quan**

- Kế hoạch / kiến trúc: [KE_HOACH_CHI_TIET_TASK_v0.2.md](../../../../docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) · [SOFTWARE_ARCHITECTURE.md](../../../../docs/iso/SOFTWARE_ARCHITECTURE.md) · [KIEN_TRUC_DICH_QD319_final.png](../../../../docs/records/Andy_Note/KIEN_TRUC_DICH_QD319_final.png)
- Báo cáo: [ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE](../../../../docs/records/reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/README.md) · [ALN-RPT-050_20261117_BAO_CAO_THU_NGHIEM_PHIEN58_KHA_THI_2_NGUON](../../../../docs/records/reports/ALN-RPT-050_20261117_BAO_CAO_THU_NGHIEM_PHIEN58_KHA_THI_2_NGUON/README.md)
- Thử nghiệm: [ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/README.md) · [ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV](../../../../experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/README.md) · [ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY](../../../../experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md) · [ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372](../../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md)
- Tư vấn: [ALN-CONS-077_20261117_CONSULTATION_REQUEST_DANH_GIA_DAC_TINH_STAGE0_LINEVUE.md](../../../../docs/records/consultations/ALN-CONS-077_20261117_CONSULTATION_REQUEST_DANH_GIA_DAC_TINH_STAGE0_LINEVUE.md)
- QĐ: [20261117_andy_aln_qd372_khoa_chuan_v02.md](../../../../docs/records/source/20261117_andy_aln_qd372_khoa_chuan_v02.md) · [20261117_andy_aln_qd376_danh_sach_lop_linevue_v1.md](../../../../docs/records/source/20261117_andy_aln_qd376_danh_sach_lop_linevue_v1.md)

<!-- BAN_DO_LINK_KET_THUC -->

## 1. Technical Specification là gì, để làm gì
**Định nghĩa trong hệ thống:** chuẩn AutoLine = **cây lớp AutoLine + bảng đặc tả có đo**, chung cho **máy và người** ([QĐ 324](../../source/20261115_andy_aln_qd324_chuan_la_dac_ta_khong_la_hydro.md)). Nguyên lý: *tiêu chuẩn kỹ thuật là thông số dẫn đường và thước đo, không phải giới hạn học của model* ([QĐ 313](../../source/20261114_andy_aln_qd313_duyet_kien_truc_andy_lo_trinh_cons070.md)). GT = **đo pixel + Technical Specification + người xác nhận** ([QĐ 351 B1](../../source/20261116_andy_aln_qd351_duyet_cons075_gt_pixel_first.md)). Luồng pilot: ảnh → RF-DETR → **Feature Engine → Technical Specification** → GPT + class card → người → nhãn đã xác nhận ([QĐ 334](../../source/20261115_andy_aln_qd334_kien_truc_pilot.md)). Mặc định đặc tính chỉ **mô tả**; chỉ đặc tính đã kiểm chứng theo lớp × miền × cáp mới được phản bác GPT ([QĐ 319 mục 5](../../source/20261114_andy_aln_qd319_duyet_kien_truc_dich.md)).

**5 việc của đặc tả = "mắt của máy"** (Tin #2234):
| # | Việc | Ô lưu đồ ([v1.6b](../../Andy_Note/KIEN_TRUC_DICH_QD319_final.png)) | Hiện trạng 17/11 |
|---|---|---|---|
| 1 | **Tìm chỗ**: vết khác nền cáp (kể cả chỗ RF / GPT sót) | 09 · 11 · 14 | đo được (EXP-140, 917 ảnh); **ô 11 pixel candidate chưa chạy** |
| 2 | **Biết lớp gì + kiểm GPT** | 16 · 17 | bộ gọi lớp bằng đặc tính chạy (~70 % đúng); **kiểm GPT chưa có** (GPT tắt) |
| 3 | **Quyết hành động từng box**: vẽ / gắn cờ / xếp hạng / để người | 17 → 19–25 | ngưỡng "là lỗi" QĐ 372 có, **chỉ gắn cờ**, chưa nối Decision Policy |
| 4 | **Sinh nhãn chuẩn để train** | 26 · 46 · 47 | chưa (giai đoạn sau) |
| 5 | **Thước + giải thích** (chấm Gold · hồ sơ khách mới) | 09 · 28a · 35 | thước FID-000 có; hồ sơ cáp mới bản đơn giản |

## 2. Năm phần của đặc tả + tên gọi
| Phần | Tên trong hệ thống | Nội dung | Nguồn sự thật (YAML) | Sheet Sổ V3 |
|---|---|---|---|---|
| A | **Defect Specification** | định nghĩa lớp, dấu hiệu, không nhầm với, định nghĩa âm, pixel bằng chứng · **`pham_vi_gd1` + `dinh_nghia_linevue`** (QĐ 376) | `configs/ref018_v3/defect_spec.yaml` v0.5 | DT21 · DT03 (class card) · DT13 |
| B | **Annotation Specification** | quy ước vẽ box · 5 loại box · vùng li ti · (cũ: ngưỡng cỡ QĐ 369 — **THAY** bởi QĐ 372) | `annotation_spec.yaml` v0.8 | DT25 · DT10 · DT11 |
| C | **Machine Specification** | **70 đặc tính** theo `feature_id` (48 MEASURED · 22 CANDIDATE) · bằng chứng HY / LV · trạng thái 7 bậc | `machine_spec.yaml` v0.2 | DT20 |
| D | **Decision Specification** | đặc tính được dùng vào việc gì (gắn cờ · xếp hạng · gợi lớp · chấm mức · loại trừ) + mức trạng thái tối thiểu | `decision_spec.yaml` v0.1 **(KHUNG)** | DT09 · DT09b |
| E | **Feature Dictionary** | 1 khái niệm = 1 mã F, họ công thức | `feature_dictionary.yaml` v0.1 | DT06 · DT06b |
| — | **Ma trận chuẩn** | 17 chỉ tiêu × lớp × nguồn: AUC vết ↔ nền, z (nền cùng video) | `ma_tran_chuan.yaml` (từ EXP-095, QĐ 260) | DT05 |
| — | **Ngưỡng "là lỗi" LineVue (đang dùng)** | cạnh ≥ 88 · lớp v0.5 + chặn abrasion · abrasion theo vùng | **`configs/chuan_v02_khoa.yaml`** (QĐ 372) | **DT15** |
| — | **Bằng chứng ngưỡng** | khác nền / lớp gì / là lỗi (AUC box lô 1 / 2, mức ảnh) / theo cáp | `nguong_la_loi_bang_chung.yaml` (sinh máy) | DT15 (phần dưới) |
| — | Hồ sơ cáp | sợi px / cáp A · B · C, nền | `stage1_nhap.yaml` `loai_cap` + `soi_px.json` | DT01 |
| — | Cây lớp + ánh xạ tên | 8 lớp + OTHER · nhãn nguồn → lớp | `configs/taxonomy/canonical_classes_v0.1.yaml` · `source_class_mapping_v0.1.yaml` | DT03b · DT04 |
| — | Feature Card / Spec pack | số đo từng box · gói đặc tả cho model / GPT | `ALN-REF-018/spec_pack.json` (sinh máy) · `bang_view.yaml` | DT07 · DT14 · DT08 |

## 3. Bản đồ CŨ / MỚI — ai đang đọc nguồn nào (grep 17/11)
| Nguồn | Trạng thái | Code đang đọc | Ghi chú |
|---|---|---|---|
| **Sổ V3** `configs/ref018_v3/*.yaml` → Excel | ✅ **HIỆN HÀNH** (QĐ 292) | `src/autoline/ref018_v3.py` · `spec_pack.py` · `vlm_gateway.py` · `scripts/ref018_v3.py` · `bang_view.py` · `feature_card.py` · `sinh_prompt_goi_ten.py` · `trang_duyet_spec.py` · EXP-134 · EXP-139 | một nguồn, sinh Excel; `ref018_v3.py --check` |
| **`configs/chuan_v02_khoa.yaml`** (QĐ 372) | ✅ **HIỆN HÀNH** (khoá tạm, Andy chấm hình) | `scripts/ref018_v3.py` (DT15) · `bang_chung_nguong_lv.py` · `check_docs.py` | ⚠️ **code thử nghiệm KHÔNG đọc tệp này** — viết cứng số (dòng dưới) |
| Số viết cứng trong code thử nghiệm | ⚠️ **lệch nguồn** | `EXP-140/vung_abrasion.py` (88 · 0,13 · 2,0) · `EXP-140/hydro_kien_truc_moi.py` (88) · `EXP-113/dung_goi_v2.py` (0,35 · 3,6 — v0.4) · `EXP-113/dung_goi_gold14.py` (0,33 / 0,43 / 0,57 — QĐ 369 cũ) | đổi ngưỡng trong YAML **không** đổi kết quả các script này → EXP-141 sẽ thay bằng module đọc YAML (cần code, phiên sau) |
| `configs/tieu_chuan_ky_thuat.yaml` + `ALN-REF-018_TIEU_CHUAN_KY_THUAT*.xlsx` (**V2**) | ⛔ **ĐÓNG BĂNG** (QĐ 292 — "chỉ đọc lịch sử, không thêm ngưỡng") | `src/autoline/tieu_chuan.py` · `scripts/tieu_chuan.py` · `bang_chinh.py` · `chuyen_v2_v3.py` · `gom_khao_sat_8_lop.py` · `ref018_tu_dien.py` · `thong_ke_chi_tieu.py` · **`EXP-113/danh_co_v1.py` (cờ EXP-081 — đã dùng ở Stage 0 lô 1)** | ⚠️ đầu tệp V2 vẫn ghi "NGUỒN DUY NHẤT" → dễ nhầm; cờ lô 1 lấy ngưỡng từ V2 (sai 19 / 22) |
| `annotation_spec.yaml` mục `spec_v0_2_qd369` | ⛔ **THAY** bởi QĐ 372 (ghi 17/11) | `dung_goi_gold14.py` (trang G7 `_14` sinh 16/11) | trang G7 phải sinh lại theo QĐ 372 khi Andy mở T35 |
| `ALN-REF-018_DAC_TA_v0.1–0.3.docx` · `.json` / `.py` trong `references/ALN-REF-018/` (09–10/11) | 📁 lịch sử | — | khảo sát gốc trước V2 |

## 4. Vì sao Sổ V3 Excel chưa phải "bảng cuối cùng review được hết"
| # | Thiếu / lệch | Hậu quả | Cách sửa (phiên có code) |
|---|---|---|---|
| L1 | Ngưỡng thật đang chạy nằm **viết cứng trong code thử nghiệm**, không đọc Sổ | owner sửa Sổ ≠ máy chạy theo | module `ap_chuan` đọc `chuan_v02_khoa.yaml` (đã ghi vào EXP-141 / T52) |
| L2 | **V2 cũ vẫn được đọc** (cờ EXP-081, `tieu_chuan.py`) và tự ghi "nguồn duy nhất" | lẫn cũ / mới | đổi cờ sang Sổ V3 hoặc đánh dấu V2 "lịch sử" ngay đầu tệp (QĐ cần Andy) |
| L3 | **Phần D Decision Spec mới là KHUNG** (v0.1) — chưa gắn số ngưỡng cho từng hành động | chưa trả lời được "box này vẽ / gắn cờ / ẩn?" từ một bảng | điền D theo DT15 + kết quả EXP-141 |
| L1b | **[v1.1] Tham số ẨN** (máy tìm khi dựng DT00b) — có trong code đã ra hình v5 / QĐ 372 nhưng KHÔNG có trong YAML / Sổ: `vung_abrasion.py` **SOI = 69,3 cố định** (cáp B / C 56 · 44 px / sợi bị đo sai thang ở luật ABRASION vùng) · **C_MAX = 1,0** (lọc phá vân thực tế TẮT) · co mask dải cáp 15 px | luật vùng ABRASION trên cáp B / C chưa đúng định nghĩa "đơn vị sợi" | đưa 3 tham số vào `chuan_v02_khoa.yaml` + `ap_chuan` đọc px / sợi theo cáp (T52 / EXP-141) |
| L5 | **[v1.2, Andy Tin #2303] Công thức trong Sổ ≠ công thức chuỗi đang chạy:** `cong_thuc_version` của chỉ tiêu 3 lớp LineVue trong `machine_spec.yaml` ghi `do_lop_day_du.py@9cfdded` (10) · `thong_ke.py@b0778f7` (9) · `dac_tinh_be_mat.py@44716d6` (5) · trống (4) — **không dòng nào là `do_vet_v4.do_full_v5`** mà Stage 0 / QĐ 372 dùng; bộ gọi lớp (`goi_lop_full.joblib`) cũng chưa có trong Sổ | số AUC trong Sổ và số máy đang đo có thể không cùng công thức | EXP-141 B0a: đồng bộ `cong_thuc_version` + ghi bộ gọi lớp + DT00b kiểm |
| L4 | **Kết quả thử nghiệm** (AUC theo video, bắt / nhầm, Andy chấm hình) chỉ ở RPT / EXP, Sổ chỉ có số tóm tắt | review phải mở nhiều tệp | báo cáo này §5 + DT15 bằng chứng |

## 5. Hiện trạng theo lớp LineVue (giai đoạn 1)
| Lớp | Định nghĩa LineVue (Sổ A `dinh_nghia_linevue`) | Khác nền — chỉ tiêu tốt nhất (DT05, AUC vết ↔ nền) | "Là lỗi" (DT15, QĐ 372) | Kết quả áp thử lô 2 (RPT-049 §8) | Mức tin |
|---|---|---|---|---|---|
| LONG_SCRATCH | vạch mảnh liên tục theo sợi, sáng / tối; gồm gouge / nick | cạnh 0,95 · nhám 0,95 · tối nhất 0,78 (332 vết) | cạnh ≥ 88 | giữ: bắt 18 / sót 3 · bỏ: nhầm 12 / đúng 39 | lạc quan (chọn trên lô 2) |
| ABRASION | mài mòn ma sát: sáng / xơ, phá vân, thành cụm; sáng mà vân nguyên = loá | cạnh 0,93 · nhám 0,90 · coh 0,80 · sáng nhất 0,80 (41 vết) | **theo VÙNG** (mật độ sáng ≥ 0,13, ≥ 2 sợi², bỏ loá / mép); box vạch không vẽ | box vạch: bắt 2 · nhầm 7 · vùng v5: 1 / 2 đúng, 0 / 6 sai | rất ít mẫu |
| DEPOSIT | dấu tối, gọn, có khối bám; sợi dưới còn nguyên | coh 0,85 · cạnh 0,81 · nhám 0,79 (52 vết) | cạnh ≥ 88 (+ chặn: abrasion tối → deposit); thông tin: diện tích > 0,57 sợi² | giữ: bắt 7 / sót 2 · bỏ: nhầm 4 / đúng 3 | **duy nhất tách theo thư mục khách** (AUC 0,74, giữ qua video) |
| OTHER | bụi / mốc · chấm đen rời · loá · bóng · đổi màu · khe · vân · phụ kiện · ngoài cáp · oxy hoá; + vết lớp chưa mở → "khác → người xem" | — | — | — | — |
| CRUSHED · BENT · BROKEN · SPACED · WELDED | giai đoạn 2 (QĐ 374 / 376) | (Hydro có số, tham chiếu) | — | — | — |
**Bộ gọi lớp v0.5** = logistic DINOv2-small (384) + 17 chỉ tiêu Sổ (404 đặc trưng), học 332 box Andy · tên lớp đúng ~70 % (65 / 94 lô 1) · `runs/ALN-EXP-140/goi_lop_full.joblib`.

## 5b. NGƯỠNG THEO NHÓM LỖI — phiên 68 (20/11, Andy Tin #2650–#2698) — đã ghi vào technical spec
Nguồn máy đọc: [`configs/ref018_v3/defect_spec.yaml`](../../../../configs/ref018_v3/defect_spec.yaml) v0.12 → Sổ V3 sinh lại. Chi tiết số + hình: [RPT-055 §11–§12](../ALN-RPT-055_20261119_PHAN_TICH_CHI_TIEU_XUOC_HYDRO_LINEVUE/README.md) · [SO_DO_ANH_ANDY_DAN](../../Andy_Note/SO_DO_ANH_ANDY_DAN.md). Mẫu Andy chỉ: `configs/mau_andy_v0.yaml`.

| Lớp (khoá YAML) | Dạng | Ngưỡng | Mức | Căn cứ | Trạng thái |
|---|---|---|---|---|---|
| **LONG_SCRATCH** `nguong_chot_qd400` | gộp box | khe ≤ 0,5 sợi | vẽ box | QĐ 164 / 396 / 400 | chắc |
| | xước rời | dài < 3 sợi | chấp nhận | Tin #2658 / #2674 | chắc |
| | gom lại (xước + mài mòn + deposit cùng đường) | tổng phủ ≥ 7,8 sợi (box đã lọc) | **không đạt** | QĐ 396 · Y143 11 / 11 | tạm — box RF thô vượt 84 % good (ALN-376) |
| | vùng li ti dày đặc | vạch sáng ≥ 3,85 / sợi² · ô ≥ 7,5 | ghi nhận `day_dac` | QĐ 398 · AUC 0,970 | chắc (1 video) |
| | nổi / lõm lấm chấm (+ crush nhỏ) | chấm tối ≥ 2,0 / sợi² | ghi nhận / cờ | AUC 0,996 · 34 / 34 · good 2 / 139 | chắc (2 video) |
| | dọc trục (case 2) | chưa ngưỡng pixel → gom lại | — | AUC ≤ 0,72 | chưa |
| | xước nặng (anomaly) | % vạch sáng ô dày nhất ≥ 16 (coh < 0,93) | người xem | AUC 0,95 · 7 / 10 · good 0 / 82 | tạm (n = 10) |
| **ABRASION** `nguong_chot_qd399` | biên sáng do hướng sáng | loại trừ (so cùng ảnh / video) | không lỗi | Tin #2671 / #2682 | chắc |
| | mài mòn biên | L\* p90 ≥ đoạn sạch + 5 · vạch ≥ 1,1× | nhẹ | 4 / 4 ảnh Andy | tạm |
| | vệt mép sợi mài bóng | tương phản ≥ 30 · liền ≥ 0,6 · rộng ≤ 8 px | nhẹ | 9 / 9 ô đúng dạng | tạm |
| | vùng, vân còn | coh ≥ 0,94 | nhẹ | thang cũ + OP03-04 | chắc |
| | lốm đốm | ≥ 4 đốm | **không đạt** | QĐ 396 · Andy Tin #2664 | chắc (1 ảnh) |
| | mòn nặng (lan giữa cáp) | k ≥ 2,5 (vạch tối + ô vạch sáng − coh) | người xem | AUC 0,82 · 11 / 17 · good 9 / 82 | tạm |
| **DEPOSIT** `dac_tinh_khao_sat_phien68` + `muc_anh` | cỡ | tổng ≥ 3 sợi² | **không đạt** | QĐ 396 · Y143-06 | tạm (1 ảnh) |
| | nhận diện (anomaly) | k = z(L p10) + z(ô vạch sáng) + z(coh) ≥ 4 (chuẩn hoá theo good cùng video) | nghi deposit → người xem | AUC 0,920 · 49 / 65 · good 12 / 280 | tạm — deposit nhẹ sót |
| | keo cao su biến màu | tối ≥ 10 L\* · Δsắc ≤ 3 · ranh ≤ 60 px | người xem | 1 mẫu (Tin #2656) | tạm — nhầm bóng nắng |
| **WELDED_STRAND** `dac_tinh_linevue_chay_tran` | kim loại chảy lan mặt, sợi chưa đứt | ô 160 × 460: nứt ≥ 24 % · nhám ≥ 6 · coh ≤ 0,91 | người xem | 3 / 3 · good 6 / 390 · deposit nặng 0 / 108 | tạm (2 ảnh) — **lớp chờ Andy** (QĐ 258 d = deposit nặng) |
| **OTHER / cờ** `co_nguoi_xem` | sợi biến màu nâu / rỗ (cáp nhỏ) | nâu ≥ 0,10 hàng · rỗ ≥ 9 / sợi² | người xem | `be_mat_cap_v0.yaml` | tạm (1 video) |
| | chấm / mốc biên–khe (cáp lớn) | chưa ngưỡng (biên trái ×2,3 · 50 % trong khe) | — | Tin #2671 | chưa |

## 5c. CẬP NHẬT PHIÊN 70 (21/11, Andy Tin #2742–#2784) — defect_spec v0.13 → **v0.17** (máy đọc)
Chi tiết số + hình: sổ cái SC-20261121-05 … -09. Mọi ngưỡng TẠM tới kiểm độc lập ALN-375.

| Lớp | Chỉ tiêu (khoá YAML) | Ngưỡng | Vai / mức | Kết quả thử phiên 70 | QĐ |
|---|---|---|---|---|---|
| **LONG_SCRATCH** | gom lại ≥ 7,8 sợi · gộp box ≤ 0,5 · rời < 3 sợi | như §5b | **CHÍNH** (kết luận ảnh, cần box đã lọc ALN-376) | Y143 11 / 11 (phiên 68) | 402 |
| | vùng dày đặc `vung_day_dac` | 3,85 / ô 7,5 | **PHỤ** (cờ người xem) | 409 ảnh độc lập: lệch miền (158 / 170 good = old_video) · cùng video AUC z 0,87 | 402 |
| | nổi / lõm `noi_lom_lam_cham` | chấm tối ≥ 2,0 · **box ô tắt cáp B / C** | **PHỤ** | CVAT 65 Andy: P 3 / 6 · 10 mẫu good báo nhầm 5 / 5 → 1 / 5 sau QĐ 403 | 402 · 403 |
| | xước nặng `nang_nghi_khong_dat` | ô ≥ 16 % | **THAM KHẢO** (không cờ) | CVAT 65: P 2 / 4, box sai số cao hơn | 402 |
| | **vệt sáng mảnh liền** `vet_sang_manh_lien` (= A2) | ô 44 × 470 px · tương phản ≥ 30 · liền ≥ 0,6 · rộng ≤ 8 px | **PHỤ** (đề xuất box xước dài) | 21 ảnh mẫu xước: bắt 9 / 18 · đạt 0 / 2 · Andy: ô A2 ảnh 1 / 4 / 6 = xước dài | **404** |
| **ABRASION** | k_v theo video `nang_theo_video_qd401` | ≥ 6 không đạt · 4–6 người xem | kết luận | 10 ảnh thư mục lỗi: đo được 8 → bắt 4 · sót 4 (k_v 1,1–3,8) · 2 ảnh _22 không có good | 401 |
| | biên / tìm vết z (A1 / B tự động) | — | — | Andy: **chưa chính xác** (bản tự động xấp xỉ) — không dùng kết luận | — |
| | vệt mép sợi bóng `vet_mep_soi_bong` | như A2 | nhẹ | hình dạng này = xước dài → xem QĐ 404 | 399 · 404 |
| **DEPOSIT** | **lấm chấm** `lam_cham_qd405` (NL) | chấm tối ≥ 2,0 / sợi² (ô 1,5 × 4 sợi) | **PHỤ** (chẩn đoán VÙNG deposit lấm chấm) | cả ảnh: deposit 59 / 230 ↔ good 4 / 280 · Andy 10 ảnh: đúng 6 / 10 · khối NỔI to mép cáp không quét (2) · overheat sớm (1) · sót (1) | **405** |
| | thử NL / XN `thu_tu_xuoc_qd404` | NL 2,0 · XN 16 % | THỬ | XN 44 / 230 ↔ 3 / 280 | 404 |

Còn thiếu: chỉ tiêu cho deposit **khối nổi to ở mép cáp** (đề xuất "phồng viền cáp" — chờ Andy) · mảng sáng trắng mài mòn (ALN-386) · báo nhầm box NL trên good · Deposit 2 / 3.

## 5d. KẾT LUẬN VAI CỦA TECHNICAL SPEC — phiên 71 (21/11, Andy Tin #2787–#2821) · **QĐ 406** · defect_spec v0.18 `vai_spec_qd406`
Câu hỏi: spec đặt ở đâu trong luồng GPT → RF-DETR → spec → SAM 3, làm gì là tốt nhất? Thử trên **chỉ LineVue** (QĐ 374), 0 USD (box GPT cũ v23 + RF p23 / RF kiểm chéo), script [hinh_gpt_rf_spec_10_mau.py](../../../../scripts/hinh_gpt_rf_spec_10_mau.py).

**Kết luận (QĐ 406):**
| Vai | Mức | Cách dùng | Bằng chứng |
|---|---|---|---|
| **Gọi tên box** | **CHÍNH** | 17 chỉ tiêu Sổ V3 đo trong box (vùng − vành nền) → bộ phân loại học từ nhãn Andy; spec là **đầu vào**, không tự quyết tên bằng ngưỡng | EXP-138 C2 **0,699** (bỏ-1-video, 343 box) · trên 216 box chung: máy 0,687 ↔ GPT 0,46–0,47 · GPT chỉ hơn ở xước (tên tự do 0,92) |
| **Gợi ý box (cờ)** | PHỤ, ít | 4 cờ `defect_spec` (A2 · DĐ · NL · XN) gắn cờ / xếp thứ tự xem — **sau detect GPT + RF, trước SAM 3 + người** · **không lọc · không xếp hạng thay box · không gán lớp** | 267 box GPT + RF: có cờ đúng **0,33** ↔ không cờ 0,16 · box chỉ RF: 0,43 ↔ 0,16 · 22 / 53 vết chỉ có box không cờ |
| **A2 → xước** | cờ chính cho xước | `LONG_SCRATCH.vet_sang_manh_lien` (QĐ 404) | box cờ A2 đúng 0,38 · phiên 70 bắt 9 / 18 ảnh xước, 0 / 2 đạt |

**Kết quả thử (25 ảnh anomaly có nhãn Andy, 85 vết, IoU ≥ 0,3):**
| Cấu hình | Vết bắt | Box đúng | Box / ảnh |
|---|---|---|---|
| chỉ GPT | 23 (0,27) | 0,19 | 4,8 |
| chỉ RF top-7 | 44 (0,52) | 0,29 | 7,0 |
| **GPT + RF** | **53 (0,62)** | 0,24 | 10,7 |
| + spec xếp hạng (bản thử, **bỏ**) | 31 (0,36) | 0,23 | 10,7 |
| + spec **chỉ cờ** (QĐ 406) | **53 (0,62)** | 0,24 · cờ 0,33 | 10,7 |
| + SAM 3 mask (10 ảnh hiển thị) | 25 / 43 (box: 29 / 43) | — | — |

Theo cờ: XN 0,54 · A2 0,38 · NL 0,30 · DĐ 0,22. Hình: `runs/STAGE1/gpt_rf_spec/hinh_10_mau_anomaly_ho_tro.jpg` · số `chi_so_co_anomaly_ho_tro.json`.

**Bài học:**
- Spec xếp hạng / chọn box = **lọc bỏ** kết quả detect (Andy Tin #2807) → 4 cờ bật dọc **dải phản quang** (đo theo ô 1,5 × 4 sợi + ngưỡng cứng, box "chạm ô" là được cờ).
- **Hai bộ spec khác nhau** (Tin #2818 / #2819): 17 chỉ tiêu Sổ V3 = số liên tục, ranh giới **máy học** từ nhãn · 4 cờ `defect_spec` = ngưỡng cứng do người đặt. Bộ 17 hợp gọi tên; bộ 4 cờ hợp gắn cờ.
- SAM 3 thừa hưởng box: box chặt → mask bám vết; box lỏng → tràn cả sợi.
- Thành phẩm hiện tại = box GPT + RF + mask SAM 3 + cờ spec, **chưa có tên lớp, chưa người xác nhận**.

**Mức:** EXPLORATORY (25 ảnh, 1 người gán nhãn; ảnh Q4 cùng video RF đã train; gọi tên đo trên box Andy / GPT vẽ, chưa trên box RF).
**[7c, Andy Tin #2822] Gọi tên box GPT + RF bằng 17 chỉ tiêu (EXP-138 C2, học BỎ video đang gọi, 0 USD)** — [goi_ten_box_gpt_rf.py](../../../../scripts/goi_ten_box_gpt_rf.py): 25 ảnh anomaly, 267 box (máy gọi XƯỚC 128 · MÀI 82 · DEP 57). Vết Andy có box máy (IoU ≥ 0,3): **gọi đúng 23 / 34 = 0,68** · xước 16 / 26 (nhầm sang mài mòn 8, deposit 2) · deposit 7 / 8 — trung bình theo lớp 0,75 (Tin #2824: 0,68 là tỉ lệ đúng thường trên 34 vết, KHÔNG so trực tiếp với macro-F1 0,699 của EXP-138; "luôn gọi xước" đã đúng 26 / 34 = 0,76 → giá trị thật ở deposit 7 / 8). crushed (Hydro, ngoài 3 lớp LineVue v1) 18 vết → máy gọi mài 7 · xước 6 · dep 5. Nhãn Andy chuẩn Hydro, không có abrasion → chưa chấm được lớp mài mòn. Hình `runs/STAGE1/gpt_rf_spec/goi_ten_17ct.jpg`. EXPLORATORY.

**[Andy Tin #2825 / #2826] Thêm 4 cờ (A2 · DĐ · NL · XN) làm đầu vào phụ cho bộ gọi tên — KHÔNG CẢI THIỆN** ([goi_ten_them_co.py](../../../../scripts/goi_ten_them_co.py), 0 USD): 343 box bỏ-1-video macro-F1 0,699 → 0,684 (deposit 0,714 → 0,695) · 34 vết trên box GPT + RF: xước 16 → 17 / 26 · deposit 7 → 8 / 8 (mẫu nhỏ, ±1 vết). Cờ NL theo lớp trên box Andy: deposit 78 % · mài mòn 46 % · xước 18 % (tách deposit ↔ xước, nhưng nội dung đã có trong 17 chỉ tiêu). → Giữ bộ 17 chỉ tiêu; 4 cờ giữ vai cờ tìm / nghi (QĐ 405 / 406).

**[Tin #2827] Thử cờ ĐO THEO BOX so vành nền (sửa cờ dải phản quang) — KHÔNG ĐẠT, giữ cờ cũ** ([co_spec_theo_box.py](../../../../scripts/co_spec_theo_box.py), 0 USD): cờ cũ (box chạm ô) có cờ đúng 0,33 ↔ không cờ 0,16 · cờ mới box ≥ k × vành: k 1,5 → 0,24 ↔ 0,23 (không tách) · k 2,5 → 0,19 ↔ 0,27 · k 4 → 0,15 ↔ 0,27 (đảo chiều). Lý do thấy được: box trúng vết Andy thường to, vết lan cả vành → không "nổi hơn xung quanh"; box rác nhỏ lại nổi. → Giữ cờ "box chạm ô" (QĐ 406); không chỉnh tiếp (Andy Tin #2386 đi tiếp, không test hoài).

**Chưa quyết (Claude đề xuất):** nâng XN khỏi "tham khảo" (QĐ 402) · gộp Sổ V3 ↔ `defect_spec` về một nguồn.

## 5e. BẢNG NHẬN DẠNG TÊN — khi AutoLine có mẫu, máy nhận ra bằng gì (phiên 71, Andy Tin #2847 "ghi nhận vào báo cáo đặt tên khi autoline có mẫu có thể nhận ra")

Cách đọc: mỗi dòng = một **tên** (lớp hoặc dạng con) · **dấu hiệu máy nhận ra** (đặc tính đo + ngưỡng hiện có) · **mẫu đang có** · **mức** (Sổ V3: CANDIDATE → MEASURED → THRESHOLD_VALIDATED) · **có thêm mẫu thì làm gì**. Gọi tên = **tầng 1** 17 chỉ tiêu (lớp lớn) + **tầng 2** luật riêng (dạng con / lớp hiếm) → **người xác nhận**; không lọc box (QĐ 406). Thêm ảnh vào đúng thư mục `data/raw/linevue/anomaly/<tên>` rồi chạy lại script cùng dòng — không sửa code. Ảnh inspection_14 (Gold) không dùng (CA-061 / 062). Chỉ LineVue (QĐ 374).

| Tên | Định nghĩa (nguồn) | Dấu hiệu máy nhận ra · ngưỡng | Mẫu đang có · kết quả | Mức · vai | Có thêm mẫu thì |
|---|---|---|---|---|---|
| LONG_SCRATCH · DEPOSIT · ABRASION (lớp lớn) | QĐ 376 · Sổ V3 | **17 chỉ tiêu** đo trong box − vành → bộ phân loại học từ nhãn Andy (EXP-138 C2) | 343 box Andy: macro-F1 0,699 · box GPT + RF 25 ảnh: đúng 23 / 34 vết (deposit 7 / 8 · xước 16 / 26) | MEASURED · **tầng 1 gọi tên** | nhãn LineVue có mài mòn (ALN-375) → chấm lớp ABRASION |
| DEPOSIT · băng keo đen | QĐ 258 e · Andy Tin #2829–#2831 | % pixel L* < 20 của **đai ngang** 1 sợi ≥ 50 % (`DEPOSIT.den_pct`, F029) | `anomaly/Deposit 2`: 5 / 5 · good 0 / 111 · lớp khác 0 ngoài deposit (8 / 196 deposit tối _29) | MEASURED · **tầng 2 gọi dạng con** | thêm video → tập độc lập → THRESHOLD_VALIDATED (Andy duyệt) |
| DEPOSIT · băng keo quá nhiệt chảy ĐỎ | Andy Tin #2830 / #2831 | % pixel cam đỏ (a* ≥ 20, C* ≥ 30) của đai ≥ 20 % (`DEPOSIT.cam_pct`, F030) | 5 / 5 · good 0 / 111 · **0 nhầm** mọi thư mục khác | MEASURED · **tầng 2 gọi dạng con** | như trên |
| DEPOSIT · vết keo sau bóc băng | Andy Tin #2829 | đai tối hơn cáp ≥ 7,5 L* hoặc bậc sáng MÉP ngang ≥ 5 (F031 · F032) | 9 / 9 · good 1–2 / 111 · **bật cả** Deposit 90 / 196 · Abrasion 4 / 41 · Scratch 1 / 9 | MEASURED · **chỉ cờ lỗi** (không gọi tên) | cần đặc tính riêng vết keo (hình dạng mép băng · độ bóng) |
| DEPOSIT · sủi bọt từ trong (overheat, kim loại sủi) | Andy Tin #2834 · QĐ 258 f | ô 1,5 sợi: % trắng đục ≥ 13 **và** % lỗ tối ≥ 20 (`DEPOSIT.soi_bot_deposit3`) | **1 ảnh** (3 / 4 là _14): tâm bọt · good 0 / 540 ô · **bật** Scratch 6 / 9 · Abrasion 11 / 41 | CANDIDATE · chỉ cờ lỗi | ≥ 5 ảnh nhiều video → đo lại; tìm dấu riêng (hình bọt) |
| **WELDED_STRAND** (chảy tràn LineVue) | **QĐ 407** (= định nghĩa Hydro, kim loại chảy; LineVue tràn · Hydro đứt) · **QĐ 408** lớp v1 | ô 1,5 sợi: **nứt ngắn không theo sợi ≥ 10 %** + **ô nứt SÁNG L* ≥ 60** + **chói (L* ≥ 95) ≥ 5 %** + **màu trắng xám b* p90 < 15** (Tin #2848, `luat_chat_v2`) | 4 ảnh (_19 · _49): 3 / 4 · good 0 / 70 · abrasion 0 / 41 · scratch 0 / 9 · **deposit 0 / 196** (trước khi thêm màu 5 / 196 — mép cặn nâu _29) · băng keo 2 / 19 | TẠM · **tầng 2 gọi lớp hiếm** + người · **chưa train RF** (QĐ 408) | box người xác nhận tích luỹ (ALN-393) → ≥ 30 box / ≥ 3 video → trình Andy cổng train · nhãn Hydro **không** gộp (Tin #2843) |
| BENT_STRAND | **QĐ 409**: sợi bung CHỒNG lên sợi khác · HỞ sợi · KHE XÉO (≠ SPACED khe song song) | góc khe − góc xoắn, trừ trung vị khe cùng khoảng cách tới viền (khử hiệu ứng chiếu) — `scripts/do_bent.py` | **1 ảnh** (3 / 4 là _14): đầu khe Andy kẻ vượt 13,8° ↔ 0,8°; phần sát viền lẫn hiệu ứng chiếu | chưa ngưỡng · **giai đoạn 2** (QĐ 376, Tin #2844) | Andy dán hình (ưu tiên bent GIỮA cáp) → đo cùng cách · thêm dấu CHỒNG sợi (khe cắt / giao khe) |
| SPACED_STRAND | Sổ V3 · QĐ 409 (phân biệt) | khe hở **song song** hướng xoắn (góc vượt ≈ 0) | chưa khảo sát LineVue | giai đoạn 2 | — |

Nguồn số: `scripts/khao_sat_deposit2.py` · `khao_sat_deposit3.py` · `kiem_nham_lop_keo_bot.py` · `khao_sat_welded.py` · `do_bent.py` · `goi_ten_box_gpt_rf.py` — chi tiết `configs/ref018_v3/defect_spec.yaml` v0.22 · ALN-RPT-057 dòng 19–22 · sổ cái SC-20261121-13 … -20. EXPLORATORY: mẫu nhỏ, 1 người gán nhãn, chưa IoU với box Andy (trừ tầng 1).

## 6. Thử nghiệm liên quan đặc tả (theo thời gian) — kết quả chính
| Thử nghiệm | Khâu | Kết quả | Dùng vào |
|---|---|---|---|
| EXP-065 (09–10/11) | khảo sát bề mặt | định nghĩa abrasion (QĐ 212: ma sát, sáng, càng to càng nặng) | Sổ A ABRASION |
| EXP-067 → 075 (10/11) | đặc tính vết trong box chuyên gia (Hydro + LineVue) | crushed Hydro phá vân 0,85 · abrasion LineVue phá vân / cạnh / sáng nổi 0,81–0,86 · spaced / bent tách được | Sổ C (MEASURED) |
| EXP-081 | cờ "không thấy vết" (tương phản < 0,30) · "mốc bụi" | pilot trúng 17 / 17 · 13 / 14 rác | ⚠️ **Stage 0 lô 1: sai 19 / 22** — không dùng được |
| EXP-094 / 095 (12/11) | bản đồ đặc trưng deposit LV / Hydro, nền theo video | → `ma_tran_chuan` (QĐ 260) | DT05 |
| EXP-118 (14/11) | cổng lớp 3 lớp (DINOv2 + đặc tính trên box) | macro-F1 0,677, KHÔNG ĐẠT ngưỡng cổng | bộ gọi lớp |
| **EXP-134** (15–16/11) | GPT gọi tên ± Feature Card | GPT 0,36 → 0,45 (+0,08) · gọi NON_DEFECT 47–57 % lỗi thật · **KHÔNG ĐẠT** | GPT tắt (QĐ 311) |
| EXP-137 (15/11) | bộ gọi lớp máy — Hydro | C3 0,744 vs GPT M1 0,567 | tham chiếu GĐ 2 |
| **EXP-138** (15/11) | bộ gọi lớp máy — LineVue, bỏ-1-video | **17 chỉ tiêu Sổ (C2) 0,699** > DINOv2 0,669 > GPT 0,46–0,47 · khối pixel ≈ box | **bằng chứng mạnh nhất** cho đặc tả |
| EXP-139 (16/11) | đo bám pixel (Hydro 1H, 29 vết) | SAM 3 IoU p50 0,36–0,51 | GT pixel-first |
| EXP-140 v0.4 / v0.5 (16–17/11) | ngưỡng theo good / anomaly (917 ảnh, 6.852 vết) | mức ảnh: scratch / abrasion **không tách**, deposit 0,74 | RPT-049 §6 |
| EXP-113 Stage 0 lô 1 (16/11) | nháp B + DINOv2 + 2 cờ EXP-081 | 83 % box là vết thật (chuẩn vết cũ) · 47 s / ảnh · lớp đổi 28 / 95 | tìm vết + công nền |
| EXP-113 Stage 0 lô 2 (17/11) | + đo vết + cờ "nghi nặng" theo cỡ (v0.4) | đúng 27 % (chuẩn khách) · 34,9 s / ảnh · cờ +15 điểm | dữ liệu để chọn QĐ 372 |
| **RPT-049 §7–§8** (17/11) | chọn + áp luật "là lỗi" trên lô 2 | cạnh ≥ 88: bắt 84 % · nhầm 27 % (mức đoán bừa 73 %) · Andy chấm hình v3 → v5 → **QĐ 372** | DT15 |
| RPT-050 (17/11) | khả thi Hydro + LineVue 2 nguồn | có, chưa dùng được → GĐ 2 (QĐ 374) | — |
| RPT-051 / 052 (17/11) | gom cụm · kiểm theo video | dữ liệu không tự tách lớp · mức ảnh không tách (trùng RPT-049) | xác nhận |
| **EXP-141** (17–18/11, [RPT-054](../ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md)) | **toàn chuỗi đặc tả trên 20 ảnh / 10 video mới, Andy chấm box** · cờ QĐ 368 (QĐ 379) + ≥ 88 song song | **tìm vết 0,97 ĐẠT** · tên lớp 72 % · **cờ `d_canh` KHÔNG ĐẠT ở cả 2 ngưỡng** (bắt 13 % / 52 %; 2 / 3 cờ đỏ QĐ 368 là vết chấp nhận) · AUC cạnh từ nhãn 0,57 · đặc tính tốt nhất ~0,70 (sáng · dài · `d_L_p90`) · 21 % box trùng · CA-055 nhãn | PILOT — chưa nâng bậc; đề xuất D1–D4 chờ Andy |
| **Phiên 68 khảo sát mẫu Andy** (20/11, [RPT-055 §11–§12](../ALN-RPT-055_20261119_PHAN_TICH_CHI_TIEU_XUOC_HYDRO_LINEVUE/README.md)) | review CVAT 12 ảnh Y143 · 7 thư mục mẫu good + 4 nhóm anomaly (mài mòn · xước · deposit · chảy) | luật cấp ảnh v0.5 khớp 11 / 11 (box người) · vùng dày đặc 0,970 · nổi / lõm 0,996 · deposit 0,920 · mài mòn nặng 0,82 · xước nặng 0,95 · chảy 3 / 3 | §5b · defect_spec v0.12 |

| **Phiên 70 chạy thử spec** (21/11, SC-20261121-05 … -09) | CVAT 65 Andy chấm box spec xước · 917 ảnh có z theo video · 10 ảnh xước / mài mòn / deposit trước–sau | xước: P box 50 % · cấp ảnh bắt 3 / 9 · tập độc lập lệch miền · A2 bắt 9 / 18 xước, 0 / 2 đạt · mài mòn k_v bắt 4 / 8 · NL deposit 6 / 10 đúng (Andy) | §5c · defect_spec v0.17 |

| **Phiên 71 luồng Stage 0 GPT → RF → spec → SAM 3** (21/11, SC-20261121-11 / -12) | 25 ảnh anomaly LineVue, nhãn Andy | GPT + RF 53 / 85 vết · spec xếp hạng 31 (bỏ) · spec chỉ cờ 53, cờ đúng 0,33 ↔ 0,16 · SAM 3 25 / 43 | §5d · **QĐ 406** |
| **Phiên 71 họ BĂNG KEO — Deposit 2** (21/11, Andy Tin #2828–#2832, SC-20261121-14) | `anomaly/Deposit 2` 19 ảnh ↔ 111 good cùng video | (1) băng đen % tối ≥ 50 → 5 / 5 · (2) chảy đỏ % cam ≥ 20 → 5 / 5 · (3) vết keo đai tối ≥ 7,5 L* hoặc bậc mép ngang ≥ 5 → 9 / 9 · cả họ 19 / 19 · good 3 / 111 | Sổ V3: `DEPOSIT.den_pct / cam_pct / keo_dai_toi / keo_bac_mep` (F029–F032, MEASURED · chi_gan_co · việc goi_lop) · `defect_spec` v0.19 `DEPOSIT.bang_keo_deposit2` · TẠM |

EXP-141 là lần đầu chạy đủ chuỗi đặc tả hiện hành trên ảnh mới: phần **tìm + đo** đạt, phần **"là lỗi" một chỉ tiêu** chưa đạt.

## 7. Quyết định (QĐ) liên quan — đọc theo thứ tự
**Phiên 71:** **QĐ 406** (vai spec: gọi tên box CHÍNH · gợi ý box bằng cờ PHỤ, không lọc / xếp / gán lớp · A2 cờ chính xước).
**Phiên 70:** QĐ 402 (phân vai xước chính / phụ / tham khảo) · QĐ 403 (tắt box nổi / lõm cáp B / C) · QĐ 404 (A2 → xước · NL / XN thử deposit) · QĐ 405 (NL chẩn đoán deposit lấm chấm).
**Phiên 68:** QĐ 396 (luật cấp ảnh v0.5 + cờ người xem) · QĐ 397 (gom box vùng + bổ sung #2674) · QĐ 398 (vùng dày đặc) · QĐ 399 (mài mòn) · QĐ 400 (xước).
QĐ 212 (abrasion) · QĐ 224–230 (chương trình khảo sát đặc tính) · QĐ 260 / 262 (bảng V2) · QĐ 277 D10 (trạng thái 7 bậc, quyền theo trạng thái) · **QĐ 292 (V3 chính thức, V2 đóng băng)** · QĐ 297 (Phần D khung) · QĐ 298 (coh chờ đo theo cáp) · **QĐ 313 / 319 / 324 / 334 / 351** (nguyên lý) · **QĐ 336 / 337** (hai bảng bắt buộc + máy kiểm) · QĐ 343 / 344 (mã sheet DT · prompt GPT từ Sổ) · QĐ 365–369 (EXP-140, ngưỡng tạm) · **QĐ 372 (chuẩn khoá)** · **QĐ 374 (chỉ LineVue)** · **QĐ 376 (lớp v1)** — nguồn ở `docs/records/source/`.

## 8. Việc tiếp
| # | Việc | Loại | Ai |
|---|---|---|---|
| 1 | **EXP-141 / T52** chạy toàn chuỗi trên ảnh mới | thử nghiệm — README chờ duyệt | Andy duyệt → Claude |
| 2 | L1: module đọc ngưỡng từ YAML thay số viết cứng | code (phiên có code) | Claude |
| 3 | L2: tách V2 khỏi đường chạy / đánh dấu "lịch sử" đầu tệp V2 | QĐ + code | Andy quyết |
| 4 | L3: điền Phần D theo DT15 + kết quả EXP-141 | đặc tả | Claude → Andy |
| 5 | T51 định nghĩa lớp LineVue — Andy xác nhận cột `dinh_nghia_linevue` | duyệt | Andy |
| 6 | **ALN-375** kiểm độc lập ngưỡng phiên 68 trên OP02 / OP03 (CVAT 63 / 64) | vận hành | Andy chấm → Claude |
| 7 | **ALN-376** lọc box trước khi gom · **ALN-380** deposit nhẹ / theo xoắn · **ALN-382** dò cáp nền xám · **ALN-383** thước hình dạng | code | Claude |
| 7b | **Phiên 70:** chỉ tiêu deposit khối nổi (phồng viền cáp — chờ Andy) · ALN-386 mảng sáng trắng mài mòn · đo báo nhầm box NL / A2 trên good · Deposit 2 / 3 (ALN-378) | đặc tả + code | Claude (phồng viền: Andy quyết) |
| 7c | **Phiên 71 (QĐ 406):** ~~áp bộ gọi tên 17 chỉ tiêu lên box GPT + RF~~ **XONG 0,68 (§5d)** · ~~sửa cờ dải phản quang~~ thử đo theo box KHÔNG ĐẠT, giữ cờ cũ · đo gọi tên trên box RF | thử nghiệm 0 USD | Claude |
| 7d | Nâng XN khỏi "tham khảo" · gộp Sổ V3 ↔ `defect_spec` một nguồn | đặc tả | Andy quyết |
| 8 | **ALN-377** gom mọi ngưỡng vào `decision_spec.yaml` (MEASURED / THRESHOLD) · chốt lớp chảy tràn (welded ↔ deposit nặng) | đặc tả | Andy quyết |

## 9. Quy tắc cập nhật báo cáo này (để "cập nhật thường xuyên")
Cùng lượt với bất kỳ việc nào sau, sửa đúng mục và thêm 1 dòng Lịch sử:
- đổi / thêm YAML đặc tả hoặc `chuan_v02_khoa.yaml` → §2 · §3 · §5 (+ `python scripts/ref018_v3.py --excel`);
- thử nghiệm có kết quả về đặc tính / ngưỡng / gọi lớp → §6 (+ §5 nếu đổi số);
- QĐ mới về đặc tả / phạm vi → §7 · ĐỌC NHANH;
- sửa được một lệch L1–L4 → §4 (đánh ✅).
Máy nhắc tự động (hook so ngày tệp này với YAML) **chưa có** — cần code, để phiên có code (ghi CLAUDE.md).

## Lịch sử
| Version | Ngày | Nội dung |
|---|---|---|
| v1.6 | 2026-11-21 | Phiên 71 (Andy Tin #2847 "ghi nhận vào báo cáo đặt tên khi autoline có mẫu có thể nhận ra"): **§5e bảng nhận dạng tên** — 8 tên · dấu hiệu · ngưỡng · mẫu · mức · việc khi thêm mẫu (Deposit 2 / 3 · Welded · Bent · kiểm nhầm lớp) · QĐ 407 / 408 / 409 |
| v1.5 | 2026-11-21 | Phiên 71 (Andy Tin #2821 "viết kết luận vào technical spec và báo cáo cập nhật final trước khi thử nghiệm"): **QĐ 406** vai spec — ĐỌC NHANH ★ · §5d (gọi tên CHÍNH · cờ PHỤ không lọc · A2 xước · kết quả 25 ảnh anomaly GPT → RF → spec → SAM 3) · §6 · §7 · §8 7c / 7d · defect_spec v0.18 `vai_spec_qd406` |
| v1.4 | 2026-11-21 | Phiên 70 (Andy Tin #2784 "ghi vào ngay các báo cáo trên vào spec technical final"): §5c (defect_spec v0.13 → v0.17: vai QĐ 402 · cáp B / C QĐ 403 · A2 → xước QĐ 404 · NL deposit lấm chấm QĐ 405 · kết quả chạy thử) · §6 dòng phiên 70 · §7 QĐ 402–405 · §8 dòng 7b |
| v1.3 | 2026-11-20 | Phiên 68 (Andy Tin #2698 "ghi vào báo cáo technical spec ngay"): §5b ngưỡng theo nhóm lỗi (LONG_SCRATCH QĐ 400 · ABRASION QĐ 399 · DEPOSIT · WELDED chảy tràn · cờ OTHER) — defect_spec v0.12 · §6 dòng phiên 68 · §7 QĐ 396–400 · §8 ALN-375…383 |
| v1.2 | 2026-11-18 | §6 dòng EXP-141 có kết quả (RPT-054): tìm vết đạt, cờ `d_canh` không đạt cả 2 ngưỡng · QĐ 379 công tắc `buoc_2_dang_dung` trong YAML |
| v1.1 | 2026-11-17 | Andy Tin #2283 "bảng nào là tổng, mapping đủ, dễ truy vấn, dễ kiểm — tập hợp ngay, CLAUDE.md phải biết": **Sổ V3 sheet DT00b_BAN_DO** (máy sinh `scripts/ban_do_dac_ta.py`, gọi trong `ref018_v3.py --excel`) · test `tests/test_ban_do_dac_ta.py` · start 5c / end 4c chạy `--check` · CLAUDE.md trỏ · ĐỌC NHANH mục 0 · §4 thêm **L1b tham số ẩn** (SOI 69,3 cố định · C_MAX 1,0 · co mask 15 px). Kết quả máy 17/11: 14 nguồn · 17 ngưỡng / tham số (10 khớp YAML nhưng viết cứng · 3 ẩn · 3 cũ · 1 đọc V2) · 70 đặc tính (18 trong chuỗi) |
| v1.0 | 2026-11-17 | Phiên 60, Andy Tin #2261 / #2262: tổng hợp lần đầu — 5 việc · 5 phần + nguồn · bản đồ cũ / mới (grep code) · 4 lệch L1–L4 · hiện trạng 3 lớp LineVue · 16 thử nghiệm · QĐ · việc tiếp · quy tắc cập nhật. Không code. |
