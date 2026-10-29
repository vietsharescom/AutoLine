# ALN-DS-001 — Andytest: 43 ảnh Andy chọn làm ứng viên corrosion (`other`)
ID: ALN-DS-001 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Đường dẫn: `data/raw/andytest/` (ngoài git) — 5 thư mục con giữ nguyên tên gốc + `manifest_sha256.json`
Dự án: AutoLine (project_id: autoline) | Thẻ gốc LVL: không có (LVL chỉ ghi trong LVL-RPT-040 §4b.3b / RPT-041 §4)

| Mục | Giá trị |
|---|---|
| Nguồn (ai cung cấp, URL / email, ngày nhận) | Andy chọn tay từ DS-003 RF100 cable damage + DS-004 cable-damage-algo (Roboflow); bản trên máy `C:\Users\PC\Downloads\NewData\Andytest\` (chỉ đọc, giữ nguyên). Chép vào AutoLine 2026-10-29 theo Andy (LVL #2267 "xem đã kiểm tra rồi thì đưa về autoline") — phiên Claude LVL (QĐ 172 / 173) |
| Licence (tệp licence, cho thương mại không) | theo bộ gốc: **CC BY 4.0** (thẻ LVL-DS-003 / 004, V1 lúc tải) — cho thương mại, phải ghi nguồn; quyền dùng + giao khách: **QĐ 8** |
| Công khai / riêng của khách (data_policy) | public |
| Số ảnh / số nhãn / số lớp / đơn vị độc lập | **43 ảnh jpg, 1.395.554 B, không có nhãn** (V0). Theo thư mục: `cable_damage_algo_train_andy_corrosion` 24 · `cable_damage_algo_val_andy_corrosion` 11 · `rf100_cable_damage_train_andy_corrosion` 4 · `cable damage.v1i.coco_train_andy_corrosion` 2 · `cable_damage_algo_test_andy_corrosion` 2. Đơn vị độc lập: chưa xác định (có thể có bản tăng mẫu Roboflow của cùng ảnh gốc) |
| sha256 các tệp nhãn chính | không có nhãn. Manifest từng ảnh: `data/raw/andytest/manifest_sha256.json` — sha256 tệp `85f2dbae29870b553dd7bac79dcf12d97ae978a1b849441c96048eb870791bf3`; sha256 tổng (nối path + sha256 từng tệp, sắp theo path) `46b376e637a7b7d21867d7b364518a6845b1fe39fc8fea316f7ab023ea773537`; 43 / 43 tệp khớp bản nguồn lúc chép (V0) |
| Dùng cho (FID / EXP) | chưa có — ứng viên lớp **`other`** (corrosion; QĐ 164: corrosion → `other`, không tính chỉ số chính — QĐ 2) |
| Vai trò theo dự án + `usage` | **`reference`** (chưa có nhãn → không `train_candidate`); vẽ nhãn theo chuẩn → xét `train_candidate` (SRS-DATA-007 / 013) |
| Nguồn nhập (đường dẫn chỉ đọc + sha256 khớp manifest đóng băng?) | `C:\Users\PC\Downloads\NewData\Andytest\` — không thuộc manifest đóng băng LVL; khớp sha256 từng tệp lúc chép (V0) |
| Ghi chú chất lượng | **Trùng DS-003 / DS-004**: khi tải lại hai bộ đó phải lọc trùng với 43 ảnh này (không đếm hai lần; không để cùng ảnh gốc ở cả train lẫn bộ kiểm). Tên thư mục giữ tên tập Roboflow gốc (train / val / test) — **không** dùng làm split AutoLine (SRS-DATA-007) |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép 43 ảnh vào `data/raw/andytest/` + manifest sha256 (LVL #2267) |
