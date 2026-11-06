# Andy 2026-11-05 — QĐ 148: khép bước 7 — đóng ALN-EXP-030 (bỏ kiểm lỗi mask · Stage 1 giữ box nháp thô A) · ALN-186 Done

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 23, giờ Andy UTC−5). Claude báo kế hoạch ưu tiên, việc #1 "Khép bước 7: Andy trả lời 3 câu EXP-030 §9.8 (bỏ bước `kiem_loi` · Stage 1 giữ box thô A · đóng EXP-030), đồng thời xác nhận ALN-186 Done. Sau đó tôi viết báo cáo + ghi sổ cái".
Lời Andy (nguyên văn — chép lại chính dòng việc #1): **"Khép bước 7: trả lời 3 câu EXP-030 §9.8 (bỏ bước kiem_loi · Stage 1 giữ box thô A · đóng EXP-030), đồng thời xác nhận ALN-186 Done. Sau đó tôi viết báo cáo + ghi sổ cái"**

**Nội dung QĐ 148** (EXP-030 §9.8 cả 3 câu theo khuyến nghị):
1. **Bỏ bước kiểm lỗi mask** 36 mẫu nhánh D (`--buoc kiem_loi`) — ghi lệch kế hoạch trong README; làm lại nếu sau này khách cần mask.
2. **Stage 1 (FID-009 phần B) dùng box nháp thô A** — không gộp / co / SAM / loang cho box. Mask / OBB SAM 3 (`mask_obb.py`) giữ là công cụ hình học tuỳ chọn, không nằm trong luồng mặc định.
3. **Đóng ALN-EXP-030 → v1.0 DONE** (README §5–7 + Word + sổ cái). Bước 7 lưu đồ (ô 4): khép — kết quả âm, giữ box thô.
4. **ALN-186 (ALN-EXP-036) → Done.**
Giới hạn: kết luận chỉ trong các cấu hình đã thử (pilot + Q4, cùng tập lượt quay); không khẳng định mọi cách hậu xử lý đều vô ích.