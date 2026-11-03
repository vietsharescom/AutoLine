# Andy 2026-11-02 — QĐ 93: duyệt BỘ FINAL (lưu đồ · CONS-040 v1.0 sửa CONS-028 · bảng kết quả · RPT-012 mục lục) + cập nhật ISO + máy nhắc bắt buộc

Nguồn: chat phiên AutoLine 2026-11-02 (phiên 15, hàng đợi #724, #725). Lời Andy nguyên văn:

> **#724:** "THEO ISO THÌ KHI DỰ ÁN THAY ĐỒI LỚN PHẢI CẬP NHẬT LẠI NHƯNGNG TỒI CHƯA THẤY CLAUDE LÀM . cập nhật tôi bộ file và link final và hệ thống claude.md phải lưu và bắt buộc hệ  thống phải duy trì nhắc nhở không đi sai. file tư vấn cuối cùng về việc này lưu đồ công nghệ data 2. lưu đồ final 3. docs/records/consultations/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md consutatil tổng hợ pduyệt cuối cùng bao h=gồm file cons 28 trước đây cập nhật D:\AutoLine\docs\records\consultations\ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.mdmới 4. D:\AutoLine\docs\records\Andy_Note\bang_ket_qua_thi_nghiem.md"

> **#725:** "TRÌNH LẠI BẢN CUỐI VÀ GHI VÀO ĐÚNG ISO"

Claude hỏi 3 câu (có phương án). Andy chọn:
1. CONS-040: **"Duyệt toàn bộ theo đề xuất (Recommended)"** — A1–A19 + 18 chỗ sửa GPT vòng 2 + X1 BỎ · X2 (b) · X3 (b) · X4 (a) · X5 hai cổng chưa chốt số · X6 (c) · X7 (a) · X9 (b) · X10 (a); CONS-040 → APPROVED, CONS-028 ghi dòng F đã sửa.
2. X8: **"Có — người duyệt cả mask (Recommended)"** — mask / OBB là đầu ra bàn giao; `box_approved` / `mask_approved`.
3. RPT-012: **"Thành trang mục lục bộ FINAL (Recommended)"** — RPT-012 v1.0 APPROVED trỏ các tệp FINAL + thứ bậc + luật; CLAUDE.md, dòng nhắc, pipeline.html trỏ về đây.

Cách hiểu của Claude (không phải lời Andy):
- **Bộ FINAL:** (1) lưu đồ công nghệ + dữ liệu `docs/records/Andy_Note/luu_do_stage_0_1_2.html` (+ .png) · (2) ALN-CONS-040 v1.0 (+ ALN-CONS-028 v1.3 phần chưa sửa) · (3) `bang_ket_qua_thi_nghiem.md` v1.2 · (4) ALN-RPT-012 v1.0 mục lục. "File tư vấn cuối cùng về lưu đồ công nghệ / data" (mục 1 của Andy) hiểu = lưu đồ FINAL; nếu Andy muốn tệp khác, sửa bằng QĐ mới.
- **Cập nhật ISO cùng lượt:** SRS v3.6 (S1-001 / 002 / 003, S2-001 / 004, P1-006) · SOFTWARE_ARCHITECTURE v1.3 · AIMS v2.19 (§8.1 thẻ nhắc + dòng nhắc, §6 đăng ký) · CLAUDE.md (mục BỘ FINAL + điều 2).
- **Máy giữ:** `configs/bo_chot.yaml` + `tests/test_bo_chot.py` (đỏ khi tệp thiếu, sai trạng thái, mục lục thiếu trỏ, CLAUDE.md / nhắc không trỏ bộ FINAL, nhắc còn "detector-first"); hook chặn commit khi test đỏ.
- **Không đổi mục tiêu QĐ 91**; việc kế = Gate 1: README E1 (ALN-132), Andy duyệt rồi mới chạy.
