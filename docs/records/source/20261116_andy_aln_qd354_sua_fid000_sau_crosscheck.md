# QĐ 354 — Sửa FID-000 v1.0 §3.16 theo cross-check GPT + Grok: trạng thái từng cổng + tổng, B4 chép nguyên, M6 theo nguồn box, M7 ↔ N12, M11 mức bằng chứng (Andy Tin #1934–#1937, 2026-11-16, phiên 55)

Bối cảnh: Andy gửi phiếu [GUI_AI_CROSSCHECK_FID000_v10](../consultations/ALN-CONS-075/GUI_AI_CROSSCHECK_FID000_v10.md) + FID-000 cho GPT / Grok. Nguyên văn: [GPT bản đầu](../consultations/ALN-CONS-075/gpt_crosscheck_fid000_20261116.md) · [Grok](../consultations/ALN-CONS-075/grok_crosscheck_fid000_20261116.md) · [GPT chính thức](../consultations/ALN-CONS-075/gpt_crosscheck_fid000_chinh_thuc_20261116.md). Copilot chưa trả lời.
- Tin #1934: *"đánh giá nhận xét gpt phân tích báo cáo tôi . M3 — NOT EVALUABLE Cần khóa logic Phải tách trạng thái từng cổng khỏi trạng thái tổng. Thiếu EF không được xóa kết quả cổng 1 đã chấm được...."*
- Tin #1935: *"rầt sắc sảo. đánh giá phân tích báo cáo."* (Grok)
- Tin #1936: *"bản đánh giá chính thứ gpt"*
- Tin #1937: **"đồng ý"** (phương án 14 chỗ sửa Claude trình ở Tin #1936)

## Quyết định (14 chỗ)
1. **M3:** 3 trạng thái `cong_1` / `cong_2` / `tong`; `tong` ưu tiên **NO > NOT_EVALUABLE > INCONCLUSIVE > YES**; thiếu một cổng không xoá cổng kia; `nguong` PROVISIONAL → không nghiệm thu chính thức.
2. **M1:** hash cấu hình đã resolve toàn bộ + git commit + sha trọng số.
3. **M4:** provenance đề xuất (model family · checkpoint · dữ liệu train …); `machine_assisted` ≠ `annotation_blind`; cờ cùng họ → cảnh báo, **không cấm**.
4. **M5:** chép nguyên 4 điều kiện B4; cờ thiếu bằng chứng = FALSE; "video mới" không tự là độc lập đoạn cáp.
5. **M6:** recall theo nguồn box (× lớp · video · cỡ); 0 box → NOT_AVAILABLE; < 10 → `INSUFFICIENT_AUDIT_SAMPLE`; chênh > 0,20 = cờ điều tra, kết luận rò cần audit độc lập.
6. **M7:** bảng N12 ↔ M7; §2 ghi mask đã mở; thiếu RP → chất lượng NOT_EVALUABLE; tên chỉ số skeleton cho SCRATCH, định nghĩa + ngưỡng ở README T47.
7. **M11:** `KHONG_CAM_KET` ≠ NOT_AVAILABLE; nhãn mức bằng chứng 1–9 EXPLORATORY · 10–29 PRELIMINARY · ≥ 30 DU_NGUONG — **giữ 30 cho PASS** (QĐ 11).
8. **M10:** bảng "tập nào → kết luận gì".
9. Đầu §3.16: M1–M11 thắng khi xung đột.
10–11. Canary C41–C49 mở rộng + C50–C63.
12. `trang_thai_cong()` trả object.
13. Lịch sử phiên bản.
14. QĐ này + sổ cái.

**Không theo:** hạ ngưỡng 30 · cấm nguồn đề xuất học trên TR · ngưỡng 15–20 % box người thêm · trạng thái "Pilot / Operational Good-Enough" (trái FID-002 v0.7 §3.4 mục 5).

FID-000 vẫn **v1.0 DRAFT**, v0.9 hiệu lực tới khi Andy duyệt (QĐ 109). Bản sửa gửi Copilot kiểm.
