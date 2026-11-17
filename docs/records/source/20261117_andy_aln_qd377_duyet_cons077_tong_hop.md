# QĐ 377 — Duyệt báo cáo tổng hợp tư vấn ALN-CONS-077 v0.3: thử nghiệm Stage 0 đặc tính kỹ thuật = thiết kế đơn giản §4b + D1–D6 theo đề xuất Claude (Andy Tin #2301, 2026-11-17, phiên 61)

Bối cảnh: phiếu CONS-077 (đặc tính kỹ thuật có giúp máy tìm / gọi tên / nhắc review và giảm công người không — LineVue, Stage 0) → Grok + GPT trả lời → Claude thẩm định ([báo cáo tổng hợp v0.3](../consultations/ALN-CONS-077_20261117_CONSULTATION_REPORT_TONG_HOP_DANH_GIA_DAC_TINH_STAGE0.md)). Andy Tin #2299 yêu cầu đơn giản: *"chỉ cần biết các chỉ tiêu accuracy đạt mức độ nào? đề xuất của model flag thế nào. review trên màn hình là biết ngay công lao động. không làm phức tạp"* → §4b.

Nguyên văn Andy:
> *"đồng ý duyệt docs/records/consultations/ALN-CONS-077_20261117_CONSULTATION_REPORT_TONG_HOP_DANH_GIA_DAC_TINH_STAGE0.md claude cho tôi biết triển khai kết quả tư vấn này thế nào? và khi nào chạy nghiệm thu stage 0 với đặc tính kỹ thuật như đã mô tả trên. không có lòng vòng"* (Tin #2301)

## Quyết định
1. Báo cáo tổng hợp CONS-077 v0.3 **APPROVED**; thiết kế thử nghiệm = **§4b** (màn hình cờ màu + đồng hồ giây / ảnh · bảng 6 chỉ tiêu + mức đạt · số "không đặc tính" máy tự tính từ cùng lần chấm).
2. D1–D6 theo đề xuất Claude: D1 **hiện cờ** khi chấm (ghi giới hạn neo) · D2 công = **giây / ảnh đo thật**, so mốc lô 2 (34,9 s) · D3 mức đạt bảng §4b · D4 **20 ảnh pilot** · D5 **không** ẩn lớp máy · D6 **sửa Sổ trước khi chạy** (`d_canh` → `feature_id`; 3 tham số ẩn vào `chuan_v02_khoa.yaml`).
3. README [ALN-EXP-141 v0.2](../../../experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md) viết theo §4b; **chạy khi Andy duyệt chính README v0.2** (QĐ 109 — Claude không tự ghi APPROVED).
4. Đây là **pilot Stage 0** (PILOT_X141, EXPLORATORY), **không phải nghiệm thu**: nghiệm thu good enough cần Gold v2 trên video mới (T45, QĐ 322) — chưa có → NOT EVALUABLE.

Ghi vào: báo cáo tổng hợp CONS-077 (Status) · EXP-141 v0.2 · TASK v0.2 T52 · sổ cái SC-20261117-21 · CHANGELOG · PROJECT_STATUS.
