# Andy 2026-11-04 — QĐ 120: duyệt ALN-FID-000 v0.7 (§3.15 N1–N12)

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 20). Lời Andy nguyên văn theo thứ tự:
1. "gửi tư vấn file này docs/features/ALN-FID-000_20261029_THUOC_DO.md"
2. "fid 000 đã làm trước đây approve. vì sao phải trình lại" — Claude trả lời: v0.6 (QĐ 50) vẫn hiệu lực; chỉ §3.15 v0.7 là luật đo mới (theo QĐ 119), cần duyệt; nêu 3 chỗ cần sửa.
3. "ok vậy sửa đị" — Claude sửa §3.15: N1 khớp B4 v0.6 · N6 lớp < 30 vết giữ L1 (QĐ 11) · thêm N12 mask · canary C29–C38 · câu hỏi 16–21.
4. "luật đo mới, dùng đo gì? luật đo fid 000 cũ đo gì" — Claude trả lời: cũ đo máy tìm đúng chỗ vết (box); mới đo lớp, mask, công người kiểm, lỗi lọt, mức tự động L2 / L3, chi phí.
5. **"approve"**

**Nội dung QĐ 120:** ALN-FID-000 **v0.7 APPROVED** — §3.15 N1–N12 hiệu lực (câu 16–21 duyệt theo khuyến nghị), không đổi gì của v0.6 (§3.0–§3.14). Ngưỡng L2 / L3 (N6) vẫn `PROVISIONAL`, đặt sau audit, khoá trước lô đánh giá (A5 v0.6). Không gửi tư vấn.
**Việc kế:** code `score.py` theo §3.15 (canary C29–C38 đỏ trước) → leave-one-video-out EXP-027 (đóng CA-029).
