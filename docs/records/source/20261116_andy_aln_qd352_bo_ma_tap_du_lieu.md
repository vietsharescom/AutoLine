# QĐ 352 — Bộ mã tập dữ liệu thống nhất (TR · VA · CA · EF · TG · RP · LG) ghi đồng bộ trên lưu đồ · registry · DATASET_TABLE · báo cáo; làm trong gói GT (Andy Tin #1923–#1925, 2026-11-16, phiên 54)

Bối cảnh: sau QĐ 351 (B3 tên tập). Andy Tin #1923: *"quy hoạch lại tên dataset gold set validation ... và mã số ghi trên lưu đồ track thống nhất dễ truy đồng bộ nguồn. Vị trí nào cổng nào là xây dựn gold set? ô số máy? có khác gì lưu đồ hiện nay 28 a vẽ gold?"* → Claude đề xuất bộ mã + vị trí ô + khác biệt ô 28a. Tin #1924: *"tên gold dataset lộn xộn quá: e3 e4...gold v1...quy hoạch thốg nhất"*. Tin #1925: **"đồng ý"**.

## Quyết định
1. **Mã tập** = `<VAI TRÒ>-<NGUỒN>-<tên / phiên bản>`; NGUỒN = `LV` (LineVue) · `HY` (Hydro) · mã khách mới khi có.
| Vai trò | Nghĩa (QĐ 351 B3) | Ô lưu đồ | Xem nhiều lần? | Train? |
|---|---|---|---|---|
| **TR** | Train — nhãn vận hành đã người verify | 25 → 26 → 47 | có | **có** |
| **VA** | Validation — chọn model / so phiên bản | 06; Stage 2: 45 → 52 | có | không |
| **CA** | Calibration — chỉnh ngưỡng / prompt / hồ sơ | 05 | có | không |
| **EF** | Tập đo công — giây / thao tác người | 04 → 31–32 → 34 | 1 lần / phiên bản | không |
| **TG** | **Test Gold** — nghiệm thu good enough (chỉ tập này gọi là Gold) | 07 → **28a** → 29 · 30 · 33 → 35; Stage 2: 53; v2: 37–38 | **1 lần / phiên bản đóng băng** | **không bao giờ** |
| **RP** | Reference Pixel GT — đo độ đúng mask | ô mới **14r** (lưu đồ v1.7) | có | không |
| **LG** | Legacy — nhãn cũ chỉ tham khảo | K0 | — | theo luật riêng (v1.5 **khoá**) |

2. **Quy đổi mọi tên đang dùng** (tên cũ giữ trong ghi chú để truy vết, không đổi tệp / sha):
| Tên cũ (rải rác) | Nơi đang ghi | **Mã mới** | Ghi chú |
|---|---|---|---|
| Pilot T11 (25 ảnh / 82 box) · `pilot_t11` | data_sources `bo_nhan` | **TR-LV-pilot** | thước E1 cũ; đã học |
| E2 (10 ảnh, đo giờ vẽ tay) · `e2` | `bo_nhan` (vai_tro do_gio) | **EF-LV-e2** | đo công kiểu cũ; video DEV |
| **"Gold E3"** (20 ảnh / 60 box) · `gold_e3` · `gold_images` | `bo_nhan` (vai_tro gold) · `gold_registry.yaml` | **VA-LV-e3** | **không phải Gold** (QĐ 327 DEV_REGRESSION; QĐ 351 B3) |
| Q4 / lô quyết định EXP-032 (30 ảnh) · `q4_exp032` | `bo_nhan` (thuoc_quyet_dinh) | **VA-LV-q4** | đã dùng chọn cấu hình → lạc quan |
| Stage 1 lô L01 (10 ảnh) · `stage1_L01` | `bo_nhan` | **TR-LV-L01** | |
| EXP-118 cổng lớp (345 box) · `exp118_cong_lop` + ALN-DS-010 | `bo_nhan` · datasets | **TR-LV-x118** | 7 ảnh `loai_khoi_train` |
| `old_old_defect_folder` (39 ảnh) · cach_ly_c39 | `gold_registry` quarantined / releases | **TR-LV-c39** | chỉ học (QĐ 152) |
| 15 video DEV | V3.1 `split_role` DEV | **TR-LV** (+ **VA-LV** khi tách theo video) | |
| 4 `old_video` | DEV_REFERENCE · CALIBRATION_DEV | **CA-LV-old** | chưa độc lập |
| `new_inspection_09` · "gold _09" (QĐ 153 cũ) · EFFORT_PILOT | V3.1 · `gold_registry` gold_videos | **EF-LV-p09** | pilot đo công, không phải Gold |
| `new_inspection_14` · "test _14" · "Gold v1" · GOLD_V1_LIMITED | V3.1 · `gold_registry` · DATASET_TABLE | **TG-LV-v1** | **có hạn chế — chỉ thử quy trình Gold** |
| video mới (T45) · "Gold v2" | kế hoạch | **TG-LV-v2** | Test Gold nghiệm thu thật |
| Hydro 236 vết · 5-fold theo 114 cụm (FID-001) | `split_hydro_lock.json` | **TR-HY-f1…f5** / **VA-HY-f1…f5** (theo fold) | không có TG-HY (QĐ 351 B6) |
| Hydro "E1" 258 khung (EXP-017 / 019) | EXP README | **VA-HY-e1** | |
| Box / mask chuyên gia Hydro (3.864 box · 976 mask) | ALN-DS-002 | **LG-HY** | Legacy; mẫu đã verify → **RP-HY-v1** (T47 / T48) |
| Nhãn LineVue v1.5 (GT1 / GT2 / GT3 / VALID / train_fit) | `cam_dung.yaml` | **LG-LV-v15** | **KHOÁ, cấm dùng** (QĐ 92) |

"E1 / E2 / E3 / E4" từ nay **không dùng làm tên tập**: E1–E3 là tên **bước thử nghiệm** cũ (CONS-028), "E4" trong hồ sơ là luật AIMS E4 (không phải tập).

3. **Ghi đồng bộ** (trong gói GT, viết cùng lượt — Andy Tin #1920): FID-002 v0.7 (T07) định nghĩa mã · `configs/data_sources.yaml` + `configs/gold_registry.yaml` thêm trường `ma_tap` (giữ id cũ) · DATASET_TABLE cột `ma_tap` · **lưu đồ v1.7**: ghi mã lên ô 04 / 05 / 06 / 07 / 26 / 28a / 38 / 45 / 53, sửa chữ ô 28a theo QĐ 351, thêm ô 14r — lưu đồ v1.7 trình Andy duyệt trước khi thay bản hiện hành.
4. Báo cáo mới dùng mã mới (vd "VA-LV-e3"), lần đầu ghi kèm tên cũ trong ngoặc.
