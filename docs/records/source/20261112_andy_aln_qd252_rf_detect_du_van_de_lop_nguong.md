# QĐ 252 — Ghi nhận: RF đã "thấy" vết vượt mong đợi; bài toán còn lại là LỚP NÀO + NGƯỠNG NÀO
Ngày: 2026-11-12 (giờ Andy UTC−5; máy ghi 11/11) | Nguồn: tin nhắn Andy, phiên Claude Code 39 — Tin #1004 / #1005

## Lời Andy nguyên văn
Claude (Tin #1004) trả lời: không khẳng định được "bất cứ chấm nhỏ nào"; RF thô trúng 96–98 % vết đáp án, vết < 20 px 7 / 9; GPT / Claude nhìn ảnh kém hơn nhiều; điểm yếu RF là phân biệt, không phải thấy.

Andy (Tin #1005): *"thú vị, lưu note phần này lại #1004 model và rf đã detect hơn con người mong đợi cho dự án này. nghĩa là toàn bộ defect đều có thể nhận dạng. và vùng dày đặc cũng được detect. vần đề là loại nào và ngưởng nào."*

## Nội dung ghi nhận (định hướng — không đổi cấu hình / kế hoạch đã duyệt)
1. RF-DETR (đã train LineVue) "thấy" được gần hết vết người vẽ, kể cả vết nhỏ và vùng dày đặc → bài toán chuyển từ **"thấy"** sang **"phân loại lớp + ngưỡng lỗi"**.
2. Bằng chứng: EXP-092 f (gỡ hết chặn: R @0,3 0,96–0,98 pilot / Q4, nhưng ~100 box / ảnh, P 0,02–0,03) · EXP-025 (vết < 20 px 7 / 9) · EXP-045 F138 (Andy 08/11: máy bắt cả vết rất nhẹ, lỗi ở định nghĩa).
3. **Giới hạn (Claude):** "toàn bộ" = vết trong đáp án đã vẽ (pilot 76 · Q4 55), chưa đo trên mọi chấm bề mặt; đáp án còn thiếu vết (EXP-045: 22 % box "xoá" là vết thật). GPT / Claude nhìn ảnh không đạt mức này.

## Hệ quả
Việc tiếp ưu tiên: ngưỡng lỗi + tách lớp đo trên **box / mask máy** (không chỉ box chuyên gia) — liên quan ALN-270 · RPT-043 KH-2 / KH-4 · bảng `configs/tieu_chuan_ky_thuat.yaml`.
