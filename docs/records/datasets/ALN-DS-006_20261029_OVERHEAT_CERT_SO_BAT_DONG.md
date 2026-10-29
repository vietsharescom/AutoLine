# ALN-DS-006 — OVERHEAT_CERT: sổ bất đồng với nhãn Hydro (chỉ phần H dùng được)
ID: ALN-DS-006 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Đường dẫn: `data/raw/overheat_cert/` (ngoài git) — chép nguyên cả thư mục + `manifest_sha256.json`
Dự án: AutoLine (project_id: autoline) | Thẻ gốc LVL: không có (LVL `runs/OVERHEAT_CERT/`, QĐ 166 — xem SO_KE_THUA §C, CT-002)

| Mục | Giá trị |
|---|---|
| Nguồn (ai cung cấp, URL / email, ngày nhận) | Andy duyệt tay ở LVL (sổ chấm deposit / overheating, QĐ 166); bản trên máy `D:\LineVue_Label\runs\OVERHEAT_CERT\` (LVL đóng băng, chỉ đọc). Chép 2026-10-29 theo Andy (tin #15 "all") |
| Licence (tệp licence, cho thương mại không) | dẫn xuất: phần H theo Hydro (ALN-DS-002) · phần L theo LineVue (ALN-DS-003) · phần X theo nguồn ngoài |
| Công khai / riêng của khách (data_policy) | trộn (có ảnh LineVue) — ngoài git |
| Số ảnh / số nhãn / số lớp / đơn vị độc lập | 35 tệp / 15.091.497 B · `cert_overheat.csv` 578 dòng: **H (Hydro) 56** · L (LineVue) 445 · X (ngoài) 77 · cột `id,nguon,set,image,lop_goc,muc_goc,bbox,andy_loai,andy_ghi_chu` (V0) |
| sha256 các tệp nhãn chính | `cert_overheat.csv` — trong `manifest_sha256.json` (sha256 tổng `2b3bd5151042…`) |
| Dùng cho (FID / EXP) | chưa có — sổ bất đồng Hydro (SRS-DATA-002) khi vẽ / chấm theo S1 |
| Vai trò theo dự án + `usage` trong manifest | **chỉ dòng `H…`** dùng làm sổ bất đồng với nhãn chuyên gia Hydro; **dòng L / X bỏ** (gán theo v1.5 — QĐ 10, CT-002). Chép nguyên byte cả thư mục để giữ truy vết, lọc H khi dùng. `usage` = `reference` |
| Nguồn nhập (đường dẫn chỉ đọc + sha256 khớp?) | robocopy → sha256 từng tệp nguồn = đích: 35 / 35, 0 thiếu, 0 thừa (V0). Không có trong manifest đóng băng LVL (thư mục `runs/` ngoài vùng đóng băng) |
| Ghi chú chất lượng | ý kiến Andy trên nhãn chuyên gia — không sửa nhãn Hydro (SRS-DATA-002); 18 ảnh `check/` + ảnh mẫu `H_ / L_ / X_` |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo — chép vào `data/raw/overheat_cert/` + manifest sha256 (Andy tin #15) |
