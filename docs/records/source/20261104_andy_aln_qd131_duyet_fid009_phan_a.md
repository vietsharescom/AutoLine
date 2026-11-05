# Andy 2026-11-04 — QĐ 131: duyệt FID-009 phần A (Stage 1 CVAT) · bắt chọn lý do xoá

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 21). Andy trả lời hộp hỏi của Claude về tờ trình [ALN-FID-009](../../features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md) §7.4:
- Câu 1, Andy chọn: **"Duyệt câu 1 (Recommended)"** — chia phần A (hạ tầng CVAT: chọn lô · khứ hồi · đếm thao tác · nhật ký giờ · báo cáo lô — làm ngay, 0 USD) và phần B (lớp / mask / gold ẩn — sau EXP-029 / 030).
- Câu 5, Andy chọn: **"Có, bắt chọn (Recommended)"** — khi xoá box, người kiểm bắt buộc chọn 1 trong 6 lý do (bóng · kết cấu · bẩn · khe · đường tối · nền).

**Nội dung QĐ 131:**
1. FID-009 → **v0.2 APPROVED cho phần A**. Phần B (§3.2 lớp / mask theo lớp, §3.3 gold ẩn, active learning) vẫn **DRAFT**, chờ EXP-029 / 030 + gold đợt 2.
2. Phần A dùng cấu hình nháp **tạm**: U2 + top 7 + lọc dải cáp, lớp để trống, không mask. Câu 2 (cấu hình nháp chính thức) chưa quyết.
3. Lý do xoá bắt buộc → thêm thuộc tính lý do xoá vào CVAT ngay ở phần A.

Chưa quyết: câu 2 · 3 · 4 · 6 của §7.4.
