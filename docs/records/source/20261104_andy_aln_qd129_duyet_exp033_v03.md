# Andy 2026-11-04 — QĐ 129: duyệt README ALN-EXP-033 v0.3 (chấm lại EXP-027 theo FID-000 v0.8 + độ nhạy theo lượt quay, đóng CA-029)

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 21). Lời Andy nguyên văn: **"aprrove."** — trả lời tờ trình §9 của [ALN-EXP-033 README v0.3](../../../experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/README.md) (bảng §9.6, 3 câu kèm khuyến nghị) mà Claude vừa trình (README + Word `ALN-EXP-033_README_v0.3_DRAFT.docx`).

**Nội dung QĐ 129** (Andy duyệt chính README v0.3 — QĐ 109; theo khuyến nghị §9.6):
1. ALN-EXP-033 **v0.3 APPROVED** — chạy (0 USD, CPU, không train, không gọi API).
2. **(a)** Box máy **không khớp** có tâm trong vùng `bat_dinh` (loại `bat_dinh` của N3) **bị loại khỏi mẫu số P @ 0,5** → FID-000 **v0.9** (N1 thêm một dòng) + canary mới; P mọi box giữ làm chẩn đoán để đối chiếu.
3. Chuyển `lovo.py` từ thư mục EXP-027 sang thư mục EXP-033 và sửa theo §2.1 / §3.2 / §4 (bảng 14 lượt đủ, dừng khi thiếu khoá dự đoán, manifest).

Không đổi: QĐ 119 · cổng ô 5 "YES có giới hạn" · lựa chọn model / cấu hình. CA-029 chỉ đóng khi đủ 5 điều kiện README §6.
