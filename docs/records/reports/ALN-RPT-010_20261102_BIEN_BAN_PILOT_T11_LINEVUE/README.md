# ALN-RPT-010 — Biên bản pilot T11 trên ảnh LineVue (T11a–d)
ID: ALN-RPT-010 | Version: v0.1 | Status: DRAFT | Date: 2026-11-02
Truy vết: SRS-DATA-001, SRS-DATA-002 · QĐ 37, 83, 84 · [ALN-FID-007](../../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) §3.7 + T11 · [ALN-CONS-034](../../consultations/ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) §4.1
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Backlog: **ALN-044** (bước 2 · J01 Define class) · Andy #615 "ALN-044 biên bản T11a–d"

## 1. Tóm tắt
- **Mục đích (FID-007 §3.7):** kiểm luật vẽ 7 lớp **áp được và nhất quán trên LineVue**. Không tạo nhãn train, không đo độ chính xác GPT, không phải đánh giá chuyên gia (một người vẽ).
- **Đã làm:** vòng 1 Andy vẽ mù 25 / 25 ảnh (82 box lớp + 8 `bat_dinh`, khoá) · GPT M1 chạy 2 lần trên các box đó (kiểm vận hành prompt — CONS-034 B11).
- **Kết luận tạm:** T11a **ĐẠT** · T11b **ĐẠT** (mọi câu đã giải quyết hoặc chuyển có chủ đích) · T11c **CHƯA LÀM** (vẽ lại 10 ảnh từ 2026-11-03) · T11d **ĐẠT** (bảng §6, 6 tình huống ghi "chưa xác nhận"). → FID-007 T11 **chưa đạt** tới khi xong T11c; sau đó báo cáo lên v1.0 → Andy duyệt → QĐ FID-007 DONE.
- **Nguồn:** mọi số trong báo cáo đọc từ tệp ở §2 (V0, chạy lại được); tệp `runs/` ngoài git (ảnh khách LineVue).

## 2. Dữ liệu và cách làm
| Mục | Giá trị | Tệp |
|---|---|---|
| Ảnh pilot | 25 ảnh P01–P25, chỉ video **không** gold (bỏ `new_inspection_09`, `_14` — FID-000 §3.1); 15 thư mục `anomaly` + 10 `good` | `runs/ALN-044/pilot/danh_sach.json` |
| Dạng dây (Andy #538–#546, V2) | ≥ 3 dạng: `new_inspection_*` ít sợi bản rộng (21 ảnh) · `old_old_video_2/3/4` nhiều sợi tròn nhỏ (3 ảnh: P15, P18, P25) · `old_old_video_1` vài sợi mảnh (1 ảnh: P11) | [quan sát Andy](../../source/20261102_andy_aln_quan_sat_linevue_khac_hydro.md) |
| Vòng 1 (mù) | CVAT local task 49 · 7 lớp + `bat_dinh` (mã D1b) + cờ `ca_anh` · khoá bản 2 `2026-11-02T12:54:58Z` | `runs/ALN-044/cvat/vong1_khoa_20261102_b2.json` sha `1354d48b9079…` |
| Phiên bản luật | `ALN-HYDRO-7` taxonomy 1.0.0 · annotation policy 1.1.0 · manifest sha `bead6ff39c98…` | trong tệp khoá |
| Quy ước thêm trong vòng 1 (Andy #547, QĐ 83) | chấm đen **không vẽ** (không deposit, không mold); vết đen bất định → `bat_dinh` `khong_phai_loi` | FID-007 v1.6 §3.7 |
| GPT M1 lần 1 | ép 7 lớp, 90 box × 3 lượt, `gpt-6.1-sol`, 1,07 USD | `runs/ALN-044/m1/ket_qua.json` |
| GPT M1 lần 2 | theo hồ sơ `hydro7` (QĐ 84: được trả `uncertain` / `out_of_scope` / `not_defect`), 90 box × 3 lượt, 1,11 USD (tổng 2,19 / trần 3 USD) | `runs/ALN-044/m1_ho_so/ket_qua.json` |

## 3. Kết quả vòng 1 (Andy, mù)
**Lớp × mức (82 box):** long scratch 39 (light 34 · important 5) · crushed 33 (light 33) · deposit 9 (light 5 · important 4) · welded strand 1 (deep 1). **Không có** broken · bent · spaced strand. `bat_dinh` 8: `khong_phai_loi` 7 (P09 ×6, P12 ×1) · `ngoai_7_lop` 1 (P11). Ảnh không lỗi: 5 (P07, P15, P18, P20, P25).
**Cờ vướng (`vuong_lop` · `vuong_muc` · `vuong_soi_tham_chieu` · `vuong_hai_lop_chong` · `vuong_ranh_gioi_box` · `vuong_ngoai_7_lop` · `mo`): 0 / 25 ảnh**; ô ghi chú trống cả 25.
**Cỡ vết:** cạnh ngắn box trung vị 27,8 px (p25 20,7 px; 7 / 82 < 16 px) — nhỏ hơn nhiều Hydro (56–130 px, FID-000 §3.5).
**Nhãn thư mục LineVue lệch nhãn Andy:** 7 / 10 ảnh `good` Andy vẽ lỗi (P06, P08, P10, P11, P13, P14, P22); 2 / 15 ảnh `anomaly` Andy ghi không lỗi (P07, P20). → nhãn thư mục **không dùng làm nhãn lỗi** (khớp QĐ 10: LineVue chỉ ảnh, không nhãn).
**Hai lớp chồng nhau:** IoU giữa box khác lớp ≤ 0,11 (P02, P03, P10 — chạm mép); không có vùng hai lớp thật sự chồng. P11: box crushed chồng box `ngoai_7_lop` IoU 0,37.

## 4. GPT M1 so với vòng 1 (kiểm vận hành, không phải đo độ chính xác — CONS-034 B11)
| | Lần 1 (ép 7 lớp) | Lần 2 (hồ sơ `hydro7`) |
|---|---|---|
| Box lớp trùng Andy | 44 / 82 (53,7 %) | 42 / 82 (51,2 %) |
| long scratch | 38 / 39 | 38 / 39 |
| crushed | **0 / 33** (25 → long scratch) | **0 / 33** (28 → long scratch, 2 → not_defect) |
| deposit | 5 / 9 | 3 / 9 (1 → not_defect) |
| welded strand | 1 / 1 | 1 / 1 |
| `bat_dinh` bị gán lớp lỗi | 7 / 8 | 4 / 8 (4 → not_defect) |
Đọc: hồ sơ QĐ 84 (cho phép `not_defect`) làm **giảm** gán lỗi cho vùng không lỗi (7 → 4 / 8), đổi lại 3 box lỗi bị gọi `not_defect`. **crushed ↔ long scratch là bất đồng lớn nhất** (§5).

## 5. Bất đồng — phân loại theo nguyên nhân (FID-007 §3.7 "Rà")
Claude rà nhất quán, **không** phân xử ai đúng (không có chuyên gia thứ hai).
| Bất đồng | Nguyên nhân (giả thuyết, chưa xác nhận) | Xử lý |
|---|---|---|
| crushed (Andy) → long scratch (GPT): 25–28 / 33 | **không chỉ do LineVue:** trên box chuyên gia Hydro GPT M1 cũng chỉ đúng crushed 10 / 29 (8 → long scratch — EXP-017); định nghĩa crushed / long scratch REF-015 còn `UNRESOLVED` (chưa kiểm mù) · **taxonomy / lệch miền:** dây LineVue bản rộng, "crush nhẹ" (Andy #538) có thể khác hình thái crushed Hydro mà card REF-015 mô tả · **hình học box:** vết nhỏ (trung vị 27,8 px) | T11c kiểm Andy có tự nhất quán không; nếu nhất quán → câu hỏi mở cho chuyên gia bên nhận (§7 Q2), không tự sửa định nghĩa (Andy #556) |
| deposit → long scratch / broken / spaced / bent / not_defect: 4–6 / 9 | ảnh thiếu thông tin (vết nhỏ) · taxonomy (deposit trên dây bản rộng) | ghi, chờ T11c |
| `bat_dinh` → lớp lỗi | **quy trình:** lần 1 ép 7 lớp, GPT không có lối ra `not_defect` | đã sửa bằng hồ sơ QĐ 84 (lần 2) |
| Nhãn thư mục ≠ Andy (9 / 25) | **quy trình dữ liệu nguồn:** thư mục LineVue không phải nhãn lỗi | không dùng thư mục làm nhãn |

## 6. Đánh giá T11a–d
**T11a — Andy hoàn thành không phải tự phát minh luật: ĐẠT.** 25 / 25 ảnh vẽ xong, 0 cờ vướng. Một quy ước thêm trong lúc vẽ (chấm đen không vẽ — Andy #547) là quy ước **phạm vi** theo QĐ 18 + Hydro không quan tâm chấm đen, không phải luật lớp mới; đã ghi FID-007 v1.6.

**T11b — câu hỏi P0 đã giải quyết hoặc chuyển có chủ đích:**
| Câu phát sinh | Trạng thái |
|---|---|
| Chấm đen gán vào đâu (#547) | giải quyết: không vẽ; QĐ 84 cho phép thêm lớp sau mà không đổi Hydro |
| Vết đen bất định — lỗi hay không (#553) | giải quyết tạm: `khong_phai_loi`; dùng làm mẫu âm → **chuyển** bước train (QĐ 83) |
| GPT ép lỗi cho vùng không lỗi | giải quyết: hồ sơ QĐ 84 (§4) |
| Nhãn thư mục LineVue lệch | giải quyết: không dùng làm nhãn (QĐ 10) |
| IoU 0,5 với vết LineVue nhỏ | **chuyển** CONS-034 §6.6 Q9 (bước 3 / 8), B18 |
| Nhiều dạng dây LineVue, thuộc loại nào | **chuyển** câu hỏi mở chuyên gia bên nhận (§7 Q1, Andy #556 không đoán mò) |
| crushed ↔ long scratch trên dây bản rộng | **chờ T11c**, rồi chuyển §7 Q2 nếu Andy nhất quán |

**T11c — vòng lặp đã so và giải thích: CHƯA LÀM.** Kế hoạch: từ **2026-11-03** (≥ 1 ngày sau khoá vòng 1), Andy vẽ lại 10 ảnh đã xáo `P22, P07, P03, P04, P19, P05, P15, P02, P13, P12` (seed trong `danh_sach.json`), không xem vòng 1 / GPT; so lớp · mức · số box · hình học; ghi nguyên nhân thay đổi; không đặt ngưỡng (QĐ 37). Cần: `cvat_t11.py tao --vong 2` hiện tạo **25 ảnh theo thứ tự** → phải sửa để tạo task 10 ảnh theo thứ tự xáo (có Ctrl+Z, #534). **Giới hạn đã biết:** Andy đã thấy số tổng GPT (crushed 0 / 33 → long scratch, #561) trước vòng 2 → có thể neo ở cặp crushed ↔ long scratch; ghi khi so.

**T11d — tình huống đã pilot có kết luận, chưa gặp ghi "chưa xác nhận": ĐẠT** (bảng dưới).
| Tình huống (FID-007 §3.7) | Pilot |
|---|---|
| Lỗi rõ | gặp: welded deep (P09), deposit / long scratch important (9 box) |
| Lỗi nhẹ | gặp: 72 / 82 box mức light |
| 2 lớp tách được trong một ảnh | gặp: P02, P03, P05, P16, P19… |
| 2 lớp cùng vùng | **chưa xác nhận** (chỉ chạm mép, IoU ≤ 0,11) |
| Một lớp nhiều vùng rời | gặp: P01 (8 long scratch) |
| Không có sợi tham chiếu | **chưa xác nhận** (không cờ) |
| Mức gần ranh giới | **chưa xác nhận** (không cờ) |
| Ngoài taxonomy | gặp: P11 `ngoai_7_lop`; chấm đen (không vẽ) |
| Ảnh mờ | **chưa xác nhận** (không cờ `mo`) |
| Vùng chắc + vùng bất định cùng ảnh | gặp: P09, P11, P12 |
| Sợi đứt + dấu nóng chảy / sợi đứt thò ra / spaced có welded (B2) | **chưa xác nhận** — LineVue pilot không có broken, bent, spaced |
| Ảnh không lỗi | gặp: 5 ảnh |

## 7. Câu hỏi mở cho chuyên gia bên nhận (không đoán — Andy #556)
- **Q1.** LineVue có những loại dây nào (≥ 3 dạng quan sát được); có cần hồ sơ lớp riêng theo loại dây (QĐ 84 hồ sơ) không?
- **Q2.** Trên dây bản rộng, "crush nhẹ" và "xước dài" phân biệt bằng dấu hiệu gì? (sau T11c)
- **Q3.** Chấm đen (bụi / mốc?) có cần thành lớp không — QĐ 84 cho phép thêm mà không đổi Hydro.
- **Q4.** broken / bent / spaced có xuất hiện trên LineVue không — nếu không, hồ sơ LineVue có bật 3 lớp này không (CONS-034 N6).

## 8. Giới hạn
Một người vẽ — chưa đo được đồng thuận hai người · 25 ảnh chọn có chủ đích, không ngẫu nhiên · 21 / 25 ảnh cùng một dạng dây · GPT M1 = kiểm vận hành prompt, không phải đánh giá gold (B11) · nguyên nhân §5 là giả thuyết.

## 9. Việc tiếp
1. 2026-11-03: sửa `cvat_t11.py` cho vòng 2 (10 ảnh xáo) + test → Andy vẽ → `kiem --vong 2` → khoá.
2. So vòng 1 ↔ vòng 2 → điền T11c → báo cáo v1.0 → Andy duyệt → QĐ FID-007 DONE → đóng bước 2.

## Lịch sử phiên bản
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-02 | Tạo (Andy #615): T11a, T11b, T11d từ vòng 1 khoá b2 + GPT M1 hai lần; T11c chưa làm |
