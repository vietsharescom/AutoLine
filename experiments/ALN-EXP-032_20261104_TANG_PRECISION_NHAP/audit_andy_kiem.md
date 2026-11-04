# ALN-EXP-032 bước 1 — phiếu Andy kiểm nguyên nhân box sai (QĐ 121: kiểm ~20 % + hết các nhóm dùng làm mẫu âm)

**Cách kiểm:** mở 6 lưới [figs/audit_luoi_1.png](figs/audit_luoi_1.png) … [figs/audit_luoi_6.png](figs/audit_luoi_6.png) (12 ô / trang, mã X### góc trái, box đỏ, **không ghi nguồn GPT / RF-DETR**). Mỗi mã: đồng ý nhãn Claude → để trống; không đồng ý → ghi nhãn đúng vào cột **Andy**. Nhãn Andy thắng.
**Nhãn:** `nen` thân cáp không dấu (ghi chú `mep` = ở mép thân cáp) · `ket_cau_soi` khe / rãnh giữa sợi · `bong_phan_xa` vệt sáng / bóng tối · `duong_toi_manh` nét tối mảnh · `khac` còn lại · **`vet_that`** = Andy thấy đây là vết thật mình chưa vẽ (sẽ thành bổ sung nhãn pilot b4, không sửa b3).
**Ưu tiên kiểm:** 20 mã ghi chú `nghi` (có dấu nhỏ — chấm lõm / xước nhẹ / bám): nếu là vết thật thì P đang bị **đếm thấp** do nhãn thiếu, không phải do model.

| Mã | Ảnh | Claude | Ghi chú | Andy |
|---|---|---|---|---|
| X001 | P06 | nen |  |  |
| X002 | P24 | nen | mep |  |
| X003 | P16 | khac | nghi |  |
| X004 | P23 | nen | mep |  |
| X005 | P06 | nen | mep |  |
| X006 | P09 | khac | nghi |  |
| X007 | P11 | ket_cau_soi |  |  |
| X008 | P08 | ket_cau_soi |  |  |
| X009 | P23 | ket_cau_soi |  |  |
| X010 | P04 | khac | nghi |  |
| X011 | P21 | ket_cau_soi |  |  |
| X012 | P01 | ket_cau_soi |  |  |
| X013 | P23 | duong_toi_manh | nghi |  |
| X014 | P24 | nen | mep |  |
| X015 | P13 | duong_toi_manh |  |  |
| X016 | P06 | nen | mep |  |
| X017 | P24 | nen | mep |  |
| X018 | P08 | duong_toi_manh | nghi |  |
| X019 | P21 | ket_cau_soi |  |  |
| X020 | P23 | bong_phan_xa |  |  |
| X021 | P08 | bong_phan_xa |  |  |
| X022 | P23 | ket_cau_soi |  |  |
| X023 | P09 | khac | nghi |  |
| X024 | P16 | ket_cau_soi |  |  |
| X025 | P08 | bong_phan_xa |  |  |
| X026 | P23 | ket_cau_soi |  |  |
| X027 | P02 | nen | mep |  |
| X028 | P22 | nen | mep |  |
| X029 | P23 | khac | nghi |  |
| X030 | P10 | nen |  |  |
| X031 | P02 | nen | mep |  |
| X032 | P23 | nen |  |  |
| X033 | P22 | ket_cau_soi |  |  |
| X034 | P22 | khac | nghi |  |
| X035 | P16 | bong_phan_xa |  |  |
| X036 | P14 | nen | mep |  |
| X037 | P13 | khac | nghi |  |
| X038 | P14 | bong_phan_xa |  |  |
| X039 | P21 | ket_cau_soi |  |  |
| X040 | P08 | nen | mep |  |
| X041 | P23 | khac | nghi |  |
| X042 | P06 | nen |  |  |
| X043 | P22 | ket_cau_soi |  |  |
| X044 | P08 | ket_cau_soi |  |  |
| X045 | P02 | khac | nghi |  |
| X046 | P08 | bong_phan_xa |  |  |
| X047 | P21 | ket_cau_soi |  |  |
| X048 | P13 | khac | nghi |  |
| X049 | P16 | nen | mep |  |
| X050 | P06 | khac | nghi |  |
| X051 | P21 | nen | mep |  |
| X052 | P13 | khac | nghi |  |
| X053 | P01 | bong_phan_xa |  |  |
| X054 | P10 | bong_phan_xa |  |  |
| X055 | P23 | bong_phan_xa |  |  |
| X056 | P01 | ket_cau_soi |  |  |
| X057 | P21 | khac | nghi |  |
| X058 | P16 | duong_toi_manh |  |  |
| X059 | P22 | ket_cau_soi |  |  |
| X060 | P16 | bong_phan_xa |  |  |
| X061 | P16 | khac | nghi |  |
| X062 | P22 | duong_toi_manh |  |  |
| X063 | P24 | khac | nghi |  |
| X064 | P01 | ket_cau_soi |  |  |
| X065 | P21 | ket_cau_soi |  |  |
| X066 | P13 | duong_toi_manh |  |  |
| X067 | P01 | ket_cau_soi |  |  |
| X068 | P23 | ket_cau_soi |  |  |
| X069 | P21 | khac | nghi |  |
| X070 | P16 | khac | nghi |  |
| X071 | P12 | khac | nghi |  |

Nhóm máy tự gán (không cần xem bằng mắt, theo hình học — mẫu 20 % rút sẵn ở `audit.json` → `mau_andy_20pct`, seed 20261104): `trung` 25 · `lech_hinh` 29 · `anh_sach` 12 · `ngoai_cap` 5 · `trong_bat_dinh` 5.
