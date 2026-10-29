# ALN-REF-001 — Chuẩn nhãn Hydro-Québec: định nghĩa 7 lớp + mức (từ LVL-REF-007)
ID: ALN-REF-001 | Version: v1.0 | Status: DONE | Date: 2026-10-29
Nguồn: LVL-REF-007 v0.3 (`D:\LineVue_Label\docs\records\references\LVL-REF-007_…`, chép nguyên byte) — §3.3 do Andy dán nguyên văn trang dữ liệu mở Hydro-Québec | Độ tin cậy: V1 (trang chính thức) | Thẻ: chuẩn nhãn, Hydro, gold, ontology
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (3–5 dòng điều cần nhớ)
- ~~**Căn cứ chuẩn nhãn** của QĐ 166: "định nghĩa Hydro REF-007 §3.3 chép nguyên văn = luật gán nhãn"~~ → **QĐ 9 (2026-10-29): luật gán nhãn = bảng S1 bài báo** (nguyên văn: **ALN-REF-007**; light / important, khớp nhãn JSON); trang web §3.3 chỉ **tham khảo** (khác S1 ở deposit: web đo che khuất sợi, S1 đo bề rộng sợi).
- 7 lớp trang web: Melted strands · Deposits · Broken strands · Spaced strands · Crushing · Long scratch · Twisted strands — mỗi lớp có mức (vd Deposits: Slight = ố, còn thấy sợi · Major = ố, khó / không thấy sợi).
- **Tên `class_id` của AutoLine = nhãn gốc chuyên gia trong `cable_*.json`** (`welded strand` = Melted · `bent strand` = Twisted · `crushed` = Crushing …) — bảng đối chiếu ở SRS-DATA-001. QĐ 167: train theo lớp, mức chỉ giữ để báo cáo.
- Phần "Gợi ý cho Phụ lục A … `surface_dirt`" trong tệp gốc **đã hết hiệu lực** (QĐ 164 bỏ `surface_dirt`) — không áp.
- `goc/`: 2 PDF + 2 hình PG&E / SCE (tài liệu ngành tham khảo, không phải chuẩn nhãn).

## 2. Dùng cho
SRS-DATA-001, SRS-DATA-002, SRS-DATA-004 (vẽ mới nhãn LineVue theo Hydro — QĐ 10) · A4 (`autoline.project.yaml` — định nghĩa lớp + prompt) · N2.

## 3. Nội dung (tệp gốc trong ALN-REF-001/, chép nguyên byte 2026-10-29 từ LVL đóng băng; sha256 khớp nguồn — V0)
| Tệp (trong thư mục REF) | Nguồn LVL (`D:\LineVue_Label\…`) | sha256 | Bytes |
|---|---|---|---|
| `LVL-REF-007_20261027_NGUON_VA_TU_KHOA_CHUAN_DATASET_GOLD.md` | `docs/records/references/LVL-REF-007_20261027_NGUON_VA_TU_KHOA_CHUAN_DATASET_GOLD.md` | `89432395e1a56418f8956c406be1cb67aa299736cf24339afa3f55759208d5ab` | 16404 |
| `LVL-REF-007/goc/PGE_TD-1001M_Electric_Transmission_Preventive_Maintenance_Manual_2020.pdf` | `docs/records/references/LVL-REF-007/goc/PGE_TD-1001M_Electric_Transmission_Preventive_Maintenance_Manual_2020.pdf` | `cc35371e3251c4f949597d1ebd429b4bb1e91f600db880dd94c120f94e06fd0e` | 881517 |
| `LVL-REF-007/goc/PGE_TD-1001M_tr22_bang_uu_tien_day_dan.png` | `docs/records/references/LVL-REF-007/goc/PGE_TD-1001M_tr22_bang_uu_tien_day_dan.png` | `8fb7a002dcf4639b36c1ae92c8c82e474c1f86352fcdc4f7e5fdd27c7e2cd534` | 171303 |
| `LVL-REF-007/goc/SCE_TIMP_trang48_dau_hieu_day_dan.png` | `docs/records/references/LVL-REF-007/goc/SCE_TIMP_trang48_dau_hieu_day_dan.png` | `3c3f69f3cb35077cae98361b7460cb8a61ca0da2bd58e5254441e921ab95522a` | 158150 |
| `LVL-REF-007/goc/SCE_Transmission_Inspection_and_Maintenance_Program_TIMP.pdf` | `docs/records/references/LVL-REF-007/goc/SCE_Transmission_Inspection_and_Maintenance_Program_TIMP.pdf` | `83070e47351830c4d65ffa286a4bb71c59e5a177c9b16b79dd1049787fed7945` | 5094061 |
