# QĐ 374 — Phạm vi kiến trúc: PHƯƠNG ÁN 2 — chuẩn + model chỉ cho LineVue trước; Hydro và loại cáp khác làm ở giai đoạn 2 (Andy Tin #2205, 2026-11-17, phiên 60)

Bối cảnh: Andy hỏi taxonomy đang gộp chuẩn Hydro + LineVue có xung đột không (Tin #2200), rồi đưa 3 phương án (Tin #2201 / #2203): **PA 1** chuẩn chung mọi loại cáp, > 8 lớp đa tầng · **PA 2** trước mắt chỉ LineVue (scratch · abrasion · deposit, theo good / anomaly của khách), ổn định rồi nâng lên Hydro và loại khác · **PA 3** chỉ Hydro, LineVue tích hợp sau. Claude thẩm định (V0, số trên tệp): PA 2 tối ưu — LineVue có 590 good + 327 anomaly (EXP-140), 332 / 52 / 41 vết scratch / deposit / abrasion, chuẩn v0.2 khoá tạm (QĐ 372), nghiệm thu = video LineVue; PA 1 thiếu ranh giới "chấp nhận" Hydro (không có good, RPT-050) + pipeline 2 nguồn 69 / 70 box vượt mốc + tên lớp chưa kiểm chéo (scratch Hydro ~2,1 sợi vs LineVue ~0,35); PA 3 lệch mục đích (Hydro không phải khách, không Test Gold detector — QĐ 351 B6, GT Hydro 35 % box lệch mask — T50, Andy Tin #1685). Kiểm lẫn Hydro trong chuỗi LineVue (Tin #2202): chỉ 2 chỗ — định nghĩa DEPOSIT / WELDED "theo Hydro" trong `defect_spec.yaml` · model tìm box `p23_hydro1_s0` khởi tạo trọng số Hydro (train trên nhãn pilot LineVue, không gộp nguồn); bộ gọi lớp · ngưỡng · số đo · dữ liệu đã chỉ LineVue. Ước dọn: ~1 phiên + Andy 15–20 phút, 0 USD (Tin #2204).

Nguyên văn Andy:
> *"đồng ý chọn phương án 2. viết vào nhật ký thay đồi kiến trúc dự án. phần còn lại sẽ làm giai đoạn 2."* (Tin #2205)

**Sửa (Andy Tin #2208):** *"linevue, bao nhiêu lớp loại gì tên gì là phụ thuộc vào khảo sát cụ thể trên linevue"* → mục 1 không cố định 3 lớp.

## Quyết định
1. **Giai đoạn 1 = LineVue:** chuẩn (định nghĩa · số đo · ngưỡng "là lỗi") và model chỉ cho dữ liệu khách LineVue; **số lớp, loại, tên lớp do khảo sát cụ thể trên LineVue quyết định** (Tin #2208) — LONG_SCRATCH · ABRASION · DEPOSIT là các lớp hiện đã thấy, không phải danh sách cố định; ranh giới lỗi ↔ chấp nhận lấy từ **good / anomaly** của khách. Vết thuộc lớp khác **không xoá** (QĐ 311) → "khác → người xem".
2. **Giữ khung** cây lớp AutoLine 8 + OTHER (QĐ 324), không đổi tên; kiến trúc pixel-first + hồ sơ cáp theo nguồn (ô 09) giữ nguyên để mở rộng sau.
3. **Giai đoạn 2 = phần còn lại:** Hydro (mốc chấp nhận — ALN-350 V5, chuẩn chung, pipeline 2 nguồn) · loại cáp / khách khác · lớp hiếm (crushed · broken · bent · spaced · welded) · > 8 lớp đa tầng (PA 1). Kết quả Hydro đã có (Sổ V3 cột Hydro, EXP-095 / 137 / 139) **giữ làm thư viện tham chiếu**, không xoá.
4. Ghi vào nhật ký thay đổi kiến trúc: `docs/iso/SOFTWARE_ARCHITECTURE.md` Version History v1.6a + §1 · `CHANGELOG.md`.
5. **Chưa quyết (Andy chưa nói):** thời điểm làm 3 việc dọn ở Tin #2202 (định nghĩa 3 lớp LineVue · ghi chú `p23` khởi tạo Hydro · chỉ đọc cột LineVue) — ghi vào TASK làm việc chờ, không tự làm.

Thay thế: QĐ 324 phần "dự án đầu chuẩn hoá cả Hydro + LineVue cùng lúc" (nay: LineVue trước); không đổi phần "chuẩn = cây lớp AutoLine + đặc tả, Hydro không là chuẩn".
Ghi vào: SAD v1.6a · CHANGELOG · TASK v0.2 §6b0 · sổ cái SC-20261117-15 · PROJECT_STATUS.
