# Andy 2026-11-10 — QĐ 231: 2 ảnh LineVue trong nhóm deposit là MỐC (mold), không phải deposit

Nguồn: chat phiên AutoLine 34 (giờ Andy UTC−5, 10/11), hàng đợi phiên 34 #61. Andy xem tấm kiểm `experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/figs_khoiv2/deposit/tam_kiem_LineVue.png`:

> "lv insp_04 box đỏ lệch ngoài lệch vết và chỉ đúng 1/5, insp_20 box đỏ lệch xuống dưới 1/4, insp_29#3 chưa cover defect, tương tự _29 vết 0.56, 001228 0.11 thì detect vết mold nhỏ, vết lớn mold thì không. và hình old video _2 vết mold rất fài chỉ detect 1 ô nhỏ. LƯU Ý HAI HÌNH NÀY KHÔNG THUỘC DEPOSIT (THUỐC MOLD)"

**Nội dung QĐ 231:**
1. Ảnh `anomaly/val_anomaly_old_old_defect_folder_unspecified_idx001228_001228.jpg` (box A2-009 · A2-029 · A2-042) và `good/val_normal_old_old_video_2_…_f00005760_000947.jpg` (box F118) → **MỐC (mold)**, bỏ khỏi deposit LineVue; đưa vào nhóm mốc / bụi (cảnh báo, EXP-073). Ghi ở `experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/sua_nhom_lv_phien34.csv` (không sửa tệp khoá nhóm Andy v1 / v2 / v3 — CA-042).
2. Ghi nhận lỗi khối LineVue Andy chỉ ra (insp_04 lệch, đúng 1/5 · insp_20 lệch xuống 1/4 · insp_29#3 chưa phủ · mốc to không bắt) → sửa cách gom khối: không nới ngoài box + lan viền (trễ) — đo lại.
