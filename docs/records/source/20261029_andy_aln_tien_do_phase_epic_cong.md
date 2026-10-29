# Andy 2026-10-29 — phiên AutoLine: tiến độ chuẩn Phase → Epic → Cổng, xuất HTML, tự cập nhật

Nguồn: chat phiên AutoLine 2026-10-29 (viết tại dự án, không chép), lời Andy nguyên văn.

## Lời Andy
- Tin #48 (sau khi Claude viết ALN-RPT-004 kế hoạch theo epic): "xuất cho tôi html và ghi vào hệ thống tự động cập nhạt tiến độ hàng ngày. tiến độ dự án phải chuẩn mực ví dụ epic là phase nào? stage 0 hết epic thì kiểm tra chuẩn thê nào đề qua epic khác"

## Cách hiểu của Claude (không phải lời Andy)
- Tiến độ chia **Phase (bám slide James) → Epic → Cổng** trong `configs/pipeline_map.yaml`; cổng là tiêu chí ra khỏi epic, **kiểm tự động từ repo** (FID / EXP DONE, kế hoạch xong, tệp có trạng thái) hoặc người xác nhận (`tay`). Epic XONG khi mọi cổng đạt; phase QUA khi mọi epic xong.
- HTML = `docs/records/reports/ALN-RPT-001_20261028_BAN_DO_PIPELINE/pipeline.html`, sinh bởi `scripts/progress.py`; tự chạy mỗi lần mở phiên (hook SessionStart) + `start` / `end`; commit bị chặn nếu bản sinh cũ. Lịch chạy theo giờ của Windows (Task Scheduler) là thay đổi ngoài dự án → hỏi Andy.
