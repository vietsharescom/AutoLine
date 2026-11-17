# ALN-EXP-141 — Stage 0 lượt 3: chạy thử toàn chuỗi LineVue với Technical Specification hiện hành (QĐ 372) trên 20 ảnh mới, Andy chấm từng box
ID: ALN-EXP-141 | Version: v0.1 | Status: **DRAFT — chờ Andy duyệt README (QĐ 109)** | Date: 2026-11-17
Truy vết: TASK v0.2 §8 **T52** (QĐ 375) · QĐ 372 (chuẩn khoá) · QĐ 374 / 376 (chỉ LineVue · 3 lớp + OTHER) · QĐ 311 (nháp B, GPT tắt) · QĐ 315 (quy trình 7 bước cold start) · QĐ 319 / 334 (kiến trúc) · Andy Tin #2255
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` (ALN-DS-003 LineVue, đọc qua registry + kiểm sha; nhãn ra = bộ `CA-LV-x141`, chặn train) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (sheet A định nghĩa LineVue · C / E đặc tính `feature_id` · **DT15 ngưỡng "là lỗi"** · D Decision)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-141/` + `runs/STAGE1/lo_X141/` | Train: **KHÔNG** | Chi phí: **0 USD** (GPT tắt), GPU RTX 2060

**Kết quả cũ đã tra (CA-054):** ALN-RPT-049 §6–§8 (QĐ 372 áp lô 2: bắt 27 / 32 · nhầm 23 / 86, ngưỡng chọn trên chính lô 2 → lạc quan) · ALN-RPT-052 (mức ảnh không tách — luật áp mức box) · EXP-113 lô 1 / 2 (đúng 83 % chuẩn vết · 27 % chuẩn khách · 47 / 34,9 s / ảnh) · EXP-138 (gọi lớp bằng 17 chỉ tiêu 0,70 > GPT 0,46) · EXP-134 (GPT gọi tên KHÔNG ĐẠT) · EXP-140 v0.5 (917 ảnh đã đo, chỉ nhãn thư mục). Chưa có lần nào chạy đủ chuỗi QĐ 372 trên ảnh mới có nhãn box → thử nghiệm này.

---

## 0. Câu hỏi
Chạy **toàn chuỗi đang có** (nháp B → tách vết → đo đặc tính → gọi lớp → luật "là lỗi" QĐ 372 → abrasion theo vùng) trên **20 ảnh LineVue chưa ai chấm box, trải ≥ 10 video**:
1. **Luật "là lỗi" (cạnh ≥ 88)** khớp Andy bao nhiêu trên ảnh MỚI (bắt / nhầm theo box, theo lớp, theo video, theo cáp)? — có giữ được số lô 2 (84 % / 27 %) không?
2. **Gọi lớp** (bộ gọi lớp v0.5 + chặn abrasion) đúng bao nhiêu?
3. **Abrasion theo vùng** bắt / nhầm bao nhiêu vùng?
4. **Công người** (giây / ảnh) so lô 1 / 2.

## 1. Gold nào đánh giá?
**Không dùng Gold.** Đây là lượt chạy thử Stage 0 trên dữ liệu phát triển: thước = **Andy chấm từng box** trên chính lô này (nhãn `CA-LV-x141`, vai trò hiệu chỉnh — **chặn train**, giống CA-LV-x113 lô 1 / 2).
- Gold sạch LineVue = **Gold v2 trên video mới** (T45, QĐ 351 B6) — **chưa có video** → nghiệm thu "good enough" = NOT EVALUABLE (QĐ 322). Kết quả lượt này **không** dùng để tuyên bố good enough.
- `_14` = Gold v1 có hạn chế, chỉ thử quy trình (T35) — **đang hoãn theo Andy** (Tin #2162 / #2193); lượt này **không** đụng `_14`.
- `_09` (EF tập đo công) · E3 / Q4 (Validation) · Hydro: **không dùng**.

## 2. Dữ liệu (chọn trước khi ai xem — khoá sha)
- **Nguồn:** 917 ảnh đại diện LineVue lô `X140F` (đã lọc trùng khung; đã loại `_14` TG · `_09` EF · E3 / Q4 + cụm khung). Các ảnh này mới chỉ được **đo** và dùng nhãn **thư mục khách** (EXP-140) — **chưa ai chấm box**.
- **Loại thêm:** ảnh + cùng cụm khung của lô 1 / lô 2 (X113V1 / V2) · 120 ảnh mốc (X140M, Andy đã xem) · ảnh học bộ gọi lớp (`exp118_cong_lop`, 185 ảnh) · ảnh lô L01 / X140T / X140A / G14V1.
- **Chọn 20 ảnh, seed 20261141:** 2 ảnh / video × **10 video** (`inspection_04 · 05 · 15 · 19 · 20 · 22 · 29 · 40` cáp A · `old_old_video_1` cáp C · `old_old_video_2` cáp B) · cân good / anomaly theo video (≈ 11 good · 9 anomaly). dHash ≤ 20 với ảnh đã dùng → đổi ảnh.
- **Ra:** `runs/STAGE1/lo_X141/danh_sach.json` + sha256 · đăng ký `data_sources.yaml` → `python scripts/data_table.py`.
- **Giới hạn ghi trước:** ảnh thuộc tập đã đo ở EXP-140 (số đo thư mục đã ảnh hưởng hướng chọn chỉ tiêu, không chọn số 88) → kết quả không độc lập hoàn toàn như video mới.

## 3. Dòng ảnh qua từng công đoạn (ô lưu đồ · đặc tả áp dụng · code · link)
Lưu đồ: [KIEN_TRUC_DICH_QD319_final.png](../../docs/records/Andy_Note/KIEN_TRUC_DICH_QD319_final.png) (v1.6b). Quy trình chuẩn: QĐ 315 bước 1 → 6.

| # | Công đoạn | Ô | Technical Specification áp dụng (Sổ V3) | Code / cấu hình | Ra |
|---|---|---|---|---|---|
| B0 | **Nhận + khoá lô** (QĐ 315 bước 1 / 4): chọn 20 ảnh theo §2, kiểm sha từng ảnh | 01–07 | — (DATASET_TABLE vai trò · `gold_lock` · `leak_guard`) | **mới** `chon_lo3.py` (dùng lại `autoline.leak_guard`, `stage1._dhash`) | `danh_sach.json` |
| B1 | **Chuẩn hoá ảnh**: Qwen tìm box cáp → SAM 3 mask dải cáp | 02b | DT02 chuẩn ảnh | [`stage1_lo.py nhap`](../../scripts/stage1_lo.py) · [`stage1_nhap.yaml`](../../configs/stage1_nhap.yaml) | `dai_cap/mask/*.png` |
| B2 | **Hồ sơ cáp**: loại cáp A / B / C theo bề rộng dải → px / sợi (69,3 · 56 · 43,6) — mọi số đo sau tính theo **sợi** | 09 (bản đơn giản) | **DT01** hồ sơ cáp | `soi_px.json` + `loai_cap` trong `stage1_nhap.yaml` | sợi px / ảnh |
| B3 | **Tìm box**: RF-DETR 1 lớp `p23_hydro1_s0` → NMS IoU 0,5 → giữ tâm trong dải cáp → **hiện top 7**, còn lại lưu `box_diem_thap` (không xoá) | 10 · 13 | — (QĐ 311) | `stage1_lo.py nhap` | `nhap.json` |
| B4 | **Tách vết** trong mỗi box: SAM 3 crop_zoom P1 trong box ∩ dải cáp | 14 | DT10 quy ước box (box ↔ vết) | [`do_vet_v4.py` `do_full_v5`](../ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet_v4.py) | mask vết |
| B5 | **Đo đặc tính từng vết** (vết − vành 1 sợi): ΔL* tb / p10 / p90 · tỉ lệ tối / sáng · a* b* C* · **nhám** · **cạnh** · **structure tensor coh + lệch hướng** · chấm · dải tối · rộng / dài / diện tích (sợi) | 14 | **DT20 Machine Spec (C)** · **DT06 / DT06b công thức + `feature_id` (E)** · DT05 ma trận chuẩn (cột LineVue) | `do_vet_v4.do_full_v5` | `runs/ALN-EXP-141/vet_X141.json` |
| B6 | **Gọi lớp**: bộ gọi lớp v0.5 = logistic (DINOv2-small 384 + 17 chỉ tiêu B5), học 332 box Andy → LONG_SCRATCH / ABRASION / DEPOSIT · **chặn abrasion**: box gọi ABRASION mà không sáng → ΔL* ≤ −8 thành DEPOSIT, còn lại SCRATCH | 17 (máy) | **DT21 / DT03 định nghĩa lớp LineVue** (QĐ 376, `dinh_nghia_linevue`) · **DT15** bước 3 | [`goi_lop_full.py`](../ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/goi_lop_full.py) (`goi_lop_full.joblib`, sha 01c73e0c…) | lớp máy / box |
| B7 | **Là lỗi?** vết lớn nhất trong box có **cạnh − vành ≥ 88** → cờ `VUOT_NGUONG`; dưới → `DUOI_NGUONG` · box ABRASION dạng vạch không vẽ (lấy theo vùng B8) · **chỉ gắn cờ / xếp hạng, KHÔNG ẩn, KHÔNG xoá** | 17 (máy) | **DT15 bước 2** (QĐ 372) · **DT09 Decision Spec**: hành động `gan_co` (mức tối thiểu MEASURED) — chưa đủ quyền ẩn box | **mới** `src/autoline/ap_chuan.py` — **đọc ngưỡng từ [`configs/chuan_v02_khoa.yaml`](../../configs/chuan_v02_khoa.yaml)** (= DT15), không viết cứng | cờ / box |
| B8 | **Abrasion theo vùng**: pixel L* > trung vị cột cáp + 2 MAD → mật độ trong cửa sổ 3 × 3 sợi ≥ 0,13 → vùng ≥ 2 sợi² → bỏ vùng sáng chung > +5 L* và sát mép ≤ 0,15 sợi → đề xuất **box vùng ABRASION** | 11 (bản riêng abrasion) · 17 | **DT15 bước 4** · Sổ A ABRASION "sáng + phá vân, cụm → 1 box lớn" (QĐ 212) | `ap_chuan.py` (gom hàm `vung` từ [`vung_abrasion.py`](../ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/vung_abrasion.py), đọc số từ `chuan_v02_khoa.yaml`) | box vùng |
| B9 | **GPT** (Discovery ô 12 · gọi tên ô 16) | 12 · 16 | DT03 · DT14 Feature Card | **TẮT** (QĐ 268 / 311; EXP-134 KHÔNG ĐẠT) — 0 USD | — |
| B10 | **Người chấm** (QĐ 315 bước 6): trang verify FID-022 — mỗi đề xuất (box B3 + box vùng B8): **giữ = lỗi theo chuẩn khách** · **bỏ = khách chấp nhận / không phải vết** · đổi lớp · sửa box · tích "còn vết máy sót" · đếm `active_seconds`. **Trang hiện box + lớp máy, KHÔNG hiện cờ B7 và không xếp theo cờ** (để đo luật "mù", Andy không bị neo) | 25 | DT21 / DT03 định nghĩa (hiện trên trang) · DT10 / B Annotation (vẽ box) | [`trang_verify_de_xuat.py`](../../scripts/trang_verify_de_xuat.py) / [`trang_duyet_nhanh.py`](../../scripts/trang_duyet_nhanh.py) · [FID-022 v0.1](../../docs/features/ALN-FID-022_20261117_TRANG_VERIFY_NGUOI.md) | `verify_ket_qua.json` |
| B11 | **Khoá nhãn + phân tích** | 26 · 42 | — | `nhan_verify_de_xuat.py` · `xuat_bo_nhan_stage0.py` · **mới** `phan_tich.py` | `CA-LV-x141` · `ket_qua.json` · RPT |

## 4. Chỉ số + tiêu chí (khoá trước khi chạy)
| Câu | Chỉ số | Báo thêm |
|---|---|---|
| Q1 luật "là lỗi" | **bắt** = giữ ∩ VUOT / giữ · **nhầm** = bỏ ∩ VUOT / bỏ · **mức đoán bừa** (tỉ lệ bỏ) | theo lớp · theo video · theo cáp A / B / C · theo thư mục good / anomaly · KTC bootstrap theo video |
| Q2 gọi lớp | % box giữ có lớp máy = lớp Andy | ma trận nhầm 3 lớp |
| Q3 abrasion vùng | vùng đúng / vùng sai · vùng Andy vẽ thêm mà máy sót | — |
| Q4 công | giây / ảnh · thao tác / ảnh | so lô 1 (47,2) · lô 2 (34,9) |

**Tiêu chí Q1 (chỉ quyết luật QĐ 372 dùng để XẾP HẠNG / gắn cờ; không quyết ẩn box):**
- **GIỮ** QĐ 372: bắt ≥ 0,75 **và** nhầm ≤ 0,35
- **KHÔNG GIỮ** (đổi chỉ tiêu, phân tích lại 0 USD trên chính nhãn này): bắt < 0,60 **hoặc** nhầm > 0,50
- giữa → **INCONCLUSIVE** (giữ tạm, cần thêm lô)
- Q2: lớp đúng ≥ 0,70 → giữ bộ gọi lớp v0.5; thấp hơn → ghi việc cải tiến.
- Mọi kết luận gắn **EXPLORATORY** (20 ảnh, 1 người chấm, không Gold).

## 5. Việc + thời gian
| Bước | Ai | Ước |
|---|---|---|
| Code `chon_lo3.py` · `src/autoline/ap_chuan.py` (+ test: số đọc đúng từ `chuan_v02_khoa.yaml`, không xoá box) · `phan_tich.py` | Claude | ~0,5 phiên |
| Chạy B0 → B8 (GPU local) + dựng trang B10 | Claude | ~30–45 phút máy |
| **Andy chấm 20 ảnh** (~140 đề xuất + vùng) | **Andy** | ~1 giờ |
| Phân tích + báo cáo (hình + bảng) + sổ cái + DATASET_TABLE + Sổ V3 (nếu đổi trạng thái) | Claude | ~0,5 phiên |

## 6. Đầu ra + hồ sơ
- `runs/ALN-EXP-141/` (vet · lớp · cờ · vùng · gói verify · kết quả · phân tích) · bộ nhãn `CA-LV-x141` vào `data_sources.yaml` → DATASET_TABLE.
- Báo cáo: §8 README này + hình máy detect / 4 ô / theo video · sổ cái SC · TASK T52 · CHANGELOG.
- Nếu Q1 = GIỮ: trạng thái chỉ tiêu cạnh trong Sổ V3 có thể lên mức cao hơn MEASURED (đề xuất, Andy duyệt); nếu KHÔNG GIỮ: đề xuất chỉ tiêu thay (RPT, 0 USD).

## 7. Rủi ro
| Rủi ro | Giảm |
|---|---|
| Andy neo theo lớp máy hiện trên trang | ghi giới hạn; đo đổi lớp riêng |
| Ảnh đã đo ở EXP-140 (không độc lập như video mới) | ghi giới hạn; kết luận EXPLORATORY; Gold v2 = video mới |
| 20 ảnh / 10 video — KTC rộng | báo KTC theo video; INCONCLUSIVE nếu chồng ngưỡng |
| Chuẩn chấm của Andy khác lô 2 | trang ghi rõ chuẩn: "giữ = khách KHÔNG chấp nhận (chuẩn thư mục khách, như lô 2)" |

## 8. Kết quả
(chưa chạy)

## Lịch sử
| Version | Ngày | Nội dung |
|---|---|---|
| v0.1 DRAFT | 2026-11-17 | Phiên 60, Andy Tin #2255 ("lập kế hoạch chạy thử Stage 0 … tôi cho chạy ngay · gold nào đánh giá") — T52 · chờ Andy duyệt README |
