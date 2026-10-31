# ALN-CONS-020 — Tổng hợp tư vấn: GPT kiểm chéo FID-000 v0.5 trước khi code
ID: ALN-CONS-020 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: ALN-FID-000 v0.5 APPROVED → v0.6 DRAFT · FID-005 v1.3 · FID-006 v1.0 · QĐ 11, 25, 26 · CONS-018 §2.4 (Q1–Q3)
Nguồn tư vấn: GPT — nguyên văn ở `ALN-CONS-020/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào (phiếu ALN-CONS-… / Andy tự hỏi: "…") | Ngày |
|---|---|---|---|
| GPT | [gpt_fid000_v05.md](ALN-CONS-020/gpt_fid000_v05.md), 27.641 byte, `e28f8b93…` | không có phiếu; Andy Tin #525 "Không có thước đo được định nghĩa đúng thì không thể biết mô hình tốt hay kém FID-000 v0.5"; Andy Tin #521 "FID-000 chờ tiếp cross check" | 2026-10-30 |

## 2. Phân tích từng báo cáo
GPT đọc FID-000 v0.5 và FID-005 v1.2 (nay v1.3). Verdict: "APPROVE THE MEASUREMENT DESIGN — REVISE BEFORE CODE FREEZE". GPT **không nói tới Q1** (box xoay); Q2 khớp P1-3; Q3 khớp P0-3.

| Dòng | GPT nói | Claude kiểm chứng (đọc FID-000 v0.5 + nguồn QĐ) | Kết luận |
|---|---|---|---|
| 16–49 | **P0-1** sơ đồ §3.1 nhập nhằng: tập hiệu chỉnh trong 4 / 5 train hay chính là 1 / 5 phần chấm | **Đúng về câu chữ**, luật **đã có**: nguồn QĐ 26 (2) "không bao giờ chọn trên fold đang chấm; train 3 / chọn 1 / chấm 1; chọn trong 4 fold train". FID-000 chưa ghi lại | Làm rõ A1, sửa tại §3.1 |
| 50–82 | **P0-2** Workflow Coverage bỏ qua box gold bị thu gọn loại → thêm Retention Coverage | Đúng. Ngưỡng đã có ở luật thắng EXP-001 (100 % clip LineVue, ≥ 99 % Hydro — pipeline_map / QĐ 169) | Luật mới B1: báo bắt buộc, cổng = EXP-001 |
| 83–108 | **P0-3** FP trên khung UNKNOWN tính vào Precision hay không | Đúng, chính là **Q3** (CONS-018 D-e). Hydro UNKNOWN = "không quan sát được", nhãn không đủ → loại khỏi mẫu số | Q3 + 3 nhóm FP |
| 109–134 | **P0-4** bootstrap LineVue theo khung đánh giá thấp bất định; 2 video không đại diện | Đúng. Hydro §3.9 đã lấy mẫu khung sạch theo đoạn; LineVue đang theo khung | Luật mới B2 |
| 135–160 | **P0-5** "đủ dữ liệu" chưa đủ cụ thể | Đúng. Không có căn cứ số cho ngưỡng mới; chỉ thêm 1 luật có căn cứ logic (lớp chỉ ở 1 / 2 video) | Luật mới B3, không bịa ngưỡng |
| 161–188 | **P0-6** chỉ số chưa có ngưỡng vào cổng thế nào; tầng 2 thiếu số; −0,03 là hiệu gì | Đúng. §3.8 đã ghi báo nhầm khung sạch "chưa đặt"; §5 đã có "tầng 2 INCONCLUSIVE → cổng INCONCLUSIVE"; −0,03 từ SRS-S1-004 | Làm rõ A4 |
| 189–205 | **P0-7** δ áp cho ước lượng điểm hay cận dưới | Câu FID-000 "hiệu ≥ δ" = ước lượng điểm; ghi rõ | Làm rõ A2 |
| 206–216 | **P0-8** đơn vị vết LineVue | Đúng; FID-002 chưa viết | Luật mới B4 |
| 219–231 | **P1-1** KTC khớp FID-005 | Đúng; FID-005 v1.3 đã chi tiết + QĐ 47 gộp cụm ảnh trùng | Làm rõ A6 |
| 232–246 | **P1-2** Recall phát hiện ≠ phát hiện đủ vết, báo cùng 3 số | Đúng | Làm rõ A7 |
| 247–263 | **P1-3** match không đổi IoU, không NMS / top-K trước ghép | Khớp **Q2** + FID-005 S4 | Q2 |
| 264–270 | **P1-4** top-10 toàn ảnh sau NMS theo lớp | Đúng | Làm rõ A3 |
| 271–279 | **P1-5** khoá phạm vi lớp trước khi chấm | Đúng | Làm rõ A8 |
| 280–288 | **P1-6** ngưỡng tạm → PROVISIONAL | Khớp FID-005 GA1 | Làm rõ A5 |
| 329 | Bản v0.5 còn chữ "v0.4" | Là nhãn lịch sử (§1, §3.3), không phải lỗi định nghĩa; `fid000_version` phải ghi bản hiệu lực | Làm rõ A9 |
| 347–356 | Canary C19–C26 | Nhận cả 8; Claude thêm C27 (Q2), C28 (Q1) | §5 FID-000 |
| 290–310 | 17 điểm đã đúng, giữ | Khớp | Giữ |

## 3. So sánh các báo cáo
Một nguồn (GPT). Q1–Q3 có thêm căn cứ từ kiểm dữ liệu thật của Claude (CONS-018 §2.4): 108 / 3.864 box đổi theo cách lấy box xoay; code LVL chạy NMS không theo lớp trước ghép; tệp chia có 2.127 khung sạch K1 và 32 khung UNKNOWN. Hai nguồn cùng ý ≠ đúng (C4).

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
**FID-000 v0.6 DRAFT §3.14:** 7 luật mới chờ duyệt (Q1, Q2, Q3, B1, B2, B3, B4) + 9 làm rõ không đổi luật (A1–A9; A1–A3 sửa tại chỗ) + canary C19–C28. Không cần EXP. v0.5 hiệu lực tới khi duyệt.

**Andy cần quyết:** câu 8–15 §6 FID-000 (nói rõ "duyệt FID-000", từng câu hoặc cả bộ).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- Bảng ngưỡng "đủ dữ liệu" theo từng chỉ số với số cụ thể (GPT P0-5): chưa có căn cứ số; chỉ thêm luật logic B3, giữ QĐ 11.
- "FID-005 v1.2 đã yêu cầu nested grouped calibration" (GPT P0-1): FID-005 không ghi như vậy; luật nằm ở QĐ 26 (2).

## 6. Việc tiếp theo
Andy duyệt câu 8–15 → FID-000 v0.6 APPROVED → mở khoá D5, S9, S12 FID-005 → code đợt 3a-1.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (Andy Tin #525) |
| v1.0 | 2026-10-30 | DONE: FID-000 v0.6 APPROVED (QĐ 50, Andy Tin #527) |
