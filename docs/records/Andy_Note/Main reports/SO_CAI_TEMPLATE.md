# SỔ CÁI <TÊN DỰ ÁN> — sổ cái chính toàn dự án (mẫu — AIMS_MANUAL §14.2)
Chủ sổ: <chủ dự án> | Người ghi: Claude | Mở sổ: YYYY-MM-DD | Luật ghi: AIMS_MANUAL §11d + §14.2
**Đây là sổ cái DUY NHẤT của dự án.** Chép mẫu này thành `SO_CAI_<TÊN>.md` trong `docs/records/Andy_Note/Main reports/`. Bản Word để đọc: `Daily Reports.docx` sinh từ sổ bằng `python scripts/md_to_docx.py SO_CAI_<TÊN>.md "Daily Reports.docx"` — không sửa tay. Trang tiến độ: `pipeline.html` (tự sinh cùng thư mục).
**Cấu trúc:** Phần A = toàn dự án (bảng tổng + hành trình) · Phần B = sự kiện, mã **`SC-YYYYMMDD-NN`**, mới nhất trên cùng · Phần C = danh mục thư mục hình. **Mỗi mục ≥ 1 hình / biểu đồ** trong `figs/<mã mục>_<TÊN>/`, chú thích **"Cách đọc"** + link báo cáo nguồn. Không sửa mục cũ; sai → đính chính ở mục mới. Số liệu ghi mức V0 / V1 / V2 / V3.

---

## Phần A — Tổng dự án (cập nhật: YYYY-MM-DD)
| Mục | Trạng thái | Nguồn |
|---|---|---|
| Đề bài | (điền) | `docs/records/source/` |
| Tài liệu hệ thống | SRS · AIMS · kiến trúc — DRAFT / APPROVED | `docs/iso/` |
| Kế hoạch | backlog `configs/backlog.yaml` — Waiting Andy / In Progress / To Do | `pipeline.html` |
| Dữ liệu | (số bộ · tệp · GB) | `data/DATASET_TABLE.xlsx` |

### Dòng thời gian (chi tiết ở Phần B)
| Ngày | Mục | Điểm chính |
|---|---|---|
| DD/MM | SC-YYYYMMDD-01 | (một câu) |

---

## Phần B — Sự kiện (mới nhất ở trên)

<a id="sc-yyyymmdd-01"></a>
### SC-YYYYMMDD-01 — (tên sự kiện)
Hình: [figs/SC-YYYYMMDD-01_TEN/](figs/SC-YYYYMMDD-01_TEN/)
**Làm gì**
- (việc + link hồ sơ gốc: EXP / FID / RPT / CONS / QĐ · mã backlog liên quan)

**Nổi bật**
1. (số có mức V0–V3, quyết định, sai sót)

**Chờ Andy:** (nếu có)

**Hình**

> **Hình — (tên hình)** (nguồn + mức V). **Cách đọc:** (nhìn vào đâu, màu / trục nghĩa là gì, rút ra điều gì). Chi tiết: (link báo cáo gốc).

![SC-YYYYMMDD-01](figs/SC-YYYYMMDD-01_TEN/hinh.png)

---

## Phần C — Danh mục thư mục hình
| Mục | Thư mục | Tệp | Gốc (chép nguyên byte / vẽ mới bằng script nào) |
|---|---|---|---|
| SC-YYYYMMDD-01 | figs/SC-YYYYMMDD-01_TEN/ | hinh.png | (đường dẫn gốc) |
