# Andy 2026-11-04 — QĐ 119: duyệt ALN-CONS-044 phương án 0-B + 0-F (Stage 1 tự động hoá cao nhất, người kiểm tra; cổng ô 5 YES có giới hạn; giờ người Kinectrics đo)

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 19). Lời Andy nguyên văn: **"duyệt 0-B + 0-F"** — trả lời câu hỏi cuối của [ALN-CONS-044](../consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v0.12 ("Andy trả lời 'duyệt 0-B + 0-F' … Claude ghi QĐ + CA và chi tiết theo D1–D13, sửa các mục theo 0-F").
Lời Andy liên quan cùng phiên: "không cần, việc chi tiết để kinetric đo thực tế" (giờ người) · "nếu lên được iomin 0,4 cũng ổn" · "rất chuẩn" (nguyên tắc GPT dòng 264) · định hướng tự động hoá ([nguồn](20261104_andy_aln_tu_dong_hoa_cao_nhat.md)).

**Nội dung QĐ 119 (theo CONS-044 v0.12 §0-B + §0-F + D1–D13 đã chỉnh theo 0-F):**
1. **Mục tiêu:** AutoLine = tự động gán nhãn — máy điền sẵn box + lớp + mask ở độ chính xác cao nhất; người duyệt chỉ xác nhận / sửa / kiểm mẫu. Thước đo = **công người kiểm / ảnh** (% ảnh chấp nhận nguyên · thao tác / ảnh · phút / ảnh · lỗi lọt đo bằng ảnh gold cài ẩn).
2. **Nguyên tắc:** chỉ nhãn **đã qua người kiểm** (xác nhận / sửa đề xuất máy) giao khách / vào train; `not_defect` do AI lọc không phải nhãn âm; gold E3 khoá (không train, không chỉnh prompt / ngưỡng / checkpoint); không gộp crushed ↔ long scratch.
3. **Mức tự động L1 → L2 → L3** theo box / lớp / mask, lên dần **theo từng lớp** khi số đo cho phép; tự chấp nhận (L3) **mở dần theo lớp** (không đóng vĩnh viễn); ngưỡng chốt trước lô đánh giá, sau audit phân bố lỗi.
4. **Cổng ô 5 (EXP-027) = "YES có giới hạn"**: nháp gộp U2 (GPT v2.3 + RF-DETR Hydro 1) đủ vết để người sửa; chưa chứng minh giảm giờ, chưa đủ triển khai; báo kèm R @ IoU 0,5 (U2 0,378).
5. **Giờ người do Kinectrics đo thực tế** — bỏ cổng giờ F26 khỏi điều kiện khép Stage 0 ở AutoLine; AutoLine giao công cụ (FID-009) + nhật ký + thiết kế đo A / B (EXP-031).
6. **Không khoá nguồn nháp sớm**: giữ U2 · Hydro 1 · Hydro 7 · U5 để so ở vận hành.
7. **Tăng precision (D13)**: lọc vùng cáp · IoMin 0,3–0,4 (Andy: 0,4 cũng ổn) · cổng ảnh mềm · phân tầng đồng thuận · bộ xác minh song song (DINOv2 / Qwen) · mẫu âm khó từ box người xoá · audit FP U2 trên pilot **trước** khi đặt ngưỡng → EXP-032.
8. **Gán lớp (D12)**: kỹ thuật tốt nhất **theo từng lớp** (K1 GPT M1 · K2 DINOv2-kNN · K3 RF-DETR · R7k), máy **điền sẵn lớp + độ tin cậy**; đo bằng EXP-029 v0.3 (2 cột thước Hydro + Gold E3, toàn chuỗi, 3 loại precision).
9. **Mask (D8)**: điền sẵn theo lớp khi EXP-030 v0.2 đạt (3 kiểu prompt).
10. **Thứ tự (D9)**: khoá / commit → QĐ + CA + bộ FINAL → FID-009 ∥ FID-000 v0.7 ∥ FID-014 ∥ EXP-029 v0.3 ∥ EXP-030 v0.2 ∥ EXP-032 → code FID-009 + round-trip CVAT → lô Stage 1 + EXP-031 Kinectrics (active learning, ảnh gold cài ẩn) → gold đợt 2 → Stage 2.

**Còn mở (Andy chưa chốt riêng):** D13.g mask chạy **sau** khi duyệt box (đổi thứ tự lưu đồ James) · D13.i lỗi chính A / B (Claude khuyên A) · K4 CLIP (chép checkpoint ~0,9 GB) · gold đợt 2 phương án A / B.
**Sửa:** CONS-040 (bộ FINAL) — cổng ô 5 = độ đúng trên gold (IoU 0,5 số chính) thay cổng giờ F26; giờ người → Kinectrics; mục tiêu tự động L1–L3 · QĐ 91 / 112 (2b đo giờ ở AutoLine → EXP-031 tại Kinectrics). **CA-029** (R ghép tâm làm số cổng chính ở EXP-027, lệch QĐ 94) ghi cùng lượt.
