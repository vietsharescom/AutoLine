# AutoLine (ALN)
Pipeline tự gán nhãn lỗi dây cáp điện cao thế (cold start → Stage 1 → Stage 2), dự án đầu = LineVue theo chuẩn Hydro-Québec. Tạo từ ISO_lean_template (`D:\ISO\ISO_lean_template`) ngày 2026-10-28; làm tiếp LineVue_Label (đóng băng, chỉ đọc).

| Cần | Ở đâu |
|---|---|
| **Yêu cầu dự án (SRS)** — vấn đề, mục tiêu, yêu cầu, truy vết | [docs/iso/SRS.md](docs/iso/SRS.md) |
| Kiến trúc + thiết kế + lưu đồ | [docs/iso/SOFTWARE_ARCHITECTURE.md](docs/iso/SOFTWARE_ARCHITECTURE.md) |
| **Sổ tay quản lý** — trình tự, hồ sơ, đặt tên, phiên bản, lưu trữ, kiểm soát AI, mở / đóng phiên | [docs/iso/AIMS_MANUAL.md](docs/iso/AIMS_MANUAL.md) |
| Trạng thái + việc đang làm + việc mở | [PROJECT_STATUS.md](PROJECT_STATUS.md) |
| Chỉ mục mọi hồ sơ (FID, phiên, ngày, thí nghiệm, báo cáo…) | [docs/records/INDEX.md](docs/records/INDEX.md) |
| Tên cũ → tên mới | [docs/records/NAME_MAP.md](docs/records/NAME_MAP.md) |
| **Thí nghiệm** — mỗi mã một thư mục (kế hoạch, kết quả, hình, Word) | `experiments/ALN-EXP-…/` (mẫu `EXP_TEMPLATE.md`; chạy `python scripts/run_exp.py ALN-EXP-NNN -- <lệnh>`) |
| Đưa tài liệu / ảnh / dataset vào | thả vào `_inbox/` (hoặc dán chat + `lưu tham khảo: <chủ đề>`) — AIMS_MANUAL §13.3 |
| Thẻ dataset · tài liệu tham khảo | `docs/records/datasets/` · `docs/records/references/` |
| Tư vấn kiểm chéo (AI khác / dev) | `docs/records/consultations/` (mẫu `CONS_TEMPLATE.md`, quy định AIMS_MANUAL §12) |
| Nguồn đầu vào (đề bài, slide…) | `docs/records/source/` + [docs/records/COPY_MANIFEST.md](docs/records/COPY_MANIFEST.md) |
| Code / kết quả chép từ LVL (sổ kế thừa) | [docs/records/SO_KE_THUA.md](docs/records/SO_KE_THUA.md) |
| Kế hoạch + bản đồ pipeline (tự sinh) | `configs/pipeline_map.yaml` → `python scripts/progress.py` → [ALN-RPT-001](docs/records/reports/ALN-RPT-001_20261028_BAN_DO_PIPELINE/README.md) |
| Thay đổi | [CHANGELOG.md](CHANGELOG.md) |

Kiểm quy định: `python -m pytest tests -q` (chạy `scripts/check_docs.py`).
