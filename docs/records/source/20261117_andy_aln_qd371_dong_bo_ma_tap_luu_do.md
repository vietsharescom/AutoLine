# QĐ 371 — Đồng bộ mã tập QĐ 352 vào code / bảng dữ liệu + ghi mã tập lên đúng ô lưu đồ kiến trúc (v1.7a) (Andy Tin #2113 / #2114, 2026-11-17, phiên 58)

Bối cảnh: Andy Tin #2107 *"hôm nay đã có quy hoạch lại tên và tập trung lại gold vì sao vẫn còn đây"* — DATASET_TABLE sheet 7 còn GOLD_V1_LIMITED; E3 trong registry còn `vai_tro: gold`. Claude đề xuất sửa code + chạy toàn bộ test + sinh lại bảng.

Nguyên văn Andy:
> *"vậy Đề xuất: làm cả 2 trong một lượt: sửa code, chạy toàn bộ test, sinh lại bảng. và đưa tên quy ước gold dataset vào đúng ô trong lưu đồ để biết ô nào dùng validation hay gold mã số gì"* (Tin #2113) · *"vào đây D:\AutoLine\docs\records\Andy_Note\KIEN_TRUC_DICH_QD319.png"* (Tin #2114)

## Quyết định
1. **Code / cấu hình:** E3 `vai_tro: gold` → `validation` (mã VA-LV-e3); `chan_train_vai_tro` thêm `validation` (E3 vẫn chặn train); kiểm rò theo cụm khung (data_table / dataset_xlsx) áp cho bộ `gold` + `validation`; `v31_kiem_may.py` ghi mã TG-LV-v1 / EF-LV-p09 / TR-LV / CA-LV-old / TR-LV-c39 thay GOLD_V1_LIMITED / EFFORT_PILOT / DEV… (manifest V3.1 sinh lại ở lần chạy sau). DATASET_TABLE sinh lại; **1.529 test xanh**.
2. **Lưu đồ v1.7a** (= v1.7 đã duyệt QĐ 359 + mã đủ) thay `KIEN_TRUC_DICH_QD319.mmd / .png` (bản v1.6 lưu `_v16`): ô 04 EF-LV-p09 · ô 05 CA-LV-old / CA-LV-x113 / CA-LV-m140 · ô 06 TR-LV (15 video DEV) / VA-LV-e3 / VA-LV-q4 · ô 07 TG-LV-v2 (video mới = Gold nghiệm thu) + TG-LV-v1 (_14 chỉ thử quy trình) · ô 26 TR-LV-pilot / L01 / x118 / c39 · K0 LG-HY / LG-LV-v15 khoá · 14r RP-HY-v1 / RP-LV-v1 · 38 TG-LV-v3 · 45 VA-LV-s2. Vẽ lại bằng `scripts/gan_ma_sheet_luu_do.py` (cửa sổ lớn hơn vì bản v1.7 rộng).

## Bổ sung (Andy Tin #2115, cùng ngày)
*"sơ đồ mới bố trí xấu quá … làm theo sơ đồ cũ chỉ thêm tên dataset mã mới vào đúng ô"* → bỏ bố trí v1.7a; `KIEN_TRUC_DICH_QD319.mmd / .png` + `_final.png` = **bố trí v1.6 + mã tập** (ô 04 · 05 · 06 · 07 · K0 · 26 · 28a · 38 · 45). Bản v1.7a giữ ở `KIEN_TRUC_DICH_QD319_v17a.mmd` (không dùng). Nội dung v1.7 (14r · 14s …) chưa đưa vào bố trí v1.6.