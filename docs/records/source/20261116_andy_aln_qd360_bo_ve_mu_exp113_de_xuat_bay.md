# QĐ 360 — EXP-113: bỏ vẽ mù (lượt B / B1r), thay bằng verify đề xuất máy có cài "đề xuất bẫy" (Andy Tin #1999, 2026-11-16, phiên 56)

Bối cảnh: Andy Tin #1948 *"vì sao phải vẽ mù?"* (phiên 55) → EXP-139 bỏ khoanh mù (QĐ 356); EXP-113 v1.1 còn giữ vẽ mù (lượt B: Andy + Claude vẽ mù 30 ROI · B1r: Andy vẽ lại mù sau ≥ 48 giờ) — di sản QĐ 296, trước kiến trúc mới. Claude đề xuất (Tin #1965) thay bằng "đề xuất bẫy" → backlog ALN-343 (Waiting Andy). Phiên 56: Andy Tin #1991–#1992 chốt nguyên tắc *"kiến trúc mới đã tìm ra box gt rồi. và human sẽ verify lại thì nó thành ground truth"* (RPT-038 T51: Andy đúng về hướng, 2 chốt: không tự chấm + đo vết sót). Claude liệt kê 3 việc chờ (Tin #1998: commit · ALN-343 · thước box 3 câu) → Andy Tin #1999: **"ok"**.

## Quyết định
1. EXP-113 **bỏ vẽ mù**: bỏ lượt **B** (Andy + Claude vẽ mù) và **B1r** (Andy vẽ lại mù). Mọi lượt người = **verify đề xuất máy** (đúng kiến trúc mới, lưu đồ v1.7 ô 25 / 28a).
2. **Đo neo (người bị đề xuất máy kéo theo)** bằng **đề xuất bẫy**: cài vào lượt verify một tỉ lệ đề xuất **sai đã biết** (vị trí lệch · lớp sai sang cặp dễ nhầm · box trên vùng âm khó · mask phình / hụt); đo **% bẫy người bắt được** theo loại. Thay chỉ số neo A_* + đối chứng B1r của v1.1.
3. **Độ rõ quy chuẩn** = Andy và Claude **cùng verify một bộ đề xuất, độc lập** (không xem nhau) → tiêu chí (1)–(3) QĐ 296 tính trên kết quả verify; (4) hình học = Andy verify lặp cùng ROI sau ≥ 48 giờ (xáo thứ tự).
4. Bẫy **không bao giờ** vào nhãn / GT / dữ liệu train (cờ `bay = true`, lọc khỏi đầu ra).
5. Chi tiết + ngưỡng = **README EXP-113 v1.2 DRAFT** — **chưa chạy** tới khi Andy duyệt chính README đó (QĐ 109).

Ghi vào: [EXP-113](../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) §3.0 v1.2 DRAFT · backlog ALN-343 Done → ALN-344 · RPT-038 T51 · sổ cái SC-20261116-24.
