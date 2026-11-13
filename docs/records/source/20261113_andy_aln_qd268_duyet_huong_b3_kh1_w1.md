# QĐ 268 — Duyệt hướng "B3 + sửa theo bằng chứng" (CONS-065 §0A.3) · KH-1 đổi nháp Stage 1 sang B3 chỉ RF (ALN-268) · cho viết README W1 (Andy Tin #1304, 2026-11-13, phiên 44)

Bối cảnh: phiên 44, Claude trả lời Tin #1300–#1303:
- Tin #1300: "B3 + sửa theo bằng chứng" là hướng Claude tổng hợp từ tư vấn GPT · Grok · Copilot (CONS-065 §0A.3); KH-1 = ALN-268 đổi nháp Stage 1 (lô 2 trở đi) từ B0 (GPT + RF, IoMin) sang Hạng 1 (B3 chỉ RF, bỏ trùng IoU, GPT tắt). Hỏi: (1) duyệt hướng? (2) đổi nháp sang B3? (3) cho Claude viết README W1?
- Tin #1301: cold start (slide 1 James) vẫn GPT zero-shot; B3 chỉ đổi nháp Stage 1.
- Tin #1302: R pilot 0,55 → 0,42 = tắt GPT (−4,5 vết) + luật lọc trùng B3 IoU (−5 vết); Q4 R 0,39 → 0,38.
- Tin #1303: thay đổi code KH-1 = `stage1_nhap.yaml` tắt GPT + thêm tuỳ chọn IoU cho NMS và gộp U2; W1–W10 phần lớn là module mới sau RF. Hỏi "bắt đầu từ KH-1 (a) hay W1?".

Nguyên văn Andy:
> *"đồng ý, duyệt .làm g9i"* (Tin #1304 — "g9i" Claude hiểu là "đi" gõ VNI lệch phím)

Quyết định:
1. Duyệt hướng "B3 + sửa theo bằng chứng" ([CONS-065 §0A.3](../consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md)) làm kế hoạch đang dùng (QĐ 107: linh động, đổi bằng QĐ khi số đo ủng hộ cách khác).
2. KH-1 / ALN-268: nháp Stage 1 từ lô 2 trở đi = **Hạng 1 (B3 chỉ RF)** — GPT tắt · NMS và gộp U2 dùng **IoU ≥ 0,5** thay IoMin · ngưỡng 0,3 · top-7 · dải cáp 8 px · gộp vết dài 0,5 sợi giữ. Cold start (lô 1) giữ GPT zero-shot (CONS-040 A1). Số căn cứ: [ALN-RPT-039](../reports/ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md) §1.
3. Cho Claude viết README W1 (EXP-102 truy vết mất vết B3) — README là DRAFT, chạy khi Andy duyệt chính README đó (QĐ 109).

Không thuộc QĐ này (còn chờ Andy): QĐ vùng dày đặc = ROI review riêng (W6) · README EXP-101 v0.2 (W7) · bảng v3 (W10) · các README W2–W10.
