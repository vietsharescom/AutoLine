# QĐ 341 — Chuyển 5 phần còn ở REF-018 V2 sang Sổ đặc tính V3 (Andy Tin #1772, 2026-11-15, phiên 52)

Bối cảnh: Tin #1769 / #1771 — V2 đóng băng (QĐ 292) nhưng còn 6 phần chưa sang V3; máy chỉ đọc V3 → T2-N2 (quy đổi tên GPT) bị bỏ sót, A0 EXP-134 tính sai. Claude đề xuất chuyển 5 phần, không chuyển "hồ sơ dữ liệu" (tham số pipeline).

Nguyên văn Andy:
> *"ok"* (Tin #1772 — đồng ý bảng 5 phần Tin #1771)

Quyết định / đã làm:
1. `scripts/chuyen_v2_v3.py` (chỉ thêm khoá, không sửa / xoá dòng cũ; V2 giữ nguyên):
   - `defect_spec.yaml` + **`quy_doi_ten_gpt`** (T2-N1…N3 nguyên văn + bảng từ khoá máy đọc) · **`thang_muc`** 9 lớp (không lỗi / nhẹ / rõ / nặng + phân biệt) · **`khong_loi_sat_nguong`** 13 dòng.
   - `annotation_spec.yaml` + **`quy_uoc_box`** 16 dòng + **`quy_uoc_ve_ref016`** 9 quy ước REF-016 v1.4.
   - `feature_dictionary.yaml` + **`chuan_anh`** 14 dòng (độ phân giải · cắt dải · bề rộng sợi …).
2. Sổ V3 Excel thêm sheet A2_quy_doi_ten_gpt · A2_ten_gpt_dong_v2 · A3_thang_muc · A4_khong_loi_sat_nguong · B2_quy_uoc_box · E_chuan_anh.
3. Code `src/autoline/ten_lop.py` (`quy_doi`, `ten_xuat`) đọc bảng từ V3 + `tests/test_ten_lop.py`.
4. Không chuyển: hồ sơ dữ liệu (tầng 3 — ngưỡng RF 0,3, top-7 …) → ở cấu hình nháp B.
5. Chờ Andy xem: từ khoá Claude bổ sung (ghi `ghi_chu_bang`) · abrasion → ABRASION (T2-N3: Andy chỉ đồng ý 15 % box GPT gọi abrasion).
