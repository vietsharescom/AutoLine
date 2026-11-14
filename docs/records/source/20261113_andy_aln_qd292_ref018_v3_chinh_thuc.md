# QĐ 292 — REF-018 V3 thay V2 làm bản chính thức (Andy Tin #1428, 2026-11-13, phiên 46)

Bối cảnh: Andy hỏi file nào chính thức (Tin #1417); Claude: hiện V2 (QĐ 262), V3 DRAFT; đề xuất V3 thay V2 khi duyệt, V2 đóng băng; hỏi lại (Tin #1427 trả lời): "duyệt REF-018 V3 thay V2 làm bản chính thức không? Nếu duyệt, Andy sửa trong Excel V3 hay sửa qua tôi?".

Nguyên văn Andy:
> *"ok"* (Tin #1428)

Quyết định:
1. **REF-018 V3 = bản chính thức** đặc tính kỹ thuật: `configs/ref018_v3/` (A defect_spec · B annotation_spec khung · C machine_spec 70 dòng) + Excel xem `docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx`. Đọc bằng `tieu_chuan.doc_v3()` / `src/autoline/ref018_v3.py`.
2. **V2** (`ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx`, QĐ 262) **đóng băng** — giữ đọc lịch sử, không thêm ngưỡng (D10). Thay phần "bảng chính" của QĐ 262.

Cách hiểu của Claude (chưa rõ trong "ok", ghi để Andy sửa nếu sai): câu "Excel hay qua Claude" chưa có trả lời riêng → **giữ thiết kế hiện tại: YAML là nguồn, Excel V3 sinh lại** — sửa trực tiếp Excel V3 sẽ bị ghi đè; Andy muốn đổi → báo Claude (hoặc QĐ mới cho Excel làm nguồn).
